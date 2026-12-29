// Every mob in a zone is one WoW has in that very zone, by the name WoW gives it there (Steve, 2026-12-28, of what else was made up: camps had brought along
// others of their kind from somewhere else, some 200 of them: Westfall's kobold geomancers, Mulgore's gnoll brutes). scripts/wow-maps/zonekinds.txt has who may stand where.
import { expect, it } from 'vitest';
import { isRift, MAPS } from '../engine/maps';
import { GUARDIANS } from '../engine/guardians';
import { seedFor } from '../engine/sides';
import { ENEMY_NAMES, type EnemyType } from '../engine/tuning';
import { zone, ZONES, zoneSeed } from '../engine/world';
import KINDS from '../../scripts/wow-maps/zonekinds.txt?raw';
import { LOCAL_NAMES } from './localNames';

const LIST = Object.fromEntries(KINDS.split('\n@').slice(1).map(p => {
  const [z, ...lines] = p.trim().split('\n');
  return [z, Object.fromEntries(lines.map(l => l.split(': ')).map(([k, ...n]) => [k, n.join(': ').replace(/^\? /, '')]))];
})) as Record<string, Record<string, string>>;

it('no mob stands in a zone WoW has none of it in, nor under another name', () => {
  const wrong: string[] = [];
  for (const k of ZONES.filter(k => !isRift(k))) {
    const list = LIST[k] ?? {}, names = LOCAL_NAMES[k] ?? {}, here = new Set<EnemyType>([...MAPS[k].pockets.map(p => p[0]), ...(MAPS[k].bands ?? []).map(b => b[0])]);
    // (Not the other side's guards, nor the zone's boss, his villains and his rares: each has a list and a test of its own.)
    for (const side of ['alliance', 'horde'] as const) for (const c of zone(zoneSeed(seedFor(1, side), k)).camps) if (!c.held && !c.who && !c.rare) for (const t of c.enemies) if (!(t in GUARDIANS)) here.add(t);
    for (const t of here) {
      if (!list[t]) wrong.push(`${k}: ${t}`);
      else if ((names[t] ?? ENEMY_NAMES[t]) !== list[t]) wrong.push(`${k}: ${t} is called ${names[t] ?? ENEMY_NAMES[t]}, in WoW ${list[t]}`);
    }
    for (const t of Object.keys(list)) if (!here.has(t as EnemyType)) wrong.push(`${k}: ${t} is listed and never stands there`);
  }
  expect(wrong, 'find who WoW has there (its spawns), and put that in scripts/wow-maps/zonekinds.txt').toEqual([]);
}, 120000);
