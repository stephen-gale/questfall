import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { carryOver, newGame as fresh, stoneAt, step } from './sim';
import { NO_ONES, REP_IDS, REP_MAX, STANDINGS, earn, placesOfRep, repAt, repOf, repsAt, repsFrom, repsOf, standingAt, inWords, within, type RepId } from './reputation';
import { ZONES, zone, zoneSeed } from './world';
import { BOUNTY, REPUTATION, RIFT } from './tuning';
import { offLimits } from './maps/pact';
import { byBoard, finish, idle, newGame, run } from './testkit';
import type { GameEvent, State } from './types';

const was = REPUTATION.on;
beforeEach(() => { REPUTATION.on = true; }); afterEach(() => { REPUTATION.on = was; });

/** The board's three quests done, and handed in there. */
function handedIn(reps?: Partial<Record<RepId, number>>, level = 30) {
  const s = run(byBoard(7, 'arathi', { level, ...(reps ? { recent: { zones: [], quests: [], reps } } : {}) }), 1, { board: 'arathi' }).s;
  return run(finish(s), 1, { board: 'arathi' });
}
const inDungeon = (id: string, reps: Partial<Record<RepId, number>> = {}) => {
  const s = newGame(5, zoneSeed(7, 'town'), { level: 60, recent: { zones: [], quests: [], reps } }); s.player.pos = { ...stoneAt(s)! };
  return step(s, { ...idle, rift: { id } }).state;
};
/** Its boss out and felled, everything else gone. */
function cleared(s: State) {
  s = run(s, 1).s;
  const boss = s.enemies.find(e => e.id === s.boss)!, ev: GameEvent[] = [];
  s.enemies = [boss]; boss.state = 'chase'; boss.t = 0; s.player.pos = { x: boss.pos.x + 1.6, z: boss.pos.z };
  for (let k = 0; k < 1200 && !s.rift?.home; k++) { s.player.hp = s.player.maxHp = 1e6; for (const e of s.enemies) e.hp = Math.min(e.hp, 1); const r = step(s, { ...idle, strike: k % 20 === 0 }); s = r.state; ev.push(...r.events); }
  return { s, ev };
}
const told = (ev: GameEvent[]) => ev.flatMap(e => e.type === 'rep' ? [e] : []), rises = (ev: GameEvent[]) => ev.flatMap(e => e.type === 'standing' ? [e] : []);

