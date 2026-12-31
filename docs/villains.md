# WoW's named quest villains

Everyone WoW sends you after by name (Steve, 2026-12-28, of the review of what's missing: "How were these all missed?" and "1, 2, 3, 4, 6, 7, 9"; this is 1). The zones had their
mobs, one boss each and the rare elites; the few hundred one-of-a-kind enemies the quests are about, from Garrick Padfoot to Illidan's lieutenants, weren't there.

- **Where:** each stands on WoW's own spot in the zone (`at`, worked out from WoW's map by the landmarks both have), or the nearest open ground to it (`villainSpots`, `src/engine/world.ts`). They're always there, quest or no quest, as in WoW, and come back a minute after they fall.
- **Who:** one of its kind (its body, blows and signature moves: `RARE_MOVES`, `rares.ts`), in the colours of its own picture, under its WoW name: tougher than the rest (`WANTED`, `tuning.ts`), a silver dragon round its portrait.
- **Quests:** each has its own, by WoW's title, on the zone's quest board, told in our own words. One named enemy a set, the zone's boss or a villain, never both, and none in a new character's first three quests.
- **Pictures:** every one was looked at in Wowhead's model viewer before it was given its body and colours (by its model's number in WoW's tables: `https://wow.zamimg.com/modelviewer/live/webthumbs/npc/<number % 256>/<number>.webp`).
- **A new one:** a line in `scripts/villains/villains.txt`, its coat's parts in `scripts/rares/coats.py`, then `make.py`. `villains.test.ts` checks that each stands near its spot and can be reached, and that WoW's whole list is answered for.

Who's on WoW's list but not here, and why, is under the table. The list itself (`scripts/villains/census.txt`) is every one-of-a-kind enemy with a place in the open world that a quest asks you to kill or to take something from, out of cmangos's tables.

## Their clothes

Those of a playable people (148) stand on the players' own figure of that people and sex, dressed piece by piece as in WoW's picture: `scripts/villains/people.txt`, a line each, made into `src/ui/villainPeople.ts` by `people.py`. Since 2026-12-31 (Steve: "Yes, dress them too") each wears clothes drawn for them after WoW's own model of them, turned right round (`scripts/wow-look/`): a sheet of the tailor's, 300 up, in `scripts/suits/suits_people_*.py`, cut only for the race that wears it (`tailor.py <bodies> <out> <sheets> -r <race>`, then `hang.mjs`), its row `people <sheet>` in `scripts/suits/pictures.txt`. Their hair is one of WoW's own styles (`hairdo=`), or drawn with the sheet where a hat covers it. `under <slot> bare` leaves skin beneath what's worn. Any older shape can still be worn, repainted in three colours (`src/ui/repaint.ts`), or bare skin, or plain cloth. How they're dressed: `src/ui/costume.ts` (fetched first, then a piece or two a frame, so nothing stutters). They move as the class they're dressed as does (`waysOfPerson`), and keep their kind's fight.
To see any beside a picture: `window.gear.hero({ cls, race, sex, person, worn: {} })` in `gear.html`. How a man's hair is cut (`cut`: long, bald, balding, thinning) is `src/ui/locks.ts`, his `beard` one of `STYLES` (`src/ui/beards.ts`), in his hair's colour or `beardhair`; a bishop's, mayor's or captain's tall `hat` is one of `HATS` (`hats.ts`: its shape, and its embroidery painted on a canvas); a short top over a bare waist is `crop`, with a robe's `skirt` under it (`costume.ts`).

