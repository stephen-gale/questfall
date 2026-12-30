import { describe, expect, it } from 'vitest';
import { ARMOUR_SLOTS, CLASSES, type ClassId, type SetTier } from '../engine/loot';
import { achievementsOf, share } from './achievements';
import { accountLine, completion, heroLine, hhmm, losses, purse, setsDone } from './dashboard';
import { COMPANION_IDS } from '../engine/companions';
import { MOUNT_IDS, mountDef } from '../engine/mounts';
import { ZONE_RARES } from '../engine/rares';
import { lookKey, parseProfile } from './profile';
import { emptyStats } from './stats';

const hero = (cls: ClassId, tiers: SetTier[], more = {}) => ({ stats: emptyStats(), profile: parseProfile(JSON.stringify({ cls, level: 60, cap60: true, looks: tiers.flatMap(t => ARMOUR_SLOTS.map(sl => lookKey(sl, t))), ...more })) });

describe('the home screen\'s figures', () => {
  it('counts a set only once all eight pieces are found', () => {
    const h = hero('mage', [0, 3]);
    h.profile.looks!.push(lookKey('head', 4));
    expect(setsDone(h.profile)).toEqual([0, 3]);
  });
  it('counts a character\'s achievements, of their own class\'s and side\'s, those reached but not yet given too', () => {
    const h = { ...hero('dreadknight', [], { race: 'orc', level: 20, found: { pets: ['cobra'], mounts: [] }, pets: ['cobra'] }), stats: { ...emptyStats(), earned: { quests50: 1, quests1: 1 } } }; // (the first quest's is no more)
    expect(heroLine(h).achievements).toEqual([2, achievementsOf('dreadknight', 'horde').length]);
  });
  it('shares a count out in per cent, never rounded up', () => {
    expect([share(8, 554), share(0, 554), share(553, 554), share(554, 554), share(29, 100), share(1, 1200, 2), share(1 - 1e-4, 1, 2)]).toEqual(['1.4%', '0%', '99.8%', '100%', '29.0%', '0.08%', '99.99%']);
  });
  it('is complete with a character of every class on each side at every achievement (Steve 2026-12-30)', () => {
    const done = (cls: ClassId, side: 'alliance' | 'horde', part = 1) => { const list = achievementsOf(cls, side), all = { pets: [...COMPANION_IDS], mounts: [...MOUNT_IDS], found: { pets: [...COMPANION_IDS], mounts: MOUNT_IDS.filter(id => mountDef(id).from) } }; return { ...hero(cls, [], { level: 1, race: side === 'alliance' ? 'human' : cls === 'paladin' ? 'bloodelf' : 'orc', ...all }), stats: { ...emptyStats(), earned: Object.fromEntries(list.slice(0, Math.floor(list.length * part)).map(a => [a.id, 1])) } }; };
    const every = CLASSES.flatMap(c => [done(c, 'alliance'), done(c, 'horde')]);
    expect(every.length).toBe(20); expect(share(completion(every), 1, 2)).toBe('100%');
    expect(completion([])).toBe(0); expect(completion(every.slice(0, 10))).toBeCloseTo(.5);
    expect(completion([done('mage', 'alliance'), done('mage', 'alliance', .5)])).toBeCloseTo(.05); // (a second of the same adds nothing)
  });
  it('counts what two characters share once, and sets by class', () => {
    const a = hero('mage', [0], { rides: true, mounts: ['brown'] }), one = accountLine([a], emptyStats());
    expect(accountLine([a, a], emptyStats()).mounts).toEqual(one.mounts);
    expect(accountLine([a, a], emptyStats()).sets[0]).toBe(1);
    expect(accountLine([a, hero('priest', [0])], emptyStats()).sets).toEqual([2, 9 * 13 + 4]);
  });
  it('says what goes with a character deleted', () => {
    const a = hero('mage', [0], { rides: false, mounts: [], found: { pets: ['cobra', 'toothy'], mounts: [] } }), b = { ...hero('priest', [], { rides: false, mounts: [], found: { pets: ['cobra', 'murky'], mounts: ['deathcharger'] } }), stats: { ...emptyStats(), rares: { [ZONE_RARES.plains![0].name]: 1 } } };
    expect([losses([a, b], 0), losses([a, b], 1), losses([a, a], 0)]).toEqual(['1 companion and 1 gear set', '1 companion, 1 mount and 1 rare elite', '']);
  });
  it('writes time and money short', () => {
    expect(hhmm(3600 * 12 + 65)).toBe('12h 01m');
    expect([purse(99), purse(12345), purse(1234567)]).toEqual([99, 12300, 1230000]);
  });
});
