# What stands by the roads: graveyards, signposts, lifts and mines

Steve, 2026-12-28: "Bridges should have been covered as part of landmarks. Any other similar structures that would have been missed?" and, to the list, "Yes all".
They were missed because the landmark census goes by the names on WoW's maps, and these have none, or were passed over in `places.txt` as repeats. Bridges: `bridges.md`; docks and ships: `docks.md`.

## Graveyards and the Spirit Healer

One outside every town of every open zone, both sides' (`graveyardBy`, `src/engine/wayside.ts`): the nearest clear, dry ground to its gate, near the road, off the camps and landmarks, worked out
as the zone is laid, so a new zone or town gets one by itself. **Release Spirit** puts you in the nearest one to where you fell (`graveyardFor`, `sim.ts`); in a city, still the tavern's door; in a dungeon, its way in.
Models `lm_graveyard` (two bowed rows of dark headstones before a low curved wall) and `lm_graveyard_wild` (Grizzly Hills: heaps of earth inside a fence of logs).
The **Spirit Healer** hovers over each, seen only by ghosts, as in WoW (`src/ui/spiritHealer.ts`): drawn as light, never solid. Out in the zones she's to be seen, not spoken to: you still run back to your body.
**In every dungeon and raid** (Steve 2026-12-29: "Add a spirit healer at every dungeon spawn point") she hovers at the way in too, just up the screen from where Release Spirit puts you, clear of walls and furniture (`healersIn`, `src/engine/packs.ts`), with no graveyard under her: worked out from the way in, so a new one gets hers by itself. Within 6 m of her you may **Resurrect** at half health, or still run back to your body (Steve 2026-12-29, "Yes, at the way in"; `canRevive`, `sim.ts`; `GHOST.healer`): in WoW, running back into a dungeon brings you to life at its way in. Old Hillsbrad has hers at the way in besides the two over its graveyards.
Look at any with `node scripts/playtest/wayside.cjs <dist> <out> <dungeon>:rise`.

## Signposts

Where three roads or more meet, up to three a zone, each arm pointing down a real road (`signsOf`, `wayside.ts`). Arrowed boards on a post in the Alliance's and the Forsaken's old lands, the Barrens and Dustwallow Marsh; the
dwarves' carved block of stone in Dun Morogh, Loch Modan and the Wetlands. None in the Night Elves' lands or the wilds. Which zones: `WOOD`, `STONE`. WoW pictures: Three Corners (Redridge), the wiki's Signpost.

## Lifts and mines

Each at its own spot (`scripts/wow-maps/*/marks.txt`), modelled in `scripts/blender/lm_wayside.py` from its picture on the wiki.

| Place | Zone | What it is |
|---|---|---|
| Vengeance, Midwall, Excavation, Westwind and Stonewall Lift | Howling Fjord | `fjordlift`: a dragon's head cut from the rock, two straight horns, a caged platform on chains from its jaws |
| The Ancient Lift | Howling Fjord | `ancientlift`: the same head, a dragon-prowed boat slung from a rope |
| Honor Hold Mine | Hellfire Peninsula | `honormine`: a steep gabled log shed in red rock, crossed logs over its door, hoist beams, ore carts |
| Thrallmar Mine | Hellfire Peninsula | `thrallmine`: hides under a gable of lashed beams, a round spiked mouth between two tall tusks, a heap of sand |
| Draenethyst Mine | Blade's Edge Mountains | `draenethyst`: a rock mouth crowned with opal crystals |
| Farshire Mine, Hollowstone Mine | Borean Tundra, Grizzly Hills | `farshiremine`: a low log front with splayed walls, a flat board roof, rails running out |
| The Frozen Mine | The Storm Peaks | `frozenmine`: leaning shards of blue rock over a hole, snow in their folds |
| The Forlorn Mine | The Storm Peaks | `forlornmine`: the vrykul's timber gate, blue lanterns, a dragon's neck at each end |
| Underlight Mines | Ghostlands | `underlight`: a twisted hollow trunk, hide shelters round a fire |

The lifts stand on level ground (our zones have no cliffs to ride up) and none is ridden. Pictures in the game: `node scripts/playtest/wayside.cjs <dist> <out> plains:yard plains:ghost plains:sign howlingfjord:fjordlift`.

## Dungeons and raids

Set down by hand (`IN_DUNGEONS`, `src/engine/wayside.ts`), as no road or town of ours finds them a place. Old Hillsbrad Foothills has Southshore's and Tarren Mill's graveyards and two signposts. (Scarlet Monastery Graveyard, Zul'Farrak and Scholomance had their graves already.)

The lifts, `scripts/blender/dg_lifts.py`: you walk over their floors, but none is ridden.

| Lift | Where | What the pictures show |
|---|---|---|
| `dg_ssc_lift` | Serpentshrine Cavern, the way in | dark crimson folds swirled round the middle, a rust-brown frame, curled dark horns with teal lamps |
| `dg_gno_lift` | Gnomeregan, the way in | a round of stamped steel, orange rails each side |
| `dg_icc_lift` | Icecrown Citadel, down to Sindragosa | a round of scaled blue-black iron, a heavy lip open front and back |
| `dg_ulr_tramcar` | Ulduar, on the way to Mimiron | a long carriage of pale brass ribs, a ringed copper nose with a white lamp, swept fins |

**Left out:** The Mechanar's lift (players name one, but no picture found shows it). **Mines:** The Deadmines has its rails, carts and pit props; Azurelode Mine, in Old Hillsbrad's corner, isn't on our plan.
