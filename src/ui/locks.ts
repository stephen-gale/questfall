// How the hair of somebody dressed by hand is cut (costume.ts; the named villains, villainPeople.ts), where WoW's picture of him has it
// other than the close crop every man's figure has: hanging to the shoulders, none at all, or none on top.
import * as THREE from 'three';
import { headOf, onHead, strands, toHead } from './faces';
import type { Figure } from './models';
import { keepPaint } from './paint';

/** `long`: to the shoulders; `bald`; `balding`: none on top; `thinning`: that, and long at the sides. */
export type Cut = 'long' | 'bald' | 'balding' | 'thinning';
/** The atlas's square of hair, across (skin's is the one before it), and how high up the head a balding man's stops. */
const HAIR = 1, CROWN = 0.5;

export function cutHair(f: Figure, cut: Cut) {
  const heads: THREE.SkinnedMesh[] = [];
  f.body.traverse(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh && m.name !== 'Face' && /_Head/.test(m.name + (m.parent?.name ?? '')) && !/Hooded/.test(m.name + (m.parent?.name ?? '')) && headOf(m) >= 0 && m.geometry.getAttribute('uv')) heads.push(m); });
  const m = heads.find(h => h.visible) ?? heads[0]; if (!m) return;
  if (cut !== 'long') for (const h of heads) shave(h, cut === 'bald' ? -9 : CROWN);
  if (m.userData.cut) return; m.userData.cut = true;
  if (cut === 'long' || cut === 'thinning') {
    const hang = new THREE.SkinnedMesh(curtain(m, cut === 'thinning' ? CROWN - 0.02 : 0.6), m.material); hang.name = 'Locks'; hang.bind(m.skeleton, m.bindMatrix);
    strands([hang], 1); // (which way it runs, as for what covers a head, however low this starts: `flow`, faces.ts)
    const g = hang.geometry, p = g.getAttribute('position'), run = g.getAttribute('hairAt'), by = toHead(m), v = new THREE.Vector3();
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(by); run.setXYZW(i, v.x, v.z + 0.05, Math.atan2(Math.hypot(v.x, v.z + 0.05), Math.max(0, v.y - 0.32)) * 0.4 + Math.max(0, 0.32 - v.y) + 0.55, 2); }
    const own = hang.material as THREE.MeshStandardMaterial; own.side = THREE.DoubleSide; keepPaint(own); f.materials.push(own);
    m.parent!.add(hang);
  }
}
/** A bare head's shape, in a human head's measure: its middle, how far it goes each way from there, and how square it is. */
const SKULL = { at: new THREE.Vector3(0, 0.3, 0), wide: new THREE.Vector3(0.33, 0.42, 0.438), square: 2.8 };
/** The hair above `from` made skin, and brought down on to the skull. */
function shave(m: THREE.SkinnedMesh, from: number) {
  if (m.geometry.userData.shaven) return; // (a head put back as it was by dressing him again is shaven again)
  const g = m.geometry = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone(), p = g.getAttribute('position'), uv = g.getAttribute('uv'), to = new Float32Array(uv.count * 2), by = toHead(m), v = new THREE.Vector3(), keep: number[] = [], under = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()];
  for (let i = 0; i < p.count; i += 3) {
    const y = [0, 1, 2].reduce((n, k) => n + v.fromBufferAttribute(p, i + k).applyMatrix4(by).y / 3, 0), hair = Math.floor(uv.getX(i) * 8) === HAIR && uv.getY(i) < 0.25, off = hair && y > from;
    // (the underside of the fringe, laid flat, would show as a dark strip)
    const [a, b, c] = under.map((u, k) => u.fromBufferAttribute(p, i + k).applyMatrix4(by)), fringe = under.every(u => u.z > 0.2 && u.y < 0.62 && Math.abs(u.x) < 0.27), brow = !hair && under.every(u => u.z > 0.3 && u.y > 0.52); // (`brow`: the old head's strip of forehead under it, which the painted face has its own of)
    if (!off && !brow || off && !fringe && b.sub(a).cross(c.sub(a)).normalize().y > -0.35) keep.push(i, i + 1, i + 2);
    for (let k = 0; k < 3; k++) { to[(i + k) * 2] = off ? 0.5 / 8 : uv.getX(i + k); to[(i + k) * 2 + 1] = off ? 0.03 : uv.getY(i + k); }
  }
  const back = by.clone().invert(), at = new Float32Array(p.count * 3), n = g.getAttribute('normal'), turned = new Float32Array(p.count * 3), q = new THREE.Vector3(), { at: mid, wide, square } = SKULL, e = [0, 1, 2];
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i); q.fromBufferAttribute(n, i);
    const hair = Math.floor(uv.getX(i) * 8) === HAIR && uv.getY(i) < 0.25, y = v.clone().applyMatrix4(by).y, k = hair ? THREE.MathUtils.smoothstep(y, from, from + 0.07) : 0;
    if (k > 0) {
      v.applyMatrix4(by); const d = v.clone().sub(mid), r = e.reduce((s, a) => s + Math.abs(d.getComponent(a) / wide.getComponent(a)) ** square, 0) ** (1 / square), on = d.clone().divideScalar(r || 1);
      const out = new THREE.Vector3(...e.map(a => Math.sign(on.getComponent(a)) * Math.abs(on.getComponent(a) / wide.getComponent(a)) ** (square - 1) / wide.getComponent(a)) as [number, number, number]).normalize();
      v.lerp(on.add(mid), k).applyMatrix4(back); q.lerp(out.transformDirection(back), k).normalize();
    }
    v.toArray(at, i * 3); q.toArray(turned, i * 3);
  }
  g.setAttribute('position', new THREE.BufferAttribute(at, 3)); g.setAttribute('normal', new THREE.BufferAttribute(turned, 3));
  g.setAttribute('uv', new THREE.BufferAttribute(to, 2)); g.setIndex(keep); g.userData = { ...g.userData, shaven: true };
}
/** Hair hanging from the crown round the back and sides of the head to the shoulders, in locks of uneven length. */
function curtain(m: THREE.SkinnedMesh, top: number): THREE.BufferGeometry {
  const pos: number[] = [], uv: number[] = [], index: number[] = [], S = 36, R = 9, FROM = 0.52; // (how far round from the front it starts, in radians)
  for (let layer = 0; layer < 2; layer++) for (let k = 0; k <= S; k++) { // (its outside, then its inside)
    const a = FROM + (k / S) * (Math.PI * 2 - FROM * 2), s = Math.sin(a), c = Math.cos(a), wave = 0.5 + 0.5 * Math.cos(k * 2.1), side = Math.abs(s), foot = -0.16 - 0.05 * wave + 0.05 * side;
    for (let r = 0; r <= R; r++) {
      const t = r / R, y = top + (foot - top) * t, over = Math.min(1, t * 5), sq = (v: number) => Math.sign(v) * Math.abs(v) ** 0.62;
      const out = (0.93 + 0.07 * Math.sin(over * Math.PI / 2) + 0.012 * wave * t - 0.05 * t * t) - layer * (0.035 + 0.05 * (1 - t));
      pos.push(sq(s) * 0.37 * out, y, -0.02 + sq(c) * (c > 0 ? 0.36 : 0.42) * out); uv.push((HAIR + 0.5) / 8, 0.1);
    }
  }
  const W = R + 1, half = (S + 1) * W;
  const quad = (a: number, b: number, c: number, d: number) => index.push(a, b, c, b, d, c);
  for (let k = 0; k < S; k++) for (let r = 0; r < R; r++) { const a = k * W + r, b = a + 1, c = a + W, d = c + 1; quad(a, b, c, d); quad(half + a, half + c, half + b, half + d); }
  for (let k = 0; k < S; k++) quad(k * W + R, half + k * W + R, (k + 1) * W + R, half + (k + 1) * W + R);
  for (let r = 0; r < R; r++) { quad(r, half + r, r + 1, half + r + 1); quad(S * W + r, S * W + r + 1, half + S * W + r, half + S * W + r + 1); }
  return onHead(m, 1, pos, uv, index);
}
