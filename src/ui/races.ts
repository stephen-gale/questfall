// The playable races: what a character looks like (their own model per class, scripts/blender/race.py), picked when
// the character is made and kept with them (Profile.race). Looks only, for now: a race changes no number.
import type { ClassId, ShotWith } from '../engine/loot';
import type { ZoneId } from '../engine/maps';
import { isCaster } from '../engine/loot';
import { HORDE_OPEN, SIDE_RACES, homeSide, seedFor, sideOfRace, withCity, type City, type Faction } from '../engine/sides';
export { HORDE_OPEN, type Faction };
export type RaceId = 'human' | 'dwarf' | 'nightelf' | 'deathless' | 'orc' | 'troll' | 'gnome' | 'tauren' | 'draenei' | 'bloodelf';
export const RACES: readonly RaceId[] = ['human', 'dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'tauren', 'draenei', 'bloodelf'];
export const RACE_NAMES: Record<RaceId, string> = { human: 'Human', dwarf: 'Dwarf', nightelf: 'Night Elf', deathless: 'Undead', orc: 'Orc', troll: 'Troll', gnome: 'Gnome', tauren: 'Tauren', draenei: 'Draenei', bloodelf: 'Blood Elf' };
/** Where WoW starts each race: a new character of it wakes in this zone's settlement (Steve 2026-12-26). */
export const RACE_HOME: Record<RaceId, ZoneId> = { human: 'plains', dwarf: 'dunmorogh', gnome: 'dunmorogh', nightelf: 'teldrassil', draenei: 'azuremyst', orc: 'durotar', troll: 'durotar', tauren: 'mulgore', deathless: 'tirisfal', bloodelf: 'eversong' };
/** Each race's own capital, as WoW's: where a new character's Hearthstone goes (Steve 2026-12-26), till they fly to another. */
export const RACE_CITY: Record<RaceId, City> = { human: 'kingsreach', dwarf: 'ironforge', gnome: 'ironforge', nightelf: 'darnassus', draenei: 'exodar', orc: 'orgrimar', troll: 'orgrimar', tauren: 'thunderbluff', deathless: 'undercity', bloodelf: 'silvermoon' };
/** A new character's town seed: `n` (up to a million) on their race's side, their city its capital. */
export const homeSeed = (n: number, race: RaceId): number => withCity(seedFor(n, homeSide(race)), RACE_CITY[race]);
export const RACE_BLURB: Record<RaceId, string> = {
  human: 'Steady and stubborn, from the city.',
  dwarf: 'Short, broad and bearded, from the mountain halls.',
  nightelf: 'Tall, violet-skinned and long-eared, from Ashenvale.',
  deathless: 'Risen dead, free of their masters: ashen skin, eyes aglow.',
  orc: 'Green-skinned, tusked and broad, born to the war-drum.',
  troll: 'Tall, blue-skinned and tusked, a crest of red hair, from the jungle isles.',
  gnome: 'Small and clever, big-eared and bright-haired, from the tinkers\' halls.',
  tauren: 'Huge, horned and hoofed, calm as the plains they roam.',
  draenei: 'Blue-skinned, hoofed and tailed, exiles of a broken world.',
  bloodelf: 'Fair, proud and green-eyed, hungry for magic since their Sunwell fell.',
};
/** The two sides, as vanilla WoW's: on the race screen the Alliance down the left, the Horde down the right, each in
 *  WoW's order (Steve, 2026-12-15). Named as our own, not WoW's (Steve, 2026-12-16): ids stay `alliance`/`horde` (src/engine/sides.ts). */
export const FACTIONS: Record<Faction, { name: string; races: readonly RaceId[] }> = {
  alliance: { name: 'The Alliance', races: SIDE_RACES.alliance },
  horde: { name: 'The Horde', races: SIDE_RACES.horde },
};
export const factionOf = (r: RaceId): Faction => sideOfRace(r);
/** A stored race, or Human for characters made before races (or anything unknown). */
export const raceOf = (p: { race?: string | null }): RaceId => (RACES as readonly string[]).includes(p.race ?? '') ? p.race as RaceId : 'human';
/** Men and women (Steve 2026-12-26). Each class's figure is one or the other as KayKit made it (the Knight's a man; the Rogue's and
 *  the Mage's women): a character who has never chosen is as their class's is. */
export type Sex = 'he' | 'she';
export const bornAs = (cls: ClassId): Sex => isCaster(cls) || cls === 'archer' || cls === 'rogue' || cls === 'druid' ? 'she' : 'he';
export const sexOf = (p: { cls: ClassId; sex?: string | null }): Sex => p.sex === 'he' || p.sex === 'she' ? p.sex : bornAs(p.cls);
export const SEX_NAMES: Record<Sex, string> = { he: 'Male', she: 'Female' };

/** What a Hunter of each race shoots with: what WoW starts theirs out with (Steve 2026-12-26). Dwarves and Tauren a gun, the Draenei a
 *  crossbow, the rest a bow. */
const SHOTS: Partial<Record<RaceId, ShotWith>> = { dwarf: 'gun', tauren: 'gun', draenei: 'crossbow' };
export const shotOf = (p: { race?: string | null }): ShotWith => SHOTS[raceOf(p)] ?? 'bow';
/** Which races can be each class, as in vanilla WoW (Steve, 2026-12-15): Hunters only dwarves, elves, orcs and trolls,
 *  Mages only humans, the Forsaken, trolls and gnomes; orcs are Warriors, Hunters, Rogues, Warlocks or Shamans; the Tauren (id `tauren`) Warriors, Hunters, Shamans or Druids. The Draenei and Blood Elves (Steve, 2026-12-24) as in The Burning Crusade: the Draenei are the Alliance's only Shamans (dwarves were from 2026-12-23 until Steve took them off, 2026-12-25). Only new characters are held to it: those made before keep their race. */
export const RACES_FOR: Record<ClassId, readonly RaceId[]> = {
  knight: ['human', 'dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'tauren', 'draenei'],
  archer: ['dwarf', 'nightelf', 'orc', 'troll', 'tauren', 'draenei', 'bloodelf'],
  mage: ['human', 'deathless', 'troll', 'gnome', 'draenei', 'bloodelf'],
  rogue: ['human', 'dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'bloodelf'],
  priest: ['human', 'dwarf', 'nightelf', 'deathless', 'troll', 'draenei', 'bloodelf'],
  warlock: ['human', 'deathless', 'orc', 'gnome', 'bloodelf'],
  paladin: ['human', 'dwarf', 'draenei', 'bloodelf'],
  shaman: ['orc', 'troll', 'tauren', 'draenei'],
  druid: ['nightelf', 'tauren'],
  dreadknight: RACES,
};
/** The Alliance's (all a new character may be if `HORDE_OPEN` is off). */
export const ALLIANCE: readonly RaceId[] = FACTIONS.alliance.races;
/** The races a class may pick on the New character screen (WoW's). */
export const racesFor = (cls: ClassId): readonly RaceId[] => RACES_FOR[cls].filter(r => HORDE_OPEN || ALLIANCE.includes(r));
