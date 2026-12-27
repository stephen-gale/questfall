import { describe, expect, it } from 'vitest';
import { CHANGE_LOG, dayName } from './changeLog';

describe('the change log', () => {
  it('goes back to the first day, newest first, no day twice', () => {
    const days = CHANGE_LOG.map(d => d.day);
    expect(days).toEqual([...new Set(days)].sort().reverse());
    expect(days.at(-1)).toBe('2026-12-04');
    for (const d of days) expect(new Date(`${d}T12:00:00Z`).toISOString().slice(0, 10)).toBe(d);
    expect(dayName('2026-12-04')).toBe('4 December 2026');
  });
  it('keeps each day a short overview', () => {
    for (const { day, lines } of CHANGE_LOG) {
      expect(lines.length, day).toBeGreaterThan(0);
      expect(lines.length, day).toBeLessThanOrEqual(8);
      for (const l of lines) { expect(l.length, l).toBeLessThanOrEqual(90); expect(l, l).not.toMatch(/\.$|—|\brifts?\b/i); }
    }
  });
});
