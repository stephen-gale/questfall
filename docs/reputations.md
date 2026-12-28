# Reputations

In the game since 2026-12-24 (taken out for a few minutes on 2026-12-26, then Steve: "Actually add them back in. I didn't realise how they were accumulated"). `REPUTATION.on = false` in `src/engine/tuning.ts`
takes all of it out: nothing is then earned or shown, nor its achievements and titles, and points already earned are kept. The rules and numbers: `docs/mechanics.md`, Reputations.

- **The factions and their places:** `REPS` in `src/engine/reputation.ts`. `repAt(zone, side)` says whose a place is, `standingWith(recent, id)` how
  well they think of you. **A new zone, dungeon or raid needs a faction there**: `reputation.test.ts` fails without one.
- **Sides** (Steve 2026-12-28: "Alliance shouldn't get reputation with Orgrimmar"): `side` on a faction makes it one side's alone, and nobody earns anything with the other's. A place both sides go to is a different faction's to each: a side's own come before those both know (`whose`).
  A zone a side has no quests in, and the dungeon in the other's capital, is no one's to it. Which of its own a side gets where WoW's faction was the other's is ours: the Alliance has Darnassus in Stonetalon, Thousand Needles, Feralas, Wailing Caverns and Razorfen Kraul, and Stormwind in the Swamp of Sorrows, Shadowfang Keep, the Scarlet Monastery and Razorfen Downs; the Horde has the Sons of Hodir in the titans' halls. What was earned with the other side's before went to these (`NOW_WITH`).
- **Crests** (repainted 2026-12-26, Steve: "Improve faction icons in reputation panel"): `public/crests/<id>.webp`, an emblem in raised metal, bone or crystal on a hanging banner in the colours of the
  WoW faction's tabard, or of its people where it has none. `python3 scripts/crests.py <clone of game-icons/icons> [name ...]` paints them (`OUT=<dir>` to look first; 42 px too, their size in the list).
  A new faction needs its row in `CRESTS` there; `icons.test.ts` fails without its picture.
- **What's shown:** `src/ui/reputation.ts`, and `reputationScreen` in `main.ts` (Character, Reputation).

## The factions

WoW's own. Which zones and dungeons are whose follows who gives the quests or whose reputation the dungeon earns in WoW. Where WoW gives none, it's the
nearest neighbour's, and ours: Blackrock's spires, Blackwing Lair, Onyxia's Lair and the Sunken Temple to Stormwind, the nerubian and frozen halls to the Ebon Blade,
the titans' halls to the Explorers (the Sons of Hodir for the Horde), the Culling to the Timekeepers. Zul'Aman is no one's.

