// Weight and give in how bodies move (Steve, 2026-12-27: "Do 1 to 5"): you lean into a start or a turn and rock as you stop; a blow that's dodged, parried,
// blocked or missed is seen on the body it was meant for; and what you strike at on the run you turn your chest to. All of it's laid over whatever clip is
// playing, and only for show: nothing here moves anyone, or changes when a blow lands.
import * as THREE from 'three';
import type { Figure } from './models';

/** `push`: how far you lean for each m/s you've yet to settle into (rad); `most`: at most; `settle`: how soon you've settled (a second); `spring`, `damp`: how
 *  the body follows (a little past, then back). */
const LEAN = { push: 0.045, most: 0.2, settle: 7, spring: 150, damp: 14 } as const;
/** Leaning, as a push over the ground in the world's own directions (x and z: rad). */
export class Lean {
  x = 0; z = 0; private vx = 0; private vz = 0; private hx = 0; private hz = 0;
  step(velX: number, velZ: number, dt: number) {
    if (dt <= 0) return;
    const h = Math.min(dt, 1 / 30), k = 1 - Math.exp(-h * LEAN.settle);
    this.hx += (velX - this.hx) * k; this.hz += (velZ - this.hz) * k;
    let tx = (velX - this.hx) * LEAN.push, tz = (velZ - this.hz) * LEAN.push; const m = Math.hypot(tx, tz); if (m > LEAN.most) { tx *= LEAN.most / m; tz *= LEAN.most / m; }
    this.vx += ((tx - this.x) * LEAN.spring - this.vx * LEAN.damp) * h; this.vz += ((tz - this.z) * LEAN.spring - this.vz * LEAN.damp) * h;
    this.x += this.vx * h; this.z += this.vz * h;
  }
  rest() { this.x = this.z = this.vx = this.vz = this.hx = this.hz = 0; }
}
/** Tip a body (its feet where they are) towards a way over the ground, whichever way it faces. */
export function tip(body: THREE.Object3D, x: number, z: number, facing: number) {
  const s = Math.sin(facing), c = Math.cos(facing);
  body.rotation.x += x * s + z * c; body.rotation.z -= x * c - z * s;
}

export type How = 'dodge' | 'parry' | 'block' | 'miss';
/** What each does, `time` s long: how far the body goes to one side and back from the blow (rad), and how far its feet do (m). */
const GIVE: Record<How, { time: number; side: number; back: number; step: number }> = {
  dodge: { time: 0.46, side: 0.35, back: 0.12, step: 0.26 },
  parry: { time: 0.36, side: 0.1, back: 0.13, step: 0.05 },
  block: { time: 0.36, side: 0, back: 0.16, step: 0.08 },
  miss: { time: 0.36, side: 0.16, back: 0.05, step: 0.06 },
};
/** A blow given way to: which way it came (x, z: from the striker, a length of 1), which side they go, and how long ago. */
export interface Give { how: How; x: number; z: number; side: 1 | -1; t: number }
export function giveWay(how: How, from: { x: number; z: number }, at: { x: number; z: number }, side: 1 | -1): Give {
  const x = at.x - from.x, z = at.z - from.z, d = Math.hypot(x, z) || 1;
  return { how, x: x / d, z: z / d, side, t: 0 };
}
/** Lay it over a figure (`body`: what tips; `root`: what steps aside; `k`: how big it is, a giant hardly stirring). False once it's over. */
export function give(g: Give, body: THREE.Object3D, root: THREE.Object3D, facing: number, k: number, dt: number): boolean {
  g.t += dt; const w = GIVE[g.how], u = g.t / w.time; if (u >= 1) return false;
  const e = Math.sin(Math.PI * Math.sqrt(u)) / Math.max(1, k) ** 1.2, sx = -g.z * g.side, sz = g.x * g.side; // (quick away, slower back)
  tip(body, (sx * w.side + g.x * w.back) * e, (sz * w.side + g.z * w.back) * e, facing);
  const m = w.step * e; root.position.x += (w.side > w.back ? sx : g.x) * m; root.position.z += (w.side > w.back ? sz : g.z) * m;
  return true;
}

/** `most`: how far round the chest and head go (rad); `ease`: how fast (a second); each bone's share. */
const TWIST = { most: 1.35, ease: 18, share: { spine: 0.38, chest: 0.37, head: 0.25 } } as const;
const UP = new THREE.Vector3(0, 1, 0), q = new THREE.Quaternion(), r = new THREE.Quaternion(), way = new THREE.Quaternion();
/** The chest turned to a target the legs aren't running at. `before` its mixer's update, and `after` it. */
export class Twist {
  yaw = 0; private on = false; private bones: { o: THREE.Object3D; held: THREE.Quaternion; share: number }[]; private chain: THREE.Object3D[] = [];
  constructor(readonly fig: Figure) {
    this.bones = Object.entries(TWIST.share).flatMap(([n, share]) => { const o = fig.body.getObjectByName(n); return o ? [{ o, held: new THREE.Quaternion(), share }] : []; });
    for (let o: THREE.Object3D | null = this.bones.at(-1)?.o ?? null; o && o !== fig.body; o = o.parent) this.chain.unshift(o);
  }
  before() { if (this.on) for (const b of this.bones) b.o.quaternion.copy(b.held); this.on = false; }
  /** `to`: how far round the target is from the way they face (rad), null for none. */
  after(to: number | null, dt: number) {
    let want = 0;
    if (to !== null) { want = Math.atan2(Math.sin(to), Math.cos(to)); if (Math.abs(want) > 2.5 && want * this.yaw < 0) want = -want; want = Math.max(-TWIST.most, Math.min(TWIST.most, want)); } // (right behind: over the shoulder already looked over)
    this.yaw += (want - this.yaw) * (1 - Math.exp(-dt * TWIST.ease));
    if (Math.abs(this.yaw) < 0.005) return;
    this.on = true; way.identity();
    for (const o of this.chain) {
      const b = this.bones.find(x => x.o === o);
      if (b) { b.held.copy(o.quaternion); r.setFromAxisAngle(UP, this.yaw * b.share); q.copy(way).invert().multiply(r).multiply(way); o.quaternion.premultiply(q); }
      way.multiply(o.quaternion);
    }
  }
}
