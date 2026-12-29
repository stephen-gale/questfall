// The players' bodies as the tailor (tailor.py) drapes cloth over them: every corner, triangle, bone and weight, a file a class body and race.
//   node scripts/suits/bodies.mjs <models checkout> <out dir>
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { mkdirSync, readdirSync, writeFileSync } from 'node:fs';
const [, , M, OUT] = process.argv, RACES = ['h', 'bloodelf', 'deathless', 'draenei', 'dwarf', 'gnome', 'nightelf', 'orc', 'tauren', 'troll'];
await MeshoptDecoder.ready; mkdirSync(OUT, { recursive: true });
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
for (const hero of ['knight', 'rogue', 'mage']) for (const r of RACES) {
  const dir = `${M}/mobs/${hero}${r === 'h' ? '' : '_' + r}`, root = (await io.read(`${dir}/${readdirSync(dir).find(f => f.endsWith('.glb'))}`)).getRoot(), out = { mesh: {}, bones: {}, fit: null };
  for (const n of root.listNodes()) {
    if (n.getExtras().fit) out.fit = n.getExtras().fit;
    const skin = n.getSkin(); if (!n.getMesh() || !skin) continue;
    const inv = skin.getInverseBindMatrices(), names = skin.listJoints().map(j => j.getName()), V = [], T = [], J = [], W = [];
    names.forEach((j, i) => { out.bones[j] ??= inv.getElement(i, []); });
    for (const p of n.getMesh().listPrimitives()) {
      const o = V.length, [at, jo, we] = ['POSITION', 'JOINTS_0', 'WEIGHTS_0'].map(k => p.getAttribute(k)), ix = p.getIndices();
      for (let i = 0; i < at.getCount(); i++) { V.push(at.getElement(i, [])); J.push(jo.getElement(i, []).map(x => names[x])); W.push(we.getElement(i, [])); }
      for (let i = 0; i < ix.getCount(); i++) T.push(ix.getScalar(i) + o);
    }
    out.mesh[n.getName()] = { V, T, J, W };
  }
  writeFileSync(`${OUT}/${hero}_${r}.json`, JSON.stringify(out));
}
