// The ground's surface up close (Steve 2026-12-25: "Do a review of floor textures everywhere"): grey hand-painted tiles 4 m
// square (turf, earth, sand, snow, mud, cracked plates, rock, gravel, fallen leaves..., all our own: scripts/ground-tiles.py),
// laid over the world's own low-resolution map (world.ts), which still says what colour each place is. Each zone has its own
// three (MIX): what most of it is, what shows through in patches, and what its roads are made of.
import * as THREE from 'three';
import { asset } from './asset';
import { U, effects } from './gfx';

/** Soft noise that repeats without a seam, to break up edges and lay broad patches of light and dark: in red, and three times
 *  finer in green, so one look at it gives both (each look costs, on ground that fills the screen). */
let soft: THREE.DataTexture | null = null;
function theNoise(): THREE.DataTexture {
  if (soft) return soft;
  const N = 128; let seed = 29; const r = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  const blurred = (radius: number) => {
    let a = Float32Array.from({ length: N * N }, r);
    for (let pass = 0; pass < 6; pass++) { // (three boxes each way: near enough a Gaussian)
      const o = new Float32Array(N * N), along = pass % 2 ? N : 1, across = pass % 2 ? 1 : N;
      for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { let v = 0; for (let k = -radius; k <= radius; k++) v += a[j * across + (i + k + N) % N * along]; o[j * across + i * along] = v; }
      a = o;
    }
    const mean = a.reduce((x, y) => x + y) / a.length, dev = Math.sqrt(a.reduce((x, y) => x + (y - mean) ** 2, 0) / a.length);
    return a.map(v => (v - mean) / dev);
  };
  const broad = blurred(7), fine = blurred(3), at = (k: number) => Math.max(0, Math.min(255, 128 + (broad[k] * 0.9 + fine[k] * 0.45) * 50));
  const d = new Uint8Array(N * N * 4);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const k = y * N + x; d[k * 4] = at(k); d[k * 4 + 1] = at((y * 3 % N) * N + x * 3 % N); d[k * 4 + 3] = 255; }
  soft = new THREE.DataTexture(d, N, N, THREE.RGBAFormat);
  soft.wrapS = soft.wrapT = THREE.RepeatWrapping; soft.magFilter = THREE.LinearFilter; soft.minFilter = THREE.LinearMipmapLinearFilter; soft.generateMipmaps = true; soft.needsUpdate = true;
  return soft;
}

// ---- the painted tiles ----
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

