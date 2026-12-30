# The companions' bodies

WoW's young and small bodies, made of numbers: `petkit.py` sculpts, paints (shut-in corners darkened), rigs and moves one from a list; no Blender. A body is a function in one of `pets_*.py`, `comp_<name>`; its other coats come out as pictures (`public/models/pet-<coat>.webp`) swapped in by the game. The example to read first: `comp_cat` in `pets_house.py`.

```
scripts/companions/try.sh comp_cat silvertabby=comp_cat orangetabby=comp_cat:orangetabby silvertabby=comp_cat::Run:0.2
```
makes it (12 s; `Q=1` a rough one), packs it into `public/models/`, and draws each pet asked for in eight views under WoW's own (`/tmp/look/<pet>.jpg`: WoW's two rows, then ours; `<pet>=<body>:<coat>:<clip>:<how far through it>`). It needs `npx vite --port 5199` running, and WoW's turns in `/tmp/s/turn/<pet>.jpg` (Blizzard's pictures: never in the repo). Then `node scripts/companions/pack.mjs <dir>`, and the game's own rows.

## How one is written
Facing +Z, feet at y 0, +X its left, about 1 tall (its real size is `COMPANION_LOOK`'s). A flier is made with its lowest point near y 0; how high it flies is the game's.
1. **Bones**: `p.bone('head',(x,y,z),'neck')`; a name ending `*` is one each side; `p.chain('tail',points,'hips')` for what bends. A joint sits where it turns.
2. **Soft shapes** melt together: `p.skin(melt)` begins a skin, then `ell`, `cap`, `run`, `brick` (`cut=True` bites out). A head is best a skin of its own with a small melt (.01 to .015), a body .02 to .03. Each is on a bone and of a paint.
3. **Hard ones** lie over it: `ball` (eyes: `look=`, `sit=.6` sets it into the skin by itself), `tube` (horns, whiskers, feathers), `sheet` (ears, wings, fins, hems), `plate` (a cut board), `box`, `lathe`. `p.onto(at, way)` finds the skin's surface.
4. **Coats**: `p.coat(name, paint=...)`, the first the model's own. Paints: `fur skinned scales plumage quill fan membrane metal wood stone bone cloth bands eye fire flat`, or any `f(c)`; mix them by place (`sm`, `fbm`, `mix`). `p.over(f)` paints lines, spots, brows, lips and creases over all.
5. **Kinds**: `p.kind(flame='light', aura='halo', orb='glow', wing='ghost')`. Light is never solid: flames and rays are sheets of `light` painted `fade(fire())`, a soft glow is a `ball` of `halo` in a dim colour.
6. **Clips**: exactly `Idle` and `Run` (a flier's `Run` is its flying on). Loops, t from 0 to 2 pi: `trot`, `walk2`, `wave`, `flap`, joined by `both`. A turn is (pitch, yaw, roll) degrees, then a move. It must live: breathe, look about, flick a tail, and its feet lift.

## What done means
Made after WoW's own model, in our own shapes and paint, and judged beside it large, all eight views, one pet at a time, at least twice: the outline from front, side and behind; every limb, horn and prop counted; which way each points; the head's shape; where each colour sits; what's worn, trimmed or held. No bare flat part. The head is looked at close up. Then its `Run`, half way through: nothing torn, nothing through the ground.
About 2,500 to 6,000 triangles.
