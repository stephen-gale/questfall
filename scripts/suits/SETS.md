# Making a class's sets match WoW's, piece by piece

Steve (2026-12-29): the tier sets are the centrepiece of the game, "so iconic, so we cant have sloppy mistakes", every tier as important as the next. The shoulders were worst, but every piece is reviewed. **Take what's there and mould it**; draw a piece again only where it is the wrong shape. Textures must be detailed. **Light is light** (see-through), never solid bars. He must never have to spot-check.

One file a class for the Warrior, Paladin and Death Knight (done, and the standard to reach); the rest have three each, `suits_set_<class>_a.py` (Tiers 0 to 2.5), `_b` (3 to 6), `_c` (7 to 10). A `with suit('plate200', 'knight'):` a tier. Sheet numbers: plate 200 Warrior, 220 Paladin, 240 Death Knight; leather 200 Rogue, 220 Druid, 240 Hunter; cloth 200 Mage, 220 Priest, 240 Warlock, 260 Shaman; plus the tier's place in 0, 0.5, 1, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10. In the scripts' keys a class is its code's name: `knight paladin dreadknight rogue druid archer mage priest warlock shaman`, so `knight_2.5`.

## Looking
- **WoW's own model wearing the set, turned right round in 8 views**: `scripts/wow-look/turn.cjs` (`what: 'worn'`, the pieces' display ids from `pictures.txt`, `part: ['up', 'low']`; its README says how anything is looked at). A piece WoW's viewer has no model of is missing there: use its picture by display id, the whole set's, and a web search's pictures. Never take its absence for bareness.
- **Ours under it**: cut the sheet (`sew.sh`), then `scripts/wow-look/ours.mjs` with `hero: { cls, race, sex, worn: { head: '=plate205', ... } }`. **Look every time, and crop in** on a shoulder, a helm, a breastplate, a belt: judge nothing small. An orc and a woman besides the human man. Make every fix you can see before looking again.
- `WoW's` pictures stay in /tmp: never into the repo.

## Method, for each set
1. From WoW's 8 views write down, piece by piece, what is there: outline from the front, the side and behind; what stands up and how high against the head; how far it reaches past the arm; which way each spike or horn points; how many; which side only; colours (sample them); rims, studs, stones, glow, engraving; what the back looks like.
2. Put ours beside it and list what strays. Fix all of it. Look again. At least two rounds a set; stop only when every line is ticked in all 8 views.
3. Outline first, then colour, then detail. Our bodies are squatter with big heads: keep WoW's proportions **against the head and the arm**, so a shoulder that reaches the eyes in WoW reaches the eyes here.
4. Colours: our light is warmer and darker than theirs. Steel comes out brown: paint lighter and bluer than the sample, then compare.
5. Texture: every plate needs folds or wear (`S`), an engraved line, a lit edge and a dark one, studs or stones where WoW has them. No large flat area of one colour. A big shape is a `form` that's painted, not a bare `banner`.

