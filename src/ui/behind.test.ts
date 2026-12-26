import * as THREE from 'three';
import { expect, test } from 'vitest';
import { between } from './sightline';

const box = new THREE.Box3(new THREE.Vector3(-1, 0, -1), new THREE.Vector3(1, 8, 1)), cam = { x: 0, y: 27, z: 27 };
const hides = (tree: [number, number], him: [number, number], turn = 0, scale = 1, lift = 0) =>
  between(new Float32Array(new THREE.Matrix4().compose(new THREE.Vector3(tree[0], 0, tree[1]), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), turn), new THREE.Vector3(scale, scale, scale)).invert().elements), 0, box, lift, 1, { x: him[0], y: 1 + lift, z: him[1] }, cam);

test('a tree hides whoever stands behind it from the camera, and nobody else', () => {
  expect(hides([0, 4], [0, 0])).toBe(true); // (behind it)
  expect(hides([0, 12], [0, 0])).toBe(false); // (he's seen over it)
  expect(hides([0, 12], [0, 0], 0, 2)).toBe(true); // (but not over one twice as tall)
  expect(hides([4, 4], [0, 0])).toBe(false); // (beside it)
  expect(hides([0, -4], [0, 0])).toBe(false); // (in front of it)
  expect(hides([0, 4], [0, 0], 0.7)).toBe(true);
});
test('and as much so on a hill', () => { expect(hides([0, 4], [0, 0], 0, 1, 6)).toBe(true); expect(hides([4, 4], [0, 0], 0, 1, 6)).toBe(false); });
