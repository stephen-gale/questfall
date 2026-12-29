// What's left to do in a zone (the flight master's list), and in a dungeon or raid of the Meeting Stone's, and whether it's completed (Steve 2026-12-24: "Completed is
// when there's nothing left to do"). Counted in a dungeon: its bosses, the rare elites that roam it, the companions and mounts that drop only there, and
// the set pieces anyone in it leaves your class (setDrops.ts; found anywhere). Never its bosses' other loot, and no exploring (Steve
// 2026-12-28: "Set pieces yes but other drops are not required to collect"; "Companions and mounts should be needed too").
import { COMPANIONS, COMPANION_IDS, type CompanionId } from '../engine/companions';
import { GUARDIANS, guardianIn, metBy, type GuardianId } from '../engine/guardians';
import { armsAt, type BossArm } from '../engine/bossLoot';
import { type ClassId, type ItemKind, type SetTier, type ShotWith } from '../engine/loot';
import { MAPS, mapOf } from '../engine/maps';
import { mapFor } from '../engine/maps/pact';
import { mountDef, mountsFor } from '../engine/mounts';
import { rareId, ZONE_RARES } from '../engine/rares';
import { piecesAt, piecesFrom, type SetDrop } from '../engine/setDrops';
import { villainsIn } from '../engine/villains';
import type { Step } from '../engine/rifts';
import type { Faction } from '../engine/sides';
import type { Recent } from '../engine/types';
import type { WildKind } from '../engine/world';

/** What a character has done and found; the rare elites, companions and mounts are every character's. */
export interface Found {
  cls: ClassId; side?: Faction; recent: Pick<Recent, 'rifts' | 'places'>; kills: Record<string, number>;
  rares?: Record<string, number>; villains?: Record<string, number>; pets?: readonly string[]; mounts?: readonly string[];
  piece: (kind: ItemKind, set: SetTier) => boolean;
}
export type LeftKind = 'bosses' | 'places' | 'villains' | 'rares' | 'pets' | 'mounts' | 'set';
export interface Tally { kind: LeftKind; got: number; of: number }

/** A place's bosses, its last (its guardian) among them (for a side, those it meets). */
export const bossesAt = (k: WildKind, side?: Faction): GuardianId[] => mapOf(k)?.bosses?.map(b => b[0] as GuardianId).filter(b => metBy(b, side)) ?? [guardianIn(k)!];
/** What somebody in a dungeon leaves a class: `who` a boss, a rare elite's name, or `trash`, its ordinary mobs. */
export interface Leavings { who: string; as: 'boss' | 'rare' | 'trash'; arms: BossArm[]; pieces: SetDrop[] }
/** Everyone's own at a step of the road that `cls` can use (a Hunter who shoots with `shot`): its bosses in the order they're met, its rare elites, its
 *  ordinary mobs. The bosses with nothing of their own for them are in it too, empty-handed. */
export function dropsAt(st: Pick<Step, 'zone' | 'set'>, cls: ClassId, side?: Faction, shot?: ShotWith): Leavings[] {
  const any = (l: Leavings) => l.arms.length > 0 || l.pieces.length > 0;
  return [
    ...bossesAt(st.zone, side).map((who): Leavings => ({ who, as: 'boss', arms: armsAt([who], cls, shot), pieces: piecesFrom(st, who, cls) })),
    ...(ZONE_RARES[st.zone] ?? []).map((r): Leavings => ({ who: r.name, as: 'rare', arms: armsAt([rareId(r.name)], cls, shot), pieces: piecesFrom(st, rareId(r.name), cls) })).filter(any),
    ...[{ who: 'trash', as: 'trash', arms: [], pieces: piecesFrom(st, `trash:${st.zone}`, cls) } satisfies Leavings].filter(any),
  ];
}
/** Companions named for no zone whose mobs live in just one all the same. */
const ONLY: Partial<Record<CompanionId, WildKind>> = { corehound: 'blackrockdepths', mechanopeep: 'gnomeregan', crashin: 'gnomeregan' };
/** Whether a find is this place's own: what also drops elsewhere never holds a dungeon open. */
const ownDrop = (k: WildKind, d: { zones?: string[]; types: string[] }) => d.zones ? d.zones.length === 1 && d.zones[0] === k : d.types.every(t => GUARDIANS[t as GuardianId]?.zone === k);

/** Each thing to do or find at a step of the road, how many of them are and how many there are (none of a kind: left out). */
export function tallies(st: Step, f: Found): Tally[] {
  const k = st.zone, last = guardianIn(k), out: Tally[] = [];
  const add = <T>(kind: LeftKind, all: readonly T[], got: (x: T) => boolean) => { if (all.length) out.push({ kind, got: all.filter(got).length, of: all.length }); };
  add('bosses', bossesAt(k, f.side), b => b === last ? !!f.recent.rifts?.includes(st.id) : !!f.kills[b]);
  add('rares', ZONE_RARES[k] ?? [], r => !!f.rares?.[r.name]);
  add('pets', COMPANION_IDS.filter(id => ONLY[id] === k || ownDrop(k, COMPANIONS[id])), id => !!f.pets?.includes(id));
  add('mounts', mountsFor(f).filter(id => { const from = mountDef(id).from; return !!from && ownDrop(k, from); }), id => !!f.mounts?.includes(id));
  const pieces = new Map(piecesAt(st, bossesAt(k, f.side), f.cls).map(d => [`${d.set} ${d.kind}`, d]));
  add('set', [...pieces.values()], d => f.piece(d.kind, d.set));
  return out;
}
/** Nothing left to do there. */
export const completed = (st: Step, f: Found) => tallies(st, f).every(t => t.got >= t.of);

/** Each thing to do or find in a zone (Steve 2026-12-27, after the addon All The Things): its boss, its places as your side
 *  finds them, its named villains (those your side fights), its rare elites, and every companion and rare mount its own mobs can leave, those got elsewhere counted too. */
export function zoneTallies(k: WildKind, side: Faction, f: Omit<Found, 'piece'>): Tally[] {
  const boss = guardianIn(k), out: Tally[] = [], mobs = new Set<string>(MAPS[k].pockets.map(p => p[0]));
  const add = <T>(kind: LeftKind, all: readonly T[], got: (x: T) => boolean) => { if (all.length) out.push({ kind, got: all.filter(got).length, of: all.length }); };
  const here = (d: { zones?: string[]; types: string[] }) => d.zones ? d.zones.includes(k) : d.types.some(t => mobs.has(t) || t === boss);
  add('bosses', boss ? [boss] : [], b => !!f.kills[b]);
  add('places', [-1, ...mapFor(k, side).marks.keys()].map(i => i + 1), i => !!f.recent.places?.[k]?.includes(i)); // (its way in, then its landmarks: placesOf)
  add('villains', villainsIn(k, side), v => !!f.villains?.[v.name]);
  add('rares', ZONE_RARES[k] ?? [], r => !!f.rares?.[r.name]);
  add('pets', COMPANION_IDS.filter(id => here(COMPANIONS[id])), id => !!f.pets?.includes(id));
  add('mounts', mountsFor(f).filter(id => { const from = mountDef(id).from; return !!from && here(from); }), id => !!f.mounts?.includes(id));
  return out;
}
/** How much of it all is done, in whole per cent: 100 only when nothing's left. */
export const doneOf = (all: readonly Tally[]) => { const of = all.reduce((n, t) => n + t.of, 0); return of ? Math.floor(all.reduce((n, t) => n + t.got, 0) / of * 100) : 100; };
