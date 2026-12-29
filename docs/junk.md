# Grey junk

Steve, 2026-12-28: "Do a census of wow junk and match ours - both item types and their icons".

Every grey is one of WoW's own, by its exact name, left by the mobs that leave it there, with its own WoW picture painted our way. Rules and worth: `docs/mechanics.md`, Grey junk.

## The census

- **WoW has 868 greys that are no gear**, Classic to Wrath (cmangos's databases). Its creatures leave 571: 538 on their bodies, 33 more only in their pockets. The rest are quest leftovers, vendors' and things never put in. Grey weapons and armour are left out: ours give gear by our own rules.
- **Ours were 39 made-up names on 17 pictures**, by a mob's family alone. Now **481 of WoW's on 205 pictures**; the other 90 are left only by creatures we haven't, or too seldom to matter (under 1.5% of what a body leaves).
- **Every zone, dungeon and raid**: 1,789 kinds of mob in 143 places. 1,218 leave what WoW's creature of that name does; 557, whose namesake leaves none in the lists, what the three of their kind nearest its level do; 14 what all of their type do. Bosses, rares and villains the same.
- **Pictures**: each item's from its page on warcraft.wiki.gg, or another item's of the same look. For 153 nothing but the page says so. WoW gives some odd ones (a Rabbit's Foot is blue claws, a Chew Toy an eyeball), and so do we.

## How it's made

| What | Where |
|---|---|
| WoW's loot, ours, and one from the other | `scripts/junk/loot.py`, `dump.ts`, `make.py` (which writes `src/engine/junkList.ts` and the list below) |
| Which picture each has | `scripts/junk/icons.txt` |
| The pictures | `scripts/icons/junk.py`, a recipe each; `python3 scripts/icons/paint.py junk` into `public/junk/` |
| Which one falls; old names in saves | `src/engine/junk.ts` |

A new mob, or a new place, needs `make.py` run again (`gear.test.ts` fails if a mob has none). WoW's pictures are only for looking at and never go in this repo.

## The list

| Junk | WoW's picture | Left by, most often |
|---|---|---|
| A Frayed Knot | `misc_bandage_06` | Darnassian Scout, Defias Thug, Tirisfal Farmer, Leper Gnome |
| A Gnome Effigy | `misc_idol_02` | Hellfire Channeler, Bonechewer Scavenger, Gan'arg Servant, Forge Camp Legionnaire |
| A Jack 'o Lantern | `misc_food_59` | Raging Skeleton, Angered Skeleton, Skeletal Berserker, Skeletal Guardian |
| A Pretty Rock | `ore_copper_01` | Drywhisker Kobold, Drywhisker Surveyor, Lost One Hunter, Razorfen Battleguard |
| A Steamy Romance Novel | `misc_book_03` | Firewing Bloodwarder, Firewing Defender, Ethereal Arcanist, Shadowy Executioner |
| A Steamy Romance Novel: Forbidden Love | `misc_book_09` | Dark Necromancer, Iron Rune Binder, Ring-Lord Sorceress, Iron Rune Sage |
| A Thoroughly Read Copy of "Nat Pagle's Extreme' Anglin." | `misc_book_03` | Petrified Treant, Irontree Stomper, Timberling Bark Ripper, Shadethicket Bark Ripper |
| A Very Pretty Rock | `ore_copper_01` | Magmoth Forager, Unbound Trickster, Icemane Yeti, Snowblind Follower |
| Aboriginal Carvings | `misc_idol_01` | Shaleskin Flayer, Ashtongue Warrior, Ashtongue Shaman, Murkblood Raider |
| Acid-Drenched Fangs | `misc_monsterfang_02` | Crystalweb Weaver, Trapdoor Crawler, Crypt Reaver, Venom Stalker |
| Aged Horn | `misc_bone_06` | Elekk Demolisher, Wild Elekk, Shardhorn Rhino, Wooly Rhino Bull |
| An Exotic Cookbook | `misc_book_03` | Jaedenar Enforcer, Smolderthorn Axe Thrower, Gordok Brute, Mossflayer Zombie |
| Ancient Armor Fragment | `misc_armorkit_06` | Qiraji Mindslayer, Swarmguard Needler |
| Ancient Hero's Skull | `misc_bone_orcskull_01` | Flesh Hunter, Glob of Viscidus |
| Ancient Tablet | `misc_stonetablet_03` | Sandfury Blood Drinker, Sandfury Shadowcaster |
| Armored Carapace | `misc_monsterspidercarapace_01` | Fjord Crawler |
| Armored Chitin | `shoulder_04` | Vile Scarab, Qiraji Warrior, Vekniss Drone, Skittering Swarmer |
| Aromatic Basilisk Skin | `misc_monsterscales_01` | Lurking Basilisk |
| Articulated Talon | `spell_nature_natureswrath` | Dragonbone Condor, Emerald Skytalon, Carrion Condor, Brood of Nozdormu |
| Autographed Picture of Foror & Tigule | `scroll_10` | bosses, rares and villains only |
| Azuredeep Shards | `misc_gem_sapphire_03` | Lesser Water Elemental, Cresting Exile, Corrupt Water Spirit, Muck Splash |
| Banded Stone | `stone_14` | Crystalline Ice Giant, En'kilah Gargoyle, Niffelem Frost Giant, Wildervar Sentry |
| Barbed Fang | `misc_bone_08` | Drakkari Bat, Scourged Flamespitter, Darkclaw Bat, Agitated Orc Spirit |
| Barbed Leg | `misc_ahnqirajtrinket_02` | Shimmerwing Moth, Nethermine Burster, Royal Teromoth, Greater Crust Burster |
| Basilisk Heart | `misc_organ_01` | Redstone Crystalhide, Glasshide Gazer, Ironjaw Basilisk |
| Basilisk Liver | `misc_organ_05` | Marshrock Threshalisk, Dampscale Basilisk, Ironspine Gazer |
| Basilisk Scale | `misc_monsterscales_11` | Blackened Basilisk |
| Basilisk Venom | `misc_slime_01` | Redstone Crystalhide |
| Basilisk Venom Sac | `misc_organ_06` | Craghide Basilisk, Scalded Basilisk |
| Bat Ear | `misc_ear_nightelf_01` | Monstrous Plaguebat, Noxious Plaguebat, Vampiric Duskbat |
| Bat Heart | `misc_organ_06` | Greater Kraul Bat, Kraul Bat, Shrike Bat, Vampiric Duskbat |
| Beady Eye Stalk | `misc_eye_01` | Tide Crawler, Shore Crawler |
| Bear Gall Bladder | `misc_organ_02` | Gray Bear, Ashenvale Bear, Vicious Gray Bear |
| Bear Jaw | `misc_bone_09` | Ironfur Bear, Shardtooth Bear, Angerclaw Bear, Diseased Grizzly |
| Bear Organ | `misc_food_17` | Ironfur Bear, Shardtooth Bear, Angerclaw Bear, Diseased Grizzly |
| Beaten Talon | `spell_nature_natureswrath` | Bonelasher, Bonestripper Buzzard |
| Bent Antenna | `misc_monstertail_03` | Royal Blue Flutterer |
| Bent Basilisk Fang | `misc_monsterfang_01` | Lurking Basilisk |
| Bent House Key | `misc_key_07` | Ring-Lord Sorceress, Mage Hunter Ascendant, Drakkari Guardian, Twilight Darkcaster |
| Bent Ivory Tusk | `misc_bone_05` | Emaciated Mammoth, Emaciated Mammoth Calf, Wooly Mammoth, Stoic Mammoth |
| Bent Raptor Talon | `misc_monsterclaw_06` | Ravasaur |
| Bent Spoon | `misc_shovel_01` | Undead Excavator, Ravenclaw Guardian, Rot Hide Brute, Ravenclaw Slave |
| Black Stone | `misc_stonetablet_02` | Obsidian Destroyer, Obsidian Eradicator, Anubisath Sentinel, Anubisath Guardian |
| Blighted Fungus | `mushroom_09` | Fungal Giant, Marsh Lurker, Underbog Lurker, Underbog Colossus |
| Blood Soaked Tail | `misc_monstertail_03` | Stonescythe Ambusher, Crystal Flayer |
| Blood-Gorged Thorn | `misc_herb_04` | Emerald Lasher, Servant of Freya |
| Blood-Soaked Raptor War Feather | `feather_15` | Ravasaur |
| Bloody Bat Fang | `misc_monsterfang_01` | Vile Bat |
| Bloody Bear Paw | `misc_monsterclaw_04` | Gray Bear, Vicious Gray Bear, Ashenvale Bear, Ferocious Grizzled Bear |
| Bloody Fang | `misc_monsterfang_01` | Dark Worg, Bloodmaul Dire Wolf, Timber Worg, Shattered Hand Warhound |
| Bloody Leather Boot | `boots_04` | Dreadmaw Crocolisk |
| Bloody Snout | `misc_head_quillboar_01` | Domesticated Felboar, Shard-Hide Boar, Hulking Helboar |
| Bloody Spider Fang | `misc_monsterfang_01` | Ridgespine Stalker, Nerub'ar Skitterer, Warp Stalker |
| Brain Coral | `spell_nature_mentalquickness` | Ruins Dweller |
| Bright Eyeball | `misc_eye_01` | Crag Stalker, Needles Cougar, Feral Mountain Lion |
| Brilliant Feather | `feather_04` | Sunblade Dragonhawk, Bladewing Bloodletter, Shadowwing Owl, Ravenous Windroc |
| Brilliant Scale | `misc_monsterscales_01` | Murk Spitter, Rogue Vale Screecher, Chillwind Ravager, Mistwing Rogue |
| Bristly Tail Hair | `misc_monstertail_01` | Longneck Grazer, Dappled Stag, Tundra Ram, Frosthorn Ram |
| Bristly Whisker | `misc_monstertail_03` | Mountain Lion, Shadowmaw Panther, Ridge Huntress, Shadow Panther |
| Brittle Dragon Bone | `misc_bone_10` | Dreaming Whelp, Crimson Whelp, Nightmare Whelp |
| Brittle Horn | `misc_bone_06` | Clefthoof Calf, Decrepit Clefthoof, Clefthoof Bull |
| Brittle Molting | `misc_monsterscales_02` | Deviate Viper, Deviate Dreadfang, Thunderhawk Cloudscraper, Elder Cloud Serpent |
| Brittle Skull | `misc_bone_orcskull_01` | Blistering Oozeling, Glob of Viscidus |
| Broken Antenna | `misc_monstertail_03` | Vale Moth |
| Broken Antler | `misc_bone_04` | Moongraze Stag, Wild Buck, Zhevra Runner, Antlered Courser |
| Broken Arrow | `ammo_arrow_01` | Sap Beast, Irradiated Slime, Forest Ooze, Tar Lurker |
| Broken Basilisk Teeth | `misc_bone_07` | Blackened Basilisk |
| Broken Bat Fang | `misc_bone_08` | Vile Bat |
| Broken Binding Bracer | `bracer_10` | Arugal's Voidwalker, Shadow Sprite, Enslaved Minion, Void Sentry |
| Broken Bloodstained Bow | `weapon_bow_05` | Bloodtalon Taillasher, Sunscale Screecher |
| Broken Boar Tusk | `misc_bone_05` | Elder Mottled Boar, Stonetusk Boar, Crag Boar, Young Goretusk |
| Broken Boot Knife | `throwingknife_02` | Blackrock Outrunner, Stonesplinter Skullthumper, Mo'grosh Ogre, Mo'grosh Shaman |
| Broken Electro-lantern | `misc_lantern_01` | Venture Co. Tinkerer, Venture Co. Foreman, Venture Co. Enforcer, Venture Co. Taskmaster |
| Broken Elemental Bracer | `bracer_07` | Befouled Water Elemental, Cresting Exile, Corrupt Water Spirit, Boiling Elemental |
| Broken Fang | `misc_bone_08` | Volatile Mutation, Ragged Timber Wolf, Ragged Scavenger, Young Forest Bear |
| Broken Mirror | `misc_spyglass_03` | Skeletal Warder, Skeletal Horror, Cursed Marine, Mannoroc Lasher |
| Broken Obsidian Club | `mace_01` | Zul'Farrak Zombie |
| Broken Power Core | `misc_gem_diamond_03` | Arcane Reaver, Arcane Protector, Crystalcore Sentinel, Promenade Sentinel |
| Broken Ravager Carapace | `shield_24` | Ravager Specimen |
| Broken Ravager Claw | `misc_ahnqirajtrinket_02` | Ravager Specimen |
| Broken Ravager Fang | `misc_bone_08` | Ravager Specimen |
| Broken Scorpid Leg | `misc_monsterspidercarapace_01` | Clattering Scorpid, Cleft Scorpid, Spire Scorpid, Deathlash Scorpid |
| Broken Silithid Chitin | `misc_monsterscales_17` | Hive'Ashi Worker, Hive'Zora Wasp, Hive'Zora Reaver, Hazzali Stinger |
| Broken Skull | `misc_bone_orcskull_01` | Congealed Void Horror, Creeping Ooze, Black Blood of Draenor, Seeping Sludge |
| Broken Spear | `spear_05` | bosses, rares and villains only |
| Broken Vine | `misc_herb_15` | Root Trapper, Deviate Lasher |
| Broken Weapon | `ability_warrior_sunder` | Embalming Slime, Swamp Ooze, Saturated Ooze, Noxious Slime |
| Broken Wishbone | `misc_bone_10` | Witchwing Slayer, Raging Moonkin, Foreststrider, Greater Plainstrider |
| Bubbling Green Ichor | `ability_creature_poison_06` | Embalming Slime, Volatile Ooze, Living Decay, Vile Slime |
| Bug Eye | `misc_eye_01` | Night Web Spider, Webwood Spider |
| Burning Pitch | `ammo_firetar` | Magma Elemental, Scorching Elemental, Entropic Beast, Blazing Fireguard |
| Buzzard Beak | `misc_birdbeck_01` | Mountain Buzzard, Sky Shadow, Dire Condor |
| Buzzard Feather | `feather_02` | Mountain Buzzard |
| Buzzard Talon | `misc_monsterclaw_01` | Dread Swoop, Fire Roc, Mesa Buzzard, Elder Mesa Buzzard |
| Caustic Claw | `misc_monsterclaw_02` | Enslaved Proto-Drake, Proto-Drake, Wild Wyrm, Iceborn Proto-Drake |
| Charged Scale | `misc_monsterscales_02` | Cliff Stormer, Thunder Lizard |
| Chew Toy | `misc_eye_01` | Wretched Zombie, Rattlecage Skeleton, Wailing Ancestor, Rot Hide Gnoll |
| Chipped Bear Tooth | `misc_bone_08` | Elder Black Bear, Grizzled Brown Bear, Thistle Bear, Ferocious Grizzled Bear |
| Chipped Boar Tusk | `misc_bone_04` | Young Goretusk, Great Goretusk, Crag Boar, Mangy Mountain Boar |
| Chipped Claw | `misc_bone_06` | Volatile Mutation, Ragged Scavenger, Ragged Timber Wolf, Young Forest Bear |
| Chipped Gorilla Tooth | `misc_bone_08` | bosses, rares and villains only |
| Chipped Ivory Tusk | `misc_bone_05` | Mammoth Calf |
| Chipped Ravager Carapace | `shield_24` | bosses, rares and villains only |
| Chipped Ravager Claw | `misc_ahnqirajtrinket_02` | bosses, rares and villains only |
| Chunk of Flesh | `misc_food_16` | Rotten Ghoul |
| Clean Fishbones | `misc_bone_02` | Tide Crawler, Stinkhorn Striker, Skittering Crawler, Surf Crawler |
| Coagulated Slime | `misc_slime_01` | bosses, rares and villains only |
| Coarse Bear Tail | `misc_monstertail_07` | Icepaw Bear, Hyldsmeet Warbear |
| Colossal Jaws | `misc_bone_07` | Mangal Crocolisk, Ravenous Jaws, Bittertide Hydra, Stranded Thresher |
| Condensed Mana Fragment | `misc_gem_diamond_03` | Arcane Feedback |
| Connective Tissue | `misc_organ_06` | Mutant Horror, Fleshfiend, Fear Fiend, Blood Beast |
| Corrosive Ichor | `misc_slime_01` | Blistering Oozeling, Glob of Viscidus |
| Cracked Bill | `misc_birdbeck_01` | Dire Condor, Bloodfeather Harpy, Windfury Matriarch, Dustwind Harpy |
| Cracked Boar Tusk | `misc_bone_05` | bosses, rares and villains only |
| Cracked Dragon Molting | `misc_monsterscales_04` | Blink Dragon |
| Cracked Egg Shells | `egg_04` | Mutated Owlkin, Crazed Dragonhawk, Taloned Swoop, Timberstrider |
| Cracked Horn | `misc_bone_06` | Wooly Rhino Calf, Shardhorn Rhino |
| Cracked Pottery | `egg_04` | Zul'Farrak Zombie |
| Cracked Ravager Carapace | `shield_24` | Enraged Ravager |
| Cracked Ravager Claw | `misc_ahnqirajtrinket_02` | Enraged Ravager |
| Cracked Ravager Fang | `misc_bone_08` | Enraged Ravager |
| Cracked Silithid Shell | `misc_monsterspidercarapace_01` | Silithid Grub, Silithid Creeper |
| Creeping Moss | `misc_herb_06` | Bog Giant, Underbog Lurker, Fungal Giant, Marsh Lurker |
| Crimson Lotus | `misc_herb_19` | Burning Blade Reaver, Dark Strand Enforcer, Searing Blade Enforcer, Syndicate Wizard |
| Crocolisk Tail | `misc_food_meat_raw_10` | Barbscale Crocolisk, Amani Crocolisk, Zulian Crocolisk |
| Crocolisk Tooth | `misc_monsterfang_01` | Amani Crocolisk, Barbscale Crocolisk, Zulian Crocolisk |
| Crooked Cog | `misc_gear_07` | Mechagnome Laborer, Library Guardian, Venture Co. Shredder, Sneed's Shredder |
| Crooked Fang | `misc_bone_08` | Kirin'Var Apprentice, Phantom Guest, Spectral Patron, Spectral Performer |
| Crude Pocket Watch | `misc_pocketwatch_03` | Witherbark Headhunter, Boulderfist Shaman, Crushridge Ogre, Crushridge Mage |
| Crushed Elemental Bracer | `bracer_07` | Befouled Water Elemental, Cresting Exile, Corrupt Water Spirit, Boiling Elemental |
| Crusted Bandages | `misc_bandage_08` | Zul'Farrak Zombie |
| Crystal Fragments | `misc_gem_emeraldrough_01` | Son of Corok |
| Crystalized Stone | `misc_gem_flamespessarite_03` | bosses, rares and villains only |
| Crystalized Stone Chips | `misc_gem_flamespessarite_01` | bosses, rares and villains only |
| Crystallized Mana Shard | `misc_gem_diamond_02` | Arcane Feedback |
| Curved Basilisk Claw | `misc_monsterclaw_02` | Saltstone Crystalhide, Gritjaw Basilisk, Sul'lithuz Broodling, Jadespine Basilisk |
| Curved Raptor Talon | `misc_monsterclaw_02` | Highland Strider, Stranglethorn Raptor, Highland Razormaw |
| Curved Yellow Bill | `misc_birdbeck_02` | Thunderhead Hippogryph, Razorbeak Gryphon, Frayfeather Hippogryph |
| Damaged Elemental Bracer | `bracer_07` | Befouled Water Elemental, Cresting Exile, Corrupt Water Spirit, Boiling Elemental |
| Damaged Hoof | `misc_foot_centaur` | bosses, rares and villains only |
| Damaged Rock Flayer Talon | `misc_monsterfang_01` | Stonescythe Ambusher, Crystal Flayer |
| Death Cap Fungus | `mushroom_09` | Thornvine Creeper, Bog Overlord, Rotting Behemoth, Warpwood Moss Flayer |
| Decomposed Boot | `boots_01` | Devouring Ectoplasm, Forest Ooze, Tar Lurker, Tainted Ooze |
| Delicate Feather | `feather_10` | Noxious Flayer, Crazed Owlbeast, Screeching Windcaller, Dread Ripper |
| Delicate Insect Wing | `misc_monsterscales_01` | Silithid Searcher, Gorishi Wasp, Scarab, Gorishi Reaver |
| Delicate Ribcage | `misc_bone_02` | Salt Flats Vulture, Mesa Buzzard, Dread Ripper, Roc |
| Dented Hoof | `misc_foot_centaur` | Arctic Ram, Frosthorn Ram, Highland Mustang, Havenshire Stallion |
| Dimly Glowing Eye | `misc_eye_01` | Mana Serpent |
| Dire Wolf Fang | `misc_monsterfang_01` | Starving Dire Wolf, Nightbane Dark Runner, Nightbane Shadow Weaver, Terrowulf Fleshripper |
| Dirt Stained Rags | `misc_bandage_08` | bosses, rares and villains only |
| Dirt-covered Fur | `misc_monstertail_01` | Decrepit Clefthoof, Clefthoof Bull, Clefthoof Calf |
| Dirty Kodo Scale | `misc_monsterscales_03` | Aged Kodo, Barrens Kodo |
| Discolored Fang | `misc_bone_06` | Flatland Prowler, Ghostclaw Lynx, Snow Leopard, Springpaw Stalker |
| Dissolved Skull | `misc_bone_orcskull_01` | Blood of Mam'toth, Volatile Ooze |
| Dissolved Soul Essence | `misc_dust_04` | Nascent Val'kyr, Val'kyr Watcher, Val'kyr Shadowguard |
| Document from Boomstick Imports | `misc_note_01` | bosses, rares and villains only |
| Dormant Mana Powder | `misc_dust_03` | Arcane Devourer |
| Dragon Femur | `misc_bone_01` | bosses, rares and villains only |
| Dragon's Claw | `misc_monsterclaw_02` | Lesser Nether Drake, Nether Drake, Scion of Eternity, Mature Netherwing Drake |
| Dragon's Fang | `misc_monsterfang_01` | Mature Netherwing Drake, Scion of Eternity, Nether Drake, Lesser Nether Drake |
| Dried Bat Blood | `spell_shadow_lifedrain` | Vampiric Mistbat, Vampiric Duskbat |
| Dried Scorpid Carapace | `misc_ear_nightelf_01` | Scorpok Stinger, Scorpid Dunestalker |
| Dripping Spider Mandible | `misc_monsterspidercarapace_01` | Crypt Fiend, Witherbark Broodguard, Glassweb Spider, Tomb Reaver |
| Dry Hardened Barnacle | `stone_06` | Makrura Snapclaw, Surf Crawler, Skittering Crawler |
| Dry Salt Lick | `stone_08` | Riverpaw Outrunner, Gnarlpine Warrior, Gnarlpine Shaman, Razormane Battleguard |
| Dry Scorpid Eye | `misc_eye_01` | Clattering Scorpid, Cleft Scorpid, Spire Scorpid, Deathlash Scorpid |
| Dull Elemental Bracer | `bracer_10` | Arugal's Voidwalker, Shadow Sprite, Enslaved Minion, Void Sentry |
| Dull Frenzy Scale | `misc_monsterscales_02` | Lake Frenzy, Loch Frenzy, Stinkhorn Striker, Sawfin Frenzy |
| Dull Kodo Tooth | `stone_14` | Kodo Bull, Barrens Kodo |
| Eagle Eye | `ability_hunter_eagleeye` | bosses, rares and villains only |
| Efflorescing Shards | `datacrystal03` | Whispering Wind, Glacial Spirit, Water Revenant, Raging Flame |
| Elder Raptor Feathers | `feather_01` | Razzashi Raptor, Ironhide Devilsaur |
| Electrified Scale | `spell_nature_lightningshield` | Scalewing Serpent |
| Elegant Writing Tool | `feather_07` | Sky Shadow, Crazed Owlbeast, Winterspring Owl, Primitive Owlbeast |
| Elemental Fragment | `datacrystal03` | Serpentshrine Lurker, Sundered Rumbler, Enraged Water Spirit, Enraged Fire Spirit |
| Elemental Husk | `datacrystal03` | Ice Revenant, Iceshard Elemental, Lightning Sentry, Crazed Mana-Surge |
| Elemental Shard | `datacrystal02` | Lake Spirit, Cresting Exile, Corrupt Water Spirit, Blighted Surge |
| Empty Barrel | `cask_03` | Un'Goro Stomper, Un'Goro Thunderer, Mistvale Gorilla |
| Empty Dew Gland | `misc_bone_10` | Thistleshrub Dew Collector, Fen Creeper, Tangled Horror, Withervine Rager |
| Empty Hip Flask | `drink_01` | Shadowforge Digger, Shadowforge Surveyor, Dalaran Worker, Argus Shadow Mage |
| Empty Sea Snail Shell | `misc_shell_04` | Daggerspine Raider, Daggerspine Sorceress, Murkgill Warrior, Slitherblade Myrmidon |
| Empty Tobacco Pouch | `misc_bag_03` | Drakkari Guardian, Mage Hunter Ascendant, Titanium Siegebreaker, Drakkari Fire Weaver |
| Empty Venom Sac | `misc_ear_nightelf_01` | Scorpok Stinger, Scorpid Dunestalker |
| Empty Wallet | `misc_armorkit_17` | Defias Pillager, Defias Conjurer, Dark Strand Fanatic, Southsea Brigand |
| Encrusted Basilisk Skin | `misc_monsterscales_05` | Ironspine Gazer, Dampscale Basilisk, Marshrock Threshalisk |
| Enormous Jaws | `misc_bone_07` | River Thresher |
| Enormous Molar | `misc_bone_07` | Felfire Diemetradon, Elder Diemetradon |
| Envenomed Fang | `misc_monsterfang_01` | Cobalt Serpent, Arcane Serpent, Frostwing Chimaera, Coilskar Cobra |
| Envenomed Scorpid Stinger | `ability_hunter_pet_scorpid` | Scorpid Bonecrawler, Scorchshell Pincer, Qiraji Scorpion |
| Evil Eye | `misc_eye_01` | Death's Watch, Chaos Gazer, Eye Stalk, Eye Tentacle |
| Expired Voodoo Power Core | `zulgurubtrinket` | Guardian of Zim'Rhuk |
| Extinguished Torch | `torch_unlit` | Sap Beast, Irradiated Slime, Forest Ooze, Tar Lurker |
| Faintly Glowing Eye | `misc_eye_01` | bosses, rares and villains only |
| Feathery Wing | `misc_monsterscales_01` | Winterspring Owl, Sky Shadow, Strigid Owl, Thunderhead Hippogryph |
| Fetid Ichor | `misc_slime_01` | Entropic Ooze, Volatile Ooze |
| Fiery Gland | `spell_fire_flameshock` | Black Drake, Sprite Dragon, Cobalt Broodling, Plagued Hatchling |
| Fine Loose Hair | `misc_monstertail_02` | Mosshoof Stag, Zhevra Runner, Wild Buck |
| Fine Sand | `misc_dust_02` | Thessala Hydra, Spined Crawler, Wavethrasher, Mire Hydra |
| Fishbone Toothpick | `misc_bone_06` | Grimscale Seer, Grimscale Forager, Vile Fin Minor Oracle, Murloc Forager |
| Fist-sized Spinneret | `misc_monsterspidercarapace_01` | Giant Moss Creeper, Venom Web Spider, Leech Stalker, Plains Creeper |
| Flash-Frozen Flower | `misc_herb_13` | Shadethicket Wood Shaper, Deeprot Tangler, Warpwood Tangler, Crystalline Tender |
| Flecked Raptor Scale | `misc_monsterscales_01` | Deviate Ravager |
| Folded Handkerchief | `fabric_silk_01` | Dark Iron Spy, Scarlet Zealot, Scarlet Friar, Leper Gnome |
| Forest Spider Webbing | `spell_nature_web` | Forest Spider |
| Forked Tongue | `spell_nature_guardianward` | Elder Cloud Serpent, Thunderhawk Cloudscraper, Deviate Dreadfang, Deviate Viper |
| Fractured Canine | `misc_bone_08` | Mottled Worg, Gray Forest Wolf, Durnholde Tracking Hound, Cursed Darkhound |
| Fractured Carapace | `shield_21` | Umbraglow Stinger, Marauding Crust Burster, Marshfang Ripper, Bone Crawler |
| Fractured Elemental Bracer | `bracer_07` | Befouled Water Elemental, Cresting Exile, Corrupt Water Spirit, Boiling Elemental |
| Frayed Tender Vine | `misc_root_01` | Feral Tender, Timberling Bark Ripper, Shadethicket Bark Ripper, Blackened Ancient |
| Frosted Claw | `misc_monsterclaw_02` | Primordial Drake, Azure Ley-Whelp, Reanimated Frost Wyrm, Frostbrood Sentry |
| Frosty Mushroom | `mushroom_12` | Crystalline Protector, Spore |
| Frosty Spinneret | `misc_monsterspidercarapace_01` | Riven Widow, Darkweb Recluse, Skittering Infector, Coldmist Widow |
| Fur Clothing Scraps | `misc_pelt_arctic_01` | Skeletal Berserker, Plague Ghoul, Risen Wintergarde Mage, Bile Spewer |
| Gelatinous Goo | `misc_slime_01` | Vile Larva, Deep Borer, Dredge Striker, Slime Maggot |
| Gelid Nerve Fluid | `misc_slime_02` | Hulking Jormungar, Roaming Jormungar, Hungry Jormungar, Winter Jormungar |
| Geodesic Fragments | `misc_gem_ruby_03` | Drakkari Golem |
| Giant Scale | `misc_monsterscales_13` | Felfire Diemetradon, Elder Diemetradon |
| Giant Spinneret | `misc_organ_02` | Nerub'ar Skitterer, Ridgespine Stalker, Warp Stalker |
| Give to the Church and the Light Will Provide | `scroll_04` | Scarlet Preacher, Scarlet Crusader, Scarlet Fleet Defender, Scarlet Miner |
| Glimmering Basilisk Skin | `misc_monsterscales_01` | Scalded Basilisk, Craghide Basilisk |
| Glistening Frenzy Scale | `misc_monsterscales_01` | Sharptooth Frenzy, Sawfin Frenzy, Hooktooth Frenzy, Canal Frenzy |
| Glowing Runestone | `misc_rune_10` | Runed Giant, Stone Giant, Niffelem Frost Giant |
| Glowing Spores | `spell_shadow_detectlesserinvisibility` | Underbat, Greater Sporebat, Marsh Walker, Coilfang Strider |
| Gnarled Boar Tusk | `misc_bone_05` | Shard-Hide Boar, Domesticated Felboar, Hulking Helboar |
| Gnarled Claw | `misc_monsterclaw_01` | Shadowmoon Riding Hound, Phase Hound, Dragonflayer Hunting Hound, Hound of Culuthas |
| Gnarled Horn | `misc_bone_06` | Icehollow Behemoth |
| Gnawed Bone | `misc_bone_01` | Fallenroot Satyr, Riverpaw Mongrel, Kobold Digger, Riverpaw Taskmaster |
| Gnoll Spittle | `misc_slime_01` | Redridge Mystic, Redridge Basher, Rot Hide Gladerunner, Riverpaw Mystic |
| Gordok Chew Toy | `misc_ear_human_01` | Gordok Mastiff |
| Grime-encrusted Scale | `misc_monsterscales_12` | Mudfin Frenzy, Bogstrok Clacker, Sawfin Frenzy, Hooktooth Frenzy |
| Ground Gear | `misc_gear_01` | Harvest Watcher, Harvest Collector, Sentry-bot 57-K, Arcane Nullifier X-21 |
| Hard Spider Leg Tip | `misc_monsterspidercarapace_01` | Crypt Fiend, Plains Creeper, Plague Lurker, Carrion Lurker |
| Hardened Carapace | `shield_21` | Bloodspore Moth, Mature Silkwing, Greater Crust Burster, Royal Teromoth |
| Hardened Claw | `misc_monsterclaw_01` | Fanggore Worg, Onslaught Bloodhound, Savage Worg, Duskhowl Prowler |
| Hardened Flipper | `misc_monsterscales_02` | River Thresher |
| Hatched Egg Sac | `egg_04` | Deepmoss Venomspitter |
| Heavy Scorpid Leg | `misc_monsterclaw_07` | Scorpashi Snapper, Scorpid Terror, Cleft Scorpid |
| Heavy Silithid Husk | `misc_monsterscales_06` | Hive'Zara Drone, Vekniss Guardian, Vekniss Stinger, Hive'Zara Stinger |
| Hefty Barrel | `cask_03` | Hardknuckle Forager, Hardknuckle Charger, Mistvale Gorilla |
| Hickory Pipe | `misc_pipe_01` | Twilight Fire Guard, Thuzadin Necromancer, Twilight Emissary, Argent Lightwielder |
| Hoary Crystals | `datacrystal07` | Raging Flame, Water Revenant, Glacial Spirit, Whispering Wind |
| Holey Punchcard | `misc_punchcards_prismatic` | Guardian of Zim'Rhuk |
| Hollow Fang | `misc_monsterfang_01` | Spitting Cobra, Unyielding Constrictor, Scion of Quetz'lun, Emperor Cobra |
| Hollow Wing Bone | `misc_bone_01` | Ironbeak Hunter, Fire Roc, Black Slayer, Buzzard |
| Huge Jaws | `misc_bone_09` | Lion Seal, Graymist Hunter |
| Husk Fragment | `misc_monsterscales_02` | Gorishi Worker, Zukk'ash Tunneler, Silithid Invader, Zukk'ash Wasp |
| Hypnotic Flower | `misc_flower_04` | Farahlon Lasher |
| Icicle Claw | `misc_monsterclaw_01` | Icehollow Behemoth |
| Icicle Fang | `misc_bone_06` | Savage Proto-Drake, Frostbrood Sentry, Reanimated Frost Wyrm, Azure Ley-Whelp |
| Icy Fang | `misc_monsterfang_01` | Grizzly Bear, Darkweb Recluse, Arctic Grizzly Cub, Rabid Brown Bear |
| Icy Hoof | `misc_foot_centaur` | Snowfall Elk, Tallhorn Stag, Highland Mustang, Havenshire Stallion |
| Icy Spinneret | `misc_monsterclaw_10` | Crystalweb Weaver, Trapdoor Crawler, Crypt Reaver, Venom Stalker |
| Imbued Leaf | `spell_nature_rejuvenation` | Raven's Wood Leafbeard, Infested Root-Walker, Spore, Irontree Stomper |
| Indurate Claw | `misc_monsterclaw_03` | Azure Manabeast, Sentry Worg, Dreadsaber, Bloodthirsty Tundra Wolf |
| Intact Basilisk Spine | `misc_bone_03` | Gritjaw Basilisk, Saltstone Crystalhide, Jadespine Basilisk, Sul'lithuz Broodling |
| Intricate Bauble | `misc_orb_03` | Putridus Shadowstalker, Woodpaw Reaver, Woodpaw Alpha, Woodpaw Mystic |
| Iridescent Eye | `misc_eye_01` | Mana Leech, Lagoon Eel, Power Spark |
| Iridescent Scale | `misc_monsterscales_01` | Coilskar Cobra, Frostwing Chimaera, Arcane Serpent, Cobalt Serpent |
| Ironfeather | `feather_05` | Crazed Owlbeast, Winterspring Owl, Ironbeak Hunter, Primitive Owlbeast |
| Ivory Boar Tusk | `misc_bone_04` | Agam'ar, Battle Boar Horror, Ashmane Boar, Helboar |
| Jagged Piece of Stone | `stone_13` | Stone Golem, Rumbling Exile, Lesser Infernal, Shadowshard Rumbler |
| Jet Black Feather | `feather_02` | Black Slayer |
| Keen Raptor Tooth | `misc_bone_08` | Highland Razormaw |
| Kodo Horn Fragment | `stone_06` | Kodo Bull, Barrens Kodo |
| Large Basilisk Tail | `misc_root_02` | Ironjaw Basilisk, Glasshide Gazer, Sul'lithuz Broodling, Jadespine Basilisk |
| Large Bat Fang | `misc_bone_06` | Shadowbat, Greater Shadowbat, Bloodseeker Bat, Vampiric Duskbat |
| Large Bear Tooth | `misc_monsterfang_01` | Elder Black Bear, Grizzled Brown Bear, Ferocious Grizzled Bear, Thistle Bear |
| Large Boar Tusk | `misc_bone_04` | Great Goretusk, Plagued Swine, Helboar, Ashmane Boar |
| Large Flat Tooth | `stone_07` | bosses, rares and villains only |
| Large Hoof | `ability_warstomp` | Antlered Courser, Zhevra Runner, Wild Buck |
| Large Scorpid Claw | `misc_bone_06` | Stonelash Flayer, Qiraji Scorpion, Deathlash Scorpid, Spire Scorpid |
| Large Slimy Bone | `misc_bone_01` | Irradiated Slime, Forest Ooze, Tar Lurker, Tainted Ooze |
| Large Snail Shell | `misc_shell_04` | Ruins Dweller |
| Large Trophy Paw | `misc_monsterclaw_04` | Bloodaxe Worg, Netherhound, Bleeding Hollow Worg, Plagued Deathhound |
| Lasher Root | `misc_herb_02` | Frayer, Crystalline Frayer, Bloodpetal Flayer, Constrictor Vine |
| Lifeless Skull | `misc_bone_humanskull_01` | Swamp Ooze, Black Ooze, Evolving Ectoplasm, Rotting Slime |
| Lifeless Stone | `stone_10` | Desert Rumbler, Infernal Sentry, Lava Annihilator, Rock Elemental |
| Lifeless Tendril | `misc_monstertail_03` | Eye of Culuthas, Chaos Gazer, Eye Stalk, Eye Tentacle |
| Long Soft Tail | `misc_monstertail_01` | Shadow Panther, Shadowmaw Panther, Ridge Huntress, Ridge Stalker Patriarch |
| Long Tail Feather | `feather_03` | Bloodfury Harpy, Bloodfury Windcaller, Salt Flats Vulture, Mesa Buzzard |
| Long Tail Hair | `misc_monstertail_03` | Mosshoof Stag, Zhevra Runner, Wild Buck, Antlered Courser |
| Looped Tusk | `misc_bone_05` | Enraged Mammoth, Shattertusk Mammoth, Wooly Mammoth, Stoic Mammoth |
| Luminescent Globe | `misc_gem_pearl_06` | Greater Sporebat, Marsh Walker, Coilfang Strider, Toxic Sporebat |
| Mana Residue | `misc_dust_03` | Mana Stalker, Mana Wraith |
| Mangled Diary | `misc_book_09` | bosses, rares and villains only |
| Mangled Snout | `ability_hunter_pet_boar` | bosses, rares and villains only |
| Mangled Tail | `shield_24` | Overmine Flayer, Crystal Flayer |
| Mark of the Syndicate | `jewelry_talisman_05` | Syndicate Wizard, Syndicate Highwayman, Syndicate Conjuror |
| Massive Scaly Tail | `misc_monsterscales_04` | Sand Turtle, Leviathan |
| Masticated Skull | `misc_bone_orcskull_01` | Entropic Ooze, Volatile Ooze |
| Mastiff Jawbone | `misc_bone_09` | Gordok Mastiff |
| Matted Fur | `misc_pelt_15` | Wooly Rhino Calf, Shardhorn Rhino, Wooly Rhino Bull |
| Melted Candle | `misc_candle_01` | Kobold Vermin |
| Mesmerizing Flower | `misc_flower_04` | Servant of Freya, Emerald Lasher |
| Mind-Soothing Bauble | `misc_orb_03` | bosses, rares and villains only |
| Misshapen Foot | `misc_foot_kodo` | Emaciated Mammoth Calf, Emaciated Mammoth, Mammoth Calf, Wooly Mammoth |
| Molted Feather | `feather_04` | Bonestripper Buzzard, Bonelasher, Unliving Resident, Damned Soul |
| Moon-Crescent Necklace | `jewelry_necklace_11` | bosses, rares and villains only |
| Mordacious Talon | `spell_nature_natureswrath` | Stormcrest Eagle, Goretalon Roc, Scourgebeak Fleshripper, Imperial Eagle |
| Musings of the High General | `scroll_04` | Scarlet Preacher, Scarlet Crusader, Scarlet Fleet Defender, Scarlet Miner |
| Mutated Petal | `misc_herb_04` | Thistle Lasher, Corrupted Treant, Deviate Lasher, Timberling Bark Ripper |
| Mutated Vine | `misc_herb_15` | Corrupted Treant, Thistle Lasher, Timberling Bark Ripper, Shadethicket Bark Ripper |
| Mysterious Unhatched Egg | `egg_02` | Sky Shadow, Crazed Owlbeast, Winterspring Owl, Primitive Owlbeast |
| Needle Fang | `misc_monsterfang_01` | Warp Chaser, Warp Stalker |
| Nubless Pacifier | `gizmo_05` | bosses, rares and villains only |
| Overgyrated Gear | `misc_gear_01` | 55-D Collect-a-tron, Fizzcrank Mechagnome, Defendo-tank 66D, Venture Co. Shredder |
| Partially Digested Meat | `misc_food_14` | Deviate Crocolisk, Loch Crocolisk |
| Patch of Bat Hair | `misc_pelt_bear_ruin_05` | Vampiric Mistbat, Vampiric Duskbat |
| Patch of Fine Fur | `misc_pelt_bear_01` | Stranglethorn Tiger, Zulian Tiger, Zulian Panther, Sanctum Sentry |
| Pearly Horn | `misc_monsterhorn_03` | Ice Steppe Rhino, Wooly Rhino Bull, Shardhorn Rhino |
| Pearly Seashell Fragment | `misc_monsterscales_08` | Lion Seal, Graymist Hunter |
| Pet Rock | `stone_08` | Timbermaw Shaman, Thistlefur Totemic |
| Piece of Coral | `stone_14` | Vile Fin Lakestalker, Wrathtail Priestess, Murloc Hunter, Murloc Flesheater |
| Plucked Feather | `feather_16` | Mutated Owlkin, Timberstrider, Crazed Dragonhawk, Taloned Swoop |
| Pocket Lint | `fabric_wool_01` | Irontree Stomper, Cursed Sycamore, Deeprot Stomper, Warpwood Treant |
| Pointy Crocolisk Tooth | `misc_bone_08` | Wetlands Crocolisk, Sawtooth Crocolisk, Drywallow Snapper, River Crocolisk |
| Poisoned Spider Fang | `misc_monsterfang_01` | Greater Tarantula, Nerubis Centurion, Deepmoss Venomspitter, Myst Spinner |
| Pound of Flesh | `misc_food_14` | Rotted One, Flesh Eater, Plague Spreader, Rotting Behemoth |
| Priestly Preening: Be Like Your Betters | `scroll_04` | Scarlet Crusader, Scarlet Preacher, Scarlet Fleet Defender, Scarlet Miner |
| Primitive Rock Tool | `stone_07` | Venture Co. Worker, Rockjaw Trogg, Frostmane Troll Whelp, Burning Blade Bruiser |
| Primordial Core | `datacrystal11` | Lake Spirit, Cresting Exile, Corrupt Water Spirit, Blighted Surge |
| Primordial Essence | `datacrystal07` | Aqueous Lord, Corrupted Rager, Rampaging Earth Elemental, Phase Wyrm |
| Primordial Infusion | `datacrystal07` | Crystalline Ice Elemental, Savage Cave Beast, Icetouched Earthrager, Magic-bound Ancient |
| Prismatic Basilisk Scale | `misc_monsterscales_01` | Redstone Crystalhide, Glasshide Gazer, Ironjaw Basilisk |
| Prismatic Stone Chip | `stone_10` | En'kilah Gargoyle, Crystalline Ice Giant, Niffelem Frost Giant, Wildervar Sentry |
| Pristine Raptor Skull | `misc_bone_taurenskull_01` | Ironhide Devilsaur, Razzashi Raptor |
| Pristine Ravager Carapace | `shield_24` | Razorthorn Ravager, Nethermine Ravager, Quillfang Ravager, Gore-Scythe Ravager |
| Pristine Ravager Claw | `misc_ahnqirajtrinket_02` | Nethermine Ravager, Razorthorn Ravager, Quillfang Ravager, Gore-Scythe Ravager |
| Punctured Dew Gland | `misc_slime_01` | Thistleshrub Dew Collector, Fen Creeper, Tangled Horror, Withervine Rager |
| Pustulant Moss | `misc_herb_06` | Mossy Rampager, Crystalline Shardling |
| Rabbit's Foot | `gauntlets_02` | Prairie Wolf, Cursed Darkhound, Gray Forest Wolf, Mottled Worg |
| Rag Doll | `misc_idol_02` | Anguished Dead, Nether Maiden, Doomwarder Captain, Splinterbone Skeleton |
| Ragweed | `misc_herb_11` | bosses, rares and villains only |
| Raptor Talon | `misc_monsterclaw_02` | Scythetooth Raptor, Bladespire Raptor, Ravasaur, Gundrak Raptor |
| Raptor War Feather | `feather_15` | Bladespire Raptor, Scythetooth Raptor, Ravasaur |
| Razor Claw | `misc_monsterclaw_03` | bosses, rares and villains only |
| Razor Pincer | `misc_birdbeck_02` | Landing Crawler |
| Razor Sharp Fang | `misc_monsterfang_01` | Cataclysm Hound, Dreadbeast, Blackwind Sabercat, Frostsaber |
| Razor Thorn | `misc_herb_04` | Farahlon Lasher |
| Razor-sharp Beak | `misc_birdbeck_01` | Ironbeak Hunter, Fire Roc, Black Slayer, Buzzard |
| Rending Talon | `misc_monsterclaw_04` | Darkclaw Bat, Scourged Flamespitter, Drakkari Bat |
| Rent Carapace | `shield_21` | Sapphire Hive Drone, Underbog Frenzy |
| Resilient Tail Hair | `misc_monstertail_02` | Shoveltusk Calf, Shoveltusk Stag, Spectral Charger, Marsh Caribou |
| Reticulated Fang | `misc_bone_08` | Zul'Drak Bat |
| Retractable Claw | `misc_monsterclaw_03` | Mountain Lion |
| Richly Appointed Pipe | `misc_pipe_01` | bosses, rares and villains only |
| Rime-Crusted Herbs | `misc_herb_15` | Shadethicket Wood Shaper, Deeprot Tangler, Warpwood Tangler, Crystalline Tender |
| Ripped Fin | `misc_monsterscales_02` | Mudfin Frenzy, Bogstrok Clacker, Sawfin Frenzy, Hooktooth Frenzy |
| Ripped Moth Wing | `misc_bandage_08` | Royal Blue Flutterer |
| Ripped Wing Webbing | `misc_monsterscales_03` | Scorched Guardian, Black Drake, Scalding Whelp, Eldreth Darter |
| Ripped Wyrm Scale | `misc_monsterscales_09` | Mana Serpent |
| Rock Chip | `stone_10` | Enraged Stone Spirit, Thundering Boulderkin, Molten Elemental, Searing Infernal |
| Rotting Bear Carcass | `misc_pelt_bear_ruin_02` | Gray Bear, Ashenvale Bear, Vicious Gray Bear, Thistle Bear |
| Rough Crocolisk Scale | `misc_monsterscales_02` | Loch Crocolisk, Deviate Crocolisk |
| Rough Vulture Feathers | `spell_magic_featherfall` | Fleshripper, Buzzard, Greater Fleshripper |
| Rubicund Scale | `misc_monsterscales_01` | Unyielding Constrictor, Spitting Cobra, Scion of Quetz'lun, Emperor Cobra |
| Ruffled Feather | `feather_01` | Dire Condor, Dustwind Storm Witch, Bloodfeather Sorceress, Bloodfeather Harpy |
| Ruined Dragonhide | `misc_pelt_wolf_ruin_03` | Blink Dragon |
| Ruined Pelt | `misc_pelt_wolf_ruin_04` | Young Thistle Boar, Bristleback Battleboar, Ragged Scavenger, Ragged Timber Wolf |
| Runic Crystal | `misc_rune_02` | Stone Giant, Runed Giant, Niffelem Frost Giant |
| Runic Stone | `misc_stonetablet_10` | Anubisath Guardian, Anubisath Sentinel |
| Sabertooth Fang | `misc_monsterfang_01` | Zulian Panther, Zulian Tiger, Stranglethorn Tiger, Ridge Stalker Patriarch |
| Savage Bear Claw | `misc_monsterclaw_03` | Angerclaw Bear, Diseased Grizzly, Shardtooth Bear, Ironfur Bear |
| Savage Talon | `spell_nature_natureswrath` | Fjord Hawk, Oil-covered Hawk, Avian Darkhawk, Phoenix-Hawk |
| Sawtooth Talon | `misc_monsterclaw_04` | Zul'Drak Bat |
| Scallop Shell | `misc_shell_01` | Bluegill Raider, Bluegill Oracle, Torn Fin Coastrunner, Daggerspine Shorestalker |
| Scintillating Stone Shard | `stone_10` | Sholazar Guardian, Centrifuge Construct, Unrelenting Construct, Ghostly Priest |
| Scored Carapace | `shield_21` | Fern Feeder Moth, Sapphire Hive Drone, Underbog Frenzy |
| Scraped Shell Fragment | `misc_monsterscales_07` | Sand Turtle, Leviathan |
| Scratching Stick | `misc_branch_01` | Galak Mauler, Shadowhide Warrior, Mosshide Fenrunner, Mosshide Brute |
| Seaweed | `misc_herb_06` | Snapping Crustacean, Enraged Reef Crawler, Silt Crawler, Mire Hydra |
| Seeping Gizzard | `misc_organ_06` | Elder Thunder Lizard, Raging Thunder Lizard, Incendosaur, Plated Stegodon |
| Sericeous Down | `feather_04` | Scourgebeak Fleshripper, Goretalon Roc, Stormcrest Eagle, Imperial Eagle |
| Serrated Fang | `misc_monsterfang_02` | Hungering Plaguehound, Sinewy Wolf, Dreadsaber, Sentry Worg |
| Serrated Petal | `misc_herb_04` | Crystalline Frayer, Frayer, Bloodpetal Flayer, Constrictor Vine |
| Serrated Pincer | `misc_birdbeck_01` | Fjord Crawler |
| Serrated Tooth | `misc_monsterfang_01` | bosses, rares and villains only |
| Severed Bat Claw | `misc_monsterclaw_01` | Shrike Bat, Vile Bat, Kraul Bat, Greater Kraul Bat |
| Severed Claw | `misc_monsterclaw_01` | Timber Worg, Bloodmaul Dire Wolf, Dark Worg, Shattered Hand Warhound |
| Severed Flipper | `misc_monsterscales_02` | Stranded Thresher, Bittertide Hydra, Ravenous Jaws, Mangal Crocolisk |
| Severed Talon | `misc_monsterclaw_01` | Raging Moonkin, Witchwing Harpy, Greater Plainstrider, Foreststrider |
| Shark Bait | `misc_fish_09` | Darkcrest Slaver, Darkcrest Sorceress, Greater Bogstrok, Coilfang Defender |
| Sharp Canine | `misc_bone_08` | Hecklefang Hyena, Young Black Ravager, Ghostpaw Runner, Slavering Worg |
| Sharpened Raptor Talon | `misc_monsterclaw_06` | Gundrak Raptor, Ravasaur |
| Shattered Log | `tradeskillitem_03` | Unbound Ent |
| Shattered Power Core | `misc_gem_diamond_03` | Arcane Patroller, Arcane Protector, Crystalcore Sentinel, Promenade Sentinel |
| Shattered Stone | `stone_14` | Centrifuge Construct, Sholazar Guardian, Unrelenting Construct |
| Shed Lizard Skin | `misc_monsterscales_03` | Cliff Stormer, Thunder Lizard, Plated Stegodon, Incendosaur |
| Shimmering Basilisk Skin | `misc_monsterscales_06` | Redstone Crystalhide |
| Shiny Dinglehopper | `misc_shovel_02` | Naga Explorer, Muckshell Scrabbler, Muckshell Razorclaw, Spitelash Myrmidon |
| Shiny Polished Stone | `stone_14` | Rock Elemental, Dune Smasher, Shore Strider, Coast Strider |
| Shiny Seashell | `misc_shell_01` | Vile Fin Muckdweller, Wrathscale Myrmidon, Siltfin Murloc, Wrathscale Siren |
| Shiny Tail Hair | `misc_monstertail_02` | bosses, rares and villains only |
| Shredded Wyrm Wing | `misc_monsterfang_01` | Lagoon Eel, Mana Leech, Power Spark |
| Silithid Ichor | `misc_slime_01` | Silithid Creeper, Silithid Grub |
| Silky Plumage | `feather_04` | Carrion Condor, Emerald Skytalon, Dragonbone Condor, Brood of Nozdormu |
| Sleek Bat Pelt | `misc_pelt_03` | Monstrous Plaguebat, Noxious Plaguebat, Vampiric Duskbat |
| Sleeveless T-Shirt | `shirt_12` | bosses, rares and villains only |
| Slime-Drenched Scale | `misc_monsterscales_04` | Hulking Jormungar, Roaming Jormungar, Hungry Jormungar, Winter Jormungar |
| Slimy Bone | `misc_bone_01` | Dreadmaw Crocolisk |
| Slimy Ichor | `misc_slime_01` | Dredge Worm, Earthborer, Slime Maggot, Dredge Striker |
| Small Bat Skull | `misc_bone_orcskull_01` | Kraul Bat, Greater Kraul Bat, Shrike Bat, Vampiric Duskbat |
| Small Claw | `misc_monsterclaw_01` | Veridian Whelp, Black Dragon Whelp, Crimson Whelp |
| Small Leather Collar | `misc_bandage_06` | Moonstalker, Savannah Prowler, Nightsaber, Infected Nightstalker Runt |
| Small Pocket Watch | `misc_pocketwatch_02` | Leprous Defender, Defias Night Runner, Defias Enchanter, Dark Iron Tunneler |
| Small Raptor Tooth | `misc_bone_08` | Deviate Ravager |
| Small Scorpid Claw | `misc_bone_06` | Cleft Scorpid, Scorpashi Snapper, Scorpid Terror |
| Smashed Petal | `misc_flower_04` | Feral Tender, Timberling Bark Ripper, Shadethicket Bark Ripper, Blackened Ancient |
| Smooth Fur | `misc_monstertail_01` | Elekk Demolisher, Wild Elekk, Shardhorn Rhino, Wooly Rhino Bull |
| Smooth Raptor Skin | `misc_monsterscales_02` | Bloodfen Raptor, Highland Strider, Stranglethorn Raptor |
| Smooth Stone Chip | `stone_10` | Rock Elemental, Cliff Walker, Mangled Cadaver, Molten War Golem |
| Snapped Spider Limb | `misc_monsterspidercarapace_01` | Forest Spider, Night Web Spider, Webwood Spider |
| Soft Patch of Fur | `misc_pelt_bear_ruin_05` | Scarlet Tracking Hound, Pesterhide Hyena, Legion Hound, Lupine Horror |
| Soggy Handkerchief | `misc_bandage_05` | Risen Reaver, Skeletal Archmage, Ghoul Tormentor, Risen Drakkari Warrior |
| Sparkly Raptor War Feather | `feather_08` | Gundrak Raptor, Ravasaur |
| Speckled Shell Fragment | `misc_monsterscales_07` | Snapjaw, Sparkleshell Snapper, Coralshell Lurker, Stolid Snapjaw |
| Spider Palp | `misc_monsterspidercarapace_01` | Giant Moss Creeper, Forest Moss Creeper, Wildthorn Stalker, Leech Stalker |
| Spiked Leg | `misc_ahnqirajtrinket_02` | Sapphire Hive Drone, Underbog Frenzy |
| Spined Bat Wing | `misc_leatherscrap_08` | Greater Kraul Bat, Kraul Bat, Shrike Bat, Vile Bat |
| Spiny Leg | `misc_ahnqirajtrinket_02` | Fern Feeder Moth, Sapphire Hive Drone, Underbog Frenzy |
| Spiral Fang | `misc_monsterclaw_08` | Arcane Wyrm, Ice Serpent, Crazed Mana-Wyrm, Charged Sphere |
| Splintered Spider Fang | `misc_monsterfang_01` | Myst Spinner |
| Splintered Tusk | `misc_bone_05` | Bristleback Battleboar, Young Thistle Boar |
| Split Hoof | `misc_foot_centaur` | Longneck Grazer, Tundra Ram, Frosthorn Ram, Dappled Stag |
| Sprung Sprocket | `misc_gear_07` | Harvest Watcher, Harvest Collector, Sentry-bot 57-K, Arcane Nullifier X-21 |
| Sprung Whirlygig | `misc_gear_03` | 55-D Collect-a-tron, Defendo-tank 66D, Sentry-bot 57-K, Arcane Nullifier X-21 |
| Squashed Rabbit Carcass | `misc_pelt_wolf_ruin_01` | bosses, rares and villains only |
| Squishy Basilisk Eye | `misc_eye_01` | Ironjaw Basilisk, Glasshide Gazer, Sul'lithuz Broodling, Jadespine Basilisk |
| Steaming Fungus | `mushroom_09` | Mossy Rampager, Crystalline Shardling |
| Steel Arrowhead | `ammo_arrow_01` | Sunscale Screecher |
| Stewing Ichor | `misc_slime_01` | Blood of Mam'toth, Volatile Ooze |
| Sticky Ichor | `misc_slime_01` | Webwood Spider, Night Web Spider |
| Sticky Spider Webbing | `spell_nature_web` | Rogue Flame Spirit, Burning Exile, Fire Spirit, Deepmoss Venomspitter |
| Stinking Fur | `misc_monstertail_01` | Ice Steppe Rhino, Wooly Rhino Bull, Shardhorn Rhino |
| Stone Arrowhead | `ammo_arrow_01` | Bloodtalon Taillasher |
| Stonewood | `spell_nature_naturesblessing` | Infested Root-Walker, Raven's Wood Leafbeard, Irontree Stomper, Spore |
| Strange Crystal | `misc_gem_emerald_02` | Son of Corok |
| Stretched Segments | `misc_monstertail_04` | bosses, rares and villains only |
| Stringy Ectoplasm | `misc_slime_01` | Fleshfiend, Mutant Horror, Blood Beast, Fear Fiend |
| Stripped Sprocket | `misc_gear_07` | Fizzcrank Mechagnome, Defendo-tank 66D, 55-D Collect-a-tron, Venture Co. Shredder |
| Stumpy Foot | `misc_foot_kodo` | Shattertusk Mammoth, Enraged Mammoth, Wooly Mammoth, Stoic Mammoth |
| Swamp Moss | `misc_herb_06` | Thornvine Creeper, Bog Overlord, Rotting Behemoth, Warpwood Moss Flayer |
| Swatch of Gorilla Hair | `misc_pelt_03` | Hardknuckle Forager, Hardknuckle Charger, Mistvale Gorilla |
| Tear Stained Handkerchief | `misc_bandage_08` | bosses, rares and villains only |
| Thick Carapace | `misc_monsterspidercarapace_01` | Landing Crawler |
| Thick Fur Clothing Scraps | `misc_pelt_arctic_02` | Onyxian Warder, Ymirjar Necromancer, Dragonflayer Fanatic, Dragonflayer Seer |
| Thick Furry Mane | `misc_pelt_bear_01` | Bloodaxe Worg, Magram Bonepaw, Crag Coyote, Ley Hunter |
| Thick Kodo Hair | `fabric_linen_01` | Aged Kodo, Barrens Kodo |
| Thick Scaly Tail | `misc_monsterscales_04` | Snapjaw, Oasis Snapjaw, Lake Snapper, Plagued Snapper |
| Thick Spider Hair | `misc_monsterspidercarapace_01` | Cliff Lurker, Forest Lurker, Moss Stalker, Mist Creeper |
| Thick Tail Hair | `misc_monstertail_01` | Arctic Grizzly, Rabid Brown Bear, Arctic Grizzly Cub, Grizzly Bear |
| Thin Black Claw | `misc_bone_06` | Twilight Runner, Highperch Wyvern, Pridewing Wyvern |
| Thorny Vine | `misc_herb_15` | Whip Lasher, Bloodpetal Flayer, Constrictor Vine, Bloodpetal Lasher |
| Threshadon Ambergris | `misc_slime_01` | Darkshore Thresher, Deviate Lurker, Young Murk Thresher, Deep Pool Threshfin |
| Tiny Fang | `misc_bone_06` | Black Dragon Whelp, Veridian Whelp, Crimson Whelp |
| Tomb Dust | `misc_dust_02` | Flesh Eater, Plague Spreader, Rotted One, Rotting Behemoth |
| Too-Small Armband | `misc_bandage_06` | Magmoth Forager, Unbound Trickster, Icemane Yeti, Snowblind Follower |
| Toothless Gear | `misc_gear_01` | Library Guardian, Mechagnome Laborer, Aldur'thar Sentry, Venture Co. Shredder |
| Torn Bear Pelt | `misc_pelt_bear_ruin_05` | Gray Bear, Ashenvale Bear, Vicious Gray Bear |
| Torn Furry Ear | `misc_pelt_bear_ruin_05` | Highperch Wyvern, Pridewing Wyvern, Twilight Runner, Feral Mountain Lion |
| Torn Moth Wing | `misc_bandage_08` | Vale Moth |
| Torn Wyrm Scale | `misc_monsterscales_09` | bosses, rares and villains only |
| Translucent Scale | `misc_monsterscales_10` | Arcane Wyrm, Ice Serpent, Crazed Mana-Wyrm, Charged Sphere |
| Trenchant Fang | `misc_monsterfang_01` | Enslaved Proto-Drake, Proto-Drake, Wild Wyrm, Iceborn Proto-Drake |
| Tribal Raptor Feathers | `spell_magic_featherfall` | Bloodfen Raptor, Ironhide Devilsaur |
| Troll Sweat | `potion_15` | Atal'ai Corpse Eater, Zul'Farrak Zombie, Bloodscalp Witch Doctor, Mummified Headhunter |
| Trophy Raptor Skull | `misc_bone_taurenskull_01` | Razzashi Raptor, Ironhide Devilsaur |
| Tuft of Gorilla Hair | `misc_pelt_03` | Groddoc Ape, Groddoc Thunderer, Un'Goro Thunderer, Un'Goro Stomper |
| Turning the Other Cheek | `scroll_04` | Scarlet Crusader, Scarlet Preacher, Scarlet Fleet Defender, Scarlet Miner |
| Twisted Rock Flayer Talon | `misc_monsterfang_01` | Overmine Flayer, Crystal Flayer |
| Twitching Leg | `misc_ahnqirajtrinket_02` | Bone Crawler, Coilfang Ray, Fen Ray, Marshfang Ripper |
| Undamaged Hippogryph Feather | `feather_08` | Thunderhead Hippogryph, Razorbeak Gryphon, Frayfeather Hippogryph |
| Vibrant Feather | `feather_13` | Scalewing Serpent |
| Vicious Fang | `misc_monsterfang_01` | Fanggore Worg, Duskhowl Prowler, Savage Worg, Onslaught Bloodhound |
| Vicious Incisors | `misc_monsterfang_02` | Icepaw Bear, Hyldsmeet Warbear |
| Vicious Scorpid Claw | `misc_birdbeck_02` | Scorchshell Pincer, Scorpid Bonecrawler, Qiraji Scorpion |
| Vorpal Claw | `misc_monsterclaw_03` | Warp Chaser, Warp Stalker |
| Vulture Talon | `misc_monsterclaw_01` | Salt Flats Vulture, Fleshripper, Salt Flats Scavenger, Greater Fleshripper |
| Whizzed-Out Gizmo | `misc_gear_02` | 55-D Collect-a-tron, Defendo-tank 66D, Sentry-bot 57-K, Arcane Nullifier X-21 |
| Wicked Claw | `misc_monsterclaw_01` | Core Hound, Flamekin Torcher, Feral Scar Yeti, Ice Thistle Yeti |
| Wiry Tail Hair | `misc_monstertail_01` | Arctic Ram, Frosthorn Ram, Highland Mustang, Havenshire Stallion |
| Withered Lasher Root | `misc_root_01` | Root Trapper, Deviate Lasher |
| Worn Hoof | `misc_foot_centaur` | Talbuk Doe, Talbuk Stag, Spotted Hippogryph, Marsh Caribou |
| Worn Running Shoes | `boots_02` | bosses, rares and villains only |
| Wretched Ichor | `misc_slime_01` | Seeping Sludge, Black Blood of Draenor, Creeping Ooze, Congealed Void Horror |
| Zhevra Leather | `misc_pelt_06` | bosses, rares and villains only |
