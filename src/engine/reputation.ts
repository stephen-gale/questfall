// Reputations (Steve 2026-12-24): how well each of WoW's factions
// thinks of you. REPUTATION.on (tuning.ts) false takes them out. Nothing to hand in, wear, buy or collect: a zone's quests and
// a dungeon's mobs and bosses earn it with whoever's place it is, it never falls, and a new
// standing brings only its achievements and, Exalted, a title (Steve). Which factions there are, what each looks like in WoW and why each has the places it has: docs/reputations.md.
import { REPUTATION } from './tuning';
import type { Faction } from './sides';
import type { Recent } from './types';
import type { WildKind, ZoneKind } from './world';

export type Era = 'old' | 'outland' | 'northrend';
/** `places`: the zones whose quests, and the dungeons and raids whose mobs, earn it. `side`: only that side's characters know it (none: both). */
export interface Rep { name: string; era: Era; places: readonly WildKind[]; side?: Faction }
const F = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places });
const A = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places, side: 'alliance' });
/** The Horde's: the places are its own towns' in lands both sides have a town in (HORDE_LANDS), and the dungeons beside them. */
const H = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places, side: 'horde' });

/** In WoW's own order: the cities, the old world's others as you come to them, then Outland's and Northrend's. */
export const REPS = {
  kingsreach: F('old', 'Stormwind', 'plains', 'westfall', 'redridge', 'haunted', 'hillsbrad', 'dustwallow', 'blastedlands', 'peaks', 'cave', 'stockade', 'sunkentemple', 'lowerblackrock', 'upperblackrock', 'onyxiaslair', 'blackwinglair'),
  ironforge: F('old', 'Ironforge', 'dunmorogh', 'lochmodan', 'wetlands', 'uldaman'),
  gnomeregan: F('old', 'Gnomeregan Exiles', 'gnomeregan'),
  darnassus: F('old', 'Darnassus', 'teldrassil', 'darkshore', 'moonwood', 'desolace', 'cove', 'blackfathom'),
  orgrimmar: F('old', 'Orgrimmar', 'durotar', 'barrens', 'canyons', 'badlands', 'swamp', 'ragefire'),
  thunderbluff: F('old', 'Thunder Bluff', 'mulgore', 'thousandneedles', 'forest', 'wailingcaverns', 'razorfenkraul', 'razorfendowns'),
  undercity: F('old', 'Undercity', 'tirisfal', 'silverpine', 'shadowfang', 'scarletgraveyard', 'scarletlibrary', 'scarletarmoury', 'scarletcathedral'),
  silvermoon: H('old', 'Silvermoon City', 'eversong'),
  tranquillien: H('old', 'Tranquillien', 'ghostlands'),
  exodar: A('old', 'Exodar', 'azuremyst', 'bloodmyst'),
  arathor: A('old', 'The League of Arathor', 'arathi'),
  stormpike: A('old', 'Stormpike Guard', 'alterac'),
  wildhammer: A('old', 'Wildhammer Clan', 'hinterlands'),
  steamwheedle: F('old', 'Steamwheedle Cartel', 'jungle', 'desert', 'crater', 'snow', 'zulfarak'),
  timbermaw: F('old', 'Timbermaw Hold', 'felwood'),
  thorium: F('old', 'Thorium Brotherhood', 'searinggorge', 'blackrockdepths'),
  argentdawn: F('old', 'Argent Dawn', 'plague', 'epl', 'crypt', 'stratholmeliving', 'stratholmedead', 'naxxramas'),
  cenarion: F('old', 'Cenarion Circle', 'moonglade', 'silithus', 'maraudon', 'ahnruins'),
  shendralar: F('old', 'Shen\'dralar', 'diremauleast', 'diremaulwest', 'diremaulnorth'),
  hydraxian: F('old', 'Hydraxian Waterlords', 'moltencore'),
  zandalar: F('old', 'Zandalar Tribe', 'zulgurub'),
  nozdormu: F('old', 'Brood of Nozdormu', 'ahntemple'),
  violeteye: F('old', 'The Violet Eye', 'deadwind', 'karazhan'),
  honorhold: A('outland', 'Honor Hold', 'hellfire', 'ramparts', 'bloodfurnace', 'shatteredhalls', 'magtheridonslair'),
  expedition: F('outland', 'Cenarion Expedition', 'zangarmarsh', 'slavepens', 'steamvault', 'serpentshrine'),
  sporeggar: F('outland', 'Sporeggar', 'underbog'),
  lowercity: F('outland', 'Lower City', 'terokkar', 'auchenai', 'sethekk', 'shadowlab'),
  consortium: F('outland', 'The Consortium', 'netherstorm', 'manatombs'),
  kurenai: A('outland', 'Kurenai', 'nagrand'),
  ogrila: F('outland', 'Ogri\'la', 'bladesedge', 'gruulslair'),
  shatar: F('outland', 'The Sha\'tar', 'mechanar', 'botanica', 'arcatraz', 'tempestkeep'),
  keepers: F('outland', 'Keepers of Time', 'oldhillsbrad', 'blackmorass', 'culling'),
  scale: F('outland', 'The Scale of the Sands', 'hyjalsummit'),
  netherwing: F('outland', 'Netherwing', 'shadowmoon'),
  ashtongue: F('outland', 'Ashtongue Deathsworn', 'blacktemple'),
  shatteredsun: F('outland', 'Shattered Sun Offensive', 'magisters', 'sunwell'),
  valiance: A('northrend', 'Valiance Expedition', 'borean', 'howlingfjord', 'grizzly', 'wintergrasp', 'utgardekeep', 'utgardepinnacle', 'archavon'),
  explorers: F('northrend', 'Explorers\' League', 'hallsofstone', 'hallsoflightning', 'ulduar'),
  wyrmrest: F('northrend', 'The Wyrmrest Accord', 'dragonblight', 'oculus', 'obsidiansanctum', 'eyeofeternity', 'rubysanctum'),
  kirintor: F('northrend', 'Kirin Tor', 'crystalsong', 'nexus', 'violethold'),
  argentcrusade: F('northrend', 'Argent Crusade', 'zuldrak', 'draktharon', 'gundrak', 'trialchampion', 'trialcrusader'),
  oracles: F('northrend', 'The Oracles', 'sholazar'),
  hodir: F('northrend', 'The Sons of Hodir', 'stormpeaks'),
  ebonblade: F('northrend', 'Knights of the Ebon Blade', 'enclave', 'icecrown', 'azjolnerub', 'ahnkahet', 'forgeofsouls', 'pitofsaron', 'hallsofreflection'),
  ashenverdict: F('northrend', 'The Ashen Verdict', 'icecrowncitadel'),
  // The Horde's own, for when it's played (sides.ts). Where a place is another's too, this is whose it is to them.
  darkspear: H('old', 'Darkspear Trolls', 'jungle', 'hinterlands', 'desolace'),
  defilers: H('old', 'The Defilers', 'arathi'),
  frostwolf: H('old', 'Frostwolf Clan', 'alterac'),
  thrallmar: H('outland', 'Thrallmar', 'hellfire', 'ramparts', 'bloodfurnace', 'shatteredhalls', 'magtheridonslair'),
  maghar: H('outland', 'The Mag\'har', 'nagrand'),
  warsong: H('northrend', 'Warsong Offensive', 'borean', 'howlingfjord', 'grizzly', 'wintergrasp', 'utgardekeep', 'utgardepinnacle', 'archavon'),
} satisfies Record<string, Rep>;
export type RepId = keyof typeof REPS;
export const REP_IDS = Object.keys(REPS) as RepId[];
export const repOf = (id: RepId): Rep => REPS[id];
export const isRep = (id: unknown): id is RepId => typeof id === 'string' && Object.hasOwn(REPS, id);
/** The places WoW gives to no one, so nor do we. */
export const NO_ONES: readonly WildKind[] = ['zulaman'];
/** Whose the places are to the Horde that are a side's own city's to the Alliance: its town there, or its city's word on it. */
const HORDE_LANDS: Partial<Record<RepId, readonly WildKind[]>> = {
  undercity: ['hillsbrad'],
  orgrimmar: ['dustwallow', 'moonwood', 'cove', 'peaks', 'blastedlands', 'cave', 'stockade', 'sunkentemple', 'lowerblackrock', 'upperblackrock', 'onyxiaslair', 'blackwinglair', 'gnomeregan', 'uldaman'],
  thunderbluff: ['blackfathom'],
};
const whose = (list: [RepId, readonly WildKind[]][]) => list.flatMap(([id, ks]) => ks.map((k): [ZoneKind, RepId] => [k, id]));
/** The factions a side's characters can know. */
export const repsOf = (side: Faction): RepId[] => REP_IDS.filter(id => (REPS[id] as Rep).side === undefined || (REPS[id] as Rep).side === side);
const SHARED = whose(repsOf('alliance').map(id => [id, REPS[id].places]));
const WHOSE: Record<Faction, Map<ZoneKind, RepId>> = {
  alliance: new Map(SHARED),
  horde: new Map([...SHARED, ...whose(REP_IDS.filter(id => (REPS[id] as Rep).side === 'horde').map(id => [id, REPS[id].places])), ...whose(Object.entries(HORDE_LANDS) as [RepId, readonly WildKind[]][])]),
};
/** Whose place it is to a side's characters, if anyone's: by zone and side, as a land they share has a town of each. */
export const repAt = (k: ZoneKind, side: Faction = 'alliance'): RepId | null => WHOSE[side].get(k) ?? null;
/** The places that earn a faction's, for a side. */
export const placesOfRep = (id: RepId, side: Faction): WildKind[] => [...WHOSE[side]].filter(([, w]) => w === id).map(([k]) => k as WildKind);

