// The moves every KayKit-rig figure shares (models/moves.glb, made by scripts/moves.mjs): a model's own GLB holds only a
// few clips, and most hold the same few, so whatever else it's to do comes from here, fitted to its own stance (a kobold's
// stoop, a furbolg's hunch) as it's first played. And how each kind of enemy covers the ground and lies on it (gaits.ts).
import * as THREE from 'three';
import { ENEMIES, type Clip, type EnemyType } from '../engine/tuning';
import { GAITS } from './gaits';
import { loadGltf, type Figure, type ModelKey } from './models';

/** Moves made of another's, left for right: the caster's free hand put out at her target, her wand or staff kept back in the other
 *  (WoW's SpellCastDirected; Steve 2026-12-31: "put their hand out to cast, not fire their wand"). */
export const MIRRORED: Record<string, string> = { Cast_Hand: 'Spellcast_Shoot' };
/** The rig is the same on both sides, so a turn is mirrored by swapping sides and turning the other way about y and z. (The legs stay as they were: she stands as she stood.) */
function mirrored(src: THREE.AnimationClip, name: string) {
  const legs = /^(root|hips|upperleg|lowerleg|foot|toes)/;
  return new THREE.AnimationClip(name, src.duration, src.tracks.map(t => {
    if (legs.test(t.name)) return t.clone();
    const v = Float32Array.from(t.values); for (let i = 0; i < v.length; i += 4) { v[i + 1] *= -1; v[i + 2] *= -1; }
    return new THREE.QuaternionKeyframeTrack(t.name.replace(/\.?([lr])(?=\.quaternion$)/, (s, k: string) => ARM.test(t.name) ? s.replace(k, k === 'l' ? 'r' : 'l') : s), Array.from(t.times), Array.from(v));
  }));
}
const ARM = /^(upperarm|lowerarm|wrist|hand|handslot)/;

let shared: Map<string, THREE.AnimationClip> | null = null, asked: Promise<void> | null = null;
export const loadMoves = () => asked ??= loadGltf('models/moves.glb').then(g => { shared = new Map(g.animations.map(a => [a.name, a])); for (const [name, of] of Object.entries(MIRRORED)) { const a = shared.get(of); if (a) shared.set(name, mirrored(a, name)); } }).catch(() => { asked = null; });

/** What fits the shared clips to a model: by bone, the turn from the shared stance to its own (`by`), and how far its hips
 *  stand from the shared ones. Null: not on the rig. (Its Hit_A is the shared one with its own stance put on top.) */
type Fit = { by: Map<string, THREE.Quaternion>; hips: THREE.Vector3; tall: number; legs: boolean };
const fits = new Map<ModelKey, Fit | null>(), made = new Map<string, THREE.AnimationClip>();
const first = (c: THREE.AnimationClip, track: string) => c.tracks.find(t => t.name === track)?.values;
function fitOf(f: Figure): Fit | null {
  let fit = fits.get(f.key);
  if (fit !== undefined) return fit;
  // (A townsman has no Hit_A: his Idle's the shared one in his own stance, as the rest's Hit_A is.)
  const by0 = f.actions.Hit_A ? 'Hit_A' : 'Idle', own = f.actions[by0]?.getClip(), ref = shared!.get(by0)!;
  fit = null;
  if (own && first(own, 'chest.quaternion')) {
    const by = new Map<string, THREE.Quaternion>(), hips = new THREE.Vector3(), tall = (f.body.userData.hips as number | undefined) ?? 1; // (longer legs than the shared ones': physique.ts)
    for (const t of ref.tracks) {
      const mine = first(own, t.name); if (!mine) continue;
      if (t.name === 'hips.position') { hips.fromArray(mine).addScaledVector(new THREE.Vector3().fromArray(t.values), -tall); continue; }
      by.set(t.name, new THREE.Quaternion().fromArray(mine).normalize().multiply(new THREE.Quaternion().fromArray(t.values).normalize().invert()));
    }
    // (A centaur's or a dragonspawn's hips are turned to carry a beast's body: only what's above them is a man's.)
    const turn = by.get('hips.quaternion');
    fit = { by, hips, tall, legs: !turn || turn.angleTo(new THREE.Quaternion()) < 0.5 };
  }
  fits.set(f.key, fit);
  return fit;
}
const LEGS = /^(root|hips|upperleg|lowerleg|foot|toes)/;

