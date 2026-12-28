// What's wet, burning or lit from inside in the scenery's models, brought to life (Steve 2026-12-25, after the doorways:
// "is there anything else like this that needs reviewing?"). Each was modelled as one flat colour: a basin's water a
// blue sheet, a brazier's fire an orange cone, a crystal the same purple on every side. Their triangles are taken out of
// the model as it loads and drawn here: pools and falls that move (water, slime, lava), panes of leaded glass with a lamp
// behind, pits you see down into, flames that lick, and everything else that glows as crystal: its sides shaded apart, a
// brighter heart with something drifting in it. Which is which: surfaces.ts, by scripts/surfaces.mjs.
import * as THREE from 'three';
import { U } from './gfx';
import { paintTiles } from './paint';
import { SURFACES } from './surfaces';
import { SOLID_STEAM } from './vapours';
import { loadGround, packOf } from './tiles';
import { LAVA_SKIN, wavesTex } from './water';

type Part = { geometry: THREE.BufferGeometry; matrix: THREE.Matrix4 };
/** What a triangle is, as its corners carry it to the shader. */
const KIND = { crystal: 0, water: 1, slime: 2, lava: 3, falls: 4, pane: 7, pit: 8, beyond: 9, melt: 10 } as const; // (falls: 4 water, 5 slime, 6 lava)

/** What lies past the walls of the cities under a roof, once one dark sheet: by their edges' models, its colour there and what it
 *  is now (0 the mountain's broken rock, 1 a ship's hull, 2 overgrown rock). */
const BEYOND: Record<string, [top: number, is: number, colour: number]> = { if: [0x231b18, 0, 0x6e5444], uc: [0x16161e, 0, 0x4c4e62], ex: [0x1c1628, 1, 0x3a3054], sh: [0x4a5a44, 2, 0x74764e] };
/** Models whose glow is something kept in glass: it has bubbles rising in it, and no cracks. */
const VESSEL = /vat|souls|tank|_lab|alembic|still|gears|thermaplugg|_maker|dreamer|noxxion|cauldron|specimen|tube/;
/** Soft things that glow: no cracks in them either. */
const SOFT = /_cap|mushroom|spore|toad|fung|egg|pod|cocoon|flower|bloom|lantern|lamp|globe|orb|naaru/;

/** Models whose glow (what's fire's colour or fel's of it) is lava or fel running: streams down a slope, runs in a floor, cracks with it under them. */
const RUNS = /_cracks$|felcrack|hellcrack|lavarun|moltenrun|guldan_peak|deathforge_rift|legion_forge|fel_pits|obsidian_lake|nax_geysers|aggonar_bones|lm_if_forge|lm_fire_plume|mc_vent|ember_altar/;
const runny = (r: number, g: number, b: number) => { const m = Math.max(r, g, b); return m > 0.2 && b < m * 0.55 && Math.min(r, g, b) < m * 0.5; };
/** What's made of nothing but light (Steve 2026-12-27: the Waygate "is light not solid beams", the Transitus Shield "a bubble not an opaque
 *  structure"), by model: never modelled solid, but named here and drawn see-through. In the model's own space (m): `beam` a standing
 *  column [x, foot, z, radius, height, colour, radius at its top], `shaft` the same but fading out into the sky, `bubble` a dome
 *  [x, foot, z, radius, height, colour, how strong if not 1]. Whatever glows in a beam's place in an older model is taken out of it. */
export const LIGHT: Record<string, ['beam' | 'shaft' | 'bubble', ...number[]][]> = {
  lm_pl_waygate: [['beam', 0, 0.72, -0.8, 1.02, 4.72, 0xd8ecff]], lm_pl_transitus: [['bubble', 0, 0, -0.8, 4.6, 4.5, 0xb45cf0]],
  lm_dalaran_dome: [['bubble', 0, 0, -1.6, 6.6, 6.4, 0x8c5cff, 1.6]], lm_ecodome_garden: [['bubble', 0, 0.7, -2, 6.15, 5.7, 0xd868e8]],
  lm_pl_surge: [['beam', 0, 0.3, -0.8, 0.62, 6.5, 0x7a6cff, 0.55]], lm_nether_forge: [['shaft', 0, 7, -2.6, 0.62, 8, 0xe060ff, 0.5]], lm_shattrath_city: [['shaft', 0, 8.6, -4, 0.72, 7, 0xe6f6ff, 0.6]],
  lm_azure_rift: [['shaft', 0, 0.1, -0.6, 1, 10.5, 0x58adff, 0.6]], lm_nexus_column: [['shaft', 0, 3.2, -1.6, 1.1, 11, 0x5eb9ff, 0.7]],
  dg_eye_surge: [['shaft', 0, 0.12, 0, 0.62, 6.4, 0x7396ff, 0.7]], dg_ocu_lightshaft: [['shaft', 0, 0.12, 0, 0.7, 6.4, 0x64c9ff, 0.75]],
};

/** Take what's alive out of one of a model's meshes: the rest of it (none left: null), what's drawn by `livingMaterial`, and
 *  its flames (`flameMaterial`). `glow`: how strongly the mesh burns (0: it doesn't, but for corners of no alpha). */
