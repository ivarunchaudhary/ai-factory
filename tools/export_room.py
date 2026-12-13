"""Export text handoffs from a single BAND room, omitting provider traces and credentials."""
import argparse
import json
from pathlib import Path
import re
from uuid import UUID

from watchdog import history, timestamp

SECRET = re.compile(r"(?i)(?:grok_|xai-|sk-|gh[pousr]_|github_pat_)[a-z0-9_-]{12,}|(?:bearer|api[_ -]?key|password|token)[:= ]+[^\s]{8,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
ROLES = {"Planner", "Builder", "Builder-2", "Checker", "Gatekeeper", "Debugger", "Watchdog"}


def public_event(m, omit_flagged=False):
    names = m.get("mention_names") or {}
    sender = m["sender_name"] if m["sender_type"] == "Agent" else "Operator"
    if sender not in ROLES | {"Operator"}:
        raise ValueError("unexpected sender, review room manually")
    body = re.sub(r"@\[\[([^]]+)\]\]", lambda x: "@" + (names[x[1]] if names.get(x[1]) in ROLES else "Operator"), m["content"])
    body = re.sub(r"@[\w.-]+/", "@", body).replace(str(Path.home()), "~")
    body = re.sub(r"/(?:private/)?var/folders/[^\s]+", "<temporary-file>", body)
    if SECRET.search(body):
        if not omit_flagged:
            raise ValueError("possible secret in message, review privately")
        body = "[entire message omitted by credential filter]"
    return {"utc": m["inserted_at"], "sender": sender, "to": sorted(
        name if name in ROLES else "Operator" for name in names.values()), "text": body}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("room", type=UUID)
    p.add_argument("output", type=Path)
    p.add_argument("--omit-flagged", action="store_true",
                   help="replace entire flagged messages with a notice, preserving timestamps")
    args = p.parse_args()
    messages = sorted(history(str(args.room)), key=timestamp)
    if not messages:
        p.error("empty room")
    entries = [public_event(m, args.omit_flagged) for m in messages]
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(entries, out, ensure_ascii=False, indent=2)
        out.write("\n")
    print(len(entries), "text messages. Review manually before sharing.")


if __name__ == "__main__":
    main()
