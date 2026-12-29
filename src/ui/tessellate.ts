// Rounder outlines for the models seen up close (Steve, 2026-12-17: "less low blocky"): every triangle split in four,
// each edge's new middle point pushed out onto the curve its corners' normals describe (Phong tessellation). Corners stay
// where they are, so nothing swims, and a straight edge between two flat faces (a box's corner, a blade's edge) stays
// straight: only what was meant to be curved (a shoulder, a cheek, a pauldron's rim) rounds out. Skinned meshes keep
// working: a new point is weighted to the bones of both its corners.
//
// The push is worked out per edge from every face that shares it, at each end from all their corners' normals there, so
// two faces either side of a hard edge (or a UV seam) move the edge's middle to the same place and nothing cracks open.
import * as THREE from 'three';

/** How far towards the curve a new point goes (0 flat, 1 all the way: 0.75 is the usual, a touch short of puffy). */
const ALPHA = 0.75;

/** A copy of `geo` with every triangle split in four and the new points rounded out (see above). Geometry with morph
 *  targets, or not made of triangles, comes back as it was. (Numbers for keys and flat arrays throughout: this runs over
 *  every hero on the home screen as the game opens.) */
export function tessellate(geo: THREE.BufferGeometry): THREE.BufferGeometry {
  const pos = geo.getAttribute('position'), nrm = geo.getAttribute('normal');
  if (!pos || !nrm || Object.keys(geo.morphAttributes).length) return geo;
  const n = pos.count, idx = geo.index;
  const tris = idx ? idx.count / 3 : n / 3;
  const corner = new Uint32Array(tris * 3);
  for (let k = 0; k < corner.length; k++) corner[k] = idx ? idx.getX(k) : k;
  // Every attribute as plain numbers.
  const attrs = Object.entries(geo.attributes) as [string, THREE.BufferAttribute][];
  const flat: Record<string, Float64Array> = {};
  for (const [name, a] of attrs) {
    const f = flat[name] = new Float64Array(n * a.itemSize);
    for (let i = 0, k = 0; i < n; i++) for (let c = 0; c < a.itemSize; c++) f[k++] = a.getComponent(i, c);
  }
  const P = flat.position, N = flat.normal;
  // Corners at one place share a place number.
  const place = new Int32Array(n), places = new Map<number | string, number>();
  for (let i = 0; i < n; i++) {
    const x = Math.round(P[i * 3] * 1e4), y = Math.round(P[i * 3 + 1] * 1e4), z = Math.round(P[i * 3 + 2] * 1e4), R = 65536;
    const k = Math.abs(x) < R && Math.abs(y) < R && Math.abs(z) < R ? ((x + R) * 2 * R + (y + R)) * 2 * R + (z + R) : `${x},${y},${z}`;
    let p = places.get(k);
    if (p === undefined) places.set(k, p = places.size);
    place[i] = p;
  }
  // Each edge (by its two places) gathers, at each end, the normals of every corner of every face along it.
  const M = places.size, edges = new Map<number, number>(), edgeN = new Float64Array(tris * 18);
  const ek = (a: number, b: number) => (a < b ? a * M + b : b * M + a);
  for (let t = 0; t < tris; t++) for (let e = 0; e < 3; e++) {
    const i = corner[t * 3 + e], j = corner[t * 3 + (e + 1) % 3], pi = place[i], pj = place[j];
    if (pi === pj) continue;
    const k = ek(pi, pj);
    let s = edges.get(k);
    if (s === undefined) edges.set(k, s = edges.size * 6); // (the lower place's normals, then the higher's)
    const lo = (pi < pj ? i : j) * 3, hi = (pi < pj ? j : i) * 3;
    for (let c = 0; c < 3; c++) { edgeN[s + c] += N[lo + c]; edgeN[s + 3 + c] += N[hi + c]; }
  }
  // The new points, one per edge of the indexed mesh (by its two vertices: faces that share vertices share the point).
  const mids = new Map<number, number>(), ends: number[] = [];
  const mid = (i: number, j: number): number => {
    const k = i < j ? i * n + j : j * n + i;
    let v = mids.get(k);
    if (v === undefined) { mids.set(k, v = n + mids.size); ends.push(i, j); }
    return v;
  };
  const index = new Uint32Array(tris * 12);
  for (let t = 0, w = 0; t < tris; t++) {
    const i = corner[t * 3], j = corner[t * 3 + 1], k = corner[t * 3 + 2];
    const ij = mid(i, j), jk = mid(j, k), ki = mid(k, i);
    index[w++] = i; index[w++] = ij; index[w++] = ki; index[w++] = ij; index[w++] = j; index[w++] = jk;
    index[w++] = ki; index[w++] = jk; index[w++] = k; index[w++] = ij; index[w++] = jk; index[w++] = ki;
  }
  const total = n + mids.size, out = new THREE.BufferGeometry(), made: Record<string, Float32Array | Uint16Array> = {};
  for (const [name, a] of attrs) {
    const arr = made[name] = name === 'skinIndex' ? new Uint16Array(total * a.itemSize) : new Float32Array(total * a.itemSize);
    arr.set(flat[name]);
    out.setAttribute(name, new THREE.BufferAttribute(arr, a.itemSize));
  }
  const a = new THREE.Vector3(), b = new THREE.Vector3(), m = new THREE.Vector3(), na = new THREE.Vector3(), nb = new THREE.Vector3();
  const pa = new THREE.Vector3(), pb = new THREE.Vector3();
  const rest = attrs.filter(([name]) => name !== 'position' && name !== 'skinIndex' && name !== 'skinWeight');
  const SI = flat.skinIndex, SW = flat.skinWeight, bone = new Float64Array(8), wt = new Float64Array(8);
  for (let e = 0; e < mids.size; e++) {
    const i = ends[e * 2], j = ends[e * 2 + 1], v = n + e;
    a.fromArray(P, i * 3); b.fromArray(P, j * 3); m.addVectors(a, b).multiplyScalar(0.5);
    const s = place[i] === place[j] ? undefined : edges.get(ek(place[i], place[j]));
    if (s !== undefined) {
      const up = place[i] < place[j];
      na.fromArray(edgeN, up ? s : s + 3).normalize(); nb.fromArray(edgeN, up ? s + 3 : s).normalize();
      const da = pa.copy(m).sub(a).dot(na), db = pb.copy(m).sub(b).dot(nb);
      pa.copy(m).addScaledVector(na, -da); pb.copy(m).addScaledVector(nb, -db); // (the middle laid onto each end's tangent plane)
      m.lerp(pa.add(pb).multiplyScalar(0.5), ALPHA);
    }
    m.toArray(made.position, v * 3);
    if (SI && SW) {
      // The bones of both ends, half each, the four that count most.
      let c = 0;
      for (const x of [i, j]) for (let q = 0; q < 4; q++) {
        const w = SW[x * 4 + q] * 0.5, id = SI[x * 4 + q];
        if (!(w > 0)) continue;
        let at = 0; while (at < c && bone[at] !== id) at++;
        if (at === c) { bone[c] = id; wt[c++] = 0; }
        wt[at] += w;
      }
      for (let x = 1; x < c; x++) { const w = wt[x], id = bone[x]; let y = x; for (; y > 0 && wt[y - 1] < w; y--) { wt[y] = wt[y - 1]; bone[y] = bone[y - 1]; } wt[y] = w; bone[y] = id; }
      c = Math.min(c, 4);
      let sum = 0; for (let x = 0; x < c; x++) sum += wt[x];
      for (let x = 0; x < c; x++) { made.skinIndex[v * 4 + x] = bone[x]; made.skinWeight[v * 4 + x] = wt[x] / (sum || 1); }
    }
    for (const [name, attr] of rest) {
      const f = flat[name], to = made[name], size = attr.itemSize;
      for (let c = 0; c < size; c++) to[v * size + c] = (f[i * size + c] + f[j * size + c]) * 0.5;
      if (name === 'normal') { const o = v * 3, l = Math.hypot((f[i * 3] + f[j * 3]) * 0.5, (f[i * 3 + 1] + f[j * 3 + 1]) * 0.5, (f[i * 3 + 2] + f[j * 3 + 2]) * 0.5) || 1; to[o] /= l; to[o + 1] /= l; to[o + 2] /= l; }
    }
  }
  out.setIndex(total > 65535 ? new THREE.BufferAttribute(index, 1) : new THREE.BufferAttribute(new Uint16Array(index), 1));
  for (const g of geo.groups) out.addGroup(g.start * 4, g.count * 4, g.materialIndex);
  out.boundingBox = geo.boundingBox?.clone() ?? null; out.boundingSphere = geo.boundingSphere?.clone() ?? null;
  out.userData = { ...geo.userData };
  const whole = geo.userData.whole as (() => THREE.BufferGeometry) | undefined; let had: THREE.BufferGeometry | undefined; if (whole) out.userData.whole = () => (had ??= tessellate(whole())); // (what it was before its cape was taken off: capes.ts)
  return out;
}

const done = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();

/** Every mesh under `scene` given its geometry tessellated, worked out once per geometry and shared from then on (so a
 *  loaded model's scene, done in place, passes it on to every copy made of it after). */
export function tessellateScene(scene: THREE.Object3D) {
  scene.traverse(o => {
    const m = o as THREE.Mesh;
    if (!m.isMesh || m.name === 'Face' || /^(plate[1-9]|leather|cloth)\d*_/.test(m.name)) return; // (plate's sheets and leather's and cloth's panels and the faces are built as fine as they need: rounding them only softens their edges)
    let g = done.get(m.geometry);
    if (!g) { g = tessellate(m.geometry); done.set(m.geometry, g); done.set(g, g); }
    m.geometry = g;
  });
}