export function splitLiving(file: string, part: Part, glow: number, tint: THREE.Color): { rest: THREE.BufferGeometry | null; living: THREE.BufferGeometry | null; flames: THREE.BufferGeometry | null } | null {
  const S = SURFACES[file] ?? {}, past = BEYOND[/^lm_(\w\w)_rim_/.exec(file)?.[1] ?? ''], pos = part.geometry.getAttribute('position'), nrm = part.geometry.getAttribute('normal'), col = part.geometry.getAttribute('color'), ix = part.geometry.index;
  if (!col || !nrm || (!glow && col.itemSize < 4 && !S.l && !S.p && !past && !SOLID_STEAM[file])) return null;
  const n = ix ? ix.count : pos.count, turn = new THREE.Matrix3().getNormalMatrix(part.matrix), keep: number[] = [];
  const P: number[] = [], N: number[] = [], T: number[] = [], A: number[] = [], G: number[] = [], rest: { at: number[]; v: THREE.Vector3[]; k: number }[] = [], fires = new Set<number[]>();
  const e = new THREE.Vector3(), f = new THREE.Vector3(), m = new THREE.Vector3(), c = new THREE.Color();
  const put = (at: number[], v: THREE.Vector3[], k: number, kind: number, info: (p: THREE.Vector3) => number[]) => at.forEach((i, j) => {
    const p = v[j]; P.push(p.x, p.y, p.z); m.fromBufferAttribute(nrm, i).applyMatrix3(turn).normalize(); N.push(m.x, m.y, m.z);
    T.push(col.getX(i) * tint.r, col.getY(i) * tint.g, col.getZ(i) * tint.b, kind); A.push(...info(p)); G.push(k);
  });
  const inBox = (v: THREE.Vector3[], x: number, z: number, hx: number, hz: number) => v.every(p => Math.abs(p.x - x) < hx + 0.04 && Math.abs(p.z - z) < hz + 0.04);
  for (let t = 0; t < n; t += 3) {
    const at = [0, 1, 2].map(k => ix ? ix.getX(t + k) : t + k), v = at.map(i => new THREE.Vector3().fromBufferAttribute(pos, i).applyMatrix4(part.matrix));
    const k = glow || (col.itemSize === 4 && (col.getW(at[0]) + col.getW(at[1]) + col.getW(at[2])) / 3 < 0.5 ? 1 : 0);
    e.subVectors(v[1], v[0]); f.subVectors(v[2], v[0]); e.cross(f).normalize();
    const steam = SOLID_STEAM[file]; if (steam && v.every(p => p.y > steam && Math.hypot(p.x, p.z) < 1.3) && Math.min(col.getX(at[0]), col.getY(at[0]), col.getZ(at[0])) > 0.35) continue; // (steam modelled as lumps: vapours.ts has it now)
    const level = e.y > 0.85, box = (d: number[]) => (p: THREE.Vector3) => [p.x - d[0], p.z - d[2], d[3], d[4]];
    if (!k) {
      if (past && level && v[0].y > 2 && alike(c.setRGB(col.getX(at[0]), col.getY(at[0]), col.getZ(at[0])), past[0])) { put(at, v, 0, KIND.beyond, () => [0, 0, 0, past[1]]); a8.setHex(past[2]).toArray(T, T.length - 12); a8.toArray(T, T.length - 8); a8.toArray(T, T.length - 4); continue; }
      const l = level ? S.l?.find(d => d[6] !== undefined && v.every(p => Math.abs(p.y - d[1]) < 0.14) && inBox(v, d[0], d[2], d[3], d[4]) && alike(c.setRGB(col.getX(at[0]), col.getY(at[0]), col.getZ(at[0])), d[6])) : undefined;
      const p = level && !l ? S.p?.find(d => v.every(p => Math.abs(p.y - d[1]) < 0.12) && inBox(v, d[0], d[2], d[3], d[4]) && col.getX(at[0]) + col.getY(at[0]) + col.getZ(at[0]) < 0.08) : undefined;
      if (l) put(at, v, 0, KIND.water + l[5], box(l)); else if (p) { put(at, v, p[6], KIND.pit, q => [q.x - p[0], q.z - p[2], p[7] ? -p[3] : p[3], p[4]]); for (const back of [12, 8, 4]) a8.setHex(p[5]).toArray(T, T.length - back); } else keep.push(...at);
      continue;
    }
    if (level && v[0].y < 0.3 && /_rim_/.test(file)) { const vile = file.startsWith('lm_uc'), from = T.length; put(at, v, k, vile ? KIND.slime : KIND.water, () => [0, 0, 6, 6]); if (vile) for (let i = from; i < T.length; i += 4) { T[i] = T[i] * 2.6 + 0.06; T[i + 1] *= 1.7; } continue; } // (a city's canals and lakes, any shape; the Undercity's slime brighter than it's modelled, as WoW's lights the place)
    const fire = S.f?.find(d => v.every(p => Math.hypot(p.x - d[0], p.z - d[2]) < d[3] * 1.12 + 0.05 && p.y > d[1] - 0.05 && p.y < d[1] + d[4] + 0.05));
    if (fire) { fires.add(fire); continue; }
    const l = S.l?.find(d => d[6] === undefined && v.every(p => p.y < d[1] + 0.05 && p.y > d[1] - 0.5) && inBox(v, d[0], d[2], d[3], d[4]));
    if (l) { put(at, v, k, KIND.water + l[5], box(l)); continue; }
    const s = S.s?.find(d => inBox(v, d[0], d[2], d[3], d[5]) && v.every(p => Math.abs(p.y - d[1]) < d[4] + 0.05));
    if (s) { put(at, v, k, KIND.falls + s[6], p => [p.x * e.z - p.z * e.x, p.y, Math.max(s[3], s[5]), s[4]]); continue; }
    const w = S.w?.find(d => v.every(p => Math.abs((p.x - d[0]) * d[3] + (p.z - d[2]) * d[4]) < d[7] + 0.05 && Math.abs((p.x - d[0]) * d[4] - (p.z - d[2]) * d[3]) < d[5] / 2 + 0.05 && Math.abs(p.y - d[1]) < d[6] / 2 + 0.05));
    if (w) { const face = Math.abs(e.x * w[3] + e.z * w[4]) > 0.6; put(at, v, k, KIND.pane, p => [(p.x - w[0]) * w[4] - (p.z - w[2]) * w[3], p.y - w[1], face ? w[5] / 2 : 0, w[6] / 2]); continue; }
    if (RUNS.test(file) && runny(col.getX(at[0]), col.getY(at[0]), col.getZ(at[0]))) { put(at, v, k, KIND.melt, () => [0, 0, 0, 0]); continue; }
    if (LIGHT[file]?.some(([is, x, y, z, r, h, , top]) => (is !== 'bubble' || v.every(p => Math.hypot((p.x - x) / r, (p.y - y) / h, (p.z - z) / r) > 0.85)) && v.every(p => Math.hypot(p.x - x, p.z - z) < Math.max(r, top ?? r) * 1.2 && p.y > y - 0.25 && p.y < y + h + 0.1) && Math.max(...v.map(p => p.y)) > y + 0.25)) continue;
    rest.push({ at, v, k });
  }
  // Whatever else glows, by the piece (what touches): how high up it each corner is, and how big it is.
  const id = new Map<string, number>(), up: number[] = [], find = (i: number) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  const first = rest.map(({ v }) => { const [a, b, d] = v.map(p => { const key = `${Math.round(p.x * 100)},${Math.round(p.y * 100)},${Math.round(p.z * 100)}`; let i = id.get(key); if (i === undefined) { id.set(key, i = up.length); up.push(i); } return i; }); up[find(b)] = find(a); up[find(d)] = find(a); return a; });
  const boxes = new Map<number, THREE.Box3>(), held = VESSEL.test(file) ? 1 : SOFT.test(file) ? 0.45 : 0;
  rest.forEach(({ v }, i) => { const r = find(first[i]), b = boxes.get(r) ?? boxes.set(r, new THREE.Box3()).get(r)!; for (const p of v) b.expandByPoint(p); });
  const size = new THREE.Vector3();
  rest.forEach(({ at, v, k }, i) => { const r = find(first[i]), b = boxes.get(r)!; b.getSize(size); const s = [size.x, size.y, size.z].sort((x, y) => y - x)[1], seed = (r * 0.618) % 1, y0 = b.min.y, h = Math.max(size.y, 0.01); put(at, v, k, KIND.crystal, p => [(p.y - y0) / h, s, seed, held]); });
  if (!P.length && !fires.size && keep.length === n) return null;
  let left: THREE.BufferGeometry | null = null, living: THREE.BufferGeometry | null = null;
  if (keep.length) { left = part.geometry.clone(); left.setIndex(keep); }
  if (P.length) {
    living = new THREE.BufferGeometry();
    for (const [name, a, w] of [['position', P, 3], ['normal', N, 3], ['aTone', T, 4], ['aLive', A, 4], ['aGlow', G, 1]] as const) living.setAttribute(name, new THREE.Float32BufferAttribute(a, w));
  }
  return { rest: left, living, flames: fires.size ? flamesOf([...fires]) : null };
}
const a8 = new THREE.Color();
/** Whether a corner's colour is this one, near enough. */
function alike(c: THREE.Color, hex: number) { a8.setHex(hex); return Math.abs(c.r - a8.r) + Math.abs(c.g - a8.g) + Math.abs(c.b - a8.b) < 0.05 + 0.4 * (a8.r + a8.g + a8.b); }

