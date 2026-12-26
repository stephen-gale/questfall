// Continents beyond the first (Steve, 2026-12-23): their zones are zones like any other, reached by gryphon, but every one
// (and the raids) is level FAR_LEVEL and only offers quests from there. With them, the old continents' zones added since: the blood elves' and
// draenei's (newlands.ts), at levels of their own (ZONE_LEVEL, tuning.ts). To add a zone: its id in FarId, its row in FAR, and its id on the
// END of FAR_ORDER (a zone's seed comes from its place there, so the order never changes once shipped).
import { NEWLANDS, type NewlandsId } from './newlands';
import { NORTHREND, type NorthrendId } from './northrend';
import { OUTLAND, type OutlandId } from './outland';
import { RAIDS, type RaidsId } from './raids';
import type { ZoneMap } from './types';

/** A far zone's map, which continent it's on and where it lies in the world (WORLD_AT's scale: only for the gryphon's way). */
export interface FarZone extends ZoneMap { continent: string; at: [number, number] }
export const FAR_LEVEL = 60;

export type FarId = NorthrendId | OutlandId | RaidsId | NewlandsId;
export const FAR: Record<FarId, FarZone> = { ...NORTHREND, ...OUTLAND, ...RAIDS, ...NEWLANDS };
export const FAR_ORDER: FarId[] = [
  'borean', 'howlingfjord', 'dragonblight', 'grizzly', 'zuldrak', 'sholazar', 'stormpeaks', 'icecrown', 'crystalsong', 'wintergrasp',
  'hellfire', 'zangarmarsh', 'terokkar', 'nagrand', 'bladesedge', 'netherstorm', 'shadowmoon',
  // Outland's dungeons (the Caverns of Time's two and the Magisters' Terrace with them).
  'ramparts', 'bloodfurnace', 'shatteredhalls', 'slavepens', 'underbog', 'steamvault', 'manatombs', 'auchenai',
  'sethekk', 'shadowlab', 'oldhillsbrad', 'blackmorass', 'mechanar', 'botanica', 'arcatraz', 'magisters',
  // Northrend's dungeons (the Caverns of Time's Stratholme and the Tournament's coliseum with them).
  'utgardekeep', 'utgardepinnacle', 'nexus', 'oculus', 'azjolnerub', 'ahnkahet', 'draktharon', 'violethold',
  'gundrak', 'hallsofstone', 'hallsoflightning', 'culling', 'trialchampion', 'forgeofsouls', 'pitofsaron', 'hallsofreflection',
  // The old world's raids.
  'moltencore', 'blackwinglair', 'onyxiaslair', 'zulgurub', 'ahnruins', 'ahntemple', 'naxxramas',
  // Outland's.
  'karazhan', 'gruulslair', 'magtheridonslair', 'serpentshrine', 'tempestkeep', 'hyjalsummit', 'blacktemple', 'zulaman', 'sunwell',
  // Northrend's.
  'obsidiansanctum', 'eyeofeternity', 'archavon', 'rubysanctum', 'ulduar', 'trialcrusader', 'icecrowncitadel',
  // The blood elves' and the draenei's (2026-12-26).
  'eversong', 'ghostlands', 'azuremyst', 'bloodmyst',
  // Where Death Knights begin.
  'enclave',
];
/** Whether a zone is on another continent, or a raid: at the level cap, and nothing to do below it. */
export const isFar = (k: string) => k in FAR && !(k in NEWLANDS);

/** Something for each far zone, by its id. */
export const eachFar = <T>(f: (z: FarZone) => T) => Object.fromEntries(Object.entries<FarZone>(FAR).map(([k, z]) => [k, f(z)])) as Record<FarId, T>;
