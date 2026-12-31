// What stands between a dungeon's way in and its boss (Steve 2026-12-25: "have bosses be where they should be, and ... players can speed
// run but risk pulling too many mobs, or clear them out as they go"). `standInWay` puts packs on the way in to him as the zone's
// made, where too few stand by it; `sparePacks` leaves out those that are too many.
import { guardianIn } from './guardians';
import { alongOf, isRift, MAPS } from './maps';
import { route } from './nav';
import { inTown } from './town';
import { leavesBe } from './temper';
import { DIABLO, PLAYER, RIFT, VARIANTS, type EnemyType } from './tuning';
import type { Vec } from './types';
import { BY_WATER, collide, standable, type CampDef, type Zone, type ZoneKind } from './world';

/** Where you step into a dungeon and which way you face. */
export interface RiftSpot { at: Vec; face: number }

const apart = (a: Vec, b: Vec) => Math.hypot(a.x - b.x, a.z - b.z);
/** Open ground all round a spot, `r` m out. */
const roomy = (z: Zone, p: Vec, r: number) => standable(z, p) && Array.from({ length: 8 }, (_, k) => k * Math.PI / 4).every(a => standable(z, { x: p.x + Math.sin(a) * r, z: p.z + Math.cos(a) * r }));
/** By the tents at the way in, where nothing touches you: a pack there gives up the moment you hit it. */
const byTents = (z: Zone, p: Vec) => !!z.town && inTown(z.town, p, RIFT.clear);
/** On a bridge, or at its foot: they wait past it. */
const onBridge = (z: Zone, p: Vec) => !!z.bridges?.some(b => { const { t, s } = alongOf(b, p.x, p.z); return Math.abs(t) < b.long / 2 + 4 && Math.abs(s) < b.wide + 4; });
/** A pack that fights you. */
const pack = (k: ZoneKind, c: CampDef) => !c.boss && c.enemies.some(t => !leavesBe(t, k));
/** One of the small camps set where WoW has them (`bands`): never moved, nor left out while others can be. */
const own = (z: Zone, c: CampDef) => z.kind !== 'town' && (c.area ?? 0) >= MAPS[z.kind].pockets.length;
/** Whether a raid has a string of bosses on the way to its last (not Onyxia's, Gruul's or Magtheridon's lairs). */
export const manyBosses = (k: ZoneKind) => k !== 'town' && (MAPS[k].bosses?.length ?? 0) > 2;

/** Where a dungeon's or raid's last boss stands, WoW's own spot for him (Steve 2026-12-24, so you make your way through). */
export function bossRoom(z: Zone): Vec {
  const last = guardianIn(z.kind), room = z.camps.find(c => c.boss && c.enemies[0] === last), l = room ?? z.lairs[z.kind] ?? z.flight.land;
  return { x: l.x, z: l.z };
}
/** (Looked up once a zone: it's a walk over the whole place.) */
const spots = new WeakMap<Zone, RiftSpot>();
/** Where you step into a dungeon: its way in, a little down the way to the boss, clear of the tents there and of its mobs. */
export function riftSpot(z: Zone): RiftSpot {
  let s = spots.get(z); if (!s) spots.set(z, s = findSpot(z));
  return { at: { ...s.at }, face: s.face };
}
function findSpot(z: Zone): RiftSpot {
  const land = z.flight.land, way = route(z, land, [bossRoom(z)])?.way ?? [];
  const outside = (p: Vec) => !(z.town && inTown(z.town, p, RIFT.tents));
  const n = way.findIndex(p => outside(p) && roomy(z, p, PLAYER.radius + 0.6) && z.camps.every(c => apart(c, p) >= RIFT.clear));
  const at = n >= 0 && apart(way[n], land) < RIFT.inside ? way[n] : land, on = way[Math.min(way.length - 1, Math.max(0, n) + 4)] ?? bossRoom(z);
  return { at: { ...at }, face: Math.atan2(on.x - at.x, on.z - at.z) };
}
/** Where a Spirit Healer hovers and how she's turned. */
export interface HealerSpot { healer: Vec; rot: number }
/** How far (m) from where a ghost rises the Spirit Healer hovers (least, most), the room she's given if there is any, and how far she's turned from the camera at most. */
export const HEALER = { near: 2, far: 4.4, wings: 2.6, body: 0.9, turn: 0.55 };
/** The Spirit Healer at a dungeon's or raid's way in (Steve 2026-12-29: "at every dungeon spawn point"): by where a ghost rises (`at`), up the screen from it as in a graveyard,
 *  clear of walls and furniture, wings and all if there's room. */
