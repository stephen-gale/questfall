// Every zone's map: the zones and dungeons laid out from WoW's (data.ts), the raids, our own designs (raids.ts), and other continents' (continents.ts).
import { MAPS as ZONE_MAPS, type ZoneId as MapId } from './data';
import { FAR, type FarId } from './continents';
import { RAIDS, type RaidId } from './raids';
import type { ZoneMap } from './types';

export type ZoneId = MapId | RaidId | FarId;
export const MAPS: Record<ZoneId, ZoneMap> = { ...ZONE_MAPS, ...RAIDS, ...FAR };
export const RAID_IDS = Object.keys(RAIDS) as RaidId[];
