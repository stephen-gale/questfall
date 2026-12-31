# The loading screens' pictures

Steve, 2026-12-28, of Redridge's (a waterfall whose water came out of nowhere): "I don't think this is the most iconic landmark in redridge either. Ensure the loading screen is the most iconic location so players will recognise it even without the zone name".

**The rule:** each picture is of the sight a WoW player knows the place by, big enough to tell at a glance on a phone, with the ground, trees and sky the place is known for round it. It isn't whatever happened to look well.
- Where two places share a sight, only one has it: the Dark Portal is the Blasted Lands' (and The Black Morass's own), so Hellfire Peninsula has Hellfire Citadel; Shattrath's dome is the city's, so Terokkar Forest has Auchindoun; the Black Temple is the raid's, so Shadowmoon Valley has the Hand of Gul'dan.
- A town is the sight where players remember the town (Booty Bay, Gadgetzan, The Crossroads, Everlook).
- A dungeon's or raid's is its boss, where he's what a player remembers (Ragnaros, Onyxia, C'Thun, Illidan), else its best-known room or set piece: VanCleef's ship, the stair at Zul'Farrak, Karazhan's opera. A zone's may be its creatures: Stonetalon's spiders (Steve 2026-12-29: "more iconic than the hut").
- **It fills the picture** (Steve 2026-12-29, of Stormwind's: "mostly sky with the statues looking small"): `take` finds its top and foot and closes in on it by itself (`vistas_frame.py`); where that goes wrong (a rise in front, a sight with wings) give it its own `lens`. A town on the water is filmed from over it (`high`, `back`), with its dock or ship and the town behind, never the ship alone (Steve 2026-12-30).
- Nothing stands in the way, nobody's back fills it, no quest mark or lit building shows.

**How one's chosen and taken:** `scripts/vistas.cjs`: `try` pictures every view of a place by name, `look` a few framings side by side, `take` the one in `scripts/vistas.json`. Look at each one taken. Anything outdoors that the Horde alone may enter, and the Horde's towns in the Barrens and the like, want `SIDE=horde`.

## Zones

| Zone | Its sight |
|---|---|
| Elwynn Forest | Northshire Abbey |
| Duskwood | Darkshire, its town hall's clock tower |
| Westfall | Sentinel Hill's tower |
| Redridge Mountains | Lakeshire from over Lake Everstill, its clock tower and dock |
| Dun Morogh | Gates of Ironforge |
| Loch Modan | Stonewrought Dam |
| Wetlands | Menethil Harbor from over the water: the harbour tower, the ship at the wharf and the town behind (Steve 2026-12-30: "show the boat in the harbour - not the boat alone") |
| Arathi Highlands | Stromgarde Keep |
| Hillsbrad Foothills | Southshore from the sea: its dock and town hall |
| Alterac Mountains | Dalaran |
| The Hinterlands | Aerie Peak |
| Silverpine Forest | Shadowfang Keep |
| Tirisfal Glades | Ruins of Lordaeron |
| Western Plaguelands | Uther's Tomb |
| Eastern Plaguelands | Light's Hope Chapel |
| Badlands | Uldaman's front |
| Searing Gorge | Thorium Point |
| Burning Steppes | Blackrock Mountain |
| Swamp of Sorrows | Temple of Atal'Hakkar |
| Blasted Lands | The Dark Portal |
| Deadwind Pass | Karazhan |
| Stranglethorn Vale | Booty Bay: the Old Port Authority's tower and red tiles by the bay |
| Teldrassil | Shadowglen |
| Darkshore | The Master's Glaive |
| Ashenvale | Astranaar, its inn through a moon gate |
| Stonetalon Mountains | Sishir Canyon, its webs and giant spiders |
| The Barrens | The Crossroads |
| Durotar | Orgrimmar |
| Mulgore | Thunder Bluff |
| Thousand Needles | The Great Lift |
| Desolace | Kodo Graveyard |
| Feralas | The Twin Colossals |
| Dustwallow Marsh | Theramore from its harbour: the wharf, a ship and the keep's tower |
| Tanaris | Gadgetzan: its clay domes behind the great wrench |
| Un'Goro Crater | Fire Plume Ridge |
| Silithus | The Scarab Wall |
| Azshara | Ruins of Eldarath |
| Felwood | Timbermaw Hold |
| Winterspring | Everlook: the ice observatory and its telescope |
| Moonglade | Shrine of Remulos |
| Borean Tundra | Warsong Hold |
| Howling Fjord | Utgarde Keep |
| Dragonblight | Wyrmrest Temple |
| Grizzly Hills | Grizzlemaw |
| Zul'Drak | Gundrak |
| Sholazar Basin | The Suntouched Pillar |
| The Storm Peaks | Ulduar |
| Icecrown | Icecrown Citadel |
| Crystalsong Forest | The Unbound Thicket |
| Wintergrasp | Wintergrasp Fortress |
| Hellfire Peninsula | Hellfire Citadel |
| Zangarmarsh | Sporeggar |
| Terokkar Forest | Auchindoun |
| Nagrand | Throne of the Elements |
| Blade's Edge Mountains | Razor Ridge |
| Netherstorm | Eco-Dome Farfield |
| Shadowmoon Valley | The Hand of Gul'dan |
| Plaguelands: The Scarlet Enclave | Acherus: The Ebon Hold |
| Eversong Woods | The Sunspire |
| Ghostlands | Windrunner Spire |
| Azuremyst Isle | The Exodar |
| Bloodmyst Isle | The Vector Coil |

## Dungeons and raids

| Place | Its sight |
|---|---|
| Ragefire Chasm | The Cavern Mouth |
| Wailing Caverns | Lord Pythas's Den |
| The Deadmines | The Iron Deck: VanCleef's ship |
| Shadowfang Keep | Archmage Arugal, at The Courtyard |
| Blackfathom Deeps | Aku'mai, at Moonshrine Ruins |
| The Stockade | Bazil Thredd, at The Riot Cells |
| Gnomeregan | Mekgineer Thermaplugg, at The Tinkers' Court |
| Razorfen Kraul | Charlga Razorflank, at The Bramble Gate |
| Scarlet Monastery Graveyard | The Honor's Tomb |
| Scarlet Monastery Library | The Athenaeum |
| Scarlet Monastery Armory | Herod, at Herod's Ring |
| Scarlet Monastery Cathedral | High Inquisitor Whitemane, at The Crimson Cathedral |
| Razorfen Downs | The Spiral of Thorns |
| Uldaman | Ironaya's Chamber |
| Zul'Farrak | The Prisoners' Stair |
| Maraudon | Earthsong Falls |
| The Temple of Atal'Hakkar | The Hall of Serpents |
| Blackrock Depths | Emperor Dagran Thaurissan, at The Imperial Seat |
| Lower Blackrock Spire | Overlord Wyrmthalak, at Overlord's Seat |
| Upper Blackrock Spire | General Drakkisath, at Drakkisath's Hall |
| Dire Maul East | The Warpwood Quarter |
| Dire Maul West | The Prison of Immol'thor |
| Dire Maul North | King Gordok, at King Gordok's Seat |
| Scholomance | Darkmaster Gandling, at Gandling's Study |
| Stratholme Main Gate | The Burnt Street |
| Stratholme Service Entrance | Baron Rivendare, at Nerub'enkan's Ziggurat |
| Utgarde Keep | Ingvar the Plunderer, at The Furnace of Hate |
| Utgarde Pinnacle | King Ymiron, at Ymiron's Seat |
| The Nexus | Keristrasza, in the last room |
| The Oculus | The Ring of Variance |
| Azjol-Nerub | Anub'arak, at The Gatewatcher's Bridge |
| Ahn'kahet: The Old Kingdom | Herald Volazj, in the last room |
| Drak'Tharon Keep | The Prophet's Dais |
| The Violet Hold | Cyanigosa, at The Arakkoa Cell |
| Gundrak | Eck's Pool |
| Halls of Stone | The Tribunal of Ages |
| Halls of Lightning | The Terrestrial Watchtower |
| The Culling of Stratholme | Mal'Ganis, at Crusaders' Square |
| Trial of the Champion | The Highlord's Stand |
| The Forge of Souls | Devourer of Souls, at The Soul Grinder |
| Pit of Saron | The Slavers' Gate |
| Halls of Reflection | Frostmourne's Hall |
| Icecrown Citadel | The Lich King, at The Frozen Throne |
| Trial of the Crusader | Anub'arak, in the last room |
| The Obsidian Sanctum | Sartharion, at The Hatching Shelf |
| The Eye of Eternity | Malygos, in the last room |
| Vault of Archavon | Archavon the Stone Watcher, in the last room |
| The Ruby Sanctum | Halion, in the last room |
| Ulduar | Yogg-Saron, in the last room |
| Hellfire Ramparts | Vazruden the Herald, in the last room |
| The Blood Furnace | Keli'dan the Breaker, at The Maker's Cells |
| The Shattered Halls | Warchief Kargath Bladefist, at Hall of the Blades |
| The Slave Pens | Quagmirran, in the last room |
| The Underbog | The Lurking Ground |
| The Steamvault | The Distillery |
| Mana-Tombs | Hall of Twilight |
| Auchenai Crypts | Exarch Maladaar, at The Phasing Hall |
| Sethekk Halls | Talon King Ikiss, at Halls of Mourning |
| Shadow Labyrinth | Murmur, in the last room |
| The Mechanar | The Gear Works |
| The Botanica | The Arboretum |
| The Arcatraz | Containment Core |
| Old Hillsbrad Foothills | Durnholde Keep |
| The Black Morass | The Dark Portal |
| Magisters' Terrace | Grand Magister's Asylum |
| Karazhan | The Opera Hall |
| Gruul's Lair | Gruul the Dragonkiller, at The Dragon's Spire |
| Magtheridon's Lair | Magtheridon, at The Warding Cubes |
| Serpentshrine Cavern | Lady Vashj, at The Tidelord's Hall |
| Tempest Keep | Kael'thas Sunstrider, at Tempest Bridge |
| Hyjal Summit | Archimonde, at Nordrassil |
| The Black Temple | Illidan Stormrage, at Temple Summit |
| Zul'Aman | The Amani Gates |
| Sunwell Plateau | Kil'jaeden, at The Sunwell |
| Naxxramas | Kel'Thuzad, at Kel'Thuzad's Chamber |
| Molten Core | Ragnaros, in the last room |
| Blackwing Lair | Nefarian, in the last room |
| Onyxia's Lair | Onyxia, in the last room |
| Zul'Gurub | Hakkar, at Altar of the Blood God |
| Ruins of Ahn'Qiraj | Ossirian the Unscarred, in the last room |
| Temple of Ahn'Qiraj | C'Thun, in the last room |

## Cities

| City | Its sight |
|---|---|
| Dalaran | the Violet Citadel |
| Darnassus | the Temple of the Moon |
| The Exodar | O'ros among his crystals |
| Ironforge | the Great Forge |
| Stormwind | the Valley of Heroes: the knight before the gate, in the middle (Steve 2026-12-31: "The center should be on the main statue in the center") |
| Orgrimmar | its tower houses under the red cliffs |
| Shattrath | the Terrace of Light |
| Silvermoon City | Sunfury Spire |
| Thunder Bluff | the great totem |
| Undercity | the throne |
