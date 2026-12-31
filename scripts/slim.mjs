// Slims the heavier mobs' models (Steve, 2026-12-23: the game lagged round the worgen): from the game's high camera a mob
// is some 60 px tall, so 13,000 triangles are several to the pixel. Each part's triangles are merged down where it's
// flattest (meshoptimizer's simplifier, weighing the normals, texture coordinates and vertex colours as well as the
// shape), keeping its outline, joints and painted detail, until the model has at most `TARGET` or it would show.
// Bones, clips and materials aren't touched. A model that's light enough, or slimmed already (marked in its extras), is
// left alone, so it can be run again.
//
//   node scripts/slim.mjs [--check] [--deep] [files or dirs ...]   (default: public/models; --check only says what it would do;
//   --deep, for one still over: its glowing and small parts are slimmed too, slimmed already or not: look at it after)
//
// The heroes, townsfolk, mounts and gryphon (seen close, or worn by the player) are skipped, and Shleipnarr (one alone, on the
// Felsteed's body as you ride it). Run it on a new mob after
// building it. The full models stay on the `models` branch.
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { compactPrimitive, weld } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
import { readdirSync, statSync } from 'node:fs';
import { basename, join } from 'node:path';
import { save } from './pack.mjs';

/** The most triangles a mob needs, and how far a part's surface may move (a share of the part's size). */
const TARGET = 4500, ERROR = 0.02;
/** One who lies alone in a room of her own and fills the screen is let keep more, and so are bosses all feathers and charms. */
const MORE = { valithria: 9000, moonkin_nightelf: 8000, moonkin_tauren: 8000, nebear: 8500, tabear: 9000, necat: 8500, tacat: 9000 };
/** How much a change of normal, of texture coordinate and of colour counts against one of shape. */
const WEIGHT = { NORMAL: 0.5, TEXCOORD_0: 1, COLOR_0: 1 };
const SKIP = /^(knight|rogue|mage|folk|mount|gryphon|blade|axe|crossbow|staff|arrow|rarefelsteed)(_|$)/;

const triangles = p => (p.getIndices() ?? p.getAttribute('POSITION')).getCount() / 3;

/** One part brought down to `share` of its triangles. */
function slim(prim, share) {
  const pos = prim.getAttribute('POSITION'), n = pos.getCount(), P = new Float32Array(n * 3);
  for (let i = 0, e = []; i < n; i++) P.set(pos.getElement(i, e), i * 3);
  const extra = Object.keys(WEIGHT).map(k => [prim.getAttribute(k), WEIGHT[k]]).filter(([a]) => a), stride = extra.reduce((s, [a]) => s + a.getElementSize(), 0);
  const A = new Float32Array(n * stride), W = extra.flatMap(([a, w]) => Array(a.getElementSize()).fill(w));
  for (let i = 0, e = []; i < n; i++) { let o = i * stride; for (const [a] of extra) { a.getElement(i, e); for (let c = 0; c < a.getElementSize(); c++) A[o++] = e[c]; } }
  const idx = new Uint32Array(prim.getIndices().getArray()), goal = Math.max(36, Math.floor(idx.length * share / 3) * 3);
  const [out] = MeshoptSimplifier.simplifyWithAttributes(idx, P, 3, A, stride, W, null, goal, deep ? 0.05 : ERROR);
  if (out.length < idx.length) { prim.getIndices().setArray(n > 65535 ? out : new Uint16Array(out)); compactPrimitive(prim); }
}

await MeshoptDecoder.ready; await MeshoptEncoder.ready; await MeshoptSimplifier.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const args = process.argv.slice(2), check = args.includes('--check'), deep = args.includes('--deep'), targets = args.filter(a => !a.startsWith('--'));
const files = (targets.length ? targets : ['public/models']).flatMap(t => statSync(t).isDirectory() ? readdirSync(t).filter(f => f.endsWith('.glb')).map(f => join(t, f)) : [t]);
let before = 0, after = 0;
for (const f of files) {
  const key = basename(f, '.glb');
  if (SKIP.test(key)) continue;
  const doc = await io.read(f), root = doc.getRoot(), prims = () => root.listMeshes().flatMap(m => m.listPrimitives()).filter(p => p.getMode() === 4 && !p.listTargets().length);
  const most = MORE[key] ?? TARGET, was = prims().reduce((s, p) => s + triangles(p), 0);
  if (was <= most * 1.1 || root.getExtras().slimmed && !deep) continue;
  await doc.transform(weld());
  // (Small parts and glowing ones, eyes among them, are left whole: slimmed, a glowing eye sinks into its socket. So is what rarekit.py
  // sets on a body: made light already, its studs, petals and painted lines are the first to go.)
  const whole = p => !deep && (triangles(p) < 250 || /_(glow|kit)$/.test(p.getMaterial()?.getName() ?? '')), kept = prims().filter(whole).reduce((s, p) => s + triangles(p), 0);
  for (const p of prims()) if (!whole(p)) slim(p, Math.max(0.2, (most - kept) / (was - kept)));
  const now = prims().reduce((s, p) => s + triangles(p), 0), size = statSync(f).size;
  root.setExtras({ ...root.getExtras(), slimmed: true });
  before += was; after += now;
  if (!check) await save(f, doc);
  console.log(key.padEnd(20), `${Math.round(was)} → ${Math.round(now)} triangles`, check ? '' : `${(size / 1024).toFixed(0)} → ${(statSync(f).size / 1024).toFixed(0)} KB`);
}
console.log(`all: ${Math.round(before)} → ${Math.round(after)}`);
