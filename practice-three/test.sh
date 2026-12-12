#!/bin/sh
set -eu
for line in 'factory' '' '  leading' '9digits' '*?'; do
    expected=$(printf '%.1s\n.' "$line")
    actual=$(printf '%s\n' "$line" | sh initial.sh && printf .)
    [ "$actual" = "$expected" ] || { echo "wrong first character for [$line]" >&2; exit 1; }
done
echo '5 checks passed'