const ROUGH: { value: THREE.Texture | null } = { value: null };
let living: THREE.MeshLambertMaterial | null = null;
/** What they're all drawn with but the flames (its shader needs `vSeeWorld`, the world position: `placed`, world.ts). */
export function livingMaterial(): THREE.MeshLambertMaterial {
  if (living) return living;
  const mat = living = new THREE.MeshLambertMaterial({ name: 'living' });
  const [stone] = paintTiles(); void loadGround().then(() => { ROUGH.value = packOf('rock', 'cracked', 'grass'); });
  mat.onBeforeCompile = sh => {
    sh.uniforms.tWaves = { value: wavesTex() }; sh.uniforms.tStone = { value: stone }; sh.uniforms.uLiveT = U.time; sh.uniforms.tRough = ROUGH;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aTone, aLive; attribute float aGlow; varying vec4 vTone, vLive; varying float vGlow; varying vec3 vLiveN;')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
  vTone = aTone; vLive = aLive; vGlow = aGlow; vLiveN = normal;
#ifdef USE_INSTANCING
  vLiveN = mat3(instanceMatrix) * vLiveN;
#endif
  vLiveN = mat3(modelMatrix) * vLiveN;`);
    sh.fragmentShader = '#define SELF_LIT\n#define OWN_GLOW\n' + sh.fragmentShader
      .replace('#include <common>', `#include <common>
uniform sampler2D tWaves, tStone, tRough; uniform float uLiveT; varying vec4 vTone, vLive; varying float vGlow; varying vec3 vLiveN; float selfLit = 0.0; vec3 ownGlow = vec3(0.0);
const mat2 LIVE_TURN = mat2(0.8, -0.6, 0.6, 0.8);`)
      .replace('#include <clipping_planes_pars_fragment>', `#include <clipping_planes_pars_fragment>\n${LIVE}`) // (after `vSeeWorld`)
      .replace('#include <color_fragment>', `{
    vec3 rd = normalize(vSeeWorld - cameraPosition), n = normalize(vLiveN), c = pow(max(vTone.rgb, vec3(0.0)), vec3(0.4545)); // (c: as it shows on the screen)
    float kind = floor(vTone.a + 0.5); selfLit = kind > 7.5 && kind < 8.5 ? 0.0 : vGlow; // (a pit's: how deep it is)
    c = kind < 0.5 ? liveCrystal(c, n, rd) : kind < 1.5 ? liveWater(c) : kind < 2.5 ? liveSlime(c) : kind < 3.5 ? liveLava(c) : kind < 6.5 ? liveFalls(c, kind - 4.0) : kind < 7.5 ? livePane(c, n, rd) : kind < 8.5 ? livePit(c, rd, vGlow) : kind < 9.5 ? liveBeyond(c, vLive.w) : liveRun(c, n);
    if (kind > 2.5 && kind < 3.5 || kind > 5.5 && kind < 6.5 || kind > 9.5) selfLit = 1.0; else if (kind > 6.5 && kind < 7.5 || kind < 0.5) selfLit = max(selfLit, 0.8);
    ownGlow = c; diffuseColor.rgb = pow(max(c, vec3(0.0)), vec3(2.2));
  }`)
      .replace('#include <dithering_fragment>', `#include <dithering_fragment>
#ifndef HAZE_ON
  gl_FragColor.rgb = mix(gl_FragColor.rgb, ownGlow, selfLit); // (drawn outside the game, for pictures; in it, light.ts does this)
#endif`);
  };
  return mat;
}

