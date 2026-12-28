# The other capitals

Steve, 2026-12-25: "Build all the capital cities, but just their main areas / iconic landmarks - not full scale", "Allow players of a faction to go
between each using the flight master" and "Each will have the same buildings and functionality". Orgrimmar
(`docs/orgrimar.md`) stood already, and so did a Stormwind of our own making, laid out afresh from WoW's on 2026-12-28 as a ninth here (below). The pictures are Warcraft Wiki's; they stay out of this public repository, so they're
named here by file.

| City | WoW's | Whose | Code | Trainers' halls |
|---|---|---|---|---|
| Stormwind | Stormwind City | the Alliance | `sw` | Stormwind's |
| Ironforge | Ironforge | the Alliance | `if` | Stormwind's |
| Darnassus | Darnassus | the Alliance | `da` | Stormwind's |
| The Exodar | the Exodar | the Alliance | `ex` | Stormwind's |
| Thunder Bluff | Thunder Bluff | the Horde | `tb` | Orgrimmar's |
| Undercity | the Undercity | the Horde | `uc` | Stormwind's |
| Silvermoon | Silvermoon | the Horde | `sm` | Stormwind's |
| Shattrath | Shattrath | both | `sh` | Stormwind's |
| Dalaran | Dalaran | both | `dl` | Stormwind's |

**The trainers' halls are the same everywhere** (Steve 2026-12-27: "Class trainers should have a single building for all cities for consistency so players can recognise it", "Alliance and horde can be different", "the overall shape and structure should be the same"): Stormwind's nine in every city but two, for either side, and Orgrimmar's nine in Thunder Bluff as at home (`hallsIn`, `sides.ts`; Steve the same day: "For horde, use alliance except" Thunder Bluff and Orgrimmar), the same size and by the same name. Which they are and what's solid of each: `src/engine/capitals/halls.json` (`TRAINERS`; `capitals.test.ts` fails if one changes in Stormwind or Orgrimmar and not there). Where they stand: `halls` in `plans.py`. What suits them to a city is only its colours (`HALL_LOOKS`, `src/ui/capitalLook.ts`) and what stands by their doors (`flank`, `plans.py`). The halls the cities had of their own before (`lm_<code>_barracks` and the like, in the census below) aren't used now, but for the Temple of the Moon, Sunfury Spire and the Violet Citadel, which still stand as sights.

**The Lore Library is one building too** (Steve 2026-12-27; `library` in `halls.json`, models `scripts/blender/library.py`): Stormwind's, a pale hall under a glazed cupola with an open book over its door, in every
city but two; Orgrimmar's, a round hut with the book between tusks, there and in Thunder Bluff. Its place in each is `library` in the plan's `halls`.

**How they work.** Every capital is the `town` zone; which one is three bits of the town's seed (`CITIES`, `cityOf`, `withCity`, `src/engine/sides.ts`),
so the Meeting Stone, the trainers and the rest need nothing of their own. Never change the order of `CITIES`: it's in every save. The
Hearthstone and the flight back from a zone go to the one last flown to.

**How they're made.** `scripts/capitals/plans.py` holds each plan (where you can walk, what stands where, the walkers' ways) and writes
`src/engine/capitals/<city>.json`; `scripts/blender/capital_rim.py` makes the walls, cliffs or trees round it from the plan's `open`;
`capital_<city>.py` its buildings, on `capitalkit.py`; `scripts/capitals/solids.sh` measures what's solid into `solids.ts`. After changing `open`,
make the rim again. How each looks (light, paving, rim, map): `src/ui/capitalLook.ts`. Its picture on the flight list: `public/zones/<city>.webp`.

Who lives there by name (King Magni Bronzebeard, Tyrande Whisperwind and the rest) is `docs/city-people.md`.

## The census

137 pictures found, 59 places compared, every one set beside ours in the game.

