# Looking at WoW's models from all round

Steve, 2026-12-30, of the class sets once they'd been judged this way: "They look so much better! Definitely ensure what you did here is used for builds going forward."

**So this is how anything made after WoW is looked at**: a mob, a boss, a villain, a mount, a pet, a weapon, a suit. What had gone wrong before was always the same: one small picture, from the front.

1. **WoW's own model, turned round.** Its eight views, large, on one picture:
   `node scripts/wow-look/turn.cjs /tmp/wow jobs.json`, with `[{ "name": "garrick_padfoot", "what": "npc", "id": 2073 }]`. The head of `turn.cjs` says how to ask for a helm, a pair of shoulders, or a whole set worn. For fine things ask for `"part": ["up", "low"]`: twice as large.
   The id is the *display* id: `DisplayId1` to `4` (`ModelId1` in the oldest) of cmangos's `creature_template`; a set's pieces are in `scripts/suits/pictures.txt`. **Look at the picture before trusting the id**: a wrong number gives a picture of somebody else, never an error.
2. **Write down what's there**, part by part, from all eight: the outline from the front, the side and behind; how high each thing stands against the head and how far it reaches past the arm; which way every spike points and how many there are; what's on one side only; the colours; every rim, stud, stone and engraved line; what the back looks like.
3. **Ours, turned the same way, under it.** `node scripts/wow-look/ours.mjs /tmp/wow /tmp/ours jobs.json` for anyone drawn on the players' figure; `python3 scripts/wow-look/people.py` tries lines of `scripts/villains/people.txt` on before they go in. A mob with a body of its own: eight renders at the same turns (`scripts/blender/render.py`), laid under WoW's.
4. **One at a time, opened large**, and cropped in on the head, the shoulders and whatever is finest. Never a sheet of many: 155 helms and shoulders were passed on one.
5. **Mould what's there** till every line is ticked in all eight views, at least two rounds. Begin again only where it's the wrong thing altogether.
6. **Light is light**: a ray, a glow or a flame is drawn see-through, never as a solid bar. No large flat area of one paint.
7. Then on every race and both sexes, if it's worn; then in the game.

WoW's pictures stay in `/tmp`, never in this repo. How a set of armour is moulded: `scripts/suits/SETS.md`.
