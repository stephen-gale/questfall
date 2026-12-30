import { stirred, stirring } from './stirring';
import { baked } from './bake';
import { asset } from './asset';
import { doorwayMaterial, splitDoorways } from './doorway';
import { vapourCards, vapourMaterial, vapoursOf } from './vapours';
import { LIGHT, flameMaterial, lightOf, livingMaterial, splitLiving } from './living';
import { isGear, paintDetail, leafy, paintRole, paintHeights, PAINTED } from './paint';
// The world on screen: a painted ground (grass, with the path and clearings worn to dirt) and scenery streamed in
// chunks around the warrior, built when you come near and thrown away once you're well past. The trees, rocks and ruins
// are instanced meshes, one per kind of model for the whole zone, holding only the pieces on the screen (cull.ts).
import * as THREE from 'three';
import { cutFloor, hallBits } from './halls';
import { shadePool, shadesOf } from './shade';
import { drawFeet, feetPool, feetSheets, rooted } from './feet';
import { GROUND_OF } from './footPaint';
import { lampOf, type Lamp } from './light';
import { inTown, SIDE_OUT, type Town } from '../engine/town';
import { pactModel } from '../engine/pactTowns';
import { repainted, SETTLE_PAINT, type Paint, type SettleStyle } from '../engine/settlements';
import type { Vec } from '../engine/types';
import type { GLTF } from 'three/addons/loaders/GLTFLoader.js';
import { modelLoader } from './gltf';
import { slabbed } from './slabs';
import { paintGround, grainFloor, seamMaterial, turnedEarth } from './ground';
import { COBBLES, cobbleTile, cobbleStones, soilTile } from './tiles';
import { CoverView } from './cover';
import { FAR_LOOK } from './farLooks';
import { TINTS } from './tints';
import { ON_GROUND, effects, windOf, windy } from './gfx';
import { floorAt, hillAt, NO_DECK } from './terrain';
import { apart, BITS } from './apart';
import { BEHIND, type Glass, type Seen } from './behind';
import { crowned, markCrown } from './crowns';
import { Pool, newPools, tiles, type Eye, type Hides } from './cull';
import { capitalModel, hallAt } from '../engine/capitals';
import { AFLOAT, footingSheets } from './footings';
import { ROAD, gridNormals, soilTint, softened } from './sheets';
import { isCapital, type HallStyle } from '../engine/maps';
import { CAPITAL_LOOKS, capitalFloor, cobbled, HALL_LOOKS } from './capitalLook';
import { dressOf, laidAt, floorSeams } from '../engine/dungeons';
import { CELL, WORLD, cellProps, openness, sceneKind, townsIn, zone, zoneKind, type Prop } from '../engine/world';

const CHUNK = 48; // metres; 12 × 12 scenery cells (bigger chunks, fewer draw calls: 48 m cut them by a fifth with no change on screen, Steve 2026-12-19)
/** Props shorter than this (metres) don't cast shadows. */
const SHADOW_HEIGHT = 1.3;
/** How far you can see, as a multiple of the original view (the haze and the scenery built round you both scale with it). */
export const SIGHT = { k: 1 };
const LOAD = () => 68 * SIGHT.k; // build chunks whose centre is this close (past the fog's start, so nothing pops in where you can see it)
const UNLOAD = () => 88 * SIGHT.k; // drop chunks further than this
const RECHECK = 8; // metres walked between looks at which chunks to build or drop

const loader = modelLoader();
const props = new Map<string, Promise<GLTF>>();
export const loadProp = (kind: string) => {
  const file = aliasOf(kind)?.file ?? kind;
  let p = props.get(file);
  if (!p) { p = loader.loadAsync(asset(`models/props/${file}.glb`)); props.set(file, p); p.catch(() => props.delete(file)); } // (one that failed is asked for again next time)
  return p;
};
/** A kind of scenery fetched, and its shaders asked for, before any of it stands anywhere (warm.ts). */
export function readyProp(kind: string) {
  void loadProp(kind).then(g => { const hold = new THREE.Group(); for (const p of parts(kind, g)) { const m = new THREE.InstancedMesh(p.geometry, p.material, 1); hold.add(m); newPools.push(m); } });
}
/** The scenery round a spot fetched before there's a world to stand it in (as the game opens, alongside the models). */
export function fetchRound(seed: number, x: number, z: number, near = 40) {
  const kinds = new Set<string>(), i0 = Math.floor(x / CELL), j0 = Math.floor(z / CELL), r = Math.ceil(near / CELL);
  for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) for (const p of cellProps(seed, i0 + i, j0 + j)) if (!p.kind.startsWith('_')) kinds.add(p.kind);
  for (const k of kinds) void loadProp(k);
}
/** Let go of the scenery but these kinds (their shapes off the graphics chip and out of memory): a phone hasn't room for
 *  every zone's. One wanted again comes from the app's own cache. */
export function letGoProps(keep: Set<string>) {
  const stay = new Set([...keep].map(k => aliasOf(k)?.file ?? k));
  for (const k of [...partsCache.keys()]) if (!keep.has(k) && !isGear(k)) { for (const p of partsCache.get(k)!) p.geometry.dispose(); partsCache.delete(k); }
  for (const [file, p] of [...props]) if (!stay.has(file) && !isGear(file)) { props.delete(file); void p.then(g => g.scene.traverse(o => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).geometry.dispose(); }), () => {}); }
}
/** Scenery drawn from another model, recoloured (and reshaped): the red canyons' sandstone is the KayKit rocks and the
 *  Pirate Kit's cliffs in the canyons' reds, its acacias the oaks squashed flat and wide with olive-gold leaves, its
 *  grass the wheat and tufts gone to straw. `mul` tints every material; `colour` sets a material's own by its name. */
const SANDSTONE: [number, number, number] = [1.45, 0.78, 0.5], DUST: [number, number, number] = [0.86, 0.87, 0.9], BLIGHT: [number, number, number] = [0.82, 0.84, 0.7];
/** Each wild zone's edge crags' rock, over lm_crag's grey: Elwynn's warm grey, Duskwood's cold blue-grey, Ashenvale's
 *  violet, the Hinterlands' orange crags, Winterspring's pale ice-grey... (the canyons, Barrens, crater and Plaguelands
 *  ring theirs with their own rocks). */
