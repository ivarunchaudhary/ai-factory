"""Inspect actual BAND text recipients, including auto-reply mentions."""
import argparse
from datetime import datetime
from pathlib import Path
import re
from uuid import UUID

from watchdog import handover_time, history, has_next, recipients, timestamp


def issues(messages):
    seen = set()
    started = False
    container_pass = False
    pending_gate = None
    pending_kind = None
    verdicts = set()
    resend_due = None
    for m in messages:
        if m["sender_type"] == "User" and started:
            yield m, "human message after kickoff"
        started = True
        if m["sender_type"] != "Agent":
            continue
        targets = recipients(m)
        body = re.sub(r"@\[\[[^]]+\]\]", "", m["content"]).strip()
        terminal = m["sender_name"] == "Planner" and body.startswith("FINAL HANDOVER")
        roles = set((m.get("mention_names") or {}).values())
        role = m["sender_name"]
        if role == "Watchdog" and "SILENCE Builder " in body:
            if "strike 1" in body:
                resend_due = m
            elif "strike 2" in body and resend_due:
                yield resend_due, "first Builder silence not followed by resend"
                resend_due = None
        if role == "Builder" or (role == "Planner" and roles == {"Builder"}):
            resend_due = None

        # UUIDs in BAND mentions and task IDs are not product commit hashes.
        hashes = re.findall(r"(?i)(?<![\w-])(?:[a-f0-9]{64}|[a-f0-9]{40})(?![\w-])", body)
        if role == "Planner" and roles == {"Gatekeeper"}:
            header = body.partition("EVIDENCE:")[0]
            pending_kind = "RELEASE PASS" if re.search(r"(?i)\brelease\b", header) else "CONTAINER PASS"
            # Release freezes feature dispatch even after an earlier container pass.
            container_pass = False
            pending_gate = hashes[0] if hashes else None
            if not pending_gate:
                yield m, "gate request missing full hash"
        if role == "Gatekeeper":
            verdict = re.search(r"(?im)(?:^|\sSTATUS:\s*|^STATUS:\s*)(CONTAINER PASS|RELEASE PASS)\b", body)
            if verdict:
                label = verdict[1].upper()
                if roles != {"Planner"}:
                    yield m, "gate verdict not addressed solely to Planner"
                elif hashes and (label, hashes[0]) in verdicts:
                    yield m, "duplicate gate verdict"
                elif not pending_gate or label != pending_kind:
                    yield m, "gate verdict without matching request"
                elif not hashes or hashes[0] != pending_gate:
                    yield m, "gate verdict missing or mismatched hash"
                else:
                    verdicts.add((label, hashes[0]))
                    container_pass = label == "CONTAINER PASS"
                    pending_gate = None
        stage = re.search(r"(?im)^STAGE:?\s+(?:stage\s+)?(\S+)", body)
        if (not container_pass and m["sender_name"] == "Planner"
                and roles.intersection({"Builder", "Builder-2"})
                and stage and re.match(r"(?i)S?[1-9]\d*\b", stage[1])):
            if pending_kind == "RELEASE PASS":
                yield m, "numbered stage during release"
            else:
                yield m, "numbered stage before container pass"
        key = (m["sender_id"], frozenset(targets), body)
        if len(targets) > 1:
            yield m, "multiple recipients"
        elif terminal and targets:
            yield m, "terminal mention"
        elif not terminal and not targets:
            yield m, "missing recipient"
        elif m["sender_id"] in targets:
            yield m, "self mention"
        elif m["sender_name"] != "Planner" and "Gatekeeper" in (m.get("mention_names") or {}).values():
            yield m, "gate request bypassed Planner"
        elif key in seen:
            yield m, "repeated message"
        elif not terminal and not has_next(m):
            yield m, "missing NEXT or unsolicited reply"
        seen.add(key)


def deadline_issues(messages, progress, until):
    """Audit the Planner record and the room clock separately from routing."""
    for message in messages:
        if message["sender_type"] == "Agent" and timestamp(message) > until.timestamp():
            yield "agent activity after deadline"
            break
    changed = handover_time(progress)
    if changed is None:
        yield "missing committed handover"
    elif changed > until.timestamp():
        yield "handover committed late"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("room", type=UUID)
    parser.add_argument("--until", type=datetime.fromisoformat, help="ISO deadline with timezone")
    parser.add_argument("--progress", type=Path, help="run repository PROGRESS.md")
    args = parser.parse_args()
    if bool(args.until) != bool(args.progress) or (args.until and not args.until.tzinfo):
        parser.error("supply --progress and a timezone-aware --until together")
    messages = list(history(str(args.room)))
    if not messages:
        parser.error("empty room")
    humans = {m["sender_id"] for m in messages if m["sender_type"] == "User"}
    problems = list(issues(reversed(messages)))
    for m, problem in problems:
        print(m["inserted_at"], m["sender_name"], problem)
    human_pings = sum(m["sender_type"] == "Agent" and bool(humans.intersection(recipients(m)))
                      for m in messages)
    print(len(problems), "routing findings,", human_pings, "messages mentioning a human sender")
    timing = list(deadline_issues(messages, args.progress, args.until)) if args.until else []
    for problem in timing:
        print(problem)
    raise SystemExit(int(bool(problems or human_pings or timing)))
