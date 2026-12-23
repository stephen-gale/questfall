import { describe, expect, it } from 'vitest';
import { CLASSES } from '../engine/loot';
import { ENOUGH, famousNames, randomName, sexOf } from './famousNames';
import { figureOf } from './models';
import { cleanName, NAME_MAX } from './profile';
import { RACES, RACES_FOR } from './races';

describe('starting names', () => {
  it("fit the class's figure: men for the Knight's, women for the Rogue's and Mage's", () => {
    for (const c of CLASSES) expect(sexOf(c)).toBe(figureOf(c).startsWith('knight') ? 'he' : 'she');
  });
  it('every race and class a character may be has famous names of its own, topped up from its race where few', () => {
    for (const c of CLASSES) for (const r of RACES_FOR[c]) {
      const { own, rest } = famousNames(c, r), all = [...own, ...rest];
      expect(own.length, `${r} ${c}`).toBeGreaterThan(0);
      expect(all.length, `${r} ${c}`).toBeGreaterThanOrEqual(ENOUGH);
      expect(new Set(all).size, `${r} ${c}`).toBe(all.length);
      for (const n of all) { expect(n.length).toBeLessThanOrEqual(NAME_MAX); expect(cleanName(n)).toBe(n); }
    }
  });
  it('the die never gives the same name twice running, whatever the race (older characters may be a race their class no longer allows)', () => {
    for (const c of CLASSES) for (const r of RACES) {
      const { own, rest } = famousNames(c, r); let was = '';
      for (let i = 0; i < 60; i++) { const n = randomName(c, r, was); expect([...own, ...rest]).toContain(n); expect(n).not.toBe(was); was = n; }
    }
  });
});
