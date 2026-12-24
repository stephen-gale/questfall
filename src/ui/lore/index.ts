// The Lore Library (Steve 2026-12-24: "a Lore Library where it has info about each zone, dungeon, boss"): what each place and boss
// is, read from the pause menu and at the Meeting Stone. The words are in places.ts and bosses.ts; the names in them are written
// `{id}`, a zone's, a boss's or one of PEOPLE's, so one that's renamed in the game is renamed here too.
import { ROAD, stepOpen } from '../../engine/rifts';
import type { Recent } from '../../engine/types';
import { GUARDIANS, guardianIn, type GuardianId } from '../../engine/guardians';
import { mapOf } from '../../engine/maps';
import type { ZoneId } from '../../engine/maps/zones';
import { BIOME_LABEL } from '../../engine/names';
import type { WildKind } from '../../engine/world';
import { BOSS_LORE } from './bosses';
import { PLACE_LORE } from './places';

/** Names that are no zone's or boss's in the game, or shorter than theirs: as close to WoW's as a small change allows, as everywhere. */
export const PEOPLE: Record<string, string> = {
  kingsreach: 'Kingsreach', ironforge: 'Ironforge Hold', lordaeran: 'Lordaeran', dalaraan: 'Dalaraan', gilneas: 'Gilneras', thedarkportal: 'the Dark Portal', blackrockmountain: 'Blackrock Mountain', strat: 'Strathholme',
  ulduarr: 'Ulduarr', auchindounn: 'Auchindounn', draenorr: 'Draenorr',
  redmasks: 'Redmasks', ebonpact: 'Ebonpact', deathless: 'Deathless', oxkin: 'Oxkin', draenai: 'draenai',
  arthus: 'Arthus', uthar: 'Uthar', medivhe: 'Medivhe', guldann: 'Gul\'dann', nerzhull: 'Ner\'zhull', illidann: 'Illidann', kaelthos: 'Kael\'thos', thrall: 'Thral', grom: 'Grom Hellscreem', akama: 'Akamma', sylvannas: 'Sylvannas', anveena: 'Anveenah',
  sargaras: 'Sargaras', deathwyng: 'Deathwyng', yseras: 'Yseras', malygos: 'Malygus', galakrond: 'Galakronde', grakkaron: 'Grakkarondh', madrigosa: 'Madrigossa', cenarios: 'Cenarios', azhara: 'Queen Azhara',
  archimonde: 'Archimonde', kiljaeden: 'Kil\'jaedenn', ragnarros: 'Ragnarros', hakkarr: 'Hakkarr', gruull: 'Gruull', maulgarr: 'Maulgarr', kargath: 'Kargoth', blackhande: 'Blackhande', razorgorr: 'Razorgorr', arugal: 'Arugal', vancleeve: 'VanCleeve',
  nekrosk: 'Nek\'rosk', kryy: 'Krii', veknilosh: 'Vek\'nilosh', alythess: 'Alythes', gharr: 'Gharr', thaurisson: 'Thaurisson',
};
const nameOf = (id: string): string | undefined => PEOPLE[id] ?? (id in GUARDIANS ? GUARDIANS[id as GuardianId].name : BIOME_LABEL[id as ZoneId]);
/** A name put into the words: a "The" of its own only big where a sentence starts, and not doubled. */
export const fillNames = (text: string) => text.replace(/\{(\w+)\}/g, (all, id: string, at: number) => {
  const name = nameOf(id);
  if (!name) return all;
  return at === 0 || /[.:?!] $/.test(text.slice(0, at)) ? name[0].toUpperCase() + name.slice(1) : name.replace(/^The /, 'the ');
});

export const placeLore = (k: WildKind) => fillNames(PLACE_LORE[k]);
export const bossLore = (b: GuardianId) => fillNames(BOSS_LORE[b]);
/** Whether a place's lore can be read (Steve 2026-12-24: "Open as you unlock them, not beat"): a zone's once you've set foot in it (every
 *  one is open to go to), a dungeon's or raid's once it's open at the Meeting Stone. */
export const loreOpen = (level: number, recent: Pick<Recent, 'places' | 'rifts' | 'road'>, k: WildKind) => !!recent.places?.[k]?.length || ROAD.some(st => st.zone === k && stepOpen(level, recent, st.id));
/** A place's bosses: a raid's in the order you meet them, anywhere else its one. */
export const bossesIn = (k: WildKind): GuardianId[] => mapOf(k)?.bosses?.map(b => b[0]) ?? [guardianIn(k)].filter(g => !!g) as GuardianId[];
