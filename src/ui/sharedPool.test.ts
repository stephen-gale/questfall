// What every character shares (sharedPool.ts): the companions, and the mounts found.
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { strengthen, canStrengthen, buildOf, addCompanion, addMount, buyMount, buyRiding, loadProfile, saveProfile } from './profile';
import { enchantMat } from './sharedPool';
import { ENCHANT } from '../engine/tuning';
import { epicItem } from '../engine/loot';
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
  it('GitHub\'s copy carries them, and loading one never loses this device\'s', () => {
    addMount(loadProfile(), 'deathcharger'); const b = parseBundle(JSON.stringify(localBundle()))!;
    kept.clear(); addMount(loadProfile(), 'warwolf'); applyBundle(b);
    expect([...loadProfile().mounts!].sort()).toEqual(['deathcharger', 'warwolf']);
    applyBundle({ ...b, mounts: null }); expect(loadProfile().mounts).toContain('warwolf');
  });
});

describe('The enchanting material', () => {
  it('is every character\'s, and what it strengthens is one\'s own, for good, whatever is worn there', () => {
    newCharacter('knight', 'Ann'); const p = loadProfile(); enchantMat.add(ENCHANT.cost[0] + 1);
    expect(strengthen(p, 'head')).toBe(false); // (not before level 60)
    p.level = 60; p.worn.head = epicItem('knight', 'head', 1, 2); const was = buildOf(p).kit!.armour;
    expect(canStrengthen(p)).toBe(true); expect(strengthen(p, 'head')).toBe(true); expect(enchantMat.have()).toBe(1);
    expect(canStrengthen(p)).toBe(false); expect(strengthen(p, 'head')).toBe(false); expect(enchantMat.have()).toBe(1);
    const now = buildOf(p).kit!.armour; expect(now.armour).toBe(was.armour);
    for (const k of Object.keys(was) as (keyof typeof was)[]) if (k !== 'armour') expect((now[k] as number) / (was[k] as number)).toBeCloseTo(1 + ENCHANT.step);
    p.worn.head = epicItem('knight', 'head', 2, 3); saveProfile(p); expect(loadProfile().strength).toEqual({ head: 1 });
    newCharacter('mage', 'Bea'); expect(enchantMat.have()).toBe(1); expect(loadProfile().strength).toBeUndefined();
  });
  it('stops at the last step', () => {
    const p = loadProfile(); p.level = 60; enchantMat.add(1000);
    for (let k = 0; k < ENCHANT.cost.length; k++) expect(strengthen(p, 'weapons')).toBe(true);
    expect(strengthen(p, 'weapons')).toBe(false); expect(enchantMat.have()).toBe(1000 - ENCHANT.cost.reduce((a, b) => a + b, 0));
  });
  it('comes with GitHub\'s copy as it was there; a save from before it leaves this device\'s', () => {
    enchantMat.add(9); const b = parseBundle(JSON.stringify(localBundle()))!; enchantMat.add(-4);
    applyBundle({ ...b, arcanite: null }); expect(enchantMat.have()).toBe(5); applyBundle(b); expect(enchantMat.have()).toBe(9);
  });
});
