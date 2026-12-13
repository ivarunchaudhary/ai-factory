# Dark Factory Practice

Use synthetic tasks only. Keep secrets and personal files out of the workspace.

## Reproduce the team

1. Install BAND Desktop, OpenCode, Codex, Git and Docker. Sign in to BAND and Codex. Connect DeepSeek and xAI through OpenCode. New sessions may use paid credits or subscription quota. Run `band preflight`, `codex login status` and `opencode models opencode`. Confirm the practice model is listed.
2. From the repository root, run `mkdir -p service`. Use its absolute path as the working folder for every seat. Keep the mandates in the sibling mandates directory. Each already includes the room rules.
3. Create the following agents only if missing. Check `band list` and `band team list` first.

| Seat | Runtime | Model or connection | Instructions |
|---|---|---|---|
| Planner | OpenCode | deepseek/deepseek-flash | mandates/planner.md |
| Builder | Codex | Account default, stdio, workspace-write | mandates/builder.md |
| Checker | OpenCode | deepseek/deepseek-flash | mandates/checker.md |
| Gatekeeper | OpenCode | deepseek/deepseek-flash | mandates/gatekeeper.md |

For Dark Factory Six, also add Builder-2 and Debugger with OpenCode, xai/grok-4.7 and their corresponding mandate files. Run source and platform foundations in parallel with separate mentions. Use the same workspace only for one run at a time. Existing sessions may retain older models.

4. Save the four as Dark Factory Practice. In team guidelines, give both foundations to Builder in sequence through Planner and verify the combined commit through Checker. Without Debugger, the owner plans the hardening retry. Planner creates missing control files during Recon. End the final handover without waking another agent.
5. Add the team to one fresh room. Confirm your own account and the four seats appear. Check execution events are visible. Keep prompts for access outside the workspace. Verify Git commits and tags work in the rehearsal before relying on unattended operation.

## First check without Docker

In the practice room, select Planner from the mention picker and send this synthetic diagnostic when ready.

> @Planner Practice routing check only. Do not start a job, edit files, create tags or run Docker. Report your working directory and ask Builder to do the same. Pass this instruction along through Checker and Gatekeeper in order. Gatekeeper returns the four paths to Planner. Planner reports whether all four match and stops.

Look for four identical service paths, one handoff per turn and no pending approvals. This checks routing only.

## Offline rehearsal

1. On the rehearsal Mac use `colima start factory --activate=false` if stopped. Run `export DOCKER_CONTEXT=colima-factory` for this terminal only. In BAND, specify `docker --context colima-factory` for every Docker command in the practice job. Check `docker context show`, `docker ps` and `docker image ls`. If Colima reports storage I/O errors, preserve other workloads and back up important data before maintenance. Avoid pruning or deleting the VM. Resume only after reads and writes work.
2. Cache a small test image with `docker --context colima-factory pull busybox:1.37`. Verify `docker --context colima-factory run --rm --pull=never --network=none busybox:1.37 echo offline` prints offline.
   Run `bash tools/check_docker.sh` from the repository root to test an uncached build and offline startup.
3. Use a fresh practice room with the same team. Set a deadline an hour ahead with a time zone. Select Planner and replace the deadline below.

> @Planner Practice job. Every seat must use docker --context colima-factory for all Docker commands. Create a shell script hello.sh that prints hello and a test.sh that checks the exact output. Test with sh test.sh. Build and run offline using the cached BusyBox image. Hand over by <deadline and time zone>. Require Gatekeeper RELEASE PASS.

4. Verify both foundations go through Checker, then Gatekeeper checks the container. Confirm the stage tag, offline test output and release verdict. Check `git log -- service/PLAN.md service/PROGRESS.md service/LOG.md` from the repository root against room events. Record the outcome under runs/.
5. Keep practice work separate from the official workspace. Before kickoff, validate the mandates with the Starfield checker, verify the intended model accounts, test room export and recording, and repeat with a clean working directory.


## Local mandate checks

