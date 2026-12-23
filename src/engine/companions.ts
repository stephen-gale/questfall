// Companions (Steve 2026-12-18: a vanity pet that follows you, such as a dragon whelp, on the Collections screen; built
// 2026-12-23): small creatures kept for good, one out at a time, that trot after you and do nothing else: no help in a
// fight, and nothing hurts them. Every one is WoW's, from vanilla, The Burning Crusade or Wrath of the Lich King (the
// census: docs/companions.md), and every one is come by the same way: a very rare drop from its own mob (Steve 2026-12-23:
// "super simple", "they all just have a chance of dropping. No other mechanics or things to track"), in the zone it's named
// for or WoW has it in, if it has one.
// Their looks are in src/ui/companion.ts.
import type { EnemyType } from './tuning';
import type { ZoneKind } from './world';
import { rand } from './rng';

export type CompanionId = 'bombaycat' | 'treefrog' | 'crimsonsnake' | 'dunmoroghcub' | 'mulgorehatchling' | 'durotarscorpion' | 'hornedowl' | 'tirisfalbatling' | 'sproutling' | 'mechanopeep'
  | 'crimsonwhelp' | 'emeraldwhelp' | 'azurewhelp' | 'darkwhelp'
  | 'razormaw' | 'leaping' | 'deviate' | 'darting' | 'razzashi' | 'ravasaur' | 'gundrak'
  | 'worgpup' | 'smoulderweb' | 'spritedarter' | 'oozeling' | 'smoky' | 'crashin'
  | 'sewerrat' | 'strandcrawler' | 'crawdad' | 'toothy' | 'cobra' | 'frostling' | 'protowhelp'
  | 'murky' | 'hippogryph' | 'gryphon' | 'blizzardbear' | 'bananas' | 'windridercub' | 'goldenpig'
  | 'corehound' | 'spectraltiger' | 'frosty' | 'netherwhelp';

/** `who`: what drops it, in words. A drop is from any kill of `types`, in the zones named (none: anywhere). */
export interface CompanionDef { name: string; who: string; types: EnemyType[]; zones?: ZoneKind[] }

/** A kill's chance of its kind's companion. */
export const COMPANION = { chance: 0.0025 };

