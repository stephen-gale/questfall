# How a character looks: WoW's own choices

Steve 2026-12-28: "Get the real customisation options from wow"; "I don't want you to make up hair styles. See what the real ones look like an emulate". So every style and colour here is one WoW has, by its own name (Wrath of the Lich King's list), and each style is modelled after its picture. Nothing of our own invention goes in.

**What's kept.** `Look` (`src/ui/groom.ts`) on the character's profile: a skin, a hair colour and a horn colour by their place in WoW's list, and a hairstyle, what's on the face and horns by name. What isn't chosen stays as the figure was modelled, so a character from before this looks as they did. Changing race or sex keeps the colours' places and drops a style the new one hasn't got (`fitting`).

**Where things are.** Hair and horns `src/ui/hairStyles.ts` (one row a style; the kit that makes them is `hairdo.ts`), faces `facialStyles.ts` (kit `facial.ts`), colours `lookColours.ts`, the rows on the screen `lookRows` in `main.ts`. A closed helm hides the style and shows the hair it was fitted over, in the chosen colour (`underHelm`).

**Nothing hangs through what's worn** (Steve 2026-12-31: "Fix hair, tendrils etc clipping through for starting characters especially"). A style is made for a bare head; `drape` (`src/ui/drape.ts`), at the end of every dressing, measures how far the clothes or armour stand out and lays each lock, braid, beard and tendril over them, a whole lock at a time. Below the collar they go with the chest, not the head, so running and nodding don't pull them through. The kits say which points are a lock, a sheet or a tie (`strands`): a new way of making hair must too, or it's left as made. See it on the move with `CLIP=Running_A AT=0.2 node scripts/hair.cjs`.

**A new race, or a new style.** First its name from WoW's list and its picture; no picture, no build. Then its row, and its name below (`customise.test.ts` fails otherwise). Look at it with `node scripts/hair.cjs`, front, three-quarter and behind, large, beside the picture, and under a helm, a hood and a mask. A colour is given as WoW has it: `asLit` makes it look so in our light. The pictures are Blizzard's, so they are never in this repo.

## Every choice

| Who | Hair | Face (beards, tusks, tendrils, piercings, markings) | Horns | Skins | Hair colours |
|---|---|---|---|---|---|
| Human, men (`human_m`) | Fabulous, Samson, Prince, Spikes, Swept, Scholar, Rogue, Courtier, Loose, Dashing, Barbarian, Monk, Soldier, Peasant, Bald, Slicked, Foxtail | Clean, Bearded, Colonel, Duelist, Goatee, Wizard, Chops, Van Dyke, Mustachioed |  | 10 | 10 |
| Human, women (`human_f`) | Bangs, Bobbed, Bun, Curled, Flipped, Flirty, Full, Layered, Loose, Parted Long, Parted Short, Pony Left, Pony Right, Raquel, Rushed, Short, Simple, Slicked, Soaked, Straight, Styled, Tomboy, Waved, Waved Bob | Unpierced, Earrings, Upper Earrings, Double Upper Earrings, Full Earrings, Nose Ring, Nose & Brow Rings |  | 10 | 10 |
| Dwarf, men (`dwarf_m`) | Bald, Barbarian, Braid, Chonmage, Fabulous, Laurel Wreath, Long, Receding, Scholar, Short, Short Braid, Short Tail, Soldier, Swept, Tail | Full, Double-Braided, Groomed, Short, Grand Mustache, Braided Mustache, Styled, Pointed, Braided, Humbug, Grimbeard |  | 9 | 10 |
| Dwarf, women (`dwarf_f`) | Bangs & Braids, Boar Tails, Bobbed, Braided, Braided Bun, Braided Buns, Braided Tail, Braided Tails, Bun, Cropped, Double-Braided, Flirty, Gathered, Looped, Parted, Short, Short Braids, Tied | Unpierced, Earrings, Upper Earring, Double Upper Earring, Nose Ring, Small Earrings |  | 9 | 10 |
| Night Elf, men (`nightelf_m`) | Braided Tail, Chonmage Braids, Chonmage Long, Long, Long Braided Tail, Mane, Mohawk, Short Braided Tail, Short Tail, Tail, Wild, Windswept | Clean, Groomed, Bearded, Mustachioed, Chops, Goatee |  | 9 | 8 |
| Night Elf, women (`nightelf_f`) | Braided Tail, Braided Tails, Gathered, Hairband, High Tail, Long, Looped, Loose Tail, Short, Short Tail, Soaked, Tomboy | Bear, Blades, Crane, Leaf, Claws, Wings, Serpent, Owl, Shadow, No Tattoo |  | 9 | 8 |
| Gnome, men (`gnome_m`) | Bald, Balding, Combover, Cowlicked, Groomed, Loose, Mohawk, Shaggy, Styled, Wild, Windswept, Wings | Clean, Goatee, Chops, Waxed, Bearded, Handlebars, Styled, Mustachioed |  | 5 | 9 |
| Gnome, women (`gnome_f`) | Boar Tails, Bobbed, Braided Buns, Cute, Looped, Parted, Short, Soaked, Sprouts, Tail, Tied, Tower | Unpierced, Earrings, Small Earrings, Upper Earrings, Full Earrings, Left Earring, Right Earring |  | 5 | 9 |
| Draenei, men (`draenei_m`) | Backspike, Bald, Beaded Braid, Braids, Emo, Foxtail, Horned, Horned Foxtail, Long, Looped Tail, Spiked, Spiked Tail, Swept, Topknot | Bare, Splayed Tendrils, Burns, Chops, Mustachioed, Soul Patch, Goatee, Twin Tendrils |  | 14 | 7 |
| Draenei, women (`draenei_f`) | Bangs, Bounce, Buns, Cute, Elegant, Feathered, Flipped, Hairband, High Tail, Jeweled Band, Nape, Sassy, Shy, Soaked, Straight, Trouble |  | Sweeping, Curled, Arced, High, Spread, Grand, Short | 12 | 7 |
| Orc, men (`orc_m`) | Bald, Braided, Chonmage, Chonmage Long, Crest, Long, Mohawk, Slicked Topknot, Spiked, Tail, Topknot, Wild | Clean, Rough, Groomed Beard, Cropped Beard, Wild Beard, Thick Braid, Twin Braids, Chop Braids, Thin Braid, Chops, Tufts |  | 9 | 8 |
| Orc, women (`orc_f`) | Boar Tails, Crest, Flipped, Horns, Long, Mane, Shaved, Styled, Tail, Tomboy, Topknot, Tufts, Wild | Unpierced, Earrings, Upper Earrings, Nose Ring, Nose & Earrings, Nose & Upper Earrings, Full Earrings |  | 9 | 8 |
| Undead, men (`deathless_m`) | Bald, Barbarian, Full, High, Long, Mohawk, Monk, Scholar, Shaggy, Short, Spiked, Swept, Topknot, Wild, Wisps | Intact, Rot-Kissed, Strapped, Strapped Slackjaw, Strapped Drooler, Rotting, Rotting Slackjaw, Rotting Drooler, Bonejawed, Jawsome, Toothy, Toothy Slackjaw, Cheeky, Cheeky Slackjaw, Putrid, Putrid Slackjaw, Putrid Drooler |  | 6 | 10 |
| Undead, women (`deathless_f`) | Boar Tails, Bobbed, Long, Loose, Parted, Shaggy, Short, Soaked, Sprouts, Styled, The Bride, Tomboy, Unkept, Wild, Windswept | Intact, Stitched, Strapped, Rotting, Bonejawed, Toothy, Cheeky, Putrid |  | 6 | 10 |
| Tauren, men (`tauren_m`) |  | Clean, Bearded, Ringed, Braid, Double Braids, Triple Braids, Ringed & Braided | Broken, Buffalo, Bull, Capped, Charger, Curled, Gorefest, Longhorn, Lyre, Ringed, Snapped, Tiny, Tipped | 19 | 0 |
| Tauren, women (`tauren_f`) | Maned, Tufts, Tails, Braids |  | Buffalo, Charger, Close, Gougers, Horned, Long, Low, Small, Snapped, Stubs, Upturned, Wide | 11 | 0 |
| Troll, men (`troll_m`) | Bald, Braids, Crest, Mohawk, Plume, Receding, Scruffy, Tail, Topknot, Windswept | Tusked, Gougers, Mammoth, Upturned, Bridle, Tusked Mask, Warpaint Gougers, Striped Mammoth, Painted Upturned, Painted Bridle, Spotted Mammoth |  | 6 | 10 |
| Troll, women (`troll_f`) | Braided Crest, Braids, Fauxhawk, High Tail, Mohawk, Mota, Sheared, Swept Braids, Topknot, Wrapped Braid | Nibblers, Short, Straight, Upturned, Long, Oni |  | 6 | 10 |
| Blood Elf, men (`bloodelf_m`) | Chonmage Braids, Chonmage Long, Falcon, Feathered Part, Flipped, Foxtail, Headband, Long Bangs, Mane, Parted Long, Slicked, Spiked, Swept, Tail, Topknot, Windswept | Clean, Point, Soul Patch, Spike, Pointed Chin, Cropped Chin, Soul Strip, Dagger, Goatee, Styled Chin |  | 10 | 10 |
| Blood Elf, women (`bloodelf_f`) | Bangs, Boar Tails, Bun, Curled, Elaborate, Full, Headband, High Tail, Jeweled Band, Nape, Parted Long, Parted Short, Raquel, Shy, Simple, Soaked, Styled, Tied, Trouble |  |  | 10 | 10 |

Tauren have a fur colour instead of a skin and hair colour, and three horn colours (black, brown, bone).

## Left out, and why

| Who | What | Why |
|---|---|---|
| Blood Elf women | Their ten earrings | No picture found that shows them |
| Tauren women | Loops | No picture found |
| Dwarf men | Topknot | No picture found |
| Dwarf women | Waved Bob | No picture found under that name |
| Troll women | Jungle Flower | No picture found under that name (Sheared, from the barber's pictures, is in) |

## Bosses, mobs and townsfolk

One whose picture shows a style of the players' wears it too: a row in `BARBERED` (`src/ui/mobHair.ts`: whose styles, which hair, which beard, and his hair's colour if he's bald or was modelled with another), put on as he loads in place of whatever hair and tufts he was modelled with. A hat or helm keeps its hair as modelled: leave `hair` out.
One whose beard is none of the styles has a row in `BEARDS` (`beards.ts`) instead, never both. Brows are the hair's colour either way. After changing any, take his picture again (`scripts/companion_icons.py bosses <id>`; `bossPictures.test.ts` says whose are old).

## The Undead's Features

Steve 2026-12-29: "Try matching wow now" (he'd wanted them gentle because "the original design looked off"). A Feature isn't worn but is the face itself: each is a face of its own, `public/models/faces/deathless_<m|f>-<feature>`,
made by `python3 scripts/faces/faces.py ../questfall-models/mobs deathless_m-rotting ...` from its row in `FEATURES` (`scripts/faces/looks.py`; the wounds, bare teeth and hanging jaws are cut by `rot.py`) and swapped in by `refaced` (`src/ui/faces.ts`). Straps and tongues are worn over it (`facialStyles.ts`).
The Undead's bodies are WoW's too, everyone's of that kind: elbows, knees and shoulder knobs of bare bone that show through whatever armour is worn, a spine and claws (`src/ui/barebones.ts`), with nothing in any model's file.
A boss, mob or townsman wears his own picture's Feature: `FEATURED` and `TONGUES` (`faces.ts`), a villain's `face=` (`scripts/villains/people.txt`). One who stands on their body but isn't Undead in WoW (a death knight, a human cultist) is in `UNBONED` (`models.ts`).
