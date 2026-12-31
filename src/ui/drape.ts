// Hair, beards and tendrils hang over what's worn, never down through it (Steve 2026-12-31: "Fix hair, tendrils etc clipping through"). A style is made
// for a bare head; each time a figure is dressed, how far their chest, collar and shoulders stand out as they stand idle is measured, and whatever hangs
// inside that is brought out to lie on it, a whole lock at a time so it keeps its thickness. Below the chin it goes with the chest and not the head,
// so it stays there as they run, nod and look about. Every place here is by the head's bone, in a human head's measure (faces.ts, `toHead`).
import * as THREE from 'three';
import { headOf } from './faces';
import type { Figure } from './models';

/** What a mesh of hair is made of, by its points `from` to `to`: a lock in rings of `ring` points; a `cap`'s columns of so many, `layers` deep; a `shell`
 *  lying on the face (hanging from `chin`); or a tie, which goes with the lock it's on. */
export interface Strand { from: number; to: number; ring?: number; cap?: number; layers?: number; shell?: true; }
const DRAPE = {
  /** How big the squares are it's measured in, and how clear of it hair lies. */
  cell: 0.045, clear: 0.02,
  /** How fast hair comes out to get over something, and goes back in below it (for each m along). */
  rise: 1.6, fall: 0.12,
  /** The same from where it grows. */
  root: 3,
  /** How much of a lock's tip may be left resting in a shoulder. */
  rest: 0.4,
  /** Any that would come out further than `most`, to get over a towering shoulder, hangs up to `aside` nearer the middle instead. */
  most: 0.4, aside: 0.4,
  /** How far above the top of the collar behind hair begins to go with the chest, and how far below that it does so wholly. */
  from: 0.12, full: 0.3,
} as const;
const X = 1.3, TOP = 0.5, LOW = -1.9, C = DRAPE.cell, W = Math.ceil(2 * X / C), H = Math.ceil((TOP - LOW) / C);
/** How far forward and back the body goes at each place across and up; and what brings hair on the head, and on the chest, to where it is idle. */
interface Shape { front: Float32Array; back: Float32Array; head: THREE.Matrix4; chest: THREE.Matrix4; /** How the head stands to the chest as they run or fight, from how it does idle. */ nods: THREE.Matrix4[] }

