# Who leaves the class sets' pieces

Steve, 2026-12-29: "Are the set pieces drops accurate? Do they drop from the right sub bosses? For pieces you've made up like bracers etc make it consistent with other dungeons where they do exist i.e. if it's from earlier bosses or trash packs use those".
Until then the last boss of each place left any piece of its set, and no other boss had one. The table in the code is `src/engine/setDrops.ts`; how often, `RIFT_LOOT` (`tuning.ts`); `docs/mechanics.md`, Dungeons and raids, Loot.

Checked against the drop tables of the public cmangos databases (Classic, Burning Crusade and Wrath) and the wiki's item and token pages. From Tier 2.5 on WoW's bosses leave a token that is one slot's piece of any of three or four classes: here, the piece itself.

**WoW's sets have no** gloves, bracers or belt in Tier 2.5, no bracers, belt or boots in Tiers 4, 5 and 7 to 10. Ours for those come from whoever leaves that slot where a set does have it:

- Tier 2.5: bracers and belts from the five priests of Zul'Gurub, who leave those of the raid's own class sets; gloves from the first two of the Ruins.
- Tiers 4 and 7: bracers and belts from the dungeons' ordinary mobs, as Tier 0's; boots from each dungeon's first boss; in Naxxramas the second time round, from those who left Tier 3's.
- Tier 5: by the Sunwell's order for Tier 6's: Hydross and Al'ar bracers, the Lurker Below and Al'ar belts, Morogrim and Solarian boots.
- Tiers 8, 9 and 10: the same, from each raid's first bosses.

**Not as WoW's:** Tier 0.5 was made there from Tier 0's pieces by quests, so its pieces come from Tier 0's bosses. Tier 9's and 10's pieces were bought with emblems and trophies or marks; here they come from the bosses who left those. Tier 4's in WoW's dungeons is none: only its three raids have the five real pieces.


## Tier 0

| Place | Who | Leaves |
| --- | --- | --- |
| Blackrock Depths | nobody | the last boss his token |
| Lower Blackrock Spire | its ordinary mobs | wrists (Warrior, Mage, Rogue, Warlock); waist (Warrior, Hunter, Mage, Rogue, Priest, Shaman, Druid); hands (Druid) |
| Lower Blackrock Spire | Overlord Wyrmthalak | shoulders (Hunter) |
| Lower Blackrock Spire | War Master Voone | hands (Hunter) |
| Lower Blackrock Spire | Shadow Hunter Vosh'gajin | hands (Rogue) |
| Lower Blackrock Spire | Highlord Omokk | feet (Shaman) |
| Lower Blackrock Spire | Gizrul the Slavener | shoulders (Druid) |
| Lower Blackrock Spire | Mother Smolderweb | feet (Druid) |
| Dire Maul East | nobody | the last boss his token |
| Dire Maul West | nobody | the last boss his token |
| Dire Maul North | nobody | the last boss his token |
| Upper Blackrock Spire | General Drakkisath | chest |
| Upper Blackrock Spire | Warchief Rend Blackhand | shoulders (Warrior) |
| Upper Blackrock Spire | its ordinary mobs | wrists (Warrior, Hunter, Mage, Warlock); waist (Hunter, Rogue, Priest, Shaman); hands (Druid) |
| Upper Blackrock Spire | Solakar Flamewreath | shoulders (Priest) |
| Upper Blackrock Spire | The Beast | shoulders (Paladin) |
| Upper Blackrock Spire | Gyth | shoulders (Shaman) |
| Upper Blackrock Spire | Pyroguard Emberseer | hands (Shaman) |
| Scholomance | Darkmaster Gandling | head |
| Scholomance | Kirtonos the Herald | feet (Warrior) |
| Scholomance | Ras Frostwhisper | shoulders (Mage) |
| Scholomance | Doctor Theolen Krastinov | hands (Mage) |
| Scholomance | its ordinary mobs | hands (Mage); waist (Mage, Warlock, Druid); wrists (Rogue, Paladin, Shaman, Druid) |
| Scholomance | Rattlegore | feet (Rogue) |
| Scholomance | Jandice Barov | shoulders (Warlock) |
| Scholomance | Lorekeeper Polkelt | hands (Warlock) |
| Stratholme Main Gate | its ordinary mobs | wrists (Hunter, Rogue, Priest, Shaman, Druid); waist (Mage, Warlock, Paladin) |
| Stratholme Main Gate | Hearthsinger Forresten, a rare elite | feet (Mage) |
| Stratholme Main Gate | Cannon Master Willey | shoulders (Rogue) |
| Stratholme Main Gate | Archivist Galford | hands (Priest) |
| Stratholme Main Gate | Timmy the Cruel | hands (Paladin) |
| Stratholme Main Gate | Balnazzar | feet (Paladin) |
| Stratholme Main Gate | The Unforgiven | hands (Druid) |
| Stratholme Service Entrance | Baron Rivendare | legs |
| Stratholme Service Entrance | Ramstein the Gorger | hands (Warrior) |
| Stratholme Service Entrance | its ordinary mobs | waist (Warrior, Mage, Warlock, Paladin); wrists (Hunter, Priest, Shaman, Druid) |
| Stratholme Service Entrance | Nerub'enkan | feet (Hunter) |
| Stratholme Service Entrance | Maleki the Pallid | feet (Priest) |
| Stratholme Service Entrance | Baroness Anastari | feet (Warlock) |

