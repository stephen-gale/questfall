// Everyone's face (Steve 2026-12-27: "Improve face models. They need a lot more texture and definition"): a finely sculpted,
// painted mask for each race's men and women (public/models/faces/, made by scripts/faces/faces.py), laid over KayKit's
// flat one as a figure loads. It goes on whoever stands on a player's body, hero, boss or townsman, so a race has the one
// face everywhere; change it in scripts/faces/looks.py, never on one figure. The old head keeps its hair and ears, its
// shape and its helms: only its flat face, bead eyes, brows and nose are taken off.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { asset } from './asset';
import { between, plain } from './bodies';

interface Mask { rows: number; cols: number; points: Float32Array; normals: Float32Array; old: Set<number>; paint: THREE.Texture }
/** The faces there are: how big each race's head is beside a human's (`size`, scripts/faces/looks.py), its skin's middle shade on its
 *  own atlas (what a boss's own complexion is told by), and whether its eyes shine. */
const RACES: Record<string, { size: number; skin: string; shine?: boolean }> = {
  human: { size: 1, skin: '#f6c19d' }, dwarf: { size: 1, skin: '#daa587' }, nightelf: { size: 1, skin: '#a58ad3', shine: true }, draenei: { size: 1, skin: '#8d9edf', shine: true }, deathless: { size: 1, skin: '#b2b1bd', shine: true },
  bloodelf: { size: 1, skin: '#ebbea2', shine: true }, highelf: { size: 1, skin: '#e6bea6', shine: true }, gnome: { size: 1.25, skin: '#e6bdab' }, orc: { size: 0.74, skin: '#688b3a' }, troll: { size: 0.76, skin: '#66a4c3' }, tauren: { size: 0.93, skin: '#50331f' },
};
const masks = new Map<string, Promise<Mask | null>>(), paints = new Map<string, THREE.Texture>();
/** The old points are looked up by the cube each is in (this many to a unit), near enough for a packed model's. */
const FINE = 250, cube = (x: number, y: number, z: number) => ((x + 512) << 20) + ((y + 512) << 10) + z + 512;

function fetchMask(race: string, woman: boolean): Promise<Mask | null> {
  const k = `${race}_${woman ? 'f' : 'm'}`; let p = masks.get(k);
  if (!p) {
    p = Promise.all([fetch(asset(`models/faces/${k}.bin`)).then(r => { if (!r.ok) throw new Error(k); return r.arrayBuffer(); }), new THREE.TextureLoader().loadAsync(asset(`models/faces/${k}.webp`))]).then(([b, paint]) => {
      const [rows, cols, spots] = new Uint32Array(b, 0, 3), n = rows * cols, at = new Int16Array(b, 12, (n + spots) * 3), old = new Set<number>();
      for (let i = n; i < n + spots; i++) {
        const [x, y, z] = [0, 1, 2].map(q => (at[i * 3 + q] / 16384) * FINE);
        for (const X of [Math.floor(x - 0.5), Math.floor(x + 0.5)]) for (const Y of [Math.floor(y - 0.5), Math.floor(y + 0.5)]) for (const Z of [Math.floor(z - 0.5), Math.floor(z + 0.5)]) old.add(cube(X, Y, Z));
      }
      paint.flipY = false; paint.colorSpace = THREE.SRGBColorSpace; paint.anisotropy = 4; paints.set(k, paint);
      return { rows, cols, old, paint, points: Float32Array.from(at.subarray(0, n * 3), v => v / 16384), normals: Float32Array.from(new Int8Array(b, 12 + (n + spots) * 6, n * 3), v => v / 127) };
    }).catch(() => { masks.delete(k); return null; }); // (offline: the plain face, and asked for again with the next)
    masks.set(k, p);
  }
  return p;
}

/** Give a just-loaded figure of this race its face. Call before the model's painted, joined or drawn to its build. `far`: a townsman,
 *  a mob or a boss, never seen as close as a hero is on the character screen, so a quarter of the triangles do. */
