// Props as plain GLBs that Blender can open (the game's are packed: scripts/pack.mjs).
//   node scripts/unpack.mjs <out> <prop ...>
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize } from '@gltf-transform/functions';
import { MeshoptDecoder } from 'meshoptimizer';
import { existsSync, mkdirSync } from 'node:fs';
import sharp from 'sharp';

const [out, ...names] = process.argv.slice(2);
mkdirSync(out, { recursive: true });
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
for (const n of names) {
  const from = [`public/models/props/${n}.glb`, `public/models/${n}.glb`].find(f => existsSync(f));
  if (!from) { console.log('no', n); continue; }
  const doc = await io.read(from);
  await doc.transform(dequantize());
  for (const t of doc.getRoot().listTextures()) { t.setImage(new Uint8Array(await sharp(Buffer.from(t.getImage())).png().toBuffer())); t.setMimeType('image/png'); t.setURI(''); }
  for (const x of doc.getRoot().listExtensionsUsed()) if (/meshopt|quantization|webp/i.test(x.extensionName)) x.dispose();
  await io.write(`${out}/${n}.glb`, doc);
}
