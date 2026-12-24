// The Lore Library says something of every place and boss in the game (the types see to that), and every name in it is filled in.
import { describe, expect, it } from 'vitest';
import { GUARDIAN_IDS } from '../../engine/guardians';
import { ZONES } from '../../engine/world';
import { REGIONS } from '../achievements';
import { bossesIn, bossLore, fillNames, placeLore } from './index';

describe('the Lore Library', () => {
  it('fills in every name', () => {
    for (const text of [...ZONES.map(placeLore), ...GUARDIAN_IDS.map(bossLore)]) expect(text).not.toMatch(/[{}]|\b[Tt]he [Tt]he\b|undefined/);
  });
  it('lists every place once, and every boss at his own', () => {
    expect(REGIONS.flatMap(r => r.zones).sort()).toEqual([...ZONES].sort());
    expect(ZONES.flatMap(bossesIn).sort()).toEqual([...GUARDIAN_IDS].sort());
  });
  it('writes a "The" small unless it starts a sentence', () => {
    expect(fillNames('{barrens} are dry. {barrens} end at {barrens}.')).toBe('The Barrens are dry. The Barrens end at the Barrens.');
  });
});
