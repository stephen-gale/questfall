# The zones' maps

Steve (2026-12-23): "Gather the map of each wow vanilla zone and dungeon ... Even zones that are similar should be split
out now ... create a copy of the map annotated with the location of the main settlement, roads, landmarks, where mobs
camps are, chests are ... Questfall zones will be made 2x the current size ... build a zone for each of them in
Questfall. For the naming I now want them to be as close as possible to the wow original. A small spelling or word
change if needed." And: "Make the wow dungeons as just other zones for our pool of zones when quests are taken." (Since 2026-12-24 the dungeons and raids are entered at the Meeting Stone instead: no quests in them.)

So there are **40 zones and 26 dungeons**, each laid out from the WoW map it stands for. Raids aren't in.

- **The plans** in `docs/zone-maps/` are our own drawings of each zone as the game has it, annotated: the settlement,
  roads, landmarks by name, each mob pocket and its tier, chests and the lair.
- **Blizzard's original maps** and the copies annotated over them are not in this public repository (Steve chose a
  private one): `stephen-gale/questfall-maps`. Compare against them before changing a zone's layout.
- **The data** is `src/engine/maps/data.ts`, written by `scripts/wow-maps/` (its README says how to rebuild it), never by
  hand. `src/engine/maps/index.ts` (`layMap`) makes it walkable and lays the roads; `biomeZone` in `world.ts` peoples it.
- **Checked** by `src/engine/maps.test.ts` for all of them: everything can be walked to, roads end only at somewhere, no
  mob on a road, murlocs by water, enough of a quest's mobs in one place, its edge closed (no zone is walked out of: Steve 2026-12-24).

A zone's **look** is whose ground, scenery, light and boss it has; zones sharing one are told apart by their own cast
(`TONES` in `src/ui/gfx.ts`), layout, landmarks and mobs. The levels are those the zone rises through with you, all its mobs and quests at once (`RANGE`, `tuning.ts`).

## Zones

