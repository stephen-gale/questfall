// WoW's well-known people out in the zones (Steve 2026-12-30) and inside the dungeons and raids (2026-12-31; docs/zone-people.md): each where WoW has them, or on the nearest free ground to it. Only for
// show, like the cities' own (cityPeople.ts): nobody aims at them, they give nothing, and no name is ever shown. Who and where: zonePeopleList.ts.
import { footprint } from './town';
import { sideOf } from './sides';
import type { Vec } from './types';
import { CELL, collide, nearRoad, obstaclesNear, runSeed, standable, townsIn, zone, zoneKind, type ZoneKind } from './world';
import { ZONE_PEOPLE } from './zonePeopleList';

export interface Well { name: string; at: Vec; face: number; want: Vec }
/** How far from their spot they may be put (m), how close to anything solid, to each other, to the townsfolk and to where you land they may stand; what
 *  standing north of it (behind whatever they'd stand before) or in water counts for, and how wide the biggest of them are. */
export const STAND = { far: 26, shore: 120, room: 0.55, apart: 1.7, folk: 1.4, land: 3, board: 2.6, camp: 4, step: 0.5, north: 0.6, wet: 24, road: 0.8, hid: 5, post: 1.2, bough: 3 };
/** The giants and dragons among them: how much room each wants (m). */
export const GREAT: Record<string, number> = { Ysera: 3.2, Nozdormu: 2.4, Anachronos: 2.4, 'King Jokkum': 1.8, Thorim: 1.8, 'Avatar of Freya': 1.5, Onu: 1.8, 'The Lich King': 1.1, 'Keeper Remulos': 1.2, 'Kilix the Unraveler': 1.4 };

const hides = (o: Vec, r: number, p: Vec, tall = 2.2, wide = 0.5) => o.z > p.z && o.z - p.z < r + tall && Math.abs(o.x - p.x) < r + wide;
const kept = new Map<number, Well[]>();
/** Everyone well known who stands in a zone or a dungeon, for the side whose world it is (some wait only for their own). */
export function wellKnown(seed: number): Well[] {
  const had = kept.get(seed);
  if (had) return had;
  const mine = sideOf(runSeed(seed)), list = (ZONE_PEOPLE[zoneKind(seed) as ZoneKind] ?? []).filter(p => !p[4] || p[4] === mine), out: Well[] = [];
  if (list.length) {
    const z = zone(seed), cave = z.dungeons[0], towns = townsIn(z);
    const still = towns.flatMap(t => t.folk.filter(f => !f.walk).map(f => f.at)), keep: [Vec, number][] = [[z.start, STAND.land], [z.flight.at, 2], ...(z.flight.roost ? [[z.flight.roost.at, 2.6] as [Vec, number]] : []), ...towns.flatMap(t => (t.board ? [[t.board, STAND.board] as [Vec, number]] : [])), ...z.camps.filter(c => c.enemies.length).map(c => [c, STAND.camp] as [Vec, number])];
    const to = (a: Vec, b: Vec) => Math.hypot(a.x - b.x, a.z - b.z);
    // (The houses' own ground, wider than what's solid of them: nobody's put under the eaves.)
    const houses = towns.flatMap(t => t.pieces.filter(p => p.r > 1.5).map(p => ({ at: p as Vec, r: Math.max(p.r, ...(footprint(p.kind) ?? [])) })));
    for (const [name, x, y, face] of list) {
      const want = { x: (cave.box.cx0 + x) * CELL, z: (cave.box.cz0 + y) * CELL }, wide = GREAT[name] ?? STAND.room;
      const free = (p: Vec) => {
        if (!standable(z, p) || out.some(o => to(o.at, p) < STAND.apart + wide + (GREAT[o.name] ?? STAND.room) - 2 * STAND.room) || still.some(q => to(q, p) < STAND.folk + wide - STAND.room) || keep.some(([q, r]) => to(q, p) < r + wide - STAND.room)) return false;
        const q = { ...p }; collide(seed, q, wide); if (to(p, q) > 0.02) return false;
        return obstaclesNear(seed, p.x, p.z).every(o => to(o, p) > o.r + wide);
      };
      // (Seen from the south: not tucked in behind a board, a well or a wall.)
      const behind = (p: Vec) => towns.some(t => t.board && hides(t.board, 1.6, p, 5)) || obstaclesNear(seed, p.x, p.z).some(o => (o.kind === '_block' ? o.r > 0.5 && hides(o, o.r, p, 3.6, 1) : o.r > 0.9 && hides(o, o.r, p)));
      // (Nor under a tree's boughs, nor a tower's floor: between the posts of anything built.)
      const under = (p: Vec) => { let c = 0; for (const o of obstaclesNear(seed, p.x, p.z)) { const d = to(o, p) - o.r; if (o.kind === '_block' ? d < 1.7 : /tree|pine|oak|birch|maple|palm|willow/.test(o.kind) && d < 2.6) c += o.kind === '_block' ? STAND.post : STAND.bough; } return Math.min(c, 4.5); };
      let best: Vec | null = null, least = Infinity;
      // (Whose island lies out at sea, where nobody can go, stands on the shore nearest it.)
      for (let d = 0; d <= (best || d <= STAND.far ? STAND.far : STAND.shore) && d < least; d += d < STAND.far ? STAND.step : 2) for (let k = 0, n = Math.max(1, Math.round(d * 6)); k < n; k++) {
        const a = k / n * Math.PI * 2, p = { x: want.x + Math.sin(a) * d, z: want.z + Math.cos(a) * d };
        const cost = d + (behind(p) ? STAND.hid : 0) + Math.max(0, want.z - p.z) * STAND.north + (cave.water.has(`${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`) ? STAND.wet : 0) + (nearRoad(cave.road, p, 0.6) ? STAND.road : 0) + under(p) + (houses.some(h => to(h.at, p) < h.r + 0.3) ? 3 : 0);
        if (cost < least && free(p)) { best = p; least = cost; }
      }
      if (best) out.push({ name, at: best, face, want });
    }
  }
  if (kept.size > 4) kept.delete(kept.keys().next().value!);
  kept.set(seed, out);
  return out;
}
