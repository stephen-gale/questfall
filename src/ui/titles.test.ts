import { describe, expect, it } from 'vitest';
import { REP_MAX, repsOf } from '../engine/reputation';
import { REPUTATION } from '../engine/tuning';
import { ACHIEVEMENTS, type Progress } from './achievements';
import { TITLES, hasTitle, titleFor, titleShare, titlesFor, withTitle } from './titles';

describe('titles', () => {
  it('each comes with an achievement there is, and no two are alike', () => {
    const ids = new Set(ACHIEVEMENTS.map(a => a.id));
    expect(TITLES.filter(t => !t.rep && !ids.has(t.id)).map(t => t.id)).toEqual([]);
    expect(new Set(TITLES.map(t => t.id)).size).toBe(TITLES.length);
    expect(new Set(TITLES.map(t => t.text)).size).toBe(TITLES.length);
  });
  it('a class order\u2019s title is only that class\u2019s', () => {
    expect(titleFor('class-mage', 'mage')?.text).toBe('Archmage'); expect(titleFor('class-mage', 'knight')).toBeUndefined();
    expect(titlesFor('mage', 'alliance').filter(t => t.cls).map(t => t.cls)).toEqual(['mage']);
  });
  it('goes before or after the name as it\u2019s said, and an unknown one is left off', () => {
    expect(withTitle('N', 'class-mage', 'mage')).toBe('<b class="ctitle">Archmage</b>N'); expect(withTitle('N', 'explore-all', 'mage')).toBe('N<b class="ctitle">the Explorer</b>');
    expect(withTitle('N', 'nothing', 'mage')).toBe('N'); expect(withTitle('N', undefined, 'mage')).toBe('N');
  });
  it.runIf(!REPUTATION.on)('no faction brings one while reputations are out of the game, and one worn from before is left off', () => {
    expect(TITLES.filter(t => t.rep || t.id.startsWith('exalted'))).toEqual([]); expect(withTitle('N', 'exalted-kingsreach', 'mage')).toBe('N');
  });
  it.runIf(REPUTATION.on)('every faction a side knows brings one once Exalted, and none the other side\u2019s', () => {
    for (const side of ['alliance', 'horde'] as const) expect(titlesFor('mage', side).flatMap(t => t.rep ?? []).sort()).toEqual([...repsOf(side)].sort());
    const t = titleFor('exalted-kingsreach', 'mage')!, r = (n: number) => ({ reps: { kingsreach: n } });
    expect(t.text).toBe('of Stormwind'); expect(hasTitle(t, {}, r(REP_MAX))).toBe(true); expect(hasTitle(t, {}, r(REP_MAX - 1))).toBe(false); expect(hasTitle(t, {}, {})).toBe(false);
    expect(titleShare(t, r(REP_MAX / 2) as Progress)).toBe(0.5);
  });
});
