# Bridges

Steve, 2026-12-28, of Lake Everstill's causeway: "In redridge this should be a bridge not just land. Check for other wow bridges". The landmark census had gone by WoW's *named* places, and almost no bridge has a name, so they were never counted.
Where a road crossed water ours was laid as dry land. This is the count: WoW's rivers and roads held against our plans, zone by zone. 60 bridges in 26 zones.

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
| Deadwind Pass | 1 | timber | 72, 21 |
| Feralas | 1 | timber | 39, 20 |
| Dustwallow Marsh | 6 | stone, timber | 34, 63; 102, 94; 33, 44; 53, 107; 91, 105; 71, 102 |
| Grizzly Hills | 6 | log | 44, 57; 140, 60; 98, 70; 52, 76; 46, 105; 66, 61 |
| Sholazar Basin | 1 | log | 134, 80 |
| Howling Fjord | 4 | log | 99, 45; 56, 35; 36, 35; 97, 107 |
| Wintergrasp | 2 | titan | 46, 62; 141, 51 |
| Zangarmarsh | 5 | planks | 86, 88; 72, 81; 137, 77; 53, 58; 42, 38 |
| Nagrand | 4 | rope | 83, 57; 69, 60; 76, 52; 70, 45 |
| Eversong Woods | 2 | quel | 49, 29; 72, 96 |
| Ghostlands | 3 | quel | 67, 36; 41, 28; 136, 90 |
| Azuremyst Isle | 1 | root | 69, 77 |
| Bloodmyst Isle | 1 | root | 105, 111 |

Twelve of these came with WoW's own roads (Steve 2026-12-29), where one now crosses a river; a road along a shore or through a bog is still dry ground.

**Already landmarks:** Thandol Span, the Moon Bridge, Elrendar Crossing, Central Bridge, Gyro-Plank Bridge.

**Docks** are laid the same way: `docs/docks.md`.

**Left out:** where our plan has no far bank or no road over (Westfall to Duskwood, Durotar's west, a crossing in the Swamp of Sorrows and one in Zangarmarsh, Andorhal's south-west); streams we don't have (Kharanos, Azshara);
and bridges over gorges, which our land hasn't (Freewind Post, Sylvanaar, Netherstorm, Shadowmoon Valley, Wyrmskull Bridge, Arriga Footbridge).

## Dungeons and raids

Steve, 2026-12-28: "Did you also do dungeons for all these? When I say dungeons I mean dungeons and raids". 34 bridges in 14 of them. A dungeon's row is the same, with `over: 'lava'`, `'drop'` or `'gully'` (open air: the ground itself dips, `floorAt`) where there's no water; no floor is laid under a deck or its ramps
(`skirt`, `layMap`), and no mob stands on one (`offBridges` there, `free` in `world.ts`, `onBridge` in `packs.ts`). `node scripts/playtest/spots.cjs <dist> <out> <zone>:<x>,<y> ...` pictures any cell.

| Dungeon | How many | Kind | Middle of each (cells) |
|---|---|---|---|
| Zul'Gurub | 4 | rope | 68, 57; 58, 51; 88, 82; 109, 59 |
| Zul'Aman | 2 | troll | 67, 58; 133, 58 |
| Gundrak | 4 | troll | 70, 66; 85, 66; 78, 73; 78, 58 |
| The Culling of Stratholme | 1 | stone | 77, 146 |
| Old Hillsbrad Foothills | 1 | timber | 77, 72 |
| The Slave Pens | 2 | gangway | 84, 55; 86, 69 |
| The Steamvault | 1 | gangway | 98, 77 |
| Serpentshrine Cavern | 10 | coilfang, coilspan | 42, 104; 55, 114; 60, 60; 70, 60; 83, 60; 97, 61; 76, 64; 75, 75; 68, 103; 107, 83 |
| Blackrock Depths | 2 | lattice | 77, 53; 88, 53 |
| Naxxramas | 1 | pipe | 47, 41 |
| Lower Blackrock Spire | 1 | spire | 109, 29 |
| Razorfen Kraul | 1 | kraul | 68, 41 |
| The Botanica | 3 | glasshouse | 85, 51; 40, 51; 120, 63 |
| Pit of Saron | 1 | log | 96, 99 |

| Kind | After |
|---|---|
| gangway | Coilfang's: weedy green plate in orange copper, a great pipe down each side, dark stays bowed out to a rail |
| coilfang, coilspan | Serpentshrine's: rust-red plate between low kerbs, curled fins, a teal lamp at each corner; the long one to Lady Vashj is 88 m |
| troll | the Amani's and Drakkari's: grey slabs, square stepped caps |
| lattice | Blackrock's: black iron, a lattice down its sides |
| pipe | Naxxramas's: a rusted pipe over the slime |
| spire | Lower Blackrock Spire's: red-brown boards over the drop |
| kraul | Razorfen Kraul's: grey planks on thick ropes, a great log leaning out at each corner, banded in rope and violet, daubed red |
| glasshouse | The Botanica's: a violet deck with pale chevrons, broad pale kerbs, a pink crystal at each corner |

Serpentshrine Cavern was laid out again for it, from WoW's map: a deep lake, with the ring of platforms, the Lurker's island and Vashj's dais standing in it (it had been dry floor from wall to wall).

**Left out:** The Underbog (no picture shows a bridge; its rusted walkway is our Curving Stair), the Molten Span (in Blackrock Mountain, outside the dungeon), Molten Core (natural rock), Serpentshrine's broken rails that lead nowhere.
**Drawn already, as causeways with low walls over a drop:** Auchenai Crypts, Tempest Keep, The Mechanar, The Forge of Souls, The Nexus, The Oculus, Utgarde Keep, Ahn'kahet, Azjol-Nerub, Ulduar, Halls of Lightning, Sunwell Plateau, Hellfire Ramparts.
**Every dungeon and raid has been looked at** (2026-12-28; 16 stills each from recorded runs for the last 48, so a thing no still showed could be missed). Those 48 owed the two above. The rest cross on natural rock (Ragefire Chasm, Maraudon, Wailing Caverns but for its log), or not at all; Dire Maul's arches are aqueducts overhead. On WoW's map the Kraul's planks go on west over the next chamber's floor, too: ours has the one over the neck.