const CRAG_ROCK: Record<string, [number, number, number]> = {
  plains: [0.98, 0.95, 0.86], haunted: [0.55, 0.6, 0.68], moonwood: [0.62, 0.6, 0.82], swamp: [0.72, 0.74, 0.64], jungle: [0.62, 0.74, 0.52],
  cove: [1.05, 0.9, 0.72], hinterlands: [1.12, 0.82, 0.6], forest: [0.56, 0.68, 0.5], desert: [1.18, 0.96, 0.7], peaks: [0.3, 0.25, 0.24],
  snow: [1.18, 1.22, 1.32], felwood: [0.42, 0.46, 0.36],
};
const ALIAS: Record<string, { file: string; mul?: [number, number, number]; colour?: Record<string, [number, number, number]>; squash?: [number, number, number]; glow?: Record<string, [number, number, number]>; maps?: Record<string, string> }> = {
  // (`maps`: a material's texture swapped for props/<name>.webp, to recolour a textured model: see swapMap.)
  // The crags round each wild zone's edge (scripts/blender/lm_crag.py), in its own rock (Steve, 2026-12-19: each zone
  // like its WoW zone): `<zone><1-3>_mountain`, so they collide and keep to their side of a seam as the old mountains did.
  ...Object.fromEntries(Object.entries(CRAG_ROCK).flatMap(([z, mul]) => ['a', 'b', 'c'].map((v, n) => [`${z}${n + 1}_mountain`, { file: `lm_crag_${v}`, mul }]))),
  ...Object.fromEntries(['a', 'b', 'c', 'd', 'e'].map(k => [`sv_rock_${k}`, { file: `rock_${k}`, mul: SANDSTONE }])),
  // Moonwood: the Ultimate Nature trees in violet and teal leaf, its grass blue-green, glowing pale mushrooms, and old
  // elven ruins in moon-white stone.
  ...Object.fromEntries([1, 2, 3, 4, 5].map(k => [`mw_oak_${k}`, { file: `un_oak_${k}`, colour: { Green: [0.2, 0.08, 0.36], DarkGreen: [0.12, 0.05, 0.24], Wood: [0.12, 0.08, 0.12] } as Record<string, [number, number, number]> }])),
  mw_willow: { file: 'un_willow_2', colour: { DarkGreen: [0.05, 0.22, 0.26], Wood: [0.12, 0.08, 0.12] } },
  mw_pine: { file: 'un_pine_2', colour: { Green: [0.06, 0.16, 0.24], Wood: [0.12, 0.08, 0.12] } },
  ...Object.fromEntries(['a', 'b', 'c'].map(k => [`f_bush_3_${k}`, { file: `f_bush_3_${k}`, mul: [0.62, 0.6, 0.62] as [number, number, number] }])), // (the round ones: lime green among the grass otherwise)
  mw_bush: { file: 'f_bush_2_a', mul: [0.3, 0.32, 1.3] },
  lm_ft_nagra_a: { file: 'lm_ft_nagra_a', mul: [0.72, 0.8, 0.85] }, lm_ft_nagra_b: { file: 'lm_ft_nagra_b', mul: [0.72, 0.8, 0.85] },
  lm_frock_nagra: { file: 'lm_frock_nagra', mul: [0.74, 0.74, 0.82] }, // (Nagrand's crowns and grassy clifftops glared, up in the light)
  mw_bush_b: { file: 'f_bush_4_a', mul: [0.5, 0.75, 1.5] },
  mw_grass: { file: 'f_grass_1_a', mul: [0.55, 0.85, 1.25] },
  mw_rock: { file: 'rock_c', mul: [0.8, 0.8, 1.0] },
  mw_mush: { file: 'sw_mush_3', colour: { Mushroom1: [0.7, 0.75, 0.9], Red: [0.1, 0.55, 0.7] } },
  mw_mush_b: { file: 'sw_mush_1', colour: { Mushroom1: [0.7, 0.75, 0.9], Red: [0.45, 0.2, 0.75] } },
  mw_flower: { file: 'sw_flower_3', mul: [0.8, 0.8, 1.6] },
  mw_column: { file: 'column', mul: [0.95, 0.95, 1.15] },
  mw_pillar: { file: 'pillar_dec', mul: [0.95, 0.95, 1.15] },
  mw_ruin_wall: { file: 'wall_broken', mul: [0.95, 0.95, 1.15] },
  // Felwood (Felwood; its trees are its own, lm_feltree_*): the dead brush black, the rock dark, toadstools
  // and flowers glowing fel green (`glow`: a material's own light), the elven ruins stained green-grey.
  fw_dead_l: { file: 'hw_dead_l', mul: [0.3, 0.32, 0.3] },
  fw_dead_m: { file: 'hw_dead_m', mul: [0.3, 0.32, 0.3] },
  fw_dead_s: { file: 'hw_dead_s', mul: [0.32, 0.36, 0.3] },
  fw_bush: { file: 'f_bush_2_a', mul: [0.55, 0.7, 0.25] },
  fw_grass: { file: 'f_grass_1_a', mul: [0.6, 0.78, 0.28] },
  fw_rock: { file: 'rock_c', mul: [0.5, 0.56, 0.48] },
  fw_mush: { file: 'sw_mush_3', colour: { Mushroom1: [0.3, 0.75, 0.15], Red: [0.06, 0.3, 0.04] }, glow: { Mushroom1: [0.12, 0.45, 0.04] } },
  fw_mush_b: { file: 'sw_mush_1', colour: { Mushroom1: [0.5, 0.7, 0.2], Red: [0.15, 0.6, 0.06] }, glow: { Red: [0.08, 0.4, 0.02] } },
  fw_flower: { file: 'sw_flower_3', colour: { Cyan: [0.3, 1.0, 0.2], DarkGreen2: [0.04, 0.08, 0.03] }, glow: { Cyan: [0.15, 0.6, 0.05] } },
  fw_column: { file: 'column', mul: [0.62, 0.72, 0.58] },
  fw_ruin_wall: { file: 'wall_broken', mul: [0.62, 0.72, 0.58] },
  fw_mountain: { file: 'mountain', mul: [0.32, 0.36, 0.26] },
  dw_fence_rail: { file: 'lm_fence_rail', mul: [0.62, 0.62, 0.7] }, // (Duskwood's roadside fence, old and grey in the gloom)
  // The graveyard (the crypt's zone): dark yews, tall and narrow, in rows round its wall and here and there inside.
  ...Object.fromEntries([1, 3, 5].map((k, n) => [`gy_yew_${n + 1}`, { file: `un_pine_${k}`, colour: { Green: [0.05, 0.13, 0.1], Wood: [0.1, 0.08, 0.07] } as Record<string, [number, number, number]>, squash: [0.7, 1.35, 0.7] as [number, number, number] }])),
  gy_mausoleum: { file: 'hw_crypt', mul: [0.62, 0.74, 0.86] },
  // Orgrimmar's halls (scripts/blender/lm_orgrimar.py), under the pieces' names the game knows them by.
  ...Object.fromEntries(Object.entries({ home_a: 'hut_a', home_b: 'hut_b', home_c: 'hut_c', home_d: 'tauren', home_e: 'lodge_spirit', tavern: 'inn', market: 'auction', blacksmith: 'smithy', barracks: 'brave', archery: 'hunters', hold: 'grommash', grove: 'tauren', sanctum: 'lodge_mage', church: 'lodge_spirit', den: 'den', hall: 'enclave', library: 'library' }).map(([k, f]) => [`t_${k}_org`, { file: `lm_org_${f}` }])),
  t_library_blue: { file: 'lm_library' }, // (the Lore Library: scripts/blender/library.py)
  t_grove_oak: { file: 'lm_tree_shrine' }, // (the Druid's Tree Shrine: scripts/blender/tree_shrine.py)
  t_totems_stone: { file: 'lm_totem_circle' }, // (the Shaman's Stormstone Circle: scripts/blender/totem_circle.py)
  t_barrow_mound: { file: 'lm_barrow_hall' }, // (the Death Knight's Ebon Hold: scripts/blender/barrow_hall.py)
  t_barrow_org: { file: 'lm_barrow_hall' },
  t_meeting_stone: { file: 'lm_meeting_stone' }, // (the Meeting Stone: scripts/blender/meeting_stone.py)
  t_meeting_ring: { file: 'lm_meeting_ring' }, // (the paving and waystones round it: scripts/blender/meeting_ring.py)
  t_hall_dark: { file: 'hw_crypt', mul: [0.42, 0.34, 0.55] }, // (the city's Slaughtered Lamb, where the Warlock trains: the crypt, small and violet-dark, in a corner)
  gy_lamp: { file: 'hw_post_lantern', mul: [0.7, 1.15, 0.95] }, // (the graveyard's lamps: a ghostly green, not the haunted woods' violet)
  sv_pebble: { file: 'rock_e', mul: SANDSTONE },
  // The Barrens: the KayKit rocks in a dusty tan.
  ...Object.fromEntries(['a', 'b', 'c', 'd', 'e'].map(k => [`bn_rock_${k}`, { file: `rock_${k}`, mul: [1.25, 1.02, 0.7] as [number, number, number] }])),
  bn_pebble: { file: 'rock_e', mul: [1.25, 1.02, 0.7] },
  sv_wolf_den: { file: 'lm_wolf_den', mul: SANDSTONE }, // (the red canyons' wolf den, in their stone)
  ...Object.fromEntries([2, 3, 4].map(k => [`sv_cliff_${k}`, { file: `sv_cliff_${k}`, mul: [1.3, 0.72, 0.5] as [number, number, number] }])), // (the Pirate Kit's sea cliffs, simplified: scripts/canyon-cliffs.mjs; red)
  // Feralas (Feralas, Steve 2026-12-15: "rich in green, not gloomy"): the oaks and willows drawn tall in a deep,
  // warm green, their trunks gone mossy, and mossy boulders between.
  ...Object.fromEntries([1, 2, 3, 4, 5].map(k => [`fe_oak_${k}`, { file: `un_oak_${k}`, colour: { Green: [0.022, 0.12, 0.022], DarkGreen: [0.01, 0.065, 0.014], Wood: [0.1, 0.1, 0.04] } as Record<string, [number, number, number]>, squash: [1, 1.45, 1] as [number, number, number] }])),
  ...Object.fromEntries([1, 3].map(k => [`fe_willow_${k}`, { file: `un_willow_${k}`, colour: { DarkGreen: [0.016, 0.09, 0.016], Wood: [0.1, 0.1, 0.04] } as Record<string, [number, number, number]>, squash: [1, 1.3, 1] as [number, number, number] }])),
  ...Object.fromEntries(['a', 'b', 'c', 'd', 'e', 'f'].map(k => [`fe_bush_${k}`, { file: `f_bush_4_${k}`, mul: [0.34, 0.55, 0.32] as [number, number, number] }])),
  ...Object.fromEntries(['a', 'b', 'c', 'd', 'e'].map(k => [`fe_rock_${k}`, { file: `f_rock_1_${k}`, mul: [0.45, 0.85, 0.32] as [number, number, number] }])),
  sv_acacia: { file: 'un_oak_2', colour: { Green: [0.13, 0.16, 0.035], DarkGreen: [0.08, 0.1, 0.025], Wood: [0.2, 0.12, 0.08] }, squash: [1.35, 0.6, 1.35] },
  sv_acacia_b: { file: 'un_oak_4', colour: { Green: [0.15, 0.165, 0.04], DarkGreen: [0.09, 0.1, 0.025], Wood: [0.2, 0.12, 0.08] }, squash: [1.45, 0.55, 1.45] },
  sv_thorn: { file: 'un_dead_2', colour: { Wood: [0.14, 0.1, 0.07] } },
  sv_dead: { file: 'un_dead_1', colour: { Wood: [0.32, 0.24, 0.17] } },
  sv_bush: { file: 'f_bush_2_a', mul: [1.9, 1.0, 0.3] },
  sv_tuft: { file: 'f_grass_1_a', mul: [2.1, 1.25, 0.35] },
  sv_grass_a: { file: 'ds_grass_2', colour: { Green: [0.62, 0.48, 0.2] } },
  sv_grass_b: { file: 'ds_grass_3', colour: { Green: [0.55, 0.4, 0.16] } },
  // The red canyons' Desolace (`Cave.alt`): the same rocks and cliffs in a dead grey, bleached trees, dusty tufts.
  ...Object.fromEntries(['a', 'b', 'c', 'd', 'e'].map(k => [`dl_rock_${k}`, { file: `rock_${k}`, mul: DUST }])),
  ...Object.fromEntries([2, 3, 4].map(k => [`dl_cliff_${k}`, { file: `sv_cliff_${k}`, mul: [0.92, 0.9, 0.9] as [number, number, number] }])),
  dl_pebble: { file: 'rock_e', mul: DUST },
  // The crater: the KayKit rocks in its dark volcanic brown-black.
  ...Object.fromEntries(['a', 'b', 'c', 'd', 'e'].map(k => [`cr_rock_${k}`, { file: `rock_${k}`, mul: [0.62, 0.5, 0.44] as [number, number, number] }])),
  cr_pebble: { file: 'rock_e', mul: [0.62, 0.5, 0.44] },
  // A dungeon's halls (world.ts hallProps), each style's stone in its own colour (its floor darker, and kept off the browns
  // paint.ts takes for wood).
  ...Object.fromEntries(Object.entries({
    keep: [0.72, 0.76, 0.86], gaol: [0.8, 0.78, 0.74], tinker: [0.78, 0.9, 0.82], scarlet: [1.12, 0.86, 0.8], temple: [0.86, 0.86, 0.66], blackrock: [0.46, 0.4, 0.4], scourge: [0.6, 0.74, 0.66], sunk: [0.62, 0.84, 0.94], titan: [0.96, 0.84, 0.62], elven: [0.86, 0.86, 0.94],
  } as Record<HallStyle, [number, number, number]>).flatMap(([st, mul]) => ['wall', 'wall_broken', 'wall_arched', 'pillar', 'pillar_dec', 'column', 'floor_tile'].map(k => [`hall_${st}_${k}`, { file: k, mul: k === 'floor_tile' ? (st === 'scarlet' ? [0.64, 0.59, 0.61] : st === 'temple' ? [0.55, 0.64, 0.54] : mul.map(c => c * 0.67)) as typeof mul : mul }]))),
  dl_dead: { file: 'un_dead_1', colour: { Wood: [0.42, 0.41, 0.39] } },
  dl_dead_b: { file: 'un_dead_2', colour: { Wood: [0.34, 0.33, 0.32] } },
  dl_tuft: { file: 'f_grass_1_a', mul: [1.5, 1.0, 0.8] },
  // The Plaguelands' blight: dead trees bleached a grey-brown, the dead orchards' fruit trees (the oaks, pared down) with
  // a few sick yellow-brown leaves left, grey-green crags, dead tufts.
  ...Object.fromEntries(['a', 'b', 'c', 'd', 'e'].map(k => [`pl_rock_${k}`, { file: `rock_${k}`, mul: BLIGHT }])),
  pl_pebble: { file: 'rock_e', mul: BLIGHT },
  pl_dead: { file: 'un_dead_1', colour: { Wood: [0.3, 0.27, 0.22] } },
  pl_dead_b: { file: 'un_dead_2', colour: { Wood: [0.24, 0.22, 0.18] } },
  pl_dead_s: { file: 'hw_dead_s', mul: [0.8, 0.78, 0.72] },
  pl_orchard: { file: 'un_oak_2', colour: { Green: [0.36, 0.33, 0.12], DarkGreen: [0.26, 0.22, 0.1], Wood: [0.22, 0.18, 0.14] }, squash: [0.75, 0.8, 0.75] },
  pl_orchard_b: { file: 'un_oak_4', colour: { Green: [0.3, 0.3, 0.1], DarkGreen: [0.22, 0.2, 0.08], Wood: [0.2, 0.16, 0.13] }, squash: [0.7, 0.85, 0.7] },
  pl_tuft: { file: 'f_grass_1_a', mul: [1.35, 1.15, 0.55] },
};

