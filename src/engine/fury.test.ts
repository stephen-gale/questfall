// The fury auto attacks fill, and the kill counter (FURY, STREAK in tuning.ts).
import { describe, expect, it } from 'vitest';
import { carryOver, newGame, step } from './sim';
import { mods } from './talents';
import { CLASSES, isRanged, kitOf, ratingFor, type ClassId, type Item } from './loot';
import { FURY, STREAK, TICK } from './tuning';
import type { Enemy, GameEvent, Input, State } from './types';
import { standable, zone } from './world';

const idle: Input = { move: { x: 0, z: 0 }, strike: false, ability: null };
const camp = [...zone(7).camps].filter(c => !c.boss).find(c => { for (let a = 0; a < 16; a++) for (const d of [3, 6]) if (!standable(zone(7), { x: c.x + Math.sin(a / 16 * 6.28) * d, z: c.z + Math.cos(a / 16 * 6.28) * d })) return false; return true; })!;
const foe = (id: number, x: number, z: number, hp = 1e6): Enemy => ({ id, type: 'goblin', level: 20, camp: 0, home: { x: camp.x + x, z: camp.z + z }, pos: { x: camp.x + x, z: camp.z + z }, knock: { x: 0, z: 0 }, facing: 0, hp, maxHp: hp, state: 'stunned', t: 999, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 });
function fight(cls: ClassId, foes: Enemy[]): State {
  const s = newGame(1, 7, { level: 20, xp: 0, cls });
  for (const c of s.camps) { c.status = 'cleared'; c.timer = 9999; }
  s.player.pos = { x: camp.x, z: camp.z }; s.player.facing = Math.PI;
  const item = (kind: Item['kind'], weapon: Item['weapon']): Item => ({ id: 9, kind, name: 'w', level: 20, weapon, damage: ratingFor(20), suffixes: [], stats: {} });
  s.kit = kitOf(isRanged(cls) ? { ranged: item('ranged', cls === 'archer' ? 'bow' : 'wand') } : { main: item('one', 'sword') }, cls, 20);
  s.fx = { ...s.fx, expertise: 1, crit: -1 };
  s.player.hp = s.player.maxHp = mods(s).maxHp; s.recent.places = {}; s.enemies = foes; s.nextId = 900;
  return s;
}
function until(s: State, done: (ev: GameEvent[]) => boolean, seconds = 60) {
  const events: GameEvent[] = [];
  for (let k = 0; k < seconds / TICK; k++) { for (const e of s.enemies) if (e.state === 'stunned') e.pos = { ...e.home }; /* (not knocked out of reach) */ const r = step(s, idle); s = r.state; events.push(...r.events); if (done(r.events)) break; }
  return { s, events };
}
type Hit = Extract<GameEvent, { type: 'hit' }>;
const mine = (ev: GameEvent[]) => ev.filter((e): e is Hit => e.type === 'hit' && e.kind === 'strike');

describe('the fury', () => {
  for (const cls of CLASSES) it(`${cls}: filled by ${FURY.hits} auto attacks on one enemy, then ${FURY.blows} land for triple`, () => {
    const a = until(fight(cls, [foe(100, 0, -1.6)]), ev => ev.some(e => e.type === 'furyReady'));
    expect(mine(a.events)).toHaveLength(FURY.hits); expect(a.s.player.furyN).toBe(FURY.blows);
    const plain = mine(a.events)[0].damage, b = until(a.s, ev => ev.some(e => e.type === 'furyBlow' && e.left === 0));
    const huge = mine(b.events);
    expect(huge).toHaveLength(FURY.blows); expect(huge.every(h => h.fury)).toBe(true);
    for (const h of huge) expect(h.damage / plain).toBeCloseTo(1 + FURY.bonus, 0);
    const c = until(b.s, ev => mine(ev).length > 0); expect(mine(c.events)[0].fury).toBeUndefined();
  });
  it('a pack fills it sooner, and its blows catch the pack too', () => {
    const pack = () => [foe(100, 0, -1.6), foe(101, 0.7, -1.5), foe(102, -0.7, -1.5), foe(103, 1, -1.2)];
    for (const cls of ['knight', 'mage'] as const) {
      const a = until(fight(cls, pack()), ev => ev.some(e => e.type === 'furyReady'));
      expect(mine(a.events).filter(h => h.hitstop > 0), cls).toHaveLength(FURY.hits / FURY.most);
      expect(mine(until(a.s, ev => ev.some(e => e.type === 'furyBlow')).events).filter(h => h.fury).length, cls).toBe(4);
    }
  });
  it('never runs out with time, and is kept over an update', () => {
    const s = fight('knight', []); s.player.fury = 7;
    expect(until(s, () => false, 30).s.player.fury).toBe(7);
    s.player.fury = 0; s.player.furyN = 2;
    const w = until(s, () => false, 30).s; expect(w.player.furyN).toBe(2);
    expect(carryOver(fight('knight', []), w).player.furyN).toBe(2);
  });
  it("a shot of the fury's that meets nothing isn't spent", () => {
    const s = fight('mage', [foe(100, 0, -7)]); s.player.furyN = 3;
    const a = until(s, ev => ev.some(e => e.type === 'shoot')); expect(a.s.player.furyN).toBe(2);
    a.s.enemies = []; expect(until(a.s, () => false, 6).s.player.furyN).toBe(3);
  });
});

describe('the kill counter', () => {
  it('counts on through the fight however long it takes, calls its words, and ends with the last of them', () => {
    let s = fight('knight', Array.from({ length: 11 }, (_, k) => foe(100 + k, 0, 40)));
    const calls: string[] = [];
    for (let k = 0; k < 11; k++) {
      const r = until(s, () => false, 3).s; expect(r.streak ?? 0).toBe(k);
      r.enemies.find(e => e.state !== 'dead')!.hp = 1; const e = r.enemies.find(e => e.hp === 1)!; e.home = { x: camp.x, z: camp.z - 1.6 };
      const d = until(r, ev => ev.some(e => e.type === 'kill'));
      for (const x of d.events) if (x.type === 'streakCall') calls.push(x.name);
      expect(d.events.some(x => x.type === 'streakEnd')).toBe(k === 10);
      s = d.s;
    }
    expect(calls).toEqual([STREAK.calls[0][1]]); expect(s.streak).toBeUndefined();
  });
});
