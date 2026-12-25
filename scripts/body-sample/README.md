# A WoW-shaped body, one sample (2026-12-25)
A Human man on the game's own skeleton names, to show Steve. **Not in the game; keep it off `main` until he says yes.**
- The figure and its shape targets: MakeHuman's (MPFB2), CC0, from the PyPI package `anny` 0.6.2 (`anny/data/mpfb2`, its own licence file; anny's code isn't used).
- `figure.py` shapes and binds it, `build.py <out> <bare|scarlet>` dresses and bakes it, `paintwork.py` paints it (`mk.sh`: both; about 35 s). Paths at the tops are the thread's own.
- `sample.html` and `src/sampleBody.ts` draw it with the game's renderer, clips and light, reading `public/sample/` (the output; not committed: a copy is `sample-model.zip` in the project's files). `swap()` puts it in the running game under `#autotest`.
- The game's clips play as they are: turns kept, only the hips' rise scaled to the leg, the upper arms brought in 0.24 rad.
- Trials (same night): `hair.py`, WoW's hairstyles (`mk.sh scarlet_loose scarlet_tail scarlet_spiky scarlet_long defias_loose`: outfit, then hair), a Defias Cutpurse on the same body, `mobs()` (bandits drawn as him), the HUD portraits and `doll()` (the Character screen); `ingame3.mjs` takes the pictures.
