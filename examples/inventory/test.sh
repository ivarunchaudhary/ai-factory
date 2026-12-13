#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
totals() {
    printf 'pear,2\napple,4\npear,-3\napple,+5\n' | sh stock.sh > "$tmp/out"
    printf 'apple,9\npear,-1\n' > "$tmp/want"
    cmp "$tmp/out" "$tmp/want"
    sh stock.sh </dev/null > "$tmp/out"
    test ! -s "$tmp/out"
    echo 'totals PASS'
}
validation() {
    for bad in 'bad' 'pear,1,2' 'Pear,1' 'pear,2.5' ',1' 'a,+' ''; do
        code=0
        printf 'ok,2\n%s\n' "$bad" | sh stock.sh > "$tmp/out" 2> "$tmp/err" || code=$?
        [ "$code" = 2 ] || { echo "validation expected exit 2 got $code" >&2; exit 1; }
        test ! -s "$tmp/out"
        printf 'invalid\n' > "$tmp/want"
        cmp "$tmp/err" "$tmp/want"
    done
    echo 'validation PASS'
}
case ${1-all} in
  totals) totals ;;
  validation) validation ;;
  all) totals; validation ;;
  *) exit 2 ;;
esac
