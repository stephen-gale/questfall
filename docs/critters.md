# WoW's critters: the census, and ours

Steve, 2026-12-28, picking from the list of what was still missing from WoW: "1, 2, 3, 4, 6, 7, 9". This is gap 7: the small animals about the ground in every zone, in most cities and in two dungeons out of three.

## Where each lives

`scripts/critters/critters.txt` has every zone, dungeon and city: what WoW has there and how many, how many of ours stand on WoW's spots and how many are put about besides, and why any is left out. `census.py` makes it, and `src/ui/critterSpots.ts` from it.

- **The spawns** are cmangos's (classic, tbc and wotlk databases) and pfQuest's; a place they had few or none for was looked up on each critter's page at warcraft.wiki.gg, as it was in October 2010 and as it is now.
- **On WoW's own spots**: a zone's spawns were laid over our map by matching its mob camps (`scripts/wow-maps/groups.txt`) to WoW's, so about 57 zones have theirs where WoW does, to a few metres. Moonglade, dungeons and cities have theirs scattered.
- **How many**: our maps are seen 25 m by 45 at a time and WoW's a hundred yards, so a zone is filled up in WoW's proportions to one critter in 900 m² of open ground, and never more than one in 230. Farm animals, crabs, and those there's one of keep to their own spots.
- **After Wrath**: fifteen places had none, or next to none, until Cataclysm or Mists of Pandaria (the Eastern Plaguelands, the Badlands, Silithus, Orgrimmar and others: `later.txt`). Theirs are the ones put there then.
- **None, as in WoW**: Deadwind Pass, Crystalsong Forest, Wintergrasp, the Scarlet Enclave, Ironforge, and the dungeons listed so in `critters.txt` (Ragefire Chasm, Molten Core, Ulduar and the like).
- **Left out**: the rats, frogs and turtles of Dalaran's Underbelly, which ours has not; fish, parrots and other birds (`wildlife.ts` has those), a few people's named pets indoors, and two with no picture to be found (Nibbles, Blood Parasite).

## What each looks like

One model a shape, as WoW has, in each kind's own colours. Pictures: `https://static.wikia.nocookie.net/wowpedia` and warcraft.wiki.gg, by the critter's name; never kept in this repo. Ours beside them: `node scripts/critters/sheet.cjs <out> <pictures>`. Verdicts are of the second round, after what strayed in the first was put right.

| Shape | Kinds | What the picture shows | First round, what strayed | Now |
|---|---|---|---|---|
| `rabbit` | Rabbit, Hare, Arctic Hare, Alpine Hare, Fluffy, Thudder | low and long, rump higher than the shoulder, broad ears laid back | ears too tall, thin and upright | matches |
| `squirrel` | Squirrel, Grizzly, Infected, Noarm, Alpine Chipmunk | sat up, a brush as big as itself, cream round the eye, belly and tail's tip | head all cream, brush thin | matches |
| `rat` | nine rats, Mouse | pink ears, feet and a long bare tail, often sat up | none | matches |
| `marmot` | Prairie Dog, Borean and Brown Marmot | stout, upright, pale-bellied | none | matches |
| `skunk` | Skunk, Mountain Skunk, Flora | black, white down the back, a white plume leaning back | plume stood straight | matches |
| `frog` | Toad, Frog, Huge Toad, Biletoad, Lake, Steam, Borean, and Scalawag Frog | wide and flat, eyes on top, splayed toes, each its own colours | none | matches |
| `snake` | Snake, Adder, Moccasin, Rattlesnake, Sidewinder | thin, winding, small head | hardly wound; the Adder's head yellow all over | matches |
| `deer` | Deer, Fawn, Bambina and her mother, Sickly and Infected Deer | a doe: long neck, white spots on the rump, pale belly | too orange; head curled under as it grazed | matches; the infected ones' wounds are not drawn |
| `gazelle` | Gazelle, Sickly Gazelle | near black over a white belly, tall ringed horns; the sickly one green with its ribs showing | face white, too brown; the sickly one too pale, horns pale | matches; rings not drawn at this size |
| `cow` | Cow, Bess, Spectral Bovine | white with black patches, black face, pink nose, a gold bell | patches in squares, bell pink, face white | matches |
| `sheep` | Sheep, Ewe | white fleece, dark face and legs | none | matches |
| `ram` | Ram, Riding Ram | shaggy tan, thick horns curled right round | none | matches; legs less shaggy |
| `horse` | Horse, Old Blanchy, Young Blanchy | Blanchy: cream, dark face, black mane, white feathers | face pale, socks dark | matches |
| `swine` | Swine | mauve-grey boar, high black bristles, tusks | mane a smooth sail | matches |
| `chicken` | Chicken, Chicken Escapee | white, red comb and wattles, orange legs, tail up | comb a block | matches |
| `turkey` | Turkey, Fjord Turkey | black, fan edged tan, blue head, red wattle | breast and legs wrong colours | matches; wings plain, WoW's barred |
| `penguin` | Glacier, Tundra and Fjord Penguin | upright, dark, white-fronted, orange beak, dark plumes drooping behind | plumes yellow and stiff | matches |
| `cat` | Cat, Badluck, Effsee, Salome, Mr. Bigglesworth | slim, long tail; Mr. Bigglesworth white with dark face, tail and feet | Effsee too pale, Mr. Bigglesworth all white | matches |
| `roach` | Roach, Cockroach, Tainted, Nether | amber, long feelers, dark mark on a gold shield | none | matches |
| `beetle` | Beetle, Fire, Gold, Dung | domed back, thick bent legs, each its own colours | none | matches |
| `spider` | Spider, Blood, Crystal, Skittering Cavern Crawler, Plagued and Frozen Insect | big round belly, long thin legs | belly brown | matches |
| `scorpion` | Scorpion, Stripe-Tailed Scorpid | big claws, tail over the back | none | matches |
| `maggot` | Maggot, Larva, Devouring Maggot | fat, cream, ringed | none | matches (Maggot from the Larva's picture, the same model) |
| `crab` | Crab, Shore Crab, Lava Crab | wide, one claw heavy, legs arched over | none | matches |
| `lizard` | Spiky Lizard, Sewer Crocolisk | low, dark red, red spines | too bright | matches; the Sewer Crocolisk is this one large and pale, not a crocolisk's six legs |
| `turtle` | Turquoise Turtle | high shell in plates with pale lines, thick neck | shell flat and blotched | matches |
| `broom` | Broom | a broom sweeping by itself | none | matches |
| `wisp` | Wisp, Shen'dralar Wisp | a ball of pale light with motes behind | none | matches |

## How they're made, and what they cost

`critters.py` builds each from soft shapes run together (220 to 1,700 triangles; needs numpy, scikit-image and fast-simplification), `critters.mjs` packs all into `public/models/critters.glb` (290 KB, fetched once). The same corners say which joint they hang on and which of the coat's colours they take, so there are no skeletons or textures: the shader does both (`src/ui/critters.ts`).

Only those near the screen are moved or drawn, a draw a kind and one for the shadows. Timed on a software renderer, a frame with them against one without (2026-12-28): Stormwind 138.5 ms against 137.8, Elwynn 114.5 against 112.1, Darnassus 142.6 against 139.8, Dun Morogh 72.1 against 70.2, Dustwallow 75.4 against 70.8, Scholomance 68.0 against 66.1: 0.5 to 6% longer, for 2 to 6 more draws; moving them is 0.01 to 0.05 ms of it. Not timed on a phone.
