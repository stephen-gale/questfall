// Water, lava and tar (Steve, 2026-12-23: keep raising the graphics while the frame rate holds). They were sheets of one
// flat colour, up to three deep over a zone's whole box; now each is one sheet, only where it's wet, drawn by one shader:
// ripples crossing two ways, light caught on them, a web of light in the shallows, the water darkening away from the
// shore, foam running in and out along it, wet ground round it (what it does round whoever wades: ripples.ts). Lava is plates of dark
// crust drifting on a glowing melt (what bubbles and spits out of it: lava.ts); tar is black water that hardly moves.
//
// Where the shore runs comes from a soft field over the cells, cut to a line in the shader, with a little noise: a line
// that stays crisp and wanders, however few pixels the field has (as a mask with its edge drawn in, it showed as steps).
import * as THREE from 'three';
import { CELL } from '../engine/world';
import { U, effects } from './gfx';
import { NO_DECK } from './terrain';

/** Ripples' slopes (red, green), a web of cells' edges (blue: 0 on an edge) and soft noise (alpha), 256 px, repeating. */
let waves: THREE.DataTexture | null = null;
export function wavesTex() {
  if (waves) return waves;
  const S = 256, data = new Uint8Array(S * S * 4), h = new Float32Array(S * S), soft = new Float32Array(S * S);
  let s = 9173; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  // Smooth noise that wraps, `n` lumps across.
  const layer = (n: number, amp: number, to: Float32Array) => {
    const g = Array.from({ length: n * n }, r), at = (i: number, j: number) => g[(j % n) * n + (i % n)];
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
      const u = x / S * n, v = y / S * n, i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, p = a * a * (3 - 2 * a), q = b * b * (3 - 2 * b);
      to[y * S + x] += amp * ((at(i, j) * (1 - p) + at(i + 1, j) * p) * (1 - q) + (at(i, j + 1) * (1 - p) + at(i + 1, j + 1) * p) * q);
    }
  };
  layer(7, 1, h); layer(13, 0.6, h); layer(27, 0.3, h); layer(4, 0.6, soft); layer(9, 0.4, soft);
  const N = 7, pts = Array.from({ length: N * N }, () => [r(), r()]);
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const u = x / S * N, v = y / S * N, i = Math.floor(u), j = Math.floor(v);
    let a = 9, b = 9;
    for (let m = -1; m <= 1; m++) for (let n = -1; n <= 1; n++) {
      const p = pts[((j + n + N) % N) * N + (i + m + N) % N], d = Math.hypot(i + m + p[0] - u, j + n + p[1] - v);
      if (d < a) { b = a; a = d; } else if (d < b) b = d;
    }
    const k = y * S + x, at = (xx: number, yy: number) => h[((yy + S) % S) * S + (xx + S) % S];
    data[k * 4] = 128 + (at(x + 1, y) - at(x - 1, y)) * 900; data[k * 4 + 1] = 128 + (at(x, y + 1) - at(x, y - 1)) * 900;
    data[k * 4 + 2] = Math.min(255, (b - a) * 300); data[k * 4 + 3] = soft[k] * 255;
  }
  waves = new THREE.DataTexture(data, S, S, THREE.RGBAFormat);
  waves.wrapS = waves.wrapT = THREE.RepeatWrapping; waves.magFilter = THREE.LinearFilter; waves.minFilter = THREE.LinearMipmapNearestFilter; waves.generateMipmaps = true; waves.needsUpdate = true;
  return waves;
}

