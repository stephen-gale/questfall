// The capitals besides Stormwind and Orgrimmar (Steve 2026-12-25: "Build all the capital cities, but just their main areas /
// iconic landmarks - not full scale"; "Each will have the same buildings and functionality"): Ironforge, Darnassus and the
// Exodar, Thunder Bluff, the Undercity and Silvermoon, and Shattrath and Dalaran, which are open to both sides. Each is a plan of
// its own, `<city>.json`: `open` (where you can walk, which its rim is modelled from too: scripts/blender/capital_rim.py; make
// that again after changing it), what stands where, its streets and its people. Its models are `lm_<code>_*`
// (scripts/blender/capital_<city>.py), the buildings the game asks for by name (`t_tavern_if`...) among them; what's solid of
// each is measured into solids.ts. The census: docs/capitals.md.
import { CITY_LABEL, hallsIn, type Capital, type Faction } from '../sides';
import type { Town } from '../town';
import { layOpen, outside, type Built, type OpenCity, type Spot } from './lay';
import DALARAN from './dalaran.json';
import DARNASSUS from './darnassus.json';
import EXODAR from './exodar.json';
import HALLS from './halls.json';
import IRONFORGE from './ironforge.json';
import KINGSREACH from './kingsreach.json';
import SHATTRATH from './shattrath.json';
import SILVERMOON from './silvermoon.json';
import THUNDERBLUFF from './thunderbluff.json';
import UNDERCITY from './undercity.json';
import { SOLIDS } from './solids';

/** Each one's code, in its models' names. */
export const CODE: Record<Capital, string> = { ironforge: 'if', darnassus: 'da', exodar: 'ex', thunderbluff: 'tb', undercity: 'uc', silvermoon: 'sm', shattrath: 'sh', dalaran: 'dl', kingsreach: 'sw' };
const PLANS = { ironforge: IRONFORGE, darnassus: DARNASSUS, exodar: EXODAR, thunderbluff: THUNDERBLUFF, undercity: UNDERCITY, silvermoon: SILVERMOON, shattrath: SHATTRATH, dalaran: DALARAN, kingsreach: KINGSREACH } as unknown as Record<Capital, OpenCity>;

/** The model a capital's piece is drawn from: `t_tavern_if` is lm_if_tavern. */
export const capitalModel = (kind: string): string => { const m = /^t_([a-z_]+)_(if|da|ex|tb|uc|sm|sh|dl|sw)$/.exec(kind); return m ? `lm_${m[2]}_${m[1]}` : kind; };
/** A trainer's hall, wherever it stands: Orgrimmar's own building in Thunder Bluff, Stormwind's in every other capital, for either
 *  side (`hallsIn`; Steve 2026-12-27: "Class trainers should have a single building for all cities", "the overall
 *  shape and structure should be the same"). `kind` is the piece it is there (what it's drawn from, ui/world.ts, in its new city's
 *  colours); its size, door and what's solid of it are as at home (halls.json: capitals.test.ts holds them to that). */
export interface Hall extends Built { kind: string; scale: number; sy?: number; door: number }
export const TRAINERS = HALLS as unknown as Record<Faction, Record<string, Hall>>;
const HALL = /^t_([a-z]+)_([ah])(if|da|ex|tb|uc|sm|sh|dl|sw)$/;
/** The hall a capital's piece is, and which capital's: `t_barracks_aif` is Stormwind's barracks, in Ironforge. */
export const hallAt = (kind: string): { hall: Hall; city: Capital } | undefined => {
  const m = HALL.exec(kind), hall = m && TRAINERS[m[2] === 'h' ? 'horde' : 'alliance'][m[1]];
  return hall ? { hall, city: (Object.keys(CODE) as Capital[]).find(c => CODE[c] === m![3])! } : undefined;
};
const builtOf = (kind: string): Built | undefined => {
  const hall = hallAt(kind)?.hall; if (hall) return hall;
  const solid = SOLIDS[capitalModel(kind)]; if (!solid) return undefined;
  return kind.startsWith('t_') ? { solid, door: Math.max(0, ...solid.filter(s => Math.abs(s[0]) < s[2] + 0.6).map(s => s[1] + s[2])) + 0.3 } : { solid };
};
/** How far in front of one of their buildings' middle its door is (doorOf, town.ts). */
export const capitalDoor = (kind: string): number | undefined => builtOf(kind)?.door;
/** How far a point (about the middle) is outside a capital's open ground: under 0 on it. `broad` leaves out its rope bridges. */
export const outOfCapital = (c: Capital, x: number, z: number, broad = false): number => outside(broad ? PLANS[c].open.filter(o => o[4] > 2) : PLANS[c].open, x, z);
/** Whether a point (about the middle) is in one of a capital's canals or pools. */
export const poolOf = (c: Capital, x: number, z: number): boolean => !!PLANS[c].pools?.some(([a, b, w, d, square]) => square ? Math.abs(x - a) < w && Math.abs(z - b) < d : Math.hypot((x - a) / w, (z - b) / d) < 1);
/** Which of a capital's districts a point (about the middle) is in, where its plan names them. */
export const wardOf = (c: Capital, x: number, z: number): string | undefined => PLANS[c].wards?.find(([, x0, z0, x1, z1]) => x >= x0 && x < x1 && z >= z0 && z < z1)?.[0];
/** The ground a district of a city covers: its corners, west, north, east and south. */
export const wardBox = (c: Capital, ward: string): [number, number, number, number] | undefined => { const w = PLANS[c].wards?.find(([name]) => name === ward); return w && [w[1], w[2], w[3], w[4]]; };
export const layCapital = (c: Capital): Town => {
  const spots = PLANS[c].spots.map(([kind, ...at]): Spot => [kind.replace('@', hallsIn(c)[0] + CODE[c]), ...at]);
  return layOpen({ ...PLANS[c], spots, rim: `lm_${CODE[c]}_rim_` }, builtOf, { x: 0, z: 0 }, CITY_LABEL[c]);
};
