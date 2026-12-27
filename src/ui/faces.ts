// Everyone's face (Steve 2026-12-27: "Improve face models. They need a lot more texture and definition"): a finely sculpted,
// painted mask for each race's men and women (public/models/faces/, made by scripts/faces/faces.py), laid over KayKit's
// flat one as a figure loads. It goes on whoever stands on a player's body, hero, boss or townsman, so a race has the one
// face everywhere; change it in scripts/faces/looks.py, never on one figure. The old head keeps its hair and ears, its
// shape and its helms: only its flat face, bead eyes, brows and nose are taken off.
import * as THREE from 'three';
import { asset } from './asset';

interface Mask { rows: number; cols: number; points: Float32Array; normals: Float32Array; old: Set<number>; paint: THREE.Texture }
/** The faces there are: how big each race's head is beside a human's (`size`, scripts/faces/looks.py), its skin's middle shade on its
 *  own atlas (what a boss's own complexion is told by), and whether its eyes shine. */
const RACES: Record<string, { size: number; skin: string; shine?: boolean }> = {
  human: { size: 1, skin: '#f6c19d' }, dwarf: { size: 1, skin: '#daa587' }, nightelf: { size: 1, skin: '#a58ad3', shine: true }, draenei: { size: 1, skin: '#8d9edf', shine: true }, deathless: { size: 1, skin: '#b2b1bd', shine: true },
  bloodelf: { size: 1, skin: '#ebbea2', shine: true }, highelf: { size: 1, skin: '#e6bea6', shine: true }, gnome: { size: 1.25, skin: '#e6bdab' }, orc: { size: 0.74, skin: '#688b3a' }, troll: { size: 0.76, skin: '#66a4c3' }, tauren: { size: 0.93, skin: '#50331f' },
};
const masks = new Map<string, Promise<Mask | null>>();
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
      paint.flipY = false; paint.colorSpace = THREE.SRGBColorSpace; paint.anisotropy = 4;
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
  const own = skins.filter(m => named(m) || named(m.parent)), heads = own.length ? own : skins, mask = heads.length ? await fetchMask(race, woman) : null;
  if (!mask) return;
  if (own.length && !far) strands([...own.filter(m => !/Hooded/.test(m.name + m.parent?.name)), ...skins.filter(m => /^Race_(Beard|Hair|Brow)/.test(m.name))], kind.size);
  if (race === 'gnome') for (const m of skins) if (/^Race_Ear/.test(m.name)) fleshEars(m);
  // A face for each head (the bare one and the hooded one), whatever materials it's in.
  for (const host of new Set(heads.map(m => (named(m.parent) ? m.parent! : own.length ? m : scene)))) {
    const parts = heads.filter(m => m === host || m.parent === host || !own.length), off = parts.map(m => bareOf(m, mask.old));
    if (off.reduce((n, o) => n + o.gone, 0) < 60) continue; // (a shut helm, or a head of its own)
    const shines = (i: number) => /_glow/.test((parts[i].material as THREE.Material).name), order = parts.map((_, i) => i).sort((a, b) => +shines(a) - +shines(b) || off[b].gone - off[a].gone), on = parts[order[0]], face = maskOf(mask, on, far), mat = face.material as THREE.Material;
    mat.userData.face = { shine: !!kind.shine, skin: kind.skin, at: off[order[0]].at };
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
  const face = new THREE.SkinnedMesh(g, mat); face.name = 'Face'; face.bind(on.skeleton, on.bindMatrix); return face;
}
const headOf = (m: THREE.SkinnedMesh) => m.skeleton.bones.findIndex(b => b.name === 'head');
const toHead = (m: THREE.SkinnedMesh) => m.skeleton.boneInverses[headOf(m)].clone().multiply(m.bindMatrix);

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
/** (On a face's material, as plain numbers, so a copy of it keeps them.) `at`: where the old skin was on the atlas; `by`: how his skin
 *  differs from his race's; `eyes`: the colour his shine, if not his race's. */
export interface FaceLook { shine: boolean; skin: string; at: number[]; by?: number[]; eyes?: number[] }

