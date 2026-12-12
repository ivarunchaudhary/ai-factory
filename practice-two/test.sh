#!/bin/sh
set -u
check() {
  result=$(printf '%s\n' "$2" | sh tally.sh "$1") || return 1
  [ "$result" = "$3" ]
}
run() {
  case "$1" in
    count) check count 'one two
three' 3 && check count '' 0 ;;
    unique) check unique 'Red red blue Red' 3 && check unique '' 0 ;;
    frequency) check frequency 'b a b c' 'a 1
b 2
c 1' && check frequency '' '' ;;
    invalid) msg=$(sh tally.sh bad </dev/null 2>&1 >/dev/null); code=$?
      [ "$code" = 2 ] && [ -n "$msg" ] ;;
    *) return 1 ;;
  esac
}
if [ "$#" = 0 ]; then set -- count unique frequency invalid; fi
status=0
for name do
  if run "$name"; then echo "PASS $name"; else echo "FAIL $name"; status=1; fi
done
exit "$status"
