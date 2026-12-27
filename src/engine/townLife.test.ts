// Every town's people have something to do, and room to do it (townLife.ts).
import { describe, expect, it } from 'vitest';
import { hasQuests } from './maps';
import { CITIES, seedFor, withCity, type Faction } from './sides';
import { placesOf, wayTo } from './townLife';
import { FIRE, type Town } from './town';
import { zone, zoneSeed, ZONES } from './world';

const SIDES: Faction[] = ['alliance', 'horde'], off = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);
function lives(t: Town, name: string) {
  const at = (job: string) => t.folk.filter(f => f.job === job);
  for (const job of ['smith', 'chop', 'sweep', 'sit', 'stall', 'guard']) expect(at(job).length, `${name}: ${job}`).toBeGreaterThan(0);
  expect(t.folk.filter(f => f.walk && !f.job).length, `${name}: about the town`).toBeGreaterThan(1);
  // (Nobody new stands in a wall, on you as you land, or before the board.)
  for (const f of t.folk) if (f.job && f.job !== 'sit' && !f.walk && !(f.job === 'guard' && t.wide < 60)) { expect(off(f.at, t.flight.land), `${name}: ${f.job}`).toBeGreaterThan(1.9); if (t.board) expect(off(f.at, t.board), `${name}: ${f.job}`).toBeGreaterThan(1.9); }
  // (What they work at stands clear of the fires, as everything does.)
  for (const p of t.pieces) if (p.kind.startsWith('lm_tl_')) for (const q of t.pieces) if (FIRE.test(q.kind)) expect(off(p, q), `${name}: ${p.kind}`).toBeGreaterThan(q.r + 1.9);
  // (And there's a way on foot between the places they go, never through anything.)
  const P = placesOf(t); expect(P.length, name).toBeGreaterThan(3);
  P.slice(0, 8).forEach((p, i) => {
    const to = P[(i * 5 + 3) % P.length].at, way = wayTo(t, p.at, to); expect(way, `${name}: ${i}`).toBeTruthy(); let a = p.at;
    for (const b of way!) { const n = Math.ceil(off(a, b) * 2); for (let k = 1; k <= n; k++) { const at = { x: a.x + (b.x - a.x) * k / n, z: a.z + (b.z - a.z) * k / n }, hit = t.pieces.find(q => q.r > 0 && off(at, q) < q.r + 0.25); if (hit) expect.fail(`${name}: ${i} through ${hit.kind}`); } a = b; }
  });
}
describe("a town's people", () => {
  it.each(SIDES.flatMap(side => CITIES[side].map(c => [side, c] as const)))("in the %s's %s, a crowd of them", (side, c) => { const t = zone(zoneSeed(withCity(seedFor(7, side), c), 'town')).town!; lives(t, c); expect(t.folk.length, c).toBeGreaterThan(44); expect(t.folk.length, c).toBeLessThan(70); });
  it.each(SIDES)("in the %s's settlements", side => { ZONES.filter((k, i) => hasQuests(k) && i % 10 === (side === 'horde' ? 1 : 6)).forEach(k => lives(zone(zoneSeed(seedFor(7, side), k)).town!, k)); });
});
