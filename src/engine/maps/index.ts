// The zones' maps (Steve, 2026-12-23: "Gather the map of each wow vanilla zone and dungeon ... build a zone for each of
// them in Questfall"): each zone is laid out from the WoW map it stands for, traced onto our 4 m cells by
// scripts/wow-maps (data.ts: its ground, roads, settlement, landmarks, mobs and chests; docs/zone-maps.md).
// `layMap` makes it walkable: ground cleared round everything that stands somewhere, the settlement's
// gates set where its roads leave, whatever can't be reached closed or joined up, and the roads laid along the map's own
// from the settlement to every landmark and the lair, so none stops short of somewhere. No zone is walked out of (Steve
// 2026-12-24: "We don't need to allow players to walk between zones"): the gryphon and the Hearthstone go between them.
//
// Pure: no DOM; its only randomness is the seed handed in.
import { gateAt, SETTLEMENT, sizeOf, SIDE_OUT, type Side } from '../town';
import type { EnemyType } from '../tuning';
import type { Vec } from '../types';
import type { Capital } from '../sides';
import type { DungeonKind, Scene, ZoneKind } from '../world';
import type { MarkKind } from '../landmarks';
import { VILLAGES } from '../villages';
import type { GuardianId } from '../guardians';
import { eachFar } from './continents';
import { MAPS, type ZoneId } from './zones';
import type { HallStyle, ZoneMap } from './types';
import { alongOf, ASHORE, berthOf, bridgeOf, endOf, REACH, spansOf, WATERFRONT, type Bridge } from './bridges';

export { AT_ANCHOR, berthOf, BRIDGES, DOCKS, WATERFRONT, SHIPS, alongOf, deckHeight, endOf, OVERHEAD, RAIL, spansOf, type Bridge } from './bridges';
export { MAPS, type HallStyle, type ZoneId, type ZoneMap };
/** A zone's map (none for the city). */
export const mapOf = (k: ZoneKind): ZoneMap | undefined => (k === 'town' ? undefined : MAPS[k]);
/** The zones that are dungeons or raids and nothing else (Steve 2026-12-24: "quests will always be zones and dungeons will always be
 *  rifts"): every dungeon and raid, got into from the city's Meeting Stone (ROAD in rifts.ts). */
export const isRift = (k: ZoneKind) => k !== 'town' && !!MAPS[k].dungeon;
export const isRaid = (k: ZoneKind) => k !== 'town' && !!MAPS[k].raid;
/** Whether a zone is one quests are given for: every one that isn't a dungeon or raid. */
export const hasQuests = (k: ZoneKind) => k !== 'town' && !isRift(k);
/** The dungeons under the open sky: graveyards, ruins, streets and heights. Every other one is under a roof or the ground,
 *  so no weather's heard in it, and from behind him no sky shows past its walls, only the dark. */
export const OPEN_AIR = new Set<ZoneKind>(['scarletgraveyard', 'razorfenkraul', 'razorfendowns', 'zulfarak', 'diremauleast', 'diremaulwest', 'diremaulnorth', 'stratholmeliving', 'stratholmedead', 'ramparts', 'oldhillsbrad', 'blackmorass', 'oculus', 'culling', 'trialchampion', 'pitofsaron', 'zulgurub', 'zulaman', 'sunwell', 'eyeofeternity', 'rubysanctum', 'ahnruins', 'hyjalsummit']);
/** Whose ground, scenery, light and mobs a zone has (many zones share a look: Westfall and Redridge Elwynn's). */
export const lookOf = (k: Scene): DungeonKind | 'town' => (k === 'town' ? 'town' : isCapital(k) ? CAPITAL_LOOK[k] : MAPS[k].look);
/** The look each capital's light and air are nearest (its own colours over it: farLooks.ts, TONES). */
export const CAPITAL_LOOK: Record<Capital, DungeonKind> = { kingsreach: 'forest', ironforge: 'peaks', darnassus: 'moonwood', exodar: 'moonwood', thunderbluff: 'plains', undercity: 'felwood', silvermoon: 'forest', shattrath: 'hinterlands', dalaran: 'snow' };
export const isCapital = (k: Scene): k is Capital => k in CAPITAL_LOOK;

/** Where each zone lies in the world, from the north-west (WoW's two continents side by side, a dungeon where its way in
 *  is): only which way one is from another, for the gryphon's flight. */
export const WORLD_AT: Record<ZoneKind, [number, number]> = {
  town: [9, 9], tirisfal: [9, 1], silverpine: [8, 3], hillsbrad: [9.5, 3.5], alterac: [10, 2.5], plague: [10.5, 1.5], epl: [12, 1], hinterlands: [11.5, 3], arathi: [11, 4], wetlands: [11, 5], lochmodan: [12, 6.5],
  dunmorogh: [10, 6.5], searinggorge: [10.5, 7.5], badlands: [12, 7.7], peaks: [10.8, 8.3], plains: [9.6, 9.5], redridge: [11.2, 9.3], westfall: [8.5, 10.5], haunted: [10, 10.5], deadwind: [11, 10.5], swamp: [12, 10.3],
  blastedlands: [12, 11.5], jungle: [9.5, 12],
  teldrassil: [1, 0], darkshore: [1.5, 1.5], moonglade: [3, 1], snow: [4.2, 1.2], felwood: [2.5, 2], moonwood: [2.2, 3.2], cove: [4.5, 3], canyons: [1.2, 4.5], barrens: [3, 5.5], durotar: [4.5, 5], mulgore: [2, 6],
  desolace: [0.8, 6], dustwallow: [4.3, 7.5], forest: [1, 8], thousandneedles: [3, 8.3], desert: [4, 10], crater: [2.8, 10], silithus: [1.2, 10],
  ragefire: [4.4, 4.6], wailingcaverns: [2.8, 5.2], cave: [8.3, 10.7], shadowfang: [8, 3.4], blackfathom: [1.8, 3], stockade: [9, 8.9], gnomeregan: [9.4, 6.3], razorfenkraul: [2.9, 6.6], razorfendowns: [3.3, 7],
  scarletgraveyard: [10.2, 0.8], scarletlibrary: [10.3, 0.7], scarletarmoury: [10.4, 0.8], scarletcathedral: [10.3, 0.6], uldaman: [11.8, 7.3], zulfarak: [3.8, 9.5], maraudon: [0.6, 6.3], sunkentemple: [12.3, 10.5],
  blackrockdepths: [10.6, 7.9], lowerblackrock: [10.7, 8], upperblackrock: [10.8, 7.9], diremauleast: [1.3, 7.8], diremaulwest: [1.1, 7.8], diremaulnorth: [1.2, 7.7], crypt: [11, 1.8], stratholmeliving: [12, 0.5], stratholmedead: [12.2, 0.4],
  ...eachFar(z => z.at),
};

