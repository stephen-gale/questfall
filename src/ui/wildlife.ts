// Small life with nothing to do with the fighting (Steve, 2026-12-27: "Feel free to expand your work to anything else that will make the game feel more alive"): birds pecking
// about that take off as you come near and land again further on, a flight of them crossing now and then, butterflies over the grass and fish jumping. Only for the eye: nothing
// here can be hit, or gets in the way. Made round you, as the camera sees it, and never in a dungeon. A draw each for the birds, their shadows, the butterflies and the fish, and only while there are any.
import * as THREE from 'three';
import { isRift, type ZoneId } from '../engine/maps';
import type { Vec } from '../engine/types';
import { collide, sceneKind, standable, zone, zoneKind, type DungeonKind } from '../engine/world';
import { BLOB_MAT, GFX, OUT, U, effects } from './gfx';
import type { Ripples } from './ripples';
import { inTar, wetAt } from './terrain';

/** `flocks`: how many about at once, `every`: how often one is looked for (s), `shy`: how near you come before they're off (m; more, mounted), `alarm`: how near a mob does; `away`: how fast they
 *  go and climb (m/s), and how high; `cross`: how often a flight goes over (s); `flies`: butterflies at once; `leap`: how often a fish is looked for (s: only where there's water does one jump). */
const LIFE = { flocks: 2, every: 2.5, shy: 5.5, ridden: 8.5, alarm: 2.6, away: 7.5, climb: 3.4, high: 7, cross: [40, 90], flies: 7, leap: 0.7, view: [13, -26, 11] } as const;
const MOST = 24;

/** A kind of bird: its back, wings, breast and beak, how long it is (m), how many keep together. */
interface Bird { back: number; wing: number; breast: number; beak: number; size: number; n: [number, number] }
const bird = (back: number, wing: number, breast: number, beak: number, size: number, n: [number, number]): Bird => ({ back, wing, breast, beak, size, n });
const SPARROW = bird(0x8a5a34, 0x5c3c26, 0xe0ccaa, 0x4a3a2c, 0.46, [4, 7]), ROBIN = bird(0x7a6248, 0x5c4a38, 0xe0662c, 0x40342a, 0.46, [2, 4]), BLUE = bird(0x3f78c4, 0x2a4f92, 0xf0dcc0, 0x3a3630, 0.48, [3, 5]);
const CROW = bird(0x2c2c36, 0x1e1e28, 0x34343e, 0x55504a, 0.66, [3, 6]), GULL = bird(0xf2f2ee, 0x9caab6, 0xffffff, 0xf0a828, 0.72, [3, 6]), PIGEON = bird(0x8a94a4, 0x6a7484, 0xa8a4b4, 0xc89a80, 0.52, [5, 9]);
const PARROT = bird(0xd83a2a, 0x2a62c8, 0xf0b428, 0x38342e, 0.62, [2, 4]), SNOW = bird(0xf4f4f6, 0x5a5650, 0xffffff, 0xd8a040, 0.46, [4, 8]), SAND = bird(0xb8946a, 0x7c5c40, 0xe8d8b8, 0x54402c, 0.48, [3, 6]);
/** Which live where, by a zone's look; none where nothing would. */
const BIRDS: Partial<Record<DungeonKind, Bird[]>> = {
  plains: [SPARROW, ROBIN, BLUE], forest: [SPARROW, ROBIN], hinterlands: [SPARROW, BLUE], barrens: [SAND, CROW], canyons: [SAND, CROW], desert: [SAND], snow: [SNOW], cove: [GULL], jungle: [PARROT], crater: [PARROT],
  moonwood: [BLUE], swamp: [CROW], haunted: [CROW], plague: [CROW], felwood: [CROW],
};
/** By a place's own name where it isn't as its look has it: farm country's crows, the cities' pigeons, and where it's roofed, dead or burning, none. */
const PLACE: Record<string, Bird[]> = {
  westfall: [CROW, SPARROW], searinggorge: [], blastedlands: [], shadowmoon: [], netherstorm: [], enclave: [CROW], icecrown: [],
  town: [PIGEON], kingsreach: [PIGEON], orgrimar: [SAND, CROW], dalaran: [PIGEON], shattrath: [PIGEON], thunderbluff: [SAND], darnassus: [BLUE], silvermoon: [ROBIN], ironforge: [], undercity: [], exodar: [],
};
/** Butterflies' colours, where there's grass and flowers; the moonlit woods' are pale. */
const FLIES: Partial<Record<DungeonKind, number[]>> = {
  plains: [0xffffff, 0xf8d040, 0xf08030, 0x70b0f0], forest: [0xf8d040, 0xf08030, 0xffffff], hinterlands: [0xffffff, 0xf8d040], jungle: [0x40a0ff, 0xf05070, 0xf8d040], crater: [0x40c0ff, 0xf8a030], moonwood: [0xc0d0ff, 0xe0b0ff], cove: [0xffffff, 0xf8d040],
};
const NO_FISH = new Set<DungeonKind>(['plague', 'felwood', 'peaks']);