/** Each kind's colour on the screen, from `c` its own. */
const LIVE = `${LAVA_SKIN}
vec3 livePale(vec3 c, float k) { return mix(c, vec3(1.0), k); }
// A pool's edge: how far in from it this is (m); round, or square (its z half given as less than 0).
float liveShore() { vec2 h = abs(vLive.zw), p = vLive.xy; float round = (1.0 - length(p / h)) * min(h.x, h.y); return max(round, 0.0); }
vec3 liveWater(vec3 c) {
  vec2 p = vSeeWorld.xz; float t = uLiveT, e = liveShore(), big = min(vLive.z, vLive.w), s = clamp(big / 3.0, 0.4, 1.0);
  vec4 lo = texture2D(tWaves, p / (9.0 * s) + t * 0.004), a = texture2D(tWaves, p / (4.2 * s) + vec2(0.021, 0.013) * t / s), b = texture2D(tWaves, LIVE_TURN * p / (2.7 * s) - vec2(0.016, -0.023) * t / s);
  vec2 n = a.xy + b.xy - 1.0; float r = length(vLive.xy);
  n += vLive.xy / max(r, 0.1) * sin(r * 9.0 / s - t * 3.2) * 0.35 * exp(-r / (big * 0.45)); // (rings out from the middle)
  float deep = smoothstep(0.0, 0.55 * big, e), web = 1.0 - smoothstep(0.0, 0.34, min(a.z, b.z + 0.1));
  c = mix(livePale(c, 0.12), c * c * 0.75 + c * 0.12, deep * 0.85) * (0.8 + 0.4 * lo.a);
  c *= 1.0 + n.x * 0.55 - n.y * 0.8; c += c * web * web * 0.75 * (1.0 - deep * 0.5);
  float lace = smoothstep(0.62, 0.15, b.z), run = fract(t * 0.13 + lo.a);
  float foam = (1.0 - smoothstep(0.03, 0.16 * s + 0.05, e)) * (0.35 + 0.65 * lace) + (1.0 - smoothstep(0.0, 0.05, abs(e - (1.0 - run) * 0.45 * s))) * lace * sin(run * 3.14) * 0.5;
  c = mix(c, livePale(c, 0.55) + 0.1, clamp(foam, 0.0, 0.8));
  float glint = smoothstep(0.978, 0.998, dot(normalize(vec3(n.x * 0.5, 1.0, n.y * 0.5)), vec3(0.19, 0.961, -0.2))) * smoothstep(0.4, 0.6, lo.a);
  return c + vec3(0.5, 0.52, 0.5) * glint;
}
vec3 liveSlime(vec3 c) {
  float tar = 1.0 - smoothstep(0.14, 0.26, max(c.r, max(c.g, c.b))); c = mix(c, vec3(0.27, 0.22, 0.21), tar); // (near black: tar, thick and slow, a dull shine on its swells)
  vec2 p = vSeeWorld.xz; float t = uLiveT, e = liveShore();
  vec4 lo = texture2D(tWaves, p / 7.0 + t * 0.006), a = texture2D(tWaves, p / 5.5 + (lo.rg - 0.5) * 0.5 + vec2(0.004, 0.006) * t), b = texture2D(tWaves, LIVE_TURN * p / 2.6 - vec2(0.007, 0.004) * t);
  float skin = smoothstep(0.02, 0.55, a.z), swell = lo.a * 0.6 + a.a * 0.4;
  vec3 dark = c * c * 0.45;
  c = mix(dark, c, 0.25 + 0.75 * smoothstep(0.25, 0.75, swell)) * (0.7 + 0.3 * skin);
  // (Bubbles swelling up through it, each with a catch of light, and gone.)
  vec2 q = p * 1.7, cell = floor(q); float h = fract(sin(dot(cell, vec2(127.1, 311.7))) * 43758.5), life = fract(t * (0.18 + 0.2 * h) + h * 7.0);
  vec2 at = fract(q) - vec2(0.3 + 0.4 * h, 0.3 + 0.4 * fract(h * 17.0)); float R = 0.24 * sqrt(life) * step(0.35, h), d = length(at);
  float ball = smoothstep(R, R - 0.04, d) * step(life, 0.94) * step(0.03, R);
  c = mix(c, mix(dark * 1.4, livePale(c, 0.25), smoothstep(R, 0.0, d)) + smoothstep(0.06, 0.0, length(at - vec2(-0.3, -0.35) * R)) * 0.5, ball);
  c += livePale(c, 0.4) * smoothstep(0.72, 0.95, b.a * 0.6 + b.r * 0.5) * 0.35 * (1.0 - tar) + vec3(0.2, 0.21, 0.25) * smoothstep(0.55, 0.72, a.r * 0.5 + lo.g * 0.5) * tar;
  return mix(c * 0.45 + dark * 0.3, c, smoothstep(0.0, 0.3, e));
}
vec3 liveMelt(float heat, vec3 c) { return mix(vec3(0.13, 0.07, 0.06), mix(c * vec3(0.95, 0.55, 0.45), livePale(c, 0.35) * vec3(1.05, 1.0, 0.75), smoothstep(0.45, 1.0, heat)), smoothstep(0.08, 0.5, heat)); }
vec3 liveLava(vec3 c) {
  vec2 p = vSeeWorld.xz; float t = uLiveT, e = liveShore(), s = clamp(min(vLive.z, vLive.w) / 4.0, 0.3, 1.0); vec3 hot = livePale(c, 0.35) * vec3(1.05, 1.0, 0.75);
  vec3 o = lavaSkin(p, t, s, 1.0 - smoothstep(0.0, 0.35 * s + 0.06, e), c * vec3(1.0, 0.72, 0.6), hot);
  // (A bubble now and then: its skin swells up dark, glowing at the foot, and goes in a flash.)
  vec2 q = p / (2.2 * s), cell = floor(q); float h = fract(sin(dot(cell, vec2(127.1, 311.7))) * 43758.5), life = fract(t * (0.12 + 0.1 * h) + h * 7.0) * 2.5;
  float R = 0.2 * sqrt(min(life, 1.0)) * step(0.4, h), d = length(fract(q) - vec2(0.3 + 0.4 * h, 0.3 + 0.4 * fract(h * 17.0)));
  if (R > 0.02 && life < 1.0) o = mix(o, mix(c * vec3(0.42, 0.2, 0.2), hot, smoothstep(0.45, 1.0, d / R)), smoothstep(R, R - 0.03, d));
  else if (h > 0.4 && life < 1.25) { float k = (life - 1.0) * 4.0; o += hot * exp(-pow((d - 0.18 - 0.22 * k) / 0.05, 2.0)) * (1.0 - k); }
  return o;
}
// Lava or fel on the move: down a slope, along a floor, welling in a crack.
vec3 liveRun(vec3 c, vec3 n) {
  float t = uLiveT; vec3 w = vSeeWorld; bool steep = abs(n.y) < 0.75; vec2 side = normalize(vec2(-n.z, n.x) + 1e-4);
  vec2 q = steep ? vec2(dot(w.xz, side) / 5.0, w.y / 9.0 + t * 0.045) : LIVE_TURN * w.xz / 7.0 + vec2(0.022, 0.012) * t;
  float a = texture2D(tWaves, q).a, b = texture2D(tWaves, q * 2.3 + vec2(0.31, steep ? t * 0.03 : -t * 0.012)).a;
  float heat = 0.5 + 1.5 * (a * 0.55 + b * 0.45 - 0.46) + 0.05 * sin(t * 1.6 + w.x * 0.7 + w.z * 0.5);
  return lavaHeat(clamp(heat, 0.08, 1.05), mix(c, c * c, 0.35), livePale(c, 0.3) * vec3(1.05, 1.0, 0.8));
}
vec3 liveFalls(vec3 c, float what) {
  float thick = what > 0.5 ? 1.0 : 0.0, t = uLiveT * (thick > 0.5 ? 0.22 : 1.0), x = vLive.x, y = vSeeWorld.y;
  float a = texture2D(tWaves, vec2(x / 1.3, y / 5.5 + t * 0.42)).a, b = texture2D(tWaves, vec2(x / 0.55 + 0.3, y / 3.6 + t * 0.6)).a, s = a * 0.55 + b * 0.45;
  if (what > 1.5) return liveMelt(smoothstep(0.32, 0.62, s), c);
  vec3 q = mix(c * c * 0.7, c, smoothstep(0.3, 0.6, s));
  return mix(q, livePale(c, thick > 0.5 ? 0.35 : 0.75), smoothstep(0.52, 0.7, s) * 0.8);
}
// Leaded panes, each a little different, a lamp somewhere behind them, the sky caught on a few.
vec3 livePane(vec3 c, vec3 n, vec3 rd) {
  vec2 h = vLive.zw, p = vLive.xy; vec3 lead = c * c * 0.16 + 0.03;
  if (h.x < 0.01) return lead * 1.6;
  float across = clamp(floor(h.x * 2.0 / 0.3 + 0.5), 2.0, 7.0), pitch = h.x * 2.0 / across; vec2 q = vec2(p.x / pitch, p.y / (pitch * 1.5));
  if (h.y > 1.3 || h.x > 1.1) q = q + vec2(across * 0.5, 0.0); else q = vec2(q.x + q.y, q.x - q.y); // (tall windows square panes, small ones diamonds)
  vec2 id = floor(q), f = abs(fract(q) - 0.5); float wide = max(fwidth(q.x), fwidth(q.y));
  float line = smoothstep(0.5 - 0.07 - wide, 0.5 - 0.02, max(f.x, f.y)), seed = fract(sin(dot(id + vLive.zw, vec2(12.99, 78.23))) * 43758.5);
  float lamp = exp(-dot((p - vec2(0.1, -0.3) * h) / h, (p - vec2(0.1, -0.3) * h) / h) * 1.6), stir = 0.96 + 0.04 * sin(uLiveT * 5.0 + vSeeWorld.x * 3.0) * sin(uLiveT * 3.1);
  vec3 g = mix(c * c * 0.55 + c * 0.3, livePale(c, 0.3) * 1.08, lamp * 0.8 * stir + 0.25) * (0.84 + 0.4 * seed);
  g = mix(g, vec3(0.55, 0.66, 0.78) * (0.45 + 0.5 * dot(c, vec3(0.33))), step(0.78, seed) * (0.3 - 0.2 * lamp) + 0.12 * smoothstep(0.2, 1.0, p.y / h.y));
  g = mix(g, lead, line * 0.8 * (1.0 - smoothstep(0.1, 0.3, wide))); // (too far off to make out, they'd only darken it)
  if (h.x > 0.5) g = mix(g, lead, 1.0 - smoothstep(0.035, 0.05 + wide * pitch, abs(p.x)));
  float in1 = min(h.x - abs(p.x), h.y - abs(p.y)); // (the reveal's shadow, deepest under the head)
  g *= 0.6 + 0.4 * smoothstep(0.0, 0.08, in1); g *= 0.75 + 0.25 * smoothstep(0.0, 0.35, h.y - p.y);
  return g;
}
// (Its walls and, if it has one, its floor, worked out from where the look goes in: h.x less than 0, square sides.)
vec3 livePit(vec3 c, vec3 rd, float bed) {
  bool square = vLive.z < 0.0; vec2 h = abs(vLive.zw), o = vLive.xy / h, d = rd.xz / max(-rd.y, 0.1) / h; // (across, for each metre down)
  float A = max(dot(d, d), 1e-5), B = dot(o, d), C = min(dot(o, o) - 1.0, 0.0), deep = (-B + sqrt(max(B * B - A * C, 0.0))) / A, round = 0.0, edge = 1.0 - length(o);
  if (square) { vec2 way = (1.0 - o * sign(d)) / (abs(d) + 1e-4); deep = min(way.x, way.y); round = way.x < way.y ? vLive.y + rd.z / max(-rd.y, 0.1) * deep : vLive.x + rd.x / max(-rd.y, 0.1) * deep + 3.0; edge = 1.0 - max(abs(o.x), abs(o.y)); }
  else { vec2 at = o + d * deep; round = atan(at.y, at.x) * min(h.x, h.y); }
  bool floored = bed > 0.0 && deep > bed; vec2 foot = vLive.xy + rd.xz / max(-rd.y, 0.1) * bed;
  float g = floored ? texture2D(tRough, foot / 2.6 + 0.2).g : texture2D(tStone, vec2(round / 2.6, deep / 2.2)).r, ledge = floored ? 0.6 : texture2D(tWaves, vec2(round / 9.0, deep / 4.0)).a;
  if (floored) { deep = bed; vec2 q = (h - abs(foot)) ; g *= 0.35 + 0.65 * smoothstep(0.0, 0.5 * min(h.x, h.y), square ? min(q.x, q.y) : (1.0 - length(foot / h)) * min(h.x, h.y)); } // (dark where it meets the walls)
  vec3 r = c * 0.55 * clamp(1.0 + (g - 0.5) * 2.0, 0.3, 1.8) * (0.6 + 0.8 * ledge) * exp(-deep * 0.42);
  if (bed <= 0.0) r += c * c * vec3(0.62, 0.2, 0.55) * smoothstep(2.0, 9.0, deep) * (0.7 + 0.3 * sin(uLiveT * 0.8)) * (0.5 + texture2D(tWaves, (vLive.xy + rd.xz * 6.0) / 7.0 + uLiveT * 0.01).a);
  return r * (0.35 + 0.65 * smoothstep(0.0, 0.12, edge));
}
// The rock (or the hull) a city's cut out of, seen from over it: the grounds' own tiles, great and small (tiles.ts).
vec3 liveBeyond(vec3 c, float what) {
  vec2 p = vSeeWorld.xz;
  if (what > 0.5 && what < 1.5) { // (long plates in rows, each lapped over the next, a light in a seam here and there)
    vec2 q = vec2(p.x / 4.6, p.y / 1.9); float row = floor(q.y); q.x += fract(sin(row * 12.9) * 437.5); vec2 id = floor(q), f = fract(q); float h = fract(sin(dot(id, vec2(127.1, 311.7))) * 43758.5);
    float gap = min(min(f.x, 1.0 - f.x) * 4.6, min(f.y, 1.0 - f.y) * 1.9), wear = texture2D(tWaves, p / 9.0 + h).a;
    vec3 o = c * (0.62 + 0.3 * h) * (0.8 + 0.4 * wear) * (0.72 + 0.4 * f.y); o += c * 0.4 * smoothstep(0.16, 0.08, abs(gap - 0.16)) * step(0.5, f.y); o *= 0.3 + 0.7 * smoothstep(0.02, 0.09, gap);
    float seam = smoothstep(0.1, 0.0, gap) * step(0.93, h), pulse = 0.7 + 0.3 * sin(uLiveT * 1.1 + h * 40.0); selfLit = seam; return mix(o, vec3(0.75, 0.5, 1.0) * pulse, seam);
  }
  vec2 q = LIVE_TURN * p; vec3 big = texture2D(tRough, q / 8.0).rgb, small = texture2D(tRough, p / 4.3 + 0.37).rgb; float lie = texture2D(tWaves, p / 31.0).a;
  vec3 o = c * (0.2 + 0.85 * big.r) * (0.55 + 0.75 * small.r) * (0.5 + 1.0 * smoothstep(0.25, 0.75, lie));
  if (what > 1.5) o = mix(o * 1.15, vec3(0.3, 0.37, 0.2) * (0.25 + 1.3 * small.b) * (0.75 + 0.5 * lie), smoothstep(0.4, 0.62, texture2D(tWaves, p / 17.0).a * 0.8 + big.r * 0.25)); // (turf over the lower of it)
  return o;
}
// Crystal, glass and what's held in it.
vec3 liveCrystal(vec3 c, vec3 n, vec3 rd) {
  float size = vLive.y, much = smoothstep(0.08, 0.6, size), facing = clamp(-dot(n, rd), 0.0, 1.0), t = uLiveT;
  vec3 q = (vSeeWorld + rd * (0.25 + 0.35 * min(size, 2.0))) / clamp(size * 2.6, 0.9, 6.0) + vLive.z * 3.0; // (what's seen lies behind the face: it slides as you go by)
  vec4 a = texture2D(tWaves, vec2(q.x + q.z * 0.6, q.y * 0.8 + q.z * 0.35) + vec2(0.006, -0.018) * t), b = texture2D(tWaves, LIVE_TURN * vec2(q.x - q.z * 0.5, q.y * 0.7) * 1.7 + vec2(-0.01, -0.025) * t);
  float light = 0.5 + 0.5 * dot(n, normalize(vec3(-0.45, 0.75, 0.5))), cloud = a.a * 0.6 + b.a * 0.4, flat_ = 1.0 - smoothstep(0.1, 0.6, length(fwidth(n)) / max(length(fwidth(vSeeWorld)), 1e-5) * size), flaw = (1.0 - smoothstep(0.0, 0.12, a.b)) * much * flat_ * step(vLive.w, 0.2); // (cracks run through what's cut in facets, not through a vat or a mushroom)
  float heart = facing * facing * (0.35 + 0.65 * smoothstep(0.3, 0.68, cloud)), pulse = 0.94 + 0.06 * sin(t * 1.4 + vLive.z * 20.0);
  float k = (0.6 * light * light + 0.1 + 0.42 * heart * much) * mix(0.82, 1.12, vLive.x) * pulse;
  vec3 deep = c * c * 0.62, o = mix(deep, c, smoothstep(0.1, 0.62, k));
  o = mix(o, livePale(c, 0.55), smoothstep(0.66, 1.15, k) * 0.8);
  o += livePale(c, 0.5) * flaw * 0.22 * (0.4 + light);
  o += livePale(c, 0.6) * pow(1.0 - facing, 3.0) * 0.35;
  if (vLive.w > 0.5 && abs(n.y) < 0.6) {
    o = mix(c * c * 0.5, o, 0.35 + 0.65 * smoothstep(0.25, 0.7, cloud * 0.7 + 0.35 * facing)); // (thicker here than there)
    vec2 w = vec2(dot(vSeeWorld.xz, normalize(vec2(-n.z, n.x) + 1e-4)), vSeeWorld.y) * 2.6; float lane = floor(w.x), h = fract(sin(lane * 91.7) * 4375.5);
    w.y -= t * (0.5 + 0.7 * h) + h * 9.0; float g = fract(sin(dot(vec2(lane, floor(w.y)), vec2(27.1, 61.7))) * 4375.85), g2 = fract(g * 57.3), R = 0.05 + 0.17 * g2 * g2; vec2 at = fract(w) - vec2(0.5 + 0.5 * (fract(g * 13.7) - 0.5), 0.5 + 0.4 * (fract(g * 31.1) - 0.5)); float d = length(at);
    o += livePale(c, 0.6) * step(0.62, g) * (smoothstep(R, R - 0.05, d) * 0.22 + smoothstep(0.05, 0.0, abs(d - R + 0.03)) * 0.35 + smoothstep(0.07, 0.0, length(at + vec2(0.3, -0.35) * R)) * 0.4);
  }
  float shine = pow(max(dot(reflect(rd, n), normalize(vec3(-0.3, 0.8, 0.45))), 0.0), 18.0);
  o += vec3(0.55) * shine * much;
  return mix(c * (0.72 + 0.4 * light), o, (0.35 + 0.65 * much) * (vLive.w > 0.3 && vLive.w < 0.6 ? 0.5 : 1.0));
}`;

