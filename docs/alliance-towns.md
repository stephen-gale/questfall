# The Night Elves', Telaar's and the dwarves' towns

Steve, 2026-12-30: "Any other unique models needed? Night elf structures for example?" and "Blood elf or draenai?"; on the card he picked the Night
Elves, Telaar and the dwarves. (The Blood Elves' two and the Draenei's isles had whole towns already: `docs/horde-towns.md`.) Each of these nineteen was the
medieval houses every town shared, repainted, round one building of its own.

What stands where in WoW is `scripts/wow-maps/townbuildings.txt`, with what stands for each here. The shapes were measured from its collision models and the looks from
Warcraft Wiki's pictures, named below; both are kept out of this repository.

| Town | Pictures | WoW's buildings | Ours |
|---|---|---|---|
| Dolanaar | `Dolanaar` | druid tower, inn, small house, moonwell | `dolanaar`, `neinn`, `nehouse`, `newell` |
| Auberdine | `Auberdine` | hunter's lodge, inn, two-storey, small house, moonwell | `auberdine`, `neinnd`, `necrossd`, `nehoused`, `newell` |
| Astranaar | `Astranaar` | lodge, inn, two-storey, small houses | `astranaar`, `neinn`, `necross`, `nehouse` |
| Nighthaven | `Nighthaven` | lodge, inns, two-storeys, small house, moonwells | `nighthaven`, `neinnd`, `necrossd`, `nehoused`, `newell` |
| Emerald Sanctuary | `Emerald_Sanctuary` | tauren tent, small house | `sanctuary`, `nehoused` |
| Talrendis Point | `Talrendis_Point` | canvas tents, roosts, an archery target | `taltent`, `neroost`, `netarget` |
| Nijel's Point | `Nijel's_Point` | inn, outpost, moonwell, old ruins | `nijeltower`, `neinn`, `neoutpost`, `neruin`, `newell` |
| Cenarion Hold | `Cenarion_Hold` | square tower, two-storey, outpost, tent, plain moonwell, ruined walls | `cenhold`, `necrossd`, `neoutpost`, `netentw`, `newellp`, `siwall`, `sigate` |
| Cenarion Refuge | `Cenarion_Refuge` | guard tower, outpost, moon gates, plain moonwell | `cenrefuge`, `neoutpost`, `nemoongate`, `newellp` |
| Sylvanaar | `Sylvanaar` | druid tower, two-storey, lodge, small house, tent, glaive throwers | `sylvanaar`, `necrossd`, `auberdine`, `nehoused`, `netentw`, `neglaive` |
| Stonetalon Peak | `Stonetalon_Peak` | colonnade, inn, small house, tent, moonwell | `stonecolonnade`, `neinnd`, `nehoused`, `netent`, `newell` |
| Thalanaar | `Thalanaar` | gazebos, plain moonwell | `thalanaar`, `negaz`, `newellp` |
| Feathermoon Stronghold | `Feathermoon_Stronghold` | druid tower, lodge, inn, two-storey, gazebos | `feathermoon`, `auberdine`, `neinnd`, `necrossd`, `negaz` |
| Telaar | `Telaar` | huts of two kinds, smith, terrace, stalls, tent, fountain | `telaar`, `telhut`, `telhutb`, `telsmith`, `telstall`, `teltent`, `telfount` |
| Kharanos | `Kharanos` | inn, smith, hovel, tents, the trader's cart | `thunderbrew`, `dwsmiths`, `dwhovels`, `dwtent`, `dwstall` |
| Thelsamar | `Thelsamar` | inn, two-storeys, four hovels, cannon | `stoutlager`, `dwhouseg`, `dwhovelg`, `dwcannon` |
| Aerie Peak | `Aerie_Peak`, `Wildhammer_Keep` | the keep, smith, round guard towers, gyrocopters | `dwkeepg`, `dwsmithg`, `dwtowerg`, `dwgyro` |
| Wildhammer Stronghold | `Wildhammer_Stronghold` | great wall, its towers and slatted gate, barracks, inn, hovel, stable, guard tower | `whwall`, `whtower`, `whgate`, `dwkeepw`, `whinn`, `dwhovelw`, `dwstablew`, `dwtowerw` |
| Thorium Point | `Thorium_Point` | the tower, a Dark Iron crane, dig awnings, benches, stoves | `thoriumtower`, `ticrane`, `titent`, `titent2`, `tistall`, `tibench`, `tistove` |

The elves build in two coats: violet tiles (Teldrassil, Ashenvale) and Darkshore's muted teal (`d`). The dwarves in three: snow on blue-grey stone (`s`), turf on pale (`g`) and
Shadowmoon's dark green (`w`). WoW gave none of these towns a market building of its own but Kharanos's and Telaar's: the elves' stall (`nestall`) is their awning over a counter.

**How they're made:** `scripts/blender/lm_elftowns.py`, `lm_telaar.py`, `lm_dwarftowns.py`; a town is a row in `ALLIANCE_KITS` or, in the Horde's country, `CAMP_KITS`
(`src/engine/allianceTowns.ts`), its yard things' widths in `ALLIANCE_YARD`; the rest as `docs/horde-towns.md` says.

Traps: a building over 6 m stands only along the back, where three don't fit, so the elves' inn and two-storey are kept just under; one open all round (a gazebo) has no door, and
once hung the layout; Shadowmoon's stone went near white under the lamps until darkened; Telaar's crystals were taken for flames (`COLD_STONE`, `surfaceRules.mjs`).
