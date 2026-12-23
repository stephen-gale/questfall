# The rare elites' own forms

Many mob families have a matriarch, a patriarch, an elder or a giant on the mob list (`docs/mobs.csv`). Each is its family's
**rare elite**: now and then one stands in for one of a camp's mobs, in every zone its family lives in, and three times as
often in a Nether Rift (`RARE_FORMS` in `src/engine/rares.ts`; the rules in `docs/mechanics.md`, Rare elites).

**How one is built** (`scripts/blender/rares.py` with `rarekit.py`): its ordinary mob's body and clips, in another coat, reshaped,
with what sets it apart set on its skin. It's a third bigger than its kind (`RARE_HEIGHT` in `src/ui/models.ts`: the kind's height × what
the build prints × 1.33 ÷ `RARE.size`), and loads only when one turns up.

**To add one:** a `@form` in `rares.py`; its row in `RARES` (`scripts/build-models.mjs`); `MOBS=<dir with rares/> node scripts/build-models.mjs x x x x x <empty forest dir> <form>`,
then `node scripts/slim.mjs <form>`; its row in `RARE_FORMS`, `RARE_HEIGHT` and the table in `docs/mechanics.md`; its `docs/mobs.csv` row; look at it in game beside its kind.

**Pictures.** A named elite is one creature, so each has only a few pictures to go by (the wiki's; file names below, never kept here).
The coats and what's set on them are our own.

| Form | Ordinary mob | Told apart by | Pictures |
|---|---|---|---|
| `rarecrocolisk` | Mirejaw Crocolisk | Ivory hide, a hump and sail of bone, broken spears in its back | Deadmire, Giant_Wetlands_Crocolisk, Deviate_Crocolisk |
| `rarebasilisk` | Crystalback Basilisk | Plum hide, a forest of violet crystal | Crystal_Spine_Matriarch, Rockhide_the_Immovable |
| `rarecrab` | Saltshell Crawler | Bottle green, one huge claw, barnacles and coral | King_Crawler, Monstrous_Crawler, Emperor_Crab, Great_Sea_Crab |
| `rareturtle` | Shoalback Snapjaw | Ash white, slabs of sea-green stone on its shell, tusks | Ironback, Cranky_Benj, Aku'mai_Snapjaw |
| `rarespider` | Thornleg Lurker | Black and bone, glowing eggs on a swollen back | Mother_Fang, Deepmoss_Matriarch, Night_Web_Matriarch, Gretheer, Naraxis |
| `rareraptor` | Dune Raptor, Velociraptor | Amber, a war bonnet of feathers, a nose horn | Razormaw_Matriarch, Ravasaur_Matriarch, Goreclaw_the_Ravenous, King_Reaperclaw |
| `raregorilla` | Mosscrest Gorilla, Silverback | Fire orange, a black mane, broken shackles | Groddoc_Thunderer, Un'Goro_Thunderer, King_Mukla, Uhk'loc |
| `rareyeti` | Rimehorn Yeti | Grey and lilac, ram's horns, ice down its back, a white beard | Ice_Thistle_Patriarch, Ice_Thistle_Matriarch, Frostmaw, Giant_Yeti, Mezzir_the_Howler |
| `rarehyena` | Sniggerjaw Hyena | Wine red, a wall of quills, tusks, gold rings | Dire_hyena, Dustmane_Pack_Leader |
| `rarescorpid` | Sandsting Scorpid | Obsidian and bone, two tails with burning stings | Blackshell_the_Impenetrable, Deathclasp, Gargantapid |
| `rareooze` | Bog, Tar and Jade Oozes | Violet, full of ribs, skulls, a barrel, a sword | Gargantuan_Ooze |
| `rarethunderlizard` | Stormback Thunder Lizard | Storm black, tall crystals yellow as lightning, four horns | Elder_Thunder_Lizard, Owatanka, Thunderstomp |
