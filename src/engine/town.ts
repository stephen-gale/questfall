// The walled towns, built from KayKit's Medieval Hexagon pack. Your city, the one you set out from (four times the first
// town's size), is a zone of its own, kept from run to run (its name, its roof colour, which buildings it has and where
// come from its seed, which only "New town" changes), so you get to know it: barracks and an archery range by its north
// wall, watchtowers along its walls, its south, east and west gates walled up, the grand north one shut.
// Every zone out in the wild has a small settlement where you land: a few houses and buildings inside a wall with a gate
// open, and the flight master.
import { FLIER, settlers, type Beast, type Share } from './peoples';
import { capitalDoor } from './capitals';
import { CITY_NAMES, hallsIn, type City, type Faction } from './sides';
import { MEETING } from './meeting';
import { grid } from './posts';
import { orgDoor } from './orgrimar';
import { YARD, isTall, pactDoor, pactRoom, pactSolids } from './pactTowns';
import type { Job } from './townLife';
import type { Vec } from './types';
import { rand } from './rng';
import { OVERLOOK } from './tuning';
import { awayOf, settleOf, settleBits, type Settle } from './settlements';
import { FLY_OUT, GREEN, WAY, WAYS, type Way } from './townLies';

/** How big the pack's pieces are drawn: a wall section 8 m long and 4.4 m high, a cottage about 3.7 m tall. */
export const TOWN_SCALE = 4;
/** How much bigger than the pack has them the buildings are drawn (houses, tavern, smithy, church, market, mill, the
 *  trainers' halls; not the walls, towers or clutter): Steve, 2026-12-17, "scale the buildings up". */
export const BUILDING = 1.3;
/** The city's walls: a rectangle WIDE (x) by DEEP (z), in 8 m sections (14 along the north and south, 8 along the sides;
 *  grown from 64 × 48 with the buildings, 2026-12-17, and from 96 wide for room round the Shaman's circle, 2026-12-23). */
export const TOWN = { wide: 112, deep: 64, seg: 8 };
/** How far CITY_PLAN's metres are stretched to fit the bigger buildings (about the square, plan (-4, 4), where the gates' streets cross). */
const CITY_STRETCH = { x: 1.4, z: 4 / 3 };

export type Side = 'n' | 's' | 'e' | 'w';
/** The city's grand north gate (lm_city_gate, scripts/blender/city_gate.py): how big it's drawn, its towers' offset and
 *  bulk (to bump into), and the statues out along the road: how many pairs, how far either side, the first's distance
 *  out and between them. */
/** The gate warden (Steve 2026-12-18): just inside the grand north gate, `side` m east of the avenue and `in` m in: he
 *  sends a new character, back from their trainer, on to Goldshire. */
export const HERALD = { side: 3.4, in: 5.5 };
/** Each class's trainer: the start of its building's kind (the UI's CLASS_UI uses these too), the same building in every city
 *  (Steve 2026-12-27; capitals/index.ts, TRAINERS): Stormwind's, but in Orgrimmar and Thunder Bluff, which have the Horde's own (orgrimar.ts). */
const TRAINER_PIECE: Record<string, string> = { knight: 't_barracks_', archer: 't_archery_', mage: 't_sanctum', rogue: 't_tavern_', priest: 't_church_', warlock: 't_hall_', paladin: 't_church_', shaman: 't_totems_', druid: 't_grove_', dreadknight: 't_barrow_' };
const HORDE_PIECE: Record<string, string> = { ...TRAINER_PIECE, paladin: 't_hold_', shaman: 't_hold_' };
export const trainerPiece = (cls: string, city: City): string => (hallsIn(city) === 'horde' ? HORDE_PIECE : TRAINER_PIECE)[cls] ?? 't_barracks_';
export const GRAND = { scale: 1.12, tower: 6.05, towerR: 3.0, statues: 3, across: 5, first: 8, apart: 6.5 };
export const SIDE_OUT: Record<Side, Vec> = { n: { x: 0, z: -1 }, s: { x: 0, z: 1 }, w: { x: -1, z: 0 }, e: { x: 1, z: 0 } };

// (Not the world's own Prop, to keep this file free of world.ts: the same shape.)
interface Piece { kind: string; x: number; z: number; rot: number; scale: number; r: number; sy?: number }

/** How many quest givers stand in each settlement out in the wild (the zone's three quests, one each). The city has one,
 *  the gate warden (HERALD). */
export const GIVER_SPOTS = 3;

export interface Town {
  name: string;
  wide: number; deep: number; // (its walls' size)
  colour: 'blue' | 'red' | 'green' | 'yellow';
  x: number; z: number; // the middle (the square)
  gates: { side: Side; at: Vec }[]; // the gates, the first the one you start by (the city: its walled-up south one, left out, marked where you land)
  start: Vec; // just inside the first gate
  streets: [Vec, Vec][]; // (worn to soil)
  lanes: [Vec, Vec][]; // a narrower path from each building's door to the nearest street (worn to soil too)
  pieces: Piece[]; // walls, towers, buildings and clutter; kinds starting `_` are invisible (the walls' collision)
  /** The townsfolk (only for show: nothing in the game touches them): where each stands and faces, and for those who
   *  walk the streets, the points they walk between, back and forth. */
  folk: { kind: string; at: Vec; face: number; walk?: Vec[]; giver?: number; flight?: boolean; job?: Job; talk?: boolean; with?: number }[]; // (what they do all day: townLife.ts; `talk`: in a knot of people talking; `with`: beside whom they walk)
  /** Where the quest givers stand (among the folk, `giver` their index): three in a settlement, the gate warden in the city. */
  givers: Vec[];
  /** Where the Hearthstone brings you: outside the tavern's door. */
  hearth: Vec;
  /** The flight master, near the gate you start by (his beast's banner behind him): where he stands and faces, where you
   *  land flying in, and what he keeps on the roost beside him (peoples.ts, FLIERS). */
  flight: { at: Vec; face: number; land: Vec; roost?: { at: Vec; face: number }; beast?: Beast };
  /** Where the quest board stands: a settlement's by the middle of its green (`boardSpot`). */
  board?: Vec;
  /** Cut into rock rather than walled (Orgrimmar): nothing grows round it, only its own cliffs. */
  canyon?: boolean;
}

/** How far in front of the flight master and his gryphon must be clear of houses and walls (metres). */
const OUTWARD = 5;
/** You land (and a new character starts) this far from him, `turn` round from straight in front, away from his beast (or the other way, if something stands there): clear of him and his wing, which hid you from above at 1.8 m in front. */
const LANDING = { out: 3.6, turn: 0.6, clear: 0.9 };
/** The flight master's roost: how far from him its middle is, the room it takes, how wide it's solid. */
const ROOST = { gap: 3, r: 1.5, solid: 1.3 };
/** A roost, solid where it stands: the bats' is only a post at its back. */
export function roostPieces(beast: Beast, at: Vec, face: number): Town['pieces'] {
  const kind = `lm_roost_${beast}`, piece = { kind, x: at.x, z: at.z, rot: face, scale: 1 };
  return beast === 'bat' ? [{ ...piece, r: 0 }, { kind: '_wall', x: at.x - Math.sin(face) * 1.3, z: at.z - Math.cos(face) * 1.3, rot: 0, scale: 1, r: 0.7 }] : [{ ...piece, r: ROOST.solid }];
}

/** The city's townsfolk, and the dungeon camps' (the settlements' are their own peoples: peoples.ts): Alliance folk (Steve, 2026-12-16), humans and as many dwarves, gnomes and Night Elves, all in
 *  medieval clothes (Steve, 2026-12-18: `folk_<outfit>_<race>`, scripts/blender/townsfolk.py). The races' heroes in their
 *  adventuring gear (`folk_<figure>_<race>`) are left to the quest givers who'd wear it (wardens, sergeants, sentinels). */
export const FOLK = ['folk_cook_human', 'folk_elder_human', 'folk_lady_human', 'folk_worker_human', 'folk_goodwife_human', 'folk_man_human', 'folk_woman_human', 'folk_lass_human',
  'folk_worker_dwarf', 'folk_man_dwarf', 'folk_goodwife_dwarf', 'folk_woman_dwarf', 'folk_man_gnome', 'folk_cook_gnome', 'folk_lass_gnome',
  'folk_woman_gnome', 'folk_elder_nightelf', 'folk_man_nightelf', 'folk_lady_nightelf', 'folk_woman_nightelf'];

/** The city's name (it's one city, the same for everyone: Steve, 2026-12-16). */
export const CITY_NAME = CITY_NAMES.alliance;
const NAMES = ['Ashford', 'Brindlemere', 'Cobble Hythe', 'Dunwick', 'Elderholt', 'Fallowmere', 'Greystone', 'Hollowbrook', 'Ivyreach',
  'Kestrel Cross', 'Larkspur', 'Millbridge', 'Northfold', 'Oakhollow', 'Pennycross', 'Quillford', 'Ravensmoor', 'Saltmarsh', 'Thornbury',
  'Underhill', 'Vale End', 'Westmere', 'Wyncombe', 'Yarrowby'];
/** The settlements' names (none the same as a city's). */
const HAMLETS = ['Alder Rest', 'Bramblegate', 'Cinderfold', 'Deepwatch', 'Emberstead', 'Fernhold', 'Gallows Hill', 'Hawksrest', 'Ironmoor',
  'Jackdaw Post', 'Kingsfoot', 'Lantern Hold', 'Mossbank', 'Nettlestead', 'Outwatch', 'Pikestaff', 'Redhollow', 'Stonewatch', 'Tallowby',
  'Wayfarer\'s Rest', 'Wolfsbane Post', 'Yew Hollow'];

/** Each building's footprint (a radius, in m, at TOWN_SCALE: how much room it wants and what you bump into). */
const SIZE: Record<string, number> = Object.fromEntries(Object.entries({ home_a: 2.0, home_b: 2.3, tavern: 2.9, blacksmith: 2.9, church: 2.5, market: 3.8, well: 1.5, windmill: 2.4, lumbermill: 3.0, barracks: 4.7, archery: 5.2, sanctum: 3.5, hall: 2.8, grove: 3.4, totems: 3.3, barrow: 3.5, library: 3.3 }).map(([k, v]) => [k, v * BUILDING]));
/** The homes' and the tavern's footprints (half across, half deep, the door on the front), solid as invisible posts down
 *  the long way (`solid` in layTown), not just a circle round the middle. */
const FOOT: Record<string, [number, number]> = { home_a: [1.8 * BUILDING, 1.8 * BUILDING], home_b: [2.0 * BUILDING, 2.0 * BUILDING], tavern: [2.6 * BUILDING, 2.6 * BUILDING] };
/** A home's or the tavern's footprint by its piece's kind, for the map. */
export const footprint = (kind: string) => FOOT[/^t_(home_[ab]|tavern)_/.exec(kind)?.[1] ?? ''];
/** The buildings no circle fits, solid where they're seen to stand ([x, z toward the door, r], m, as drawn): the market's stalls, the archery
 *  range's yard, hut and fence, the barracks, the great oak's roots, the ring of stones. (Steve, 2026-12-25: no invisible walls; plans from `PLAN=` scripts/playtest/walls.ts.) */
