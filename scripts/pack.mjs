// Makes the built models' files smaller without changing how they look (2026-12-24: the published site was at 760 MB of
// GitHub Pages' 1 GB):
//   - a texture kept lossless is stored near-lossless: no channel of any pixel more than 4 steps of 255 out;
//   - a bone's place or size that no clip ever moves from where it rests is left out of the clips (the mixer leaves the
//     bone be). Turns are kept, rest or not: the game fits its shared moves to them (src/ui/moves.ts);
//   - normals and turns are written through meshopt's filters again, where a later step had lost them;
//   - the glTF's own words go without the defaults, and numbers without the digits a float can't hold.
// Shapes, skins, materials and every other key are as they were. A model already packed (marked in its extras) is left alone,
// so it can be run again; every script that makes or changes a model writes it with `save`, which packs it.
//
//   node scripts/pack.mjs [--check] [files or dirs ...]   (default: public/models and its props, tiers and wear; --check only says
//   which aren't packed yet)
import { Logger, NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions';
import { prune } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';
import { availableParallelism } from 'node:os';
import { readdirSync, readFileSync, renameSync, statSync, writeFileSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import sharp from 'sharp';

/** How far a bone may be from its rest and still be at it (metres, or a share of its size): well under what 16 bits hold. */
const STILL = 1e-4;
const NEAR = { nearLossless: true, quality: 40, effort: 6 };

const lossless = b => b.toString('latin1', 12, 16) === 'VP8L' || b.toString('latin1', 12, 16) === 'VP8X' && b.includes('VP8L');
/** A lossless webp stored near-lossless; as it was, if that's hardly smaller (it's been done). */
async function lighter(bytes) {
  const b = Buffer.from(bytes);
  if (!lossless(b)) return null;
  const out = await sharp(b).webp(NEAR).toBuffer();
  return out.length < b.length * 0.88 ? out : null;
}

/** Whether every key of a channel has its bone where it rests. */
function resting(channel) {
  const path = channel.getTargetPath(), node = channel.getTargetNode();
  if (!node || path !== 'translation' && path !== 'scale') return false;
  const rest = path === 'scale' ? node.getScale() : node.getTranslation(), out = channel.getSampler().getOutput(), e = [];
  for (let i = 0; i < out.getCount(); i++) { out.getElement(i, e); if (e.some((v, k) => Math.abs(v - rest[k]) > STILL)) return false; }
  return true;
}
const end = c => { const t = c.getSampler().getInput(); return t.getScalar(t.getCount() - 1); };

function stillBones(doc) {
  const clips = doc.getRoot().listAnimations(), all = clips.flatMap(a => a.listChannels()), key = c => `${c.getTargetPath()}`;
  // (Only what rests in every clip: one clip blending into another would otherwise pull a bone toward its rest or not by turns.)
  const moved = new Map();
  for (const c of all) if (!resting(c)) moved.set(c.getTargetNode(), (moved.get(c.getTargetNode()) ?? new Set()).add(key(c)));
  for (const a of clips) {
    const channels = a.listChannels(), kept = channels.filter(c => moved.get(c.getTargetNode())?.has(key(c))), long = Math.max(...channels.map(end));
    // (A clip is as long as its longest track, so one that long stays.)
    const spare = kept.some(c => end(c) > long - 1e-4) ? null : channels.find(c => end(c) > long - 1e-4);
    for (const c of channels) if (!kept.includes(c) && c !== spare) { const s = c.getSampler(); c.dispose(); if (!a.listChannels().some(o => o.getSampler() === s)) s.dispose(); }
  }
}

/** The GLB's words said shorter. */
function terse(glb) {
  const b = Buffer.from(glb), n = b.readUInt32LE(12), j = JSON.parse(b.toString('utf8', 20, 20 + n));
  const short = v => { if (Number.isInteger(v)) return v; for (let d = 6; d < 10; d++) { const s = +v.toPrecision(d); if (Math.fround(s) === Math.fround(v)) return s; } return v; };
  for (const a of j.accessors ?? []) {
    if (a.normalized === false) delete a.normalized;
    if (a.byteOffset === 0) delete a.byteOffset;
    for (const k of ['min', 'max']) if (a[k]) a[k] = a[k].map(short);
  }
  for (const v of j.bufferViews ?? []) { if (v.byteOffset === 0) delete v.byteOffset; const e = v.extensions?.EXT_meshopt_compression; if (e?.byteOffset === 0) delete e.byteOffset; if (e?.filter === 'NONE') delete e.filter; }
  for (const a of j.animations ?? []) for (const s of a.samplers) if (s.interpolation === 'LINEAR') delete s.interpolation;
  for (const o of j.nodes ?? []) for (const k of ['translation', 'rotation', 'scale', 'matrix']) if (o[k]) o[k] = o[k].map(short);
  let text = Buffer.from(JSON.stringify(j)); text = Buffer.concat([text, Buffer.alloc((4 - text.length % 4) % 4, 0x20)]);
  const head = Buffer.from(b.subarray(0, 20)), rest = b.subarray(20 + n);
  head.writeUInt32LE(20 + text.length + rest.length, 8); head.writeUInt32LE(text.length, 12);
  return Buffer.concat([head, text, rest]);
}

let io;
async function ready() {
  if (!io) { await MeshoptDecoder.ready; await MeshoptEncoder.ready; io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder }); }
}
/** A GLB's bytes packed. Null: it is already. */
export async function pack(bytes) {
  await ready();
  const doc = await io.readBinary(bytes), root = doc.getRoot();
  if (root.getExtras().packed) return null;
  for (const t of root.listTextures()) { const out = t.getImage() && t.getMimeType() === 'image/webp' && await lighter(t.getImage()); if (out) t.setImage(out); }
  if (root.listAnimations().length) { stillBones(doc); await doc.setLogger(new Logger(Logger.Verbosity.WARN)).transform(prune({ propertyTypes: ['Accessor'], keepAttributes: true, keepLeaves: true, keepIndices: true })); }
  // (Written with meshopt's filters, as they were first built: a model read and written since, by slim.mjs or smooth.mjs, had lost them.)
  if (root.listExtensionsUsed().some(e => e instanceof EXTMeshoptCompression)) doc.createExtension(EXTMeshoptCompression).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER });
  root.setExtras({ ...root.getExtras(), packed: true });
  return terse(await io.writeBinary(doc));
}
/** A file, a model or an atlas, packed where it lies. How many bytes it was and is. */
export async function packFile(f) {
  const was = readFileSync(f), out = f.endsWith('.glb') ? await pack(was) : await lighter(was);
  if (!out) return [was.length, was.length];
  writeFileSync(f + '.new', out); renameSync(f + '.new', f);
  return [was.length, out.length];
}