## Tier 0.5

| Place | Who | Leaves |
| --- | --- | --- |
| Blackrock Depths | nobody | the last boss his token |
| Lower Blackrock Spire | its ordinary mobs | wrists (Warrior, Mage, Rogue, Warlock); waist (Warrior, Hunter, Mage, Rogue, Priest, Shaman, Druid); hands (Druid) |
| Lower Blackrock Spire | Overlord Wyrmthalak | shoulders (Hunter) |
| Lower Blackrock Spire | War Master Voone | hands (Hunter) |
| Lower Blackrock Spire | Shadow Hunter Vosh'gajin | hands (Rogue) |
| Lower Blackrock Spire | Highlord Omokk | feet (Shaman) |
| Lower Blackrock Spire | Gizrul the Slavener | shoulders (Druid) |
| Lower Blackrock Spire | Mother Smolderweb | feet (Druid) |
| Dire Maul East | nobody | the last boss his token |
| Dire Maul West | nobody | the last boss his token |
| Dire Maul North | nobody | the last boss his token |
| Upper Blackrock Spire | General Drakkisath | chest |
| Upper Blackrock Spire | Warchief Rend Blackhand | shoulders (Warrior) |
| Upper Blackrock Spire | its ordinary mobs | wrists (Warrior, Hunter, Mage, Warlock); waist (Hunter, Rogue, Priest, Shaman); hands (Druid) |
| Upper Blackrock Spire | Solakar Flamewreath | shoulders (Priest) |
| Upper Blackrock Spire | The Beast | shoulders (Paladin) |
| Upper Blackrock Spire | Gyth | shoulders (Shaman) |
| Upper Blackrock Spire | Pyroguard Emberseer | hands (Shaman) |
| Scholomance | Darkmaster Gandling | head |
| Scholomance | Kirtonos the Herald | feet (Warrior) |
| Scholomance | Ras Frostwhisper | shoulders (Mage) |
| Scholomance | Doctor Theolen Krastinov | hands (Mage) |
| Scholomance | its ordinary mobs | hands (Mage); waist (Mage, Warlock, Druid); wrists (Rogue, Paladin, Shaman, Druid) |
| Scholomance | Rattlegore | feet (Rogue) |
| Scholomance | Jandice Barov | shoulders (Warlock) |
| Scholomance | Lorekeeper Polkelt | hands (Warlock) |
| Stratholme Main Gate | its ordinary mobs | wrists (Hunter, Rogue, Priest, Shaman, Druid); waist (Mage, Warlock, Paladin) |
| Stratholme Main Gate | Hearthsinger Forresten, a rare elite | feet (Mage) |
| Stratholme Main Gate | Cannon Master Willey | shoulders (Rogue) |
| Stratholme Main Gate | Archivist Galford | hands (Priest) |
| Stratholme Main Gate | Timmy the Cruel | hands (Paladin) |
| Stratholme Main Gate | Balnazzar | feet (Paladin) |
| Stratholme Main Gate | The Unforgiven | hands (Druid) |
| Stratholme Service Entrance | Baron Rivendare | legs |
| Stratholme Service Entrance | Ramstein the Gorger | hands (Warrior) |
| Stratholme Service Entrance | its ordinary mobs | waist (Warrior, Mage, Warlock, Paladin); wrists (Hunter, Priest, Shaman, Druid) |
| Stratholme Service Entrance | Nerub'enkan | feet (Hunter) |
| Stratholme Service Entrance | Maleki the Pallid | feet (Priest) |
| Stratholme Service Entrance | Baroness Anastari | feet (Warlock) |

