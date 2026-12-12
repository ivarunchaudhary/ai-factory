# Practice 1 · six-seat BAND rehearsal

Machine A · practice/six-1 · 12 December 2026 · times from BAND in UTC

- **Routing** — 17:42:20 to 17:47:00. All six seats reported the same service directory after the OpenCode launcher fix in a280b1f.
- **Result** — Job at 17:47:15. Both foundations passed on attempt one. Gatekeeper issued CONTAINER PASS at 17:52:13 and RELEASE PASS at 17:52:51. Planner posted the final handover at 17:53:21 on 09b81fe, 6 min 6 s after job start. No skips or recoveries. Planner counted the foundations as the two stages. A separate feature loop and hardening retries remain untested.
- **Efficiency** — 5 min 36 s to release, 2 min 48 s per foundation averaged across the run. A malformed Planner message required a correction and Checker repeated its verdict. Exact wasted turns and costs were not measured.
- **Reliability** — One Git approval, zero switches, zero Watchdog nudges. No reported flaky checks, regressions or blocks. Tool calls appeared in the room. The zero-prompt and single-recipient requirements failed.
- **Evidence** — Test baseline c959f16. Platform 29e18a8. Combined code 34c288b. Release review 69bdb1b. Only Planner commits touched the three control files. BAND timestamps take precedence over out-of-order times in PROGRESS.md.
- **Scope** — Gatekeeper treated the BusyBox base license as a practice exception. Confirm acceptable base-image licensing separately before any official release.

## Independent verification

From the service folder, sh test.sh passed. The supplied test matched c959f16 byte for byte. From a temporary copy of the three committed inputs at container-pass, the following commands passed with a unique local image tag.

```sh
docker --context colima-factory build --pull=false --network=none --no-cache -q -t "$tag" .
docker --context colima-factory run --rm --pull=never --network=none "$tag"
docker --context colima-factory run --rm --pull=never --network=none "$tag" sh test.sh
```

The default command emitted exactly hello followed by one newline. The test printed PASS exact hello output.

## Retrospective

1. **Environment** — Builder needed a one-time permission to commit hello.sh because Git metadata lives above service. Before the next drill, test a dedicated practice checkout rooted at the builder workspace with a real commit. Keep approval controls in place.
2. **Handoffs** — Builder-2 mentioned two distinct recipients. Planner mentioned Gatekeeper on closing both the diagnostic and the job. Use a new message with one explicit recipient, avoid auto-reply mentions, and verify the actual recipient list. Use plain text or a body file for commands containing shell syntax.
3. **Verification** — stage-2-platform lacks hello.sh. It identifies a lane change only. Use container-pass at 34c288b for recovery. Require Checker to verify the exact combined commit in a clean checkout before designating any rollback tag.