The other 89 with a body of their own kind had the same second look. Eleven were given models of their own, each on its kind's build: six ogre mages hooded and draped (`rareogresage`, `oldhides.py`), Shatterhorn's ram's horns (`rareyetiram`, `yeti.py`), Queen Angerboda's and Overseer Syra's long gown (`rarevrykulqueen`, `vrykul.py`), Fizsprocket's hard hat and Keelhaul's red cloth and cutlass (`raregoblinminer`, `raregoblincaptain`, `goblin.py`); seven ogre lords took the rare elites' armoured bodies. Mogor stands inside the Ring of Blood (`INSIDE`, `world.ts`).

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
| durotar | Sarkoth | Sarkoth | Sarkoth's Mangled Claw | scorpid | 40.5,66.9 |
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
| darkshore | Shade of Elura | The Shade of Elura | Elura's Medallion | nightelfdruid | 34.9,46.3 |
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
| felwood | Xavathras | The Corruption of the Jadefire | slain | satyr | 32.2,67.1 |
| felwood | Xavaric | Further Corruption | slain | satyr | 39.0,22.2 |
| felwood | Overlord Ror | A Husband's Last Battle | Overlord Ror's Claw | furbolg | 48.2,94.3 |
| felwood | Shadow Lord Fel'dan | A Final Blow | Shadow Lord Fel'dan's Head | orccaster | 38.8,46.8 |
| felwood | Rakaiah | Retribution of the Light | slain | succubus | 38.4,50.5 |
| felwood | Salia | A Final Blow | slain | succubus | 38.0,46.0 |
| felwood | Moora | A Final Blow | slain | succubus | 39.6,47.6 |
| felwood | Kroshius | Kroshius' Infernal Core | Kroshius' Infernal Core | infernal | 45.3,35.3 |
| moonwood | Ruuzel | Ruuzel | Ring of Zoram | nagacaster | 7.4,13.4 |
| moonwood | Ilkrud Magthrull | The Tower of Althalaxx | Ilkrud Magthrull's Tome | orccaster | 25.3,60.7 |
| moonwood | Ran Bloodtooth | Raene's Cleansing | slain | furbolg | 54.7,79.6 |
| moonwood | Shadethicket Oracle | Fallen Sky Lake | Fallen Moonstone | tarbeast | 66.7,82.2 |
| moonwood | Taneel Darkwood | Insane Druids | slain | nightelfdruid | 77.2,74.0 |
| moonwood | Uthil Mooncall | Insane Druids | slain | nightelf | 78.6,71.6 |
| moonwood | Mavoris Cloudsbreak | Insane Druids | slain | nightelf | 74.0,75.4 |
| moonwood | Dal Bloodclaw | Culling the Threat | Dal Bloodclaw's Skull | furbolg | 37.7,34.7 |
| moonwood | Keeper Ordanus | Ordanus | Ordanus' Head | celebras | 62.1,51.4 |
| moonwood | Geltharis | Satyr Slaying! | Satyr Horns | satyrcaster | 78.0,42.4 |
| moonwood | Tideress | Je'neu of the Earthen Ring | Befouled Water Globe | waterelemental | 48.7,70.6 |
| moonwood | Chief Murgut | King of the Foulweald | Murgut's Totem | furbolg | 56.7,64.1 |
| barrens | Supervisor Fizsprocket | Supervisor Fizsprocket | Fizsprocket's Clipboard | raregoblinminer | 38.6,49.9 |
| barrens | Ishamuhale | Raptor Horns | Intact Raptor Horn | raptor | 59.7,30.3 |
| barrens | Prospector Khazgorm | Gann's Reclamation | Khazgorm's Journal | gundwarf | 48.3,86.2 |
| barrens | Captain Fairmount | The Guns of Northwatch | Theramore Medal | argent | 61.8,54.7 |
| barrens | Barak Kodobane | Centaur Bracers | Barak's Bracers | centaurbrute | 42.8,23.5 |
| barrens | Verog the Dervish | Centaur Bracers | Verog's Bracers | centaur | 52.9,41.8 |
| barrens | Hezrul Bloodmark | Centaur Bracers | Hezrul's Bracers | centaurbrute | 46.0,41.1 |
| barrens | Nak | Betrayal from Within | Nak's Skull | quilboar | 43.8,83.3 |
| barrens | Kuz | Betrayal from Within | Kuz's Skull | earthcaller | 45.1,80.1 |
| barrens | Lok Orcbane | Betrayal from Within | Lok's Skull | quilboar | 40.1,80.5 |
| barrens | Kreenig Snarlsnout | The Disruption Ends | Kreenig Snarlsnout's Tusk | quilboar | 58.5,27.0 |
| barrens | Supervisor Lugwizzle | Ignition | Ignition Key | goblin | 56.3,8.6 |
| barrens | Tinkerer Sniggles | Samophlange | Console Key | goblin | 52.8,10.4 |
| barrens | Mad Magglish | Trouble at the Docks | 99-Year-Old Port | goblin | 45.7,33.6 |
| barrens | Grand Foreman Puzik Gallywix | Mission: Possible But Not Probable | Gallywix's Head | goblin | 54.8,5.6 |
| barrens | Serena Bloodfeather | Serena Bloodfeather | Serena's Head | harpy | 39.2,12.2 |
| barrens | Echeyakee | Echeyakee | Echeyakee's Hide | lion | 56.1,17.4 |
| barrens | Isha Awak | Isha Awak | Heart of Isha Awak | threshadon | 63.5,53.9 |
| barrens | Sarilus Foulborne | Mage Summoner | Sarilus Foulborne's Head | plaguebrewer | 48.2,19.1 |
| barrens | Tazan | The Shattered Hand | Tazan's Satchel | foresttroll | 63.1,44.3 |
| barrens | Polly | Plundering the Plunderers | Southsea Treasure | eagle | 65.0,45.4 |
| barrens | Ambassador Malcin | An Unholy Alliance | Ambassador Malcin's Head | plaguebrewer | 48.5,95.6 |
| arathi | Lord Falconcrest | Wanted!  Otto and Falconcrest | Falconcrest's Head | footpad | 26.0,65.7 |
| arathi | Otto | Wanted!  Otto and Falconcrest | Otto's Head | footpad | 27.4,64.6 |
| arathi | Myzrael | Summoning the Princess | Eldritch Shackles | julianne | 62.4,33.3 |
| arathi | Or'Kalar | The Real Threat | Or'Kalar's Head | ogre | 18.6,66.0 |
| arathi | Marez Cowl | Wanted!  Marez Cowl | Marez's Head | pactwarlock | 29.6,63.0 |
| arathi | Kor'gresh Coldrage | Wand over Fist | Trelane's Wand of Invocation | ogremage | 54.8,81.9 |
| arathi | Fardel Dabyrie | To Steal From Thieves | Fardel's Head | bandit | 56.5,38.7 |
| arathi | Kenata Dabyrie | To Steal From Thieves | Kenata's Head | shadowmage | 56.4,36.1 |
| arathi | Marcel Dabyrie | To Steal From Thieves | Marcel's Head | silverlaine | 54.2,38.1 |
| arathi | Hitah'ya the Keeper | Recover the Key! | Shackle Key | foresttrollhexer | 81.0,26.0 |
| hillsbrad | Farmer Ray | Battle of Hillsbrad | slain | scarletminer | 33.2,34.8 |
| hillsbrad | Farmer Getz | Battle of Hillsbrad | slain | scarletminer | 36.7,39.4 |
| hillsbrad | Foreman Bonds | Battle of Hillsbrad | slain | bandit | 31.2,56.0 |
| hillsbrad | Magistrate Burnside | Battle of Hillsbrad | slain | silverlaine | 29.7,41.6 |
| hillsbrad | Clerk Horrace Whitesteed | Dangerous! | slain | bandit | 30.6,43.6 |
| hillsbrad | Miner Hackett | Dangerous! | slain | scarletpeasant | 31.1,58.6 |
| hillsbrad | Farmer Kalaba | Dangerous! | slain | julianne | 36.0,46.5 |
| alterac | Frostmaw | Frostmaw | Frostmaw's Mane | yeti | 36.5,67.8 |
| alterac | Ricter | Prison Break In | Bloodstone Marble | deathstalker | 20.2,84.3 |
| alterac | Alina | Prison Break In | Bloodstone Shard | deathstalker | 20.4,86.4 |
| alterac | Dermot | Prison Break In | Bloodstone Wedge | deathstalker | 18.6,86.6 |
| alterac | Kegan Darkmar | Prison Break In | Bloodstone Oval | deathstalker | 17.8,83.2 |
| alterac | Baron Vardus | Baron's Demise | Head of Baron Vardus | silverlaine | 47.8,17.1 |
| alterac | Nagaz | Dark Council | Head of Nagaz | orc | 39.2,14.3 |
| alterac | Grel'borg the Miser | The Star, the Hand and the Heart | Star of Xil'yeh | ogremage | 35.2,54.2 |
| alterac | Targ | The Crown of Will | Targ's Head | ogre | 39.6,52.9 |
| alterac | Muckrake | The Crown of Will | Muckrake's Head | ogre | 38.6,46.8 |
| alterac | Glommus | The Crown of Will | Glommus's Head | ogre | 39.5,41.8 |
| alterac | Lord Aliden Perenolde | Lord Aliden Perenolde | slain | durnholde | 39.3,14.6 |
| alterac | Jailor Borhuin | Gol'dir | Rusted Iron Key | scarletpeasant | 63.1,43.5 |
| alterac | Nancy Vishas | Vorrel's Revenge | Vorrel's Wedding Ring | julianne | 32.3,32.8 |
| hinterlands | Shadra | Summoning Shadra | Shadra's Venom | spider | 33.4,73.0 |
| hinterlands | Gammerita | Gammerita, Mon! | Katoom's Best Lure | turtle | 80.4,58.2 |
| jungle | Bhag'thera | Panther Mastery | Fang of Bhag'thera | panther | 49.6,24.0 |
| jungle | Sin'Dall | Tiger Mastery | Paw of Sin'Dall | tiger | 32.2,17.4 |
| jungle | Tethis | Raptor Mastery | Talon of Tethis | raptor | 28.7,44.8 |
| jungle | Colonel Kurzen | Colonel Kurzen | Kurzen's Head | durnholde | 49.9,4.0 |
| jungle | Mai'Zoth | Mai'Zoth | Mind's Eye | ogremage | 52.9,27.6 |
| jungle | Ana'thek the Cruel | Split Bone Necklace | Ana'thek's Necklace | troll | 44.3,45.0 |
| jungle | Mogh the Undying | The Star, the Hand and the Heart | The Legacy Heart | trollhexer | 47.7,44.3 |
| jungle | Gan'zulah | Bloodscalp Clan Heads | Gan'zulah's Head | troll | 23.4,8.1 |
| jungle | Nezzliok the Dire | Bloodscalp Clan Heads | Nezzliok's Head | trollhexer | 23.5,9.5 |
| jungle | Gorlash | The Captain's Chest | Smotts' Chest | seagiant | 37.0,69.7 |
| jungle | Mok'rash | The Monogrammed Sash | Monogrammed Sash | seagiant | 23.3,72.1 |
| jungle | Mokk the Savage | Stranglethorn Fever | Heart of Mokk | gorilla | 35.2,60.4 |
| jungle | King Mukla | Message in a Bottle | Shackle Key | gorilla | 33.6,76.9 |
| jungle | Maury "Club Foot" Wilkins | Voodoo Dues | Maury's Clubbed Foot | ghoul | 35.3,51.3 |
| jungle | Jon-Jon the Crow | Voodoo Dues | Jon-Jon's Golden Spyglass | ghoul | 32.6,53.6 |
| jungle | Chucky "Ten Thumbs" | Voodoo Dues | Chucky's Huge Ring | ghoul | 40.0,58.2 |
| jungle | Captain Keelhaul | The Bloodsail Buccaneers | slain | raregoblincaptain | 29.3,88.3 |
| jungle | Captain Stillwater | The Bloodsail Buccaneers | slain | gnome | 32.9,88.2 |
| jungle | Gazban | The Curse of the Tides | Stone of the Tides | waterelemental | 24.9,23.5 |
| canyons | Chimaera Matriarch | Fire Hardened Mail | Galvanized Horn | chimaera | 33.6,74.7 |
| canyons | XT:4 | Shredding Machines | slain | shredder | 64.1,46.4 |
| canyons | XT:9 | Shredding Machines | slain | shredder | 64.1,56.6 |
| canyons | Gerenzo Wrenchwhistle | Gerenzo Wrenchwhistle | Gerenzo's Mechanical Arm | gnome | 64.5,40.3 |
| canyons | Grundig Darkcloud | Kill Grundig Darkcloud | slain | tauren | 73.6,86.1 |
| desolace | Khan Dez'hepah | Centaur Bounty | Dez'hepah's Ear | centaurbrute | 73.4,41.6 |
| desolace | Khan Jehn | Khan Jehn | Khan Jehn's Head | centaurbrute | 65.9,80.4 |
| desolace | Khan Shaka | Khan Shaka | Khan Shaka's Head | centaurbrute | 40.5,95.5 |
| desolace | Tyranis Malem | Search for Tyranis | Tyranis' Pendant | nightelfdruid | 53.0,29.1 |
| desolace | Jugkar Grim'rod | The Corrupter | slain | orccaster | 55.9,77.8 |
| dustwallow | Deadmire | Deadmire | Deadmire's Tooth | crocolisk | 48.8,56.7 |
| dustwallow | Dagun the Ravenous | The Star, the Hand and the Heart | Hand of Dagun | seagiant | 57.8,15.7 |
| thousandneedles | Steelsnap | Steelsnap | Steelsnap's Rib | hyena | 17.8,19.9 |
| thousandneedles | Enraged Panther | Hypercapacitor Gizmo | Hypercapacitor Gizmo | panther | 22.7,24.7 |
| thousandneedles | Rok'Alim the Pounder | Test of Strength | Fragments of Rok'Alim | rockelemental | 25.7,42.2 |
| badlands | Ambassador Infernus | An Ambassador of Evil | Ambassador Infernus' Bracer | golemling | 42.1,28.9 |
| badlands | Magregan Deepshadow | Amulet of Secrets | Hammertoe's Amulet | firebinder | 39.1,19.7 |
| badlands | Boss Tho'grun | Tremors of the Earth | Sign of the Earth | rareogre | 12.6,75.5 |
| badlands | Murdaloc | Murdaloc | slain | trogg | 49.6,66.2 |
| searinggorge | Obsidion | Rise, Obsidion! | Heart of Obsidion | wargolem | 41.8,24.3 |
| searinggorge | Trade Master Kovic | The Undermarket | Trader's Satchel | gnome | 34.7,52.0 |
| searinggorge | Clunk | The Undermarket | slain | gnomestrider | 36.0,53.6 |
| searinggorge | Overmaster Pyron | Disharmony of Flame | slain | golemling | 25.0,76.0 |
| searinggorge | Overseer Maltorius | WANTED: Overseer Maltorius | Head of Overseer Maltorius | firebinder | 40.8,35.7 |
| peaks | Krom'Grul | Krom'Grul | Sha'ni's Nose-Ring | ogremage | 79.7,47.4 |
| peaks | Gor'tesh | Gor'tesh the Brute Lord | Gor'tesh's Lopped Off Head | ogre | 39.3,55.3 |
| peaks | Magma Lord Bokk | A Portable Power Source | Magma Core | rockelemental | 35.4,57.8 |
| swamp | Mire Lord | Nothing But The Truth | Mire Lord Fungus | tarbeast | 5.5,31.4 |
| swamp | Noboru the Cudgel | Noboru the Cudgel | Noboru's Cudgel | lostone | 55.7,34.4 |
| swamp | Ongeku | Ongeku | Draenethyst Shard | lostone | 65.1,22.0 |
| swamp | Jarquia | Ledger from Tanaris | Goodsteel's Balanced Flameberge | murloc | 94.8,52.1 |
| blastedlands | Swamp Talker | The Swamp Talker | Warchief's Orders | murloc | 72.2,18.0 |
| blastedlands | Razelikh the Defiler | You Are Rakh'likh, Demon | Severed Horn of the Defiler | dreadlord | 47.8,29.9 |
| blastedlands | Grol the Destroyer | Uniting the Shattered Amulet | Amulet of Grol | rareogre | 42.6,13.0 |
| blastedlands | Lady Sevine | Uniting the Shattered Amulet | Amulet of Sevine | pactwarlock | 40.8,30.0 |
| plague | Wandering Skeleton | Locked Away | Dalson Outhouse Key | minion | 47.7,49.9 |
| plague | Cavalier Durgen | Unfinished Business | slain | crusader | 55.2,23.6 |
| plague | Huntsman Radley | Unfinished Business | slain | argent | 57.8,36.1 |
| epl | Mercutio Filthgorger | Of Forgotten Memories | Taelan's Hammer | guarddwarf | 27.7,86.3 |
| epl | Borelgore | The Corpulent One | slain | grub | 54.8,31.8 |
| epl | Duskwing | Duskwing, Oh How I Hate Thee... | Patch of Duskwing's Fur | bat | 30.8,69.8 |
| epl | Infiltrator Hameya | Hameya's Plea | Hameya's Key | mosscannibal | 70.5,16.4 |
| epl | Zaeldarr the Outcast | Zaeldarr the Outcast | Zaeldarr's Head | diretroll | 27.5,84.9 |
| forest | Cursed Sycamore | Sweet Amber | A Sycamore Branch | treant | 55.4,67.6 |
| forest | Lord Shalzaru | Against Lord Shalzaru | Mysterious Relic | naga | 45.6,70.0 |
| forest | Lord Lakmaeran | The Isle of Dread! | Lakmaeran's Carcass | chimaera | 46.3,68.4 |
| desert | Chronalis | The Test of Skulls, Chronalis | The Skull of Chronalis | drake | 64.9,50.2 |
| desert | Gor'marok the Ravager | The Dunemaul Compound | slain | ogre | 41.5,57.8 |
| crater | Blazerunner | It's Dangerous to Go Alone | slain | golemling | 49.4,49.3 |
| crater | U'cha | The Mighty U'cha | U'cha's Pelt | gorilla | 68.1,12.6 |
| crater | Lar'korwi Mate | The Scent of Lar'korwi | Ravasaur Pheromone Gland | raptor | 66.3,63.9 |
| crater | Lar'korwi | The Bait for Lar'korwi | Lar'korwi's Head | raptor | 78.1,50.1 |
| silithus | Twilight Keeper Exeter | The Twilight Lexicon | Twilight Lexicon - Chapter 2 | inquisitor | 16.0,85.8 |
| silithus | Twilight Keeper Havunth | The Twilight Lexicon | Twilight Lexicon - Chapter 3 | orccaster | 40.4,41.6 |
| silithus | Twilight Keeper Mayna | The Twilight Lexicon | Twilight Lexicon - Chapter 1 | shadowmage | 26.3,36.6 |
| silithus | Vyral the Vile | Vyral the Vile | Vyral's Signet Ring | duskdoomsayer | 72.4,15.6 |
| silithus | Twilight Prophet | Secret Communication | Encrypted Twilight Text | shadowmage | 26.3,71.2 |
| silithus | Twilight Marauder Morna | Twilight Marauders | slain | argent | 57.6,17.9 |
| cove | Warlord Krellian | Warlord Krellian | Prismatic Shell | naga | 41.0,53.1 |
| cove | Magus Rimtori | Betrayed | Head of Magus Rimtori | bloodelfcaster | 59.5,31.4 |
| snow | Scryer | The Test of Skulls, Scryer | The Skull of Scryer | drake | 52.7,55.9 |
| snow | Shy-Rotam | Shy-Rotam | slain | frostsaber | 49.5,9.7 |
| snow | High Chief Winterfall | High Chief Winterfall | slain | furbolg | 69.6,38.3 |
| snow | Ursius | Ursius of the Shardtooth | slain | bear | 64.0,24.1 |
| snow | Number Two | Decoy! | slain | yeti | 67.2,72.6 |
| hellfire | Force-Commander Gorax | Dispatching the Commander | slain | felorc | 47.3,49.5 |
| hellfire | Drillmaster Zurok | Drill the Drillmaster | Drillmaster Zurok's Orders | felorc | 48.1,56.2 |
| hellfire | Warlord Morkh | Warlord of the Bleeding Hollow | Morkh's Shattered Armor | felorc | 70.1,77.1 |
| hellfire | Blacktalon the Savage | The Rock Flayer Matriarch | Blacktalon's Claws | rockflayer | 33.4,65.1 |
| hellfire | Avruu | Avruu's Orb | Avruu's Orb | arakkoamage | 25.7,76.4 |
| hellfire | Urga'zz | The Mastermind | slain | moarg | 54.4,31.6 |
| hellfire | Arazzius the Cruel | Cruel's Intentions | slain | eredar | 43.8,31.6 |
| hellfire | Warboss Nekrogg | Provoking the Warboss | Nekrogg's Key | felorc | 44.4,77.0 |
| hellfire | Subjugator Shi'aziv | Mission: Sever the Tie | slain | shivarra | 73.4,42.5 |
| hellfire | Warbringer Arix'Amal | Invasion Point: Annihilator | Burning Legion Gate Key | felguard | 53.1,26.5 |
| hellfire | Worg Master Kruush | Wanted: Worg Master Kruush | Worg Master's Head | felorc | 68.3,73.5 |
| hellfire | Grillok "Darkeye" | Dealing with Zeth'Gor | Bleeding Hollow Attack Plans | felorccaster | 66.7,71.5 |
| hellfire | Razorsaw | Forge Camp: Mageddon | Head of Forgefiend Razorsaw | moarg | 64.8,31.9 |
| hellfire | Z'kral | The Mastermind | slain | moarg | 56.2,61.5 |
| hellfire | Arch Mage Xintor | Looking to the Leadership | slain | doane | 53.7,81.1 |
| hellfire | Lieutenant Commander Thalvos | The Battle Horn | Unyielding Battle Horn | guarddwarf | 54.8,83.7 |
| zangarmarsh | Rajis Fyashe | Leader of the Bloodscale | slain | nagacaster | 65.2,40.9 |
| zangarmarsh | Boss Grog'ak | WANTED: Boss Grog'ak | Boss Grog'ak's Head | rareogre | 34.8,34.8 |
| zangarmarsh | Overlord Gorefist | Overlord Gorefist | slain | rareogre | 18.4,7.8 |
| zangarmarsh | Sporewing | Unfinished Business | slain | sporebat | 78.0,45.4 |
| zangarmarsh | Blacksting | Blacksting's Bane | Blacksting's Stinger | silithidwasp | 49.8,60.1 |
| zangarmarsh | "Count" Ungula | The Count of the Marshes | "Count" Ungula's Mandible | ravager | 32.8,59.5 |
| zangarmarsh | Mragesh | Maktu's Revenge | slain | hydra | 42.2,41.4 |
| zangarmarsh | Chieftain Mummaki | Wanted: Chieftain Mummaki | Chieftain Mummaki's Totem | lostone | 23.8,26.7 |
| zangarmarsh | Rajah Haghazed | Leader of the Darkcrest | slain | naga | 65.1,68.7 |
| zangarmarsh | Terrorclaw | The Terror of Marshlight Lake | slain | bogstrok | 22.3,45.8 |
| zangarmarsh | Kataru | The Umbrafen Tribe | slain | lostone | 85.3,90.9 |
| terokkar | Naphthal'ar | It's Watching You! | slain | moth | 43.5,22.1 |
| terokkar | Talonpriest Ishaal | Ishaal's Almanac | Ishaal's Almanac | arakkoamage | 69.0,78.5 |
| terokkar | Talonpriest Skizzik | Secrets of the Talonpriests | slain | arakkoamage | 69.7,81.8 |
| terokkar | Talonpriest Zellek | Secrets of the Talonpriests | slain | arakkoamage | 68.6,74.4 |
| terokkar | Mug'gok | A Show of Good Faith | Mug'gok's Head | ogre | 23.7,69.9 |
| terokkar | Ashkaz | Stymying the Arakkoa | slain | arakkoamage | 49.1,16.9 |
| terokkar | Ayit | Stymying the Arakkoa | slain | arakkoa | 59.4,23.5 |
| terokkar | Urdak | Stymying the Arakkoa | slain | arakkoa | 31.6,42.1 |
| terokkar | Ironjaw | The Elusive Ironjaw | Ironjaw's Pelt | worg | 65.5,34.9 |
| terokkar | Levixus | Levixus the Soul Caller | The Book of the Dead | eredar | 39.6,71.3 |
| terokkar | Lisaile Fireweaver | The Firewing Liaison | slain | bloodelfcaster | 67.8,53.3 |
| terokkar | Stonegazer | A Cure for Zahlia | Stonegazer's Blood | basilisk | 62.8,27.7 |
| terokkar | Teribus the Cursed | Evil Draws Near | slain | frostwyrm | 46.9,70.5 |
| terokkar | Torgos | Torgos! | Tail Feather of Torgos | windroc | 26.9,57.8 |
| nagrand | Mogor | The Ring of Blood: The Final Challenge | slain | rareogresage | 43,21 |
| nagrand | Watoosun's Polluted Essence | The Spirit Polluted | slain | waterelemental | 33.0,50.9 |
| nagrand | Gutripper | Windroc Mastery | Eye of Gutripper | windroc | 31.0,31.0 |
| nagrand | Bach'lor | Talbuk Mastery | Hoof of Bach'lor | talbuk | 26.1,53.1 |
| nagrand | Banthar | Clefthoof Mastery | Horn of Banthar | clefthoof | 41.4,61.6 |
| nagrand | Tusker | The Ultimate Bloodsport | Heart of Tusker | elekk | 44.2,65.2 |
| nagrand | Giselda the Crone | Wanted: Giselda the Crone | slain | pactwarlock | 71.2,82.4 |
| nagrand | Mo'arg Master Planner | The Master Planner | The Master Planner's Blueprints | moarg | 23.6,34.6 |
| nagrand | Ortor of Murkblood | Ortor My Old Friend... | slain | brokenseer | 30.8,42.4 |
| nagrand | Gava'xi | Gava'xi | slain | ethereal | 41.5,71.4 |
| bladesedge | Baelmon the Hound-Master | The Hound-Master | slain | eredar | 63.0,60.4 |
| bladesedge | Grimnok Battleborn | Grimnok and Korgaah, I Am For You! | slain | rareogre | 45.4,80.4 |
| bladesedge | Korgaah | Grimnok and Korgaah, I Am For You! | slain | rareogre | 43.4,47.0 |
| bladesedge | Mugdorg | The Trappings of a Vindicator | Vindicator Vuuleen's Shield | rareogresage | 42.7,59.7 |
| bladesedge | Droggam | The Trappings of a Vindicator | Vindicator Vuuleen's Blade | rareogresage | 38.3,52.4 |
| bladesedge | Gorr'Dim | Gorr'Dim, Your Time Has Come... | slain | rareogresage | 38.9,48.7 |
| bladesedge | Dorgok | A Date with Dorgok | slain | rareogresage | 55.1,24.0 |
| bladesedge | Fingrom | Massacre at Gruul's Lair | slain | rareogresage | 66.7,20.1 |
| bladesedge | Gnosh Brognat | Since Time Forgotten... | slain | ogre | 57.1,54.5 |
| bladesedge | Stronglimb Deeproot | Felling an Ancient Tree | Stronglimb Deeproot's Trunk | treantcaster | 37.5,79.0 |
| bladesedge | Dreadwing | Slay the Brood Mother | slain | netherdrake | 65.4,78.1 |
| bladesedge | Maxnar the Ashmaw | Maxnar Must Die! | slain | drakonidcaster | 33.9,35.3 |
| bladesedge | Rema | The Den Mother | slain | worg | 51.6,75.0 |
| bladesedge | Vekh | Understanding the Mok'Nathal | slain | arakkoamage | 70.1,72.2 |
| netherstorm | Arcane Annihilator | Wanted: Annihilator Servo! | Annihilator Servo | arcaneguard | 48.5,82.8 |
| netherstorm | Warp-Raider Nesaad | Warp-Raider Nesaad | slain | ethereal | 28.3,79.6 |
| netherstorm | Captain Arathyn | Manaforge B'naar | B'naar Personnel Roster | bloodelf | 27.3,65.2 |
| netherstorm | Pentatharon | Consortium Crystal Collection | Arklon Crystal Artifact | dreadlord | 42.5,72.8 |
| netherstorm | Ar'kelos | Ar'kelos the Guardian | slain | arcaneguard | 58.1,86.4 |
| netherstorm | Battle-Mage Dathric | Battle-Mage Dathric | slain | doane | 60.4,88.0 |
| netherstorm | Spellbinder Maryana | The Sigil of Krasus | Sigil of Krasus | bloodelfcaster | 51.3,81.2 |
| netherstorm | Summoner Kanthin | Summoner Kanthin's Prize | Stone of Glacius | bloodelfcaster | 57.4,67.4 |
| netherstorm | Doomclaw | Declawing Doomclaw | Doomclaw's Hand | moarg | 50.7,57.2 |
| netherstorm | Spellreaver Marathelle | Unlocking the Compendium | Heliotrope Oculus | bloodelfcaster | 55.8,76.9 |
| netherstorm | Culuthas | Full Triangle | Ata'mal Crystal | dreadlord | 53.5,21.5 |
| netherstorm | Cragskaar | Hitting the Motherlode | Farahlite Core | colossus | 47.6,21.2 |
| netherstorm | Scrapped Fel Reaver | It's a Fel Reaver, But with Heart | Heart of the Fel Reaver | felreaver | 26.5,78.7 |
| netherstorm | Dr. Boom | Dr. Boom! | slain | hobgoblin | 35.0,59.6 |
| netherstorm | Rhonsus | Master Smith Rhonsus | slain | scarletminer | 60.7,85.0 |
| netherstorm | Nexus-King Salhadaar | Nexus-King Salhadaar | slain | etherealcaster | 53.6,42.4 |
| netherstorm | Overseer Azarad | Shutting Down Manaforge Ara | Ara Access Crystal | felguard | 26.7,36.7 |
| netherstorm | Captain Zovax | The Ethereum | slain | ethereal | 57.1,35.7 |
| netherstorm | Markaru | When Nature Goes Too Far | Hulking Hydra Heart | hydra | 44.6,28.4 |
| netherstorm | Forgemaster Morug | A Gift for Voren'thal | First Half of Socrethar's Stone | moarg | 36.1,26.4 |
| netherstorm | Silroth | Socrethar's Shadow | Second Half of Socrethar's Stone | terrorfiend | 40.9,19.5 |
| netherstorm | Overmaster Grindgarr | Dealing with the Overmaster | slain | doomguard | 26.8,35.8 |
| netherstorm | Tyrantus | Overseeing and You: Making the Right Choices | Hardened Hide of Tyrantus | trex | 46.4,10.9 |
| shadowmoon | Arvoar the Rapacious | A Job Unfinished... | Partially Digested Hand | rockflayer | 74.2,86.4 |
| shadowmoon | Prophetess Cavrylin | Blast the Infernals! | slain | shivarra | 22.6,40.1 |
| shadowmoon | Uvuros | Wanted: Uvuros, Scourge of Shadowmoon | Uvuros's Fiery Mane | corehound | 54.8,49.4 |
| shadowmoon | Netharel | Varedis Must Be Stopped | slain | demonhunter | 69.0,52.4 |
| shadowmoon | Theras | Varedis Must Be Stopped | slain | demonhunter | 72.4,48.4 |
| shadowmoon | Alandien | Varedis Must Be Stopped | slain | demonhunter | 69.6,54.1 |
| shadowmoon | Varedis | Varedis Must Be Stopped | slain | demonhunter | 72.2,53.7 |
| shadowmoon | Painmistress Gabrissa | Demonic Crystal Prisons | Crystalline Key | succubus | 28.3,47.6 |
| shadowmoon | Ruul the Darkener | The Cipher of Damnation - Borak's Charge | Third Fragment of the Cipher of Damnation | bloodelf | 57.3,50.7 |
| shadowmoon | Felspine the Greater | The Main Course! | Felspine's Hide | sailback | 56.1,44.3 |
| shadowmoon | Lakaan | The Ashtongue Corruptors | Lakaan's Medallion Fragment | broken | 49.9,23.0 |
| shadowmoon | Eykenen | The Ashtongue Corruptors | Eykenen's Medallion Fragment | brokenseer | 51.2,52.8 |
| shadowmoon | Uylaru | The Ashtongue Corruptors | Uylaru's Medallion Fragment | brokenseer | 48.4,40.6 |
| shadowmoon | Overseer Ripsaw | Illidari-Bane Shard | Illidari-Bane Shard | moarg | 23.2,35.1 |
| shadowmoon | Morgroron | Capture the Weapons | Morgroron's Glaive | terrorfiend | 23.3,38.0 |
| shadowmoon | Makazradon | Capture the Weapons | Makazradon's Glaive | terrorfiend | 22.7,35.3 |
| shadowmoon | Oronu the Elder | Oronu the Elder | Orders From Akama | brokenseer | 57.2,32.9 |
| shadowmoon | Vhel'kur | Divination: Gorefiend's Armor | Gorefiend's Armor | drake | 67.0,87.1 |
| shadowmoon | Zandras | Proof of Allegiance | slain | satyr | 58.0,49.1 |
| shadowmoon | Lothros | Against the Illidari | slain | dreadlord | 28.3,50.0 |
| shadowmoon | Val'zareq the Conqueror | The Journal of Val'zareq: Portends of War | The Journal of Val'zareq | bloodelf | 51.6,64.9 |
| shadowmoon | Shadowlord Deathwail | The Ata'mal Terrace | Heart of Fury | felorccaster | 72.3,34.8 |
| shadowmoon | Corok the Mighty | Blood Elf + Giant = ??? | slain | colossus | 52.9,69.6 |
| shadowmoon | Chancellor Bloodleaf | When Worlds Collide... | Illidan's Command | bloodelfcaster | 53.0,69.5 |
| shadowmoon | Asghar | Asghar's Totem | Sketh'lon War Totem | arakkoamage | 39.6,29.3 |
| shadowmoon | Smith Gorlunk | Entry Into the Citadel | Primed Key Mold | felorc | 67.6,36.2 |
| shadowmoon | Warbringer Razuun | Bring Down the Warbringer! | Razuun's Orders | eredar | 39.0,46.9 |
| shadowmoon | Barash the Den Mother | A Job Unfinished... | slain | rockflayer | 70.5,84.4 |
| shadowmoon | Crazed Murkblood Foreman | Crazed and Confused | slain | broken | 72.6,89.7 |
| borean | Gamel the Cruel | Gamel the Cruel | slain | kvaldir | 46.4,78.2 |
| borean | Curator Insivius | A Visit to the Curator | slain | wyrmkin | 50.2,32.5 |
| borean | "Lunchbox" | Ned, Lord of Rhinos... | slain | rhino | 48.2,40.1 |
| borean | Rocknar | Just a Few More Things... | A Handful of Rocknar's Grit | iceelemental | 81.5,42.5 |
| borean | Gammothra the Tormentor | Gammothra the Tormentor | Head of Gammothra | magnataur | 46.0,62.0 |
| borean | Kaw the Mammoth Destroyer | Kaw the Mammoth Destroyer | Kaw's War Halberd | tauren | 53.6,24.5 |
| borean | Karen "I Don't Caribou" the Culler | The Culler Cometh | slain | deathstalker | 57.2,56.4 |
| borean | Harold Lane | The Assassination of Harold Lane | slain | durnholde | 49.9,41.5 |
| borean | Vanthryn the Merciless | Breaking Through | slain | bloodelf | 85.6,27.5 |
| borean | Luthion the Vile | Breaking Through | slain | bloodelf | 88.0,29.0 |
| borean | Warbringer Goredrak | The Cell | Energy Core | scalebane | 24.1,29.6 |
| borean | General Cerulean | The Cell | Prison Casing | talonwing | 27.3,20.4 |
| borean | Inquisitor Caleras | Cracking the Code | Azure Codex | doane | 32.7,27.8 |
| borean | Claximus | Surrender... Not! | Claw of Claximus | makrura | 37.5,27.5 |
| borean | Keymaster Urmgrgl | Keymaster Urmgrgl | Urmgrgl's Key | murloc | 39.2,22.6 |
| borean | Aspatha the Broodmother | Pollen from the Source | Bloodspore Moth Pollen | moth | 48.6,58.9 |
| borean | Simmer | Boiling Point | slain | golemling | 51.0,15.3 |
| borean | Churn | Boiling Point | slain | waterelemental | 45.9,13.1 |
| borean | Kaganishu | Kaganishu | Kaganishu's Fetish | snobold | 56.2,12.8 |
| howlingfjord | Binder Murdis | The Rune of Command | slain | irondwarf | 71.8,24.6 |
| howlingfjord | Thorvald | A Tailor-Made Formula | Dragonflayer Patriarch's Blood | vrykul | 46.8,68.1 |
| howlingfjord | Fengir the Disgraced | A Return to Resting | slain | vrykul | 57.6,77.8 |
| howlingfjord | Windan of the Kvaldir | A Return to Resting | slain | kvaldir | 61.9,80.0 |
| howlingfjord | Rodin the Reckless | A Return to Resting | slain | vrykulseer | 59.3,76.9 |
| howlingfjord | Isuldof Iceheart | A Return to Resting | slain | vrykul | 59.7,79.4 |
| howlingfjord | Megalith | Demolishing Megalith | slain | giant | 66.5,9.5 |
| howlingfjord | Keeper Witherleaf | Keeper Witherleaf | slain | celebras | 53.8,18.0 |
| howlingfjord | Harpoon Master Yavus | Harpoon Master Yavus | slain | vrykul | 65.1,56.6 |
| howlingfjord | Shatterhorn | The Yeti Next Door | slain | rareyetiram | 60.5,11.9 |
| howlingfjord | Skeld Drakeson | Root Causes | slain | vrykul | 41.5,52.3 |
| howlingfjord | Captain Olster | Landing the Killing Blow | slain | durnholde | 81.5,43.4 |
| howlingfjord | Cyclothar | Seeds of the Blacksouled Keepers | slain | airelemental | 48.8,12.1 |
| howlingfjord | Bjomolf | Brother Betrayers | slain | worg | 27.6,21.1 |
| howlingfjord | Varg | Brother Betrayers | slain | worg | 34.0,28.9 |
| howlingfjord | Talonshrike | Eyes of the Eagle | Eyes of the Eagle | eagle | 41.3,35.9 |
| howlingfjord | Garwal | Alpha Worg | slain | worg | 28.3,9.2 |
| howlingfjord | Glacion | The Frost Wyrm and its Master | slain | frostwyrm | 35.7,7.8 |
| howlingfjord | Wyrmcaller Vile | The Frost Wyrm and its Master | Wyrmcaller's Horn | vargul | 36.4,7.2 |
| howlingfjord | Hozzer | The Jig is Up | Jonah Sterling's Spyglass | bear | 33.0,78.5 |
| howlingfjord | Big Roy | Swabbin' Soap | Big Roy's Blubber | seal | 31.1,79.0 |
| howlingfjord | Necro Overlord Mezhen | Necro Overlord Mezhen | slain | doane | 38.8,13.1 |
| howlingfjord | Squeeg Idolhunter | Leader of the Deranged | slain | guarddwarf | 32.0,34.6 |
| howlingfjord | Queen Angerboda | The Slumbering King | slain | rarevrykulqueen | 40.9,6.5 |
| dragonblight | Arcanimus | End Arcanimus | slain | arcaneelemental | 20.0,59.6 |
| dragonblight | High Cultist Zangus | The High Cultist | slain | orccaster | 28.9,49.7 |
| dragonblight | Dahlia Suntouch | Through Fields of Flame | slain | banshee | 47.6,49.0 |
| dragonblight | Torturer LeCraft | Torture the Torturer | slain | crusader | 69.8,72.0 |
| dragonblight | Blacksmith Goodman | Materiel Plunder | Scarlet Onslaught Weapon | scarletpeasant | 70.6,70.5 |
| dragonblight | Bishop Street | Without a Prayer | Bishop Street's Prayer Book | inquisitor | 69.2,76.7 |
| dragonblight | Alystros the Verdant Keeper | The Plume of Alystros | The Plume of Alystros | drake | 64.5,78.8 |
| dragonblight | High Shaman Bloodpaw | Wanted: High Shaman Bloodpaw | slain | wolvar | 90.7,72.9 |
| dragonblight | Icefist | Canyon Chase | slain | magnataur | 42.4,39.6 |
| dragonblight | Chilltusk | Canyon Chase | slain | magnataur | 72.5,29.2 |
| dragonblight | Bonesunder | One of a Kind | Emblazoned Battle Horn | magnataur | 51.3,59.6 |
| dragonblight | Bloodfeast | Mighty Magnataur | slain | magnataur | 66.3,70.8 |
| dragonblight | Drakegore | Mighty Magnataur | slain | magnataur | 67.6,38.5 |
| dragonblight | Iceshatter | Mighty Magnataur | slain | magnataur | 66.2,51.4 |
| dragonblight | Gigantaur | Wanted: Gigantaur | slain | magnataur | 47.2,58.0 |
| dragonblight | Captain Emmy Malin | A Letter for Home | Captain Malin's Letter | shadowmage | 26.3,64.9 |
| dragonblight | Anok'ra the Manipulator | Chains of the Anub'ar | Anok'ra's Key Fragment | nerubian | 24.9,43.9 |
| dragonblight | Tivax the Breaker | Chains of the Anub'ar | Tivax's Key Fragment | nerubian | 26.8,39.1 |
| dragonblight | Sinok the Shadowrager | Chains of the Anub'ar | Sinok's Key Fragment | nerubian | 25.7,44.2 |
| dragonblight | Necrolord Horus | Breaking Off A Piece | slain | doane | 86.7,52.9 |
| dragonblight | Necrolord X'avius | Breaking Off A Piece | slain | doane | 84.3,51.0 |
| dragonblight | Necrolord Amarion | The Noble's Crypt | slain | doane | 78.6,52.4 |
| dragonblight | Lieutenant Ta'zinni | A Letter for Home | Lieutenant Ta'zinni's Letter | trollhexer | 31.4,72.0 |
| dragonblight | Onslaught Commander Iustus | Wanted: Onslaught Commander Iustus | slain | crusader | 87.4,38.1 |
| dragonblight | Dreadtalon | Wanted: Dreadtalon | slain | vulture | 46.3,43.0 |
| dragonblight | Rothin the Decaying | Neltharion's Flame | slain | doane | 31.4,31.0 |
| dragonblight | Kreug Oathbreaker | Wanted: Kreug Oathbreaker | slain | fleshgiant | 90.1,52.8 |
| dragonblight | Goramosh | Prevent the Accord | The Scales of Goramosh | scalebane | 19.5,58.1 |
| dragonblight | Wind Trader Mu'fah | Prevent the Accord | Wind Trader Mu'fah's Remains | etherealcaster | 18.4,58.9 |
| dragonblight | Rattlebore | Really Big Worm | slain | jormungar | 50.6,18.0 |
| dragonblight | Sarathstra | Sarathstra, Scourge of the North | Sarathstra's Frozen Heart | frostwyrm | 51.1,32.8 |
| grizzly | Drak'aguul | Drak'aguul's Mallet | Drakil'jin Mallet | drakkari | 72.6,29.8 |
| grizzly | Rune-Smith Durar | We Have the Power | Durar's Power Cell | irondwarf | 74.9,56.9 |
| grizzly | Rune-Smith Kathorn | We Have the Power | Kathorn's Power Cell | irondwarf | 76.8,59.3 |
| grizzly | Grumbald One-Eye | Deciphering the Journal | Spiritsbreath | furbolg | 66.6,58.8 |
| grizzly | Sergeant Bonesnap | Test of Mettle | slain | orc | 21.9,29.8 |
| grizzly | Captain Brightwater | Crush Captain Brightwater! | slain | durnholde | 17.0,81.6 |
| grizzly | Captain Zorna | Down With Captain Zorna! | slain | orc | 13.4,80.3 |
| grizzly | Vladek | A Swift Response | slain | bandit | 36.2,67.8 |
| grizzly | Iron Thane Argrum | Into the Breach | slain | irondwarf | 70.2,12.9 |
| grizzly | Thane Torvald Eriksson | The Thane of Voldrune | slain | vrykul | 27.1,72.9 |
| grizzly | Iron Thane Furyhammer | The Iron Thane and His Anvil | slain | irondwarf | 76.4,63.7 |
| zuldrak | Prophet of Rhunok | My Prophet, My Enemy | Arctic Bear God Mojo | drakkari | 54.1,48.1 |
| zuldrak | Malas the Corrupter | Malas the Corrupter | Head of the Corrupter | nerubian | 61.0,78.0 |
| zuldrak | Darmuk | Zero Tolerance | slain | abomination | 29.7,51.4 |
| zuldrak | Warlord Zol'Maz | The Key of Warlord Zol'Maz | Key of Warlord Zol'Maz | drakkari | 66.2,32.8 |
| zuldrak | Ragemane | Wanted: Ragemane's Flipper | Ragemane's Flipper | seal | 38.6,84.4 |
| zuldrak | Algar the Chosen | The Storm King's Vengeance | slain | vargul | 28.1,47.2 |
| zuldrak | Prince Navarius | The Storm King's Vengeance | slain | bloodelfcaster | 32.5,63.8 |
| sholazar | Thalgran Blightbringer | Returned Sevenfold | slain | vargul | 66.7,44.1 |
| sholazar | Hailscorn | Reclamation | slain | frostwyrm | 70.0,34.0 |
| sholazar | Broodmother Slivina | Post-partum Aggression | slain | protodrake | 47.1,21.3 |
| sholazar | Bythius the Flesh-Shaper | Reclamation | slain | abomination | 69.7,38.1 |
| sholazar | Meatpie | Wipe That Grin Off His Face | slain | rareogrelord | 36.1,50.5 |
| sholazar | Foreman Swindlegrin | Wipe That Grin Off His Face | slain | shredder | 36.1,50.5 |
| sholazar | Farunn | Rhino Mastery: The Kill | Farunn's Horn | rhino | 48.3,44.8 |
| sholazar | Shango | Dreadsaber Mastery: Ready to Pounce | Shango's Pelt | tiger | 34.0,31.9 |
| sholazar | Pitch | It Could Be Anywhere! | Golden Engagement Ring | panther | 50.5,77.2 |
| sholazar | Venomtip | Make the Bad Snake Go Away | slain | serpent | 58.4,53.6 |
| sholazar | Urgreth of the Thousand Tombs | Reclamation | slain | fleshgiant | 70.1,37.2 |
| sholazar | Sapphire Hive Queen | The Sapphire Queen | Stinger of the Sapphire Queen | sapphirewasp | 57.2,79.2 |
| sholazar | Artruis the Heartless | A Hero's Burden | slain | kelthuzadd | 72.1,57.6 |
| stormpeaks | Athan | The Core's Keeper | Norgannon's Core | wargolem | 56.4,52.1 |
| stormpeaks | Duronn the Runewrought | Loken's Lackeys | slain | wargolem | 44.9,38.0 |
| stormpeaks | Halefnir the Windborn | Loken's Lackeys | slain | stormrevenant | 48.7,45.6 |
| stormpeaks | Eisenfaust | Loken's Lackeys | slain | irongiant | 55.3,43.3 |
| stormpeaks | Valduran the Stormborn | Valduran the Stormborn | slain | irondwarf | 24.3,52.2 |
| stormpeaks | Garhal | Examples to be Made | slain | vrykul | 45.4,69.1 |
| stormpeaks | Gimorak | There's Always Time for Revenge | slain | worg | 49.0,46.6 |
| stormpeaks | Archivist Mechaton | Aid from the Explorers' League | Norgannon's Shell | mechagnome | 37.5,46.5 |
| stormpeaks | Overseer Syra | The Crone's Bargain | Runes of the Yrkvinn | rarevrykulqueen | 45.2,71.0 |
| stormpeaks | Sirana Iceshriek | Sirana Iceshriek | slain | harpy | 24.1,66.7 |
| stormpeaks | Jormuttar | Jormuttar is Soo Fat... | slain | jormungar | 54.7,60.8 |
| stormpeaks | The Iron Watcher | Fervor of the Frostborn | slain | irongiant | 53.6,37.9 |
| stormpeaks | Tracker Thulin | Sniffing Out the Perpetrator | Brann's Communicator | ironrunner | 48.6,60.8 |
| icecrown | Thane Illskar | Revenge for the Vargul | slain | vrykulseer | 32.8,38.2 |
| icecrown | Overseer Jhaeqon | Chain of Command | slain | cultadherent | 54.7,32.6 |
| icecrown | Overseer Savryn | Chain of Command | slain | cultadherent | 49.4,31.2 |
| icecrown | Overseer Faedris | Chain of Command | slain | bloodelfcaster | 53.9,46.8 |
| icecrown | Overseer Veraj | Chain of Command | slain | cultadherent | 53.7,29.2 |
| icecrown | Captain Hartford | In Strict Confidence | slain | scarletmedic | 7.0,41.9 |
| icecrown | Archbishop Landgren | Second Chances | slain | inquisitor | 9.5,47.3 |
| icecrown | Foreman Thaldrin | Reading the Bones | Vrykul Bones | vargul | 55.1,59.4 |
| icecrown | Apprentice Osterkilgr | Deep in the Bowels of The Underhalls | slain | vargul | 34.2,36.6 |
| icecrown | Coprous the Defiled | Coprous the Defiled | slain | abomination | 60.8,62.2 |
| icecrown | Thane Ufrang the Mighty | Shadow Vault Decree | slain | vrykul | 40.1,23.9 |
| icecrown | Chillmaw | Threat From Above | slain | frostwyrm | 44.1,33.8 |
| icecrown | Baelok | The Rider of Blood | slain | deathknight | 59.1,70.7 |
| icecrown | Rokir | The Rider of the Unholy | slain | deathknight | 56.1,80.4 |
| icecrown | Sapph | The Rider of Frost | slain | deathknight | 60.9,68.7 |
| icecrown | Orbaz Bloodbane | The Fate of Bloodbane | slain | deathknight | 54.4,86.1 |
| icecrown | Instructor Hroegar | Get the Key | Key to Vaelen's Chains | vrykul | 36.9,23.4 |
| icecrown | Underking Talonox | The Air Stands Still | slain | crusher | 76.7,53.7 |
| icecrown | High Priest Yath'amon | The Air Stands Still | slain | nerubian | 80.1,61.2 |
| icecrown | Salranax the Flesh Render | The Air Stands Still | slain | vargul | 77.3,61.9 |
| icecrown | Morbidus | The Flesh Giant Champion | slain | fleshgiant | 29.7,61.5 |
| enclave | Mayor Quimby | Nowhere To Run And Nowhere To Hide | New Avalon Registry | silverlaine | 52.2,71.2 |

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
| felwood | Irontree Wanderer | an ordinary mob, not one of a kind |
| canyons | Fledgling Chimaera | an ordinary mob, not one of a kind |
| canyons | Young Chimaera | an ordinary mob, not one of a kind |
| blastedlands | Servant of Allistarj | several of them, freed from stones, not one of a kind |
| blastedlands | Servant of Sevine | several of them, freed from stones, not one of a kind |
| silithus | Whirling Invader | an ordinary mob, not one of a kind |
| cove | Maws | a shark called up out at sea, where nobody can walk |
| hellfire | Doom Lord Kazzak | a world boss, no quest sends you after him |
| hellfire | Subjugator Yalqiz | her quest was never put in the game |
| netherstorm | Mutated Farahlon Lasher | an ordinary lasher that your own experiment changes |
| borean | Great Reef Shark | an ordinary beast, one of many |
| borean | Elder Kesuk | a spirit you guide home, no enemy |
| borean | Elder Sagani | a spirit you guide home, no enemy |
| borean | Elder Takret | a spirit you guide home, no enemy |
| borean | Imprisoned Beryl Sorcerer | a captive you question, not one you fight |
| howlingfjord | Giant Tidecrawler | an ordinary beast, one of many |
| grizzly | Subterranean Thresher | an ordinary beast, one of many |
| grizzly | Prospector Gann | a captive you set free |
| grizzly | Prospector Torgan | a captive you set free |
| grizzly | Prospector Varana | a captive you set free |
| crystalsong | Crown Sprayer | one of many in a holiday's quest |
| zuldrak | Burr | a friend you go to find |
| zuldrak | Crusader Dargath | a friend you go to find |
| icecrown | "Patches" | he takes your side |
| enclave | Lady Eonys | a prisoner in chains, killed on orders |
| enclave | Iggy Darktusk | a prisoner in chains, killed on orders |
| enclave | Kug Ironjaw | a prisoner in chains, killed on orders |
| enclave | Antoine Brack | a prisoner in chains, killed on orders |
| enclave | Valok the Righteous | a prisoner in chains, killed on orders |
| enclave | Goby Blastenheimer | a prisoner in chains, killed on orders |
| enclave | Donovan Pulfrost | a prisoner in chains, killed on orders |
| enclave | Yazmina Oakenthorn | a prisoner in chains, killed on orders |
| enclave | Ellen Stanbridge | a prisoner in chains, killed on orders |
| enclave | Malar Bravehorn | a prisoner in chains, killed on orders |
