# The dungeons' other bosses

Steve, 2026-12-28: "Yes do all", to building every other boss WoW has in the 58 smaller dungeons, which had only their last. The raids have had theirs since they were built.

- **The list is WoW's own**: each dungeon's encounters, in order, with the bosses its journal leaves out but players know (Techbot, Sneed's Shredder). It is `scripts/wow-maps/dungeonbosses.txt`; `src/engine/dungeonbosses.test.ts` fails if one named there isn't in his dungeon, or a dungeon has no list.
- **Looks**: each beside his own WoW picture. Whoever is of a kind we have stands on that kind's body, a third taller, in his own colours (`scripts/guardian_tints.py`); people are the players' own figures, dressed by `scripts/blender/dungeonmen.py`.
- **Where he stands**: the room WoW has him in, by our name for it, on the nearest clear ground: `node scripts/wow-maps/bosses.mjs [zone ...]` after changing the list, or the layout of a dungeon.
- **How he fights**: his WoW spells, at least two, as rows in `src/engine/dungeonBosses.ts`. He calls for help only if WoW's does (`CALLERS`, `guardians.test.ts`). None stuns or roots you.
- **Drops**: by the dungeons' rule (`docs/mechanics.md`): a rare, one in five an epic; at level 60 an epic. His own WoW weapon or armour is his, not the last boss's (`bossLoot.ts`, `bossArmour.ts`).
- **He's optional**: only the last boss ends the dungeon. Beating him counts towards Completed.
- Each has his picture and story in the library (`src/ui/lore/dungeonBosses.ts`, `public/bosses/`).

To add one: his row in `dungeonBosses.ts`, his body or coat (`models.ts`, `kin.ts`), his line in `dungeonbosses.txt`, his story, his picture (`scripts/companion_icons.py bosses <id>`) and his row in `docs/mechanics.md`.

<!-- The list (scripts/wow-maps/bosses.mjs writes it) -->

### Ragefire Chasm

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Oggleflint | Stonesplinter Skullthumper | Oggleflint's Rest | Cleave, Strike |
| Jergosh the Invoker | Shadowsworn Enforcer | Jergosh's Circle | Immolate, Curse of Weakness |
| Bazzalan | Bleakheart Shadowstalker | Bazzalan's Ledge | Sinister Strike, Poison |
| Taragaman the Hungerer (the last) | Felguard | the lair | Fire Nova, Uppercut |

### Wailing Caverns

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Kresh | Snapjaw | Kresh's Water | Bite, Trample |
| Verdan the Everliving | Warpwood Moss Flayer | Verdan's Bough | Grasping Vines, Slam |
| Lord Pythas | Druid of the Fang | Lord Pythas's Den | Thunderclap, Lightning Bolt, Healing Touch |
| Lord Cobrahn | Druid of the Fang | The Coiled Grotto | Lightning Bolt, Poison, Healing Touch, Cobrahn Serpent Form |
| Lord Serpentis | Druid of the Fang | Lord Serpentis's Terrace | Lightning Bolt, Healing Touch |
| Skum | Thunder Lizard | Skum's Wallow | Chained Bolt, Gore |
| Lady Anacondra | Druid of the Fang | Lady Anacondra's Grove | Lightning Bolt, Healing Touch |
| Mutanus the Devourer (the last) | Murloc Coastrunner | the lair | Thundercrack, Terrify, Devour |

### The Deadmines

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Rhahk'Zor | Boulderfist Brute | Rhahk'Zor's Chamber | Rhahk'Zor Slam, Strike |
| Sneed's Shredder | Venture Co. Shredder | The Lumber Hall | Terrify, Distracting Pain |
| Sneed | Venture Co. Laborer | The Lumber Hall | Disarm, Gouge |
| Gilnid | Venture Co. Laborer | The Goblin Foundry | Molten Metal, Melt Ore |
| Mr. Smite | Grimtotem Brute | Ironclad Cove | Smite Stomp, Smite Slam, Thrash |
| Captain Greenskin | Venture Co. Laborer | The Iron Deck | Cleave, Poisoned Harpoon |
| Cookie | Murloc Coastrunner | The Iron Deck | Acid Splash, Cookie's Cooking |
| Edwin VanCleef (the last) | Defias Cutpurse | the lair | Whirling Cutlasses, Lunge, Cornered, VanCleef's Allies |

### Shadowfang Keep

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Rethilgore | Nightbane Worgen | The Holding Cells | Soul Drain, Rend |
| Razorclaw the Butcher | Nightbane Worgen | The Kitchens | Butcher Drain, Cleave, Rend |
| Baron Silverlaine | Scarlet Crusader | Baron Silverlaine's Chapel | Veil of Shadow, Strike |
| Commander Springvale | Scarlet Crusader | The Banquet Hall | Hammer of Justice, Holy Light |
| Odo the Blindwatcher | Nightbane Worgen | The Battlements | Howling Rage, Howling Rage |
| Fenrus the Devourer | Timber Wolf | Fenrus's Lair | Toxic Saliva, Pounce |
| Wolf Master Nandos | Nightbane Worgen | The Laboratory | Call Bleak Worg, Rend |
| Archmage Arugal (the last) | Scarlet Chaplain | the lair | Void Bolt, Thundershock |

### Blackfathom Deeps

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Ghamoo-ra | Snapjaw | Ghamoo-ra's Bank | Trample, Bite |
| Lady Sarevess | Daggerspine Siren | Lady Sarevess's Rest | Forked Lightning, Frost Nova |
| Gelihast | Murloc Coastrunner | Gelihast's Shrine | Net, Cleave |
| Lorgus Jett | Twilight Geomancer | Moonshrine Ruins | Lightning Bolt, Lightning Shield |
| Twilight Lord Kelris | Twilight Geomancer | The Moonshrine Sanctum | Mind Blast, Sleep |
| Old Serra'kis | Young Threshadon | The Shallow Way | Leech Pulse, Leech Pulse, Bite |
| Aku'mai (the last) | Young Threshadon | the lair | Poison Cloud, Venom Spit, Frenzied Rage |

### The Stockade

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Targorr the Dread | Blackrock Grunt | The Riot Cells | Thrash, Enrage |
| Kam Deepfury | Dark Iron Dwarf | Kam Deepfury's Ring | Shield Slam, Shield Wall |
| Hamhock | Boulderfist Magus | The West Cells | Chain Lightning, Bloodlust |
| Dextren Ward | Wastewander Bandit | The East Cells | Frightening Shout, Strike |
| Bazil Thredd (the last) | Defias Cutpurse | the lair | Smoke Bomb, Battle Shout |

### Gnomeregan

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Techbot | XD-175 Compactobot | The Hall of Gears | Battle Net, Patch |
| Grubbis | Stonesplinter Skullthumper | Grubbis's Tunnel | Ground Slam, Strike |
| Viscous Fallout | Water Elemental | The Tinkers' Court | Toxic Volley, Radiation |
| Electrocutioner 6000 | Arachnopod Destroyer | The Launch Bay | Chain Bolt, Megavolt, Shock |
| Crowd Pummeler 9-60 | XD-175 Compactobot | Crowd Pummeller's Way | Crowd Pummel, Trample, Arcing Smash |
| Mekgineer Thermaplugg (the last) | Venture Co. Shredder | the lair | Steam Blast, Knock Away, Rocket, Activate Bomb |

### Razorfen Kraul

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Roogug | Razormane Geomancer | Roogug's Stand | Lightning Bolt, Summon Earth Rumbler |
| Aggem Thorncurse | Razormane Quilboar | Aggem's Ring | Summon Boar Spirit, Chain Heal, Strike |
| Death Speaker Jargba | Razormane Quilboar | Death Speaker's Hollow | Shadow Bolt, Dominate Mind |
| Overlord Ramtusk | Razormane Quilboar | Overlord Ramtusk's Ground | Thunderclap, Whirling Barrage |
| Agathelos the Raging | Agam'ar | Agathelos's Wallow | Rushing Charge, Rampage, Enrage |
| Charlga Razorflank (the last) | Razormane Geomancer | the lair | Chain Bolt, Renew, Bramble Burst |