/** A standing: 0 Neutral to 4 Exalted. */
export type Standing = 0 | 1 | 2 | 3 | 4;
export const STANDINGS = ['Neutral', 'Friendly', 'Honored', 'Revered', 'Exalted'] as const;
export const EXALTED: Standing = 4;
/** The most there is to earn with anyone. */
export const REP_MAX = REPUTATION.steps[EXALTED];
export const standingAt = (points: number) => REPUTATION.steps.filter(n => points >= n).length - 1 as Standing;
type Reps = Pick<Recent, 'reps'>;
export const pointsWith = (r: Reps | undefined, id: RepId) => r?.reps?.[id] ?? 0;
export const standingWith = (r: Reps | undefined, id: RepId): Standing => standingAt(pointsWith(r, id));
/** How far into a standing you are, and how far it goes (Exalted: full). */
export function within(points: number): { got: number; of: number } {
  const n = standingAt(points), from = REPUTATION.steps[n], to = REPUTATION.steps[n + 1];
  return to === undefined ? { got: 1, of: 1 } : { got: Math.floor(points - from), of: to - from };
}
/** Points earned with a faction, onto the character's own: the standings reached by them, in order. */
export function earn(r: Reps, id: RepId, points: number): Standing[] {
  const was = pointsWith(r, id), now = Math.min(REP_MAX, was + points);
  (r.reps ??= {})[id] = now;
  const up: Standing[] = [];
  for (let n = standingAt(was) + 1; n <= standingAt(now); n++) up.push(n as Standing);
  return up;
}
/** What a save holds, as it's read: factions there are, and points that are points. */
export const repsFrom = (reps: Reps['reps']): NonNullable<Reps['reps']> => Object.fromEntries(Object.entries(reps ?? {}).filter(([id, n]) => isRep(id) && Number.isFinite(n) && n > 0).map(([id, n]) => [id, Math.min(REP_MAX, n)]));
/** Those that are a place's name, which take no "the" in a sentence. */
const PLACES = /^(Stormwind|Ironforge|Darnassus|Orgrimmar|Thunder Bluff|Silvermoon City|Tranquillien|Timbermaw Hold|Honor Hold|Sporeggar|Ogri'la|Thrallmar|Netherwing)$/;
/** A faction's name within a sentence. */
export const inWords = (id: RepId) => { const { name } = REPS[id]; return name.startsWith('The ') ? `t${name.slice(1)}` : PLACES.test(name) ? name : `the ${name}`; };
