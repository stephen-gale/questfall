// The bridges WoW has over its zones' rivers and lakes (Steve, 2026-12-28: "In redridge this should be a bridge not just land. Check for
// other wow bridges"): walked over, the water going on beneath. The census, with what each is like in WoW: docs/bridges.md.
//
// `layMap` (index.ts) puts them in: the land a road was carried over on is cut through to the water either side, its bridge's cells left
// open; the deep each side of it and its rails keep you on it. The rules stay flat: how high its deck is only the drawing needs
// (`deckHeight`; src/ui/terrain.ts). A kind's sizes are in bridges.json, which its model is built from too (scripts/blender/lm_bridges.py).
import type { Vec } from '../types';
import type { ZoneId } from './zones';
import KINDS from './bridges.json';

export type BridgeKind = keyof typeof KINDS;
/** A bridge as laid: its middle, the way it runs (a unit vector), its length and half its width between the rails (m), and the shape of its deck: how
 *  high it rises, over what share of its length, and how far it hangs in the middle. */
export interface Bridge { kind: BridgeKind; model: string; x: number; z: number; dx: number; dz: number; long: number; wide: number; rise: number; ramp: number; sag: number; name?: string }
/** Its kind, and its two ends in cells of the zone's map. `reach`: how far (m) either side of it the land is cut through, if a river's gap there is wide;
 *  `cut`: other channels to dig so its water joins up (points in cells, a width in cells; `deep`: too deep to wade) */
interface Plan { kind: BridgeKind; at: [number, number, number, number]; name?: string; reach?: number; cut?: { along: [number, number][]; wide: number; deep?: boolean }[] }

/** Where they are, by zone. */
export const BRIDGES: Partial<Record<ZoneId, Plan[]>> = {
  redridge: [{ kind: 'lakeshire', at: [53.3, 66, 50.5, 77.6], name: 'Everstill Bridge' }],
  plains: [{ kind: 'timber', at: [119.3, 81.2, 126.9, 82.5] }, { kind: 'timber', at: [27, 88.5, 35, 88.5] }, { kind: 'timber', at: [15.8, 92.6, 7.8, 92.4] }],
  westfall: [{ kind: 'timber', at: [91.6, 26.6, 98.4, 22.4] }],
  barrens: [{ kind: 'timber', at: [105, 35.6, 113, 35.6] }],
  hillsbrad: [{ kind: 'timber', at: [106.2, 50, 112.6, 54.9] }],
  hinterlands: [{ kind: 'timber', at: [118.2, 40.4, 117.2, 48.2] }],
  wetlands: [
    { kind: 'stone', at: [24.4, 68.9, 20.4, 75.8], cut: [{ along: [[13.5, 72.5], [18, 72], [22, 72.4], [25, 75.2]], wide: 3 }] },
    { kind: 'timber', at: [93.4, 49.4, 93.4, 57] }, { kind: 'timber', at: [104.8, 74.8, 110, 70.6] },
  ],
  plague: [{ kind: 'stone', at: [129.3, 81.6, 137.4, 81.2] }],
  epl: [{ kind: 'stone', at: [14.6, 76.4, 6.8, 76.4] }],
  swamp: [{ kind: 'timber', at: [44.2, 53.9, 39.4, 59.1] }, { kind: 'timber', at: [79, 39.9, 74.4, 45.2] }],
  jungle: [{ kind: 'rope', at: [83.9, 42.3, 90.2, 47] }, { kind: 'rope', at: [86.6, 19.4, 79.8, 23.6] }],
  darkshore: [{ kind: 'elf', at: [73.4, 41.7, 81.4, 40.1] }, { kind: 'elf', at: [44.6, 122, 46.2, 130] }],
  moonwood: [
    { kind: 'elf', at: [104.6, 90.2, 110.8, 95.2] }, { kind: 'elf', at: [129.6, 92.9, 137.7, 93.3] },
    // (Astranaar stands on an island in its lake, a bridge at either end.)
    { kind: 'elf', at: [51, 63.6, 44.2, 59.6], cut: [{ along: [[50.5, 56.5], [46, 64], [47, 71], [53, 76], [61.5, 78.4], [69, 74.5], [71, 66], [67.5, 58.5], [59, 56], [50.5, 56.5]], wide: 3.4 }] },
    { kind: 'elf', at: [61, 74.6, 62, 82.4] },
  ],
  dustwallow: [
    { kind: 'stone', at: [104.3, 90.8, 100.4, 97.8] }, { kind: 'timber', at: [30.9, 42.2, 37, 46.6] }, { kind: 'timber', at: [55, 103.8, 51.8, 110.8] },
    { kind: 'timber', at: [87.4, 104.8, 95.2, 106.2] }, { kind: 'timber', at: [67.7, 102.4, 75.7, 102.8] },
  ],
  grizzly: [{ kind: 'log', at: [42.7, 105.6, 50.7, 105.6] }, { kind: 'log', at: [63.6, 58.4, 69.4, 63.6] }],
  howlingfjord: [{ kind: 'log', at: [52.4, 35.3, 60.4, 35.3] }, { kind: 'log', at: [32.8, 32.8, 39.4, 37.2] }, { kind: 'log', at: [94, 108.9, 101.3, 105.6] }],
  wintergrasp: [{ kind: 'titan', at: [46.4, 58, 46.4, 66], name: 'Western Bridge', reach: 15 }, { kind: 'titan', at: [141.5, 47, 142, 55], name: 'Eastern Bridge' }],
  zangarmarsh: [{ kind: 'planks', at: [69, 80.8, 76.8, 81.8] }, { kind: 'planks', at: [133.6, 77, 141.4, 78.4] }, { kind: 'planks', at: [53.7, 54.1, 52.6, 62] }, { kind: 'planks', at: [39.4, 36.2, 45.4, 41.5] }],
  nagrand: [{ kind: 'rope', at: [72.6, 52.2, 80.4, 53] }, { kind: 'rope', at: [67.4, 47.4, 73.8, 42.6] }],
  eversong: [{ kind: 'quel', at: [46.6, 26.6, 53, 31.6], cut: [{ along: [[42, 39.5], [46, 33.5], [50, 29], [54, 23], [62, 19]], wide: 3.6, deep: true }] }, { kind: 'quel', at: [72.9, 92.2, 72.9, 100.2] }],
  ghostlands: [{ kind: 'quel', at: [65, 34, 70.8, 39.6] }, { kind: 'quel', at: [40.4, 24.5, 43, 32.1] }, { kind: 'quel', at: [132.4, 89.8, 140, 91.4] }],
  azuremyst: [{ kind: 'root', at: [65.6, 76, 73, 79.2] }],
  bloodmyst: [{ kind: 'root', at: [104.4, 107.4, 107.4, 115] }],
};

