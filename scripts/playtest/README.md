# The playtest and its log

`log.json` says what has been tested: each zone and class, the day, the commit, how many runs and what they found. With each
goes a print of what the test depended on (a zone's layout, mobs, guardian, quests and models; a class's moves, talents and
sets), so the log knows what has changed since.

**Before any test:** `npm run playtest:due` (half a minute; `-- play` for one check). Test only what it lists. **After:** write the results in and commit
the log with the change:

    npm run playtest:build
    Z=westfall,redridge OUT=/tmp/a.jsonl node /tmp/playtest/play.mjs
    npm run playtest:add -- play /tmp/a.jsonl

| Check | What it does | Run |
|---|---|---|
| `walk` | follows the arrow on foot to every camp, landmark, chest and pass | `walk.mjs`; `Z=` zones |
| `play` | every class in a zone with quests: flight, board, a quest, the guardian, hand-in, home | `play.mjs`; `Z=`, `CL=` classes, `LV=`, `SEED=`, `QUEST=assault` only such quests, `HOW=green\|blue\|set0` to `set12` (the class sets, by place in `EPIC.budget`) |
| `classPlay` | a changed class in a spread of eight zones | the same, `CL=` that class |
| `rift` | a changed class, or its sets, in a spread of dungeons and raids | `rift.mjs`; `CL=` that class, `Z=` a few steps |
| `dungeon` | a whole dungeon or raid: the way in, its bosses, home | `rift.mjs`; `Z=` steps of the road by id (`ROAD` in `rifts.ts`: `crypt`, `crypt+`), or `stone` (levelling and Tier 0), `half` (Tier 0.5), `raids`, `far` (Outland's and Northrend's dungeons) or `all`, each by one class, in turn, in the set the places before leave (`LESS=1`: the one before that); `N=1`; `RUN=1` runs past everything to the boss, which should cost falls and save little time |
| (not logged) | whether every ability earns its place: what a press adds on 1, 2, 3 and 5 enemies (`WORTH=1`), or every set of four and a Primary fought on lone mobs, packs and a tough one, and how much slower the best with each ability is than the best without | `loadouts.mjs`; `CL=` one class, `LV=`, `STYLE=`, `PART=i/n` a share of the sets, `N=`, `BARE=1`, `OUT=`. Under about 60 sets the last table is mostly noise |
| (not logged) | one boss, one life, the same for every class: wins, time, damage dealt and taken by kind; for balance (`BOSS_EASE`) | `guardian.mjs`; `CL=`, `Z=` steps or `all`, `N=`, `STYLE=`, `ONE=1` a style a round, `SUB=1` a raid's other bosses instead, `LESS=1` a set further back (`2`: two), `Z=stone` the levelling dungeons, `half` Tier 0.5, `LV=` another level, `FIND=1` how many times as hard his blows could be before it loses; tried without editing: `BHP=`, `BBLOW=`, `QUICK=`, `SIDEX=`, `CLASS=` (JSON), `EASE=` (a file). `least` is the lowest your health got |
| (not logged) | a zone's quest boss, one life, every class in greens: wins, time, lowest health; to weigh `LAIR` | `questboss.mjs`; `Z=`, `CL=`, `LV=`, `SEED=`, `BLOW=` |
| (not logged) | what questing costs in health: camp to camp in a zone, every fight's lowest health, blows landed, falls; to weigh mobs' damage (`MD=`) and healing (`HEAL=` a kill's) before changing them | `health.mjs`; `CL=`, `Z=`, `MINS=`, `PRESS=60` a press a second, `REST=0` for a careless player |
| (not logged) | a new character's first hour as a newcomer: flight, board, quests by the arrow, board, home, trainer; levels by the minute, zones, quests, gear, deaths | `hour.mjs`; `CL=` (`dreadknight`: from the Scarlet Enclave, their own quests first), `COL=green\|red` (the zones picked), `SEED=`, `MAX=` minutes |
| (not logged) | the whole road from level 60 in only what it gives: worn as it comes, tokens traded, a place farmed when the next is too hard; runs, minutes and falls a place | `career.mjs`; `CL=`, `SEED=`, `FROM=` a step, `HOW=blue`, `MAX=` seconds a class |
| (not logged) | every class round its side's capitals by the arrow: stone, trainer, market, smithy, inn, flight master, and on | `capitals.mjs`; `CL=` |
| (not logged) | the raids' fights that aren't one boss (`docs/raid-encounters.md`), every class: won or lost, how long, what's left of you | `BOSS=gorgrim,valithria,overlord CL=knight N=3 SIDE=7 npx vite-node scripts/playtest/fights.ts` |
| (not logged) | no invisible walls: every place you're stopped, in every zone, dungeon and city of both sides, against the models drawn there | `npx rolldown -c scripts/playtest/walls.config.mjs`, then `walls.mjs`; `Z=` (`"orgrimar (horde)"` for the Horde's), `PART=`; `GIRTH=1` writes `src/engine/girth.ts` |
| `screen` | a zone in a browser: every kind of mob, landmark and the guardian; errors and missing files | `node screen.cjs`; `Z=` |
| `buttons` | a class's buttons pressed in a browser | `node screen.cjs`; `CLS=` |

- `PART=0/4` to `3/4` splits any of them; `OUT=` is the results file. The browser ones play `dist/` (`npx vite build` first, and `playtest:build`).
- `cast.cjs <dist> <out> <class,..> [ability,..|all] [scale] [zone]` takes five pictures of each ability as it goes off, to see how it looks (`docs/ability-effects.md`).
- `things.cjs <dist> <out> [zone]` pictures everything the game sets down by itself on a hill and in a hollow (chests, quest things, beams, what's thrown, a boss's warning circle), then the quest list, the board and the maps, and prints whatever runs off the screen. Run it after changing any of them, or the screen's lists.
- `memory.cjs` prints what the page holds as it goes from zone to zone: it should level off.
- "Shared code changed" means `sim.ts` or the view changed, which no zone or class owns: test what the change touches, or three zones with every class.
- `SIDE=horde` plays any of them as a Horde character, from Orgrimmar; `CITY=silvermoon` from another of their side's capitals.
- One seed is luck: three or more (`SEED=`) before calling a fight too hard. Don't run browsers beside the plays.
- Log only whole runs (every class for `play`), and only on the commit they ran on.
