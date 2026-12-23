// Companions (Steve 2026-12-18: a vanity pet that follows you, such as a dragon whelp, on the Collections screen; built
// 2026-12-23): small creatures kept for good, one out at a time, that trot after you and do nothing else: no help in a
// fight, and nothing hurts them. Every one is WoW's, from vanilla, The Burning Crusade or Wrath of the Lich King (the
// census: docs/companions.md). None is sold (Steve 2026-12-23: "I don't think buying them makes sense. A very low drop
// chances from that mob makes more sense to me"): each is a very rare drop from its own grown kind, in the zone it's named
// for or WoW has it in, if it has one; but WoW's gifts, shop's and card game's are one for each kind of achievement, the
// grandest from rifts.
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

/** How a companion is come by. A `drop` is from any kill of `types`, in the zones named (none: anywhere). */
export type CompanionSource =
  | { by: 'drop'; types: EnemyType[]; zones?: ZoneKind[] }
  | { by: 'achievement'; id: string } // (src/ui/achievements.ts)
  | { by: 'rift'; tier: number }; // (that tier's guardian down, or a harder one's)
export interface CompanionDef { name: string; from: CompanionSource; /** Where it's found, for a drop: "Drops from …". */ who?: string }

/** A kill's chance of its kind's companion; a rare elite or a boss of the kind is `big` times as likely to have it. */
export const COMPANION = { chance: 0.0025, big: 10 };

