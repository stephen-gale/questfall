// What mobs do when they're left alone (Steve, 2026-12-27: "Yetis scratching their sides is something i seem to recall in wow. Anything like that", then "All"): they scratch, show off, lie down,
// sit and talk by their fires, twitch if they're dead, and play WoW's own jokes. Each now and then and at a moment of its own, only near you, and dropped at once for a fight. Laid over the
// clip they stand in (poser.ts), so no clips to fetch, and only for show: the engine knows nothing of it but that some keep still for longer (`RESTS`, tuning.ts).
//
// A new habit is a function here, `t` seconds into it and `w` how fully it's taken up (0 to 1); who does it is `WHO`. See them with `node scripts/habits.mjs`.
import * as THREE from 'three';
import { GUARDIANS, type GuardianId } from '../engine/guardians';
import { isBoss, type EnemyType } from '../engine/tuning';
import type { Figure } from './models';
import { Poser, type Limb } from './poser';

const { sin, cos, PI, max, min, abs, floor } = Math, V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const some = (n: number) => { const s = sin(n * 127.1 + 3.7) * 43758.5453; return s - floor(s); };
/** 0 before `a`, 1 after `b`, eased between. */
const ease = (t: number, a: number, b: number) => { const u = max(0, min(1, (t - a) / (b - a))); return u * u * (3 - 2 * u); };
const during = (t: number, a: number, b: number, soft = 0.3) => ease(t, a, a + soft) * (1 - ease(t, b - soft, b));

/** What a habit's given: how long it's been at it (s), how fully (0 to 1), which hand (0 its left), its own number for a dice throw, how long it'll take in all. */
interface At { t: number; w: number; k: 0 | 1; n: number; long: number }
/** `long`: how long it takes (s), between the two; `rest`: only while it's keeping still for a good while, till then or you come `near`; `free`: how many hands must be empty; `clip`: what its legs do
 *  instead of standing; `turns`: how many times it goes right round; `pair`: done with another beside it; `fire`: by a fire if there's one; `ok`: whether this body can. */
interface Habit { long: [number, number]; rest?: true; free?: 1 | 2; clip?: string; turns?: number; pair?: true; fire?: true; ok?: (p: Poser) => boolean; pose: (p: Poser, a: At) => void }

const back = (p: Poser) => [p.bone('spine'), p.bone('chest')].filter(o => !!o) as THREE.Object3D[];
const nod = (p: Poser, x: number, y = 0, z = 0) => p.bend(p.necks.length ? [...p.necks, p.head!] : p.head ? [p.head] : [], x, y, z);
/** Its head kept out of the ground, however long its jaw or its tusks. */
const above = (p: Poser) => { for (let i = 0; i < 4; i++) { const under = p.shape.foot - p.chin(); if (under < p.T * 0.004) return; nod(p, -under / max(0.01, p.at(p.necks[0] ?? p.head!).distanceTo(p.at(p.head!)) + p.T * 0.12)); } };
/** Legs held where their clip had them while the body moves: `body` moves it. */
function planted(p: Poser, legs: Limb[], body: () => void) { const was = legs.map(l => ({ l, at: p.tip(l), knee: p.knee(l) })); body(); for (const { l, at, knee } of was) p.reach(l, at, knee, true); }
const sink = (p: Poser, by: number) => planted(p, p.legs, () => p.shift(p.trunk, V(0, -by, 0)));
const legLong = (p: Poser) => (p.legs[0]?.len ?? p.T * 0.3);

// ---- Scratching ----
const scratchSide = (p: Poser, { t, w, k }: At) => {
  const s = k ? -1 : 1, rub = sin(t * 15) * during(t, 0.5, 99); p.bend(back(p), 0.1 * w, 0.12 * s * w, 0.17 * s * w); nod(p, 0.18 * w, 0.42 * s * w, 0.06 * s * w);
  p.hand(k, p.skin(s * PI * 0.38, 0.56).add(V(0, rub * p.T * 0.05, rub * p.T * 0.015)), w, V(s, -0.3, -0.45));
  const o = p.arms[1 - k]; if (o && !p.shape.armed[1 - k]) p.hand(k ? 0 : 1, p.tip(o).add(V(-s * p.T * 0.05, p.T * 0.02, 0)), w * 0.6);
};
const scratchBelly = (p: Poser, { t, w, k }: At) => {
  const s = k ? -1 : 1; p.bend(back(p), -0.1 * w, 0, 0.03 * sin(t * 2) * w); nod(p, 0.24 * w, 0.1 * s * w);
  p.hand(k, p.skin(0.28 * s, 0.24).add(V(cos(t * 9) * p.T * 0.03, sin(t * 9) * p.T * 0.035, 0)), w, V(s, -0.2, 0.1));
};
const scratchHead = (p: Poser, { t, w, k }: At) => {
  const s = k ? -1 : 1, rub = sin(t * 17); p.bend(back(p), 0.04 * w, 0, 0.06 * s * w); nod(p, 0.14 * w, -0.14 * s * w, -0.2 * s * w);
  p.hand(k, p.crown(s * PI * 0.6, 0.72).add(V(0, rub * p.T * 0.018, rub * p.T * 0.014)), w, V(s, 0.5, 0.2));
};
/** Down on its haunches, its front feet where they were. */
function haunches(p: Poser, w: number, deep = 0.62) {
  const fore = p.arms.map(l => p.at(l.a)), rear = p.legs.map(l => p.at(l.a)), a = fore[0].add(fore[1]).multiplyScalar(0.5), b = rear[0].add(rear[1]).multiplyScalar(0.5), far = max(0.01, a.distanceTo(b));
  const turn = Math.asin(min(0.85, (a.y - b.y * (1 - deep)) / far)) - Math.asin(max(-0.9, min(0.9, (a.y - b.y) / far)));
  const feet = p.legs.map(l => p.tip(l)), hold = p.arms.map(l => ({ at: p.tip(l), knee: p.knee(l) }));
  p.turn(p.trunk, -turn * w); const now = p.at(p.arms[0].a).add(p.at(p.arms[1].a)).multiplyScalar(0.5); p.shift(p.trunk, V(0, a.y - now.y, a.z - now.z).add(V(0, 0, -p.T * 0.04 * w)));
  p.arms.forEach((l, i) => p.reach(l, hold[i].at, hold[i].knee, true));
  p.legs.forEach((l, i) => p.reach(l, feet[i].clone().add(V((i ? -1 : 1) * p.T * 0.05 * w, 0, legLong(p) * 0.42 * w)), V(i ? -0.5 : 0.5, 0.35, 1), true));
}
const scratchEar = (p: Poser, { t, w, k }: At) => {
  const s = k ? -1 : 1; haunches(p, w); p.turn(p.trunk, 0, 0, 0.1 * s * w); nod(p, 0.62 * w, 0.75 * s * w, 0.45 * s * w);
  const l = p.legs[k], from = p.tip(l), to = p.crown(s * PI * 0.6, 0.4, 0).add(V(0, sin(t * 34) * p.T * 0.035, cos(t * 34) * p.T * 0.02)), u = ease(w, 0.35, 1); p.reach(l, from.lerp(to, u), V(s, 0.2, 0.9));
};

