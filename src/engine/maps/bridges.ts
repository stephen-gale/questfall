// The bridges WoW has over its zones' rivers and lakes (Steve, 2026-12-28: "In redridge this should be a bridge not just land. Check for
// other wow bridges"): walked over, the water going on beneath. The census, with what each is like in WoW: docs/bridges.md.
//
// `layMap` (index.ts) puts them in: the land a road was carried over on is cut through to the water either side, its bridge's cells left
// open; the deep each side of it and its rails keep you on it. The rules stay flat: how high its deck is only the drawing needs
// (`deckHeight`; src/ui/terrain.ts). A kind's sizes are in bridges.json, which its model is built from too (scripts/blender/lm_bridges.py).
import type { Vec } from '../types';
import type { ZoneId } from './zones';
import type { Side } from '../town';
import KINDS from './bridges.json';

export type BridgeKind = keyof typeof KINDS;
/** A bridge as laid: its middle, the way it runs (a unit vector), its length and half its width between the rails (m), and the shape of its deck: how
 *  high it rises, over what share of its length, and how far it hangs in the middle. */
export interface Bridge { kind: BridgeKind; model: string; x: number; z: number; dx: number; dz: number; long: number; wide: number; rise: number; ramp: number; sag: number; name?: string;
  /** A pier: from the shore (its first end) out over deep water, and what's moored by it (`side`: which side of it, 1 its left as you walk out). */
  pier?: boolean; ship?: ShipKind; side?: number;
  /** What it crosses, if not water: lava (or green slime), or a drop with no floor to it (built halls only), or a dry gully the ground dips into. */
  over?: 'lava' | 'drop' | 'gully' }
/** Ships at a pier, or lying off a shore: how long and how broad each is (m). */
export const SHIPS = { human: [24, 7], elf: [24, 6.6], pirate: [22, 7], scarlet: [24, 7], turtle: [15, 9] } as const;
export type ShipKind = keyof typeof SHIPS;
/** Its kind, and its two ends in cells of the zone's map. `reach`: how far (m) either side of it the land is cut through, if a river's gap there is wide;
 *  `cut`: other channels to dig so its water joins up (points in cells, a width in cells; `deep`: too deep to wade) */
interface Plan { kind: BridgeKind; at: [number, number, number, number]; name?: string; ship?: ShipKind; side?: 1 | -1; reach?: number; over?: 'lava' | 'drop' | 'gully'; cut?: { along: [number, number][]; wide: number; deep?: boolean }[] }

