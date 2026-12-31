# Bringing in new content: an expansion, a zone, a dungeon, a city

Steve, 2026-12-28: "Ensure the project rules cover all the things we've caught over the weeks, so if we introduce a new expansion later we don't remake all the same mistakes again. Ensure reviews would be as thorough as they are now."

Read this before planning any new place, mob or gear, and before any review. It says what has gone wrong, what stops it now, and what "done" means. How each thing is built is in the docs it points to and in `CLAUDE.md`.
**Dungeons here always means dungeons and raids.** Whatever is asked of zones is asked of dungeons and cities in the same piece of work, and the report says what was found in each.

## The rules everything else comes from

1. **Start from WoW's list, never from ours.** Every big miss came from checking what we had built: that can only find faults in it, never what isn't there.
2. **No census, no build.** Everything WoW has of the kind is listed, pictured and tabled first. Nothing is made up to fill a gap; what we can't find a source for is said to Steve, not guessed.
3. **A name in a list isn't a check, a picture is.** WoW's own model of each thing turned right round, eight views, large (`scripts/wow-look/README.md`: how anything made after WoW is looked at, Steve 2026-12-30), set beside ours **as it looks in the game**, in that zone's light. No thumbnails, no renders alone, no judging from words.
4. **What has no name is missed.** Bridges, docks, lifts, small camps and signposts are on no list of places, so they have reviews of their own.
5. **Old things get every new review too.** Stormwind was the first city built, and was the last one anyone looked at properly.
6. **Whatever is left out is written down with its reason**, where a test can see it.
7. **Steve shouldn't need to spot check.** If he finds one, it's a hole in the review, not one thing to fix: see the last section.

## The reviews

`docs/reviews.csv` has a row for every zone, dungeon and city, and a column for each review below: the day it was done, `?` where it's still owed, `-` where there's nothing to review. `src/ui/reviews.test.ts` fails if a place has no row, or if one added after 2026-12-28 owes anything, **so a new place can't go live with a review skipped**.
Write a date only when that place itself was looked at in that way, on that day, and what it found was put right. A place changed enough to look different is reviewed again.

| Column | What is asked | Where the answer is kept |
|---|---|---|
| `map` | Is its outline and layout WoW's? Ours laid beside WoW's own map: edges, water, roads, where each settlement and subzone lies. A dungeon's outline is traced, floor by floor, its inner walls and the order you walk its rooms checked too, and its bosses and mobs stood where WoW's spawn tables have them (`spots.py`). | `docs/zone-maps.md`, `scripts/wow-maps/` |
| `places` | Is every place WoW names there built, part of something built, or left out for a written reason? | `scripts/wow-maps/places.txt`, `census.test.ts`, `docs/landmark-census.md` |
| `nameless` | Is everything with no name there: bridges, docks, ships, lifts, mines, signposts, graveyards, statues, gates, dungeon entrances? | `docs/bridges.md`, `docs/docks.md`, `docs/wayside.md` |
| `mobs` | Is every group WoW spawns there, on its own spot, of the right kinds, under WoW's names? And is nothing there that WoW doesn't have? The small groups by the road matter as much as the crowds. | `scripts/wow-maps/groups.txt` (dungeons: `crowds.txt`), `groups.test.ts`, `src/ui/localNames.ts` |
| `looks` | Has every kind of mob there been set beside a large picture of **that place's own mob of that name**, its parts written down first and each then found on ours? A body borrowed from another mob counts as a new build until it has been. | `scripts/wow-maps/looks.txt` (`~`: still owed), `src/ui/looks.test.ts` |
| `villains` | Is every one-of-a-kind enemy WoW's quests send you after there, on his own spot, in his picture's looks, with his quest? | `docs/villains.md`, `scripts/villains/`, `villains.test.ts` |
| `rares` | Is every rare elite WoW has there in the game, in its picture's colours? | `docs/rares.md`, `scripts/rares/rares.txt`, `scripts/rares/census.txt` |
| `scenery` | Are the trees, rocks, grass, ground, water, sky, light and weather this place's own, against several pictures? | `docs/environment.md`, `docs/dungeon-rooms.md` |
| `pieces` | Is each landmark and set piece right beside at least two WoW pictures, seen in the game, with nothing the picture shows left off? A dungeon's rooms: beside a recorded run. | `docs/landmark-census.md`, `docs/dungeon-walkthroughs.md` |
| `town` | Has each settlement every building WoW places in it (`scripts/wow-maps/townbuildings.txt`), the one it's known by, its own people, the right flight master, and both sides' towns? A city: its districts, its leaders and well-known people (`docs/city-people.md`), and the one trainer's building each class has everywhere. | `docs/settlement-folk.md`, `docs/horde-towns.md`, `docs/capitals.md` |
| `bosses` | Is every boss WoW has there in the game, not only the last, each in his own place, in his picture's looks, with his own WoW moves and loot? | `scripts/wow-maps/dungeonbosses.txt`, `dungeonbosses.test.ts`, `docs/dungeon-bosses.md` |
| `rooms` | Is each boss's room made from pictures of the real one? | `docs/boss-rooms.md` |
| `sight` | Is the loading picture its best-known sight, one a player knows without the name, with nothing in the way? | `docs/vistas.md` |
| `critters` | Are WoW's own critters about, on its spots, or is it written down that it has none? | `docs/critters.md`, `scripts/critters/critters.txt` |

