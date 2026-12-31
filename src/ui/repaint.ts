// A piece of armour in other colours (bosses' armour of no set: armourSkins.ts), as WoW recolours one model for many
// items: the paint its own triangles use is sorted into its three colours, the one covering most first, and each is
// painted over in the new one, as much lighter or darker than its middle as it was. Once per look, as it's first worn, at
// half the atlas's size (a piece of the tailor's: `resewn`).
import * as THREE from 'three';
import { capeIn } from './cloak';

const W = 512, H = 256, ACROSS = 8, DOWN = 4; // (every atlas is 8 swatches by 4)
type RGB = [number, number, number];
const lum = (r: number, g: number, b: number) => r * 0.3 + g * 0.55 + b * 0.15;
/** Where a colour lies for sorting: its hue and strength mostly, its lightness less. */
const place = (r: number, g: number, b: number): RGB => { const l = lum(r, g, b), k = 1 / (l + 0.25); return [(r - l) * k * 1.6, (b - l) * k * 1.6, l * 0.35]; };
const far = (a: RGB, b: RGB) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2;

/** A part with the cape that's been taken off it (capes.ts), cut finer as it would be to blow about: every colour's share is what it was. */
function wholeOf(m: THREE.Mesh): THREE.BufferGeometry {
  const g = (m.geometry.userData.whole as (() => THREE.BufferGeometry) | undefined)?.(); if (!g) return m.geometry;
  capeIn(g, (m as THREE.SkinnedMesh).skeleton?.bones.findIndex(b => b.name === 'chest') ?? -1); return g;
}
/** How much of the piece each swatch covers. */
function swatches(meshes: THREE.Mesh[]): number[] {
  const out = new Array<number>(ACROSS * DOWN).fill(0), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (const m of meshes) {
    if (!m.geometry.getAttribute('uv')) continue; // (light)
    const g = wholeOf(m), p = g.getAttribute('position'), uv = g.getAttribute('uv'), idx = g.getIndex(), n = idx ? idx.count : p.count, at = (i: number) => (idx ? idx.getX(i) : i);
    for (let i = 0; i < n; i += 3) {
      const [x, y, z] = [at(i), at(i + 1), at(i + 2)];
      a.fromBufferAttribute(p, x); b.fromBufferAttribute(p, y).sub(a); c.fromBufferAttribute(p, z).sub(a);
      const u = (uv.getX(x) + uv.getX(y) + uv.getX(z)) / 3, v = (uv.getY(x) + uv.getY(y) + uv.getY(z)) / 3, col = Math.floor((u - Math.floor(u)) * ACROSS), row = Math.floor((v - Math.floor(v)) * DOWN);
      out[row * ACROSS + col] += b.cross(c).length();
    }
  }
  return out;
}

/** Whether a swatch is the near-black of a helm's inside. */
const black = (d: Uint8ClampedArray) => { let s = 0; for (let o = 0; o < d.length; o += 4) s += lum(d[o], d[o + 1], d[o + 2]); return s / (d.length / 4) < 23; };