/** How far (cells) round the wet cells its sheet reaches: room for the wet ground and lava's glow. */
const ROOM = 2;
/** How far the sheet itself does (lava's glow lies on the ground round it; past this water's shows nothing). */
const SHEET = { water: 1, lava: ROOM } as const;
/** The soft field over a set of cells: red, wet (0.5 the shore); green, the same for `deep`; blue, wide, for how far out it is. */
function field(cells: Set<string>, deep: Set<string>) {
  const ks = [...cells].map(k => k.split(',').map(Number));
  let x0 = Infinity, z0 = Infinity, x1 = -Infinity, z1 = -Infinity;
  for (const [x, z] of ks) { x0 = Math.min(x0, x); z0 = Math.min(z0, z); x1 = Math.max(x1, x); z1 = Math.max(z1, z); }
  x0 -= ROOM; z0 -= ROOM; x1 += ROOM + 1; z1 += ROOM + 1;
  const C = Math.max(3, Math.min(8, Math.floor(1024 / Math.max(x1 - x0, z1 - z0)))), W = (x1 - x0) * C, H = (z1 - z0) * C; // (pixels a cell)
  let seed = ks.length * 7919 + Math.abs(x0 * 31 + z0) + 1; const r = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  const canvas = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true })!; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); return [c, g] as const; };
  const [a, g] = canvas(), [d, dg] = canvas(); g.fillStyle = dg.fillStyle = '#fff';
  for (const [cx, cz] of ks) for (const t of deep.has(`${cx},${cz}`) ? [g, dg] : [g]) {
    const px = (cx - x0) * C, pz = (cz - z0) * C;
    t.fillRect(px, pz, C, C);
    for (let k = 0; k < 2; k++) { t.beginPath(); t.arc(px + C * (0.2 + r() * 0.6), pz + C * (0.2 + r() * 0.6), C * (0.35 + r() * 0.3), 0, Math.PI * 2); t.fill(); } // (lobes, so no straight runs)
  }
  const blurred = (from: HTMLCanvasElement, px: number) => { const [, bg] = canvas(); bg.filter = `blur(${px}px)`; bg.drawImage(from, 0, 0); return bg.getImageData(0, 0, W, H).data; };
  const wet = blurred(a, C * 0.36), dp = blurred(d, C * 0.4), wide = blurred(a, C * 1.1), out = new Uint8Array(W * H * 4);
  for (let k = 0; k < W * H; k++) { out[k * 4] = wet[k * 4]; out[k * 4 + 1] = dp[k * 4]; out[k * 4 + 2] = wide[k * 4]; out[k * 4 + 3] = 255; }
  const tex = new THREE.DataTexture(out, W, H, THREE.RGBAFormat); tex.magFilter = tex.minFilter = THREE.LinearFilter; tex.needsUpdate = true;
  return { tex, box: new THREE.Vector4(x0 * CELL, z0 * CELL, (x1 - x0) * CELL, (z1 - z0) * CELL) };
}

/** The sheet itself: a square over each cell that's wet or near it, in blocks so those off the screen aren't drawn. */
function sheets(cells: Set<string>, middle: Set<string>, room: number, not?: Set<string>): THREE.BufferGeometry[] {
  const near = new Set<string>();
  for (const k of cells) { const [x, z] = k.split(',').map(Number); for (let i = -room; i <= room; i++) for (let j = -room; j <= room; j++) near.add(`${x + i},${z + j}`); }
  for (const k of middle) near.delete(k);
  if (not) for (const k of not) near.delete(k);
  return blocked(near);
}
function blocked(near: Set<string>) {
  const B = 12, blocks = new Map<string, [number, number][]>();
  for (const k of near) { const [x, z] = k.split(',').map(Number), b = `${Math.floor(x / B)},${Math.floor(z / B)}`; (blocks.get(b) ?? blocks.set(b, []).get(b)!).push([x, z]); }
  return [...blocks.values()].map(list => {
    const pos: number[] = [], nrm: number[] = [], idx: number[] = [], at = new Map<string, number>();
    const v = (x: number, z: number) => { const k = `${x},${z}`; let n = at.get(k); if (n === undefined) { at.set(k, n = pos.length / 3); pos.push(x * CELL, 0, z * CELL); nrm.push(0, 1, 0); } return n; };
    // (In the ground's own 2 m squares, cut the same way: in whole cells, the ground's bends came up through it in slabs.)
    for (const [cx, cz] of list) for (const x of [cx, cx + 0.5]) for (const z of [cz, cz + 0.5]) { const p = v(x, z), q = v(x + 0.5, z), s = v(x, z + 0.5), t = v(x + 0.5, z + 0.5); idx.push(p, s, q, q, s, t); }
    const g = new THREE.BufferGeometry(); g.setIndex(idx); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3));
    g.computeBoundingSphere(); g.boundingSphere!.radius += 10; // (the hills lift it in the shader)
    return g;
  });
}

