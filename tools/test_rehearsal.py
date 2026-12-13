import json
import os
from unittest.mock import patch
from pathlib import Path
import subprocess
import tempfile
import unittest
from uuid import UUID

from datetime import datetime, timezone
from preflight import MANDATES, seat_issues, workspace_issues
from audit_handoffs import deadline_issues, issues
from export_room import public_event
from verify_snapshot import git, verify
from watchdog import alert, completed, decision, events, handover, main as watch

IDS = {name: str(UUID(int=i)) for i, name in enumerate(
    ["Planner", "Builder", "Builder-2", "Checker", "Watchdog"], 1)}


def event(sender, target, second, content="work"):
    return dict(sender_id=IDS[sender], mention_names={IDS[target]:target} if target else {},
                content=content, id=str(second), inserted_at=f"1970-01-01T00:{second//60:02}:{second%60:02}Z")


class Monitor(unittest.TestCase):
    job = event("Planner", "Builder", 1)
    error = event("Builder", None, 3, "You’ve hit your usage limit.")

    @patch("watchdog.band")
    def test_long_history(self, band):
        def page(items, cursor=None):
            return json.dumps(dict(messages=items, next_cursor=cursor, has_more=bool(cursor)))
        cache = {}
        unrelated = event("Checker", None, 2)
        band.side_effect = [page([unrelated], "older"), page([self.job]),
                            page([event("Builder", "Planner", 3), unrelated], "older")]
        self.assertEqual(decision(events("room", "text", cache), [], IDS, 301),
                         "SILENCE Builder 1 strike 1")
        self.assertIsNone(decision(events("room", "text", cache), [], IDS, 301))
        self.assertEqual(band.call_count, 3)

    @patch("watchdog.band")
    def test_cursor_cycle(self, band):
        band.return_value = json.dumps(dict(messages=[], has_more=True, next_cursor="repeat"))
        with self.assertRaises(ValueError):
            events("room", "text")

    def test_alert_actions(self):
        self.assertIn("RESEND", alert("team/planner", "SILENCE Builder task strike 1"))
        self.assertIn("reassign", alert("team/planner", "SILENCE Builder task strike 2"))

    def test_handover_heading(self):
        for text in ("FINAL HANDOVER", "## FINAL HANDOVER\n- Done"):
            self.assertTrue(handover(text))
        self.assertFalse(handover("FINAL HANDOVER pending"))
        self.assertFalse(handover("## Final handover (pending)"))
        self.assertFalse(handover("## Final handover"))

    def test_quota(self):
        reason = decision([self.job], [self.error], IDS, 4)
        self.assertEqual(reason, "QUOTA 3")
        body = alert("team/planner", reason)
        self.assertEqual(body.count("@"), 1)
        self.assertIn("@team/planner", body)
        notice = event("Watchdog", "Planner", 5, body)
        self.assertIsNone(decision([self.job, notice], [self.error], IDS, 6))
        switch = event("Planner", "Builder-2", 7)
        self.assertIsNone(decision([self.job, notice, switch], [self.error], IDS, 305))

    def test_closed_or_stale(self):
        self.assertEqual(decision([self.job, event("Planner", None, 2, "FINAL HANDOVER")],
                                  [self.error], IDS, 800), "done")
        self.assertIsNone(decision([event("Planner","Builder",4)], [self.error], IDS, 5))
        self.assertIsNone(decision([self.job, event("Builder","Planner",4)], [self.error], IDS, 5))
        self.assertIsNone(decision([self.job], [event("Checker",None,3,"usage limit")], IDS, 6))

    def test_metadata_only(self):
        job = dict(self.job, mention_names={}, metadata={"mentions": [{"id": IDS["Builder"]}]})
        self.assertEqual(decision([job], [self.error], IDS, 4), "QUOTA 3")

    def test_inline_handoff_replayed_after_restart(self):
        job = dict(self.job, sender_type="Agent", sender_name="Planner",
                   content="STAGE: F1. STATUS: assigned. NOTES: source. NEXT: report READY")
        retry = dict(job, id="retry", inserted_at=event("Planner","Builder",70)["inserted_at"])
        notice = event("Watchdog","Planner",61,"SILENCE Builder 1 strike 1")
        self.assertEqual(decision([job], [], IDS, 61, True), "SILENCE Builder 1 strike 1")
        self.assertEqual(decision([retry, notice, job], [], IDS, 121, True),
                         "SILENCE Builder 1 strike 2")
        self.assertFalse(list(issues([job])))

    def test_status_copy(self):
        copy = dict(event("Planner", "Builder-2", 4, "Sent to Checker."),
                    sender_type="Agent", sender_name="Planner")
        self.assertIsNone(decision([copy], [], IDS, 500))
        self.assertEqual(list(issues([copy])), [(copy, "missing NEXT or unsolicited reply")])

    def test_drill_timing_and_address(self):
        self.assertIsNone(decision([self.job], [], IDS, 61))
        self.assertEqual(decision([self.job], [], IDS, 61, True), "SILENCE Builder 1 strike 1")
        self.assertIsNone(decision([event("Planner", "Checker", 1)], [], IDS, 61, True))
        with self.assertRaises(ValueError):
            alert(IDS["Planner"], "invalid")
        with self.assertRaises(ValueError):
            alert("team/planner @team/other", "invalid")

    def test_silence(self):
        messages = [self.job]
        self.assertIsNone(decision(messages, [], IDS, 300))
        for index, when in enumerate([301, 601], 1):
            reason = decision(messages, [], IDS, when)
            self.assertEqual(reason, f"SILENCE Builder 1 strike {index}")
            messages.extend([event("Watchdog","Planner",when,reason),
                             event("Planner","Builder",when+1)])
        self.assertIsNone(decision(messages, [], IDS, 999))


