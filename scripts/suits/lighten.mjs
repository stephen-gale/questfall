// Brings the shoulders and heads of a tailor's sheet that came out heavy down to `most` triangles each, where they're flattest (the simplifier of scripts/slim.mjs, kept
// closer): someone who only stands about, often in company, needn't have more than a player's suit. Run after sew.sh: node scripts/suits/lighten.mjs <most> <glb ...>
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { compactPrimitive, weld } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
import { save } from '../pack.mjs';
await MeshoptDecoder.ready; await MeshoptEncoder.ready; await MeshoptSimplifier.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder }), WEIGHT = { NORMAL: 0.5, TEXCOORD_0: 1.5, COLOR_0: 1 };
const [most, ...files] = process.argv.slice(2), count = p => (p.getIndices() ?? p.getAttribute('POSITION')).getCount() / 3;
for (const f of files) {
  const doc = await io.read(f); await doc.transform(weld()); const said = [];
  for (const node of doc.getRoot().listNodes()) {
    const mesh = node.getMesh(); if (!mesh || !/_(shoulders|head)$/.test(node.getName())) continue;
    const prims = mesh.listPrimitives().filter(p => p.getIndices() && !p.listTargets().length), was = prims.reduce((s, p) => s + count(p), 0); if (was <= +most * 1.1) continue;
    for (const p of prims) {
      const pos = p.getAttribute('POSITION'), n = pos.getCount(), P = new Float32Array(n * 3), extra = Object.entries(WEIGHT).map(([k, w]) => [p.getAttribute(k), w]).filter(([a]) => a), W = extra.flatMap(([a, w]) => Array(a.getElementSize()).fill(w)), A = new Float32Array(n * W.length);
      for (let i = 0; i < n; i++) { const e = []; P.set(pos.getElement(i, []), i * 3); let o = i * W.length; for (const [a] of extra) { a.getElement(i, e); for (let c = 0; c < a.getElementSize(); c++) A[o++] = e[c]; } }
      const idx = new Uint32Array(p.getIndices().getArray()), [out] = MeshoptSimplifier.simplifyWithAttributes(idx, P, 3, A, W.length, W, null, Math.floor(idx.length * most / was / 3) * 3, 0.012);
      if (out.length < idx.length) { p.getIndices().setArray(n > 65535 ? out : new Uint16Array(out)); compactPrimitive(p); }
    }
    said.push(`${node.getName()} ${was} to ${prims.reduce((s, p) => s + count(p), 0)}`);
  }
  if (said.length) await save(f, doc); console.log(f.split('/').pop(), said.join(', ') || 'light enough');
}
