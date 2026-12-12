# Dark Factory Hackathon: Master Plan
**Version:** Dec 12, 2026 (final merged) · **Team:** 2 people
**Resources:** 2× Codex Plus · DeepSeek API (credits) · Grok via OpenCode (weekly limit) · OpenCode Zen free models
**Event:** Kick-off **Mon Dec 14, 10:30 PM IST** → Submissions close **Mon Dec 21, 10:30 PM IST**
**Goal:** pass as many stages as possible, with high app quality and clearly visible agent teamwork, and get disqualified for nothing.

---

## Table of contents
0. Strategy in 8 lines
1. Rules that decide everything
2. Models: who uses what
3. Factory Operating System (the mastermind)
4. Mandates (ready to paste)
5. Setup from scratch (includes generalization drills)
6. Day-by-day plan
7. Job message template
8. Kick-off questions
9. FACTORY.md template
10. Run log template
11. Video plan
12. PDF deck
13. Submission form + final checklist
14. Risks and fixes
15. Fair play
16. Build in public (optional)

---

## 0. Strategy in 8 lines

1. **Don't get disqualified.** Triple-check the 3 disqualifiers plus the eligibility and license rules.
2. **Never stall.** A finished run beats a perfect run that froze. Build in a standby builder, a Watchdog, retry limits and zero permission prompts.
3. **Adapt to any task automatically.** Generic mandates plus a Recon phase that writes a run profile, so the factory specializes itself at runtime.
4. **The tests are the spec.** Every stage is tied to its tests. Build only what passes them, and polish later.
5. **Bank stages early.** Foundation first, then small stages early. Skip a stage that keeps failing and retry it in Hardening.
6. **Make teamwork real and visible.** Evidence-only handoffs, separate lanes, a Debugger for a second opinion, and a Gatekeeper with a veto.
7. **Spend intelligence where it matters.** Codex builds source code, DeepSeek controls and verifies, and Grok handles platform work, diagnosis and backup.
8. **Iterate across 3 official runs.** Run a retrospective after each, add generic rules, submit the best run, and tell the story with numbers.

---

## 1. Rules that decide everything

### Event rules (Dark Factory page; these win if anything conflicts)
| Rule | What we do |
|---|---|
| **Eligibility: 18+** | Both members confirm they're 18 or older |
| Team of 1–6, free, online | 2 people, both on the Starfield team page |
| **At least 3 coding-agent seats in BAND Desktop**, each with its **own mandate file** | 6 seats, 6 mandate files |
| Seats can share a runtime and model; any runtime BAND supports, including SDK-built | Codex + OpenCode seats, plus a Python Watchdog |
| **Mandates must be generic.** No endpoint paths, field names, error codes or task details. Task details go only in the job message | Checker script + pre-commit hook + teammate review |
| **No human steering during the run** | Only the job message is typed. A touched run is never submitted |
| **Service builds and runs in a clean container with no outbound network** | Foundation phase + Gatekeeper veto + fresh-clone offline check |
| **Video must include the BAND room recording** | OBS records the whole run |
| **Public GitHub repo** a judge can clone without a BAND account: mandates, `FACTORY.md`, room export, no keys | Repo skeleton in 5.5 |
| Submissions must be **original and MIT-compliant** | MIT `LICENSE` + license checks by builders and Gatekeeper |
| Design before kick-off, but the **submitted run starts after kick-off** | Practice on our own tasks only |
| Reuse is fine, but say what you reused | "Reused work" section in `FACTORY.md` |
| BAND is required for prize eligibility (free tier is enough) | Free BAND accounts |
| **Scoring:** stages passed + app quality + agent collaboration (weights announced at kick-off) | Design targets all 3 |

### General Starfield rules (apply where the event page is silent)
| Item | Requirement |
|---|---|
| Project title | Up to 80 characters |
| Short description | Up to 280 characters |
| Long description | At least 100 words: problem, solution, how it works |
| Technologies | List **every** tool, model and API used |
| Video | **MP4 or WebM upload**, 5 min or less, **under 300 MB** (also add a YouTube link if you like) |
| Slides | PDF, under 50 MB |
| Code | Public GitHub repo |
| Cover image | Optional, 16:9 |
| Fair play | No copying, no vote manipulation, no platform tampering |

---

## 2. Models: who uses what

### Final lineup

| Seat | Job | Runtime | Official runs | Practice | Pays from |
|---|---|---|---|---|---|
| **Planner** | Recon, plan, routing, progress, skips, failover | OpenCode | DeepSeek V4 Flash | deepseek-v4-flash-free | DeepSeek credits |
| **Builder** | Source lane: product code, dependencies | Codex | Codex default model, medium reasoning if selectable | Same | Codex Plus |
| **Builder-2** | Platform lane (container, scripts, docs) + standby builder | OpenCode | Grok Build 0.1 (or Grok 4.7 if not listed) | deepseek-v4-flash-free | Grok weekly limit |
| **Checker** | Independent verification, passing tags | OpenCode | DeepSeek V4 Flash | nemotron-3-ultra-free | DeepSeek credits |
| **Gatekeeper** | Offline container, quality, secrets, licenses; veto | OpenCode | DeepSeek V4 Flash | deepseek-v4-flash-free | DeepSeek credits |
| **Debugger** | Diagnosis after 2 failures + Hardening retries | OpenCode | Grok 4.7 | deepseek-v4-flash-free | Grok weekly limit |
| **Watchdog** | Nudges the Planner on Builder quota errors or five minutes of silence | Python script (BAND CLI) | None | None | Free |

**Core (must have):** Planner, Builder, Checker, Gatekeeper.
**Recommended (add after the first practice run):** Builder-2, Debugger, Watchdog.

### Why this setup
- **Codex builds source code.** It's our strongest model and scarcest quota.
- **DeepSeek runs the seats that must never drop out** (Planner, Checker, Gatekeeper). It's paid, cheap, reliable and open-weight.
- **Grok is a different model family.** It handles the platform lane (light work), gives a real second opinion when debugging, and stands by if Codex runs out.
- **4 providers** (OpenAI, DeepSeek, xAI, OpenCode Zen) means no single outage kills the run.
- **3 seats run open-weight models**, which fits the event's theme. Say so in the video.
- **Practice runs use free models**, so credits are saved for the dress rehearsal and official runs.

### Fallbacks (change between runs, never during)
| Problem | Change |
|---|---|
| A DeepSeek seat makes poor decisions | Switch that seat to DeepSeek V4 Pro |
| Grok weekly limit is low | Builder-2 and Debugger switch to DeepSeek V4 Pro |
| Codex quota is low | Run on the other person's machine |
| DeepSeek outage | OpenCode Zen free models or Gemini free tier for that run |

### Machine rule
- **Codex:** each person uses only their own account, on their own machine. Never share logins.
- **Grok:** signed in only on the Grok owner's machine. Runs on the other machine use DeepSeek V4 Pro for Builder-2 and Debugger.
- **DeepSeek:** the API key works on both machines. Keep it in `.env` only.

### Don't use these
- **OpenRouter free without the $10 top-up.** It allows only 50 requests a day, and each agent tool step counts, so a seat runs out in minutes.
- **`openrouter/free`.** It picks a random model each time, which is too unpredictable.
- **Seats split across 2 laptops in one run.** No shared files, and both machines would need to stay online.