// ---- WoW's own jokes ----
/** A kobold after its own tail: round and round, looking over its shoulder and snatching behind it, then a moment getting its balance back. */
const chaseTail = (p: Poser, { t, w, long }: At) => {
  const run = during(t, 0, long - 0.9, 0.35) * w, reel = w * ease(t, long - 1, long - 0.6);
  p.bend(back(p), 0.22 * run, 0.95 * run, 0.16 * run + 0.16 * reel * sin(t * 6)); nod(p, 0.25 * run + 0.12 * reel * cos(t * 6), 0.6 * run, 0.14 * reel * sin(t * 6 + 1));
  const at = p.skin(PI * 0.8, 0.1).add(V(p.T * 0.08, sin(t * 11) * p.T * 0.05, -p.T * 0.06)); if (!p.shape.armed[0]) p.hand(0, at, run, V(1, 0, -0.4)); else if (!p.shape.armed[1]) p.hand(1, p.skin(PI * 0.35, 0.3), run);
};
/** Where a sea giant's bubble is and how big (m, in the giant's own space, by its height), `t` seconds in. Null: not yet, or popped. */
const POP = 4.75;
export function bubbleAt(t: number, tall: number): { x: number; y: number; z: number; r: number } | null {
  if (t < 1.1 || t > POP) return null; const grow = ease(t, 1.1, 2.5), up = ease(t, 2.5, 4.3);
  return { x: tall * (0.3 * up + 0.012 * sin(t * 5)), y: tall * (0.36 + 0.34 * up + 0.012 * sin(t * 3.1)), z: tall * (-0.2 - 0.08 * grow + 0.62 * up), r: tall * 0.115 * grow * (1 + 0.05 * sin(t * 11)) };
}
const gasBubble = (p: Poser, { t, w }: At) => {
  const bow = during(t, 0, 3, 0.7) * w, look = during(t, 2.9, 5.4, 0.5) * w, push = during(t, 1.1, 2.5, 0.2) * w; sink(p, legLong(p) * 0.16 * bow);
  p.bend(back(p), 0.62 * bow + 0.012 * push * sin(t * 40), 0.4 * look, 0); nod(p, -0.3 * bow, 0.3 * look, 0);
  if (bow > 0.01) for (const k of [0, 1] as const) if (!p.shape.armed[k]) { const knee = p.at(p.legs[k].b); p.hand(k, knee.add(V(0, p.T * 0.05, p.T * 0.06)), bow, V(k ? -1 : 1, 0.2, 0)); }
  const b = bubbleAt(min(t, POP - 0.01), p.T); if (b && t > 3) { const k = p.shape.armed[0] ? 1 : 0; p.hand(k, V(b.x - p.T * 0.05 * (1 - ease(t, 4.5, POP)), b.y, b.z - b.r * (1.5 - ease(t, 4.45, POP))), during(t, 3.6, 5.3, 0.6) * w, V(k ? -1 : 1, -0.6, -0.2)); }
};

