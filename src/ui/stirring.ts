// Banners that sway, flags that fly and windmills that turn (Steve, 2026-12-27: "Do all 7"). A building is one mesh, so what stirs in it is found by its
// shape as the model comes in: a banner is a thin sheet cut to a point or a notch, whatever lies on it (its crest) going with it. Its corners are marked
// with which way they go and how far, and moved in the shader, so a stirring banner costs no more to draw than a still one.
import * as THREE from 'three';

const TIME = { value: 0 };
export const stirTime = (t: number) => { TIME.value = t; };

/** Each mill's wheels: its hub, the way it faces, how far its sails reach and how far they lie from the hub's plane (m, in the model), and how fast it goes round (rad/s). */
interface Wheel { hub: [number, number, number]; axis: [number, number, number]; reach: number; deep: number; rate: number }
const w = (hub: Wheel['hub'], axis: Wheel['axis'], reach: number, deep: number, rate = 0.55): Wheel => ({ hub, axis, reach, deep, rate });
const FARM = [w([-4.244, 3.796, 0.232], [0.241, 0.105, 0.965], 2.05, 0.4), w([-0.601, 4.485, -2.616], [0, 0.105, 0.995], 2.42, 0.4, 0.46)];
const MILLS: Record<string, Wheel[]> = {
  lm_agamand_mill: FARM, lm_jansen_mill: FARM,
  lm_ambermill: [w([4.237, 4.313, -3.061], [-0.104, 0.105, 0.989], 2.33, 0.4, 0.48), w([6.803, 3.624, 0.383], [-0.274, 0.105, 0.956], 1.96, 0.4)],
  lm_farmstead: [w([4.2, 5.6, -1.95], [0, 0, 1], 3.75, 0.25, 0.4)],
  lm_pt_huwindmill: [w([0, 4.3, 1.15], [0, 0, 1], 1.36, 0.16, 0.8)], lm_pt_tirismill: [w([0, 3.35, 1.55], [0, 0, 1], 2.06, 0.2, 0.4)],
  lm_tb_mill: [w([0, 5.2, 0.85], [0, 0, 1], 2.6, 0.2, 0.7)],
  ...Object.fromEntries(['blue', 'green', 'red', 'yellow'].map(c => [`t_windmill_${c}`, [w([0, 0.955, 0.36], [0, 0, 1], 0.56, 0.1, 0.5)]])),
};
const BANNER = /banner|flag|pennant|standard/, FLAG = /^(t_flag_|flag$)/;
/** Hides pegged over a tent's frame are cut like banners, but don't hang. */
const PEGGED = /^lm_thunder_bluff$/;

/** One piece of a model: its corners, and the box round them. */
export interface Bit { v: number[]; lo: number[]; hi: number[]; n: number }
/** A sheet that hangs or flies: which way it's thin, its width across that, and its top and foot. */
interface Cloth { nx: number; nz: number; t: [number, number]; side: [number, number]; top: number; foot: number; free: boolean }

/** The model's pieces, each all the corners joined by its triangles. */
export function bitsOf(p: Float32Array, index: ArrayLike<number>): Bit[] {
  const n = p.length / 3, at = new Map<number, number>(), id = new Int32Array(n), q = (v: number) => Math.round(v * 1000) + 50000;
  for (let i = 0; i < n; i++) { const k = (q(p[i * 3]) * 100000 + q(p[i * 3 + 1])) * 100000 + q(p[i * 3 + 2]); let w = at.get(k); if (w === undefined) at.set(k, w = at.size); id[i] = w; }
  const up = Int32Array.from({ length: at.size }, (_, i) => i), find = (x: number) => { while (up[x] !== x) x = up[x] = up[up[x]]; return x; };
  for (let k = 0; k < index.length; k += 3) { const a = find(id[index[k]]), b = find(id[index[k + 1]]), c = find(id[index[k + 2]]); up[a] = b; up[find(b)] = c; }
  const out = new Map<number, Bit>(), own = new Map<number, Set<number>>();
  for (let i = 0; i < n; i++) {
    const r = find(id[i]); let b = out.get(r); if (!b) { out.set(r, b = { v: [], lo: [9e9, 9e9, 9e9], hi: [-9e9, -9e9, -9e9], n: 0 }); own.set(r, new Set()); }
    b.v.push(i); own.get(r)!.add(id[i]);
    for (let k = 0; k < 3; k++) { const v = p[i * 3 + k]; if (v < b.lo[k]) b.lo[k] = v; if (v > b.hi[k]) b.hi[k] = v; }
  }
  for (const [r, b] of out) b.n = own.get(r)!.size;
  return [...out.values()];
}

