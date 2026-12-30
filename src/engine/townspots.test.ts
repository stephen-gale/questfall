import { expect, it } from 'vitest';
import SPOTS from '../../scripts/wow-maps/townspots.txt?raw';
import { MAPS } from './maps';
import { CAMPS, mapFor, PACT_TOWNS } from './maps/pact';
import type { Faction } from './sides';

// Steve 2026-12-30, of Gnomeregan in open snow and the new towns: "Don't guess where these new towns etc go. Ensure they match the zone maps". zonespots.test.ts held only each zone's own town, and by where its
// name is written on the map: Thalanaar stood 44 cells from WoW's, five of the Horde's towns up to 20. townspots.txt is where WoW builds them (scripts/wow-maps/townspots.py).
type Id = keyof typeof MAPS;
/** Cells (4 m) a town's middle may stand from WoW's. */
const NEAR = 9;
/** One WoW has only inside a battleground: at the way into it. */
const ELSEWHERE = new Set(['alterac horde']);
/** Those further off, and why. */
const FURTHER: Record<string, string> = {
  'Feathermoon Stronghold': 'on an isle past the edge of our map: the shore its boat puts in at', "Deadman's Crossing": "no town in WoW, only a road through Deadwind Pass", Nighthaven: "WoW's runs all round the lake's north shore: ours is at its inn and dock",
  'Booty Bay': "its houses climb the rocks all round the bay: ours stands on the bay itself", Dalaran: "measured at its flight master's landing, on the city's edge: ours is the middle", 'Sentinel Hill': "at its tower (WoW's jail and sawmill stand well south of it)",
};

it("every town of both sides stands where WoW builds it", () => {
  const rows = SPOTS.trim().split('\n').slice(1).map(l => l.match(/^(\S+) (-?\d+),(-?\d+)~? (.*)$/)!).map(([, k, x, y, name]) => ({ k: k as Id, x: Number(x), y: Number(y), name })), off: string[] = [], held = new Set<string>();
  for (const { k, x, y, name } of rows) for (const side of ['alliance', 'horde'] as Faction[]) {
    const m = mapFor(k, side); if (m.sett !== name) continue;
    held.add(`${k} ${side}`); const d = Math.hypot(m.settle[0] - x, m.settle[1] - y);
    if (d > NEAR && !FURTHER[name]) off.push(`${k}: ${name} at ${m.settle} is ${Math.round(d)} cells from ${x},${y}`);
  }
  expect(off, 'move it (`at` in pact.ts, `settle` in data.ts), or say why not').toEqual([]);
  const towns = [...Object.entries(PACT_TOWNS).map(([k, t]) => [k, 'horde', t] as const), ...Object.entries(CAMPS).map(([k, t]) => [k, 'alliance', t] as const)];
  expect(towns.filter(([k, side, t]) => !t!.scouts && !ELSEWHERE.has(`${k} ${side}`) && !held.has(`${k} ${side}`)).map(([k, side]) => `${k} ${side}`), 'a town never measured: townspots.py').toEqual([]);
});
