import { describe, expect, it } from 'vitest';
import * as THREE from 'three';
import { Lean, Twist, give, giveWay } from './poise';
import type { Figure } from './models';

describe('weight and give', () => {
  it('leans into a start, stands straight at a steady run, and rocks back as you stop', () => {
    const l = new Lean(); let most = 0;
    for (let k = 0; k < 20; k++) { l.step(6, 0, 1 / 60); most = Math.max(most, l.x); }
    expect(most).toBeGreaterThan(0.08);
    for (let k = 0; k < 180; k++) l.step(6, 0, 1 / 60);
    expect(Math.abs(l.x)).toBeLessThan(0.01);
    let back = 0; for (let k = 0; k < 20; k++) { l.step(0, 0, 1 / 60); back = Math.min(back, l.x); }
    expect(back).toBeLessThan(-0.08);
    for (let k = 0; k < 180; k++) l.step(0, 0, 1 / 60);
    expect(Math.abs(l.x)).toBeLessThan(0.01);
  });
  it('goes away from the blow, whichever way it faces, and is over', () => {
    for (const facing of [0, 1, 3]) {
      const body = new THREE.Object3D(), root = new THREE.Object3D(), g = giveWay('block', { x: 0, z: 0 }, { x: 0, z: 2 }, 1);
      root.rotation.y = facing; root.add(body); expect(give(g, body, root, facing, 1, 0.08)).toBe(true); root.updateMatrixWorld(true);
      const head = body.localToWorld(new THREE.Vector3(0, 2, 0)); expect(head.z).toBeGreaterThan(0.1); expect(Math.abs(head.x)).toBeLessThan(0.05);
      expect(give(g, body, root, facing, 1, 1)).toBe(false);
    }
  });
  it('turns the chest part of the way round, and gives the bones back to their clip', () => {
    const body = new THREE.Object3D(), [spine, chest, head] = ['spine', 'chest', 'head'].map(n => { const o = new THREE.Object3D(); o.name = n; return o; });
    body.add(spine); spine.add(chest); chest.add(head); const t = new Twist({ body } as unknown as Figure);
    for (let k = 0; k < 60; k++) { t.before(); t.after(Math.PI / 2, 1 / 60); }
    const way = new THREE.Vector3(0, 0, 1).applyQuaternion(head.getWorldQuaternion(new THREE.Quaternion()));
    expect(Math.atan2(way.x, way.z)).toBeCloseTo(1.35, 1);
    t.before(); expect(spine.quaternion.angleTo(new THREE.Quaternion())).toBeLessThan(1e-6);
  });
});
