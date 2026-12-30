// The light (Steve, 2026-12-23, from the premium-look pictures: "Do all the recommendations"), as Diablo Immortal does
// it: a pool of light goes with you and the rest falls away into a cooler, dimmer, greyer world with drifting mist, the
// ground is broken up by patches where the sun or moon comes through, and lamps, fires and windows glow warm on whatever
// is round them. It's worked out at each corner of each mesh, not each pixel (the ground has one every 2 m), and handed
// to the pixels as one colour to multiply by and one to add, so it costs next to nothing however many lamps there are.
//
// A zone needs nothing set to have it: it's daylight unless its look says how much `night` it has (gfx.ts LOOKS).
import { pactModel } from '../engine/pactTowns';
import { DG_MODEL } from '../engine/dungeonModels';
import * as THREE from 'three';

/** `reach`: how far the pool goes from you (m); `patch`: how much the patches of light count for next to it; `amb`, `key`:
 *  what the unlit and lit world are multiplied by; each by day and by night. `figure`: how much of the way back to full
 *  light mobs, townsfolk and you are kept, so a pack in the dark still reads. `grey`: colour left in the unlit world. */
export const LIGHT = {
  reach: [19, 13], patch: [0.75, 0.45],
  amb: [[0.56, 0.6, 0.68], [0.36, 0.42, 0.62]], key: [[1.13, 1.1, 1.0], [1.5, 1.44, 1.34]],
  figure: 0.35, grey: 0.66, mist: 0.28,
  /** Lamps: how strong fires are by day (the windows not at all), and how far off they're lit (m). */
  day: 0.3, far: 27,
};

/** Lamps at once: the nearest standing ones, then a few for what's going off (skills, shots). */
const STANDING = 8, FLASHES = 4, LAMPS = STANDING + FLASHES;
const L = {
  hero: { value: new THREE.Vector4() }, // x, z, the pool's reach, how much the patches count
  amb: { value: new THREE.Vector3() }, key: { value: new THREE.Vector3() }, tune: { value: new THREE.Vector3() },
  at: { value: Array.from({ length: LAMPS }, () => new THREE.Vector3(0, 0, 1)) }, // x, z, reach
  col: { value: Array.from({ length: LAMPS }, () => new THREE.Vector3()) },
  n: { value: 0 }, // how many are lit
  cloud: { value: new THREE.Vector3() }, // the clouds' shadows: how far they've drifted (of the map), how dark
};
let night = 0;
/** The light with nothing in the sky, and what the weather does to it: `k` of the way to `tint`, and lightning on top. */
const clear = { amb: new THREE.Vector3(), key: new THREE.Vector3() }, sky = { k: 0, tint: [1, 1, 1] as readonly number[], flash: 0 };
function putLight() {
  const f = (i: number) => (1 + (sky.tint[i] - 1) * sky.k) * (1 + sky.flash);
  L.amb.value.set(clear.amb.x * f(0), clear.amb.y * f(1), clear.amb.z * f(2)); L.key.value.set(clear.key.x * f(0), clear.key.y * f(1), clear.key.z * f(2));
  DAYLIGHT.value.copy(L.amb.value).lerp(L.key.value, 0.55).clampScalar(0, 1);
}
/** The weather's light (weather.ts), and the clouds' shadows going over: `x`, `y` how far they've drifted, `shade` how dark they are by day. */
export function setSky(k: number, tint: readonly number[], flash: number, x: number, y: number, shade: number) {
  L.cloud.value.set(x, y, shade * (1 - night * 0.6));
  if (k === sky.k && flash === sky.flash && tint === sky.tint) return;
  sky.k = k; sky.tint = tint; sky.flash = flash; putLight();
}
/** How bright the place is, for what's lit by nothing else (steam and smoke: vapours.ts). */
export const DAYLIGHT = { value: new THREE.Vector3(1, 1, 1) };
/** The view from behind him (Settings → Camera) sees out to the horizon, where the high one sees 45 m: `on` 1 lets the haze
 *  have the last word far off (the dimness past the pool is under it, or far hills stood dark against a pale sky), and
 *  the pool reaches further with less dimness past it. `colour`, `ends`: the haze as it's drawn, for what isn't lit (halls.ts). */
export const HAZE = { on: { value: 0 }, colour: { value: new THREE.Color() }, ends: { value: new THREE.Vector2(1, 2) } };
export const HAZE_GLSL = '\n#ifndef HAZE_ON\n#define HAZE_ON\nuniform float uHazeOn;\n#endif\n';
const WIDE = { reach: 2, lift: 0.4 };

/** How much night there is (0 day .. 1), and how much brighter than usual it's all lit (for zones whose ground is dark to
 *  start with): a zone's, or between two at a seam. `dim`: the unlit world's own cast (a torchlit hall's dark is brown, not
 *  the night's blue). */
export function setNight(n: number, bright = 1, dim: readonly number[] = [1, 1, 1]) {
  night = n;
  const f = (p: readonly number[]) => p[0] + (p[1] - p[0]) * n, v = (p: readonly number[][], out: THREE.Vector3) => out.set(f([p[0][0], p[1][0]]), f([p[0][1], p[1][1]]), f([p[0][2], p[1][2]]));
  v(LIGHT.amb, L.amb.value).multiplyScalar(bright); L.amb.value.x *= dim[0]; L.amb.value.y *= dim[1]; L.amb.value.z *= dim[2]; v(LIGHT.key, L.key.value).multiplyScalar(bright);
  if (HAZE.on.value) L.amb.value.lerp(L.key.value, WIDE.lift);
  L.hero.value.z = f(LIGHT.reach) * (HAZE.on.value ? WIDE.reach : 1); L.hero.value.w = f(LIGHT.patch);
  clear.amb.copy(L.amb.value); clear.key.copy(L.key.value); putLight();
  L.tune.value.set(LIGHT.figure, LIGHT.grey, LIGHT.mist);
}

/** Where the patches of light (red) and the mist (green) lie: soft noise over 220 m, repeating, drawn once (worked out
 *  at every corner of every mesh, it was a good part of the work on a forest's leaves). */
