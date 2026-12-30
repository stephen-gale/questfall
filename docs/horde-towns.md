# The Horde's towns, town by town

Steve, 2026-12-25: "Do a review of horde buildings and settlements. Do a census and use visual references". Every town a Horde character lands
in, set beside Warcraft Wiki's pictures of its WoW counterpart (99 looked at, a few of them of other places; they stay out of this public repository, so they're named here by
file). The city is in `docs/orgrimar.md`.

**What was wrong:** the 34 towns of `PACT_TOWNS` and the ten the two sides share were nearly all alike: Orgrimmar's wide-roofed huts, with the human
towns' stall, stone well, watchtower and gate. The Forsaken lived in human houses repainted, every tauren town was one tent repeated, every troll
town one lodge and brown tents.

**Now:** 97 buildings and pieces of their own (`scripts/blender/lm_pact.py`, `lm_pact2.py`, `lm_pact4.py` and, for the small things about the yards,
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
| Durotar | Razor Hill (Razor Hill) | `Razor Hill`, `Voracious at Razor Hill` | the stone inn under four horns and red cloth, a tiled war hall, burrows, plank watchtowers, stakes | inn, war hall, smithy, three burrows, plank tower, stakes |
| Barrens | The Crossroads (Crossroads) | `Crossroads` | the same, with tauren tents | inn, smithy, tepee, two bell tents, chicken house, plank tower, stakes |
| Ashenvale | Splintertree Post | `Splintertree Post` | the inn, a hut, three towers | inn, hut, burrow, awnings, three towers, stakes |
| Hellfire | Thrallmar | `ThrallmarThumb`, `Thrallmar Mine` | the same, in red rock | inn, war hall, mage tower, smithy, kennel, two towers, drums |
| Badlands | Kargath | `Kargath`, `Kargath Ruins` | a round hall ribbed with great tusks | tusk hall, burrow, awnings, plank tower |
| Swamp of Sorrows | Stonard | `Stonard` | the tusk hall in mossy brown hide | the great hall, the tusk hall in brown, a smithy in the same hide, three burrows, stakes |
| Stranglethorn | Grom'gol Base Camp | `Grom'gol Base Camp` (front entrance, beach side, aerial view) | the zeppelin tower between tusks, stakes, burrows | zeppelin tower, smithy, burrow, awnings, two towers, stakes |
| Arathi | Hammerfall | `Hammerfall`, `Hammerfall1`, `Hammerfall Inn past` | grey plank barracks of the old internment camp, an inn, a palisade | camp inn, the refuge, two plank barracks, three plank towers |
| Alterac | Frostwolf Village | `Frostwolf Keep`, `Frostwolf Village` | a keep under a steep snowy gable ribbed with bone, round snowy huts | keep, snowy huts, burrow |
| Burning Steppes | Flame Crest | `Flame Crest` | a den in a crag, a few awnings | crag den, awnings, burrows |
| Azshara | Valormok | `Valormok` | awnings, a burrow, plank huts | plank inn and barracks, awnings, burrows |
| Dustwallow | Brackenwall Village | `Brackenwall Village` | ogre mounds with tusked stone mouths, orc huts | two ogre mounds, burrows, thatched ogre tower |
| Mulgore | Bloodhoof Village | `Bloodhoof Village`, `Thunder Bluff Cataclysm` | tall tepees, a hide longhouse, round tents, totems | the great tepee, longhouse, druids' tent, bell tent, tepee, two huts, chicken house |
| Stonetalon | Sun Rock Retreat | `Sun Rock Retreat` | hide tents on the ledges | longhouse, druids' tent, tepees |
| Thousand Needles | Freewind Post | `Freewind Post`, `Freewind Post entrance` | tents and totems on a mesa | round tents, tepees, eagle totem |
| Feralas | Camp Mojache | `Camp Mojache`, `Camp Mojache Longhouse` | two longhouses, tents, a post fence | longhouse, great hut, round tent, tepee, hut, hide fence |
| Felwood | Bloodvenom Post | `Bloodvenom Post` | a few tauren tents | tepees, awning, totem poles |
| Hinterlands | Revantusk Village | `Revantusk Village` | thatched halls between crossed tusks, a stilted lookout, patched tents | thatched hall, the stilted shops, hut, patched tents |
| Desolace | Shadowprey Village | `Shadowprey Village` | thatched troll huts by the shore | hall, two stilted shops, four huts, masks |
| Zangarmarsh | Zabra'jin | `Zabra'jin`, `Swamprat Post` | thatched huts behind tusks | hall, three huts, two decks on giant mushrooms, tusk fence and arch |
| Tirisfal | Brill | `Brill`, `Brill Town Hall`, `Brill Graveyard` | crooked timbered houses, a hall with a clock tower, a gallows | hall, inn, smithy, stable, house, mausoleum |
| Silverpine | The Sepulcher | `The Sepulcher` | crypts and a chapel among graves | crypts, house, canvas tents |
| Hillsbrad | Tarren Mill | `Tarren Mill`, `Tarrenmill`, `Tarren Mill church` | ruined timbered houses | chapel, two-storey house, two houses, barn |
| Western Plaguelands | The Bulwark | `Bulwark`, `Bulwark gate` | ridge tents behind a hedge of iron-shod stakes, a cauldron | tents, spiked barricades and gate, cauldron, crypt |
| Howling Fjord | Vengeance Landing | `Vengeance Landing`, `Vengeance Landing Inn`, `New Agamand` | dark gothic houses with steep slate roofs, violet windows, plague vats | gothic inn, apothecary, house, gazebo, flight tower, wall and gate, vat wagon |
| Nagrand | Garadar | `GaradarX1`, `GaradarX2`, `Nagrand Garadar Town Hall` | round clay huts banded red, a wide ring-roofed hall | ring hall, lumber mill, two farms, three huts, five small ones, four towers |
| Terokkar | Stonebreaker Hold | `Stonebreaker Hold` (above, southeast) | the same behind stakes | ring hall, hut, two small ones, two bone watchtowers, stakes |
| Blade's Edge | Thunderlord Stronghold | `Thunderlord Stronghold` (above, northeast) | the same behind stakes | ring hall, lumber mill, hut, farm, two towers, stakes |
| Shadowmoon | Shadowmoon Village | `ShadowmoonVillage1` to `3` | red pavilions, a wyvern tower | mage tower, two-storey house, smithy, kennel, pig farm, plank tower, the great ribs, stakes |
| Borean Tundra | Warsong Hold | `Warsong Hold`, `Warsong Hold zeptower` | black iron and riveted plate, red roofs, spikes | iron hold, hovels, tower, awnings, wall |
| Dragonblight | Agmar's Hammer | `Agmar's Hammer`, `Shadowy Agmar's Hammer` | the same, smaller | iron barracks, awnings, two towers, wall |
| Grizzly Hills | Conquest Hold | `Conquest Hold`, `Conquest Hold south entrance` | the same in the woods, plank barracks | iron barracks, two hovels, tower, awnings, wall |
| Wintergrasp | Warsong Camp | `Horde Landing`, `Warsong Camp` | a war camp under iron walls | hold, hovel, awnings, wall |

**The eleven scouts' camps** (Elwynn, Westfall, Redridge, Duskwood, Dun Morogh, Loch Modan, the Wetlands, Teldrassil, Darkshore, Deadwind, the Blasted
Lands) have no counterpart, as WoW's Horde has no town there: a plank longhouse, awnings and burrows round a fire, after `Valormok` and `Flame Crest`.

