import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from uuid import UUID

from audit_handoffs import issues
from export_room import public_event
from verify_snapshot import git, verify
from watchdog import alert, decision, handover

IDS = {name: str(UUID(int=i)) for i, name in enumerate(
    ["Planner", "Builder", "Builder-2", "Checker", "Watchdog"], 1)}


def event(sender, target, second, content="work"):
    return dict(sender_id=IDS[sender], mention_names={IDS[target]:target} if target else {},
                content=content, id=str(second), inserted_at=f"1970-01-01T00:{second//60:02}:{second%60:02}Z")


class Monitor(unittest.TestCase):
    job = event("Planner", "Builder", 1)
    error = event("Builder", None, 3, "You’ve hit your usage limit.")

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
        self.assertFalse(list(issues([gate, task])))

    def test_gate_owner(self):
        request = dict(event("Checker", None, 1, "NEXT: verify archive"), sender_type="Agent",
                       sender_name="Checker", mention_names={"gate": "Gatekeeper"})
        self.assertEqual(list(issues([request])), [(request, "gate request bypassed Planner")])
        request.update(sender_name="Planner", sender_id=IDS["Planner"])
        self.assertFalse(list(issues([request])))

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

    def check(self):
        return verify("HEAD", self.start, ["test.sh"], ["platform","source"],
                      ["sh","test.sh"], "passed")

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
