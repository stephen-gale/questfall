// Builds public/models/*.glb from the CC0 model packs shared with Dungeon Healer (KayKit Adventurers and Skeletons,
// Quaternius monsters). Unlike the healer build, each model keeps the clips it needs under their own names, so the
// knight keeps his whole combo, block and dodge set.
//
//   node scripts/build-models.mjs <quaternius raw dir> <KayKit Adventurers dir> <KayKit Skeletons dir> \
//     <KayKit Medieval Hexagon dir> <KayKit Dungeon Remastered dir> <KayKit Forest Nature Pack dir> [keys...]
//
// Scenery (the PROPS list) goes to public/models/props/: trees, rocks and camp bits from Medieval Hexagon, ruins from
// Dungeon Remastered, and every tree, bush, rock and grass tuft from the Forest Nature Pack (as `f_<name>`; the raw zip
// is on `questfall-models` (private)).
//
// Raw Quaternius files are on `questfall-models` (private) under quaternius_monsters/; the KayKit packs are on GitHub. The wolf comes from
// Quaternius's Ultimate Animated Animals (CC0; the glTF folder is on `questfall-models` (private) under
// animals/): point the ANIMALS environment variable at it.
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { copyToDocument, dedup, meshopt, prune, resample, simplify, textureCompress, unpartition, weld } from '@gltf-transform/functions';
import { MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
import { creaseFor, smoothNormals } from './smooth.mjs';
import sharp from 'sharp';
import { readFileSync, statSync } from 'node:fs';
import { addUal, isKayKit, ualFor } from './ual.mjs';
import { HOOFED, bareHooves } from './hoofed.mjs';

const [RAW, ADV, SKEL, HEX, DUN, FOREST] = process.argv.slice(2, 8);
const raw = n => `${RAW}/${n}`;
const animal = n => `${process.env.ANIMALS ?? 'animals'}/glTF/${n}.gltf`;
// Quaternius's Easy Animated Enemy Pack (CC0), on `questfall-models` (private) as easy_enemy/ (FBX, plus glb converted
// with FBX2glTF: npm i fbx2gltf, then FBX2glTF --binary --input X.fbx --output X): point EASY at easy_enemy/glb.
const easy = n => `${process.env.EASY ?? 'easy_enemy/glb'}/${n}.glb`;
// Quaternius's Nature Crops Pack (CC0), the models the swamp uses, on the `models` branch as nature_crops/ (converted
// the same way): point CROPS at nature_crops/glb.
const crop = n => `${process.env.CROPS ?? 'nature_crops/glb'}/${n}.glb`;
// Quaternius's Fantasy Props MegaKit (CC0): the props the game uses are on the `models` branch as props_megakit/ (the
// glTF, their .bin and the trim sheets' base colours; the normal and ORM maps are left out, too heavy for a phone):
// point MEGA at it. Its trim sheets are big, so they're cut to 256 px, lossy.
const mk = n => `${process.env.MEGA ?? 'props_megakit'}/${n}.gltf`;
// Quaternius's Ultimate Nature Pack (CC0): the forest's oaks, birches, pines and willows, dead trees, a stump and a
// log, on the `models` branch as ultimate_nature/ (FBX converted with FBX2glTF): point NATURE at ultimate_nature/glb.
const town = n => `${process.env.TOWN ?? 'medieval_hexagon'}/gltf/buildings/${n}.gltf`, townDeco = n => `${process.env.TOWN ?? 'medieval_hexagon'}/gltf/decoration/props/${n}.gltf`;
const nat = n => `${process.env.NATURE ?? 'ultimate_nature/glb'}/${n}.glb`;
const nats = (key, n, count) => Object.fromEntries(Array.from({ length: count }, (_, k) => [`${key}_${k + 1}`, nat(`${n}_${k + 1}`)]));
const crops = (key, n, count) => Object.fromEntries(Array.from({ length: count }, (_, k) => [`${key}_${k + 1}`, crop(`${n}_${k + 1}`)]));
// KayKit Resource Bits (the zip is on `questfall-models` (private)): point RESOURCE at the unzipped folder.
// KayKit Halloween Bits and Fantasy Weapons Bits (zips on the `models` branch): HALLOWEEN and WEAPONS point at them.
const hw = n => `${process.env.HALLOWEEN ?? 'halloween'}/KayKit_HalloweenBits_1.0_FREE/Assets/gltf/${n}.gltf`;
const fw = n => `${process.env.WEAPONS ?? 'weapons'}/KayKit_FantasyWeaponsBits_1.0_FREE/Assets/gltf/${n}.gltf`;
// Quaternius's LowPoly Medieval Weapons (CC0; the zip on the `models` branch as quaternius_weapons/, converted to the
// Fantasy Weapons' layout by scripts/blender/qweapons.py into quaternius_weapons/glb): point QWEAPONS at it.
// KayKit Adventurers 2.0 (CC0; the zip on the `models` branch): its new weapons and shields, laid out as 1.0's (so held
// as the `aw_` ones): point ADV2 at the unzipped folder.
const adv2 = n => `${process.env.ADV2 ?? 'adventurers2'}/KayKit_Adventurers_2.0_FREE/Assets/gltf/${n}.gltf`;
const qw = n => `${process.env.QWEAPONS ?? 'quaternius_weapons'}/glb/${n}.glb`;
const res = n => `${process.env.RESOURCE ?? 'resource'}/KayKit_ResourceBits_1.0_FREE/Assets/gltf/${n}.gltf`;
// Mobs built in Blender (scripts/blender/*.py), on `questfall-models` (private) as mobs/<name>/<name>.glb, each with every
// KayKit clip: point MOBS at mobs/.
const mob = n => `${process.env.MOBS ?? 'mobs'}/${n}/${n}.glb`;
// Quaternius's Animated Dinosaur Pack (CC0), on the `models` branch as dinosaurs/ (FBX, Blends, and glb converted with
// FBX2glTF as above): point DINOS at dinosaurs/glb.
const dino = n => `${process.env.DINOS ?? 'dinosaurs/glb'}/${n}.glb`;
const DINO_COLOURS = { LightBrown: [0.55, 0.36, 0.18], Brown: [0.3, 0.15, 0.06], DarkBrown: [0.13, 0.06, 0.025], Black: [0.015, 0.015, 0.015], LightYellow: [0.72, 0.58, 0.3],
  Green: [0.12, 0.22, 0.06], LightGreen: [0.34, 0.48, 0.15], Red: [0.5, 0.06, 0.05], Purple: [0.22, 0.09, 0.24] };
const DINO_OWN = { apatosaurus: { Material: [0.42, 0.44, 0.3], Brown: [0.2, 0.26, 0.12] } };
// Quaternius's Pirate Kit (CC0), on `questfall-models` (private) as pirate_kit/ (self-contained glTF): point PIRATE at it.
// The pirate cove's crew, the drowned, the tentacles and Captain Redbrine (each with the weapon the kit gives them), and
// its scenery as `pk_*`.
const pk = n => `${process.env.PIRATE ?? 'pirate_kit'}/glTF/${n}.gltf`;
const adv = n => `${ADV}/addons/kaykit_character_pack_adventures/Characters/gltf/${n}.glb`;
const advAsset = n => `${ADV}/addons/kaykit_character_pack_adventures/Assets/gltf/${n}.gltf`;
const skel = n => `${SKEL}/addons/kaykit_character_pack_skeletons/Characters/gltf/${n}.glb`;
const skelAsset = n => `${SKEL}/addons/kaykit_character_pack_skeletons/Assets/gltf/${n}.gltf`;
const hex = n => `${HEX}/addons/kaykit_medieval_hexagon_pack/Assets/gltf/decoration/${n}.gltf`;
const dun = n => `${DUN}/addons/kaykit_dungeon_remastered/Assets/gltf/${n}.gltf.glb`;

const PROPS = {
  tree_a: hex('nature/tree_single_A'), tree_b: hex('nature/tree_single_B'),
  trees_a_large: hex('nature/trees_A_large'), trees_a_medium: hex('nature/trees_A_medium'), trees_a_small: hex('nature/trees_A_small'),
  trees_b_large: hex('nature/trees_B_large'), trees_b_medium: hex('nature/trees_B_medium'), trees_b_small: hex('nature/trees_B_small'),
  tree_cut: hex('nature/tree_single_A_cut'),
  rock_a: hex('nature/rock_single_A'), rock_b: hex('nature/rock_single_B'), rock_c: hex('nature/rock_single_C'), rock_d: hex('nature/rock_single_D'), rock_e: hex('nature/rock_single_E'),
  mountain: hex('nature/mountain_A_grass_trees'), hill: hex('nature/hills_A_trees'),
  tent: hex('props/tent'), crate: hex('props/crate_A_big'), barrel: hex('props/barrel'), sack: hex('props/sack'),
  fence: hex('../buildings/neutral/fence_wood_straight'), weaponrack: hex('props/weaponrack'), lumber: hex('props/resource_lumber'), flag: hex('props/flag_red'),
  ruin_house: hex('../buildings/neutral/building_destroyed'),
  wall: dun('wall'), wall_broken: dun('wall_broken'), wall_arched: dun('wall_arched'), pillar: dun('pillar'), pillar_dec: dun('pillar_decorated'),
  rubble: dun('rubble_large'), rubble_half: dun('rubble_half'), column: dun('column'), banner: dun('banner_patternA_red'),
  torch: dun('torch_lit'), floor_tile: dun('floor_tile_large'), barrier: dun('barrier'), chest: dun('chest').replace('.gltf.glb', '.glb'),
  bones_sword: dun('sword_shield_broken'),
  // Cave dressing from Resource Bits: ore glinting in the rock, rubble and old timber.
  rb_stone_l: res('Stone_Chunks_Large'), rb_stone_s: res('Stone_Chunks_Small'),
  rb_gold: res('Gold_Nuggets'), rb_silver: res('Silver_Nuggets'), rb_iron: res('Iron_Nuggets'), rb_copper: res('Copper_Nuggets'),
  rb_gold_l: res('Gold_Nugget_Large'), rb_iron_l: res('Iron_Nugget_Large'),
  rb_logs: res('Wood_Log_Stack'), rb_planks: res('Wood_Planks_Stack_Small'), rb_pallet: res('Pallet_Wood'),
  // Bones, skulls, candles and coffins from Halloween Bits, for the skeletons' caves.
  hw_bone_a: hw('bone_A'), hw_bone_b: hw('bone_B'), hw_bone_c: hw('bone_C'), hw_ribcage: hw('ribcage'), hw_skull: hw('skull'),
  hw_skull_candle: hw('skull_candle'), hw_candles: hw('candle_triple'), hw_candle_melted: hw('candle_melted'), hw_coffin: hw('coffin'),
  hw_lantern: hw('lantern_standing'),
  // The graveyard round the crypt's mausoleum.
  hw_crypt: hw('crypt'), hw_grave_a: hw('grave_A'), hw_grave_b: hw('grave_B'), hw_grave_broken: hw('grave_A_destroyed'), hw_gravestone: hw('gravestone'),
  hw_marker_a: hw('gravemarker_A'), hw_marker_b: hw('gravemarker_B'), hw_fence: hw('fence'), hw_fence_broken: hw('fence_broken'), hw_fence_pillar: hw('fence_pillar'),
  hw_dead_l: hw('tree_dead_large'), hw_dead_m: hw('tree_dead_medium'), hw_dead_s: hw('tree_dead_small'), hw_post_lantern: hw('post_lantern'), hw_post_skull: hw('post_skull'),
  // Weapons the warrior can wield (shown in his hand by the weapon he has on).
  fw_sword_a: fw('sword_A'), fw_sword_b: fw('sword_B'), fw_sword_c: fw('sword_C'), fw_sword_d: fw('sword_D'), fw_sword_e: fw('sword_E'),
  // The gear's weapons and shields (src/ui/gearLook.ts picks one per class and type): the rest of Fantasy Weapons Bits,
  // and the Adventurers and Skeletons packs' own weapons and shields.
  fw_spear: fw('spear_A'), fw_halberd: fw('halberd'), fw_shield_a: fw('shield_A'), fw_shield_b: fw('shield_B'), fw_shield_c: fw('shield_C'),
  aw_sword_1h: advAsset('sword_1handed'), aw_sword_2h: advAsset('sword_2handed'), aw_sword_2h_c: advAsset('sword_2handed_color'),
  aw_axe_1h: advAsset('axe_1handed'), aw_axe_2h: advAsset('axe_2handed'), aw_dagger: advAsset('dagger'), // (the Rogue's daggers)
  aw_shield_round: advAsset('shield_round'), aw_shield_square: advAsset('shield_square'), aw_shield_badge: advAsset('shield_badge'), aw_shield_spikes: advAsset('shield_spikes'),
  sk_axe: skelAsset('Skeleton_Axe'), sk_shield_a: skelAsset('Skeleton_Shield_Large_A'), sk_shield_b: skelAsset('Skeleton_Shield_Large_B'),
  // The Archer's: bows and crossbows.
  fw_bow_a: fw('bow_A_withString'), fw_bow_b: fw('bow_B_withString'),
  aw_quiver: advAsset('quiver'), aw_crossbow_1h: advAsset('crossbow_1handed'), aw_crossbow_2h: advAsset('crossbow_2handed'), sk_crossbow: skelAsset('Skeleton_Crossbow'),
  fw_axe_a: fw('axe_A'), fw_axe_b: fw('axe_B'), fw_axe_c: fw('axe_C'), fw_hammer_a: fw('hammer_A'), fw_hammer_b: fw('hammer_B'), fw_hammer_c: fw('hammer_C'),
  // Adventurers 2.0's coloured shields and its bow.
  aw_shield_round_color: adv2('shield_round_color'), aw_shield_square_color: adv2('shield_square_color'), aw_shield_badge_color: adv2('shield_badge_color'), aw_shield_spikes_color: adv2('shield_spikes_color'),
  aw_shield_round_barbarian: adv2('shield_round_barbarian'), kb_bow: adv2('bow_withString'), // (kb_: turned to lie as Fantasy Weapons' bows do, and held as they are)
  // Quaternius's Medieval Weapons, as qw_*.
  qw_sword: qw('sword'), qw_sword_2: qw('sword_2'), qw_sword_big: qw('sword_big'), qw_sword_golden: qw('sword_golden'), qw_claymore: qw('claymore'), qw_dagger: qw('dagger'), qw_dagger_2: qw('dagger_2'), qw_axe: qw('axe'), qw_axe_small: qw('axe_small'), qw_axe_double: qw('axe_double'), qw_hammer_small: qw('hammer_small'), qw_hammer_double: qw('hammer_double'), qw_spear: qw('spear'), qw_scythe: qw('scythe'), qw_bow_wooden: qw('bow_wooden'), qw_bow_wooden2: qw('bow_wooden2'), qw_bow_golden: qw('bow_golden'), qw_bow_evil: qw('bow_evil'), qw_shield_round: qw('shield_round'), qw_shield_round_2: qw('shield_round_2'), qw_shield_heater: qw('shield_heater'), qw_shield_heater_2: qw('shield_heater_2'), qw_shield_celtic_golden: qw('shield_celtic_golden'),
  hw_dirt_grave: hw('floor_dirt_grave'),
  // The swamp: reeds (rice), bamboo, berry bushes, mushrooms, palms, grass, flowers and a vine.
  ...crops('sw_reed', 'Rice', 4), ...crops('sw_bamboo', 'Bamboo', 4), ...crops('sw_bush', 'BushBerries', 4), ...crops('sw_mush', 'Mushroom', 4),
  ...crops('sw_palm', 'PalmTree', 4), ...crops('sw_grass', 'Grass', 4), ...crops('sw_flower', 'Flower', 4), sw_vine: crop('Pumpkin_Crop'),
  // Dressing from the Props MegaKit: crates, barrels and a weapon stand for camps, the cave's wall lanterns, an anvil
  // and chains, the crypt's cages, candle stands and chests, a banner, and a cauldron and pot for the swamp.
  mk_crate: mk('Crate_Wooden'), mk_barrel: mk('Barrel'), mk_weaponstand: mk('WeaponStand'), mk_lantern: mk('Lantern_Wall'), mk_anvil: mk('Anvil'),
  mk_chain: mk('Chain_Coil'), mk_cage: mk('Cage_Small'), mk_candles: mk('CandleStick_Stand'), mk_chest: mk('Chest_Wood'), mk_banner: mk('Banner_1'),
  mk_cauldron: mk('Cauldron'), mk_pot: mk('Pot_1'),
  // The forest's trees (Ultimate Nature Pack).
  ...nats('un_oak', 'CommonTree', 5), ...nats('un_birch', 'BirchTree', 5), ...nats('un_pine', 'PineTree', 5), ...nats('un_willow', 'Willow', 5),
  un_dead_1: nat('CommonTree_Dead_1'), un_dead_2: nat('CommonTree_Dead_2'), un_willow_dead: nat('Willow_Dead_1'), un_stump: nat('TreeStump_Moss'), un_log: nat('WoodLog_Moss'),
  // The town you set out from (the Medieval Hexagon pack's buildings, from the zip on the models branch: `medieval_hexagon/`),
  // in each of its four roof colours, and its walls, gate (doors swung open), corner towers and clutter.
  ...Object.fromEntries(['blue', 'red', 'green', 'yellow'].flatMap(c => [
    ['home_A', 'home_a'], ['home_B', 'home_b'], ['tavern', 'tavern'], ['blacksmith', 'blacksmith'], ['church', 'church'], ['market', 'market'], ['well', 'well'], ['windmill', 'windmill'], ['tower_base', 'tower'], ['lumbermill', 'lumbermill'],
    ['barracks', 'barracks'], ['archeryrange', 'archery'], ['tower_B', 'watch'], ['tower_catapult', 'catapult'],
  ].map(([n, k]) => [`t_${k}_${c}`, town(`${c}/building_${n}_${c}`)]).concat([[`t_flag_${c}`, townDeco(`flag_${c}`)]]))),
  t_wall: town('neutral/wall_straight'), t_gate: town('neutral/wall_straight_gate'), t_gate_shut: town('neutral/wall_straight_gate'), t_fence: town('neutral/fence_wood_straight'), t_stage: town('neutral/building_stage_A'),
  t_barrel: townDeco('barrel'), t_crate: townDeco('crate_A_big'), t_crate_b: townDeco('crate_B_small'), t_sack: townDeco('sack'), t_bucket: townDeco('bucket_water'), t_lumber: townDeco('resource_lumber'), t_crates_long: townDeco('crate_long_A'), t_wheelbarrow: townDeco('wheelbarrow'), t_tent: townDeco('tent'), t_weaponrack: townDeco('weaponrack'), t_target: townDeco('target'), t_stage_b: town('neutral/building_stage_B'),
  // The snowfields: the same pack's snowy pines, oaks, birches, dead trees, rocks, bushes, a stump and a log.
  ...nats('sn_pine', 'PineTree_Snow', 5), sn_oak_1: nat('CommonTree_Snow_1'), sn_oak_3: nat('CommonTree_Snow_3'), sn_birch_1: nat('BirchTree_Snow_1'), sn_birch_2: nat('BirchTree_Snow_2'),
  sn_dead_1: nat('CommonTree_Dead_Snow_1'), sn_dead_3: nat('CommonTree_Dead_Snow_3'), ...nats('sn_rock', 'Rock_Snow', 4), ...nats('sn_bush', 'Bush_Snow', 2), sn_stump: nat('TreeStump_Snow'), sn_log: nat('WoodLog_Snow'),
  // The desert: cacti and dry grass (wheat).
  // The pirate cove: palms, rocks and sea cliffs, shacks, jetties, ships, bones and a pirate's clutter.
  pk_palm_1: pk('Environment_PalmTree_1'), pk_palm_2: pk('Environment_PalmTree_2'), pk_palm_3: pk('Environment_PalmTree_3'),
  ...Object.fromEntries([1, 2, 3, 4, 5].map(k => [`pk_rock_${k}`, pk(`Environment_Rock_${k}`)])), pk_cliff_2: pk('Environment_Cliff2'), pk_cliff_3: pk('Environment_Cliff3'), pk_cliff_4: pk('Environment_Cliff4'),
  pk_house_2: pk('Environment_House2'), pk_house_3: pk('Environment_House3'), pk_dock: pk('Environment_Dock'), pk_dock_broken: pk('Environment_Dock_Broken'), pk_dock_pole: pk('Environment_Dock_Pole'),
  pk_ship_large: pk('Ship_Large'), pk_ship_small: pk('Ship_Small'), pk_bones: pk('Environment_LargeBones'), pk_skulls: pk('Environment_Skulls'),
  pk_anchor: pk('Prop_Anchor'), pk_barrel: pk('Prop_Barrel'), pk_bomb: pk('Prop_Bomb'), pk_bucket: pk('Prop_Bucket'), pk_cannon: pk('Prop_Cannon'), pk_cannonball: pk('Prop_CannonBall'),
  pk_chest: pk('Prop_Chest_Closed'), pk_chest_gold: pk('Prop_Chest_Gold'), pk_coins: pk('Prop_Coins'), pk_goldbag: pk('Prop_GoldBag'), pk_skull: pk('Prop_Skull'),
  ...crops('ds_cactus', 'Cactus', 4), ds_cactus_5: crop('Cactus_Crop'), ...crops('ds_grass', 'Wheat', 4), hw_pumpkin: hw('pumpkin_orange_jackolantern'), hw_pine_o: hw('tree_pine_orange_medium'), hw_pine_y: hw('tree_pine_yellow_medium'),
};
// The Forest Nature Pack: every model except the bare grass meshes and single-sided duplicates.
import { readdirSync } from 'node:fs';
const forestDir = `${FOREST}/KayKit_Forest_Nature_Pack_1.0_FREE/Assets/gltf`;
for (const f of readdirSync(forestDir)) {
  if (!f.endsWith('.gltf') || /_Mesh|Singlesided/i.test(f)) continue;
  PROPS[`f_${f.replace('_Color1.gltf', '').toLowerCase()}`] = `${forestDir}/${f}`;
}
// The gear's weapons and shields after WoW Classic's best-remembered (scripts/blender/weapons.py, on the `models` branch
// as gear_weapons/): point GWEAPONS at it; each gw_<name>.glb there becomes the prop gw_<name>.
const gwDir = process.env.GWEAPONS ?? 'gear_weapons';
if (existsSync(gwDir)) for (const f of readdirSync(gwDir)) if (/^gw_.*\.glb$/.test(f)) PROPS[f.replace('.glb', '')] = `${gwDir}/${f}`;

const MODELS = {
  // The Knight, the Archer and the Mage: KayKit's, their heads reshaped by the shared head (scripts/blender/head.py,
  // which writes mobs/knight, mobs/rogue, mobs/rogue_hooded and mobs/mage): grounded faces, not KayKit's chibi ones.
  knight: {
    src: mob('knight'), drop: ['Badge_Shield', 'Rectangle_Shield', 'Spike_Shield'], // (his off-hand and two-handed swords stay, hidden: where gear's weapons go)
    // His plate, a set per class (scripts/blender/plate.py writes mobs/plate/plate_N.glb): each piece added as a node of
    // its own, plate<N>_<slot>, bound to his skin; the game shows the ones worn (src/ui/gearLook.ts).
    sets: 'plate',
    clips: ['Idle', 'Running_A', '1H_Melee_Attack_Slice_Diagonal', '1H_Melee_Attack_Slice_Horizontal', '1H_Melee_Attack_Chop',
      '1H_Melee_Attack_Stab', '2H_Melee_Attack_Chop', '2H_Melee_Attack_Spin', '2H_Melee_Attack_Slice', '2H_Melee_Attack_Stab', '2H_Melee_Idle',
      'Dualwield_Melee_Attack_Chop', 'Dualwield_Melee_Attack_Slice', 'Dualwield_Melee_Attack_Stab', 'Blocking', 'Block_Hit', 'Block_Attack', 'Dodge_Forward', 'Hit_A', 'Death_A', 'Cheer', 'Sit_Chair_Pose', 'Spellcast_Long'], // (Sit_Chair_Pose: in the saddle; Spellcast_Long: the Hearthstone's cast)
  },
  // The Archer: the Rogue, her hood (from Rogue_Hooded) added as a head of its own, shown with a helm (gearLook.ts).
  // Her knife, off-hand knife and crossbows stay, hidden: where gear's weapons go.
  rogue: {
    src: mob('rogue'), hood: mob('rogue_hooded'), drop: ['Throwable'],
    sets: 'leather', // (her leather, a set per class: scripts/blender/leather.py, mobs/leather/leather_N.glb)
    clips: ['Idle', 'Running_A', '1H_Melee_Attack_Slice_Diagonal', '1H_Melee_Attack_Slice_Horizontal', '1H_Melee_Attack_Chop',
      '1H_Melee_Attack_Stab', 'Dualwield_Melee_Attack_Chop', 'Dualwield_Melee_Attack_Slice', 'Dualwield_Melee_Attack_Stab',
      '2H_Ranged_Shoot', '2H_Ranged_Aiming', '1H_Ranged_Shoot', 'Blocking', 'Block_Hit', 'Dodge_Forward', 'Hit_A', 'Death_A', 'Cheer', 'Sit_Chair_Pose', 'Spellcast_Long'], // (Spellcast_Long: the Hearthstone's cast)
  },
  // The crypt's skeletons, rebuilt WoW-style in Blender on the Skeletons pack's rig (scripts/blender/skeleton*.py): the
  // bare Skeletal Warrior, the armoured Skeletal Guardian (also the Chieftain and his guards), the Archer and the Mage.
  minion: {
    src: mob('skeleton'),
    clips: ['Idle_Combat', 'Running_C', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Hit_B', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons', 'Skeletons_Inactive_Floor_Pose', 'Skeletons_Awaken_Floor'],
  },
  brute: {
    src: mob('skeleton_warrior'),
    clips: ['Idle_Combat', 'Walking_D_Skeletons', '1H_Melee_Attack_Jump_Chop', 'Hit_A', 'Block_Hit', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons', 'Skeletons_Inactive_Floor_Pose', 'Skeletons_Awaken_Floor', 'Taunt'],
  },
  // The wolves: Quaternius's wolf rebuilt WoW-style (hackles, claws, fangs; scripts/blender/oldhounds.py); the red canyons'
  // Coyote is the same model in light brown, and the Silvermane Wolf in silver-white (TINTS in src/ui/models.ts).
  // The bear: a new smooth body grown on Quaternius's wolf rig, all its clips kept (scripts/blender/bear.py).
  // The haunted woods' worgs (a new smooth body on the wolf's rig, scripts/blender/oldhounds.py) and worgen (a new body
  // on KayKit's Barbarian rig, both roles from scripts/blender/oldfiends.py).
  // The haunted woods' plaguehounds (a new smooth body on the wolf's rig, scripts/blender/oldhounds.py): the Plaguelands' darkhounds.
  plaguehound: { src: mob('plaguehound'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  // Moonwood's felhound (a new smooth body on the wolf's rig, scripts/blender/oldhounds.py): parked by the satyrs' fel circle.
  felhound: { src: mob('felhound'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  // WoW's own bodies for mobs that had been lent another's (2026-12-31; which stands where: scripts/campcoats/bodies.txt).
  saberworg: { src: mob('saberworg'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  northghoul: { src: mob('northghoul'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  sandworm: { src: mob('sandworm'), clips: ['Idle', 'Crawl', 'Strike', 'Hit', 'Death'] },
  felimp: { src: mob('felimp'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  grell: { src: mob('grell'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  goblinsapper: { src: mob('goblinsapper'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  outlandraptor: { src: mob('outlandraptor'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  undeadeagle: { src: mob('undeadeagle'), clips: ['Idle', 'Fly', 'Rake', 'Hit', 'Death'] },
  caribou: { src: mob('caribou'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  voidterror: { src: mob('voidterror'), clips: ['Idle', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  marshbasilisk: { src: mob('marshbasilisk'), clips: ['Basilisk_Idle', 'Basilisk_Walk', 'Basilisk_Attack', 'Basilisk_Hit', 'Basilisk_Death'] },
  swarmer: { src: mob('swarmer'), clips: ['Idle', 'Run', 'Slash', 'Hit', 'Death'] },
  firefly: { src: mob('firefly'), clips: ['Stinger_Fly', 'Stinger_Attack', 'Stinger_Hit', 'Stinger_Death'] },
  direfurbolg: { src: mob('direfurbolg'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  taunka: { src: mob('taunka'), clips: ['Idle', 'Running_A', 'Walking_A', '2H_Melee_Attack_Chop', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  dragonguard: { src: mob('dragonguard'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  skelguard: { src: mob('skelguard'), clips: ['Idle_Combat', 'Walking_D_Skeletons', 'Running_C', '1H_Melee_Attack_Jump_Chop', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Hit_B', 'Block_Hit', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons'] },
  bonesoldier_a: { src: mob('bonesoldier_a'), clips: ['Idle_Combat', 'Walking_D_Skeletons', 'Running_C', '1H_Melee_Attack_Jump_Chop', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Hit_B', 'Block_Hit', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons'] },
  bonesoldier_b: { src: mob('bonesoldier_b'), clips: ['Idle_Combat', 'Walking_D_Skeletons', 'Running_C', '1H_Melee_Attack_Jump_Chop', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Hit_B', 'Block_Hit', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons'] },
  bonesoldier_c: { src: mob('bonesoldier_c'), clips: ['Idle_Combat', 'Walking_D_Skeletons', 'Running_C', '1H_Melee_Attack_Jump_Chop', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Hit_B', 'Block_Hit', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons'] },
  bonesoldier_d: { src: mob('bonesoldier_d'), clips: ['Idle_Combat', 'Walking_D_Skeletons', 'Running_C', '1H_Melee_Attack_Jump_Chop', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Hit_B', 'Block_Hit', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons'] },
  worg: { src: mob('worg'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  worgen: { src: mob('worgen'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  worgencaster: { src: `${process.env.MOBS ?? 'mobs'}/worgen/worgencaster.glb`, clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The haunted woods' Mournveil banshees (scripts/blender/oldwilds.py).
  // The crypt fiend: a new body on Quaternius's spider rig, the arms its front legs moved up (scripts/blender/cryptfiend.py).
  cryptfiend: { src: mob('cryptfiend'), clips: ['Cryptfiend_Idle', 'Cryptfiend_Walk', 'Cryptfiend_Attack', 'Cryptfiend_Hit', 'Cryptfiend_Death'] },
  // The gargoyle: a smooth new body on KayKit's Barbarian rig with bat's wings on new bones (scripts/blender/gargoyle.py).
  gargoyle: { src: mob('gargoyle'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  banshee: { src: mob('banshee'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  // Moonwood's Highborne Apparition (a body of light on KayKit's hooded Rogue's rig drawn out tall: scripts/blender/apparition.py).
  // The Rogue Voidwalker (a body of shadow on KayKit's Barbarian's rig, hunched, with a tail of smoke: scripts/blender/voidwalker.py).
  voidwalker: { src: mob('voidwalker'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  apparition: { src: mob('apparition'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  // The big cats: a new lean cat body on the wolf's rig (scripts/blender/oldprowl.py), painted as the jungle's tiger; the
  // panther's navy-black atlas (panther) is swapped in for the panthers (TINTS in src/ui/models.ts).
  // Moonwood's hippogryphs: a raptor's front on a stag's hindquarters, on the dragon kit's winged-quadruped rig
  // (scripts/blender/hippogryph.py) with its five clips.
  hippogryph: { src: mob('hippogryph'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // The harvest golems (scripts/blender/harvestgolem.py, both from one build): the Thresher and the Scarewatch.
  harvestgolem: { src: mob('harvestgolem'), clips: ['Idle', 'Walking_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  harvestwatcher: { src: `${process.env.MOBS ?? 'mobs'}/harvestgolem/harvestwatcher.glb`, clips: ['Idle', 'Walking_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  // The wild plains' maned Savannah Patriarch: the big cat with a mane and a tail tuft (scripts/blender/oldprowl.py).
  lion: { src: mob('lion'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  // The Savannah Huntress: the lions' body without the mane (oldprowl.py writes both; the lions' own head, domed with upright ears).
  lioness: { src: `${process.env.MOBS ?? 'mobs'}/lion/lioness.glb`, clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  // The wild plains' Snickerfang Hyena (scripts/blender/hyena.py): the big cats' road on the wolf's rig, lanky, spotted, crested.
  hyena: { src: mob('hyena'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  tiger: { src: mob('bigcat'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'], tints: ['panther'] },
  // (The haunted woods' Diseased Grizzly: the bear's plagued atlas, bear-plagued, swapped in (TINTS); its sores and gashes by plaguekit.py.)
  // The Druid's Bear and Cat Forms, each race's own, in WoW's five coats (scripts/blender/druidforms.py; which is worn: src/ui/druidForms.ts).
  nebear: { src: mob('nebear'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'], tints: ['nebear-29414', 'nebear-29415', 'nebear-29416', 'nebear-29417'] },
  tabear: { src: mob('tabear'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'], tints: ['tabear-29419', 'tabear-29420', 'tabear-29421', 'tabear-2289'] },
  necat: { src: mob('necat'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'], tints: ['necat-29405', 'necat-29406', 'necat-29407', 'necat-29408'] },
  tacat: { src: mob('tacat'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'], tints: ['tacat-29410', 'tacat-29411', 'tacat-29412', 'tacat-8571'] },
  bear: { src: mob('bear'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'], tints: ['bear-plagued'] },
  wolf: { src: mob('wolf'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'], tints: ['wolf-canyon', 'wolf-silvermane'] },
  // The cave's vermin.
  rat: { src: easy('Rat'), clips: ['Rat_Idle', 'Rat_Run', 'Rat_Attack', 'Rat_Jump', 'Rat_Death'] },
  // The swamp's creatures.
  // The cave's bats (scripts/blender/bat.py): a bat on a rig of its own, always on the wing: huge membrane wings held
  // high, tall cupped ears, a pug snout and a gaping mouth of fangs, a dark mane; its pallid palette (bat-pallid)
  // swapped in for the pale nightwings (TINTS).
  bat: { src: mob('bat'), clips: ['Idle', 'Fly', 'Bite', 'Hit', 'Death'], tints: ['bat-pallid'] },
  // The snakes: bodies, rigs and clips of their own (scripts/blender/serpent.py adder|serpent).
  snake: { src: mob('adder'), clips: ['Adder_Idle', 'Adder_Slither', 'Adder_Strike', 'Adder_Hit', 'Adder_Death'] },
  serpent: { src: mob('serpent'), clips: ['Serpent_Idle', 'Serpent_Slither', 'Serpent_Strike', 'Serpent_Hit', 'Serpent_Death'] },
  frog: { src: easy('Frog'), clips: ['Frog_Idle', 'Frog_Jump', 'Frog_Attack', 'Frog_Death'] },
  // The spiders, on Quaternius's Easy Enemy spider rig (scripts/blender/spider.py): the Green Recluse and the Wildthorn Lurker.
  // The thunder lizard: a new smooth body on Quaternius's bull rig, its clips kept (scripts/blender/thunderlizard.py).
  thunderlizard: { src: mob('thunderlizard'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  // The kodo: a new smooth body on Quaternius's bull rig, its clips kept (scripts/blender/kodo.py).
  // (The herd's other coats, kodo-ochre/slate/seafoam/violet/umber, swapped in (TINTS: Steve 2026-12-20, mixed herds).)
  kodo: { src: mob('kodo'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'], tints: ['kodo-ochre', 'kodo-slate', 'kodo-seafoam', 'kodo-violet', 'kodo-umber'] },
  // The basilisk: a new six-legged body, neck, jaw and tail on the spider rig (scripts/blender/basilisk.py).
  basilisk: { src: mob('basilisk'), clips: ['Basilisk_Idle', 'Basilisk_Walk', 'Basilisk_Attack', 'Basilisk_Hit', 'Basilisk_Death'] },
  // The pirate cove's makrura (a new smooth lobster-man on KayKit's Barbarian rig, both roles from scripts/blender/makrura.py).
  makrura: { src: mob('makrura'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  makrurabrute: { src: `${process.env.MOBS ?? 'mobs'}/makrura/makrurabrute.glb`, clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The snapjaw turtle: a new body and spiked shell on the wolf rig (scripts/blender/turtle.py).
  turtle: { src: mob('turtle'), clips: ['Idle', 'Walk', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  // The crab: a body and rig of its own (scripts/blender/oldbugs.py).
  crab: { src: mob('crab'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // The scorpid: a new body and tail on the spider rig (scripts/blender/scorpid.py).
  // The crocolisk: a body, rig and clips of its own (scripts/blender/crocolisk.py, on the dragon kit).
  // The Elder Diemetradon: the crocolisk's road (scripts/blender/sailback.py, on the dragon kit).
  sailback: { src: mob('sailback'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  crocolisk: { src: mob('crocolisk'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // The silithids: the drone on the spider rig (scripts/blender/silithid.py drone), the reaver and colossus on their own (oldbugs.py), and the wasp rig (silithid_wasp.py).
  silithid: { src: mob('silithid'), clips: ['Silithid_Idle', 'Silithid_Walk', 'Silithid_Attack', 'Silithid_Hit', 'Silithid_Death'] },
  silithidreaver: { src: mob('silithidreaver'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  silithidwasp: { src: mob('silithidwasp'), clips: ['Stinger_Fly', 'Stinger_Attack', 'Stinger_Hit', 'Stinger_Death'] },
  scorpid: { src: mob('scorpid'), clips: ['Scorpid_Idle', 'Scorpid_Walk', 'Scorpid_Attack', 'Scorpid_Hit', 'Scorpid_Death'] },
  spider: { src: `${process.env.MOBS ?? 'mobs'}/spider/spider.glb`, clips: ['Spider_Idle', 'Spider_Walk', 'Spider_Attack', 'Spider_Jump', 'Spider_Death'] },
  spiderlurker: { src: `${process.env.MOBS ?? 'mobs'}/spider/spiderlurker.glb`, clips: ['Spider_Idle', 'Spider_Walk', 'Spider_Attack', 'Spider_Jump', 'Spider_Death'] },
  tarantula: { src: `${process.env.MOBS ?? 'mobs'}/rares/raretarantula.glb`, clips: ['Spider_Idle', 'Spider_Walk', 'Spider_Attack', 'Spider_Jump', 'Spider_Death'] }, // (rarebugs.py tarantula)
  // From Quaternius's Ultimate Monsters: the desert's cactus creatures.
  // People of the old world (scripts/blender/oldfolk.py): the Defias, Syndicate and Dune bandits here, their kin further down.
  woodbandit: { src: mob('woodbandit'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  footpad: { src: mob('footpad'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bandit: { src: mob('bandit'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  banditmage: { src: mob('banditmage'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  shadowmage: { src: mob('shadowmage'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The Scarlet Enclave's (2026-12-26; scripts/blender/enclavefolk.py, enclavehorse.py).
  fleetdefender: { src: mob('fleetdefender'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  scarletinfantry: { src: mob('scarletinfantry'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  scarletmarksman: { src: mob('scarletmarksman'), clips: ['Idle', 'Running_A', '2H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  scarletmedic: { src: mob('scarletmedic'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  scarletminer: { src: mob('scarletminer'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  scarletpeasant: { src: mob('scarletpeasant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  valroth: { src: mob('valroth'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  scarletcaptain: { src: mob('scarletcaptain'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  mustang: { src: mob('mustang'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  havenhorse: { src: mob('havenhorse'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  crusader: { src: mob('crusader'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  inquisitor: { src: mob('inquisitor'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  buccaneer: { src: mob('buccaneer'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  magus: { src: mob('magus'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  ogre: { src: raw('big__Orc.gltf'), clips: ['Idle', 'Walk', 'Weapon', 'HitReact', 'Death'] },
  // The snowfields' creatures: snowlings (Ultimate Monsters' little yeti), ice wolves (the animals pack's husky), frost
  // raiders (the character pack's viking) and yetis.
  // More of the wilds (Ultimate Monsters and the animals pack): wild stags on their own, the cave's oozes and mushnubs, the swamp's fishmen and the crypt's ghosts.
  // The newer areas' (Ultimate Monsters, the characters and the animals packs): the dragon peaks' whelps, drakes and
  // golems; the haunted woods' witches; the wild plains' bulls; the jungle's tribesmen, monkrooses, birbs
  // and armabees. Their bosses are these grown big.
  // The dragon peaks' fire elementals (scripts/blender/elemental.py fire|magma on KayKit's Barbarian rig; mobs/elemental on
  // the models branch): the Burning Exile (type id golemling) and the Molten War Golem (golem).
  golemling: { src: `${process.env.MOBS ?? 'mobs'}/elemental/ember.glb`, clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  // The red canyons' Cliff Giant (a mountain giant): a smooth stone body on the Barbarian's rig (scripts/blender/giant.py).
  baelgar: { src: mob('baelgar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] }, // (giant.py: Magmus's too)
  giant: { src: mob('giant'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  rockelemental: { src: `${process.env.MOBS ?? 'mobs'}/elemental/rockelemental.glb`, clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] }, // (the cave's: elemental.py earth)
  waterelemental: { src: `${process.env.MOBS ?? 'mobs'}/elemental/waterelemental.glb`, clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] }, // (the cove's: elemental.py water)
  airelemental: { src: `${process.env.MOBS ?? 'mobs'}/elemental/airelemental.glb`, clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] }, // (the desert's: elemental.py air)
  golem: { src: `${process.env.MOBS ?? 'mobs'}/elemental/magma.glb`, clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The Infernal (scripts/blender/infernal.py: boulders held by fel fire on the Barbarian's rig; mobs/infernal on the models branch).
  infernal: { src: mob('infernal'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The wild plains' boars (scripts/blender/oldboars.py on the pack's bull; mobs/boar on the models branch).
  // (The haunted woods' Plagued Swine: the boar's plagued atlas, boar-plagued, swapped in (TINTS).)
  boar: { src: mob('boar'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'], tints: ['boar-plagued'] },
  // The wild plains' tallgrass striders (plainstriders; scripts/blender/strider.py on Quaternius's velociraptor rig, a
  // smooth new body; mobs/strider on the models branch).
  strider: { src: mob('strider'), clips: ['Idle', 'Run', 'Peck', 'Hit', 'Death'] },
  // Moonwood's stags, rebuilt WoW-style (scripts/blender/stag.py on the pack's stag rig; mobs/stag on the models branch).
  // The borer worms (scripts/blender/borer.py: all new, on a rig of their own; mobs/borer on the models branch), slate, and their red, teal and green coats by zone.
  borer: { src: mob('borer'), clips: ['Idle', 'Crawl', 'Strike', 'Hit', 'Death'], tints: ['borer-red', 'borer-teal', 'borer-green'] },
  // The lashers (scripts/blender/lasher.py: all new, on a rig of their own; mobs/lasher on the models branch), crimson, and their green and gold coats by zone.
  lasher: { src: mob('lasher'), clips: ['Idle', 'Creep', 'Lash', 'Hit', 'Death'], tints: ['lasher-green', 'lasher-gold'] },
  // The wyverns (scripts/blender/wyvern.py on the gryphon's rig and clips; mobs/wyvern on the models branch).
  wyvern: { src: mob('wyvern'), clips: ['Idle', 'Run', 'Strike', 'Hit', 'Death'] },
  // The threshadon (scripts/blender/threshadon.py, its own rig and clips; mobs/threshadon on the models branch), teal, and its olive and green coats by zone.
  threshadon: { src: mob('threshadon'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['threshadon-murk', 'threshadon-green'] },
  // The scarab (scripts/blender/scarab.py, its own rig and clips; mobs/scarab on the models branch), black and red, and the Spires' yellow and blue.
  scarab: { src: mob('scarab'), clips: ['Idle', 'Run', 'Slash', 'Hit', 'Death'], tints: ['scarab-spire'] },
  // Northrend's vrykul (scripts/blender/vrykul.py) and great beasts (scripts/blender/northbeasts.py), mobs/<name> on the models branch.
  vrykul: { src: mob('vrykul'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  vrykulmaiden: { src: mob('vrykulmaiden'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Death_A'] },
  vrykulseer: { src: mob('vrykulseer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  vargul: { src: mob('vargul'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kvaldir: { src: mob('kvaldir'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  mammoth: { src: mob('mammoth'), clips: ['Idle', 'Walk', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  mammothcalf: { src: mob('mammothcalf'), clips: ['Idle', 'Walk', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  rhino: { src: mob('rhino'), clips: ['Idle', 'Walk', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  shoveltusk: { src: mob('shoveltusk'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  // Northrend's second batch (scripts/blender/magnataur.py, nerubian.py, northfolk.py, protodrake.py), mobs/<name> on the models branch.
  magnataur: { src: mob('magnataur'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  nerubian: { src: mob('nerubian'), clips: ['Nerubian_Idle', 'Nerubian_Walk', 'Nerubian_Attack', 'Nerubian_Hit', 'Nerubian_Death'] },
  geist: { src: mob('geist'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  valkyr: { src: mob('valkyr'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  wolvar: { src: mob('wolvar'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  gorloc: { src: mob('gorloc'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  protodrake: { src: mob('protodrake'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // Outland's (scripts/blender/out*.py, drake.py), mobs/<name> on the models branch.
  felorc: { src: mob('felorc'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  felorccaster: { src: mob('felorccaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  bloodelf: { src: mob('bloodelf'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bloodelfcaster: { src: mob('bloodelfcaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  demonhunter: { src: mob('demonhunter'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  arakkoa: { src: mob('arakkoa'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  arakkoamage: { src: mob('arakkoamage'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  ethereal: { src: mob('ethereal'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  etherealcaster: { src: mob('etherealcaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  broken: { src: mob('broken'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  brokenseer: { src: mob('brokenseer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  ganarg: { src: mob('ganarg'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  moarg: { src: mob('moarg'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  terrorfiend: { src: mob('terrorfiend'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  voidwraith: { src: mob('voidwraith'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  rockflayer: { src: mob('rockflayer'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  fungalgiant: { src: mob('fungalgiant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  colossus: { src: mob('colossus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ravager: { src: mob('ravager'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  helboar: { src: mob('helboar'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  clefthoof: { src: mob('clefthoof'), clips: ['Idle', 'Walk', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  talbuk: { src: mob('talbuk'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  elekk: { src: mob('elekk'), clips: ['Idle', 'Walk', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  windroc: { src: mob('windroc'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  warpstalker: { src: mob('warpstalker'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  netherray: { src: mob('netherray'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  netherdrake: { src: mob('netherdrake'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  sporebat: { src: mob('sporebat'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  marshstrider: { src: mob('marshstrider'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  moth: { src: mob('moth'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // The waters' and shores' own (scripts/blender/shorefolk.py; the seal's form is `lionseal`).
  frenzy: { src: mob('frenzy'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  shark: { src: mob('shark'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  eel: { src: mob('eel'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  seal: { src: mob('lionseal'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  beholder: { src: mob('beholder'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  tuskarr: { src: mob('tuskarr'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // Outland's dungeons' lords (scripts/blender/outbosses.py; shaffar: outfolk.py; vazruden, on Nazan: drake.py).
  vazruden: { src: mob('nazan'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  kelidan: { src: mob('kelidan'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  kargath: { src: mob('kargath'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  maladaar: { src: mob('maladaar'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  kalithresh: { src: mob('kalithresh'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  murmur: { src: mob('murmur'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  warpsplinter: { src: mob('warpsplinter'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  skyriss: { src: mob('skyriss'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kaelthas: { src: mob('kaelthas'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  pathaleon: { src: mob('pathaleon'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  ikiss: { src: mob('ikiss'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  shaffar: { src: mob('shaffar'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // Northrend's dungeons' lords (scripts/blender/northbosses.py; sjonnir: northhalls.py; anubarak, tharonja: northlords.py; the dragons: dragon.py).
  keristrasza: { src: mob('keristrasza'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  eregos: { src: mob('eregos'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  malygos: { src: mob('malygos'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  cyanigosa: { src: mob('cyanigosa'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  anubarak: { src: mob('anubarak'), clips: ['Idle', 'Walk', 'Attack', 'Hit', 'Death'] },
  tharonja: { src: mob('tharonja'), clips: ['Idle', 'Fly', 'Bite', 'Breath', 'Hit', 'Death'] },
  ingvar: { src: mob('ingvar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ymiron: { src: mob('ymiron'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  galdarah: { src: mob('galdarah'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  sjonnir: { src: mob('sjonnir'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  loken: { src: mob('loken'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  malganis: { src: mob('malganis'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  trialknight: { src: mob('trialknight'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  devourer: { src: mob('devourer'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  tyrannus: { src: mob('tyrannus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  marwyn: { src: mob('marwyn'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  felreaver: { src: mob('felreaver'), clips: ['Idle', 'Walking_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  doomwalker: { src: mob('doomwalker'), clips: ['Idle', 'Walking_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  durn: { src: mob('durn'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  grulloc: { src: mob('grulloc'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // Five of the rare elites' that no ordinary mob is (docs/rares.md): the core hound, Ahn'Qiraj's obsidian guardian and great silithid, the man'ari, the mana wyrm.
  corehound: { src: mob('corehound'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  silithidcolossus: { src: mob('silithidcolossus'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  manawyrm: { src: mob('manawyrm'), clips: ['Idle', 'Fly', 'Bite', 'Breath', 'Hit', 'Death'] },
  anubisath: { src: mob('anubisath'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  eredar: { src: mob('eredar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  dragonhawk: { src: mob('dragonhawk'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // Northrend's own bodies in place of recoloured ones (northmen.py; borer.py's jormungar), mobs/<name> on the models branch.
  irondwarf: { src: mob('irondwarf'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ironrunner: { src: mob('ironrunner'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  drakkari: { src: mob('drakkari'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  drakkarioracle: { src: mob('drakkarioracle'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  frostgiant: { src: mob('frostgiant'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  jormungar: { src: mob('jormungar'), clips: ['Idle', 'Crawl', 'Strike', 'Hit', 'Death'] },
  // Northrend's third batch (frostwyrm.py, revenant.py, acherus.py, outbeasts.py's ram), mobs/<name> on the models branch.
  frostwyrm: { src: mob('frostwyrm'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  stormrevenant: { src: mob('stormrevenant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  stonerevenant: { src: mob('stonerevenant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  flamerevenant: { src: mob('flamerevenant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  waterrevenant: { src: mob('waterrevenant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  deathknight: { src: mob('deathknight'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ram: { src: mob('ram'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  // Outland's dungeons' own (outhalls.py: the peoples and golems; outdens.py: the beasts and horrors), mobs/<name> on the models branch.
  auchenai: { src: mob('auchenai'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  auchenaipriest: { src: mob('auchenaipriest'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  wretched: { src: mob('wretched'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  durnholde: { src: mob('durnholde'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  shivarra: { src: mob('shivarra'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  doomguard: { src: mob('doomguard'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  tempestgolem: { src: mob('tempestgolem'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['tempestgolem-orange', 'tempestgolem-green'] },
  bogstrok: { src: mob('bogstrok'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['bogstrok-red'] },
  boglurker: { src: mob('boglurker'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  spore: { src: mob('spore'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] }, flamespitter: { src: mob('flamespitter'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  runegiant: { src: mob('runegiant'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  fenray: { src: mob('fenray'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  underbat: { src: mob('underbat'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  frayer: { src: mob('frayer'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['frayer-white', 'frayer-gold'] },
  proteanhorror: { src: mob('proteanhorror'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['proteanhorror-black'] },
  deathwatcher: { src: mob('deathwatcher'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['deathwatcher-violet', 'deathwatcher-tan'] },
  warhound: { src: mob('warhound'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  // Northrend's dungeons' own (northhalls.py; the crusher: northlords.py), mobs/<name> on the models branch.
  ymirjar: { src: mob('ymirjar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ymirjarseer: { src: mob('ymirjarseer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  ironvrykul: { src: mob('ironvrykul'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  runeconstruct: { src: mob('runeconstruct'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  irongiant: { src: mob('irongiant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  faceless: { src: mob('faceless'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['faceless-violet'] },
  diretroll: { src: mob('diretroll'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  fleshgiant: { src: mob('fleshgiant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  argent: { src: mob('argent'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  argentpriest: { src: mob('argentpriest'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  soulreaper: { src: mob('soulreaper'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  centrifuge: { src: mob('centrifuge'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  crusher: { src: mob('crusher'), clips: ['Idle', 'Walk', 'Attack', 'Hit', 'Death'] },
  eck: { src: mob('eck'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] }, // (lairbeasts.py)
  ruinsdweller: { src: mob('ruinsdweller'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] }, // (outdens.py)
  // The Molten Core's and Blackwing Lair's (scripts/blender/corefolk.py; talonwing: dragonspawn.py).
  flamewaker: { src: mob('flamewaker'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Spellcast_Shoot', 'Hit_A', 'Death_A'], tints: ['flamewaker-lucifron', 'flamewaker-gehennas', 'flamewaker-shazzrah', 'flamewaker-sulfuron', 'flamewaker-majordomo'] },
  moltengiant: { src: mob('moltengiant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['moltengiant-golemagg'] },
  slaglord: { src: mob('slaglord'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['slaglord-gharr'] },
  talonguard: { src: mob('talonguard'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  drakos: { src: mob('drakos'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] }, // (dragonspawn.py's overlord)
  talonwing: { src: mob('talonwing'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ragnarros: { src: mob('ragnaros'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  magmadarr: { src: mob('magmadar'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  chromaggos: { src: mob('chromaggus'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  vaelastrass: { src: mob('vaelastrasz'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  valithria: { src: mob('valithria'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death', 'Sleep'] },
  nefarion: { src: mob('nefarian'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  onyxea: { src: mob('onyxia'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // Zul'Gurub's (scripts/blender/gurubfolk.py, mandokir.py) and Ahn'Qiraj's (qirajifolk.py, qirajihive.py, obsidian.py).
  witheredmistress: { src: mob('withered'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  hakkarr: { src: mob('hakkar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  arlokk: { src: mob('arlokk'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  wushoolay: { src: mob('wushoolay'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  jindoo: { src: mob('jindo'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  mandokirr: { src: mob('mandokir'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  qirajiwarrior: { src: mob('qirajiwarrior'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['qirajiwarrior-gladiator', 'qirajiwarrior-rajaxx', 'qirajiwarrior-captain'] },
  swarmguard: { src: mob('swarmguard'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['swarmguard-needler', 'swarmguard-sartura'] },
  mindslayer: { src: mob('mindslayer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'], tints: ['mindslayer-brainwasher', 'mindslayer-skeram'] },
  veknilosh: { src: mob('veknilash'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  veklorr: { src: mob('veklor'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  obsidian: { src: mob('obsidian'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['obsidian-moam'] },
  kurinnax: { src: mob('sandreaver'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['sandreaver-fankriss'] },
  buruu: { src: mob('hornbeetle'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['hornbeetle-vem', 'hornbeetle-kri', 'hornbeetle-yauj'] },
  ayamis: { src: mob('greatwasp'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['greatwasp-huhuran'] },
  ourro: { src: mob('ouro'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  cthunn: { src: mob('cthun'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  eyetentacle: { src: mob('eyetentacle'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  clawtentacle: { src: mob('clawtentacle'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['clawtentacle-flesh'] },
  // Naxxramas's (scripts/blender/naxxflesh.py, naxxfolk.py, naxxbeasts.py).
  patchwerck: { src: mob('patchwerk'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['patchwerk-golem', 'patchwerk-retcher'] },
  grobulus: { src: mob('grobbulus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  feugenn: { src: mob('feugen'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'], tints: ['feugen-stalagg', 'feugen-monstrosity'] },
  thadius: { src: mob('thaddius'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  naxcult: { src: mob('naxcult'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'], tints: ['naxcult-acolyte'] },
  faerlinna: { src: mob('faerlina'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  nothh: { src: mob('noth'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  heigann: { src: mob('heigan'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'], tints: ['heigan-gothik'] },
  razuvius: { src: mob('razuvious'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kelthuzadd: { src: mob('kelthuzad'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  necroknight: { src: mob('necroknight'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  naxxcaptain: { src: mob('dkcaptain'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bonyconstruct: { src: mob('bonyconstruct'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  glutt: { src: mob('gluth'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  maexna: { src: mob('maexxna'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  unholyaxe: { src: mob('unholyaxe'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  cavalier: { src: mob('cavalier'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  korthaz: { src: mob('horsemankor'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  blaumeuxx: { src: mob('horsemanbla'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  zelliek: { src: mob('horsemanzel'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  rivendair: { src: mob('horsemanriv'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // Karazhan's, Gruul's Lair's and Magtheridon's Lair's (scripts/blender/karafolk.py, outraids.py, naxxbeasts.py).
  attumenn: { src: mob('attumen'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  moroess: { src: mob('moroes'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  maidenvirtue: { src: mob('maiden'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  romullo: { src: mob('romulo'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  julianne: { src: mob('julianne'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['julianne-dorothee', 'julianne-patron', 'julianne-hostess', 'julianne-valet'] },
  phantomman: { src: mob('phantomman'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['phantomman-attendant', 'phantomman-valet'] },
  oldcrone: { src: mob('crone'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  strawman: { src: mob('strawman'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  tinhead: { src: mob('tinhead'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  roarlion: { src: mob('roar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  shadearan: { src: mob('aran'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  illhooff: { src: mob('illhoof'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  homunculus: { src: mob('homunculus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  spectralcharger: { src: mob('spectralcharger'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  arcaneguard: { src: mob('arcaneguard'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'], tints: ['arcaneguard-curator'] },
  malchezzar: { src: mob('malchezaar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  blackhande: { src: mob('blackhand'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  maulgarr: { src: mob('maulgar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  hellwarder: { src: mob('warder'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  hellchanneler: { src: mob('channeler'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  dragonturtle: { src: mob('dragonturtle'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  lynx: { src: mob('lynx'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  warbear: { src: mob('warbear'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  nexuslord: { src: mob('nexuslord'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  eternityscion: { src: mob('eternityscion'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  powerspark: { src: mob('powerspark'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  titankeeper: { src: mob('titankeeper'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  tendris: { src: mob('tendris'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  techbot: { src: mob('techbot'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  steamrigger: { src: mob('steamrigger'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  compactbot: { src: mob('compactbot'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  mechagnome: { src: mob('mechagnome'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  arachnobot: { src: mob('arachnobot'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  bomberbot: { src: mob('bomberbot'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  crushtentacle: { src: mob('crushtentacle'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  constellation: { src: mob('constellation'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  leafent: { src: mob('leafent'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  snobold: { src: mob('snobold'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  champwarrior: { src: mob('champwarrior'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  champwarlock: { src: mob('champwarlock'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  champpaladin: { src: mob('champpaladin'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  champrogue: { src: mob('champrogue'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  champpriest: { src: mob('champpriest'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  thedamned: { src: mob('thedamned'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  throneservant: { src: mob('throneservant'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  cultzealot: { src: mob('cultzealot'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  cultadherent: { src: mob('cultadherent'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  plaguegnome: { src: mob('plaguegnome'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  pusthorror: { src: mob('pusthorror'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bloodknight: { src: mob('bloodknight'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  darkmage: { src: mob('darkmage'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  tactician: { src: mob('tactician'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bonewhelp: { src: mob('bonewhelp'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  fleshbeast: { src: mob('fleshbeast'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['fleshbeast-greater'] },
  // Serpentshrine, the Eye and Hyjal's (scripts/blender/tempestfolk.py, tempestbeasts.py, bossbrutes.py).
  vashj: { src: mob('vashj'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  karathress: { src: mob('karathress'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  leotheras: { src: mob('leotheras'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  solarian: { src: mob('solarian'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  capernian: { src: mob('capernian'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  sanguinar: { src: mob('sanguinar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  thaladred: { src: mob('thaladred'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  telonicus: { src: mob('telonicus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  akilzon: { src: mob('akilzon'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  nalorakk: { src: mob('nalorakk'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  janalai: { src: mob('janalai'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  halazzi: { src: mob('halazzi'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  malacrass: { src: mob('malacrass'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  zuljin: { src: mob('zuljin'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kalecgos: { src: mob('kalecgos'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  sathrovarr: { src: mob('sathrovarr'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  brutallus: { src: mob('brutallus'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // The Blood Elves' and Draenei's first zones' (scripts/blender/mistbosses.py).
  zulmarosh: { src: mob('zulmarosh'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  darkhan: { src: mob('darkhan'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  sironas: { src: mob('sironas'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  alythess: { src: mob('alythess'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Spellcast_Shoot', 'Hit_A', 'Death_A'], tints: ['alythess-sacrolash'] },
  muru: { src: mob('muru'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  entropius: { src: mob('entropius'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kiljaeden: { src: mob('kiljaeden'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  sartharion: { src: mob('sartharion'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  flamewatcher: { src: mob('flamewatcher'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  stormwatcher: { src: mob('stormwatcher'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  icewatcher: { src: mob('icewatcher'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  stonewatcher: { src: mob('stonewatcher'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  baltharus: { src: mob('baltharus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  halion: { src: mob('halion'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  leviathan: { src: mob('leviathan'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  razorscale: { src: mob('razorscale'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  xt: { src: mob('xt'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kologarn: { src: mob('kologarn'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  auriaya: { src: mob('auriaya'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  hodir: { src: mob('hodir'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  thorim: { src: mob('thorim'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  freya: { src: mob('freya'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  mimiron: { src: mob('mimiron'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  vezax: { src: mob('vezax'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  algalon: { src: mob('algalon'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  yoggsaron: { src: mob('yoggsaron'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  gortok: { src: mob('gortok'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gormok: { src: mob('gormok'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  icehowl: { src: mob('icehowl'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  jaraxxus: { src: mob('jaraxxus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gorgrim: { src: mob('gorgrim'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  fjola: { src: mob('fjola'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  eydis: { src: mob('eydis'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  marrowgar: { src: mob('marrowgar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  deathwhisper: { src: mob('deathwhisper'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  overlord: { src: mob('overlord'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  saurfang: { src: mob('saurfang'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  festergut: { src: mob('festergut'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['festergut-rotface'] },
  putricide: { src: mob('putricide'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  valanar: { src: mob('valanar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['valanar-keleseth', 'valanar-taldaram'] },
  lanathel: { src: mob('lanathel'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  sindragosa: { src: mob('sindragosa'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  lichking: { src: mob('lichking'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  najentus: { src: mob('najentus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  supremus: { src: mob('supremus'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  akama: { src: mob('akama'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'], tints: ['akama-shade'] },
  teron: { src: mob('teron'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gurtogg: { src: mob('gurtogg'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gathios: { src: mob('gathios'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  zerevor: { src: mob('zerevor'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  malande: { src: mob('malande'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  veras: { src: mob('veras'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  illidan: { src: mob('illidan'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  reliquary: { src: mob('reliquary'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  archimonde: { src: mob('archimonde'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kazrogal: { src: mob('kazrogal'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  lurkerbelow: { src: mob('lurker'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  alar: { src: mob('alar'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  magtheridonn: { src: mob('magtheridon'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['magtheridon-azgalor'] },
  // The Earthen and the sea giants (scripts/blender/hulk.py; mobs/earthen and mobs/seagiant on the models branch).
  earthen: { src: mob('earthen'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  seagiant: { src: mob('seagiant'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The Lost Ones (scripts/blender/hulk.py; mobs/lostone on the models branch).
  lostone: { src: mob('lostone'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The Barrens' giraffes, Blackrock Depths' hounds and Dire Maul's arcane remnants (giraffe.py, firehound.py, elemental.py arcane).
  giraffe: { src: mob('giraffe'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  firehound: { src: mob('firehound'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  arcaneelemental: { src: mob('arcaneelemental'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  // Gnomeregan's machines (scripts/blender/gnomebots.py; mobs/gnometank, gnomestrider and gnomebot on the models branch).
  gnometank: { src: mob('gnometank'), clips: ['Idle', 'Run', 'Slam', 'Hit', 'Death'] },
  gnomestrider: { src: mob('gnomestrider'), clips: ['Idle', 'Run', 'Peck', 'Hit', 'Death'] },
  gnomebot: { src: mob('gnomebot'), clips: ['Idle', 'Walking_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The war golems (scripts/blender/wargolem.py on the Barbarian's rig; mobs/wargolem on the models branch), copper, and their iron, stone and black coats by zone.
  wargolem: { src: mob('wargolem'), clips: ['Idle', 'Walking_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['wargolem-iron', 'wargolem-stone', 'wargolem-black'] },
  // The Barrens' zhevras (scripts/blender/zhevra.py on the pack's horse rig; mobs/zhevra on the models branch).
  zhevra: { src: mob('zhevra'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  stag: { src: mob('stag'), clips: ['Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death'] },
  // The raptors (scripts/blender/raptor.py): Quaternius's velociraptor stood up and rebuilt the old world's way (a big
  // horned head with a gaping jaw, feathers, beads, wraps, sickle claws, stripes); violet for the red canyons, its
  // jungle palette (raptor-jungle) swapped in for the jungle's velociraptors (TINTS in src/ui/models.ts).
  // The gryphon (scripts/blender/gryphon.py): eagle before, lion behind, on a rig of its own with its own clips.
  scourgegryphon: { src: mob('scourgegryphon'), clips: ['Idle', 'Run', 'Strike', 'Hit', 'Death'] }, // (the Death Knights' flight master's: never fought)
  gryphon: { src: mob('gryphon'), clips: ['Idle', 'Run', 'Strike', 'Hit', 'Death'] },
  // The desert's carrion birds (scripts/blender/vulture.py): a vulture on a rig of its own, hovering on huge wings, a bald
  // red head over a cream ruff, long banded legs; its roc palette (vulture-roc) swapped in for the rocs (TINTS).
  // The red canyons' wind serpents (scripts/blender/windserpent.py): an upright winged serpent on a rig of its own, a
  // crowned head, wings of big scale-feathers; the elders' lilac palette (windserpent-cloud) swapped in (TINTS).
  windserpent: { src: mob('windserpent'), clips: ['Idle', 'Fly', 'Bite', 'Breath', 'Hit', 'Death'], tints: ['windserpent-cloud'] },
  // The red canyons' chimaeras (scripts/blender/chimaera.py): two heads, a black mane, broad gold wings, a rig of its own.
  chimaera: { src: mob('chimaera'), clips: ['Idle', 'Fly', 'Bite', 'Hit', 'Death'] },
  // Moonwood's owls (scripts/blender/owl.py): the vulture's kind of bird rig, a smooth body grown from soft blobs, a big
  // round head with a pale face, glowing eyes, white brows, an amber beak, snowy barred plumage (one type, Steve 2026-12-15).
  // Moonwood's faerie dragons (scripts/blender/faeriedragon.py): a little lizard on butterfly wings, its own rig, always
  // on the wing.
  faerie: { src: mob('faerie'), clips: ['Idle', 'Fly', 'Bite', 'Cast', 'Hit', 'Death'] },
  owl: { src: mob('owl'), clips: ['Idle', 'Fly', 'Rake', 'Hit', 'Death'] },
  // The jungle's pterrordaxes (scripts/blender/pterrordax.py): a pterrordax on a rig of its own, always on the wing:
  // great tan membrane wings on one long finger, a long toothy beak gaping, a tall swept-back crest; one type, orange.
  pterrordax: { src: mob('pterrordax'), clips: ['Idle', 'Fly', 'Bite', 'Hit', 'Death'] },
  // The red canyons' chimaeras (scripts/blender/chimaera.py): two heads, a black mane, broad gold wings, a rig of its own.
  chimaera: { src: mob('chimaera'), clips: ['Idle', 'Fly', 'Bite', 'Hit', 'Death'] },
  vulture: { src: mob('vulture'), clips: ['Idle', 'Fly', 'Rake', 'Hit', 'Death'], tints: ['vulture-roc'] },
  raptor: { src: mob('raptor'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['raptor-jungle'] },
  // The jungle's devilsaur (scripts/blender/devilsaur.py): Quaternius's T-rex reared up and rebuilt the old world's
  // way (a huge sculpted head on a new Jaw bone, bone spikes down the spine, orange with black tiger stripes). Kept
  // under the trex key the jungle's camps already use.
  trex: { src: mob('devilsaur'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] },
  // The swamp's oozes (scripts/blender/ooze.py): a skull-crowned mound on a rig of its own; the Black Ooze is its atlas in black.
  // The carrion grubs (scripts/blender/grub.py): a fat segmented maggot on a rig of its own; the Carrion Devourer is its
  // atlas in amber, drawn bigger.
  grub: { src: mob('grub'), clips: ['Idle', 'Crawl', 'Bite', 'Hit', 'Death'], tints: ['grub-devourer'] },
  ooze: { src: mob('ooze'), clips: ['Idle', 'Walk', 'Slam', 'Hit', 'Death'], tints: ['ooze-tar'] },
  // The mounts (scripts/blender/mounts.py): each beast with both its sets of tack, and its coats as tints (small ones: `lossy`).
  mount_horse: { src: mob('mount_horse'), clips: ['Idle', 'Gallop'], lossy: true, tints: ['chestnut', 'black', 'palomino', 'white', 'pinto'].map(c => `mount-horse-${c}`) },
  mount_ram: { src: mob('mount_ram'), clips: ['Idle', 'Gallop'], lossy: true, tints: ['grey', 'brown', 'black', 'frost', 'war', 'storm', 'dun'].map(c => `mount-ram-${c}`) },
  mount_sabre: { src: mob('mount_sabre'), clips: ['Idle', 'Gallop'], lossy: true, tints: ['night', 'frost', 'spotted', 'mist', 'storm', 'snow', 'war', 'winter'].map(c => `mount-sabre-${c}`) },
  mount_wolf: { src: mob('mount_wolf'), clips: ['Idle', 'Gallop'], lossy: true, tints: ['timber', 'brown', 'silver', 'black'].map(c => `mount-wolf-${c}`) },
  // The companions that are WoW's own babies (scripts/blender/babies.py, frosty.py); the hatchlings' coats are pet-<name>.
  baby_cub: { src: mob('baby_cub'), clips: ['Sit', 'Gallop'], lossy: true },
  baby_corepup: { src: mob('baby_corepup'), clips: ['Idle', 'Gallop'], lossy: true },
  baby_hatchling: { src: mob('baby_hatchling'), clips: ['Idle', 'Run'], lossy: true, tints: ['razormaw', 'leaping', 'deviate', 'darting', 'razzashi', 'ravasaur', 'gundrak'].map(c => `pet-${c}`) },
  baby_bananas: { src: mob('baby_bananas'), clips: ['Knuckles', 'Running_A'], lossy: true },
  baby_oozeling: { src: mob('baby_oozeling'), clips: ['Idle', 'Walk'], lossy: true },
  baby_frosty: { src: mob('baby_frosty'), clips: ['Idle', 'Run'], lossy: true },
  mount_raptor: { src: mob('mount_raptor'), clips: ['Idle', 'Run'], lossy: true, tints: ['violet', 'green', 'turquoise', 'red', 'olive', 'orange', 'black', 'moss'].map(c => `mount-raptor-${c}`) },
  mount_strider: { src: mob('mount_strider'), clips: ['Idle', 'Run'], lossy: true, tints: ['blue', 'green', 'bare', 'lime', 'white', 'yellow', 'black'].map(c => `mount-strider-${c}`) },
  mount_charger: { src: mob('mount_charger'), clips: ['Idle', 'Gallop'], lossy: true },
  // (the warlocks' two are made and painted whole by scripts/blender/felsteed.py)
  mount_fel: { src: mob('mount_fel'), clips: ['Idle', 'Gallop'], lossy: true, tints: ['mount-fel-dread'] },
  mount_bones: { src: mob('mount_bones'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_kodo: { src: mob('mount_kodo'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_tank: { src: mob('mount_tank'), clips: ['Silithid_Idle', 'Silithid_Walk'], lossy: true },
  // (scripts/mounts/coats.py paints the other coats of these)
  mount_hawkstrider: { src: mob('mount_hawkstrider'), clips: ['Idle', 'Run'], lossy: true },
  mount_elekk: { src: mob('mount_elekk'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_talbuk: { src: mob('mount_talbuk'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_mammoth: { src: mob('mount_mammoth'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_bear: { src: mob('mount_bear'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_warbear: { src: mob('mount_warbear'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_dreadhorse: { src: mob('mount_dreadhorse'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_invincible: { src: mob('mount_invincible'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_celestial: { src: mob('mount_celestial'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_zhevra: { src: mob('mount_zhevra'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_rhino: { src: mob('mount_rhino'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_rooster: { src: mob('mount_rooster'), clips: ['Idle', 'Run'], lossy: true },
  mount_ravenlord: { src: mob('mount_ravenlord'), clips: ['Idle', 'Run'], lossy: true },
  mount_turtle: { src: mob('mount_turtle'), clips: ['Idle', 'Gallop'], lossy: true },
  mount_gryphon: { src: mob('mount_gryphon'), clips: ['Idle', 'Run'], lossy: true },
  mount_wyvern: { src: mob('mount_wyvern'), clips: ['Idle', 'Run'], lossy: true },
  mount_hippogryph: { src: mob('mount_hippogryph'), clips: ['Idle', 'Run'], lossy: true },
  mount_dragonhawk: { src: mob('mount_dragonhawk'), clips: ['Idle', 'Run'], lossy: true },
  mount_netherray: { src: mob('mount_netherray'), clips: ['Idle', 'Run'], lossy: true },
  mount_netherdrake: { src: mob('mount_netherdrake'), clips: ['Idle', 'Run'], lossy: true },
  mount_drake: { src: mob('mount_drake'), clips: ['Idle', 'Run'], lossy: true },
  mount_protodrake: { src: mob('mount_protodrake'), clips: ['Idle', 'Run'], lossy: true },
  mount_frostwyrm: { src: mob('mount_frostwyrm'), clips: ['Idle', 'Run'], lossy: true },
  mount_scourgegryphon: { src: mob('mount_scourgegryphon'), clips: ['Idle', 'Run'], lossy: true },
  mount_alar: { src: mob('mount_alar'), clips: ['Idle', 'Run'], lossy: true },
  mount_bike: { src: mob('mount_bike'), clips: ['Idle', 'Run'], lossy: true },
  mount_rocket: { src: mob('mount_rocket'), clips: ['Idle', 'Run'], lossy: true },
  mount_shark: { src: mob('mount_shark'), clips: ['Idle', 'Run'], lossy: true },
  mount_copter: { src: mob('mount_copter'), clips: ['Idle', 'Run'], lossy: true },
  mount_carpet: { src: mob('mount_carpet'), clips: ['Idle', 'Run'], lossy: true },
  mount_broom: { src: mob('mount_broom'), clips: ['Idle', 'Run'], lossy: true },
  mount_mimiron: { src: mob('mount_mimiron'), clips: ['Idle', 'Run'], lossy: true },
  // The Mountain Yeti: a new smooth body on KayKit's Barbarian rig, every clip kept (scripts/blender/yeti.py).
  // The jungle's Mistvale Gorilla and Silverback: a new smooth body on KayKit's Barbarian rig (scripts/blender/gorilla.py).
  gorilla: { src: mob('gorilla'), clips: ['Unarmed_Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  silverback: { src: mob('silverback'), clips: ['Unarmed_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  yeti: { src: mob('yeti'), clips: ['Idle', 'Walking_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // Each area's boss (from Ultimate Monsters): the cave's Sporeking, the swamp's Bog Tyrant, the desert's Sand Reaver and
  // the snowfields' Rime Fiend. (The forest's Chieftain and the crypt's Lich are the skeleton warrior and mage, grown.)
  // The dragon peaks' harpies: scripts/blender/oldwilds.py.
  // The pirate cove's (the Pirate Kit's characters, each with the weapon it comes with): corsairs (Anne, a double axe),
  // finbacks (Sharky), reef brutes (Mako), drowned sailors and headless gunners (its two skeletons), the sea tentacle,
  // and Captain Redbrine (Captain Barbarossa, his parrot on his shoulder), grown big as the boss.
  tentacle: { src: pk('Characters_Tentacle'), clips: ['Tentacle_Idle', 'Tentacle_Attack', 'Tentacle_Poke'] },
  // The dragon peaks' dragons, built in Blender from new geometry on a rig of their own (scripts/blender/dragonkit.py:
  // whelp.py, drake.py, dragon.py), with their own clips; the dragon is the Ember Wyrm. And the drakonid: KayKit's
  // Barbarian rebuilt with a dragon's head, a crest of horns, gold pauldrons, a tail and a glaive (drakonid.py).
  ...Object.fromEntries([['whelp', 'whelp'], ['drake', 'drake'], ['wyrm', 'dragon']].map(([k, n]) => [k, { src: mob(n), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] }])),
  // The dragonspawn (scripts/blender/dragonspawn.py: three forms, a new four-legged body on KayKit's Barbarian rig); their
  // flights' colours swapped in (TINTS in src/ui/models.ts).
  ...Object.fromEntries([['dragonspawn', 'Idle', '1H_Melee_Attack_Chop'], ['wyrmkin', 'Idle', 'Spellcast_Shoot'], ['scalebane', '2H_Melee_Idle', '2H_Melee_Attack_Chop']]
    .map(([k, idle, hit]) => [k, { src: `${process.env.MOBS ?? 'mobs'}/dragonspawn/${k}.glb`, clips: [idle, 'Running_A', hit, 'Hit_A', 'Death_A'], tints: ['red', 'blue', 'black'].map(f => `${k}-${f}`) }])),
  // The Highbough Wilds' gnolls (scripts/blender/oldbeasts.py): with a hyena's head, a mane and a hump, hunched
  // (scripts/blender/gnoll.py); the Spirithowler and Mauler built on him (gnoll_mystic.py, gnoll_brute.py).
  // The Highbough Wilds' orc warbands (scripts/blender/oldkin.py): the Blackrock Grunt (axe and shield) and the Orc
  // Doomcaller (the warlock: robe, skull staff, shadow bolts).
  orc: { src: mob('orc'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  orccaster: { src: mob('orccaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // Moonwood's night elves: KayKit's Rogue (the Eldreth Seether) and hooded Rogue (the Druid of the Fang) rebuilt in Blender with
  // long ears, violet skin and their kit (scripts/blender/oldwilds.py).
  // The two sides' town guards (scripts/blender/garrison.py; garrison.ts).
  guardhuman: { src: mob('guardhuman'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bowhuman: { src: mob('bowhuman'), clips: ['Idle', 'Running_A', '2H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  knight_goblin: { src: mob('knight_goblin'), clips: ['Idle'] }, // (the Goblin body that kin.ts holds the Goblins to)
  // (the smaller dungeons' other bosses: dungeonmen.py)
  jandice: { src: mob('jandice'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  marduk: { src: mob('marduk'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  krastinov: { src: mob('krastinov'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  alexei: { src: mob('alexei'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  illucia: { src: mob('illucia'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  galford: { src: mob('galford'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  lethtendris: { src: mob('lethtendris'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kalendris: { src: mob('kalendris'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  malicia: { src: mob('malicia'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  malor: { src: mob('malor'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  maleki: { src: mob('maleki'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  illyanna: { src: mob('illyanna'), clips: ['Idle', 'Running_A', '1H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  willey: { src: mob('willey'), clips: ['Idle', 'Running_A', '1H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  immolthar: { src: mob('immolthar'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  gargolmar: { src: mob('gargolmar'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  nethekurse: { src: mob('nethekurse'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  porung: { src: mob('porung'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  vorpil: { src: mob('vorpil'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  sepethrea: { src: mob('sepethrea'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  sarannis: { src: mob('sarannis'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  freywinn: { src: mob('freywinn'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  lieutenantdrake: { src: mob('lieutenantdrake'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  skarloc: { src: mob('skarloc'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  selin: { src: mob('selin'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  omrogg: { src: mob('omrogg'), clips: ['Idle', 'Walking_A', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  blackheart: { src: mob('blackheart'), clips: ['Idle', 'Walking_A', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  mennu: { src: mob('mennu'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  muselek: { src: mob('muselek'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  tavarok: { src: mob('tavarok'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  omor: { src: mob('omor'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  hellmaw: { src: mob('hellmaw'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  themaker: { src: mob('themaker'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gyrokill: { src: mob('gyrokill'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ironhand: { src: mob('ironhand'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  anzu: { src: mob('anzu'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  skadi: { src: mob('skadi'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  skarvald: { src: mob('skarvald'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bjarngrim: { src: mob('bjarngrim'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  svala: { src: mob('svala'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  epoch: { src: mob('epoch'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['epoch-varos', 'epoch-deja'] },
  sladran: { src: mob('sladran'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  xevozz: { src: mob('xevozz'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  volkhan: { src: mob('volkhan'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  garfrost: { src: mob('garfrost'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  krikthir: { src: mob('krikthir'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'], tints: ['krikthir-nadox'] },
  amanitar: { src: mob('amanitar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ormorok: { src: mob('ormorok'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['ormorok-krystallus'] },
  moragg: { src: mob('moragg'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'], tints: ['moragg-broggok', 'moragg-shirrak'] },
  lavanthor: { src: mob('lavanthor'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] },
  dalronn: { src: mob('dalronn'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  kolurg: { src: mob('kolurg'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  stoutbeard: { src: mob('stoutbeard'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  telestra: { src: mob('telestra'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  urom: { src: mob('urom'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  jedoga: { src: mob('jedoga'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  moorabi: { src: mob('moorabi'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  eadric: { src: mob('eadric'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  paletress: { src: mob('paletress'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  alerius: { src: mob('alerius'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ambrose: { src: mob('ambrose'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  colosos: { src: mob('colosos'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  jaelyne: { src: mob('jaelyne'), clips: ['Idle', 'Running_A', '2H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  lana: { src: mob('lana'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  mokra: { src: mob('mokra'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  eressea: { src: mob('eressea'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  runok: { src: mob('runok'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  zultore: { src: mob('zultore'), clips: ['Idle', 'Running_A', '2H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  visceri: { src: mob('visceri'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  bronjahm: { src: mob('bronjahm'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  krick: { src: mob('krick'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  falric: { src: mob('falric'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gerstahn: { src: mob('gerstahn'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  grebmar: { src: mob('grebmar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gorosh: { src: mob('gorosh'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  stilgiss: { src: mob('stilgiss'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  fineous: { src: mob('fineous'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  hurley: { src: mob('hurley'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ribbly: { src: mob('ribbly'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  plugger: { src: mob('plugger'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  voone: { src: mob('voone'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  zigris: { src: mob('zigris'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  goraluk: { src: mob('goraluk'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  rend: { src: mob('rend'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  loregrain: { src: mob('loregrain'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  argelmach: { src: mob('argelmach'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  doomrel: { src: mob('doomrel'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  voshgajin: { src: mob('voshgajin'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  angerforge: { src: mob('angerforge'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  vishas: { src: mob('vishas'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  loksey: { src: mob('loksey'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  fairbanks: { src: mob('fairbanks'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  mograine: { src: mob('mograine'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  galgann: { src: mob('galgann'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  antusul: { src: mob('antusul'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  theka: { src: mob('theka'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  zumrah: { src: mob('zumrah'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  nekrum: { src: mob('nekrum'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  sezzziz: { src: mob('sezzziz'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  velratha: { src: mob('velratha'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  jammalan: { src: mob('jammalan'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ironaya: { src: mob('ironaya'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  celebras: { src: mob('celebras'), clips: ['Idle', 'Running_A', 'Throw', '1H_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  hakkaravatar: { src: mob('hakkaravatar'), clips: ['Idle', 'Fly', 'Bite', 'Breath', 'Hit', 'Death'] }, // (windserpent.py)
  jergosh: { src: mob('jergosh'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  anacondra: { src: mob('anacondra'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  cobrahn: { src: mob('cobrahn'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  pythas: { src: mob('pythas'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  serpentis: { src: mob('serpentis'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  smite: { src: mob('smite'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  silverlaine: { src: mob('silverlaine'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  springvale: { src: mob('springvale'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  lorgusjett: { src: mob('lorgusjett'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  kelris: { src: mob('kelris'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  targorr: { src: mob('targorr'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  deepfury: { src: mob('deepfury'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  dextren: { src: mob('dextren'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  greenskin: { src: mob('greenskin'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  jargba: { src: mob('jargba'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ramtusk: { src: mob('ramtusk'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  guarddwarf: { src: mob('guarddwarf'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gundwarf: { src: mob('gundwarf'), clips: ['Idle', 'Running_A', '2H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  guardgnome: { src: mob('guardgnome'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  magegnome: { src: mob('magegnome'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  guardhighelf: { src: mob('guardhighelf'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  bowhighelf: { src: mob('bowhighelf'), clips: ['Idle', 'Running_A', '2H_Ranged_Shoot', 'Hit_A', 'Death_A'] },
  guardorc: { src: mob('guardorc'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  shamanorc: { src: mob('shamanorc'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  guardtauren: { src: mob('guardtauren'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  shamantauren: { src: mob('shamantauren'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  guarddeathless: { src: mob('guarddeathless'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  nightelf: { src: mob('nightelf'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Death_A'] },
  nightelfdruid: { src: mob('nightelfdruid'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // Moonwood's furbolgs: hunched bear-folk (oldbeasts.py), a club for the Ravage, a totem staff with a green
  // crystal for the Totemcaller (scripts/blender/furbolg.py builds both).
  // Moonwood's Grovewild dryads: KayKit's Rogue from the waist up on a fawn's body (scripts/blender/oldhoof.py); the
  // Thornguard is hers in moss green (g-dryadthorn, scripts/guardian_tints.py).
  dryad: { src: mob('dryad'), clips: ['Idle', 'Running_A', 'Throw', '1H_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  // Moonwood's Bleakheart satyrs: goat legs, ibex horns and claws on KayKit's Barbarian (scripts/blender/satyr.py builds
  // all three roles).
  // The succubus (the Succubus): KayKit's Rogue with bat wings, horns, hooves, a tail and a whip, the wings',
  // tail's and lash's motion keyed into her clips (scripts/blender/oldwilds.py).
  // The felguard (the Felguard): a horned blue demon in blood-red plate, with back
  // spines and a great axe (scripts/blender/oldfiends.py).
  // The dreadlord (the Dreadlord): KayKit's Barbarian as a nathrezim, bat wings on new bones keyed into
  // his clips, swept horns, dark teal plate, goat legs, long claws (scripts/blender/oldfiends.py).
  dreadlord: { src: mob('dreadlord'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  felguard: { src: mob('felguard'), clips: ['2H_Melee_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  succubus: { src: mob('succubus'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Death_A'] },
  satyr: { src: mob('satyr'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  // The moonkin: scripts/blender/oldhides.py, both roles from one script.
  moonkin: { src: mob('moonkin'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'], tints: ['moonkin-owlbeast'] }, // (and the Primitive Owlbeast's red-and-black atlas)
  ...Object.fromEntries(['moonkin_nightelf', 'moonkin_tauren'].map(k => [k, { src: mob(k), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] }])), // (the Faction Champions' Druids: oldhides.py)
  moonkincaster: { src: mob('moonkincaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The Imp: the Barbarian's rig, a head, horns, ears, claws, a fur kilt, a tail and fire of its own (scripts/blender/imp.py).
  imp: { src: mob('imp'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  satyrcaster: { src: mob('satyrcaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The Twilight's Hammer (scripts/blender/duskhammer.py on the Defias's human.blend; mobs/dusk_zealot and dusk_doomsayer on the models branch).
  duskzealot: { src: mob('duskzealot'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  duskdoomsayer: { src: mob('duskdoomsayer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  pactwarlock: { src: mob('pactwarlock'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  pactenforcer: { src: mob('pactenforcer'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  satyrrogue: { src: mob('satyrrogue'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  furbolg: { src: mob('furbolg'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['furbolg-deadwood'] },
  furbolgshaman: { src: mob('furbolgshaman'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The crypt's and the haunted woods' dead: the zombie (Rotting Dead), KayKit's Barbarian with the Knight's bare head,
  // rotted, and the Skeletons pack's shamble (scripts/blender/oldkin.py); the ghoul (Rotting Ghoul), the Barbarian
  // rebuilt gaunt and hunched with a head of his own, an underbite, long claws (scripts/blender/oldkin.py).
  zombie: { src: mob('zombie'), clips: ['Idle', 'Walking_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The abominations (scripts/blender/abomination.py, both from one build): the Stitched Horror (cleaver, hook, a third
  // arm) and the Bile Spewer (bile).
  // The Unliving Mossflayer (scripts/blender/oldtrolls.py): a risen troll of the Mossrot tribe.
  mossflayer: { src: mob('mossflayer'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  abomination: { src: mob('abomination'), clips: ['Idle', 'Walking_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  abomspewer: { src: `${process.env.MOBS ?? 'mobs'}/abomination/abomspewer.glb`, clips: ['Idle', 'Walking_A', 'Throw', 'Hit_A', 'Death_A'] },
  ghoul: { src: mob('ghoul'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Slice', 'Hit_A', 'Death_A'] },
  // The snowfields' leper gnomes: KayKit's Barbarian rebuilt in Blender, small and sickly green, with goggles, huge
  // ears and a spanner (scripts/blender/oldkin.py); the Sparkwright built on him.
  gnome: { src: mob('gnome'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  sparkwright: { src: mob('sparkwright'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  radguard: { src: mob('radguard'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Slice_Diagonal', 'Hit_A', 'Death_A'] }, // (the radguard: gnome_defender.py)
  gnoll: { src: mob('gnoll'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  gnollmystic: { src: mob('gnollmystic'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The haunted woods' deathless: the risen dead on KayKit's rig, one script for all three (scripts/blender/forsaken.py):
  // the warden (the Knight, helmed, a cleaver), the plaguebrewer (the Mage's robe let down, a hood, vials, a flask to throw)
  // and the deathstalker (the Rogue, hooded, two daggers). Their eyes, vials and flask glow (materials whose names end _glow).
  gravewarden: { src: mob('gravewarden'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  deathstalker: { src: mob('deathstalker'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  plaguebrewer: { src: mob('plaguebrewer'), clips: ['Idle', 'Running_A', 'Throw', 'Hit_A', 'Death_A'] },
  // The Scholomance Necromancer (scripts/blender/necromancer.py): the Mage in a black robe to the ground, a tall pointed hat,
  // the Knight's head, a high collar, spiked pauldrons and a staff with a glowing green crystal (necromancer_glow).
  necromancer: { src: mob('necromancer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  gnollbrute: { src: mob('gnollbrute'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  vancleeve: { src: mob('vancleeve'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  herod: { src: mob('herod'), clips: ['2H_Melee_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  arugal: { src: mob('arugal'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  drakkisath: { src: mob('drakkisath'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/dragonspawn.py, general)
  thredd: { src: mob('thredd'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  caliph: { src: mob('caliph'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  nathanos: { src: mob('nathanos'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  doane: { src: mob('doane'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  whitemane: { src: mob('whitemane'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  gandling: { src: mob('gandling'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  gathilzog: { src: mob('gathilzog'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  nekrosk: { src: mob('nekrosk'), clips: ['2H_Melee_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  kromzer: { src: mob('kromzer'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  mugthul: { src: mob('mugthul'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer', 'Walking_A'] }, // (scripts/blender/oldchiefs.py)
  gordokk: { src: mob('gordokk'), clips: ['2H_Melee_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer', 'Walking_A'] }, // (scripts/blender/oldchiefs.py)
  taragamon: { src: mob('taragamon'), clips: ['2H_Melee_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldterrors.py)
  helculer: { src: mob('helculer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldlords.py)
  thalnus: { src: mob('thalnus'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldterrors.py)
  ukorz: { src: mob('ukorz'), clips: ['2H_Melee_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  charlgah: { src: mob('charlgah'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  thaurisson: { src: mob('thaurisson'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  tortheldrim: { src: mob('tortheldrim'), clips: ['Idle', 'Running_A', 'Dualwield_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  araj: { src: mob('araj'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer', 'Idle_Combat', 'Running_C', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons'] }, // (scripts/blender/bossbrutes.py)
  amnennar: { src: mob('amnennar'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer', 'Idle_Combat', 'Running_C', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons'] }, // (scripts/blender/bossbrutes.py)
  kazzek: { src: mob('kazzek'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldterrors.py)
  azrethok: { src: mob('azrethok'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldterrors.py)
  thermaplugg: { src: mob('thermaplugg'), clips: ['Unarmed_Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A', 'Cheer', 'Walking_A'] }, // (scripts/blender/oldterrors.py)
  hexx: { src: mob('hexx'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  omen: { src: mob('omen'), clips: ['Idle', 'Walk', 'Gallop', 'Attack', 'Idle_HitReact_Left', 'Death'] }, // (scripts/blender/oldterrors.py)
  akumei: { src: mob('akumei'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] }, // (scripts/blender/bossbeasts.py)
  archaedus: { src: mob('archaedus'), clips: ['2H_Melee_Idle', 'Walking_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldterrors.py)
  theradris: { src: mob('theradris'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/bossbrutes.py)
  rivendere: { src: mob('rivendere'), clips: ['Idle', 'Run', 'Bite', 'Hit', 'Death'] }, // (scripts/blender/naxxbeasts.py)
  hogger: { src: mob('hogger'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A', 'Cheer'] }, // (scripts/blender/oldchiefs.py)
  drakonid: { src: mob('drakonid'), clips: ['2H_Melee_Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'], tints: ['drakonid-black'] },
  // The drakonids' caster, the same script with `caster`: a hood, a tabard and a staff with a burning orb.
  drakonidcaster: { src: mob('drakonidcaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'], tints: ['drakonidcaster-black'] },
  // The Dark Iron dwarves (scripts/blender/oldkin.py).
  ironguard: { src: mob('ironguard'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  firebinder: { src: mob('firebinder'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  harpy: { src: mob('harpy'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The pirate cove's naga: KayKit's Knight rebuilt in Blender on a serpent's tail, with fins, shell pauldrons and a
  // trident (scripts/blender/naga.py); the tail sways on bones of its own, keyed into these clips.
  // The swamp's murlocs: hunched frog-fish folk (oldhides.py), with a fishing spear
  // (scripts/blender/murloc.py); their caster, the Tideseer, built on it with a clam-topped staff (murloc_caster.py).
  murloc: { src: mob('murloc'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  tideseer: { src: mob('tideseer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The wild plains' centaurs: KayKit's Barbarian from the waist up on a horse's body of its own, its legs on new bones
  // keyed into these clips (scripts/blender/oldhoof.py).
  centaur: { src: mob('centaur'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // Their caster, the windseer: the Rogue from the waist up on the same horse, a staff with a storm orb (oldhoof.py).
  centaurcaster: { src: mob('centaurcaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // Their brute, the ironhoof: red cap, cuirass, peytral and shin plates and a great warhammer (oldhoof.py).
  centaurbrute: { src: mob('centaurbrute'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The cave's kobolds: a rat's head, a candle on it, a tail and a pickaxe,
  // hunched (scripts/blender/oldbeasts.py).
  kobold: { src: mob('kobold'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The kobolds' caster (oldbeasts.py): a staff with a glowing crystal.
  // The cave's troggs and their geomancer (scripts/blender/oldbeasts.py).
  trogg: { src: mob('trogg'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  troggcaster: { src: mob('troggcaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  rockcaller: { src: mob('rockcaller'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The wild plains' quillbacks: a hunched boar-folk brute with a crest of
  // quills, tusks, hooves and a thorn club (scripts/blender/oldhides.py), and their earthcaller in a black robe worked in gold with a
  // burning torch.
  // The Grimtotem tauren (Classic's hostile Grimtotem): charcoal-furred bull-folk with a bone-white painted face, great
  // horns, dreadlocks and a painted totem maul (scripts/blender/oldhides.py), and their spiritcaller in a
  // banded violet robe with a wand.
  tauren: { src: mob('tauren'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  taurencaster: { src: mob('taurencaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  quilboar: { src: mob('quilboar'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  earthcaller: { src: mob('earthcaller'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  naga: { src: mob('naga'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Stab', 'Hit_A', 'Death_A'] },
  // The naga's casters: the Naga with a staff and orbs, a fin hood and a kelp skirt (scripts/blender/naga_caster.py,
  // run on naga.blend); its orbs glow (a material whose name ends _glow).
  // The harpies' casters: the Harpy in storm violet with a crown of plumes and glowing sparks (scripts/blender/harpy_caster.py,
  // run on harpy.blend; the sparks and charm a material whose name ends _glow).
  // The trolls: KayKit's Barbarian rig and clips, lanky and hunched, a troll's head of their own (scripts/blender/oldtrolls.py,
  // which writes all three roles from one body): the headhunter with a spear, the axe thrower, the witch doctor with a
  // mask and a staff whose charm glows. One atlas for all three; the forest and sand tribes' atlases are written beside
  // the models as webp and swapped in by the game (TINTS in src/ui/models.ts).
  troll: { src: mob('troll'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  trollaxe: { src: mob('trollaxe'), clips: ['Idle', 'Running_A', 'Throw', 'Hit_A', 'Death_A'] },
  // The ogres (scripts/blender/oldhides.py): the Bruiser and the two-headed Twinmage.
  ogre: { src: mob('ogre'), clips: ['Idle', 'Walking_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  ogremage: { src: mob('ogremage'), clips: ['Idle', 'Walking_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  trollhexer: { src: mob('trollhexer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // Each tribe a people of its own (scripts/blender/oldtrolls.py): forest, sand, ice and the risen woods' cannibals.
  foresttroll: { src: mob('foresttroll'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  foresttrollaxe: { src: mob('foresttrollaxe'), clips: ['Idle', 'Running_A', 'Throw', 'Hit_A', 'Death_A'] },
  foresttrollhexer: { src: mob('foresttrollhexer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  sandtroll: { src: mob('sandtroll'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  sandtrollhexer: { src: mob('sandtrollhexer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  icetroll: { src: mob('icetroll'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  icetrollhexer: { src: mob('icetrollhexer'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  mosscannibal: { src: mob('mosscannibal'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  harpycaster: { src: mob('harpycaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  nagacaster: { src: mob('nagacaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The jungle's dinosaurs. They come out of FBX2glTF part metal and near black: matte, and coloured afresh by their
  // materials' names (each a little its own: a purple-frilled triceratops). (The
  // apatosaurus's death clip is named the stegosaurus's in the pack: renamed.)
  // The goblins (scripts/blender/goblin.py, goblin_caster.py, goblin_bruiser.py): KayKit's Barbarian rebuilt in Blender
  // as a big-eared, hook-nosed goblin prospector with a pickaxe, his fireslinger (a fireball in hand, goggles, bombs) and
  // his bruiser (iron pauldrons and breastplate, a spiked mace and a buckler).
  goblin: { src: mob('goblin'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  goblincaster: { src: mob('goblin_caster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The jungle's tar beasts (scripts/blender/tarbeast.py, Un'Goro's tar beast on the Barbarian's rig; a spare bog-beast atlas).
  // The moss flayer (tarbeast.py with FORM=flayer: the bog beast plated in crimson bark), the Highbough Wilds' groves.
  bogbeast: { src: mob('bogbeast'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  tarbeast: { src: mob('tarbeast'), clips: ['Idle', 'Running_A', '2H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The Highbough Wilds' treants (scripts/blender/treant.py stomper|tangler, a walking tree on the Barbarian's rig).
  treant: { src: mob('treant'), clips: ['Idle', 'Running_A', 'Unarmed_Melee_Attack_Punch_A', 'Hit_A', 'Death_A'] },
  treantcaster: { src: mob('treantcaster'), clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Hit_A', 'Death_A'] },
  // The goblin shredder (scripts/blender/shredder.py): a logging walker on the Barbarian's rig, the saw on its right arm.
  shredder: { src: mob('shredder'), clips: ['Idle', 'Walking_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  hobgoblin: { src: mob('goblin_bruiser'), clips: ['Idle', 'Running_A', '1H_Melee_Attack_Chop', 'Hit_A', 'Death_A'] },
  // The Mage: KayKit's Mage, her staff and wand kept (hidden: gear shows the one she fights with, gearLook.ts).
  mage: {
    src: mob('mage'), drop: ['Spellbook', 'Spellbook_open'],
    sets: 'cloth', // (her cloth, a set per class: scripts/blender/cloth.py, mobs/cloth/cloth_N.glb)
    clips: ['Idle', 'Running_A', 'Spellcast_Shoot', 'Spellcast_Raise', 'Spellcast_Long', 'Blocking', 'Block_Hit', 'Dodge_Forward', 'Hit_A', 'Death_A', 'Cheer', 'Sit_Chair_Pose'], // (Sit_Chair_Pose: in the saddle)
  },
  skelmage: { src: mob('skeleton_mage'), clips: ['Idle_Combat', 'Running_C', 'Spellcast_Shoot', 'Hit_A', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons', 'Skeletons_Inactive_Floor_Pose', 'Skeletons_Awaken_Floor'] },
  skelmage_cursed: { src: mob('skelmage_cursed'), clips: ['Idle_Combat', 'Running_C', 'Spellcast_Shoot', 'Hit_A', 'Death_C_Skeletons', 'Spawn_Ground_Skeletons', 'Skeletons_Inactive_Floor_Pose', 'Skeletons_Awaken_Floor'] },
  staff: { src: skelAsset('Skeleton_Staff'), clips: [] },
  arrow: { src: skelAsset('Skeleton_Arrow'), clips: [] },
  // Weapons, attached to a hand bone in the game.
  blade: { src: skelAsset('Skeleton_Blade'), clips: [] },
  axe: { src: skelAsset('Skeleton_Axe'), clips: [] },
};

await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder });
const only = process.argv.slice(8);
import { existsSync, mkdirSync } from 'node:fs';
import { packFile, save } from './pack.mjs';
import { split } from './wear.mjs';
mkdirSync('public/models/props', { recursive: true });
// Triangles taken from a figure, none from round its eyes: gltf-transform's `simplify` would have their pupils too.
function slimRound(doc, ratio, error, [x0, x1, y0, y1]) {
  for (const mesh of doc.getRoot().listMeshes()) for (const p of mesh.listPrimitives()) {
    const at = p.getAttribute('POSITION'), n = at.getCount(), pos = new Float32Array(n * 3), lock = new Uint8Array(n), v = [];
    for (let i = 0; i < n; i++) { at.getElement(i, v); pos.set(v, i * 3); lock[i] = v[2] > 0 && Math.abs(v[0]) > x0 && Math.abs(v[0]) < x1 && v[1] > y0 && v[1] < y1 ? 1 : 0; }
    const idx = new Uint32Array(p.getIndices().getArray()), [out] = MeshoptSimplifier.simplifyWithAttributes(idx, pos, 3, new Float32Array(0), 0, [], lock, Math.floor(idx.length * ratio / 3) * 3, error, []);
    p.getIndices().setArray(out);
  }
}
for (const [key, src] of Object.entries(PROPS)) {
  if (only.length && !only.includes(key) && !only.includes('props')) continue; // `props` builds all scenery
  if (!existsSync(src)) throw new Error(`${key}: ${src} not found`);
  const doc = await io.read(src);
  for (const a of doc.getRoot().listAnimations()) a.dispose();
  // The town gate's doors stand open (swung in, a little past square), so the way out reads at a glance.
  if (key === 't_gate') for (const n of doc.getRoot().listNodes()) {
    const s = /door_left/.test(n.getName()) ? 1 : /door_right/.test(n.getName()) ? -1 : 0, a = s * 1.9 / 2;
    if (s) n.setRotation([0, Math.sin(a), 0, Math.cos(a)]);
  }
  // Adventurers 2.0's bow stands along Z: turned a quarter about Y to lie along X, as Fantasy Weapons' bows.
  if (key === 'kb_bow') for (const sc of doc.getRoot().listScenes()) {
    const pivot = doc.createNode('turn').setRotation([0, -Math.SQRT1_2, 0, Math.SQRT1_2]);
    for (const n of sc.listChildren()) { sc.removeChild(n); pivot.addChild(n); }
    sc.addChild(pivot);
  }
  // The FBX-converted nature models come out part metal (dull and dark under our light): matte, a little brighter.
  // Their leaves made a touch greener (closer to the KayKit trees beside them), and their meshes simplified to about half
  // (1,600–2,900 triangles a tree is a lot for a phone with a forest of them).
  if (key.startsWith('un_') || key.startsWith('sn_')) {
    for (const m of doc.getRoot().listMaterials()) {
      m.setMetallicFactor(0); m.setRoughnessFactor(0.95);
      const [r, g, b, a] = m.getBaseColorFactor(), leaf = /green/i.test(m.getName());
      // (The snowy ones' snow comes out a dull lilac: made white with a cold tint; their needles a deep evergreen.)
      if (key.startsWith('sn_')) { m.setBaseColorFactor(/snow/i.test(m.getName()) ? [0.86, 0.9, 0.97, a] : leaf ? [r * 1.1, g * 1.4, b * 1.2, a] : [Math.min(1, r * 1.5), Math.min(1, g * 1.5), Math.min(1, b * 1.5), a]); continue; }
      m.setBaseColorFactor(leaf ? [Math.min(1, r * 1.3), Math.min(1, g * 2.1), Math.min(1, b * 1.2), a] : [Math.min(1, r * 1.35), Math.min(1, g * 1.35), Math.min(1, b * 1.35), a]);
    }
    // (Faceted models split every corner by its normal, so nothing would merge: the normals go, the shared corners can
    // then be simplified, and smooth.mjs gives them smoothed normals back below.)
    for (const mesh of doc.getRoot().listMeshes()) for (const prim of mesh.listPrimitives()) prim.setAttribute('NORMAL', null);
    await MeshoptSimplifier.ready;
    await doc.transform(weld(), simplify({ simplifier: MeshoptSimplifier, ratio: 0.45, error: 0.015 }));
  }
  // The Pirate Kit's bigger pieces are dense for a phone (a cliff is 20,000 triangles): simplified to under half.
  if (key.startsWith('pk_')) {
    await MeshoptSimplifier.ready;
    const tris = doc.getRoot().listMeshes().flatMap(m => m.listPrimitives()).reduce((n, p) => n + (p.getIndices()?.getCount() ?? 0) / 3, 0);
    if (tris > 2500) await doc.transform(weld(), simplify({ simplifier: MeshoptSimplifier, ratio: tris > 15000 ? 0.25 : 0.45, error: 0.01 }));
  }
  const big = key.startsWith('mk_'); // (the MegaKit's trim sheets)
  await doc.transform(prune(), dedup(), weld(), textureCompress({ encoder: sharp, targetFormat: 'webp', resize: big ? [256, 256] : [512, 512], lossless: !big, quality: 80 }), prune());
  await doc.transform(smoothNormals(creaseFor(key)), meshopt({ encoder: MeshoptEncoder })); // (faceting smoothed out: smooth.mjs)
  await save(`public/models/props/${key}.glb`, doc);
  console.log('prop', key.padEnd(14), `${(statSync(`public/models/props/${key}.glb`).size / 1024).toFixed(0)} KB`);
}
// The heroes of the other races (scripts/blender/race.py: mobs/<class>_<race>), each as its Human's entry: the same
// clips and dropped pieces, the race's own hood, and armour sets fitted to the race's body (scripts/blender/plate.py run
// on the race's Knight: mobs/plate_<race>; leather.py on the race's Rogue: mobs/leather_<race>).
for (const race of ['dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'tauren', 'draenei', 'bloodelf']) {
  MODELS[`knight_${race}`] = { ...MODELS.knight, src: mob(`knight_${race}`), setsDir: `plate_${race}` };
  MODELS[`rogue_${race}`] = { ...MODELS.rogue, src: mob(`rogue_${race}`), hood: mob(`rogue_hooded_${race}`), setsDir: `leather_${race}` };
  MODELS[`mage_${race}`] = { ...MODELS.mage, src: mob(`mage_${race}`), setsDir: `cloth_${race}` };
}
// The other sex of each figure (scripts/blender/race.py: a woman in the Knight's place, a man in the Rogue's and the Mage's): the
// same body, so they wear the same files of armour and need none of their own.
for (const race of ['', 'dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'tauren', 'draenei', 'bloodelf']) for (const [cls, sex] of [['knight', 'f'], ['rogue', 'm'], ['mage', 'm'], ['mage', 'f']]) { // (mage_f: a woman in longer hair, where the Mage's own is short as a man's)
  const own = race ? `${cls}_${race}` : cls;
  if (sex === 'm' || cls === 'knight' || /^(|nightelf|deathless)$/.test(race)) MODELS[`${own}_${sex}`] = { ...MODELS[cls], src: mob(`${own}_${sex}`), hood: undefined, sets: undefined, spanOf: own };
}
// The townsfolk of the other Alliance races (dwarves, gnomes, Night Elves about the city and the settlements): the
// races' heroes again, light (no armour sets, no weapons) and with only what townsfolk do, stand and walk.
const UNARMED = ['1H_Sword_Offhand', 'Badge_Shield', 'Rectangle_Shield', 'Round_Shield', 'Spike_Shield', '1H_Sword', '2H_Sword',
  'Knife_Offhand', '1H_Crossbow', '2H_Crossbow', 'Knife', 'Throwable', 'Spellbook', 'Spellbook_open', '1H_Wand', '2H_Staff'];
for (const race of ['dwarf', 'nightelf', 'gnome']) for (const cls of ['knight', 'rogue', 'mage']) {
  MODELS[`folk_${cls}_${race}`] = { src: mob(`${cls}_${race}`), drop: UNARMED, clips: ['Idle', 'Walking_A'] };
}
// A human mage, staff in hand, for the people who live by the arcane (the one outside Alderwood's Mage's Tower).
MODELS.folk_mage_human = { src: mob('mage'), drop: UNARMED.filter(n => n !== '2H_Staff'), clips: ['Idle', 'Walking_A'] };
// The townsfolk in medieval clothes (scripts/blender/townsfolk.py: mobs/townsfolk/folk_<outfit>_<race>.glb), Steve's
// 2026-12-18 ask; the guard keeps his sword.
const TOWNSFOLK = { human: ['man', 'worker', 'cook', 'elder', 'guard', 'goodwife', 'woman', 'lady', 'lass', 'flyer', 'flywoman', 'northflyer', 'argent'], dwarf: ['worker', 'man', 'goodwife', 'woman', 'cook', 'guard', 'flyer', 'flywoman', 'greenflyer'],
  gnome: ['man', 'cook', 'lass', 'woman', 'flyer'], nightelf: ['elder', 'man', 'lady', 'woman', 'lass', 'flyer', 'flywoman', 'redflyer'],
  // (each settlement its own people, Steve 2026-12-24: src/engine/peoples.ts)
  goblin: ['man', 'worker', 'cook', 'guard', 'woman', 'lass', 'goodwife', 'flyer', 'snowflyer'], draenei: ['man', 'elder', 'lady', 'woman', 'goodwife', 'flywoman', 'guard'], bloodelf: ['man', 'elder', 'guard', 'flyer', 'woman', 'lady', 'lass', 'goodwife'], highelf: ['man', 'elder', 'guard', 'lady', 'woman', 'flyer'],
  orc: ['man', 'worker', 'guard', 'woman', 'goodwife', 'flyer', 'argentwoman'], troll: ['man', 'worker', 'woman'], tauren: ['man', 'elder', 'guard', 'woman', 'goodwife', 'flyer', 'flywoman'], deathless: ['man', 'elder', 'guard', 'lady', 'goodwife', 'flyer'] };
// The cities' leaders and well-known people (scripts/blender/cityfolk.py; who they are: src/engine/cityPeople.ts), a file each: mobs/cityfolk/folk_<name>_<race>.glb.
const CITYFOLK = [...readFileSync('src/engine/cityPeople.ts', 'utf8').matchAll(/look: '(\w+)'/g)].map(m => m[1]);
for (const k of CITYFOLK) MODELS[`folk_${k}`] = { src: `${process.env.MOBS ?? 'mobs'}/cityfolk/folk_${k}.glb`, clips: k === 'jonathan_human' ? ['Idle'] : ['Idle', 'Walking_A'] };
MODELS.folk_geras_naaru = { src: `${process.env.MOBS ?? 'mobs'}/cityfolk/folk_geras_naaru.glb`, clips: ['Idle'] };
// WoW's famous people of the zones who aren't of a race players can be (scripts/blender/zonefolk.py; who they are: scripts/zone-people/n.json): mobs/zp_<name>/zp_<name>.glb, only to stand about. Each cut to about 6,000 triangles: the share kept.
const ZONEFOLK = { gazlowe: 0.52, revilgaz: 0.62, noggenfogger: 0.28, fuselage: 0.52, ricket: 0.52, umi: 0.7, akama: 0.35, kumisha: 0.3, remulos: 0.27, orfus: 0.5, mrglmrgl: 0.46, haramad: 0.56, loklira: 0.4, pamela: 0.68, thorim: 0.2, freya: 0.27, onu: 0.45,
  willix: 0.49, kernobee: 0.53, weegli: 0.46, bijou: 0.49, knot: 0.53, blastwrench: 0.46, // (the goblins inside the dungeons, and the rest of those there: scripts/zone-people/z.json)
  olum: 0.4, kanai: 0.4, okuno: 0.42, ythyar: 0.56, lakka: 0.5, goran: 0.58, ironbark: 0.38, nagmara: 0.42, taelan: 0.8, herod: 0.85, vishas: 0.85, renault: 0.85, sally: 0.66 };
const EYED = ['willix', 'kernobee', 'weegli', 'bijou', 'knot', 'blastwrench']; // (their pupils kept: `eyes`, a box round either eye that nothing's taken from, x and y (up) from and to)
for (const [k, share] of Object.entries(ZONEFOLK)) MODELS[`zp_${k}`] = { src: mob(`zp_${k}`), clips: ['Idle', { orfus: 'Run', onu: 'Running_A', ironbark: 'Running_A' }[k] ?? 'Walking_A'], ...(share < 1 ? { simplify: share } : {}), ...(['weegli', 'bijou', 'blastwrench'].includes(k) ? { loss: 0.0075 } : {}), ...(EYED.includes(k) ? { eyes: [0.08, 0.215, 1.42, 1.55] } : {}) };
MODELS.folk_guard_broken = { src: mob('broken'), clips: ['Idle', 'Walking_A'] }; // (Telaar's watchers)
// The rare elites' bodies (scripts/blender/rares.py): each built as the mob it's of, with its clips. Only rarehyena is
// in the game of that file's (rareogre, rareogrelord and rareogresage are oldhides.py's, rareyetiram yeti.py's, rarevrykulqueen vrykul.py's, raregoblinminer and raregoblincaptain goblin.py's); the rest are kept aside (docs/rares.md). The second lot, all in the game, are new models
// (rarehounds.py, rarebugs.py, rarebeasts.py, rarewar.py, rarefolk.py).
const RARES = { rarecrocolisk: 'crocolisk', rarebasilisk: 'basilisk', rarecrab: 'crab', rareturtle: 'turtle', rarespider: 'spiderlurker', rareraptor: 'raptor', raregorilla: 'gorilla', rareyeti: 'yeti', rarehyena: 'hyena', rarescorpid: 'scorpid', rareooze: 'ooze', rarethunderlizard: 'thunderlizard',
  rarewolf: 'wolf', rareboar: 'boar', rarebear: 'bear', rarelion: 'lion', rarevulture: 'vulture', raremurloc: 'murloc', rarekobold: 'kobold', raretrogg: 'trogg', rarezombie: 'zombie', rareskeleton: 'minion', rarebanshee: 'banshee', rareelemental: 'rockelemental',
  raresatyr: 'satyr', rarefurbolg: 'furbolg', rarenaga: 'naga', rareharpy: 'harpy', rareghoul: 'ghoul', rareogre: 'ogre', rareogrelord: 'ogre', rareogresage: 'ogremage', rareyetiram: 'yeti', rarevrykulqueen: 'vrykulmaiden', raregoblinminer: 'goblin', raregoblincaptain: 'goblin', rareworg: 'worg', rarefelhound: 'felhound', raresilithid: 'silithid', raretreant: 'treant', raregoblin: 'goblin', rarecentaur: 'centaur',
  raregnoll: 'gnoll', rarequilboar: 'quilboar', rareorc: 'orc', raretroll: 'troll', rareabomination: 'abomination', rarecryptfiend: 'cryptfiend', raregargoyle: 'gargoyle', rareshredder: 'shredder', rarewaterelemental: 'waterelemental', raremakrura: 'makrura', rareimp: 'imp', raremoonkin: 'moonkin',
  rarefox: 'wolf', raremastiff: 'wolf', rareshalespider: 'spiderlurker', rarebonespider: 'spiderlurker', rarebeetle: 'scarab', rareeagle: 'vulture', rarewarboar: 'boar', rarefelsteed: 'zhevra', raremonkey: 'gorilla', rarecarvedone: 'treant', rarerammachine: 'wargolem', rareclocksquirrel: 'gnomestrider', rareclockrabbit: 'gnometank' };
for (const [key, like] of Object.entries(RARES)) MODELS[key] = { ...MODELS[like], src: `${process.env.MOBS ?? 'mobs'}/rares/${key}.glb`, tints: undefined, like };
// WoW's rares that had no body here (Steve, 2026-12-28): raremen.py, rarefar.py and rarebeasts.py's parrot, each with the clips of the kind it fights as.
const RARES_OWN = { rippa: 'frenzy', oleary: 'shark', gyrocopter: 'bomberbot', mekthorg: 'felorc', wrathguard: 'terrorfiend', voidlord: 'voidwalker', lorthander: 'bloodelf', jurim: 'auchenaipriest', observer: 'sporebat', syreian: 'footpad', crazedtuskarr: 'vrykul', drakkarigolem: 'wargolem', penguin: 'strider', macaw: 'vulture', zalaphil: 'crusader', spellscribe: 'banditmage', veyzhak: 'mossflayer', zekkis: 'foresttroll', azshir: 'necromancer', bruegal: 'ironguard', darkironambassador: 'firebinder', deathsworn: 'crusader', dustwraith: 'sandtroll', forresten: 'footpad', minerjohnson: 'woodbandit', tsuzee: 'nightelf', emissary: 'nagacaster', brogaz: 'ogremage', margrom: 'ogremage', skarr: 'rareogre', jerrikar: 'satyr', okrek: 'arakkoamage', firebird: 'vulture', kraator: 'infernal', behemoth: 'diretroll', sludge: 'bogbeast', meshlok: 'bogbeast', verek: 'plaguehound', fulgorge: 'jormungar', nuramoc: 'chimaera', lochcroc: 'crocolisk', logrosh: 'ogremage', gorgonoch: 'ogremage', mojo: 'ogremage', cyclok: 'ogremage', lordmagus: 'ogremage', marus: 'worgen', vigdis: 'vrykulmaiden', jorfus: 'vrykul', mastrogonde: 'duskdoomsayer', eva: 'deathstalker', morgaine: 'woodbandit' };
for (const [key, like] of Object.entries(RARES_OWN)) MODELS[key] = { ...MODELS[like], src: mob(key), tints: undefined, like };
// The small camps' own people (scripts/blender/campfolk.py), each with the clips of the kind it fights as.
const CAMPBEASTS = { shade: 'voidwraith', slaveworker: 'gnoll', collapsingvoid: 'voidwraith', elementalslave: 'rockelemental', airspirit: 'airelemental', wavethrasher: 'akumei', caverncrawler: 'spiderlurker', fleshfiend: 'fleshbeast', sentrybot: 'gnomebot', defendotank: 'arachnobot', collectatron: 'compactbot', harvestcollector: 'harvestgolem', emaciatedcalf: 'mammothcalf', bearcub: 'bear', fjordcrow: 'vulture', skytalon: 'drake', mamtothblood: 'ooze', quetzscion: 'windserpent', mechalaborer: 'mechagnome', unboundseer: 'satyrcaster', cragstalker: 'lynx', dreghooddrudge: 'broken', tuuremhunter: 'lostone', shocktrooper: 'felguard', shadowsworn: 'drakonid', reanimatedminer: 'minion' }; // (scripts/blender/campbeasts.py: the same)
const CAMPFOLK = { falconer: 'deathstalker', apothecary: 'plaguebrewer', technician: 'plaguebrewer', dalaranworker: 'footpad', surveyor: 'bloodelfcaster', deserter: 'durnholde', tirisfalfarmer: 'scarletpeasant', unyieldingfootman: 'crusader', scourgedfootman: 'crusader', nagrandspirit: 'orc', felcorrupter: 'pactwarlock', wyrmculthewer: 'woodbandit', kirinvar: 'footpad', deckhand: 'scarletpeasant', forgottenpeasant: 'crusader', cursedmarine: 'crusader', servitor: 'crusader', guardsman: 'crusader', tormentedofficer: 'crusader', spectralcoat: 'crusader', spectralgent: 'crusader', ghostlycharcoal: 'crusader', ghostlyorange: 'crusader', residentspiky: 'crusader', residentlong: 'crusader', servitress: 'crusader', spectralblouse: 'crusader', spectralblond: 'crusader', ghostlyblack: 'crusader', ghostlyindigo: 'crusader', residentauburn: 'crusader', residentdark: 'crusader', torturedsentinel: 'crusader', centaurraider: 'centaur', centaurmarauder: 'centaur', cursedsailor: 'crusader', cursedpaladin: 'crusader', cursedjusticar: 'crusader', condemnedmonk: 'crusader', condemnedcleric: 'bloodelfcaster', condemnedacolyte: 'bloodelfcaster', writhingmage: 'argentpriest', corpseman: 'crusader', corpsewoman: 'crusader', marauderman: 'crusader', marauderwoman: 'crusader', torturedruid: 'crusader', leprousservant: 'gnome', darnassianscout: 'nightelf', enslavedservant: 'scarletpeasant', convertedelf: 'champrogue', convertedtroll: 'champrogue', servantdrakuru: 'mossflayer' };
for (const [key, like] of Object.entries({ ...CAMPFOLK, ...CAMPBEASTS })) MODELS[key] = { ...MODELS[like], src: mob(key), tints: undefined, like };
for (const [race, outfits] of Object.entries(TOWNSFOLK)) for (const o of outfits) {
  MODELS[`folk_${o}_${race}`] = { src: `${process.env.MOBS ?? 'mobs'}/townsfolk/folk_${o}_${race}.glb`, clips: ['Idle', 'Walking_A'] };
}
const spanIn = k => { const b = readFileSync(`public/models/${k}.glb`); return JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString()).scenes[0].extras.span; };
let total = 0, ual = null;
for (const [key, m] of Object.entries(MODELS)) {
  if (only.length && !only.includes(key)) continue;
  const doc = await io.read(m.src);
  const root = doc.getRoot();
  for (const n of root.listNodes()) if (m.drop?.includes(n.getName())) n.dispose();
  if (m.hood) {
    // The hooded head: its mesh copied in, on a node of its own bound to this rig's skin (the same rig, joint for joint).
    const hd = await io.read(m.hood), hn = hd.getRoot().listNodes().find(n => n.getName() === 'Rogue_Head_Hooded');
    const head = root.listNodes().find(n => n.getName() === 'Rogue_Head');
    const names = s => s.listJoints().map(j => j.getName()).join();
    if (names(hn.getSkin()) !== names(head.getSkin())) throw new Error('hood: rigs differ');
    const map = copyToDocument(doc, hd, [hn.getMesh()]);
    const node = doc.createNode('Rogue_Head_Hooded').setMesh(map.get(hn.getMesh())).setSkin(head.getSkin())
      .setTranslation(hn.getTranslation()).setRotation(hn.getRotation()).setScale(hn.getScale());
    head.getParentNode()?.addChild(node);
    await doc.transform(unpartition()); // (one buffer, as a .glb needs)
  }
  // (every set that was built, or with SETS="9 10" those alone: put the hero's own file back with git after that)
  for (const n of m.sets ? process.env.SETS?.split(' ') ?? Array.from({ length: 40 }, (_, i) => i) : []) {
    const file = `${process.env.MOBS ?? 'mobs'}/${m.setsDir ?? m.sets}/${m.sets}_${n}.glb`;
    if (!existsSync(file)) { if (n >= 6) continue; throw new Error(`${file} is missing`); }
    const pd = await io.read(file);
    const body = root.listNodes().find(x => x.getSkin() && x.getMesh());
    const names = sk => sk.listJoints().map(j => j.getName()).join();
    for (const pn of pd.getRoot().listNodes()) {
      if (!pn.getMesh() || !/^(Plate|Leather|Cloth)_/.test(pn.getName())) continue;
      if (names(pn.getSkin()) !== names(body.getSkin())) throw new Error(`${m.sets} ${n}: rigs differ`);
      const map = copyToDocument(doc, pd, [pn.getMesh()]);
      const node = doc.createNode(pn.getName().replace(/^(Plate|Leather|Cloth)_/, `${m.sets}${n}_`)).setMesh(map.get(pn.getMesh())).setSkin(body.getSkin())
        .setTranslation(pn.getTranslation()).setRotation(pn.getRotation()).setScale(pn.getScale());
      body.getParentNode()?.addChild(node);
    }
    await doc.transform(unpartition());
  }
  if (HOOFED.has(key.split('_')[1]) && m.sets) bareHooves(doc);
  // Quaternius's people ship with their skin left near black (to be set): a warm mid tone (the townsfolk get their
  // own tones in the game).
  for (const mat of root.listMaterials()) if (mat.getName() === 'Skin' && Math.max(...mat.getBaseColorFactor().slice(0, 3)) < 0.02) mat.setBaseColorFactor([0.7, 0.42, 0.25, 1]);
  if (m.hoodCut) {
    // Triangles of the `from` material above `above` (mesh space) move to a primitive of their own, the hood.
    for (const mesh of root.listMeshes()) for (const prim of [...mesh.listPrimitives()]) {
      if (prim.getMaterial()?.getName() !== m.hoodCut.from) continue;
      const pos = prim.getAttribute('POSITION'), idx = prim.getIndices(), all = idx.getArray(), keep = [], hood = [];
      for (let t = 0; t < all.length; t += 3) {
        const y = (pos.getElement(all[t], [])[1] + pos.getElement(all[t + 1], [])[1] + pos.getElement(all[t + 2], [])[1]) / 3;
        (y > m.hoodCut.above ? hood : keep).push(all[t], all[t + 1], all[t + 2]);
      }
      if (!hood.length) continue;
      const Arr = all.constructor;
      idx.setArray(new Arr(keep));
      const hp = prim.clone(), hm = prim.getMaterial().clone().setName('Hood').setBaseColorFactor([...m.hoodCut.colour, 1]);
      hp.setIndices(doc.createAccessor().setType('SCALAR').setArray(new Arr(hood)).setBuffer(idx.getBuffer())).setMaterial(hm);
      mesh.addPrimitive(hp);
    }
  }
  for (const mat of root.listMaterials()) { const c = m.recolour?.[mat.getName()]; if (c) mat.setBaseColorFactor([...c, 1]); }
  if (m.matte) for (const mat of root.listMaterials()) mat.setMetallicFactor(0).setRoughnessFactor(0.9);
  const short = a => a.getName().replace(/^.*\|/, '');
  const anims = root.listAnimations();
  const kept = [];
  for (const a of anims) if (m.rename?.[short(a)]) a.setName(m.rename[short(a)]);
  for (const a of anims) {
    if (m.clips.includes(short(a))) { a.setName(short(a)); kept.push(a); continue; }
    // Samplers outlive their animation unless disposed too.
    a.listChannels().forEach(c => c.dispose()); a.listSamplers().forEach(x => x.dispose()); a.dispose();
  }
  const missing = m.clips.filter(c => !kept.some(a => a.getName() === c));
  if (missing.length) throw new Error(`${key}: missing clips ${missing.join(', ')}`);
  // The Universal Animation Library's clips (Quaternius, CC0; on the `models` branch as universal_animation/: point UAL
  // at it), retargeted onto a KayKit-rigged model by what it already does (scripts/ual.mjs).
  const extra = isKayKit(doc) ? ualFor(m.like ?? key, m.clips) : [];
  if (extra.length) { ual ??= await io.read(`${process.env.UAL ?? 'universal_animation'}/Unreal-Godot/UAL1_Standard.glb`); addUal(doc, ual, extra); }
  if (m.simplify && m.eyes) { await MeshoptSimplifier.ready; await doc.transform(weld()); slimRound(doc, m.simplify, m.loss ?? 0.005, m.eyes); }
  else if (m.simplify) { await MeshoptSimplifier.ready; await doc.transform(weld(), simplify({ simplifier: MeshoptSimplifier, ratio: m.simplify, error: m.loss ?? 0.005 })); } // (the Pirate Kit's people: 10,000–15,000 triangles each)
  await doc.transform(resample(), prune(), dedup(), weld(),
    // (the armour sets' painted atlases, plate_N, leather_N and cloth_N, are finer than the rest and grained, so not lossless: 1024 across, under 100 KB)
    textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [512, 512], ...(m.lossy || m.like ? { quality: 90 } : { lossless: true }), pattern: /^(?!(plate|leather|cloth)_)/ }),
    textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [1024, 1024], quality: 88, pattern: /^(plate|leather|cloth)_/ }), prune());
  await doc.transform(smoothNormals(creaseFor(m.like ?? key)), meshopt({ encoder: MeshoptEncoder })); // (faceting smoothed out: smooth.mjs)
  if (m.spanOf) (root.getDefaultScene() ?? root.listScenes()[0]).setExtras({ span: spanIn(m.spanOf) }); // (the painted grain laid as on the armour cut for that body)
  const out = `public/models/${key}.glb`;
  await save(out, doc);
  if (m.sets && /^(knight|rogue|mage)(_[a-z]+)?$/.test(key)) await split(key); // (his armour sets into files of their own)
  const size = statSync(out).size; total += size;
  console.log(key.padEnd(8), `${(size / 1024).toFixed(0)} KB`.padStart(7), [...kept.map(a => a.getName()), ...extra].join(' '));
  // A tribe's palette: the same model's atlas painted in other colours (<mob dir>/<name>_texture.png), as the game's
  // texture would be (512 px webp), swapped in for its material's map.
  for (const t of m.tints ?? []) {
    const png = m.src.replace(/[^/]+$/, `${t}_texture.png`), to = `public/models/${t}.webp`;
    await sharp(png).resize(512, 512).webp(m.lossy ? { quality: 90 } : { lossless: true }).toFile(to); await packFile(to);
    total += statSync(to).size;
    console.log(t.padEnd(8), `${(statSync(to).size / 1024).toFixed(0)} KB`.padStart(7), 'tint');
  }
}
console.log('total', `${(total / 1024).toFixed(0)} KB`);
