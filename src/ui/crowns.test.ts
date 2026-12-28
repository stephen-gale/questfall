import * as THREE from 'three';
import { expect, test } from 'vitest';
import { crowned, markCrown } from './crowns';

const part = (name: string, geometry: THREE.BufferGeometry) => ({ geometry, matrix: new THREE.Matrix4(), material: new THREE.MeshLambertMaterial({ name }) });
const painted = (g: THREE.BufferGeometry, c: [number, number, number]) => { g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(Array.from({ length: g.getAttribute('position').count }, () => c).flat()), 3)); return g; };
const trunk = () => new THREE.CylinderGeometry(0.3, 0.4, 5).translate(0, 2.5, 0), leaves = () => new THREE.SphereGeometry(2).translate(0, 5, 0);
const marks = (p: { geometry: THREE.BufferGeometry }) => [...new Set(p.geometry.getAttribute('crown').array)];

test("a tree's leaves go and its trunk stays, told by its materials or by its colours", () => {
  const named = [part('Wood', trunk()), part('Green', leaves())];
  expect(markCrown(named)).toBe(true); expect(named.map(marks)).toEqual([[0], [1]]);
  const autumn = [part('bark', painted(trunk(), [0.09, 0.05, 0.03])), part('bark', painted(leaves(), [0.6, 0.25, 0.01]))];
  expect(markCrown(autumn)).toBe(true); expect(autumn.map(marks)).toEqual([[0], [1]]);
});
test('a bush or a bare tree is left alone, so nothing solid goes unseen', () => {
  expect(markCrown([part('Green', leaves())])).toBe(false);
  expect(markCrown([part('bark', painted(trunk(), [0.09, 0.05, 0.03]))])).toBe(false);
  expect(crowned('un_oak_1~oak un_oak_1')).toBe(true); expect(crowned('un_stump~brown un_stump')).toBe(false); expect(crowned('rock_a rock_a')).toBe(false);
});
