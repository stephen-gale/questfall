// The class sets of Tiers 2 to 10, and Tier 0's helms and shoulders that have one (scripts/blender/tiers.py), a file for each on each race's body, fetched only when worn
// (src/ui/tierSets.ts), and the bosses' own pieces with models of their own (iconic.py):  node scripts/build-tiers.mjs <dir> [set ...]
// <dir> holds what tiers.py wrote for each class and race: <class>[_<race>]/tier_<class><tier>.glb (and .png, its painted
// atlas, the same on every race: one webp a set).
import { existsSync, mkdirSync, readdirSync, statSync } from 'node:fs';
import sharp from 'sharp';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, meshopt, prune, weld } from '@gltf-transform/functions';
import { MeshoptEncoder } from 'meshoptimizer';
import { smoothNormals } from './smooth.mjs';
import { HOOFED, bareHooves } from './hoofed.mjs';
import { save } from './pack.mjs';

const [dir, ...only] = process.argv.slice(2), OUT = 'public/models/tiers';
if (!dir) throw new Error('usage: node scripts/build-tiers.mjs <dir> [set ...]');
mkdirSync(OUT, { recursive: true });
await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder });
let total = 0;
for (const who of readdirSync(dir).sort()) for (const f of readdirSync(`${dir}/${who}`)) {
  const set = f.match(/^tier_([a-z]+\d+|(?:plate|leather|cloth|mail)_\w+)\.glb$/)?.[1], one = set?.includes('_'); // (one: a boss's own piece, iconic.py, painted at half the size)
  if (!set || (only.length && !only.includes(set))) continue;
  const race = who.split('_')[1], doc = await io.read(`${dir}/${who}/${f}`), atlas = `${OUT}/${set}.webp`;
  if (!existsSync(atlas) || statSync(atlas).mtimeMs < statSync(`${dir}/${who}/tier_${set}.png`).mtimeMs) await sharp(`${dir}/${who}/tier_${set}.png`).resize(...(one ? [512, 256] : [1024, 512])).webp({ quality: 88 }).toFile(atlas);
  for (const a of doc.getRoot().listAnimations()) a.dispose();
  for (const t of doc.getRoot().listTextures()) t.dispose();
  for (const n of doc.getRoot().listNodes()) if (n.getMesh() && !n.getName().startsWith('Tier_')) n.dispose();
  if (HOOFED.has(race)) bareHooves(doc);
  await doc.transform(prune({ keepAttributes: true, keepLeaves: true }), dedup(), weld(), smoothNormals(45), meshopt({ encoder: MeshoptEncoder }));
  const out = `${OUT}/${set}${race ? `_${race}` : ''}.glb`;
  await save(out, doc); total += statSync(out).size;
}
console.log(`${readdirSync(OUT).length} files, ${(total / 1e6).toFixed(1)} MB of models`);
