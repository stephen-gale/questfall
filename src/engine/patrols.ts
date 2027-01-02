// Patrols (Steve 2026-12-27: "Have mobs patrol like in wow"). Most mobs keep about their spot; some walk a beat, there and back, at a
// walk, two abreast if there are several, stopping a moment at each end. Set upon, they fight, and afterwards go back to
// where they left off and carry on. Here: who does and where (`patrolOf`), and where on it each of them walks (`placeOn`);
// how far along they are is the camp's (`CampState.walk`), moved on by `march` (sim.ts). Numbers: PATROL (tuning.ts).
import { contactAt } from './errands';
import { riftSpot } from './packs';
import { rand } from './rng';
import { inTown } from './town';
import { ENEMIES, lives, NODE, PASSIVE, PATROL, ROOMY, strollOf } from './tuning';
import type { Vec } from './types';
import { CELL, cellProps, nearRoad, standable, type CampDef, type Zone } from './world';

/** A beat: its points, how far along each is (m), and the pack's spacing (`side` of the line, `row` behind). */
export interface Patrol { pts: Vec[]; far: number[]; long: number; speed: number; side: number; row: number; post: number } // (post: how far along its own spot is)

const ROUND = Array.from({ length: 8 }, (_, k) => [Math.sin(k * Math.PI / 4), Math.cos(k * Math.PI / 4)]);
const gap = (a: Vec, b: Vec) => Math.hypot(a.x - b.x, a.z - b.z);
const beats = new WeakMap<Zone, Map<string, Patrol | null>>();

/** The beat a camp walks, if it does. A `rare` elite always does where there's room. */
export function patrolOf(z: Zone, seed: number, def: CampDef, rare = false): Patrol | null {
  let mine = beats.get(z); if (!mine) beats.set(z, mine = new Map());
  const key = `${def.id}${rare ? 'r' : ''}`, hit = mine.get(key);
  if (hit !== undefined) return hit;
  const p = walks(z, def, rare) ? layBeat(z, seed, def) : null;
  mine.set(key, p);
  return p;
}
/** A camp's own dice, the same for everyone (as the zones' layouts are). */
const diceOf = (def: CampDef) => { let s = Math.imul(def.id + 7, 0x9e3779b1) | 0; return () => { let v: number; [v, s] = rand(s); return v; }; };

function walks(z: Zone, def: CampDef, rare: boolean): boolean {
  const t = def.enemies[0], d = ENEMIES[t], cave = z.dungeons[0];
  if (!cave || def.boss || def.held || def.who || def.enemies.length !== 1 || PASSIVE.includes(t) || d.rooted || !d.speed) return false;
  const r = diceOf(def); r();
  return rare || r() < (cave.dungeon ? PATROL.share.deep : lives(t) === 'alone' ? PATROL.share.alone : PATROL.share.folk);
}

