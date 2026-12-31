# The Hunter's pets

A Hunter's pet looks like the beast she slew and tamed, from any of WoW's 32 families (built 2026-12-30; Steve's ask was the core models and what's still missing beside WoW). The rules and numbers: `docs/mechanics.md`, The Hunter's pet.

**Where it all is.** The families and their traits: `PET_FAMILIES` and `PetTrait` (`src/engine/tuning.ts`), done by `bite` and `bitten` (`sim.ts`). The beasts: `BEASTS` in `src/engine/petLooks.ts`, a row each. How one's drawn: `petDrawn` (`src/ui/view.ts`). Their pictures: `public/pets/looks/`, by `python3 scripts/companion_icons.py pets [id ...]`; a family's own icon: `PETS` in `scripts/icons/extras.py`.

**Adding a beast.** `src/ui/petLooks.test.ts` holds every mob, rare elite and villain of ours to WoW's own list of what can be tamed (`scripts/pets/tameable.txt`, made by `scripts/pets/census.py` from the 3.3.5 tables, 1,092 names). A mob in a new body or coat, a new rare or villain: give it its row in `BEASTS` and take its picture. A beast drawn as one of these that WoW doesn't let her tame goes in `UNTAMED`, by name. When a new coat takes a place from an old one, the test says if the old one stands nowhere any more.

**How one's unlocked.** A coat by slaying any mob drawn in it (`stats.beasts`), a rare elite, villain or boss by slaying them. Before each was counted, kills were by kind alone: those unlock the kind's plainest.

## The families

`*` exotic: Beast Mastery's in WoW, whose last talent comes at 60, so here from level 60.

