# Dungeons' and raids' rooms: the census

Steve, 2026-12-24: "Keep working on scenery. Do dungeons and raids now. Always use visual references and a census". Every
dungeon and raid, the pictures of it that were looked at, what the real rooms are, and what strayed in ours and was put right.
Bosses' own rooms: `boss-rooms.md`. The pictures are warcraft.wiki.gg's and never kept here; the sheets, ours beside WoW's, are
in the project's files (`scenery-review/`).

**Where it is:** the old world's furniture `scripts/blender/dg_rooms.py`, Outland's and Northrend's floors and furniture `dg_yonder.py`, the
raids' `dg_yonder_raids.py` (each read after the files that first modelled the place); what stands in each room, `DRESS`
(`src/engine/dungeons*.ts`: `flags` turns the floor's stones so no two cells match, `second: 'carpet'`); the light, `TONES` (`src/ui/gfx.ts`:
`dim` is the colour of the dark), `OWN` (`src/ui/halls.ts`: the mist, the walls below, and `moon: 0` where no window lets light in) and `FAR_LOOK`.

**Thin** = few pictures show the rooms themselves, so those are made from what does show, and are to be put right if better turn up.

## The old world

| Place | Pictures | The real rooms | What strayed, now put right |
|---|---|---|---|
| Ragefire Chasm | Ragefire Chasm - Official Site, Ragefire Chasm SoO | brown-red rock, lava, fanged spikes round it | fewer, duller cracks; warm shadows for blue |
| Wailing Caverns | Cavern of Mists, Crag of the Everliving, Screaming Gully, Winding Chasm | brown rock, teal water, great green ferns, small white and red mushrooms | the glowing teal mushrooms out, ferns in, water deeper teal |
| The Deadmines | Goblin Foundry, Ironclad Cove, Mast Room | brown timbers, lamps, the foundry, a teal cove | light by place; close already |
| Shadowfang Keep | Shadowfang Keep courtyard, dining hall, Springvale room | grey-violet cobbles, yellow torchlight, rust banners, straw | purple runner and banners now rust, straw yellow, window patches out |
| Blackfathom Deeps | Aku'mai's Lair, Moonshrine Ruins, Pool of Ask'ar | blue-green dark, carved elven blocks, green fluted pillars | light patches as if from windows out; a dark blue cave |
| The Stockade | Stockade healing area, resting area, entrance | tan block walls, warm torches, barrels by the walls | window patches and mats out, barrels and crates in, warm |
| Gnomeregan | Clean Zone, Dormitory, Engineering Labs, Clockwerk Run | blue steel, orange-bronze beams, stained brown floor | bronze columns, brown floor, teal haze |
| Razorfen Kraul | (Razorfen Downs and the Barrens show the same ground) | bare red-brown dirt under vast thorn vines | the yellow meadow out: bare dirt, arching thorns |
| Scarlet Graveyard | Forlorn Cloister, Chapel Gardens, Honor's Tomb | violet flagstones, dark grass, cypress | grass and flagstones for brown dirt |
| Scarlet Library | Athenaeum, Huntsman's Cloister | tan flags, red runner, tall gold candelabra | red and grey chequers and diamonds (made up) out |
| Scarlet Armoury | Crusader's Armory, Footman's Armory | tan flags, racks, cannon | the same floor; warm light |
| Scarlet Cathedral | Crusader's Chapel, Chapel Gardens | tan flags, pews, candles, a garden | warm stone, gardens with one stone a cell |
| Razorfen Downs | Bone Pile, Murder Pens, Spiral of Thorns | teal-green dusk, olive dirt, palisades, thorn arches | bright yellow ground now olive dusk; palisades |
| Uldaman | Hall of the Crafters, Temple Hall, Dig One, Dig Three | red earth and purple timbers in the digs; pale green slabs, dark green pillars in the titans' halls | the two told apart; made-up cyan runes out |
| Zul'Farrak | Zul'Farrak aerial, entrance, Gong | pale sand, tan carved stone, skull heaps | pale ovals and feathered heads (made up) out |
| Maraudon | Earth Song Falls, Foulspore Cavern, Noxious Hollow, Wicked Grotto | orange, purple and green wings; bright water, ferns | lily pads on dry land out, light by wing, falls remade |
| Sunken Temple | Hall of Bones, Hall of Masks, Broken Hall | dark teal-grey slabs, moss, warm torches, bones | lily pads and yellow discs (made up) out |
| Blackrock Depths | Dark Iron Highway, Mold Foundry, The Manufactory | brown slabs, red light, braziers | blue-grey now brown under red light |
| Lower and Upper Blackrock Spire | Hall of Blackhand, Dragonspire Hall, Blackrock Stadium, Spire Throne | brown-grey flags, orange torches, iron tusks | warm; fewer skulls |
| Dire Maul (three wings) | Capital Gardens, Court of the Highborne, Gordok's Seat, Prison of Immol'thar | pale grey-green flags, moss, white columns, dark trees | stone grey-green for yellow and violet; trees dark; runner out |
| Scholomance | The Great Ossuary, Viewing Room, The Coven | grey-green flags, purple light, timbers, rugs | fitted; stone greyer |
| Stratholme (living and dead) | Crusaders' Square, Festival Lane, King's Square, The Crimson Throne | red-black sky, brown cobbles, lamp posts, a fountain | chequers and green discs (made up) out; lit lamp posts, wells, the round throne room |