// ---- Showing off ----
const beatChest = (p: Poser, { t, w, long }: At) => {
  const go = during(t, 0.45, long - 0.35, 0.25) * w, thump = t * 17; p.bend(back(p), -0.26 * w, 0.05 * sin(thump / 2) * go); nod(p, -0.2 * w - 0.05 * sin(thump) * go, 0.25 * sin(t * 1.7) * go);
  for (const k of [0, 1] as const) { if (p.shape.armed[k]) continue; const s = k ? -1 : 1, off = max(0, sin(thump / 2 + k * PI)), at = p.skin(0.42 * s, 0.7); p.hand(k, at.add(V(s * p.T * 0.05 * off, p.T * 0.04 * off, p.T * 0.17 * off)), w, V(s, 0.25, 0)); }
};
const howl = (p: Poser, { t, w, long }: At) => { haunches(p, w); const u = during(t, 0.6, long - 0.4, 0.8) * w; nod(p, -1.0 * u + 0.012 * sin(t * 26) * u, 0.12 * sin(t * 1.3) * u); };
/** Up on its hind legs for a look about, and down again. */
const rearUp = (p: Poser, { t, w }: At) => {
  const rear = p.legs.map(l => p.at(l.a)), b = rear[0].add(rear[1]).multiplyScalar(0.5), feet = p.legs.map(l => ({ at: p.tip(l), knee: p.knee(l) })), mid = (feet[0].at.z + feet[1].at.z) / 2, turn = 1.12 * w;
  p.turn(p.trunk, -turn); const now = p.legs.map(l => p.at(l.a)), n = now[0].add(now[1]).multiplyScalar(0.5); p.shift(p.trunk, V(0, b.y * (1 - 0.06 * w) - n.y, b.z + (mid + p.T * 0.08 - b.z) * w - n.z));
  p.legs.forEach((l, i) => p.reach(l, feet[i].at.setZ(feet[i].at.z + (mid - feet[i].at.z) * w * 0.7), feet[i].knee.lerp(V(0, 0, p.T), w * 0.5), true));
  p.arms.forEach((l, i) => { const s = p.at(l.a), paw = V(s.x * 1.05, s.y - l.len * (0.5 + 0.06 * sin(t * 3 + i * 2)), s.z + l.len * 0.62); p.reach(l, p.tip(l).lerp(paw, w), V(0, -0.6, -0.3)); });
  nod(p, 0.88 * turn + 0.07 * sin(t * 5) * w, 0.55 * sin(t * 1.5) * w);
};
/** A cat's stretch: down on its elbows, its rump and tail up, its head back. */
const stretch = (p: Poser, { t, w }: At) => {
  const rear = p.legs.map(l => ({ at: p.tip(l), knee: p.knee(l) })), hip = p.at(p.legs[0].a).add(p.at(p.legs[1].a)).multiplyScalar(0.5), feet = p.arms.map(l => ({ at: p.tip(l), knee: p.knee(l) })), len = p.arms[0].len;
  p.turn(p.trunk, 0.36 * w); const n = p.at(p.legs[0].a).add(p.at(p.legs[1].a)).multiplyScalar(0.5); p.shift(p.trunk, V(0, hip.y - n.y, hip.z - n.z - len * 0.2 * w));
  p.legs.forEach((l, i) => p.reach(l, rear[i].at, rear[i].knee, true)); p.arms.forEach((l, i) => p.reach(l, feet[i].at.add(V(0, 0, len * 0.5 * w)), feet[i].knee.lerp(V(0, 0, -1), w), true));
  nod(p, (-0.85 - 0.3 * during(t, 0.9, 2.4, 0.5)) * w, 0, 0); above(p); p.bend(p.tail, -0.9 * w, 0.2 * sin(t * 3) * w);
};
const shake = (p: Poser, { t, w, long }: At) => { const u = during(t, 0.15, long - 0.2, 0.25) * w, a = sin(t * 38) * u; planted(p, [...p.legs, ...(p.beast ? p.arms : [])], () => p.turn(p.trunk, 0.05 * u, 0, 0.13 * a)); nod(p, 0.25 * u, 0.1 * sin(t * 38 - 1) * u, 0.4 * sin(t * 38 - 0.8) * u); p.bend(p.tail, 0, 0.5 * sin(t * 38 - 2) * u); if (u > 0) above(p); };
/** A tail at the flies, and an ear. */
const swish = (p: Poser, { t, w, n }: At) => { p.bend(p.tail, -0.15 * w, 1.15 * sin(t * 4.6) * w); const ear = p.bone(n % 2 ? 'Ear1.L' : 'Ear1.R'); if (ear) p.turn(ear, 0.5 * max(0, sin(t * 9)) * w); nod(p, 0.12 * max(0, sin(t * 7)) * w * during(t, 0.8, 1.9), 0, 0); };

// ---- Resting ----
/** Those whose heads won't lie on the ground for what's on them. */
const HORNED = /stag|talbuk|ram|zhevra/;
/** Lying down, its forelegs before it and its hind ones folded: every other one asleep, its head on the ground and turned in, the rest looking about. */
const lieDown = (p: Poser, { t, w, n }: At) => {
  const asleep = n % 2 === 0 && !HORNED.test(p.f.key),  s = n % 4 < 2 ? 1 : -1, hold = p.arms.map(l => p.tip(l)), feet = p.legs.map(l => p.tip(l)), A = p.arms[0].len, B = p.legs[0].len, u = ease(w, 0.15, 1);
  const fore = p.at(p.arms[0].a), hip = p.at(p.legs[0].a), down = max(0, min(p.shape.low - p.shape.foot - p.T * 0.012, fore.y - p.shape.foot - A * 0.34)) * w; // (its belly on the ground, but no further down than its folded legs let it)
  p.shift(p.trunk, V(0, -down, 0)); const over = hip.y - down - p.shape.foot - B * 0.4; if (over > 0) { const a = p.at(p.arms[0].a); p.turn(p.trunk, -min(0.4, over / max(0.01, fore.z - hip.z)) * w); p.shift(p.trunk, a.sub(p.at(p.arms[0].a))); } // (its rump let down as low)
  p.turn(p.trunk, 0, 0, 0.07 * s * w); p.turn(p.bone('Torso') ?? p.bone('Torso2'), 0.022 * sin(t * (asleep ? 1.5 : 2.1)) * w);
  p.arms.forEach((l, i) => { const a = p.at(l.a), to = V(hold[i].x * 0.95, hold[i].y, a.z + A * 0.72); p.reach(l, hold[i].lerp(to, u), V(i ? -0.35 : 0.35, 0.35, -1)); });
  p.legs.forEach((l, i) => { const a = p.at(l.a), to = V(feet[i].x * 1.3 + (i ? -1 : 1) * p.T * 0.04, feet[i].y, a.z + B * 0.32); p.reach(l, feet[i].lerp(to, u), V(i ? -0.75 : 0.75, 0.6, 1)); });
  const neck = p.necks[0], head = p.head; if (!neck || !head) return; const a = p.at(neck), b = p.at(head), d = max(0.01, a.distanceTo(b)), up = Math.asin(max(-1, min(1, (b.y - a.y) / d)));
  if (asleep) { nod(p, min(1.5, max(0, up - Math.asin(max(-0.95, min(0.95, (p.shape.foot + p.T * 0.1 - a.y) / d))))) * w * ease(t, 0.8, 2.2), 0.55 * s * w * ease(t, 0.8, 2.2)); above(p); p.bend(p.tail, 0, 0.9 * s * w); }
  else { const at = floor(t / 2.6), was = (some(n + at - 1) - 0.5) * 1.3, now = (some(n + at) - 0.5) * 1.3; nod(p, 0.03 * sin(t * 1.3) * w, (was + (now - was) * ease(t - at * 2.6, 0, 0.5)) * w); p.bend(p.tail, 0, 0.6 * sin(t * 1.4) * w); }
};

