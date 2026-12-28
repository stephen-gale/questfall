# The dungeons' other bosses

Steve, 2026-12-28: "Yes do all", to building every other boss WoW has in the 58 smaller dungeons, which had only their last. The raids have had theirs since they were built, but for four found that day (`docs/raid-encounters.md`; their list: `scripts/wow-maps/raidbosses.txt`).

- **The list is WoW's own**: each dungeon's encounters, in order, with the bosses its journal leaves out but players know (Techbot, Sneed's Shredder). It is `scripts/wow-maps/dungeonbosses.txt`; `src/engine/dungeonbosses.test.ts` fails if one named there isn't in his dungeon, or a dungeon has no list.
- **Looks**: each beside his own WoW picture. Whoever is of a kind we have stands on that kind's body, a third taller, in his own colours (`scripts/guardian_tints.py`); people are the players' own figures, dressed by `scripts/blender/dungeonmen.py` and `northheroes.py` (Northrend's); Northrend's creatures with a shape of their own are `northchiefs.py`.
- **Where he stands**: the room WoW has him in, by our name for it, on the nearest clear ground: `node scripts/wow-maps/bosses.mjs [zone ...]` after changing the list, or the layout of a dungeon.
- **How he fights**: his WoW spells, at least two, as rows in `src/engine/dungeonBosses.ts`. He calls for help only if WoW's does (`CALLERS`, `guardians.test.ts`). None stuns or roots you.
- **Two sides**: the Nexus's commander and the Trial of the Champion's five fight for a side (`fights`), so a character meets only the other side's (`metBy`, `guardians.ts`), and only those count for him.
- **Drops**: by the dungeons' rule (`docs/mechanics.md`): a rare, one in five an epic; at level 60 an epic. His own WoW weapon or armour is his, not the last boss's (`bossLoot.ts`, `bossArmour.ts`).
- **He's optional**: only the last boss ends the dungeon. Beating him counts towards Completed.
- Each has his picture and story in the library (`src/ui/lore/dungeonBosses.ts`, `public/bosses/`).

- **Looked at again, 2026-12-28** (Steve, of Mokra: his shoulders "look far away"; "Shouldn't you correct the ones further from wows?"): all 249 beside WoW's at full size, from the side and above too. Armour is broadened after it's built (`physique.ts`), so look at a boss on the game's own figure, never only in Blender.
  Given a shape of their own since: Eck (`lairbeasts.py`), Bael'Gar and Magmus (`giant.py`, molten), Gortok with every magnataur (`magnataur.py`: one body, WoW's mantle, tusks and spiked guards), Trollgore, Atal'alarion and all dire trolls (`northhalls.py`; their coats are painted there, `scripts/coats_from.py`), Techbot with the Crowd Pummeler, and Steamrigger with Capacitus (`ulduarbots.py`), Tendris (`lairbeasts.py`), Drakos with the Infinite Corruptor (`dragonspawn.py`, `overlord`), and the blood princes, all five on one body (`citadelfolk.py`).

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

### Hellfire Ramparts

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Watchkeeper Gargolmar | Bonechewer Backbreaker | The Beastmaster's Yard | Mortal Wound, Surge, Retaliation |
| Omor the Unscarred | Unbound Devastator | Omor's Platform | Shadow Bolt, Treacherous Aura, Shadow Whip, Summon Fiendish Hound |
| Vazruden the Herald (the last) | Azure Drake | the lair | Fireball, Cone of Fire, Bellowing Roar, Nazan |

### The Blood Furnace

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| The Maker | Mo'arg Doomsmith | The Maker's Cells | Exploding Beaker, Acid Spray, Domination |
| Broggok | Death Watcher | Broggok's Pit | Poison Cloud, Poison Bolt, Slime Spray |
| Keli'dan the Breaker (the last) | Bonechewer Evoker | the lair | Shadow Bolt Volley, Burning Nova |

### The Shattered Halls

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Grand Warlock Nethekurse | Bonechewer Evoker | Throne of the Damned | Death Coil, Shadow Fissure, Dark Spin |
| Blood Guard Porung | Bonechewer Backbreaker | Porung's Post | Cleave, Charge |
| Warbringer O'mrogg | Boulderfist Brute | The Warbringer's Ring | Blast Wave, Thunderclap, Beatdown, Burning Maul |
| Warchief Kargath Bladefist (the last) | Bonechewer Backbreaker | the lair | Blade Dance, Bladefist, Bloodlust, Shattered Hand Assassins |

### The Slave Pens

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Mennu the Betrayer | Murkblood Oracle | Mennu's Pump | Lightning Bolt, Corrupted Nova Totem, Mennu's Healing Ward |
| Rokmar the Crackler | Greater Bogstrok | Rokmar's Cleft | Grievous Wound, Water Spit, Frenzy |
| Quagmirran (the last) | Fungal Giant | the lair | Acid Spray, Uppercut, Poison Volley |

### The Underbog

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Hungarfen | Fungal Giant | Hungarfen's Glade | Foul Spores, Acid Geyser, Slam |
| Ghaz'an | Mire Hydra | Ghaz'an's Cistern | Acid Breath, Acid Spit, Tail Sweep, Enrage |
| Swamplord Musel'ek | Murkblood Raider | Musel'ek's Rest | Aimed Shot, Multi-Shot, Knock Away |
| The Black Stalker (the last) | Marsh Walker | the lair | Chain Lightning, Static Charge, Spore Striders |

### The Steamvault

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Hydromancer Thespia | Daggerspine Siren | Thespia's Font | Lightning Cloud, Lung Burst |
| Mekgineer Steamrigger | XD-175 Compactobot | Steamrigger's Shop | Saw Blade, Super Shrink Ray, Electrified Net, Summon Steamrigger Mechanics |
| Warlord Kalithresh (the last) | Daggerspine Shorehunter | the lair | Head Crack, Impale, Warlord's Rage |

### Mana-Tombs

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Pandemonius | Unstable Voidwraith | The Crescent Hall | Void Blast, Dark Shell |
| Tavarok | Raging Colossus | Tavarok's Vault | Earthquake, Arcing Smash, Crystal Prison |
| Yor | Core Hound | The Lower Twilight | Double Breath, Stomp |
| Nexus-Prince Shaffar (the last) | Ethereum Nullifier | the lair | Frostbolt, Frost Nova, Ethereal Beacon |

### Auchenai Crypts

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Shirrak the Dead Watcher | Death Watcher | Shirrak's Watch | Focus Fire, Attract Magic, Carnivorous Bite |
| Exarch Maladaar (the last) | Auchenai Soulpriest | the lair | Ribbon of Souls, Soul Scream, Stolen Soul, Summon Avatar |

### Sethekk Halls

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Darkweaver Syth | Skettis Windwalker | Syth's Circle | Chain Lightning, Flame Shock, Shadow Shock |
| Anzu | Sethekk Guard | The Raven's Roost | Paralyzing Screech, Flesh Rip, Spell Bomb, Summon Brood of Anzu |
| Talon King Ikiss (the last) | Skettis Windwalker | the lair | Arcane Explosion, Arcane Volley |

### Shadow Labyrinth

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Ambassador Hellmaw | Unbound Devastator | The Acolytes' Vault | Corrosive Acid, Fear, Strike |
| Blackheart the Inciter | Boulderfist Brute | Blackheart's Stage | Charge, War Stomp, Incite Chaos |
| Grandmaster Vorpil | Shadow Council Warlock | Vorpil's Dais | Rain of Fire, Shadow Bolt Volley, Summon Void Traveler |
| Murmur (the last) | Dust Devil | the lair | Sonic Boom, Murmur's Touch, Resonance |

### Old Hillsbrad Foothills

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Lieutenant Drake | Durnholde Sentry | The Prisoners' Yard | Mortal Strike, Whirlwind, Frightening Shout |
| Captain Skarloc | Durnholde Sentry | The Armory Court | Consecration, Holy Light, Hammer of Justice |
| Epoch Hunter (the last) | Azure Drake | the lair | Sand Breath, Wing Buffet |

### The Black Morass

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Chrono Lord Deja | Chromatic Drakonid | The First Rift | Arcane Blast, Arcane Discharge, Time Lapse |
| Temporus | Azure Drake | The Second Rift | Mortal Wound, Wing Buffet, Hasten |
| Aeonus (the last) | The Ember Wyrm | the lair | Sand Breath, Cleave, Time Stop |

### The Mechanar

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Gatewatcher Gyro-Kill | Mo'arg Doomsmith | The West Forge | Saw Blade, Stream of Machine Fluid, Shadow Power |
| Gatewatcher Iron-Hand | Mo'arg Doomsmith | The East Forge | Hammer Punch, Jackhammer, Stream of Machine Fluid |
| Mechano-Lord Capacitus | XD-175 Compactobot | The Assembly Pits | Head Crack, Nether Charge, Polarity Shift |
| Nethermancer Sepethrea | Sunfury Magister | Sepethrea's Study | Frost Attack, Dragon's Breath, Summon Raging Flames |
| Pathaleon the Calculator (the last) | Sunfury Magister | the lair | Arcane Torrent, Mana Tap, Arcane Bolt, Summon Nether Wraiths |

### The Botanica

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Commander Sarannis | Sunfury Guardsman | Sarannis's Post | Arcane Devastation, Arcane Resonance, Summon Reinforcements |
| High Botanist Freywinn | Sunfury Magister | The Nursery Stair | Tranquility, Tree Form, Plant Seedlings |
| Thorngrin the Tender | Bleakheart Satyr | Thorngrin's Bed | Hellfire, Sacrifice, Enrage |
| Laj | Bloodpetal Lasher | Laj's Basin | Allergic Reaction, Lash, Summon Thorn Lasher |
| Warp Splinter (the last) | Irontree Stomper | the lair | War Stomp, Arcane Volley, Drink the Saplings, Summon Saplings |

### The Arcatraz

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Zereketh the Unbound | Unstable Voidwraith | The Containment Hall | Shadow Nova, Seed of Corruption, Void Zone |
| Wrath-Scryer Soccothrates | Felguard | The Scryer's Cell | Charge, Felfire Shock, Knock Away |
| Dalliah the Doomsayer | Spiteful Temptress | The Doomsayer's Cell | Whirlwind, Shadow Wave, Heal |
| Harbinger Skyriss (the last) | Eredar Deathbringer | the lair | Mind Rend, Fear, Harbinger's Illusion |

### Magisters' Terrace

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Selin Fireheart | Sunfury Guardsman | Selin's Font | Fel Explosion, Drain Life, Mana Rage |
| Vexallus | Unstable Voidwraith | The Vault | Chain Lightning, Arcane Shock, Overload, Summon Pure Energy |
| Priestess Delrissa | Spiteful Temptress | Delrissa's Garden | Shadow Word: Pain, Flash Heal, Psychic Scream |
| Kael'thas Sunstrider (the last) | Sunfury Magister | the lair | Pyroblast, Flame Strike, Gravity Lapse, Summon Phoenix |

### Utgarde Keep

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Prince Keleseth | Scholomance Necromancer | The Reavers' Hall | Frost Tomb, Shadow Bolt, Summon Skeletons |
| Skarvald the Constructor | Winterskorn Warrior | Skarvald's Hall | Charge, Stone Strike, Enrage |
| Dalronn the Controller | Winterskorn Rune-Seer | Skarvald's Hall | Shadow Bolt, Debilitate, Summon Skeletons |
| Ingvar the Plunderer (the last) | Winterskorn Warrior | the lair | Smash, Staggering Roar, Annhylde's Call |

### Utgarde Pinnacle

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Svala Sorrowgrave | Val'kyr Battle-maiden | The Observance Hall | Call Flames, Sinister Strike, Ritual of the Sword |
| Gortok Palehoof | Magnataur Alpha | The Trophy Hall | Arcing Smash, Impale, Withering Roar |
| Skadi the Ruthless | Winterskorn Warrior | The Raven's Watch | Whirlwind, Poisoned Spear, Crush |
| King Ymiron (the last) | Ymirjar Warrior | the lair | Dark Slash, Bane, Spirit Strike, Summon Avenging Spirits |

### The Nexus

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Commander Kolurg | Blackrock Grunt | The Hall of Stasis | Charge, Whirlwind, Frightening Shout |
| Commander Stoutbeard | Stormwind Champion | The Hall of Stasis | Charge, Whirlwind, Frightening Shout |
| Grand Magus Telestra | Sunfury Magister | Telestra's Circle | Firebomb, Ice Nova, Gravity Well |
| Anomalus | Unstable Voidwraith | The Anomaly's Nest | Spark, Charge Rifts, Create Rift |
| Ormorok the Tree-Shaper | Raging Colossus | Ormorok's Hollow | Crystal Spikes, Trample, Frenzy |
| Keristrasza (the last) | The Ember Wyrm | the lair | Crystalfire Breath, Intense Cold, Crystallize |

### The Oculus

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Drakos the Interrogator | Death Talon Captain | The Interrogator's Floor | Thundering Stomp, Unstable Sphere, Magic Pull |
| Varos Cloudstrider | Chromatic Drakonid | The Cloudstrider's Ring | Energize Cores, Arcane Volley, Amplify Magic |
| Mage-Lord Urom | Mage Hunter Initiate | The Conjurers' Arc | Empowered Arcane Explosion, Frostbomb, Time Bomb |
| Ley-Guardian Eregos (the last) | The Ember Wyrm | the lair | Arcane Volley, Planar Shift, Enraged Assault, Ley-Whelps |

### Azjol-Nerub

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Krik'thir the Gatewatcher | Forgotten One | The Gatewatcher's Bridge | Mind Flay, Curse of Fatigue, Swarm, Frenzy |
| Hadronox | Wildthorn Lurker | Hadronox's Lair | Acid Cloud, Web Grab, Pierce Armor, Leech Poison |
| Anub'arak (the last) | Anub'ar Crusher | the lair | Pound, Impaling Spines, Leeching Swarm, Carrion Beetles |

### Ahn'kahet: The Old Kingdom

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Elder Nadox | Forgotten One | Nadox's Nursery | Brood Plague, Berserk, Summon Swarmers |
| Prince Taldaram | Scholomance Necromancer | The Befouled Terrace | Conjure Flame Sphere, Bloodthirst, Embrace of the Vampyr |
| Amanitar | Fungal Giant | Amanitar's Hollow | Bash, Venom Bolt Volley, Entangling Roots |
| Jedoga Shadowseeker | Twilight Geomancer | The Desecrated Altar | Cyclone Strike, Lightning Bolt, Thundershock |
| Herald Volazj (the last) | Forgotten One | the lair | Mind Flay, Shadow Bolt Volley, Shiver, Insanity |

### Drak'Tharon Keep

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Trollgore | Drakkari Earthshaker | The Hall of Departure | Crush, Corpse Explode, Infected Wound, Summon Invaders |
| Novos the Summoner | The Lich | The Hall of Return | Arcane Blast, Blizzard, Wrath of Misery, Summon Minions |
| King Dred | Tyrant Devilsaur | The Raptor Pens | Grievous Bite, Bellowing Roar, Mangling Slash, Raptor Call |
| The Prophet Tharon'ja (the last) | Cloud Serpent | the lair | Lightning Breath, Curse of Life, Poison Cloud |

### The Violet Hold

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Erekem | Skettis Windwalker | The Arakkoa Cell | Lightning Bolt, Chain Heal, Stormstrike |
| Moragg | Death Watcher | The West Tiers | Ray of Pain, Ray of Suffering, Optic Link |
| Ichoron | Water Revenant | The Water Cell | Water Bolt Volley, Water Blast, Frenzy |
| Xevozz | Ethereal Plunderer | The Fallen Arch | Arcane Barrage Volley, Arcane Buffet, Arcane Power |
| Lavanthor | Core Hound | The Guards' Post | Flame Breath, Firebolt, Cauterizing Flames |
| Zuramat the Obliterator | Unstable Voidwraith | The Void Cell | Shroud of Darkness, Void Shift, Summon Void Sentry |
| Cyanigosa (the last) | The Ember Wyrm | the lair | Blizzard Breath, Arcane Vacuum, Tail Sweep |

### Gundrak

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Slad'ran | Daggerspine Shorehunter | The Den of Sseratus | Poison Nova, Venom Bolt, Powerful Bite, Summon Constrictors |
| Drakkari Colossus | War Golem | The Tomb of the Ancients | Mighty Blow, Mojo Volley, Surge |
| Eck the Ferocious | Ruins Dweller | Eck's Pool | Eck Spring, Eck Spit, Eck Bite, Eck Berserk |
| Moorabi | Drakkari Warrior | The Cave of Mam'toth | Ground Tremor, Numbing Shout, Determined Stab, Mojo Frenzy |
| Gal'darah (the last) | Drakkari Warrior | the lair | Stampede, Whirling Slash, Rhino's Blood |

### Halls of Stone

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Krystallus | Raging Colossus | Krystallus's Hollow | Ground Slam, Boulder Toss, Ground Spike |
| Maiden of Grief | Arcane Protector | The Hall of Repose | Storm of Grief, Shock of Sorrow, Pillar of Woe |
| Sjonnir The Ironshaper (the last) | Iron Rune Steelguard | the lair | Lightning Ring, Chain Lightning, Forged Iron |

Left out: Tribunal of Ages: an event, waves of iron dwarves while Brann works, with no boss in it

### Halls of Lightning

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| General Bjarngrim | Titanium Siegebreaker | The Unyielding Garrison | Intercept, Whirlwind, Mortal Strike |
| Volkhan | Titanium Siegebreaker | Volkhan's Forge | Shattering Stomp, Heat, Temper |
| Ionar | Tempest Revenant | The Terrestrial Watchtower | Ball Lightning, Static Overload, Disperse |
| Loken (the last) | Titanium Siegebreaker | the lair | Lightning Nova, Arc Lightning, Pulsing Shockwave |

### The Culling of Stratholme

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Meathook | Patchwork Golem | King's Square | Disease Expulsion, Constricting Chains, Frenzy |
| Salramm the Fleshcrafter | Scholomance Necromancer | Market Row | Shadow Bolt, Explode Ghoul, Steal Flesh, Summon Ghouls |
| Chrono-Lord Epoch | Chromatic Drakonid | The Town Hall Steps | Wounding Strike, Time Warp, Curse of Exertion |
| Infinite Corruptor | Death Talon Captain | The Slaughtered Square | Corrupting Blight, Void Strike |
| Mal'Ganis (the last) | Dreadlord | the lair | Mind Blast, Carrion Swarm, Sleep, Vampiric Touch |

### Trial of the Champion

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Marshal Jacob Alerius | Stormwind Champion | The North-West Lists | Intercept, Bladestorm, Mortal Strike |
| Mokra the Skullcrusher | Blackrock Grunt | The North-West Lists | Intercept, Bladestorm, Mortal Strike |
| Ambrose Boltspark | Leper Gnome | The South-West Lists | Fireball, Blast Wave |
| Eressea Dawnsinger | Sunfury Magister | The South-West Lists | Fireball, Blast Wave |
| Colosos | Stormwind Champion | The South-East Lists | Chain Lightning, Healing Wave, Hex of Mending |
| Runok Wildmane | Stormwind Champion | The South-East Lists | Chain Lightning, Healing Wave, Hex of Mending |
| Jaelyne Evensong | Stormwind Champion | The Champions' Gate | Lightning Arrows, Multi-Shot |
| Zul'tore | Stormwind Champion | The Champions' Gate | Lightning Arrows, Multi-Shot |
| Lana Stouthammer | Darnassus Champion | The Coliseum Floor | Eviscerate, Fan of Knives, Poison Bottle |
| Deathstalker Visceri | Darnassus Champion | The Coliseum Floor | Eviscerate, Fan of Knives, Poison Bottle |
| Eadric the Pure | Argent Lightwielder | The Highlord's Stand | Radiance, Hammer of the Righteous, Vengeance |
| Argent Confessor Paletress | Argent Priestess | The Confessors' Ring | Holy Smite, Holy Fire, Renew, Summon Memory |
| The Black Knight (the last) | Death Knight Initiate | the lair | Icy Touch, Death's Respite, No Flesh Left, Army of the Dead |

### The Forge of Souls

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Bronjahm | Scholomance Necromancer | Bronjahm's Isle | Magic's Bane, Corrupt Soul, Soulstorm |
| Devourer of Souls (the last) | Unstable Voidwraith | the lair | Phantom Blast, Wailing Souls, Well of Souls, Unleashed Souls |

### Pit of Saron

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Forgemaster Garfrost | Cliff Giant | Garfrost's Forge | Throw Saronite, Permafrost, Chilling Wave, Deep Freeze |
| Ick | Plague Walker | Krick's Hollow | Mighty Kick, Poison Nova, Toxic Waste |
| Krick | Leper Gnome | Krick's Hollow | Shadow Bolt, Explosive Barrage |
| Scourgelord Tyrannus (the last) | Death Knight Initiate | the lair | Forceful Smash, Icy Blast, Unholy Power |

### Halls of Reflection

| Boss | Stands on | Where | Moves |
|---|---|---|---|
| Falric | Necro Knight | Frostmourne's Hall | Quivering Strike, Defiling Horror, Impending Despair, Hopelessness |
| Marwyn (the last) | Death Knight Initiate | the lair | Obliterate, Well of Corruption, Shared Suffering |

Left out: The Lich King: he can't be beaten here, only run from; he is Icecrown Citadel's last boss
