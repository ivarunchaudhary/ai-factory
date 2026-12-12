"""Inspect actual BAND text recipients, including auto-reply mentions."""
import argparse
import json
import re
from uuid import UUID

from watchdog import band, has_next, recipients


def issues(messages):
    seen = set()
    started = False
    container_pass = False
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
        if m["sender_name"] == "Gatekeeper" and re.search(
                r"(?im)^(?:STATUS:\s*)?CONTAINER PASS\b", body):
            container_pass = True
        if (not container_pass and m["sender_name"] == "Planner"
                and roles.intersection({"Builder", "Builder-2"})
                and re.search(r"(?im)^STAGE:?\s+S?[1-9]\d*\b", body)):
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


def history(room):
    args = ["room", "messages", room, "--type", "text", "--json"]
    cursor = None
    while True:
        page = json.loads(band(*args, *(["--cursor", cursor] if cursor else [])))
        yield from page["messages"]
        if not page["has_more"]:
            return
        cursor = page["next_cursor"]
        if not cursor:
            raise ValueError("missing BAND history cursor")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("room", type=UUID)
    args = parser.parse_args()
    messages = list(history(str(args.room)))
    humans = {m["sender_id"] for m in messages if m["sender_type"] == "User"}
    problems = list(issues(reversed(messages)))
    for m, problem in problems:
        print(m["inserted_at"], m["sender_name"], problem)
    human_pings = sum(m["sender_type"] == "Agent" and bool(humans.intersection(recipients(m)))
                      for m in messages)
    print(len(problems), "routing findings,", human_pings, "messages mentioning a human sender")
    raise SystemExit(int(bool(problems or human_pings)))