## Tier 1

| Place | Who | Leaves |
| --- | --- | --- |
| Molten Core | Garr | head |
| Molten Core | Magmadar | legs |
| Molten Core | Golemagg the Incinerator | chest |
| Molten Core | Sulfuron Harbinger | shoulders (Warrior, Hunter, Rogue, Priest) |
| Molten Core | Lucifron | hands (Warrior, Warlock); feet (Mage, Paladin, Shaman, Druid) |
| Molten Core | Gehennas | feet (Warrior, Hunter); hands (Rogue, Priest, Paladin, Shaman) |
| Molten Core | its ordinary mobs | wrists, waist |
| Molten Core | Ragnaros | Tier 2 legs |
| Molten Core | Shazzrah | hands (Hunter, Mage, Druid); feet (Rogue, Priest, Warlock) |
| Molten Core | Baron Geddon | shoulders (Mage, Warlock, Paladin, Shaman, Druid) |

## Tier 2

| Place | Who | Leaves |
| --- | --- | --- |
| Onyxia's Lair | Onyxia | head |
| Blackwing Lair | Razorgore the Untamed | wrists |
| Blackwing Lair | Vaelastrasz the Corrupt | waist |
| Blackwing Lair | Broodlord Lashlayer | feet |
| Blackwing Lair | Firemaw | hands |
| Blackwing Lair | Ebonroc | hands |
| Blackwing Lair | Flamegor | hands |
| Blackwing Lair | Chromaggus | shoulders |
| Blackwing Lair | Nefarian | chest |

## Tier 2.5

| Place | Who | Leaves |
| --- | --- | --- |
| Zul'Gurub | High Priest Venoxis | wrists, waist |
| Zul'Gurub | High Priestess Jeklik | wrists, waist |
| Zul'Gurub | High Priestess Arlokk | wrists, waist |
| Zul'Gurub | High Priest Thekal | wrists, waist |
| Zul'Gurub | High Priestess Mar'li | wrists, waist |
| Ruins of Ahn'Qiraj | Kurinnaxx | hands |
| Ruins of Ahn'Qiraj | General Rajaxx | hands |
| Temple of Ahn'Qiraj | C'Thun | chest |
| Temple of Ahn'Qiraj | Emperor Vek'nilash | head (Warrior, Mage, Priest, Warlock) |
| Temple of Ahn'Qiraj | Ouro | legs |
| Temple of Ahn'Qiraj | Viscidus | shoulders, feet |
| Temple of Ahn'Qiraj | Princess Huhuran | shoulders, feet |
| Temple of Ahn'Qiraj | Emperor Vek'lor | head (Hunter, Rogue, Paladin, Shaman, Druid) |

## Tier 3

| Place | Who | Leaves |
| --- | --- | --- |
| Naxxramas | Anub'Rekhan | wrists |
| Naxxramas | Grand Widow Faerlina | wrists |
| Naxxramas | Maexxna | hands |
| Naxxramas | Patchwerk | shoulders |
| Naxxramas | Grobbulus | shoulders |
| Naxxramas | Gluth | shoulders, wrists, waist, feet |
| Naxxramas | Noth the Plaguebringer | waist |
| Naxxramas | Heigan the Unclean | waist |
| Naxxramas | Instructor Razuvious | feet |
| Naxxramas | Gothik the Harvester | feet |
| Naxxramas | Loatheb | legs |
| Naxxramas | Thane Korth'azz | chest |
| Naxxramas | Lady Blaumeux | chest |
| Naxxramas | Sir Zeliek | chest |
| Naxxramas | Baron Rivendare | chest |
| Naxxramas | Thaddius | head |

## Tier 4

