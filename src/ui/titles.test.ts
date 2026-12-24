import { describe, expect, it } from 'vitest';
import { ACHIEVEMENTS } from './achievements';
import { TITLES, titleFor, titlesFor, withTitle } from './titles';

describe('titles', () => {
  it('each comes with an achievement there is, and no two are alike', () => {
    const ids = new Set(ACHIEVEMENTS.map(a => a.id));
    expect(TITLES.filter(t => !ids.has(t.id)).map(t => t.id)).toEqual([]);
    expect(new Set(TITLES.map(t => t.id)).size).toBe(TITLES.length);
    expect(new Set(TITLES.map(t => t.text)).size).toBe(TITLES.length);
  });
  it('a class order\u2019s title is only that class\u2019s', () => {
    expect(titleFor('class-mage', 'mage')?.text).toBe('Archmage'); expect(titleFor('class-mage', 'knight')).toBeUndefined();
    expect(titlesFor('mage').filter(t => t.cls).map(t => t.cls)).toEqual(['mage']);
  });
  it('goes before or after the name as it\u2019s said, and an unknown one is left off', () => {
    expect(withTitle('N', 'class-mage', 'mage')).toBe('<b class="ctitle">Archmage</b>N'); expect(withTitle('N', 'explore-all', 'mage')).toBe('N<b class="ctitle">the Explorer</b>');
    expect(withTitle('N', 'nothing', 'mage')).toBe('N'); expect(withTitle('N', undefined, 'mage')).toBe('N');
  });
});
