import { expect, it } from 'vitest';
import CROWDS from '../../scripts/wow-maps/crowds.txt?raw';
import OLD from '../../scripts/wow-maps/groups.txt?raw';
import NEW from '../../scripts/wow-maps/newlands/groups.txt?raw';
import NORTH from '../../scripts/wow-maps/northrend/groups.txt?raw';
import OUTER from '../../scripts/wow-maps/outland/groups.txt?raw';
import { isRift, MAPS } from './maps';
import { seedFor } from './sides';
import { newGame, run, secs } from './testkit';
import { VARIANTS, type EnemyType } from './tuning';
import { BY_WATER, CELL, zone, ZONES, zoneSeed } from './world';

// Steve 2026-12-28: "Up the road from Lakeshore in redridge there should be some orcs... Review why these were missed and add other mobs
// placements missing". The maps had kept only each zone's biggest crowds. groups.txt lists every group WoW has (groups.py), so none is left out unsaid.
const kinOf = (t: string) => VARIANTS.find(v => ([...v.kinds, ...(v.lead ?? [])] as string[]).includes(t))?.kinds[0] ?? t;
const REACH = 72; // (how far from a group's middle its camp may stand, m: a pocket's mobs spread `SPREAD.reach` from their spots; murlocs keep to the shore, 110)

it('every group of mobs WoW has in a zone has its kind standing there', () => {
  const lost: string[] = [], seen = new Set<string>();
  for (const part of [OLD, OUTER, NORTH, NEW].flatMap(t => t.split('\n@').slice(1))) {
    const [k, ...lines] = part.trim().split('\n') as [(typeof ZONES)[number], ...string[]], m = MAPS[k as keyof typeof MAPS], z = zone(zoneSeed(seedFor(1, 'alliance'), k));
    seen.add(k);
    for (const l of lines) {
      const [mark, mob, , at] = l.split(' '), [x, y] = at.split(',').map(Number);
      if (mark === '-') continue;
      const near = z.camps.reduce((b, c) => (kinOf(c.enemies[0]) === kinOf(mob) ? Math.min(b, Math.hypot(c.x - (x - m.w / 2) * CELL, c.z - (y - m.h / 2) * CELL)) : b), Infinity);
      if (near > (BY_WATER.includes(mob as EnemyType) ? 110 : REACH)) lost.push(`${k}: ${l} (${Math.round(near)} m)`);
    }
  }
  expect(lost, 'groups.py, then camps.py (scripts/wow-maps/README.md)').toEqual([]);
  expect(ZONES.filter(z => !isRift(z) && !seen.has(z) && z !== 'enclave'), 'a zone whose mobs were never counted').toEqual([]);
}, 60000);

// Steve 2026-12-28: "For any review make sure you do zones and dungeons. They are essentially the same". crowds.txt lists every crowd WoW has in each dungeon and raid (crowds.py).
it('every crowd of mobs WoW has in a dungeon stands in ours, and nothing WoW has not', () => {
  const lost: string[] = [], strangers: string[] = [], seen = new Set<string>();
  for (const part of CROWDS.split('\n@').slice(1)) {
    const [k, may, ...lines] = part.trim().split('\n') as [(typeof ZONES)[number], ...string[]], m = MAPS[k as keyof typeof MAPS], camps = zone(zoneSeed(seedFor(1, 'alliance'), k)).camps.filter(c => !c.boss);
    const kinds = may.slice(2).split(' ');
    seen.add(k);
    for (const t of new Set(camps.flatMap(c => c.enemies))) if (!kinds.includes(t)) strangers.push(`${k}: ${t}`);
    for (const l of lines) {
      const [head, ...sets] = l.split(' | '), [mark, mob, n] = head.split(' '), of = camps.filter(c => c.enemies.includes(mob as EnemyType));
      if (mark === '=' && Number(n) > 2 && !of.length) lost.push(`${k}: ${head}`);
      for (const at of mark === '+' ? sets.flatMap(q => q.split(' ').slice(1)) : []) {
        const [x, y] = at.split(',').map(Number);
        if (!of.some(c => Math.hypot(c.x - (x - m.w / 2) * CELL, c.z - (y - m.h / 2) * CELL) < REACH)) lost.push(`${k}: ${mob} at ${at}`);
      }
    }
  }
  expect(lost, 'crowds.py, then camps.py (scripts/wow-maps/README.md)').toEqual([]);
  expect(strangers, 'WoW has no such mob there').toEqual([]);
  expect(ZONES.filter(z => isRift(z) && !seen.has(z)), 'a dungeon whose mobs were never counted').toEqual([]);
}, 120000);

it("Redridge's orcs lie in wait up the road from Lakeshire, behind rocks, and come out at whoever passes", () => {
  const s0 = newGame(3, zoneSeed(seedFor(3, 'alliance'), 'redridge')), z = zone(s0.worldSeed), road = [...z.dungeons[0].road!].map(k => k.split(',').map(v => (Number(v) + 0.5) * CELL));
  const m = MAPS.redridge, area = m.pockets.length + m.bands!.findIndex(b => b[2][0].join() === '68,54'), lying = z.camps.filter(c => c.area === area);
  expect(lying.length).toBe(2);
  for (const c of lying) {
    expect([...z.siteCells.values()].flat().filter(p => p.kind.startsWith('lm_crag') && Math.hypot(p.x - c.x, p.z - c.z) < 6).length).toBeGreaterThanOrEqual(2);
    const [x, y] = road.reduce((b, q) => (Math.hypot(q[0] - c.x, q[1] - c.z) < Math.hypot(b[0] - c.x, b[1] - c.z) ? q : b)), s = structuredClone(s0);
    s.level = 20; s.player.hp = s.player.maxHp = 1e6; s.player.pos = { x, z: y };
    const r = run(s, secs(8)).s;
    expect(r.enemies.some(e => e.camp === c.id && Math.hypot(e.pos.x - x, e.pos.z - y) < 3)).toBe(true);
  }
});
