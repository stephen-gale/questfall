// Treasure chests (Steve, 2026-12-18: "Have a chance of chests spawning in certain places. When one is opened there
// will be a cooldown and then it will spawn at another predetermined location. These will contain one green or blue
// item"). Each wild zone has CHEST.spots set places, the same every visit (the zone's one fixed map): where its
// WoW map has them (`ZoneMap.chests`), off the roads, the water, the landmarks, the boss's lair, the
// roads and the settlement, kept well apart. Which of them has a chest just now is the character's (State.chests).
import { rand } from './rng';
import { CHEST } from './tuning';
import { inTown } from './town';
import type { Vec } from './types';
import { CELL, cellProps, girthOf, nearRoad, obstaclesNear, townsIn, zone } from './world';

const memo = new Map<number, Vec[]>(); // (by the zone's seed: its scenery, which they keep clear of, is the character's)

/** A zone's chest spots (none in the city). */
export function chestSpots(seed: number): Vec[] {
  const had = memo.get(seed);
  if (had) return had;
  const z = zone(seed), cave = z.dungeons[0], out: Vec[] = [];
  if (z.kind === 'town' || !cave) { memo.set(seed, out); return out; }
  const key = (p: Vec) => `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`;
  const towns = townsIn(z), lair = Object.values(z.lairs)[0];
  const ok = (p: Vec) => {
    const k = key(p);
    if (!cave.open.has(k) || cave.lava.has(k) || cave.water.has(k) || cave.built.has(k) || z.siteClear?.has(k)) return false;
    if (nearRoad(cave.road, p)) return false;
    if (towns.some(t => inTown(t, p, 14))) return false;
    if ((z.marks ?? []).some(m => Math.hypot(m.x - p.x, m.z - p.z) < m.r + 4)) return false;
    if (lair && Math.hypot(lair.x - p.x, lair.z - p.z) < 16) return false;
    // (Room round it: nothing solid within reach, and every cell round it open, so it stands clear and can be walked up to.)
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) if (!cave.open.has(`${Math.floor(p.x / CELL) + i},${Math.floor(p.z / CELL) + j}`)) return false;
    if (!obstaclesNear(seed, p.x, p.z).every(o => Math.hypot(o.x - p.x, o.z - p.z) > o.r + 1.6)) return false;
    // (Nor in what you can walk through: a stump, a trunk, a big fern.)
    const cx = Math.floor(p.x / CELL), cz = Math.floor(p.z / CELL);
    for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) if (cellProps(seed, cx + i, cz + j).some(o => { const g = girthOf(o); return g > 0.25 && Math.hypot(o.x - p.x, o.z - p.z) < g + 0.9; })) return false;
    return true;
  };
  // Each of the map's spots (WoW's own chests there), or the clear ground nearest it.
  let s = (seed ^ 0x2c1b3c6d) >>> 0;
  const r = () => { let v: number; [v, s] = rand(s); return v; };
  const near: Vec[] = [];
  for (const mid of cave.chests) for (let n = 0; n < 40; n++) {
    const a = r() * Math.PI * 2, d = n < 1 ? 0 : 2 + r() * 14, p = { x: mid.x + Math.cos(a) * d, z: mid.z + Math.sin(a) * d };
    if (ok(p)) { near.push(p); break; }
  }
  // As far apart as they'll go: each next the one furthest from those chosen (the first the one furthest from the settlement).
  const from = z.town ? { x: z.town.x, z: z.town.z } : z.start;
  const gap = (p: Vec) => Math.min(...(out.length ? out : [from]).map(o => Math.hypot(o.x - p.x, o.z - p.z)));
  while (out.length < CHEST.spots && near.length) {
    near.sort((a, b) => gap(b) - gap(a));
    if (out.length && gap(near[0]) < CHEST.gap) break;
    out.push(near.shift()!);
  }
  memo.set(seed, out);
  return out;
}
