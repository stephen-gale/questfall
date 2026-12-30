# The goblins' towns

Steve, 2026-12-30: "Build goblin style buildings for booty bay, ratchet, K2 etc". Read as every goblin town WoW has to Wrath. Each was the
medieval houses every town shared, repainted, with one building of its own; now each is built of what WoW places there.

What stands where in WoW came from its own lists (`scripts/wow-maps/townbuildings.txt`, which also says what stands for each here), the shapes from
its collision models and the looks from Warcraft Wiki's pictures, named below and kept out of this repository, with players' videos for the backs.

| Town | Pictures | WoW's buildings | Ours |
|---|---|---|---|
| Booty Bay | `Booty_Bay`, `Booty_Bay_Alpha`, `Sunset_at_Booty_Bay`, `Old_Port_Authority`, `The_Salty_Sailor_Tavern` | the Old Port Authority, the Salty Sailor Tavern with a ship through it, a warehouse, two kinds of plank house under red tiles | `bbport`, `bbsailor`, `bbware`, `bbhouse1`, `bbhouse2`; the hung shark, stall, goods |
| Gadgetzan | `Gadgetzan`, `Exploring_Azeroth_-_Gadgetzan`, `The_Cage` | clay domes of four kinds, the Thunderdrome, the wall and its great gate | `gzinn`, `gzdome`, `gzhut`, `gzvault`, `gzcage`, `gzwall`, `gzgate`; the wrench machine |
| Everlook | `Everlook` | the ice observatory, igloos of three kinds, the ice wall | `evobs`, `evinn`, `evdome`, `evhut`, `evwall`, `evgate` |
| K3 | `K3` | igloos of three kinds, one with a skull for a flue, the wall and searchlights | `k3inn`, `k3dome`, `k3hut`, `k3stack`, `k3wall`, `k3gate`, `gobspot` |
| Area 52 | `Area_52`, `Area_52_top_view` | pink clay and copper domes of four kinds, the wall, the rocket | `a5inn`, `a5dome`, `a5hut`, `a5vault`, `a5rocket`, `a5wall`, `a5gate` |
| Ratchet | `Ratchet`, `Broken_Keel_Tavern` | tiled houses, a warehouse, a thatched hut, a laboratory, the Broken Keel | one landmark, `lm_pl_ratchet` |
| Steamwheedle Port | `Steamwheedle_Port` | two kinds of clay dome, a wall, tents | `lm_pl_steamwheedle` |
| Mudsprocket | `Mudsprocket1` to `4` | a thatched hut and a laboratory in a stockade | `lm_pl_mudsprocket` |
| Mirage Raceway | `Mirage_Raceway` | a goblin's hut and a gnome's by the track | `lm_raceway` |
| Cosmowrench | `Cosmowrench` | one clay dome in a curved wall | `lm_cosmowrench` |

Not goblin, for all that goblins live near: the Stormspire is the ethereals', and the tower by Ratchet the orcs' Warlock coven.

**How they're made:** `scripts/blender/lm_goblin.py` and `lm_goblin2.py`; a town is a row in `GOBLIN_KITS` (`src/engine/pactTowns.ts`), as the Horde's are
(`docs/horde-towns.md` says how to add or change a building), the same for both sides. `fronts` turns the halls to the town's middle, `between` is every other piece of its wall.
What's solid is `pactSolids.ts` and `landmarkSolids.ts`; clay and goblin metal are painted by `matter.py`.

Traps: Area 52's clay went white under its zone's light until darkened; pale daubed walls came out as planks until named as rock; K3's searchlight
drowned the town at the light a lamp has; a door drawn dark in a recess is taken for a doorway, so it's painted dark timber instead.