| Zone | Code | WoW's | Level | Settlement | Look |
|---|---|---|---|---|---|
| [Elwynn Forest](zone-maps/elwynn.jpg) | `plains` | Elwynn Forest | 1–9 | Goldshire | plains |
| [Duskwood](zone-maps/duskwood.jpg) | `haunted` | Duskwood | 18–27 | Darkshire | haunted |
| [Westfall](zone-maps/westfall.jpg) | `westfall` | Westfall | 10–17 | Sentinel Hill | plains |
| [Redridge Mountains](zone-maps/redridge.jpg) | `redridge` | Redridge Mountains | 15–22 | Lakeshire | plains |
| [Dun Morogh](zone-maps/dunmorogh.jpg) | `dunmorogh` | Dun Morogh | 1–9 | Kharanos | snow |
| [Loch Modan](zone-maps/lochmodan.jpg) | `lochmodan` | Loch Modan | 10–17 | Thelsamar | hinterlands |
| [Wetlands](zone-maps/wetlands.jpg) | `wetlands` | Wetlands | 20–27 | Menethil Harbor | swamp |
| [Arathi Highlands](zone-maps/arathi.jpg) | `arathi` | Arathi Highlands | 30–37 | Refuge Pointe | hinterlands |
| [Hillsbrad Foothills](zone-maps/hillsbrad.jpg) | `hillsbrad` | Hillsbrad Foothills | 20–32 | Southshore | hinterlands |
| [Alterac Mountains](zone-maps/alterac.jpg) | `alterac` | Alterac Mountains | 30–37 | Chillwind Camp | snow |
| [The Hinterlands](zone-maps/hinterlands.jpg) | `hinterlands` | The Hinterlands | 40–47 | Aerie Peak | hinterlands |
| [Silverpine Forest](zone-maps/silverpine.jpg) | `silverpine` | Silverpine Forest | 10–17 | The Sepulcher | haunted |
| [Tirisfal Glades](zone-maps/tirisfal.jpg) | `tirisfal` | Tirisfal Glades | 1–9 | Brill | haunted |
| [Western Plaguelands](zone-maps/wpl.jpg) | `plague` | Western Plaguelands | 51–55 | Chillwind Point | plague |
| [Eastern Plaguelands](zone-maps/epl.jpg) | `epl` | Eastern Plaguelands | 53–58 | Light's Hope Chapel | plague |
| [Badlands](zone-maps/badlands.jpg) | `badlands` | Badlands | 35–42 | Kargath | canyons |
| [Searing Gorge](zone-maps/searinggorge.jpg) | `searinggorge` | Searing Gorge | 45–47 | Thorium Point | peaks |
| [Burning Steppes](zone-maps/burningsteppes.jpg) | `peaks` | Burning Steppes | 50–55 | Morgan's Vigil | peaks |
| [Swamp of Sorrows](zone-maps/swampofsorrows.jpg) | `swamp` | Swamp of Sorrows | 35–42 | Stonard | swamp |
| [Blasted Lands](zone-maps/blastedlands.jpg) | `blastedlands` | Blasted Lands | 45–52 | Nethergarde Keep | canyons |
| [Deadwind Pass](zone-maps/deadwind.jpg) | `deadwind` | Deadwind Pass | 55–58 | Deadman's Crossing | haunted |
| [Stranglethorn Vale](zone-maps/stranglethorn.jpg) | `jungle` | Stranglethorn Vale | 30–42 | Booty Bay | jungle |
| [Teldrassil](zone-maps/teldrassil.jpg) | `teldrassil` | Teldrassil | 1–9 | Dolanaar | moonwood |
| [Darkshore](zone-maps/darkshore.jpg) | `darkshore` | Darkshore | 10–17 | Auberdine | moonwood |
| [Ashenvale](zone-maps/ashenvale.jpg) | `moonwood` | Ashenvale | 18–27 | Astranaar | moonwood |
| [Stonetalon Mountains](zone-maps/stonetalon.jpg) | `canyons` | Stonetalon Mountains | 15–24 | Sun Rock Retreat | canyons |
| [The Barrens](zone-maps/barrens.jpg) | `barrens` | The Barrens | 10–22 | The Crossroads | barrens |
| [Durotar](zone-maps/durotar.jpg) | `durotar` | Durotar | 1–9 | Razor Hill | canyons |
| [Mulgore](zone-maps/mulgore.jpg) | `mulgore` | Mulgore | 1–9 | Bloodhoof Village | plains |
| [Thousand Needles](zone-maps/thousandneedles.jpg) | `thousandneedles` | Thousand Needles | 25–32 | Freewind Post | canyons |
| [Desolace](zone-maps/desolace.jpg) | `desolace` | Desolace | 30–37 | Nijel's Point | canyons |
| [Feralas](zone-maps/feralas.jpg) | `forest` | Feralas | 40–47 | Camp Mojache | forest |
| [Dustwallow Marsh](zone-maps/dustwallow.jpg) | `dustwallow` | Dustwallow Marsh | 35–42 | Theramore | swamp |
| [Tanaris](zone-maps/tanaris.jpg) | `desert` | Tanaris | 40–47 | Gadgetzan | desert |
| [Un'Goro Crater](zone-maps/ungoro.jpg) | `crater` | Un'Goro Crater | 48–52 | Marshal's Refuge | crater |
| [Silithus](zone-maps/silithus.jpg) | `silithus` | Silithus | 55–58 | Cenarion Hold | desert |
| [Azshara](zone-maps/azshara.jpg) | `cove` | Azshara | 45–52 | Talrendis Point | cove |
| [Felwood](zone-maps/felwood.jpg) | `felwood` | Felwood | 48–52 | Emerald Sanctuary | felwood |
| [Winterspring](zone-maps/winterspring.jpg) | `snow` | Winterspring | 55–58 | Everlook | snow |
| [Moonglade](zone-maps/moonglade.jpg) | `moonglade` | Moonglade | 55–58 | Nighthaven | moonwood |

## Northrend

Steve, 2026-12-23: "Do outland and northrend zones and mobs. Have them at level 60 too." The outdoor zones, from Wrath's own maps and
spawns the same way (`WOW_SET=northrend`, `scripts/wow-maps/northrend/`; data in `src/engine/maps/northrend.ts`).

| Zone | Code | WoW's | Level | Settlement | Look |
|---|---|---|---|---|---|
| [Borean Tundra](zone-maps/borean.jpg) | `borean` | Borean Tundra | 60 | Valiance Keep | barrens |
| [Howling Fjord](zone-maps/howlingfjord.jpg) | `howlingfjord` | Howling Fjord | 60 | Valgarde | hinterlands |
| [Dragonblight](zone-maps/dragonblight.jpg) | `dragonblight` | Dragonblight | 60 | Wintergarde Keep | snow |
| [Grizzly Hills](zone-maps/grizzly.jpg) | `grizzly` | Grizzly Hills | 60 | Amberpine Lodge | forest |
| [Zul'Drak](zone-maps/zuldrak.jpg) | `zuldrak` | Zul'Drak | 60 | The Argent Stand | snow |
| [Sholazar Basin](zone-maps/sholazar.jpg) | `sholazar` | Sholazar Basin | 60 | Nesingwary Base Camp | jungle |
| [The Storm Peaks](zone-maps/stormpeaks.jpg) | `stormpeaks` | The Storm Peaks | 60 | K-3 | snow |
| [Icecrown](zone-maps/icecrown.jpg) | `icecrown` | Icecrown | 60 | The Argent Vanguard | snow |
| [Crystalsong Forest](zone-maps/crystalsong.jpg) | `crystalsong` | Crystalsong Forest | 60 | Dalaran | moonwood |
| [Wintergrasp](zone-maps/wintergrasp.jpg) | `wintergrasp` | Wintergrasp | 60 | Valiance Landing Camp | snow |
Each has its own trees, rocks, plants, ground, light and sky too (`src/engine/scenery.ts`, `src/ui/farLooks.ts`).

## Outland

Steve, 2026-12-23, the same way (`WOW_SET=outland`, `scripts/wow-maps/outland/`; data in `src/engine/maps/outland.ts`). Each has its own
scenery over its look (`src/engine/scenery.ts`).

| Zone | Code | WoW's | Level | Settlement | Look |
|---|---|---|---|---|---|
| [Hellfire Peninsula](zone-maps/hellfire.jpg) | `hellfire` | Hellfire Peninsula | 60 | Honor Hold | canyons |
| [Zangarmarsh](zone-maps/zangarmarsh.jpg) | `zangarmarsh` | Zangarmarsh | 60 | Cenarion Refuge | swamp |
| [Terokkar Forest](zone-maps/terokkar.jpg) | `terokkar` | Terokkar Forest | 60 | Allerian Stronghold | forest |
| [Nagrand](zone-maps/nagrand.jpg) | `nagrand` | Nagrand | 60 | Telaar | plains |
| [Blade's Edge Mountains](zone-maps/bladesedge.jpg) | `bladesedge` | Blade's Edge Mountains | 60 | Sylvanaar | canyons |
| [Netherstorm](zone-maps/netherstorm.jpg) | `netherstorm` | Netherstorm | 60 | Area 52 | canyons |
| [Shadowmoon Valley](zone-maps/shadowmoon.jpg) | `shadowmoon` | Shadowmoon Valley | 60 | Wildhammer Stronghold | peaks |

## The Blood Elves' and the Draenei's

Steve, 2026-12-26: "Blood elf and Draenai seem to be missing. If they are, we need full census on the areas" (`WOW_SET=newlands`, `scripts/wow-maps/newlands/`; data in
`src/engine/maps/newlands.ts`). Eversong and the Ghostlands are the Horde's alone, Azuremyst and Bloodmyst the Alliance's. Each has a second country of its own ground, trees and light
(`Cave.patch`): the Dead Scar, Deathholme, Ammen Vale, Bloodmyst's clean south. The Scarlet Enclave is the Death Knights' alone, of either side (`barred`, `risen.ts`), its Breach the second country.

| Zone | Code | WoW's | Level | Settlement | Look |
|---|---|---|---|---|---|
| [Eversong Woods](zone-maps/eversong.jpg) | `eversong` | Eversong Woods | 1–9 | Falconwing Square | plains |
| [Ghostlands](zone-maps/ghostlands.jpg) | `ghostlands` | Ghostlands | 10–17 | Tranquillien | haunted |
| [Azuremyst Isle](zone-maps/azuremyst.jpg) | `azuremyst` | Azuremyst Isle | 1–9 | Azure Watch | moonwood |
| [Bloodmyst Isle](zone-maps/bloodmyst.jpg) | `bloodmyst` | Bloodmyst Isle | 10–17 | Blood Watch | moonwood |
| [Plaguelands: The Scarlet Enclave](zone-maps/enclave.jpg) | `enclave` | Plaguelands: The Scarlet Enclave | 55–58 | Death's Breach | plaguelands |

WoW's other zones that ours has not: the Isle of Quel'Danas (dailies and Sunwell Plateau, which is its own place here; Steve asked for it only if needed: it isn't) and Hrothgar's Landing.

## Dungeons

Zones like the rest: quests are taken to them from the board and they're flown to. Corridors and large rooms, wide and
never a maze, with no roads; the settlement is a camp of tents at the way in.

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Ragefire Chasm](zone-maps/d_ragefire.jpg) | `ragefire` | Ragefire Chasm | 13 | Orgrimmar | peaks | The Cavern Mouth, The Molten Rise, Trogg Warrens, The Burning Hollow, Ember Nook, Oggleflint's Rest, Searing Blade Hold, Taragaman's Maw, Jergosh's Circle, Bazzalan's Ledge |
| [Wailing Caverns](zone-maps/d_wailingcaverns.jpg) | `wailingcaverns` | Wailing Caverns | 17 | Disciples' Rest | swamp | The Weeping Tunnel, Fang Pool, Kresh's Water, Dreamer's Rock, Crag of the Everliving, The Coiled Grotto, Verdan's Bough, The Serpents' Hollow, The Webbed Dead End, Screaming Gully, Lord Serpentis's Terrace, Lord Pythas's Den, The Dripping Fork, Skum's Wallow, The Crocolisk Bank |
| [The Deadmines](zone-maps/d_deadmines.jpg) | `cave` | The Deadmines | 17 | Moonbrook | cave | The Defias Hideout, Miners' Rest, Rhahk'Zor's Chamber, The Mast Room Way, The Lumber Hall, The Winding Shaft, The Goblin Foundry, Ironclad Cove, The Iron Deck, The Smuggler's Beach |
| [Shadowfang Keep](zone-maps/d_shadowfang.jpg) | `shadowfang` | Shadowfang Keep | 22 | Pyrewood Village | crypt | The Holding Cells, The Kennels, The Courtyard, The Stables, The Kitchens, Commander Springvale's Chapel, The Banquet Hall, The West Gallery, The Guards' Walk, The Lower Tower, Fenrus's Lair, The Laboratory, The Wall Walk, The Battlements, The Upper Walk, Arugal's Chamber |
| [Blackfathom Deeps](zone-maps/d_blackfathom.jpg) | `blackfathom` | Blackfathom Deeps | 24 | The Zoram Strand | cove | The Drowned Stair, The Pool of Ask'ar, Lady Sarevess's Rest, Ghamoo-ra's Bank, The Tidepools, Gelihast's Shrine, The Forgotten Tunnel, Moonshrine Ruins, The Moonshrine Sanctum, The Shallow Way, Aku'mai's Pool |
| [The Stockade](zone-maps/d_stockade.jpg) | `stockade` | The Stockade | 24 | The Mage Ward | crypt | The Guard Hall, The South Cells, The Riot Cells, The Warden's Row, The West Cells, The Hanging Cells, Kam Deepfury's Cells, The East Cells, The West Block, Bazil Thredd's Ring |
| [Gnomeregan](zone-maps/d_gnomeregan.jpg) | `gnomeregan` | Gnomeregan | 29 | The Lift Hall | crypt | The Hall of Gears, The Clean Zone, The Dormitory, Grubbis's Tunnel, The Launch Bay, The Engineering Labs, The Waste Pit, The Lower Labs, The Tinkers' Court |
| [Razorfen Kraul](zone-maps/d_razorfenkraul.jpg) | `razorfenkraul` | Razorfen Kraul | 29 | Thornside Camp | barrens | The Bramble Gate, Kraul Roost, Death Speaker's Hollow, The Hog Pens, Overlord Ramtusk's Ground, Roogug's Stand, The Thorn Ring, The Spirit Thorns, The Winding Briar, Charlga's Roots, The Sealed Way, Blind Hunter's Lair, Willix's Shaft, Agathelos's Wallow |
| [Scarlet Monastery Graveyard](zone-maps/d_scarletgraveyard.jpg) | `scarletgraveyard` | Scarlet Monastery: Graveyard | 28 | The Whispering Gate | haunted | The Pilgrims' Corridor, The Chamber of Atonement, The Cloister, The North Plots, The South Plots, The Forlorn Graveyard, Azshir's Grave, The Fallen Champion's Rest, Ironspine's Row, The Honor's Tomb |
| [Scarlet Monastery Library](zone-maps/d_scarletlibrary.jpg) | `scarletlibrary` | Scarlet Monastery: Library | 33 | The Huntsman's Door | crypt | The Huntsman's Cloister, The Kennel Yard, Houndmaster's Rest, The Reading Cloister, The Gallery of Treasures, The Athenaeum, The Restricted Stacks, The Scriptorium, Doan's Study |
| [Scarlet Monastery Armory](zone-maps/d_scarletarmoury.jpg) | `scarletarmoury` | Scarlet Monastery: Armory | 35 | The Drill Door | crypt | The Drill Passage, The Training Ground, The Footman's Hall, The Barracks, The Hounds' Hall, The Hall of Champions, Herod's Ring |
| [Scarlet Monastery Cathedral](zone-maps/d_scarletcathedral.jpg) | `scarletcathedral` | Scarlet Monastery: Cathedral | 36 | The Pilgrims' Door | crypt | The Lower Cloister, The Chapel Gardens, The West Barracks, The East Barracks, The Fountain Court, The West Walk, The East Walk, The Crimson Cathedral, The Vestry, Fairbanks's Chamber, The High Altar |
| [Razorfen Downs](zone-maps/d_razorfendowns.jpg) | `razorfendowns` | Razorfen Downs | 37 | The Barrow Gate | plague | The Caller's Chamber, Withered Thorns, The Boneyard, The Bonewind Way, Tuten'kash's Gong, Plaguemaw's Hall, Mordresh's Pit, The Hog Barrow, The Spiral of Thorns, The Webbed Barrow, The Crypt Burrow, Amnennar's Approach |
| [Uldaman](zone-maps/d_uldaman.jpg) | `uldaman` | Uldaman | 41 | The Dig Site | cave | The Hall of the Keepers, The North Vault, The South Vault, Baelog's Camp, The Map Room, The Fallen Vault, The Bat Hollow, The Echomok Cavern, Ironaya's Chamber, Stonevault Warrens, The Scorpid Run, The Obsidian Hollow, Annora's Room, The Stone Cells, The Shadowforge Way, Shadowforge City Gate, Galgann's Hearth, Grimlok's Hold, The Khaz'gor Walk, The Chamber of Khaz'mul, The Discs' Vault |
| [Zul'Farrak](zone-maps/d_zulfarak.jpg) | `zulfarak` | Zul'Farrak | 44 | Sandsorrow Watch | desert | The Sand Gate, The Scarab Ground, Gahz'rilla's Pool, Theka's Court, Antu'sul's Den, Zum'rah's Graves, The Prisoners' Stair, The Hexers' Ground, Ukorz's Court, The Sacred Rise, The Chief's Ground |
| [Maraudon](zone-maps/d_maraudon.jpg) | `maraudon` | Maraudon | 46 | The Purple Crystal | crater | The Orange Crystal Way, Noxxion's Hollow, The Noxious Bough, The Wicked Grotto, The Purple Way, Khan Kolk's Rest, Lord Vyletongue's Court, Celebras's Grove, Earthsong Falls, The Thorn Garden, Landslide's Shelf, The Poison Falls, Rotgrip's Wallow, Zaetar's Bank, Zaetar's Grave |
| [The Temple of Atal'Hakkar](zone-maps/d_sunkentemple.jpg) | `sunkentemple` | The Temple of Atal'Hakkar | 50 | The Broken Stair | crypt | The Hall of Masks, The Hall of Serpents, The North-West Tomb, Sanctum of the Fallen God, The Lower West Hall, Jammal'an's Door, The Lower East Hall, Zolo's Corner, The Chamber of the Dreamers, The Shade's Chamber, The Pit of Refuse, The Sludge Well |
| [Blackrock Depths](zone-maps/d_blackrockdepths.jpg) | `blackrockdepths` | Blackrock Depths | 52 | The Molten Span | crypt | The Prison Gate, The Detention Block, The Ring of Law, The Slag Pit, The Shrine of Thaurissan, West Garrison, The Manufactory, The Grim Guzzler, The Black Vault, Fineous's Works, The Black Anvil, The Dark Iron Highway, The Summoners' Tomb, The Lava Causeway, The Molten Bridge, The Lyceum, The Imperial Seat |
| [Lower Blackrock Spire](zone-maps/d_lowerblackrock.jpg) | `lowerblackrock` | Lower Blackrock Spire | 55 | The Mountain Door | crypt | The Hordemar Gate, Tazz'Alor, Skitterweb Ledge, The Lower Stores, Butcher's Row, The Side Cell, Crystal Fang's Lair, War Master's Hall, Hearthsinger's Court, The Armory Way, The Lower Barracks, The Ogre Pens, Mother Smolderweb's Nest, Overlord's Seat, Urok's Doom, Halycon's Kennels, Quartermaster's Hold, Gizrul's Den |
| [Upper Blackrock Spire](zone-maps/d_upperblackrock.jpg) | `upperblackrock` | Upper Blackrock Spire | 57 | The Seal Door | crypt | The Hall of Binding, The Dragonspire Cells, General's Reach, Goraluk's Forge, Solakar's Watch, The Blackrock Stadium, Rend's Balcony, The East Walk, The Beast's Lair, The Furnace, The Hall of Blackhand, The Spire Stair, Drakkisath's Hall, Emberseer's Altar, The Rookery |
| [Dire Maul East](zone-maps/d_diremauleast.jpg) | `diremauleast` | Dire Maul East | 55 | The Broken Commons | forest | The Warpwood Quarter, Pusillin's Run, The Overgrown Court, Alzzin's Glade, Hydrospawn's Hall, Lethtendris's Web, The Conservatory, The Side Garden |
| [Dire Maul West](zone-maps/d_diremaulwest.jpg) | `diremaulwest` | Dire Maul West | 57 | The Capital Gardens | moonwood | The Hall of Whispers, Tendris's Bough, The North Gallery, The Court of the Highborne, The Athenaeum of Eldre'Thalas, The Prison of Immol'thor, The Northern Pylon, The South Pylon, The Northwest Pylon, The Western Pylon |
| [Dire Maul North](zone-maps/d_diremaulnorth.jpg) | `diremaulnorth` | Dire Maul North | 57 | The Gordunni Steps | hinterlands | The Gordok Commons, Stomper Kreeg's Rest, Guard Mol'dar's Post, The Halls of Gordok, The Sealed Archive, The Hounds' Stair, Captain Kromcrush's Hall, King Gordok's Seat |
| [Scholomance](zone-maps/d_scholomance.jpg) | `crypt` | Scholomance | 58 | Caer Darrow | crypt | The Reliquary, The Entry Hall, The Chamber of Summoning, The Dragon Pens, Rattlegore's Hall, The Viewing Room, Ras's Chapel, The Hall of Secrets, The Hatchery, The Coven, The Laboratory, Gandling's Study, The Shadow Vault, The Hall of the Damned, The Great Ossuary, The Upper Study |
| [Stratholme Main Gate](zone-maps/d_stratholmeliving.jpg) | `stratholmeliving` | Stratholme: Living Side | 58 | The King's Gate | plague | King's Square, Market Row, Festival Lane, The Burnt Street, Crusaders' Square, The Scarlet Bastion Gate, The Hall of Lights, The Hall of the High Command, The Crimson Throne Way, Balnazzar's Chamber, The Elders' Square Gate |
| [Stratholme Service Entrance](zone-maps/d_stratholmedead.jpg) | `stratholmedead` | Stratholme: Undead Side | 58 | The Service Gate | haunted | Elders' Square, The Gauntlet, Baroness Anastari's Ziggurat, Nerub'enkan's Ziggurat, Slaughter Row, The Ruined Lane, Maleki's Ziggurat, The Slaughter Gate, Slaughter Square, Rivendare's Hall |

### Outland's dungeons

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Hellfire Ramparts](zone-maps/d_ramparts.jpg) | `ramparts` | Hellfire Ramparts | 60 | Rampart Breach | peaks | The Rampart Yard, The Broken Gallery, The West Parapet, The Spiral Tower, The Beastmaster's Yard, The Hound Runs, The Warhound Pens, Omor's Platform, The Herald's Perch |
| [The Blood Furnace](zone-maps/d_bloodfurnace.jpg) | `bloodfurnace` | The Blood Furnace | 60 | Furnace Gate | peaks | The Furnace Foot, The Long Stair, The Stairhead, The Guard Post, The Maker's Cells, The Bent Passage, The Prison Block, Broggok's Pit, The Spillway, The Summoning Step, The Legion Gate, Keli'dan's Ring |
| [The Shattered Halls](zone-maps/d_shatteredhalls.jpg) | `shatteredhalls` | The Shattered Halls | 60 | Shattered Gate | peaks | Halls of the Fathers, The Third Niche, The Second Niche, The First Niche, The Acolytes' Hall, Throne of the Damned, The Sewers, The Scouts' Room, Gauntlet of Flames, Porung's Post, The Sparring Hall, The North Pit, The South Pit, The Hound Walk, The Warbringer's Ring, The Warchief's Walk, Hall of the Blades |
| [The Slave Pens](zone-maps/d_slavepens.jpg) | `slavepens` | The Slave Pens | 60 | Coilfang Mouth | swamp | The Dripping Way, Bogstrok Shallows, The First Pens, The Overseers' Turn, The Crystal Cave, The Mud Flats, The Slave Pool, The Waste Pens, The Slavehandlers' Post, Mennu's Pump, The Pumping Bridge, The Lower Works, Rokmar's Cleft, The Far Pens, The Glowing Pool, Skar'this's Watch, The Last Pens, Quagmirran's Pool |
| [The Underbog](zone-maps/d_underbog.jpg) | `underbog` | The Underbog | 60 | Fungal Hollow | swamp | The Bat Roost, The Lurking Ground, The Hanging Gardens, The Shaded Dell, The South Grotto, Hungarfen's Glade, The Island, The Raised Bank, The Wrathfin Gate, The Curving Stair, Ghaz'an's Cistern, The Ray Pools, The Lykul Nests, Musel'ek's Rest, The Bog Lord's Crossing, The Stalker's Brood, The Stalker's Pool |
| [The Steamvault](zone-maps/d_steamvault.jpg) | `steamvault` | The Steamvault | 60 | Vault Gate | swamp | The Condenser Hall, The North Works, The Steam Pits, The Main Reservoir, Thespia's Font, The East Gantry, The Dreghood Quarter, The Leper Workshop, Steamrigger's Shop, The Outflow, The Distillery, Kalithresh's Hall |
| [Mana-Tombs](zone-maps/d_manatombs.jpg) | `manatombs` | Mana-Tombs | 60 | Ravaged Entry | haunted | The Crescent Hall, The Smugglers' Crypt, The Leeches' Alcove, The Ravaged Crypts, The Drained Bier, Tavarok's Vault, The Stalkers' Rotunda, The Binders' Rotunda, The Lower Twilight, Hall of Twilight |
| [Auchenai Crypts](zone-maps/d_auchenai.jpg) | `auchenai` | Auchenai Crypts | 60 | Crypt Stair | haunted | Halls of the Hereafter, The Upper Tombs, The Fallen Stair, The Phasing Hall, The Bridge Head, Bridge of Souls, Shirrak's Watch, Chamber of the Rested, Crypt of Remembrance, Maladaar's Rest |
| [Sethekk Halls](zone-maps/d_sethekk.jpg) | `sethekk` | Sethekk Halls | 60 | Veil Steps | haunted | Veil Sethekk, The Broken Rotunda, Syth's Circle, The Serpent Stair, Halls of Silence, The Raven's Roost, Halls of Mourning |
| [Shadow Labyrinth](zone-maps/d_shadowlab.jpg) | `shadowlab` | Shadow Labyrinth | 60 | Cabal Gate | haunted | The Acolytes' Vault, The Arcanum, The Refectory, Blackheart's Stage, The Rubble Hall, Sanctum of Shadows, Vorpil's Dais, The Screaming Hall, Murmur's Prison |
| [Old Hillsbrad Foothills](zone-maps/d_oldhillsbrad.jpg) | `oldhillsbrad` | Old Hillsbrad Foothills | 60 | Keeper's Cave | plains | The Hillside, Azurelode Mine, Hillsbrad Fields, The Moss Hollow, Southshore, Tarren Mill, The Mill Field, The Mill Wood, The Mill Pond, Nethander Stead, The Lower River, The River Road, Durnholde Keep, The Prisoners' Yard, The Armory Court |
| [The Black Morass](zone-maps/d_blackmorass.jpg) | `blackmorass` | The Black Morass | 60 | Keeper's Steps | swamp | The North Isles, The Sunken Loop, The Fallen Rock, The First Rift, The Reed Isle, The Eastern Isle, The Second Rift, The Third Rift, The Far Banks, The Lily Water, The Dark Portal |
| [The Mechanar](zone-maps/d_mechanar.jpg) | `mechanar` | The Mechanar | 60 | Gate of Gears | canyons | The West Forge, The East Forge, The Gear Works, The Loading Floor, The Assembly Pits, Sepethrea's Study, The Long Gantry, The Calculator's Bridge |
| [The Botanica](zone-maps/d_botanica.jpg) | `botanica` | The Botanica | 60 | Glasshouse Door | canyons | The Glass Porch, The Potting Walk, The Peacekeepers' Court, The Falconry, Sarannis's Post, The Seed Hall, The Nursery Stair, The Nethervine Bower, Thorngrin's Bed, The Splicing Room, Laj's Basin, The Arboretum |
| [The Arcatraz](zone-maps/d_arcatraz.jpg) | `arcatraz` | The Arcatraz | 60 | Prison Lock | canyons | The Butcher's Block, The Warders' Turn, Stasis Block: Trion, The Watchers' Curl, The Containment Hall, The Soul-Eaters' Turn, The Sentinels' Lock, The Devastators' Post, Stasis Block: Maximus, The Scryer's Cell, The Doomsayer's Cell, The Empty Cells, The Third Turn, The Lock Chamber, Containment Core |
| [Magisters' Terrace](zone-maps/d_magisters.jpg) | `magisters` | Magisters' Terrace | 60 | Terrace Gate | plains | The Terrace Door, The Observing Balcony, The Upper Walk, The Assembly Chambers, Selin's Font, Halls of Theory, The Vault, The Solar Vigils, The Lower Library, The Sunblade Court, Observation Grounds, The Tormentors' Lawn, Delrissa's Garden, Grand Magister's Asylum |

### Northrend's dungeons

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Utgarde Keep](zone-maps/d_utgardekeep.jpg) | `utgardekeep` | Utgarde Keep | 60 | Utgarde Portcullis | snow | The Keep Crossing, The Furnace of Hate, Dragonflayer Pens, The Reavers' Hall, The Frozen Tunnel, The Broken Tunnel, The Njorn Stair, The Upper Stair, The Fallen Gallery, Skarvald's Hall, The Worg Post, The Nidvar Stair, The Drake Walk, Tyr's Terrace, Ingvar's Rest |
| [Utgarde Pinnacle](zone-maps/d_utgardepinnacle.jpg) | `utgardepinnacle` | Utgarde Pinnacle | 60 | Pinnacle Door | snow | The Upper Landing, The Ruined Court, The Observance Hall, The Lower Landing, The Hunters' Stair, The Trophy Hall, The Eagle's Eye, The Necromancers' Turn, The Grey Stair, The King's Hoard, The Raven's Watch, The Fanatics' Hall, Ymiron's Seat |
| [The Nexus](zone-maps/d_nexus.jpg) | `nexus` | The Nexus | 60 | Coldarra Tunnel | snow | The Lower Lens, The West Lens, The Hall of Stasis, Telestra's Circle, The Librarium, The Magus Ring, The Broken Ring, The Rift, The Anomaly's Nest, The Wyrmling Shelf, The Singing Path, The Singing Grove, The Keepers' Stand, The Tenders' Dell, Ormorok's Hollow, The Axis of Alignment |
| [The Oculus](zone-maps/d_oculus.jpg) | `oculus` | The Oculus | 60 | Ring of Variance | canyons | The Whelps' Walk, The Ring of Variance, The Inquisitors' Walk, The Broken End, The Interrogator's Floor, The West Ring, The Conjurers' Arc, The Ring of Acceleration, The Construct Arc, The Cloudstrider's Ring, The East Ring, The Ring of Alignment |
| [Azjol-Nerub](zone-maps/d_azjolnerub.jpg) | `azjolnerub` | Azjol-Nerub | 60 | The Old Tunnel | crypt | The Web Door, The Gatewatcher's Bridge, The Shadow Steps, The Webspinners' Shelf, The Swarm Pools, The Brood Pit, The Swarmers' Stair, The Crushers' Landing, Hadronox's Lair, The Lower Web, The Buried Way, The Gilded Gate, The Crypt Lord's Hall, The Brood Keepers' Bend |
| [Ahn'kahet](zone-maps/d_ahnkahet.jpg) | `ahnkahet` | Ahn'kahet: The Old Kingdom | 60 | The Old Kingdom Gate | crypt | The Crawlers' Stair, The Hall of the Conquered Kings, The Swarm Hall, The Watch Niche, Nadox's Nursery, The Spinners' Turn, The Plundered Yard, The West Niche, The Befouled Terrace, The Twilight Landing, The Bound Way, The Desecrated Altar, Amanitar's Hollow, The Whispering Door, The Herald's Hall |
| [Drak'Tharon Keep](zone-maps/d_draktharon.jpg) | `draktharon` | Drak'Tharon Keep | 60 | The Keep Steps | jungle | The Hall of Departure, The Fallen Hall, The Hall of Return, The Warlord's Steps, The Warlord's Terrace, The Recluse Nest, The Temple of the Forgotten, The Aviary, The Raptor Pens, The Riders' Balcony, The Overlook, The Dead Guard, The Prophet's Dais |
| [The Violet Hold](zone-maps/d_violethold.jpg) | `violethold` | The Violet Hold | 60 | The Violet Door | crypt | The Guards' Post, The Prison Floor, The West Tiers, The Arakkoa Cell, The Void Cell, The Fallen Arch, The Water Cell, The Watcher's Cell, The Hound Cell |
| [Gundrak](zone-maps/d_gundrak.jpg) | `gundrak` | Gundrak | 60 | The Gundrak Gate | jungle | The East Post, The Den of Sseratus, The Viper Banks, The Tomb of the Ancients, The South Landing, The West Bank, Eck's Pool, The Ruined Hall, The Cave of Mam'toth, The West Post, The West Channel, The East Channel, The Rhino Steps, The Ritual Chamber of Akali |
| [Halls of Stone](zone-maps/d_hallsofstone.jpg) | `hallsofstone` | Halls of Stone | 60 | The Stone Gate | cave | The Outer Post, The Round Hall, The Hall of the High Father, The Crystalline Quarry, The Shardling Pit, Krystallus's Hollow, The Quiet Stair, The Hall of Repose, The Construct Way, The Fork, The Broken Way, The Tribunal of Ages, The Giants' Stair, The Forge of Wills |
| [Halls of Lightning](zone-maps/d_hallsoflightning.jpg) | `hallsoflightning` | Halls of Lightning | 60 | The Storm Gate | cave | The Entry Hall, The West Dial, The Unyielding Garrison, The Tacticians' Post, The South-West Dial, The South-East Dial, The East Dial, The Slag Pit, The Iron Crucible, Volkhan's Forge, The Steam Works, The Hall of the Watchers, The Vanguard Hall, The Thundering Overlook, The Rune Hall, The Terrestrial Watchtower, Loken's Stair |
| [The Culling of Stratholme](zone-maps/d_culling.jpg) | `culling` | The Culling of Stratholme | 60 | King's Square Gate | plains | King's Square, The Grain Yard, Crusaders' Square, Market Row, Festival Lane, Elders' Square, The Town Hall Steps, The Burning Gate, The Gauntlet, The Slaughtered Square, The Scourge Gate |
| [Trial of the Champion](zone-maps/d_trialchampion.jpg) | `trialchampion` | Trial of the Champion | 60 | The Tourney Gate | snow | The Champions' Gate, The Coliseum Floor, The North-West Lists, The South-West Lists, The Confessors' Ring, The South-East Lists, The Highlord's Stand, The Monks' Hall, The Squires' Hall |
| [The Forge of Souls](zone-maps/d_forgeofsouls.jpg) | `forgeofsouls` | The Forge of Souls | 60 | The Frozen Halls | crypt | The Watchmen's Bend, The Reapers' Walk, The Animators' Rise, The Sundered Bridge, The Soul Grinder, The Bonecasters' Isle, The Hanging Isle, Bronjahm's Isle, The Wardens' Walk, The Lost Ledge, The Devourer's Door |
| [Pit of Saron](zone-maps/d_pitofsaron.jpg) | `pitofsaron` | Pit of Saron | 60 | The Pit Mouth | snow | The Slavers' Gate, The Slave Diggings, The Labourers' Cut, The Ore Heaps, The Crystal Rise, Garfrost's Forge, The Ambush Ledge, Krick's Hollow, The Iceborn Shelf, The Dead Column, The Icicle Tunnel, The Scourgelord's Ledge |
| [Halls of Reflection](zone-maps/d_hallsofreflection.jpg) | `hallsofreflection` | Halls of Reflection | 60 | Frostmourne's Door | crypt | Frostmourne's Hall, The South Niche, The North Niche, The Frostsworn Hall, The Hall of Portraits, The Frosted Gate, The First Ice Wall, The Second Ice Wall, The Third Ice Wall, The Narrow Way, The Last Climb, The Broken Ledge |

### The old world's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [Molten Core](zone-maps/d_moltencore.jpg) | `moltencore` | Molten Core | 60 | Lothos' Rift | The Giants' Cavern, The Annihilators' Slope, Gehennas's Post, The West Shelf, Garr's Hollow, Geddon's Flats, Shazzrah's Point, The Imps' Bridge, Lucifron's Pass, Magmadar's Cavern, Golemagg's Hall, The High Road, Sulfuron's Post, Executus's Chamber, Ragnaros's Lair |
| [Blackwing Lair](zone-maps/d_blackwinglair.jpg) | `blackwinglair` | Blackwing Lair | 60 | The Orb of Command | The Hatching Hall, Vaelastrasz's Chamber, Halls of Strife, The Whelps' Hall, Lashlayer's Landing, The Broken Garrison, The Technicians' Hall, Crimson Laboratories, The Wyrmguards' Hall, Chromaggus's Pen, The Last Stair, Nefarian's Terrace |
| [Onyxia's Lair](zone-maps/d_onyxiaslair.jpg) | `onyxiaslair` | Onyxia's Lair | 60 | Wyrmbog | The Entrance Cave, The Upper Den, The Bend, The Warders' Tunnel, The Long Fall, The Bone Hollow, The Broodmother's Nest, The West Hatchery, The East Hatchery |
| [Zul'Gurub](zone-maps/d_zulgurub.jpg) | `zulgurub` | Zul'Gurub | 60 | Zandalari Landing | The Gurubashi Gate, The Coil, Jeklik's Roost, Pagle's Pointe, The Blood Stair, Altar of the Blood God, The Devils' Terrace, Temple of Bethekk, The Drummers' Rise, The Tiger's Den, The Edge of Madness, The Broken Causeway, Mar'li's Web, Mandokir's Domain, The Raptor Run |
| [Ruins of Ahn'Qiraj](zone-maps/d_ahnruins.jpg) | `ahnruins` | Ruins of Ahn'Qiraj | 60 | Scarab Gate | Scarab Terrace, The Sand Trap, General's Terrace, The Canal Bank, The Reservoir, The Comb, Watchers' Terrace, The Hatchery, The Comb, The Swarm Steps, The Flesh Nest |
| [Temple of Ahn'Qiraj](zone-maps/d_ahntemple.jpg) | `ahntemple` | Temple of Ahn'Qiraj | 60 | The Scarab Door | The West Colonnade, Skeram's Temple, The East Court, The First Burrow, The Royal Cell, Sartura's Hall, The Drone Tunnel, Fankriss's Nest, The Slime Vat, The Crawlers' Bend, The Green Pool, Huhuran's Hive, The Mindslayers' Cross, The Worm's Pit, The Long Ascent, The Emperors' Hall, The Whispering Cave, The Chamber of the Eye |
| [Naxxramas](zone-maps/d_naxxramas.jpg) | `naxxramas` | Naxxramas | 60 | The Lower Necropolis | The Arachnid Quarter, Anub'Rekhan's Vault, The Worshippers' Chapel, The Webbed Gallery, The Arachnid Ring, Maexxna's Nest, The Construct Quarter, Patchwerk's Hall, The Operating Floor, Grobbulus's Vat, Gluth's Grate, The Construct Ring, Halls of Reanimation, The Military Quarter, The Training Yard, Razuvious's Post, The Hall of Axes, Gothik's Gate, The Military Ring, The Horsemen's Chapel, The Plague Quarter, Noth's Balcony, The Rotting Garden, Heigan's Dance Floor, The Maggots' Tunnel, The Plague Ring, Loatheb's Chamber, The Upper Necropolis, Sapphiron's Lair, Kel'Thuzad's Chamber |

### Outland's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [Karazhan](zone-maps/d_karazhan.jpg) | `karazhan` | Karazhan | 60 | The Tower's Gate | The Scullery, The Guardhouse, The Livery Stables, The Grand Ballroom, The Banquet Hall, The Maiden's Rest, Servants' Quarters, The Guest Chambers, The Far Chamber, The Opera Hall, Behind the Curtain, The Broken Stair Balcony, The Broken Stairs, The Master's Terrace, The Menagerie, Guardian's Library, The Study of Aran, The Repository, The Celestial Watch, Medivh's Chambers, Netherspace, Gamesman's Hall |
| [Gruul's Lair](zone-maps/d_gruulslair.jpg) | `gruulslair` | Gruul's Lair | 60 | The Lair's Mouth | The Doormen's Camp, High King's Court, The Dragon's Spire, The Long Climb, The Priests' Hearth, The Boulder Walk, The Lower Climb, The Dragonkiller's Den |
| [Magtheridon's Lair](zone-maps/d_magtheridonslair.jpg) | `magtheridonslair` | Magtheridon's Lair | 60 | The Lair Gate | The Upper Gate, The Long Stair, The Lower Landing, The West Walk, The East Walk, The Blood Press, The Warding Cubes, The Pit Lord's Cell |
| [Serpentshrine Cavern](zone-maps/d_serpentshrine.jpg) | `serpentshrine` | Serpentshrine Cavern | 60 | The Lower Lift | The Pumping Deck, The Purifying Pools, The South Platforms, The West Platform, The North Platforms, The Broken Bridge, The East Platform, The Drowned Rail, The Lurker's Pool, The Blind Man's Cell, The Tidelord's Hall, Tidewalker's Tunnels, The Broken Console, Coilfang Throne |
| [Tempest Keep](zone-maps/d_tempestkeep.jpg) | `tempestkeep` | Tempest Keep, the Eye | 60 | The Keep's Landing | The Eye, The Phoenix Hall, The West Bridge, The East Bridge, The Crucible, The Solarium, The Mechanics' Bay, The Star Gallery, Tempest Bridge |
| [Hyjal Summit](zone-maps/d_hyjalsummit.jpg) | `hyjalsummit` | Hyjal Summit, the Battle for Mount Hyjal | 60 | The Keeper's Pass | Alliance Base, The Broken Wall, The Lower Pool, The Crossways, The Horde Gate, Horde Encampment, The Watchtowers, The Last Barricade, The Elves' Village, The Snowmelt, Nordrassil |
| [The Black Temple](zone-maps/d_blacktemple.jpg) | `blacktemple` | Black Temple | 60 | The Sewer Mouth | Karabor's Sewers, The Drowned Cistern, The Warlord's Pools, The Training Grounds, The Dragonmaw Pens, The Sanctuary of Shades, The Refectory, Gorefiend's Vigil, The Gore Guard, Halls of Anguish, Shrine of Lost Souls, Den of Mortal Delights, Grand Promenade, The Council's Hall, Chamber of Command, Temple Summit |
| [Zul'Aman](zone-maps/d_zulaman.jpg) | `zulaman` | Zul'Aman | 60 | Amani Pass | The Amani Gates, The Warlord's Yard, The Eagle's Stair, Akil'zon's Platform, Nalorakk's Temple, The Drowned Temple, The Lynx Runs, Halazzi's Hall, Jan'alai's Hatchery, The Hex Lord's Hall, The Round Bridge, Zul'jin's Court |
| [Sunwell Plateau](zone-maps/d_sunwell.jpg) | `sunwell` | Sunwell Plateau | 60 | Sun's Reach Harbor | Apex Point, The Spectral Realm, The Dawn Watch, Parhelion Plaza, The Protectors' Round, The Dusk Watch, The Broken Walk, The Den of Iniquity, The Dead Scar, The Eastern Round, Witch's Sanctum, Terrace of the Sun, The Hounds' Garden, Shrine of the Eclipse, Shadowsword Gallery, The Sanguine Chamber, The Last Door, The Sunwell |

### Northrend's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [The Obsidian Sanctum](zone-maps/d_obsidiansanctum.jpg) | `obsidiansanctum` | The Obsidian Sanctum | 60 | The Black Landing | The Black Landing, The Ember Shelf, Shadron's Aerie, The Hatching Shelf, Tenebron's Aerie, The Cinder Ledge, Vesperon's Aerie, The Smouldering Clutch, The Brimstone Walk, The Molten Isle |
| [The Eye of Eternity](zone-maps/d_eyeofeternity.jpg) | `eyeofeternity` | The Eye of Eternity | 60 | The Rune Platform | The Southern Spoke, The Rune Disc, The Sparkfall, The Western Spoke, The Leyline Arc, The Hollow Stars, The Northern Spoke, The Nexus Arc, The Star Drift, The Eastern Spoke, The Scions' Disc, The Riven Light, The Eye |
| [Vault of Archavon](zone-maps/d_archavon.jpg) | `archavon` | Vault of Archavon | 60 | The Wintergrasp Door | The Door Wardens, The Stone Gallery, The First Crossing, The Flame Gallery, Koralon's Furnace, The Storm Gallery, Emalon's Chamber, The Long Gallery, The Second Crossing, The Frost Gallery, Toravon's Chamber, The Last Gallery, Archavon's Hall |
| [The Ruby Sanctum](zone-maps/d_rubysanctum.jpg) | `rubysanctum` | The Ruby Sanctum | 60 | The Vale's Gate | The Vale's Gate, The Northern Meadow, The Red Thicket, Saviana's Pool, The Great Tree, The Charscale Camp, The Burnt Grove, Zarithrian's Ridge, The Scorched Ring |
| [Ulduar](zone-maps/d_ulduar.jpg) | `ulduar` | Ulduar | 60 | The Expedition's Base Camp | The Iron Concourse, The Broken Towers, The Formation Ground, The Colossal Forge, Razorscale's Aerie, The Scrapyard, The Antechamber, The Titans' Stair, The Observation Rings, The Iron Gallery, The Assembly of Iron, The Archivum, The Planetarium Walk, The Celestial Planetarium, The Shattered Walk, The Keepers' Hall, Auriaya's Walk, The Conservatory of Life, The Clash of Thunder, The Halls of Winter, The Hall of Memory, The Corridors of Ingenuity, The Spark of Imagination, The Descent into Madness, The Twilit Stair, The Saronite Cavern, The Prison of Yogg-Saron |
| [Trial of the Crusader](zone-maps/d_trialcrusader.jpg) | `trialcrusader` | Trial of the Crusader | 60 | The Champions' Tents | The Crusaders' Gate, Crusaders' Coliseum, The Beasts' Gate, The Worms' Gate, The Summoning Circle, The Horde's Stand, The Alliance's Stand, The Argent Stand, The Gates of Light and Dark, The Icy Depths, The Frozen Ziggurat, The Traitor King's Lair |
| [Icecrown Citadel](zone-maps/d_icecrowncitadel.jpg) | `icecrowncitadel` | Icecrown Citadel | 60 | Light's Hammer | The Crusade's Foothold, Marrowgar's Spire, The Spire's Crossing, The Oratory of the Damned, The Rampart of Skulls, The Western Rampart, Deathbringer's Rise, The Upper Spire Hall, The Upper Spire, The Plagueworks, Rotface's Vats, Festergut's Vats, Putricide's Laboratory, The Crimson Hall, The Frostwing Halls, The Frost Queen's Lair, The Sanctuary of Dreams, The Blood-Queen's Sanctum, The Frozen Stair, The Frozen Throne, The Skybreaker, Orgrim's Hammer, The Lower Spire Hall |
