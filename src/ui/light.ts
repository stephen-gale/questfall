// The light (Steve, 2026-12-23, from the premium-look pictures: "Do all the recommendations"), as Diablo Immortal does
// it: a pool of light goes with you and the rest falls away into a cooler, dimmer, greyer world with drifting mist, the
// ground is broken up by patches where the sun or moon comes through, and lamps, fires and windows glow warm on whatever
// is round them. It's worked out at each corner of each mesh, not each pixel (the ground has one every 2 m), and handed
// to the pixels as one colour to multiply by and one to add, so it costs next to nothing however many lamps there are.
//
// A zone needs nothing set to have it: it's daylight unless its look says how much `night` it has (gfx.ts LOOKS).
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
};
let night = 0;

/** How much night there is (0 day .. 1), and how much brighter than usual it's all lit (for zones whose ground is dark to
 *  start with): a zone's, or between two at a seam. */
export function setNight(n: number, bright = 1) {
  night = n;
  const f = (p: readonly number[]) => p[0] + (p[1] - p[0]) * n, v = (p: readonly number[][], out: THREE.Vector3) => out.set(f([p[0][0], p[1][0]]), f([p[0][1], p[1][1]]), f([p[0][2], p[1][2]]));
  v(LIGHT.amb, L.amb.value).multiplyScalar(bright); v(LIGHT.key, L.key.value).multiplyScalar(bright);
  L.hero.value.z = f(LIGHT.reach); L.hero.value.w = f(LIGHT.patch);
  L.tune.value.set(LIGHT.figure, LIGHT.grey, LIGHT.mist);
}

