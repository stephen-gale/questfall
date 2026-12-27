// Your weapons put away when you're not fighting, and drawn as a fight begins (Steve, 2026-12-27: "Do 1 to 5"), each where WoW has it: a two-hander down
// your back with its hilt over the shoulder, a staff or a polearm up it, a bow or a gun across it, a shield in the middle of it, and what's held in one hand at your hip.
// Nothing changes hands: what hangs on a hand bone stays there, and is only drawn at its rest, so dressing (gearLook.ts) needn't know. Only yours.
import * as THREE from 'three';
import { reach } from './ik';
import type { Figure } from './models';

/** `after`: how long after the last of a fight (s); `draw`, `away`: how long each takes (s); `rush`: how much quicker with a blow already on its way. */
export const SHEATH = { after: 5, draw: 0.3, away: 0.55, rush: 3 } as const;
type Rest = 'down' | 'up' | 'across' | 'shield' | 'hip';
const REST: Record<string, Rest> = { two: 'down', staff: 'up', spear: 'up', bow: 'across', crossbow: 'across', gun: 'across', shield: 'shield', one: 'hip' };
/** What hangs on a hand and what kind of thing it is (his own sword and shield, and her own wand, besides what `hold` hung there). */
const OWN: Record<string, string> = { '1H_Sword': 'one', Round_Shield: 'shield', '1H_Wand': 'one' };

interface Kept { p: THREE.Vector3; q: THREE.Quaternion; s: THREE.Vector3; rest: Rest; box: THREE.Box3; at: THREE.Matrix4 }
const m = new THREE.Matrix4(), n = new THREE.Matrix4(), hand = new THREE.Matrix4(), p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3(), v = new THREE.Vector3(), grip = new THREE.Vector3();
/** A bone as the body has it (the body's own stretch, which isn't even, left out). */
function within(o: THREE.Object3D, body: THREE.Object3D, out: THREE.Matrix4) { out.identity(); for (let b: THREE.Object3D | null = o; b && b !== body; b = b.parent) { b.updateMatrix(); out.premultiply(b.matrix); } return out; }

