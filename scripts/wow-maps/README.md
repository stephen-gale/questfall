# From WoW's maps to ours

Makes `src/engine/maps/data.ts` and the plans in `docs/zone-maps/` from Classic WoW's own maps and spawns (what they're
for: `docs/zone-maps.md`). The working folder is `$WOW_MAPS` (default `/tmp/wk`), outside the repository: the originals
are Blizzard's and never go in here (they're kept in the private `questfall-maps`).

To change a zone by hand, edit the tables here and run the steps from `build2.py` on:

| Step | What it does |
|---|---|
| `parse.py`, `zones.py` | read the spawn tables (pfQuest's and cmangos's) and work out each map's scale |
| `kinds.py` | which of our mobs a WoW creature is |
| `base.py`, `layout.py`, `marks.txt` | each zone's name, settlement, look and landmarks |
| `marks.py` | each `marks.txt`'s landmarks (`outland/`, `northrend/` too) put straight into the maps, without the source maps: what stands at a place, new places (on the nearest open ground clear of towns and landmarks), places gone; what stood in a lake goes to its shore |
| `places.txt` | every place WoW names in each zone and what of it is ours, or why not (`census.test.ts`, `docs/landmark-census.md`) |
| `borrowed.txt` | the landmarks drawn with a model several places share, each looked at beside WoW's picture (`census.test.ts`) |
| `plans.py` | the outdoor plans drawn again from `data.ts`, without the source maps (after `marks.py`) |
| `build.py`, `build2.py` | a zone's ground, roads, pockets and chests traced on to our cells |
| `trace.py`, `traces/` | a dungeon's floor traced off its own WoW map (`$WOW_MAPS`): outline, paving, lawns, water, lava, kept as small pictures, so the maps themselves aren't needed after |
| `dungeons.txt`, `dunplan.py`, `dun.py` | the dungeons' rooms, mobs and set pieces, by their place on the map (per cent); `v` is deep water you can't wade, `.` plain floor laid back over it; in a traced dungeon the rooms only name the ground and place what's in it, and `+` `-` `=` `,` `~` `!` `\|` `ink` lines put the tracing right (`dunplan.py`'s head). A place of several floors traces each `f` floor by its own rooms only; `f - 0,0` is no floor's (the ways between them), `ink drawn` traces nothing, `x` cuts a hole last of all |
| `redun.py` | lays out the dungeons again from those and puts them into the game's data: `python3 trace.py && python3 redun.py [zone ...]` (`--check` only compares; `WOW_SET=raids`, `outland`, `northrend` for theirs) |
| `spots.py`, `spawns.py`, `spots.txt`, `floorsizes.json`, `laid.json` | where WoW's spawn tables have every boss (`b`) and crowd (`m`) of a dungeon, brought on to our plan -> `spots.txt`; `dun.py`, `crowds.py` and `bosses.mjs` stand ours there. Order: `trace.py`, `redun.py`, `dump.ts`, `spots.py`, `crowds.py`, `camps.py`, `bosses.mjs`. A floor's fit comes from its size in yards (`floorsizes.json`), else from its bosses' rooms, else by hand (`FIT`); a boss a script brings in is in `KEEP`. `laid.json` is how a plan falls on its map. In `dungeons.txt`, `ink walls` keeps rooms apart that the map draws close together, and `mob!` keeps that kind in its room. Checked by `src/engine/dungeonspots.test.ts` |
| `remark.py` | `dungeons.txt`'s set pieces and hall styles put straight into `data.ts`, without the source maps (a `~` before a style: built halls on ragged ground) |
| `reswap.py` | `swap.py`'s new rows put straight into the packed maps, without the source maps |
| `groups.py`, `events.py` | every group of mobs WoW has out in each zone against ours -> `groups.txt` (`outland/`, `northrend/`, `newlands/` too): `=` ours has it, `+` a small camp to add, `-` left out. `build2.py` keeps only each zone's biggest crowds; this is what finds the rest (`groups.test.ts`) |
| `zonespawns.py`, `zonespots.py`, `rects.json`, `zonespots.txt` | where WoW stands every kind of mob, every landmark and town of each outdoor zone, on our maps -> `zonespots.txt`, which `src/engine/zonespots.test.ts` holds ours to. Run again after a zone, its marks or its kinds change |
| `townplaces.py` | where in each town WoW stands every building and thing, and what our kits lack: writes `src/engine/townPlaces.ts` and `townMore.ts` (`docs/human-towns.md`) |
| `townspots.py`, `townspots.txt` | where WoW builds the towns of both sides, on our maps, from AzerothCore's `data.zip`; `src/engine/townspots.test.ts` holds ours to it |
| `terrain.py`, `terrain.txt` | (run `outposts.mjs` after it) where WoW's own ground can be walked, from the heights in AzerothCore's `data.zip`, and every outdoor zone's rock drawn from it: camps left inside move to their kind's own spots, and a cave, mine or door (`MOUTHS`, `src/engine/maps/index.ts`) gets rock behind it. Safe to run again; **run it last, after anything here that writes a zone's `rows`**, then `plans.py`. `src/engine/terrain.test.ts` holds ours to it |
| `roads.py` | the zones named, their roads drawn again from `roads.txt`, without the source maps (`+` only adds). Then `marks.py` if a place moved, and a row in `BRIDGES` where a road now crosses water |
| `areas.py` | whether every landmark stands in the place WoW's own land gives its name to; run it for any new or moved one |
| `isles.py`, `isles.txt` | islands, and spots in the mountains, that WoW's maps have and the zone maker left as sea or rock, put into the maps as they stand (safe to run again). After `build2.py` and `pack.py`, before `plans.py` |
| `crowds.py`, `crowdkinds.py` | the same for every dungeon and raid -> `crowds.txt`; `:` is every kind that may stand there, so no stranger joins a room's mobs. Which of ours each WoW mob is: `crowdkinds.py`. Its spawn tables are read from `/tmp/wk` (Classic's) and `/tmp/wkn` (`$WOW_FAR`), and `dump.ts` writes what ours has |
| `passed.txt` | the kinds the lists in `kinds.py` don't know or take for something else, each settled by its own picture: `mob: names`, or `- why: names` if it's left out. `groups.py` and `crowds.py` stop at any creature with loot, three or more in a zone, that neither knows. A look by its display id: `wow.zamimg.com/modelviewer/live/webthumbs/npc/<id % 256>/<id>.webp` |
| `looks.txt` | every kind of mob in every place set beside a large picture of WoW's own, part by part: what it's drawn with, WoW's name and display id, what the picture shows; `~` for those still owed. `src/ui/looks.test.ts` reads it |
| `camps.py` | `groups.txt`'s small camps and `crowds.txt`'s put into the maps as their `bands` (a dungeon's `kinds` too), without the source maps; run it after `pack.py`, `redun.py` or `remark.py` |
| `draw.py` | the annotated plans |
| `pack.py` | `data.ts` (its `SWAP`: pockets whose mob is set by hand) |

    cd scripts/wow-maps && python3 build2.py && python3 draw.py && python3 dun.py && python3 pack.py && python3 camps.py
    python3 view.py <zone>     # look at one

Then `npx vitest run src/engine/maps.test.ts`, and look at it in the game.

## Another continent

`WOW_SET=<name>` makes every step read `<name>/` in place of the tables here and write `src/engine/maps/<name>.ts`:

    unzip cmangos's wotlk-db (Full_DB) to $WOW_MAPS/db.sql, its maps to $WOW_MAPS/maps/zones/<zone>.jpg
    export WOW_SET=northrend; python3 far.py && python3 build2.py && python3 draw.py && python3 pack.py

`zones.txt` has each map's world rectangle (WorldMapArea's) and the country that's the zone's own, `kinds.py` which of our mobs a
creature is (`UNTIL`: what stands in for a mob not built yet, dropped by itself once `types.json` knows it), where each guardian
waits and where the zone lies in the world. `types.json` and `markr.json` come from `dump.ts`: make them again after a new mob or landmark.

Sources: zone maps, warcraft.wiki.gg (`WorldMap-<Zone>_c60.jpg`); dungeon maps, the Atlas add-on; spawns, sub-zones and
chests, pfQuest's and cmangos's Classic tables; Northrend's and Outland's maps are `WorldMap-<Zone>.jpg`, their spawns cmangos's wotlk-db.

The Blood Elves' and Draenei's four zones and the Scarlet Enclave are a set of their own too (`WOW_SET=newlands`, `newlands/`, `src/engine/maps/newlands.ts`): run `build2.py`, `draw.py` and `pack.py` with it. A place in the
second country (`Cave.patch`: the Dead Scar, Ammen Vale, Death's Breach) is drawn from the `scar` lines in `water.txt`.