export async function wearMask(scene: THREE.Object3D, race = 'human', woman = false, far = false) {
  const kind = RACES[race]; if (!kind) return;
  const skins: THREE.SkinnedMesh[] = [], named = (o: THREE.Object3D | null) => /^(Knight|Rogue|Mage)_Head(_Hooded)?$/.test(o?.name ?? '');
  scene.traverse(o => { if ((o as THREE.SkinnedMesh).isSkinnedMesh) skins.push(o as THREE.SkinnedMesh); });
  // (a hero's or townsman's head is a mesh of its own, and his hood another; a boss is all one)
  const own = skins.filter(m => named(m) || named(m.parent)), heads = own.length ? own : skins, [mask] = heads.length ? await Promise.all([fetchMask(race, woman), own.length && !far ? hairReady() : null]) : [null];
  if (!mask) return;
  if (!woman && LOWER[race]) for (const m of own.length ? skins.filter(m => LOWER[race]![0].test(m.name)) : skins) lower(m, LOWER[race]![1], LOWER[race]![2], kind.size, !own.length);
  if (own.length && !far) strands([...own.filter(m => !/Hooded/.test(m.name + m.parent?.name)), ...skins.filter(m => /^Race_(Beard|Hair|Brow)/.test(m.name))], kind.size);
  // A face for each head (the bare one and the hooded one), whatever materials it's in.
  for (const host of new Set(heads.map(m => (named(m.parent) ? m.parent! : own.length ? m : scene)))) {
    const parts = heads.filter(m => m === host || m.parent === host || !own.length), off = parts.map(m => bareOf(m, mask.old));
    if (off.reduce((n, o) => n + o.gone, 0) < 60) continue; // (a shut helm, or a head of its own)
    const shines = (i: number) => /_glow/.test((parts[i].material as THREE.Material).name), order = parts.map((_, i) => i).sort((a, b) => +shines(a) - +shines(b) || off[b].gone - off[a].gone), on = parts[order[0]], face = maskOf(mask, on, far), mat = face.material as THREE.Material;
    mat.userData.face = { of: `${race}_${woman ? 'f' : 'm'}`, shine: !!kind.shine, skin: kind.skin, at: off[order[0]].at };
    const lit = parts.findIndex((_, i) => off[i].gone > 0 && shines(i));
    if (!own.length && lit >= 0) { mat.userData.face.shine = true; mat.userData.face.eyes = glowOf(parts[lit].material as THREE.MeshStandardMaterial, off[lit].at); }
    if (!own.length) complexion(mat, (on.material as THREE.MeshStandardMaterial).map);
    (own.length ? on : on.parent!).add(face);
  }
}

