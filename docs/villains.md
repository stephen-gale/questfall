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