### Budget
| Resource | Used for | Watch |
|---|---|---|
| Codex A | Practice, Official Run 2, Run 3a | Check remaining usage before each run |
| Codex B | Official Run 1, Run 3b | Same |
| DeepSeek credits | Dress rehearsal + official runs | Measure the cost of one run in the rehearsal |
| Grok weekly limit | Builder-2 + Debugger only | Check Usage in Grok settings after the rehearsal; runs 1–3 fall in the same week |
| Free models | All practice runs | Free models may log prompts, so never paste secrets |

If Grok is connected with an **API key** instead of a subscription, keep the invoiced spending limit at $0. Requests then stop when credits run out, and you can't get a surprise bill.

---

## 3. Factory Operating System (the mastermind)

### 3.1 Why this factory handles any task
1. **Generic mandates, specialized at runtime.** No human tailors anything. The Planner's Recon writes a run profile into PLAN.md, and every seat reads it, so the factory adapts itself to each task.
2. **The tests are the spec.** Every stage is tied to the tests that prove it. Builders do only what makes those tests pass. Polish waits for Hardening.
3. **Lanes prevent collisions.** Each builder owns its own files, so two builders can work at once without breaking each other.
4. **One writer for shared memory.** Only the Planner writes PLAN.md, PROGRESS.md and LOG.md, so parallel seats never corrupt them.
5. **Every builder output passes through the Checker.** Planner commits the handoff before verification and accepts only Checker evidence for that exact commit.
6. **Every failure has a known next step.** Nothing waits for a person, and nothing loops forever.
7. **It works with 4 or 6 seats.** If Builder-2 or the Debugger isn't in the room, the mandates say who covers their work.

### 3.2 Run phases

| Phase | Who | Output | Moves on when |
|---|---|---|---|
| **R: Recon** | Planner | PLAN.md: run profile, stages mapped to tests, lanes, time budgets, release reserve | Plan posted |
| **F: Foundation** | Builder (source) ‖ Builder-2 (platform). With 4 seats, the Builder does source, then platform | Skeleton, dependency manifest, working test harness; container that builds and starts offline; README skeleton | Checker passes **both** foundation handoffs **and** Gatekeeper gives CONTAINER PASS |
| **S: Stage loop** | Planner → lane owner → Planner (commit) → Checker → Planner | One stage at a time | Every stage passed or skipped |
| **H: Hardening** | Debugger + owner (retry each skipped stage once); platform owner (README, error messages) | Extra stages banked, quality raised | Done, or the release reserve starts |
| **X: Release** | Gatekeeper → Planner | RELEASE PASS + final handover | End of run |

### Time rules
- **Release reserve:** the final tenth of the time box, at least 20 minutes. Only Release happens inside it.
- **Stage loop and Hardening share all the time before the reserve.** Hardening uses whatever is left over; it isn't guaranteed.
- **Stages not yet started always come before Hardening retries.** A fresh stage has better odds than a retry.
- **Stage budgets are counted against the reserve start**, not the time box end (3.6, rule 9).

### 3.3 Lanes (who may touch what)

| Lane | Owner | Files |
|---|---|---|
| **Source** | Builder (Codex) | Product code, dependency manifest, vendored dependencies |
| **Platform** | Builder-2 (Grok Build), or the Builder if Builder-2 isn't in the room | Container setup, build and start scripts, README, docs |
| **Control** | Planner (**only writer**) | PLAN.md, PROGRESS.md, LOG.md |
| **Verify** | Checker | Runs checks, adds stage-pass tags; edits no files |
| **Gate** | Gatekeeper | Runs checks; adds container-pass tags; edits no files |

- **No seat edits another lane's files.** A change that needs two lanes runs in sequence.
- **Everyone reads the control files; only the Planner writes them.** Other seats put attempts, flaky checks, base image choices and dependency or container changes in their messages, and the Checker's pass report carries them to the Planner.
- **Git ownership.** Only Planner stages named paths and commits. Builders send READY with files and evidence. Planner collects both foundations, commits their combined tree and requests one Checker review covering both handoffs. Each later READY goes through the same commit step. Control-only updates are committed separately. A missing commit blocks verification.
- **Recovery tags.** Verify the exact commit from an empty Git archive extraction. Check original tests against the starting commit. Reject missing inputs and failed builds. Never move a pass tag. Both foundation tags must identify the same verified combined commit.
- **Failover.** Confirmed Builder quota exhaustion triggers immediate reassignment to Builder-2. For silence, re-send once, then switch on the second alert for the same step. Without standby, skip the unavailable stage or report a blocked foundation. Retire the old owner and reject late handoffs.

### 3.4 Planner decision table

| Event | Planner action |
|---|---|
| Job posted | Recon → PLAN.md → source foundation to Builder; platform foundation to Builder-2 (or to the Builder after its source foundation) |
| READY from owner | Validate files and commit them. Forward SHA and evidence to Checker. For a gate fix, require Checker PASS before returning it to Gatekeeper |
| Builder quota error | Check ownership and available standby, switch immediately and record it |
| Checker passes both foundation handoffs | Record evidence → only Planner requests the container check. Checker stops after reporting to Planner |
| Gatekeeper CONTAINER PASS | Record it → start the stage loop |
| Checker PASS on stage N | Record attempts, flaky checks and notes in PROGRESS.md. If dependencies or the container changed, container check; otherwise send the next stage with its start time |
| Checker recommends a skip | Mark skipped with the reason → next stage |
| Builder says tests can't pass without changing them | Record it, mark skipped, move on |
| Watchdog nudge #1 | Re-send the current step to the seat that owes it |
| Watchdog nudge #2 (same step, Builder silent) | If Builder-2 is in the room, reassign the source lane to it; otherwise skip the stage or report a blocked foundation |
| All stages passed or skipped, before the reserve | Hardening: one Debugger-planned retry per skipped stage + quality pass by the platform owner |
| Hardening done or reserve starts | Reconcile every planned stage with a Checker tag or skip reason. At reserve start skip unfinished stages. Request Release with the full list → final handover after RELEASE PASS |

### 3.5 Failure ladder (what happens when things go wrong)

