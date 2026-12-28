// Beasts that behave like beasts while they're left alone (Steve, 2026-12-27: "Do all 7"): those that graze put their heads down to the grass and look
// about between mouthfuls, those that hunt sniff along the ground, and all of them lift their heads and watch you as you come near. Laid over whatever
// clip they're standing in, on the neck's bones alone, so it needs no clips of its own.
import * as THREE from 'three';
import type { Figure } from './models';

const list = (s: string) => new Set<string>(s.split(' '));
const GRAZERS = list('rhinocalf mammothcalf tuskcalf stag kodo zhevra talbuk ram clefthoof elekk mammoth giraffe shoveltusk boar helboar havenhorse bull rhino thunderlizard parasaurolophus triceratops stegosaurus apatosaurus strider marshstrider turtle');
const SNIFFERS = list('wolf worg bear bearcub warbear plaguebear hyena lion lioness lynx tiger panther fox plaguehound felhound corehound warhound raptor velociraptor warpstalker');

/** `near`: how close you are when they look up (m), `far`: and when they go back to it; `down`, `up`: how long they keep their heads down and up (s); `ease`: how fast the head goes
 *  (a second); `turn`: how far round it looks (rad); `lift`: how far up (rad); `sniff`: how much of the way down a hunter's nose goes; `off`: past this far from you nobody sees (m). */
const GRAZE = { near: 11, far: 13, down: [6, 11], up: [2.5, 5], ease: 3.2, turn: 0.95, lift: 0.14, sniff: 0.78, off: 40 } as const;

/** A beast's neck: every bone from its root down to its head, which of them bend, and how far they bend to bring its mouth to the ground (rad). */
interface Neck { chain: THREE.Object3D[]; bend: number[]; deep: number; held: THREE.Quaternion[]; on: boolean }
/** Where its head's going: how far down (0 to 1), round and up, and its clock. */
export interface Grazing { neck: Neck; hunts: boolean; pitch: number; yaw: number; t: number; until: number; down: boolean; n: number; wary: boolean; calm: boolean }

const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0), q = new THREE.Quaternion(), r = new THREE.Quaternion(), up = new THREE.Quaternion(), v = new THREE.Vector3();
/** However near the ground its mouth is, it nods this far (rad), and however far, no further than this: a neck folds only so much. */
const NOD = { least: 0.22, most: 1.6 } as const;
const depths = new Map<string, number>();

function neckOf(f: Figure): Neck | null {
  const heads: THREE.Object3D[] = []; f.body.traverse(o => { if (/^head$/i.test(o.name) && (o as THREE.Bone).isBone) heads.push(o); });
  const head = heads[0]; if (!head) return null;
  const chain: THREE.Object3D[] = []; for (let o: THREE.Object3D | null = head; o && o !== f.root; o = o.parent) chain.unshift(o);
  const bend = chain.flatMap((o, i) => /^neck/i.test(o.name) || o === head ? [i] : []); if (bend.length < 2) return null;
  const neck: Neck = { chain, bend, deep: 0, held: bend.map(() => new THREE.Quaternion()), on: false };
  let deep = depths.get(f.key); if (deep === undefined) depths.set(f.key, deep = depthOf(f, neck)); neck.deep = deep;
  return neck;
}
/** How far its neck must bend for its mouth to reach the ground, tried once for each kind on the first of them. */
function depthOf(f: Figure, neck: Neck): number {
  const head = neck.chain[neck.chain.length - 1], pts: THREE.Vector3[] = [], floor = new THREE.Vector3();
  f.root.updateMatrixWorld(true); const inv = head.matrixWorld.clone().invert();
  f.body.traverse(o => {
    const m = o as THREE.SkinnedMesh; if (!m.isSkinnedMesh || !m.visible || o.userData.outline) return;
    const at = m.skeleton.bones.indexOf(head as THREE.Bone), J = m.geometry.attributes.skinIndex, W = m.geometry.attributes.skinWeight; if (at < 0) return;
    for (let i = 0; i < J.count; i += 3) { let w = 0; for (let k = 0; k < 4; k++) if (J.getComponent(i, k) === at) w += W.getComponent(i, k); if (w > 0.6) pts.push(m.localToWorld(m.getVertexPosition(i, new THREE.Vector3())).applyMatrix4(inv)); }
  });
  if (!pts.length) return NOD.least;
  floor.setFromMatrixPosition(f.root.matrixWorld); const tall = f.tall;
  const low = (deep: number) => { keep(neck); lay(neck, deep, 0); head.updateWorldMatrix(true, false); let y = 9e9; for (const p of pts) y = Math.min(y, v.copy(p).applyMatrix4(head.matrixWorld).y); letBe(neck); return y - floor.y; };
  let a = 0; const want = tall * 0.045; for (let d = 0.12; d < NOD.most; d += 0.12) { if (low(d) < want) break; a = d; }
  head.updateWorldMatrix(true, false);
  return Math.max(NOD.least, a);
}
const keep = (n: Neck) => n.bend.forEach((i, k) => n.held[k].copy(n.chain[i].quaternion));
/** Put its neck back as its clip had it, before the clip moves on (three.js leaves a bone alone that its clip hasn't changed). */
const letBe = (n: Neck) => n.bend.forEach((i, k) => n.chain[i].quaternion.copy(n.held[k]));
/** Bend its neck `pitch` down and `yaw` round, shared between its bones, the head taking half a share of the first and a whole one of the second. */
function lay(n: Neck, pitch: number, yaw: number) {
  const each = pitch / (n.bend.length - 0.5), round = yaw / n.bend.length; up.identity();
  for (let i = 0, k = 0; i < n.chain.length; i++) {
    const o = n.chain[i];
    if (n.bend[k] === i) { r.setFromAxisAngle(Y, round).multiply(q.setFromAxisAngle(X, k === n.bend.length - 1 ? each / 2 : each)); q.copy(up).invert().multiply(r).multiply(up); o.quaternion.premultiply(q); k++; }
    up.multiply(o.quaternion);
  }
}

