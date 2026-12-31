import { describe, expect, it } from 'vitest';
import { Controls, swipeOf } from './input';

describe('a swipe across in a fight', () => {
  it('goes to the next target rightwards, the previous leftwards', () => { expect(swipeOf(60, 10, 150)).toBe(1); expect(swipeOf(-60, -20, 150)).toBe(-1); });
  it('is no tap, no stroke up or down, and no slow drag', () => { for (const [x, y, ms] of [[12, 0, 90], [40, 60, 150], [90, 0, 900]]) expect(swipeOf(x, y, ms)).toBe(null); });
});

describe('a pinch', () => {
  /** The controls on a page of nothing, and fingers to put on it. */
  const page = () => {
    const el = () => { const on: Record<string, ((e: unknown) => void)[]> = {}; return { on, style: {}, classList: { add() {}, remove() {}, contains: () => false }, addEventListener(k: string, f: (e: unknown) => void) { (on[k] ??= []).push(f); } }; };
    const win = el(), zone = el(), was = { w: globalThis.window, d: globalThis.document }; Object.assign(globalThis, { window: win, document: el() });
    const c = new Controls(zone as never, el() as never, el() as never, { big: el() as never }), said: (number | string)[] = []; Object.assign(globalThis, { window: was.w, document: was.d });
    c.lookAbove = () => -1; c.enemyAt = () => 7; c.fighting = () => true; c.onPinch = t => said.push(Math.round(t * 100) / 100); c.onPinchEnd = () => said.push('end');
    const go = (on: typeof win.on, k: string) => (id: number, x: number, t = 0) => on[k].forEach(f => f({ type: k, pointerId: id, clientX: x, clientY: 100, timeStamp: t }));
    return { c, said, down: go(zone.on, 'pointerdown'), move: go(win.on, 'pointermove'), up: go(win.on, 'pointerup') };
  };
  it('goes by how far the fingers part, and neither taps, swipes nor moves you', () => {
    for (const big of [true, false]) {
      const { c, said, down, move, up } = page(); c.bigOnly = big;
      down(1, 100); down(2, 200, 30); move(2, 204, 40); expect(said).toEqual([]); move(2, 220, 50); move(2, 340, 80); up(2, 340, 90); up(1, 100, 95);
      expect(said).toEqual([1, 2, 'end']); expect(c.read()).toMatchObject({ move: { x: 0, z: 0 }, target: null }); expect(c.read().cycle).toBeUndefined();
      down(3, 100, 500); up(3, 100, 550); expect(c.read().target).toBe(7); // (and a finger alone taps as ever)
    }
  });
  it('is begun again by one finger lifted and put back, and not by a second finger while the first is moving you', () => {
    const { c, said, down, move, up } = page();
    down(1, 100); down(2, 200, 30); up(2, 200, 60); down(3, 200, 90); move(3, 215, 100); expect(said).toEqual([1]); up(3, 215); up(1, 100); said.length = 0;
    down(4, 100, 1000); c.fighting = () => false; move(4, 150, 1020); down(5, 300, 1400); move(5, 360, 1420); expect(said).toEqual([]); expect(c.read().move.x).toBe(1);
  });
});
