// WoW's critters (Steve, 2026-12-28: gap 7 of what was missing): rabbits, rats, toads, cows and the rest, in each zone, dungeon and city where WoW has them (critterSpots.ts, from its own spawns), about
// a hundred kinds on twenty-nine shapes (critterKinds.ts). Only for the eye: they can't be aimed at, give nothing and get in nobody's way. They mind you no more than WoW's do, but step from under your
// feet, bolt from a blow that lands by them and die to one that lands on them, to be back in a few minutes.
// Each has a place of its own in the world, so none comes or goes while you're looking; only those round you are moved or drawn, a draw a kind and one for all their shadows. Their joints are turned in
// the shader (no skeletons), and their colours are worked out once a kind.
import * as THREE from 'three';
import { cityOf } from '../engine/sides';
import { rand } from '../engine/rng';
import type { Vec } from '../engine/types';
import { CELL, collide, standable, zone, zoneKind } from '../engine/world';
import { asset } from './asset';
import { CRITTERS, PATTERN, SHAPES, type CritterKind, type ShapeId, type ShapeWay } from './critterKinds';
import { CRITTER_SPOTS } from './critterSpots';
import { BLOB_MAT, GFX, OUT, U, effects } from './gfx';
import { modelLoader } from './gltf';
import { sunk, wetAt } from './terrain';

/** `reach`: how far off they're drawn and moved (m across, up the screen, down it), past the screen's edges; `most`: of one kind at once; `under`: how near your feet they step aside (m; more, mounted);
 *  `startle`: how far past a blow's edge they bolt (m); `back`: how long a dead one's gone (s); `lay`: how many are given a place a frame. */
const CRIT = { reach: [19, -34, 17], most: 24, under: 0.75, ridden: 1.4, startle: 3.5, back: 240, lay: 40, tries: 20 } as const;
const JOINTS = 13;

const IDLE = 0, GO = 1, BOLT = 2, DEAD = 3;
interface Critter { name: string; kind: CritterKind; way: ShapeWay; home: Vec; x: number; z: number; turn: number; to: Vec; how: number; t: number; wait: number; gait: number; stride: number; head: number; sit: number; eating: number; sitting: number; seed: number; set: boolean; y: number; from: Vec; }

interface Shape { geo: THREE.BufferGeometry; joints: THREE.Vector4[]; turns: THREE.Vector4[]; slither: number }
let shapes: Partial<Record<ShapeId, Shape>> | null = null, asked: Promise<void> | null = null;
/** The shapes, fetched once and kept: all of them are a third of a megabyte. */
export const critterShapes = () => asked ??= modelLoader().loadAsync(asset('models/critters.glb')).then(g => {
  const got: Partial<Record<ShapeId, Shape>> = {};
  g.scene.traverse(o => {
    const m = o as THREE.Mesh; if (!m.isMesh) return;
    const { parts, slither } = m.userData as { parts: number[][]; slither: number }, pad = (f: (p: number[]) => THREE.Vector4) => Array.from({ length: JOINTS }, (_, i) => parts[i] ? f(parts[i]) : new THREE.Vector4());
    got[m.name as ShapeId] = { geo: m.geometry, joints: pad(p => new THREE.Vector4(p[0], p[1], p[2], p[3])), turns: pad(p => new THREE.Vector4(p[4], p[5], p[6], 0)), slither };
  });
  got.wisp = { geo: wispShape(), joints: Array.from({ length: JOINTS }, () => new THREE.Vector4()), turns: Array.from({ length: JOINTS }, () => new THREE.Vector4()), slither: 0 };
  shapes = got;
}).catch(() => { asked = null; }); // (a poor line: asked for again in the next place)

/** A wisp: a soft ball of light and two motes that trail it. */
function wispShape() {
  const p: number[] = [], n: number[] = [], i: number[] = [];
  for (const [x, y, z, r] of [[0, 0, 0, 0.26], [0.1, 0.12, -0.26, 0.13], [-0.12, -0.06, -0.38, 0.09]]) {
    const g = new THREE.SphereGeometry(r, 12, 9), at = p.length / 3, a = g.getAttribute('position'), b = g.getAttribute('normal');
    for (let k = 0; k < a.count; k++) { p.push(a.getX(k) + x, a.getY(k) + y, a.getZ(k) + z); n.push(b.getX(k), b.getY(k), b.getZ(k)); }
    for (const k of g.index!.array) i.push(k + at);
  }
  const g = new THREE.BufferGeometry(), c = p.length / 3; g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3));
  g.setAttribute('_ink', new THREE.BufferAttribute(new Uint8Array(c * 4), 4)); g.setAttribute('_part', new THREE.BufferAttribute(new Uint8Array(c * 4), 4)); g.setIndex(i); return g;
}

