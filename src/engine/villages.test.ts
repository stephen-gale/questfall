import { expect, it } from 'vitest';
import VILLAGES_TXT from '../../scripts/wow-maps/villages.txt?raw';
import OUTPOSTS_TXT from '../../scripts/wow-maps/outposts.txt?raw';
import { VILLAGES } from './villages';
import { lookOf, markProps, markRadius, type MarkKind } from './landmarks';
import { MAPS } from './maps';
import { mapFor } from './maps/pact';
import type { ZoneId } from './maps';

const WANT = VILLAGES_TXT.split(/^= /m).slice(1).map(b => { const [head, ...rest] = b.trim().split('\n'), [id, zone, kind, nth, ...name] = head.split(' '); return { id, zone, kind, nth: +nth, name: name.join(' '), core: rest.find(l => l[0] === '+')?.slice(2), houses: rest.filter(l => l.startsWith('lm_')).map(l => l.split(' ')[0]) }; });
it('every village has every house WoW has in it (scripts/wow-maps/villages.txt), at its own place', () => {
  expect(Object.keys(VILLAGES).filter(k => !VILLAGES[k].at.includes('/outpost/')).sort()).toEqual(WANT.map(w => w.id).sort());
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

// Steve 2026-12-30: "Yes, everything left", of the lone buildings, small camps, caves and islands no list had, then "Don't guess where these new towns etc go. Ensure they match the zone maps".
// outposts.txt has each at WoW's own spot (cells), measured; a line's `~` is one WoW gives no name.
/** Those that had to stand further off than OFF cells (4 m), and whose ground is in the way: outposts.mjs says so as it lays them out. */
const OFF = 3.5, FURTHER: Record<string, string> = {
  "alterac the gaol tower by Alterac Valley's way in": "Sofera's Naze",
  'barrens Kolkar tents': "the oases' own water",
  'barrens a tall orc house': 'the Crossroads and its watchtower',
  "bladesedge Dragons' End": 'the Circle of Blood', 'bladesedge Wyrmskull Bridge': 'the Circle of Blood',
  'bloodmyst Talon Stand': 'Wyrmscar Island',
  "borean Torp's Farm": 'Warsong Farms Outpost',
  'borean Winterfin Retreat': 'Winterfin Village',
  'dragonblight two Wintergarde towers': 'The Carrion Fields',
  "epl Mazra'Alor": "Zul'Mashar",
  'grizzly Aspen Grove Post': "Vordrassil's Heart",
  "grizzly a trappers' lodge and cabins": 'Hollowstone Mine',
  'hellfire Supply Caravan': "Thrallmar, bigger than WoW's",
  'howlingfjord West Spear Tower': 'the Steel Gate',
  "shadowmoon siege towers at the Black Temple's gate": 'the Black Temple',
  'thousandneedles Weathered Nook': 'Windbreak Canyon',
  "zuldrak Drak'Mabwa": 'the Altar of Rhunok',
};
it("every lone building, camp, cave and island of outposts.txt stands at WoW's spot, whole", () => {
  const lost: string[] = [], off: string[] = [], left = new Set(Object.keys(VILLAGES).filter(k => VILLAGES[k].at.includes('/outpost/'))); let zone = '' as ZoneId;
  for (const l of OUTPOSTS_TXT.split('\n')) {
    if (l[0] === '@') { zone = l.slice(1).trim() as ZoneId; continue; } const m = /^([\d.]+),([\d.]+) (~?)(.+?) \| (.+)$/.exec(l); if (!m) continue;
    const want = m[5].split(' ').map(w => w.split(/[@*]/)[0]).map(w => w[0] === '=' ? w.slice(1) : `lm_${w}`).sort().join(), named = MAPS[zone].marks.filter(q => q[1] === 'outpost');
    const spots = [...left].filter(k => VILLAGES[k].at.startsWith(`${zone}/`) && !!VILLAGES[k].spot === !!m[3] && VILLAGES[k].pieces.map(p => p[0]).sort().join() === want).map(k => { const q = named[+VILLAGES[k].at.split('/')[2]], at = VILLAGES[k].spot ?? [q[2], q[3]] as [number, number]; return { k, name: q?.[0], far: Math.hypot(at[0] - +m[1], at[1] - +m[2]) }; }).filter(s => m[3] || s.name === m[4]).sort((a, b) => a.far - b.far);
    if (!spots.length) { lost.push(`${zone}: ${m[4]}`); continue; } left.delete(spots[0].k);
    if (spots[0].far > OFF && !FURTHER[`${zone} ${m[4]}`]) off.push(`${zone} ${m[4]}: ${spots[0].far.toFixed(1)}`);
  }
  expect(lost, 'node scripts/wow-maps/outposts.mjs').toEqual([]); expect([...left], 'gone from outposts.txt').toEqual([]); expect(off, 'nearer, or why not in FURTHER').toEqual([]);
});
