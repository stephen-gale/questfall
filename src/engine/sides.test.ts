import { describe, expect, it } from 'vitest';
import { seedFor, sideOf, sideOfRace } from './sides';
import { ZONES, runSeed, zoneKind, zoneSeed } from './world';

describe('sides', () => {
  it('are carried by every zone\'s seed', () => {
    for (const side of ['alliance', 'horde'] as const) for (const town of [1, 4242, 1000000]) {
      const t = seedFor(town, side);
      expect(sideOf(t)).toBe(side); expect(seedFor(t, side)).toBe(t);
      for (const k of ['town', ...ZONES] as const) { const z = zoneSeed(t, k); expect(sideOf(z)).toBe(side); expect(zoneKind(z)).toBe(k); expect(runSeed(z)).toBe(t); }
    }
  });
  it('are a race\'s own', () => { expect(sideOfRace('troll')).toBe('horde'); expect(sideOfRace('gnome')).toBe('alliance'); expect(sideOfRace(null)).toBe('alliance'); });
});
