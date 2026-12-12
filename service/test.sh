#!/bin/sh
set -eu
work=$(mktemp -d)
trap 'rm -f "$work/expected" "$work/actual"; rmdir "$work"' EXIT
printf 'hello\n' > "$work/expected"
sh hello.sh > "$work/actual"
cmp "$work/expected" "$work/actual"
echo 'PASS exact hello output'
