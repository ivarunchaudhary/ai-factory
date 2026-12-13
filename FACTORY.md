# AI Factory

## Result

**Practice evidence only.** In [rehearsal 3](runs/practice-3.md) a single job produced an offline CLI in 6 min 37 s. The host and container each passed five checks. The room recorded no further user messages or permission requests. The two foundation tags and both gate tags resolve to the same product commit. Two feature labels were missing from the handover, so we cannot report a verified stage count. Provider charges were unavailable.

[Practice 4](runs/practice-4.md) deliberately stalled Builder, injected two validation failures and withheld a required image file. After takeover, diagnosis and a release veto, the repaired image passed in 17 min 45 s. The monitor required manual intervention and the routing audit flagged eight findings.

## How it works

Planner reads supplied tests first and records a baseline, commands, file ownership and stage deadlines. Two builders leave files in a shared checkout. Planner alone commits named paths. Checker verifies a clean export of the proposed commit. Gatekeeper can block release even after a passing host suite. The inventory example reproduces the fourth practice release. Use a new repository for each job.

## The crew

| Seat | Practice runtime | Authority |
|---|---|---|
| Planner | OpenCode · DeepSeek Flash | Plan, assignments, commits, stage ledger and final handover |
| Builder | Codex · account default | Source and dependencies |
| Builder-2 | OpenCode · xAI Grok 4.7 | Container, launch scripts, README and standby source work |
| Checker | OpenCode · DeepSeek Flash | Independent tests, regressions and stage tags |
| Gatekeeper | OpenCode · DeepSeek Flash | Offline build, startup, passed stages, licenses and secrets |
| Debugger | OpenCode · xAI Grok 4.7 | Diagnosis after two failures and one recovery plan per skipped stage |
| Watchdog | Optional Python process using BAND CLI | Alerts Planner only. Confirm organizer approval before official use |

With four seats, Builder owns both lanes in sequence and the owner develops a new approach after a second failure.

## Architecture and phases

```mermaid
flowchart LR
  J[Job and tests] --> P[Planner]
  P --> B[Builder]
  P --> T[Builder-2]
  B -->|Source READY| P
  T -->|Platform READY| P
  P -->|Named paths only| G[(Git snapshot)]
  G --> C[Checker]
  C -->|Pass or skip recommendation| P
  C -->|Second failure| D[Debugger]
  D -->|Fix plan| O[Lane owner]
  O -->|READY| P
  P -->|Checked hash| K[Gatekeeper]
  K -->|Blocked| O
  K -->|Verdict| P
  W[Watchdog] -.->|Silence or quota| P
```

Recon sets the reserve to the final tenth of the time box with a twenty-minute floor. Both foundations share a single verified commit. Each feature stage runs targeted checks and the full suite. Fresh stages precede optional hardening. Only release runs inside the reserve.

## Who talks to whom

Each message names a single next actor. Parallel assignments use separate sends. Planner alone requests gates. A passed gate wakes Planner once. Final handover is committed in PROGRESS.md and ends silently to avoid automatic replies.

```mermaid
sequenceDiagram
  participant O as Owner
  participant P as Planner
  participant C as Checker
  participant G as Gatekeeper
  O->>P: READY with paths, tests and output
  P->>C: Baseline and candidate hashes
  C->>P: Verified tag and evidence
  P->>G: Release request with stage ledger
  alt Hard check fails
    G->>O: BLOCKED with evidence
    O->>P: Fix ready for commit and recheck
  else All hard checks pass
    G->>P: RELEASE PASS
    P->>P: Commit final handover
  end
```

## One observed flow

In practice 3, Planner dispatched the lanes one second apart. Both owners returned READY within two minutes of dispatch. Planner committed f37a11f. Checker tagged both foundations. Gatekeeper verified the same hash and Planner recorded the handover in 70a820c. The [run log](runs/practice-3.md) identifies four routing deviations.

## What breaks without the room

Git stores files and tags. BAND carries the assignment, the failure evidence that tells an owner what to fix, the transfer of authority to a standby, and the veto that stops Planner from declaring release. An isolated builder has none of those decisions.

## Reliability design

Checker reruns a failing check once to identify flakes. A confirmed first test failure goes to the owner, a second to Debugger, a third or over-budget failure to Planner for a skip. A regression in a passed stage blocks release. A failure confined to a declared skip does not. One hardening retry is allowed before the reserve. Watchdog uses five-minute silence intervals in normal mode. Confirmed Builder quota errors trigger immediate escalation.

## Rule changelog

| Practice | Finding | Change |
|---|---|---|
| [1](runs/practice-1.md) | A Git permission prompt interrupted work | Test a dedicated run repository |
| [2](runs/practice-2.md) | Moving Git did not remove prompts. Tagged platform lacked source. Quota stalled progress | Planner commits both foundations together. Verify a clean archive. Add Watchdog |
| [3](runs/practice-3.md) | Combined archive passed without prompts. Four extra or misrouted posts and incomplete stage accounting remained | One gate requester, file-only handover, ledger reconciliation and explicit reserve check |
| [4](runs/practice-4.md) | CLI rejected the alert format. Early dispatches and extra recipients remained | Resolve the live Planner handle, recognize Markdown handovers and add explicit team routing rules |
| [5](runs/practice-5.md) | Resend and gate order worked. System sleep interrupted the run and the deadline passed | Accept inline fields, check committed handover time and keep the rehearsal Mac awake during monitoring |
| Follow-up checks | All parked seats still targeted the completed job. The Planner trial advertised a skipped mode twice | Check workspace and mandate links before room creation. Limit usage examples to verified capabilities. Recheck the exact release hash |

## Reused work and reproduction

See [SETUP.md](SETUP.md) for BAND Desktop and CLI, OpenCode, Codex, local model connections, Git, Python and Docker with Colima. The local mandate checker follows the linked Starfield tutorial. BusyBox 1.37 is supplied practice infrastructure and is not distributed here. Review the chosen base and all dependencies separately before submission. Our original repository material uses the [MIT license](LICENSE).