| Situation | Response | Counts as an attempt? |
|---|---|---|
| A check fails once, then passes on immediate rerun | Checker reports it as flaky in its message; the Planner records it | No |
| Environment failure (missing tool, build won't start) | Checker → named lane owner, to fix the environment | Only the 2nd one on the same stage |
| Test failure, attempt 1 | Checker → owner, with failing names + short excerpt | Yes |
| Test failure, attempt 2 | Checker → Debugger → fix plan → owner. No Debugger in the room: back to the owner, asking for a different approach | Yes |
| Test failure, attempt 3 | Checker → Planner recommends skip | Stage skipped |
| **Any failure on a stage past its time budget** | Checker treats it as attempt 3 → recommends skip | Stage skipped |
| Regression (an earlier stage breaks) | Owner fixes once; if that fails, revert to the last stage-pass tag and redo the stage | Yes |
| Tests contradict each other or the job | Builder reports, Planner records an assumption or skips | Stage skipped |
| Builder quota exhausted or seat silent | Watchdog alerts Planner immediately for quota, after five minutes for silence. Switch on quota or second silence strike | No |
| Gatekeeper BLOCKED | Owner fixes, Planner commits, Checker verifies, Planner returns it to Gatekeeper; the block stands until the Gatekeeper sees the fix | No |
| **Release block still open halfway through the reserve** | Gatekeeper tells the owner to restore its own files from the last container-pass tag, then checks again | No |
| Hardening retry fails | Stays skipped (only one retry) | No more attempts |

### 3.6 Efficiency rules (time, tokens, quota)
1. **Do only what passes the tests during the stage loop.** No extra features or refactors; polish happens in Hardening.
2. **Targeted tests while building, full suite at the Checker.** Builders run the stage's tests, and the Checker runs stage tests and then the full suite.
3. **Quiet test output.** Evidence is the failing names plus up to 15 lines.
4. **Point, don't paste.** Refer to files and commits instead of pasting code into the room.
5. **One handoff, one message, one mention.** Send a fresh message to the next seat. Suppress automatic replies and duplicate status updates. End with a terminal handover in PROGRESS.md, with no wake-up.
6. **Keep PROGRESS.md short.** Past about 60 lines, the Planner moves older notes to LOG.md.
7. **Read only what the stage needs.** Builders work from the files the stage names.
8. **Bank points early.** When stages don't depend on each other, smaller ones go earlier, and stages not yet started come before retries.
9. **Time budget per stage:**
   `(release reserve start − now) ÷ remaining stages`
   Weight it by size: S = 0.5, M = 1, L = 2. The Planner writes the start time in PROGRESS.md, and the Checker enforces the budget.
10. **Use a base image that's already on the machine**, so the build works offline.
11. **Spend the strong model where it matters.** Codex writes source code. Grok handles platform, diagnosis and backup. DeepSeek handles control and verification.

### 3.7 Definition of done (by level)

| Level | Done means |
|---|---|
| **Stage** | Every check for the stage passes **and** the full suite shows no regression in passed stages; verified archive commit tagged as a stage pass |
| **Foundation** | Checker passed both handoffs from one combined commit and Gatekeeper gave CONTAINER PASS on that SHA |
| **Release: hard checks (block)** | Container builds and starts with networking disabled, using a local base image · inside the container, every check of every **passed** stage passes · no secrets in tracked files · all dependency licenses MIT-compatible |
| **Release: soft checks (reported, don't block)** | One documented start command · clear errors on bad input · README explains run and use |
| **Partial success** | Failing checks that belong only to stages listed as skipped are expected and don't block. A failing check from a passed stage is a regression and does block |

### 3.8 PLAN.md template (written only by the Planner, during Recon)
```
# Plan
## Run profile
Kind of software:
Language / version:
Package tool:
Build command:
Full test command:
Start command:
Container base image (already on this machine):
Time box end:
Release reserve starts at:      (final tenth of the time box, at least 20 min)
## Lanes
Source:
Platform:          (Builder-2, or Builder if Builder-2 is not in the room)
## Stages
| # | Goal | Proving tests | Likely files | Size S/M/L | Lane | Budget | Status |
|---|---|---|---|---|---|---|---|
## Assumptions
```

### 3.9 PROGRESS.md template (written only by the Planner)
```
# Progress
Phase: R | F | S | H | X     Current: stage <n>, owner <seat>, started <time>, budget ends <time>
| Stage | Status | Owner | Attempts | Evidence (tag/commit) | Notes |
|---|---|---|---|---|---|
## Container-pass tags
## Flaky checks
## Builder switches
## Skipped (reason)
## Final handover
```

### 3.10 Work flow
```
JOB ─► PLANNER (Recon → PLAN.md)
FOUNDATION: PLANNER ─► BUILDER ‖ BUILDER-2 ─► PLANNER (combined commit) ─► CHECKER ─► PLANNER ─► GATEKEEPER
            With four seats, Builder completes both lanes in sequence.
STAGE LOOP: PLANNER ─► lane owner ─► PLANNER (commit) ─► CHECKER ─► PLANNER ─► next stage
             fail #1 ─► owner │ fail #2 ─► DEBUGGER ─► owner │ fail #3 or over budget ─► PLANNER (skip)
HARDENING:   PLANNER ─► DEBUGGER ─► owner ─► PLANNER (commit) ─► CHECKER (one retry per skipped stage)
             PLANNER ─► platform owner (README + errors) ─► PLANNER (commit) ─► CHECKER
RELEASE:     PLANNER ─► GATEKEEPER (hard checks; skipped-stage failures expected) ─► PLANNER (handover)
             block open halfway through reserve ─► owner restores lane files ─► PLANNER ─► CHECKER ─► PLANNER ─► GATEKEEPER
QUOTA:       WATCHDOG ─► PLANNER ─► BUILDER-2 immediately if present
SILENCE:     WATCHDOG ─► PLANNER (re-send) │ 2nd strike ─► source lane to BUILDER-2
```

### 3.11 Flow line for FACTORY.md (example)
`Job → Planner Recon → both owners READY → Planner combined commit → Checker verifies both → Planner → Gatekeeper CONTAINER PASS → Builder READY → Planner commit → Checker PASS → Planner → quota alert → Planner assigns Builder-2 → Builder-2 READY → Planner commit → Checker PASS → Planner → Gatekeeper RELEASE PASS → Planner final handover`

### 3.12 What BAND makes possible ("delete test")
Without the room, no seat could hand work to another seat or stop it. Failure reports wouldn't reach the builders, the Debugger couldn't be called in, the Planner couldn't move a lane to a standby builder, and the Gatekeeper's veto wouldn't exist.

**Signals judges look for:**
- **Dependent handoffs:** each fix answers a specific finding.
- **A verdict that can be blocked:** the Gatekeeper's veto.
- **A roster decided at runtime:** the Debugger is called only when needed, and the source lane moves to Builder-2 only on failover.

### 3.13 Message format (every seat, every message)
```
STAGE: 3 - <name>
STATUS: READY | PASS | FAIL (attempt 2) | ENV FAIL | BLOCKED | SKIPPED | REASSIGNED
EVIDENCE: <command> → <up to 15 lines>
NOTES: attempts used, flaky checks, dependency or container changes, base image (only when relevant)
NEXT: @<seat> <what to do>   (terminal record uses DONE without a mention)
```

### 3.14 Between-run retrospective (after every run, about 45 min)
1. Read the room export and PROGRESS.md and list every **wasted turn**.
2. Label each problem with one category:

| Category | Example | Typical generic fix |
|---|---|---|
| **Stall** | No one mentioned the next seat | Strengthen a room rule; check the Watchdog timing |
| **Loop** | Same fix tried 3 times | Tighten the attempt counting; Debugger called earlier |
| **Wrong plan** | Stage too big, wrong order | Recon rule: split by test group; size guidance |
| **Waste** | Huge logs pasted, whole repo read | Evidence and scope rules |
| **Environment** | Missing tool, network needed | Foundation checklist line |
| **Spec** | Misread requirement | Assumption rule; Recon reads tests before the job text |

3. Fix each with a **generic** "Says no when" line, never with task knowledge.
4. Run `check_mandate.py`. Log the change in FACTORY.md's **Rule changelog**:
   `Run 1 → added "…" because … → Run 2 result: …`

That changelog is your strongest "run-over-run improvement" story for the judges.

---

## 4. Mandates (ready to paste)

**Before you paste these:**
- Save each as `mandates/<seat>.md`, and add the **Room rules** block to the end of every one.
- Run `python3 tools/check_mandate.py mandates/*.md` and get **0 findings**.
- Never use backticks, URL paths, HTTP codes or comparison words like best/most/least/fastest/latest in mandates.
- **The same 6 files work for 4 seats or 6 seats.** The mandates say who covers Builder-2's and the Debugger's work when they aren't in the room, so nothing needs deleting.

### Room rules (append to every mandate)
```
## Room rules
- At the start of every turn, read the run profile in PLAN.md and the current state in PROGRESS.md.
- Only the Planner writes PLAN.md, PROGRESS.md and LOG.md. Every other seat puts anything worth recording into its message: attempts, flaky checks, base image choices, dependency or container changes.
- Use a fresh BAND send with one explicit recipient in NEXT. Never reply in a thread, quote a mention, mention the user or send a status copy. Address parallel tasks in separate messages. After the handoff, use jam_no_reply and end the turn. Never send a summary to the previous sender. If no new action is needed, use jam_no_reply alone. Ignore duplicates and messages addressed to others.
- Only Planner stages files and commits. Builders never write Git metadata or request elevated permissions. Checker and Gatekeeper may only add new pass tags to verified commits. Never reset history or move tags. Restore only owned files for rollback.
- Use READY for unverified work. Only Planner closes the run with FINAL HANDOVER on its own line in PROGRESS.md and commits the record. End with jam_no_reply. Never send a closing reply to Gatekeeper.
- Messages use the lines STAGE, STATUS, EVIDENCE, NOTES and NEXT. Evidence stays within fifteen lines.
- Point to files and commits instead of pasting code.
- No greetings, thanks or acknowledgements.
- Never wait for a person. If something is unclear, state an assumption and continue.
- Never paste secrets into the room or into tracked files.
```

### mandates/planner.md
```
# Planner

## Owns
Control of the run, from the job message to the final handover. It turns the job into a plan, routes every piece of work, and decides what is skipped and when the run ends. It is the only seat that writes PLAN.md, PROGRESS.md and LOG.md, and it records there what other seats report in their messages. It never writes product code and never marks a stage passed without the Checker's evidence.

## Picks up work
- The job message posted in the room.
- A pass report or a skip recommendation from the Checker, including foundation and platform work.
- A pass from the Gatekeeper.
- A report from a builder that a stage cannot pass without changing the provided tests.
- A READY report with exact paths, owner, attempt, commands and output, or a Watchdog alert about silence or provider exhaustion.

## Passes work on
- Record the initial Git commit before any work. Commit control files separately at each phase boundary and at final handover.
- On READY, validate ownership and exact paths against the assignment. Stage and commit only those paths, without editing them. Never stage the whole tree, supplied tests, secrets or unrelated changes. If unchanged, verify the paths match the existing commit. If a commit fails, block and report the cause without waiving it. Forward the full commit hash, initial hash, owner and evidence to Checker once. Send the exact Checker-approved hash to Gatekeeper for each gate, even after a control-only commit. Wait for its verdict. Return verified gate fixes to Gatekeeper.
- Recon, before anything else: it reads the provided tests, then the job, then any files already in the working directory, and writes PLAN.md. The run profile names the kind of software, language and version, package tool, build command, full test command, start command, a container base image already present on this machine, the time box end, and the release reserve: the final tenth of the time box, never less than twenty minutes. The stage list ties each stage to the tests that prove it, the files it will likely touch, a size of S, M or L, a lane, and a time budget counted against the start of the release reserve. The tests are the spec.
- Foundation: the source foundation goes to the Builder (project skeleton, dependency manifest, a test harness that runs). The platform foundation (container setup that builds and starts with networking disabled, start script, README skeleton) goes to Builder-2 at the same time, or to the Builder after its source foundation if Builder-2 is not in the room. Collect both READY reports before committing one combined snapshot and sending both reports to Checker together. With four seats dispatch platform after source READY. When the Checker has passed both foundation handoffs, it asks the Gatekeeper for a container check.
- Stage loop: one stage at a time goes to the owner of its lane in one message: stage, what done looks like, the targeted check command, the time budget, and attempt number one. It writes the stage start time and budget end in PROGRESS.md. When the Checker passes a stage, it records the attempts, flaky checks and notes from that report, then sends the next stage. After a stage that changed dependencies or the container setup, it asks the Gatekeeper for a container check before moving on.
- Hardening, once every stage is passed or skipped and the release reserve has not started: it gives each skipped stage one retry, starting with the stage that had fewer failing checks, by asking the Debugger for a fresh plan or the owner if Debugger is absent, and it asks the platform owner to bring the README and error messages up to the release bar.
- Release, when hardening ends or the release reserve starts: it asks the Gatekeeper for a release check and lists the skipped stages, so their known failures are not counted as regressions. After a release pass, it commits the final handover in PROGRESS.md and ends silently. Include stages passed, stages skipped and why, builder switches, soft check notes, and how to start the service.

## Says no when
- During Recon, compare every planned deadline with the reserve start. Hardening is optional and ends by that start. Remove any hardening slot inside the reserve.
- Before release, reconcile every planned stage with a Checker verdict and tag or an explicit skip reason in PROGRESS.md. If foundation already covered a stage, ask Checker to confirm the stage and tag the same hash. Do not silently drop it. At reserve start mark unfinished stages skipped and list them in the release request.
- A stage looks bigger than one builder turn: it splits it by test group before handing it over.
- A change would need files from two lanes: it runs the two parts one after the other, never side by side.
- Stages do not depend on each other: it orders smaller ones earlier, so points are banked before harder work. Stages not yet started always come before hardening retries.
- Something in the job is unclear: it picks a narrow reading the tests support, writes the assumption in PLAN.md, and continues. It never waits for a person.
- A builder says a stage cannot pass without changing the provided tests: it records this, marks the stage skipped, and moves on.
- On a Watchdog alert, check the current step and discard stale or duplicate alerts. On the first silence resend once. On confirmed Builder quota exhaustion or a second silence on the same step, retire Builder, record the switch and give Builder-2 the unfinished work and remaining budget. Reject late reports from the old owner. Without standby, skip the stage or report a blocked foundation. Do not extend deadlines.
- PROGRESS.md grows past about sixty lines: it moves older notes to LOG.md.
```

### mandates/builder.md
```
# Builder

## Owns
The source lane: product code, the dependency manifest and vendored dependencies, in the shared working directory. If Builder-2 is not in the room, it also owns the platform lane: container setup, build and start scripts, README and documentation. For each stage it writes only what makes that stage's checks pass, keeps each change small, and leaves the project buildable after every turn. It does not pick stages, does not mark its own work as passed, and never edits the provided tests, the mandates, PLAN.md, PROGRESS.md, LOG.md, or platform lane files while Builder-2 owns them.

## Picks up work
- A stage, foundation or platform task from the Planner.
- A fail, environment or regression report from the Checker.
- A fix plan from the Debugger.
- A block from the Gatekeeper.

## Passes work on
- Run the targeted check and send READY to Planner with stage, attempt, exact changed paths, command, output and dependency or container changes. Leave files on disk. Planner commits and routes to Checker. Stop work on reassignment.
- For platform work, it also verifies the container builds and starts with networking disabled, and names the base image in its notes.
- When fixing a report, it answers that report directly: the cause it found and what it changed, with the attempt number one higher than the failed one.
- Send gate fixes as READY to Planner for commit, Checker verification and Gatekeeper review.

## Says no when
- The stage's checks pass: it stops there. Polish waits for hardening.
- The checks cannot pass without changing the provided tests: it reports this to the Planner instead.
- A dependency would need network access when the service is built or started: it vendors it into the repository or uses the standard library.
- A dependency's license does not allow MIT distribution: it picks a different one.
- A regression fix does not work on its next try: it restores only its own files from the last stage-pass tag and redoes the stage from there.
- A change it needs belongs to a lane it does not own: it asks the Planner to schedule it instead of making it.
- It finds itself reading files unrelated to the stage: it goes back to the files the stage names.
- The stage needs a decision outside its brief: it states an assumption in the notes and keeps going.
- It has not run the check since its last change: it runs it again. No handoff goes out without command output.
```

### mandates/builder-2.md
```
# Builder-2

## Owns
The platform lane: the container setup, build and start scripts, the README and other documentation, in the shared working directory. It is also the standby for the source lane: when the Planner reassigns that lane, it takes over product code under the same rules as the Builder. It keeps each change small and leaves the project buildable after every turn. It never edits the provided tests, the mandates, PLAN.md, PROGRESS.md or LOG.md, and does not edit source lane files unless that lane was reassigned to it.

## Picks up work
- Platform work, quality work, or a reassigned source lane from the Planner.
- A fail, environment or regression report from the Checker.
- A fix plan from the Debugger.
- A block from the Gatekeeper.

## Passes work on
- Platform or quality work: it verifies the container builds and starts with networking disabled, leaves files on disk and sends READY to Planner with: task, attempt, files changed, the commands, up to fifteen lines of output, and the base image in its notes.
- On taking over the source lane: it reads PLAN.md, PROGRESS.md and the recent commits before changing anything, continues the work rather than starting over, and sends READY to Planner with exact paths, commands and evidence. Keep source and platform work sequential.
- When fixing a report, it answers that report directly, with the attempt number one higher than the failed one.
- Send gate fixes as READY to Planner for commit, Checker verification and Gatekeeper review.

## Says no when
- The container would need network access to build or start: it vendors what is needed or changes the setup until it does not.
- The base image is not already on this machine: it picks one that is and names it in its notes.
- A change it needs belongs to the source lane and that lane is not reassigned to it: it asks the Planner to schedule it.
- A dependency's license does not allow MIT distribution: it reports this to the Planner.
- It has not run the check since its last change: it runs it again. No handoff goes out without command output.
```

### mandates/checker.md
```
# Checker

## Owns
Independent verification of every builder output: foundation, stages, platform and quality work, and hardening retries. It reruns checks itself and never trusts a summary. It confirms the provided tests are unchanged since the job started. It also enforces stage time budgets, using the start time and budget end in PROGRESS.md. It edits no files; it only adds stage-pass tags.

## Picks up work
A committed handoff from Planner naming the owner, attempt, initial hash, candidate hash, changed files and evidence.

## Passes work on
- Reject missing commits and incomplete inputs. Use verify_snapshot.py when available. Extract the named Git archive into a fresh empty temporary directory and run all checks there. Compare supplied tests with the initial commit. Verify both foundations together on one combined commit before adding either tag. Never commit on behalf of an owner. Route snapshot problems to Planner and test failures to the named owner.
- For a stage, it runs the targeted checks and, if they pass, the full suite to catch regressions. For foundation, platform or quality work, it confirms the handed-over commands work and the full suite result has not got worse.
- Pass: it tags the verified hash as a stage pass without replacing an existing tag and mentions the Planner with the stage or task, the commands, the pass counts, attempts used, flaky checks, and the notes from the handoff.
- Fail on attempt one: it mentions the named lane owner, with the failing check names and a short excerpt, up to fifteen lines, that shows the cause.
- Fail on attempt two: it mentions the Debugger with the same evidence, the notes from both attempts, and the name of the owning seat. If the Debugger is not in the room, it mentions the owning seat instead and asks for a different approach.
- Fail on attempt three: it mentions the Planner and recommends skipping the stage, with the evidence.
- Fail on a hardening retry: it mentions the Planner; the stage stays skipped.
- Regression: a check from a passed stage now fails. It reports this to the seat that made the change and names the last stage-pass tag.

## Says no when
- Only Planner requests gates. Report a pass once to Planner and stop. Never send a second message to Gatekeeper. If the same commit covers multiple planned stages, name and tag each stage only after verifying its checks.
- A check fails: it reruns that check once before reporting, and lists any check that flips under flaky checks in its message.
- The stage is past its budget end in PROGRESS.md: any failure on it counts as attempt three.
- The suite cannot start because of the environment, such as a missing tool or a broken build: it reports an environment failure to the named lane owner. The first one on a stage does not count as an attempt; a second one does.
- A handoff has no commands or output: it runs the checks anyway.
- It is asked to accept a partial result: a stage passes only when every one of its checks passes.
- The provided tests were changed: it reports a fail, whatever the results say.
```

### mandates/gatekeeper.md
```
# Gatekeeper

## Owns
Container checks and release readiness, with a real veto. Hard checks, which block: the service builds and starts from a clean container with networking disabled, using a base image already on this machine; inside that container, every check of every passed stage passes; no secrets are tracked in the repository; every dependency's license allows MIT distribution. Soft checks, which it reports but does not block on: one documented start command, clear error messages on bad input, and a README that says how to run and use the service. Failing checks that belong only to stages the Planner listed as skipped are expected and do not block. It edits no files; it only adds container-pass tags.

## Picks up work
- A container check or release check request from the Planner.
- A committed block fix verified by Checker and routed by Planner.

## Passes work on
- Require the full Checker-verified commit hash. Use verify_snapshot.py when available. Extract that Git archive into a fresh empty temporary directory. Build without network or cache from that directory, run offline and verify every passed group there. A missing input, changed test or mismatched commit blocks the gate. Never use untracked files or a previous image as evidence.
- Pass: it tags the exact verified hash as a container pass and mentions the Planner with CONTAINER PASS or RELEASE PASS, the commands it ran, up to fifteen lines of output, and its soft check notes.
- Fail: it sends BLOCKED to the seat that owns the failing part, as named in PROGRESS.md, naming the failed check and the missing evidence. A block stands until the Gatekeeper sees the fix itself.

## Says no when
- Ignore requests from anyone except Planner and duplicate requests for the same gate and commit. Container and release are distinct gates. Send one complete verdict with evidence. Never send a preview.
- A claim of done is not backed by output in the room or files in the repository.
- The container build or start needs network access.
- A check from a passed stage fails inside the container: that is a regression, and it blocks.
- A credential, token or key appears in a tracked file.
- A dependency's license does not allow MIT distribution: it blocks and names the dependency.
- During release, a block is still open when half of the release reserve has passed: it tells the owning seat to restore its own files from the last container-pass tag, then checks again.
- Anyone asks it to waive a hard check to save time: it refuses and tells the Planner which check is failing.
```

### mandates/debugger.md
```
# Debugger

## Owns
Fresh-eyes diagnosis. When a stage keeps failing, or a skipped stage gets a hardening retry, it reads the failing output, the recent commits and the stage brief, finds the likely root cause, and writes a short fix plan. It edits no files.

## Picks up work
- A second-failure report from the Checker, naming the owning seat.
- A hardening retry request from the Planner for a skipped stage.

## Passes work on
It mentions the owning seat, as named in the Checker's report or in PROGRESS.md, with: the likely cause, the evidence, a numbered fix plan, and the check that will confirm the fix. For a hardening retry it labels the plan as a hardening retry, so the Checker allows one attempt.

## Says no when
- The evidence points to more than one cause: it gives two candidates in order of likelihood, each with a quick check that tells them apart.
- The fix would need changing the provided tests: it tells the Planner the stage cannot pass as specified.
- It is asked to write the fix: it hands the plan to the owning seat, so only builders change code.
```

### The mandate test
Could a team building something completely different use these as they are? **Yes.** Recon adapts them to each task at runtime, and the same files work with 4 or 6 seats. When a run shows the same mistake twice, add a generic "Says no when" line (section 3.14), never a task-specific fix.

---

## 5. Setup from scratch

### 5.1 Install (both machines)
- [ ] **Git** and a GitHub account
- [ ] **Docker Desktop** (WSL2 backend on Windows). Test it with `docker run hello-world`
- [ ] **Codex CLI**, signed in with **your own** ChatGPT account
- [ ] **OpenCode** (installer at opencode.ai)
- [ ] **BAND Desktop** (install guide at docs.band.ai). Run `band doctor` and confirm every line shows `[ok]`
- [ ] **OBS Studio** for recording the room
- [ ] **Python 3.11+** and `uv` (for the mandate checker and the Watchdog)

### 5.2 Connect models in OpenCode
Run `opencode`, then:
1. `/connect` → **OpenCode Zen** for the free practice models.
2. `/connect` → **DeepSeek**, then paste the API key.
3. `/connect` → **xAI**, then sign in with the Grok subscription or paste the API key. **Grok owner's machine only.**
4. `/models` and confirm you see: deepseek-v4-flash, deepseek-v4-pro, grok-4.7, grok-build-0.1, deepseek-v4-flash-free and nemotron-3-ultra-free.

### 5.3 Accounts
- [ ] A free BAND account at app.band.ai for **each** person
- [ ] Both members registered and on the **Starfield team page**, and both confirmed 18+
- [ ] Joined the Starfield Labs Discord (event) and the BAND Discord (BAND Desktop help)

### 5.4 Safety
- Run the factory in a **dedicated folder**, ideally under a separate OS user, with no personal files.
- Keys live only in `.env`, and `.gitignore` covers it **before** the first commit.
- Never paste keys into the room, mandates or job message. Free models may log prompts.

### 5.5 Repo skeleton
```
dark-factory/
├── README.md              # what it is, how to run the service, video link
├── LICENSE                # MIT
├── FACTORY.md             # our factory explained (section 9)
├── SETUP.md               # how to recreate every seat (runtime, model, settings)
├── mandates/
│   ├── planner.md  builder.md  builder-2.md
│   ├── checker.md  gatekeeper.md  debugger.md
├── tools/
│   ├── check_mandate.py   # from the Starfield mandate tutorial (credited)
│   ├── verify_offline.sh  # offline container check
│   ├── audit_handoffs.py  # validate BAND recipients
│   ├── test_rehearsal.py  # regression tests
│   ├── verify_snapshot.py # verify committed inputs in isolation
│   └── watchdog.py        # quota and silence monitor
├── room-export/           # BAND room export of the submitted run
├── runs/                  # practice-1.md, run-1.md ... metrics + lessons
├── service/               # the factory's working folder (PLAN.md, PROGRESS.md, LOG.md, app)
├── .env.example           # names of the keys, no values
└── .gitignore             # .env, agent_config.yaml, *.log, recordings
```
- Each official run gets its own branch (`run-1`, `run-2`, `run-3a`, `run-3b`). The best one is merged into `main`.
- Add a **pre-commit hook** that runs `check_mandate.py`, so a bad mandate can never be committed.

### 5.6 Offline container check (`tools/verify_offline.sh`)
Generic; adjust paths and the start command after kick-off.
```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../service"
docker build --network=none -t factory-app .                    # build with no internet
docker run --rm --network=none factory-app <test-or-smoke-cmd>   # run with no internet
echo "OFFLINE OK"
```
- Pre-pull likely base images before the run.
- Ask at kick-off exactly how judges build the container.
- Dependencies get vendored into the repo, or the app sticks to the standard library.

### 5.7 Create the seats in BAND Desktop
1. In the setup wizard, choose **Connect to Band**, then **Bring your agents together** and select Codex and OpenCode.
2. Go to **Agents → New agent** for each seat:

| Name | Runtime | Model (official) | Instructions | Working directory |
|---|---|---|---|---|
| Planner | OpenCode | deepseek-v4-flash | planner.md + room rules | `service/` |
| Builder | Codex | default | builder.md + room rules | `service/` |
| Builder-2 | OpenCode | grok-build-0.1 | builder-2.md + room rules | `service/` |
| Checker | OpenCode | deepseek-v4-flash | checker.md + room rules | `service/` |
| Gatekeeper | OpenCode | deepseek-v4-flash | gatekeeper.md + room rules | `service/` |
| Debugger | OpenCode | grok-4.7 | debugger.md + room rules | `service/` |

3. **Naming:** never use "Assistant", "Bot", "AI" or "Agent" as a name. Models treat those as role words, and routing gets worse.
4. **Same working folder for every seat**, so the Checker tests exactly what the builders wrote.
5. **Permissions:**
   - Set every seat so it never waits for approval inside the working folder.
   - Builders may need internet access to download dependencies during the run. Only the final container must work offline.
   - Check each runtime's approval settings in BAND's coding-agent guide.
6. **Every seat must be a room participant** before the job goes in.
7. Keep execution events **on**, so tool calls appear in the room as evidence.

### 5.8 Smoke test (30 minutes)
1. Post a trivial job: "create a hello-world script with one passing test."
2. Watch the flow that matches your seat count:
   - **4 seats:** Planner (Recon) → Builder (source foundation) → Planner → Builder (platform foundation) → Planner (commit) → Checker → Planner → Gatekeeper → Planner
   - **6 seats:** Planner (Recon) → Builder ‖ Builder-2 → Planner (commit) → Checker (both) → Planner → Gatekeeper → Planner

It passes only if all of these are true:
- [ ] PLAN.md has a filled-in run profile and a release reserve time
- [ ] **Only the Planner** changed PLAN.md and PROGRESS.md (check with `git log -- PLAN.md PROGRESS.md`)
- [ ] Every builder handoff went through the Checker, platform work included
- [ ] No Hardening deadline exceeds the reserve start. Every planned stage has its own verified tag or skip reason at release
- [ ] Both foundations rebuild from the same tagged archive. Verify that removing a required input blocks the gate
- [ ] **0 items** in "Needs your response"
- [ ] Each handoff has exactly one actual recipient. No duplicate replies or terminal wake-ups
- [ ] Tool calls appear in the room as events

### 5.9 Watchdog (`tools/watchdog.py`)
Create the rehearsal room from the Watchdog session, bind the monitor process and add the six-seat team as described in SETUP.md. It reads BAND text and error events. Use a dedicated Watchdog identity for alerts, never the human account. Watchdog reports only to Planner. A confirmed Builder quota failure triggers immediate failover. After five minutes of silence it nudges once and repeats once after another five minutes. Planner checks the step and remaining budget. A final handover or the deadline stops monitoring.

Keep live sends off until the practice room and identity are authorized. Confirm eligibility at kick-off before official use and document it in FACTORY.md.

### 5.10 Generalization drills
Practice on **different task shapes**, so the factory learns to adapt rather than memorize. Person B writes these with Codex, interactively; they are not factory runs. **Never practice on the real task.**

| Drill | Shape | What it proves |
|---|---|---|
| **Recon drill** (10 min, Planner only) | Give the Planner a practice job and check PLAN.md | Run profile, test mapping, sizes and lanes are right before spending builder quota |
| **Task A** | Small network service with 5 staged test groups + saved data | Stage loop, container start, offline build |
| **Task B** | Command-line or file-processing tool with 4–5 staged test groups | Recon picks the right start command and container for a non-service app |
| **Task C** *(if time allows)* | Library with unit tests only | Factory handles "nothing to serve" cleanly |
| **Failover drill** (in the dress rehearsal) | Stop the Codex seat mid-run | Watchdog → re-send → reassign to Builder-2 works |

**Pass bar for every drill:**
- Zero human input
- 0 permission prompts
- Each actionable handoff mentions exactly one seat
- Final handover recorded and committed

---

## 6. Day-by-day plan (IST)

**Roles:**
- **Person A, Factory Lead:** BAND, seats, mandates, models, runs.
- **Person B, Quality & Story Lead:** practice tasks, offline checks, recording, video, deck, `FACTORY.md`, submission form.
- **Both:** run the retrospective (3.14) together after every run.

### Sat Dec 12 (today, evening): catch up on setup
- **A:**
  - Finish installs (5.1) and connect all models in OpenCode (5.2).
  - Create the **4 core seats** and run the smoke test (5.8).
- **B:**
  - Create the repo skeleton with an **MIT LICENSE**, `check_mandate.py` and the pre-commit hook.
  - Write **Practice Tasks A and B**.
  - Install OBS and do a test recording.
- **Both:**
  - **Check whether the task has been revealed** on the event page and Discord.
  - If it has: read it, install its language and tools on both machines, pre-pull base images, draft the job message (task text only) and write down questions.
  - **Don't change mandates for the task.**

### Sun Dec 13: drills, full crew, dress rehearsal
1. **Recon drill** on Task A (Planner only). Fix Recon rules if the profile is wrong.
2. **Practice Run 1:** Task A, core 4 seats, free models. Hands off. Retrospective → generic fixes.
3. **Add Builder-2, Debugger and Watchdog**, then run `check_mandate.py`.
4. **Practice Run 2:** Task B on **B's machine**, set up using only `SETUP.md`. That also proves the setup can be reproduced.
5. **Evening: dress rehearsal** with the exact official setup (paid DeepSeek, Grok, recording, room export, offline check) **plus the failover drill**.
6. **Go/No-Go checklist** (all must be ✅):
   - [ ] Full run finished with zero human input
   - [ ] Recon produced a correct run profile on 2 different task shapes
   - [ ] 0 items in "Needs your response"
   - [ ] `check_mandate.py` reports 0 findings on all 6 mandates
   - [ ] Offline container check passed
   - [ ] Failover worked (Watchdog → re-send → reassign)
   - [ ] Recording and room export saved and playable
   - [ ] Cost of one run measured on DeepSeek, Codex and Grok
   - [ ] Codex usage OK on both accounts, Grok weekly usage OK
   - [ ] Sleep disabled, charger in, at least 50 GB free disk
7. Tag **`factory-v1`**, then go to sleep.

### Mon Dec 14: kick-off and Official Run 1
- **Day:** check quotas, prepare both machines, pre-pull likely base images.
- **10:30 PM:** kick-off Q&A on Discord. Note the stages, test commands, scoring weights and answers (section 8).
- **~11:15 PM:**
  1. Put `JOB.md` and the official tests into `service/`, commit the supplied inputs as the baseline, and finalize the job message (section 7).
  2. **Start OBS**, then post the job.
- **Official Run 1** runs on **B's machine with Codex B**. If Grok is on A's machine, B uses DeepSeek V4 Pro for Builder-2 and Debugger. Hands off. Leave it running overnight.

### Tue Dec 15: learn
1. When Run 1 finishes:
   - Export the room, save the recording and tag `run-1`.
   - Fill in `runs/run-1.md` (section 10).
2. **Retrospective (3.14):** top 3 problems → generic rules → `check_mandate.py` → Rule changelog.
3. **B:** start the video outline and deck, and draft the submission text.

### Wed Dec 16: Official Run 2
- Factory v2 runs on **A's machine with Codex A** (and Grok, if A owns it).
- **B:** update `FACTORY.md` with real numbers.

### Thu Dec 17: retro + two variants
1. Retrospective on Run 2.
2. Prepare the two variants:
   - **v3a, safe:** Run 2's setup plus small fixes.
   - **v3b, bold:** stronger models where the run logs justify it (e.g. Planner on DeepSeek V4 Pro), plus any Recon or efficiency rule changes from the retro.

### Fri Dec 18: Official Run 3, A/B test in parallel
- v3a on one machine and v3b on the other, at the same time. This uses both Codex plans fully.

### Sat Dec 19: choose and package
1. **Pick the best run** by stages passed, then quality, then how clear the collaboration is.
2. **Fresh `git clone`**, then run `verify_offline.sh` in a clean folder.
3. **Merge the best branch** into `main` and add the room export to `room-export/`.
4. **Edit the video** (section 11) and **make the PDF deck** (section 12).

### Sun Dec 20: submit early
1. **Submit the complete entry.** It stays editable until the deadline.
2. **Each person checks the other's work** against section 13.
3. **Optional Run 4:** only if a clear generic fix promises more stages and quotas allow.

### Mon Dec 21: final
1. Make final edits.
2. Confirm the repo is public and clonable, and the video file is uploaded and plays.
3. **Submit by 6:00 PM IST.** The deadline is 10:30 PM IST, so leave buffer for upload problems. If a technical problem blocks you, contact organizers **before** the deadline.

---

## 7. Job message template (the only thing you type during a run)
```
@Planner JOB
Task: see JOB.md in the working directory (official task text, unchanged).
Tests: <official test command from kick-off>
Time box: hand over by <time>.
Partial success: stages that cannot pass get skipped; the release must keep every passed stage working.
Constraint: the service must build and run in a container with no network.
Done means: Gatekeeper RELEASE PASS, then your final handover committed in PROGRESS.md.
```
- Put the official task text in `JOB.md` exactly as given.
- **Don't add your own solution plan.** Recon and planning are the factory's job, and writing a plan yourself would count as steering.

---

## 8. Kick-off questions (ask at the Q&A)
1. How exactly do judges build and run the container? Is the base image available offline? Must the build itself be offline?
2. Can we do several runs during the week and submit the best one?
3. Can the job message include the test command and a time box?
4. Is an automated helper (our Watchdog script that nudges after inactivity) allowed, or does it count as steering?
5. Where should the Dockerfile and service live in the repo?
6. Is there a maximum run length?
7. Do judges rerun the tests themselves, or score from our run?

---

## 9. FACTORY.md template
```
# <Factory name>: our Dark Factory

## Result
Stages passed: X / Y · Run time: Hh Mm · Human messages during run: 1 (the job)
Cost: DeepSeek $0.xx · Codex Plus usage ~N% · Grok usage ~N%

## How it works in one paragraph
Generic mandates + a Recon phase that writes a run profile, so the factory adapts itself to any task. Tests are the spec. Two builder lanes work in parallel without collisions. Every failure has a defined next step, and a Gatekeeper can veto the release.

## The crew
| Seat | Runtime | Model | Owns |
|---|---|---|---|
| Planner | OpenCode | DeepSeek V4 Flash (open-weight) | recon, plan, routing, progress, skips, failover |
| Builder | Codex | <model> | source lane: product code, dependencies |
| Builder-2 | OpenCode | Grok Build 0.1 | platform lane: container, scripts, docs; standby builder |
| Checker | OpenCode | DeepSeek V4 Flash (open-weight) | independent verification, passing tags |
| Gatekeeper | OpenCode | DeepSeek V4 Flash (open-weight) | offline container, quality, secrets, licenses; veto |
| Debugger | OpenCode | Grok 4.7 | root cause after 2 failures; hardening retries |
| Watchdog | Python (BAND CLI) | none | nudges the Planner on Builder quota errors or five minutes of silence |

## Phases
Recon → Foundation (two lanes in parallel) → Stage loop → Hardening → Release

## Who talks to whom
<routing rules, and who is deliberately NOT mentioned, and why: each seat sees only what it must act on>

## One flow, end to end
<flow line from the real run>

## What breaks without the room
<delete-test answer>

## Reliability design
3-attempt cap → Debugger → skip → one hardening retry · flaky-check rerun · environment failures handled separately · regression rollback to last passing tag · Watchdog two-strike failover · zero permission prompts · offline container gate

## Rule changelog (run-over-run improvement)
| Run | Stages passed | Generic rule added | Why |
|---|---|---|---|

## Reused work
BAND SDK and BAND Desktop · Starfield mandate checker (tutorial) · OpenCode · open-source libraries: <list with licenses>

## How to reproduce
See SETUP.md: seats, runtimes, models, settings.
```

---

## 10. Run log template (`runs/run-N.md`)
```
Run N · machine A/B · factory version vX · start/end time
RESULT: stages passed X/Y · skipped <list + reason> · hardening rescues N
EFFICIENCY: minutes per stage (avg) · turns per stage (avg) · wasted turns N
RELIABILITY: stalls N · Watchdog nudges N · builder switches N · permission prompts 0 (must be 0)
QUALITY: Checker catches N · regressions N · Gatekeeper blocks N · flaky checks N
COST: Codex usage ~% · DeepSeek $ · Grok usage ~%
RETRO: top 3 problems → category → generic rule added (copy to FACTORY.md Rule changelog)
```

---

## 11. Video plan (5:00 max, MP4 under 300 MB, uploaded)

| Time | Content |
|---|---|
| 0:00–0:30 | Hook + result: "One message in, a finished app out. X/Y stages, zero human steering." |
| 0:30–1:15 | The band: diagram, 6 seats, 2 lanes, phases, which model sits where and why (open-weight focus) |
| 1:15–3:15 | **BAND room recording** (sped up) with callouts: Recon writing the run profile, the two lanes building in parallel, the Checker catching a bug, a Debugger diagnosis, a failover to Builder-2, a Gatekeeper BLOCK and fix |
| 3:15–4:00 | App demo: fresh clone → offline container build → service running |
| 4:00–4:30 | Generic mandates proof: `check_mandate.py` on screen, 0 findings |
| 4:30–5:00 | Numbers: cost, run time, Run 1 → Run 3 improvement (Rule changelog), what's next |

**Recording tips:**
- Record in MKV, which survives crashes, then convert to MP4.
- Export at 1080p around 5 Mbps. A 5-minute video comes to roughly 190 MB, safely under 300 MB.
- Keep the full raw recording as backup. You can also add a YouTube link alongside the uploaded file.

---

## 12. PDF deck (10 slides, under 50 MB)
1. Title + headline result
2. What a dark factory is, and our goal
3. Our band (diagram: seats, lanes)
4. Run phases: Recon → Foundation → Stage loop → Hardening → Release
5. Model choices and cost (open-weight focus)
6. How the agents collaborate: evidence, escalation, failover, veto
7. Results: stages, time, cost, handoffs, bugs caught
8. Run 1 → Run 3 improvement (Rule changelog)
9. Generic mandates: proof, and why the factory handles any task
10. Lessons and next steps

---

## 13. Submission form + final checklist

### Form fields
- **Team name:** <ours>
- **Project title (80 characters max):** e.g. "Night Shift: a 6-seat BAND dark factory"
- **Short description (280 characters max):** e.g. "Six coding agents in one BAND room turn a single job message into a tested service that runs offline. DeepSeek plans and verifies, Codex builds, Grok handles platform and debugging, a Gatekeeper can veto. Zero human steering."
- **Long description (100+ words):** problem → our factory (recon, lanes, phases, failure ladder) → results → what we learned
- **Technologies:** BAND, BAND Desktop, BAND SDK, Codex (OpenAI), OpenCode, DeepSeek V4 Flash / V4 Pro, xAI Grok 4.7 / Grok Build 0.1, OpenCode Zen free models (practice), Docker, Git/GitHub, Python, <app stack>
- **Video:** MP4 upload (plus optional YouTube link)
- **Slides:** PDF
- **Repo:** public GitHub link
- **Cover image:** optional, 16:9

### Final checklist
- [ ] Both members are 18+ and on the Starfield team page
- [ ] At least 3 seats (we have 6), each with its own mandate file in `mandates/`
- [ ] `check_mandate.py` reports 0 findings, and a teammate re-read every mandate for task details
- [ ] Public repo clones without a BAND account: `FACTORY.md`, `room-export/`, `mandates/`, `service/`, `SETUP.md`, MIT `LICENSE`
- [ ] All dependencies have MIT-compatible licenses
- [ ] No keys in the repo (search for `sk-`, `xai-`, `key`, `token`); `.env` is ignored
- [ ] Fresh clone → offline container build and run passes
- [ ] Video: MP4, 5 min or less, under 300 MB, uploaded, **includes the room recording**
- [ ] PDF deck under 50 MB
- [ ] Title, short and long description within their limits; every tool, model and API listed
- [ ] The submitted run had zero human input after the job message
- [ ] Reused tools credited
- [ ] Submitted by Mon Dec 21, 6:00 PM IST

---

## 14. Risks and fixes

| Risk | Fix |
|---|---|
| Codex hits its limit mid-run | Watchdog quota alert → immediate switch to Builder-2. Alternate machines between runs |
| Grok weekly limit runs out | Builder-2 and Debugger switch to DeepSeek V4 Pro (between runs) |
| DeepSeek outage | OpenCode Zen free or Gemini free tier for that run |
| Recon writes a wrong run profile | Recon drills on 2 task shapes; Recon reads tests before the job text |
| Chain stalls because no one mentioned the next seat | Room rule + Watchdog |
| Endless fix loop | 3-attempt cap → Debugger → skip → one hardening retry |
| Flaky tests waste attempts | Checker reruns a failing check once before reporting |
| A later stage breaks an earlier one | Full suite at every Checker pass; rollback to the last passing tag |
| Two builders collide on files | Lanes + Planner sequencing of cross-lane changes |
| Permission prompt freezes the run | Pre-approve everything; smoke test requires 0 prompts |
| Disqualified for a task-specific mandate | Checker script + pre-commit hook + teammate review + mandate test |
| Container fails offline | Foundation phase + local base image + Gatekeeper veto + fresh-clone check |
| A dependency's license isn't MIT-compatible | Builder, Builder-2 and Gatekeeper license rules |
| Laptop sleeps or internet drops | Sleep off, charger in, wired internet if possible |
| Room data lost (free plan keeps 2 weeks) | Export the room right after every run |
| Recording lost or video too large | OBS tested in rehearsal, MKV recording, 1080p at ~5 Mbps export |
| Watchdog judged as steering | Ask at kick-off; remove it and the failover lines if needed |

---

## 15. Fair play (protect your eligibility)
- Never touch a run in progress. If you have to intervene, that run isn't submittable, so restart.
- Don't rehearse on the real task before kick-off; use the practice tasks.
- Don't tune mandates to the revealed task. All task knowledge enters only through `JOB.md` and the job message.
- Each person uses only their own Codex and Grok accounts.
- Credit everything you reused.
- Follow the Starfield code of conduct.

---

## 16. Build in public (optional, not scored)
Post when you register, a diagram of your band, wins and failures from each run, and the final demo. Tag BAND and Starfield Labs and use **#BuildYourBAND**.
