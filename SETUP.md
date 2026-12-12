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

4. Save the four as Dark Factory Practice. In team guidelines, give both foundations to Builder in sequence through Checker and Planner. Without Debugger, the owner plans the hardening retry. Planner creates missing control files during Recon. End the final handover without waking another agent.
5. Add the team to one fresh room. Confirm your own account and the four seats appear. Check execution events are visible. Keep prompts for access outside the workspace. Verify Git commits and tags work in the rehearsal before relying on unattended operation.

## First check without Docker

In the practice room, select Planner from the mention picker and send this synthetic diagnostic when ready.

> @Planner Practice routing check only. Do not start a job, edit files, create tags or run Docker. Report your working directory and ask Builder to do the same. Pass this instruction along through Checker and Gatekeeper in order. Gatekeeper returns the four paths to Planner. Planner reports whether all four match and stops.

Look for four identical service paths, one handoff per turn and no pending approvals. This checks routing only.

## Offline rehearsal

1. On the rehearsal Mac use `colima start factory --activate=false` if stopped. Run `export DOCKER_CONTEXT=colima-factory` for this terminal only. In BAND, specify `docker --context colima-factory` for every Docker command in the practice job. Check `docker context show`, `docker ps` and `docker image ls`. If Colima reports storage I/O errors, preserve other workloads and back up important data before maintenance. Avoid pruning or deleting the VM. Resume only after reads and writes work.
2. Cache a small test image with `docker pull busybox:1.37`. Verify `docker run --rm --pull=never --network=none busybox:1.37 echo offline` prints offline.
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
