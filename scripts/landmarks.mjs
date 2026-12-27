// Ships the landmarks' scenery and the Wizard's Sanctum (built by scripts/blender/lm_*.py and sanctum.py into a folder) to public/models/props/, compressed as
// the rest of the scenery is (meshopt):
//   for f in scripts/blender/lm_*.py; do python "$f" /tmp/lm; done && node scripts/landmarks.mjs /tmp/lm
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, joinPrimitives, meshopt, prune, weld } from '@gltf-transform/functions';
import { MeshoptEncoder } from 'meshoptimizer';
import { readdirSync, statSync } from 'node:fs';
import { save } from './pack.mjs';

/** What each part is made of (its material's name, `<model>~wood`: scripts/blender/matter.py) into its corners' alpha, and all of them one mesh
 *  again. Under a half means light (living.ts), so they're all over it; `MATTER` in src/ui/paint.ts reads them. */
const MATTER = { rock: 0.6, plain: 0.7, stone: 0.8, wood: 0.9 };
function matter(doc) {
  for (const mesh of doc.getRoot().listMeshes()) {
    const body = mesh.listPrimitives().filter(p => !/_glow\d*$/.test(p.getMaterial()?.getName() ?? ''));
    if (!body.some(p => p.getMaterial()?.getName().includes('~'))) continue;
    const mat = body[0].getMaterial(), name = mat.getName().split('~')[0];
    for (const p of body) {
      const c = p.getAttribute('COLOR_0'), a = MATTER[p.getMaterial().getName().split('~')[1]] ?? 1, out = new Uint8Array(c.getCount() * 4), e = [];
      for (let i = 0; i < c.getCount(); i++) { c.getElement(i, e); for (let k = 0; k < 3; k++) out[i * 4 + k] = Math.round(e[k] * 255); out[i * 4 + 3] = Math.round(a * 255); }
      p.setAttribute('COLOR_0', doc.createAccessor().setType('VEC4').setArray(out).setNormalized(true).setBuffer(c.getBuffer())).setMaterial(mat);
    }
    mat.setName(name);
    if (body.length > 1) { const one = joinPrimitives(body); for (const p of body) { mesh.removePrimitive(p); p.dispose(); } mesh.addPrimitive(one); }
  }
}

const dir = process.argv[2];
await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder });
for (const f of readdirSync(dir).filter(f => /^(lm_|gn_|t_sanctum|t_quest_board)/.test(f) && f.endsWith('.glb')).sort()) {
  const doc = await io.read(`${dir}/${f}`);
  matter(doc);
  await doc.transform(prune(), dedup(), weld(), meshopt({ encoder: MeshoptEncoder }));
  const out = `public/models/props/${f}`;
  await save(out, doc);
  console.log(f.padEnd(26), `${(statSync(out).size / 1024).toFixed(0)} KB`);
}
