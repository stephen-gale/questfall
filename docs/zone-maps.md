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
| [Ragefire Chasm](zone-maps/d_ragefire.jpg) | `ragefire` | Ragefire Chasm | 13 | Orgrimmar | peaks | The Cavern Mouth, Trogg Warrens, Ember Nook, Oggleflint's Rest, Searing Blade Hold, Jergosh's Circle |
| [Wailing Caverns](zone-maps/d_wailingcaverns.jpg) | `wailingcaverns` | Wailing Caverns | 17 | Disciples' Rest | swamp | Fang Pool, Kresh's Water, Screaming Gully, Lord Pythas's Den, Dreamer's Rock, Skum's Wallow |
| [The Deadmines](zone-maps/d_deadmines.jpg) | `cave` | The Deadmines | 17 | Moonbrook | cave | The Defias Hideout, Miners' Rest, Rhahk'Zor's Chamber, The Lumber Hall, The Goblin Foundry, Ironclad Cove, The Iron Deck, The Smuggler's Beach |
| [Shadowfang Keep](zone-maps/d_shadowfang.jpg) | `shadowfang` | Shadowfang Keep | 22 | Pyrewood Village | crypt | The Kennels, The Courtyard, The Stables, The Kitchens, The Banquet Hall, Baron Silverlaine's Chapel, Fenrus's Lair, The Laboratory, Arugal's Chamber |
| [Blackfathom Deeps](zone-maps/d_blackfathom.jpg) | `blackfathom` | Blackfathom Deeps | 24 | The Zoram Strand | cove | The Drowned Stair, The Pool of Ask'ar, Ghamoo-ra's Bank, Lady Sarevess's Rest, Gelihast's Shrine, Moonshrine Ruins, The Moonshrine Sanctum, Aku'mai's Pool |
| [The Stockade](zone-maps/d_stockade.jpg) | `stockade` | The Stockade | 24 | The Mage Ward | crypt | The Guard Hall, The Riot Cells, The Warden's Row, The Hanging Cells, Bazil Thredd's Ring, Kam Deepfury's Ring |
| [Gnomeregan](zone-maps/d_gnomeregan.jpg) | `gnomeregan` | Gnomeregan | 29 | The Lift Hall | crypt | The Hall of Gears, The Clean Zone, The Dormitory, Grubbis's Tunnel, The Tinkers' Court, The Engineering Labs, The Launch Bay, Crowd Pummeller's Way, Thermaplugg's Platform |
| [Razorfen Kraul](zone-maps/d_razorfenkraul.jpg) | `razorfenkraul` | Razorfen Kraul | 29 | Thornside Camp | barrens | The Bramble Gate, The Hog Pens, Aggem's Ring, Death Speaker's Hollow, Kraul Roost, Overlord Ramtusk's Ground, The Spirit Thorns, Agathelos's Wallow, Willix's Shaft |
| [Scarlet Monastery Graveyard](zone-maps/d_scarletgraveyard.jpg) | `scarletgraveyard` | Scarlet Monastery: Graveyard | 28 | The Whispering Gate | haunted | The Chamber of Atonement, The Cloister, The Forlorn Graveyard, The Fallen Champion's Rest, The Honor's Tomb |
| [Scarlet Monastery Library](zone-maps/d_scarletlibrary.jpg) | `scarletlibrary` | Scarlet Monastery: Library | 33 | The Huntsman's Door | crypt | The Kennel Yard, Houndmaster's Rest, The Reading Cloister, The Gallery of Treasures, The Athenaeum, Doan's Study |
| [Scarlet Monastery Armory](zone-maps/d_scarletarmoury.jpg) | `scarletarmoury` | Scarlet Monastery: Armory | 35 | The Drill Door | crypt | The Training Ground, The Footman's Hall, The Barracks, The Hall of Champions, Herod's Ring |
| [Scarlet Monastery Cathedral](zone-maps/d_scarletcathedral.jpg) | `scarletcathedral` | Scarlet Monastery: Cathedral | 36 | The Pilgrims' Door | crypt | The Chapel Gardens, The West Barracks, The East Barracks, The Fountain Court, The Crimson Cathedral, Fairbanks's Chamber, The Vestry, The High Altar |
| [Razorfen Downs](zone-maps/d_razorfendowns.jpg) | `razorfendowns` | Razorfen Downs | 37 | The Barrow Gate | plague | The Caller's Chamber, Mordresh's Pit, Tuten'kash's Gong, Plaguemaw's Hall, The Boneyard, The Spiral of Thorns, The Webbed Barrow, Amnennar's Approach |
| [Uldaman](zone-maps/d_uldaman.jpg) | `uldaman` | Uldaman | 41 | The Dig Site | cave | The Hall of the Keepers, Baelog's Camp, The Map Room, The Echomok Cavern, Ironaya's Chamber, Stonevault Warrens, The Scorpid Run, Annora's Room, Shadowforge City Gate, Galgann's Hearth, The Chamber of Khaz'mul, The Discs' Vault |
| [Zul'Farrak](zone-maps/d_zulfarak.jpg) | `zulfarak` | Zul'Farrak | 44 | Sandsorrow Watch | desert | The Sand Gate, The Scarab Ground, Theka's Court, The Pool of Zum'rah, Zum'rah's Graves, Antu'sul's Den, Gahz'rilla's Pool, The Sacred Rise, The Prisoners' Stair, The Chief's Ground, Ukorz's Court |
| [Maraudon](zone-maps/d_maraudon.jpg) | `maraudon` | Maraudon | 46 | The Purple Crystal | crater | The Orange Crystal Way, Khan Kolk's Rest, Noxxion's Hollow, The Purple Way, Vyletongue's Seat, Earthsong Falls, The Thorn Garden, Landslide's Shelf, Celebras's Grove, Zaetar's Grave |
| [The Temple of Atal'Hakkar](zone-maps/d_sunkentemple.jpg) | `sunkentemple` | The Temple of Atal'Hakkar | 50 | The Broken Stair | crypt | The Hall of Masks, The Hall of Serpents, The Butchery of Atal, The Chamber of the Dreamers, Zolo's Corner, Jammal'an's Door, The Shade's Chamber, The Pit of Refuse, The Sludge Well |
| [Blackrock Depths](zone-maps/d_blackrockdepths.jpg) | `blackrockdepths` | Blackrock Depths | 52 | The Molten Span | crypt | The Detention Block, The Ring of Law, The Shrine of Thaurissan, The Black Anvil, The Vault, Fineous's Works, The Grim Guzzler, The Summoners' Tomb, The Mold Foundry, The Lava Causeway, The Lyceum, The Imperial Seat |
| [Lower Blackrock Spire](zone-maps/d_lowerblackrock.jpg) | `lowerblackrock` | Lower Blackrock Spire | 55 | The Mountain Door | crypt | The Hordemar Gate, Skitterweb Ledge, Butcher's Row, Hearthsinger's Court, War Master's Hall, Mother Smolderweb's Nest, The Side Cell, Halycon's Kennels, Gizrul's Den, Overlord's Seat, Crystal Fang's Lair, Quartermaster's Hold, Urok's Doom |
| [Upper Blackrock Spire](zone-maps/d_upperblackrock.jpg) | `upperblackrock` | Upper Blackrock Spire | 57 | The Seal Door | crypt | The Hall of Binding, Emberseer's Altar, The Rookery, Goraluk's Forge, The Blackrock Stadium, The Furnace, The Beast's Lair, The Hall of Blackhand, Drakkisath's Hall, The Dragonspire Cells, General's Reach |
| [Dire Maul East](zone-maps/d_diremauleast.jpg) | `diremauleast` | Dire Maul East | 55 | The Broken Commons | forest | The Warpwood Quarter, Pusillin's Run, The Overgrown Court, The Maul, Hydrospawn's Hall, Lethtendris's Web, The Conservatory, The Side Garden, Alzzin's Glade |
| [Dire Maul West](zone-maps/d_diremaulwest.jpg) | `diremaulwest` | Dire Maul West | 57 | The Capital Gardens | moonwood | The Court of the Highborne, The Hall of Whispers, The North Gallery, The Athenaeum of Eldre'Thalas, The Prison of Immol'thor, The Northern Pylon, The South Pylon, Tendris's Bough, The Western Pylon |
| [Dire Maul North](zone-maps/d_diremaulnorth.jpg) | `diremaulnorth` | Dire Maul North | 57 | The Gordunni Steps | hinterlands | The Gordok Commons, Stomper Kreeg's Rest, The Halls of Gordok, The Sealed Archive, Captain Kromcrush's Hall, The Hounds' Stair, King Gordok's Seat |
| [Scholomance](zone-maps/d_scholomance.jpg) | `crypt` | Scholomance | 58 | Caer Darrow | crypt | The Reliquary, The Chamber of Summoning, The Great Ossuary, The Viewing Room, The Laboratory, Rattlegore's Hall, The Hall of the Damned, The Coven, Gandling's Study, Ras's Chapel, The Hatchery, The Shadow Vault |
| [Stratholme Main Gate](zone-maps/d_stratholmeliving.jpg) | `stratholmeliving` | Stratholme: Living Side | 58 | The King's Gate | plague | King's Square, Market Row, Festival Lane, The Burnt Street, Crusaders' Square, The Scarlet Bastion Gate, The Hall of Lights, The Hall of the High Command, Balnazzar's Chamber, The Elders' Square Gate |
| [Stratholme Service Entrance](zone-maps/d_stratholmedead.jpg) | `stratholmedead` | Stratholme: Undead Side | 58 | The Service Gate | haunted | Elders' Square, Nerub'enkan's Ziggurat, Baroness Anastari's Ziggurat, Slaughter Row, Maleki's Ziggurat, The Slaughter Gate, Slaughter Square, Rivendare's Hall |

### Outland's dungeons

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Hellfire Ramparts](zone-maps/d_ramparts.jpg) | `ramparts` | Hellfire Ramparts | 60 | Rampart Breach | peaks | The Rampart Yard, The Warhound Pens, The Beastmaster's Yard, Omor's Platform, The Herald's Perch |
| [The Blood Furnace](zone-maps/d_bloodfurnace.jpg) | `bloodfurnace` | The Blood Furnace | 60 | Furnace Gate | peaks | The Maker's Cells, The Prison Block, Broggok's Pit, Keli'dan's Ring |
| [The Shattered Halls](zone-maps/d_shatteredhalls.jpg) | `shatteredhalls` | The Shattered Halls | 60 | Shattered Gate | peaks | Halls of the Fathers, Throne of the Damned, The Sewers, The Sparring Hall, The Warbringer's Ring, Hall of the Blades |
| [The Slave Pens](zone-maps/d_slavepens.jpg) | `slavepens` | The Slave Pens | 60 | Coilfang Mouth | swamp | The First Pens, The Crystal Cave, The Waste Pens, Mennu's Pump, The Lower Works, Rokmar's Cleft, Quagmirran's Pool |
| [The Underbog](zone-maps/d_underbog.jpg) | `underbog` | The Underbog | 60 | Fungal Hollow | swamp | The Lurking Ground, Hungarfen's Glade, The Raised Bank, The Curving Stair, The Lykul Nests, The Stalker's Pool |
| [The Steamvault](zone-maps/d_steamvault.jpg) | `steamvault` | The Steamvault | 60 | Vault Gate | swamp | The Condenser Hall, Thespia's Font, The Dreghood Quarter, Steamrigger's Shop, The Distillery |
| [Mana-Tombs](zone-maps/d_manatombs.jpg) | `manatombs` | Mana-Tombs | 60 | Ravaged Entry | haunted | The Ravaged Crypts, The Smugglers' Crypt, Tavarok's Vault, The Stalkers' Rotunda, Hall of Twilight |
| [Auchenai Crypts](zone-maps/d_auchenai.jpg) | `auchenai` | Auchenai Crypts | 60 | Crypt Stair | haunted | Halls of the Hereafter, The Phasing Hall, Shirrak's Watch, Chamber of the Rested, Crypt of Remembrance |
| [Sethekk Halls](zone-maps/d_sethekk.jpg) | `sethekk` | Sethekk Halls | 60 | Veil Steps | haunted | Veil Sethekk, The Broken Rotunda, Syth's Circle, The Serpent Stair, Halls of Silence, The Raven's Roost, Halls of Mourning |
| [Shadow Labyrinth](zone-maps/d_shadowlab.jpg) | `shadowlab` | Shadow Labyrinth | 60 | Cabal Gate | haunted | The Arcanum, The Refectory, Blackheart's Stage, The Rubble Hall, Sanctum of Shadows, The Screaming Hall, Murmur's Prison |
| [Old Hillsbrad Foothills](zone-maps/d_oldhillsbrad.jpg) | `oldhillsbrad` | Old Hillsbrad Foothills | 60 | Keeper's Cave | plains | Azurelode Mine, Southshore, Durnholde Keep, The Prisoners' Yard, The Armory Court, Tarren Mill, The Mill Field |
| [The Black Morass](zone-maps/d_blackmorass.jpg) | `blackmorass` | The Black Morass | 60 | Keeper's Steps | swamp | The North Isles, The First Rift, The Eastern Isle, The Dark Portal |
| [The Mechanar](zone-maps/d_mechanar.jpg) | `mechanar` | The Mechanar | 60 | Gate of Gears | canyons | The West Forge, The East Forge, The Gear Works, The Loading Floor, The Assembly Pits, Sepethrea's Study, The Calculator's Bridge |
| [The Botanica](zone-maps/d_botanica.jpg) | `botanica` | The Botanica | 60 | Glasshouse Door | canyons | The Peacekeepers' Court, The Falconry, The Seed Hall, The Nethervine Bower, Thorngrin's Bed, The Splicing Room, Laj's Basin, The Arboretum |
| [The Arcatraz](zone-maps/d_arcatraz.jpg) | `arcatraz` | The Arcatraz | 60 | Prison Lock | canyons | The Butcher's Block, Stasis Block: Trion, The Containment Hall, Stasis Block: Maximus, The Empty Cells, Containment Core |
| [Magisters' Terrace](zone-maps/d_magisters.jpg) | `magisters` | Magisters' Terrace | 60 | Terrace Gate | plains | The Observing Balcony, The Assembly Chambers, Halls of Theory, The Vault, The Sunblade Court, Observation Grounds, Grand Magister's Asylum |

### Northrend's dungeons

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Utgarde Keep](zone-maps/d_utgardekeep.jpg) | `utgardekeep` | Utgarde Keep | 60 | Utgarde Portcullis | snow | The Keep Crossing, The Furnace of Hate, Dragonflayer Pens, The Reavers' Hall, The Njorn Stair, Skarvald's Hall, Ingvar's Rest |
| [Utgarde Pinnacle](zone-maps/d_utgardepinnacle.jpg) | `utgardepinnacle` | Utgarde Pinnacle | 60 | Pinnacle Door | snow | The Ruined Court, The Observance Hall, The Trophy Hall, The Eagle's Eye, The King's Hoard, The Raven's Watch, Ymiron's Seat |
| [The Nexus](zone-maps/d_nexus.jpg) | `nexus` | The Nexus | 60 | Coldarra Tunnel | snow | The Hall of Stasis, Telestra's Circle, The Librarium, The Rift, The Singing Grove, Ormorok's Hollow, The Axis of Alignment |
| [The Oculus](zone-maps/d_oculus.jpg) | `oculus` | The Oculus | 60 | Ring of Variance | canyons | The Ring of Variance, The Interrogator's Floor, The West Ring, The Ring of Acceleration, The Cloudstrider's Ring, The Ring of Alignment |
| [Azjol-Nerub](zone-maps/d_azjolnerub.jpg) | `azjolnerub` | Azjol-Nerub | 60 | The Old Tunnel | crypt | The Gatewatcher's Bridge, The Shadow Steps, The Webspinners' Shelf, The Brood Pit, Hadronox's Lair, The Gilded Gate, The Crypt Lord's Hall |
| [Ahn'kahet](zone-maps/d_ahnkahet.jpg) | `ahnkahet` | Ahn'kahet: The Old Kingdom | 60 | The Old Kingdom Gate | crypt | The Hall of the Conquered Kings, Nadox's Nursery, The Plundered Yard, The Befouled Terrace, The Desecrated Altar, Amanitar's Hollow, The Herald's Hall |
| [Drak'Tharon Keep](zone-maps/d_draktharon.jpg) | `draktharon` | Drak'Tharon Keep | 60 | The Keep Steps | jungle | The Hall of Departure, The Hall of Return, The Warlord's Steps, The Recluse Nest, The Temple of the Forgotten, The Aviary, The Raptor Pens, The Prophet's Dais |
| [The Violet Hold](zone-maps/d_violethold.jpg) | `violethold` | The Violet Hold | 60 | The Violet Door | crypt | The Guards' Post, The Prison Floor, The Void Cell, The Fallen Arch, The Water Cell, The Arakkoa Cell |
| [Gundrak](zone-maps/d_gundrak.jpg) | `gundrak` | Gundrak | 60 | The Gundrak Gate | jungle | The Den of Sseratus, The Tomb of the Ancients, Eck's Pool, The Cave of Mam'toth, The Ritual Chamber of Akali |
| [Halls of Stone](zone-maps/d_hallsofstone.jpg) | `hallsofstone` | Halls of Stone | 60 | The Stone Gate | cave | The Round Hall, The Hall of the High Father, The Crystalline Quarry, Krystallus's Hollow, The Hall of Repose, The Tribunal of Ages, The Forge of Wills |
| [Halls of Lightning](zone-maps/d_hallsoflightning.jpg) | `hallsoflightning` | Halls of Lightning | 60 | The Storm Gate | cave | The Entry Hall, The Unyielding Garrison, The Slag Pit, Volkhan's Forge, The Hall of the Watchers, The Thundering Overlook, The Rune Hall, The Terrestrial Watchtower, Loken's Stair |
| [The Culling of Stratholme](zone-maps/d_culling.jpg) | `culling` | The Culling of Stratholme | 60 | King's Square Gate | plains | King's Square, The Grain Yard, Crusaders' Square, Market Row, Festival Lane, Elders' Square, The Gauntlet, The Scourge Gate |
| [Trial of the Champion](zone-maps/d_trialchampion.jpg) | `trialchampion` | Trial of the Champion | 60 | The Tourney Gate | snow | The Champions' Gate, The Coliseum Floor, The North-West Lists, The South-West Lists, The Confessors' Ring, The Highlord's Stand |
| [The Forge of Souls](zone-maps/d_forgeofsouls.jpg) | `forgeofsouls` | The Forge of Souls | 60 | The Frozen Halls | crypt | The Watchmen's Bend, The Animators' Rise, The Soul Grinder, Bronjahm's Isle, The Lost Ledge, The Devourer's Door |
| [Pit of Saron](zone-maps/d_pitofsaron.jpg) | `pitofsaron` | Pit of Saron | 60 | The Pit Mouth | snow | The Slavers' Gate, The Slave Diggings, The Ore Heaps, The Crystal Rise, Garfrost's Forge, Krick's Hollow, The Icicle Tunnel, The Scourgelord's Ledge |
| [Halls of Reflection](zone-maps/d_hallsofreflection.jpg) | `hallsofreflection` | Halls of Reflection | 60 | Frostmourne's Door | crypt | Frostmourne's Hall, The Frostsworn Hall, The Hall of Portraits, The Frosted Gate, The First Ice Wall, The Broken Ledge |

### The old world's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [Molten Core](zone-maps/d_moltencore.jpg) | `moltencore` | Molten Core | 60 | Lothos' Rift | The Giants' Cavern, Gehennas's Post, Garr's Hollow, Shazzrah's Point, Magmadar's Cavern, Golemagg's Hall, Executus's Chamber, Ragnaros's Lair |
| [Blackwing Lair](zone-maps/d_blackwinglair.jpg) | `blackwinglair` | Blackwing Lair | 60 | The Orb of Command | The Hatching Hall, Vaelastrasz's Chamber, Halls of Strife, The Technicians' Hall, Crimson Laboratories, Chromaggus's Pen, Nefarian's Terrace |
| [Onyxia's Lair](zone-maps/d_onyxiaslair.jpg) | `onyxiaslair` | Onyxia's Lair | 60 | Wyrmbog | The Warders' Tunnel, The Bone Hollow, The Broodmother's Nest |
| [Zul'Gurub](zone-maps/d_zulgurub.jpg) | `zulgurub` | Zul'Gurub | 60 | Zandalari Landing | The Gurubashi Gate, The Coil, Jeklik's Roost, Pagle's Pointe, Altar of the Blood God, The Devils' Terrace, Temple of Bethekk, The Tiger's Den, The Edge of Madness, Mar'li's Web, Mandokir's Domain |
| [Ruins of Ahn'Qiraj](zone-maps/d_ahnruins.jpg) | `ahnruins` | Ruins of Ahn'Qiraj | 60 | Scarab Gate | Scarab Terrace, The Sand Trap, General's Terrace, The Reservoir, Watchers' Terrace, The Hatchery, The Flesh Nest |
| [Temple of Ahn'Qiraj](zone-maps/d_ahntemple.jpg) | `ahntemple` | Temple of Ahn'Qiraj | 60 | The Scarab Door | Skeram's Temple, The East Court, The Royal Cell, Sartura's Hall, Fankriss's Nest, The Slime Vat, Huhuran's Hive, The Worm's Pit, The Emperors' Hall, The Chamber of the Eye |
| [Naxxramas](zone-maps/d_naxxramas.jpg) | `naxxramas` | Naxxramas | 60 | The Lower Necropolis | The Arachnid Quarter, Anub'Rekhan's Vault, The Worshippers' Chapel, The Arachnid Ring, Maexxna's Nest, The Construct Quarter, Patchwerk's Hall, The Operating Floor, Grobbulus's Vat, Gluth's Grate, Halls of Reanimation, The Military Quarter, The Training Yard, The Hall of Axes, Gothik's Gate, The Military Ring, The Horsemen's Chapel, The Plague Quarter, Noth's Balcony, The Rotting Garden, Heigan's Dance Floor, Loatheb's Chamber, Sapphiron's Lair, Kel'Thuzad's Chamber |

### Outland's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [Karazhan](zone-maps/d_karazhan.jpg) | `karazhan` | Karazhan | 60 | The Tower's Gate | The Grand Ballroom, The Banquet Hall, Servants' Quarters, The Livery Stables, The Maiden's Rest, The Opera Hall, Behind the Curtain, The Master's Terrace, The Menagerie, Guardian's Library, The Study of Aran, The Celestial Watch, The Repository, Gamesman's Hall, Medivh's Chambers, Netherspace |
| [Gruul's Lair](zone-maps/d_gruulslair.jpg) | `gruulslair` | Gruul's Lair | 60 | The Lair's Mouth | The Doormen's Camp, High King's Court, The Dragon's Spire, The Dragonkiller's Den |
| [Magtheridon's Lair](zone-maps/d_magtheridonslair.jpg) | `magtheridonslair` | Magtheridon's Lair | 60 | The Lair Gate | The Upper Gate, The Blood Press, The Warding Cubes, The Pit Lord's Cell |
| [Serpentshrine Cavern](zone-maps/d_serpentshrine.jpg) | `serpentshrine` | Serpentshrine Cavern | 60 | The Lower Lift | The Pumping Deck, The Purifying Pools, The Lurker's Pool, The Blind Man's Cell, The Tidelord's Hall, Tidewalker's Tunnels, The Broken Console, Coilfang Throne |
| [Tempest Keep](zone-maps/d_tempestkeep.jpg) | `tempestkeep` | Tempest Keep, the Eye | 60 | The Keep's Landing | The Eye, The Phoenix Hall, The Crucible, The Solarium, The Mechanics' Bay, The Star Gallery, Tempest Bridge |
| [Hyjal Summit](zone-maps/d_hyjalsummit.jpg) | `hyjalsummit` | Hyjal Summit, the Battle for Mount Hyjal | 60 | The Keeper's Pass | Alliance Base, The Broken Wall, The Lower Pool, The Horde Gate, Horde Encampment, The Watchtowers, The Last Barricade, The Elves' Village, Nordrassil |
| [The Black Temple](zone-maps/d_blacktemple.jpg) | `blacktemple` | Black Temple | 60 | The Sewer Mouth | Karabor's Sewers, The Warlord's Pools, The Training Grounds, The Dragonmaw Pens, The Sanctuary of Shades, The Refectory, Gorefiend's Vigil, Halls of Anguish, Shrine of Lost Souls, Den of Mortal Delights, Grand Promenade, Chamber of Command, Temple Summit |
| [Zul'Aman](zone-maps/d_zulaman.jpg) | `zulaman` | Zul'Aman | 60 | Amani Pass | The Amani Gates, The Warlord's Yard, Akil'zon's Platform, Nalorakk's Temple, The Drowned Temple, Jan'alai's Hatchery, Halazzi's Hall, The Hex Lord's Hall, Zul'jin's Court |
| [Sunwell Plateau](zone-maps/d_sunwell.jpg) | `sunwell` | Sunwell Plateau | 60 | Sun's Reach Harbor | Apex Point, The Spectral Realm, Parhelion Plaza, The Den of Iniquity, The Dead Scar, Witch's Sanctum, Terrace of the Sun, Shrine of the Eclipse, The Sanguine Chamber, The Sunwell |

### Northrend's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [The Obsidian Sanctum](zone-maps/d_obsidiansanctum.jpg) | `obsidiansanctum` | The Obsidian Sanctum | 60 | The Black Landing | The Black Landing, Shadron's Aerie, The Hatching Shelf, Tenebron's Aerie, The Molten Isle |
| [The Eye of Eternity](zone-maps/d_eyeofeternity.jpg) | `eyeofeternity` | The Eye of Eternity | 60 | The Rune Platform | The Rune Disc, The Western Spoke, The Northern Spoke, The Eastern Spoke, The Eye |
| [Vault of Archavon](zone-maps/d_archavon.jpg) | `archavon` | Vault of Archavon | 60 | The Wintergrasp Door | The Door Wardens, The First Crossing, Koralon's Furnace, Emalon's Chamber, Toravon's Chamber, Archavon's Hall |
| [The Ruby Sanctum](zone-maps/d_rubysanctum.jpg) | `rubysanctum` | The Ruby Sanctum | 60 | The Vale's Gate | The Vale's Gate, Saviana's Pool, The Great Tree, Zarithrian's Ridge, The Scorched Ring |
| [Ulduar](zone-maps/d_ulduar.jpg) | `ulduar` | Ulduar | 60 | The Expedition's Base Camp | The Iron Concourse, The Broken Towers, The Colossal Forge, Razorscale's Aerie, The Scrapyard, The Antechamber, The Observation Rings, The Assembly of Iron, The Archivum, The Celestial Planetarium, The Shattered Walk, The Conservatory of Life, The Clash of Thunder, The Halls of Winter, The Spark of Imagination, The Descent into Madness, The Prison of Yogg-Saron |
| [Trial of the Crusader](zone-maps/d_trialcrusader.jpg) | `trialcrusader` | Trial of the Crusader | 60 | The Champions' Tents | The Crusaders' Gate, Crusaders' Coliseum, The Alliance's Stand, The Argent Stand, The Beasts' Gate, The Worms' Gate, The Summoning Circle, The Horde's Stand, The Gates of Light and Dark, The Icy Depths, The Frozen Ziggurat, The Traitor King's Lair |
| [Icecrown Citadel](zone-maps/d_icecrowncitadel.jpg) | `icecrowncitadel` | Icecrown Citadel | 60 | Light's Hammer | The Crusade's Foothold, Marrowgar's Spire, The Oratory of the Damned, The Rampart of Skulls, The Deck of Orgrimm's Hammer, Deathbringer's Rise, The Plagueworks, Rotface's Vats, Festergut's Vats, Putricide's Laboratory, The Crimson Hall, The Frostwing Halls, The Sanctuary of Dreams, The Frost Queen's Lair, The Blood-Queen's Sanctum, The Frozen Stair, The Frozen Throne |
