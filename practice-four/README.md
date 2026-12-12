# Inventory CLI

POSIX `sh` + `awk` tool. Reads newline `item,delta` records on stdin and prints `item,total`, sorted by item in the C locale.

Valid item: one or more lowercase ASCII letters. Valid delta: a signed or unsigned whole number. Any malformed record exits 2 and prints `invalid` on stderr with no stdout. Empty input exits 0 with no stdout.

## Build

No host packages. The container uses the cached base `busybox:1.37` and must be built offline:

```sh
docker --context colima-factory build --network none -t practice-four:local .
```

## Run

```sh
sh stock.sh
sh start.sh </dev/null
```

`start.sh` runs `practice-four:local` with `--network none`. The image entrypoint is `stock.sh` and reads stdin.

## Test

Host:

```sh
sh test.sh
```

Inside the image (entrypoint override; `test.sh` is copied to `/app`):

```sh
docker --context colima-factory run --rm --network none --entrypoint sh practice-four:local test.sh
```
