#!/bin/sh

words() {
    set -f
    while IFS= read -r line || [ -n "$line" ]; do
        set -- $line
        if [ "$#" -gt 0 ]; then
            printf '%s\n' "$@"
        fi
    done
}

case "${1-}" in
    count)
        words | awk 'END { print NR }'
        ;;
    unique)
        words | LC_ALL=C sort -u | awk 'END { print NR }'
        ;;
    frequency)
        words | LC_ALL=C sort | LC_ALL=C awk '
            {
                # Force string comparison so 01 and 1 stay distinct.
                current = $0 ""
                if (count && current != word) {
                    printf "%s %.0f\n", word, count
                    count = 0
                }
                word = current
                count++
            }
            END {
                if (count) {
                    printf "%s %.0f\n", word, count
                }
            }
        '
        ;;
    *)
        printf 'Usage: %s {count|unique|frequency}\n' "$0" >&2
        exit 2
        ;;
esac