/** His bones as they are at the start of a clip, for as long as `run` takes. */
function posed(f: Figure, clip: string, run: () => void) {
  const bones = new Map<string, THREE.Object3D>(), was: [THREE.Object3D, THREE.Vector3, THREE.Quaternion, THREE.Vector3][] = [];
  f.body.traverse(o => { if ((o as THREE.Bone).isBone) { bones.set(o.name, o); was.push([o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]); } });
  for (const t of f.actions[clip]?.getClip().tracks ?? []) {
    const at = t.name.lastIndexOf('.'), o = bones.get(t.name.slice(0, at)), part = t.name.slice(at + 1); if (!o || part !== 'position' && part !== 'quaternion' && part !== 'scale') continue;
    o[part].fromArray(t.values as unknown as number[], 0);
  }
  f.root.updateWorldMatrix(true, false); f.body.updateMatrixWorld(true); run();
  for (const [o, p, q, s] of was) { o.position.copy(p); o.quaternion.copy(q); o.scale.copy(s); }
  f.body.updateMatrixWorld(true);
}
/** What hair lies on: all that's worn or bare on the trunk and upper arms. */
const bodies = (f: Figure) => { const l: THREE.SkinnedMesh[] = []; for (const part of f.body.children) part.traverseVisible(o => { /* (someone being dressed is hidden till they're done) */ const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh && !(m.material as THREE.Material).transparent /* (light on armour) */ && !/^(Face|Beard|Locks|Scalp|Hairdo|Facial|Horns)$/.test(m.name) && !/_Head|_Leg|_Cape|_Hat|^Race_/.test(m.name + (m.parent?.name ?? ''))) l.push(m); }); return l; };
const NOT = /^(head|lowerarm|wrist|hand|upperleg|lowerleg|foot|toes)/, shapes = new Map<string, Shape>();
function shapeOf(f: Figure, hair: THREE.SkinnedMesh, on: THREE.SkinnedMesh[], key: string): Shape {
  const had = shapes.get(key); if (had) return had;
  const front = new Float32Array(W * H).fill(-9), back = new Float32Array(W * H).fill(9), s: Shape = { front, back, head: new THREE.Matrix4(), chest: new THREE.Matrix4(), nods: [] }, skel = hair.skeleton, h = headOf(hair), c = chestOf(hair);
  let to: THREE.Matrix4 | undefined, first: THREE.Matrix4 | undefined;
  const m4 = new THREE.Matrix4(), v = new THREE.Vector3(), q = new THREE.Vector3();
  for (const clip of ['Idle', 'Idle_Combat', 'Running_A']) if (f.actions[clip] || clip === 'Idle') posed(f, clip, () => {
    const chest = skel.bones[c].matrixWorld;
    if (!to) { // (the first pose is where all of it's measured: the next only by where its chest is)
      const base = f.root.matrixWorld.clone().invert(), head = base.clone().multiply(skel.bones[h].matrixWorld), e = head.elements, kx = 1 / Math.hypot(e[0], e[1], e[2]), ky = 1 / Math.hypot(e[4], e[5], e[6]);
      to = new THREE.Matrix4().makeScale(kx, ky, kx).multiply(new THREE.Matrix4().makeTranslation(-e[12], -e[13], -e[14])).multiply(base); first = chest.clone();
      for (const [m, i] of [[s.head, h], [s.chest, c]] as const) m.copy(to).multiply(skel.bones[i].matrixWorld).multiply(skel.boneInverses[i]).multiply(hair.bindMatrix);
    }
    const by = to.clone().multiply(first!).multiply(chest.clone().invert());
    if (clip !== 'Idle') s.nods.push(by.clone().multiply(skel.bones[h].matrixWorld).multiply(skel.boneInverses[h]).multiply(hair.bindMatrix).multiply(s.head.clone().invert()));
    if (clip === 'Running_A') return; // (his arms go to and fro: only his head's wanted)
    for (const m of on) {
      const g = m.geometry, p = g.getAttribute('position'), si = g.getAttribute('skinIndex'), sw = g.getAttribute('skinWeight'), x = g.getIndex(), n = p.count, at = new Float32Array(n * 3), ok = new Uint8Array(n);
      const mats = m.skeleton.bones.map((b, i) => new THREE.Matrix4().multiplyMatrices(by, b.matrixWorld).multiply(m.skeleton.boneInverses[i]).multiply(m.bindMatrix)), no = m.skeleton.bones.map(b => NOT.test(b.name));
      for (let i = 0; i < n; i++) {
        q.set(0, 0, 0); let most = 0, bone = 0;
        for (let k = 0; k < 4; k++) { const w = sw.getComponent(i, k); if (!w) continue; const b = si.getComponent(i, k); if (w > most) { most = w; bone = b; } m4.copy(mats[b]); q.addScaledVector(v.fromBufferAttribute(p, i).applyMatrix4(m4), w); }
        ok[i] = no[bone] ? 0 : 1; q.toArray(at, i * 3);
        if (ok[i]) mark(s, Math.floor((q.x + X) / C), Math.floor((TOP - q.y) / C), q.z);
      }
      for (let t = 0, all = x ? x.count : n; t < all; t += 3) {
        const [a, b, d] = [0, 1, 2].map(k => (x ? x.getX(t + k) : t + k)); if (!ok[a] || !ok[b] || !ok[d]) continue;
        const ax = (at[a * 3] + X) / C, ay = (TOP - at[a * 3 + 1]) / C, bx = (at[b * 3] + X) / C, by2 = (TOP - at[b * 3 + 1]) / C, dx = (at[d * 3] + X) / C, dy = (TOP - at[d * 3 + 1]) / C, area = (bx - ax) * (dy - ay) - (dx - ax) * (by2 - ay); if (Math.abs(area) < 1e-6) continue;
        for (let j = Math.floor(Math.min(ay, by2, dy)); j <= Math.max(ay, by2, dy); j++) for (let i = Math.floor(Math.min(ax, bx, dx)); i <= Math.max(ax, bx, dx); i++) {
          const px = i + 0.5, py = j + 0.5, u = ((px - ax) * (dy - ay) - (dx - ax) * (py - ay)) / area, w = ((bx - ax) * (py - ay) - (px - ax) * (by2 - ay)) / area; if (u < 0 || w < 0 || u + w > 1) continue;
          mark(s, i, j, at[a * 3 + 2] * (1 - u - w) + at[b * 3 + 2] * u + at[d * 3 + 2] * w);
        }
      }
    }
  });
  if (shapes.size > 24) shapes.delete(shapes.keys().next().value!); shapes.set(key, s); return s;
}
function mark(s: Shape, i: number, j: number, z: number) { if (i < 0 || j < 0 || i >= W || j >= H) return; const k = j * W + i; if (z > s.front[k]) s.front[k] = z; if (z < s.back[k]) s.back[k] = z; }
const chestOf = (m: THREE.SkinnedMesh) => m.skeleton.bones.findIndex(b => b.name === 'chest');
/** How far out a place must come to be clear of the body, forward (`side` 1) or back (-1). */
function need(s: Shape, x: number, y: number, z: number, side: number): number {
  const fx = (x + X) / C - 0.5, fy = (TOP - y) / C - 0.5, i = Math.floor(fx), j = Math.floor(fy); let far = 0;
  for (const [a, b] of [[i, j], [i + 1, j], [i, j + 1], [i + 1, j + 1]]) if (a >= 0 && b >= 0 && a < W && b < H) { const k = b * W + a; if (s.front[k] > -9) far = Math.max(far, side > 0 ? s.front[k] + DRAPE.clear - z : z - s.back[k] + DRAPE.clear); }
  return far;
}
const nod = new THREE.Vector3();
/** The same however the head stands: `h`, how much the place goes with the chest. */
function needs(s: Shape, x: number, y: number, z: number, side: number, h: number): number {
  let far = need(s, x, y, z, side); if (h < 1) for (const n of s.nods) { nod.set(x, y, z).applyMatrix4(n); far = Math.max(far, need(s, x + (nod.x - x) * (1 - h), y + (nod.y - y) * (1 - h), z + (nod.z - z) * (1 - h), side)); }
  return far;
}
/** Each place along a lock out as far as it must be, coming out to it beforehand and hanging nearly straight after. `long`: how far along each is; `z`: how far
 *  out it was made; `from`: how far out it is where it grows (undefined: wherever it likes). */