const between = ([a, b]: readonly [number, number]) => a + Math.random() * (b - a), oneOf = <T,>(a: readonly T[]) => a[Math.floor(Math.random() * a.length)];
const flat = (d: number) => Math.atan2(Math.sin(d), Math.cos(d));

const SIT = 0, OFF = 1, COME = 2, OVER = 3;
interface One { x: number; y: number; z: number; way: number; how: number; t: number; wait: number; peck: number; hop: number; seed: number; to: Vec; open: number }
interface Flock { kind: Bird; x: number; z: number; birds: One[] }
interface Fly { x: number; z: number; way: number; colour: number; seed: number; t: number; life: number }
interface Fish { x: number; z: number; way: number; t: number; far: number; high: number; size: number; again: number }

/** What the shader makes of each corner: 0 back, 1 breast, 2 beak and legs, 3 wing, 4 eye. */
class Shape {
  p: number[] = []; fold: number[] = []; part: number[] = []; i: number[] = [];
  v(x: number, y: number, z: number, part: number, fx = x, fy = y, fz = z, reach = 0) { this.p.push(x, y, z); this.fold.push(fx, fy, fz); this.part.push(part, reach); return this.p.length / 3 - 1; }
  /** Rings along Z, each `n` corners round: [z, y, half its width, half its height]; `part` by ring and corner. */
  loft(rings: [number, number, number, number][], n: number, part: (r: number, up: number) => number) {
    const base = this.p.length / 3;
    rings.forEach(([z, y, w, h], r) => { for (let k = 0; k < n; k++) { const a = k / n * Math.PI * 2, up = Math.cos(a); this.v(Math.sin(a) * w, y + up * h, z, part(r, up)); } });
    for (let r = 0; r + 1 < rings.length; r++) for (let k = 0; k < n; k++) { const a = base + r * n + k, b = base + r * n + (k + 1) % n; this.i.push(a, b, a + n, b, b + n, a + n); }
  }
  done() {
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('aFold', new THREE.Float32BufferAttribute(this.fold, 3)); g.setAttribute('aPart', new THREE.Float32BufferAttribute(this.part, 2));
    g.setIndex(this.i); g.computeVertexNormals(); return g;
  }
}
/** A bird a metre long, facing +Z, its feet at y 0: round-breasted, its wings laid along its flanks (`aFold`) or spread (`position`), three joints to a wing. */
function birdShape() {
  const s = new Shape();
  s.loft([[-0.3, 0.3, 0.02, 0.02], [-0.24, 0.29, 0.1, 0.08], [-0.08, 0.27, 0.17, 0.16], [0.1, 0.29, 0.18, 0.18], [0.22, 0.37, 0.14, 0.15], [0.3, 0.47, 0.125, 0.125], [0.38, 0.49, 0.1, 0.1], [0.43, 0.48, 0.03, 0.03]], 8, (r, up) => up < (r > 4 ? -0.55 : -0.05) ? 1 : 0);
  s.loft([[0.4, 0.48, 0.045, 0.04], [0.53, 0.45, 0.004, 0.004]], 4, () => 2);
  for (const x of [-1, 1]) { const e = [s.v(x * 0.112, 0.53, 0.35, 4), s.v(x * 0.118, 0.5, 0.385, 4), s.v(x * 0.124, 0.5, 0.33, 4)]; s.i.push(e[0], e[1], e[2]); }
  { const a = s.v(-0.05, 0.3, -0.24, 3), b = s.v(0.05, 0.3, -0.24, 3), c = s.v(-0.12, 0.29, -0.56, 3, -0.05, 0.27, -0.56), d = s.v(0.12, 0.29, -0.56, 3, 0.05, 0.27, -0.56), m = s.v(0, 0.3, -0.52, 3, 0, 0.29, -0.6); s.i.push(a, b, m, a, m, c, b, d, m); }
  for (const x of [-1, 1]) { // (the wing: from the shoulder out, its front edge and its back; folded, all along the flank)
    const S = [[0.13, 0.2, -0.12, 0], [0.42, 0.24, -0.16, 0.3], [0.72, 0.12, -0.18, 0.62], [0.98, -0.12, -0.2, 0.9]] as const, at: number[] = [];
    S.forEach(([out, front, back, reach], k) => { const f = k / 3;
      at.push(s.v(x * out, 0.38, front, 3, x * (0.175 - 0.07 * f), 0.4 - 0.05 * f, 0.18 - 0.5 * f, reach), s.v(x * out, 0.375, back, 3, x * (0.19 - 0.09 * f), 0.24 + 0.05 * f, 0.02 - 0.42 * f, reach)); });
    for (let k = 0; k < 3; k++) { const a = at[k * 2], b = at[k * 2 + 1], c = at[k * 2 + 2], d = at[k * 2 + 3]; s.i.push(a, c, b, b, c, d); }
  }
  for (const x of [-0.06, 0.06]) { const a = s.v(x - 0.012, 0.14, 0, 2), b = s.v(x + 0.012, 0.14, 0, 2), c = s.v(x + 0.02, 0, 0.06, 2), d = s.v(x - 0.02, 0, 0.06, 2); s.i.push(a, b, c, a, c, d); }
  return s.done();
}
/** A butterfly a metre across, lying open on the air: a fore and a hind wing each side of a thin dark body. */
function flyShape() {
  const s = new Shape();
  for (const x of [-1, 1]) for (const [px, pz, rx, rz, tilt] of [[0.27, 0.13, 0.25, 0.19, 0.5], [0.19, -0.15, 0.17, 0.16, -0.5]]) {
    const mid = s.v(x * px, 0, pz, 0, x * px, 0, pz, px), n = 9, ring: number[] = [];
    for (let k = 0; k < n; k++) { const a = k / n * 6.283, u = Math.cos(a) * rx, w = Math.sin(a) * rz, X = Math.max(0.015, px + u * Math.cos(tilt) - w * Math.sin(tilt)), Z = pz + u * Math.sin(tilt) + w * Math.cos(tilt); ring.push(s.v(x * X, 0, Z, X > px + rx * 0.35 ? 3 : 0, x * X, 0, Z, X)); }
    for (let k = 0; k < n; k++) s.i.push(mid, ring[k], ring[(k + 1) % n]);
  }
  s.loft([[-0.24, 0, 0.01, 0.01], [0, 0.01, 0.035, 0.035], [0.2, 0.01, 0.03, 0.03], [0.26, 0.01, 0.005, 0.005]], 5, () => 4);
  return s.done();
}
/** A fish a metre long, nose to +Z: deep-bodied, pale beneath, a forked tail (its `reach` how much the tail beats) and a back fin. */
function fishShape() {
  const s = new Shape();
  s.loft([[-0.34, 0, 0.02, 0.04], [-0.2, 0, 0.06, 0.1], [0.04, 0, 0.1, 0.18], [0.26, 0, 0.09, 0.15], [0.42, -0.01, 0.05, 0.08], [0.5, -0.02, 0.01, 0.015]], 8, (_, up) => up < -0.2 ? 1 : 0);
  const a = s.v(0, 0.03, -0.32, 3), b = s.v(0, -0.03, -0.32, 3), c = s.v(0, 0.2, -0.56, 3), d = s.v(0, -0.2, -0.56, 3), m = s.v(0, 0, -0.45, 3); s.i.push(a, c, m, a, m, b, b, m, d);
  const e = s.v(0, 0.15, 0.16, 3), f = s.v(0, 0.29, -0.06, 3), g = s.v(0, 0.12, -0.16, 3); s.i.push(e, f, g);
  for (const x of [-1, 1]) { const k = [s.v(x * 0.072, 0.05, 0.37, 4), s.v(x * 0.08, 0.02, 0.34, 4), s.v(x * 0.066, 0.02, 0.4, 4)]; s.i.push(k[0], k[1], k[2]); }
  return s.done();
}

