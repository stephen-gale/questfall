// What stands by WoW's roads and has no name on any map, found a place by the zone as it's laid out (Steve, 2026-12-28: "Any other similar
// structures that would have been missed?" "Yes all"): a graveyard outside each town, where Release Spirit puts you, and signposts where
// roads part. What each is like in WoW, and which zones have which: docs/wayside.md. No numbers are drawn here, so nothing else moves.
import type { ZoneId } from './maps/zones';
import type { Vec } from './types';

const CELL = 4;
/** A graveyard: its middle, how it's turned, and where a ghost rises in it (before the Spirit Healer, `healer`). */
export interface Graveyard { x: number; z: number; rot: number; at: Vec; healer: Vec; model: string }
/** A signpost: where, which kind, and the way each of its arms points. */
export interface Sign { x: number; z: number; stone: boolean; arms: number[] }

/** How far (m) round a graveyard's middle is its own ground; how far from its town's gate it may be, and how far from a camp or a landmark it keeps. */
export const YARD = { r: 6.2, near: 14, far: 90, camp: 15, turn: 0.55 };
/** Its solid pieces, as measured by scripts/blender/solid.py ([x, z towards its front, radius]). */
export const YARD_SOLID: Record<string, [number, number, number][]> = {
  lm_graveyard: [[4.1, -0.5, 0.6], [-4.7, 1.1, 0.6], [-4.1, -0.9, 0.6], [4.7, 1.1, 0.6], [-3.5, -1.9, 0.4], [-2.9, -2.5, 0.4], [-2.1, -2.9, 0.4], [2.1, -2.9, 0.4], [2.9, -2.5, 0.4], [3.5, -1.9, 0.4], [-4.7, -0.1, 0.4], [4.7, -0.1, 0.4], [-1.3, -3.1, 0.4], [-0.5, -3.3, 0.4], [0.3, -3.3, 0.4], [1.1, -3.3, 0.4],
    [-2.6, 1.95, 0.35], [-0.95, 1.45, 0.35], [0.95, 1.45, 0.35], [2.6, 1.95, 0.35], [-1.75, -0.85, 0.35], [1.75, -0.85, 0.35], [3.0, -0.15, 0.35], [-3.0, -0.15, 0.35]],
  lm_graveyard_wild: [[-4.7, 0.7, 0.4], [4.7, 0.7, 0.4], [-4.5, -0.1, 0.4], [4.5, -0.1, 0.4], [-4.3, -0.9, 0.4], [4.3, -0.9, 0.4], [-3.7, -1.5, 0.4], [3.7, -1.5, 0.4], [-3.3, -2.1, 0.4], [3.3, -2.1, 0.4], [-2.7, -2.5, 0.4], [2.3, -2.7, 0.4], [-1.9, -2.9, 0.4], [-1.1, -3.1, 0.4], [-0.1, -3.3, 0.4], [1.3, -3.1, 0.4], [-3.4, 4.2, 0.8],
    [-2.6, 1.95, 0.35], [-0.95, 1.45, 0.35], [0.95, 1.45, 0.35], [2.6, 1.95, 0.35], [-1.75, -0.85, 0.35], [1.75, -0.85, 0.35], [3.0, -0.15, 0.35], [-3.0, -0.15, 0.35]],
};
/** Zones whose dead lie in the trappers' way, heaps of earth inside a fence of logs. */
const WILD = new Set<string>(['grizzly']);

/** What's asked of the zone's ground: whether a cell is open, dry and nobody's; whether it's road. */
export interface Ground { free: (key: string) => boolean; road: Set<string>; walk: (key: string) => boolean }