/** A thing's size in its own frame, its grip at 0. */
function measure(o: THREE.Object3D): THREE.Box3 {
  const box = new THREE.Box3(), at = new THREE.Matrix4();
  o.traverse(x => { const g = (x as THREE.Mesh).isMesh && !x.userData.outline ? (x as THREE.Mesh).geometry : null; if (!g) return; at.identity(); for (let b: THREE.Object3D | null = x; b && b !== o; b = b.parent) { b.updateMatrix(); at.premultiply(b.matrix); } const P = g.attributes.position; for (let i = 0; i < P.count; i++) box.expandByPoint(v.fromBufferAttribute(P, i).applyMatrix4(at)); });
  return box;
}
/** What there is to hang things on, in each bone's own frame: how far behind the chest's joint the back is, with its armour and the top of its cape, and how wide the hips. Found from what's worn, each time it's changed. */
interface Back { of: unknown; deep: number; wide: number }
function backOf(f: Figure): Back {
  const had = f.body.userData.back as Back | undefined, of = f.body.userData.wearing; if (had && had.of === of) return had;
  let deep = 0.2, wide = 0.2; const seen = new Set<THREE.BufferGeometry>();
  f.body.traverseVisible(o => {
    const k = o as THREE.SkinnedMesh; if (!k.isSkinnedMesh || o.userData.outline || seen.has(k.geometry)) return; seen.add(k.geometry);
    const P = k.geometry.attributes.position, J = k.geometry.attributes.skinIndex, W = k.geometry.attributes.skinWeight, at = (name: string) => k.skeleton.bones.findIndex(b => b.name === name), chest = at('chest'), hips = at('hips');
    for (const [bone, i] of [['chest', chest], ['hips', hips]] as const) {
      if (i < 0) continue; m.multiplyMatrices(k.skeleton.boneInverses[i], k.bindMatrix);
      for (let c = 0; c < P.count; c += 2) {
        let w = 0; for (let j = 0; j < 4; j++) if (J.getComponent(c, j) === i) w += W.getComponent(c, j); if (w < 0.6) continue;
        v.fromBufferAttribute(P, c).applyMatrix4(m);
        if (bone === 'hips') wide = Math.max(wide, Math.min(0.42, Math.abs(v.x))); else if (Math.abs(v.x) < 0.22 && v.y > -0.05 && v.y < 0.32) deep = Math.max(deep, Math.min(0.62, -v.z));
      }
    }
  });
  return f.body.userData.back = { of, deep, wide };
}
const X = new THREE.Vector3(), Y = new THREE.Vector3(), Z = new THREE.Vector3(), ax = [new THREE.Vector3(1, 0, 0), new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, 0, 1)];
/** How far off the ground the lowest end of anything is kept (the body's own measure). */
const CLEAR = 0.22;
/** Where it rests: which bone, and its place in that bone's frame. (`high`: how far that bone is off the ground. Laid by its own shape: its longest way along, its thinnest way out from the body.) */
function restAt(k: Kept, b: Back, left: boolean, high: number): void {
  const size = k.box.getSize(p.clone()), dims = [size.x, size.y, size.z].map((d, i) => [d * k.s.getComponent(i), i] as const).sort((a, c) => a[0] - c[0]), thin = dims[0][1], long = k.rest === 'shield' ? 1 : dims[2][1], mid = k.box.getCenter(grip.clone()), end = long === 1 || mid.getComponent(long) >= 0 ? 1 : -1; // (a blade or a head is up its Y)
  const len = dims[2][0], beyond = Math.max(0.1, (end > 0 ? k.box.max : k.box.min).getComponent(long) * end * k.s.getComponent(long)); // (all of it, and what's past the grip)
  const half = dims[0][0] / 2;
  // (Which way its far end points, which way its flat faces, and where its middle is.)
  if (k.rest === 'hip') { const o = left ? 1 : -1; const y = Math.min(0.84, Math.max(0.3, (high - CLEAR + 0.1) / beyond)); Y.set(o * 0.06, -y, -Math.sqrt(1 - y * y)).normalize(); Z.set(o, 0, 0); } // (`left`: the side it hangs)
  else if (k.rest === 'shield') { Y.set(0, 1, 0); Z.set(0, 0, -1); }
  else { const o = k.rest === 'down' || left ? 1 : -1, y = Math.min(k.rest === 'down' ? 0.78 : 0.9, Math.max(0.6, (high + 0.1 - CLEAR) / (len / 2))); Y.set(o * (k.rest === 'down' ? 1 : -1) * Math.sqrt(1 - y * y), k.rest === 'down' ? -y : y, 0); Z.set(0, 0, -1); } // (the longer it is, the flatter it lies)
  Z.addScaledVector(Y, -Z.dot(Y)).normalize(); X.crossVectors(Y, Z);
  const from = new THREE.Matrix4(), to = new THREE.Matrix4().makeBasis(X, Y, Z), l = ax[long].clone().multiplyScalar(k.rest === 'shield' ? 1 : end), t = ax[thin].clone(), out = k.rest === 'shield' && k.box.max.getComponent(thin) < -k.box.min.getComponent(thin) ? -1 : 1; t.multiplyScalar(out);
  from.makeBasis(new THREE.Vector3().crossVectors(l, t), l, t).transpose();
  k.at.copy(to.multiply(from)); const turned = mid.multiply(k.s).applyMatrix4(k.at);
  if (k.rest === 'hip') { const o = left ? 1 : -1; v.set(o * (b.wide + half + 0.03), 0.02, 0.08).addScaledVector(Y, beyond - len / 2); } // (its grip by the belt)
  else v.set(0, k.rest === 'shield' ? 0.08 : Math.max(0.08, Math.min(0.18, CLEAR - high + len / 2 * Math.abs(Y.y))), -(b.deep + half + 0.02));
  k.at.setPosition(v.sub(turned)); k.at.scale(k.s);
}

