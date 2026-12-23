// Every zone's map: the zones and dungeons laid out from WoW's (data.ts), and the raids, our own designs (raids.ts).
import { MAPS as ZONE_MAPS, type ZoneId as MapId } from './data';
import { RAIDS, type RaidId } from './raids';
import type { ZoneMap } from './types';

export type ZoneId = MapId | RaidId;
export const MAPS: Record<ZoneId, ZoneMap> = { ...ZONE_MAPS, ...RAIDS };
export const RAID_IDS = Object.keys(RAIDS) as RaidId[];
