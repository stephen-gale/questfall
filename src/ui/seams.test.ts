// No hard line between two floors (Steve, 2026-12-28: "The harsh line between one texture of floor and the other looks unrealistic. Blend them in, make a
// rule to never have harsh lines like this"): wherever one meets another, one runs out over the other, unless a kerb is built between them.
import { describe, expect, it, vi } from 'vitest';
import { outOfCapital, wardOf, layCapital } from '../engine/capitals';
import { dressOf, dungeonFloor, floorSeams } from '../engine/dungeons';
import { ZONES, zone, zoneSeed } from '../engine/world';

const any: unknown = new Proxy(() => {}, { get: (_t, k) => k === Symbol.toPrimitive ? () => 0 : any, apply: () => any, set: () => true });
vi.stubGlobal('document', { createElement: () => any });
const { CAPITAL_LOOKS, capitalFloor } = await import('./capitalLook');

describe('no hard line between floors', () => {
  it('dungeons and raids', () => {
    const bad: string[] = [];
    for (const k of ZONES) {
      if (!dressOf(k)) continue;
      const D = dressOf(k)!, z = zone(zoneSeed(7, k)), dg = z.dungeons[0], known = new Map<string, { floor?: string; kerb: boolean }>();
      const lies = (c: string) => { let f = known.get(c); if (!f) { const [x, y] = c.split(',').map(Number), all = dungeonFloor(z, dg, D, x, y).map(p => p.kind); known.set(c, f = { floor: all.find(n => /^dg_[a-z]+_floor/.test(n)), kerb: all.some(n => n.endsWith('_kerb')) }); } return f; };
      const wet = (c: string) => dg.water.has(c) || dg.lava.has(c) || !!dg.deck?.has(c);
      // (A pattern is one room's: its second and third floors, of the same make. A carpet's edge is its own.)
      const make = (f?: string) => f?.replace(/_floor[23]?/, '_floor');
      for (const c of dg.open) for (const [i, j] of [[1, 0], [0, 1]]) {
        const [x, y] = c.split(',').map(Number), n = `${x + i},${y + j}`; if (!dg.open.has(n) || wet(c) || wet(n)) continue;
        const a = lies(c), b = lies(n); if (make(a.floor) === make(b.floor) || a.kerb || b.kerb || /floor3/.test(`${a.floor}${b.floor}`)) continue;
        if (!floorSeams(z, x, y).some(s => s.dx === i && s.dz === j) && !floorSeams(z, x + i, y + j).some(s => s.dx === -i && s.dz === -j)) bad.push(`${k} ${c} ${a.floor} | ${b.floor}`);
      }
    }
    expect(bad).toEqual([]);
  }, 60_000);

  it("a city's districts", () => {
    for (const c of Object.keys(CAPITAL_LOOKS) as (keyof typeof CAPITAL_LOOKS)[]) {
      if (!CAPITAL_LOOKS[c].wards) continue;
      const t = layCapital(c), seams = new Set<string>(), key = (x: number, z: number) => `${Math.round(x)},${Math.round(z)}`; let met = 0;
      for (const m of capitalFloor(c, t)) { const on = m.geometry.getAttribute('seam'), p = m.geometry.getAttribute('position'); if (on) for (let i = 0; i < p.count; i++) if (on.getX(i) > 0.6) seams.add(key(p.getX(i) - t.x, p.getZ(i) - t.z)); }
      for (let x = -t.wide / 2; x < t.wide / 2; x++) for (let z = -t.deep / 2; z < t.deep / 2; z++) for (const [i, j] of [[1, 0], [0, 1]]) {
        if (outOfCapital(c, x, z) > -1 || outOfCapital(c, x + i, z + j) > -1 || wardOf(c, x, z) === wardOf(c, x + i, z + j)) continue;
        met++; expect([-1, 0, 1].some(a => [-1, 0, 1].some(b => seams.has(key(x + a, z + b)))), `${c} ${x},${z}`).toBe(true);
      }
      expect(met, c).toBeGreaterThan(20);
    }
  });
});
