// A raid's captains (ZoneMap.captains): bosses short of its last, each in his own hall.
import { describe, expect, it } from 'vitest';
import { GUARDIANS, GUARDIAN_IDS, guardianIn } from './guardians';
import { MAPS } from './maps';
import { RAID_IDS } from './maps/zones';
import { riftWorth } from './rifts';
import { step } from './sim';
import { idle, newGame, run, secs } from './testkit';
import { CAPTAIN, RIFT, SPREAD } from './tuning';
import { standable, zone, zoneSeed } from './world';

it('the board offers raids only from level 60', () => {
  const seen = (level: number) => { let n = 0; for (let k = 1; k <= 60; k++) n += newGame(k, zoneSeed(k, 'town'), { level }).givers.filter(g => (RAID_IDS as string[]).includes(g.where)).length; return n; };
  expect(seen(59)).toBe(0); expect(seen(60)).toBeGreaterThan(0);
});
describe.each(RAID_IDS)('%s', k => {
  const z = zone(zoneSeed(7, k)), halls = z.camps.filter(c => c.boss);
  it('has a last boss and captains, each once, on open ground with the mobs kept back', () => {
    expect(guardianIn(k)).toBeTruthy(); expect(halls.length).toBeGreaterThanOrEqual(3);
    expect(halls.map(c => c.enemies[0]).sort()).toEqual(GUARDIAN_IDS.filter(g => GUARDIANS[g].zone === k && GUARDIANS[g].captain).sort());
    expect(halls.map(c => c.enemies[0])).toEqual(MAPS[k].captains!.map(c => c[0]));
    for (const c of halls) {
      expect(standable(z, c)).toBe(true);
      for (const o of z.camps) if (o !== c) expect(Math.hypot(o.x - c.x, o.z - c.z), c.enemies[0]).toBeGreaterThan(SPREAD.lair);
    }
  });
  it('each falls once, leaves his blues, and stays down', () => {
    for (const c of halls) {
      const who = c.enemies[0];
      let s = newGame(1, zoneSeed(7, k), { level: 60 }), blues = 0, down = 0;
      s.player.pos = { x: c.x + 2, z: c.z }; s = run(s, 2).s;
      expect(s.enemies.find(e => e.type === who)?.camp, who).toBe(c.id); expect(s.boss).toBeNull();
      for (let n = 0; n < secs(20) && !down; n++) {
        s.player.hp = s.player.maxHp; for (const e of s.enemies) e.hp = Math.min(1, e.hp);
        const r = step(s, { ...idle, strike: n % 20 === 0 }); s = r.state;
        for (const v of r.events) { if (v.type === 'bossDown' && v.boss === who) down++; if (v.type === 'drop' && v.item && ['blue', 'epic'].includes(v.item.rarity ?? '')) blues++; }
      }
      s.player.hp = s.player.maxHp; const r = run(s, secs(1)); for (const v of r.events) if (v.type === 'drop' && ['blue', 'epic'].includes(v.item.rarity ?? '')) blues++;
      expect(down, who).toBe(1); expect(blues, who).toBeGreaterThanOrEqual(CAPTAIN.drops);
      expect(r.s.camps.find(o => o.id === c.id)!.down![0], who).toBeGreaterThan(1e8);
      expect(riftWorth(who, 1, false)).toBe(CAPTAIN.rift);
    }
    expect(CAPTAIN.rift).toBeLessThan(RIFT.need);
  });
});