/** How a sheet looks. `glint`: light caught on the ripples; `foam`: along the shore; `murk`: how little of the bottom shows. */
export interface WaterLook { shallow: number; deep: number; glow: number; bank: number; glint: number; foam: number; murk: number; still?: number }

const HEAD = `varying vec2 vWet; uniform sampler2D tWaves, tField; uniform vec4 uField; uniform float uWetT; float selfLit = 0.0; vec3 wetGlow = vec3(0.0);
uniform vec3 uShallow, uDeep, uBank; uniform vec4 uWetK; uniform float uStill;
const mat2 TURN = mat2(0.8, -0.6, 0.6, 0.8);`;

const WATER = `{
  vec2 p = vWet; float t = uWetT * uStill;
#ifdef OPEN_SEA
  float f = 1.0, deep = 1.0, wide = 1.0, wet = 1.0, bank = 0.0;
#else
  vec4 fd = texture2D(tField, (p - uField.xy) / uField.zw);
  float n0 = texture2D(tWaves, p / 9.0).a - 0.5, f = fd.r + n0 * 0.26 * (1.0 - abs(fd.r * 2.0 - 1.0));
  if (f < 0.145) discard; // (dry: nothing of it to work out or light)
  float wet = smoothstep(0.48, 0.53, f), bank = smoothstep(0.14, 0.46, f), deep = smoothstep(0.25, 0.85, fd.g), wide = smoothstep(0.45, 0.98, fd.b);
#endif
  vec4 lo = texture2D(tWaves, p / 23.0);
  vec3 a = texture2D(tWaves, p / 7.3 + vec2(0.021, 0.013) * t).rgb, b = texture2D(tWaves, TURN * p / 4.4 - vec2(0.016, -0.023) * t).rgb;
  vec2 n = (a.xy + b.xy - 1.0);
  vec3 c = mix(uShallow, uDeep, clamp(max(deep, wide * 0.55), 0.0, 1.0)) * (0.78 + 0.44 * lo.a);
  float web = 1.0 - smoothstep(0.0, 0.36, min(a.z, b.z + 0.1)); // (two webs crossing, from the reads already made)
  c *= 1.0 + (n.x * 0.5 - n.y * 0.75) + web * web * 0.5 * (1.0 - deep * 0.75);
  float foam = 0.0;
#ifndef OPEN_SEA
  // Foam: a broken line at the water's edge, and another running in to it.
  float run = fract(t * 0.11 + lo.a * 0.7), at = mix(0.98, 0.52, run), lace = smoothstep(0.62, 0.2, b.z);
  foam = (1.0 - smoothstep(0.52, 0.62, f)) * (0.45 + 0.55 * lace) + (1.0 - smoothstep(0.0, 0.07, abs(f - at))) * lace * sin(run * 3.1416) * 0.7;
  foam *= uWetK.y;
#endif
  c = mix(c, vec3(0.62, 0.68, 0.66), clamp(foam, 0.0, 0.9));
  // (Glint in drifting patches, not all over.)
  float glint = smoothstep(0.984, 0.999, dot(normalize(vec3(n.x * 0.5, 1.0, n.y * 0.5)), vec3(0.19, 0.961, -0.2))) * smoothstep(0.5, 0.66, lo.a);
  wetGlow += vec3(0.6, 0.58, 0.5) * glint * uWetK.x * wet;
  float over = mix(uWetK.z, 1.0, clamp(max(deep, wide * 0.7) + foam * 0.5, 0.0, 1.0)) * wet;
  diffuseColor = vec4(mix(uBank, c, wet), max(bank * 0.72, over));
}`;

/** Lava's skin, for a zone's (here) and a model's pools (living.ts): plates of rough dark crust drifting together on the melt, lit from under along their lips, wide
 *  open where it runs hottest; the melt itself churns from red through orange to a near-white heart. In the screen's own colours. `s`: how big its plates are
 *  (1: about 3 m); `rim`: 0 to 1, how near its shore, where it's kept molten. */