| Faction | WoW's | Crest, from the back (cloth) | Its places | To the Horde |
|---|---|---|---|---|
| Stormwind | Stormwind | gold lion (#1b3a9c) | Elwynn Forest, Westfall, Redridge Mountains, Duskwood, Hillsbrad Foothills, Dustwallow Marsh, Swamp of Sorrows, Blasted Lands, Burning Steppes, The Deadmines, Shadowfang Keep, The Stockade, Scarlet Monastery Graveyard, Scarlet Monastery Library, Scarlet Monastery Armory, Scarlet Monastery Cathedral, Razorfen Downs, The Temple of Atal'Hakkar, Lower Blackrock Spire, Upper Blackrock Spire, Onyxia's Lair, Blackwing Lair | none: the Alliance's own |
| Ironforge | Ironforge | wood disc, silver peaks, gold ring (#b4481a) | Dun Morogh, Loch Modan, Wetlands, Uldaman | none: the Alliance's own |
| Gnomeregan Exiles | Gnomeregan Exiles | copper gear hammer (#4a2f86) | Gnomeregan | none: the Alliance's own |
| Darnassus | Darnassus | silver beech, silver crescent (#4c2c86) | Teldrassil, Darkshore, Ashenvale, Stonetalon Mountains, Desolace, Thousand Needles, Feralas, Azshara, Wailing Caverns, Blackfathom Deeps, Razorfen Kraul | none: the Alliance's own |
| Orgrimmar | Orgrimmar | iron battered axe, bone orc head (#a01c12) | none: the Horde's own | Durotar, The Barrens, Stonetalon Mountains, Ashenvale, Badlands, Dustwallow Marsh, Swamp of Sorrows, Azshara, Burning Steppes, Ragefire Chasm, The Deadmines, Gnomeregan, Uldaman, The Temple of Atal'Hakkar, Lower Blackrock Spire, Upper Blackrock Spire, Onyxia's Lair, Blackwing Lair |
| Thunder Bluff | Thunder Bluff | bone disc, wood bull (#9c5a2a) | none: the Horde's own | Mulgore, Thousand Needles, Feralas, Wailing Caverns, Blackfathom Deeps, Razorfen Kraul, Razorfen Downs |
| Undercity | Undercity | bone cracked mask (#38217a) | none: the Horde's own | Tirisfal Glades, Silverpine Forest, Hillsbrad Foothills, Shadowfang Keep, Scarlet Monastery Graveyard, Scarlet Monastery Library, Scarlet Monastery Armory, Scarlet Monastery Cathedral |
| The League of Arathor | The League of Arathor | stone dolmen (#c08a10) | Arathi Highlands | none: the Alliance's own |
| Stormpike Guard | Stormpike Guard | silver ring, gold crossed axes (#8e1524) | Alterac Mountains | none: the Alliance's own |
| Wildhammer Clan | Wildhammer Clan | gold griffin symbol (#2c4e22) | The Hinterlands | none: the Alliance's own |
| Steamwheedle Cartel | Steamwheedle Cartel (Booty Bay, Gadgetzan, Ratchet, Everlook) | gold cog, iron disc, green goblin head (#6a5418) | Stranglethorn Vale, Tanaris, Un'Goro Crater, Winterspring, Zul'Farrak | Tanaris, Un'Goro Crater, Winterspring, Zul'Farrak |
| Timbermaw Hold | Timbermaw Hold | bone feather, fur bear face, arcane gem (#4a5a22) | Felwood | the same |
| Thorium Brotherhood | Thorium Brotherhood | fire flame, iron anvil (#40241e) | Searing Gorge, Blackrock Depths | the same |
| Argent Dawn | Argent Dawn | silver barbed sun, silver polar star, gold disc (#16283c) | Western Plaguelands, Eastern Plaguelands, Scholomance, Stratholme Main Gate, Stratholme Service Entrance, Naxxramas | the same |
| Cenarion Circle | Cenarion Circle | silver crescent, green linden leaf (#1c5a3a) | Moonglade, Silithus, Maraudon, Ruins of Ahn'Qiraj | the same |
| Shen'dralar | Shen'dralar | arcane polar star, bone open book (#4e2478) | Dire Maul East, Dire Maul West, Dire Maul North | the same |
| Hydraxian Waterlords | Hydraxian Waterlords | ice disc, sky big wave (#123c86) | Molten Core | the same |
| Zandalar Tribe | Zandalar Tribe | red feather, gold totem mask (#1a5e48) | Zul'Gurub | the same |
| Brood of Nozdormu | Brood of Nozdormu | copper batwing, gold sands of time (#6a430e) | Temple of Ahn'Qiraj | the same |
| The Violet Eye | The Violet Eye | silver white tower, gold eye, arcane iris (#6c1a86) | Deadwind Pass, Karazhan | the same |
| Honor Hold | Honor Hold | gold broadsword, silver locked fortress (#34508e) | Hellfire Peninsula, Hellfire Ramparts, The Blood Furnace, The Shattered Halls, Magtheridon's Lair | none: the Alliance's own |
| Cenarion Expedition | Cenarion Expedition | green laurels, bone stag head (#5e4316) | Zangarmarsh, The Slave Pens, The Steamvault, Serpentshrine Cavern | the same |
| Sporeggar | Sporeggar | teal mushroom gills, sky spotted mushroom (#273a7e) | The Underbog | the same |
| Lower City | Lower City | gold sunrise, bone village (#7c1c3e) | Terokkar Forest, Auchenai Crypts, Sethekk Halls, Shadow Labyrinth | the same |
| The Consortium | The Consortium | silver ring, arcane crystal growth (#3c1656) | Netherstorm, Mana-Tombs | the same |
| Silvermoon City | Silvermoon City | gold condor (#a81616) | none: the Horde's own | Eversong Woods |
| Tranquillien | Tranquillien | silver crescent, gold feather (#44306e) | none: the Horde's own | Ghostlands |
| Exodar | Exodar | copper broken ring, arcane seed (#5a2496) | Azuremyst Isle, Bloodmyst Isle | none: the Alliance's own |
| Kurenai | Kurenai | violet linked rings, ice gem (#667036) | Nagrand | none: the Alliance's own |
| Ogri'la | Ogri'la | fel crystal growth, copper ogre (#23462e) | Blade's Edge Mountains, Gruul's Lair | the same |
| The Sha'tar | The Sha'tar | gold barbed sun, light crystal cluster (#5c2678) | The Mechanar, The Botanica, The Arcatraz, Tempest Keep | the same |
| Keepers of Time | Keepers of Time | gold ring, gold dragon head (#8e5410) | Old Hillsbrad Foothills, The Black Morass, The Culling of Stratholme | the same |
| The Scale of the Sands | The Scale of the Sands | gold ouroboros, light sands of time (#76521a) | Hyjal Summit | the same |
| Sha'tari Skyguard (beside another's) | Sha'tari Skyguard | teal manta ray, gold winged emblem (#8a3a14) | Terokkar Forest, Blade's Edge Mountains | the same |
| Wintersaber Trainers (beside another's) | Wintersaber Trainers | ice snowflake, silver saber-toothed cat (#24565e) | Winterspring | none: the Alliance's own |
| Netherwing | Netherwing | violet spiked dragon head (#1a3052) | Shadowmoon Valley | the same |
| Ashtongue Deathsworn | Ashtongue Deathsworn | iron ring, sky cultist (#1c3632) | The Black Temple | the same |
| Shattered Sun Offensive | Shattered Sun Offensive | silver winged shield, light sun (#2a2630) | Magisters' Terrace, Sunwell Plateau | the same |
| Valiance Expedition | Valiance Expedition | gold caravel (#1c4080) | Borean Tundra, Howling Fjord, Grizzly Hills, Wintergrasp, Utgarde Keep, Utgarde Pinnacle, Vault of Archavon | none: the Alliance's own |
| Explorers' League | Explorers' League | iron war pick, wood disc, gold compass (#5a3420) | Halls of Stone, Halls of Lightning, Ulduar | none: the Alliance's own |
| The Wyrmrest Accord | The Wyrmrest Accord | gold steelwing, bone white tower (#8a1818) | Dragonblight, The Oculus, The Obsidian Sanctum, The Eye of Eternity, The Ruby Sanctum | the same |
| Kirin Tor | Kirin Tor | gold polar star, violet disc, silver eye, arcane iris (#5c2a94) | Crystalsong Forest, The Nexus, The Violet Hold | the same |
| Argent Crusade | Argent Crusade | gold barbed sun, silver polar star, light disc (#8c94a8) | Zul'Drak, Drak'Tharon Keep, Gundrak, Trial of the Champion, Trial of the Crusader | the same |
| The Oracles | The Oracles | green frog, light disc (#225a56) | Sholazar Basin | the same |
| The Sons of Hodir | The Sons of Hodir | ice snowflake, silver horned helm (#24507a) | The Storm Peaks | The Storm Peaks, Halls of Stone, Halls of Lightning, Ulduar |
| Knights of the Ebon Blade | Knights of the Ebon Blade | ice rune sword, bone crowned skull (#1e1c30) | Plaguelands: The Scarlet Enclave, Icecrown, Azjol-Nerub, Ahn'kahet: The Old Kingdom, The Forge of Souls, Pit of Saron, Halls of Reflection | the same |
| The Ashen Verdict | The Ashen Verdict | silver broadsword, ice polar star (#262e46) | Icecrown Citadel | the same |
| Darkspear Trolls | Darkspear Trolls | bone tribal shield (#146058) | none: the Horde's own | Stranglethorn Vale, The Hinterlands, Desolace |
| The Defilers | The Defilers | bone crossed bones, fel chewed skull (#56661a) | none: the Horde's own | Arathi Highlands |
| Frostwolf Clan | Frostwolf Clan | ice snowflake, silver wolf head (#1f529c) | none: the Horde's own | Alterac Mountains |
| Thrallmar | Thrallmar | fire flame, iron bull horns (#26242a) | none: the Horde's own | Hellfire Peninsula, Hellfire Ramparts, The Blood Furnace, The Shattered Halls, Magtheridon's Lair |
| The Mag'har | The Mag'har | bone desert skull (#7e2018) | none: the Horde's own | Nagrand |
| Warsong Offensive | Warsong Offensive | silver battered axe (#74140f) | none: the Horde's own | Borean Tundra, Howling Fjord, Grizzly Hills, Wintergrasp, Utgarde Keep, Utgarde Pinnacle, Vault of Archavon |

## Left out

- Those you must choose between in WoW (the Aldor or the Scryers, the Oracles or the Frenzyheart), as choosing shuts something off. The Oracles are in alone.
- Those WoW earns by one long chore: Ravenholdt, the Kalu'ak. (The Wintersaber Trainers and the Sha'tari Skyguard are in since 2026-12-28, for their mounts.)
- Enemies' (the Bloodsail Buccaneers, the Syndicate), the Silver Covenant.
- The four goblin towns are one company, and battlegrounds' factions are earned in the lands they're fought over.

## If it grows

Reputation mounts came on 2026-12-28 (Steve: "Yes, mounts only"; `docs/mechanics.md`, Mounts). Not built: a quartermaster's stock, tabards to wear, recipes sold for standing, and points for quests done before it was on. A purse, a rare and two epics came with the standings as first built; Steve took them out. The titles, taken out with them, came back on 2026-12-25 at his ask, with the other titles (`src/ui/titles.ts`).
