# Landmark census: what WoW has in each zone, and what of it we have

Steve, 2026-12-27: "Sentinel hill is missing its iconic watch tower. Review how this slipped through and figure out a way to identify other missing
landmarks, then build them".

**How it slipped through.** Every landmark census before this one started from our own list of places (`scripts/wow-maps/marks.txt`), and that list
gives a zone's settlement only in its heading. So the places *between* the towns were counted and the towns never were. The Horde's towns were
reviewed from pictures on 2026-12-25 (`docs/horde-towns.md`); the Alliance's and the neutral ones kept the shared houses and a generic great
building, which at Sentinel Hill was a windmill. And checking the game against our own list could only ever find what the list already knew of.

**How gaps are found now.** The other way round: from WoW's list to ours. Each zone's Subregions list on Warcraft Wiki (warcraft.wiki.gg) was read for
all 61 zones and is kept in `scripts/wow-maps/places.txt`; every place on it is a landmark of ours, the town, or has its reason for not being.
`src/engine/census.test.ts` fails when a place on it is none of these, and when a town has neither its own building (`OWN`, `settlements.ts`) nor the
reason WoW's has none (`PLAIN`). A new zone needs both.

**What it still missed** (Steve 2026-12-28): things with no name of their own. Bridges (now `docs/bridges.md`), docks and ships, signposts, graveyards, Northrend's lifts, mines passed over as repeats.

## Each town's own building

Built 2026-12-27 (`scripts/blender/lm_towns.py`, `lm_towns2.py`), each from the picture named (Warcraft Wiki's; Blizzard's, so not kept here), and
checked against it side by side and in the game. The Horde's towns: `docs/horde-towns.md`.

