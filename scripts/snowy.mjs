// The snow zones' pines and bushes (public/models/props/sn_pine_1 to _5, sn_bush_1 and _2): the green ones with snow
// lying on each tier of boughs, or on what faces the sky, running out unevenly so the dark tips show. (The Ultimate
// Nature Pack's own snow was flat white plates.)
//
//   node scripts/snowy.mjs
import { Document, NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { save } from './pack.mjs';

const PROPS = 'public/models/props/';
/** What each is made from, how much bigger, how level a face must be to hold snow; for a pine, how far down each tier the
 *  snow reaches instead. */
const PLANTS = {
  sn_bush_1: ['f_bush_1_d', 1.15, 0.6], sn_bush_2: ['f_bush_4_d', 1.35, 0.42],
  ...Object.fromEntries([1, 2, 3, 4, 5].map(k => [`sn_pine_${k}`, [`un_pine_${k}`, 1, 0.5, true]])),
};
const DEPTH = 0.05, GREEN = [0.08, 0.17, 0.06], SNOW = [0.86, 0.9, 0.97];

await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const sub = (a, b) => a.map((x, i) => x - b[i]), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };

for (const [name, [from, scale, level, pine]] of Object.entries(PLANTS)) {
  const src = await io.read(`${PROPS}${from}.glb`), tris = [], wood = [];
  for (const node of src.getRoot().listNodes()) for (const p of node.getMesh()?.listPrimitives() ?? []) {
    const P = p.getAttribute('POSITION'), I = p.getIndices(), M = node.getWorldMatrix();
    const at = i => { const e = P.getElement(i, []); return [0, 1, 2].map(k => (M[k] * e[0] + M[4 + k] * e[1] + M[8 + k] * e[2] + M[12 + k]) * scale); };
    for (let i = 0; i < I.getCount(); i += 3) (p.getMaterial().getName() === 'Wood' ? wood : tris).push([0, 1, 2].map(k => at(I.getScalar(i + k))));
  }
  // Corners in one place share a normal, so the leaves are round.
  const key = v => v.map(x => Math.round(x * 500)).join(), round = new Map();
  const face = t => cross(sub(t[1], t[0]), sub(t[2], t[0]));
  for (const t of [...tris, ...wood]) for (const v of t) { const n = round.get(key(v)) ?? [0, 0, 0]; round.set(key(v), n.map((x, i) => x + face(t)[i])); }
  // A pine's tiers: faces joined to each other, each tier with its own top and bottom.
  const root = new Map(), find = k => { while (root.has(k) && root.get(k) !== k) k = root.get(k); return k; }, tier = new Map();
  for (const t of tris) { const [a, b, c] = t.map(v => find(key(v))); root.set(a, a); root.set(b, a); root.set(c, a); }
  for (const v of tris.flat()) { const k = find(key(v)), r = tier.get(k) ?? [1e9, -1e9]; tier.set(k, [Math.min(r[0], v[1]), Math.max(r[1], v[1])]); }
  // How snowy a corner is: how far it faces the sky, unevenly round the plant. Faces are cut where that crosses nought.
  const snow = v => {
    const up = unit(round.get(key(v)))[1];
    if (!pine) return up - level + 0.2 * Math.sin(v[0] * 9 + v[2] * 4) * Math.cos(v[2] * 8 - v[0] * 3) + 0.25 * (v[1] / top - 0.7);
    const [low, high] = tier.get(find(key(v))), a = Math.atan2(v[2], v[0]);
    return Math.min(up + 0.25, (v[1] - low) / (high - low || 1) - level + 0.16 * Math.sin(a * 5 + low * 9) + 0.12 * Math.sin(a * 11 + low * 4));
  };
  const top = Math.max(...tris.flat().map(v => v[1])), leaves = [], cap = [], edge = new Set();
  for (const t of tris) {
    if (unit(face(t))[1] < -0.3) continue; // (a tier's underside: the camera's always above)
    const f = t.map(snow), cut = t.map((v, i) => { const j = (i + 1) % 3; if (f[i] > 0 === f[j] > 0) return null;
      const at = f[i] / (f[i] - f[j]), n = [0, 1, 2].map(k => { const [a, b] = [v, t[j]].map(c => unit(round.get(key(c)))[k]); return a + (b - a) * at; });
      const m = v.map((x, k) => x + (t[j][k] - x) * at); if (!round.has(key(m))) round.set(key(m), n); edge.add(key(m)); return m; });
    for (const [list, side] of [[cap, true], [leaves, false]]) {
      const ring = t.flatMap((v, i) => [...(f[i] > 0 === side ? [v] : []), ...(cut[i] ? [cut[i]] : [])]);
      for (let i = 2; i < ring.length; i++) list.push([ring[0], ring[i - 1], ring[i]]);
    }
  }

  const doc = new Document(), buffer = doc.createBuffer(), mesh = doc.createMesh(name);
  const part = (material, colour, list, lift) => {
    const pos = [], nrm = [], index = [], seen = new Map();
    for (const t of list) for (const v of t) {
      const k = key(v), n = unit(round.get(k));
      if (!seen.has(k)) { seen.set(k, pos.length / 3); const up = lift && !edge.has(k) ? DEPTH : 0; pos.push(...v.map((x, i) => x + n[i] * up)); nrm.push(...n); }
      index.push(seen.get(k));
    }
    const acc = (type, a) => doc.createAccessor().setType(type).setArray(a).setBuffer(buffer);
    mesh.addPrimitive(doc.createPrimitive().setAttribute('POSITION', acc('VEC3', new Float32Array(pos))).setAttribute('NORMAL', acc('VEC3', new Float32Array(nrm)))
      .setIndices(acc('SCALAR', new Uint16Array(index))).setMaterial(doc.createMaterial(material).setBaseColorFactor([...colour, 1]).setRoughnessFactor(1).setMetallicFactor(0)));
    return index.length / 3;
  };
  const green = part('Green', GREEN, leaves, false), white = part('Snow', SNOW, cap, true);
  if (wood.length) part('Wood', [0.18, 0.08, 0.07], wood, false);
  doc.createScene().addChild(doc.createNode(name).setMesh(mesh));
  await save(`${PROPS}${name}.glb`, doc);
  console.log(name, 'leaves', green, 'snow', white);
}
