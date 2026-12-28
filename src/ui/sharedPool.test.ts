// What each character has found (sharedPool.ts), its own; and all of it shared, when that's on (SHARED).
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { addCompanion, addMount, buyMount, buyRiding, loadProfile, lookKey, ownMounts, ownPets, parseProfile, saveProfile } from './profile';
import { applyBundle, localBundle, parseBundle } from './cloud';
import { ARMOUR_SLOTS } from '../engine/loot';
import { accountLine, parseStats } from './dashboard';
import { findsById, foundOf } from './sharedPool';
import { SHARED } from '../engine/tuning';
import { characters, deleteCharacter, newCharacter, selectCharacter, activeId } from './roster';

const kept = new Map<string, string>();
beforeEach(() => {
  kept.clear(); SHARED.on = true;
  vi.stubGlobal('localStorage', { getItem: (k: string) => kept.get(k) ?? null, setItem: (k: string, v: string) => void kept.set(k, v), removeItem: (k: string) => void kept.delete(k) });
});
const store = (k: string, v: unknown) => kept.set(k, JSON.stringify(v));

describe('with nothing shared, as it is now', () => {
  beforeEach(() => { SHARED.on = false; });
  it('each character has only what it found, and can find what another has', () => {
    newCharacter('knight', 'Ann'); const ann = activeId()!; addCompanion(loadProfile(), 'cobra'); addMount(loadProfile(), 'deathcharger');
    newCharacter('mage', 'Bea'); const bea = loadProfile(); expect([bea.pets ?? [], bea.mounts ?? []]).toEqual([[], []]);
    expect(addCompanion(bea, 'cobra')).toBe(true); addCompanion(bea, 'crawdad');
    selectCharacter(ann); expect(loadProfile()).toMatchObject({ pets: ['cobra'], mounts: ['deathcharger'], petOut: 'cobra' });
  });
  it('one that had another\'s out or ridden loses it, but keeps what it bought', () => {
    const c = { cls: 'mage', level: 60, cap60: true, rides: true, swiftRides: true, pets: ['cobra', 'toothy'], petOut: 'toothy', mounts: ['deathcharger', 'timberwolf'], mount: 'deathcharger', found: { pets: ['cobra'], mounts: [] } };
    store('laststand-character', c); store('laststand-roster', { active: 'a', chars: { b: { character: JSON.stringify({ cls: 'knight', found: { pets: ['toothy'], mounts: ['deathcharger'] } }) } } });
    const p = loadProfile(); expect(p).toMatchObject({ pets: ['cobra'], mounts: ['timberwolf'], mount: 'timberwolf' }); expect(p.petOut ?? null).toBeNull(); expect(foundOf(p).pets).toEqual(['cobra']);
  });
});

