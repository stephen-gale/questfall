// Reputations (Steve 2026-12-24: "build out a reputations feature but don't enable yet"): how well each of WoW's factions
// thinks of you. Out of the game till REPUTATION.on (tuning.ts). Nothing to hand in, wear, buy or collect: a zone's quests and
// a dungeon's mobs and bosses earn it with whoever's place it is, it never falls, and what a new standing brings lands at your
// feet. Which factions there are, what each looks like in WoW and why each has the places it has: docs/reputations.md.
import { REPUTATION } from './tuning';
import type { Faction } from './sides';
import type { Recent } from './types';
import type { WildKind, ZoneKind } from './world';

export type Era = 'old' | 'outland' | 'northrend';
/** `places`: the zones whose quests, and the dungeons and raids whose mobs, earn it. `side`: only that side's characters know it (none: both). */
export interface Rep { name: string; era: Era; places: readonly WildKind[]; side?: Faction }
const F = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places });
const A = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places, side: 'alliance' });
/** The Blood Pact's: the places are its own towns' in lands both sides have a town in (HORDE_LANDS), and the dungeons beside them. */
const H = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places, side: 'horde' });

/** In WoW's own order: the cities, the old world's others as you come to them, then Outland's and Northrend's. */
export const REPS = {
  kingsreach: F('old', 'Kingsreach', 'plains', 'westfall', 'redridge', 'haunted', 'hillsbrad', 'dustwallow', 'blastedlands', 'peaks', 'cave', 'stockade', 'sunkentemple', 'lowerblackrock', 'upperblackrock', 'onyxiaslair', 'blackwinglair'),
  ironforge: F('old', 'Ironforge Hold', 'dunmorogh', 'lochmodan', 'wetlands', 'uldaman'),
  gnomeregan: F('old', 'Gnomeragan Exiles', 'gnomeregan'),
  darnassus: F('old', 'Darnassas', 'teldrassil', 'darkshore', 'moonwood', 'desolace', 'cove', 'blackfathom'),
  orgrimmar: F('old', 'Orgrimar', 'durotar', 'barrens', 'canyons', 'badlands', 'swamp', 'ragefire'),
  thunderbluff: F('old', 'Thunder Bluffs', 'mulgore', 'thousandneedles', 'forest', 'wailingcaverns', 'razorfenkraul', 'razorfendowns'),
  undercity: F('old', 'The Under City', 'tirisfal', 'silverpine', 'shadowfang', 'scarletgraveyard', 'scarletlibrary', 'scarletarmoury', 'scarletcathedral'),
  arathor: A('old', 'The League of Arathy', 'arathi'),
  stormpike: A('old', 'Stormpike Guards', 'alterac'),
  wildhammer: A('old', 'The Wildhammers', 'hinterlands'),
  steamwheedle: F('old', 'Steamwheedle Company', 'jungle', 'desert', 'crater', 'snow', 'zulfarak'),
  timbermaw: F('old', 'Timbermaw Hollow', 'felwood'),
  thorium: F('old', 'Thorium Brotherhood', 'searinggorge', 'blackrockdepths'),
  argentdawn: F('old', 'Order of the Argent Dawn', 'plague', 'epl', 'crypt', 'stratholmeliving', 'stratholmedead', 'naxxramas'),
  cenarion: F('old', 'Circle of Cenarios', 'moonglade', 'silithus', 'maraudon', 'ahnruins'),
  shendralar: F('old', 'Shen\'dralarr', 'diremauleast', 'diremaulwest', 'diremaulnorth'),
  hydraxian: F('old', 'The Hydraxian Lords', 'moltencore'),
  zandalar: F('old', 'The Zandalari Tribe', 'zulgurub'),
  nozdormu: F('old', 'The Bronze Brood', 'ahntemple'),
  violeteye: F('old', 'The Violet Eyes', 'deadwind', 'karazhan'),
  honorhold: A('outland', 'Honour Hold', 'hellfire', 'ramparts', 'bloodfurnace', 'shatteredhalls', 'magtheridonslair'),
  expedition: F('outland', 'The Cenarion Expeditioners', 'zangarmarsh', 'slavepens', 'steamvault', 'serpentshrine'),
  sporeggar: F('outland', 'Sporeggarr', 'underbog'),
  lowercity: F('outland', 'Lower Shattrath', 'terokkar', 'auchenai', 'sethekk', 'shadowlab'),
  consortium: F('outland', 'The Ethereal Consortium', 'netherstorm', 'manatombs'),
  kurenai: A('outland', 'The Kurenay', 'nagrand'),
  ogrila: F('outland', 'Ogri\'lah', 'bladesedge', 'gruulslair'),
  shatar: F('outland', 'The Sha\'tari', 'mechanar', 'botanica', 'arcatraz', 'tempestkeep'),
  keepers: F('outland', 'The Timekeepers', 'oldhillsbrad', 'blackmorass', 'culling'),
  scale: F('outland', 'The Scales of Sand', 'hyjalsummit'),
  netherwing: F('outland', 'Netherwing Flight', 'shadowmoon'),
  ashtongue: F('outland', 'The Ashtongue Sworn', 'blacktemple'),
  shatteredsun: F('outland', 'The Shattered Sun', 'magisters', 'sunwell'),
  valiance: A('northrend', 'The Valiant Expedition', 'borean', 'howlingfjord', 'grizzly', 'wintergrasp', 'utgardekeep', 'utgardepinnacle', 'archavon'),
  explorers: F('northrend', 'The Explorers\' Guild', 'hallsofstone', 'hallsoflightning', 'ulduar'),
  wyrmrest: F('northrend', 'The Wyrmrest Pact', 'dragonblight', 'oculus', 'obsidiansanctum', 'eyeofeternity', 'rubysanctum'),
  kirintor: F('northrend', 'Kirin Tor', 'crystalsong', 'nexus', 'violethold'),
  argentcrusade: F('northrend', 'The Argent Crusade', 'zuldrak', 'draktharon', 'gundrak', 'trialchampion', 'trialcrusader'),
  oracles: F('northrend', 'The Gorloc Oracles', 'sholazar'),
  hodir: F('northrend', 'Hodir\'s Sons', 'stormpeaks'),
  ebonblade: F('northrend', 'The Ebon Blade', 'icecrown', 'azjolnerub', 'ahnkahet', 'forgeofsouls', 'pitofsaron', 'hallsofreflection'),
  ashenverdict: F('northrend', 'The Ashen Judgement', 'icecrowncitadel'),
  // The Blood Pact's own, for when it's played (sides.ts). Where a place is another's too, this is whose it is to them.
  darkspear: H('old', 'The Darkspears', 'jungle', 'hinterlands', 'desolace'),
  defilers: H('old', 'The Defilers of Arathy', 'arathi'),
  frostwolf: H('old', 'Frostwolf Clans', 'alterac'),
  thrallmar: H('outland', 'Thralmar', 'hellfire', 'ramparts', 'bloodfurnace', 'shatteredhalls', 'magtheridonslair'),
  maghar: H('outland', 'The Mag\'harr', 'nagrand'),
  warsong: H('northrend', 'The Warsong Offence', 'borean', 'howlingfjord', 'grizzly', 'wintergrasp', 'utgardekeep', 'utgardepinnacle', 'archavon'),
} satisfies Record<string, Rep>;
export type RepId = keyof typeof REPS;
export const REP_IDS = Object.keys(REPS) as RepId[];
export const repOf = (id: RepId): Rep => REPS[id];
export const isRep = (id: unknown): id is RepId => typeof id === 'string' && Object.hasOwn(REPS, id);
/** The places WoW gives to no one, so nor do we. */
export const NO_ONES: readonly WildKind[] = ['zulaman'];
/** Whose the places are to the Blood Pact that are a side's own city's to the Commonwealth: its town there, or its city's word on it. */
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
export const STANDINGS = ['Neutral', 'Friendly', 'Honoured', 'Revered', 'Exalted'] as const;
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
/** The title an exalted friend may wear after their name, as WoW's own ("of Stormwind", "of the Shattered Sun"). */
export const titleOf = (id: RepId) => { const { name } = REPS[id]; return `of ${name.startsWith('The ') ? `t${name.slice(1)}` : FOLKS.test(name) ? `the ${name}` : name}`; };
/** Those named for who they are, not where, that take "the" in a sentence. */
const FOLKS = /^(Order|Circle)|(Exiles|Guards|Company|Brotherhood|Flight|Clans|Tor|dralarr)$/;
/** The title worn: only one earned, and only while reputations are in the game. */
export const titleWorn = (r: Reps | undefined, id: unknown): string => REPUTATION.on && isRep(id) && standingWith(r, id) === EXALTED ? titleOf(id) : '';
