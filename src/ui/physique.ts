// How each race is built, on the one skeleton they share (Steve 2026-12-24: "We want it to look like wow, not Kay. But Kay helps
// with consistency"). The bodies, the armour cut for them, the bosses and the townsfolk are all modelled on KayKit's
// figure: a barrel on stubby legs. As one is loaded each bone's share of it is drawn longer, broader or narrower by its race's
// measurements here, taken from WoW's own figures: nothing is modelled or fitted again, and whatever a race wears changes
// with it. Change a race here and it changes for everyone of that race, player, boss or townsman.
import * as THREE from 'three';

/** Shares of KayKit's own. `leg`, `arm`: how long; `thigh`, `calf`, `upper`, `fore`: how thick; `hips`, `waist`, `chest`: how
 *  broad, `deep` the chest front to back; `trunk`: how long from hip to shoulder; `neck`: how far the head stands off the chest; `head`: on top of PROPORTIONS'; `stoop`: how far he hunches, his head
 *  still up (rad). */
export interface Build { leg: number; thigh: number; calf: number; foot: number; hips: number; waist: number; chest: number; deep: number; trunk: number; arm: number; upper: number; fore: number; hand: number; neck: number; head: number; stoop: number }
const MAN: Build = { leg: 1.38, thigh: 1.2, calf: 1.15, foot: 1.05, hips: 0.95, waist: 0.9, chest: 1.32, deep: 1.1, trunk: 0.86, arm: 1.1, upper: 1.22, fore: 1.2, hand: 1.15, neck: 1, head: 0.95, stoop: 0 };
const WOMAN: Build = { leg: 1.42, thigh: 1.12, calf: 1.05, foot: 0.92, hips: 1, waist: 0.8, chest: 1.06, deep: 1, trunk: 0.86, arm: 1.05, upper: 0.95, fore: 0.95, hand: 0.95, neck: 1.05, head: 0.92, stoop: 0 };
/** Each race's men and women, where they stray from those. */
const RACES: Record<string, { man?: Partial<Build>; woman?: Partial<Build> }> = {
  human: {},
  bloodelf: { man: { leg: 1.42, waist: 0.8, chest: 1.24, upper: 1.08, fore: 1.05 }, woman: { leg: 1.46, waist: 0.76, upper: 0.88, fore: 0.88, head: 0.9 } },
  dwarf: { man: { leg: 1.2, thigh: 1.35, calf: 1.3, foot: 1.15, hips: 1.08, waist: 1.08, chest: 1.45, deep: 1.18, trunk: 0.88, upper: 1.45, fore: 1.45, hand: 1.35, head: 1 }, woman: { leg: 1.25, thigh: 1.25, calf: 1.2, foot: 1, hips: 1.08, waist: 0.95, chest: 1.15, upper: 1.15, fore: 1.15, hand: 1.1, head: 0.98 } },
  gnome: { man: { leg: 1.25, foot: 1.15, waist: 1, chest: 1.15, upper: 1.05, fore: 1.1, hand: 1.2, trunk: 0.8, head: 1.08 }, woman: { leg: 1.25, foot: 1.1, waist: 0.9, chest: 1, hand: 1.1, trunk: 0.8, head: 1.08 } },
  nightelf: { man: { leg: 1.5, chest: 1.36, waist: 0.85, arm: 1.18, hand: 1.2, head: 0.9 }, woman: { leg: 1.52, arm: 1.1, head: 0.88 } },
  deathless: { man: { leg: 1.36, thigh: 0.92, calf: 0.92, waist: 0.75, chest: 1.22, upper: 0.98, fore: 1.05, hand: 1.25, arm: 1.18, stoop: 0.22 }, woman: { stoop: 0.1, thigh: 0.92, calf: 0.9, waist: 0.72, upper: 0.85, fore: 0.88, hand: 1.1 } },
  orc: { man: { leg: 1.3, thigh: 1.35, calf: 1.25, foot: 1.15, hips: 1, waist: 1, chest: 1.46, deep: 1.2, arm: 1.06, upper: 1.38, fore: 1.4, hand: 1.35, neck: 0.85, stoop: 0.26 }, woman: { chest: 1.16, upper: 1.12, fore: 1.08, waist: 0.85, thigh: 1.2 } },
  troll: { man: { leg: 1.6, thigh: 1.08, calf: 1.05, foot: 1.25, waist: 0.8, chest: 1.36, arm: 1.05, upper: 1.15, fore: 1.25, hand: 1.28, neck: 0.85, stoop: 0.36 }, woman: { leg: 1.52, foot: 1.08, arm: 1.14 } },
  tauren: { man: { leg: 1.25, thigh: 1.5, calf: 1.35, foot: 1.25, hips: 1.08, waist: 1.08, chest: 1.52, deep: 1.26, arm: 1.08, upper: 1.42, fore: 1.45, hand: 1.4, neck: 0.85, head: 1.12, stoop: 0.3 }, woman: { thigh: 1.3, calf: 1.3, foot: 1.2, waist: 0.95, chest: 1.22, upper: 1.15, fore: 1.2, hand: 1.2, head: 1.05 } },
};
RACES.goblin = { man: { ...RACES.gnome.man, waist: 0.85, arm: 1.15, head: 1.1 }, woman: { ...RACES.gnome.woman, head: 1.1 } };
RACES.highelf = RACES.bloodelf;
RACES.draenei = { man: { leg: 1.62, thigh: 1.35, calf: 1.2, foot: 1.2, waist: 0.92, chest: 1.5, deep: 1.18, arm: 1.2, upper: 1.36, fore: 1.4, hand: 1.35, head: 0.95, stoop: 0.08 }, woman: { leg: 1.58, calf: 1, waist: 0.76, head: 0.9 } };

