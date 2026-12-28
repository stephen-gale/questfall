// Reputations (Steve 2026-12-24): how well each of WoW's factions
// thinks of you. REPUTATION.on (tuning.ts) false takes them out. Nothing to hand in, wear, buy or collect: a zone's quests and
// a dungeon's mobs and bosses earn it with whoever's place it is, it never falls, and a new
// standing brings only its achievements, its mounts at a city's market (mounts.ts) and, Exalted, a title (Steve). Which factions there are, what each looks like in WoW and why each has the places it has: docs/reputations.md.
import { REPUTATION } from './tuning';
import type { Faction } from './sides';
import type { Recent } from './types';
import type { WildKind, ZoneKind } from './world';

export type Era = 'old' | 'outland' | 'northrend';
/** `places`: the zones whose quests, and the dungeons and raids whose mobs, earn it. `side`: only that side's characters know it (none: both). `beside`: its quests are also those of whoever's place it is, and earn both, as in WoW. */
export interface Rep { name: string; era: Era; places: readonly WildKind[]; side?: Faction; beside?: true }
const F = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places });
const A = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places, side: 'alliance' });
/** Those whose mounts are all WoW has them for (Steve 2026-12-28), earned beside another's. */
const B = (rep: Rep): Rep => ({ ...rep, beside: true });
/** The Horde's. */
const H = (era: Era, name: string, ...places: WildKind[]): Rep => ({ name, era, places, side: 'horde' });

