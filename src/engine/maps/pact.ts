// The zones as each side finds them (Steve 2026-12-24: "Playing as the Horde"; 2026-12-25: "Areas where there is the rival faction,
// e.g. as a horde there should be astrannar in ashenvale - include the settlement / landmark and have the mobs be the relevant
// race(s)"): the same ground, wild mobs and chests, but each lands at his own side's town there, where WoW has it (Hammerfall,
// Tarren Mill, Grom'gol...; the Alliance's Northwatch, Thalanaar, Feathermoon...), and the other side's town stands where
// it does in WoW, whole, held against him by its own people (`rival`), as do its smaller places (`posts`: posts.ts, garrison.ts).
// The neutral towns are the same for both, but for whose beast flies you (`PACT_FLIERS`, peoples.ts). In the Alliance's own
// country, where WoW's Horde has no town, a Horde character has a scouts' camp and no quests.
import type { MarkKind } from '../landmarks';
import { closedTo, type Faction } from '../sides';
import { SETTLEMENT } from '../town';
import { postsIn } from './posts';
import type { ZoneMap } from './types';
import { MAPS, type ZoneId } from './zones';

interface Landing {
  /** Which of the zone's named places it stands on (a camp or hold that's theirs), or its middle, in the map's cells, if WoW's stood elsewhere. */
  at: string | [number, number];
  /** Its name, where it isn't the place's. */
  sett?: string;
  /** A neutral town's: the landmark standing for it, for those who land elsewhere. */
  was?: MarkKind;
  /** No town of theirs in WoW: a scouts' camp in the other side's country, and no quests for them there (Steve 2026-12-25: both sides). */
  scouts?: true;
}
export const PACT_TOWNS: Partial<Record<ZoneId, Landing>> = {
  hillsbrad: { at: 'Tarren Mill' }, arathi: { at: 'Hammerfall' }, alterac: { at: [106, 92], sett: 'Frostwolf Village' },
  hinterlands: { at: [144, 112], sett: 'Revantusk Village' }, plague: { at: 'The Bulwark' }, peaks: { at: [110, 30], sett: 'Flame Crest' },
  moonwood: { at: [130, 78], sett: 'Splintertree Post' }, desolace: { at: 'Shadowprey Village' }, dustwallow: { at: 'Brackenwall Village' },
  cove: { at: 'Valormok' }, felwood: { at: [48, 96], sett: 'Bloodvenom Post', was: 'moonwell' }, jungle: { at: "Grom'gol Base Camp", was: 'piratelanding' },
  borean: { at: 'Warsong Hold' }, howlingfjord: { at: 'Vengeance Landing' }, dragonblight: { at: "Agmar's Hammer" }, grizzly: { at: 'Conquest Hold' }, wintergrasp: { at: 'Warsong Camp', sett: 'Horde Landing' },
  hellfire: { at: 'Thrallmar' }, zangarmarsh: { at: "Zabra'jin", was: 'elftower' }, terokkar: { at: 'Stonebreaker Hold' }, nagrand: { at: 'Garadar' },
  bladesedge: { at: 'Thunderlord Stronghold' }, shadowmoon: { at: 'Shadowmoon Village' },
  plains: { at: "Jerod's Landing", scouts: true }, westfall: { at: 'The Dust Plains', scouts: true }, redridge: { at: 'Three Corners', scouts: true }, haunted: { at: 'The Hushed Bank', scouts: true },
  dunmorogh: { at: 'Misty Pine Refuge', scouts: true }, lochmodan: { at: 'Grizzlepaw Ridge', scouts: true }, wetlands: { at: 'Direforge Hill', scouts: true }, teldrassil: { at: [108, 49], sett: 'The Cleft', scouts: true },
  darkshore: { at: 'The Long Wash', scouts: true }, deadwind: { at: "Ariden's Camp", scouts: true }, blastedlands: { at: 'Garrison Armory', scouts: true },
  azuremyst: { at: 'Moongraze Woods', scouts: true }, bloodmyst: { at: 'Bladewood', scouts: true },
};

/** And where a Alliance character lands in the twelve zones whose own town is the Horde's: the Alliance's fort or camp there in WoW
 *  (`scouts`: it has no town there, only a fort or a dig at most). */
export const CAMPS: Partial<Record<ZoneId, Landing>> = {
  durotar: { at: 'Tiragarde Keep', scouts: true }, barrens: { at: 'Northwatch Hold', scouts: true }, mulgore: { at: "Bael'dun Digsite", scouts: true }, canyons: { at: 'Stonetalon Peak' }, badlands: { at: "Hammertoe's Digsite", scouts: true }, swamp: { at: 'The Harborage' },
  silverpine: { at: 'Ambermill', scouts: true }, tirisfal: { at: 'Nightmare Vale', scouts: true }, thousandneedles: { at: [14, 66], sett: 'Thalanaar' }, forest: { at: 'The Forgotten Coast', sett: 'Feathermoon Stronghold' },
  eversong: { at: 'Goldenbough Pass', scouts: true }, ghostlands: { at: "An'daroth", scouts: true },
};
/** The Horde's towns that are a landmark of their own: that stands, held as its posts are, not a town of huts in its place. */
const HOLDS = new Set<ZoneId>(['arathi', 'dragonblight', 'borean', 'wintergrasp', 'hellfire', 'nagrand', 'terokkar', 'bladesedge', 'shadowmoon']);
/** The other side's town in a zone, for a character of `side`: where it stands, and its name. */
export function rivalTown(k: ZoneId, side: Faction): { at: [number, number]; name: string } | undefined {
  const own = MAPS[k], theirs = PACT_TOWNS[k], camp = CAMPS[k];
  if (side === 'horde' ? theirs && !theirs.was : camp) return { at: own.settle, name: own.sett };
  if (side === 'horde' && camp?.sett) { const m = own.marks.find(m => m[0] === camp.at); return { at: m ? [m[2], m[3]] : camp.at as [number, number], name: camp.sett }; } // (a town of its own, not a landmark that stands already)
  if (side === 'horde' || !theirs || theirs.scouts || HOLDS.has(k)) return undefined;
  const at = typeof theirs.at === 'string' ? own.marks.find(m => m[0] === theirs.at)! : undefined;
  return { at: at ? [at[2], at[3]] : theirs.at as [number, number], name: theirs.sett ?? theirs.at as string };
}

