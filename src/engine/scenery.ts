// The far continents' own scenery (Steve, 2026-12-23: "make sure to add their own scenery"): what stands and grows in each
// zone in place of its look's, after its WoW zone's pictures. Models: scripts/blender/lm_farland.py and lm_northland.py. Placed by `farProps` in world.ts.
import type { FarId } from './maps/continents';

type Bit = [kind: string, scale: number];
/** `rock`: its crags, round its edge and in its walls; `wall`: what grows among them; `trees`: a wood's, walked under (a zone
 *  without woods has them in its walls and alone in the open); `solid`: big things to walk round, and how often; `dress`: small
 *  things underfoot, and how often. */
export interface Scenery { rock: Bit[]; wall: Bit[]; trees: Bit[]; solid: Bit[]; often: number; dress: Bit[]; dressing: number;
  /** One stand of trees or rocks to every so many cells square of open ground (4 if left out: `standOf` in world.ts). */
  stands?: number;
  /** What stands at the heart of one, where that isn't any of `solid`: the dry zones' outcrops. */
  heart?: Bit[];
}
export const FAR_SCENERY: Partial<Record<FarId, Scenery>> = {
  hellfire: {
    rock: [['lm_frock_hell_a', 1.5], ['lm_frock_hell_b', 1.4], ['lm_frock_hell_a', 1.2]], wall: [['lm_frock_hell_b', 1], ['lm_frock_hell_a', 0.8]], trees: [['lm_ft_hellthorn', 1.3]],
    solid: [['lm_frock_hell_a', 0.7], ['lm_frock_hell_b', 0.7], ['lm_ft_hellthorn', 1.1], ['lm_ft_hellthorn', 1.3], ['pk_bones', 1]], often: 0.03,
    dress: [['lm_fd_hellcrack', 1.2], ['lm_fd_hellcrack', 0.9], ['sv_pebble', 2.6], ['sv_pebble', 2], ['hw_bone_a', 1.3], ['hw_ribcage', 1.6], ['hw_skull', 0.55]], dressing: 0.3,
  },
  zangarmarsh: {
    rock: [['lm_frock_zang', 1.4], ['lm_ft_shroom_a', 1.1], ['lm_ft_shroom_b', 1.1]], wall: [['lm_ft_shroom_c', 1.1], ['lm_ft_shroom_a', 1], ['lm_frock_zang', 1], ['lm_ft_shroom_b', 0.9]], trees: [['lm_ft_shroom_a', 1.3], ['lm_ft_shroom_b', 1.3], ['lm_ft_shroom_a', 1.6]],
    solid: [['lm_ft_shroom_a', 1.5], ['lm_ft_shroom_b', 1.4], ['lm_ft_shroom_c', 1.2], ['lm_ft_sporebulb', 1]], often: 0.045,
    dress: [['lm_fd_shroom', 1.1], ['lm_fd_shroom', 0.8], ['lm_fd_frond', 0.7], ['lm_fd_frond', 0.9], ['lm_fd_terokfern', 0.8]], dressing: 0.4,
  },
  terokkar: {
    rock: [['lm_frock_terok', 1.4], ['lm_frock_terok', 1.1]], wall: [['lm_ft_terok_b', 1], ['lm_frock_terok', 0.8]], trees: [['lm_ft_terok_a', 1.4], ['lm_ft_terok_b', 1.4], ['lm_ft_terok_a', 1.7]],
    solid: [['lm_ft_terok_a', 1.4], ['lm_ft_terok_b', 1.3], ['lm_frock_terok', 0.7]], often: 0.035,
    dress: [['lm_fd_terokfern', 1.1], ['lm_fd_terokfern', 0.8], ['rock_e', 2.2], ['un_stump', 1.6], ['lm_fd_shroom', 0.7]], dressing: 0.38,
  },
  nagrand: {
    rock: [['lm_frock_nagra', 1.6], ['lm_frock_nagra', 1.3]], wall: [['lm_ft_nagra_b', 1.1], ['lm_frock_nagra', 0.9]], trees: [['lm_ft_nagra_a', 1.5], ['lm_ft_nagra_b', 1.5], ['lm_ft_nagra_a', 1.8]],
    solid: [['lm_ft_nagra_a', 1.6], ['lm_ft_nagra_b', 1.5], ['lm_frock_nagra', 0.8], ['lm_ft_nagra_isle', 1]], often: 0.028,
    dress: [['lm_fd_nagragrass', 1], ['lm_fd_nagragrass', 0.8], ['lm_fd_nagragrass', 1.2], ['bn_pebble', 2.4], ['sw_flower_3', 1.6]], dressing: 0.5,
  },
  bladesedge: {
    rock: [['lm_frock_blade_a', 1.6], ['lm_frock_blade_b', 1.8], ['lm_frock_blade_a', 1.3]], wall: [['lm_frock_blade_b', 1.2], ['lm_frock_blade_a', 1], ['lm_ft_blade', 1]], trees: [['lm_ft_blade', 1.4]],
    solid: [['lm_frock_blade_b', 0.9], ['lm_ft_blade', 1.3], ['lm_ft_blade', 1.5], ['lm_frock_blade_a', 0.8]], often: 0.035,
    dress: [['bn_pebble', 2.6], ['lm_frock_blade_b', 0.25], ['hw_bone_a', 1.3], ['hw_ribcage', 1.6], ['sv_tuft', 1.8], ['hw_skull', 0.55]], dressing: 0.32,
  },
  netherstorm: {
    rock: [['lm_frock_nether_a', 1.5], ['lm_frock_nether_a', 1.2], ['lm_frock_nether_float', 1.2]], wall: [['lm_frock_nether_a', 0.9], ['lm_frock_nether_float', 1]], trees: [['lm_frock_nether_float', 1]],
    solid: [['lm_frock_nether_float', 0.9], ['lm_frock_nether_a', 0.6], ['lm_fd_nethercrystal', 1.8]], often: 0.035, stands: 3,
    dress: [['lm_fd_nethercrystal', 0.8], ['lm_fd_nethercrystal', 0.5], ['lm_fd_netherpipe', 0.9], ['lm_frock_nether_a', 0.18], ['lm_frock_nether_a', 0.14]], dressing: 0.28,
  },
  shadowmoon: {
    rock: [['lm_frock_shadow_a', 1.5], ['lm_frock_shadow_a', 1.2], ['lm_frock_shadow_b', 1.6]], wall: [['lm_frock_shadow_b', 1.1], ['lm_frock_shadow_a', 0.9]], trees: [['lm_ft_charred', 1.3]],
    solid: [['lm_frock_shadow_b', 0.8], ['lm_ft_charred', 1.3], ['lm_ft_charred', 1], ['lm_frock_shadow_a', 0.6]], often: 0.035, stands: 3,
    dress: [['lm_fd_felcrack', 1.1], ['lm_fd_felcrack', 0.8], ['lm_frock_shadow_a', 0.16], ['hw_bone_a', 1.3], ['hw_skull', 0.55], ['lm_frock_shadow_b', 0.25]], dressing: 0.3,
  },
  // Northrend's.
  borean: {
    rock: [['lm_frock_borean_a', 1.4], ['lm_frock_borean_b', 1.5], ['lm_frock_borean_a', 1.1]], wall: [['lm_frock_borean_b', 1], ['lm_frock_borean_a', 0.8]], trees: [['lm_ft_boreanscrub', 1.5]],
    solid: [['lm_frock_borean_a', 0.7], ['lm_frock_borean_b', 0.7], ['lm_ft_boreanscrub', 1.3], ['lm_fd_geyser', 1.2]], often: 0.028,
    dress: [['lm_fd_tundra', 1.3], ['lm_fd_tundra', 1], ['lm_fd_tundra', 1.6], ['bn_pebble', 2.4], ['sn_rock_2', 0.6]], dressing: 0.42,
  },
  howlingfjord: {
    rock: [['lm_frock_fjord', 1.4], ['lm_frock_fjord', 1.1]], wall: [['lm_ft_fjord_a', 1], ['lm_frock_fjord', 0.8], ['lm_ft_fjord_b', 1]], trees: [['lm_ft_fjord_a', 1.2], ['lm_ft_fjord_b', 1.2], ['lm_ft_fjord_a', 1.4]],
    solid: [['lm_ft_fjord_a', 1.2], ['lm_ft_fjord_b', 1.2], ['lm_ft_fjord_b', 1], ['lm_frock_fjord', 0.5]], often: 0.065,
    dress: [['lm_fd_bracken~frond', 1.2], ['lm_fd_bracken~frond', 0.9], ['lm_fd_grizfern~frond', 0.9], ['rock_e', 2.2], ['un_stump', 1.5]], dressing: 0.42,
  },
  dragonblight: {
    rock: [['lm_frock_blight', 1.6], ['lm_frock_blight', 1.3]], wall: [['lm_frock_blight', 0.9], ['lm_ft_blightpine', 1.1]], trees: [['lm_ft_blightpine', 1.4], ['lm_ft_blight', 1.3], ['lm_ft_blightpine', 1.2]],
    solid: [['lm_ft_blight', 1.3], ['lm_ft_blight', 1], ['lm_fd_dragonrib', 1.3], ['lm_frock_blight', 0.6], ['lm_fd_dragonrib', 1]], often: 0.036,
    dress: [['lm_fd_dragonclaw', 1.1], ['lm_fd_dragonclaw', 0.8], ['hw_bone_a', 1.4], ['hw_ribcage', 1.7], ['lm_frock_blight', 0.16], ['lm_fd_dragonclaw', 0.6]], dressing: 0.26,
  },
  grizzly: {
    rock: [['lm_frock_grizzly', 1.6], ['lm_ft_grizzly_b', 1.2], ['lm_frock_grizzly', 1.3]], wall: [['lm_ft_grizzly_b', 1.1], ['lm_frock_grizzly', 0.8], ['lm_ft_grizzly_a', 0.9]], trees: [['lm_ft_grizzly_a', 1.25], ['lm_ft_grizzly_b', 1.3], ['lm_ft_grizamber', 1.3]],
    solid: [['lm_ft_grizzly_a', 1.25], ['lm_ft_grizzly_a', 1], ['lm_ft_grizamber', 1.3], ['lm_fd_grizlog', 1.2], ['lm_frock_grizzly', 0.6]], often: 0.06,
    dress: [['lm_fd_grizfern~frond', 1.2], ['lm_fd_grizfern~frond', 0.9], ['lm_fd_bracken~frond', 1], ['un_stump', 1.8], ['lm_frock_grizzly', 0.18]], dressing: 0.45,
  },
  zuldrak: {
    rock: [['lm_frock_zul', 1.5], ['lm_frock_zul', 1.2]], wall: [['lm_ft_zulfrost', 1], ['lm_ft_zulred', 1], ['lm_frock_zul', 0.8]], trees: [['lm_ft_zulred', 1.2], ['lm_ft_zulfrost', 1.2], ['lm_ft_zulred', 1.4]],
    solid: [['lm_ft_zulred', 1.2], ['lm_ft_zulred', 1], ['lm_ft_zulfrost', 1.1], ['lm_frock_zul', 0.6], ['lm_fd_zulblock', 1.3]], often: 0.042,
    dress: [['lm_fd_zulblock', 0.8], ['lm_fd_zulvine', 1.1], ['lm_fd_zulvine', 0.8], ['lm_frock_zul', 0.16], ['hw_skull', 0.55]], dressing: 0.28,
  },
  sholazar: {
    rock: [['lm_frock_shol', 1.6], ['lm_frock_shol', 1.3]], wall: [['lm_ft_sholpalm~basin', 1.1], ['lm_ft_shol_a~basin', 0.9], ['lm_frock_shol', 0.8]], trees: [['lm_ft_shol_a~basin', 1.2], ['lm_ft_sholpalm~basin', 1.3], ['lm_ft_shol_a~basin', 1.4]],
    solid: [['lm_ft_shol_a~basin', 1.2], ['lm_ft_sholpalm~basin', 1.3], ['lm_ft_sholpalm~basin', 1.1], ['lm_frock_shol', 0.45]], often: 0.055,
    dress: [['lm_fd_sholfern~frond', 1.1], ['lm_fd_sholfern~frond', 0.8], ['lm_fd_sholtorch', 1], ['lm_fd_sholtorch', 0.8], ['lm_fd_sholfern~frond', 1.3]], dressing: 0.5,
  },
  stormpeaks: {
    rock: [['lm_frock_storm', 1.6], ['lm_frock_storm', 1.3], ['lm_frock_storm', 1.8]], wall: [['lm_frock_storm', 0.9], ['lm_ft_storm', 1.2], ['lm_frock_stormice', 1]], trees: [['lm_ft_storm', 1.4], ['lm_ft_storm', 1.7]],
    solid: [['lm_frock_storm', 0.6], ['lm_ft_storm', 1.4], ['lm_frock_stormice', 0.9], ['lm_ft_storm', 1.1]], often: 0.036,
    dress: [['lm_fd_stormice', 1.1], ['lm_fd_stormice', 0.8], ['lm_frock_storm', 0.14], ['lm_frock_storm', 0.18], ['lm_fd_stormice', 0.6]], dressing: 0.24,
  },
  icecrown: {
    rock: [['lm_frock_crown', 1.6], ['lm_frock_crown', 1.3], ['lm_frock_saronite', 1.5]], wall: [['lm_frock_saronite', 1.1], ['lm_frock_crown', 0.9]], trees: [['lm_frock_saronite', 1.2]],
    solid: [['lm_frock_saronite', 0.9], ['lm_frock_icesheet', 1.1], ['lm_frock_crown', 0.6], ['lm_frock_icesheet', 0.9]], often: 0.038, stands: 3,
    dress: [['lm_fd_crownpike', 1.1], ['lm_fd_stormice', 0.9], ['lm_frock_icesheet', 0.35], ['hw_skull', 0.55], ['hw_bone_a', 1.3], ['lm_frock_crown', 0.14]], dressing: 0.26,
  },
  crystalsong: {
    rock: [['lm_frock_song', 1.5], ['lm_ft_song_crystal', 1.1], ['lm_frock_song', 1.2]], wall: [['lm_ft_song_crystal', 1], ['lm_ft_song_gold', 1], ['lm_frock_song', 0.8]], trees: [['lm_ft_song_crystal', 1.2], ['lm_ft_song_gold', 1.2], ['lm_ft_song_bare', 1.3]],
    solid: [['lm_ft_song_gold', 1.2], ['lm_ft_song_crystal', 1.2], ['lm_ft_song_bare', 1.2], ['lm_ft_song_gold', 1], ['lm_fd_songcrystal', 1.8]], often: 0.065,
    dress: [['lm_fd_songcrystal', 0.8], ['lm_fd_songcrystal', 0.5], ['lm_fd_songgrass', 1.2], ['lm_fd_songgrass', 0.9]], dressing: 0.42,
  },
  wintergrasp: {
    rock: [['lm_frock_grasp', 1.5], ['lm_frock_grasp', 1.2]], wall: [['lm_ft_grasp', 1], ['lm_frock_grasp', 0.8]], trees: [['lm_ft_grasp', 1.2], ['lm_ft_blightpine', 1.3]],
    solid: [['lm_ft_grasp', 1.3], ['lm_ft_grasp', 1], ['lm_frock_grasp', 0.6], ['lm_fd_siege', 1.4]], often: 0.038,
    dress: [['lm_fd_siege', 0.8], ['lm_frock_grasp', 0.16], ['hw_bone_a', 1.3], ['lm_frock_grasp', 0.22], ['hw_ribcage', 1.6]], dressing: 0.24,
  },
};
