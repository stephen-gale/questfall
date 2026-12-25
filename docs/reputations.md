# Reputations

In the game since 2026-12-24 (Steve: "Switch on but remove the rewards except achievements"). `REPUTATION.on = false` in `src/engine/tuning.ts`
takes all of it out again: nothing is then earned or shown, and points already earned are kept. The rules and numbers: `docs/mechanics.md`, Reputations.

- **The factions and their places:** `REPS` in `src/engine/reputation.ts`. `repAt(zone, side)` says whose a place is, `standingWith(recent, id)` how
  well they think of you. **A new zone, dungeon or raid needs a faction there**: `reputation.test.ts` fails without one.
- **The Blood Pact:** where each side has its own town in a land, the land is a different faction's to each (`HORDE_LANDS`, and the last six rows).
- **Crests:** a game-icons.net emblem on a cloth, in the colours of the WoW faction's tabard, or of its people where it has none:
  `python3 scripts/crests.py <clone of game-icons/icons>` makes `src/ui/crests.ts`. A new faction needs its row there.
- **What's shown:** `src/ui/reputation.ts`, and `reputationScreen` in `main.ts` (Character, Reputation).

## The factions

WoW's own, by near names. Which zones and dungeons are whose follows who gives the quests or whose reputation the dungeon earns in WoW. Where WoW gives none, it's the
nearest neighbour's, and ours: Blackrock's spires, Blackwings' Lair, Onyxea's Lair and the Sunken Temple to Kingsreach, the nerubian and frozen halls to the Ebon Blade,
the titans' halls to the Explorers, the Culling to the Timekeepers. Zul'Aman is no one's.

