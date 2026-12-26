# Reputations

**Out of the game for now** (Steve 2026-12-26: "remove reputations for now from the game"); in it from 2026-12-24 till then. `REPUTATION.on = true` in `src/engine/tuning.ts`
brings all of it back, with the points already earned. Until then nothing is earned or shown, nor its achievements and titles. The rules and numbers: `docs/mechanics.md`, Reputations.

- **The factions and their places:** `REPS` in `src/engine/reputation.ts`. `repAt(zone, side)` says whose a place is, `standingWith(recent, id)` how
  well they think of you. **A new zone, dungeon or raid needs a faction there**: `reputation.test.ts` fails without one.
- **The Horde:** where each side has its own town in a land, the land is a different faction's to each (`HORDE_LANDS`, and the last six rows).
- **Crests:** a game-icons.net emblem on a cloth, in the colours of the WoW faction's tabard, or of its people where it has none:
  `python3 scripts/crests.py <clone of game-icons/icons>` makes `src/ui/crests.ts`. A new faction needs its row there.
- **What's shown:** `src/ui/reputation.ts`, and `reputationScreen` in `main.ts` (Character, Reputation).

## The factions

WoW's own. Which zones and dungeons are whose follows who gives the quests or whose reputation the dungeon earns in WoW. Where WoW gives none, it's the
nearest neighbour's, and ours: Blackrock's spires, Blackwing Lair, Onyxia's Lair and the Sunken Temple to Stormwind, the nerubian and frozen halls to the Ebon Blade,
the titans' halls to the Explorers, the Culling to the Timekeepers. Zul'Aman is no one's.

