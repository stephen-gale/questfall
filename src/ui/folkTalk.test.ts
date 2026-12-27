// Everywhere has something to say for itself, and every people a greeting of its own (folkTalk.ts).
import { expect, it } from 'vitest';
import { hasQuests } from '../engine/maps';
import { CITIES } from '../engine/sides';
import { ZONES } from '../engine/world';
import { CITY_TALK, greeting, lineFor, TALK } from './folkTalk';

it('has lines for every zone and city, short enough for a bubble', () => {
  for (const k of ZONES) if (hasQuests(k)) expect(TALK[k]?.length, k).toBeGreaterThan(1);
  for (const c of [...CITIES.alliance, ...CITIES.horde]) expect(CITY_TALK[c]?.length, c).toBeGreaterThan(1);
  for (const l of Object.values({ ...TALK, ...CITY_TALK }).flat()) expect(l.length, l).toBeLessThan(56);
  expect(new Set(Object.values(TALK).flat()).size).toBe(Object.values(TALK).flat().length);
});
it('tells of the boss just beaten, and greets as each people does', () => {
  for (let n = 0; n < 8; n++) expect(lineFor({ zone: 'plains' }, false, n, 'Hogger')).toContain('Hogger');
  const own = ['human', 'dwarf', 'gnome', 'nightelf', 'orc', 'troll', 'tauren', 'deathless', 'bloodelf', 'draenei', 'goblin'].map(p => greeting(`folk_man_${p}`, 0));
  expect(new Set(own).size).toBe(own.length);
});
