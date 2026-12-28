# Each zone's environment, matched to its WoW zone

Steve, 2026-12-19: "Match every one of our zones to the equivalent WoW zone in terms of environment". Each wild zone
was set beside in-game screenshots of the WoW zone (or zones) it stands for (from the WoW wiki's zone and subzone
pages, kept with the comparison panels in the project files under `environment-density/`), and its scenery tuned to
read like them at our camera, without changing the flat KayKit look.

## What every WoW zone shares, and what we changed for all

- **Trees many times a player's height, crowns over the camera.** WoW's trees carry broad crowns high on long bare
  trunks, so under them you see trunks and the floor, and a wood is a hall of trunks, not a wall of crowns at eye
  level. Ours stood 3.5 to 7.5 m, crowns right at the camera (15 m back, 8.5 m up: view.ts `CAM_BEHIND`), so woods
  read as green blobs and 8 of 32 camp spots had a crown dithered over the screen. Now each zone's trees grow by its
  `TREE_GROW` (world.ts) and thin by its square where you walk among them, and those get their trunks drawn out
  (`tall_<kind>`: ui/world.ts stretches everything under 30% of a tree's height by 2.3, the crown riding up on it).
  The walls of zones you can't walk through are left as they were: grown, they hung over the camera as it swung
  round behind you (the swamp's thickets), and thinned they'd open gaps onto ground you can't reach. So in the
  unwooded zones it's their lone trees out on open ground that grow.
- **Great rock round the edge.** WoW frames its views with mountains behind the trees. Ours were Medieval Hexagon's
  hex-tile mountains, toy terraces of cone pines with yellow rims, the same in every zone. Now three rugged crags
  (`lm_crag_a/b/c`, scripts/blender/lm_crag.py) in each zone's own rock (`CRAG_ROCK` in ui/world.ts), the same
  footprint so the edge's collision holds. (The canyons, the Barrens, the crater and the Plaguelands ring theirs with
  their own rocks, as before.)
- **Roads lined.** Elwynn's and Westfall's roads run between rough post-and-rail fences, Duskwood's between fences
  and hanging lanterns. `ROADSIDE` (world.ts) lays a zone's fence (`lm_fence_rail`, scripts/blender/lm_fence_rail.py)
  along straight stretches of its roads, with gaps, and its lamp posts now and then.

## Zone by zone

| Zone | WoW | What its WoW zone looks like | Trees ×  | Edge rock | Roadside |
|---|---|---|---|---|---|
| Elwynn Forest | Elwynn, Westfall | Elwynn: huge broad oaks on long trunks, lush grass, stumps and logs, fenced roads, farms; Westfall: open golden fields, lone autumn trees | 2.4 | warm grey | rail fence |
| Duskwood | Duskwood, Silverpine | Towering dark oaks with massive trunks, cobbled road with lantern posts and fences, blue-teal gloom; Silverpine's very tall thin pines | 2.6 | blue-grey | grey fence, lanterns |
| The Barrens | the Barrens | Flat tan savanna, big flat-topped acacias well apart, red-brown bluffs, oases of palms | 2.2 | own bluffs | — |
| Mistvale | Ashenvale | Enormous trees with violet and teal crowns, thick undergrowth, rivers, night-elf ruins | 2.8 | violet grey | — |
| The Skyspire Canyons | Stonetalon, Thousand Needles, Desolace | Sheer canyon walls, sparse tall dead pines, mesas and spires, bare ground | 2.0 | own sandstone | — |
| The Swamp of Sorrows | Wetlands, Dustwallow, Swamp of Sorrows | Flat marsh and pools, reeds, broad-crowned trees, mossy dripping willows, haze | 2.4 | olive grey | — |
| Thornmaw Jungle | Stranglethorn | Dense tall jungle canopy, ferns, camps of tents, ruins | 2.6 | mossy | — |
| Azshara | Azshara (Booty Bay's cape) | Red and orange autumn trees, rocky shore, ruins | 1.3 (palms grown less: grown more they hung over the camera) | tan | — |
| The Hinterlands | the Hinterlands, Arathi | Tall conifers on rolling hills, orange rock outcrops, troll ruins | 2.4 | orange | odd fence |
| Feralas | Feralas | Gigantic trees, deep green haze, vines | 1.6 (its trees were already tall) | mossy green | — |
| Tanaris | Tanaris | Open dunes, very sparse: bones, wreckage, the odd cactus valley; rocky mountains far off | 1.6 (cacti) | sandy | — |
| Un'Goro Crater | Un'Goro | Green haze, tall vine-hung trees, tree ferns and palms, rock pillars, hot springs | 1.9 | own crags | — |
| Burning Steppes | Burning Steppes | Red sky, ash ground, obsidian spires, lava, ruins; few trees | 1.5 | charcoal | — |
| Felwood | Felwood | Giant pale trunks, red-orange leaf litter, jade ooze streams, glowing mushrooms | 1.6 | dark | — |
| Winterspring | Winterspring, Dun Morogh | Snowy hills, tall snow-laden pines in clumps, frozen lakes | 2.4 | ice grey | — |
| Western Plaguelands | the Plaguelands | Orange-brown haze, dead red pines, blighted farms, broken fences | 2.2 | own crags | broken fence |

## Follow-ups (2026-12-19, Steve: "Keep going and don't stop until all are done")

- **The Swamp of Sorrows:** a thicket's rim is reeds, bushes and thin palms, its willows back in its heart, so the paths run
  through open marsh (rim willows hung their crowns over the camera).
- **Grass to the hero's size** (Steve: "the grass looks quite tall compared to our character"): the hero is about
  1.65 m, short in the leg; grass had reached his chest. Ground cover now drawn at 0.55 of its old size (grass to the
  knee or shin, flowers about the ankle, as in WoW's Northshire shots), and the zones' grass, flower and low fern props
  likewise (`LOW_FIT`). A ring of far grass out to 76 m was tried and taken out (Steve wants a high frame rate: the
  ground's painted grass carries the distance); draw calls 389 → 369 at an Elwynn Forest camp.
- **The Barrens:** khaki grass ground (no sand ripples) with broad patches of rust-red dirt, paler tan roads.

## The old world's zones, each its own (2026-12-24)

Steve: "Do a review of landscape environment props and landmarks. Ensure all zones match their wow counterparts with relevant
scenery etc". Zones that shared a look had shared its trees, rocks and grass (Westfall was Elwynn in gold light, Azshara a tropical
beach). Each was set beside up to nine pictures of its WoW zone (warcraft.wiki.gg's; the sheets and ours beside them are in the
project's files, `scenery-review/`), and those that strayed have their own row now, as the far continents' zones do:

- what grows and stands: `HOME_SCENERY` in `src/engine/homeScenery.ts` (`farProps` in world.ts lays it out), in the zone's own
  colours by a tint on the model's name (`un_pine_1~silver`: `TINTS` in `src/ui/tints.ts`), so no new models are loaded;
- its ground, roads, haze and map colours: `FAR_LOOK` in `src/ui/farLooks.ts`; its grass and flowers: `COVER` in `src/ui/cover.ts`.

| Zone | Trees, rocks and roadsides | Ground and light |
|---|---|---|
| Elwynn | broad green oaks, stumps and logs, rail fences | its look's |
| Westfall | gold grass, few trees, all of them rust or olive, hay and rail fences | gold grass |
| Redridge | red-orange earth and rock, olive-gold trees | red-orange earth under olive grass |
| Duskwood | huge dark trees and bare ones, dark grass, fences and lanterns, graves only at its landmarks | dark green-blue grass, brown paths |
| Deadwind Pass | grey-blue rock and gnarled grey trees, hardly a blade of grass | grey-blue dust and rock |
| Dun Morogh | blue-white pines, many of them | its look's |
| Loch Modan | green pines among grey-tan boulders | fresh green on tan earth |
| Wetlands | umbrella trees and willows over golden reeds | green-brown marsh under open sky |
| Arathi | open golden-green moor, grey boulders, a few round pale trees, old dry-stone walls | golden-green moor |
| Hillsbrad | pines turning yellow, red and green together | green turning gold |
| Alterac | grey boulders, yellow and green pines, snow lying thin between | thin snow over grey stone and dull green |
| The Hinterlands | dark pines, tall and close, and orange boulders | deep green under its pines |
| Silverpine | tall blue-green pines in the gloom, grey-green rock | grey-green grass in a cold mist |
| Tirisfal | olive pines and dead ones, orange rock | olive grass, orange-brown bare earth, a green dusk |
| The Western Plaguelands | olive-brown pines, broken farm fences | brown earth in an orange-brown haze |
| The Eastern Plaguelands | rust-red conifers, burnt-orange ground, great tan toadstools | burnt-orange ground in a brown haze |
| Badlands | red rock and orange boulders, dead trees with their arms up | red earth, orange in the sun |
| The Searing Gorge | burnt brown rock and burnt trees | burnt brown rock and ash |
| The Burning Steppes | black rock, spikes of burnt trees | grey-brown ash over black rock |
| The Swamp of Sorrows | mossy willows and roots over reeds, an orange-brown gloom | brown mire in an orange-brown gloom |
| The Blasted Lands | red earth and rock, hardly a tree | blood-red earth |
| Teldrassil | great trees in magenta and purple, some olive, over green ground | green grass in a violet dusk |
| Darkshore | grey-olive conifers on pale trunks, grey ground, bracken | grey ground, a cold grey-blue dusk |
| Moonglade | rounded dark teal trees | teal-green grass by moonlight |
| Stonetalon | red rock, green pines and dead snags | red-brown earth, dull green grass on it |
| Durotar | orange-red earth, rounded rocks, flat acacias, cacti | orange-red dust |
| Mulgore | a pale gold-green sea of grass, cream rock, tall lone pines | pale gold-green grass to the horizon |
| Thousand Needles | tan mesas on cracked pale ground | cracked tan ground under a bright, pale haze |
| Dustwallow | brown mire, bare trees and mossy ones, gold-brown reeds | grey-brown mud in a heavy mist |
| Tanaris | pale cream sand and rock, cacti, the odd palm | pale cream sand under a clear, white-hot sky |
| Silithus | tan-brown waste, purple and amber crystal, the hives' spikes | tan-brown dust in an orange haze |
| Azshara | orange grass under red, orange and gold conifers, bare black trees, grey-brown rock | orange grass above a cold sea |
| Winterspring | tall snowy pines with violet in their shadows | its look's |

Seven kept their scenery, since the looks they lend others were made for them and they already fit their pictures: the Barrens,
Stranglethorn, Ashenvale, Feralas, Felwood, Un'Goro and Desolace (kept in Classic's grey; most of the wiki's pictures are of the
Cataclysm's green one). Three of them have ground of their own now: Ashenvale's blue-green, Felwood's brown, Un'Goro's deep green.
Outland's seven zones and Northrend's ten were set beside their pictures the same way (the wiki's Shadowmoon Valley is mostly Draenor's:
ours is Outland's): only Sholazar (too lime) and the ferns of Grizzly Hills and Howling Fjord (too yellow) strayed. The forest
pack's cube-shaped stones are gone from every zone (`CUBES` in world.ts).

**Landmarks** that weren't what stands there in WoW were changed for what is (56, in `scripts/wow-maps/marks.txt`): centaur
villages in Desolace, thorn dens for the Barrens' quilboar, harpy roosts, ogre camps, the Arathi circles, silithid hives, troll ruins in
the Hinterlands, bandit camps in Alterac, the digs in the Badlands. The Overlook Cliffs and Ironstone Plateau are bare crags in their zone's
stone (`crag`). No tree stands over a landmark or between it and the camera (`unhide` in world.ts). Three places with nothing of ours like them have no set piece
(the Cleft, Thistleshrub Valley, Irontree Woods).

## Eversong, the Ghostlands and the draenei's isles (2026-12-26)

From 183 pictures of the four zones. Models of their own in `scripts/blender/lm_newlands.py` (trees, rocks, plants, wreckage), placed by `HOME_SCENERY`.

| Zone | What WoW's has | Ours |
|---|---|---|
| Eversong Woods | great cream trunks under gold leaf, small red and rose trees, tan thumbs of rock, curled lamps, cobbled roads; the Dead Scar burnt through the middle | the same; green turf (at first it was all ochre), the Scar with spikes, bones and char |
| Ghostlands | bone-pale dead trees hung with web, blue slate, teal weed, a dim blue-green night; the Scar and Deatholme brown | the same; its pools are real water |
| Azuremyst Isle | slate-blue firs far over your head, rose trees, grey-green rock, tall teal weed, violet crystal and hull off the ship; Ammen Vale carpeted in magenta and blue flowers | the same, the vale a country of its own |
| Bloodmyst Isle | the same firs, some crimson, some bare; maroon rock, gold weed, red crystal under a burning sky; clean in the south-east | the same |
| Plaguelands: The Scarlet Enclave | tall dark spruces bare to half their height, round green trees, golden grass, hay and pumpkins, grey rock; the Breach: burnt pines, toadstools, bones | olive turf with gold through it, brown lanes; the Breach's red-brown scorched earth |

## Weather (2026-12-28)

Steve: "There shouldn't be wind / sandstorm in Stonetalon Mountains. Take a look at which zones get which weather in real wow." Ours had gone by a zone's
look, so every zone drawn with the red canyons' look had sandstorms, and every green one rain. Now each place has a row of its own (`WEATHER`, `src/ui/weather.ts`),
from the list on warcraft.wiki.gg's "Weather effects" page, vanilla to Wrath; whatever isn't on that list has none.

| Weather | Where |
|---|---|
| Rain | Arathi Highlands, Ashenvale, Azshara, Darkshore, Deadwind Pass, Desolace, Durotar, Duskwood, Dustwallow Marsh, Eastern Plaguelands, Elwynn Forest, Feralas, Hillsbrad Foothills, The Hinterlands, Loch Modan, Mulgore, Redridge Mountains, Silverpine Forest, Stranglethorn Vale, Teldrassil, Tirisfal Glades, Un'Goro Crater, Westfall, Wetlands; Zangarmarsh; Sholazar Basin; Orgrimmar, Thunder Bluff, Darnassus; Stratholme, Zul'Gurub, and Scarlet Monastery's graveyard, cloisters and gardens |
| Snow | Alterac Mountains, Dun Morogh, Winterspring, Dragonblight, The Storm Peaks |
| Sandstorms | Badlands, Silithus, Tanaris, the Ruins of Ahn'Qiraj and the open terrace of the Temple |
| Arcane storms | Azuremyst Isle, Netherstorm |
| Blood rain | Plaguelands: The Scarlet Enclave |
| Lightning, with no rain | Blasted Lands |
| None | Stonetalon Mountains, The Barrens, Thousand Needles, Felwood, Moonglade, Western Plaguelands, Searing Gorge, Burning Steppes, Swamp of Sorrows, Eversong Woods, Ghostlands, Bloodmyst Isle; the rest of Outland and Northrend; every other city and dungeon |

Not as WoW: Stormwind has none (Steve: "It shouldn't rain in stormwind"). Left out: the rain in Dragonblight's Emerald Dragonshrine alone, and Freya's in Ulduar, which are a corner and a fight, not a place's weather.
The falling flakes and drifting dust a zone always has are its air (`LOOKS`, `gfx.ts`), not weather.