/** The nearest clear ground to a town's gate that a graveyard fits on, with a way to it on foot; none if there's no room. */
export function graveyardBy(kind: ZoneId, gate: Vec, g: Ground, away: { x: number; z: number; r: number }[], far = YARD.far): Graveyard | undefined {
  const steps = [[1, 0], [-1, 0], [0, 1], [0, -1]], from: [number, number] = [Math.floor(gate.x / CELL), Math.floor(gate.z / CELL)], seen = new Map([[`${from}`, 0]]), todo = [from];
  const roads = [...g.road].map(k => k.split(',').map(Number)).filter(([x, z]) => Math.hypot(x - from[0], z - from[1]) * CELL < far + 20);
  let best: { x: number; z: number; cost: number } | undefined;
  for (const [cx, cz] of todo) {
    const d = seen.get(`${cx},${cz}`)! + 1;
    for (const [i, j] of steps) { const n = `${cx + i},${cz + j}`; if (!seen.has(n) && d * CELL < far && (g.walk(n) || d < 4)) { seen.set(n, d); todo.push([cx + i, cz + j]); } }
    const x = (cx + 0.5) * CELL, z = (cz + 0.5) * CELL, off = Math.hypot(x - gate.x, z - gate.z);
    if (off < YARD.near || (best && off >= best.cost)) continue;
    let ok = true;
    for (let i = -2; ok && i <= 2; i++) for (let j = -2; ok && j <= 2; j++) if (Math.abs(i) + Math.abs(j) < 4) ok = g.free(`${cx + i},${cz + j}`);
    if (!ok || away.some(q => Math.hypot(q.x - x, q.z - z) < q.r)) continue;
    // (By the road, as WoW's are: a stretch away from it counts as twice as far.)
    const road = roads.reduce((b, [i, j]) => Math.min(b, Math.hypot(i - cx, j - cz) * CELL), 40), cost = off + Math.max(0, road - 14);
    if (!best || cost < best.cost) best = { x, z, cost };
  }
  if (!best) return undefined;
  const { x, z } = best, model = WILD.has(kind) ? 'lm_graveyard_wild' : 'lm_graveyard', near = roads.sort((a, b) => Math.hypot(a[0] * CELL - x, a[1] * CELL - z) - Math.hypot(b[0] * CELL - x, b[1] * CELL - z))[0];
  // (Its open side to the road, but never its back to the camera.)
  const to = near ? Math.atan2((near[0] + 0.5) * CELL - x, (near[1] + 0.5) * CELL - z) : 0, rot = Math.max(-YARD.turn, Math.min(YARD.turn, to));
  const put = (a: number, b: number): Vec => ({ x: x + a * Math.cos(rot) + b * Math.sin(rot), z: z - a * Math.sin(rot) + b * Math.cos(rot) });
  return { x, z, rot, model, healer: put(0, -1.6), at: put(0, 0.4) };
}

/** The dungeons that have them in WoW, by hand, in cells of their plans: graveyards and how each is turned (degrees), signposts and which way each arm points (0 south, 90 east). Old Hillsbrad has
 *  Southshore's and Tarren Mill's, and the same boards at its crossroads as Hillsbrad has now. The lifts (and Ulduar's tram): the model, where, and how it's turned; how far round it is kept clear (m). */
export const IN_DUNGEONS: Partial<Record<ZoneId, { graveyards?: [number, number, number][]; signs?: [number, number, ...number[]][]; lifts?: [string, number, number, number, number][] }>> = {
  oldhillsbrad: { graveyards: [[30.5, 118.5, -20], [82.5, 40.5, -25]], signs: [[55.5, 70.2, 45, 180, -45], [80.5, 98.5, 90, 0, -45]] },
  gnomeregan: { lifts: [['dg_gno_lift', 101.5, 15.5, 90, 7]] },
  serpentshrine: { lifts: [['dg_ssc_lift', 10.6, 91, 0, 8]] },
  icecrowncitadel: { lifts: [['dg_icc_lift', 138, 96, 0, 10],
    // (The gunships' guns facing each other over their rails, and the rocket packs at each end of the way across: `DECKS`, encounters.ts.)
    ...[42.8, 45.2, 47.6].flatMap((y): [string, number, number, number, number][] => [['dg_icc_gunrow', 31.9, y, 90, 5], ['dg_icc_gunrow', 36.1, y, -90, 4]]), ['dg_icc_rocketpacks', 31.2, 51.4, 180, 6], ['dg_icc_rocketpacks', 36.8, 51.4, 180, 6]] },
  ulduar: { lifts: [['dg_ulr_tramcar', 23.2, 31.6, 0, 7]] },
};

/** Who puts up signposts: the Alliance's and the Forsaken's old roads arrowed boards on a post, the dwarves' a carved block of stone. (Not in the Night Elves' lands, nor the wilds.) */
const WOOD = new Set<string>(['plains', 'westfall', 'redridge', 'haunted', 'arathi', 'hillsbrad', 'alterac', 'tirisfal', 'silverpine', 'plague', 'epl', 'barrens', 'dustwallow']), STONE = new Set<string>(['dunmorogh', 'lochmodan', 'wetlands']);
export const SIGNS = { most: 3, apart: 90, ring: 3, reach: 5 };

