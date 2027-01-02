# Sounds: what the game needs, and where to get it

The record Steve asked for (2026-12-15): every sound the game and its mobs need, and which free library has it, so a
new mob or feature knows what to fetch. The full catalogue of every library in Sonniss's #GameAudioGDC bundles (2015
to 2026, 2,124 libraries, tagged by a keyword pass: magic, combat, creature, machine, ambience, foley, ui, modern,
other) is `docs/sound-libraries.tsv`; this page is the curated part.

## Where sounds come from

- **In the game now:** the premium set (2026-12-15) is one sprite, `public/sounds/sfx.ogg` + `sfx.json`, built by
  `python3 scripts/build-sfx.py <questfall-sound-src clone> <folder with OGA Bow.wav>`: its `CUES` table says which
  Sonniss file (and take, start, length, layers) makes each sound; `ALIAS` reuses a cue. Cues: `p_*` melee and the
  Warrior's moves, `cast_<missile>` / `land_<missile>` for every projectile (`missileOf` in `src/ui/audio.ts` maps a
  shot's kind, ability and class to its missile), `u_*` loot and UI (`u_epicDrop` the epic drop, `u_questReady` a quest's objectives all done: CB Dreamcatcher's harp glissando). Each `sfx` function
  plays its cue when loaded, else the old CC0 recordings / synth. Still CC0: footsteps, hooves,
  leather, coins. Since 2026-12-18 nothing is synthesised once the sprite has loaded (Steve: "update all synth beeps"):
  quest item/accept/ready/hand-in, level-up, Hearthstone cast, buttons, camp cleared and achievements, Release Spirit,
  Resurrect, flights, Overpower and the brute's wind-up all have `u_*` cues (the synth stays as the fallback). To add a sound: add a cue
  to `CUES`, rebuild, play it in `sfx` with a fallback, bump `VERSION` in `public/sw.js`.
- **Abilities** (2026-12-24): `src/ui/skillSounds.ts` says what each plays as it's cast, lands and ticks: `SKILL_SOUNDS`
  every later skill, `MOVE_SOUNDS` the first eight of each class by its own name for them. The cues are `s_*`
  (`sfx.cue(key, volume)`). A new skill needs its row there. The world's events (a place found, a boss down, a rare elite
  about, a chest, a companion, the gryphon) have `u_*` cues and an `sfx` function each.