| Place | Who | Leaves |
| --- | --- | --- |
| Hellfire Ramparts | its ordinary mobs | wrists, waist |
| Hellfire Ramparts | Watchkeeper Gargolmar | feet |
| The Blood Furnace | its ordinary mobs | wrists, waist |
| The Blood Furnace | The Maker | feet |
| The Slave Pens | its ordinary mobs | wrists, waist |
| The Slave Pens | Mennu the Betrayer | feet |
| The Underbog | its ordinary mobs | wrists, waist |
| The Underbog | Hungarfen | feet |
| Mana-Tombs | its ordinary mobs | wrists, waist |
| Mana-Tombs | Pandemonius | feet |
| Auchenai Crypts | its ordinary mobs | wrists, waist |
| Auchenai Crypts | Shirrak the Dead Watcher | feet |
| Old Hillsbrad Foothills | its ordinary mobs | wrists, waist |
| Old Hillsbrad Foothills | Lieutenant Drake | feet |
| Sethekk Halls | its ordinary mobs | wrists, waist |
| Sethekk Halls | Darkweaver Syth | feet |
| Shadow Labyrinth | its ordinary mobs | wrists, waist |
| Shadow Labyrinth | Ambassador Hellmaw | feet |
| The Shattered Halls | its ordinary mobs | wrists, waist |
| The Shattered Halls | Grand Warlock Nethekurse | feet |
| The Steamvault | its ordinary mobs | wrists, waist |
| The Steamvault | Hydromancer Thespia | feet |
| The Black Morass | its ordinary mobs | wrists, waist |
| The Black Morass | Chrono Lord Deja | feet |
| The Mechanar | its ordinary mobs | wrists, waist |
| The Mechanar | Gatewatcher Gyro-Kill | feet |
| The Botanica | its ordinary mobs | wrists, waist |
| The Botanica | Commander Sarannis | feet |
| The Arcatraz | its ordinary mobs | wrists, waist |
| The Arcatraz | Zereketh the Unbound | feet |
| Magisters' Terrace | its ordinary mobs | wrists, waist |
| Magisters' Terrace | Selin Fireheart | feet |
| Karazhan | The Curator | hands |
| Karazhan | Prince Malchezaar | head |
| Gruul's Lair | High King Maulgar | shoulders |
| Gruul's Lair | Gruul the Dragonkiller | legs |
| Magtheridon's Lair | Magtheridon | chest |

## Tier 5

| Place | Who | Leaves |
| --- | --- | --- |
| Serpentshrine Cavern | Leotheras the Blind | hands |
| Serpentshrine Cavern | Fathom-Lord Karathress | legs |
| Serpentshrine Cavern | Lady Vashj | head |
| Serpentshrine Cavern | Hydross the Unstable | wrists |
| Serpentshrine Cavern | The Lurker Below | waist |
| Serpentshrine Cavern | Morogrim Tidewalker | feet |
| Tempest Keep | Void Reaver | shoulders |
| Tempest Keep | Kael'thas Sunstrider | chest |
| Tempest Keep | Al'ar | wrists, waist |
| Tempest Keep | High Astromancer Solarian | feet |

## Tier 6

| Place | Who | Leaves |
| --- | --- | --- |
| Hyjal Summit | Azgalor | hands |
| Hyjal Summit | Archimonde | head |
| The Black Temple | Mother Shahraz | shoulders |
| The Black Temple | Gathios the Shatterer | legs |
| The Black Temple | High Nethermancer Zerevor | legs |
| The Black Temple | Lady Malande | legs |
| The Black Temple | Veras Darkshadow | legs |
| The Black Temple | Illidan Stormrage | chest |
| Zul'Aman | nobody | the last boss his token |
| Sunwell Plateau | Kalecgos | wrists |
| Sunwell Plateau | Sathrovarr the Corruptor | wrists |
| Sunwell Plateau | Brutallus | waist |
| Sunwell Plateau | Felmyst | feet |
| Sunwell Plateau | Grand Warlock Alythess | wrists, waist, feet |
| Sunwell Plateau | Lady Sacrolash | wrists, waist, feet |

## The Death Knight's, Tiers 0 to 6

Steve, 2026-12-30: "Is there non class plate that we could guarantee drops for him the same way a set piece is guaranteed to drop?", then "Yes, every slot in every tier". WoW's Death Knight has no set before Tier 7, so where others get their set's piece he gets plate of no class's set, as strong as theirs (`PLATE`, `standIns`, `src/engine/bossLoot.ts`), at the same odds, and from the last boss the tier's token, good for any of the eight. Each is left by whoever leaves it in WoW, but for eight that WoW's bosses there don't leave, as their raids have no plate for that slot outside the class sets: Dark Iron Helm, Shoulders, Plate and Bracers (made by smiths, for Molten Core), Icebane Gauntlets (the same, for Naxxramas), Breastplate of the Chromatic Flight, Dragonbone Wristguards and Gauntlets of the Shining Light. Those come from whoever leaves that slot of the class sets, and only to him.

