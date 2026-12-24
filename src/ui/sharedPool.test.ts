// What every character shares (sharedPool.ts): the companions, and the mounts found.
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { addCompanion, addMount, buyMount, buyRiding, loadProfile, saveProfile } from './profile';
import { applyBundle, localBundle, parseBundle } from './cloud';
import { deleteCharacter, newCharacter, selectCharacter, activeId } from './roster';

const kept = new Map<string, string>();
beforeEach(() => {
  kept.clear();
  vi.stubGlobal('localStorage', { getItem: (k: string) => kept.get(k) ?? null, setItem: (k: string, v: string) => void kept.set(k, v), removeItem: (k: string) => void kept.delete(k) });
});
const store = (k: string, v: unknown) => kept.set(k, JSON.stringify(v));

describe('companions are shared', () => {
  it('those each character had before are joined, under today\'s names', () => {
    store('laststand-character', { cls: 'mage', pets: ['murki', 'toothy'], petOut: 'toothy' });
    store('laststand-roster', { active: 'a', chars: { b: { character: JSON.stringify({ cls: 'knight', pets: ['toothy', 'frosty'] }) }, c: { character: null } } });
    const p = loadProfile();
    expect([...p.pets!].sort()).toEqual(['frosty', 'murky', 'toothy']); expect(p.petOut).toBe('toothy');
  });
  it('one found is every character\'s, a new one\'s too, and outlives who found it', () => {
    newCharacter('knight', 'Ann'); const ann = activeId()!, p = loadProfile();
    expect(addCompanion(p, 'cobra')).toBe(true); expect(p.petOut).toBe('cobra');
    newCharacter('mage', 'Bea'); const bea = loadProfile();
    expect(bea.pets).toEqual(['cobra']); expect(bea.petOut ?? null).toBeNull(); expect(addCompanion(bea, 'cobra')).toBe(false);
    addCompanion(bea, 'crawdad'); deleteCharacter(ann);
    expect(loadProfile().pets).toEqual(['cobra', 'crawdad']);
  });
  it('one found by another shows on going back, with your own still out', () => {
    newCharacter('knight', 'Ann'); const ann = activeId()!; addCompanion(loadProfile(), 'cobra');
    newCharacter('mage', 'Bea'); addCompanion(loadProfile(), 'crawdad'); selectCharacter(ann);
    const p = loadProfile(); expect(p.pets).toEqual(['cobra', 'crawdad']); expect(p.petOut).toBe('cobra');
  });
  it('GitHub\'s copy carries them, and loading one never loses this device\'s', () => {
    const p = loadProfile(); addCompanion(p, 'cobra'); const b = parseBundle(JSON.stringify(localBundle()))!;
    kept.clear(); addCompanion(loadProfile(), 'toothy'); applyBundle(b);
    expect([...loadProfile().pets!].sort()).toEqual(['cobra', 'toothy']);
    applyBundle({ ...b, companions: null }); expect(loadProfile().pets).toContain('toothy'); // (a save from before they were shared)
  });
  it('opening the game doesn\'t count as a save, which would hide a newer one on GitHub', () => {
    saveProfile(loadProfile()); store('laststand-character', { cls: 'mage', pets: ['toothy'] }); const rev = kept.get('laststand-save-rev');
    loadProfile(); expect(kept.get('laststand-save-rev')).toBe(rev);
  });
});

describe('the mounts found are shared, not those bought', () => {
  const rider = (more = {}) => ({ cls: 'mage', level: 60, cap60: true, rides: true, swiftRides: true, gold: 1e6, ...more });
  it('those each character had found before are joined; what each bought stays its own', () => {
    store('laststand-character', rider({ mounts: ['blackram', 'warwolf'], mount: 'blackram' }));
    store('laststand-roster', { active: 'a', chars: { b: { character: JSON.stringify(rider({ mounts: ['timberwolf', 'deathcharger'] })) }, c: { character: null } } });
    const p = loadProfile();
    expect([...p.mounts!].sort()).toEqual(['blackram', 'deathcharger', 'warwolf']); expect(p.mount).toBe('blackram');
    expect(JSON.parse(kept.get('laststand-mounts')!).sort()).toEqual(['deathcharger', 'warwolf']);
  });
  it('one found is every character\'s, ridden once each has the riding, and outlives who found it', () => {
    store('laststand-character', rider({ mounts: [] })); newCharacter('knight', 'Ann'); const ann = activeId()!;
    addMount(loadProfile(), 'deathcharger');
    newCharacter('mage', 'Bea'); deleteCharacter(ann);
    const bea = loadProfile(); expect(bea.mounts).toEqual(['deathcharger']); expect(bea.mount).toBeUndefined(); expect(addMount(bea, 'deathcharger')).toBe(false);
    Object.assign(bea, { level: 60, gold: 1e6 }); expect(buyRiding(bea)).toBe(true); expect(bea.mount).toBeUndefined();
    expect(buyRiding(bea, true)).toBe(true); expect(bea.mount).toBe('deathcharger');
    expect(buyMount(bea, 'timberwolf')).toBe(true); newCharacter('rogue', 'Cat'); expect(loadProfile().mounts).toEqual(['deathcharger']);
  });
  it('a mount its class taught stays its own; the same one found is every character\'s', () => {
    store('laststand-character', { ...rider({ rides: false, swiftRides: false, mounts: [] }), cls: 'paladin' }); const p = loadProfile();
    expect(buyRiding(p)).toBe(true); expect(loadProfile().mounts).toEqual(['warhorse']);
    newCharacter('mage', 'Bea'); expect(loadProfile().mounts).toEqual([]);
    addMount(loadProfile(), 'warhorse'); newCharacter('rogue', 'Cat'); expect(loadProfile().mounts).toEqual(['warhorse']);
  });
  it('GitHub\'s copy carries them, and loading one never loses this device\'s', () => {
    addMount(loadProfile(), 'deathcharger'); const b = parseBundle(JSON.stringify(localBundle()))!;
    kept.clear(); addMount(loadProfile(), 'warwolf'); applyBundle(b);
    expect([...loadProfile().mounts!].sort()).toEqual(['deathcharger', 'warwolf']);
    applyBundle({ ...b, mounts: null }); expect(loadProfile().mounts).toContain('warwolf');
  });
});
