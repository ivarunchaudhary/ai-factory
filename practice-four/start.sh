#!/bin/sh
set -eu
cd "$(dirname "$0")"
exec docker --context colima-factory run --rm -i --network none practice-four:local