/** Metres to a cell (world.ts CELL). */
const C = 4;
export type { Side };
const SIDE_STEP: Record<Side, [number, number]> = { n: [0, -1], s: [0, 1], w: [-1, 0], e: [1, 0] };

/** What a map hands the rest of the world (cells as "cx,cz", points in metres, the zone centred on the origin). */
export interface MapLayout {
  box: { cx0: number; cx1: number; cz0: number; cz1: number };
  open: Set<string>; road: Set<string>; water: Set<string>;
  /** A dungeon's paving, and its bare earth or grass (`LETTER`). */
  paved?: Set<string>; soft?: Set<string>;
  /** Lava, and deep water (the sea, lakes' middles): neither can be walked on. */
  lava: Set<string>; deep: Set<string>;
  /** Woods: solid as the ground goes, but walked through. */
  woods: Set<string>;
  /** The sides whose edge is mostly deep water: the sea runs on past them to the horizon. */
  sea: Side[];
  /** Each pocket's spots (`area` its place in the map's list), with its mobs. */
  camps: { x: number; z: number; area: number; mob: EnemyType; tier: number; lone: boolean }[];
  anchors: { kind: MarkKind; x: number; z: number; rot: number }[];
  places: { name: string; x: number; z: number }[];
  chests: Vec[];
  /** Its bridges (bridges.ts), and the cells their decks lie over: open and a road though there's water under them. */
  bridges: Bridge[]; deck: Set<string>;
  /** Of those, the ones over lava, and over a drop. */
  overLava: Set<string>; overDrop: Set<string>; gully: Set<string>;
  /** Cells a deck or its ramp lifts any part of: no floor is laid in them. */
  skirt: Set<string>;
  lair: Vec; yard: Vec;
  /** A raid's bosses, where they stand. */
  bosses: { boss: GuardianId; x: number; z: number }[];
  gates: { side: Side; toward: Vec; at: Vec }[];
  /** The other side's town (a map's `rival`): its middle, and its one gate. */
  rival?: { yard: Vec; gate: { side: Side; toward: Vec; at: Vec } };
}

/** Smooth noise over cells (a value lattice every `g` cells, eased between), -1..1, from a seed. */
function smooth(seed: number, g: number) {
  const h = (i: number, j: number) => {
    let x = (Math.imul(i, 374761393) + Math.imul(j, 668265263) + Math.imul(seed, 1274126177)) | 0;
    x = Math.imul(x ^ (x >>> 13), 1103515245); x ^= x >>> 16;
    return (x >>> 0) / 4294967296 * 2 - 1;
  };
  return (x: number, z: number) => {
    const fx = x / g, fz = z / g, i = Math.floor(fx), j = Math.floor(fz), u = fx - i, w = fz - j, su = u * u * (3 - 2 * u), sw = w * w * (3 - 2 * w);
    const a = h(i, j), b = h(i + 1, j), c = h(i, j + 1), d = h(i + 1, j + 1);
    return a + (b - a) * su + (c - a) * sw + (a - b - c + d) * su * sw;
  };
}

const ROCK = 0, OPEN = 1, WOODS = 2, DEEP = 3, LAVA = 4, GULLY = 5;
/** (In a dungeon `=` is paving and `,` bare earth or grass among built halls: neither keeps mobs off, as a road does.) */
const LETTER: Record<string, number> = { '#': ROCK, '.': OPEN, ',': OPEN, '=': OPEN, '~': OPEN, '%': OPEN, w: WOODS, v: DEEP, l: LAVA };
/** What a step costs a road: along the map's own, beside rock (each rock cell within two), through shallows, where the map's own goes through water with no bridge, through woods; `walls`: so many times as much along another town's walls. */
const COST = { over: 40, traced: 0.35, rock: 0.6, water: 3, ford: 6, woods: 4, wander: 0.75, walls: 4 };
/** How far (cells) a gate's road runs straight out before it may turn. */
const GATE_ROAD = 3;
/** The most gates a settlement has: more, and their streets leave no room for its houses. */
const GATES = 2;
/** Open ground round each of a raid's bosses, cells. */
const BOSS_ROOM = 3.5;
/** How far an area cut off from the rest is moved to be reached, cells. */
const LOST = 24;