/** A model's fires as squares that turn to the camera: each corner its fire's foot, how far it goes across and up, and which. */
function flamesOf(fires: number[][]): THREE.BufferGeometry {
  const g = new THREE.BufferGeometry(), P: number[] = [], C: number[] = [], S: number[] = [], T: number[] = [], I: number[] = [], c = new THREE.Color(), ball = new THREE.Box3(), v = new THREE.Vector3();
  const tongue = (x: number, y: number, z: number, r: number, h: number, hex: number) => {
    const sy = h * 1.12 / 1.7, sx = Math.max(r / 0.42, sy * 0.62), base = P.length / 3; c.setHex(hex, THREE.LinearSRGBColorSpace);
    for (const [u, w] of [[-1.6, -1], [1.6, -1], [1.6, 1.6], [-1.6, 1.6]]) { P.push(x, y + 0.5 * sy, z); C.push(u, w); S.push(sx, sy); T.push(c.r, c.g, c.b); }
    I.push(base, base + 1, base + 2, base, base + 2, base + 3);
    const reach = Math.max(sx, sy) * 1.7; ball.expandByPoint(v.set(x - reach, y - reach, z - reach)); ball.expandByPoint(v.set(x + reach, y + reach, z + reach));
  };
  for (const [x, y, z, r, h, hex] of fires) {
    tongue(x, y, z, r / h > 0.62 ? r * 0.7 : r, h, hex);
    if (r / h > 0.62) for (const [a, k] of [[0.5, 0.72], [2.7, 0.62], [4.5, 0.55]]) tongue(x + Math.cos(a) * r * 0.55, y, z + Math.sin(a) * r * 0.55, r * 0.45, h * k, hex); // (a broad fire: several tongues)
  }
  for (const [name, a, w] of [['position', P, 3], ['aCorner', C, 2], ['aSize', S, 2], ['aTone', T, 3], ['aLit', P.flatMap((_, i) => i % 3 ? [] : [0, 0, 0, 0]), 4]] as const) g.setAttribute(name, new THREE.Float32BufferAttribute(a, w));
  g.setIndex(I); g.boundingSphere = ball.getBoundingSphere(new THREE.Sphere());
  return g;
}

