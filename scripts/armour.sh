#!/bin/bash
# Every armour piece (plate, leather and cloth, and Tiers 2 to 10; Tier 0's helms and shoulders are in tier0.py) made again on
# the players' bodies, for each race, and put into the game: run it when a body or a set changes. About 20 minutes on four cores.
#   scripts/armour.sh <models branch's checkout> <work dir> <forest pack dir> ["h dwarf ..."]     h: human; all eight if none are named
# <models> holds mobs/<knight|rogue|mage|rogue_hooded>[_<race>]/ (the bodies) and universal_animation/. python3.11 needs bpy.
# Then: node scripts/item-icons.mjs (the bag's pictures), node scripts/kin.mjs (who stands on a changed body), npm test.
set -e
M=$(realpath "$1"); mkdir -p "$2"; W=$(realpath "$2"); FOREST=$(realpath "$3"); RACES=${4:-h bloodelf deathless draenei dwarf gnome nightelf orc tauren troll}
cd "$(dirname "$0")/.."; export M W PREVIEW=0
suffix() { [ "$1" = h ] || echo "_$1"; }
job() { # <kind> <race> [set ...]
  local kind=$1 r=$2 s; s=$(suffix "$2"); shift 2
  body() { ls "$M/mobs/$1$s/"*.glb | head -1; }
  case $kind in
    plate) python3.11 scripts/blender/plate.py "$(body knight)" "$W/plate$s" ;;
    leather) python3.11 scripts/blender/leather.py "$(body rogue)" "$W/leather$s" ;;
    cloth) python3.11 scripts/blender/cloth.py "$(body mage)" "$W/cloth$s" ;;
    *) mkdir -p "$W/tiers/$r/$kind$s"; python3.11 scripts/blender/tiers.py "$(body "$kind")" "$W/tiers/$r/$kind$s" "$@" ;;
  esac > "$W/log.$kind.$r.${1:-all}.txt" 2>&1 || true # (Blender may crash as it quits, its files written: the logs are read below)
}
export -f job suffix
sets() { for t in 2 25 3 4 5 6 7 8 9 10; do for c in "$@"; do echo "$c$t"; done; done; }
own() { grep -ohE "^@?piece\('($1)_[a-z_]+" scripts/blender/iconic.py scripts/blender/iconic2.py | sed "s/.*'//"; } # (bosses' own pieces, by material)
foes() { # what only the raid fights' people wear (src/ui/foePeople.ts): the Horde's own Tier 9 and the gunships' crews, on the races they are
  case $1 in
    h) echo knight h knight93 knight94 ;;
    orc) echo knight orc knight90 dreadknight90 knight91 knight95 knight96; echo mage orc shaman90 warlock90 ;;
    tauren) echo knight tauren knight90 knight95; echo rogue tauren druid90; echo mage tauren shaman90 ;;
    bloodelf) echo knight bloodelf paladin90; echo mage bloodelf warlock90 mage95 ;;
    deathless) echo mage deathless mage90 priest90 ;;
    troll) echo rogue troll rogue90 archer90 rogue95 rogue96 ;;
    dwarf) echo knight dwarf knight92; echo rogue dwarf rogue93 ;;
    gnome) echo mage gnome mage93 ;;
  esac
}
rm -f "$W"/log.*
for r in $RACES; do
  for k in plate leather cloth; do echo "$k $r"; done
  own plate | xargs echo knight "$r"; own leather | xargs echo rogue "$r"; own 'cloth|mail' | xargs -n 14 echo mage "$r"
  { sets knight paladin; echo dreadknight0 dreadknight7 dreadknight8 dreadknight9 dreadknight10; } | xargs -n 10 echo knight "$r" # (the Death Knight's: dread.py)
  sets rogue archer druid | xargs -n 10 echo rogue "$r"
  sets mage priest warlock shaman | xargs -n 10 echo mage "$r"
  foes "$r"
done | xargs -P 4 -I{} bash -c 'job {}'
if grep -l Traceback "$W"/log.*; then echo 'Not built: see those logs'; exit 1; fi
# Into the game: the heroes, with the shared sets on them, and the tiers' own files (only the races a class may be).
mkdir -p "$W/mobs"; for d in "$M"/mobs/{knight,rogue,mage}* "$W"/{plate,leather,cloth}*; do ln -sfn "$d" "$W/mobs/$(basename "$d")"; done
heroes=(); for r in $RACES; do for c in knight rogue mage; do heroes+=("$c$(suffix "$r")"); done; done
MOBS="$W/mobs" UAL="$M/universal_animation" node scripts/build-models.mjs x x x x x "$FOREST" "${heroes[@]}"
for r in $RACES; do node scripts/build-tiers.mjs "$W/tiers/$r"; done
git clean -fdq public/models/tiers # (untracked files only: git add a new set's own first)
