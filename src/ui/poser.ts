// A body posed by hand, laid over whatever clip it's in: bones turned and moved in its own space (x its left, y up, z the way it faces), hands and feet
// put where they're wanted, and its skin found (its flank, its belly, its crown) so a scratching hand lands on it whatever its shape. What does the posing is habits.ts.
import * as THREE from 'three';
import type { Figure } from './models';

type Side = 0 | 1; // (its left, its right)
/** An arm or a leg: its two long bones and its end; `loose`: an end that hangs from no leg (Quaternius's beasts'), carried along by hand. */
export interface Limb { a: THREE.Object3D; b: THREE.Object3D; c: THREE.Object3D; loose: boolean; len: number }
/** What's found out once for each model: where its skin is, in the space of the bone it goes with. */
interface Shape { trunk: { p: THREE.Vector3; bone: number }[]; head: THREE.Vector3[]; hand: number; armed: [boolean, boolean]; low: number; foot: number }
const shapes = new Map<string, Shape>();

const m = new THREE.Matrix4(), inv = new THREE.Matrix4(), q = new THREE.Quaternion(), r = new THREE.Quaternion(), s = new THREE.Vector3(), e = new THREE.Euler();
const v = () => new THREE.Vector3();
/** Those whose own forearms are as broad as a shield, or whose claws are as long as a blade. */
const THICK = /gorilla|silverback|bogbeast|geist|yeti/;
const LIMBS = {
  arms: [['upperarm', 'lowerarm', 'hand'], ['upperarm', 'forearm', 'hand'], ['FrontUpperLeg', 'FrontLowerLeg', 'FF'], ['FrontUpLeg', 'FrontLowLeg', 'FrontFoot']],
  fore: [['FrontLeg2', 'FrontLeg3', 'FrontFoot']], // (a spider's front pair)
  legs: [['upperleg', 'lowerleg', 'foot'], ['thigh', 'shin', 'foot'], ['BackUpperLeg', 'BackLowerLeg', 'FFB'], ['BackUpLeg', 'BackLowLeg', 'BackFoot']],
} as const;

export class Poser {
  private bones = new Map<string, THREE.Object3D>();
  private held = new Map<THREE.Object3D, { q: THREE.Quaternion; p: THREE.Vector3 }>();
  private loose: { foot: THREE.Object3D; by: THREE.Object3D; rel: THREE.Matrix4 }[] = [];
  /** How tall it is, in its own space. */
  readonly T: number;
  /** `man`: on the players' rig; `beast`: four-footed, on Quaternius's. */
  readonly man: boolean; readonly beast: boolean;
  readonly arms: Limb[]; readonly legs: Limb[]; readonly fore: Limb[]; readonly necks: THREE.Object3D[]; readonly tail: THREE.Object3D[];
  readonly head?: THREE.Object3D; readonly trunk?: THREE.Object3D; readonly shape: Shape;

  constructor(readonly f: Figure) {
    f.body.traverse(o => { if ((o as THREE.Bone).isBone && !this.bones.has(o.name)) this.bones.set(o.name, o); });
    this.T = f.tall / f.body.scale.y;
    this.man = !!this.bone('spine') && !!this.bone('upperarm.l') && !!this.bone('upperleg.l'); this.beast = !!this.bone('FFB.L') && !!this.bone('Torso');
    this.head = this.bone('head') ?? this.bone('Head'); this.trunk = this.bone('hips') ?? this.bone('Body');
    const all = [...this.bones.values()]; this.necks = all.filter(o => /^neck/i.test(o.name)); this.tail = all.filter(o => /^tail/i.test(o.name));
    this.fresh();
    const pair = (sets: readonly (readonly [string, string, string])[]) => { for (const n of sets) { const l = ['L', 'R'].map(k => this.limb(n, k)); if (l[0] && l[1]) return l as Limb[]; } return []; };
    this.arms = pair(LIMBS.arms); this.legs = pair(LIMBS.legs); this.fore = pair(LIMBS.fore);
    this.shape = shapes.get(f.key) ?? this.measure(); shapes.set(f.key, this.shape);
  }
  bone(name: string) { return this.bones.get(name) ?? this.bones.get(name.replace('.', '')); } // (three.js drops a dot from a bone's name)
  private limb([a, b, c]: readonly [string, string, string], k: string): Limb | null {
    const at = (n: string) => this.bone(`${n}.${k}`) ?? this.bone(`${n}.${k.toLowerCase()}`), A = at(a), B = at(b), C = at(c) ?? at(`${c}2`); if (!A || !B || !C) return null;
    let up: THREE.Object3D | null = C; while (up && up !== B) up = up.parent;
    return { a: A, b: B, c: C, loose: !up, len: this.at(A).distanceTo(this.at(B)) + this.at(B).distanceTo(this.at(C)) };
  }