// ---- Camp life ----
/** Sat on the ground, knees up, hands on them, or held out to the fire. */
const sit = (p: Poser, { t, w, n }: At) => {
  const drop = (p.at(p.trunk!).y - p.shape.foot - seat(p)) * w, L = legLong(p), feet = p.legs.map(l => p.tip(l)); p.shift(p.trunk, V(0, -drop, -L * 0.35 * w)); p.turn(p.trunk, -0.1 * w); p.bend(back(p), 0.26 * w + 0.018 * sin(t * 1.9) * w);
  const at = floor(t / 3.1), was = (some(n + at - 1) - 0.5) * 0.9, now = (some(n + at) - 0.5) * 0.9; nod(p, (0.04 + 0.05 * sin(t * 0.9)) * w, (was + (now - was) * ease(t - at * 3.1, 0, 0.6)) * w);
  p.legs.forEach((l, i) => { const a = p.at(l.a); p.reach(l, feet[i].lerp(V(a.x + (i ? -1 : 1) * p.T * 0.05, feet[i].y, a.z + L * 0.78), w), V(i ? -0.35 : 0.35, 1, 0.5), true); });
  const warm = n % 3 === 0 ? during(t % 9, 2, 7.5, 0.6) : 0;
  for (const k of [0, 1] as const) { const s = k ? -1 : 1, knee = p.at(p.legs[k].b).add(V(s * p.shape.hand * 0.2, p.shape.hand * 0.9, 0)), out = p.at(p.arms[k].a).add(V(-s * p.T * 0.03, -p.T * 0.06 + sin(t * 7 + k * 2) * p.T * 0.006, p.arms[k].len * 0.92)); p.hand(k, p.shape.armed[k] ? knee : knee.lerp(out, warm), w, V(s, -0.3, -0.2)); }
};
const seat = (p: Poser) => max(p.T * 0.06, p.at(p.trunk!).y - p.shape.low) * 0.8;
const warmHands = (p: Poser, { t, w }: At) => {
  sink(p, legLong(p) * 0.06 * w); p.bend(back(p), 0.16 * w); nod(p, 0.12 * w, 0.2 * sin(t * 0.8) * w); const rub = during(t % 4, 2.2, 3.8, 0.35);
  for (const k of [0, 1] as const) { if (p.shape.armed[k]) continue; const s = k ? -1 : 1, a = p.at(p.arms[k].a); p.hand(k, V(a.x * (0.72 - 0.42 * rub), a.y - p.T * 0.1, a.z + p.arms[k].len * 0.86 + rub * sin(t * 20 + k * PI) * p.T * 0.025), w, V(s, -0.6, -0.1)); }
};
/** Two of them talking: one with its hand while the other nods, turn about; now and then both laugh. */
const talk = (p: Poser, { t, w, k, n, long }: At) => {
  const mine = (floor(t / 2.4) + n) % 2 === 0, at = t % 2.4, u = during(at, 0.1, 2.3, 0.35) * w, laugh = during(t, long - 1.9, long - 0.5, 0.3) * w * (long > 7 ? 1 : 0);
  if (laugh > 0.01) { p.bend(back(p), -0.14 * laugh + 0.03 * sin(t * 24) * laugh); nod(p, -0.22 * laugh + 0.04 * sin(t * 24) * laugh); return; }
  if (!mine) { nod(p, (0.05 + 0.13 * max(0, sin(at * 6.5)) * during(at, 0.7, 1.9)) * u, 0, 0.09 * u * (n % 3 - 1)); return; }
  p.bend(back(p), 0.05 * u, 0.1 * sin(at * 3) * u); nod(p, 0.07 * sin(at * 7) * u, 0.1 * sin(at * 2.6) * u, 0.05 * sin(at * 4) * u);
  if (!p.shape.armed[k]) { const s = k ? -1 : 1, a = p.at(p.arms[k].a); p.hand(k, V(a.x + s * p.T * (0.05 + 0.05 * sin(at * 5.2)), a.y - p.T * (0.07 - 0.05 * sin(at * 6.7 + 1)), a.z + p.arms[k].len * 0.72), u, V(s, -0.9, -0.2)); }
};
/** Its blade held across it, the other hand drawing a stone up the edge. */
const sharpen = (p: Poser, { t, w }: At) => {
  const k = p.shape.armed[0] ? 0 : 1, o = k ? 0 : 1, s = k ? -1 : 1; p.bend(back(p), 0.13 * w, -0.12 * s * w); nod(p, 0.3 * w, -0.1 * s * w); const front = p.skin(0.35 * s, 0.34); p.hand(k, front.clone().add(V(0, 0, p.T * 0.08)), w, V(s, -0.4, -0.3));
  const slot = p.bone(k ? 'handslot.r' : 'handslot.l') ?? p.arms[k].c, grip = p.at(slot), stroke = t * 1.5 % 1, along = stroke < 0.6 ? stroke / 0.6 : 1 - (stroke - 0.6) / 0.4, blade = p.at(slot, V(0, 1, 0)).sub(grip).normalize();
  p.hand(o, grip.addScaledVector(blade, p.T * (0.1 + 0.2 * along)).add(V(0, (stroke < 0.6 ? 0 : 0.03) * p.T, p.shape.hand * 0.5)), w, V(-s, -0.4, -0.2));
};
/** A look one way and the other, its weight shifting. */
const lookAbout = (p: Poser, { t, w, long, k }: At) => { const s = k ? -1 : 1, a = during(t, 0.1, long * 0.5, 0.45) - during(t, long * 0.5, long - 0.1, 0.45); p.bend(back(p), 0, 0.22 * a * s * w); nod(p, -0.04 * w, 0.6 * a * s * w); };