/** In WoW's own order: the cities, the old world's others as you come to them, then Outland's and Northrend's. */
export const REPS = {
  kingsreach: A('old', 'Stormwind', 'plains', 'westfall', 'redridge', 'haunted', 'hillsbrad', 'dustwallow', 'swamp', 'blastedlands', 'peaks', 'cave', 'shadowfang', 'stockade', 'scarletgraveyard', 'scarletlibrary', 'scarletarmoury', 'scarletcathedral', 'razorfendowns', 'sunkentemple', 'lowerblackrock', 'upperblackrock', 'onyxiaslair', 'blackwinglair'),
  ironforge: A('old', 'Ironforge', 'dunmorogh', 'lochmodan', 'wetlands', 'uldaman'),
  gnomeregan: A('old', 'Gnomeregan Exiles', 'gnomeregan'),
  darnassus: A('old', 'Darnassus', 'teldrassil', 'darkshore', 'moonwood', 'canyons', 'desolace', 'thousandneedles', 'forest', 'cove', 'wailingcaverns', 'blackfathom', 'razorfenkraul'),
  orgrimmar: H('old', 'Orgrimmar', 'durotar', 'barrens', 'canyons', 'moonwood', 'badlands', 'dustwallow', 'swamp', 'cove', 'peaks', 'ragefire', 'cave', 'gnomeregan', 'uldaman', 'sunkentemple', 'lowerblackrock', 'upperblackrock', 'onyxiaslair', 'blackwinglair'),
  thunderbluff: H('old', 'Thunder Bluff', 'mulgore', 'thousandneedles', 'forest', 'wailingcaverns', 'blackfathom', 'razorfenkraul', 'razorfendowns'),
  undercity: H('old', 'Undercity', 'tirisfal', 'silverpine', 'hillsbrad', 'shadowfang', 'scarletgraveyard', 'scarletlibrary', 'scarletarmoury', 'scarletcathedral'),
  silvermoon: H('old', 'Silvermoon City', 'eversong'),
  tranquillien: H('old', 'Tranquillien', 'ghostlands'),
  exodar: A('old', 'Exodar', 'azuremyst', 'bloodmyst'),
  arathor: A('old', 'The League of Arathor', 'arathi'),
  stormpike: A('old', 'Stormpike Guard', 'alterac'),
  wildhammer: A('old', 'Wildhammer Clan', 'hinterlands'),
  steamwheedle: F('old', 'Steamwheedle Cartel', 'jungle', 'desert', 'crater', 'snow', 'zulfarak'),
  wintersaber: B(A('old', 'Wintersaber Trainers', 'snow')),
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
  skyguard: B(F('outland', 'Sha\'tari Skyguard', 'terokkar', 'bladesedge')),
  shatar: F('outland', 'The Sha\'tar', 'mechanar', 'botanica', 'arcatraz', 'tempestkeep'),
  keepers: F('outland', 'Keepers of Time', 'oldhillsbrad', 'blackmorass', 'culling'),
  scale: F('outland', 'The Scale of the Sands', 'hyjalsummit'),
  netherwing: F('outland', 'Netherwing', 'shadowmoon'),
  ashtongue: F('outland', 'Ashtongue Deathsworn', 'blacktemple'),
  shatteredsun: F('outland', 'Shattered Sun Offensive', 'magisters', 'sunwell'),
  valiance: A('northrend', 'Valiance Expedition', 'borean', 'howlingfjord', 'grizzly', 'wintergrasp', 'utgardekeep', 'utgardepinnacle', 'archavon'),
  explorers: A('northrend', 'Explorers\' League', 'hallsofstone', 'hallsoflightning', 'ulduar'),
  wyrmrest: F('northrend', 'The Wyrmrest Accord', 'dragonblight', 'oculus', 'obsidiansanctum', 'eyeofeternity', 'rubysanctum'),
  kirintor: F('northrend', 'Kirin Tor', 'crystalsong', 'nexus', 'violethold'),
  argentcrusade: F('northrend', 'Argent Crusade', 'zuldrak', 'draktharon', 'gundrak', 'trialchampion', 'trialcrusader'),
  oracles: F('northrend', 'The Oracles', 'sholazar'),
  hodir: F('northrend', 'The Sons of Hodir', 'stormpeaks', 'hallsofstone', 'hallsoflightning', 'ulduar'),
  ebonblade: F('northrend', 'Knights of the Ebon Blade', 'enclave', 'icecrown', 'azjolnerub', 'ahnkahet', 'forgeofsouls', 'pitofsaron', 'hallsofreflection'),
  ashenverdict: F('northrend', 'The Ashen Verdict', 'icecrowncitadel'),
  // More of the Horde's own.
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
/** The factions a side's characters can know: never one of the other side's (Steve 2026-12-28: "Alliance shouldn't get reputation with Orgrimmar"). */
export const repsOf = (side: Faction): RepId[] => REP_IDS.filter(id => (REPS[id] as Rep).side === undefined || (REPS[id] as Rep).side === side);
/** A side's: the places of those both know, then its own factions', which come first where both have a claim. None for a zone
 *  only the other side has a town in (no quests: `questsFor`), nor the dungeon in its capital. */
const whose = (side: Faction) => new Map(repsOf(side).filter(id => !(REPS[id] as Rep).beside).sort((a, b) => +!!(REPS[a] as Rep).side - +!!(REPS[b] as Rep).side)
  .flatMap(id => REPS[id].places.map((k): [ZoneKind, RepId] => [k, id])));
const WHOSE: Record<Faction, Map<ZoneKind, RepId>> = { alliance: whose('alliance'), horde: whose('horde') };
/** Whose place it is to a side's characters, if anyone's: by zone and side, as a land they share has a town of each. */
export const repAt = (k: ZoneKind, side: Faction = 'alliance'): RepId | null => WHOSE[side].get(k) ?? null;
/** Everyone a quest there earns it with: whose place it is, then any beside them. */
export const repsAt = (k: ZoneKind, side: Faction): RepId[] => { const of = repAt(k, side); return of ? [of, ...repsOf(side).filter(id => (REPS[id] as Rep).beside && REPS[id].places.some(z => z === k))] : []; };
/** The places that earn a faction's, for a side. */
export const placesOfRep = (id: RepId, side: Faction): WildKind[] => (REPS[id] as Rep).beside ? [...REPS[id].places] : [...WHOSE[side]].filter(([, w]) => w === id).map(([k]) => k as WildKind);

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
/** Whose it is now, of what a character had earned with the other side's before 2026-12-28: their own side's, in the places it came from. */
const NOW_WITH: Record<Faction, Partial<Record<RepId, RepId>>> = {
  alliance: { orgrimmar: 'kingsreach', undercity: 'kingsreach', thunderbluff: 'darnassus' },
  horde: { kingsreach: 'orgrimmar', ironforge: 'orgrimmar', gnomeregan: 'orgrimmar', darnassus: 'thunderbluff', explorers: 'hodir' },
};
/** What a save holds, as it's read: factions there are, points that are points, and none with the other side's. */
export function repsFrom(reps: Reps['reps'], side: Faction): NonNullable<Reps['reps']> {
  const out: NonNullable<Reps['reps']> = {}, known = new Set(repsOf(side));
  for (const [was, n] of Object.entries(reps ?? {})) {
    if (!isRep(was) || !Number.isFinite(n) || n <= 0) continue;
    const id = known.has(was) ? was : NOW_WITH[side][was];
    if (id) out[id] = Math.min(REP_MAX, (out[id] ?? 0) + n);
  }
  return out;
}
/** Those that are a place's name, which take no "the" in a sentence. */
const PLACES = /^(Stormwind|Ironforge|Darnassus|Orgrimmar|Thunder Bluff|Silvermoon City|Tranquillien|Timbermaw Hold|Honor Hold|Sporeggar|Ogri'la|Thrallmar|Netherwing)$/;
/** A faction's name within a sentence. */
export const inWords = (id: RepId) => { const { name } = REPS[id]; return name.startsWith('The ') ? `t${name.slice(1)}` : PLACES.test(name) ? name : `the ${name}`; };