/** The meshes inside a prop model, each with its transform relative to the model's root. */
/** What scenery's shaders are given besides the hills: where each pixel is in the world (`vSeeWorld`: living.ts), and, drawn
 *  as glass (`GLASS`, cull.ts), how much of its piece is left. */
function placed(mat: THREE.Material) {
  if (mat.userData.placed) return;
  mat.userData.placed = true;
  const before = mat.onBeforeCompile.bind(mat);
  mat.onBeforeCompile = (sh, r) => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSeeWorld; varying float vFoot;\n#ifdef GLASS\nattribute float aLeft; varying float vLeft;\n#ifdef BITS\nattribute float bit; attribute vec4 aBits; attribute vec4 aBitsB;\n#endif\n#ifdef CROWN\nattribute float crown;\n#endif\n#endif')
      .replace('#include <project_vertex>', `#include <project_vertex>
  #ifdef USE_INSTANCING
    vFoot = (modelMatrix * instanceMatrix * vec4(transformed, 1.0)).y; // (how far up from the ground, before the hills)
  #else
    vFoot = (modelMatrix * vec4(transformed, 1.0)).y;
  #endif
  #ifdef GLASS
    vLeft = aLeft;
    #ifdef BITS
      int own = int(bit + 0.5); vLeft = own < 4 ? aBits[own] : aBitsB[own - 4]; // (a village's houses, each by itself: apart.ts)
    #endif
    #ifdef CROWN
      if (crown > 0.5) vLeft = max(0.0, (aLeft - ${BEHIND.leaves}) / ${(1 - BEHIND.leaves).toFixed(2)}); // (a tree's crown goes altogether: crowns.ts)
    #endif
  #endif
  #ifdef TERRAIN
    vSeeWorld = tWorld.xyz; // (worked out already, hills and all: terrain.ts)
  #else
  vec4 seeW = vec4(transformed, 1.0);
  #ifdef USE_INSTANCING
    seeW = instanceMatrix * seeW;
  #endif
  vSeeWorld = (modelMatrix * seeW).xyz;
  #endif`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vSeeWorld; varying float vFoot;\n#ifdef GLASS\nvarying float vLeft;\n#endif');
    before(sh, r); // (then the hills: terrain.ts)
    // (What's gone of a crown isn't drawn at all, and what's going never hides its own trunk.)
    sh.vertexShader = sh.vertexShader.replace(/}\s*$/, '\n#if defined(GLASS) && defined(CROWN)\n  if (crown > 0.5 && (vLeft <= 0.0 || GLASS == 0)) gl_Position = vec4(2.0, 2.0, 2.0, 1.0);\n#endif\n}');
    sh.fragmentShader = sh.fragmentShader.replace(/}\s*$/, '\n#ifdef GLASS\n  gl_FragColor.a *= vLeft;\n#endif\n}');
  };
  mat.customProgramCacheKey = () => 'placed';
  mat.needsUpdate = true;
}

/** A texture swapped in for a model's own (`maps` in ALIAS), set up as the glTF loader sets up its own. */
const swapped = new Map<string, THREE.Texture>();
function swapMap(name: string, like: THREE.Texture | null) {
  let t = swapped.get(name);
  if (!t) {
    t = new THREE.TextureLoader().load(asset(`models/props/${name}.webp`));
    t.flipY = false; t.colorSpace = THREE.SRGBColorSpace;
    if (like) { t.wrapS = like.wrapS; t.wrapT = like.wrapT; t.anisotropy = like.anisotropy; }
    swapped.set(name, t);
  }
  return t;
}

/** The town pack's palette repainted for a settlement (SETTLE_PAINT): one picture all its buildings share, in blocks of
 *  one colour shaded from light down to dark. Each block a style recolours keeps its own shading. Where they are, in
 *  sixteenths of the picture: x, y, across, down. */
const BLOCKS: Record<keyof Paint, [number, number, number, number]> = { roof: [0, 12, 2, 4], plaster: [2, 0, 2, 4], stone: [4, 0, 2, 4], wood: [12, 0, 2, 4] };
const palettes = new Map<SettleStyle | Paint, THREE.Texture>();
function repaint(style: SettleStyle | Paint, like: THREE.Texture): THREE.Texture {
  let t = palettes.get(style);
  if (t) return t;
  const img = like.image as HTMLImageElement | ImageBitmap, c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
  const g = c.getContext('2d', { willReadFrequently: true })!, k = img.width / 16;
  g.drawImage(img, 0, 0);
  for (const [part, hex] of Object.entries(typeof style === 'string' ? SETTLE_PAINT[style] : style) as [keyof Paint, number][]) {
    const [bx, by, bw, bh] = BLOCKS[part], px = g.getImageData(bx * k, by * k, bw * k, bh * k), d = px.data, to = [hex >> 16, (hex >> 8) & 255, hex & 255];
    const lum = (i: number) => d[i] * 0.3 + d[i + 1] * 0.59 + d[i + 2] * 0.11;
    let mean = 0; for (let i = 0; i < d.length; i += 4) mean += lum(i) / (d.length / 4);
    for (let i = 0; i < d.length; i += 4) { const f = Math.max(0.55, Math.min(1.3, 0.35 + 0.65 * lum(i) / mean)); for (let j = 0; j < 3; j++) d[i + j] = Math.min(255, to[j] * f); }
    g.putImageData(px, bx * k, by * k);
  }
  t = like.clone(); t.source = new THREE.TextureSource(c); t.needsUpdate = true;
  palettes.set(style, t);
  return t;
}

/** A hall's tiles lit as one level floor (their own chamfers showed as a pattern of eight-sided shapes across the flagstones painted on them). */
const levelled = new WeakSet<THREE.BufferGeometry>();
function levelTile(g: THREE.BufferGeometry) {
  if (levelled.has(g)) return;
  levelled.add(g); const n = g.getAttribute('normal'); if (!n) return;
  for (let k = 0; k < n.count; k++) if (n.getY(k) > 0.3) n.setXYZ(k, 0, 1, 0);
  n.needsUpdate = true;
}

/** A tree grown to its WoW zone's size (`tall_<kind>`, world.ts's TREE_GROW) has its trunk drawn out as well (Steve,
 *  2026-12-19: each zone like its WoW zone): WoW's trees carry their crowns high, clear of the camera, over long bare
 *  trunks, where the packs' sit low on short ones. Everything under `LIFT_AT` of its height stretches by `LIFT_BY`, and
 *  the crown above rides up on it unchanged. */
const TALL = 'tall_', LIFT_AT = 0.3, LIFT_BY = 2.3;
/** The kind a grown tree was before it grew. */
const bare = (kind: string) => (kind.startsWith(TALL) ? kind.slice(TALL.length) : kind);
/** A kind's alias (a grown tree: its own kind's, with its trunk lifted; `<kind>~<tint>`: in a zone's own colour, tints.ts). */
function aliasOf(kind: string): ((typeof ALIAS)[string] & { lift?: boolean; style?: SettleStyle | Paint }) | undefined {
  const own = repainted(kind);
  if (own) return own;
  const hall = hallAt(kind);
  if (hall) { // (a trainer's hall: Stormwind's or Orgrimmar's own, in the city it stands in's colours)
    const base = ALIAS[hall.hall.kind] ?? { file: hall.hall.kind }, look = HALL_LOOKS[hall.city], own = look.own?.[kind.split('_')[1]];
    return base.file.startsWith('t_') && !base.file.startsWith('t_sanctum') ? { ...base, style: own ?? look.paint } : { ...base, mul: (look.tints?.[kind.split('_')[1]] ?? look.tint).map((c, i) => c * (base.mul?.[i] ?? 1)) as [number, number, number] };
  }
  const pact = pactModel(kind);
  if (pact) return { file: pact };
  const cut = kind.indexOf('~');
  if (!kind.startsWith(TALL) && cut < 0) { const own = ALIAS[kind], file = own ? kind : capitalModel(kind); return own ?? (file === kind ? undefined : { file }); } // (a capital's hall: its own model)
  const b = bare(cut < 0 ? kind : kind.slice(0, cut)), base = ALIAS[b] ?? { file: b }, t = cut < 0 ? undefined : TINTS[kind.slice(cut + 1)];
  return { ...base, ...(kind.startsWith(TALL) && { lift: true }), ...(t && { mul: t.mul && base.mul ? t.mul.map((c, i) => c * base.mul![i]) as [number, number, number] : t.mul ?? base.mul, colour: { ...base.colour, ...(t.leaf && { Green: t.leaf, DarkGreen: t.leaf.map(c => c * 0.62) as [number, number, number] }), ...(t.wood && { Wood: t.wood }), ...(t.snow && { Snow: t.snow }) } }) };
}
/** Which model a kind is drawn from, and how it's reshaped (for scripts/playtest/walls.ts). */
export const modelOf = (kind: string) => { const a = aliasOf(kind); return { file: a?.file ?? kind, squash: a?.squash, lift: a?.lift ? { at: LIFT_AT, by: LIFT_BY } : undefined }; };
/** A tree's part with its trunk drawn out (`TALL`): in the model's own space (`matrix` applied), `top` its height. */
function lifted(geometry: THREE.BufferGeometry, matrix: THREE.Matrix4, top: number, by = LIFT_BY) {
  // (In plain floats: the packs' positions and normals are quantised to small integers, which won't hold the new ones.)
  const g = geometry.clone(), p = geometry.attributes.position, n = geometry.attributes.normal, at = top * LIFT_AT;
  const pos = new Float32Array(p.count * 3), nrm = n ? new Float32Array(n.count * 3) : null, v = new THREE.Vector3(), nm = new THREE.Matrix3().getNormalMatrix(matrix);
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i).applyMatrix4(matrix);
    pos.set([v.x, v.y < at ? v.y * by : v.y + at * (by - 1), v.z], i * 3);
    if (n && nrm) { v.fromBufferAttribute(n, i).applyMatrix3(nm).normalize(); nrm.set([v.x, v.y, v.z], i * 3); } // (a trunk's sides still face out, the crown only moved)
  }
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  if (nrm) g.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
  g.computeBoundingBox(); g.computeBoundingSphere();
  return g;
}
/** A matt material drawn with the plain diffuse light (Lambert) rather than the full physically based one, which works out
 *  a highlight for every pixel that matt ground, bark and stone hardly show: about half the work, on the materials that
 *  fill the screen (Steve, 2026-12-23: faster on phones). Shiny and metal ones are left as they are. */