const POSTS: Record<string, [number, number, number][]> = {
  market: [...grid(-5, 5.3, -3.2, 0.3, 1.2), ...grid(-4.9, 3.9, 0, 3, 1.2), [-1.5, -3.2, 1], [0.5, -3.2, 1]],
  archery: [...grid(-7, 6.5, -5.6, -0.1, 1.3), ...grid(1.5, 5.4, -2, 2.4, 1.2), ...grid(-7.1, -4.4, 0, 5.8, 1.2), [4, -6.2, 0.8]],
  barracks: [...grid(-6, 6, -6, 5.9, 1.5), ...grid(-3.8, 1.8, 4.5, 6.9, 1.1)],
  grove: [[0, -1, 2.9], [-3.9, -1.2, 0.7], [3.9, -1.2, 0.7]],
  totems: [[0, -1.4, 3], [-3.4, 0.4, 1.1], [3.7, 0.4, 1.1]],
  library: [...grid(-3.7, 3.7, -2.45, 2.7, 1.1), [-0.7, 2.6, 0.9], [0.7, 2.6, 0.9], [-1.95, 3.45, 0.35], [2.1, 3.3, 0.5]],
};
/** How far `p` is from a building: from its walls (the circle it's solid by, or the posts set down straight after it) or its door, whichever is nearer. */
export function offWalls(pieces: readonly Piece[], b: Piece, p: Vec): number {
  const from = (q: Piece) => Math.max(0, Math.hypot(q.x - p.x, q.z - p.z) - q.r);
  if (b.r) return from(b);
  const door = doorOf(b, 0); let near = Math.hypot(door.x - p.x, door.z - p.z);
  for (let n = pieces.indexOf(b) + 1; n > 0 && pieces[n]?.kind === '_wall'; n++) near = Math.min(near, from(pieces[n]));
  return near;
}
/** The Wizard's Sanctum's size, drawn (its model is built 24 m tall; Steve found that huge beside the rest, then two thirds small beside the barracks). */
const SANCTUM_SCALE = 0.8;
/** The Slaughtered Lamb's (the Halloween pack's crypt, dark): just bigger than a house (Steve, 2026-12-16), about 4.5 by 6 m and 6 m tall. */
const HALL_SCALE = 0.75;
/** The Meeting Stone in the city's square: how big it's drawn, how wide it's solid (its flags, m), and how far out the
 *  waystones round it stand (scripts/blender/meeting_ring.py). */
/** Buildings drawn bigger than the pack has them (its barracks and archery range are made to fit one hex, as small as a
 *  cottage): how much bigger, and a little taller again so they don't look squat. */
const GROW: Record<string, number> = { barracks: 1.6, archery: 1.6 };
const GROW_TALL = 1.15;
/** A settlement's walls (Steve, 2026-12-17: roomier, the same buildings; was 32 × 24). Its map (maps/index.ts) clears this and a cell all round. */
export const SETTLEMENT = { wide: 48, deep: 32 };
/** Which zones' settlements stand inside walls (Steve, 2026-12-17: "Not every settlement needs walls and gates though.
 *  Match the vibe of the zone"): those whose WoW town is a walled or fortified one (the Crossroads' palisade, Menethil's
 *  keep, Feathermoon Stronghold, Gadgetzan, Everlook, Light's Hope Chapel). The rest are open villages and camps, banners on
 *  posts where their gates would be. */
export const WALLED: Record<string, boolean> = { barrens: true, swamp: true, forest: true, desert: true, snow: true, epl: true,
  dustwallow: true, wetlands: true, blastedlands: true, badlands: true, durotar: true,
  borean: true, howlingfjord: true, dragonblight: true, icecrown: true, wintergrasp: true,
  hellfire: true, terokkar: true, netherstorm: true, shadowmoon: true };
/** How far out the door of one of the Horde's buildings is (Orgrimmar's, or its towns'). */
const ownDoor = (kind: string) => orgDoor(kind) ?? pactDoor(kind) ?? capitalDoor(kind);
/** Whether a side's town in a zone is walled: with its people's own fence, its own palisade, or as its WoW town is. */
export const walledOf = (k: string, side: Faction) => { const away = awayOf(k, side), kit = settleOf(k, side)?.kit; return kit ? !!kit.wall : away ? !!away.stakes : !!WALLED[k]; };
/** How many things stand about between a settlement's houses. */
const SETTLE_BITS = 22;
/** How many of its people's own things stand about a Horde town, and how many spots are tried for each: it goes in the barest. */
const YARD_BITS = 16, YARD_TRIES = 300;
/** What's being laid out: your city, a wild zone's settlement, or the camp pitched at a dungeon's way in. */
export type TownKind = 'city' | 'settlement' | 'camp';

/** Which way a building's door faces: south (toward the camera), north, east or west. */
const DOOR = { s: 0, n: Math.PI, e: Math.PI / 2, w: -Math.PI / 2 } as const;
/** The city's own streets beyond the gates' (in plan metres from the walls' middle, x mirrored: the plan has its main
 *  avenue at x -4, the game's south gate at +4): the square, the avenue on north through the garrison to the grand north
 *  gate in the middle of the north wall (Steve 2026-12-17), the street along the garrison's front, a lane down each side
 *  and a street along the south. */
const CITY_STREETS: [[number, number], [number, number]][] = [
  [[-4, 4], [-4, -23]], [[-32, -7], [31, -7]], [[-9, 0.25], [1, 0.25]], [[-9, 2.75], [1, 2.75]], [[-9, 5.25], [1, 5.25]], [[-9, 7.75], [1, 7.75]], // (the square: the Meeting Stone in the middle)
  [[-20, -7], [-20, 15]], [[16, -7], [16, 15]], [[-33, 15], [33, 15]],
  [[-33, 4], [-9, 4]], [[1, 4], [33, 4]], // (the street across, either side of the square: its gates walled up, Steve 2026-12-18)
];
/** The city, building by building (Steve, 2026-12-16: hand-built, one city for everyone). In plan metres (see
 *  CITY_STREETS) and the way each door faces. North (the top): the garrison either side of the avenue on to the north
 *  gate: the barracks and the archery range, the Wizard's Sanctum by the north-east corner with the Ebon Hold in it (the Death Knight's), the
 *  Slaughtered Lamb tucked into the north-west one. Between the garrison street and the gates' street: the well, the tavern, the smithy, the
 *  Lore Library, the lumber mill and houses, and the Meeting Stone in the square. South of it: the market and the church either side of the square (the church's door to the south street and the camera, Steve 2026-12-24), the Tree Shrine by the west wall, the Stormstone Circle by the east, and rows of
 *  houses facing their streets. */
const CITY_PLAN: [string, number, number, keyof typeof DOOR][] = [
  // The garrison.
  ['t_sanctum_colour', 25, -15, 's'], ['t_barracks_colour', -18, -15.5, 's'], ['t_archery_colour', 10, -16.5, 's'],
  ['t_weaponrack', -21, -9.6, 's'], ['t_weaponrack', -15, -9.6, 's'], ['t_target', 7, -9.6, 's'], ['t_target', 10, -9.6, 's'], ['t_target', 13, -9.6, 's'],
  ['t_barrow_mound', 34, -16.5, 's'], ['t_hall_dark', -33, -18, 's'],
  ['tree_b', -10.5, -14, 's'], ['tree_a', -10.5, -19.5, 's'], ['tree_a', 1.5, -12.5, 's'], ['tree_b', 2, -18.5, 's'],
  // Between the garrison street and the gates' street.
  ['t_well_colour', -13, -1.5, 's'], ['tree_b', -16, -4, 's'], ['tree_a', -10, -4.5, 's'], ['t_tavern_colour', 4, -1.5, 's'], ['t_blacksmith_colour', 12, -1.5, 's'],
  ['t_library_colour', 20.8, -1.5, 's'], ['t_lumbermill_colour', 27.2, -1.5, 's'], ['t_home_a_colour', 32.4, -1.5, 's'], ['t_home_b_colour', -26.5, -4, 'e'], ['t_home_a_colour', -26.5, 1, 'e'],
  // The market just off the square, its stalls facing the flight master (Steve 2026-12-21: the first thing you reach back
  // from a zone).
  ['t_market_colour', 5.4, 9.9, 's'],
  // The Meeting Stone, in the middle of the square where the streets meet, in a round of paving of its own (Steve
  // 2026-12-24: "it stands on its own and looks intentional"): the dungeons are picked at it.
  ['t_meeting_stone', -4, 4, 's'], ['t_meeting_ring', -4, 4, 's'],
  // South of the gates' street: the church on the square, the Tree Shrine by the west wall, a row of houses, the Stormstone Circle by the east.
  ['t_church_colour', -13, 8.8, 's'], ['t_grove_oak', -26.5, 10, 'e'],
  ['t_home_b_colour', 11.8, 8.2, 'n'],
  ['t_home_b_colour', 18.8, 8.2, 'n'], ['t_home_a_colour', 23.2, 8.2, 'n'], ['t_totems_stone', 32.2, 9.9, 's'],
  ['tree_a', 13.5, 11.5, 's'], ['tree_b', -17, 12, 's'], ['tree_b', -9.6, 12.4, 's'],
  // Along the south street.
  ['t_home_b_colour', -27, 19.4, 'n'], ['t_home_a_colour', -21.6, 19.4, 'n'], ['t_home_b_colour', -16.2, 19.4, 'n'], ['t_home_a_colour', -10.8, 19.4, 'n'],
  ['t_home_a_colour', 1.4, 19.4, 'n'], ['t_home_b_colour', 6.8, 19.4, 'n'], ['t_home_a_colour', 12.2, 19.4, 'n'],
  ['t_home_b_colour', 17.6, 19.4, 'n'], ['t_home_a_colour', 23, 19.4, 'n'], ['t_home_b_colour', 28.4, 19.4, 'n'],
];

/** A CITY_PLAN spot (plan metres) in the game, about the walls' middle `mid`: x mirrored, stretched about the square. */
const cityAt = (mid: Vec, dx: number, dz: number): Vec => ({ x: mid.x - (-4 + (dx + 4) * CITY_STRETCH.x), z: mid.z + 4 + (dz - 4) * CITY_STRETCH.z });

export const segDist = (p: Vec, a: Vec, b: Vec) => {
  const dx = b.x - a.x, dz = b.z - a.z, l2 = dx * dx + dz * dz, t = l2 ? Math.max(0, Math.min(1, ((p.x - a.x) * dx + (p.z - a.z) * dz) / l2)) : 0;
  return Math.hypot(p.x - (a.x + dx * t), p.z - (a.z + dz * t));
};

/** The way from `a` to `b` round a circle (middle `c`, radius `rr`), by the shorter side: the points on it to walk by. */
function round(c: Vec, rr: number, a: Vec, b: Vec): Vec[] {
  const aa = Math.atan2(a.z - c.z, a.x - c.x), ab = Math.atan2(b.z - c.z, b.x - c.x);
  const d = Math.atan2(Math.sin(ab - aa), Math.cos(ab - aa)), n = Math.max(1, Math.ceil(Math.abs(d) / (Math.PI / 4)));
  return Array.from({ length: n + 1 }, (_, k) => { const t = aa + d * k / n; return { x: c.x + Math.cos(t) * rr, z: c.z + Math.sin(t) * rr }; });
}