function healerBy(z: Zone, seed: number, at: Vec): HealerSpot {
  const clear = (p: Vec, r: number) => { if (!roomy(z, p, r)) return false; const q = { ...p }; collide(seed, q, r); return apart(p, q) < 0.05; };
  let best: Vec = { x: at.x, z: at.z - HEALER.near }, least = Infinity;
  for (let d = HEALER.near; d <= HEALER.far; d += 0.4) for (let a = 0; a < 24; a++) {
    const off = a * Math.PI / 12, p = { x: at.x + Math.sin(off) * d, z: at.z - Math.cos(off) * d };
    // (Straight up the screen first, then a little further that way, then round to the sides; below you last of all.)
    const cost = (1 - Math.cos(off)) * 4 + (d - HEALER.near) + (clear(p, HEALER.wings) ? 0 : clear(p, HEALER.body) ? 5 : 100);
    if (cost < least - 1e-9) { least = cost; best = p; }
  }
  const to = Math.atan2(at.x - best.x, at.z - best.z);
  return { healer: best, rot: Math.max(-HEALER.turn, Math.min(HEALER.turn, to)) };
}
const healers = new WeakMap<Zone, { at: Vec; all: HealerSpot[] }>();
/** Every Spirit Healer in a place: over its graveyards and, in a dungeon or raid, where you rise (`at`: `Rift.at`). The same list each time it's asked. */
export function healersIn(z: Zone, seed: number, at?: Vec): HealerSpot[] {
  if (!at) return z.graveyards ?? NONE;
  let h = healers.get(z);
  if (!h || h.at.x !== at.x || h.at.z !== at.z) healers.set(z, h = { at: { ...at }, all: [healerBy(z, seed, at), ...(z.graveyards ?? [])] });
  return h.all;
}
const NONE: HealerSpot[] = [];
const wayIn = (z: Zone) => route(z, riftSpot(z).at, [bossRoom(z)])?.way ?? [];
const beside = (way: Vec[], c: Vec) => way.some(p => apart(p, c) < RIFT.beside);

/** A raid's round: from the way in to each of its bosses, the nearest next, and the last of them last. */
function round(z: Zone): Vec[] {
  const last = bossRoom(z), left = z.camps.filter(c => c.boss && c.enemies[0] !== guardianIn(z.kind)), way: Vec[] = [];
  let at = riftSpot(z).at;
  while (left.length) {
    const next = left.reduce((a, b) => (apart(b, at) < apart(a, at) ? b : a));
    left.splice(left.indexOf(next), 1);
    const leg = route(z, at, [next])?.way;
    if (leg) { way.push(...leg); at = { x: next.x, z: next.z }; }
  }
  return [...way, ...route(z, at, [last])?.way ?? []];
}

/** The packs left out: along the way in to the last boss at most RIFT.packs of them stand (more in a raid with a string of
 *  bosses, and a last number on the round of them all), those the least of the way hangs on left out first. Some places had sixty and more and took
 *  four times as long as the rest (the bot playtest, 2026-12-25). Off the way they all stand. */
const spareOf = new WeakMap<Zone, Set<number>>();
export function sparePacks(z: Zone): Set<number> {
  let out = spareOf.get(z); if (out) return out;
  spareOf.set(z, out = new Set(z.camps.filter(c => pack(z.kind, c) && byTents(z, c)).map(c => c.id)));
  const thin = (way: Vec[], most: number, keep: (c: CampDef) => boolean) => {
    const far: number[] = []; way.forEach((p, k) => far.push(k ? far[k - 1] + apart(p, way[k - 1]) : 0));
    // How far along the way each stands, in order.
    const on = z.camps.filter(c => pack(z.kind, c) && !out!.has(c.id) && beside(way, c))
      .map(c => ({ c, at: far[way.reduce((a, p, k) => (apart(p, c) < apart(way[a], c) ? k : a), 0)] })).sort((a, b) => a.at - b.at);
    while (on.length > most) {
      const gap = (k: number) => (on[k + 1]?.at ?? far[far.length - 1]) - (on[k - 1]?.at ?? 0);
      const may = on.map((_, k) => k).filter(k => !keep(on[k].c)); if (!may.length) return;
      const [gone] = on.splice(may.reduce((a, k) => (gap(k) < gap(a) ? k : a)), 1);
      out!.add(gone.c.id);
    }
  };
  // (And none by the tents.)
  const way = wayIn(z), many = manyBosses(z.kind);
  thin(way, RIFT.packs[many ? 1 : 0], c => own(z, c));
  if (many) thin(round(z), RIFT.packs[2], c => beside(way, c) || own(z, c));
  return out;
}

