# The Horde's towns, town by town

Steve, 2026-12-25: "Do a review of horde buildings and settlements. Do a census and use visual references". Every town a Horde character lands
in, set beside Warcraft Wiki's pictures of its WoW counterpart (99 looked at, a few of them of other places; they stay out of this public repository, so they're named here by
file). The city is in `docs/orgrimar.md`.

**What was wrong:** the 34 towns of `PACT_TOWNS` and the ten the two sides share were nearly all alike: Orgrimmar's wide-roofed huts, with the human
towns' stall, stone well, watchtower and gate. The Forsaken lived in human houses repainted, every tauren town was one tent repeated, every troll
town one lodge and brown tents.

**Now:** 77 buildings and pieces of their own (`scripts/blender/lm_pact.py`, `lm_pact2.py` and, for the small things about the yards,
`lm_pact3.py`; `lm_pt_<id>.glb`). A town is a row in
`src/engine/pactTowns.ts` (its halls, homes, stall, middle, fence, gate, watchtower), laid out by `layTown`: the halls along the back facing you, nothing
over 6 m in the front half, no building's back to the camera. Fourteen of its people's own things (`yard`: stores, spits, hide
racks, spears, fish racks, graves) go in wherever the ground is barest, clear of every path and door; Orgrimmar's are `YARDS` in `orgrimar.ts`. What's solid is measured by `solid.py` into `src/engine/pactSolids.ts`.
`pact.test.ts` fails if a building in a row finds no room or has no model.

To add or change one: build it (`python scripts/blender/lm_pact.py /tmp/pt <id>`), `node scripts/landmarks.mjs /tmp/pt`, its row in `pactSolids.ts`, its
light in `PACT_LAMPS` (`src/ui/light.ts`) if it burns, then its place in a town's row.

## The towns

