#!/bin/sh
# Measures what's solid of a capital's models (all but its rim and the roofs seen over it) into src/engine/capitals/solids.ts; run plans.py again after it.
#   scripts/capitals/solids.sh <dir of glbs> <code> [python]
cd "$(dirname "$0")/../.." && F=src/engine/capitals/solids.ts && P="${3:-python}"
NEW=$("$P" scripts/blender/solid.py $(ls "$1"/lm_"$2"_*.glb | grep -v '_rim_\|_roof_') | grep '^  lm_') || exit 1
{ head -2 "$F"; { grep '^  lm_' "$F" | grep -v "^  lm_$2_"; echo "$NEW"; } | sort; echo '};'; } > "$F.new" && mv "$F.new" "$F"
