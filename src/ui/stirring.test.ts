// The small animations of 2026-12-27: what stirs is found by its shape as a model comes in, so a model built differently would hang still unsaid.
import { expect, test } from 'vitest';
import * as THREE from 'three';
import { NodeIO, type Primitive } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { stirred } from './stirring';
import { cloaked } from './cloak';
import { biteOf } from './bite';

const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const attr = (p: Primitive, name: string, k: number) => { const a = p.getAttribute(name)!, out = new Float32Array(a.getCount() * k), e: number[] = []; for (let i = 0; i < a.getCount(); i++) { a.getElement(i, e); out.set(e.slice(0, k), i * k); } return new THREE.BufferAttribute(out, k); };
const geometry = (p: Primitive) => { const g = new THREE.BufferGeometry().setAttribute('position', attr(p, 'POSITION', 3)); return g.setIndex(Array.from(p.getIndices()!.getArray()!)); };

test('banners, flags and sails stir', async () => {
  await MeshoptDecoder.ready;
  for (const file of ['lm_org_banner', 'lm_flag_gryphon', 't_flag_blue', 'dg_toc_redbanner', 'lm_orc_camp', 'lm_jansen_mill', 'lm_ambermill', 'lm_farmstead', 'lm_tb_mill', 't_windmill_red']) {
    let moves = 0, still = 0;
    for (const n of (await io.read(`public/models/props/${file}.glb`)).getRoot().listNodes()) for (const p of n.getMesh()?.listPrimitives() ?? []) {
      const s = stirred(file, geometry(p), new THREE.Matrix4().fromArray(n.getWorldMatrix()));
      if (s) { const a = s.geometry.attributes.aStir; for (let i = 0; i < a.count; i++) if (a.getW(i)) moves++; else still++; } else still += geometry(p).attributes.position.count;
    }
    expect(moves, file).toBeGreaterThan(20); expect(still, `${file}: its pole or house stands still`).toBeGreaterThan(10);
  }
});

test('every kind of cape blows', async () => {
  await MeshoptDecoder.ready;
  for (const file of ['wear/cloth4', 'wear/leather3_tauren', 'wear/plate8', 'tiers/knight2_tauren', 'tiers/mage3', 'tiers/paladin4', 'tiers/dreadknight9']) {
    let capes = 0;
    for (const n of (await io.read(`public/models/${file}.glb`)).getRoot().listNodes()) if (n.getSkin() && /chest$/.test(n.getName())) for (const p of n.getMesh()?.listPrimitives() ?? []) {
      const m = new THREE.SkinnedMesh(geometry(p).setAttribute('skinIndex', attr(p, 'JOINTS_0', 4)).setAttribute('skinWeight', attr(p, 'WEIGHTS_0', 4)).setAttribute('normal', attr(p, 'NORMAL', 3)), new THREE.MeshLambertMaterial());
      m.skeleton = new THREE.Skeleton(n.getSkin()!.listJoints().map(j => Object.assign(new THREE.Bone(), { name: j.getName() })));
      cloaked(new THREE.Group(), m); if (m.geometry.attributes.aCape) capes++;
      if (m.geometry.attributes.aCape) { const a = m.geometry.attributes.aCape, ix = m.geometry.index!; let cut = 0; for (let i = 0; i < ix.count; i += 3) if (a.getX(ix.getX(i)) > 0.5) cut++; expect(cut, `${file}: cut fine enough to fold`).toBeGreaterThan(400); }
    }
    expect(capes, file).toBe(1);
  }
});

test('a back plate is no cape', () => {
  const sheet = () => new THREE.BoxGeometry(1, 2, 0.1, 6, 6, 1), of = (name: string) => { const m = new THREE.Mesh(sheet(), new THREE.MeshLambertMaterial({ name })); cloaked(new THREE.Group(), m); return !!m.geometry.attributes.aCape; };
  expect(of('plate_7_metal')).toBe(false); expect(of('plate_7')).toBe(true);
});

test('what a blow took stays a moment, then drains', () => {
  expect(biteOf('a', 1, 0)).toBe(1);
  expect(biteOf('a', 0.6, 0.1)).toBe(1); // (just hit)
  expect(biteOf('a', 0.6, 0.2)).toBe(1);
  let k = 1; for (let t = 0.3; t < 2; t += 0.05) { const was = k; k = biteOf('a', 0.6, t); expect(k).toBeLessThanOrEqual(was); }
  expect(k).toBeCloseTo(0.6);
  expect(biteOf('a', 0.9, 2.05)).toBe(0.9); // (healed)
  expect(biteOf('b', 0.3, 2)).toBe(0.3); // (first seen hurt: nothing to show)
});
