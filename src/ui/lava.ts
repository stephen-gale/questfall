// What comes up out of a zone's lava (Steve, 2026-12-27: "show the occasional bubble etc, make it look hot"): bubbles that swell up through it and burst, throwing
// gobbets that fall back in, now and then a big one; and sparks drifting up off it on the heat. Only round you, where the camera sees. The lava itself is water.ts's.
// Two draws, the bubbles (domes) and all the rest (cards), and none where there's no lava by.
import * as THREE from 'three';
import { CELL } from '../engine/world';
import { GFX, OUT } from './gfx';
import { flashLight } from './light';

/** `bubbles`, `sparks`: how many at once where it's all lava; `every`: how often one is looked for (s); `swell`: how long one takes to come up (s); `big`: how many of
 *  them are big; `r`: their sizes (m); `fall`: gravity on what's thrown (m/s²); `view`: how far off they are, across, and up and down the screen (m). */
const LIFE = { bubbles: 9, sparks: 34, every: 0.28, sparkEvery: 0.07, swell: [1.1, 2.2], big: 0.14, r: [0.45, 0.8], bigR: [1.1, 1.5], fall: 9, view: [13, -26, 11] } as const;
const CARDS = 160;
const DROP = 0, RING = 1, SPARK = 2, GLOW = 3;

interface Bubble { x: number; z: number; r: number; t: number; life: number; seed: number }
interface Card { kind: number; x: number; y: number; z: number; vx: number; vy: number; vz: number; size: number; t: number; life: number; seed: number }

const BLEND = { transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor } as const;
const NOISE = `float bH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float bN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(bH(i), bH(i + vec2(1.0, 0.0)), f.x), mix(bH(i + vec2(0.0, 1.0)), bH(i + vec2(1.0, 1.0)), f.x), f.y); }`;

/** A bubble: a dome of cooling skin, molten round its foot, its skin splitting and brightening as it's about to go. */
const DOME_VERT = `#include <common>
attribute vec4 aBub; varying vec3 vP, vN2; varying float vAge, vSeed;
void main() {
  vAge = aBub.w; vSeed = fract(aBub.x * 0.37 + aBub.y * 0.71); vP = position;
  float rise = sqrt(vAge), quake = 1.0 + 0.05 * sin(vAge * 34.0 + position.x * 3.0 + vSeed * 9.0) * vAge;
  vec3 size = vec3(aBub.z * (0.55 + 0.45 * rise) * quake, aBub.z * 1.15 * rise, aBub.z * (0.55 + 0.45 * rise) * quake);
  vec3 transformed = position * size + vec3(aBub.x, 0.04, aBub.y); vN2 = normalize(position / size);
#include <project_vertex>
}`;
const DOME_FRAG = `uniform vec3 uMelt, uHot; varying vec3 vP, vN2; varying float vAge, vSeed;
${NOISE}
void main() {
  vec2 w = vP.xz + 0.16 * sin(vP.zx * 6.0 + vSeed * 20.0); float n = bN(w * 3.2 + vSeed * 40.0) * 0.6 + bN(w * 7.0 - vSeed * 20.0) * 0.4, thin = vAge * vAge * vAge;
  float foot = 1.0 - smoothstep(0.0, 0.42, vP.y), split = smoothstep(0.1 + 0.1 * thin, 0.0, abs(n - 0.5)) * (0.35 + 0.65 * thin);
  float heat = clamp(foot * foot * 0.8 + split * 0.6 + thin * 0.4 + 0.1, 0.0, 1.0), shade = 0.7 + 0.45 * dot(vN2, normalize(vec3(-0.5, 0.75, -0.4)));
  vec3 c = mix(uMelt * vec3(0.42, 0.3, 0.32) * shade, uMelt * shade, smoothstep(0.12, 0.5, heat)); c = mix(c, uHot, smoothstep(0.55, 0.95, heat));
  c += uHot * 0.55 * pow(max(dot(vN2, normalize(vec3(-0.45, 0.85, -0.2))), 0.0), 22.0); // (a wet gleam on its shoulder)
  gl_FragColor = vec4(c, 1.0);
}`;

