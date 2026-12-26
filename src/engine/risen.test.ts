// The Death Knight's beginning (risen.ts): woken under Acherus, four quests out there, then the trainer, then the board.
import { describe, expect, it } from 'vitest';
import { newGame, step, trainerOf } from './sim';
import { ARMOUR_SLOTS, kitOf } from './loot';
import { risenGear, WAKING } from './risen';
import { con, QUESTS } from './talents';
import { ZONE_LEVEL } from './tuning';
import { questStory, RISEN_STORY } from './story';
import type { State } from './types';
import { zone, zoneKind, zoneSeed } from './world';

const start = () => newGame(7, zoneSeed(4242, 'town'), { bounty: true, risen: true, cls: 'dreadknight', level: WAKING.level, xp: 0, kit: kitOf(risenGear(), 'dreadknight', WAKING.level), style: 'two' });
const input = { move: { x: 0, z: 0 } } as Parameters<typeof step>[1];

describe('the Death Knight wakes', () => {
  it('in full armour with a two-handed sword, nothing above their level', () => {
    const g = risenGear();
    for (const sl of [...ARMOUR_SLOTS, 'two'] as const) { expect(g[sl], sl).toBeTruthy(); expect(g[sl]!.level).toBeLessThanOrEqual(WAKING.level); }
  });
  it('before Acherus, with something for each quest in the zone', () => {
    const s = start(), z = zone(s.worldSeed), m = z.marks!.find(o => o.kind === WAKING.mark)!;
    expect(zoneKind(s.worldSeed)).toBe(WAKING.zone);
    expect(Math.hypot(s.player.pos.x - m.x, s.player.pos.z - m.z)).toBeLessThan(WAKING.door + 3);
    expect(s.givers).toMatchObject([{ quest: WAKING.quests[0], status: 'taken', where: WAKING.zone }]);
    expect(s.nodes!.list.filter(n => n.quest === WAKING.quests[0]).length).toBeGreaterThanOrEqual(8); // (the arrows to gather, there from the start)
    for (const id of WAKING.quests) { const q = QUESTS.find(q => q.id === id)!; if (q.kind !== 'boss' && q.from.length) expect(z.camps.some(c => c.enemies.some(e => q.from.includes(e))), id).toBe(true); }
  });
  it('each quest done brings the next, then the trainer, then the board there', () => {
    let s: State = start(), told = 0;
    for (const id of WAKING.quests) {
      expect(s.givers.map(g => g.quest)).toEqual([id]);
      s = structuredClone(s); s.givers[0].status = 'done';
      const xp = s.xpRun, r = step(s, input); s = r.state;
      expect(s.xpRun).toBeGreaterThan(xp); told += r.events.filter(e => e.type === 'risen').length;
    }
    expect(told).toBe(WAKING.quests.length); expect(s.risen).toBeUndefined();
    expect(s.givers).toMatchObject([{ quest: 'trainer', status: 'done', where: 'town' }]);
    const home = newGame(7, zoneSeed(4242, 'town'), { bounty: true, cls: 'dreadknight', level: WAKING.level, xp: 0 });
    expect(trainerOf(home)!.kind).toMatch(/^t_barrow_/);
    home.givers = structuredClone(s.givers);
    expect(step(home, { ...input, visit: 'trainer' }).state.givers).toEqual([]);
    for (let n = 0; n < 31; n++) s = step(s, input).state;
    expect(s.givers.filter(g => g.where === WAKING.zone && g.status === 'offer')).toHaveLength(3); expect(con(ZONE_LEVEL[WAKING.zone as 'enclave'], WAKING.level)).toBe('white');
  });
  it('the Lich King has words of his own for them', () => {
    const c = { name: 'Osmere', cls: 'Death Knight', zone: '', settlement: '', city: 'Stormwind' };
    for (const id of ['guardian_valroth', 'trainer'] as const) { const t = questStory(QUESTS.find(q => q.id === id)!, c, 3, true).tell; expect(t).not.toMatch(/\{/); expect(RISEN_STORY[id]).toBeTruthy(); }
  });
});