/** Is a point inside the town's walls (pad: metres beyond them)? */
export const inTown = (t: Town, p: Vec, pad = 0) => Math.abs(p.x - t.x) < t.wide / 2 + pad && Math.abs(p.z - t.z) < t.deep / 2 + pad;

/** Where on a side its gate goes: the section nearest `toward` (on the north and south, never a corner section if it
 *  can help it; the sides have a middle one). */
export function gateAt(c: Vec, side: Side, toward: Vec, wide = TOWN.wide, deep = TOWN.deep): Vec {
  const { seg } = TOWN;
  if (side === 'n' || side === 's') {
    const z = c.z + (side === 'n' ? -deep / 2 : deep / 2), k = Math.max(1, Math.min(wide / seg - 2, Math.floor((toward.x - (c.x - wide / 2)) / seg)));
    return { x: c.x - wide / 2 + seg / 2 + k * seg, z };
  }
  const k = Math.max(1, Math.min(deep / seg - 2, Math.floor((toward.z - (c.z - deep / 2)) / seg)));
  return { x: c.x + (side === 'w' ? -wide / 2 : wide / 2), z: c.z - deep / 2 + seg / 2 + k * seg };
}

/** Lay out a town round `c` with gates on `sides` (toward the given points; the first is where you start), `wide` by
 *  `deep`. The city: only its grand north gate (the others walled up), barracks and an archery range by the
 *  north wall (where talents are learnt), watchtowers along the walls, more of everything, no quest givers. A settlement:
 *  its gates open, a well, a few homes and a building or two, and three quest givers about its square. */
