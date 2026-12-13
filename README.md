# AI Factory

Six coding agents coordinate in a BAND Desktop room to turn one job into a tested, offline container. Two builders share a checkout, one Planner commits their work, and two reviewers independently verify the same Git snapshot.

[Factory design](FACTORY.md) · [Setup](SETUP.md) · [Agent mandates](mandates/) · [Recovery drill](runs/practice-4.md) · [MIT license](LICENSE)

> **Dark Factory Hackathon · Pre-kickoff build**
>
> This repository contains the reusable factory and synthetic rehearsals. The [official event](https://starfieldlabs.ai/ai-hackathons/dark-factory-hackathon) opens December 14, 2026 at 17:00 UTC. The competition service, producing-room export and recorded walkthrough must come from the official run.

## Try the output

The [inventory example](examples/inventory/) is the product from our fourth rehearsal. It sums signed stock changes, sorts items by name and rejects malformed rows without printing partial results. Run it with a POSIX shell, awk and standard Unix utilities. No model credentials or BAND account are needed.

```sh
git clone https://github.com/ivarunchaudhary/ai-factory.git
cd ai-factory
printf 'pear,2\napple,4\npear,-3\napple,+5\n' | sh examples/inventory/stock.sh
sh examples/inventory/test.sh
```

Expected output

```text
apple,9
pear,-1
totals PASS
validation PASS
```

### Verify the container offline

Cache the base image once while connected. Use a local Docker engine with the image available to its builder. The remaining commands disable networking and image pulls.

```sh
docker pull busybox:1.37
docker build --pull=false --network=none --no-cache -t ai-factory:inventory examples/inventory
printf 'pear,2\npear,-3\n' | docker run --rm -i --pull=never --network=none ai-factory:inventory
docker run --rm --pull=never --network=none --entrypoint sh ai-factory:inventory test.sh
docker run --rm --pull=never --network=none --entrypoint cat ai-factory:inventory /etc/stock-version
```

The default command should print `pear,-1`. Both test groups should pass, and the release marker should read `v1`. That last check caught a packaging defect after the feature tests had passed.

## How the room works

```mermaid
flowchart LR
    Job --> P[Planner]
    P --> B[Builder]
    P --> T[Builder-2]
    B -->|Source ready| P
    T -->|Platform ready| P
    P -->|Commit hash| C[Checker]
    C -->|Verified| P
    C -->|Second failure| D[Debugger]
    D -->|Repair plan| B
    D -->|Repair plan| T
    P -->|Verified hash| G[Gatekeeper]
    G -->|Pass| P
    G -->|Block| B
    G -->|Block| T
```

| Seat | Responsibility |
|---|---|
| [Planner](mandates/planner.md) | Reads tests, assigns stages, commits named files and records the handover. |
| [Builder](mandates/builder.md) | Implements product code and runs targeted checks. |
| [Builder-2](mandates/builder-2.md) | Builds the container and documentation. Takes over source work when reassigned. |
| [Checker](mandates/checker.md) | Retests a clean archive, checks for regressions and tags verified commits. |
| [Debugger](mandates/debugger.md) | Diagnoses repeated failures and gives the owner a repair plan. |
| [Gatekeeper](mandates/gatekeeper.md) | Tests the offline image and blocks release on a failed hard check. |

The four-seat configuration combines both builder lanes and gives diagnosis to the owner. The optional [Watchdog](tools/watchdog.py) alerts Planner about silence or quota errors during practice. Its eligibility for the competition still needs confirmation.

## What the rehearsals proved

| Run | Observed result | Limitation |
|---|---|---|
| [3 · Combined snapshot](runs/practice-3.md) | Five checks passed on the host and in the image. No additional operator posts or permission prompts. | Four routing issues and incomplete stage accounting. |
| [4 · Recovery](runs/practice-4.md) | Builder takeover, two failed attempts, Debugger repair, a release veto and a successful recheck in 17 min 45 s. | Deliberately injected faults. The monitor required a restart. |
| [5 · Handoff order](runs/practice-5.md) | Correct resend, reassignment and gate order. Both feature checks passed offline. | Machine sleep interrupted the run. The handover was late and required operator recovery. |

Run logs reference separate rehearsal repositories. The inventory example includes the original Dockerfile, implementation and tests from product snapshot `ae87d1c`. The [fault schedule](drills/inventory/JOB.md) is for practice only.

## Test the factory

Use Git and Python 3.11.4 or newer. The factory tests use the standard library and temporary Git repositories.

```sh
python3 -B tools/check_mandate.py mandates/*.md
python3 -B tools/test_rehearsal.py
```

Before creating a practice room, run `python3 -B tools/preflight.py "$run"` with the path of the new job repository. Add `--seats 4` for a smaller team. This reads parked BAND templates and Git state without sending a message or invoking a model. It flags old run files, pending changes, incorrect workspace paths and stale instruction links. It cannot verify live room permissions or remaining provider credit.

The mandate scan checks generic wording and structure. The tests cover missing files, protected tests, tag reuse, retries, gate verdicts, credential filtering and late handovers. See [SETUP.md](SETUP.md) for live agents, the [room evidence guide](room-export/README.md) for exports and the [practice slides](presentation/practice-deck.pdf) for a walkthrough. The [recording plan](presentation/storyboard.md) and [submission checklist](presentation/submission-draft.md) describe the remaining evidence.
