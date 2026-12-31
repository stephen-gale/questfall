# The Druid's forms

Bear Form and Cat Form are the Druid's own people's, as WoW's patch 3.2 drew them (built 2026-12-31; before, the wild grizzly and the jungle tiger). Four bodies, five coats each, each body set beside WoW's own turned round in eight views, and every coat beside its own there.

**Where it is.** Bodies and coats: `scripts/blender/druidforms.py` (`python druidforms.py <Wolf.gltf> <out> nebear|tabear|necat|tacat`), on the wolf's rig, sources under `mobs/<form>` in `questfall-models`. Which one's worn: `src/ui/druidForms.ts`, by WoW's `player_shapeshift_model`. In the game: `View.form` (yours), `enemyModel` (a rival Druid's bear).

| Body | Shows | Coats (WoW's display id: who wears it) |
|---|---|---|
| Night Elf bear | Highest at the rump, long snout with every tooth bared, glowing eyes, crest from crown to mid-back, tassels before long pale ears, painted cheek, ring over a crescent on each shoulder, armband with disc and feather fan, acorn and two leaves on a cord | 29413 plum: green hair; 29415 violet-grey: teal or blue; 29416 pale: white; 29414 blue-black: dark blue; 29417 brown: purple, or none chosen |
| Tauren bear | The same bear with bound horns, a bull's ears, a winged stone hung from each and at its chest, bristled chin, cloth armband with a stone, bird's skull on a beaded cord | 29418 near black, 29419 grey, 29420 gold, 29421 white, 2289 brown: by the hide, darkest to palest as WoW's table |
| Night Elf cat | Sabre teeth, pale ruff, swept crest, long ears laid back, beard, glowing eyes, marks under them, crescent on each shoulder, studded cuffs, collar with three glowing stones | 29407 blue: green hair; 29406 violet: teal or blue; 29408 white: white; 892 blue-black: dark blue, or none chosen; 29405 plum: purple |
| Tauren cat | Mane round the face and under the throat, bull's horns and ears, broad pale muzzle with a ring, slashes on its cheeks, two bound braids, cuffs, tasselled tail | 29412 black, 29411 red, 29410 gold, 29409 white, 8571 brown: by the hide |

The atlas is painted a little greyer than WoW's looks, since the game's light brings colour up.
