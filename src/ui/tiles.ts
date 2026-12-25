// The painted tiles all the floors are made from (public/ground/, by scripts/ground-tiles.py): fetched once, kept as greys, and
// handed out three to a texture (ground.ts, paint.ts) or in a colour of their own (paths, cobbles, the capitals' paving).
import * as THREE from 'three';
import { asset } from './asset';

const TILES = ['grass', 'moss', 'dirt', 'sand', 'snow', 'mud', 'cracked', 'rock', 'gravel', 'litter', 'ice', 'slabs', 'bricks', 'marble', 'plates', 'cobble', 'cobble-ids', 'stone', 'wood', 'metal'] as const;
export type Tile = typeof TILES[number];
const S = 512, greys = new Map<Tile, Uint8Array>();
let coming: Promise<void> | null = null;
/** Fetches the tiles: waited for before the first ground is laid. One that can't be had is left plain. */
export const loadGround = () => coming ??= Promise.all(TILES.map(async n => {
  const im = new Image(); im.src = asset(`ground/${n}.webp`);
  try { await im.decode(); } catch { return; }
  const c = document.createElement('canvas'); c.width = c.height = S;
  const g = c.getContext('2d', { willReadFrequently: true })!; g.drawImage(im, 0, 0, S, S);
  const d = g.getImageData(0, 0, S, S).data, out = new Uint8Array(S * S);
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) out[(S - 1 - y) * S + x] = d[(y * S + x) * 4]; // (bottom row first, as textures are)
  greys.set(n, out);
})).then(() => {});
const plain = new Uint8Array(S * S).fill(128), greyOf = (n: Tile) => greys.get(n) ?? plain;
function made(data: Uint8Array, space: THREE.ColorSpace, sharp = 4): THREE.DataTexture {
  const t = new THREE.DataTexture(data, S, S, THREE.RGBAFormat);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true;
  t.colorSpace = space; t.anisotropy = sharp; t.needsUpdate = true;
  return t;
}
const packs = new Map<string, THREE.Texture>();
/** Three tiles in one texture, so one look at it gives all three (each look costs, on ground that fills the screen). */
export function packOf(...names: [Tile, Tile, Tile]): THREE.Texture {
  const key = names.join(); let t = packs.get(key);
  if (t) packs.delete(key); // (put back as the newest)
  else {
    const [a, b, c] = names.map(greyOf), d = new Uint8Array(S * S * 4);
    for (let k = 0; k < S * S; k++) { d[k * 4] = a[k]; d[k * 4 + 1] = b[k]; d[k * 4 + 2] = c[k]; d[k * 4 + 3] = 255; }
    t = made(d, THREE.NoColorSpace);
  }
  packs.set(key, t);
  if (packs.size > 6) { const [old, was] = packs.entries().next().value!; packs.delete(old); was.dispose(); } // (the zones left behind)
  return t;
}
const coloured = new Map<string, THREE.Texture>();
/** One tile in a colour of its own (`hex` its middle tone), its lights a little warm and its darks a little cool. */
function inColour(n: Tile, hex: string, depth: number, also?: (x: number, y: number) => string | null): THREE.Texture {
  const key = n + hex; let t = coloured.get(key); if (t) return t;
  const g = greyOf(n), d = new Uint8Array(S * S * 4), num = (h: string) => [1, 3, 5].map(k => parseInt(h.slice(k, k + 2), 16)), base = num(hex);
  for (let k = 0; k < S * S; k++) {
    const v = g[k] / 255 - 0.5, over = also?.(k % S, Math.floor(k / S)), c = over ? num(over) : base;
    for (let j = 0; j < 3; j++) d[k * 4 + j] = Math.max(0, Math.min(255, c[j] * (1 + v * depth) * (1 + v * [0.1, 0.02, -0.12][j])));
    d[k * 4 + 3] = 255;
  }
  t = made(d, THREE.SRGBColorSpace); coloured.set(key, t);
  return t;
}
/** Trodden earth, for the settlements' paths and the worn ground under landmarks: 3 m to the tile. */
export const soilTile = () => inColour('dirt', '#7a6044', 1.1);
/** The streets' cobbles: rounded stones about 40 cm across, 3.6 m (COBBLES) to the tile. */
export const COBBLES = 3.6;
export const cobbleTile = () => inColour('cobble', '#746c64', 1.25);
let stoneIds: THREE.Texture | null = null;
/** The same tile's stones, each a grey of its own and the joints black: so a street's edge can break up stone by stone. */
export const cobbleStones = () => stoneIds ??= made(new Uint8Array(S * S * 4).map((_, k) => k % 4 === 3 ? 255 : greyOf('cobble-ids')[k >> 2]), THREE.NoColorSpace);

/** The capitals' paving (capitalLook.ts), as pale greys to be tinted, 4 m to the tile: great flagstones in uneven courses,
 *  metal plates with a raised ring, small bricks laid in a bond, marble squares with an inlaid lozenge at each corner, or turf. */
export type Paving = 'slabs' | 'plates' | 'bricks' | 'marble' | 'turf';
export function flagTile(p: Paving): THREE.Texture {
  if (p === 'turf') return inColour('grass', '#c6c8b2', 1.1);
  if (p !== 'marble') return inColour(p, '#bebab6', 1.15);
  const w = S / 3, off = (v: number) => Math.abs((v + w / 2) % w - w / 2);
  return inColour(p, '#d2ccc6', 1, (x, y) => off(x) + off(y) < S * 0.042 ? '#8c5a50' : null);
}
