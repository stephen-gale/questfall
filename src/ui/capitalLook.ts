// How each capital's ground looks (src/engine/capitals): the paving it's floored with, or the bare ground its streets run over, and
// for those built up on high (Thunder Bluff's mesas, Dalaran) how far down the country under them lies.
import * as THREE from 'three';
import { outOfCapital, poolOf, wardBox, wardOf } from '../engine/capitals';
import type { Capital } from '../engine/sides';
import type { Paint } from '../engine/settlements';
import type { Town } from '../engine/town';
import { effects } from './gfx';
import { flagTile, type Paving } from './tiles';
import { melt } from './ground';

interface CapitalLook {
  /** Floored all over with this, in this colour (none: its own ground, painted as a zone's, in `FAR_LOOK`'s `floor`). */
  paved?: [Paving, colour: number];
  /** What its paving's stained with in broad patches (dirt, soot, moss, or stones of another colour). */
  stain?: number;
  /** Light from what lies in its canals, on the paving beside them, and how far (m) from its middle they reach. */
  spill?: [colour: number, r: number];
  /** Its streets' stones (0: none, where the floor's paved already). */
  street: number;
  /** Stands this far (m) above the country round it. */
  drop?: number;
  /** What lies behind its walls, seen where they turn to glass before you. */
  yard?: [Paving, colour: number];
  /** Each of its districts' own paving, where they differ (`wards` in its plan): what it's laid with and stained with;
   *  `cobbled`: grass, its streets cobbled over it. Where two meet they run into one another (`SEAM`). */
  wards?: Record<string, { paved: [Paving, colour: number]; stain: number; cobbled?: boolean }>;
  /** Its map's colours (`water`: its canals and pools, where they're drawn). */
  map: { open: string; edge: string; rock: string; water?: string };
}
export const CAPITAL_LOOKS: Record<Capital, CapitalLook> = {
  // Stormwind: grey cobbles about the Trade District, pale flags up the Valley of Heroes and before the Keep, dark brick
  // in Old Town, russet in the Dwarven District, pale stone round the Cathedral, lawns and cobbled lanes in the Mage Quarter and by Lion's Rest.
  kingsreach: { paved: ['slabs', 0xa8a49c], stain: 0x8a8680, street: 0x9a9690, drop: 1.6, yard: ['turf', 0x5e7e40], map: { open: '#b4ae9e', edge: '#7c8088', rock: '#4f6a3c', water: '#3f78b4' }, wards: {
    valley: { paved: ['slabs', 0xa6a8ac], stain: 0x8c8e94 }, stockade: { paved: ['slabs', 0x9c9a94], stain: 0x7c7a74 }, trade: { paved: ['bricks', 0x989a9e], stain: 0x7c7e84 },
    oldtown: { paved: ['bricks', 0x8c6a58], stain: 0x6c5448 }, keep: { paved: ['slabs', 0xa8aab0], stain: 0x8c8e96 }, dwarven: { paved: ['bricks', 0xa0684c], stain: 0x7a5442 },
    cathedral: { paved: ['slabs', 0xb6bcc0], stain: 0x98a0a8 }, harbour: { paved: ['slabs', 0xa49c8e], stain: 0x847c70 }, park: { paved: ['turf', 0x6a8a44], stain: 0x587838, cobbled: true }, mage: { paved: ['turf', 0x64863e], stain: 0x527434, cobbled: true } } },
  ironforge: { paved: ['slabs', 0xa68e7a], stain: 0x6a5244, street: 0, map: { open: '#a08468', edge: '#e07a2a', rock: '#3e3630' } },
  darnassus: { street: 0xc2c0d8, map: { open: '#5a7a68', edge: '#2e4a58', rock: '#243a4a' } },
  exodar: { paved: ['plates', 0x7c6e96], stain: 0x8a5c88, street: 0, map: { open: '#8a78b0', edge: '#d088d8', rock: '#3a2c54' } },
  thunderbluff: { paved: ['turf', 0x748248], stain: 0x94884a, street: 0xa0948a, drop: 26, map: { open: '#8aa04c', edge: '#8a5430', rock: '#c0a868' } },
  undercity: { paved: ['slabs', 0x6c7286], stain: 0x4e5e4a, spill: [0x8cf03c, 17], street: 0, map: { open: '#70727e', edge: '#58b030', rock: '#26262e' } },
  silvermoon: { paved: ['marble', 0xccb8a0], stain: 0xb48a62, street: 0, map: { open: '#dcc094', edge: '#b03028', rock: '#6a4430' } },
  shattrath: { street: 0x8c867a, map: { open: '#a89a74', edge: '#4e6a54', rock: '#3c5244' } },
  dalaran: { paved: ['slabs', 0xac7e8a], stain: 0x9c8ca6, street: 0, drop: 34, map: { open: '#b49cac', edge: '#7a58a8', rock: '#8c96b4' } },
};
/** The colours the trainers' halls are drawn in where they stand in each (Steve 2026-12-27: the same buildings everywhere, "decorated
 *  to make them look in keeping with the city"): the town pack's repainted (`paint`), the rest tinted. */
