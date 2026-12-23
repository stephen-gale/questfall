// The zones' maps (src/engine/maps): what Steve's rules ask of every zone's layout (docs/zone-rules.md), all 66 of them.
import { describe, expect, test } from 'vitest';
import { MAPS, OPPOSITE, mapRows } from './maps';
import { BY_WATER, CELL, ZONES, zone, zoneAreas, zoneSeed, type Zone, type ZoneKind } from './world';
import { chestSpots } from './chests';
import { placesOf } from './explore';
import { killQuest } from './talents';
import { newGame, zoneQuests } from './sim';

const key = (p: { x: number; z: number }) => `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`;
const reach = (from: string, ok: (k: string) => boolean, diagonal = false) => {
  const seen = new Set([from]), todo = [from];
  while (todo.length) { const [x, y] = todo.pop()!.split(',').map(Number); for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) { if (!diagonal && dx && dy) continue; const n = `${x + dx},${y + dy}`; if (!seen.has(n) && ok(n)) { seen.add(n); todo.push(n); } } }
  return seen;
};
const lay = (k: ZoneKind): Zone => zone(zoneSeed(7, k));

test('every vanilla zone and dungeon is a zone: 40 and 26 (Steve, 2026-12-23)', () => {
  expect(ZONES).toHaveLength(66);
  expect(ZONES.filter(k => MAPS[k].dungeon)).toHaveLength(26);
  expect(new Set(ZONES.map(k => MAPS[k].name)).size).toBe(66); expect(new Set(ZONES.map(k => MAPS[k].sett)).size).toBe(66);
});

test('no zone holds a mob still drawn with its old model (Steve, 2026-12-23)', () => {
  const old = ['rat', 'mushnub', 'mushbrute', 'spikeooze', 'frog', 'wasp', 'snake', 'mirefin', 'prickling', 'thornhulk', 'ghost', 'wraith', 'witch', 'tribal', 'birb', 'armabee', 'monkroose', 'snowling', 'raider', 'bull', 'corsair', 'gunner', 'drowned', 'tentacle', 'fox'];
  for (const k of ZONES) expect(lay(k).camps.flatMap(c => c.enemies).filter(t => old.includes(t)), k).toEqual([]);
});

test('the ways between zones pair up, each on the opposite side (the city\'s aside)', () => {
  for (const k of ZONES) for (const [to, side] of MAPS[k].exits) {
    if (to === 'town') continue;
    const back = MAPS[to].exits.find(e => e[0] === k);
    expect(back, `${k} -> ${to}`).toBeTruthy(); expect(back![1], `${k} -> ${to}`).toBe(OPPOSITE[side]);
  }
});

describe.each(ZONES)('%s', k => {
  const m = MAPS[k], z = lay(k), d = z.dungeons[0];
  test('its rows fill its box, and everything there can be walked to', () => {
    const rows = mapRows(m); expect(rows).toHaveLength(m.h); for (const r of rows) expect(r).toHaveLength(m.w);
    const seen = reach(key(z.flight.land), c => d.open.has(c) || !!d.woods?.has(c));
    for (const p of [...z.camps, ...z.marks!, z.lairs[k]!, ...chestSpots(zoneSeed(7, k)), ...(z.exits ?? []).map(e => e.land)]) expect(seen.has(key(p)), `${Math.round(p.x)},${Math.round(p.z)}`).toBe(true);
    expect(chestSpots(zoneSeed(7, k))).toHaveLength(6);
    expect(placesOf(z).length).toBeGreaterThanOrEqual(5);
  });
  test('its roads are joined up and end only at somewhere', () => {
    if (m.dungeon) { expect(d.road!.size).toBe(0); return; }
    const road = d.road!, first = [...road][0], all = reach(first, c => road.has(c), true);
    // (All one network, but where the settlement itself stands between two gates' roads.)
    const gates = z.town!.gates; let left = [...road].filter(c => !all.has(c)), parts = 1;
    while (left.length) { const s = reach(left[0], c => road.has(c), true); left = left.filter(c => !s.has(c)); parts++; }
    expect(parts).toBeLessThanOrEqual(gates.length);
    const ends = [...z.marks!, z.lairs[k]!, ...(z.exits ?? []).flatMap(e => [e.at, e.land]), ...gates.map(g => g.at)];
    for (const c of road) {
      const [x, y] = c.split(',').map(Number); let n = 0;
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) if ((dx || dy) && road.has(`${x + dx},${y + dy}`)) n++;
      if (n <= 1) expect(Math.min(...ends.map(p => Math.hypot(p.x - (x + 0.5) * CELL, p.z - (y + 0.5) * CELL))), c).toBeLessThan(26);
    }
  });
  test('its mobs: off the roads and out of the settlement, murlocs by water, enough for its quests', () => {
    for (const c of z.camps) expect(d.road!.has(key(c)), `${c.enemies[0]} ${Math.round(c.x)},${Math.round(c.z)}`).toBe(false);
    for (const c of z.camps) if (BY_WATER.includes(c.enemies[0])) { const [x, y] = key(c).split(',').map(Number); let wet = false; for (let dx = -6; dx <= 6; dx++) for (let dy = -6; dy <= 6; dy++) if (d.water.has(`${x + dx},${y + dy}`) || d.deep.has(`${x + dx},${y + dy}`)) wet = true; expect(wet, c.enemies[0]).toBe(true); }
    const s = newGame(5, zoneSeed(5, 'town')), qs = zoneQuests(s, k).filter(killQuest), areas = zoneAreas(zoneSeed(5, k));
    expect(qs.length).toBeGreaterThanOrEqual(2); // (the Scarlet cathedral's: slay the Scarlets, or take their insignia)
    for (const q of qs) expect(Math.max(...areas.map(a => a.filter(e => q.from.includes(e)).length)), q.id).toBeGreaterThanOrEqual(q.need / q.chance);
  });
});