const done = new Map<string, THREE.Texture>();
type Spot = { at: RGB; l: number; k: number };
/** Sorts a piece's paint (`pts`, each weighing `k`) into as many colours as `to` has, from the middle of `first`, and gives what paints a pixel over in them. */
function dyer(pts: Spot[], first: Spot[], to: RGB[]): (d: Uint8ClampedArray, o: number) => void {
  // The middles: the heaviest paint's, then again and again whatever's furthest from those there are (not a speck, and not
  // only the same paint in more or less light).
  const mean = (ps: Spot[]): RGB => { const s = ps.reduce((q, p) => q + p.k, 0) || 1; return [0, 1, 2].map(i => ps.reduce((q, p) => q + p.at[i] * p.k, 0) / s) as RGB; };
  const mids: RGB[] = [mean(first)];
  while (mids.length < to.length) {
    const next = pts.reduce((best, p) => { const d = Math.min(...mids.map(m => far(p.at, m))), s = d > 0.014 ? d * Math.sqrt(p.k) : 0; return s > best.s ? { s, at: p.at } : best; }, { s: 0, at: mids[0] });
    if (!next.s) break;
    mids.push(next.at);
  }
  const each = mids.map((_, i) => i);
  let own: number[] = [];
  const nearest = (at: RGB) => { let b = 0, d = Infinity; for (const i of each) { const e = far(at, mids[i]); if (e < d) { d = e; b = i; } } return b; };
  for (let n = 0; n < 6; n++) { own = pts.map(p => nearest(p.at)); for (const i of each) { const mine = pts.filter((_, j) => own[j] === i); if (mine.length) mids[i] = mean(mine); } }
  const weight = each.map(i => pts.reduce((q, p, j) => q + (own[j] === i ? p.k : 0), 0)), order = [...each].sort((a, b) => weight[b] - weight[a]);
  const mid = each.map(i => { const ls = pts.filter((_, j) => own[j] === i).sort((a, b) => a.l - b.l); let s = 0; for (const p of ls) { s += p.k; if (s >= weight[i] / 2) return Math.max(0.06, p.l); } return 0.3; });
  const paint = each.map(i => to[order.indexOf(i)]);
  return (d, o) => {
    const r = d[o] / 255, gr = d[o + 1] / 255, b = d[o + 2] / 255, at = place(r, gr, b), l = lum(r, gr, b);
    const e = mids.map(m => 1 / (far(at, m) + 0.0015) ** 2), sum = e.reduce((x, y) => x + y, 0);
    for (let c = 0; c < 3; c++) {
      let v = 0;
      for (const j of each) { const k = l / mid[j], p = paint[j][c]; v += e[j] * (k <= 1 ? p * (0.12 + 0.88 * k) : p + (1 - p) * Math.min(1, (k - 1) * 0.4)); }
      d[o + c] = Math.min(255, v / sum * 255);
    }
  };
}
const rgbs = (colours: string) => colours.split(' ').map(s => [0, 2, 4].map(i => parseInt(s.slice(i, i + 2), 16) / 255) as RGB);

/** The same for a piece the tailor painted (scripts/suits/): its sheet is a picture of the whole suit, not swatches, so only the squares of it
 *  this piece is cut from are sorted and painted over, and kept at full size: the rest of the sheet is left out. */