/** Which player's figure a model is: `knight_orc_f` a woman on the Orc Knight's body, `mage_m` a man on the Mage's (`mage_f`, a woman on it in longer hair). `other`: not whom that body was made for. */
export function heroOf(key: string): { race?: string; woman: boolean; other: boolean } | null {
  const [, figure, race, sex] = /^(knight|rogue|mage)(?:_([a-z]{2,}))?(?:_([fm]))?$/.exec(key) ?? [];
  return figure ? { race, woman: sex ? sex === 'f' : figure !== 'knight', other: !!sex && (sex === 'f') === (figure === 'knight') } : null;
}
/** The big races' men were modelled bulkier and more bent than their women (scripts/blender/race.py: `body` and `body_f`, `hunch`): how a man's body
 *  compares with a woman's, taken off a woman who stands on a man's (the Knight's) and put on a man who stands on a woman's. The stoop is added, the rest shares. */
const BULK: Record<string, Partial<Build>> = {
  orc: { waist: 1.18, chest: 1.18, hips: 1.18, deep: 1.08, upper: 1.18, fore: 1.3, hand: 1.24, thigh: 1.16, calf: 1.16, foot: 1.14, stoop: 0.14 },
  troll: { arm: 1.06, hand: 1.18, foot: 1.11, stoop: 0.19 },
  tauren: { waist: 1.2, chest: 1.2, hips: 1.2, deep: 1.13, upper: 1.24, fore: 1.29, hand: 1.25, thigh: 1.14, calf: 1.14, foot: 1.1, stoop: 0.17 },
  draenei: { waist: 1.36, chest: 1.36, hips: 1.36, deep: 1.16, upper: 1.35, fore: 1.35, hand: 1.17, thigh: 1.35, calf: 1.35 }, // (hooves each sex's own)
};
/** A figure's build. `other`: on a body made for the other sex. */
export function buildOf(race: string | undefined, woman: boolean, other = false): Build {
  const b = { ...(woman ? WOMAN : MAN), ...(RACES[race ?? 'human'] ?? {})[woman ? 'woman' : 'man'] };
  if (other) for (const [k, v] of Object.entries(BULK[race ?? 'human'] ?? {}) as [keyof Build, number][]) b[k] = k === 'stoop' ? b[k] + (woman ? -v : v) : woman ? b[k] / v : b[k] * v;
  return b;
}