  /** Its bones' places worked out afresh, all or from `o` down. */
  private fresh(o: THREE.Object3D = this.f.root) { if (o === this.f.root) { o.updateMatrixWorld(true); inv.copy(this.f.body.matrixWorld).invert(); } else o.updateMatrixWorld(true); }
  /** Where a bone is, or a point in its space, in the body's own. */
  at(o: THREE.Object3D, p?: THREE.Vector3) { return (p ? p.clone().applyMatrix4(o.matrixWorld) : v().setFromMatrixPosition(o.matrixWorld)).applyMatrix4(inv); }
  private turnOf(o: THREE.Object3D | null, to: THREE.Quaternion) { if (!o) return to.identity(); m.multiplyMatrices(inv, o.matrixWorld).decompose(s, to, s); return to; }

  /** Its skin: a couple of thousand points of it as it stands, sorted by the bones they go with. */
  private measure(): Shape {
    const out: Shape = { trunk: [], head: [], hand: 0, armed: [false, false], low: 0, foot: 0 }, under = (top?: THREE.Object3D | null) => { const l = new Set<THREE.Object3D>(); top?.traverse(o => l.add(o)); return l; };
    const limbs = new Set<THREE.Object3D>(), skull = under(this.head), hands = this.arms.map(a => under(a.c)), J = new THREE.Vector4(), W = new THREE.Vector4();
    for (const o of this.bones.values()) if (/arm|leg|wing|hand|foot|toe|finger|thigh|shin|tail|^FF|^IK|shoulder|claw/i.test(o.name) && o.name !== 'Shoulders') limbs.add(o);
    const strapped = [0, 0], sizes: number[] = [], lows: number[] = [], soles: number[] = [];
    this.f.body.traverse(o => {
      const k = o as THREE.SkinnedMesh; if (!k.isSkinnedMesh || !k.visible || o.userData.outline) return;
      const n = k.geometry.attributes.position.count, step = Math.max(1, Math.floor(n / 1500));
      for (let i = 0; i < n; i += step) {
        J.fromBufferAttribute(k.geometry.attributes.skinIndex as THREE.BufferAttribute, i); W.fromBufferAttribute(k.geometry.attributes.skinWeight as THREE.BufferAttribute, i);
        let c = 0; for (let j = 1; j < 4; j++) if (W.getComponent(j) > W.getComponent(c)) c = j;
        const bone = k.skeleton.bones[J.getComponent(c)], p = this.at(k, k.getVertexPosition(i, v())), hand = hands.findIndex(h => h.has(bone)); if (!bone) continue;
        if (hand >= 0 && this.man) { const far = p.distanceTo(this.at(this.arms[hand].c)); if (/slot/.test(bone.name) || far > this.T * 0.3 && !THICK.test(this.f.key)) out.armed[hand] = true; else sizes.push(far); }
        else if (this.man && !THICK.test(this.f.key) && /lowerarm|wrist/.test(bone.name)) { // (a shield, strapped to the forearm)
          const i = this.arms[0].b === bone || this.arms[0].b === bone.parent ? 0 : 1, a = this.at(this.arms[i].b), c = this.at(this.arms[i].c); if (new THREE.Line3(a, c).closestPointToPoint(p, true, v()).distanceTo(p) > this.T * 0.17 && ++strapped[i] > 12) out.armed[i] = true;
        }
        else if (skull.has(bone)) out.head.push(bone.worldToLocal(k.localToWorld(k.getVertexPosition(i, v()))));
        else if (!limbs.has(bone)) { out.trunk.push({ p: bone.worldToLocal(k.localToWorld(k.getVertexPosition(i, v()))), bone: k.skeleton.bones.indexOf(bone) }); lows.push(p.y); }
        else if (/foot|toe|^FF/i.test(bone.name)) soles.push(p.y);
      }
    });
    // (What's hung on a hand, not skinned to it, is held too.)
    this.arms.forEach((a, i) => { if (this.man) a.c.traverse(o => { if ((o as THREE.Mesh).isMesh && o.visible && !o.userData.outline) out.armed[i] = true; }); });
    lows.sort((a, b) => a - b); sizes.sort((a, b) => a - b); out.low = lows[Math.floor(lows.length * 0.04)] ?? 0; out.hand = sizes[Math.floor(sizes.length * 0.6)] ?? this.T * 0.04;
    out.foot = soles.length ? Math.min(...soles) : 0;
    this.skeleton = this.bonesOf(); return out;
  }
  private skeleton?: THREE.Bone[];
  private bonesOf() { let k: THREE.Bone[] = []; this.f.body.traverse(o => { const x = o as THREE.SkinnedMesh; if (x.isSkinnedMesh && x.skeleton.bones.length > k.length) k = x.skeleton.bones; }); return k; }

