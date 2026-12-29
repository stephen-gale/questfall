# Playable races: draenei and blood elves

Built 2026-12-24 for Outland, after The Burning Crusade's own (skill `questfall-mob-build`, section 0). WoW has two races here, each a man and a
woman: four figures, all pictured. 44 pictures from Warcraft Wiki were looked at, large, before anything was built; they stay out of this public
repository, so they're named here by file. The older eight races: `docs/design.md`.

Bodies `scripts/blender/race.py` (`draenei`, `bloodelf`; `highelf` is the blood elf with blue eyes, for townsfolk), long legs and shoulders
`src/ui/physique.ts`, armour `scripts/armour.sh`, a hoof left bare under every boot `scripts/hoofed.mjs`, brows tucked under helms `wearFace` in
`src/ui/gearLook.ts`. Every mob and boss of either race stands on these (`src/ui/kin.ts`).

| Figure | Pictures | What it shows | Ours |
|---|---|---|---|
| Draenei man | `Model_updates_-_draenei_male_1`, `Playable_Draenei`, `Uncorrupted_draenei`, `Male_draenei_facialstyles_fullsize`, `Draenei_Anchorite_male`, `Draenei_Caretaker_male`, `Haferet`, `Exodar_Proselyte`, `Might_Draenei_Male`, `Draenei_Male_-_Tier_5_-_Shaman`, `BC_Classic_-_draenei_transparent`, `Draenei_concept_art_BC_1` | A head over a human, vast chest and shoulders on a small waist, blue-violet skin, a plated brow and crest in place of hair, no horns, feelers from the jaw banded in gold, short pointed ears, blue-lit eyes, heavy cloven hooves, a thick tail to the calf | Matches; one skin and one face where WoW has a dozen |
| Draenei woman | `Model_updates_-_draenei_female_1`, `Draenei_female`, `Draenei_female_hair`, `Draenei_female_horns`, `Duna`, `Isel`, `Jihi` | Slim, long-legged, horns swept back and round from the brow, dark hair tied high behind, a thin feeler each side of the face, small hooves, a thin short tail | Matches; the horns stand clear of every helm, as WoW's do |
| Blood elf man | `Model_updates_-_blood_elf_male_1`, `Ui-charactercreate-races_bloodelf-male`, `Blood-elf-male-hairstyles`, `Blood-elf-male-facial-hair`, `Blood_Elf_Commoner_male`, `Blood_Elf_Pilgrim_male`, `Blood_Knight_Adept`, `Blood_Knight_Initiate`, `Bloodmage_Drazial_old`, `Guard_Blood_Elf_Male`, `Silvermoon_Guard`, `Orelis`, `Lightbringer_Battlegear_Blood_elf_male`, `T4_pala_mbelf`, `T4_rogue_mbelf`, `BC_Classic_-_blood_elves_transparent`, `Blood_elf_concept_art_BC_1` | Human height, lean, fair warm skin, long hair (blond most often), long ears straight up and back, long thin brows past the temples, green-lit eyes | Matches |
| Blood elf woman | `Model_updates_-_blood_elf_female_1`, `Blood_elf_blonde_female`, `Blood_elf_maiden`, `Bloodelffemalehairstylefront`, `Bloodmage_Lynnore_old`, `Silvermoon_Guard_female`, `T4_prie_fbelf` | Slighter still, the same ears, brows and eyes, hair falling before the shoulders | Matches |

**Classes** as The Burning Crusade's: draenei Warrior, Paladin, Hunter, Priest, Shaman, Mage; blood elves Paladin, Hunter, Rogue, Priest, Mage,
Warlock. Draenei are of the Alliance; blood elves are of the Horde, and start in Orgrimmar.
**Heights:** draenei 2.25 m (women 2.1 to 2.15), blood elves 1.98 m (women 1.85 to 1.9), beside a human's 1.9.

# Men and women of every race and class

