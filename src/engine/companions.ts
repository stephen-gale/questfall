// Companions (Steve 2026-12-18: a vanity pet that follows you, such as a dragon whelp, on the Collections screen; built
// 2026-12-23): small creatures kept for good, one out at a time, that trot after you and do nothing else: no help in a
// fight, and nothing hurts them. Most are found: a rare drop from their own kind, in WoW's own zone where it has one, or
// in treasure chests; others come from the market, an achievement or a Nether Rift. Their looks are in src/ui/companion.ts.
import type { EnemyType } from './tuning';
import type { ZoneKind } from './world';
import { rand } from './rng';

export type CompanionId = 'panthercub' | 'treefrog' | 'crimsonsnake' | 'redfox' | 'snowyowl'
  | 'murki' | 'worgpup' | 'smoulderweb' | 'razormaw' | 'oozeling' | 'spritedarter' | 'smoky' | 'corehound'
  | 'crimsonwhelp' | 'emeraldwhelp' | 'azurewhelp' | 'darkwhelp'
  | 'sewerrat' | 'snowling'
  | 'strider' | 'hippogryph' | 'gryphon'
  | 'fiendimp' | 'voidling' | 'netherwhelp';

/** How a companion is come by. A `drop` is from any kill of `types`, in the zones named (none: anywhere but `not`). */
export type CompanionSource =
  | { by: 'market'; level: number; price: number }
  | { by: 'drop'; types: EnemyType[]; chance: number; zones?: ZoneKind[]; not?: ZoneKind[] }
  | { by: 'chest'; chance: number }
  | { by: 'achievement'; id: string } // (src/ui/achievements.ts)
  | { by: 'rift'; tier: number }; // (that tier's guardian down, or a harder one's)
export interface CompanionDef { name: string; from: CompanionSource; /** Where it's found, for a drop: "Drops from …". */ who?: string }

/** A kill's chance of a companion: from kinds met all over, and from those of a zone or two. A rare elite or a boss of the
 *  kind is `big` times as likely to have it. */
export const COMPANION = { common: 0.004, scarce: 0.012, big: 10, chest: 0.05 };
const EMERALD: ZoneKind[] = ['swamp', 'sunkentemple'], AZURE: ZoneKind[] = ['snow'];

export const COMPANIONS: Record<CompanionId, CompanionDef> = {
  panthercub: { name: 'Panther Cub', from: { by: 'market', level: 1, price: 200 } },
  treefrog: { name: 'Tree Frog', from: { by: 'market', level: 8, price: 1000 } },
  redfox: { name: 'Red Fox', from: { by: 'market', level: 16, price: 4000 } },
  crimsonsnake: { name: 'Crimson Snake', from: { by: 'market', level: 24, price: 8000 } },
  snowyowl: { name: 'Snowy Owl', from: { by: 'market', level: 32, price: 15000 } },
  murki: { name: 'Murki', who: 'murlocs', from: { by: 'drop', types: ['murloc', 'tideseer', 'mirefin'], chance: COMPANION.common } },
  worgpup: { name: 'Worg Pup', who: 'worgs', from: { by: 'drop', types: ['worg'], chance: COMPANION.common } },
  smoulderweb: { name: 'Smoulderweb Hatchling', who: 'spiders', from: { by: 'drop', types: ['spider', 'spiderlurker'], chance: COMPANION.common } },
  razormaw: { name: 'Razormaw Hatchling', who: 'raptors', from: { by: 'drop', types: ['raptor', 'velociraptor'], chance: COMPANION.common } },
  oozeling: { name: 'Disgusting Oozeling', who: 'oozes', from: { by: 'drop', types: ['ooze', 'jadeooze', 'tarooze'], chance: COMPANION.common } },
  spritedarter: { name: 'Sprite Darter Hatchling', who: 'faerie dragons', from: { by: 'drop', types: ['faerie'], chance: COMPANION.scarce } },
  smoky: { name: "Lil' Smoky", who: 'gnomish tanks', from: { by: 'drop', types: ['gnometank'], chance: COMPANION.scarce } },
  corehound: { name: 'Core Hound Pup', who: 'fire hounds', from: { by: 'drop', types: ['firehound'], chance: COMPANION.scarce } },
  crimsonwhelp: { name: 'Crimson Whelpling', who: 'red whelps', from: { by: 'drop', types: ['whelp'], chance: COMPANION.scarce, not: [...EMERALD, ...AZURE] } },
  emeraldwhelp: { name: 'Emerald Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], chance: COMPANION.scarce, zones: EMERALD } },
  azurewhelp: { name: 'Azure Whelpling', who: 'whelps', from: { by: 'drop', types: ['whelp'], chance: COMPANION.scarce, zones: AZURE } },
  darkwhelp: { name: 'Dark Whelpling', who: 'black whelps', from: { by: 'drop', types: ['blackwhelp'], chance: COMPANION.scarce } },
  sewerrat: { name: 'Giant Sewer Rat', from: { by: 'chest', chance: COMPANION.chest } },
  snowling: { name: 'Frosty Snowling', from: { by: 'chest', chance: COMPANION.chest } },
  strider: { name: 'Clockwork Strider', from: { by: 'achievement', id: 'kills1000' } },
  hippogryph: { name: 'Hippogryph Hatchling', from: { by: 'achievement', id: 'discover200' } },
  gryphon: { name: 'Gryphon Hatchling', from: { by: 'achievement', id: 'quests100' } },
  fiendimp: { name: 'Fiendish Imp', from: { by: 'rift', tier: 1 } },
  voidling: { name: 'Voidling', from: { by: 'rift', tier: 5 } },
  netherwhelp: { name: 'Nether Whelpling', from: { by: 'rift', tier: 10 } },
};
export const COMPANION_IDS = Object.keys(COMPANIONS) as CompanionId[];
export const isCompanion = (id: unknown): id is CompanionId => typeof id === 'string' && id in COMPANIONS;

/** The companion a kill leaves, if any: one of those its kind can have here that you don't. `seed` is the kill's own, so
 *  the run's other rolls come out as they did. */
export function companionDrop(type: EnemyType, zone: ZoneKind, have: readonly string[], seed: number, big = false): CompanionId | null {
  let r: number;
  for (const id of COMPANION_IDS) {
    const f = COMPANIONS[id].from;
    if (f.by !== 'drop' || have.includes(id) || !f.types.includes(type) || (f.zones && !f.zones.includes(zone)) || f.not?.includes(zone)) continue;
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
