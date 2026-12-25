// The figures on the home screen (Steve 2026-12-24: "more like a dashboard"): a line for each character, and the
// account's under them. Only read here, from each character's profile and stats as they're kept.
import { ARMOUR_SLOTS, CLASSES, tiersOf, type ClassId, type SetTier } from '../engine/loot';
import { COMPANION_IDS } from '../engine/companions';
import { MOUNT_IDS } from '../engine/mounts';
import { ROAD, stepOf } from '../engine/rifts';
import { ZONE_RARES } from '../engine/rares';
import { pointsOf } from './achievements';
import { hasLook, type Profile } from './profile';
import { emptyStats, migrateStats, type Stats } from './stats';

export interface Hero { profile: Profile; stats: Stats }

/** Stats as stored for a character waiting in the roster. */
export function parseStats(json: string | null): Stats {
  try { return { ...emptyStats(), ...migrateStats(JSON.parse(json ?? '{}') as Partial<Stats>) }; } catch { return emptyStats(); }
}

const RARE_NAMES = [...new Set(Object.values(ZONE_RARES).flat().map(r => r.name))];
/** The class sets a character has found every piece of armour of, by tier. (As transmog collects them: kept once sold.) */
export const setsDone = (p: Profile): SetTier[] => tiersOf(p.cls).filter(t => ARMOUR_SLOTS.every(sl => hasLook(p, sl, t)));

/** A character's line. */
export const heroLine = ({ profile, stats }: Hero) => ({
  points: pointsOf(stats.earned), sets: setsDone(profile).length, setsAll: tiersOf(profile.cls).length, dungeons: [(profile.recent?.rifts ?? []).filter(stepOf).length, ROAD.length] as [number, number], played: stats.timePlayed,
});

/** The account's: what's collected by anyone, once each. Time and rares are the account's own, so a deleted character's still count. */
export function accountLine(heroes: Hero[], account: Stats) {
  const any = (of: (p: Profile) => readonly string[]) => new Set(heroes.flatMap(h => of(h.profile)));
  const sets = new Set(heroes.flatMap(h => setsDone(h.profile).map((t): `${ClassId}:${SetTier}` => `${h.profile.cls}:${t}`)));
  const pets = any(p => p.pets ?? []), mounts = any(p => p.mounts ?? []);
  return {
    companions: [COMPANION_IDS.filter(c => pets.has(c)).length, COMPANION_IDS.length],
    mounts: [MOUNT_IDS.filter(m => mounts.has(m)).length, MOUNT_IDS.length],
    rares: [RARE_NAMES.filter(n => account.rares?.[n]).length, RARE_NAMES.length],
    points: heroes.reduce((n, h) => n + pointsOf(h.stats.earned), pointsOf(account.earned)), // (the shared achievements are kept on the account, once)
    sets: [sets.size, CLASSES.reduce((n, c) => n + tiersOf(c).length, 0)],
    played: account.timePlayed,
  };
}

/** Time played, in hours and minutes: "12h 05m". */
export const hhmm = (sec: number) => `${Math.floor(sec / 3600)}h ${String(Math.floor(sec / 60) % 60).padStart(2, '0')}m`;
/** Money on a row, short enough to leave the name its room: no copper past a gold, no silver past a hundred. */
export const purse = (c: number) => { const to = c >= 1000000 ? 10000 : c >= 10000 ? 100 : 1; return Math.floor(c / to) * to; };
