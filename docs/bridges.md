# Bridges

Steve, 2026-12-28, of Lake Everstill's causeway: "In redridge this should be a bridge not just land. Check for other wow bridges". The landmark census had gone by WoW's *named* places, and almost no bridge has a name, so they were never counted.
Where a road crossed water ours was laid as dry land. This is the count: WoW's rivers and roads held against our plans, zone by zone. 48 bridges in 23 zones.

**How one is made.** A row in `BRIDGES` (`src/engine/maps/bridges.ts`): its kind and its two ends, in cells of the zone's plan; `cut` digs the channel it needs. Its shape is in `bridges.json`, read by the engine, the shader (`deckH`, `terrain.ts`) and the
models' script (`scripts/blender/lm_bridges.py`) alike, so change it there and build the model again. You walk up and over with water beneath; its rails stop you, and a road is laid to any end that has none. What stands over the deck (arches) is a model of its own, `_top`, which turns to glass.
`bridges.test.ts` holds each to it on both sides' maps; `node scripts/playtest/bridges.cjs <dist> <out> <zone ...>` pictures them.

| Kind | After | WoW picture |
|---|---|---|
| lakeshire | Lakeshire's: tan brick, grey parapets, a round bastion each side, one with a lion, holes patched with planks | Lakeshire |
| stone | Theramore's and the old kingdoms': pale stone, piers, square caps | Theramore |
| timber | the Eastern Kingdoms' river bridge: a hump of boards, posts cut to a point | Hillsbrad Foothills (far off) |
| elf | the Night Elves': steep, violet timber, carved posts | none found of the bridge itself: from Astranaar's timber |
| rope | boards on ropes between stone blocks, sagging | Halaa |
| quel | the Blood Elves': pale stone, a row of crests | Elrendar Crossing |
| root | the Draenei isles': paving held in roots, a stone arch each end | thumbnails of players' videos only |
| log | Northrend's: split logs lashed to posts | thumbnails of players' videos only |
| planks | Zangarmarsh's: grey boards, hanging lamps | thumbnails of players' videos only |
| titan | Wintergrasp's: three gilded arches | Eastern Bridge, Western Bridge |

| Zone | How many | Kind | Middle of each (cells) |
|---|---|---|---|
| Redridge Mountains | 1 | lakeshire | 51, 71 |
| Elwynn Forest | 3 | timber | 123, 81; 31, 88; 11, 92 |
| Westfall | 1 | timber | 95, 24 |
| The Barrens | 1 | timber | 109, 35 |
| Hillsbrad Foothills | 1 | timber | 109, 52 |
| The Hinterlands | 1 | timber | 117, 44 |
| Wetlands | 3 | stone, timber | 22, 72; 93, 53; 107, 72 |
| Western Plaguelands | 1 | stone | 133, 81 |
| Eastern Plaguelands | 1 | stone | 10, 76 |
| Swamp of Sorrows | 2 | timber | 41, 56; 76, 42 |
| Stranglethorn Vale | 2 | rope | 87, 44; 83, 21 |
| Darkshore | 2 | elf | 77, 40; 45, 126 |
| Ashenvale | 4 | elf | 107, 92; 133, 93; 47, 61; 61, 78 |
| Dustwallow Marsh | 5 | stone, timber | 102, 94; 33, 44; 53, 107; 91, 105; 71, 102 |
| Grizzly Hills | 2 | log | 46, 105; 66, 61 |
| Howling Fjord | 3 | log | 56, 35; 36, 35; 97, 107 |
| Wintergrasp | 2 | titan | 46, 62; 141, 51 |
| Zangarmarsh | 4 | planks | 72, 81; 137, 77; 53, 58; 42, 38 |
| Nagrand | 2 | rope | 76, 52; 70, 45 |
| Eversong Woods | 2 | quel | 49, 29; 72, 96 |
| Ghostlands | 3 | quel | 67, 36; 41, 28; 136, 90 |
| Azuremyst Isle | 1 | root | 69, 77 |
| Bloodmyst Isle | 1 | root | 105, 111 |

**Already landmarks:** Thandol Span, the Moon Bridge, Elrendar Crossing, Central Bridge, Gyro-Plank Bridge.

**Docks** are laid the same way: `docs/docks.md`.

**Left out:** where our plan has no far bank or no road over (Westfall to Duskwood, Duskwood's west, Durotar's west, a crossing in the Swamp of Sorrows and one in Zangarmarsh, Andorhal's south-west); streams we don't have (Feralas, Kharanos, Azshara);
and bridges over gorges, which our land hasn't (Freewind Post, Sylvanaar, Netherstorm, Shadowmoon Valley, Wyrmskull Bridge, Arriga Footbridge).
