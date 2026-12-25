// Orgrimar, the Blood Pact's city: Kingsreach's opposite number, built by hand like it (Steve 2026-12-24: "You'll need to
// build orgrimmar like you have the alliance city"), after WoW's own map and pictures (the census: docs/orgrimar.md). A red
// canyon of six valleys joined by passes: the Valley of Strength inside the south gate (the bank under its Sky Tower, the
// flight master, the inn, the auction house, the Meeting Stone), the Valley of Spirits to the west of it, the Cleft of Shadow
// behind, the Drag winding up the east side to the Valley of Honor, and the Valley of Wisdom in the north-west.
// Where you can walk is orgrimar.plan.json's `open` (round-ended strips), which the cliffs are cut from too.
import PLAN from './orgrimar.plan.json';
import { MEETING } from './meeting';
import { YARD } from './pactTowns';
import type { Town } from './town';
import type { Vec } from './types';

type Piece = Town['pieces'][number];
type Spot = [kind: string, x: number, z: number, face: number, scale?: number];
const S = 0, E = Math.PI / 2, W = -Math.PI / 2;

/** Its buildings (scripts/blender/lm_orgrimar.py; ui/world.ts ALIAS says which model): what's solid ([x, z toward the door, r], in
 *  the building's own frame) and how far from its middle the door is. */