/** The mask as a mesh on this one's bones. */
function maskOf(mask: Mask, on: THREE.SkinnedMesh, far: boolean): THREE.SkinnedMesh {
  const { rows, cols } = mask, step = far ? 2 : 1, some = (n: number) => { const o: number[] = []; for (let i = 0; i < n - 1; i += step) o.push(i); o.push(n - 1); return o; };
  const R = some(rows), C = some(cols), w = C.length, n = R.length * w, pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), index: number[] = [];
  R.forEach((r, y) => C.forEach((c, x) => { const i = y * w + x, q = (r * cols + c) * 3; for (let k = 0; k < 3; k++) { pos[i * 3 + k] = mask.points[q + k]; nor[i * 3 + k] = mask.normals[q + k]; } uv[i * 2] = c / (cols - 1); uv[i * 2 + 1] = r / (rows - 1); }));
  const long = (a: number, b: number) => Math.hypot(pos[a * 3] - pos[b * 3], pos[a * 3 + 1] - pos[b * 3 + 1], pos[a * 3 + 2] - pos[b * 3 + 2]);
  for (let y = 0; y < R.length - 1; y++) for (let x = 0; x < w - 1; x++) { const a = y * w + x, b = a + 1, c = a + w, d = c + 1; if (long(b, c) < long(a, d)) index.push(a, c, b, b, c, d); else index.push(a, c, d, a, d, b); }
  const g = new THREE.BufferGeometry(), bone = headOf(on);
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(index);
  g.applyMatrix4(toHead(on).invert());
  const si = new Uint16Array(n * 4), sw = new Float32Array(n * 4); for (let i = 0; i < n; i++) { si[i * 4] = bone; sw[i * 4] = 1; }
  g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
  const mat = (on.material as THREE.MeshStandardMaterial).clone(); mat.name = 'face'; mat.map = mask.paint; mat.emissiveMap = null; mat.userData = {};
  const face = new THREE.SkinnedMesh(g, mat); face.name = 'Face'; face.userData.on = on.material; face.bind(on.skeleton, on.bindMatrix); return face;
}
const headOf = (m: THREE.SkinnedMesh) => m.skeleton.bones.findIndex(b => b.name === 'head');
/** Moustaches (and the dwarves' beards under them) were hung for the old, longer noses: how far down and back they go to sit under these, in a human head's measure. */
const LOWER: Partial<Record<string, [RegExp, number, number]>> = { gnome: [/^Race_Hair/, 0.07, 0.045], dwarf: [/^Race_Beard/, 0.055, 0.03] };
function lower(m: THREE.SkinnedMesh, down: number, back: number, size: number, find: boolean) {
  if (headOf(m) < 0) return;
  const by = toHead(m), home = by.clone().invert(), p = m.geometry.getAttribute('position'), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size));
  let move = at.map((_, i) => i);
  if (find) { // (a mob is all one mesh: his moustache is its two loose parts that start under the nose and run out to the cheeks)
    move = []; const box = new THREE.Box3();
    for (const l of partsOf(at, m.geometry.getIndex()!)) {
      box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]);
      const { min, max } = box, wide = Math.max(max.x, -min.x), over = Math.min(max.x, -min.x);
      if (min.z > 0.35 && max.y > 0.25 && max.y < 0.34 && wide > 0.23 && wide < 0.38 && over > -0.02 && over < 0.03) move.push(...l);
    }
  }
  if (!move.length) return;
  const moved = new Float32Array(p.count * 3), g = m.geometry = m.geometry.clone(); for (let i = 0; i < p.count; i++) moved.set([p.getX(i), p.getY(i), p.getZ(i)], i * 3);
  for (const i of move) { const v = at[i]; v.y -= down; v.z -= back; v.multiplyScalar(size).applyMatrix4(home).toArray(moved, i * 3); }
  g.setAttribute('position', new THREE.BufferAttribute(moved, 3));
}
const toHead = (m: THREE.SkinnedMesh) => m.skeleton.boneInverses[headOf(m)].clone().multiply(m.bindMatrix);

/** A townsman's or mob's face joined to his body, so he's drawn in as few goes as before he had one: its points say where they are on the
 *  face's painting (`faceUv`), which the body's material then has beside its own atlas. After his parts are joined (bodies.ts). */
export function meld(scene: THREE.Object3D) {
  scene.updateMatrixWorld(true);
  const all: THREE.SkinnedMesh[] = []; scene.traverse(o => { if ((o as THREE.SkinnedMesh).isSkinnedMesh) all.push(o as THREE.SkinnedMesh); });
  for (const face of all.filter(m => m.name === 'Face')) {
    let by: THREE.Matrix4 | null = null;
    const body = all.find(m => m !== face && m.material === face.userData.on && m.matrixWorld.equals(face.matrixWorld) && (by = between(m, face)));
    if (!body) continue; // (drawn by itself, then)
    const a = plain(body.geometry, new THREE.Matrix4()), b = plain(face.geometry, by!), n = b.getAttribute('position').count, uv = b.getAttribute('uv'), on = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { on[i * 3] = uv.getX(i); on[i * 3 + 1] = uv.getY(i); on[i * 3 + 2] = 1; }
    a.setAttribute('faceUv', new THREE.BufferAttribute(new Float32Array(a.getAttribute('position').count * 3), 3)); b.setAttribute('faceUv', new THREE.BufferAttribute(on, 3));
    for (const [name, at] of Object.entries(a.attributes)) if (!b.getAttribute(name)) b.setAttribute(name, new THREE.BufferAttribute(new Float32Array(n * at.itemSize).fill(name === 'color' ? 1 : 0), at.itemSize));
    for (const name of Object.keys(b.attributes)) if (!a.getAttribute(name)) b.deleteAttribute(name);
    const g = mergeGeometries([a, b]); if (!g) continue;
    const mat = (body.material as THREE.Material).clone(); mat.userData.face = { ...(face.material as THREE.Material).userData.face as FaceLook, inBody: true };
    body.geometry = g; body.material = mat; face.removeFromParent();
  }
}