| Zone | Ours (WoW's) | Pictures | What WoW's has | Ours is built of |
|---|---|---|---|---|
| Durotar | Razor Hill (Razor Hill) | `Razor Hill`, `Voracious at Razor Hill` | the stone inn under four horns and red cloth, a tiled war hall, burrows, plank watchtowers, stakes | inn, war hall, burrows, plank tower, stakes |
| Barrens | The Crossroads (Crossroads) | `Crossroads` | the same, with tauren tents | the same and bell tents |
| Ashenvale | Splintertree Post | `Splintertree Post` | the same | inn, war hall, burrows, stakes |
| Hellfire | Thrallmar | `ThrallmarThumb`, `Thrallmar Mine` | the same, in red rock | the same and war drums |
| Badlands | Kargath | `Kargath`, `Kargath Ruins` | a round hall ribbed with great tusks | tusk hall, longhouse, burrows |
| Swamp of Sorrows | Stonard | `Stonard` | the tusk hall in mossy brown hide | the same hall in brown, burrows, stakes |
| Stranglethorn | Grom'gol Base Camp | `Grom'gol Base Camp` (front entrance, beach side, aerial view) | the zeppelin tower between tusks, stakes, burrows | tower, war hall, burrows, stakes |
| Arathi | Hammerfall | `Hammerfall`, `Hammerfall1`, `Hammerfall Inn past` | grey plank barracks of the old internment camp, an inn, a palisade | camp inn, plank barracks, burrows, plank tower |
| Alterac | Frostwolf Village | `Frostwolf Keep`, `Frostwolf Village` | a keep under a steep snowy gable ribbed with bone, round snowy huts | keep, snowy huts, burrow |
| Burning Steppes | Flame Crest | `Flame Crest` | a den in a crag, a few awnings | crag den, awnings, burrows |
| Azshara | Valormok | `Valormok` | awnings, a burrow, plank huts | plank inn and barracks, awnings, burrows |
| Dustwallow | Brackenwall Village | `Brackenwall Village` | ogre mounds with tusked stone mouths, orc huts | two ogre mounds, burrows, thatched ogre tower |
| Mulgore | Bloodhoof Village | `Bloodhoof Village`, `Thunder Bluff Cataclysm` | tall tepees, a hide longhouse, round tents, totems | tepee, longhouse, round and bell tents, totem poles, drums |
| Stonetalon | Sun Rock Retreat | `Sun Rock Retreat` | hide tents on the ledges | longhouse, tepee, round and bell tents |
| Thousand Needles | Freewind Post | `Freewind Post`, `Freewind Post entrance` | tents and totems on a mesa | tepee, round and bell tents, eagle totem |
| Feralas | Camp Mojache | `Camp Mojache`, `Camp Mojache Longhouse` | two longhouses, tents, a post fence | two longhouses, tents, hide fence |
| Felwood | Bloodvenom Post | `Bloodvenom Post` | a few tauren tents | longhouse, tents, totem poles |
| Hinterlands | Revantusk Village | `Revantusk Village` | thatched halls between crossed tusks, a stilted lookout, patched tents | two thatched halls, huts, patched tents, lookout |
| Desolace | Shadowprey Village | `Shadowprey Village` | thatched troll huts by the shore | hall, huts, patched tents, masks |
| Zangarmarsh | Zabra'jin | `Zabra'jin`, `Swamprat Post` | thatched huts behind tusks | hall, huts, tusk fence and arch |
| Tirisfal | Brill | `Brill`, `Brill Town Hall`, `Brill Graveyard` | crooked timbered houses, a hall with a clock tower, a gallows | hall, chapel, houses, cart stall, gibbets |
| Silverpine | The Sepulcher | `The Sepulcher` | crypts and a chapel among graves | chapel, crypts, canvas tents |
| Hillsbrad | Tarren Mill | `Tarren Mill`, `Tarrenmill`, `Tarren Mill church` | ruined timbered houses | hall, houses, a canvas tent |
| Western Plaguelands | The Bulwark | `Bulwark`, `Bulwark gate` | ridge tents behind a hedge of iron-shod stakes, a cauldron | tents, spiked barricades and gate, cauldron, crypt |
| Howling Fjord | Vengeance Landing | `Vengeance Landing`, `Vengeance Landing Inn`, `New Agamand` | dark gothic houses with steep slate roofs, violet windows, plague vats | gothic inn, round houses, tower, wall and gate, vat wagon |
| Nagrand | Garadar | `GaradarX1`, `GaradarX2`, `Nagrand Garadar Town Hall` | round clay huts banded red, a wide ring-roofed hall | ring hall, clay huts, drums |
| Terokkar | Stonebreaker Hold | `Stonebreaker Hold` (above, southeast) | the same behind stakes | the same, stakes, bone watchtower |
| Blade's Edge | Thunderlord Stronghold | `Thunderlord Stronghold` (above, northeast) | the same behind stakes | the same |
| Shadowmoon | Shadowmoon Village | `ShadowmoonVillage1` to `3` | red pavilions, a wyvern tower | tower, pavilions, burrows, stakes |
| Borean Tundra | Warsong Hold | `Warsong Hold`, `Warsong Hold zeptower` | black iron and riveted plate, red roofs, spikes | iron hold, tower, iron huts, wall |
| Dragonblight | Agmar's Hammer | `Agmar's Hammer`, `Shadowy Agmar's Hammer` | the same, smaller | hold, iron huts, wall |
| Grizzly Hills | Conquest Hold | `Conquest Hold`, `Conquest Hold south entrance` | the same in the woods, plank barracks | hold, barracks, iron huts, wall |
| Wintergrasp | Warsong Camp | `Horde Landing`, `Warsong Camp` | a war camp under iron walls | hold, barracks, awnings, wall |

**The eleven scouts' camps** (Elwynn, Westfall, Redridge, Duskwood, Dun Morogh, Loch Modan, the Wetlands, Teldrassil, Darkshore, Deadwind, the Blasted
Lands) have no counterpart, as WoW's Horde has no town there: a plank longhouse, awnings and burrows round a fire, after `Valormok` and `Flame Crest`.

**Strays:** a town is 48 by 32 m, so each has six buildings or so where WoW's has up to a dozen, and stands on level ground (Freewind Post's mesa, Sun Rock's
ledges and Warsong Hold's pit aren't copied).

## Death's Breach

The Scarlet Enclave's, for Death Knights of either side (Steve 2026-12-26), after `Death_s_Breach`, `Death_Knights_at_Deaths_Breach`, `Gothik_the_Harvester_Death_s_Breach_` and
`Prince_Valanar_in_Death_Breach` (models `lm_pt_eb*`, `scripts/blender/lm_breach.py`): blue-black tents ribbed with bone, the stone dais with its tall green banner, the runeforge under a skull with a cold fire,
braziers of blue flame, a bone wagon, racks of runeblades and a fence of spikes, on scorched red-brown earth.