// ---- The dead ----
/** A head that hangs, and jerks from side to side of a sudden. */
const lurch = (p: Poser, { t, w, n }: At) => {
  const j = floor(t * 1.5), u = ease(t * 1.5 - j, 0, 0.14), of = (i: number, c: number) => (some(n * 7 + i * 3 + c) - 0.5) * 2, go = (c: number) => of(j - 1, c) + (of(j, c) - of(j - 1, c)) * u, slow = sin(t * 1.5);
  planted(p, p.legs, () => p.turn(p.trunk, 0, 0, 0.09 * slow * w)); p.bend(back(p), 0.16 * w, 0.14 * go(0) * w, 0.13 * slow * w); nod(p, (0.18 + 0.16 * go(1)) * w, 0.34 * go(2) * w, 0.42 * go(0) * w);
};
/** Down in a crouch, raking at the earth for what's under it. */
const clawEarth = (p: Poser, { t, w, long }: At) => {
  const L = legLong(p); sink(p, L * 0.42 * w); p.bend(back(p), 0.72 * w); nod(p, -0.34 * w, 0.22 * sin(t * 2.1) * w); const go = during(t, 0.5, long - 0.3);
  for (const k of [0, 1] as const) { const s = k ? -1 : 1, c = t * 5.4 + k * PI, a = p.at(p.arms[k].a), y = p.shape.foot + p.shape.hand * 0.6 + max(0, cos(c)) * p.T * 0.13 * go; p.hand(k, V(a.x * 0.85, y, a.z + p.T * (0.1 + 0.13 * sin(c) * go)), w, V(s, 0.5, -0.4)); }
};
/** Bones that won't sit still: a rattle through all of them, and the skull knocked back into place. */
const rattle = (p: Poser, { t, w, k }: At) => {
  const u = during(t, 0.1, 1.2, 0.15) * w, z = (f: number) => sin(t * 47 + f) * u; p.bend(back(p), 0.05 * z(0), 0.06 * z(1), 0.06 * z(2)); nod(p, 0.1 * z(3), 0.12 * z(4), 0.14 * z(5));
  for (const l of p.arms) p.turn(l.a, 0.09 * z(6), 0, 0.09 * z(7)); const s = k ? -1 : 1, slip = during(t, 1.1, 2.55, 0.12) * w; nod(p, 0.1 * slip, 0.2 * s * slip, 0.5 * s * slip);
  if (!p.shape.armed[k]) p.hand(k, p.crown(s * PI * 0.42, 0.25).add(V(s * p.T * 0.07 * (1 - ease(t, 2.38, 2.5)), 0, 0)), during(t, 1.4, 3.1, 0.45) * w, V(s, -0.3, 0.2));
};

