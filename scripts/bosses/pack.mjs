// Bosses as mould.py leaves them -> public/models: each GLB with its picture as webp, packed, and each coat as g-<name>.webp.   node scripts/bosses/pack.mjs <dir>
import { NodeIO } from '@gltf-transform/core';
import { EXTMeshoptCompression, EXTTextureWebP } from '@gltf-transform/extensions';
import { MeshoptEncoder } from 'meshoptimizer';
import { readdirSync } from 'node:fs';
import sharp from 'sharp';
import { save } from '../pack.mjs';
const [dir] = process.argv.slice(2), Q = { quality: 86, effort: 6 };
await MeshoptEncoder.ready;
for (const f of readdirSync(dir)) {
  if (f.endsWith('.glb')) {
    const doc = await new NodeIO().read(`${dir}/${f}`);
    doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER }); doc.createExtension(EXTTextureWebP).setRequired(true);
    for (const t of doc.getRoot().listTextures()) t.setImage(await sharp(Buffer.from(t.getImage())).webp(Q).toBuffer()).setMimeType('image/webp');
    await save(`public/models/${f}`, doc);
  } else if (f.endsWith('.png')) await sharp(`${dir}/${f}`).webp(Q).toFile(`public/models/${f.replace('.png', '.webp')}`);
}