// ---- what each zone's ground is made of ----
interface Mix {
  /** What most of it is; what shows through in patches, how much of it (0 to 1) and its colour (left out: halfway to the road's); what its roads are. */
  main: Tile; second: Tile; much: number; tone?: string; road: Tile;
  /** How strongly the tiles show (1 unless it says). */
  depth?: number;
}
const mix = (main: Tile, second: Tile, much: number, road: Tile = 'dirt', more: Partial<Mix> = {}): Mix => ({ main, second, much, road, ...more });
/** By zone, or by the look it shares. */
const MIX: Record<string, Mix> = {
  // Green country.
  plains: mix('grass', 'dirt', 0.22), hinterlands: mix('grass', 'litter', 0.25), forest: mix('grass', 'moss', 0.35), moonwood: mix('grass', 'moss', 0.4),
  westfall: mix('grass', 'dirt', 0.35), redridge: mix('grass', 'dirt', 0.45), lochmodan: mix('grass', 'dirt', 0.3), hillsbrad: mix('grass', 'dirt', 0.2), arathi: mix('grass', 'rock', 0.25, 'gravel'),
  teldrassil: mix('grass', 'moss', 0.45), darkshore: mix('moss', 'rock', 0.4, 'gravel'), moonglade: mix('grass', 'moss', 0.4), mulgore: mix('grass', 'dirt', 0.2), nagrand: mix('grass', 'dirt', 0.2),
  howlingfjord: mix('grass', 'rock', 0.35, 'gravel'), barrens: mix('grass', 'cracked', 0.45), borean: mix('grass', 'gravel', 0.4, 'gravel'), cove: mix('grass', 'litter', 0.45, 'sand'), crystalsong: mix('ice', 'moss', 0.35, 'gravel'),
  // Woods and jungle: fallen leaves, moss.
  haunted: mix('grass', 'litter', 0.45), silverpine: mix('grass', 'litter', 0.4), tirisfal: mix('grass', 'dirt', 0.45), grizzly: mix('litter', 'grass', 0.45), terokkar: mix('grass', 'litter', 0.45),
  jungle: mix('grass', 'litter', 0.4), crater: mix('moss', 'litter', 0.4), sholazar: mix('grass', 'litter', 0.35), felwood: mix('litter', 'dirt', 0.45),
  // Snow and ice.
  snow: mix('snow', 'ice', 0.3, 'gravel', { tone: '#a9bccb', depth: 0.75 }), dunmorogh: mix('snow', 'rock', 0.18, 'gravel', { depth: 0.75 }), alterac: mix('snow', 'grass', 0.4, 'gravel'), dragonblight: mix('snow', 'ice', 0.4, 'gravel', { tone: '#a4bcc6', depth: 0.8 }),
  zuldrak: mix('snow', 'rock', 0.4, 'gravel'), stormpeaks: mix('snow', 'rock', 0.3, 'gravel', { depth: 0.8 }), icecrown: mix('snow', 'ice', 0.45, 'gravel', { tone: '#5c7484' }), wintergrasp: mix('snow', 'dirt', 0.4, 'dirt'),
  // Sand, dust and baked earth.
  desert: mix('sand', 'cracked', 0.2, 'sand'), silithus: mix('sand', 'cracked', 0.4, 'gravel'), canyons: mix('cracked', 'grass', 0.3, 'gravel', { tone: '#7c7840' }), badlands: mix('cracked', 'gravel', 0.35, 'dirt'),
  durotar: mix('dirt', 'cracked', 0.45, 'gravel'), thousandneedles: mix('cracked', 'sand', 0.4, 'dirt'), desolace: mix('cracked', 'gravel', 0.4, 'dirt'), blastedlands: mix('cracked', 'dirt', 0.35, 'gravel'),
  hellfire: mix('cracked', 'gravel', 0.35, 'dirt'), bladesedge: mix('dirt', 'grass', 0.35, 'gravel', { tone: '#6e7044' }),
  // Ash and rock.
  peaks: mix('rock', 'gravel', 0.4), searinggorge: mix('rock', 'cracked', 0.4), deadwind: mix('rock', 'gravel', 0.45, 'gravel'), shadowmoon: mix('cracked', 'rock', 0.4, 'gravel'), netherstorm: mix('rock', 'cracked', 0.4, 'gravel'),
  // Marsh and blight.
  swamp: mix('mud', 'moss', 0.4, 'dirt'), wetlands: mix('grass', 'mud', 0.45, 'dirt'), dustwallow: mix('mud', 'grass', 0.4, 'dirt', { tone: '#5c6438' }), zangarmarsh: mix('moss', 'mud', 0.45, 'dirt'),
  plague: mix('dirt', 'litter', 0.4, 'gravel'), epl: mix('dirt', 'cracked', 0.35, 'gravel'),
  // The dungeons with a floor of earth or rock; a hall's ground lies under its paving.
  crypt: mix('rock', 'gravel', 0.3), cave: mix('rock', 'gravel', 0.35), ragefire: mix('rock', 'cracked', 0.4), wailingcaverns: mix('rock', 'mud', 0.45), razorfenkraul: mix('dirt', 'gravel', 0.4), razorfendowns: mix('dirt', 'mud', 0.4),
  maraudon: mix('rock', 'moss', 0.45), zulfarak: mix('sand', 'slabs', 0.3, 'sand'), scarletgraveyard: mix('grass', 'dirt', 0.3), stratholmeliving: mix('dirt', 'gravel', 0.4, 'gravel'), stratholmedead: mix('dirt', 'gravel', 0.45, 'gravel'),
  culling: mix('dirt', 'gravel', 0.4, 'gravel'), oldhillsbrad: mix('grass', 'dirt', 0.3), blackmorass: mix('mud', 'moss', 0.45), slavepens: mix('moss', 'mud', 0.45), underbog: mix('mud', 'moss', 0.45), nexus: mix('ice', 'snow', 0.4, 'ice'),
  azjolnerub: mix('rock', 'ice', 0.3), pitofsaron: mix('snow', 'rock', 0.45, 'gravel'), moltencore: mix('rock', 'cracked', 0.45), onyxiaslair: mix('rock', 'gravel', 0.35), obsidiansanctum: mix('rock', 'cracked', 0.4), rubysanctum: mix('grass', 'litter', 0.35),
  hyjalsummit: mix('grass', 'dirt', 0.4), zulaman: mix('grass', 'litter', 0.45), zulgurub: mix('grass', 'moss', 0.4), ahnruins: mix('sand', 'cracked', 0.4, 'sand'), ahntemple: mix('sand', 'rock', 0.4, 'sand'), trialchampion: mix('sand', 'dirt', 0.3, 'sand'),
};
/** The mix of `zone`, else of the look it shares. */
const mixOf = (zone: string, look = ''): Mix => MIX[zone] ?? MIX[look] ?? MIX.plains;

