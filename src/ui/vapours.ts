// Steam, smoke and spray off the scenery (Steve, 2026-12-27, after the lava: "Do a review of other similar things in game that may have been missed"): vents and
// geysers steamed in solid white lumps or not at all, waterfalls fell without a splash, big fires and cauldrons gave off nothing. Each is a card or two that faces the
// camera, its billows worked out in the shader, so a kind of model's are one draw however many stand about. Where they rise is told from what surfaces.ts knows of the
// model (its falls, fires and pools), or by hand here.
import * as THREE from 'three';
import { DAYLIGHT } from './light';
import { SURFACES } from './surfaces';
import { U } from './gfx';
import { wavesTex } from './water';

/** 0 rising all the time, 1 a geyser's (wisps, then a gush every so often), 2 spray at the foot of a fall. */
const RISES = 0, GUSHES = 1, SPRAY = 2;
/** Where it comes from (m, the model's own), how wide it spreads each way, how high it goes, its colour, how thick it is, how it goes. */
type Vapour = [x: number, y: number, z: number, wide: number, high: number, colour: number, thick: number, how: number];
const STEAM = 0xdfe6e6, SMOKE = 0x6e665f, WATER = 0xe4f2f4, HEARTH = 0xc4bdb4;

/** Models that had steam in solid lumps: the lumps over this height (m) aren't drawn. */
export const SOLID_STEAM: Record<string, number> = { lm_steam_vent: 0.78, dg_stv_steamvent: 0.6, dg_wc_geyser: 0.66 };
/** By hand: vents, and chimneys. */
const BY_HAND: Record<string, Vapour[]> = {
  lm_steam_vent: [[0, 0.7, 0, 0.9, 3.4, STEAM, 0.95, RISES]], dg_stv_steamvent: [[0, 0.5, 0, 0.9, 3.2, STEAM, 0.95, RISES]],
  dg_mc_vent: [[0, 0.8, 0, 0.8, 2.6, SMOKE, 0.4, RISES]], dg_rfc_vent: [[0, 0.3, 0, 1, 2.4, SMOKE, 0.35, RISES]], dg_osa_vent: [[0, 0.5, 0, 0.8, 2.4, SMOKE, 0.4, RISES]],
  dg_azn_waterfall: [[0, 0, 0.4, 1.7, 2, WATER, 0.6, SPRAY]],
  lm_gnomeregan: [[5.5, 6.0, -6.4, 0.9, 2.8, 0x6cdc38, 0.6, RISES], [-5.5, 6.0, -6.4, 0.9, 2.8, 0x6cdc38, 0.6, RISES]], // (its poisoned air)
  lm_forge: [[0.5, 6.4, -1, 0.9, 3, SMOKE, 0.5, RISES]], lm_if_blacksmith: [[-1.2, 6.1, -0.5, 0.7, 2.6, SMOKE, 0.45, RISES]],
};
// (The kit's houses are modelled small and drawn seven times as big.)
for (const c of ['blue', 'green', 'red', 'yellow']) {
  BY_HAND[`t_blacksmith_${c}`] = [[0.21, 0.96, -0.14, 0.18, 0.72, HEARTH, 0.7, RISES]];
  BY_HAND[`t_home_a_${c}`] = [[0, 0.92, -0.35, 0.14, 0.62, HEARTH, 0.62, RISES]]; BY_HAND[`t_home_b_${c}`] = [[0.14, 1.27, -0.42, 0.14, 0.62, HEARTH, 0.62, RISES]];
}

/** All that comes off a model. */
export function vapoursOf(file: string): Vapour[] {
  const own = BY_HAND[file]; if (own) return own;
  const S = SURFACES[file], out: Vapour[] = []; if (!S) return out;
  const high = [...S.l ?? []].sort((a, b) => b[1] - a[1]);
  if (/geyser/.test(file) && !file.includes('nax') && high[0]) { const [x, y, z, r] = high[0]; return [[x, y - 0.1, z, 0.5 + r * 0.6, 4.2, STEAM, 0.75, GUSHES]]; }
  // (The biggest falls only, those side by side as one.)
  for (const [x, y, z, hx, hy, hz, what] of [...S.s ?? []].sort((a, b) => b[4] * b[3] - a[4] * a[3])) {
    const w = Math.max(hx, hz), foot = y - hy; if (what !== 0 || hy < 0.45 || out.length > 3 || out.some(o => Math.hypot(o[0] - x, o[2] - z) < o[3])) continue;
    out.push([x, foot - 0.1, z + 0.1, w * 1.3 + 0.35 + hy * 0.15, 0.6 + hy * 0.45, WATER, 0.6, SPRAY]);
  }
  for (const [x, y, z, r, h, hex] of [...S.f ?? []].sort((a, b) => b[3] * b[4] - a[3] * a[4]).slice(0, 2)) {
    if (r * h < 0.75 || (hex >> 16) < 200 || (hex & 255) > 140 || /torch|lamp|candle|lantern/.test(file)) continue; // (big ones, and fire's own colour)
    out.push([x, y + h * 0.7, z, 0.35 + r * 0.7, 1.6 + h * 0.9, SMOKE, 0.34, RISES]);
  }
  if (/cauldron|slagpot|brewvat|_vats?$/.test(file)) for (const [x, y, z, r, , what] of high.filter(l => l[1] > 0.4).slice(0, 3)) out.push([x, y, z, r * 0.8, 0.9 + r * 0.9, what === 1 ? 0xb4d890 : what === 2 ? 0xd8a888 : STEAM, 0.4, RISES]);
  return out;
}

