// The raid bosses' own rooms (lairs.ts): each has every piece it names, in its own raid's make.
import { expect, test } from 'vitest';
import { DG_MODEL } from './dungeonModels';
import { dressOf, madeOf } from './dungeons';
import { LAIRS } from './lairs';
import { MAPS, type ZoneId } from './maps';
import { zone, zoneSeed } from './world';

test("a boss's room has every piece it's furnished with, and every row is some raid's boss", () => {
  const seen = new Set<string>();
  for (const k of Object.keys(MAPS) as ZoneId[]) {
    const D = MAPS[k].bosses ? dressOf(k) : undefined;
    if (!D) continue;
    for (const c of zone(zoneSeed(7, k)).camps) {
      const lair = c.boss ? LAIRS[c.enemies[0]] : undefined;
      if (!lair) continue;
      seen.add(c.enemies[0]);
      for (const thing of [...(lair.floor ? [lair.floor] : []), ...(lair.stand ?? []).map(s => s[0])]) expect(DG_MODEL[madeOf(D.code, thing)], `${k}: ${c.enemies[0]}'s ${thing}`).toBeDefined();
    }
  }
  expect(Object.keys(LAIRS).filter(b => !seen.has(b))).toEqual([]);
});
