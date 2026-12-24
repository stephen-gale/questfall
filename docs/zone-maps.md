# The zones' maps

Steve (2026-12-23): "Gather the map of each wow vanilla zone and dungeon ... Even zones that are similar should be split
out now ... create a copy of the map annotated with the location of the main settlement, roads, landmarks, where mobs
camps are, chests are ... Questfall zones will be made 2x the current size ... build a zone for each of them in
Questfall. For the naming I now want them to be as close as possible to the wow original. A small spelling or word
change if needed." And: "Make the wow dungeons as just other zones for our pool of zones when quests are taken." (Since 2026-12-24 the dungeons and raids are entered at the Meeting Stone instead: no quests in them.)

So there are **40 zones and 26 dungeons**, each laid out from the WoW map it stands for. Raids aren't in.

- **The plans** in `docs/zone-maps/` are our own drawings of each zone as the game has it, annotated: the settlement,
  roads, landmarks by name, each mob pocket and its tier, chests, the lair and the ways out.
- **Blizzard's original maps** and the copies annotated over them are not in this public repository (Steve chose a
  private one): `stephen-gale/questfall-maps`. Compare against them before changing a zone's layout.
- **The data** is `src/engine/maps/data.ts`, written by `scripts/wow-maps/` (its README says how to rebuild it), never by
  hand. `src/engine/maps/index.ts` (`layMap`) makes it walkable and lays the roads; `biomeZone` in `world.ts` peoples it.
- **Checked** by `src/engine/maps.test.ts` for all of them: everything can be walked to, roads end only at somewhere, no
  mob on a road, murlocs by water, enough of a quest's mobs in one place, ways between zones in pairs.

A zone's **look** is whose ground, scenery, light and boss it has; zones sharing one are told apart by their own cast
(`TONES` in `src/ui/gfx.ts`), layout, landmarks and mobs. The level is WoW's own (quests aren't held back by it).

## Zones