## Tools (tailor.py has the words; bosskit.py, setkit.py, warkit.py the shortcuts)
- `with form(row, row, ..., slot='shoulders', on='pad', both=True, thick=0.02, hard=False, rise=0.45):` **a painted plate of any shape in the air**, the one to reach for. A row is points `'out,up,forward ...'` in metres on the human, along the painting's x (-50..50); the rows go down its y (0..80). Curved between; `hard=True` keeps the creases. What you paint is what there is of it: `P('~-50,0! 50,0! 50,80! -50,80!', m, t=5, b=6)` is all of it, a jagged outline is jagged. (`!` a sharp corner, `~` curved between the rest.)
- `ar(out, up, low, deep, lean, sq=, back=)` is a row arching over the shoulder from front to back: a domed pauldron is three or four of them, from the neck out. See `valor()` in suits_set_warrior.py.
- Where things are, on the human: shoulder joint 0.21 out, 1.11 up; arm hangs to about 0.55 out; a pauldron sits 0.17 to 0.60 out, 1.05 to 1.45 up, 0.22 before and behind; chin 1.45, eyes 1.62, crown 2.05 up; the head is 0.35 wide each side.
- `horn(path, [radii], m, slot=, on=, flat=, sides=, rings=, both=)` spikes, horns, tusks, snouts, skulls; `banner` a flat sheet (thin only: a thick one looks like a box); `pads` the older single pauldron; `halo(at, r, 'ffd070')`, `ray(a, b, w, 'ffd070')`, `flame(at, h, w, 'ff8020')` **light itself, see-through**: rays, auras, fire, glowing mist, floating stones' shine. A glowing eye or stone is painted (`glow:rrggbb`) with a small `halo` over it.
- Ready made, with `from suits_set_warrior import ...` or `from suits_set_paladin import ...` (read them there first): `edge` a worn rim, `scr` scratches, `BL` ground steel for a horn, `SP` a shoulder's horn, `flat`/`fp` a flat form and its paint in metres, `dish` a round bulging face or skull, `leaf` one blade or feather, `ringed` a banded horn, `deadface` a skull's paint, `scales`, `lick` a painted flame; `tilt` leans a form's rows in to the neck, `around` a ring round the head (crowns, hoods), `air`, `curl` a scroll, `lionhead`, `net` mail, `parchment`, `chain`, `tusk`, `gem`, `shard` a crystal, `rune` a letter of light.
- `on='pad.r', both=False` is the right shoulder alone, its numbers written as if for the left (forms, horns and light). `form(..., step=(14, 14))` cuts a flat form coarser: fewer triangles.
- `both=False` for what's on one side only (WoW's right shoulder often differs from its left): out is + for the character's left; negative out for the right.
- Helms: `with helm(bulge=...)` painted round the head (y 100 brow, 147 eyes, 185 mouth, 215 chin; paint stops about 262), with horns, crests and `form(..., slot='head', on='head')` for what stands off it. An open face stays open. Horns and forms on='head' sit about where asked, from the numbers above: look and adjust.
- Drawing a slot on the sheet replaces the older model of it by itself once wired (the coordinator does that). If your sheet draws no head or shoulders, the older model is still worn: judge it as hard as the rest, and draw it on the sheet if it strays.

- `robe`s: on the Tauren and the Orc a skirt can swallow the belt: look at one of them once (`RACE=orc`), and give the belt a little more `off` if it does. Paint the nape under a helm or hood (y to 262, x past 200): bare skin shows there on an Orc.

## Limits
- Edit **only your class's file**. Shared kits, tailor.py, armourSkins.ts, pictures.txt are the coordinator's: say in your report what you need. Put helpers of your own in your file.
- A shape from setkit.py or warkit.py that needs changing: copy it into your file under a name of your own and mould that.
- Under about 22,000 triangles a set. Run no other browsers or renders, no test suites.
- After each tier passes: `git commit -q -m "<Class> Tier N after WoW's model, all sides" -- scripts/suits/<your file>` (retry if git is locked), so nothing is lost if the work is cut off. No pushes.
- Report: a line a set, what was changed, what still strays and why, and which helms cover hair (h), ears (e), nose and mouth (n).

## Shoulders and sleeves (2026-12-31)
- A big shoulder plate leans with the body it's on: turned down at the outside and, on the two who stoop, an Orc and a Tauren, set back upright (`TILT`, `PITCH`, `LET_OUT`, `laid` in `tailor.py`): they had tipped forward and shown their hollow side from behind. Level, a pair stood up round an Orc's head like a clam. Judge a new one on an Orc man, front and back.
- The sleeve has a place of its own on the sheet (`arm`, `SHEET`). It used to share the boot's, so a suit with both had a dark patch behind the upper arm.
- **Behind the neck** (Steve 2026-12-31): the clothes, neck and mane under a suit are drawn in there as it's put on, for every suit at once (`BROAD`, `ROBED`, `shrugged`, `napeless`, `maneOut` in `src/ui/gearLook.ts`): Orcs', Dwarves' and Taurens' came out through the back. Mend it there, never suit by suit, and look from behind on those three.
