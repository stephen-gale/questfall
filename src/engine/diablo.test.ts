// Diablo mode (Steve 2026-12-30): packs of twenty, each weaker and worth less, moves that cost nothing, and blows, shots and charges you step out of (DIABLO).
import { describe, expect, it } from 'vitest';
import { arena, idle, newGame, secs } from './testkit';
import { carryOver, fixCounts, mightOf, packSize, questDef, step } from './sim';
import { QUESTS } from './talents';
import { zone, zoneSeed } from './world';
import { sparePacks, standDown } from './rifts';
import { isRift } from './maps';
import { CLASS_ABILITIES, DIABLO, GCD, between, type EnemyType } from './tuning';
import { CLASSES } from './loot';
import { mods } from './talents';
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
const camp = (input: Input, k = 'westfall', pick = (d: any) => !d.boss && !d.who && !d.rare && !standDown(zone(zoneSeed(7, k as any))).has(d.id)) => {
  let s = newGame(3, zoneSeed(7, k as any), { level: 20, xp: 0 }); const d = zone(s.worldSeed).camps.find(pick)!; s = step(s, input).state; s.player.pos = { x: d.x + 14, z: d.z }; s = step(s, input).state; return { s, d };
};
const of = (s: State, d: any) => s.enemies.filter(e => e.camp === d.id);

describe('Diablo mode', () => {
  it('has packs of twenty, each with less health', () => {
    for (const k of ['westfall', 'duskwood', 'stonetalon']) {
      const a = camp(idle, k), b = camp(ON, k); expect(of(b.s, b.d), k).toHaveLength(DIABLO.pack);
      const one = of(a.s, a.d)[0], its = of(b.s, b.d).find(e => e.type === one.type && !e.lead)!; expect(its.maxHp / one.maxHp).toBeCloseTo(between(DIABLO.hp, one.level) / between(GCD.mob, mightOf(one)), 1);
    }
  });
  it('keeps its packs apart, every kind still there, and has them all back with it off', () => {
    for (const k of ['forest', 'westfall', 'desolace', 'icecrown', 'moltencore'] as const) {
      const z = zone(zoneSeed(7, k)), out = standDown(z), deep = isRift(k) ? sparePacks(z) : new Set<number>(), all = z.camps.filter(c => !c.boss && !c.who && !c.rare && !deep.has(c.id)), up = all.filter(c => !out.has(c.id));
      expect(new Set(up.flatMap(c => c.enemies)), k).toEqual(new Set(all.flatMap(c => c.enemies)));
      const near = up.map(c => up.filter(o => Math.hypot(o.x - c.x, o.z - c.z) < DIABLO.wake).length).sort((a, b) => a - b); expect(near[near.length >> 1], k).toBeLessThanOrEqual(5);
    }
    const z = zone(zoneSeed(7, 'westfall')), gone = standDown(z), pick = (d: any) => gone.has(d.id), a = camp(ON, 'westfall', pick); expect(of(a.s, a.d)).toHaveLength(0); expect(of(step(a.s, idle).state, a.d).length).toBeGreaterThan(0);
  });
  it('comes and goes with the switch, wherever you are', () => {
    const { s, d } = camp(ON), many = of(s, d).length, few = d.enemies.reduce((t: number, e: EnemyType) => t + packSize(e, 20), 0); let t = step(s, idle).state; expect(t.diablo).toBeUndefined(); expect(of(t, d)).toHaveLength(few);
    t = step(t, ON).state; expect(of(t, d)).toHaveLength(many);
    // (Mid-fight: no more of them left than there would be, as hurt as they were.)
    const f = camp(ON); for (const e of of(f.s, f.d)) { e.state = 'chase'; e.hp = e.maxHp / 2; } const u = step(f.s, idle).state, left = of(u, f.d); expect(left).toHaveLength(few); for (const e of left) expect(e.hp / e.maxHp).toBeCloseTo(0.5, 1);
  });
  it('asks for the mobs in their hundreds, and gives the count back as it was', () => {
    for (const kind of ['slay', 'collect'] as const) {
      const q = QUESTS.find(q => q.kind === kind && !q.off && !q.assault)!, quest = q.id, held = (s: State) => { const g = s.givers.find(o => o.quest === quest)!; return [g.have, g.need]; };
      const world = (level = 12) => newGame(3, zoneSeed(7, 'westfall'), { level, xp: 0, bounty: true });
      for (const level of [1, 30, 60]) { const s = step({ ...world(level), givers: [] }, ON).state, kills = questDef(s, quest).need / (kind === 'collect' ? q.chance : 1); expect(kills, `${kind} ${level}`).toBeGreaterThan(190); expect(kills).toBeLessThan(515); }
      let s = world(); s.givers = [{ quest, have: 3, need: 8, status: 'taken', where: 'westfall' }];
      s = step(s, ON).state; const on = held(s); expect(on[1]).toBe(questDef({ ...s, givers: [] }, quest).need); expect(on[0]! / on[1]!).toBeCloseTo(3 / 8, 1); s = step(s, ON).state; expect(held(s)).toEqual(on);
      // (Kept through an update, the mode on: never turned twice.)
      expect(held(step(carryOver(world(), structuredClone(s)), ON).state)).toEqual(on);
      expect(held(step(s, idle).state)).toEqual([3, 8]);
      // (Taken in the mode's earlier builds: four times as many, or three to slay and as many as ever to loot.)
      for (const [have, need, times] of [[12, 32, 4], kind === 'slay' ? [9, 24] : [3, 8]] as [number, number, number?][]) {
        const old = structuredClone(s), g = old.givers[0]; delete g.plain; Object.assign(g, { have, need, ...(times ? { times } : {}) }); fixCounts(old);
        const now = step(old, ON).state; expect(held(now)).toEqual(on); expect(held(step(now, idle).state)).toEqual([3, 8]);
      }
    }
  });
  it('costs nothing, and every move waits its own second and a half', () => {
    for (const cls of CLASSES) for (const level of [20, 60]) {
      const s = newGame(3, zoneSeed(7, 'westfall'), { level, xp: 0, cls }); s.diablo = true; const m = mods(s);
      for (const id of CLASS_ABILITIES[cls]) { expect(m.cost(id), id).toBe(0); expect(m.cooldown(id), id).toBe(DIABLO.cooldown); expect(m.charges(id), id).toBe(1); }
    }
    // (Two different ones one after the other, neither again till its time's up.)
    let s = arena(['goblin', 0, -1.4]); s.level = 20; const e = s.enemies[0]; e.hp = e.maxHp = 1e9; e.state = 'stunned'; e.t = 1e9; const cast: [string, number][] = [];
    for (let k = 0; k < secs(6); k++) { const r = step(s, { ...ON, ability: k % 2 ? 'heroic' : 'rend' }); s = r.state; for (const v of r.events) if (v.type === 'ability') cast.push([v.id, k]); }
    for (const id of ['heroic', 'rend']) { const at = cast.filter(c => c[0] === id).map(c => c[1]); expect(at.length, id).toBeGreaterThanOrEqual(3); for (let i = 1; i < at.length; i++) expect(at[i] - at[i - 1]).toBeGreaterThanOrEqual(secs(DIABLO.cooldown) - 2); }
    expect(cast.length).toBeGreaterThanOrEqual(6);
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
