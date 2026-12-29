// How each kind of weapon and shield is laid out in the bag's pictures (src/gearShots.ts): close up, as WoW's icons are (Steve
// 2026-12-29). A mace, axe, staff, spear or wand is its head filling the picture; a sword its hilt and the blade running out of the
// corner, or its blade if that's the broad part; a bow its upper limb, grip and string; a gun its barrel; a shield leant and large.
// Where the head or the guard is, is measured from the model, so a new weapon needs nothing more than its row in the game's own lists.
import * as THREE from 'three';
import { BOSS_ARMS } from './engine/bossLoot';
import { BLUE_ARMS, BLUE_SHIELDS, GREEN_ARMS, GREEN_SHIELDS } from './engine/gearNames';

export type Arms = 'sword' | 'dagger' | 'axe' | 'mace' | 'spear' | 'staff' | 'wand' | 'fist' | 'bow' | 'crossbow' | 'gun' | 'shield' | 'orb' | 'quiver';
const KIND: Record<string, Arms> = { ebon_greatsword: 'sword', runed_soulblade: 'sword', runed_soulsaber: 'sword', old_blunderbuss: 'gun', worn_bow: 'bow' }; // (those in no list)
for (const rack of [GREEN_ARMS, BLUE_ARMS]) for (const by of Object.values(rack)) for (const [w, arms] of Object.entries(by)) for (const [look] of arms!) KIND[look] = w as Arms;
for (const [look] of [...GREEN_SHIELDS, ...BLUE_SHIELDS].flat()) KIND[look] = 'shield';
for (const a of BOSS_ARMS) if (a.weapon) KIND[a.look] = a.weapon as Arms; else if (a.kind === 'shield') KIND[a.look] = 'shield';
export const kindOf = (look: string): Arms => (look.startsWith('orb_') ? 'orb' : look.startsWith('quiver_') ? 'quiver' : KIND[look]);

/** How it's turned to be looked at: about its width, its length (the second), and then in the picture. */
export const TURN: Record<Arms, [number, number, number]> = {
  sword: [0, 0.35, -Math.PI / 4], dagger: [0, 0.35, -Math.PI / 4], axe: [0.12, 0.4, -Math.PI / 4], mace: [0.2, 0.6, -Math.PI / 4], spear: [0, 0.35, -Math.PI / 4], staff: [0, 0.4, -Math.PI / 4], wand: [0, 0.4, -Math.PI / 4], fist: [0, 0.35, -Math.PI / 4],
  bow: [-1.3, 0, Math.PI / 4], crossbow: [Math.PI / 2 - 0.5, 0, -Math.PI / 4], gun: [0, Math.PI / 2 - 0.35, Math.PI / 4], shield: [0.08, 0.5, -0.24], orb: [0.1, 0.4, 0], quiver: [0, 0.5, -0.5],
};

