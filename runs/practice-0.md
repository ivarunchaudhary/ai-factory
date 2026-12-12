# Practice 0 · local infrastructure check

Machine A · ab57715 · 12 Dec 2026, 23:06 IST through local checks

**Result** — Local hello-world test passed. No BAND stages attempted. No Gatekeeper verdict. Agent efficiency, reliability and model usage remain unmeasured.

| Check | Command | Result |
|---|---|---|
| Generic mandate scan | `python3 tools/check_mandate.py mandates/*.md` | 6 files, 0 findings. Synthetic invalid input triggered all four pattern checks. |
| Docker isolation | `colima start factory --activate=false --cpu 2 --memory 2 --disk 8` | Profile running, default context unchanged |
| Online preparation | `docker --context colima-factory pull busybox:1.37` | Cached successfully |
| Offline probe | `bash tools/check_docker.sh` | Uncached build and offline startup passed |

## Local test evidence

The temporary fixture contained hello.sh printing hello, test.sh comparing output byte for byte with hello followed by a newline, and a BusyBox Dockerfile that ran the test during build. The temporary directory and image were removed. No fixture was placed in service/.

- `sh test.sh` passed locally.
- `docker --context colima-factory build --network=none --pull=false --no-cache -t factory-local:e181bab22930 .` passed.
- `docker --context colima-factory run --network=none --pull=never --rm factory-local:e181bab22930` printed exactly hello and one newline.
- The same run with `sh test.sh` passed. With `sh -c 'echo "echo wrong" > hello.sh && sh test.sh'` it exited 1 as expected.

## Retrospective

- Environment — Keep the factory profile isolated. The original Colima profile was stopped and its previous storage error remains undiagnosed.
- Environment — Specify the context on every Docker invocation. The terminal default points to an unavailable socket.
- Verification — Check routing, permissions, tags and release evidence in a live practice room before claiming autonomous success.