What was owed when the sheet was begun is in it as `?`. When a review is done for an old place, put its date in.

**A new kind of review** (Steve notices something none of these would have found) is a new column: a row in the table above, `?` for every place until it has been looked at, and all of them looked at, not only the place he named.

## What we got wrong, and what stops it now

### Finding what WoW has
| What happened | Why | Now |
|---|---|---|
| A mob WoW hasn't, the Skeletal Archer, stood in nine zones | It was older than the rule, and every census went from WoW's list to ours, never back to ask what of ours WoW hasn't | Every mob's name is looked up in WoW's own tables (`names.txt`, `mobNames.test.ts`) |
| About 200 real mobs stood in zones WoW doesn't have them in, and Moonglade had fights | Camps were filled out with a kind's "relatives", under a default name, and only what was missing was ever checked | Each zone's kinds are listed with the WoW creature each stands for (`zonekinds.txt`, `zoneKinds.test.ts`): check from ours to WoW's too |
| 254 of the class sets' weapons, shields, quivers and orbs were our own | WoW's sets have no weapons, and a rule that every set be whole had one made up for each | A set is its armour; what's held is a boss's own (`bossLoot.ts`) |
| Sentinel Hill had no tower | The census began from our own list of landmarks | From WoW's list to ours; every town has the building it's known by (`OWN`, `settlements.ts`) |
| The goblins' towns, and the Night Elves', dwarves' and draenei's, were medieval houses repainted round one building of their own (Steve: "How were these missed, and what else could be missing still?") | The review asked a town for the one building it's known by, so one was enough to pass. It was written down as "not caught yet" and never put to Steve | Every building WoW places in each town is in `townbuildings.txt`, there or with its reason (`townbuildings.test.ts`). **Whatever a review finds it can't catch is told to Steve in its report, not only noted in a doc** |
| Places counted as built that weren't | "Part of" another place was judged from its words: of 188 looked at, 31 lacked something | `Part = Whole` only once its picture shows nothing the whole lacks; borrowed models are in `borrowed.txt`, each looked at beside WoW's picture |
| Lists came back short | A long wiki page was cut off as it was read | Use the wiki's category pages, and check the count |
| Land where bridges should be; no docks, lifts, mines, signposts or graveyards | They have no names, or were marked as repeats | The `nameless` review. A repeat of a thing is still a thing to build |
| Up to 275 kinds of mob never matched, most of Outland's and Northrend's | The matcher skipped any name it didn't know, and anyone WoW marks as a person, without a word | `groups.py` and `crowds.py` stop at any creature with loot that no list knows; each is settled in `passed.txt`: which of ours it is, or why it's left out |
| Redridge's orcs by the road missing | The zone maker kept only each zone's biggest crowds | Every spawn group is in `groups.txt`: placed, or `-` with its reason |
| Grizzlies in Ashenvale that don't belong | Loose name matching, and spawns from over the border | Check each camp against the nearest real spawns |
| No rare elites in Outland's zones | Rares were done when there was only the old world, and nobody went back | The `rares` column, for every place |
| Ten of Northrend's rares missing, though its zones were ticked; 11 in dungeons, 14 in the old world | The list was read off zone pages, which leave out dungeons' and those WoW has since removed, and a zone was ticked for having some | WoW's whole list by name, spawns and all (`scripts/rares/census.txt`): each in, a boss, or why not, or `rares.test.ts` fails |
| Rares that were only recoloured, with no robe, hood, crown or weapon of their own; clothes hanging like barrels | They were passed on a sheet of small pictures, and a new coat was taken for enough. The step that lightens a model also wore away its small parts after the last look | Each beside its large picture **as the game draws it, after `slim.mjs`**; name what it wears and carries before saying a coat will do; if anything's missing, `rareparts.py` |
| Twenty-four settlements left out and fifty-two villages of two or three houses | `places.txt` took a word (`land`, `more`) or a name on a landmark for an answer; nobody counted the buildings | Count what WoW places there (AzerothCore's `vmaps`): `townbuildings.txt`, `villages.txt` and their tests |
| Two hundred lone buildings, camps, caves and islands | The reasons in `places.txt` (`more`, `small`, `isle`) were never held against what stands there, and a building with no name is on no list at all | A zone's buildings from WoW's own placements, less what stands in a town or landmark of ours: `outposts.txt`, held to its spots by `villages.test.ts` |
| Forty-seven landmarks in the wrong part of their zone, Wintergrasp's towers among them | Held to a % that was itself wrong | `areas.py`: WoW's own land says whose each place is |
| Dungeons skipped, again and again | Reviews were asked of "zones" | One sheet for all; the report covers each |

### Looking right
| What happened | Why | Now |
|---|---|---|
| Half the class sets' shoulders wrong a day after all 121 were redrawn: spikes WoW hasn't, single ones where there are two, rays of light as solid bars, whole shoulders from another tier (Steve: "i dont want to have to spot-check any more") | 155 older helms and shoulders had been kept after a look at small pictures, all from the front | Each judged alone and large against WoW's own model turned round in eight views, ours under it turned the same way, then moulded, at least twice (`scripts/wow-look/README.md`). Steve, of the result: "ensure what you did here is used for builds going forward" |
| The Blight Falconer without his hood, the Guardian of Zim'Rhuk with none of his detail, and 60 more like them (Steve: "a lot are missing a lot of detail") | Each was lent the nearest body we had in new colours. That was taken for a coat, not a build, so the shape was never checked; and all were passed on one sheet of small pictures, by colour | What each picture shows is written down part by part in `looks.txt`, place by place, before ours is looked at, both of them large. `looks.test.ts` fails if a mob has no line, or is given another model or name than was looked at |
| 418 mobs on another WoW mob's body: dire wolves as wolves, water spirits as slimes, Blood Elves as Humans (2026-12-30) | Every review had asked whether ours matched a picture of its *kind*; none had asked WoW's tables which model that very creature uses | Look the model up first: `creature_template`'s display id, then `CreatureDisplayInfo` and `CreatureModelData`. Where it isn't our kind's, a row in `scripts/campcoats/` (`drawnAs.test.ts`, `looks.test.ts`) |
| Mokra the Skullcrusher's shoulders standing away from him (Steve: "Skull crusher orc shoulders looks far away"), and the same on about 25 other bosses; sleeves and lower shoulder plates turned inside out; thigh plates like boards | Armour is modelled on the plain body, and the game broadens an orc's or a dwarf's chest afterwards (`physique.ts`), which pushes whatever hangs on it outwards. The sheets that passed them were small, and from the front | `settle` (`physique.ts`) keeps plates and panels in as each loads, and `physique.test.ts` measures it for five races. A plate goes on `chest`, never on the upper arm. Look at each boss **in the game's own figure**, large, from the front, the side and above |
| Four villains' tall hats shipped as smooth tubes in two flat colours, one the wrong shape (Steve: "This level of detail should be done in the first round") | A hat added to a finished figure wasn't taken for a build, so nobody listed its embroidery, stones and lace; and Wowhead's 300 px picture was cut off at the top | Every part, however small, has its details listed and numbered first (shape, stuff, pattern, trim, what's set on it) and each found on ours, large, from every side; no part is left bare unless it's plain in WoW. A picture that cuts anything off is replaced first (the wiki's, by name). Nine more villains had been built from pictures cut off the same way |
| Wailing Caverns' lords' beards wrong at the Meeting Stone a night after beards were remade (Steve: "The facial hair still looks off here") | Their pictures were taken before the change and nothing said so; and the beards had been checked for sitting on the face, not for being that man's own in WoW | `bossPictures.test.ts` fails on any boss's picture older than what he's drawn from; hair and beard are named from his picture as one of WoW's own styles (`mobHair.ts`), with both pictures large |
| Five Outland mobs wrong after passing a check | They were checked on a sheet of thumbnails | A large picture each, front view too; outline, stance, every limb counted, horns and plates by which way they point |
| The cow's head, and most of the critters, wrong after "matches" verdicts (Steve: "Double check all against more references and census") | Ours were judged at a few pixels, against one screenshot each; and one look was taken for each name, though WoW gives many several | WoW's own model by **every** display id a name has (`docs/critters.md` says where), set large beside ours from the front, side, behind and above |
| Two kinds of critter missing | A zone of the old world was counted from the old game's list only, and only what WoW files as a critter | Count each zone in the latest tables as well, by what the creature is and not only its type |
| Landmarks right in the render, wrong in the game | The zone's light and colours change them | Compared in the game |
| Telaar repainted and worse | The new one was only set beside WoW, not beside the old | Old, new and WoW side by side: a repaint never loses detail |
| Raids, props and rooms made up | No source was looked for | Pictures, then a recorded run, for each room; otherwise ask |
| Dungeons were rows of boxes | Outlines were drawn by eye | Traced off WoW's maps (`trace.py`, `redun.py`) |
| Ways in dungeons that WoW keeps apart ran together (Shadowfang Keep's Arugal could be reached without the battlements), and bosses and mobs stood in the wrong rooms (Steve: "Double check the dungeons (dungeons and raids) maps following the route of the real wow originals") | Only the outer outline was compared, not the walls between rooms nor the order you walk them; bosses and mobs were put in a room by its name, and many names were on the wrong room | WoW's own recorded places for every boss and mob, laid over our plan (`spots.py`, `spots.txt`); `dungeonspots.test.ts` fails if a boss is off his spot, a room holds another's mobs, or a short cut opens |
| About 90 mob camps, 50 landmarks and many roads of the outdoor zones stood away from WoW's own spots (Steve: "Then do the same for outdoor zones and their paths and settlement, landmark, and mob locations") | Zones were checked for what was in them, never where: camps went where a crowd was biggest or there was room, landmarks and roads were put down by eye, and only roads to a landmark were laid, so WoW's circuits and ways through were lost | WoW's recorded spots for each kind, and each place's name on its map, brought on to ours (`zonespawns.py`, `zonespots.py`, `zonespots.txt`); `zonespots.test.ts` fails if a camp, settlement or landmark is off its spot without a reason, or WoW's roads aren't the ones you walk |
| Gnomeregan's door stood in open snow, and ten towns up to 44 cells from WoW's (Steve: "Don't guess where these new towns etc go. Ensure they match the zone maps") | The review had checked each place against where its **name** is written on the map, only each zone's own town and never the other side's, and never whether the mountain behind it was there | Every town is held to the coordinates of the buildings WoW places in it (`townspots.py`, `townspots.test.ts`). Every zone's rock is now drawn from WoW's real ground heights, not traced off its painted map, which had missed a fifth to a third of the cliffs (`terrain.py`, `terrain.test.ts`), and a way into a hillside has its rock (`MOUTHS`). Dungeons aren't covered: the heights are the outdoor ground's only |
| Towns had the right buildings in places of our own choosing, and none of WoW's wells, wagons, mills and sheds besides (Steve: "Don't guess where to place them either") | The review counted buildings and never measured where in the town each stood, nor listed what isn't a building | `townplaces.py` sets every piece on WoW's spot and lists what's lacking; `townPlaces.test.ts`; what has no room or no picture is told to Steve |
| Stormwind looked like "our made up place" | It came before the rules, and was never gone back to | Old things get each new review |
| The smaller dungeons had only their last boss | Each was given one when they were made, and nothing counted the rest | WoW's own list for each (`dungeonbosses.txt`, `dungeonbosses.test.ts`) |
| Four raid encounters missing: Valithria, the Gunship Battle, Wushoolay, the Faction Champions as a team | Raids were listed from the pictures we found, not from WoW's list; a fight that isn't one boss had no row to be missed from | WoW's own list for every raid, `raidbosses.txt`, checked by `dungeonbosses.test.ts`; fights of other kinds: `docs/raid-encounters.md` |
| Cities had no leaders, only nameless townsfolk | A city's review asked about its buildings and its people's races, never who is there by name | Every named creature spawned in it is listed; its leaders and the ones players remember are in `cityPeople.ts` (`docs/city-people.md`, `cityPeople.test.ts`) |
| Bosses that didn't match their own kind | Each was modelled on its own | One body for each kind, a third bigger for a boss; its own body only if WoW gave it one (`kin.test.ts`) |
| Flat doorways, water and fire; solid beams of light | Flat colours were left as modelled | `scripts/doorways.mjs` and `surfaces.mjs` after any new model; light is a row in `LIGHT` |
| Wood drawn plain, leaves drawn as roof tiles | Its name wasn't known to the painter | `matter.py`, `paintRole`: look at `surfaces.mjs sheet` |
| Floors meeting along a ruled line (Stormwind's districts, 54 dungeons, ploughed fields, paving behind four cities' walls) | Each floor was looked at alone, never the place where two meet | They wear into each other (`melt`, `floorSeams`), and `seams.test.ts` checks every dungeon and city. Picture the borders too, not only the middles |
| Water all round Stormwind, when WoW's sea is only off its harbour | The districts were set beside WoW's map, never what lies outside them | A city's outside (sea, land, cliff) is checked against WoW's map on every side, and Stormwind's is tested (`capitals.test.ts`) |
| Giants and devilsaurs far smaller than WoW's, gnolls and kobolds bigger | Each mob was set beside its own picture, which has nothing in it to measure by | Heights go by WoW's model and scale for that creature, a place at a time (`scripts/temper/sizes.py`, `PLACE_SIZES`): run it for a new place |
| Styles that clashed | Textured packs were mixed in | The flat look is kept |

### Standing right in the world
| What happened | Now |
|---|---|
| About 80 mobs attacked on sight that WoW leaves neutral, and 13 the other way | Whether they did went by their kind, though WoW has it differ by the creature, the place and your side; no review had asked | `scripts/temper/temper.py` looks every name up in WoW's tables; `temper.test.ts` fails for one that isn't in `tempers.txt` or doesn't keep to it |
| Things floating on hills or sunk in hollows | `grounded.test.ts`, and pictures of each on a hill and in a hollow (`scripts/playtest/things.cjs`) |
| Invisible walls | `walls.test.ts`; `walls.mjs` after any change of layout or of what's solid |
| Roads ending nowhere, or running under water or through fields | `docs/zone-rules.md`; roads stop only at a place, and cross water by a bridge |
| A pier in a pond | Docks stand on the zone's own water |
| Quest boards, campfires and landing spots crowded | Settlements are laid round an open green (`townLies.ts`), looked at in the game |
| Lamps out of line | In pairs straight across a path (`capitals.test.ts`) |
| Zones "fixed" on the map that were still wrong | Every zone change is looked at in the game, on the spot |

### Names and words
- Every name is WoW's own, exactly, and looked up. A mob has the name it has in that zone.
- An item renamed goes in `renames.ts`, so saved ones keep their set. Ids and browser keys never change.
- Text never says what's obvious. Races and classes have capitals.

### Rules of the game that new content must not bend
- Level cap, tiers, classes, item slots and professions are Steve's to change. **Don't invent**: no tier, raid, boss, set or title WoW doesn't have; no legendaries yet.
- Nothing earned runs out with time. No kill bar, rifts or difficulty settings, health globes, food and drink, rested XP, repairs or tabards. All were tried or offered, and turned down.
- Quests are in zones only, dungeons at the Meeting Stone only, elites outdoors only rare ones and quest bosses.
- What's aimed at one hits one. No new chores ("more admin").
- Both sides are asked of every place: its towns, its posts, who lives there, who is shut out (`offLimits`). Races, classes, factions and dungeons may be one side's.
- Saves: add to the **end** of `FAR_ORDER`, never reorder `CITIES`, bump `RUN_VERSION` when the state changes shape and `VERSION` in `public/sw.js` when files change.

## Before anything is built: settle with Steve

1. Which zones, dungeons, cities, races and classes, and in what order.
2. The level cap (60 so far, with Outland and Northrend all 60) and the new zones' levels.
3. If the expansion changed old zones (Cataclysm did), whether ours stay as they were. The wiki's pictures mix the two, so **say which era a picture is from** in every census.
4. New tiers and which classes have them; whether professions are on.
5. **Room to publish.** GitHub Pages holds 1,000 MB and the site was about 700 MB on 2026-12-27. Northrend and Outland took hundreds. Measure `dist/` and settle where the rest will go before starting.

And find the sources:
- **Maps and pictures**: warcraft.wiki.gg, and stills from recorded runs. Kept only in the private repo `questfall-maps`, never in this one.
- **Where mobs stand**: the spawn tables used so far stop at Wrath of the Lich King. A later expansion needs another source, found and proved on one zone first. Without one, the `mobs` review can't be passed.
- Fourteen places in `places.txt` are marked `later`: they came to the old zones with a later expansion. If it's the one being built, start there.

## The order of work

1. **Census**, whole expansion: places, nameless things, mobs by spawn count, rares, bosses, sets, loot, mounts and pets, factions, each with its pictures. Counts told to Steve before building.
2. **One zone and one dungeon first, all the way**: built, every review passed, played in the game, shown to Steve. What he finds goes in this guide before the rest are begun.
3. **Zones** from WoW's maps (`scripts/wow-maps/README.md`), then their scenery, landmarks and towns, both sides.
4. **Mobs**, then bosses, on the shared bodies (skill `questfall-mob-build`). Stand-ins (`UNTIL`) are all gone before release.
5. **Dungeons**: outline, rooms, bosses' rooms, their place in `ORDER`.
6. **Gear**, sets, bosses' loot, grey junk (`docs/junk.md`), then mounts, companions, factions, titles, lore, sounds.
7. **The reviews**, every column, every place, each by looking afresh and not by whoever's notes say it's done.
8. **Balance and the full playtest last**, once nothing else will change: a playtest before that has to be done again.

## Done means

**Any new place**
- Its row in `docs/reviews.csv`, every review dated.
- Its own look, not one lent to it: `reviews.test.ts` names any table it's missing from (`TONES`, `FAR_LOOK`, `MIX`, `COVER`, scenery, `LAIN`, `LOCAL_NAMES`, `PEOPLES`...). These tables fall back quietly, which is how places came to look alike.
- Its loading picture, sounds and music, weather, wildlife, critters, lore, faction, achievements and title.
- Played through in the game on a phone's screen, and timed against `main` for frame rate, memory and download.

**A zone** also: `docs/zone-rules.md` kept, at least three landmarks, quests for each side that lives there (never two running on the same mob), flight masters.

**A dungeon** also: every room with things of its own, each boss in his own room fighting his own way with only the helpers WoW gives him, his picture, loot and lore, its level and place on the road, and beaten by every class in the set before (`BOSS_EASE`).

**A city** also: everything in `capitals.test.ts` and `pact.test.ts`; the trainers' buildings the same as in the others.

**Somebody of a playable people** (a villain, a leader, a boss) is dressed piece by piece from his picture, never his kind's body in other colours: his hat, hood, mask, tabard, shoulders and bare arms each go down on the list and are looked for on ours. The first 491 villains passed with "hats and tabards missing" noted as strays; 160 of them had lost what they're known by.

**A mob** also: its line in `looks.txt`, material, voice, gait, idle habits, `HOOFED` or `ALOFT` if it is, at most about 4,500 triangles, beside its picture in the game, and no two lookalikes side by side.

**A race or class** also: both sexes, every armour set on it, dais scene, face and hair, starting place, talents, and every class timed again.

**Gear** also: every piece beside WoW's model from all eight sides, WoW's names, on every race, both sexes, with no hair or nose showing through, and its icon made again.

## Testing it

- Read what's due first (`npm run playtest:due`) and log what's done (`npm run playtest:add`): nothing unchanged is tested twice.
- One lucky run proves nothing: several seeds, and gear a player would really have by then.
- Both sides, and every class, before a balance change ships.

## When something still gets through

1. Fix it, and find out **why the review passed it**.
2. Look for the same thing in every zone, dungeon and city, not only where it was seen.
3. Add what would have caught it: a test if a machine can tell, otherwise a column in `docs/reviews.csv`.
4. Add its line to this guide.
