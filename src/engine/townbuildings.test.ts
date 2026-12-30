import { expect, it } from 'vitest';
import LIST from '../../scripts/wow-maps/townbuildings.txt?raw';
import { lookOf, type MarkKind } from './landmarks';
import { isRift, type ZoneId } from './maps';
import { mapFor } from './maps/pact';
import { pactModel } from './pactTowns';
import { seedFor, type Faction } from './sides';
import { zone, zoneSeed, ZONES } from './world';

// Steve 2026-12-30, of the goblins' towns: "How were these missed, and what else could be missing still?" A town had passed with one building right and
// medieval houses for the rest. So every building WoW places in a town is listed, and is there or has its reason.
const towns = LIST.split(/^== /m).slice(1).map(t => {
  const [head, ...rows] = t.trim().split('\n'), [, zone, side, name, owed] = /^(\S+) (\S+) (.+?)(?: ~(\w*))?$/.exec(head)!;
  return { zone, side, name, owed, rows: rows.filter(r => r && !r.startsWith('#')) };
});
it('every settlement either side has is on the list of what WoW builds there', () => {
  for (const k of ZONES) if (!isRift(k)) for (const side of ['alliance', 'horde'] as Faction[]) {
    const { sett } = mapFor(k, side) as { sett?: string };
    if (sett) expect(towns.some(t => t.zone === k && t.name === sett), `${k}: ${sett}`).toBe(true);
  }
});
it('and each building listed stands there, or has its reason', () => {
  for (const t of towns) if (t.owed === undefined) {
    const got = t.zone === 'mark' ? [] : zone(zoneSeed(seedFor(7, t.side as Faction), t.zone as ZoneId)).town!.pieces.map(p => (pactModel(p.kind) ?? p.kind).replace('lm_pt_', ''));
    expect(t.rows.length, t.name).toBeGreaterThan(0);
    for (const r of t.rows) {
      const [, ours, why] = /^.+? (?:= (\w+)(?: \(.+\))?|- (.+))$/.exec(r) ?? [];
      expect(!!(ours ?? why), `${t.name}: "${r}" has neither`).toBe(true);
      if (ours) expect(t.zone === 'mark' ? lookOf(t.side.split('@')[0] as MarkKind, (t.side.split('@')[1] as ZoneId) ?? ({ ratchet: 'barrens', mudsprocket: 'dustwallow', racetrack: 'thousandneedles', goblinfort: 'netherstorm' } as Record<string, ZoneId>)[t.side] ?? 'desert') === ours : got.includes(ours), `${t.name}: ${ours}`).toBe(true);
    }
  }
}, 60000);
it('and those not gone through yet only get fewer', () => {
  expect(towns.filter(t => t.owed === '').length).toBeLessThanOrEqual(OWED);
  expect(towns.filter(t => t.owed === 'pictures').length).toBeLessThanOrEqual(PICTURED);
});
const OWED = 0, PICTURED = 51;
