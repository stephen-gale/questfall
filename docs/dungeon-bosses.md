# The dungeons' other bosses

Steve, 2026-12-28: "Yes do all", to building every other boss WoW has in the 58 smaller dungeons, which had only their last. The raids have had theirs since they were built, but for four found that day (`docs/raid-encounters.md`; their list: `scripts/wow-maps/raidbosses.txt`).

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

### Scarlet Monastery Graveyard

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Interrogator Vishas | Scarlet Crusader | The Chamber of Atonement | Immolate, Interrogate |
| Bloodmage Thalnos (the last) | Scholomance Necromancer | the lair | Flame Spike, Shadow Bolt |

### Scarlet Monastery Library

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Houndmaster Loksey | Scarlet Crusader | Houndmaster's Rest | Battle Shout, Strike, Bloodlust |
| Arcanist Doan (the last) | Scarlet Chaplain | the lair | Arcane Explosion, Detonation |

### Scarlet Monastery Armory

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Herod (the last) | Scarlet Crusader | the lair | Rushing Charge, Whirlwind, Frenzy |

### Scarlet Monastery Cathedral

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| High Inquisitor Fairbanks | Scarlet Chaplain | Fairbanks's Chamber | Curse of Blood, Fear, Heal |
| Scarlet Commander Mograine | Scarlet Crusader | The Crimson Cathedral | Crusader Strike, Hammer of Justice |
| High Inquisitor Whitemane (the last) | Scarlet Chaplain | the lair | Holy Smite, Heal |

### Razorfen Downs

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Tuten'kash | Crypt Fiend | Tuten'kash's Gong | Web Spray, Curse of Tuten'kash, Virulent Poison |
| Mordresh Fire Eye | Skeletal Warrior | Mordresh's Pit | Fireball, Fire Nova |
| Glutton | Stitched Horror | Glutton's Larder | Thrash, Frenzy |
| Amnennar the Coldbringer (the last) | Skeletal Mage | the lair | Frostbolt, Frost Nova, Summon Frost Spectres |

### Uldaman

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Revelosh | Stonesplinter Geomancer | Revelosh's Hollow | Chain Lightning, Lightning Bolt |
| Ironaya | Storm Tempered Keeper | Ironaya's Chamber | War Stomp, Arcing Smash, Knock Away |
| Ancient Stone Keeper | War Golem | The Stone Cells | Sand Storms, Slam |
| Galgann Firehammer | Dark Iron Geologist | Galgann's Hearth | Flame Lash, Fire Nova, Flame Shock |
| Grimlok | Stonesplinter Skullthumper | Grimlok's Hold | Chain Bolt, Strike, Bloodlust |
| Archaedas (the last) | War Golem | the lair | Ground Tremor, Hammer Rush, Awaken Earthen Guardian |

Left out: The Lost Dwarves: Baelog, Eric and Olaf fight only the Horde, and are a camp's friends to the Alliance

### Zul'Farrak

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Antu'sul | Sandfury Witch Doctor | Antu'sul's Den | Summon Sul'lithuz Broodling, Healing Wave of Antu'sul, Strike |
| Theka the Martyr | Sandfury Shadowhunter | Theka's Court | Fevered Plague, Theka Transform |
| Witch Doctor Zum'rah | Sandfury Witch Doctor | Zum'rah's Graves | Shadow Bolt, Shadow Bolt Volley, Healing Wave |
| Nekrum Gutchewer | Sandfury Shadowhunter | The Prisoners' Stair | Fevered Plague, Strike |
| Shadowpriest Sezz'ziz | Sandfury Witch Doctor | The Prisoners' Stair | Shadow Bolt, Psychic Scream, Heal |
| Hydromancer Velratha | Sandfury Witch Doctor | The Sacred Rise | Shadow Bolt, Crashing Wave, Healing Wave |
| Gahz'rilla | Mire Hydra | Gahz'rilla's Pool | Freeze Solid, Icicle, Gahz'rilla Slam |
| Chief Ukorz Sandscalp (the last) | Sandfury Shadowhunter | the lair | Wide Slash, Leap, Frenzy |

