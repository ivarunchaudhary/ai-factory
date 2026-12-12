# Inventory CLI

POSIX `sh` + `awk` tool. Reads newline `item,delta` records on stdin and prints `item,total`.

## Run

```sh
sh stock.sh
```

Empty input exits 0 with no stdout.

## Container

Base image: `busybox:1.37`. Offline only.

```sh
docker --context colima-factory build --network none -t practice-four:local .
sh start.sh </dev/null
```

`start.sh` runs the image with `--network none`. The entrypoint is `stock.sh`.
