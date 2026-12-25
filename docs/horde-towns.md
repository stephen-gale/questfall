# The Blood Pact's towns, town by town

Steve, 2026-12-25: "Do a review of horde buildings and settlements. Do a census and use visual references". Every town a Blood Pact character lands
in, set beside Warcraft Wiki's pictures of its WoW counterpart (99 looked at, a few of them of other places; they stay out of this public repository, so they're named here by
file). The city is in `docs/orgrimar.md`.

**What was wrong:** the 34 towns of `PACT_TOWNS` and the ten the two sides share were nearly all alike: Orgrimar's wide-roofed huts, with the human
towns' stall, stone well, watchtower and gate. The Deathless lived in human houses repainted, every tauren town was one tent repeated, every troll
town one lodge and brown tents.

**Now:** 77 buildings and pieces of their own (`scripts/blender/lm_pact.py`, `lm_pact2.py` and, for the small things about the yards,
`lm_pact3.py`; `lm_pt_<id>.glb`). A town is a row in
`src/engine/pactTowns.ts` (its halls, homes, stall, middle, fence, gate, watchtower), laid out by `layTown`: the halls along the back facing you, nothing
over 6 m in the front half, no building's back to the camera. Fourteen of its people's own things (`yard`: stores, spits, hide
racks, spears, fish racks, graves) go in wherever the ground is barest, clear of every path and door; Orgrimar's are `YARDS` in `orgrimar.ts`. What's solid is measured by `solid.py` into `src/engine/pactSolids.ts`.
`pact.test.ts` fails if a building in a row finds no room or has no model.

To add or change one: build it (`python scripts/blender/lm_pact.py /tmp/pt <id>`), `node scripts/landmarks.mjs /tmp/pt`, its row in `pactSolids.ts`, its
light in `PACT_LAMPS` (`src/ui/light.ts`) if it burns, then its place in a town's row.

## The towns

