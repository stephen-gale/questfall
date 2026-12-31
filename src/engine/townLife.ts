// What the townsfolk do all day (Steve 2026-12-27, his pick of the review's 1 to 5): some have work (a smith at an anvil, a woodcutter, whoever sweeps a step,
// stallholders), some sit, guards stand at the great doors and walk a beat, and the rest go about the town: to a door, a stall, the well, a word with
// someone. All of it only for show: nothing here is in anyone's way, and nothing in the game waits on it. This sets out who and where, once, as a town
// is laid out (on numbers of its own, so nothing else moves); how they go about it is src/ui/folk.ts.
import { rand } from './rng';
import { at as wanted, CITY_PEOPLE, STRAY } from './cityPeople';
import { cityOf, type City } from './sides';
import { doorOf, FIRE, FIRE_GAP, segDist, type Town } from './town';
import type { Vec } from './types';

/** What someone's at: work, a seat, or keeping watch. Those with none stand about; those with a `walk` go about the town. */
export type Job = 'smith' | 'chop' | 'sweep' | 'stall' | 'sit' | 'guard';
type Folk = Town['folk'][number];

/** How many there are of each, in a settlement and in a city: `walk`, how many go about; `stand`, how many of a city's stand and talk, at most; `all`, a city's whole crowd, at least. */
const LIFE = {
  settlement: { chop: 1, sweep: 1, stall: 1, benches: 1, fireside: 2, watch: 1, walk: 3 },
  city: { chop: 1, sweep: 3, stall: 2, benches: 4, fireside: 3, watch: 2, walk: 10, doors: 5, stand: 14, all: 48 },
  /** How much room someone standing wants from the next (m), from a street's middle and a door's path, and from what's solid. */
  apart: 1.7, street: 1.9, lane: 1.1, wall: 0.55,
} as const;
/** Who stands watch in each city. */
const WATCH: Record<City, string> = {
  kingsreach: 'folk_guard_human', ironforge: 'folk_guard_dwarf', darnassus: 'folk_rogue_nightelf', exodar: 'folk_guard_draenei', orgrimar: 'folk_guard_orc', thunderbluff: 'folk_guard_tauren',
  undercity: 'folk_guard_deathless', silvermoon: 'folk_guard_bloodelf', shattrath: 'folk_guard_draenei', dalaran: 'folk_guard_highelf',
};
/** Whoever's clothes let them sit (a long skirt won't bend at the knee), and who's dressed for a day's work. */
const SITS = /^folk_(worker|cook|man)_/, WORKS = /^folk_(worker|man)_/, SWEEPS = /^folk_(goodwife|woman|lass|cook|worker|man)_/;
export const isGuard = (kind: string) => /^folk_(guard|ebon|knight|rogue)_/.test(kind);

