// What seats scenery in the ground (Steve, 2026-12-27: "All objects touching the ground need to feel like they belong. Like
// this tree for example is just a brown pole stuck on the plane"; "a simple alpha layer that is reused as a shadow blob"). Three
// things, on everything by themselves:
// - a tight dark edge where it meets the ground, in the shape its own model is cut by the ground: one draw for all in view
//   (the wide soft shadow it throws is shade.ts's);
// - the zone's own ground (dust, snow, sand) climbing the bottom half metre of it, in its paint (footPaint.ts);
// - roots spreading from the foot of every tree, made part of its trunk (`rooted`, world.ts).
import * as THREE from 'three';
import { CELL, type Prop, type Zone } from '../engine/world';
import { Pool } from './cull';
import { GROUND_OF } from './footPaint';

/** How dark the edge is. */
const DARK = 0.74;

type Part = { geometry: THREE.BufferGeometry; matrix: THREE.Matrix4 };
interface Foot { x: number; z: number; w: number; d: number }
/** Where a model meets the ground: its outline cut `at` up (the model's own metres), as points `step` apart. */
function outline(parts: Part[], at: number, step: number): [number, number][] {
  const out: [number, number][] = [], v = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()];
  for (const { geometry: g, matrix } of parts) {
    const p = g.getAttribute('position'), ix = g.index, n = ix ? ix.count : p.count;
    for (let t = 0; t < n; t += 3) {
      v.forEach((q, k) => q.fromBufferAttribute(p, ix ? ix.getX(t + k) : t + k).applyMatrix4(matrix));
      const cut: [number, number][] = [];
      for (let k = 0; k < 3; k++) { const s = v[k], e = v[(k + 1) % 3]; if ((s.y > at) !== (e.y > at)) { const u = (at - s.y) / (e.y - s.y); cut.push([s.x + (e.x - s.x) * u, s.z + (e.z - s.z) * u]); } }
      if (cut.length === 2) { const m = Math.max(1, Math.min(400, Math.ceil(Math.hypot(cut[1][0] - cut[0][0], cut[1][1] - cut[0][1]) / step))); for (let k = 0; k <= m; k++) out.push([cut[0][0] + (cut[1][0] - cut[0][0]) * k / m, cut[0][1] + (cut[1][1] - cut[0][1]) * k / m]); }
    }
  }
  return out;
}
const boxOf = (pts: [number, number][]): Foot => { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (const [x, z] of pts) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); } return { x: (x0 + x1) / 2, z: (z0 + z1) / 2, w: (x1 - x0) / 2, d: (z1 - z0) / 2 }; };

