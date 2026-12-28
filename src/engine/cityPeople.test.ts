// The cities' leaders and well-known people (cityPeople.ts): each stands where it says, with a figure, a name of WoW's own and room round them.
import { describe, expect, it } from 'vitest';
import { at, CITY_PEOPLE, STRAY } from './cityPeople';
import { CITIES, seedFor, withCity, type City, type Faction } from './sides';
import { doorOf } from './town';
import { zone, zoneSeed } from './world';
// @ts-expect-error: no Node types here (vitest runs in Node)
import { readFileSync } from 'node:fs';

const MODELS = import.meta.glob('../../public/models/folk_*.glb', { query: '?url' }), CENSUS = readFileSync('docs/city-people.md', 'utf8') as string;
const SIDES: Faction[] = ['alliance', 'horde'], ALL = [...new Map(SIDES.flatMap(side => CITIES[side].map(c => [c, side] as const)))];
const off = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);

it('has its leaders in every city, and nobody twice', () => {
  expect(Object.keys(CITY_PEOPLE).sort()).toEqual(ALL.map(([c]) => c).sort());
  const all = Object.values(CITY_PEOPLE).flat(); expect(new Set(all.map(n => n.name)).size).toBe(all.length);
  for (const n of all) { if (n.look) expect(`../../public/models/folk_${n.look}.glb` in MODELS, n.look).toBe(true); expect(CENSUS, `${n.name}: in the census`).toContain(n.name); }
});
describe.each(ALL)('%s', (c: City, side: Faction) => {
  const t = zone(zoneSeed(withCity(seedFor(7, side), c), 'town')).town!, named = t.folk.filter(f => f.named);
  it('stands each of them by their place, in nobody\'s way', () => {
    const want = CITY_PEOPLE[c].filter(n => n.look);
    expect(named.map(f => f.named!.name)).toEqual(want.map(n => n.name));
    for (const [k, n] of want.entries()) {
      const f = named[k]; expect(off(f.at, at(n, t)), n.name).toBeLessThan(n.walks ? 4.5 : STRAY);
      if (f.walk) continue;
      for (const q of [t.flight.land, t.start, t.hearth]) expect(off(f.at, q), n.name).toBeGreaterThan(1.9);
      for (const q of t.folk) if (q !== f && !q.walk) expect(off(f.at, q.at), `${n.name} and ${q.kind}`).toBeGreaterThan(1.3);
      for (const p of t.pieces) if (/^t_(home|tavern|church|sanctum|barracks|library|archery|grove|totems|hall|barrow|blacksmith)/.test(p.kind)) expect(off(f.at, doorOf(p, 0.6)), `${n.name} in the door of ${p.kind}`).toBeGreaterThan(0.9);
    }
  });
});