/** The square of the picture to show, in the plane it's looked at in: its middle and half its width. */
export function aim(of: THREE.Object3D, kind: Arms): { at: THREE.Vector3; half: number } {
  of.updateMatrixWorld(true);
  const pts: THREE.Vector2[] = [], a = new THREE.Vector3(), b = new THREE.Vector3(), box = new THREE.Box2();
  of.traverseVisible(o => {
    const m = o as THREE.Mesh; if (!m.isMesh) return;
    const p = m.geometry.getAttribute('position'), idx = m.geometry.getIndex(), n = idx ? idx.count : p.count, at = (i: number, v: THREE.Vector3) => v.fromBufferAttribute(p, idx ? idx.getX(i) : i).applyMatrix4(m.matrixWorld);
    for (let t = 0; t + 2 < n; t += 3) for (let k = 0; k < 3; k++) { at(t + k, a); at(t + (k + 1) % 3, b); for (let s = 0; s < 6; s++) pts.push(new THREE.Vector2(a.x + (b.x - a.x) * s / 6, a.y + (b.y - a.y) * s / 6)); }
  });
  box.setFromPoints(pts);
  const mid = box.getCenter(new THREE.Vector2()), size = box.getSize(new THREE.Vector2()), whole = Math.max(size.x, size.y) / 2;
  const square = (x: number, y: number, half: number) => ({ at: new THREE.Vector3(x, y, 0), half });
  const towards = (x: number, y: number, share: number) => square(mid.x + size.x / 2 * x, mid.y + size.y / 2 * y, whole * share);
  if (kind === 'shield') return towards(0, 0, 0.97);
  if (kind === 'orb') return towards(0, 0.04, 0.95);
  if (kind === 'quiver' || kind === 'fist') return towards(0, 0, 0.98);
  if (kind === 'bow') return towards(0.36, 0.36, 0.62);
  if (kind === 'crossbow') return towards(-0.16, -0.14, 0.8);
  if (kind === 'gun') return towards(0.34, 0.34, 0.66);

  // (the rest run from corner to corner: how broad each is, all along its length)
  const N = 60, along = (p: THREE.Vector2) => (p.x + p.y) * Math.SQRT1_2, across = (p: THREE.Vector2) => (p.x - p.y) * Math.SQRT1_2;
  let lo = Infinity, hi = -Infinity; for (const p of pts) { lo = Math.min(lo, along(p)); hi = Math.max(hi, along(p)); }
  const long = hi - lo, min = Array<number>(N).fill(Infinity), max = Array<number>(N).fill(-Infinity), bin = (p: THREE.Vector2) => Math.min(N - 1, Math.floor((along(p) - lo) / long * N));
  for (const p of pts) { const i = bin(p), v = across(p); min[i] = Math.min(min[i], v); max[i] = Math.max(max[i], v); }
  const wide = min.map((v, i) => Math.max(0, max[i] - v)), broadest = (from: number, to: number) => { let k = Math.floor(from * N); for (let i = k; i < to * N; i++) if (wide[i] > wide[k]) k = i; return k; };
  const onLine = (u: number, v: number, half: number) => square((u + v) * Math.SQRT1_2, (u - v) * Math.SQRT1_2, half);
  const middle = (from: number, to: number) => { let l = Infinity, h = -Infinity; for (let i = from; i <= to; i++) { l = Math.min(l, min[i]); h = Math.max(h, max[i]); } return (l + h) / 2; };

  const bent = () => { const m = (i: number) => (min[i] + max[i]) / 2, a = Math.floor(N * 0.4), z = Math.floor(N * 0.94), c = Math.floor(N * 0.67); return Math.abs(m(c) - (m(a) + m(z)) / 2) / long; };

  if (kind === 'sword' || kind === 'dagger') {
    const guard = broadest(0.06, 0.42), blade = broadest(0.48, 1), broad = wide[blade] > wide[guard] * 0.85 || bent() > 0.05; // (a cleaver or a curved blade is known by all of it)
    const show = broad ? 0.86 : kind === 'dagger' ? 0.8 : 0.62, half = long * show / 2 * Math.SQRT1_2, from = broad ? 1.02 - show : Math.max(0, guard / N - (kind === 'dagger' ? 0.2 : 0.13));
    return onLine(lo + long * (from + show / 2), middle(Math.floor(from * N), Math.min(N - 1, Math.floor((from + show) * N))) * 0.8, half);
  }
  const shaft = [...wide.slice(Math.floor(N * 0.15), Math.floor(N * 0.55))].sort((p, q) => p - q)[Math.floor(N * 0.2)], top = broadest(0.55, 1);
  let foot = top, thin = 0; for (let i = top; i > N * 0.35 && thin < 3; i--) { if (wide[i] < Math.max(shaft * 1.35, wide[top] * 0.3)) thin++; else { foot = i; thin = 0; } }
  const bare = N - foot < N * 0.12 || wide[top] < shaft * 1.5; if (bare) foot = Math.floor(N * 0.68); // (a plain rod: a good length of it)
  if (bare && bent() > 0.1) return towards(0, 0, 0.98); // (a whip or a tail, all of it)
  const head = new THREE.Box2().setFromPoints(pts.filter(p => bin(p) >= foot)), c = head.getCenter(new THREE.Vector2()), s = head.getSize(new THREE.Vector2()), half = Math.min(Math.max(s.x, s.y) / 2 * 1.04, whole * 0.62);
  c.addScalar(-half * 0.1); if (half === whole * 0.62) c.set(Math.max(c.x, head.max.x - half * 0.96), Math.max(c.y, head.max.y - half * 0.96)); // (a very long head: its end)
  return square(c.x, c.y, half);
}
