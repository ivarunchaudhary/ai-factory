# AI Factory

AI Factory is a Dark Factory Hackathon rehearsal kit for coordinating coding agents in a BAND room. Agents use reusable role instructions, a shared workspace, and test evidence to move a task from planning through release. The kit supports four core seats and a six-seat setup that adds a second builder and a debugger.

## How a run works

| Seat | Responsibility |
| --- | --- |
| [Planner](mandates/planner.md) | Maps stages to tests, assigns work, and maintains the plan, progress record, and run log. |
| [Builder](mandates/builder.md) | Implements and tests the service. In a four-seat run, also handles the platform work. |
| [Checker](mandates/checker.md) | Independently verifies builder handoffs and records passing stages with Git tags. |
| [Gatekeeper](mandates/gatekeeper.md) | Checks offline container behavior and reviews the release. |
| [Builder-2](mandates/builder-2.md) | Owns container and platform work and can take over the source lane if needed. |
| [Debugger](mandates/debugger.md) | Diagnoses repeated failures and helps retry skipped stages during hardening. |

The Planner starts with recon, then routes foundation and stage work through the builders and Checker. The Gatekeeper checks the container foundation and gives the final release verdict after stage work and hardening.

## Quick start

Clone the repository and check the mandates. The local checks require Git and Python 3.11.4 or newer.

```sh
git clone https://github.com/ivarunchaudhary/ai-factory.git
cd ai-factory
python3 tools/check_mandate.py mandates/*.md
python3 -B tools/test_rehearsal.py
```

To reproduce the agent team, follow the [setup guide](SETUP.md). It covers the BAND room, Codex and OpenCode connections, and a routing check that can run before setting up Docker. Use synthetic tasks for practice.

### Check offline Docker

With an isolated Docker context named `colima-factory`, cache the base image while online, then run the probe. For a different context, pass its name as the first argument to the script and use the same context when pulling the image.

```sh
docker --context colima-factory pull busybox:1.37
bash tools/check_docker.sh colima-factory
```

The probe builds a temporary image without network access or build cache, starts a container with networking and pulls disabled, and checks its output.

## Repository guide

| Path | Contents |
| --- | --- |
| [SETUP.md](SETUP.md) | Team configuration, routing check, and offline rehearsal steps. |
| [mandates/](mandates/) | Copyable instructions for all six agent seats. |
| [tools/](tools/) | Mandate checker and isolated Docker probe. |
| [runs/](runs/) | Run evidence, commands, and retrospective notes. |
| [`.githooks/`](.githooks/) | Optional pre-commit mandate validation. |

The setup guide creates `service/` as the shared working directory for a run.

## Practice status

Read [FACTORY.md](FACTORY.md) for diagrams, failure rules and observed results. [Rehearsal 3](runs/practice-3.md) reached an offline release with no additional user messages or permission prompts. The routing audit still found four deviations. The [controlled exercise](drills/inventory/JOB.md) deliberately injects faults and must stay outside any official workspace.

[Evidence guide](room-export/README.md) · [MIT license](LICENSE)

[Recovery drill results](runs/practice-4.md) · [Rehearsal slides](presentation/practice-deck.pdf) · [Video plan](presentation/storyboard.md)