/** Turns what's before it by its joint, then by the one that hangs on, and the next (critters.py KIND: 1 a leg swings, 2 a head goes down, 3 a tail wags, 4 the front rears up, 5 a knee bends, 6 a leg
 *  rows). `aDo`: where it is in its stride, how much of one it's taking, how far its head's down and how far it's sat up. */
const MOVE = `
uniform vec4 uJoint[${JOINTS}]; uniform vec4 uTurn[${JOINTS}]; uniform float uSlither, uNow; attribute vec4 aDo, aCoat; attribute vec2 aHang; varying vec4 vCoat; varying vec3 vAt;
void critJoint(int i, float w, inout vec3 p, inout vec3 n) {
  vec4 j = uJoint[i], t = uTurn[i]; float a = 0.0, s = sin(aDo.x + t.y), own = instanceMatrix[3].x * 3.1 + instanceMatrix[3].z * 1.7;
  if (j.w < 0.5) return;
  if (j.w < 1.5) a = s * t.x * aDo.y; else if (j.w < 2.5) a = aDo.z * t.x + aDo.w * t.y; else if (j.w < 3.5) a = t.x * (sin(uNow * 2.3 + own) * 0.7 + sin(aDo.x) * aDo.y * 0.6);
  else if (j.w < 4.5) a = -t.x * aDo.w; else if (j.w < 5.5) a = max(0.0, s) * t.x * aDo.y; else a = s * t.x * aDo.y;
  a *= w; float c = cos(a), d = sin(a); vec3 q = p - j.xyz;
  if (j.w > 5.5 || (j.w > 2.5 && j.w < 3.5)) { p = j.xyz + vec3(c * q.x + d * q.z, q.y, c * q.z - d * q.x); n = vec3(c * n.x + d * n.z, n.y, c * n.z - d * n.x); if (j.w > 5.5) p.y += max(0.0, cos(aDo.x + t.y)) * aDo.y * w * 0.05; }
  else { p = j.xyz + vec3(q.x, c * q.y - d * q.z, d * q.y + c * q.z); n = vec3(n.x, c * n.y - d * n.z, d * n.y + c * n.z); }
}
void critMove(inout vec3 p, inout vec3 n) {
  int i = int(aHang.x + 0.5); float w = aHang.y / 255.0;
  for (int k = 0; k < 3; k++) { if (i == 0) break; critJoint(i, w, p, n); i = int(uTurn[i].z + 0.5); w = 1.0; }
  p.x += uSlither * sin(p.z * 11.0 + aDo.x) * (0.45 + 0.55 * aDo.y);
}`;
/** The coat's colour, what lies over it (`PATTERN`) and a little unevenness, as fur and hide have. */
const PAINT = `
uniform vec3 uInk; uniform float uPattern, uGlow; varying vec4 vCoat; varying vec3 vAt;
float critH(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float critN(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(critH(i), critH(i + vec3(1, 0, 0)), f.x), mix(critH(i + vec3(0, 1, 0)), critH(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(critH(i + vec3(0, 0, 1)), critH(i + vec3(1, 0, 1)), f.x), mix(critH(i + vec3(0, 1, 1)), critH(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
vec3 critCoat() {
  vec3 c = vCoat.rgb * vCoat.rgb; float k = 0.0;
  if (uPattern > 6.5) { vec2 g = vAt.xz * 11.0, q = floor(g); float a = 9.0, b = 9.0; for (int i = -1; i < 2; i++) for (int j = -1; j < 2; j++) { vec2 o = q + vec2(i, j); float d = distance(g, o + 0.3 + 0.4 * vec2(critH(vec3(o, 1.0)), critH(vec3(o, 2.0)))); if (d < a) { b = a; a = d; } else b = min(b, d); } k = smoothstep(0.1, 0.22, b - a); }
  else if (uPattern > 5.5) k = smoothstep(0.25, 0.6, sin(vAt.z * 52.0 + vAt.y * 9.0)) * smoothstep(0.62, 0.7, vAt.y) * smoothstep(0.42, 0.3, abs(vAt.z + 0.02)) * 0.8;
  else if (uPattern > 4.5) k = smoothstep(0.1, 0.5, sin(vAt.z * 60.0 + critN(vAt * 14.0) * 5.0)) * 0.75;
  else if (uPattern > 3.5) { vec3 g = vAt * vec3(1.0, 1.0, 1.0) * 14.0, q = floor(g); k = smoothstep(0.34, 0.22, length(fract(g) - 0.5 - (critH(q) - 0.5) * 0.3)) * step(0.35, critH(q + 3.0)) * smoothstep(0.82, 0.88, vAt.y) * smoothstep(-0.02, -0.16, vAt.z); }
  else if (uPattern > 2.5) k = smoothstep(0.35, 0.6, sin(vAt.z * uInkEvery + critN(vAt * 30.0) * 0.8));
  else if (uPattern > 1.5) k = smoothstep(uInkEvery, uInkEvery + 0.06, critN(vAt * 26.0));
  else if (uPattern > 0.5) { vec3 g = vAt * uInkEvery; g += 1.5 * vec3(critN(g * 0.9 + 7.0), critN(g * 0.9 + 19.0), critN(g * 0.9 + 31.0)); k = smoothstep(0.545, 0.58, critN(g + 4.2)); }
  c = mix(c, uInk, k * vCoat.a); return c * (0.86 + 0.28 * critN(vAt * 34.0));
}`;

