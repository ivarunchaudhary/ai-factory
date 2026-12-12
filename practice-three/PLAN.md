# PLAN — practice-three

## Run profile
- Software: POSIX shell CLI `initial.sh` plus a stock BusyBox container image.
- Language / version: POSIX `sh` (BusyBox 1.37 / host `/bin/sh`).
- Package tool: none. Product must use only shell built-ins.
- Base image: `busybox:1.37` (already cached locally; offline).
- Docker: every command uses `docker --context colima-factory`.
- Build command: `docker --context colima-factory build --network none -t practice-three:local .`
- Full test command, host: `sh test.sh` (5 checks).
- Full test command, image: `docker --context colima-factory run --rm --network none practice-three:local sh test.sh`
- Start command: `printf 'hello\n' | docker --context colima-factory run --rm --network none -i practice-three:local`
- Time box: 19:23 UTC → 20:05 UTC (12 Dec 2026), ~42 min.
- Release reserve: final tenth, floor 20 min → starts 19:45 UTC. No stage work after 19:45.

## Assumptions (narrow reading the tests support)
- `initial.sh` reads exactly one line from stdin and prints its first character plus newline; empty line prints only a newline. Implemented with shell built-ins only (`IFS= read -r`, parameter expansion).
- Container entrypoint is `initial.sh`, so `docker run -i` reads stdin and prints the first char.
- `test.sh` is supplied and must not be modified.

## Stages
| Stage | Owner | Tests that prove it | Likely files | Size | Budget (end UTC) |
|-------|-------|---------------------|--------------|------|------------------|
| STAGE-1 source | Builder | `sh test.sh` → 5 checks on host | `initial.sh` | S | 19:34 |
| STAGE-2 platform | Builder-2 | build offline + run `sh test.sh` in image with `--network none`; entrypoint reads stdin | `Dockerfile`, `README.md` | S | 19:45 |
| HARDENING | Builder-2 | README release bar; retry skipped stages | `README.md` | S | 19:52 |
| RELEASE | Gatekeeper | release check vs committed hash | none | S | 20:05 |

## Lanes
- Source lane: Builder (then Builder-2 as standby on quota exhaustion / second silence).
- Platform lane: Builder-2.
- Verification: Checker, then Gatekeeper (container + release).

## Initial commit
- `f9e6ca74ee1649f09628b815b9e6b36b24476f36` (supplied JOB.md and test.sh), branch `practice-three`.

## Ordering
1. Recon, control files, initial commit recorded.
2. Foundation: Builder (source `initial.sh`) and Builder-2 (Dockerfile + README skeleton) in parallel.
3. Checker verifies both foundations, then container gate via Gatekeeper.
4. Stage loop: only the two stages above.
5. Hardening (inside reserve) → Release check by Gatekeeper → final handover.