/** How far past the foot the sheet reaches (m); the kinds' outlines share one picture, a square of `S` pixels each, `N` a side. */
const PAD = 0.75, S = 64, N = 16;
const sheet = new Uint8Array(S * N * S * N), tex = new THREE.DataTexture(sheet, S * N, S * N, THREE.RedFormat); tex.magFilter = tex.minFilter = THREE.LinearFilter; tex.unpackAlignment = 1; tex.needsUpdate = true;
/** One kind's: how near (255 at it, 0 `PAD` off) each point is to where it meets the ground. */
function draw(pts: [number, number][], f: Foot, pad: number, at: number) {
  const W = (f.w + pad) * 2 / S, D = (f.d + pad) * 2 / S, far = new Float32Array(S * S).fill(1e6), x0 = f.x - f.w - pad, z0 = f.z - f.d - pad, near = new Int32Array(S * S).fill(-1);
  const see = (i: number, j: number, n: number) => { if (i < 0 || j < 0 || i >= S || j >= S || n < 0) return; const d = Math.hypot(x0 + (i + 0.5) * W - pts[n][0], z0 + (j + 0.5) * D - pts[n][1]); if (d < far[j * S + i]) { far[j * S + i] = d; near[j * S + i] = n; } };
  // (Only its outside edge: where its own pieces cross each other inside would show through it as glass.)
  const wall = new Uint8Array(S * S), out = new Uint8Array(S * S), cell = ([x, z]: [number, number]) => Math.min(S - 1, Math.max(0, Math.floor((z - z0) / D))) * S + Math.min(S - 1, Math.max(0, Math.floor((x - x0) / W)));
  for (const q of pts) wall[cell(q)] = 1;
  const go = [0]; out[0] = 1;
  while (go.length) { const k = go.pop()!, i = k % S, j = Math.floor(k / S); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const q = (j + b) * S + i + a; if (i + a >= 0 && i + a < S && j + b >= 0 && j + b < S && !out[q] && !wall[q]) { out[q] = 1; go.push(q); } } }
  const edge = (k: number) => out[k + 1] || out[k - 1] || out[k + S] || out[k - S];
  pts.forEach(([x, z], n) => edge(cell([x, z])) && see(Math.floor((x - x0) / W), Math.floor((z - z0) / D), n));
  for (let pass = 0; pass < 2; pass++) { // (each point's nearest handed on to its neighbours, down and back up)
    for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) for (const [a, b] of [[-1, 0], [0, -1], [-1, -1], [1, -1]]) if (i + a >= 0 && i + a < S && j + b >= 0) see(i, j, near[(j + b) * S + i + a]);
    for (let j = S - 1; j >= 0; j--) for (let i = S - 1; i >= 0; i--) for (const [a, b] of [[1, 0], [0, 1], [1, 1], [-1, 1]]) if (i + a >= 0 && i + a < S && j + b < S) see(i, j, near[(j + b) * S + i + a]);
  }
  const ox = (at % N) * S, oy = Math.floor(at / N) * S;
  for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) sheet[(oy + j) * S * N + ox + i] = i && j && i < S - 1 && j < S - 1 ? 255 * Math.max(0, 1 - far[j * S + i] / pad) : 0;
  tex.needsUpdate = true;
}
let mat: THREE.MeshLambertMaterial | null = null;
function material() {
  if (mat) return mat;
  mat = new THREE.MeshLambertMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  const before = mat.onBeforeCompile.bind(mat);
  mat.onBeforeCompile = (sh, r) => {
    Object.assign(sh.uniforms, GROUND_OF, { uFeet: { value: tex } });
    // (The sheet is flat, so its instance's scale upwards is free to say which outline it is.)
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vAt; varying float vHere;')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
#ifdef USE_INSTANCING
  { float l = length(instanceMatrix[1].xyz) + 0.02, n = floor(l) - 1.0; vHere = clamp(1.0 - (fract(l) - 0.02) / 0.9, 0.0, 1.0); vAt = (vec2(mod(n, ${N}.0), floor(n / ${N}.0)) + position.xz * 0.5 + 0.5) / ${N}.0; }
#endif`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vAt; varying float vHere;\nuniform sampler2D uFeet; uniform vec3 uFootGround;')
      .replace('#include <color_fragment>', `{
  float near = texture2D(uFeet, vAt).r * vHere;
  diffuseColor = vec4(uFootGround * 0.12, ${DARK} * pow(smoothstep(0.1, 1.0, near), 1.5));
}`);
    before(sh, r);
  };
  mat.customProgramCacheKey = () => 'feet';
  return mat;
}
const flat = new THREE.PlaneGeometry(2, 2, 2, 2).rotateX(-Math.PI / 2);
export function feetPool(group: THREE.Group) { const p = new Pool(flat, material(), 'feet', group, { cast: false, receive: false }, null, true); p.order = 0; return p; }

/** Each kind's foot and its place in the picture, the longest unused first: that's the one to go when it's full. */
const known = new Map<string, (Foot & { at: number; pad: number }) | null>();
const free = Array.from({ length: N * N }, (_, k) => k).reverse();
/** Outlines still to be drawn: one a frame, as each is a millisecond or so and a stretch of country can bring in thirty at once. */
const waiting: (() => void)[] = [];
export function drawFeet(all = false) { do waiting.shift()?.(); while (all && waiting.length); }
/** What lies flat, grows as loose leaves, or is a pool, a bridge or a floor of its own. */
const NOT = /grass|fern_|flower|tuft|reed|floor|rubble|lily|web$|web_|mountain|lake|oasis|springs|pool|bridge|jetty|dock|field_|furrow|(ritual|fel|binding|summoning)_circle|meeting_ring|_inlay|_lair_|puddle|cracks|_rug|dirt/;
function footed(kind: string, parts: Part[], k: number) {
  let f = known.get(kind);
  if (f !== undefined) { known.delete(kind); known.set(kind, f); return f; }
  const tall = Math.max(...parts.map(o => { if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); return new THREE.Box3().copy(o.geometry.boundingBox!).applyMatrix4(o.matrix).max.y; })) * k;
  const pad = Math.min(PAD, 0.22 + tall * 0.35) / k, cut = 0.08 / k, box = boxOf(outline(parts, cut, 1e6)), big = Math.max(box.w, box.d) * k;
  if (!(big > 0.05 && big < 22)) { known.set(kind, null); return null; }
  if (!free.length) for (const [was, g] of known) if (g) { known.delete(was); free.push(g.at); break; }
  const at = free.pop()!; f = { ...box, pad, at }; known.set(kind, f);
  const pts = outline(parts, cut, (Math.min(box.w, box.d) + pad) * 1.6 / S); // (now: the model may be let go before its turn comes)
  waiting.push(() => draw(pts, box, pad, at));
  return f;
}
/** The edges of a chunk's scenery, and whose each is. `laid`: on a dungeon's paving, a hair higher. */
export function feetSheets(z: Zone, kinds: { kind: string; parts: Part[]; props: Prop[] }[], laid: boolean): { at: THREE.Matrix4[]; of: Prop[] } {
  const out: THREE.Matrix4[] = [], of: Prop[] = [], q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), water = z.dungeons[0]?.water, deep = z.dungeons[0]?.deep;
  for (const { kind, parts, props } of kinds) {
    if (NOT.test(kind) || !props.length || !parts.length) continue;
    const f = footed(kind, parts, props[0].scale);
    if (!f) continue;
    for (const p of props) {
      const cell = `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`; if (water?.has(cell) || deep?.has(cell)) continue; // (none on the water)
      const c = Math.cos(p.rot), s = Math.sin(p.rot), x = f.x * p.scale, z = f.z * p.scale;
      of.push(p); out.push(new THREE.Matrix4().compose(new THREE.Vector3(p.x + x * c + z * s, (laid ? 0.12 : 0.035) + (p.y ?? 0), p.z - x * s + z * c), q.setFromAxisAngle(up, p.rot), new THREE.Vector3((f.w + f.pad) * p.scale, f.at + 1, (f.d + f.pad) * p.scale)));
    }
  }
  return { at: out, of };
}

