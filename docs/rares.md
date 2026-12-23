# The rare elites

**The rule** (2026-12-23; Steve: "I want to ensure it's not a random selection. There needs to be some logic behind it", and "nothing is
built without a census if taking wow as a basis"): every rare elite is one of WoW's own rares or named elites, **in the zone it's from**,
in the colours of **its own picture**, under a name a letter or a word off WoW's. No original, no rare. How they behave: `docs/mechanics.md`, Rare elites.

**The census:** the wiki's lists of every vanilla zone's rares: 595 in all, 585 with a picture. 582 are in. The 13 left out: ten have no picture to go by (Jorul,
Mokwa, Dro'zem the Blasphemous, Hellgazer, Soul of Tanaris, Mowgh, Nightscreech, Wrathvine, Coldrasp, Shadowstalker), Ol' Eary and Rippa are fish of the open sea,
which nothing in the game swims in, and Caliph Scorpidsting is Tanaris's guardian already.

**Each was set beside its picture** before it went in. What still differs, all of it shape and not colour:
- People (the Crimson and Shadowforged, bandits, foremen, cultists) wear their kind's outfit in the right colours, not their own: Highlord Mastragonde has a hood he lacks in WoW,
  Morgayne the Sly and Vigdas the War Maiden are closest to the ordinary bandit and shield-maiden, High Thane Jorfas shows his face.
- The two-headed ogres, armoured ogres and gnolls carry their kind's weapon and armour. Terrowolf Packlord lacks his black mane.
- Tabby big cats (Loque'nahek, Duskstalkar) are striped where WoW's are spotted.
- Drakes and wind serpents have one colour of wing where WoW's shade from one to another.
- Warp stalkers lack WoW's yellow-green patches, ravagers' claws are the colour of the body, and the war boars' steel is one pattern where WoW has three.
- Dwarves keep the ironguard's helm and tankard; Watcher Evah, Marrus and the like carry their kind's weapon, not their own.

**Bodies built for them** (`scripts/blender/`): `rarehounds.py` (fox, mastiff, core hound), `rarebugs.py` (tarantula, shale spider, bone spider, silithid colossus),
`rarebeasts.py` (beetle, bone raptor, eagle, mana wyrm, clockwork squirrel and rabbit), `rarewar.py` (war boar, felsteed), `rarefolk.py` (anubisath, eredar, war machine,
pumpkin man, monkey). A `rare*` model is another kind's body for one rare; the core hound, colossus, mana wyrm, anubisath and eredar are kinds of their own, free for the raids.

**To add or change one:** its line in `scripts/rares/rares.txt` (the file's head says how), then `node scripts/atlas.mjs <dir> <its body>`,
`python3 scripts/rares/coats.py list` and `python3 scripts/rares/coats.py <dir> <its slug>`; set it beside its picture; bump `VERSION` in `public/sw.js`.
A kind new to the rares needs its parts in `PARTS` (`coats.py`) and its moves in `RARE_MOVES` (`src/engine/rares.ts`). The pictures are Blizzard's: never here.

## The forms kept aside
48 bodies of our own invention were the rare elites for a day (`scripts/blender/rares.py`, `rarekit.py`). `rareogre` and `rarehyena` are bodies of rares above;
the others are out of the game because they had no original, or strayed from it. Nothing is lost: the built models are on questfall-classic's `models` branch, in `mobs/rares/built/`.
To bring one back as a rare's body: copy it to `public/models`, name it after `=` in `rares.txt`.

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

## All of them
<!-- the table: made by scripts/rares/coats.py list -->

| Zone | Rare | WoW's | In place of | Body | From its picture |
|---|---|---|---|---|---|
| plains | Narg the Taskmaker | Narg the Taskmaster | kobold | kobold | grey-brown fur, blue clothes, pink snout, candle pack |
| plains | Gog Fatcandle | Gug Fatcandle | kobold | kobold | red-brown clothes, bright pink snout, candle pack |
| plains | Mother Fangs | Mother Fang | spiderlurker | spider | thin legs, brown all over |
| plains | Morgayne the Sly | Morgaine the Sly | woodbandit | woodbandit | dark brown leathers, red mask |
| plains | Thuras Lightfingers | Thuros Lightfingers | woodbandit | woodbandit | ochre and brown leathers, red mask, steel shoulders |
| plains | Griff Swiftbite | Gruff Swiftbite | gnoll | gnoll | orange-red crest and back, grey face and arms, spotted |
| plains | Fedfannel | Fedfennel | gnoll | gnoll | slate grey, blue-black crest |
| plains | Elder Finseeker | Elder Finseer | murloc | tideseer | orange-yellow, purple crest, red hands |
| plains | Grizzled Benn | Grizzled Ben | bear | bear | dark brown |
| plains | Lamepaw the Whimperar | Lamepaw the Whimperer | wolf | worg | blue-grey, a brown mane |
| plains | Matriarch Bristlefurr | Matriarch Bristlefur | bear | bear | grey-brown |
| plains | Snoot the Rootar | Snoot the Rooter | boar | boar | orange-brown, pale belly |
| plains | Tarantiss | Tarantis | spiderlurker | spider | green, yellow bars |
| plains | Terrapiss | Terrapis | murloc | turtle | grey-green shell, pink rim |
| plains | Bushytail | Bushtail | wolf | rarefox | bright sky-blue fox, white muzzle |
| haunted | Commander Felstorm | Commander Felstrom | minion | brute | horned helm, great silver plate edged black and gold, bone face |
| haunted | Fenras | Fenros | worgen | worgen | blue-grey fur, torn red shirt |
| haunted | Nefuru | Nefaru | worgen | worgencaster | near black, a long black gown |
| haunted | Lord Malathrum | Lord Malathrom | ghoul | ghoul | bone white, arms and shins blood red |
| haunted | Lupus | Lupos | wolf | wolf | white, a teal shine |
| haunted | Naraxes | Naraxis | spiderlurker | spider | black legs, a bright green head and body |
| haunted | Elizah | Eliza | zombie | banshee | pale blue gown |
| haunted | Marina DeSirruss | Marina DeSirrus | woodbandit | woodbandit | grey-blue waistcoat and jeans |
| haunted | Marrus | Marus | worgen | worgen | blue-grey fur, green waistcoat |
| haunted | The Unknown Soldiers | The Unknown Soldier | minion | brute | blue and gold, old bone |
| haunted | Watcher Evah | Watcher Eva | zombie | deathstalker | brown and black leathers, orange trim |
| haunted | Lightning Paws | Lightning Paw | wolf | rarefox | grey-violet fox |
| haunted | The Carven One | Carved One | zombie | rarecarvedone | jack-o'-lantern on a stalk of vines, lit within |
| westfall | Brakk | Brack | murloc | murloc | silver-lilac skin, violet fins |
| westfall | Slurk | Slark | murloc | tideseer | lilac-grey skin, violet fins, magic in hand |
| westfall | Leprithas | Leprithus | ghoul | ghoul | lilac-white, arms blood red |
| westfall | Master Delver | Master Digger | kobold | kobold | blue-grey fur, blue clothes, pink snout |
| westfall | Sergeant Brushclaw | Sergeant Brashclaw | gnoll | gnoll | pale tan-grey, dark spots, brown kilt |
| westfall | Voltros | Vultros | vulture | vulture | dark grey, a pale bald head |
| westfall | Brainwashed Nobel | Brainwashed Noble | woodbandit | woodbandit | black coat, white hair |
| westfall | Foe Reaper 4001 | Foe Reaper 4000 | harvestgolem | harvestwatcher | blue-grey iron |
| westfall | Marisa du'Page | Marisa du'Paige | woodbandit | woodbandit | black leathers |
| redridge | Chattar | Chatter | spiderlurker | raretarantula | maroon all over |
| redridge | Chittar | Chitter | spiderlurker | raretarantula | dark chocolate brown, near-black joints |
| redridge | Kazan | Kazon | orc | orc | grey-brown skin, dark overalls, great tan boots |
| redridge | Ribchasar | Ribchaser | gnoll | gnoll | pale grey, dark spots, steel shoulders |
| redridge | Roth the Silent | Rohh the Silent | gnoll | gnoll | lilac-grey, dark crest, red-brown bracers |
| redridge | Squiddik | Squiddic | murloc | murloc | dark navy all over |
| redridge | Boulderhart | Boulderheart | boar | giant | red sandstone, teal moss |
| redridge | Seeker Aqualonn | Seeker Aqualon | boar | waterelemental | sea green |
| redridge | Snarlflair | Snarlflare | blackwhelp | blackdrake | black, orange-brown wings |
| redridge | Gnolleater | Gnollfeaster | spiderlurker | raretarantula | red-brown |
| dunmorogh | Bjorn | Bjarn | bear | bear | ivory white, ice on the paws |
| dunmorogh | Edan the Growler | Edan the Howler | yeti | yeti | blue-black fur, black horns |
| dunmorogh | Gobblewilt | Gibblewilt | gnome | gnome | green skin, blue-black hair, violet robe |
| dunmorogh | Great Father Arktikus | Great Father Arctikus | icetroll | icetroll | cobalt skin, blue crest, dark steel |
| dunmorogh | Hammerspire | Hammerspine | trogg | trogg | deep blue skin, white hair |
| dunmorogh | Timbar | Timber | wolf | wolf | snow white, a blue shade |
| dunmorogh | Ghostfangs | Ghostfang | frostsaber | lioness | white, a blue back |
| dunmorogh | Weaponised Rabbot | Weaponized Rabbot | radguard | rareclockrabbit | clockwork rabbit, green shell, steel ears |
| lochmodan | Boss Galgash | Boss Galgosh | trogg | trogg | mauve skin, red-violet face, white beard |
| lochmodan | Magush | Magosh | trogg | trogg | tan skin, white hair |
| lochmodan | Emog the Crusher | Emogg the Crusher | ogre | ogre | dark grey skin, blood-red breastplate, white bracers |
| lochmodan | Grizlek | Grizlak | kobold | kobold | dark navy clothes, violet-pink snout |
| lochmodan | Lord Condir | Lord Condar | vulture | vulture | black back, white under the wings |
| lochmodan | Shandra the Spinner | Shanda the Spinner | spiderlurker | spiderlurker | thick white legs, black claws |
| lochmodan | Geoshaper Marin | Geoshaper Maren | trogg | banditmage | white hair, brown leathers |
| lochmodan | Gosh-Haldirr | Gosh-Haldir | boar | crocolisk | dark blue-grey |
| lochmodan | Kubbs | Kubb | kobold | kobold | pink skin, blue clothes |
| lochmodan | Morick Darkbrow | Morick Darkbrew | ironguard | firebinder | black clothes |
| lochmodan | Nixx | Nix | boar | silithidwasp | blue, yellow wings |
| lochmodan | Optimoh | Optimo | ogre | gnomestrider | blue plate, red feet |
| lochmodan | Sagepaws | Sagepaw | ogre | gnollmystic | grey-brown fur, olive robes |
| lochmodan | Whitefinn | Whitefin | threshadon | murloc | white, red fins |
| lochmodan | Ashentail | Ashtail | boar | rarefox | slate-blue fox |
| wetlands | Dragonmaul Battlemaster | Dragonmaw Battlemaster | orc | orc | pale mauve skin and leathers, violet hair |
| wetlands | Garneg Charskul | Garneg Charskull | orc | orc | bright green skin, pale green armour |
| wetlands | Ma'rok Wyrmscale | Ma'ruk Wyrmscale | orc | orc | tan-green skin, emerald armour trimmed red-brown |
| wetlands | Gnawbane | Gnawbone | gnoll | gnollbrute | tan with a spotted back, pale plate |
| wetlands | Leech Spinner | Leech Widow | spiderlurker | spider | thin legs, acid green on black |
| wetlands | Razormaul Matriarch | Razormaw Matriarch | raptor | raptor | ochre-yellow, teal stripes |
| wetlands | Sludgin | Sludginn | tarooze | tarooze | violet-grey slime, a pale dragon skull |
| wetlands | Chopps | Chops | crocolisk | crocolisk | brown-black, grey belly |
| wetlands | Gazz the Loch-Huntar | Gazz the Loch-Hunter | gnoll | gnollbrute | orange fur, grey plate |
| wetlands | Mirelough | Mirelow | tarooze | bogbeast | turquoise moss, brown bark |
| wetlands | Rufus Darkshott | Rufus Darkshot | ironguard | ironguard | black clothes, black beard |
| wetlands | Two-Toe | Two-Toes | murloc | tideseer | pale orange, purple crest, red hands |
| wetlands | Sarletooth | Sarltooth | raptor | rareskelraptor | a raptor's skeleton, blue-white |
| arathi | Foulbellow | Foulbelly | ogre | rareogre | blue-grey skin, steel plate, red belt |
| arathi | Kovurk | Kovork | ogre | rareogre | yellow-tan skin, dark brown leather |
| arathi | Moluk the Crusher | Molok the Crusher | ogre | ogre | cream skin, a bloodied apron |
| arathi | Ruul Onestane | Ruul Onestone | ogre | ogre | dark brown skin, fire in both fists |
| arathi | Geomancer Flintdigger | Geomancer Flintdagger | kobold | rockcaller | navy robe, violet-pink snout |
| arathi | Zalus Witherbark | Zalas Witherbark | foresttroll | foresttrollhexer | red-brown robe, dark green skin |
| arathi | Prince Nazjek | Prince Nazjak | naga | naga | deep teal, blue fins |
| arathi | Zinger | Singer | footpad | footpad | black robe and mask, two blades |
| arathi | Boras | Boros | spiderlurker | silithidwasp | purple-black, orange claws |
| arathi | Ripwings | Ripwing | lioness | vulture | red and black |
| arathi | Saurax | Saurix | raptor | velociraptor | slate blue, violet bars |
| arathi | Phalanacks | Phalanax | raptor | rarebeetle | brown |
| arathi | Nimor the Slayer | Nimar the Slayer | foresttroll | foresttroll | dark green skin, a brown crest |
| arathi | Darbel Montross | Darbel Montrose | shadowmage | banditmage | dark hair, red and black robe |
| arathi | Snuffels | Snuffles | wolf | raremastiff | grey-tan mastiff |
| arathi | Zorne | Zorn | spiderlurker | raretarantula | lime green and black |
| arathi | Glints | Glint | spiderlurker | rareshalespider | grey-blue rock, yellow crystals |
| arathi | Sweey | Swee | bear | rarewarboar | rust-brown, blue-steel plates |
| arathi | Cackler | Cackle | raptor | rareeagle | white parrot-green, black beak |
| hillsbrad | Big Samres | Big Samras | bear | plaguebear | mauve-pink hide, black sores |
| hillsbrad | Creepthass | Creepthess | spiderlurker | spiderlurker | thick pale grey legs, black claws |
| hillsbrad | Lady Zephras | Lady Zephris | naga | nagacaster | green scales, orange fins |
| hillsbrad | Ro'Burk | Ro'Bark | gnoll | gnollbrute | brown, spotted, in bronze and pale plate |
| hillsbrad | Scorgil | Scargil | murloc | murloc | silver-white skin, violet fins |
| hillsbrad | Carcinack | Carcinak | naga | crab | olive, a yellow glow |
| hillsbrad | Chordicks | Chordix | yeti | borer | rose-red |
| hillsbrad | Craw the Ravagar | Craw the Ravager | turtle | crocolisk | dark red |
| hillsbrad | Indigoes | Indigos | yeti | drake | teal-blue, tan wings |
| hillsbrad | Little Bjorne | Little Bjorn | bear | plaguebear | grey-brown, sores |
| hillsbrad | Maggarrack | Maggarrak | turtle | rockelemental | brown rock, molten orange |
| hillsbrad | Tamra Stormpikes | Tamra Stormpike | footpad | ironguard | blue-grey leathers |
| hillsbrad | The Dark Prowlar | The Dark Prowler | lioness | panther | black |
| hillsbrad | Weevill | Weevil | bear | rarebeetle | grey-teal |
| hillsbrad | Dustwings | Dustwing | spiderlurker | moth | grey-blue wings, white fur |
| hillsbrad | Lopexx | Lopex | lion | rarefox | dark blue-grey fox |
| hillsbrad | Miasmis | Miasmiss | spiderlurker | rarebonespider | red-brown bone, red eyes |
| hillsbrad | Alitas | Alitus | bear | rareeagle | tan and straw |
| alterac | Graves Slipknot | Gravis Slipknot | footpad | footpad | black plate, orange mask |
| alterac | Jimmi the Bleeder | Jimmy the Bleeder | footpad | footpad | black leathers, orange mask |
| alterac | Lo'Grush | Lo'Grosh | ogre | ogremage | two heads, slate-blue skin, black and crimson clothes |
| alterac | Skhowel | Skhowl | yeti | yeti | black fur, brown chest and hands |
| alterac | Aruga | Araga | lioness | lioness | tan, cream chest and paws |
| alterac | Cranky Bonj | Cranky Benj | turtle | turtle | orange-brown hide, teal spiked shell, cream rim |
| alterac | Narillasans | Narillasanz | yeti | drake | red, cream wings |
| alterac | Stone Furor | Stone Fury | turtle | rockelemental | blue-black rock, gold and teal bands |
| hinterlands | Ironbeck | Ironback | turtle | turtle | pale stone hide, green shell, pink rim |
| hinterlands | Retherokh the Berserker | Retherokk the Berserker | foresttroll | foresttrollaxe | bright green skin, green armour, two axes |
| hinterlands | Witherhart the Stalker | Witherheart the Stalker | foresttroll | foresttroll | deep teal skin and leathers |
| hinterlands | Zul'arak Hatefowler | Zul'arek Hatefowler | foresttroll | foresttroll | olive-brown skin, red clothes |
| hinterlands | Old Cliffjumper | Old Cliff Jumper | silvermane | silvermane | grey-white, darker back |
| hinterlands | Razortalan | Razortalon | owlbeast | owlbeast | white feathers, blue-grey mane |
| hinterlands | The Reek | The Reak | jadeooze | jadeooze | teal slime, a dragon skull |
| hinterlands | Grimungas | Grimungous | owlbeast | giant | sandstone, green moss |
| hinterlands | Mith'rethas the Enchanter | Mith'rethis the Enchanter | foresttroll | foresttrollhexer | violet robes, green skin |
| hinterlands | Ol' Muddles | Ol' Muddle | silvermane | plaguebear | mauve-brown, red sores |
| hinterlands | Jalinda Summerdrake | Jalinde Summerdrake | foresttroll | bloodelf | green leathers, pale skin, silver hair |
| silverpine | Gorefeng | Gorefang | worg | worg | pale teal-grey, darker mane |
| silverpine | Krethes the Shadowspinner | Krethis the Shadowspinner | spiderlurker | spider | shiny black, red marks |
| silverpine | Old Vicejew | Old Vicejaw | bear | bear | orange-tan |
| silverpine | Ravenclaw Regant | Ravenclaw Regent | minion | brute | horned helm, green-gold plate |
| silverpine | Aquarias the Unbound | Aquarius the Unbound | zombie | waterelemental | glowing pale blue |
| silverpine | Berard the Moon-Crazy | Berard the Moon-Crazed | worgen | worgen | grey-blue fur, dark red clothes |
| silverpine | Bolgaf | Bolgaff | bear | ironguard | green and brown leathers, red beard |
| silverpine | Corpsefeedar | Corpsefeeder | worg | vulture | lavender-blue, dark head |
| silverpine | Effritas | Effritus | zombie | gargoyle | grey stone |
| silverpine | Fenwick Thatross | Fenwick Thatros | murloc | deathstalker | blue-green leathers, pale skin |
| silverpine | Gnathe | Gnath | turtle | borer | bright blue |
| silverpine | Kreee | Kree | zombie | bat | white |
| silverpine | Lost Son of Arugall | Lost Son of Arugal | worgen | worgen | grey fur, gold cloth |
| silverpine | Nightlasher | Nightlash | minion | banshee | pale blue |
| silverpine | Rot Hide Bruisar | Rot Hide Bruiser | bear | gnollbrute | mauve hide, violet mane |
| silverpine | Snarlmanes | Snarlmane | bear | gnoll | dusty mauve and white |
| silverpine | Thule Ravenclaws | Thule Ravenclaw | worgen | banditmage | dark red-brown robe |
| silverpine | Lost Gilnaen Wardog | Lost Gilnean Wardog | worg | raremastiff | stone-grey mastiff |
| silverpine | Fynn's Gambit | Finn's Gambit | bear | rarewarboar | black-blue, steel plates with blue marks |
| tirisfal | Deebb | Deeb | murloc | murloc | lime green skin, red fins |
| tirisfal | Muadd | Muad | murloc | murloc | lilac-grey skin, violet fins |
| tirisfal | Rassan the Needler | Ressan the Needler | bat | bat | dusty pink |
| tirisfal | The Lost Soul | Lost Soul | banshee | banshee | lilac gown, blue-violet hair |
| tirisfal | Tormented Spectre | Tormented Spirit | banshee | banshee | white gown, blue-white hair |
| tirisfal | Sri'skalk | Sri'skulk | spiderlurker | spider | violet-black, a red mark |
| tirisfal | Bain | Bayne | worg | plaguehound | mauve, a blue mane |
| tirisfal | Blightskuller | Blightsculler | murloc | threshadon | yellow-brown |
| tirisfal | Bonechewar | Bonechewer | zombie | vulture | dusky violet |
| tirisfal | Fangorr | Fangor | bat | bat | brown-grey, pink wings |
| tirisfal | Farmer Sollidan | Farmer Solliden | crusader | footpad | blue dungarees, brown hair |
| tirisfal | Decrepit Harvestar | Decrepit Harvester | zombie | harvestgolem | rusty iron |
| tirisfal | Fellicent's Shadow | Fellicent's Shade | banshee | apparition | glowing cyan |
| tirisfal | Hibernas the Sleeper | Hibernus the Sleeper | plaguebear | plaguebear | mauve-brown, red sores |
| tirisfal | Nighthowls | Nighthowl | worg | worg | near black |
| tirisfal | Plagues | Plague | worg | plaguehound | bone and brown, a straw mane |
| tirisfal | The Condemned Ones | The Condemned One | minion | brute | bronze and white plate |
| plague | Foulmone | Foulmane | ghoul | ghoul | blue-black, spiked back |
| plague | Putridous | Putridius | abomination | abomination | grey-green hide, violet entrails |
| plague | Crimson Executioner | Scarlet Executioner | crusader | crusader | white tabard, red hood and mail |
| plague | Crimson High Clerist | Scarlet High Clerist | crusader | inquisitor | crimson robe, broad gold trim |
| plague | Crimson Interrogator | Scarlet Interrogator | crusader | inquisitor | white and red robe |
| plague | Crimson Judge | Scarlet Judge | crusader | crusader | red hood, orange-gold shoulders, white tabard |
| plague | Crimson Smith | Scarlet Smith | crusader | crusader | white tabard, dull red cloth, brown leather |
| plague | Large Vile Slyme | Large Vile Slime | ooze | ooze | red-brown slime, a bone spine |
| plague | Alitt | Alit | bat | owl | tan and gold |
| plague | Aphiss | Aphis | grub | rarebeetle | green |
| plague | Dreadwhispers | Dreadwhisper | banshee | voidwalker | pale grey shade |
| plague | Hamhides | Hamhide | plaguehound | boar | white-blue, a dark crest |
| plague | Herress | Heress | bat | vulture | yellow and black |
| plague | Lord Maldazzer | Lord Maldazzar | shadowmage | necromancer | black and dark red |
| plague | Manges | Mange | plaguebear | plaguebear | mauve-grey, red sores |
| plague | Mutilacks | Mutilax | spiderlurker | silithidwasp | violet-blue |
| plague | Parasitas | Parasitus | grub | borer | yellow, dark bands |
| plague | The Husks | The Husk | ghoul | bogbeast | dark green, red bark |
| plague | Wargh | Warg | wolf | worg | grey, a black mane |
| plague | Trakker | Tracker | wolf | raremastiff | dark brown mastiff |
| plague | Ironwebb | Ironweb | spiderlurker | rarebonespider | dark red-brown, thin |
| epl | Gosh the Unmoving | Gish the Unmoving | gargoyle | gargoyle | grey-black body, green wings |
| epl | Nerubian Overseeker | Nerubian Overseer | cryptfiend | cryptfiend | bone-grey body banded in magenta, green mandibles |
| epl | Warlord Thresh'jan | Warlord Thresh'jin | mossflayer | foresttroll | green-brown skin, green crest, orange armour |
| epl | Zul'Bron Warpbranch | Zul'Brin Warpbranch | mossflayer | mosscannibal | grey-green skin, a yellow-green robe |
| epl | Lord Darkscytha | Lord Darkscythe | minion | minion | pink-white bones |
| epl | Deathspeaker Selandre | Deathspeaker Selendre | necromancer | necromancer | dark blue robe, violet fire |
| epl | Foreman Jerrus | Foreman Jerris | zombie | zombie | red cloth, bone-white armour, bony arms |
| epl | Foreman Marcred | Foreman Marcrid | zombie | zombie | orange-red skin and cloth, a crown of spikes |
| epl | Baron Bloodbanes | Baron Bloodbane | necromancer | rivendere | violet and black plate |
| epl | Bleakhart | Bleakheart | plaguehound | plaguehound | cream, a dark red mane |
| epl | Brigitte Abbendas | Brigitte Abbendis | crusader | crusader | red and white tabard, gold trim |
| epl | Duke Ragereever | Duke Ragereaver | necromancer | rivendere | steel and blue |
| epl | Duggan Wildhammar | Duggan Wildhammer | crusader | ironguard | red hair, brown leathers |
| epl | Fene-mel | Fene-mal | plaguehound | vulture | white and black |
| epl | Hed'mush the Rotted | Hed'mush the Rotting | abomination | ogre | green skin |
| epl | Lynnia Abbendas | Lynnia Abbendis | crusader | plaguebrewer | red and white, white hair |
| epl | Quiricks | Quirix | plagueboar | rarebeetle | bone white, gold spots |
| epl | Snarck | Snark | plaguehound | hyena | red |
| epl | Snortt | Snort | plaguehound | worg | rust-brown |
| epl | Spiroculla | Spirocula | grub | borer | white, grey bands |
| epl | Varrah | Varah | plagueboar | boar | tan and grey, half gone |
| epl | Sporegon | Sporeggon | bat | sporebat | tan-green hood, orange belly, red bulbs |
| epl | Death-Hunter Hawkspeer | Death-Hunter Hawkspear | crusader | bloodelf | bone and gold armour, black hair |
| epl | Likke the Hunter | Likk the Hunter | plaguehound | rarebonespider | tan bone, green eyes |
| badlands | Barnebus | Barnabus | canyonwolf | canyonwolf | tan with a brown back |
| badlands | Broken Teeth | Broken Tooth | lioness | lioness | orange-tan |
| badlands | Rumblar | Rumbler | rockelemental | rockelemental | cream rock, orange light, blue and gold bands |
| badlands | Shadowforged Commander | Shadowforge Commander | ironguard | ironguard | steel and black plate, white beard |
| badlands | War Golum | War Golem | wargolem | wargolem | black stone, teal runes |
| badlands | Anathemas | Anathemus | rockelemental | giant | sandstone, teal moss |
| badlands | Barricaid | Barricade | rockelemental | wargolem | grey stone, silver runes |
| badlands | Blackshell the Impenetrible | Blackshell the Impenetrable | canyonwolf | scorpid | white and black |
| badlands | Serkutt | Serkett | canyonwolf | scorpid | grey-green, turquoise spots |
| badlands | Digmaster Shovelphlang | Digmaster Shovelphlange | trogg | goblin | green, black mail, brown trousers |
| badlands | Tabbz | Tabbs | lioness | lioness | cream and white |
| badlands | Zaricotle | Zaricotl | vulture | vulture | grey-blue, tan breast |
| badlands | Deathstryke | Deathstrike | canyonwolf | ravager | purple shell, red-brown claws |
| badlands | Kalix | Kalixx | canyonwolf | ravager | black-green body, red crest, olive claws |
| badlands | Needlefangs | Needlefang | lioness | ravager | bright green, gold claws |
| badlands | Vortikus | Vorticus | canyonwolf | warpstalker | dark brown, olive patches, red spines |
| badlands | Zormas | Zormus | lioness | warpstalker | near-black violet, olive patches |
| badlands | 7:TX | 7:XT | wargolem | rarerammachine | blue steel machine, tan plates |
| searinggorge | Faulty War Golum | Faulty War Golem | wargolem | wargolem | red stone, pink runes |
| searinggorge | Highlord Mastragonde | Highlord Mastrogonde | duskzealot | duskdoomsayer | dark plum robe, a green-tipped spear |
| searinggorge | Rekk'talac | Rekk'tilac | spiderlurker | spiderlurker | molten: orange fire, black cracks |
| searinggorge | Skald | Scald | golemling | golemling | yellow-orange fire, a black tail |
| searinggorge | Slave Master Blackhart | Slave Master Blackheart | ironguard | ironguard | black plate edged blood red, one white shoulder |
| searinggorge | Aviss | Avis | spiderlurker | velociraptor | blue-grey |
| searinggorge | Scorpox | Scorpoxx | sailback | scorpid | slate and bronze |
| searinggorge | Snipz | Snips | sailback | scorpid | dark brown, embers |
| searinggorge | Slavermaws | Slavermaw | sailback | trex | orange, dark bars |
| searinggorge | Smouldar | Smoldar | golemling | rockelemental | black rock, orange bands |
| searinggorge | Crystalbak | Crystalback | sailback | helboar | violet-blue hide, white spines |
| searinggorge | Rexus | Rexxus | golemling | raremastiff | tan mastiff, dark muzzle |
| searinggorge | Hogzila | Hogzilla | spiderlurker | rarewarboar | cream-white boar, black crest, red-marked plates |
| searinggorge | Shleipnar | Shleipnarr | golemling | rarefelsteed | black horse, burning hooves |
| peaks | Deathmawl | Deathmaw | worg | worg | brown-tan, a dark back |
| peaks | Gorgon'uch | Gorgon'och | ogre | ogremage | two heads, yellow-tan skin, blue cloth |
| peaks | Hahk'Zur | Hahk'Zor | ogre | rareogre | tan skin, black and white plate |
| peaks | Gruklosh | Gruklash | orc | orc | brown skin, blood-red armour |
| peaks | Malfunctioning Reever | Malfunctioning Reaver | wargolem | wargolem | bronze, lime runes |
| peaks | Thauras Balgarr | Thauris Balgarr | ironguard | ironguard | rust red plate, red beard |
| peaks | Catall | Catal | worg | vulture | orange-red and black |
| peaks | Chia | Chiaa | worg | windserpent | gold wings, black body |
| peaks | Favoured of Isizet | Favored of Isiset | worg | vulture | black and white |
| peaks | Jaxx the Rabbid | Jaxx the Rabid | worg | hyena | rust |
| peaks | Terrorsparks | Terrorspark | golemling | imp | orange-red |
| peaks | Volchann | Volchan | rockelemental | giant | black rock, embers |
| peaks | Hematas | Hematos | blackdrakonid | blackdrake | black, orange wings |
| peaks | Azelysk | Azelisk | scorpid | ravager | bright red, dark claws |
| peaks | Venomspines | Venomspine | scorpid | ravager | olive green |
| peaks | Ornatt | Ornat | worg | netherray | dark red shell, black fins |
| peaks | Sunwings | Sunwing | blackwhelp | dragonhawk | black-green all over |
| peaks | Magmagon | Magmagan | worg | corehound | black rock over molten orange, two heads, a burning back |
| swamp | Fongat | Fingat | murloc | murloc | bright green, a teal belly, red fins |
| swamp | Gilmorien | Gilmorian | murloc | murloc | pale olive skin, red fins |
| swamp | Lost One Chieftan | Lost One Chieftain | lostone | lostone | yellow-green skin, brown leathers |
| swamp | Lost One Crook | Lost One Cook | lostone | lostone | orange-yellow skin, green leathers |
| swamp | Molt Thorne | Molt Thorn | fencreeper | fencreeper | red-brown bark, a bright green mane |
| swamp | Captain Wyrmack | Captain Wyrmak | scalebane | scalebane | emerald scales, black armour |
| swamp | Dreamwatcher Forktung | Dreamwatcher Forktongue | wyrmkin | wyrmkin | bright lime scales, teal spots |
| swamp | Chupacabras | Chupacabros | fencreeper | velociraptor | green, black head |
| swamp | Ioniss | Ionis | panther | windserpent | olive-brown |
| swamp | Jadde | Jade | dragonspawn | drake | dark green |
| swamp | Kasch | Kash | panther | tiger | bright green, dark bars |
| swamp | Orlix the Swamplords | Orlix the Swamplord | faerie | silithidwasp | magenta-violet |
| swamp | Seawings | Seawing | crab | strider | black-green |
| swamp | Shimmerscales | Shimmerscale | murloc | serpent | yellow belly, blue and red frill |
| swamp | Yukikoh | Yukiko | panther | windserpent | black-green, pale belly |
| swamp | Gibb the Banana Hoarder | Gib the Banana-Hoarder | panther | raremonkey | dark olive monkey in a red fez |
| blastedlands | Clakk the Reaver | Clack the Reaver | scorpid | scorpid | violet and black shell, red spots |
| blastedlands | Deatheyes | Deatheye | basilisk | basilisk | black hide, blue crest, teal claws |
| blastedlands | Gruntar | Grunter | boar | boar | golden tan, black patches and bristles |
| blastedlands | Magronas the Unyielding | Magronos the Unyielding | ogre | rareogre | violet-white skin, black and white plate |
| blastedlands | Mojjo the Twisted | Mojo the Twisted | ogre | ogremage | two heads, brick-red skin, blue cloth |
| blastedlands | Ravager | Ravage | hyena | hyena | violet-blue and black |
| blastedlands | Spiteflyer | Spiteflayer | vulture | vulture | golden brown, orange wingtips |
| blastedlands | Akubar the Seeker | Akubar the Seer | ogre | lostone | grey-brown skin |
| blastedlands | Blackleaves | Blackleaf | felhound | treantcaster | grey bark, fel green leaves |
| blastedlands | Cassia the Slitherking's Bride | Cassia the Slitherqueen | basilisk | nagacaster | rose skin, violet hair, red tail |
| blastedlands | Dreadscornn | Dreadscorn | ogre | orc | green skin, dark red plate |
| blastedlands | Mordak Nightbinder | Mordak Nightbender | pactwarlock | orccaster | grey-green skin, brown and violet robe |
| blastedlands | Teremas the Devourer | Teremus the Devourer | vulture | blackdrake | black, burnt orange wings |
| blastedlands | Narixus the Doombringer | Narixxus the Doombringer | dreadlord | eredar | red skin, hooves, steel and violet plate |
| jungle | Glugglu | Gluggl | murloc | murloc | grey-lilac skin, red fins |
| jungle | High Priestess Hai'watta | High Priestess Hai'watna | troll | trollhexer | blue skin, a violet and white robe |
| jungle | Mogh the Undead | Mogh the Dead | troll | trollhexer | pale teal skin, a black robe |
| jungle | Kurmokh | Kurmokk | gorilla | gorilla | red-brown back, blue-grey face and arms |
| jungle | Tsul'Kala | Tsul'Kalu | gorilla | gorilla | bright blue all over |
| jungle | Lord Sakrassis | Lord Sakrasis | naga | naga | teal, violet and blue fins |
| jungle | Mosh'Ogg Cleaver | Mosh'Ogg Butcher | ogre | ogre | yellow-tan skin, a bloodied white loincloth, blue tattoo |
| jungle | Rolock | Roloch | ogre | rareogre | orange-tan skin, steel and leather plate |
| jungle | Scalebelly | Scale Belly | basilisk | basilisk | teal-blue hide, violet crest and spots |
| jungle | Verifanix | Verifonix | goblin | goblin | bright green skin, a yellow vest |
| jungle | Enigma Warden | Enigma Ward | tiger | wargolem | grey stone, violet glow |
| jungle | Mahambah | Mahamba | crocolisk | crocolisk | dark blue-grey |
| jungle | Pogeyann | Pogeyan | tiger | lion | tan, a brown mane |
| teldrassil | Agall | Agal | furbolg | furbolg | bright orange, blue ears |
| teldrassil | Grimmew | Grimmaw | furbolg | furbolg | black fur, brown face, teal cloth |
| teldrassil | Urusan | Uruson | furbolg | furbolg | blue-grey fur, tan paws |
| teldrassil | Duskstalkar | Duskstalker | frostsaber | frostsaber | white, spotted black |
| teldrassil | Fury Sheldra | Fury Shelda | harpy | harpy | white wings and hair, red legs |
| teldrassil | Threggal | Threggil | imp | imp | bright orange, white cloth |
| teldrassil | Blackmoss the Foetid | Blackmoss the Fetid | treant | bogbeast | dark blue bark, teal moss |
| darkshore | Carnivus the Breaker | Carnivous the Breaker | furbolg | furbolg | black fur, tan face and paws, green cloth |
| darkshore | Flagglemark the Cruel | Flagglemurk the Cruel | murloc | murloc | bright blue skin, yellow fins |
| darkshore | Lady Vaspira | Lady Vespira | naga | nagacaster | green fins, a violet body |
| darkshore | Lord Sinslyer | Lord Sinslayer | naga | naga | dark teal, blue fins |
| darkshore | Licillan | Licillin | imp | imp | bright blue |
| darkshore | Shadowclow | Shadowclaw | frostsaber | frostsaber | deep navy, darker stripes |
| darkshore | Strider Clutchmatron | Strider Clutchmother | strider | strider | teal body, orange throat |
| darkshore | Firecaller Radisson | Firecaller Radison | duskdoomsayer | duskdoomsayer | dull red robe and hood |
| darkshore | Lady Moongazers | Lady Moongazer | naga | nightelf | dark cloak, silver mail |
| moonwood | Eck'alum | Eck'alom | waterelemental | waterelemental | violet-blue water, gold bracers |
| moonwood | Lady Vespea | Lady Vespia | naga | nagacaster | cream-orange body, violet hair fins |
| moonwood | Mist Howlar | Mist Howler | wolf | wolf | white, a grey mane |
| moonwood | Mugglefins | Mugglefin | murloc | murloc | cream white skin, red fins |
| moonwood | Oakpaws | Oakpaw | furbolg | furbolg | black fur, tan face, green cloth |
| moonwood | Rorgash Jowl | Rorgish Jowl | furbolg | furbolg | lime green, teal ears |
| moonwood | Prince Rase | Prince Raze | satyr | satyr | white skin, magenta fur |
| moonwood | Terrowolf Packlord | Terrowulf Packlord | worgen | worgen | pale grey fur, black mane, gold armour |
| moonwood | Ursal'lok | Ursol'lok | plaguebear | bear | blue-black, a tan muzzle |
| moonwood | Akkrilas | Akkrilus | felguard | azrethok | black and orange, gold plate, green fire |
| moonwood | Apothecary Falthas | Apothecary Falthis | goblin | plaguebrewer | black robe, bone-white skin |
| moonwood | Branch Snappar | Branch Snapper | treant | bogbeast | black-green, dark bark |
| moonwood | Darkslayer Mordenthul | Darkslayer Mordenthal | worgen | deathstalker | violet and black, grey skin |
| canyons | Pridewing Patriark | Pridewing Patriarch | wyvern | wyvern | grey-white fur, maroon mane and wings |
| canyons | Sorrow Wings | Sorrow Wing | wyvern | wyvern | white fur, black mane, violet wings |
| canyons | Sister Rivan | Sister Riven | harpy | harpy | sea-green wings and feathers, tan skin |
| canyons | Arraye | Arae | wyvern | vulture | slate blue and black |
| canyons | Brother Ravenoaks | Brother Ravenoak | stag | nightelfdruid | blue hair, dark blue leathers |
| canyons | Dustflight the Coward | Dustflight the Cowardly | thunderlizard | strider | violet and black |
| canyons | Feraz | Feras | panther | lioness | yellow, black spots |
| canyons | Foreman Riggar | Foreman Rigger | goblin | woodbandit | orange waistcoat, brown trousers |
| canyons | Goldenbacks | Goldenback | kobold | gorilla | white fur, orange face |
| canyons | Khep-Reh | Khep-Re | basilisk | rarebeetle | purple-brown, blue plates |
| canyons | Nal'tazar | Nal'taszar | harpy | faerie | teal, violet and red wings |
| canyons | Quahl | Quall | stag | owl | ice blue |
| canyons | Sentinel Amarasson | Sentinel Amarassan | satyr | nightelf | violet and silver mail |
| canyons | Sparkwings | Sparkwing | wyvern | windserpent | blue |
| canyons | Taskmaster Whipfangs | Taskmaster Whipfang | trogg | gnollbrute | orange fur, blue-grey trousers |
| canyons | Tenock | Tenok | basilisk | velociraptor | violet and blue |
| canyons | Vengeful Ancients | Vengeful Ancient | stag | treant | orange bark, yellow leaves |
| canyons | Voluxx | Volux | wyvern | silithidwasp | deep blue |
| canyons | Iris the Widow | Iriss the Widow | spiderlurker | rarebonespider | pale pink-brown bone, orange eyes |
| barrens | Brokespeer | Brokespear | centaur | centaur | black horse, dark brown skin and leathers |
| barrens | Rocklence | Rocklance | centaur | centaur | black horse, tan skin, a huge blade |
| barrens | Stoneharm | Stonearm | centaur | centaur | dark horse, red-orange skin, red armour |
| barrens | Swiftmain | Swiftmane | zhevra | zhevra | black and white |
| barrens | Elder Mystic Razorsnot | Elder Mystic Razorsnout | quilboar | earthcaller | dark grey, black quills, teal and black robe |
| barrens | Geopriest Gukk'rak | Geopriest Gukk'rok | quilboar | earthcaller | dark grey, black quills, black and gold robe |
| barrens | Hagg Taurenbain | Hagg Taurenbane | quilboar | quilboar | blue-grey hide, black quills, blue trousers |
| barrens | Swinehart Spearhide | Swinegart Spearhide | quilboar | quilboar | mauve-grey hide, black quills |
| barrens | Engineer Whirligig | Engineer Whirleygig | goblin | goblin | yellow-brown clothes, a yellow helm, olive skin |
| barrens | Humarr the Pridelord | Humar the Pridelord | lioness | lion | black, white paws |
| barrens | Silithid Harvestar | Silithid Harvester | silithid | silithid | olive shell, teal bands |
| barrens | Sister Wrathtalon | Sister Rathtalon | harpy | harpy | sea-green feathers and legs, pale skin |
| barrens | Snart the Heckler | Snort the Heckler | hyena | rarehyena | wine pink, a black mane |
| barrens | Tekk the Leaper | Takk the Leaper | raptor | raptor | slate blue-grey, dark legs |
| barrens | Thunderstump | Thunderstomp | thunderlizard | thunderlizard | red-brown hide, dark plates |
| barrens | Ambassador Bloodrege | Ambassador Bloodrage | goblin | plaguebrewer | dark red robe, pale skin |
| barrens | Azzare the Skyblade | Azzere the Skyblade | raptor | windserpent | grey-brown, rust feathers |
| barrens | Boan | Boahn | harpy | nightelfdruid | teal hair, indigo robes |
| barrens | Brontas | Brontus | thunderlizard | kodo | grey and pink |
| barrens | Captain Gerog Hammertoe | Captain Gerogg Hammertoe | quilboar | ironguard | brown and gold leathers |
| barrens | Digger Flameforged | Digger Flameforge | quilboar | ironguard | tan trousers, red beard |
| barrens | Heggin Stonewhiskers | Heggin Stonewhisker | quilboar | ironguard | bronze, green trim, grey beard |
| barrens | Malgin Barleybrow | Malgin Barleybrew | quilboar | ironguard | brown leathers, dark beard |
| barrens | Dishuu | Dishu | lioness | lioness | yellow, black spots |
| barrens | Foreman Grilles | Foreman Grills | goblin | woodbandit | orange waistcoat, brown trousers |
| barrens | Rathorean | Rathorian | succubus | felguard | purple-brown plate, gold horns |
| barrens | Sludge Anomaley | Sludge Anomaly | hyena | ooze | dark teal |
| barrens | Gesharahen | Gesharahan | crocolisk | hydra | pale green-white, purple fins and mouths |
| barrens | Trigor the Lasher | Trigore the Lasher | turtle | hydra | crimson, tan belly |
| durotar | Captain Flattusk | Captain Flat Tusk | quilboar | quilboar | red-brown hide, blue armour, white tusks |
| durotar | Geolord Mottles | Geolord Mottle | quilboar | earthcaller | violet-grey, black quills, dark robe |
| durotar | Death Flyer | Death Flayer | scorpid | scorpid | black shell, bone tips |
| durotar | Dustwind Eggtenda | Dustwind Eggtender | harpy | harpy | black feathers, tan skin |
| durotar | Felweaver Skornn | Felweaver Scornn | quilboar | orccaster | olive skin, dark brown robe |
| durotar | Sergeant Curtiss | Sergeant Curtis | pactwarlock | footpad | white and blue tabard |
| durotar | Shal'mah | Shal'ma | imp | tiger | black, dark brown bars |
| durotar | Warlord Kolkaniss | Warlord Kolkanis | centaur | centaurbrute | dark coat, red skin |
| mulgore | Ghost Howler | Ghost Howl | canyonwolf | canyonwolf | blue-white |
| mulgore | Mazzranacho | Mazzranache | strider | strider | flamingo pink, a black head and legs |
| mulgore | Sister Hatelosh | Sister Hatelash | harpy | harpy | navy-black wings, white skin |
| mulgore | Snagglespeer | Snagglespear | gnoll | gnollbrute | orange with dark spots, steel shoulders |
| mulgore | The Roke | The Rake | lioness | lion | gold, a brown mane |
| mulgore | "Pokey" Thornmantles | "Pokey" Thornmantle | quilboar | quilboar | white hide, blue trousers |
| mulgore | Arra'chia | Arra'chea | kodo | kodo | dark brown-grey |
| mulgore | Doomsayer Wiserunnar | Doomsayer Wiserunner | goblin | taurencaster | grey-blue fur, red skirt |
| mulgore | Enforcer Emilgunds | Enforcer Emilgund | goblin | ogre | tan, blue bands |
| mulgore | Snarlsnoot | Snarlsnout | gnoll | gnollbrute | white and blue, bronze plate |
| mulgore | Stormherald Uktah | Stormherald Ukta | centaur | centaurcaster | black coat, blonde hair, violet |
| mulgore | Thornstarter Igleggs | Thornstarter Igleg | quilboar | earthcaller | dark violet robe, brown quills |
| thousandneedles | Achellias the Banished | Achellios the Banished | centaur | centaur | brown horse, white skin and mane, blue belt |
| thousandneedles | Gibblesnick | Gibblesnik | kobold | kobold | pink snout and arms, yellow pack, orange fur |
| thousandneedles | Harb Foulmountane | Harb Foulmountain | tauren | tauren | white arms, brown-black face, brown leathers |
| thousandneedles | Heartrazer | Heartrazor | wyvern | wyvern | pale grey-green fur, crimson mane, maroon wings |
| thousandneedles | Ironeyes the Invincible | Ironeye the Invincible | basilisk | basilisk | black hide with yellow spots, teal claws |
| thousandneedles | Vile Stinger | Vile Sting | scorpid | scorpid | white shell, turquoise spots |
| thousandneedles | Barnacle Jimm | Barnacle Jim | turtle | crab | dark slate-brown |
| thousandneedles | Cynn | Cyn | wyvern | silithidwasp | teal and brown, red wing spots |
| thousandneedles | Kaxxx | Kaxx | silithid | silithidreaver | yellow-green, black spots |
| thousandneedles | Krkk'kxx | Krkk'kx | silithid | silithidreaver | tan-pink, black spots |
| thousandneedles | Nyajj | Nyaj | silithid | silithidreaver | cyan, black spots |
| thousandneedles | Rrack | Rrakk | harpy | bat | brown, crimson wings |
| thousandneedles | Skyshadows | Skyshadow | windserpent | windserpent | gold wings, dark body |
| thousandneedles | The Barbed Horrors | The Barbed Horror | scorpid | scorpid | black, orange runes |
| thousandneedles | Venomclaws | Venomclaw | scorpid | scorpid | turquoise, black spots |
| thousandneedles | Strixx the Barbed | Strix the Barbed | silithid | ravager | dark crimson and violet |
| desolace | Accursed Slytherblade | Accursed Slitherblade | naga | naga | moss green, yellow-green fins |
| desolace | Cursed Centaurion | Cursed Centaur | centaur | centaur | black-green horse, olive skin |
| desolace | Hissparak | Hissperak | basilisk | basilisk | dark green hide, yellow spots, teal legs |
| desolace | Prince Kellan | Prince Kellen | satyr | satyr | sea-green skin, golden brown fur |
| desolace | Gigglar | Giggler | zombie | hyena | white, a dark crest |
| desolace | Kasskk | Kaskk | satyr | felguard | blue-grey skin, red and black plate |
| forest | Antilos the Soarer | Antilus the Soarer | hippogryph | hippogryph | ice white, teal feet |
| forest | Bloodroor the Stalker | Bloodroar the Stalker | yeti | yeti | black fur, dark skin, black horns |
| forest | Old Grizzlegit | Old Grizzlegut | bear | bear | dark brown-black |
| forest | Qirat | Qirot | silithid | silithidwasp | grey body, pale spotted wings |
| forest | Snarlar | Snarler | wolf | wolf | charcoal |
| forest | Arash-ethiss | Arash-ethis | gorilla | windserpent | pale green and cream |
| forest | Diamond Heads | Diamond Head | seagiant | makrura | blue-violet, pink claws |
| forest | Gnarl Leafbrothers | Gnarl Leafbrother | wolf | treant | teal-green bark |
| forest | Lady Szalla | Lady Szallah | seagiant | nagacaster | bright green, yellow crest |
| forest | Lorthaliam | Lorthalium | tauren | hippogryph | violet-white light |
| forest | Mordei the Earthrendar | Mordei the Earthrender | harpy | satyrcaster | pale grey skin, violet fur |
| forest | Mushgogg | Mushgog | ogre | bogbeast | cream bark, olive moss |
| forest | Prince Lakmah | Prince Lakma | hippogryph | chimaera | sea green, dark head |
| forest | The Razzah | The Razza | yeti | chimaera | lime green |
| dustwallow | Burgle Eyes | Burgle Eye | murloc | murloc | sky blue skin, yellow fins |
| dustwallow | Darkmist Weaver | Darkmist Widow | spiderlurker | spider | black, a great red mark |
| dustwallow | Darter | Dart | raptor | raptor | bright orange, teal stripes |
| dustwallow | Lord Anglar | Lord Angler | makrura | makrura | teal shell, a cream belly |
| dustwallow | The Rott | The Rot | ooze | ooze | glowing turquoise, a gold skull |
| dustwallow | Brimgorre | Brimgore | blackwhelp | blackdrake | black, orange bands and wings |
| dustwallow | Anithe | Anith | crocolisk | windserpent | grey and red, orange crest |
| dustwallow | Blinkeye the Rattlar | Blinkeye the Rattler | crocolisk | serpent | cream belly, orange frill, teal back |
| dustwallow | Drogath the Roamer | Drogoth the Roamer | turtle | bogbeast | bright green moss, dark trunk |
| dustwallow | Hayock | Hayoc | raptor | windserpent | tan feathers, brown body |
| dustwallow | Hugeclaws | Hugeclaw | murloc | crab | brown-green |
| dustwallow | Nychas | Nychus | raptor | velociraptor | green and tan |
| dustwallow | Oozeworms | Oozeworm | threshadon | borer | orange, black bands |
| dustwallow | Roth-Salem | Roth-Salam | raptor | rarebeetle | orange-brown |
| dustwallow | Teromack | Teromak | turtle | silithidwasp | purple-black, orange wings |
| dustwallow | Ripscales | Ripscale | crocolisk | crocolisk | murky tan and olive |
| dustwallow | Scintilex | Scintillex | spiderlurker | rareshalespider | blue-violet rock, red crystals |
| dustwallow | Paralis | Paraliss | spiderlurker | rarebonespider | orange-brown bone |
| dustwallow | Scruffs | Scruff | raptor | rarewarboar | dark brown, tan plates with teal marks |
| dustwallow | Herronis | Heronis | turtle | rareeagle | pale cream, brown-tipped |
| desert | Cyclock the Mad | Cyclok the Mad | ogre | ogremage | two heads, blue-grey skin, red clothes |
| desert | Omgorn the Last | Omgorn the Lost | ogre | rareogre | pale tan skin, brown and steel plate |
| desert | Haarka the Ravenos | Haarka the Ravenous | silithid | silithidreaver | black, turquoise bands |
| desert | Jin'Zalleh the Sandbringer | Jin'Zallah the Sandbringer | sandtroll | sandtrollhexer | grey-brown skin, olive and gold robe, red crest |
| desert | Warleader Krazzilek | Warleader Krazzilak | sandtroll | sandtroll | grey skin, orange crest, brown leathers |
| desert | Murderous Blusterpaw | Murderous Blisterpaw | hyena | hyena | tan, a red-brown spotted back, dark legs |
| desert | Andre Firebeards | Andre Firebeard | buccaneer | buccaneer | purple shirt, blue trousers, red beard |
| desert | Aquementas the Unchain'd | Aquementas the Unchained | turtle | waterelemental | pale turquoise |
| desert | Emberwings | Emberwing | ogre | vulture | black and orange |
| desert | Fronkle the Disturbd | Fronkle the Disturbed | buccaneer | goblin | green, pale blue shirt |
| desert | Kreg Keelhaul | Kregg Keelhaul | buccaneer | goblin | yellow-green, blue waistcoat |
| desert | Occulas the Corrupted | Occulus the Corrupted | pterrordax | blackdrake | black, dark blue wings |
| desert | Scorpitarr | Scorpitar | scorpid | scorpid | dark red and cream |
| desert | Slaverjaws | Slaverjaw | hyena | hyena | dark red, black crest |
| desert | Twisted Reflection of Narane | Twisted Reflection of Narain | sandtroll | gnome | violet shadow |
| desert | Harakis the Infestor | Harakiss the Infestor | silithidreaver | silithidcolossus | bright blue, teal belly, violet scythes |
| crater | Clutchmother Zivas | Clutchmother Zavas | silithid | silithidreaver | black, yellow bands |
| crater | Ravasaur Matriark | Ravasaur Matriarch | velociraptor | velociraptor | bright green, red-brown marks |
| crater | Uhk'lock | Uhk'loc | gorilla | gorilla | pale jade green |
| crater | Gruffe | Gruff | thunderlizard | thunderlizard | mossy green, brown plates |
| crater | King Moshe | King Mosh | trex | trex | brown-orange and tan |
| silithus | Gretheir | Gretheer | spiderlurker | spiderlurker | thick bone-grey legs and body |
| silithus | Grubthur | Grubthor | borer | borer | orange, banded black |
| silithus | Huricanien | Huricanian | airelemental | airelemental | dark violet wind, brown bracers |
| silithus | Krellock | Krellack | scorpid | scorpid | black shell, orange-red spots |
| silithus | Lapruss | Lapress | silithid | silithidreaver | magenta and black |
| silithus | Rex Ashal | Rex Ashil | silithid | silithidwasp | violet body, pale teal wings |
| silithus | Zorah | Zora | silithid | silithidwasp | red-orange body, jade wings |
| silithus | Twilight Lord Everan | Twilight Lord Everun | duskdoomsayer | duskdoomsayer | black robe, violet and silver trim |
| silithus | Ffexk the Dunestalkar | Ffexk the Dunestalker | silithid | silithidwasp | brown-black |
| silithus | Ogmott the Mad | Ogmot the Mad | duskzealot | ogre | dark mauve skin, brown leathers |
| silithus | Toxxx | Toxx | scorpid | scorpid | dark green, blue claws |
| silithus | Karapaxx | Karapax | silithid | ravager | purple body, orange-tan shell and claws |
| silithus | Qu'rick | Qu'rik | silithidreaver | silithidcolossus | dark red, rust |
| silithus | Settis | Setis | duskzealot | anubisath | black jackal, white headcloth, gold |
| silithus | Acronis | Acroniss | airelemental | manawyrm | magenta and crimson |
| cove | Gatekeeper Rageroor | Gatekeeper Rageroar | furbolg | furbolg | black fur, tan face, green cloth |
| cove | General Fangferrar | General Fangferror | naga | naga | blue body, violet fins, red mouth |
| cove | Lady Sessopira | Lady Sesspira | naga | nagacaster | crimson body, violet hair fins |
| cove | Master Feardread | Master Feardred | satyr | satyr | violet-blue skin, magenta fur |
| cove | Monnas the Elder | Monnos the Elder | giant | giant | dark grey rock, green moss, a white beard |
| cove | Scalebeared | Scalebeard | turtle | turtle | bright blue hide, green shell, teal rim |
| cove | Antilas | Antilos | stag | hippogryph | lilac-white, blue legs |
| cove | The Evalchar | The Evalcharr | giant | chimaera | yellow, pale membranes |
| cove | Varo'than's Ghost | Varo'then's Ghost | banshee | apparition | ice blue |
| cove | Magister Hawkehelm | Magister Hawkhelm | satyrcaster | bloodelfcaster | red and black robe, red hair |
| cove | N.U.T.S. | N.U.T.Z. | thunderlizard | rareclocksquirrel | clockwork squirrel in white steel, red and gold |
| felwood | Alshir Banebreath | Alshirr Banebreath | satyr | satyrcaster | green skin, golden brown fur |
| felwood | Death Howler | Death Howl | wolf | wolf | pure white |
| felwood | Dessecas | Dessecus | bogbeast | bogbeast | crimson body, black mane |
| felwood | Immolatas | Immolatus | infernal | infernal | olive-green rock, yellow-green fire |
| felwood | Mongriss | Mongress | bear | bear | golden |
| felwood | Olm the Wiser | Olm the Wise | owl | owl | pale spectral green |
| felwood | Ragepaws | Ragepaw | deadfurbolg | deadfurbolg | black and tan, teal cloth |
| felwood | The Ongur | The Ongar | ooze | ooze | grey-green slime |
| felwood | Cidah | Cida | deadfurbolg | silithidwasp | lime, red spots |
| felwood | Dilenna | Dilennaa | bogbeast | borer | green |
| felwood | Duskcoats | Duskcoat | stag | tiger | grey-green, pale stripes |
| felwood | Fidoniss | Fidonis | wolf | plaguehound | pale green, a tan mane |
| felwood | Grimrott | Grimrot | bear | plaguebear | sickly green |
| felwood | Grovepaws | Grovepaw | wolf | worg | olive and cream |
| felwood | Needles | Needle | ooze | spider | black, red spines |
| felwood | Spinecrawler | Spinecrawl | satyr | ravager | dark olive green |
| felwood | Gezzan | Gezan | wolf | warpstalker | brown-orange, yellow-green patches, red spines |
| felwood | Blackbogg the Fang | Blackbog the Fang | felhound | netherray | red shell, black fins |
| felwood | Thickett | Thicket | owl | moth | bright green wings, blue and pink body |
| snow | Grizzle Snowpaws | Grizzle Snowpaw | furbolg | furbolg | white fur, pink face and paws, red cloth |
| snow | Kashock the Reaver | Kashoch the Reaver | giant | giant | ice-blue rock, snow for moss |
| snow | Lady Hedarine | Lady Hederine | succubus | succubus | crimson wings and leathers, tan skin |
| snow | Mezzar the Howler | Mezzir the Howler | yeti | yeti | mauve-brown fur, red-brown horns |
| snow | Rak'shira | Rak'shiri | frostsaber | frostsaber | ice blue, navy stripes |
| snow | General Colbatan | General Colbatann | scalebane | scalebane | blue scales, bronze and white plate |
| snow | Arcanas | Arcanus | frostsaber | plaguehound | dark blue, glowing cyan |
| snow | Azurus | Azurous | wyrmkin | drake | blue, pink-tan wings |
| snow | Bornack the Gorer | Bornak the Gorer | yeti | rhino | dark violet-grey wool |
| snow | Bruisar | Bruiser | yeti | rhino | grey-violet, dark legs |
| snow | Gal'dorack | Gal'dorak | yeti | rhino | pale pink-white |
| snow | Iceclaws | Iceclaw | frostsaber | lioness | blue back, pale pink belly |
| snow | Norississ | Norissis | chimaera | chimaera | purple, dark blue heads |
| snow | Ronack | Ronak | chimaera | chimaera | white and blue |
| snow | Quetzel | Quetzl | frostsaber | windserpent | teal and red |
| snow | Sian-Rotem | Sian-Rotam | frostsaber | lion | white, a black mane |
| snow | The Deep Tunnelar | The Deep Tunneler | yeti | jormungar | sea green, grey belly |
| snow | Mannas | Manas | whelp | dragonhawk | pale slate blue |
| razorfenkraul | Blind Haunter | Blind Hunter | bat | bat | grey-white, pink inside the wings |
| razorfenkraul | Earthcaller Halmgur | Earthcaller Halmgar | earthcaller | earthcaller | grey-violet, pale quills, royal blue robe |
| razorfenkraul | Razorfen Spearhyde | Razorfen Spearhide | quilboar | quilboar | dark blue-grey hide, maroon leathers |
| razorfendowns | Ragglesnort | Ragglesnout | quilboar | quilboar | dark slate hide, crimson leathers |
| scarletgraveyard | Fallen Champien | Fallen Champion | minion | brute | crimson plate and cloth |
| scarletgraveyard | Ironspire | Ironspine | minion | brute | dark steel plate, horned helm, brown fur |
| zulfarak | Zarillis | Zerillis | sandtroll | sandtroll | dark grey-green skin, black armour |
| zulfarak | Sandarr Dunereever | Sandarr Dunereaver | sandtrollhexer | sandtrollhexer | tan-brown skin, rust-red plate, an orange crest |
| blackrockdepths | Panzer the Invincible | Panzor the Invincible | wargolem | wargolem | tan-bronze, runes unlit |
| blackrockdepths | Warder Stilgus | Warder Stilgiss | ironguard | firebinder | navy and gold robe, a white beard |
| lowerblackrock | Spirestone Battle Laird | Spirestone Battle Lord | ogre | rareogre | tan-white skin, black and steel plate |
| lowerblackrock | Spirestone Butchar | Spirestone Butcher | ogre | rareogre | grey-brown skin, dark steel plate |
| lowerblackrock | Spirestone Lord Magnus | Spirestone Lord Magus | ogre | ogremage | two heads, yellow-tan skin, blue bracers and cloth |
| lowerblackrock | Ghok Bashgood | Ghok Bashguud | orc | orc | dark brown skin, bright red plate |
| lowerblackrock | Bannok Grimmaxe | Bannok Grimaxe | orc | orc | grey skin, great red shoulders |
| lowerblackrock | Crystal Fangs | Crystal Fang | spider | spider | thin legs, blue-violet all over |
| upperblackrock | Jed Runewatchar | Jed Runewatcher | orc | orc | grey-white skin, dark violet clothes |
| stratholmeliving | Skoul | Skul | skelmage | skelmage | dark bones, steel shoulders, a crimson-violet robe |
| stratholmedead | Stonespire | Stonespine | gargoyle | gargoyle | dark red-brown, brown wings |
| howlingfjord | Vigdas the War Maiden | Vigdis the War Maiden | vrykul | vrykulmaiden | brown and bronze leathers |
| borean | Icehorne | Icehorn | rhino | rhino | pale grey-brown wool, blue frost on the legs |
| dragonblight | Crimson Highlord Daion | Scarlet Highlord Daion | crusader | crusader | bright red plate, a pale hood |
| dragonblight | Tukemoth | Tukemuth | mammoth | mammoth | grey wool, great ivory tusks |
| grizzly | Arcturus | Arcturis | bear | bear | a pale blue-green spirit |
| zuldrak | Gondrea | Gondria | frostsaber | frostsaber | a violet spirit, striped |
| zuldrak | Terror Spanner | Terror Spinner | spiderlurker | spider | thin legs, dark brown |
| sholazar | Loque'nahek | Loque'nahak | frostsaber | frostsaber | tan and cream, dark swirls, blue light |
| stormpeaks | Skohl | Skoll | wolf | wolf | electric blue, a dark mane, glowing |
| icecrown | Hildona Deathstealer | Hildana Deathstealer | valkyr | valkyr | spectral teal |
| icecrown | High Thane Jorfas | High Thane Jorfus | vrykul | vrykul | dark blue plate, horned helm |
| icecrown | Putridas the Ancient | Putridus the Ancient | vargul | vargul | teal-green rotten skin, dark furs |
| blackfathom | Lorgas Jett | Lorgus Jett | duskdoomsayer | duskdoomsayer | midnight blue robe |