/** How far mobs' spots and chests stand from a town's middle, in cells: its yard and two more. */
const WIDE = SETTLEMENT.wide / 8 + 2.5, DEEP = SETTLEMENT.deep / 8 + 2.5;
/** Icecrown Citadel's two gunships, each where the other stands for the Alliance. */
const OVER_THE_WAY: Record<string, [string, MarkKind]> = { 'The Skybreaker': ["Orgrim's Hammer", 'dg_icc_gunship'], "Orgrim's Hammer": ['The Skybreaker', 'dg_icc_skybreaker'] };
const made = new Map<string, ZoneMap>();
/** A zone's map, as a side finds it. */
export function mapFor(k: ZoneId, side: Faction): ZoneMap {
  const own = MAPS[k], town = (side === 'horde' ? PACT_TOWNS : CAMPS)[k], rival = rivalTown(k, side), posts = postsIn(k, side);
  if (k === 'icecrowncitadel' && side === 'horde') { // (each on his own side's ship, the other side's over the way)
    let map = made.get('horde:icc'); if (!map) made.set('horde:icc', map = { ...own, marks: own.marks.map(([n, m, x, y]) => { const to = OVER_THE_WAY[n]; return to ? [...to, x, y] : [n, m, x, y]; }) });
    return map;
  }
  if (!town && !rival && !posts.length) return own;
  const id = `${side}:${k}`, hit = made.get(id); if (hit) return hit;
  const stood = town && typeof town.at === 'string' ? own.marks.find(m => m[0] === town.at) : undefined;
  const settle: [number, number] = !town ? own.settle : stood ? [stood[2], stood[3]] : (town.at as [number, number]);
  // (Whatever stood in a town's yard goes straight out to its edge.)
  const out = (from: [number, number]) => ([x, y]: [number, number]): [number, number] => {
    const dx = x + 0.5 - from[0], dy = y + 0.5 - from[1], f = Math.max(Math.abs(dx) / WIDE, Math.abs(dy) / DEEP);
    if (f >= 1) return [x, y];
    const g = 1 / Math.max(f, 0.05), at = (mid: number, d: number, n: number) => Math.max(2, Math.min(n - 3, Math.floor(mid + (f < 0.05 ? DEEP : d * g))));
    return [at(from[0], dx, own.w), at(from[1], dy, own.h)];
  };
  const clear = (p: [number, number]) => { for (const c of [...(town ? [settle] : []), ...(rival ? [rival.at] : [])]) p = out(c)(p); return p; };
  // (A hold of theirs goes by the name they give it: Wintergrasp's landing.)
  const theirs = side === 'alliance' && !rival ? PACT_TOWNS[k] : undefined, called = (n: string) => (theirs?.sett && !theirs.was && n === theirs.at ? theirs.sett : n);
  const marks: ZoneMap['marks'] = own.marks.filter(m => m !== stood && m[0] !== town?.sett && m[0] !== rival?.name && !(rival && m[2] === rival.at[0] && m[3] === rival.at[1])).map(([n, ...m]) => [called(n), ...m]);
  if (rival) marks.push([rival.name, '', ...rival.at]); // (its name for the map: the town itself is laid out as his own is)
  else if (town) marks.push([own.sett, town.was!, ...own.settle]);
  const map: ZoneMap = { ...own, sett: town ? town.sett ?? (town.at as string) : own.sett, settle, marks, ...(rival ? { rival } : {}), ...(posts.length ? { posts: posts.map(p => ({ ...p, at: called(p.at) })) } : {}),
    pockets: own.pockets.map(([mob, tier, lone, homes]) => [mob, tier, lone, homes.map(clear)]), ...(own.bands ? { bands: own.bands.map(([mob, tier, spots]): [typeof mob, number, typeof spots] => [mob, tier, spots.map(clear)]) } : {}), chests: own.chests.map(clear) };
  made.set(id, map);
  return map;
}
/** Whether a side is given quests for a zone: neither is where only the other has a town (Steve 2026-12-25: as WoW, both ways). */
/** Whether a side never goes there: a zone it has no quests in (nor flights to: `flights`), or the dungeon in the other's capital. */
export const offLimits = (k: string, side: Faction | undefined) => !!side && (!questsFor(k, side) || closedTo(k, side));
export const questsFor = (k: string, side: Faction) => !(side === 'horde' ? PACT_TOWNS : CAMPS)[k as ZoneId]?.scouts;
