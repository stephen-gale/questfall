import { expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { VILLAGES } from './villages';
import { lookOf, markProps, markRadius, type MarkKind } from './landmarks';
import { mapFor } from './maps/pact';
import type { ZoneId } from './maps';

const WANT = readFileSync('scripts/wow-maps/villages.txt', 'utf8').split(/^= /m).slice(1).map(b => { const [head, ...rest] = b.trim().split('\n'), [id, zone, kind, nth, ...name] = head.split(' '); return { id, zone, kind, nth: +nth, name: name.join(' '), core: rest.find(l => l[0] === '+')?.slice(2), houses: rest.filter(l => l.startsWith('lm_')).map(l => l.split(' ')[0]) }; });
it('every village has every house WoW has in it (scripts/wow-maps/villages.txt), at its own place', () => {
  expect(Object.keys(VILLAGES).sort()).toEqual(WANT.map(w => w.id).sort());
  for (const w of WANT) {
    const v = VILLAGES[w.id], left = v.pieces.map(p => p[0]); expect(v.at, w.id).toBe(`${w.zone}/${w.kind}/${w.nth}`);
    for (const h of [...w.houses, ...(w.core ? [w.core] : [])]) { const i = left.indexOf(h); expect(i, `${w.id}: ${h} (node scripts/wow-maps/villages.mjs ${w.id})`).toBeGreaterThan(-1); left.splice(i, 1); }
    expect((['alliance', 'horde'] as const).some(s => mapFor(w.zone as ZoneId, s).marks.filter(m => m[1] === w.kind)[w.nth]?.[0] === w.name), `${w.id} isn't ${w.name}`).toBe(true);
    expect(lookOf(w.kind as MarkKind, w.zone, w.nth)).toBe(`vg_${w.id}`); expect(markRadius(w.kind as MarkKind, w.zone, w.nth)).toBe(v.r);
  }
});
it("a village's houses are solid, stand apart and leave its middle to be walked through", () => {
  for (const [id, v] of Object.entries(VILLAGES)) {
    const all = markProps({ kind: 'crusade', x: 0, z: 0, r: v.r, rot: 0, look: `vg_${id}` }, () => 0.5), solid: { x: number; z: number; r: number }[][] = [];
    for (const p of all) if (p.kind === '_block') solid[solid.length - 1].push(p); else { expect(Math.hypot(p.x, p.z), `${id}: ${p.kind}`).toBeLessThan(v.r + 1); solid.push([]); }
    all.filter(p => p.kind !== '_block').forEach((p, i) => { if (/_vh_/.test(p.kind)) expect(solid[i].length, p.kind).toBeGreaterThan(0); });
    solid.forEach((a, i) => solid.slice(i + 1).forEach((b, j) => { for (const p of a) for (const q of b) expect(Math.hypot(p.x - q.x, p.z - q.z) - p.r - q.r, `${id}: ${v.pieces[i][0]} and ${v.pieces[i + 1 + j][0]}`).toBeGreaterThan(0.9); }));
  }
});
