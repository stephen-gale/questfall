// The two sides, as WoW's Alliance and Horde (shown as the Commonwealth and the Blood Pact: src/ui/races.ts): which race is
// on which, and which side's world a seed lays out. A character's side is a bit in their town's seed, which every zone's
// seed carries (`zoneSeed`, world.ts), so whatever's handed a seed (the city, a settlement, its folk, the view) knows
// whose world it is and nothing else has to be told.
export type Faction = 'alliance' | 'horde';
export const otherSide = (side: Faction): Faction => (side === 'horde' ? 'alliance' : 'horde');

/** Each side's races, in WoW's order (ids as src/ui/races.ts's). */
export const SIDE_RACES = {
  alliance: ['human', 'dwarf', 'nightelf', 'gnome', 'draenei'],
  horde: ['orc', 'deathless', 'tauren', 'troll', 'bloodelf'],
} as const;
/** The side a race is on (one unknown: the Commonwealth's). */
export const sideOfRace = (race: string | null | undefined): Faction => ((SIDE_RACES.horde as readonly string[]).includes(race ?? '') ? 'horde' : 'alliance');

/** Whether the Blood Pact can be played (its city and towns are being built: Steve 2026-12-24). Until then its races are
 *  hidden on New character, and anyone who is one already lives in Kingsreach. */
export const HORDE_OPEN: boolean = true;
/** Whose world a character of this race lives in. */
export const homeSide = (race: string | null | undefined): Faction => (HORDE_OPEN ? sideOfRace(race) : 'alliance');

/** The bit a Blood Pact character's town seed has set: above every town seed drawn (up to a million), under ZONE_STRIDE. */
const HORDE_BIT = 1 << 23;
/** Whose world a seed lays out, any zone's or the town's own. */
export const sideOf = (seed: number): Faction => (Math.floor(seed / HORDE_BIT) % 2 ? 'horde' : 'alliance');
/** A town's seed, for a character of this side. */
export const seedFor = (townSeed: number, side: Faction): number => (townSeed % HORDE_BIT) + (side === 'horde' ? HORDE_BIT : 0);

/** Each side's city: one hand-built city each, `town` in both worlds. */
export const CITY_NAMES: Record<Faction, string> = { alliance: 'Kingsreach', horde: 'Orgrimar' };
/** The city of a character, by any of their seeds (`State.townSeed`, `worldSeed`). */
export const cityName = (seed: number): string => CITY_NAMES[sideOf(seed)];
