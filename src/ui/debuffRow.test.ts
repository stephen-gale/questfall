import { describe, expect, it } from 'vitest';
import { expiring } from './debuffRow';

describe('a debuff about to end', () => {
  it('says so in time to lay it again, whether it lasts 3 s or 20', () => {
    expect(expiring({ left: 1.3, whole: 3 })).toBe(false); expect(expiring({ left: 1.1, whole: 3 })).toBe(true); // Rend
    expect(expiring({ left: 4.1, whole: 20 })).toBe(false); expect(expiring({ left: 3.9, whole: 20 })).toBe(true); // Sunder Armor
    expect(expiring({ left: 0.9, whole: 2 })).toBe(true);
    expect(expiring({ left: 0, whole: 3 })).toBe(false);
  });
});