/** Where they are, by zone. */
export const BRIDGES: Partial<Record<ZoneId, Plan[]>> = {
  deadwind: [{ kind: 'timber', at: [68.3, 21.5, 76.4, 21.5] }],
  sholazar: [
    { kind: 'log', at: [119.3, 43.6, 125.7, 48.4] },
    { kind: 'log', at: [74, 71.5, 82, 71.5] },
    { kind: 'log', at: [92.4, 71.4, 100.3, 72.3] },
    { kind: 'log', at: [71.5, 71, 71.5, 79] },
    { kind: 'log', at: [65.4, 106.7, 72.9, 104] },
    { kind: 'log', at: [137.6, 77.6, 130.8, 84] }],
  forest: [{ kind: 'timber', at: [36, 20.2, 43.4, 20] }],
  lochmodan: [
    { kind: 'timber', at: [86.5, 45.7, 94.5, 44.8] },
  ],
  arathi: [
    { kind: 'stone', at: [52.9, 63.5, 46.4, 68.3] },
  ],
  alterac: [
    { kind: 'timber', at: [147.4, 64, 148.1, 72] },
  ],
  silverpine: [
    { kind: 'timber', at: [82.5, 26.5, 86.5, 33.5] },
  ],
  canyons: [
    { kind: 'timber', at: [115.7, 84.2, 111.3, 90.8] },
    { kind: 'timber', at: [62.8, 61.1, 61.2, 68.9] },
  ],
  mulgore: [
    { kind: 'rope', at: [70.7, 96.2, 81.8, 100.8] },
    { kind: 'rope', at: [58.5, 116.5, 51.5, 120.5] },
    { kind: 'rope', at: [39.2, 139.4, 46.8, 141.6] },
  ],
  crater: [
    { kind: 'rope', at: [87, 26.4, 87.2, 34.3] },
    { kind: 'rope', at: [76.5, 45.5, 84.5, 45.5] },
    { kind: 'rope', at: [88.2, 46.1, 95.8, 48.4] },
    { kind: 'rope', at: [123.7, 59.9, 128.8, 66.1] },
    { kind: 'rope', at: [140.6, 86.1, 145.2, 92.7] },
  ],
  zuldrak: [
    { kind: 'troll', at: [92.6, 65.1, 94.4, 72.9] },
  ],
  stormpeaks: [
    { kind: 'log', at: [30, 105.3, 27, 112.7] },
  ],
  terokkar: [
    { kind: 'rope', at: [100.1, 53.2, 107.9, 54.8] },
    { kind: 'rope', at: [93.3, 56.6, 86.9, 66.8] },
    { kind: 'rope', at: [104.1, 94.4, 108.4, 101.1] },
    { kind: 'rope', at: [120.4, 113.1, 122.1, 120.9] },
    { kind: 'rope', at: [122.9, 127.2, 129.1, 132.3] },
  ],
  redridge: [
    { kind: 'timber', at: [111.8, 78.9, 106.7, 85.1] },
    { kind: 'lakeshire', at: [53.3, 66, 50.5, 77.6], name: 'Everstill Bridge' }],
  plains: [{ kind: 'timber', at: [119.3, 81.2, 126.9, 82.5] }, { kind: 'timber', at: [27, 88.5, 35, 88.5] }, { kind: 'timber', at: [15.8, 92.6, 7.8, 92.4] }],
  westfall: [{ kind: 'timber', at: [91.6, 26.6, 98.4, 22.4] }],
  barrens: [{ kind: 'timber', at: [105, 35.6, 113, 35.6] }],
  hillsbrad: [{ kind: 'timber', at: [106.2, 50, 112.6, 54.9] }],
  hinterlands: [{ kind: 'timber', at: [118.2, 40.4, 117.2, 48.2] }],
  wetlands: [
    { kind: 'stone', at: [24.4, 68.9, 20.4, 75.8], cut: [{ along: [[13.5, 72.5], [18, 72], [22, 72.4], [25, 75.2]], wide: 3 }] },
    { kind: 'timber', at: [93.4, 49.4, 93.4, 57] }, { kind: 'timber', at: [104.8, 74.8, 110, 70.6] },
  ],
  plague: [
    { kind: 'stone', at: [130.1, 49.8, 123.9, 54.9] },
    { kind: 'stone', at: [129.3, 81.6, 137.4, 81.2] }],
  epl: [{ kind: 'stone', at: [14.6, 76.4, 6.8, 76.4] }],
  swamp: [
    { kind: 'timber', at: [104.5, 64.5, 112.5, 64.5] },
    { kind: 'timber', at: [110.9, 27.6, 118.6, 25.4] },
    { kind: 'timber', at: [44.2, 53.9, 39.4, 59.1] }, { kind: 'timber', at: [79, 39.9, 74.4, 45.2] }],
  jungle: [{ kind: 'rope', at: [83.9, 42.3, 90.2, 47] }, { kind: 'rope', at: [86.6, 19.4, 79.8, 23.6] }],
  darkshore: [{ kind: 'elf', at: [73.4, 41.7, 81.4, 40.1] }, { kind: 'elf', at: [44.6, 122, 46.2, 130] }],
  moonwood: [
    { kind: 'elf', at: [104.6, 90.2, 110.8, 95.2] }, { kind: 'elf', at: [129.6, 92.9, 137.7, 93.3] },
    // (Astranaar stands on an island in its lake, a bridge at either end.)
    { kind: 'elf', at: [51, 63.6, 44.2, 59.6], cut: [{ along: [[50.5, 56.5], [46, 64], [47, 71], [53, 76], [61.5, 78.4], [69, 74.5], [71, 66], [67.5, 58.5], [59, 56], [50.5, 56.5]], wide: 3.4 }] },
    { kind: 'elf', at: [61, 74.6, 62, 82.4] },
  ],
  dustwallow: [
    { kind: 'timber', at: [26.2, 105.6, 29.3, 112.9] },
    { kind: 'timber', at: [56.9, 121.2, 63.1, 126.3] },
    { kind: 'timber', at: [38.4, 60.4, 31.2, 66] },
    { kind: 'stone', at: [104.3, 90.8, 100.4, 97.8] }, { kind: 'timber', at: [30.9, 42.2, 37, 46.6] }, { kind: 'timber', at: [55, 103.8, 51.8, 110.8] },
    { kind: 'timber', at: [87.4, 104.8, 95.2, 106.2] }, { kind: 'timber', at: [67.7, 102.4, 75.7, 102.8] },
  ],
  grizzly: [{ kind: 'log', at: [12, 100.8, 18, 100.8], name: 'Arriga Footbridge' }, { kind: 'log', at: [44, 53.8, 44, 61.8] }, { kind: 'log', at: [141, 57, 139, 64] }, { kind: 'log', at: [98.8, 66.6, 98.2, 74.2] }, { kind: 'log', at: [48.6, 75.8, 56.4, 76.4] }, { kind: 'log', at: [42.7, 105.6, 50.7, 105.6] }, { kind: 'log', at: [63.6, 58.4, 69.4, 63.6] }],
  howlingfjord: [{ kind: 'log', at: [102.6, 47.8, 96.2, 43] }, { kind: 'log', at: [52.4, 35.3, 60.4, 35.3] }, { kind: 'log', at: [32.8, 32.8, 39.4, 37.2] }, { kind: 'log', at: [94, 108.9, 101.3, 105.6] }],
  wintergrasp: [
    { kind: 'log', at: [109, 77.6, 117, 76.9] },
    { kind: 'titan', at: [46.4, 58, 46.4, 66], name: 'Western Bridge', reach: 15 }, { kind: 'titan', at: [141.5, 47, 142, 55], name: 'Eastern Bridge' }],
  zangarmarsh: [{ kind: 'planks', at: [86.9, 84.4, 86.2, 92] }, { kind: 'planks', at: [69, 80.8, 76.8, 81.8] }, { kind: 'planks', at: [133.6, 77, 141.4, 78.4] }, { kind: 'planks', at: [53.7, 54.1, 52.6, 62] }, { kind: 'planks', at: [39.4, 36.2, 45.4, 41.5] }],
  nagrand: [{ kind: 'rope', at: [80.8, 54, 86.4, 60.8] }, { kind: 'rope', at: [70.6, 56.4, 68, 63.6] }, { kind: 'rope', at: [72.6, 52.2, 80.4, 53] }, { kind: 'rope', at: [67.4, 47.4, 73.8, 42.6] }],
  eversong: [{ kind: 'quel', at: [46.6, 26.6, 53, 31.6], cut: [{ along: [[42, 39.5], [46, 33.5], [50, 29], [54, 23], [62, 19]], wide: 3.6, deep: true }] }, { kind: 'quel', at: [72.9, 92.2, 72.9, 100.2] }],
  ghostlands: [
    { kind: 'quel', at: [58.5, 38.5, 58.5, 46.5] },
    { kind: 'quel', at: [65, 34, 70.8, 39.6] }, { kind: 'quel', at: [40.4, 24.5, 43, 32.1] }, { kind: 'quel', at: [132.4, 89.8, 140, 91.4] }],
  azuremyst: [
    { kind: 'root', at: [149.2, 91.2, 154.8, 96.8] },
    { kind: 'root', at: [65.6, 76, 73, 79.2] }],
  bloodmyst: [
    { kind: 'root', at: [30.7, 54.2, 36.3, 59.8] },
    { kind: 'root', at: [104.4, 107.4, 107.4, 115] }],
  // ---- the dungeons (Steve, 2026-12-28: "Did you also do dungeons for all these?") ----
  // (Over the green river: east and north from the entrance, on to the Coil, and across to the Edge of Madness.)
  zulgurub: [{ kind: 'rope', at: [62, 57, 74, 57] }, { kind: 'rope', at: [58, 47, 58, 55] }, { kind: 'rope', at: [84, 82, 92, 82] }, { kind: 'rope', at: [105, 58.5, 113, 58.5] }],
  zulaman: [{ kind: 'troll', at: [62.5, 58, 70.5, 58], name: 'The Drowned Temple', reach: 26 }, { kind: 'troll', at: [128.5, 58, 136.5, 58], name: 'Round Bridge', reach: 26 }],
  // (The four arms of the cross over the channels in the middle hall.)
  gundrak: [
    { kind: 'troll', at: [66, 65.5, 74, 65.5], cut: [{ along: [[77.5, 53], [66, 65.5], [77.5, 78], [89, 65.5], [77.5, 53]], wide: 11 }] },
    { kind: 'troll', at: [81, 65.5, 89, 65.5] }, { kind: 'troll', at: [77.5, 69, 77.5, 77] }, { kind: 'troll', at: [77.5, 54, 77.5, 62] },
  ],
  culling: [{ kind: 'stone', at: [76.5, 141.5, 76.5, 149.5], reach: 30 }],
  oldhillsbrad: [{ kind: 'timber', at: [67.1, 89.7, 71.5, 96.3], reach: 26 }],
  slavepens: [{ kind: 'gangway', at: [84, 50.5, 84, 58.5] }, { kind: 'gangway', at: [85.5, 65, 85.5, 73] }],
  steamvault: [{ kind: 'gangway', at: [93.8, 77, 101.8, 77] }],
  serpentshrine: [
    { kind: 'coilfang', at: [39.2, 101.2, 45.4, 106.3] },
    { kind: 'coilfang', at: [51.7, 111.4, 58.0, 116.3] },
    { kind: 'coilfang', at: [55.9, 58.7, 63.4, 61.5] },
    { kind: 'coilfang', at: [66.7, 61.4, 74.2, 58.6] },
    { kind: 'coilfang', at: [79.2, 58.6, 86.9, 60.5] },
    { kind: 'coilfang', at: [92.6, 61.2, 100.6, 61.2] },
    { kind: 'coilfang', at: [76.2, 60.1, 75.9, 68.1] },
    { kind: 'coilfang', at: [75.7, 71.0, 75.0, 78.9] },
    { kind: 'coilfang', at: [67.8, 98.9, 67.2, 106.9] },
    { kind: 'coilspan', at: [95.8, 82.3, 117.8, 82.8] },
  ],
  blackrockdepths: [{ kind: 'lattice', at: [72.8, 53, 80.8, 53], over: 'lava', name: 'The Lava Causeway' }, { kind: 'lattice', at: [84, 53, 92, 53], over: 'lava' }],
  naxxramas: [{ kind: 'pipe', at: [42.5, 40.5, 50.5, 40.5], over: 'lava', reach: 22 }],
  botanica: [{ kind: 'glasshouse', at: [85, 47, 85, 55], over: 'drop' }, { kind: 'glasshouse', at: [40, 47, 40, 55], over: 'drop' }, { kind: 'glasshouse', at: [124, 63, 116, 63], over: 'drop' }],
  // (From the bats' hollow to the wallow: the grey planks on WoW's own map.)
  razorfenkraul: [{ kind: 'kraul', at: [71.3, 43.2, 64.6, 38.8], over: 'gully', reach: 36 }],
  lowerblackrock: [{ kind: 'spire', at: [104.5, 29, 112.5, 29], over: 'drop' }],
  pitofsaron: [{ kind: 'log', at: [91.5, 98.5, 99.5, 98.5], reach: 36 }],
};