/** The cards: gobbets and sparks face the camera; the ring a burst leaves and the glow under it lie on the lava. */
const CARD_VERT = `#include <common>
attribute vec4 aAt, aK; varying vec2 vQ; varying vec4 vK;
void main() {
  vQ = position.xy; vK = aK;
  vec3 right = vec3(viewMatrix[0][0], viewMatrix[1][0], viewMatrix[2][0]), up = vec3(viewMatrix[0][1], viewMatrix[1][1], viewMatrix[2][1]);
  bool flat1 = aK.x > 0.5 && aK.x < 1.5 || aK.x > 2.5;
  vec3 transformed = aAt.xyz + (flat1 ? vec3(position.x, 0.0, -position.y) : right * position.x + up * position.y) * aAt.w;
#include <project_vertex>
}`;
const CARD_FRAG = `uniform vec3 uMelt, uHot; varying vec2 vQ; varying vec4 vK;
${NOISE}
void main() {
  float d = length(vQ), t = vK.y; vec3 c; float a;
  if (d > 1.0) discard;
  if (vK.x < 0.5) { // (a gobbet: white-hot, cooling to red as it flies, a glow round it)
    float body = smoothstep(0.6, 0.45, d + (bN(vQ * 2.0 + vK.z * 30.0) - 0.5) * 0.35), g = pow(1.0 - d, 2.0);
    c = mix(mix(uHot, vec3(1.0), 0.45 * (1.0 - t)), uMelt, smoothstep(0.1, 0.9, t + d * 0.4)) * body + uMelt * g * 0.6; a = body;
  } else if (vK.x < 1.5) { // (where one burst: a ring going out, and the melt it left closing over, cooling from its edge)
    float n = bN(vQ * 4.0 + vK.z * 30.0), e = d + (n - 0.5) * 0.2, at = 0.4 + 0.5 * sqrt(t), open = 0.68 * (1.0 - t * t);
    float line = exp(-pow((e - at) / 0.07, 2.0)) * pow(1.0 - t, 1.5) * smoothstep(1.0, 0.9, d), pool = smoothstep(open, open - 0.1, e) * smoothstep(1.0, 0.8, t);
    c = mix(uMelt * uMelt * 0.6, mix(uMelt, uHot, smoothstep(0.3, 0.9, 1.0 - t * 1.2 + (0.5 - n) * 0.6)), smoothstep(open, open * 0.4, e)) * pool + mix(uMelt, uHot, 0.6 * (1.0 - t)) * line; a = pool;
  } else if (vK.x < 2.5) { // (a spark)
    float g = pow(1.0 - d, 2.5) * smoothstep(0.0, 0.08, t) * (1.0 - t * t) * (0.7 + 0.3 * sin(t * 40.0 + vK.z * 60.0)); c = (mix(uHot, uMelt, t) + 0.35 * smoothstep(0.35, 0.0, d)) * g * 1.4; a = 0.0;
  } else { // (the melt a bubble comes up through, opening as it does, its glow round that)
    float e = d + (bN(vQ * 2.6 + vK.z * 30.0) - 0.5) * 0.3, open = 0.2 + 0.5 * smoothstep(0.0, 0.5, t), g = pow(1.0 - d, 1.5) * smoothstep(0.0, 0.3, t); a = smoothstep(open, open - 0.12, e);
    c = mix(uMelt * g * 0.7, mix(uMelt, uHot, smoothstep(open, open * 0.45, e)), a);
  }
  gl_FragColor = vec4(c, a);
}`;

const raw = (hex: number) => new THREE.Color().setHex(hex, THREE.LinearSRGBColorSpace);
const between = ([a, b]: readonly [number, number]) => a + Math.random() * (b - a);

