import { describe, expect, it } from 'vitest';
import { HINTS, hintDue, runOn, type HintId, type Now } from './hints';

const now = (n: Partial<Now>): Now => ({ town: false, ghost: false, moving: false, fighting: false, bigReady: false, offers: false, handIn: false, arrow: false, skill: false, gear: false, first: false, map: false, away: false, fresh: false, unmoved: false, ...n });
const moved = new Set<HintId>(['move']);

describe('new players\' hints', () => {
  it('leads a new character from the board to handing in, and to their trainer in the city', () => {
    expect(hintDue(now({ offers: true }), moved)).toBe('board'); expect(hintDue(now({ town: true }), new Set<HintId>([...moved, 'board', 'handIn', 'home', 'train']))).toBe(null);
    const landed = moved;
    expect(hintDue(now({ offers: true }), landed)).toBe('board');
    expect(hintDue(now({ arrow: true }), landed)).toBe('arrow');
    expect(hintDue(now({ arrow: true, fighting: true, bigReady: true }), landed)).toBe('big');
    expect(hintDue(now({ handIn: true, offers: true, arrow: true }), landed)).toBe('handIn');
    expect(hintDue(now({ offers: true, skill: true }), new Set<HintId>([...landed, 'board', 'handIn']))).toBe('home');
    expect(hintDue(now({ town: true, skill: true }), landed)).toBe('train');
    expect(hintDue(now({ ghost: true, arrow: true }), moved)).toBe('body');
  });
  it('points out better gear in the bag once, never in a fight', () => {
    expect(hintDue(now({ town: true, gear: true }), moved)).toBe('gear');
    expect(hintDue(now({ fighting: true, gear: true }), moved)).toBe(null);
    expect(hintDue(now({ town: true, gear: true }), new Set<HintId>(['move', 'gear']))).toBe(null);
  });
  it('sends every new character to the board first, whatever was done before, but not in a fight', () => {
    for (const done of [new Set<HintId>(), new Set(HINTS)]) expect(hintDue(now({ first: true, offers: true }), done)).toBe('board');
    expect(hintDue(now({ first: true, offers: true, fighting: true }), moved)).toBe(null);
    expect(hintDue(now({ map: true, arrow: true }), new Set(HINTS))).toBe('map'); // (then to the map)
    for (const done of [new Set(['move'] as HintId[]), new Set(HINTS)]) { // (then, with one done, to the Hearthstone, and the board)
      expect(hintDue(now({ fresh: true, handIn: true, away: true, arrow: true, gear: true }), done)).toBe('back');
      expect(hintDue(now({ fresh: true, handIn: true, arrow: true, gear: true }), done)).toBe('handIn');
    }
    expect(hintDue(now({ handIn: true, away: true }), moved)).toBe('back'); expect(hintDue(now({ handIn: true, away: true }), new Set(HINTS))).toBe(null);
  });
  it('shows every new character how to move before anything else, unless they are running already', () => {
    for (const done of [new Set<HintId>(), new Set(HINTS)]) for (const moving of [true, false]) expect(hintDue(now({ unmoved: true, first: true, offers: true, moving }), done)).toBe(moving ? null : 'move');
    expect(hintDue(now({ town: true, offers: true, unmoved: true }), new Set())).toBe('move');
  });
  it('keeps quiet in a fight while the big button cools', () => expect(hintDue(now({ fighting: true, arrow: true }), moved)).toBe(null));
  it('says nothing once everything is done', () => {
    const all = new Set(HINTS);
    for (const n of [{ town: true, offers: true }, { town: true }, { handIn: true }, { handIn: true, away: true }, { ghost: true }, { fighting: true, bigReady: true }, { arrow: true }]) expect(hintDue(now(n), all)).toBe(null);
  });

  it('times a run one way: a wavering thumb carries on, a turn starts it afresh, a stop ends it', () => {
    const dt = 1 / 60, sway = Math.PI / 6, go = (angle: number, ticks: number, run: ReturnType<typeof runOn> = null) => {
      for (let i = 0; i < ticks; i++) run = runOn(run, { x: Math.sin(angle), z: Math.cos(angle) }, dt, sway);
      return run;
    };
    const on = go(0, 300);
    expect(on!.time).toBeCloseTo(5); expect(go(0.3, 60, on)!.time).toBeCloseTo(6);
    expect(go(1.5, 60, on)!.time).toBeCloseTo(1); expect(runOn(on, { x: 0, z: 0 }, dt, sway)).toBe(null);
    expect(runOn(on, { x: 0, z: 1 }, 0, sway)!.time).toBe(on!.time);
  });
});
