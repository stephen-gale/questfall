// The raid bosses' and the dungeons' last bosses' own rooms (lairs.ts): each has every piece it names, in its own dungeon's make.
import { expect, test } from 'vitest';
import { DG_MODEL } from './dungeonModels';
import { dressOf, madeOf } from './dungeons';
import { guardianIn } from './guardians';
import { LAIRS } from './lairs';
import { MAPS, type ZoneId } from './maps';
import { zone, zoneSeed } from './world';

test("a boss's room has every piece it's furnished with, and every row is some raid's or dungeon's boss", () => {
  const seen = new Set<string>();
  for (const k of Object.keys(MAPS) as ZoneId[]) {
    const D = dressOf(k);
    if (!D) continue;
    for (const boss of [...(MAPS[k].bosses ? zone(zoneSeed(7, k)).camps.flatMap(c => c.boss ? [c.enemies[0]] : []) : []), guardianIn(k)!]) {
      const lair = LAIRS[boss];
      if (!lair) continue;
      seen.add(boss);
      for (const thing of [...(lair.floor ? [lair.floor] : []), ...(lair.stand ?? []).map(s => s[0])]) expect(DG_MODEL[madeOf(D.code, thing)], `${k}: ${boss}'s ${thing}`).toBeDefined();
    }
  }
  expect(Object.keys(LAIRS).filter(b => !seen.has(b))).toEqual([]);
}, 120000); // (lays out every dungeon and raid)
