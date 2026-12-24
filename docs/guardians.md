# The guardians: one boss a zone

Steve, 2026-12-23: "we'll want the bosses to be the possible rift guardians. For zones, notable elite enemies will be the rift
guardians, such as Hogger". Each outdoor zone has a named elite of its own, each dungeon its WoW boss. Dungeons
and raids are played from the Meeting Stone (Steve, 2026-12-24): its boss rises in his own room once the bar is full, and ends it. An outdoor zone's is its boss quest, waiting in its lair (`src/engine/guardians.ts`; the rules in `docs/mechanics.md`).

**305 of 305 are in the game.** Every zone has its guardian.

Names stay as WoW's with a small change of spelling, except where the zone maps already use the name as it is (Hogger, Herod...).

## Outdoor zones

| Zone | WoW's | Ours | Body | Status |
|---|---|---|---|---|
| Elwin Forest | Hogger | Hogger | a body of his own | **In the game**: Rushing Charge, Head Crack, Eating, Summon Minions |
| Duskwold | Stitches | Stitches | abomination, recoloured and grown | **In the game**: Aura of Rot, Frenzy, Raise the Dead |
| Westfell | Foe Reaper 4000 | Foe Reaper 4000 | harvest golem, recoloured and grown | **In the game**: Reaping Whirl, Overdrive, Harvest |
| Redridge Hills | Gath'Ilzogg | Gath'Ilzog | the players' orc | **In the game**: Shield Rush, Sundering Blow, To the Keep! |
| Dun Morrogh | Vagash | Vagosh | yeti, recoloured and grown | **In the game**: Glacial Roar, Charge, Howl |
| Loch Modain | Ol' Sooty | Old Sooty | bear, recoloured and grown | **In the game**: Rushing Charge, Sundering Swipe, Roar |
| The Wetlands | Chieftain Nek'rosh | Chieftain Nek'rosk | the players' orc | **In the game**: Long Cut, Battle Shout, Clan Horn |
| Arathy Highlands | Fozruk | Fozrok | giant, recoloured and grown | **In the game**: Ground Tremor, Trample, Followers |
| Hillsbrand Foothills | Helcular | Helculer | the players' Deathless | **In the game**: Shadow Bolt, The Rod's Gift, Puppets |
| Alterrac Mountains | Mug'thol | Mug'thul | a body of his own | **In the game**: Ground Slam, Crown of Will, Obey! |
| The Hinterland | Vile Priestess Hexx | Vile Priestess Hex | the players' troll | **In the game**: Shadow Word: Pain, Greater Heal, Guard Me |
| Silverpine Wood | Son of Arugal | Son of Arugal | worgen, recoloured and grown | **In the game**: Arugal's Gift, Pounce, Bloodlust, Howl |
| Tirisfell Glades | Maggot Eye | Maggot-Eye | gnoll, recoloured and grown | **In the game**: Curse of Thule, Life Harvest, Rot Hide Pack |
| West Plaguelands | Araj the Summoner | Araj the Summoner | a body of his own | **In the game**: Frostbolt, Frost Nova, Summon Berserkers |
| East Plaguelands | Nathanos Blightcaller | Nathanus Blightcaller | the players' Deathless | **In the game**: Thrown Axe, Blight, Blighthounds |
| The Badlands | Zaricotl | Zaricotle | roc, recoloured and grown | **In the game**: Swoop, Wing Buffet, Carrion Call |
| The Searing Gorges | Margol the Rager | Margul the Rager | thunderlizard, recoloured and grown | **In the game**: Chained Bolt, Thunderclap, Rage, Shaken Loose |
| The Burning Steppe | Volchan | Volchun | giant, recoloured and grown | **In the game**: Fire Nova, Flamecrack, Eruption |
| Swamp of Sorrow | Somnus | Somnis | dragon, recoloured and grown | **In the game**: Acid Breath, Wing Flap, Dreamers |
| The Blasted Land | Lord Kazzak | Lord Kazzek | a body of his own | **In the game**: Shadow Volley, Void Bolt, Capture Soul, Supreme, Hounds of the Scar |
| Deadwinds Pass | Deadwind Ogre Mage | Deadwind Twinmage | two-headed ogre, recoloured and grown | **In the game**: Arcane Blast, Bloodlust, Two-Voiced Bellow |
| Stranglethorne Vale | King Bangalash | King Bangalesh | tiger, recoloured and grown | **In the game**: Leaping Rush, Mangle, Call of the Pride |
| Teldrasil | Oakenscowl | Oakscowl | treant, recoloured and grown | **In the game**: Grasping Roots, Regrowth, Awaken |
| Darkshores | Murkdeep | Murkydeep | murloc, recoloured and grown | **In the game**: Tidal Slam, Mrglglgl! |
| Ashen Vale | Sharptalon | Sharp Talon | hippogryph, recoloured and grown | **In the game**: Swoop, Pierce Armour, Shrill Cry |
| Stonetalon Peaks | Besseleth | Besselith | spider, recoloured and grown | **In the game**: Venom Sting, Hatch |
| The Barrens | Warlord Krom'zar | Warlord Krom'zer | a body of his own | **In the game**: Lance Charge, Trample, Battle Shout, War Horn |
| Durothar | Zalazane | Zalazain | troll witch doctor, recoloured and grown | **In the game**: Shrink, Healing Wave, Hexed Trolls |
| Mullgore | Arra'chea | Arra'cheya | kodo, recoloured and grown | **In the game**: Rushing Charge, Thunderclap, Stampede |
| The Thousand Needles | Arikara | Arikora | windserpent, recoloured and grown | **In the game**: Lightning Bolt, Enrage, Call of the Winds |
| Desolance | Lord Azrethoc | Lord Azrethok | a body of his own | **In the game**: Bellow, Rush, Enrage, The Coven's Gift |
| Ferallas | Edana Hatetalon | Edanna Hatetalon | harpy, recoloured and grown | **In the game**: Chain Lightning, Lightning Cloud, Call the Flock |
| Dustwallow Mire | Emberstrife | Emberstrive | drake, recoloured and grown | **In the game**: Flame Breath, Tail Sweep, Enrage, Hatchlings |
| Tannaris | Caliph Scorpidsting | Caliph Scorpidstinger | the players' human | **In the game**: Sand Step, Scorpid Venom, Bandits |
| Un'Gora Crater | King Mosh | King Moshu | trex, recoloured and grown | **In the game**: Terrifying Roar, Trample, Enrage, Bellow |
| Sillithus | Deathclasp | Deathclaspe | scorpid, recoloured and grown | **In the game**: Knock Away, Poison, From the Sand |
| Azhara | Azuregos | Azuregus | dragon, recoloured and grown | **In the game**: Manastorm, Frost Breath, Enrage, Wings of Azhara |
| Fellwood | Lord Banehollow | Lord Banehallow | dreadlord, recoloured and grown | **In the game**: Carrion Swarm, Shadow Shock, Loose the Hounds |
| Winterspring Vale | Brumeran | Brumeron | chimaera, recoloured and grown | **In the game**: Lightning Breath, Wing Buffet, Enrage, Brood |
| The Moonglade | Omen | Omen | a body of his own | **In the game**: Starfall, Pounce, Both Heads, Minions of Omen |

## Northrend

| Zone | WoW's | Ours | Body | Status |
|---|---|---|---|---|
| Boreal Tundra | Old Crystalbark | Old Crystalbarke | treant, recoloured and grown | **In the game**: Uncontrolled Energy, Crystal Sap, Awaken |
| Howling Fjords | Perobas the Bloodthirster | Perobus the Bloodthirster | worgen, recoloured and grown | **In the game**: Pounce, Bloodthirst, Enrage, Howl |
| Dragonsblight | Thel'zan the Duskbringer | Thel'zun the Duskbringer | araj, recoloured and grown | **In the game**: Frostbolt, Frost Nova, Rise |
| Grizzled Hills | Ursoc | Ursok | bear, recoloured and grown | **In the game**: Overwhelm, Barrelling Momentum, Roaring Cacophony, Blood Frenzy, Roar |
| Zul'Drakk | Overlord Drakuru | Overlord Drakuro | mossflayer, recoloured and grown | **In the game**: Shadow Bolt, Blight Crystal, Rise, Drakkari!, Overlord |
| Sholozar Basin | King Krush | King Krusch | trex, recoloured and grown | **In the game**: Rushing Charge, Tail Sweep, Ferocity, Bellow |
| The Stormy Peaks | Time-Lost Proto-Drake | The Time-Lost Proto Dragon | protodrake, recoloured and grown | **In the game**: Time Shift, Time Lapse, Turn Back |
| Icecrowne | The Black Knight | The Blackened Knight | gravewarden, recoloured and grown | **In the game**: Obliterate, Death Grip, Death and Decay, Army of the Dead |
| Crystalsong Wood | Vyragosa | Vyragossa | drake, recoloured and grown | **In the game**: Frost Breath, Frost Cleave, Enrage, To Me! |
| Winter's Grasp | Archavon the Stone Watcher | Archavan the Stone Watcher | giant, recoloured and grown | **In the game**: Stomp, Rock Shards, Crushing Leap, Berserk |

## Dungeons

