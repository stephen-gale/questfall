// Finding the way: routes over the world's paths (and the areas' open cells), so the guide arrow points down the way
// you'd walk rather than straight at a target past a ridge or a wall. Pure: a graph per world, cached.
//
// In the forest, anything in a chunk can walk straight to any path point in that chunk (ridges and the areas' walls
// only run along chunk borders), and the paths join the chunks; inside an area, the way is a walk over its open cells,
// and its passages join it to the trails that end at its mouths.
import { CELL, CHUNKS, WORLD, collide, dungeonAt, obstaclesNear, standable, type Cave, type Zone } from './world';
import type { Vec } from './types';

interface Graph { pts: Vec[]; adj: [number, number][][]; byChunk: Map<string, number[]>; ends: Map<Cave, number[]> }
const graphs = new WeakMap<Zone, Graph>();

const chunkKey = (p: Vec, pad = 0): string[] => {
  // The chunk(s) a point is in (a border point is in both).
  const fx = (p.x + WORLD.hw) / CHUNKS.size, fz = (p.z + WORLD.hh) / CHUNKS.size, out = new Set<string>();
  for (const dx of [-pad, 0, pad]) for (const dz of [-pad, 0, pad]) out.add(`${Math.floor(fx + dx / CHUNKS.size)},${Math.floor(fz + dz / CHUNKS.size)}`);
  return [...out];
};
const dist = (a: Vec, b: Vec) => Math.hypot(a.x - b.x, a.z - b.z);

function graph(z: Zone): Graph {
  const hit = graphs.get(z);
  if (hit) return hit;
  const pts: Vec[] = [], adj: [number, number][][] = [], index = new Map<string, number>();
  const id = (p: Vec) => {
    const k = `${Math.round(p.x * 2)},${Math.round(p.z * 2)}`;
    let n = index.get(k);
    if (n === undefined) { n = pts.length; index.set(k, n); pts.push({ ...p }); adj.push([]); }
    return n;
  };
  for (const path of z.paths) for (let i = 0; i < path.length - 1; i++) {
    const a = id(path[i]), b = id(path[i + 1]), d = dist(path[i], path[i + 1]);
    adj[a].push([b, d]); adj[b].push([a, d]);
  }
  // Forest points by chunk (not those inside an area: the trails' last points, in the passages).
  const byChunk = new Map<string, number[]>(), ends = new Map<Cave, number[]>();
  pts.forEach((p, n) => {
    const dg = dungeonAt(z, p);
    if (dg) { ends.set(dg, [...(ends.get(dg) ?? []), n]); return; }
    for (const k of chunkKey(p, 1)) byChunk.set(k, [...(byChunk.get(k) ?? []), n]);
  });
  const g = { pts, adj, byChunk, ends };
  graphs.set(z, g);
  return g;
}

/** An area's open cells as a grid (1 = open), for walking over quickly. */
const grids = new WeakMap<Cave, { x0: number; z0: number; w: number; h: number; open: Uint8Array; seen: Uint8Array }>(); // (seen: looked over for rock, `wayRound`)
function gridOf(dg: Cave) {
  let g = grids.get(dg);
  if (g) return g;
  const b = dg.box, w = b.cx1 - b.cx0 + 1, h = b.cz1 - b.cz0 + 1, open = new Uint8Array(w * h);
  for (const k of dg.open) { const [cx, cz] = k.split(',').map(Number); if (cx >= b.cx0 && cx <= b.cx1 && cz >= b.cz0 && cz <= b.cz1) open[(cz - b.cz0) * w + cx - b.cx0] = 1; }
  g = { x0: b.cx0, z0: b.cz0, w, h, open, seen: new Uint8Array(w * h) };
  grids.set(dg, g);
  return g;
}

/** The walk over an area's open cells from one point to the others: each target's distance and the cell centres on the
 *  way there. (A breadth-first search over the cells, by index: a biome's zone has some ten thousand of them.) */
