# The rare elites

**The rule** (2026-12-23; Steve: "I want to ensure it's not a random selection. There needs to be some logic behind it", and "nothing is
built without a census if taking wow as a basis"): every rare elite is one of WoW's own rares or named elites, **in the zone it's from**,
in the colours of **its own picture**, under its own name. No original, no rare. How they behave: `docs/mechanics.md`, Rare elites.

**The census:** the wiki's lists of every vanilla zone's rares: 595 in all, 585 with a picture. 584 are in. The 11 left out: ten have no picture to go by (Jorul,
Mokwa, Dro'zem the Blasphemous, Hellgazer, Soul of Tanaris, Mowgh, Nightscreech, Wrathvine, Coldrasp, Shadowstalker), and Caliph Scorpidsting is Tanaris's guardian already.

**The second census** (2026-12-28; `scripts/rares/census.txt`): every creature WoW's own tables rank rare to the end of Northrend, 468 of them, against ours. 57 were missing and are in:
Outland's 21, ten of Northrend's, 15 of the old world's and 11 in its dungeons. Each of the rest is a boss of ours or says there why it isn't in: Sewer Beast (Stormwind has no mobs), Vern
(sealed under Dalaran), the four Alliance Outrunners, Ranger Lord Hawkspear and High General Abbendis (people, not hunted), Scarshield Quartermaster (always there), those summoned, and those never spawned.
41 have bodies of their own (`raremen.py`, `rarefar.py`, `rarebeasts.py`'s macaw, `ulduarbots.py`'s gyrocopter, and `rareparts.py`, which sets a rare's own clothes, armour and arms on its kind's finished body), needing no coat (`-`). They keep WoW's own moves (`RARE_OWN`).
What strays: Watch Commander Zalaphil and the Dalaran Spellscribe fight both sides here, where WoW's leave the Alliance be. Skarr's belly plate is bigger than WoW's, Kraator's fires are solid flames, and the spirits' bodies are paler than their pictures in daylight.
**The fish** (Steve 2026-12-28: "I think we're adding fish now?"): Rippa and Ol' Eary, both of Stranglethorn Vale, left out while nothing in the game swam. Each keeps to the water, as every fish does, in a spot of his own where no
other camp stands (`@x,y` in `rares.txt`, `at` in `ZoneRare`), empty but when he's up: Rippa off the southern shore, where WoW has him, Ol' Eary south of Booty Bay's dock, both in shallows made there for them (`POOLS`, `scripts/wow-maps/camps.py`). WoW has Ol' Eary only on
Pirates' Day; ours is there all year. Rippa is the frenzy in his own colours (`rareparts.py`); Ol' Eary, a great white with a harpoon broken off in his back, has a body of his own (`rarefish.py`).

**The second look** (2026-12-28, after Steve found other mobs "missing a lot of detail"): all 56 set again beside large pictures as the game draws them, and 31 rebuilt or dressed anew: 16 people whose clothes hung round them like a barrel, and 15 that had been only recoloured.

**Each was set beside its picture** before it went in. What still differs, all of it shape and not colour:
- People (the Crimson and Shadowforged, bandits, foremen, cultists) wear their kind's outfit in the right colours, not their own; dwarves keep the ironguard's helm and tankard.
- Armoured ogres and gnolls carry their kind's weapon and armour.
- Warp stalkers' eyes are white where WoW's are red or yellow, and the war boars' steel is one pattern where WoW has three.
- Vigdis stands where WoW's rides a drake. Zalaphil and the Dalaran Spellscribe fight both sides where WoW's fight one.

**Mended 2026-12-28** (Steve: "Why not do the rest that are off?"): eleven more given bodies of their own (the five two-headed ogres, `twohead` in `rareparts.py`; Marus and Vigdis there too; Mastrogonde, Eva and Morgaine
in `raremen.py`; Jorfus in `rarefar.py`), Skarr, Kraator, the Loch Crocolisk, Behemoth and Firebird built again, ghosts drawn see-through (`haunt`, `src/ui/models.ts`), and thirty coats painted by where each speck lies on the body
(spots, stripes, wings that shade off: a row in `PATTERNS`, `scripts/rares/patterns.py`; `node scripts/atlas.mjs <dir> <body>@` writes the map it reads).

**Bodies built for them** (`scripts/blender/`): `rarehounds.py` (fox, mastiff, core hound), `rarebugs.py` (tarantula, shale spider, bone spider, silithid colossus),
`rarebeasts.py` (beetle, bone raptor, eagle, mana wyrm, clockwork squirrel and rabbit), `rarewar.py` (war boar, felsteed), `rarefolk.py` (anubisath, eredar, war machine,
pumpkin man, monkey). A `rare*` model is another kind's body for one rare; the core hound, colossus, mana wyrm, anubisath and eredar are kinds of their own, free for the raids.

**To add or change one:** its line in `scripts/rares/rares.txt` (the file's head says how), then `node scripts/atlas.mjs <dir> <its body>`,
`python3 scripts/rares/coats.py list` and `python3 scripts/rares/coats.py <dir> <its slug>`; set it beside its picture; bump `VERSION` in `public/sw.js`.
A kind new to the rares needs its parts in `PARTS` (`coats.py`) and its moves in `RARE_MOVES` (`src/engine/rares.ts`). The pictures are Blizzard's: never here.

## The forms kept aside
48 bodies of our own invention were the rare elites for a day (`scripts/blender/rares.py`, `rarekit.py`). `rareogre` and `rarehyena` are bodies of rares above;
the others are out of the game because they had no original, or strayed from it. Nothing is lost: the built models are on `questfall-models` (private), in `mobs/rares/built/`.
To bring one back as a rare's body: copy it to `public/models`, name it after `=` in `rares.txt`.

| Form | Ordinary mob | Told apart by | Pictures |
|---|---|---|---|
| `rarecrocolisk` | River Crocolisk | Ivory hide, a hump and sail of bone, broken spears in its back | Deadmire, Giant_Wetlands_Crocolisk, Deviate_Crocolisk |
| `rarebasilisk` | Saltstone Basilisk | Plum hide, a forest of violet crystal | Crystal_Spine_Matriarch, Rockhide_the_Immovable |
| `rarecrab` | Shore Crawler | Bottle green, one huge claw, barnacles and coral | King_Crawler, Monstrous_Crawler, Emperor_Crab, Great_Sea_Crab |
| `rareturtle` | Snapjaw | Ash white, slabs of sea-green stone on its shell, tusks | Ironback, Cranky_Benj, Aku'mai_Snapjaw |
| `rarespider` | Wildthorn Lurker | Black and bone, glowing eggs on a swollen back | Mother_Fang, Deepmoss_Matriarch, Night_Web_Matriarch, Gretheer, Naraxis |
| `rareraptor` | Mottled Raptor, Velociraptor | Amber, a war bonnet of feathers, a nose horn | Razormaw_Matriarch, Ravasaur_Matriarch, Goreclaw_the_Ravenous, King_Reaperclaw |
| `raregorilla` | Mistvale Gorilla, Silverback | Fire orange, a black mane, broken shackles | Groddoc_Thunderer, Un'Goro_Thunderer, King_Mukla, Uhk'loc |
| `rareyeti` | Mountain Yeti | Grey and lilac, ram's horns, ice down its back, a white beard | Ice_Thistle_Patriarch, Ice_Thistle_Matriarch, Frostmaw, Giant_Yeti, Mezzir_the_Howler |
| `rarehyena` | Snickerfang Hyena | Wine red, a wall of quills, tusks, gold rings | Dire_hyena, Dustmane_Pack_Leader |
| `rarescorpid` | Scorpid Hunter | Obsidian and bone, two tails with burning stings | Blackshell_the_Impenetrable, Deathclasp, Gargantapid |
| `rareooze` | Bog, Tar and Jade Oozes | Violet, full of ribs, skulls, a barrel, a sword | Gargantuan_Ooze |
| `rarethunderlizard` | Thunder Lizard | Storm black, tall crystals yellow as lightning, four horns | Elder_Thunder_Lizard, Owatanka, Thunderstomp |
| `rarewolf` | Timber, Canyon and Silvermane Wolves | Moon white and frost blue, a mane of ice | Lupos, Death_Howl, Old_Cliff_Jumper |
| `rareboar` | Mountain Boar | Rust and gold, four great tusks, a gold ring in the snout | Bellygrub, Princess, Agathelos_the_Raging |
| `rarebear` | Gray Bear | Moss green, toadstools and turf on its back, boughs like antlers | Old_Grizzlegut, Mangeclaw, Bjarn |
| `rarelion` | Savannah Patriarch and Huntress | Snow white, a black mane, sabre teeth, a gold collar | Echeyakee, Sian-Rotam, Humar_the_Pridelord |
| `rarevulture` | Buzzard, Roc | Storm blue and white, a tall crest, tail streamers | Vultros, Spiteflayer |
| `raremurloc` | Murloc Coastrunner | Pale violet, one eye blind, a crown of shell and coral, a trident | Old_Murk-Eye, Gluggle |
| `rarekobold` | Kobold | Ash grey, a rack of candles on his back, spiked iron | Narg_the_Taskmaster |
| `raretrogg` | Stonesplinter Skullthumper | Slate violet, pale crystal out of his back, a boulder on a pole | Boss_Galgosh, Grawmug, Magosh |
| `rarezombie` | Zombie | Mustard flesh, glowing boils, his headstone on his back, a spade | Foulmane (a plagued ghoul; the headstone and spade are our own) |
| `rareskeleton` | Skeletal Warrior | Blood-red bones, gilded plate, a horned helm, a greatsword | Skeletal_Warlord, Risen_Warrior, Commander_Felstrom, Skeletal_Berserker |
| `rarebanshee` | Mournveil Wailer | A wine-dark gown, silver hair, a crown of thorns | none of a banshee queen in Classic: our own, from the wailer |
| `rareelemental` | Rock Elemental | Pale stone under turf and flowers, green crystal | Primordial_Behemoth, Baron_Kazum, Fozruk |
| `raresatyr` | Bleakheart Satyr and Nightstalker | Bone-white skin, magenta fur, a rack of tall ringed horns, gold at the shoulder | Prince_Raze, Lord_Melenas, Geltharis |
| `rarefurbolg` | Thistlefur Avenger | Blue-black fur, a war bonnet of flame-coloured feathers, two carved poles on his back | Chieftain_Bloodmaw, Chief_Murgut, High_Chief_Winterfall, Ursal_the_Mauler |
| `rarenaga` | Daggerspine Shorehunter | Sea blue under violet plate, a tall violet crest, a golden trident | Lord_Sakrasis, Lord_Shalzaru, Prince_Nazjak |
| `rareharpy` | Bloodfeather Harpy | Ivory plumage barred with black, a crown of bone, skulls at her neck | Serena_Bloodfeather, Sister_Riven, Bloodfury_Ripper |
| `rareghoul` | Rotting Ghoul | Violet-grey, a wild black mane, iron driven into his back, sickle claws | Ghoul_Berserker |
| `rareogre` | Boulderfist Brute | Storm-blue hide, a spiked gold crown, iron shoulders, a belt of skulls | Boulderfist_Lord, Gorlash, King_Gordok (its own guardian, so not copied) |
| `rareworg` | Worg | Blood-rust fur, a black spined mane, bone plates, a broken chain | no worg leader among the pictures tried: our own, from the worg |
| `rarefelhound` | Felhound | Night blue, fel crystal through its back, four feelers and a second row of horns | Felhunter (no named elite found: the crystal and feelers are our own) |
| `raresilithid` | Silithid Swarmer and Ambusher | Hornet yellow and black, a ridge of tall blades, a brood of glowing eggs | Clutchmother_Zavas, Lapress, Gorishi_Hive_Queen |
| `raretreant` | Irontree Stomper | Silver bark under a coat of pink blossom, an ivy beard | Ancient_Protector, Withered_Protector, Tendris_Warpwood |
| `raregoblin` | Venture Co. Laborer | Goggles alight, a boiler and two rockets on his back, a wrench | Supervisor_Fizsprocket, Boss_Copperplug, Foreman_Rigger |
| `rarecentaur` | Kolkar Marauder and Ironhoof | A pale horse in gilt barding, a horned helm, two war banners, a double axe | Khan_Hratha, Khan_Dez'hepah, Hezrul_Bloodmark |
| `raregnoll` | Riverpaw Gnoll and Mauler | Ash-grey fur, a blood-red mane, black iron plate spiked with bone | Redridge_Alpha, Woodpaw_Alpha |
| `rarequilboar` | Razormane Quilboar | Soot-black hide, gilded plate, a tattered red standard on his back | Razorfen_Battleguard, Razormane_Battleguard, Razorfen_Quilguard |
| `rareorc` | Blackrock Grunt | Ash-grey skin, black plate edged in ember, a horned helm, a double axe | Blackhand_Elite, Bloodaxe_Warmonger, Warlord_Goretooth, Blackrock_Champion |
| `raretroll` | The troll tribes' headhunters and axe throwers | Plum-dark skin, a tall white crest, a painted mask and totem feathers on his back | Gurubashi_Berserker, Skullsplitter_Berserker, Bloodscalp_Berserker |
| `rareabomination` | Stitched Horror and Spewer | Drowned-blue flesh stapled with iron, a glowing belly, hooks and cleavers in his back | Gordo, Knucklerot, Patchwerk |
| `rarecryptfiend` | Crypt Fiend | Jet black and gold, a frill of blades round the head, bound skulls on its back | Nerubian_Overseer, Crypt_Guard |
| `raregargoyle` | Stoneskin Gargoyle | Weathered white stone, mossed, cracks of cold light | Effritus, Gish_the_Unmoving, Stonespine |
| `rareshredder` | Venture Co. Shredder | Pale steel and hazard yellow, three flaming stacks, a second saw, a ram | Venture_Co._Shredder (the pictures of XT:4 and XT:9 are gone: from their description) |
| `rarewaterelemental` | Water Elemental | Midnight blue, a crown and shoulders of coral, pearls | Duke_Hydraxis, Princess_Tempestria, Aquementas |
| `raremakrura` | Makrura Clacker and Shellback | Plum-black shell, ember horns and feelers, one great claw | Clawlord_Kril'mandar, Terrorclaw, Rokmar_the_Crackler, Makrura_Elder |
| `rareimp` | Imp | Leaf-green, a gold crown, a stolen spellbook with candles on it, a brass key | Pusillin, Kil'rek |
| `raremoonkin` | Moonkin | White and midnight blue, tall silver antlers with the moon hung between | Lunaclaw, Raging_Moonkin, Moonkin_Oracle |

## All of them
<!-- the table: made by scripts/rares/coats.py list -->

| Zone | Rare | WoW's | In place of | Body | From its picture |
|---|---|---|---|---|---|
| plains | Narg the Taskmaster | Narg the Taskmaster | kobold | kobold | grey-brown fur, blue clothes, pink snout, candle pack |
| plains | Gug Fatcandle | Gug Fatcandle | kobold | kobold | red-brown clothes, bright pink snout, candle pack |
| plains | Mother Fang | Mother Fang | tarantula | spider | thin legs, brown all over |
| plains | Morgaine the Sly | Morgaine the Sly | woodbandit | morgaine | a Human woman, long black hair, a red kerchief, dark leathers, a dagger |
| plains | Thuros Lightfingers | Thuros Lightfingers | woodbandit | woodbandit | ochre and brown leathers, red mask, steel shoulders |
| plains | Gruff Swiftbite | Gruff Swiftbite | gnoll | gnoll | orange-red crest and back, grey face and arms, spotted |
| plains | Fedfennel | Fedfennel | gnoll | gnoll | slate grey, blue-black crest |
| plains | Elder Finseer | Elder Finseer | murloc | tideseer | orange-yellow, purple crest, red hands |
| plains | Grizzled Ben | Grizzled Ben | bear | bear | dark brown |
| plains | Lamepaw the Whimperer | Lamepaw the Whimperer | wolf | worg | blue-grey, a brown mane |
| plains | Matriarch Bristlefur | Matriarch Bristlefur | bear | bear | grey-brown |
| plains | Snoot the Rooter | Snoot the Rooter | boar | boar | orange-brown, pale belly |
| plains | Tarantis | Tarantis | tarantula | spider | green, yellow bars |
| plains | Terrapis | Terrapis | murloc | turtle | grey-green shell, pink rim |
| plains | Bushtail | Bushtail | wolf | rarefox | bright sky-blue fox, white muzzle |
| haunted | Commander Felstrom | Commander Felstrom | minion | brute | horned helm, great silver plate edged black and gold, bone face |
| haunted | Fenros | Fenros | worgen | worgen | blue-grey fur, torn red shirt |
| haunted | Nefaru | Nefaru | worgen | worgencaster | near black, a long black gown |
| haunted | Lord Malathrom | Lord Malathrom | ghoul | ghoul | bone white, arms and shins blood red |
| haunted | Lupos | Lupos | wolf | wolf | white, a teal shine |
| haunted | Naraxis | Naraxis | spider | spider | black legs, a bright green head and body |
| haunted | Eliza | Eliza | zombie | banshee | pale blue gown |
| haunted | Marina DeSirrus | Marina DeSirrus | woodbandit | woodbandit | grey-blue waistcoat and jeans |
| haunted | Marus | Marus | worgen | marus | pale blue-grey fur, a black mane, a striped waistcoat, ragged breeches, a great curved blade |
| haunted | The Unknown Soldier | The Unknown Soldier | minion | brute | blue and gold, old bone |
| haunted | Watcher Eva | Watcher Eva | zombie | eva | a Forsaken woman, dark green hair, a red hide over ragged scale, a runed sword and a lantern |
| haunted | Lightning Paw | Lightning Paw | wolf | rarefox | grey-violet fox |
| haunted | Carved One | Carved One | zombie | rarecarvedone | a browned jack-o'-lantern alight within, on a thin twisted stalk, thorned withies for arms |
| westfall | Brack | Brack | murloc | murloc | silver-lilac skin, violet fins |
| westfall | Slark | Slark | murloc | tideseer | lilac-grey skin, violet fins, magic in hand |
| westfall | Leprithus | Leprithus | ghoul | ghoul | lilac-white, arms blood red |
| westfall | Master Digger | Master Digger | kobold | kobold | blue-grey fur, blue clothes, pink snout |
| westfall | Sergeant Brashclaw | Sergeant Brashclaw | gnoll | gnoll | pale tan-grey, dark spots, brown kilt |
| westfall | Vultros | Vultros | vulture | vulture | dark grey, a pale bald head |
| westfall | Brainwashed Noble | Brainwashed Noble | woodbandit | woodbandit | black coat, white hair |
| westfall | Foe Reaper 4000 | Foe Reaper 4000 | harvestgolem | harvestwatcher | blue-grey iron |
| westfall | Marisa du'Paige | Marisa du'Paige | woodbandit | woodbandit | black leathers |
| redridge | Chatter | Chatter | spiderlurker | tarantula | maroon all over |
| redridge | Chitter | Chitter | spiderlurker | tarantula | dark chocolate brown, near-black joints |
| redridge | Kazon | Kazon | orc | orc | grey-brown skin, dark overalls, great tan boots |
| redridge | Ribchaser | Ribchaser | gnoll | gnoll | pale grey, dark spots, steel shoulders |
| redridge | Rohh the Silent | Rohh the Silent | gnoll | gnoll | lilac-grey, dark crest, red-brown bracers |
| redridge | Squiddic | Squiddic | murloc | murloc | dark navy all over |
| redridge | Boulderheart | Boulderheart | boar | giant | red sandstone, teal moss |
| redridge | Seeker Aqualon | Seeker Aqualon | boar | waterelemental | sea green |
| redridge | Snarlflare | Snarlflare | blackwhelp | blackdrake | black, orange-brown wings |
| redridge | Gnollfeaster | Gnollfeaster | spiderlurker | tarantula | red-brown |
| dunmorogh | Bjarn | Bjarn | bear | bear | ivory white, ice on the paws |
| dunmorogh | Edan the Howler | Edan the Howler | yeti | yeti | blue-black fur, black horns |
| dunmorogh | Gibblewilt | Gibblewilt | gnome | gnome | green skin, blue-black hair, violet robe |
| dunmorogh | Great Father Arctikus | Great Father Arctikus | icetroll | icetroll | cobalt skin, blue crest, dark steel |
| dunmorogh | Hammerspine | Hammerspine | trogg | trogg | deep blue skin, white hair |
| dunmorogh | Timber | Timber | wolf | wolf | snow white, a blue shade |
| dunmorogh | Ghostfang | Ghostfang | frostsaber | lioness | white, a blue back |
| dunmorogh | Weaponized Rabbot | Weaponized Rabbot | radguard | rareclockrabbit | clockwork rabbit all of flat plates, yellow-green, green eyes, ears lined in steel, black steel feet |
| lochmodan | Boss Galgosh | Boss Galgosh | trogg | trogg | mauve skin, red-violet face, white beard |
| lochmodan | Magosh | Magosh | trogg | trogg | tan skin, white hair |
| lochmodan | Emogg the Crusher | Emogg the Crusher | ogre | ogre | dark grey skin, blood-red breastplate, white bracers |
| lochmodan | Grizlak | Grizlak | kobold | kobold | dark navy clothes, violet-pink snout |
| lochmodan | Lord Condar | Lord Condar | vulture | vulture | black back, white under the wings |
| lochmodan | Shanda the Spinner | Shanda the Spinner | spiderlurker | spiderlurker | thick white legs, black claws |
| lochmodan | Geoshaper Maren | Geoshaper Maren | trogg | banditmage | white hair, brown leathers |
| lochmodan | Gosh-Haldir | Gosh-Haldir | boar | crocolisk | dark blue-grey |
| lochmodan | Kubb | Kubb | kobold | kobold | pink skin, blue clothes |
| lochmodan | Morick Darkbrew | Morick Darkbrew | ironguard | firebinder | black clothes |
| lochmodan | Nix | Nix | boar | silithidwasp | blue, yellow wings |
| lochmodan | Optimo | Optimo | ogre | gnomestrider | blue plate, red feet |
| lochmodan | Sagepaw | Sagepaw | ogre | gnollmystic | grey-brown fur, olive robes |
| lochmodan | Whitefin | Whitefin | threshadon | murloc | white, red fins |
| lochmodan | Ashtail | Ashtail | boar | rarefox | slate-blue fox |
| lochmodan | Large Loch Crocolisk | Large Loch Crocolisk | crocolisk | lochcroc | a green back barred dark, orange sides and legs, a webbed crest |
| wetlands | Dragonmaw Battlemaster | Dragonmaw Battlemaster | orc | orc | pale mauve skin and leathers, violet hair |
| wetlands | Garneg Charskull | Garneg Charskull | orc | orc | bright green skin, pale green armour |
| wetlands | Ma'ruk Wyrmscale | Ma'ruk Wyrmscale | orc | orc | tan-green skin, emerald armour trimmed red-brown |
| wetlands | Gnawbone | Gnawbone | gnoll | gnollbrute | tan with a spotted back, pale plate |
| wetlands | Leech Widow | Leech Widow | spider | spider | thin legs, acid green on black |
| wetlands | Razormaw Matriarch | Razormaw Matriarch | raptor | raptor | ochre-yellow, teal stripes |
| wetlands | Sludginn | Sludginn | tarooze | tarooze | violet-grey slime, a pale dragon skull |
| wetlands | Chops | Chops | crocolisk | crocolisk | brown-black, grey belly |
| wetlands | Gazz the Loch-Hunter | Gazz the Loch-Hunter | gnoll | gnollbrute | orange fur, grey plate |
| wetlands | Mirelow | Mirelow | tarooze | bogbeast | turquoise moss, brown bark |
| wetlands | Rufus Darkshot | Rufus Darkshot | ironguard | ironguard | black clothes, black beard |
| wetlands | Two-Toes | Two-Toes | murloc | tideseer | pale orange, purple crest, red hands |
| wetlands | Sarltooth | Sarltooth | raptor | raptor | bright blue, darker bars, a flesh-pink belly |
| arathi | Foulbelly | Foulbelly | ogre | rareogre | tan-pink skin, a red and grey helm, dull steel plate rimmed in red |
| arathi | Kovork | Kovork | ogre | rareogrelord | blue skin, maroon plate bound in bone |
| arathi | Molok the Crusher | Molok the Crusher | ogre | ogre | cream skin, a bloodied apron |
| arathi | Ruul Onestone | Ruul Onestone | ogre | ogre | dark brown skin, fire in both fists |
| arathi | Geomancer Flintdagger | Geomancer Flintdagger | kobold | rockcaller | navy robe, violet-pink snout |
| arathi | Zalas Witherbark | Zalas Witherbark | foresttroll | foresttrollhexer | red-brown robe, dark green skin |
| arathi | Prince Nazjak | Prince Nazjak | naga | naga | deep teal, blue fins |
| arathi | Singer | Singer | footpad | footpad | black robe and mask, two blades |
| arathi | Boros | Boros | spiderlurker | silithidwasp | purple-black, orange claws |
| arathi | Ripwing | Ripwing | vulture | vulture | red and black |
| arathi | Saurix | Saurix | raptor | velociraptor | slate blue, violet bars |
| arathi | Phalanax | Phalanax | raptor | rarebeetle | brown |
| arathi | Nimar the Slayer | Nimar the Slayer | foresttroll | foresttroll | dark green skin, a brown crest |
| arathi | Darbel Montrose | Darbel Montrose | shadowmage | banditmage | dark hair, red and black robe |
| arathi | Snuffles | Snuffles | footpad | raremastiff | grey-tan mastiff |
| arathi | Zorn | Zorn | spiderlurker | spiderlurker | lime green and black |
| arathi | Glint | Glint | spiderlurker | rareshalespider | grey-blue rock, yellow crystals |
| arathi | Swee | Swee | raptor | rarewarboar | rust-brown, blue-steel plates |
| arathi | Cackle | Cackle | raptor | rareeagle | white parrot-green, black beak |
| hillsbrad | Big Samras | Big Samras | bear | plaguebear | mauve-pink hide, black sores |
| hillsbrad | Creepthess | Creepthess | spiderlurker | spiderlurker | thick pale grey legs, black claws |
| hillsbrad | Lady Zephris | Lady Zephris | naga | nagacaster | green scales, orange fins |
| hillsbrad | Ro'Bark | Ro'Bark | gnoll | gnollbrute | brown, spotted, in bronze and pale plate |
| hillsbrad | Scargil | Scargil | murloc | murloc | silver-white skin, violet fins |
| hillsbrad | Carcinak | Carcinak | naga | crab | olive, a yellow glow |
| hillsbrad | Chordix | Chordix | yeti | borer | rose-red |
| hillsbrad | Craw the Ravager | Craw the Ravage | turtle | crocolisk | dark red |
| hillsbrad | Indigos | Indigos | yeti | drake | teal-blue, tan wings |
| hillsbrad | Little Bjorn | Little Bjarn | bear | plaguebear | grey-brown, sores |
| hillsbrad | Maggarrak | Maggarrak | turtle | rockelemental | brown rock, molten orange |
| hillsbrad | Tamra Stormpike | Tamra Stormpike | footpad | ironguard | blue-grey leathers |
| hillsbrad | The Dark Prowler | The Dark Prowler | lioness | panther | black |
| hillsbrad | Weevil | Weevil | bear | rarebeetle | grey-teal |
| hillsbrad | Dustwing | Dustwing | spiderlurker | moth | grey-blue wings, white fur |
| hillsbrad | Lopex | Lopex | lion | rarefox | dark blue-grey fox |
| hillsbrad | Miasmiss | Miasmiss | spiderlurker | rarebonespider | red-brown bone, red eyes |
| hillsbrad | Alitus | Alitus | bear | rareeagle | tan and straw |
| alterac | Gravis Slipknot | Gravis Slipknot | footpad | footpad | black plate, orange mask |
| alterac | Jimmy the Bleeder | Jimmy the Bleeder | footpad | footpad | black leathers, orange mask |
| alterac | Lo'Grosh | Lo'Grosh | ogre | logrosh | two heads, one a cyclops, slate skin, spiked dark red shoulders, a ragged hide streaked red on breast and hips, violet cloth, no weapon |
| alterac | Skhowl | Skhowl | yeti | yeti | black fur, brown chest and hands |
| alterac | Araga | Araga | lioness | lioness | tan, cream chest and paws |
| alterac | Cranky Benj | Cranky Benj | turtle | turtle | orange-brown hide, teal spiked shell, cream rim |
| alterac | Narillasanz | Narillasanz | yeti | drake | red, cream wings |
| alterac | Stone Fury | Stone Fury | turtle | rockelemental | blue-black rock, gold and teal bands |
| hinterlands | Ironback | Ironback | turtle | turtle | pale stone hide, green shell, pink rim |
| hinterlands | Retherokk the Berserker | Retherokk the Berserker | foresttroll | foresttrollaxe | bright green skin, green armour, two axes |
| hinterlands | Witherheart the Stalker | Witherheart the Stalker | foresttroll | foresttroll | deep teal skin and leathers |
| hinterlands | Zul'arek Hatefowler | Zul'arek Hatefowler | foresttroll | foresttroll | olive-brown skin, red clothes |
| hinterlands | Old Cliff Jumper | Old Cliff Jumper | silvermane | silvermane | grey-white, darker back |
| hinterlands | Razortalon | Razortalon | owlbeast | owlbeast | white feathers, blue-grey mane |
| hinterlands | The Reak | The Reak | jadeooze | jadeooze | teal slime, a dragon skull |
| hinterlands | Grimungous | Grimungous | owlbeast | giant | sandstone, green moss |
| hinterlands | Mith'rethis the Enchanter | Mith'rethis the Enchanter | foresttroll | foresttrollhexer | violet robes, green skin |
| hinterlands | Ol' Muddle | Ol' Muddle | silvermane | plaguebear | mauve-brown, red sores |
| hinterlands | Jalinde Summerdrake | Jalinde Summerdrake | foresttroll | bloodelf | green leathers, pale skin, silver hair |
| silverpine | Gorefang | Gorefang | worg | worg | pale teal-grey, darker mane |
| silverpine | Krethis the Shadowspinner | Krethis the Shadowspinner | spiderlurker | spider | shiny black, red marks |
| silverpine | Old Vicejaw | Old Vicejaw | bear | bear | orange-tan |
| silverpine | Ravenclaw Regent | Ravenclaw Regent | minion | brute | horned helm, green-gold plate |
| silverpine | Aquarius the Unbound | Aquarius the Unbound | zombie | waterelemental | glowing pale blue |
| silverpine | Berard the Moon-Crazed | Berard the Moon-Crazed | worgen | worgen | grey-blue fur, dark red clothes |
| silverpine | Bolgaff | Bolgaff | bear | ironguard | green and brown leathers, red beard |
| silverpine | Corpsefeeder | Corpsefeeder | worg | vulture | lavender-blue, dark head |
| silverpine | Effritus | Effritus | zombie | gargoyle | grey stone |
| silverpine | Fenwick Thatros | Fenwick Thatros | murloc | deathstalker | blue-green leathers, pale skin |
| silverpine | Gnath | Gnath | turtle | borer | bright blue |
| silverpine | Kree | Kree | zombie | bat | white |
| silverpine | Lost Son of Arugal | Lost Son of Arugal | worgen | worgen | grey fur, gold cloth |
| silverpine | Nightlash | Nightlash | minion | banshee | pale blue |
| silverpine | Rot Hide Bruiser | Rot Hide Bruiser | bear | gnollbrute | mauve hide, violet mane |
| silverpine | Snarlmane | Snarlmane | bear | gnoll | dusty mauve and white |
| silverpine | Thule Ravenclaw | Thule Ravenclaw | worgen | banditmage | dark red-brown robe |
| silverpine | Lost Gilnean Wardog | Lost Gilnean Wardog | worg | raremastiff | stone-grey mastiff |
| silverpine | Finn's Gambit | Finn's Gambit | bear | rarewarboar | black-blue, steel plates with blue marks |
| silverpine | Dalaran Spellscribe | Dalaran Spellscribe | worgen | spellscribe | bald, a grey beard, a black robe, a magenta tabard with an eye on it, a wand |
| tirisfal | Deeb | Deeb | murloc | murloc | lime green skin, red fins |
| tirisfal | Muad | Muad | murloc | murloc | lilac-grey skin, violet fins |
| tirisfal | Ressan the Needler | Ressan the Needler | bat | bat | dusty pink |
| tirisfal | Lost Soul | Lost Soul | banshee | banshee | lilac gown, blue-violet hair |
| tirisfal | Tormented Spirit | Tormented Spirit | banshee | banshee | white gown, blue-white hair |
| tirisfal | Sri'skulk | Sri'skulk | spider | spider | violet-black, a red mark |
| tirisfal | Bayne | Bayne | worg | plaguehound | mauve, a blue mane |
| tirisfal | Blightsculler | Blightsculler | murloc | threshadon | yellow-brown |
| tirisfal | Bonechewer | Bonechewer | zombie | vulture | dusky violet |
| tirisfal | Fangor | Fangor | bat | bat | brown-grey, pink wings |
| tirisfal | Farmer Solliden | Farmer Solliden | crusader | footpad | blue dungarees, brown hair |
| tirisfal | Decrepit Harvester | Decrepit Harvester | zombie | harvestgolem | rusty iron |
| tirisfal | Fellicent's Shade | Fellicent's Shade | banshee | apparition | glowing cyan |
| tirisfal | Hibernus the Sleeper | Hibernus the Sleeper | worg | plaguebear | mauve-brown, red sores |
| tirisfal | Nighthowl | Nighthowl | worg | worg | near black |
| tirisfal | Plague | Plague | worg | plaguehound | bone and brown, a straw mane |
| tirisfal | The Condemned One | The Condemned One | minion | brute | bronze and white plate |
| plague | Foulmane | Foulmane | ghoul | ghoul | blue-black, spiked back |
| plague | Putridius | Putridius | bogbeast | abomination | grey-green hide, violet entrails |
| plague | Scarlet Executioner | Scarlet Executioner | crusader | crusader | white tabard, red hood and mail |
| plague | Scarlet High Clerist | Scarlet High Clerist | crusader | inquisitor | crimson robe, broad gold trim |
| plague | Scarlet Interrogator | Scarlet Interrogator | crusader | inquisitor | white and red robe |
| plague | Scarlet Judge | Scarlet Judge | crusader | crusader | red hood, orange-gold shoulders, white tabard |
| plague | Scarlet Smith | Scarlet Smith | crusader | crusader | white tabard, dull red cloth, brown leather |
| plague | Large Vile Slime | Large Vile Slime | ooze | ooze | red-brown slime, a bone spine |
| plague | Alit | Alit | wolf | owl | tan and gold |
| plague | Aphis | Aphis | spider | rarebeetle | green |
| plague | Dreadwhisper | Dreadwhisper | banshee | voidwalker | pale grey shade |
| plague | Hamhide | Hamhide | wolf | boar | white-blue, a dark crest |
| plague | Heress | Heress | ghoul | vulture | yellow and black |
| plague | Lord Maldazzar | Lord Maldazzar | minion | necromancer | black and dark red |
| plague | Mange | Mange | plaguebear | plaguebear | mauve-grey, red sores |
| plague | Mutilax | Mutilax | spiderlurker | silithidwasp | violet-blue |
| plague | Parasitus | Parasitus | spider | borer | yellow, dark bands |
| plague | The Husk | The Husk | ghoul | bogbeast | dark green, red bark |
| plague | Warg | Warg | wolf | worg | grey, a black mane |
| plague | Tracker | Tracker | wolf | raremastiff | dark brown mastiff |
| plague | Ironweb | Ironweb | spiderlurker | rarebonespider | dark red-brown, thin |
| epl | Gish the Unmoving | Gish the Unmoving | gargoyle | gargoyle | grey-black body, green wings |
| epl | Nerubian Overseer | Nerubian Overseer | cryptfiend | cryptfiend | bone-grey body banded in magenta, green mandibles |
| epl | Warlord Thresh'jin | Warlord Thresh'jin | mossflayer | foresttroll | green-brown skin, green crest, orange armour |
| epl | Zul'Brin Warpbranch | Zul'Brin Warpbranch | mossflayer | mosscannibal | grey-green skin, a yellow-green robe |
| epl | Lord Darkscythe | Lord Darkscythe | minion | minion | pink-white bones |
| epl | Deathspeaker Selendre | Deathspeaker Selendre | necromancer | necromancer | dark blue robe, violet fire |
| epl | Foreman Jerris | Foreman Jerris | zombie | zombie | red cloth, bone-white armour, bony arms |
| epl | Foreman Marcrid | Foreman Marcrid | zombie | zombie | orange-red skin and cloth, a crown of spikes |
| epl | Baron Bloodbane | Baron Bloodbane | necromancer | rivendere | mauve plate over midnight-blue cloth, tall ringed horns on the charger |
| epl | Bleakheart | Bleakheart | plaguehound | plaguehound | cream, a dark red mane |
| epl | Brigitte Abbendis | Brigitte Abbendis | crusader | crusader | red and white tabard, gold trim |
| epl | Duke Ragereaver | Duke Ragereaver | necromancer | rivendere | grey-violet steel over blue cloth, tall ringed horns on the charger |
| epl | Duggan Wildhammer | Duggan Wildhammer | crusader | ironguard | red hair, brown leathers |
| epl | Fene-mal | Fene-mal | plaguehound | vulture | white and black |
| epl | Hed'mush the Rotting | Hed'mush the Rotting | abomination | ogre | green skin |
| epl | Lynnia Abbendis | Lynnia Abbendis | crusader | plaguebrewer | red and white, white hair |
| epl | Quirix | Quirix | plagueboar | rarebeetle | bone white, gold spots |
| epl | Snark | Snark | plaguehound | hyena | red |
| epl | Snort | Snort | plaguehound | worg | rust-brown |
| epl | Spirocula | Spirocula | grub | borer | white, grey bands |
| epl | Varah | Varah | plagueboar | boar | tan and grey, half gone |
| epl | Sporeggon | Sporeggon | bat | sporebat | tan-green hood, orange belly, red bulbs |
| epl | Death-Hunter Hawkspear | Death-Hunter Hawkspear | crusader | bloodelf | bone and gold armour, black hair |
| epl | Likk the Hunter | Likk the Hunter | plaguehound | rarebonespider | tan bone, green eyes |
| badlands | Barnabus | Barnabus | canyonwolf | canyonwolf | tan with a brown back |
| badlands | Broken Tooth | Broken Tooth | lioness | lioness | orange-tan |
| badlands | Rumbler | Rumbler | rockelemental | rockelemental | cream rock, orange light, blue and gold bands |
| badlands | Shadowforge Commander | Shadowforge Commander | ironguard | ironguard | steel and black plate, white beard |
| badlands | War Golem | War Golem | wargolem | wargolem | black stone, teal runes |
| badlands | Anathemus | Anathemus | rockelemental | giant | sandstone, teal moss |
| badlands | Barricade | Barricade | rockelemental | wargolem | grey stone, silver runes |
| badlands | Blackshell the Impenetrable | Blackshell the Impenetrable | canyonwolf | scorpid | white and black |
| badlands | Serkett | Serkett | canyonwolf | scorpid | grey-green, turquoise spots |
| badlands | Digmaster Shovelphlange | Digmaster Shovelphlange | trogg | goblin | green, black mail, brown trousers |
| badlands | Tabbs | Tabbs | lioness | lioness | cream and white |
| badlands | Zaricotl | Zaricotl | vulture | vulture | grey-blue, tan breast |
| badlands | Deathstrike | Deathstrike | canyonwolf | ravager | purple shell, red-brown claws |
| badlands | Kalixx | Kalixx | canyonwolf | ravager | black-green body, red crest, olive claws |
| badlands | Needlefang | Needlefang | lioness | ravager | bright green, gold claws |
| badlands | Vorticus | Vorticus | canyonwolf | warpstalker | dark brown, olive patches, red spines |
| badlands | Zormus | Zormus | lioness | warpstalker | near-black violet, olive patches |
| badlands | 7:XT | 7:XT | wargolem | rarerammachine | dark blue steel, pale plates: a peaked head with one yellow eye, a barrel on each shoulder, claws |
| badlands | Siege Golem | Siege Golem | wargolem | wargolem | blue-black stone, teal runes |
| searinggorge | Faulty War Golem | Faulty War Golem | wargolem | wargolem | red stone, pink runes |
| searinggorge | Highlord Mastrogonde | Highlord Mastrogonde | duskzealot | mastrogonde | red-brown hair and beard, violet shoulders edged gold, a plum robe with an olive front, a spear with a green stone at each end |
| searinggorge | Rekk'tilac | Rekk'tilac | tarantula | spiderlurker | molten: orange fire, black cracks |
| searinggorge | Scald | Scald | golemling | golemling | yellow-orange fire, a black tail |
| searinggorge | Slave Master Blackheart | Slave Master Blackheart | ironguard | ironguard | black plate edged blood red, one white shoulder |
| searinggorge | Avis | Avis | tarantula | velociraptor | blue-grey |
| searinggorge | Scorpoxx | Scorpoxx | sailback | scorpid | slate and bronze |
| searinggorge | Snips | Snips | sailback | scorpid | dark brown, embers |
| searinggorge | Slavermaw | Slavermaw | sailback | trex | orange, dark bars |
| searinggorge | Smoldar | Smoldar | golemling | rockelemental | black rock, orange bands |
| searinggorge | Crystalback | Crystalback | sailback | helboar | violet-blue hide, white spines |
| searinggorge | Rexxus | Rexxus | golemling | raremastiff | tan mastiff, dark muzzle |
| searinggorge | Hogzilla | Hogzilla | tarantula | rarewarboar | cream-white boar, black crest, red-marked plates |
| searinggorge | Shleipnarr | Shleipnarr | golemling | rarefelsteed | a felsteed: black-brown, black mane, hooves, eyes and nostrils on fire |
| searinggorge | The Behemoth | The Behemoth | wargolem | behemoth | stone-pale skin mottled teal, bronze and brown straps, long tusks |
| peaks | Deathmaw | Deathmaw | worg | worg | brown-tan, a dark back |
| peaks | Gorgon'och | Gorgon'och | ogre | gorgonoch | two heads, one a cyclops, yellow skin, teal coils on the arms, blue cloth edged pale, a stone maul |
| peaks | Hahk'Zor | Hahk'Zor | ogre | rareogre | pale green-white skin and a blue-grey face, blue steel plate rimmed in bronze |
| peaks | Gruklash | Gruklash | orc | orc | brown skin, blood-red armour |
| peaks | Malfunctioning Reaver | Malfunctioning Reaver | wargolem | wargolem | bronze, lime runes |
| peaks | Thauris Balgarr | Thauris Balgarr | ironguard | ironguard | rust red plate, red beard |
| peaks | Catal | Catal | worg | vulture | orange-red and black |
| peaks | Chiaa | Chiaa | worg | windserpent | gold wings, black body |
| peaks | Favored of Isiset | Favored of Isiset | worg | vulture | black and white |
| peaks | Jaxx the Rabid | Jaxx the Rabid | worg | hyena | rust |
| peaks | Terrorspark | Terrorspark | golemling | imp | orange-red |
| peaks | Volchan | Volchan | rockelemental | giant | black rock, embers |
| peaks | Hematos | Hematos | blackdrake | blackdrake | black, orange wings |
| peaks | Azelisk | Azelisk | scorpid | ravager | bright red, dark claws |
| peaks | Venomspine | Venomspine | scorpid | ravager | olive green |
| peaks | Ornat | Ornat | worg | netherray | dark red shell, black fins |
| peaks | Sunwing | Sunwing | blackwhelp | dragonhawk | black-green all over |
| peaks | Magmagan | Magmagan | worg | corehound | black rock over molten orange, two heads, a burning back |
| swamp | Fingat | Fingat | murloc | murloc | bright green, a teal belly, red fins |
| swamp | Gilmorian | Gilmorian | murloc | murloc | pale olive skin, red fins |
| swamp | Lost One Chieftain | Lost One Chieftain | lostone | lostone | yellow-green skin, brown leathers |
| swamp | Lost One Cook | Lost One Cook | lostone | lostone | orange-yellow skin, green leathers |
| swamp | Molt Thorn | Molt Thorn | fencreeper | fencreeper | red-brown bark, a bright green mane |
| swamp | Lord Captain Wyrmak | Lord Captain Wyrmak | scalebane | scalebane | green scales, dark brown and green plate |
| swamp | Dreamwatcher Forktongue | Dreamwatcher Forktongue | wyrmkin | wyrmkin | bright lime scales, teal spots |
| swamp | Chupacabros | Chupacabros | fencreeper | velociraptor | green, black head |
| swamp | Ionis | Ionis | panther | windserpent | olive-brown |
| swamp | Jade | Jade | dragonspawn | drake | dark green |
| swamp | Kash | Kash | panther | tiger | bright green, dark bars |
| swamp | Orlix the Swamplord | Orlix the Swamplord | fencreeper | silithidwasp | magenta-violet |
| swamp | Seawing | Seawing | crab | strider | black-green |
| swamp | Shimmerscale | Shimmerscale | murloc | serpent | yellow belly, blue and red frill |
| swamp | Yukiko | Yukiko | panther | windserpent | black-green, pale belly |
| swamp | Gib the Banana-Hoarder | Gib the Banana-Hoarder | panther | raremonkey | dark olive monkey in a red fez |
| swamp | Veyzhak the Cannibal | Veyzhak the Cannibal | troll | veyzhak | green skin, a tall crest, bones and red rags |
| swamp | Zekkis | Zekkis | mossflayer | zekkis | a red crest, red and black clothes trimmed pale, a staff |
| blastedlands | Clack the Reaver | Clack the Reaver | scorpid | scorpid | violet and black shell, red spots |
| blastedlands | Deatheye | Deatheye | basilisk | basilisk | black hide, blue crest, teal claws |
| blastedlands | Grunter | Grunter | boar | boar | golden tan, black patches and bristles |
| blastedlands | Magronos the Unyielding | Magronos the Unyielding | ogre | rareogre | pale skin and a violet-blue face, violet steel plate rimmed in bronze |
| blastedlands | Mojo the Twisted | Mojo the Twisted | ogre | mojo | two heads, one a cyclops, brick-red skin, blue cloth, a staff alight at its head |
| blastedlands | Ravage | Ravage | hyena | hyena | violet-blue and black |
| blastedlands | Spiteflayer | Spiteflayer | vulture | vulture | golden brown, orange wingtips |
| blastedlands | Akubar the Seer | Akubar the Seer | ogre | lostone | grey-brown skin |
| blastedlands | Blackleaf | Blackleaf | felhound | treantcaster | grey bark, fel green leaves |
| blastedlands | Cassia the Slitherqueen | Cassia the Slitherqueen | basilisk | nagacaster | rose skin, violet hair, red tail |
| blastedlands | Dreadscorn | Dreadscorn | ogre | orc | green skin, dark red plate |
| blastedlands | Mordak Nightbender | Mordak Nightbender | pactwarlock | orccaster | grey-green skin, brown and violet robe |
| blastedlands | Teremus the Devourer | Teremus the Devourer | vulture | blackdrake | black, burnt orange wings |
| blastedlands | Narixxus the Doombringer | Narixxus the Doombringer | dreadlord | eredar | red skin, hooves, steel and violet plate |
| jungle | Gluggl | Gluggl | murloc | murloc | grey-lilac skin, red fins |
| jungle | High Priestess Hai'watna | High Priestess Hai'watna | troll | trollhexer | blue skin, a violet and white robe |
| jungle | Mogh the Dead | Mogh the Dead | troll | trollhexer | pale teal skin, a black robe |
| jungle | Kurmokk | Kurmokk | gorilla | gorilla | red-brown back, blue-grey face and arms |
| jungle | Tsul'Kalu | Tsul'Kalu | gorilla | gorilla | bright blue all over |
| jungle | Lord Sakrasis | Lord Sakrasis | naga | naga | teal, violet and blue fins |
| jungle | Mosh'Ogg Butcher | Mosh'Ogg Butcher | ogre | ogre | yellow-tan skin, a bloodied white loincloth, blue tattoo |
| jungle | Roloch | Roloch | ogre | ogre | pale grey-green skin, red bands and cloth |
| jungle | Scale Belly | Scale Belly | basilisk | basilisk | teal-blue hide, violet crest and spots |
| jungle | Verifonix | Verifonix | goblin | goblin | bright green skin, a yellow vest |
| jungle | Enigma Ward | Enigma Ward | tiger | wargolem | grey stone, violet glow |
| jungle | Mahamba | Mahamba | crocolisk | crocolisk | dark blue-grey |
| jungle | Pogeyan | Pogeyan | tiger | lion | tan, a brown mane |
| jungle | Rippa | Rippa | frenzy | rippa | turquoise head and spines, a deep blue back, cream belly, orange at the fins and gills |
| jungle | Ol' Eary | Ol' Eary | shark | oleary | a huge blue great white, old scars, a harpoon broken off in its back |
| jungle | Gluggle | Gluggle | murloc | murloc | white, red fins |
| teldrassil | Agal | Agal | furbolg | furbolg | bright orange, blue ears |
| teldrassil | Grimmaw | Grimmaw | furbolg | furbolg | black fur, brown face, teal cloth |
| teldrassil | Uruson | Uruson | furbolg | furbolg | blue-grey fur, tan paws |
| teldrassil | Duskstalker | Duskstalker | frostsaber | frostsaber | white, spotted black |
| teldrassil | Fury Shelda | Fury Shelda | harpy | harpy | white wings and hair, red legs |
| teldrassil | Threggil | Threggil | imp | imp | bright orange, white cloth |
| teldrassil | Blackmoss the Fetid | Blackmoss the Fetid | treant | bogbeast | dark blue bark, teal moss |
| darkshore | Carnivous the Breaker | Carnivous the Breaker | furbolg | furbolg | black fur, tan face and paws, green cloth |
| darkshore | Flagglemurk the Cruel | Flagglemurk the Cruel | murloc | murloc | bright blue skin, yellow fins |
| darkshore | Lady Vespira | Lady Vespira | naga | nagacaster | green fins, a violet body |
| darkshore | Lord Sinslayer | Lord Sinslayer | naga | naga | dark teal, blue fins |
| darkshore | Licillin | Licillin | imp | imp | bright blue |
| darkshore | Shadowclaw | Shadowclaw | frostsaber | frostsaber | deep navy, darker stripes |
| darkshore | Strider Clutchmother | Strider Clutchmother | strider | strider | teal body, orange throat |
| darkshore | Firecaller Radison | Firecaller Radison | duskdoomsayer | duskdoomsayer | dull red robe and hood |
| darkshore | Lady Moongazer | Lady Moongazer | naga | nightelf | dark cloak, silver mail |
| moonwood | Eck'alom | Eck'alom | waterelemental | waterelemental | violet-blue water, gold bracers |
| moonwood | Lady Vespia | Lady Vespia | naga | nagacaster | cream-orange body, violet hair fins |
| moonwood | Mist Howler | Mist Howler | wolf | wolf | white, a grey mane |
| moonwood | Mugglefin | Mugglefin | murloc | murloc | cream white skin, red fins |
| moonwood | Oakpaw | Oakpaw | furbolg | furbolg | black fur, tan face, green cloth |
| moonwood | Rorgish Jowl | Rorgish Jowl | furbolg | furbolg | lime green, teal ears |
| moonwood | Prince Raze | Prince Raze | satyr | satyr | white skin, magenta fur |
| moonwood | Terrowulf Packlord | Terrowulf Packlord | worgen | worgen | pale blue-grey fur, dark hands and feet, gold armour |
| moonwood | Ursol'lok | Ursol'lok | bear | bear | blue-black, a tan muzzle |
| moonwood | Akkrilus | Akkrilus | felguard | azrethok | black and orange, gold plate, green fire |
| moonwood | Apothecary Falthis | Apothecary Falthis | pactwarlock | plaguebrewer | black robe, bone-white skin |
| moonwood | Branch Snapper | Branch Snapper | treant | bogbeast | black-green, dark bark |
| moonwood | Darkslayer Mordenthal | Darkslayer Mordenthal | worgen | deathstalker | violet and black, grey skin |
| canyons | Pridewing Patriarch | Pridewing Patriarch | wyvern | wyvern | grey-white fur, maroon mane and wings |
| canyons | Sorrow Wing | Sorrow Wing | wyvern | wyvern | white fur, black mane, violet wings |
| canyons | Sister Riven | Sister Riven | harpy | harpy | sea-green wings and feathers, tan skin |
| canyons | Arae | Arae | wyvern | vulture | slate blue and black |
| canyons | Brother Ravenoak | Brother Ravenoak | stag | nightelfdruid | blue hair, dark blue leathers |
| canyons | Dustflight the Cowardly | Dustflight the Cowardly | thunderlizard | strider | violet and black |
| canyons | Feras | Feras | panther | lioness | yellow, black spots |
| canyons | Foreman Rigger | Foreman Rigger | goblin | woodbandit | orange waistcoat, brown trousers |
| canyons | Goldenback | Goldenback | kobold | gorilla | white fur, orange face |
| canyons | Khep-Re | Khep-Re | basilisk | rarebeetle | purple-brown, blue plates |
| canyons | Nal'taszar | Nal'taszar | harpy | faerie | teal, violet and red wings |
| canyons | Quall | Quall | stag | owl | ice blue |
| canyons | Sentinel Amarassan | Sentinel Amarassan | panther | nightelf | violet and silver mail |
| canyons | Sparkwing | Sparkwing | wyvern | windserpent | blue |
| canyons | Taskmaster Whipfang | Taskmaster Whipfang | kobold | gnollbrute | orange fur, blue-grey trousers |
| canyons | Tenok | Tenok | basilisk | velociraptor | violet and blue |
| canyons | Vengeful Ancient | Vengeful Ancient | stag | treant | orange bark, yellow leaves |
| canyons | Volux | Volux | wyvern | silithidwasp | deep blue |
| canyons | Iriss the Widow | Iriss the Widow | spiderlurker | rarebonespider | pale pink-brown bone, orange eyes |
| barrens | Brokespear | Brokespear | centaur | centaur | black horse, dark brown skin and leathers |
| barrens | Rocklance | Rocklance | centaur | centaur | black horse, tan skin, a huge blade |
| barrens | Stonearm | Stonearm | centaur | centaur | dark horse, red-orange skin, red armour |
| barrens | Swiftmane | Swiftmane | zhevra | zhevra | black and white |
| barrens | Elder Mystic Razorsnout | Elder Mystic Razorsnout | quilboar | earthcaller | dark grey, black quills, teal and black robe |
| barrens | Geopriest Gukk'rok | Geopriest Gukk'rok | quilboar | earthcaller | dark grey, black quills, black and gold robe |
| barrens | Hagg Taurenbane | Hagg Taurenbane | quilboar | quilboar | blue-grey hide, black quills, blue trousers |
| barrens | Swinegart Spearhide | Swinegart Spearhide | quilboar | quilboar | mauve-grey hide, black quills |
| barrens | Engineer Whirleygig | Engineer Whirleygig | goblin | goblin | yellow-brown clothes, a yellow helm, olive skin |
| barrens | Humar the Pridelord | Humar the Pridelord | lioness | lion | black, white paws |
| barrens | Silithid Harvester | Silithid Harvester | silithid | silithid | olive shell, teal bands |
| barrens | Sister Rathtalon | Sister Rathtalon | harpy | harpy | sea-green feathers and legs, pale skin |
| barrens | Snort the Heckler | Snort the Heckler | hyena | rarehyena | wine pink, a black mane |
| barrens | Takk the Leaper | Takk the Leaper | raptor | raptor | slate blue-grey, dark legs |
| barrens | Thunderstomp | Thunderstomp | thunderlizard | thunderlizard | red-brown hide, dark plates |
| barrens | Ambassador Bloodrage | Ambassador Bloodrage | goblin | plaguebrewer | dark red robe, pale skin |
| barrens | Azzere the Skyblade | Azzere the Skyblade | raptor | windserpent | grey-brown, rust feathers |
| barrens | Boahn | Boahn | harpy | nightelfdruid | teal hair, indigo robes |
| barrens | Brontus | Brontus | thunderlizard | kodo | grey and pink |
| barrens | Captain Gerogg Hammertoe | Captain Gerogg Hammertoe | quilboar | ironguard | brown and gold leathers |
| barrens | Digger Flameforge | Digger Flameforge | quilboar | ironguard | tan trousers, red beard |
| barrens | Heggin Stonewhisker | Heggin Stonewhisker | quilboar | ironguard | bronze, green trim, grey beard |
| barrens | Malgin Barleybrew | Malgin Barleybrew | quilboar | ironguard | brown leathers, dark beard |
| barrens | Dishu | Dishu | lioness | lioness | yellow, black spots |
| barrens | Foreman Grills | Foreman Grills | goblin | woodbandit | orange waistcoat, brown trousers |
| barrens | Rathorian | Rathorian | quilboar | felguard | purple-brown plate, gold horns |
| barrens | Sludge Anomaly | Sludge Anomaly | hyena | ooze | dark teal |
| barrens | Gesharahan | Gesharahan | crocolisk | hydra | pale green-white, purple fins and mouths |
| barrens | Trigore the Lasher | Trigore the Lasher | turtle | hydra | crimson, tan belly |
| barrens | Sludge Beast | Sludge Beast | ooze | sludge | an olive mantle of moss with orange blooms over rust-red wood |
| durotar | Captain Flat Tusk | Captain Flat Tusk | quilboar | quilboar | red-brown hide, blue armour, white tusks |
| durotar | Geolord Mottle | Geolord Mottle | quilboar | earthcaller | violet-grey, black quills, dark robe |
| durotar | Death Flayer | Death Flayer | scorpid | scorpid | black shell, bone tips |
| durotar | Dustwind Eggtender | Dustwind Eggtender | harpy | harpy | black feathers, tan skin |
| durotar | Felweaver Scornn | Felweaver Scornn | quilboar | orccaster | olive skin, dark brown robe |
| durotar | Sergeant Curtis | Sergeant Curtis | pactwarlock | footpad | white and blue tabard |
| durotar | Shal'ma | Shal'ma | imp | tiger | black, dark brown bars |
| durotar | Warlord Kolkanis | Warlord Kolkanis | centaur | centaurbrute | dark coat, red skin |
| durotar | Watch Commander Zalaphil | Watch Commander Zalaphil | quilboar | zalaphil | blond and bearded, steel plate, a green tabard with a gold anchor, sword and shield |
| mulgore | Ghost Howl | Ghost Howl | canyonwolf | canyonwolf | blue-white |
| mulgore | Mazzranache | Mazzranache | strider | strider | flamingo pink, a black head and legs |
| mulgore | Sister Hatelash | Sister Hatelash | harpy | harpy | navy-black wings, white skin |
| mulgore | Snagglespear | Snagglespear | gnoll | gnollbrute | orange with dark spots, steel shoulders |
| mulgore | The Rake | The Rake | lioness | lion | gold, a brown mane |
| mulgore | "Pokey" Thornmantle | "Pokey" Thornmantle | quilboar | quilboar | white hide, blue trousers |
| mulgore | Arra'chea | Arra'chea | kodo | kodo | dark brown-grey |
| mulgore | Doomsayer Wiserunner | Doomsayer Wiserunner | goblin | taurencaster | grey-blue fur, red skirt |
| mulgore | Enforcer Emilgund | Enforcer Emilgund | goblin | ogre | tan, blue bands |
| mulgore | Snarlsnout | Snarlsnout | gnoll | gnollbrute | white and blue, bronze plate |
| mulgore | Stormherald Ukta | Stormherald Ukta | strider | centaurcaster | black coat, blonde hair, violet |
| mulgore | Thornstarter Igleg | Thornstarter Igleg | quilboar | earthcaller | dark violet robe, brown quills |
| thousandneedles | Achellios the Banished | Achellios the Banished | centaur | centaur | brown horse, white skin and mane, blue belt |
| thousandneedles | Gibblesnik | Gibblesnik | kobold | kobold | pink snout and arms, yellow pack, orange fur |
| thousandneedles | Harb Foulmountain | Harb Foulmountain | tauren | tauren | white arms, brown-black face, brown leathers |
| thousandneedles | Heartrazor | Heartrazor | wyvern | wyvern | pale grey-green fur, crimson mane, maroon wings |
| thousandneedles | Ironeye the Invincible | Ironeye the Invincible | basilisk | basilisk | black hide with yellow spots, teal claws |
| thousandneedles | Vile Sting | Vile Sting | scorpid | scorpid | white shell, turquoise spots |
| thousandneedles | Barnacle Jim | Barnacle Jim | turtle | crab | dark slate-brown |
| thousandneedles | Cyn | Cyn | wyvern | silithidwasp | teal and brown, red wing spots |
| thousandneedles | Kaxx | Kaxx | silithid | silithidreaver | yellow-green, black spots |
| thousandneedles | Krkk'kx | Krkk'kx | silithid | silithidreaver | tan-pink, black spots |
| thousandneedles | Nyaj | Nyaj | silithid | silithidreaver | cyan, black spots |
| thousandneedles | Rrakk | Rrakk | harpy | bat | brown, crimson wings |
| thousandneedles | Skyshadow | Skyshadow | windserpent | windserpent | gold wings, dark body |
| thousandneedles | The Barbed Horror | The Barbed Horror | scorpid | scorpid | black, orange runes |
| thousandneedles | Venomclaw | Venomclaw | scorpid | scorpid | turquoise, black spots |
| thousandneedles | Strix the Barbed | Strix the Barbed | silithid | ravager | dark crimson and violet |
| thousandneedles | Silithid Ravager | Silithid Ravager | silithid | silithidreaver | tan-orange, dark violet legs |
| desolace | Crusty | Crusty | naga | crab | orange-red all over |
| desolace | Accursed Slitherblade | Accursed Slitherblade | naga | naga | moss green, yellow-green fins |
| desolace | Cursed Centaur | Cursed Centaur | centaur | centaur | black-green horse, olive skin |
| desolace | Hissperak | Hissperak | basilisk | basilisk | dark green hide, yellow spots, teal legs |
| desolace | Prince Kellen | Prince Kellen | satyr | satyr | sea-green skin, golden brown fur |
| desolace | Giggler | Giggler | zombie | hyena | white, a dark crest |
| desolace | Kaskk | Kaskk | satyr | felguard | blue-grey skin, red and black plate |
| forest | Antilus the Soarer | Antilus the Soarer | hippogryph | hippogryph | ice white, teal feet |
| forest | Bloodroar the Stalker | Bloodroar the Stalker | yeti | yeti | black fur, dark skin, black horns |
| forest | Old Grizzlegut | Old Grizzlegut | bear | bear | dark brown-black |
| forest | Qirot | Qirot | silithid | silithidwasp | grey body, pale spotted wings |
| forest | Snarler | Snarler | wolf | wolf | charcoal |
| forest | Arash-ethis | Arash-ethis | gorilla | windserpent | pale green and cream |
| forest | Diamond Head | Diamond Head | seagiant | makrura | blue-violet, pink claws |
| forest | Gnarl Leafbrother | Gnarl Leafbrother | wolf | treant | teal-green bark |
| forest | Lady Szallah | Lady Szallah | seagiant | nagacaster | bright green, yellow crest |
| forest | Lorthalium | Lorthalium | tauren | hippogryph | violet-white light |
| forest | Mordei the Earthrender | Mordei the Earthrender | harpy | satyrcaster | pale grey skin, violet fur |
| forest | Mushgog | Mushgog | ogre | bogbeast | cream bark, olive moss |
| forest | Prince Lakma | Prince Lakma | hippogryph | chimaera | sea green, dark head |
| forest | The Razza | The Razza | yeti | chimaera | lime green |
| forest | Skarr the Unbreakable | Skarr the Unbreakable | ogre | skarr | cream skin, dark round shoulders and discs rimmed red, chains, fur cuffs, a spiked mace |
| dustwallow | Burgle Eye | Burgle Eye | murloc | murloc | sky blue skin, yellow fins |
| dustwallow | Darkmist Widow | Darkmist Widow | spiderlurker | spider | black, a great red mark |
| dustwallow | Dart | Dart | raptor | raptor | bright orange, teal stripes |
| dustwallow | Lord Angler | Lord Angler | makrura | makrura | teal shell, a cream belly |
| dustwallow | The Rot | The Rot | ooze | ooze | glowing turquoise, a gold skull |
| dustwallow | Brimgore | Brimgore | blackwhelp | blackdrake | black, orange bands and wings |
| dustwallow | Anith | Anith | crocolisk | windserpent | grey and red, orange crest |
| dustwallow | Blinkeye the Rattler | Blinkeye the Rattler | crocolisk | serpent | cream belly, orange frill, teal back |
| dustwallow | Drogoth the Roamer | Drogoth the Roamer | turtle | bogbeast | bright green moss, dark trunk |
| dustwallow | Hayoc | Hayoc | raptor | windserpent | tan feathers, brown body |
| dustwallow | Hugeclaw | Hugeclaw | murloc | crab | brown-green |
| dustwallow | Nychus | Nychus | raptor | velociraptor | green and tan |
| dustwallow | Oozeworm | Oozeworm | threshadon | borer | orange, black bands |
| dustwallow | Roth-Salam | Roth-Salam | raptor | rarebeetle | orange-brown |
| dustwallow | Teromak | Teromak | turtle | silithidwasp | purple-black, orange wings |
| dustwallow | Ripscale | Ripscale | crocolisk | crocolisk | murky tan and olive |
| dustwallow | Scintillex | Scintillex | spiderlurker | rareshalespider | blue-violet rock, red crystals |
| dustwallow | Paraliss | Paraliss | spiderlurker | rarebonespider | orange-brown bone |
| dustwallow | Scruff | Scruff | raptor | rarewarboar | dark brown, tan plates with teal marks |
| dustwallow | Heronis | Heronis | turtle | rareeagle | pale cream, brown-tipped |
| desert | Cyclok the Mad | Cyclok the Mad | ogre | cyclok | two heads, one a cyclops, pale grey-teal skin, dark coils, plum cloth, bare fists |
| desert | Omgorn the Lost | Omgorn the Lost | ogre | rareogrelord | tan skin, war paint, an ochre plate, one blue-grey shoulder |
| desert | Haarka the Ravenous | Haarka the Ravenous | silithid | silithidreaver | black, turquoise bands |
| desert | Jin'Zallah the Sandbringer | Jin'Zallah the Sandbringer | sandtroll | sandtrollhexer | grey-brown skin, olive and gold robe, red crest |
| desert | Warleader Krazzilak | Warleader Krazzilak | sandtroll | sandtroll | grey skin, brown leathers |
| desert | Murderous Blisterpaw | Murderous Blisterpaw | hyena | hyena | tan, a red-brown spotted back, dark legs |
| desert | Andre Firebeard | Andre Firebeard | buccaneer | buccaneer | purple shirt, blue trousers, red beard |
| desert | Aquementas the Unchained | Aquementas the Unchained | turtle | waterelemental | pale turquoise |
| desert | Emberwing | Emberwing | ogre | vulture | black and orange |
| desert | Fronkle the Disturbed | Fronkle the Disturbed | buccaneer | goblin | green, pale blue shirt |
| desert | Kregg Keelhaul | Kregg Keelhaul | buccaneer | goblin | yellow-green, blue waistcoat |
| desert | Occulus the Corrupted | Occulus the Corrupted | vulture | blackdrake | black, dark blue wings |
| desert | Scorpitar | Scorpitar | scorpid | scorpid | dark red and cream |
| desert | Slaverjaw | Slaverjaw | hyena | hyena | dark red, black crest |
| desert | Twisted Reflection of Narain | Twisted Reflection of Narain | sandtroll | gnome | violet shadow |
| desert | Harakiss the Infestor | Harakiss the Infestor | silithidreaver | silithidcolossus | bright blue, teal belly, violet scythes |
| desert | Greater Firebird | Greater Firebird | vulture | firebird | red, black wing edges, a white ruff, two long striped plumes |
| desert | Soriid the Devourer | Soriid the Devourer | silithid | silithidreaver | magenta-orange, black |
| crater | Clutchmother Zavas | Clutchmother Zavas | silithid | silithidreaver | black, yellow bands |
| crater | Ravasaur Matriarch | Ravasaur Matriarch | velociraptor | velociraptor | bright green, red-brown marks |
| crater | Uhk'loc | Uhk'loc | gorilla | gorilla | pale jade green |
| crater | Gruff | Gruff | thunderlizard | thunderlizard | mossy green, brown plates |
| crater | King Mosh | King Mosh | trex | trex | brown-orange and tan |
| silithus | Gretheer | Gretheer | tarantula | tarantula | shaggy bone-grey legs and body |
| silithus | Grubthor | Grubthor | borer | borer | orange, banded black |
| silithus | Huricanian | Huricanian | airelemental | airelemental | dark violet wind, brown bracers |
| silithus | Krellack | Krellack | scorpid | scorpid | black shell, orange-red spots |
| silithus | Lapress | Lapress | silithid | silithidreaver | magenta and black |
| silithus | Rex Ashil | Rex Ashil | silithid | silithidwasp | violet body, pale teal wings |
| silithus | Zora | Zora | silithid | silithidwasp | red-orange body, jade wings |
| silithus | Twilight Lord Everun | Twilight Lord Everun | duskdoomsayer | duskdoomsayer | black robe, violet and silver trim |
| silithus | Ffexk the Dunestalker | Ffexk the Dunestalker | silithid | silithidwasp | brown-black |
| silithus | Ogmot the Mad | Ogmot the Mad | duskzealot | ogre | dark mauve skin, brown leathers |
| silithus | Toxx | Toxx | scorpid | scorpid | dark green, blue claws |
| silithus | Karapax | Karapax | silithid | ravager | purple body, orange-tan shell and claws |
| silithus | Qu'rik | Qu'rik | silithidreaver | silithidcolossus | dark red, rust |
| silithus | Setis | Setis | duskzealot | anubisath | black jackal, white headcloth, gold |
| silithus | Acroniss | Acroniss | airelemental | manawyrm | magenta and crimson |
| cove | Gatekeeper Rageroar | Gatekeeper Rageroar | furbolg | furbolg | black fur, tan face, green cloth |
| cove | General Fangferror | General Fangferror | naga | naga | blue body, violet fins, red mouth |
| cove | Lady Sesspira | Lady Sesspira | naga | nagacaster | crimson body, violet hair fins |
| cove | Master Feardred | Master Feardred | satyr | satyr | violet-blue skin, magenta fur |
| cove | Monnos the Elder | Monnos the Elder | giant | giant | dark grey rock, green moss, a white beard |
| cove | Scalebeard | Scalebeard | turtle | turtle | bright blue hide, green shell, teal rim |
| cove | Antilos | Antilos | stag | hippogryph | lilac-white, blue legs |
| cove | The Evalcharr | The Evalcharr | giant | chimaera | yellow, pale membranes |
| cove | Varo'then's Ghost | Varo'then's Ghost | banshee | apparition | ice blue |
| cove | Magister Hawkhelm | Magister Hawkhelm | satyrcaster | bloodelfcaster | red and black robe, red hair |
| cove | N.U.T.Z. | N.U.T.Z. | hippogryph | rareclocksquirrel | clockwork squirrel in white steel, red and gold |
| felwood | Alshirr Banebreath | Alshirr Banebreath | satyr | satyrcaster | green skin, golden brown fur |
| felwood | Death Howl | Death Howl | wolf | wolf | pure white |
| felwood | Dessecus | Dessecus | bogbeast | bogbeast | crimson body, black mane |
| felwood | Immolatus | Immolatus | infernal | infernal | olive-green rock, yellow-green fire |
| felwood | Mongress | Mongress | plaguebear | bear | golden |
| felwood | Olm the Wise | Olm the Wise | owl | owl | pale spectral green |
| felwood | Ragepaw | Ragepaw | deadfurbolg | deadfurbolg | black and tan, teal cloth |
| felwood | The Ongar | The Ongar | ooze | ooze | grey-green slime |
| felwood | Cida | Cida | deadfurbolg | silithidwasp | lime, red spots |
| felwood | Dilennaa | Dilennaa | bogbeast | borer | green |
| felwood | Duskcoat | Duskcoat | wolf | tiger | grey-green, pale stripes |
| felwood | Fidonis | Fidonis | wolf | plaguehound | pale green, a tan mane |
| felwood | Grimrot | Grimrot | plaguebear | plaguebear | sickly green |
| felwood | Grovepaw | Grovepaw | wolf | worg | olive and cream |
| felwood | Needle | Needle | ooze | spider | black, red spines |
| felwood | Spinecrawl | Spinecrawl | satyr | ravager | dark olive green |
| felwood | Gezan | Gezan | wolf | warpstalker | brown-orange, yellow-green patches, red spines |
| felwood | Blackbog the Fang | Blackbog the Fang | felhound | netherray | red shell, black fins |
| felwood | Thicket | Thicket | owl | moth | bright green wings, blue and pink body |
| snow | Grizzle Snowpaw | Grizzle Snowpaw | furbolg | furbolg | white fur, pink face and paws, red cloth |
| snow | Kashoch the Reaver | Kashoch the Reaver | giant | giant | ice-blue rock, snow for moss |
| snow | Lady Hederine | Lady Hederine | succubus | succubus | crimson wings and leathers, tan skin |
| snow | Mezzir the Howler | Mezzir the Howler | yeti | yeti | mauve-brown fur, red-brown horns |
| snow | Rak'shiri | Rak'shiri | frostsaber | frostsaber | ice blue, navy stripes |
| snow | General Colbatann | General Colbatann | scalebane | scalebane | blue scales, bronze and white plate |
| snow | Arcanus | Arcanus | frostsaber | plaguehound | dark blue, glowing cyan |
| snow | Azurous | Azurous | wyrmkin | drake | blue, pink-tan wings |
| snow | Bornak the Gorer | Bornak the Gorer | yeti | rhino | dark violet-grey wool |
| snow | Bruiser | Bruiser | yeti | rhino | grey-violet, dark legs |
| snow | Gal'dorak | Gal'dorak | yeti | rhino | pale pink-white |
| snow | Iceclaw | Iceclaw | frostsaber | lioness | blue back, pale pink belly |
| snow | Norissis | Norissis | chimaera | chimaera | purple, dark blue heads |
| snow | Ronak | Ronak | chimaera | chimaera | white and blue |
| snow | Quetzl | Quetzl | frostsaber | windserpent | teal and red |
| snow | Sian-Rotam | Sian-Rotam | frostsaber | lion | white, a black mane |
| snow | The Deep Tunneler | The Deep Tunneler | yeti | jormungar | sea green, grey belly |
| snow | Manas | Manas | whelp | dragonhawk | pale slate blue |
| razorfenkraul | Blind Hunter | Blind Hunter | bat | bat | grey-white, pink inside the wings |
| razorfenkraul | Earthcaller Halmgar | Earthcaller Halmgar | earthcaller | earthcaller | grey-violet, pale quills, royal blue robe |
| razorfenkraul | Razorfen Spearhide | Razorfen Spearhide | quilboar | quilboar | dark blue-grey hide, maroon leathers |
| razorfendowns | Ragglesnout | Ragglesnout | quilboar | quilboar | dark slate hide, crimson leathers |
| scarletgraveyard | Fallen Champion | Fallen Champion | minion | brute | crimson plate and cloth |
| scarletgraveyard | Ironspine | Ironspine | minion | brute | dark steel plate, horned helm, brown fur |
| scarletgraveyard | Azshir the Sleepless | Azshir the Sleepless | zombie | azshir | a ghost: long black hair and a goatee, a white shirt, black trousers |
| zulfarak | Zerillis | Zerillis | sandtroll | sandtroll | dark grey-green skin, black armour |
| zulfarak | Sandarr Dunereaver | Sandarr Dunereaver | sandtrollhexer | sandtrollhexer | tan-brown skin, rust-red plate, an orange crest |
| zulfarak | Dustwraith | Dustwraith | sandtroll | dustwraith | white crest and beard, dark plum leathers trimmed ochre, claws in both hands |
| blackrockdepths | Panzor the Invincible | Panzor the Invincible | wargolem | wargolem | tan-bronze, runes unlit |
| blackrockdepths | Warder Stilgiss | Warder Stilgiss | ironguard | firebinder | navy and gold robe, a white beard |
| blackrockdepths | Verek | Verek | firehound | verek | bright red, a mane of flame, dark legs |
| lowerblackrock | Spirestone Battle Lord | Spirestone Battle Lord | ogre | rareogre | pale green-white skin and a blue-green face, blue steel plate rimmed in gold |
| lowerblackrock | Spirestone Butcher | Spirestone Butcher | ogre | rareogre | grey-white skin and a grey-blue face, dark steel plate rimmed in bronze |
| lowerblackrock | Spirestone Lord Magus | Spirestone Lord Magus | ogre | lordmagus | two heads, one a cyclops, yellow-tan skin, teal coils, blue cloth, a short mace alight at its head |
| lowerblackrock | Ghok Bashguud | Ghok Bashguud | orc | orc | dark brown skin, bright red plate |
| lowerblackrock | Bannok Grimaxe | Bannok Grimaxe | orc | orc | grey skin, great red shoulders |
| lowerblackrock | Crystal Fang | Crystal Fang | spider | spider | thin legs, blue-violet all over |
| upperblackrock | Jed Runewatcher | Jed Runewatcher | orc | orc | grey-white skin, dark violet clothes |
| stratholmeliving | Skul | Skul | skelmage | skelmage | dark bones, steel shoulders, a crimson-violet robe |
| stratholmeliving | Hearthsinger Forresten | Hearthsinger Forresten | skelmage | forresten | a ghost: long black hair in two bound locks, a goatee, olive leathers trimmed orange |
| stratholmedead | Stonespine | Stonespine | gargoyle | gargoyle | dark red-brown, brown wings |
| howlingfjord | Vigdis the War Maiden | Vigdis the War Maiden | vrykul | vigdis | a brown hood edged pale, laced leathers, a bow (WoW's rides a drake) |
| howlingfjord | King Ping | King Ping | crab | penguin | a penguin: black back, white breast, dark red plumes, a hooked orange beak |
| borean | Icehorn | Icehorn | rhino | rhino | pale grey-brown wool, blue frost on the legs |
| borean | Fumblub Gearwind | Fumblub Gearwind | gnomebot | gyrocopter | a mechagnome at the wheel of a flying machine: a long rotor, two grey engines, a red chest, a pale tail |
| dragonblight | Scarlet Highlord Daion | Scarlet Highlord Daion | crusader | crusader | bright red plate, a pale hood |
| dragonblight | Tukemuth | Tukemuth | mammoth | mammoth | grey wool, great ivory tusks |
| dragonblight | Crazed Indu'le Survivor | Crazed Indu'le Survivor | magnataur | crazedtuskarr | a tuskarr: blue-grey hide, yellow whiskers and topknot, tusks, an axe |
| grizzly | Arcturis | Arcturis | bear | bear | a pale blue-green spirit |
| grizzly | Syreian the Bonecarver | Syreian the Bonecarver | vrykul | syreian | navy leathers, a deep hood, a bone bow |
| grizzly | Grocklar | Grocklar | frostgiant | irongiant | dark brown plates, grey-tan skin, blue runes |
| grizzly | Seething Hate | Seething Hate | ooze | fleshbeast | pure black |
| zuldrak | Gondria | Gondria | frostsaber | frostsaber | a violet spirit, striped |
| zuldrak | Terror Spinner | Terror Spinner | spider | spider | thin legs, dark brown |
| zuldrak | Griegen | Griegen | ghoul | ghoul | cream skin, tan hands, pink muscle |
| zuldrak | Zul'drak Sentinel | Zul'drak Sentinel | rockelemental | drakkarigolem | violet carved stone, a troll's mask under a fan of a crest, pale blue eyes |
| sholazar | Loque'nahak | Loque'nahak | frostsaber | frostsaber | tan and cream, dark swirls, blue light |
| sholazar | Aotona | Aotona | eagle | macaw | a blue macaw, violet flight feathers, a dark hooked beak |
| stormpeaks | Skoll | Skoll | wolf | wolf | electric blue, a dark mane, glowing |
| stormpeaks | Dirkee | Dirkee | wargolem | mechagnome | bronze and green steel, yellow lights |
| icecrown | Hildana Deathstealer | Hildana Deathstealer | valkyr | valkyr | spectral teal |
| icecrown | High Thane Jorfus | High Thane Jorfus | vrykul | jorfus | dark blue plate lit from its seams, a dragon's mask with two tall horns, a runed sword |
| icecrown | Putridus the Ancient | Putridus the Ancient | vargul | vargul | teal-green rotten skin, dark furs |
| blackfathom | Lorgus Jett | Lorgus Jett | duskdoomsayer | duskdoomsayer | midnight blue robe |
| eversong | Eldinarcus | Eldinarcus | arcaneelemental | arcaneelemental | bright blue, violet at the shoulders, dark bracers |
| eversong | Tregla | Tregla | foresttrollaxe | foresttrollaxe | green skin, a red crest, red pads, an axe |
| ghostlands | Dr. Whitherlimb | Dr. Whitherlimb | ghoul | plaguebrewer | blue-white skin, a long grey-green apron, violet hair |
| bloodmyst | Fenissa the Assassin | Fenissa the Assassin | bloodelf | bloodelf | black leathers cut with red, blue-black hair |
| hellfire | Mekthorg the Wild | Mekthorg the Wild | felorc | mekthorg | a red fel orc, bald, great hide shoulders rimmed pale, a dark kilt, a cleaver lit red |
| hellfire | Fulgorge | Fulgorge | borer | fulgorge | rust and tan rings, crimson back, jaws and spines |
| hellfire | Vorakem Doomspeaker | Vorakem Doomspeaker | terrorfiend | wrathguard | a wrathguard: lilac hide, jagged green plate, a tall crest, two violet blades |
| zangarmarsh | Bog Lurker | Bog Lurker | fungalgiant | boglurker | dark moss, pink limbs |
| zangarmarsh | Coilfang Emissary | Coilfang Emissary | nagacaster | emissary | pale skin, violet fins, a gold crown, a white and green striped top, a rust-red tail, a green staff |
| zangarmarsh | Marticar | Marticar | marshstrider | marshstrider | pale pink-white all over |
| terokkar | Crippler | Crippler | apparition | bonyconstruct | blue-grey bones and hide |
| terokkar | Doomsayer Jurim | Doomsayer Jurim | auchenaipriest | jurim | a bare blue-grey draenei, a pointed crest, beasts' skulls for shoulders, a black kilt lit teal |
| terokkar | Okrek | Okrek | arakkoamage | okrek | a teal plumed crown and mantle, a green gown over purple, a horned staff on the back |
| nagrand | Bro'Gaz the Clanless | Bro'Gaz the Clanless | ogremage | brogaz | cream skin, an orange robe over one shoulder, the second head hooded, white and green plate, a red mace |
| nagrand | Goretooth | Goretooth | clefthoof | crocolisk | grey-brown, pale stripes |
| nagrand | Voidhunter Yar | Voidhunter Yar | voidwalker | voidlord | a voidlord: a blue-black shade under great red plates rimmed pale |
| bladesedge | Hemathion | Hemathion | blackwhelp | blackdrake | black-brown hide, orange wings and belly |
| bladesedge | Morcrush | Morcrush | ogre | colossus | black rock, teal crystals |
| bladesedge | Speaker Mar'grom | Speaker Mar'grom | ogremage | margrom | grey-blue skin, an orange robe over one shoulder, the second head hooded, white and green plate, a gold staff round a violet crystal |
| netherstorm | Chief Engineer Lorthander | Chief Engineer Lorthander | bloodelf | lorthander | red-gold hair and beard, spectacles, a red robe, a golden wrench of a staff |
| netherstorm | Ever-Core the Punisher | Ever-Core the Punisher | arcaneelemental | arcaneguard | pale cyan and white |
| netherstorm | Nuramoc | Nuramoc | netherdrake | nuramoc | violet, dark teal plates on wings, back and legs |
| shadowmoon | Ambassador Jerrikar | Ambassador Jerrikar | satyr | jerrikar | slate skin, blood-red fur, a curved blue sword |
| shadowmoon | Collidus the Warp-Watcher | Collidus the Warp-Watcher | felguard | observer | a red beholder, one great eye and a ring of small ones, rows of teeth, long tentacles |
| shadowmoon | Kraator | Kraator | infernal | kraator | brown rock, orange and yellow fires at its joints, molten hands and feet |
| stockade | Bruegal Ironknuckle | Bruegal Ironknuckle | ironguard | bruegal | a bald dwarf, a long blue-black beard, bare arms, ochre trousers |
| gnomeregan | Dark Iron Ambassador | Dark Iron Ambassador | ironguard | darkironambassador | a rose and violet robe, a long white beard, a green-gemmed mace |
| shadowfang | Deathsworn Captain | Deathsworn Captain | banshee | deathsworn | a ghost in steel plate, brown hair, a greatsword |
| wailingcaverns | Deviate Faerie Dragon | Deviate Faerie Dragon | windserpent | faerie | cyan-blue, wings red, yellow and navy |
| maraudon | Meshlok the Harvester | Meshlok the Harvester | treant | meshlok | a green mantle of moss over pale blue-green wood |
| cave | Miner Johnson | Miner Johnson | woodbandit | minerjohnson | black hair, a moustache and chin beard, a brown jerkin yoked in bone, a green-jewelled girdle, olive trousers, a pick |
| diremaulwest | Tsu'zee | Tsu'zee | nightelf | tsuzee | a ghost: teal hair, a midnight gown with a pale panel, gold-winged shoulders |
