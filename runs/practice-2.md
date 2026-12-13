# Practice 2 · six-seat CLI rehearsal

13 December 2026 IST. Times below are BAND timestamps on 12 December UTC.
The separate local repository is ../../practice-two. The supplied job and four test groups start at 65075a0. No official task was used.

## Timeline

- 18:36:40 — Practice job posted. All four groups initially failed. Planner mapped count, unique, invalid and frequency to S1–S4 and all container modes to S5.
- 18:38:32 — Builder requested Git approval despite the repository being rooted in its working directory. Planner denied it at 18:38:39 and waived the commit. No permanent grant was made.
- 18:41:24 — Gatekeeper passed c935279. Both foundation tags and container-pass-gate lack tally.sh. An independent offline build of that archive failed at COPY. Do not use those tags for rollback.
- S1 at 7ebd66c, S2 and S3 at ae433c7, S4 at 1c88fae. Tests repeated on each clean snapshot confirmed its passed groups. The original S1 commit was replaced locally.
- 18:45:49 — Codex reported a usage limit during S4. The room stalled. At 19:02:14 a human-account resume message broke the silence. Planner reassigned the same step to Builder at 19:02:52. No automated failover was demonstrated.
- 19:04:49 — Checker reported S4 passed on attempt two. All four groups passed in a clean archive of 1c88fae on the host and in the offline image. The default entrypoint printed a 1 and b 2 on separate lines for input a b b.

## Independent verification

From the standalone practice repository, use a fresh temporary directory and a distinct local image tag.

```sh
git diff --exit-code 65075a0 -- test.sh JOB.md
rev=1c88fae
d=$(mktemp -d)
git archive "$rev" | tar -x -C "$d"
cd "$d"
sh test.sh
tag="practice-two:audit-$rev"
docker --context colima-factory build --network=none --pull=false --no-cache -q -t "$tag" .
docker --context colima-factory run --rm --pull=never --network=none -i --entrypoint sh "$tag" -s < test.sh
printf 'a b b\n' | docker --context colima-factory run --rm --pull=never --network=none -i "$tag" frequency
```

## Retrospective

- **Automation failed.** One Git prompt, a human resume, duplicate handoffs and messages with multiple recipients. Audit actual BAND recipients. Only the seat owing the next action should be notified.
- **Verification failed at foundation.** Require builders to supply a commit and verify the exact Git archive before tagging. A missing source file must block the gate. Keep Checker independent of commit creation.
- **Recovery gap.** Treat provider exhaustion as a distinct failure. Rehearse a bounded handoff to the standby builder and verify the handoff from room events before relying on it.

## Outcome

Checker passed S5 at 19:06:52. Gatekeeper issued RELEASE PASS at 19:08:04. Planner posted the handover at 19:08:28, 31 min 48 s after kickoff. Both foundations and all five stages were reported passed, with no skips. The release tag release-pass-S5 points to 1c88fae. The final snapshot passed independently. The foundation verdicts remain unreliable.

The room contained 18 messages with multiple recipients. One permission request was found across six agents. PLAN.md, PROGRESS.md and LOG.md remained untracked at handover. Gatekeeper treated the BusyBox GPL base as non-blocking for practice. Official eligibility was not established by this drill.

## Fix verification

- The six live-linked mandate files now route READY through Planner for named-path commits. No permission grants were broadened. A new room is required to validate runtime behavior.
- Replaying the BAND error at 18:45:49 produced a quota alert. Replaying the completed room returned done. No live alerts were sent.
- The recipient audit reproduced all 18 multiple-recipient messages and found one additional terminal mention. Three messages included the human sender.
- The archive verifier blocked c935279 for missing tally.sh and passed all four groups at release-pass-S5. Historical tags were preserved.
- The saved Factory Six + Watchdog practice team includes the dedicated Watchdog identity. The monitor requires a room, deadline and explicit live launch. Verify delivery, actual reassignment, zero prompts and single-recipient handoffs in a fresh rehearsal.
