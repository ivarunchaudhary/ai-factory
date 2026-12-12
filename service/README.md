# practice-hello

Offline busybox image. Base image: `busybox:1.37` (must already be cached). Docker context: `colima-factory`. No pulls.

## Build

```sh
docker --context colima-factory build --pull=false --network=none --no-cache -t practice-hello:six service
```

## Run

```sh
docker --context colima-factory run --rm --pull=never --network=none practice-hello:six
```

Prints `hello`.

## Test

```sh
docker --context colima-factory run --rm --pull=never --network=none practice-hello:six sh test.sh
```

Prints `PASS`.