export function layTown(r: () => number, mid: Vec, sides: { side: Side; toward: Vec }[], wide = TOWN.wide, deep = TOWN.deep, kind: TownKind = 'city', looks?: string[], walled = true, settle?: Settle, peoples?: Share[], [flier, beast]: [string, Beast] = FLIER): Town {
  const shut = kind === 'city', city = kind === 'city', walls = city || walled;
  const pick = <T,>(list: T[]) => list[Math.min(list.length - 1, Math.floor(r() * list.length))];
  const picked = pick(['blue', 'red', 'green', 'yellow'] as const), hamlet = pick(kind === 'city' ? NAMES : HAMLETS);
  const colour = kind === 'city' ? 'blue' : settle?.banner ?? picked, name = kind === 'city' ? CITY_NAME : hamlet; // (the city's own: always the same)
  /** What its buildings are painted in (a settlement's own style: settlements.ts), and what its walls' kinds end in. */
  const paint = settle?.style ?? colour, own = settle ? `_${settle.style}` : '';
  const kit = settle?.kit;
  const { seg } = TOWN, S = TOWN_SCALE, pieces: Piece[] = [], big = wide * deep / (32 * 24);
  const gates = sides.map(s => ({ side: s.side, at: gateAt(mid, s.side, s.toward, wide, deep) }));
  const x0 = mid.x - wide / 2, x1 = mid.x + wide / 2, z0 = mid.z - deep / 2, z1 = mid.z + deep / 2;
  // The square: the middle, or where the streets from gates on every side cross (a section off it, on an even wall).
  const gn = gates.find(g => g.side === 'n' || g.side === 's'), ge = gates.find(g => g.side === 'e' || g.side === 'w');
  const c = shut && gn && ge ? { x: gn.at.x, z: ge.at.z } : mid;
  // (The city's old south, east and west gates are walled up for good, Steve 2026-12-18: no gates, banners, guards or
  // streets to them, only the grand north gate. The south one's place still marks where the flight master stands, and
  // so where you land.)
  const shown = city ? gates.filter(g => g.side === 'n') : gates;
  // The walls, a section at a time (a gate where there's one), with a run of invisible posts along them to bump into.
  const wallRun = (side: Side) => {
    const ns = side === 'n' || side === 's', n = (ns ? wide : deep) / seg;
    for (let k = 0; k < n; k++) {
      const at = ns ? { x: x0 + seg / 2 + k * seg, z: side === 'n' ? z0 : z1 } : { x: side === 'w' ? x0 : x1, z: z0 + seg / 2 + k * seg };
      const gate = shown.find(g => g.side === side && Math.hypot(g.at.x - at.x, g.at.z - at.z) < 0.5);
      // (The south wall faces the camera: kept low, as the areas' south walls are, so it never hides the town; a gate in
      // it is a plain gap, so the way out shows from above.)
      // (The city's north gate is shut behind its portcullis: no zone is walked out of, Steve 2026-12-24.)
      const open = gate && (!shut || side === 'n');
      if (gate && side === 's' && !shut) continue;
      if (kit) {
        // (Their own fence, two lengths to a section, the south one low; their gateway across the way in.)
        if (gate) pieces.push({ kind: `t_gate_pt${kit.gate}`, ...at, rot: side === 'n' ? Math.PI : side === 'e' ? Math.PI / 2 : -Math.PI / 2, scale: 1, r: 0 });
        else for (const f of [-seg / 4, seg / 4]) pieces.push({ kind: `t_wall_pt${kit.wall}`, x: ns ? at.x + f : at.x, z: ns ? at.z : at.z + f, rot: ns ? 0 : side === 'e' ? Math.PI / 2 : -Math.PI / 2, scale: 1, r: 0, ...(side === 's' ? { sy: 0.65 } : {}) });
      } else if (settle?.stakes && !gate) {
        // (A palisade: two lengths of stakes to a section. The pack's fence stands to one side of its middle, so it's set back by as much.)
        const rot = ns ? Math.PI / 2 : 0;
        for (const f of [-seg / 4, seg / 4]) pieces.push({ kind: `t_wallstakes${own}`, x: (ns ? at.x + f : at.x) + Math.cos(rot) * S, z: (ns ? at.z : at.z + f) - Math.sin(rot) * S, rot, scale: S, r: 0, sy: side === 's' ? 0.8 : 1.6 });
      } else pieces.push({ kind: gate && !(shut && side === 's') ? (open ? `t_gate${own}` : 't_gate_shut') : `t_wall${own}`, ...at, rot: ns ? 0 : Math.PI / 2, scale: S, r: 0, ...(side === 's' ? { sy: 0.4 } : {}) });
      for (let f = -seg / 2; f <= seg / 2; f += 1.6) {
        if (open && !city && Math.abs(f) < 2.4) continue; // (the way through)
        pieces.push({ kind: '_wall', x: ns ? at.x + f : at.x, z: ns ? at.z : at.z + f, rot: 0, scale: 1, r: 1 });
      }
    }
  };
  if (walls) (['n', 's', 'w', 'e'] as Side[]).forEach(wallRun);
  // (The city's north gate a grand one, Steve 2026-12-17: "Like stormwind, have a grander exit also": a gatehouse of
  // twin blue-roofed towers over the wall's gate section and its neighbours, and heroes in stone lining the road out.)
  const grand = city ? gates.find(g => g.side === 'n') : undefined;
  if (grand) {
    const gp = pieces.find(q => q.kind === 't_gate' && Math.hypot(q.x - grand.at.x, q.z - grand.at.z) < 0.5)!;
    Object.assign(gp, { kind: 'lm_city_gate', rot: Math.PI, scale: GRAND.scale });
    for (const q of pieces) if (q.kind === 't_wall' && Math.abs(q.z - grand.at.z) < 0.5 && Math.abs(q.x - grand.at.x) < seg * 1.5) q.kind = '_gone';
    for (const sx of [-1, 1]) pieces.push({ kind: '_wall', x: grand.at.x + sx * GRAND.tower, z: grand.at.z, rot: 0, scale: 1, r: GRAND.towerR });
    for (let k = 0; k < GRAND.statues; k++) for (const sx of [-1, 1]) {
      const at = { x: grand.at.x + sx * GRAND.across, z: grand.at.z - GRAND.first - k * GRAND.apart };
      pieces.push({ kind: 'lm_hero_statue', ...at, rot: -sx * Math.PI / 2, scale: 1, r: 1.3 });
    }
  }
  // A tower at each corner, the south ones low; the north ones watchtowers (a settlement's: one of them); banners in the
  // town's colour either side of each gate.
  const watch = city ? [x0, x1] : [r() < 0.5 ? x0 : x1];
  // (The watchtowers set square to the walls, facing in.)
  const square = (x: number, z: number) => { r(); return Math.abs(x - mid.x) / wide > Math.abs(z - mid.z) / deep ? (x < mid.x ? Math.PI / 2 : -Math.PI / 2) : z < mid.z ? 0 : Math.PI; }; // (r(): as many draws as before)
  for (const [x, z] of [[x0, z0], [x1, z0], [x0, z1], [x1, z1]]) {
    if (!walls) { r(); continue; } // (an open settlement: no towers)
    const w = z === z0 && watch.includes(x);
    if (kit) { if (w && kit.watch) pieces.push({ kind: `t_watch_pt${kit.watch[0]}`, x, z, rot: 0, scale: 1, r: 1.8 }); continue; }
    if (settle?.stakes && !w) { r(); continue; } // (a palisade: its one watchtower, no stone ones)
    pieces.push(w ? { kind: `t_watch_${paint}`, x, z, rot: square(x, z), scale: S, r: 2.2 } : { kind: `t_tower_${paint}`, x, z, rot: r() * 6.28, scale: S, r: 2, ...(z === z1 ? { sy: 0.45 } : {}) });
  }
  // (The city: watchtowers along its north and side walls too, every other joint, clear of the gates.)
  if (city) for (const side of ['n', 'w', 'e'] as Side[]) {
    const ns = side === 'n', n = (ns ? wide : deep) / seg;
    for (let k = 2; k < n - 1; k += 2) {
      const at = ns ? { x: x0 + k * seg, z: z0 } : { x: side === 'w' ? x0 : x1, z: z0 + k * seg };
      if (shown.some(g => Math.hypot(g.at.x - at.x, g.at.z - at.z) < seg)) continue;
      pieces.push({ kind: `t_watch_${colour}`, ...at, rot: square(at.x, at.z), scale: S, r: 2.2 });
    }
  }
  if (!kit?.gate) for (const g of shown) {
    const o = SIDE_OUT[g.side], along = { x: -o.z, z: o.x };
    for (const s of [-1, 1]) pieces.push({ x: g.at.x + along.x * 3.4 * s - o.x * 1.6, z: g.at.z + along.z * 3.4 * s - o.z * 1.6, ...(kit ? { kind: `t_flag_pt${kit.flag}`, rot: 0, scale: 1, r: 0.4 } : { kind: `t_flag_${colour}`, rot: Math.atan2(o.x, o.z) + Math.PI / 2, scale: S * 2.2, r: 0 }) });
  }
  // The streets: from each gate in to the square in the middle.
  const inner = shown.map(g => ({ x: g.at.x - SIDE_OUT[g.side].x * 3, z: g.at.z - SIDE_OUT[g.side].z * 3 }));
  // (The city's north gate joins the main avenue instead: CITY_STREETS.)
  const streets: [Vec, Vec][] = shown.map((g, k) => [g.at, inner[k]] as [Vec, Vec]).concat(inner.filter((_, k) => !(city && shown[k].side === 'n')).map(p => [p, c] as [Vec, Vec]));
  // (A big town, bar the city, which has CITY_STREETS: lanes across it too, a quarter of the way in from each side, so its blocks fill with houses.)
  if (!city && big > 8) for (const f of [-0.25, 0.25]) {
    streets.push([{ x: x0 + 6, z: c.z + deep * f }, { x: x1 - 6, z: c.z + deep * f }], [{ x: c.x + wide * f, z: z0 + 6 }, { x: c.x + wide * f, z: z1 - 6 }]);
  }
  const g0 = gates[0], inset = shut ? 10 : 4.5, start = { x: g0.at.x - SIDE_OUT[g0.side].x * inset, z: g0.at.z - SIDE_OUT[g0.side].z * inset };
  // The buildings: the well (or a market) by the square, a tavern, homes, perhaps a smithy, church, mill or windmill; set
  // down where they fit (clear of the streets, the walls and each other), facing the nearest street. Two homes go
  // first near the gate you start by, so the town's round you from the first moment.
  const placed: { x: number; z: number; rr: number }[] = [];
  const room = (p: Vec, rr: number) =>
    p.x - rr > x0 + 1.6 && p.x + rr < x1 - 1.6 && p.z - rr > z0 + 1.6 && p.z + rr < z1 - 1.6
    && streets.every(([a, b]) => segDist(p, a, b) > rr + 1.9)
    && Math.hypot(p.x - start.x, p.z - start.z) > rr + 1.8
    && placed.every(q => Math.hypot(q.x - p.x, q.z - p.z) > q.rr + rr + 0.8)
    && [[x0, z0], [x1, z0], [x0, z1], [x1, z1]].every(([x, z]) => Math.hypot(p.x - x, p.z - z) > rr + 3)
    && lanes.every(([a, b]) => segDist(p, a, b) > rr + 1)
    && (!arrival || segDist(p, arrival.land, c) > rr + WAYS.out);
  let arrival: ReturnType<typeof arriveOn> | undefined; // (a settlement's flight master and where you land, once he has his place)
  const lanes: [Vec, Vec][] = [];
  // A settlement's middle is open (GREEN), its buildings round it, each a body's walk and more from the next.
  const village = kind === 'settlement', lie = settle?.lie;
  const onGreen = (p: Vec, rr: number) => village && Math.hypot(Math.max(0, Math.abs(p.x - c.x) - GREEN.x), Math.max(0, c.z - GREEN.n - p.z, p.z - c.z - GREEN.s)) < rr;
  // (Where the building the town's known by stands, once it does: nothing goes between it and the camera while there's room elsewhere.)
  let known: { x: number; z: number; rr: number } | undefined;
  /** Of so many tries, the spot for a building nearest the side it's wanted on, or with the most room about it. */
  const site = (rr: number, way: Way | undefined, tries: number, ok: (p: Vec) => boolean): Vec | null => {
    const want = way && { x: c.x + WAY[way].x * (GREEN.x + rr), z: c.z + WAY[way].z * (GREEN.n + rr) };
    // (The most cramped: a little less room between it and the rest, then its front a step on to the green.)
    for (const [apart, over] of [[WAYS.apart, 0], [WAYS.round, 0], [0.8, 0], [0.8, 2]]) {
      let best: Vec | null = null, score = Infinity;
      for (let k = 0; k < tries; k++) {
        const p = { x: x0 + r() * wide, z: z0 + r() * deep };
        if (known && apart > 0.8 && p.z > known.z && p.z - known.z < known.rr + rr + 7 && Math.abs(p.x - known.x) < known.rr + rr - 0.5) continue;
        if (onGreen(p, rr - over) || !ok(p) || !room(p, rr) || placed.some(q => Math.hypot(q.x - p.x, q.z - p.z) < q.rr + rr + apart) || !seen(p, rr)) continue;
        const sc = want ? Math.hypot(p.x - want.x, p.z - want.z) : -Math.min(6, ...placed.map(q => Math.hypot(q.x - p.x, q.z - p.z) - q.rr - rr));
        if (sc < score) { best = p; score = sc; }
      }
      if (best) return best;
    }
    return null;
  };
  const toStreet = (p: Vec) => {
    let best = c, bd = Infinity;
    for (const [a, b] of streets) {
      const dx = b.x - a.x, dz = b.z - a.z, l2 = dx * dx + dz * dz, t = l2 ? Math.max(0, Math.min(1, ((p.x - a.x) * dx + (p.z - a.z) * dz) / l2)) : 0;
      const q = { x: a.x + dx * t, z: a.z + dz * t }, d = Math.hypot(q.x - p.x, q.z - p.z);
      if (d < bd) { bd = d; best = q; }
    }
    return best;
  };
  const face = (p: Vec) => { const q = toStreet(p); return Math.atan2(q.x - p.x, q.z - p.z); };
  // A settlement's flight master first, out by the town's edge on his WoW town's side (Steve 2026-12-28), you landing before him with the way clear
  // to the middle: the buildings go round him, none between any of you and the camera, nor its path across him.
  if (village) {
    arrival = arriveOn(c, lie?.fly ?? pick(['e', 'se', 'sw', 'w'] as const), pieces, streets, { x0, x1, z0, z1 });
    placed.push({ ...arrival.land, rr: WAYS.land }, { ...arrival.at, rr: 1.4 }, { ...arrival.nest, rr: ROOST.r });
  }
  const seen = (p: Vec, rr: number) => !arrival || ([[arrival.at, 0.8], [arrival.nest, ROOST.r], [arrival.land, 3]] as const).every(([q, w]) => !(p.z > q.z && p.z - q.z < rr + 6 && Math.abs(p.x - q.x) < rr + w)
    && (q === arrival!.land || segDist(q, p, toStreet(p)) > w + 0.8));
  // The village buildings' walls, solid: invisible posts down the middle of the long way, each as wide as the short way.
  const solid = (kind: string, p: Vec, rot: number) => {
    const f = FOOT[kind];
    for (const [x, z, rad] of POSTS[kind] ?? []) pieces.push({ kind: '_wall', x: p.x + x * Math.cos(rot) + z * Math.sin(rot), z: p.z - x * Math.sin(rot) + z * Math.cos(rot), rot: 0, scale: 1, r: rad });
    if (!f) return;
    const [hw, hd] = f, along = hw > hd, half = along ? hw : hd, rad = Math.min(hw, hd) * 0.92, n = Math.max(1, Math.ceil((half - rad) / rad * 1.4) + 1);
    for (let k = 0; k < n; k++) {
      const t = n === 1 ? 0 : -(half - rad) + (2 * (half - rad)) * k / (n - 1);
      const lx = along ? t : 0, lz = along ? 0 : t; // (in the building's own frame: x across, z toward its door)
      pieces.push({ kind: '_wall', x: p.x + lx * Math.cos(rot) + lz * Math.sin(rot), z: p.z - lx * Math.sin(rot) + lz * Math.cos(rot), rot: 0, scale: 1, r: rad });
    }
  };
  // Clutter by a door: a barrel, crates or sacks (nothing to bump into).
  const clutter = (p: Vec, rot: number, rr: number) => {
    const a = rot + (r() - 0.5) * 1.6, d = rr + 0.6;
    for (let n = 0; n < 1 + Math.floor(r() * 3); n++) {
      let b = a + (r() - 0.5) * 2.2; const kd = pick(['t_barrel', 't_crate', 't_crate_b', 't_sack', 't_bucket', 't_barrel']);
      const off = Math.atan2(Math.sin(b - rot), Math.cos(b - rot)); // (kept off the path to the door)
      if (Math.abs(off) < 0.6) b = rot + (off < 0 ? -0.6 : 0.6);
      pieces.push({ kind: kd, x: p.x + Math.sin(b) * d, z: p.z + Math.cos(b) * d, rot: r() * 6.28, scale: S, r: 0 });
    }
  };
  const put = (kind: string, near: Vec | null, spread: number, tries = 60, way?: Way) => {
    const rr = kind === 'tent' ? 1.7 : kind === 'hide' ? 2.5 : kind === 'fire' ? 0.8 : SIZE[kind], chosen = village ? site(rr, way, 400, () => true) : null;
    if (village && !chosen) return false;
    for (let k = 0; k < tries; k++) {
      const p = chosen ?? (near ? { x: near.x + (r() - 0.5) * spread * 2, z: near.z + (r() - 0.5) * spread * 2 } : { x: x0 + r() * wide, z: z0 + r() * deep });
      if (!room(p, rr)) continue;
      placed.push({ ...p, rr: kind === 'fire' ? rr + 1.6 : rr }); // (a fire's with room about it)
      // (Square to the walls: facing the nearest street, or a settlement's green, to the nearest quarter turn; Steve 2026-12-18: none askew.)
      const rot = Math.round((village ? Math.atan2(c.x - p.x, c.z - p.z) : face(p)) / (Math.PI / 2)) * (Math.PI / 2);
      if (kind === 'hide') { pieces.push({ kind: 'lm_hidetent', ...p, rot, scale: 1.1, r: 2.1 }); return true; }
      if (kind === 'tent' || kind === 'fire') { pieces.push(kind === 'tent' ? { kind: 't_tent', ...p, rot, scale: S * BUILDING, r: rr * 0.8 } : { kind: 'lm_firepit', ...p, rot: 0, scale: 1, r: 0 }); if (kind === 'tent') clutter(p, rot, rr); return true; }
      pieces.push({ kind: `t_${kind}_${paint}`, ...p, rot, scale: S * BUILDING * (GROW[kind] ?? 1), r: FOOT[kind] || POSTS[kind] ? 0 : rr * 0.85, ...(GROW[kind] ? { sy: GROW_TALL } : {}) });
      solid(kind, p, rot);
      clutter(p, rot, rr);
      return true;
    }
    return false;
  };
  // One of the Horde's own buildings (pactTowns.ts): square to the walls, facing its street, but never its back to the camera;
  // a tall one only along the back of the town. `front`: its face to the camera wherever it stands.
  const raise = (kind: string, id: string, way?: Way, back = isTall(id), front = false) => {
    const rr = pactRoom(id), p = site(rr, way, 600, q => !back || q.z <= c.z - 2);
    if (!p) return false;
    const turn = Math.round(Math.atan2(c.x - p.x, c.z - p.z) / (Math.PI / 2)), rot = front ? 0 : Math.abs(turn) === 2 ? (p.x < c.x ? Math.PI / 2 : -Math.PI / 2) : turn * Math.PI / 2, cos = Math.cos(rot), sin = Math.sin(rot);
    placed.push({ ...p, rr });
    pieces.push({ kind, ...p, rot, scale: 1, r: 0 });
    for (const [x, z, rs] of pactSolids(kind)) pieces.push({ kind: '_wall', x: p.x + x * cos + z * sin, z: p.z - x * sin + z * cos, rot: 0, scale: 1, r: rs });
    return true;
  };
  if (city) {
    // The city is hand-built (Steve, 2026-12-16: one fixed city, the same for everyone, like Stormwind): CITY_PLAN's
    // streets and buildings, drawn with the main avenue west of the middle and mirrored onto the gates.
    const at = (dx: number, dz: number): Vec => cityAt(mid, dx, dz);
    for (const [a, b] of CITY_STREETS) streets.push([at(a[0], a[1]), at(b[0], b[1])]);
    for (const [kind, dx, dz, door] of CITY_PLAN) {
      const p = at(dx, dz), rot = -DOOR[door], k = kind.replace(/^t_/, '').replace(/_(colour|dark|oak|stone|mound)$/, '');
      const rr = SIZE[k] ?? (kind.startsWith('tree') ? 0.7 : kind === 't_catapult' ? 1.6 : k === 'meeting' ? MEETING.solid : 0.5);
      const scale = SIZE[k] ? (k === 'sanctum' ? SANCTUM_SCALE : k === 'hall' ? HALL_SCALE : k === 'library' ? 1 / BUILDING : k === 'grove' || k === 'totems' || k === 'barrow' ? 1 : S * (GROW[k] ?? 1)) * BUILDING : k === 'meeting' ? MEETING.scale : k === 'meeting_ring' ? 1 : S * (GROW[k] ?? 1);
      if (k === 'meeting_ring') { // (its paving to walk on; only its four waystones to bump into)
        pieces.push({ kind, ...p, rot, scale, r: 0 });
        for (const sx of [-1, 1]) for (const sz of [-1, 1]) pieces.push({ kind: '_wall', x: p.x + sx * MEETING.stones * Math.SQRT1_2, z: p.z + sz * MEETING.stones * Math.SQRT1_2, rot: 0, scale: 1, r: 0.4 });
        continue;
      }
      if (rr > 0.6) placed.push({ ...p, rr });
      pieces.push({ kind: kind.replace('_colour', `_${colour}`), ...p, rot, scale, r: FOOT[k] || POSTS[k] ? 0 : SIZE[k] ? rr * 0.85 : kind === 't_target' || kind === 't_weaponrack' ? 0.5 : rr, ...(GROW[k] ? { sy: GROW_TALL } : {}) });
      solid(k, p, rot);
      if (/^t_(home|tavern|blacksmith|lumbermill|market)/.test(kind)) clutter(p, rot, rr);
    }
  } else if (kind === 'camp') {
    // (An expedition's camp: a market stall, a cook fire by the middle, and tents.)
    put('market', null, 0, 400); put('fire', c, 8);
    for (let n = 0; n < 8; n++) put('tent', n < 3 ? c : null, 11);
  } else if (kit) {
    // (Its great halls first, then its market, its homes and what's about them; what stands in the middle goes on the green, below.)
    kit.halls.forEach((id, n) => { const way = n ? lie?.hall : lie?.inn; if (!raise(`t_home_pt${id}`, id, way, true)) raise(`t_home_pt${id}`, id, way); });
    // (The widest first, while there's room.)
    for (const id of [kit.stall, ...kit.homes].sort((a, b) => pactRoom(b) - pactRoom(a))) raise(`t_${id === kit.stall ? 'market' : 'home'}_pt${id}`, id);
    for (const id of walls ? kit.watch?.slice(1) ?? [] : kit.watch ?? []) raise(`t_watch_pt${id}`, id);
    for (const [kind, rr] of kit.about ?? []) { const p = site(rr, undefined, 300, () => true); if (p) { placed.push({ ...p, rr }); pieces.push({ kind, ...p, rot: 0, scale: 1, r: rr }); } }
  } else if (village) {
    // (The market, the only place to sell (Steve 2026-12-18), the inn's house and the great building on their own sides, then the other homes. No tavern: the city's is the only one, Steve 2026-12-20.)
    // (First the building WoW's town is known by, settlements.ts: along the back if there's room, else wherever there is.)
    const own = settle?.own;
    if (own) { const kind = `t_home_pt${own}`; if (!raise(kind, own, lie?.hall, true, true)) raise(kind, own, lie?.hall, false, true); known = placed.at(-1); }
    const great = settle?.big ?? pick(['church', 'lumbermill', 'windmill', 'blacksmith']);
    const taken = [lie?.inn, lie?.hall, lie?.fly].flatMap(w => (w ? [WAY[w]] : [])), spare = (['e', 'w'] as const).map(w => [w, taken.reduce((n, t) => n + t.x * WAY[w].x, 0)] as const).sort((a, b) => a[1] - b[1])[0][0];
    put('market', null, 0, 1, spare); put('home_b', null, 0, 1, lie?.inn); put(great, null, 0, 1, own ? undefined : lie?.hall); // (the market, the biggest, first, on the side with least)
    for (const k of ['home_a', 'home_b', 'home_a', 'home_b', 'home_a', ...Array<string>(settle?.tents ?? 0).fill('hide')]) put(k, null, 0, 1);
  }
  // A path from each building's door to the nearest street (it faces it), so every door is reached by one.
  for (const q of pieces) {
    const k = /^t_(home_[a-e]|home_pt\w+|tavern|blacksmith|church|windmill|lumbermill|barracks|archery|sanctum|hall|lodge|totems|barrow|library)(?:_|$)/.exec(q.kind)?.[1];
    if (!k) continue;
    const dd = ownDoor(q.kind) ?? (FOOT[k] ? FOOT[k][1] : SIZE[k] - 0.4), door = { x: q.x + Math.sin(q.rot) * dd, z: q.z + Math.cos(q.rot) * dd };
    let best = c, bd = Infinity;
    for (const [a, b] of streets) {
      const dx = b.x - a.x, dz = b.z - a.z, l2 = dx * dx + dz * dz, t = l2 ? Math.max(0, Math.min(1, ((door.x - a.x) * dx + (door.z - a.z) * dz) / l2)) : 0;
      const e = { x: a.x + dx * t, z: a.z + dz * t }, d = Math.hypot(e.x - door.x, e.z - door.z);
      if (d < bd) { bd = d; best = e; }
    }
    lanes.push([door, best]);
  }
  // A settlement's green: the quest board by the middle (Steve 2026-12-26), and what the town has for its heart across from it.
  let board: Vec | undefined;
  if (arrival) {
    board = boardSpot(c, pieces, streets, lanes, arrival);
    placed.push({ ...board, rr: BOARD.r }, { x: board.x, z: board.z + BOARD.front, rr: 0.8 });
    const [heart, hr] = kit?.heart ?? [`t_well_${paint}`, SIZE.well * 0.85], b = board, a = arrival;
    let spot: Vec | null = null, score = Infinity;
    for (const ease of [0, 1, 2]) for (let z = c.z - GREEN.n; !(ease && spot) && z <= c.z + GREEN.s; z += 0.5) for (let x = c.x - GREEN.x; x <= c.x + GREEN.x; x += 0.5) {
      const p = { x, z }, d = Math.hypot(x - c.x, z - c.z) + (z > b.z ? 2 : 0);
      if (d >= score || streets.some(([s, e]) => segDist(p, s, e) < hr + WAYS.out) || segDist(p, a.land, c) < hr + WAYS.out || (!ease && lanes.some(([s, e]) => segDist(p, s, e) < hr + 0.5))) continue;
      if (placed.some(q => Math.hypot(q.x - x, q.z - z) < q.rr + hr + (ease ? 0.8 : WAYS.round))) continue;
      if (!fireSafe(pieces, lanes, heart, p, hr, ease > 1 ? 0.6 : 1)) continue;
      if (z > b.z && z - hr - b.z < BOARD.over && Math.abs(x - b.x) < hr + 1.6) continue; // (not between the board and the camera)
      spot = p; score = d;
    }
    if (spot) { placed.push({ ...spot, rr: hr }); pieces.push({ kind: heart, ...spot, rot: 0, scale: kit ? 1 : S * BUILDING, r: hr }); }
  }
  // Stores by the walls: lumber, long crates and the odd wheelbarrow.
  for (let n = 0; n < (city ? 6 * Math.min(big, 8) : 6); n++) {
    const p = { x: x0 + 2 + r() * (wide - 4), z: z0 + 2 + r() * (deep - 4) };
    if (!room(p, 0.9) || onGreen(p, 0.9) || !fireSafe(pieces, lanes, 't_lumber', p, 1)) continue;
    pieces.push({ kind: pick(['t_lumber', 't_crates_long', 't_wheelbarrow', 't_barrel']), ...p, rot: r() * 6.28, scale: S, r: 0 });
  }
  // The townsfolk: two guards inside the main gate (a settlement's: the city's gate warden stands at its north gate), either side of the street; someone at a few of the doors; two
  // chatting by the square; two or three walking the streets between the gates and the square.
  const folk: Town['folk'] = [];
  // (A settlement's are its WoW town's own peoples: peoples.ts, Steve 2026-12-24.)
  const crowd = peoples && settlers(peoples), someone = () => (crowd ? crowd.next(r()) : pick(FOLK));
  // (The tavern's door: where the Hearthstone brings you.)
  const tav = pieces.find(q => q.kind.startsWith('t_tavern_')), hearth = tav ? { x: tav.x + Math.sin(tav.rot) * (FOOT.tavern[1] + 1.8), z: tav.z + Math.cos(tav.rot) * (FOOT.tavern[1] + 1.8) } : { ...c };
  const o0 = SIDE_OUT[g0.side], al = { x: -o0.z, z: o0.x };
  for (const s of city ? [] : [-1, 1]) {
    const at = { x: g0.at.x - o0.x * 1.4 + al.x * 2.6 * s, z: g0.at.z - o0.z * 1.4 + al.z * 2.6 * s };
    folk.push({ kind: crowd?.watch ?? 'folk_guard_human', at, face: Math.atan2(-o0.x, -o0.z) });
  }
  for (const p of pieces.filter(q => /^t_(home|tavern|blacksmith|church|lumbermill)/.test(q.kind))) {
    if (r() > 0.45) continue;
    const fk = p.kind.split('_').slice(1, -1).join('_'), rr = ownDoor(p.kind) ?? FOOT[fk]?.[1] ?? SIZE[fk] ?? 2, at = { x: p.x + Math.sin(p.rot) * (rr + 1.1), z: p.z + Math.cos(p.rot) * (rr + 1.1) };
    if (Math.hypot(at.x - start.x, at.z - start.z) < 2.5 || (arrival && !room(at, -0.6))) continue;
    folk.push({ kind: someone(), at, face: p.rot + (r() - 0.5) * 1.2 });
  }
  // (The city's square has the Meeting Stone in the middle: the chatters stand clear of it, and the walkers go round it.)
  const ring = city ? MEETING.stones + 1.7 : 0;
  let a = r() * 6.28; const about = (d: number) => ({ x: c.x + Math.cos(a) * d, z: c.z + Math.sin(a) * d });
  let sq = about(3.2 + ring);
  for (let k = 0; village && k < 200 && !room(sq, 1); k++) { a = r() * 6.28; sq = about(3 + r() * 5); } // (clear of the board, the flight master and where you land)
  for (const s of [-1, 1]) {
    const at = { x: sq.x + Math.cos(a + Math.PI / 2) * 0.8 * s, z: sq.z + Math.sin(a + Math.PI / 2) * 0.8 * s };
    folk.push({ kind: someone(), at, face: Math.atan2(sq.x - at.x, sq.z - at.z) });
  }
  for (let n = 0; n < (2 + Math.floor(r() * 2)) * (big >= 3 ? 2 : 1) - (city ? 0 : 1); n++) {
    // (The city's: between its north gate and the ends of the street across it, where the east and west gates were.)
    const ends = city ? [...inner, cityAt(mid, -33, 4), cityAt(mid, 33, 4)] : inner;
    const from = ends[Math.floor(r() * ends.length)], other = ends.length > 1 ? ends.filter(p => p !== from)[Math.floor(r() * (ends.length - 1))] : null;
    const walk = city && other ? [from, ...round(c, ring, from, other), other] : other ? [from, c, other] : [from, c];
    folk.push({ kind: someone(), at: walk[0], face: 0, walk });
  }
  // The quest givers' spots (a settlement's): three about the square, a few steps apart, off the streets and clear of the
  // others, each facing the square. (Their own random numbers, from where the town is, so adding them changed nothing else.)
  // The flight master: near the gate you start by, off the street, his gryphon or other beast on its roost beside him (Steve,
  // 2026-12-17), on the gate's side of him where there's room, its banner behind him.
  const gate = g0.at;
  // (Of the spots near the gate with room for him and, ROOST.gap from him, his gryphon's bed, the pair nearest the gate.)
  const clear = (p: Vec, rr: number, by: number) => room(p, rr) && Math.abs(p.x - mid.x) <= wide / 2 - 5 && Math.abs(p.z - mid.z) <= deep / 2 - (city ? 5.4 : 5) // (the city's: room for his flag behind him, clear of the wall)
    && folk.every(f => f.walk || Math.hypot(f.at.x - p.x, f.at.z - p.z) >= by);
  const toGate = (p: Vec) => Math.hypot(p.x - gate.x, p.z - gate.z);
  let fat = null as Vec | null, nest = null as Vec | null, score = Infinity;
  // (A cramped settlement: a second look, the bed let a little nearer the street and the houses; then all over it.)
  if (arrival) { fat = arrival.at; nest = arrival.nest; }
  else for (const [rr, tries, all] of [[ROOST.r, 300, false], [ROOST.r - 0.5, 600, false], [ROOST.r - 0.5, 900, true]] as const) {
    for (let k = 0; k < tries; k++) {
      const a = r() * 6.28, d = 3 + r() * (k < 200 ? 6 : 12), p = all ? { x: mid.x + (r() - 0.5) * wide, z: mid.z + (r() - 0.5) * deep } : { x: start.x + Math.cos(a) * d, z: start.z + Math.sin(a) * d };
      if (!clear(p, 1.2, 2.5)) continue;
      for (let j = 0; j < 12; j++) {
        const b = j / 12 * Math.PI * 2, q = { x: p.x + Math.cos(b) * ROOST.gap, z: p.z + Math.sin(b) * ROOST.gap }, sc = toGate(p) + toGate(q) * 0.5;
        if (sc < score && clear(q, rr, ROOST.r + 1)) { fat = p; nest = q; score = sc; }
      }
    }
    if (nest) break;
  }
  // (Never without room for him, but just in case: by the gate, without the gryphon.)
  for (let k = 0; k < 300 && !fat; k++) {
    const a = r() * 6.28, d = 3 + r() * 9, p = { x: start.x + Math.cos(a) * d, z: start.z + Math.sin(a) * d };
    if (clear(p, 0.6, 2.5)) fat = p;
  }
  fat ??= { x: start.x + 3, z: start.z };
  // (The city's: at the foot of the avenue, in line with the Meeting Stone, his gryphon at his side: Steve 2026-12-27.)
  if (city && nest) { nest = { x: c.x + nest.x - fat.x, z: nest.z }; fat = { x: c.x, z: fat.z }; }
  // (He and his gryphon face the nearest street, their backs to the houses (Steve, 2026-12-18): or, where a house or wall
  // stands between, the nearest way round to it that's clear for a few steps.)
  const outward = (p: Vec) => {
    const want = face(p);
    for (let k = 0; k <= 18; k++) for (const sg of k ? [1, -1] : [1]) {
      const a = want + sg * k * Math.PI / 18, e = { x: p.x + Math.sin(a) * OUTWARD, z: p.z + Math.cos(a) * OUTWARD };
      if (pieces.every(q => q.r < 0.5 || segDist({ x: q.x, z: q.z }, p, e) > q.r + 0.3)) return a;
    }
    return want;
  };
  const fface = arrival?.face ?? outward(fat);
  const roost = nest ? { at: nest, face: outward(nest) } : undefined;
  const stand = (turn: number) => ({ x: fat!.x + Math.sin(fface + turn) * LANDING.out, z: fat!.z + Math.cos(fface + turn) * LANDING.out }), side = nest && Math.sin(Math.atan2(nest.x - fat.x, nest.z - fat.z) - fface) > 0 ? -1 : 1;
  // (The city's: a step further out if need be, for open ground all round you and his wing not over you: Steve 2026-12-26.)
  const open = city ? [3.6, 4.4, 5.2, 6].flatMap(out => Array.from({ length: 24 }, (_, k) => fface + (k % 2 ? -1 : 1) * Math.ceil(k / 2) * Math.PI / 12).map(a => ({ x: fat!.x + Math.sin(a) * out, z: fat!.z + Math.cos(a) * out })))
    .find(p => pieces.every(q => q.r <= 0 || Math.hypot(q.x - p.x, q.z - p.z) > q.r + WAYS.land) && (!nest || Math.hypot(nest.x - p.x, nest.z - p.z) > ROOST.r + WAYS.land) && (Math.abs(p.x - fat!.x) >= BOARD.wing || p.z > fat!.z + 1.4 || p.z < fat!.z - 5)) : undefined;
  const land = arrival?.land ?? (city ? { x: c.x, z: open?.z ?? fat.z - 5.2 } : open) ?? [side, -side].map(d => stand(d * LANDING.turn)).find(p => pieces.every(q => segDist({ x: q.x, z: q.z }, fat!, p) > q.r + LANDING.clear) && (!nest || Math.hypot(nest.x - p.x, nest.z - p.z) > ROOST.r + LANDING.clear)) ?? stand(0);
  const flight = { at: fat, face: fface, land, roost, beast };
  if (!arrival) placed.push({ ...fat, rr: 1.4 });
  if (roost) {
    if (!arrival) placed.push({ ...roost.at, rr: ROOST.r });
    // (The roost, turned so its barrels are at the beast's back; solid, so you walk round it.)
    pieces.push(...roostPieces(beast, roost.at, roost.face));
  }
  // (The banner square to the camera whichever way he faces, on the side away from the roost, clear of him and of the wing over him.)
  pieces.push({ kind: `lm_flag_${beast}`, x: fat.x + (roost && roost.at.x > fat.x ? -1.5 : 1.5), z: fat.z - 0.4, rot: 0, scale: 0.92, r: 0 });
  folk.push({ kind: flier, at: fat, face: fface, flight: true });
  // (The city's: a path from his feet up over the south street to the Meeting Stone, Steve 2026-12-27. Laid once he has his place, so it moves nobody.)
  if (city) streets.push([c, { x: c.x, z: fat.z - 1 }]);
  let gs = (Math.round(c.x * 7919 + c.z * 104729) >>> 0) || 1;
  const gr = () => { let v: number; [v, gs] = rand(gs); return v; };
  const givers: Vec[] = [], standing = folk.filter(f => !f.walk).map(f => f.at);
  for (let k = 0; k < 600 && !city && givers.length < GIVER_SPOTS; k++) {
    const a = gr() * 6.28, d = 2.5 + gr() * (k < 200 ? 4 : 6), p = { x: c.x + Math.cos(a) * d, z: c.z + Math.sin(a) * d };
    if (!room(p, k < 200 ? 0.7 : 0.2) || [...givers, ...standing].some(g => Math.hypot(g.x - p.x, g.z - p.z) < (givers.includes(g) ? 4 : 1.8))) continue;
    givers.push(p); placed.push({ ...p, rr: 1.2 });
  }
  for (let k = givers.length; !city && k < GIVER_SPOTS; k++) givers.push({ x: c.x + (k - 1) * 2.5, z: c.z + 2.5 }); // (never short of room, but just in case)
  const giverKinds = ['folk_elder_human', 'folk_lady_human', 'folk_cook_human', 'folk_man_dwarf', 'folk_lass_gnome', 'folk_man_human', 'folk_elder_nightelf', 'folk_elder_human', 'folk_knight_dwarf'];
  // (No one stands there now: every quest comes from and goes back to the board in the city (Steve 2026-12-20). The spots
  // are kept, and the draw from `gr`, so the rest of the settlement is laid out as it was.)
  givers.forEach(() => { void looks; giverKinds.splice(Math.floor(gr() * giverKinds.length), 1); });
  // What stands about between the houses, from the zone's own country (settlements.ts): trees and the like out by its
  // edges, the small things anywhere clear of the paths, the doors and the flight master's way out. (After everything
  // else, on `gr`: it moves nothing.)
  if (settle) {
    const fires = <T,>(all: T[], of: (t: T) => string) => [...all.filter(t => FIRE.test(of(t))), ...all.filter(t => !FIRE.test(of(t)))]; // (fires first, while there's room about them)
    const bits = fires(settleBits(settle.style), b => b[0]), yard = kit ? fires(Array.from({ length: YARD_BITS }, (_, n) => kit.yard[n % kit.yard.length]), id => `lm_pt_${id}`) : [], way = [{ x: fat.x + Math.sin(fface) * OUTWARD, z: fat.z + Math.cos(fface) * OUTWARD }, ...(roost ? [{ x: roost.at.x + Math.sin(roost.face) * OUTWARD, z: roost.at.z + Math.cos(roost.face) * OUTWARD }] : [])];
    const from = [fat, ...(roost ? [roost.at] : [])], clear = (p: Vec, rad: number) => room(p, Math.max(0.5, rad)) && !(village && rad > 0 && (onGreen(p, rad) || placed.some(q => Math.hypot(q.x - p.x, q.z - p.z) < q.rr + rad + WAYS.round))) && !way.some((w, i) => segDist(p, from[i], w) < rad + 1) && !folk.some(f => !f.walk && Math.hypot(f.at.x - p.x, f.at.z - p.z) < rad + 1);
    for (const id of yard) {
      const rad = YARD[id];
      let best: Vec | null = null, bare = 0;
      for (let k = 0; k < YARD_TRIES; k++) {
        const p = { x: x0 + 1.7 + gr() * (wide - 3.4), z: z0 + 1.7 + gr() * (deep - 3.4) };
        if (!clear(p, rad) || !fireSafe(pieces, lanes, `lm_pt_${id}`, p, rad)) continue;
        const gap = Math.min(...placed.map(q => Math.hypot(q.x - p.x, q.z - p.z) - q.rr));
        if (gap > bare) { best = p; bare = gap; }
      }
      if (!best) continue;
      pieces.push({ kind: `lm_pt_${id}`, ...best, rot: (gr() - 0.5) * 1.2, scale: 1, r: rad }); // (facing you, more or less)
      placed.push({ ...best, rr: rad });
    }
    for (let n = 0, k = 0, missed = 0; n < SETTLE_BITS && k < 500; k++) {
      if (missed > 60) { n++; missed = 0; continue; } // (no room for this one, a fire more often than not: on to the next)
      const [bit, scale, rad, edge] = bits[n % bits.length], p = { x: x0 + 1.7 + gr() * (wide - 3.4), z: z0 + 1.7 + gr() * (deep - 3.4) };
      if (edge && Math.min(p.x - x0, x1 - p.x, p.z - z0, z1 - p.z) > 6) continue;
      if (edge && p.z > c.z + 4) continue; // (nothing tall between the camera and the square)
      if (!clear(p, rad) || !fireSafe(pieces, lanes, bit, p, rad)) { missed++; continue; }
      pieces.push({ kind: bit, ...p, rot: gr() * 6.28, scale: scale * (0.9 + gr() * 0.2), r: rad });
      placed.push({ ...p, rr: Math.max(0.5, rad) }); n++; missed = 0;
    }
  }
  // The city's one quest giver, the gate warden (HERALD): just inside the grand north gate, a guard who sends a new
  // character, back from their trainer, on to Goldshire (by the road through the gate, or by gryphon). (No random
  // numbers: the rest of the city as it was.)
  if (grand) {
    const at = { x: grand.at.x + HERALD.side, z: grand.at.z + HERALD.in };
    givers.push(at);
    // (Not drawn: no quests but the board's (Steve 2026-12-20). The spot kept for anything that still points there.)
  }
  if (city) {
    const ways = [[fat, { x: fat.x + Math.sin(fface) * OUTWARD, z: fat.z + Math.cos(fface) * OUTWARD }], ...(roost ? [[roost.at, { x: roost.at.x + Math.sin(roost.face) * OUTWARD, z: roost.at.z + Math.cos(roost.face) * OUTWARD }]] : [])] as [Vec, Vec][];
    pieces.push(...cityDress({ x0, x1, z0, z1 }, pieces, streets, lanes, ways, [...folk.filter(f => !f.walk).map(f => f.at), ...givers, hearth, start, land], c));
  }
  if (board) { pieces.push({ kind: 't_quest_board', ...board, rot: 0, scale: 1, r: 0 }); for (const x of [-0.6, 0.6]) pieces.push({ kind: '_board', x: board.x + x, z: board.z, rot: 0, scale: 1, r: 0.5 }); }
  return { name, wide, deep, colour, x: mid.x, z: mid.z, gates: shown, streets, lanes, start, pieces, folk, givers, hearth, flight, ...(board && { board }) };
}

