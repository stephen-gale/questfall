# Orgrimmar, the Horde's city

Steve, 2026-12-24: "You'll need to build orgrimmar like you have the alliance city": by hand, like Stormwind. The pictures are Warcraft Wiki's, of
the city before Cataclysm; they stay out of this public repository, so they're named here by file.

**The ground** is cut from Classic's own map (`WorldMap_Orgrimmar_c60`, `Orgrimmarmapmanual`): `src/engine/orgrimar.plan.json` holds where you can
walk, and both `src/engine/orgrimar.ts` (what stands where, who trains there) and `scripts/blender/lm_orgrimar_cliffs.py` (the cliffs) read it, so
the rock and the walkable ground can't disagree. After changing `open`, build the cliffs again. The five valleys lie as WoW's do: Strength inside
the gate, Spirits west of it, Wisdom to the north-west, Honour to the north-east, the Drag winding between under its awnings, the Cleft of Shadow
sunk in the middle.

**The buildings**, `scripts/blender/lm_orgrimar.py`, each set beside its picture:

| Ours (`lm_org_*`) | Pictures | What it shows | Verdict |
|---|---|---|---|
| `skytower` (the bank, the flight master on it) | `Valley_of_Strength`, `Orgrimmar_Valley_of_Strength`, `Durotar_zeppelintower` | red roofs stacked up, ringed with tusks | matches |
| `library` (the Lore Library) | none: WoW's city has no library | a round hut of boulders and daub, an open book between tusks over its door | ours alone, 2026-12-27 |
| `inn` | `Bank_of_Orgrimmar` | clay and timber walls leaning out over a ring of boulders, a low red roof | rebuilt 2026-12-25: its roof hid the walls |
| `auction` | `Orgrimmar_Auction_House` | the same, wider, signs either side of an open front | rebuilt 2026-12-25, the same |
| `hut_a`, `hut_c` | `Orgrimmar_General_Store`, `To_Tame_a_Land_Orgrimmar_streets` | walls that lean out as they rise, a lit storey over a lashed log, a low roof hardly past them | rebuilt 2026-12-25: its roof was too wide |
| `hut_b` | `OR_Valley_of_Spirits_1` | two floors, great capped posts slanting out through the roofs | rebuilt 2026-12-25 |
| `watch` | `OR_Valley_of_Spirits_2` | a tall square tower of bulging stone, four tusks upright on its roof | rebuilt 2026-12-25: it was a squat hut |
| `brave` (Warrior) | `Hall_of_the_Brave_old`, `Hall_of_the_Brave` | a long hall under great tusks | matches |
| `hunters` (Hunter) | `Hunters_Hall` | open between studded pillars, dark red hides laced over beams ending in steel arrowheads, marked hides hung between tall posts | rebuilt 2026-12-25 |
| `grommash` (Shaman, Paladin) | `Grommash_Hold` | the warchief's hold, a stepped round roof | matches |
| `mannoroth` | `Valley_of_Wisdom`, `Valley_of_Strength` | the demon lord's armour hung up as a trophy | ours stands on rocks, where WoW's hangs from a dead tree |
| `lodge_mage` (Mage) | `Darkbriar_Lodge` | a troll lodge on posts, masks, thatch | matches |
| `lodge_spirit` (Priest) | `Spirit_Lodge1`, `Spirit_Lodge3` | the same, for the spirits | matches |
| `pool` | `Valley_of_Spirits` | a pool with stepping stones | matches |
| `den` (Rogue) | `Shadowswift_Brotherhood`, `Cleft_Shadow` | a gateway: a hide tower between four tusk-ended pillars, a ragged hide slung on two timbers before it | rebuilt 2026-12-25: it was a mound |
| `enclave` (Warlock) | `Darkfire_Enclave`, `Cleft_Shadow` | the same, taller, a beast's skull and cold fire beside it | rebuilt 2026-12-25 |
| `gate` | `Orgrimmar_Gates_Classic_2` | two towers and a spiked beam | matches |
| `tusks` | `Valley_of_Spirits_entrance` | crossed tusks over a pass | matches |
| `tauren` (Druid) | none of a tent in the city | an oxkin tent, as the tauren's towns have | WoW's city has no druid trainer: ours alone |
| `smithy`, `ring`, `cleft`, `chasm`, `banner`, `sign`, `lantern`, `spikes`, `bonfire`, `coldfire` | `Valley_of_Honor`, `The_valley_of_honor_up`, `Cleft_Shadow`, `To_Tame_a_Land_Orgrimmar_streets` | the forge, the Ring of Valour, the Drag's dressing | dressing |

Not used, though found: `Hall_of_Legends` (the PvP hall, which we've no use for), `Hidden_Mickey`, `VZ_Orgrimmar_old0` (the alpha's).

**Strays:** the city is about a tenth of WoW's size, so each valley holds its named buildings and a few huts rather than dozens.