function matt(m: THREE.Material): THREE.Material {
  const s = m as THREE.MeshStandardMaterial;
  if (!s.isMeshStandardMaterial || s.metalness > 0.2 || s.roughness < 0.6 || s.normalMap || s.roughnessMap || s.metalnessMap) return m;
  return new THREE.MeshLambertMaterial({ name: s.name, color: s.color, map: s.map, emissive: s.emissive, emissiveIntensity: s.emissiveIntensity, emissiveMap: s.emissiveMap, alphaMap: s.alphaMap,
    vertexColors: s.vertexColors, flatShading: s.flatShading, side: s.side, transparent: s.transparent, opacity: s.opacity, alphaTest: s.alphaTest, depthWrite: s.depthWrite });
}
/** A dungeon's pieces (scripts/dungeons.mjs) carry what glows in them as corners of no alpha, so each is one mesh and one
 *  draw: those burn in their own colour, the dark and the distance leaving them be. */
function glowing(mat: THREE.Material) {
  const before = mat.onBeforeCompile.bind(mat);
  mat.onBeforeCompile = (sh, r) => {
    sh.fragmentShader = '#define SELF_LIT\n#define OWN_GLOW\n' + sh.fragmentShader.replace('#include <common>', '#include <common>\nfloat selfLit = 0.0; vec3 ownGlow = vec3(0.0);')
      .replace('#include <color_fragment>', '#include <color_fragment>\n  selfLit = 1.0 - vColor.a; diffuseColor.a = 1.0; ownGlow = pow(vColor.rgb, vec3(0.45)); // (as built, before the painted detail)');
    before(sh, r);
  };
}
const WHITE = new THREE.Color(1, 1, 1);
/** What's drawn over all else, by its material: flames, steam and smoke. */
const AIRY = /^(flames|vapour)$/;
/** The bridges you walk over (maps/bridges.ts). */
const BRIDGE = /^lm_bridge_/;
/** A weapon drawn by hand (scripts/arms): its own picture is all its paint, whatever its name sounds like (a Spinebreaker is no pine). */
const hand = (m: THREE.Material) => m.name === PAINTED;
const partsCache = new Map<string, { geometry: THREE.BufferGeometry; material: THREE.Material; matrix: THREE.Matrix4; hides?: Hides; tall?: number; wide?: number }[]>();
function parts(kind: string, g: GLTF) {
  let p = partsCache.get(kind);
  if (p) return p;
  g.scene.updateMatrixWorld(true);
  const list: { geometry: THREE.BufferGeometry; material: THREE.Material; matrix: THREE.Matrix4; hides?: Hides; tall?: number; wide?: number }[] = [];
  const box = new THREE.Box3().setFromObject(g.scene), top = box.max.y, size = [top, Math.max(box.max.x - box.min.x, box.max.z - box.min.z)];
  g.scene.traverse(o => {
    const m = o as THREE.Mesh;
    if (!m.isMesh) return;
    let material = m.material as THREE.Material;
    const al = aliasOf(kind);
    if (al) {
      material = material.clone();
      const c = (material as THREE.MeshStandardMaterial).color, own = al.colour?.[material.name];
      if (own) c.setRGB(...own); else if (al.mul) c.setRGB(c.r * al.mul[0], c.g * al.mul[1], c.b * al.mul[2]);
      const map = al.maps?.[material.name];
      if (map) (material as THREE.MeshStandardMaterial).map = swapMap(map, (material as THREE.MeshStandardMaterial).map);
      const sheet = (material as THREE.MeshStandardMaterial).map;
      if (al.style && sheet) (material as THREE.MeshStandardMaterial).map = repaint(al.style, sheet);
      const glow = al.glow?.[material.name];
      if (glow) (material as THREE.MeshStandardMaterial).emissive.setRGB(...glow);
    }
    // A model shipped without normals is drawn flat-shaded (none now: scripts/smooth.mjs gives every model smoothed ones).
    if (!m.geometry.attributes.normal) { material = material.clone(); (material as THREE.MeshStandardMaterial).flatShading = true; }
    material = matt(material);
    // (Painted detail over the flat colours: paint.ts. Its own material per kind, as built and grown things differ.)
    const role = paintRole(bare(kind), al?.file ?? kind), painted = !isGear(bare(kind)) && !hand(m.material as THREE.Material);
    if (painted) { material = material.clone(); paintDetail(material, role, bare(kind), top * (al?.squash?.[1] ?? 1) > 0.25 && !/grass|tuft|field|furrow|circle|_ring|floor|_inlay|_lair_/.test(kind) && !AFLOAT.test(kind) && !BRIDGE.test(kind)); }
    const dungeon = kind.startsWith('dg_');
    if (dungeon) glowing(material);
    placed(material);
    if (painted) { const own = `see-paint-${role}${leafy(material) ? '-leafy' : ''}${dungeon ? '-glow' : ''}`; material.customProgramCacheKey = () => own; }
    const wind = windOf(al?.file ?? kind); // (trees, bushes and grass sway: gfx.ts)
    if (wind) windy(material, wind);
    const matrix = m.matrixWorld.clone(), own = role === 'floor' && painted ? slabbed(bare(kind), m.geometry, matrix) : m.geometry;
    if (al?.squash) matrix.premultiply(new THREE.Matrix4().makeScale(...al.squash));
    const high = top * (al?.squash?.[1] ?? 1);
    if (al?.lift) { const g = lifted(own, matrix, high); list.push({ geometry: g, material, matrix: new THREE.Matrix4() }); return; }
    const doors = splitDoorways(al?.file ?? kind, { geometry: own, matrix }, (m.material as THREE.MeshStandardMaterial).emissive?.getHex() > 0); // (its doorways, seen into: doorway.ts)
    if (doors) { const dark = doorwayMaterial(); placed(dark); dark.customProgramCacheKey = () => 'see-doorway'; list.push({ geometry: doors.doors, material: dark, matrix: new THREE.Matrix4() }); }
    const std = m.material as THREE.MeshStandardMaterial, e = std.emissive, burn = e && !std.map ? Math.max(e.r, e.g, e.b) * (std.emissiveIntensity ?? 1) : 0;
    const live = /^(lm_|dg_|t_)/.test(al?.file ?? kind) ? splitLiving(al?.file ?? kind, { geometry: doors?.rest ?? own, matrix }, burn > 0.002 ? Math.min(1, burn ** 0.45) : 0, std.color ?? WHITE) : null; // (its water, fires, glass and crystal: living.ts)
    if (live?.living) { const lit = livingMaterial(); placed(lit); lit.customProgramCacheKey = () => 'see-living'; list.push({ geometry: live.living, material: lit, matrix: new THREE.Matrix4() }); }
    if (live?.flames) list.push({ geometry: live.flames, material: flameMaterial(), matrix: new THREE.Matrix4() });
    const rest = live ? live.rest : doors?.rest ?? own;
    const stirs = rest && !al?.lift ? stirred(al?.file ?? kind, rest, matrix) : null; // (its banners, flags and sails: stirring.ts)
    if (stirs) { stirring(material, stirs.mill); list.push({ geometry: stirs.geometry, material, matrix: new THREE.Matrix4() }); }
    else if (rest) list.push({ geometry: rest, material, matrix });
  });
  { const cards = vapourCards(vapoursOf(aliasOf(kind)?.file ?? kind)); if (cards) list.push({ geometry: cards, material: vapourMaterial(), matrix: new THREE.Matrix4() }); } // (its steam, smoke and spray: vapours.ts)
  const arm = list.length > 0 && list.every(p => hand(p.material));
  if (!arm && /tree|oak|pine|palm|birch|willow|acacia|orchard|dead_|yew/.test(kind) && !/shrine|stump|log|^dg_|t_grove/.test(kind) && paintRole(bare(kind), aliasOf(kind)?.file ?? kind) === 'plant')
    for (const p of list) if (!leafy(p.material)) { const g = rooted(p, kind.length); if (g) p.geometry = g; } // (feet.ts)
  if (!isGear(kind) && !arm) paintHeights(list);
  if (!arm && crowned(`${bare(kind)} ${aliasOf(kind)?.file ?? kind}`) && paintRole(bare(kind), aliasOf(kind)?.file ?? kind) === 'plant') markCrown(list.filter(p => !AIRY.test(p.material.name)));
  const light = lightOf(aliasOf(kind)?.file ?? kind); if (light) list.push({ geometry: light, material: flameMaterial(), matrix: new THREE.Matrix4() }); // (what's only light: living.ts)
  const role = paintRole(bare(kind), aliasOf(kind)?.file ?? kind), k = aliasOf(kind)?.lift ? 1 + LIFT_AT * (LIFT_BY - 1) : 1;
  if (BRIDGE.test(kind)) for (const p of list) p.material.defines = { ...p.material.defines, ...NO_DECK }; // (its deck is its own: it isn't lifted by it again)
  const walkIn = BRIDGE.test(kind) && !kind.endsWith('_top') || LIGHT[aliasOf(kind)?.file ?? kind]?.some(l => l[0] === 'bubble'); // (you stand inside it, or on it: it never turns to glass)
  for (const p of list) if (!AIRY.test(p.material.name) && !walkIn) Object.assign(p, { hides: { built: role === 'built', slim: leafy(p.material) ? 0.8 : 1 }, tall: size[0] * k, wide: size[1] });
  if (/^lm_/.test(kind) && role === 'built' && !walkIn && !BRIDGE.test(kind) && size[1] > VILLAGE) { // (a village: each of its houses turns by itself)
    const hiders = list.filter(p => p.hides), bits = apart(hiders);
    if (bits) hiders.forEach((p, i) => { p.hides = { ...p.hides!, bits: bits[i] }; });
  }
  partsCache.set(kind, list);
  return list;
}