function eased(out: number[], long: number[], z: number[], from?: number) {
  for (let i = out.length - 2; i >= 0; i--) if (out[i + 1] > 0) out[i] = Math.max(out[i], Math.min(out[i + 1], z[i + 1] + out[i + 1] - z[i] - DRAPE.rise * (long[i + 1] - long[i])));
  if (from !== undefined) for (let i = 0; i < out.length; i++) out[i] = Math.min(Math.max(out[i], i ? 0 : from), from + long[i] * DRAPE.root); // (it still grows from where it did)
  for (let i = 1; i < out.length; i++) if (out[i - 1] > 0) out[i] = Math.max(out[i], Math.min(out[i - 1], z[i - 1] + out[i - 1] - z[i] - DRAPE.fall * (long[i] - long[i - 1])));
}
const smooth = (a: number, b: number, v: number) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };

/** Lay what hangs from a figure's head over what they have on. After they're dressed; it costs nothing if neither has changed. */
export function drape(f: Figure) {
  const hairs = ['Hairdo', 'Facial'].map(n => f.body.getObjectByName(n) as THREE.SkinnedMesh | undefined).filter((m): m is THREE.SkinnedMesh => !!m?.visible && !!m.userData.strands); if (!hairs.length) return;
  const on = bodies(f), key = `${f.key} ${on.map(m => m.geometry.uuid).join()}`;
  for (const m of hairs) { if (m.userData.over === key || headOf(m) < 0 || chestOf(m) < 0) continue; m.userData.over = key; lay(m, shapeOf(f, m, on, key)); }
}
function lay(m: THREE.SkinnedMesh, s: Shape) {
  const g = m.geometry, p = g.getAttribute('position') as THREE.BufferAttribute, flat = (m.userData.flat ??= Float32Array.from(p.array)) as Float32Array, n = p.count, at = new Float32Array(n * 3), out = new Float32Array(n), hang = new Float32Array(n), slid = new Float32Array(n), v = new THREE.Vector3(), facial = m.name === 'Facial', { chin = 0, strands } = m.userData as { chin?: number; strands: Strand[] };
  for (let i = 0; i < n; i++) v.fromArray(flat, i * 3).applyMatrix4(s.head).toArray(at, i * 3);
  let high = 0; while (high < H - 1 && s.back[high * W + (W >> 1)] > 8) high++;
  const start = facial ? chin - 0.02 : Math.min(0.32, TOP - high * C + DRAPE.from), bound = (y: number) => smooth(start, start - DRAPE.full, y), ties: Strand[] = [], moved: number[] = [];
  // Its locks, and which grows out of the end of which (a braid out of the hair tied into it), so they're brought out as one.
  const locks: { t: Strand; ring: number; mid: THREE.Vector3[]; long: number[]; far: number[]; z: number[]; side: number; on?: number; at: number }[] = [];
  for (const t of strands) if (t.ring) {
    const R = t.ring, N = Math.ceil((t.to - t.from) / R), mid: THREE.Vector3[] = [], long: number[] = []; let deep = 0, sum = 0;
    for (let r = 0; r < N; r++) { const a = t.from + r * R, b = Math.min(t.to, a + R), c = new THREE.Vector3(); for (let i = a; i < b; i++) c.add(v.fromArray(at, i * 3)); mid.push(c.divideScalar(b - a)); long.push(r ? long[r - 1] + c.distanceTo(mid[r - 1]) : 0); if (need(s, c.x, c.y, 0, 1) > 0) { deep += c.z * r * r; sum += r * r; } }
    let on: number | undefined, best = 0.1, ring = 0; if (mid[0].y < 0.3) locks.forEach((l, j) => l.mid.forEach((c, r) => { const d = c.distanceTo(mid[0]); if (r > l.mid.length / 2 && d < best) { best = d; on = j; ring = r; } }));
    const side = on !== undefined ? locks[on].side : facial || deep >= -0.05 * sum ? 1 : -1;
    locks.push({ t, ring: R, mid, long, far: [], z: mid.map(c => c.z * side), side, on, at: ring });
  }
  // (the last of a chain says which way the whole of it goes)
  for (const l of locks.slice().reverse()) if (l.on !== undefined && l.mid[l.mid.length - 1].z > 0.05) locks[l.on].side = l.side = 1;
  type Lock = typeof locks[number];
  /** How far across a ring goes when its lock hangs `by` nearer the middle: not where it grows, nor past the middle. */
  const across = (l: Lock, r: number, by: number) => { const x = l.mid[r].x; return -Math.sign(x) * Math.min(Math.abs(x), by * (l.on === undefined ? smooth(0, 0.35, l.long[r]) : 1)); };
  const outs = (l: Lock, by: number) => l.mid.map((c, r) => { const dx = by && across(l, r, by); let most = 0; for (let i = l.t.from + r * l.ring; i < Math.min(l.t.to, l.t.from + (r + 1) * l.ring); i++) most = Math.max(most, needs(s, at[i * 3] + dx, at[i * 3 + 1], at[i * 3 + 2], l.side, bound(c.y))); return most; });
  for (const l of locks) { if (l.on !== undefined) l.side = locks[l.on].side; l.z = l.mid.map(c => c.z * l.side); l.far = outs(l, 0); }
  const first = (j: number): number => locks[j].on === undefined ? j : first(locks[j].on!), whole = new Map<number, Lock[]>(); locks.forEach((l, j) => { const k = first(j); whole.set(k, [...whole.get(k) ?? [], l]); });
  for (const all of whole.values()) {
    const worst = (by: number) => Math.max(...all.flatMap(l => outs(l, by))); let best = Math.max(...all.flatMap(l => l.far)), go = 0; if (best <= DRAPE.most) continue;
    for (let by = 0.05; by <= DRAPE.aside; by += 0.05) { const w = worst(by) + by * 0.5; if (w < best) { best = w; go = by; } }
    if (go) for (const l of all) { l.far = outs(l, go); l.mid.forEach((_, r) => { const dx = across(l, r, go); for (let i = l.t.from + r * l.ring; i < Math.min(l.t.to, l.t.from + (r + 1) * l.ring); i++) { at[i * 3] += dx; slid[i] = dx; } }); }
  }
  // (one that only just meets a shoulder with its tip rests on it: brought right out in front, it stuck out in the air)
  const grown = new Set(locks.map(l => l.on)); locks.forEach((l, j) => { if (facial || grown.has(j) || l.on !== undefined) return; let r = l.far.length; while (r > 0 && l.far[r - 1] > 0) r--; if (r > 0 && l.long[l.long.length - 1] - l.long[r] < DRAPE.rest && Math.max(...l.far.slice(r)) > 0.15) l.far.fill(0, r); });
  for (const l of locks.slice().reverse()) if (l.on !== undefined) { const p = locks[l.on]; p.far[l.at] = Math.max(p.far[l.at], ...l.far.slice(0, 2)); }
  for (const l of locks) {
    eased(l.far, l.long, l.z, l.on === undefined ? 0 : locks[l.on].far[l.at]);
    for (let i = l.t.from; i < l.t.to; i++) { const r = Math.floor((i - l.t.from) / l.ring); out[i] = l.far[r] * l.side; hang[i] = bound(l.mid[r].y); } moved.push(l.t.from, l.t.to);
  }
  for (const t of strands) {
    if (t.ring) continue;
    if (t.cap) {
      const R = t.cap, layers = t.layers ?? 1, S = (t.to - t.from) / layers / R;
      for (let k = 0; k < S; k++) {
        const far = Array<number>(R).fill(0), long = [0], side = at[(t.from + k * R + R - 1) * 3 + 2] >= 0 ? 1 : -1;
        for (let i = 0; i < R; i++) { for (let l = 0; l < layers; l++) { const j = (t.from + (l * S + k) * R + i) * 3, z = at[j + 2]; far[i] = Math.max(far[i], needs(s, at[j], at[j + 1], z, side, bound(at[j + 1])) * smooth(0, 0.14, z * side)); } if (i) { const a = (t.from + k * R + i) * 3; long.push(long[i - 1] + Math.hypot(at[a] - at[a - 3], at[a + 1] - at[a - 2], at[a + 2] - at[a - 1])); } }
        eased(far, long, far.map((_, i) => at[(t.from + k * R + i) * 3 + 2] * side)); for (let l = 0; l < layers; l++) for (let i = 0; i < R; i++) { const j = t.from + (l * S + k) * R + i; out[j] = far[i] * side; hang[j] = bound(at[j * 3 + 1]); }
      }
    } else if (t.shell) { // (a beard that lies on the face: a sheet, so by where across and up each of it is)
      const far = new Float32Array(W * H), cell = (i: number) => Math.min(H - 1, Math.max(0, Math.floor((TOP - at[i * 3 + 1]) / C))) * W + Math.min(W - 1, Math.max(0, Math.floor((at[i * 3] + X) / C)));
      for (let i = t.from; i < t.to; i++) { const k = cell(i), y = at[i * 3 + 1]; far[k] = Math.max(far[k], Math.min(needs(s, at[i * 3], y, at[i * 3 + 2], 1, bound(y)), Math.max(0, chin - y) * DRAPE.root)); }
      for (let j = H - 2; j >= 0; j--) for (let i = 0; i < W; i++) far[j * W + i] = Math.max(far[j * W + i], far[(j + 1) * W + i] - DRAPE.rise * C);
      for (let j = 1; j < H; j++) for (let i = 0; i < W; i++) far[j * W + i] = Math.max(far[j * W + i], far[(j - 1) * W + i] - DRAPE.fall * C);
      for (let a = 0; a < 3; a++) for (let j = 0; j < H; j++) { for (let i = 1; i < W; i++) far[j * W + i] = Math.max(far[j * W + i], far[j * W + i - 1] - C * 0.8); for (let i = W - 2; i >= 0; i--) far[j * W + i] = Math.max(far[j * W + i], far[j * W + i + 1] - C * 0.8); }
      for (let i = t.from; i < t.to; i++) { const fx = Math.min(W - 1.01, Math.max(0, (at[i * 3] + X) / C - 0.5)), fy = Math.min(H - 1.01, Math.max(0, (TOP - at[i * 3 + 1]) / C - 0.5)), a = Math.floor(fx), b = Math.floor(fy), k = b * W + a, u = fx - a, w = fy - b; out[i] = Math.min((far[k] * (1 - u) + far[k + 1] * u) * (1 - w) + (far[k + W] * (1 - u) + far[k + W + 1] * u) * w, Math.max(0, chin - at[i * 3 + 1]) * DRAPE.root); hang[i] = bound(at[i * 3 + 1]); }
    } else ties.push(t);
  }
  for (const t of ties) { // (with the nearest of the hair it's on)
    const c = new THREE.Vector3(); for (let i = t.from; i < t.to; i++) c.add(v.fromArray(at, i * 3)); c.divideScalar(t.to - t.from); let best = 0.25, go = 0, dx = 0;
    for (let k = 0; k < moved.length; k += 2) for (let i = moved[k]; i < moved[k + 1]; i++) { v.fromArray(at, i * 3).x -= slid[i]; const d = v.distanceTo(c); if (d < best) { best = d; go = out[i]; dx = slid[i]; } }
    for (let i = t.from; i < t.to; i++) at[i * 3] += dx; out.fill(go, t.from, t.to); hang.fill(bound(c.y), t.from, t.to);
  }
  // How it's lit goes by how it hangs, not by how it's kept in the file.
  for (let i = 0; i < n; i++) p.setXYZ(i, at[i * 3], at[i * 3 + 1], at[i * 3 + 2] + out[i]);
  g.computeVertexNormals(); const lit = g.getAttribute('normal') as THREE.BufferAttribute, q = new THREE.Vector3();
  // Put where they go, by the bones they now hang from.
  const si = g.getAttribute('skinIndex') as THREE.BufferAttribute, sw = g.getAttribute('skinWeight') as THREE.BufferAttribute, chest = chestOf(m), mix = new THREE.Matrix4(), home = s.head.clone().invert();
  for (let i = 0, last = -1; i < n; i++) {
    const h = hang[i]; v.set(at[i * 3], at[i * 3 + 1], at[i * 3 + 2] + out[i]);
    if (h !== last) { last = h; if (h) { for (let k = 0; k < 16; k++) mix.elements[k] = s.head.elements[k] * (1 - h) + s.chest.elements[k] * h; mix.invert(); } else mix.copy(home); }
    v.applyMatrix4(mix); p.setXYZ(i, v.x, v.y, v.z); q.fromBufferAttribute(lit, i).transformDirection(mix); lit.setXYZ(i, q.x, q.y, q.z); si.setY(i, h ? chest : 0); sw.setXY(i, 1 - h, h);
  }
  p.needsUpdate = si.needsUpdate = sw.needsUpdate = lit.needsUpdate = true;
}
