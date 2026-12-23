// Every zone's map: the zones and dungeons laid out from WoW's (data.ts), and other continents' (continents.ts).
import { MAPS as ZONE_MAPS, type ZoneId as MapId } from './data';
import { FAR, type FarId } from './continents';
import type { ZoneMap } from './types';

export type ZoneId = MapId | FarId;
export const MAPS: Record<ZoneId, ZoneMap> = { ...ZONE_MAPS, ...FAR };
