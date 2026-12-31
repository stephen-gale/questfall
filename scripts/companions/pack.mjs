// The companions' bodies as make.py leaves them -> public/models: each GLB with its picture as webp, packed, and each other coat as pet-<name>.webp.   node scripts/companions/pack.mjs <dir> [body ...]
import { NodeIO } from '@gltf-transform/core';
import { EXTMeshoptCompression, EXTTextureWebP } from '@gltf-transform/extensions';
import { MeshoptEncoder } from 'meshoptimizer';
import { readdirSync } from 'node:fs';
import sharp from 'sharp';
import { save } from '../pack.mjs';
const [dir, ...only] = process.argv.slice(2), io = new NodeIO(), Q = { quality: 88, effort: 6 };
await MeshoptEncoder.ready;
for (const f of readdirSync(dir)) {
  if (f.endsWith('.glb') && (!only.length || only.includes(f.slice(0, -4)))) {
    const doc = await io.read(`${dir}/${f}`);
    doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER }); doc.createExtension(EXTTextureWebP).setRequired(true);
    for (const t of doc.getRoot().listTextures()) t.setImage(await sharp(Buffer.from(t.getImage())).webp(Q).toBuffer()).setMimeType('image/webp');
    await save(`public/models/${f}`, doc);
  } else if (f.endsWith('.png') && !only.length) await sharp(`${dir}/${f}`).webp(Q).toFile(`public/models/${f.replace('.png', '.webp')}`);
}