const along = (p: Float32Array, v: number[], x: number, z: number): [number, number] => { let lo = 9e9, hi = -9e9; for (const i of v) { const d = p[i * 3] * x + p[i * 3 + 2] * z; if (d < lo) lo = d; if (d > hi) hi = d; } return [lo, hi]; };
/** Whether a piece is a banner's cloth: upright, thin one way, and cut as one is (`named`: the model's a banner, so any such sheet will do). */
function clothOf(p: Float32Array, b: Bit, named: boolean): Cloth | null {
  const H = b.hi[1] - b.lo[1]; if (H < 0.5 || H > 9 || (!named && b.n !== 14 && b.n !== 10) || (!named && b.lo[1] < 0.3)) return null;
  let thin = 9e9, a = 0; for (let k = 0; k < 90; k++) { const r = k * Math.PI / 90, [lo, hi] = along(p, b.v, Math.sin(r), Math.cos(r)); if (hi - lo < thin - 1e-4) { thin = hi - lo; a = r; } }
  const nx = Math.sin(a), nz = Math.cos(a), side = along(p, b.v, nz, -nx), W = side[1] - side[0];
  if (thin > 0.16 || W < 0.3 || W > 3.4 || H < W * (named ? 0.55 : 0.8)) return null;
  const spots = new Set(b.v.filter(i => p[i * 3 + 1] > b.hi[1] - 0.05).map(i => `${p[i * 3].toFixed(2)},${p[i * 3 + 2].toFixed(2)}`));
  if (named ? H < 1.2 : spots.size !== 4) return null;
  return { nx, nz, t: along(p, b.v, nx, nz), side, top: b.hi[1], foot: b.lo[1], free: false };
}

/** Marks what stirs in a model's part, or nothing if nothing does: its geometry stood where the part is in the model (so its matrix is no longer wanted), with
 *  `aStir` for each corner (cloth: which way and how far, how much of it in y, then 1 if it hangs before something and 2 if it flies free; a mill: its axis and 3 + its speed) and,
 *  in a mill, `aHub`. */