function cellWalk(dg: Cave, from: Vec) {
  const g = gridOf(dg), idx = (p: Vec) => { const cx = Math.floor(p.x / CELL) - g.x0, cz = Math.floor(p.z / CELL) - g.z0; return cx >= 0 && cx < g.w && cz >= 0 && cz < g.h ? cz * g.w + cx : -1; };
  const prev = new Int32Array(g.w * g.h).fill(-2), start = idx(from), todo = new Int32Array(g.w * g.h);
  let n = 0;
  if (start >= 0) { prev[start] = -1; todo[n++] = start; }
  for (let i = 0; i < n; i++) {
    const c = todo[i], cx = c % g.w, cz = (c - cx) / g.w;
    if (cx > 0 && g.open[c - 1] && prev[c - 1] === -2) { prev[c - 1] = c; todo[n++] = c - 1; }
    if (cx < g.w - 1 && g.open[c + 1] && prev[c + 1] === -2) { prev[c + 1] = c; todo[n++] = c + 1; }
    if (cz > 0 && g.open[c - g.w] && prev[c - g.w] === -2) { prev[c - g.w] = c; todo[n++] = c - g.w; }
    if (cz < g.h - 1 && g.open[c + g.w] && prev[c + g.w] === -2) { prev[c + g.w] = c; todo[n++] = c + g.w; }
  }
  return (to: Vec): { d: number; way: Vec[] } | null => {
    let k = idx(to);
    if (k < 0 || prev[k] === -2) return null;
    const way: Vec[] = [];
    while (k >= 0) { const cx = k % g.w, cz = (k - cx) / g.w; way.unshift({ x: (cx + g.x0 + 0.5) * CELL, z: (cz + g.z0 + 0.5) * CELL }); k = prev[k]; }
    way[way.length - 1] = { ...to };
    let d = 0; for (let i = 1; i < way.length; i++) d += dist(way[i - 1], way[i]);
    return { d, way };
  };
}

/** Where a point joins the graph: forest points in its chunk (walked straight to), or its area's passage ends (walked
 *  over the cells). Each with its cost and the way there. */
function anchors(z: Zone, g: Graph, p: Vec): { n: number; d: number; way: Vec[] }[] {
  const dg = areaAt(z, p);
  if (dg) {
    const walk = cellWalk(dg, p);
    return (g.ends.get(dg) ?? []).flatMap(n => { const w = walk(g.pts[n]); return w ? [{ n, d: w.d, way: w.way.slice(1) }] : []; });
  }
  // (and, at an area's mouth, the trail's points just inside it: else the way in would turn you back out to the trail's
  // last point in the forest first)
  const near = [...g.ends.values()].flat().filter(n => dist(p, g.pts[n]) < MOUTH_REACH);
  return [...(g.byChunk.get(chunkKey(p)[0]) ?? []), ...near].map(n => ({ n, d: dist(p, g.pts[n]), way: [g.pts[n]] }));
}
const MOUTH_REACH = 10;

/** The area a point is in, for finding the way. */
const areaAt = (z: Zone, p: Vec) => dungeonAt(z, p);

/** The way from one point to the nearest of some targets: the target reached and the points to walk through (ending at
 *  it), or null if none can be reached. */
export function route(z: Zone, from: Vec, targets: Vec[]): { target: Vec; way: Vec[]; d: number } | null {
  const g = graph(z), here = areaAt(z, from), walk = here ? cellWalk(here, from) : null;
  const sameChunk = (a: Vec, b: Vec) => chunkKey(a)[0] === chunkKey(b)[0];
  // Dijkstra from where you are.
  const best = new Map<number, number>(), prev = new Map<number, number>(), firstWay = new Map<number, Vec[]>();
  const open: [number, number][] = [];
  for (const a of anchors(z, g, from)) { if ((best.get(a.n) ?? Infinity) > a.d) { best.set(a.n, a.d); firstWay.set(a.n, a.way); open.push([a.d, a.n]); } }
  while (open.length) {
    open.sort((a, b) => a[0] - b[0]);
    const [d, n] = open.shift()!;
    if (d > (best.get(n) ?? Infinity)) continue;
    for (const [m, w] of g.adj[n]) if (d + w < (best.get(m) ?? Infinity)) { best.set(m, d + w); prev.set(m, n); open.push([d + w, m]); }
  }
  const chain = (n: number) => {
    const ns: number[] = []; let k: number | undefined = n;
    while (k !== undefined) { ns.unshift(k); k = prev.get(k); }
    return [...(firstWay.get(ns[0]) ?? []).slice(0, -1), ...ns.map(i => g.pts[i])];
  };
  let out: { target: Vec; way: Vec[]; d: number } | null = null;
  for (const t of targets) {
    const there = areaAt(z, t);
    // Straight there (same chunk of forest, or the same area over its cells)...
    if (!here && !there && sameChunk(from, t)) { const d = dist(from, t); if (!out || d < out.d) out = { target: t, way: [t], d }; continue; }
    if (here && there === here) { const w = walk!(t); if (w && (!out || w.d < out.d)) out = { target: t, way: w.way.length > 1 ? w.way.slice(1) : w.way, d: w.d }; continue; }
    // ...or over the graph to one of its anchors.
    for (const a of anchors(z, g, t)) {
      const d0 = best.get(a.n);
      if (d0 === undefined) continue;
      const d = d0 + a.d;
      if (!out || d < out.d) out = { target: t, way: [...chain(a.n), ...(there ? [...a.way].reverse().slice(1) : []), t], d };
    }
  }
  return out;
}