  /** The point of its trunk's skin furthest out `round` it (rad from the way it faces, towards its left), `high` of the way from its hips to its neck, a hand's thickness off it. */
  skin(round: number, high: number, off = 1): THREE.Vector3 {
    const bones = this.skeleton ??= this.bonesOf(), lo = this.at(this.trunk!), hi = this.head ? this.at(this.head) : lo.clone().setY(this.T), c = lo.clone().lerp(hi, high), dx = Math.sin(round), dz = Math.cos(round);
    let far = this.T * 0.06; for (const t of this.shape.trunk) { const o = bones[t.bone]; if (!o) continue; const p = this.at(o, t.p); if (Math.abs(p.y - c.y) > this.T * 0.07) continue; const x = p.x - c.x, z = p.z - c.z, d = x * dx + z * dz; if (d > far && Math.abs(x * dz - z * dx) < this.T * 0.07) far = d; }
    far += this.shape.hand * 0.75 * off; return c.set(c.x + dx * far, c.y, c.z + dz * far);
  }
  /** The same of its head, `high` of the way up it. */
  crown(round: number, high: number, off = 1): THREE.Vector3 {
    const pts = this.shape.head.map(p => this.at(this.head!, p)), c = this.at(this.head!); let lo = 9e9, hi = -9e9; for (const p of pts) { lo = Math.min(lo, p.y); hi = Math.max(hi, p.y); }
    if (!pts.length) return c; const y = lo + (hi - lo) * high, dx = Math.sin(round), dz = Math.cos(round), ds: number[] = [];
    for (const p of pts) if (Math.abs(p.y - y) < (hi - lo) * 0.16) { const x = p.x - c.x, z = p.z - c.z; if (Math.abs(x * dz - z * dx) < this.T * 0.07) ds.push(x * dx + z * dz); }
    ds.sort((a, b) => a - b); const far = (ds[Math.floor(ds.length * 0.85)] ?? this.T * 0.08) + this.shape.hand * 0.7 * off; return c.set(c.x + dx * far, y, c.z + dz * far); // (not the tip of a horn or an ear)
  }

  /** How low its head hangs, jaw and tusks and all. */
  chin() { const l = this.shape.head, step = Math.max(1, Math.floor(l.length / 160)); let y = 9e9; for (let i = 0; i < l.length; i += step) y = Math.min(y, this.at(this.head!, l[i]).y); return y; }

  /** Begin on this frame's pose, as its clip has just left it. */
  begin() {
    this.fresh(); this.held.clear(); this.loose.length = 0;
    for (const l of [...this.arms, ...this.legs, ...this.fore]) if (l.loose) this.loose.push({ foot: l.c, by: l.b, rel: new THREE.Matrix4().copy(l.b.matrixWorld).invert().multiply(l.c.matrixWorld) });
  }
  /** Done: the feet that hang from nothing put on the ends of their legs. */
  end() {
    for (const { foot, by, rel } of this.loose) { this.keep(foot); m.copy(foot.parent!.matrixWorld).invert().multiply(by.matrixWorld).multiply(rel).decompose(foot.position, foot.quaternion, s); foot.updateMatrixWorld(true); }
  }
  /** Everything back as the clip had it, before the clip moves on. */
  undo() { for (const [o, h] of this.held) { o.quaternion.copy(h.q); o.position.copy(h.p); } this.held.clear(); }
  private keep(o: THREE.Object3D) { if (!this.held.has(o)) this.held.set(o, { q: o.quaternion.clone(), p: o.position.clone() }); }

