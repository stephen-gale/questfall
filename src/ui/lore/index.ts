// The Lore Library (Steve 2026-12-24: "a Lore Library where it has info about each zone, dungeon, boss"): what each place and boss
// is, read at the library in every capital and at the Meeting Stone. The words are in places.ts and bosses.ts; the names in them are written
// `{id}`, a zone's, a boss's or one of PEOPLE's, so one that's renamed in the game is renamed here too.
import { ROAD, stepOpen } from '../../engine/rifts';
import type { Faction } from '../../engine/sides';
import type { Recent } from '../../engine/types';
import { GUARDIANS, guardianIn, metBy, type GuardianId } from '../../engine/guardians';
import { mapOf } from '../../engine/maps';
import type { ZoneId } from '../../engine/maps/zones';
import { BIOME_LABEL } from '../../engine/names';
import type { WildKind } from '../../engine/world';
import { BOSS_LORE } from './bosses';
import { PLACE_LORE } from './places';

/** Names that are no zone's or boss's in the game, or shorter than theirs: as close to WoW's as a small change allows, as everywhere. */
export const PEOPLE: Record<string, string> = {
  kingsreach: 'Stormwind', ironforge: 'Ironforge', lordaeran: 'Lordaeron', dalaraan: 'Dalaran', gilneas: 'Gilneas', thedarkportal: 'the Dark Portal', blackrockmountain: 'Blackrock Mountain', strat: 'Stratholme',
  ulduarr: 'Ulduar', auchindounn: 'Auchindoun', draenorr: 'Draenor',
  redmasks: 'Defias', ebonpact: 'Shadow Council', deathless: 'Forsaken', oxkin: 'Tauren', draenai: 'Draenei',
  arthus: 'Arthas', uthar: 'Uther', medivhe: 'Medivh', guldann: 'Gul\'dan', nerzhull: 'Ner\'zhul', illidann: 'Illidan', kaelthos: 'Kael\'thas', thrall: 'Thrall', grom: 'Grom Hellscream', akama: 'Akama', sylvannas: 'Sylvanas', anveena: 'Anveena',
  sargaras: 'Sargeras', deathwyng: 'Deathwing', yseras: 'Ysera', malygos: 'Malygos', galakrond: 'Galakrond', grakkaron: 'Grakkarond', madrigosa: 'Madrigosa', cenarios: 'Cenarius', azhara: 'Queen Azshara',
  archimonde: 'Archimonde', kiljaeden: 'Kil\'jaeden', ragnarros: 'Ragnaros', hakkarr: 'Hakkar', gruull: 'Gruul', maulgarr: 'Maulgar', kargath: 'Kargath', blackhande: 'Blackhand', razorgorr: 'Razorgore', arugal: 'Arugal', vancleeve: 'VanCleef',
  nekrosk: 'Nek\'rosh', kryy: 'Kri', veknilosh: 'Vek\'nilash', alythess: 'Alythess', gharr: 'Garr', thaurisson: 'Thaurissan',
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
export const loreOpen = (level: number, recent: Pick<Recent, 'places' | 'rifts' | 'road'>, k: WildKind, side: Faction) => !!recent.places?.[k]?.length || ROAD.some(st => st.zone === k && stepOpen(level, recent, st.id, side));
/** A place's bosses: a raid's in the order you meet them, anywhere else its one. */
export const bossesIn = (k: WildKind, side?: Faction): GuardianId[] => mapOf(k)?.bosses?.map(b => b[0]).filter(b => metBy(b, side)) ?? [guardianIn(k)].filter(g => !!g) as GuardianId[];
