// What's left to do in a dungeon or raid of the Meeting Stone's, and whether it's completed (Steve 2026-12-24: "Completed is
// when there's nothing left to do e.g. all set pieces have been found from it, all locations in it have been explored etc").
// Counted: its bosses, its places, the rare elites that roam it, the companions and mounts that drop only there, and the pieces of the set its last
// boss leaves (found anywhere: several places leave the same set).
import { COMPANIONS, COMPANION_IDS, type CompanionId } from '../engine/companions';
import { GUARDIANS, guardianIn, type GuardianId } from '../engine/guardians';
import { SETS, type ClassId, type ItemKind, type SetTier } from '../engine/loot';
import { mapOf } from '../engine/maps';
import { MOUNT_IDS, mountDef } from '../engine/mounts';
import { ZONE_RARES } from '../engine/rares';
import type { Step } from '../engine/rifts';
import type { Recent } from '../engine/types';
import type { WildKind } from '../engine/world';

/** What a character has done and found; the rare elites, companions and mounts are every character's. */
export interface Found {
  cls: ClassId; recent: Pick<Recent, 'rifts' | 'places'>; kills: Record<string, number>;
  rares?: Record<string, number>; pets?: readonly string[]; mounts?: readonly string[];
  piece: (kind: ItemKind, set: SetTier) => boolean;
}
export type LeftKind = 'bosses' | 'places' | 'rares' | 'pets' | 'mounts' | 'set';
export interface Tally { kind: LeftKind; got: number; of: number }

/** A place's bosses, its last (its guardian) among them. */
export const bossesAt = (k: WildKind): GuardianId[] => mapOf(k)?.bosses?.map(b => b[0] as GuardianId) ?? [guardianIn(k)!];
/** Companions named for no zone whose mobs live in just one all the same. */
const ONLY: Partial<Record<CompanionId, WildKind>> = { corehound: 'blackrockdepths', mechanopeep: 'gnomeregan', crashin: 'gnomeregan' };
/** Whether a find is this place's own: what also drops elsewhere never holds a dungeon open. */
const ownDrop = (k: WildKind, d: { zones?: string[]; types: string[] }) => d.zones ? d.zones.length === 1 && d.zones[0] === k : d.types.every(t => GUARDIANS[t as GuardianId]?.zone === k);

/** Each thing to do or find at a step of the road, how many of them are and how many there are (none of a kind: left out). */
export function tallies(st: Step, f: Found): Tally[] {
  const k = st.zone, last = guardianIn(k), out: Tally[] = [];
  const add = <T>(kind: LeftKind, all: readonly T[], got: (x: T) => boolean) => { if (all.length) out.push({ kind, got: all.filter(got).length, of: all.length }); };
  add('bosses', bossesAt(k), b => b === last ? !!f.recent.rifts?.includes(st.id) : !!f.kills[b]);
  add('places', [-1, ...mapOf(k)!.marks.keys()].map(i => i + 1), i => !!f.recent.places?.[k]?.includes(i)); // (its way in, then its landmarks: placesOf)
  add('rares', ZONE_RARES[k] ?? [], r => !!f.rares?.[r.name]);
  add('pets', COMPANION_IDS.filter(id => ONLY[id] === k || ownDrop(k, COMPANIONS[id])), id => !!f.pets?.includes(id));
  add('mounts', MOUNT_IDS.filter(id => { const from = mountDef(id).from; return !!from && ownDrop(k, from); }), id => !!f.mounts?.includes(id));
  if (st.set !== null) { const set = st.set; add('set', Object.keys(SETS[set][f.cls].pieces) as ItemKind[], p => f.piece(p, set)); }
  return out;
}
/** Nothing left to do there. */
export const completed = (st: Step, f: Found) => tallies(st, f).every(t => t.got >= t.of);
