# PLAN — practice-two word tally CLI

## Run profile
- Software: POSIX shell CLI `tally.sh` + offline Docker container that accepts the same modes.
- Language/version: POSIX `sh` (busybox ash / dash compatible).
- Package tool: none.
- Build command: `docker --context colima-factory build --network none -t practice-two:six .`
- Full test command: `sh test.sh` (groups: count, unique, frequency, invalid).
- Start command: `docker --context colima-factory run --rm --network none -i practice-two:six <mode>`
- Container base image (already present): `busybox:1.37`.
- Work dir: /Users/varunchaudhary/Desktop/factory/practice-two
- Time box end: 19:37 UTC 2026-12-12. Release reserve: 20 min (final tenth < 20 min floor) → starts 19:17 UTC.
- Constraints: tests and JOB.md unchanged; all Docker via `docker --context colima-factory` with cached `busybox:1.37`, build and run offline; only passed groups must stay green.

## Tests are the spec
- count: `count 'one two\nthree'`=3; `count ''`=0
- unique: `unique 'Red red blue Red'`=3; `unique ''`=0 (case-sensitive)
- frequency: `frequency 'b a b c'` = a 1 / b 2 / c 1 (one space, C lexical order); `frequency ''` = empty
- invalid: unknown mode exits 2 with non-empty stderr

## Assumptions (narrow readings tests support)
- "C lexical order" = byte order under `LC_ALL=C sort`.
- Words = whitespace-separated tokens; empty input yields no words.
- Container is a thin wrapper executing the same `tally.sh`.

## Stages
| Stage | Owner | Size | Tests | Likely files | Budget | Ends |
|---|---|---|---|---|---|---|
| F1 source foundation | Builder | S | harness runs | tally.sh | 6m | 18:44 |
| F2 platform foundation | Builder-2 | S | container builds+starts offline | Dockerfile, run.sh, README.md | 8m | 18:46 |
| S1 count | Builder | S | count | tally.sh | 5m | — |
| S2 unique | Builder | S | unique | tally.sh | 4m | — |
| S3 invalid | Builder | S | invalid | tally.sh | 4m | — |
| S4 frequency | Builder | M | frequency | tally.sh | 8m | — |
| S5 container modes | Builder-2 | M | all groups via container | Dockerfile, run.sh | 8m | — |

Order: foundations (parallel lanes) → gate container check → count, unique, invalid, frequency (Builder) → S5 container (Builder-2) → hardening → release.
F1/F2 run simultaneously (distinct lanes, no shared files). S5 runs after all source stages since it exposes the same modes.

## Gates
- Checker passes both foundations → Gatekeeper container check.
- After any stage touching dependencies/container → Gatekeeper container check.
- Release: Gatekeeper RELEASE PASS listing skipped stages.