/** What both grounds share: the tiles seen twice at two sizes, upright both times (their light comes from the top left), mixed
 *  by the noise so no repeat shows; and the ground's own tone (gfx.ts STANDOUT). */
const SHARED = `uniform sampler2D tTiles, tNoise; uniform vec2 uGroundTone; uniform vec3 uGroundTint;
vec3 tilesAt(vec2 p, float n) {
  p = vec2(p.x, -p.y) / 4.0;
  return mix(texture2D(tTiles, p).rgb, texture2D(tTiles, p / 1.31 + vec2(0.37, 0.61)).rgb, smoothstep(0.43, 0.57, n));
}
// (A tile's light and dark on a colour: the lights a little warm, the darks a little cool, as if painted.)
vec3 worked(float g, float depth) { float v = (g - 0.5) * depth; return (1.0 + v * 2.3) * (1.0 + v * vec3(0.22, 0.04, -0.26)); }
vec3 toned(vec3 c, float k, float big, float mid) {
  return c * uGroundTint * mix(1.0, uGroundTone.x, k * smoothstep(0.03, 0.2, dot(c, vec3(0.2126, 0.7152, 0.0722)))) * (1.0 + ((big - 0.5) * 1.4 + (mid - 0.5)) * uGroundTone.y);
}
`;
const shared = (m: Mix) => ({ tTiles: { value: packOf(m.main, m.second, m.road) }, tNoise: { value: theNoise() }, uGroundTone: U.groundTone, uGroundTint: U.groundTint });

/** The country round the zones and under the city. Its map's colour is the tint; its alpha, how much is earth (1) rather than
 *  grass (0). The ground mesh sits at the world's origin, so its own x, z are the world's. `own`: a zone's colour in place of
 *  grass, over the same tiles as `zone`'s (none in the city). */
export function paintGround(mat: THREE.MeshLambertMaterial, own?: THREE.Color, zone = '', look = '') {
  const uOwn = { value: own ? new THREE.Vector4(own.r, own.g, own.b, 1) : new THREE.Vector4(0, 0, 0, 0) }, m = own ? mixOf(zone, look) : mix('grass', 'dirt', 0, 'dirt'); // (a bare Vector4 has w 1: black ground)
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, shared(m), { uOwn });
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec2 vGround; varying float vUp;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvGround = position.xz; vUp = normal.y;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <map_pars_fragment>', `#include <map_pars_fragment>\n${SHARED}uniform vec4 uOwn; varying vec2 vGround; varying float vUp;`)
      .replace('#include <map_fragment>', `
vec4 macro = texture2D(map, vMapUv);
vec2 n2 = texture2D(tNoise, vGround / 13.0).rg; float n = n2.x, mid = n2.y, big = texture2D(tNoise, vGround / 71.0 + 0.5).r;
vec3 k = tilesAt(vGround, n);
// How much earth: the map's say, its edge broken by the noise and the grass's own tufts, and more on steep slopes.
float earth = smoothstep(0.42, 0.58, macro.a + (n - 0.5) * 0.6 + (k.g - k.r) * 0.35 + (1.0 - vUp) * 5.0);
// Tint by the map against the plain grass and earth it was made from, so every shade in it stays.
vec3 bare = mix(vec3(0.069, 0.136, 0.034), vec3(0.195, 0.120, 0.061), macro.a);
vec3 tint = clamp(macro.rgb / bare, 0.6, 1.6);
diffuseColor.rgb *= mix(vec3(0.058, 0.117, 0.031) * worked(k.r, 1.0), vec3(0.195, 0.120, 0.061) * worked(k.g, 1.0), earth) * mix(vec3(1.0), tint, 0.7) * (0.88 + big * 0.24);
if (uOwn.a > 0.5) diffuseColor.rgb = uOwn.rgb * worked(k.r, ${(m.depth ?? 1).toFixed(2)}) * (0.88 + big * 0.24);
diffuseColor.rgb = toned(diffuseColor.rgb, 1.0, big, mid);
`);
    sh.fragmentShader = '#define GRADE_K 0.4\n' + sh.fragmentShader; effects(sh); // (the zone's grade and light, as on all that stands on it: gfx.ts)
  };
  mat.customProgramCacheKey = () => `ground-${m.depth ?? 1}`;
}

