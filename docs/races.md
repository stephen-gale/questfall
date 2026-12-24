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
Warlock. Draenei are of the Commonwealth; blood elves are of the Blood Pact, so they're on New character once the Horde is (`HORDE_OPEN`).
**Heights:** draenei 2.25 m (women 2.1 to 2.15), blood elves 1.98 m (women 1.85 to 1.9), beside a human's 1.9.