export const LAVA_SKIN = `
vec3 lavaHeat(float h, vec3 melt, vec3 hot) {
  vec3 c = mix(melt * melt * 0.42, melt, smoothstep(0.12, 0.5, h)); c = mix(c, hot, smoothstep(0.5, 0.82, h));
  return mix(c, mix(hot, vec3(1.0), 0.72), smoothstep(0.84, 1.06, h));
}
vec3 lavaSkin(vec2 p, float t, float s, float rim, vec3 melt, vec3 hot) {
  p /= s; t /= s;
  vec4 lo = texture2D(tWaves, p / 37.0 + t * 0.0012), mid = texture2D(tWaves, p / 15.0 - vec2(0.004, -0.003) * t);
  vec2 bend = vec2(lo.a, mid.a) - 0.5, q = p + bend * 5.0 + vec2(0.13, 0.08) * t; // (all of the crust goes one way, bending as it goes)
  vec4 big = texture2D(tWaves, q / 24.0), fine = texture2D(tWaves, mat2(0.8, -0.6, 0.6, 0.8) * (q - bend * 4.2) / 7.0);
  float churn = texture2D(tWaves, p / 6.0 + bend * 0.9 + vec2(-0.021, 0.016) * t).a;
  float ripe = clamp(smoothstep(0.46, 0.6, lo.a * 0.6 + mid.a * 0.4) + rim * 0.7, 0.0, 1.0), open = mix(0.05, 0.95, ripe);
  float gap = min(big.b, fine.b * 0.8 + 0.42 - 0.3 * ripe) + (fine.a - 0.5) * 0.3, // (the great plates, broken up small where it's hot)
     lip = gap - open * 0.62, bare = 1.0 - smoothstep(-0.02, 0.05, lip);
  float beat = 0.93 + 0.07 * sin(t * 1.1 + lo.a * 23.0);
  // The melt: hottest down the middle of a channel, darker skin forming and folding under on it.
  float heat = (0.42 + 0.22 * smoothstep(0.0, -0.4, lip) + 1.15 * (churn - 0.47) + 0.08 * ripe) * beat;
  // The crust: rough, its lips caught by the light from under, red-hot next to the melt, crazed where it's thin.
  float up = (fine.g - 0.5) * 0.9 - (fine.r - 0.5) * 0.5, warm = exp(-max(lip, 0.0) * mix(13.0, 6.0, ripe));
  vec3 rock = (vec3(0.15, 0.115, 0.112) + melt * 0.035) * (0.65 + 0.7 * fine.a) * (1.0 + up * 1.5) * (0.75 + 0.5 * smoothstep(0.0, 0.3, lip));
  float craze = (1.0 - smoothstep(0.02, 0.2, fine.b)) * (0.12 + 0.55 * ripe) * smoothstep(0.75, 0.2, lip);
  vec3 crust = rock + melt * vec3(0.85, 0.6, 0.6) * (warm * 0.7 + craze * 0.75) * beat * (1.0 + up * 0.6);
  return mix(crust, lavaHeat(clamp(heat, 0.0, 1.1), melt, hot), bare);
}
`;
const LAVA = `{
  vec2 p = vWet; float t = uWetT;
  vec4 fd = texture2D(tField, (p - uField.xy) / uField.zw);
  float n0 = texture2D(tWaves, p / 7.0).a - 0.5, f = fd.r + n0 * 0.34 * (1.0 - abs(fd.r * 2.0 - 1.0)) + 0.012 * sin(t * 0.9 + n0 * 30.0); // (it heaves a little against its bank)
  if (f < 0.022) discard;
  float wet = smoothstep(0.49, 0.515, f), rim = (1.0 - smoothstep(0.5, 0.74, f));
  vec3 melt = pow(uShallow, vec3(0.4545)), c = lavaSkin(p, t, 1.0, rim, melt, pow(uDeep, vec3(0.4545)));
  // Its bank: black and baked, glowing where it touches, the glow breathing out over the ground.
  float halo = smoothstep(0.02, 0.5, f) * (1.0 - wet), touch = smoothstep(0.4, 0.5, f) * (1.0 - wet);
  vec3 lit = uShallow * (halo * halo * 0.4 + touch * touch * 0.6) * (0.9 + 0.1 * sin(t * 1.3 + p.x * 0.4 + p.y * 0.3));
  wetGlow = mix(lit, pow(max(c, vec3(0.0)), vec3(2.2)), wet); selfLit = mix(0.6, 1.0, wet);
  diffuseColor = vec4(0.0, 0.0, 0.0, max(wet, halo * 0.55 + smoothstep(0.3, 0.5, f) * 0.35));
}`;

