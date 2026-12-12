#!/usr/bin/env bash
# Probe the rehearsal daemon with a temporary image. No project files enter the build.
set -euo pipefail
context=${1:-colima-factory}
engine=(docker --context "$context")
base=busybox:1.37
"${engine[@]}" image inspect "$base" >/dev/null || {
  echo "Cache the base first with docker --context $context pull $base" >&2
  exit 1
}
tag="factory-probe:$(date +%s)-$$"
"${engine[@]}" build --pull=false --network=none --no-cache -t "$tag" - <<'DOCKERFILE'
FROM busybox:1.37
RUN echo offline >/probe
CMD ["cat", "/probe"]
DOCKERFILE
trap '"${engine[@]}" image rm "$tag" >/dev/null' EXIT
result=$("${engine[@]}" run --rm --pull=never --network=none "$tag")
[[ "$result" == offline ]]
echo "Offline build and startup passed on $context"
