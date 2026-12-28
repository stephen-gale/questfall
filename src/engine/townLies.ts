// How each settlement lies about its middle, loosely as its WoW town does (Steve, 2026-12-26: "Ensure the layout of the settlement still
// loosely adheres to the wow original"): which way from the middle its flight master, its inn (our first house or hall) and its smithy, church or
// second hall stand, north up as on the map. The middle itself is an open green, so nobody flies in to find himself shut in by houses.
// The flight masters' sides are measured from WoW's own spawns, his against the rest of the town's people and furniture (Steve 2026-12-28:
// "similar to where they are in their wow equivalent"; docs/flight-masters.md); one who stands outside his town in WoW is on that side of ours, inside.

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

/** How far out from the middle a settlement's flight master stands on his side (m): by the town's edge, as WoW's do (Steve 2026-12-28), never outside it. */
export const FLY_OUT = { x: 15.5, z: 9.5 };

const l = (fly: Way, inn?: Way, hall?: Way): Lie => ({ fly, inn, hall });
/** A zone's own town (settlements.ts, SETTLES). */
export const LIES: Record<string, Lie> = {
  plains: l('nw', 'e', 'w'), westfall: l('e', 'w', 'n'), redridge: l('se', 'nw', 'n'), haunted: l('ne', 'n', 'w'), dunmorogh: l('e', 'ne', 'w'), lochmodan: l('sw', 'ne', 'n'),
  wetlands: l('w', 'se', 'n'), arathi: l('nw', 'ne'), hillsbrad: l('n', 'e', 'sw'), alterac: l('s'), plague: l('s'), hinterlands: l('w', 'ne', 'n'), epl: l('e', 'ne', 'n'),
  searinggorge: l('s', 'n', 'ne'), peaks: l('nw'), blastedlands: l('s', 'n', 'nw'), jungle: l('s', 'w', 'ne'), teldrassil: l('n', 'w', 'e'), darkshore: l('sw', 'w', 'ne'),
  moonwood: l('nw', 'e', 's'), desolace: l('sw', 'ne'), dustwallow: l('se', 'n', 'w'), desert: l('sw', 'e', 'n'), crater: l('ne', 'nw'), silithus: l('n', 'se', 'e'), cove: l('n'),
  felwood: l('se'), snow: l('ne', 's', 'w'), moonglade: l('s', 'n', 'ne'), deadwind: l('w'),
  // The Horde's.
  durotar: l('se', 'w', 'n'), barrens: l('w', 'e', 'nw'), mulgore: l('w', 's', 'n'), canyons: l('w', 'se'), thousandneedles: l('n', 'se'), forest: l('s', 'sw', 'w'), tirisfal: l('w', 'n', 'ne'),
  silverpine: l('se', 'w', 'n'), badlands: l('n', 'sw', 'w'), swamp: l('s', 'sw', 'n'), eversong: l('w', 'e', 'n'), ghostlands: l('nw', 'e', 'n'), azuremyst: l('e', 'n', 'sw'), bloodmyst: l('ne', 'sw', 'n'), enclave: l('se', 'n', 'w'),
  // Outland's and Northrend's.
  hellfire: l('n', 'sw', 'e'), zangarmarsh: l('w', 'n'), terokkar: l('e', 'nw'), nagrand: l('s', 'se'), bladesedge: l('n', 'sw', 'se'), netherstorm: l('e', 'w', 'n'), shadowmoon: l('e', 's', 'n'),
  borean: l('ne', 's', 'nw'), howlingfjord: l('s', 'w', 'n'), dragonblight: l('nw', 's', 'e'), grizzly: l('nw', 'se', 'ne'), zuldrak: l('ne', 's', 'n'), sholazar: l('e', 'w'), stormpeaks: l('n', 's', 'e'), icecrown: l('se', 'w'), crystalsong: l('e', 'nw'), wintergrasp: l('e', 'n'),
};
/** The Horde's own in the zones where the Alliance has another (maps/pact.ts). */
export const PACT_LIES: Record<string, Lie> = {
  hillsbrad: l('nw', 'e', 'ne'), arathi: l('nw', 'e', 'n'), hinterlands: l('e', 'w', 'nw'), alterac: l('e', 'n', 'w'), peaks: l('se', 'n'), plague: l('e', 'n', 'w'), moonwood: l('s', 'ne', 'n'), desolace: l('sw', 'ne', 'n'), dustwallow: l('sw', 'e', 'n'),
  cove: l('n', 'w'), felwood: l('s', 'n'), jungle: l('se', 'w', 'n'), hellfire: l('ne', 'se', 'w'), zangarmarsh: l('se', 'w', 'n'), terokkar: l('n', 's', 'nw'), nagrand: l('e', 'w', 'n'), bladesedge: l('n', 'se', 'nw'), shadowmoon: l('s', 'n', 'ne'),
  borean: l('nw', 'e', 'n'), howlingfjord: l('se', 'e', 'n'), dragonblight: l('ne', 'e', 'w'), grizzly: l('s', 'w', 'n'), wintergrasp: l('e', 'n'),
};
/** The Alliance's in the Horde's country that WoW has towns for. */
export const CAMP_LIES: Record<string, Lie> = { canyons: l('e', 'w'), swamp: l('w', 'n'), thousandneedles: l('ne', 'w'), forest: l('nw', 'ne', 'n') };
/** Where the Horde's own flight master stands in a town both sides share, WoW having one for each. */
export const SHARED_FLY: Record<string, Way> = { desert: 'n', silithus: 'nw', snow: 'nw', moonglade: 'sw', searinggorge: 'sw', epl: 'nw' };