/** What the mask takes the place of taken off a mesh: every triangle with all its corners among the old face's. How many went, and where
 *  some of them were on the atlas. */
function bareOf(m: THREE.SkinnedMesh, old: Set<number>): { gone: number; at: number[] } {
  if (headOf(m) < 0) return { gone: 0, at: [] };
  const g = m.geometry, p = g.getAttribute('position'), uv = g.getAttribute('uv') as THREE.BufferAttribute | undefined /* (what only glows may have none) */, x = g.getIndex()!, by = toHead(m), v = new THREE.Vector3(), keep: number[] = [], at: number[] = [], big: number[] = [], w = new THREE.Vector3(), o = new THREE.Vector3();
  const is = Uint8Array.from({ length: p.count }, (_, i) => { v.fromBufferAttribute(p, i).applyMatrix4(by).multiplyScalar(FINE); return Math.max(Math.abs(v.x), Math.abs(v.y), Math.abs(v.z)) < 500 && old.has(cube(Math.floor(v.x), Math.floor(v.y), Math.floor(v.z))) ? 1 : 0; });
  for (let i = 0; i < x.count; i += 3) {
    const a = x.getX(i), b = x.getX(i + 1), c = x.getX(i + 2);
    if (!(is[a] && is[b] && is[c])) keep.push(a, b, c); else { v.fromBufferAttribute(p, a); big.push(w.fromBufferAttribute(p, b).sub(v).cross(o.fromBufferAttribute(p, c).sub(v)).length()); at.push(uv ? (uv.getX(a) + uv.getX(b) + uv.getX(c)) / 3 : 0, uv ? (uv.getY(a) + uv.getY(b) + uv.getY(c)) / 3 : 0); }
  }
  const gone = big.length;
  if (gone) { const c = g.clone(); c.setIndex(keep); m.geometry = c; }
  // Some of them, spread evenly over what went, so most are of its skin and not its eyes and brows. (As places on the picture itself, from its top left: a tribe's coat is laid out the same.)
  const map = (m.material as THREE.MeshStandardMaterial).map, q = new THREE.Vector2(), on: number[] = []; if (map?.matrixAutoUpdate) map.updateMatrix();
  const all = big.reduce((n, a) => n + a, 0); let sum = 0, next = 0;
  for (let i = 0; i < at.length; i += 2) { sum += big[i / 2] / all; if (sum < next) continue; while (next <= sum) next += 1 / 48; q.set(at[i], at[i + 1]); if (map) q.applyMatrix3(map.matrix); on.push(q.x, map?.flipY ? 1 - q.y : q.y); }
  return { gone, at: on };
}

/** The colours of a picture at these places (sRGB, 0 to 255 each). */
function coloursAt(map: THREE.Texture | null, at: number[]): number[][] {
  if (!map?.image) return [];
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const ctx = c.getContext('2d', { willReadFrequently: true })!, out: number[][] = [];
  ctx.drawImage(map.image as CanvasImageSource, 0, 0, 128, 128); const d = ctx.getImageData(0, 0, 128, 128).data, px = (v: number) => Math.min(127, Math.max(0, Math.floor(v * 128)));
  for (let i = 0; i < at.length; i += 2) { const o = (px(at[i + 1]) * 128 + px(at[i])) * 4; out.push([d[o], d[o + 1], d[o + 2]]); }
  return out;
}
const middle = (l: number[]) => l.sort((a, b) => a - b)[l.length >> 1];
function glowOf(m: THREE.MeshStandardMaterial, at: number[]): number[] {
  const c = coloursAt(m.emissiveMap ?? m.map, at), e = m.emissive, l = c.length ? new THREE.Color().setRGB(middle(c.map(q => q[0])) / 255, middle(c.map(q => q[1])) / 255, middle(c.map(q => q[2])) / 255, THREE.SRGBColorSpace) : new THREE.Color(1, 1, 1);
  if (Math.max(e.r, e.g, e.b) > 0) l.multiply(e); return l.multiplyScalar(1 / Math.max(0.01, l.r, l.g, l.b)).toArray();
}
/** A face's skin brought to its wearer's own (an ice troll's, a fel orc's, a ghost's), told from the atlas the rest of him is painted
 *  from: ask again when he's given another (a tribe's or a rare's coat). */