/** How much of a bridge's ends rests on dry ground, at least (m), and how far the gap under it is cut through either side by default. */
export const ASHORE = 4, REACH = 9;

/** A plan as it's laid (`off`: the cell its map's corner is at, metres to a cell `C`). */
export function bridgeOf(p: Plan, off: [number, number], C: number): Bridge {
  const [x0, y0, x1, y1] = p.at, d = Math.hypot(x1 - x0, y1 - y0), { long: longs, ...shape } = KINDS[p.kind], long = longs.reduce((b, l) => (Math.abs(l - d * C) < Math.abs(b - d * C) ? l : b));
  return { kind: p.kind, model: `lm_bridge_${p.kind}_${long}`, x: ((x0 + x1) / 2 + off[0]) * C, z: ((y0 + y1) / 2 + off[1]) * C, dx: (x1 - x0) / d, dz: (y1 - y0) / d, long, ...shape, ...(p.name ? { name: p.name } : {}) };
}
/** Where a point is by a bridge: how far along it from its middle, and how far to its side (m). */
export const alongOf = (b: Bridge, x: number, z: number) => ({ t: (x - b.x) * b.dx + (z - b.z) * b.dz, s: (x - b.x) * b.dz - (z - b.z) * b.dx });
/** One of its ends (-1 the first, 1 the second), `more` m past it. */
export const endOf = (b: Bridge, e: -1 | 1, more = 0): Vec => ({ x: b.x + b.dx * e * (b.long / 2 + more), z: b.z + b.dz * e * (b.long / 2 + more) });
/** How high its deck is `t` m along from its middle (0 at its ends). The same as in the shader (terrain.ts) and the models' script. */
export function deckHeight(b: Pick<Bridge, 'long' | 'rise' | 'ramp' | 'sag'>, t: number) {
  const u = Math.min(1, Math.max(0, t / b.long + 0.5)), e = Math.min(1, Math.min(u, 1 - u) / b.ramp), q = 4 * u * (1 - u);
  return b.rise * e * (2 - e) - b.sag * q * q;
}
/** The kinds with something over their decks: a model of its own, so it turns to glass over you as anything does. */
export const OVERHEAD = new Set<BridgeKind>(['root', 'titan']);
/** What stops you along its rails, as rounds this far across from its middle line. */
export const RAIL = { r: 0.4, step: 0.7, out: 0.15 };