| City | Ours (`lm_<code>_*`) | Pictures | What it shows | Verdict |
|---|---|---|---|---|
| Ironforge | `forge`, `anvil` | `The_Great_Forge`, `The_Great_Anvil` | a great furnace under a hanging crucible, molten metal poured into channels | matches |
| Ironforge | `throne` | `High_Seat_2` | three thrones in a row under gold runes, a red carpet | matches |
| Ironforge | `barracks` | `Hall_of_Arms_exterior` | a square stone front, shields and crossed axes over the door | matches |
| Ironforge | `hold` | `Hall_of_Explorers` | a round hall of dark stone, lit windows ringing it, gold between | matches |
| Ironforge | `sanctum`, `pool` | `Hall_of_Mysteries_exterior` | a tall pale arch edged in gold, a pool before it | matches |
| Ironforge | `tinker`, `tram` | `Ironforge-tinkertown`, `Deeprun_Tram_-_Ironforge_entrance` | gears and pipes, a round tunnel mouth | matches |
| Ironforge | `statue` | `Modimus_Anvilmar_statue` | a dwarf holding up a hammer and an axe | simpler than WoW's |
| Ironforge | `tavern`, `market`, `blacksmith`, `den`, `home_a`, `home_b` | `The_Commons`, `Ironforge`, `Ironforge2` | carved stone fronts under low gables, gold bands | matches |
| Darnassus | `church` | `Temple_of_the_Moon_exterior`, `_grounds`, `_main_entrance` | a white domed temple, a pillared porch | matches |
| Darnassus | `banktree` | `Bough_of_the_Eternals` | a tree grown as a bear, on an island | matches |
| Darnassus | `grove` | `Cenarion_Enclave_2`, `Cenarion_Enclave_above` | a hall on a great tree's roots | matches |
| Darnassus | `barracks`, `gazebo` | `Warrior's_Terrace`, `Warrior's_Terrace_halls` | open pillared terraces | matches |
| Darnassus | `market`, `blacksmith`, `tavern`, `den`, `home_a`, `home_b` | `Craftsmen's_Terrace_shops`, `Tradesmen's_Terrace` | violet roofs swept up at the ends, carved posts | matches |
| Darnassus | `statue`, `lamp` | `Temple_Gardens` | the gardens' moon priestess, hanging lamps | matches |
| The Exodar | `naaru` | `Seat_of_the_Naaru` | a naaru of light over a ringed dais | matches |
| The Exodar | `church` | `The_Vault_of_Lights`, `VaultLightsUpper` | a crystal-lit vault, holograms before it | matches |
| The Exodar | `totems`, `sanctum`, `crystal` | `CrystalHall1`, `CrystalExMine1` | great crystals held in curled metal | matches |
| The Exodar | `tavern` | `ExodarInn` | two floors of glowing pink arches | matches |
| The Exodar | `market`, `blacksmith`, `home_a`, `home_b` | `TradersTier2` | shell-roofed stalls | matches |
| The Exodar | `arch` | `The_Exodar`, `Crash_Site` | the ship's ribs | a rib of the hull stands for the whole wreck |
| Silvermoon | `sanctum` | `SunfuryCourt1`, `Sunfury_Spire_(The_Burning_Crusade)` | red and white domes, gold spires | matches |
| Silvermoon | `fountain`, `planter`, `tree_a`, `tree_b` | `Court_of_the_Sun`, `WalkofElders1` | a fountain court, autumn trees | matches |
| Silvermoon | `barracks`, `statue` | `FarstridersSquare1` | the square's hall, the ranger's statue | matches |
| Silvermoon | `church` | `SunfuryCourt1`, `Inner_Sanctum` | the Blood Knights' hall | no picture of its front: built as the court's |
| Silvermoon | `market` | `TheBazaar1`, `TheBazaar2` | canopied stalls under gold posts | matches |
| Silvermoon | `tavern` | `WayfarersRestSMInn`, `SilvermoonInn` | a curved front, awnings | matches |
| Silvermoon | `den` | `Murder_Row`, `MurderRow3` | a dark violet alley front | matches |
| Silvermoon | `gate` | `The_Shepherd's_Gate` | a tall arch between spires | matches |
| Shattrath | `terrace` | `Terrace_of_Light`, `Shattrath_City` | the great dome, a naaru within | the way in is a front, the dome not entered |
| Shattrath | `church`, `crystal` | `Shrine_of_Unending_Light`, `Aldor_Rise` | a ribbed shell, blue crystals | matches |
| Shattrath | `sanctum` | `Scryer_terrace`, `ScryersTier_angle` | red and gold elven fronts | matches |
| Shattrath | `tavern` | `World's_End_Tavern` | a broken round hall patched with timber | matches |
| Shattrath | `market`, `tent`, `barracks`, `home_a`, `home_b` | `Shattrath_lower_city`, `Shattrath_orphanage` | patched tents and mended draenei houses | matches |
| Dalaran | `sanctum` | `Violet_citadel`, `Dalaran_-_Center_Spire` | a tower ringed with violet-capped turrets | matches |
| Dalaran | `fountain`, `tree`, `planter` | `Runeweaver_Square` | the round fountain among gardens | matches |
| Dalaran | `statue` | `Antonidas_Memorial` | the archmage, staff raised | matches |
| Dalaran | `barracks` | `Violet_Hold_WotLK` | a heavy arched keep | matches |
| Dalaran | `church` | `Silver_Enclave` | a blue and silver front | matches |
| Dalaran | `tavern`, `market`, `blacksmith`, `home_a`, `home_b` | `A_Hero's_Welcome_exterior`, `Dalaran_bank_north`, `Dalaran_Trade_District` | steep violet roofs, leaded windows | matches |
| Dalaran | `tower` | `Dalaran_Spire` | a lone spire | matches |
| Thunder Bluff | `totem`, `tower` | `Thunderbluff`, `Thunder_Bluff_Totem` | the totem tower on the high rise | matches |
| Thunder Bluff | `barracks` | `Hunter's_Hall_(Thunder_Bluff)` | a long hide hall | its sails hardly show from the front |
| Thunder Bluff | `hold`, `hall` | `Spirit_Rise` | the spirits' tent, the pools below | matches |
| Thunder Bluff | `grove` | `Elder_Rise` | the elders' tent | matches |
| Thunder Bluff | `tavern`, `blacksmith`, `market`, `home_a`, `home_b`, `sign` | `Spiritual_Healing_(Thunder_Bluff)`, `Thunder_Bluff_Weapons`, `Thunder_Bluff_Bank` | painted tents, their signs | matches |
| Thunder Bluff | the rim | `Central_Rise`, `Hunter_Rise` | mesas joined by rope bridges | matches |
| Undercity | `bank`, `lamp` | `Undercity`, `Trade_Quarter` | the bank ringed by the Trade Quarter | matches |
| Undercity | `sanctum` | `Magic_Quarter`, `Magic_Quarter_temple_interior` | a violet-draped temple | matches |
| Undercity | `barracks` | `War_Quarter` | slime falling from a stone face between great tusks | matches |
| Undercity | `den` | `Rogues'_Quarter` | a ragged front | its drapes smaller |
| Undercity | `hall`, `vats` | `The_Apothecarium` | green vats and pipes | matches |
| Undercity | `throne` | `Royal_Quarter`, `Throneroom` | the queen's dais under tall drapes | matches |
| Undercity | `tavern`, `market`, `blacksmith`, `home_a`, `home_b` | `Undercity_Inn`, `Undercity_balconies` | coffin-shaped doors, skulls | matches |
| Undercity | the canals | `Canals`, `Sewers` | green slime under stone bridges | matches |

