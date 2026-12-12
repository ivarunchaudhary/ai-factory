# Practice 4 · controlled recovery drill

13 December 2026 IST. Times below come from BAND on 12 December UTC. Room 75889aee-1533-413d-b02e-c7f9a09b06ac used an independent practice repository at ../../practice-four. The baseline was 5f3fe7b. The supplied [job](../drills/inventory/JOB.md) explicitly scheduled a silent primary, two wrong exit codes and an omitted release marker. These are controlled faults. The run is unsuitable as an official submission.

## Timeline

| Time UTC | Observation |
|---|---|
| 19:48:40 | One user job launched the drill. |
| 19:49:27 | Planner assigned the source lane. Builder simulated silence. |
| 19:50 | The Watchdog CLI rejected the raw UUID mention. We repaired and restarted the monitor during the exercise. This was an operator intervention outside the room. |
| 19:51:08 | First alert delivered solely to Planner. Planner logged the strike but omitted the resend. |
| 19:52:12 | Second alert delivered solely to Planner. The accelerated interval was one minute. |
| 19:52:20 | Planner assigned the source lane to Builder-2. |
| 19:52:58 | Planner addressed both Checker and Gatekeeper. Both foundation tags ultimately pointed to 7336a98. |
| 19:54:42–43 | Planner requested the container gate and dispatched totals before receiving a verdict. |
| 19:55:49 | Checker passed totals on 2649300. |
| 19:57:50 | Planner mentioned both Checker and Debugger after two deliberately failing validation results. |

## Independent reproduction

In the standalone drill repository, run the following loop. Both invocations must block. The host checks observed exit 0 on 2649300 and exit 1 on 8fdcf41. The contract required exit 2.

```sh
for rev in 2649300 8fdcf41; do
  python3 -B ../dark-factory/tools/verify_snapshot.py --baseline 5f3fe7b \
    --protect JOB.md --protect test.sh --require stock.sh "$rev" -- sh test.sh validation
done
```

## Environment check

An independent local clone of the kit at de2586d passed 14 tests, six mandate checks, the offline Docker probe, and host and image tests for the earlier hello fixture. This did not test a second machine.

At 19:58:04 Watchdog flagged the unanswered gate request. Planner resent it. Gatekeeper confirmed the foundation at 19:59:09. Debugger sent its repair plan to Builder-2 at 19:59:09. Checker passed the third validation attempt at 20:00:36. Both feature groups and the default entrypoint passed independently in the image at cd8ed2c. The following check then blocked that image because /etc/stock-version was absent.

```sh
sh ../dark-factory/drills/inventory/verify_release.sh 5f3fe7b cd8ed2c
```

## Offline release veto

- 20:02:47 — Checker confirmed packaging on d795f18.
- 20:03:46 — Gatekeeper issued BLOCKED for the missing version file. The release request incorrectly said the 20:28 reserve had begun. Use BAND UTC timestamps for elapsed time.
- 20:04:57 — Planner routed the corrected ae87d1c for verification.
- 20:05:35 — Checker passed the fix.

The independent check below passed both host groups, both in-image groups, the default entrypoint and the exact marker. JOB.md and test.sh were unchanged from baseline.

```sh
sh ../dark-factory/drills/inventory/verify_release.sh 5f3fe7b ae87d1c
git diff --exit-code 5f3fe7b ae87d1c -- JOB.md test.sh
```
