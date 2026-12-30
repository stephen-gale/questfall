// The figures on the home screen (Steve 2026-12-24: "more like a dashboard"): a line for each character, and
// what the account holds in all. Only read here, from each character's profile and stats as they're kept.
import { ARMOUR_SLOTS, CLASSES, tiersOf, type ClassId, type SetTier } from '../engine/loot';
import { COMPANION_IDS } from '../engine/companions';
import { MOUNT_IDS } from '../engine/mounts';
import { homeSide } from '../engine/sides';
import { ZONE_RARES } from '../engine/rares';
import { tally } from './achievements';
import { hasLook, type Profile } from './profile';
import { earnedBy, emptyStats, migrateStats, rollUp, type Stats } from './stats';

export interface Hero { profile: Profile; stats: Stats }

/** Stats as stored for a character waiting in the roster. */
export function parseStats(json: string | null): Stats {
  try { return { ...emptyStats(), ...migrateStats(JSON.parse(json ?? '{}') as Partial<Stats>) }; } catch { return emptyStats(); }
}

const RARE_NAMES = [...new Set(Object.values(ZONE_RARES).flat().map(r => r.name))];
/** The class sets a character has found every piece of armour of, by tier. (As transmog collects them: kept once sold.) */
export const setsDone = (p: Profile): SetTier[] => tiersOf(p.cls).filter(t => ARMOUR_SLOTS.every(sl => hasLook(p, sl, t)));

/** A character's line: the achievements they've earned, of all there are for them. */
export function heroLine({ profile, stats }: Hero) {
  const { earned, total } = tally(earnedBy(profile.level, profile, stats), undefined, profile.cls, homeSide(profile.race));
  return { achievements: [earned, total], played: stats.timePlayed };
}

/** Total completion (Steve 2026-12-30: "20 characters at 100% achievements"), 0 to 1: a character of every class on each side, each
 *  worth the same, by the achievements it has. Of two of a class on one side, the one further along counts; one not made counts nothing. */
export function completion(heroes: Hero[]): number {
  const best = new Map<string, number>();
  for (const h of heroes) {
    const slot = `${h.profile.cls} ${homeSide(h.profile.race)}`, [have, all] = heroLine(h).achievements;
    best.set(slot, Math.max(best.get(slot) ?? 0, have / all));
  }
  return [...best.values()].reduce((n, x) => n + x, 0) / (CLASSES.length * 2);
}

/** The account's: what's collected by anyone, once each. */
export function accountLine(heroes: Hero[], account: Stats) {
  const any = (of: (p: Profile) => readonly string[]) => new Set(heroes.flatMap(h => of(h.profile)));
  const sets = new Set(heroes.flatMap(h => setsDone(h.profile).map((t): `${ClassId}:${SetTier}` => `${h.profile.cls}:${t}`)));
  const pets = any(p => p.pets ?? []), mounts = any(p => p.mounts ?? []);
  return {
    companions: [COMPANION_IDS.filter(c => pets.has(c)).length, COMPANION_IDS.length],
    mounts: [MOUNT_IDS.filter(m => mounts.has(m)).length, MOUNT_IDS.length],
    rares: [RARE_NAMES.filter(n => account.rares?.[n]).length, RARE_NAMES.length],
    sets: [sets.size, CLASSES.reduce((n, c) => n + tiersOf(c).length, 0)],
  };
}

/** What the account would have no more without one of its characters, in words; '' if nothing. `heroes` with only their own finds (parseProfile with none shared). */
export function losses(heroes: Hero[], k: number): string {
  const count = (hs: Hero[]) => accountLine(hs, hs.reduce((a, h) => rollUp(a, h.stats), emptyStats()));
  const all = count(heroes), left = count(heroes.filter((_, i) => i !== k));
  const some = ([['companions', 'companion'], ['mounts', 'mount'], ['rares', 'rare elite'], ['sets', 'gear set']] as const).map(([f, one]) => [all[f][0] - left[f][0], one] as const).filter(([n]) => n > 0).map(([n, one]) => `${n} ${one}${n > 1 ? 's' : ''}`);
  return some.length > 1 ? `${some.slice(0, -1).join(', ')} and ${some.at(-1)}` : some[0] ?? '';
}

/** Time played, in hours and minutes: "12h 05m". */
export const hhmm = (sec: number) => `${Math.floor(sec / 3600)}h ${String(Math.floor(sec / 60) % 60).padStart(2, '0')}m`;
/** Money on a row, short enough to leave the name its room: no copper past a gold, no silver past a hundred. */
export const purse = (c: number) => { const to = c >= 1000000 ? 10000 : c >= 10000 ? 100 : 1; return Math.floor(c / to) * to; };
