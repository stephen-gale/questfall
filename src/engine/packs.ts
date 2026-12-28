// What stands between a dungeon's way in and its boss (Steve 2026-12-25: "have bosses be where they should be, and ... players can speed
// run but risk pulling too many mobs, or clear them out as they go"). `standInWay` puts packs on the way in to him as the zone's
// made, where too few stand by it; `sparePacks` leaves out those that are too many.
import { guardianIn } from './guardians';
import { alongOf, MAPS } from './maps';
import { route } from './nav';
import { inTown } from './town';
import { PASSIVE, PLAYER, RIFT } from './tuning';
import type { Vec } from './types';
import { BY_WATER, standable, type CampDef, type Zone, type ZoneKind } from './world';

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
const pack = (c: CampDef) => !c.boss && c.enemies.some(t => !PASSIVE.includes(t));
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
  spareOf.set(z, out = new Set(z.camps.filter(c => pack(c) && byTents(z, c)).map(c => c.id)));
  const thin = (way: Vec[], most: number, keep: (c: CampDef) => boolean) => {
    const far: number[] = []; way.forEach((p, k) => far.push(k ? far[k - 1] + apart(p, way[k - 1]) : 0));
    // How far along the way each stands, in order.
    const on = z.camps.filter(c => pack(c) && !out!.has(c.id) && beside(way, c))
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

/** A dungeon just laid out: wherever the way in to its boss runs RIFT.bare m with no pack by it, the nearest pack from off the way
 *  stands on it instead, so there's no walking up to him. (Some places had their boss a few strides from the door, or their packs
 *  all down side passages.) */
export function standInWay(z: Zone) {
  const way = wayIn(z), room = bossRoom(z), moved = new Set<CampDef>();
  let run = 0;
  for (let k = 1; k < way.length; k++) {
    const p = way[k];
    run = z.camps.some(c => pack(c) && apart(c, p) < RIFT.beside) ? 0 : run + apart(p, way[k - 1]);
    if (run < RIFT.bare || apart(p, way[0]) < RIFT.clear + 3 || apart(p, room) < RIFT.clear || z.camps.some(c => c.boss && apart(c, p) < RIFT.clear) || byTents(z, p) || onBridge(z, p) || !roomy(z, p, 1.6)) continue;
    const from = z.camps.filter(c => pack(c) && !own(z, c) && !moved.has(c) && !beside(way, c) && !c.enemies.some(e => BY_WATER.includes(e))).sort((a, b) => apart(a, p) - apart(b, p))[0];
    if (!from) return;
    from.x = p.x; from.z = p.z; from.was = from.area; delete from.area; moved.add(from); run = 0; // (no longer one of its area's)
  }
  spots.delete(z); // (its packs have moved since it was found)
}