| Family | WoW's ability | Its trait | Beasts | Which |
|---|---|---|---|---|
| Wolf | Furious Howl | Keeps up with you anywhere | 21 | Gray Forest Wolf, Prairie Wolf, Mottled Worg, Rabid Warhound, Young Black Ravager, Starving Dire Wolf, Rabid Longtooth, Bloodmaul Dire Wolf, Timber, Lupos, Gorefang, Barnabus, Old Cliff Jumper, Mist Howler, Snarler, Deathmaw, Death Howl, Ironjaw, Rema, Varg, Bjomolf |
| Bear | Swipe | More health. Draws every enemy near its bite | 15 | Young Forest Bear, Angerclaw Bear, Grizzled Brown Bear, Icepaw Bear, Bjarn, Mangeclaw, Old Vicejaw, Big Samras, Deathclaw, Ursol'lok, Old Grizzlegut, Mongress, Ursius, Hozzer, Ol' Sooty |
| Cat | Rake | Bites harder | 27 | Zulian Tiger, Shadow Panther, Frostsaber, Infected Nightstalker Runt, Mountain Lion, Ridge Stalker Patriarch, Springpaw Stalker, Ghostclaw Lynx, Crag Stalker, Grovestalker Lynx, Dreadsaber, Duskstalker, Shadowclaw, The Rake, Dishu, Echeyakee, Humar the Pridelord, Araga, Broken Tooth, Bhag'thera, Sin'Dall, Sian-Rotam, Shy-Rotam, Rak'shiri, Shango, Pitch, King Bangalash |
| Boar | Gore | Its first bite stuns | 4 | Stonetusk Boar, Princess, Bellygrub, Grunter |
| Raptor | Savage Rend | Its bites bleed | 13 | Bloodfen Raptor, Razzashi Raptor, Gundrak Raptor, Bladespire Raptor, Drakkari Gutripper, Takk the Leaper, Ishamuhale, Sarltooth, Razormaw Matriarch, Dart, Tethis, Lar'korwi Mate, Lar'korwi |
| Spider | Web | Its bites slow | 38 | Venom Web Spider, Forest Spider, Forest Lurker, Greater Lava Spider, Webwood Spider, Plains Creeper, Greater Tarantula, Cliff Lurker, Venom Stalker, Venom Mist Lurker, Dreadfang Lurker, Myst Spinner, Darkweb Recluse, Mist Creeper, Carrion Lurker, Razzashi Venombrood, Cavern Crawler, Plague Lurker, Leech Stalker, Darkmist Spider, Glassweb Spider, Trapdoor Crawler, Coldmist Widow, Lady Sathrah, Mother Fang, Sri'skulk, Zarakh, Naraxis, Chatter, Shanda the Spinner, Leech Widow, Creepthess, Darkmist Widow, Rekk'tilac, Shadra, Gretheer, Terror Spinner, Besseleth |
| Crab | Pin | Takes less damage | 2 | Tide Crawler, Crusty |
| Bat | Sonic Blast | Its bites hit another enemy nearby for half | 6 | Vampiric Duskbat, Monstrous Plaguebat, Shadowbat, Mistbat, Ressan the Needler, Blind Hunter |
| Crocolisk | Bad Attitude | Hurts whatever strikes it | 5 | Loch Crocolisk, Large Loch Crocolisk, Ripscale, Deadmire, Goretooth |
| Carrion Bird | Demoralizing Screech | Enemies near its bite deal 6% less damage | 12 | Fleshripper, Greater Fleshripper, Fjord Crow, Bonelasher, Carrion Condor, Dragonbone Condor, Vultros, Lord Condar, Spiteflayer, Greater Firebird, Dreadtalon, Zaricotl |
| Gorilla | Pummel | Its blows interrupt spells | 6 | Groddoc Ape, Groddoc Thunderer, Kurmokk, King Mukla, U'cha, Uhk'loc |
| Tallstrider | Dust Cloud | Fast. Dodges one blow in four | 4 | Foreststrider, Timberstrider, Strider Clutchmother, Mazzranache |
| Scorpid | Scorpid Poison | Its stings poison | 7 | Clattering Scorpid, Silithid Creeper, Sarkoth, Death Flayer, Vile Sting, Clack the Reaver, Krellack |
| Turtle | Shell Shield | Takes far less damage | 9 | Oasis Snapjaw, Lake Snapper, Sand Turtle, Cranky Benj, Ironback, Gammerita, Scalebeard, Kresh, Ghamoo-ra |
| Hyena | Tendon Rip | Its bites slow and bleed | 8 | Hecklefang Hyena, Scarlet Tracking Hound, Onslaught Bloodhound, Snort the Heckler, Steelsnap, Giggler, Ravage, Murderous Blisterpaw |
| Bird of Prey | Snatch | Enemies it strikes deal 12% less damage | 9 | Winterspring Owl, Fjord Hawk, Emerald Skytalon, Goretalon Roc, Avian Darkhawk, Ravenous Windroc, Olm the Wise, Gutripper, Aotona |
| Wind Serpent | Lightning Breath | Breathes lightning from range | 9 | Greater Thunderhawk, Thunderhawk Cloudscraper, Scion of Quetz'lun, Cobalt Serpent, Scalewing Serpent, Azzere the Skyblade, Hayoc, Arash-ethis, Arikara |
| Dragonhawk | Fire Breath | Its fire burns every enemy nearby | 2 | Crazed Dragonhawk, Phoenix-Hawk |
| Ravager | Ravage | Every fifth bite stuns | 3 | Nethermine Ravager, Ravager Specimen, Enraged Ravager |
| Warp Stalker | Warp | Warps to its target | 2 | Warp Stalker, Warp Chaser |
| Sporebat | Spore Cloud | Enemies near its bite take 2% more damage | 2 | Greater Sporebat, Sporewing |
| Nether Ray | Nether Shock | Its bites hit casters harder and interrupt spells | 3 | Coilfang Ray, Netherskate, Marshfang Ripper |
| Serpent | Poison Spit | Spits poison from range | 5 | Deviate Viper, Coilskar Cobra, Sandfury Guardian, Razzashi Serpent, Venomtip |
| Moth | Serenity Dust | Its bites heal you | 3 | Royal Blue Flutterer, Vale Moth, Aspatha the Broodmother |
| Wasp | Sting | Enemies it stings take 3% more damage | 3 | Umbraglow Stinger, Sapphire Hive Drone, Blacksting |
| Chimaera * | Froststorm Breath | Its frost hits and slows every enemy nearby | 9 | Fledgling Chimaera, Bladewing Bloodletter, Vilewing Chimaera, Chimaera Matriarch, The Razza, Lord Lakmaeran, The Evalcharr, Nuramoc, Brumeran |
| Devilsaur * | Monstrous Bite | Bites the same enemy harder each time | 5 | Ironhide Devilsaur, Tyrantus, King Mosh, King Dred, King Krush |
| Silithid * | Venom Web Spray | Its first bite webs an enemy still. Its bites poison | 8 | Hive'Zora Reaver, Hive'Zara Soldier, Silithid Ravager, Haarka the Ravenous, Soriid the Devourer, Clutchmother Zavas, Lapress |
| Worm * | Acid Spit | Its acid makes an enemy take 4% more damage | 6 | Dredge Worm, Earthborer, Murk Worm, Roaming Jormungar, Oozeworm, Grubthor |
| Rhino * | Stampede | Its first bite stuns every enemy nearby, and draws them | 3 | Shardhorn Rhino, Wooly Rhino Calf, Icehorn |
| Core Hound * | Lava Breath | Its lava burns every enemy nearby and interrupts spells | 3 | Ancient Core Hound, Uvuros, The Beast |
| Spirit Beast * | Spirit Strike | Strikes harder and heals you | 4 | Loque'nahak, Gondria, Skoll, Arcturis |

