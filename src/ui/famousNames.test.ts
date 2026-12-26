import { describe, expect, it } from 'vitest';
import { CLASSES } from '../engine/loot';
import { ENOUGH, famousNames, randomName } from './famousNames';
import { cleanName, NAME_MAX } from './profile';
import { bornAs, RACES, RACES_FOR, SEX_NAMES, type Sex } from './races';

const SEXES = Object.keys(SEX_NAMES) as Sex[];
describe('starting names', () => {
  it('every race and class a character may be has famous names of its own, topped up from its race where few', () => {
    for (const c of CLASSES) for (const r of RACES_FOR[c]) for (const x of SEXES) {
      const { own, rest } = famousNames(c, r, x), all = [...own, ...rest];
      expect(own.length, `${r} ${c}`).toBeGreaterThan(0);
      expect(all.length, `${r} ${c}`).toBeGreaterThanOrEqual(ENOUGH);
      expect(new Set(all).size, `${r} ${c}`).toBe(all.length);
      for (const n of all) { expect(n.length).toBeLessThanOrEqual(NAME_MAX); expect(cleanName(n)).toBe(n); }
    }
  });
  it('the die never gives the same name twice running, whatever the race (older characters may be a race their class no longer allows)', () => {
    for (const c of CLASSES) for (const r of RACES) for (const x of SEXES) {
      const { own, rest } = famousNames(c, r, x); let was = '';
      for (let i = 0; i < 60; i++) { const n = randomName(c, r, x, was); expect([...own, ...rest]).toContain(n); expect(n).not.toBe(was); was = n; }
    }
  });
  it("a man isn't offered a woman's names, nor a woman a man's", () => {
    for (const c of CLASSES) for (const r of RACES_FOR[c]) {
      const his = famousNames(c, r, 'he'), hers = famousNames(c, r, 'she'), men = new Set([...his.own, ...his.rest]);
      expect([...hers.own, ...hers.rest].filter(n => men.has(n)), `${r} ${c}`).toEqual([]);
      expect(famousNames(c, r)).toEqual(bornAs(c) === 'he' ? his : hers);
    }
  });
});