/** A zone's signposts: where three roads or more meet, the busiest first, well apart, just off the road, an arm down each. */
export function signsOf(kind: ZoneId, g: Ground, away: { x: number; z: number; r: number }[]): Sign[] {
  if (!WOOD.has(kind) && !STONE.has(kind)) return [];
  const R = SIGNS.reach, found: { cx: number; cz: number; ways: number[] }[] = [];
  // (The ring of cells round a spot, in order round it.)
  const ring: [number, number][] = [];
  for (let i = -R; i <= R; i++) for (let j = -R; j <= R; j++) if (Math.max(Math.abs(i), Math.abs(j)) === R) ring.push([i, j]);
  ring.sort((a, b) => Math.atan2(a[0], a[1]) - Math.atan2(b[0], b[1]));
  for (const k of g.road) {
    const [cx, cz] = k.split(',').map(Number);
    // (Only the road joined to this spot inside the ring: another passing close by isn't one of its ways.)
    const seen = new Set([k]), todo = [[cx, cz]];
    for (const [x, z] of todo) for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) { const n = `${x + i},${z + j}`; if (!seen.has(n) && g.road.has(n) && Math.max(Math.abs(x + i - cx), Math.abs(z + j - cz)) <= R) { seen.add(n); todo.push([x + i, z + j]); } }
    const on = ring.map(([i, j]) => seen.has(`${cx + i},${cz + j}`)), start = on.indexOf(false); if (start < 0) continue;
    const arcs: [number, number][][] = []; let was = false;
    for (let n = 1; n <= ring.length; n++) { const at = (start + n) % ring.length; if (on[at]) { if (!was) arcs.push([]); arcs[arcs.length - 1].push(ring[at]); } was = on[at]; }
    if (arcs.length < 3 || arcs.length > 4 || arcs.some(a => a.length > 5)) continue;
    const ways = arcs.map(a => { const m = a[a.length >> 1]; return Math.atan2(m[0], m[1]); }).sort((a, b) => a - b);
    if (ways.some((a, n) => { const d = (n + 1 < ways.length ? ways[n + 1] : ways[0] + Math.PI * 2) - a; return d < 0.7; })) continue;
    found.push({ cx, cz, ways });
  }
  // (Of the spots at one meeting of roads, the one whose ways are most evenly spread: its middle.)
  const spread = (w: number[]) => Math.min(...w.map((a, n) => (n + 1 < w.length ? w[n + 1] : w[0] + Math.PI * 2) - a)); found.sort((a, b) => b.ways.length - a.ways.length || spread(b.ways) - spread(a.ways) || a.cx - b.cx || a.cz - b.cz);
  const out: Sign[] = [];
  for (const f of found) {
    if (out.length >= SIGNS.most) break;
    const x = (f.cx + 0.5) * CELL, z = (f.cz + 0.5) * CELL; if (out.some(s => Math.hypot(s.x - x, s.z - z) < SIGNS.apart) || away.some(q => Math.hypot(q.x - x, q.z - z) < q.r)) continue;
    let spot: Vec | undefined, least = Infinity;
    for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) { const c = `${f.cx + i},${f.cz + j}`, d = Math.hypot(i, j) + (j > 0 ? 0.3 : 0); if (d < least && g.free(c)) { least = d; spot = { x: x + i * CELL, z: z + j * CELL }; } }
    if (!spot) continue;
    // (At its cell's near corner, close by the road.)
    const dx = Math.sign(x - spot.x), dz = Math.sign(z - spot.z), at = { x: spot.x + dx * 1.2, z: spot.z + dz * 1.2 };
    const arms = f.ways.map(a => Math.atan2(x + Math.sin(a) * R * CELL - at.x, z + Math.cos(a) * R * CELL - at.z));
    // (Not where one of its ways bends straight off, or ends: its arm would point down no road.)
    if (arms.some(a => ![14, 17, 20, 23].some(d => [-2, 0, 2].some(e => g.road.has(`${Math.floor((at.x + Math.sin(a) * d + Math.cos(a) * e) / CELL)},${Math.floor((at.z + Math.cos(a) * d - Math.sin(a) * e) / CELL)}`))))) continue;
    out.push({ ...at, stone: STONE.has(kind), arms });
  }
  return out;
}
