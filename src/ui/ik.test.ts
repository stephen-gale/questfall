// Both hands on a two-handed weapon: whichever way they face, on a body stretched unevenly, and the clip's own pose given back.
import * as THREE from 'three';
import { describe, expect, it } from 'vitest';
import { Grip } from './ik';

function man(facing: number) {
  const root = new THREE.Group(), body = new THREE.Group(); root.add(body); root.rotation.y = facing; body.scale.set(0.78, 0.91, 0.78);
  const bone = (on: THREE.Object3D, name: string, x: number, y: number, z = 0) => { const b = new THREE.Bone(); b.name = name; b.position.set(x, y, z); on.add(b); return b; };
  const chest = bone(body, 'chest', 0, 1), arm = (s: 'l' | 'r', x: number) => bone(bone(bone(bone(chest, `upperarm${s}`, x, 0.2), `lowerarm${s}`, x, -0.05), `hand${s}`, x * 0.9, -0.02, 0.1), `handslot${s}`, x * 0.2, 0, 0.05);
  const left = arm('l', 0.25), right = arm('r', -0.25); chest.getObjectByName('upperarmr')!.rotation.y = -1.2; chest.getObjectByName('upperarml')!.rotation.y = 0.5;
  const held = new THREE.Group(), w = new THREE.Group(); held.name = 'wielded-two'; held.add(w); right.add(held);
  body.updateMatrixWorld(true); w.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), right.worldToLocal(left.getWorldPosition(new THREE.Vector3())).add(new THREE.Vector3(0, -0.15, 0.1)).normalize()); // (up towards his left hand, but past it)
  return { root, body, left, w };
}
/** How far the left hand is off the weapon's own line. */
function off(m: ReturnType<typeof man>) { m.root.updateMatrixWorld(true); const p = m.w.worldToLocal(m.left.getWorldPosition(new THREE.Vector3())); return Math.hypot(p.x, p.z); }

describe('both hands on a two-handed weapon', () => {
  it('whichever way they face', () => {
    const poses = [0, 0.9, 2, 3.5, 5].map(f => {
      const m = man(f), was = off(m), g = new Grip(m.body);
      for (let i = 0; i < 60; i++) { g.before(); g.after(true, 1 / 30); }
      expect(off(m)).toBeLessThan(Math.min(0.06, was / 2));
      const q = m.body.getObjectByName('upperarml')!.quaternion; expect(q.length()).toBeCloseTo(1, 5); return q.toArray();
    });
    for (const p of poses) p.forEach((x, i) => expect(x).toBeCloseTo(poses[0][i], 4));
  });
  it('gives the pose back', () => {
    const m = man(1), arm = m.body.getObjectByName('upperarml')!, was = arm.quaternion.clone(), g = new Grip(m.body);
    g.after(true, 1); expect(arm.quaternion.angleTo(was)).toBeGreaterThan(0.05); g.before(); expect(arm.quaternion.angleTo(was)).toBeCloseTo(0, 6);
  });
});
