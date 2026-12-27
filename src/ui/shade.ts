// The soft shadow under scenery (Steve, 2026-12-23): with the sun's shadows off, as they are by default for speed, only
// figures had one, and trees, rocks and buildings looked laid on the ground rather than standing on it. Each tall thing
// now has a painted one: dappled under a tree's crown, soft round a rock, along a building's walls, all thrown the same
// way as the light falls. One draw for each of the three, over everything in view.
import * as THREE from 'three';
import type { Prop } from '../engine/world';
import { Pool } from './cull';
import { FEET } from './feet';

type Shade = 'round' | 'leaf' | 'box';
/** How dark each is, and which way (x, z, for each metre of height, up to `most` m) they fall: away from the sun, which is behind and to the left. */
const SHADE = { dark: { round: 0.62, leaf: 0.42, box: 0.6 }, lean: [0.2, -0.12], most: 2.2 } as const;

function paint(kind: Shade) {
  const S = 128, data = new Uint8Array(S * S * 4);
  let s = 4711; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const ss = (a: number, b: number, v: number) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
  const holes = Array.from({ length: 70 }, () => { const a = r() * 6.283, d = Math.sqrt(r()) * 0.95; return [Math.cos(a) * d, Math.sin(a) * d, 0.04 + r() * 0.08]; });
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const u = (x + 0.5) / S * 2 - 1, v = (y + 0.5) / S * 2 - 1, d = Math.hypot(u, v), a = Math.atan2(v, u);
    let k: number;
    if (kind === 'box') k = ss(1, 0.66, Math.max(Math.abs(u), Math.abs(v))) * ss(1.3, 0.8, d);
    else if (kind === 'round') k = Math.pow(ss(1, 0.2, d), 1.2);
    else { // (a crown: a lobed edge, light coming through between the leaves)
      k = ss(0.98, 0.62, d + 0.07 * Math.sin(a * 5 + 1) + 0.05 * Math.sin(a * 11));
      for (const [hx, hy, hr] of holes) k *= 1 - 0.6 * ss(hr, hr * 0.3, Math.hypot(u - hx, v - hy));
    }
    const n = (y * S + x) * 4, g = Math.round(k * 255); data[n] = data[n + 1] = data[n + 2] = g; data[n + 3] = 255;
  }
  const t = new THREE.DataTexture(data, S, S, THREE.RGBAFormat); t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true;
  return t;
}
const mats = new Map<Shade, THREE.MeshBasicMaterial>();
let strength = 1;
const matOf = (k: Shade) => { let m = mats.get(k); if (!m) mats.set(k, m = new THREE.MeshBasicMaterial({ color: 0x050810, alphaMap: paint(k), transparent: true, opacity: SHADE.dark[k] * strength * (FEET.contact && k !== 'leaf' ? 0.65 : 1), depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); return m; };
/** How strong they are (less with the sun's own shadows on). */
export function shadeStrength(k: number) { strength = k; for (const [name, m] of mats) m.opacity = SHADE.dark[name] * k * (FEET.contact && name !== 'leaf' ? 0.65 : 1); }

const flat = new THREE.PlaneGeometry(2, 2, 3, 3).rotateX(-Math.PI / 2); // (cut up small, to lie on the hills)
export function shadePool(kind: string, group: THREE.Group) { const p = new Pool(flat, matOf(kind as Shade), 'shade', group, { cast: false, receive: false }); p.order = 0; return p; }

/** Where a kind's shadow lies about it, from its model: half its width each way where it's widest, its middle and height. */
const foot = new Map<string, { x: number; z: number; w: number; d: number; h: number }>();
type Part = { geometry: THREE.BufferGeometry; matrix: THREE.Matrix4 };
function footOf(kind: string, parts: Part[]) {
  let f = foot.get(kind);
  if (!f) {
    const b = new THREE.Box3(), one = new THREE.Box3();
    for (const p of parts) { if (!p.geometry.boundingBox) p.geometry.computeBoundingBox(); b.union(one.copy(p.geometry.boundingBox!).applyMatrix4(p.matrix)); }
    foot.set(kind, f = { x: (b.min.x + b.max.x) / 2, z: (b.min.z + b.max.z) / 2, w: (b.max.x - b.min.x) / 2, d: (b.max.z - b.min.z) / 2, h: b.max.y });
  }
  return f;
}
/** How high a dungeon's paving is, and a hair (m): world.ts stands its floors' models that much up. */
const LAID = 0.115;
const NONE = /grass|fern|flower|tuft|reed|floor_tile|rubble|grave_|dirt|pebble|web|bone|lily|weed|mountain|cliff|crater|lake|oasis|springs|pit$|dune|bridge|jetty|dock|rug|ribcage|meeting_ring/;
const LEAFY = /tree|oak|pine|palm|birch|willow|acacia|orchard|mangrove|fern_tree|bamboo/;
/** The shadows of a chunk's scenery, by which of the three they are. `laid`: a dungeon's, which lie on its paving (under it, as they were till 2026-12-25, none showed). */
export function shadesOf(kinds: { kind: string; parts: Part[]; props: Prop[] }[], laid = false): Map<Shade, THREE.Matrix4[]> {
  const out = new Map<Shade, THREE.Matrix4[]>(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
  const crowns: [number, number][] = []; // (in a thicket one crown's shadow stands for its neighbours': laid over each other they'd go black)
  for (const { kind, parts, props } of kinds) {
    if (/^dg_[a-z]+_wall/.test(kind)) { // (the dark along a wall's foot: each length's meets its neighbours', half and half)
      const f = footOf(kind, parts);
      for (const p of props) { const c = Math.cos(p.rot), s = Math.sin(p.rot), x = f.x * p.scale, z = f.z * p.scale; (out.get('box') ?? out.set('box', []).get('box')!).push(new THREE.Matrix4().compose(new THREE.Vector3(p.x + x * c + z * s, laid ? LAID : 0.03, p.z - x * s + z * c), q.setFromAxisAngle(up, p.rot), new THREE.Vector3(f.w * p.scale * 1.2, 1, f.d * p.scale + 1.5))); }
      continue;
    }
    if (NONE.test(kind) || kind.startsWith('hall_') || (kind.startsWith('dg_') && /_(floor|wall|low|block|rock|thorn|torch|cracks|puddle|pool|slime|drift|planks|rails|straw|bedroll|furs|ruin)/.test(kind))) continue; // (nor a dungeon's walls, or what lies flat)
    const f = footOf(kind, parts), shape: Shade = /^t_(?!.*(tree|oak|meeting))|^wall|hw_crypt|house|shack|tent|crate|fence|gate/.test(kind) ? 'box' : LEAFY.test(kind) && !/dead|bare|stump|log/.test(kind) ? 'leaf' : 'round';
    for (const p of props) {
      const h = f.h * p.scale * (p.sy ?? 1); if (h < 0.5) continue;
      const bare = /dead|bare/.test(kind), grow = shape === 'leaf' ? 0.95 : bare ? 0.45 : 1.18, pad = shape === 'leaf' ? 0 : Math.min(1, 0.25 + h * 0.1);
      const w = f.w * p.scale * grow + pad, d = f.d * p.scale * grow + pad; if (Math.max(w, d) > 14) continue;
      if (shape === 'leaf') { if (crowns.some(([x, z]) => Math.hypot(x - p.x, z - p.z) < Math.min(6, w * 1.1))) continue; crowns.push([p.x, p.z]); }
      const lean = Math.min(SHADE.most, h * (shape === 'leaf' ? 1 : 0.6)), c = Math.cos(p.rot), s = Math.sin(p.rot), ox = f.x * p.scale, oz = f.z * p.scale;
      const m = new THREE.Matrix4().compose(new THREE.Vector3(p.x + ox * c + oz * s + SHADE.lean[0] * lean, laid ? LAID : 0.03, p.z - ox * s + oz * c + SHADE.lean[1] * lean), q.setFromAxisAngle(up, p.rot), new THREE.Vector3(w, 1, d));
      (out.get(shape) ?? out.set(shape, []).get(shape)!).push(m);
    }
  }
  return out;
}
