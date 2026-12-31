import { expect, it } from 'vitest';
import MASK from '../../scripts/wow-maps/terrain.txt?raw';
import { isRift, layMap, unnamedIn, mapRows, MAPS, mouth, type ZoneMap } from './maps/index';
import { markRadius } from './landmarks';
import { zoneSeed, type ZoneKind } from './world';

// Steve 2026-12-30, of Gnomeregan in open snow: "Shouldn't Gnomeragon be at the edge of the map?", then "Yes, every zone" to redrawing the mountains from WoW's real terrain (scripts/wow-maps/terrain.py).
const zones = (Object.keys(MAPS) as ZoneKind[]).filter(k => !isRift(k)) as (keyof typeof MAPS)[];
const wow = Object.fromEntries(MASK.split('\n').filter(l => l && l[0] !== '#').map(l => [l.slice(0, l.indexOf(' ')), l.slice(l.indexOf(' ') + 1).split('|').map(r => r.replace(/(\d+)(\D)/g, (_, n: string, c: string) => c.repeat(+n)))]));

it("mountains stand where WoW's do", () => {
  const off: string[] = [];
  for (const k of zones) {
    const g = wow[k]; if (!g) { off.push(`${k}: never read`); continue; }
    let rock = 0, ours = 0, open = 0, kept = 0;
    // (Water, and what's another zone's, are no part of it; nor a cell beside the other kind, where the two grids may differ by one.)
    mapRows(MAPS[k]).forEach((r, y) => [...r].forEach((c, x) => {
      const q = g[y]?.[x]; if ((q !== '#' && q !== '.') || '~%vl'.includes(c)) return;
      for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) if ((g[y + j]?.[x + i] ?? q) !== q) return;
      if (q === '#') { rock++; if (c === '#') ours++; } else { open++; if (c !== '#') kept++; }
    }));
    if (ours < rock * CLOSED) off.push(`${k}: ${Math.round(100 * ours / rock)}% of WoW's rock is ours`);
    if (kept < open * OPEN) off.push(`${k}: ${Math.round(100 * kept / open)}% of WoW's open ground is ours`);
  }
  expect(off, 'python3 scripts/wow-maps/terrain.py <data.zip> <zone>').toEqual([]);
});
const CLOSED = 0.85, OPEN = 0.5;

/** Mouths with no room for rock behind them, and why. */
const BARE: Record<string, string> = {
  'dunmorogh Coldridge Pass': 'a tunnel: its road runs on through', 'dunmorogh North Gate Outpost': 'a tunnel: its road runs on through',
  'lochmodan Grizzlepaw Ridge': "the Horde's camp stands there", 'barrens Dreadmist Peak': 'the top of a peak, as in WoW', 'icecrown The Hidden Hollow': 'the Crimson Cathedral stands there', 'stormpeaks Hibernal Cavern': 'the Frozen Mine stands there',
  'snow Timbermaw Post': 'a settlement', 'stormpeaks Frosthold': 'a settlement', 'dragonblight Wintergarde Mine': "the keep's ground is behind it",
};
it('every cave, mine and dwarven door has rock behind it', () => {
  const bare: string[] = [];
  for (const k of zones) {
    const L = layMap(MAPS[k], zoneSeed(1, k), markRadius, undefined, k);
    const nth: Record<string, number> = {}, posts = unnamedIn(k).map((v): ZoneMap['marks'][number] => [`an unnamed cave at ${v.spot}`, 'outpost', ...v.spot!]);
    for (const [name, kind, x, y] of [...MAPS[k].marks, ...posts]) {
      if (!kind) continue; nth[kind] = (nth[kind] ?? -1) + 1; if (!mouth(kind, k, nth[kind])) continue;
      let n = 0; for (let i = -1; i <= 1; i++) for (let j = 1; j <= 4; j++) if (!L.open.has(`${Math.floor(x + i) + L.box.cx0},${Math.floor(y - j) + L.box.cz0}`)) n++;
      if (n < 4 && !BARE[`${k} ${name}`]) bare.push(`${k} ${name}: ${n} of 12`);
    }
  }
  expect(bare).toEqual([]);
});