/** A figure's own clip of this name, or the shared one fitted to it. Null: it has no such move. */
export function moveOf(f: Figure, name: string): THREE.AnimationAction | null {
  if (f.actions[name]) return f.actions[name];
  const src = shared?.get(name);
  if (!src) return null;
  const id = `${f.key}|${name}`;
  let clip = made.get(id);
  if (!clip) {
    const fit = fitOf(f);
    if (!fit) return null;
    const tracks: THREE.KeyframeTrack[] = [], q = new THREE.Quaternion();
    for (const t of src.tracks) {
      if (!fit.legs && LEGS.test(t.name)) continue;
      if (t.name === 'hips.position') {
        const v = Float32Array.from(t.values);
        for (let i = 0; i < v.length; i += 3) { v[i] = v[i] * fit.tall + fit.hips.x; v[i + 1] = v[i + 1] * fit.tall + fit.hips.y; v[i + 2] = v[i + 2] * fit.tall + fit.hips.z; }
        tracks.push(new THREE.VectorKeyframeTrack(t.name, Array.from(t.times), Array.from(v)));
        continue;
      }
      const by = fit.by.get(t.name); if (!by) continue;
      const v = Float32Array.from(t.values);
      for (let i = 0; i < v.length; i += 4) q.fromArray(v, i).premultiply(by).toArray(v, i);
      tracks.push(new THREE.QuaternionKeyframeTrack(t.name, Array.from(t.times), Array.from(v)));
    }
    // (What the shared clip leaves out keeps to the figure's own stance: a beast's legs, a tail, a jaw.)
    const has = new Set(tracks.map(t => t.name)), stand = (f.actions.Idle ?? f.actions.Unarmed_Idle ?? f.actions['2H_Melee_Idle'] ?? f.actions.Hit_A).getClip();
    for (const t of stand.tracks) if (!has.has(t.name) && !/IK|control-/.test(t.name)) tracks.push(t);
    made.set(id, clip = new THREE.AnimationClip(name, src.duration, tracks));
  }
  return f.actions[name] = f.mixer.clipAction(clip);
}

/** When each clip's blow lands, in its own time (`impact`: the blade's down, the bolt's off the hand), and where it's
 *  worth playing from and to. Measured (scripts/clipAudit.mjs), not judged by eye: the tuning's own were often early, the
 *  blow felt with the axe still overhead. */
export const BEATS: Record<string, Omit<Clip, 'clip'>> = {
  Cast_Hand: { from: 0.02, impact: 0.26, to: 0.9 },
  '1H_Melee_Attack_Chop': { from: 0.1, impact: 0.64, to: 1.0 },
  '1H_Melee_Attack_Jump_Chop': { from: 0.1, impact: 0.76, to: 1.3 },
  '1H_Melee_Attack_Slice_Diagonal': { from: 0.08, impact: 0.4, to: 0.95 },
  '1H_Melee_Attack_Slice_Horizontal': { from: 0.05, impact: 0.36, to: 0.95 },
  '1H_Melee_Attack_Stab': { from: 0.08, impact: 0.4, to: 1.0 },
  '2H_Melee_Attack_Chop': { from: 0.2, impact: 0.76, to: 1.45 },
  '2H_Melee_Attack_Slice': { from: 0.05, impact: 0.42, to: 1.0 },
  '2H_Melee_Attack_Stab': { from: 0.08, impact: 0.42, to: 1.1 },
  '2H_Melee_Attack_Spin': { from: 0.1, impact: 0.6, to: 1.3 },
  Dualwield_Melee_Attack_Chop: { from: 0.1, impact: 0.58, to: 1.15 },
  Dualwield_Melee_Attack_Slice: { from: 0.1, impact: 0.6, to: 1.1 },
  Dualwield_Melee_Attack_Stab: { from: 0.1, impact: 0.4, to: 1.0 },
  Unarmed_Melee_Attack_Punch_A: { from: 0.08, impact: 0.46, to: 1.1 },
  Unarmed_Melee_Attack_Punch_B: { from: 0.05, impact: 0.4, to: 1.0 },
  Unarmed_Melee_Attack_Kick: { from: 0.12, impact: 0.42, to: 0.88 },
  Block_Attack: { from: 0.2, impact: 0.47, to: 0.95 },
  Spellcast_Shoot: { from: 0.02, impact: 0.26, to: 0.9 },
  Spellcast_Raise: { from: 0.05, impact: 0.6, to: 1.2 },
  Throw: { from: 0.1, impact: 0.72, to: 1.25 },
  Bite_Front: { from: 0, impact: 0.18, to: 0.4 },
  Wasp_Attack: { from: 0.02, impact: 0.28, to: 0.74 },
  Headbutt: { from: 0.05, impact: 0.28, to: 1.1 },
};
/** A blow's clip on its true beat. */
export const onBeat = (k: Clip): Clip => ({ ...k, ...BEATS[k.clip] });

