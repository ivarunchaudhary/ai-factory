# practice-three

POSIX shell CLI that reads one line from stdin and prints its first character, then a newline. An empty line prints only a newline.

## Build

```sh
docker --context colima-factory build --network none -t practice-three:local .
```

Base image: `busybox:1.37` (local cache, no network).

## Run

```sh
printf 'hello\n' | docker --context colima-factory run --rm --network none -i practice-three:local
```

Prints `h` and a newline.

## Test in image

```sh
docker --context colima-factory run --rm --network none practice-three:local sh test.sh
```

Expect `5 checks passed`.

## Stdin

With no arguments the entrypoint runs `/initial.sh`, which reads one line from stdin. Passing a command (for example `sh test.sh`) runs that command instead.