export const COMPANIONS: Record<CompanionId, CompanionDef> = {
  // Dropped by their own kinds.
  bombaycat: { name: 'Bombay Cat', who: 'panthers', from: { by: 'drop', types: ['panther'] } },
  treefrog: { name: 'Tree Frog', who: 'murlocs', from: { by: 'drop', types: ['murloc', 'tideseer'], zones: ['swamp'] } }, // (no frogs or rats in any zone: from those who'd keep them)
  crimsonsnake: { name: 'Crimson Snake', who: 'adders', from: { by: 'drop', types: ['snake'] } },
  cobra: { name: 'Cobra Hatchling', who: 'hooded serpents', from: { by: 'drop', types: ['serpent'] } },
  dunmoroghcub: { name: 'Dun Morrogh Cub', who: 'bears', from: { by: 'drop', types: ['bear'], zones: ['dunmorogh'] } },
  mulgorehatchling: { name: 'Mullgore Hatchling', who: 'striders', from: { by: 'drop', types: ['strider'], zones: ['mulgore'] } },
  durotarscorpion: { name: 'Durothar Scorpion', who: 'scorpids', from: { by: 'drop', types: ['scorpid'], zones: ['durotar'] } },
  hornedowl: { name: 'Great Horned Owl', who: 'owls', from: { by: 'drop', types: ['owl'], zones: ['teldrassil'] } },
  sproutling: { name: 'Teldrasil Sproutling', who: 'treants', from: { by: 'drop', types: ['treant', 'treantcaster'], zones: ['teldrassil'] } },
  tirisfalbatling: { name: 'Tirisfell Batling', who: 'bats', from: { by: 'drop', types: ['bat', 'nightwing'], zones: ['tirisfal'] } },
  sewerrat: { name: 'Giant Sewer Rat', who: 'kobolds', from: { by: 'drop', types: ['kobold', 'rockcaller'] } },
  strandcrawler: { name: 'Strand Crawler', who: 'crabs', from: { by: 'drop', types: ['crab'] } },
  crawdad: { name: 'Magical Crawdad', who: 'makrura', from: { by: 'drop', types: ['makrura', 'makrurabrute'] } },
  toothy: { name: 'Toothy', who: 'crocolisks', from: { by: 'drop', types: ['crocolisk'] } },
  frostling: { name: 'Frigid Frostling', who: 'ice elementals', from: { by: 'drop', types: ['iceelemental'] } },
  protowhelp: { name: 'Proto-Drake Whelp', who: 'protodrakes', from: { by: 'drop', types: ['protodrake'] } },
  crimsonwhelp: { name: 'Crimson Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], zones: ['wetlands'] } },
  emeraldwhelp: { name: 'Emerald Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], zones: ['swamp', 'sunkentemple'] } },
  azurewhelp: { name: 'Azure Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], zones: ['snow'] } },
  darkwhelp: { name: 'Dark Whelpling', who: 'black whelps', from: { by: 'drop', types: ['blackwhelp'] } },
  razormaw: { name: 'Razormaw Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], zones: ['wetlands'] } },
  leaping: { name: 'Leaping Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], zones: ['barrens'] } },
  deviate: { name: 'Deviate Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], zones: ['wailingcaverns'] } },
  darting: { name: 'Darting Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], zones: ['dustwallow'] } },
  razzashi: { name: 'Razzashi Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], zones: ['jungle'] } },
  ravasaur: { name: 'Ravasaur Hatchling', who: 'raptors', from: { by: 'drop', types: ['velociraptor'], zones: ['crater'] } },
  gundrak: { name: 'Gundrak Hatchling', who: 'raptors', from: { by: 'drop', types: ['velociraptor'], zones: ['zuldrak'] } },
  worgpup: { name: 'Worg Pup', who: 'worgs', from: { by: 'drop', types: ['worg'], zones: ['lowerblackrock'] } },
  smoulderweb: { name: 'Smoulderweb Hatchling', who: 'spiders', from: { by: 'drop', types: ['spider', 'spiderlurker'], zones: ['lowerblackrock'] } },
  spritedarter: { name: 'Sprite Darter Hatchling', who: 'faerie dragons', from: { by: 'drop', types: ['faerie'] } },
  oozeling: { name: 'Disgusting Oozeling', who: 'oozes', from: { by: 'drop', types: ['ooze', 'jadeooze', 'tarooze'] } },
  mechanopeep: { name: 'Mechanopeep', who: 'Cogwing Sentries', from: { by: 'drop', types: ['gnomestrider'] } },
  smoky: { name: "Lil' Smoky", who: 'Nullbolt Enforcers', from: { by: 'drop', types: ['gnomebot'], zones: ['gnomeregan'] } },
  crashin: { name: "Crashin' Thrashin' Robot", who: 'Gearspur Crawlers', from: { by: 'drop', types: ['gnometank'] } },
  // Gifts, the shop's and the card game's: one for each kind of achievement (CATEGORIES).
  murky: { name: 'Murky', from: { by: 'achievement', id: 'level30' } },
  hippogryph: { name: 'Hippogryph Hatchling', from: { by: 'achievement', id: 'discover200' } },
  gryphon: { name: 'Gryphon Hatchling', from: { by: 'achievement', id: 'quests100' } },
  blizzardbear: { name: 'Baby Blizzard Bear', from: { by: 'achievement', id: 'bosses10' } },
  bananas: { name: 'Bananas', from: { by: 'achievement', id: 'kills1000' } },
  windridercub: { name: 'Wind Rider Cub', from: { by: 'achievement', id: 'camps100' } },
  goldenpig: { name: 'Golden Pig', from: { by: 'achievement', id: 'items500' } },
  // The grandest gifts, two of them the Collector's Editions'.
  corehound: { name: 'Core Hound Pup', from: { by: 'rift', tier: 1 } },
  spectraltiger: { name: 'Spectral Tiger Cub', from: { by: 'rift', tier: 4 } },
  frosty: { name: 'Frosty', from: { by: 'rift', tier: 7 } },
  netherwhelp: { name: 'Netherwhelp', from: { by: 'rift', tier: 10 } },
};
/** The first line-up's (an hour on 2026-12-23), renamed or swapped: nobody loses one. */
export const COMPANION_WAS: Record<string, CompanionId> = { panthercub: 'bombaycat', snowyowl: 'hornedowl', redfox: 'dunmoroghcub', strider: 'mechanopeep', murki: 'murky', snowling: 'frostling', fiendimp: 'corehound', voidling: 'spectraltiger' };
export const COMPANION_IDS = Object.keys(COMPANIONS) as CompanionId[];
export const isCompanion = (id: unknown): id is CompanionId => typeof id === 'string' && id in COMPANIONS;

/** The companion a kill leaves, if any: one of those its kind can have here that you don't. `seed` is the kill's own, so
 *  the run's other rolls come out as they did. */
export function companionDrop(type: EnemyType, zone: ZoneKind, have: readonly string[], seed: number, big = false): CompanionId | null {
  let r: number;
  for (const id of COMPANION_IDS) {
    const f = COMPANIONS[id].from;
    if (f.by !== 'drop' || have.includes(id) || !f.types.includes(type) || (f.zones && !f.zones.includes(zone))) continue;
    [r, seed] = rand(seed);
    if (r < COMPANION.chance * (big ? COMPANION.big : 1)) return id;
  }
  return null;
}
/** Those a rift of this tier gives, its guardian down. */
export const companionsOfRift = (tier: number, have: readonly string[]) => COMPANION_IDS.filter(id => { const f = COMPANIONS[id].from; return f.by === 'rift' && f.tier <= tier && !have.includes(id); });