## Stormwind (2026-12-28)

Steve: "Ensure stormwind looks like stormwind. I feel that city has remained largely untouched and looks like our made up place". It had been one walled square with lawns, a barrel tavern and a north gate; WoW's has canals, a district for each trade and
half a dozen of the game's best-known buildings. Laid out from `WorldMap-StormwindCity.jpg`, 41 pictures more, 33 models (`lm_sw_*`, `scripts/blender/capital_stormwind.py`) and the rim (`stormwind` in `capital_rim.py`). The plan is `kingsreach` in `plans.py`; each ward's paving and roofs `CAPITAL` in `capitalLook.ts`.
The heroes, and Champions' Hall's two knights, are the players' own figures in the game's armour, posed and written out by `scripts/statues.mjs <dir>`, then carved in one stone by `carve` (run the Blender script with `STATUES=<dir>`; what it wrote is with the sources).
Behind the walls lies `yard` (`capitalLook.ts`), seen where a wall turns to glass. Its water is `pools`, a bridge is `open` ground over one; `lm_sw_roof_*` are the houses' upper storeys behind the walls.

**Where its water is** (Steve 2026-12-28; tested in `capitals.test.ts`): the sea only along the west, off the harbour and Lion's Rest, a lake under the Valley of Heroes, and the canals; everywhere else a wall and Elwynn's grass, on ground 1.45 m below the paving (`YARD`, `capital_rim.py`; the sixth number of a `trees` row). Its walls stand tall only along the north of a place, where you see their faces; round the rest is a battlement you see over.

