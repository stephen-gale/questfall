import { beforeEach, describe, expect, it, vi } from 'vitest';
import { figureFor } from './models';
import { loadProfile, saveProfile } from './profile';
import { changeRace, changeSex, characters, newCharacter } from './roster';

const kept = new Map<string, string>();
beforeEach(() => {
  kept.clear();
  vi.stubGlobal('localStorage', { getItem: (k: string) => kept.get(k) ?? null, setItem: (k: string, v: string) => void kept.set(k, v), removeItem: (k: string) => void kept.delete(k) });
});

describe('a man or a woman', () => {
  it('is kept with the character, in play or put away, through a change of race', () => {
    newCharacter('knight', 'Ann', 'dwarf', 'she'); const p = loadProfile();
    expect(figureFor(p)).toBe('knight_dwarf_f'); saveProfile(p); expect(loadProfile().sex).toBe('she');
    newCharacter('mage', 'Bob', 'human', 'he');
    const ann = characters().find(r => !r.active)!;
    expect(characters().map(r => figureFor(r))).toEqual(['mage_m', 'knight_dwarf_f']);
    changeRace(ann.id, 'orc'); expect(figureFor(characters()[1])).toBe('knight_orc_f');
    changeSex(ann.id, 'he'); expect(figureFor(characters()[1])).toBe('knight_orc');
  });
});