export const HALL_LOOKS: Record<Capital, { tint: [number, number, number]; paint: Paint; own?: Record<string, Paint>; tints?: Record<string, [number, number, number]> }> = {
  // (Stormwind's roofs go by district: blue but for Old Town's red, Cathedral Square's gold, the Mage Quarter's violet and the Dwarven District's brown.)
  kingsreach: { tint: [1, 1, 1], tints: { sanctum: [0.92, 0.95, 1.12], hall: [0.84, 0.74, 1.16] }, paint: { roof: 0x2f5ca0, plaster: 0xe0d2b4, stone: 0xa09c94, wood: 0x6a482e }, own: {
    barracks: { roof: 0xa03a2c, plaster: 0xe0d2b4, stone: 0xa09c94, wood: 0x6a482e }, tavern: { roof: 0xa03a2c, plaster: 0xe0d2b4, stone: 0x948a80, wood: 0x6a482e }, archery: { roof: 0x7a4a34, plaster: 0xccb898, stone: 0x8a847c, wood: 0x6a482e },
    church: { roof: 0xc08c2c, plaster: 0xc4ccd0, stone: 0xaab4bc, wood: 0x705038 }, hall: { roof: 0x6a3a94, plaster: 0xd4ccd0, stone: 0x9c98a0, wood: 0x5c4434 } } },
  ironforge: { tint: [1.12, 0.94, 0.78], paint: { roof: 0xa85e2a, plaster: 0xbca88e, stone: 0x857468, wood: 0x5e4434 } },
  darnassus: { tint: [0.88, 0.88, 1.2], paint: { roof: 0x5c4694, plaster: 0xccc8e0, stone: 0x9a9cb8, wood: 0x5e4658 } },
  exodar: { tint: [1.02, 0.82, 1.22], paint: { roof: 0x8a48b0, plaster: 0xc8b8dc, stone: 0x8a7ca8, wood: 0x5c4468 } },
  thunderbluff: { tint: [1.25, 1.02, 0.74], paint: { roof: 0xb08450 } },
  undercity: { tint: [0.74, 0.8, 0.8], paint: { roof: 0x4a5a44, plaster: 0x98988c, stone: 0x666c74, wood: 0x463c3a } },
  silvermoon: { tint: [1.3, 1.0, 0.84], paint: { roof: 0xb03028, plaster: 0xeadcc0, stone: 0xc0ac8c, wood: 0xa8742c } },
  shattrath: { tint: [1.14, 1.06, 0.88], paint: { roof: 0xc08a3c, plaster: 0xe4d8b8, stone: 0xb0a488, wood: 0x7c5c3c } },
  dalaran: { tint: [1.08, 0.88, 1.14], paint: { roof: 0x6c3c94, plaster: 0xe2d4dc, stone: 0xa494ac, wood: 0x664858 } },
};
/** Eight ways round a point (`inside` runs short where two stretches of ground meet, so an edge is felt for). */
const AROUND = Array.from({ length: 8 }, (_, i) => [Math.cos(i * Math.PI / 4), Math.sin(i * Math.PI / 4)]);
/** How far the paving runs in under the rim (m); over a drop, only to the kerb. */
const UNDER = { rim: 1.2, drop: 0.25 }, CELL = 1, REPEAT = 4;
/** How far one district's paving runs out over the next's (m): never a hard line between two floors (Steve 2026-12-28). */
const SEAM = 3.6;

const ramp = (a: number, b: number, x: number) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
/** A capital's floor: its paving under every bit of open ground, stained in broad patches, trodden paler down the middle of its ways,
 *  dark with dirt along the walls and round the buildings' feet. (All in its corners' colours: nothing more to draw.) */