export function stirred(file: string, geometry: THREE.BufferGeometry, matrix: THREE.Matrix4): { geometry: THREE.BufferGeometry; mill: boolean } | null {
  const named = BANNER.test(file), wheels = MILLS[file];
  if (!named && !wheels && (!/^lm_/.test(file) || PEGGED.test(file))) return null;
  const P = geometry.attributes.position, N = P.count, p = new Float32Array(N * 3), v = new THREE.Vector3();
  for (let i = 0; i < N; i++) v.fromBufferAttribute(P, i).applyMatrix4(matrix).toArray(p, i * 3);
  const index: ArrayLike<number> = geometry.index?.array ?? Uint32Array.from({ length: N }, (_, i) => i), bits = bitsOf(p, index);
  const stir = new Float32Array(N * 4), hub = wheels ? new Float32Array(N * 3) : null, soft = new Float32Array(N); // (soft: how long its edges may be)
  let any = false;
  for (const wh of wheels ?? []) for (const b of bits) {
    const out = b.v.some(i => { const x = p[i * 3] - wh.hub[0], y = p[i * 3 + 1] - wh.hub[1], z = p[i * 3 + 2] - wh.hub[2], a = x * wh.axis[0] + y * wh.axis[1] + z * wh.axis[2]; return Math.abs(a) > wh.deep || x * x + y * y + z * z - a * a > wh.reach ** 2; });
    if (out) continue;
    any = true; for (const i of b.v) { stir.set([...wh.axis, 3 + wh.rate], i * 4); hub!.set(wh.hub, i * 3); }
  }
  if (FLAG.test(file)) { // (the hexagon pack's: a little pennant flying from its pole)
    const b = bits.find(b => b.lo[2] < -0.15);
    if (b) { any = true; const L = -b.lo[2]; for (const i of b.v) { const u = Math.max(0, -p[i * 3 + 2] / L); stir.set([L * 0.2, u, 0, 2], i * 4); soft[i] = L / 6; } }
  } else if (!wheels) {
    const mid = [0, 0]; if (!named) { let lx = 9e9, hx = -9e9, lz = 9e9, hz = -9e9; for (const b of bits) { lx = Math.min(lx, b.lo[0]); hx = Math.max(hx, b.hi[0]); lz = Math.min(lz, b.lo[2]); hz = Math.max(hz, b.hi[2]); } mid[0] = (lx + hx) / 2; mid[1] = (lz + hz) / 2; }
    const cloths = bits.map(b => clothOf(p, b, named)).filter(c => !!c);
    const calm = /^dg_/.test(file) ? 0.45 : 1; // (no wind indoors, only a draught)
    for (const c of cloths) {
      // (It swings away from what it hangs on, never into it: out from the pole, or from the middle of the house.)
      const off = (c.t[0] + c.t[1]) / 2 - (mid[0] * c.nx + mid[1] * c.nz), H = c.top - c.foot; c.free = named && Math.abs(off) < 0.045;
      const s = (off < 0 ? -1 : 1) * Math.min(0.42, H * (c.free ? 0.07 : 0.13)) * calm;
      for (const b of bits) {
        if (b.hi[1] > c.top + 0.06 || b.lo[1] < c.foot - 0.95 || b.hi[1] < c.foot - 0.05) continue;
        const t = along(p, b.v, c.nx, c.nz), a = along(p, b.v, c.nz, -c.nx);
        const low = b.lo[1] < c.foot - 0.1; // (a tail or fringe below it)
        if (a[0] < c.side[0] - 0.06 || a[1] > c.side[1] + 0.06 || t[0] < c.t[0] - (low ? 0.3 : 0.12) || t[1] > c.t[1] + (low ? 0.4 : 0.12)) continue;
        any = true; for (const i of b.v) { const u = Math.min(1.5, Math.max(0, (c.top - p[i * 3 + 1]) / H)); if (!stir[i * 4 + 3]) { stir.set([c.nx * s, u, c.nz * s, c.free ? 2 : 1], i * 4); soft[i] = H / 6; } }
      }
    }
  }
  return any ? { geometry: softened(geometry, matrix, p, index, stir, hub, soft), mill: !!wheels } : null;
}