/** The docks WoW has on its shores (docs/docks.md): each from dry ground, its first end, out over the water. */
export const DOCKS: Partial<Record<ZoneId, Plan[]>> = {
  redridge: [
    { kind: 'dock', at: [44.5, 65.8, 44.5, 72.8] },
    { kind: 'dock', at: [54.5, 78.5, 61.5, 78.5], name: 'Lake Everstill' },
  ],
  plains: [
    { kind: 'dock', at: [67.8, 64.8, 72, 69], name: 'Crystal Lake' },
  ],
  wetlands: [
    { kind: 'wharf', at: [10.2, 88.8, 1.2, 88.8], ship: 'human', side: -1 },
    { kind: 'dock', at: [15.6, 90.8, 15.6, 97.8] },
  ],
  hillsbrad: [
    { kind: 'dock', at: [88, 79.8, 88, 86.8] },
  ],
  dustwallow: [
    { kind: 'wharf', at: [123.8, 90.6, 132.8, 90.6], ship: 'human', side: 1 },
  ],
  jungle: [
    { kind: 'goblin', at: [39.2, 135.8, 30.4, 137.8], ship: 'human', side: -1 },
  ],
  barrens: [
    { kind: 'goblin', at: [108.5, 65.5, 117.5, 65.5], ship: 'human', side: 1 },
  ],
  darkshore: [
    { kind: 'elfdock', at: [28.7, 71.2, 23.1, 76.8], ship: 'elf', side: -1 },
    { kind: 'elfdock', at: [27.6, 77.6, 22, 83.2] },
  ],
  forest: [
    { kind: 'elfdock', at: [28, 93.5, 20, 93.5], ship: 'elf', side: -1, name: 'The Forgotten Coast' },
  ],
  desert: [
    { kind: 'dock', at: [133.5, 13.5, 140.3, 15.4], name: 'Steamwheedle Port' },
  ],
  desolace: [
    { kind: 'bamboo', at: [13.2, 97, 7.2, 97], name: 'Shadowprey Village' },
  ],
  durotar: [
    { kind: 'bamboo', at: [75.6, 129, 80.8, 132] },
  ],
  hinterlands: [
    { kind: 'bamboo', at: [155.8, 119, 161.8, 119], name: 'Revantusk Village' },
  ],
  silverpine: [
    { kind: 'dock', at: [80.5, 60.5, 87.5, 60.5], name: 'The Decrepit Ferry' },
  ],
  lochmodan: [
    { kind: 'loch', at: [54.5, 48.5, 60.5, 48.5], name: 'The Loch' },
  ],
  epl: [
    { kind: 'dock', at: [102.8, 93.5, 101.2, 87.7], name: 'Lake Mereldar' },
  ],
  howlingfjord: [
    { kind: 'dock', at: [99.8, 92, 106.8, 92] },
    { kind: 'dock', at: [141.8, 44, 147.8, 44], name: 'Vengeance Landing' },
    { kind: 'tuskarr', at: [13.5, 86.2, 6.7, 88.1], ship: 'turtle', side: -1 },
    { kind: 'dock', at: [46.2, 122.8, 52.3, 126.3], ship: 'pirate', side: 1 },
  ],
  borean: [
    { kind: 'wharf', at: [97.8, 106.4, 106.8, 106.4], ship: 'human', side: 1 },
    { kind: 'tuskarr', at: [128.6, 78, 134.7, 81.5], name: "Unu'pe", ship: 'turtle', side: -1 },
  ],
  dragonblight: [
    { kind: 'tuskarr', at: [75.8, 98.8, 80.7, 103.7], ship: 'turtle', side: -1 },
  ],
  grizzly: [
    { kind: 'wharf', at: [22.2, 123.5, 24.5, 132.2], ship: 'human', side: -1 },
  ],
  oldhillsbrad: [
    { kind: 'dock', at: [38.5, 124.5, 38.5, 131.5], name: 'Southshore', cut: [{ along: [[29, 134], [50, 134]], wide: 13, deep: true }] },
  ],
  icecrown: [
    { kind: 'wharf', at: [14, 38.5, 18.5, 46.3], ship: 'scarlet', side: 1 },
  ],
};
/** What a zone's crossed by and what stands out from its shores. */
export const spansOf = (id: ZoneId): Plan[] => [...(BRIDGES[id] ?? []), ...(DOCKS[id] ?? [])];
/** The towns WoW has on the water's edge (Steve 2026-12-30: "The harbour should be within the settlement walls", "Check for other settlements close to water too"; docs/docks.md), by name, each side's alike:
 *  the sides they meet it on, where they have no wall, a stone one's ends running on out into the water round the harbour. `out`: how far (cells) any land left there is dug to water, 3 if
 *  not said; `wade`: a lake's shallows, not deep; `cut`: a bay dug to join it to its lake. */
