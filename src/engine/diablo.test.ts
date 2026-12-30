// Diablo mode (Steve 2026-12-30): four times the mobs, each weaker and worth less, and blows, shots and charges you step out of (DIABLO).
import { describe, expect, it } from 'vitest';
import { arena, idle, newGame, secs } from './testkit';
import { carryOver, fixCounts, mightOf, packSize, questDef, step } from './sim';
import { QUESTS } from './talents';
import { zone, zoneSeed } from './world';
import { DIABLO, GCD, between, isBoss, type EnemyType } from './tuning';
import type { GameEvent, Input, State, Vec } from './types';

const ON: Input = { ...idle, diablo: true }, BARE = { dodge: -1, parry: -1, block: -1 };
const OUTCOME = ['hurt', 'dodge', 'parry', 'blocked'];
const facing = (type: EnemyType, z: number): State => {
  const s = arena([type, 0, z]), e = s.enemies[0]; e.cd = 0; e.hp = e.maxHp = 1e9; s.player.hp = s.player.maxHp = 1e7; s.fx = { ...s.fx, ...BARE }; return step(s, ON).state;
};
/** What comes of its first attack, stepping `way` from when it begins (a blow) or lets go (a shot). */
function first(s: State, way: Vec, from: 'windup' | 'shot'): GameEvent[] {
  const all: GameEvent[] = []; let off = false;
  for (let k = 0; k < secs(6); k++) {
    const r = step(s, { ...ON, move: off ? way : { x: 0, z: 0 } }); s = r.state; all.push(...r.events);
    if (r.events.some(e => e.type === from)) off = true;
    if (off && (from === 'windup' ? r.events.some(e => e.type === 'enemySwing') : !s.shots.some(o => !o.mine))) break;
  }
  expect(off).toBe(true); return all;
}
/** A zone with the camp nearest `n` in come upon. */
const camp = (input: Input, k = 'westfall', pick = (d: any) => !d.boss && !d.who && !d.rare) => {
  let s = newGame(3, zoneSeed(7, k as any), { level: 20, xp: 0 }); const d = zone(s.worldSeed).camps.find(pick)!; s = step(s, input).state; s.player.pos = { x: d.x + 14, z: d.z }; s = step(s, input).state; return { s, d };
};
const of = (s: State, d: any) => s.enemies.filter(e => e.camp === d.id);

describe('Diablo mode', () => {
  it('has four times the mobs, with a quarter of the health each; bosses are as they were', () => {
    const a = camp(idle), b = camp(ON), n = a.d.enemies.reduce((t: number, e: EnemyType) => t + packSize(e, 20), 0);
    expect(of(a.s, a.d)).toHaveLength(n); expect(of(b.s, b.d)).toHaveLength(n * DIABLO.many);
    const one = of(a.s, a.d)[0], its = of(b.s, b.d).find(e => e.type === one.type && !e.lead)!; const eased = (l: number) => between(GCD.mob, l); expect(its.maxHp / one.maxHp).toBeCloseTo(DIABLO.hp / eased(mightOf(one)), 1); // (the global cooldown's easing is off there)
    const boss = (i: Input) => camp(i, 'moltencore', d => isBoss(d.enemies[0])); const x = boss(idle), y = boss(ON); const was = of(x.s, x.d); expect(of(y.s, y.d)).toHaveLength(was.length); of(y.s, y.d).forEach((e, i) => expect(was[i].maxHp / e.maxHp).toBeCloseTo(between(GCD.boss, mightOf(e)), 2));
  });
  it('comes and goes with the switch, wherever you are', () => {
    const { s, d } = camp(ON), many = of(s, d).length; let t = step(s, idle).state; expect(t.diablo).toBeUndefined(); expect(of(t, d)).toHaveLength(many / DIABLO.many);
    t = step(t, ON).state; expect(of(t, d)).toHaveLength(many);
    // (Mid-fight: no more of them left than there would be, as hurt as they were.)
    const f = camp(ON); for (const e of of(f.s, f.d)) { e.state = 'chase'; e.hp = e.maxHp / 2; } const u = step(f.s, idle).state, left = of(u, f.d); expect(left).toHaveLength(many / DIABLO.many); for (const e of left) expect(e.hp / e.maxHp).toBeCloseTo(0.5, 1);
  });
  it('asks four times as many to slay or loot, and gives the count back as it was', () => {
    for (const kind of ['slay', 'collect'] as const) {
      const quest = QUESTS.find(q => q.kind === kind && !q.off && !q.assault)!.id, ask = (s: State) => questDef(s, quest).need, held = (s: State) => { const g = s.givers.find(o => o.quest === quest)!; return [g.have, g.need]; };
      let s = newGame(3, zoneSeed(7, 'westfall'), { level: 12, xp: 0, bounty: true }); s.givers = []; const plain = ask(s); s = step(s, ON).state; expect(ask(s), kind).toBe(plain * DIABLO.many); s = step(s, idle).state;
      s.givers = [{ quest, have: 3, need: 8, status: 'taken', where: 'westfall' }];
      s = step(s, ON).state; expect(held(s)).toEqual([12, 32]); s = step(s, ON).state; expect(held(s)).toEqual([12, 32]);
      // (Kept through an update, the mode on: never turned twice.)
      let t = carryOver(newGame(3, zoneSeed(7, 'westfall'), { level: 12, xp: 0, bounty: true }), structuredClone(s)); t = step(t, ON).state; expect(held(t)).toEqual([12, 32]);
      expect(held(step(s, idle).state)).toEqual([3, 8]);
      // (Taken in the mode's first build: three times as many to slay, as many as ever to loot.)
      const old = structuredClone(s), g = old.givers[0]; delete g.times; Object.assign(g, kind === 'slay' ? { have: 9, need: 24 } : { have: 3, need: 8 }); fixCounts(old); expect(held(step(old, ON).state)).toEqual([12, 32]);
    }
  });
  it('a blow lands if you stand there, and misses if you step back or round', () => {
    for (const t of ['goblin', 'brute'] as const) {
      expect(first(facing(t, -1.4), { x: 0, z: 0 }, 'windup').some(e => e.type === 'hurt'), t).toBe(true);
      for (const way of [{ x: 0, z: 1 }, { x: 1, z: 0 }]) expect(first(facing(t, -1.4), way, 'windup').some(e => OUTCOME.includes(e.type)), t).toBe(false);
    }
  });
  it('a shot hits if you stand there, and flies past if you step aside', () => {
    expect(first(facing('banditmage', -8), { x: 0, z: 0 }, 'shot').some(e => e.type === 'hurt')).toBe(true);
    expect(first(facing('banditmage', -8), { x: 1, z: 0 }, 'shot').some(e => OUTCOME.includes(e.type))).toBe(false);
  });
  it('your auto attack catches those beside its target, only in this mode', () => {
    const hit = (i: Input) => { let s = arena(['goblin', 0, -1.5], ['goblin', 1.2, -1.7]); for (const e of s.enemies) { e.hp = e.maxHp = 1e6; e.state = 'stunned'; e.t = 99; } const ids = new Set<number>();
      s.player.auto = true; s.player.target = s.enemies[0].id; for (let k = 0; k < secs(8); k++) { const r = step(s, i); s = r.state; for (const e of r.events) if (e.type === 'hit') ids.add(e.id); } return ids.size; };
    expect(hit(idle)).toBe(1); expect(hit(ON)).toBe(2);
  });
});