/** What of a model is only light, as the flames' material draws it (`aSize` 0: it stands where it is; `aLit`: which way it faces, and what it is: 1 a
 *  beam, 2 a shaft, 3 the pool at a beam's end, 4 a bubble). */
export function lightOf(file: string): THREE.BufferGeometry | null {
  const rows = LIGHT[file]; if (!rows) return null;
  const P: number[] = [], C: number[] = [], T: number[] = [], L: number[] = [], I: number[] = [], c = new THREE.Color();
  const put = (x: number, y: number, z: number, u: number, v: number, nx: number, ny: number, nz: number, is: number) => { P.push(x, y, z); C.push(u, v); T.push(c.r, c.g, c.b); L.push(nx, ny, nz, is); };
  const sheet = (across: number, up: number, at: (u: number, v: number) => void) => { // (a net of corners, joined in squares)
    const from = P.length / 3; for (let j = 0; j <= up; j++) for (let i = 0; i <= across; i++) at(i / across, j / up);
    for (let j = 0; j < up; j++) for (let i = 0; i < across; i++) { const a = from + j * (across + 1) + i, b = a + across + 1; I.push(a, b, a + 1, a + 1, b, b + 1); }
  };
  for (const [what, x, y, z, r, h, hex, top = r] of rows) {
    c.setHex(hex, THREE.LinearSRGBColorSpace);
    if (what === 'bubble') { if (top !== r) c.multiplyScalar(top); sheet(40, 12, (u, v) => { const a = u * Math.PI * 2, e = v * Math.PI / 2, n = new THREE.Vector3(Math.cos(a) * Math.cos(e) / r, Math.sin(e) / h, Math.sin(a) * Math.cos(e) / r).normalize(); put(x + Math.cos(a) * Math.cos(e) * r, y + Math.sin(e) * h, z + Math.sin(a) * Math.cos(e) * r, u, v, n.x, n.y, n.z, 4); }); continue; }
    sheet(28, 1, (u, v) => { const a = u * Math.PI * 2, R = r + (top - r) * v; put(x + Math.cos(a) * R, y + h * v, z + Math.sin(a) * R, u, v, Math.cos(a), 0, Math.sin(a), what === 'beam' ? 1 : 2); });
    for (const [at, R] of what === 'beam' ? [[y + 0.05, r], [y + h - 0.05, top]] : [[y + 0.05, r]]) sheet(28, 1, (u, v) => { const a = u * Math.PI * 2; put(x + Math.cos(a) * R * v * 1.12, at, z + Math.sin(a) * R * v * 1.12, Math.cos(a) * v, Math.sin(a) * v, 0, 1, 0, 3); });
  }
  const g = new THREE.BufferGeometry();
  for (const [name, a, w] of [['position', P, 3], ['aCorner', C, 2], ['aSize', P.flatMap((_, i) => i % 3 ? [] : [0, 0]), 2], ['aTone', T, 3], ['aLit', L, 4]] as const) g.setAttribute(name, new THREE.Float32BufferAttribute(a, w));
  g.setIndex(I); return g;
}

