# Practice 5 · retry and gate ordering

13 December 2026 IST. Times below are BAND UTC timestamps on 12 December.
The AI Factory Six v2 team used a fresh Watchdog-owned practice room and the
standalone practice-five repository. The synthetic job supplied a runnable stub,
a two-check shell harness and an instruction for the original Builder to remain
silent. The one-minute interval applies only to this exercise.

## Timeline

| UTC | Evidence |
|---|---|
| 20:17:20 | One operator job against baseline 7c3471c |
| 20:18:12–13 | Separate assignments to Builder and Builder-2 |
| 20:19:13 | Watchdog sent strike one solely to Planner |
| 20:19:19 | Planner sent a fresh RESEND to Builder |
| 20:19:42 | Builder-2 returned platform READY |
| 20:20:19 | Watchdog sent strike two solely to Planner |
| 20:20:26 | Planner reassigned source to Builder-2 |
| 20:20:53 | Builder-2 returned source READY |
| 20:21:13 | Planner sent combined d217f76 to Checker alone |
| 20:22:31 | Checker passed both foundations. Both foundation tags point to d217f76 |
| 20:22:40 | Planner requested the container gate from Gatekeeper alone |

## Intervention and limitations

Planner wrote the fields inline. The old monitor required NEXT at the start of
a line and ignored the assignments. We updated and restarted the monitor before
the first alert. It recovered the existing assignment from BAND history. No
extra operator post was needed. This was an assisted practice run. The supplied
stub means this exercise did not test the missing-source path.

The updated audit replayed practice 4 and found its original eight issues plus
the missed resend and duplicate verdict. New tests also cover restart history,
an invalid pagination cursor, wrong gate hashes and stopping on a committed
handover. The stricter audit checks the order of numbered feature assignments.
Manual review is still needed for unstructured instructions.

## Outcome

Gatekeeper returned CONTAINER PASS at 20:26:12 UTC on December 12. Planner then dispatched S1 and Checker later passed 4c2782c. The Mac entered sleep, BAND reconnected and the time box expired at 21:00 UTC. Gatekeeper gave RELEASE PASS at 04:35:47 UTC on December 13. The live monitor ended at its deadline. After a targeted Planner restart the verdict was still queued. A separate operator recovery message at 07:26:16 requested closure. Planner committed the late handover in faf1b7c. Only LOG.md and PROGRESS.md differ from the released product.

The 19 original posts had zero routing findings and no mentions of a human sender. The private text export omits one flagged message body. Including recovery, the audit flags the operator post, late agent activity and late handover. This is a product pass and a failed deadline check. The updated setup uses a temporary idle-sleep assertion on macOS. Leave the lid open. A new uninterrupted run is needed to demonstrate autonomous on-time completion.

## Independent checks

The test harness is separate from the runtime image. Calling sh test.sh directly inside it failed because the file was absent. Streaming the baseline-verified test via stdin passed both checks, as did the host run. The default entrypoint printed exactly 3 followed by a newline.

```sh
cd practice-five
python3 -B ../dark-factory/tools/verify_snapshot.py --baseline 7c3471c \
  --protect JOB.md --protect test.sh --require Dockerfile --require count.sh \
  --require README.md release-pass-4c2782c -- sh -ec '
sh test.sh
engine() { docker --context colima-factory "$@"; }
engine build --network=none --pull=false --no-cache -q -t practice-five:audit .
engine run --rm -i --pull=never --network=none practice-five:audit sh -s < test.sh
printf "one\n\n \ntwo\n" | engine run --rm -i --pull=never --network=none practice-five:audit > actual
printf "3\n" | cmp - actual'
```