export interface Front { sides: Side[]; out?: number; wade?: true; cut?: Plan['cut'] }
export const WATERFRONT: Record<string, Front> = {
  'Menethil Harbor': { sides: ['w', 's'], out: 9 }, Southshore: { sides: ['s'], out: 2 }, Lakeshire: { sides: ['s'], wade: true }, Auberdine: { sides: ['w'] }, Theramore: { sides: ['e'], out: 6 }, 'Booty Bay': { sides: ['w'], out: 6 },
  "Grom'gol Base Camp": { sides: ['w'] }, 'Revantusk Village': { sides: ['e'], out: 5 }, 'Shadowprey Village': { sides: ['w'] }, 'Bloodhoof Village': { sides: ['w'], wade: true },
  Nighthaven: { sides: ['s'], wade: true, out: 4, cut: [{ along: [[60, 38], [68, 41], [78, 48]], wide: 9 }] },
  Valgarde: { sides: ['e'], cut: [{ along: [[102, 84], [104.5, 88], [105, 94], [102, 98]], wide: 8, deep: true }] }, 'Vengeance Landing': { sides: ['e'] }, 'Valiance Keep': { sides: ['e'], out: 4 }, "Zabra'jin": { sides: ['w'], out: 5, wade: true }, Garadar: { sides: ['n'], wade: true },
};
/** Ships lying off a shore, at anchor: where (cells of the zone's map), and which way their bows point (degrees, 0 east). */
export const AT_ANCHOR: Partial<Record<ZoneId, { ship: ShipKind; at: [number, number]; turn: number }[]>> = {
  jungle: [{ ship: 'pirate', at: [59, 156.5], turn: 12 }, { ship: 'pirate', at: [73, 151.5], turn: 48 }],
  desert: [{ ship: 'pirate', at: [156.5, 55.5], turn: 40 }],
};

