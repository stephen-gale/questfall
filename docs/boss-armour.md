# Bosses' own armour

Steve, 2026-12-24, asked for armour of no set beside bosses' weapons and shields, in all three worlds: "Names, plus the iconic pieces modelled". Each piece has WoW's name and, since 2026-12-29 (Steve: "Can't we do all of it"), a drawing of its own after WoW's own model of that very item: eight unrelated pieces a sheet (`scripts/suits/suits_boss_*.py`), laid over each race's body by the tailor. Which sheet each is on: `src/ui/armourSkins.ts`; which picture it was drawn after: `scripts/suits/pictures.txt` (151 have none in WoW's data of anyone wearing them: drawn as their kind, in their icon's colours). The eight in **bold** are models of their own, older (`scripts/blender/iconic.py`, `iconic2.py`), on every race that can wear them. The rows: `src/engine/bossArmour.ts`. How often and how good: `docs/mechanics.md`, "Bosses' own loot". Of WoW's 2,300 or so, 679 are here: the best known first, then so that every class has something from as many bosses as can be.

On 2026-12-31 (Steve: "Yes, helms and shoulders") all 180 helms and shoulder pieces were set beside WoW's own model turned right round, eight views, and nearly all drawn again; the 42 that had been models of their own came on to sheets then.

A boss leaves only what your class wears, and helms and shoulders only from level 20.

