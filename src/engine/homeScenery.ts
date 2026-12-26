// The old world's zones' own scenery (Steve, 2026-12-24: "Ensure all zones match their wow counterparts with relevant scenery"):
// what stands and grows in each in place of its shared look's, after the pictures of its WoW zone (the census: docs/environment.md).
// A zone with no row here keeps its look's (`WILD` and kin in world.ts). Laid out by `farProps`, as the far continents' is.
//
// `<model>~<tint>`: the model in a colour of the zone's own (`TINTS` in src/ui/tints.ts). An `un_`, `sn_` or `hw_` tree grows to
// its look's `TREE_GROW` where you walk among it, and thins by it, so `often` counts most of them out.
import type { Scenery } from './scenery';

type Bit = [kind: string, scale: number];
export interface HomeScenery extends Scenery {
  /** How thick its walked woods are, a cell (0.7 if left out). */
  thick?: number;
  /** What lines its roads: a fence and how often, a lamp post, its size and how often. */
  fence?: [string, number]; post?: [string, number, number];
  /** What grows in its shallows' edges, and how often. */
  reeds?: Bit[]; reedy?: number;
  /** What stands and grows in its other country (`Cave.patch`). */
  patch?: HomeScenery;
}
const all = (kinds: string[], tint: string, scale: number): Bit[] => kinds.map((k, i) => [tint ? `${k}~${tint}` : k, scale * (1 + (i % 3) * 0.08)]);
const PINES = ['un_pine_1', 'un_pine_3', 'un_pine_5', 'un_pine_2'], OAKS = ['un_oak_1', 'un_oak_3', 'un_oak_4'], SNOW_PINES = ['sn_pine_1', 'sn_pine_2', 'sn_pine_3', 'sn_pine_4', 'sn_pine_5'], WILLOWS = ['un_willow_1', 'un_willow_3', 'un_willow_4'], BARE = ['un_dead_1', 'un_dead_2'];
const CRAGS = ['lm_crag_a', 'lm_crag_b', 'lm_crag_c'], ROCKS = ['rock_a', 'rock_b', 'rock_c', 'rock_d'];
/** Crags for a zone's walls and edge, and boulders out in the open, in its own stone. */
const crags = (tint: string, scale = 2.6) => all(CRAGS, tint, scale), boulders = (tint: string, scale = 2.4) => all(ROCKS, tint, scale);
const tuft = (tint: string): Bit[] => [[`f_grass_1_a~${tint}`, 1.5], [`f_grass_2_a~${tint}`, 1.5]];
const BONES: Bit[] = [['hw_bone_a', 1.2], ['hw_ribcage', 1.1]];