/** The other ways a fighter swings, by his own (they take turns): what he holds decides. */
export const TURNS: Record<string, string[]> = {
  '1H_Melee_Attack_Chop': ['1H_Melee_Attack_Slice_Diagonal', '1H_Melee_Attack_Slice_Horizontal'],
  '1H_Melee_Attack_Slice_Diagonal': ['1H_Melee_Attack_Chop', '1H_Melee_Attack_Slice_Horizontal'],
  '1H_Melee_Attack_Stab': ['1H_Melee_Attack_Slice_Diagonal'],
  '2H_Melee_Attack_Chop': ['2H_Melee_Attack_Slice'],
  '2H_Melee_Attack_Stab': ['2H_Melee_Attack_Slice'],
  Dualwield_Melee_Attack_Slice: ['Dualwield_Melee_Attack_Chop', 'Dualwield_Melee_Attack_Stab'],
  Dualwield_Melee_Attack_Chop: ['Dualwield_Melee_Attack_Slice', 'Dualwield_Melee_Attack_Stab'],
  Dualwield_Melee_Attack_Stab: ['Dualwield_Melee_Attack_Slice'],
  Unarmed_Melee_Attack_Punch_A: ['Unarmed_Melee_Attack_Punch_B', 'Dualwield_Melee_Attack_Slice'],
};

/** How a kind goes over the ground and lies on it, measured, in shares of its height (gaits.ts, by scripts/clipAudit.mjs):
 *  how far its walk, its jog (between the two, for those on two legs) and its run carry it in a second; how far each part
 *  of its run dips into the ground (none: it doesn't); how far to lift it lying dead, by its own fall and the library's.
 *  And how it fights: `bare`, with nothing in its hand; `lean`, how far to throw its body into a blow (rad: most for those
 *  whose own clip hardly moves them). */
export interface Gait { walk: number; jog: number; run: number; dips: number[] | null; lie: number; lie2: number; lean: number; bare?: true }
export const gaitOf = (type: EnemyType): Gait | null => GAITS[type] ?? null;
/** Its kind's own blow, on its true beat. (An empty hand isn't chopped with: it punches, or throws its spell.) */
export function blowOf(type: EnemyType): Clip {
  const d = ENEMIES[type], k = { clip: d.clipAttack, from: d.clipFrom, impact: d.clipImpact, to: d.clipTo };
  if (GAITS[type]?.bare) k.clip = k.clip === 'Spellcast_Shoot' ? 'Throw' : 'Unarmed_Melee_Attack_Punch_A';
  return onBeat(k);
}
/** The shared ways it swings turn about with that one. */
export const turnsOf = (type: EnemyType) => ENEMIES[type].clipAttack === 'Spellcast_Shoot' && GAITS[type]?.bare ? ['Spellcast_Shoot'] : TURNS[blowOf(type).clip] ?? [];
/** How far a run dips into the ground `u` (0 to 1) of the way through it. */
export const dipAt = (g: Gait, u: number) => { if (!g.dips) return 0; const x = u * g.dips.length, i = Math.floor(x) % g.dips.length; return g.dips[i] + (g.dips[(i + 1) % g.dips.length] - g.dips[i]) * (x % 1); };
/** Which way to go at `speed` m/s, and how fast to play it so the feet hold the ground: the one that needs changing least.
 *  `tall`: the figure's height, m. `easy`: only ever its walk, if it has one, and never hurried. Null: it flies or slides, and has no stride to keep. */
export function goAt(g: Gait, tall: number, speed: number, easy = false): { way: 'walk' | 'jog' | 'run'; rate: number } | null {
  if (easy && g.walk) return { way: 'walk', rate: Math.max(0.4, Math.min(1.35, speed / (g.walk * tall))) };
  let best: { way: 'walk' | 'jog' | 'run'; rate: number } | null = null, off = Infinity;
  for (const way of ['walk', 'jog', 'run'] as const) {
    if (!g[way]) continue;
    const rate = Math.max(0.05, speed) / (g[way] * tall), far = Math.abs(Math.log(rate));
    if (far < off) { off = far; best = { way, rate: Math.max(0.4, Math.min(tall < 1.6 ? 1.9 : 1.6, rate)) }; } // (the little ones scurry)
  }
  if (best?.way === 'walk' && !g.run && speed / (g.walk * tall) > 1.35) return null; // (a gallop that couldn't be measured, but it's one all the same)
  return best;
}
