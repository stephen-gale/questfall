// The zones as a Blood Pact character finds them (Steve 2026-12-24: "Playing as the Horde"): the same ground, mobs, roads and
// chests, but he lands at the Blood Pact's own town there, where WoW's Horde has it (Hammerfell, Tarrens Mill, Grom'gol...),
// and the Commonwealth's town is one more place on the map, as his is to them. The ten zones whose town was the Horde's
// already (Razor Hills, the Crossroad...) are the same for both, and so are the neutral towns, but for whose beast flies you
// (`HORDE_FLIERS`, peoples.ts). In the Commonwealth's own country, where WoW's Horde has no town, he has a scouts' camp and no quests.
import type { MarkKind } from '../landmarks';
import type { Faction } from '../sides';
import { SETTLEMENT } from '../town';
import type { ZoneMap } from './types';
import { MAPS, type ZoneId } from './zones';

interface PactTown {
  /** Which of the zone's named places it stands on (a camp or hold that's his), or its middle, in the map's cells, if WoW's stood elsewhere. */
  at: string | [number, number];
  /** Its name, where it isn't the place's. */
  sett?: string;
  /** What stands where the Commonwealth's town was. */
  was: MarkKind | '';
  /** No town of his in WoW: a scouts' camp in the Commonwealth's country, which no quests are given for. */
  scouts?: true;
}
export const PACT_TOWNS: Partial<Record<ZoneId, PactTown>> = {
  hillsbrad: { at: 'Tarrens Mill', was: 'homestead' }, arathi: { at: 'Hammerfell', was: 'tower' }, alterac: { at: [106, 92], sett: 'Frostwolf Camp', was: 'watchpost' },
  hinterlands: { at: [140, 112], sett: 'Revantusk Hamlet', was: 'tower' }, plague: { at: 'The West Bulwark', was: 'watchpost' }, peaks: { at: [110, 30], sett: 'Flame Crests', was: 'watchpost' },
  moonwood: { at: [130, 78], sett: 'Splintertree Camp', was: 'sentineltower' }, desolace: { at: 'Shadowprey Hamlet', was: 'sentineltower' }, dustwallow: { at: 'Brackenwall Hamlet', was: 'tower' },
  cove: { at: 'Valormoq', was: 'sentineltower' }, felwood: { at: [48, 96], sett: 'Bloodvenom Camp', was: 'moonwell' }, jungle: { at: "Grom'gol Camp", was: 'piratelanding' },
  borean: { at: 'Warsong Fortress', was: 'seafort' }, howlingfjord: { at: 'Vengeance Landings', was: 'seafort' }, dragonblight: { at: "Agmar's Hammers", was: 'tower' }, grizzly: { at: 'Conquest Holds', was: 'loglodge' }, wintergrasp: { at: 'Horde Landings', sett: 'Blood Pact Landing', was: 'watchpost' },
  hellfire: { at: 'Thrallmarr', was: 'tower' }, zangarmarsh: { at: "Zabra'jinn", was: 'elftower' }, terokkar: { at: 'Stonebreaker Holds', was: 'elftower' }, nagrand: { at: 'Garadarr', was: 'draeneitemple' },
  bladesedge: { at: 'Thunderlord Strongholds', was: 'sentineltower' }, shadowmoon: { at: 'Shadowmoon Hamlet', was: 'dwarfgate' },
  plains: { at: "Jerrod's Landing", was: 'homestead', scouts: true }, westfall: { at: 'The Dust Plain', was: 'tower', scouts: true }, redridge: { at: 'Three Corner', was: 'homestead', scouts: true }, haunted: { at: 'The Hushed Banks', was: 'homestead', scouts: true },
  dunmorogh: { at: 'Misty Pine Refuges', was: 'cabin', scouts: true }, lochmodan: { at: 'Grizzlepaw Ridges', was: 'cabin', scouts: true }, wetlands: { at: 'Direforge Hills', was: 'lighthouse', scouts: true }, teldrassil: { at: [108, 49], sett: 'The Cleft', was: 'sentineltower', scouts: true },
  darkshore: { at: 'The Long Wash', was: 'sentineltower', scouts: true }, deadwind: { at: "Ariden's Camp", was: 'watchpost', scouts: true }, blastedlands: { at: 'Garrison Armouries', was: 'tower', scouts: true },
};

/** How far mobs' spots and chests stand from a town's middle, in cells: its yard and two more. */
const WIDE = SETTLEMENT.wide / 8 + 2.5, DEEP = SETTLEMENT.deep / 8 + 2.5;
const made = new Map<ZoneId, ZoneMap>();
/** A zone's map, as a side finds it. */
export function mapFor(k: ZoneId, side: Faction): ZoneMap {
  const own = MAPS[k], town = side === 'horde' ? PACT_TOWNS[k] : undefined;
  if (!town) return own;
  const hit = made.get(k); if (hit) return hit;
  const stood = typeof town.at === 'string' ? own.marks.find(m => m[0] === town.at) : undefined;
  const settle: [number, number] = stood ? [stood[2], stood[3]] : (town.at as [number, number]);
  // (Whatever stood in the new town's yard goes straight out to its edge.)
  const out = ([x, y]: [number, number]): [number, number] => {
    const dx = x + 0.5 - settle[0], dy = y + 0.5 - settle[1], f = Math.max(Math.abs(dx) / WIDE, Math.abs(dy) / DEEP);
    if (f >= 1) return [x, y];
    const g = 1 / Math.max(f, 0.05), at = (mid: number, d: number, n: number) => Math.max(2, Math.min(n - 3, Math.floor(mid + (f < 0.05 ? DEEP : d * g))));
    return [at(settle[0], dx, own.w), at(settle[1], dy, own.h)];
  };
  const map: ZoneMap = {
    ...own, sett: town.sett ?? (town.at as string), settle,
    marks: [...own.marks.filter(m => m !== stood && m[0] !== town.sett), [own.sett, town.was, own.settle[0], own.settle[1]]],
    pockets: own.pockets.map(([mob, tier, lone, homes]) => [mob, tier, lone, homes.map(out)]), chests: own.chests.map(out),
  };
  made.set(k, map);
  return map;
}
/** Whether a side is given quests for a zone: the Blood Pact isn't, in the Commonwealth's own country. */
export const questsFor = (k: string, side: Faction) => side === 'alliance' || !PACT_TOWNS[k as ZoneId]?.scouts;
