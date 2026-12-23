# The raids

Level 60 zones the size of a dungeon, with several bosses each: **captains**, each in a hall of his own, and a last boss
as far from the way in as the map allows. They're Questfall's own: unlike the zones and dungeons of `docs/zone-maps.md`,
their maps, names, bosses and stories are traced from nothing, and are to stay that way.

- **Plans:** `scripts/raids/raids.mjs`, in shapes on the game's 4 m cells. `node scripts/raids/build.mjs` (`--show` prints
  the map) writes `src/engine/maps/raids.ts`; never edit that by hand.
- **Bosses:** rows in `src/engine/guardians.ts`. The last boss is the zone's guardian (its boss quest, and its rift's); a
  `captain` has neither, and stands where `captains` in the plan puts him. He leaves `CAPTAIN.drops` blues, stays down till
  you next come in, and fills `CAPTAIN.rift` of a rift's bar.
- **Where they come up:** the quest board offers them from level 60; any rift can have one as a floor.
- **A new one** also needs its place in `KINDS` (world.ts, on the end), `ZONE_LEVEL`, `WORLD_AT`, a tone (gfx.ts), a camp's style (`SETTLES`, settlements.ts), an icon in
  `public/zones/`, coats (`scripts/guardian_tints.py`, `TINTS` and `HEIGHT` in models.ts), a story line, and rows in
  `docs/mechanics.md`. `src/engine/captains.test.ts` and `maps.test.ts` check it.

## The Drowned Glassworks (`glassworks`)

A glassworks in a volcano's throat. When its furnace began to fail, the master climbed in to keep it lit, and he is
burning still. A gallery runs round a lake of melt with a hall off it for each trade; the First Furnace stands on an
island in the middle, reached only by a causeway from the far side.

| Boss | Where | Who |
|---|---|---|
| Slagmaw | the Quenching Pool, west | the hound the stokers fed on slag |
| Foreman Brannoch | the Foremen's Hall, east | still running his shift |
| Sister Cullet | the Mirror Floor, north-west | the mirror maker, gone looking for herself in the glass |
| The Bottle Green Colossus | the Moulding Pit, north-east | the works' masterpiece, cast in one pour |
| **The Kilnfather** | the First Furnace | the master |