## Outland

| Place | Pictures | The real rooms | What strayed, now put right |
|---|---|---|---|
| Hellfire Ramparts | Hellfire Ramparts (thin) | brown-violet stone under a black sky | big flags, fewer bones |
| The Blood Furnace | The Maker's room, Broggok's room, fel orc lab | grey flags, teal-green mist, fel lamps | red-brown grid now grey-green flags |
| The Shattered Halls | Gauntlet of Flame, Hall of the Fathers, The Sewer | red-brown flags, orange fire | flags; blue shadows out |
| The Slave Pens | Slave Pens | sand-green ground, violet light, bronze lamps | sea-green ground for navy |
| The Underbog | Bog Giant, Underbog Lurker, Fen Ray | red-brown bog, orange thickets, blue and purple caps | thickets and caps in |
| The Steamvault | Coilfang Water Elemental, bosses' pictures (thin) | teal-green slabs, bronze pipes | teal slabs, window patches out |
| Mana-Tombs | Mana Tomb | teal broken flags, purple lamps | teal flags for navy diamonds |
| Auchenai Crypts | Chamber of the Restless, Halls of the Hereafter | blue-grey flags, bone heaps, pale spikes | heaps and waymarks in |
| Sethekk Halls | Sethekk Halls | violet flags, fires, violet cloths | the same |
| Shadow Labyrinth | Shadow Labyrinth | grey flags in green light, skull braziers, violet banners | green light for blue |
| Old Hillsbrad | Durnholde, Orc Prisoners, Keep Destroyed | brown earth, yellow-green pines, wells | pines and wells for logs on a green field |
| The Black Morass | Black Morass from ground, BlackMorass | olive-brown swamp, great trees | trees in, darker |
| The Mechanar | Manacells Mechanar, Mechanar Crusher | blue-violet slabs, pink glass | brown grid now blue-violet |
| The Botanica | Thalassian trees, Zangar, Red crystals | the same slabs, gold and crimson trees, blue caps, red crystal | all three in |
| The Arcatraz | Ksolo1 to 4 | the same, pink and red glass | the same |
| Magisters' Terrace | Magisters' Terrace, entrance | cream stone, gold, red, amber trees | chequers and cones (made up) out; round golden trees, hedges |

## Northrend

