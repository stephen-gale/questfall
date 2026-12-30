// No invisible walls (Steve, 2026-12-25): whatever stops you in a zone or a dungeon has something standing there to be seen. The full check,
// from the models themselves and in the cities too, is scripts/playtest/walls.ts; this one is quick, by what each cell is set out with.
import { describe, expect, it } from 'vitest';
import { dressOf } from './dungeons';
import { GIRTH } from './girth';
import { seedFor, type Faction } from './sides';
import { CELL, ZONES, cellProps, zone, zoneSeed, type Prop } from './world';

const SIDES = [[1, 0], [-1, 0], [0, 1], [0, -1]] as const, reach = (p: Prop) => (GIRTH[p.kind.split('~')[0]] ?? 0) * p.scale;
/** The places along a zone's solid ground where nothing's near enough to be what stops you. */
function bare(side: Faction, k: (typeof ZONES)[number]): string[] {
  const seed = zoneSeed(seedFor(7, side), k), dg = zone(seed).dungeons[0], D = dg.dungeon ? dressOf(k) : undefined, out: string[] = [];
  if (dg.dungeon && D?.build !== 'blocks') return out; // (built halls wall every edge, and rock is heaped along it)
  const walked = (i: number, j: number) => dg.open.has(`${i},${j}`) || !!dg.woods?.has(`${i},${j}`);
  for (const c of new Set([...dg.open, ...(dg.woods ?? [])])) {
    const [cx, cz] = c.split(',').map(Number);
    for (const [i, j] of SIDES) {
      const n = `${cx + i},${cz + j}`; if (walked(cx + i, cz + j) || dg.lava.has(n) || dg.built.has(n)) continue;
      const x = (cx + 0.5 + i / 2) * CELL, z = (cz + 0.5 + j / 2) * CELL;
      if (D) { // (a wall along that side, or a block of masonry in the cell past it)
        if (!cellProps(seed, cx, cz).some(p => /_(wall|low)/.test(p.kind) && Math.hypot(p.x - x, p.z - z) < 0.1) && !cellProps(seed, cx + i, cz + j).some(p => /_block/.test(p.kind) && !p.kind.startsWith('_'))) out.push(`${x},${z}`);
        continue;
      }
      const by = [-1, 0, 1].flatMap(a => [-1, 0, 1].flatMap(b => cellProps(seed, cx + i + a, cz + j + b)));
      for (const t of [-1.5, -0.5, 0.5, 1.5]) if (!by.some(p => Math.hypot(p.x - x - (j ? t : 0), p.z - z - (i ? t : 0)) < reach(p) + 1)) out.push(`${x + (j ? t : 0)},${z + (i ? t : 0)}`);
    }
  }
  return out;
}

describe('no invisible walls', () => {
  for (const side of ['alliance', 'horde'] as const) it(`every solid edge shows what stops you (${side})`, () => {
    const bad = Object.fromEntries(ZONES.flatMap(k => { const l = bare(side, k); return l.length ? [[k, l.slice(0, 5)]] : []; }));
    expect(bad).toEqual({});
  }, 120_000);
});
