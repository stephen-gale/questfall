import { expect, it } from 'vitest';
import LIST from '../../scripts/wow-maps/dungeonbosses.txt?raw';
import RAIDS from '../../scripts/wow-maps/raidbosses.txt?raw';
import { isFight } from './encounters';
import { GUARDIANS, guardianIn, metBy, type GuardianId } from './guardians';
import { isRaid, isRift, MAPS } from './maps';
import { seedFor, type Faction } from './sides';
import { ENEMY_NAMES } from './tuning';
import { zone, ZONES, zoneSeed } from './world';

// Steve 2026-12-28, of the bosses the smaller dungeons were without: "Yes do all". dungeonbosses.txt is WoW's own list for each.
type Dungeon = (typeof ZONES)[number];
/** Those whose other bosses are still to be built: take one out as it's done. A new dungeon never goes in. */
const OWED = '';
const listed = new Map(LIST.split('\n@').slice(1).map(p => p.trim().split('\n')).map(([k, ...l]) => [k as Dungeon, l]));

it('every dungeon has every boss WoW has there, each in his own place, or says why not', () => {
  const wrong: string[] = [];
  for (const k of ZONES.filter(z => isRift(z) && !isRaid(z))) {
    const rows = listed.get(k);
    if (!rows) { if (!OWED.split(/\s+/).includes(k)) wrong.push(`${k}: no list`); continue; }
    if (OWED.split(/\s+/).includes(k)) wrong.push(`${k}: listed, so no longer owed`);
    for (const l of rows.filter(l => l.startsWith('- '))) if (!/^- .+: .{8,}/.test(l)) wrong.push(`${k}: no reason given, ${l}`);
    const want = rows.filter(l => !l.startsWith('- ')).map(l => l.replace(/^last /, '').split(' ')[0] as GuardianId), both = (want.some(id => GUARDIANS[id]?.fights) ? ['alliance', 'horde'] : ['alliance']) as Faction[], sides = both.map(side => zone(zoneSeed(seedFor(7, side), k)).camps.filter(c => c.boss).map(c => c.enemies[0] as GuardianId)), there = [...new Set(sides.flat())];
    // (Those who fight for a side are there for the other's characters, and for nobody else.)
    both.forEach((side, n) => { for (const id of want) if (GUARDIANS[id] && sides[n].includes(id) !== metBy(id, side)) wrong.push(`${k}: ${id}, for the ${side}`); });
    for (const id of want) {
      if (!there.includes(id)) wrong.push(`${k}: ${id} isn't there`);
      if (GUARDIANS[id]?.zone !== k) wrong.push(`${k}: ${id} belongs elsewhere`);
      if (!ENEMY_NAMES[id]) wrong.push(`${k}: ${id} has no name`);
    }
    for (const id of there) if (!want.includes(id)) wrong.push(`${k}: ${id} isn't on WoW's list`);
    if (want.at(-1) !== guardianIn(k)) wrong.push(`${k}: ${guardianIn(k)} should be last`);
  }
  for (const k of listed.keys()) if (!MAPS[k as keyof typeof MAPS]) wrong.push(`${k}: no such dungeon`);
  expect(wrong, 'scripts/wow-maps/dungeonbosses.txt, then bosses.mjs').toEqual([]);
}, 60000);

// Steve 2026-12-28, of Valithria, the Gunship Battle, Wushoolay and the Faction Champions: raids were never checked from WoW's list to ours.
it('every raid has every boss WoW has there, and a fight for each that isn\'t one boss', () => {
  const lists = new Map(RAIDS.split('\n@').slice(1).map(p => p.trim().split('\n')).map(([k, ...l]) => [k, l]));
  expect([...lists.keys()].sort()).toEqual(ZONES.filter(isRaid).sort());
  for (const k of ZONES.filter(isRaid)) {
    const rows = lists.get(k)!, there = zone(zoneSeed(7, k)).camps.filter(c => c.boss).map(c => c.enemies[0]);
    for (const l of rows.filter(l => l.startsWith('- '))) expect(l, k).toMatch(/^- .+: .{8,}/);
    const fights = rows.filter(l => l.startsWith('= ')).map(l => l.split(': ')[1]), want = [...rows.filter(l => !/^[-=] /.test(l)), ...fights];
    expect(there.map(id => ENEMY_NAMES[id]).sort(), k).toEqual([...want].sort());
    expect(there.filter(isFight).map(id => ENEMY_NAMES[id]).sort(), k).toEqual([...fights].sort());
  }
});
