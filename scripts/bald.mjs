// A draenei man's bare skull is KayKit's cap of hair in the skin's colour, and the cap's lower edge, curled in over the nape,
// showed as a pale line round the back of his head: here that edge is drawn out and down to lie on the nape.
//   node scripts/bald.mjs        (after rebuilding a draenei man; one already done is left as it is)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { save } from './pack.mjs';

await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
for (const name of ['knight_draenei', 'rogue_draenei_m', 'mage_draenei_m']) {
  const file = `public/models/${name}.glb`, doc = await io.read(file);
  const head = doc.getRoot().listNodes().find(n => /_Head$/.test(n.getName()) && n.getMesh()).getMesh().listPrimitives()[0];
  const pos = head.getAttribute('POSITION'), nor = head.getAttribute('NORMAL'), idx = head.getIndices().getArray(), P = [];
  for (let i = 0; i < pos.getCount(); i++) P.push(pos.getElement(i, []));
  // The head's pieces: the cap is the one that reaches the top; the skin under it the one that reaches from chin to nape.
  const up = P.map((_, i) => i), piece = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let i = 0; i < idx.length; i += 3) for (const k of [1, 2]) up[piece(idx[i + k])] = piece(idx[i]);
  const back = P.map((_, i) => i).filter(i => P[i][2] < 0), cap = piece(back.reduce((m, i) => P[i][2] < P[m][2] ? i : m));
  const edge = back.filter(i => piece(i) === cap && P[i][1] < -0.2), nape = back.filter(i => piece(i) !== cap && Math.abs(P[i][1] + 0.3) < 0.04 && Math.hypot(P[i][0], P[i][2]) > 0.8);
  const turn = i => Math.atan2(P[i][0], -P[i][2]), out = i => Math.hypot(P[i][0], P[i][2]);
  nape.sort((a, b) => turn(a) - turn(b));
  let moved = 0;
  for (const i of edge) {
    const t = turn(i), k = nape.findIndex(n => turn(n) >= t); if (k < 1) continue;
    const a = nape[k - 1], b = nape[k], f = (t - turn(a)) / (turn(b) - turn(a) || 1), r = out(a) + (out(b) - out(a)) * f + 0.004;
    if (out(i) >= r - 0.001) continue;
    pos.setElement(i, [Math.sin(t) * r, -0.33, -Math.cos(t) * r]);
    const n = [Math.sin(t), -0.2, -Math.cos(t)], l = Math.hypot(...n); nor.setElement(i, n.map(v => v / l)); moved++;
  }
  console.log(name, `${moved} of ${edge.length} points (nape ${nape.length})`);
  if (moved) await save(file, doc);
}
