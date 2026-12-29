// Players wear no capes for now (Steve, 2026-12-29: "Remove capes from the game for now", "Any character except the player" may have one). Nothing is deleted: every cape is
// still in its set's file, and each chest is kept both ways. `CAPES.on` brings them back, blowing about as they did (cloak.ts); the bag's pictures of chests then want
// making again (scripts/item-icons.mjs).
import * as THREE from 'three';
import { bitsOf, type Bit } from './stirring';

export const CAPES: { on: boolean } = { on: false };

/** Someone who isn't the player, dressed as one (a rival, the Ebon Hold's folk), keeps his. */
export const keepCape = (f: { body: THREE.Object3D }) => { f.body.userData.caped = true; };
/** Whether what this figure wears has its cape. */
export const caped = (f: { body: THREE.Object3D }) => CAPES.on || !!f.body.userData.caped;

const tall = (b: Bit) => b.hi[1] - b.lo[1];
/** Drop these corners' triangles. What there was stays in `userData.whole`: a boss's piece is painted by how much each colour covers of all of it (repaint.ts), so without its cape's
 *  share its colours would change places. */
function cut(g: THREE.BufferGeometry, bits: Bit[]) {
  const gone = new Set(bits.flatMap(b => b.v)), at = g.index ? g.index.array : Uint32Array.from({ length: g.attributes.position.count }, (_, i) => i), keep: number[] = [];
  for (let i = 0; i < at.length; i += 3) if (!gone.has(at[i])) keep.push(at[i], at[i + 1], at[i + 2]);
  const was = new THREE.BufferGeometry(); for (const [k, a] of Object.entries(g.attributes)) was.setAttribute(k, a); was.setIndex(g.index ?? new THREE.BufferAttribute(at as Uint32Array, 1));
  g.userData.whole ??= () => was; g.setIndex(keep);
}
/** A mesh's separate pieces, each with how much of it hangs on the bones named. */
function piecesOf(m: THREE.SkinnedMesh, bones: RegExp) {
  const g = m.geometry, P = g.attributes.position, J = g.attributes.skinIndex, W = g.attributes.skinWeight, p = new Float32Array(P.count * 3), on = m.skeleton.bones.map(b => bones.test(b.name));
  for (let i = 0; i < p.length; i++) p[i] = P.getComponent((i / 3) | 0, i % 3);
  const held = (i: number) => { let w = 0; for (let k = 0; k < 4; k++) if (on[J.getComponent(i, k)]) w += W.getComponent(i, k); return w > 0.97; };
  const whole = bitsOf(p, g.index?.array ?? Uint32Array.from({ length: P.count }, (_, i) => i));
  return { p, whole, bits: whole.filter(b => b.v.every(held)) };
}
const skins = (o: THREE.Object3D) => { const out: THREE.SkinnedMesh[] = []; o.traverse(x => { if ((x as THREE.SkinnedMesh).isSkinnedMesh) out.push(x as THREE.SkinnedMesh); }); return out; };

/** The cape in a set's chest: the one sheet every set's is cut from (`own_cape`, scripts/blender), 56 corners, far taller than any plate and hanging behind. */
const sheetIn = (bits: Bit[]) => bits.find(b => b.n === 56 && tall(b) > 1.2 && b.lo[2] + b.hi[2] < 0);
/** What a set's chest without its cape is called, beside the one with it. */
export const BARE = '_bare';
/** As an armour set loads, put beside its chest one without its cape, and what's sewn on that, whatever it's made of. Returns whether it had one. */
export function uncapeSet(set: string, scene: THREE.Object3D): boolean {
  if (CAPES.on) return false;
  let own: THREE.Object3D | undefined; scene.traverse(o => { if (!own && /_chest$/.test(o.name)) own = o; }); if (!own) return false;
  const bare = own.clone(true); bare.name = own.name + BARE; own.parent!.add(bare);
  const chests = skins(bare).map(m => { m.geometry = m.geometry.clone(); m.geometry.userData = {}; return { m, ...piecesOf(m, /^chest$/) }; });
  const from = chests.find(c => sheetIn(c.bits)), cape = from && sheetIn(from.bits);
  if (/^(plate|knight|paladin|dreadknight)/.test(set)) for (const c of chests) for (const b of c.whole) if (tall(b) > 1 && b.lo[2] < -0.3 && b.hi[2] > 0.3) tuck(c.m.geometry, SUIT, b);
  if (!from || !cape) return false;
  const H = tall(cape), P = from.p;
  // (Sewn on it: wholly on the hanging part, and no further in than the cloth just there. What's between it and the back, a tasset or a belt's end, stays.)
  const clothAt = (y: number) => { let z = 0, near = 9; for (const i of cape.v) { const d = Math.abs(P[i * 3 + 1] - y); if (d < near - 1e-4 || (d < near + 1e-4 && P[i * 3 + 2] < z)) { near = Math.min(d, near); z = P[i * 3 + 2]; } } return z; };
  for (const c of chests) {
    const off = c.bits.filter(b => b === cape || (b.hi[1] < cape.hi[1] - 0.25 * H && b.lo[1] > cape.lo[1] - 0.05 * H && b.lo[2] > cape.lo[2] - 0.1 * H && (b.lo[2] + b.hi[2]) / 2 < clothAt((b.lo[1] + b.hi[1]) / 2) + 0.04 * H));
    if (off.length) cut(c.m.geometry, off);
  }
  return true;
}

/** The Knight's and the Mage's own bodies come through the small of the back, and the hem, of everything worn over them: every set was fitted with a cape to cover it. They're drawn
 *  in there: up to what share of the body's height, how much, and over how much of it that fades in. */
const TUCKED: Record<string, readonly [top: number, by: number, over: number]> = { Knight_Body: [0.82, 0.2, 0.08], Mage_Body: [0.34, 0.32, 0.12] };
/** The suit under a set's plates, a shell of the Knight's body, likewise. */
const SUIT = [0.76, 0.2, 0.08] as const;
function tuck(g: THREE.BufferGeometry, [top, by, over]: readonly [number, number, number], bit?: Bit) {
  g.computeBoundingBox(); const P = g.attributes.position, lo = bit?.lo[1] ?? g.boundingBox!.min.y, H = (bit?.hi[1] ?? g.boundingBox!.max.y) - lo;
  for (const i of bit?.v ?? Array.from({ length: P.count }, (_, i) => i)) { const u = (P.getY(i) - lo) / H; if (P.getZ(i) < 0 && u < top) P.setZ(i, P.getZ(i) * (1 - by * Math.min(1, (top - u) / over))); }
  P.needsUpdate = true;
}
/** Draw a hero's own body in, as it loads. */
export function tuckHero(scene: THREE.Object3D) {
  if (!CAPES.on) scene.traverse(o => { if (TUCKED[o.name] && (o as THREE.Mesh).isMesh) tuck((o as THREE.Mesh).geometry, TUCKED[o.name]); });
}
