import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { boardAt, carryOver, newGame as fresh, stoneAt, step } from './sim';
import { NO_ONES, REP_IDS, REP_MAX, STANDINGS, earn, repAt, repOf, repsFrom, repsOf, standingAt, standingWith, titleOf, titleWorn, within, type RepId } from './reputation';
import { hasQuests } from './maps';
import { ZONES, zone, zoneSeed } from './world';
import { BOUNTY, REPUTATION, RIFT } from './tuning';
import { ROAD } from './rifts';
import { idle, newGame, run } from './testkit';
import type { GameEvent, State } from './types';

const was = REPUTATION.on;
beforeEach(() => { REPUTATION.on = true; }); afterEach(() => { REPUTATION.on = was; });

/** The board's three quests done, and handed in there. */
function handedIn(reps?: Partial<Record<RepId, number>>, level = 30) {
  let s = newGame(7, zoneSeed(7, 'town'), { level, ...(reps ? { recent: { zones: [], quests: [], reps } } : {}) });
  const at = boardAt(s)!; s.player.pos = { x: at.x, z: at.z + 2.5 };
  s = run(s, 1, { board: 'town' }).s;
  const zones = s.givers.map(g => g.where);
  for (const g of s.givers) { g.status = 'done'; g.have = 99; }
  return { ...run(s, 1, { board: 'town' }), zones };
}
const inDungeon = (id: string, reps: Partial<Record<RepId, number>> = {}) => {
  const s = newGame(5, zoneSeed(7, 'town'), { level: 60, recent: { zones: [], quests: [], reps } }); s.player.pos = { ...stoneAt(s)! }; s.recent.road = ROAD[ROAD.length - 1].id;
  return step(s, { ...idle, rift: { id } }).state;
};
/** Its boss out and felled, everything else gone. */
function cleared(s: State) {
  s.rift!.fill = RIFT.need; s = run(s, 1).s;
  const boss = s.enemies.find(e => e.id === s.boss)!, ev: GameEvent[] = [];
  s.enemies = [boss]; boss.state = 'chase'; boss.t = 0; s.player.pos = { x: boss.pos.x + 1.6, z: boss.pos.z };
  for (let k = 0; k < 1200 && !s.rift?.home; k++) { s.player.hp = s.player.maxHp = 1e6; for (const e of s.enemies) e.hp = Math.min(e.hp, 1); const r = step(s, { ...idle, strike: k % 20 === 0 }); s = r.state; ev.push(...r.events); }
  return { s, ev };
}
const told = (ev: GameEvent[]) => ev.flatMap(e => e.type === 'rep' ? [e] : []), rises = (ev: GameEvent[]) => ev.flatMap(e => e.type === 'standing' ? [e] : []);

