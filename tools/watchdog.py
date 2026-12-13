"""Observe one fresh BAND rehearsal. Only --send enables Watchdog messages."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess
import time
from uuid import UUID

SESSION = "factory-watchdog"
QUOTA = re.compile(r"usage limit|quota (?:exceeded|exhausted)|insufficient_quota|out of credits", re.I)


def band(*args):
    return subprocess.check_output(["band", *args], text=True, timeout=25)


def timestamp(m):
    return datetime.fromisoformat(m["inserted_at"].replace("Z", "+00:00")).timestamp()


def history(room, kind="text", stop=None):
    """Newest first. On refresh, page back to the last event already observed."""
    args = ["room", "messages", room, "--type", kind, "--json"]
    seen = set()
    cursor = None
    while True:
        page = json.loads(band(*args, *(["--cursor", cursor] if cursor else [])))
        for message in page["messages"]:
            if message["id"] == stop:
                return
            yield message
        if not page["has_more"]:
            return
        cursor = page["next_cursor"]
        if not cursor or cursor in seen:
            raise ValueError("invalid BAND history cursor")
        seen.add(cursor)


def events(room, kind, cache=None):
    cache = {} if cache is None else cache
    previous = next(reversed(cache), None)
    for message in reversed(list(history(room, kind, previous))):
        cache[message["id"]] = message
    return list(reversed(cache.values()))


def recipients(message):
    targets = set(message.get("mention_names") or {})
    targets.update(item["id"] for item in (message.get("metadata") or {}).get("mentions") or [])
    return targets


def has_next(message):
    return bool(re.search(r"(?i)(?:^|\s)NEXT:[ \t]*\S", message["content"]))


def decision(messages, errors, ids, now, drill=False):
    """Reconstruct outstanding work from the room, including after a restart."""
    planner, builder = ids["Planner"], ids["Builder"]
    watch = ids.get("Watchdog")
    pending = {}
    alerts = []
    for m in sorted(messages, key=timestamp):
        sender, text = m["sender_id"], m["content"]
        targets = recipients(m)
        if sender == planner and re.match(r"^(?:@\[\[[^]]+\]\]\s*)?FINAL HANDOVER\b", text, re.I):
            return "done"
        if sender == watch:
            alerts.append(m)
            continue
        # An unsolicited status copy does not create or complete an assignment.
        if m.get("sender_type") == "Agent" and not has_next(m):
            continue
        pending.pop(sender, None)
        for seat in targets.intersection(ids.values()) - {watch, sender}:
            # Re-sending the same unfinished assignment does not reset its timer.
            pending.setdefault(seat, m)
    if builder in pending:
        start = timestamp(pending[builder])
        for err in sorted(errors, key=timestamp, reverse=True):
            if err["sender_id"] == builder and timestamp(err) >= start and QUOTA.search(err["content"]):
                key = "QUOTA " + err["id"]
                if not any(key in a["content"] for a in alerts):
                    return key
                # A reassignment following this alert retires the original owner.
                if any(m["sender_id"] == planner and timestamp(m) > timestamp(err)
                       and ids.get("Builder-2") in recipients(m) for m in messages):
                    pending.pop(builder)
                break
    if sum("SILENCE " in a["content"] and now - timestamp(a) < 3600 for a in alerts) >= 3:
        return None
    for seat, task in sorted(pending.items(), key=lambda item: timestamp(item[1])):
        name = next(name for name, ident in ids.items() if ident == seat)
        key = f"SILENCE {name} {task['id']}"
        prior = [a for a in alerts if key in a["content"]]
        last = timestamp(prior[-1] if prior else task)
        interval = 60 if drill and seat == builder else 300
        if len(prior) < 2 and now - last >= interval:
            return f"{key} strike {len(prior)+1}"
    return None


def alert(planner, reason):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", planner):
        raise ValueError("expected the Planner owner/handle")
    action = "Check the assignment and apply the failover rules if still current."
    if reason.startswith("SILENCE ") and reason.endswith(" strike 1"):
        action = "If still pending, resend the assignment to its owner now in a fresh message labeled RESEND. Do not just log it."
    elif reason.startswith("QUOTA ") or reason.startswith("SILENCE Builder ") and reason.endswith(" strike 2"):
        action = "If still pending, retire Builder and explicitly reassign source to Builder-2 now, or record the missing standby."
    return (f"STAGE: Active handoff\nSTATUS: BLOCKED\nEVIDENCE: {reason}\n"
            f"NOTES: Check current ownership and remaining budget.\n"
            f"NEXT: @{planner} {action}")


def handover(text):
    return bool(re.search(r"(?m)^[ \t]*(?:#{1,6}[ \t]+)?FINAL HANDOVER[ \t]*$", text))


def completed(progress):
    """Only a committed handover can stop a live run. Ignore a draft or template."""
    if not progress or not progress.is_file() or not handover(progress.read_text()):
        return False
    result = subprocess.run(["git", "-C", str(progress.parent), "show", "HEAD:./" + progress.name],
                            capture_output=True, text=True, timeout=10)
    return result.returncode == 0 and handover(result.stdout)


def handover_time(progress):
    if not completed(progress):
        return None
    changed = subprocess.check_output(
        ["git", "-C", str(progress.parent), "log", "-1", "--format=%ct",
         "-G", "^[[:space:]]*(#+[[:space:]]+)?FINAL HANDOVER[[:space:]]*$", "--", progress.name],
        text=True, timeout=10).strip()
    return int(changed) if changed else None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("room", type=UUID)
    p.add_argument("--send", action="store_true")
    p.add_argument("--practice-drill", action="store_true", help="Practice only, shorten Builder silence to 60 seconds")
    p.add_argument("--until", help="ISO deadline with timezone")
    p.add_argument("--progress", type=Path)
    args = p.parse_args()
    room = str(args.room)
    session = SESSION if args.send else "factory-planner"
    peers = json.loads(band("chat", "participants", "--session", session, room, "--json"))
    ids = {}
    for peer in peers:
        if peer["kind"] == "Agent":
            if peer["name"] in ids:
                p.error("duplicate seat name")
            ids[peer["name"]] = peer["id"]
    if not {"Planner", "Builder"} <= ids.keys():
        p.error("missing Planner or Builder")
    if args.send:
        if not args.until or not args.progress or "Watchdog" not in ids:
            p.error("live practice requires Watchdog membership, --until and --progress")
        deadline = datetime.fromisoformat(args.until)
        if deadline.tzinfo is None:
            p.error("deadline needs a timezone")
    handle = next(peer["handle"] for peer in peers if peer["id"] == ids["Planner"])
    sent = set()
    error_cache, text_cache = {}, {}
    while not args.send or time.time() < deadline.timestamp():
        try:
            if completed(args.progress):
                print("committed handover", flush=True)
                return
            errors = events(room, "error", error_cache)
            messages = events(room, "text", text_cache)
        except (subprocess.SubprocessError, ValueError, OSError):
            if not args.send:
                raise
            print("BAND read failed, retrying", flush=True)
            time.sleep(15)
            continue
        reason = decision(messages, errors, ids, time.time(), args.practice_drill)
        if not args.send:
            print(reason or "no alert")
            return
        if reason == "done":
            # Wait for Git to confirm the terminal record, even after a chat post.
            time.sleep(15)
            continue
        if reason and reason not in sent and time.time() < deadline.timestamp():
            try:
                band("send", "--session", SESSION, room, alert(handle, reason))
            except subprocess.SubprocessError:
                print("Alert delivery failed, checking room before retry", flush=True)
                time.sleep(30)
                continue
            sent.add(reason)
            print(reason, flush=True)
        time.sleep(15)
    finished = handover_time(args.progress)
    if finished is not None and finished <= deadline.timestamp():
        print("committed handover", flush=True)
        return
    p.exit(1, "Deadline reached without an on-time committed handover. Check BAND and Git before reporting success.\n")


if __name__ == "__main__":
    main()