function sheetMat(kind: 'water' | 'lava' | 'sea', look: WaterLook, f?: ReturnType<typeof field>, solid = kind === 'sea') {
  const m = new THREE.MeshLambertMaterial({ transparent: !solid, depthWrite: solid, emissive: kind === 'lava' ? 0 : look.glow });
  m.defines = { ...NO_DECK }; // (it goes on under the bridges)
  m.onBeforeCompile = (sh, r) => {
    Object.assign(sh.uniforms, {
      tWaves: { value: wavesTex() }, tField: { value: f?.tex ?? null }, uField: { value: f?.box ?? new THREE.Vector4(0, 0, 1, 1) }, uWetT: U.time,
      uShallow: { value: new THREE.Color(look.shallow) }, uDeep: { value: new THREE.Color(look.deep) }, uBank: { value: new THREE.Color(look.bank) },
      uWetK: { value: new THREE.Vector4(look.glint, look.foam, look.murk, 0) }, uStill: { value: look.still ?? 1 },
    });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vWet;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWet = (modelMatrix * vec4(position, 1.0)).xz;');
    sh.fragmentShader = `${kind === 'sea' ? '#define OPEN_SEA\n' : ''}#define SELF_LIT\n` + sh.fragmentShader
      .replace('#include <common>', `#include <common>\n${HEAD}${kind === 'lava' ? LAVA_SKIN : ''}`)
      .replace('#include <map_fragment>', kind === 'lava' ? LAVA : WATER)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += wetGlow;');
    effects(sh);
    THREE.Material.prototype.onBeforeCompile.call(m, sh, r); // (the hills: terrain.ts)
  };
  m.customProgramCacheKey = () => THREE.Material.prototype.customProgramCacheKey.call(m) + `wet-${kind}`;
  return m;
}

/** A sheet over these cells, `deep` the ones too deep to wade. Its meshes lie `y` over the ground. `sea`: cells of open sea past the zone's edge, not drawn here (it has a sheet of its own), so no shore's drawn between them. */
export function wetSheet(kind: 'water' | 'lava', cells: Set<string>, deep: Set<string>, look: WaterLook, y: number, order: number, sea?: Set<string>): THREE.Group {
  // (The middle, where nothing shows through, is drawn solid, so the ground under it isn't drawn at all; deep water there is the open sea's, with no shore to work out.)
  const thick = kind === 'lava' ? cells : sea ? new Set([...deep, ...sea]) : deep, middle = new Set([...thick].filter(k => { const [x, z] = k.split(',').map(Number); for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) if (!thick.has(`${x + i},${z + j}`)) return false; return true; }));
  const out = new THREE.Group(), f = sea ? field(new Set([...cells, ...sea]), thick) : field(cells, deep), drawn = (s: Set<string>) => (sea ? new Set([...s].filter(k => !sea.has(k))) : s);
  for (const [geos, mat] of [[sheets(cells, middle, SHEET[kind], sea), sheetMat(kind, look, f)], [blocked(drawn(middle)), sheetMat(kind === 'water' ? 'sea' : kind, look, f, true)]] as const) for (const g of geos) {
    const m = new THREE.Mesh(g, mat); m.position.y = y; m.renderOrder = order; m.receiveShadow = kind === 'water'; out.add(m);
  }
  return out;
}
/** The open sea past a zone's edge (the same water, all of it deep). */
export const seaMat = (look: WaterLook) => sheetMat('sea', look);