export const HOME_SCENERY: Partial<Record<string, HomeScenery>> = {
  // ---- the Eastern Kingdoms ----
  // Elwynn: broad green oaks, stumps and logs, rail fences.
  plains: {
    rock: crags('elwynn'), wall: all(OAKS, 'oak', 2.1), trees: [...all(OAKS, 'oak', 2.2), ['un_oak_5~oak', 2]], solid: [...all(OAKS, 'oak', 2.1), ['rock_d', 2.4]], often: 0.06, thick: 0.62,
    dress: [['f_grass_1_a', 1.5], ['f_grass_2_a', 1.5], ['lm_fd_bracken~frond', 0.7], ['sw_flower_3', 3], ['un_log~brown', 1.8], ['un_stump~brown', 1.7]], dressing: 0.5, fence: ['lm_fence_rail', 0.5],
  },
  // Westfall: gold grass, few trees, all of them rust or olive, hay and rail fences.
  westfall: {
    rock: crags('ochre'), wall: [...all(OAKS, 'rust', 1.9), ...boulders('ochre', 3)], trees: all(OAKS, 'rust', 2), solid: [...all(OAKS, 'rust', 1.9), ['un_oak_5~olive', 1.9], ['lm_haystack', 1], ['lm_haystack', 1.1]], often: 0.035, thick: 0.4,
    dress: [...tuft('straw'), ['f_grass_1_a~straw', 1.7], ['un_stump~brown', 1.6], ['lm_haybale', 1], ['rock_e~ochre', 0.6]], dressing: 0.42, fence: ['lm_fence_rail', 0.42],
  },
  // Redridge: red-orange earth and rock, olive-gold trees.
  redridge: {
    heart: [...all(OAKS, 'olivegold', 2), ...crags('redridge', 1.2)],
    rock: crags('redridge'), wall: [...all(OAKS, 'olivegold', 1.9), ...boulders('redridge', 3)], trees: [...all(OAKS, 'olivegold', 2.1), ['un_oak_5~rust', 2]], solid: [...all(OAKS, 'olivegold', 2), ...boulders('redridge')], often: 0.055, thick: 0.5,
    dress: [...tuft('olivegold'), ['rock_e~redridge', 0.6], ['un_stump~brown', 1.6]], dressing: 0.42, fence: ['lm_fence_rail', 0.3],
  },
  // Duskwood: huge dark trees and bare ones, dark grass, fences and lanterns, graves only at its landmarks.
  haunted: {
    rock: crags('dusk'), wall: [...all(OAKS, 'dusk', 2.2), ['un_dead_1~black', 2.2]], trees: [...all(OAKS, 'dusk', 2.4), ...all(PINES, 'dusk', 2.3), ...all(BARE, 'black', 2.2)], solid: [...all(OAKS, 'dusk', 2.2), ...all(BARE, 'black', 2)], often: 0.055, thick: 0.62,
    dress: [...tuft('dusk'), ['un_stump~black', 1.8], ['un_log~black', 1.8], ['rock_e~dusk', 0.6]], dressing: 0.42, fence: ['dw_fence_rail', 0.45], post: ['hw_post_lantern', 3.4, 0.16],
  },
  // Deadwind Pass: grey-blue rock and gnarled grey trees, hardly a blade of grass.
  deadwind: {
    stands: 3, heart: [...crags('deadwind', 1.3), ...all(BARE, 'ashen', 2.1)],
    rock: crags('deadwind', 3), wall: [...boulders('deadwind', 3.6), ['un_dead_1~ashen', 2]], trees: all(BARE, 'ashen', 2.2), solid: [...all(BARE, 'ashen', 2.1), ...boulders('deadwind')], often: 0.05, thick: 0.3,
    dress: [['rock_e~deadwind', 0.6], ['rock_e~deadwind', 0.7], ...BONES], dressing: 0.28,
  },
  // Dun Morogh: blue-white pines, many of them.
  dunmorogh: {
    rock: [['sn_rock_1', 4.4], ['sn_rock_2', 4.6], ['sn_rock_3', 4.4]], wall: all(SNOW_PINES, 'bluesnow', 2), trees: all(SNOW_PINES, 'bluesnow', 2.1), solid: [...all(SNOW_PINES, 'bluesnow', 2), ['sn_rock_2', 2]], often: 0.11,
    dress: [['sn_bush_1', 1.2], ['sn_bush_2', 1.2], ['sn_stump', 1.7], ['sn_log', 1.7], ['sn_rock_2', 0.9]], dressing: 0.24,
  },
  // Loch Modan: green pines among grey-tan boulders.
  lochmodan: {
    rock: crags('modan'), wall: [...all(PINES, 'pine', 2.3), ...boulders('modan', 3.6)], trees: all(PINES, 'pine', 2.4), solid: [...all(PINES, 'pine', 2.3), ...boulders('modan', 2.6)], often: 0.075,
    dress: [['f_grass_1_a', 1.5], ['rock_e~modan', 0.6], ['un_log~brown', 1.7]], dressing: 0.42, fence: ['lm_fence_rail', 0.1],
  },
  // Wetlands: umbrella trees and willows over golden reeds.
  wetlands: {
    rock: crags('wet'), wall: [['lm_ft_nagra_b~marsh', 1.1], ['un_willow_1~marsh', 1.8], ['sw_reed_4~gold', 2.4]], trees: [['lm_ft_nagra_b~marsh', 1.4], ...all(WILLOWS, 'marsh', 1.7)], solid: [['lm_ft_nagra_a~marsh', 1.3], ['lm_ft_nagra_b~marsh', 1.4], ...all(WILLOWS, 'marsh', 1.7), ['rock_d~wet', 2.2]], often: 0.035,
    dress: [['sw_reed_3~gold', 2.2], ['sw_reed_4~gold', 2.2], ['sw_grass_4~gold', 2.4], ['sw_grass_3~gold', 2.4], ['lm_fd_bracken~frond', 0.8]], dressing: 0.45, reeds: [['sw_reed_4~gold', 2.5], ['sw_reed_3~gold', 2.4]], reedy: 0.55,
  },
  // Arathi: open golden-green moor, grey boulders, a few round pale trees, old dry-stone walls.
  arathi: {
    heart: [...all(OAKS, 'light', 1.9), ...crags('arathi', 1.2), ['lm_hillock', 1.2], ['lm_drystone', 1]],
    rock: crags('arathi'), wall: [...boulders('arathi', 3.6), ['un_oak_1~light', 1.9]], trees: all(OAKS, 'light', 2), solid: [...boulders('arathi', 2.6), ...all(OAKS, 'light', 1.9), ['lm_hillock', 1.2], ['lm_drystone', 1]], often: 0.035, thick: 0.35,
    dress: [...tuft('moor'), ['f_grass_1_a~moor', 1.7], ['rock_e~arathi', 0.6], ['lm_drystone', 1]], dressing: 0.45,
  },
  // Hillsbrad: pines turning yellow, red and green together.
  hillsbrad: {
    rock: crags('hillsbrad'), wall: [['un_pine_1~pine', 2.3], ['un_pine_3~yellow', 2.3], ['un_pine_5~russet', 2.2], ['rock_a~hillsbrad', 4]], trees: [...all(PINES, 'pine', 2.4), ...all(['un_pine_1', 'un_pine_3'], 'yellow', 2.4), ['un_pine_5~russet', 2.3]], solid: [['un_pine_1~pine', 2.3], ['un_pine_3~yellow', 2.3], ['un_pine_5~russet', 2.2], ['un_pine_2~pine', 2.2], ['un_pine_4~yellow', 2.2], ['rock_d~hillsbrad', 2.4]], often: 0.075,
    dress: [['f_grass_1_a', 1.5], ['f_grass_2_a', 1.5], ['sw_flower_3', 3], ['rock_e~hillsbrad', 0.6], ['un_stump~brown', 1.6]], dressing: 0.45, fence: ['lm_fence_rail', 0.32],
  },
  // Alterac: grey boulders, yellow and green pines, snow lying thin between.
  alterac: {
    rock: [...crags('alterac'), ['sn_rock_1', 4.2]], wall: [['un_pine_1~pine', 2.3], ['un_pine_3~olivepine', 2.2], ['sn_pine_2', 2], ['rock_b~alterac', 4]], trees: [...all(PINES, 'pine', 2.3), ['un_pine_3~olivepine', 2.3]], solid: [['un_pine_1~pine', 2.2], ['un_pine_3~olivepine', 2.2], ['sn_pine_1', 2], ...boulders('alterac', 2.6)], often: 0.075,
    dress: [['rock_e~alterac', 0.6], ['sn_bush_1', 1.1], ['sn_stump', 1.6], ['sn_rock_2', 0.8]], dressing: 0.3,
  },
  // The Hinterlands: dark pines, tall and close, and orange boulders.
  hinterlands: {
    rock: crags('hinter'), wall: [...all(PINES, 'darkpine', 2.4), ['rock_a~hinter', 4]], trees: all(PINES, 'darkpine', 2.6), solid: [...all(PINES, 'darkpine', 2.5), ...boulders('hinter', 2.6)], often: 0.085,
    dress: [['f_grass_1_a', 1.5], ['lm_fd_bracken~frond', 0.9], ['rock_e~hinter', 0.6], ['un_log~brown', 1.8], ['un_stump~brown', 1.7]], dressing: 0.42,
  },
  // Silverpine: tall blue-green pines in the gloom, grey-green rock.
  silverpine: {
    rock: crags('silverpine'), wall: [...all(PINES, 'silver', 2.4)], trees: all(PINES, 'silver', 2.7), solid: [...all(PINES, 'silver', 2.6), ['rock_d~silverpine', 2.4]], often: 0.075, thick: 0.6,
    dress: [...tuft('silver'), ['lm_fd_bracken~frond', 0.8], ['un_log~black', 1.8], ['un_stump~black', 1.7], ['rock_e~silverpine', 0.6]], dressing: 0.4, fence: ['dw_fence_rail', 0.12],
  },
  // Tirisfal: olive pines and dead ones, orange rock.
  tirisfal: {
    rock: crags('tirisfal'), wall: [...all(PINES, 'olivepine', 2.4), ['un_dead_1~brown', 2.1]], trees: [...all(PINES, 'olivepine', 2.6), ['un_dead_1~brown', 2.2]], solid: [...all(PINES, 'olivepine', 2.5), ['un_dead_2~brown', 2.1], ['rock_d~tirisfal', 2.4]], often: 0.065, thick: 0.55,
    dress: [...tuft('sick'), ['un_stump~brown', 1.7], ['rock_e~tirisfal', 0.6], ['hw_pumpkin', 1.6], ['f_grass_1_a~sick', 1.7]], dressing: 0.4, fence: ['dw_fence_rail', 0.3], post: ['hw_post_lantern', 3.2, 0.08],
  },
  // The Western Plaguelands: olive-brown pines, broken farm fences.
  plague: {
    rock: crags('blight'), wall: [...all(PINES, 'sick', 2.3), ['un_dead_1~brown', 2.1]], trees: [...all(PINES, 'sick', 2.4), ['un_dead_2~brown', 2.2]], solid: [...all(PINES, 'sick', 2.3), ['un_dead_1~brown', 2.1], ['rock_b~blight', 2.4]], often: 0.065, thick: 0.45,
    dress: [...tuft('sick'), ['rock_e~blight', 0.6], ['un_stump~brown', 1.6], ['un_log~brown', 1.7], ...BONES], dressing: 0.36, fence: ['lm_fence_broken', 0.4],
  },
  // The Eastern Plaguelands: rust-red conifers, burnt-orange ground, great tan toadstools.
  epl: {
    rock: crags('scourge'), wall: [...all(PINES, 'rustpine', 2.3), ['lm_ft_shroom_a~tan', 1]], trees: [...all(PINES, 'rustpine', 1.8), ['lm_ft_shroom_b~tan', 1.2]], solid: [...all(PINES, 'rustpine', 1.8), ...all(PINES, 'rustpine', 1.6), ['lm_ft_shroom_a~tan', 1.2], ['lm_ft_shroom_b~tan', 1], ['un_dead_2~brown', 2.1]], often: 0.06, thick: 0.45,
    dress: [...tuft('rust'), ['lm_frock_havenlow', 0.35], ['un_stump~brown', 1.6], ['lm_fd_shroom~tan', 0.8], ...BONES], dressing: 0.34, fence: ['lm_fence_broken', 0.28],
  },
  // Badlands: red rock and orange boulders, dead trees with their arms up.
  badlands: {
    stands: 3, heart: [...crags('badland', 1.3), ...boulders('badland', 6.5), ['un_dead_1~brown', 1.9]],
    rock: [['sv_cliff_2~badland', 1], ['sv_cliff_3~badland', 1], ...boulders('badland', 5.4)], wall: boulders('badland', 3.4), trees: all(BARE, 'brown', 2), solid: [...boulders('badland', 2.6), ...all(BARE, 'brown', 1.9)], often: 0.04,
    dress: [['rock_e~badland', 0.6], ['sv_tuft', 1.9], ['sv_grass_b', 1.8], ...BONES], dressing: 0.3,
  },
  // The Searing Gorge: burnt brown rock and burnt trees.
  searinggorge: {
    stands: 3, heart: [...crags('searing', 1.3), ...boulders('searing', 6.5), ['un_dead_1~black', 2]],
    rock: boulders('searing', 5.6), wall: [...boulders('searing', 3.6), ['un_dead_1~black', 2]], trees: all(BARE, 'black', 2), solid: [...boulders('searing', 2.8), ...all(BARE, 'black', 2)], often: 0.05,
    dress: [['rock_e~searing', 0.6], ['rb_stone_l', 1.4], ...BONES], dressing: 0.28,
  },
  // The Burning Steppes: black rock, spikes of burnt trees.
  peaks: {
    stands: 3, heart: [...crags('steppe', 1.3), ['lm_obsidian_b', 0.8], ['lm_basalt', 0.4], ...all(BARE, 'black', 2.1)],
    rock: [...boulders('steppe', 5.6), ['lm_basalt', 1.3], ['lm_obsidian_a', 1.2]], wall: [...boulders('steppe', 3.6), ['un_dead_2~black', 2]], trees: all(BARE, 'black', 2), solid: [...boulders('steppe', 2.8), ...all(BARE, 'black', 2.1), ...all(BARE, 'black', 1.9), ['lm_obsidian_b', 0.8]], often: 0.055,
    dress: [['rock_e~steppe', 0.8], ['lm_obsidian_b', 0.4], ...BONES], dressing: 0.3,
  },
  // The Swamp of Sorrows: mossy willows and roots over reeds, an orange-brown gloom.
  swamp: {
    rock: [['un_willow_2~moss', 2.4], ['un_willow_dead', 2.3], ['rock_a~wet', 4]], wall: [...all(WILLOWS, 'moss', 2.3), ['un_willow_dead', 2.2]], trees: all(WILLOWS, 'moss', 2.4), solid: [...all(WILLOWS, 'moss', 2.2), ['un_willow_dead', 2.1]], often: 0.06,
    dress: [['sw_reed_3', 2.2], ['sw_reed_4', 2.2], ['sw_grass_4', 2.4], ['sw_grass_3', 2.4], ['sw_mush_3', 2.6], ['un_log~brown', 1.8], ['sw_vine', 2]], dressing: 0.42, reeds: [['sw_reed_4', 2.5], ['sw_reed_3', 2.4]], reedy: 0.55,
  },
  // The Blasted Lands: red earth and rock, hardly a tree.
  blastedlands: {
    stands: 3, heart: [...crags('blasted', 1.4), ...boulders('blasted', 6.5), ['un_dead_1~black', 1.9]],
    rock: [['sv_cliff_2~blasted', 1], ['sv_cliff_4~blasted', 1], ...boulders('blasted', 5.4)], wall: boulders('blasted', 3.6), trees: all(BARE, 'black', 1.9), solid: [...boulders('blasted', 2.8), ...boulders('blasted', 2.2), ['un_dead_1~black', 1.9]], often: 0.04,
    dress: [['rock_e~blasted', 0.6], ['rock_e~blasted', 0.7], ...BONES], dressing: 0.28,
  },
  // ---- Kalimdor ----
  // Teldrassil: great trees in magenta and purple, some olive, over green ground.
  teldrassil: {
    rock: crags('teldrassil'), wall: [...all(OAKS, 'magenta', 2.4), ['un_oak_1~purple', 2.4]], trees: [...all(OAKS, 'magenta', 2.8), ...all(OAKS, 'purple', 2.8), ['un_oak_3~olive', 2.6]], solid: [['un_oak_1~magenta', 2.6], ['un_oak_3~purple', 2.6], ['un_oak_4~magenta', 2.5], ['un_oak_5~olive', 2.4]], often: 0.08, thick: 0.7,
    dress: [['mw_bush', 2.2], ['mw_grass', 1.6], ['mw_mush', 2.6], ['mw_flower', 3], ['lm_fd_bracken~frond', 0.9], ['un_log~brown', 1.8]], dressing: 0.45,
  },
  // Darkshore: grey-olive conifers on pale trunks, grey ground, bracken.
  darkshore: {
    rock: crags('darkshore'), wall: all(PINES, 'shore', 2.2), trees: all(PINES, 'shore', 1.7), solid: [...all(PINES, 'shore', 1.6), ['rock_d~darkshore', 2.4]], often: 0.09, thick: 0.6,
    dress: [['lm_fd_bracken~frond', 1], ['lm_fd_bracken~frond', 0.8], ['rock_e~darkshore', 0.6], ['un_log~grey', 1.8], ['f_grass_1_a~silver', 1.5]], dressing: 0.42,
  },
  // Moonglade: rounded dark teal trees.
  moonglade: {
    rock: crags('moonglade'), wall: all(OAKS, 'teal', 2.4), trees: all(OAKS, 'teal', 2.8), solid: [...all(OAKS, 'teal', 2.6), ['mw_rock', 2.2]], often: 0.07, thick: 0.6,
    dress: [['mw_grass', 1.6], ['mw_bush', 2], ['mw_flower', 3], ['mw_mush', 2.4], ['lm_fd_bracken~frond', 0.8]], dressing: 0.45,
  },
  // Stonetalon: red rock, green pines and dead snags.
  canyons: {
    rock: [['sv_cliff_2', 1], ['sv_cliff_3', 1], ['sv_cliff_4', 1], ['sv_rock_c', 6]], wall: [...all(PINES, 'pine', 2.2), ['sv_rock_b', 3.6]], trees: all(PINES, 'pine', 2.3), solid: [...all(PINES, 'pine', 2.2), ['un_dead_1~brown', 2], ['sv_rock_d', 2.6]], often: 0.075,
    dress: [['sv_pebble', 2.2], ['sv_rock_e', 0.7], ['f_grass_1_a~olivegold', 1.6], ['un_stump~brown', 1.6], ['un_log~brown', 1.7]], dressing: 0.32,
  },
  // Durotar: orange-red earth, rounded rocks, flat acacias, cacti.
  durotar: {
    stands: 3, heart: [...crags('durotar', 1.2), ...boulders('durotar', 6.5), ['sv_acacia', 2], ['sv_acacia_b', 2], ['ds_cactus_3', 1.7], ['ds_cactus_4', 1.7]],
    rock: [['sv_cliff_2~durotar', 1], ['sv_cliff_3~durotar', 1], ...boulders('durotar', 5.4)], wall: [...boulders('durotar', 3.6), ['ds_cactus_4', 1.6]], trees: [['sv_acacia', 2]], solid: [...boulders('durotar', 2.6), ['sv_acacia', 2], ['sv_acacia_b', 2], ['ds_cactus_3', 1.6], ['ds_cactus_4', 1.6], ['ds_cactus_2', 1.6]], often: 0.045,
    dress: [['rock_e~durotar', 0.6], ['sv_tuft', 1.9], ['sv_grass_b', 1.8], ['ds_cactus_1', 1.2], ...BONES], dressing: 0.3,
  },
  // Mulgore: a pale gold-green sea of grass, cream rock, tall lone pines.
  mulgore: {
    rock: crags('cream'), wall: [...boulders('cream', 3.6), ['un_pine_1~pale', 2.4]], trees: all(PINES, 'pale', 2), solid: [...all(PINES, 'pale', 2), ['rock_d~cream', 2.4]], often: 0.035, thick: 0.35,
    dress: [...tuft('meadow'), ['f_grass_1_a~meadow', 1.8], ['sw_flower_3', 3], ['rock_e~cream', 0.6]], dressing: 0.5,
  },
  // Thousand Needles: tan mesas on cracked pale ground.
  thousandneedles: {
    stands: 3, heart: [...crags('needles', 1.4), ...boulders('needles', 6.5), ['un_dead_1~brown', 1.8], ['ds_cactus_4', 1.6]],
    rock: [['sv_cliff_2~needles', 1.1], ['sv_cliff_3~needles', 1.1], ['sv_cliff_4~needles', 1.1], ['rock_c~needles', 6]], wall: boulders('needles', 3.6), trees: all(BARE, 'brown', 1.9), solid: [...boulders('needles', 2.8), ['un_dead_1~brown', 1.8], ['ds_cactus_4', 1.5]], often: 0.032,
    dress: [['rock_e~needles', 0.6], ['sv_tuft', 1.8], ...BONES], dressing: 0.24,
  },
  // Dustwallow: brown mire, bare trees and mossy ones, gold-brown reeds.
  dustwallow: {
    rock: [['un_willow_dead', 2.4], ['un_willow_1~moss', 2.4], ['rock_b~wet', 4]], wall: [['un_willow_dead', 2.2], ...all(WILLOWS, 'moss', 2.2), ['un_dead_1~brown', 2.2]], trees: all(WILLOWS, 'moss', 2.3), solid: [['un_dead_1~brown', 2.2], ['un_dead_2~brown', 2.2], ['un_willow_dead', 2.1], ...all(WILLOWS, 'moss', 2.2)], often: 0.065,
    dress: [['sw_reed_3~reed', 2.2], ['sw_reed_4~reed', 2.2], ['sw_grass_4~reed', 2.4], ['un_log~brown', 1.8], ['sw_mush_3', 2.4]], dressing: 0.42, reeds: [['sw_reed_4~reed', 2.5], ['sw_reed_3~reed', 2.4]], reedy: 0.6,
  },
  // Tanaris: pale cream sand and rock, cacti, the odd palm.
  desert: {
    stands: 3, heart: [...crags('sand', 1.2), ...boulders('sand', 6.5), ['ds_cactus_3', 1.8], ['ds_cactus_4', 1.9], ['pk_palm_1', 1.9]],
    rock: boulders('sand', 5.6), wall: [...boulders('sand', 3.6), ['ds_cactus_4', 1.7], ['ds_cactus_3', 1.7]], trees: [['pk_palm_1', 2]], solid: [...boulders('sand', 2.8), ['ds_cactus_3', 1.7], ['ds_cactus_4', 1.8], ['ds_cactus_2', 1.6], ['pk_palm_1', 1.9]], often: 0.036,
    dress: [['rock_e~sand', 0.6], ['ds_cactus_1', 1.2], ['ds_cactus_5', 1.2], ['ds_grass_3', 1.6], ['ds_grass_4', 1.6], ...BONES], dressing: 0.2,
  },
  // Silithus: tan-brown waste, purple and amber crystal, the hives' spikes.
  silithus: {
    stands: 3, heart: [...crags('silithus', 1.2), ...boulders('silithus', 6.5), ['lm_hive_spike', 1.5], ['lm_hive_arch', 1], ['lm_shards_a', 1]],
    rock: [...boulders('silithus', 5.6), ['lm_hive_spike', 2]], wall: [...boulders('silithus', 3.6), ['lm_hive_spike', 1.6]], trees: [['lm_hive_spike', 1.6]], solid: [...boulders('silithus', 2.8), ['lm_hive_spike', 1.4], ['lm_hive_arch', 1], ['lm_shards_a', 1], ['lm_red_crystal', 0.8]], often: 0.04,
    dress: [['rock_e~silithus', 0.6], ['lm_shards_b', 0.4], ['lm_hive_spike', 0.45], ['ds_grass_3', 1.6], ...BONES], dressing: 0.24,
  },
  // Azshara: orange grass under red, orange and gold conifers, bare black trees, grey-brown rock.
  cove: {
    rock: [...crags('azshara'), ['pk_cliff_2~azshara', 0.9]], wall: [['un_pine_1~orange', 2.3], ['un_pine_3~russet', 2.3], ['un_oak_1~gold', 2], ['rock_a~azshara', 4]], trees: [['un_pine_1~orange', 2.4], ['un_pine_3~russet', 2.4], ['un_pine_5~gold', 2.4]], solid: [['un_pine_1~orange', 2.4], ['un_pine_3~russet', 2.4], ['un_pine_5~gold', 2.4], ['un_oak_1~gold', 2.1], ['un_oak_3~orange', 2.1], ['un_dead_1~black', 2.2], ['rock_d~azshara', 2.4]], often: 0.045,
    dress: [...tuft('orange'), ['f_grass_1_a~orange', 1.7], ['rock_e~azshara', 0.6], ['lm_driftwood', 1], ['un_stump~brown', 1.6]], dressing: 0.42,
  },
  // Winterspring: tall snowy pines with violet in their shadows.
  snow: {
    rock: [['sn_rock_1', 4.6], ['sn_rock_2', 4.8], ['sn_rock_3', 4.4], ['sn_rock_4', 4.4]], wall: all(SNOW_PINES, 'violetsnow', 2.1), trees: all(SNOW_PINES, 'violetsnow', 2.3), solid: [...all(SNOW_PINES, 'violetsnow', 2.2), ['sn_rock_2', 2.2]], often: 0.1,
    dress: [['sn_bush_1', 1.2], ['sn_bush_2', 1.2], ['sn_rock_2', 0.9], ['sn_stump', 1.7], ['sn_log', 1.7]], dressing: 0.24,
  },
  // ---- the lands round Silvermoon, and the draenei's isles (models: scripts/blender/lm_newlands.py) ----
  // Eversong: great cream trunks under gold, small red and rose trees, tan thumbs of rock, dark firs by the trolls' lake; curled lamps
  // and bowed rails by every road. The Dead Scar: burnt spikes, bones, char.
  eversong: {
    heart: [['lm_ft_ever_a', 1.5], ['lm_ft_ever_a', 1.35], ['lm_ft_ever_b', 1.4], ['lm_frock_ever', 0.9]],
    rock: [['lm_frock_ever', 1.7], ['lm_frock_ever', 1.45], ['lm_frock_ever', 1.95]], wall: [['lm_ft_ever_b', 1.3], ['lm_ft_everred', 1.4], ['lm_frock_ever', 1], ['lm_ft_ever_a', 1.2]], trees: [['lm_ft_ever_a', 1.45], ['lm_ft_ever_b', 1.4], ['lm_ft_everred', 1.4], ['lm_ft_ever_a', 1.6], ['lm_ft_everrose', 1.35], ['lm_ft_everred', 1.2], ['lm_ft_everfir', 1.2]],
    solid: [['lm_ft_ever_a', 1.4], ['lm_ft_everred', 1.35], ['lm_ft_ever_b', 1.3], ['lm_ft_everrose', 1.25], ['lm_frock_everlow', 1.1], ['lm_ft_everred', 1.15]], often: 0.05, thick: 0.5,
    dress: [['lm_fd_evergrass', 1], ['lm_fd_evergrass', 1.25], ['lm_fd_everbloom', 1], ['lm_fd_everpetals', 1.3], ['lm_fd_everpetals', 1], ['lm_frock_everlow', 0.35]], dressing: 0.44, fence: ['lm_everrail', 0.4], post: ['lm_everlamp', 1.25, 0.2],
    patch: {
      rock: [['lm_frock_scar', 1.7], ['lm_frock_scar', 1.4]], wall: [['lm_ft_scar', 1.3], ['lm_frock_scar', 1.1]], trees: [['lm_ft_scar', 1.4], ['lm_ft_scar', 1.2]], solid: [['lm_ft_scar', 1.3], ['lm_ft_scar', 1.1], ['lm_frock_scar', 0.8]], often: 0.045, thick: 0.35,
      dress: [['lm_fd_scarbones', 1.1], ['lm_fd_scarspike', 1.2], ['lm_fd_scarspike', 0.9], ['hw_bone_a', 1.2], ['lm_frock_scar', 0.25]], dressing: 0.34,
    },
  },
  // The Ghostlands: bone-pale dead trees hung with web, a few still black with leaf, blue slate, teal weed, wound-up grey stems.
  ghostlands: {
    heart: [['lm_ft_ghost_a', 1.3], ['lm_ft_ghost_c', 1.4], ['lm_frock_ghost', 0.9]],
    rock: [['lm_frock_ghost', 1.7], ['lm_frock_ghost', 1.45], ['lm_frock_ghost', 1.95]], wall: [['lm_ft_ghost_a', 1.1], ['lm_ft_ghost_c', 1.3], ['lm_frock_ghost', 1]], trees: [['lm_ft_ghost_a', 1.35], ['lm_ft_ghost_b', 1.4], ['lm_ft_ghost_c', 1.5], ['lm_ft_ghost_a', 1.2]],
    solid: [['lm_ft_ghost_a', 1.25], ['lm_ft_ghost_b', 1.3], ['lm_ft_ghost_c', 1.35], ['lm_frock_ghostlow', 1.1], ['lm_ft_ghost_a', 1.1]], often: 0.05, thick: 0.5,
    dress: [['lm_fd_ghostfern', 1.1], ['lm_fd_ghostfern', 0.9], ['lm_fd_ghostbloom', 1], ['lm_fd_curlweed', 1.1], ['lm_fd_ghostcaps', 0.8], ['lm_frock_ghostlow', 0.35]], dressing: 0.42, fence: ['dw_fence_rail~deadwind', 0.22], post: ['lm_ghostlamp', 1.25, 0.18],
    patch: {
      rock: [['lm_frock_scar', 1.7], ['lm_frock_scar', 1.4]], wall: [['lm_ft_scar', 1.3], ['lm_frock_scar', 1.1]], trees: [['lm_ft_scar', 1.4], ['lm_ft_ghost_a', 1.1]], solid: [['lm_ft_scar', 1.3], ['lm_ft_scar', 1.1], ['lm_frock_scar', 0.8]], often: 0.045, thick: 0.35,
      dress: [['lm_fd_scarbones', 1.1], ['lm_fd_scarspike', 1.2], ['lm_fd_ghostcaps', 1], ['hw_bone_a', 1.2], ['lm_frock_scar', 0.25]], dressing: 0.36,
    },
  },
  // The Scarlet Enclave: tall dark spruces and round green trees over golden grass, grey rock, hay and pumpkins by the farms. The Breach: burnt pines and
  // the plague's toadstools, bones, purple rock.
  enclave: {
    heart: [['lm_ft_haven_a', 1.35], ['lm_ft_haven_b', 1.3], ['lm_frock_haven', 0.9]],
    rock: [['lm_frock_haven', 1.7], ['lm_frock_haven', 1.45], ['lm_frock_haven', 1.95]], wall: [['lm_ft_haven_b', 1.2], ['lm_ft_haven_a', 1.1], ['lm_frock_haven', 1]], trees: [['lm_ft_haven_a', 1.35], ['lm_ft_haven_b', 1.35], ['lm_ft_haven_c', 1.25], ['lm_ft_haven_a', 1.2]],
    solid: [['lm_ft_haven_a', 1.25], ['lm_ft_haven_b', 1.25], ['lm_ft_haven_c', 1.2], ['lm_frock_havenlow', 1.1], ['lm_haybale', 1]], often: 0.045, thick: 0.5,
    dress: [['lm_fd_havengrass', 1.1], ['lm_fd_havengrass', 1.3], ['lm_fd_havengrass', 0.9], ['lm_fd_havenweed', 1], ['lm_fd_havenbloom', 0.9], ['lm_frock_havenlow', 0.35], ['hw_pumpkin', 0.45]], dressing: 0.44, fence: ['dw_fence_rail', 0.32],
    patch: {
      rock: [['lm_frock_haven', 1.7], ['lm_frock_haven', 1.45], ['lm_frock_haven', 1.95]], wall: [...all(PINES, 'rustpine', 2.2), ['lm_ft_shroom_a~tan', 1]], trees: [...all(PINES, 'rustpine', 1.8), ['lm_ft_shroom_b~tan', 1.1]], solid: [...all(PINES, 'rustpine', 1.7), ['lm_ft_shroom_a~tan', 1.1], ['lm_ft_shroom_b~tan', 0.9], ['un_dead_2~brown', 2.1]], often: 0.05, thick: 0.4,
      dress: [...tuft('rust'), ['lm_frock_havenlow', 0.35], ['un_stump~brown', 1.6], ['lm_fd_shroom~tan', 0.8], ...BONES], dressing: 0.34,
    },
  },
  // Azuremyst: towering blue firs, rose trees, smooth sea-blue rock, tall teal weed; violet crystal and hull off the ship. Ammen Vale is in flower.
  azuremyst: {
    heart: [['lm_ft_azurefir_a', 1.4], ['lm_ft_azurefir_a', 1.25], ['lm_ft_azurepink', 1.2], ['lm_frock_azure', 0.9]],
    rock: [['lm_frock_azure', 1.7], ['lm_frock_azure', 1.45], ['lm_frock_azure', 2]], wall: [['lm_ft_azurefir_b', 1.3], ['lm_ft_azurefir_a', 1.1], ['lm_frock_azure', 1]], trees: [['lm_ft_azurefir_a', 1.35], ['lm_ft_azurefir_a', 1.5], ['lm_ft_azurefir_b', 1.4], ['lm_ft_azurepink', 1.2]],
    solid: [['lm_ft_azurefir_a', 1.3], ['lm_ft_azurefir_b', 1.35], ['lm_ft_azurepink', 1.1], ['lm_ft_azurefir_a', 1.15], ['lm_frock_azurelow', 1.1]], often: 0.055, thick: 0.55,
    dress: [['lm_fd_azuregrass', 1.1], ['lm_fd_azuregrass', 1.35], ['lm_fd_azuregrass', 0.9], ['lm_fd_azurecrystal', 0.6], ['lm_fd_azurescrap', 0.8], ['lm_frock_azurelow', 0.35], ['lm_fd_bracken~frond', 0.8]], dressing: 0.45,
    patch: {
      rock: [['lm_frock_azure', 1.7], ['lm_frock_azure', 1.45]], wall: [['lm_ft_azurepink', 1.2], ['lm_ft_azurefir_b', 1.2], ['lm_frock_azure', 0.9]], trees: [['lm_ft_azurepink', 1.25], ['lm_ft_azurefir_b', 1.3], ['lm_ft_azurefir_a', 1.2]], solid: [['lm_ft_azurepink', 1.15], ['lm_ft_azurefir_b', 1.25], ['lm_frock_azurelow', 1]], often: 0.05, thick: 0.5,
      dress: [['lm_fd_ammenbloom', 1.1], ['lm_fd_ammenbloom', 0.9], ['lm_fd_azureorchid', 0.8], ['lm_fd_azurescrap', 1], ['lm_fd_azurecrystal', 0.5]], dressing: 0.46,
    },
  },
  // Bloodmyst: the same firs, some gone crimson, some to bare spikes; maroon claws of rock, gold weed, red crystal. Its south-east corner is still as Azuremyst is.
  bloodmyst: {
    heart: [['lm_ft_azurefir_a', 1.35], ['lm_ft_bloodfir', 1.4], ['lm_ft_bloodbare', 1.3], ['lm_frock_blood', 0.9]],
    rock: [['lm_frock_blood', 1.7], ['lm_frock_blood', 1.45], ['lm_frock_blood', 1.95]], wall: [['lm_ft_bloodfir', 1.2], ['lm_ft_azurefir_b', 1.3], ['lm_frock_blood', 1]], trees: [['lm_ft_azurefir_a', 1.35], ['lm_ft_bloodfir', 1.4], ['lm_ft_bloodbare', 1.3], ['lm_ft_azurefir_b', 1.4], ['lm_ft_bloodfir', 1.2]],
    solid: [['lm_ft_azurefir_a', 1.25], ['lm_ft_bloodfir', 1.3], ['lm_ft_bloodbare', 1.2], ['lm_fd_bloodcrystal', 1.5], ['lm_frock_bloodlow', 1.1]], often: 0.05, thick: 0.5,
    dress: [['lm_fd_bloodgrass', 1.1], ['lm_fd_bloodgrass', 1.3], ['lm_fd_bloodgrass', 0.9], ['lm_fd_bloodcrystal', 0.7], ['lm_fd_azurescrap', 0.9], ['lm_frock_bloodlow', 0.35]], dressing: 0.42,
    patch: {
      rock: [['lm_frock_azure', 1.7], ['lm_frock_azure', 1.45]], wall: [['lm_ft_azurefir_b', 1.3], ['lm_frock_azure', 1]], trees: [['lm_ft_azurefir_a', 1.35], ['lm_ft_azurefir_b', 1.4], ['lm_ft_azurepink', 1.2]], solid: [['lm_ft_azurefir_a', 1.25], ['lm_ft_azurepink', 1.1], ['lm_frock_azurelow', 1.1]], often: 0.055, thick: 0.55,
      dress: [['lm_fd_azuregrass', 1.1], ['lm_fd_azuregrass', 1.3], ['lm_fd_ammenbloom', 0.9], ['lm_frock_azurelow', 0.35]], dressing: 0.44,
    },
  },
};
