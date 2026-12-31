import { describe, expect, it } from 'vitest';
import { swipeOf } from './input';

describe('a swipe across in a fight', () => {
  it('goes to the next target rightwards, the previous leftwards', () => { expect(swipeOf(60, 10, 150)).toBe(1); expect(swipeOf(-60, -20, 150)).toBe(-1); });
  it('is no tap, no stroke up or down, and no slow drag', () => { for (const [x, y, ms] of [[12, 0, 90], [40, 60, 150], [90, 0, 900]]) expect(swipeOf(x, y, ms)).toBe(null); });
});
