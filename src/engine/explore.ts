// Exploring a wild zone (Steve, 2026-12-16: "like in WoW, you have to visit a place for it to show on the map"): each
// of its map's named places (maps/data.ts: WoW's own subzones there) is one, reaching as far as the ground nearer to it
// than to any other. You land with only the settlement known; walking into another shows it on the map and gives its
// discovery XP (DISCOVER in tuning.ts). Every place found: the zone explored.
//
// Pure: no DOM, no randomness.
import type { Vec } from './types';
import { CELL, type Zone } from './world';

/** A place: its name and its middle (m). */
export interface Place { name: string; x: number; z: number }

/** How far past a zone's box still counts as the place nearest (walking out through a pass). */
const PAST = 8;

/** A wild zone's places (none in the city), in the map's order: their places in this list are what's kept as found. */
export const placesOf = (z: Zone): Place[] => (z.kind === 'town' ? [] : z.dungeons[0]?.places ?? []);

/** Which place a point is in (its index in `placesOf`), or -1 (the city, or off the zone's map). */
export function placeAt(z: Zone, p: Vec): number {
  const b = z.dungeons[0]?.box;
  if (!b || p.x < b.cx0 * CELL - PAST || p.x > (b.cx1 + 1) * CELL + PAST || p.z < b.cz0 * CELL - PAST || p.z > (b.cz1 + 1) * CELL + PAST) return -1;
  let best = -1, bd = Infinity;
  placesOf(z).forEach((q, i) => { const d = Math.hypot(q.x - p.x, q.z - p.z); if (d < bd) { bd = d; best = i; } });
  return best;
}

/** The place you land in (the flight master's): known from the start. */
export const landingPlace = (z: Zone) => placeAt(z, z.flight.at);
