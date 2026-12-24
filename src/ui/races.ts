// The playable races: what a character looks like (their own model per class, scripts/blender/race.py), picked when
// the character is made and kept with them (Profile.race). Looks only, for now: a race changes no number.
import type { ClassId } from '../engine/loot';
export type RaceId = 'human' | 'dwarf' | 'nightelf' | 'deathless' | 'orc' | 'troll' | 'gnome' | 'tauren' | 'draenei' | 'bloodelf';
export const RACES: readonly RaceId[] = ['human', 'dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'tauren', 'draenei', 'bloodelf'];
export const RACE_NAMES: Record<RaceId, string> = { human: 'Human', dwarf: 'Dwarf', nightelf: 'Nightwood Elf', deathless: 'Deathless', orc: 'Orc', troll: 'Troll', gnome: 'Gnome', tauren: 'Oxkin', draenei: 'Draenei', bloodelf: 'Blood Elf' };
export const RACE_BLURB: Record<RaceId, string> = {
  human: 'Steady and stubborn, from the city.',
  dwarf: 'Short, broad and bearded, from the mountain halls.',
  nightelf: 'Tall, violet-skinned and long-eared, from Ashen Vale.',
  deathless: 'Risen dead, free of their masters: ashen skin, eyes aglow.',
  orc: 'Green-skinned, tusked and broad, born to the war-drum.',
  troll: 'Tall, blue-skinned and tusked, a crest of red hair, from the jungle isles.',
  gnome: 'Small and clever, big-eared and bright-haired, from the tinkers\' halls.',
  tauren: 'Huge, horned and hoofed, calm as the plains they roam.',
  draenei: 'Blue-skinned, hoofed and tailed, exiles of a broken world.',
  bloodelf: 'Fair, proud and green-eyed, hungry for magic since their Sunwell fell.',
};
/** The two sides, as vanilla WoW's: on the race screen the Alliance down the left, the Horde down the right, each in
 *  WoW's order (Steve, 2026-12-15). Named as our own, not WoW's (Steve, 2026-12-16): ids stay `alliance`/`horde`. Looks only, for now: nothing in play is split by side. */
export type Faction = 'alliance' | 'horde';
export const FACTIONS: Record<Faction, { name: string; races: readonly RaceId[] }> = {
  alliance: { name: 'The Commonwealth', races: ['human', 'dwarf', 'nightelf', 'gnome', 'draenei'] },
  horde: { name: 'The Blood Pact', races: ['orc', 'deathless', 'tauren', 'troll', 'bloodelf'] },
};
export const factionOf = (r: RaceId): Faction => FACTIONS.alliance.races.includes(r) ? 'alliance' : 'horde';
/** A stored race, or Human for characters made before races (or anything unknown). */
export const raceOf = (p: { race?: string | null }): RaceId => (RACES as readonly string[]).includes(p.race ?? '') ? p.race as RaceId : 'human';
/** Which races can be each class, as in vanilla WoW (Steve, 2026-12-15): Hunters only dwarves, elves, orcs and trolls,
 *  Mages only humans, the Deathless, trolls and gnomes; orcs are Warriors, Hunters, Rogues, Warlocks or Shamans; the Oxkin (id `tauren`) Warriors, Hunters, Shamans or Druids. Dwarves are Shamans too, as from Cataclysm on (Steve, 2026-12-23). The Draenei and Blood Elves (Steve, 2026-12-24) as in The Burning Crusade. Only new characters are held to it: those made before keep their race. */
export const RACES_FOR: Record<ClassId, readonly RaceId[]> = {
  knight: ['human', 'dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'tauren', 'draenei'],
  archer: ['dwarf', 'nightelf', 'orc', 'troll', 'tauren', 'draenei', 'bloodelf'],
  mage: ['human', 'deathless', 'troll', 'gnome', 'draenei', 'bloodelf'],
  rogue: ['human', 'dwarf', 'nightelf', 'deathless', 'orc', 'troll', 'gnome', 'bloodelf'],
  priest: ['human', 'dwarf', 'nightelf', 'deathless', 'troll', 'draenei', 'bloodelf'],
  warlock: ['human', 'deathless', 'orc', 'gnome', 'bloodelf'],
  paladin: ['human', 'dwarf', 'draenei', 'bloodelf'],
  shaman: ['dwarf', 'orc', 'troll', 'tauren', 'draenei'],
  druid: ['nightelf', 'tauren'],
};
/** The races a new character may be for now: the Alliance's (Steve, 2026-12-16: the Horde out of the game until its
 *  towns are built; characters made as Horde races before keep them). */
export const ALLIANCE: readonly RaceId[] = FACTIONS.alliance.races;
export const HORDE_OPEN = false;
/** The races a class may pick on the New character screen (vanilla's, less the Horde's while it's out). */
export const racesFor = (cls: ClassId): readonly RaceId[] => RACES_FOR[cls].filter(r => HORDE_OPEN || ALLIANCE.includes(r));
