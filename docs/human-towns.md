# The Human, Northrend and Argent towns

Steve, 2026-12-30: "How were these missed, and what else could be missing still?", and on the card he picked "Both: towns and missed places". Each of these
towns was the medieval houses every town shared, repainted, round one building of its own. Now each is built whole of what WoW has there.

What stands where in WoW is `scripts/wow-maps/townbuildings.txt`, a line a building with ours beside it or the reason there is none. The shapes were measured from
its collision models and the looks from Warcraft Wiki's pictures, named below; both are kept out of this repository.

| Town | Pictures | Ours |
|---|---|---|
| Goldshire | `Goldshire`, `Lionsprideinn` | `huinn`, `husmith`, `hutwo` |
| Sentinel Hill | `Sentinel_Hill` | `senttower`, `humillw`, `huprison` |
| Lakeshire | `Lakeshire`, `Lakeshire_overview`, `Lakeshire_Inn`, `Lakeshire_Town_Hall` | `lakehall`, `huinnr`, `hutwor`, `hustabler`, `hufarmr`, `hufarmr2` |
| Darkshire | `Darkshire`, `Darkshire_Overhead`, `Darkshire_Town_Hall` | `darkhall`, `huinnd`, `husmithd`, `hutwod`, `hustabled`, `hufarmd`, `hufarmd2` |
| Southshore | `Southshore`, `OldSouthshore`, `Southshore_Town_Hall` | `southhall`, `senttower`, `huinnw`, `hutwow`, `hustablew`, `hufarmw`, `hufarmw2` |
| Menethil Harbor | `Menethil_Harbor` | `menethilkeep`, `huinn`, `husmith`, `hutwo`, `hustable`, `hufarm` |
| Theramore | `Theramore_northward`, `Theramore_westward`, `Theramore_Cannon` | `foothold`, `hutowerb`, `huinn`, `husmith`, `humill`, `hutwo`, `hufarm` |
| Refuge Pointe | `Refuge_Pointe` | `hurefuge`, `hutentl`, `hutent`, `hupavarm`, `hutent` |
| Chillwind Point | none of its own; Chillwind_camp | `hutentl`, `hupavarm`, `hutent`, `hutent`, `hutent` |
| Chillwind Camp | `Chillwind_camp` | `huburntd`, `hutentl`, `hutent`, `hushed` |
| Light's Hope Chapel | `Light's_Hope_Chapel` | `lhchapel`, `hutentl`, `hutent`, `hupavarm` |
| Morgan's Vigil | `Morgan's_Vigil` | `morganruin`, `huburntw`, `huburntd`, `hutentl`, `hushed`, `hutent` |
| Deadman's Crossing | none; from WoW's list | `hufarmd`, `huburntd`, `hushed`, `hutent` |
| Marshal's Refuge | none; from WoW's list | `hutentl`, `hupavarm`, `hutent`, `hutent`, `hutent` |
| Nethergarde Keep | `Nethergarde`, `Mage_Tower` | `nethergarde`, `hutowerv`, `hubarv`, `husmithv`, `hustablev`, `hulanding` |
| Honor Hold | `Honor_Hold`, `HonorHold` | `honorhold`, `hubarhh`, `huinnv`, `husmithv`, `hustablev` |
| Allerian Stronghold | `Terokkar_Forest_Allerian_Stronghold_Mage_Tower`, `Highelf_buildings` | `allerian`, `huallhall`, `husmith`, `huelf` |
| Valiance Keep | `Valiance_Keep`, `Valiance_Keep_shore`, `ValianceKeepWithLighthouse` | `nhkeep`, `nhinn`, `nhstable`, `nhframe`, `nhpavarm`, `nhtower` |
| Valgarde | `ValgardeSS`, `Valgarde_area`, `Valgarde_Inn_Howling_Fjord` | `nhtower`, `nhinn`, `nhruin`, `nhtent`, `nhtent` |
| Wintergarde Keep | `Wintergarde_overview`, `Wintergarde_Keep_lower_half`, `Wintergarde_Keep_upper_half` | `nhkeeps`, `nhinns`, `nhouse2s`, `nhouse3s`, `nhouse1s`, `nhstables`, `nhruins`, `huelf`, `nhtowers` |
| Amberpine Lodge | `Amberpine_Lodge` | `amberpine`, `nhtent`, `nhpavarm` |
| The Argent Stand | `The_Argent_Stand` | `argentstand`, `hutentl`, `agtent`, `agtent`, `hutent`, `agtent` |
| Nesingwary Base Camp | `Nesingwary_Base_Camp` | `nhwreck`, `nhpavarm`, `nhtent`, `nhtent` |
| The Argent Vanguard | `Argent_Vanguard` | `agwatch`, `nhtents`, `agtents`, `agtents`, `agtents`, `nhpavarm` |
| Dalaran | docs/capitals.md, Dalaran | `violetcitadel`, `dltavern`, `dlhomea`, `dlhomeb`, `dlblacksmith`, `dlhomea` |
| Valiance Landing Camp | `Valiance_Landing_Camp` | `nhtents`, `nhpavarm`, `nhatents`, `nhatents`, `nhatents` |
| Ambermill (no Alliance player can go there) | none; from WoW's list | `darkhall`, `hustabled`, `hutwod`, `hufarmd`, `huburntd`, `hufarmd2` |
| Northwatch Hold (no Alliance player can go there) | none; from WoW's list | `hutowerb`, `senttower`, `husmith`, `hustablew` |
| Tiragarde Keep (no Alliance player can go there) | none; from WoW's list | `morganruin`, `hutentl`, `hutent`, `hupavarm`, `hutent` |
| Nightmare Vale (no Alliance player can go there) | none; from WoW's list | `hutentl`, `hupavarm`, `hutent`, `hutent` |
| The Harborage | `The_Harborage` | `drhood`, `drhut`, `hutent` |
| Hammertoe's Digsite, Bael'dun Digsite (no Alliance player can go there) | none; tents by WoW's list | `hutentl`, `titent`, `hutent` |
| Goldenbough Pass, An'daroth (no Alliance player can go there) | none; from WoW's list | `netentw`, `netent` |