/** The cheapest walks over a grid (`cost` a cell, 0 for shut): from a cell to the first that's an `end`. */
class Walker {
  private dist: Float64Array; private prev: Int32Array; private heapD: number[] = []; private heapI: number[] = [];
  constructor(private W: number, private H: number, private cost: Float64Array) { this.dist = new Float64Array(W * H); this.prev = new Int32Array(W * H); }
  private push(d: number, i: number) { const D = this.heapD, I = this.heapI; let c = D.length; D.push(d); I.push(i); while (c > 0) { const p = (c - 1) >> 1; if (D[p] <= d) break; D[c] = D[p]; I[c] = I[p]; c = p; } D[c] = d; I[c] = i; }
  private pop() {
    const D = this.heapD, I = this.heapI, d = D[0], i = I[0], ld = D.pop()!, li = I.pop()!, n = D.length;
    if (n) { let c = 0; for (;;) { let m = 2 * c + 1; if (m >= n) break; if (m + 1 < n && D[m + 1] < D[m]) m++; if (D[m] >= ld) break; D[c] = D[m]; I[c] = I[m]; c = m; } D[c] = ld; I[c] = li; }
    return [d, i] as const;
  }
  /** The cells from the end found back to `from` (both in), or null if there's no way. */
  walk(from: number, end: (i: number) => boolean): number[] | null {
    const { W, H, cost, dist, prev } = this;
    dist.fill(Infinity); prev.fill(-1); this.heapD.length = 0; this.heapI.length = 0;
    dist[from] = 0; this.push(0, from);
    while (this.heapD.length) {
      const [d, i] = this.pop();
      if (d > dist[i]) continue;
      if (end(i)) { const out: number[] = []; for (let k = i; k >= 0; k = prev[k]) out.push(k); return out; }
      const x = i % W, y = (i - x) / W;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) {
        const X = x + dx, Y = y + dy;
        if ((!dx && !dy) || X < 0 || Y < 0 || X >= W || Y >= H) continue;
        const j = Y * W + X;
        if (!cost[j] || (dx && dy && (!cost[y * W + X] || !cost[Y * W + x]))) continue;
        const nd = d + cost[j] * (dx && dy ? Math.SQRT2 : 1);
        if (nd < dist[j]) { dist[j] = nd; prev[j] = i; this.push(nd, j); }
      }
    }
    return null;
  }
}

/** Of the map's traced roads, what `onRoad` keeps more than two cells from and leads from one stretch of it to another: a way along each, joined at both ends (`join`: the cheapest way to a road). */
function restOf(traced: Uint8Array, cost: Float64Array, onRoad: Uint8Array, W: number, H: number, join: (i: number) => number[] | null): number[][] {
  const n = W * H, seen = new Uint8Array(n), out: number[][] = [], open = (i: number) => !!traced[i] && cost[i] > 0, near = new Uint8Array(n);
  const round = (i: number, r: number) => { const x = i % W, y = Math.floor(i / W), a: number[] = []; for (let Y = Math.max(0, y - r); Y <= Math.min(H - 1, y + r); Y++) for (let X = Math.max(0, x - r); X <= Math.min(W - 1, x + r); X++) if (X !== x || Y !== y) a.push(Y * W + X); return a; };
  for (let i = 0; i < n; i++) if (onRoad[i]) { near[i] = 1; for (const j of round(i, 2)) near[j] = 1; }
  for (let i = 0; i < n; i++) if (open(i) && !seen[i] && !near[i]) {
    const part = [i], ends: number[] = []; seen[i] = 1;
    for (const c of part) for (const j of round(c, 1)) if (open(j) && !seen[j]) { if (near[j]) { if (!ends.includes(j)) ends.push(j); } else { seen[j] = 1; part.push(j); } }
    // (Where it meets the roads: its ends, those side by side counted once.)
    const met: number[] = [], apart = (a: number, b: number) => Math.hypot(a % W - b % W, Math.floor(a / W) - Math.floor(b / W));
    for (const e of ends) if (met.every(m => apart(m, e) > 7)) met.push(e);
    if (met.length < 2) continue;
    const mine = new Set([...part, ...ends]), way = new Set([met[0]]);
    for (const e of met.slice(1)) {
      const from = new Map([[e, -1]]), queue = [e]; let at = -1;
      for (const c of queue) { if (way.has(c)) { at = c; break; } for (const j of round(c, 1).sort((a, b) => apart(c, a) - apart(c, b))) if (mine.has(j) && !from.has(j)) { from.set(j, c); queue.push(j); } }
      for (; at >= 0; at = from.get(at)!) way.add(at);
    }
    for (const e of met) for (const c of join(e) ?? []) if (!onRoad[c]) way.add(c);
    out.push([...way]);
  }
  return out;
}

/** A map's rows as letters, one string a row. */
export const mapRows = (m: ZoneMap): string[] => m.rows.split('|').map(r => r.replace(/(\d+)(\D)/g, (_, n, c) => c.repeat(Number(n))));

/** Landmarks that are a way into the rock: a cave, a mine, a den, a dwarven door (in the zones named, or everywhere). Each has rock right behind it (scripts/wow-maps/terrain.py puts it there where WoW's own
 *  mountain isn't already), so the ground is cleared no further back than the model itself (Steve 2026-12-30, of Gnomeregan in open snow: "Shouldn't Gnomeragon be at the edge of the map?"). */
export const MOUTHS: Partial<Record<MarkKind, string>> = {
  gnomeregan: '*', mountaingate: '*', tunnelgate: 'dunmorogh lochmodan stormpeaks', dwarfgate: '*', dunalgaz: '*', grimbatol: '*', minehead: '*', koboldcamp: 'plains westfall redridge', crystals: 'jungle',
  yeticave: 'alterac forest crater snow borean', dragoncave: '*', wolfden: '*', barrow: 'teldrassil moonwood moonglade', timbermaw: '*', shadowhold: 'barrens felwood', shroomcave: '*', gruullair: '*', draenethyst: '*',
  minetent: '*', shaftzeon: '*', thornmaw: '*',
};
/** How much of a mouth's footing is behind its middle, and none of the ground past it cleared. */
const BACK = 0.7;
export const mouth = (kind: MarkKind, zone?: string, nth = 0): boolean => (kind === 'outpost' ? CAVE.test(POST[`${zone}/${nth}`] ?? '') : MOUTHS[kind] === '*' || !!MOUTHS[kind]?.split(' ').includes(zone ?? ''));
/** The outposts that are caves, dens and doors in a hillside, by what stands in their middle (villages.ts). */
const CAVE = /cave|titandoor|skulltunnel|slabden|goodden/, POST = Object.fromEntries(Object.values(VILLAGES).map(v => [v.at.replace('/outpost/', '/'), v.pieces[0]?.[0]]));

