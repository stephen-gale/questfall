import * as THREE from 'three';
import { expect, it } from 'vitest';
import { drape } from './drape';
import type { Figure } from './models';

// Someone with a chest a box half a metre deep, and a lock of hair hanging straight down from the back or front of the head, in through the top of it.
function someone(z: number) {
  const bone = (name: string, y: number, on?: THREE.Object3D) => { const b = new THREE.Bone(); b.name = name; b.position.y = y; on?.add(b); return b; };
  const root = bone('root', 0), chest = bone('chest', 1, root), head = bone('head', 0.5, chest), body = new THREE.Group(), part = new THREE.Group(); body.add(root, part); body.updateMatrixWorld(true);
  const skeleton = new THREE.Skeleton([root, chest, head]), skinned = (name: string, g: THREE.BufferGeometry, to: number) => {
    const n = g.getAttribute('position').count; g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(Array.from({ length: n * 4 }, (_, i) => (i % 4 ? 0 : to)), 4)); g.setAttribute('skinWeight', new THREE.Float32BufferAttribute(Array.from({ length: n * 4 }, (_, i) => (i % 4 ? 0 : 1)), 4));
    const m = new THREE.SkinnedMesh(g, new THREE.MeshBasicMaterial()); m.name = name; m.bind(skeleton, new THREE.Matrix4()); part.add(m); return m;
  };
  skinned('Shirt', new THREE.BoxGeometry(1, 1, 0.5).translate(0, 0.9, 0), 1);
  const at: number[] = [], faces: number[] = [], N = 10; for (let r = 0; r < N; r++) for (const [x, d] of [[-0.03, 0], [0.03, 0], [0, 0.04]]) at.push(x, 1.6 - r * 0.07, z + d);
  for (let r = 0; r < N - 1; r++) for (let k = 0; k < 3; k++) { const a = r * 3 + k, b = r * 3 + (k + 1) % 3; faces.push(a, b, a + 3, b, b + 3, a + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(at, 3)); g.setIndex(faces); g.computeVertexNormals();
  const hair = skinned('Hairdo', g, 2); hair.userData.strands = [{ from: 0, to: N * 3, ring: 3 }];
  return { f: { key: `test${z}`, root: body, body, actions: {} } as unknown as Figure, hair, head, body };
}
/** Where each point of it is seen. */
const seen = (m: THREE.SkinnedMesh) => Array.from({ length: m.geometry.getAttribute('position').count }, (_, i) => m.getVertexPosition(i, new THREE.Vector3()));

it.each([[-0.12, -1], [0.12, 1]])("hair hangs over what's worn, not down through it, and stays there as they nod (Steve 2026-12-31)", (z, side) => {
  const { f, hair, head, body } = someone(z); drape(f); body.updateMatrixWorld(true);
  const inside = () => seen(hair).filter(p => p.y < 1.3 && p.z * side < 0.25);
  expect(inside()).toEqual([]);
  expect(Math.abs(seen(hair)[0].z - z)).toBeLessThan(0.01); // (and still grows from where it did)
  head.rotation.x = -0.3 * side; body.updateMatrixWorld(true); expect(seen(hair).filter(p => p.y < 1.1 && p.z * side < 0.25)).toEqual([]);
});
