import * as THREE from 'three';
import { expect, test } from 'vitest';
import { buildOf, shape, type Build } from './physique';

/** The rig's own hips, trunk, arm and leg, with a skin of its own bones. */
function rig() {
  const bone = (name: string, y: number, on?: THREE.Object3D, x = 0) => { const b = new THREE.Bone(); b.name = name; b.position.set(x, y, 0); on?.add(b); return b; };
  const scene = new THREE.Group(), hips = bone('hips', 0.41), spine = bone('spine', 0.19, hips), chest = bone('chest', 0.37, spine), head = bone('head', 0.27, chest);
  const arm = bone('upperarml', 0.13, chest, 0.21), fore = bone('lowerarml', 0.24, arm), thigh = bone('upperlegl', 0.11, hips, 0.17), calf = bone('lowerlegl', -0.23, thigh), foot = bone('footl', -0.15, calf);
  scene.add(hips); scene.updateMatrixWorld(true);
  const bones = [hips, spine, chest, head, arm, fore, thigh, calf, foot], skin = new THREE.SkinnedMesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial());
  scene.add(skin); skin.bind(new THREE.Skeleton(bones), new THREE.Matrix4());
  return { scene, bones, inv: skin.skeleton.boneInverses };
}
const RACES = ['human', 'dwarf', 'gnome', 'nightelf', 'deathless', 'orc', 'troll', 'tauren', 'highelf', 'goblin', 'draenei', 'bloodelf'];

test('a race drawn to its build stands on the floor, its skin whole at every joint', () => {
  for (const race of RACES) for (const woman of [false, true]) {
    const { scene, bones, inv } = rig(), b: Build = buildOf(race, woman), was = bones.map(o => o.getWorldPosition(new THREE.Vector3())), y = (n: string) => bones.find(o => o.name === n)!.getWorldPosition(new THREE.Vector3()).y;
    shape(scene, [], b); scene.updateMatrixWorld(true);
    expect(y('footl')).toBeCloseTo(was[8].y * b.foot, 5);
    expect(y('upperlegl') - y('footl')).toBeCloseTo(0.38 * b.leg, 5);
    // (where a joint was, the bone above it and the bone below it both put the skin at the joint's new place)
    bones.forEach((o, i) => {
      const j = bones.indexOf(o.parent as THREE.Bone);
      if (j < 0 || o.name === 'head') return; // (the neck is let out on its own)
      const by = (n: number) => was[i].clone().applyMatrix4(inv[n]).applyMatrix4(bones[n].matrixWorld);
      expect(by(j).distanceTo(o.getWorldPosition(new THREE.Vector3()))).toBeLessThan(1e-5);
      expect(by(i).distanceTo(by(j))).toBeLessThan(1e-5);
    });
  }
});

test('the hips keep to the legs in a move', () => {
  const { scene } = rig(), b = buildOf('troll', false), clip = new THREE.AnimationClip('Idle', 1, [new THREE.VectorKeyframeTrack('hips.position', [0], [0, 0.41, 0])]);
  shape(scene, [clip], b);
  expect(clip.tracks[0].values[1]).toBeCloseTo(scene.getObjectByName('hips')!.position.y, 5);
  expect(scene.userData.hips).toBeGreaterThan(1.2);
});
