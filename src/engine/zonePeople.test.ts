// WoW's well-known people in the zones (docs/zone-people.md): each on WoW's own spot, or the nearest free ground to it, and never in rock.
import { expect, it } from 'vitest';
import PLACES from '../../scripts/zone-people/places.txt?raw';
import { ZONE_LOOKS } from '../ui/zonePeopleLooks';
import { seedFor } from './sides';
import { CELL, obstaclesNear, zone, zoneSeed, type ZoneKind } from './world';
import { STAND, wellKnown } from './zonePeople';
import { ZONE_PEOPLE } from './zonePeopleList';

/** Those WoW has where nobody can walk: how far off they may stand (m). Xylem on his hilltop, Loramus and Hydraxis on islands out at sea; Haleh and Keeshan deep in caves, of which only the mouths are ours. */
const OUT: Record<string, number> = { 'Archmage Xylem': 26, 'Loramus Thalipedes': 26, 'Duke Hydraxis': 76, Haleh: 12, 'Corporal Keeshan': 14, 'Cyrus Therepentous': 14 };

it('stands every one of them in their zone, on free ground by their own spot', () => {
  const wrong: string[] = [];
  for (const [i, k] of (Object.keys(ZONE_PEOPLE) as ZoneKind[]).entries()) {
    const side = i % 2 ? 'horde' : 'alliance'; // (turn about: a zone takes a while to lay out)
    const seed = zoneSeed(seedFor(7, side), k), all = wellKnown(seed), z = zone(seed), open = z.dungeons[0].open;
    for (const [name] of ZONE_PEOPLE[k]!) if (!all.some(w => w.name === name)) wrong.push(`${k}, ${side}: no room for ${name}`);
    for (const [n, w] of all.entries()) {
      const off = Math.hypot(w.at.x - w.want.x, w.at.z - w.want.z);
      if (off > (OUT[w.name] ?? 9)) wrong.push(`${k}, ${side}: ${w.name} is ${off.toFixed(1)} m off their spot`);
      if (!open.has(`${Math.floor(w.at.x / CELL)},${Math.floor(w.at.z / CELL)}`)) wrong.push(`${k}, ${side}: ${w.name} stands in rock`);
      if (obstaclesNear(seed, w.at.x, w.at.z).some(o => Math.hypot(o.x - w.at.x, o.z - w.at.z) < o.r + STAND.room - 0.01)) wrong.push(`${k}, ${side}: ${w.name} stands in something`);
      if (all.slice(0, n).some(o => Math.hypot(o.at.x - w.at.x, o.at.z - w.at.z) < STAND.apart)) wrong.push(`${k}, ${side}: ${w.name} stands on somebody`);
    }
  }
  expect(wrong).toEqual([]);
}, 120000);

it('is what places.txt says, everyone with a look of their own', () => {
  const said = PLACES.split('\n').filter(l => l && !/^[#[]/.test(l)).map(l => l.split(' | ')[0]).sort(), names = Object.values(ZONE_PEOPLE).flatMap(l => l!.map(p => p[0])).sort();
  expect(names, 'run python3 scripts/zone-people/make.py').toEqual(said);
  expect(Object.keys(ZONE_LOOKS).filter(n => !names.includes(n))).toEqual([]);
  for (const n of names) { const l = ZONE_LOOKS[n]; expect(l, n).toBeDefined() }
});