| Zone | Ours (WoW's) | Pictures | What WoW's has | Ours is built of |
|---|---|---|---|---|
| Durotar | Razor Hills (Razor Hill) | `Razor Hill`, `Voracious at Razor Hill` | the stone inn under four horns and red cloth, a tiled war hall, burrows, plank watchtowers, stakes | inn, war hall, burrows, plank tower, stakes |
| Barrens | The Crossroad (Crossroads) | `Crossroads` | the same, with tauren tents | the same and bell tents |
| Ashenvale | Splintertree Camp | `Splintertree Post` | the same | inn, war hall, burrows, stakes |
| Hellfire | Thrallmarr | `ThrallmarThumb`, `Thrallmar Mine` | the same, in red rock | the same and war drums |
| Badlands | Kargath Post | `Kargath`, `Kargath Ruins` | a round hall ribbed with great tusks | tusk hall, longhouse, burrows |
| Swamp of Sorrows | Stonardh | `Stonard` | the tusk hall in mossy brown hide | the same hall in brown, burrows, stakes |
| Stranglethorn | Grom'gol Camp | `Grom'gol Base Camp` (front entrance, beach side, aerial view) | the zeppelin tower between tusks, stakes, burrows | tower, war hall, burrows, stakes |
| Arathi | Hammerfell | `Hammerfall`, `Hammerfall1`, `Hammerfall Inn past` | grey plank barracks of the old internment camp, an inn, a palisade | camp inn, plank barracks, burrows, plank tower |
| Alterac | Frostwolf Camp | `Frostwolf Keep`, `Frostwolf Village` | a keep under a steep snowy gable ribbed with bone, round snowy huts | keep, snowy huts, burrow |
| Burning Steppes | Flame Crests | `Flame Crest` | a den in a crag, a few awnings | crag den, awnings, burrows |
| Azshara | Valormoq | `Valormok` | awnings, a burrow, plank huts | plank inn and barracks, awnings, burrows |
| Dustwallow | Brackenwall Hamlet | `Brackenwall Village` | ogre mounds with tusked stone mouths, orc huts | two ogre mounds, burrows, thatched ogre tower |
| Mulgore | Bloodhoof Hamlet | `Bloodhoof Village`, `Thunder Bluff Cataclysm` | tall tepees, a hide longhouse, round tents, totems | tepee, longhouse, round and bell tents, totem poles, drums |
| Stonetalon | Sun Rock Rest | `Sun Rock Retreat` | hide tents on the ledges | longhouse, tepee, round and bell tents |
| Thousand Needles | Freewinds Post | `Freewind Post`, `Freewind Post entrance` | tents and totems on a mesa | tepee, round and bell tents, eagle totem |
| Feralas | Camp Mojash | `Camp Mojache`, `Camp Mojache Longhouse` | two longhouses, tents, a post fence | two longhouses, tents, hide fence |
| Felwood | Bloodvenom Camp | `Bloodvenom Post` | a few tauren tents | longhouse, tents, totem poles |
| Hinterlands | Revantusk Hamlet | `Revantusk Village` | thatched halls between crossed tusks, a stilted lookout, patched tents | two thatched halls, huts, patched tents, lookout |
| Desolace | Shadowprey Hamlet | `Shadowprey Village` | thatched troll huts by the shore | hall, huts, patched tents, masks |
| Zangarmarsh | Zabra'jinn | `Zabra'jin`, `Swamprat Post` | thatched huts behind tusks | hall, huts, tusk fence and arch |
| Tirisfal | Brills | `Brill`, `Brill Town Hall`, `Brill Graveyard` | crooked timbered houses, a hall with a clock tower, a gallows | hall, chapel, houses, cart stall, gibbets |
| Silverpine | The Sepulchre | `The Sepulcher` | crypts and a chapel among graves | chapel, crypts, canvas tents |
| Hillsbrad | Tarrens Mill | `Tarren Mill`, `Tarrenmill`, `Tarren Mill church` | ruined timbered houses | hall, houses, a canvas tent |
| Western Plaguelands | The West Bulwark | `Bulwark`, `Bulwark gate` | ridge tents behind a hedge of iron-shod stakes, a cauldron | tents, spiked barricades and gate, cauldron, crypt |
| Howling Fjord | Vengeance Landings | `Vengeance Landing`, `Vengeance Landing Inn`, `New Agamand` | dark gothic houses with steep slate roofs, violet windows, plague vats | gothic inn, round houses, tower, wall and gate, vat wagon |
| Nagrand | Garadarr | `GaradarX1`, `GaradarX2`, `Nagrand Garadar Town Hall` | round clay huts banded red, a wide ring-roofed hall | ring hall, clay huts, drums |
| Terokkar | Stonebreaker Holds | `Stonebreaker Hold` (above, southeast) | the same behind stakes | the same, stakes, bone watchtower |
| Blade's Edge | Thunderlord Strongholds | `Thunderlord Stronghold` (above, northeast) | the same behind stakes | the same |
| Shadowmoon | Shadowmoon Hamlet | `ShadowmoonVillage1` to `3` | red pavilions, a wyvern tower | tower, pavilions, burrows, stakes |
| Borean Tundra | Warsong Fortress | `Warsong Hold`, `Warsong Hold zeptower` | black iron and riveted plate, red roofs, spikes | iron hold, tower, iron huts, wall |
| Dragonblight | Agmar's Hammers | `Agmar's Hammer`, `Shadowy Agmar's Hammer` | the same, smaller | hold, iron huts, wall |
| Grizzly Hills | Conquest Holds | `Conquest Hold`, `Conquest Hold south entrance` | the same in the woods, plank barracks | hold, barracks, iron huts, wall |
| Wintergrasp | Horde Landings | `Horde Landing`, `Warsong Camp` | a war camp under iron walls | hold, barracks, awnings, wall |

**The eleven scouts' camps** (Elwynn, Westfall, Redridge, Duskwood, Dun Morogh, Loch Modan, the Wetlands, Teldrassil, Darkshore, Deadwind, the Blasted
Lands) have no counterpart, as WoW's Horde has no town there: a plank longhouse, awnings and burrows round a fire, after `Valormok` and `Flame Crest`.

**Strays:** a town is 48 by 32 m, so each has six buildings or so where WoW's has up to a dozen, and stands on level ground (Freewind Post's mesa, Sun Rock's
ledges and Warsong Hold's pit aren't copied).