/** One kind of them, all in a draw: `aHow` is how far its wings are open, how high they're raised (rad), and how much its tail beats; `aWing`, `aBreast`, `aBeak` its colours besides its back's. */
class Many {
  readonly mesh: THREE.InstancedMesh; n = 0;
  private how: THREE.InstancedBufferAttribute; private tones: THREE.InstancedBufferAttribute[]; private c = new THREE.Color();
  constructor(scene: THREE.Scene, g: THREE.BufferGeometry, private most: number, glow = 0) {
    const live = (k: number) => new THREE.InstancedBufferAttribute(new Float32Array(most * k), k).setUsage(THREE.DynamicDrawUsage) as THREE.InstancedBufferAttribute;
    g.setAttribute('aHow', this.how = live(3)); this.tones = ['aWing', 'aBreast', 'aBeak'].map(n => { const a = live(3); g.setAttribute(n, a); return a; });
    const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide, emissive: 0xffffff, emissiveIntensity: glow });
    m.onBeforeCompile = (sh, r) => {
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 aFold, aHow, aWing, aBreast, aBeak; attribute vec2 aPart; varying vec3 vTone;')
        .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
  if (aPart.y > 0.0) objectNormal = normalize(mix(vec3(sign(position.x), 0.5, 0.0), vec3(-sin(aHow.y) * sign(position.x), cos(aHow.y), 0.0), aHow.x));`)
        .replace('#include <begin_vertex>', `vec3 transformed = mix(aFold, position, aHow.x);
  if (aPart.y > 0.0) { float a = aHow.y * aHow.x * (0.75 + 0.5 * aPart.y), q = abs(transformed.x); transformed.x = sign(transformed.x) * q * mix(1.0, cos(a), aHow.x); transformed.y += q * sin(a); }
  transformed.x += aHow.z * smoothstep(0.1, -0.5, position.z) * 0.22;
  vTone = aPart.x < 0.5 ? instanceColor : aPart.x < 1.5 ? aBreast : aPart.x < 2.5 ? aBeak : aPart.x < 3.5 ? aWing : vec3(0.012);`);
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vTone;').replace('#include <color_fragment>', 'diffuseColor.rgb = vTone;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n  totalEmissiveRadiance *= vTone;');
      effects(sh); THREE.Material.prototype.onBeforeCompile.call(m, sh, r); // (the hills: terrain.ts)
    };
    m.customProgramCacheKey = () => THREE.Material.prototype.customProgramCacheKey.call(m) + 'wildlife';
    this.mesh = new THREE.InstancedMesh(g, m, most); this.mesh.instanceColor = live(3); this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; scene.add(this.mesh);
  }
  put(at: THREE.Matrix4, open: number, raised: number, beat: number, tones: readonly [number, number, number, number]) {
    if (this.n >= this.most) return;
    this.mesh.setMatrixAt(this.n, at); this.how.setXYZ(this.n, open, raised, beat); this.mesh.setColorAt(this.n, this.c.setHex(tones[0]));
    this.tones.forEach((a, i) => { this.c.setHex(tones[i + 1]); a.setXYZ(this.n, this.c.r, this.c.g, this.c.b); }); this.n++;
  }
  done() {
    this.mesh.count = this.n; this.mesh.visible = this.n > 0; if (!this.n) return;
    this.mesh.instanceMatrix.needsUpdate = this.mesh.instanceColor!.needsUpdate = this.how.needsUpdate = true; for (const a of this.tones) a.needsUpdate = true; this.n = 0;
  }
}

export class Wildlife {
  private birds: Many; private flies: Many; private fish: Many; private shade: THREE.InstancedMesh; private shades = 0;
  private flocks: Flock[] = []; private fluttering: Fly[] = []; private leaping: Fish[] = [];
  private next = 0; private nextOver = 12; private nextLeap = 1; private nextLook = 0;
  private seed = -1; private kinds: Bird[] = []; private colours: number[] = []; private swims = false;
  private m = new THREE.Matrix4(); private p = new THREE.Vector3(); private q = new THREE.Quaternion(); private e = new THREE.Euler(0, 0, 0, 'YXZ'); private s = new THREE.Vector3();

  constructor(scene: THREE.Scene, private ripples: Ripples) {
    this.birds = new Many(scene, birdShape(), MOST, 0.12); this.flies = new Many(scene, flyShape(), LIFE.flies, 0.3); this.fish = new Many(scene, fishShape(), 4, 0.1);
    this.shade = new THREE.InstancedMesh(new THREE.CircleGeometry(1, 12).rotateX(-Math.PI / 2), BLOB_MAT, MOST); this.shade.renderOrder = 2; this.shade.frustumCulled = false; this.shade.visible = false; scene.add(this.shade);
  }

  /** Another world, or another place in it: what lives there. */
  private settle(seed: number, look: DungeonKind) {
    this.seed = seed; this.flocks = []; this.fluttering = []; this.leaping = []; this.next = 0; this.nextOver = 12;
    const k = zoneKind(seed), wild = !isRift(k as ZoneId), own = PLACE[sceneKind(seed)] ?? PLACE[k];
    this.kinds = wild ? own ?? BIRDS[look] ?? [] : []; this.colours = wild && k !== 'town' && !(own && !own.length) ? FLIES[look] ?? [] : []; this.swims = wild && !NO_FISH.has(look) && !(own && !own.length);
  }

  /** Whether a small thing can stand at a point: open ground, dry, and clear of whatever stands there. */
  private clear(x: number, z: number) {
    const at = { x, z }; if (wetAt(x, z) > 0 || !standable(zone(this.seed), at)) return false;
    collide(this.seed, at, 0.5); return Math.hypot(at.x - x, at.z - z) < 0.01;
  }
  private seen(x: number, z: number, px: number, pz: number, more = 0) { const [across, far, by] = LIFE.view.map(m => m * OUT.value); return Math.abs(x - px) < across + more && z - pz > far - more && z - pz < by + more; }

  /** A flock somewhere about: settled already if it's out of your sight, else coming in to land. */
  private gather(px: number, pz: number) {
    const a = Math.random() * 6.28, d = (11 + Math.random() * 17) * OUT.value, x = px + Math.cos(a) * d, z = pz + Math.sin(a) * d; if (!this.clear(x, z) || this.flocks.some(f => Math.hypot(f.x - x, f.z - z) < 12)) return;
    const kind = oneOf(this.kinds), n = Math.round(between(kind.n)), birds: One[] = [], here = this.seen(x, z, px, pz, 1.5), from = Math.random() * 6.28;
    for (let k = 0; k < n * 3 && birds.length < n; k++) {
      const b = Math.random() * 6.28, r = Math.sqrt(Math.random()) * (0.8 + n * 0.28), to = { x: x + Math.cos(b) * r, z: z + Math.sin(b) * r };
      if (!this.clear(to.x, to.z) || birds.some(o => Math.hypot(o.to.x - to.x, o.to.z - to.z) < kind.size * 1.1)) continue;
      const one: One = { ...to, y: 0, way: Math.random() * 6.28, how: SIT, t: 0, wait: Math.random() * 3, peck: 0, hop: 0, seed: Math.random(), to, open: 0 };
      if (here) { const far = 26 * OUT.value + Math.random() * 5; Object.assign(one, { how: COME, x: to.x + Math.cos(from) * far, z: to.z + Math.sin(from) * far, y: LIFE.high, open: 1 }); }
      birds.push(one);
    }
    if (birds.length) this.flocks.push({ kind, x, z, birds });
  }
  /** A flight going over, in a loose arrowhead. */
  private pass(px: number, pz: number) {
    const kind = oneOf(this.kinds), way = Math.random() * 6.28, dx = Math.sin(way), dz = Math.cos(way), n = 3 + Math.floor(Math.random() * 4), off = (Math.random() - 0.5) * 10, birds: One[] = [];
    for (let k = 0; k < n; k++) {
      const back = 34 * OUT.value + Math.ceil(k / 2) * 1.5 + Math.random() * 0.5, side = off + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 1.3, x = px - dx * back + dz * side, z = pz - 7 - dz * back - dx * side;
      birds.push({ x, z, y: LIFE.high + Math.random() * 0.6, way, how: OVER, t: 0, wait: 0, peck: 0, hop: 0, seed: Math.random(), to: { x, z }, open: 1 });
    }
    this.flocks.push({ kind, x: 1e6, z: 1e6, birds });
  }
  /** Something came near: they're off, the nearest first, away from it. */
  private scare(f: Flock, x: number, z: number) {
    for (const b of f.birds) if (b.how === SIT || b.how === COME) {
      const d = Math.hypot(b.x - x, b.z - z), was = b.how; b.how = OFF; b.t = was === COME ? 0 : -(Math.max(0, d - 3) * 0.07 + Math.random() * 0.22); b.to = { x: 0, z: Math.atan2(b.x - x, b.z - z) + (Math.random() - 0.5) * 1.1 };
    }
    f.x = f.z = 1e6;
  }

  private fly(b: One, dt: number, seed: number) {
    b.t += dt;
    if (b.how === SIT) {
      if ((b.wait -= dt) < 0) { // (a few pecks, a hop and a turn, or a look round)
        const r = Math.random(); b.wait = 0.5 + Math.random() * 2.2;
        if (r < 0.55) b.peck = 0.9; else if (r < 0.85) { const way = b.way + (Math.random() - 0.5) * 2, x = b.x + Math.sin(way) * 0.35, z = b.z + Math.cos(way) * 0.35; b.way = way; if (Math.hypot(x - b.to.x, z - b.to.z) < 1 && this.clear(x, z)) b.hop = 0.24; }
        else b.way += (Math.random() - 0.5) * 2.4;
      }
      b.peck = Math.max(0, b.peck - dt);
      if (b.hop > 0) { b.hop = Math.max(0, b.hop - dt); b.x += Math.sin(b.way) * 1.45 * dt; b.z += Math.cos(b.way) * 1.45 * dt; b.y = Math.sin(b.hop / 0.24 * Math.PI) * 0.12; } else b.y = 0;
      b.open = Math.max(0, b.open - dt * 5); return;
    }
    if (b.how === OFF) {
      if (b.t < 0) return; b.peck = 0; b.open = Math.min(1, b.open + dt * 9); b.way += flat(b.to.z - b.way) * Math.min(1, dt * 7);
      const v = LIFE.away * Math.min(1, 0.25 + b.t * 1.1); b.x += Math.sin(b.way) * v * dt; b.z += Math.cos(b.way) * v * dt; b.y = Math.min(LIFE.high + seed, b.y + LIFE.climb * dt * (1.25 - 0.5 * Math.min(1, b.t))); return;
    }
    if (b.how === OVER) { b.x += Math.sin(b.way) * 6.5 * dt; b.z += Math.cos(b.way) * 6.5 * dt; return; }
    const dx = b.to.x - b.x, dz = b.to.z - b.z, d = Math.hypot(dx, dz), v = Math.min(LIFE.away, 1.4 + d * 0.8);
    if (d < 0.12) { b.how = SIT; b.y = 0; b.wait = 0.3 + Math.random(); b.x = b.to.x; b.z = b.to.z; return; }
    b.way = Math.atan2(dx, dz); const go = Math.min(d, v * dt); b.x += dx / d * go; b.z += dz / d * go; b.y = LIFE.high * Math.pow(Math.min(1, d / 24), 1.25);
  }

  /** Each frame, round where you are; `near`: the mobs about. */
  update(seed: number, look: DungeonKind, px: number, pz: number, ridden: boolean, near: () => Vec[], dt: number) {
    if (seed !== this.seed) this.settle(seed, look);
    const on = GFX.particles, T = U.time.value;
    if (!on) { this.flocks = []; this.fluttering = []; this.leaping = []; }
    else if (dt > 0) {
      if ((this.next -= dt) < 0 && this.kinds.length) { this.next = this.flocks.length ? LIFE.every : 0.3; if (this.flocks.filter(f => f.x < 1e5).length < LIFE.flocks) this.gather(px, pz); }
      if ((this.nextOver -= dt) < 0) { this.nextOver = between(LIFE.cross); if (this.kinds.length) this.pass(px, pz); }
      if ((this.nextLook -= dt) < 0) {
        this.nextLook = 0.12; const shy = ridden ? LIFE.ridden : LIFE.shy, mobs = this.flocks.length ? near() : [];
        for (const f of this.flocks) if (f.x < 1e5) {
          if (f.birds.some(b => Math.hypot(b.x - px, b.z - pz) < shy)) { this.scare(f, px, pz); continue; }
          const m = mobs.find(m => Math.hypot(m.x - f.x, m.z - f.z) < 8 && f.birds.some(b => b.how === SIT && Math.hypot(b.x - m.x, b.z - m.z) < LIFE.alarm)); if (m) this.scare(f, m.x, m.z);
        }
      }
      for (const f of this.flocks) { for (const b of f.birds) this.fly(b, dt, b.seed); f.birds = f.birds.filter(b => Math.hypot(b.x - px, b.z - pz) < 46 * OUT.value && !(b.how === OFF && b.t > 1.5 && !this.seen(b.x, b.z, px, pz, 7))); }
      this.flocks = this.flocks.filter(f => f.birds.length);
      // Butterflies: wherever you go, dancing about over the grass.
      if (this.colours.length && this.fluttering.length < LIFE.flies && Math.random() < dt * 1.2) {
        const x = px + (Math.random() * 2 - 1) * 14 * OUT.value, z = pz + (Math.random() * 34 - 24) * OUT.value; if (Math.hypot(x - px, z - pz) > 4 && this.clear(x, z)) this.fluttering.push({ x, z, way: Math.random() * 6.28, colour: oneOf(this.colours), seed: Math.random() * 100, t: 0, life: 14 + Math.random() * 16 });
      }
      for (const f of this.fluttering) {
        f.t += dt; f.way += (Math.sin(f.t * 1.7 + f.seed) * 2.2 + Math.sin(f.t * 4.1 + f.seed * 3) * 2.4) * dt; const dx = f.x - px, dz = f.z - pz, d = Math.hypot(dx, dz);
        if (d < 2.2) f.way += flat(Math.atan2(dx, dz) - f.way) * Math.min(1, dt * 5);
        const v = d < 2.2 ? 2.4 : 0.9; f.x += Math.sin(f.way) * v * dt; f.z += Math.cos(f.way) * v * dt;
      }
      this.fluttering = this.fluttering.filter(f => f.t < f.life && Math.hypot(f.x - px, f.z - pz) < 34 * OUT.value);
      if ((this.nextLeap -= dt) < 0) {
        this.nextLeap = LIFE.leap * (0.6 + Math.random() * 0.8); const [across, far, by] = LIFE.view.map(m => m * OUT.value), x = px + (Math.random() * 2 - 1) * across, z = pz + far + Math.random() * (by - far), way = Math.random() * 6.28, long = 1 + Math.random() * 0.9;
        if (this.swims && this.leaping.length < 2 && Math.random() < 0.4 && [0, 0.5, 1].every(k => { const X = x + Math.sin(way) * long * k, Z = z + Math.cos(way) * long * k; return wetAt(X, Z) > 0.7 && !inTar(X, Z); }) && Math.hypot(x - px, z - pz) > 3)
          this.leap(x, z, way, long, Math.random() < 0.3 ? 1 : 0);
      }
      for (const f of this.leaping) {
        const was = f.t; f.t += dt / (0.62 + f.high * 0.3);
        if (was < 1 && f.t >= 1) { const x = f.x + Math.sin(f.way) * f.far, z = f.z + Math.cos(f.way) * f.far; this.ripples.ring(x, z, 1.5); if (f.again) this.leap(x + Math.sin(f.way) * 0.7, z + Math.cos(f.way) * 0.7, f.way, f.far * 0.8, 0, -0.35); }
      }
      this.leaping = this.leaping.filter(f => f.t < 1);
    }
    for (const f of this.flocks) for (const b of f.birds) {
      const air = b.how !== SIT && b.t >= 0, glide = b.how === OVER ? Math.sin(T * 0.9 + b.seed * 3) > 0.2 : b.how === COME && b.y < 2.4 && b.y > 0.7, flap = air ? glide ? 0.22 : Math.sin(T * (b.how === OVER ? 15 : 24) + b.seed * 40) * 0.85 + 0.12 : 0;
      const pitch = b.peck > 0 ? 0.95 * Math.abs(Math.sin(b.peck / 0.9 * Math.PI * 2)) : b.how === OFF && air ? -0.35 * Math.max(0, 1 - b.t * 0.6) : b.how === COME && b.y < 1 ? -0.4 * (1 - b.y) : 0, z = f.kind.size * 1.1;
      this.birds.put(this.m.compose(this.p.set(b.x, b.y + 0.02, b.z), this.q.setFromEuler(this.e.set(pitch, b.way, 0)), this.s.setScalar(z)), b.open, flap, 0, [f.kind.back, f.kind.wing, f.kind.breast, f.kind.beak]);
      if (this.shades < MOST) { const r = z * (0.42 + 0.2 * b.open) * (1 - 0.05 * b.y); this.shade.setMatrixAt(this.shades++, this.m.compose(this.p.set(b.x, 0.03, b.z), this.q.identity(), this.s.set(r, 1, r))); }
    }
    for (const f of this.fluttering) {
      const k = Math.min(1, f.t, f.life - f.t), up = 0.75 + 0.35 * Math.sin(f.t * 2.3 + f.seed) + 0.12 * Math.sin(f.t * 7 + f.seed);
      this.flies.put(this.m.compose(this.p.set(f.x, up, f.z), this.q.setFromEuler(this.e.set(-0.2, f.way, 0)), this.s.setScalar(0.4 * k)), 1, 0.35 + Math.sin(f.t * 17 + f.seed) * 0.95, 0, [f.colour, 0x2c2420, f.colour, f.colour]);
    }
    for (const f of this.leaping) if (f.t >= 0) {
      const y = 4 * f.high * f.t * (1 - f.t), tilt = -Math.atan2(4 * f.high * (1 - 2 * f.t), f.far);
      this.fish.put(this.m.compose(this.p.set(f.x + Math.sin(f.way) * f.far * f.t, y, f.z + Math.cos(f.way) * f.far * f.t), this.q.setFromEuler(this.e.set(tilt, f.way, 0.5)), this.s.setScalar(f.size)), 1, 0, Math.sin(T * 26), [0x6a8ea6, 0x48687e, 0xe8eef0, 0xffffff]);
    }
    this.shade.count = this.shades; this.shade.visible = this.shades > 0; if (this.shades) this.shade.instanceMatrix.needsUpdate = true; this.shades = 0;
    this.birds.done(); this.flies.done(); this.fish.done();
  }
  wet = wetAt;
  private leap(x: number, z: number, way: number, far: number, again: number, t = 0) { this.leaping.push({ x, z, way, t, far, high: 0.7 + Math.random() * 0.5, size: 0.85 + Math.random() * 0.35, again }); this.ripples.ring(x, z, 1.1); }
}