/** Where a town can be walked, in squares of `STEP` m, all of it to be reached from where you land. */
const STEP = 0.5;
export interface Ground { x0: number; z0: number; w: number; h: number; free: Uint8Array; easy: Uint8Array }
const grounds = new WeakMap<Town, Ground>();
/** How far a point is past the edge of a city cut from its own plan (Orgrimmar, the capitals): `enliven` is told. */
const edges = new WeakMap<Town, (x: number, z: number) => number>();
export function groundOf(t: Town): Ground {
  let g = grounds.get(t); if (g) return g;
  const x0 = t.x - t.wide / 2 + 1, z0 = t.z - t.deep / 2 + 1, w = Math.floor((t.wide - 2) / STEP), h = Math.floor((t.deep - 2) / STEP), open = new Uint8Array(w * h).fill(1), free = new Uint8Array(w * h), easy = new Uint8Array(w * h);
  const near = (x: number, z: number, r: number, each: (k: number, px: number, pz: number) => void) => {
    for (let j = Math.max(0, Math.floor((z - r - z0) / STEP)); j < h && z0 + j * STEP <= z + r; j++) for (let i = Math.max(0, Math.floor((x - r - x0) / STEP)); i < w && x0 + i * STEP <= x + r; i++) each(j * w + i, x0 + i * STEP, z0 + j * STEP);
  };
  for (const p of t.pieces) {
    // (Round what's solid, and round what you may walk through but nobody would: barrels, stores, the flight master's flag.)
    const r = p.r > 0 ? p.r + LIFE.wall : /^t_(barrel|crate|sack|bucket|lumber|wheelbarrow)|^lm_(firepit|tl_)/.test(p.kind) ? (/lumber|crates_long|wheelbarrow|firepit/.test(p.kind) ? 1.1 : 0.7) : 0;
    if (r) near(p.x, p.z, r, (k, x, z) => { if (Math.hypot(x - p.x, z - p.z) < r) open[k] = 0; });
  }
  const past = edges.get(t); if (past) for (let k = 0; k < w * h; k++) if (open[k] && past(x0 + (k % w) * STEP - t.x, z0 + Math.floor(k / w) * STEP - t.z) > -0.4) open[k] = 0;
  for (const [ways, wide] of [[t.streets, 1.8], [t.lanes, 1]] as const) for (const [a, b] of ways) {
    const L = Math.hypot(b.x - a.x, b.z - a.z), n = Math.ceil(L / wide);
    for (let k = 0; k <= n; k++) near(a.x + (b.x - a.x) * k / (n || 1), a.z + (b.z - a.z) * k / (n || 1), wide, i => { easy[i] = 1; });
  }
  const s = t.flight.land, i0 = Math.round((s.x - x0) / STEP), j0 = Math.round((s.z - z0) / STEP), todo = [j0 * w + i0]; free[todo[0]] = 1;
  for (const k of todo) for (const [d, ok] of [[1, k % w < w - 1], [-1, k % w > 0], [w, k < w * (h - 1)], [-w, k >= w]] as const) if (ok && open[k + d] && !free[k + d]) { free[k + d] = 1; todo.push(k + d); }
  grounds.set(t, g = { x0, z0, w, h, free, easy });
  return g;
}
const cellAt = (g: Ground, x: number, z: number) => { const i = Math.round((x - g.x0) / STEP), j = Math.round((z - g.z0) / STEP); return i < 0 || j < 0 || i >= g.w || j >= g.h ? -1 : j * g.w + i; };
/** Whether someone can stand at a point. */
export const isFree = (t: Town, x: number, z: number) => { const g = groundOf(t), k = cellAt(g, x, z); return k >= 0 && !!g.free[k]; };
/** The nearest point to one that someone can stand at, within `far` m. */
export function nearFree(t: Town, p: Vec, far = 4): Vec | null {
  const g = groundOf(t); if (isFree(t, p.x, p.z)) return { ...p };
  let best: Vec | null = null, bd = far;
  for (let z = p.z - far; z <= p.z + far; z += STEP) for (let x = p.x - far; x <= p.x + far; x += STEP) { const k = cellAt(g, x, z), d = Math.hypot(x - p.x, z - p.z); if (d < bd && k >= 0 && g.free[k]) { bd = d; best = { x: g.x0 + (k % g.w) * STEP, z: g.z0 + Math.floor(k / g.w) * STEP }; } }
  return best;
}
/** How hard a straight line is to walk: its length, twice over off the paths; none if something's in the way. */
function along(g: Ground, a: Vec, b: Vec): number {
  const L = Math.hypot(b.x - a.x, b.z - a.z), n = Math.max(1, Math.ceil(L / (STEP * 0.6))); let cost = 0;
  for (let k = 0; k <= n; k++) { const c = cellAt(g, a.x + (b.x - a.x) * k / n, a.z + (b.z - a.z) * k / n); if (c < 0 || !g.free[c]) return Infinity; cost += g.easy[c] ? 1 : 2; }
  return cost / (n + 1) * L;
}
/** The way from one point to another on foot, by the paths where there are any: the points to walk by, the last included. Null: there's none. */
export function wayTo(t: Town, from: Vec, to: Vec): Vec[] | null {
  const g = groundOf(t), a = nearFree(t, from, 2), b = nearFree(t, to, 2); if (!a || !b) return null;
  const s = cellAt(g, a.x, a.z), e = cellAt(g, b.x, b.z), { w } = g, cost = new Map<number, number>([[s, 0]]), came = new Map<number, number>(), done = new Set<number>(), heap: [number, number][] = [[0, s]];
  const ei = e % w, ej = Math.floor(e / w), left = (k: number) => Math.hypot(k % w - ei, Math.floor(k / w) - ej);
  const push = (x: [number, number]) => { let i = heap.push(x) - 1; while (i > 0) { const p = (i - 1) >> 1; if (heap[p][0] <= x[0]) break; heap[i] = heap[p]; i = p; } heap[i] = x; };
  const pop = () => { const top = heap[0], x = heap.pop()!; if (heap.length) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[c][0] >= x[0]) break; heap[i] = heap[c]; i = c; } heap[i] = x; } return top[1]; };
  while (heap.length) {
    const k = pop(); if (k === e) break; if (done.has(k)) continue; done.add(k);
    const i = k % w, j = Math.floor(k / w);
    for (let dj = -1; dj <= 1; dj++) for (let di = -1; di <= 1; di++) {
      if (!di && !dj) continue; const ni = i + di, nj = j + dj; if (ni < 0 || nj < 0 || ni >= w || nj >= g.h) continue;
      const n = nj * w + ni; if (!g.free[n] || done.has(n) || (di && dj && (!g.free[j * w + ni] || !g.free[nj * w + i]))) continue;
      const c = cost.get(k)! + (di && dj ? Math.SQRT2 : 1) * (g.easy[n] ? 1 : 2);
      if (c < (cost.get(n) ?? Infinity)) { cost.set(n, c); came.set(n, k); push([c + left(n), n]); }
    }
  }
  if (e !== s && !came.has(e)) return null;
  const cells = [e]; while (cells[0] !== s) cells.unshift(came.get(cells[0])!);
  // (Straightened: as far on as can be gone in a line without leaving the path for the grass.)
  const pts = cells.map(k => ({ x: g.x0 + (k % w) * STEP, z: g.z0 + Math.floor(k / w) * STEP })), out: Vec[] = [];
  for (let i = 0; i < pts.length - 1;) { let j = Math.min(pts.length - 1, i + 60); while (j > i + 1 && along(g, pts[i], pts[j]) > (cost.get(cells[j])! - cost.get(cells[i])!) * STEP + 0.3) j--; out.push(pts[j]); i = j; }
  return out.length ? out : [b];
}