const BUILT: Record<string, { solid: [number, number, number][]; door?: number }> = {
  t_home_a_org: { solid: [[0, 0, 2.8]], door: 2.9 }, t_home_b_org: { solid: [[0, 0, 2.9]], door: 3 }, t_home_c_org: { solid: [[0, 0, 3], [2.4, 3.8, 0.8]], door: 3.1 },
  t_home_e_org: { solid: [[-1.6, 0, 3.4], [1.6, 0, 3.4], [-1.9, 4.9, 0.4], [1.9, 4.9, 0.4], [0, 3.6, 0.9]], door: 5 },
  t_home_d_org: { solid: [[0, 0, 3.6], [3.3, 3.4, 0.9]], door: 3.7 },
  t_tavern_org: { solid: [[0, 0, 4.5], [-2.2, 4.6, 0.9], [3.5, 4.8, 0.8]], door: 4.6 }, t_market_org: { solid: [[0, 0, 4.6], [-3, 5.2, 0.8], [3, 5.2, 0.8], [1.8, 4.9, 0.7], [-1.9, 4.8, 0.6]], door: 5.2 },
  t_blacksmith_org: { solid: [[0, 0, 3.6], [-2.9, 4.4, 0.8]], door: 3.6 }, lm_org_skytower: { solid: [[0, 0, 5.4], [-3.6, 5.6, 0.6], [3.7, 5.5, 0.8]], door: 5.4 },
  t_barracks_org: { solid: [[0, 0, 4.4], [-4.2, 0.2, 2.4], [4.2, 0.2, 2.4], [0, 4, 1.7], [-2, 5.7, 0.4], [2, 5.7, 0.4]], door: 5.6 }, t_archery_org: { solid: [[0, 0, 4.7], [-4, 4.6, 0.7], [4, 4.6, 0.7]], door: 4.8 },
  t_hold_org: { solid: [[0, -1.4, 5], [-6.3, 1, 2.6], [6.3, 1, 2.6], [0, 4, 2.2], [-3.2, 4, 1.4], [3.2, 4, 1.4], [-2.6, 6, 0.5], [2.6, 6, 0.5]], door: 6 },
  t_grove_org: { solid: [[0, 0, 3.6], [3.3, 3.4, 0.9], [-3, 3.6, 0.8]], door: 3.7 }, lm_org_mannoroth: { solid: [[0, 0, 2.1]] },
  t_sanctum_org: { solid: [[-2.2, 0, 3.4], [2.2, 0, 3.4], [-2.2, 4.9, 0.4], [2.2, 4.9, 0.4], [0, 3.6, 0.9]], door: 5 }, t_church_org: { solid: [[-1.6, 0, 3.4], [1.6, 0, 3.4], [-1.9, 4.9, 0.4], [1.9, 4.9, 0.4], [0, 3.6, 0.9]], door: 5 },
  t_den_org: { solid: [[-1.6, 0.2, 1.2], [1.6, 0.2, 1.2], [-1.6, -1.6, 1.2], [1.6, -1.6, 1.2], [0, -0.7, 1.6], [-3, 2.7, 0.35], [3, 2.7, 0.35], [2, 3.1, 0.35], [3.4, 1.4, 0.5], [-3.2, 1.5, 0.6]], door: 2.4 }, t_hall_org: { solid: [[-1.6, 0.2, 1.2], [1.6, 0.2, 1.2], [-1.6, -1.6, 1.2], [1.6, -1.6, 1.2], [0, -0.7, 1.6], [-3, 2.7, 0.35], [3, 2.7, 0.35], [2, 3.1, 0.35], [-2, 3.1, 0.35], [3.6, -0.5, 0.6], [-3.5, 0.9, 0.9]], door: 2.4 },
  t_barrow_org: { solid: [[0, -0.8, 3.7], [-1.8, 2.3, 1.1], [1.8, 2.3, 1.1], [-3, 0.5, 1.5], [3, 0.5, 1.5], [-2.2, 3.7, 0.3], [2.2, 3.7, 0.3]], door: 3.6 }, // (the Dread Knight's: the same old hill, under another city)
  lm_org_pool: { solid: [[-2.6, 0, 2.6], [0, 0, 3.2], [2.6, 0, 2.6]] }, lm_org_chasm: { solid: [[-1, 0, 2.2], [1, 0, 2.2]] }, lm_org_watch: { solid: [[0, 0, 2]] },
  lm_org_gate: { solid: [] }, lm_org_tusks: { solid: [[-3.2, 0, 0.7], [3.2, 0, 0.7]] }, lm_org_lantern: { solid: [[0, 0, 0.5]] }, lm_org_coldfire: { solid: [[0, 0, 0.4]] }, lm_org_bonfire: { solid: [[0, 0, 1.4]] },
  lm_org_banner: { solid: [[0, 0, 0.4]] }, lm_org_sign: { solid: [[-0.7, 0, 0.35], [0.7, 0, 0.35]] }, lm_org_spikes: { solid: [[-1, 0, 0.5], [0, 0, 0.5], [1, 0, 0.5]] }, lm_org_ring: { solid: [[-4, 0, 0.7], [4, 0, 0.7], [-3.6, -2.4, 0.7], [3.6, -2.4, 0.7], [-3.6, 2.4, 0.7], [3.6, 2.4, 0.7]] },
};
/** What's solid of one of its huts, wherever it stands (a settlement's too: town.ts), and how far out its door is. */
export const orgSolids = (kind: string) => BUILT[kind]?.solid ?? [];
/** How far in front of one of its buildings' middle its door is (doorOf, town.ts). */
export const orgDoor = (kind: string): number | undefined => BUILT[kind]?.door;