| District | Ours (`lm_sw_*`) | Pictures | What it shows | Verdict |
|---|---|---|---|---|
| Valley of Heroes | `turalyon`, `khadgar`, `danath`, `alleria`, `kurdran` | `Turalyon`, `Archmage_Khadgar_of_the_Kirin_Tor`, `Danath`, `Alleria`, `Kurdran`, `The_Valley_of_Heroes`, `Valleyofheroes` | grey stone on eight-sided plinths close by the causeway: his book and sword; a staff; a greatsword on his back, bald; a hawk on her raised hand, her bow low; a hammer raised (no gryphon) | matches |
| Valley of Heroes | `gate` | `Stormwind_City` | an arch between round towers, blue lion banners, two small blue caps | matches |
| Trade District | `bank` | `Stormwind_Counting_House` | a white battlemented hall, broad steps, a blue awning | matches |
| Trade District | `home_rose`, `market`, `blacksmith` | `The_Gilded_Rose`, `The_Trade_District` | timbered fronts under blue roofs, cobbles, trees in planters | matches |
| The Canals | the rim, `dock`, `boat` | `The_Canals`, `Canals` | deep water between pale walls, arched bridges, jetties and rowing boats | matches |
| The Stockade | `stockade` | `Stormwind_Stockade` | a round grey keep in the water, a square tower on it | matches |
| Cathedral Square | `cathedral` | `Cathedral_of_Light`, `Cathedral_Square` | three spires, tall blue windows, a blue carpet up the steps, gold roofs | matches |
| Cathedral Square | `cityhall`, `home_cath`, `fountain` | `Stormwind_City_Hall`, `Stormwind_Orphanage` | white stone, a round corner turret, gold roofs | matches |
| Dwarven District | `forge`, `tram`, `home_dwarf` | `The_Dwarven_District` | a red brick furnace, brown roofs, the Deeprun Tram's mouth | matches; the furnace's place from the map |
| Stormwind Keep | `keep` | `Stormwind_Keep`, `Stormwind_Keep_Post_Cata` | great round towers, a barred arch, blue banners | matches: its gate, trees and stair (the camera sees no higher than its towers) |
| Old Town | `si7`, `champions`, `home_old` | `SI7`, `Champions'_Hall`, `Old_Town` | a stone tower between ochre-roofed wings; a drum with a red porch between two stone knights; red roofs | matches |
| Mage Quarter | `home_recluse`, `home_mage` | `The_Mage_Quarter`, `Blue_Recluse` | violet roofs, ivy, tables on the grass | matches |
| Lion's Rest | `lionsrest` | `Lion's_Rest` | Varian's tomb under pale spires, in a garden by the water | the tomb and garden only |
| Harbour | `lion`, `ship`, `dock` | `Sharbour` | a stone lion on a round bed, a ship at the quay | a corner of it |

The trainers' halls are where WoW has theirs: the Warrior's, Hunter's, Mage's, Priest's and Paladin's in Old Town, the Dwarven District, the Mage Quarter and Cathedral Square, the Druid's and Shaman's where the Park was, the Warlock's in the Mage Quarter; the Death Knight's, which WoW's city has none of, is behind City Hall.

**Strays:** each is its best-known places close together, not its whole map. What WoW has indoors (the Undercity, the Exodar, Ironforge) is open to
the camera from above, and halls are fronts: nothing is gone into, as in Stormwind. The Deeprun Tram and the portals are only for show.

**Lamps stand in pairs** (Steve 2026-12-27): `pairs` in `plans.py` names places on a city's streets, and each gets two lamps, one straight across from the other, moved along together to where both have room; those in `spots` stand either side of the city's middle.
