// How each settlement lies about its middle, loosely as its WoW town does (Steve, 2026-12-26: "Ensure the layout of the settlement still
// loosely adheres to the wow original"): which way from the middle its flight master, its inn (our first house or hall) and its smithy, church or
// second hall stand, north up as on the map. The middle itself is an open green, so nobody flies in to find himself shut in by houses.

export type Way = 'n' | 'ne' | 'e' | 'se' | 's' | 'sw' | 'w' | 'nw';
/** The flight master's side, the inn's, and the smithy's or great building's (where WoW's town has one to go by). */
export interface Lie { fly: Way; inn?: Way; hall?: Way }
/** A step that way. */
export const WAY: Record<Way, { x: number; z: number }> = { n: { x: 0, z: -1 }, ne: { x: 1, z: -1 }, e: { x: 1, z: 0 }, se: { x: 1, z: 1 }, s: { x: 0, z: 1 }, sw: { x: -1, z: 1 }, w: { x: -1, z: 0 }, nw: { x: -1, z: -1 } };

/** The open ground in the middle of every settlement, from its middle (m): no building, tree or solid thing on it but the quest board, the flight
 *  master and what the town has for its heart. Deeper to the south, where whatever stands hides what's behind it from the camera. */
export const GREEN = { x: 9, n: 5.5, s: 7.5 };
/** Room to walk between any two buildings, and round anything else solid (m); how clear it is about where you land; and how wide the way
 *  from there to the middle and out along the streets. */
export const WAYS = { apart: 2.4, round: 1.6, land: 3.2, out: 1.7 };

const l = (fly: Way, inn?: Way, hall?: Way): Lie => ({ fly, inn, hall });
/** A zone's own town (settlements.ts, SETTLES). */
export const LIES: Record<string, Lie> = {
  plains: l('nw', 'e', 'w'), westfall: l('se', 'w', 'n'), redridge: l('s', 'nw', 'n'), haunted: l('e', 'n', 'w'), dunmorogh: l('e', 'ne', 'w'), lochmodan: l('sw', 'ne', 'n'),
  wetlands: l('w', 'se', 'n'), arathi: l('w', 'ne'), hillsbrad: l('nw', 'e', 'sw'), alterac: l('w'), plague: l('w'), hinterlands: l('sw', 'ne', 'n'), epl: l('e', 'ne', 'n'),
  searinggorge: l('s', 'n', 'ne'), peaks: l('e'), blastedlands: l('se', 'n', 'nw'), jungle: l('s', 'w', 'ne'), teldrassil: l('n', 'w', 'e'), darkshore: l('sw', 'w', 'ne'),
  moonwood: l('nw', 'e', 's'), desolace: l('sw', 'ne'), dustwallow: l('se', 'n', 'w'), desert: l('sw', 'e', 'n'), crater: l('e', 'nw'), silithus: l('n', 'se', 'e'), cove: l('w'),
  felwood: l('se'), snow: l('ne', 's', 'w'), moonglade: l('s', 'n', 'ne'), deadwind: l('w'),
  // The Horde's.
  durotar: l('se', 'w', 'n'), barrens: l('sw', 'e', 'nw'), mulgore: l('ne', 's', 'w'), canyons: l('nw', 'se'), thousandneedles: l('n', 'se'), forest: l('ne', 'sw', 'w'), tirisfal: l('w', 'e', 'n'),
  silverpine: l('e', 'w', 'n'), badlands: l('ne', 'sw', 'w'), swamp: l('ne', 's', 'n'), eversong: l('w', 'e', 'n'), ghostlands: l('nw', 'e', 'n'), azuremyst: l('e', 'n', 'sw'), bloodmyst: l('ne', 'sw', 'n'), enclave: l('e', 'n', 'w'),
  // Outland's and Northrend's.
  hellfire: l('n', 'sw', 'e'), zangarmarsh: l('w', 'n'), terokkar: l('se', 'nw'), nagrand: l('ne', 's'), bladesedge: l('ne', 'sw', 'se'), netherstorm: l('e', 'w', 'n'), shadowmoon: l('ne', 's', 'n'),
  borean: l('e', 's', 'nw'), howlingfjord: l('e', 'w', 'n'), dragonblight: l('w', 's', 'e'), grizzly: l('w', 'se', 'ne'), zuldrak: l('ne', 's', 'n'), sholazar: l('w', 'e'), stormpeaks: l('nw', 's', 'e'), icecrown: l('e', 'w'), crystalsong: l('se', 'nw'), wintergrasp: l('se', 'n'),
};
/** The Horde's own in the zones where the Alliance has another (maps/pact.ts). */
export const PACT_LIES: Record<string, Lie> = {
  hillsbrad: l('w', 'e', 'ne'), arathi: l('w', 'ne', 'n'), hinterlands: l('e', 'w', 'nw'), alterac: l('e', 'n', 'w'), peaks: l('se', 'n'), plague: l('e', 'n', 'w'), moonwood: l('sw', 'ne', 'n'), desolace: l('sw', 'ne', 'n'), dustwallow: l('nw', 'e', 'n'),
  cove: l('e', 'n'), felwood: l('s', 'n'), jungle: l('e', 'w', 'n'), hellfire: l('n', 'se', 'w'), zangarmarsh: l('e', 'w', 'n'), terokkar: l('ne', 's', 'n'), nagrand: l('e', 'w', 'n'), bladesedge: l('nw', 'se', 'n'), shadowmoon: l('s', 'n', 'ne'),
  borean: l('nw', 'e', 'n'), howlingfjord: l('w', 'e', 'n'), dragonblight: l('ne', 'e', 'w'), grizzly: l('e', 'w', 'n'), wintergrasp: l('e', 'n'),
};
/** The Alliance's in the Horde's country that WoW has towns for. */
export const CAMP_LIES: Record<string, Lie> = { canyons: l('e', 'w'), swamp: l('w', 'n'), thousandneedles: l('e', 'w'), forest: l('w', 'ne', 'n') };