| Boss | Leaves |
| --- | --- |
| Jergosh the Invoker (Ragefire Chasm) | Cavedweller Bracers (mail wrists) |
| Bazzalan (Ragefire Chasm) | Chasm Walkers (leather feet) |
| Lady Anacondra (Wailing Caverns) | Lady Anacondra's Satin Cuffs (cloth wrists) |
| Mutanus the Devourer (Wailing Caverns) | Mutant Scale Breastplate (plate chest) |
| Rhahk'Zor (The Deadmines) | Ogre-Sized Belt (mail waist) |
| Sneed (The Deadmines) | Goblin Treekickers (plate feet) |
| Gilnid (The Deadmines) | Smelting Pants (leather legs) |
| Captain Greenskin (The Deadmines) | Captain's Tricorne (cloth head) |
| Baron Silverlaine (Shadowfang Keep) | Baron Silverlaine's Greaves (plate feet), Shadowfang Pauldrons (mail shoulders) |
| Commander Springvale (Shadowfang Keep) | Boots of the Predator (leather feet) |
| Archmage Arugal (Shadowfang Keep) | Belt of Arugal (cloth waist) |
| Gelihast (Blackfathom Deeps) | Algae Fists (plate hands) |
| Aku'mai (Blackfathom Deeps) | Moss Cinch (leather waist), Leech Pants (cloth legs) |
| Targorr the Dread (The Stockade) | Blackrock Harness (leather chest) |
| Kam Deepfury (The Stockade) | Bridgebreaker Bindings (cloth wrists) |
| Bruegal Ironknuckle, a rare elite (The Stockade) | Jimmied Handcuffs (mail wrists) |
| Bloodmage Thalnos (Scarlet Monastery Graveyard) | Polished Skullcap (mail head), Bloodmage Mantle (cloth shoulders) |
| Fallen Champion, a rare elite (Scarlet Monastery Graveyard) | Ebon Vise (leather hands) |
| Viscous Fallout (Gnomeregan) | Lead Apron (mail chest) |
| Crowd Pummeler 9-60 (Gnomeregan) | Glitchbot Helm (plate head) |
| Mekgineer Thermaplugg (Gnomeregan) | Electromagnetic Gigaflux Reactivator (cloth head) |
| Dark Iron Ambassador, a rare elite (Gnomeregan) | Emissary Cuffs (leather wrists) |
| Roogug (Razorfen Kraul) | Carnal Britches (mail legs), Geomancer Headdress (leather head) |
| Death Speaker Jargba (Razorfen Kraul) | Death Speaker Robes (cloth chest) |
| Houndmaster Loksey (Scarlet Monastery Library) | Dog Training Gloves (leather hands) |
| Arcanist Doan (Scarlet Monastery Library) | Mantle of Doan (cloth shoulders) |
| Herod (Scarlet Monastery Armory) | Herod's Shoulder (plate shoulders), Raging Berserker's Helm (plate head) |
| High Inquisitor Whitemane (Scarlet Monastery Cathedral) | Deft Strike Treads (mail feet), Incarnadine Scarlet Spaulders (leather shoulders), Leggings of Hallowed Fire (cloth legs), Whitemane's Chapeau (cloth head) |
| Tuten'kash (Razorfen Downs) | Carapace of Tuten'kash (plate chest) |
| Amnennar the Coldbringer (Razorfen Downs) | Deathchill Armor (mail chest), Bonefingers (leather hands), Decaying Flesh Bands (cloth wrists) |
| Revelosh (Uldaman) | Revelosh's Pauldrons (mail shoulders), Revelosh's Spaulders (leather shoulders) |
| Galgann Firehammer (Uldaman) | Flameseer Mantle (cloth shoulders) |
| Archaedas (Uldaman) | Horned Viking Helmet (plate head) |
| Hydromancer Velratha (Zul'Farrak) | Zealot Plate (plate chest), Deep Ritual Girdle (mail waist) |
| Chief Ukorz Sandscalp (Zul'Farrak) | Farraki Ceremonial Robes (cloth chest) |
| Zerillis, a rare elite (Zul'Farrak) | Sandstalker Ankleguards (leather feet) |
| Noxxion (Maraudon) | Noxxion's Shackles (plate wrists) |
| Princess Theradras (Maraudon) | Bracers of the Stone Princess (mail wrists), Eye of Theradras (cloth head) |
| Meshlok the Harvester, a rare elite (Maraudon) | Fungus Shroud Armor (leather chest) |
| Atal'alarion (The Temple of Atal'Hakkar) | Atal'alarion's Tusk Ring (plate waist) |
| Jammal'an the Prophet (The Temple of Atal'Hakkar) | Leggings of Freedom and Sorrow (leather legs) |
| Avatar of Hakkar (The Temple of Atal'Hakkar) | Embrace of the Wind Serpent (cloth chest) |
| Shade of Eranikus (The Temple of Atal'Hakkar) | Horns of Eranikus (mail head) |
| Pyromancer Loregrain (Blackrock Depths) | Flamestrider Robes (leather chest) |
| Lord Incendius (Blackrock Depths) | Flameweave Cuffs (cloth wrists) |
| Doom'rel (Blackrock Depths) | **Deathdealer Breastplate** (mail chest) |
| Magmus (Blackrock Depths) | Golem Skull Helm (plate head) |
| Highlord Omokk (Lower Blackrock Spire) | Plate of the Shaman King (plate chest), Ogre Highlord's Casque (mail head) |
| War Master Voone (Lower Blackrock Spire) | Kayser's Boots of Precision (cloth feet) |
| Halycon (Lower Blackrock Spire) | Pads of the Dread Wolf (leather feet) |
| Zevrim Thornhoof (Dire Maul East) | Gloves of Shadowy Mist (cloth hands) |
| Alzzin the Wildshaper (Dire Maul East) | Demondash Spaulders (plate waist), Energized Chestplate (mail chest), Gloves of Restoration (leather hands) |
| Magister Kalendris (Dire Maul West) | Magically Sealed Bracers (plate wrists) |
| Prince Tortheldrin (Dire Maul West) | Silvermoon Leggings (mail legs), Bracers of the Eclipse (leather wrists) |
| Tsu'zee, a rare elite (Dire Maul West) | Brightspark Gloves (cloth hands) |
| Guard Mol'dar (Dire Maul North) | Bulky Iron Spaulders (plate shoulders), Denwatcher's Shoulders (mail shoulders) |
| Guard Slip'kik (Dire Maul North) | Bulky Iron Spaulders (plate shoulders), Denwatcher's Shoulders (mail shoulders) |
| Captain Kromcrush (Dire Maul North) | Mugger's Belt (leather waist) |
| King Gordok (Dire Maul North) | Crown of the Ogre King (cloth head) |
| Warchief Rend Blackhand (Upper Blackrock Spire) | Feralsurge Girdle (mail waist), Eye of Rend (leather head) |
| General Drakkisath (Upper Blackrock Spire) | Brigam Girdle (plate waist), Spellweaver's Turban (cloth head) |
| Jandice Barov (Scholomance) | Ghostwoven Legguards (leather legs), Wraithplate Leggings (plate legs) |
| Marduk Blackpool (Scholomance) | Death Knight Sabatons (plate feet) |
| Ras Frostwhisper (Scholomance) | Alanna's Embrace (cloth chest) |
| Darkmaster Gandling (Scholomance) | Shoulderguards of Painful Lessons (plate shoulders), Detention Strap (mail waist) |
| Balnazzar (Stratholme Main Gate) | Grand Crusader's Helm (plate head), Wyrmtongue Shoulders (leather shoulders), Fire Striders (cloth feet) |
| Hearthsinger Forresten, a rare elite (Stratholme Main Gate) | Woollies of the Prancing Minstrel (mail legs) |
| Baroness Anastari (Stratholme Service Entrance) | Windshrieker Pauldrons (mail shoulders) |
| Nerub'enkan (Stratholme Service Entrance) | Acid-etched Pauldrons (plate shoulders), Crypt Stalker Leggings (leather legs) |
| Magistrate Barthilas (Stratholme Service Entrance) | Crimson Felt Hat (cloth head), Death Grips (plate hands) |
| Ramstein the Gorger (Stratholme Service Entrance) | Soulstealer Mantle (cloth shoulders) |
| Garr (Molten Core) | Magma Tempered Boots (plate feet), Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist), Flamewaker Legplates (plate legs), Flameguard Gauntlets (plate hands), Dark Iron Helm (Death Knight only, plate head) |
| Gehennas (Molten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Wristguards of Stability (leather wrists), Manastorm Leggings (cloth legs), Salamander Scale Pants (leather legs) |
| Baron Geddon (Molten Core) | Magma Tempered Boots (plate feet), Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist), Flamewaker Legplates (plate legs), Flameguard Gauntlets (plate hands), Dark Iron Shoulders (Death Knight only, plate shoulders) |
| Shazzrah (Molten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Wristguards of Stability (leather wrists), Manastorm Leggings (cloth legs), Salamander Scale Pants (leather legs) |
| Lucifron (Molten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Wristguards of Stability (leather wrists), Manastorm Leggings (cloth legs), Salamander Scale Pants (leather legs) |
| Magmadar (Molten Core) | Magma Tempered Boots (plate feet), Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist), Flamewaker Legplates (plate legs), Flameguard Gauntlets (plate hands) |
| Golemagg the Incinerator (Molten Core) | Magma Tempered Boots (plate feet), Sabatons of the Flamewalker (mail feet), Aged Core Leather Gloves (leather hands), Mana Igniting Cord (cloth waist), Flamewaker Legplates (plate legs), Flameguard Gauntlets (plate hands), Dark Iron Plate (Death Knight only, plate chest) |
| Sulfuron Harbinger (Molten Core) | Flamewaker Legplates (plate legs), Helm of the Lifegiver (mail head), Wristguards of Stability (leather wrists), Manastorm Leggings (cloth legs), Salamander Scale Pants (leather legs) |
| Majordomo Executus (Molten Core) | Core Forged Greaves (plate feet), Wristguards of True Flight (mail wrists), Fireguard Shoulders (leather shoulders), Gloves of the Hypnotic Flame (cloth hands) |
| Ragnaros (Molten Core) | Onslaught Girdle (plate waist), Crown of Destruction (mail head) |
| Ordinary mobs (Molten Core) | Dark Iron Bracers (Death Knight only, plate wrists) |
| Razorgore the Untamed (Blackwing Lair) | Mantle of the Blackwing Cabal (cloth shoulders), Dragonbone Wristguards (Death Knight only, plate wrists) |
| Vaelastrasz the Corrupt (Blackwing Lair) | Helm of Endless Rage (plate head) |
| Broodlord Lashlayer (Blackwing Lair) | Black Brood Pauldrons (mail shoulders), Bracers of Arcane Accuracy (cloth wrists) |
| Firemaw (Blackwing Lair) | Legguards of the Fallen Crusader (plate legs), Primalist's Linked Legguards (mail legs), Taut Dragonhide Belt (leather waist), **Black Ash Robe** (cloth chest), Drake Talon Pauldrons (plate shoulders), Gauntlets of the Shining Light (Death Knight only, plate hands) |
| Ebonroc (Blackwing Lair) | Taut Dragonhide Belt (leather waist), Drake Talon Pauldrons (plate shoulders), **Malfurion's Blessed Bulwark** (leather chest), Ebony Flame Gloves (cloth hands), Gauntlets of the Shining Light (Death Knight only, plate hands) |
| Flamegor (Blackwing Lair) | Taut Dragonhide Belt (leather waist), Drake Talon Pauldrons (plate shoulders), Emberweave Leggings (mail legs), Gauntlets of the Shining Light (Death Knight only, plate hands) |
| Chromaggus (Blackwing Lair) | Chromatic Boots (plate feet), Primalist's Linked Waistguard (mail waist), Taut Dragonhide Shoulderpads (leather shoulders), Shimmering Geta (cloth feet), Girdle of the Fallen Crusader (plate waist) |
| Nefarian (Blackwing Lair) | Therazane's Link (mail waist), Boots of the Shadow Flame (leather feet), Mish'undare, Circlet of the Mind Flayer (cloth head), Breastplate of the Chromatic Flight (Death Knight only, plate chest) |
| High Priest Venoxis (Zul'Gurub) | Coils of Hate (plate waist), Breastplate of Serenity (mail chest), Belt of Slithering Serpents (leather waist), Belt of Untapped Power (cloth waist), Zulian Headdress (cloth head), Sacrificial Gauntlets (plate hands), Blooddrenched Mask (leather head), Gloves of the Tormented (mail hands) |
| High Priestess Jeklik (Zul'Gurub) | Belt of Untapped Power (cloth waist), Peacekeeper Boots (plate feet), Seafury Boots (mail feet), Animist's Spaulders (leather shoulders), Zulian Headdress (cloth head), Sacrificial Gauntlets (plate hands), Blooddrenched Mask (leather head), Gloves of the Tormented (mail hands) |
| Gahz'ranka (Zul'Gurub) | Lizardscale Eyepatch (leather head) |
| Jin'do the Hexxer (Zul'Gurub) | Bloodsoaked Gauntlets (plate hands), Bloodstained Coif (mail head), Animist's Boots (leather feet), Bloodtinged Gloves (cloth hands) |
| High Priestess Arlokk (Zul'Gurub) | Belt of Untapped Power (cloth waist), Zulian Headdress (cloth head), Sacrificial Gauntlets (plate hands), Blooddrenched Mask (leather head), Gloves of the Tormented (mail hands) |
| High Priest Thekal (Zul'Gurub) | Belt of Untapped Power (cloth waist), Zulian Headdress (cloth head), Sacrificial Gauntlets (plate hands), Blooddrenched Mask (leather head), Peacekeeper Leggings (plate legs), Seafury Leggings (mail legs), Betrayer's Boots (cloth feet), Gloves of the Tormented (mail hands) |
| Gri'lek (Zul'Gurub) | Plunderer's Gauntlets (plate hands), Handguards of the Tormented (mail hands), Fask's Preserved Boots (leather feet) |
| Hazza'rah (Zul'Gurub) | Plunderer's Gauntlets (plate hands), Handguards of the Tormented (mail hands) |
| Renataki (Zul'Gurub) | Plunderer's Gauntlets (plate hands), Handguards of the Tormented (mail hands) |
| Wushoolay (Zul'Gurub) | Plunderer's Gauntlets (plate hands), Handguards of the Tormented (mail hands) |
| High Priestess Mar'li (Zul'Gurub) | Belt of Untapped Power (cloth waist), Zulian Headdress (cloth head), Sacrificial Gauntlets (plate hands), Bloodstained Greaves (mail feet), Blooddrenched Mask (leather head), Gloves of the Tormented (mail hands), Flowing Ritual Robes (cloth chest) |
| Bloodlord Mandokir (Zul'Gurub) | Bloodsoaked Pauldrons (plate shoulders), Animist's Leggings (leather legs), Bloodtinged Kilt (cloth legs) |
| Hakkar (Zul'Gurub) | Girdle of the Soulflayer (plate waist), Hakkari Revenant's Grips (mail hands), Soulfeather Breeches (leather legs), Windscale Moccasins (cloth feet) |
| Kurinnaxx (Ruins of Ahn'Qiraj) | Belt of the Sand Reaver (plate waist), Sand Reaver Wristguards (mail wrists), Belt of the Inquisition (cloth waist) |
| Moam (Ruins of Ahn'Qiraj) | Legplates of the Destroyer (plate legs), Obsidian Scaled Leggings (mail legs), Thick Silithid Chestguard (leather chest), Mantle of Maz'Nadir (cloth shoulders) |
| Buru the Gorger (Ruins of Ahn'Qiraj) | Slime Kickers (plate feet), Slimy Scaled Gauntlets (mail hands), Scaled Bracers of the Gorger (leather wrists) |
| Ossirian the Unscarred (Ruins of Ahn'Qiraj) | Bracers of Brutality (plate wrists), Ossirian's Binding (mail waist), Gauntlets of New Life (leather hands), Shackles of the Unscarred (cloth wrists), Helm of Domination (plate head) |
| The Prophet Skeram (Temple of Ahn'Qiraj) | Breastplate of Annihilation (plate chest), Barrage Shoulders (mail shoulders), Beetle Scaled Wristguards (leather wrists) |
| Princess Yauj (Temple of Ahn'Qiraj) | Mantle of Phrenic Power (cloth shoulders), Mantle of the Desert's Fury (mail shoulders), Mantle of the Desert Crusade (plate shoulders), Bile-Covered Gauntlets (leather hands) |
| Vem (Temple of Ahn'Qiraj) | Boots of the Fallen Hero (plate feet), Gloves of Ebru (leather hands) |
| Battleguard Sartura (Temple of Ahn'Qiraj) | Legplates of Blazing Light (plate legs), Scaled Leggings of Qiraji Fury (mail legs), Thick Qirajihide Belt (leather waist), Recomposed Boots (cloth feet) |
| Fankriss the Unyielding (Temple of Ahn'Qiraj) | Silithid Carapace Chestguard (plate chest), Scaled Sand Reaver Leggings (mail legs), Mantle of Wicked Revenge (leather shoulders) |
| Viscidus (Temple of Ahn'Qiraj) | Gauntlets of the Righteous Champion (plate hands), Gauntlets of Kalimdor (mail hands) |
| Princess Huhuran (Temple of Ahn'Qiraj) | Hive Defiler Wristguards (plate wrists), Gloves of the Messiah (cloth hands) |
| Ouro (Temple of Ahn'Qiraj) | Don Rigoberto's Lost Hat (cloth head) |
| Emperor Vek'lor (Temple of Ahn'Qiraj) | Vek'lor's Gloves of Devastation (mail hands), Qiraji Execution Bracers (leather wrists) |
| C'Thun (Temple of Ahn'Qiraj) | Gauntlets of Annihilation (plate hands), Belt of Never-Ending Agony (leather waist), Dark Storm Gauntlets (cloth hands) |
| Anub'Rekhan (Naxxramas) | Wristguards of Vengeance (plate wrists), Arachnoid Gold Band (mail wrists), Swarm Bindings (leather wrists), Mantle of the Locusts (cloth shoulders) |
| Grand Widow Faerlina (Naxxramas) | Bracers of Lost Sentiments (plate wrists), Cult's Chestguard (mail chest), Boots of the Follower (leather feet), Gloves of Token Respect (cloth hands) |
| Maexxna (Naxxramas) | Bindings of the Hapless Prey (plate wrists), Spaulders of the Monstrosity (leather shoulders), Crystal Webbed Robe (cloth chest), Icebane Gauntlets (Death Knight only, plate hands) |
| Patchwerk (Naxxramas) | Abomination Shoulderblades (plate shoulders), Retcher's Shoulderpads (mail shoulders), Boots of Septic Wounds (leather feet), Sullen Cloth Boots (cloth feet) |
| Grobbulus (Naxxramas) | Bracers of Liberation (plate wrists), Bands of Anxiety (mail wrists), Blistered Belt of Decay (leather waist), Handgrips of Turmoil (cloth hands) |
| Thaddius (Naxxramas) | **Plated Abomination Ribcage** (plate chest), Pauldrons of the Abandoned (mail shoulders), Cover of Silence (leather head), Cincture of Polarity (cloth waist) |
| Instructor Razuvious (Naxxramas) | Girdle of Lenience (leather waist), Bindings of the Expansive Mind (cloth wrists), Girdle of Razuvious (plate waist), Iron Rings of Endurance (mail wrists), Chestpiece of Suspicion (leather chest), Mantle of the Extensive Mind (cloth shoulders) |
| Gothik the Harvester (Naxxramas) | Burdened Shoulderplates (plate shoulders), Heinous Mail Chestguard (mail chest), Hood of the Exodus (leather head), Resurgent Phantom Bindings (cloth wrists) |
| Thane Korth'azz (Naxxramas) | Pauldrons of Havoc (mail shoulders), Helm of the Executioner (plate head), Dracorian Gauntlets (mail hands), Thuzadin Mantle (cloth shoulders) |
| Lady Blaumeux (Naxxramas) | Pauldrons of Havoc (mail shoulders), Helm of the Executioner (plate head), Dracorian Gauntlets (mail hands), Thuzadin Mantle (cloth shoulders) |
| Sir Zeliek (Naxxramas) | Pauldrons of Havoc (mail shoulders), Helm of the Executioner (plate head), Dracorian Gauntlets (mail hands), Thuzadin Mantle (cloth shoulders) |
| Baron Rivendare (Naxxramas) | Pauldrons of Havoc (mail shoulders), Helm of the Executioner (plate head), Dracorian Gauntlets (mail hands), Thuzadin Mantle (cloth shoulders) |
| Noth the Plaguebringer (Naxxramas) | Bone-Framed Bracers (plate wrists), Plague-Impervious Boots (plate feet), Crippled Treads (mail feet), Spaulders of Resumed Battle (leather shoulders), Bands of Impurity (cloth wrists) |
| Heigan the Unclean (Naxxramas) | Breastplate of Tormented Rage (plate chest), Necrogenic Belt (mail waist), Cuffs of Dark Shadows (leather wrists), Preceptor's Hat (cloth head), Legplates of Carnage (plate legs) |
| Loatheb (Naxxramas) | Helm of the Corrupted Mind (plate head), Grotesque Handgrips (mail hands), Fungi-Stained Coverings (leather chest), Boots of Impetuous Ideals (cloth feet) |
| Sapphiron (Naxxramas) | Helm of the Unsubmissive (plate head), Boots of the Great Construct (mail feet), Helm of the Vast Legions (leather head), Sympathy (cloth chest) |
| Kel'Thuzad (Naxxramas) | Leggings of Mortal Arrogance (cloth legs) |
| Watchkeeper Gargolmar (Hellfire Ramparts) | Bracers of Finesse (leather wrists) |
| Omor the Unscarred (Hellfire Ramparts) | Crimson Bracers of Gloom (cloth wrists) |
| Vazruden the Herald (Hellfire Ramparts) | Lion's Heart Girdle (plate waist), Wrath Infused Gauntlets (mail hands) |
| Broggok (The Blood Furnace) | Bloody Surgeon's Mitts (cloth hands) |
| Keli'dan the Breaker (The Blood Furnace) | Ruby Helm of the Just (plate head), Wave-Crest Striders (mail feet), Mantle of the Dusk-Dweller (leather shoulders) |
| Quagmirran (The Slave Pens) | Breastplate of Righteous Fury (plate chest), Pauldrons of Wild Magic (mail shoulders), Shackles of Quagmirran (leather wrists), Mage-Fury Girdle (cloth waist) |
| The Black Stalker (The Underbog) | Pauldrons of Brute Force (plate shoulders), Shamblehide Chestguard (mail chest), Barkchip Boots (leather feet), Demonfang Ritual Helm (cloth head) |
| Tavarok (Mana-Tombs) | Mantle of the Sea Wolf (mail shoulders), Robe of the Great Dark Beyond (cloth chest) |
| Nexus-Prince Shaffar (Mana-Tombs) | Gauntlets of Vindication (plate hands), Mantle of the Unforgiven (leather shoulders) |
| Shirrak the Dead Watcher (Auchenai Crypts) | Fanblade Pauldrons (plate shoulders) |
| Exarch Maladaar (Auchenai Crypts) | Mok'Nathal Beast-Mask (mail head), Boots of the Unjust (leather feet), Sash of Arcane Visions (cloth waist) |
| Captain Skarloc (Old Hillsbrad Foothills) | Emerald-Scale Greaves (mail legs), Moon-Crown Antlers (leather head) |
| Epoch Hunter (Old Hillsbrad Foothills) | Greaves of the Martyr (plate legs), Pauldrons of Sufferance (cloth shoulders) |
| Darkweaver Syth (Sethekk Halls) | Moonstrider Boots (leather feet) |
| Talon King Ikiss (Sethekk Halls) | Spaulders of Dementia (plate shoulders), Bracers of the Hunt (mail wrists), Bands of the Benevolent (cloth wrists) |
| Ambassador Hellmaw (Shadow Labyrinth) | Dream-Wing Helm (mail head), Jaedenfire Gloves of Annihilation (cloth hands) |
| Blackheart the Inciter (Shadow Labyrinth) | Ornate Leggings of the Venerated (plate legs) |
| Murmur (Shadow Labyrinth) | Master Thief's Gloves (leather hands) |
| Blood Guard Porung (The Shattered Halls) | Belt of Flowing Thought (mail waist) |
| Warchief Kargath Bladefist (The Shattered Halls) | Boots of the Righteous Path (plate feet), Forestheart Bracers (leather wrists), Bands of Rarefied Magic (cloth wrists) |
| Hydromancer Thespia (The Steamvault) | Moonrage Girdle (leather waist) |
| Warlord Kalithresh (The Steamvault) | Amber Bands of the Aggressor (plate wrists), Fathomheart Gauntlets (mail hands), Pontifex Kilt (cloth legs) |
| Aeonus (The Black Morass) | Girdle of Valorous Deeds (plate waist), Primal Surge Bracers (mail wrists), Cowl of the Guiltless (leather head), Breeches of the Occultist (cloth legs) |
| Mechano-Lord Capacitus (The Mechanar) | Lunar-Claw Pauldrons (leather shoulders) |
| Nethermancer Sepethrea (The Mechanar) | Jade-Skull Breastplate (plate chest) |
| Pathaleon the Calculator (The Mechanar) | Handguards of the Steady (mail hands), Boots of the Pious (cloth feet) |
| Warp Splinter (The Botanica) | Gauntlets of Dissension (plate hands), Boots of the Endless Hunt (mail feet), Warpscale Leggings (leather legs), Boots of Ethereal Manipulation (cloth feet) |
| Zereketh the Unbound (The Arcatraz) | Outland Striders (mail feet) |
| Harbinger Skyriss (The Arcatraz) | Bracers of Dignity (plate wrists), Shadowstep Striders (leather feet), Belt of Depravity (cloth waist) |
| Selin Fireheart (Magisters' Terrace) | Gauntlets of Divine Blessings (plate hands), Eversong Cuffs (leather wrists) |
| Priestess Delrissa (Magisters' Terrace) | Gauntlets of the Tranquil Waves (mail hands) |
| Kael'thas Sunstrider (Magisters' Terrace) | Sunstrider Warboots (plate feet), Hauberk of the War Bringer (mail chest), Sunrage Treads (leather feet), Gloves of Arcane Acuity (cloth hands) |
| Shadikith the Glider (Karazhan) | Glider's Greaves (plate feet), Glider's Sabatons (mail feet), Glider's Boots (leather feet), Glider's Foot-Wraps (cloth feet) |
| Attumen the Huntsman (Karazhan) | Gauntlets of Renewed Hope (plate hands), Stalker's War Bands (mail wrists), Bracers of the White Stag (leather wrists), Gloves of Saintly Blessings (cloth hands) |
| Moroes (Karazhan) | Boots of Valiance (plate feet), Belt of Gale Force (mail waist), Edgewalker Longboots (leather feet), Nethershard Girdle (cloth waist) |
| Hyakiss the Lurker (Karazhan) | Lurker's Girdle (plate waist), Lurker's Belt (mail waist), Lurker's Grasp (leather waist), Lurker's Cord (cloth waist) |
| Maiden of Virtue (Karazhan) | Bracers of Justice (plate wrists), Gloves of Centering (mail hands), Mitts of the Treemender (leather hands), Bands of Indwelling (cloth wrists) |
| The Big Bad Wolf (Karazhan) | Eternium Greathelm (plate head), Big Bad Wolf's Head (mail head), Earthsoul Leggings (leather legs), Trial-Fire Trousers (cloth legs), Beastmaw Pauldrons (mail shoulders) |
| The Crone (Karazhan) | Eternium Greathelm (plate head), Earthsoul Leggings (leather legs), Trial-Fire Trousers (cloth legs), Beastmaw Pauldrons (mail shoulders), Wicked Witch's Hat (cloth head) |
| Romulo and Julianne (Karazhan) | Eternium Greathelm (plate head), Earthsoul Leggings (leather legs), Trial-Fire Trousers (cloth legs), Beastmaw Pauldrons (mail shoulders), **Masquerade Gown** (cloth chest) |
| Nightbane (Karazhan) | Stonebough Jerkin (leather chest), Robe of the Elder Scribes (cloth chest) |
| The Curator (Karazhan) | Wrynn Dynasty Greaves (plate legs), Dragon-Quake Shoulderguards (mail shoulders), Forest Wind Shoulderpads (leather shoulders), Pauldrons of the Solace-Giver (cloth shoulders) |
| Shade of Aran (Karazhan) | Pauldrons of the Justice-Seeker (plate shoulders), Steelspine Faceguard (mail head), Rapscallion Boots (leather feet), Boots of the Incorrupt (cloth feet) |
| Terestian Illhoof (Karazhan) | Breastplate of the Lightbinder (plate chest), Girdle of the Prowler (mail waist), Cord of Nature's Sustenance (leather waist), Cincture of Will (cloth waist) |
| Netherspite (Karazhan) | Girdle of Truth (plate waist), Earthblood Chestguard (mail chest), Cowl of Defiance (leather head), Uni-Mind Headdress (cloth head) |
| Warchief Blackhand (Karazhan) | Battlescar Boots (plate feet), Heart-Flame Leggings (mail legs), Bladed Shoulderpads of the Merciless (leather shoulders), Headdress of the High Potentate (cloth head) |
| High King Maulgar (Gruul's Lair) | Bladespire Warbands (plate wrists), Maulgar's Warhelm (mail head), Malefic Mask of the Shadows (leather head), Belt of Divine Inspiration (cloth waist) |
| Krosh Firehand (Gruul's Lair) | Bladespire Warbands (plate wrists), Maulgar's Warhelm (mail head), Malefic Mask of the Shadows (leather head), Belt of Divine Inspiration (cloth waist) |
| Olm the Summoner (Gruul's Lair) | Bladespire Warbands (plate wrists), Maulgar's Warhelm (mail head), Malefic Mask of the Shadows (leather head), Belt of Divine Inspiration (cloth waist) |
| Kiggler the Crazed (Gruul's Lair) | Bladespire Warbands (plate wrists), Maulgar's Warhelm (mail head), Malefic Mask of the Shadows (leather head), Belt of Divine Inspiration (cloth waist) |
| Blindeye the Seer (Gruul's Lair) | Bladespire Warbands (plate wrists), Maulgar's Warhelm (mail head), Malefic Mask of the Shadows (leather head), Belt of Divine Inspiration (cloth waist) |
| Gruul the Dragonkiller (Gruul's Lair) | Gauntlets of Martial Perfection (plate hands), Gauntlets of the Dragonslayer (mail hands), Gronn-Stitched Girdle (leather waist), Collar of Cho'gall (cloth head) |
| Magtheridon (Magtheridon's Lair) | Thundering Greathelm (plate head), Terror Pit Girdle (mail waist), Liar's Tongue Gloves (leather hands), Soul-Eater's Handwraps (cloth hands) |
| Hydross the Unstable (Serpentshrine Cavern) | Pauldrons of the Wardancer (plate shoulders), Blackfathom Warbands (mail wrists), Shoulderpads of the Stranger (leather shoulders), Boots of the Shifting Nightmare (cloth feet) |
| The Lurker Below (Serpentshrine Cavern) | Bracers of Eradication (plate wrists), Tempest-Strider Boots (mail feet), Grove-Bands of Remulos (leather wrists), Cord of Screaming Terrors (cloth waist) |
| Leotheras the Blind (Serpentshrine Cavern) | Girdle of the Invulnerable (plate waist), True-Aim Stalker Bands (mail wrists), Orca-Hide Boots (leather feet) |
| Fathom-Lord Karathress (Serpentshrine Cavern) | Bloodsea Brigand's Vest (leather chest), Soul-Strider Boots (cloth feet) |
| Morogrim Tidewalker (Serpentshrine Cavern) | Pauldrons of the Argent Sentinel (plate shoulders), Mantle of the Tireless Tracker (mail shoulders), Gnarled Chestpiece of the Ancients (leather chest), Illidari Shoulderpads (cloth shoulders) |
| Lady Vashj (Serpentshrine Cavern) | Glorious Gauntlets of Crestfall (plate hands), Cobra-Lash Boots (mail feet), Runetotem's Mantle (leather shoulders), Vestments of the Sea-Witch (cloth chest), Krakken-Heart Breastplate (plate chest) |
| Al'ar (Tempest Keep) | Fire Crest Breastplate (mail chest), Gloves of the Searing Grip (leather hands), Mindstorm Wristbands (cloth wrists) |
| Void Reaver (Tempest Keep) | Wristguards of Determination (plate wrists), Void Reaver Greaves (mail legs), Girdle of Zaetar (leather waist), Cowl of the Grand Engineer (cloth head), Fel-Steel Warhelm (plate head) |
| High Astromancer Solarian (Tempest Keep) | Boots of the Resilient (plate feet), Worldstorm Gauntlets (mail hands), Vambraces of Ending (leather wrists), Star-Soul Breeches (cloth legs), Greaves of the Bloodwarder (plate legs) |
| Kael'thas Sunstrider (Tempest Keep) | Royal Gauntlets of Silvermoon (plate hands), Sunhawk Leggings (mail legs), Leggings of Murderous Intent (leather legs), Crown of the Sun (cloth head) |
| Rage Winterchill (Hyjal Summit) | Blessed Adamantite Bracers (plate wrists), Bracers of the Pathfinder (mail wrists), Deadly Cuffs (leather wrists), Bracers of Martyrdom (cloth wrists) |
| Anetheron (Hyjal Summit) | Glimmering Steel Mantle (plate shoulders), Quickstrider Moccasins (mail feet), Enchanted Leather Sandals (leather feet), Anetheron's Noose (cloth waist) |
| Kaz'rogal (Hyjal Summit) | Belt of Seething Fury (plate waist), Sun-Touched Chain Leggings (mail legs), Belt of the Crescent Moon (leather waist), Blue Suede Shoes (cloth feet) |
| Azgalor (Hyjal Summit) | Girdle of Hope (plate waist), Bow-Stitched Leggings (mail legs), Shady Dealer's Pantaloons (leather legs) |
| Archimonde (Hyjal Summit) | Legguards of Endless Rage (plate legs), Mail of Fevered Pursuit (mail chest), Midnight Chestguard (leather chest), **Robes of Rhonin** (cloth chest) |
| High Warlord Naj'entus (The Black Temple) | Pearl Inlaid Boots (plate feet), Fists of Mukoa (mail hands), Mantle of Darkness (leather shoulders), Slippers of the Seacaller (cloth feet) |
| Supremus (The Black Temple) | Pauldrons of Abyssal Fury (plate shoulders), Bands of the Coming Storm (mail wrists), Nether Shadow Tunic (leather chest), Waistwrap of Infinity (cloth waist) |
| Shade of Akama (The Black Temple) | Myrmidon's Treads (plate feet), Spiritwalker Gauntlets (mail hands), Kilt of Immortal Nature (leather legs), Amice of Brilliant Light (cloth shoulders) |
| Teron Gorefiend (The Black Temple) | Gauntlets of Enforcement (plate hands), Softstep Boots of Tracking (mail feet), Botanist's Gloves of Growth (leather hands), Robe of the Shadow Council (cloth chest) |
| Gurtogg Bloodboil (The Black Temple) | Leggings of Divine Retribution (plate legs), Vest of Mounting Assault (mail chest), Belt of Primal Majesty (leather waist), Blood-Cursed Shoulderpads (cloth shoulders) |
| Reliquary of Souls (The Black Temple) | Dreadboots of the Legion (plate feet), Boneweave Girdle (mail waist), Grips of Damnation (leather hands), Gloves of Unfailing Faith (cloth hands) |
| Mother Shahraz (The Black Temple) | Heartshatter Breastplate (plate chest), Shadowmaster's Boots (leather feet), Leggings of Devastation (cloth legs) |
| Illidan Stormrage (The Black Temple) | Faceplate of the Impenetrable (plate head), Cursed Vision of Sargeras (leather head), Cowl of the Illidari High Lord (cloth head) |
| Akil'zon (Zul'Aman) | Bracers of Hidden Purpose (plate wrists), Wristguards of the Predator (mail wrists), Feathers of Akil'zon (leather shoulders), Leggings of Ancient Magics (cloth legs) |
| Nalorakk (Zul'Aman) | Jungle Striders (plate legs), Pauldrons of Nalorakk (mail shoulders), Armbands of the Bear Spirit (leather wrists), Boots of the Ursine (cloth feet) |
| Halazzi (Zul'Aman) | Shadowmender Wristguards (mail wrists), The Savager's Mask (leather head), Wristwraps of Departed Spirits (cloth wrists) |
| Jan'alai (Zul'Aman) | Boots of Bad Mojo (plate feet), Hawkscale Waistguard (mail waist), Amani'shi Bracers (leather wrists), Jan'alai's Spaulders (cloth shoulders) |
| Hex Lord Malacrass (Zul'Aman) | Pauldrons of Sacrifice (plate shoulders), Waistband of Hexes (mail waist), Shadowtooth Trollskin Breastplate (leather chest) |
| Zul'jin (Zul'Aman) | Chestguard of the Warlord (plate chest), Hauberk of the Empire's Champion (mail chest), Grimgrin Faceguard (leather head), Two-Toed Sandals (cloth feet) |
| Kalecgos (Sunwell Plateau) | Legplates of the Holy Juggernaut (plate legs), Starstalker Legguards (mail legs), Breeches of Natural Aggression (leather legs), Pantaloons of Calming Strife (cloth legs) |
| Sathrovarr the Corruptor (Sunwell Plateau) | Legplates of the Holy Juggernaut (plate legs), Starstalker Legguards (mail legs), Breeches of Natural Aggression (leather legs), Pantaloons of Calming Strife (cloth legs) |
| Brutallus (Sunwell Plateau) | Felfury Legplates (plate legs), Leggings of Calamity (cloth legs) |
| Felmyst (Sunwell Plateau) | Borderland Fortress Grips (plate hands), Chain Links of the Tumultuous Storm (mail legs), Leggings of the Immortal Night (leather legs) |
| Grand Warlock Alythess (Sunwell Plateau) | Pauldrons of Perseverance (plate shoulders), Equilibrium Epaulets (mail shoulders), Shoulderpads of Vehemence (leather shoulders), Shawl of Wonderment (cloth shoulders) |
| Lady Sacrolash (Sunwell Plateau) | Pauldrons of Perseverance (plate shoulders), Equilibrium Epaulets (mail shoulders), Shoulderpads of Vehemence (leather shoulders), Shawl of Wonderment (cloth shoulders) |
| M'uru (Sunwell Plateau) | Heroic Judicator's Chestguard (plate chest), Garments of Serene Shores (mail chest), Harness of Carnal Instinct (leather chest), Robes of Faltered Light (cloth chest) |
| Entropius (Sunwell Plateau) | Heroic Judicator's Chestguard (plate chest), Garments of Serene Shores (mail chest), Harness of Carnal Instinct (leather chest), Robes of Faltered Light (cloth chest) |
| Kil'jaeden (Sunwell Plateau) | Crown of Anasterian (plate head), Cowl of Gul'dan (mail head), Cover of Ursol the Wise (leather head), Handguards of the Dawn (cloth hands) |
| Ingvar the Plunderer (Utgarde Keep) | Staggering Legplates (plate legs), Plunderer's Helmet (mail head), Sharp-Barbed Leather Belt (leather waist), Breeches of the Caller (cloth legs) |
| Keristrasza (The Nexus) | Flame-Bathed Steel Girdle (plate waist), Interwoven Scale Bracers (mail wrists), Crystal-Infused Tunic (leather chest), Gloves of Glistening Runes (cloth hands) |
| Hadronox (Azjol-Nerub) | Hollowed Mandible Legplates (mail legs), Spinneret Epaulets (leather shoulders) |
| Anub'arak (Azjol-Nerub) | Flamebeard's Bracers (plate wrists), Sash of the Servant (cloth waist) |
| Herald Volazj (Ahn'kahet: The Old Kingdom) | Greaves of Ancient Evil (plate feet), Fiery Obelisk Handguards (mail hands), Pyramid Embossed Belt (leather waist), Skirt of the Old Kingdom (cloth legs) |
| Novos the Summoner (Drak'Tharon Keep) | **Breastplate of Undeath** (plate chest), Robes of Novos (cloth chest) |
| The Prophet Tharon'ja (Drak'Tharon Keep) | Limb Regeneration Bracers (mail wrists), Leggings of the Winged Serpent (leather legs) |
| Ichoron (The Violet Hold) | Handguards of Rapid Pursuit (leather hands) |
| Cyanigosa (The Violet Hold) | Bolstered Legplates (plate legs), Boots of the Portal Guardian (mail feet), Cyanigosa's Leggings (cloth legs) |
| Eck the Ferocious (Gundrak) | Leggings of the Ruins Dweller (cloth legs) |
| Gal'darah (Gundrak) | Horn-Tipped Gauntlets (plate hands), Grips of the Beast God (mail hands), Sash of Blood Removal (leather waist) |
| Krystallus (Halls of Stone) | Hollow Geode Helm (mail head), Leggings of Burning Gleam (cloth legs) |
| Sjonnir The Ironshaper (Halls of Stone) | **Sun-Emblazoned Chestplate** (plate chest), Boots of the Whirling Mist (leather feet) |
| Loken (Halls of Lightning) | Fists of Loken (plate hands), Leather-Braced Chain Leggings (mail legs), Hood of the Furtive Assassin (leather head), Ornate Woolen Stola (cloth chest) |
| Ley-Guardian Eregos (The Oculus) | Eregos' Ornamented Chestguard (plate chest), Headguard of Westrift (mail head), Mask of the Watcher (leather head), Vestments of the Scholar (cloth chest) |
| Mal'Ganis (The Culling of Stratholme) | Discarded Silver Hand Spaulders (plate shoulders), Gauntlets of Dark Conversion (mail hands), Gloves of Northern Lordaeron (leather hands), Mantle of Deceit (cloth shoulders) |
| King Ymiron (Utgarde Pinnacle) | Crown of Forgotten Kings (plate head), Sovereign's Belt (mail waist), Ceremonial Pyre Mantle (leather shoulders), Girdle of Bane (cloth waist) |
| The Black Knight (Trial of the Champion) | Girdle of the Pallid Knight (plate waist), Leggings of the Bloodless Knight (mail legs), Shoulderpads of the Infamous Knave (leather shoulders), Handwraps of Surrendered Hope (cloth hands) |
| Bronjahm (The Forge of Souls) | Robes of the Cheating Heart (leather chest), Mantle of Tattered Feathers (cloth shoulders) |
| Devourer of Souls (The Forge of Souls) | Brace Guards of the Starless Night (plate wrists), Soul Screaming Boots (mail feet), Mord'rethar Robes (cloth chest) |
| Scourgelord Tyrannus (Pit of Saron) | Scourgelord's Frigid Chestplate (plate chest), Gondria's Spectral Bracer (mail wrists), Shaggy Wyrmleather Leggings (leather legs), Palebone Robes (cloth chest) |
| Falric (Halls of Reflection) | Chestpiece of High Treason (plate chest) |
| Marwyn (Halls of Reflection) | Mitts of Burning Hail (mail hands), Carpal Tunnelers (leather hands) |
| Sartharion (The Obsidian Sanctum) | Titan's Outlook (plate head), Upstanding Spaulders (mail shoulders), Leggings of the Honored (leather legs), The Sanctum's Flowing Vestments (cloth chest) |
| Malygos (The Eye of Eternity) | Focusing Energy Epaulets (plate shoulders), Blue Aspect Helm (mail head), Footsteps of Malygos (leather feet), Gown of the Spell-Weaver (cloth chest) |
| Flame Leviathan (Ulduar) | Iron Riveted War Helm (plate head), Firestrider Chestguard (mail chest), Handguards of Potent Cures (leather hands), Combustion Bracers (cloth wrists) |
| Ignis the Furnace Master (Ulduar) | Girdle of Embers (plate waist), Helm of the Furnace Master (mail head), Flamewrought Cinch (leather waist), Soot-Covered Mantle (cloth shoulders) |
| Razorscale (Ulduar) | Razorscale Shoulderguards (plate shoulders), Ironscale Leggings (mail legs), Bracers of the Broodmother (leather wrists), Shackles of the Odalisque (cloth wrists) |
| XT-002 Deconstructor (Ulduar) | Shoulderplates of the Deconstructor (plate shoulders), Brass-Lined Boots (mail feet), Treacherous Shoulderpads (leather shoulders), Mantle of Wavering Calm (cloth shoulders) |
| Runemaster Molgeim (Ulduar) | Greaves of Iron Intensity (plate feet), Iron-Studded Mantle (mail shoulders), Runed Ironhide Boots (leather feet), Raiments of the Iron Council (cloth chest) |
| Stormcaller Brundir (Ulduar) | Greaves of Iron Intensity (plate feet), Iron-Studded Mantle (mail shoulders), Runed Ironhide Boots (leather feet), Raiments of the Iron Council (cloth chest) |
| Steelbreaker (Ulduar) | Greaves of Iron Intensity (plate feet), Iron-Studded Mantle (mail shoulders), Runed Ironhide Boots (leather feet), Raiments of the Iron Council (cloth chest) |
| Algalon the Observer (Ulduar) | Legplates of the Endless Void (plate legs), Observer's Mantle (mail shoulders), Gloves of the Endless Dark (leather hands), Pharos Gloves (cloth hands) |
| Kologarn (Ulduar) | Decimator's Armguards (plate wrists), Greaves of the Earthbinder (mail feet), Shoulderpads of the Monolith (leather shoulders), Bracers of Unleashed Magic (cloth wrists) |
| Auriaya (Ulduar) | Chestplate of Titanic Fury (plate chest), Amice of the Stoic Watch (mail shoulders), Nimble Climber's Belt (leather waist), Cowl of the Absolute (cloth head) |
| Freya (Ulduar) | Gauntlets of Ruthless Reprisal (plate hands), Chestguard of the Lasher (mail chest), Tunic of the Limber Stalker (leather chest), Boots of the Servant (cloth feet) |
| Thorim (Ulduar) | Belt of the Betrayed (mail waist), Guise of the Midgard Serpent (leather head), Handwraps of Resonance (cloth hands) |
| Hodir (Ulduar) | Bitter Cold Armguards (plate wrists), Frost-Bound Chain Bracers (mail wrists), Gloves of the Frozen Glade (leather hands), Cowl of Icy Breaths (cloth head) |
| Mimiron (Ulduar) | Cable of the Metrognome (plate waist), Waistguard of the Creator (leather waist), Static Charge Handwraps (cloth hands) |
| General Vezax (Ulduar) | Belt of Clinging Hope (plate waist), Darkcore Leggings (mail legs), Bindings of the Depths (leather wrists), Vestments of the Piercing Light (cloth chest) |
| Yogg-Saron (Ulduar) | Faceguard of the Eyeless Horror (plate head), Chestguard of Insidious Intent (mail chest), Garona's Guise (leather head), Treads of the Dragon Council (cloth feet) |
| Gormok the Impaler (Trial of the Crusader) | Dreadscale Armguards (plate wrists), Armbands of the Northern Stalker (mail wrists), Acidmaw Boots (leather feet), Icehowl Cinch (cloth waist) |
| Icehowl (Trial of the Crusader) | Dreadscale Armguards (plate wrists), Armbands of the Northern Stalker (mail wrists), Acidmaw Boots (leather feet), Icehowl Cinch (cloth waist) |
| Dreadscale (Trial of the Crusader) | Dreadscale Armguards (plate wrists), Armbands of the Northern Stalker (mail wrists), Acidmaw Boots (leather feet), Icehowl Cinch (cloth waist) |
| Acidmaw (Trial of the Crusader) | Dreadscale Armguards (plate wrists), Armbands of the Northern Stalker (mail wrists), Acidmaw Boots (leather feet), Icehowl Cinch (cloth waist) |
| Lord Jaraxxus (Trial of the Crusader) | Girdle of the Nether Champion (plate waist), Bracers of Cloudy Omen (mail wrists), Cuirass of Calamitous Fate (leather chest), Felspark Bindings (cloth wrists) |
| Gorgrim Shadowcleave (Trial of the Crusader) | Faceplate of the Silver Champion (plate head), Helm of the Silver Ranger (mail head), Gloves of the Silver Assassin (leather hands), Sandals of the Silver Magus (cloth feet) |
| Fjola Lightbane (Trial of the Crusader) | Bracers of the Shieldmaiden (plate wrists), Gloves of the Azure Prophet (mail hands), Helm of the Snowy Grotto (leather head), Bindings of Dark Essence (cloth wrists) |
| Eydis Darkbane (Trial of the Crusader) | Bracers of the Shieldmaiden (plate wrists), Gloves of the Azure Prophet (mail hands), Helm of the Snowy Grotto (leather head), Bindings of Dark Essence (cloth wrists) |
| Anub'arak (Trial of the Crusader) | Ancient Aligned Girdle (plate waist), Wing Cover Girdle (mail waist), Insect Vestments (leather chest), Charmed Silken Cord (cloth waist) |
| Lord Marrowgar (Icecrown Citadel) | Ancient Skeletal Boots (plate feet), Snowserpent Mail Helm (mail head), Frostbitten Fur Boots (leather feet), Cord of the Patronizing Practitioner (cloth waist) |
| Lady Deathwhisper (Icecrown Citadel) | Broken Ram Skull Helm (plate head), Deathspeaker Disciple's Belt (mail waist), Deathwhisper Raiment (leather chest), Sister's Handshrouds (cloth hands) |
| Deathbringer Saurfang (Icecrown Citadel) | Deathforged Legplates (plate legs), Hauberk of a Thousand Cuts (mail chest), Toskk's Maximized Wristguards (leather wrists), Icecrown Spire Sandals (cloth feet) |
| Rotface (Icecrown Citadel) | Rot-Resistant Breastplate (plate chest), Dual-Bladed Pauldrons (mail shoulders), Chestguard of the Failed Experiment (leather chest), Ether-Soaked Bracers (cloth wrists) |
| Festergut (Icecrown Citadel) | Festering Fingerguards (plate hands), Carapace of Forgotten Kings (mail chest), Plague-Soaked Leather Leggings (leather legs), Bloodstained Surgeon's Shoulderguards (cloth shoulders) |
| Professor Putricide (Icecrown Citadel) | Chestplate of Septic Stitches (plate chest), Shoulderpads of the Morbid Ritual (mail shoulders), Shoulders of Ruinous Senility (cloth shoulders) |
| Prince Valanar (Icecrown Citadel) | Landsoul's Horned Greathelm (plate head), Blood-Drinker's Girdle (mail waist), Geistlord's Punishment Sack (leather head), San'layn Ritualist Gloves (cloth hands) |
| Prince Taldaram (Icecrown Citadel) | Landsoul's Horned Greathelm (plate head), Blood-Drinker's Girdle (mail waist), Geistlord's Punishment Sack (leather head), San'layn Ritualist Gloves (cloth hands) |
| Prince Keleseth (Icecrown Citadel) | Landsoul's Horned Greathelm (plate head), Blood-Drinker's Girdle (mail waist), Geistlord's Punishment Sack (leather head), San'layn Ritualist Gloves (cloth hands) |
| Sindragosa (Icecrown Citadel) | Scourge Fanged Stompers (plate feet), Wyrmwing Treads (mail feet), Icicle Shapers (leather hands), Robes of Azure Downfall (cloth chest) |
| Valithria Dreamwalker (Icecrown Citadel) | Scourge Reaver's Legplates (plate legs), Legguards of the Twisted Dream (mail legs), Bracers of Eternal Dreaming (leather wrists), Robe of the Waking Nightmare (cloth chest) |
| Blood-Queen Lana'thel (Icecrown Citadel) | Throatrender Handguards (plate hands), Chestguard of Siphoned Elements (mail chest), Ivory-Inlaid Leggings (leather legs), Cowl of Malefic Repose (cloth head) |