**Strays:** most towns are 48 by 32 m; Bloodhoof, Thrallmar, Shadowprey, Zabra'jin, Garadar and Shadowmoon have 64 by 40 (`BIGGER`, `town.ts`). All stand on level ground: Freewind Post's
mesa, lift and rope bridges, Sun Rock's ledges and Warsong Hold's pit aren't copied, and two of Zabra'jin's eight mushroom decks stand, with no rope ways between them.

## Held against WoW's own list (2026-12-30)

Steve, 2026-12-30: "Any other structures we need to add?"; on a card, to check the Horde's 51 towns against WoW's list of what stands where: "Yes, after the gnomes". They had been built from
pictures, which show a town's best side: smithies, kennels, farms, mills and chicken houses had been missed, and a few of ours were in towns that haven't them (Kargath's longhouse, Shadowmoon's pavilions, the round gothic houses).
Every town now has every building WoW places in it, and as many of each (`scripts/wow-maps/townbuildings.txt`, `townbuildings.test.ts`), 24 of them new: `scripts/blender/lm_pact4.py`, each measured against WoW's own shape,
front and back. Where WoW has no building (tents, or no town of the Horde's at all), its heading says so. Each stands on WoW's own spot, with what else WoW has there (`docs/human-towns.md`, Where each thing stands); the Tauren's tall huts carry their windmill (`belltentm`) and Bloodhoof has its small and tall mills.

## Death's Breach

The Scarlet Enclave's, for Death Knights of either side (Steve 2026-12-26), after `Death_s_Breach`, `Death_Knights_at_Deaths_Breach`, `Gothik_the_Harvester_Death_s_Breach_` and
`Prince_Valanar_in_Death_Breach` (models `lm_pt_eb*`, `scripts/blender/lm_breach.py`): blue-black tents ribbed with bone, the stone dais with its tall green banner, the runeforge under a skull with a cold fire,
braziers of blue flame, a bone wagon, racks of runeblades and a fence of spikes, on scorched red-brown earth.