/** What stands where, in metres about the middle (x east, z south), and the way it faces. */
const SPOTS: Spot[] = [
  // The Valley of Strength, inside the gate.
  ['lm_org_gate', 0, 37.5, S], ['lm_org_skytower', -10.5, 6.4, S], ['t_tavern_org', 10, 6.6, S], ['t_market_org', 20, 10, -0.5], ['t_home_b_org', -19, 21.6, 1.2], ['t_home_a_org', 14.5, 22.6, -1.2],
  ['t_meeting_stone', 0, 16, S, MEETING.scale], ['t_meeting_ring', 0, 16, S, 1], ['lm_org_bonfire', -9.5, 22, S], ['lm_org_banner', -4.2, 27.6, S], ['lm_org_banner', 4.2, 27.6, S], ['lm_org_lantern', -5.6, 12, S], ['lm_org_lantern', 5.8, 11.4, S],
  // The way west, and the Valley of Spirits: the trolls' lodges round their pool.
  ['lm_org_tusks', -26, 19.2, 1.3], ['t_sanctum_org', -53.2, 15.6, S], ['t_church_org', -39.4, 14.6, S], ['lm_org_pool', -46, 26.6, S], ['lm_org_watch', -34.6, 28.4, -0.5], ['lm_totem', -57, 23.5, E], ['lm_org_sign', -33.5, 16.4, -0.3],
  // The Cleft of Shadow, and the way down to Ragefire.
  ['t_den_org', -5.6, -19.4, 0.15], ['t_hall_org', 7.2, -19.4, -0.15], ['lm_org_chasm', 7.6, -10.6, S], ['lm_org_coldfire', -8, -10.4, S], ['lm_org_coldfire', -2.4, -8.8, S], ['lm_org_coldfire', 2.6, -21.6, S],
  // The Drag: shops up the winding street.
  ['t_home_c_org', 30, 6.8, S], ['t_home_a_org', 37.6, -0.6, E], ['t_home_b_org', 52, 6.8, W], ['t_blacksmith_org', 38.4, 21.6, 0.35], ['lm_org_lantern', 26.4, 11.4, S], ['lm_org_lantern', 42, 5.4, S], ['lm_org_sign', 49.4, 11, -0.6], ['lm_org_tusks', 44.8, -9, S],
  // The Valley of Honor.
  ['t_barracks_org', 42, -31.4, S], ['t_archery_org', 28.8, -27.4, 0.2], ['lm_org_ring', 53, -19.6, S], ['t_home_a_org', 55.6, -29.6, -0.4], ['lm_org_banner', 35.4, -26.4, S], ['lm_org_banner', 48.8, -27.4, S], ['lm_org_spikes', 33, -11.4, 0.2], ['lm_org_spikes', 54.4, -11.8, -0.6],
  // The Valley of Wisdom.
  ['t_barrow_org', -55, -23, 0.3, 1.25], ['t_hold_org', -41, -28.8, S], ['t_grove_org', -26.4, -25, -0.1], ['lm_org_mannoroth', -31.4, -11.6, S], ['lm_org_bonfire', -48.6, -13.6, S], ['lm_org_bonfire', -33.6, -19.8, S], ['lm_org_banner', -47.8, -20.6, S], ['lm_org_watch', -57, -26, 0.5], ['lm_org_lantern', -20.6, -14.8, S],
];
/** Small things about the place, nothing to bump into. */
const BITS: Spot[] = [
  ['ds_cactus_1', -22.6, 8.6, 1, 1.5], ['ds_cactus_4', -15.4, 26, 0, 1.7], ['ds_cactus_3', 23, 20.6, 2, 1.7], ['ds_cactus_5', 9.4, 25.4, 0, 1.3], ['ds_cactus_4', 25, -13.6, 0, 1.6], ['ds_cactus_1', 48.8, 17, 0, 1.4], ['ds_cactus_3', 59, -24, 1, 1.6], ['ds_cactus_4', -56.4, -16, 0, 1.7], ['ds_cactus_5', -22.4, -14, 0, 1.3], ['ds_cactus_1', 25, -35, 0, 1.4],
  ['pk_palm_1', -59, 19.8, 0, 1.9], ['pk_palm_2', -53, 31.6, 1, 1.8], ['pk_palm_1', -39.4, 31.8, 2, 1.7], ['pk_palm_3', -46.6, 13, 3, 1.7], ['pk_palm_2', 2.8, 27, 3, 0.01], ['pk_palm_1', -3.6, 3.4, 1, 1.8], ['pk_palm_2', 58.6, -17.4, 1, 1.8], ['pk_palm_1', 34.4, -35, 1, 1.8],
  ['sv_grass_b', -14, 24.6, 0, 1.9], ['sv_tuft', 7.8, 26.2, 0, 1.9], ['sv_tuft', -24, 13, 0, 1.8], ['sv_grass_b', 24.6, 15.2, 0, 1.8], ['sv_tuft', -52, 22.6, 0, 1.9], ['sv_grass_b', -40, 25.4, 0, 1.9], ['sv_grass_b', -38.4, 19.8, 0, 1.6], ['sv_tuft', 36, -14, 0, 1.9], ['sv_grass_b', 48, -14.4, 0, 1.9], ['sv_tuft', -53, -30, 0, 1.9], ['sv_grass_b', -44.6, -13, 0, 1.9], ['sv_tuft', 42.8, 9.6, 0, 1.7],
  ['t_crate', 5.6, 8, 0.4, 4], ['t_barrel', 5, 9.2, 0, 4], ['t_crate_b', 24.4, 13.6, 1, 4], ['t_barrel', 33.6, 8.8, 0, 4], ['t_crate', 41, -2.6, 0.6, 4], ['t_barrel', 35, 20.6, 0, 4], ['t_crates_long', 41.8, 23.4, 0.3, 4], ['t_weaponrack', 36.4, -22.6, 0.3, 4], ['t_target', 24.4, -21.6, 0.4, 4], ['t_target', 27.2, -20.6, 0.2, 4], ['t_weaponrack', 57.2, -14.6, -0.5, 4], ['t_sack', 34, 9.6, 0, 4], ['t_barrel', -11, -17, 0, 4], ['t_crate_b', 11.8, -17.4, 1, 4],
];
/** Its people's own things wherever the ground was bare (pactTowns.ts, `YARD`), clear of the streets, the doors and the walkers' ways. */
const YARDS: [id: string, x: number, z: number, face: number][] = [
  ['stores', 27.6, 19.2, -0.5], ['spears', 49.3, -1.8, 0.2], ['logpile', 43, 13.6, -0.2], ['tanrack', -55, -13.7, 0.5], ['spit', 28.3, -15.1, 0.1], ['tanrack', -20.7, 6.6, -0.3], ['hidestores', -52.9, -32.6, 0.4],
  ['logpile', -29.8, -33.3, 0], ['stores', 37.4, 8.7, -0.4], ['spit', -40.3, -9.5, 0.3], ['spears', 51.4, -35.4, -0.1], ['tanrack', -25.6, -13.7, -0.5], ['logpile', 21.3, 20.6, 0.2], ['stores', -4.6, 23.4, -0.2],
  ['tanrack', -13.7, 25.5, 0.5], ['stores', 37.4, -15.1, 0.1], ['spears', 49.3, -13, -0.3], ['fishrack', -31.2, 24.1, 0.4], ['hidestores', -44.5, -17.2, 0], ['logpile', -48.7, -34, -0.4], ['spears', 32.5, 18.5, 0.3],
  ['spit', 59.1, -24.9, -0.1], ['hidestores', -36.1, -9.5, -0.5], ['bones', -34, -34, 0.2], ['tanrack', 40.9, -5.3, -0.2], ['fishrack', -58.5, 26.9, 0.5], ['stores', 31.1, -34.7, 0.1], ['spears', 45.1, 10.1, -0.3],
];
/** Its streets: paved, from the gate and up through every valley. */
const STREETS: [number, number][][] = [
  [[0, 35], [0, 16]], [[-15, 16], [15, 16]], [[0, 16], [0, -12.5]], [[-15, 16], [-28, 20]], [[-28, 20], [-47, 20.6]], [[-47, 20.6], [-47, -8]], [[-47, -8], [-41, -16]], [[-41, -16], [-21, -17.6]], [[-21, -17.6], [0, -13.4]],
  [[0, -13.4], [26, -20]], [[26, -20], [44, -18]], [[44, -18], [45.6, 3]], [[45.6, 3], [38, 14.6]], [[38, 14.6], [15, 16]],
];