/** Roots spreading from a tree's foot, made part of its trunk (its own colour and paint): the same draw, some 180 triangles more. */
export function rooted(part: { geometry: THREE.BufferGeometry; matrix: THREE.Matrix4 }, seed: number): THREE.BufferGeometry | null {
  const g = part.geometry, foot = boxOf(outline([part], 0.05, 1e6));
  if (!(foot.w > 0) || Math.max(foot.w, foot.d) > 1.2) return null;
  // (One that already spreads at the foot, thin above it, keeps its own.)
  const above = boxOf(outline([part], (foot.w + foot.d) * 1.3, 1e6)); if (!(above.w + above.d > (foot.w + foot.d) * 0.6)) return null;
  const R = (foot.w + foot.d) / 2, N = 30, H = R * 2.6, levels: [number, number, number][] = [[H, 0.93, 0], [H * 0.45, 1.05, 0.3], [H * 0.17, 1.12, 0.62], [-0.07, 1.15, 1.2]];
  const pos: number[] = [], pt = (a: number, l: [number, number, number]) => { const lobe = Math.pow(Math.max(0, Math.abs(Math.cos(a * 5 / 2 + seed + Math.sin(a + seed) * 0.5))), 3), r = R * (l[1] + l[2] * lobe * (0.8 + 0.35 * Math.sin(a * 2 + seed))); return [foot.x + Math.cos(a) * r, l[0], foot.z + Math.sin(a) * r]; };
  for (let l = 0; l < levels.length - 1; l++) for (let k = 0; k < N; k++) {
    const a = k / N * 6.2832, b = (k + 1) % N / N * 6.2832, A = pt(a, levels[l]), B = pt(b, levels[l]), C = pt(a, levels[l + 1]), D = pt(b, levels[l + 1]);
    pos.push(...A, ...B, ...C, ...B, ...D, ...C);
  }
  const add = new THREE.BufferGeometry(); add.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); add.computeVertexNormals();
  { // (smooth round the trunk)
    const p = add.getAttribute('position'), n = add.getAttribute('normal'), sum = new Map<string, THREE.Vector3>(), key = (k: number) => `${p.getX(k).toFixed(3)},${p.getY(k).toFixed(3)},${p.getZ(k).toFixed(3)}`;
    for (let k = 0; k < p.count; k++) { const s = sum.get(key(k)) ?? sum.set(key(k), new THREE.Vector3()).get(key(k))!; s.add(new THREE.Vector3().fromBufferAttribute(n, k)); }
    for (let k = 0; k < p.count; k++) { const s = sum.get(key(k))!.clone().normalize(); n.setXYZ(k, s.x, s.y, s.z); }
  }
  add.applyMatrix4(part.matrix.clone().invert());
  // (Everything else about a corner, its place in the palette, taken from the trunk's lowest.)
  const p = g.getAttribute('position'), v = new THREE.Vector3(); let low = 0, best = 1e9;
  for (let k = 0; k < p.count; k++) { v.fromBufferAttribute(p, k).applyMatrix4(part.matrix); if (v.y < best) { best = v.y; low = k; } }
  const out = new THREE.BufferGeometry(), old = p.count, extra = pos.length / 3;
  for (const [name, at] of Object.entries(g.attributes)) {
    const size = at.itemSize, data = new Float32Array((old + extra) * size), mine = name === 'position' || name === 'normal' ? add.getAttribute(name) : null;
    for (let k = 0; k < old + extra; k++) for (let c = 0; c < size; c++) data[k * size + c] = k < old ? at.getComponent(k, c) : mine ? mine.getComponent(k - old, c) : at.getComponent(low, c);
    out.setAttribute(name, new THREE.BufferAttribute(data, size));
  }
  const ix = g.index, n = ix ? ix.count : old, idx = new Uint32Array(n + extra);
  for (let k = 0; k < n; k++) idx[k] = ix ? ix.getX(k) : k; for (let k = 0; k < extra; k++) idx[n + k] = old + k;
  out.setIndex(new THREE.BufferAttribute(idx, 1)); out.computeBoundingSphere();
  if (!g.boundingBox) g.computeBoundingBox(); out.boundingBox = g.boundingBox!.clone(); // (the trunk's alone: its roots hide no one, behind.ts)
  return out;
}
