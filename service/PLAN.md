# PLAN — Practice job: hello.sh + offline busybox container

## Run profile
- Software kind: POSIX shell script service
- Language/version: POSIX `sh`
- Package tool: none
- Build command: `docker --context colima-factory build --pull=false --network=none --no-cache -t <tag> .`
- Full test command: `sh test.sh` (expects `PASS exact hello output`)
- Start command: `sh hello.sh` (must print exactly `hello` + one newline, exit 0)
- Container base image present on this machine: `busybox:1.37`
- Docker context: `colima-factory` on every Docker command; no pulls (`--pull=never` run, `--pull=false` build), `--network=none` build and run
- Time box: 45 min, started 2026-12-12 23:17 IST, ends 2026-12-13 00:02 IST
- Release reserve: final 20 min, starts 2026-12-12 23:42 IST (work window 23:17–23:42)

## Assumptions (narrow readings the tests support)
- `hello.sh` is the single product file; `test.sh` is the immutable spec and is never edited.
- Container default command prints the same `hello` line; the image also contains `test.sh` so `sh test.sh` runs inside it.
- README is owned by the platform lane (Builder-2) to avoid two-lane overlap on one file.
- Builder owns `hello.sh`; Builder-2 owns `Dockerfile`, `run.sh` if needed, `README.md`.

## Stages
| # | Stage | Test that proves it | Files likely touched | Size | Lane | Budget (end) |
|---|-------|--------------------|----------------------|------|------|--------------|
| 1 | Source foundation: hello.sh | `sh test.sh` -> PASS | service/hello.sh | S | Builder | 23:25 |
| 2 | Platform foundation: offline container | offline build + `docker run ... sh hello.sh` prints hello; `docker run ... sh test.sh` -> PASS | service/Dockerfile, service/README.md | S | Builder-2 | 23:25 |
| G1 | Container gate after both foundations | Gatekeeper CONTAINER PASS | (no writes) | S | Gatekeeper | 23:35 |
| R | Release | Gatekeeper RELEASE PASS | (no writes) | S | Gatekeeper | 00:02 |

Stages 1 and 2 run in parallel (separate mentions). Checker verifies each handoff before G1. Checker tags each passing stage.
