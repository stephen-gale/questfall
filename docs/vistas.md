# The loading screens' pictures

Steve, 2026-12-28, of Redridge's (a waterfall whose water came out of nowhere): "I don't think this is the most iconic landmark in redridge either. Ensure the loading screen is the most iconic location so players will recognise it even without the zone name".

**The rule:** each picture is of the sight a WoW player knows the place by, big enough to tell at a glance on a phone, with the ground, trees and sky the place is known for round it. It isn't whatever happened to look well.
- Where two places share a sight, only one has it: the Dark Portal is the Blasted Lands' (and The Black Morass's own), so Hellfire Peninsula has Hellfire Citadel; Shattrath's dome is the city's, so Terokkar Forest has Auchindoun; the Black Temple is the raid's, so Shadowmoon Valley has the Hand of Gul'dan.
- A town is the sight where players remember the town (Booty Bay, Gadgetzan, The Crossroads, Everlook).
- A dungeon's or raid's is its boss, where he's what a player remembers (Ragnaros, Onyxia, C'Thun, Illidan), else its best-known room or set piece: VanCleef's ship, the stair at Zul'Farrak, Karazhan's opera. A zone's may be its creatures: Stonetalon's spiders (Steve 2026-12-29: "more iconic than the hut").
- **It fills the picture** (Steve 2026-12-29, of Stormwind's: "mostly sky with the statues looking small"): `take` finds its top and foot and closes in on it by itself (`vistas_frame.py`); where that goes wrong (a rise in front, a sight with wings) give it its own `lens`.
- Nothing stands in the way, nobody's back fills it, no quest mark or lit building shows.

**How one's chosen and taken:** `scripts/vistas.cjs`: `try` pictures every view of a place by name, `look` a few framings side by side, `take` the one in `scripts/vistas.json`. Look at each one taken. Anything outdoors that the Horde alone may enter, and the Horde's towns in the Barrens and the like, want `SIDE=horde`.

## Zones

| Zone | Its sight |
|---|---|
| Elwynn Forest | Northshire Abbey |
| Duskwood | Darkshire, its town hall's clock tower |
| Westfall | Sentinel Hill's tower |
| Redridge Mountains | Everstill Bridge, Lakeshire's clock tower behind it |
| Dun Morogh | Gates of Ironforge |
| Loch Modan | Stonewrought Dam |
| Wetlands | the ship at Menethil Harbor's wharf |
| Arathi Highlands | Stromgarde Keep |
| Hillsbrad Foothills | Southshore |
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
| Stranglethorn Vale | Booty Bay |
| Teldrassil | Shadowglen |
| Darkshore | The Master's Glaive |
| Ashenvale | Astranaar |
| Stonetalon Mountains | Sishir Canyon, its webs and giant spiders |
| The Barrens | The Crossroads |
| Durotar | Orgrimmar |
| Mulgore | Thunder Bluff |
| Thousand Needles | The Great Lift |
| Desolace | Kodo Graveyard |
| Feralas | The Twin Colossals |
| Dustwallow Marsh | Theramore |
| Tanaris | Gadgetzan |
| Un'Goro Crater | Fire Plume Ridge |
| Silithus | The Scarab Wall |
| Azshara | Ruins of Eldarath |
| Felwood | Timbermaw Hold |
| Winterspring | Everlook |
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
| Shadowfang Keep | The Courtyard |
| Blackfathom Deeps | Moonshrine Ruins |
| The Stockade | The Riot Cells |
| Gnomeregan | Thermaplugg's Platform |
| Razorfen Kraul | The Bramble Gate |
| Scarlet Monastery Graveyard | The Honor's Tomb |
| Scarlet Monastery Library | The Athenaeum |
| Scarlet Monastery Armory | Herod's Ring |
| Scarlet Monastery Cathedral | The Crimson Cathedral |
| Razorfen Downs | The Spiral of Thorns |
| Uldaman | Ironaya's Chamber |
| Zul'Farrak | The Prisoners' Stair |
| Maraudon | Earthsong Falls |
| The Temple of Atal'Hakkar | The Hall of Serpents |
| Blackrock Depths | The Imperial Seat |
| Lower Blackrock Spire | Overlord's Seat |
| Upper Blackrock Spire | Drakkisath's Hall |
| Dire Maul East | The Warpwood Quarter |
| Dire Maul West | The Prison of Immol'thor |
| Dire Maul North | King Gordok's Seat |
| Scholomance | Gandling's Study |
| Stratholme Main Gate | The Burnt Street |
| Stratholme Service Entrance | Nerub'enkan's Ziggurat |
| Utgarde Keep | The Furnace of Hate |
| Utgarde Pinnacle | Ymiron's Seat |
| The Nexus | The Axis of Alignment |
| The Oculus | The Ring of Variance |
| Azjol-Nerub | The Gatewatcher's Bridge |
| Ahn'kahet: The Old Kingdom | The Herald's Hall |
| Drak'Tharon Keep | The Prophet's Dais |
| The Violet Hold | The Arakkoa Cell |
| Gundrak | Eck's Pool |
| Halls of Stone | The Tribunal of Ages |
| Halls of Lightning | The Terrestrial Watchtower |
| The Culling of Stratholme | Crusaders' Square |
| Trial of the Champion | The Highlord's Stand |
| The Forge of Souls | The Soul Grinder |
| Pit of Saron | The Slavers' Gate |
| Halls of Reflection | Frostmourne's Hall |
| Icecrown Citadel | The Frozen Throne |
| Trial of the Crusader | The Gates of Light and Dark |
| The Obsidian Sanctum | The Hatching Shelf |
| The Eye of Eternity | The Rune Disc |
| Vault of Archavon | The Door Wardens |
| The Ruby Sanctum | Saviana's Pool |
| Ulduar | The Celestial Planetarium |
| Hellfire Ramparts | The Rampart Yard |
| The Blood Furnace | The Maker's Cells |
| The Shattered Halls | Hall of the Blades |
| The Slave Pens | The Lower Works |
| The Underbog | The Lurking Ground |
| The Steamvault | The Distillery |
| Mana-Tombs | Hall of Twilight |
| Auchenai Crypts | The Phasing Hall |
| Sethekk Halls | Halls of Mourning |
| Shadow Labyrinth | Sanctum of Shadows |
| The Mechanar | The Gear Works |
| The Botanica | The Arboretum |
| The Arcatraz | Containment Core |
| Old Hillsbrad Foothills | Durnholde Keep |
| The Black Morass | The Dark Portal |
| Magisters' Terrace | Grand Magister's Asylum |
| Karazhan | The Opera Hall |
| Gruul's Lair | The Dragon's Spire |
| Magtheridon's Lair | The Warding Cubes |
| Serpentshrine Cavern | The Tidelord's Hall |
| Tempest Keep | Tempest Bridge |
| Hyjal Summit | Nordrassil |
| The Black Temple | Temple Summit |
| Zul'Aman | The Amani Gates |
| Sunwell Plateau | The Sunwell |
| Naxxramas | Kel'Thuzad's Chamber |
| Molten Core | Ragnaros's Lair |
| Blackwing Lair | Nefarian's Terrace |
| Onyxia's Lair | The Warders' Tunnel |
| Zul'Gurub | Altar of the Blood God |
| Ruins of Ahn'Qiraj | Scarab Terrace |
| Temple of Ahn'Qiraj | Skeram's Temple |

## Cities

| City | Its sight |
|---|---|
| Dalaran | the Violet Citadel |
| Darnassus | the Temple of the Moon |
| The Exodar | O'ros among his crystals |
| Ironforge | the Great Forge |
| Stormwind | the Valley of Heroes: two of its statues, the gate behind |
| Orgrimmar | its tower houses under the red cliffs |
| Shattrath | the Terrace of Light |
| Silvermoon City | Sunfury Spire |
| Thunder Bluff | the great totem |
| Undercity | the throne |