// ---- Small touches ----
/** Wings half out, shaken, and folded. */
const shakeWings = (p: Poser, { t, w, long }: At) => {
  const open = during(t, 0, long, 0.5) * w, buzz = sin(t * 30) * during(t, 0.45, long - 0.5, 0.25) * w; for (const k of ['L', 'R']) { const s = k === 'L' ? 1 : -1; p.turn(p.bone(`wing1.${k}`), 0, 0.12 * s * open, s * (0.42 * open + 0.09 * buzz)); p.turn(p.bone(`wing2.${k}`), 0, 0, s * (0.16 * open + 0.1 * buzz)); }
  p.turn(p.bone('chest'), -0.06 * open, 0, 0.03 * buzz); nod(p, 0.2 * open, 0, 0.14 * buzz); p.bend(p.tail, 0, 0.3 * buzz);
};
/** A spider's, a beetle's: its two front legs drawn one over the other before its face. */
const cleanLegs = (p: Poser, { t, w }: At) => {
  const go = during(t, 0.4, 99), head = p.at(p.bone('Head') ?? p.bone('Thorax')!); p.fore.forEach((l, i) => { const s = i ? -1 : 1, c = t * 9 + i * PI, from = p.tip(l), to = V(s * p.T * 0.035, head.y - p.T * (0.02 - 0.09 * sin(c) * go), head.z + p.T * (0.2 + 0.06 * cos(c) * go)); // (up off the ground first, then in)
    p.reach(l, from.lerp(to, w).add(V(0, sin(w * PI) * p.T * 0.12, 0)), V(s * 0.5, 1, 0.1)); });
  p.turn(p.bone('Head') ?? p.bone('Thorax'), 0.12 * w + 0.04 * sin(t * 9) * go * w);
};
const claws = (p: Poser, { t, w }: At) => { for (const [k, s] of [['L', 1], ['R', -1]] as const) { p.turn(p.bone(`arm.${k}`), (-0.42 - 0.12 * sin(t * 4 + s)) * w, 0.12 * s * w); p.turn(p.bone(`nip.${k}`), 0, 0.3 * s * max(0, sin(t * 13 + s)) * w); } };
const hop = (p: Poser, { t, w, long }: At) => {
  const go = during(t, 0.1, long - 0.1, 0.2) * w, beat = t * 7.6, up = abs(sin(beat)) ** 0.8 * go, land = max(0, 1 - abs(sin(beat)) * 3) * go; sink(p, legLong(p) * 0.3 * land); p.shift(p.trunk?.parent ?? undefined, V(0, up * p.T * 0.15, 0));
  p.bend(back(p), 0.08 * w, 0.2 * sin(beat / 2) * go); nod(p, -0.1 * go, 0, 0.18 * sin(beat) * go);
  for (const k of [0, 1] as const) if (!p.shape.armed[k]) { const s = k ? -1 : 1, a = p.at(p.arms[k].a); p.hand(k, V(a.x + s * p.arms[k].len * 0.5, a.y + p.arms[k].len * (0.25 + 0.4 * up), a.z + p.T * 0.05), go, V(s, -0.4, 0)); }
};
/** Quick as a bird: its head snaps this way and that. */
const twitch = (p: Poser, { t, w, n }: At) => {
  const j = floor(t * 2.1), u = ease(t * 2.1 - j, 0, 0.16), of = (i: number, c: number) => (some(n * 5 + i * 3 + c) - 0.5) * 2, go = (c: number) => of(j - 1, c) + (of(j, c) - of(j - 1, c)) * u; p.bend(back(p), 0, 0.3 * go(0) * w, 0.05 * go(1) * w); nod(p, 0.12 * go(1) * w, (p.man ? 0.5 : 0.75) * go(0) * w, 0.24 * go(2) * w);
  if (p.man) sink(p, legLong(p) * 0.12 * max(0, sin(t * 8)) * w);
};

const four = (p: Poser) => p.beast && p.arms.length > 1 && p.legs.length > 1 && !!p.head, two = (p: Poser) => p.man && !!p.head;
const HABITS = {
  scratchSide: { long: [2.6, 3.8], free: 1, ok: two, pose: scratchSide }, scratchBelly: { long: [2.4, 3.6], free: 1, ok: two, pose: scratchBelly }, scratchHead: { long: [2, 3], free: 1, ok: two, pose: scratchHead }, scratchEar: { long: [2.6, 3.6], ok: four, pose: scratchEar },
  chaseTail: { long: [3.8, 3.8], clip: 'Running_A', turns: 3, ok: two, pose: chaseTail }, gasBubble: { long: [6, 6], ok: two, pose: gasBubble },
  beatChest: { long: [2.2, 3], free: 2, ok: two, pose: beatChest }, howl: { long: [3.6, 4.6], ok: four, pose: howl }, rearUp: { long: [3.8, 5], ok: four, pose: rearUp }, stretch: { long: [2.8, 3.4], ok: p => four(p) && p.tail.length > 0, pose: stretch },
  shake: { long: [1.3, 1.7], ok: p => p.legs.length > 1 && !!p.trunk && !!p.head, pose: shake }, swish: { long: [2.2, 3.6], ok: p => p.tail.length > 0, pose: swish },
  lieDown: { long: [12, 40], rest: true, ok: four, pose: lieDown },
  sit: { long: [12, 40], rest: true, fire: true, ok: p => two(p) && p.shape.low > p.shape.foot + p.T * 0.07, pose: sit }, warmHands: { long: [4, 6], free: 1, fire: true, ok: two, pose: warmHands }, talk: { long: [5, 9.6], pair: true, ok: two, pose: talk },
  sharpen: { long: [3.6, 5], ok: p => two(p) && p.shape.armed[0] !== p.shape.armed[1], pose: sharpen }, lookAbout: { long: [2.6, 3.8], ok: two, pose: lookAbout },
  lurch: { long: [3, 5], ok: two, pose: lurch }, clawEarth: { long: [2.8, 4], free: 2, ok: two, pose: clawEarth }, rattle: { long: [3.4, 3.4], ok: two, pose: rattle },
  shakeWings: { long: [1.8, 2.2], ok: p => !!p.bone('wing1.L') && !!p.bone('wing2.L'), pose: shakeWings }, cleanLegs: { long: [2.4, 3.8], ok: p => p.fore.length > 1 && !!(p.bone('Head') ?? p.bone('Thorax')), pose: cleanLegs }, claws: { long: [1.8, 2.6], ok: p => !!p.bone('nip.L'), pose: claws },
  hop: { long: [1.8, 2.6], ok: two, pose: hop }, twitch: { long: [2, 3.2], ok: p => !!p.head, pose: twitch },
} satisfies Record<string, Habit>;
export type HabitId = keyof typeof HABITS;
export const HABIT_IDS = Object.keys(HABITS) as HabitId[];
const habit = (id: HabitId): Habit => HABITS[id];