### Maraudon

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Noxxion | Water Elemental | Noxxion's Hollow | Toxic Volley, Uppercut |
| Razorlash | Bloodpetal Lasher | The Noxious Bough | Cleave, Puncture, Thrash |
| Lord Vyletongue | Bleakheart Satyr | Vyletongue's Seat | Multi-Shot, Smoke Bomb, Blink |
| Celebras the Cursed | Dryad | Celebras's Grove | Wrath, Corrupt Forces of Nature, Entangling Roots, Twisted Tranquility |
| Landslide | Cliff Giant | Landslide's Shelf | Trample, Knock Away, Landslide |
| Tinkerer Gizlock | Venture Co. Laborer | Zaetar's Bank | Bomb, Goblin Dragon Gun, Flash Bomb |
| Rotgrip | River Crocolisk | Rotgrip's Wallow | Fatal Bite, Puncture, Lunge |
| Princess Theradras (the last) | Rock Elemental | the lair | Dust Field, Boulder |

### The Temple of Atal'Hakkar

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Atal'alarion | Drakkari Earthshaker | The Pit of Refuse | Ground Tremor, Sweeping Slam |
| Jammal'an the Prophet | Bloodscalp Witch Doctor | Jammal'an's Door | Flamestrike, Hex of Jammal'an, Healing Wave |
| Dreamscythe | Azure Drake | The Lair of the Green | Acid Breath, Wing Flap |
| Weaver | Azure Drake | The Lair of the Green | Acid Breath, Wing Flap |
| Morphaz | Azure Drake | The Chamber of the Dreamers | Acid Breath, Wing Flap |
| Hazzas | Azure Drake | The Chamber of the Dreamers | Acid Breath, Wing Flap |
| Avatar of Hakkar | Cloud Serpent | The Hall of Serpents | Cause Insanity, Lash, Curse of Tongues |
| Shade of Eranikus (the last) | The Ember Wyrm | the lair | War Stomp, Acid Breath, Thrash |

### Blackrock Depths

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| High Interrogator Gerstahn | Shadow Council Warlock | The Detention Block | Shadow Word: Pain, Psychic Scream, Mana Burn |
| Gorosh the Dervish | Blackrock Grunt | The Ring of Law | Whirlwind, Mortal Strike, Bloodlust |
| Grizzle | Drakkari Earthshaker | The Ring of Law | Ground Tremor, Cleave, Frenzy |
| Eviscerator | Nightbane Worgen | The Ring of Law | Vicious Rend, Shadow Bolt |
| Ok'thor the Breaker | Boulderfist Magus | The Ring of Law | Arcane Explosion, Arcane Bolt |
| Anub'shiah | Crypt Fiend | The Ring of Law | Shadow Bolt, Enveloping Web, Curse of Weakness |
| Hedrum the Creeper | Green Recluse | The Ring of Law | Baneful Poison, Web Explosion |
| Pyromancer Loregrain | Grimtotem Geomancer | The Shrine of Thaurissan | Molten Blast, Flame Shock |
| Lord Incendius | Burning Exile | The Black Anvil | Fire Storm, Fiery Burst, Mighty Blow |
| Warder Stilgiss | Dark Iron Geologist | The Vault | Frostbolt, Frost Nova |
| Lord Roccor | Rock Elemental | The Dark Iron Highway | Ground Tremor, Flame Shock, Earth Shock |
| Houndmaster Grebmar | Dark Iron Dwarf | The Dark Iron Highway | Demoralizing Shout, Pummel, Bloodlust |
| General Angerforge | Dark Iron Dwarf | The Domicile | Sundering Strike, Hamstring, Call for Help, Enrage |
| Fineous Darkvire | Dark Iron Dwarf | Fineous's Works | Holy Strike, Kick, Holy Light |
| Phalanx | War Golem | The Grim Guzzler | Thunderclap, Mighty Blow, Fireball Volley |
| Ribbly Screwspigot | Venture Co. Laborer | The Grim Guzzler | Gouge, Hamstring |
| Plugger Spazzring | Venture Co. Laborer | The Grim Guzzler | Shadow Bolt, Immolate, Curse of Tongues |
| Hurley Blackbreath | Dark Iron Dwarf | The Grim Guzzler | Flame Breath, Strike, Drunken Rage |
| Doom'rel | Dark Iron Geologist | The Summoners' Tomb | Shadow Bolt Volley, Immolate, Curse of Weakness |
| Golem Lord Argelmach | Dark Iron Geologist | The Mold Foundry | Chain Lightning, Lightning Shield, Shock |
| Bael'Gar | Molten Giant | The Lava Causeway | Magma Splash, Summon Spawn of Bael'Gar, Slam |
| Ambassador Flamelash | Flamewaker Protector | The Molten Bridge | Fire Blast, Burning Spirits |
| Magmus | Molten Giant | The Lyceum | War Stomp, Fiery Burst |
| Emperor Dagran Thaurissan (the last) | Dark Iron Dwarf | the lair | Hand of Thaurissan, Hammerfall, Avatar of Flame |

