// Where veins, herbs and fishing pools are (professions.ts; off until PROFESSIONS.on): set places in each open zone, the same every
// visit as the chests' are (chests.ts), clear of the roads, the settlement, the landmarks and the boss's lair; pools in its
// shallows. Which have been picked lately is the character's (State.picked).
import { rand } from './rng';
import { PROFESSIONS } from './tuning';
import type { Vec } from './types';
import { isRift } from './maps';
import { CELL, cellProps, nearRoad, obstaclesNear, tarOf, zone } from './world';

export type NodeKind = 'ore' | 'herb' | 'fish';
export interface GatherSpot { kind: NodeKind; x: number; z: number }
const memo = new Map<number, GatherSpot[]>();

/** A zone's veins, herbs and pools (none in the city, a dungeon or a raid). */
export function gatherSpots(seed: number): GatherSpot[] {
  const had = memo.get(seed);
  if (had) return had;
  const z = zone(seed), cave = z.dungeons[0], out: GatherSpot[] = [];
  if (memo.size > 8) memo.clear();
  memo.set(seed, out);
  if (z.kind === 'town' || !cave || isRift(z.kind)) return out;
  const t = z.town, lair = Object.values(z.lairs)[0], tar = tarOf(cave);
  const clear = (p: Vec) => !(t && Math.abs(p.x - t.x) < t.wide / 2 + 14 && Math.abs(p.z - t.z) < t.deep / 2 + 14)
    && !(z.marks ?? []).some(m => Math.hypot(m.x - p.x, m.z - p.z) < m.r + 3) && !(lair && Math.hypot(lair.x - p.x, lair.z - p.z) < 14)
    && !cave.chests.some(c => Math.hypot(c.x - p.x, c.z - p.z) < 6);
  const land = (k: string, cx: number, cz: number, p: Vec) => {
    if (cave.lava.has(k) || cave.water.has(k) || cave.built.has(k) || z.siteClear?.has(k) || nearRoad(cave.road, p)) return false;
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) if (!cave.open.has(`${cx + i},${cz + j}`)) return false; // (out of the rock, so it can be walked up to)
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) if (cellProps(seed, cx + i, cz + j).some(o => !o.r && /log|stump|trunk/.test(o.kind) && Math.hypot(o.x - p.x, o.z - p.z) < 3.2)) return false; // (nor through a fallen log)
    return obstaclesNear(seed, p.x, p.z).every(o => Math.hypot(o.x - p.x, o.z - p.z) > o.r + 1.1);
  };
  /** Rock within a few cells: where a vein is found first. */
  const byRock = (cx: number, cz: number) => { for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) if (!cave.open.has(`${cx + i},${cz + j}`) && !cave.lava.has(`${cx + i},${cz + j}`)) return true; return false; };
  let s = (seed ^ 0x51ed270b) >>> 0;
  const r = () => { let v: number; [v, s] = rand(s); return v; };
  const cells = [...cave.open], wet = cells.filter(k => cave.water.has(k) && !tar.has(k));
  for (const kind of ['ore', 'herb', 'fish'] as const) {
    const from = kind === 'fish' ? wet : cells, most = PROFESSIONS.spots[kind];
    for (let n = 0, have = 0; n < 900 && have < most && from.length; n++) {
      const k = from[Math.floor(r() * from.length)], [cx, cz] = k.split(',').map(Number), p = { x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL };
      if (!clear(p) || out.some(o => Math.hypot(o.x - p.x, o.z - p.z) < PROFESSIONS.gap)) continue;
      if (kind !== 'fish' && !land(k, cx, cz, p) || kind === 'ore' && n < 600 && !byRock(cx, cz)) continue;
      out.push({ kind, ...p }); have++;
    }
  }
  return out;
}