| Zone | WoW's | Ours | Body | Status |
|---|---|---|---|---|
| Ragefire Cavern | Taragaman the Hungerer | Taragamon the Hungerer | a body of his own | **In the game**: Fire Nova, Uppercut, Feed Me |
| The Wailing Caves | Mutanus the Devourer | Mutanus the Devourer | murloc, recoloured and grown | **In the game**: Thundercrack, Terrify, Devour, Mrrgrglbrgl! |
| The Dead Mines | Edwin VanCleef | Edwin VanCleeve | the players' human | **In the game**: Whirling Cutlasses, Lunge, Cornered, Allies |
| Shadefang Keep | Archmage Arugal | Archmage Arugal | the players' human | **In the game**: Void Bolt, Thundershock, Arugal's Curse |
| Blackfathom Depths | Aku'mai | Aku'mei | a body of his own | **In the game**: Poison Cloud, Venom Spit, Frenzied Rage, Feeding Time |
| The Stockades | Bazil Thredd | Bazil Thredd | the players' human | **In the game**: Smoke Bomb, Battle Shout, Jailbreak |
| Gnomeragan | Mekgineer Thermaplugg | Mekgineer Thermaplugg | a body of his own | **In the game**: Steam Blast, Knock Away, Rocket, Open the Vents |
| Razorfen Krall | Charlga Razorflank | Charlgah Razorflank | a body of his own | **In the game**: Chain Bolt, Renew, Bramble Burst, Defend the Spire |
| Scarlet Abbey Graveyard | Bloodmage Thalnos | Bloodmage Thalnus | a body of his own | **In the game**: Flame Spike, Shadow Bolt, Open Graves |
| Scarlet Abbey Library | Arcanist Doan | Arcanist Doane | the players' human | **In the game**: Arcane Explosion, Detonation, Guards |
| Scarlet Abbey Armoury | Herod | Herod | the players' human | **In the game**: Rushing Charge, Whirlwind, Frenzy, Trainees |
| Scarlet Abbey Cathedral | High Inquisitor Whitemane | High Inquisitor Whitemayne | the players' human | **In the game**: Holy Smite, Heal, Arise, My Champion |
| Razorfen Barrow | Amnennar the Coldbringer | Amnennar the Coldbringer | a body of his own | **In the game**: Frostbolt, Frost Nova, Frost Spectres |
| Uldamon | Archaedas | Archaedus | a body of his own | **In the game**: Ground Tremor, Hammer Rush, Awaken the Keepers |
| Zul'Farrag | Chief Ukorz Sandscalp | Chief Ukorz Sandscalpe | the players' troll | **In the game**: Wide Slash, Leap, Frenzy, War Cry |
| Maraudan | Princess Theradras | Princess Theradris | a body of his own | **In the game**: Dust Field, Boulder, Mother's Children |
| The Sunken Temple | Shade of Eranikus | Shade of Eranicus | dragon, recoloured and grown | **In the game**: War Stomp, Acid Breath, Thrash, Out of the Dream |
| Blackrock Deeps | Emperor Dagran Thaurissan | Emperor Dagran Thaurisson | the players' dwarf | **In the game**: Hand of Thaurisson, Hammerfall, Avatar of Flame, Imperial Guard |
| Lower Blackrock Spires | Overlord Wyrmthalak | Overlord Wyrmthalek | armoured dragonspawn, recoloured and grown | **In the game**: Sweeping Slam, Frenzy, Warders |
| Upper Blackrock Spires | General Drakkisath | General Drakkisath | a body of his own | **In the game**: Flamestrike, Conflagration, Rage, Elite Guard |
| Dire Mawl East | Alzzin the Wildshaper | Alzzin the Wildshaper | satyr, recoloured and grown | **In the game**: Knock Away, Wither, Wild Regeneration, Come, Minions! |
| Dire Mawl West | Prince Tortheldrin | Prince Tortheldrim | the players' Nightwood Elf | **In the game**: Whirlwind, Arcane Blast, Thrash, Shades |
| Dire Mawl North | King Gordok | King Gordokk | a body of his own | **In the game**: Berserker Charge, War Stomp, Mortal Strike, Guards! |
| Scholomanse | Darkmaster Gandling | Darkmaster Gandeling | the players' Deathless | **In the game**: Shadow Bolt, Harsh Lesson, Rise! |
| Strathholme Living Side | Balnazzar | Balnazzer | dreadlord, recoloured and grown | **In the game**: Mind Blast, Psychic Scream, Fury of the Legion, Raise Dead |
| Hellfire Peninsular | Fel Reaver | The Fell Reaver | stand-in body, its own to come | **In the game**: War Stomp, Belching Smog, Ground Tremor, Siren |
| Zangermarsh | Boglash | Boglasher | stand-in body, its own to come | **In the game**: Chained Lightning, Static Field, Trample |
| Terokar Forest | Terokk | Terrokk | stand-in body, its own to come | **In the game**: Shadow Bolt Volley, Cleave, Chosen One, Divine Shield, Skettis, to Me! |
| Nagrande | Durn the Hungerer | Durne the Hungerer | stand-in body, its own to come | **In the game**: War Stomp, Charge, Decrepit Hunger |
| Blade's Edge | Grulloc | Grullok | stand-in body, its own to come | **In the game**: Bone Crunch, Hurl Boulder, Grow, Feed Me! |
| Netherstorms | Dimensius the All-Devouring | Dimensias the All-Devouring | stand-in body, its own to come | **In the game**: Shadow Spiral, Shadow Vault, Feed on Them, Devour |
| Shadowmoon Vale | Doomwalker | The Doomstrider | stand-in body, its own to come | **In the game**: Overrun, Earthquake, Chain Lightning, Crush Armour |
| Strathholme Dead Side | Baron Rivendare | Baron Rivendere | the players' human, in the saddle | **In the game**: Ride Down, Unholy Aura, Shadow Bolt, Raise Dead |
| Hellfire Rampart | Vazruden the Herald and Nazan | Vazrudan the Herald | his mount Nazan, a body of its own | **In the game**: Fireball, Cone of Fire, Bellowing Roar, To the Ramparts |
| The Blood Furnaces | Keli'dan the Breaker | Keli'dun the Breaker | the players' orc | **In the game**: Shadow Bolt Volley, Burning Nova, Channelers |
| The Shattered Hall | Warchief Kargath Bladefist | Warchief Kargoth Bladefist | the players' orc | **In the game**: Blade Dance, Bladefist, Bloodlust, Shatterhands |
| The Slave Pen | Quagmirran | Quagmirrun | the marsh giant, recoloured and grown | **In the game**: Acid Spray, Uppercut, Poison Volley |
| The Underbogs | The Black Stalker | The Blackened Stalker | the spore strider, recoloured and grown | **In the game**: Chain Lightning, Static Charge, Spore Striders |
| The Steam Vault | Warlord Kalithresh | Warlord Kalithrash | a body of his own | **In the game**: Head Crack, Impale, Warlord's Rage, Coilfang Guard |
| The Mana-Tomb | Nexus-Prince Shaffar | Nexus-Prince Shaffer | a body of his own | **In the game**: Frostbolt, Frost Nova, Ethereal Beacon |
| The Auchenay Crypts | Exarch Maladaar | Exarch Maladar | a body of his own | **In the game**: Ribbon of Souls, Soul Scream, Stolen Soul, Avatar of the Martyred |
| The Sethekk Hall | Talon King Ikiss | Talon King Ikkis | a body of his own | **In the game**: Arcane Explosion, Arcane Volley, Sethekk Guard |
| The Shadow Labyrinths | Murmur | Murmer | a body of his own | **In the game**: Sonic Boom, Murmer's Touch, Resonance |
| Olde Hillsbrad | Epoch Hunter | The Epoch Hunter | the drake, in the Infinite coat | **In the game**: Sand Breath, Wing Buffet, Infinity Defilers |
| The Black Mire | Aeonus | Aeonis | the dragon, in the Infinite coat | **In the game**: Sand Breath, Cleave, Time Stop, Rift Keepers |
| The Mechanarr | Pathaleon the Calculator | Pathalion the Calculator | a body of his own | **In the game**: Arcane Torrent, Mana Tap, Arcane Bolt, Nether Wraiths |
| The Botanicum | Warp Splinter | Warpsplintered | a body of his own | **In the game**: War Stomp, Arcane Volley, Saplings, Drink the Saplings |
| The Arcatraxx | Harbinger Skyriss | Harbinger Skyrisse | a body of his own | **In the game**: Mind Rend, Fear, Illusions |
| The Magisters' Terraces | Kael'thas Sunstrider | Kael'thos Sunstrider | a body of his own | **In the game**: Pyroblast, Flame Strike, Gravity Lapse, Sunblade Guard |
| Utgard Keep | Ingvar the Plunderer | Ingvarr the Plunderer | a body of his own | **In the game**: Smash, Staggering Roar, Annhilde's Call, Dragonflayers |
| Utgard Pinnacle | King Ymiron | King Ymirron | a body of his own | **In the game**: Dark Slash, Bane, Spirit Strike, The King's Dead |
| The Nexxus | Keristrasza | Keristrassa | a body of her own | **In the game**: Crystalfire Breath, Intense Cold, Crystallise, Azure Whelps |
| The Occulus | Ley-Guardian Eregos | Ley-Guardian Eregoss | a body of his own | **In the game**: Arcane Volley, Planar Shift, Enraged Assault, Ley-Whelps |
| Azjol-Nerab | Anub'arak | Anub'arrak | a body of his own | **In the game**: Pound, Impaling Spines, Leeching Swarm, Carrion Beetles |
| Ahn'kahat | Herald Volazj | Herald Volazz | the Faceless Watcher's, in violet | **In the game**: Mind Flay, Shadow Bolt Volley, Shiver, Insanity |
| Drak'Tharun Keep | The Prophet Tharon'ja | The Prophet Tharron'ja | a body of his own | **In the game**: Lightning Breath, Curse of Life, Poison Cloud, The Risen |
| The Violet Holds | Cyanigosa | Cyanigossa | a body of her own | **In the game**: Blizzard Breath, Arcane Vacuum, Tail Sweep, Portal Guardians |
| Gundrakk | Gal'darah | Gal'darrah | the players' troll | **In the game**: Stampede, Whirling Slash, Rhino's Blood, Rhino Spirit |
| The Hall of Stones | Sjonnir The Ironshaper | Sjonnirr the Ironshaper | the players' dwarf | **In the game**: Lightning Ring, Chain Lightning, Forged Iron |
| The Hall of Lightnings | Loken | Lokken | a body of his own | **In the game**: Lightning Nova, Arc Lightning, Pulsing Shockwave, The Iron Guard |
| The Culling of Strathholme | Mal'Ganis | Mal'Gannis | a body of his own | **In the game**: Mind Blast, Carrion Swarm, Sleep, Vampiric Touch |
| The Trial of the Champions | The Black Knight | The Blackest Knight | the players' human | **In the game**: Icy Touch, Death's Respite, No Flesh Left, Champions Risen |
| The Forge of the Souls | Devourer of Souls | Devourer of the Souls | a body of his own | **In the game**: Phantom Blast, Wailing Souls, Well of Souls, Unleashed Souls |
| The Pits of Saron | Scourgelord Tyrannus | Scourgelord Tyrannuss | a body of his own | **In the game**: Forceful Smash, Icy Blast, Unholy Power, Fallen Warriors |
| The Hall of Reflections | Marwyn | Marwynn | the players' Deathless | **In the game**: Obliterate, Well of Corruption, Shared Suffering, Those Who Failed |