const MAP = { value: (() => {
  const S = 128, data = new Uint8Array(S * S * 4); let s = 3301; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const layer = (n: number) => { const g = Array.from({ length: n * n }, r); return (x: number, y: number) => {
    const u = x / S * n, v = y / S * n, i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, p = a * a * (3 - 2 * a), q = b * b * (3 - 2 * b), at = (k: number, l: number) => g[(l % n) * n + k % n];
    return (at(i, j) * (1 - p) + at(i + 1, j) * p) * (1 - q) + (at(i, j + 1) * (1 - p) + at(i + 1, j + 1) * p) * q; }; };
  const a = layer(31), b = layer(47), m = layer(22);
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) data.set([(a(x, y) * 0.6 + b(x, y) * 0.4) * 255, m(x, y) * 255, 0, 255], (y * S + x) * 4);
  const t = new THREE.DataTexture(data, S, S, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true;
  return t;
})() };

const VERT = `varying vec4 vLit; varying vec3 vLampGlow;
uniform vec4 uHero; uniform vec3 uAmb; uniform vec3 uKey; uniform vec3 uLightTune; uniform vec3 uLampAt[${LAMPS}]; uniform vec3 uLampCol[${LAMPS}]; uniform int uLampN; uniform sampler2D uLightMap; uniform vec3 uCloud;
void lightAt(vec2 p) {
  vec4 lightN = texture2D(uLightMap, p / 220.0);
  float pool = 1.0 - smoothstep(uHero.z * 0.35, uHero.z, distance(p, uHero.xy));
  float k = max(pool, smoothstep(0.47, 0.66, lightN.r) * uHero.w);
  float mist = (1.0 - pool) * smoothstep(0.35, 0.8, lightN.g) * uLightTune.z;
#ifdef USE_SKINNING
  k += (1.0 - k) * uLightTune.x; mist *= 0.4; vLit.a = 2.0; // (a figure: no grey)
#else
  vLit.a = mix(uLightTune.y, 1.0, k);
#endif
  vLit.rgb = mix(uAmb, uKey, k) * (1.0 - mist);
  if (uCloud.z > 0.0) vLit.rgb *= 1.0 - uCloud.z * smoothstep(0.46, 0.64, texture2D(uLightMap, p / 520.0 + uCloud.xy).g) * vec3(1.0, 0.94, 0.8); // (a cloud's shadow, a little blue)
  vLampGlow = uAmb * vec3(0.55, 0.6, 0.7) * mist;
  for (int i = 0; i < ${LAMPS}; i++) {
    if (i >= uLampN) break;
    float a = max(0.0, 1.0 - distance(p, uLampAt[i].xy) / uLampAt[i].z); a *= a;
    vLit.rgb += uLampCol[i] * a * 1.5; vLampGlow += uLampCol[i] * a * 0.06;
  }
}`;
/** Put the light into a lit material's shader, over its graded colour (from gfx.ts `effects`). */
export function lightUp(sh: { vertexShader: string; fragmentShader: string; uniforms?: Record<string, THREE.IUniform> }) {
  const u = sh.uniforms;
  if (!u || !sh.vertexShader.includes('#include <project_vertex>') || !sh.fragmentShader.includes('#include <lights_fragment_begin>')) return;
  u.uHero = L.hero; u.uAmb = L.amb; u.uKey = L.key; u.uLightTune = L.tune; u.uLampAt = L.at; u.uLampCol = L.col; u.uLampN = L.n; u.uLightMap = MAP; u.uCloud = L.cloud; u.uHazeOn = HAZE.on;
  sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>\n${VERT}`).replace('#include <project_vertex>', `#include <project_vertex>
{ vec4 lightP = vec4(transformed, 1.0);
#ifdef USE_INSTANCING
  lightP = instanceMatrix * lightP;
#endif
  lightAt((modelMatrix * lightP).xz); }`);
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>${HAZE_GLSL}varying vec4 vLit; varying vec3 vLampGlow;`)
    .replace('#include <dithering_fragment>', `#include <dithering_fragment>
{ vec3 lc = gl_FragColor.rgb; float ll = dot(lc, vec3(0.3, 0.6, 0.1));
  lc = mix(vec3(ll), lc, min(vLit.a, 1.0)) * vLit.rgb + vLampGlow;
  if (vLit.a > 1.5) { float lm = max(lc.r, max(lc.g, lc.b)); if (lm > 0.7) lc *= (0.7 + 0.28 * (1.0 - exp((0.7 - lm) / 0.28))) / lm; } // (figures ease off short of white)
#ifdef OWN_GLOW
  lc = mix(lc, ownGlow, selfLit); // (a flame's or a crystal's own colour, as painted: world.ts)
#elif defined(SELF_LIT)
  lc = mix(lc, gl_FragColor.rgb, selfLit); // (what burns isn't dimmed by the dark: water.ts)
#endif
#ifdef USE_FOG
  lc = mix(lc, gl_FragColor.rgb, fogFactor * uHazeOn);
#endif
  gl_FragColor.rgb = lc; }`);
}

// ---- lamps ----

/** A lamp standing in the world: where, how far it reaches (m), its colour, and what kind (a fire burns by day too and
 *  flickers; a window shows only at night; moonlight indoors, always: halls.ts). */