| Zone | Code | WoW's | Level | Settlement | Look | Ways out |
|---|---|---|---|---|---|---|
| [Elwin Forest](zone-maps/elwynn.jpg) | `plains` | Elwynn Forest | 1 | Goldenshire | plains | w Westfell, e Redridge Hills, w the city |
| [Duskwold](zone-maps/duskwood.jpg) | `haunted` | Duskwood | 18 | Darkenshire | haunted | w Westfell, n Redridge Hills, s Stranglethorne Vale, e Deadwinds Pass |
| [Westfell](zone-maps/westfall.jpg) | `westfall` | Westfall | 10 | Sentinels' Hill | plains | e Elwin Forest, e Duskwold |
| [Redridge Hills](zone-maps/redridge.jpg) | `redridge` | Redridge Mountains | 15 | Lakeshore | plains | w Elwin Forest, s Duskwold, n The Burning Steppe |
| [Dun Morrogh](zone-maps/dunmorogh.jpg) | `dunmorogh` | Dun Morogh | 1 | Kharanas | snow | e Loch Modain |
| [Loch Modain](zone-maps/lochmodan.jpg) | `lochmodan` | Loch Modan | 10 | Thelsamarr | hinterlands | s The Searing Gorges, s The Badlands, w Dun Morrogh, n The Wetlands |
| [The Wetlands](zone-maps/wetlands.jpg) | `wetlands` | Wetlands | 20 | Menethill Harbour | swamp | s Loch Modain, n Arathy Highlands |
| [Arathy Highlands](zone-maps/arathi.jpg) | `arathi` | Arathi Highlands | 30 | Refuge Point | hinterlands | s The Wetlands, w Hillsbrand Foothills |
| [Hillsbrand Foothills](zone-maps/hillsbrad.jpg) | `hillsbrad` | Hillsbrad Foothills | 20 | Southshores | hinterlands | e Arathy Highlands, n Alterrac Mountains, w Silverpine Wood, e The Hinterland |
| [Alterrac Mountains](zone-maps/alterac.jpg) | `alterac` | Alterac Mountains | 30 | Chillwind Camp | snow | s Hillsbrand Foothills, n West Plaguelands |
| [The Hinterland](zone-maps/hinterlands.jpg) | `hinterlands` | The Hinterlands | 40 | Aerie Peaks | hinterlands | w Hillsbrand Foothills, n West Plaguelands |
| [Silverpine Wood](zone-maps/silverpine.jpg) | `silverpine` | Silverpine Forest | 10 | The Sepulchre | haunted | e Hillsbrand Foothills, n Tirisfell Glades |
| [Tirisfell Glades](zone-maps/tirisfal.jpg) | `tirisfal` | Tirisfal Glades | 1 | Brills | haunted | s Silverpine Wood, e West Plaguelands |
| [West Plaguelands](zone-maps/wpl.jpg) | `plague` | Western Plaguelands | 51 | Chillwind Point | plague | s Alterrac Mountains, w Tirisfell Glades, e East Plaguelands, s The Hinterland |
| [East Plaguelands](zone-maps/epl.jpg) | `epl` | Eastern Plaguelands | 53 | Light's Hope | plague | w West Plaguelands |
| [The Badlands](zone-maps/badlands.jpg) | `badlands` | Badlands | 35 | Kargath Post | canyons | w The Searing Gorges, n Loch Modain |
| [The Searing Gorges](zone-maps/searinggorge.jpg) | `searinggorge` | Searing Gorge | 43 | Thorium Post | peaks | s The Burning Steppe, n Loch Modain, e The Badlands |
| [The Burning Steppe](zone-maps/burningsteppes.jpg) | `peaks` | Burning Steppes | 50 | Morgan's Vigils | peaks | s Redridge Hills, n The Searing Gorges |
| [Swamp of Sorrow](zone-maps/swampofsorrows.jpg) | `swamp` | Swamp of Sorrows | 35 | Stonardh | swamp | w Deadwinds Pass, s The Blasted Land |
| [The Blasted Land](zone-maps/blastedlands.jpg) | `blastedlands` | Blasted Lands | 45 | Nethergard Keep | canyons | n Swamp of Sorrow |
| [Deadwinds Pass](zone-maps/deadwind.jpg) | `deadwind` | Deadwind Pass | 55 | Deadman's Cross | haunted | w Duskwold, e Swamp of Sorrow |
| [Stranglethorne Vale](zone-maps/stranglethorn.jpg) | `jungle` | Stranglethorn Vale | 30 | Booty Cove | jungle | n Duskwold |
| [Teldrasil](zone-maps/teldrassil.jpg) | `teldrassil` | Teldrassil | 1 | Dolanar | moonwood | s Darkshores |
| [Darkshores](zone-maps/darkshore.jpg) | `darkshore` | Darkshore | 10 | Auberdeen | moonwood | n Teldrasil, s Ashen Vale |
| [Ashen Vale](zone-maps/ashenvale.jpg) | `moonwood` | Ashenvale | 18 | Astranar | moonwood | n Darkshores, n Fellwood, e Azhara, s The Barrens, s Stonetalon Peaks |
| [Stonetalon Peaks](zone-maps/stonetalon.jpg) | `canyons` | Stonetalon Mountains | 15 | Sun Rock Rest | canyons | n Ashen Vale, e The Barrens, s Desolance |
| [The Barrens](zone-maps/barrens.jpg) | `barrens` | The Barrens | 10 | The Crossroad | barrens | n Ashen Vale, w Stonetalon Peaks, e Durothar, w Mullgore, e Dustwallow Mire, s The Thousand Needles |
| [Durothar](zone-maps/durotar.jpg) | `durotar` | Durotar | 1 | Razor Hills | canyons | w The Barrens |
| [Mullgore](zone-maps/mulgore.jpg) | `mulgore` | Mulgore | 1 | Bloodhoof Hamlet | plains | e The Barrens |
| [The Thousand Needles](zone-maps/thousandneedles.jpg) | `thousandneedles` | Thousand Needles | 25 | Freewinds Post | canyons | n The Barrens, w Ferallas, s Tannaris |
| [Desolance](zone-maps/desolace.jpg) | `desolace` | Desolace | 30 | Nijel's Camp | canyons | n Stonetalon Peaks, s Ferallas |
| [Ferallas](zone-maps/feralas.jpg) | `forest` | Feralas | 40 | Camp Mojash | forest | n Desolance, e The Thousand Needles |
| [Dustwallow Mire](zone-maps/dustwallow.jpg) | `dustwallow` | Dustwallow Marsh | 35 | Theramoor | swamp | w The Barrens |
| [Tannaris](zone-maps/tanaris.jpg) | `desert` | Tanaris | 40 | Gadgetzahn | desert | n The Thousand Needles, w Un'Gora Crater |
| [Un'Gora Crater](zone-maps/ungoro.jpg) | `crater` | Un'Goro Crater | 48 | Marshal's Refuges | crater | e Tannaris, w Sillithus |
| [Sillithus](zone-maps/silithus.jpg) | `silithus` | Silithus | 55 | Cenarion Hall | desert | e Un'Gora Crater |
| [Azhara](zone-maps/azshara.jpg) | `cove` | Azshara | 45 | Talrendis Camp | cove | w Ashen Vale |
| [Fellwood](zone-maps/felwood.jpg) | `felwood` | Felwood | 48 | Emerald Refuge | felwood | n The Moonglade, e Winterspring Vale, s Ashen Vale |
| [Winterspring Vale](zone-maps/winterspring.jpg) | `snow` | Winterspring | 53 | Everlooks | snow | w Fellwood |
| [The Moonglade](zone-maps/moonglade.jpg) | `moonglade` | Moonglade | 55 | Night Haven | moonwood | s Fellwood |

## Northrend

Steve, 2026-12-23: "Do outland and northrend zones and mobs. Have them at level 60 too." The outdoor zones, from Wrath's own maps and
spawns the same way (`WOW_SET=northrend`, `scripts/wow-maps/northrend/`; data in `src/engine/maps/northrend.ts`).

| Zone | Code | WoW's | Level | Settlement | Look | Ways out |
|---|---|---|---|---|---|---|
| [Boreal Tundra](zone-maps/borean.jpg) | `borean` | Borean Tundra | 60 | Valiance Hold | barrens | e Dragonsblight, n Sholozar Basin |
| [Howling Fjords](zone-maps/howlingfjord.jpg) | `howlingfjord` | Howling Fjord | 60 | Valguard | hinterlands | n Grizzled Hills |
| [Dragonsblight](zone-maps/dragonblight.jpg) | `dragonblight` | Dragonblight | 60 | Wintergard Keep | snow | w Boreal Tundra, e Grizzled Hills, e Zul'Drakk, n Crystalsong Wood, w Winter's Grasp |
| [Grizzled Hills](zone-maps/grizzly.jpg) | `grizzly` | Grizzly Hills | 60 | Amberpine Lodges | forest | w Dragonsblight, s Howling Fjords, n Zul'Drakk |
| [Zul'Drakk](zone-maps/zuldrak.jpg) | `zuldrak` | Zul'Drak | 60 | The Argent Stands | snow | w Dragonsblight, s Grizzled Hills, w Crystalsong Wood |
| [Sholozar Basin](zone-maps/sholazar.jpg) | `sholazar` | Sholazar Basin | 60 | Nesingwary's Base Camp | jungle | s Boreal Tundra |
| [The Stormy Peaks](zone-maps/stormpeaks.jpg) | `stormpeaks` | The Storm Peaks | 60 | K-3 | snow | s Crystalsong Wood |
| [Icecrowne](zone-maps/icecrown.jpg) | `icecrown` | Icecrown | 60 | The Argent Vanguards | snow | s Crystalsong Wood |
| [Crystalsong Wood](zone-maps/crystalsong.jpg) | `crystalsong` | Crystalsong Forest | 60 | Dalaraan | moonwood | s Dragonsblight, e Zul'Drakk, n The Stormy Peaks, n Icecrowne |
| [Winter's Grasp](zone-maps/wintergrasp.jpg) | `wintergrasp` | Wintergrasp | 60 | Valiance Camp | snow | e Dragonsblight |
Each has its own trees, rocks, plants, ground, light and sky too (`src/engine/scenery.ts`, `src/ui/farLooks.ts`).

## Outland

Steve, 2026-12-23, the same way (`WOW_SET=outland`, `scripts/wow-maps/outland/`; data in `src/engine/maps/outland.ts`). Each has its own
scenery over its look (`src/engine/scenery.ts`).

| Zone | Code | WoW's | Level | Settlement | Look | Ways out |
|---|---|---|---|---|---|---|
| [Hellfire Peninsular](zone-maps/hellfire.jpg) | `hellfire` | Hellfire Peninsula | 60 | Honour Hold | canyons | w Zangermarsh, s Terokar Forest |
| [Zangermarsh](zone-maps/zangarmarsh.jpg) | `zangarmarsh` | Zangarmarsh | 60 | Cenarion Refuges | swamp | e Hellfire Peninsular, n Blades Edge Mountains, s Terokar Forest, s Nagrande |
| [Terokar Forest](zone-maps/terokkar.jpg) | `terokkar` | Terokkar Forest | 60 | Allerian Strongholds | forest | n Hellfire Peninsular, n Zangermarsh, w Nagrande, e Shadowmoon Vale |
| [Nagrande](zone-maps/nagrand.jpg) | `nagrand` | Nagrand | 60 | Telaarr | plains | n Zangermarsh, e Terokar Forest |
| [Blades Edge Mountains](zone-maps/bladesedge.jpg) | `bladesedge` | Blade's Edge Mountains | 60 | Sylvanarr | canyons | s Zangermarsh, e Netherstorms |
| [Netherstorms](zone-maps/netherstorm.jpg) | `netherstorm` | Netherstorm | 60 | Area 51 | canyons | w Blades Edge Mountains |
| [Shadowmoon Vale](zone-maps/shadowmoon.jpg) | `shadowmoon` | Shadowmoon Valley | 60 | Wildhammer Strongholds | peaks | w Terokar Forest |

## Dungeons

Zones like the rest: quests are taken to them from the board and they're flown to. Corridors and large rooms, wide and
never a maze, with no roads; the settlement is a camp of tents at the way in.

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Ragefire Cavern](zone-maps/d_ragefire.jpg) | `ragefire` | Ragefire Chasm | 13 | Orgrimmar Depths | peaks | The Cavern Mouth, Trogg Warrens, Ember Nook, Oggleflint's Rest, Searing Blade Hold, Jergosh's Circle |
| [The Wailing Caves](zone-maps/d_wailingcaverns.jpg) | `wailingcaverns` | Wailing Caverns | 17 | Disciples' Rest | swamp | Fang Pool, Kresh's Water, Screaming Gully, Lord Pythas's Den, Dreamer's Rock, Skum's Wallow |
| [The Dead Mines](zone-maps/d_deadmines.jpg) | `cave` | The Deadmines | 17 | Moonbrooke Cellar | cave | The Redmask Hideout, Miners' Rest, Rhakzor's Chamber, The Lumber Hall, The Goblin Foundry, Ironclad Cove, The Iron Deck, The Smuggler's Beach |
| [Shadefang Keep](zone-maps/d_shadowfang.jpg) | `shadowfang` | Shadowfang Keep | 22 | Pyrewood Gate | crypt | The Kennels, The Courtyard, The Stables, The Kitchens, The Banquet Hall, Baron Silverlaine's Chapel, Fenrus's Lair, The Laboratory, Arugal's Chamber |
| [Blackfathom Depths](zone-maps/d_blackfathom.jpg) | `blackfathom` | Blackfathom Deeps | 24 | Zoram Shelter | cove | The Drowned Stair, The Pool of Ask'ar, Ghamoo-ra's Bank, Lady Sarevess's Rest, Gelihast's Shrine, Moonshrine Ruins, The Moonshrine Sanctum, Aku'mai's Pool |
| [The Stockades](zone-maps/d_stockade.jpg) | `stockade` | The Stockade | 24 | The Mage Ward | crypt | The Guard Hall, The Riot Cells, The Warden's Row, The Hanging Cells, Bazil Thredd's Ring, Kam Deepfury's Ring |
| [Gnomeragan](zone-maps/d_gnomeregan.jpg) | `gnomeregan` | Gnomeregan | 29 | The Lift Hall | crypt | The Hall of Gears, The Clean Zone, The Dormitory, Grubbis's Tunnel, The Tinkers' Court, The Engineering Labs, The Launch Bay, Crowd Pummeller's Way, Thermaplugg's Platform |
| [Razorfen Krall](zone-maps/d_razorfenkraul.jpg) | `razorfenkraul` | Razorfen Kraul | 29 | Thornside Camp | barrens | The Bramble Gate, The Hog Pens, Aggem's Ring, Death Speaker's Hollow, Kraul Roost, Overlord Ramtusk's Ground, The Spirit Thorns, Agathelos's Wallow, Willix's Shaft |
| [Scarlet Abbey Graveyard](zone-maps/d_scarletgraveyard.jpg) | `scarletgraveyard` | Scarlet Monastery: Graveyard | 28 | The Whispering Gate | haunted | The Chamber of Atonement, The Cloister, The Forlorn Graveyard, The Fallen Champion's Rest, The Honour's Tomb |
| [Scarlet Abbey Library](zone-maps/d_scarletlibrary.jpg) | `scarletlibrary` | Scarlet Monastery: Library | 33 | The Huntsman's Door | crypt | The Kennel Yard, Houndmaster's Rest, The Reading Cloister, The Gallery of Treasures, The Athenaeum, Doan's Study |
| [Scarlet Abbey Armoury](zone-maps/d_scarletarmoury.jpg) | `scarletarmoury` | Scarlet Monastery: Armory | 35 | The Drill Door | crypt | The Training Ground, The Footman's Hall, The Barracks, The Hall of Champions, Herod's Ring |
| [Scarlet Abbey Cathedral](zone-maps/d_scarletcathedral.jpg) | `scarletcathedral` | Scarlet Monastery: Cathedral | 36 | The Pilgrims' Door | crypt | The Chapel Gardens, The West Barracks, The East Barracks, The Fountain Court, The Crimson Cathedral, Fairbanks's Chamber, The Vestry, The High Altar |
| [Razorfen Barrow](zone-maps/d_razorfendowns.jpg) | `razorfendowns` | Razorfen Downs | 37 | The Barrow Gate | plague | The Caller's Chamber, Mordresh's Pit, Tuten'kah's Gong, Plaguemaw's Hall, The Boneyard, The Spiral of Thorns, The Webbed Barrow, Amnennar's Approach |
| [Uldamon](zone-maps/d_uldaman.jpg) | `uldaman` | Uldaman | 41 | The Dig Site | cave | The Hall of the Keepers, Baelog's Camp, The Map Room, The Echomok Cavern, Ironaya's Chamber, Stonevault Warrens, The Scorpid Run, Annora's Room, Shadowforge City Gate, Galgann's Hearth, The Chamber of Khazmul, The Discs' Vault |
| [Zul'Farrag](zone-maps/d_zulfarak.jpg) | `zulfarak` | Zul'Farrak | 44 | Sandsorrow Rest | desert | The Sand Gate, The Scarab Ground, Theka's Court, The Pool of Zum'rah, Zum'rah's Graves, Antu'sul's Den, Gahz'rilla's Pool, The Sacred Rise, The Prisoners' Stair, The Chief's Ground, Ukorz's Court |
| [Maraudan](zone-maps/d_maraudon.jpg) | `maraudon` | Maraudon | 46 | The Purple Crystal | crater | The Orange Crystal Way, Khan Kolk's Rest, Noxxion's Hollow, The Purple Way, Vyletongue's Seat, Earthsong Falls, The Thorn Garden, Landslide's Shelf, Celebras's Grove, Zaetar's Grave |
| [The Sunken Temple](zone-maps/d_sunkentemple.jpg) | `sunkentemple` | The Temple of Atal'Hakkar | 50 | The Broken Stair | crypt | The Hall of Masks, The Hall of Serpents, The Butchery of Atal, The Chamber of the Dreamers, Zolo's Corner, Jammal'an's Door, The Shade's Chamber, The Pit of Refuse, The Sludge Well |
| [Blackrock Deeps](zone-maps/d_blackrockdepths.jpg) | `blackrockdepths` | Blackrock Depths | 52 | The Molten Span | crypt | The Detention Block, The Ring of Law, The Shrine of Thaurissan, The Black Anvil, The Vault, Fineous's Works, The Grim Guzzler, The Summoners' Tomb, The Mould Foundry, The Lava Causeway, The Lyceum, The Imperial Seat |
| [Lower Blackrock Spires](zone-maps/d_lowerblackrock.jpg) | `lowerblackrock` | Lower Blackrock Spire | 55 | The Mountain Door | crypt | The Hordemar Gate, Skitterweb Ledge, Butcher's Row, Hearthsinger's Court, War Master's Hall, Mother Smolderweb's Nest, The Side Cell, Halycon's Kennels, Gizrul's Den, Overlord's Seat, Crystal Fang's Lair, Quartermaster's Hold, Urok's Doom |
| [Upper Blackrock Spires](zone-maps/d_upperblackrock.jpg) | `upperblackrock` | Upper Blackrock Spire | 57 | The Seal Door | crypt | The Hall of Binding, Emberseer's Altar, The Rookery, Goraluk's Forge, The Blackrock Stadium, The Furnace, The Beast's Lair, The Hall of Blackhand, Drakkisath's Hall, The Dragonspire Cells, General's Reach |
| [Dire Mawl East](zone-maps/d_diremauleast.jpg) | `diremauleast` | Dire Maul East | 55 | The Broken Commons | forest | The Warpwood Quarter, Pusillin's Run, The Overgrown Court, The Maul, Hydrospawn's Hall, Lethtendris's Web, The Conservatory, The Side Garden, Alzzin's Glade |
| [Dire Mawl West](zone-maps/d_diremaulwest.jpg) | `diremaulwest` | Dire Maul West | 57 | The Capital Gardens | moonwood | The Court of the Highborne, The Hall of Whispers, The North Gallery, The Athenaeum of Eldre'Thalas, The Prison of Immol'thor, The North Pylon, The South Pylon, Tendris's Bough, The West Pylon |
| [Dire Mawl North](zone-maps/d_diremaulnorth.jpg) | `diremaulnorth` | Dire Maul North | 57 | The Gordunni Steps | hinterlands | The Gordok Commons, Stomper Kreeg's Rest, The Halls of Gordok, The Sealed Archive, Captain Kromcrush's Hall, The Hounds' Stair, King Gordok's Seat |
| [Scholomanse](zone-maps/d_scholomance.jpg) | `crypt` | Scholomance | 58 | Caer Darrowe | crypt | The Reliquary, The Chamber of Summoning, The Great Ossuary, The Viewing Room, The Laboratory, Rattlegore's Hall, The Hall of the Damned, The Coven, Gandling's Study, Ras's Chapel, The Hatchery, The Shadow Vault |
| [Strathholme Living Side](zone-maps/d_stratholmeliving.jpg) | `stratholmeliving` | Stratholme: Living Side | 58 | The King's Gate | plague | King's Square, Market Row, Festival Lane, The Burnt Street, Crusaders' Square, The Scarlet Bastion Gate, The Hall of Lights, The Hall of the High Command, Balnazzar's Chamber, The Elders' Square Gate |
| [Strathholme Dead Side](zone-maps/d_stratholmedead.jpg) | `stratholmedead` | Stratholme: Undead Side | 58 | The Service Gate | haunted | Elders' Square, Nerub'enkan's Ziggurat, Baroness Anastari's Ziggurat, Slaughter Row, Maleki's Ziggurat, The Slaughter Gate, Slaughter Square, Rivendare's Hall |

### Outland's dungeons

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Hellfire Rampart](zone-maps/d_ramparts.jpg) | `ramparts` | Hellfire Ramparts | 60 | Rampart Breach | peaks | The Rampart Yard, The Warhound Pens, The Beastmaster's Yard, Omor's Platform, The Herald's Perch |
| [The Blood Furnaces](zone-maps/d_bloodfurnace.jpg) | `bloodfurnace` | The Blood Furnace | 60 | Furnace Gate | peaks | The Maker's Cells, The Prison Block, Broggok's Pit, Keli'dan's Ring |
| [The Shattered Hall](zone-maps/d_shatteredhalls.jpg) | `shatteredhalls` | The Shattered Halls | 60 | Shattered Gate | peaks | Hall of the Father, Throne of the Damn'd, The Sewers, The Sparring Hall, The Warbringer's Ring, Hall of the Blades |
| [The Slave Pen](zone-maps/d_slavepens.jpg) | `slavepens` | The Slave Pens | 60 | Coilfang Mouth | swamp | The First Pens, The Crystal Cave, The Waste Pens, Mennu's Pump, The Lower Works, Rokmar's Cleft, Quagmirran's Pool |
| [The Underbogs](zone-maps/d_underbog.jpg) | `underbog` | The Underbog | 60 | Fungal Hollow | swamp | The Lurking Ground, Hungarfen's Glade, The Raised Bank, The Curving Stair, The Lykul Nests, The Stalker's Pool |
| [The Steam Vault](zone-maps/d_steamvault.jpg) | `steamvault` | The Steamvault | 60 | Vault Gate | swamp | The Condenser Hall, Thespia's Font, The Dreghood Quarter, Steamrigger's Shop, The Distillery |
| [The Mana-Tomb](zone-maps/d_manatombs.jpg) | `manatombs` | Mana-Tombs | 60 | Ravaged Entry | haunted | The Ravaged Crypts, The Smugglers' Crypt, Tavarok's Vault, The Stalkers' Rotunda, Hall of the Twilight |
| [The Auchenay Crypts](zone-maps/d_auchenai.jpg) | `auchenai` | Auchenai Crypts | 60 | Crypt Stair | haunted | Halls of the Hereafters, The Phasing Hall, Shirrak's Watch, Chamber of the Restful, Crypt of Remembrances |
| [The Sethekk Hall](zone-maps/d_sethekk.jpg) | `sethekk` | Sethekk Halls | 60 | Veil Steps | haunted | Veil Sethek, The Broken Rotunda, Syth's Circle, The Serpent Stair, Halls of the Silence, The Raven's Roost, Halls of the Mourning |
| [The Shadow Labyrinths](zone-maps/d_shadowlab.jpg) | `shadowlab` | Shadow Labyrinth | 60 | Cabal Gate | haunted | The Arcanum, The Refectories, Blackheart's Stage, The Rubble Hall, Sanctum of the Shadows, The Screaming Halls, Murmur's Prison |
| [Olde Hillsbrad](zone-maps/d_oldhillsbrad.jpg) | `oldhillsbrad` | Old Hillsbrad Foothills | 60 | Keeper's Cave | plains | The Azurelode Road, Southshores, Durnhold Keep, The Prisoners' Yard, The Armoury Court, Tarren Mills, The Mill Field |
| [The Black Mire](zone-maps/d_blackmorass.jpg) | `blackmorass` | The Black Morass | 60 | Keeper's Steps | swamp | The North Isles, The First Rift, The Eastern Isle, The Dark Portals |
| [The Mechanarr](zone-maps/d_mechanar.jpg) | `mechanar` | The Mechanar | 60 | Gate of Gears | canyons | The West Forge, The East Forge, The Gear Works, The Loading Floor, The Assembly Pits, Sepethrea's Study, The Calculator's Bridge |
| [The Botanicum](zone-maps/d_botanica.jpg) | `botanica` | The Botanica | 60 | Glasshouse Door | canyons | The Peacekeepers' Court, The Falconry, The Seed Hall, The Nethervine Bower, Thorngrinn's Bed, The Splicing Room, Laj's Basin, The Arboretum |
| [The Arcatraxx](zone-maps/d_arcatraz.jpg) | `arcatraz` | The Arcatraz | 60 | Prison Lock | canyons | The Butcher's Block, Stasis Block Trione, The Containment Hall, Stasis Block Maximum, The Empty Cells, The Containment Heart |
| [The Magisters' Terraces](zone-maps/d_magisters.jpg) | `magisters` | Magisters' Terrace | 60 | Terrace Gate | plains | The Observing Balcony, The Assembly Chambers, Halls of the Theory, The Vexed Vault, The Sunblade Court, Observation Ground, The Grand Magister's Asylum |

### Northrend's dungeons

| Dungeon | Code | WoW's | Level | Camp at its way in | Look | Landmarks |
|---|---|---|---|---|---|---|
| [Utgard Keep](zone-maps/d_utgardekeep.jpg) | `utgardekeep` | Utgarde Keep | 60 | Utgard Portcullis | snow | The Keep Crossing, The Furnace of Hate, The Dragonflayer Pens, The Reavers' Hall, The Njorn Stair, Skarvald's Hall, Ingvar's Rest |
| [Utgard Pinnacle](zone-maps/d_utgardepinnacle.jpg) | `utgardepinnacle` | Utgarde Pinnacle | 60 | Pinnacle Door | snow | The Ruined Court, The Observance Hall, The Trophy Hall, The Eagle's Eye, The King's Hoard, The Raven's Watch, Ymiron's Seat |
| [The Nexxus](zone-maps/d_nexus.jpg) | `nexus` | The Nexus | 60 | Coldarra Tunnel | snow | The Hall of Stasis, Telestra's Circle, The Librarium, The Rift, The Singing Grove, Ormorok's Hollow, The Axis of Alignment |
| [The Occulus](zone-maps/d_oculus.jpg) | `oculus` | The Oculus | 60 | Ring of Variance | canyons | The Ring of Variance, The Interrogator's Floor, The West Ring, The Ring of Acceleration, The Cloudstrider's Ring, The Ring of Alignment |
| [Azjol-Nerab](zone-maps/d_azjolnerub.jpg) | `azjolnerub` | Azjol-Nerub | 60 | The Old Tunnel | crypt | The Gatewatcher's Bridge, The Shadow Steps, The Webspinners' Shelf, The Brood Pit, Hadronox's Lair, The Gilded Gate, The Crypt Lord's Hall |
| [Ahn'kahat](zone-maps/d_ahnkahet.jpg) | `ahnkahet` | Ahn'kahet: The Old Kingdom | 60 | The Old Kingdom Gate | crypt | The Hall of the Conquered Kings, Nadox's Nursery, The Plundered Yard, The Befouled Terrace, The Desecrated Altar, Amanitar's Hollow, The Herald's Hall |
| [Drak'Tharun Keep](zone-maps/d_draktharon.jpg) | `draktharon` | Drak'Tharon Keep | 60 | The Keep Steps | jungle | The Hall of Departure, The Hall of Return, The Warlord's Steps, The Recluse Nest, The Temple of the Forgotten, The Aviary, The Raptor Pens, The Prophet's Dais |
| [The Violet Holds](zone-maps/d_violethold.jpg) | `violethold` | The Violet Hold | 60 | The Violet Door | crypt | The Guards' Post, The Prison Floor, The Void Cell, The Fallen Arch, The Water Cell, The Arakkoa Cell |
| [Gundrakk](zone-maps/d_gundrak.jpg) | `gundrak` | Gundrak | 60 | The Gundrakk Gate | jungle | The Den of Sseratus, The Tomb of the Ancients, Eck's Pool, The Cave of Mam'toth, The Ritual Chamber of Akali |
| [The Hall of Stones](zone-maps/d_hallsofstone.jpg) | `hallsofstone` | Halls of Stone | 60 | The Stone Gate | cave | The Round Hall, The Hall of the High Father, The Crystalline Quarry, Krystallus's Hollow, The Hall of Repose, The Tribunal of Ages, The Forge of Wills |
| [The Hall of Lightnings](zone-maps/d_hallsoflightning.jpg) | `hallsoflightning` | Halls of Lightning | 60 | The Storm Gate | cave | The Entry Hall, The Unyielding Garrison, The Slag Pits, Volkhan's Forge, The Hall of the Watchers, The Thundering Overlook, The Rune Hall, The Terrestrial Watchtower, Loken's Stair |
| [The Culling of Strathholme](zone-maps/d_culling.jpg) | `culling` | The Culling of Stratholme | 60 | King's Square Gate | plains | King's Square, The Grain Yard, Crusaders' Square, Market Row, Festival Lane, Elders' Square, The Gauntlet, The Scourge Gate |
| [The Trial of the Champions](zone-maps/d_trialchampion.jpg) | `trialchampion` | Trial of the Champion | 60 | The Tourney Gate | snow | The Champions' Gate, The Coliseum Floor, The North-West Lists, The South-West Lists, The Confessors' Ring, The Highlord's Stand |
| [The Forge of the Souls](zone-maps/d_forgeofsouls.jpg) | `forgeofsouls` | The Forge of Souls | 60 | The Frozen Halls | crypt | The Watchmen's Bend, The Animators' Rise, The Soul Grinder, Bronjahm's Isle, The Lost Ledge, The Devourer's Door |
| [The Pits of Saron](zone-maps/d_pitofsaron.jpg) | `pitofsaron` | Pit of Saron | 60 | The Pit Mouth | snow | The Slavers' Gate, The Slave Diggings, The Ore Heaps, The Crystal Rise, Garfrost's Forge, Krick's Hollow, The Icicle Tunnel, The Scourgelord's Ledge |
| [The Hall of Reflections](zone-maps/d_hallsofreflection.jpg) | `hallsofreflection` | Halls of Reflection | 60 | Frostmourne's Door | crypt | Frostmourne's Hall, The Frostsworn Hall, The Hall of Portraits, The Frosted Gate, The First Ice Wall, The Broken Ledge |

### The old world's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [The Moulten Core](zone-maps/d_moltencore.jpg) | `moltencore` | Molten Core | 60 | Lothoss's Rift | The Giants' Cavern, Gehennash's Post, Gharr's Hollow, Shazrah's Point, Magmadarr's Cavern, Golemmag's Hall, Executis's Chamber, Ragnarros's Lair |
| [Blackwings' Lair](zone-maps/d_blackwinglair.jpg) | `blackwinglair` | Blackwing Lair | 60 | The Orb of Commands | The Hatching Hall, Vaelastrass's Chamber, The Halls of Strifes, The Technicians' Hall, The Crimson Laboratories, Chromaggos's Pen, Nefarion's Terrace |
| [Onyxea's Lair](zone-maps/d_onyxiaslair.jpg) | `onyxiaslair` | Onyxia's Lair | 60 | The Wyrmbogg Mouth | The Warders' Tunnel, The Bone Hollow, The Broodmother's Nest |
| [Zul'Gurubb](zone-maps/d_zulgurub.jpg) | `zulgurub` | Zul'Gurub | 60 | Zandalari Landing | The Gurubash Gate, The Coil, Jekliks's Roost, Paggle's Point, The Altar of the Bloodgod, The Devils' Terrace, The Temple of Bethek, The Tiger's Den, The Edge of Madnes, Mar'lis's Web, Mandokirr's Domain |
| [The Ruins of Ahn'Qirash](zone-maps/d_ahnruins.jpg) | `ahnruins` | Ruins of Ahn'Qiraj | 60 | Scarab Gate | The Scarab Terraces, The Sand Trap, The General's Terrace, The Dry Reservoir, The Watchers' Terraces, The Hatcheries, The Flesh Nest |
| [The Temple of Ahn'Qirash](zone-maps/d_ahntemple.jpg) | `ahntemple` | Temple of Ahn'Qiraj | 60 | The Scarab Door | Skerram's Temple, The East Court, The Royal Cell, Sarturra's Hall, Fankris's Nest, The Slime Vat, Huhurans' Hive, The Worm's Pit, The Emperors' Hall, The Chamber of the Eye |
| [Naxxramus](zone-maps/d_naxxramas.jpg) | `naxxramas` | Naxxramas | 60 | The Lower Necropoliss | The Arachnid Quarters, Anub'Rekkan's Vault, The Worshippers' Chapel, The Arachnid Ring, Maexna's Nest, The Construct Quarters, Patchwerck's Hall, The Operating Floor, Grobulus's Vat, Glutt's Grate, The Halls of Reanimations, The Military Quarters, The Training Yard, The Hall of Axes, Gothikk's Gate, The Military Ring, The Horsemen's Chapel, The Plague Quarters, Noth's Balcony, The Rotting Garden, Heigann's Dance Floor, Lothebb's Chamber, Saphiron's Lair, Kel'Thuzar's Chamber |

### Outland's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [Karazahn](zone-maps/d_karazhan.jpg) | `karazhan` | Karazhan | 60 | The Tower's Gate | The Grand Ballrooms, The Banqueting Hall, The Servant's Quarters, The Livery Stable, The Maiden's Rest, The Opera Halls, Behind the Curtain, The Master's Terraces, The Menageries, The Guardian's Libraries, The Study of Arann, The Celestial Watches, The Repositories, The Gamesman's Halls, Medivhe's Chambers, The Netherspace |
| [Gruull's Lair](zone-maps/d_gruulslair.jpg) | `gruulslair` | Gruul's Lair | 60 | The Lair's Mouth | The Doormen's Camp, High King's Court, The Dragon's Spire, The Dragonkiller's Den |
| [Magtheridonn's Lair](zone-maps/d_magtheridonslair.jpg) | `magtheridonslair` | Magtheridon's Lair | 60 | The Lair Gate | The Upper Gate, The Blood Press, The Warding Cubes, The Pit Lord's Cell |
| [Serpentshrine Caverns](zone-maps/d_serpentshrine.jpg) | `serpentshrine` | Serpentshrine Cavern | 60 | The Lower Lift | The Pumping Deck, The Purifying Pools, The Lurker's Pool, The Blind Man's Cell, The Tidelord's Hall, Tidewalker's Tunnels, The Broken Console, Coilfang Throne |
| [The Tempest Keep](zone-maps/d_tempestkeep.jpg) | `tempestkeep` | Tempest Keep, the Eye | 60 | The Keep's Landing | The Eye's Approach, The Phoenix Halls, The Crucibles, The Solariums, The Mechanics' Bay, The Star Gallery, The Tempest Bridges |
| [Hyjal Summits](zone-maps/d_hyjalsummit.jpg) | `hyjalsummit` | Hyjal Summit, the Battle for Mount Hyjal | 60 | The Keeper's Pass | The Alliance Bases, The Broken Wall, The Lower Pool, The Horde Gate, The Horde Encampments, The Watchtowers, The Last Barricade, The Elves' Village, Nordrassill |
| [The Black Temple](zone-maps/d_blacktemple.jpg) | `blacktemple` | Black Temple | 60 | The Sewer Mouth | Karabor's Sewers, The Warlord's Pools, The Training Grounds, The Dragonmaw Pens, The Sanctuary of Shades, The Refectories, Gorefiend's Vigils, The Halls of Anguishes, The Shrine of Lost Soul, The Den of Mortal Delight, The Grand Promenades, The Chamber of Commands, The Temple Summits |
| [Zul'Amann](zone-maps/d_zulaman.jpg) | `zulaman` | Zul'Aman | 60 | The Amani Pass | The Amani Gates, The Warlord's Yard, Akil'zonn's Platform, Nalorrak's Temple, The Drowned Temples, Jan'allai's Hatchery, Halazzii's Hall, The Hex Lord's Halls, Zul'jinn's Court |
| [The Sunwell Plateaus](zone-maps/d_sunwell.jpg) | `sunwell` | Sunwell Plateau | 60 | The Shattered Sun's Landing | Apex Points, The Spectral Realms, Parhelion Plazas, The Den of Iniquities, The Dead Scars, The Witch's Sanctums, Terrace of the Suns, The Shrine of the Eclipses, The Sanguine Chambers, The Sunwell |

### Northrend's raids

| Raid | Code | WoW's | Level | Camp at its way in | Landmarks |
|---|---|---|---|---|---|
| [The Obsidean Sanctum](zone-maps/d_obsidiansanctum.jpg) | `obsidiansanctum` | The Obsidian Sanctum | 60 | The Black Landing | The Black Landing, Shadrun's Aerie, The Hatching Shelf, Tenebrun's Aerie, The Molten Isle |
| [The Eye of Eternety](zone-maps/d_eyeofeternity.jpg) | `eyeofeternity` | The Eye of Eternity | 60 | The Rune Platform | The Rune Disc, The Western Spoke, The Northern Spoke, The Eastern Spoke, The Eye |
| [Vault of Archavan](zone-maps/d_archavon.jpg) | `archavon` | Vault of Archavon | 60 | The Wintergrasp Door | The Door Wardens, The First Crossing, Koralan's Furnace, Emalan's Chamber, Toravan's Chamber, Archavan's Hall |
| [The Ruby Sanctem](zone-maps/d_rubysanctum.jpg) | `rubysanctum` | The Ruby Sanctum | 60 | The Vale's Gate | The Vale's Gate, Saviana's Pool, The Great Tree, Zarithrion's Ridge, The Scorched Ring |
| [Ulduan](zone-maps/d_ulduar.jpg) | `ulduar` | Ulduar | 60 | The Expedition's Base Camp | The Iron Concourse, The Broken Towers, The Colossal Forges, Razorscail's Aerie, The Scrapyards, The Antechambers, The Observation Rings, The Assembly of Irons, The Archivem, The Celestial Planetariam, The Shattered Walk, The Conservatory of Lives, The Clash of Thunders, The Halls of Winters, The Spark of Imaginations, The Descent into Madnesses, The Prison of Yogg-Saran |
| [The Trial of the Crusaders](zone-maps/d_trialcrusader.jpg) | `trialcrusader` | Trial of the Crusader | 60 | The Champions' Tents | The Crusaders' Gate, The Crusaders' Coliseum, The Alliance's Stand, The Argent Stand, The Beasts' Gate, The Worms' Gate, The Summoning Circle, The Horde's Stand, The Gates of Light and Dark, The Icy Depths, The Frozen Ziggurat, The Traitor King's Lair |
| [The Icecrown Citadell](zone-maps/d_icecrowncitadel.jpg) | `icecrowncitadel` | Icecrown Citadel | 60 | The Hammer of the Light | The Crusade's Foothold, Marrowgarr's Spire, The Oratory of the Dammed, The Ramparts of Skulls, The Deck of Orgrimm's Hammer, Deathbringer's Rising, The Gate of the Plagueworks, Rotfayce's Vats, Festergutt's Vats, Putricyde's Laboratory, The Crimson Halls, The Frostwyng Halls, The Dreamwalker's Prison, The Frost Queen's Lair, The Blood-Queen's Sanctum, The Frozen Stair, The Frozen Throne's Summit |