/** A model written to its file, packed: what every script that makes or changes one ends with, in place of io.write. */
export async function save(f, doc) {
  const { packed, ...extras } = doc.getRoot().getExtras(); doc.getRoot().setExtras(extras);
  await ready(); writeFileSync(f, await pack(await io.writeBinary(doc)));
}

const packed = f => { const b = readFileSync(f); return /"packed":true/.test(b.toString('latin1', 20, 20 + b.readUInt32LE(12))); };
if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const args = process.argv.slice(2), check = args.includes('--check'), targets = args.filter(a => !a.startsWith('--'));
  const files = (targets.length ? targets : ['public/models', 'public/models/props', 'public/models/tiers', 'public/models/wear', 'public/models/coats'])
    .flatMap(t => statSync(t).isDirectory() ? readdirSync(t).filter(f => /\.(glb|webp)$/.test(f)).map(f => join(t, f)) : [t]);
  if (check) { const left = files.filter(f => f.endsWith('.glb') && !packed(f)); console.log(left.join('\n') || 'All packed.'); process.exit(left.length ? 1 : 0); }
  if (files.length > 40 && !args.includes('--part')) {
    // (Many: shared out among the cores.)
    const n = Math.max(1, availableParallelism() - 1), parts = Array.from({ length: n }, () => []);
    files.map(f => [f, statSync(f).size]).sort((a, b) => b[1] - a[1]).forEach(([f], i) => parts[i % n].push(f));
    const size = () => files.reduce((s, f) => s + statSync(f).size, 0), was = size();
    const run = l => new Promise((ok, no) => { const p = spawn(process.execPath, [process.argv[1], '--part', ...l], { stdio: ['ignore', 'ignore', 'inherit'] }); p.on('exit', c => c ? no(new Error(`pack: ${c}`)) : ok()); });
    await Promise.all(parts.map(run));
    console.log(`${files.length} files: ${(was / 1e6).toFixed(1)} → ${(size() / 1e6).toFixed(1)} MB`);
  } else for (const f of files) { const [a, b] = await packFile(f); if (a !== b) console.log(f, `${(a / 1024).toFixed(0)} → ${(b / 1024).toFixed(0)} KB`); }
}