| Zone | Town | What it's known by | Ours | Picture |
|---|---|---|---|---|
| Elwynn Forest | Goldshire | the Lion's Pride Inn: blue sagging roof, brick chimney, hanging sign | now `lm_pt_huinn`, a whole town: `docs/human-towns.md` | `Lion's_Pride_Inn, Goldshire` |
| Westfall | Sentinel Hill | Sentinel Tower: round pale stone, black slits under a flaring crown | `lm_pt_senttower` | `Sentinel_Tower, Sentinel_Hill` |
| Redridge Mountains | Lakeshire | the town hall: red roofs, timbered clock tower | `lm_pt_lakehall` | `Lakeshire_Town_Hall, Lakeshire` |
| Duskwood | Darkshire | the town hall: the same, grey and slate, its windows lit | `lm_pt_darkhall` | `Darkshire_Town_Hall, Darkshire` |
| Hillsbrad Foothills | Southshore | the town hall: brown roofs, open belfry | `lm_pt_southhall` | `Southshore_Town_Hall, Southshore` |
| Dun Morogh | Kharanos | the distillery: a stone slab under snow, a keg on the roof | `lm_pt_thunderbrew` | `Thunderbrew_Distillery, Kharanos` |
| Loch Modan | Thelsamar | the Stoutlager Inn: the same slab, grass on its drum | `lm_pt_stoutlager` | `Stoutlager_Inn, Thelsamar` |
| Wetlands | Menethil Harbor | the keep: two round towers under teal caps | `lm_pt_menethilkeep` | `Menethil_Keep, Menethil_Harbor` |
| Dustwallow Marsh | Theramore Isle | Foothold Citadel: the same keep, blue | `lm_pt_foothold` | `Foothold_Citadel, Theramore` |
| Blasted Lands | Nethergarde Keep | the keep: violet stone walls, a tower with a red cap | `lm_pt_nethergarde` | `Nethergarde, Nethergarde2` |
| Eastern Plaguelands | Light's Hope Chapel | the chapel: a steep tiled roof, a tall narrow belfry, sandbags | `lm_pt_lhchapel` | `Light's_Hope_Chapel` |
| Searing Gorge | Thorium Point | the Brotherhood's iron-banded watchtower | `lm_pt_thoriumtower` | `Thorium_Point` |
| Burning Steppes | Morgan's Vigil | the ruined tower the camp is pitched under | `lm_pt_morganruin` | `Morgan's_Vigil` |
| Stranglethorn Vale | Booty Bay | plank houses on stilts, a crow's-nest tower | now a whole town of its own: `docs/goblin-towns.md` | `Booty_Bay` |
| Tanaris | Gadgetzan | a plated dome with a spanner on it | the same | `Gadgetzan` |
| Winterspring | Everlook | the same dome in snow, a mallet on it | the same | `Everlook` |
| Teldrassil | Dolanaar | a tree-tower inn, two tiers of violet roof | `lm_pt_dolanaar` | `Dolanaar` |
| Darkshore | Auberdine | the long inn under a blue saddle roof with curling horns | `lm_pt_auberdine` | `Auberdine` |
| Ashenvale | Astranaar | the inn behind the moon gate | `lm_pt_astranaar` | `Astranaar` |
| Moonglade | Nighthaven | the great hall, green roofed | `lm_pt_nighthaven` | `Nighthaven` |
| Felwood | Emerald Sanctuary | a hide tepee beside a green-roofed lodge | `lm_pt_sanctuary` | `Emerald_Sanctuary` |
| Desolace | Nijel's Point | the pale round tower among broken columns | `lm_pt_nijeltower` | `Nijel's_Point` |
| Silithus | Cenarion Hold | the square plank keep with horned eaves | `lm_pt_cenhold` | `Cenarion_Hold` |
| Zangarmarsh | Cenarion Refuge | the same keep in blue | `lm_pt_cenrefuge` | `Cenarion_Refuge` |
| Feralas | Feathermoon Stronghold | a tree tower, green roofed | `lm_pt_feathermoon` | `Feathermoon_Stronghold` |
| Stonetalon Mountains | Stonetalon Peak | a ring of white columns | `lm_pt_stonecolonnade` | `Stonetalon_Peak` |
| Thousand Needles | Thalanaar | a small violet pagoda | `lm_pt_thalanaar` | `Thalanaar` |
| Hellfire Peninsula | Honor Hold | the round keep under a jagged red roof | `lm_pt_honorhold` | `Honor_Hold` |
| Terokkar Forest | Allerian Stronghold | a white tower with a gold wing curling up it | `lm_pt_allerian` | `Allerian, Allerian2` |
| Nagrand | Telaar | a brown draenei hull split round a crystal | `lm_pt_telaar` | `Telaar` |
| Blade's Edge Mountains | Sylvanaar | a tree tower, teal roofed | `lm_pt_sylvanaar` | `Sylvanaar` |
| Netherstorm | Area 52 | the rocket on its pad | a whole town now: `docs/goblin-towns.md` | `Area_52` |
| Shadowmoon Valley | Wildhammer Stronghold | the green gates in a dwarven wall | `lm_pt_whgate`, `lm_pt_whwall` | `Wildhammer_Stronghold, Wildhammer_Keep` |
| Borean Tundra | Valiance Keep | a round timbered tower house with a lookout | now `lm_pt_nhkeep`: `docs/human-towns.md` | `Valiance_Keep` |
| Howling Fjord | Valgarde | the same | now `lm_pt_nhtower`: `docs/human-towns.md` | none of its own; Valiance_Keep shows the same buildings |
| Dragonblight | Wintergarde Keep | the same under snow | now `lm_pt_nhkeeps`: `docs/human-towns.md` | none of its own; Valiance_Keep |
| Grizzly Hills | Amberpine Lodge | the lodge and its flaring timber tower | `lm_pt_amberpine` | `Amberpine_Lodge` |
| Zul'Drak | The Argent Stand | a troll ziggurat with a brazier on top | `lm_pt_argentstand` | `The_Argent_Stand` |
| The Storm Peaks | K3 | a goblin dome with a green bottle on it | the same | `K3` |
| Icecrown | The Argent Vanguard | the green-timbered gate towers | now `lm_pt_aggate`: `docs/human-towns.md` | `Argent_Vanguard` |
| Crystalsong Forest | Dalaran | the Violet Citadel's spires | `lm_pt_violetcitadel` | `Violet_Citadel, Dalaran_Northrend` |