/** Who does what: a kind may be in several rows. A habit named twice is likelier. */
const WHO: [HabitId[], string][] = [
  [['scratchSide', 'scratchSide', 'scratchHead'], 'yeti'],
  [['scratchBelly', 'scratchSide', 'lookAbout'], 'tuskarr'],
  [['scratchSide', 'scratchBelly', 'beatChest', 'beatChest'], 'gorilla silverback'],
  [['scratchBelly', 'scratchBelly', 'scratchSide', 'scratchHead'], 'ogre ogremage hobgoblin furbolg furbolgshaman bogbeast wolvar'],
  [['scratchHead', 'scratchSide'], 'gnoll gnollbrute gnollmystic trogg troggcaster gorloc quilboar lostone kobold'],
  [['chaseTail'], 'kobold'],
  [['gasBubble'], 'seagiant'],
  [['scratchEar', 'shake'], 'wolf worg canyonwolf silvermane fox hyena lynx frostsaber warhound'],
  [['howl', 'howl'], 'wolf worg canyonwolf silvermane'],
  [['rearUp', 'rearUp', 'shake'], 'bearcub bear warbear plaguebear'],
  [['stretch', 'stretch'], 'lion lioness tiger panther lynx frostsaber'],
  [['lieDown'], 'wolf worg canyonwolf silvermane fox hyena lion lioness tiger panther lynx frostsaber stag talbuk ram zhevra'],
  [['swish', 'swish', 'shake'], 'rhinocalf mammothcalf tuskcalf kodo zhevra talbuk stag ram clefthoof elekk mammoth rhino bull thunderlizard giraffe shoveltusk boar warboar helboar plagueboar'],
  [['talk', 'talk', 'lookAbout', 'sit'], 'bandit woodbandit footpad banditmage shadowmage orc orccaster felorc troll trollaxe trollhexer foresttroll foresttrollaxe foresttrollhexer sandtroll sandtrollhexer icetroll icetrollhexer drakkari drakkarioracle diretroll gurubashi '
    + 'gurubashaxe tauren taurencaster ogre ogremage gnoll gnollbrute gnollmystic goblin goblincaster hobgoblin quilboar trogg furbolg vrykul vrykulmaiden vrykulseer ironguard firebinder irondwarf ironrunner crusader inquisitor buccaneer magus fleetdefender scarletinfantry scarletmarksman '
    + 'scarletmedic scarletminer scarletpeasant argent argentpriest cultzealot cultadherent pactwarlock pactenforcer duskzealot duskdoomsayer bloodelf bloodelfcaster durnholde auchenai auchenaipriest broken brokenseer nightelf nightelfdruid gnome necromancer wolvar'],
  [['warmHands', 'sharpen'], 'magus scarletpeasant scarletminer goblin goblincaster necromancer bandit woodbandit footpad orc felorc troll trollaxe foresttroll foresttrollaxe sandtroll icetroll drakkari gurubashi tauren gnoll gnollbrute hobgoblin quilboar vrykul crusader buccaneer scarletinfantry irondwarf ironguard argent durnholde broken'],
  [['lurch', 'lurch'], 'zombie ghoul geist mossflayer mosscannibal patchgolem abomination abomspewer deadfurbolg pusthorror thedamned livingmonstrosity wretched'],
  [['clawEarth', 'clawEarth'], 'ghoul geist'],
  [['rattle'], 'minion guard skelmage archer brute bonyconstruct'],
  [['shakeWings'], 'hippogryph wyvern protodrake'],
  [['cleanLegs'], 'spider spiderlurker tarantula silithid'],
  [['claws', 'claws'], 'crab'],
  [['hop', 'hop', 'scratchHead'], 'imp'],
  [['twitch', 'twitch'], 'murloc tideseer raptor velociraptor strider sailback gryphon'],
  [['hop'], 'murloc'],
];
const habitsBy = new Map<string, HabitId[]>(); for (const [l, who] of WHO) for (const t of who.split(' ')) habitsBy.set(t, [...habitsBy.get(t) ?? [], ...l]);
/** What a boss still does, of what his kind does: nothing that makes light of him. */
const GRAND = new Set<HabitId>(['beatChest', 'howl', 'rearUp', 'stretch', 'shakeWings', 'lookAbout', 'lurch', 'cleanLegs', 'claws']);
export const habitsOf = (type: EnemyType): HabitId[] => isBoss(type) ? (habitsBy.get(GUARDIANS[type as GuardianId]?.base) ?? []).filter(h => GRAND.has(h)) : habitsBy.get(type) ?? [];
/** Whether it lies or sits down when it settles. */
export const settles = (type: EnemyType) => habitsOf(type).some(h => habit(h).rest);
export const HABITUAL = [...habitsBy.keys()];

/** `near`: a resting beast gets up when you're this close (m); `far`: past this nobody sees; `gap`: how long between one and the next (s), `again`: and before it looks again if there was nothing it could do; `settle`: how long it's stood still first; `in`, `out`: how long it takes to take one up and to leave off (s), `drop` when it has to at once;
 *  `beside`: how near another must be to talk to, `fire`: and a fire to sit at (m). */
export const WAYS = { near: 8.5, far: 38, gap: [4, 12], again: 1.2, settle: 0.7, in: 0.5, out: 0.45, drop: 0.16, down: 1.3, beside: 7, fire: 6.5 } as const;

