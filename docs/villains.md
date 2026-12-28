# WoW's named quest villains

Everyone WoW sends you after by name (Steve, 2026-12-28, of the review of what's missing: "How were these all missed?" and "1, 2, 3, 4, 6, 7, 9"; this is 1). The zones had their
mobs, one boss each and the rare elites; the few hundred one-of-a-kind enemies the quests are about, from Garrick Padfoot to Illidan's lieutenants, weren't there.

- **Where:** each stands on WoW's own spot in the zone (`at`, worked out from WoW's map by the landmarks both have), or the nearest open ground to it (`villainSpots`, `src/engine/world.ts`). They're always there, quest or no quest, as in WoW, and come back a minute after they fall.
- **Who:** one of its kind (its body, blows and signature moves: `RARE_MOVES`, `rares.ts`), in the colours of its own picture, under its WoW name: tougher than the rest (`WANTED`, `tuning.ts`), a gold dragon round its portrait.
- **Quests:** each has its own, by WoW's title, on the zone's quest board, told in our own words. One named enemy a set, the zone's boss or a villain, never both, and none in a new character's first three quests.
- **Pictures:** every one was looked at in Wowhead's model viewer before it was given its body and colours (by its model's number in WoW's tables: `https://wow.zamimg.com/modelviewer/live/webthumbs/npc/<number % 256>/<number>.webp`).
- **A new one:** a line in `scripts/villains/villains.txt`, its coat's parts in `scripts/rares/coats.py`, then `make.py`. `villains.test.ts` checks that each stands near its spot and can be reached, and that WoW's whole list is answered for.

Who's on WoW's list but not here, and why, is under the table. The list itself (`scripts/villains/census.txt`) is every one-of-a-kind enemy with a place in the open world that a quest asks you to kill or to take something from, out of cmangos's tables.

<!-- the table: made by scripts/villains/make.py -->