/** The flight master's place in a settlement, as near FLY_OUT from its middle on the side `way` as leaves him, his beast and you room: where he and his
 *  roost stand, where you land and which way he faces (you). You land on the middle's side of him, south of him or well to one side, clear of the wing
 *  over his head, with nothing solid within WAYS.land and the way to the middle clear. (No random numbers.) */
function arriveOn(c: Vec, way: Way, pieces: Piece[], streets: [Vec, Vec][], { x0, x1, z0, z1 }: { x0: number; x1: number; z0: number; z1: number }): { at: Vec; nest: Vec; land: Vec; face: number } {
  const to = { x: c.x + WAY[way].x * FLY_OUT.x, z: c.z + WAY[way].z * FLY_OUT.z }, solid = pieces.filter(q => q.r > 0), off = (p: Vec, q: Vec) => Math.hypot(p.x - q.x, p.z - q.z);
  const free = (p: Vec, rr: number) => p.x - rr > x0 + 2 && p.x + rr < x1 - 2 && p.z - rr > z0 + 2 && p.z + rr < z1 - 2 && solid.every(q => off(q, p) > q.r + rr + 0.9) && streets.every(([a, b]) => segDist(p, a, b) > rr + WAYS.out);
  let best = { at: to, nest: { x: to.x + ROOST.gap, z: to.z }, land: { x: to.x, z: to.z + LANDING.out }, face: 0 }, score = Infinity;
  // (The nearest first, so all but a few are never tried.)
  const spots: { at: Vec; far: number }[] = [];
  for (let z = Math.ceil(z0); z <= z1; z += 0.5) for (let x = Math.ceil(x0); x <= x1; x += 0.5) spots.push({ at: { x, z }, far: off({ x, z }, to) });
  for (const { at, far } of spots.sort((p, q) => p.far - q.far)) {
    if (far >= score) break;
    if (!free(at, 0.8)) continue;
    const { x, z } = at;
    for (let j = 0; j < 12; j++) {
      const b = j / 6 * Math.PI, nest = { x: x + Math.sin(b) * ROOST.gap, z: z + Math.cos(b) * ROOST.gap };
      if (!free(nest, ROOST.solid)) continue;
      for (let k = 0; k < 16; k++) {
        const face = k / 8 * Math.PI, land = { x: x + Math.sin(face) * LANDING.out, z: z + Math.cos(face) * LANDING.out }, sc = far + off(land, c) * 0.5 + (land.z < z ? 1 : 0);
        if (sc >= score || (Math.abs(land.x - x) < BOARD.wing && land.z < z + 1.5) || off(nest, land) < ROOST.solid + WAYS.out || segDist(nest, land, c) < ROOST.solid + WAYS.out || segDist(at, land, c) < WAYS.out) continue;
        if (nest.z > land.z && Math.abs(nest.x - land.x) < 2 || solid.some(q => off(q, land) < q.r + WAYS.land || segDist(q, land, c) < q.r + WAYS.out)) continue;
        best = { at, nest, land, face }; score = sc;
      }
    }
  }
  return best;
}

