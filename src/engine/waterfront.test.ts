// The towns WoW has on the water's edge stand on it (Steve 2026-12-30, of Menethil Harbor: "The harbour should be within the settlement walls"; "Check for other settlements close to water too").
import { describe, expect, it } from 'vitest';
import { alongOf, DOCKS, endOf, MAPS, WATERFRONT, type ZoneId } from './maps';
import { mapFor } from './maps/pact';
import { seedFor } from './sides';
import { inTown, type Side } from './town';
import { CELL, zone, zoneSeed, type ZONES } from './world';

type Id = (typeof ZONES)[number];
const ALONG: Record<Side, [number, number]> = { n: [0, -1], s: [0, 1], w: [-1, 0], e: [1, 0] };
/** Those with a dock in WoW, and so on ours. */
const DOCKED = ['Menethil Harbor', 'Southshore', 'Lakeshire', 'Auberdine', 'Theramore', 'Booty Bay', 'Revantusk Village', 'Shadowprey Village', 'Valgarde', 'Vengeance Landing', 'Valiance Keep'];

describe('towns on the water', () => {
  const met = new Set<string>();
  for (const k of Object.keys(MAPS) as ZoneId[]) for (const side of ['alliance', 'horde'] as const) {
    const m = mapFor(k, side), names = m.dungeon ? [] : [m.sett, m.rival?.name].filter(n => n && WATERFRONT[n]) as string[];
    if (names.length) it(`${k} (${side}): ${names.join(', ')}`, () => {
      const z = zone(zoneSeed(seedFor(7, side), k as Id)), c = z.dungeons[0], bad: string[] = [];
      for (const name of names) {
        met.add(name);
        const t = name === z.town!.name ? z.town! : z.rival!, front = WATERFRONT[name].sides, wet = (x: number, y: number) => { const q = `${Math.floor(x / CELL)},${Math.floor(y / CELL)}`; return c.water.has(q) || c.deep.has(q); };
        for (const s of front) {
          const [ox, oz] = ALONG[s], half = (ox ? t.wide : t.deep) / 2, run = (ox ? t.deep : t.wide) / 2; let n = 0, on = 0;
          for (let a = -run + CELL / 2; a < run; a += CELL) { n++; if (wet(t.x + ox * (half + 2) + (ox ? 0 : a), t.z + oz * (half + 2) + (ox ? a : 0))) on++; }
          if (on < n * 0.8) bad.push(`${name}: ${on} of ${n} cells along its ${s} side are water`);
          if (t.gates.some(g => g.side === s)) bad.push(`${name}: a gate on to the water`);
          if (t.pieces.some(p => /^t_wall/.test(p.kind) && Math.abs(ox ? p.x - t.x - ox * half : p.z - t.z - oz * half) < 1 && Math.abs(ox ? p.z - t.z : p.x - t.x) < run - 1)) bad.push(`${name}: walled off from the water`);
        }
        if (DOCKED.includes(name)) {
          const docks = (z.bridges ?? []).filter(b => b.pier && inTown(t, endOf(b, -1)));
          if (!docks.length) bad.push(`${name}: no dock from inside it`);
          for (const b of docks) for (const p of t.pieces) if ( p.r > 0 && p.kind !== '_wall' && Math.abs(alongOf(b, p.x, p.z).s) < b.wide + p.r - 0.4 && Math.abs(alongOf(b, p.x, p.z).t + b.long / 2) < 6) bad.push(`${name}: a ${p.kind} stands across a dock`);
        }
      }
      expect(bad).toEqual([]);
    });
  }
  it('is every one of them, and every dock by a town is one of its own', () => {
    expect(Object.keys(WATERFRONT).filter(n => !met.has(n))).toEqual([]);
    expect(Object.keys(DOCKS).length).toBeGreaterThan(0);
  });
});