export class LavaLife {
  private uMelt = { value: raw(0xff5a10) }; private uHot = { value: raw(0xffd060) }; private light = 0xff7a28;
  private cells = new Set<string>();
  private bubbles: Bubble[] = []; private cards: Card[] = [];
  private next = 0; private nextSpark = 0; private n = 0;
  private domes: THREE.Mesh<THREE.InstancedBufferGeometry>; private flats: THREE.Mesh<THREE.InstancedBufferGeometry>;
  private bub: THREE.InstancedBufferAttribute; private at: THREE.InstancedBufferAttribute; private k: THREE.InstancedBufferAttribute;

  /** `tar`: a tar pit's instead, slow, dull and dark, with no sparks or light. */
  constructor(scene: THREE.Scene, private tar = false) {
    const live = (n: number) => new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4).setUsage(THREE.DynamicDrawUsage) as THREE.InstancedBufferAttribute;
    const make = (from: THREE.BufferGeometry, vertexShader: string, fragmentShader: string, more: THREE.ShaderMaterialParameters) => {
      const g = new THREE.InstancedBufferGeometry(); g.setIndex(from.index); g.setAttribute('position', from.getAttribute('position')); g.instanceCount = 0;
      const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: { uMelt: this.uMelt, uHot: this.uHot }, vertexShader, fragmentShader, ...more })); m.frustumCulled = false; m.visible = false; scene.add(m); return m;
    };
    this.domes = make(new THREE.SphereGeometry(1, 18, 7, 0, Math.PI * 2, 0, Math.PI / 2), DOME_VERT, DOME_FRAG, {});
    this.flats = make(new THREE.PlaneGeometry(2, 2), CARD_VERT, CARD_FRAG, { ...BLEND, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 });
    this.flats.renderOrder = 4; // (over the lava, 2)
    this.domes.geometry.setAttribute('aBub', this.bub = live(LIFE.bubbles));
    this.flats.geometry.setAttribute('aAt', this.at = live(CARDS)); this.flats.geometry.setAttribute('aK', this.k = live(CARDS));
  }

  /** Another world: none till it's told of. */
  clear() { this.cells = new Set(); this.bubbles = []; this.cards = []; }
  /** A zone's lava, the cells it's in, and its colours (as the screen shows them). */
  lay(cells: Set<string>, melt: number, hot: number, light: number) { for (const k of cells) this.cells.add(k); this.uMelt.value.copy(raw(melt)); this.uHot.value.copy(raw(hot)); this.light = light; }

  /** Whether all of the ground within `r` m of here is lava. */
  private molten(x: number, z: number, r: number) {
    for (const [i, j] of [[-r, -r], [r, -r], [-r, r], [r, r]]) if (!this.cells.has(`${Math.floor((x + i) / CELL)},${Math.floor((z + j) / CELL)}`)) return false;
    return true;
  }
  /** Somewhere in sight to look for one: as often lava as there's lava about, so a small pool has fewer. */
  private spot(x: number, z: number, r: number) {
    const [across, far, by] = LIFE.view, o = OUT.value, p = { x: x + (Math.random() * 2 - 1) * across * o, z: z + (far + Math.random() * (by - far)) * o };
    return this.molten(p.x, p.z, r) ? p : null;
  }
  private card(c: Card) { if (this.cards.length < CARDS - LIFE.bubbles) this.cards.push(c); }

  private burst(b: Bubble) {
    const big = b.r >= LIFE.bigR[0], still = { vx: 0, vy: 0, vz: 0, t: 0 };
    this.card({ ...still, kind: RING, x: b.x, y: 0.1, z: b.z, size: b.r * 2.6, life: big ? 1.5 : 1.1, seed: b.seed });
    for (let n = this.tar ? 2 : big ? 13 : 4 + Math.floor(Math.random() * 4); n--;) {
      const a = Math.random() * 6.28, out = (0.5 + Math.random()) * (big ? 1.5 : 0.95), vy = (0.65 + Math.random() * 0.6) * (this.tar ? 2.2 : big ? 5.6 : 3.2);
      this.card({ kind: DROP, x: b.x + Math.cos(a) * b.r * 0.4, y: b.r * 0.5, z: b.z + Math.sin(a) * b.r * 0.4, vx: Math.cos(a) * out, vy, vz: Math.sin(a) * out, size: (0.12 + Math.random() * 0.14) * (big ? 1.5 : 1), t: 0, life: 2 * vy / LIFE.fall + 0.05, seed: Math.random() });
    }
    if (!this.tar) flashLight(b.x, b.z, big ? 9 : 5, this.light, big ? 0.7 : 0.4);
  }

  private put(kind: number, x: number, y: number, z: number, size: number, t: number, seed: number) { this.at.setXYZW(this.n, x, y, z, size); this.k.setXYZW(this.n++, kind, t, seed, 0); }

  /** Each frame, round where you are. */
  update(x: number, z: number, dt: number) {
    const on = this.cells.size > 0 && GFX.particles; this.n = 0;
    if (on && dt > 0) {
      if ((this.next -= dt) < 0) {
        this.next = LIFE.every * (this.tar ? 2.5 : 1); const r = between(Math.random() < LIFE.big ? LIFE.bigR : LIFE.r), p = this.bubbles.length < LIFE.bubbles ? this.spot(x, z, r + 0.9) : null;
        if (p && !this.bubbles.some(b => Math.hypot(b.x - p.x, b.z - p.z) < b.r + r + 1.5)) this.bubbles.push({ ...p, r, t: 0, life: between(LIFE.swell) * (r > 1 ? 1.4 : 1) * (this.tar ? 1.6 : 1), seed: Math.random() });
      }
      if (!this.tar && (this.nextSpark -= dt) < 0) {
        this.nextSpark = LIFE.sparkEvery; const p = this.cards.filter(c => c.kind === SPARK).length < LIFE.sparks ? this.spot(x, z, 0.4) : null;
        if (p) this.card({ kind: SPARK, ...p, y: 0.1, vx: 0.25 + Math.random() * 0.4, vy: 0.7 + Math.random() * 1.1, vz: (Math.random() - 0.5) * 0.5, size: 0.07 + Math.random() * 0.08, t: 0, life: 1.8 + Math.random() * 2, seed: Math.random() });
      }
      for (const b of this.bubbles) if ((b.t += dt) >= b.life) this.burst(b);
      this.bubbles = this.bubbles.filter(b => b.t < b.life);
      for (const c of this.cards) {
        c.t += dt; c.x += c.vx * dt; c.y += c.vy * dt; c.z += c.vz * dt;
        if (c.kind === DROP) c.vy -= LIFE.fall * dt; else if (c.kind === SPARK) { c.x += Math.sin(c.t * 3 + c.seed * 40) * 0.5 * dt; c.z += Math.cos(c.t * 2.3 + c.seed * 60) * 0.4 * dt; }
      }
      this.cards = this.cards.filter(c => c.t < c.life && c.y > 0);
    }
    if (on) {
      this.bubbles.forEach((b, i) => { const k = b.t / b.life; this.bub.setXYZW(i, b.x, b.z, b.r, k); this.put(GLOW, b.x, 0.09, b.z, b.r * 2.4, k, b.seed); });
      for (const c of this.cards) this.put(c.kind, c.x, c.y, c.z, c.size, c.t / c.life, c.seed);
    }
    const d = this.domes.geometry, f = this.flats.geometry;
    d.instanceCount = on ? this.bubbles.length : 0; f.instanceCount = this.n; this.domes.visible = d.instanceCount > 0; this.flats.visible = this.n > 0;
    if (this.domes.visible) this.bub.needsUpdate = true;
    if (this.flats.visible) this.at.needsUpdate = this.k.needsUpdate = true;
  }
}
