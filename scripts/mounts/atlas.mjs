// The atlas each mount's coats are painted from, out of the model it's on:  node scripts/mounts/atlas.mjs <dir> elekk drake mount_wolf ...
// (elekk: mount_elekk's; a name with mount_ keeps it), as <dir>/<name>.webp for coats.py.
import { writeFileSync, mkdirSync } from 'node:fs';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
const [dir, ...names] = process.argv.slice(2), io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
mkdirSync(dir, { recursive: true });
for (const n of names) {
  const doc = await io.read(`public/models/${n.startsWith('mount_') ? n : `mount_${n}`}.glb`);
  const coat = doc.getRoot().listNodes().find(o => o.getName().startsWith('coat') && o.getMesh()) ?? doc.getRoot().listNodes().find(o => o.getMesh());
  const im = coat.getMesh().listPrimitives().map(p => p.getMaterial()?.getBaseColorTexture()?.getImage()).find(Boolean);
  if (im) writeFileSync(`${dir}/${n}.webp`, im); console.log(n, im ? `${im.length >> 10} KB` : 'no atlas');
}