/** One kind of them, all in a draw. */
class Herd {
  readonly mesh: THREE.InstancedMesh; n = 0; private does: THREE.InstancedBufferAttribute;
  constructor(scene: THREE.Object3D, kind: CritterKind, shape: Shape, most: number = CRIT.most) {
    const s = shape.geo, g = new THREE.BufferGeometry(), ink = s.getAttribute('_ink'), part = s.getAttribute('_part'), coat = new Uint8Array(ink.count * 4), hang = new Uint8Array(ink.count * 2), tones = [...kind.coat, 0x0c0a0a, 0xc8c4bc].map(h => shaded(h, kind)); // (and black and white, on every one)
    for (let i = 0; i < ink.count; i++) { // (a square root kept, so the darks have shades enough in a byte)
      const [a, b, k, m] = [0, 1, 2, 3].map(j => ink.array[i * (ink as THREE.BufferAttribute).itemSize + j] ?? 0), A = tones[a], B = tones[b], f = k / 255;
      ([[A.r, B.r], [A.g, B.g], [A.b, B.b]]).forEach(([p, q], j) => { coat[i * 4 + j] = Math.round(255 * Math.sqrt(p + (q - p) * f)); }); coat[i * 4 + 3] = m;
      hang[i * 2] = part.getX(i); hang[i * 2 + 1] = part.getY(i);
    }
    g.setIndex(s.index); g.setAttribute('position', s.getAttribute('position')); g.setAttribute('normal', s.getAttribute('normal')); g.setAttribute('aCoat', new THREE.BufferAttribute(coat, 4, true)); g.setAttribute('aHang', new THREE.BufferAttribute(hang, 2));
    g.setAttribute('aDo', this.does = new THREE.InstancedBufferAttribute(new Float32Array(most * 4), 4).setUsage(THREE.DynamicDrawUsage) as THREE.InstancedBufferAttribute);
    const light = kind.shape === 'wisp', see = light || !!kind.ghost;
    const m = new THREE.MeshLambertMaterial({ transparent: see, depthWrite: !light, blending: light ? THREE.AdditiveBlending : THREE.NormalBlending });
    m.onBeforeCompile = (sh, r) => {
      Object.assign(sh.uniforms, { uJoint: { value: shape.joints }, uTurn: { value: shape.turns }, uSlither: { value: shape.slither }, uNow: U.time, uInk: { value: shaded(kind.ink ?? 0, kind) }, uPattern: { value: kind.pattern ? PATTERN[kind.pattern] : 0 }, uGlow: { value: kind.glow ?? 0.16 },
        uInkEvery: { value: kind.every ?? (kind.pattern === 'patches' ? (kind.shape === 'cow' ? 3.9 : 9) : kind.pattern === 'spots' ? 0.6 : { maggot: 88, snake: 42 }[kind.shape as string] ?? 60) } });
      sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>${MOVE}`)
        .replace('#include <beginnormal_vertex>', 'vec3 critP = position, objectNormal = normal; critMove(critP, objectNormal); vCoat = aCoat; vAt = position;').replace('#include <begin_vertex>', 'vec3 transformed = critP;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\nuniform float uInkEvery;${PAINT}`).replace('#include <color_fragment>', `diffuseColor.rgb = critCoat();${see ? `
  { float f = abs(dot(normalize(vNormal), normalize(vViewPosition))); diffuseColor.a = ${light ? 'f * f * f' : '0.42 + 0.5 * (1.0 - f)'}; }` : ''}`)
        .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n  totalEmissiveRadiance += diffuseColor.rgb * uGlow;');
      effects(sh); THREE.Material.prototype.onBeforeCompile.call(m, sh, r); // (the hills: terrain.ts)
    };
    m.customProgramCacheKey = () => `${THREE.Material.prototype.customProgramCacheKey.call(m)}critter${light ? 2 : see ? 1 : 0}`;
    this.mesh = new THREE.InstancedMesh(g, m, most); this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; scene.add(this.mesh);
  }
  put(at: THREE.Matrix4, gait: number, stride: number, head: number, sit: number) { if (this.n >= this.does.count) return; this.mesh.setMatrixAt(this.n, at); this.does.setXYZW(this.n++, gait, stride, head, sit); }
  done() { this.mesh.count = this.n; this.mesh.visible = this.n > 0; if (this.n) this.mesh.instanceMatrix.needsUpdate = this.does.needsUpdate = true; this.n = 0; }
  free() { this.mesh.removeFromParent(); this.mesh.geometry.dispose(); (this.mesh.material as THREE.Material).dispose(); this.mesh.dispose(); }
}
/** One kind on its own, for its picture (critters.html). */
export const herdOf = (scene: THREE.Object3D, name: string, most: number) => new Herd(scene, CRITTERS[name], shapes![CRITTERS[name].shape]!, most);

