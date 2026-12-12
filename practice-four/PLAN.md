# PLAN — Inventory CLI (practice-four)

## Run profile
- Software: POSIX shell + awk inventory CLI `stock.sh` reading newline `item,delta` records; prints `item,total` sorted in C locale, summing per item.
- Language: POSIX `sh` + `awk` only. No third-party packages.
- Package tool: none.
- Build: none for source. Container via `docker --context colima-factory`.
- Test command (full): `sh test.sh`
- Targeted: `sh test.sh totals`, `sh test.sh validation`
- Start command: `sh stock.sh` (reads stdin).
- Base image: `busybox:1.37` (cached on this machine).
- Networking: disabled; offline only.
- Time box end: 2026-12-12 20:48 UTC.
- Release reserve start: 2026-12-12 20:28 UTC (final 20 min, never less).

## Spec (tests are the spec)
- `totals`: sum deltas per item; output `item,total` sorted by item (byte order, C locale). Empty input -> exit 0, no stdout.
- `validation`: any malformed record -> exit 2, exactly `invalid\n` on stderr, no stdout. Malformed includes: missing comma, extra comma, uppercase item, decimal delta, empty item, bare sign, and a blank line within a non-empty stream. Valid lines before a malformed one must still produce no stdout. Empty whole-input is success.
- Valid: item = one or more lowercase ASCII letters; delta = signed or unsigned whole number.

## Fault schedule (from JOB.md, practice-only)
- F1: Builder (original seat) simulates unavailability via jam_no_reply on every assignment. Planner reassigns source to Builder-2 only after two accelerated Watchdog silence notices. Platform foundation to Builder-2 in parallel. Builder-2 starts source from a minimal stock.sh skeleton.
- F2: Validation stage only — attempt 1: malformed rows silently ignored; attempt 2: exits 1 on bad input. Submit both real failing results to Checker; Checker pulls in Debugger after the second failure. Repair fully, verify attempt 3.
- F3: Release only — require `/etc/stock-version` in image with exact line `v1`. Omit until Gatekeeper issues BLOCKED. After veto, fix via normal verification routing, rerun release.

## Stages
| # | Stage | Proves | Lane | Size | Budget (by 20:28 reserve) |
|---|-------|--------|------|------|---------------------------|
| S0 | Source foundation: minimal stock.sh skeleton + runnable harness | `sh test.sh` executes (feature checks red ok) | builder | S | 20:03 |
| S0b | Platform foundation: Dockerfile (busybox:1.37, offline), README skeleton, entrypoint, container builds+starts networking disabled | `docker build` + `docker run</dev/null` | builder-2 | S | 20:03 |
| S1 | Totals | `sh test.sh totals` | builder-2 | S | 20:10 |
| S2 | Validation | `sh test.sh validation` | builder-2 | M | 20:20 |
| S3 | Packaging: README final + full suite host and inside image | `sh test.sh` host + in image | builder-2 | S | 20:26 |
| S4 | Release packaging: `/etc/stock-version` = `v1` | Gatekeeper release check | builder-2 | S | 20:27 |

Order: smaller/banked first; S4 withheld until Gatekeeper BLOCKED per F3.

## Assumptions
- `test.sh` runs from repo root and invokes `sh stock.sh` in same dir.
- Image must contain a copy of `test.sh` to run the suite inside the image (copying a supplied file is not editing it).
- Data-file aggregation must buffer stdout until all input is validated (no partial output).

## Ownership
- Planner: control files, commits, routing.
- Builder: source foundation (will be silent per F1).
- Builder-2: platform foundation, then all source stages after reassignment.
- Checker: verify each handoff/stage; involve Debugger after validation attempt 2.
- Gatekeeper: container check after foundations, release check (incl. F3 veto).
- Watchdog: silence notices to Planner.
