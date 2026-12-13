# Room evidence

Keep each rehearsal separate. The CLI exporter saves text posts only. It excludes tool payloads, internal reasoning, attachments and provider logs. It abbreviates the home path and replaces personal sender names with Operator. Its credential pattern catches common formats only. Review every line privately before publishing.

From the repository root, use the actual room UUID and a new filename.

```sh
mkdir -p recordings
python3 -B tools/export_room.py "$ROOM" recordings/run-text.json
python3 -B tools/audit_handoffs.py "$ROOM"
```

Save the original BAND export and a real screen recording separately. Confirm which format organizers require. Keep private data out of the recording and public repository. A replay built from the text export is useful for review but does not establish that the room was filmed live.

By default a suspected credential blocks the entire export. For private review, add `--omit-flagged` to replace every flagged message body with an omission notice. This produces an incomplete transcript. Keep the original evidence private.