class Routing(unittest.TestCase):
    def test_gate_order(self):
        task = dict(event("Planner", "Builder", 3, "STAGE: S1 feature\nNEXT: start"),
                    sender_type="Agent", sender_name="Planner")
        gate = dict(event("Checker", "Planner", 2, "STATUS: CONTAINER PASS\nNEXT: stage"),
                    sender_type="Agent", sender_name="Gatekeeper")
        self.assertEqual(list(issues([task])), [(task, "numbered stage before container pass")])
        self.assertEqual([p for _, p in issues([gate, task])],
                         ["gate verdict without matching request", "numbered stage before container pass"])

    def test_gate_owner(self):
        request = dict(event("Checker", None, 1, "NEXT: verify archive"), sender_type="Agent",
                       sender_name="Checker", mention_names={"gate": "Gatekeeper"})
        self.assertEqual(list(issues([request])), [(request, "gate request bypassed Planner")])
        request.update(sender_name="Planner", sender_id=IDS["Planner"])
        self.assertEqual(list(issues([request])), [(request, "gate request missing full hash")])
        request["content"] += " " + "a" * 40
        self.assertFalse(list(issues([request])))

    def test_wrong_commit_and_duplicate(self):
        request = dict(event("Planner", None, 1, "NEXT: check " + "a"*40),
                       sender_type="Agent", sender_name="Planner", mention_names={"gate":"Gatekeeper"})
        reply = dict(event("Checker", "Planner", 2, "STATUS: CONTAINER PASS " + "b"*40 + "\nNEXT: stage"),
                     sender_type="Agent", sender_name="Gatekeeper")
        task = dict(event("Planner", "Builder", 3, "STAGE: S1\nNEXT: work"),
                    sender_type="Agent", sender_name="Planner")
        self.assertEqual([p for _,p in issues([request, reply, task])],
                         ["gate verdict missing or mismatched hash", "numbered stage before container pass"])
        reply["content"] = reply["content"].replace("b"*40, "a"*40)
        self.assertFalse(list(issues([request, reply, task])))
        again = dict(reply, content=reply["content"]+" again")
        self.assertEqual(list(issues([request, reply, again])), [(again, "duplicate gate verdict")])

    def test_release_freezes_dispatch(self):
        request = dict(event("Planner", None, 1, "STAGE: Foundation\nEVIDENCE: " + "a"*40 + "\nNEXT: verify"),
                       sender_type="Agent", sender_name="Planner", mention_names={"gate":"Gatekeeper"})
        reply = dict(event("Checker", "Planner", 2, "STATUS: CONTAINER PASS " + "a"*40 + "\nNEXT: start"),
                     sender_type="Agent", sender_name="Gatekeeper")
        release = dict(request, content=request["content"].replace("Foundation", "Release"))
        task = dict(event("Planner", "Builder", 4, "STAGE: Stage 2\nNEXT: build"),
                    sender_type="Agent", sender_name="Planner")
        self.assertFalse(list(issues([request, reply, task])))
        self.assertEqual(list(issues([request, reply, release, task])),
                         [(task, "numbered stage during release")])

    def test_missed_resend(self):
        first, second = [dict(event("Watchdog","Planner",i,"SILENCE Builder task strike " + str(i) + "\nNEXT: act"),
                             sender_type="Agent", sender_name="Watchdog") for i in [1,2]]
        self.assertEqual(list(issues([first,second])), [(first,"first Builder silence not followed by resend")])
        retry = dict(event("Planner","Builder",1,"STATUS: RESEND\nNEXT: work"),
                     sender_type="Agent", sender_name="Planner")
        self.assertFalse(list(issues([first,retry,second])))

    def test_human_steering(self):
        job = dict(sender_type="User")
        self.assertFalse(list(issues([job])))
        self.assertEqual(list(issues([job, job])), [(job, "human message after kickoff")])

    def test_recipients_and_duplicates(self):
        def post(target, body):
            return dict(event("Planner", target, 1, body), sender_type="Agent", sender_name="Planner")
        valid = post("Builder", "NEXT: start")
        extra = post("Builder", "another")
        extra["metadata"] = {"mentions": [{"id": IDS["Checker"]}]}
        messages = [valid, valid, extra, post(None, "task"), post("Planner", "task"),
                    post("Checker", "FINAL HANDOVER"), post(None, "FINAL HANDOVER")]
        self.assertEqual([issue for _, issue in issues(messages)],
                         ["repeated message", "multiple recipients", "missing recipient",
                          "self mention", "terminal mention"])