| Faction | WoW's | Crest (cloth, emblem) | Its places | To the Blood Pact |
|---|---|---|---|---|
| Kingsreach | Stormwind | lion (#1d2a86, #f0c84a) | Elwin Forest, Westfell, Redridge Hills, Duskwold, Hillsbrand Foothills, Dustwallow Mire, The Blasted Land, The Burning Steppe, The Dead Mines, The Stockades, The Sunken Temple, Lower Blackrock Spires, Upper Blackrock Spires, Onyxea's Lair, Blackwings' Lair | Elwin Forest, Westfell, Redridge Hills, Duskwold |
| Ironforge Hold | Ironforge | warhammer (#a8441c, #e8d8b8) | Dun Morrogh, Loch Modain, The Wetlands, Uldamon | Dun Morrogh, Loch Modain, The Wetlands |
| Gnomeragan Exiles | Gnomeregan Exiles | gears (#3a2a6e, #c89a5a) | Gnomeragan | none: the Commonwealth's own |
| Darnassas | Darnassus | oak (#43325c, #dcd6e6) | Teldrasil, Darkshores, Ashen Vale, Desolance, Azhara, Blackfathom Depths | Teldrasil, Darkshores |
| Orgrimar | Orgrimmar | orc head (#a02a14, #1c1210) | Durothar, The Barrens, Stonetalon Peaks, The Badlands, Swamp of Sorrow, Ragefire Cavern | Dustwallow Mire, The Blasted Land, The Burning Steppe, The Dead Mines, The Stockades, The Sunken Temple, Lower Blackrock Spires, Upper Blackrock Spires, Onyxea's Lair, Blackwings' Lair, Uldamon, Gnomeragan, Ashen Vale, Azhara, Durothar, The Barrens, Stonetalon Peaks, The Badlands, Swamp of Sorrow, Ragefire Cavern |
| Thunder Bluffs | Thunder Bluff | bull (#a86a3c, #f0dcb8) | Mullgore, The Thousand Needles, Ferallas, The Wailing Caves, Razorfen Krall, Razorfen Barrow | Blackfathom Depths, Mullgore, The Thousand Needles, Ferallas, The Wailing Caves, Razorfen Krall, Razorfen Barrow |
| The Under City | Undercity | cracked mask (#2c3a9a, #e8e6f2) | Tirisfell Glades, Silverpine Wood, Shadefang Keep, Scarlet Abbey Graveyard, Scarlet Abbey Library, Scarlet Abbey Armoury, Scarlet Abbey Cathedral | Hillsbrand Foothills, Tirisfell Glades, Silverpine Wood, Shadefang Keep, Scarlet Abbey Graveyard, Scarlet Abbey Library, Scarlet Abbey Armoury, Scarlet Abbey Cathedral |
| The League of Arathy | The League of Arathor | dolmen (#d8a81c, #fff3c0) | Arathy Highlands | none: the Commonwealth's own |
| Stormpike Guards | Stormpike Guard | crossed axes (#8e1524, #f0b83c) | Alterrac Mountains | none: the Commonwealth's own |
| The Wildhammers | Wildhammer Clan | griffin symbol (#24391f, #c8904a) | The Hinterland | none: the Commonwealth's own |
| Steamwheedle Company | Steamwheedle Cartel (Booty Bay, Gadgetzan, Ratchet, Everlook) | goblin head (#5a4a1c, #8fd8c8) | Stranglethorne Vale, Tannaris, Un'Gora Crater, Winterspring Vale, Zul'Farrag | Tannaris, Un'Gora Crater, Winterspring Vale, Zul'Farrag |
| Timbermaw Hollow | Timbermaw Hold | bear face (#3a4a1e, #d8c08a) | Fellwood | the same |
| Thorium Brotherhood | Thorium Brotherhood | anvil (#3c2420, #f08a3c) | The Searing Gorges, Blackrock Deeps | the same |
| Order of the Argent Dawn | Argent Dawn | sun (#101a26, #f2efe6) | West Plaguelands, East Plaguelands, Scholomanse, Strathholme Living Side, Strathholme Dead Side, Naxxramus | the same |
| Circle of Cenarios | Cenarion Circle | moon (#1e4a36, #cfe8ff) | The Moonglade, Sillithus, Maraudan, The Ruins of Ahn'Qirash | the same |
| Shen'dralarr | Shen'dralar | book cover (#46246e, #f0a83c) | Dire Mawl East, Dire Mawl West, Dire Mawl North | the same |
| The Hydraxian Lords | Hydraxian Waterlords | big wave (#12408e, #8ad0ff) | The Moulten Core | the same |
| The Zandalari Tribe | Zandalar Tribe | troll (#1a5a4a, #f0c04a) | Zul'Gurubb | the same |
| The Bronze Brood | Brood of Nozdormu | hourglass (#5a3a10, #f4c860) | The Temple of Ahn'Qirash | the same |
| The Violet Eyes | The Violet Eye | eye of horus (#8a1c8a, #ffd8ff) | Deadwinds Pass, Karazahn | the same |
| Honour Hold | Honor Hold | war pick (#4a5a8a, #ffc040) | Hellfire Peninsular, Hellfire Rampart, The Blood Furnaces, The Shattered Hall, Magtheridonn's Lair | none: the Commonwealth's own |
| The Cenarion Expeditioners | Cenarion Expedition | stag head (#5a3e14, #b8e08a) | Zangermarsh, The Slave Pen, The Steam Vault, Serpentshrine Caverns | the same |
| Sporeggarr | Sporeggar | mushroom gills (#2c3a84, #5af0a8) | The Underbogs | the same |
| Lower Shattrath | Lower City | village (#7a1a3c, #e0bc84) | Terokar Forest, The Auchenay Crypts, The Sethekk Hall, The Shadow Labyrinths | the same |
| The Ethereal Consortium | The Consortium | gems (#3a1450, #f08af0) | Netherstorms, The Mana-Tomb | the same |
| The Kurenay | Kurenai | linked rings (#6e7a3a, #5a1c3e) | Nagrande | none: the Commonwealth's own |
| Ogri'lah | Ogri'la | ogre (#1f3626, #c0a868) | Blades Edge Mountains, Gruull's Lair | the same |
| The Sha'tari | The Sha'tar | sun radiations (#5a2470, #ffd0f4) | The Mechanarr, The Botanicum, The Arcatraxx, The Tempest Keep | the same |
| The Timekeepers | Keepers of Time | dragon head (#8a4e10, #f4e6c0) | Olde Hillsbrad, The Black Mire, The Culling of Strathholme | the same |
| The Scales of Sand | The Scale of the Sands | scales (#7a5a20, #ffe9a8) | Hyjal Summits | the same |
| Netherwing Flight | Netherwing | feathered wing (#16304a, #7af0d8) | Shadowmoon Vale | the same |
| The Ashtongue Sworn | Ashtongue Deathsworn | cultist (#1c2e2a, #6af0d0) | The Black Temple | the same |
| The Shattered Sun | Shattered Sun Offensive | winged shield (#26262c, #f4bc3c) | The Magisters' Terraces, The Sunwell Plateaus | the same |
| The Valiant Expedition | Valiance Expedition | caravel (#1c3a72, #f0d078) | Boreal Tundra, Howling Fjords, Grizzled Hills, Winter's Grasp, Utgard Keep, Utgard Pinnacle, Vault of Archavan | none: the Commonwealth's own |
| The Explorers' Guild | Explorers' League | compass (#4a2c1c, #e0b070) | The Hall of Stones, The Hall of Lightnings, Ulduan | the same |
| The Wyrmrest Pact | The Wyrmrest Accord | white tower (#8a1414, #f4b83c) | Dragonsblight, The Occulus, The Obsidean Sanctum, The Eye of Eternety, The Ruby Sanctem | the same |
| Kirin Tor | Kirin Tor | crystal eye (#5a2a8a, #f0d89a) | Crystalsong Wood, The Nexxus, The Violet Holds | the same |
| The Argent Crusade | Argent Crusade | sunbeams (#8a90a8, #fff0c8) | Zul'Drakk, Drak'Tharun Keep, Gundrakk, The Trial of the Champions, The Trial of the Crusaders | the same |
| The Gorloc Oracles | The Oracles | frog (#2a5a5a, #d0f09a) | Sholozar Basin | the same |
| Hodir's Sons | The Sons of Hodir | ice golem (#2a5070, #e0f4ff) | The Stormy Peaks | the same |
| The Ebon Blade | Knights of the Ebon Blade | rune sword (#2a2230, #7a8aff) | Icecrowne, Azjol-Nerab, Ahn'kahat, The Forge of the Souls, The Pits of Saron, The Hall of Reflections | the same |
| The Ashen Judgement | The Ashen Verdict | crossed swords (#22283a, #a8d8ff) | The Icecrown Citadell | the same |
| The Darkspears | Darkspear Trolls | totem mask (#1c5250, #e8d8c0) | none: the Blood Pact's own | Desolance, The Hinterland, Stranglethorne Vale |
| The Defilers of Arathy | The Defilers | chewed skull (#5a6a10, #f0ffc8) | none: the Blood Pact's own | Arathy Highlands |
| Frostwolf Clans | Frostwolf Clan | wolf head (#1c4a9a, #e8f4ff) | none: the Blood Pact's own | Alterrac Mountains |
| Thralmar | Thrallmar | flame (#34343a, #f05a1c) | none: the Blood Pact's own | Hellfire Peninsular, Hellfire Rampart, The Blood Furnaces, The Shattered Hall, Magtheridonn's Lair |
| The Mag'harr | The Mag'har | bull horns (#7a1c18, #e0c8a0) | none: the Blood Pact's own | Nagrande |
| The Warsong Offence | Warsong Offensive | battered axe (#6a1412, #f4e8cc) | none: the Blood Pact's own | Boreal Tundra, Howling Fjords, Grizzled Hills, Winter's Grasp, Utgard Keep, Utgard Pinnacle, Vault of Archavan |

## Left out

- Those you must choose between in WoW (the Aldor or the Scryers, the Oracles or the Frenzyheart), as choosing shuts something off. The Oracles are in alone.
- Those WoW earns by one long chore: Wintersaber Trainers, Ravenholdt, the Sha'tari Skyguard, the Kalu'ak.
- Enemies' (the Bloodsail Buccaneers, the Syndicate), the Silver Covenant, and the Exodar and Silvermoon, whose lands aren't in the game.
- The four goblin towns are one company, and battlegrounds' factions are earned in the lands they're fought over.

## If it grows

Not built: a quartermaster's stock, tabards to wear, reputation mounts, recipes sold for standing, and points for quests done before it was on. A purse, a rare and two epics came with the standings as first built; Steve took them out. The titles, taken out with them, came back on 2026-12-25 at his ask, with the other titles (`src/ui/titles.ts`).
