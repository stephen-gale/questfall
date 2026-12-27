import { describe, expect, it } from 'vitest';
import { stands } from './stands';

describe("the zone map's pictures", () => {
  const camps = [[0, 0], [5, 0], [0, 6], [60, 0], [64, 3], [200, 200]].map(([x, z]) => ({ x, z }));
  it('gathers camps close together into one, where one of them is', () => {
    const at = stands(camps, 20);
    expect(at).toHaveLength(3);
    for (const p of at) expect(camps).toContainEqual(p);
  });
  it('leaves none without a picture near it, and no two on top of each other', () => {
    const at = stands(camps, 20);
    for (const c of camps) expect(Math.min(...at.map(p => Math.hypot(p.x - c.x, p.z - c.z)))).toBeLessThan(20);
    at.forEach((a, i) => at.slice(i + 1).forEach(b => expect(Math.hypot(a.x - b.x, a.z - b.z)).toBeGreaterThanOrEqual(20)));
  });
});