/** One mob's: how it's built for posing (once it's wanted), what it's doing and what it'll do next. */
export interface Ways { id: number; can: HabitId[] | null; list: HabitId[]; poser?: Poser; now?: { id: HabitId; t: number; long: number; k: 0 | 1; n: number; w: number; over: boolean; dropped: boolean; face: number | null }; still: number; wait: number; n: number; yaw: number; posed: boolean }
export const waysOf = (type: EnemyType, id: number): Ways | null => { const list = habitsOf(type); return list.length ? { id, can: null, list, still: 0, wait: 2 + some(id) * WAYS.gap[1] * 0.7, n: id * 13, yaw: 0, posed: false } : null; };

/** What's about it: whether it's left alone and standing, whether it stands in water, how far off you are, how long it'll keep still (s; null: nobody knows), which way a fire is, if one's near (rad), and another of its kind to talk to with the way to it. */
export interface Round { calm: boolean; wet: boolean; away: number; keeps: number | null; fire: number | null; other: () => { ways: Ways; f: Figure; way: number; back: number } | null }

/** The clip it should stand in for what it's doing, if not its own. */
export const clipFor = (h: Ways | null | undefined) => h?.now && !h.now.over ? habit(h.now.id).clip : undefined;
export const busy = (h: Ways | null | undefined) => !!h?.now;
/** Before its clip is stepped on. */
export function unpose(h: Ways) { if (h.posed) { h.poser!.undo(); h.posed = false; } }

const fit = (h: Ways, f: Figure) => { h.poser ??= new Poser(f); return h.can ??= h.list.filter(id => { const x = habit(id), free = 2 - +h.poser!.shape.armed[0] - +h.poser!.shape.armed[1]; return (!x.ok || x.ok(h.poser!)) && (!x.free || free >= x.free); }); };
export function begin(h: Ways, id: HabitId, long: number, face: number | null, k?: 0 | 1, n = h.n) {
  const armed = h.poser!.shape.armed; h.wait = WAYS.gap[0] + some(h.n * 1.7) * (WAYS.gap[1] - WAYS.gap[0]); h.now = { id, t: 0, long, k: k ?? (armed[0] !== armed[1] ? armed[0] ? 1 : 0 : (h.n % 2) as 0 | 1), n, w: 0, over: false, dropped: false, face };
}
/** What it'll do next, if it's to do something now. */
function choose(h: Ways, f: Figure, r: Round) {
  h.n++; h.wait = WAYS.again;
  const can = fit(h, f).filter(id => { const x = habit(id), rests = r.keeps !== null && r.keeps > x.long[0]; return x.rest ? rests && !r.wet && r.away > WAYS.near + 2 : r.keeps === null || r.keeps > x.long[0]; });
  const rest = can.filter(id => habit(id).rest), l = rest.length ? rest : can.filter(id => !habit(id).fire || r.fire !== null); if (!l.length) return; // (keeping still that long, it lies or sits down)
  const id = l[floor(some(h.n) * l.length)], x = habit(id), long = x.rest ? min(x.long[1], r.keeps! - 0.3) : min(r.keeps ?? 99, x.long[0] + some(h.n * 3.1) * (x.long[1] - x.long[0]));
  if (!x.pair) { begin(h, id, long, x.fire ? r.fire : null); return; }
  const o = r.other(); if (!o || o.ways.now || !fit(o.ways, o.f).includes(id)) return;
  begin(h, id, long, o.way, undefined, 0); begin(o.ways, id, long, o.back, undefined, 1);
}

/** After its clip. Gives back how far round to turn it from the way it faces (rad). `facing`: which way that is. */
export function pose(h: Ways, f: Figure, dt: number, facing: number, r: Round): number {
  h.still = r.calm ? h.still + dt : 0; if (h.now && !r.calm) h.now.dropped = h.now.over = true;
  if (!h.now) { h.wait -= dt; if (h.wait <= 0 && h.still > WAYS.settle && r.away < WAYS.far) choose(h, f, r); }
  const a = h.now; if (!a) { h.yaw = 0; return 0; }
  const x = habit(a.id), into = x.rest ? WAYS.down : WAYS.in; a.t += dt; if (a.t > a.long - WAYS.out || x.rest && r.away < WAYS.near) a.over = true;
  a.w = a.over ? a.w - dt / (a.dropped ? WAYS.drop : x.rest ? WAYS.down * 0.7 : WAYS.out) : min(1, a.w + dt / into);
  if (a.w <= 0 && a.over) { h.now = undefined; h.yaw = 0; return 0; }
  const w = a.w * a.w * (3 - 2 * a.w), p = h.poser!; p.begin(); x.pose(p, { t: a.t, w, k: a.k, n: a.n, long: a.long }); p.end(); h.posed = true;
  if (x.turns) { const round = PI * 2 * x.turns * ease(a.t, 0.15, a.long - 1); return h.yaw = a.dropped ? Math.atan2(sin(round), cos(round)) * w : round; }
  if (a.face === null) return h.yaw = 0; let to = a.face - facing; to = Math.atan2(sin(to), cos(to)); return h.yaw = to * w;
}
/** The gas bubble it's let go, if it has: where, in its own space, and how big (m). `popped`: it has just gone. */
export function gasOf(h: Ways, tall: number, dt: number): { at: ReturnType<typeof bubbleAt>; popped: { x: number; y: number; z: number; r: number } | null } | null {
  const a = h.now; if (a?.id !== 'gasBubble') return null; const at = a.dropped ? null : bubbleAt(a.t, tall); return { at, popped: at ? null : bubbleAt(a.t - dt, tall) };
}
