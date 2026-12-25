# Bosses' own armour

Steve, 2026-12-24, asked for armour of no set beside bosses' weapons and shields, in all three worlds: "Names, plus the iconic pieces modelled". Each piece has WoW's name (a letter changed where it's a person's or a place's) and is on a shape the game has, in the colours of its WoW icon (`src/ui/armourSkins.ts`, painted by `src/ui/repaint.ts`); the fifty in **bold** are models of their own (`scripts/blender/iconic.py`, `iconic2.py`), on every race that can wear them. The rows: `src/engine/bossArmour.ts`. How often and how good: `docs/mechanics.md`, "Bosses' own loot". Of WoW's 2,300 or so, 679 are here: the best known first, then so that every class has something from as many bosses as can be.

A boss leaves only what your class wears, and helms and shoulders only from level 20.

| Boss | Leaves |
| --- | --- |
| Taragamon the Hungerer (Ragefire Cavern) | Cavedweller Bracers (mail wrists), Chasm Walkers (leather feet) |
| Mutanus the Devourer (The Wailing Caves) | Mutant Breastplate (plate chest), Lady Anacondria's Satin Cuffs (cloth wrists) |
| Edwin VanCleeve (The Dead Mines) | Goblin Treekickers (plate feet), Ogre-Sized Belt (mail waist), Smelting Pants (leather legs), **Captain's Tricorne** (cloth head) |
| Archmage Arugal (Shadefang Keep) | Baron Silverlayne's Greaves (plate feet), Shadowfang Pauldrons (mail shoulders), Boots of the Predator (leather feet), Belt of Arrugal (cloth waist) |
| Aku'mei (Blackfathom Depths) | Algae Fists (plate hands), Moss Cinch (leather waist), Leech Pants (cloth legs) |
| Bazil Thredd (The Stockades) | Jimmied Handcuffs (mail wrists), Blackrock Harness (leather chest), Bridgebreaker Bindings (cloth wrists) |
| Bloodmage Thalnus (Scarlet Abbey Graveyard) | Polished Skullcap (mail head), Ebon Vise (leather hands), **Bloodmage Mantle** (cloth shoulders) |
| Mekgineer Thermaplugg (Gnomeragan) | Glitchbot Helm (plate head), Lead Apron (mail chest), Emissary Cuffs (leather wrists), **Electromagnetic Gigaflux Reactivator** (cloth head) |
| Charlgah Razorflank (Razorfen Krall) | Carnal Britches (mail legs), Geomancer Headdress (leather head), Death Speaker Robes (cloth chest) |
| Arcanist Doane (Scarlet Abbey Library) | Dog Training Gloves (leather hands), Mantle of Doane (cloth shoulders) |
| Herod (Scarlet Abbey Armoury) | **Herrod's Shoulder** (plate shoulders), **Raging Berserker's Helm** (plate head) |
| High Inquisitor Whitemayne (Scarlet Abbey Cathedral) | Deft Strike Treads (mail feet), Incarnadine Scarlet Spaulders (leather shoulders), Leggings of Hallowed Fire (cloth legs), **Whitemayne's Chapeau** (cloth head) |
| Amnennar the Coldbringer (Razorfen Barrow) | Carapace of Tuten'kesh (plate chest), Deathchill Armor (mail chest), Bonefingers (leather hands), Decaying Flesh Bands (cloth wrists) |
| Archaedus (Uldamon) | **Horned Viking Helmet** (plate head), Reveloshe's Pauldrons (mail shoulders), Reveloshe's Spaulders (leather shoulders), Flameseer Mantle (cloth shoulders) |
| Chief Ukorz Sandscalpe (Zul'Farrag) | Zealot Plate (plate chest), Deep Ritual Girdle (mail waist), Sandstalker Ankleguards (leather feet), Farrakki Ceremonial Robes (cloth chest) |
| Princess Theradris (Maraudan) | Noxion's Shackles (plate wrists), Bracers of the Stone Princess (mail wrists), Fungus Shroud Armor (leather chest), Eye of Theradris (cloth head) |
| Shade of Eranicus (The Sunken Temple) | Atal'allarion's Tusk Ring (plate waist), Horns of Eranicus (mail head), Leggings of Freedom and Sorrow (leather legs), Embrace of the Wind Serpent (cloth chest) |
| Emperor Dagran Thaurisson (Blackrock Deeps) | **Golem Skull Helm** (plate head), **Deathdealer Breastplate** (mail chest), Flamestrider Robes (leather chest), Flameweave Cuffs (cloth wrists) |
| Overlord Wyrmthalek (Lower Blackrock Spires) | Plate of the Shaman King (plate chest), Ogre Highlord's Casque (mail head), Pads of the Dread Wolf (leather feet), Kaiser's Boots of Precision (cloth feet) |
| Alzzin the Wildshaper (Dire Mawl East) | Demondash Spaulders (plate waist), Energized Chestplate (mail chest), Gloves of Restoration (leather hands), Gloves of Shadowy Mist (cloth hands) |
| Prince Tortheldrim (Dire Mawl West) | Magically Sealed Bracers (plate wrists), Silvermoone Leggings (mail legs), Bracers of the Eclipse (leather wrists), Brightspark Gloves (cloth hands) |
| King Gordokk (Dire Mawl North) | Bulky Iron Spaulders (plate shoulders), Denwatcher's Shoulders (mail shoulders), Mugger's Belt (leather waist), **Crown of the Ogre King** (cloth head) |
| General Drakkisath (Upper Blackrock Spires) | Brigam Girdle (plate waist), Feralsurge Girdle (mail waist), **Eye of Rende** (leather head), Spellweaver's Turban (cloth head) |
| Darkmaster Gandeling (Scholomanse) | Shoulderguards of Painful Lessons (plate shoulders), Detention Strap (mail waist), Ghostwoven Legguards (leather legs), Allanna's Embrace (cloth chest) |
| Balnazzer (Strathholme Living Side) | Grand Crusader's Helm (plate head), Woollies of the Prancing Minstrel (mail legs), Wyrmtongue Shoulders (leather shoulders), Fire Striders (cloth feet) |
| Baron Rivendere (Strathholme Dead Side) | Acid-etched Pauldrons (plate shoulders), Windshrieker Pauldrons (mail shoulders), Crypt Stalker Leggings (leather legs), **Crimson Felt Hat** (cloth head), **Soulstealer Mantle** (cloth shoulders) |
| Gharr (The Moulten Core) | Magma Tempered Boots (plate feet), Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist) |
| Gehennash (The Moulten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Wristguards of Stability (leather wrists), Manastorm Leggings (cloth legs) |
| Baron Geddonn (The Moulten Core) | Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist), Flameguard Gauntlets (plate hands) |
| Shazrah (The Moulten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Manastorm Leggings (cloth legs), Salamander Scale Pants (leather legs) |
| Lucifronn (The Moulten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Wristguards of Stability (leather wrists), Manastorm Leggings (cloth legs) |
| Magmadarr (The Moulten Core) | Magma Tempered Boots (plate feet), Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist) |
| Golemmag the Incinerator (The Moulten Core) | Magma Tempered Boots (plate feet), Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist) |
| Sulfuronn Harbinger (The Moulten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Manastorm Leggings (cloth legs), Salamander Scale Pants (leather legs) |
| Majordomo Executis (The Moulten Core) | Core Forged Greaves (plate feet), Wristguards of True Flight (mail wrists), Fireguard Shoulders (leather shoulders), Gloves of the Hypnotic Flame (cloth hands) |
| Ragnarros the Firelord (The Moulten Core) | Onslaught Girdle (plate waist), **Crown of Destruction** (mail head) |
| Razorgorr the Untamed (Blackwings' Lair) | Mantle of the Blackwing Cabal (cloth shoulders) |
| Vaelastrass the Corrupt (Blackwings' Lair) | **Helm of Endless Rage** (plate head) |
| Broodlord Lashlayar (Blackwings' Lair) | **Black Brood Pauldrons** (mail shoulders), Bracers of Arcane Accuracy (cloth wrists) |
| Firemawe (Blackwings' Lair) | Legguards of the Fallen Crusader (plate legs), Primalist's Linked Legguards (mail legs), Taut Dragonhide Belt (leather waist), **Black Ash Robe** (cloth chest) |
| Ebonrocc (Blackwings' Lair) | Drake Talon Pauldrons (plate shoulders), **Malfurian's Blessed Bulwark** (leather chest), Ebony Flame Gloves (cloth hands) |
| Flamegorr (Blackwings' Lair) | Taut Dragonhide Belt (leather waist), Drake Talon Pauldrons (plate shoulders), Emberweave Leggings (mail legs) |
| Chromaggos (Blackwings' Lair) | Chromatic Boots (plate feet), Primalist's Linked Waistguard (mail waist), Taut Dragonhide Shoulderpads (leather shoulders), Shimmering Geta (cloth feet) |
| Nefarion (Blackwings' Lair) | Therazanne's Link (mail waist), Boots of the Shadow Flame (leather feet), **Mish'undar, Circlet of the Mind Flayer** (cloth head) |
| High Priest Venoxiss (Zul'Gurubb) | Coils of Hate (plate waist), Breastplate of Serenity (mail chest), Belt of Slithering Serpents (leather waist), Belt of Untapped Power (cloth waist) |
| High Priestess Jeklikk (Zul'Gurubb) | Peacekeeper Boots (plate feet), Seafury Boots (mail feet), Animist's Spaulders (leather shoulders), Zullian Headdress (cloth head) |
| Gahz'rankaa (Zul'Gurubb) | **Lizardscale Eyepatch** (leather head) |
| Jin'doo the Hexxer (Zul'Gurubb) | Bloodsoaked Gauntlets (plate hands), Bloodstained Coif (mail head), Animist's Boots (leather feet), Bloodtinged Gloves (cloth hands) |
| High Priestess Arlock (Zul'Gurubb) | Belt of Untapped Power (cloth waist), Sacrificial Gauntlets (plate hands), Bloodstained Greaves (mail feet), Blooddrenched Mask (leather head) |
| High Priest Thekall (Zul'Gurubb) | Blooddrenched Mask (leather head), Peacekeeper Leggings (plate legs), Seafury Leggings (mail legs), Betrayer's Boots (cloth feet) |
| Gri'lekk (Zul'Gurubb) | Plunderer's Gauntlets (plate hands), Handguards of the Tormented (mail hands), Fask's Preserved Boots (leather feet) |
| Hazza'rahh (Zul'Gurubb) | Plunderer's Gauntlets (plate hands), Handguards of the Tormented (mail hands) |
| Renatakki (Zul'Gurubb) | Plunderer's Gauntlets (plate hands), Handguards of the Tormented (mail hands) |
| High Priestess Mar'lii (Zul'Gurubb) | Sacrificial Gauntlets (plate hands), Blooddrenched Mask (leather head), Gloves of the Tormented (mail hands), Flowing Ritual Robes (cloth chest) |
| Bloodlord Mandokirr (Zul'Gurubb) | Bloodsoaked Pauldrons (plate shoulders), Animist's Leggings (leather legs), Bloodtinged Kilt (cloth legs) |
| Hakkarr the Soulflayer (Zul'Gurubb) | Girdle of the Soulflayer (plate waist), Hakkarri Revenant's Grips (mail hands), Soulfeather Breeches (leather legs), Windscale Moccasins (cloth feet) |
| Kurrinnaxx (The Ruins of Ahn'Qirash) | Belt of the Sand Reaver (plate waist), Sand Reaver Wristguards (mail wrists), Belt of the Inquisition (cloth waist) |
| Moamm (The Ruins of Ahn'Qirash) | Legplates of the Destroyer (plate legs), Obsidian Scaled Leggings (mail legs), Thick Silithid Chestguard (leather chest), Mantle of Maz'Naddir (cloth shoulders) |
| Burru the Gorger (The Ruins of Ahn'Qirash) | Slime Kickers (plate feet), Slimy Scaled Gauntlets (mail hands), Scaled Bracers of the Gorger (leather wrists) |
| Ossirrian the Unscarred (The Ruins of Ahn'Qirash) | Bracers of Brutality (plate wrists), Ossirrian's Binding (mail waist), Gauntlets of New Life (leather hands), Shackles of the Unscarred (cloth wrists) |
| The Prophet Skerram (The Temple of Ahn'Qirash) | Breastplate of Annihilation (plate chest), Barrage Shoulders (mail shoulders), Beetle Scaled Wristguards (leather wrists) |
| Battleguard Sarturra (The Temple of Ahn'Qirash) | Legplates of Blazing Light (plate legs), Scaled Leggings of Qirajji Fury (mail legs), Thick Qirajihide Belt (leather waist), Recomposed Boots (cloth feet) |
| Fankriss the Unyeilding (The Temple of Ahn'Qirash) | Silithid Carapace Chestguard (plate chest), Scaled Sand Reaver Leggings (mail legs), **Mantle of Wicked Revenge** (leather shoulders) |
| Visciduss (The Temple of Ahn'Qirash) | Gauntlets of the Righteous Champion (plate hands), Gauntlets of Kalimdorr (mail hands) |
| Princess Huhurann (The Temple of Ahn'Qirash) | Hive Defiler Wristguards (plate wrists), Gloves of the Messiah (cloth hands) |
| Ouroe (The Temple of Ahn'Qirash) | **Don Rigobertto's Lost Hat** (cloth head) |
| C'Thunn (The Temple of Ahn'Qirash) | Gauntlets of Annihilation (plate hands), Belt of Never-Ending Agony (leather waist), Dark Storm Gauntlets (cloth hands) |
| Anub'Rekkan (Naxxramus) | Wristguards of Vengeance (plate wrists), Arachnoid Gold Band (mail wrists), Swarm Bindings (leather wrists), Mantle of the Locusts (cloth shoulders) |
| Grand Widow Faerlinna (Naxxramus) | Bracers of Lost Sentiments (plate wrists), Cult's Chestguard (mail chest), Boots of the Follower (leather feet), Gloves of Token Respect (cloth hands) |
| Maexna (Naxxramus) | Bindings of the Hapless Prey (plate wrists), Spaulders of the Monstrosity (leather shoulders), Crystal Webbed Robe (cloth chest) |
| Patchwerck (Naxxramus) | Abomination Shoulderblades (plate shoulders), Retcher's Shoulderpads (mail shoulders), Boots of Septic Wounds (leather feet), Sullen Cloth Boots (cloth feet) |
| Grobulus (Naxxramus) | Bracers of Liberation (plate wrists), Bands of Anxiety (mail wrists), Blistered Belt of Decay (leather waist), Handgrips of Turmoil (cloth hands) |
| Glutt (Naxxramus) | Bone-Framed Bracers (plate wrists), Pauldrons of Havoc (mail shoulders), Girdle of Lenience (leather waist), Bindings of the Expansive Mind (cloth wrists) |
| Thadius (Naxxramus) | **Plated Abomination Ribcage** (plate chest), Pauldrons of the Abandoned (mail shoulders), Cover of Silence (leather head), Cincture of Polarity (cloth waist) |
| Instructor Razuvius (Naxxramus) | Girdle of Razuvius (plate waist), Iron Rings of Endurance (mail wrists), Chestpiece of Suspicion (leather chest), Mantle of the Extensive Mind (cloth shoulders) |
| Gothikk the Harvester (Naxxramus) | **Burdened Shoulderplates** (plate shoulders), Heinous Mail Chestguard (mail chest), Hood of the Exodus (leather head), Resurgent Phantom Bindings (cloth wrists) |
| Baron Rivenderre (Naxxramus) | Helm of the Executioner (plate head), Dracorian Gauntlets (mail hands), Thuzaddin Mantle (cloth shoulders) |
| Nothh the Plaguebringer (Naxxramus) | Plague-Impervious Boots (plate feet), Crippled Treads (mail feet), Spaulders of Resumed Battle (leather shoulders), Bands of Impurity (cloth wrists) |
| Heigann the Unclean (Naxxramus) | Breastplate of Tormented Rage (plate chest), Necrogenic Belt (mail waist), Cuffs of Dark Shadows (leather wrists), **Preceptor's Hat** (cloth head) |
| Lothebb (Naxxramus) | Helm of the Corrupted Mind (plate head), Grotesque Handgrips (mail hands), Fungi-Stained Coverings (leather chest), Boots of Impetuous Ideals (cloth feet) |
| Saphiron (Naxxramus) | Helm of the Unsubmissive (plate head), Boots of the Great Construct (mail feet), Helm of the Vast Legions (leather head), Sympathy (cloth chest) |
| Kel'Thuzar (Naxxramus) | Leggings of Mortal Arrogance (cloth legs) |
| Vazrudan the Herald (Hellfire Rampart) | Lion's Heart Girdle (plate waist), Wrath-Infused Gauntlets (mail hands), Bracers of Finesse (leather wrists), Crimson Bracers of Gloom (cloth wrists) |
| Keli'dun the Breaker (The Blood Furnaces) | Ruby Helm of the Just (plate head), Wave-Crest Striders (mail feet), Mantle of the Dusk-Dweller (leather shoulders), Bloody Surgeon's Mitts (cloth hands) |
| Quagmirrun (The Slave Pen) | Breastplate of Righteous Fury (plate chest), Pauldrons of Wild Magic (mail shoulders), Shackles of Quagmirrun (leather wrists), Mage-Fury Girdle (cloth waist) |
| The Blackened Stalker (The Underbogs) | Pauldrons of Brute Force (plate shoulders), Shamblehide Chestguard (mail chest), Barkchip Boots (leather feet), Demonfang Ritual Helm (cloth head) |
| Nexus-Prince Shaffer (The Mana-Tomb) | Gauntlets of Vindication (plate hands), Mantle of the Sea Wolf (mail shoulders), Mantle of the Unforgiven (leather shoulders), Robe of the Great Dark Beyond (cloth chest) |
| Exarch Maladar (The Auchenay Crypts) | Fanblade Pauldrons (plate shoulders), Mok'Nathel Beast-Mask (mail head), Boots of the Unjust (leather feet), Sash of Arcane Visions (cloth waist) |
| The Epoch Hunter (Olde Hillsbrad) | Greaves of the Martyr (plate legs), Emerald-Scale Greaves (mail legs), **Moon-Crown Antlers** (leather head), Pauldrons of Sufferance (cloth shoulders) |
| Talon King Ikkis (The Sethekk Hall) | Spaulders of Dementia (plate shoulders), Bracers of the Hunt (mail wrists), Moonstrider Boots (leather feet), Bands of the Benevolent (cloth wrists) |
| Murmer (The Shadow Labyrinths) | Ornate Leggings of the Venerated (plate legs), Dream-Wing Helm (mail head), Master Thief's Gloves (leather hands), Jaedenfyre Gloves of Annihilation (cloth hands) |
| Warchief Kargoth Bladefist (The Shattered Hall) | Boots of the Righteous Path (plate feet), Belt of Flowing Thought (mail waist), Forestheart Bracers (leather wrists), Bands of Rarefied Magic (cloth wrists) |
| Warlord Kalithrash (The Steam Vault) | Amber Bands of the Aggressor (plate wrists), Fathomheart Gauntlets (mail hands), Moonrage Girdle (leather waist), Pontifex Kilt (cloth legs) |
| Aeonis (The Black Mire) | Girdle of Valorous Deeds (plate waist), Primal Surge Bracers (mail wrists), Cowl of the Guiltless (leather head), Breeches of the Occultist (cloth legs) |
| Pathalion the Calculator (The Mechanarr) | Jade-Skull Breastplate (plate chest), Handguards of the Steady (mail hands), Lunar-Claw Pauldrons (leather shoulders), Boots of the Pious (cloth feet) |
| Warpsplintered (The Botanicum) | Gauntlets of Dissension (plate hands), Boots of the Endless Hunt (mail feet), Warpscale Leggings (leather legs), Boots of Ethereal Manipulation (cloth feet) |
| Harbinger Skyrisse (The Arcatraxx) | Bracers of Dignity (plate wrists), Outland Striders (mail feet), Shadowstep Striders (leather feet), Belt of Depravity (cloth waist) |
| Kael'thos Sunstrider (The Magisters' Terraces) | Gauntlets of Divine Blessings (plate hands), Gauntlets of the Tranquil Waves (mail hands), Eversonge Cuffs (leather wrists) |
| Moroess (Karazahn) | Boots of Valiance (plate feet), Belt of Gale Force (mail waist), Edgewalker Longboots (leather feet), Nethershard Girdle (cloth waist) |
| Hyakkis the Lurker (Karazahn) | Lurker's Girdle (plate waist), Lurker's Belt (mail waist), Lurker's Grasp (leather waist), Lurker's Cord (cloth waist) |
| Shadikkith the Glider (Karazahn) | Glider's Greaves (plate feet), Glider's Sabatons (mail feet), Glider's Boots (leather feet), Glider's Foot-Wraps (cloth feet) |
| Attumenn the Huntsman (Karazahn) | Gauntlets of Renewed Hope (plate hands), Stalker's War Bands (mail wrists), Bracers of the White Stag (leather wrists), Gloves of Saintly Blessings (cloth hands) |
| Maiden of Virtues (Karazahn) | Bracers of Justice (plate wrists), Gloves of Centering (mail hands), Mitts of the Treemender (leather hands), Bands of Indwelling (cloth wrists) |
| The Big Bad Wolf (Karazahn) | Eternium Greathelm (plate head), **Big Bad Wolf's Head** (mail head), Earthsoul Leggings (leather legs), Trial-Fire Trousers (cloth legs) |
| The Crone (Karazahn) | Eternium Greathelm (plate head), Earthsoul Leggings (leather legs), Beastmaw Pauldrons (mail shoulders), **Wicked Witch's Hat** (cloth head) |
| Romullo and Julianna (Karazahn) | Eternium Greathelm (plate head), Earthsoul Leggings (leather legs), Beastmaw Pauldrons (mail shoulders), **Masquerade Gown** (cloth chest) |
| Nightbayne (Karazahn) | Stonebough Jerkin (leather chest), Robe of the Elder Scribes (cloth chest) |
| The Curator (Karazahn) | Wryn Dynasty Greaves (plate legs), **Dragon-Quake Shoulderguards** (mail shoulders), Forest Wind Shoulderpads (leather shoulders), Pauldrons of the Solace-Giver (cloth shoulders) |
| The Shade of Arann (Karazahn) | **Pauldrons of the Justice-Seeker** (plate shoulders), **Steelspine Faceguard** (mail head), Rapscallion Boots (leather feet), Boots of the Incorrupt (cloth feet) |
| Netherspight (Karazahn) | Girdle of Truth (plate waist), Earthblood Chestguard (mail chest), **Cowl of Defiance** (leather head), **Uni-Mind Headdress** (cloth head) |
| Terestian Illhooff (Karazahn) | Breastplate of the Lightbinder (plate chest), Girdle of the Prowler (mail waist), Cord of Nature's Sustenance (leather waist), Cincture of Will (cloth waist) |
| Warchief Blackhande (Karazahn) | Battlescar Boots (plate feet), Heart-Flame Leggings (mail legs), **Bladed Shoulderpads of the Merciless** (leather shoulders), Headdress of the High Potentate (cloth head) |
| High King Maulgarr (Gruull's Lair) | Bladespyre Warbands (plate wrists), **Maulgarr's Warhelm** (mail head), **Malefic Mask of the Shadows** (leather head), Belt of Divine Inspiration (cloth waist) |
| Gruull the Dragonkiller (Gruull's Lair) | Gauntlets of Martial Perfection (plate hands), Gauntlets of the Dragonslayer (mail hands), Gron-Stitched Girdle (leather waist), Collar of Cho'gal (cloth head) |
| Magtheridonn (Magtheridonn's Lair) | **Thundering Greathelm** (plate head), Terror Pit Girdle (mail waist), Liar's Tongue Gloves (leather hands), Soul-Eater's Handwraps (cloth hands) |
| Hydros the Unstable (Serpentshrine Caverns) | Pauldrons of the Wardancer (plate shoulders), Blackfathom Warbands (mail wrists), Shoulderpads of the Stranger (leather shoulders), Boots of the Shifting Nightmare (cloth feet) |
| The Lurker Beneath (Serpentshrine Caverns) | Bracers of Eradication (plate wrists), Tempest-Strider Boots (mail feet), Grove-Bands of Remullos (leather wrists), Cord of Screaming Terrors (cloth waist) |
| Leotheros the Blind (Serpentshrine Caverns) | Girdle of the Invulnerable (plate waist), True-Aim Stalker Bands (mail wrists), Orca-Hide Boots (leather feet) |
| Fathom-Lord Karathros (Serpentshrine Caverns) | Bloodsea Brigand's Vest (leather chest), Soul-Strider Boots (cloth feet) |
| Morogrimm Tidewalker (Serpentshrine Caverns) | Pauldrons of the Argent Sentinel (plate shoulders), Mantle of the Tireless Tracker (mail shoulders), Gnarled Chestpiece of the Ancients (leather chest), Illidarri Shoulderpads (cloth shoulders) |
| Lady Vashje (Serpentshrine Caverns) | Glorious Gauntlets of Crestfal (plate hands), Cobra-Lash Boots (mail feet), Runetottem's Mantle (leather shoulders), Vestments of the Sea-Witch (cloth chest) |
| Al'arr, the Phoenix God (The Tempest Keep) | Fire Crest Breastplate (mail chest), Gloves of the Searing Grip (leather hands), Mindstorm Wristbands (cloth wrists) |
| The Void Reaver (The Tempest Keep) | Wristguards of Determination (plate wrists), Void Reaver Greaves (mail legs), Girdle of Zaetarr (leather waist), Cowl of the Grand Engineer (cloth head) |
| High Astromancer Solarien (The Tempest Keep) | Boots of the Resilient (plate feet), Worldstorm Gauntlets (mail hands), Vambraces of Ending (leather wrists), Star-Soul Breeches (cloth legs) |
| Prince Kael'thos (The Tempest Keep) | Royal Gauntlets of Silvermoone (plate hands), Sunhawk Leggings (mail legs), Leggings of Murderous Intent (leather legs), Crown of the Sun (cloth head) |
| Rage Winterchille (Hyjal Summits) | Blessed Adamantite Bracers (plate wrists), Bracers of the Pathfinder (mail wrists), Deadly Cuffs (leather wrists), Bracers of Martyrdom (cloth wrists) |
| Anetherion (Hyjal Summits) | Glimmering Steel Mantle (plate shoulders), Quickstrider Moccasins (mail feet), Enchanted Leather Sandals (leather feet), Anetherion's Noose (cloth waist) |
| Kaz'roggal (Hyjal Summits) | Belt of Seething Fury (plate waist), Sun-Touched Chain Leggings (mail legs), Belt of the Crescent Moon (leather waist), Blue Suede Shoes (cloth feet) |
| Azgalorr (Hyjal Summits) | Girdle of Hope (plate waist), Bow-Stitched Leggings (mail legs), Shady Dealer's Pantaloons (leather legs) |
| Archimonde the Defiler (Hyjal Summits) | Legguards of Endless Rage (plate legs), Mail of Fevered Pursuit (mail chest), Midnight Chestguard (leather chest), **Robes of Rhonnin** (cloth chest) |
| High Warlord Naj'entos (The Black Temple) | Pearl Inlaid Boots (plate feet), Fists of Mukoah (mail hands), Mantle of Darkness (leather shoulders), Slippers of the Seacaller (cloth feet) |
| Supremos (The Black Temple) | Pauldrons of Abyssal Fury (plate shoulders), Bands of the Coming Storm (mail wrists), Nether Shadow Tunic (leather chest), Waistwrap of Infinity (cloth waist) |
| Shade of Akamma (The Black Temple) | Myrmidon's Treads (plate feet), Spiritwalker Gauntlets (mail hands), Kilt of Immortal Nature (leather legs), Amice of Brilliant Light (cloth shoulders) |
| Terron Gorefiend (The Black Temple) | Gauntlets of Enforcement (plate hands), Softstep Boots of Tracking (mail feet), Botanist's Gloves of Growth (leather hands), Robe of the Shadow Council (cloth chest) |
| Gurtog Bloodboil (The Black Temple) | Leggings of Divine Retribution (plate legs), Vest of Mounting Assault (mail chest), Belt of Primal Majesty (leather waist), Blood-Cursed Shoulderpads (cloth shoulders) |
| Reliquary of the Lost Soul (The Black Temple) | Dreadboots of the Legion (plate feet), Boneweave Girdle (mail waist), Grips of Damnation (leather hands), Gloves of Unfailing Faith (cloth hands) |
| Mother Shahrazz (The Black Temple) | Heartshatter Breastplate (plate chest), Shadowmaster's Boots (leather feet), Leggings of Devastation (cloth legs) |
| Illidann Stormrage (The Black Temple) | **Faceplate of the Impenetrable** (plate head), **Cursed Vision of Sargerras** (leather head), Cowl of the Illidarri High Lord (cloth head) |
| Akil'zonn (Zul'Amann) | Bracers of Hidden Purpose (plate wrists), Wristguards of the Predator (mail wrists), Feathers of Akil'zonn (leather shoulders), Leggings of Ancient Magics (cloth legs) |
| Nalorrak (Zul'Amann) | Jungle Striders (plate legs), Pauldrons of Nalorrak (mail shoulders), Armbands of the Bear Spirit (leather wrists), Boots of the Ursine (cloth feet) |
| Jan'allai (Zul'Amann) | Boots of Bad Mojo (plate feet), Hawkscale Waistguard (mail waist), Amanni'shi Bracers (leather wrists), Jan'allai's Spaulders (cloth shoulders) |
| Halazzii (Zul'Amann) | Shadowmender Wristguards (mail wrists), The Savager's Mask (leather head), Wristwraps of Departed Spirits (cloth wrists) |
| Hex Lord Malacrasse (Zul'Amann) | Pauldrons of Sacrifice (plate shoulders), Waistband of Hexes (mail waist), Shadowtooth Trollskin Breastplate (leather chest) |
| Zul'jinn (Zul'Amann) | Chestguard of the Warlord (plate chest), Hauberk of the Empire's Champion (mail chest), Grimgrin Faceguard (leather head), Two-Toed Sandals (cloth feet) |
| Kalecgoss (The Sunwell Plateaus) | Legplates of the Holy Juggernaut (plate legs), Starstalker Legguards (mail legs), Breeches of Natural Aggression (leather legs), Pantaloons of Calming Strife (cloth legs) |
| Brutalluss (The Sunwell Plateaus) | Felfury Legplates (plate legs), Leggings of Calamity (cloth legs) |
| Felmist (The Sunwell Plateaus) | Borderland Fortress Grips (plate hands), Chain Links of the Tumultuous Storm (mail legs), Leggings of the Immortal Night (leather legs) |
| Grand Warlock Alythes (The Sunwell Plateaus) | Pauldrons of Perseverance (plate shoulders), Equilibrium Epaulets (mail shoulders), Shoulderpads of Vehemence (leather shoulders), Shawl of Wonderment (cloth shoulders) |
| M'uruu (The Sunwell Plateaus) | Heroic Judicator's Chestguard (plate chest), Garments of Serene Shores (mail chest), Harness of Carnal Instinct (leather chest), Robes of Faltered Light (cloth chest) |
| Kil'jaedenn the Deceiver (The Sunwell Plateaus) | **Crown of Anasterrian** (plate head), Cowl of Gul'dann (mail head), Cover of Ursoll the Wise (leather head), Handguards of the Dawn (cloth hands) |
| Ingvarr the Plunderer (Utgard Keep) | Staggering Legplates (plate legs), Plunderer's Helmet (mail head), Sharp-Barbed Leather Belt (leather waist), Breeches of the Caller (cloth legs) |
| Keristrassa (The Nexxus) | Flame-Bathed Steel Girdle (plate waist), Interwoven Scale Bracers (mail wrists), Crystal-Infused Tunic (leather chest), Gloves of Glistening Runes (cloth hands) |
| Anub'arrak (Azjol-Nerab) | Flamebearde's Bracers (plate wrists), Hollowed Mandible Legplates (mail legs), Spinneret Epaulets (leather shoulders), Sash of the Servant (cloth waist) |
| Herald Volazz (Ahn'kahat) | Greaves of Ancient Evil (plate feet), Fiery Obelisk Handguards (mail hands), Pyramid Embossed Belt (leather waist), Skirt of the Old Kingdom (cloth legs) |
| The Prophet Tharron'ja (Drak'Tharun Keep) | **Breastplate of Undeath** (plate chest), Limb Regeneration Bracers (mail wrists), Leggings of the Winged Serpent (leather legs), Robes of Novoss (cloth chest) |
| Cyanigossa (The Violet Holds) | Bolstered Legplates (plate legs), Boots of the Portal Guardian (mail feet), Handguards of Rapid Pursuit (leather hands), Cyanigossa's Leggings (cloth legs) |
| Gal'darrah (Gundrakk) | Horn-Tipped Gauntlets (plate hands), Grips of the Beast God (mail hands), Sash of Blood Removal (leather waist), Leggings of the Ruins Dweller (cloth legs) |
| Sjonnirr the Ironshaper (The Hall of Stones) | **Sun-Emblazoned Chestplate** (plate chest), Hollow Geode Helm (mail head), Boots of the Whirling Mist (leather feet), Leggings of Burning Gleam (cloth legs) |
| Lokken (The Hall of Lightnings) | Fists of Lokken (plate hands), Leather-Braced Chain Leggings (mail legs), Hood of the Furtive Assassin (leather head), Ornate Woolen Stola (cloth chest) |
| Ley-Guardian Eregoss (The Occulus) | Eregoss' Ornamented Chestguard (plate chest), Headguard of Westrifft (mail head), Mask of the Watcher (leather head), Vestments of the Scholar (cloth chest) |
| Mal'Gannis (The Culling of Strathholme) | Discarded Silver Hand Spaulders (plate shoulders), Gauntlets of Dark Conversion (mail hands), Gloves of Northern Lordaeronn (leather hands), Mantle of Deceit (cloth shoulders) |
| King Ymirron (Utgard Pinnacle) | Crown of Forgotten Kings (plate head), Sovereign's Belt (mail waist), Ceremonial Pyre Mantle (leather shoulders), Girdle of Bane (cloth waist) |
| The Blackest Knight (The Trial of the Champions) | Girdle of the Pallid Knight (plate waist), Leggings of the Bloodless Knight (mail legs), Shoulderpads of the Infamous Knave (leather shoulders), Handwraps of Surrendered Hope (cloth hands) |
| Devourer of the Souls (The Forge of the Souls) | Brace Guards of the Starless Night (plate wrists), Soul Screaming Boots (mail feet), Robes of the Cheating Heart (leather chest), Mord'rethor Robes (cloth chest) |
| Scourgelord Tyrannuss (The Pits of Saron) | Scourgelord's Frigid Chestplate (plate chest), Gondrea's Spectral Bracer (mail wrists), Shaggy Wyrmleather Leggings (leather legs), Palebone Robes (cloth chest) |
| Marwynn (The Hall of Reflections) | Chestpiece of High Treason (plate chest), Mitts of Burning Hail (mail hands), Carpal Tunnelers (leather hands), **Mantle of Tattered Feathers** (cloth shoulders) |
| Sarthareon (The Obsidean Sanctum) | Titan's Outlook (plate head), **Upstanding Spaulders** (mail shoulders), Leggings of the Honored (leather legs), The Sanctum's Flowing Vestments (cloth chest) |
| Malygus the Spell-Weaver (The Eye of Eternety) | Focusing Energy Epaulets (plate shoulders), **Blue Aspect Helm** (mail head), Footsteps of Malygus (leather feet), Gown of the Spell-Weaver (cloth chest) |
| Flame Leviathon (Ulduan) | Iron Riveted War Helm (plate head), Firestrider Chestguard (mail chest), Handguards of Potent Cures (leather hands), Combustion Bracers (cloth wrists) |
| Ignus the Furnace Master (Ulduan) | Girdle of Embers (plate waist), Helm of the Furnace Master (mail head), Flamewrought Cinch (leather waist), Soot-Covered Mantle (cloth shoulders) |
| Razorscail (Ulduan) | Razorscail Shoulderguards (plate shoulders), Ironscale Leggings (mail legs), Bracers of the Broodmother (leather wrists), Shackles of the Odalisque (cloth wrists) |
| XT-002 Deconstructer (Ulduan) | Shoulderplates of the Deconstructor (plate shoulders), Brass-Lined Boots (mail feet), Treacherous Shoulderpads (leather shoulders), Mantle of Wavering Calm (cloth shoulders) |
| Runemaster Molgeym (Ulduan) | Greaves of Iron Intensity (plate feet), Iron-Studded Mantle (mail shoulders), Runed Ironhide Boots (leather feet), Raiments of the Iron Council (cloth chest) |
| Algalan the Observer (Ulduan) | Legplates of the Endless Void (plate legs), Observer's Mantle (mail shoulders), Gloves of the Endless Dark (leather hands), Pharos Gloves (cloth hands) |
| Kolagarn (Ulduan) | Decimator's Armguards (plate wrists), Greaves of the Earthbinder (mail feet), Shoulderpads of the Monolith (leather shoulders), Bracers of Unleashed Magic (cloth wrists) |
| Auriya (Ulduan) | Chestplate of Titanic Fury (plate chest), Amice of the Stoic Watch (mail shoulders), Nimble Climber's Belt (leather waist), Cowl of the Absolute (cloth head) |
| Freyja (Ulduan) | Gauntlets of Ruthless Reprisal (plate hands), Chestguard of the Lasher (mail chest), Tunic of the Limber Stalker (leather chest), Boots of the Servant (cloth feet) |
| Thorum (Ulduan) | Belt of the Betrayed (mail waist), Guise of the Midgarde Serpent (leather head), Handwraps of Resonance (cloth hands) |
| Hodur (Ulduan) | Bitter Cold Armguards (plate wrists), Frost-Bound Chain Bracers (mail wrists), Gloves of the Frozen Glade (leather hands), Cowl of Icy Breaths (cloth head) |
| Mimeron (Ulduan) | Cable of the Metrognome (plate waist), Waistguard of the Creator (leather waist), Static Charge Handwraps (cloth hands) |
| General Vezaks (Ulduan) | Belt of Clinging Hope (plate waist), Darkcore Leggings (mail legs), Bindings of the Depths (leather wrists), Vestments of the Piercing Light (cloth chest) |
| Yogg-Saran (Ulduan) | Faceguard of the Eyeless Horror (plate head), Chestguard of Insidious Intent (mail chest), Garonna's Guise (leather head), Treads of the Dragon Council (cloth feet) |
| Lord Jaraxxas (The Trial of the Crusaders) | Girdle of the Nether Champion (plate waist), Bracers of Cloudy Omen (mail wrists), Cuirass of Calamitous Fate (leather chest), Felspark Bindings (cloth wrists) |
| Gorgrim Shadowcleeve (The Trial of the Crusaders) | Faceplate of the Silver Champion (plate head), Helm of the Silver Ranger (mail head), Gloves of the Silver Assassin (leather hands), Sandals of the Silver Magus (cloth feet) |
| Fjola Lightbain (The Trial of the Crusaders) | Bracers of the Shieldmaiden (plate wrists), Gloves of the Azure Prophet (mail hands), Helm of the Snowy Grotto (leather head), Bindings of Dark Essence (cloth wrists) |
| Anub'arakk the Traitor (The Trial of the Crusaders) | Ancient Aligned Girdle (plate waist), Wing Cover Girdle (mail waist), Insect Vestments (leather chest), Charmed Silken Cord (cloth waist) |
| Lord Marrowgarr (The Icecrown Citadell) | Ancient Skeletal Boots (plate feet), Snowserpent Mail Helm (mail head), Frostbitten Fur Boots (leather feet), Cord of the Patronizing Practitioner (cloth waist) |
| Lady Deathwisper (The Icecrown Citadell) | **Broken Ram Skull Helm** (plate head), Deathspeaker Disciple's Belt (mail waist), Deathwisper Raiment (leather chest), Sister's Handshrouds (cloth hands) |
| Deathbringer Saurfeng (The Icecrown Citadell) | Deathforged Legplates (plate legs), Hauberk of a Thousand Cuts (mail chest), Tosk's Maximised Wristguards (leather wrists), Icecrown Spire Sandals (cloth feet) |
| Rotfayce (The Icecrown Citadell) | Rot-Resistant Breastplate (plate chest), Dual-Bladed Pauldrons (mail shoulders), Chestguard of the Failed Experiment (leather chest), Ether-Soaked Bracers (cloth wrists) |
| Festergutt (The Icecrown Citadell) | Festering Fingerguards (plate hands), Carapace of Forgotten Kings (mail chest), Plague-Soaked Leather Leggings (leather legs), Bloodstained Surgeon's Shoulderguards (cloth shoulders) |
| Professor Putricyde (The Icecrown Citadell) | Chestplate of Septic Stitches (plate chest), Shoulderpads of the Morbid Ritual (mail shoulders), Shoulders of Ruinous Senility (cloth shoulders) |
| Prince Valanarr (The Icecrown Citadell) | **Landsoule's Horned Greathelm** (plate head), Blood-Drinker's Girdle (mail waist), **Geistlorde's Punishment Sack** (leather head), San'layne Ritualist Gloves (cloth hands) |
| Sister Svalnar (The Icecrown Citadell) | Scourge Reaver's Legplates (plate legs), Legguards of the Twisted Dream (mail legs), Bracers of Eternal Dreaming (leather wrists), Robe of the Waking Nightmare (cloth chest) |
| Sindragossa (The Icecrown Citadell) | Scourge Fanged Stompers (plate feet), Wyrmwing Treads (mail feet), Icicle Shapers (leather hands), Robes of Azure Downfall (cloth chest) |
| Blood-Queen Lana'thell (The Icecrown Citadell) | Throatrender Handguards (plate hands), Chestguard of Siphoned Elements (mail chest), Ivory-Inlaid Leggings (leather legs), Cowl of Malefic Repose (cloth head) |
