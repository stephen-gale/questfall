// Two-bone IK for the knight's left arm, so he holds a two-handed weapon in both hands whatever the clip (the run and
// several others swing the left arm free). After the animation has posed him each frame, the left upper and lower
// arm are turned (the usual analytic two-bone solve) so the left hand reaches a point on the weapon's handle just
// below the right hand.
import * as THREE from 'three';

const v = () => new THREE.Vector3();
const A = v(), B = v(), C = v(), T = v(), ab = v(), ac = v(), at = v(), ba = v(), bc = v(), axis = v();
const q = new THREE.Quaternion(), wq = new THREE.Quaternion(), wqi = new THREE.Quaternion();

/** Turn `bone` by the world-space rotation `r` (keeping its parent where it is). */
function turnWorld(bone: THREE.Object3D, r: THREE.Quaternion) {
  bone.getWorldQuaternion(wq); wqi.copy(wq).invert();
  bone.quaternion.multiply(wqi.multiply(r).multiply(wq)); // local · (W⁻¹ R W)
  bone.updateMatrixWorld(true);
}
const angle = (a: THREE.Vector3, b: THREE.Vector3) => Math.acos(THREE.MathUtils.clamp(a.dot(b) / (a.length() * b.length() || 1), -1, 1));

/** Bring the hand at the end of upper → lower → hand to `target` (world). */
export function reach(upper: THREE.Object3D, lower: THREE.Object3D, hand: THREE.Object3D, target: THREE.Vector3) {
  upper.updateMatrixWorld(true);
  upper.getWorldPosition(A); lower.getWorldPosition(B); hand.getWorldPosition(C); T.copy(target);
  const lab = B.distanceTo(A), lcb = C.distanceTo(B), lat = THREE.MathUtils.clamp(T.distanceTo(A), 0.001, lab + lcb - 0.001);
  ab.subVectors(B, A); ac.subVectors(C, A); at.subVectors(T, A); ba.subVectors(A, B); bc.subVectors(C, B);
  const acab0 = angle(ac, ab), babc0 = angle(ba, bc);
  const acab1 = Math.acos(THREE.MathUtils.clamp((lcb * lcb - lab * lab - lat * lat) / (-2 * lab * lat), -1, 1));
  const babc1 = Math.acos(THREE.MathUtils.clamp((lat * lat - lab * lab - lcb * lcb) / (-2 * lab * lcb), -1, 1));
  axis.crossVectors(ac, ab).normalize();
  if (axis.lengthSq() > 0.5) {
    turnWorld(upper, q.setFromAxisAngle(axis, acab1 - acab0));
    turnWorld(lower, q.setFromAxisAngle(axis, babc1 - babc0));
  }
  upper.getWorldPosition(A); hand.getWorldPosition(C); ac.subVectors(C, A); at.subVectors(T, A);
  axis.crossVectors(ac, at).normalize();
  if (axis.lengthSq() > 0.5) turnWorld(upper, q.setFromAxisAngle(axis, angle(ac, at)));
}

/** Do something to a body's bones as it was made: the body stood at nought, unturned, and without its own stretch, which isn't even, so a bone's turn in the
 *  world can't be read true through it (an arm went astray by which way they faced). "World" is then the body's own space. */
export function unstretched(body: THREE.Object3D, act: () => void) {
  const { parent, matrixAutoUpdate } = body;
  body.parent = null; body.matrixAutoUpdate = false; body.matrix.identity(); body.updateWorldMatrix(false, true, true); // (told to: a matrix set by hand isn't noticed)
  try { act(); } finally { body.parent = parent; body.matrixAutoUpdate = matrixAutoUpdate; body.updateMatrix(); body.updateWorldMatrix(true, true, true); }
}

/** Two hands on one weapon. `least`, `most`: how far ahead of his right hand his left takes a haft, in forearms' lengths (between them, wherever the clip has it);
 *  `under`: how far up a sword's hilt; `near`: the closest they come, where his arm's too short for more; `ease`: how fast it takes hold and lets go (1/s). A sword is taken by its hilt: the right hand by the pommel, the left under the guard (`hold`, gearLook.ts). */
const GRIP = { least: 0.8, most: 2, under: 0.8, near: 0.45, ease: 14 } as const;
const HR = v(), HL = v(), P = v(), Y = v(), S = v(), turn = new THREE.Quaternion(), mine = v(), aim = v();