Run `python3 tools/check_mandate.py mandates/*.md` from the repository root. This local implementation follows the [Starfield guide](https://starfieldlabs.ai/ai-tutorials/write-agent-mandate-ai-hackathon-team) and checks room rules too. Review the text manually for task details. To enable the hook in a fresh clone run `git config --local core.hooksPath .githooks`.

## BAND 0.6.3 with OpenCode 1.18.15 on Apple Silicon

If the room queues a message and the OpenCode startup error names OPENCODE_CONFIG_CONTENT, check whether BAND supplied skills as an array. The local launcher in tools/band_opencode.py converts that array to the paths field and leaves other fields alone. It expects /opt/homebrew/bin/opencode.

For this rehearsal the executable copy lives at ../.local-band/opencode so it stays available across branch switches. From this repository root, use the following for each affected factory seat, replacing factory-planner with the correct session name. Apply changes before creating a new room. Restart an existing session only when idle.

```sh
mkdir -p ../.local-band
install -m 700 tools/band_opencode.py ../.local-band/opencode
band runtime template set --session factory-planner --spawn-command "$(cd ../.local-band && pwd)/opencode"
```

To restore the original launcher, set the spawn command to /opt/homebrew/bin/opencode.

## Rehearsal 3 safeguards

Use **AI Factory Six v2** in a fresh room created by the identity-only Watchdog. BAND 0.6.3 rejects a parked terminal peer without an active session and a terminal already driving another room. The saved seven-member team cannot bootstrap this setup. The earlier rooms are historical evidence. Use a clean checkout containing the synthetic job and tests committed at baseline. Confirm the six parked templates point at the new workspace before adding the team. Changing a template affects new rooms only. Keep Builder in workspace-write.

1. Confirm the live mandate paths with `band agent instructions show --session factory-builder --reveal` and repeat for the other seats. Run `python3 -B tools/test_rehearsal.py` from the factory repo.
2. Have Planner record the baseline hash. Both builders send READY with exact paths. Planner commits only those files together using literal pathspecs, then routes the combined hash to Checker. A failed commit blocks the handoff. Commit control files separately and retain the verified product hash across control updates.
3. Checker and Gatekeeper each verify an empty extraction. The helper uses Python 3.11.4 or newer. Run it from the run repository root. Specify each protected test file or directory and each required input. For a monorepo, include the service prefix in paths and have the check command change into that directory. The example below is for the standalone second rehearsal.

```sh
python3 -B ../dark-factory/tools/verify_snapshot.py --baseline 65075a0 --protect test.sh --protect JOB.md --require tally.sh --require run.sh --require Dockerfile release-pass-S5 -- sh test.sh
```

The helper runs the supplied command in the extracted tree. Use trusted commands only. It does not sandbox programs. Add `--tag NAME` before the candidate only when the command covers every check needed for that tag. Gatekeeper must run the offline build and checks on the same extraction before tagging. A host-only check cannot grant a container pass.

4. Before posting a practice job, check that factory-watchdog has no active assignment with `band sessions --session factory-watchdog`. In the factory repo set OWNER to your BAND user UUID, PROGRESS to the absolute path of the fresh run’s PROGRESS.md and UNTIL to the ISO deadline with timezone. Use a new shell process so BAND tracks the actual monitor PID. This creates a room, adds only your account and the six practice seats, and starts one monitor. It does not post the job.

```sh
export OWNER PROGRESS UNTIL
sh -eu <<'MONITOR'
: "${OWNER:?}" "${PROGRESS:?}" "${UNTIL:?}"
python3 -B tools/preflight.py "$(dirname "$PROGRESS")"
band restart --session factory-watchdog
room=$(band chat new --session factory-watchdog)
echo "$room"
band attach --session factory-watchdog --host generic --host-pid $$ --host-session "watch-$room" --room "$room" --runtime attach-inbox
band chat add --session factory-watchdog "$room" "$OWNER"
band team add "AI Factory Six v2" --room "$room"
band room participants "$room"
# Keep the host awake for the lifetime of this monitor on macOS.
if [ "$(uname -s)" = Darwin ]; then
  caffeinate -i -w "$$" &
fi
exec python3 -B tools/watchdog.py "$room" --progress "$PROGRESS" --until "$UNTIL" --send
MONITOR
```

Keep this process running until handover. Leave the Mac plugged in with the lid open. The temporary caffeinate assertion prevents idle system sleep only. It ends with the monitor. The deadline stops monitoring, not BAND agents. A timeout without a committed handover returns a failure. In another terminal set ROOM to the printed UUID. Run `python3 -B tools/watchdog.py "$ROOM"` for a read-only check. Confirm all seven agents and only your own user appear before posting a synthetic task.

The monitor reads the text and error history on startup. Every 15 seconds it fetches newer pages up to the previous event. Restarting reconstructs the outstanding assignments from the room. It sends a fixed alert only to Planner using the factory-watchdog agent session. No job text or terminal output is relayed. A confirmed Builder quota error triggers an immediate alert. Silence alerts are five minutes apart, twice per outstanding assignment and capped at three silence alerts per hour. Planner checks the owner and current budget before switching lanes. A committed FINAL HANDOVER line or uppercase Markdown heading in PROGRESS.md stops the monitor. A draft or message alone does not close a live monitor. The deadline always ends monitoring. Confirm organizer approval before any official use.

5. Inspect the real recipients in BAND, including automatic replies. Each handoff needs exactly one intended agent. Two parallel tasks need separate messages. Check the permission history for each session and the room export for extra user turns. A passing product alone does not prove autonomy.

Run `python3 -B tools/audit_handoffs.py "$ROOM"` after handover. It reads all text pages and exits nonzero on multiple, missing, self or terminal mentions, missing NEXT lines, gate requests bypassing Planner, repeated identical messages, mentions of human senders, or a user post after the initial job. The audit also checks for a missed Builder resend, premature numbered stages, duplicate verdicts and full gate hashes. Write the candidate hash first in each gate request and verdict. Review informal stage labels, correctly addressed but unnecessary replies and any other ambiguities against the export manually.

## Planner selection

The rehearsed six-seat team uses DeepSeek Flash for Planner, Checker and Gatekeeper. All three consume the same provider balance. Check usage before starting a paid run. Codex handles source with High reasoning on the rehearsal Mac. Grok handles platform and diagnosis.

Hydrogen High is an experimental Planner candidate. The local ACP test used `agy acp`, model `gemini-4-hydrogen` and native ACP options `{"thought_level":"high"}`. BAND accepted the dry run. The mock inbox required an explicit message field. Confirm one actual recipient per send and silent turn endings in a separate practice room before switching. No automatic provider change occurs mid-run.

## Controlled recovery exercise

The saved team AI Factory Six v2 uses [team-guidelines.md](team-guidelines.md). On a second machine create a team with that name, select the six agents and paste the file into its guidelines. For each seat use the matching mandate as its linked instructions. Use one local repository for all six seats. The earlier service folder instructions describe the historical smoke test. Use the following for an isolated exercise.

```sh
set -e
run=$(mktemp -d "$HOME/factory-drill.XXXXXX")
cp drills/inventory/JOB.md drills/inventory/test.sh "$run/"
git -C "$run" init -b drill
git -C "$run" add -- JOB.md test.sh
git -C "$run" commit -m "Supply recovery exercise"
for seat in planner builder builder-2 checker gatekeeper debugger; do
  band runtime template set --session "factory-$seat" --spawn-cwd "$run"
done
export PROGRESS="$run/PROGRESS.md"
export UNTIL=$(python3 -c 'from datetime import datetime,timezone,timedelta; print((datetime.now(timezone.utc)+timedelta(hours=1)).isoformat())')
printf '%s\n' "$run" "$UNTIL"
```

Create factory-watchdog as an identity-only agent if absent. Use your own BAND UUID for OWNER. Follow the monitored-room steps above, adding `--practice-drill` to the monitor invocation only for this synthetic exercise. It reduces only the Builder silence interval to one minute. Watchdog must send to the live Planner owner/handle, which is resolved from membership. Never copy the deliberate faults into an official job.

Post one practice job to Planner with the displayed run directory and deadline, instruct all seats to follow the supplied practice schedule, use sh test.sh and keep all Docker operations on colima-factory offline. Wait for the committed handover. Compare BAND recipients, errors and times with PROGRESS.md and tags. Check that both failed validation attempts produced real output, Debugger diagnosed the failure and the blocked image lacked the release marker. Verify that only the fixed image passes the release check.

```sh
python3 -B tools/room_usage.py "$ROOM"
python3 -B tools/audit_handoffs.py "$ROOM" --progress "$PROGRESS" --until "$UNTIL"
mkdir -p recordings
python3 -B tools/export_room.py "$ROOM" recordings/drill.json
```

Usage reports are estimates for local sessions, not provider bills. A missing session or empty list means cost is unknown. Keep the original recordings private. See [the storyboard](presentation/storyboard.md) for recording and playback checks. To render the deck and replay from the repository root, install reportlab and Pillow in an isolated Python environment and install FFmpeg.

```sh
(cd presentation && python3 deck.py)
python3 presentation/replay.py recordings/drill.json recordings/drill.mp4
```

The replay uses macOS Courier New by default. On other systems specify a monospace TrueType font with `--font`. The output is an accelerated text review, not live footage.

## Independent release audit for the inventory exercise

From the independent exercise checkout, call the kit's drills/inventory/verify_release.sh with the baseline and candidate commits. Run only on trusted local practice code. For example, with the kit in a sibling directory, run `sh ../dark-factory/drills/inventory/verify_release.sh 5f3fe7b cd8ed2c`. That historical candidate must fail the version marker check. Supply the final product hash to check the fixed image. The script leaves the audit image in colima-factory for inspection.

## Handoff to a second Mac

For a private offline transfer, create a bundle from the kit repository using `git bundle create ../ai-factory-practice.bundle main HEAD`. Transfer it privately with the practice notes. Clone with `git clone ai-factory-practice.bundle ai-factory` and verify the commit with `git -C ai-factory rev-parse HEAD`. Run the Python tests and mandate scan in README.md before connecting any accounts. Install and authenticate providers separately. Never transfer provider profiles, credentials or working room sessions. Repeat the offline Docker probe and smoke test in a new room. Document the machine, commit, agent versions, pass counts and permission requests.
