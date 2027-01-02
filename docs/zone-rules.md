# Zone rules

The rules every wild zone must keep, gathered from Steve's decisions (dates in brackets). Read this before changing a
zone's layout, its mobs or its quests, and check the change in game, not only on the top-down map. Where a test enforces
a rule, the test is named; the rest have to be checked by eye. The numbers are in `docs/mechanics.md`; the history of
each decision is in `docs/design.md`.

## Zones and dungeons are one kind of place

Every review, census and fix covers the zones **and** the dungeons, raids being dungeons (Steve, 2026-12-28: "For any review make sure you do zones and dungeons. They are essentially the same"). A piece of work that has only done one of them isn't finished.

## Other continents

Before any new one: `docs/expansions.md` (every mistake so far, the reviews each place must pass, the order of work).

Their zones are rows in `src/engine/maps/continents.ts` (its head says how to add one), reached by gryphon. Their mobs are
always level 60 and their boards only have quests from level 60 (Steve 2026-12-23). A new zone also needs
a look in `SETTLES`, a guardian and an icon (`public/zones/`).

## Every zone

### Identity
1. **One WoW zone or dungeon it stands for, and one for every one of them** (2026-12-23): even similar ones are split out,
   dungeons are laid out as zones are, but are entered at the Meeting Stone, raids too, with no quests (2026-12-24). **Laid out from that zone's WoW map** and kept in parity with it: settlement, roads,
   landmarks, mobs and chests where WoW has them (`docs/zone-maps.md`). Compare with the original (the private
   `questfall-maps` repository) before changing a layout. Blizzard's own images never go in this repository.
2. **One fixed name**, the same every visit, and its settlement's too: **WoW's own, exactly**
   (2026-12-25, replacing "as close as possible").
3. **One fixed map** for everyone (`src/engine/maps/data.ts`), whatever the character's seed (2026-12-17), written by
   `scripts/wow-maps`, never by hand. About twice the ground the zones had before (2026-12-23).
4. **A range of levels**, WoW's own stopping three short of its top (`RANGE`, `tuning.ts`; Steve 2026-12-27), which the zone rises through with you: every mob, quest and boss in it is your level, held inside the range, so the whole zone is one colour to you.
   Each side must have two white zones at every level (`opening.test.ts`).

### Settlement
5. **Where the WoW zone's best-known town is** (2026-12-17, again 2026-12-19). A dungeon's is a camp of tents at its way in.
6. **Walled only where its WoW town is** (`WALLED` in `town.ts`); otherwise just banners at its gates (2026-12-17).
7. **One or two gates, where the roads to its farthest landmarks leave it** (`GATES`): on the side the way out really goes
   (2026-12-19). Each gate's road runs straight out a few cells before it may turn (`GATE_ROAD`) (`maps.test.ts`,
   "every wild zone has a small settlement").
   **An open green in the middle** (Steve 2026-12-26: "Ensure when players fly to a zone they aren't surrounded by buildings or obstacles. It should
   be a clear path around and out the town"; `GREEN`, `WAYS` in `src/engine/townLies.ts`): buildings, trees and solid props stand round it, room to walk
   between any two. You land beside the flight master with a broad way in to it, nothing solid within 3 m but the flight master and his beast, no house between you and the camera, with a broad way to
   the middle and out of every gate (`maps.test.ts`, "where you land is open ground").
   **It lies loosely as its WoW town does** (Steve 2026-12-26): which side the flight master, the inn's house and the smithy or great building stand on is
   its row in `LIES` (`PACT_LIES` for the Horde's own, `CAMP_LIES` for the Alliance's forts). A new zone needs one.
   **The flight master stands out by the town's edge where WoW's does, always inside it** (Steve 2026-12-28; `FLY_OUT`, `arriveOn` in `town.ts`): one who's outside his town in WoW is on
   that side of ours. The Horde's own in a town both sides share: `SHARED_FLY`. Measured from WoW's spawns: `docs/flight-masters.md`, Where they stand.
8. Inside: a flight master and his gryphon, a market, at least four buildings. No quest
   givers and no inn: both are the city's alone (2026-12-20).
   Its look suits the zone (2026-12-23): a row in `SETTLES` (`src/engine/settlements.ts`) gives its paint, banners, big
   building, tents, palisade and what stands about it. The same houses everywhere, repainted: no other house models.
   **Its people are its WoW town's** (Steve 2026-12-24): a row in `PEOPLES` (`src/engine/peoples.ts`), counted from WoW's spawns
   (`docs/settlement-folk.md`). A new zone needs both.

- **Both sides land in a town of their own** (Steve 2026-12-24): where WoW's Horde has one it's the Horde's (`PACT_TOWNS`, `src/engine/maps/pact.ts`), on
  the ground its picture shows, at least a yard clear of every other landmark; `pact.test.ts` lays each out. A zone where WoW's Horde has none gets a
  scouts' camp (`scouts`) and no quests for it; the same for the Alliance (`CAMPS`; Steve 2026-12-25). A new zone needs its row there, its buildings in `PACT_KITS` (`src/engine/pactTowns.ts`, after a
  picture of the WoW town: `docs/horde-towns.md`), its people in `PACT_PEOPLES` and its flight master in `PACT_FLIERS`.

