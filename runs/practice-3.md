# Practice 3 · six seats with Watchdog

13 December 2026 IST, local Mac. Times below are 12 December UTC.
Room `6b3ed7a2-0827-4375-8e49-471530f81de3` used the independent
`../../practice-three` repository. Baseline f9e6ca7 supplied JOB.md
and test.sh. This was a synthetic exercise. Provider cost was not measured.

## Timeline

- 19:22:59 — One job asked for the first character of an ASCII input line.
- 19:23:52 and 19:23:53 — Planner dispatched the two foundations separately.
- 19:24:51 and 19:25:30 — Builder and Builder-2 returned READY to Planner.
- 19:25:48 — Planner routed f37a11f to Checker. Both foundation tags resolve to that combined commit. The control files were committed separately.
- 19:25:57 — Planner also notified Builder-2 without assigning work. This extra message could start a false silence timer.

## Reproduce the independent foundation check

Run from the standalone practice repository. The same command accepts a release hash in place of f37a11f. The exercise treats the cached base image as supplied infrastructure.

```sh
python3 -B ../dark-factory/tools/verify_snapshot.py --baseline f9e6ca7 \
  --protect test.sh --protect JOB.md --require initial.sh --require Dockerfile \
  --require README.md f37a11f -- sh -ec '
sh test.sh
image=practice-three:audit-f37a11f
docker --context colima-factory build --pull=false --network=none --no-cache -q -t "$image" .
docker --context colima-factory run --rm --pull=never --network=none "$image" sh test.sh
printf "factory\n" | docker --context colima-factory run --rm -i --pull=never --network=none "$image" > actual
printf "f\n" | cmp - actual'
```

Five checks passed on the host and five inside the image. The entrypoint matched exactly.

## Outcome

Gatekeeper gave RELEASE PASS at 19:29:17. The handover was committed at 70a820c and posted at 19:29:36, about 6 min 37 s after kickoff. The foundation, container and release tags all identify f37a11f. Only LOG.md and PROGRESS.md changed after that snapshot. Both lanes passed on attempt one with no reported flaky checks or blocks. The two planned stage names were missing from the final accounting, so the evidence supports a product pass and an incomplete process check.

BAND recorded one human job, zero subsequent human messages and zero permission requests for this room across the six seats. Watchdog exited after handover. No quota or silence alert occurred, so live delivery and reassignment remain untested.

## Corrections for the next rehearsal

- Environment. The parked Watchdog could not join an existing room. Start with its own room and add Dark Factory Six. See SETUP.md.
- Wrong plan. The plan allocated Hardening until 19:52 despite a 19:45 reserve. Work ended early. Planner must check the cutoff during Recon and reconcile every planned stage before release.
- Waste. The recipient audit found four issues in 15 messages. Planner sent a status copy, Checker requested a gate directly, Gatekeeper sent a preview, and the terminal reply mentioned Gatekeeper. Require one complete verdict, Planner-only gate requests and a file-only final handover on this BAND version. Ignore status copies in the next monitor process.

The archived run remains unchanged. These mandate changes require a new rehearsal to assess compliance.

## Usage cross-check

Local OpenCode estimates for the room totaled about $1.22, including $0.124159 for three DeepSeek sessions and $1.098388 for Grok. The Codex session reported 554,322 input tokens including 505,984 cached, plus 1,543 output tokens. Its subscription charge and remaining quota were unavailable. The saved text export contained 15 messages. The 60-second practice replay decoded successfully.
