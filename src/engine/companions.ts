// Companions (Steve 2026-12-18: a vanity pet that follows you, such as a dragon whelp, on the Collections screen; built
// 2026-12-23): small creatures kept for good, one out at a time, that trot after you and do nothing else: no help in a
// fight, and nothing hurts them. Every one is WoW's, from vanilla, The Burning Crusade or Wrath of the Lich King (the
// census: docs/companions.md), and how WoW gives it out settles how it's got here (Steve 2026-12-23, "consistent or at
// least logical"):
//   sold by a vendor: the market;
//   dropped, or made by engineers: a rare drop from its grown kind (or Gnomeregan's machines), in its own zone;
//   fished up, or found inside something: treasure chests;
//   a gift, a shop's or a card game's, never earned by playing: one for each kind of achievement, the grandest from rifts.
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
  | { by: 'market'; level: number; price: number }
  | { by: 'drop'; types: EnemyType[]; chance: number; zones?: ZoneKind[] }
  | { by: 'chest'; chance: number }
  | { by: 'achievement'; id: string } // (src/ui/achievements.ts)
  | { by: 'rift'; tier: number }; // (that tier's guardian down, or a harder one's)
export interface CompanionDef { name: string; from: CompanionSource; /** Where it's found, for a drop: "Drops from …". */ who?: string }

/** A kill's chance of a companion: from kinds met all over, and from those of a zone or two. A rare elite or a boss of the
 *  kind is `big` times as likely to have it. */
export const COMPANION = { common: 0.004, scarce: 0.012, big: 10, chest: 0.05 };

export const COMPANIONS: Record<CompanionId, CompanionDef> = {
  // Sold by vendors.
  bombaycat: { name: 'Bombay Cat', from: { by: 'market', level: 1, price: 200 } },
  treefrog: { name: 'Tree Frog', from: { by: 'market', level: 4, price: 500 } },
  crimsonsnake: { name: 'Crimson Snake', from: { by: 'market', level: 8, price: 1000 } },
  dunmoroghcub: { name: 'Dun Morrogh Cub', from: { by: 'market', level: 12, price: 2000 } },
  mulgorehatchling: { name: 'Mullgore Hatchling', from: { by: 'market', level: 16, price: 4000 } },
  durotarscorpion: { name: 'Durothar Scorpion', from: { by: 'market', level: 20, price: 6000 } },
  hornedowl: { name: 'Great Horned Owl', from: { by: 'market', level: 24, price: 8000 } },
  tirisfalbatling: { name: 'Tirisfell Batling', from: { by: 'market', level: 28, price: 11000 } },
  sproutling: { name: 'Teldrasil Sproutling', from: { by: 'market', level: 32, price: 15000 } },
  mechanopeep: { name: 'Mechanopeep', from: { by: 'market', level: 40, price: 25000 } },
  // Dropped, in their own zones.
  crimsonwhelp: { name: 'Crimson Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], chance: COMPANION.scarce, zones: ['wetlands'] } },
  emeraldwhelp: { name: 'Emerald Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], chance: COMPANION.scarce, zones: ['swamp', 'sunkentemple'] } },
  azurewhelp: { name: 'Azure Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], chance: COMPANION.scarce, zones: ['snow'] } },
  darkwhelp: { name: 'Dark Whelpling', who: 'black whelps', from: { by: 'drop', types: ['blackwhelp'], chance: COMPANION.scarce } },
  razormaw: { name: 'Razormaw Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], chance: COMPANION.scarce, zones: ['wetlands'] } },
  leaping: { name: 'Leaping Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], chance: COMPANION.scarce, zones: ['barrens'] } },
  deviate: { name: 'Deviate Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], chance: COMPANION.scarce, zones: ['wailingcaverns'] } },
  darting: { name: 'Darting Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], chance: COMPANION.scarce, zones: ['dustwallow'] } },
  razzashi: { name: 'Razzashi Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor'], chance: COMPANION.scarce, zones: ['jungle'] } },
  ravasaur: { name: 'Ravasaur Hatchling', who: 'raptors', from: { by: 'drop', types: ['velociraptor'], chance: COMPANION.scarce, zones: ['crater'] } },
  gundrak: { name: 'Gundrak Hatchling', who: 'raptors', from: { by: 'drop', types: ['velociraptor'], chance: COMPANION.scarce, zones: ['zuldrak'] } },
  worgpup: { name: 'Worg Pup', who: 'worgs', from: { by: 'drop', types: ['worg'], chance: COMPANION.scarce, zones: ['lowerblackrock'] } },
  smoulderweb: { name: 'Smoulderweb Hatchling', who: 'spiders', from: { by: 'drop', types: ['spider', 'spiderlurker'], chance: COMPANION.scarce, zones: ['lowerblackrock'] } },
  spritedarter: { name: 'Sprite Darter Hatchling', who: 'faerie dragons', from: { by: 'drop', types: ['faerie'], chance: COMPANION.scarce } },
  oozeling: { name: 'Disgusting Oozeling', who: 'oozes', from: { by: 'drop', types: ['ooze', 'jadeooze', 'tarooze'], chance: COMPANION.common } },
  smoky: { name: "Lil' Smoky", who: 'machines', from: { by: 'drop', types: ['gnometank', 'gnomestrider', 'gnomebot'], chance: COMPANION.scarce, zones: ['gnomeregan'] } },
  crashin: { name: "Crashin' Thrashin' Robot", who: 'machines', from: { by: 'drop', types: ['gnometank', 'gnomestrider', 'gnomebot'], chance: COMPANION.scarce, zones: ['gnomeregan'] } },
  // Fished up, or found inside something.
  sewerrat: { name: 'Giant Sewer Rat', from: { by: 'chest', chance: COMPANION.chest } },
  strandcrawler: { name: 'Strand Crawler', from: { by: 'chest', chance: COMPANION.chest } },
  crawdad: { name: 'Magical Crawdad', from: { by: 'chest', chance: COMPANION.chest } },
  toothy: { name: 'Toothy', from: { by: 'chest', chance: COMPANION.chest } },
  cobra: { name: 'Cobra Hatchling', from: { by: 'chest', chance: COMPANION.chest } },
  frostling: { name: 'Frigid Frostling', from: { by: 'chest', chance: COMPANION.chest } },
  protowhelp: { name: 'Proto-Drake Whelp', from: { by: 'chest', chance: COMPANION.chest } },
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
    if (r < f.chance * (big ? COMPANION.big : 1)) return id;
  }
  return null;
}
/** The companion a treasure chest holds beside its item, if any. */
export function companionInChest(have: readonly string[], seed: number): CompanionId | null {
  const left = COMPANION_IDS.filter(id => COMPANIONS[id].from.by === 'chest' && !have.includes(id));
  let r: number; [r, seed] = rand(seed);
  if (!left.length || r >= COMPANION.chest) return null;
  [r] = rand(seed); return left[Math.floor(r * left.length)];
}
/** Those a rift of this tier gives, its guardian down. */
export const companionsOfRift = (tier: number, have: readonly string[]) => COMPANION_IDS.filter(id => { const f = COMPANIONS[id].from; return f.by === 'rift' && f.tier <= tier && !have.includes(id); });
