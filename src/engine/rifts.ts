// Nether Rifts (Steve 2026-12-23, 2026-12-24): the end game at level 60. A rift is one dungeon (`isRift` in maps): you step
// out among its mobs, fill the bar by killing enough of them, and the dungeon's own boss comes, its guardian; he's down,
// and a portal takes you home (sim.ts runs it; the numbers are RIFT in tuning.ts). This file finds where in a dungeon you
// step out.
import { rand } from './rng';
import type { SetTier } from './loot';
import { inTown } from './town';
import { PASSIVE, PLAYER, RIFT, RIFT_LOOT, type EnemyType } from './tuning';
import type { Vec } from './types';
import { CELL, standable, type Zone } from './world';

/** Where you step out in a dungeon and which way you face. `slots`: the camps' packs within RIFT.reach m of walking. */
export interface RiftSpot { at: Vec; face: number; slots: number }

const DIRS = [[1, 0], [-1, 0], [0, 1], [0, -1]] as const;
const mid = (cx: number, cz: number): Vec => ({ x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL });
const cellOf = (p: Vec) => [Math.floor(p.x / CELL), Math.floor(p.z / CELL)] as const;
const fightable = (t: EnemyType) => !PASSIVE.includes(t);
/** Open ground all round a spot, `r` m out. */
const roomy = (z: Zone, p: Vec, r: number) => standable(z, p) && Array.from({ length: 8 }, (_, k) => k * Math.PI / 4).every(a => standable(z, { x: p.x + Math.sin(a) * r, z: p.z + Math.cos(a) * r }));

/** How far (m) each cell is on foot from `from`, out to `max` m. */
function walk(z: Zone, from: Vec, max: number): Map<string, number> {
  const [sx, sz] = cellOf(from), far = new Map([[`${sx},${sz}`, 0]]);
  let edge: [number, number][] = [[sx, sz]];
  for (let d = CELL; d <= max && edge.length; d += CELL) {
    const next: [number, number][] = [];
    for (const [x, zz] of edge) for (const [dx, dz] of DIRS) {
      const k = `${x + dx},${zz + dz}`;
      if (far.has(k)) continue;
      const a = mid(x, zz), b = mid(x + dx, zz + dz);
      if (!standable(z, b) || !standable(z, { x: (a.x + b.x) / 2, z: (a.z + b.z) / 2 })) continue;
      far.set(k, d); next.push([x + dx, zz + dz]);
    }
    edge = next;
  }
  return far;
}

/** Where a rift puts you in a zone, drawn from `seed`: the best of RIFT.tries places (more, till one has a bar's worth) for mobs to fight close by, clear of
 *  its camps and of the one at its way in. */
export function riftSpot(z: Zone, seed: number): RiftSpot {
  let s = seed | 0; const r = () => { let v: number; [v, s] = rand(s); return v; };
  const camps = z.camps.filter(c => !c.boss && c.enemies.some(fightable));
  const clear = (p: Vec, m: number) => z.camps.every(c => Math.hypot(c.x - p.x, c.z - p.z) >= m);
  const outside = (p: Vec) => !(z.town && (inTown(z.town, p) || Math.hypot(z.town.x - p.x, z.town.z - p.z) < RIFT.town));
  let best: RiftSpot | null = null;
  for (let n = 0; n < RIFT.tries * 6 && (n < RIFT.tries || !best || best.slots * RIFT.pack < RIFT.need); n++) {
    // (By one of its camps, a little way off it: never out where nothing lives.)
    const c = camps[Math.floor(r() * camps.length)], turn = r() * 6.28;
    let at: Vec | null = null;
    for (let k = 0; k < 24 && !at; k++) {
      const d = RIFT.clear + 1 + (k >> 3) * 4, a = turn + k * 0.8, p = mid(...cellOf({ x: c.x + Math.sin(a) * d, z: c.z + Math.cos(a) * d }));
      if (roomy(z, p, PLAYER.radius + 0.6) && clear(p, RIFT.clear) && outside(p)) at = p;
    }
    if (!at) continue;
    const far = walk(z, at, RIFT.reach), near = camps.filter(c => far.has(cellOf(c).join(','))).map(c => ({ c, d: far.get(cellOf(c).join(','))! }));
    const slots = near.reduce((n, { c }) => n + c.enemies.filter(fightable).length, 0);
    if (best && slots <= best.slots) continue;
    // (Facing the nearest of them.)
    const first = near.sort((a, b) => a.d - b.d)[0]?.c ?? at;
    best = { at, face: Math.atan2(first.x - at.x, first.z - at.z), slots };
  }
  if (best) return best;
  return { at: { ...z.flight.land }, face: 0, slots: 0 }; // (nowhere will do: at its way in)
}

/** The set a rift this hard gives pieces of, and how often its guardian leaves one (RIFT_LOOT). */
export const riftSet = (tier: number): { set: SetTier; chance: number } => {
  const L = RIFT_LOOT, set = L.from.filter(f => tier >= f).length, k = set - 1; // (Tier 0 is found outside: loot.ts)
  return { set: set as SetTier, chance: Math.min(L.most, L.set[k] + L.setStep * (tier - L.from[k])) };
};
/** How many times the health of a mob outside a tier's have, and how many times as hard they hit. */
const grown = ([a, b, c, d]: readonly [number, number, number, number], tier: number) => a ** (Math.min(tier, RIFT.steep) - 1) * b ** Math.max(0, Math.min(tier, RIFT.late) - RIFT.steep) * c ** Math.max(0, Math.min(tier, RIFT.far) - RIFT.late) * d ** Math.max(0, tier - RIFT.far);
export const riftHealth = (tier: number) => grown(RIFT.hp, tier);
export const riftBlow = (tier: number) => grown(RIFT.hit, tier);
/** The tiers its loose loot goes by (epics, blues and coin): slower past RIFT.late. */
export const riftLootTier = (tier: number) => Math.min(tier, RIFT.late) + Math.max(0, tier - RIFT.late) * RIFT_LOOT.late;
/** How often one of its guardian's rares is an epic instead. */
export const riftEpic = (tier: number) => Math.min(1, RIFT_LOOT.epic + RIFT_LOOT.epicStep * (riftLootTier(tier) - 1));

/** The bar filled by a kill: a whole pack is worth RIFT.pack whatever its size at your level, a rare elite RIFT.rare, a
 *  beast that leaves you be RIFT.passive. */
export const riftWorth = (type: EnemyType, size: number, rare: boolean) => rare ? RIFT.rare : !fightable(type) ? RIFT.passive : RIFT.pack / Math.max(1, size);