## Raids

Each of a raid's bosses waits in a room of his own and stays down till you next come in; the last is the raid's guardian, out once the bar is full. (Their boss quests are off since raids went to the Meeting Stone, 2026-12-24.)

| Raid | WoW's | Ours | Body | Status |
|---|---|---|---|---|
| The Moulten Core | Lucifron | Lucifronn | flamewaker in his own coat, grown | **In the game**: Impending Doom, Shadow Shock, Flamewalker Protectors |
| The Moulten Core | Magmadar | Magmadarr | a body of his own | **In the game**: Lava Breath, Panic, Frenzy |
| The Moulten Core | Gehennas | Gehennash | flamewaker in his own coat, grown | **In the game**: Rain of Fire, Shadow Bolt, Flamewalkers |
| The Moulten Core | Garr | Gharr | slaglord (Magma Annihilator), grown | **In the game**: Antimagic Pulse, Stone Slam, The Firesworn |
| The Moulten Core | Baron Geddon | Baron Geddonn | fire elemental, recoloured and grown | **In the game**: Inferno, Living Bomb, Armageddon |
| The Moulten Core | Shazzrah | Shazrah | flamewaker in his own coat, grown | **In the game**: Arcane Explosion, Gate, Counterspell |
| The Moulten Core | Sulfuron Harbinger | Sulfuronn Harbinger | flamewaker in his own coat, grown | **In the game**: Flame Spear, Demoralising Shout, Dark Mending, Flamewalker Priests |
| The Moulten Core | Golemagg the Incinerator | Golemmag the Incinerator | moulten giant, grown | **In the game**: Pyroblast, Earthquake, Core Ragers |
| The Moulten Core | Majordomo Executus | Majordomo Executis | flamewaker in his own coat, grown | **In the game**: Aegis of the Firelord, Blast Wave, Flamewalker Elites |
| The Moulten Core | Ragnaros | Ragnarros the Firelord | a body of his own | **In the game**: Wrath of Ragnarros, Magma Blast, Elemental Fire, Sons of Flame |
| Blackwings' Lair | Razorgore the Untamed | Razorgorr the Untamed | dragonspawn (talonwing), recoloured and grown | **In the game**: War Stomp, Fireball Volley, The Hatchery Guard |
| Blackwings' Lair | Vaelastrasz the Corrupt | Vaelastrass the Corrupt | a body of his own | **In the game**: Flame Breath, Burning Adrenaline, Tail Sweep |
| Blackwings' Lair | Broodlord Lashlayer | Broodlord Lashlayar | drakonid (talonguard), recoloured and grown | **In the game**: Blast Wave, Mortal Strike, Knock Away |
| Blackwings' Lair | Firemaw | Firemawe | drake, recoloured and grown | **In the game**: Shadow Flame, Flame Buffet, Wing Buffet |
| Blackwings' Lair | Ebonroc | Ebonrocc | drake, recoloured and grown | **In the game**: Shadow Flame, Shadow of Ebonrocc, Wing Buffet |
| Blackwings' Lair | Flamegor | Flamegorr | drake, recoloured and grown | **In the game**: Shadow Flame, Fire Nova, Frenzy |
| Blackwings' Lair | Chromaggus | Chromaggos | a body of his own | **In the game**: Incinerate, Frost Burn, Corrosive Acid, Frenzy |
| Blackwings' Lair | Nefarian | Nefarion | a body of his own | **In the game**: Shadow Flame, Bellowing Roar, Veil of Shadow, The Bone Constructs |
| Onyxea's Lair | Onyxia | Onyxea | a body of her own | **In the game**: Deep Breath, Wing Buffet, Bellowing Roar, Onyxean Whelps |
| Zul'Gurubb | High Priest Venoxis | High Priest Venoxiss | troll priest's robes in a coat of their own, grown | **In the game**: Holy Nova, Venom Spit, Serpent Form, The Razashi |
| Zul'Gurubb | High Priestess Jeklik | High Priestess Jeklikk | terrorfiend, recoloured: the bat she turns into | **In the game**: Sonic Burst, Swoop, Great Heal, Bloodseeker Bats |
| Zul'Gurubb | High Priestess Mar'li | High Priestess Mar'lii | troll priest's robes in a coat of their own, grown | **In the game**: Poison Volley, Enveloping Webs, Spawn of Mar'lii |
| Zul'Gurubb | High Priest Thekal | High Priest Thekall | troll priest's robes in a coat of their own, grown | **In the game**: Mortal Cleave, Tiger's Pounce, Tiger Form, Zulian Tigers |
| Zul'Gurubb | High Priestess Arlokk | High Priestess Arlock | the players' troll | **In the game**: Whirlwind, Ravage, Zulian Prowlers |
| Zul'Gurubb | Bloodlord Mandokir | Bloodlord Mandokirr | the players' troll, in the saddle | **In the game**: Charge, Threatening Gaze, Overpower, Ohgann's Pack |
| Zul'Gurubb | Gri'lek | Gri'lekk | dire troll, recoloured and grown | **In the game**: Avatar, Ground Tremor, Entangling Roots |
| Zul'Gurubb | Hazza'rah | Hazza'rahh | troll priest's robes in a coat of their own, grown | **In the game**: Chain Burn, Sleep, Nightmare Illusions |
| Zul'Gurubb | Renataki | Renatakki | drakkari troll's body in his own coat, grown | **In the game**: Ambush, Thousand Blades, Frenzy |
| Zul'Gurubb | Gahz'ranka | Gahz'rankaa | the hydra Akumei, recoloured | **In the game**: Frost Breath, Massive Geyser, Slam |
| Zul'Gurubb | Jin'do the Hexxer | Jin'doo the Hexxer | the players' troll | **In the game**: Hex, Delusions of Jin'doo, Powerful Healing Ward, Shades of Jin'doo |
| Zul'Gurubb | Hakkar | Hakkarr the Soulflayer | a body of his own | **In the game**: Blood Siphon, Corrupted Blood, Cause Insanity, Sons of Hakkarr |
| The Ruins of Ahn'Qirash | Kurinnaxx | Kurrinnaxx | a body of his own | **In the game**: Sand Trap, Mortal Wound, Frenzy |
| The Ruins of Ahn'Qirash | General Rajaxx | General Rajaxxe | qiraji warrior in his own coat, grown | **In the game**: Thundercrash, Backhand, Wave upon Wave |
| The Ruins of Ahn'Qirash | Moam | Moamm | obsidian destroyer in his own coat, grown | **In the game**: Arcane Eruption, Trample, Mana Fiends |
| The Ruins of Ahn'Qirash | Buru the Gorger | Burru the Gorger | a body of his own | **In the game**: Gathering Speed, Creeping Plague, Hatchlings |
| The Ruins of Ahn'Qirash | Ayamiss the Hunter | Ayamisse the Hunter | a body of his own | **In the game**: Stinger Spray, Poison Cloud, Larvae |
| The Ruins of Ahn'Qirash | Ossirian the Unscarred | Ossirrian the Unscarred | anubisath, recoloured and grown | **In the game**: War Stomp, Curse of Tongues, Strength of Ossirrian, The Watchers Wake |
| The Temple of Ahn'Qirash | The Prophet Skeram | The Prophet Skerram | qiraji mindslayer in his own coat, grown | **In the game**: Arcane Explosion, Earth Shock, Split Images |
| The Temple of Ahn'Qirash | Lord Kri | Lord Krii | the horned beetle, in orange | **In the game**: Toxic Volley, Cleave, Toxic Vapours |
| The Temple of Ahn'Qirash | Princess Yauj | Princess Yauji | the horned beetle, in blue | **In the game**: Fear, Great Heal, Yauji's Brood |
| The Temple of Ahn'Qirash | Vem | Vemme | the horned beetle, in red | **In the game**: Berserker Charge, Knockdown, Vengeance |
| The Temple of Ahn'Qirash | Battleguard Sartura | Battleguard Sarturra | qiraji swarmguard in her own coat, grown | **In the game**: Whirlwind, Sundering Cleave, The Royal Guard |
| The Temple of Ahn'Qirash | Fankriss the Unyielding | Fankriss the Unyeilding | Kurinnaxx's body in his own coat | **In the game**: Mortal Wound, Entangle, Spawn of Fankriss |
| The Temple of Ahn'Qirash | Viscidus | Visciduss | ooze, recoloured and grown | **In the game**: Poison Bolt Volley, Toxic Slime, Globs of Visciduss |
| The Temple of Ahn'Qirash | Princess Huhuran | Princess Huhurann | Ayamiss's body in her own coat | **In the game**: Wyvern Sting, Acid Spit, Berserk |
| The Temple of Ahn'Qirash | Emperor Vek'nilash | Emperor Vek'nilosh | a body of his own | **In the game**: Unbalancing Strike, Uppercut, Heal Brother, Qirajji Scorpions |
| The Temple of Ahn'Qirash | Emperor Vek'lor | Emperor Vek'lorr | a body of his own | **In the game**: Shadow Bolt, Blizzard, Arcane Burst, Exploding Scarabs |
| The Temple of Ahn'Qirash | Ouro | Ouroe | a body of his own | **In the game**: Sand Blast, Sweep, Boulder, Dirt Mounds |
| The Temple of Ahn'Qirash | C'Thun | C'Thunn | a body of his own | **In the game**: Eye Beam, Dark Glare, Eye Tentacles, Giant Claw |
| Naxxramus | Anub'Rekhan | Anub'Rekkan | Anub'arak's body in blue and salmon | **In the game**: Impale, Locust Swarm, Crypt Guards |
| Naxxramus | Grand Widow Faerlina | Grand Widow Faerlinna | the players' human | **In the game**: Poison Bolt Volley, Rain of Fire, Frenzy, Her Worshippers |
| Naxxramus | Maexxna | Maexna | a body of her own | **In the game**: Web Spray, Necrotic Poison, Enrage, Spiderlings |
| Naxxramus | Noth the Plaguebringer | Nothh the Plaguebringer | the players' human | **In the game**: Curse of the Plaguebringer, Cripple, Rise, My Soldiers! |
| Naxxramus | Heigan the Unclean | Heigann the Unclean | the players' Deathless | **In the game**: Eruption, Decrepit Fever, Spell Disruption |
| Naxxramus | Loatheb | Lothebb | the bog lurker's body in straw and tan, grown | **In the game**: Necrotic Aura, Inevitable Doom, Spores |
| Naxxramus | Instructor Razuvious | Instructor Razuvius | the players' human | **In the game**: Disrupting Shout, Unbalancing Strike, Jagged Knife, The Understudies |
| Naxxramus | Gothik the Harvester | Gothikk the Harvester | Heigan's body in blue and black | **In the game**: Shadow Bolt, Harvest Soul, The Unrelenting |
| Naxxramus | Thane Korth'azz | Thane Korth'azzar | the players' dwarf, in the saddle | **In the game**: Meteor, Trample, Mark of Korth'azzar |
| Naxxramus | Lady Blaumeux | Lady Blaumeuxx | the players' human, in the saddle | **In the game**: Void Zone, Shadow Bolt, Mark of Blaumeuxx |
| Naxxramus | Sir Zeliek | Sir Zelliek | the players' human, in the saddle | **In the game**: Holy Wrath, Holy Bolt, Mark of Zelliek |
| Naxxramus | Baron Rivendare | Baron Rivenderre | the players' human, in the saddle | **In the game**: Unholy Shadow, Deathcharge, Mark of Rivenderre, Unholy Aura |
| Naxxramus | Patchwerk | Patchwerck | a body of his own | **In the game**: Hateful Strike, Frenzy |
| Naxxramus | Grobbulus | Grobulus | a body of his own | **In the game**: Poison Cloud, Slime Spray, Mutating Injection, Fallout Slimes |
| Naxxramus | Gluth | Glutt | a body of his own | **In the game**: Decimate, Mortal Wound, Zombie Chow, Enrage, Dinner |
| Naxxramus | Stalagg | Stalaggh | Feugen's body, bloodier | **In the game**: Power Surge, War Stomp |
| Naxxramus | Feugen | Feugenn | a body of his own | **In the game**: Static Field, War Stomp |
| Naxxramus | Thaddius | Thadius | a body of his own | **In the game**: Polarity Shift, Chain Lightning, Berserk |
| Naxxramus | Sapphiron | Saphiron | the frost wyrm in deep blue | **In the game**: Frost Breath, Blizzard, Life Drain, Icebolt |
| Naxxramus | Kel'Thuzad | Kel'Thuzar | a body of his own | **In the game**: Frostbolt, Shadow Fissure, Frost Blast, Soldiers of the Frozen Wastes |
| Karazahn | Hyakiss the Lurker | Hyakkis the Lurker | the spider's body in new colours | **In the game**: Hyakkis's Web, Acidic Fangs, Coldmist Brood |
| Karazahn | Shadikith the Glider | Shadikkith the Glider | the bat's body in new colours | **In the game**: Sonic Burst, Dive, Wing Buffet |
| Karazahn | Rokad the Ravager | Rokadd the Ravager | the firehound's body in new colours | **In the game**: Ravage, Pounce, The Pack |
| Karazahn | Attumen the Huntsman | Attumenn the Huntsman | the players' human, in the saddle | **In the game**: Shadow Cleave, Berserker Charge, Intangible Presence, From the Stalls |
| Karazahn | Moroes | Moroess | the players' Deathless | **In the game**: Garrote, Gouge, Frenzy, His Dinner Guests |
| Karazahn | Maiden of Virtue | Maiden of Virtues | a body of her own | **In the game**: Repentance, Holy Ground, Holy Wrath |
| Karazahn | The Big Bad Wolf | The Big Bad Wolf | the worgen's body in new colours | **In the game**: Run Away, Little One, Terrifying Howl, Wide Swipe |
| Karazahn | The Crone | The Crone | the players' human | **In the game**: Chain Lightning, Cyclone, Dorothea and Friends |
| Karazahn | Romulo and Julianne | Romullo and Julianna | the players' human | **In the game**: Backwards Lunge, Poisoned Thrust, Daring, What Light Through Yonder Window |
| Karazahn | The Curator | The Curator | the Arcane Protector's body in new colours | **In the game**: Hateful Bolt, Arcane Infusion, Evocation, Astral Flares |
| Karazahn | Shade of Aran | The Shade of Arann | the players' human | **In the game**: Flame Wreath, Arcane Explosion, Frostbolt, Circular Blizzard, Conjured Elementals |
| Karazahn | Terestian Illhoof | Terestian Illhooff | a body of his own | **In the game**: Shadow Bolt, Sacrifice, Kilrekk and Friends |
| Karazahn | Netherspite | Netherspight | the netherdrake's body in new colours | **In the game**: Netherbreath, Void Zone, Netherburn, Nether-Infusion |
| Karazahn | Warchief Blackhand | Warchief Blackhande | the players' orc | **In the game**: Vicious Strike, Weapon Deflection, His Pawns |
| Karazahn | Nightbane | Nightbayne | the frostwyrm's body in new colours | **In the game**: Charred Earth, Bellowing Roar, Smoking Blast, Rain of Bones |
| Karazahn | Prince Malchezaar | Prince Malchezzar | a body of his own | **In the game**: Enfeeble, Shadow Nova, Gorehowl, All Realities |
| Gruull's Lair | Krosh Firehand | Kroshh Firehand | the twinmage's body in new colours | **In the game**: Greater Fireball, Blast Wave |
| Gruull's Lair | Olm the Summoner | Olmm the Summoner | the twinmage's body in new colours | **In the game**: Death Coil, Dark Decay, Wild Fel Stalker |
| Gruull's Lair | Kiggler the Crazed | Kigler the Crazed | the twinmage's body in new colours | **In the game**: Lightning Bolt, Greater Polymorph, Arcane Explosion |
| Gruull's Lair | Blindeye the Seer | Blindeyes the Seer | the twinmage's body in new colours | **In the game**: Prayer of Healing, Greater Power Word: Shield |
| Gruull's Lair | High King Maulgar | High King Maulgarr | a body of his own | **In the game**: Arcing Smash, Whirlwind, Flurry, Berserker Charge |
| Gruull's Lair | Gruul the Dragonkiller | Gruull the Dragonkiller | the gronn's body in new colours | **In the game**: Shatter, Cave In, Hurtful Strike, Growth |
| Magtheridonn's Lair | Magtheridon | Magtheridonn | a body of his own | **In the game**: Blast Nova, Quake, Cleave, The Walls Tremble, Burning Abyssals |
| Serpentshrine Caverns | Hydross the Unstable | Hydros the Unstable | the water elemental's body in new colours | **In the game**: Water Tomb, Vile Sludge, Mark of Corruption, Spawn of Hydros |
| Serpentshrine Caverns | The Lurker Below | The Lurker Beneath | a body of its own | **In the game**: Spout, Whirl, Geyser, Coilfang Ambushers |
| Serpentshrine Caverns | Leotheras the Blind | Leotheros the Blind | a body of his own | **In the game**: Whirlwind, Chaos Blast, Insidious Whisper, The Demon Within |
| Serpentshrine Caverns | Fathom-Lord Karathress | Fathom-Lord Karathros | Kalithresh's body, reworked | **In the game**: Cataclysmic Bolt, Sear Nova, Blessing of the Tides, His Fathom-Guards |
| Serpentshrine Caverns | Morogrim Tidewalker | Morogrimm Tidewalker | the sea giant's body in new colours | **In the game**: Tidal Wave, Watery Grave, Earthquake, Tidewalkers |
| Serpentshrine Caverns | Lady Vashj | Lady Vashje | a body of her own | **In the game**: Shock Blast, Entangle, Forked Lightning, Static Charge, To Me, My Children |
| The Tempest Keep | Al'ar | Al'arr, the Phoenix God | a body of his own | **In the game**: Flame Quills, Flame Patch, Dive Bomb, Rebirth, Embers |
| The Tempest Keep | Void Reaver | The Void Reaver | the Fel Reaver's body in new colours | **In the game**: Pounding, Arcane Orb, Knock Away |
| The Tempest Keep | High Astromancer Solarian | High Astromancer Solarien | a body of her own | **In the game**: Wrath of the Astromancer, Blinding Light, Arcane Missiles, Solarium Agents |
| The Tempest Keep | Thaladred the Darkener | Thaladrid the Darkener | a body of his own | **In the game**: Psychic Blow, Rend, Fixed Gaze |
| The Tempest Keep | Lord Sanguinar | Lord Sanguinor | a body of his own | **In the game**: Bellowing Roar, Crimson Hammer, Blood for Blood |
| The Tempest Keep | Grand Astromancer Capernian | Grand Astromancer Capernia | a body of her own | **In the game**: Conflagration, Arcane Burst |
| The Tempest Keep | Master Engineer Telonicus | Master Engineer Telonikus | a body of his own | **In the game**: Bomb, Remote Toy, Shrapnel |
| The Tempest Keep | Kael'thas Sunstrider | Prince Kael'thos | Kael'thos's body in new colours | **In the game**: Pyroblast, Flamestrike, Gravity Lapse, Power Beyond, Phoenix |
| Hyjal Summits | Rage Winterchill | Rage Winterchille | Amnennar's body in new colours | **In the game**: Death & Decay, Frost Nova, Icebolt, The First Wave |
| Hyjal Summits | Anetheron | Anetherion | the dreadlord's body in new colours | **In the game**: Carrion Swarm, Sleep, Vampiric Aura, Towering Infernal |
| Hyjal Summits | Kaz'rogal | Kaz'roggal | Kazzak's body with a great sword | **In the game**: Malevolent Cleave, War Stomp, Mark of Kaz'roggal |
| Hyjal Summits | Azgalor | Azgalorr | Magtheridon's body in new colours | **In the game**: Rain of Fire, Howl of Azgalorr, Cleave, Doom |
| Hyjal Summits | Archimonde | Archimonde the Defiler | a body of his own | **In the game**: Finger of Death, Air Burst, Doomfire, Fear, The Burning Legion |
| The Black Temple | High Warlord Naj'entus | High Warlord Naj'entos | a body of his own | **In the game**: Impaling Spine, Needle Spine, Tidal Burst |
| The Black Temple | Supremus | Supremos | a body of its own | **In the game**: Hateful Strike, Molten Flame, Fixated, Volcano |
| The Black Temple | Shade of Akama | Shade of Akamma | Akama's body, in shadow | **In the game**: Shadow Cleave, Broken Bonds, Ashtongue Defenders |
| The Black Temple | Teron Gorefiend | Terron Gorefiend | the players' Deathless | **In the game**: Crushing Shadows, Incinerate, Shadow of Death, Shadowy Constructs |
| The Black Temple | Gurtogg Bloodboil | Gurtog Bloodboil | the players' orc | **In the game**: Bloodboil, Arcing Smash, Fel Rage |
| The Black Temple | Reliquary of Souls | Reliquary of the Lost Soul | a body of its own | **In the game**: Aura of Suffering, Deaden, Soul Scream, Enslaved Souls |
| The Black Temple | Mother Shahraz | Mother Shahrazz | the shivarra's body in new colours | **In the game**: Saber Lash, Fatal Attraction, Sinful Beam, Frenzy |
| The Black Temple | Gathios the Shatterer | Gathyos the Shatterer | a body of his own | **In the game**: Consecration, Hammer of Justice |
| The Black Temple | High Nethermancer Zerevor | High Nethermancer Zerevorr | a body of his own | **In the game**: Flamestrike, Blizzard |
| The Black Temple | Lady Malande | Lady Malanda | a body of her own | **In the game**: Empowered Smite, Circle of Healing |
| The Black Temple | Veras Darkshadow | Verras Darkshadow | a body of his own | **In the game**: Deadly Poison, Vanish |
| The Black Temple | Illidan Stormrage | Illidann Stormrage | a body of his own | **In the game**: Shear, Flame Crash, Eye Blast, The Demon Within, Flames of Azzinoth |
| Zul'Amann | Akil'zon | Akil'zonn | the players' troll | **In the game**: Gust of Wind, Call Lightning, Electrical Storm |
| Zul'Amann | Nalorakk | Nalorrak | the players' troll | **In the game**: Surge, Brutal Swipe, Shape of the Bear |
| Zul'Amann | Jan'alai | Jan'allai | the players' troll | **In the game**: Flame Breath, Fire Bombs, Hatch the Eggs |
| Zul'Amann | Halazzi | Halazzii | the players' troll | **In the game**: Saber Lash, Earth Shock, Spirit of the Lynx |
| Zul'Amann | Hex Lord Malacrass | Hex Lord Malacrasse | the players' troll | **In the game**: Spirit Bolts, Siphon Soul, Drain Power |
| Zul'Amann | Zul'jin | Zul'jinn | the players' troll | **In the game**: Whirlwind, Creeping Paralysis, Lightning Storm, Shape of the Dragonhawk, Feather Vortex |
| The Sunwell Plateaus | Kalecgos | Kalecgoss | a body of his own | **In the game**: Frost Breath, Arcane Buffet, Tail Lash |
| The Sunwell Plateaus | Sathrovarr the Corruptor | Sathrovar the Corruptor | a body of his own | **In the game**: Curse of Boundless Agony, Shadow Bolt, Corrupting Strike |
| The Sunwell Plateaus | Brutallus | Brutalluss | a body of his own | **In the game**: Meteor Slash, Burn, Stomp |
| The Sunwell Plateaus | Felmyst | Felmist | the frostwyrm's body in new colours | **In the game**: Gas Nova, Fog of Corruption, Unyielding Dead |
| The Sunwell Plateaus | Grand Warlock Alythess | Grand Warlock Alythes | a body of her own | **In the game**: Conflagration, Blaze |
| The Sunwell Plateaus | Lady Sacrolash | Lady Sacrolashe | her sister's body in violet | **In the game**: Shadow Nova, Confounding Blow |
| The Sunwell Plateaus | M'uru | M'uruu | a body of its own | **In the game**: Negative Energy, Darkness, Void Sentinels |
| The Sunwell Plateaus | Entropius | Entropiuss | a body of its own | **In the game**: Singularity, Negative Energy, Collapse |
| The Sunwell Plateaus | Kil'jaeden | Kil'jaedenn the Deceiver | a body of his own | **In the game**: Legion Lightning, Fire Bloom, Darkness of a Thousand Souls, Hands of the Deceiver |
| The Obsidean Sanctum | Tenebron | Tenebrun | the drake's body in twilight colours | **In the game**: Shadow Breath, Shadow Fissure, Hatch the Clutch |
| The Obsidean Sanctum | Shadron | Shadrun | the drake's body in twilight colours | **In the game**: Shadow Breath, Gift of Twilight, Shadow Fissure |
| The Obsidean Sanctum | Vesperon | Vesperun | the drake's body in twilight colours | **In the game**: Twilight Torment, Shadow Breath, Shadow Fissure |
| The Obsidean Sanctum | Sartharion | Sarthareon | a body of his own | **In the game**: Flame Breath, Flame Tsunami, Tail Lash, Berserk |
| The Eye of Eternety | Malygos | Malygus the Spell-Weaver | a body of his own | **In the game**: Arcane Breath, Vortex, Surge of Power, Power Sparks |
| Vault of Archavan | Koralon the Flame Watcher | Koralan the Flame Watcher | a body of his own | **In the game**: Burning Fury, Meteor Fists, Flaming Cinder |
| Vault of Archavan | Emalon the Storm Watcher | Emalan the Storm Watcher | a body of his own | **In the game**: Lightning Nova, Chain Lightning, Overcharged Minions |
| Vault of Archavan | Toravon the Ice Watcher | Toravan the Ice Watcher | a body of his own | **In the game**: Whiteout, Freezing Ground, Frozen Mallet |
| Vault of Archavan | Archavon the Stone Watcher | Archavan the Stone Watcher | a body of his own | **In the game**: Crushing Leap, Stomp, Rock Shards, Berserk |
| The Ruby Sanctem | Saviana Ragefire | Saviana Rageflame | the drake's body in her own colours | **In the game**: Flame Breath, Conflagration, Enrage |
| The Ruby Sanctem | Baltharus the Warborn | Balthurus the Warborn | a body of his own | **In the game**: Blade Tempest, Repelling Wave, Cleave |
| The Ruby Sanctem | General Zarithrian | General Zarithrion | General Drakkisath's body, as in WoW, under a banner of flames | **In the game**: Cleave Armour, Intimidating Roar, Onyx Flamecallers |
| The Ruby Sanctem | Halion | Haleon the Twilight Destroyer | a body of his own | **In the game**: Dark Breath, Meteor Strike, Twilight Cutter, Tail Lash |
| Ulduan | Flame Leviathan | Flame Leviathon | a body of his own | **In the game**: Flame Vents, Battering Ram, Missile Barrage |
| Ulduan | Ignis the Furnace Master | Ignus the Furnace Master | Koralon's body, as in WoW, in black iron | **In the game**: Flame Jets, Scorch, Activate Constructs |
| Ulduan | Razorscale | Razorscail | the proto-drake's body in slate violet | **In the game**: Flame Breath, Devouring Flame, Wing Buffet |
| Ulduan | XT-002 Deconstructor | XT-002 Deconstructer | a body of his own | **In the game**: Tympanic Tantrum, Gravity Bomb, New Toys |
| Ulduan | Steelbreaker | Steelbreacher | Emalon's body, as in WoW, in blue iron | **In the game**: High Voltage, Fusion Punch, Static Disruption |
| Ulduan | Runemaster Molgeim | Runemaster Molgeym | the iron vrykul's body | **In the game**: Rune of Death, Rune of Summoning, Shield of Runes |
| Ulduan | Stormcaller Brundir | Stormcaller Brundur | the iron dwarf's body | **In the game**: Overload, Chain Lightning, Lightning Whirl |
| Ulduan | Kologarn | Kolagarn | a body of his own | **In the game**: Shockwave, Focused Eyebeam, Stone Rubble |
| Ulduan | Auriaya | Auriya | a body of his own | **In the game**: Terrifying Screech, Sonic Screech, Guardian Swarm |
| Ulduan | Hodir | Hodur | a body of his own | **In the game**: Flash Freeze, Icicle, Frozen Blows |
| Ulduan | Thorim | Thorum | a body of his own | **In the game**: Chain Lightning, Unbalancing Strike, Lightning Charge |
| Ulduan | Freya | Freyja | a body of his own | **In the game**: Sunbeam, Nature's Fury, Allies of Nature |
| Ulduan | Mimiron | Mimeron | a body of his own | **In the game**: Shock Blast, Plasma Blast, Laser Barrage, Assault Bots |
| Ulduan | General Vezax | General Vezaks | a body of his own | **In the game**: Shadow Crash, Surge of Darkness, Searing Flames |
| Ulduan | Algalon the Observer | Algalan the Observer | a body of his own | **In the game**: Big Bang, Cosmic Smash, Quantum Strike, Living Constellations |
| Ulduan | Yogg-Saron | Yogg-Saran | a body of his own | **In the game**: Lunatic Gaze, Death Ray, Crusher Tentacles, Deafening Roar |
| The Trial of the Crusaders | Gormok the Impaler | Gormuk the Impaler | the magnataur's body, his own tusks, coat and weapon | **In the game**: Impale, Staggering Stomp, Rising Anger |
| The Trial of the Crusaders | Dreadscale | Dreadscayle | the jormungar's body, as in WoW | **In the game**: Molten Spew, Fire Spit, Burning Bile |
| The Trial of the Crusaders | Acidmaw | Acidmaugh | the jormungar's body, as in WoW | **In the game**: Acidic Spew, Acid Spit, Paralytic Toxin |
| The Trial of the Crusaders | Icehowl | Icehowle | a body of his own | **In the game**: Furious Charge, Massive Crash, Arctic Breath |
| The Trial of the Crusaders | Lord Jaraxxus | Lord Jaraxxas | a body of his own | **In the game**: Fel Fireball, Legion Flame, Infernal Eruption, Fel Lightning |
| The Trial of the Crusaders | Gorgrim Shadowcleave | Gorgrim Shadowcleeve | the players' orc | **In the game**: Death Grip, Icebound Strike, Death Coil, Champions of the Horde |
| The Trial of the Crusaders | Fjola Lightbane | Fjola Lightbain | a body of his own | **In the game**: Light Vortex, Surge of Light, Twin Spike |
| The Trial of the Crusaders | Eydis Darkbane | Eydis Darkbain | her sister's body in the dark, her own sword | **In the game**: Dark Vortex, Surge of Darkness, Twin Spike |
| The Trial of the Crusaders | Anub'arak | Anub'arakk the Traitor | Anub'arrak's body, as in WoW, in a paler shell | **In the game**: Impale, Leeching Swarm, Freezing Slash, Nerubian Burrowers |
| The Icecrown Citadell | Lord Marrowgar | Lord Marrowgarr | a body of his own | **In the game**: Bone Storm, Coldflame, Bone Spike Graveyard |
| The Icecrown Citadell | Lady Deathwhisper | Lady Deathwisper | a body of her own | **In the game**: Shadow Bolt, Death and Decay, Frostbolt Volley, Rise Up, Servants |
| The Icecrown Citadell | High Overlord Saurfang | High Overlord Saurfeng | the players' orc | **In the game**: Cleaving Rush, Rocket Artillery, Battle Fury, Reavers, Attack! |
| The Icecrown Citadell | Deathbringer Saurfang | Deathbringer Saurfeng | the players' orc | **In the game**: Blood Nova, Boiling Blood, Rune of Blood, Call Blood Beasts |
| The Icecrown Citadell | Festergut | Festergutt | a body of his own | **In the game**: Pungent Blight, Gaseous Blight, Vile Gas |
| The Icecrown Citadell | Rotface | Rotfayce | Festergut's body in his own colours, as in WoW | **In the game**: Slime Spray, Mutated Infection, Ooze Flood, Sticky Oozes |
| The Icecrown Citadell | Professor Putricide | Professor Putricyde | the players' Deathless | **In the game**: Malleable Goo, Choking Gas Bomb, Slime Puddle, Unstable Experiment |
| The Icecrown Citadell | Prince Valanar | Prince Valanarr | the Blood Prince's body | **In the game**: Kinetic Bomb, Empowered Shock Vortex, Invocation of Blood |
| The Icecrown Citadell | Prince Keleseth | Prince Kelseth | the Blood Prince's body, in his own colours | **In the game**: Shadow Lance, Shadow Resonance, Dark Nucleus |
| The Icecrown Citadell | Prince Taldaram | Prince Taldarim | the Blood Prince's body, in his own colours | **In the game**: Conjure Flame, Glittering Sparks, Vampire's Step |
| The Icecrown Citadell | Blood-Queen Lana'thel | Blood-Queen Lana'thell | a body of her own | **In the game**: Bloodbolt Whirl, Twilit Bloodbolt, Swarming Shadows, Vampiric Bite |
| The Icecrown Citadell | Sister Svalna | Sister Svalnar | the val'kyr's body, in her own colours | **In the game**: Impaling Spear, Caress of Death, Rise, Champions |
| The Icecrown Citadell | Sindragosa | Sindragossa | a body of her own | **In the game**: Frost Breath, Blistering Cold, Ice Tomb, Frostwing Brood |
| The Icecrown Citadell | The Lich King | The Lich King | the players' human | **In the game**: Remorseless Winter, Soul Reaper, Defile, Summon Val'kyr |
<!--raids-->