- **The other side's town and posts stand there too, held by their own people** (Steve 2026-12-25): `rivalTown` (`maps/pact.ts`) and `POSTS` (`maps/posts.ts`),
  on ground that's theirs in WoW, on a road, clear of your own town. A new zone needs its posts there and its people in `PEOPLES`; the census: `docs/rival-towns.md`.

### Roads
9. **Roads stop only at a landmark, the lair or a gate. Never abruptly** (2026-12-19; `maps.test.ts`, "roads
   end only at a landmark ..."). No road may look as if it ends: check gates and bends in game.
10. **Main roads run from each gate to the farthest landmark that way**, two cells wide; the other landmarks and the lair
    branch off them. A dungeon has no roads: its halls are the way.
    **WoW's own roads are all laid** (Steve 2026-12-29), its circuits and ways through too, not only what leads to a landmark (`restOf`, `src/engine/maps/index.ts`): only a stretch that would end at the zone's
    closed edge, or short of anywhere, goes. A town with one gate has a second where WoW's road goes on out the other side. **Every settlement, landmark and mob camp stands on WoW's own spot** (`zonespots.test.ts`; the towns of both sides, by the coordinates of WoW's buildings, `townspots.test.ts`). **A gate or door WoW builds into a mountain has that mountain behind it** (`MOUTHS`, `src/engine/maps/index.ts`). **Mountains stand where WoW's do**: rock is where its ground is too steep to climb or cut off by cliffs, read from its real heights (`scripts/wow-maps/terrain.py`; `terrain.test.ts`).
11. **Every gate's road runs on into the zone's roads** (`maps.test.ts`, "every settlement gate's path runs on into a
    road"), and the town's dirt path blends into the zone road past the gate rather than stopping at the flags.
12. **No ring of roads round a settlement** (2026-12-19).
13. In wooded zones roads may cut through the woods, and those cells become open ground (2026-12-19).
14. **Nothing on a road**: no pebbles, rocks or props (2026-12-19), no farm fields there or on the verge (2026-12-27), and no mob stands, wanders or patrols within `ROAD.clear` of
    one (2026-12-17; `maps.test.ts`, "no mob stands on a road"; `patrols.test.ts`).

### Ground and scenery
15. **Open country, not a maze or corridors**; you shouldn't be able to tell it's built from a grid (2026-12-16).
    **Dungeons**: corridors and large rooms, wide, never a maze (2026-12-21). Each has its own walls, floors, furniture and set
    pieces, used in no other (2026-12-23; `DRESS` in `src/engine/dungeons.ts`; `maps.test.ts`).
    Built ones' set pieces stand square to the floor, and no room's middle is left bare (Steve 2026-12-24).
16. **Elevation everywhere** except the settlement, water, the rim, bridges and landmark grounds (2026-12-16).
    **A road crosses water by a bridge**, never a strip of land (Steve 2026-12-28; `docs/bridges.md`); by a shore or through a shallow stream it fords, a few steps' wade, and it goes round a lake.
    **A town WoW has on the water stands on it** (Steve 2026-12-30; `WATERFRONT`, `docs/docks.md`): water in place of its wall on those sides, its docks starting inside it, no gate or road out that way.
    An island of WoW's is an island here, waded to over the shallows (`scripts/wow-maps/isles.txt`).
    **No hard line between two kinds of ground** (Steve 2026-12-28: "The harsh line between one texture of floor and the other looks unrealistic"):
    grass, earth, road, paving or a dungeon's floors wear into each other in ragged patches. A straight edge only where something's built: a kerb,
    a step, a carpet, a laid pattern (`seams.test.ts`; `melt` in `ground.ts`).
17. **No invisible walls** (2026-12-16; again Steve 2026-12-25: "If there needs to be an obstruction make sure it's visible"):
    whatever stops you, in a zone, a dungeon or a city, has something drawn where it stops you. Zones fill any gap along
    their solid edges themselves (`edgeRocks` in `world.ts`), dungeons wall every side (`solidProps` in `dungeons.ts`), and a
    city piece's `solid` circles must be no bigger than its model. `walls.test.ts` is the quick check; after changing a
    layout, a model or a city, run the full one, `walls` in `scripts/playtest/README.md`. A new rock or tree needs its
    width in `src/engine/girth.ts` (`GIRTH=1`, same place). Woods in wooded zones can be walked through (2026-12-18).
18. **Scenery density and size like the WoW zone's, sized to our hero** (2026-12-19; `docs/environment.md`). The flat
    KayKit look, no textured packs. Frame rate comes first: prefer ground texture to geometry.
    **Full, not packed** (Steve 2026-12-24): open ground is laid out in stands (`standOf`, `farProps` in `world.ts`), a tree or outcrop with lesser
    things at its foot, one to every 16 m square (12 m in the dry and emptiest zones: `stands`, `heart` in a zone's scenery row), always with a clear way
    between. The zone's own stones and growth gather round each landmark's edge. Logs, stumps and broken walls only now and then.

### Landmarks
19. **At least 3 landmarks** (the map's `marks`; `maps.test.ts`), each reached by a road, under its WoW name (2026-12-23).
    **Every place WoW names is accounted for** (2026-12-27, after Sentinel Hill's tower was missed): on `scripts/wow-maps/places.txt`, from WoW's list to ours, as a
    landmark, the town, a part of one, or a reason (`census.test.ts`). And every town has the building it's known by (`OWN`, `settlements.ts`). `docs/landmark-census.md`.
20. Landmarks sit where their WoW counterparts sit relative to the town, as closely as the grid allows
    (2026-12-19).

### The edge
21. **No zone is walked out of** (Steve 2026-12-24: "We don't need to allow players to walk between zones"): its edge is closed
    all round, with no road, gap or empty corridor leading to it. You come and go by gryphon and Hearthstone.
22. (Was: easy mobs along the way in from an easier zone. Gone with the passes; rule 26 keeps the ground by the settlement easy.)

### Mobs
23. **Only mobs rebuilt WoW-style** (their `docs/mobs.csv` row is done) live in camps (2026-12-14).
24. **Each mob kind lives where its WoW counterpart does**, wherever that is (`scripts/wow-maps/kinds.py` tells
    WoW's mobs from ours; 2026-12-23).
    **No two kinds that look alike in one zone** (Steve 2026-12-23): kinds sharing a model may share a zone only if their
    colours tell them apart at a glance, side by side in game.
    WoW's tables list a border's spawns in both its zones, so check a camp near an edge against the spawns nearest it, and set it by hand in
    `PLACED` (`swap.py`). An open zone's only elites are its rare elites and named quest bosses: no pack leaders (2026-12-24).
25. **Pockets, not scatter**: each kind lives in one named area round its landmark, as lone wanderers spread out, not
    packs (2026-12-16/18), never the other side of a wall from the rest (`SPREAD.round`, `maps.test.ts`). A third to a half of the map is quiet ground with only a few wildlife (2026-12-17). Every other group WoW has there is a small camp on its own spots, none left out unsaid (2026-12-28; `groups.test.ts`).
    **Packs stand out of each other's notice**, 18 m or more, in a zone listed in `ROOMY` (`tuning.ts`; Steve 2027-01-02).
26. **Danger rises with distance from the settlement**: tier 0 beside it, up to 3 far out; the boss's lair far out
    (`maps.test.ts`).
27. **Mobs are your level, held inside their zone's range** (2026-12-27). Murlocs only by water (2026-12-17; `maps.test.ts`).
28. **Enough of a quest's mob in one area** to finish it there, with a quarter to spare (2026-12-18; `maps.test.ts`).
29. Respawns are by time, not distance (2026-12-17).

### Quests
30. **Every zone has a quest board in its settlement** (Steve 2026-12-25; `boardSpot` in `town.ts`), in the middle of the green or close to it (Steve 2026-12-26: "in the centre or near center of the town"), clear of the flight master's wing, at least 4 m from any building's walls and 5 m from any door, and never standing across a door on the screen (Steve 2026-12-26: "Ensure theres a minimum distance between the board and other buildings"; `BOARD`), where a side has quests there; three at a time, all for that zone, handed in there. **Camp fires and cooking spits stand clear** (Steve 2026-12-26: "Looks like a fire hazard being so close something else"): 3 m from any building, tent or fence, 4 m from a door, 2 m from anything else (`FIRE_GAP`, `fireSafe` in `town.ts`).
    No dungeon or raid has quests (2026-12-24, `hasQuests`). A new zone needs enough kinds of mob for sets that differ (`pact.test.ts` checks the board).
31. **At the zone's level** just now (4, above).
32. **Only WoW's own kinds of objective**, and only fighting ones: slay, collect from bodies, Wanted, a boss at his lair.
33. A quest's words must fit every zone it can turn up in (`src/engine/story.ts`): no naming one zone's country.
34. **No time pressure**: nothing earned runs out with time (`docs/design.md`).
35. **Never two quests on the same mobs in a row** (2026-12-19; `quests.test.ts`, "never the same mobs twice in a set"): a board never holds two on the same
    mobs, nor any of the set before (`stockBoard`); a giver's next quest is on other mobs (after an errand, other than the quest before it too),
    and where there's a choice the three givers aren't on the same mobs at once.

## Shipping
- Every deployed change is reported with what the build time at the bottom of Settings should read, in London time,
  once it's live (Steve 2026-12-19).

## Each zone

The WoW zone, level, settlement, look and landmarks of all 66 are in `docs/zone-maps.md`, with a drawn plan of each.