export function complexion(mat: THREE.Material, map: THREE.Texture | null) {
  const f = mat.userData.face as FaceLook, c = coloursAt(map, f.at); if (!c.length) return;
  const his = new THREE.Color().setRGB(middle(c.map(q => q[0])) / 255, middle(c.map(q => q[1])) / 255, middle(c.map(q => q[2])) / 255, THREE.SRGBColorSpace), theirs = new THREE.Color(f.skin);
  const by = [his.r / theirs.r, his.g / theirs.g, his.b / theirs.b]; f.by = by.every(k => Math.abs(k - 1) < 0.22) ? undefined : by.map(k => Math.min(3, k));
}
/** (On a face's material, as plain numbers, so a copy of it keeps them.) `of`: which painting; `inBody`: drawn with the body, by `meld`; `at`: where the old skin was on the atlas; `by`: how his skin
 *  differs from his race's; `eyes`: the colour his shine, if not his race's. */
export interface FaceLook { of: string; inBody?: boolean; shine: boolean; skin: string; at: number[]; by?: number[]; eyes?: number[] }

/** A mesh's loose parts, each the points in it: points at one place are one, and triangles join them. */
function partsOf(at: THREE.Vector3[], x: THREE.BufferAttribute): Iterable<number[]> {
  const places = new Map<string, number>(), up: number[] = [], id = at.map(q => { const k = `${Math.round(q.x * 800)},${Math.round(q.y * 800)},${Math.round(q.z * 800)}`; let n = places.get(k); if (n === undefined) { places.set(k, n = up.length); up.push(n); } return n; });
  const part = (i: number) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let i = 0; i < x.count; i += 3) for (const k of [1, 2]) up[part(id[x.getX(i + k)])] = part(id[x.getX(i)]);
  const parts = new Map<number, number[]>(); id.forEach((n, i) => { const r = part(n); if (!parts.has(r)) parts.set(r, []); parts.get(r)!.push(i); });
  return parts.values();
}
/** Which way the hair runs, for each point of a hero's head, beard and braids: how far it is out from the middle of its lock (or of
 *  the head, for what covers it), how far down, and how many times the tile (scripts/faces/hair.py) goes round (`HAIR`). */