export interface Lamp { x: number; z: number; r: number; colour: number; kind: 'fire' | 'window' | 'moon' }
const lamp = (r: number, colour: number, kind: Lamp['kind'] = 'fire') => ({ r, colour, kind });
const WARM = 0xffa04c;
const KINDS: Record<string, { r: number; colour: number; kind: Lamp['kind'] }> = {
  torch: lamp(6, WARM), lm_firepit: lamp(8, 0xff9038), lm_fire_plume: lamp(8, 0xff7020), lm_totem_circle: lamp(7, 0xff9038), lm_barrow_hall: lamp(3.5, 0x7ad860), t_meeting_stone: lamp(7, 0x3c8cff), lm_dark_portal: lamp(9, 0x60ff60), lm_darnassus_gate: lamp(8, 0xb090ff), lm_zulgurub_gate: lamp(8, 0xff9038), lm_lordaeron: lamp(6, 0x60d060), lm_bulwark: lamp(7, WARM), lm_fenris_keep: lamp(6, WARM), lm_scarlet_monastery: lamp(8, 0xff9038),
  lm_raynewood: lamp(9, 0x9aa6ff, 'window'), lm_elven_hall: lamp(7, 0x90d0ff, 'window'), lm_elven_hall_violet: lamp(7, 0x90d0ff, 'window'), lm_quel_lodge: lamp(7, 0x90d0ff, 'window'), lm_grove_well: lamp(9, 0x70d8ff), lm_tainted_well: lamp(9, 0x80e040),
  lm_dream_portal: lamp(9, 0x40e0b0), lm_masters_glaive: lamp(9, 0x70d8ff), lm_furbolg_logs: lamp(6, WARM),
  lm_altar_zul: lamp(7, 0xff9038), lm_altar_sand: lamp(7, 0xff9038), lm_troll_faces: lamp(6, 0xff9038), lm_troll_huts: lamp(6, 0xff9038), lm_frostmane: lamp(7, 0xff9038), lm_orc_camp: lamp(7, 0xff9038), lm_tusk_camp: lamp(7, 0xff9038), lm_orc_stronghold: lamp(8, 0xff9038),
  lm_blackrock_keep: lamp(9, 0xff7020), lm_gromgol: lamp(7, 0xff9038), lm_tusk_hut: lamp(5, 0xff9038), lm_ogre_mound: lamp(6, 0xff9038), lm_taurajo: lamp(7, 0xff9038), lm_centaur_yurts: lamp(7, 0xff9038),
  // Round Silvermoon, and the draenei's isles.
  lm_everlamp: lamp(5, 0x70e0e8), lm_ghostlamp: lamp(5.5, 0x50e0d8), lm_fd_azurecrystal: lamp(3, 0xa070ff), lm_fd_bloodcrystal: lamp(4, 0xff4030),
  // The capitals'.
  lm_if_forge: lamp(13, 0xff8020), lm_if_anvil: lamp(6, 0xff7020), lm_if_throne: lamp(8, WARM), lm_if_barracks: lamp(6, 0xff9038), lm_if_hold: lamp(6, WARM), lm_if_sanctum: lamp(9, 0x6c8cff), lm_if_pool: lamp(8, 0x60a8ff), lm_if_den: lamp(5, 0xff5030), lm_if_tavern: lamp(5.5, WARM), lm_if_market: lamp(5, WARM), lm_if_blacksmith: lamp(8, 0xff7020), lm_if_home_a: lamp(4, WARM), lm_if_home_b: lamp(4, WARM), lm_if_tram: lamp(6, WARM), lm_if_tinker: lamp(7, 0xffb060), lm_if_brazier: lamp(4.5, 0xff9038),
  lm_da_church: lamp(8, 0x8078d0), lm_da_banktree: lamp(7, WARM), lm_da_grove: lamp(8, 0xb090ff), lm_da_den: lamp(5, 0xa060f0), lm_da_barracks: lamp(6, 0x7878c8), lm_da_tavern: lamp(7, WARM), lm_da_market: lamp(7, 0xb8b0ff), lm_da_blacksmith: lamp(6, 0xff9038), lm_da_home_a: lamp(5, WARM), lm_da_home_b: lamp(5, WARM), lm_da_gazebo: lamp(6, 0x80e0f0), lm_da_statue: lamp(7, 0x60d8f0), lm_da_lamp: lamp(4, 0x50b0c8),
  lm_ex_naaru: lamp(9.8, 0x693484), lm_ex_church: lamp(6.8, 0x8c602c), lm_ex_hologram: lamp(3.8, 0x843469), lm_ex_totems: lamp(6, 0x583484), lm_ex_arch: lamp(6, 0x603484), lm_ex_barracks: lamp(5.2, 0x7b3460), lm_ex_sanctum: lamp(6, 0x582c84), lm_ex_tavern: lamp(5.2, 0x843d60), lm_ex_market: lamp(4.5, 0x694684), lm_ex_blacksmith: lamp(5.2, 0x34588c), lm_ex_home_a: lamp(3.8, 0x7b3460), lm_ex_home_b: lamp(3.8, 0x723472), lm_ex_crystal: lamp(3.8, 0x4f2c7b), lm_ex_lamp: lamp(3.5, 0x843d65),
  lm_sm_den: lamp(5, 0x702848), lm_sm_blacksmith: lamp(5, 0xff9038), lm_sm_tavern: lamp(6, 0x3058b0), lm_sm_crystal: lamp(4, 0x409828), lm_sm_fountain: lamp(6, 0x3878a0),
  lm_sh_terrace: lamp(9, 0x908858), lm_sh_church: lamp(6, 0x6a4a88), lm_sh_sanctum: lamp(5, 0x80303c), lm_sh_crystal: lamp(5, 0x308088), lm_sh_lamp: lamp(5, 0x409098), lm_sh_blacksmith: lamp(5, 0xe08030),
  lm_dl_sanctum: lamp(7, 0x7040a8), lm_dl_lamp: lamp(5, 0x5090b8), lm_dl_statue: lamp(4, 0x4858a8), lm_dl_tavern: lamp(5, 0xc08838), lm_dl_blacksmith: lamp(5, 0xe08030), lm_dl_barracks: lamp(5, 0xa09040),
  lm_uc_bank: lamp(8, 0xc08848), lm_uc_sanctum: lamp(7, 0x58a030), lm_uc_barracks: lamp(7, 0x58a030), lm_uc_hall: lamp(7, 0xb07838), lm_uc_den: lamp(7, 0xa85048), lm_uc_throne: lamp(7, 0xb88048), lm_uc_tavern: lamp(7, 0xc08040), lm_uc_market: lamp(5, 0xa88048), lm_uc_blacksmith: lamp(6, 0xe08030), lm_uc_vats: lamp(5, 0x489828), lm_uc_lamp: lamp(6, 0xc89850),
  lm_tb_bonfire: lamp(6, 0xe08838), lm_tb_blacksmith: lamp(5, 0xe08030), lm_tb_hall: lamp(5, 0x4890a0),
  lm_org_lantern: lamp(5, WARM), lm_org_bonfire: lamp(9, 0xff9038), lm_org_coldfire: lamp(8, 0x9a60ff), lm_org_chasm: lamp(8, 0xff6020), lm_org_skytower: lamp(8, WARM, 'window'), lm_org_watch: lamp(4, WARM, 'window'),
  lm_dun_garok: lamp(8, WARM, 'window'), lm_angor_fortress: lamp(8, WARM, 'window'), lm_dun_snow: lamp(8, WARM, 'window'), lm_coldridge_gate: lamp(6, WARM), lm_gnomeregan: lamp(8, 0xffc860), lm_toshley: lamp(8, 0xa070ff), lm_gn_hut: lamp(5, 0xffc860, 'window'), lm_gn_house: lamp(6, 0xffc860, 'window'), lm_gn_tower: lamp(6, 0xffc860, 'window'), lm_dwarf_lodge: lamp(6, WARM),
  lm_agamand_mill: lamp(6, WARM, 'window'), lm_jansen_mill: lamp(6, WARM, 'window'), lm_mistmantle: lamp(7, WARM, 'window'), lm_coldhearth: lamp(6, WARM, 'window'), lm_tranquil_chapel: lamp(7, WARM), lm_raven_cemetery: lamp(7, WARM), lm_deathknell: lamp(8, 0x90d060), lm_raven_hill: lamp(7, WARM, 'window'), lm_shady_rest: lamp(6, WARM), lm_rotten_farm: lamp(6, WARM, 'window'), lm_ambermill: lamp(8, 0xb080ff, 'window'), lm_shadowfang: lamp(8, WARM, 'window'), lm_karazhan: lamp(8, 0x60e090, 'window'), lm_necropolis_float: lamp(9, 0x80f040), lm_plague_arch: lamp(7, 0x80f040), lm_binding_circle: lamp(6, 0x50e0b0),
  lm_quilboar_thorns: lamp(6, 0xff9038), lm_razorfen: lamp(7, 0xff9038), lm_twilight_tents: lamp(7, 0xff9038), lm_river_dock: lamp(7, WARM, 'window'), lm_kurzen_camp: lamp(7, WARM), lm_pirate_ship: lamp(7, WARM), lm_jaedenar: lamp(9, 0x80f040), lm_dreadmist: lamp(8, 0xff9038), lm_wayside_camp: lamp(7, 0xff9038), lm_ballal_ring: lamp(7, 0xff9038), lm_ironforge_gate: lamp(8, 0xff9038), lm_nesingwary_camp: lamp(7, 0xff9038),
  lm_jasper_mine: lamp(6, WARM), lm_noxious_glade: lamp(8, 0x80f040), lm_bog_camp: lamp(7, 0xff9038), lm_zeppelin_wreck: lamp(7, 0xff9038), lm_bloodsail_beach: lamp(9, 0xff9038), lm_maraudon_giant: lamp(7, 0xe05030), lm_orgrimmar_gate: lamp(9, 0xff9038), lm_plague_stead: lamp(7, 0x80f040),
  lm_telhamat: lamp(8, 0x60e0ff), lm_telredor: lamp(9, 0x60e0ff), lm_twin_spire: lamp(8, 0x60e0ff), lm_light_tomb: lamp(8, 0x3890ff), lm_auchindoun_ring: lamp(9, 0x6080ff), lm_shattrath_city: lamp(12, 0xfff0c0), lm_arakkoa_veil: lamp(7, 0xb060ff), lm_terokk_circle: lamp(7, 0xb060ff), lm_raven_trees: lamp(7, 0xb060ff), lm_naga_shrines: lamp(8, 0x60e0ff), lm_coilfang_intake: lamp(10, 0x30a0ff), lm_naga_pump: lamp(8, 0x30ffe0),
  lm_sporeggar_huts: lamp(9, 0x40ffd0), lm_marsh_giants: lamp(9, 0xff8840), lm_spawn_pods: lamp(8, 0xffa040), lm_funggor_cave: lamp(8, 0x50ff80), lm_bladespire_hold: lamp(8, 0xff9038), lm_ogre_domes: lamp(7, 0xff9038), lm_gruul_maw: lamp(8, 0xff9038), lm_blood_fence: lamp(7, 0xff9038), lm_trial_ring: lamp(7, 0xff9038), lm_dark_temple: lamp(11, 0x80ff30), lm_hellfire_hold: lamp(8, 0xff9038), lm_zethgor: lamp(7, 0xff9038),
  lm_legion_forge: lamp(9, 0x80ff30), lm_legion_hold: lamp(8, 0x80ff30), lm_kiljaeden_seat: lamp(9, 0x80ff30), lm_aggonar_bones: lamp(9, 0x80ff30), lm_fel_pits: lamp(10, 0x80ff30), lm_reaver_wreck: lamp(7, 0xff9038), lm_guldan_peak: lamp(10, 0x80ff30), lm_damned_altar: lamp(9, 0xb060ff), lm_deathforge_rift: lamp(9, 0x80ff30), lm_garadar: lamp(7, 0xff9038), lm_maghar_halls: lamp(7, 0xff9038), lm_bone_village: lamp(8, 0xff9038),
  lm_kilsorrow_keep: lamp(7, WARM, 'window'), lm_falcon_tower: lamp(8, 0xb060ff), lm_firewing_tower: lamp(8, 0xb060ff), lm_nether_forge: lamp(11, 0xe070ff), lm_tempest_ship: lamp(10, 0x9090ff), lm_ecodome_garden: lamp(9, 0xe070ff), lm_storm_spire: lamp(9, 0xe070ff), lm_ethereal_landing: lamp(9, 0xe070ff), lm_cosmowrench: lamp(8, 0xffc860), lm_gyro_span: lamp(7, 0xffc860), lm_kirinvar_tower: lamp(8, 0xe070ff), lm_nether_mine: lamp(7, 0xe070ff),
  lm_ogrila: lamp(8, 0x80ffd0), lm_crystal_spine: lamp(8, 0x80ffd0), lm_fallen_shard: lamp(9, 0xff4030), lm_element_rock: lamp(8, 0x50a0ff), lm_void_ridge: lamp(10, 0x4060ff),
  lm_red_crystal: lamp(9, 0xff4030),
  lm_nexus_column: lamp(11, 0x5090ff), lm_utgarde_horns: lamp(8, 0xff9038), lm_wyrmrest_tower: lamp(9, 0x60b8ff), lm_naxx_pyramid: lamp(10, 0x80ff30), lm_ulduar_city: lamp(10, 0x90ffb0), lm_icecrown_crown: lamp(10, 0x40b8ff), lm_loa_spire: lamp(8, 0xb080ff), lm_gundrak_pagodas: lamp(9, 0xb080ff), lm_warsong_keep: lamp(9, 0xff9038), lm_crystal_grove: lamp(10, 0xb0a8ff), lm_azure_front: lamp(10, 0xb080ff), lm_ruby_tree: lamp(9, 0xff9038),
  lm_azure_rift: lamp(10, 0x6090ff), lm_bronze_hourglass: lamp(8, 0x80c8e0), lm_obsidian_lake: lamp(9, 0xff6020), lm_sindragosa_pit: lamp(9, 0x50a0ff), lm_glimmer_rock: lamp(8, 0xc0d8ff), lm_sun_rock: lamp(8, 0xffd040), lm_moss_rock: lamp(8, 0x80f060), lm_sky_rock: lamp(8, 0x60a8ff), lm_lifeblood_cleft: lamp(9, 0xff4050), lm_gorloc_leaves: lamp(8, 0x60e8f0), lm_wolvar_domes: lamp(7, 0xff9038), lm_grizzlemaw_stump: lamp(9, 0xff9038),
  lm_log_towers: lamp(8, 0xff9038), lm_hollow_logs: lamp(7, 0xff9038), lm_saronite_wall: lamp(9, 0x40b8ff), lm_angrathar: lamp(9, 0x40b8ff), lm_enkilah_wall: lamp(8, 0x60a0ff), lm_nerubian_spires: lamp(7, 0x60a0ff), lm_vrykul_skorn: lamp(8, 0xff9038), lm_vrykul_snow: lamp(8, 0x60b8ff), lm_titan_colonnade: lamp(8, 0x60b8ff), lm_maker_rotunda: lamp(8, 0x60b8ff), lm_winter_fortress: lamp(8, 0x60b8ff), lm_engine_shaft: lamp(10, 0x60b8ff),
  lm_winter_tower: lamp(8, 0xff9038), lm_goblin_works: lamp(7, 0xff9038), lm_tuskarr_shore: lamp(9, 0xff9038), lm_taunka_lodges: lamp(7, 0xff9038), lm_frozen_war: lamp(7, 0x60b8ff), lm_windrunner_spire: lamp(8, 0xc0b0ff), lm_sunreaver_spire: lamp(8, 0xffb0a0), lm_anguish_ring: lamp(8, 0xff9038), lm_argent_pavilion: lamp(7, WARM, 'window'), lm_nidavelir: lamp(9, 0x60b8ff), lm_shadow_vault: lamp(9, 0x40b8ff),
  // The places WoW names that had none (lm_named.py, lm_named2.py).
  lm_pl_stormgate: lamp(7, WARM), lm_pl_anvilmar: lamp(7, WARM, 'window'), lm_pl_steelgrill: lamp(6, WARM), lm_pl_dunalgaz: lamp(6, WARM), lm_pl_algaz: lamp(6, WARM), lm_pl_grimbatol: lamp(7, 0xff9038), lm_pl_silverwing: lamp(6, 0xc0a0ff), lm_pl_thalassian: lamp(6, 0xff80a0), lm_pl_arcane: lamp(8, 0x9060ff), lm_pl_baeldun: lamp(6, WARM, 'window'), lm_pl_ratchet: lamp(7, WARM), lm_pl_steamwheedle: lamp(6, WARM), lm_raceway: lamp(5, 0xa8f070), lm_pl_mudsprocket: lamp(6, WARM), lm_pl_valorsrest: lamp(6, 0xc0a0ff), lm_pl_glory: lamp(7, 0xff7020), lm_pl_atamal: lamp(7, 0x60d090), lm_pl_oronok: lamp(6, 0xff9038), lm_pl_surge: lamp(9, 0x7060ff), lm_pl_templelife: lamp(6, 0x60d090), lm_pl_cathedral: lamp(8, 0x60a0ff), lm_pl_basilica: lamp(7, WARM, 'window'), lm_pl_faolsrest: lamp(5, WARM),
  // What the third look found (lm_named5.py).
  lm_pl_swampmanor: lamp(7, 0xff9038), lm_pl_westguardinn: lamp(7, WARM, 'window'), lm_pl_transitus: lamp(10, 0x9858f0), lm_pl_reliquary: lamp(10, 0xff7020), lm_pl_mamcrater: lamp(9, 0x28d0f0), lm_pl_waygate: lamp(8, 0xb0d8ff), lm_pl_draenethyst: lamp(9, 0x70e0c8), lm_pl_farshiremine: lamp(7, WARM), lm_pl_honormine: lamp(8, WARM), lm_pl_thrallmine: lamp(8, 0xff9038), lm_pl_forlornmine: lamp(9, 0x40b8e8), lm_pl_underlight: lamp(9, 0xff9038), lm_pl_halfshell: lamp(7, WARM), lm_pl_balargarde: lamp(8, 0xffa040, 'window'), lm_pl_battlescar: lamp(7, 0xff9038), lm_pl_voldrune: lamp(7, WARM), lm_pl_slagwatch: lamp(8, 0xff9038), lm_pl_netherwingmine: lamp(5, WARM), lm_pl_shaftzeon: lamp(6, 0x60d8ff), lm_pl_ancestors: lamp(7, WARM), lm_pl_fangpit: lamp(8, 0x4090ff),
  // The settlements passed over (lm_skipped.py).
  lm_pl_alcaz: lamp(6, WARM), lm_pl_ravenholdt: lamp(8, WARM, 'window'), lm_pl_blackhoof: lamp(8, 0xff9038), lm_pl_hatchethills: lamp(8, 0xff9038), lm_pl_barrierhills: lamp(8, 0xff9038), lm_pl_bloodmaulcamp: lamp(8, 0xff9038), lm_pl_bouldermok: lamp(7, 0xff9038), lm_pl_palea: lamp(7, 0xff9038), lm_pl_veilvekh: lamp(7, 0xb080ff), lm_pl_veillithic: lamp(7, 0xb080ff), lm_pl_veilreskk: lamp(7, 0xb080ff), lm_pl_skethcamp: lamp(7, 0xb080ff), lm_pl_skethwreck: lamp(7, 0xb080ff), lm_pl_wyrmskull: lamp(7, 0xff9038), lm_pl_mightstone: lamp(7, WARM), lm_pl_westwind: lamp(7, 0xff9038), lm_pl_magharground: lamp(7, 0xff9038), lm_pl_purgation: lamp(6, WARM, 'window'),
  // The older ones' last look (lm_older.py).
  lm_od_deathsstand: lamp(6, 0xff9038), lm_od_crystalvein: lamp(7, 0x5090ff), lm_od_bulwark: lamp(6, 0xff9038), lm_od_brightwood: lamp(7, 0xff9038), lm_od_elflake: lamp(7, 0xa0c8ff), lm_od_deathsrise: lamp(6, 0x60b0ff), lm_od_conflagration: lamp(9, 0x50a0ff), lm_od_amberstill: lamp(6, WARM, 'window'), lm_od_corins: lamp(5, 0x70e088), lm_od_terrordale: lamp(5, 0x70e088), lm_od_lightsbreach: lamp(6, 0xff9038), lm_od_aeriepeak: lamp(6, WARM),
  // What the second look found (lm_named3.py, lm_named4.py).
  lm_pl_hakkar: lamp(7, 0x60d090), lm_pl_blackfathom: lamp(6, 0x60a0ff), lm_pl_internment: lamp(6, WARM), lm_pl_farstrider: lamp(7, WARM, 'window'), lm_pl_dragonmaw: lamp(7, 0xff9038), lm_pl_irontree: lamp(7, 0x3ce82c), lm_pl_timbermaw: lamp(6, 0x60d090), lm_pl_ventureco: lamp(6, WARM), lm_pl_stratholme: lamp(8, 0xff7020), lm_pl_maultower: lamp(7, 0xff9038), lm_pl_bearpost: lamp(6, WARM), lm_pl_vordheart: lamp(6, WARM), lm_pl_speartower: lamp(6, 0xff9038), lm_pl_crimson: lamp(8, 0xff6040, 'window'), lm_pl_kulgalar: lamp(7, 0x60a0ff), lm_pl_idolhead: lamp(6, 0xff9038), lm_pl_nozronn: lamp(6, 0x3c8cff), lm_pl_fleshwerks: lamp(8, 0x5ac83c),
  lm_westfall_light: lamp(9, 0xffd070), lm_azora: lamp(7, WARM, 'window'), lm_ilgalar: lamp(8, 0x9050ff), lm_dalaran_dome: lamp(10, 0x9070ff), lm_hearthglen: lamp(7, WARM, 'window'), lm_stonewatch: lamp(6, WARM, 'window'), lm_moonbrook: lamp(7, WARM, 'window'),
  lm_moon_bridge: lamp(8, 0xb090ff), lm_cursed_tower: lamp(8, 0x9050ff), lm_elf_pool: lamp(8, 0x90b0ff), lm_orc_hold: lamp(7, 0xff9038),
  lm_kr_lamp: lamp(5.5, WARM), lm_bridge_wharf_36: lamp(5, WARM), lm_bridge_goblin_36: lamp(5, WARM), lm_bridge_elfdock_32: lamp(5, 0x8ac8ff), lm_bridge_tuskarr_28: lamp(4.5, WARM), lm_ship_turtle: lamp(6, WARM), lm_troll_ruin: lamp(6, 0x60ff90), lm_tunnel_gate: lamp(6, WARM), hw_lantern: lamp(4.5, WARM), mk_lantern: lamp(5, WARM), hw_post_lantern: lamp(6, WARM),
  gy_lamp: lamp(6, 0x70ffb0), hw_skull_candle: lamp(4, WARM), hw_candles: lamp(4, WARM), hw_candle_melted: lamp(4, WARM), mk_candles: lamp(4, WARM), sw_mush_4: lamp(4.5, 0x60ffb0),
  
  
};
/** The villages' houses' (lm_houses.py). */
const lit = (names: string, l: ReturnType<typeof lamp>) => { for (const n of names.split(' ')) KINDS[`lm_vh_${n}`] = l; };
lit('oracle1', lamp(5, 0x60e8f0)); lit('vrhall vrlong', lamp(8, 0xff9038, 'window')); lit('vrhouse vrhut vrtower', lamp(5.5, 0xff9038, 'window')); lit('vrhalls vrlongs', lamp(8, 0x60b8ff, 'window')); lit('vrhouses vrhuts vrtowers', lamp(5.5, 0x60b8ff, 'window'));
lit('icetower icetower2', lamp(6, 0xff7030)); lit('icehall', lamp(8, 0x60b8ff)); lit('drhut drpod brtower', lamp(5, 0xff9038)); lit('redchapel redabbey redsmith redmill dmill trapcabin traplodge traptower logger', lamp(6, WARM, 'window'));
lit('ogretower draktower orcbarrack irongreat', lamp(7, 0xff9038)); lit('drakhouse drakhouse3 drakslab ironblock ironround', lamp(5, 0xff9038, 'window')); lit('kilhall kiltower kilmage kilfort', lamp(6, WARM, 'window')); lit('veilhouse veilshack veilhut', lamp(5, 0xb080ff));
lit('slaughter skulltower cryptspire ziggurat', lamp(7, 0x80ff30));
/** The Horde's own buildings' (pactTowns.ts), by model: their fires and lit windows. */
const PACT_LAMPS: typeof KINDS = {
  spit: lamp(5, 0xff9038),
  inn: lamp(8, WARM), warhall: lamp(8, 0xff9038), tuskhall: lamp(7, WARM), boghall: lamp(7, WARM), zeptower: lamp(7, WARM, 'window'), bivouac: lamp(6, 0xff9038), campinn: lamp(6, WARM), frostkeep: lamp(7, WARM), frosthut: lamp(5, WARM), cragden: lamp(6, WARM),
  tepee: lamp(6, WARM), tlodge: lamp(7, WARM), roundtent: lamp(5, WARM), trolhall: lamp(7, 0xff9038), trolhut: lamp(5, WARM), cauldron: lamp(6, 0x80f040), brillhall: lamp(7, WARM, 'window'), brillhouse: lamp(6, WARM, 'window'), brillchapel: lamp(6, WARM, 'window'),
  gothinn: lamp(8, 0xa070ff, 'window'), gothtower: lamp(6, 0xa070ff, 'window'), vatwagon: lamp(6, 0x80f040), clayhall: lamp(8, WARM), clayhut: lamp(5, WARM), ironhold: lamp(8, 0xff9038),
  orcsmith: lamp(7, 0xff9038), bogsmith: lamp(7, 0xff9038), kennel: lamp(4, WARM), magetower: lamp(7, 0x90f050), twostorey: lamp(7, WARM, 'window'), orchut: lamp(6, WARM), boggreat: lamp(7, WARM), huta: lamp(4, WARM), hutc: lamp(4, WARM), chicken: lamp(4, WARM), ttepee: lamp(5, WARM), hutbig: lamp(6, WARM), druidtent: lamp(7, WARM), trolmall: lamp(6, 0xff9038), zanghold: lamp(7, 0xff9c58),
  ironbarr: lamp(8, 0xff9038), ironhovel: lamp(6, 0xff9038), claymill: lamp(5, WARM), clayfarm: lamp(5, WARM), claysmall: lamp(4, WARM), gothhouse: lamp(6, 0xa070ff, 'window'), gothapoth: lamp(8, 0xa070ff, 'window'), gothgaz: lamp(5, WARM),
  fwinn: lamp(8, WARM, 'window'), fwspire: lamp(6, WARM, 'window'), fwhouse: lamp(5, WARM, 'window'), fwhouse2: lamp(5, WARM, 'window'), fwlamp: lamp(6, 0x80e8ff), fwgate: lamp(6, 0x80e8ff), trinn: lamp(8, 0xff7088, 'window'), trtower: lamp(6, 0xff7088, 'window'), trhouse: lamp(5, 0xff7088, 'window'), trhouse2: lamp(5, 0xff7088, 'window'), trlamp: lamp(7, 0x80e8ff), trheart: lamp(6, 0x80e8ff),
  azinn: lamp(8, 0xff80c0, 'window'), azhull: lamp(7, 0xb880ff), azcrystal: lamp(8, 0xb880ff), aztorch: lamp(5, 0xb880ff), azgems: lamp(4, 0xb880ff), bltower: lamp(8, 0xff6048), blpods: lamp(5, 0xff6048), blpod: lamp(6, 0xff6048, 'window'), blcrystal: lamp(8, 0xff6048), blgems: lamp(4, 0xff6048),
  // (Each Alliance and neutral town's own: settlements.ts, OWN.)
  // (The Night Elves', the Draenei's and the dwarves' towns: allianceTowns.ts.)
  neinn: lamp(6, 0x80c0ff, 'window'), neinnd: lamp(6, 0x80c0ff, 'window'), necross: lamp(6, 0x80c0ff, 'window'), necrossd: lamp(6, 0x80c0ff, 'window'), neoutpost: lamp(6, 0x80c0ff, 'window'), nehouse: lamp(6, 0x80c0ff, 'window'), nehoused: lamp(6, 0x80c0ff, 'window'), newell: lamp(7, 0x80c0ff), newellp: lamp(7, 0x80c0ff), nelamp: lamp(5, 0x80c0ff), negaz: lamp(5, 0x80c0ff), sigate: lamp(5, 0x80c0ff), nestonelamp: lamp(5, 0x80c0ff), netent: lamp(4, 0x80c0ff), netentw: lamp(4, 0x80c0ff), taltent: lamp(4, 0x80c0ff), nestall: lamp(4, 0x80c0ff), felamp: lamp(5, 0x90ff70), silamp: lamp(5, 0xb8f070),
  telsmith: lamp(6, 0xc080ff), telhut: lamp(6, 0xc080ff), telhutb: lamp(6, 0xc080ff), telfount: lamp(6, 0xc080ff), tellamp: lamp(6, 0xc080ff), telbrazier: lamp(6, 0xc080ff), telgems: lamp(4, 0xc080ff), teltent: lamp(4, 0xc080ff), telstall: lamp(4, 0xc080ff),
  dwhouseg: lamp(6, WARM, 'window'), dwhovels: lamp(6, WARM, 'window'), dwhovelg: lamp(6, WARM, 'window'), dwhovelw: lamp(6, WARM, 'window'), dwkeepg: lamp(8, 0xff9038), dwkeepw: lamp(8, 0xff9038), dwsmiths: lamp(8, 0xff9038), dwsmithg: lamp(8, 0xff9038), whinn: lamp(8, WARM, 'window'), whtower: lamp(6, WARM, 'window'), dwfires: lamp(8, 0xff9038), dwfireg: lamp(8, 0xff9038), dwfirew: lamp(8, 0xff9038), dwlamps: lamp(5, WARM), dwlampg: lamp(5, WARM), dwlampw: lamp(5, WARM), dwstablew: lamp(5, WARM), dwtowerg: lamp(5, WARM), dwtowerw: lamp(5, WARM), dwstall: lamp(5, WARM), tilamp: lamp(5, 0xff9038), tistove: lamp(5, 0xff9038), titent: lamp(5, 0xff9038), titent2: lamp(5, 0xff9038),
  senttower: lamp(8, WARM, 'window'), lakehall: lamp(8, WARM, 'window'), darkhall: lamp(8, WARM, 'window'), southhall: lamp(8, WARM, 'window'), thunderbrew: lamp(8, WARM, 'window'), stoutlager: lamp(8, WARM, 'window'), menethilkeep: lamp(8, WARM, 'window'), foothold: lamp(8, WARM, 'window'), nethergarde: lamp(8, WARM, 'window'), lhchapel: lamp(8, WARM, 'window'), thoriumtower: lamp(8, WARM, 'window'), bbport: lamp(7, WARM, 'window'), bbsailor: lamp(7, 0xff7040, 'window'), bbware: lamp(6, WARM, 'window'), bbhouse1: lamp(5, 0xff7040, 'window'), bbhouse2: lamp(5, 0xff7040, 'window'), bbpile: lamp(5, WARM),
  gzdome: lamp(6, WARM), gzinn: lamp(7, WARM), gzgate: lamp(6, WARM), evdome: lamp(6, WARM), evinn: lamp(7, WARM), evgate: lamp(6, WARM), k3dome: lamp(6, WARM), k3inn: lamp(7, WARM), k3gate: lamp(6, WARM), a5dome: lamp(6, WARM), a5inn: lamp(7, WARM), a5gate: lamp(6, WARM), gzvault: lamp(6, WARM), a5vault: lamp(6, WARM), gobspot: lamp(4.5, 0xffe090),
  amberpine: lamp(8, WARM, 'window'), argentstand: lamp(8, WARM, 'window'), honorhold: lamp(8, WARM, 'window'), allerian: lamp(8, WARM, 'window'), violetcitadel: lamp(8, WARM, 'window'), evobs: lamp(8, WARM), wildhammer: lamp(8, WARM, 'window'),
  dolanaar: lamp(7, 0x80c0ff), auberdine: lamp(7, 0x80c0ff), astranaar: lamp(7, 0x80c0ff), nighthaven: lamp(7, 0x80c0ff), sanctuary: lamp(7, 0x80c0ff), nijeltower: lamp(7, 0x80c0ff), cenhold: lamp(7, 0x80c0ff), cenrefuge: lamp(7, 0x80c0ff), feathermoon: lamp(7, 0x80c0ff), sylvanaar: lamp(7, 0x80c0ff), stonecolonnade: lamp(7, 0x80c0ff), thalanaar: lamp(7, 0x80c0ff), telaar: lamp(7, 0xb880ff),
  ...Object.fromEntries(['hulampe', 'hulampr', 'hulampd', 'hulampw', 'hulampv', 'nhlamp', 'nhlamps'].map(k => [k, lamp(5.5, WARM)])), ...Object.fromEntries(['hutorch', 'nhfire', 'nhfires', 'hugatev', 'hugateh', 'drhut', 'drhood'].map(k => [k, lamp(5, 0xff9038)])), hucauldron: lamp(5, 0xff9038),
};
/** The lamp a piece of scenery gives, if it gives one: lights and fires, and the windows of the buildings people live in. */
export function lampOf(p: { kind: string; x: number; z: number; rot: number; scale: number }, zone: string): Lamp | null {
  const k = KINDS[p.kind] ?? PACT_LAMPS[(pactModel(p.kind) ?? p.kind).replace('lm_pt_', '')], own = p.kind.startsWith('dg_') ? DG_MODEL[p.kind]?.l : undefined;
  // (A dungeon's piece: its brightest light only, so a room keeps to a few.)
  if (own) { const [x, z, r, colour] = own.reduce((a, b) => (b[2] > a[2] ? b : a)), c = Math.cos(p.rot), s = Math.sin(p.rot); return { x: p.x + (x * c + z * s) * p.scale, z: p.z + (z * c - x * s) * p.scale, r, colour, kind: 'fire' }; }
  if (k) return { x: p.x, z: p.z, ...k, ...(zone === 'haunted' && p.kind === 'hw_post_lantern' ? { colour: 0xb8a0ff } : {}) }; // (the haunted woods' lanterns burn violet)
  if (/^t_(den_org|hall_(org|h))/.test(p.kind)) return { x: p.x + Math.sin(p.rot) * 3, z: p.z + Math.cos(p.rot) * 3, ...lamp(9, 0x9a60ff) };
  if (/^t_(home|tavern|church|market|blacksmith|barracks|hall|sanctum|lodge|library)/.test(p.kind)) return { x: p.x + Math.sin(p.rot) * 3, z: p.z + Math.cos(p.rot) * 3, ...lamp(6.5, WARM, 'window') };
  return null;
}

