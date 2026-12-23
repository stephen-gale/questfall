// A mob's painted atlas out of its GLB, to recolour (scripts/guardian_tints.py):
//   node scripts/atlas.mjs <out dir> <mob> [<mob> ...]    writes <out dir>/<mob>.webp
//   node scripts/atlas.mjs <out dir> <mob>:<bone>,<bone>    and <mob>.part.json: the atlas's triangles on those bones (a coat's `part`)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { mkdirSync, writeFileSync } from 'node:fs';

const [out, ...mobs] = process.argv.slice(2);
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
mkdirSync(out, { recursive: true });
for (const arg of mobs) {
  const [m, bones] = arg.split(':');
  const doc = await io.read(`public/models/${m}.glb`), tex = doc.getRoot().listMaterials().filter(x => !/_(kit|mane)$/.test(x.getName())).map(x => x.getBaseColorTexture()).find(Boolean);
  if (tex) writeFileSync(`${out}/${m}.webp`, tex.getImage()); else console.warn(`${m}: no atlas`);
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
