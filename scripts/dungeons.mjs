// Ships the dungeons' scenery (built by scripts/blender/dungeonkit.py into a folder) to public/models/props/dg_*.glb, and
// what the engine needs to know of each piece (how far it reaches, where it's solid, what light it gives) to
// src/engine/dungeonModels.ts:
//   python scripts/blender/dungeonkit.py /tmp/dg && node scripts/dungeons.mjs /tmp/dg
// Each piece is one mesh with its colours on its corners, drawn in one go: what glows in it is marked by a corner's alpha
// (0 glows, 1 doesn't: ui/world.ts `glowing`), rather than being a second mesh with a material of its own.
import { Logger, NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, meshopt, prune, weld } from '@gltf-transform/functions';
import { MeshoptEncoder } from 'meshoptimizer';
import { readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { save } from './pack.mjs';

const dir = process.argv[2], only = process.argv[3]?.split(','); // (`only`: just the pieces whose names start so, as dg_gw,dg_he: the rest are left as they are)
await MeshoptEncoder.ready;
const io = new NodeIO().setLogger(new Logger(Logger.Verbosity.ERROR)).registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder });
const names = readdirSync(dir).filter(f => /^dg_.*\.glb$/.test(f)).map(f => f.slice(0, -4)).sort();
let bytes = 0;
for (const name of names) {
  if (only && !only.some(o => name.startsWith(o))) continue;
  const doc = await io.read(`${dir}/${name}.glb`), root = doc.getRoot(), buffer = root.listBuffers()[0], mesh = root.listMeshes()[0], prims = mesh.listPrimitives();
  const count = prims.reduce((n, p) => n + p.getAttribute('POSITION').getCount(), 0), tris = prims.reduce((n, p) => n + p.getIndices().getCount(), 0);
  const pos = new Float32Array(count * 3), nrm = new Float32Array(count * 3), col = new Uint8Array(count * 4), idx = new Uint32Array(tris);
  let v = 0, i = 0;
  for (const p of prims) {
    const P = p.getAttribute('POSITION'), N = p.getAttribute('NORMAL'), C = p.getAttribute('COLOR_0'), I = p.getIndices(), glows = p.getMaterial().getName().includes('_glow');
    for (let k = 0; k < P.getCount(); k++) {
      pos.set(P.getElement(k, []), (v + k) * 3); nrm.set(N.getElement(k, []), (v + k) * 3);
      const c = C.getElement(k, []); col.set([...c.slice(0, 3).map(x => Math.round(Math.min(1, x) * 255)), glows ? 0 : 255], (v + k) * 4);
    }
    for (let k = 0; k < I.getCount(); k++) idx[i++] = I.getScalar(k) + v;
    v += P.getCount();
  }
  const one = doc.createPrimitive()
    .setAttribute('POSITION', doc.createAccessor().setType('VEC3').setArray(pos).setBuffer(buffer))
    .setAttribute('NORMAL', doc.createAccessor().setType('VEC3').setArray(nrm).setBuffer(buffer))
    .setAttribute('COLOR_0', doc.createAccessor().setType('VEC4').setArray(col).setNormalized(true).setBuffer(buffer))
    .setIndices(doc.createAccessor().setType('SCALAR').setArray(idx).setBuffer(buffer))
    .setMaterial(doc.createMaterial('dg').setRoughnessFactor(0.92).setMetallicFactor(0));
  for (const p of prims) mesh.removePrimitive(p);
  mesh.addPrimitive(one);
  await doc.transform(prune(), dedup(), weld(), meshopt({ encoder: MeshoptEncoder }));
  const out = `public/models/props/${name}.glb`;
  await save(out, doc);
  bytes += statSync(out).size;
}
const FILE = 'src/engine/dungeonModels.ts', mine = n => !only || only.some(o => n.startsWith(o));
const kept = only ? readFileSync(FILE, 'utf8').split('\n').filter(r => /^  dg_/.test(r) && !mine(r.trim())) : [];
const rows = [...kept, ...names.filter(mine).map(n => { const { r, b, l } = JSON.parse(readFileSync(`${dir}/${n}.json`)); return `  ${n}: { r: ${r}, b: ${JSON.stringify(b)}${l.length ? `, l: ${JSON.stringify(l)}` : ''} },`; })].sort((a, b) => (a.split(':')[0] < b.split(':')[0] ? -1 : 1));
writeFileSync(FILE, `// Made by scripts/dungeons.mjs from the models in scripts/blender/dg_*.py: don't edit by hand.
// Each piece of the dungeons' scenery: how far it reaches from its middle (m), where it's solid ([x, z, radius], its own
// frame, its front toward +z) and the light it gives ([x, z, reach, colour]).
export interface DungeonModel { r: number; b: [number, number, number][]; l?: [number, number, number, number][] }
export const DG_MODEL: Record<string, DungeonModel> = {
${rows.join('\n')}
};
`);
console.log(`${names.filter(mine).length} pieces, ${(bytes / 1048576).toFixed(1)} MB`);