/** Camp fires and cooking spits stand clear of whatever would catch (Steve 2026-12-26: "Looks like a fire hazard being so close something else"), from their edge (m): of any wall,
 *  house, tent or fence, of a door, and of anything else, stores, trees and bushes too. */
export const FIRE = /^lm_(firepit|org_bonfire|pt_spit|pt_ebfire)$/;
export const FIRE_GAP = { wall: 3, door: 4, thing: 2 };
/** How wide a thing is that you can walk through (r 0): a barrel, a stack of lumber, a bush. */
const girth = (q: Piece) => q.r || (/^t_(lumber|crates_long|wheelbarrow)/.test(q.kind) ? 1 : 0.5);
/** Whether a piece `kind` of width `r` may stand at `p`: a fire clear of everything, and everything clear of the fires. (A building's own middle, with no width, is its posts' to answer for.) */
const fireSafe = (pieces: Piece[], lanes: [Vec, Vec][], kind: string, p: Vec, r: number, ease = 1) => {
  const hot = FIRE.test(kind), rr = r || 0.5;
  return (!hot || lanes.every(([d]) => Math.hypot(d.x - p.x, d.z - p.z) >= rr + FIRE_GAP.door * ease))
    && pieces.every(q => (!hot && !FIRE.test(q.kind)) || /^t_(home|market|church|blacksmith|windmill|lumbermill|watch|wall|gate)/.test(q.kind) || Math.hypot(q.x - p.x, q.z - p.z) >= girth(q) + rr + (/^_wall|tent/.test(q.kind) || /tent/.test(kind) ? FIRE_GAP.wall : FIRE_GAP.thing) * ease);
};

