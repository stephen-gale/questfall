// Place names (Steve, 2026-12-23: "as close as possible to the wow original. A small spelling or word change if needed"):
// each zone's and its settlement's come with its map (maps/data.ts, written in scripts/wow-maps). Only your city has a
// name of its own (town.ts).
import { mapFor } from './maps/pact';
import { MAPS, type ZoneId } from './maps/zones';
import type { Faction } from './sides';

const from = <T>(f: (k: ZoneId) => T) => Object.fromEntries((Object.keys(MAPS) as ZoneId[]).map(k => [k, f(k)])) as Record<ZoneId, T>;

/** Each zone's name. */
export const BIOME_LABEL: Record<ZoneId | 'town' | 'settlement', string> = { ...from(k => MAPS[k].name), town: 'City', settlement: 'Settlement' };
/** The settlement where you land in each zone (a dungeon's: the camp at its way in). */
export const SETTLEMENT_NAME: Record<ZoneId, string> = from(k => MAPS[k].sett);
/** And as a side finds it (maps/pact.ts). */
export const settlementName = (k: string, side: Faction): string | undefined => (k in MAPS ? mapFor(k as ZoneId, side).sett : undefined);
