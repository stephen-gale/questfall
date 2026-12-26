// A draenei man's bare skull is KayKit's cap of hair in the skin's colour, and the cap's lower edge, curled in over the nape,
// showed as a pale line round the back of his head: here that edge is drawn out and down to lie on the nape.
//   node scripts/bald.mjs        (after rebuilding a draenei man, player or townsman; one already done is left as it is)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { save } from './pack.mjs';

await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
// The players' three and the townsmen. (Auchenai and Maladaar stand on the same body, joined into one piece: theirs is as it was.)
const WHO = ['knight_draenei', 'rogue_draenei_m', 'mage_draenei_m', 'folk_man_draenei', 'folk_guard_draenei', 'folk_elder_draenei'];
// (The cap's own bounds on KayKit's head: everything here is worked out as if it stood in them.)
const LOW = [-0.95, -0.27, -1], HIGH = [0.95, 0.945, 0.8];
for (const name of WHO) {
  const file = `public/models/${name}.glb`, doc = await io.read(file), meshes = doc.getRoot().listNodes().filter(n => n.getMesh());
  const head = (meshes.find(n => /_Head$/.test(n.getName())) ?? meshes[0]).getMesh().listPrimitives()[0];
  const pos = head.getAttribute('POSITION'), nor = head.getAttribute('NORMAL'), idx = head.getIndices().getArray(), raw = [];
  for (let i = 0; i < pos.getCount(); i++) raw.push(pos.getElement(i, []));
  const up = raw.map((_, i) => i), piece = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let i = 0; i < idx.length; i += 3) for (const k of [1, 2]) up[piece(idx[i + k])] = piece(idx[i]);
  const pieces = new Map(); raw.forEach((_, i) => pieces.set(piece(i), [...(pieces.get(piece(i)) ?? []), i]));
  const sized = n => [...pieces.values()].filter(l => l.length === n);
  const [cap, ...more] = sized(139), [skin, ...others] = sized(134);
  if (!cap || !skin || more.length || others.length) { console.log(name, 'its head not found:', [...pieces.values()].map(l => l.length).sort((a, b) => b - a).slice(0, 12).join(' ')); process.exitCode = 1; continue; }
  const lo = [0, 1, 2].map(k => Math.min(...cap.map(i => raw[i][k]))), hi = [0, 1, 2].map(k => Math.max(...cap.map(i => raw[i][k])));
  const P = raw.map(q => q.map((v, k) => LOW[k] + (v - lo[k]) / (hi[k] - lo[k]) * (HIGH[k] - LOW[k])));
  const edge = cap.filter(i => P[i][2] < 0 && P[i][1] < -0.2), nape = skin.filter(i => P[i][2] < 0 && Math.abs(P[i][1] + 0.3) < 0.04 && Math.hypot(P[i][0], P[i][2]) > 0.8);
  const turn = i => Math.atan2(P[i][0], -P[i][2]), out = i => Math.hypot(P[i][0], P[i][2]);
  nape.sort((a, b) => turn(a) - turn(b));
  let moved = 0;
  for (const i of edge) {
    const t = turn(i), k = nape.findIndex(n => turn(n) >= t); if (k < 1) continue;
    const a = nape[k - 1], b = nape[k], f = (t - turn(a)) / (turn(b) - turn(a) || 1), r = out(a) + (out(b) - out(a)) * f + 0.004;
    if (out(i) >= r - 0.004) continue;
    pos.setElement(i, [Math.sin(t) * r, -0.33, -Math.cos(t) * r].map((v, k) => lo[k] + (v - LOW[k]) / (HIGH[k] - LOW[k]) * (hi[k] - lo[k])));
    const n = [Math.sin(t), -0.2, -Math.cos(t)], l = Math.hypot(...n); nor.setElement(i, n.map(v => v / l)); moved++;
  }
  console.log(name, `${moved} of ${edge.length} points (nape ${nape.length})`);
  if (moved) await save(file, doc);
}