/** The lone buildings and small camps of a zone that WoW gives no name (villages.ts): they stand there, and are no place to find. */
export const unnamedIn = (id?: string) => Object.values(VILLAGES).filter(v => v.spot && v.at.startsWith(`${id}/`));
/** How much dearer a road is through an outpost: none goes to one, so none should run over it. */
const OFF_ROAD = 8;

/** Lay a zone out from its map. `markR`: each landmark's footing (m); `lairR`: the lair's (cells); `id`: whose bridges it has. */
export function layMap(map: ZoneMap, seed: number, markR: (k: MarkKind, zone?: string, nth?: number) => number, lairR = 4, id?: ZoneId): MapLayout {
  const W = map.w, H = map.h, n = W * H, ox = -W / 2, oz = -H / 2, wooded = map.rows.includes('w');
  const ground = new Uint8Array(n), wet = new Uint8Array(n), soft = new Uint8Array(n), traced = new Uint8Array(n), rim = (x: number, y: number) => x < 1 || y < 1 || x >= W - 1 || y >= H - 1;
  mapRows(map).forEach((row, y) => { for (let x = 0; x < W; x++) { const c = row[x], i = y * W + x; ground[i] = LETTER[c]; if (c === '~') wet[i] = 1; if (c === ',') soft[i] = 1; if (c === '=' || c === '%') traced[i] = 1; if (rim(x, y) && (ground[i] === OPEN || ground[i] === WOODS)) { ground[i] = ROCK; wet[i] = 0; } } }); // (its edge closed all round)
  const key = (i: number) => `${ox + i % W},${oz + Math.floor(i / W)}`, mid = (i: number): Vec => ({ x: (ox + i % W + 0.5) * C, z: (oz + Math.floor(i / W) + 0.5) * C });
  const at = (p: Vec) => { const x = Math.floor(p.x / C) - ox, y = Math.floor(p.z / C) - oz; return x < 0 || y < 0 || x >= W || y >= H ? -1 : y * W + x; };
  const vec = ([x, y]: readonly [number, number]): Vec => ({ x: (ox + x) * C, z: (oz + y) * C });
  const dig = (x: number, y: number, dry: boolean) => { if (rim(x, y)) return; const i = y * W + x; if (ground[i] !== OPEN) { ground[i] = OPEN; wet[i] = 0; } if (dry) wet[i] = 0; };
  /** Open ground round a point (m), `r` cells across from its middle; dry it too if asked. */
  const clear = (p: Vec, r: number, dry = false, back = Infinity) => { const cx = p.x / C - ox, cy = p.z / C - oz; for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) if (Math.hypot(x + 0.5 - cx, y + 0.5 - cy) <= r && cy - y - 0.5 <= back / C) dig(x, y, dry); };

  const fronts = [map.sett, map.rival?.name].flatMap(t => (t && !map.dungeon && WATERFRONT[t]) || []);
  // Its bridges' channels, dug to join the water under them up; and the bays some towns stand on.
  const plans = id ? spansOf(id) : [], bridges = plans.map(p => bridgeOf(p, [ox, oz], C)), deck = new Uint8Array(n), beneath = new Uint8Array(n);
  for (const { along, wide, deep } of [...plans, ...fronts].flatMap(p => p.cut ?? [])) for (let i = 0; i < n; i++) {
    const x = i % W, y = Math.floor(i / W); if (rim(x, y)) continue;
    const off = Math.min(...along.slice(1).map(([bx, by], k) => { const [ax, ay] = along[k], dx = bx - ax, dy = by - ay, t = Math.max(0, Math.min(1, ((x + 0.5 - ax) * dx + (y + 0.5 - ay) * dy) / (dx * dx + dy * dy))); return Math.hypot(x + 0.5 - ax - dx * t, y + 0.5 - ay - dy * t); }));
    if (off <= wide / 2) { ground[i] = deep ? DEEP : OPEN; wet[i] = deep ? 0 : 1; traced[i] = 0; }
  }

  // The settlement's yard, on whole cells, a cell clear round its walls; and the other side's town's.
  const yardAt = ([x, y]: [number, number]): Vec => ({ x: Math.round(x + ox) * C, z: Math.round(y + oz) * C }), yard = yardAt(map.settle), theirs = map.rival && yardAt(map.rival.at);
  const frontOf = (t: Vec) => (map.dungeon ? undefined : WATERFRONT[(t === yard ? map.sett : map.rival?.name) ?? '']), towns = theirs ? [yard, theirs] : [yard], size = (t: Vec) => (map.dungeon ? SETTLEMENT : sizeOf(t === yard ? map.sett : map.rival?.name));
  for (const t of towns) { const i = at(t), cx = i % W, cy = Math.floor(i / W), f = frontOf(t)?.sides ?? [], by = (s: Side) => (f.includes(s) ? 0 : 1), hw = size(t).wide / 2 / C, hd = size(t).deep / 2 / C; for (let y = cy - hd - by('n'); y < cy + hd + by('s'); y++) for (let x = cx - hw - by('w'); x < cx + hw + by('e'); x++) { dig(x, y, true); if (!rim(x, y)) traced[y * W + x] = 0; } }
  const lair = vec(map.lair), marks = [...map.marks.map(([name, kind, x, y]) => ({ name, kind, ...vec([x, y]) })), ...unnamedIn(id).map(v => ({ name: '', kind: 'outpost' as MarkKind, ...vec(v.spot!) }))];
  const bosses = (map.bosses ?? []).map(([boss, x, y]) => ({ boss, ...vec([x, y]) }));
  clear(lair, lairR);
  for (const b of bosses) clear(b, BOSS_ROOM);
  const nth: Record<string, number> = {}; const outposts: { x: number; z: number; r: number }[] = [];
  for (const m of marks) { const r = m.kind ? markR(m.kind, id, nth[m.kind] = (nth[m.kind] ?? -1) + 1) : 0; clear(m, r ? r / C + 1 : 1.5, false, m.kind && mouth(m.kind, id, nth[m.kind]) ? r * BACK : undefined); if (m.kind === 'outpost') outposts.push({ x: m.x, z: m.z, r }); }
  const camps = map.pockets.flatMap(([mob, tier, lone, homes], area) => homes.map(([x, y]) => ({ ...vec([x + 0.5, y + 0.5]), area, mob, tier, lone: !!lone })));
  for (const c of camps) clear(c, 1);
  // The bridges: water under them from bank to bank, deep each side so nobody wades there, and dry ground at both ends.
  bridges.forEach((b, k) => { if (b.pier) return; for (let i = 0; i < n; i++) {
    const q = mid(i), { t, s } = alongOf(b, q.x, q.z), at = Math.abs(t), by = Math.abs(s), half = C / 2 * (Math.abs(b.dx) + Math.abs(b.dz)), shore = b.long / 2 - ASHORE;
    if (at > b.long / 2 + ASHORE + 1 || by > Math.max(plans[k].reach ?? REACH, b.wide + C) || rim(i % W, Math.floor(i / W))) continue;
    const under = by < b.wide - 0.3 + half; // (any of it between the rails)
    if (at >= shore) { if (by < b.wide + 2) { ground[i] = OPEN; wet[i] = 0; if (under && at < b.long / 2) deck[i] = traced[i] = 1; } continue; }
    const cut = at < shore - 2;
    if (under) { ground[i] = OPEN; deck[i] = traced[i] = 1; if (cut) { wet[i] = b.over ? 0 : 1; if (b.over) beneath[i] = b.over === 'lava' ? 1 : b.over === 'drop' ? 2 : 3; } }
    else if (cut || (wet[i] && by < b.wide + C)) { ground[i] = b.over === 'lava' ? LAVA : b.over === 'drop' ? ROCK : b.over === 'gully' ? GULLY : DEEP; wet[i] = 0; }
  } });
  // (Where WoW's road crosses beside one, on ours: by the bridge, not through the water next to it.)
  const beside = new Uint8Array(n);
  if (!map.dungeon) for (let i = 0; i < n; i++) if (wet[i] && !deck[i]) { const q = mid(i); if (bridges.some(b => { const { t, s } = alongOf(b, q.x, q.z); return !b.pier && Math.abs(t) < b.long / 2 + 2 * C && Math.abs(s) < 9 * C; })) { traced[i] = 0; beside[i] = 1; } }
  // (Nor out over a lake: a ford is never more than three cells from dry land while there's a way round.)
  if (!map.dungeon) for (let i = 0; i < n; i++) if (wet[i] && !deck[i]) { const x = i % W, y = Math.floor(i / W); let far = true; for (let dy = -3; far && dy <= 3; dy++) for (let dx = -3; dx <= 3; dx++) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; const j = Y * W + X; if (deck[j] || (ground[j] !== DEEP && !wet[j])) { far = false; break; } } if (far) beside[i] = 1; }
  // The piers: dry ground at the shore end, the rest of the deck over water, water all round it, deep under its ship.
  for (const b of bridges) if (b.pier) for (let i = 0; i < n; i++) {
    const q = mid(i), { t, s } = alongOf(b, q.x, q.z), by = Math.abs(s), half = C / 2 * (Math.abs(b.dx) + Math.abs(b.dz)), at = t + b.long / 2, moored = b.ship && berthOf(b);
    if (rim(i % W, Math.floor(i / W)) || at < -ASHORE - 3) continue;
    const under = by < b.wide - 0.3 + half && at < b.long - 0.3 + half;
    if (at < ASHORE) { if (by < b.wide + 2) { ground[i] = OPEN; wet[i] = 0; if (under && at > 0) deck[i] = traced[i] = 1; } continue; }
    const built = !under && towns.some(o => Math.abs(q.x - o.x) < size(o).wide / 2 && Math.abs(q.z - o.z) < size(o).deep / 2); if (built) continue; // (never a town's own ground)
    if (under) { ground[i] = OPEN; deck[i] = traced[i] = 1; if (at > ASHORE + 2) wet[i] = 1; }
    else if (moored && Math.abs(t - moored.t) < moored.long / 2 + half && Math.abs(s - moored.s) < moored.beam / 2 + half) { ground[i] = DEEP; wet[i] = 0; }
    else if (at > ASHORE + 2 && at < b.long + C * 1.5 && by < b.wide + C * 1.5 && !wet[i] && ground[i] !== DEEP) { if (ground[i] === OPEN) wet[i] = 1; else ground[i] = DEEP; } // (a lake you can wade stays one)
  }

  // The towns on the water: whatever land lies off a side that meets it is dug away, right up to the town's edge.
  for (const t of towns) { const f = frontOf(t); if (f) for (let i = 0; i < n; i++) {
    const q = mid(i), out = (f.out ?? 3) * C, dx = q.x - t.x, dz = q.z - t.z, w = size(t).wide / 2, d = size(t).deep / 2; if (deck[i] || ground[i] === DEEP || (f.wade && wet[i])) continue;
    const off: Record<Side, number> = { n: -dz - d, s: dz - d, w: -dx - w, e: dx - w }, reach = (s: Side) => (f.sides.includes(s) ? out : 0);
    if (!f.sides.some(s => off[s] > 0) || (Object.keys(off) as Side[]).some(s => off[s] > reach(s)) || (rim(i % W, Math.floor(i / W)) && f.wade)) continue;
    if (bridges.some(b => !b.pier && Math.abs(alongOf(b, q.x, q.z).s) < b.wide + C && Math.abs(alongOf(b, q.x, q.z).t) < b.long / 2 + 2 * C)) continue; // (a bridge's own bank)
    ground[i] = f.wade ? OPEN : DEEP; wet[i] = f.wade ? 1 : 0; traced[i] = 0;
  } }
  /** Whether a cell is right by a town on the side it has its water: no road goes out that way, to wade. */
  const offShore = (q: Vec) => towns.some(t => frontOf(t)?.sides.some(s => { const o = SIDE_OUT[s], out = o.x ? (q.x - t.x) * o.x - size(t).wide / 2 : (q.z - t.z) * o.z - size(t).deep / 2, by = o.x ? Math.abs(q.z - t.z) - size(t).deep / 2 : Math.abs(q.x - t.x) - size(t).wide / 2; return out > 0 && out < 2 * C && by < 0; }));

  // Whatever can't be walked to from the settlement: a landmark or the lair is joined up by a way three cells
  // wide, the rest is closed.
  const start = at(yard), seen = new Uint8Array(n), todo = [start]; seen[start] = 1;
  if (map.apart) { const i = map.apart[1] * W + map.apart[0]; todo.push(i); seen[i] = 1; }
  const flood = () => { while (todo.length) { const i = todo.pop()!, x = i % W; for (const j of [x > 0 ? i - 1 : -1, x < W - 1 ? i + 1 : -1, i - W, i + W]) if (j >= 0 && j < n && !seen[j] && ground[j] === OPEN) { seen[j] = 1; todo.push(j); } } };
  flood();
  for (const p of [lair, ...bosses, ...marks.filter(m => m.kind), ...(theirs ? [theirs] : [])]) {
    const i = at(p); if (i < 0 || seen[i]) continue;
    const px = i % W, py = Math.floor(i / W); let best = -1, bd = Infinity;
    for (let j = 0; j < n; j++) if (seen[j]) { const d = Math.hypot(j % W - px, Math.floor(j / W) - py); if (d < bd) { bd = d; best = j; } }
    const bx = best % W, by = Math.floor(best / W), N = Math.ceil(bd);
    for (let t = 0; t <= N; t++) { const x = Math.round(px + (bx - px) * t / N), y = Math.round(py + (by - py) * t / N); for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) if (!rim(x + dx, y + dy)) { const j = (y + dy) * W + x + dx; dig(x + dx, y + dy, false); if (!seen[j]) { seen[j] = 1; todo.push(j); } } }
    flood();
  }
  for (let i = 0; i < n; i++) if (ground[i] === OPEN && !seen[i]) { ground[i] = ROCK; wet[i] = 0; }
  // (In a dungeon, which was laid out before its bridges: whoever stood where one is now, or in what was dug out beside it, stands on the nearest ground clear of them and of each other.)
  if (map.dungeon && bridges.length) {
    const offBridges = (q: Vec) => !bridges.some(b => { const { t, s } = alongOf(b, q.x, q.z); return Math.abs(t) < b.long / 2 + 4 && Math.abs(s) < b.wide + 4; }), inYard = (q: Vec) => Math.abs(q.x - yard.x) < SETTLEMENT.wide / 2 + 9 && Math.abs(q.z - yard.z) < SETTLEMENT.deep / 2 + 9;
    for (const c of camps) {
      const was = at(c); if (ground[was] === OPEN && offBridges(c)) continue;
      let best = -1, bd = LOST * C;
      for (let i = 0; i < n; i++) if (ground[i] === OPEN && !wet[i] && !deck[i]) { const q = mid(i), d = Math.hypot(q.x - c.x, q.z - c.z); if (d < bd && offBridges(q) && !inYard(q) && [i - 1, i + 1, i - W, i + W].every(j => ground[j] === OPEN) && !camps.some(o => o !== c && Math.hypot(o.x - q.x, o.z - q.z) < 9)) { bd = d; best = i; } }
      if (best >= 0) { const q = mid(best); c.x = q.x; c.z = q.z; }
    }
  }

  // The settlement's gates: one for each side a road to a landmark or the lair leaves by (a dungeon's: the way on in),
  // standing where the cheapest walk out crosses its walls.
  const noise = smooth(seed ^ 0x7f4a7c15, 4), cost = new Float64Array(n);
  const price = () => { for (let i = 0; i < n; i++) {
    const g = ground[i], x = i % W, y = Math.floor(i / W);
    if ((g !== OPEN && !(g === WOODS && !rim(x, y))) || (wet[i] && !deck[i] && offShore(mid(i)))) { cost[i] = 0; continue; }
    if (beside[i]) { cost[i] = COST.over; continue; }
    if (traced[i]) { cost[i] = COST.traced + (wet[i] && !deck[i] && !map.dungeon ? COST.ford : 0); continue; }
    let rock = 0;
    for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= W || Y >= H || ground[Y * W + X] !== OPEN) rock++; }
    cost[i] = 1 + rock * COST.rock + (wet[i] ? COST.water : 0) + (g === WOODS ? COST.woods : 0) + (noise(ox + x, oz + y) + 1) * COST.wander + (outposts.length && outposts.some(o => { const q = mid(i); return Math.hypot(q.x - o.x, q.z - o.z) < o.r + 2; }) ? OFF_ROAD : 0);
  } };
  price();
  const walker = new Walker(W, H, cost), hw = size(yard).wide / 2 + C, hd = size(yard).deep / 2 + C;
  /** Where the cheapest way from the settlement to `to` crosses the walls of the town at `t`. */
  const through = (t: Vec, to: Vec): MapLayout['gates'][number] => {
    const hw = size(t).wide / 2 + C, hd = size(t).deep / 2 + C, goal = at(to), way = walker.walk(start, i => i === goal)?.map(mid) ?? [], beyond = (q: Vec) => Math.abs(q.x - t.x) >= hw || Math.abs(q.z - t.z) >= hd;
    const out = (t === yard ? way.reverse() : way).find(beyond) ?? (t === yard ? to : yard);
    const rx = (out.x - t.x) / hw, rz = (out.z - t.z) / hd, h: Side = rx > 0 ? 'e' : 'w', v: Side = rz > 0 ? 's' : 'n', across = Math.abs(rx) >= Math.abs(rz), sea = frontOf(t)?.sides ?? [], side = across ? (sea.includes(h) ? v : h) : sea.includes(v) ? h : v; // (never on to the water)
    return { side, toward: out, at: gateAt(t, side, out, size(t).wide, size(t).deep) };
  };
  const rival = theirs && { yard: theirs, gate: through(theirs, theirs) };
  const gates: MapLayout['gates'] = [], sites = [...marks.filter(m => m.kind && m.kind !== 'outpost'), lair, ...(theirs ? [theirs] : [])], far = (p: Vec) => Math.hypot(p.x - yard.x, p.z - yard.z);
  const mains: Vec[] = []; // (the farthest place each gate's road goes to)
  for (const p of map.dungeon ? [lair] : sites.sort((a, b) => far(b) - far(a))) {
    if (gates.length === GATES) break;
    const g = through(yard, p);
    if (!gates.some(o => o.side === g.side)) mains.push(p), gates.push(g);
  }
  // (A town with one gate that WoW's own road goes on through, out by another side and on to somewhere: a gate there too, as Deadwind Pass's west road.)
  if (!map.dungeon && gates.length < GATES) {
    const out = (i: number, by = 0) => { const q = mid(i); return Math.abs(q.x - yard.x) >= hw + by || Math.abs(q.z - yard.z) >= hd + by; }, tried = new Uint8Array(n);
    for (let i = 0; i < n && gates.length < GATES; i++) if (traced[i] && cost[i] && !tried[i] && out(i) && !out(i, C * 2)) {
      const q = mid(i), rx = (q.x - yard.x) / hw, rz = (q.z - yard.z) / hd, side: Side = Math.abs(rx) >= Math.abs(rz) ? (rx > 0 ? 'e' : 'w') : rz > 0 ? 's' : 'n';
      if (gates.some(o => o.side === side) || frontOf(yard)?.sides.includes(side)) continue;
      const way = [i]; tried[i] = 1;
      for (const c of way) for (const j of [c - 1, c + 1, c - W, c + W, c - W - 1, c - W + 1, c + W - 1, c + W + 1]) if (j >= 0 && j < n && traced[j] && cost[j] && !tried[j] && out(j)) { tried[j] = 1; way.push(j); }
      const to = sites.find(p => p !== theirs && way.some(c => Math.hypot(mid(c).x - p.x, mid(c).z - p.z) < 12 * C));
      if (to) mains.push(to), gates.push({ side, toward: q, at: gateAt(yard, side, q, size(yard).wide, size(yard).deep) });
    }
  }
  /** The two cells of a gate's road, `t` cells out from it. */
  const ahead = (g: { side: Side; at: Vec }, t: number) => { const o = SIDE_OUT[g.side]; return [-1, 0].map(w => at({ x: g.at.x + o.x * (t + 0.5) * C + (o.z ? w * C : 0), z: g.at.z + o.z * (t + 0.5) * C + (o.x ? w * C : 0) })).filter(i => i >= 0 && !rim(i % W, Math.floor(i / W))); };
  const doors = rival ? [...gates, rival.gate] : gates;
  for (const g of doors) for (let t = 0; t <= GATE_ROAD + 2; t++) for (const i of ahead(g, t)) dig(i % W, Math.floor(i / W), t <= GATE_ROAD);
  price();

  // The roads (none in a dungeon: its halls are the way): from each gate to the farthest place its way leads, two cells
  // wide, then the other landmarks, the lair and the other side's town (its gate) off the nearest road. A road never runs
  // through a town: they start at its gates, and keep off the other side's walls.
  const onRoad = new Uint8Array(n), road = new Uint8Array(n);
  if (!map.dungeon) {
    for (let i = 0; i < n; i++) { const q = mid(i); if (Math.abs(q.x - yard.x) < hw && Math.abs(q.z - yard.z) < hd) cost[i] = 0; if (theirs && cost[i] && Math.abs(q.x - theirs.x) < hw + C && Math.abs(q.z - theirs.z) < hd + C) cost[i] = Math.abs(q.x - theirs.x) < hw - C && Math.abs(q.z - theirs.z) < hd - C ? 0 : cost[i] * COST.walls; }
    const front = (g: { side: Side; at: Vec }) => at({ x: g.at.x + SIDE_OUT[g.side].x * C * (GATE_ROAD + 0.5), z: g.at.z + SIDE_OUT[g.side].z * C * (GATE_ROAD + 0.5) }), fronts = gates.map(front), door = rival ? front(rival.gate) : -1;
    const ends = (p: Vec) => (p === theirs ? door : at(p)); // (their town's road ends at its gate)
    if (rival) cost[door] ||= 1;
    for (const f of fronts) { onRoad[f] = 1; cost[f] ||= 1; }
    const lay = (path: number[], wide: boolean) => { path.forEach(i => {
      onRoad[i] = road[i] = 1; if (ground[i] === WOODS) ground[i] = OPEN;
      const x = i % W, y = Math.floor(i / W), side = noise((ox + x) * 3, (oz + y) * 3) > 0, j = side ? i + 1 : i + W;
      if (wide && (side ? x < W - 2 : y < H - 2) && cost[j]) { onRoad[j] = road[j] = 1; if (ground[j] === WOODS) ground[j] = OPEN; }
    }); };
    mains.forEach((p, g) => { const path = walker.walk(ends(p), i => i === fronts[g]); if (path) lay(path, true); });
    for (const p of sites.sort((a, b) => far(a) - far(b))) { const i = ends(p); if (i >= 0 && cost[i]) { const path = walker.walk(i, j => !!onRoad[j]); if (path) lay(path, false); } }
    doors.forEach(g => { for (let t = 0; t <= GATE_ROAD; t++) for (const i of ahead(g, t)) { road[i] = 1; ground[i] = OPEN; } });
    // (The rest of WoW's own roads, its circuits and ways through: what no landmark's road took, joined on where it meets them. What leads only to the zone's closed edge, or stops short of anywhere, goes.)
    const rest = restOf(traced, cost, onRoad, W, H, i => walker.walk(i, j => !!onRoad[j])), was = road.slice();
    for (const path of rest) lay(path, true);
    for (let cut = true; cut;) { cut = false; for (const i of rest.flat().flatMap(i => [i, i + 1, i + W])) if (road[i] && !was[i] && [-1, 0, 1].flatMap(y => [-1, 0, 1].map(x => i + y * W + x)).filter(j => j !== i && road[j]).length < 2) { road[i] = onRoad[i] = 0; cut = true; } } // (no stubs where two meet)
    // (A bridge no road comes to at one end, or either: one's brought to it, over the bridge only if there's no way round.)
    for (let i = 0; i < n; i++) if (cost[i] && deck[i]) cost[i] = COST.over; else if (cost[i] && wet[i] && !map.dungeon) cost[i] = COST.over * 4;
    const loose: Bridge[] = [];
    for (const b of bridges) for (const e of b.pier ? [-1] as const : [-1, 1] as const) {
      const i = at(endOf(b, e, C)), x = i % W, y = Math.floor(i / W); if (b.pier && (i < 0 || !cost[i])) loose.push(b); if (i < 0 || !cost[i]) continue;
      if (!b.pier && [-1, 0, 1].some(dy => [-1, 0, 1].some(dx => onRoad[(y + dy) * W + x + dx] && !deck[(y + dy) * W + x + dx]))) continue;
      const path = walker.walk(i, j => !!onRoad[j]); if (path) lay(path, false); else if (b.pier) loose.push(b);
      if (b.pier && path) { const f = at(endOf(b, e, 1)); if (f >= 0 && ground[f] === OPEN && !deck[f]) road[f] = 1; } // (right up to its boards)
    }
    for (let i = 0; i < n; i++) { if (deck[i]) { const q = mid(i); if (!loose.some(b => { const { t, s } = alongOf(b, q.x, q.z); return Math.abs(t) < b.long / 2 + C && Math.abs(s) < b.wide + C; })) road[i] = 1; } } // (a road over water where there's no bridge is a ford, waded through; a pier from inside a town's green has no road to it)
  }

  const set = (f: (i: number) => boolean) => { const s = new Set<string>(); for (let i = 0; i < n; i++) if (f(i)) s.add(key(i)); return s; };
  const reached = (p: Vec) => { const i = at(p); return i >= 0 && ground[i] === OPEN; };
  const edge = (s: Side) => { const [dx, dy] = SIDE_STEP[s], len = dx ? H : W; let k = 0; for (let t = 0; t < len; t++) if (ground[dx ? t * W + (dx > 0 ? W - 1 : 0) : (dy > 0 ? H - 1 : 0) * W + t] === DEEP) k++; return k > len / 2; };
  // (An area whose every spot was cut off, in woods or rock no way leads to: its spots move to the nearest open ground,
  // wet if they were wet, or its mobs' quests couldn't be done (the bot playtest, 2026-12-23).)
  for (const area of new Set(camps.map(c => c.area))) {
    const mine = camps.filter(c => c.area === area); if (mine.some(reached)) continue;
    for (const c of mine) {
      const was = at(c); let best = -1, bd = LOST * C;
      for (let i = 0; i < n; i++) if (ground[i] === OPEN && !road[i]) { const q = mid(i), d = Math.hypot(q.x - c.x, q.z - c.z) + (was >= 0 && !!wet[was] !== !!wet[i] ? LOST * C / 2 : 0); if (d < bd) { bd = d; best = i; } }
      if (best >= 0) { const q = mid(best); c.x = q.x; c.z = q.z; }
    }
  }
  const alive = camps.filter(reached);
  return {
    box: { cx0: ox, cx1: ox + W - 1, cz0: oz, cz1: oz + H - 1 },
    open: set(i => ground[i] === OPEN), road: set(i => !!road[i] && ground[i] === OPEN), water: set(i => ground[i] === OPEN && !!wet[i]),
    ...(map.dungeon ? { paved: set(i => ground[i] === OPEN && !!traced[i] && !deck[i]), soft: set(i => ground[i] === OPEN && !!soft[i]) } : {}),
    lava: set(i => ground[i] === LAVA), deep: set(i => ground[i] === DEEP), woods: wooded ? set(i => ground[i] === WOODS && !rim(i % W, Math.floor(i / W))) : new Set(),
    sea: (['n', 's', 'e', 'w'] as Side[]).filter(edge), camps: alive, gates, lair, yard, bosses, bridges, deck: set(i => ground[i] === OPEN && !!deck[i]), skirt: !map.dungeon ? new Set<string>() : set(i => { const q = mid(i); return ground[i] === OPEN && bridges.some(b => [-0.5, 0.5].some(u => [-0.5, 0.5].some(v => { const { t, s } = alongOf(b, q.x + u * C, q.z + v * C); return Math.abs(t) < b.long / 2 && Math.abs(s) < b.wide + 1.7; }))); }), overLava: set(i => ground[i] === OPEN && beneath[i] === 1), overDrop: set(i => ground[i] === OPEN && beneath[i] === 2), gully: set(i => ground[i] === GULLY || (ground[i] === OPEN && beneath[i] === 3)), ...(rival ? { rival } : {}),
    // (Each landmark faces its nearest mobs, or the settlement if none are near.)
    anchors: marks.flatMap(m => {
      if (!m.kind) return [];
      const by = alive.reduce((b, c) => { const d = Math.hypot(c.x - m.x, c.z - m.z); return d < b.d ? { d, x: c.x, z: c.z } : b; }, { d: 60, x: yard.x, z: yard.z });
      return [{ kind: m.kind, x: m.x, z: m.z, rot: Math.atan2(by.x - m.x, by.z - m.z) }];
    }),
    places: [{ name: map.sett, x: yard.x, z: yard.z }, ...marks.slice(0, map.marks.length).map(m => ({ name: m.name, x: m.x, z: m.z }))], chests: map.chests.map(([x, y]) => vec([x + 0.5, y + 0.5])).filter(reached),
  };
}