Left out: The rest of the Seven: Anger'rel, Dope'rel, Gloom'rel, Hate'rel, Seeth'rel and Vile'rel rise one after another in one fight, which Doom'rel ends

Left out: Princess Moira Bronzebeard: she heals the Emperor in his own fight, and the Alliance is there to save her

Left out: Verek: one of our rare elites, not a boss who's always there

Left out: Watchman Doomgrip: a guard in the Vault, not a boss of his own

### Lower Blackrock Spire

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Highlord Omokk | Boulderfist Brute | The Lower Stores | War Stomp, Knock Away, Enrage |
| Shadow Hunter Vosh'gajin | Bloodscalp Witch Doctor | Hearthsinger's Court | Hex, Cleave, Curse of Blood |
| War Master Voone | Bloodscalp Headhunter | War Master's Hall | Throw Axe, Mortal Strike, Cleave, Snap Kick |
| Mother Smolderweb | Green Recluse | Mother Smolderweb's Nest | Crystallize, Mother's Milk, Summon Spire Spiderling |
| Urok Doomhowl | Boulderfist Brute | Urok's Doom | Intimidating Roar, Rend, Strike |
| Quartermaster Zigris | Blackrock Grunt | Quartermaster's Hold | Shoot, Stun Bomb, Drink Healing Potion |
| Halycon | Worg | Halycon's Kennels | Rend, Thrash |
| Gizrul the Slavener | Worg | Gizrul's Den | Fatal Bite, Infected Bite, Enrage |
| Overlord Wyrmthalak (the last) | Green Scalebane | the lair | Sweeping Slam, Frenzy, The Overlord's Defense |

### Upper Blackrock Spire

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Pyroguard Emberseer | Burning Exile | Emberseer's Altar | Fire Nova, Pyroblast, Flame Buffet |
| Solakar Flamewreath | Green Scalebane | The Rookery | War Stomp, Hatch Eggs, Strike |
| Goraluk Anvilcrack | Blackrock Grunt | Goraluk's Forge | Backhand, Head Crack, Strike |
| Warchief Rend Blackhand | Blackrock Grunt | The Blackrock Stadium | Whirlwind, Mortal Strike, Cleave, Enrage |
| Gyth | Azure Drake | The Blackrock Stadium | Corrosive Acid, Freeze, Flame Breath |
| The Beast | Core Hound | The Beast's Lair | Flamebreak, Berserker Charge, Fireball, Terrifying Roar |
| General Drakkisath (the last) | Black Dragonspawn | the lair | Flamestrike, Conflagration, Rage |

### Dire Maul East

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Zevrim Thornhoof | Bleakheart Satyr | The Side Garden | Intense Pain, Sacrifice |
| Hydrospawn | Water Elemental | Hydrospawn's Hall | Massive Geyser, Riptide, Summon Hydroling |
| Lethtendris | Sunfury Magister | Lethtendris's Web | Void Bolt, Shadow Bolt Volley, Immolate |
| Alzzin the Wildshaper (the last) | Bleakheart Satyr | the lair | Knock Away, Wither, Wild Regeneration, Come, Minions! |

### Dire Maul West

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Tendris Warpwood | Irontree Stomper | Tendris's Bough | Trample, Uppercut, Grasping Vines |
| Illyanna Ravenoak | Eldreth Seether | The Court of the Highborne | Multi-Shot, Volley, Immolation Trap |
| Magister Kalendris | Eldreth Seether | The Athenaeum of Eldre'Thalas | Mind Blast, Mind Flay, Shadow Word: Pain |
| Immol'thar | Core Hound | The Prison of Immol'thor | Trample, Infected Bite, Eye of Immol'thar, Frenzy |
| Prince Tortheldrin (the last) | Eldreth Seether | the lair | Whirlwind, Arcane Blast, Thrash |

Left out: Tsu'zee: one of our rare elites, not a boss who's always there

