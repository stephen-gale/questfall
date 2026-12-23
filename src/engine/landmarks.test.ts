// Steve's rule: every zone (and any new one) has at least three landmarks, and they all find room every time.
import { describe, expect, test } from 'vitest';
import { MAPS } from './maps';
import { ZONES, zone, zoneSeed } from './world';

describe('landmarks', () => {
  for (const k of ZONES) {
    test(`${k} has at least three, all placed`, () => {
      const kinds = MAPS[k].marks.map(m => m[1]).filter(Boolean);
      expect(kinds.length).toBeGreaterThanOrEqual(3);
      for (const seed of [1, 2]) expect(zone(zoneSeed(seed, k)).marks?.map(m => m.kind).sort()).toEqual([...kinds].sort());
    });
  }
});
