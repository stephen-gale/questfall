// The two sides, as WoW's Alliance and Horde (shown as the Alliance and the Horde: src/ui/races.ts): which race is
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
/** The side a race is on (one unknown: the Alliance's). */
export const sideOfRace = (race: string | null | undefined): Faction => ((SIDE_RACES.horde as readonly string[]).includes(race ?? '') ? 'horde' : 'alliance');

/** The dungeons in a side's own capital, closed to the other (Steve 2026-12-28: "I don't think this dungeon should even be accessible to alliance, same with the stormwind dungeon for horde"). */
const IN_CITY: Partial<Record<string, Faction>> = { ragefire: 'horde', stockade: 'alliance' };
export const closedTo = (k: string, side: Faction | undefined): boolean => !!side && !!IN_CITY[k] && IN_CITY[k] !== side;

/** Whether the Horde can be played (its city and towns are being built: Steve 2026-12-24). Until then its races are
 *  hidden on New character, and anyone who is one already lives in Stormwind. */
export const HORDE_OPEN: boolean = true;
/** Whose world a character of this race lives in. */
export const homeSide = (race: string | null | undefined): Faction => (HORDE_OPEN ? sideOfRace(race) : 'alliance');

/** The bit a Horde character's town seed has set: above every town seed drawn (up to a million), under ZONE_STRIDE. */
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
  kingsreach: 'Stormwind', ironforge: 'Ironforge', darnassus: 'Darnassus', exodar: 'The Exodar', orgrimar: 'Orgrimmar', thunderbluff: 'Thunder Bluff', undercity: 'Undercity', silvermoon: 'Silvermoon City',
  shattrath: 'Shattrath City', dalaran: 'Dalaran',
};
/** Whose trainers' halls a city has (Steve 2026-12-27: "For horde, use alliance except" Thunder Bluff and Orgrimmar): the Horde's own there, Stormwind's in every other, whoever's in it. */
export const hallsIn = (city: City): Faction => (city === 'orgrimar' || city === 'thunderbluff' ? 'horde' : 'alliance');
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