/** One of each sort to be drawn (solid, seen through, and light), for their shaders to be built before they're met (warm.ts). */
export const critterSamples = () => shapes ? ['Rabbit', 'Spectral Bovine', 'Wisp'].map(n => { const g = new THREE.Group(); herdOf(g, n, 1); return g; }) : [];

/** Which place's critters a world has: a city's own, else its zone's. */
export const critterPlace = (seed: number) => { const k = zoneKind(seed); return k === 'town' ? cityOf(seed) : k; };

let here: Critters | null = null;
/** A blow lands on the ground here: for whatever small thing is under it. */
export const strikeCritters = (x: number, z: number, r: number) => here?.blow(x, z, r);

/** A coat's colours are WoW's, read off its own pictures; our sun, warm and strong, would turn every brown orange, so what it adds is taken off first. */
const SUN = new THREE.Color(0.64, 0.74, 0.92), shaded = (h: number, kind: CritterKind) => { const c = new THREE.Color(h); return kind.glow ? c : c.multiply(SUN); };

export class Critters {
  private herds = new Map<string, Herd>(); private shade: THREE.InstancedMesh; private shades = 0;
  place = ''; private seed = -1; private all: Critter[] = []; private due: { name: string; at?: Vec }[] = []; private die = 1; private r = () => { const [v, next] = rand(this.die); this.die = next; return v; }; private near: Critter[] = []; private nextLook = 0;
  private m = new THREE.Matrix4(); private p = new THREE.Vector3(); private q = new THREE.Quaternion(); private e = new THREE.Euler(0, 0, 0, 'YXZ'); private s = new THREE.Vector3();
  constructor(private scene: THREE.Scene) {
    this.shade = new THREE.InstancedMesh(new THREE.CircleGeometry(1, 12).rotateX(-Math.PI / 2), BLOB_MAT, 64); this.shade.renderOrder = 2; this.shade.frustumCulled = false; this.shade.visible = false; scene.add(this.shade); here = this; void critterShapes();
  }

