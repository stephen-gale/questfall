#!/bin/sh
# The ordinary armour suits from painting to game, on every race: sew.sh <models checkout> [suit ...]   (PY: a python with numpy, scipy, shapely, Pillow, mapbox_earcut)
# Then their pictures in the bag: node scripts/item-icons.mjs <suit ...>, and look at them on every race.
set -e; cd "$(dirname "$0")/../.."; M=$1; shift; W=${WORK:-/tmp/suits}
[ -d "$W/bodies" ] || node scripts/suits/bodies.mjs "$M" "$W/bodies"
rm -rf "$W/cut"; "${PY:-python3}" scripts/suits/tailor.py "$W/bodies" "$W/cut" "$@"
ls "$W"/cut/*.png | xargs -n1 basename | sed 's/.png$//' | xargs -P4 -I{} node scripts/suits/hang.mjs "$W/cut" "$M" {}