  /** Turn a bone, and all that hangs from it: `x` its front down, `y` to its left, `z` over to its right (rad). */
  turn(o: THREE.Object3D | undefined, x: number, y = 0, z = 0) { if (o && (x || y || z)) this.spin(o, q.setFromEuler(e.set(x, y, z, 'YXZ'))); }
  private spin(o: THREE.Object3D, by: THREE.Quaternion) { this.keep(o); const by2 = by.clone(), p = this.turnOf(o.parent, r).clone(); o.quaternion.premultiply(p).premultiply(by2).premultiply(p.invert()); this.fresh(o); }
  /** A turn shared along several (a neck, a tail, a back). */
  bend(l: THREE.Object3D[], x: number, y = 0, z = 0) { for (const o of l) this.turn(o, x / l.length, y / l.length, z / l.length); }
  /** Move a bone and all that hangs from it. */
  shift(o: THREE.Object3D | undefined, by: THREE.Vector3) { if (!o) return; this.keep(o); const to = this.at(o).add(by).applyMatrix4(this.f.body.matrixWorld); o.parent!.worldToLocal(to); o.position.copy(to); this.fresh(o); }
  /** Where a limb's end is now (a loose one: where its leg would have it). */
  tip(l: Limb) { const k = l.loose && this.loose.find(x => x.foot === l.c); return k ? this.at(l.b, v().setFromMatrixPosition(k.rel)) : this.at(l.c); }
  /** Put a limb's end at `to`, its middle joint bending towards `pole`; as near as it reaches. `flat`: the end keeps the turn it had. */
  reach(l: Limb, to: THREE.Vector3, pole: THREE.Vector3, flat = false) {
    const a = this.at(l.a), b = this.at(l.b), c = this.tip(l), n = l.c, was = flat && !l.loose ? this.turnOf(n, new THREE.Quaternion()) : null;
    const A = a.distanceTo(b), B = b.distanceTo(c), way = to.clone().sub(a), d = Math.min((A + B) * 0.995, Math.max(Math.abs(A - B) * 1.02 + 1e-4, way.length())); way.normalize();
    const out = pole.clone().addScaledVector(way, -pole.dot(way)); if (out.lengthSq() < 1e-6) return; out.normalize();
    const x = (A * A - B * B + d * d) / (2 * d), y = Math.sqrt(Math.max(0, A * A - x * x)), mid = a.clone().addScaledVector(way, x).addScaledVector(out, y), end = a.clone().addScaledVector(way, d);
    this.spin(l.a, q.setFromUnitVectors(b.sub(a).normalize(), mid.clone().sub(a).normalize()));
    const b2 = this.at(l.b), c2 = this.tip(l); this.spin(l.b, q.setFromUnitVectors(c2.sub(b2).normalize(), end.sub(b2).normalize()));
    if (was) this.spin(n, q.copy(was).multiply(this.turnOf(n, r).invert()));
  }
  /** Which way a limb's middle joint bends now. */
  knee(l: Limb) { const a = this.at(l.a), c = this.tip(l).sub(a).normalize(), b = this.at(l.b).sub(a); return b.addScaledVector(c, -b.dot(c)); }
  /** A hand (or foot) taken `w` of the way from where its clip has it to `to`, swinging out round the body between. */
  hand(k: Side, to: THREE.Vector3, w: number, pole?: THREE.Vector3) {
    const l = this.arms[k]; if (!l) return; const from = this.tip(l), way = from.clone().lerp(to, w), out = Math.sin(Math.PI * w) * this.T * 0.07; way.x += k ? -out : out; way.z += out * 0.6;
    const bent = this.knee(l).normalize(), want = pole ?? v().set(k ? -1 : 1, -0.5, -0.5); this.reach(l, way, bent.lerp(want.normalize(), Math.min(1, w * 1.4)));
  }
}
