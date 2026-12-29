import { expect, it } from 'vitest';
import SPOTS from '../../scripts/wow-maps/zonespots.txt?raw';
import { layMap, mapRows, MAPS } from './maps';
import { mapFor } from './maps/pact';
import { markRadius } from './landmarks';
import { VARIANTS } from './tuning';
import { zoneSeed, type ZONES } from './world';

// Steve 2026-12-29, of WoW's originals: "do the same for outdoor zones and their paths and settlement, landmark, and mob locations". Camps had been placed by which crowds were biggest, landmarks and roads by eye,
// and nothing held any of them to WoW's own spots. zonespots.txt is where WoW has them, on our maps (scripts/wow-maps/zonespots.py).
type Id = (typeof ZONES)[number] & keyof typeof MAPS;
const zones = SPOTS.trim().split('\n@').slice(1).map(p => p.split('\n')).map(([k, ...l]) => ({ k: k as Id, l: l.map(s => s.split(' ')) })), at = (s: string) => s.split(',').map(Number) as [number, number];
const LIKE = [['spiderlurker', 'spider', 'tarantula'], ['ooze', 'jadeooze', 'tarooze'], ['kobold', 'snobold']];
const kin = (t: string) => { const k = VARIANTS.find(v => ([...v.kinds, ...(v.lead ?? [])] as string[]).includes(t))?.kinds[0] ?? t; return LIKE.find(l => l.includes(k))?.[0] ?? k; };
/** Cells (4 m): how far a camp may stand from its kind's nearest spot in WoW, a town from its own, and a landmark (a lake or a valley is named at one spot of many). */
const NEAR = 14.5, TOWN = 8, PLACE = 10;
/** Those further off, and why. */
const FURTHER: Record<string, string> = {
  'silverpine waterelemental': 'its one spot in WoW is a pool in the Greymane hills, rock on ours', 'searinggorge woodbandit': 'no open ground nearer the cliff', 'moonglade silvermane': "the Lunar Festival's, brought by a script",
  'snow furbolg': 'the Winterfall Runners, on the road they run', 'wintergrasp golemling': 'brought by a script',
  "jungle Janeiro's Point": 'an island: the nearest shore', 'jungle Yojamba Isle': 'an island: the nearest shore', "teldrassil Rut'theran Village": 'below the tree: the nearest shore', 'durotar Echo Isles': 'islands: the nearest shore',
  'barrens Fray Island': 'an island: the nearest shore', "silithus Valor's Rest": 'the mountains on ours: the nearest open ground', 'cove Arcane Pinnacle': 'the nearest open ground',
  'icecrown The Crimson Cathedral': 'beside Onslaught Harbor, on the same strip of land', 'icecrown Balargarde Fortress': "WoW's map doesn't name it",
};

it('every camp stands where WoW has its kind', () => {
  const off: string[] = [];
  for (const { k, l } of zones) for (const [what, list] of [['pocket', MAPS[k].pockets.map(p => [p[0], p[3]])], ['band', (MAPS[k].bands ?? []).map(b => [b[0], b[2]])]] as [string, [string, [number, number][]][]][]) for (const [t, homes] of list) {
    const spots = l.filter(r => r[0] === 'm' && r[1] === kin(t)).flatMap(r => r.slice(2)).map(at), d = homes.reduce((a, h) => a + Math.min(...spots.map(s => Math.hypot(s[0] - h[0], s[1] - h[1]))), 0) / homes.length;
    if (d > NEAR && !FURTHER[`${k} ${t}`]) off.push(`${k}: ${what} of ${t} at ${homes[0]} is ${Math.round(d)} cells off`);
  }
  expect(off, 'move it to one of its spots in zonespots.txt, or say why not').toEqual([]);
});

it('every settlement and landmark stands where WoW has it', () => {
  const off: string[] = [];
  for (const { k, l } of zones) {
    const [tx, ty] = at(l.find(r => r[0] === 't')![1]), d = Math.hypot(MAPS[k].settle[0] - tx, MAPS[k].settle[1] - ty); if (d > TOWN && !FURTHER[`${k} town`]) off.push(`${k}: its settlement is ${Math.round(d)} cells off`);
    for (const [, spot, ...n] of l.filter(r => r[0] === 'p')) { const name = n.join(' '), [x, y] = at(spot), m = MAPS[k].marks.find(q => q[0] === name), far = m ? Math.hypot(m[2] - x, m[3] - y) : 0; if (far > PLACE && !FURTHER[`${k} ${name}`]) off.push(`${k}: ${name} is ${Math.round(far)} cells off`); }
  }
  expect(off, 'its % in marks.txt, then marks.py move=<zone>:<place>').toEqual([]);
});

it("WoW's roads are the ones you walk", () => {
  const off: string[] = [];
  for (const { k } of zones) {
    const laid = new Set<string>(); for (const side of ['alliance', 'horde'] as const) { const d = layMap(mapFor(k, side), zoneSeed(1, k), markRadius, undefined, k); for (const c of d.road) { const [x, y] = c.split(',').map(Number); laid.add(`${x - d.box.cx0},${y - d.box.cz0}`); } }
    let all = 0, walked = 0; mapRows(MAPS[k]).forEach((r, y) => [...r].forEach((c, x) => { if (!'=%'.includes(c)) return; all++; for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) if (laid.has(`${x + i},${y + j}`)) { walked++; return; } }));
    if (walked < all * 0.55) off.push(`${k}: ${Math.round(100 * walked / all)}% of them`);
  }
  expect(off, '`restOf` in maps/index.ts lays what no landmark needs').toEqual([]);
}, 60000);