describe('reputations', () => {
  it('every zone, dungeon and raid is one faction\'s, or known to be no one\'s', () => {
    for (const side of ['alliance', 'horde'] as const) for (const k of ZONES) {
      const id = repAt(k, side), none = NO_ONES.includes(k) || offLimits(k, side) && !repOf('violeteye').places.includes(k);
      expect(id === null, `${side} ${k}`).toBe(none);
      if (id) expect([side, undefined], `${side} ${k}`).toContain(repOf(id).side); // (never the other side's: Steve 2026-12-28)
    }
    for (const side of ['alliance', 'horde'] as const) for (const id of repsOf(side)) expect(placesOfRep(id, side).filter(k => !offLimits(k, side)).length, `${side} ${id}`).toBeGreaterThan(0); // (each can be earned)
    expect(repAt('hellfire')).toBe('honorhold'); expect(repAt('hellfire', 'horde')).toBe('thrallmar'); expect(repAt('hillsbrad', 'horde')).toBe('undercity'); expect(repAt('ragefire')).toBeNull(); expect(repAt('stockade', 'horde')).toBeNull();
    for (const id of REP_IDS) expect(repOf(id).places.length, id).toBeGreaterThan(0);
    expect(new Set(REP_IDS.map(id => repOf(id).name)).size).toBe(REP_IDS.length);
  });

  it('stand by WoW\'s own steps, and never go past Exalted', () => {
    expect([0, 2999, 3000, 8999, 9000, 21000, 41999, 42000, 1e6].map(n => STANDINGS[standingAt(n)])).toEqual(['Neutral', 'Neutral', 'Friendly', 'Friendly', 'Honored', 'Revered', 'Revered', 'Exalted', 'Exalted']);
    expect(within(4250)).toEqual({ got: 1250, of: 6000 }); expect(within(REP_MAX)).toEqual({ got: 1, of: 1 });
    const r = {}; expect(earn(r, 'hodir', 10000)).toEqual([1, 2]); expect(earn(r, 'hodir', 1e6)).toEqual([3, 4]); expect(r).toEqual({ reps: { hodir: REP_MAX } });
    expect(repsFrom({ hodir: 5, nobody: 9, kirintor: NaN } as never, 'alliance')).toEqual({ hodir: 5 });
    // (What was earned with the other side's goes to your own.)
    expect(repsFrom({ kingsreach: 100, orgrimmar: 50, thunderbluff: 7 }, 'alliance')).toEqual({ kingsreach: 150, darnassus: 7 }); expect(repsFrom({ kingsreach: 100, orgrimmar: 42000 }, 'horde')).toEqual({ orgrimmar: REP_MAX });
  });

  it('a quest earns it with whoever\'s zone it was for', () => {
    const { s, events } = handedIn();
    expect(told(events).map(e => e.id)).toEqual(Array(BOUNTY.board).fill(repAt('arathi')));
    expect(Object.values(s.recent.reps!).reduce((a, b) => a + b, 0)).toBe(BOUNTY.board * REPUTATION.quest);
  });

  it('the Skyguard and the Wintersaber Trainers are earned beside whoever\'s place it is, by its quests', () => {
    expect(repsAt('bladesedge', 'horde')).toEqual(['ogrila', 'skyguard']); expect(repsAt('terokkar', 'alliance')).toEqual(['lowercity', 'skyguard']);
    expect(repsAt('snow', 'alliance')).toEqual(['steamwheedle', 'wintersaber']); expect(repsAt('snow', 'horde')).toEqual(['steamwheedle']); expect(repsAt('ragefire', 'alliance')).toEqual([]);
    const s = run(byBoard(7, 'snow', { level: 60 }), 1, { board: 'snow' }).s, r = run(finish(s), 1, { board: 'snow' });
    expect(r.s.recent.reps).toEqual({ steamwheedle: BOUNTY.board * REPUTATION.quest, wintersaber: BOUNTY.board * REPUTATION.quest });
  });

  it('a new standing is told, and brings nothing with it (Steve: achievements only)', () => {
    const near = (n: number) => handedIn(Object.fromEntries(REP_IDS.map(id => [id, REPUTATION.steps[n] - 1])));
    const given = (r: ReturnType<typeof near>) => r.events.filter(e => e.type === 'drop' || e.type === 'coin').length, plain = given(handedIn());
    for (const n of [1, 2, 3, 4]) { const r = near(n); expect(rises(r.events).length).toBeGreaterThan(0); expect(rises(r.events).every(e => e.standing === n)).toBe(true); expect(given(r)).toBe(plain); }
  });

  it('a dungeon earns it by its kills and by being completed, about as much as three quests', () => {
    const r = cleared(inDungeon('stratholmedead')), at = RIFT.boss * REPUTATION.kill + REPUTATION.clear;
    expect(told(r.ev)).toEqual([{ type: 'rep', id: 'argentdawn', points: RIFT.boss * REPUTATION.kill, boss: true }, { type: 'rep', id: 'argentdawn', points: at }]); // (his as he falls, then the whole)
    expect(r.s.recent.reps).toEqual({ argentdawn: at }); expect(r.s.rift!.rep).toBeUndefined();
    const whole = RIFT.packs[0] * RIFT.pack * REPUTATION.kill + at; expect(whole / (BOUNTY.board * REPUTATION.quest)).toBeCloseTo(1.2, 1);
    expect(cleared(inDungeon('zulaman')).s.recent.reps).toEqual({}); // (WoW gives it to no one)
  });

  it('a boss gives his as he falls, one left till after the last too (Steve 2026-12-30)', () => {
    const each = RIFT.boss * REPUTATION.kill;
    for (const after of [false, true]) {
      let s = inDungeon('stratholmedead'); if (after) s = cleared(s).s;
      const c = zone(s.worldSeed).camps.find(c => c.boss)!, had = s.recent.reps?.argentdawn ?? 0, whole = s.rift!.rep ?? 0, ev: GameEvent[] = [];
      delete s.rift!.armed; s.player.pos = { x: c.x + 1.6, z: c.z };
      for (let k = 0; k < 1200 && !told(ev).length; k++) {
        s.player.hp = s.player.maxHp = 1e6; for (const e of s.enemies) if (e.camp === c.id) e.hp = Math.min(e.hp, 1);
        const b = s.enemies.find(e => e.camp === c.id && e.hp > 0); if (b) s.player.pos = { x: b.pos.x + 1.6, z: b.pos.z };
        const r = step(s, { ...idle, strike: k % 20 === 0 }); s = r.state; ev.push(...r.events);
      }
      expect(told(ev), String(after)).toEqual([{ type: 'rep', id: 'argentdawn', points: each, boss: true }]);
      const got = s.recent.reps!.argentdawn! - had; expect(got).toBeGreaterThanOrEqual(each); expect(s.rift!.rep ?? 0).toBe(after ? 0 : whole + got);
    }
  });

  it('is kept with the character, whatever the save', () => {
    const recent = { zones: [], quests: [], reps: { hodir: 4000 } }, s = fresh(1, zoneSeed(7, 'town'), { level: 60, xp: 0, recent });
    expect(s.recent.reps).toEqual({ hodir: 4000 });
    const old = inDungeon('stratholmedead'); old.rift!.rep = 320;
    expect(carryOver(fresh(1, old.worldSeed, { level: 60, xp: 0, recent }), old).rift!.rep).toBe(320);
    expect(zone(old.worldSeed).kind).toBe('stratholmedead');
  });

  it('are named as a sentence would', () => { expect((['shatteredsun', 'kingsreach', 'argentdawn'] as const).map(inWords)).toEqual(['the Shattered Sun Offensive', 'Stormwind', 'the Argent Dawn']); });

  it('switched off, nothing is earned, told or given, and the game\'s other rolls come out the same', () => {
    REPUTATION.on = false;
    const quests = handedIn(); expect(quests.s.recent.reps).toBeUndefined(); expect([...told(quests.events), ...rises(quests.events)]).toEqual([]);
    const r = cleared(inDungeon('stratholmedead')); expect(r.s.recent.reps).toEqual({}); expect(told(r.ev)).toEqual([]);
    REPUTATION.on = true; expect(handedIn().s.seed).toBe(quests.s.seed); // (nor when on)
  });
});