Built 2026-12-26 (Steve: "Create male and female of each class and race combo"). WoW's own pictures of both sexes of nine races were looked at, large (Warcraft Wiki's
960 by 600 models); the Human's are only small portraits there, so `Human_Female`, Whitemane, a Stormwind Guard and Mograine stood in. The pictures: `Draenei_female`, `Draenei_female_hair`, `Human_Female`, `Lady_Katrana_Prestor`, `Marshal_McBride`, `Model_updates_-_blood_elf_female`, `Model_updates_-_blood_elf_female_1`, `Model_updates_-_blood_elf_male`, `Model_updates_-_blood_elf_male_1`, `Model_updates_-_draenei_female`, `Model_updates_-_draenei_female_1`, `Model_updates_-_draenei_male`, `Model_updates_-_draenei_male_1`, `Model_updates_-_dwarf_female_1`, `Model_updates_-_dwarf_male_1`, `Model_updates_-_gnome_female_1`, `Model_updates_-_gnome_male_1`, `Model_updates_-_night_elf_female`, `Model_updates_-_night_elf_female_1`, `Model_updates_-_night_elf_male_1`, `Model_updates_-_orc_female_1`, `Model_updates_-_orc_male_1`, `Model_updates_-_tauren_female`, `Model_updates_-_tauren_female_1`, `Model_updates_-_tauren_male_1`, `Model_updates_-_troll_female_1`, `Model_updates_-_troll_male_1`, `Model_updates_-_undead_female_1`, `Model_updates_-_undead_male_1`, `Night_Elf_Female`, `Sally_Whitemane`, `Scarlet_Commander_Mograine`, `Stormwind_City_Guard`, `Stormwind_Guard`, `Ui-charactercreate-races_bloodelf-male`, `Ui-charactercreate-races_draenei-female`, `Ui-charactercreate-races_dwarf-female`, `Ui-charactercreate-races_dwarf-male`, `Ui-charactercreate-races_gnome-female`, `Ui-charactercreate-races_gnome-male`, `Ui-charactercreate-races_human-female`, `Ui-charactercreate-races_human-male`, `Ui-charactercreate-races_nightelf-female`, `Ui-charactercreate-races_nightelf-male`, `Ui-charactercreate-races_tauren-female`, `Ui-charactercreate-races_tauren-male`, `Ui-charactercreate-races_troll-male`, `Ui-charactercreate-races_undead-female`, `Ui-charactercreate-races_undead-male`, `Whitemane`.

| Class's figure | As KayKit made it | The other, on the same body |
|---|---|---|
| Warrior, Paladin, Death Knight (`knight`) | man | `knight[_race]_f` |
| Hunter, Rogue, Druid (`rogue`) | woman | `rogue[_race]_m` |
| Mage, Priest, Warlock, Shaman (`mage`) | woman | `mage[_race]_m`; `mage_f`, `mage_nightelf_f` and `mage_deathless_f` are its women in long hair |

- The other sex keeps the body its class's armour is cut for, so every set fits it with no files of its own. Its head, hair, beard, tusks, horns and tail are its own (`take_head`,
  `wear_head` in `scripts/blender/race.py`, by the names `Knight_F`, `Rogue_M`, `Mage_M`, `Mage_F`); its build is drawn on as it loads (`heroOf`, `BULK` in `src/ui/physique.ts`).
- A man's hair on the Rogue's or Mage's body is laid flatter, to lie under the hoods and hats cut round theirs.
- Who's drawn with what: `figureFor` (`src/ui/models.ts`). A character with no `sex` kept (made before the choice) is as their class's figure was.
- Looked at against WoW's: all sixty, bare; and in armour, every tier of six classes on some races and the shared sets of the knight's, rogue's and mage's.

| Race | What tells them apart | Ours |
|---|---|---|
| Human | Short hair and a heavy jaw; long hair, slighter | Matches |
| Dwarf | A great beard; braids and no beard | Matches |
| Night Elf | Broad, long brows; slim, long hair | Matches; the men have no beard |
| Undead | Both gaunt and stooped, elbows and knees bare bone; long hair on the women | Matches (Steve 2026-12-29: "Try matching wow now"; bones `src/ui/barebones.ts`) |
| Orc | Massive arms, stooped, great tusks; upright, a ponytail, small tusks | Matches |
| Troll | Long tusks and nose; short ones | Matches |
| Gnome | Moustache; bunched hair | Matches |
| Tauren | Vast shoulders, long horns; slighter, short horns, a braided mane | Matches |
| Draenei | Crest and jaw feelers; horns, long hair | Matches |
| Blood Elf | Broad; slim, hair before the shoulders | Build matches; both wear the race's long hair, where most of WoW's men tie theirs back |

# Faces and hair

Built 2026-12-27 (Steve: "Improve face models. They need a lot more texture and definition", "We need to improve hair texture too").