export const COMPANIONS: Record<CompanionId, CompanionDef> = {
  bombaycat: { name: 'Bombay Cat', who: 'panthers', types: ['panther'] },
  treefrog: { name: 'Tree Frog', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['swamp'] }, // (no frogs or rats in any zone: from those who'd keep them)
  crimsonsnake: { name: 'Crimson Snake', who: 'adders', types: ['snake'] },
  cobra: { name: 'Cobra Hatchling', who: 'hooded serpents', types: ['serpent'] },
  dunmoroghcub: { name: 'Dun Morrogh Cub', who: 'bears', types: ['bear'], zones: ['dunmorogh'] },
  mulgorehatchling: { name: 'Mullgore Hatchling', who: 'striders', types: ['strider'], zones: ['mulgore'] },
  durotarscorpion: { name: 'Durothar Scorpion', who: 'scorpids', types: ['scorpid'], zones: ['durotar'] },
  hornedowl: { name: 'Great Horned Owl', who: 'owls', types: ['owl'], zones: ['teldrassil'] },
  sproutling: { name: 'Teldrasil Sproutling', who: 'treants', types: ['treant', 'treantcaster'], zones: ['teldrassil'] },
  tirisfalbatling: { name: 'Tirisfell Batling', who: 'bats', types: ['bat', 'nightwing'], zones: ['tirisfal'] },
  sewerrat: { name: 'Giant Sewer Rat', who: 'kobolds', types: ['kobold', 'rockcaller'] },
  strandcrawler: { name: 'Strand Crawler', who: 'crabs', types: ['crab'] },
  crawdad: { name: 'Magical Crawdad', who: 'makrura', types: ['makrura', 'makrurabrute'] },
  toothy: { name: 'Toothy', who: 'crocolisks', types: ['crocolisk'] },
  frostling: { name: 'Frigid Frostling', who: 'ice elementals', types: ['iceelemental'] },
  protowhelp: { name: 'Proto-Drake Whelp', who: 'protodrakes', types: ['protodrake'] },
  crimsonwhelp: { name: 'Crimson Whelpling', who: 'whelps', types: ['whelp'], zones: ['wetlands'] },
  emeraldwhelp: { name: 'Emerald Whelpling', who: 'whelps', types: ['whelp'], zones: ['swamp', 'sunkentemple'] },
  azurewhelp: { name: 'Azure Whelpling', who: 'whelps', types: ['whelp'], zones: ['snow'] },
  darkwhelp: { name: 'Dark Whelpling', who: 'black whelps', types: ['blackwhelp'] },
  razormaw: { name: 'Razormaw Hatchling', who: 'raptors', types: ['raptor'], zones: ['wetlands'] },
  leaping: { name: 'Leaping Hatchling', who: 'raptors', types: ['raptor'], zones: ['barrens'] },
  deviate: { name: 'Deviate Hatchling', who: 'raptors', types: ['raptor'], zones: ['wailingcaverns'] },
  darting: { name: 'Darting Hatchling', who: 'raptors', types: ['raptor'], zones: ['dustwallow'] },
  razzashi: { name: 'Razzashi Hatchling', who: 'raptors', types: ['raptor'], zones: ['jungle'] },
  ravasaur: { name: 'Ravasaur Hatchling', who: 'raptors', types: ['velociraptor'], zones: ['crater'] },
  gundrak: { name: 'Gundrak Hatchling', who: 'raptors', types: ['velociraptor'], zones: ['zuldrak'] },
  worgpup: { name: 'Worg Pup', who: 'worgs', types: ['worg'], zones: ['lowerblackrock'] },
  smoulderweb: { name: 'Smoulderweb Hatchling', who: 'spiders', types: ['spider', 'spiderlurker'], zones: ['lowerblackrock'] },
  spritedarter: { name: 'Sprite Darter Hatchling', who: 'faerie dragons', types: ['faerie'] },
  oozeling: { name: 'Disgusting Oozeling', who: 'oozes', types: ['ooze', 'jadeooze', 'tarooze'] },
  mechanopeep: { name: 'Mechanopeep', who: 'Cogwing Sentries', types: ['gnomestrider'] },
  smoky: { name: "Lil' Smoky", who: 'Nullbolt Enforcers', types: ['gnomebot'], zones: ['gnomeregan'] },
  crashin: { name: "Crashin' Thrashin' Robot", who: 'Gearspur Crawlers', types: ['gnometank'] },
  murky: { name: 'Murky', who: 'murlocs', types: ['murloc', 'tideseer'] },
  hippogryph: { name: 'Hippogryph Hatchling', who: 'hippogryphs', types: ['hippogryph'] },
  gryphon: { name: 'Gryphon Hatchling', who: 'gryphons', types: ['gryphon'] },
  blizzardbear: { name: 'Baby Blizzard Bear', who: 'bears', types: ['bear'], zones: ['snow'] },
  bananas: { name: 'Bananas', who: 'gorillas', types: ['gorilla'] },
  windridercub: { name: 'Wind Rider Cub', who: 'wyverns', types: ['wyvern'] },
  goldenpig: { name: 'Golden Pig', who: 'boars', types: ['boar'] },
  corehound: { name: 'Core Hound Pup', who: 'Cindermane Hounds', types: ['firehound'] },
  spectraltiger: { name: 'Spectral Tiger Cub', who: 'tigers', types: ['tiger'] },
  frosty: { name: 'Frosty', who: 'whelps', types: ['whelp'], zones: ['icecrown'] },
  netherwhelp: { name: 'Netherwhelp', who: 'black whelps', types: ['blackwhelp'], zones: ['upperblackrock'] }, // (its kin, the black dragons, till Outland is built)
};
/** The first line-up's (an hour on 2026-12-23), renamed or swapped: nobody loses one. */
export const COMPANION_WAS: Record<string, CompanionId> = { panthercub: 'bombaycat', snowyowl: 'hornedowl', redfox: 'dunmoroghcub', strider: 'mechanopeep', murki: 'murky', snowling: 'frostling', fiendimp: 'corehound', voidling: 'spectraltiger' };
export const COMPANION_IDS = Object.keys(COMPANIONS) as CompanionId[];
export const isCompanion = (id: unknown): id is CompanionId => typeof id === 'string' && id in COMPANIONS;

/** The companion a kill leaves, if any: one of those its kind can have here that you don't. `seed` is the kill's own, so
 *  the run's other rolls come out as they did. */
export function companionDrop(type: EnemyType, zone: ZoneKind, have: readonly string[], seed: number): CompanionId | null {
  let r: number;
  for (const id of COMPANION_IDS) {
    const c = COMPANIONS[id];
    if (have.includes(id) || !c.types.includes(type) || (c.zones && !c.zones.includes(zone))) continue;
    [r, seed] = rand(seed);
    if (r < COMPANION.chance) return id;
  }
  return null;
}