/** Who's about: where, which way, and for the walkers the way they walk. */
const FOLK: [kind: string, x: number, z: number, face: number, walk?: [number, number][]][] = [
  ['folk_guard_orc', -3.4, 30.4, S], ['folk_guard_orc', 3.4, 30.4, S], ['folk_guard_orc', -6.6, 13.2, 0.3], ['folk_guard_tauren', -35.6, -22, 0.2], ['folk_guard_tauren', -46.4, -22, -0.2], ['folk_guard_orc', 38.4, -23.4, 0.2], ['folk_guard_orc', 45.8, -23.4, -0.2], ['folk_guard_deathless', 3, -17.2, 0], ['folk_guard_orc', 41.4, -11.4, 1.2],
  ['folk_man_orc', -11.8, 19.6, 2.4], ['folk_woman_orc', -10.2, 19.2, -2.6], ['folk_goodwife_orc', 7.4, 12.6, 0.5], ['folk_worker_orc', 17.2, 16.6, -2.8], ['folk_man_troll', 18.6, 17, -2.4], ['folk_goodwife_tauren', 14, 14, 2],
  ['folk_man_troll', -42.4, 21.2, 0.4], ['folk_woman_troll', -50, 22.2, 1.6], ['folk_worker_troll', -40.6, 23, -1.2], ['folk_woman_troll', -55, 27.4, 1.4],
  ['folk_man_deathless', -3.2, -15.4, 1.4], ['folk_lady_deathless', 9.8, -15.2, -0.8], ['folk_elder_deathless', 2.6, -10, 1.6],
  ['folk_worker_orc', 37, 17.6, 0.6], ['folk_woman_orc', 32.4, 10.8, 0.4], ['folk_man_orc', 47.4, 7.6, -1.2], ['folk_goodwife_orc', 41.8, 0.4, 1.4],
  ['folk_worker_orc', 53, -19, 1.2], ['folk_man_orc', 55, -19.6, -1.9], ['folk_woman_orc', 31.6, -20.6, 0.4],
  ['folk_elder_tauren', -29.2, -19.6, 0.4], ['folk_woman_tauren', -24.6, -19.4, -0.3], ['folk_man_tauren', -36.6, -13.4, 1.8],
  ['folk_man_orc', 0, 28, 0, [[1.2, 29], [6.6, 20.6], [15, 16.6], [30, 14.4], [38, 13.4], [44.6, 4], [44, -12]]], ['folk_woman_troll', 0, 0, 0, [[-7, 14.6], [-15, 16.4], [-28, 19.4], [-46, 19.6], [-46, 8]]],
  ['folk_man_tauren', 0, 0, 0, [[-45.4, -9], [-40, -15], [-21, -17], [-10, -15.6]]], ['folk_man_deathless', 0, 0, 0, [[1, 2], [1, -11], [14, -16.6], [27, -19.4], [36, -18]]], ['folk_goodwife_orc', 0, 0, 0, [[6.8, 17.4], [14.4, 17], [24, 16.4]]],
];

