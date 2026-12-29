// Players wear no capes for now (Steve, 2026-12-29): each is found by its shape as a set loads, so one modelled differently would come back unsaid.
import { expect, test } from 'vitest';
import * as THREE from 'three';
import { NodeIO, type Primitive } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { BARE, CAPES, uncapeSet } from './capes';

const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const attr = (p: Primitive, name: string, k: number) => { const a = p.getAttribute(name)!, out = new Float32Array(a.getCount() * k), e: number[] = []; for (let i = 0; i < a.getCount(); i++) { a.getElement(i, e); out.set(e.slice(0, k), i * k); } return new THREE.BufferAttribute(out, k); };
/** A model's skinned parts, by name. */
async function read(file: string) {
  await MeshoptDecoder.ready; const g = new THREE.Group();
  for (const n of (await io.read(`public/models/${file}.glb`)).getRoot().listNodes()) if (n.getSkin()) { const node = new THREE.Group(); node.name = n.getName(); g.add(node); for (const p of n.getMesh()?.listPrimitives() ?? []) {
    const m = new THREE.SkinnedMesh(new THREE.BufferGeometry().setAttribute('position', attr(p, 'POSITION', 3)).setAttribute('skinIndex', attr(p, 'JOINTS_0', 4)).setAttribute('skinWeight', attr(p, 'WEIGHTS_0', 4)).setIndex(Array.from(p.getIndices()!.getArray()!)));
    m.skeleton = new THREE.Skeleton(n.getSkin()!.listJoints().map(j => Object.assign(new THREE.Bone(), { name: j.getName() }))); node.add(m);
  } }
  return g;
}
const corners = (g: THREE.Object3D) => { let n = 0; g.traverse(o => { n += (o as THREE.Mesh).geometry?.index?.count ?? 0; }); return n; };

test.skipIf(CAPES.on)('every set has a chest without its cape, and one with it for whoever keeps his', async () => {
  for (const file of ['wear/cloth4', 'wear/leather3_tauren', 'wear/plate8', 'tiers/knight2_tauren', 'tiers/mage3', 'tiers/paladin4', 'tiers/dreadknight9', 'tiers/warlock8_orc']) {
    const g = await read(file), was = corners(g); let chest = 0, bare = 0; g.traverse(o => { if (/_chest$/.test(o.name)) chest += corners(o); });
    expect(uncapeSet(file.split('/')[1], g), file).toBe(true);
    g.traverse(o => { if (o.name.endsWith(BARE)) bare += corners(o); });
    expect(corners(g) - was, file).toBe(bare); expect(chest - bare, file).toBe(252);
  }
});
