import { describe, expect, it } from 'vitest';
import { flipModeOf, flipWanted, held, nextTo, wayOf } from './flipPad';
import { EDGE, FLIP, FLIP_PAD, flipCover, flipSpots } from './layout';

const pad = (down: number[], axes: number[] = []) => ({ axes, buttons: Array.from({ length: 17 }, (_, i) => ({ pressed: down.includes(i), value: +down.includes(i) })) });

describe('FlipPad mode', () => {
  it('reads the buttons by the standard numbering, A and B the other way round if swapped', () => {
    expect([...held(pad([0, 5, 12]))].sort()).toEqual(['a', 'r1', 'up']);
    expect([...held(pad([0, 2]), true)].sort()).toEqual(['b', 'y']);
  });
  it('comes and goes with the controller unless it is set on or off', () => {
    expect([null, '1', '0', 'on', 'off'].map(flipModeOf)).toEqual(['auto', 'auto', 'auto', 'on', 'off']);
    expect((['auto', 'on', 'off'] as const).map(m => [flipWanted(m, false), flipWanted(m, true)])).toEqual([[false, true], [true, true], [false, false]]);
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
  it('the moves lie as on the pad: X over B, Y left of A, R1 and R2 in the corners above, all on the screen and none over another', () => {
    for (const w of [340, 360, 393, 412, 480]) {
      const f = flipSpots(w), F = FLIP_PAD, r = (size: number) => (size / 2 + EDGE.rim) * f.k, [b, x, y, r1] = f.slots, r2 = f.pops[0];
      expect(x.x).toBe(b.x); expect(x.y).toBeGreaterThan(b.y); expect(y.x).toBeLessThan(b.x); expect(f.big.x).toBeGreaterThan(b.x); expect(f.big.y).toBeCloseTo(y.y);
      expect(r1.y).toBeGreaterThan(f.big.y); expect(r2.y).toBeGreaterThan(y.y); expect(r1.x).toBeGreaterThan(x.x); expect(r2.x).toBeLessThan(x.x);
      const gap = (p: { x: number; y: number }, q: { x: number; y: number }, big = false) => (Math.hypot(p.x - q.x, p.y - q.y) / f.k) - (F.slot + (big ? F.big : F.slot)) / 2;
      for (const g of [gap(x, y), gap(b, y), gap(x, f.big, true), gap(b, f.big, true), gap(r1, x), gap(r1, f.big, true), gap(r2, x), gap(r2, y)]) expect(g).toBeCloseTo(7, 0); // (one gap all round)
      const all = [{ ...f.big, r: r(F.big) }, ...f.slots.map(p => ({ ...p, r: r(F.slot) })), ...f.pops.map(p => ({ ...p, r: r(F.pop) })), ...[f.hearth, f.bagbtn, f.pause].map(p => ({ ...p, r: F.round / 2 + EDGE.rim }))];
      all.forEach((p, i) => {
        expect(p.x - p.r).toBeGreaterThanOrEqual(EDGE.pad - 0.01); expect(p.x + p.r).toBeLessThanOrEqual(w - EDGE.pad + 0.01); expect(p.y - p.r).toBeGreaterThanOrEqual(EDGE.floor - 0.01);
        for (const q of all.slice(i + 1)) expect(Math.hypot(p.x - q.x, p.y - q.y), `${w}: ${i}`).toBeGreaterThanOrEqual(p.r + q.r - 0.01);
      });
    }
  });
});
