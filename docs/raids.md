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

## The Hushed Eyrie (`hushedeyrie`)

A dragons' hold built as its queen sleeps: one long passage coiled round the nest. Her egg has been cold a hundred years,
and her court goes on tiptoe because nobody has dared to tell her. A hall off the coil for each of them.

| Boss | Where | Who |
|---|---|---|
| Old Clinker | the Grounded Perch, west | a drake too fat to fly |
| The Tithe-Taker | the Tithe Hall, north-east | who comes round for the queen's tenth |
| The Bellwarden | the Bell Loft, south-east | who took the clappers out of the bells |
| Nurse Ashlily | the Cold Nursery, south | still turning the eggs |
| **Mother Vesperine** | the Nest, in the middle | the queen |

## The Unfinished Temple (`latetemple`)

The trolls were promised a god the day their temple was finished, so its builders, who had met him, have made sure it never
is. Nine courts on a mason's grid, open to the sky, the way through them doubling back on itself; walls begun and left. The
way straight up from the Cutting Yard misses the Quarry and the Haulers' Rest.

| Boss | Where | Who |
|---|---|---|
| The Quarry Queen | the Quarry, south-east | who does the statues, one look at a time |
| Haulmaster Obo | the Haulers' Rest, east | who hauls the stones up, and has begun to hide them |
| Surveyor Zanjeko | the Drawing Floor, west | whose plans get longer every year |
| Mortar-Treader | the Roofless Hall, north | the beast that treads the mix |
| **The Late God** | the Empty Altar, north-east | done waiting |

## The Borrowed City (`borrowedcity`)

A city the sand took, streets and squares and all. Things came up from under it and moved in, and go on living its people's
lives as best they understand them. Open streets round blocks of buried houses, with yards cut into them: any way to the
palace will do, though its doors are at its sides.

| Boss | Where | Who |
|---|---|---|
| The Magistrate | the Court of Clicks, north-west | who finds everyone guilty |
| Madam Husk | the Fitting Rooms, north-east | the dressmaker, who fits the customer to the dress |
| The Lamplighter | the Lamplit Walk, west | who lights the lamps every evening, in a city with no evenings |
| Old Delver | the Diggings, east | who digs the graves, then has to find someone for them |
| **The Borrowed King** | the Borrowed Throne, north | who found the crown |

## Holdfast (`holdfast`)

A garrison told to hold till relieved held so hard, and so long, that the ground let go first. A star of five bastions adrift
in the clouds, a walk along its walls between them (either way round), and the keep in the middle, joined only at the far
point.

| Boss | Where | Who |
|---|---|---|
| Quartermaster Tallow | the Ration Store, south-east | counting out nothing for four hundred |
| Sergeant Nought | the Drill Yard, south-west | drilling what's left of the men |
| Drummer Pell | the Drum Tower, north-west | who never got the order to stop |
| Old Battery | the Dead Battery, north-east | what roosts where the guns were |
| **The Castellan** | the Keep | still waiting to be relieved |

## Their scenery

Each raid has its own, `dg_<code>_*`, modelled in `scripts/blender/dg_raids.py`: Glassworks `gw`, Hushed Eyrie `he`,
Unfinished Temple `ut`, Borrowed City `bc`, Holdfast `hf`. A place's set piece is its mark in `scripts/raids/raids.mjs`; what a hall's
furnished with is the raid's row in `DRESS` (`src/engine/dungeons.ts`). To rebuild only the raids' pieces:
`python3.11 scripts/blender/dungeonkit.py /tmp/dg gw he ut bc hf && node scripts/dungeons.mjs /tmp/dg dg_gw,dg_he,dg_ut,dg_bc,dg_hf`.