function strands(heads: THREE.SkinnedMesh[], size: number) {
  const v = new THREE.Vector3(), copies = new Map<THREE.Material, THREE.Material>();
  for (const m of heads) {
    if (headOf(m) < 0) continue;
    const g = m.geometry = m.geometry.clone(), p = g.getAttribute('position'), x = g.getIndex()!, by = toHead(m), from = m.material as THREE.Material, at = Array.from({ length: p.count }, (_, i) => v.fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size).clone());
    const parts = partsOf(at, x);
    const run = new Float32Array(p.count * 4);
    for (const l of parts) flow(l, at, run);
    g.setAttribute('hairAt', new THREE.BufferAttribute(run, 4));
    if (!copies.has(from)) { const c = from.clone(); c.userData.hair = true; copies.set(from, c); } // (its own: the body's is painted from the same atlas)
    m.material = copies.get(from)!;
  }
}
/** One loose part's: `l` its points, `at` all the points' places. */
function flow(l: number[], at: THREE.Vector3[], run: Float32Array) {
  const box = new THREE.Box3(); for (const i of l) box.expandByPoint(at[i]);
  const s = box.getSize(new THREE.Vector3());
  if (s.x > 0.5 && box.max.y > 0.55) { // (what covers the head: out from the crown, then down)
    for (const i of l) { const { x, y, z } = at[i], out = Math.hypot(x, z + 0.05), over = Math.atan2(out, Math.max(0, y - 0.32)); run.set([x, z + 0.05, (over * 0.4 + Math.max(0, 0.32 - y)) + 0.55, 2], i * 4); }
    return;
  }
  // A lock, a braid's knot, a beard: along its longest way (a knot's is askew, this way and that down the braid), round the line down its middle.
  const mid = box.getCenter(new THREE.Vector3()), long = new THREE.Vector3(0, 1, 0), q = new THREE.Vector3(), r = new THREE.Vector3();
  if (Math.max(s.x, s.y, s.z) < 1.5 * Math.min(s.x, s.y, s.z) && s.y < 0.3) long.set(Math.floor(mid.y / Math.max(0.04, s.y * 0.8)) % 2 ? 0.8 : -0.8, 1, 0).normalize();
  else for (let k = 0; k < 12; k++) { r.set(0, 0, 0); for (const i of l) { q.copy(at[i]).sub(mid); r.addScaledVector(q, q.dot(long)); } if (r.lengthSq() > 1e-12) long.copy(r).normalize(); }
  if (long.y > 0) long.negate();
  const e = new THREE.Vector3(Math.abs(long.x) > 0.8 ? 0 : 1, 0, Math.abs(long.x) > 0.8 ? 1 : 0).addScaledVector(long, -(Math.abs(long.x) > 0.8 ? long.z : long.x)).normalize(), f = new THREE.Vector3().crossVectors(long, e);
  const far = l.map(i => q.copy(at[i]).sub(mid).dot(long)), lo = Math.min(...far), hi = Math.max(...far), B = 7, sum = Array.from({ length: B }, () => new THREE.Vector4());
  l.forEach((i, k) => { const b = Math.min(B - 1, Math.floor((far[k] - lo) / Math.max(1e-6, hi - lo) * B)); q.copy(at[i]); sum[b].add(new THREE.Vector4(q.x, q.y, q.z, 1)); });
  const line = sum.map(c => (c.w ? new THREE.Vector3(c.x, c.y, c.z).divideScalar(c.w) : null)), near = (b: number) => { for (let d = 0; d < B; d++) { const c = line[b - d] ?? line[b + d]; if (c) return c; } return mid; };
  let wide = 0; const outs = l.map((i, k) => {
    const t = (far[k] - lo) / Math.max(1e-6, hi - lo) * B - 0.5, b = Math.max(0, Math.min(B - 2, Math.floor(t))); r.copy(near(b)).lerp(near(b + 1), Math.max(0, Math.min(1, t - b)));
    q.copy(at[i]).sub(r); const o = [q.dot(e), q.dot(f)]; wide += Math.hypot(o[0], o[1]) / l.length; return o;
  });
  const lanes = Math.max(1, Math.round(wide * 6)), step = lanes / Math.max(0.25, wide * 2 * Math.PI);
  l.forEach((i, k) => run.set([outs[k][0], outs[k][1], (far[k] - lo) * Math.min(step, 1.6) + mid.x * 3.1 + mid.z * 1.7, lanes], i * 4));
}
let hairTile: THREE.Texture | undefined, hairComing: Promise<unknown> | undefined;
/** The hair's tile, got ready with the first hero's face. (Offline without it, the hair is painted in the tile's own middle shade.) */
function hairReady() {
  return hairComing ??= new THREE.TextureLoader().loadAsync(asset('models/faces/hair.webp')).then(t => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.flipY = false; t.anisotropy = 4; hairTile = t; }, () => { hairComing = undefined; });
}
const PLAIN = new THREE.DataTexture(new Uint8Array([144, 128, 128, 255]), 1, 1); PLAIN.needsUpdate = true;
/** Hair painted in locks and lit as they stand, each its own shade, with a band of light round the head. Only on the hair's own squares of
 *  the atlas, and the dark one under a fringe, which was the old eyes' black. (Put into a figure's painted material: paint.ts.) */