| Faction | WoW's | Crest (cloth, emblem) | Its places | To the Horde |
|---|---|---|---|---|
| Stormwind | Stormwind | lion (#1d2a86, #f0c84a) | Elwynn Forest, Westfall, Redridge Mountains, Duskwood, Hillsbrad Foothills, Dustwallow Marsh, Blasted Lands, Burning Steppes, The Deadmines, The Stockade, The Temple of Atal'Hakkar, Lower Blackrock Spire, Upper Blackrock Spire, Onyxia's Lair, Blackwing Lair | Elwynn Forest, Westfall, Redridge Mountains, Duskwood |
| Ironforge | Ironforge | warhammer (#a8441c, #e8d8b8) | Dun Morogh, Loch Modan, Wetlands, Uldaman | Dun Morogh, Loch Modan, Wetlands |
| Gnomeregan Exiles | Gnomeregan Exiles | gears (#3a2a6e, #c89a5a) | Gnomeregan | none: the Alliance's own |
| Darnassus | Darnassus | oak (#43325c, #dcd6e6) | Teldrassil, Darkshore, Ashenvale, Desolace, Azshara, Blackfathom Deeps | Teldrassil, Darkshore |
| Orgrimmar | Orgrimmar | orc head (#a02a14, #1c1210) | Durotar, The Barrens, Stonetalon Mountains, Badlands, Swamp of Sorrows, Ragefire Chasm | Dustwallow Marsh, Blasted Lands, Burning Steppes, The Deadmines, The Stockade, The Temple of Atal'Hakkar, Lower Blackrock Spire, Upper Blackrock Spire, Onyxia's Lair, Blackwing Lair, Uldaman, Gnomeregan, Ashenvale, Azshara, Durotar, The Barrens, Stonetalon Mountains, Badlands, Swamp of Sorrows, Ragefire Chasm |
| Thunder Bluff | Thunder Bluff | bull (#a86a3c, #f0dcb8) | Mulgore, Thousand Needles, Feralas, Wailing Caverns, Razorfen Kraul, Razorfen Downs | Blackfathom Deeps, Mulgore, Thousand Needles, Feralas, Wailing Caverns, Razorfen Kraul, Razorfen Downs |
| Undercity | Undercity | cracked mask (#2c3a9a, #e8e6f2) | Tirisfal Glades, Silverpine Forest, Shadowfang Keep, Scarlet Monastery Graveyard, Scarlet Monastery Library, Scarlet Monastery Armory, Scarlet Monastery Cathedral | Hillsbrad Foothills, Tirisfal Glades, Silverpine Forest, Shadowfang Keep, Scarlet Monastery Graveyard, Scarlet Monastery Library, Scarlet Monastery Armory, Scarlet Monastery Cathedral |
| The League of Arathor | The League of Arathor | dolmen (#d8a81c, #fff3c0) | Arathi Highlands | none: the Alliance's own |
| Stormpike Guard | Stormpike Guard | crossed axes (#8e1524, #f0b83c) | Alterac Mountains | none: the Alliance's own |
| Wildhammer Clan | Wildhammer Clan | griffin symbol (#24391f, #c8904a) | The Hinterlands | none: the Alliance's own |
| Steamwheedle Cartel | Steamwheedle Cartel (Booty Bay, Gadgetzan, Ratchet, Everlook) | goblin head (#5a4a1c, #8fd8c8) | Stranglethorn Vale, Tanaris, Un'Goro Crater, Winterspring, Zul'Farrak | Tanaris, Un'Goro Crater, Winterspring, Zul'Farrak |
| Timbermaw Hold | Timbermaw Hold | bear face (#3a4a1e, #d8c08a) | Felwood | the same |
| Thorium Brotherhood | Thorium Brotherhood | anvil (#3c2420, #f08a3c) | Searing Gorge, Blackrock Depths | the same |
| Argent Dawn | Argent Dawn | sun (#101a26, #f2efe6) | Western Plaguelands, Eastern Plaguelands, Scholomance, Stratholme Main Gate, Stratholme Service Entrance, Naxxramas | the same |
| Cenarion Circle | Cenarion Circle | moon (#1e4a36, #cfe8ff) | Moonglade, Silithus, Maraudon, Ruins of Ahn'Qiraj | the same |
| Shen'dralar | Shen'dralar | book cover (#46246e, #f0a83c) | Dire Maul East, Dire Maul West, Dire Maul North | the same |
| Hydraxian Waterlords | Hydraxian Waterlords | big wave (#12408e, #8ad0ff) | Molten Core | the same |
| Zandalar Tribe | Zandalar Tribe | troll (#1a5a4a, #f0c04a) | Zul'Gurub | the same |
| Brood of Nozdormu | Brood of Nozdormu | hourglass (#5a3a10, #f4c860) | Temple of Ahn'Qiraj | the same |
| The Violet Eye | The Violet Eye | eye of horus (#8a1c8a, #ffd8ff) | Deadwind Pass, Karazhan | the same |
| Honor Hold | Honor Hold | war pick (#4a5a8a, #ffc040) | Hellfire Peninsula, Hellfire Ramparts, The Blood Furnace, The Shattered Halls, Magtheridon's Lair | none: the Alliance's own |
| Cenarion Expedition | Cenarion Expedition | stag head (#5a3e14, #b8e08a) | Zangarmarsh, The Slave Pens, The Steamvault, Serpentshrine Cavern | the same |
| Sporeggar | Sporeggar | mushroom gills (#2c3a84, #5af0a8) | The Underbog | the same |
| Lower City | Lower City | village (#7a1a3c, #e0bc84) | Terokkar Forest, Auchenai Crypts, Sethekk Halls, Shadow Labyrinth | the same |
| The Consortium | The Consortium | gems (#3a1450, #f08af0) | Netherstorm, Mana-Tombs | the same |
| Silvermoon City | Silvermoon City | eagle (#a81c1c, #f0b83c) | none: the Horde's own | Eversong Woods |
| Tranquillien | Tranquillien | feather (#3a2a5e, #d8b85a) | none: the Horde's own | Ghostlands |
| Exodar | Exodar | draenei ring (#4a2080, #c08a4c) | Azuremyst Isle, Bloodmyst Isle | the same |
| Kurenai | Kurenai | linked rings (#6e7a3a, #5a1c3e) | Nagrand | none: the Alliance's own |
| Ogri'la | Ogri'la | ogre (#1f3626, #c0a868) | Blade's Edge Mountains, Gruul's Lair | the same |
| The Sha'tar | The Sha'tar | sun radiations (#5a2470, #ffd0f4) | The Mechanar, The Botanica, The Arcatraz, Tempest Keep | the same |
| Keepers of Time | Keepers of Time | dragon head (#8a4e10, #f4e6c0) | Old Hillsbrad Foothills, The Black Morass, The Culling of Stratholme | the same |
| The Scale of the Sands | The Scale of the Sands | scales (#7a5a20, #ffe9a8) | Hyjal Summit | the same |
| Netherwing | Netherwing | feathered wing (#16304a, #7af0d8) | Shadowmoon Valley | the same |
| Ashtongue Deathsworn | Ashtongue Deathsworn | cultist (#1c2e2a, #6af0d0) | The Black Temple | the same |
| Shattered Sun Offensive | Shattered Sun Offensive | winged shield (#26262c, #f4bc3c) | Magisters' Terrace, Sunwell Plateau | the same |
| Valiance Expedition | Valiance Expedition | caravel (#1c3a72, #f0d078) | Borean Tundra, Howling Fjord, Grizzly Hills, Wintergrasp, Utgarde Keep, Utgarde Pinnacle, Vault of Archavon | none: the Alliance's own |
| Explorers' League | Explorers' League | compass (#4a2c1c, #e0b070) | Halls of Stone, Halls of Lightning, Ulduar | the same |
| The Wyrmrest Accord | The Wyrmrest Accord | white tower (#8a1414, #f4b83c) | Dragonblight, The Oculus, The Obsidian Sanctum, The Eye of Eternity, The Ruby Sanctum | the same |
| Kirin Tor | Kirin Tor | crystal eye (#5a2a8a, #f0d89a) | Crystalsong Forest, The Nexus, The Violet Hold | the same |
| Argent Crusade | Argent Crusade | sunbeams (#8a90a8, #fff0c8) | Zul'Drak, Drak'Tharon Keep, Gundrak, Trial of the Champion, Trial of the Crusader | the same |
| The Oracles | The Oracles | frog (#2a5a5a, #d0f09a) | Sholazar Basin | the same |
| The Sons of Hodir | The Sons of Hodir | ice golem (#2a5070, #e0f4ff) | The Storm Peaks | the same |
| Knights of the Ebon Blade | Knights of the Ebon Blade | rune sword (#2a2230, #7a8aff) | Plaguelands: The Scarlet Enclave (Death Knights), Icecrown, Azjol-Nerub, Ahn'kahet, The Forge of Souls, Pit of Saron, Halls of Reflection | the same |
| The Ashen Verdict | The Ashen Verdict | crossed swords (#22283a, #a8d8ff) | Icecrown Citadel | the same |
| Darkspear Trolls | Darkspear Trolls | totem mask (#1c5250, #e8d8c0) | none: the Horde's own | Desolace, The Hinterlands, Stranglethorn Vale |
| The Defilers | The Defilers | chewed skull (#5a6a10, #f0ffc8) | none: the Horde's own | Arathi Highlands |
| Frostwolf Clan | Frostwolf Clan | wolf head (#1c4a9a, #e8f4ff) | none: the Horde's own | Alterac Mountains |
| Thrallmar | Thrallmar | flame (#34343a, #f05a1c) | none: the Horde's own | Hellfire Peninsula, Hellfire Ramparts, The Blood Furnace, The Shattered Halls, Magtheridon's Lair |
| The Mag'har | The Mag'har | bull horns (#7a1c18, #e0c8a0) | none: the Horde's own | Nagrand |
| Warsong Offensive | Warsong Offensive | battered axe (#6a1412, #f4e8cc) | none: the Horde's own | Borean Tundra, Howling Fjord, Grizzly Hills, Wintergrasp, Utgarde Keep, Utgarde Pinnacle, Vault of Archavon |

## Left out

- Those you must choose between in WoW (the Aldor or the Scryers, the Oracles or the Frenzyheart), as choosing shuts something off. The Oracles are in alone.
- Those WoW earns by one long chore: Wintersaber Trainers, Ravenholdt, the Sha'tari Skyguard, the Kalu'ak.
- Enemies' (the Bloodsail Buccaneers, the Syndicate), the Silver Covenant.
- The four goblin towns are one company, and battlegrounds' factions are earned in the lands they're fought over.

## If it grows

Not built: a quartermaster's stock, tabards to wear, reputation mounts, recipes sold for standing, and points for quests done before it was on. A purse, a rare and two epics came with the standings as first built; Steve took them out. The titles, taken out with them, came back on 2026-12-25 at his ask, with the other titles (`src/ui/titles.ts`).