class Export(unittest.TestCase):
    def test_private_paths_and_mentions(self):
        msg = dict(event("Builder", "Planner", 1), sender_type="Agent", sender_name="Builder")
        msg["content"] = f"@[[{IDS['Planner']}]] {Path.home()}/run /var/folders/a/b/T/c"
        self.assertEqual(public_event(msg)["text"], "@Planner ~/run <temporary-file>")

    def test_secret_blocks_export(self):
        msg = dict(event("Builder", "Planner", 1, "sk-" + "a" * 22),
                   sender_type="Agent", sender_name="Builder")
        with self.assertRaises(ValueError):
            public_event(msg)
        self.assertEqual(public_event(msg, True)["text"], "[entire message omitted by credential filter]")


class Snapshots(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(directory.name)
        git("init", "-q")
        git("config", "user.name", "Practice")
        git("config", "user.email", "practice@example.invalid")
        git("config", "commit.gpgsign", "false")
        Path("test.sh").write_text("test -f source && test -f platform\n")
        git("add", "test.sh")
        git("commit", "-qm", "baseline")
        self.start = git("rev-parse", "HEAD")
        for file in ["source","platform","PROGRESS.md","unrelated"]:
            Path(file).write_text("example")

    def test_preflight_rejects_reused_run(self):
        root = Path.cwd()
        Path("JOB.md").write_text("practice")
        git("add", ".")
        git("commit", "-qm", "prior run")
        self.assertIn("Prior control files", next(workspace_issues(root)))
        git("rm", "-q", "PROGRESS.md")
        git("commit", "-qm", "fresh fixture")
        self.assertFalse(list(workspace_issues(root)))
        Path("unrelated").write_text("dirty")
        self.assertIn("pending changes", next(workspace_issues(root)))

    @patch("preflight.read")
    def test_preflight_checks_workspace_and_link(self, read):
        root = Path.cwd()
        template = json.dumps({"template": {"spawn_cwd": str(root)}})
        read.side_effect = [template, "  path: " + str(MANDATES / "planner.md")]
        self.assertFalse(list(seat_issues(root, "planner")))
        read.side_effect = [template, "  path: old/planner.md"]
        self.assertEqual(len(list(seat_issues(root.parent, "planner"))), 2)

    def test_planner_scoped_commit(self):
        git("add", "unrelated")
        git("add", "--", "source", "platform")
        git("commit", "--only", "-qm", "foundation", "--", "source", "platform")
        self.assertEqual(git("diff", "--cached", "--name-only"), "unrelated")
        self.assertEqual(set(git("diff", "--name-only", self.start, "HEAD").splitlines()),
                         {"source", "platform"})

    def check(self):
        return verify("HEAD", self.start, ["test.sh"], ["platform","source"],
                      ["sh","test.sh"], "passed")

    @patch("watchdog.band")
    def test_live_loop_quits_only_after_commit(self, band):
        # Exercise the real CLI loop without sending to BAND or waiting on a clock.
        room = str(UUID(int=50))
        progress = Path("PROGRESS.md")
        peers = [dict(id=value, kind="Agent", name=key, handle="team/"+key.lower())
                 for key,value in IDS.items()]
        job = dict(event("Planner", "Builder", 1, "STAGE: F1. NEXT: report"),
                   sender_type="Agent")
        notice = None
        sends = []

        def cli(*args):
            nonlocal notice
            if args[:2] == ("chat", "participants"):
                return json.dumps(peers)
            if args[0] == "send":
                sends.append(args[-1])
                notice = event("Watchdog","Planner",61,args[-1])
                return "sent"
            self.assertEqual(args[:2], ("room", "messages"))
            items = [job] if "text" in args else []
            if notice and items:
                items.insert(0, notice)
            return json.dumps(dict(messages=items, has_more=False))

        def tick(seconds):
            self.assertEqual(seconds, 15)
            if progress.read_text() == "example":
                progress.write_text("## FINAL HANDOVER\nFinished")
            else:
                self.assertFalse(completed(progress))
                git("add", "PROGRESS.md")
                git("commit", "-qm", "close run")

        band.side_effect = cli
        args = ["watchdog", room, "--progress", str(progress), "--practice-drill",
                "--until", "1970-01-01T00:05:00+00:00", "--send"]
        with patch("sys.argv", args), patch("watchdog.time.time", return_value=61), \
                patch("watchdog.time.sleep", side_effect=tick) as sleep:
            watch()
        self.assertEqual(sleep.call_count, 2)
        self.assertEqual(len(sends), 1)
        self.assertIn("@team/planner", sends[0])
        self.assertIn("RESEND", sends[0])

    def test_late_run(self):
        path = Path("PROGRESS.md")
        early = datetime.fromtimestamp(1, timezone.utc)
        messages = [dict(event("Planner", "Builder", 3), sender_type="Agent")]
        self.assertEqual(list(deadline_issues(messages, path, early)),
                         ["agent activity after deadline", "missing committed handover"])
        path.write_text("## FINAL HANDOVER\nFinished")
        git("add", "PROGRESS.md")
        git("commit", "-qm", "late handover")
        self.assertEqual(list(deadline_issues([], path, early)), ["handover committed late"])
        self.assertFalse(list(deadline_issues(messages, path, datetime.now(timezone.utc))))

    def test_committed_handover(self):
        path = Path("PROGRESS.md")
        path.write_text("## FINAL HANDOVER\nFinished")
        self.assertFalse(completed(path))
        git("add", "PROGRESS.md")
        git("commit", "-qm", "handover")
        self.assertTrue(completed(path))

    def test_missing_then_combined(self):
        git("add","platform")
        git("commit","-qm","incomplete")
        with self.assertRaises(ValueError):
            self.check()
        self.assertFalse(git("tag"))
        git("add","--","source")
        git("commit","--only","-qm","combined","--","source")
        sha = self.check()
        self.assertEqual(git("rev-parse","passed"), sha)
        self.assertNotIn("unrelated",git("ls-files"))
        with self.assertRaises(ValueError):
            self.check()

    def test_ignored_nested_test(self):
        Path("tests").mkdir()
        Path("tests/hidden").write_text("mandatory")
        Path("tests/visible").write_text("visible")
        git("add", "tests")
        git("commit", "-qm", "test directory")
        baseline = git("rev-parse", "HEAD")
        Path(".gitattributes").write_text("tests/hidden export-ignore\n")
        git("add", ".gitattributes")
        git("commit", "-qm", "exclude one test")
        with self.assertRaisesRegex(ValueError, "tests/hidden"):
            verify("HEAD", baseline, ["tests"], [], ["true"], "passed")
        self.assertFalse(git("tag"))

    def test_changed_tests(self):
        Path("test.sh").write_text("exit 0")
        git("add","test.sh","source","platform")
        git("commit","-qm","modified test")
        with self.assertRaises(subprocess.CalledProcessError):
            self.check()
        self.assertFalse(git("tag"))

    def test_failed_check(self):
        git("add","source","platform")
        git("commit","-qm","combined")
        with self.assertRaises(subprocess.CalledProcessError):
            verify("HEAD", self.start, ["test.sh"], [], ["false"], "passed")
        self.assertFalse(git("tag"))


if __name__ == "__main__":
    unittest.main()
