// The capitals besides Stormwind and Orgrimmar (Steve 2026-12-25: "Build all the capital cities, but just their main areas /
// iconic landmarks - not full scale"; "Each will have the same buildings and functionality"): Ironforge, Darnassus and the
// Exodar, Thunder Bluff, the Undercity and Silvermoon, and Shattrath and Dalaran, which are open to both sides. Each is a plan of
// its own, `<city>.json`: `open` (where you can walk, which its rim is modelled from too: scripts/blender/capital_rim.py; make
// that again after changing it), what stands where, its streets and its people. Its models are `lm_<code>_*`
// (scripts/blender/capital_<city>.py), the buildings the game asks for by name (`t_tavern_if`...) among them; what's solid of
// each is measured into solids.ts. The census: docs/capitals.md.
import type { ClassId } from '../loot';
import { CITY_LABEL, type Capital } from '../sides';
import type { Town } from '../town';
import { layOpen, outside, type Built, type OpenCity } from './lay';
import DALARAN from './dalaran.json';
import DARNASSUS from './darnassus.json';
import EXODAR from './exodar.json';
import IRONFORGE from './ironforge.json';
import SHATTRATH from './shattrath.json';
import SILVERMOON from './silvermoon.json';
import THUNDERBLUFF from './thunderbluff.json';
import UNDERCITY from './undercity.json';
import { SOLIDS } from './solids';

/** Each one's code, in its models' names. */
export const CODE: Record<Capital, string> = { ironforge: 'if', darnassus: 'da', exodar: 'ex', thunderbluff: 'tb', undercity: 'uc', silvermoon: 'sm', shattrath: 'sh', dalaran: 'dl' };
const PLANS = { ironforge: IRONFORGE, darnassus: DARNASSUS, exodar: EXODAR, thunderbluff: THUNDERBLUFF, undercity: UNDERCITY, silvermoon: SILVERMOON, shattrath: SHATTRATH, dalaran: DALARAN } as unknown as Record<Capital, OpenCity>;

/** The model a capital's piece is drawn from: `t_tavern_if` is lm_if_tavern. */
export const capitalModel = (kind: string): string => { const m = /^t_([a-z_]+)_(if|da|ex|tb|uc|sm|sh|dl)$/.exec(kind); return m ? `lm_${m[2]}_${m[1]}` : kind; };
const builtOf = (kind: string): Built | undefined => {
  const solid = SOLIDS[capitalModel(kind)]; if (!solid) return undefined;
  return kind.startsWith('t_') ? { solid, door: Math.max(0, ...solid.filter(s => Math.abs(s[0]) < s[2] + 0.6).map(s => s[1] + s[2])) + 0.3 } : { solid };
};
/** How far in front of one of their buildings' middle its door is (doorOf, town.ts). */
export const capitalDoor = (kind: string): number | undefined => builtOf(kind)?.door;
/** How far a point (about the middle) is outside a capital's open ground: under 0 on it. `broad` leaves out its rope bridges. */
export const outOfCapital = (c: Capital, x: number, z: number, broad = false): number => outside(broad ? PLANS[c].open.filter(o => o[4] > 2) : PLANS[c].open, x, z);
export const layCapital = (c: Capital): Town => layOpen({ ...PLANS[c], rim: `lm_${CODE[c]}_rim_` }, builtOf, { x: 0, z: 0 }, CITY_LABEL[c]);

/** Where each class learns in each capital: the start of its building's kind, and what it's called. WoW's own halls, near
 *  enough by name, where it has one there; a class it never let in learns with those nearest its own trade. The Rogue's is
 *  each one's tavern (Steve 2026-12-27), by its WoW name where it has one. */
type Halls = Record<ClassId, readonly [piece: string, name: string]>;
const halls = (h: Record<string, [ClassId[], string]>): Halls => Object.fromEntries(Object.entries(h).flatMap(([piece, [who, name]]) => who.map(c => [c, [`t_${piece}_`, name]]))) as unknown as Halls;
export const HALLS: Record<Capital, Halls> = {
  ironforge: halls({ barracks: [['knight', 'archer', 'dreadknight'], 'Hall of Arms'], sanctum: [['mage', 'priest', 'paladin'], 'Hall of Mysteries'], den: [['warlock'], 'The Forlorn Cavern'], hold: [['druid', 'shaman'], 'Hall of Explorers'], tavern: [['rogue'], 'Stonefire Tavern'] }),
  darnassus: halls({ barracks: [['knight', 'dreadknight'], "Warrior's Terrace"], church: [['priest', 'paladin', 'mage'], 'Temple of the Moon'], grove: [['druid', 'shaman', 'archer'], 'Cenarion Enclave'], den: [['warlock'], "Rogues' Den"], tavern: [['rogue'], 'inn'] }),
  exodar: halls({ barracks: [['knight', 'archer', 'dreadknight'], 'Ring of Arms'], church: [['paladin', 'priest'], 'The Vault of Lights'], sanctum: [['mage', 'warlock'], 'Hall of the Mystics'], totems: [['shaman', 'druid'], 'The Crystal Hall'], tavern: [['rogue'], 'inn'] }),
  thunderbluff: halls({ barracks: [['knight', 'archer', 'dreadknight'], "Hunter's Hall"], grove: [['druid'], 'Hall of Elders'], hold: [['shaman', 'paladin'], 'Hall of Spirits'], hall: [['priest', 'mage', 'warlock'], 'The Pools of Vision'], tavern: [['rogue'], 'inn'] }),
  undercity: halls({ barracks: [['knight', 'archer', 'dreadknight'], 'War Quarter'], sanctum: [['mage', 'warlock', 'priest', 'paladin'], 'Temple of the Damned'], hall: [['druid', 'shaman'], 'The Apothecarium'], tavern: [['rogue'], 'inn'] }),
  silvermoon: halls({ barracks: [['knight', 'archer', 'druid', 'dreadknight'], "Farstrider Square"], sanctum: [['mage', 'priest'], 'Sunfury Spire'], church: [['paladin', 'shaman'], 'Blood Knight Headquarters'], den: [['warlock'], "Murder Row"], tavern: [['rogue'], "Wayfarer's Rest"] }),
  shattrath: halls({ church: [['priest', 'paladin', 'shaman'], 'Shrine of Unending Light'], sanctum: [['mage', 'warlock'], "The Seer's Library"], barracks: [['knight', 'archer', 'druid', 'dreadknight'], 'Lower City'], tavern: [['rogue'], "World's End Tavern"] }),
  dalaran: halls({ sanctum: [['mage', 'priest', 'warlock'], 'The Violet Citadel'], barracks: [['knight', 'dreadknight'], 'The Violet Hold'], church: [['paladin', 'shaman', 'archer', 'druid'], 'The Silver Enclave'], tavern: [['rogue'], 'Legerdemain Lounge'] }),
};