/** How far a point (about the middle) is outside the open ground: under 0 on it. */
export function outOf(x: number, z: number): number {
  let best = Infinity;
  for (const [ax, az, bx, bz, r] of PLAN.open) {
    const dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz, t = l2 ? Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / l2)) : 0;
    best = Math.min(best, Math.hypot(x - ax - dx * t, z - az - dz * t) - r);
  }
  return best;
}
/** The rock's foot, solid: a band of posts just past the open ground, a body's width apart; the gate's pass shut short of the gate. */
const ROCK = { step: 1.2, from: 0.75, to: 2.3, r: 0.95, gate: 33 };

/** Orgrimar, laid out about `mid`. */
export function layOrgrimar(mid: Vec, name: string): Town {
  const at = (x: number, z: number): Vec => ({ x: mid.x + x, z: mid.z + z }), pieces: Piece[] = [], lanes: [Vec, Vec][] = [];
  const streets = STREETS.map(([a, b]) => [at(...a as [number, number]), at(...b as [number, number])] as [Vec, Vec]);
  for (const [n, x, z] of PLAN.cliffs) pieces.push({ kind: `lm_org_cliff_${n}`, ...at(x, z), rot: 0, scale: 1, r: 0 });
  for (let x = -PLAN.wide / 2 - 3; x <= PLAN.wide / 2 + 3; x += ROCK.step) for (let z = -PLAN.deep / 2 - 3; z <= PLAN.deep / 2; z += ROCK.step) {
    const d = outOf(x, z), shut = z > ROCK.gate && d <= ROCK.from; if (!shut && (d < ROCK.from || d > ROCK.to)) continue;
    pieces.push({ kind: '_wall', ...at(x, z), rot: 0, scale: 1, r: ROCK.r });
  }
  for (const [kind, x, z, rot, scale = 1] of SPOTS) {
    const p = at(x, z), own = BUILT[kind], c = Math.cos(rot), s = Math.sin(rot);
    pieces.push({ kind, ...p, rot, scale, r: kind === 't_meeting_stone' ? MEETING.solid : own || kind === 't_meeting_ring' ? 0 : 0.5 });
    for (const [lx, lz, r] of own?.solid ?? []) pieces.push({ kind: '_wall', x: p.x + lx * c + lz * s, z: p.z - lx * s + lz * c, rot: 0, scale: 1, r });
    if (kind === 't_meeting_ring') for (const sx of [-1, 1]) for (const sz of [-1, 1]) pieces.push({ kind: '_wall', x: p.x + sx * MEETING.stones * Math.SQRT1_2, z: p.z + sz * MEETING.stones * Math.SQRT1_2, rot: 0, scale: 1, r: 0.4 });
    if (!own?.door) continue;
    // (A path from its door to the nearest street.)
    const door = { x: p.x + s * own.door, z: p.z + c * own.door }; let best = door, bd = Infinity;
    for (const [a, b] of streets) {
      const dx = b.x - a.x, dz = b.z - a.z, t = Math.max(0, Math.min(1, ((door.x - a.x) * dx + (door.z - a.z) * dz) / (dx * dx + dz * dz))), q = { x: a.x + dx * t, z: a.z + dz * t }, d = Math.hypot(q.x - door.x, q.z - door.z);
      if (d < bd) { bd = d; best = q; }
    }
    lanes.push([door, best]);
  }
  for (const [kind, x, z, rot, scale = 1] of BITS) if (scale > 0.1) pieces.push({ kind, ...at(x, z), rot, scale, r: /palm|rack|target/.test(kind) ? 0.4 : 0 });
  for (const [id, x, z, rot] of YARDS) pieces.push({ kind: `lm_pt_${id}`, ...at(x, z), rot, scale: 1, r: YARD[id] });
  const folk: Town['folk'] = FOLK.map(([kind, x, z, face, walk]) => ({ kind, at: walk ? at(...walk[0]) : at(x, z), face, ...(walk && { walk: walk.map(w => at(...w)) }) }));
  const inn = SPOTS.find(q => q[0] === 't_tavern_org')!, hearth = at(inn[1], inn[2] + BUILT.t_tavern_org.door! + 1.8);
  // The wyvern master at the Sky Tower's foot, his wyvern on its roost beside him.
  const flight: Town['flight'] = { at: at(-17.6, 13.6), face: 0.35, land: at(-14.6, 17.2), roost: { at: at(-20.9, 13.2), face: 0.5 }, beast: 'wyvern' };
  pieces.push({ kind: 'lm_org_cleft', ...at((PLAN.cleft[0] + PLAN.cleft[2]) / 2, PLAN.cleft[1]), rot: 0, scale: 1, r: 0 });
  pieces.push({ kind: 'lm_roost_wyvern', ...flight.roost!.at, rot: flight.roost!.face, scale: 1, r: 1.3 }, { kind: 'lm_flag_wyvern', x: flight.at.x + 1.5, z: flight.at.z - 0.6, rot: 0, scale: 0.92, r: 0 });
  folk.push({ kind: 'folk_flyer_orc', at: flight.at, face: flight.face, flight: true });
  return { name, wide: PLAN.wide, deep: PLAN.deep, colour: 'red', x: mid.x, z: mid.z, gates: [{ side: 's', at: at(0, 38) }], start: at(0, 27), streets, lanes, pieces, folk, givers: [], hearth, flight, board: at(7.4, 21.4), canyon: true };
}