That's 256 in all.

## Beasts that can't be tamed in WoW

So they unlock nothing here, though they're beasts of a body she can have: those in `UNTAMED` (the Cursed Darkhounds, Hyldsmeet Warbears, Spire Spiders and Scorpids, the Silithid wasps, the Crust Bursters and more). And these kinds have no family at all: basilisks, hydras, kodos, zhevras, stags, elk and caribou, talbuks, elekk, clefthoof, mammoths, rams, horses, giraffes, thunder lizards and stegodons, diemetradons, threshadons, pterrordaxes, wyverns, hippogryphs, sharks, frenzies and eels, seals and penguins, scarabs and grubs.

## Tameable in WoW, not here yet

These stand in our zones as another beast than WoW's, so they aren't in the list till they have their own body (`LEFT_OUT` in the test):

| WoW's | Where | What it is there | Drawn here as |
|---|---|---|---|
| "Count" Ungula | Zangarmarsh | a nether ray | a ravager |
| Alystros the Verdant Keeper | Dragonblight | a great green bird, as the Emerald Skytalons | a dragon |
| Vekniss Guardian | Temple of Ahn'Qiraj | a silithid | a qiraji guard |

And these can be tamed, but only as the beast ours is drawn as, not the one it is in WoW: Duskhowl Prowler (a wolf there, a cat here), Ridgespine Stalker (a spider; a warp stalker), Bonestripper Buzzard (a buzzard; a windroc). A mob WoW draws on another body in one place (`src/ui/drawnAs.ts`) is tamed as that body.

## Looks WoW has that we have no body for

By WoW's own model files, over every beast a Hunter can tame (`https://wow.zamimg.com/modelviewer/wrath/meta/npc/<display id>.json` gives each one's).

| Family | WoW's body | Who wears it |
|---|---|---|
| Wolf | the saber worg of Northrend | Fanggore Worg, Tundra Wolf, Bloodthirsty Tundra Wolf, Savage Worg, Frostworg, Sentry Worg, Sinewy Wolf (ours are the old wolf and worg) |
| Wolf | the undead hound | Vargul Blighthound |
| Raptor | Outland's raptor | Bladespire, Scythetooth |
| Carrion Bird | Northrend's condor | Carrion Condor, Dragonbone Condor, Dreadtalon |
| Carrion Bird | Outland's bone vulture | Bonestripper Buzzard |
| Wind Serpent | Outland's | Cobalt Serpent, Scalewing Serpent, Ice Serpent |
| Chimaera | Outland's | Vilewing Chimaera |
| Ravager | the great, thorned one | Razorfang, Quillfang and Thornfang Ravagers |
| Spider | two more besides the two ours are | Myst Spinner, Darkweb Recluse, Trapdoor Crawler, Ridgespine Stalker; Terror Spinner |
| Wasp | the armoured wasp | Sapphire Hive Wasp |
| Core Hound | the Kurken's | The Kurken |

Those of them whose colours were painted on the nearest body we have (`scripts/campcoats/coats.txt`) can be tamed in those. Kept in step by hand: when a mob gets its own body, take it off.