### Dire Maul North

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Guard Mol'dar | Boulderfist Brute | Guard Mol'dar's Post | Shield Bash, Shield Charge, Frenzy |
| Stomper Kreeg | Boulderfist Brute | Stomper Kreeg's Rest | War Stomp, Whirlwind, Booze Spit, Drunken Rage |
| Guard Fengus | Boulderfist Brute | The Gordok Commons | Knock Away, Shield Charge, Frenzy |
| Guard Slip'kik | Boulderfist Brute | The Halls of Gordok | Strike, Knock Away, Frenzy |
| Captain Kromcrush | Boulderfist Brute | Captain Kromcrush's Hall | Mortal Cleave, Frightening Shout, Call Reavers, Enrage |
| Cho'Rush the Observer | Boulderfist Magus | King Gordok's Seat | Chain Lightning, Arcane Explosion, Healing Wave |
| King Gordok (the last) | Boulderfist Brute | the lair | Berserker Charge, War Stomp, Mortal Strike |

### Scholomance

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Kirtonos the Herald | Stoneskin Gargoyle | The Chamber of Summoning | Shadow Bolt Volley, Swoop, Wing Flap |
| Jandice Barov | Scholomance Necromancer | The Great Ossuary | Curse of Blood, Shadow Strike |
| Rattlegore | Bony Construct | Rattlegore's Hall | War Stomp, Knock Away, Strike |
| Marduk Blackpool | Death Knight Initiate | The Viewing Room | Shadow Bolt Volley, Cleave, Defiling Aura |
| Vectus | Scholomance Necromancer | The Viewing Room | Blast Wave, Flamestrike, Fire Shield |
| Ras Frostwhisper | The Lich | Ras's Chapel | Chill Nova, Frostbolt Volley, Knock Away |
| Doctor Theolen Krastinov | Scholomance Necromancer | The Laboratory | Rend, Backhand, Enrage |
| Lorekeeper Polkelt | Rotting Dead | The Hall of Secrets | Corrosive Acid, Noxious Catalyst, Volatile Infection |
| The Ravenian | Living Monstrosity | The Hall of the Damned | Trample, Sundering Cleave, Knock Away |
| Instructor Malicia | Sunfury Magister | The Coven | Corruption, Call of the Grave, Flash Heal |
| Lord Alexei Barov | Death Knight Initiate | The Upper Study | Immolate, Veil of Shadow |
| Lady Illucia Barov | Scholomance Necromancer | The Shadow Vault | Shadow Shock, Curse of Agony, Silence |
| Darkmaster Gandling (the last) | Scholomance Necromancer | the lair | Shadow Bolt, Harsh Lesson, Rise! |

### Stratholme Main Gate

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| The Unforgiven | Highborne Apparition | Festival Lane | Frost Nova, Frost Armor |
| Timmy the Cruel | Rotting Ghoul | Crusaders' Square | Ravenous Claw, Thrash, Enrage |
| Cannon Master Willey | Scarlet Crusader | The Scarlet Bastion Gate | Shoot, Knock Away, Pummel, Call Riflemen |
| Malor the Zealous | Scarlet Crusader | The Hall of Lights | Ground Smash, Head Crack, Holy Light |
| Archivist Galford | Scarlet Chaplain | The Hall of the High Command | Fire Nova, Pyroblast, Burning Winds |
| Balnazzar (the last) | Dreadlord | the lair | Mind Blast, Psychic Scream, Fury of the Legion |

Left out: Hearthsinger Forresten: one of our rare elites, not a boss who's always there

### Stratholme Service Entrance

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Baroness Anastari | Wailing Death | Baroness Anastari's Ziggurat | Banshee Wail, Banshee Curse, Silence |
| Nerub'enkan | Crypt Fiend | Nerub'enkan's Ziggurat | Encasing Webs, Pierce Armor, Raise Undead Scarab |
| Maleki the Pallid | Scholomance Necromancer | Maleki's Ziggurat | Frostbolt, Ice Tomb, Drain Life |
| Magistrate Barthilas | Living Monstrosity | The Slaughter Gate | Draining Blow, Crowd Pummel, Furious Anger |
| Ramstein the Gorger | Stitched Horror | Slaughter Square | Trample, Knockout, Flurry |
| Baron Rivendare (the last) | Death Knight Cavalier | the lair | Ride Down, Unholy Aura, Shadow Bolt, Raise Dead |