/** The camps that stand down in Diablo mode: at twenty strong, a zone's camps stood where they do ran into one crowd of hundreds. None that's left
 *  is within DIABLO.apart m of another (or of its own kind, the second number); every kind keeps DIABLO.keep camps, as does each place that's held. */
const crowdOf = new WeakMap<Zone, Set<number>>();
export function standDown(z: Zone): Set<number> {
  const got = crowdOf.get(z); if (got) return got;
  const spare = isRift(z.kind) ? sparePacks(z) : null, all = z.camps.filter(c => !c.boss && !c.who && !c.rare && !spare?.has(c.id)), kept: CampDef[] = [];
  const kinds = new Map(all.map(c => [c, new Set(c.enemies.map(familyOf))])), kin = (a: CampDef, b: CampDef) => [...kinds.get(a)!].some(k => kinds.get(b)!.has(k));
  for (const c of all) if (!kept.some(o => { const d = apart(o, c); return d < DIABLO.apart[0] || d < DIABLO.apart[1] && kin(o, c); })) kept.push(c);
  // (A kind, or a place that's held, left with too few: as many more of its camps as it needs, those furthest from the rest first.)
  const back = (its: CampDef[]) => {
    const left = its.filter(c => !kept.includes(c)); let n = its.length - left.length;
    for (; n < DIABLO.keep && left.length; n++) {
      const clear = left.map(c => Math.min(...kept.map(o => apart(o, c)))), k = clear.indexOf(Math.max(...clear)); kept.push(...left.splice(k, 1));
    }
  };
  for (const t of new Set(all.flatMap(c => c.enemies))) back(all.filter(c => c.enemies.includes(t)));
  for (const h of new Set(all.flatMap(c => c.held ?? []))) back(all.filter(c => c.held === h));
  const on = new Set(kept), out = new Set(all.filter(c => !on.has(c)).map(c => c.id)); crowdOf.set(z, out); return out;
}
/** What it's one of: its family of variants, else itself. */
const familyOf = (t: EnemyType): number | EnemyType => { const k = VARIANTS.findIndex(v => v.kinds.includes(t) || !!v.lead?.includes(t)); return k < 0 ? t : k; };

/** A dungeon just laid out: wherever the way in to its boss runs RIFT.bare m with no pack by it, the nearest pack from off the way
 *  stands on it instead, so there's no walking up to him. (Some places had their boss a few strides from the door, or their packs
 *  all down side passages.) */
export function standInWay(z: Zone) {
  const way = wayIn(z), room = bossRoom(z), moved = new Set<CampDef>();
  let run = 0;
  for (let k = 1; k < way.length; k++) {
    const p = way[k];
    run = z.camps.some(c => pack(z.kind, c) && apart(c, p) < RIFT.beside) ? 0 : run + apart(p, way[k - 1]);
    if (run < RIFT.bare || apart(p, way[0]) < RIFT.clear + 3 || apart(p, room) < RIFT.clear || z.camps.some(c => c.boss && apart(c, p) < RIFT.clear) || byTents(z, p) || onBridge(z, p) || !roomy(z, p, 1.6)) continue;
    const from = z.camps.filter(c => pack(z.kind, c) && !own(z, c) && !moved.has(c) && !beside(way, c) && !c.enemies.some(e => BY_WATER.includes(e))).sort((a, b) => apart(a, p) - apart(b, p))[0];
    if (!from) return;
    from.x = p.x; from.z = p.z; from.was = from.area; delete from.area; moved.add(from); run = 0; // (no longer one of its area's)
  }
  spots.delete(z); // (its packs have moved since it was found)
}
