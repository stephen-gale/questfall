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

/** The capitals (Steve 2026-12-25: "Allow players of a faction to go between each using the flight master", "Each will have
 *  the same buildings and functionality"): every one is the `town` zone, and which of them it is is three bits of the town's
 *  seed, so the board, the trainers, the Meeting Stone and the rest work in whichever a character last flew to, and the
 *  Hearthstone takes them back to it. */
export type City = 'kingsreach' | 'orgrimar' | Capital;
/** Those laid out from a plan of their own (capitals/). */
export type Capital = 'ironforge' | 'darnassus' | 'exodar' | 'thunderbluff' | 'undercity' | 'silvermoon' | 'shattrath' | 'dalaran';
/** Each side's, its first the one its characters set out from; Shattrath and Dalaran are open to both. (Their order's in every save.) */
export const CITIES: Record<Faction, readonly City[]> = {
  alliance: ['kingsreach', 'ironforge', 'darnassus', 'exodar', 'shattrath', 'dalaran'],
  horde: ['orgrimar', 'thunderbluff', 'undercity', 'silvermoon', 'shattrath', 'dalaran'],
};
export const CITY_LABEL: Record<City, string> = {
  kingsreach: 'Kingsreach', ironforge: 'Ironforge Hold', darnassus: 'Darnassas', exodar: 'The Exodarr', orgrimar: 'Orgrimar', thunderbluff: 'Thunder Bluffs', undercity: 'The Under City', silvermoon: 'Silvermoone',
  shattrath: 'Shattrathe', dalaran: 'Dalaraan',
};
const CITY_BIT = 1 << 20, CITY_STEPS = 8;
/** Which of its side's capitals a seed's town is. */
export const cityOf = (seed: number): City => { const of = CITIES[sideOf(seed)]; return of[Math.floor(seed / CITY_BIT) % CITY_STEPS] ?? of[0]; };
/** A seed with its town one of its side's other capitals (one that isn't its side's: its side's first). */
export const withCity = (seed: number, city: City): number => seed + (Math.max(0, CITIES[sideOf(seed)].indexOf(city)) - Math.floor(seed / CITY_BIT) % CITY_STEPS) * CITY_BIT;
/** Its seed without a capital's bits: what every other zone's laid out from. */
export const cityless = (seed: number): number => withCity(seed, CITIES[sideOf(seed)][0]);

/** Each side's first city. */
export const CITY_NAMES: Record<Faction, string> = { alliance: CITY_LABEL.kingsreach, horde: CITY_LABEL.orgrimar };
/** The city a character's in or last flew to, by their town's seed (`State.townSeed`). */
export const cityName = (seed: number): string => CITY_LABEL[cityOf(seed)];