| Tier | Slot | Piece | Who (place) |
| --- | --- | --- | --- |
| 0, 0.5 | head | Grand Crusader's Helm | Balnazzar (Stratholme Main Gate) |
| 0, 0.5 | shoulders | Shoulderguards of Painful Lessons | Darkmaster Gandling (Scholomance) |
| 0, 0.5 | chest | Plate of the Shaman King | Highlord Omokk (Lower Blackrock Spire) |
| 0, 0.5 | wrists | Magically Sealed Bracers | Magister Kalendris (Dire Maul West) |
| 0, 0.5 | hands | Death Grips | Magistrate Barthilas (Stratholme Service Entrance) |
| 0, 0.5 | waist | Brigam Girdle | General Drakkisath (Upper Blackrock Spire) |
| 0, 0.5 | legs | Wraithplate Leggings | Jandice Barov (Scholomance) |
| 0, 0.5 | feet | Death Knight Sabatons | Marduk Blackpool (Scholomance) |
| 1 | head | Dark Iron Helm | Garr (Molten Core) |
| 1 | shoulders | Dark Iron Shoulders | Baron Geddon (Molten Core) |
| 1 | chest | Dark Iron Plate | Golemagg the Incinerator (Molten Core) |
| 1 | wrists | Dark Iron Bracers | ordinary mobs (Molten Core) |
| 1 | hands | Flameguard Gauntlets | Garr (Molten Core), Baron Geddon (Molten Core), Magmadar (Molten Core), Golemagg the Incinerator (Molten Core) |
| 1 | waist | Onslaught Girdle | Ragnaros (Molten Core) |
| 1 | legs | Flamewaker Legplates | Garr (Molten Core), Gehennas (Molten Core), Baron Geddon (Molten Core), Shazzrah (Molten Core), Lucifron (Molten Core), Magmadar (Molten Core), Golemagg the Incinerator (Molten Core), Sulfuron Harbinger (Molten Core) |
| 1 | feet | Core Forged Greaves | Majordomo Executus (Molten Core) |
| 2 | head | Helm of Endless Rage | Vaelastrasz the Corrupt (Blackwing Lair) |
| 2 | shoulders | Drake Talon Pauldrons | Firemaw (Blackwing Lair), Ebonroc (Blackwing Lair), Flamegor (Blackwing Lair) |
| 2 | chest | Breastplate of the Chromatic Flight | Nefarian (Blackwing Lair) |
| 2 | wrists | Dragonbone Wristguards | Razorgore the Untamed (Blackwing Lair) |
| 2 | hands | Gauntlets of the Shining Light | Firemaw (Blackwing Lair), Ebonroc (Blackwing Lair), Flamegor (Blackwing Lair) |
| 2 | waist | Girdle of the Fallen Crusader | Chromaggus (Blackwing Lair) |
| 2 | legs | Legguards of the Fallen Crusader | Firemaw (Blackwing Lair) |
| 2 | feet | Chromatic Boots | Chromaggus (Blackwing Lair) |
| 2.5 | head | Helm of Domination | Ossirian the Unscarred (Ruins of Ahn'Qiraj) |
| 2.5 | shoulders | Mantle of the Desert Crusade | Princess Yauj (Temple of Ahn'Qiraj) |
| 2.5 | chest | Breastplate of Annihilation | The Prophet Skeram (Temple of Ahn'Qiraj) |
| 2.5 | wrists | Hive Defiler Wristguards | Princess Huhuran (Temple of Ahn'Qiraj) |
| 2.5 | hands | Gauntlets of Annihilation | C'Thun (Temple of Ahn'Qiraj) |
| 2.5 | waist | Belt of the Sand Reaver | Kurinnaxx (Ruins of Ahn'Qiraj) |
| 2.5 | legs | Legplates of the Destroyer | Moam (Ruins of Ahn'Qiraj) |
| 2.5 | feet | Boots of the Fallen Hero | Vem (Temple of Ahn'Qiraj) |
| 3 | head | Helm of the Unsubmissive | Sapphiron (Naxxramas) |
| 3 | shoulders | Abomination Shoulderblades | Patchwerk (Naxxramas) |
| 3 | chest | Plated Abomination Ribcage | Thaddius (Naxxramas) |
| 3 | wrists | Wristguards of Vengeance | Anub'Rekhan (Naxxramas) |
| 3 | hands | Icebane Gauntlets | Maexxna (Naxxramas) |
| 3 | waist | Girdle of Razuvious | Instructor Razuvious (Naxxramas) |
| 3 | legs | Legplates of Carnage | Heigan the Unclean (Naxxramas) |
| 3 | feet | Plague-Impervious Boots | Noth the Plaguebringer (Naxxramas) |
| 4 | head | Thundering Greathelm | Magtheridon (Magtheridon's Lair) |
| 4 | shoulders | Pauldrons of the Justice-Seeker | Shade of Aran (Karazhan) |
| 4 | chest | Jade-Skull Breastplate | Nethermancer Sepethrea (The Mechanar) |
| 4 | wrists | Bladespire Warbands | High King Maulgar (Gruul's Lair), Krosh Firehand (Gruul's Lair), Olm the Summoner (Gruul's Lair), Kiggler the Crazed (Gruul's Lair), Blindeye the Seer (Gruul's Lair) |
| 4 | hands | Gauntlets of Martial Perfection | Gruul the Dragonkiller (Gruul's Lair) |
| 4 | waist | Girdle of Truth | Netherspite (Karazhan) |
| 4 | legs | Wrynn Dynasty Greaves | The Curator (Karazhan) |
| 4 | feet | Battlescar Boots | Warchief Blackhand (Karazhan) |
| 5 | head | Fel-Steel Warhelm | Void Reaver (Tempest Keep) |
| 5 | shoulders | Pauldrons of the Wardancer | Hydross the Unstable (Serpentshrine Cavern) |
| 5 | chest | Krakken-Heart Breastplate | Lady Vashj (Serpentshrine Cavern) |
| 5 | wrists | Bracers of Eradication | The Lurker Below (Serpentshrine Cavern) |
| 5 | hands | Royal Gauntlets of Silvermoon | Kael'thas Sunstrider (Tempest Keep) |
| 5 | waist | Girdle of the Invulnerable | Leotheras the Blind (Serpentshrine Cavern) |
| 5 | legs | Greaves of the Bloodwarder | High Astromancer Solarian (Tempest Keep) |
| 5 | feet | Boots of the Resilient | High Astromancer Solarian (Tempest Keep) |
| 6 | head | Faceplate of the Impenetrable | Illidan Stormrage (The Black Temple) |
| 6 | shoulders | Pauldrons of Abyssal Fury | Supremus (The Black Temple) |
| 6 | chest | Heartshatter Breastplate | Mother Shahraz (The Black Temple) |
| 6 | wrists | Blessed Adamantite Bracers | Rage Winterchill (Hyjal Summit) |
| 6 | hands | Gauntlets of Enforcement | Teron Gorefiend (The Black Temple) |
| 6 | waist | Belt of Seething Fury | Kaz'rogal (Hyjal Summit) |
| 6 | legs | Legguards of Endless Rage | Archimonde (Hyjal Summit) |
| 6 | feet | Dreadboots of the Legion | Reliquary of Souls (The Black Temple) |

## Tier 7

| Place | Who | Leaves |
| --- | --- | --- |
| Utgarde Keep | its ordinary mobs | wrists, waist |
| Utgarde Keep | Prince Keleseth | feet |
| The Nexus | its ordinary mobs | wrists, waist |
| The Nexus | Grand Magus Telestra | feet |
| Azjol-Nerub | its ordinary mobs | wrists, waist |
| Azjol-Nerub | Krik'thir the Gatewatcher | feet |
| Ahn'kahet: The Old Kingdom | its ordinary mobs | wrists, waist |
| Ahn'kahet: The Old Kingdom | Elder Nadox | feet |
| Drak'Tharon Keep | its ordinary mobs | wrists, waist |
| Drak'Tharon Keep | Trollgore | feet |
| The Violet Hold | its ordinary mobs | wrists, waist |
| The Violet Hold | Erekem | feet |
| Gundrak | its ordinary mobs | wrists, waist |
| Gundrak | Slad'ran | feet |
| Halls of Stone | its ordinary mobs | wrists, waist |
| Halls of Stone | Krystallus | feet |
| Halls of Lightning | its ordinary mobs | wrists, waist |
| Halls of Lightning | General Bjarngrim | feet |
| The Oculus | its ordinary mobs | wrists, waist |
| The Oculus | Drakos the Interrogator | feet |
| The Culling of Stratholme | its ordinary mobs | wrists, waist |
| The Culling of Stratholme | Meathook | feet |
| Utgarde Pinnacle | its ordinary mobs | wrists, waist |
| Utgarde Pinnacle | Svala Sorrowgrave | feet |
| Trial of the Champion | its ordinary mobs | wrists, waist |
| Trial of the Champion | Eadric the Pure | feet |
| Trial of the Champion | Argent Confessor Paletress | feet |
| The Forge of Souls | its ordinary mobs | wrists, waist |
| The Forge of Souls | Bronjahm | feet |
| Pit of Saron | its ordinary mobs | wrists, waist |
| Pit of Saron | Forgemaster Garfrost | feet |
| Halls of Reflection | its ordinary mobs | wrists, waist |
| Halls of Reflection | Falric | feet |
| Naxxramas | Kel'Thuzad | head |
| Naxxramas | Thaddius | legs |
| Naxxramas | Loatheb | shoulders |
| Naxxramas | Thane Korth'azz | chest |
| Naxxramas | Lady Blaumeux | chest |
| Naxxramas | Sir Zeliek | chest |
| Naxxramas | Baron Rivendare | chest |
| Naxxramas | Gluth | chest, legs, shoulders |
| Naxxramas | Anub'Rekhan | wrists |
| Naxxramas | Grand Widow Faerlina | wrists |
| Naxxramas | Noth the Plaguebringer | waist |
| Naxxramas | Heigan the Unclean | waist |
| Naxxramas | Instructor Razuvious | feet |
| Naxxramas | Gothik the Harvester | feet |
| The Obsidian Sanctum | Sartharion | hands |
| The Eye of Eternity | nobody | the last boss his token |
| Vault of Archavon | Archavon the Stone Watcher | chest, hands, legs |
| Vault of Archavon | Emalon the Storm Watcher | Tier 8 hands, Tier 8 legs |
| Vault of Archavon | Koralon the Flame Watcher | Tier 9 hands, Tier 9 legs |
| Vault of Archavon | Toravon the Ice Watcher | Tier 10 hands, Tier 10 legs |

## Tier 8

| Place | Who | Leaves |
| --- | --- | --- |
| Ulduar | Hodir | chest, legs |
| Ulduar | Thorim | head, shoulders |
| Ulduar | Mimiron | head, hands |
| Ulduar | Freya | hands, legs |
| Ulduar | Yogg-Saron | chest, shoulders |
| Ulduar | Flame Leviathan | wrists |
| Ulduar | Ignis the Furnace Master | waist |
| Ulduar | Razorscale | waist |
| Ulduar | XT-002 Deconstructor | feet |

## Tier 9

| Place | Who | Leaves |
| --- | --- | --- |
| Trial of the Crusader | Icehowl | head, shoulders, chest, hands, legs |
| Trial of the Crusader | Lord Jaraxxus | head, shoulders, chest, hands, legs |
| Trial of the Crusader | Gorgrim Shadowcleave | head, shoulders, chest, hands, legs |
| Trial of the Crusader | Fjola Lightbane | head, shoulders, chest, hands, legs |
| Trial of the Crusader | Eydis Darkbane | head, shoulders, chest, hands, legs |
| Trial of the Crusader | Anub'arak | head, shoulders, chest, hands, legs |
| Trial of the Crusader | Gormok the Impaler | wrists |
| Trial of the Crusader | Dreadscale | waist |
| Trial of the Crusader | Acidmaw | feet |

## Tier 10

| Place | Who | Leaves |
| --- | --- | --- |
| Icecrown Citadel | Deathbringer Saurfang | head, shoulders, chest, hands, legs |
| Icecrown Citadel | Professor Putricide | head, shoulders, chest, hands, legs |
| Icecrown Citadel | Blood-Queen Lana'thel | head, shoulders, chest, hands, legs |
| Icecrown Citadel | Sindragosa | head, shoulders, chest, hands, legs |
| Icecrown Citadel | Lord Marrowgar | wrists |
| Icecrown Citadel | Lady Deathwhisper | waist |
| Icecrown Citadel | High Overlord Saurfang | feet |
| The Ruby Sanctum | nobody | the last boss his token |