| Zone | Villain | Quest | Proof | Stands on | Spot in WoW |
|---|---|---|---|---|---|
| plains | Garrick Padfoot | Bounty on Garrick Padfoot | Garrick's Head | woodbandit | 57.5,48.3 |
| plains | Goldtooth | Goldtooth | Bernice's Necklace | kobold | 41.7,78.0 |
| plains | Princess | Princess Must Die! | Brass Collar | boar | 69.7,79.6 |
| plains | Morgan the Collector | Manhunt | The Collector's Ring | bandit | 71.1,80.6 |
| plains | Surena Caledon | Surena Caledon | Surena's Choker | julianne | 71.0,80.8 |
| dunmorogh | Grik'nir the Cold | The Stolen Journal | Grelin Whitebeard's Journal | icetroll | 30.5,80.2 |
| dunmorogh | Mangeclaw | A Pilot's Revenge | Mangy Claw | bear | 78.3,37.8 |
| dunmorogh | Vejrek | Vejrek | Vejrek's Head | icetroll | 27.8,58.0 |
| teldrassil | Lord Melenas | Twisted Hatred | Melenas' Head | satyr | 51.2,50.8 |
| teldrassil | Ursal the Mauler | Ursal the Mauler | slain | furbolg | 38.8,79.8 |
| teldrassil | Vorlus Vilehoof | Vorlus Vilehoof | Horn of Vorlus | satyr | 47.2,63.6 |
| teldrassil | Rageclaw | Druid of the Claw | slain | nightelfdruid | 45.5,58.6 |
| teldrassil | Lady Sathrah | Tears of the Moon | Silvery Spinnerets | spider | 47.5,26.0 |
| tirisfal | Gregor Agamand | Deaths in the Family | Gregor's Remains | ghoul | 46.7,29.3 |
| tirisfal | Nissa Agamand | Deaths in the Family | Nissa's Remains | banshee | 49.7,36.3 |
| tirisfal | Thurman Agamand | Deaths in the Family | Thurman's Remains | zombie | 44.0,33.6 |
| tirisfal | Devlin Agamand | The Haunted Mills | Devlin's Remains | thalnus | 47.3,40.8 |
| tirisfal | Captain Dargol | The Family Crypt | Dargol's Skull | brute | 52.8,26.4 |
| tirisfal | Captain Perrine | At War With The Scarlet Crusade | slain | crusader | 51.2,67.8 |
| tirisfal | Captain Vachon | At War With The Scarlet Crusade | slain | crusader | 78.8,56.1 |
| tirisfal | Captain Melrache | At War With The Scarlet Crusade | slain | crusader | 79.5,25.1 |
| tirisfal | Meven Korgal | The Red Messenger | Scarlet Crusade Documents | crusader | 36.5,68.8 |
| durotar | Yarrog Baneshadow | Burning Blade Medallion | Burning Blade Medallion | orccaster | 42.7,53.0 |
| durotar | Lieutenant Benedict | Vanquish the Betrayers | slain | crusader | 59.7,58.3 |
| durotar | Fizzle Darkstorm | Dark Storms | Fizzle's Claw | goblincaster | 42.1,26.7 |
| mulgore | Chief Sharptusk Thornmantle | Break Sharptusk! | Chief Sharptusk Thornmantle's Head | quilboar | 64.7,77.7 |
| eversong | Felendren the Banished | Felendren the Banished | Felendren's Head | wretched | 30.8,27.1 |
| eversong | Spearcrafter Otembe | The Spearcrafter's Hammer | Otembe's Hammer | foresttroll | 70.1,72.3 |
| eversong | Old Whitebark | Old Whitebark's Pendant | Old Whitebark's Pendant | treant | 34.9,84.5 |
| eversong | Aldaron the Reckless | Wretched Ringleader | Aldaron's Head | wretched | 32.8,69.4 |
| azuremyst | Surveyor Candress | Blood Elf Spy | slain | bloodelfcaster | 69.3,65.8 |
| azuremyst | Chieftain Oomooroo | Chieftain Oomooroo | slain | moonkin | 47.4,14.1 |
| azuremyst | Murgurgula | Gurf's Dignity | Gurf's Dignity | murloc | 35.0,22.0 |
| haunted | Zzarc' Vul | Look To The Stars | Ogre's Monocle | ogre | 36.8,83.8 |
| haunted | Stalvan Mistmantle | The Legend of Stalvan | Mistmantle Family Ring | deathstalker | 77.3,36.2 |
| haunted | Mor'Ladim | Mor'Ladim | Mor'Ladim's Skull | brute | 16.7,37.4 |
| haunted | Morbent Fel | Morbent Fel | slain | doane | 16.9,33.4 |
| haunted | Gutspill | Burning Blood | Burning Rock | worgen | 73.9,77.2 |
| westfall | Old Murk-Eye | The Coastal Menace | Scale of Old Murk-Eye | murloc | 29.3,75.9 |
| westfall | Foreman Thistlenettle | Oh Brother. . . | Thistlenettle's Badge | ghoul | 42.2,82.6 |
| redridge | Bellygrub | An Unwelcome Guest | Bellygrub's Tusk | boar | 16.0,49.3 |
| redridge | Morganth | Morganth | Pendant of Shadow | doane | 80.1,49.5 |
| redridge | Tharil'zun | Tharil'zun | Tharil'zun's Head | orc | 69.6,59.7 |
| redridge | Yowler | Howling in the Hills | Yowler's Paw | gnollbrute | 27.7,21.4 |
| redridge | Lieutenant Fangore | Wanted: Lieutenant Fangore | Fangore's Paw | gnollmystic | 80.2,37.1 |
| lochmodan | Grawmug | In Defense of the King's Lands | slain | trogg | 34.8,90.5 |
| lochmodan | Gnasher | In Defense of the King's Lands | slain | trogg | 34.3,92.1 |
| lochmodan | Brawler | In Defense of the King's Lands | slain | trogg | 33.6,89.8 |
| lochmodan | Chok'sul | WANTED: Chok'sul | Chok'sul's Head | ogre | 79.6,14.6 |
| wetlands | First Mate Snellig | The Cursed Crew | Snellig's Snuffbox | zombie | 13.8,30.2 |
| wetlands | Captain Halyndor | Lifting the Curse | Intrepid Strongbox Key | zombie | 15.4,23.6 |
| wetlands | Gobbler | Claws from the Deep | Gobbler's Head | murloc | 18.1,39.8 |
| wetlands | Balgaras the Foul | A Grim Task | Ear of Balgaras | firebinder | 62.5,28.4 |
| wetlands | Axtroz | The Test of Skulls, Axtroz | The Skull of Axtroz | drake | 81.8,48.2 |
| silverpine | Ivar the Foul | Ivar the Foul | Ivar's Head | ghoul | 51.5,13.9 |
| silverpine | Grimson the Pale | Arugal's Folly | Head of Grimson | worgen | 58.6,44.9 |
| silverpine | Valdred Moray | A Husband's Revenge | Valdred's Hands | silverlaine | 44.6,84.7 |
| silverpine | Dalin Forgewright | Hearts of the Pure | Dalin's Heart | bandit | 47.6,85.6 |
| darkshore | Athrikus Narassin | The Tower of Althalaxx | Athrikus Narassin's Head | nightelfdruid | 56.0,26.3 |
| darkshore | Anaya Dawnrunner | For Love Eternal | Anaya's Pendant | nightelfdruid | 41.8,60.7 |
| darkshore | Shade of Elura | The Shade of Elura | Elura's Medallion | nightelfdruid | 35.2,47.2 |
| bloodmyst | Zevrax | Containing the Threat | slain | satyrcaster | 41.9,29.5 |
| bloodmyst | Deathclaw | WANTED: Deathclaw | Deathclaw's Paw | plaguebear | 37.2,29.9 |
| bloodmyst | Zarakh | The Missing Expedition | slain | spider | 18.2,37.9 |
| bloodmyst | Lord Xiz | Declaration of Power | slain | naga | 68.8,68.2 |
| bloodmyst | Tzerak | Signs of the Legion | Tzerak's Armor Plate | felguard | 38.4,82.0 |
| bloodmyst | Razormaw | Razormaw | slain | drake | 73.8,29.6 |
| ghostlands | Luzran | Wanted: Knucklerot and Luzran | Luzran's Head | abomination | 34.4,49.3 |
| ghostlands | Knucklerot | Wanted: Knucklerot and Luzran | Knucklerot's Head | abomination | 40.6,48.3 |
| ghostlands | Borgoth the Bloodletter | Dar'Khan's Lieutenants | slain | abomination | 38.6,84.4 |
| ghostlands | Jurion the Deceiver | Dar'Khan's Lieutenants | slain | apparition | 32.1,74.5 |
| ghostlands | Masophet the Black | Dar'Khan's Lieutenants | slain | thalnus | 32.6,88.6 |
| ghostlands | Mirdoran the Fallen | Dar'Khan's Lieutenants | slain | brute | 37.4,79.3 |
| ghostlands | Anok'suten | Anok'suten | slain | cryptfiend | 59.6,11.1 |

## Left out

| Zone | Who | Why |
|---|---|---|
| plains | Henze Faulk | a dead man a Paladin raises, not an enemy |
| plains | Guard Roberts | a wounded guard a Priest heals |
| dunmorogh | Narm Faulk | a dead man a Paladin raises, not an enemy |
| dunmorogh | Mountaineer Dolf | a wounded guard a Priest heals |
| teldrassil | Sentinel Shaya | a wounded Sentinel a Priest heals |
| tirisfal | Deathguard Kel | a wounded guard a Priest heals |
| durotar | Minor Manifestation of Fire | a Shaman's own trial, called up for it |
| durotar | Grunt Kor'ja | a wounded guard a Priest heals |
| azuremyst | Tavara | a wounded Draenei you heal |
| azuremyst | Death Ravager | let out of its cage for a Warrior's own trial |
| silverpine | Corrupt Minor Manifestation of Water | a trial for Shamans alone |
| ghostlands | Deatholme Acolyte | an ordinary mob, not one of a kind |
