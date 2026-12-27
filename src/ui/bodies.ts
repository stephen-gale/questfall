// The dead left lying (Steve, 2026-12-23): a mob's figure made as cheap as can be once it's down for good, as many lie about.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

/** Meshes joined already, by which: every body of a kind shares them. */
const joined = new Map<string, THREE.BufferGeometry | null>();
const still = () => {};

/** What turns `b`'s points into `a`'s, if the two move as one (the same bones), else null. (Each part of a model packs its
 *  points into a box of its own, undone in its bones' own matrices: so every bone must differ by the same one.) */
export function between(a: THREE.SkinnedMesh, b: THREE.SkinnedMesh): THREE.Matrix4 | null {
  const p = a.skeleton, q = b.skeleton;
  if (a.bindMode !== b.bindMode || !a.bindMatrix.equals(b.bindMatrix) || p.bones.length !== q.bones.length || p.bones.some((o, k) => o !== q.bones[k])) return null;
  const by = p.boneInverses[0].clone().invert().multiply(q.boneInverses[0]), m = new THREE.Matrix4();
  for (let k = 0; k < p.bones.length; k++) {
    m.multiplyMatrices(p.boneInverses[k], by);
    const want = q.boneInverses[k].elements, big = Math.max(...want.map(Math.abs));
    if (m.elements.some((v, n) => Math.abs(v - want[n]) > big * 1e-3)) return null;
  }
  return by;
}
/** A part's geometry unpacked (plain numbers, an array to each attribute), its points moved by `by`. */
export function plain(g: THREE.BufferGeometry, by: THREE.Matrix4) {
  const out = new THREE.BufferGeometry();
  for (const name of Object.keys(g.attributes).sort()) {
    const from = g.getAttribute(name), n = from.itemSize, data = name === 'skinIndex' ? new Uint16Array(from.count * n) : new Float32Array(from.count * n);
    for (let k = 0; k < from.count; k++) for (let c = 0; c < n; c++) data[k * n + c] = from.getComponent(k, c);
    out.setAttribute(name, new THREE.BufferAttribute(data, n));
  }
  if (g.index) out.setIndex([...g.index.array]);
  out.getAttribute('position').applyMatrix4(by); // (a box's size and place only, so its normals stand)
  return out;
}
/** Whether two parts carry the same attributes (without, they can't be joined). */
const sameParts = (a: THREE.BufferGeometry, b: THREE.BufferGeometry) => !a.index === !b.index && Object.keys(a.attributes).sort().join() === Object.keys(b.attributes).sort().join();
/** Whether two materials draw alike (each mesh has its own copy: makeFigure). */
const sameLook = (a: THREE.MeshStandardMaterial, b: THREE.MeshStandardMaterial) => a === b
  || a.type === b.type && a.name === b.name && a.map === b.map && a.color.equals(b.color) && a.emissive?.getHex() === b.emissive?.getHex() && a.emissiveMap === b.emissiveMap
  && a.transparent === b.transparent && a.opacity === b.opacity && a.side === b.side && a.vertexColors === b.vertexColors && a.customProgramCacheKey() === b.customProgramCacheKey();

/** A loaded mob's parts of one material and the same bones joined into one, for good: a goblin came in 16 and a pack of
 *  them took over 700 draws a frame (2026-12-24). */
export function joinParts(scene: THREE.Object3D) {
  scene.updateMatrixWorld(true);
  const groups: { m: THREE.SkinnedMesh; by: THREE.Matrix4 }[][] = [];
  scene.traverseVisible(o => {
    const m = o as THREE.SkinnedMesh;
    if (!m.isSkinnedMesh || Array.isArray(m.material) || m.children.length || Object.keys(m.geometry.morphAttributes).length) return;
    let by: THREE.Matrix4 | null = null;
    const g = groups.find(([a]) => a.m.material === m.material && a.m.parent === m.parent && a.m.matrix.equals(m.matrix) && sameParts(a.m.geometry, m.geometry) && (by = between(a.m, m)));
    if (g) g.push({ m, by: by! }); else groups.push([{ m, by: new THREE.Matrix4() }]);
  });
  for (const g of groups) {
    const geo = g.length > 1 && mergeGeometries(g.map(o => plain(o.m.geometry, o.by)));
    if (!geo) continue;
    g[0].m.geometry = geo;
    for (const o of g.slice(1)) o.m.removeFromParent();
  }
}

/** Lay a figure to rest as it's posed now: its skinned parts of one look joined into one draw, no shadow cast, and its
 *  bones worked out for the last time. */
export function rest(root: THREE.Object3D) {
  root.updateMatrixWorld(true);
  const groups: { m: THREE.SkinnedMesh; by: THREE.Matrix4 }[][] = [];
  root.traverseVisible(o => {
    o.castShadow = false;
    const m = o as THREE.SkinnedMesh;
    if (!m.isSkinnedMesh || Array.isArray(m.material) || m.userData.outline) return;
    let by: THREE.Matrix4 | null = null;
    const g = groups.find(([a]) => sameLook(a.m.material as THREE.MeshStandardMaterial, m.material as THREE.MeshStandardMaterial) && sameParts(a.m.geometry, m.geometry) && (by = between(a.m, m)));
    if (g) g.push({ m, by: by! }); else groups.push([{ m, by: new THREE.Matrix4() }]);
  });
  for (const g of groups) {
    if (g.length < 2) continue;
    const key = g.map(o => o.m.geometry.uuid).join();
    let geo = joined.get(key);
    if (geo === undefined) joined.set(key, geo = mergeGeometries(g.map(o => plain(o.m.geometry, o.by))));
    if (!geo) continue; // (parts that don't join: drawn apart, as before)
    g[0].m.geometry = geo;
    for (const o of g.slice(1)) o.m.visible = false;
  }
  root.traverse(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh) { if (m.visible) m.skeleton.update(); m.skeleton.update = still; } });
  root.updateMatrixWorld = still;
}