/** What's built wider than this (m) may be several houses (apart.ts). */
const VILLAGE = 14;

/** One prop as an ordinary group of meshes (for the odd piece placed by hand). */
/** Flat things lifted a hair off the ground, so they don't flicker against it as the camera moves. */
const LIFT: Record<string, number> = { hw_dirt_grave: 0.04, floor_tile: 0.09, lm_ritual_circle: 0.12, lm_fel_circle: 0.12 }; // (the crypt's tiles sit over its floor, which sits over the forest's ground)

/** A prop's meshes (geometry, material and where each sits in the model), as the world draws them. */
export async function propParts(kind: string) { return parts(kind, await loadProp(kind)); }

export async function propGroup(kind: string): Promise<THREE.Group> {
  const g = await loadProp(kind), out = new THREE.Group();
  for (const part of parts(kind, g)) {
    const m = new THREE.Mesh(part.geometry, part.material);
    m.applyMatrix4(part.matrix); m.castShadow = true; m.receiveShadow = true;
    out.add(m);
  }
  return out;
}

/** The ground: grass, worn to dirt along the paths and in clearings, stone in the ruins. */
/** The forest floor: grass, worn to soil along the paths, round the camps and in the ruins. Worked out at about 1 m a
 *  pixel (a million openness checks at full size took seconds on a phone; the paths are 5 m wide and the detail
 *  texture adds the grain), stretched smoothly over the whole world (the areas have floors of their own over it). */
export const GROUND = { w: WORLD.hw * 2, h: WORLD.hh * 2 };
/** How far (m) inside an area's floor its edges have done fading, so the ground beneath isn't drawn. */
const UNDER = 14;
function groundTexture(seed: number): THREE.Texture {
  const z = zone(seed), NX = 400, NZ = Math.round(400 * GROUND.h / GROUND.w);
  const img = new ImageData(NX, NZ);
  for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) {
    const x = -GROUND.w / 2 + (i + 0.5) / NX * GROUND.w, zz = -GROUND.h / 2 + (j + 0.5) / NZ * GROUND.h;
    const open = openness(z, { x, z: zz });
    const ruin = Math.hypot(x - z.ruins.x, zz - z.ruins.z) < z.ruins.r;
    const n = (Math.sin(x * 0.37 + zz * 0.21) + Math.sin(x * 0.11 - zz * 0.29) * 1.4) * 0.5;
    // (Inside the city's walls, no worn soil: its streets are cobbled and grass meets them cleanly.)
    const city = z.kind === 'town' && z.town && inTown(z.town, { x, z: zz }, 1);
    const dirt = ruin ? 1 : city ? 0 : Math.max(0, Math.min(1, 1 - open / 1.6 + n * 0.15));
    const grass = [74 + n * 10, 104 + n * 14, 52 + n * 6], soil = ruin ? [96, 92, 98] : [122 + n * 8, 98 + n * 6, 70 + n * 4];
    const k = (j * NX + i) * 4;
    for (let ch = 0; ch < 3; ch++) img.data[k + ch] = grass[ch] * (1 - dirt) + soil[ch] * dirt;
    img.data[k + 3] = Math.round(dirt * 255);
  }
  // Straight into a texture (not through the canvas, which would spoil the colours where alpha is low): alpha says how
  // much is soil, for ground.ts.
  const data = new Uint8Array(NX * NZ * 4), row = NX * 4;
  for (let j = 0; j < NZ; j++) data.set(img.data.subarray(j * row, (j + 1) * row), (NZ - 1 - j) * row);
  const t = new THREE.DataTexture(data, NX, NZ, THREE.RGBAFormat);
  t.colorSpace = THREE.SRGBColorSpace;
  t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true;
  t.anisotropy = 4; t.needsUpdate = true;
  return t;
}

/** How wide the city's paving is (m): its streets and the paths to its doors; the mask's pixels a metre; how soft its
 *  edge is (m: the stones give out one by one across it, not along a ruled line); the worn earth's reach past them. */
const CANYON_PAVE = 0xc49a80; // (Orgrimmar's flags: pale tan)
const PAVE = { street: 3.6, lane: 1.6, px: 8, edge: 0.45, wander: 0.35, round: 5 }; // (wander: little enough that a street looks one width all along, Steve 2026-12-27; round: how much of the Meeting Stone's own paving is left clear of cobbles, m)
/** The city's cobbles (Steve, 2026-12-21: the paving cut off "abruptly to the grass so looks like a cheap DS game"): a
 *  sheet over the walls' ground, its stones the cobble tile repeated every few metres, a soft mask where the streets, the
 *  square and the door paths are, wandering a little along their edges. Where the mask thins, the stones drop out one
 *  at a time (the joints first, then the smaller stones by their own grey in the stones' map), so the edge is ragged
 *  stone by stone with a few strays in the grass; under them a band of worn earth, broken, between paving and grass. */