- **Sonniss #GameAudioGDC** (chosen 2026-12-15): professional libraries, free, royalty-free in games, no credit
  needed (licence: sonniss.com/gdc-bundle-license). They may NOT be handed on as loose sound files, so the sources live
  only in the private repo `stephen-gale/questfall-sound-src` (Ogg, the zips' folder layout, `listing.tsv`), never in
  this public repo or its `models` branch; the game ships only the trimmed sounds it plays.
- **Fetching:** Sonniss's server sits behind a Cloudflare bot check, so scripts (here or on the Mac) can't download.
  Steve downloads a zip in his browser (sonniss.com/gameaudiogdc; 2026 at gdc.sonniss.com) on the Mac, and a Remote
  Control session there converts the wanted libraries into the private repo. Ask for a part by its bundle and number
  (the `bundle` column: `2020/3` = GDC 2020 Part 3; `2023/N` = the 2021-23 bundle's Part N of 14).
- **Fetched so far:** GDC 2015/5, 2017/4, 2018/1, 2018/3, 2020/2, 2020/3, 2020/12, 2023/2, 2024/2, 2026/1-5
  (fantasy-usable libraries; modern ones dropped; the zips hold only a few files per library). 2026/5's SoundBits Vox
  Bestiae failed to decode (re-download). Optional: 2020/1, 2019/5. Gaps: bows (CC0 Bow.wav used), boar/pig, bats,
  bear and big-cat roars, rodents, cave drips.

## The player's sounds

| Sound | Plays on | Library (bundle) |
|---|---|---|
| Sword, axe, mace swings | `swing` | David Dumais Weapon Swings (2020/3); Melee Weapons 1 (2023/2), 2 (2026/2); Justsoundeffects Melee Weapons (2024/2) |
| Blade on flesh, heavy hits, crits | `hit` | DD Melee Weapons 1-2; 344 Audio Historical Weapons 2, Cinematic Fight 1 (2026/1); Shapeforms Hit & Punch (2020/9) |
| Blocks, parries (metal on metal) | `blocked`, `parry` | DD Melee 1-2; Double Trouble Medieval Armor and Impacts (2017/3); Pole Position Metal Hit Sweeteners (2024/6) |
| Charge, Thunderclap, Whirlwind | `charge`, `thunderclap` | Colossal Impacts (2026/2); 344 Audio Air Designed (2026/1); Effective Trailer Booms (2019/2, 2026/2) |
| Bow and crossbow | `shot` (arrow) | Eiravaein Works Nocked (2019/2, bows); 344 Historical Weapons 2 (2026/1) |
| Gun | `cast_gun`, `land_gun` (`GUNFIRE`, audio.ts: they take the bow's place for a Hunter with a gun) | A tank cannon's shot, sped up, with a mortar's crack; a cannonball's impact |
| Mage: Shoot, Fire Blast, Pyroblast, Ignite | `shot`/`shotHit` (spell) | DD Spells Magic 1, Magic Sound FX 1 (2020/3), 2 (2023/2); 344 Elemental Palette (2026/1); Gregor Quendel Designed Fire (2018/3) |
| Mage: Frostbolt, Ice Lance, Frost Nova | `shot`, `trap` | DD Ice & Frost Magic 1 (2020/3); Alexander Kopeikin Designed Ice (2026/2); BluezoneCorp Ice Cracking (2023/2) |
| Arcane Missiles, shields, holy, shadow | `shot`, abilities | DD Magic Sound FX 1-2; Kopeikin Emotion and Magic (2026/2); CB Dreamcatcher (2023/2); Sound Spark Magic Spells, Buffs and Attacks (2019/5) |
| Lightning (Shaman, zaps) | `zap`, `shot` | DD Electricity Magic 1 (2020/3); Sound Spark Electric Arcs (2020/12); InMotionAudio Arc (2026/3) |
| Druid, nature | abilities | Rogue Waves Druid Magic (2023/8); Bluezone Forest Creature (2020/2) |
| Grunts and effort voices | `charge`, `hurt`, `die` | SoundBits Vox Hominis (2026/5); Pole Position The Grunts Library (2023/7) |
| Loot drop, epic drop, pickup | `drop`, `pickup` | ESM Fantasy Game 2 (2026/2); InspectorJ RPG Orchestral Essentials (2023/2); Effectsworks Coinage (2018/3) |
| Heartbeat below a fifth of health | `heartbeat` | Airborne Sound Human (2018/1), by `scripts/heartbeat.py`, a file by itself |
| Quest, level-up, holy chime, Hearthstone | `questDone`, `levelUp`, `holy`, `hearth` | ESM Fantasy Game 2; InspectorJ RPG Orchestral Essentials; CB Dreamcatcher; Prismo Singing Bowls (2019/5) |
| The three dings (`src/ui/ding.ts`): a level, an achievement, a new standing | `u_levelUp`, `u_achieve`, `u_standing` | Each layered and tuned to one chord, landing 0.27 s in: Soundopolis timpani, Mechanical Wave Cinematic Feel horn and boom, InspectorJ RPG Orchestral Essentials organ, CB Dreamcatcher harp, a hand bell |
| Enter world (a drum and a dragon's roar) | `enterWorld` | Soundopolis Percussion 01 timpani + Varazuvi Hollywood Dragons (2015/5); Mechanical Wave Cinematic Feel boom and horn (2024/2) |
| Menus, equip, learn | UI | ESM Fantasy Game 2; CB Organic UI (2026/2); 344 Antique Books (2026/1) |

## Mob voices

Each mob wants up to four sounds: **notices you** (`campWoke`), **attacks** (`windup`), **hurt** (`hit`, a few at
most), **dies** (`kill`); casters also need their spell (`shot` by kind: fireball, waterbolt, lightning, shadow, hex,
moonfire, rock). Mobs share a voice family, pitched and layered to tell them apart.

**In the game (2026-12-15):** `src/ui/voices.ts` maps every mob type to a family and pitch; `VOICES` in
`scripts/build-sfx.py` gives each family's cues (`v_<family>_a` the camp turning on you, `_x` a blow winding up (about a
third of them), `_d` dying). The camp's call is the nearest of it, once each time it turns on you (`campCalls` in
view.ts); at most one voice every 0.45 s. No hurt sounds yet. Families from the fetched libraries: orc, troll, small,
murloc, man, woman, undead, ghost, dog, worgen, cat, bear, boar, herd, raptor, trex, dragon, snake, bird, pterro, bat, bug,
rock, air, water, fire, ooze, tree, saw (shredder chainsaw), mech, monster (anything unlisted), and since 2026-12-24 horse, goat,
demon, demoness, bones (skeletons, who'd groaned like zombies), wasp, frog, sea, robot, arcane, ice and horror (tentacles, the faceless).
Every family has all three kinds. A new mob: add its type to `VOICE` (`audio.test.ts` fails without). The table below is the wish list for richer families (most libraries fetched hold only a few files).

| Family | Mobs (type ids) | Library (bundle) |
|---|---|---|
| Orcs, ogres, trolls, big brutes | trogg, troggcaster, orc, orccaster, ogre, ogremage, troll, trollaxe, trollhexer, foresttroll, foresttrollaxe, sandtroll, sandtrollhexer, mosscannibal, hobgoblin | Sounds Great Orc Creature Library (2020/12); Bluezone Mountain Dweller Orc (2020/2); Gamemaster Troll Monster Vocalizations (2017/4); SpillAudio Character Troll (2023/13); ESM Humanoid Creatures 4 (2026/2) |
| Beast-headed humanoids | gnoll, gnollbrute, gnollmystic, quilboar, tauren, taurencaster, centaur, centaurbrute, centaurcaster, satyr, satyrcaster, satyrrogue, makrura, makrurabrute | the orc family pitched, with Dogs (gnolls), Pig (quilboar: Coll Anderson Pig 2015/1, Pig Farm Groan 2020/1), Camel Growl (tauren, centaurs: 2020/1), Farm Animals (satyrs: Mechanical Wave 2024/2) |
| Small and squeaky | goblin, goblincaster, kobold, murloc, tideseer, gnome, sparkwright, leper gnomes | Articulated Fun Monsters (2018/1); Chris Alan Little Fighter Guy (2018/6); Gamemaster Fun Character Voices (2017/4); murlocs add bubbles (Articulated Bubbles 2020/1) |
| People (bandits, elves, dwarves) | bandit, banditmage, woodbandit, pactwarlock, pactenforcer, nightelf, nightelfdruid, ironguard, firebinder, dryad, dryadthorn, archer, succubus (a whip's crack for her attack) | Vox Hominis (2026/5); Pole Position Grunts Library (2023/7); Articulated Fight Vocalizations (2019/1); Chris Alan Hand-to-Hand Combat (2018/6) |
| Undead | anubisath, eredar, gravewarden, plaguebrewer, deathstalker, ghoul, mossflayer, zombie, abomination, abomspewer, bones_sword, minion, brute, skelmage | Coll Anderson Monster Zombie Vocal (2015/1); 344 Zombie Specimens 2 (2023/1); Glitchedtones Zombie (2019/2); ESM Humanoid Creatures 4 (2026/2); bones: Membrans Bone Crackings (2015/3) |
| Ghosts | banshee, apparition | Articulated Ghosts (2017/1), Ghosts Return (2019/1); 344 Supernatural Ghosts (2020/1), Ghostly Presences (2026/1); Fox Ghost Whoosh (2020/4) |
| Wolves and worgen | wolf, canyonwolf, silvermane, worg, worgen, worgencaster | 344 Dog Vocalisations (2026/1); Bart Kamski Dogs (2019/1); Soundopolis Dogs (2020/12); worgen add ESM Halloween's werewolf (2026/2) |
| Big cats | tiger, panther, lion, lioness | SoundBits Collected Animals (2020/12); Phase 4 Monster Roars (2020/5) pitched (no real big-cat library found yet) |
| Bears and big furry | bear, plaguebear, yeti, furbolg, furbolgshaman, moonkin, moonkincaster | Articulated Yeti Monster (2018/1); Bluezone Forest Creature (2020/2); Olivier Girardot Monsters (2018/4) |
| Hooved beasts | boar, plagueboar, kodo, stag, strider | Roaring Stags (2016/5); Ivo Vicic Red Deer (2018/4); Camel Growl (2020/1); Pig (2015/1); hooves: Animal Footsteps Foley Hooves (2023/13) |
| Dinosaurs and reptiles | raptor, velociraptor, trex, corehound, thunderlizard, basilisk, crocolisk, turtle | 344 Dinosaurs 1-2 (2026/1); Fox Dino Roars & Growls (2018/3) |
| Dragons | whelp, drake, drakonid, drakonidcaster, chimaera, windserpent, skycoil, manawyrm | Varazuvi Hollywood Dragons (2015/5); Fox Dino Roars; Phase 4 Monster Roars (2020/5) |
| Snakes and naga | serpent, snake, naga, nagacaster | Dinosaurs (hisses), Bluezone Cave Creature (2020/2); naga add water magic |
| Birds and flyers | harpy, harpycaster, owl, vulture, roc, gryphon, hippogryph, pterrordax, faerie | Now (2026-12-21): the pterodactyl's raspy screech pitched up over a hint of the Red Kite; in death one crow caw slowed to a croak (the kite alone squeaked like a mouse, the crow's caws laughed like a duck). Wanted: Soundmind Predatory Birds (2019/6); Discover Oregon Ravens (2018/2); Jake Fielding Red Kite (2024/2); wings: Joshua Reinhardt Creature Footstep and Movement (2020/5) |
| Bats | bat, nightwing | Bluezone Cave Creature (2020/2) pitched up; wings as birds |
| Bugs, spiders, crabs | spider, spiderlurker, tarantula, scorpid, silithid, silithidcolossus, silithidreaver, silithidwasp, crab | Red Libraries Mutant Insects (FLYING) (2020/9); Bluezone Crab Creature (2020/2); Animal Footsteps Arachnids / Insects / Crustaceans (2023/13); SoundHolder Beehive (2017/8) |
| Elementals and golems | airelemental, waterelemental, rockelemental, earthcaller, rockcaller, golem, golemling, giant, bogbeast | DD Air / Water Magic (2020/3); Gregor Quendel Designed Fire and Rocks (2018/3); PMSFX Rocky Impacts (2020/5); Mattia Cellotto Rocks Momentum (2016/2); giant's steps: Colossal Impacts (2026/2) |
| Oozes | ooze, tarooze | Articulated Bubbles (2020/1); BluezoneCorp Biohazard Organic Textures (2023/2); GAF Liquids Materials (2016/2) |
| Trees | treant, treantcaster | Effectsworks Creaks, Squeaks & Squeals (2018/3); Gibson and Ansell Got Wood (2018/3); BluezoneCorp Forest Textures (2023/2) |
| Machines | shredder, harvestgolem, harvestwatcher | Shredder: Mechanical Wave Lumberjack (2024/2), SoundHolder Chainsaw (2016/5); golems: BluezoneCorp Steampunk Mechanical Sounds (2023/2), Steampunk Machines (2024/1), Antique Mills (2017/8) |

## Ambience (Steve, 2026-12-15)

**What plays where** is one table, `src/ui/soundscape.ts` (2026-12-24): each place's bed of ambience, music, footsteps and
far-off sounds (dripping water, chains, falling stones, steam, whispers, chimes, a church's toll, thunder). A zone goes
by its look (`LOOK`), a dungeon or raid by who built its halls (`HALL`), and `PLACES` holds the ones that differ. **A new
zone, dungeon or raid is heard at once by its look or halls; give it a row in `PLACES` if that's wrong for it.**
`audio.test.ts` fails if a bed, a piece of music or a cue is missing or unused, or if somewhere under a roof has weather.

**The beds** (`AMBIENCE` in `scripts/build-sfx.py`, `public/sounds/amb_<bed>.ogg`: 30 s loops, 32 kHz mono, loaded when
first needed). Zones: forest, moonwood, haunted, swamp, jungle, crater, desert, snow, peaks, cove, canyons, fields,
highlands, savanna, plague, felwood, nether. Dungeons: cave, crypt, scarlet, scourge, gaol, keep, blackrock, tinker,
titan, elven, sunk, hive. And the camp fire (`amb_fire`), louder within 16 m of one (`FIRE_KIN`, `campFire` in world.ts).
The weather's two, rain and gale, play over the zone's own (`src/ui/weather.ts`).
Rebuild some with `build-sfx.py SRC CC0 desert snow`, or only the sprite with `nobeds`.

**Levels are for a phone (2026-12-24).** A phone's speaker plays next to nothing below 300 Hz, so sounds levelled as a
whole came out wildly uneven on one: the crypt's music and two of the sword's six swings were silent, the desert's bed
nearly so, the jungle's insects loudest of all. Everything new is measured above 300 Hz, weighted as the ear is: beds at
-26.5 dB (`BED_PHONE`), music at -23 LUFS (`PHONE` in `build-music.py`), and the sprite's cues by `LEVEL` (voices -16,
abilities -20). The older cues keep their `TRIM` in `src/ui/audio.ts`; don't give a levelled one a `TRIM` too. In a bed,
what stands out (an owl, a clang) is eased back, as it comes round every half minute.

**Steve's taste:** calm and subtle; no birdsong, crickets or flies (2026-12-17: the countryside bed "sounds like there's
bees"; `Amb_Countryside_Day_Flying_Insects_Birds` never again), so only Ashenvale's forest keeps its far birds, and the
city hears only the wind under them (`lp`). `AMB_VOLUME` is 0.28 after two halvings. The city, settlements and home
screens are calmer still (`CALM`), the city's footsteps a soft scuff, and the bells (`a_bells`) toll far off every
2½-4½ minutes in a town with a church.

The table below lists more to fetch.

| Where | Library (bundle) |
|---|---|
| Camp fires | Ivo Vicic Campfire - Bonfire FX (2026/3); The Sound Keeper Small Fire (2018/6) |
| Church and abbey bells | Ivo Vicic Church Bells (2026/3); Ivo Vicic Bellmen (2023/2) |
| Storms, rain, wind | Jake Fielding Interior Wind Rain and Storms (2026/3); Sonic Bat Stormy Night (2026/4); Discover Oregon Wind and Storms (2018/2); Invisible Storm, gale and thunderstorm (2019/2) |
| Snowfields, peaks | Just Sound Effects Highlands of Norway (2026/3); Robin Barstow Winds of Dovrefjell (2017/7); Articulated Winter Forest (2018/1) |
| Pirate cove | Just Sound Effects Rocky Coast of Norway (2026/3); West Wolf Seaside Nature and Waves (2019/7) |
| Forests, Moonwood, jungle, swamp | Justsoundeffects Forest Ambiences, Forests of Norway (2024/2); Pole Position Costa Rica Jungle (2019/4); RedSonic Crickets and Frogs (2017/6) |
| Haunted woods, caves | Bluezone Nightfall (2020/2); Olivier Girardot Underground Atmospheres (2018/4); Systematic Sound Dark Drones (2023/13) |
| Dragon peaks (lava) | Discover Oregon Lava from Kilauea (2018/2) |
| City, tavern, market | Jake Fielding British Walla and Crowd (2026/3); Systematic-Sound Towns & Villages (2020/13); Mononeshot Medieval Smithy (2017/5); SoundBits The Blacksmith (2017/8) |

## Music (Steve, 2026-12-17)
WoW-like: slow, soft, drum-free pieces played now and then with long silences between, quiet enough to pass for
ambience. CC0 from OpenGameArt via the zuujis-cc0 mirrors (`github.com/zuujis-cc0/opengameart-music[-N]`), listed by
key in `scripts/build-music.py` (credits in `public/sounds/CREDITS.md`). Never WoW's own tracks (Blizzard's; the repo
and site are public). `TRACKS` in `src/ui/soundscape.ts` counts each key's pieces, and its tables say which place plays
which. Since 2026-12-24 dungeons and raids have their own by who built them (scarlet: a chant and a cathedral; scourge,
blackrock, titan, elven, sunk, tinker, keep), as do the Plaguelands, the Barrens and Outland (nether).
Picked by mood, spectrogram and measurement (no steady beat, few hits a second), not by ear: swap any Steve doesn't like.
Turned down by him as synthy or too modern: Yoiyami's Sunset Plains kin, Tozan's (all now out), Kothari's Forest Glade.
