// A mob's painted atlas out of its GLB, to recolour (scripts/guardian_tints.py):
//   node scripts/atlas.mjs <out dir> <mob> [<mob> ...]    writes <out dir>/<mob>.webp
//   node scripts/atlas.mjs <out dir> <mob>:<bone>,<bone>    and <mob>.part.json: the atlas's triangles on those bones (a coat's `part`)
//   node scripts/atlas.mjs <out dir> <mob>@    and <mob>.place.bin, .place.json: where on the body each speck of the atlas lies (scripts/rares/patterns.py); @3 maps it three times as fine
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { mkdirSync, writeFileSync } from 'node:fs';

const [out, ...mobs] = process.argv.slice(2);
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
mkdirSync(out, { recursive: true });
for (const arg of mobs) {
  const [m, bones] = arg.replace(/@\d*$/, '').split(':');
  const doc = await io.read(`public/models/${m}.glb`), tex = doc.getRoot().listMaterials().filter(x => !/_(kit|mane)$/.test(x.getName())).map(x => x.getBaseColorTexture()).find(Boolean);
  if (tex) writeFileSync(`${out}/${m}.webp`, tex.getImage()); else console.warn(`${m}: no atlas`);
  const fine = arg.match(/@(\d*)$/); if (fine) place(doc, m, tex, +fine[1] || 1);
  if (!bones) continue;
  const on = bones.split(','), tris = [];
  for (const n of doc.getRoot().listNodes()) {
    const joints = n.getSkin()?.listJoints().map(j => j.getName());
    for (const p of (joints && n.getMesh()?.listPrimitives()) ?? []) {
      const [uv, weights, ids] = ['TEXCOORD_0', 'WEIGHTS_0', 'JOINTS_0'].map(a => p.getAttribute(a)), index = p.getIndices().getArray();
      const held = v => { const w = weights.getElement(v, []); return on.includes(joints[ids.getElement(v, [])[w.indexOf(Math.max(...w))]]); };
      for (let i = 0; i < index.length; i += 3) { const t = [...index.slice(i, i + 3)]; if (t.every(held)) tris.push(t.map(v => uv.getElement(v, []))); }
    }
  }
  writeFileSync(`${out}/${m}.part.json`, JSON.stringify(tris));
}

/** For each speck of the atlas: its place and which way it faces on the body as it was modelled (y up, z before it, m), and the bone it hangs on most. */
function place(doc, m, tex, fine) {
  const [w, h] = tex.getSize().map(x => x * fine), at = new Float32Array(w * h * 6), bone = new Int16Array(w * h).fill(-1), names = [];
  const times = (M, v, k) => [0, 1, 2].map(r => M[r] * v[0] + M[4 + r] * v[1] + M[8 + r] * v[2] + M[12 + r] * k), mul = (A, B) => { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = A[r] * B[c * 4] + A[4 + r] * B[c * 4 + 1] + A[8 + r] * B[c * 4 + 2] + A[12 + r] * B[c * 4 + 3]; return o; };
  for (const n of doc.getRoot().listNodes()) {
    const skin = n.getSkin(); if (!skin || !n.getMesh()) continue;
    const joints = skin.listJoints(), inv = skin.getInverseBindMatrices(), rest = joints.map((j, i) => mul(j.getWorldMatrix(), inv.getElement(i, [])));
    for (const p of n.getMesh().listPrimitives()) {
      if (p.getMaterial()?.getBaseColorTexture() !== tex) continue;
      const [pos, nor, uv, weights, ids] = ['POSITION', 'NORMAL', 'TEXCOORD_0', 'WEIGHTS_0', 'JOINTS_0'].map(a => p.getAttribute(a)), index = p.getIndices().getArray();
      const V = Array.from({ length: pos.getCount() }, (_, i) => {
        const ws = weights.getElement(i, []), js = ids.getElement(i, []), P = [0, 0, 0], N = [0, 0, 0], a = pos.getElement(i, []), b = nor.getElement(i, []); let sum = 0;
        ws.forEach((x, k) => { if (!x) return; sum += x; times(rest[js[k]], a, 1).forEach((v, r) => P[r] += v * x); times(rest[js[k]], b, 0).forEach((v, r) => N[r] += v * x); });
        const l = Math.hypot(...N) || 1, name = joints[js[ws.indexOf(Math.max(...ws))]].getName(); if (!names.includes(name)) names.push(name);
        const [u, v] = uv.getElement(i, []); return { d: [...P.map(x => x / (sum || 1)), ...N.map(x => x / l)], u: u * w - 0.5, v: v * h - 0.5, bone: names.indexOf(name) };
      });
      for (let i = 0; i < index.length; i += 3) {
        const [A, B, C] = [V[index[i]], V[index[i + 1]], V[index[i + 2]]], det = (B.u - A.u) * (C.v - A.v) - (C.u - A.u) * (B.v - A.v); if (Math.abs(det) < 1e-6 || Math.abs(det) > w * h / 60) continue; // (an eye is a ball with the whole sheet wrapped round it)
        const pad = 1.2 / Math.max(1, Math.sqrt(Math.abs(det)));
        for (let y = Math.max(0, Math.floor(Math.min(A.v, B.v, C.v) - 1)); y <= Math.min(h - 1, Math.max(A.v, B.v, C.v) + 1); y++) for (let x = Math.max(0, Math.floor(Math.min(A.u, B.u, C.u) - 1)); x <= Math.min(w - 1, Math.max(A.u, B.u, C.u) + 1); x++) {
          const b = ((x - A.u) * (C.v - A.v) - (C.u - A.u) * (y - A.v)) / det, c = ((B.u - A.u) * (y - A.v) - (x - A.u) * (B.v - A.v)) / det, k = y * w + x;
          if (b < -pad || c < -pad || b + c > 1 + pad || (bone[k] >= 0 && (b < 0 || c < 0 || b + c > 1))) continue;
          bone[k] = A.bone; for (let q = 0; q < 6; q++) at[k * 6 + q] = A.d[q] * (1 - b - c) + B.d[q] * b + C.d[q] * c;
        }
      }
    }
  }
  writeFileSync(`${out}/${m}.place.bin`, Buffer.concat([Buffer.from(at.buffer), Buffer.from(bone.buffer)])); writeFileSync(`${out}/${m}.place.json`, JSON.stringify({ w, h, names }));
}
