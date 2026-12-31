# Bosses moulded after WoW's own models

Steve, 2026-12-31: "Then check the 312 boss models." 62 are people on the players' figure (`scripts/villains/lords/`); the other 250 have bodies made here. `mould.py` opens the boss's older model, keeps its **bones and moves**, and lets its pieces be kept, bent, painted over or left out, with new ones sculpted and painted in the companions' words (`scripts/companions/petkit.py`, its README): no Blender.

- `boss_*.py`: a function a body. `@boss('gruull', 'grulloc')` says whose it is: the first gives it its name and colours, each of the rest is a `coat`. The example to read first: `boss_gronn.py`.
- `try.sh <body> [<id>[:up|low][@clip,seconds]] ...` makes it (`public/models/m_<body>.glb`, coats `m-<id>.webp`), lists it in `src/ui/moulded.json` (which `models.ts` goes by) and draws each under WoW's own eight views.
- `mould.py <model>` prints an older model's bones, moves and pieces. One no longer in the tree: `Mould(..., ref='<commit it was last in>')`.

The older model stays as it was for whoever else wears it: a moulded one is always a file of its own. Its face, hair and proportions are sculpted with it (none of the players' are put on).

## The words `mould.py` adds
- `m = Mould('gruull', like='grulloc', tris=4200, res=110)`: `like` the model whose bones and moves it takes.
- `m.at_('head')` where a joint rests; `m.shift({'lowerarm.*': (.1,0,0)})` moves joints with all that hangs on them (longer arms, a lower head), kept pieces stretching along; say it first. `m.hold('spine', (24,0,0))` turns a joint all through its moves: a hunch, arms hung lower. `m.bone`, `m.chain` for new joints, `m.sway` to swing them.
- `m.keep('all' | [3,4] | 'head' | f, 'paint', where=, warp=, but=)`: old pieces, by the numbers `mould.py <model>` prints. Paints for them: `old()` as it was but unevened, `by_old(('d08050', skinned(...)), ...)` each old colour painted over with something richer; in a paint of your own `c.old` is its old colour.
- `m.onto(at, way)`: where a line leaves the body.
- `part` in `*` is a side each; `+` bends along a chain. Names like the old model's: `'upperarm.*'`.

Colours come out brighter and stronger in the game than they're given: give them about a quarter darker and a little greyer than WoW's picture. At most about 9,000 triangles in all (tubes and balls add up quickly: `n=5` or `6`, `smooth=2`).
