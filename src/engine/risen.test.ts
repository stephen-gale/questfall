// The Death Knight's beginning (risen.ts): woken under Acherus, four quests out there, then the trainer, then the board.
import { describe, expect, it } from 'vitest';
import { carryOver, flights, newGame, step, trainerOf } from './sim';
import { ARMOUR_SLOTS, kitOf, starterGear } from './loot';
import { risenGear, WAKING } from './risen';
import { con, QUESTS } from './talents';
import { ZONE_LEVEL, ZONE_TOP } from './tuning';
import { buildOf, parseProfile, startsIn } from '../ui/profile';
import { newborn } from '../ui/roster';
import { questStory, RISEN_STORY } from './story';
import type { State } from './types';
import { zone, zoneKind, zoneSeed } from './world';

const start = () => newGame(7, zoneSeed(4242, 'town'), { bounty: true, risen: true, cls: 'dreadknight', level: 1, xp: 0, trained: [], ranks: {}, kit: kitOf(starterGear('dreadknight'), 'dreadknight', 1) });
const input = { move: { x: 0, z: 0 } } as Parameters<typeof step>[1];

describe('the Death Knight wakes', () => {
  it('at level 1 with a grey sword, as every new character (Steve 2026-12-30)', () => {
    const p = parseProfile(newborn('dreadknight'));
    expect([p.level, p.gold, startsIn(p)]).toEqual([1, 0, WAKING.zone]); expect(Object.values(p.worn).map(i => i!.rarity)).toEqual(['poor']); expect(p.trained).toEqual(['gravegrip']);
    expect([ZONE_LEVEL[WAKING.zone as 'enclave'], ZONE_TOP[WAKING.zone as 'enclave']]).toEqual([1, 9]);
  });
  it('one made while they woke at 55 and never played is still 55, in full armour, in their city', () => {
    const p = parseProfile(JSON.stringify({ cls: 'dreadknight', level: 55, cap60: true, slots8: true, asleep: true })), g = risenGear();
    expect([p.level, p.gold, startsIn(p)]).toEqual([55, WAKING.gold, 'town']); expect(buildOf(p).risen).toBeUndefined(); expect(p.trained!.length).toBeGreaterThan(10);
    for (const sl of [...ARMOUR_SLOTS, 'two'] as const) { expect(p.worn[sl], sl).toEqual(g[sl]); expect(g[sl]!.level).toBeLessThanOrEqual(WAKING.was); }
  });
  it('one half-way through those first quests at 55 is past them, a board to go to', () => {
    const old = { ...start(), risen: 2, givers: [{ quest: 'crusaderskulls', have: 3, status: 'taken', at: 0, where: WAKING.zone, step: 3, risen: true }] } as State;
    const s = carryOver(newGame(7, zoneSeed(4242, WAKING.zone), { bounty: true, cls: 'dreadknight', level: 55, xp: 0 }), old);
    expect(s.risen).toBeUndefined(); expect(s.givers.some(g => g.risen)).toBe(false); expect(s.givers.filter(g => g.status === 'offer')).toHaveLength(3);
    const young = start(), kept = carryOver(newGame(7, young.worldSeed, { bounty: true, cls: 'dreadknight', level: 1, xp: 0 }), young); // (and a new one keeps theirs)
    expect(kept.risen).toBe(0); expect(kept.givers).toMatchObject([{ quest: WAKING.quests[0], status: 'taken' }]);
  });
  it('before Acherus, with something for each quest in the zone', () => {
    const s = start(), z = zone(s.worldSeed), m = z.marks!.find(o => o.kind === WAKING.mark)!;
    expect(zoneKind(s.worldSeed)).toBe(WAKING.zone);
    expect(Math.hypot(s.player.pos.x - m.x, s.player.pos.z - m.z)).toBeLessThan(WAKING.door + 3);
    expect(s.givers).toMatchObject([{ quest: WAKING.quests[0], status: 'taken', where: WAKING.zone }]);
    expect(s.nodes!.list.filter(n => n.quest === WAKING.quests[0]).length).toBeGreaterThanOrEqual(s.givers[0].need!); // (the arrows to gather, there from the start)
    const easy = s.camps.filter(c => c.swarm); expect(easy).toHaveLength(1); // (their first fight's an easy one: OPENING)
    for (const id of WAKING.quests) { const q = QUESTS.find(q => q.id === id)!; if (q.kind !== 'boss' && q.from.length) expect(z.camps.some(c => c.enemies.some(e => q.from.includes(e))), id).toBe(true); }
  });
  it('each quest done brings the next, with the trainer after the first; then the trainer again, then the board there', () => {
    let s: State = start(), told = 0;
    const visit = (s: State) => { const home = { ...newGame(7, zoneSeed(4242, 'town'), { bounty: true, cls: 'dreadknight', level: 3, xp: 0, trained: [] }), givers: structuredClone(s.givers), ...(s.risen !== undefined ? { risen: s.risen } : {}) }; expect(trainerOf(home)!.kind).toMatch(/^t_barrow_/); return step(home, { ...input, visit: 'trainer' }); };
    for (const id of WAKING.quests) {
      expect(s.givers.map(g => g.quest)).toEqual([id]);
      if (id === 'trainer') { // (still theirs to make till they've been; then the next, and a flight back to it)
        s = step(s, input).state; expect(s.givers[0].quest).toBe('trainer');
        const r = visit(s); told += r.events.filter(e => e.type === 'risen').length; expect(r.state.givers).toMatchObject([{ quest: 'lightspoint', status: 'taken', where: WAKING.zone }]); expect(flights(r.state)).toContain(WAKING.zone);
        s = { ...s, givers: r.state.givers, risen: r.state.risen }; continue;
      }
      s = structuredClone(s); s.givers[0].status = 'done';
      const xp = s.xpRun, r = step(s, input); s = r.state;
      expect(s.xpRun).toBeGreaterThan(xp); told += r.events.filter(e => e.type === 'risen').length;
    }
    expect(told).toBe(WAKING.quests.length); expect(s.risen).toBeUndefined();
    expect(s.givers).toMatchObject([{ quest: 'trainer', status: 'done', where: 'town' }]);
    expect(visit(s).state.givers).toEqual([]);
    for (let n = 0; n < 31; n++) s = step(s, input).state;
    expect(s.givers.filter(g => g.where === WAKING.zone && g.status === 'offer')).toHaveLength(3); expect(con(ZONE_LEVEL[WAKING.zone as 'enclave'], 1)).toBe('white');
  });
  it('one who has been to the trainer already, with nothing new to learn, isn\'t sent', () => {
    const s = { ...start(), trainerAt: 1 }; s.givers[0].status = 'done';
    expect(step(s, input).state.givers).toMatchObject([{ quest: 'lightspoint' }]);
  });
  it('the Lich King has words of his own for them', () => {
    const c = { name: 'Osmere', cls: 'Death Knight', zone: '', settlement: '', city: 'Stormwind' };
    for (const id of ['guardian_valroth', 'trainer'] as const) { const t = questStory(QUESTS.find(q => q.id === id)!, c, 3, true).tell; expect(t).not.toMatch(/\{/); expect(RISEN_STORY[id]).toBeTruthy(); }
  });
});