/** A settlement's quest board (Steve 2026-12-26: "in the centre or near center of the town"): `r` the room it needs, `front` the clear ground before it for whoever reads
 *  it, and nothing tall within `over` m south of it, between it and the camera; `wall` more room beside a building, `clear` from any building's walls and `door` from any door, and
 *  never before a door within `porch` m, where on the screen it would stand across it (Steve 2026-12-26: "almost blocking the door"); and `wing` clear to either side of the flight master, whose
 *  wing floats over his head and so, on the screen, over whatever stands just behind him (2026-12-26: it hid the notices in most settlements). */
const BOARD = { r: 1.3, front: 2.2, over: 5, wall: 0.8, clear: 4, door: 5, porch: 7.5, wing: 2.7 };
/** Where it goes: as near the middle as can be, and better on your side of it, so you see it as you land; out of the streets and the way in from where you land. (No random numbers.) */
function boardSpot(c: Vec, pieces: Piece[], streets: [Vec, Vec][], lanes: [Vec, Vec][], { at, nest, land }: ReturnType<typeof arriveOn>): Vec {
  const off = (p: Vec, q: Vec) => Math.hypot(p.x - q.x, p.z - q.z), stood = [...pieces.filter(q => q.r > 0), { ...at, r: 0.8 }, { ...nest, r: ROOST.solid }], walls = pieces.filter(q => q.r > 0 && /^_wall|^t_|tent/.test(q.kind));
  for (const lane of [0.4, -0.4, -9]) {
    let best: Vec | null = null, score = Infinity;
    for (let z = c.z - GREEN.n; z <= c.z + GREEN.s; z += 0.5) for (let x = c.x - GREEN.x; x <= c.x + GREEN.x; x += 0.5) {
      const p = { x, z }, d = off(p, c) + off(p, land) * 0.3 + (z > c.z ? 0.6 : 0), read = { x, z: z + BOARD.front };
      if (d >= score || off(p, land) < WAYS.land + 1.1 || segDist(p, land, c) < BOARD.r + 1 || streets.some(([s, e]) => segDist(p, s, e) < BOARD.r + 1.2) || lanes.some(([s, e]) => segDist(p, s, e) < BOARD.r + lane)) continue;
      if (stood.some(q => off(q, p) < q.r + BOARD.r + BOARD.wall || segDist(q, p, read) < q.r + 0.6 || (q.r > 1.2 && q.z > z && q.z - q.r - z < BOARD.over && Math.abs(q.x - x) < q.r + 0.8))) continue;
      if (Math.abs(x - at.x) < BOARD.wing && z > at.z - 5.2 && z < at.z + 2.1) continue;
      if (walls.some(q => off(q, p) < q.r + BOARD.clear) || lanes.some(([q]) => off(q, p) < BOARD.door || (Math.abs(q.x - x) < BOARD.r + 1.1 && z > q.z && z - q.z < BOARD.porch))) continue;
      best = p; score = d;
    }
    if (best) return best;
  }
  return { x: c.x + 3, z: c.z - 3 }; // (never without room, but just in case)
}

/** Stormwind's street furniture (Steve, 2026-12-25), each from pictures of Stormwind (scripts/blender/lm_kingsreach.py): how much room it takes, and how much of that is solid. */
const DRESS_ROOM = { lamp: [0.45, 0.35], bed: [1.9, 0], planter: [1.75, 1.15], pine: [1.6, 1.05], wagon: [1.9, 1.2], fountain: [3.2, 2.8] } as const;
/** How it's set out (m): the lamps' distance apart along a street (about), the least there may be between any two, how far one may be moved along to clear a door, how far off its middle they and the beds stand, and how far apart the beds and the trees are. */
const CITY_DRESS = { lamps: 7.5, lampGap: 5, nudge: 2.5, beds: 6.5, lampOff: 2.65, bedOff: 3.5, trees: 7.5, square: 9.5 };
/** Where Stormwind's lamps stand: always in pairs, one straight across the street from the other (Steve 2026-12-27: "The lampposts need to be
 *  symmetrical to the paths"), at the corners where streets meet and evenly between. One near a corner stands beside both streets, so it has its
 *  twin across each; where any of them has no room (a door, a tree), they all move along together, or none stands there. */