export const HAIR = {
  uniforms: () => ({ tHair: { value: hairTile ?? PLAIN } }),
  vertexHead: 'attribute vec4 hairAt;\nvarying vec4 vHair;', vertex: 'vHair = hairAt;', head: 'varying vec4 vHair;\nuniform sampler2D tHair;\nvec2 hairLean = vec2(0.0); float isHair = 0.0;',
  body: `
  vec2 cell = floor(vMapUv * vec2(8.0, 4.0));
  if (cell == vec2(1.0, 0.0) || cell == vec2(2.0, 0.0) || (cell.y == 3.0 && cell.x < 2.0)) {
    float turn = atan(vHair.x, vHair.y) / 6.2831853, other = fract(turn), across = fwidth(turn) <= fwidth(other) + 1e-6 ? turn : other;
    vec2 on = vec2(across * vHair.w, vHair.z), dx = dFdx(on), dy = dFdy(on);
    vec3 lay = texture2D(tHair, on).rgb, base = cell.y == 3.0 ? texture2D(map, (cell + 0.5) / vec2(8.0, 4.0), 4.0).rgb : cell.x == 2.0 ? texture2D(map, vec2(0.1875, 0.2)).rgb * 0.45 : diffuseColor.rgb;
    float cut = cell.x == 2.0 ? 1.0 : smoothstep(-0.2, -0.6, vFigN.y); lay = mix(lay, vec3(0.45, 0.5, 0.5), cut); // (the underside of a fringe: the locks' cut ends)
    base = max(base, vec3(0.034, 0.027, 0.024)); // (black hair is only very dark, or its locks are lost)
    float k = lay.r * 1.9 - 0.02 + (lay.b - 0.5) * 0.45; isHair = 1.0 - cut; hairLean = vec2(texture2D(tHair, on + dx).g, texture2D(tHair, on + dy).g) - lay.g;
    diffuseColor.rgb = base * mix(mix(vec3(0.75, 0.6, 0.62), vec3(1.0), smoothstep(0.15, 0.95, k)) * k, vec3(k), 0.35) + vec3(0.03, 0.028, 0.034) * smoothstep(0.5, 0.95, lay.r);
  }`,
  relief: `
  if (isHair > 0.01) {
    vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), r1 = cross(sy, normal), r2 = cross(normal, sx); float dt = dot(sx, r1);
    vec3 lean = sign(dt) * (hairLean.x * r1 + hairLean.y * r2) * 0.011 * isHair; normal = normalize(abs(dt) * normal - lean);
  }`,
};
/** A painted face's own shader: the eyes told by the painting's alpha, shining if they do; the skin brought to its wearer's (paint.ts). */
export const FACE = {
  uniforms: (f: FaceLook) => ({ tFace: { value: paints.get(f.of) ?? null }, uSkinBy: { value: new THREE.Vector3(...(f.by ?? [1, 1, 1])) }, uEyes: { value: new THREE.Vector4(...(f.eyes ?? [1, 1, 1]), f.eyes ? 1 : 0) }, uShine: { value: f.shine ? 1.25 : 0 } }),
  head: 'uniform vec3 uSkinBy; uniform vec4 uEyes; uniform float uShine;\nfloat eyeshine = 0.0;',
  body: `eyeshine = clamp((1.0 - diffuseColor.a) * 1.28, 0.0, 1.0); diffuseColor.a = opacity; diffuseColor.rgb *= mix(uSkinBy, vec3(1.0), eyeshine);
    diffuseColor.rgb = mix(diffuseColor.rgb, uEyes.rgb * (0.45 + 0.7 * dot(diffuseColor.rgb, vec3(0.333))), eyeshine * uEyes.a);`,
  // (in a body's own material: which points are the face's, and their colour off its painting)
  vertexIn: 'attribute vec3 faceUv;\nvarying vec3 vFaceUv;', vertexAt: 'vFaceUv = faceUv;', headIn: 'varying vec3 vFaceUv;\nuniform sampler2D tFace;',
  mapIn: '\n  float isFace = step(0.5, vFaceUv.z); vec4 facePaint = texture2D(tFace, vFaceUv.xy); diffuseColor = mix(diffuseColor, vec4(facePaint.rgb, facePaint.a), isFace);',
  glow: 'totalEmissiveRadiance += diffuseColor.rgb * eyeshine * uShine;',
};
