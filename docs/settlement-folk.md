# Who lives in each settlement

Steve, 2026-12-24: "Have NPCs in settlements to match population of that zone. E.g. in astranaar it should be all night elves".
The code is `PEOPLES` in `src/engine/peoples.ts`; `maps.test.ts` checks every settlement against it.

**Counted from** WoW's own spawns (cmangos classic-db; wotlk-db for Northrend and Outland): the humanoids standing within about
110 yards of the town's inn or flight master, their race read from their model's size and gender, goblins and trolls told
from humans by name. The counts are therefore close, not exact.

| Zone (code) | WoW's town | Counted there |
|---|---|---|
| plains | Goldshire | 28 human |
| haunted | Darkshire | 41 human |
| westfall | Sentinel Hill | 9 human |
| redridge | Lakeshire | 29 human, 3 dwarf |
| dunmorogh | Kharanos | 30 dwarf, 4 gnome |
| lochmodan | Thelsamar | 32 dwarf |
| wetlands | Menethil Harbor | 23 dwarf, 12 human, 1 gnome |
| arathi | Refuge Pointe | 33 human, 5 dwarf |
| hillsbrad | Southshore | 43 human, 1 dwarf |
| plague, alterac | Chillwind Camp (Alterac has no town of its own) | 10 human, 2 gnome, 1 dwarf |
| hinterlands | Aerie Peak | 9 dwarf |
| silverpine | The Sepulcher | 21 undead, 1 tauren |
| tirisfal | Brill | 38 undead |
| epl | Light's Hope Chapel Chapel | 37 human, 7 dwarf, one each of others |
| badlands | Kargath | 16 orc, 3 troll, 2 tauren, 2 undead |
| searinggorge | Thorium Point | dwarves |
| peaks | Morgan's Vigil | 4 human, 2 dwarf, 1 gnome, 1 night elf |
| swamp | Stonard | 35 orc |
| blastedlands | Nethergarde Keep | 23 human, 3 gnome, 1 dwarf |
| deadwind | none in WoW | human, assumed |
| jungle | Booty Bay | about 70 goblin, a few human |
| teldrassil | Dolanaar | 36 night elf |
| darkshore | Auberdine | 19 night elf, 2 dwarf, 1 gnome |
| moonwood | Astranaar | 13 night elf, no one else |
| canyons | Sun Rock Retreat | 9 orc, 2 tauren |
| barrens | The Crossroads | 20 orc, 4 troll, 4 tauren, 1 undead |
| durotar | Razor Hill | 38 orc, 1 troll |
| mulgore | Bloodhoof Village | 21 tauren, 1 troll |
| thousandneedles | Freewind Post | 25 tauren, 1 orc |
| desolace | Nijel's Point | 9 human, 2 night elf, 1 dwarf |
| forest | Camp Mojache | 19 tauren, 2 orc |
| dustwallow | Theramore | 30 human, 2 dwarf |
| desert | Gadgetzan | about 50 goblin |
| crater | Marshal's Refuge | mixed: human, goblin, dwarf, gnome |
| silithus | Cenarion Hold | 26 night elf, 4 tauren, 2 dwarf |
| cove | Talrendis Point | 4 night elf, 1 tauren |
| felwood | Emerald Sanctuary | 5 night elf, 2 tauren |
| snow | Everlook | about 40 goblin |
| moonglade | Nighthaven | 11 night elf, 7 tauren |
| borean | Valiance Keep | 62 human, 10 dwarf, 3 gnome |
| howlingfjord | Valgarde | about 40 human, a few others |
| dragonblight | Wintergarde Keep | 20 human, 8 night elf, 3 dwarf, 3 gnome |
| grizzly | Amberpine Lodge | 37 human |
| zuldrak | The Argent Stand | 27 human, a few others |
| sholazar | Nesingwary Base Camp | 16 dwarf, 5 human, 2 gnome |
| stormpeaks | K3 | goblins |
| icecrown | The Argent Vanguard | human, high elf and dwarf crusaders (the shares are a judgement: one model stands for several) |
| crystalsong | Dalaran | 130 human, 85 high elf, 24 gnome, 13 dwarf |
| wintergrasp | the Alliance's camp | one or two of each |
| hellfire | Honor Hold | 53 human, 6 dwarf |
| zangarmarsh | Cenarion Refuge | 14 tauren, 8 night elf, 1 draenei |
| terokkar | Allerian Stronghold | 28 human, 10 high elf, 2 night elf |
| nagrand | Telaar | 7 Broken on watch, 3 draenei |
| bladesedge | Sylvanaar | 12 night elf, 2 dwarf |
| netherstorm | Area 52 | about 60 goblin |
| shadowmoon | Wildhammer Stronghold | 41 dwarf |
| eversong | Falconwing Square | all Blood Elf (from the zone's census, not a count by yards; so are the next three) |
| ghostlands | Tranquillien | Blood Elf, a few Forsaken |
| azuremyst | Azure Watch | all Draenei |
| bloodmyst | Blood Watch | all Draenei |
| enclave | Death's Breach | Knights of the Ebon Blade: human, night elf, orc, blood elf and Forsaken Death Knights, in the armour and with the runeblades players wake with |

One person in a crowd is left out where a settlement of ours, eight to twelve people, would make them a tenth of the town.
The gate guards are the people the town has most of; the flight master is WoW's own there (`docs/flight-masters.md`). A troll town's guards are orcs; night elf towns'
are sentinels. Stormwind and the dungeons' camps keep their mix.

## The figures

`folk_<outfit>_<people>`, from `scripts/blender/race.py` (the figure) and `townsfolk.py` (the clothes). Each set beside the
picture of the same name on warcraft.wiki.gg (the pictures aren't kept here: they're Blizzard's). Ours are stockier and
rounder, as everyone in the game is, and wear our own medieval clothes, not WoW's.

| People | Pictures | What makes them | Verdict |
|---|---|---|---|
| Goblin, men | Innkeeper Skindle, Innkeeper Fizzgrimble, Gadgetzan Bruiser, Booty Bay Bruiser and 6 more | hooked nose, long ears held out, topknot, short | matches |
| Goblin, women | Innkeeper Vizzie, Meeda, Evie Whirlbrew, Gogo and 6 more | softer face, topknot, earrings | matches |
| Draenei, men | Caregiver Breel, Exarch Menelaous, Anchorite Barada | brow plate, chin feelers, hooves, tail | matches; WoW's are far broader in the chest |
| Draenei, women | Caregiver Isel, Caregiver Chellan, Hama, Furgu | swept-back horns, feelers by the ears, hooves | matches |
| Broken | Telaari Watcher, Trader Narasu, Arechron | hunched, bare chest, face feelers (the Broken mob) | matches |
| High elf | Aeman Brightsong, Theine Brightsong, Ros'eleth, Captain Auric Sunchaser and 9 more | long upswept ears, long straight fair hair, green | matches |
| Orc | Innkeeper Grosk, Zargh, Kargath Grunt, Razor Hill Grunt | tusks, topknot (the playable race's figure) | matches; guards wear mail, not a grunt's spiked shoulders |
| Troll | Sen'jin Watcher, Lar Prowltusk, Tai'jin | tusks, long nose and ears, red crest | matches |
| Tauren (Tauren) | Innkeeper Kauth, Innkeeper Boorand Plainswind, Bluffwatcher | horns, muzzle, nose ring, braids | matches; one brown coat, where WoW's vary |
| Undead (Forsaken) | Innkeeper Renee, Innkeeper Bates, Deathguard Dillinger | grey skin, pale lit eyes, dark purple | matches; no bare bone at the elbows |

Not used, though found: the pictures for Goblin (an icon), Vereesa Windrunner (a film still), High elf (a mounted archmage),
Elementalist Sharvak (no draenei).

## The Horde's towns

Who a Horde character finds in the 34 towns that are its own (`PACT_PEOPLES`): the race WoW's town is known for. Forsaken at Tarren Mill, the
Bulwark, Vengeance Landing and in Duskwood; trolls at Revantusk and Zabra'jin; oxkin and trolls at Shadowprey; orcs, with a few of their allies,
everywhere else. These are from WoW's pictures and town pages, not counted from spawns as the table above is.
