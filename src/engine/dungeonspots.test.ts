import { expect, it } from 'vitest';
import LAID from '../../scripts/wow-maps/laid.json';
import SPOTS from '../../scripts/wow-maps/spots.txt?raw';
import { isRift, MAPS } from './maps';
import type { ZoneMap } from './maps/types';
import { VARIANTS } from './tuning';
import { ZONES } from './world';

// Steve 2026-12-29: "Double check the dungeons (dungeons and raids) maps following the route of the real wow originals and the bosses and mobs
// are in the correct locations". spots.txt is where WoW has them, on our plans (scripts/wow-maps/spots.py); laid.json, how a plan falls on its map.
type Map_ = ZoneMap & { bosses?: [string, number, number][]; last?: string };
const at = (k: string, u: string): [number, number] => { const [S, x0, y0] = (LAID as unknown as Record<string, [number, number, number]>)[k], [x, y] = u.split('*')[0].split(',').map(Number); return [(x - x0) * S + 14, (y - y0) * S + 14]; };
const wow = new Map(SPOTS.split('\n@').slice(1).map(p => p.trim().split('\n')).map(([k, ...l]) => [k, l]));
const kin = (t: string) => VARIANTS.find(v => ([...v.kinds, ...(v.lead ?? [])] as string[]).includes(t))?.kinds[0] ?? t;
/** How far one may stand from WoW's spot (cells, 4 m), and those who must stand further, for what's in the way there. */
const NEAR = 6, FURTHER: Record<string, number> = { antusul: 10, gahzranka: 8, vemm: 9, viscidius: 9, capernian: 8, telonicus: 8, rivendair: 9, blaumeuxx: 7, zelliek: 7 };

it('every boss of a dungeon or raid stands where WoW has him', () => {
  const off: string[] = [];
  for (const k of ZONES.filter(isRift)) {
    const rows = wow.get(k), m = MAPS[k as keyof typeof MAPS] as Map_;
    if (!rows || !(k in LAID)) { off.push(`${k}: not in spots.txt or laid.json (scripts/wow-maps/README.md)`); continue; }
    for (const [, id, u] of rows.filter(l => l.startsWith('b ')).map(l => l.split(' '))) {
      const b = m.bosses?.find(b => b[0] === id), [x, y] = at(k, u);
      if (!b) off.push(`${k}: no ${id}`); else if (Math.hypot(b[1] - x, b[2] - y) > (FURTHER[id] ?? NEAR)) off.push(`${k}: ${id} is ${Math.hypot(b[1] - x, b[2] - y).toFixed(1)} cells off`);
    }
  }
  expect(off, 'redun.py, then bosses.mjs (scripts/wow-maps/README.md)').toEqual([]);
});

it('its rooms hold the mobs WoW has in them', () => {
  const off: string[] = [];
  for (const k of ZONES.filter(isRift)) {
    const crowds = (wow.get(k) ?? []).filter(l => l.startsWith('m ')).map(l => l.split(' ')).map(([, t, , ...s]) => ({ t: kin(t), s: s.map(u => at(k, u)) })), m = MAPS[k as keyof typeof MAPS] as Map_;
    let near = 0, all = 0;
    for (const [t, , , homes] of m.pockets) {
      const of = crowds.filter(c => c.t === kin(t)).flatMap(c => c.s), cx = homes.reduce((a, h) => a + h[0], 0) / homes.length, cy = homes.reduce((a, h) => a + h[1], 0) / homes.length;
      if (!crowds.some(c => c.s.some(p => Math.hypot(p[0] - cx, p[1] - cy) < 6))) continue; // (none of WoW's in it: a script brings them, or it's a way between floors)
      all++; near += homes.some(([x, y]) => of.some(p => Math.hypot(p[0] - x, p[1] - y) < 6)) ? 1 : 0;
    }
    if (near < all * 0.75) off.push(`${k}: ${near} of ${all} rooms`);
  }
  expect(off, 'redun.py stands them by spots.txt').toEqual([]);
});

/** The way WoW leads you: who's reached only through which place of ours, in the dungeons whose map draws their floors apart, so ways run together that WoW keeps apart. */
const THROUGH: [string, string, string[]][] = [
  ['shadowfang', 'odo', ['The Wall Walk']], ['shadowfang', 'fenrus', ['The Battlements', 'The Upper Walk']], ['shadowfang', 'arugal', ['The Battlements', 'The Upper Walk']],
  ['sunkentemple', 'atalalarion', ['The Sludge Well']], ['sunkentemple', 'eranikus', ['The Chamber of the Dreamers']],
  ['upperblackrock', 'rend', ["Emberseer's Altar", 'The Rookery']], ['upperblackrock', 'drakkisath', ["Emberseer's Altar", 'The Rookery', 'The Hall of Blackhand']],
  ['crypt', 'gandling', ['The Viewing Room']], ['blackwinglair', 'lashlayar', ["Vaelastrasz's Chamber", 'Halls of Strife']], ['blackwinglair', 'nefarion', ["Vaelastrasz's Chamber", 'Halls of Strife', "Lashlayer's Landing", "The Technicians' Hall"]],
];
it('the way through is WoW\'s: no short cut past the places it leads you by', () => {
  const cut: string[] = [];
  for (const [k, id, by] of THROUGH) for (const place of [null, ...by]) {
    const m = MAPS[k as keyof typeof MAPS] as Map_, rows = m.rows.split('|').map(r => r.replace(/(\d+)(\D)/g, (_, n, c) => c.repeat(+n))), mark = m.marks.find(q => q[0] === place);
    if (place && !mark) { cut.push(`${k}: no ${place}`); continue; }
    // (its whole room shut: every open cell within a room's reach of its middle)
    const b = m.bosses!.find(b => b[0] === id)!, shut = (x: number, y: number) => '#wvl'.includes(rows[y]?.[x] ?? '#') || !!mark && Math.hypot(x - mark[2], y - mark[3]) < 13;
    const seen = new Set<number>(), go = [[Math.round(m.settle[0]), Math.round(m.settle[1])]];
    while (go.length) { const [x, y] = go.pop()!, n = y * 1000 + x; if (seen.has(n) || shut(x, y)) continue; seen.add(n); go.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]); }
    const there = seen.has(Math.floor(b[2]) * 1000 + Math.floor(b[1]));
    if (!place && !there) cut.push(`${k}: ${id} can't be reached`);
    if (place && there) cut.push(`${k}: ${id} is reached without ${place}`);
  }
  expect(cut).toEqual([]);
});