/** The gnomes' ears, all painted from the very foot of their square of the atlas, near black: put on the skin's, light at the tip. */
function fleshEars(m: THREE.Mesh) {
  const g = m.geometry.clone(), p = g.getAttribute('position'), map = (m.material as THREE.MeshStandardMaterial).map; if (map?.matrixAutoUpdate) map.updateMatrix();
  const back = (map?.matrix.clone() ?? new THREE.Matrix3()).invert(), q = new THREE.Vector2(), at = new Float32Array(p.count * 2);
  g.computeBoundingBox(); const { min, max } = g.boundingBox!;
  for (let i = 0; i < p.count; i++) { q.set(0.05, 0.04 + 0.12 * (max.y - p.getY(i)) / Math.max(1e-6, max.y - min.y)).applyMatrix3(back); at[i * 2] = q.x; at[i * 2 + 1] = q.y; }
  g.setAttribute('uv', new THREE.BufferAttribute(at, 2)); m.geometry = g;
}

/** Where each point of the head is, in a human head's measurements, for the hair to be painted by (`HAIR`). */
function strands(heads: THREE.SkinnedMesh[], size: number) {
  const v = new THREE.Vector3(), copies = new Map<THREE.Material, THREE.Material>();
  for (const m of heads) {
    if (headOf(m) < 0) continue;
    const p = m.geometry.getAttribute('position'), out = new Float32Array(p.count * 3), by = toHead(m), from = m.material as THREE.Material;
    for (let i = 0; i < p.count; i++) v.fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size).toArray(out, i * 3);
    m.geometry = m.geometry.clone(); m.geometry.setAttribute('headP', new THREE.BufferAttribute(out, 3));
    if (!copies.has(from)) { const c = from.clone(); c.userData.hair = true; copies.set(from, c); } // (its own: the body's is painted from the same atlas)
    m.material = copies.get(from)!;
  }
}
/** Hair painted in locks: they run out from the crown and fall, each its own shade, with a band of light round them. Only on the hair's
 *  own square of the atlas. (Put into a figure's painted material: paint.ts.) */
export const HAIR = {
  vertexHead: 'attribute vec3 headP;\nvarying vec3 vHeadP;', vertex: 'vHeadP = headP;', head: 'varying vec3 vHeadP;',
  body: `
  vec2 cell = floor(vMapUv * vec2(8.0, 4.0));
  if (cell == vec2(1.0, 0.0) || (cell.y == 3.0 && cell.x < 2.0)) {
    float up = vHeadP.y - 0.3, round = atan(vHeadP.x, vHeadP.z + 0.06), wob = texture2D(tPaintB, vHeadP.xy * 1.3 + vHeadP.z).g - 0.5, at = round + wob * 0.12;
    float lock = texture2D(tPaintB, vec2(at * 0.62, up * 0.13)).a - 0.44, fine = texture2D(tPaintB, vec2(at * 1.9, up * 0.3 + 0.4)).a - 0.44;
    float band = smoothstep(0.12, 0.0, abs(up - 0.31 - wob * 0.1 - lock * 0.16));
    diffuseColor.rgb *= max(0.25, 0.98 + lock * 0.8 + fine * 0.5) * (1.0 + band * (0.5 + fine * 1.0)); diffuseColor.rgb += band * 0.02;
  }`,
};
/** A painted face's own shader: the eyes told by the painting's alpha, shining if they do; the skin brought to its wearer's (paint.ts). */
export const FACE = {
  uniforms: (f: FaceLook) => ({ uSkinBy: { value: new THREE.Vector3(...(f.by ?? [1, 1, 1])) }, uEyes: { value: new THREE.Vector4(...(f.eyes ?? [1, 1, 1]), f.eyes ? 1 : 0) }, uShine: { value: f.shine ? 1.25 : 0 } }),
  head: 'uniform vec3 uSkinBy; uniform vec4 uEyes; uniform float uShine;\nfloat eyeshine = 0.0;',
  body: `eyeshine = clamp((1.0 - diffuseColor.a) * 1.28, 0.0, 1.0); diffuseColor.a = opacity; diffuseColor.rgb *= mix(uSkinBy, vec3(1.0), eyeshine);
    diffuseColor.rgb = mix(diffuseColor.rgb, uEyes.rgb * (0.45 + 0.7 * dot(diffuseColor.rgb, vec3(0.333))), eyeshine * uEyes.a);`,
  glow: 'totalEmissiveRadiance += diffuseColor.rgb * eyeshine * uShine;',
};
