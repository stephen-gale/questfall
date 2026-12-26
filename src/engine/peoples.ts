// Who lives in each settlement (Steve, 2026-12-24: "Have NPCs in settlements to match population of that zone. E.g. in
// astranaar it should be all night elves"): its WoW town's own peoples, counted from WoW's spawns round its inn or flight
// master. The counts, and the pictures the figures were made from: docs/settlement-folk.md. The city keeps its mix (FOLK,
// town.ts), as do the dungeons' camps, which are nobody's town.
import type { Faction } from './sides';
export type People = 'human' | 'dwarf' | 'gnome' | 'nightelf' | 'highelf' | 'draenei' | 'goblin' | 'orc' | 'troll' | 'tauren' | 'deathless' | 'bloodelf';

export type Settler = People;
/** A people and how many of every so many they are; whoever stands watch, where it isn't their own usual. */
export type Share = [who: Settler, of: number, watch?: string, /** What every one of them wears, where it isn't a townsman's clothes. */ dress?: string];
/** Each people's townsfolk (`folk_<outfit>_<people>`, scripts/blender/townsfolk.py). */
const OUTFITS: Record<Settler, string[]> = {
  human: ['cook', 'elder', 'lady', 'worker', 'goodwife', 'man', 'woman', 'lass'],
  dwarf: ['worker', 'goodwife', 'man', 'woman', 'cook'],
  gnome: ['man', 'lass', 'cook', 'woman'],
  nightelf: ['elder', 'woman', 'man', 'lady', 'lass'],
  highelf: ['man', 'lady', 'elder', 'woman'],
  draenei: ['man', 'lady', 'elder', 'woman', 'goodwife'],
  bloodelf: ['man', 'lady', 'elder', 'woman', 'lass', 'goodwife'],
  goblin: ['man', 'woman', 'worker', 'lass', 'cook', 'goodwife'],
  orc: ['man', 'woman', 'worker', 'goodwife'],
  troll: ['man', 'woman', 'worker'],
  tauren: ['man', 'woman', 'elder', 'goodwife'],
  deathless: ['man', 'lady', 'elder', 'goodwife'],
};
/** Who stands watch at the gate where a people has the most: the Night Elves' sentinels are women in leather,. (Telaar's are Broken: PEOPLES.) */
const WATCH: Record<Settler, string> = {
  human: 'folk_guard_human', dwarf: 'folk_guard_dwarf', gnome: 'folk_knight_gnome', nightelf: 'folk_rogue_nightelf', highelf: 'folk_guard_highelf', draenei: 'folk_guard_draenei',
  goblin: 'folk_guard_goblin', orc: 'folk_guard_orc', troll: 'folk_guard_orc', tauren: 'folk_guard_tauren', deathless: 'folk_guard_deathless', bloodelf: 'folk_guard_bloodelf',
};