/** Your weapons, put away or out. */
export class Sheath {
  /** How far out they are: 0 at rest, 1 in hand. */
  out = 1; private since = 0; private last: unknown = null;
  private readonly arms: { slot: THREE.Object3D; hand: THREE.Object3D; lower: THREE.Object3D; upper: THREE.Object3D; left: boolean }[] = [];
  private readonly chest: THREE.Object3D | undefined; private readonly hips: THREE.Object3D | undefined;
  constructor(readonly fig: Figure) {
    const b = (name: string) => fig.body.getObjectByName(name);
    for (const e of ['r', 'l'] as const) { const slot = b(`handslot${e}`), h = b(`hand${e}`), lower = b(`lowerarm${e}`), upper = b(`upperarm${e}`); if (slot && h && lower && upper) this.arms.push({ slot, hand: h, lower, upper, left: e === 'l' }); }
    this.chest = b('chest'); this.hips = b('hips');
  }
  /** Out, for all that's done with them to be done as ever. */
  get drawn() { return this.out > 0.98; }
  private kept(o: THREE.Object3D): Kept | null {
    if (o.userData.kept !== undefined) return o.userData.kept as Kept | null;
    const rest = REST[OWN[o.name] ?? (o.userData.sort as string | undefined) ?? ''];
    if (rest && !o.children.length && !(o as THREE.Mesh).isMesh) return null; // (not in yet)
    return o.userData.kept = rest ? { p: o.position.clone(), q: o.quaternion.clone(), s: o.scale.clone(), rest, box: measure(o), at: new THREE.Matrix4() } : null;
  }
  /** Once a frame, after the body's been posed. `fights`: in a fight; `busy`: a blow or a spell under way, whose arms are its own. */
  step(fights: boolean, busy: boolean, dt: number) {
    this.since = fights || busy ? 0 : this.since + dt;
    const want = this.since < SHEATH.after ? 1 : 0;
    this.out = want ? Math.min(1, this.out + dt / SHEATH.draw * (busy ? SHEATH.rush : 1)) : Math.max(0, this.out - dt / SHEATH.away);
    const f = this.fig; if (!this.chest || !this.hips) return;
    const back = this.out < 1 ? backOf(f) : null, fresh = back !== this.last; this.last = back;
    for (const a of this.arms) {
      let reached = false;
      for (const o of a.slot.children) {
        if (!o.visible) continue; const k = this.kept(o); if (!k) continue;
        if (!back) { if (o.userData.away) { o.position.copy(k.p); o.quaternion.copy(k.q); o.scale.copy(k.s); o.userData.away = false; } continue; }
        if (fresh || !o.userData.laid) { restAt(k, back, k.rest === 'hip' ? !a.left : a.left, within(k.rest === 'hip' ? this.hips : this.chest, f.body, n).elements[13]); o.userData.laid = true; } // (what the right hand draws hangs on the left)
        const bone = k.rest === 'hip' ? this.hips : this.chest;
        within(bone, f.body, n).multiply(k.at);
        // The hand goes to its grip and takes it: half the time there, half back with it.
        const u = this.out, go = Math.sin(Math.PI * u), held = Math.max(0, Math.min(1, u * 2 - 0.8)), h = held * held * (3 - 2 * held);
        if (!busy && !reached && go > 0.02 && k.rest !== 'shield') {
          reached = true; f.body.updateWorldMatrix(true, false); grip.setFromMatrixPosition(n).applyMatrix4(f.body.matrixWorld);
          a.hand.getWorldPosition(p); p.lerp(grip, go); reach(a.upper, a.lower, a.hand, p);
        }
        within(a.slot, f.body, hand); m.copy(hand).invert().multiply(n).decompose(p, q, s);
        o.position.lerpVectors(p, k.p, h); o.quaternion.slerpQuaternions(q, k.q, h); o.scale.lerpVectors(s, k.s, h); o.userData.away = true;
      }
    }
  }
}