/** How much of a bridge's ends rests on dry ground, at least (m), and how far the gap under it is cut through either side by default. */
export const ASHORE = 4, REACH = 9;

/** A plan as it's laid (`off`: the cell its map's corner is at, metres to a cell `C`). */
export function bridgeOf(p: Plan, off: [number, number], C: number): Bridge {
  const [x0, y0, x1, y1] = p.at, d = Math.hypot(x1 - x0, y1 - y0), { long: longs, ...shape } = KINDS[p.kind], long = longs.reduce((b, l) => (Math.abs(l - d * C) < Math.abs(b - d * C) ? l : b));
  return { kind: p.kind, model: `lm_bridge_${p.kind}_${long}`, x: ((x0 + x1) / 2 + off[0]) * C, z: ((y0 + y1) / 2 + off[1]) * C, dx: (x1 - x0) / d, dz: (y1 - y0) / d, long, ...shape, ...(p.name ? { name: p.name } : {}), ...(p.over ? { over: p.over } : {}), ...(p.ship ? { ship: p.ship, side: p.side ?? 1 } : {}) };
}
/** Where a point is by a bridge: how far along it from its middle, and how far to its side (m). */
export const alongOf = (b: Bridge, x: number, z: number) => ({ t: (x - b.x) * b.dx + (z - b.z) * b.dz, s: (x - b.x) * b.dz - (z - b.z) * b.dx });
/** Where a pier's ship lies: its middle (along the pier, and to its side, m), as long as the pier. */
export const berthOf = (b: Bridge) => { const [long, beam] = SHIPS[b.ship!]; return { t: b.long / 2 + 6 - long / 2, s: b.side! * (b.wide + 0.9 + beam / 2), long, beam }; };
/** One of its ends (-1 the first, 1 the second), `more` m past it. */
export const endOf = (b: Bridge, e: -1 | 1, more = 0): Vec => ({ x: b.x + b.dx * e * (b.long / 2 + more), z: b.z + b.dz * e * (b.long / 2 + more) });
/** How high its deck is `t` m along from its middle (0 at its ends). The same as in the shader (terrain.ts) and the models' script. */
export function deckHeight(b: Pick<Bridge, 'long' | 'rise' | 'ramp' | 'sag' | 'pier'>, t: number) {
  const u = Math.min(1, Math.max(0, t / b.long + 0.5)), e = Math.min(1, (b.pier ? u : Math.min(u, 1 - u)) / b.ramp), q = 4 * u * (1 - u);
  return b.rise * e * (2 - e) - b.sag * q * q;
}
/** The kinds with something over their decks: a model of its own, so it turns to glass over you as anything does. */
export const OVERHEAD = new Set<BridgeKind>(['root', 'titan', 'elfdock']);
/** What stops you along its rails, as rounds this far across from its middle line. */
export const RAIL = { r: 0.4, step: 0.7, out: 0.15 };
