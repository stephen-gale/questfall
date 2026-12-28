# Docks and ships

Steve, 2026-12-28, of the pier in a pond of its own beside Lake Everstill: "This placement makes no sense. Why would there be a pier and boat for such a tiny body of water. Shouldn't this be a bit up for the lake".
That model (`lm_boat_landing`) and the cove's `lm_jetty` stood in 18 places as landmarks, on dry land. Both are gone: a dock is laid like a bridge with one end, out over the zone's own water. 27 docks in 21 zones, counted from the Dock and Harbor pages of Warcraft Wiki and each place's picture.

**How one is made.** A row in `DOCKS` (`src/engine/maps/bridges.ts`): its kind, its shore end then its far end in cells of the zone's plan, `ship` and which `side` it lies (-1 or 1), and `name` where the dock is what the place has of its own (`census.test.ts` counts it).
Shapes are in `bridges.json` (`pier`); models `lm_bridge_<kind>_<long>` and `lm_ship_<kind>` by `scripts/blender/lm_docks.py`. Ships lying off a shore are `AT_ANCHOR`. No ship can be boarded. A dock from inside a town's green has no road laid to it.
Put a ship on the far side from the camera (north of its dock) where the water allows, or its sails hide you.
`bridges.test.ts` holds each to it; `PIERS=1 ALL=1 WIDE=1 node scripts/playtest/bridges.cjs <dist> <out> <zone ...>` pictures them (`SIDE=horde` for the Horde's zones).

| Kind | After | WoW picture |
|---|---|---|
| dock | the human lake and shore dock: dark red-brown boards, stout posts with sawn tops in pairs, a rowing boat | Lake Everstill |
| wharf | a harbour's: the same, broader, lamps and cargo | none that shows the dock itself (Menethil Harbor, Theramore, Valiance Keep...): from Lake Everstill's |
| goblin | yellow boards, great round orange posts | Ratchet, Booty Bay |
| elfdock | the Night Elves': grey boards, a gate with a sweeping roof (`_top`) | Auberdine |
| bamboo | the trolls': lashed cane, tusks, a dugout | the villages' own timber (Shadowprey Village); none close up of a dock |
| tuskarr | painted hides on whalebone | Kamagua, Moa'ki Harbor, Unu'pe |
| loch | dwarven: old boards, squat round stone posts | The Loch |

| Ship | After |
|---|---|
| human | The Bravery: gold and blue hull, long bowsprit, cream sails |
| elf | the Night Elves' transport: long dark hull, one blue leaf of a sail, a crescent on its prow |
| pirate, scarlet | the same galleon in red-brown and black, and in the Scarlet Onslaught's grey and red |
| turtle | Walker of Waves and Green Island: a hall on a giant sea turtle |

| Zone | Docks (shore end, cells) |
|---|---|
| Redridge Mountains | dock (59.5, 61.5); dock (54.5, 78.5): Lake Everstill |
| Elwynn Forest | dock (67.8, 64.8): Crystal Lake |
| Wetlands | wharf (10.4, 83), human ship; wharf (10.2, 92.8) |
| Hillsbrad Foothills | dock (88, 78.5) |
| Dustwallow Marsh | wharf (126.6, 104), human ship |
| Stranglethorn Vale | goblin (40.5, 135.2), human ship |
| The Barrens | goblin (108.5, 65.5), human ship |
| Darkshore | elfdock (28.2, 68.8), elf ship; elfdock (28.2, 76.8) |
| Feralas | elfdock (28, 93.5), elf ship: The Forgotten Coast |
| Tanaris | dock (132.5, 13.2): Steamwheedle Port |
| Desolace | bamboo (14.5, 102.8): Shadowprey Village |
| Durotar | bamboo (75.6, 129) |
| The Hinterlands | bamboo (150.5, 117.5) |
| Silverpine Forest | dock (80.5, 60.5): The Decrepit Ferry |
| Loch Modan | loch (54.5, 48.5): The Loch |
| Eastern Plaguelands | dock (102.8, 93.5): Lake Mereldar |
| Howling Fjord | dock (98.5, 96.8); tuskarr (13.5, 86.2), turtle ship; dock (46.2, 122.8), pirate ship |
| Borean Tundra | wharf (95.6, 106), human ship; tuskarr (128.6, 78), turtle ship |
| Dragonblight | tuskarr (75.8, 98.8), turtle ship |
| Grizzly Hills | wharf (22.2, 123.5), human ship |
| Icecrown | wharf (8, 40.6), scarlet ship |

At anchor: Wild Shore (two pirate ships), Lost Rigger Cove (one).

**Left out:** Rut'theran Village, Feathermoon's island, Fenris Isle and the Echo Isles (not on our maps); Caer Darrow, Vengeance Landing, Kaskala and Garrosh's Landing (no open water there on ours); Westfall's Longshore (a strip of sea too narrow for a ship);
Brightwater Lake, Valorwind Lake, Lake Nazferiti, the Thondroril River, Misty Reed Strand and Southridge Beach (WoW has no dock there: ours were guesses). Darnassus's, Stormwind's and other cities' harbours are the cities' own.

**Dungeons:** Old Hillsbrad Foothills has Southshore's dock (46.5, 125). The Deadmines had its harbour and ship already.