/** Each settlement's peoples and how many of every so many they are, the most first (docs/settlement-folk.md). */
export const PEOPLES: Record<string, Share[]> = {
  plains: [['human', 1]], haunted: [['human', 1]], westfall: [['human', 1]], hillsbrad: [['human', 1]], deadwind: [['human', 1]],
  redridge: [['human', 9], ['dwarf', 1]], arathi: [['human', 6], ['dwarf', 1]], dustwallow: [['human', 9], ['dwarf', 1]],
  dunmorogh: [['dwarf', 7], ['gnome', 1]], lochmodan: [['dwarf', 1]], hinterlands: [['dwarf', 1]], searinggorge: [['dwarf', 1]],
  wetlands: [['dwarf', 6], ['human', 3]], alterac: [['human', 10], ['gnome', 2], ['dwarf', 1]], plague: [['human', 10], ['gnome', 2], ['dwarf', 1]],
  epl: [['human', 8], ['dwarf', 2]], peaks: [['human', 4], ['dwarf', 2], ['gnome', 1], ['nightelf', 1]], blastedlands: [['human', 7], ['gnome', 1]],
  silverpine: [['deathless', 1]], tirisfal: [['deathless', 1]],
  badlands: [['orc', 16], ['troll', 3], ['tauren', 2], ['deathless', 2]], swamp: [['orc', 1]], durotar: [['orc', 12], ['troll', 1]],
  barrens: [['orc', 20], ['tauren', 4], ['troll', 4]], canyons: [['orc', 9], ['tauren', 2]],
  mulgore: [['tauren', 1]], thousandneedles: [['tauren', 1]], forest: [['tauren', 8], ['orc', 1]],
  teldrassil: [['nightelf', 1]], moonwood: [['nightelf', 1]], darkshore: [['nightelf', 9], ['dwarf', 1]],
  cove: [['nightelf', 4], ['tauren', 1]], felwood: [['nightelf', 5], ['tauren', 2]], moonglade: [['nightelf', 11], ['tauren', 7]], silithus: [['nightelf', 26], ['tauren', 4], ['dwarf', 2]],
  desolace: [['human', 9], ['nightelf', 2], ['dwarf', 1]], crater: [['human', 3], ['goblin', 3], ['dwarf', 2], ['gnome', 1]],
  jungle: [['goblin', 7], ['human', 1]], desert: [['goblin', 1]], snow: [['goblin', 1]],
  eversong: [['bloodelf', 1]], ghostlands: [['bloodelf', 5], ['deathless', 1]], azuremyst: [['draenei', 1]], bloodmyst: [['draenei', 1]],
  // Death's Breach: the raised of every people, all in the Ebon Blade's plate (`folk_ebon_<people>`, src/ui/models.ts).
  enclave: [['human', 3, 'folk_ebon_orc', 'ebon'], ['nightelf', 2, undefined, 'ebon'], ['orc', 2, undefined, 'ebon'], ['bloodelf', 1, undefined, 'ebon'], ['deathless', 1, undefined, 'ebon']],
  // Northrend's.
  borean: [['human', 12], ['dwarf', 2], ['gnome', 1]], howlingfjord: [['human', 10], ['nightelf', 1], ['dwarf', 1], ['gnome', 1]], dragonblight: [['human', 18], ['nightelf', 8], ['dwarf', 3], ['gnome', 3]],
  grizzly: [['human', 1]], zuldrak: [['human', 12], ['dwarf', 1], ['tauren', 1]], sholazar: [['dwarf', 16], ['human', 5], ['gnome', 2]], stormpeaks: [['goblin', 1]],
  icecrown: [['human', 5], ['highelf', 2], ['dwarf', 1]], crystalsong: [['human', 13], ['highelf', 9], ['gnome', 2], ['dwarf', 1]], wintergrasp: [['human', 3], ['dwarf', 2], ['gnome', 1], ['nightelf', 1], ['draenei', 1]],
  // Outland's.
  hellfire: [['human', 9], ['dwarf', 1]], zangarmarsh: [['tauren', 14], ['nightelf', 8], ['draenei', 1]], terokkar: [['human', 3], ['highelf', 1]], nagrand: [['draenei', 1, 'folk_guard_broken']],
  bladesedge: [['nightelf', 6], ['dwarf', 1]], netherstorm: [['goblin', 1]], shadowmoon: [['dwarf', 1]],
};

