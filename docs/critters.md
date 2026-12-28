# WoW's critters: the census, and ours

Steve, 2026-12-28, picking from the list of what was still missing from WoW: "1, 2, 3, 4, 6, 7, 9". This is gap 7: the small animals about the ground in every zone, in most cities and in two dungeons out of three.

## Where each lives

`scripts/critters/critters.txt` has every zone, dungeon and city: what WoW has there and how many, how many of ours stand on WoW's spots and how many are put about besides, and why any is left out. `census.py` makes it, and `src/ui/critterSpots.ts` from it.

- **The spawns** are cmangos's (classic, tbc and wotlk databases) and pfQuest's; a place they had few or none for was looked up on each critter's page at warcraft.wiki.gg, as it was in October 2010 and as it is now.
- **On WoW's own spots**: a zone's spawns were laid over our map by matching its mob camps (`scripts/wow-maps/groups.txt`) to WoW's, so about 57 zones have theirs where WoW does, to a few metres. Moonglade, dungeons and cities have theirs scattered.
- **How many**: our maps are seen 25 m by 45 at a time and WoW's a hundred yards, so a zone is filled up in WoW's proportions to one critter in 900 m² of open ground, and never more than one in 230. Farm animals, crabs, and those there's one of keep to their own spots.
- **After Wrath**: fifteen places had none, or next to none, until Cataclysm or Mists of Pandaria (the Eastern Plaguelands, the Badlands, Silithus, Orgrimmar and others: `later.txt`). Theirs are the ones put there then.
- **None, as in WoW**: Deadwind Pass, Crystalsong Forest, Wintergrasp, the Scarlet Enclave, Ironforge, and the dungeons listed so in `critters.txt` (Ragefire Chasm, Molten Core, Ulduar and the like).
- **Counted again** (2026-12-28, after Steve's "double check"), from the spawn tables to ours: every place came out the same but two. Dustwallow Marsh's 30 Giant Marsh Frogs were added to WoW in the Burning Crusade, after the list used for the old world; Dragonblight's 29 Snowshoe Hares are filed as beasts, not critters. Both are in.
- **Left out**: beasts that fight back (they are mobs), stabled mounts and pack mules, what comes only on a holiday or for a quest, the Deeprun Tram's and Arathi Basin's; the rats, frogs and turtles of Dalaran's Underbelly, which ours has not; fish, parrots and other birds (`wildlife.ts` has those), a few people's named pets indoors, and two with no picture to be found (Nibbles, Blood Parasite).

## What each looks like

One model a shape, as WoW has, in each kind's own colours. Every shape was built twice. The first (2026-12-28, morning) was passed from small snapshots, and Steve caught it: "The cows head looks very wrong. Double check all against more references and census". The second was set, large and from five sides, beside WoW's own models:

- **WoW's model as it stands, by display id**: `https://wow.zamimg.com/modelviewer/<live|wrath|classic>/webthumbs/npc/<id % 256>/<id>.png`. A creature's ids are `DisplayId1` to `4` in cmangos's `creature_template`: look at **every** one, as each is a coat of its own. Six ids have no picture there; for those and what came after Wrath, a screenshot from warcraft.wiki.gg. None is kept in this repo.
- **Ours beside them**: `node scripts/critters/sheet.cjs <out> <pictures>`.
- **Coats**: where WoW gives a kind several, ours has them in equal shares (`also`, `critterKinds.ts`). The first round had one each, and 38 were missing.
- **Colours** are written as WoW's pictures have them; `SUN` in `critters.ts` takes off what our warm sun would add, without which every brown turned orange.

| Shape | Kinds | Coats | Beside WoW's: what it has now, and what still differs |
|---|---|---|---|
| `rabbit` | Rabbit, Hare, Arctic, Alpine and Snowshoe Hare, Fluffy, Thudder | brown, white | ears upright and broad, whiskers, white muzzle and feet |
| `squirrel` | Squirrel, Grizzly, Infected, Noarm, Alpine Chipmunk | one | sat up, brush leaning back; it had a cream tip WoW's has not |
| `rat` | nine rats, Mouse | black, brown, white | long pointed face, teeth, ringed bare tail |
| `marmot` | Prairie Dog, Borean and Brown Marmot | one | upright, paws at the chest, cream round the muzzle |
| `skunk` | Skunk, Mountain Skunk, Flora | one | black, a grey sheen on the back, white streaks on the head, plume from its root |
| `frog` | Toad, Frog, Giant Marsh Frog and six more | green, orange, olive, toad | eyes set in the brow, mouth line, blue thighs, orange feet |
| `snake` | Snake, Adder, Moccasin, Rattlesnake, Sidewinder | eight between them | ringed, spotted or plain; drawn thicker than WoW's so a phone shows it |
| `deer` | Deer, Fawn, Bambina and her mother, Sickly and Infected | one | slim neck, pale throat, spots on the rump; the infected ones' wounds not drawn |
| `gazelle` | Gazelle, Sickly Gazelle | black, red, tan | ringed horns, dark flank line, white breast and stockings |
| `cow` | Cow, Bess, Spectral Bovine | one | broad head, black cheeks either side of a white blaze, pink muzzle, ears out level, bell on its strap |
| `sheep` | Sheep, Ewe | white, black | lumped fleece, dark purple face and legs, ears out |
| `ram` | Ram, Riding Ram | grey, black, brown, white | horns as thick as the brow, round to beside the jaw, breast in locks, feathered feet; WoW's coat is shaggier |
| `horse` | Horse, Old Blanchy, Young Blanchy | chestnut, bay, grey | heavy, mane to both sides, dark legs over white feather; WoW's neck is more arched |
| `swine` | Swine | one | high thin bristles, tusks, pink snout, dark feet |
| `chicken` | Chicken, Chicken Escapee | white | comb and wattles, wings laid in feathers; its blush is softer than WoW's red mask |
| `turkey` | Turkey, Fjord Turkey | one | ribbed fan edged tan, blue head, red wattles |
| `penguin` | Glacier, Tundra and Fjord Penguin | red plumes, gold plumes | open hooked beak, plumes hanging either side |
| `cat` | Cat, Badluck, Effsee, Salome, Mr. Bigglesworth | cream, silver, black, ginger | striped where WoW's is, tail low and up at the tip |
| `roach` | Roach, Cockroach, Tainted, Nether | one | amber shield with its dark mark, feelers as long as itself |
| `beetle` | Beetle, Fire, Gold, Dung | red, gold, fire, bronze | domed shell between high spiked knees |
| `spider` | Spider, Blood, Crystal, Skittering Cavern Crawler, Plagued and Frozen Insect | green, olive, slate, rose | round belly, legs up and over |
| `scorpion` | Scorpion, Stripe-Tailed Scorpid | tan, black, yellow, red | great claws, jointed tail over the back |
| `maggot` | Maggot, Larva, Devouring Maggot | brown, white, gold, violet | no face but a toothed mouth between thick lips |
| `crab` | Crab, Shore Crab, Lava Crab | brown, sand, blue, red | one claw heavy, eyes on stalks |
| `lizard` | Spiky Lizard | one | low, dark, red spines (from a screenshot: too late for our lists) |
| `croc` | Sewer Crocolisk | one | six legs, long jaw, ridged back; it had been the lizard's shape |
| `turtle` | Turquoise Turtle | one | high plated shell, thick neck (from a screenshot) |
| `broom` | Broom | one | bound red grip, yellow bristles |
| `wisp` | Wisp, Shen'dralar Wisp | two | a ball of pale light with motes behind |

## How they're made, and what they cost

`critters.py` builds each from soft shapes run together (220 to 2,900 triangles; needs numpy, scikit-image and fast-simplification), `critters.mjs` packs all into `public/models/critters.glb` (485 KB, fetched once). The same corners say which joint they hang on and which of the coat's colours they take, so there are no skeletons or textures: the shader does both (`src/ui/critters.ts`).

Only those near the screen are moved or drawn, a draw a kind and one for the shadows. Timed on a software renderer, a frame with them against one without (2026-12-28, the second models): Stormwind 160.2 ms against 160.6, Elwynn 93.5 against 91.0, Dustwallow 76.0 against 71.6, Karazhan 71.3 against 70.0: up to 6% longer, as with the first, for 4 to 6 more draws; moving them is 0.01 to 0.03 ms of it. Not timed on a phone.