const UP = 0.8;
/** Their cards, as one mesh. */
export function vapourCards(list: Vapour[]): THREE.BufferGeometry | null {
  if (!list.length) return null;
  const g = new THREE.BufferGeometry(), P: number[] = [], C: number[] = [], S: number[] = [], T: number[] = [], I: number[] = [], c = new THREE.Color(), ball = new THREE.Box3(), v = new THREE.Vector3();
  for (const [x, y, z, wide, high, colour, thick, how] of list) {
    const base = P.length / 3; c.setHex(colour, THREE.LinearSRGBColorSpace);
    for (const [u, w] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { P.push(x, y, z); C.push(u, w); S.push(wide, high, thick, how); T.push(c.r, c.g, c.b); }
    I.push(base, base + 1, base + 2, base, base + 2, base + 3);
    const reach = wide + high * (1 + UP); ball.expandByPoint(v.set(x - reach, y, z - reach)); ball.expandByPoint(v.set(x + reach, y + reach, z + reach));
  }
  for (const [name, a, w] of [['position', P, 3], ['aCorner', C, 2], ['aRise', S, 4], ['aTone', T, 3]] as const) g.setAttribute(name, new THREE.Float32BufferAttribute(a, w));
  g.setIndex(I); g.boundingBox = ball.clone(); g.boundingSphere = ball.getBoundingSphere(new THREE.Sphere());
  return g;
}

let mat: THREE.ShaderMaterial | null = null;
export function vapourMaterial(): THREE.ShaderMaterial {
  return mat ??= new THREE.ShaderMaterial({
    name: 'vapour', uniforms: { uT: U.time, uDay: DAYLIGHT, tWaves: { value: wavesTex() } }, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    vertexShader: `#include <common>
attribute vec2 aCorner; attribute vec4 aRise; attribute vec3 aTone; varying vec2 vP; varying vec3 vC; varying vec4 vR;
void main() {
  vP = aCorner; vC = aTone; vec3 transformed = position; float grown = length(modelMatrix[0].xyz), from = modelMatrix[3].x * 0.137 + modelMatrix[3].z * 0.731;
#ifdef USE_INSTANCING
  grown *= length(instanceMatrix[0].xyz); from += instanceMatrix[3].x * 0.137 + instanceMatrix[3].z * 0.731;
#endif
  vR = vec4(fract(from + position.x * 0.37 + position.z * 0.53), aRise.y / aRise.x, aRise.z, aRise.w);
  #include <project_vertex>
  vec3 up = normalize(vec3(0.0, 1.0, 0.0) + ${UP} * viewMatrix[1].xyz);
  mvPosition.xyz += (vec3(aCorner.x * aRise.x, 0.0, 0.0) + up * aCorner.y * aRise.y) * grown;
  gl_Position = projectionMatrix * mvPosition;
  mvPosition.z += aRise.x * 0.6 * grown; vec4 near = projectionMatrix * mvPosition; gl_Position.z = near.z / near.w * gl_Position.w; // (before the rim it comes up out of)
}`,
    fragmentShader: `uniform float uT; uniform vec3 uDay; uniform sampler2D tWaves; varying vec2 vP; varying vec3 vC; varying vec4 vR;
void main() {
  float h = vP.y, t = uT + vR.x * 60.0, k = 1.0, top = 1.0, wide, sway; vec2 q = vec2(vP.x, h * vR.y) * 0.12 + vR.x * 7.0;
  if (vR.w > 1.5) { // (spray: thrown up and out from the foot of a fall, falling back)
    q += vec2(sign(vP.x) * -0.05 * t * abs(vP.x), -0.055 * t); wide = 0.95; sway = 0.0; top = 1.0 - 0.55 * vP.x * vP.x;
  } else {
    float go = 0.05;
    if (vR.w > 0.5) { float c = fract(t / 11.0), gush = smoothstep(0.0, 0.05, c) * (1.0 - smoothstep(0.22, 0.42, c)); top = 0.3 + 0.7 * gush; k = 0.45 + 0.75 * gush; go = 0.09; }
    q.y -= go * t; sway = (sin(t * 0.7 + h * 3.0) * 0.1 + 0.16 * h) * h; wide = mix(0.3, 0.8, pow(h / top, 0.7));
  }
  h /= top; if (h > 1.0) discard;
  vec4 a = texture2D(tWaves, q), b = texture2D(tWaves, q * 2.1 + vec2(0.4, -0.03 * t)); float n = a.a * 0.6 + b.a * 0.4;
  float body = 1.0 - smoothstep(0.45, 1.05, abs(vP.x - sway) / wide + (0.5 - n) * 1.3), thin = pow(1.0 - h, 0.65) * smoothstep(0.0, 0.07, h);
  float d = body * thin * smoothstep(0.26, 0.55, n + 0.2 * (1.0 - h)) * min(1.0, vR.z * 1.35) * k; if (d < 0.01) discard;
  vec3 c = vC * uDay * (0.62 + 0.62 * smoothstep(0.3, 0.75, n) - (a.g - 0.5) * 0.5);
  gl_FragColor = vec4(c * min(d, 0.9), min(d, 0.9));
}`,
  });
}
/** Vapours that stand by themselves in the world (the camps' fires): [x, z] each. */
export function smokeAt(fires: { x: number; z: number }[]): THREE.Mesh | null {
  const g = vapourCards(fires.map(f => [f.x, 0.95, f.z, 0.8, 3, SMOKE, 0.34, RISES])); if (!g) return null;
  const m = new THREE.Mesh(g, vapourMaterial()); m.frustumCulled = false; m.renderOrder = 4; return m;
}