const VERT = `varying vec4 vLit; varying vec3 vLampGlow;
uniform vec4 uHero; uniform vec3 uAmb; uniform vec3 uKey; uniform vec3 uLightTune; uniform vec3 uLampAt[${LAMPS}]; uniform vec3 uLampCol[${LAMPS}];
float lightHash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float lightNoise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(lightHash(i), lightHash(i + vec2(1.0, 0.0)), f.x), mix(lightHash(i + vec2(0.0, 1.0)), lightHash(i + vec2(1.0, 1.0)), f.x), f.y); }
void lightAt(vec2 p) {
  float pool = 1.0 - smoothstep(uHero.z * 0.35, uHero.z, distance(p, uHero.xy));
  float k = max(pool, smoothstep(0.47, 0.66, lightNoise(p * 0.14 + 3.0) * 0.6 + lightNoise(mat2(0.6, -0.8, 0.8, 0.6) * p * 0.23) * 0.4) * uHero.w);
  float mist = (1.0 - pool) * smoothstep(0.35, 0.8, lightNoise(p * 0.1 + 9.0)) * uLightTune.z;
#ifdef USE_SKINNING
  k += (1.0 - k) * uLightTune.x; mist *= 0.4; vLit.a = 2.0; // (a figure: no grey)
#else
  vLit.a = mix(uLightTune.y, 1.0, k);
#endif
  vLit.rgb = mix(uAmb, uKey, k) * (1.0 - mist);
  vLampGlow = uAmb * vec3(0.55, 0.6, 0.7) * mist;
  for (int i = 0; i < ${LAMPS}; i++) {
    float a = max(0.0, 1.0 - distance(p, uLampAt[i].xy) / uLampAt[i].z); a *= a;
    vLit.rgb += uLampCol[i] * a * 1.5; vLampGlow += uLampCol[i] * a * 0.06;
  }
}`;
/** Put the light into a lit material's shader, over its graded colour (from gfx.ts `effects`). */
export function lightUp(sh: { vertexShader: string; fragmentShader: string; uniforms?: Record<string, THREE.IUniform> }) {
  const u = sh.uniforms;
  if (!u || !sh.vertexShader.includes('#include <project_vertex>') || !sh.fragmentShader.includes('#include <lights_fragment_begin>')) return;
  u.uHero = L.hero; u.uAmb = L.amb; u.uKey = L.key; u.uLightTune = L.tune; u.uLampAt = L.at; u.uLampCol = L.col;
  sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>\n${VERT}`).replace('#include <project_vertex>', `#include <project_vertex>
{ vec4 lightP = vec4(transformed, 1.0);
#ifdef USE_INSTANCING
  lightP = instanceMatrix * lightP;
#endif
  lightAt((modelMatrix * lightP).xz); }`);
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vLit; varying vec3 vLampGlow;')
    .replace('#include <dithering_fragment>', `#include <dithering_fragment>
{ vec3 lc = gl_FragColor.rgb; float ll = dot(lc, vec3(0.3, 0.6, 0.1));
  lc = mix(vec3(ll), lc, min(vLit.a, 1.0)) * vLit.rgb + vLampGlow;
  if (vLit.a > 1.5) { float lm = max(lc.r, max(lc.g, lc.b)); if (lm > 0.7) lc *= (0.7 + 0.28 * (1.0 - exp((0.7 - lm) / 0.28))) / lm; } // (figures ease off short of white)
  gl_FragColor.rgb = lc; }`);
}

// ---- lamps ----

/** A lamp standing in the world: where, how far it reaches (m), its colour, and what kind (a fire burns by day too and
 *  flickers; a window shows only at night). */
export interface Lamp { x: number; z: number; r: number; colour: number; kind: 'fire' | 'window' }
const lamp = (r: number, colour: number, kind: Lamp['kind'] = 'fire') => ({ r, colour, kind });
const WARM = 0xffa04c;
const KINDS: Record<string, { r: number; colour: number; kind: Lamp['kind'] }> = {
  torch: lamp(6, WARM), lm_firepit: lamp(8, 0xff9038), lm_fire_plume: lamp(8, 0xff7020), lm_totem_circle: lamp(7, 0xff9038), hw_lantern: lamp(4.5, WARM), mk_lantern: lamp(5, WARM), hw_post_lantern: lamp(6, WARM),
  gy_lamp: lamp(6, 0x70ffb0), hw_skull_candle: lamp(4, WARM), hw_candles: lamp(4, WARM), hw_candle_melted: lamp(4, WARM), mk_candles: lamp(4, WARM), sw_mush_4: lamp(4.5, 0x60ffb0),
};
/** The lamp a piece of scenery gives, if it gives one: lights and fires, and the windows of the buildings people live in. */
export function lampOf(p: { kind: string; x: number; z: number; rot: number; scale: number }, zone: string): Lamp | null {
  const k = KINDS[p.kind];
  if (k) return { x: p.x, z: p.z, ...k, ...(zone === 'haunted' && p.kind === 'hw_post_lantern' ? { colour: 0xb8a0ff } : {}) }; // (the haunted woods' lanterns burn violet)
  if (/^t_(home|tavern|church|market|blacksmith|barracks|hall|sanctum|lodge)/.test(p.kind)) return { x: p.x + Math.sin(p.rot) * 3, z: p.z + Math.cos(p.rot) * 3, ...lamp(6.5, WARM, 'window') };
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
  for (let i = 0; i < STANDING; i++) {
    const n = near[i];
    if (!n) { L.col.value[i].set(0, 0, 0); continue; }
    const flicker = n.l.kind === 'fire' ? 0.92 + 0.08 * Math.sin(time * 9 + n.l.x) * Math.sin(time * 5.3 + n.l.z) : 1;
    const on = n.l.kind === 'fire' ? LIGHT.day + (1 - LIGHT.day) * night : 0.8 * night;
    c.setHex(n.l.colour, THREE.LinearSRGBColorSpace).multiplyScalar(Math.min(1, (end - n.d) / 5) * flicker * on);
    L.at.value[i].set(n.l.x, n.l.z, n.l.r); L.col.value[i].set(c.r, c.g, c.b);
  }
  for (const f of flashes) f.life -= dt;
  for (let k = flashes.length; k--;) if (flashes[k].life <= 0) flashes.splice(k, 1);
  const bright = 0.5 + 0.5 * night;
  for (let i = 0; i < FLASHES; i++) {
    const at = L.at.value[STANDING + i], col = L.col.value[STANDING + i], f = flashes[flashes.length - 1 - i], m = moving[i - flashes.length];
    if (f) { const k = f.life / f.max; at.set(f.x, f.z, f.r); c.copy(f.colour).multiplyScalar(k * bright); col.set(c.r, c.g, c.b); }
    else if (m) { at.set(m.x, m.z, m.r); c.setHex(m.colour, THREE.LinearSRGBColorSpace).multiplyScalar(0.8 * bright); col.set(c.r, c.g, c.b); }
    else col.set(0, 0, 0);
  }
}
setNight(0);