/** Somewhere to go: a door to go in at (`in`, inside it), or something to stop by and look at (`face`). */
export interface Place { at: Vec; face: number; in?: Vec }
const places = new WeakMap<Town, Place[]>();
export function placesOf(t: Town): Place[] {
  let out = places.get(t); if (out) return out;
  out = [];
  for (const q of t.pieces) {
    const facing = (p: Vec) => Math.atan2(q.x - p.x, q.z - p.z);
    if (/^t_(home|tavern|church|sanctum|barracks|library)/.test(q.kind)) { const at = nearFree(t, doorOf(q, 1.1), 1.2); if (at) out.push({ at, face: q.rot + Math.PI, in: doorOf(q, -0.9) }); }
    else if (/^t_market/.test(q.kind)) for (const s of [-2.6, 0, 2.6]) { const d = doorOf(q, 0.9), at = nearFree(t, { x: d.x + Math.cos(q.rot) * s, z: d.z - Math.sin(q.rot) * s }, 1.4); if (at) out.push({ at, face: q.rot + Math.PI }); }
    else if (/^t_(well|blacksmith)|fountain|^lm_pt_(trheart|fwfount|huwell|hufount)/.test(q.kind)) { const at = nearFree(t, doorOf({ ...q, kind: '' }, (q.r || 3) - 2), 3); if (at) out.push({ at, face: facing(at) }); }
  }
  if (t.board) { const at = nearFree(t, { x: t.board.x + 2.4, z: t.board.z + 0.6 }, 1.5); if (at) out.push({ at, face: Math.atan2(t.board.x - at.x, t.board.z - at.z) }); }
  places.set(t, out);
  return out;
}