const LOOK = 30, BODY = 0.5, SHOVE = 0.8; // (m of the way looked over; a body; how far off a cell's middle the rock may push it)
/** The way on foot past the mountains round a zone's edge, which come down over ground the cells call open: any cell just
 *  ahead with rock standing on it is closed for good and the way found again. (Only as it's come to, a few cells at a
 *  time: going over a whole zone's edge at once would lay out its neighbours too.) */
export function wayRound(z: Zone, seed: number, from: Vec, targets: Vec[]): ReturnType<typeof route> {
  let r = route(z, from, targets);
  for (let tries = 0; r && tries < 40; tries++) {
    const dg = areaAt(z, from), last = r.way.length - 1;
    if (!dg) return r;
    const g = gridOf(dg), cell = (p: Vec) => (Math.floor(p.z / CELL) - g.z0) * g.w + Math.floor(p.x / CELL) - g.x0;
    const shut = r.way.find((p, k) => {
      if (k === last || dist(p, from) > LOOK || areaAt(z, p) !== dg || g.seen[cell(p)]) return false;
      const v = { ...p }; collide(seed, v, BODY); g.seen[cell(p)] = 1; return dist(v, p) > SHOVE;
    });
    if (!shut || !g.open[cell(shut)]) return r;
    const k = cell(shut); g.open[k] = 0;
    const next = route(z, from, targets);
    if (!next) { g.open[k] = 1; return r; } // (the only way there is)
    r = next;
  }
  return r;
}

/** A point some way along a route (for the arrow to point at: down the way, not at a corner just behind you). */
export function along(from: Vec, way: Vec[], ahead: number): Vec {
  let left = ahead, at = from;
  for (const p of way) {
    const d = dist(at, p);
    if (d >= left) return { x: at.x + (p.x - at.x) * left / d, z: at.z + (p.z - at.z) * left / d };
    left -= d; at = p;
  }
  return at;
}

/** Whether you can walk straight from one point to another. */
const clear = (z: Zone, a: Vec, b: Vec) => { const n = Math.ceil(dist(a, b) / 0.5); for (let k = 1; k <= n; k++) if (!standable(z, { x: a.x + (b.x - a.x) * k / n, z: a.z + (b.z - a.z) * k / n })) return false; return true; };
/** Where to head for `to`: itself if the way is open, else the furthest point in plain sight on the shortest way round
 *  what's between (a lake's corner, a cliff). So the arrow never points into a wall. */
export function detour(z: Zone, from: Vec, to: Vec): Vec {
  if (clear(z, from, to)) return to;
  const STEP = 1.5, R = 22, W = R * 2 + 1, at = (k: number): Vec => ({ x: from.x + (k % W - R) * STEP, z: from.z + (Math.floor(k / W) - R) * STEP });
  const start = R * W + R, prev = new Int32Array(W * W).fill(-2), todo = [start];
  prev[start] = -1;
  let best = start;
  for (let i = 0; i < todo.length; i++) {
    const k = todo[i];
    if (dist(at(k), to) < dist(at(best), to)) best = k;
    if (dist(at(k), to) < STEP) break;
    for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const x = k % W + dx, y = Math.floor(k / W) + dz, n = y * W + x;
      if (x < 0 || y < 0 || x >= W || y >= W || prev[n] !== -2 || !standable(z, at(n))) continue;
      prev[n] = k; todo.push(n);
    }
  }
  for (let k = best; k >= 0 && k !== start; k = prev[k]) if (clear(z, from, at(k))) return at(k);
  return to;
}