/** What a build makes of one bone's share of the body: across, along, and front to back, in the bone's own turn. */
function drawn(b: Build, bone: string): [number, number, number] | null {
  switch (bone.replace(/\.?[lr]$/, '')) {
    case 'hips': return [b.hips, 1, b.hips];
    case 'spine': return [b.waist, b.trunk, (b.waist + 1) / 2];
    case 'chest': return [b.chest, b.trunk, b.deep];
    case 'upperarm': return [b.upper, b.arm, b.upper];
    case 'lowerarm': return [b.fore, b.arm, b.fore];
    case 'wrist': case 'hand': return [b.hand, b.hand, b.hand];
    case 'upperleg': return [b.thigh, b.leg, b.thigh];
    case 'lowerleg': return [b.calf, b.leg, b.calf];
    case 'foot': case 'toes': return [b.foot, b.foot, b.foot];
    default: return null;
  }
}
const across = new THREE.Vector3(1, 0, 0), turn = new THREE.Quaternion(), by = new THREE.Quaternion(), at = new THREE.Vector3(), above = new THREE.Vector3();
/** Draw a model to a build, once, as it's loaded: its joints moved, its skin with them, and its clips' own joints too.
 *  How much higher its hips stand goes in `userData.hips`, for the shared moves (moves.ts). */
export function shape(scene: THREE.Object3D, clips: THREE.AnimationClip[], b: Build) {
  scene.updateMatrixWorld(true);
  const bones = new Map<string, THREE.Object3D>();
  scene.traverse(o => { if ((o as THREE.Bone).isBone && !bones.has(o.name)) bones.set(o.name, o); });
  const y = (n: string) => scene.worldToLocal(bones.get(n)!.getWorldPosition(at)).y;
  if (!bones.has('hips') || !bones.has('footl')) return;
  const hips = y('hips'), top = y('upperlegl'), ankle = y('footl'), k = (ankle * b.foot + (top - ankle) * b.leg - (top - hips)) / hips;
  const move = new Map<string, [number, number, number]>([['hips', [1, k, 1]]]); // by bone: what its place on its parent is multiplied by
  bones.get('hips')!.position.y *= k;
  for (const [name, bone] of bones) {
    const by = drawn(b, name);
    if (!by) continue;
    for (const c of bone.children) {
      const m = [...by] as [number, number, number];
      if (c.name === 'head') m[1] *= b.neck;
      c.position.set(c.position.x * m[0], c.position.y * m[1], c.position.z * m[2]);
      if ((c as THREE.Bone).isBone) move.set(c.name, m); else c.scale.multiply(above.fromArray(by));
    }
  }
  skin(scene, b);
  for (const clip of clips) for (const t of clip.tracks) {
    t.values = t.values.slice(); // (its own: tracks that hold the same keys share one array, which would be turned once for each)
    const m = /\.position$/.test(t.name) && move.get(t.name.slice(0, -9));
    if (m) for (let i = 0; i < t.values.length; i += 3) for (let j = 0; j < 3; j++) t.values[i + j] *= m[j];
    const lean = b.stoop && (t.name === 'spine.quaternion' ? b.stoop : t.name === 'head.quaternion' ? -b.stoop * 0.85 : 0);
    if (lean) { by.setFromAxisAngle(across, lean); for (let i = 0; i < t.values.length; i += 4) turn.fromArray(t.values, i).multiply(by).toArray(t.values, i); }
    if (b.stoop && /^upperarm.*quaternion$/.test(t.name)) { by.setFromAxisAngle(across, -b.stoop); for (let i = 0; i < t.values.length; i += 4) turn.fromArray(t.values, i).premultiply(by).toArray(t.values, i); } // (his arms hang and swing as they did: a sword's point would be in the ground)
  }
  scene.userData.hips = k;
}
/** The skin alone, for a piece that's put on a figure already drawn to its build (tierSets.ts). */
export function skin(scene: THREE.Object3D, b: Build) {
  const done = new Set<THREE.Matrix4>(), s = new THREE.Matrix4();
  scene.traverse(o => {
    const sk = (o as THREE.SkinnedMesh).skeleton;
    const pads = /shoulders/.test(o.name + o.parent?.name); // (a big arm's pauldrons grow only a part as much, or an orc's stand as wide as he is tall)
    sk?.bones.forEach((bone, i) => {
      const by = drawn(b, bone.name), inv = sk.boneInverses[i];
      if (by && pads) for (let j = 0; j < 3; j++) by[j] = 1 + (by[j] - 1) * (bone.name === 'chest' ? 0.6 : 0.2);
      if (by && !done.has(inv)) inv.premultiply(s.makeScale(...by));
      done.add(inv);
    });
  });
}
