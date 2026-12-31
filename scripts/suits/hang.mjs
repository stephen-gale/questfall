// The tailor's suits (tailor.py) as the game wears them: public/models/wear/<set>[_<race>].glb, on that race's own bones, and the painting
// they all share beside it (<set>.webp).   node scripts/suits/hang.mjs <the tailor's out dir> <models checkout> [set ...]
import { Document, NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { prune, quantize, meshopt } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import sharp from 'sharp';
import { save } from '../pack.mjs';
const [, , dir, M, ...ask] = process.argv, OUT = 'public/models/wear';
await MeshoptDecoder.ready; await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const files = readdirSync(dir).filter(f => /_\w+\.json$/.test(f)), wants = f => !ask.length || ask.includes(f.split('_')[0]);
for (const set of new Set(files.filter(wants).map(f => f.split('_')[0]))) { const im = sharp(`${dir}/${set}.png`), { width, height } = await im.metadata(); await im.resize(Math.round(width * 0.75), Math.round(height * 0.75)).webp({ quality: 86, alphaQuality: 80, effort: 6 }).toFile(`${OUT}/${set}.webp`); }
/** How low and high the hero reaches as he rests, all he has on: the same for every set (wear.mjs), so the light on them all runs alike. */
const spans = new Map(), spanOf = async (hero, r) => { const kind = { knight: 'plate4', rogue: 'leather4', mage: 'cloth4' }[hero], k = kind + r; if (!spans.has(k)) spans.set(k, (await io.read(`${OUT}/${kind}${r === 'h' ? '' : '_' + r}.glb`)).getRoot().getDefaultScene().getExtras().span); return spans.get(k); };
for (const f of files.filter(wants)) {
  const { set, hero, race, slots, skirt } = JSON.parse(readFileSync(`${dir}/${f}`)), at = `${M}/mobs/${hero}${race === 'h' ? '' : '_' + race}`, doc = await io.read(`${at}/${readdirSync(at).find(x => x.endsWith('.glb'))}`), root = doc.getRoot();
  const skin = root.listNodes().find(n => /_Body$/.test(n.getName()) && n.getSkin()).getSkin(), joints = skin.listJoints().map(j => j.getName());
  for (const a of root.listAnimations()) { for (const c of a.listChannels()) c.dispose(); for (const s of a.listSamplers()) s.dispose(); a.dispose(); }
  const rig = root.listNodes().find(n => /_Body$/.test(n.getName()) && n.getSkin()).getParentNode();
  for (const n of root.listNodes()) if (n.getMesh()) { n.getMesh().dispose(); if (!n.listChildren().length) n.dispose(); }
  for (const s of root.listSkins()) if (s !== skin) s.dispose();
  const buf = root.listBuffers()[0] ?? doc.createBuffer(), mat = doc.createMaterial('gw_painted').setMetallicFactor(0).setRoughnessFactor(0.75).setDoubleSided(false).setExtras({ atlas: ['map'], ...(skirt && { skirt }) });
  const acc = (type, arr) => doc.createAccessor().setType(type).setArray(arr).setBuffer(buf);
  for (const [slot, q] of Object.entries(slots)) {
    const to = q.names.map(n => { const i = joints.indexOf(n); if (i < 0) throw new Error(`${f}: no bone ${n}`); return i; });
    const p = doc.createPrimitive().setMaterial(mat).setAttribute('POSITION', acc('VEC3', new Float32Array(q.V))).setAttribute('NORMAL', acc('VEC3', new Float32Array(q.N))).setAttribute('TEXCOORD_0', acc('VEC2', new Float32Array(q.T)))
      .setAttribute('JOINTS_0', acc('VEC4', new Uint8Array(q.J.map((j, i) => q.W[i] ? to[j] : 0)))).setAttribute('WEIGHTS_0', acc('VEC4', new Float32Array(q.W))).setIndices(acc('SCALAR', new Uint32Array(q.F)));
    const mesh = doc.createMesh(`${set}_${slot}`).addPrimitive(p), l = q.light;
    if (l) { // (light itself: its colour and how strong it is at each corner; drawn see-through, tierSets.ts)
      const its = l.names.map(n => joints.indexOf(n)), k = l.V.length / 3;
      mesh.addPrimitive(doc.createPrimitive().setMaterial(doc.createMaterial('gw_light').setAlphaMode('BLEND').setDoubleSided(true)).setAttribute('POSITION', acc('VEC3', new Float32Array(l.V))).setAttribute('NORMAL', acc('VEC3', new Float32Array(k * 3).map((_, i) => i % 3 === 1 ? 1 : 0)))
        .setAttribute('COLOR_0', acc('VEC4', new Float32Array(l.C))).setAttribute('JOINTS_0', acc('VEC4', new Uint8Array(l.J.map((j, i) => l.W[i] ? its[j] : 0)))).setAttribute('WEIGHTS_0', acc('VEC4', new Float32Array(l.W))).setIndices(acc('SCALAR', new Uint32Array(l.F))));
    }
    const n = doc.createNode(`${set}_${slot}`).setMesh(mesh).setSkin(skin); rig ? rig.addChild(n) : root.getDefaultScene().addChild(n);
  }
  root.getDefaultScene().setExtras({ span: await spanOf(hero, race) });
  await doc.transform(prune({ keepAttributes: true, keepLeaves: true }), meshopt({ encoder: MeshoptEncoder, level: 'high' }));
  await save(`${OUT}/${set}${race === 'h' ? '' : '_' + race}.glb`, doc);
}
