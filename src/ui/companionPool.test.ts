// The companions shared by every character (companionPool.ts).
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { addCompanion, loadProfile, saveProfile } from './profile';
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
