#!/bin/sh
# Weapons drawn by hand, into the game: sh scripts/arms/build.sh <dir for the working files> [name ...]   (no names: whatever has changed)
cd "$(dirname "$0")/../.." || exit 1; out=$1; shift; mkdir -p "$out/empty/KayKit_Forest_Nature_Pack_1.0_FREE/Assets/gltf"
${PYTHON:-python3} scripts/arms/forge.py "$out" "$@" | tee "$out/log" | grep -v 'as it was'
names=$(grep -v 'as it was' "$out/log" | awk '{print "gw_" $1}'); [ -n "$names" ] || exit 0
echo "$names" | xargs -P4 -n 24 env GWEAPONS="$out" node scripts/build-models.mjs x x x x x "$out/empty" > "$out/build.log" 2>&1 || { tail -5 "$out/build.log"; exit 1; }
