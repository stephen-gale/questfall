import { describe, expect, it } from 'vitest';
import { ENDING, endingAt } from './debuffRow';

describe("a debuff's last moments", () => {
  it('start their own length before it ends, and are over as it does', () => {
    expect(endingAt(ENDING + 0.01)).toBeNull();
    expect(endingAt(ENDING / 2)).toBeCloseTo(ENDING * 500);
    expect(endingAt(0)).toBe(ENDING * 1000);
  });
});