/** The ground looked over: both ways out from its spot, leg by leg, bending a little and round what's in the way; the longest there's room for. */
function layBeat(z: Zone, seed: number, def: CampDef): Patrol | null {
  const cave = z.dungeons[0], deep = !!cave.dungeon, d = ENEMIES[def.enemies[0]], arm = deep ? PATROL.arm.deep : PATROL.arm.out;
  const alone = !deep && lives(def.enemies[0]) === 'alone', side = alone ? 0 : Math.max(0.8, d.radius + 0.25), row = Math.max(1.7, d.radius * 2 + 0.5), wide = side + d.radius + 0.1;
  const cell = (p: Vec) => `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`, home = cell(def);
  const reach = arm + 4, near = (p: Vec, m: number) => gap(p, def) < reach + m, C = Math.ceil(reach / CELL) + 1, c0 = Math.floor(def.x / CELL), c1 = Math.floor(def.z / CELL);
  // Everything it must keep clear of, gathered once.
  const shun: { x: number; z: number; r: number }[] = [
    ...z.camps.filter(c => c !== def && near(c, 20)).map(c => ({ x: c.x, z: c.z, r: c.boss ? PATROL.boss : ROOMY.in.has(z.kind) ? ROOMY.walk : PATROL.apart })),
    ...Object.values(z.lairs).map(l => ({ x: l.x, z: l.z, r: PATROL.boss })),
    ...(deep ? [{ ...riftSpot(z).at, r: PATROL.door }] : (z.marks ?? []).filter(m => m.kind !== 'outpost' && near(m, m.r + 30)).map(m => ({ ...contactAt(seed, m.kind), r: NODE.safe }))),
  ].filter(o => near(o, o.r));
  for (let i = -C; i <= C; i++) for (let j = -C; j <= C; j++) for (const o of cellProps(seed, c0 + i, c1 + j)) if (o.r > 0) shun.push({ x: o.x, z: o.z, r: o.r + wide });
  const free = (p: Vec) => {
    const k = cell(p);
    if (cave.lava.has(k) || cave.built.has(k) || z.siteClear?.has(k) || cave.water.has(k) !== cave.water.has(home) || !!cave.farm?.cells.has(k) !== !!cave.farm?.cells.has(home)) return false;
    if (z.town && inTown(z.town, p, PATROL.town) || z.rival && inTown(z.rival, p, PATROL.town) || !deep && nearRoad(cave.road, p)) return false;
    if (shun.some(o => Math.abs(o.x - p.x) < o.r && Math.abs(o.z - p.z) < o.r && gap(o, p) < o.r)) return false;
    return standable(z, p) && ROUND.every(([x, zz]) => standable(z, { x: p.x + x * wide, z: p.z + zz * wide }));
  };
  const open = (a: Vec, b: Vec) => { const n = Math.ceil(gap(a, b) / 0.8); for (let k = 1; k <= n; k++) if (!free({ x: a.x + (b.x - a.x) * k / n, z: a.z + (b.z - a.z) * k / n })) return false; return true; };
  const post = { x: def.x, z: def.z };
  if (!free(post)) return null;
  const r = diceOf(def), turn = r() * Math.PI * 2;
  const out = (a: number): Vec[] => {
    const way: Vec[] = [];
    for (let at = post, left = arm; left > 0; left -= PATROL.leg) {
      const lean = (r() - 0.5) * PATROL.bend;
      const next = [0, 0.4, -0.4, 0.8, -0.8, 1.2, -1.2].map(b => a + (way.length ? lean : 0) + b).map(h => ({ h, p: { x: at.x + Math.sin(h) * PATROL.leg, z: at.z + Math.cos(h) * PATROL.leg } })).find(o => open(at, o.p));
      if (!next) break;
      way.push(at = next.p); a = next.h;
    }
    return way;
  };
  let best: Vec[] = [];
  for (let k = 0; k < 8 && (best.length - 1) * PATROL.leg < arm * 2 - 0.1; k++) {
    const a = turn + k * Math.PI / 8, one = out(a), two = out(a + Math.PI), pts = [...one.reverse(), post, ...two];
    // (Never doubling back on itself: its ends well apart.)
    if (pts.length > best.length && gap(pts[0], pts[pts.length - 1]) > (pts.length - 1) * PATROL.leg * 0.5) best = pts;
  }
  if ((best.length - 1) * PATROL.leg < PATROL.least) return null;
  // Its corners rounded off, where there's room to cut them.
  for (let n = 0; n < 2; n++) {
    const soft = [best[0], ...best.slice(1).flatMap((b, k) => { const a = best[k]; return [0.25, 0.75].map(u => ({ x: a.x + (b.x - a.x) * u, z: a.z + (b.z - a.z) * u })); }), best[best.length - 1]];
    if (soft.every((p, k) => !k || open(soft[k - 1], p))) best = soft;
  }
  const far = [0]; for (let k = 1; k < best.length; k++) far.push(far[k - 1] + gap(best[k - 1], best[k]));
  return { pts: best, far, long: far[far.length - 1], speed: Math.min(strollOf(def.enemies[0]), d.speed * 0.7), side, row, post: far[best.reduce((n, p, k) => (gap(p, def) < gap(best[n], def) ? k : n), 0)] };
}

/** Once there and back, m, each end's stop counted as the ground they'd have covered. */
export const roundOf = (p: Patrol) => (p.long + PATROL.stop * p.speed) * 2;
/** How far along the beat its head is, `walk` m into the round, and which way it's going. */
function headOf(p: Patrol, walk: number): { at: number; on: 1 | -1 } {
  const half = roundOf(p) / 2, w = ((walk % (half * 2)) + half * 2) % (half * 2);
  return w < half ? { at: Math.min(w, p.long), on: 1 } : { at: Math.max(0, p.long - (w - half)), on: -1 };
}
/** Where the `k`th of `n` walks, and which way he faces. */
export function placeOn(p: Patrol, walk: number, k = 0, n = 1): Vec & { face: number } {
  const { at, on } = headOf(p, walk), m = Math.max(0, Math.min(p.long, at - on * Math.floor(k / 2) * p.row));
  let i = 1; while (i < p.far.length - 1 && p.far[i] < m) i++;
  const a = p.pts[i - 1], b = p.pts[i], d = p.far[i] - p.far[i - 1] || 1, u = (m - p.far[i - 1]) / d, x = (b.x - a.x) / d, z = (b.z - a.z) / d;
  // (Two abreast; one left over at the back walks in the middle.)
  const off = k === n - 1 && k % 2 === 0 ? 0 : (k % 2 ? 1 : -1) * p.side;
  return { x: a.x + (b.x - a.x) * u + z * off, z: a.z + (b.z - a.z) * u - x * off, face: Math.atan2(x * on, z * on) };
}
