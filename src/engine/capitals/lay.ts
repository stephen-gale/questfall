// Lays out a city from a plan of its own rather than inside Stormwind's walls: Orgrimmar (orgrimar.ts) and every capital here.
// Where you can walk is the plan's `open` (round-ended strips), and what stands round it (cliffs, walls, the edge of a drop) is
// modelled from the same strips, so the two always meet.
import { MEETING } from '../meeting';
import type { Beast } from '../peoples';
import { roostPieces, type Town } from '../town';
import type { Vec } from '../types';

type Piece = Town['pieces'][number];
/** Something standing in a city: its kind, where (metres about the middle, x east, z south), which way it faces, how big. */
export type Spot = [kind: string, x: number, z: number, face: number, scale?: number, y?: number];
export type Folk = [kind: string, x: number, z: number, face: number, walk?: [number, number][]];
/** What's solid of a building ([x, z toward its door, r], in its own frame), and how far from its middle its door is; `scale` and `sy`: how big it's drawn. */
export interface Built { solid: [number, number, number][]; door?: number; scale?: number; sy?: number }
export interface OpenCity {
  wide: number; deep: number;
  open: number[][]; // [ax, az, bx, bz, r]
  /** Canals and pools: middle, how far each way, and 1 for a square one. */
  pools?: number[][];
  cliffs: number[][]; rim: string; // [n, x, z]: the pieces round it, `<rim><n>`
  spots: Spot[]; bits: Spot[]; streets: [number, number][][]; folk: Folk[];
  start: [number, number]; gate: [number, number];
  flight: { at: [number, number]; face: number; land: [number, number]; roost: { at: [number, number]; face: number }; beast: Beast; flyer: string };
  /** Its districts, each a rectangle (the first that holds a point is its): paved each their own way (ui/capitalLook.ts). */
  wards?: [name: string, x0: number, z0: number, x1: number, z1: number][];
  /** Past this z the ground's shut though it's drawn open (a pass on out of a gate). */
  shut?: number;
}

/** How far a point (about the middle) is outside the open ground: under 0 on it. */
export function outside(open: number[][], x: number, z: number): number {
  let best = Infinity;
  for (const [ax, az, bx, bz, r] of open) {
    const dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz, t = l2 ? Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / l2)) : 0;
    best = Math.min(best, Math.hypot(x - ax - dx * t, z - az - dz * t) - r);
  }
  return best;
}
/** The rim's foot, solid: a band of posts just past the open ground, a body's width apart. */
export const RIM = { step: 1.2, from: 0.75, to: 2.3, r: 0.95 };
/** How far in front of the inn's door the Hearthstone sets you down. */
const HEARTH_OUT = 1.8;

export function layOpen(c: OpenCity, built: (kind: string) => Built | undefined, mid: Vec, name: string): Town {
  const at = (x: number, z: number): Vec => ({ x: mid.x + x, z: mid.z + z }), pieces: Piece[] = [], lanes: [Vec, Vec][] = [], shut = c.shut ?? Infinity;
  const streets = c.streets.map(([a, b]) => [at(...a), at(...b)] as [Vec, Vec]);
  for (const [n, x, z] of c.cliffs) pieces.push({ kind: `${c.rim}${n}`, ...at(x, z), rot: 0, scale: 1, r: 0 });
  for (let x = -c.wide / 2 - 3; x <= c.wide / 2 + 3; x += RIM.step) for (let z = -c.deep / 2 - 3; z <= c.deep / 2 + (c.shut ? 0 : 3); z += RIM.step) {
    const d = outside(c.open, x, z), closed = z > shut && d <= RIM.from; if (!closed && (d < RIM.from || d > RIM.to)) continue;
    pieces.push({ kind: '_wall', ...at(x, z), rot: 0, scale: 1, r: RIM.r });
  }
  for (const [kind, x, z, rot, scale = 1] of c.spots) {
    const p = at(x, z), own = built(kind), cos = Math.cos(rot), sin = Math.sin(rot);
    pieces.push({ kind, ...p, rot, scale: own?.scale ?? scale, ...(own?.sy && { sy: own.sy }), r: kind === 't_meeting_stone' ? MEETING.solid : own || kind === 't_meeting_ring' ? 0 : 0.5 });
    for (const [lx, lz, r] of own?.solid ?? []) pieces.push({ kind: '_wall', x: p.x + lx * cos + lz * sin, z: p.z - lx * sin + lz * cos, rot: 0, scale: 1, r });
    if (kind === 't_meeting_ring') for (const sx of [-1, 1]) for (const sz of [-1, 1]) pieces.push({ kind: '_wall', x: p.x + sx * MEETING.stones * Math.SQRT1_2, z: p.z + sz * MEETING.stones * Math.SQRT1_2, rot: 0, scale: 1, r: 0.4 });
    if (!own?.door) continue;
    // (A path from its door to the nearest street.)
    const door = { x: p.x + sin * own.door, z: p.z + cos * own.door }; let best = door, bd = Infinity;
    for (const [a, b] of streets) {
      const dx = b.x - a.x, dz = b.z - a.z, t = Math.max(0, Math.min(1, ((door.x - a.x) * dx + (door.z - a.z) * dz) / (dx * dx + dz * dz))), q = { x: a.x + dx * t, z: a.z + dz * t }, d = Math.hypot(q.x - door.x, q.z - door.z);
      if (d < bd) { bd = d; best = q; }
    }
    lanes.push([door, best]);
  }
  for (const [kind, x, z, rot, scale = 1, y] of c.bits) if (scale > 0.1) pieces.push({ kind, ...at(x, z), rot, scale, r: /palm|rack|target|pine|oak|tree/.test(kind) ? 0.4 : 0, ...(y && { y }) }); // (y: on the lower ground behind the walls)
  const folk: Town['folk'] = c.folk.map(([kind, x, z, face, walk]) => ({ kind, at: walk ? at(...walk[0]) : at(x, z), face, ...(walk && { walk: walk.map(w => at(...w)) }) }));
  const inn = c.spots.find(q => q[0].startsWith('t_tavern_'))!, out = (built(inn[0])?.door ?? 4) + HEARTH_OUT, hearth = at(inn[1] + Math.sin(inn[3]) * out, inn[2] + Math.cos(inn[3]) * out);
  const f = c.flight, flight: Town['flight'] = { at: at(...f.at), face: f.face, land: at(...f.land), roost: { at: at(...f.roost.at), face: f.roost.face }, beast: f.beast };
  pieces.push(...roostPieces(f.beast, flight.roost!.at, f.roost.face), { kind: `lm_flag_${f.beast}`, x: flight.at.x + 1.5, z: flight.at.z - 0.6, rot: 0, scale: 0.92, r: 0 });
  folk.push({ kind: f.flyer, at: flight.at, face: f.face, flight: true });
  return { name, wide: c.wide, deep: c.deep, colour: 'red', x: mid.x, z: mid.z, gates: [{ side: 's', at: at(...c.gate) }], start: at(...c.start), streets, lanes, pieces, folk, givers: [], hearth, flight, canyon: true };
}
