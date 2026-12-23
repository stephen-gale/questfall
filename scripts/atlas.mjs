// A mob's painted atlas out of its GLB, to recolour (scripts/guardian_tints.py):
//   node scripts/atlas.mjs <out dir> <mob> [<mob> ...]    writes <out dir>/<mob>.webp
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { mkdirSync, writeFileSync } from 'node:fs';

const [out, ...mobs] = process.argv.slice(2);
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
mkdirSync(out, { recursive: true });
for (const m of mobs) {
  const doc = await io.read(`public/models/${m}.glb`), tex = doc.getRoot().listMaterials().filter(x => !/_(kit|mane)$/.test(x.getName())).map(x => x.getBaseColorTexture()).find(Boolean);
  if (tex) writeFileSync(`${out}/${m}.webp`, tex.getImage()); else console.warn(`${m}: no atlas`);
}