/** The Horde's own towns' peoples, where a zone has one of theirs besides (maps/pact.ts), and its scouts in the Alliance's country. */
const PACT_PEOPLES: Record<string, Share[]> = {
  ...of([['deathless', 1]], ['hillsbrad', 'plague', 'howlingfjord', 'haunted']), ...of([['orc', 5], ['troll', 1]], ['arathi', 'alterac', 'peaks', 'moonwood', 'cove', 'jungle', 'dragonblight', 'wintergrasp', 'shadowmoon', 'bladesedge', 'nagrand', 'terokkar', 'dustwallow', 'wetlands', 'deadwind', 'blastedlands']),
  ...of([['troll', 1]], ['hinterlands', 'zangarmarsh']), desolace: [['troll', 4], ['tauren', 3]], felwood: [['orc', 3], ['tauren', 1]], borean: [['orc', 8], ['tauren', 2], ['deathless', 1]], grizzly: [['orc', 5], ['tauren', 3]], hellfire: [['orc', 8], ['troll', 2], ['tauren', 1]],
  ...of([['orc', 2], ['troll', 1], ['deathless', 1]], ['plains', 'westfall', 'redridge', 'dunmorogh', 'lochmodan']), ...of([['tauren', 1], ['orc', 1]], ['teldrassil', 'darkshore']), ...of([['bloodelf', 1]], ['azuremyst', 'bloodmyst']),
};
function of(who: Share[], zones: string[]) { return Object.fromEntries(zones.map(z => [z, who])); }
/** And the Alliance's camps' in the Horde's zones (CAMPS, maps/pact.ts). */
const CAMP_PEOPLES: Record<string, Share[]> = {
  durotar: [['human', 1]], barrens: [['human', 7], ['dwarf', 1]], silverpine: [['human', 1]], tirisfal: [['human', 2], ['dwarf', 1]], ...of([['dwarf', 1]], ['mulgore', 'badlands']), ...of([['nightelf', 1]], ['canyons', 'thousandneedles', 'forest', 'eversong', 'ghostlands']), swamp: [['draenei', 1]],
};
/** Who lives in a zone's settlement, as a side finds it. */
export const peoplesOf = (k: string, side: Faction) => (side === 'horde' ? PACT_PEOPLES : CAMP_PEOPLES)[k] ?? PEOPLES[k];

/** What a flight master keeps: its roost (`lm_roost_<beast>`) and his banner (`lm_flag_<beast>`) are its own. */
export type Beast = 'gryphon' | 'hippogryph' | 'wyvern' | 'bat' | 'dragonhawk' | 'scourgegryphon';
/** Each settlement's flight master and beast (Steve, 2026-12-24: "Review how the flight masters looks. Look at visual
 *  references"): its WoW town's own, whoever lives there, in the gear theirs wears. The pictures: docs/flight-masters.md. */