function resewn(from: THREE.Texture, src: CanvasImageSource & { width: number; height: number }, meshes: THREE.Mesh[], colours: string): THREE.Texture {
  const Q = 16, across = Math.ceil(src.width / Q), down = Math.ceil(src.height / Q), used = new Uint8Array(across * down);
  let [x0, y0, x1, y1] = [across, down, 0, 0];
  for (const m of meshes) {
    const uv = m.geometry.getAttribute('uv'), idx = m.geometry.getIndex(); if (!uv) continue; // (light)
    const n = idx ? idx.count : uv.count, at = (i: number) => (idx ? idx.getX(i) : i);
    for (let i = 0; i < n; i += 3) {
      const u = [0, 1, 2].map(k => uv.getX(at(i + k)) * src.width / Q), v = [0, 1, 2].map(k => uv.getY(at(i + k)) * src.height / Q), to = (a: number, n: number) => Math.max(0, Math.min(n - 1, Math.floor(a)));
      const [a, b, c, d] = [to(Math.min(...u) - 0.2, across), to(Math.min(...v) - 0.2, down), to(Math.max(...u) + 0.2, across), to(Math.max(...v) + 0.2, down)];
      for (let y = b; y <= d; y++) for (let x = a; x <= c; x++) used[y * across + x] = 1;
      x0 = Math.min(x0, a); y0 = Math.min(y0, b); x1 = Math.max(x1, c + 1); y1 = Math.max(y1, d + 1);
    }
  }
  if (x1 <= x0) return from;
  const w = (x1 - x0) * Q, h = (y1 - y0) * Q, cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const g = cv.getContext('2d', { willReadFrequently: true })!; g.drawImage(src, -x0 * Q, -y0 * Q);
  const px = g.getImageData(0, 0, w, h), d = px.data, pts: Spot[] = [], on = (x: number, y: number) => used[(y0 + (y >> 4)) * across + x0 + (x >> 4)];
  const step = Math.max(5, Math.round(Math.sqrt(w * h / 4000)));
  for (let y = 2; y < h; y += step) for (let x = 2; x < w; x += step) { const o = (y * w + x) * 4; if (!on(x, y) || !d[o + 3]) continue; const r = d[o] / 255, gr = d[o + 1] / 255, b = d[o + 2] / 255, l = lum(r, gr, b); if (l > 0.03) pts.push({ at: place(r, gr, b), l, k: 1 }); }
  if (!pts.length) return from;
  // (The first middle is the commonest paint: the fullest box of a coarse sorting.)
  const boxes = new Map<string, Spot[]>(); for (const p of pts) { const k = p.at.map(v => Math.round(v * 4)).join(), b = boxes.get(k); if (b) b.push(p); else boxes.set(k, [p]); }
  const over = dyer(pts, [...boxes.values()].reduce((a, b) => b.length > a.length ? b : a), rgbs(colours));
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (on(x, y)) over(d, (y * w + x) * 4);
  g.putImageData(px, 0, 0);
  const t = new THREE.CanvasTexture(cv);
  t.flipY = from.flipY; t.colorSpace = from.colorSpace; t.channel = from.channel; t.anisotropy = from.anisotropy;
  t.repeat.set(src.width / w, src.height / h); t.offset.set(-x0 * Q / w, -y0 * Q / h);
  return t;
}

/** `from`'s paint in `colours` (three, as rrggbb: main, second, trim) where `meshes`, one piece (a `helm`: the dark inside it stays dark), use it. Kept by `key`. */
export function repainted(key: string, from: THREE.Texture, meshes: THREE.Mesh[], colours: string, helm = false): THREE.Texture {
  const had = done.get(key); if (had) return had;
  const src = from.image as (CanvasImageSource & { width: number; height: number }) | undefined;
  if (!src?.width) return from; // (not in yet)
  if (src.height > src.width) { const t = resewn(from, src, meshes, colours); done.set(key, t); return t; }
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const g = cv.getContext('2d', { willReadFrequently: true })!; g.drawImage(src, 0, 0, W, H);
  const use = swatches(meshes), all = use.reduce((x, y) => x + y, 0) || 1, w = W / ACROSS, h = H / DOWN;
  const to = rgbs(colours);
  // What's on the piece: a grid of points from every swatch it uses, weighing what the swatch covers.
  const boxes = use.map((k, i) => ({ k: k / all, px: k > all * 0.002 ? g.getImageData((i % ACROSS) * w, Math.floor(i / ACROSS) * h, w, h) : null, i })).filter(b => b.px && !(helm && black(b.px.data)));
  const pts: Spot[] = [];
  for (const { k, px } of boxes) for (let y = 3; y < h; y += 5) for (let x = 3; x < w; x += 5) { const o = (y * w + x) * 4, d = px!.data, r = d[o] / 255, gr = d[o + 1] / 255, b = d[o + 2] / 255; pts.push({ at: place(r, gr, b), l: lum(r, gr, b), k }); }
  const top = Math.max(...boxes.map(b => b.k)), over = dyer(pts, pts.filter(p => p.k === top), to);
  for (const { px, i } of boxes) { const d = px!.data; for (let o = 0; o < d.length; o += 4) over(d, o); g.putImageData(px!, (i % ACROSS) * w, Math.floor(i / ACROSS) * h); }
  const t = new THREE.CanvasTexture(cv);
  t.flipY = from.flipY; t.colorSpace = from.colorSpace; t.wrapS = from.wrapS; t.wrapT = from.wrapT; t.channel = from.channel; t.anisotropy = from.anisotropy;
  done.set(key, t);
  return t;
}