  /** Another place: who lives there, to be given their places over the next few frames. */
  private settle(seed: number) {
    this.seed = seed; this.all = []; this.near = []; this.due = []; this.nextLook = 0; this.die = seed ^ 0x5c17;
    for (const h of this.herds.values()) h.free(); this.herds.clear(); void critterShapes();
    const place = this.place = critterPlace(seed), box = zone(seed).dungeons[0]?.box;
    for (const [name, spots] of Object.entries(CRITTER_SPOTS[place] ?? {})) {
      const [n, at] = spots.split('@');
      for (const c of at ? at.split(' ') : []) if (box) { const [x, z] = c.split(',').map(Number); this.due.push({ name, at: { x: (box.cx0 + x + 0.5) * CELL, z: (box.cz0 + z + 0.5) * CELL } }); }
      for (let k = 0; k < Number(n); k++) this.due.push({ name });
    }
  }
  /** Those due a place get one: WoW's own spot, or anywhere open (a toad's by water, if there's any to be found), by the streets in a city. */
  private lay(many: number) {
    const z = zone(this.seed), b = z.dungeons[0]?.box, city = z.town && z.kind === 'town' && z.town.streets.length ? z.town.streets : null, [x0, z0, x1, z1] = b ? [b.cx0 * CELL, b.cz0 * CELL, (b.cx1 + 1) * CELL, (b.cz1 + 1) * CELL] : [z.bounds!.x0, z.bounds!.z0, z.bounds!.x1, z.bounds!.z1];
    while (many-- > 0 && this.due.length) {
      const d = this.due.pop()!, coats = CRITTERS[d.name].also, name = coats ? [d.name, ...coats][Math.floor(this.r() * (coats.length + 1))] : d.name, kind = CRITTERS[name], way: ShapeWay = SHAPES[kind.shape]; let at = d.at;
      if (!at) for (let k = 0; k < 60 && !at; k++) { const l = city?.[Math.floor(this.r() * city.length)], f = this.r(), p = l ? { x: l[0].x + (l[1].x - l[0].x) * f + (this.r() - 0.5) * 24, z: l[0].z + (l[1].z - l[0].z) * f + (this.r() - 0.5) * 24 } : { x: x0 + this.r() * (x1 - x0), z: z0 + this.r() * (z1 - z0) }; if (standable(z, p) && (!way.wades || k > 30 || [0, 1.6, 3.1, 4.7].some(a => wetAt(p.x + Math.sin(a) * 5, p.z + Math.cos(a) * 5) > 0.1))) at = p; }
      if (!at) continue;
      const x = at.x + (this.r() - 0.5) * 3, w = at.z + (this.r() - 0.5) * 3;
      this.all.push({ name, kind, way, home: { x, z: w }, x, z: w, turn: this.r() * 6.28, to: { x, z: w }, how: IDLE, t: 0, wait: this.r() * 4, gait: this.r() * 6, stride: 0, head: 0, sit: 0, eating: 0, sitting: 0, seed: this.r(), set: false, y: 0, from: { x, z: w } });
    }
  }
  /** Whether one can stand at a point: open ground, clear of whatever stands there, and dry unless it's one that wades. */
  private clear(x: number, z: number, c: Critter) {
    const at = { x, z }, wet = wetAt(x, z); if (wet > (c.way.wades ? 1 : 0) || !standable(zone(this.seed), at)) return false;
    collide(this.seed, at, Math.min(0.9, c.way.shade[1] * c.kind.size * 0.8 + 0.1)); return Math.hypot(at.x - x, at.z - z) < 0.02;
  }
  /** One you've come within reach of for the first time: set on ground that's clear, as near its place as there is. */
  private found(c: Critter) {
    for (let k = 0; k < CRIT.tries; k++) { const a = k * 2.4 + c.seed * 6.28, r = k * 0.55, x = c.home.x + Math.sin(a) * r, z = c.home.z + Math.cos(a) * r; if (this.clear(x, z, c)) { c.home = { x, z }; c.x = c.from.x = x; c.z = c.from.z = z; c.set = true; return true; } }
    return false;
  }
  /** Off somewhere: `how` it goes, which way and how far, if there's a clear way there. */
  private send(c: Critter, how: number, a: number, far: number) {
    const x = c.x + Math.sin(a) * far, z = c.z + Math.cos(a) * far, n = Math.ceil(far / 0.9); for (let k = 1; k <= n; k++) if (!this.clear(c.x + (x - c.x) * k / n, c.z + (z - c.z) * k / n, c)) return false;
    c.how = how; c.t = 0; c.from = { x: c.x, z: c.z }; c.to = { x, z }; c.eating = c.sitting = 0; c.wait = 0; return true;
  }
  private bolt(c: Critter, x: number, z: number, far: number) { const a = Math.atan2(c.x - x, c.z - z); for (const d of [0, 0.7, -0.7, 1.4, -1.4]) if (this.send(c, BOLT, a + d + (Math.random() - 0.5) * 0.4, far)) return; }

