// Every bridge (maps/bridges.ts): there on both sides' maps, over water, a road at either end and through to the zone's landing, its deck clear to walk and its rails solid. (Steve, 2026-12-28: "this should be a bridge not just land".)
import { describe, expect, it } from 'vitest';
import { alongOf, AT_ANCHOR, berthOf, BRIDGES, DOCKS, endOf, OVERHEAD, SHIPS, spansOf } from './maps/bridges';
import { mapOf, type ZoneId } from './maps';
import { seedFor } from './sides';
import { inTown } from './town';
import { CELL, collide, obstaclesNear, zone, zoneSeed, type ZONES } from './world';

const MODELS = new Set(Object.keys(import.meta.glob(['../../public/models/props/lm_bridge_*.glb', '../../public/models/props/lm_ship_*.glb'])).map(f => f.split('/').pop()!.replace('.glb', '')));
type Id = (typeof ZONES)[number];
const cell = (p: { x: number; z: number }) => `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`;

describe('bridges', () => {
  for (const k of new Set([...Object.keys(BRIDGES), ...Object.keys(DOCKS)])) for (const side of ['alliance', 'horde'] as const) it(`${k} (${side})`, () => {
    const seed = zoneSeed(seedFor(7, side), k as Id), z = zone(seed), plans = spansOf(k as ZoneId), dg = z.dungeons[0], bridges = z.bridges ?? [], bad: string[] = [];
    expect(bridges.length).toBe(plans.length);
    const walked = new Set<string>(), queue = [cell(endOf(bridges[0], -1, 2))];
    for (let c = queue.pop(); c; c = queue.pop()) { if (walked.has(c) || !dg.open.has(c)) continue; walked.add(c); const [x, y] = c.split(',').map(Number); queue.push(`${x + 1},${y}`, `${x - 1},${y}`, `${x},${y + 1}`, `${x},${y - 1}`); }
    bridges.forEach((b, i) => {
      for (const m of [b.model, ...(OVERHEAD.has(b.kind) ? [`${b.model}_top`] : [])]) if (!MODELS.has(m)) bad.push(`${i}: no model ${m}`);
      if (!dg.deck?.has(cell(b))) bad.push(`${i}: no deck in its middle`);
      for (const e of b.pier ? [-1] as const : [-1, 1] as const) {
        if (!walked.has(cell(endOf(b, e, 2)))) bad.push(`${i}: its end ${e} can't be reached`);
        const p = endOf(b, e, 2); if (dg.road?.size && !(b.pier && [z.town!, ...(z.rival ? [z.rival] : [])].some(q => inTown(q, p, 18))) && ![-CELL, 0, CELL].some(x => [-CELL, 0, CELL].some(y => { const c = cell({ x: p.x + x, z: p.z + y }); return dg.road?.has(c) && !dg.deck?.has(c); }))) bad.push(`${i}: no road at its end ${e}`);
      }
      for (let t = -b.long / 2 - 2; t <= b.long / 2 + (b.pier ? -1.5 : 2); t += 0.5) { // (down the middle nothing pushes you; at the sides the rails do)
        const at = (s: number) => ({ x: b.x + b.dx * t + b.dz * s, z: b.z + b.dz * t - b.dx * s }), p = at(0), v = { ...p }, near = obstaclesNear(seed, p.x, p.z).filter(o => o.r);
        const stops = (q: typeof p) => near.some(o => Math.hypot(o.x - q.x, o.z - q.z) < o.r + 0.45);
        collide(seed, v, 0.45); if (Math.hypot(v.x - p.x, v.z - p.z) > 0.01 || stops(p)) bad.push(`${i}: pushed aside at ${t}`);
        if (Math.abs(t) < b.long / 2) for (const s of [-1, 1]) if (!stops(at(s * (b.wide - 0.2)))) bad.push(`${i}: no rail at ${t}`);
      }
      if (b.pier) { // (its far end is out over water, with no walking off it, and its ship lies in water of its own)
        const far = endOf(b, 1, 5); if (dg.open.has(cell(far)) && !dg.water?.has(cell(far))) bad.push(`${i}: dry land off its end`);
        if (!obstaclesNear(seed, endOf(b, 1).x, endOf(b, 1).z).some(o => o.r && Math.abs(alongOf(b, o.x, o.z).t - b.long / 2) < 1)) bad.push(`${i}: no rail at its end`);
        if (b.ship) {
          const { t, s, long, beam } = berthOf(b); if (!MODELS.has(`lm_ship_${b.ship}`)) bad.push(`${i}: no model of its ship`);
          for (const u of [-1, 0, 1]) for (const v of [0, 1]) { const q = t + u * long / 2, w = s + Math.sign(s) * v * beam / 2; if (dg.open.has(cell({ x: b.x + b.dx * q + b.dz * w, z: b.z + b.dz * q - b.dx * w }))) bad.push(`${i}: its ship's aground at ${u},${v}`); }
          for (const [j, o] of bridges.entries()) if (j !== i && Math.hypot(o.x - (b.x + b.dx * t + b.dz * s), o.z - (b.z + b.dz * t - b.dx * s)) < 9) bad.push(`${i}: its ship lies on ${j}`);
        }
      }
      for (const c of z.camps ?? []) { const { t, s } = alongOf(b, c.x, c.z); if (Math.abs(t) < b.long / 2 + 4 && Math.abs(s) < b.wide + 4) bad.push(`${i}: a camp on it`); }
    });
    expect(bad).toEqual([]);
  });
  it('every ship at anchor floats, in deep water', () => {
    for (const [k, ships] of Object.entries(AT_ANCHOR)) { const m = mapOf(k as ZoneId)!; const dg = zone(zoneSeed(seedFor(7, 'alliance'), k as Id)).dungeons[0];
      for (const { ship, at: [x, y], turn } of ships) { expect(MODELS.has(`lm_ship_${ship}`)).toBe(true); const a = turn * Math.PI / 180; for (const u of [-1, 0, 1]) { const q = u * SHIPS[ship][0] / 2; expect(dg.open.has(cell({ x: (x - m.w / 2) * CELL + Math.cos(a) * q, z: (y - m.h / 2) * CELL + Math.sin(a) * q })), `${k} ${x},${y}`).toBe(false); } } }
  });
});
