# practice-two

POSIX word-tally CLI. Modes: `count`, `unique`, `frequency`. Unknown modes exit 2.

## Build (offline)

```sh
docker --context colima-factory build --network none -t practice-two:six .
```

Base image: `busybox:1.37` (must already be cached).

## Start (offline)

```sh
printf '%s\n' 'one two' | docker --context colima-factory run --rm --network none -i practice-two:six count
```

Host check: `sh test.sh` or `sh test.sh GROUP`.