let fire: THREE.ShaderMaterial | null = null;
/** What flames are drawn with (as camp fires are, fires.ts, in their own colour: the hills go in by the includes, terrain.ts). */
export function flameMaterial(): THREE.ShaderMaterial {
  return fire ??= new THREE.ShaderMaterial({
    name: 'flames', uniforms: { uT: U.time }, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    vertexShader: `#include <common>
attribute vec2 aCorner, aSize; attribute vec3 aTone; attribute vec4 aLit; varying vec2 vP; varying vec3 vC, vN, vV; varying float vS, vK;
void main() {
  vP = aCorner; vC = aTone; vec3 transformed = position; float grown = length(modelMatrix[0].xyz), from = modelMatrix[3].x * 0.137 + modelMatrix[3].z * 0.731; vec3 way = aLit.xyz; vK = aLit.w;
#ifdef USE_INSTANCING
  way = mat3(instanceMatrix) * way; grown *= length(instanceMatrix[0].xyz); from += instanceMatrix[3].x * 0.137 + instanceMatrix[3].z * 0.731;
#endif
  vS = fract(from + (aLit.w > 0.5 ? 0.0 : position.x * 0.37 + position.z * 0.53));
  #include <project_vertex>
  vN = mat3(modelViewMatrix) * way; vV = -mvPosition.xyz;
  vec3 up = normalize(vec3(0.0, 1.0, 0.0) + 0.8 * viewMatrix[1].xyz);
  mvPosition.xyz += (vec3(aCorner.x * aSize.x, 0.0, 0.0) + up * aCorner.y * aSize.y) * grown;
  gl_Position = projectionMatrix * mvPosition; if (aLit.w > 0.5) return;
  mvPosition.z += aSize.x * 0.5 * grown; vec4 near = projectionMatrix * mvPosition; gl_Position.z = near.z / near.w * gl_Position.w; // (before the logs and the bowl it stands in)
}`,
    fragmentShader: `uniform float uT; varying vec2 vP; varying vec3 vC, vN, vV; varying float vS, vK;
float fH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float fN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(fH(i), fH(i + vec2(1.0, 0.0)), f.x), mix(fH(i + vec2(0.0, 1.0)), fH(i + vec2(1.0, 1.0)), f.x), f.y); }
// Light alone: threads of it rising round a column and dust in them, the pool it stands in, a bubble's thin bright skin.
vec4 lightOnly() {
  float t = uT + vS * 40.0, face = abs(dot(normalize(vN), normalize(vV))); vec3 pale = mix(vC, vec3(1.0), 0.6);
  if (vK < 2.5) {
    float s = 0.0, y = vP.y; vec2 round_ = vec2(cos(vP.x * 6.2832), sin(vP.x * 6.2832));
    for (int i = 0; i < 3; i++) {
      float n = 11.0 + 8.0 * float(i), q = vP.x * n + float(i) * 0.37, id = mod(floor(q), n), h = fH(vec2(id, float(i) + 3.0)), wide = 0.1 + 0.22 * fH(vec2(id, float(i) + 9.0));
      float run = fN(vec2(id * 7.3, y * 5.0 - t * (0.5 + 0.9 * h)));
      s += (1.0 - smoothstep(0.0, wide, abs(fract(q) - 0.5))) * (0.25 + 0.75 * h) * (0.35 + 0.9 * run) * (0.8 + 0.2 * sin(t * (1.0 + 2.0 * h) + id));
    }
    float mist = fN(round_ * 1.6 + vec2(t * 0.15, y * 4.0 - t * 0.45)), cell = floor(vP.x * 18.0), up = y * 9.0 - t * (0.35 + 0.5 * fH(vec2(cell, 1.0))), g = fH(vec2(cell, floor(up)));
    float mote = step(0.72, g) * smoothstep(0.24, 0.0, length((vec2(fract(vP.x * 18.0), fract(up)) - 0.5) * vec2(1.0, 1.3)));
    float ends = vK < 1.5 ? 1.0 + 0.6 * (smoothstep(0.14, 0.0, y) + smoothstep(0.9, 1.0, y)) : (1.0 - smoothstep(0.35, 1.0, y)) * (1.0 + 0.6 * smoothstep(0.14, 0.0, y));
    float k = (0.06 + 0.13 * mist + 0.36 * s * smoothstep(0.0, 0.35, face) + 0.45 * mote) * ends;
    return vec4(mix(vC, pale, clamp(s * 0.8 + mote, 0.0, 1.0)) * k, k * 0.3);
  }
  if (vK < 3.5) {
    float r = length(vP), a = atan(vP.y, vP.x), swirl = 0.5 + 0.5 * sin(a * 3.0 + r * 9.0 - t * 1.6), k = (0.1 + 0.34 * swirl * fN(vP * 3.0 + t * 0.3) + 0.45 * smoothstep(0.2, 0.0, abs(r - 0.84))) * (1.0 - smoothstep(0.86, 1.0, r));
    return vec4(mix(vC, pale, 0.5) * k, k * 0.35);
  }
  float rim = pow(1.0 - face, 2.6), a = vP.x * 6.2832; vec2 q = vec2(cos(a), sin(a)) * (1.0 - vP.y) * 3.0;
  float film = fN(q * 1.3 + vec2(t * 0.09, -t * 0.06)), glint = smoothstep(0.7, 0.82, fN(vec2(a * 2.2 + film, vP.y * 9.0 - t * 0.05))) * smoothstep(0.1, 0.3, vP.y) * (gl_FrontFacing ? 1.0 : 0.4);
  float foot = smoothstep(0.05, 0.0, vP.y), k = 0.1 + 0.1 * film + 0.75 * rim + 0.2 * glint + 0.35 * foot;
  return vec4(mix(vC, pale, clamp(rim * 0.5 + glint * 0.6, 0.0, 1.0)) * k, min(0.12 + 0.35 * rim + 0.2 * foot, 0.6));
}
void main() {
  if (vK > 0.5) { gl_FragColor = lightOnly(); return; }
  float t = uT + vS * 40.0, flick = 0.86 + 0.14 * sin(t * 9.0) * sin(t * 5.3), d = length(vP) / 1.6; if (d > 1.0) discard;
  vec3 c = vC * pow(1.0 - d, 2.4) * 0.45 * flick; float a = 0.0;
  if (abs(vP.x) < 0.85 && vP.y > -0.72) {
    float h = (vP.y + 0.55) / 1.7; // (0 its root, 1 its tip)
    float x = vP.x + (fN(vec2(vP.y * 2.2 - t * 2.6, vS * 9.0)) - 0.5) * 0.7 * max(h, 0.0);
    float n = fN(vec2(x * 3.6 + vS * 30.0, vP.y * 2.4 - t * 3.4)) * 0.6 + fN(vec2(x * 8.0, vP.y * 5.0 - t * 5.6)) * 0.4;
    float wide = 0.46 * sqrt(max(0.0, 1.0 - h)) * smoothstep(-0.14, 0.07, h), k = (1.0 - abs(x) / max(wide, 0.001)) * 0.9 + (n - 0.5) * 1.5 - h * 0.3;
    float body = smoothstep(0.0, 0.25, k) * step(h, 1.0), hot = smoothstep(0.35, 0.95, k - h * 0.5);
    c = mix(c, vC * vC * 0.85 + vC * smoothstep(0.1, 0.5, k) * 0.45 + mix(vC, vec3(1.0), 0.55) * hot * 0.6, body * 0.92); a = body * 0.92;
    for (int i = 0; i < 2; i++) { float s = fract(t * 0.45 + float(i) * 0.37 + vS), q = (fH(vec2(floor(t * 0.45 + float(i) * 0.37 + vS), float(i))) - 0.5) * (0.5 + s); c += vC * smoothstep(0.045, 0.0, distance(vP, vec2(q + sin(s * 9.0 + float(i)) * 0.08, -0.3 + s * 1.8))) * (1.0 - s) * 1.4; } // (sparks)
  }
  gl_FragColor = vec4(c, a);
}`,
  });
}
