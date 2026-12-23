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
| `rarewolf` | Timber, Canyon and Silvermane Wolves | Moon white and frost blue, a mane of ice | Lupos, Death_Howl, Old_Cliff_Jumper |
| `rareboar` | Ridgeback Boar | Rust and gold, four great tusks, a gold ring in the snout | Bellygrub, Princess, Agathelos_the_Raging |
| `rarebear` | Highland Grizzly | Moss green, toadstools and turf on its back, boughs like antlers | Old_Grizzlegut, Mangeclaw, Bjarn |
| `rarelion` | Sunhide Lion and Huntress | Snow white, a black mane, sabre teeth, a gold collar | Echeyakee, Sian-Rotam, Humar_the_Pridelord |
| `rarevulture` | Sandscour Vulture, Sunscorch Roc | Storm blue and white, a tall crest, tail streamers | Vultros, Spiteflayer |
| `raremurloc` | Murloc Shorerunner | Pale violet, one eye blind, a crown of shell and coral, a trident | Old_Murk-Eye, Gluggle |
| `rarekobold` | Kobold | Ash grey, a rack of candles on his back, spiked iron | Narg_the_Taskmaster |
| `raretrogg` | Gravelback Skullbasher | Slate violet, pale crystal out of his back, a boulder on a pole | Boss_Galgosh, Grawmug, Magosh |
| `rarezombie` | Zombie | Mustard flesh, glowing boils, his headstone on his back, a spade | Foulmane (a plagued ghoul; the headstone and spade are our own) |
| `rareskeleton` | Skeleton Rattler | Blood-red bones, gilded plate, a horned helm, a greatsword | Skeletal_Warlord, Risen_Warrior, Commander_Felstrom, Skeletal_Berserker |
| `rarebanshee` | Mournveil Wailer | A wine-dark gown, silver hair, a crown of thorns | none of a banshee queen in Classic: our own, from the wailer |
| `rareelemental` | Rock Elemental | Pale stone under turf and flowers, green crystal | Primordial_Behemoth, Baron_Kazum, Fozruk |
| `raresatyr` | Shadehorn Ravager and Nightstalker | Bone-white skin, magenta fur, a rack of tall ringed horns, gold at the shoulder | Prince_Raze, Lord_Melenas, Geltharis |
| `rarefurbolg` | Furbolg Ravager | Blue-black fur, a war bonnet of flame-coloured feathers, two carved poles on his back | Chieftain_Bloodmaw, Chief_Murgut, High_Chief_Winterfall, Ursal_the_Mauler |
| `rarenaga` | Naga Tidewarden | Sea blue under violet plate, a tall violet crest, a golden trident | Lord_Sakrasis, Lord_Shalzaru, Prince_Nazjak |
| `rareharpy` | Harpy Raider | Ivory plumage barred with black, a crown of bone, skulls at her neck | Serena_Bloodfeather, Sister_Riven, Bloodfury_Ripper |
| `rareghoul` | Gravegnaw Ghoul | Violet-grey, a wild black mane, iron driven into his back, sickle claws | Ghoul_Berserker |
| `rareogre` | Ogre Bruiser | Storm-blue hide, a spiked gold crown, iron shoulders, a belt of skulls | Boulderfist_Lord, Gorlash, King_Gordok (its own guardian, so not copied) |
| `rareworg` | Shadowmaw Worg | Blood-rust fur, a black spined mane, bone plates, a broken chain | no worg leader among the pictures tried: our own, from the worg |
| `rarefelhound` | Spellmaw Felhound | Night blue, fel crystal through its back, four feelers and a second row of horns | Felhunter (no named elite found: the crystal and feelers are our own) |
| `raresilithid` | Sandhive Burrower and Ambusher | Hornet yellow and black, a ridge of tall blades, a brood of glowing eggs | Clutchmother_Zavas, Lapress, Gorishi_Hive_Queen |
| `raretreant` | Oldbough Stomper | Silver bark under a coat of pink blossom, an ivy beard | Ancient_Protector, Withered_Protector, Tendris_Warpwood |
| `raregoblin` | Goblin Prospector | Goggles alight, a boiler and two rockets on his back, a wrench | Supervisor_Fizsprocket, Boss_Copperplug, Foreman_Rigger |
| `rarecentaur` | Centaur Warhoof and Ironhoof | A pale horse in gilt barding, a horned helm, two war banners, a double axe | Khan_Hratha, Khan_Dez'hepah, Hezrul_Bloodmark |
| `raregnoll` | Gnoll Scavenger and Mauler | Ash-grey fur, a blood-red mane, black iron plate spiked with bone | Redridge_Alpha, Woodpaw_Alpha |
| `rarequilboar` | Quillback Tusker | Soot-black hide, gilded plate, a tattered red standard on his back | Razorfen_Battleguard, Razormane_Battleguard, Razorfen_Quilguard |
| `rareorc` | Orc Grunt | Ash-grey skin, black plate edged in ember, a horned helm, a double axe | Blackhand_Elite, Bloodaxe_Warmonger, Warlord_Goretooth, Blackrock_Champion |
| `raretroll` | The troll tribes' headhunters and axe throwers | Plum-dark skin, a tall white crest, a painted mask and totem feathers on his back | Gurubashi_Berserker, Skullsplitter_Berserker, Bloodscalp_Berserker |
| `rareabomination` | Gutstitch Butcher and Spewer | Drowned-blue flesh stapled with iron, a glowing belly, hooks and cleavers in his back | Gordo, Knucklerot, Patchwerk |
| `rarecryptfiend` | Gravespinner Fiend | Jet black and gold, a frill of blades round the head, bound skulls on its back | Nerubian_Overseer, Crypt_Guard |
| `raregargoyle` | Blightwing Gargoyle | Weathered white stone, mossed, cracks of cold light | Effritus, Gish_the_Unmoving, Stonespine |
| `rareshredder` | Timbergrinder Shredder | Pale steel and hazard yellow, three flaming stacks, a second saw, a ram | Venture_Co._Shredder (the pictures of XT:4 and XT:9 are gone: from their description) |
| `rarewaterelemental` | Water Elemental | Midnight blue, a crown and shoulders of coral, pearls | Duke_Hydraxis, Princess_Tempestria, Aquementas |
| `raremakrura` | Reefclaw Pincher and Shellback | Plum-black shell, ember horns and feelers, one great claw | Clawlord_Kril'mandar, Terrorclaw, Rokmar_the_Crackler, Makrura_Elder |
| `rareimp` | Cackling Imp | Leaf-green, a gold crown, a stolen spellbook with candles on it, a brass key | Pusillin, Kil'rek |
| `raremoonkin` | Moonkin Thrasher | White and midnight blue, tall silver antlers with the moon hung between | Lunaclaw, Raging_Moonkin, Moonkin_Oracle |
