import * as THREE from 'three';
import { BEHIND } from './behind';

// A village is one model, so all of it turned to glass when a single hut hid you (Steve 2026-12-26: whatever hides you turns to glass, and
// nothing else). Its houses are told apart here by where they stand, and each turns by itself (cull.ts), still in one draw.

/** At most how many a model is told apart into (the shader has a number for each: `aBits`, world.ts). */
export const BITS = 8;
const STEP = 0.5;
/** One of a model's houses: its own box and faces, in its part's own space, and how tall it stands (m). */
export interface Bit { box: THREE.Box3; shape: THREE.BufferGeometry; tall: number }
interface Part { geometry: THREE.BufferGeometry; matrix: THREE.Matrix4 }

/** Tells a model's houses apart: which each corner belongs to goes in its `bit`. What each part has of each house (null: nothing), or null if
 *  it's all one. What's tall enough to hide someone makes a house, and all that's lower goes with the nearest. */
export function apart(parts: Part[]): (Bit | null)[][] | null {
  const v = new THREE.Vector3(), all = parts.map(({ geometry: g, matrix }) => {
    const p = g.getAttribute('position'), at = new Float32Array(p.count * 3), i = g.index, n = i ? i.count : p.count, ix = new Uint32Array(n);
    for (let k = 0; k < p.count; k++) v.fromBufferAttribute(p, k).applyMatrix4(matrix).toArray(at, k * 3);
    for (let k = 0; k < n; k++) ix[k] = i ? i.getX(k) : k;
    return { at, ix };
  });
  const cell = (x: number, z: number) => (Math.round(x / STEP) + 512) * 1024 + Math.round(z / STEP) + 512, cells = new Map<number, number>();
  for (const { at, ix } of all) for (let t = 0; t < ix.length; t += 3) {
    const [a, b, c] = [ix[t] * 3, ix[t + 1] * 3, ix[t + 2] * 3], hi = Math.max(at[a + 1], at[b + 1], at[c + 1]);
    if (hi < BEHIND.head) continue;
    const xs = [at[a], at[b], at[c]], zs = [at[a + 2], at[b + 2], at[c + 2]];
    for (let x = Math.min(...xs); x <= Math.max(...xs) + STEP / 2; x += STEP) for (let z = Math.min(...zs); z <= Math.max(...zs) + STEP / 2; z += STEP) cells.set(cell(x, z), -1);
  }
  // Those that touch are one house.
  const found: { n: number; x: number; z: number }[] = [];
  for (const start of cells.keys()) {
    if (cells.get(start) !== -1) continue;
    const id = found.length, q = [start], sum = { n: 0, x: 0, z: 0 }; cells.set(start, id);
    for (let c = q.pop(); c !== undefined; c = q.pop()) {
      sum.n++; sum.x += Math.floor(c / 1024); sum.z += c % 1024;
      for (const d of [1, -1, 1024, -1024, 1025, 1023, -1023, -1025]) if (cells.get(c + d) === -1) { cells.set(c + d, id); q.push(c + d); }
    }
    found.push(sum);
  }
  // The smallest goes in with its nearest, till they're few enough.
  const into = found.map((_, i) => i), left = new Set(into);
  while (left.size > BITS) {
    const ids = [...left], small = ids.reduce((a, b) => (found[b].n < found[a].n ? b : a)), s = found[small], far = (i: number) => Math.hypot(found[i].x / found[i].n - s.x / s.n, found[i].z / found[i].n - s.z / s.n);
    const to = ids.filter(i => i !== small).reduce((a, b) => (far(b) < far(a) ? b : a));
    found[to].n += s.n; found[to].x += s.x; found[to].z += s.z; left.delete(small); into.forEach((w, i) => { if (w === small) into[i] = to; });
  }
  const order = [...left]; if (order.length < 2) return null;
  const spots = [...cells].map(([c, id]) => [Math.floor(c / 1024), c % 1024, order.indexOf(into[id])] as const), known = new Map(spots.map(([x, z, b]) => [x * 1024 + z, b]));
  const bitAt = (x: number, z: number) => {
    const c = cell(x, z); let b = known.get(c);
    if (b === undefined) { const cx = Math.floor(c / 1024), cz = c % 1024; let near = Infinity; b = 0; for (const [sx, sz, sb] of spots) { const d = (sx - cx) ** 2 + (sz - cz) ** 2; if (d < near) { near = d; b = sb; } } known.set(c, b); }
    return b;
  };
  return parts.map(({ geometry: g }, n) => {
    const { at, ix } = all[n], bit = new Float32Array(at.length / 3).fill(-1), faces = order.map(() => [] as number[]), p = g.getAttribute('position');
    // (A face goes whole: by its middle, or the house a corner of it is in already.)
    for (let t = 0; t < ix.length; t += 3) {
      const [a, b, c] = [ix[t], ix[t + 1], ix[t + 2]], to = [bit[a], bit[b], bit[c]].find(k => k >= 0) ?? bitAt((at[a * 3] + at[b * 3] + at[c * 3]) / 3, (at[a * 3 + 2] + at[b * 3 + 2] + at[c * 3 + 2]) / 3);
      for (const k of [a, b, c]) if (bit[k] < 0) bit[k] = to;
      faces[to].push(a, b, c);
    }
    for (let k = 0; k < bit.length; k++) if (bit[k] < 0) bit[k] = 0;
    g.setAttribute('bit', new THREE.BufferAttribute(bit, 1));
    return faces.map(f => {
      if (!f.length) return null;
      const shape = new THREE.BufferGeometry(), box = new THREE.Box3(); let tall = 0;
      shape.setAttribute('position', p); shape.setIndex(f);
      for (const k of f) { box.expandByPoint(v.fromBufferAttribute(p, k)); tall = Math.max(tall, at[k * 3 + 1]); }
      return { box, shape, tall };
    });
  });
}