export const grazes = (type: string) => GRAZERS.has(type) || SNIFFERS.has(type);
export function grazing(f: Figure, type: string, id: number): Grazing | null {
  const neck = neckOf(f); return neck && { neck, hunts: SNIFFERS.has(type), pitch: 0, yaw: 0, t: (id * 7.3) % 5, until: 5, down: false, n: id, wary: false, calm: false };
}
const some = (n: number) => { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); };

/** Before its clip is stepped on. */
export function ungraze(g: Grazing) { if (g.neck.on) { letBe(g.neck); g.neck.on = false; } }
/** After it: `calm`, standing about with nobody to fight; `you`, which way you are from it, against the way it faces (rad), and how far (m). */
export function graze(g: Grazing, dt: number, calm: boolean, away: number, you: number) {
  if (calm && !g.calm && g.pitch < 0.3) { g.down = !g.hunts || some(g.n) < 0.6; g.t = 0; g.until = GRAZE.down[0] * (g.hunts ? 0.6 : 1); } // (as it stops walking, its head goes down)
  g.calm = calm;
  g.wary = calm && away < (g.wary ? GRAZE.far : GRAZE.near); g.t += dt;
  if (g.t > g.until) { g.t = 0; g.down = !g.down; g.n++; const [a, b] = g.down !== g.hunts ? GRAZE.down : GRAZE.up; g.until = a + (b - a) * some(g.n); } // (a hunter looks about for longer than it sniffs)
  let pitch = 0, yaw = 0;
  if (g.wary) { pitch = -GRAZE.lift; yaw = Math.max(-GRAZE.turn, Math.min(GRAZE.turn, you)); }
  else if (calm && away < GRAZE.off) {
    if (g.down) { pitch = g.neck.deep * (g.hunts ? GRAZE.sniff : 1) + 0.045 * Math.sin(g.t * (g.hunts ? 9 : 6.5)) * (g.hunts ? 0.6 : 1); yaw = (g.hunts ? 0.42 : 0.2) * Math.sin(g.t * (g.hunts ? 1.1 : 0.5) + g.n); }
    else yaw = 0.5 * (some(g.n * 3 + Math.floor(g.t / 1.8)) - 0.5) * 2;
  }
  const k = 1 - Math.exp(-dt * (calm ? g.wary ? 7 : GRAZE.ease : 14)); g.pitch += (pitch - g.pitch) * k; g.yaw += (yaw - g.yaw) * k;
  if (Math.abs(g.pitch) < 0.004 && Math.abs(g.yaw) < 0.004) return;
  keep(g.neck); lay(g.neck, g.pitch, g.yaw); g.neck.on = true;
}