export function lampSpots(streets: [Vec, Vec][], square: [Vec, Vec][], ok: (p: Vec) => boolean): Vec[] {
  const { lampOff: off, lampGap, lamps, nudge } = CITY_DRESS, out: Vec[] = [], apart = (p: Vec, q: Vec) => Math.hypot(p.x - q.x, p.z - q.z);
  const set = (...all: Vec[]): boolean => {
    for (const q of all) for (const [s, e] of streets) { const t = twin(q, s, e); if (t && all.every(o => apart(o, t) > 0.1)) all.push(t); }
    const more = all.filter(q => out.every(o => apart(o, q) > 0.1));
    if (!more.every((q, k) => ok(q) && [...out, ...more.slice(0, k)].every(o => apart(o, q) >= lampGap))) return false;
    out.push(...more); return true;
  };
  for (const [s, e] of streets) {
    const L = apart(s, e), u = { x: (e.x - s.x) / L, z: (e.z - s.z) / L }, along = (p: Vec) => (p.x - s.x) * u.x + (p.z - s.z) * u.z;
    const edge = (d: number): Vec => ({ x: s.x + u.x * d - u.z * off, z: s.z + u.z * d + u.x * off }), inside = (d: number) => d > 0 && d < L;
    // (Its corners: either end, and where others cross it or run into it, the square's rows as one. Both sides of a corner move off it alike.)
    const corners: [number, number][] = [];
    for (const d of [0, L, ...[...streets, ...square].filter(([a, b]) => Math.abs((b.x - a.x) * u.x + (b.z - a.z) * u.z) < 0.1 && segDist({ x: s.x + u.x * along(a), z: s.z + u.z * along(a) }, a, b) < 0.1).map(([a]) => along(a))].sort((a, b) => a - b)) {
      const last = corners.at(-1); if (last && d - last[1] < off * 2) last[1] = d; else corners.push([d, d]);
    }
    for (const [from, to] of corners) for (let k = 0; k <= nudge; k += 0.5) if (set(...[from - off - k, to + off + k].filter(inside).map(edge))) break;
    corners.slice(1).forEach(([to], k) => {
      const from = corners[k][1] + off, gap = to - off - from, n = Math.round(gap / lamps);
      for (let i = 1; i < n; i++) for (let j = 0; j <= nudge * 4; j++) if (set(edge(from + gap * i / n + (j % 2 ? 1 : -1) * Math.ceil(j / 2) * 0.5))) break;
    });
  }
  return out;
}
/** Straight across a street from something standing at its edge, if it's beside it. */
export function twin(p: Vec, s: Vec, e: Vec): Vec | null {
  const L = Math.hypot(e.x - s.x, e.z - s.z), u = { x: (e.x - s.x) / L, z: (e.z - s.z) / L }, d = (p.x - s.x) * u.x + (p.z - s.z) * u.z, side = (p.z - s.z) * u.x - (p.x - s.x) * u.z;
  return d > 0 && d < L && Math.abs(side) < CITY_DRESS.lampOff + 0.5 ? { x: p.x + 2 * side * u.z, z: p.z - 2 * side * u.x } : null;
}
/** The city's lamps along its streets, kerbed beds between them, a fountain by the square, ale wagons by the tavern, the smithy and the mill, and trees in planters over its lawns: wherever there's room, clear
 *  of the paths, the doors and whoever stands about. (No random numbers: the rest of the city as it was.) */
function cityDress(b: { x0: number; x1: number; z0: number; z1: number }, pieces: Piece[], streets: [Vec, Vec][], lanes: [Vec, Vec][], ways: [Vec, Vec][], folk: Vec[], square: Vec): Piece[] {
  // (Open ground before the Meeting Stone.)
  const south = streets.filter(([s, e]) => Math.abs(s.z - e.z) < 0.5 && s.z < ways[0][0].z && Math.min(s.x, e.x) <= ways[0][0].x && Math.max(s.x, e.x) >= ways[0][0].x).reduce((m, [s]) => Math.max(m, s.z), square.z);
  const out: Piece[] = [], taken: { x: number; z: number; r: number }[] = [{ x: square.x, z: south - 3, r: 3 }], solid = pieces.filter(q => q.r > 0 || /^t_(barrel|crate|sack|bucket|lumber|wheelbarrow)|^lm_flag/.test(q.kind)).map(q => ({ x: q.x, z: q.z, r: Math.max(q.r, 0.5) }));
  const ok = (p: Vec, r: number, gap = 0.7) => p.x - r > b.x0 + 1.6 && p.x + r < b.x1 - 1.6 && p.z - r > b.z0 + 2.4 && p.z + r < b.z1 - 1.8
    && streets.every(([s, e]) => segDist(p, s, e) > r + 1.95) && lanes.every(([s, e]) => segDist(p, s, e) > r + 1.1) && ways.every(([s, e]) => segDist(p, s, e) > r + 1)
    && folk.every(q => Math.hypot(q.x - p.x, q.z - p.z) > r + 1.6) && [...solid, ...taken].every(q => Math.hypot(q.x - p.x, q.z - p.z) > q.r + r + gap);
  const put = (kind: keyof typeof DRESS_ROOM, p: Vec, rot = 0) => { const [room, r] = DRESS_ROOM[kind]; out.push({ kind: `lm_kr_${kind}`, ...p, rot, scale: 1, r }); taken.push({ ...p, r: room }); };
  const grid = (step: number) => { const g: Vec[] = []; for (let z = b.z0 + 3; z < b.z1 - 2; z += step) for (let x = b.x0 + 3; x < b.x1 - 2; x += step) g.push({ x, z }); return g; };
  const near = (to: Vec, kind: keyof typeof DRESS_ROOM, far: number) => grid(0.75).filter(p => Math.hypot(p.x - to.x, p.z - to.z) < far && ok(p, DRESS_ROOM[kind][0])).sort((p, q) => Math.hypot(p.x - to.x, p.z - to.z) - Math.hypot(q.x - to.x, q.z - to.z))[0];
  const f = near(square, 'fountain', 40); if (f) put('fountain', f);
  for (const k of ['t_tavern', 't_lumbermill', 't_blacksmith']) { const q = pieces.find(p => p.kind.startsWith(k)), at = q && near(q, 'wagon', 12); if (at) put('wagon', at, k === 't_tavern' ? 0.3 : Math.PI - 0.3); }
  // (The square is several streets side by side, their ends in line: no lamp's twin stands across one of those.)
  const rows = streets.filter(([s, e]) => streets.some(([a, b]) => a !== s && Math.abs(a.z - s.z) < 3.5 && a.x === s.x && b.x === e.x && s.z === e.z));
  const before = taken.shift()!; // (the lamps may line the open ground)
  for (const p of lampSpots(streets.filter(q => !rows.includes(q)), rows, p => ok(p, 0.45, 0.35))) put('lamp', p);
  taken.push(before);
  for (const [s, e] of streets) {
    const L = Math.hypot(e.x - s.x, e.z - s.z), u = { x: (e.x - s.x) / (L || 1), z: (e.z - s.z) / (L || 1) }, off = CITY_DRESS.bedOff;
    for (let d = 2 + CITY_DRESS.beds / 2; d < L - 1; d += CITY_DRESS.beds) for (const side of [-1, 1]) {
      const p = { x: s.x + u.x * d - u.z * off * side, z: s.z + u.z * d + u.x * off * side };
      if (!bedFits(p, u, ok) || out.some(q => q.kind === 'lm_kr_bed' && Math.hypot(q.x - p.x, q.z - p.z) < 4.8)) continue;
      put('bed', p, Math.atan2(-u.z, u.x)); taken.pop();
      for (const t of [-1.4, 0, 1.4]) taken.push({ x: p.x + u.x * t, z: p.z + u.z * t, r: 0.85 });
      for (const t of [-1.45, 0, 1.45]) out.push({ kind: '_wall', x: p.x + u.x * t, z: p.z + u.z * t, rot: 0, scale: 1, r: 0.75 });
    }
  }
  let n = 0;
  for (const p of grid(1.5)) if (ok(p, 1.75) && Math.hypot(p.x - square.x, p.z - square.z) > CITY_DRESS.square && out.every(q => !/planter|pine/.test(q.kind) || Math.hypot(q.x - p.x, q.z - p.z) > CITY_DRESS.trees)) put(n++ % 3 === 1 ? 'pine' : 'planter', p);
  return out;
}
const bedFits = (p: Vec, u: Vec, ok: (p: Vec, r: number, gap?: number) => boolean) => [-1.4, 0, 1.4].every(t => ok({ x: p.x + u.x * t, z: p.z + u.z * t }, 0.85, 0.4));

/** Where a new character first stands in a settlement (Steve 2026-12-19): at its back, as far from every gate as can
 *  be, facing the square with all three quest givers in view (each in sight past the buildings, ahead of you, all within
 *  OVERLOOK.cone of the way you face as the camera, `back` behind you, sees them, none further than `far`), so the first thing seen
 *  is the quests, not the way out. Null if no spot will do. */
const LOW = /^(t_well|lm_hay)/;
export function overlook(t: Town): { at: Vec; face: number } | null {
  const O = OVERLOOK, gs = t.givers.slice(0, GIVER_SPOTS), solid = t.pieces.filter(q => q.r >= 0.5);
  const tall = solid.filter(q => !LOW.test(q.kind)); // (the camera sees over a well or a gryphon's hay)
  let best: { at: Vec; face: number } | null = null, score = -Infinity;
  for (let x = t.x - t.wide / 2 + O.pad; x <= t.x + t.wide / 2 - O.pad; x += 0.5) for (let z = t.z - t.deep / 2 + O.pad; z <= t.z + t.deep / 2 - O.pad; z += 0.5) {
    const p = { x, z };
    if (!solid.every(q => Math.hypot(q.x - p.x, q.z - p.z) > q.r + O.room)) continue;
    if (gs.some(g => { const d = Math.hypot(g.x - p.x, g.z - p.z); return d < O.near || d > O.far; })) continue;
    if (!gs.every(g => tall.every(q => segDist({ x: q.x, z: q.z }, p, g) > q.r + 0.2))) continue;
    // (Faced at the middle of the three as the camera sees them, from behind you.)
    const mid = { x: gs.reduce((a, g) => a + g.x, 0) / gs.length, z: gs.reduce((a, g) => a + g.z, 0) / gs.length };
    const f0 = Math.atan2(mid.x - p.x, mid.z - p.z), cam = { x: p.x - Math.sin(f0) * O.back, z: p.z - Math.cos(f0) * O.back };
    const off = gs.map(g => Math.atan2(Math.sin(Math.atan2(g.x - cam.x, g.z - cam.z) - f0), Math.cos(Math.atan2(g.x - cam.x, g.z - cam.z) - f0)));
    const lo = Math.min(...off), hi = Math.max(...off);
    const face = f0 + (lo + hi) / 2;
    if (hi - lo > O.cone * 2 || gs.some(g => Math.abs(Math.atan2(Math.sin(Math.atan2(g.x - p.x, g.z - p.z) - face), Math.cos(Math.atan2(g.x - p.x, g.z - p.z) - face))) > O.ahead)) continue; // (each ahead of the way you'll face)
    if (!gs.every(g => tall.every(q => segDist({ x: q.x, z: q.z }, cam, g) > q.r * O.over))) continue; // (nor hidden from the camera by a roof)
    const sc = Math.min(...t.gates.map(g => Math.hypot(g.at.x - p.x, g.at.z - p.z))) - (hi - lo) * 4;
    if (sc > score) { score = sc; best = { at: p, face }; }
  }
  return best;
}

/** In front of a building's door (it faces its street): where to walk up to it. */
export function doorOf(q: { kind: string; x: number; z: number; rot: number }, out = 1.5): Vec {
  const k = /^t_([a-z]+?)(?:_[a-z]+)?$/.exec(q.kind)?.[1] ?? '', dd = (ownDoor(q.kind) ?? (FOOT[k] ? FOOT[k][1] : SIZE[k] ?? 3)) + out;
  return { x: q.x + Math.sin(q.rot) * dd, z: q.z + Math.cos(q.rot) * dd };
}
