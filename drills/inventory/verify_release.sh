#!/bin/sh
# Run from the independent practice repository with a trusted drill commit.
set -eu
tools=$(cd "$(dirname "$0")/../../tools" && pwd)
base=${1:?Supply the drill baseline}
rev=${2:?Supply the candidate commit}
python3 -B "$tools/verify_snapshot.py" --baseline "$base" --protect JOB.md --protect test.sh \
  --require stock.sh --require Dockerfile --require README.md "$rev" -- sh -ec '
sh test.sh
image="practice-four:audit-$$"
engine() { docker --context colima-factory "$@"; }
engine build --network=none --pull=false --no-cache -q -t "$image" .
run() { engine run --rm --network=none --pull=never "$@"; }
run --entrypoint sh "$image" test.sh
printf "z,2\\na,1\\nz,-1\\n" | run -i "$image" > actual
printf "a,1\\nz,1\\n" | cmp - actual
echo "entrypoint PASS"
run --entrypoint cat "$image" /etc/stock-version > marker
printf "v1\\n" | cmp - marker
echo "release marker PASS"
'
