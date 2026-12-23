// The far continents' own scenery (Steve, 2026-12-23: "make sure to add their own scenery"): what stands and grows in each
// zone in place of its look's, after its WoW zone's pictures. Models: scripts/blender/lm_farland.py. Placed by `farProps` in world.ts.
import type { FarId } from './maps/continents';

type Bit = [kind: string, scale: number];
/** `rock`: its crags, round its edge and in its walls; `wall`: what grows among them; `trees`: a wood's, walked under (a zone
 *  without woods has them in its walls and alone in the open); `solid`: big things to walk round, and how often; `dress`: small
 *  things underfoot, and how often. */
export interface Scenery { rock: Bit[]; wall: Bit[]; trees: Bit[]; solid: Bit[]; often: number; dress: Bit[]; dressing: number }
export const FAR_SCENERY: Partial<Record<FarId, Scenery>> = {
  hellfire: {
    rock: [['lm_frock_hell_a', 1.5], ['lm_frock_hell_b', 1.4], ['lm_frock_hell_a', 1.2]], wall: [['lm_frock_hell_b', 1], ['lm_frock_hell_a', 0.8]], trees: [['lm_ft_hellthorn', 1.3]],
    solid: [['lm_frock_hell_a', 0.7], ['lm_frock_hell_b', 0.7], ['lm_ft_hellthorn', 1.1], ['lm_ft_hellthorn', 1.3], ['pk_bones', 1]], often: 0.03,
    dress: [['lm_fd_hellcrack', 1.2], ['lm_fd_hellcrack', 0.9], ['sv_pebble', 2.6], ['sv_pebble', 2], ['hw_bone_a', 1.3], ['hw_ribcage', 1.6], ['hw_skull', 1.3]], dressing: 0.3,
  },
  zangarmarsh: {
    rock: [['lm_frock_zang', 1.4], ['lm_ft_shroom_a', 1.1], ['lm_ft_shroom_b', 1.1]], wall: [['lm_ft_shroom_c', 1.1], ['lm_ft_shroom_a', 1], ['lm_frock_zang', 1], ['lm_ft_shroom_b', 0.9]], trees: [['lm_ft_shroom_a', 1.3], ['lm_ft_shroom_b', 1.3], ['lm_ft_shroom_a', 1.6]],
    solid: [['lm_ft_shroom_a', 1.5], ['lm_ft_shroom_b', 1.4], ['lm_ft_shroom_c', 1.2], ['lm_ft_sporebulb', 1]], often: 0.045,
    dress: [['lm_fd_shroom', 1.1], ['lm_fd_shroom', 0.8], ['lm_fd_frond', 0.7], ['lm_fd_frond', 0.9], ['lm_fd_terokfern', 0.8]], dressing: 0.4,
  },
  terokkar: {
    rock: [['lm_frock_terok', 1.4], ['lm_frock_terok', 1.1]], wall: [['lm_ft_terok_b', 1], ['lm_frock_terok', 0.8]], trees: [['lm_ft_terok_a', 1.4], ['lm_ft_terok_b', 1.4], ['lm_ft_terok_a', 1.7]],
    solid: [['lm_ft_terok_a', 1.4], ['lm_ft_terok_b', 1.3], ['lm_frock_terok', 0.7]], often: 0.035,
    dress: [['lm_fd_terokfern', 1.1], ['lm_fd_terokfern', 0.8], ['f_rock_2_b', 1.8], ['un_stump', 1.6], ['lm_fd_shroom', 0.7]], dressing: 0.38,
  },
  nagrand: {
    rock: [['lm_frock_nagra', 1.6], ['lm_frock_nagra', 1.3]], wall: [['lm_ft_nagra_b', 1.1], ['lm_frock_nagra', 0.9]], trees: [['lm_ft_nagra_a', 1.5], ['lm_ft_nagra_b', 1.5], ['lm_ft_nagra_a', 1.8]],
    solid: [['lm_ft_nagra_a', 1.6], ['lm_ft_nagra_b', 1.5], ['lm_frock_nagra', 0.8], ['lm_ft_nagra_isle', 1]], often: 0.028,
    dress: [['lm_fd_nagragrass', 1], ['lm_fd_nagragrass', 0.8], ['lm_fd_nagragrass', 1.2], ['bn_pebble', 2.4], ['sw_flower_3', 1.6]], dressing: 0.5,
  },
  bladesedge: {
    rock: [['lm_frock_blade_a', 1.6], ['lm_frock_blade_b', 1.8], ['lm_frock_blade_a', 1.3]], wall: [['lm_frock_blade_b', 1.2], ['lm_frock_blade_a', 1], ['lm_ft_blade', 1]], trees: [['lm_ft_blade', 1.4]],
    solid: [['lm_frock_blade_b', 0.9], ['lm_ft_blade', 1.3], ['lm_ft_blade', 1.5], ['lm_frock_blade_a', 0.8]], often: 0.035,
    dress: [['bn_pebble', 2.6], ['lm_frock_blade_b', 0.25], ['hw_bone_a', 1.3], ['hw_ribcage', 1.6], ['sv_tuft', 1.8], ['hw_skull', 1.3]], dressing: 0.32,
  },
  netherstorm: {
    rock: [['lm_frock_nether_a', 1.5], ['lm_frock_nether_a', 1.2], ['lm_frock_nether_float', 1.2]], wall: [['lm_frock_nether_a', 0.9], ['lm_frock_nether_float', 1]], trees: [['lm_frock_nether_float', 1]],
    solid: [['lm_frock_nether_float', 0.9], ['lm_frock_nether_a', 0.6], ['lm_fd_nethercrystal', 1.8]], often: 0.035,
    dress: [['lm_fd_nethercrystal', 0.8], ['lm_fd_nethercrystal', 0.5], ['lm_fd_netherpipe', 0.9], ['lm_frock_nether_a', 0.18], ['lm_frock_nether_a', 0.14]], dressing: 0.28,
  },
  shadowmoon: {
    rock: [['lm_frock_shadow_a', 1.5], ['lm_frock_shadow_a', 1.2], ['lm_frock_shadow_b', 1.6]], wall: [['lm_frock_shadow_b', 1.1], ['lm_frock_shadow_a', 0.9]], trees: [['lm_ft_charred', 1.3]],
    solid: [['lm_frock_shadow_b', 0.8], ['lm_ft_charred', 1.3], ['lm_ft_charred', 1], ['lm_frock_shadow_a', 0.6]], often: 0.035,
    dress: [['lm_fd_felcrack', 1.1], ['lm_fd_felcrack', 0.8], ['lm_frock_shadow_a', 0.16], ['hw_bone_a', 1.3], ['hw_skull', 1.3], ['lm_frock_shadow_b', 0.25]], dressing: 0.3,
  },
};