function cobbleSheet(t: Town, tint?: number): THREE.Group {
  const W = t.wide + 8, H = t.deep + 8, x0 = t.x - W / 2, z0 = t.z - H / 2, P = PAVE.px;
  const c = document.createElement('canvas'); c.width = Math.round(W * P); c.height = Math.round(H * P);
  const g = c.getContext('2d')!;
  g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height);
  g.strokeStyle = g.fillStyle = '#fff'; g.lineCap = 'round';
  let s = (Math.round(t.x * 31 + t.z * 17) >>> 0) % 2147483646 + 1; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const at = (v: Vec) => [(v.x - x0) * P, (v.z - z0) * P] as const;
  const dab = (v: Vec, rad: number) => { const [x, y] = at(v); g.beginPath(); g.arc(x, y, rad * P, 0, Math.PI * 2); g.fill(); };
  const lines = [...t.streets.map(([a, b]) => [a, b, PAVE.street] as const), ...t.lanes.map(([a, b]) => [a, b, PAVE.lane] as const)];
  for (const [a, b, w] of lines) { g.lineWidth = w * P; g.beginPath(); g.moveTo(...at(a)); g.lineTo(...at(b)); g.stroke(); }
  // (Its edges wander: paving pushed out here, grass biting in there.)
  for (const [a, b, w] of lines) {
    const len = Math.hypot(b.x - a.x, b.z - a.z), n = Math.ceil(len / 0.9), nx = -(b.z - a.z) / (len || 1), nz = (b.x - a.x) / (len || 1);
    for (let k = 0; k <= n; k++) {
      const u = k / n, side = r() < 0.5 ? -1 : 1, out = r() < 0.6, off = w / 2 + (out ? 0.05 : -0.15);
      g.fillStyle = out ? '#fff' : '#000';
      dab({ x: a.x + (b.x - a.x) * u + nx * off * side, z: a.z + (b.z - a.z) * u + nz * off * side }, PAVE.wander * (0.3 + r() * 0.5));
    }
  }
  // (Never a bite out of the middle of a street: drawn again, narrower, on top.)
  g.fillStyle = '#fff';
  for (const [a, b, w] of lines) { g.lineWidth = Math.max(0.4, w - 1.4) * P; g.beginPath(); g.moveTo(...at(a)); g.lineTo(...at(b)); g.stroke(); }
  // (None under the Meeting Stone's round of paving: the two lay so close that the cobbles showed through it from afar.)
  const ring = t.pieces.find(p => p.kind === 't_meeting_ring'); if (ring) { g.fillStyle = '#000'; dab(ring, PAVE.round); }
  const mask = softened(c, PAVE.edge * P);
  const geo = new THREE.PlaneGeometry(W, H, Math.round(W / 2), Math.round(H / 2));
  geo.rotateX(-Math.PI / 2); geo.translate(t.x, 0, t.z);
  const gp = geo.getAttribute('position');
  for (let k = 0; k < gp.count; k++) gp.setY(k, hillAt(gp.getX(k), gp.getZ(k)) + 0.03);
  gridNormals(geo);
  // The worn earth: soil, darkened, where the mask has only begun, broken up by the stones' map at a larger scale.
  const earth = soilTile().clone(); earth.repeat.set(W / 3, H / 3); earth.needsUpdate = true;
  const ids = cobbleStones().clone(); ids.repeat.set(W / COBBLES, H / COBBLES); ids.needsUpdate = true;
  // Both in one sheet (Steve, 2026-12-23: the frame rate; as two they were painted over each other across the whole
  // screen). Earth from where the mask starts, thinning to nothing past the stones, patchy by the stones' map seen 3×
  // bigger; over it the stones, the joints only well inside, each stone by its own grey, the larger greys holding on
  // further out.
  const pave = new THREE.MeshLambertMaterial({ map: cobbleTile().clone(), ...(tint && { color: tint }), transparent: true, alphaMap: mask, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  pave.map!.repeat.set(W / COBBLES, H / COBBLES); pave.map!.needsUpdate = true;
  ids.updateMatrix(); earth.updateMatrix();
  pave.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { uStones: { value: ids }, uStonesM: { value: ids.matrix }, uEarth: { value: earth }, uEarthM: { value: earth.matrix } });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vStoneUv, vEarthUv;\nuniform mat3 uStonesM, uEarthM;').replace('#include <uv_vertex>', '#include <uv_vertex>\nvStoneUv = (uStonesM * vec3(uv, 1.0)).xy; vEarthUv = (uEarthM * vec3(uv, 1.0)).xy;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vStoneUv, vEarthUv;\nuniform sampler2D uStones, uEarth;').replace('#include <alphamap_fragment>', `{
  float m = texture2D(alphaMap, vAlphaMapUv).g, st = texture2D(uStones, vStoneUv).r, p = texture2D(uStones, vStoneUv * 0.31 + 0.17).r;
  float worn = smoothstep(0.04, 0.45, m) * (0.25 + 0.75 * smoothstep(0.1, 0.5, p)) * 0.7, thr = st < 0.1 ? 0.72 : 0.62 - st * 0.42, stone = smoothstep(thr - 0.03, thr + 0.03, m);
  diffuseColor.rgb = mix(texture2D(uEarth, vEarthUv).rgb * vec3(0.578, 0.456, 0.314), diffuseColor.rgb, stone); // (the soil tile, darkened)
  diffuseColor.a = 1.0 - (1.0 - worn) * (1.0 - stone);
}`);
    effects(sh); // (the zone's grade and light; its heights are in it already)
  };
  pave.customProgramCacheKey = () => 'cobble-pave';
  const grp = new THREE.Group();
  for (const g of tiles(geo, Math.round(W / 2), Math.round(H / 2))) {
    const m = new THREE.Mesh(g, pave); m.receiveShadow = true;
    m.renderOrder = -0.5; // (over the ground, under everything else see-through: loot in flight, beams, blob shadows; Steve 2026-12-20)
    grp.add(m);
  }
  return grp;
}

/** How wide a settlement's dirt paths are (m): its streets, the paths from its doors, the trodden square. */
const DIRT = { street: 3, lane: 1.8, square: 4.2, px: 8, fade: 22 }; // (fade: how far past the walls the zone's own roads are drawn in the same dirt, thinning out, m)
/** A settlement's dirt paths (Steve, 2026-12-17: "dirt paths between buildings, from the doors"): a sheet of packed
 *  earth over its ground, in the zone's road colour, where its streets, square and door paths are, out through each
 *  gate to meet the zone's road; the edges a little ragged, as feet wear them. */
function dirtSheet(t: Town, kind: string, zoneRoads?: Set<string>, other = false): THREE.Mesh {
  const W = t.wide + 16 + DIRT.fade * 2, H = t.deep + 16 + DIRT.fade * 2, x0 = t.x - W / 2, z0 = t.z - H / 2, P = DIRT.px;
  const c = document.createElement('canvas'); c.width = Math.round(W * P); c.height = Math.round(H * P);
  const g = c.getContext('2d')!;
  g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height);
  g.strokeStyle = g.fillStyle = '#fff'; g.lineCap = 'round';
  let s = (Math.round(t.x * 31 + t.z * 17) >>> 0) % 2147483646 + 1; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const at = (v: Vec) => [(v.x - x0) * P, (v.z - z0) * P] as const;
  const dab = (v: Vec, rad: number) => { const [x, y] = at(v); g.beginPath(); g.arc(x, y, rad * P, 0, Math.PI * 2); g.fill(); };
  // (Each path a line, then dabs scattered along its edges so they wander a little, and the odd bite of grass back.)
  const path = (a: Vec, b: Vec, w: number) => {
    g.lineWidth = w * P; g.beginPath(); g.moveTo(...at(a)); g.lineTo(...at(b)); g.stroke();
    const len = Math.hypot(b.x - a.x, b.z - a.z), n = Math.ceil(len / 0.7), nx = -(b.z - a.z) / (len || 1), nz = (b.x - a.x) / (len || 1);
    for (let k = 0; k <= n; k++) {
      const t = k / n, side = r() < 0.5 ? -1 : 1, off = w / 2 * (0.6 + r() * 0.4) * side;
      dab({ x: a.x + (b.x - a.x) * t + nx * off, z: a.z + (b.z - a.z) * t + nz * off }, w * (0.12 + r() * 0.22));
    }
  };
  const out = t.gates.map(gt => ({ x: gt.at.x + SIDE_OUT[gt.side].x * 7, z: gt.at.z + SIDE_OUT[gt.side].z * 7 }));
  t.gates.forEach((gt, k) => path(out[k], gt.at, DIRT.street));
  for (const [a, b] of t.streets) path(a, b, DIRT.street);
  for (const [a, b] of t.lanes) path(a, b, DIRT.lane);
  // (The zone's roads leaving the gates in the same dirt, thinning into the zone's own road paint over DIRT.fade m: so the
  // dirt doesn't stop at the end of the gate's path (Steve, 2026-12-19: "After the flags it looks like it stops suddenly").)
  if (zoneRoads) for (const k of zoneRoads) {
    const [cx, cz] = k.split(',').map(Number), m = { x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL };
    const d = Math.max(Math.abs(m.x - t.x) - t.wide / 2, Math.abs(m.z - t.z) - t.deep / 2);
    if (d < 0 || d > DIRT.fade + 4) continue;
    g.globalAlpha = Math.max(0, Math.min(1, 1 - (d - 6) / DIRT.fade)); dab(m, CELL * 0.6);
  }
  g.globalAlpha = 1;
  dab(t, DIRT.square);
  for (let k = 0; k < 10; k++) { const a = r() * 6.28; dab({ x: t.x + Math.cos(a) * DIRT.square * 0.9, z: t.z + Math.sin(a) * DIRT.square * 0.9 }, 0.8 + r() * 1.2); }
  g.fillStyle = '#000';
  for (let k = 0; k < 40; k++) { const a = r() * 6.28; dab({ x: t.x + Math.cos(a) * DIRT.square * 1.05, z: t.z + Math.sin(a) * DIRT.square * 1.05 }, 0.2 + r() * 0.3); }
  // (And worn earth round the foot of every building and wall, where nothing grows for the shade and the feet.)
  g.fillStyle = '#fff'; g.globalAlpha = 0.8;
  for (const p of t.pieces) if (p.r > 0.55) dab(p, p.r + 0.45 + r() * 0.4);
  g.globalAlpha = 1;
  const mask = softened(c, 0.35 * P);
  const earth = soilTile().clone(); earth.repeat.set(W / 3, H / 3); earth.needsUpdate = true;
  const tint = soilTint(kind, other); // (the desert's paths are sand and the snowfields' slush)
  const geo = new THREE.PlaneGeometry(W, H, Math.round(W / 2), Math.round(H / 2));
  geo.rotateX(-Math.PI / 2); geo.translate(t.x, 0, t.z);
  const gp = geo.getAttribute('position');
  for (let k = 0; k < gp.count; k++) gp.setY(k, hillAt(gp.getX(k), gp.getZ(k)) + 0.05);
  gridNormals(geo);
  const mat = new THREE.MeshLambertMaterial({ map: earth, color: tint, alphaMap: mask, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  mat.onBeforeCompile = sh => effects(sh); mat.customProgramCacheKey = () => 'dirt'; // (its heights are in it already: lifted again, it hung over the hills past the walls)
  const mesh = new THREE.Mesh(geo, mat);
  mesh.receiveShadow = true; mesh.renderOrder = -0.5; // (over the ground, under everything else see-through: loot in flight, beams, blob shadows; Steve 2026-12-20)
  return mesh;
}

/** Each look's ground: its rock, then its open ground. */
const FLOORS: Record<string, [string, string]> = { forest: ['#223e1a', '#2d5220'], cave: ['#1e1610', '#6e5a46'], swamp: ['#141c10', '#4c4630'], desert: ['#7a5630', '#c49a5c'], snow: ['#8c98a6', '#e2e8f0'],
  crypt: ['#141a16', '#4a5846'], peaks: ['#1a1210', '#4a3e3a'], haunted: ['#1c1a20', '#4e4436'], plains: ['#4a5e2c', '#7e9a48'], jungle: ['#16240f', '#46562c'], cove: ['#a8905c', '#dcc896'], canyons: ['#7a3a22', '#b07a48'], moonwood: ['#1e2a2c', '#3a5a52'], crater: ['#2a2016', '#6a6a34'], plague: ['#26231c', '#5a5440'], hinterlands: ['#2e3a26', '#56763a'], barrens: ['#6a4a2a', '#9c8a50'], felwood: ['#141a10', '#3a4424'] };

interface Chunk { ready: boolean }

export class WorldView {
  readonly group = new THREE.Group();
  private chunks = new Map<string, Chunk>();
  /** Every kind of scenery it has drawn (letGoProps). */
  readonly kinds = new Set<string>();
  /** The scenery: each part of each kind of model, over every chunk (cull.ts). */
  private pools = new Map<string, Pool>();
  private last = '';
  /** The small things underfoot (cover.ts), drawn near him only. */
  readonly cover: CoverView;
  /** `steps`: left for the caller to `build` a step at a time (the zone ahead, while you play on). */
  constructor(scene: THREE.Scene, private seed: number, steps = false) {
    scene.add(this.group);
    this.cover = new CoverView(seed);
    this.group.add(this.cover.group);
    if (!steps) for (const _ of this.layGround()) { /* (all at once) */ }
  }
  /** Its ground, painted and laid, in steps short enough to fit between frames. */
  *layGround(): Generator<void> {
    const seed = this.seed;
    const mat = new THREE.MeshLambertMaterial({ map: groundTexture(seed) });
    // (Past the zone's own floor, its country goes on in its own colour: green hills stood behind the desert's rocks, seen from behind him.)
    const dg0 = zone(seed).dungeons[0], past = dg0 && (FAR_LOOK[dg0.zone]?.floor ?? FLOORS[dg0.kind]);
    const scene = sceneKind(seed), capital = isCapital(scene) ? scene : null;
    const red = zone(seed).town?.canyon && FAR_LOOK[sceneKind(seed)]?.floor; // (Orgrimmar: the red earth of Durotar, open ground all of it)
    paintGround(mat, red ? new THREE.Color(red[0]).lerp(new THREE.Color(red[1]), 0.7) : past && new THREE.Color(past[0]).lerp(new THREE.Color(past[1]), 0.5), red ? 'durotar' : dg0?.zone, dg0?.kind); // (painted grass and soil up close: ground.ts)
    // The ground, rolling (terrain.ts): a 2 m grid lifted here, with its normals, so the hills catch the light (its own
    // shader isn't lifted again: it doesn't hand on to the terrain's).
    yield;
    const geo = new THREE.PlaneGeometry(GROUND.w, GROUND.h, Math.round(GROUND.w / 2), Math.round(GROUND.h / 2));
    yield;
    geo.rotateX(-Math.PI / 2);
    const gp = geo.getAttribute('position');
    for (let k = 0; k < gp.count; k++) gp.setY(k, floorAt(gp.getX(k), gp.getZ(k)));
    gridNormals(geo);
    // (In tiles, those off the screen left out; and none where an area's floor covers it whole, or the ground there was
    // painted twice over: well inside the floor's box, clear of its edges. None at all round built halls: halls.ts.)
    const covered = zone(seed).dungeons.map(({ box: b }) => [b.cx0 * CELL + UNDER, b.cz0 * CELL + UNDER, (b.cx1 + 1) * CELL - UNDER, (b.cz1 + 1) * CELL - UNDER]);
    this.ground(tiles(geo, Math.round(GROUND.w / 2), Math.round(GROUND.h / 2), 16, (x0, z0, x1, z1) => !zone(seed).dungeons[0]?.hall && !covered.some(c => x0 >= c[0] && z0 >= c[1] && x1 <= c[2] && z1 <= c[3])), mat, 0, -(capital ? CAPITAL_LOOKS[capital].drop ?? 0 : 0), 0, 1);
    // The city's streets, its square and the paths to its doors paved with cobbles (a sheet over the ground there,
    // the stones repeating, a soft-edged mask saying where).
    yield;
    const tz = zone(seed);
    if (tz.kind === 'town' && tz.town) {
      if (capital) for (const floor of capitalFloor(capital, tz.town)) this.group.add(floor);
      const stones = capital ? CAPITAL_LOOKS[capital].street : tz.town.canyon ? CANYON_PAVE : undefined; if (stones !== 0) this.group.add(cobbleSheet(capital ? cobbled(capital, tz.town) : tz.town, stones));
    }
    // (A settlement's streets, square and door paths: dirt; a hall's camp stands on its tiles.)
    else if (!tz.dungeons[0]?.hall) for (const t of townsIn(tz)) if (!laidAt(tz, t)) this.group.add(dirtSheet(t, tz.kind, tz.dungeons[0]?.road, tz.dungeons[0]?.patch?.has(`${Math.floor(t.x / CELL)},${Math.floor(t.z / CELL)}`)));
    if (tz.dungeons[0] && !tz.dungeons[0].dungeon) for (const m of yield* footingSheets(seed)) this.group.add(m); // (worn ground under its landmarks)
    // Underground floors: rough dark stone in the cave, cold grey flagstones under the crypt's tiles; black rock
    // elsewhere, with soft edges.
    for (const dg of zone(seed).dungeons) {
      yield;
      // Each area's floor covers its box (and on past it, away from the forest and the other area on that side).
      const b = dg.box, X0 = b.cx0, X1 = b.cx1;
      const Z0 = b.cz0, Z1 = b.cz1;
      // The open ground drawn a few pixels to the cell, then scaled up smoothly for soft edges (a canvas blur filter
      // per cell took seconds on a phone).
      const W = X1 - X0 + 1, H = Z1 - Z0 + 1, PX = Math.max(4, Math.min(16, Math.floor(1120 / Math.max(W, H)))), LO = 8; // (a zone's floor: about 1100 pixels across; laid out finer first, its roads and rock drawn round)
      const small = document.createElement('canvas'); small.width = W * LO; small.height = H * LO;
      const s = small.getContext('2d')!;
      // (Each area's rock, then its open ground: the swamp brown mud, the peaks dark ash, the haunted woods dead leaf
      // litter, the plains bright grass, the jungle a mossy floor.)
      const own = FAR_LOOK[dg.zone], FLOOR = { ...FLOORS }, road = own?.road ?? ROAD[dg.kind];
      if (own?.floor) FLOOR[dg.kind] = own.floor;
      if (dg.hall) FLOOR[dg.kind] = ['#0c0c10', dg.soft?.size && own?.lawn || '#26262a']; // (built halls: black past their walls; what isn't under tiles is a court's grass)
      s.fillStyle = FLOOR[dg.kind][0]; s.fillRect(0, 0, small.width, small.height);
      // (The zone's second country, `Cave.alt`, in its own colours: the plains' highlands a darker moorland green, the
      // canyons' Desolace grey dust.)
      const ALT_FLOOR: Record<string, [string, string]> = { plains: ['#34442a', '#5e7438'], canyons: ['#3e3c3a', '#858076'] }, other = dg.patch ?? dg.alt, alt = dg.patch ? own?.patch?.floor : dg.alt && ALT_FLOOR[dg.kind];
      if (alt) { s.fillStyle = alt[0]; for (const k of other!) { if (dg.open.has(k)) continue; const [cx, cz] = k.split(',').map(Number); s.fillRect((cx - X0) * LO, (cz - Z0) * LO, LO, LO); } }
      // (A blob round a cell, so the ground has no square corners.)
      const dot = (k: string, r: number) => { const [cx, cz] = k.split(',').map(Number); s.beginPath(); s.arc((cx - X0 + 0.5) * LO, (cz - Z0 + 0.5) * LO, LO * r, 0, Math.PI * 2); s.fill(); };
      {
        // (Open ground everywhere first, then the rock's floor as blobs under its heaps: the rocks give the shape.)
        for (const k of dg.open) { s.fillStyle = alt && other!.has(k) ? alt[1] : FLOOR[dg.kind][1]; dot(k, 1.1); }
        for (const k of dg.open) { s.fillStyle = alt && other!.has(k) ? alt[1] : FLOOR[dg.kind][1]; const [cx, cz] = k.split(',').map(Number); s.fillRect((cx - X0) * LO, (cz - Z0) * LO, LO, LO); }
        // (The Barrens' red dirt: broad patches of rust-orange earth through the khaki grass, as WoW's.)
        if (dg.kind === 'barrens') {
          const h = (i: number, j: number) => { const v = Math.sin(i * 127.1 + j * 311.7 + seed * 0.013) * 43758.5453; return v - Math.floor(v); };
          const noise = (cx: number, cz: number) => { const G = 6, i = Math.floor(cx / G), j = Math.floor(cz / G), fx = cx / G - i, fz = cz / G - j, sx = fx * fx * (3 - 2 * fx), sz = fz * fz * (3 - 2 * fz);
            const a0 = h(i, j), b0 = h(i + 1, j), c0 = h(i, j + 1), d0 = h(i + 1, j + 1); return a0 + (b0 - a0) * sx + (c0 - a0) * sz + (a0 - b0 - c0 + d0) * sx * sz; };
          for (const k of dg.open) { const [cx, cz] = k.split(',').map(Number), n = noise(cx, cz) + (h(cx, cz) - 0.5) * 0.12; if (n > 0.6) { s.fillStyle = n > 0.7 ? '#a8603a' : '#a07444'; dot(k, 0.9); } }
        }
        // (Roads: the zone's ground trodden paler, or darker where it's soft.)
        const ALT_ROAD: Record<string, string> = { plains: '#7e7c5a', canyons: '#a8a294' };
        for (const k of dg.road ?? []) { if (dg.deck?.has(k) && (dg.water.has(k) || dg.gully?.has(k))) continue; s.fillStyle = alt && other!.has(k) ? own?.patch?.road ?? ALT_ROAD[dg.kind] : road ?? '#a08a66'; dot(k, 0.85); }
        for (const k of dg.gully ?? []) { s.fillStyle = 'rgba(34, 24, 28, 0.36)'; dot(k, 1); } // (in its own shade)
      }
      const c = document.createElement('canvas'); c.width = W * PX; c.height = H * PX;
      const g = c.getContext('2d')!;
      g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(small, 0, 0, c.width, c.height);
      yield;
      const tex = baked(c); tex.colorSpace = THREE.SRGBColorSpace;
      yield;
      // (A 2 m grid, its heights baked in as the ground's are.)
      const Wm = W * CELL, Hm = H * CELL;
      const fgeo = new THREE.PlaneGeometry(Wm, Hm, W * 2, H * 2); // (2 m squares: the hills baked into it, terrain.ts)
      yield;
      fgeo.rotateX(-Math.PI / 2);
      { const fp = fgeo.getAttribute('position'), uv = fgeo.getAttribute('uv'), ox = (X0 + W / 2) * CELL, oz = (Z0 + H / 2) * CELL;
        for (let k = 0; k < fp.count; k++) { fp.setY(k, floorAt(fp.getX(k) + ox, fp.getZ(k) + oz)); uv.setXY(k, 0.5 + fp.getX(k) / Wm, 0.5 - fp.getZ(k) / Hm); }
        gridNormals(fgeo); }
      yield;
      const fmat = new THREE.MeshLambertMaterial({ map: tex });
      grainFloor(fmat, dg.zone ?? dg.kind, dg.kind, FLOOR[dg.kind][1], road, [Wm, Hm], alt?.[1]);
      // (over the forest's ground; the crypt's tiles are lifted over it, so they don't flicker against it)
      let floor = tiles(fgeo, W * 2, H * 2);
      // (A hall's stands over a drop: only the ground under its cells, and what goes down past them.)
      if (dg.hall) {
        for (const t of floor) cutFloor(t, dg, (X0 + W / 2) * CELL, (Z0 + H / 2) * CELL);
        floor = floor.filter(t => t.getIndex()!.count);
        const bits = hallBits(dg); this.group.add(bits.group); this.lit.set('hall', bits.lamps);
      }
      this.ground(floor, fmat, (X0 + W / 2) * CELL, 0.02, (Z0 + H / 2) * CELL, 2);
    }
  }

  /** A piece of the ground, in its tiles, at x, y, z: solid, and drawn after what stands on it (`order`), so none of it is
   *  painted where something hides it. */
  private ground(geos: THREE.BufferGeometry[], mat: THREE.Material, x: number, y: number, z: number, order: number) {
    for (const g of geos) {
      const m = new THREE.Mesh(g, mat);
      m.position.set(x, y, z); m.receiveShadow = true; m.renderOrder = order;
      this.group.add(m);
    }
  }

  /** Done with (another zone's come in): its small things, its chunks' instances and its own ground's meshes freed. */
  dispose() {
    this.cover.dispose();
    this.group.traverse(o => {
      const m = o as THREE.Mesh;
      if ((o as THREE.InstancedMesh).isInstancedMesh) (o as THREE.InstancedMesh).dispose();
      else if (m.isMesh && m.parent === this.group) { m.geometry.dispose(); for (const x of Array.isArray(m.material) ? m.material : [m.material]) { (x as THREE.MeshStandardMaterial).map?.dispose(); (x as THREE.MeshStandardMaterial).alphaMap?.dispose(); x.dispose(); } }
    });
    this.chunks.clear(); this.pools.clear();
  }

  /** The lamps, fires and windows of the scenery that's in, by chunk (light.ts). */
  private lit = new Map<string, Lamp[]>();
  *lamps(): Generator<Lamp> { for (const list of this.lit.values()) yield* list; }
  private dropChunk(k: string) {
    this.chunks.delete(k); this.lit.delete(k);
    for (const [name, p] of this.pools) { p.drop(k); if (p.empty) { p.close(); this.pools.delete(name); } }
  }
  /** Just before drawing: only the scenery in view. */
  cull(eye: Eye, seen: Seen[] = [], cam = eye.at, dt = 0) {
    drawFeet();
    if (this.groundSet !== this.seed) {
      this.groundSet = this.seed; const z = zone(this.seed), dg = z.dungeons[0], kind = dg?.zone ?? 'forest', own = FAR_LOOK[kind], paved = z.kind === 'town' || !!dg?.hall || !!dressOf(z.kind);
      const open = own?.floor?.[1] ?? FLOORS[dg?.kind ?? 'forest']?.[1] ?? '#4a5a3a';
      GROUND_OF.uFootGround.value.set(open).multiplyScalar(0.5); GROUND_OF.uFootClimb.value = paved ? 0 : 1;
    }
    for (const p of this.pools.values()) p.cull(eye);
    const turned = this.turned; for (const g of turned) g.to = 1;
    const was = new Set(turned); turned.clear();
    for (const p of this.pools.values()) p.look(seen, cam, turned);
    for (const g of was) if (!turned.has(g)) g.a = 1; // (off the screen)
    for (const g of turned) { g.a += (g.to - g.a) * (1 - Math.exp(-dt * BEHIND.ease)); if (g.to === 1 && g.a > 0.98) { g.a = 1; turned.delete(g); } }
    for (const p of this.pools.values()) p.fill();
  }
  private groundSet = -1;
  /** What's glass, or turning. */
  private turned = new Set<Glass>();

  /** Rebuild what's in range next frame (after the view distance changes). */
  refresh() { this.last = ''; }

  /** Call every frame with the warrior's position: builds chunks coming into range and drops ones left behind. */
  update(x: number, z: number) {
    this.cover.update(x, z, performance.now());
    // (Looked at again every RECHECK m, not only on crossing into another chunk: what's in range is measured from where
    // you are, so walking across one chunk left the next one's buildings unbuilt (the barracks, from the flight master).)
    const key = `${Math.floor(x / RECHECK)}:${Math.floor(z / RECHECK)}`;
    if (key === this.last) return;
    this.last = key;
    const r = Math.ceil(LOAD() / CHUNK) + 1;
    const cx0 = Math.floor(x / CHUNK), cz0 = Math.floor(z / CHUNK);
    for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) {
      const cx = cx0 + i, cz = cz0 + j, k = `${cx}:${cz}`;
      if (this.chunks.has(k)) continue;
      if (Math.hypot((cx + 0.5) * CHUNK - x, (cz + 0.5) * CHUNK - z) > LOAD()) continue;
      this.build(cx, cz, k);
    }
    for (const k of this.chunks.keys()) {
      const [cx, cz] = k.split(':').map(Number);
      if (Math.hypot((cx + 0.5) * CHUNK - x, (cz + 0.5) * CHUNK - z) > UNLOAD()) {
        this.dropChunk(k);
      }
    }
  }

  /** Build the chunks round a point and resolve once those within `near` m are ready (or after a few seconds anyway). */
  whenReady(x: number, z: number, near = 34): Promise<void> {
    this.last = ''; this.update(x, z); this.cover.fill(x, z);
    const mine = [...this.chunks.entries()].filter(([k]) => { const [cx, cz] = k.split(':').map(Number); return Math.hypot((cx + 0.5) * CHUNK - x, (cz + 0.5) * CHUNK - z) < near; }).map(([, c]) => c);
    return new Promise(res => {
      const t0 = performance.now();
      const check = () => (mine.every(c => c.ready) || performance.now() - t0 > 6000 ? (drawFeet(true), res()) : setTimeout(check, 40));
      check();
    });
  }

  /** How many chunks are loaded and built (for checks). */
  get loaded() { return [...this.chunks.values()].filter(c => c.ready).length; }

  private build(cx: number, cz: number, key: string) {
    const chunk: Chunk = { ready: false };
    this.chunks.set(key, chunk);
    const per = CHUNK / CELL, list: Prop[] = [];
    for (let i = 0; i < per; i++) for (let j = 0; j < per; j++) for (const p of cellProps(this.seed, cx * per + i, cz * per + j)) list.push(p);
    const lit = list.flatMap(p => lampOf(p, zoneKind(this.seed)) ?? []); if (lit.length) this.lit.set(key, lit);
    const kinds = [...new Set(list.map(p => p.kind))].filter(k => !k.startsWith('_')); // (`_`: invisible, the town walls' collision)
    for (const k of kinds) this.kinds.add(k);
    void Promise.all(kinds.map(k => loadProp(k).then(g => [k, g] as const))).then(loaded => {
      if (this.chunks.get(key) !== chunk) return; // dropped while loading
      const q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), hall = !!zone(this.seed).dungeons[0]?.hall, level = hall || dressOf(zoneKind(this.seed))?.build === 'houses'; // (a hall's landmarks stand on its tiles)
      const glass = new Map<Prop, Glass>(), glassOf = (p: Prop, { tall = 0, wide = 0, hides }: { tall?: number; wide?: number; hides?: Hides }) => { let g = glass.get(p); if (!g) glass.set(p, g = { a: 1, to: 1, tall: tall * p.scale * (p.sy ?? 1), wide: wide * p.scale }); hides?.bits?.forEach((b, i) => { const one = (g!.bits ??= Array.from({ length: BITS }, () => ({ a: 1, to: 1, tall: 0, wide: 0 })))[i]; if (b) one.tall = Math.max(one.tall, b.tall * p.scale); }); return g; }; // (one for all its parts)
      for (const [kind, g] of loaded) {
        const mine = list.filter(p => p.kind === kind);
        parts(kind, g).forEach((part, i) => {
          const at = mine.map(p => new THREE.Matrix4().compose(new THREE.Vector3(p.x, (kind.startsWith('hall_') ? (kind.endsWith('floor_tile') ? 0.045 : 0) : kind.startsWith('dg_') ? (/_floor[23]?(_(ice|forge|scrap|vat|red|deck|bare|frost|hall))?$/.test(kind) ? 0.085 : level || kind.includes('_lair_') ? 0.09 : 0) : hall && kind.startsWith('lm_') ? 0.09 : LIFT[kind] ?? 0) + (p.y ?? 0), p.z), q.setFromAxisAngle(up, p.rot), new THREE.Vector3(p.scale, p.scale * (p.sy ?? 1), p.scale)).multiply(part.matrix));
          // Only things taller than the knight's waist cast shadows (grass, bones, pebbles and tiles don't: the shadow
          // pass draws everything again, so small casters cost a lot for nothing you'd notice). Flat things receive them.
          if (!part.geometry.boundingBox) part.geometry.computeBoundingBox();
          const tall = AIRY.test(part.material.name) ? 0 : (part.geometry.boundingBox!.max.y - part.geometry.boundingBox!.min.y) * new THREE.Vector3().setFromMatrixScale(part.matrix).y * Math.max(...mine.map(p => p.scale * (p.sy ?? 1)));
          if (kind.startsWith('hall_') && kind.endsWith('floor_tile')) levelTile(part.geometry);
          const name = `${kind}|${i}`;
          let pool = this.pools.get(name);
          const most = (part.tall ?? 0) * Math.max(...mine.map(p => p.scale * (p.sy ?? 1))), hides = part.hides && most > BEHIND.head * 0.5 && !/floor|_inlay|^gn_/.test(kind) ? part.hides : null;
          if (!pool) this.pools.set(name, pool = new Pool(part.geometry, part.material, kind, this.group, { cast: false, receive: kind.endsWith('floor_tile') || /^dg_.*_floor/.test(kind) || kind.startsWith('rubble') || kind === 't_meeting_ring' }, hides));
          if (/^dg_.*_floor/.test(kind)) pool.order = -3.2; // (before the ground at -3, which is then never worked out under it)
          if (AIRY.test(part.material.name)) pool.order = 4;
          pool.add(key, at, tall > SHADOW_HEIGHT && !kind.startsWith('f_grass') && !kind.endsWith('floor_tile'), mine.map(p => glassOf(p, part)));
        });
      }
      // (Where two floors meet, one running out over the other: never along a line.)
      const seams = new Map<string, { kind: string; dx: number; dz: number; at: { x: number; z: number; rot: number }[] }>();
      for (let i = 0; i < per; i++) for (let j = 0; j < per; j++) for (const s of floorSeams(zone(this.seed), cx * per + i, cz * per + j)) {
        const name = `seam|${s.kind}|${s.dx},${s.dz}`; let one = seams.get(name); if (!one) seams.set(name, one = { ...s, at: [] });
        one.at.push({ x: (cx * per + i + 0.5) * CELL, z: (cz * per + j + 0.5) * CELL, rot: s.rot });
      }
      for (const [name, s] of seams) void loadProp(s.kind).then(g => {
        if (this.chunks.get(key) !== chunk) return;
        parts(s.kind, g).forEach((part, i) => {
          let pool = this.pools.get(`${name}|${i}`);
          if (!pool) { this.pools.set(`${name}|${i}`, pool = new Pool(part.geometry, seamMaterial(part.material, s.dx, s.dz), s.kind, this.group, { cast: false, receive: true })); pool.order = -0.6; } // (over the floors, under every shadow)
          pool.add(key, s.at.map(p => new THREE.Matrix4().compose(new THREE.Vector3(p.x, 0.11, p.z), q.setFromAxisAngle(up, p.rot), new THREE.Vector3(1, 1, 1)).multiply(part.matrix)), false);
        });
      });
      // (And a ploughed field, into the grass round it.)
      const fields = list.filter(p => p.kind.startsWith('lm_field_'));
      if (fields.length) {
        let pool = this.pools.get('turned|');
        if (!pool) { const t = turnedEarth(); this.pools.set('turned|', pool = new Pool(t.geometry, t.material, 'turned', this.group, { cast: false, receive: true })); pool.order = -0.5; }
        pool.add(key, fields.map(p => new THREE.Matrix4().makeTranslation(p.x, ON_GROUND.y, p.z)), false);
      }
      // (The soft shadow each tall thing throws on the ground: shade.ts.)
      for (const [name, at] of shadesOf(loaded.map(([kind, g]) => ({ kind, parts: parts(kind, g), props: list.filter(p => p.kind === kind) })), level || !!dressOf(zoneKind(this.seed)))) {
        let pool = this.pools.get(`shade|${name}`);
        if (!pool) this.pools.set(`shade|${name}`, pool = shadePool(name, this.group));
        pool.add(key, at, false);
      }
      // (And the dark edge where each meets the ground: feet.ts.)
      {
        const at = feetSheets(zone(this.seed), loaded.map(([kind, g]) => ({ kind, parts: parts(kind, g).filter(p => !AIRY.test(p.material.name)), props: list.filter(p => p.kind === kind) })), level || !!dressOf(zoneKind(this.seed)));
        if (at.at.length) { let pool = this.pools.get('feet|'); if (!pool) this.pools.set('feet|', pool = feetPool(this.group)); pool.add(key, at.at, false, at.of.map(p => glass.get(p) ?? { a: 1, to: 1, tall: 0, wide: 0 })); }
      }
      chunk.ready = true;
    });
  }
}
