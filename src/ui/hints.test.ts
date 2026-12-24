import { describe, expect, it } from 'vitest';
import { HINTS, hintDue, type HintId, type Now } from './hints';

const now = (n: Partial<Now>): Now => ({ town: false, ghost: false, stick: true, fighting: false, bigReady: false, offers: false, quests: false, handIn: false, arrow: false, skill: false, gear: false, ...n });
const moved = new Set<HintId>(['move']);

describe('new players\' hints', () => {
  it('leads a new character from the board to handing in', () => {
    expect(hintDue(now({ town: true, offers: true }), moved)).toBe('board');
    expect(hintDue(now({ town: true, quests: true }), moved)).toBe('fly');
    expect(hintDue(now({ quests: true, arrow: true }), moved)).toBe('arrow');
    expect(hintDue(now({ quests: true, arrow: true, fighting: true, bigReady: true }), moved)).toBe('big');
    expect(hintDue(now({ handIn: true, arrow: true }), moved)).toBe('home');
    expect(hintDue(now({ town: true, handIn: true, skill: true }), moved)).toBe('train');
    expect(hintDue(now({ town: true, handIn: true }), moved)).toBe('handIn');
    expect(hintDue(now({ ghost: true, arrow: true }), moved)).toBe('body');
  });
  it('points out better gear in the bag once, never in a fight', () => {
    expect(hintDue(now({ town: true, quests: true, gear: true }), moved)).toBe('gear');
    expect(hintDue(now({ fighting: true, gear: true }), moved)).toBe(null);
    expect(hintDue(now({ town: true, quests: true, gear: true }), new Set<HintId>(['move', 'gear']))).toBe('fly');
  });
  it('waits for the ghost stick, and says how to move where there is none', () => {
    expect(hintDue(now({ town: true, offers: true }), new Set())).toBe(null);
    expect(hintDue(now({ town: true, offers: true, stick: false }), new Set())).toBe('move');
  });
  it('keeps quiet in a fight while the big button cools', () => expect(hintDue(now({ fighting: true, arrow: true }), moved)).toBe(null));
  it('says nothing once everything is done', () => {
    const all = new Set(HINTS);
    for (const n of [{ town: true, offers: true }, { town: true, quests: true }, { handIn: true }, { ghost: true }, { fighting: true, bigReady: true }, { arrow: true }, { stick: false }]) expect(hintDue(now(n), all)).toBe(null);
  });
});
