import { describe, expect, it } from 'vitest';
import { CLASSES, type ClassId } from '../engine/loot';
import { famousNames, randomName } from './famousNames';
import { cleanName, NAME_MAX } from './profile';
import { bornAs, RACES, RACES_FOR, SEX_NAMES, type Sex } from './races';

const SEXES = Object.keys(SEX_NAMES) as Sex[];
describe('starting names', () => {
  it('every race, class and sex a character may be has names enough', () => {
    for (const c of CLASSES) for (const r of RACES_FOR[c]) for (const x of SEXES) {
      const all = famousNames(c, r, x);
      expect(all.length, `${r} ${c} ${x}`).toBeGreaterThanOrEqual(8);
      expect(new Set(all).size, `${r} ${c} ${x}`).toBe(all.length);
      for (const n of all) { expect(n.length).toBeLessThanOrEqual(NAME_MAX); expect(cleanName(n)).toBe(n); }
    }
  });
  it("no name is offered to two classes of a race, nor to both its men and women (a Human Rogue is never Arthas, Tirion or Uther)", () => {
    for (const r of RACES) {
      const whose = new Map<string, string>();
      for (const c of CLASSES.filter((k: ClassId) => RACES_FOR[k].includes(r))) for (const x of SEXES) for (const n of famousNames(c, r, x)) {
        expect(whose.get(n), `${r} ${n}: ${c} ${x}`).toBeUndefined();
        whose.set(n, `${c} ${x}`);
      }
    }
    for (const n of ['Arthas', 'Tirion', 'Uther']) { expect(famousNames('rogue', 'human', 'he')).not.toContain(n); expect(famousNames('paladin', 'human', 'he')).toContain(n); }
  });
  it('the die never gives the same name twice running, whatever the race (older characters may be a race their class no longer allows)', () => {
    for (const c of CLASSES) for (const r of RACES) for (const x of SEXES) {
      const all = famousNames(c, r, x); let was = '';
      for (let i = 0; i < 60; i++) { const n = randomName(c, r, x, was); expect(all).toContain(n); expect(n).not.toBe(was); was = n; }
    }
  });
  it('one who never chose is named as their class was made', () => {
    for (const c of CLASSES) for (const r of RACES_FOR[c]) expect(famousNames(c, r)).toEqual(famousNames(c, r, bornAs(c)));
  });
});