**The dresses.** WoW builds its Human towns from a handful of shapes (inn, smithy, farm, two-storey house, stable, lumber mill, barracks, mage tower) in five dresses, and so do
these (`Sty`, `scripts/blender/lm_humantowns.py`): blue tiles (Goldshire, Menethil, Theramore), red (`r`, Lakeshire), grey and boarded (`d`, Darkshire), thatch and tan (`w`,
Westfall, Southshore) and violet stone (`v`, Nethergarde, Honor Hold). Northrend's (`nh*`, `lm_northtowns.py`) are white plaster on stone under sagging slate, each with
a coat of snow (`s`); the Argent Crusade's tents, flags and walls are `ag*`. The Harborage's huts of mossy hide on clawed feet are the Broken's (`dr*`, `lm_harborage.py`). Dalaran's settlement borrows the city's own houses (`BORROWED`, `pactTowns.ts`).

**How they're made:** a town is a row in `HUMAN_KITS` (or `HUMAN_CAMPS`, in the Horde's country), its yard things' widths in `YARD`; `corner` is a tower for every corner of its
wall. Models by `landmarks.mjs`, solids by `solid.py`, then `doorways.mjs` and `surfaces.mjs`.

**As many of each as WoW has** (Steve 2026-12-30: "Fix where short"): the towns that hadn't room are bigger (`sizeOf`, `town.ts`: most 64 by 40 m, Lakeshire 56 by 32 for its bridge), and
`townbuildings.test.ts` counts every building against WoW's number, walls and their towers and gates aside. Wintergarde has its crypt (`nhcrypts`, from `Wintergarde_Mausoleum.jpg` and `Wintergarde_Crypt.jpg`), its
town hall (`nhalls`, from `Amberpine_Lodge.jpg`; Amberpine's own is the same with its red deck) and one length in four of its wall broken (`broken` in its kit); two of Allerian's towers are fallen (`ruined`).
Not built: Ambermill's silos, lumber mill and cave here (they stand in the village the Horde finds).

## Where each thing stands, and what else stood there

Steve 2026-12-30: "Continue to fill gaps where you have reliable source material. Don't guess where to place them either". For the towns of **every** people, both sides.

- **Every building and yard thing stands on WoW's own spot** (`src/engine/townPlaces.ts`): its place from the middle of WoW's town, each way drawn in to our wall by itself. Before, 356 of 466 buildings stood over 9 m from it; now 49 do, 3.4 m off on average.
  What moves one off it: the open green, the road through, docks, the flight master and where you land. The furthest: a hut at Shadowprey Village, one at Refuge Pointe, one at Hammerfall, an inn at Valiance Keep, a farm at Garadar.
- **What WoW has in a town that its kit lacked** is `src/engine/townMore.ts`: 203 wells, wagons, fountains, sheds, cranes, mills and the like, at most two of a kind and about six a town, each only within 7 m of WoW's spot. About sixty find no room there (a fire too near, most often a building) and are left out
  (Menethil's windmill, the wells of Thelsamar and Honor Hold, Theramore's sheds, Astranaar's gazebo, Allerian's fountain).
- Both are written by `scripts/wow-maps/townplaces.py` (how to run it: its first lines): **run it again whenever a kit changes**. `townPlaces.test.ts` holds the game to them; `VITE_STRAYS=1` prints who is off.

| New model (`lm_townmore.py`) | Where | After |
|---|---|---|
| `huouthouse`, `huhearse`, `huwaggone`, `husteamtank` | wherever WoW has one | WoW's own shapes, and pictures of Duskwood, Westfall and Wintergarde |
| `huwindmill` | Darkshire, Westfall | pictures of Westfall's |
| `hurefugecave` | Marshal's Refuge | WoW's own shape and players' pictures |
| `tmillsmall`, `tmilltall`, `belltentm` | Bloodhoof Village and the Tauren's camps | pictures of Bloodhoof and Thunder Bluff |
| `tirismill` | the Forsaken's towns | pictures of Tirisfal Glades |
| `huvarian` | Valiance Keep | its picture; the players' figure, posed by `scripts/statues.mjs` |

**No reliable source, so not built:** the water pump and water wagon; the sunken, goblin, Blood Elf and Scourge wagons; the Night Elves' guard tower, moon shrine and serpent statue; the lava shrine; the goblins' statue; a doghouse; scaffolding; the trolls' watchtower.
WoW's list has nothing for four of our settlements (Dalaran's, The Cleft, Valiance Landing Camp, Horde Landing), and what it has nothing solid for (banners, spears) has no spot in it: those stand where we put them. Which way a door faces is ours too, towards the green.

Traps: a building over 6 m stands only along the back (`TALL`), so the inns and smithies are kept under it. A town may be laid out with a building missing if chance finds
it no room: `pact.test.ts` asks for every one, and `site` looks at every half metre before giving up. The two Chillwinds were the wrong way round here till now: Alterac's is Chillwind Point, the
Western Plaguelands' Chillwind Camp.