(The Night Elves', Telaar's and the dwarves' are whole towns too since 2026-12-30: `docs/alliance-towns.md`.)

To add one: build it, `node scripts/landmarks.mjs <dir>`, its row in `pactSolids.ts` (`scripts/blender/solid.py`), in `TALL` (`pactTowns.ts`) if it's over
6 m, its light in `PACT_LAMPS` (`src/ui/light.ts`), then `OWN`; then `doorways.mjs` and `surfaces.mjs`. It stands facing the camera, along the back of the
town on its WoW side, with no house in front of it while there's room elsewhere (`known`, `layTown`).

## The places between the towns

WoW's lists name 1,679 places in 61 open zones (1,639 when first read). Built 2026-12-27: 29 models of their own (`scripts/blender/lm_named.py`, `lm_named2.py`; `lm_pl_*`), each checked
beside the picture named and in the game.

| Zone | Place | What it's known by | Ours | Picture |
|---|---|---|---|---|
| Elwynn Forest | Westbrook Garrison | a stone hall between two square blue-roofed towers | `lm_pl_garrison` | `Westbrook_Garrison` |
| Elwynn Forest | Stormwind Gate | white walls, blue cone roofs, a paved bridge | `lm_pl_stormgate` | Stormwind_aerial_view (from the air only: no closer picture) |
| Elwynn Forest | The Maclure Vineyards | rows of vines, a blue-roofed house, a great barrel | `lm_pl_vineyard` | `The_Maclure_Vineyards` |
| Duskwood | Beggar's Haunt | a round broken tower on a stepped stone foot | `lm_pl_beggars` | `Beggar's_Haunt` |
| Eastern Plaguelands | Plaguewood Tower | the same tower among mushrooms, red flags | `lm_pl_plaguetower` | `Plaguewood_Tower` |
| Eastern Plaguelands | Scarlet Basilica | a pale cathedral front, tall blue windows | `lm_pl_basilica` | `The_Scarlet_Basilica` |
| Dun Morogh | Anvilmar | a dwarven hall set in the snowy rock | `lm_pl_anvilmar` | `Anvilmar` |
| Dun Morogh | Steelgrill's Depot | a stone garage and the siege engine outside | `lm_pl_steelgrill` | `Steelgrill's_Depot` |
| Loch Modan | Algaz Station | the round bunker with grass on its roof | `lm_pl_algaz` | `Algaz_Station` |
| Wetlands | Dun Algaz | the gate through the mountain, red dwarven shields | `lm_pl_dunalgaz` | `Dun_Algaz` |
| Wetlands | Grim Batol | dark towers and a barred gate in the rock | `lm_pl_grimbatol` | `Grim_Batol` |
| Tirisfal Glades | Faol's Rest | a violet stone tomb and its statue | `lm_pl_faolsrest` | `Faol's_Rest` |
| Stranglethorn Vale | Janeiro's Point | the goblin statue with its arms spread | `lm_pl_janeiro` | `Janeiro's_Point` |
| Ashenvale | Silverwing Outpost | a violet temple on a stepped foot | `lm_pl_silverwing` | `Silverwing_Outpost` |
| Azshara | Thalassian Base Camp | a pale tent, red banners, dug-up ruins | `lm_pl_thalassian` | `Thalassian_Base_Camp` |
| Azshara | Arcane Pinnacle | a crag with a winding stair and an orb in a ring | `lm_pl_arcane` | `Arcane_Pinnacle` |
| The Barrens | Bael'dun Keep | the dwarves' bunker with lit slits | `lm_pl_baeldun` | `Bael'dun_Keep` |
| The Barrens | Ratchet | round goblin huts by the quay (was only a jetty; its dock: `docs/docks.md`) | `lm_pl_ratchet` | `Ratchet` |
| The Barrens | Fray Island | the fighting ring and its hulk | `lm_pl_fray` | `Fray_Island` |
| Mulgore | The Great Gate | the timber gate with its totems | `lm_pl_greatgate` | `The_Great_Gate` |
| Dustwallow Marsh | Mudsprocket | goblin huts and pipes in the mud | `lm_pl_mudsprocket` | `Mudsprocket1` |
| Silithus | The Swarming Pillar | the hive's horned spire | `lm_pl_swarm` | `The_Swarming_Pillar` |
| Silithus | Valor's Rest | a moon gate, a hide canopy, a camp | `lm_pl_valorsrest` | `Valor's_Rest` |
| Hellfire Peninsula | The Path of Glory | the road of bones between iron spikes | `lm_pl_glory` | `The_Path_of_Glory, Path_of_Glory` |
| Shadowmoon Valley | Ata'mal Terrace | the draenei terrace and its green crystals | `lm_pl_atamal` | `Ata'mal_Terrace` |
| Shadowmoon Valley | Oronok's Farm | an orc hut over its tuber field | `lm_pl_oronok` | `Oronok's_Farm` |
| Dragonblight | Surge Needle | a dark spike pouring violet light into the ground | `lm_pl_surge` | `Surge_Needle` |
| The Storm Peaks | Temple of Life | the titans' ruined green temple | `lm_pl_templelife` | `Temple_of_Life` |
| Icecrown | Cathedral of Darkness | a ring of black saronite spires | `lm_pl_cathedral` | `Cathedral_of_Darkness` |

And these from models we had, whose WoW buildings are the same as ones built before:

| Zone | Place | Picture |
|---|---|---|
| Elwynn Forest | The Stonefield Farm | The_Stonefield_Farm |
| Duskwood | Roland's Doom | Roland's_Doom |
| Redridge Mountains | Rethban Caverns | Rethban_Caverns |
| Tirisfal Glades | The Zeppelin Tower | the tower at Grom'gol |
| Eastern Plaguelands | Browman Mill | Browman_Mill |
| The Hinterlands | Zun'watha | Zun'watha |
| Badlands | Dustbelch Grotto | Dustbelch_Grotto |
| Burning Steppes | Slither Rock | Slither_Rock |
| Swamp of Sorrows | Misty Reed Post | Misty_Reed_Post |
| Stranglethorn Vale | Yojamba Isle, Nek'mani Wellspring | Yojamba_Isle, Nek'mani_Wellspring |
| Teldrassil | Rut'theran Village | Rut'theran_Village |
| Ashenvale | Silverwind Refuge, Bathran's Haunt, Forest Song | Silverwind_Refuge, Bathran's_Haunt, Forest_Song |
| Ashenvale | Zoram'gar Outpost | none of its own: the Horde's camp as at Misty_Reed_Post |
| Durotar | Echo Isles, The Zeppelin Tower | Echo_Isles; the tower at Grom'gol |
| Desolace | Ghost Walker Post | Ghost_Walker_Post |
| Dustwallow Marsh | Tabetha's Farm | Tabetha's_Farm |
| Un'Goro Crater | Fungal Rock, The Shaper's Terrace | Fungal_Rock, The_Shaper's_Terrace |
| Hellfire Peninsula | Cenarion Post | Cenarion_Post |
| Netherstorm | Tuluman's Landing | Tuluman's_Landing |
| Borean Tundra | Naxxanar, Winterfin Village | Naxxanar; the murlocs' huts as in Azuremyst |

Islands that lie off our land stand on the nearest shore: Janeiro's Point, Yojamba Isle, Rut'theran Village, the Echo Isles and Fray Island.

**What is still not there** is in `places.txt`, each with its reason. The ones marked `more` (another troll ruin in a zone with six, another trading post)
are the first to add when a zone has room; most have 20 landmarks or more already.

To add one: its line in `marks.txt` (`outland/` and `northrend/` have their own) with WoW's own map %, `python3 scripts/wow-maps/marks.py` (it finds the nearest
open ground clear of the towns and the rest, and says how far that is), `plans.py`, then its line in `places.txt`. A new model also needs its kind in
`landmarks.ts` (`OwnMark`, `MARK_NAMES`, `MARK`, `DRESSED`), its solids (`landmarkSolids.ts`) and its light (`KINDS`, `light.ts`).

## The second look

Steve, 2026-12-27: "check any other gaps for your landmark reviews. What else could have slipped through your criterion?" What the first criterion (a
name on WoW's list is ours, or has a reason) couldn't see, and what was done:

1. **Reasons given without looking.** They came from the wiki's words. 462 places left out were held against WoW's picture: some two dozen were
   buildings worth having.
2. **Ours in name only.** A place counted once a landmark bore its name, whatever stood there. 218 drawn with a shared model were held against
   their pictures; ten were wrong. `scripts/wow-maps/borrowed.txt` lists those that remain, and a new one fails the test until it's looked at.
3. **Ways into dungeons.** WoW's lists of a zone's places leave most out. Each dungeon and raid must now have its way in standing in its zone (`DOORS`).
4. **Lists cut short.** Long wiki pages lost their ends when read: 40 more names, Borean Tundra's most of all.
5. **"Part of" another place.** 188 names counted as part of a bigger landmark; each was held against its picture in the third look, below.
6. **Not caught yet:** a town needed only its one best-known building (since 2026-12-30 every building is listed: `scripts/wow-maps/townbuildings.txt`); statues, ships and docks WoW gives no name aren't on any list; the Isle of
   Quel'Danas and Hrothgar's Landing aren't zones of ours.

Built after it (`scripts/blender/lm_named3.py`, `lm_named4.py`; each beside its picture and in the game):

| Zone | Place | What it is | Ours |
|---|---|---|---|
| Azshara | Temple of Arkkoran | a domed marble temple, twin gables, a long stair (was a heap of stones) | `lm_pl_arkkoran` |
| Azshara | Ravencrest Monument | the fallen statue: its feet on a plinth, the head beside | `lm_pl_ravencrest` |
| Swamp of Sorrows | Temple of Atal'Hakkar | the sunken temple's top: a stepped terrace under a bowed stone crown (was a ruin in a pool) | `lm_pl_hakkar` |
| Ashenvale | Blackfathom Deeps | the three-tiered open shrine over the way in (had nothing) | `lm_pl_blackfathom` |
| Alterac Mountains | Lordamere Internment Camp | a stockade of long barracks and watchtowers | `lm_pl_internment` |
| Loch Modan | The Farstrider Lodge | the elven lodge under a sweeping violet roof | `lm_pl_farstrider` |
| Wetlands | Dragonmaw Gates | the great timber gate in its stone wall | `lm_pl_dragonmaw` |
| Silithus | Southwind Village | broken night elf towers and a torn pavilion | `lm_pl_southwind` |
| Silithus | The Scarab Dais | the gong on its dark stair | `lm_pl_scarabdais` |
| Felwood | Irontree Woods | ironwood ancients round a pool of green slime | `lm_pl_irontree` |
| Felwood, Winterspring, Azshara | Timbermaw Hold, Timbermaw Post | a tunnel through a bear's jaws, carved posts | `lm_pl_timbermaw` |
| Mulgore | Kodo Rock | one blue-black standing stone with its signs | `lm_pl_kodorock` |
| Feralas | Lariss Pavilion | a ring of marble columns on a drum | `lm_pl_lariss` |
| Stranglethorn Vale | Venture Co. Operations Center | the goblins' office on stilts, gears and pipes | `lm_pl_ventureco` |
| Eastern Plaguelands | Stratholme | the burning gate and the fountain before it | `lm_pl_stratholme` |
| Blade's Edge Mountains | Northmaul Tower | the ogres' hide-hung tower | `lm_pl_maultower` |
| Grizzly Hills | Evergreen Trading Post | a log blockhouse | `lm_pl_bearpost` |
| Grizzly Hills | Vordrassil's Heart | the great hollow limb, fallen | `lm_pl_vordheart` |
| Howling Fjord | Ember Spear Tower | the vrykul watchtower, red shingles | `lm_pl_speartower` |
| Howling Fjord | Ivald's Ruin | a titan pillar in its scaffolds | `lm_pl_ivald` |
| Dragonblight | Scarlet Tower | a white round tower in its ring wall | `lm_pl_scarlettower` |
| Icecrown | The Crimson Cathedral | a white cathedral, red windows, a round stair | `lm_pl_crimson` |
| Icecrown | Kul'galar Keep | the skull-faced keep in the peaks | `lm_pl_kulgalar` |
| Icecrown | The Fleshwerks | the vat on its legs (was a slag pit) | `lm_pl_fleshwerks` |
| Wintergrasp | Central Bridge | the titans' bridge, three gates along it | `lm_pl_titanbridge` |
| Zul'Drak | Zim'Abwa | a loa's idol between torches | `lm_pl_idolhead` |
| Sholazar Basin | The Bones of Nozronn | a giant's skull grown through with crystals | `lm_pl_nozronn` |

From models we had: the Temples of Invention and of Order (Storm Peaks), Crusaders' Pinnacle (Icecrown), North Gate Pass (Loch Modan), New Agamand
(Howling Fjord), Venomspite (Dragonblight), Drakil'jin Ruins (Grizzly Hills).

## The third look: parts of bigger places

2026-12-27. The 188 places written `Part = Whole` in `places.txt` were held against WoW's pictures: 153 have one, 35 have none and stay as they were.
About 120 are there already in their whole's model or beside it. 31 weren't, and are now: 20 places on 18 models of their own
(`scripts/blender/lm_named5.py`), 11 from models we had. Each has a mark of its own, so `places.txt` names it plainly.

| Zone | Place | What it is | Ours |
|---|---|---|---|
| Duskwood | Forlorn Rowe | Morbent Fel's long rotting house, boards sprung, a horned ridge | `lm_pl_forlorn` |
| Arathi Highlands | Tower of Arathor | a fat round tower bound in rust, a gabled head under a green roof | `lm_pl_arathor` |
| Dustwallow Marsh | Swamplight Manor | a low bog house, a plank walk between yellow pointed posts | `lm_pl_swampmanor` |
| Shadowmoon Valley | Slag Watch, Deathforge Tower | a square block tower, battlements jettied out, a stair up its side | `lm_pl_slagwatch` |
| Shadowmoon Valley | Netherwing Mines | a flared mouth of boards and ribs in a dark hill, green crystals | `lm_pl_netherwingmine` |
| Netherstorm | Access Shaft Zeon (by Manaforge Ultris) | a hatch in violet rock under a crimson awning | `lm_pl_shaftzeon` |
| Borean Tundra | Transitus Shield | the violet bubble over the red dragons' camp, see-through and walked into | `lm_pl_transitus` |
| Howling Fjord | Westguard Inn | a tall timbered inn, beams through its ridge, a shield on a boom | `lm_pl_westguardinn` |
| Grizzly Hills | Voldrune Dwelling | a half-giant's drum of studded stone and a leaning plank room | `lm_pl_voldrune` |
| Dragonblight | Fordragon Hold | a scaffolded stone tower, a stump of a second, a blue standard | `lm_pl_fordragon` |
| Dragonblight | The Half Shell | the inn on a sea turtle's back | `lm_pl_halfshell` |
| Zul'Drak | Reliquary of Pain, Reliquary of Agony | a round floor in fire, four ramps, a ring of horns | `lm_pl_reliquary` |
| Zul'Drak | Mam'toth Crater | cracked plates over blue light in a bowl of rock | `lm_pl_mamcrater` |
| Sholazar Basin | Waygate | two titan pillars and a curtain of white light | `lm_pl_waygate` |
| Icecrown | Balargarde Fortress | a blunt ribbed keep, a slit of firelight up its face | `lm_pl_balargarde` |
| Icecrown | Battlescar Spire | a long bearded face of green stone in a notch of the peaks | `lm_pl_battlescar` |
| Icecrown | Halls of the Ancestors | the vrykul's timber doorway in the mountain | `lm_pl_ancestors` |
| The Storm Peaks | The Pit of the Fang | the ring of plank stands and cold blue fires | `lm_pl_fangpit` |

From models we had: Echo Ridge Mine (Elwynn Forest), Night Web's Hollow (Tirisfal Glades), Wildervar Mine (Howling Fjord), Wintergarde Mine and
Mausoleum (Dragonblight), Thandol Span's Wetlands end, Ruins of Kel'Theril (Winterspring), Ufrang's Hall and Ironwall Dam (Icecrown); and South Gate
Outpost (Dun Morogh) and Drak'Sotra Fields (Zul'Drak), which had the wrong model. WoW's wiki gives no map spot for Balargarde Fortress, Ironwall Dam,
the reliquaries or the crater, so those stand where its words put them.

## The fourth look: every one against several pictures

Steve, 2026-12-27: "I need you to get multiple images of each and review your output. I shouldn't need to spot check". So a new landmark
is finished only when it has been pictured **in the game, in its own zone's light**, and set beside at least two pictures of WoW's (its wiki still,
and frames of players' videos) and gone down line by line: outline, number of parts, round or square, what each part is made of, colours.
What the renders in Blender hid and the game showed:

- Rock, snow, bone and hides drawn as bricks or shingles, tan stone as planks: the shader was guessing from the colour. Now `matter.py` says.
- Warm zones (Silithus, Grizzly Hills, Nagrand, the Barrens) turn brown to orange: paint for them must be greyer and darker than the picture.
- Round towers where WoW's are square (Theramore), crystal where WoW has fire (Nozronn), a doorway buried in its own rock (Shaft Zeon).

## The fifth look: the older landmarks

The 431 looks the first landmarks have between them (a model in a zone) were given the same pictures and the same look. About 55 fell short:

- 25 stood on a shared model that their WoW picture plainly isn't, and have their own now (`lm_older.py`; which goes where, `OLDER` in `landmarks.ts`):
  Helm's Bed Lake, Gol'Bolar Quarry and Amberstill Ranch, the Wetlands' marshes, Ironbeard's Tomb, Talramas, Death's Stand, Crystalvein Mine,
  the Bulwark, Brightwood Grove, Lake Al'Ameth, Stillwater Pond, the Broken Front, Death's Rise, the Conflagration, the Forgotten Pools, Grol'dom
  Farm, the Expedition Armory, Frostsaber Rock, Corin's Crossing, Terrordale, Light's Breach and Aerie Peak among them.
- A dozen took a closer model that we had: Zeb'Halak, Drak'Tharon Keep, Zol'Maz, Plaguewood, Satyrnaar, Splithoof Crag, the Gaping Chasm...
- The rest were reshaped or recoloured: the Ghostlands' ziggurats, Dalaran's and the Eco-Dome's bubbles (light now, with something inside), the
  Fel Pits, the Cryo-Core, the Vector Coil, the Shrine of Dath'Remar, the Dead Mire, Lethlor Ravine.
- Rock, bone and hide are painted as themselves on every older model.
- Three kinds could be seen only from behind (a waterfall that was all cliff): `BACKED` in `landmarks.ts` turns them to the camera.

Traps: a flat paint in place of a wrong one loses detail (Steve, of Telaar: "before looks like the textures are higher detail and quality?"), so set
the old picture beside the new one too; a pool painted too grey is drawn as cloth, not water (`surfaces.mjs` asks for some colour in it).

The Scarlet Enclave's (as a Death Knight) and Silverpine's (as the Horde) were looked at last: all matched but Beren's Peril, a rock cave now.

## The places passed over (2026-12-30)

Steve, of the goblins' towns: "How were these missed, and what else could be missing still?" Twenty-four places with buildings of their own in WoW had been
settled in `places.txt` with a word (`land`, `isle`, `more`, `small`), which nobody had held against a list of what stands there. WoW's own placements
(AzerothCore's `vmaps`, for measuring only) say how many buildings each has, and each is built with all of them, as one model (`lm_skipped.py`, `lm_pl_*`; the counts:
`townbuildings.txt`, its `mark` sections): Alcaz Island, Ravenholdt, Blackhoof Village, Hatchet Hills, the Barrier Hills, Mosswalker Village, Pal'ea, Bloodmaul Camp,
Boulder'mok, Veil Vekh, Lithic and Reskk, Wyrmskull, Mightstone Quarry, both of Sketh'lon's, Westwind, the Ivar Patch, Valgan's Field, Boha'mu, the Mag'har Grounds, Drak'Agal,
Jintha'kalar and Purgation Isle. Alcaz and Purgation stand on islands of their own (`isles.txt`), reached by wading, with the mobs WoW has on them.

- A reason in a word isn't a reason. Before writing `land` or `small`, count the buildings within the place on WoW's list.
- A place wider than 14 m has its houses told apart (`src/ui/apart.ts`), so only the one hiding you turns to glass.
- A band's spots in `isles.txt` are whole cells: one at 97.5 stands nowhere, and says nothing.

### The villages (2026-12-30; Steve on a card: "Both, villages first")

Fifty-two places that are villages in WoW were one model of two or three houses here. Each now has every house WoW has in it, 460 in all, standing apart and to be
walked between: `scripts/wow-maps/villages.txt` lists them (the piece, and which way and how far from the middle WoW's stands), `node scripts/wow-maps/villages.mjs [id]` lays them out into
`src/engine/villages.ts` (never by hand), `markProps` sets them down, `villages.test.ts` holds them. The 88 houses towns had no model for are `lm_houses.py` (`lm_vh_*`); the rest are the towns' own.

- They stand nearer each other than WoW's, as our zones are smaller; doors look toward the middle, but never away from the camera.
- A new village: its row in `villages.txt`, `villages.mjs <id>`, its houses' solids (`solid.py`), then look at it in the game.
- `solid.py` read a file the game's scripts had written wrongly (corners' numbers side by side), which gave a lamp post three metres of unseen wall. `villages.test.ts` caught it: gaps between houses are measured from what's solid.

### Everything left: lone buildings, camps, caves and islands (2026-12-30; Steve on a card: "Yes, everything left")

After the settlements and villages, what WoW builds that no list of ours had: 132 named places (`more`, `small`, `isle`) and 76 spots with no name of their own (a farm by the road, a watchtower, the Barrens' centaur tents), 208 in all, and
Grizzly Hills' Arriga Footbridge (`bridges.ts`). `scripts/wow-maps/outposts.txt` has each at its measured spot in WoW and what stands there, with 90 models of their own (`lm_posts.py`, `lm_vh_*`; each set beside WoW's picture);
`node scripts/wow-maps/outposts.mjs [zone]` seats them on the nearest ground clear of roads, towns, landmarks and deep water, and says which had to move. `villages.test.ts` holds each to within 14 m of WoW's spot, or to whose ground is in the way (`FURTHER`).

- They were missed because the unnamed ones are on nobody's list: only WoW's own placements (`vmaps`) have them. A new zone: list its buildings from there, take off what stands in a town or landmark of ours, and the rest are its outposts.
- A cave's place is not in the placements: the client's own table of buildings and areas (`WMOAreaTable`) names it.
- No road goes to one, and no errand, scout or patrol: they are for finding.
- Left out: what lies past the edge of our maps (Darkshore's troll village, Stranglethorn's eastern ogre mound), up a peak, under water, or with no spot in WoW's data (`places.txt` says which).
- Islands brought in to our sea's edge: Tidus Stair, Jaguero Isle, the Isle of Dread, Solarsal and Ranazjar Isle (`isles.txt`), with the mobs WoW has on them.

### Where they stand (2026-12-30; Steve: "Don't guess where these new towns etc go. Ensure they match the zone maps")

WoW's land says, every 33 m, which place it belongs to. `scripts/wow-maps/areas.py <data.zip>` holds every landmark of ours to that: of 1,071, 907 stood in their own place (or within 16 m), 92 have no land by their name (their
spots are their buildings' own), and about 65 were out, 47 of them by more than 24 m or away from their houses. Those 47 were moved: Wintergrasp's towers, workshops, bridge, falls and steppe (mixed up from end to end), the Temple of Wisdom, the Bones of Nozronn,
Coldrock Quarry, Cauldros Isle, Heart's Blood and Rage Fang Shrines, Boulder Hills, Windyreed Pass, the Venture Co. Operations Center, Jotunheim (it had stood on Njorndar Village), Plaguewood Tower and the rest.
Why they passed: `zonespots.txt` checks our spots against the % in `marks.txt`, and those % were wrong themselves, read off guides or a like-named spot. Check the source, not only that we follow it.

- Wrath drew some zones' maps on another window than vanilla's: by it all the Eastern Plaguelands lie 28 m out. `areas.py` takes each zone's own middle error off first.
- The 30 left are 16 to 40 m from the edge of their place, where a mountain, the sea or a neighbour stands in the way; Rut'theran Village and Janeiro's Point are past the edge of our maps.
- A landmark in the hills has its clearing cut for it (`cut`, `isles.txt`: Rage Fang Shrine).
