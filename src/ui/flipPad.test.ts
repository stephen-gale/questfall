import { describe, expect, it } from 'vitest';
import { held, nextTo, wayOf } from './flipPad';
import { EDGE, FLIP, FLIP_ROW, flipCover, flipRow } from './layout';

const pad = (down: number[], axes: number[] = []) => ({ axes, buttons: Array.from({ length: 17 }, (_, i) => ({ pressed: down.includes(i), value: +down.includes(i) })) });

describe('FlipPad mode', () => {
  it('reads the buttons by the standard numbering, A and B the other way round if swapped', () => {
    expect([...held(pad([0, 5, 12]))].sort()).toEqual(['a', 'r1', 'up']);
    expect([...held(pad([0, 2]), true)].sort()).toEqual(['b', 'y']);
  });
  it('runs eight ways at one speed, from a D-pad that comes as buttons or as a stick', () => {
    const way = wayOf(held(pad([12, 15])))!;
    expect(Math.hypot(way.x, way.z)).toBeCloseTo(1); expect(way.x).toBeGreaterThan(0); expect(way.z).toBeLessThan(0);
    expect(wayOf(held(pad([], [-1, 0])))).toEqual({ x: -1, z: 0 });
    expect(wayOf(held(pad([14, 15])))).toBeNull();
  });
  it('the menu frame goes to the nearest button that way, sideways only along its row', () => {
    const b = (x: number, y: number) => ({ left: x, top: y, right: x + 50, bottom: y + 40 });
    expect(nextTo(b(0, 0), [b(200, 50), b(0, 100)], 'down')).toBe(1);
    expect(nextTo(b(0, 0), [b(60, 0), b(120, 0), b(60, 90)], 'right')).toBe(0);
    expect(nextTo(b(0, 0), [b(60, 90)], 'right')).toBe(-1);
  });
  it('hides at most half the screen, and nothing with the phone on its side', () => {
    expect(flipCover(393, 851, FLIP.cover)).toBe(338);
    expect(flipCover(393, 500, FLIP.max)).toBe(250);
    expect(flipCover(851, 393, FLIP.cover)).toBe(0);
  });
  it('the row over it is on the screen and nothing in it overlaps, on narrow phones too', () => {
    for (const w of [340, 360, 393, 412, 480]) {
      const f = flipRow(w), r = (size: number) => (size / 2 + EDGE.rim) * f.k;
      const all = [{ ...f.hearth, r: r(FLIP_ROW.round) }, { ...f.big, r: r(FLIP_ROW.big) }, ...f.slots.map(p => ({ ...p, r: r(FLIP_ROW.slot) }))];
      expect(all[0].x - all[0].r).toBeGreaterThanOrEqual(EDGE.pad - 0.01); expect(all.at(-1)!.x + all.at(-1)!.r).toBeLessThanOrEqual(w - EDGE.pad + 0.01);
      for (let i = 1; i < all.length; i++) expect(all[i].x - all[i - 1].x, `${w}: ${i}`).toBeGreaterThanOrEqual(all[i].r + all[i - 1].r);
      const up = [f.hearth, f.bagbtn, f.pause]; // (the bag over the Hearthstone, and pause over that)
      for (let i = 1; i < up.length; i++) { expect(up[i].x).toBe(f.hearth.x); expect(up[i].y - up[i - 1].y).toBeGreaterThanOrEqual(2 * r(FLIP_ROW.round)); }
    }
  });
});
