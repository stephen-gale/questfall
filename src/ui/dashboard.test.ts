import { describe, expect, it } from 'vitest';
import { ARMOUR_SLOTS, type ClassId, type SetTier } from '../engine/loot';
import { accountLine, heroLine, hhmm, losses, purse } from './dashboard';
import { ZONE_RARES } from '../engine/rares';
import { lookKey, parseProfile } from './profile';
import { emptyStats } from './stats';

const hero = (cls: ClassId, tiers: SetTier[], more = {}) => ({ stats: emptyStats(), profile: parseProfile(JSON.stringify({ cls, level: 60, cap60: true, looks: tiers.flatMap(t => ARMOUR_SLOTS.map(sl => lookKey(sl, t))), ...more })) });

describe('the home screen\'s figures', () => {
  it('counts a set only once all eight pieces are found', () => {
    const h = hero('mage', [0, 3]);
    h.profile.looks!.push(lookKey('head', 4));
    expect(heroLine(h).sets).toBe(2);
    expect([heroLine(h).setsAll, heroLine(hero('dreadknight', [9])).setsAll, heroLine(hero('dreadknight', [9])).sets]).toEqual([13, 4, 1]);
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
