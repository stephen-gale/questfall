// The game's models as Blender can read them, for cast.py (public/models/*.glb are packed: scripts/pack.mjs).
//   node scripts/icons/unpack.mjs <out dir> <name> ...
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize } from '@gltf-transform/functions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }), [out, ...names] = process.argv.slice(2);
for (const m of names) {
  const d = await io.read(`public/models/${m}.glb`); await d.transform(dequantize());
  for (const e of d.getRoot().listExtensionsUsed()) if (/meshopt|quantization/i.test(e.extensionName)) e.dispose();
  await io.write(`${out}/${m}.glb`, d);
}
