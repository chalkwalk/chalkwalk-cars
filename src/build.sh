#!/bin/sh
# Builds the cars with the Sculta MCP server (sculta_eval.py): models/car_<body>.glb from common.sculta + <body>.sculta.
# Run from anywhere: src/build.sh [body ...]   (four at a time)
cd "$(dirname "$0")" || exit 1
one() {
  src="common.sculta $1.sculta"; glb="../models/car_$1.glb"
  # built beside the old file, which is replaced only by a good build
  tmp="../models/.build_$1.$$.glb"
  # shellcheck disable=SC2086
  if out=$(cat $src | python3 sculta_eval.py "$tmp" 2>&1) && [ -s "$tmp" ]; then
    cat "$tmp" > "$glb"; rm -f "$tmp"; echo "$out" | grep -E "^WARN" | sed "s|^|car_$1: |"; echo "$glb"
  else
    rm -f "$tmp"; echo "$out" | grep -E "^ERR" >&2; echo "$glb: failed" >&2; return 1
  fi
}
if [ "$1" = --one ]; then one "$2"; exit; fi
printf '%s\n' ${*:-coupe hatch muscle supercar saloon roadster formula gt truck trail rally fastback} | xargs -P4 -I{} sh ./build.sh --one {}