/** Sets a town's people about their day: `seed` its zone's, `past` how far a point is past the edge of a city that has one of its own. */
export function enliven(t: Town, seed: number, past?: (x: number, z: number) => number) {
  if (past) edges.set(t, past);
  const city = t.wide > 70, n = city ? LIFE.city : LIFE.settlement;
  let s = (Math.round(t.x * 31 + t.z * 17 + t.pieces.length * 7) ^ 0x51f7a3) >>> 0; const r = () => { let v: number; [v, s] = rand(s); return v; };
  // (A capital's plan has forty standing in pairs: most of them have something to do now.)
  const leaders = city ? CITY_PEOPLE[cityOf(seed)] : [];
  if (city) for (let k = t.folk.length - 1, on = t.folk.filter(q => !q.walk && !q.flight && !isGuard(q.kind)).length; k > 0 && on > LIFE.city.stand - leaders.length; k -= 2) {
    while (k > 0 && [t.folk[k], t.folk[k - 1]].some(q => q.walk || q.flight || isGuard(q.kind))) k--;
    if (k > 0 && r() < 0.8) { t.folk.splice(k - 1, 2); on -= 2; }
  }
  const g = groundOf(t), own = t.folk.filter(f => !f.flight && !isGuard(f.kind)).map(f => f.kind); if (!own.length) return;
  const f = t.flight, to = (a: Vec, b: Vec) => Math.hypot(a.x - b.x, a.z - b.z), fires = t.pieces.filter(p => FIRE.test(p.kind)), stone = t.pieces.find(p => p.kind === 't_meeting_stone');
  const keep: [Vec, number][] = [[f.at, 2.6], [f.land, 2.6], [t.start, 2.4], [t.hearth, 2], ...(f.roost ? [[f.roost.at, 2.8] as [Vec, number]] : []), ...(t.board ? [[t.board, 3.4], [{ x: t.board.x, z: t.board.z + 2.4 }, 2]] as [Vec, number][] : []), ...(stone ? [[stone, 6.2] as [Vec, number]] : [])];
  // (Whoever's already about stays where they are; one in the way of nothing.)
  const taken: Vec[] = t.folk.filter(q => !q.walk).map(q => q.at);
  /** The free spot nearest a point that's clear of the paths and everyone else, no further than `far` m off. */
  const spot = (want: Vec, far: number, o: { room?: number; path?: boolean; least?: number; ok?: (p: Vec) => boolean } = {}): Vec | null => {
    let best: Vec | null = null, bd = far; const room = o.room ?? 0, path = o.path ?? true;
    for (let j = Math.max(0, Math.floor((want.z - far - g.z0) / STEP)); j < g.h && g.z0 + j * STEP <= want.z + far; j++) for (let i = Math.max(0, Math.floor((want.x - far - g.x0) / STEP)); i < g.w && g.x0 + i * STEP <= want.x + far; i++) {
      const p = { x: g.x0 + i * STEP, z: g.z0 + j * STEP }, d = to(p, want);
      if (d >= bd || d < (o.least ?? 0) || !g.free[j * g.w + i] || taken.some(q => to(q, p) < LIFE.apart + room) || keep.some(([q, k]) => to(q, p) < k + room)) continue;
      if (path && (t.streets.some(([a, b]) => segDist(p, a, b) < LIFE.street + room) || t.lanes.some(([a, b]) => segDist(p, a, b) < LIFE.lane + room))) continue;
      if (room && [[room, 0], [-room, 0], [0, room], [0, -room]].some(([x, z]) => { const k = cellAt(g, p.x + x, p.z + z); return k < 0 || !g.free[k]; })) continue;
      if (o.ok && !o.ok(p)) continue;
      best = p; bd = d;
    }
    return best;
  };
  // A city's leaders and well-known people first, each as near as can be to where they stand in WoW; whoever was there makes room.
  for (const w of leaders) {
    if (!w.look) continue;
    const want = wanted(w, t); for (let k = t.folk.length - 1; k >= 0; k--) { const q = t.folk[k]; if (!q.walk && !q.flight && !q.named && !isGuard(q.kind) && to(q.at, want) < 2.4) { t.folk.splice(k, 1); taken.splice(taken.indexOf(q.at), 1); } }
    const p = w.walks ? nearFree(t, want) : spot(want, STRAY, { room: 0.3, path: false }) ?? spot(want, STRAY + 2, { path: false }); if (!p) continue;
    const q: Folk = { kind: `folk_${w.look}`, at: p, face: w.face, named: { name: w.name, title: w.title }, ...(w.walks && { walk: [{ ...p }] }) }; t.folk.push(q); if (!w.walks) taken.push(p);
  }
  // (The people a town has most of, as its guards are: they stay the most.)
  const many = (w: string) => own.filter(k => k.endsWith(w)).length, races = [...new Set(own.map(k => `_${k.split('_')[2]}`))], watch = t.folk.find(q => isGuard(q.kind))?.kind.split('_')[2], lead = races.find(w => w === `_${watch}`) ?? races.sort((a, b) => many(b) - many(a))[0];
  const cool = (gap: number) => (p: Vec) => fires.every(q => to(q, p) > q.r + gap);
  /** One of the town's own people of the right sort, not dressed as `but` (as they come, so nobody new has to be fetched), or of its commonest people in a worker's clothes. */
  const someone = (sort: RegExp = /./, but = '') => {
    const fit = own.filter(k => sort.test(k) && k !== but), mine = fit.filter(k => k.endsWith(lead)), of = t.folk.filter(q => q.kind.endsWith(lead)).length < t.folk.length * 0.45 ? mine : fit;
    return of.length ? of[Math.floor(r() * of.length)] : `folk_man${lead}`;
  };
  const add = (q: Folk) => { t.folk.push(q); if (!q.walk) taken.push(q.at); };
  const put = (kind: string, p: Vec, rot: number) => t.pieces.push({ kind, ...p, rot, scale: 1, r: 0 });
  const find = (re: RegExp) => t.pieces.filter(q => re.test(q.kind)), by = (at: Vec, face: number, d: number): Vec => ({ x: at.x + Math.sin(face) * d, z: at.z + Math.cos(face) * d });
  const homes = find(/^t_home/).sort(() => r() - 0.5), tavern = find(/^t_tavern/)[0], market = find(/^t_market/)[0], smithy = find(/^t_blacksmith|_pthusmith/)[0];
  // The smith, his anvil before him, by the smithy if there's one (no room there: by the next building that has some).
  { let p: Vec | null = null; for (const q of [smithy ?? find(/^t_(watch|flag|lumbermill)|_pthumill/)[0] ?? homes[0], ...homes, ...find(/^lm_pt_/)]) if (q && (p = spot(doorOf(q, 1.6), 9, { room: 0.6, least: q === smithy ? 0 : 1.5, ok: cool(FIRE_GAP.thing + 1) }))) break; if (p) { put('lm_tl_anvil', p, 0.5 + Math.PI); add({ kind: someone(WORKS), at: by(p, 0.5 + Math.PI, 0.62), face: 0.5, job: 'smith' }); taken.push(p); } }
  // The woodcutter at a block.
  for (let k = 0; k < n.chop; k++) { const q = find(/^t_lumbermill|_pthumill/)[0] ?? homes[k + 1] ?? homes[0], p = q && spot(doorOf(q, 2), 12, { room: 1, least: 1.5, ok: cool(FIRE_GAP.thing + 1.3) }); if (p) { put('lm_tl_block', p, -0.6 + Math.PI); add({ kind: someone(WORKS), at: by(p, -0.6 + Math.PI, 0.62), face: -0.6, job: 'chop' }); taken.push(p); } }
  // Someone sweeping their step.
  let swept = 0; for (const q of homes) { if (swept >= n.sweep) break; const p = spot(doorOf(q, 1.3), 2.6, { path: false, least: 0.9 }); if (p) { add({ kind: someone(SWEEPS), at: p, face: q.rot + (r() - 0.5), job: 'sweep' }); swept++; } }
  // Stallholders, before their stalls with something to sell you.
  if (market) for (let k = 0; k < n.stall; k++) { const d = doorOf(market, 0.7), side = k ? -3 : 3, p = spot({ x: d.x + Math.cos(market.rot) * side, z: d.z - Math.sin(market.rot) * side }, 3.5, { path: false }); if (p) add({ kind: someone(), at: p, face: market.rot, job: 'stall' }); }
  // Benches by the inn's door and the houses', someone or two on each.
  let sat = 0; for (const q of [tavern, ...homes].filter(q => !!q)) {
    if (sat >= n.benches) break;
    const p = spot(doorOf(q, 0.7), 6, { room: 0.9, least: 1.8, ok: cool(FIRE_GAP.thing + 1) }); if (!p) continue;
    const face = Math.abs(Math.sin(q.rot)) < 0.5 ? 0 : q.rot, two = r() < 0.6; put('lm_tl_bench', p, face); sat++;
    let by1 = ''; for (const side of two ? [-0.42, 0.42] : [r() < 0.5 ? -0.3 : 0.3]) t.folk.push({ kind: by1 = someone(SITS, by1), at: { x: p.x + Math.cos(face) * side, z: p.z - Math.sin(face) * side }, face, job: 'sit' }); // (facing you)
    taken.push(p);
  }
  // Round the fire on stools, no nearer it than anything else may be.
  const fire = fires[0]; if (fire) { let on = 0; for (let k = 0, a = 2.6 + r(); k < 12 && on < n.fireside; k++, a += 0.55) { const d = fire.r + FIRE_GAP.thing + 0.6, p = { x: fire.x + Math.sin(a) * d, z: fire.z + Math.cos(a) * d }, c = cellAt(g, p.x, p.z);
    if (c < 0 || !g.free[c] || taken.some(q => to(q, p) < 1) || keep.some(([q, m]) => to(q, p) < m) || t.streets.some(([x, y]) => segDist(p, x, y) < 1.6) || t.lanes.some(([x, y]) => segDist(p, x, y) < 1)) continue;
    put('lm_tl_stool', p, r() * 6); add({ kind: someone(SITS), at: p, face: Math.atan2(fire.x - p.x, fire.z - p.z), job: 'sit' }); on++; } }
  // The watch: at a city's great doors, and walking a beat, two by two in a city.
  for (const q of t.folk) if (isGuard(q.kind) && !q.walk && !q.flight) q.job = 'guard';
  const guard = city ? WATCH[cityOf(seed)] : t.folk.find(q => q.job === 'guard')?.kind;
  if (city && guard) {
    let kept = 0; const doors = find(/^t_(barracks|sanctum|church|tavern|archery|grove|totems|barrow)/);
    for (const q of doors) { if (kept >= LIFE.city.doors) break; const d = doorOf(q, 0.9); let on = 0; for (const side of [-2.3, 2.3]) { const p = spot({ x: d.x + Math.cos(q.rot) * side, z: d.z - Math.sin(q.rot) * side }, 1.8, { path: false }); if (p) { add({ kind: guard, at: p, face: q.rot, job: 'guard' }); on++; } } if (on) kept++; }
    for (const e of t.gates) for (const side of [-3, 3]) { const p = spot({ x: e.at.x + side, z: e.at.z + (e.side === 'n' ? 5 : -5) }, 3, { path: false }); if (p) add({ kind: guard, at: p, face: e.side === 'n' ? 0 : Math.PI, job: 'guard' }); }
  }
  const beats: Vec[] = []; if (guard) for (let k = 0; k < n.watch; k++) {
    // (Along the streets, end to end: the furthest apart of a few tries.)
    const ends = t.streets.flatMap(([a, b]) => [a, b]).flatMap(p => nearFree(t, p, 3) ?? []); if (ends.length < 2) break;
    let a = ends[0], b = ends[1], most = 0; for (let i = 0; i < 24; i++) { const p = ends[Math.floor(r() * ends.length)], q = ends[Math.floor(r() * ends.length)], d = to(p, q), clear = Math.min(20, ...beats.map(e => to(e, p) + to(e, q))); if (d + clear > most) { most = d + clear; a = p; b = q; } } // (and not where the others walk)
    beats.push(a, b);
    const beat = wayTo(t, a, b); if (!beat) continue;
    for (let j = 0; j < (city ? 2 : 1); j++) add({ kind: guard, at: { ...a }, face: 0, walk: [{ ...a }, ...beat], job: 'guard', ...(j && { with: t.folk.length - 1 }) });
  }
  // And enough people about: to and fro, and in twos and threes for a word.
  const start = (): Vec => { const at = placesOf(t); return at.length ? at[Math.floor(r() * at.length)].at : { ...f.land }; };
  for (let k = t.folk.filter(q => q.walk && !q.job && !q.named).length; k < n.walk; k++) { const at = start(); add({ kind: someone(), at: { ...at }, face: 0, walk: [{ ...at }] }); }
  if (city) for (let tries = 0; t.folk.length < LIFE.city.all && tries < 60; tries++) {
    const w = placesOf(t)[Math.floor(r() * placesOf(t).length)] ?? { at: t.start }, p = spot({ x: w.at.x + (r() - 0.5) * 12, z: w.at.z + (r() - 0.5) * 12 }, 6, { room: 0.8 }); if (!p) continue;
    const a = r() * 6.28, m = r() < 0.3 ? 3 : 2; for (let j = 0; j < m; j++) { const b = a + j * Math.PI * 2 / m; t.folk.push({ kind: someone(), at: by(p, b, m > 2 ? 0.85 : 0.72), face: b + Math.PI, talk: true }); } taken.push(p);
  }
  for (const q of t.folk) if (q.walk && !q.job) { const at = nearFree(t, q.at, 4); if (at) { q.at = at; q.walk = [at]; } }
  grounds.delete(t); places.delete(t); // (what's been set down since is in the way too)
}
