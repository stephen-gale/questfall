// A group fans out round you, never one on top of another (Steve 2026-12-27).
import { describe, expect, it } from 'vitest';
import { arena, run, secs } from './testkit';
import { fanOut } from './fan';
import { ENEMIES, TICK, type EnemyType } from './tuning';
import type { State } from './types';

const tough = (s: State) => { s.player.hp = s.player.maxHp = 1e8; for (const e of s.enemies) { e.hp = e.maxHp = 1e9; e.cd = 0; } return s; };
/** The least room between two of them, m, from edge to edge; and how far round you they go, rad. */
const room = (s: State) => Math.min(...s.enemies.flatMap((a, i) => s.enemies.slice(i + 1).map(b => Math.hypot(a.pos.x - b.pos.x, a.pos.z - b.pos.z) - ENEMIES[a.type].radius - ENEMIES[b.type].radius)));
const round = (s: State) => { const a = s.enemies.map(e => Math.atan2(e.pos.x - s.player.pos.x, e.pos.z - s.player.pos.z)).sort((x, y) => x - y); return Math.PI * 2 - Math.max(...a.map((x, i) => (a[i + 1] ?? a[0] + Math.PI * 2) - x)); };
/** So many of a kind, all from one side, in a file. */
const file = (type: EnemyType, n: number, off = 5) => tough(arena(...Array.from({ length: n }, (_, k) => [type, 0.05 * (k % 2), -off - k * 1.1] as [EnemyType, number, number])));

describe('a group round you', () => {
  for (const [type, n] of [['goblin', 2], ['goblin', 3], ['wolf', 3], ['brute', 3], ['goblin', 5], ['mammoth', 3], ['scarletmarksman', 3]] as [EnemyType, number][])
    it(`${n} of ${type} from one side stand apart, and still land their blows`, () => {
      const r = run(file(type, n, type === 'scarletmarksman' ? 9 : 5), secs(7));
      expect(room(r.s)).toBeGreaterThan(0.45);
      expect(new Set(r.events.filter(e => e.type === 'windup').map(e => (e as { id: number }).id)).size).toBe(n);
    });
  it('a few make a fan before you, a crowd a ring', () => {
    expect(round(run(file('goblin', 3), secs(7)).s)).toBeLessThan(Math.PI);
    expect(round(run(file('goblin', 7), secs(12)).s)).toBeGreaterThan(Math.PI * 1.3);
  });
  it('once in their places they stand still', () => {
    const s = run(file('goblin', 5), secs(10)).s, was = s.enemies.map(e => ({ ...e.pos })), now = run(s, secs(4)).s;
    now.enemies.forEach((e, k) => expect(Math.hypot(e.pos.x - was[k].x, e.pos.z - was[k].z)).toBeLessThan(0.3));
  });
  it('one alone comes straight at you', () => {
    const s = run(file('goblin', 1), secs(4)).s; expect(Math.abs(s.enemies[0].pos.x - s.player.pos.x)).toBeLessThan(0.1);
  });
  it('those that can\'t step aside stay put: the rest make room', () => {
    const at = { x: 0, z: 0 }, one = (id: number, x: number, still: boolean) => ({ id, pos: { x, z: 2 }, radius: 0.5, hold: 2, still }), a = fanOut(at, [one(1, 0, true), one(2, 0.1, false)]);
    expect(a.get(1)).toBeCloseTo(0); expect(a.get(2)!).toBeGreaterThan(0.7);
  });
  it('and it takes no longer to be set upon', () => {
    const r = file('goblin', 3); let s = r, t = 0; for (; t < secs(6) && s.enemies.filter(e => e.state === 'windup' || e.state === 'strike' || e.state === 'recover').length < 2; t++) s = run(s, 1).s;
    expect(t * TICK).toBeLessThan(3.5);
  });
});