/** The zones' floors (their own map keeps its colour): each zone's tiles over it (MIX), its second kind of ground in patches,
 *  and roads where the map shows its road colour (`road`) against its open ground's (`open`), their edges ragged with tufts.
 *  `size`: how far the map reaches (m). */
export function grainFloor(mat: THREE.MeshLambertMaterial, zone: string, look: string, open: string, road: string | undefined, size: [number, number]) {
  const m = mixOf(zone, look), openC = new THREE.Color(open), roadC = new THREE.Color(road ?? open), roads = !!road && road !== open;
  // (The second ground's colour, as a change to the open's: no more than so much, so it's a patch and not a puddle of paint.)
  const second = m.tone ? new THREE.Color(m.tone) : openC.clone().lerp(roadC, 0.45), change = (a: number, b: number) => Math.max(0.5, Math.min(1.9, a / Math.max(b, 0.004)));
  const uPatch = { value: new THREE.Vector3(change(second.r, openC.r), change(second.g, openC.g), change(second.b, openC.b)) };
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, shared(m), { uOpen: { value: openC }, uRoad: { value: roadC }, uPatch, uMuch: { value: m.much }, uSize: { value: new THREE.Vector2(...size) } });
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec2 vFloor;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvFloor = (modelMatrix * vec4(position, 1.0)).xz;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <map_pars_fragment>', `#include <map_pars_fragment>\n${SHARED}uniform vec3 uOpen, uRoad, uPatch; uniform float uMuch; uniform vec2 uSize; varying vec2 vFloor;`)
      .replace('#include <map_fragment>', `
vec2 n2 = texture2D(tNoise, vFloor / 13.0).rg; float n = n2.x, mid = n2.y, big = texture2D(tNoise, vFloor / 53.0 + 0.3).r;
// (The map looked at a step or two aside, this way and that, so its roads wander and their corners go.)
diffuseColor *= texture2D(map, vMapUv + vec2(texture2D(tNoise, vFloor / 29.0 + 0.15).r - 0.5, n - 0.5) * vec2(8.0, 5.0) / uSize);
vec3 k = tilesAt(vFloor, n);
// (Its second ground: in patches a few strides across, one lying over the other by its own lumps.)
float spot = smoothstep(-0.05, 0.05, (big - 0.5) * 0.7 + (n - 0.5) * 0.6 + (mid - 0.5) * 0.25 + (uMuch - 0.5) * 0.5 + (k.g - k.r) * 0.16);
float g = mix(k.r, k.g, spot);
${roads ? `// (How far this is along from the open ground's colour to the road's; anything off that line is rock or another country's ground.)
vec3 way = uRoad - uOpen, from = diffuseColor.rgb - uOpen; float len = max(dot(way, way), 0.000001), t = clamp(dot(from, way) / len, 0.0, 1.0);
float on = t * (1.0 - smoothstep(0.35, 0.8, length(from - t * way) / sqrt(len)));
float trod = smoothstep(0.38, 0.6, on + (n - 0.5) * 0.55 + (mid - 0.5) * 0.3 + (k.b - g) * 0.3);
diffuseColor.rgb = max(diffuseColor.rgb + (trod - on) * way, vec3(0.0)) * (1.0 - 0.5 * trod * (1.0 - trod)); // (its edge sharp again, and a little sunk)
spot *= 1.0 - trod; g = mix(g, k.b, trod);` : ''}
diffuseColor.rgb *= mix(vec3(1.0), uPatch, spot * 0.85) * worked(g, ${(m.depth ?? 1).toFixed(2)}) * (0.86 + n * 0.14 + big * 0.14);
// (A step darker (bright ground most, already-dark ground hardly) and patchier than it was, as WoW's ground is, so the figures on it stand out: gfx.ts STANDOUT.)
diffuseColor.rgb = toned(diffuseColor.rgb, ${look === 'snow' ? '0.45' : '1.0'}, big, mid);
`);
    sh.fragmentShader = '#define GRADE_K 0.4\n' + sh.fragmentShader; effects(sh); // (the zone's grade and light, as on all that stands on it: gfx.ts)
  };
  mat.customProgramCacheKey = () => `floor-${roads}-${look === 'snow'}-${m.depth ?? 1}`;
}
