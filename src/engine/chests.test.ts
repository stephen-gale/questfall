import { describe, expect, it } from 'vitest';
import { chestSpots } from './chests';
import { chestNear, hereKind, newGame, step } from './sim';
import { CHEST, TICK } from './tuning';
import { ZONES, zone, zoneSeed, standable } from './world';
import type { GameEvent, Input, State } from './types';

const idle: Input = { move: { x: 0, z: 0 }, strike: false, ability: null };
const run = (s: State, ticks: number, input: Partial<Input> = {}) => {
  const all: GameEvent[] = [];
  for (let k = 0; k < ticks; k++) { const r = step(s, { ...idle, ...input }); s = r.state; all.push(...r.events); }
  return { s, events: all };
};

describe('treasure chests', () => {
  it('every wild zone has its spots, on open ground and well apart; the city none', () => {
    expect(chestSpots(zoneSeed(1, 'town'))).toEqual([]);
    for (const k of ZONES) {
      const seed = zoneSeed(1, k), spots = chestSpots(seed);
      expect(spots.length, k).toBeGreaterThanOrEqual(3);
      for (const p of spots) expect(standable(zone(seed), p), k).toBe(true);
      for (const a of spots) for (const b of spots) if (a !== b) expect(Math.hypot(a.x - b.x, a.z - b.z)).toBeGreaterThanOrEqual(CHEST.gap);
      expect(chestSpots(seed)).toBe(spots); // (the same every time)
    }
  });

  it('one appears at a spot, opens for a green or blue, then after its wait comes back somewhere else', () => {
    let s = newGame(1);
    const k = hereKind(s);
    s.chests = { [k]: { at: -1, last: -1, t: 0 } };
    // (Roll till one's there: CHEST.chance each wait.)
    for (let n = 0; n < 40 && s.chests![k]!.at < 0; n++) { s = run(s, 1).s; if (s.chests![k]!.at < 0) s.chests![k]!.t = 0; }
    const at = s.chests![k]!.at;
    expect(at).toBeGreaterThanOrEqual(0);
    const pos = chestSpots(s.worldSeed)[at];
    expect(chestNear(s)).toBeNull();
    // Run over it with a full bag: it opens, its item on the ground by it.
    s.player.pos = { x: pos.x + 1, z: pos.z };
    let r = run(s, 1, { bagRoom: 0 });
    let opened = r.events.find(e => e.type === 'chest');
    expect(opened).toBeTruthy();
    expect(r.events.some(e => e.type === 'pickup')).toBe(false);
    expect(r.s.loot.some(l => opened?.type === 'chest' && l.item.id === opened.item.id)).toBe(true);
    // With room: straight into the bag, as you reach it.
    s.chests![k]!.at = at;
    r = run(s, 1, { bagRoom: 10 });
    opened = r.events.find(e => e.type === 'chest');
    expect(opened?.type === 'chest' && ['green', 'blue'].includes(opened.item.rarity ?? 'green')).toBe(true);
    expect(r.events.some(e => e.type === 'pickup')).toBe(true);
    s = r.s;
    const c = s.chests![k]!;
    expect(c.at).toBe(-1); expect(c.last).toBe(at);
    expect(c.t).toBeGreaterThan(CHEST.cooldown * (1 - CHEST.jitter) - 1);
    // Its wait counts down; then (by chance, rolled again each wait) one at another spot.
    const t0 = c.t;
    s = run(s, 60).s;
    expect(s.chests![k]!.t).toBeCloseTo(t0 - 60 * TICK, 3);
    for (let n = 0; n < 40 && s.chests![k]!.at < 0; n++) { s.chests![k]!.t = 0; s = run(s, 1).s; }
    expect(s.chests![k]!.at).toBeGreaterThanOrEqual(0);
    expect(s.chests![k]!.at).not.toBe(at);
  });
});