describe('companions are shared', () => {
  it('those each character had before are joined, under today\'s names', () => {
    store('laststand-character', { cls: 'mage', pets: ['murki', 'toothy'], petOut: 'toothy' });
    store('laststand-roster', { active: 'a', chars: { b: { character: JSON.stringify({ cls: 'knight', pets: ['toothy', 'frosty'] }) }, c: { character: null } } });
    const p = loadProfile();
    expect([...p.pets!].sort()).toEqual(['frosty', 'murky', 'toothy']); expect(p.petOut).toBe('toothy');
  });
  it('one found is every character\'s, a new one\'s too, and goes when who found it does', () => {
    newCharacter('knight', 'Ann'); const ann = activeId()!, p = loadProfile();
    expect(addCompanion(p, 'cobra')).toBe(true); expect(p.petOut).toBe('cobra');
    newCharacter('mage', 'Bea'); const bea = loadProfile();
    expect(bea.pets).toEqual(['cobra']); expect(bea.petOut ?? null).toBeNull(); expect(addCompanion(bea, 'cobra')).toBe(false);
    addCompanion(bea, 'crawdad'); bea.petOut = 'cobra'; saveProfile(bea);
    const own = loadProfile(); expect([own.pets!.length, ownPets(own)]).toEqual([2, ['crawdad']]);
    deleteCharacter(ann);
    const left = loadProfile(); expect(left.pets).toEqual(['crawdad']); expect(left.petOut).toBeNull();
  });
  it('one found by another shows on going back, with your own still out', () => {
    newCharacter('knight', 'Ann'); const ann = activeId()!; addCompanion(loadProfile(), 'cobra');
    newCharacter('mage', 'Bea'); addCompanion(loadProfile(), 'crawdad'); selectCharacter(ann);
    const p = loadProfile(); expect([...p.pets!].sort()).toEqual(['cobra', 'crawdad']); expect(p.petOut).toBe('cobra');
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
  });
  it('one found is every character\'s, ridden once each has the riding, and goes when who found it does', () => {
    store('laststand-character', rider({ mounts: [] })); newCharacter('knight', 'Ann'); const ann = activeId()!;
    addMount(loadProfile(), 'deathcharger');
    newCharacter('mage', 'Bea');
    const bea = loadProfile(); expect(bea.mounts).toEqual(['deathcharger']); expect(bea.mount).toBeUndefined(); expect(addMount(bea, 'deathcharger')).toBe(false);
    Object.assign(bea, { level: 60, gold: 1e6 }); expect(buyRiding(bea)).toBe(true); expect(bea.mount).toBeUndefined();
    expect(buyRiding(bea, true)).toBe(true); expect(bea.mount).toBe('deathcharger');
    expect(buyMount(bea, 'timberwolf')).toBe(true); expect(ownMounts(bea)).toEqual(['timberwolf']);
    deleteCharacter(ann); expect(loadProfile()).toMatchObject({ mounts: ['timberwolf'], mount: 'timberwolf' });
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

describe('finds from before each character kept its own', () => {
  const char = (more: object) => JSON.stringify({ cls: 'mage', level: 60, cap60: true, rides: true, swiftRides: true, ...more }), kills = (k: object) => JSON.stringify({ kills: k });
  it('go to those who have them and killed what drops them, and nothing is lost', () => {
    const pets = ['cobra', 'crawdad', 'toothy', 'murky'];
    store('laststand-companions', pets); store('laststand-mounts', ['deathcharger', 'warhorse']);
    kept.set('laststand-character', char({ name: 'Ann', pets, mounts: ['deathcharger', 'warhorse', 'timberwolf'] })); kept.set('laststand-stats', kills({ serpent: 9, crab: 1 }));
    store('laststand-roster', { active: 'a', chars: {
      b: { character: char({ name: 'Bea', pets: ['cobra', 'crawdad', 'toothy'], mounts: ['deathcharger'] }), stats: kills({ makrura: 5, rivendere: 1 }) },
      c: { character: char({ name: 'Cat', level: 20, pets: ['cobra'], mounts: ['deathcharger'] }), stats: kills({ serpent: 1, rivendere: 3 }) } } });
    const p = loadProfile();
    expect([...p.pets!].sort()).toEqual([...pets].sort()); expect([...p.mounts!].sort()).toEqual(['deathcharger', 'timberwolf', 'warhorse']);
    const by = findsById();
    expect([by.get('a')!.pets, by.get('b')!.pets, by.get('c')!.pets]).toEqual([['cobra', 'toothy', 'murky'], ['crawdad', 'toothy'], ['cobra']]);
    expect([by.get('a')!.mounts, by.get('b')!.mounts, by.get('c')!.mounts]).toEqual([['warhorse'], ['deathcharger'], []]);
    expect(kept.has('laststand-companions') || kept.has('laststand-mounts')).toBe(false);
    deleteCharacter('b'); const left = loadProfile();
    expect([...left.pets!].sort()).toEqual(['cobra', 'murky', 'toothy']); expect([...left.mounts!].sort()).toEqual(['timberwolf', 'warhorse']);
  });
  it('one nobody has any more (whose finder was deleted) stays, with the one in play', () => {
    store('laststand-companions', ['cobra']); newCharacter('mage', 'Bea'); expect(loadProfile().pets).toEqual(['cobra']);
    newCharacter('rogue', 'Cat'); expect(loadProfile().pets).toEqual(['cobra']);
  });
  it('GitHub\'s older save is sorted out as it\'s loaded, and a character deleted there stays gone here', () => {
    newCharacter('knight', 'Ann'); const ann = activeId()!; addCompanion(loadProfile(), 'cobra');
    newCharacter('mage', 'Bea'); addCompanion(loadProfile(), 'crawdad');
    const here = new Map(kept); deleteCharacter(ann); const b = parseBundle(JSON.stringify(localBundle()))!;
    kept.clear(); for (const [k, v] of here) kept.set(k, v);
    addCompanion(loadProfile(), 'toothy'); applyBundle(b); expect([...loadProfile().pets!].sort()).toEqual(['crawdad', 'toothy']);
    applyBundle({ ...b, companions: '["murky"]' }); expect(loadProfile().pets).toContain('murky');
  });
});

describe('the account without a deleted character', () => {
  it('keeps their time played and nothing else', async () => {
    const st = (more: object) => JSON.stringify({ kills: {}, earned: {}, ...more });
    kept.set('laststand-character', JSON.stringify({ cls: 'mage', level: 60, cap60: true, rides: false, mounts: [], found: { pets: ['cobra'], mounts: [] } }));
    kept.set('laststand-stats', st({ timePlayed: 100, enemiesDefeated: 5, rares: { Bushtail: 1 } }));
    const earned = { pets1: 1, pets5: 2, rares1: 3, 'class-mage': 4, 'class-rogue': 5, 'pets-all': 6 };
    store('laststand-roster', { active: 'a', chars: { b: { character: JSON.stringify({ cls: 'rogue', level: 60, cap60: true, found: { pets: ['toothy', 'murky', 'crawdad', 'frosty'], mounts: ['deathcharger'] }, looks: ARMOUR_SLOTS.map(sl => lookKey(sl, 0)) }), stats: st({ timePlayed: 50, enemiesDefeated: 7, rares: { Bushtail: 1, Fenros: 2 }, earned: { level10: 1, level60: 1 } }) } } });
    store('laststand-account', { timePlayed: 175, enemiesDefeated: 12, classes: { mage: 60, rogue: 60 }, rares: { Bushtail: 2, Fenros: 2 }, earned });
    const open = async () => { vi.resetModules(); const s = await import('./stats'), r = await import('./roster'); for (const c of r.characters()) s.noteClass(c.cls, c.level); return { a: s.getAccountStats(), s }; };
    const { a: all } = await open(); expect(all).toMatchObject({ timePlayed: 175, enemiesDefeated: 12, rares: { Bushtail: 2, Fenros: 2 } });
    deleteCharacter('b');
    const { a, s } = await open(); expect(a).toMatchObject({ timePlayed: 175, enemiesDefeated: 5, classes: { mage: 60 } }); expect(a.rares).toEqual({ Bushtail: 1 });
    s.trackTime(5); s.saveStats();
    // Every count of the account's, as if they'd never been.
    const line = (st: typeof a) => accountLine(characters().map(r => ({ profile: parseProfile(r.character), stats: parseStats(r.stats) })), st);
    expect(line(a)).toMatchObject({ companions: [1, 45], mounts: [0, 107], rares: [1, expect.any(Number)], sets: [0, expect.any(Number)] });
 expect((await open()).a.timePlayed).toBe(180);
  });
});