describe('reputations', () => {
  it('are out of the game for now', () => { expect(was).toBe(false); });

  it('every zone, dungeon and raid is one faction\'s, or known to be no one\'s', () => {
    for (const side of ['alliance', 'horde'] as const) for (const k of ZONES) {
      const id = repAt(k, side);
      expect(id === null, k).toBe(NO_ONES.includes(k));
      if (id && side === 'alliance') expect(repsOf(side), k).toContain(id);
      if (id && side === 'horde') expect(['arathor', 'stormpike', 'wildhammer', 'honorhold', 'kurenai', 'valiance'], k).not.toContain(id);
    }
    const all = repsOf('alliance').flatMap(id => [...repOf(id).places]); expect(new Set(all).size).toBe(all.length); // (one each)
    expect(repAt('hellfire')).toBe('honorhold'); expect(repAt('hellfire', 'horde')).toBe('thrallmar'); expect(repAt('hillsbrad', 'horde')).toBe('undercity');
    for (const id of REP_IDS) expect(repOf(id).places.length, id).toBeGreaterThan(0);
    expect(new Set(REP_IDS.map(id => repOf(id).name)).size).toBe(REP_IDS.length);
  });

  it('stand by WoW\'s own steps, and never go past Exalted', () => {
    expect([0, 2999, 3000, 8999, 9000, 21000, 41999, 42000, 1e6].map(n => STANDINGS[standingAt(n)])).toEqual(['Neutral', 'Neutral', 'Friendly', 'Friendly', 'Honoured', 'Revered', 'Revered', 'Exalted', 'Exalted']);
    expect(within(4250)).toEqual({ got: 1250, of: 6000 }); expect(within(REP_MAX)).toEqual({ got: 1, of: 1 });
    const r = {}; expect(earn(r, 'hodir', 10000)).toEqual([1, 2]); expect(earn(r, 'hodir', 1e6)).toEqual([3, 4]); expect(r).toEqual({ reps: { hodir: REP_MAX } });
    expect(repsFrom({ hodir: 5, nobody: 9, kirintor: NaN } as never)).toEqual({ hodir: 5 });
  });

  it('a quest earns it with whoever\'s zone it was for', () => {
    const { s, events, zones } = handedIn();
    expect(zones.every(hasQuests)).toBe(true);
    expect(told(events).map(e => e.id).sort()).toEqual(zones.map(z => repAt(z)).sort());
    expect(Object.values(s.recent.reps!).reduce((a, b) => a + b, 0)).toBe(BOUNTY.board * REPUTATION.quest);
  });

  it('a new standing brings its own: a purse, a rare, then epics', () => {
    const near = (n: number) => handedIn(Object.fromEntries(REP_IDS.map(id => [id, REPUTATION.steps[n] - 1])));
    const loot = (r: ReturnType<typeof near>) => r.events.flatMap(e => e.type === 'drop' ? [e.item.rarity] : []);
    const friendly = near(1); expect(rises(friendly.events).every(e => e.standing === 1)).toBe(true); expect(friendly.events.some(e => e.type === 'coin')).toBe(true); expect(loot(friendly)).toHaveLength(BOUNTY.cache);
    const rare = near(2); expect(loot(rare).filter(x => x === 'blue').length).toBeGreaterThanOrEqual(rises(rare.events).length);
    for (const n of [3, 4]) { const r = near(n); expect(loot(r).filter(x => x === 'epic').length).toBeGreaterThanOrEqual(rises(r.events).length); expect(rises(r.events)[0].standing).toBe(n); }
  });

  it('a dungeon earns it by its kills and by being completed, about as much as three quests', () => {
    const r = cleared(inDungeon('stratholmedead')), at = RIFT.boss * REPUTATION.kill + REPUTATION.clear;
    expect(told(r.ev)).toEqual([expect.objectContaining({ id: 'argentdawn', points: at })]); // (told once, all together)
    expect(r.s.recent.reps).toEqual({ argentdawn: at }); expect(r.s.rift!.rep).toBeUndefined();
    const whole = RIFT.need * REPUTATION.kill + at; expect(whole / (BOUNTY.board * REPUTATION.quest)).toBeCloseTo(1, 1);
    expect(cleared(inDungeon('zulaman')).s.recent.reps).toEqual({}); // (WoW gives it to no one)
  });

  it('is kept with the character, whatever the save', () => {
    const recent = { zones: [], quests: [], reps: { hodir: 4000 } }, s = fresh(1, zoneSeed(7, 'town'), { level: 60, xp: 0, recent });
    expect(s.recent.reps).toEqual({ hodir: 4000 });
    const old = inDungeon('stratholmedead'); old.rift!.rep = 320;
    expect(carryOver(fresh(1, old.worldSeed, { level: 60, xp: 0, recent }), old).rift!.rep).toBe(320);
    expect(zone(old.worldSeed).kind).toBe('stratholmedead');
  });

  it('Exalted gives a title to wear', () => {
    const r = { reps: { shatteredsun: REP_MAX, hodir: 5 } };
    expect(standingWith(r, 'shatteredsun')).toBe(4); expect(titleWorn(r, 'shatteredsun')).toBe('of the Shattered Sun'); expect(titleOf('kingsreach')).toBe('of Kingsreach'); expect(titleOf('argentdawn')).toBe('of the Order of the Argent Dawn');
    expect(titleWorn(r, 'hodir')).toBe(''); expect(titleWorn(r, undefined)).toBe('');
    REPUTATION.on = false; expect(titleWorn(r, 'shatteredsun')).toBe('');
  });

  it('switched off, nothing is earned, told or given, and the game\'s other rolls come out the same', () => {
    REPUTATION.on = false;
    const quests = handedIn(); expect(quests.s.recent.reps).toBeUndefined(); expect([...told(quests.events), ...rises(quests.events)]).toEqual([]);
    const r = cleared(inDungeon('stratholmedead')); expect(r.s.recent.reps).toEqual({}); expect(told(r.ev)).toEqual([]);
    REPUTATION.on = true; expect(handedIn().s.seed).toBe(quests.s.seed); // (nor when on, short of a new standing)
  });
});
