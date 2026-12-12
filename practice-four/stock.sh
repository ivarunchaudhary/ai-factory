#!/bin/sh
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
LC_ALL=C awk -F, '
function bad() {
  badflag = 1
  exit 1
}
NF == 0 && $0 == "" { bad() }
NF != 2 { bad() }
$1 !~ /^[a-z]+$/ { bad() }
$2 !~ /^[+-]?[0-9]+$/ { bad() }
{
  delta = $2
  sub(/^\+/, "", delta)
  sum[$1] += delta
}
END {
  if (badflag)
    exit 1
  for (item in sum)
    print item "," sum[item]
}
' > "$tmp"
code=$?
if [ "$code" != 0 ]; then
  printf 'invalid\n' >&2
  exit 2
fi
LC_ALL=C sort "$tmp"