/** The left hand on a two-handed weapon, whatever the clip does with it. `before` the body's posed, `after` it is. */
export class Grip {
  private k = 0; private readonly held: THREE.Quaternion[] = []; private on = false;
  private readonly arm: THREE.Object3D[]; private readonly right: THREE.Object3D | undefined; private readonly slot: THREE.Object3D | undefined;
  constructor(private readonly body: THREE.Object3D) {
    const b = (name: string) => body.getObjectByName(name);
    this.arm = ['upperarml', 'lowerarml', 'handl'].map(b).filter(o => !!o); this.right = b('handslotr'); this.slot = b('handslotl');
  }
  /** The clip's own pose given back (a held one isn't written again by the mixer). */
  before() { if (this.on) this.arm.forEach((o, i) => o.quaternion.copy(this.held[i])); this.on = false; }
  /** As firmly held as another's already is (the same character made again). */
  as(o: Grip) { this.k = o.k; }
  /** `on`: whether both hands are wanted on it now. */
  after(on: boolean, dt: number) {
    const { right, slot, arm: [upper, lower, hand] } = this, w = right?.getObjectByName('wielded-two')?.children[0]; // (the thing itself, its grip at its own nought and its length up its Y)
    this.k += ((on && w ? 1 : 0) - this.k) * (1 - Math.exp(-dt * GRIP.ease));
    if (this.k < 0.01 || !w || !right || !slot || !hand) return;
    this.on = true; unstretched(this.body, () => this.take(upper, lower, hand, right, slot, w));
  }
  private take(upper: THREE.Object3D, lower: THREE.Object3D, hand: THREE.Object3D, right: THREE.Object3D, slot: THREE.Object3D, w: THREE.Object3D) {
    this.arm.forEach((o, i) => (this.held[i] ??= new THREE.Quaternion()).copy(o.quaternion));
    upper.updateWorldMatrix(true, true); w.updateWorldMatrix(true, false);
    right.getWorldPosition(HR); slot.getWorldPosition(HL); w.getWorldPosition(P); Y.set(0, 1, 0).transformDirection(w.matrixWorld);
    const fore = lower.getWorldPosition(A).distanceTo(hand.getWorldPosition(B)), from = HR.sub(P).dot(Y), hilt = w.parent!.userData.hilt as number | undefined;
    let to = from + (hilt !== undefined ? hilt * GRIP.under * right.getWorldScale(S).y : THREE.MathUtils.clamp(HL.clone().sub(P).dot(Y) - from, GRIP.least * fore, GRIP.most * fore));
    // (no further along it than his arm goes)
    upper.getWorldPosition(A); const long = 0.98 * (A.distanceTo(lower.getWorldPosition(B)) + B.distanceTo(slot.getWorldPosition(C))), foot = A.sub(P).dot(Y), wide = A.lengthSq() - foot * foot;
    if (wide < long * long) to = Math.max(from + GRIP.near * fore, Math.min(to, foot + Math.sqrt(long * long - wide)));
    P.addScaledVector(Y, to); HL.lerp(P, this.k);
    aim.copy(HL);
    for (let i = 0; i < 3; i++) { // (the fist turned to close round it, then brought to it, which turns it a little again; what it's short by is made up the next time)
      mine.set(0, 1, 0).transformDirection(slot.matrixWorld); if (mine.dot(Y) < 0) mine.negate();
      turn.setFromUnitVectors(mine, Y); q.identity().slerp(turn, this.k); turnWorld(hand, q.clone());
      reach(upper, lower, slot, aim);
      aim.add(HL).sub(slot.getWorldPosition(S));
    }
  }
}

/** How long into a cast the hand is out and held there, s (a channelled spell's stays so). */
export const HELD = 0.3;
/** The free hand put out at whom a spell's cast on (WoW's SpellCastDirected), laid over the clip: the arm all but straight ahead of the shoulder, its palm shown.
 *  `out`, `hold`, `back`: s till it's out, till it starts back, and till it's back; `far`: how much of the arm's length; `up`, `across`: how high and how far in front of the chest it's held; `palm`: how far the wrist's bent back (rad). */
const CAST = { out: 0.08, hold: 0.42, back: 0.68, far: 0.97, up: 0.04, across: 0.5, palm: 1.1 } as const;
export class CastHand {
  private k = 0;
  /** Whether it's held out now. */
  get out() { return this.k > 0.5; }
  private readonly held: THREE.Quaternion[] = []; private on = false; private readonly arm: THREE.Object3D[];
  constructor(private readonly body: THREE.Object3D) { this.arm = ['upperarml', 'lowerarml', 'handl'].map(n => body.getObjectByName(n)).filter(o => !!o); }
  before() { if (this.on) this.arm.forEach((o, i) => o.quaternion.copy(this.held[i])); this.on = false; }
  /** `t`: s into the cast (under 0: none; one let go of early sinks back all the same). */
  after(t: number, dt: number) {
    const [upper, lower, hand] = this.arm; if (!hand) return;
    const want = t < 0 ? 0 : THREE.MathUtils.smoothstep(t, -0.02, CAST.out) * (1 - THREE.MathUtils.smoothstep(t, CAST.hold, CAST.back)), k = this.k = Math.max(want, this.k - dt / (CAST.back - CAST.hold));
    if (k < 0.01) return;
    this.on = true; this.arm.forEach((o, i) => (this.held[i] ??= new THREE.Quaternion()).copy(o.quaternion));
    unstretched(this.body, () => {
      upper.updateWorldMatrix(true, true); upper.getWorldPosition(A);
      const long = A.distanceTo(lower.getWorldPosition(B)) + B.distanceTo(hand.getWorldPosition(C));
      P.set(CAST.across, CAST.up, 1).normalize().multiplyScalar(long * CAST.far).add(A); HL.copy(C).lerp(P, k); // (its own space: x its left, z the way it faces)
      reach(upper, lower, hand, HL); turnWorld(hand, turn.setFromAxisAngle(axis.set(1, 0, 0), -CAST.palm * k));
    });
  }
}