- A face is a grid of points and a painting of its own, for each race and sex: eye sockets, lids, irises, nostrils, lips, cheekbones, brows drawn hair by hair, the weather in the skin. Orcs', Trolls' and Tauren's are the whole head.
- It's made from the head already there (`scripts/faces/faces.py`; what makes each race itself is its row in `looks.py`), so no model is rebuilt and every helm still fits. The file also lists the old face's points, which are taken out as the model loads (`wearMask`, `src/ui/faces.ts`).
- The same faces go on every boss, mob and townsman of that race, in their own complexion (`complexion`), at a quarter of the triangles and joined into the body, so they cost no draw call (`meld`).
- Goblins, the Broken, riders built in one piece, trolls with beasts' heads and anyone in a shut helm keep their own.
- Hair (players only) is one tile of overlapping locks, run from the crown down, along each lock and round each braid's knot (`flow`), each lock its own shade and lit as if raised.
- What it costs, by a software renderer: Stormwind's busiest spot 198 to 220 draw calls and 266,000 to 291,000 triangles; a camp in Westfall no different. 1.1 MB in all, fetched a race at a time.

#### What makes each face (census, 2026-12-27)

From three or more large WoW pictures of every race, men and women (Steve: "Check wow visual reference and census and do multiple cycles until you get it right"); ours were set beside them four times over. The pictures stay out of this repository.

| Race | Men | Women |
|---|---|---|
| Human | Thick brows, broad blunt nose, stubble, wide lower lip | Large eyes, flicked lashes, reddish shadow, small nose, full red-brown lips |
| Dwarf | Huge round nose over the moustache, bushy orange brows, lined forehead, green eyes | Broad button nose, purple shadow, green eyes, freckles, full lips |
| Night Elf | Long face, amber glowing eyes, long leafy brows, straight nose | White glowing eyes, brows past the temples, marks round the eyes, blue-grey lips |
| Gnome | Big round nose, thick brows, wide mouth, big round ears | Huge green eyes, heavy lashes, brown brows, small nose, a smile |
| Draenei | Cyan eyes, dark brows, carved folds, plates in the skin's own colour | Large cyan eyes, flicked lashes, thin brows, mauve lips, a pale scale on the brow |
| Undead | Yellow eyes with no pupils, deep sockets, sunken cheeks, dark creases round a thin mouth; the rest is their Feature (`docs/customisation.md`) | Yellow eyes, dark lips, thin brows |
| Blood Elf | Green glowing eyes, long rising golden brows, straight nose | Large green eyes, thin rising brows, rosy lips |
| Orc | Short flat wide nose, a heavy ridge with no hair, orange eyes, teeth and tusks | Smaller tusks, black brows, dark lips, orange eyes |
| Troll | Long drooping nose, heavy ridge, orange eyes, blue lips, big tusks | Strong nose, dark lips, orange eyes, small tusks |
| Tauren | Pad nose high under blue eyes, heavy brow, ring, leaf-shaped ears | Softer face, lashes, wide pad nose, leaf-shaped ears |

What isn't on the painted face is put right as the model loads (`src/ui/faces.ts`): the elves' long brows (`longBrow`), Gnomes' ears (`roundEar`), Tauren ears and a twisted tusk or horn (`mend`: the sound one mirrored). A mob that is all one mesh keeps its own of these.

After Steve's look (2026-12-28): eyes lie along the slope of the face and never stand out from it (`ball`, `sit`, `looks.py`); men's features sit higher, their brows and moustaches with them (`LOWER`, `lift`); a Troll's face is drawn up below the eyes (`short`), his tusks with it, mobs' too (`drawnUp`); a Draenei man's tendrils start inside his jaw, with a gold band close under it (`tendrils`; `roots`: the jaw swells to meet them); a Tauren man's ring goes from one nostril to the other (`noseRing`; a mob's too), a true round. The Trolls' chins are built up again under the shorter face (`swell`, plain skin where it turns under: `calm`), an Orc woman's is round, a Tauren woman's short. His third look: a Dwarf's beard runs up into his sideburns and cheeks in uneven locks, never a straight edge (`whiskers`); the elves and Draenei have one pair of ears, long and cupped, growing from the side of the head (`elfEar`; KayKit's round ones under them are taken off, `oneEar`); both Trolls' faces are a third wider (`broad`, `BROAD`), the tusks drawn in under a closed plate helm (`tusksIn`, `gearLook.ts`); a Gnome woman's ears stand clear of her hair and her pigtails hang behind them (`clearOfEars`).
