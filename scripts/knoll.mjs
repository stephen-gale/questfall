// The highlands' grassy knoll (public/models/props/lm_hillock.glb, modelled by scripts/blender/lm_more4.py) given a foot
// that runs out into the ground: as modelled it's half an egg, standing on the moor with a hard edge all round.
// Run once on what lm_more4.py builds:
//
//   node scripts/knoll.mjs <the built lm_hillock.glb> [out]
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { save } from './pack.mjs';

const [from, out = 'public/models/props/lm_hillock.glb'] = process.argv.slice(2);
/** The knoll's half-width each way, its height, and the moor's own green (linear), which its foot takes on. */
const WIDE = [5.4, 4.3], HIGH = 1.45, MOOR = [0.13, 0.165, 0.042];
/** The egg as modelled: its middle and half-widths. */
const MID = -1.2, EGG = [4.42, 3.4];

await MeshoptDecoder.ready;
const doc = await new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }).read(from);
const node = doc.getRoot().listNodes().find(n => n.getMesh()), M = node.getWorldMatrix(), prim = node.getMesh().listPrimitives()[0];
const [P, N, C] = ['POSITION', 'NORMAL', 'COLOR_0'].map(s => prim.getAttribute(s)), I = prim.getIndices();
const pos = [], col = [], turf = [];
for (let i = 0; i < P.getCount(); i++) {
  const e = P.getElement(i, []), c = C.getElement(i, []).slice(0, 3), grass = c[1] > c[2] * 1.9;
  let [x, y, z] = [0, 1, 2].map(k => M[k] * e[0] + M[4 + k] * e[1] + M[8 + k] * e[2] + M[12 + k]);
  const under = y < MID - 0.02;
  if (grass) {
    const far = Math.min(1, Math.hypot(x / EGG[0], z / EGG[1])), round = Math.asin(far) / (Math.PI / 2), a = Math.atan2(z / EGG[1], x / EGG[0]), wave = 1 + 0.1 * Math.sin(a * 3 + 1) + 0.05 * Math.sin(a * 7);
    x = Math.cos(a) * round * WIDE[0] * wave; z = Math.sin(a) * round * WIDE[1] * wave; y = HIGH * (0.5 + 0.5 * Math.cos(Math.PI * round)) - 0.02 + 0.06 * Math.sin(x * 2.1) * Math.sin(z * 2.6) * (1 - round);
    const k = Math.min(1, Math.max(0, (round - 0.35) / 0.45)), light = 1.1 - 0.1 * round;
    for (let j = 0; j < 3; j++) c[j] = (c[j] * 0.5 + MOOR[j] * 0.5) * light * (1 - k) + MOOR[j] * k;
  } else y -= 0.25;
  pos.push([x, y, z]); col.push(c); turf.push(grass ? under ? 'under' : 'top' : 'rock');
}
const keep = [];
for (let i = 0; i < I.getCount(); i += 3) {
  const t = [0, 1, 2].map(k => I.getScalar(i + k));
  if (t.some(v => turf[v] === 'under') || t.every(v => pos[v][1] < -0.05)) continue;
  keep.push(...t);
}
// The grass's normals again, shared by corners in one place; the crag keeps its own.
const key = v => pos[v].map(x => Math.round(x * 200)).join(), sum = new Map();
for (let i = 0; i < keep.length; i += 3) {
  const [a, b, c] = keep.slice(i, i + 3).map(v => pos[v]), u = b.map((x, k) => x - a[k]), w = c.map((x, k) => x - a[k]);
  const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
  for (const v of keep.slice(i, i + 3)) { const s = sum.get(key(v)) ?? [0, 0, 0]; sum.set(key(v), s.map((x, k) => x + n[k])); }
}
const was = i => { const e = N.getElement(i, []); return [0, 1, 2].map(k => M[k] * e[0] + M[4 + k] * e[1] + M[8 + k] * e[2]); };
const used = [...new Set(keep)], at = new Map(used.map((v, i) => [v, i]));
const nrm = used.map(v => { const n = turf[v] === 'top' ? sum.get(key(v)) : was(v), l = Math.hypot(...n) || 1; return n.map(x => x / l); });
const buffer = doc.getRoot().listBuffers()[0], acc = (type, a) => doc.createAccessor().setType(type).setArray(a).setBuffer(buffer);
prim.setAttribute('POSITION', acc('VEC3', new Float32Array(used.flatMap(v => pos[v])))).setAttribute('NORMAL', acc('VEC3', new Float32Array(nrm.flat())))
  .setAttribute('COLOR_0', acc('VEC3', new Float32Array(used.flatMap(v => col[v])))).setIndices(acc('SCALAR', new Uint16Array(keep.map(v => at.get(v)))));
for (const a of [P, N, C, I]) a.dispose();
node.setMatrix([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);
await save(out, doc);
console.log('triangles', keep.length / 3);
