import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { expect, test } from 'vitest';
import { apart, BITS } from './apart';

const hut = (x: number, z: number, h = 4) => new THREE.BoxGeometry(3, h, 3).translate(x, h / 2, z), one = new THREE.Matrix4();
const told = (...g: THREE.BufferGeometry[]) => apart([{ geometry: mergeGeometries(g)!, matrix: one }]);
test("a village's houses are told apart, a fence going with the nearest", () => {
  const got = told(hut(-8, 0), hut(8, 0), hut(4, 0, 1))![0];
  expect(got.length).toBe(2); expect(got.map(b => b!.tall)).toEqual([4, 4]);
  expect(got.map(b => b!.box.max.x).sort((a, b) => a - b)).toEqual([-6.5, 9.5]); expect(got.map(b => b!.box.min.x).sort((a, b) => a - b)).toEqual([-9.5, 2.5]);
});
test('one house is all one, and no more are told apart than the shader has room for', () => {
  expect(told(hut(0, 0), hut(2, 0))).toBe(null);
  expect(told(...Array.from({ length: 14 }, (_, i) => hut(i * 6 - 40, 0)))![0].length).toBe(BITS);
});