## Adding one

1. His pictures first: Classic in-game images of that one character (warcraft.wiki.gg), listed below. Never commit them.
2. His body: a coat in `scripts/guardian_tints.py` (and a `TINTS` row in `src/ui/models.ts`), or a build of his own as
   `scripts/blender/hogger.py`; his height in `HEIGHT`.
3. His row in `GUARDIANS`, with moves from his WoW abilities and helpers he'd have; his giver's words in `src/engine/story.ts`; his row in
   `docs/mechanics.md`. His quest, name, voice, clips and achievement follow from the row.

## Pictures each was made from

| Guardian | Images on warcraft.wiki.gg |
|---|---|
| Hogger | Hogger.jpg; Hogger - Dragonflight.png; Hogger - Dragonflight alpha.png; Hogger df concept and model.jpg |
| Stitches | StitchesCata.jpg; Stitches on the road.jpg; Stitches.jpg |
| King Bangalesh | King Bangalash.jpg |
| Son of Arugal | Son of Arugal.jpg |
| Fozrok | Fozruk.jpg |
| King Moshu | King Mosh.jpg |
| Vagosh | Vagash Stalking Amberstill Rams.jpg |
| Margul the Rager | Margol the Rager.jpg |
| Arikora | Arikara.jpg; Arikara Classic.jpg |
| Arra'cheya | Arra'chea.jpg |
| Brumeron | Brumeran.jpg |
| Oakscowl | Oakenscowl.jpg |
| Besselith | Besseleth.jpg |
| Murkydeep | Murkdeep.jpg |
| Edanna Hatetalon | Edana Hatetalon.jpg |
| Foe Reaper 4000 | Foe Reaper 4000.jpg; Foe Reaper 4000 BFA.jpg |
| Old Sooty | Ol' Sooty.jpg |
| Maggot-Eye | Maggot Eye.jpg |
| Zaricotle | Zaricotl.jpg; Zaricotl BfA.jpg |
| Volchun | Volchan.jpg; Volchan new.jpg |
| Deadwind Twinmage | Deadwind Ogre Mage.jpg |
| Sharp Talon | Sharptalon.jpg |
| Zalazain | Zalazane.jpg; Zalazane at His Downfall.jpg; Zalazane2.JPG |
| Emberstrive | Emberstrife.jpg |
| Deathclaspe | Deathclasp.jpg |
| Azuregus | Azuregos2.jpg; Azuregosandspirit.jpg |
| Lord Banehallow | Lord Banehollow.jpg; Lord Banehollow (Broken Shore).jpg |
| Mutanus the Devourer | Mutanus the Devourer.jpg |
| Shade of Eranicus | Shade of Eranikus.jpg |
| Alzzin the Wildshaper | Alzzin the Wildshaper.jpg |
| Balnazzer | Balnazzar2.jpg; Balnazzar Legion.jpg |
| Overlord Wyrmthalek | Wyrmthalak.jpg |
| Somnis | Somnus.jpg |
| Edwin VanCleeve | Edwin VanCleef.jpg (Classic, in game: the primary); Exquisite Costume Set Edwin VanCleef.jpg; Memory of VanCleef.jpg |
| Herod | Herod.jpg (Classic, in game: the primary); Statue Herod Boss Pose.png |
| Archmage Arugal | Archmage Arugal.jpg (the primary); Old Arugal.jpg; Arugal and Vincent.jpg; Shade of Arugal (Grizzly Hills).jpg |
| General Drakkisath | General Drakkisath.jpg (Classic, in game: the primary); Drakkisath.png; Statue Drakkisath Pose.png |
| Bazil Thredd | Bazil Thredd.jpg (Classic, in game: the primary) |
| Caliph Scorpidstinger | Caliph Scorpidsting.jpg (in game: the primary) |
| Nathanus Blightcaller | the Classic model (ragged undead ranger); the Legion model is a different look and was set aside, asked of Steve on a card |
| Arcanist Doane | Arcanist Doan.jpg (Classic, in game: the primary) |
| High Inquisitor Whitemayne | Whitemane.jpg (Classic, in game: the primary) |
| Darkmaster Gandeling | Darkmaster Gandling.jpg (Classic, in game: the primary); the Winter Veil and Andorhal pictures of the same model |
| Gath'Ilzog | Gath'Ilzogg.jpg (Classic, in game: the primary); Gath'Ilzogg new.jpg is a later remake and was set aside |
| Chieftain Nek'rosk | Chieftain Nek'rosh.jpg (Classic, in game: the primary) |
| Warlord Krom'zer | Warlord Krom'zar.jpg (in game: the primary). He is a centaur, not an orc |
| Mug'thul | Mug'thol (original).jpg (Classic, in game: the primary); Mugthol.jpg and Mug'thol.jpg are later remakes and were set aside |
| King Gordokk | King Gordok.jpg (Classic, in game: the primary); Statue KingGordok Boss Pose.png |
| Taragamon the Hungerer | Taragaman the Hungerer.jpg (in game: the primary) |
| Helculer | Helcular.jpg, Helcular's Remains.jpg (in game: the primaries); Helcular alive.jpg |
| Bloodmage Thalnus | Bloodmage Thalnos.jpg (Classic, in game: the primary); Statue BloodmageThalnos Pose.png |
| Chief Ukorz Sandscalpe | Chief Ukorz Sandscalp.jpg (Classic, in game: the primary) |
| Charlgah Razorflank | Charlga Razorflank2.jpg (in game: the primary); Statue Charlga Pose.png |
| Emperor Dagran Thaurisson | Emperor Dagran Thaurissan.jpg (in game: the primary); Statue Thaurissan Boss Pose.png |
| Prince Tortheldrim | Tortheldrin.jpg (Classic, in game: the primary) |
| Araj the Summoner | Araj the Summoner.png (Classic, in game: the primary) |
| Amnennar the Coldbringer | Amnennar.jpg (Classic, in game: the primary) |
| Lord Kazzek | Old Lord Kazzak.jpg (Classic, in game: the primary) |
| Lord Azrethok | Lord Azrethoc (original).jpg (Classic, in game: the primary) |
| Mekgineer Thermaplugg | Mekgineer Thermaplugg.jpg, Mekgineer Thermaplugg closeup.jpg, Thermaplugg Without Machine.jpg (Classic, in game: the primaries) |
| Vile Priestess Hex | no picture of her is known; Vilebranch Shadowcaster.jpg (in game, a caster of her own tribe) stands in |
| Omen | Omen.jpg (in game: the primary); Minion of Omen.jpg |
| Aku'mei | Aku'mai.jpg (Classic, in game: the primary); Aku'mai SoD.jpg |
| Archaedus | Archaedas.png (Classic, in game, brightened to read it: the primary) |
| Princess Theradris | Theradras.jpg, Theradras and Zaetar's Grave.jpg (Classic, in game: the primaries) |
| Baron Rivendere | Baron Rivendare.jpg, Rivendare2.jpg, Baron Rivendare (Naxxramas).jpg (in game: the primaries) |
| Vazrudan the Herald | Vazruden the Herald.jpg; Nazan.jpg |
| Keli'dun the Breaker | Keli'dan the Breaker.jpg |
| Warchief Kargoth Bladefist | Warchief Kargath Bladefist.jpg; Kargath Bladefist.jpg |
| Quagmirrun | Quagmirran.jpg |
| The Blackened Stalker | The Black Stalker.jpg |
| Warlord Kalithrash | Warlord Kalithresh.jpg |
| Nexus-Prince Shaffer | Nexus-Prince Shaffar.jpg |
| Exarch Maladar | Exarch Maladaar.jpg |
| Talon King Ikkis | Ikiss.jpg |
| Murmer | Murmur.jpg |
| The Epoch Hunter | Epoch Hunter.jpg |
| Aeonis | Aeonus.jpg |
| Pathalion the Calculator | Image of Pathaleon.jpg |
| Warpsplintered | Warp Splinter.jpg |
| Harbinger Skyrisse | Harbinger Skyriss.jpg |
| Kael'thos Sunstrider | Kael'thas Sunstrider.jpg |
| Ingvarr the Plunderer | Ingvar the Plunderer.jpg |
| King Ymirron | King Ymiron.jpg |
| Keristrassa | Keristrasza.jpg |
| Ley-Guardian Eregoss | Ley-Guardian Eregos.jpg |
| Anub'arrak | Anub'arak.jpg |
| Herald Volazz | Herald Volazj.jpg |
| The Prophet Tharron'ja | The Prophet Tharon'ja.jpg |
| Cyanigossa | Cyanigosa.jpg |
| Gal'darrah | Gal'darah.jpg |
| Sjonnirr the Ironshaper | Sjonnir The Ironshaper.jpg |
| Lokken | Loken.jpg |
| Mal'Gannis | Mal'Ganis.jpg |
| The Blackest Knight | The Black Knight.jpg |
| Devourer of the Souls | Devourer of Souls.jpg |
| Scourgelord Tyrannuss | Scourgelord Tyrannus.jpg |
| Marwynn | Marwyn.jpg |
| Lord Marrowgarr | Lord_Marrowgar.jpg |
| Lady Deathwisper | Lady_Deathwhisper.jpg |
| High Overlord Saurfeng | Saurfang_ICC.jpg |
| Deathbringer Saurfeng | Deathbringer_Saurfang.jpg |
| Festergutt | Festergut.jpg |
| Rotfayce | Rotface.jpg |
| Professor Putricyde | Professor_Putricide.jpg |
| Prince Valanarr | Prince_Valanar.jpg |
| Prince Kelseth | Prince_Keleseth.jpg |
| Prince Taldarim | Prince_Taldaram.jpg |
| Blood-Queen Lana'thell | Blood_Queen_Lana_thel__tactics_.jpg |
| Sister Svalnar | Sister_Svalna.jpg |
| Sindragossa | Sindragosa__tactics_.jpg |
| The Lich King | Lich_King_HoR.jpg |
| Gormuk the Impaler | Gormok_the_Impaler.jpg |
| Dreadscayle | Dreadscale.jpg |
| Acidmaugh | Acidmaw.jpg |
| Icehowle | Icehowl.jpg |
| Lord Jaraxxas | Lord_Jaraxxus.jpg |
| Gorgrim Shadowcleeve | Gorgrim_Shadowcleave.jpg |
| Fjola Lightbain | Fjola_Lightbane.jpg |
| Eydis Darkbain | Eydis_Darkbane.jpg |
| Anub'arakk the Traitor | Anub_arak.jpg |
| Flame Leviathon | u_levi.jpg |
| Ignus the Furnace Master | Ignis_the_Furnace_Master.jpg |
| Razorscail | Razorscale.jpg |
| XT-002 Deconstructer | XT_002_Deconstructor.jpg |
| Steelbreacher | Steelbreaker.jpg |
| Runemaster Molgeym | Runemaster_Molgeim.jpg |
| Stormcaller Brundur | Stormcaller_Brundir.jpg |
| Kolagarn | Kologarn.jpg |
| Auriya | Auriaya.jpg |
| Hodur | Hodir.jpg |
| Thorum | Thorim.jpg |
| Freyja | Freya.jpg |
| Mimeron | Mimiron.jpg |
| General Vezaks | General_Vezax.jpg |
| Algalan the Observer | Algalon_the_Observer.jpg |
| Yogg-Saran | Yogg-Saron.jpg |
| Tenebrun | Tenebron.jpg |
| Shadrun | Tenebron.jpg |
| Vesperun | Tenebron.jpg |
| Sarthareon | Sartharion.jpg |
| Malygus the Spell-Weaver | Malygos.jpg |
| Koralan the Flame Watcher | Koralon_the_Flame_Watcher.jpg |
| Emalan the Storm Watcher | Emalon_the_Storm_Watcher.jpg |
| Toravan the Ice Watcher | Toravon_the_Ice_Watcher.jpg |
| Archavan the Stone Watcher | Archavon_the_Stone_Watcher.jpg |
| Saviana Rageflame | Saviana_Ragefire.jpg |
| Balthurus the Warborn | Baltharus_the_Warborn.jpg |
| General Zarithrion | General_Zarithrian.jpg |
| Haleon the Twilight Destroyer | Halion.jpg |
| Akil'zonn | Akilzon_ig.jpg |
| Nalorrak | Nalorakk_ig.jpg |
| Jan'allai | Janalai_ig.jpg |
| Halazzii | Halazzi_ig.jpg |
| Hex Lord Malacrasse | Malacrass_ig.jpg |
| Zul'jinn | Zuljin_ig.jpg |
| Kalecgoss | Kalecgos_ig.jpg |
| Sathrovar the Corruptor | Sathrovarr_ig.jpg |
| Brutalluss | Brutallus.jpg |
| Felmist | Felmyst.jpg |
| Grand Warlock Alythes | Grand_Warlock_Alythess.jpg |
| Lady Sacrolashe | Lady_Sacrolash.jpg |
| M'uruu | Muru_ig.jpg |
| Entropiuss | Entropius.jpg |
| Kil'jaedenn the Deceiver | Kiljaeden_ig.jpg |
| High Warlord Naj'entos | Najentus_ig.jpg |
| Supremos | Supremus_ig.jpg |
| Shade of Akamma | Akama.jpg |
| Terron Gorefiend | Teron_ig.jpg |
| Gurtog Bloodboil | Gurtogg_ig.jpg |
| Reliquary of the Lost Soul | Reliquary_ig.jpg |
| Mother Shahrazz | Shahraz_ig.jpg |
| Gathyos the Shatterer | Gathios_the_Shatterer.jpg |
| High Nethermancer Zerevorr | High_Nethermancer_Zerevor.jpg |
| Lady Malanda | Lady_Malande.jpg |
| Verras Darkshadow | Veras_Darkshadow.jpg |
| Illidann Stormrage | Illidan_ig.jpg |
| Hydros the Unstable | Hydross_the_Unstable.jpg |
| The Lurker Beneath | Lurker_ig.jpg |
| Leotheros the Blind | Leo_ig.jpg |
| Fathom-Lord Karathros | Fathom_Lord_Karathress.jpg |
| Morogrimm Tidewalker | Morogrim_Tidewalker.jpg |
| Lady Vashje | Vashj_ig.jpg |
| Al'arr, the Phoenix God | Alar_ig.jpg |
| The Void Reaver | Void_Reaver.jpg |
| High Astromancer Solarien | Solarian_ig.jpg |
| Thaladrid the Darkener | Thaladred_the_Darkener.jpg |
| Lord Sanguinor | Lord_Sanguinar.jpg |
| Grand Astromancer Capernia | Grand_Astromancer_Capernian.jpg |
| Master Engineer Telonikus | Master_Engineer_Telonicus.jpg |
| Prince Kael'thos | Kael_thas_Sunstrider.jpg |
| Rage Winterchille | Winterchill_ig.jpg |
| Anetherion | Anetheron.jpg |
| Kaz'roggal | Kazrogal_ig.jpg |
| Azgalorr | Magth_ig.jpg |
| Archimonde the Defiler | Archimonde_ig.jpg |
| Hyakkis the Lurker | Hyakiss_the_Lurker.jpg |
| Shadikkith the Glider | Shadikith_the_Glider.jpg |
| Rokadd the Ravager | Rokad_the_Ravager.jpg |
| Attumenn the Huntsman | Attumen_the_Huntsman.jpg |
| Moroess | Moroes.jpg |
| Maiden of Virtues | Maiden_of_Virtue.jpg |
| The Big Bad Wolf | The_Big_Bad_Wolf.jpg |
| The Crone | The_Crone.jpg |
| Romullo and Julianna | Romulo.jpg |
| The Curator | Curator_ig.jpg |
| The Shade of Arann | Shade_of_Aran.jpg |
| Terestian Illhooff | Terestian_Illhoof.jpg |
| Netherspight | Netherspite.jpg |
| Warchief Blackhande | Warchief_Blackhand.jpg |
| Nightbayne | Nightbane.jpg |
| Prince Malchezzar | Malchezaar.jpg |
| Kroshh Firehand | Krosh_Firehand.jpg |
| Olmm the Summoner | Olm_the_Summoner.jpg |
| Kigler the Crazed | Kiggler_the_Crazed.jpg |
| Blindeyes the Seer | Blindeye_the_Seer.jpg |
| High King Maulgarr | High_King_Maulgar.jpg |
| Gruull the Dragonkiller | Gruul_ig.jpg |
| Magtheridonn | Magth_ig.jpg |
| Anub'Rekkan | Anub_Rekhan.jpg |
| Grand Widow Faerlinna | Grand_Widow_Faerlina.jpg |
| Maexna | Maexxna.jpg |
| Nothh the Plaguebringer | Noth_the_Plaguebringer.jpg |
| Heigann the Unclean | Heigan_the_Unclean.jpg |
| Lothebb | Loatheb.jpg |
| Instructor Razuvius | Instructor_Razuvious.jpg |
| Gothikk the Harvester | Gothik_the_Harvester.jpg |
| Thane Korth'azzar | Thane_Korth_azz.jpg |
| Lady Blaumeuxx | Lady_Blaumeux.jpg |
| Sir Zelliek | Sir_Zeliek.jpg |
| Baron Rivenderre | Baron_Rivendare.jpg |
| Patchwerck | Patchwerk.jpg |
| Grobulus | Grobbulus.jpg |
| Glutt | Gluth.jpg |
| Stalaggh | Stalagg.jpg |
| Feugenn | Feugen.jpg |
| Thadius | Thaddius_in-game.jpg |
| Saphiron | Sapphiron.jpg |
| Kel'Thuzar | Kel_Thuzad.jpg |
| High Priest Venoxiss | High_Priest_Venoxis.jpg |
| High Priestess Jeklikk | High_Priestess_Jeklik.jpg |
| High Priestess Mar'lii | High_Priestess_Mar_li.jpg |
| High Priest Thekall | High_Priest_Thekal.jpg |
| High Priestess Arlock | High_Priestess_Arlokk.jpg |
| Bloodlord Mandokirr | Bloodlord_Mandokir.jpg |
| Gri'lekk | Gri_lek.jpg |
| Hazza'rahh | Hazza_rah.jpg |
| Renatakki | Renataki.jpg |
| Gahz'rankaa | Gahz_ranka.jpg |
| Jin'doo the Hexxer | Jin_do_the_Hexxer.jpg |
| Hakkarr the Soulflayer | Hakkar.jpg |
| Kurrinnaxx | Kurinnaxx.jpg |
| General Rajaxxe | General_Rajaxx.jpg |
| Moamm | Moam.jpg |
| Burru the Gorger | Buru_the_Gorger.jpg |
| Ayamisse the Hunter | Ayamiss_the_Hunter.jpg |
| Ossirrian the Unscarred | Ossirian_the_Unscarred.jpg |
| The Prophet Skerram | Prophet_Skeram.jpg |
| Lord Krii | Lord_Kri.jpg |
| Princess Yauji | Princess_Yauj.jpg |
| Vemme | Vem.jpg |
| Battleguard Sarturra | Battleguard_Sartura.jpg |
| Fankriss the Unyeilding | Fankriss_the_Unyielding.jpg |
| Visciduss | Viscidus.jpg |
| Princess Huhurann | Princess_Huhuran.jpg |
| Emperor Vek'nilosh | Emperor_Vek_nilash.jpg |
| Emperor Vek'lorr | Emperor_Vek_lor.jpg |
| Ouroe | Ouro.jpg |
| C'Thunn | cthunA.jpg |
| Lucifronn | Lucifron.jpg |
| Magmadarr | Magmadar.jpg |
| Gehennash | Gehennas.jpg |
| Gharr | Garr.jpg |
| Baron Geddonn | Baron_Geddon.jpg |
| Shazrah | Shazzrah.jpg |
| Sulfuronn Harbinger | Sulfuron_Harbinger.jpg |
| Golemmag the Incinerator | Golemagg_the_Incinerator.jpg |
| Majordomo Executis | Majordomo_Executus.jpg |
| Ragnarros the Firelord | Ragnaros.jpg |
| Razorgorr the Untamed | Razorgore_the_Untamed.jpg |
| Vaelastrass the Corrupt | Vaelastrasz_the_Corrupt.jpg |
| Broodlord Lashlayar | Broodlord_Lashlayer.jpg |
| Firemawe | Firemaw.jpg |
| Ebonrocc | Ebonroc.jpg |
| Flamegorr | Flamegor.jpg |
| Chromaggos | Chromaggus.jpg |
| Nefarion | Nefarian.jpg |
| Onyxea | Onyxia.jpg |
