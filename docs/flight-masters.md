# Flight masters

Who keeps the flight point in each zone, on what beast, and what stands round it (Steve 2026-12-24: "Review how the flight
masters looks. Look at visual references. Any other props around them for example"). From warcraft.wiki.gg's table of flight
masters and the picture of each (Blizzard's: not kept here). Who stands where: `FLIERS` in `src/engine/peoples.ts`. The
figures: `FLIGHT` in `scripts/blender/townsfolk.py`. The roosts and banners: `scripts/blender/lm_flight.py`. The beast on its
roost: `ROOSTED` in `src/ui/folk.ts`; flown: `View.FLIERS` in `src/ui/view.ts`. A new zone needs a place in `FLIERS`.

## The people

| Figure | WoW's | What makes it | Zones | Verdict |
|---|---|---|---|---|
| `flyer_human` | Dungar Longdrink, Thor, Cedrik Prose | red leather, gold spread wing, fleece cuffs, tan breeches, goggles | Stormwind, plains, westfall, arathi, deadwind | matches; shoulders softer |
| `flywoman_human` | Ariena Stormfeather, Felicia Maline, Shellei Brondir, Darla Harris, Alexandra Constantine | the same | redridge, haunted, wetlands, hillsbrad, blastedlands | matches |
| `flyer_dwarf` | Thorgrum Borrelson, Guthrum Thunderfist, Gyll, Baldruc, Brubeck Stormfoot | the same in Wildhammer orange-red | dunmorogh, lochmodan, hinterlands, peaks, jungle, dustwallow, shadowmoon | matches; hair always red |
| `flywoman_dwarf` | Khaelyn Steelwing, Lanie Reed, Bera Stonehammer, Borgus Stoutarm | the same, no goggles | epl, searinggorge, desert, hellfire | hellfire's Krill Bitterhue wears plate and a tabard: strays |
| `flyer_gnome` | Bibilfaz Featherwhistle | the same, big goggles | plague, alterac, sholazar | matches; sholazar's flying machine not built |
| `greenflyer_dwarf` | Furnan Skysoar | green leather, no emblem | terokkar | matches |
| `flyer_nightelf`, `flywoman_nightelf` | Vesprystus, Baritanas Skyriver, Cloud Skydancer, Jarrodenus; Daelyshia, Caylais Moonfeather, Maethrya, Sindrayl | dark blue feathers, orange trim, a blue gem | teldrassil, desolace, silithus, cove; darkshore, moonwood, moonglade, snow | matches; midriff covered |
| `redflyer_nightelf` | Amerun Leafshade | drab leather, red cuffs, hood edge and boots | bladesedge | matches |
| `flyer_orc` | Devrak, Doras, Gorrik, Breyk, Burok | fur-mantled shoulders, open vest, orange fur cuffs | badlands, swamp, barrens, durotar | matches |
| `flyer_tauren`, `flywoman_tauren` | Tal, Tak, Gorrim; Nyse, Shyn | the same mantle, tan for her | canyons, mulgore, felwood; thousandneedles, forest | matches |
| `flyer_deathless` | Michael Garrett, Karos Razok | open brown vest, green breeches, purple garter, bone-spiked shoulder, pink goggles | silverpine, tirisfal | matches; stands straight, no broom |
| `flyer_goblin` | Krexcil, Gryfe | dark leather | crater, netherstorm | matches |
| `snowflyer_goblin` | Skizzle Slickslide, Arzo Safeflight | white fur | stormpeaks, wintergrasp | matches; no hat |
| `flywoman_draenei` | Furgu, Munci | maroon top, white breeches | zangarmarsh, nagrand, azuremyst, bloodmyst | matches |
| `folk_ebon_human` | Grimwing | a Death Knight's plate, by a skeletal Scourge Gryphon on its bone roost, a skull banner | enclave | matches |
| `flyer_highelf` | Aludane Whitecloud | violet waistcoat, white sleeves | crystalsong | matches |
| `flyer_bloodelf` | Skymistress Gloaming, Skymaster Sunwing | red top and breeches, one gold-edged shoulder, tan boots | eversong, ghostlands | matches |
| `northflyer_human` | Tomas Riverwell, Rodney Wells | gold and blue | borean, dragonblight | matches |
| `argent_human`, `argentwoman_orc` | Aedan Moran; Gurric | the Argent grey tabard | icecrown; zuldrak | matches; no plate shoulders |
| the townswomen | Vana Grey; Pricilla Winterwind | a plain dress; a robe | grizzly; howlingfjord | existing townsfolk |

A few of ours stand where WoW has no flight master, or had none in Classic (plains, deadwind, zangarmarsh's refuge): they take
the nearest that suits.

## The beasts, roosts and banners

| Beast | Where | Roost, and what's by it | Pictures | Banner |
|---|---|---|---|---|
| gryphon | the Alliance's and the goblins' | a timber trough on stumps, strapped with blue iron, full of hay; barrels, a bale, straw | Gryphon, Stormwind Gryphon Roost, Gryphon Aviary | gryphon on red |
| hippogryph | the night elves', and wherever WoW's keeps them (felwood, zangarmarsh, nagrand) | a low, dark, curved cradle of hay on red posts; a low table with a blue candle, a bowl | Talonbranch Glade, Rut'theran Village | stag's head on violet, on a pale bent pole |
| wyvern | the orcs' and tauren's | upright split logs bound in rope, hay on top; a barrow, a drum, straw | Wyvern, Wyvern Roost, Wind Rider Roost Thunder Bluff | wyvern on oxblood |
| bat | the Forsaken's | a crooked post and beam with iron skulls, a spiked hoop, chains and rings, the bat hung asleep; a shovel, a bucket, dirty straw | The Sepulcher | bat on black: no picture found, so ours |
| dragonhawk | the Blood Elves' (eversong, ghostlands) | a cream and ochre dais with a red cushion, gold horns curling up round it | Silvermoon's | phoenix on red |

The banners are after WoW's own flight-point signs (Flight master gryphon, hippogryph, wyvern).

**The Horde's** (2026-12-24; `PACT_FLIERS`, `src/engine/peoples.ts`): in its own towns, and in the neutral ones, a Horde character flies by
wyvern from orcs and oxkin, or by bat from the Forsaken, on the same roosts and banners. In Orgrimmar the wyverns are at the foot of the Sky Tower.

**The other capitals'** (2026-12-25; `docs/capitals.md`): Ironforge a dwarf with a gryphon, Darnassus a nightwood elf and the Exodar a draenei with hippogryphs, Thunder Bluff
an oxkin with a wyvern, the Undercity a Forsaken and Silvermoon a blood elf with bats, Shattrath a blood elf and Dalaran a human with gryphons. Each lists his side's other capitals.