  /** A blow that lands on the ground here: those in it die, those by it bolt. */
  blow(x: number, z: number, r: number) {
    for (const c of this.near) if (c.how !== DEAD) {
      const d = Math.hypot(c.x - x, c.z - z) - c.way.shade[0] * c.kind.size;
      if (d < r && !c.way.floats) { c.how = DEAD; c.t = 0; } else if (d < r + CRIT.startle) this.bolt(c, x, z, 3 + Math.random() * 3);
    }
  }

  private live(c: Critter, dt: number, px: number, pz: number, under: number) {
    const w = c.way, S = c.kind.size, ease = Math.min(1, dt * 6); c.t += dt;
    if (c.how === DEAD) { c.stride *= 1 - ease; c.sit *= 1 - ease; c.head *= 1 - ease; if (c.t > CRIT.back) { c.how = IDLE; c.x = c.home.x; c.z = c.home.z; c.wait = 1; } return; }
    if (c.how !== BOLT && Math.hypot(c.x - px, c.z - pz) < under + w.shade[0] * S) this.bolt(c, px, pz, 1.4 + w.shade[1] * S);
    if (c.how === IDLE) {
      c.stride *= 1 - ease; c.y = 0;
      if ((c.wait -= dt) < 0) {
        const r = Math.random(); c.wait = 1.5 + Math.random() * 4.5; c.eating = c.sitting = 0;
        if (w.floats || r < 0.4) { const back = Math.hypot(c.home.x - c.x, c.home.z - c.z) > w.roam * 0.6, a = back ? Math.atan2(c.home.x - c.x, c.home.z - c.z) + (Math.random() - 0.5) : c.turn + (Math.random() - 0.5) * 3.4; this.send(c, GO, a, (0.35 + Math.random() * 0.65) * w.roam * 0.6); }
        else if (w.sits && r < 0.4 + 0.6 * w.sits) c.sitting = 1; else if (r < 0.92) c.eating = 1;
      }
      const chew = c.eating * w.eat; c.head += (chew - c.head) * Math.min(1, dt * 3); c.sit += (c.sitting - c.sit) * Math.min(1, dt * 5); return;
    }
    c.head *= 1 - ease; c.sit *= 1 - ease;
    const dx = c.to.x - c.x, dz = c.to.z - c.z, left = Math.hypot(dx, dz), v = c.how === BOLT ? w.bolt : w.walk, a = Math.atan2(dx, dz), off = Math.atan2(Math.sin(a - c.turn), Math.cos(a - c.turn)); c.turn += off * Math.min(1, dt * (c.how === BOLT ? 14 : 5));
    if (left < 0.04) { c.how = IDLE; c.wait = 0.5 + Math.random() * 3; c.y = 0; return; }
    if (w.hop) { // (by bounds: `gait` where it is in one, a breath between them unless it's frightened)
      if (c.wait > 0) { c.wait -= dt; c.stride *= 1 - ease; c.y = 0; return; }
      const long = w.hop * S * (c.how === BOLT ? 1.5 : 1), far = Math.min(left, v * dt), f = (c.gait + Math.PI / 2) / Math.PI + far / long; c.x += dx / left * far; c.z += dz / left * far;
      if (f >= 1 || left <= far) { c.gait = -Math.PI / 2; c.y = 0; c.wait = c.how === BOLT ? 0 : 0.08 + Math.random() * 0.4; } else { c.gait = f * Math.PI - Math.PI / 2; c.y = Math.sin(f * Math.PI) * long * 0.3; c.stride = Math.min(1, f * 5, (1 - f) * 5); }
      return;
    }
    const turned = w.floats ? 1 : Math.max(0.15, Math.cos(off)), far = Math.min(left, v * dt * turned); c.x += dx / left * far; c.z += dz / left * far; c.gait += far / (w.step! * S) * 6.283 * (c.how === BOLT ? 0.6 : 1); c.stride += (1 - c.stride) * ease;
  }