// The city: no areas or paths worth following, only its houses, walls and trees to go round. A grid of where a body fits.
const TOWN_STEP = 0.5, TOWN_BODY = 0.5; // (m between its points; a body and a hand's width)
interface TownGrid { x0: number; z0: number; w: number; h: number; open: Uint8Array }
const townGrids = new WeakMap<Zone, TownGrid>();
function townGrid(z: Zone, seed: number): TownGrid {
  const hit = townGrids.get(z); if (hit) return hit;
  const b = z.bounds!, w = Math.ceil((b.x1 - b.x0) / TOWN_STEP) + 1, h = Math.ceil((b.z1 - b.z0) / TOWN_STEP) + 1, open = new Uint8Array(w * h);
  for (let k = 0; k < w * h; k++) { const x = b.x0 + k % w * TOWN_STEP, y = b.z0 + Math.floor(k / w) * TOWN_STEP; open[k] = +obstaclesNear(seed, x, y).every(o => Math.hypot(o.x - x, o.z - y) > o.r + TOWN_BODY); }
  const g = { x0: b.x0, z0: b.z0, w, h, open };
  townGrids.set(z, g);
  return g;
}
/** The way through the city to the nearest of some targets, round its houses: the target, and where to head for now (the
 *  furthest point of the way in plain sight, `ahead` m off at most). Null if there's no way to any. */
export function townWay(z: Zone, seed: number, from: Vec, targets: Vec[], ahead: number): { at: Vec; target: Vec } | null {
  const g = townGrid(z, seed), at = (k: number): Vec => ({ x: g.x0 + k % g.w * TOWN_STEP, z: g.z0 + Math.floor(k / g.w) * TOWN_STEP });
  /** The open point nearest a place (its own, or just by it: a door is in its house's wall). */
  const by = (p: Vec) => { const cx = Math.round((p.x - g.x0) / TOWN_STEP), cz = Math.round((p.z - g.z0) / TOWN_STEP); let best = -1, bd = Infinity;
    for (let i = -8; i <= 8; i++) for (let j = -8; j <= 8; j++) { const x = cx + i, y = cz + j; if (x < 0 || y < 0 || x >= g.w || y >= g.h || !g.open[y * g.w + x]) continue; const d = dist(at(y * g.w + x), p); if (d < bd) { bd = d; best = y * g.w + x; } }
    return best; };
  const start = by(from), ends = new Map(targets.map(t => [by(t), t] as const)); ends.delete(-1);
  if (start < 0 || !ends.size) return null;
  const prev = new Int32Array(g.w * g.h).fill(-2), todo = [start]; prev[start] = -1;
  let end = -1;
  for (let i = 0; i < todo.length && end < 0; i++) {
    const k = todo[i], x = k % g.w, y = Math.floor(k / g.w);
    if (ends.has(k)) { end = k; break; }
    for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const nx = x + dx, ny = y + dz, n = ny * g.w + nx; if (nx >= 0 && ny >= 0 && nx < g.w && ny < g.h && g.open[n] && prev[n] === -2) { prev[n] = k; todo.push(n); } }
  }
  // (The spot by its door shut in by what stands there: the nearest to it that can be got to.)
  if (end < 0) {
    let bd = Infinity;
    for (const p of targets) for (let i = -9; i <= 9; i++) for (let j = -9; j <= 9; j++) {
      const x = Math.round((p.x - g.x0) / TOWN_STEP) + i, y = Math.round((p.z - g.z0) / TOWN_STEP) + j, k = y * g.w + x; if (x < 0 || y < 0 || x >= g.w || y >= g.h || prev[k] === -2) continue;
      const d = dist(at(k), p); if (d < bd) { bd = d; end = k; ends.clear(); ends.set(k, p); }
    }
  }
  if (end < 0) return null;
  const free = (p: Vec) => { const k = Math.round((p.z - g.z0) / TOWN_STEP) * g.w + Math.round((p.x - g.x0) / TOWN_STEP); return !!g.open[k]; };
  const seen = (to: Vec) => { const n = Math.ceil(dist(from, to) / 0.4); for (let k = 1; k <= n; k++) if (dist(from, to) * k / n > 1 && !free({ x: from.x + (to.x - from.x) * k / n, z: from.z + (to.z - from.z) * k / n })) return false; return true; };
  const target = ends.get(end)!;
  if (dist(from, target) <= ahead && seen(at(end))) return { at: { ...target }, target: { ...target } };
  let head = at(start);
  for (let k = end; k >= 0 && k !== start; k = prev[k]) if (dist(from, at(k)) <= ahead && seen(at(k))) { head = at(k); break; }
  return { at: head, target: { ...target } };
}