interface Flash { x: number; z: number; r: number; colour: THREE.Color; life: number; max: number }
const flashes: Flash[] = [];
/** Light thrown on everything round a point for a moment (a skill landing). */
export function flashLight(x: number, z: number, r: number, colour: number, life = 0.35) {
  // (One on top of another is one: rings and slashes come in threes.)
  const near = flashes.find(f => Math.hypot(f.x - x, f.z - z) < 1.5 && f.life > f.max * 0.6);
  if (near) { near.r = Math.max(near.r, r); near.max = near.life = Math.max(near.life, life); return; }
  flashes.push({ x, z, r, colour: new THREE.Color().setHex(colour, THREE.LinearSRGBColorSpace), life, max: life });
}

// (Colours as they're drawn: this light goes on after the picture's in screen colours.)
const c = new THREE.Color();
/** Each frame: the pool on you, and the lamps nearest you. `moving`: what carries a light of its own this frame. */
export function updateLight(x: number, z: number, lamps: Iterable<Lamp>, moving: readonly { x: number; z: number; r: number; colour: number }[], dt: number, time: number) {
  L.hero.value.x = x; L.hero.value.y = z;
  const near: { l: Lamp; d: number }[] = [];
  for (const l of lamps) { if (l.kind === 'window' && night < 0.05) continue; const d = Math.hypot(l.x - x, l.z - z); if (d < LIGHT.far) near.push({ l, d }); }
  near.sort((a, b) => a.d - b.d);
  // (Each fades out before it's too far, or before a nearer one takes its place, so none goes out at once.)
  const end = Math.min(LIGHT.far, near[STANDING]?.d ?? Infinity);
  let lit = 0; // (those lit, packed to the front: the shader stops after them)
  const put = (x: number, z: number, r: number) => { L.at.value[lit].set(x, z, r); L.col.value[lit++].set(c.r, c.g, c.b); };
  for (let i = 0; i < STANDING; i++) {
    const n = near[i];
    if (!n) break;
    const flicker = n.l.kind === 'fire' ? 0.92 + 0.08 * Math.sin(time * 9 + n.l.x) * Math.sin(time * 5.3 + n.l.z) : 1;
    const on = n.l.kind === 'fire' ? LIGHT.day + (1 - LIGHT.day) * night : n.l.kind === 'moon' ? 0.4 : 0.8 * night;
    c.setHex(n.l.colour, THREE.LinearSRGBColorSpace).multiplyScalar(Math.min(1, (end - n.d) / 5) * flicker * on);
    if (c.r + c.g + c.b > 0.01) put(n.l.x, n.l.z, n.l.r);
  }
  for (const f of flashes) f.life -= dt;
  for (let k = flashes.length; k--;) if (flashes[k].life <= 0) flashes.splice(k, 1);
  const bright = 0.5 + 0.5 * night;
  for (let i = 0; i < FLASHES; i++) {
    const f = flashes[flashes.length - 1 - i], m = moving[i - flashes.length];
    if (f) { const k = f.life / f.max; c.copy(f.colour).multiplyScalar(k * bright); put(f.x, f.z, f.r); }
    else if (m) { c.setHex(m.colour, THREE.LinearSRGBColorSpace).multiplyScalar(0.8 * bright); put(m.x, m.z, m.r); }
  }
  L.n.value = lit;
}
setNight(0);
