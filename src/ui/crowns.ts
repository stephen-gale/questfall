// Which of a tree is its crown (Steve, 2026-12-28: glass leaves "look like the screen is buzzing"; the canopies to go altogether, the
// trunks to stay glass). The packs' trees name their leaves' material; the rest are one mesh, told apart here by shape and colour:
// the trunk is the tallest piece standing on the ground, and any piece of another colour than its bark is crown, whole.
import * as THREE from 'three';
import { leafy } from './paint';

type Part = { geometry: THREE.BufferGeometry; matrix: THREE.Matrix4; material: THREE.Material };
/** How far apart two colours are, however light or dark each is (0 to about 1), for a piece to be another stuff than the bark. */
const APART = 0.13;
/** How much of a tree's height up a piece may start and still stand on the ground. */
const FOOT = 0.1;

const pixels = new WeakMap<THREE.Texture, ImageData | null>();
/** A model's colour sheet, to be read. */
function read(t: THREE.Texture): ImageData | null {
  let d = pixels.get(t);
  if (d === undefined) {
    const img = t.image as (CanvasImageSource & { width: number; height: number }) | null, S = 128; d = null;
    if (img?.width) { const c = document.createElement('canvas'); c.width = c.height = S; const g = c.getContext('2d', { willReadFrequently: true })!; g.drawImage(img, 0, 0, S, S); d = g.getImageData(0, 0, S, S); }
    pixels.set(t, d);
  }
  return d;
}

interface Piece { lo: number; hi: number; x0: number; x1: number; z0: number; z1: number; c: [number, number, number] }
/** The pieces a part is made of (what shares a corner is one, unless it's another colour of a sheet), and which each vertex belongs to. */
function pieces(p: Part, all: Piece[]): Int32Array {
  const pos = p.geometry.getAttribute('position'), n = pos.count, up = new Int32Array(n), at = new Map<string, number>(), v = new THREE.Vector3();
  const uv = p.geometry.getAttribute('uv'), mat = p.material as THREE.MeshLambertMaterial, sheet = mat.map && uv ? read(mat.map) : null;
  const root = (k: number) => { while (up[k] !== k) k = up[k] = up[up[k]]; return k; };
  for (let k = 0; k < n; k++) { const key = `${Math.round(pos.getX(k) * 1e3)},${Math.round(pos.getY(k) * 1e3)},${Math.round(pos.getZ(k) * 1e3)}${sheet ? `,${Math.floor(uv.getX(k) * 16)}` : ''}`, same = at.get(key); if (same === undefined) at.set(key, up[k] = k); else up[k] = same; }
  const ix = p.geometry.index, m = ix ? ix.count : n, i = (k: number) => (ix ? ix.getX(k) : k);
  for (let t = 0; t < m; t += 3) { const a = root(i(t)); up[root(i(t + 1))] = a; up[root(i(t + 2))] = a; }
  const own = mat.color ?? new THREE.Color(1, 1, 1), col = p.geometry.getAttribute('color'), of = new Int32Array(n), by = new Map<number, number>(), c = new THREE.Color();
  for (let k = 0; k < n; k++) {
    const r = root(k); let q = by.get(r); if (q === undefined) { by.set(r, q = all.length); all.push({ lo: Infinity, hi: -Infinity, x0: Infinity, x1: -Infinity, z0: Infinity, z1: -Infinity, c: [0, 0, 0] }); }
    of[k] = q; const s = all[q], { x, y, z } = v.fromBufferAttribute(pos, k).applyMatrix4(p.matrix); s.lo = Math.min(s.lo, y); s.hi = Math.max(s.hi, y); s.x0 = Math.min(s.x0, x); s.x1 = Math.max(s.x1, x); s.z0 = Math.min(s.z0, z); s.z1 = Math.max(s.z1, z);
    c.copy(own); if (col) { c.r *= col.getX(k); c.g *= col.getY(k); c.b *= col.getZ(k); }
    if (sheet) {
      const u = uv.getX(k), w = uv.getY(k), S = sheet.width, o = (Math.min(S - 1, Math.floor((w - Math.floor(w)) * S)) * S + Math.min(S - 1, Math.floor((u - Math.floor(u)) * S))) * 4;
      c.r *= (sheet.data[o] / 255) ** 2.2; c.g *= (sheet.data[o + 1] / 255) ** 2.2; c.b *= (sheet.data[o + 2] / 255) ** 2.2;
    }
    s.c[0] += c.r; s.c[1] += c.g; s.c[2] += c.b;
  }
  return of;
}
const apart = (a: Piece, b: Piece) => { const s = a.c[0] + a.c[1] + a.c[2] + 1e-6, t = b.c[0] + b.c[1] + b.c[2] + 1e-6; return Math.hypot(a.c[0] / s - b.c[0] / t, a.c[1] / s - b.c[1] / t, a.c[2] / s - b.c[2] / t); };
/** Whether a piece is some bark's brown (a trunk standing in a planter or on a mound isn't the piece that stands on the ground). */
const bark = ({ c: [r, g, b] }: Piece) => { const s = r + g + b + 1e-6; return r > g && g >= b && r / s < 0.62 && b / s > 0.12; };

/** Which scenery is a tree with a crown to go (by its name and its model's), and what has a tree's name but isn't one, or is a whole place. */
const TREE = /tree|oak|pine|palm|birch|willow|cypress|yew|topiary|bamboo|(gold|red)great|^lm_ft_/, NOT = /avalonorchard|amberpine|stillpine|spine|pipetree|treecol|irontree|shrine|stump|log|dead|bare|burn/;
export const crowned = (name: string) => TREE.test(name) && !NOT.test(name);

/** Mark a tree's crown: each vertex's `crown` 1, its trunk's and boughs' 0. A bush, or anything else with no trunk to be left
 *  standing, isn't marked, so nothing solid is ever quite unseen. */
export function markCrown(list: Part[]): boolean {
  const mark = (g: THREE.BufferGeometry, is: (k: number) => boolean) => { const a = new Uint8Array(g.getAttribute('position').count); for (let k = 0; k < a.length; k++) a[k] = is(k) ? 1 : 0; g.setAttribute('crown', new THREE.BufferAttribute(a, 1)); };
  if (list.some(p => leafy(p.material))) {
    if (list.every(p => leafy(p.material) || p.material.name === 'Snow')) return false;
    for (const p of list) mark(p.geometry, () => leafy(p.material) || p.material.name === 'Snow');
    return true;
  }
  const all: Piece[] = [], of = list.map(p => pieces(p, all));
  const lo = Math.min(...all.map(s => s.lo)), high = Math.max(...all.map(s => s.hi)) - lo;
  const trunk = all.filter(s => s.lo < lo + high * FOOT).sort((a, b) => (b.hi - b.lo) - (a.hi - a.lo))[0];
  if (!trunk) return false;
  // (Or a great lump up in the air, for the few whose leaves are their bark's own colour.)
  const lump = (s: Piece) => s.lo > lo + high * 0.4 && Math.min(s.x1 - s.x0, s.z1 - s.z0) > high * 0.22 && s.hi - s.lo < Math.max(s.x1 - s.x0, s.z1 - s.z0);
  const crown = all.map(s => s !== trunk && s.hi > lo + high * 0.2 && (apart(s, trunk) > APART && !bark(s) || lump(s)));
  if (!crown.includes(true)) return false;
  list.forEach((p, n) => mark(p.geometry, k => crown[of[n][k]]));
  return true;
}