| Place | Pictures | The real rooms | What strayed, now put right |
|---|---|---|---|
| Utgarde Keep | Nidvar Stair, Reaver's Hall, Dragonflayer Pens | brown stone and timber, gold lanterns | brown for grey-blue; lanterns; window patches out |
| Utgarde Pinnacle | Trophy Room, Observance Hall, Ruined Court | the same, snow in the ruined court | the same |
| The Nexus | Keristrasza (thin) | blue ice | fitted |
| The Oculus | Band of Alignment, of Variance, of Acceleration | deep blue-violet rings, cyan light | deep blue for lilac; star discs out |
| Azjol-Nerub | Hadronox's Lair (six) | blue-teal dark, great purple caps, webs | the caps great and purple |
| Ahn'kahet | Befouled Terrace, Desecrated Altar | deep purple, bronze trims | purple for teal; runner out |
| Drak'Tharon Keep | Hall of Return, Aviary, Draknid Lair | brown stone, orange fires, webs | brown for yellow-green; fire bowls; the webbed den |
| Gundrak | Pool of Twisted Reflections, Cave of Mam'toth | violet haze, purple fires | violet for green |
| The Violet Hold | Cyanigosa, Azure Binder | red-brown floor, violet walls | brown floor for blue chequers |
| Halls of Stone | Tribunal of Ages, Hall of Repose, Crystalline Quarry | bronze-green stone, red pillars in gold collars | the pillars, bronze for blue-grey |
| Halls of Lightning | Hall of the Watchers, Terrestrial Watchtower | the same, golder | the same |
| Culling of Stratholme | Festival Lane, King's Square | cobbles at dusk | cobbles; fitted |
| Trial of the Champion | Argent Coliseum A, C and H, Coliseum's Gate | dark boards, stone and timber walls, banners | boards for a pale lattice |
| The Forge of Souls | Forge of Souls, Eye of the Soulstorm | teal-black iron | teal for blue |
| The Pit of Saron | The Dark Approach, Infused Saronite Bar | dark teal rock, green ore on sledges | teal ground for white; the ore |
| Halls of Reflection | The Shadow Throne, Hidden Passage | dark teal halls, snow outside | snow slabs out of the halls |

## Raids

| Place | Pictures | The real rooms | What strayed, now put right |
|---|---|---|---|
| Molten Core | Magmadar, Garr, Geddonline | dark red-brown cave in red haze | warm dark for blue; fewer cracks |
| Blackwing Lair | Halls of Strife, Crimson Laboratories, Nefarian's Lair | brown flags, orange torches | brown flags for grey; made-up strips and spots out; fewer bones |
| Onyxia's Lair | Lady Onyxia, Season of Discovery live | orange-brown cave, lava | warm dark for blue |
| Zul'Gurub | Altar of Hir'eek, Pagle's Pointe, Naze of Shirvallah | bamboo and tall trees over tan ruins | tall trees and more bamboo in |
| Ruins of Ahn'Qiraj | General's Terrace, The Comb, The Reservoir | mauve sand and stone under an orange sky | mauve for tan; pale ovals (made up) out |
| Temple of Ahn'Qiraj | AQ401 to 407 | orange-brown ground, purple walls, amber lights | brown ground for purple; ovals out |
| Karazhan | Banquet Hall, Celestial Watch, Gamesman's Hall | blue-grey flags, purple and gold carpets; chequers only at the chess and the books | the rest of the chequers and the blue window patches out |
| Gruul's Lair | Gruul's Lair, Gruul's Lair BF | red-brown earth, thorns | slabs out of the earth |
| Magtheridon's Lair | Magtheridon's Lair, Blizzcastmag1 | teal-green flags | flags for a grid; red-ruled strip out |
| Serpentshrine Cavern | Leotheras the Blind, Fathom-Lord Karathress, Hydross (thin) | rust-bronze decks over teal water | rust-bronze for green |
| Tempest Keep | Void Reaver in combat, Al'ar | pale violet slabs, pink-red glass | brighter violet |
| Hyjal Summit | Archimonde assaults Nordrassil, Eternity's End | green slopes in a purple dusk | fewer fel crystals |
| Black Temple | Den of Mortal Delights, Grand Promenade, Halls of Anguish | brown-violet flags, purple carpet | brown-violet for grey-green |
| Zul'Aman | Akil'zon God, Nalorakk bear (thin) | brown ground, autumn pines, grey-green stone | autumn pines in |
| Sunwell Plateau | Apex Point 1 to 3 | cream and gold, red carpet, amber trees | cream for grey-pink |
| Naxxramas | Halls of Reanimation, Kel'Thuzad's Chamber | violet stone; slime only in its own wings | slime out of the others; flags |
| The Obsidian Sanctum | Obsidian Sanctum, Shadron, Tenebron | brown-red rock | warm dark; fewer cracks |
| The Eye of Eternity | Eye of Eternity Entrance, Malygos2 (thin) | deep blue night, cyan light | deep blue slabs for grey-brown |
| Vault of Archavon | Vault of Archavon (thin) | brown-olive bronze stone | brown for green-grey |
| Ulduar | Ignis, Hodir, Freya, Kologarn, Assembly of Iron | bronze and brown stone, each wing in its own light | bronze-brown slabs for blue-grey plates |
| Trial of the Crusader | Argent Coliseum A, C and H, Coliseum's Gate | dark boards, banners | boards for slabs |
| The Ruby Sanctum | Red Chamber, Rs02 to 05 | red trees, green grass | fitted: nothing changed |
| Icecrown Citadel | Crimson Hall, Frostwing Halls, Citadel entrance | dark teal-blue iron, worn grey floors | the ladder-like strips and window patches out; teal for blue |