export function capitalFloor(c: Capital, t: Town): THREE.Mesh[] {
  const look = CAPITAL_LOOKS[c]; if (!look.paved) return [];
  const floors = look.wards ? Object.entries(look.wards).flatMap(([ward, own]) => [false, true].map(seam => paving(c, t, { ...look, ...own }, ward, seam))).filter(m => m.geometry.getAttribute('position').count) : [false, ...(look.drop ? [] : [true])].map(seam => paving(c, t, { ...look, paved: look.paved! }, undefined, seam)); // (none over a drop: its edge is its kerb)
  return look.yard ? [...floors, yard(t, look.yard, look.drop ?? 0)] : floors;
}
/** What lies behind its walls: one sheet under the whole city, just over the country it stands in and under its canals. */
function yard(t: Town, [tile, colour]: [Paving, number], drop: number): THREE.Mesh {
  const w = t.wide + 24, d = t.deep + 24, g = new THREE.PlaneGeometry(w, d, Math.round(w / 4), Math.round(d / 4)).rotateX(-Math.PI / 2).translate(t.x, 0.15 - drop, t.z);
  const at = g.getAttribute('position'), uv = g.getAttribute('uv'); for (let i = 0; i < at.count; i++) uv.setXY(i, at.getX(i) / REPEAT, -at.getZ(i) / REPEAT);
  const mat = new THREE.MeshLambertMaterial({ map: flagTile(tile), color: colour });
  mat.onBeforeCompile = sh => effects(sh); mat.customProgramCacheKey = () => 'capital-yard';
  return new THREE.Mesh(g, mat);
}
/** Its streets and lanes in the districts whose lawns are cobbled over (the whole of it where it has none). */
export function cobbled(c: Capital, t: Town): Town {
  const w = CAPITAL_LOOKS[c].wards; if (!w) return t;
  const on = ([a, b]: Town['streets'][number]) => !!w[wardOf(c, (a.x + b.x) / 2 - t.x, (a.z + b.z) / 2 - t.z) ?? '']?.cobbled;
  return { ...t, streets: t.streets.filter(on), lanes: t.lanes.filter(on) };
}
function paving(c: Capital, t: Town, { paved, drop, stain, spill }: CapitalLook & { paved: [Paving, number] }, ward?: string, seam = false): THREE.Mesh {
  const pos: number[] = [], uv: number[] = [], col: number[] = [], nor: number[] = [], [base, other, lit] = [paved[1], stain ?? paved[1], spill?.[0] ?? 0].map(hex => new THREE.Color(hex).toArray()), over = drop ? UNDER.drop : UNDER.rim;
  // What stands on it, by 8 m squares (its rim's posts left out: `outOfCapital` knows where that is).
  const feet = new Map<string, { x: number; z: number; r: number }[]>(), FAR = 2.2, SQ = 8;
  for (const p of t.pieces) {
    const x = p.x - t.x, z = p.z - t.z; if (p.r < 0.4 || outOfCapital(c, x, z, !!drop) > 0.6) continue;
    for (let i = Math.floor((x - p.r - FAR) / SQ); i <= Math.floor((x + p.r + FAR) / SQ); i++) for (let j = Math.floor((z - p.r - FAR) / SQ); j <= Math.floor((z + p.r + FAR) / SQ); j++) { const k = `${i},${j}`; feet.set(k, [...(feet.get(k) ?? []), { x, z, r: p.r }]); }
  }
  const done = new Map<string, [number, number, number]>();
  const shade = (x: number, z: number): [number, number, number] => {
    const key = `${x},${z}`, had = done.get(key); if (had) return had;
    const inside = -outOfCapital(c, x, z, !!drop); let foot = FAR;
    for (const f of feet.get(`${Math.floor(x / SQ)},${Math.floor(z / SQ)}`) ?? []) foot = Math.min(foot, Math.hypot(f.x - x, f.z - z) - f.r);
    const wave = Math.sin(x * 0.21 + Math.sin(z * 0.13) * 2) * 0.5 + Math.sin(z * 0.27 - x * 0.08) * 0.35 + Math.sin(x * 0.71 + z * 0.53) * 0.25 * Math.sin(z * 0.61 - x * 0.37);
    const patch = ramp(-0.1, 0.75, wave) * 0.6, dirt = (1 - ramp(0, 2.8, inside + wave * 0.6)) * 0.3 + (1 - ramp(0, FAR, foot)) * 0.26, worn = ramp(2.5, 6.5, inside) * ramp(0.6, FAR, foot) * 0.09;
    const s = (1 + 0.05 * wave + worn) * (1 - Math.min(0.45, dirt)), glow = spill ? (1 - ramp(0.2, 3.4, inside)) * (1 - ramp(spill[1] - 3, spill[1], Math.hypot(x, z))) * 0.75 : 0;
    const out = [0, 1, 2].map(k => { return (base[k] + (other[k] - base[k]) * patch) * s + lit[k] * glow * 0.42; }) as [number, number, number];
    done.set(key, out); return out;
  };
  // (Over a drop, corners past the kerb are drawn in to it: an edge that runs as the ground does, not in steps.)
  const drawnIn = (x: number, z: number): [number, number] => {
    for (let n = 0; n < 3; n++) {
      const d = outOfCapital(c, x, z, !!drop) - over; if (d <= 0) break;
      const gx = outOfCapital(c, x + 0.05, z, !!drop) - outOfCapital(c, x - 0.05, z, !!drop), gz = outOfCapital(c, x, z + 0.05, !!drop) - outOfCapital(c, x, z - 0.05, !!drop), g = Math.hypot(gx, gz) || 1;
      x -= gx / g * d; z -= gz / g * d;
    }
    return [x, z];
  };
  const reach = drop ? over + 0.71 * CELL : over, size = seam ? CELL / 2 : CELL, on: number[] = [];
  // (How much of this district's paving lies on another's ground: all of it where they meet, none `SEAM` away. Of two, only the later in the plan lies over.)
  const order = Object.keys(CAPITAL_LOOKS[c].wards ?? {}), mine = order.indexOf(ward ?? ''), known = new Map<string, number>();
  const over2 = (x: number, z: number): number => {
    const key = `${x},${z}`, had = known.get(key); if (had !== undefined) return had;
    let w = wardOf(c, x, z) === ward ? 1 : 0;
    for (let r = SEAM / 12; !w && r < SEAM; r += SEAM / 12) if (AROUND.some(([ax, az]) => wardOf(c, x + ax * r, z + az * r) === ward)) w = 1 - r / SEAM;
    known.set(key, w); return w;
  };
  // (Behind its walls, which turn to glass by you, it wears out into the country there: whole as far as the paving lies in under them.)
  const past = (x: number, z: number) => Math.max(0, Math.min(1, 1 - (outOfCapital(c, x, z) - over - 0.75 * CELL) / SEAM));
  // (Only its own corner of the city looked over.)
  const box = ward && wardBox(c, ward), W = t.wide / 2 + 4, H = t.deep / 2 + 4, [x0, z0, x1, z1] = box ? [Math.max(-W, Math.floor(box[0] - SEAM)), Math.max(-H, Math.floor(box[1] - SEAM)), Math.min(W, box[2] + SEAM), Math.min(H, box[3] + SEAM)] : [-W, -H, W, H];
  for (let x = x0; x < x1; x += size) for (let z = z0; z < z1; z += size) {
    const out = outOfCapital(c, x + size / 2, z + size / 2, !!drop), behind = seam && !ward;
    if (behind ? out < over - CELL || out > over + SEAM + 1.5 * CELL || poolOf(c, x + size / 2, z + size / 2) : out > reach) continue;
    const here = ward && wardOf(c, Math.floor(x) + CELL / 2, Math.floor(z) + CELL / 2); // (whose paving lies there: by the whole cell)
    if (behind ? false : seam ? !here || order.indexOf(here) >= mine || ![[0, 0], [0, 1], [1, 1], [1, 0]].some(([i, j]) => over2(x + i * size, z + j * size)) : here !== ward) continue;
    for (const [i, j] of [[0, 0], [0, 1], [1, 1], [0, 0], [1, 1], [1, 0]]) {
      const cx = x + i * size, cz = z + j * size, [px, pz] = drop ? drawnIn(cx, cz) : [cx, cz];
      pos.push(t.x + px, 0.02, t.z + pz); uv.push(px / REPEAT, -pz / REPEAT); nor.push(0, 1, 0); col.push(...shade(px, pz)); if (seam) on.push(behind ? past(cx, cz) : over2(cx, cz));
    }
  }
  const g = new THREE.BufferGeometry(), at = (n: string, a: number[], k: number) => g.setAttribute(n, new THREE.BufferAttribute(new Float32Array(a), k));
  at('position', pos, 3); at('normal', nor, 3); at('uv', uv, 2); at('color', col, 3);
  const mat = new THREE.MeshLambertMaterial({ map: flagTile(paved[0]), vertexColors: true });
  if (seam) { at('seam', on, 1); mat.transparent = true; mat.depthWrite = false; mat.polygonOffset = true; mat.polygonOffsetFactor = -1; }
  mat.onBeforeCompile = sh => { if (seam) melt(sh); effects(sh); }; mat.customProgramCacheKey = () => `capital-floor-${seam}`;
  const m = new THREE.Mesh(g, mat); m.receiveShadow = true; m.renderOrder = seam ? -0.6 : 2; // (a seam: over both floors, under the streets' cobbles, -0.5)
  return m;
}