/** The part again, stood in the model, its cloth cut finely enough to bend. */
function softened(g: THREE.BufferGeometry, matrix: THREE.Matrix4, p: Float32Array, index: ArrayLike<number>, stir: Float32Array, hub: Float32Array | null, soft: Float32Array) {
  const n = p.length / 3, norm = new THREE.Matrix3().getNormalMatrix(matrix), v = new THREE.Vector3();
  const cols: { name: string; size: number; a: number[] }[] = Object.entries(g.attributes).filter(([k]) => k !== 'position').map(([name, at]) => {
    const a: number[] = [];
    for (let i = 0; i < n; i++) { if (name === 'normal') { v.fromBufferAttribute(at as THREE.BufferAttribute, i).applyMatrix3(norm).normalize(); a.push(v.x, v.y, v.z); } else for (let k = 0; k < at.itemSize; k++) a.push(at.getComponent(i, k)); }
    return { name, size: at.itemSize, a };
  });
  const pos = { name: 'position', size: 3, a: Array.from(p) }, sh = { name: 'aStir', size: 4, a: Array.from(stir) }, edge = { name: '', size: 1, a: Array.from(soft) };
  const all = [...cols, pos, sh, edge]; if (hub) all.push({ name: 'aHub', size: 3, a: Array.from(hub) });
  let tris = Array.from(index);
  for (let round = 0; round < 5; round++) {
    const cut = new Map<number, number>(), next: number[] = [];
    const mid = (a: number, b: number) => {
      if (!edge.a[a] || !edge.a[b]) return -1;
      const d = Math.hypot(pos.a[a * 3] - pos.a[b * 3], pos.a[a * 3 + 1] - pos.a[b * 3 + 1], pos.a[a * 3 + 2] - pos.a[b * 3 + 2]); if (d < edge.a[a] * 1.5) return -1;
      const k = Math.min(a, b) * 4194304 + Math.max(a, b), had = cut.get(k); if (had !== undefined) return had;
      const m = pos.a.length / 3; for (const c of all) for (let j = 0; j < c.size; j++) c.a.push((c.a[a * c.size + j] + c.a[b * c.size + j]) / 2);
      cut.set(k, m); return m;
    };
    for (let k = 0; k < tris.length; k += 3) {
      const t = [tris[k], tris[k + 1], tris[k + 2]], m = [mid(t[0], t[1]), mid(t[1], t[2]), mid(t[2], t[0])], cuts = m.filter(x => x >= 0).length;
      if (!cuts) next.push(...t);
      else if (cuts === 3) next.push(t[0], m[0], m[2], m[0], t[1], m[1], m[2], m[1], t[2], m[0], m[1], m[2]);
      else { // (turned so the cut edge, or the one whole edge, comes first)
        const o = cuts === 1 ? m.findIndex(x => x >= 0) : (m.findIndex(x => x < 0) + 1) % 3, [a, b, c] = [t[o], t[(o + 1) % 3], t[(o + 2) % 3]], x = m[o], y = m[(o + 1) % 3];
        if (cuts === 1) next.push(a, x, c, x, b, c); else next.push(x, b, y, a, x, y, a, y, c);
      }
    }
    tris = next; if (!cut.size) break;
  }
  const out = new THREE.BufferGeometry();
  for (const c of all) if (c.name) out.setAttribute(c.name, new THREE.BufferAttribute(new Float32Array(c.a), c.size));
  out.setIndex(tris); return out;
}

/** Has a material move what `stirred` marked. Last of all in its shader, once the paint has been laid by where everything stands at rest. */
export function stirring(mat: THREE.Material, mill: boolean) {
  const before = mat.onBeforeCompile.bind(mat), key = mat.customProgramCacheKey.bind(mat);
  mat.onBeforeCompile = (sh, r) => {
    before(sh, r);
    if (!sh.vertexShader.includes('vec4 tWorld')) return;
    sh.uniforms.uStirT = TIME;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>\nattribute vec4 aStir; uniform float uStirT;${mill ? '\nattribute vec3 aHub;' : ''}`)
      .replace('#include <logdepthbuf_vertex>', `if (aStir.w > 0.5) {
  mat4 sM = modelMatrix;
#ifdef USE_INSTANCING
  sM = modelMatrix * instanceMatrix;
#endif
  vec3 sGo = vec3(0.0); float sT = uStirT + sM[3].x * 0.41 + sM[3].z * 0.67;
  ${mill ? `vec3 sD = transformed - aHub; float sA = sT * (aStir.w - 3.0), sC = cos(sA);
  sGo = sD * sC + cross(aStir.xyz, sD) * sin(sA) + aStir.xyz * dot(aStir.xyz, sD) * (1.0 - sC) - sD;`
    : `float sU = aStir.y, sG = 0.62 + 0.38 * sin(sT * 0.47), sP = position.x * 0.9 + position.z * 1.3;
  sGo = vec3(aStir.x, 0.0, aStir.z) * (aStir.w > 1.5 ? sU * sG * (0.75 * sin(sT * 3.4 - sU * 3.6) + 0.4 * sin(sT * 5.9 - sU * 7.0 + sP))
    : sU * sG * (0.5 + 0.5 * sin(sT * 1.25) + 0.22 * (1.0 + sin(sT * 3.1 - sU * 5.0 + sP))));`}
  tWorld.xyz += mat3(sM) * sGo; mvPosition = viewMatrix * tWorld; gl_Position = projectionMatrix * mvPosition;
}
#include <logdepthbuf_vertex>`);
  };
  mat.customProgramCacheKey = () => key() + (mill ? 'mill' : 'stir');
  mat.needsUpdate = true;
}