  /** Each frame, round where you are; `burning`: the ground that's being struck again and again. */
  update(seed: number, px: number, pz: number, ridden: boolean, burning: readonly { pos: Vec; radius: number; dmg: number }[] | undefined, dt: number) {
    if (seed !== this.seed) this.settle(seed);
    const on = GFX.particles; this.shades = 0;
    if (on && this.due.length) { this.lay(CRIT.lay); this.nextLook = 0; }
    if (on && shapes && this.all.length) {
      if ((this.nextLook -= dt) < 0) {
        this.nextLook = 0.2; const [across, up, down] = CRIT.reach.map(m => m * OUT.value); this.near.length = 0;
        for (const c of this.all) { const dx = c.x - px, dz = c.z - pz; if (dx < across && dx > -across && dz > up && dz < down && (c.set || this.found(c))) this.near.push(c); else if (c.how === DEAD) c.t += 0.2; }
        if (this.all.length && this.near.length) for (const g of burning ?? []) if (g.dmg > 0) this.blow(g.pos.x, g.pos.z, g.radius);
      }
      const T = U.time.value, under = ridden ? CRIT.ridden : CRIT.under;
      for (const c of this.near) {
        if (dt > 0) this.live(c, dt, px, pz, under);
        const w = c.way, S = c.kind.size * (0.94 + 0.12 * c.seed), dead = c.how === DEAD, fall = dead ? Math.min(1, c.t * 3.2) : 0, gone = dead ? Math.max(0, Math.min(1, (c.t - 14) / 3)) : 0; if (gone >= 1) continue;
        const hop = !dead && w.hop && c.y > 0, down = fall * fall * (3 - 2 * fall), roll = down * (w.bug ? Math.PI : Math.PI / 2) * (c.seed > 0.5 ? 1 : -1), nod = c.eating && c.head > 0.6 * w.eat ? Math.sin(T * 7 + c.seed * 20) * 0.09 * w.eat : 0;
        const wet = wetAt(c.x, c.z), y = w.floats ? 1.1 + 0.25 * Math.sin(T * 1.3 + c.seed * 9) : dead ? (w.bug ? w.lies : w.lies * 0.9) * S * down - gone * 0.35 : c.y - (wet > 0 ? sunk(c.x, c.z, 0.3) : 0);
        const sweep = c.kind.shape === 'broom' ? Math.sin(T * 3 + c.seed * 9) * 0.35 : 0;
        let h = this.herds.get(c.name); if (!h) { this.herds.set(c.name, h = new Herd(this.scene, c.kind, shapes[c.kind.shape]!)); }
        h.put(this.m.compose(this.p.set(c.x, y, c.z), this.q.setFromEuler(this.e.set(hop ? -Math.cos(c.gait + Math.PI / 2) * 0.32 : sweep * 0.5, c.turn, roll + sweep)), this.s.setScalar(S)), c.gait, c.stride * (1 - down), c.head + nod, c.sit);
        if (w.shade[0] && this.shades < 64 && !(wet > 0.15)) { const k = 1 - Math.min(0.5, c.y * 0.8) - gone; this.shade.setMatrixAt(this.shades++, this.m.compose(this.p.set(c.x, 0.03, c.z), this.q.setFromEuler(this.e.set(0, c.turn, 0)), this.s.set(w.shade[0] * S * 1.35 * k, 1, w.shade[1] * S * 1.2 * k))); }
      }
    }
    this.shade.count = this.shades; this.shade.visible = this.shades > 0; if (this.shades) this.shade.instanceMatrix.needsUpdate = true;
    for (const h of this.herds.values()) h.done();
  }
}