export const FLIERS: Record<string, [figure: string, beast: Beast]> = {
  ...on('gryphon', { flyer_human: ['plains', 'westfall', 'arathi', 'deadwind'], flywoman_human: ['haunted', 'redridge', 'wetlands', 'hillsbrad', 'blastedlands'], woman_human: ['grizzly'], northflyer_human: ['borean', 'dragonblight'], argent_human: ['icecrown'],
    flyer_dwarf: ['dunmorogh', 'lochmodan', 'hinterlands', 'peaks', 'jungle', 'dustwallow', 'shadowmoon'], flywoman_dwarf: ['searinggorge', 'epl', 'desert', 'hellfire'], greenflyer_dwarf: ['terokkar'], flyer_gnome: ['plague', 'alterac', 'sholazar'],
    flyer_goblin: ['crater', 'netherstorm'], snowflyer_goblin: ['stormpeaks', 'wintergrasp'], flyer_highelf: ['crystalsong'], woman_nightelf: ['howlingfjord'], argentwoman_orc: ['zuldrak'] }),
  ...on('hippogryph', { flyer_nightelf: ['teldrassil', 'desolace', 'silithus', 'cove'], flywoman_nightelf: ['darkshore', 'moonwood', 'moonglade', 'snow'], redflyer_nightelf: ['bladesedge'], flywoman_draenei: ['zangarmarsh', 'nagrand', 'azuremyst', 'bloodmyst'], flyer_tauren: ['felwood'] }),
  ...on('wyvern', { flyer_orc: ['badlands', 'swamp', 'barrens', 'durotar'], flyer_tauren: ['canyons', 'mulgore'], flywoman_tauren: ['thousandneedles', 'forest'] }),
  ...on('bat', { flyer_deathless: ['silverpine', 'tirisfal'] }), ...on('dragonhawk', { flyer_bloodelf: ['eversong', 'ghostlands'] }), ...on('scourgegryphon', { ebon_human: ['enclave'] }),
};
/** And the Horde's: its towns' own, and in the neutral towns the one who flies its side (WoW's have one for each). */
const PACT_FLIERS: Record<string, [figure: string, beast: Beast]> = {
  ...on('bat', { flyer_deathless: ['hillsbrad', 'plague', 'epl', 'howlingfjord', 'haunted', 'plains', 'westfall', 'redridge'] }), ...on('dragonhawk', { flyer_bloodelf: ['azuremyst', 'bloodmyst'] }),
  ...on('wyvern', { flyer_orc: ['arathi', 'alterac', 'hinterlands', 'peaks', 'moonwood', 'cove', 'jungle', 'dragonblight', 'wintergrasp', 'shadowmoon', 'bladesedge', 'nagrand', 'terokkar', 'zangarmarsh', 'dustwallow', 'felwood', 'borean', 'hellfire', 'wetlands', 'deadwind', 'blastedlands', 'dunmorogh', 'lochmodan', 'desert', 'silithus', 'searinggorge', 'snow'],
    flyer_tauren: ['desolace', 'moonglade', 'teldrassil', 'darkshore'], flywoman_tauren: ['grizzly'] }),
};
/** And the Alliance's, where its camp is in one of the Horde's zones. */
const CAMP_FLIERS: Record<string, [figure: string, beast: Beast]> = {
  ...on('gryphon', { flyer_human: ['durotar', 'tirisfal'], flywoman_human: ['barrens', 'silverpine'], flyer_dwarf: ['mulgore', 'badlands'] }),
  ...on('hippogryph', { flywoman_nightelf: ['canyons', 'forest', 'ghostlands'], flyer_nightelf: ['thousandneedles', 'eversong'], flywoman_draenei: ['swamp'] }),
};
/** A zone's flight master and beast, as a side finds them. */
export const flierOf = (k: string, side: Faction) => (side === 'horde' ? PACT_FLIERS : CAMP_FLIERS)[k] ?? FLIERS[k];
function on(beast: Beast, who: Record<string, string[]>): Record<string, [string, Beast]> {
  return Object.fromEntries(Object.entries(who).flatMap(([f, zones]) => zones.map(z => [z, [`folk_${f}`, beast]])));
}
/** The city's, and the dungeons' camps'. */
export const FLIER: [string, Beast] = ['folk_flyer_human', 'gryphon'];

/** A settlement's people, handed out one by one: each people by its share (the most first), each in an outfit no one else
 *  has on while there's another. `at` (0 to 1) picks where in the outfits to start looking. */
export function settlers(peoples: Share[]) {
  const all = peoples.reduce((n, [, k]) => n + k, 0), owed = peoples.map(() => 0), worn = new Map<string, number>();
  const wear = (kind: string) => { worn.set(kind, (worn.get(kind) ?? 0) + 1); return kind; };
  return {
    watch: peoples[0][2] ?? WATCH[peoples[0][0]],
    next(at: number): string {
      let best = 0;
      peoples.forEach(([, k], n) => { owed[n] += k / all; if (owed[n] > owed[best] + 1e-9) best = n; });
      owed[best]--;
      const who = peoples[best][0], kinds = (peoples[best][3] ? [peoples[best][3]] : OUTFITS[who]).map(o => `folk_${o}_${who}`), from = Math.floor(at * kinds.length);
      const turned = kinds.map((_, n) => kinds[(from + n) % kinds.length]);
      return wear(turned.reduce((a, b) => ((worn.get(b) ?? 0) < (worn.get(a) ?? 0) ? b : a)));
    },
  };
}
