// A new character's first quest (OPENING), and packs that grow with your level (ARPG.pack).
import { describe, expect, it } from 'vitest';
import { boardAt, packSize, questDef } from './sim';
import { mods } from './talents';
import { standable, zone, zoneSeed } from './world';
import { CLASS_ABILITIES, MONEY, ZONE_LEVEL } from './tuning';
import { land, newGame, run, secs } from './testkit';

describe('packs, and the opening (Steve 2026-12-23 and 25)', () => {
  it('out in the zones beasts and heavies stand alone, folk in twos and threes; in a dungeon packs grow with your level', () => {
    expect((['wolf', 'bear', 'ogre', 'kodo', 'lich', 'treant'] as const).map(t => packSize(t, 60))).toEqual([1, 1, 1, 1, 1, 1]);
    expect((['orc', 'quilboar', 'harpy', 'kobold', 'murloc', 'imp'] as const).map(t => packSize(t, 60))).toEqual([2, 2, 2, 3, 3, 3]);
    expect([1, 19, 20, 60].map(l => packSize('wolf', l, true))).toEqual([3, 3, 4, 4]); expect(packSize('ogre', 60, true)).toBe(2); expect(packSize('lich', 60, true)).toBe(1);
  });
  const start = (seed: number, cls: 'knight' | 'mage' = 'knight') => { const s = newGame(seed, zoneSeed(seed, 'town'), { level: 1, xp: 0, cls, bounty: true, trained: [], ranks: {} }); return s; };
  it('a new character has one move, and quests only on mobs that fight', () => {
    for (let seed = 1; seed <= 12; seed++) {
      const s = start(seed);
      expect(CLASS_ABILITIES.knight.filter(id => mods(s).knows(id)).sort()).toEqual(['charge']);
      expect(s.givers).toHaveLength(3);
      for (const g of s.givers) { const q = questDef(s, g.quest); expect(['slay', 'collect']).toContain(q.kind); for (const t of q.from) expect(packSize(t, 60, true)).toBeGreaterThan(3); expect(ZONE_LEVEL[g.where as 'plains']).toBe(1); }
    }
  });
  it('the first camp of the first quest is an easy one, once, its last dropping the copper for a second move', () => {
    const s0 = start(3), at = boardAt(s0)!; s0.player.pos = { x: at.x, z: at.z + 1 };
    let r = run(s0, 1, { board: 'town' }); const g = r.s.givers.find(g => g.status === 'taken')!;
    const f = zone(r.s.worldSeed).flight.at; r.s.player.pos = { x: f.x, z: f.z + 1.5 };
    r = land(r.s, g.where);
    const c = r.s.camps.filter(c => c.swarm); expect(c).toHaveLength(1);
    const d = zone(r.s.worldSeed).camps.find(x => x.id === c[0].id)!;
    r.s.player.pos = { x: d.x + 12, z: d.z }; r = run(r.s, 1);
    const mine = () => r.s.enemies.filter(e => e.camp === d.id && e.state !== 'dead');
    expect(mine()).toHaveLength(packSize(d.enemies[0], 1)); expect(mine().every(e => e.weak && standable(zone(r.s.worldSeed), e.pos))).toBe(true);
    // Cut down one by one: the coin comes with the last, and it's an ordinary camp from then on.
    let coin = 0; r.s.player.pos = { x: d.x, z: d.z };
    for (let n = 0; n < 60 && mine().length; n++) { for (const e of mine()) e.hp = 1; r.s.player.hp = r.s.player.maxHp; r.s.fx = { ...r.s.fx, expertise: 1 }; r = run(r.s, secs(1), { strike: true }); coin += r.events.filter(e => e.type === 'coin').reduce((t, e) => t + (e.type === 'coin' ? e.amount : 0), 0); }
    expect(mine()).toHaveLength(0); expect(coin).toBeGreaterThanOrEqual(MONEY.train(2));
    expect(r.s.givers.find(x => x.where === g.where)!.have).toBeGreaterThan(0); // (each has the quest's item)
    expect(r.s.opened).toBe(true); expect(r.s.camps.some(c => c.swarm)).toBe(false);
  });
});
