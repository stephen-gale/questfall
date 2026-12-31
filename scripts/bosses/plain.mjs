// A built model unpacked for mould.py: floats, PNG pictures, no compression.   node scripts/bosses/plain.mjs <in.glb> <out.glb>
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dequantize } from '@gltf-transform/functions';
import { MeshoptDecoder } from 'meshoptimizer';
import sharp from 'sharp';
await MeshoptDecoder.ready;
const doc = await new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }).read(process.argv[2]);
await doc.transform(dequantize());
for (const a of doc.getRoot().listAccessors()) if (a.getNormalized() || !['JOINTS'].some(() => false) && a.getArray() instanceof Int16Array) { const n = [], out = []; for (let i = 0; i < a.getCount(); i++) { a.getElement(i, n); out.push(...n); } a.setArray(new Float32Array(out)).setNormalized(false); }
for (const t of doc.getRoot().listTextures()) t.setImage(await sharp(Buffer.from(t.getImage())).png().toBuffer()).setMimeType('image/png');
for (const e of doc.getRoot().listExtensionsUsed()) if (/meshopt|webp|quantization/i.test(e.extensionName)) e.dispose();
await new NodeIO().registerExtensions(ALL_EXTENSIONS).write(process.argv[3], doc);