## Round each set piece

`courtsOf` (`src/engine/dungeons.ts`) frames every set piece in its room, so none stands alone on bare floor. In a hall: a border let into the floor (`dg_<code>_inlay` and its corner `_inlay_c`, cut by `inlays()` in `dungeonkit.py` from that floor's own paints), two of the hall's pillars behind, two torches before, and the room's furniture either side facing in. In a cave or a ruin: the room's own growth and litter round all but its front.

## Set pieces made again

Steve, 2026-12-24: "I want all the dungeons and raids to have this level of detail also". Each from a large picture of the real one, in `scripts/blender/dg_remade.py` (read after the files that first modelled them, so it wins). Ours beside WoW's: `dungeon-detail/` in the project's files.

| Place | Model (`dg_`) | Picture | What it is |
|---|---|---|---|
| Moonshrine Ruins | bfd_moonshrine | Moonshrine Ruins | round roof on squat green posts, water through it |
| Moonshrine Sanctum | bfd_sanctum | Moonshrine Sanctum 2 | gold goddess in a gold ring, the four fires |
| Goblin Foundry | dm_foundry | Goblin Foundry, Goblin Foundry bottom | flaring iron furnace on a red foot, great chains, four pours |
| Engineering Labs | gno_labs | Engineering Labs | boiler with six-sided dials, elbowed pipes |
| Tinkers' Court | gno_thermaplugg | Tinkers Court | six posts with gnomes' faces round his machine |
| Launch Bay | gno_rocket | Launch Bay | orange gantry and the crane's claw |
| Honor's Tomb | smg_mausoleum | Honor's Tomb | violet stone, spires, a beam fallen down the steps |
| Chamber of Atonement | smg_atonement | Chamber of Atonement | hanging cages, stocks, rack, iron maiden |
| Hall of Champions | sma_champions | Hall of Champions | four statues on a curved gallery, blue round windows |
| Training Grounds | sma_training | Training Grounds | butts before plank walls |
| Chapel Gardens | smc_fountain | Chapel Gardens | colossus over a basin of jets |
| The Bone Pile | rfd_boneyard | Bone Pile | a hill of bones, a fire of skulls |
| Khaz'goroth's Seat | uld_altar | Khaz'goroth's Seat | the giant and his hammer on a round green floor |
| Zul'Farrak's stair | zf_stair | Zul'Farrak | lipped storeys, one straight stair |
| Earth Song Falls | mar_falls | Earth Song Falls | spires, falls in two storeys |
| Zaetar's Grave | mar_zaetar | Zaetar's Grave | lone gold tree, a fall either side |
| Vyletongue Seat | mar_satyr | Vyletongue Seat | terrace, winding stair, crimson hangings |
| Foulspore Cavern | mar_noxxion | Foulspore Cavern | blue fungus, green slimes, amber pods |
| Pit of Sacrifice | st_pit | Pit of Sacrifice | eight-sided floor round a black well, carved wall |
| The Black Vault | brd_vault | The Black Vault | two golems before the strongboxes |
| The Mold Foundry | brd_works | Mold Foundry | a dwarf's face pouring metal |
| Hall of Binding | ubrs_binding | Hall of Binding | ramped mound, violet fire |
| Capital Gardens | dmw_pylon, _b, _c | Capital Gardens, Capital Gardens Pylon | crystal over a stone drum, dead trees, glowing caps, arches, gold dancers |
| Stratholme's ziggurats | std_anastari, std_maleki, std_nerub | Stratholme ziggurat, The Slaughter House | ribbed walls, claws over a violet orb |
| Altar of the Blood God | zg_altar | Altar of the Blood God | battered base, skulls along the terrace, masked tower, red siphon horns |
| Temple of Bethekk | zg_panther | Temple of Bethekk | leaning storeys, teal under timber ledges, long railed stair, hipped roof |
| Edge of Madness | zg_madness | Edge of Madness | tooth-shaped standing stones, coiled thorn vines, skull drums, fire |
| The Comb | aqr_comb | The Comb | a hill of pale egg-pods on red honeycombed flesh |
| The Temple Gates | aqt_altar | The Temple Gates | long low front, sun disc in claws, three obelisks |
| Ragnaros's Lair | mc_ragnaros | Ragnaros Lair 2 | crescent isle in the lava, slag running down |

The second look (`scripts/blender/dg_remade2.py`):

| Place | Set pieces | From the pictures | What they show |
|---|---|---|---|
| Blackrock Depths | brd_anvil, brd_ring, brd_lyceum, brd_mould, brd_causeway | Black Anvil, Ring of Law, Lyceum, Mold Foundry, Dark Iron Highway | black iron slab on knotworked steps; a walled pit with barred gates and a grate; the flame among square columns; the chute pouring into its moulds; worn slabs over slow fire |
| Blackrock Spire | lbrs_smolder, lbrs_skitter, lbrs_quarter, ubrs_rookery, ubrs_furnace, ubrs_forge | Skitterweb Tunnels, Hordemar City, The Rookery | teal spiders in violet light, hides stretched on tusks, a glowing iron vat among red eggs, fanged furnaces |
| Scholomance | sch_damned | Hall of the Damned | red chains and hooks, carved slabs, green smoke |
| Stratholme, living | stl_burnt, stl_market, stl_festival, stl_bastion | The Gauntlet, Market Row, Festival Lane, The Scarlet Bastion | timbered houses alight, a ragged awning, sickness burning green, the dry fountain, the gabled stone front |
| Uldaman | uld_warren, uld_crystals, uld_hearth, uld_map | Dig One to Three, Echomok Cavern | purple timbers and planked ramps, square awnings, the sealed stone front half dug out |
| Gnomeregan | gno_clean, gno_dorm, gno_ooze | Clean Zone, The Old Dormitory | a round-headed gate of light, yellow and black barriers, bunks thrown over |
| Wailing Caverns, Blackfathom | wc_falls, bfd_akumai | Crag of the Everliving, Aku'mai's Lair | thin falls off a mossed lip; the hydra in green bronze among dripping rock |

Outland's and Northrend's are in `scripts/blender/dg_remade_far.py`:

| Place | Model (`dg_`) | Picture | What it is |
|---|---|---|---|
| Hellfire Ramparts | hfr_barricade | Hellfire Ramparts | four helmed towers, a pair of tusks hung from each |
| The Blood Furnace | bfu_maker, bfu_vats | fel orc creation, fel orc lab | railed stair under the clawed hood; banded vats on one great pipe |
| Coilfang's engines | ssc_pump, stv_condenser, spn_pump | Coilfang Reservoir | domed cylinders of green steel and bronze, an eye of blue glass, flower lamps |
| Mana-Tombs | mnt_beacon, mnt_portal | Mana Tomb | caged column bursting into shards; the great segmented ring |
| Auchenai Crypts | auc_gate, auc_ossuary, auc_tombs | Auchenai Crypts, Chamber of the Restless, Halls of the Hereafter | horned arch and red fires; hill of long bones; round-ended tomb, hooded stones |
| Sethekk Halls | sth_nests, sth_stolen | Sethekk Halls | huts of leaned branches, strung lamps, violet awning |
| Shadow Labyrinth | shl_tables, shl_bonepile | Shadow Labyrinth | hide awning, rug and fire, violet standards, ghost-lit bowls |
| The Mechanar | mec_crates, mec_console | Manacells Mechanar | cubes of lit glass, a steel claw on each corner; white claws |
| The Botanica | bot_arbour, bot_fountain, bot_tanks, bot_vines, bot_pods | Thalassian trees, Zangar, Red crystals | clawed beds with crystal stubs, golden and crimson trees, giant caps, red crystal spears |
| Gruul's Lair | grl_huts | Gruul's Lair | hide huts, a fringe of bone, tusks through the roof |
| Hyjal Summit | hyj_lodge | Hyjal Summit Night Elf Village | red hall under the great round fan with its owl |
| Utgarde Keep | utk_furnace | Utgarde Keep | the furnace a fanged head with fire in its jaws, iron flues arching off it, knotwork on the timbers |
| Utgarde Pinnacle | utp_ballista, utp_hoard | Harpoon Launcher, Utgarde Pinnacle Treasures | bronze dragon-headed guns on ribbed drums; gold banked on two carved stages, statues, chests, a paved way between |
| The Nexus | nex_axis | The Nexus Art | leaning rune-cut columns, a light in each one's crook, a round window of light |
| Azjol-Nerub | azn_gate | WWI Azjol-Nerub | blue wall, bronze spider door, green lattice windows, small towers and pyramids |
| Ahn'kahet | ahk_altar, ahk_nursery | Fallen Temple, its cocoon | storeys under bronze eaves with horned corners, ember windows, a tongue of web; the cocoon slung between lattices |
| Drak'Tharon Keep | dtk_perch, dtk_serpents | Drak'Tharon Keep | stacked towers, a carved troll's face, red pennants, water running down |
| Violet Hold | vlh_cells, vlh_voidcell, vlh_watercell | Assault on Violet Hold | round-headed panes of starlight, balustrades with violet flames, midnight-blue stone (its floor too) |
| Gundrak | gdk_mammoth | Gundrak | a shaggy mammoth's head in a carved round pool, round tiered towers |
| Halls of Stone | hos_tribunal | Tribunal of Ages | three stone faces, a round carved stage, a triangle of light |
| Halls of Lightning | hol_globe, hol_throne | Terrestrial Watchtower, its throne | a gold-wired globe about a galaxy; steps with a white-lit runner, a ring over the seat, red columns, green gems |
| The Culling of Stratholme | cul_market, cul_festival | Market Row, Festival Lane | navy awning, striped tent, plum cloths, rugs; strings of flags, guild signs, a tree in its box |
| The Forge of Souls | fos_forge, fos_grinder, fos_gate | Forge of Souls, its art | horned iron helms with burning eyes, chains, soul-light poured into a well |
| Pit of Saron | pos_forge, pos_throne, pos_gate | Pit of Saron | a claw holding a blue star, snow-streaked peaks, iron spires and ribs |
| Halls of Reflection | hor_altar, hor_mirror | Frostmourne Chamber, Shadow Throne | the blade over its altar among blades of window; tall blue drapes round a block of ice |
| The Obsidian Sanctum | osa_arrival | Obsidian Sanctum Entrance | two dragons' heads on gold-lit pillars, a stair with a gold round |
| The Eye of Eternity | eye_dial | Eye of Eternity Entrance | carved teal gate, a green whirl, the ramp |
| The Ruby Sanctum | rub_tree, rub_burnt | Ruby Sanctum | black bent trees with small red heads |
