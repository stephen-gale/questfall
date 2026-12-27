// How each capital's ground looks (src/engine/capitals): the paving it's floored with, or the bare ground its streets run over, and
// for those built up on high (Thunder Bluff's mesas, Dalaran) how far down the country under them lies.
import * as THREE from 'three';
import { outOfCapital } from '../engine/capitals';
import type { Capital } from '../engine/sides';
import type { Paint } from '../engine/settlements';
import type { Town } from '../engine/town';
import { effects } from './gfx';
import { flagTile, type Paving } from './tiles';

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
  map: { open: string; edge: string; rock: string };
}
export const CAPITAL_LOOKS: Record<Capital, CapitalLook> = {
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
export const HALL_LOOKS: Record<Capital, { tint: [number, number, number]; paint: Paint }> = {
  ironforge: { tint: [1.12, 0.94, 0.78], paint: { roof: 0xa85e2a, plaster: 0xbca88e, stone: 0x857468, wood: 0x5e4434 } },
  darnassus: { tint: [0.88, 0.88, 1.2], paint: { roof: 0x5c4694, plaster: 0xccc8e0, stone: 0x9a9cb8, wood: 0x5e4658 } },
  exodar: { tint: [1.02, 0.82, 1.22], paint: { roof: 0x8a48b0, plaster: 0xc8b8dc, stone: 0x8a7ca8, wood: 0x5c4468 } },
  thunderbluff: { tint: [1.25, 1.02, 0.74], paint: { roof: 0xb08450 } },
  undercity: { tint: [0.74, 0.8, 0.8], paint: { roof: 0x4a5a44, plaster: 0x98988c, stone: 0x666c74, wood: 0x463c3a } },
  silvermoon: { tint: [1.3, 1.0, 0.84], paint: { roof: 0xb03028, plaster: 0xeadcc0, stone: 0xc0ac8c, wood: 0xa8742c } },
  shattrath: { tint: [1.14, 1.06, 0.88], paint: { roof: 0xc08a3c, plaster: 0xe4d8b8, stone: 0xb0a488, wood: 0x7c5c3c } },
  dalaran: { tint: [1.08, 0.88, 1.14], paint: { roof: 0x6c3c94, plaster: 0xe2d4dc, stone: 0xa494ac, wood: 0x664858 } },
};
/** How far the paving runs in under the rim (m); over a drop, only to the kerb. */
const UNDER = { rim: 1.2, drop: 0.25 }, CELL = 1, REPEAT = 4;

const ramp = (a: number, b: number, x: number) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
/** A capital's floor: its paving under every bit of open ground, stained in broad patches, trodden paler down the middle of its ways,
 *  dark with dirt along the walls and round the buildings' feet. (All in its corners' colours: nothing more to draw.) */
export function capitalFloor(c: Capital, t: Town): THREE.Mesh | null {
  const { paved, drop, stain, spill } = CAPITAL_LOOKS[c]; if (!paved) return null;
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
    const out = [0, 1, 2].map(k => { const a = base[k]; return (a + (other[k] - a) * patch) * s + lit[k] * glow * 0.42; }) as [number, number, number];
    done.set(key, out); return out;
  };
  for (let x = -t.wide / 2 - 4; x < t.wide / 2 + 4; x += CELL) for (let z = -t.deep / 2 - 4; z < t.deep / 2 + 4; z += CELL) {
    if (outOfCapital(c, x + CELL / 2, z + CELL / 2, !!drop) > over) continue;
    for (const [i, j] of [[0, 0], [0, 1], [1, 1], [0, 0], [1, 1], [1, 0]]) {
      const px = x + i * CELL, pz = z + j * CELL;
      pos.push(t.x + px, 0.02, t.z + pz); uv.push(px / REPEAT, -pz / REPEAT); nor.push(0, 1, 0); col.push(...shade(px, pz));
    }
  }
  const g = new THREE.BufferGeometry(), at = (n: string, a: number[], k: number) => g.setAttribute(n, new THREE.BufferAttribute(new Float32Array(a), k));
  at('position', pos, 3); at('normal', nor, 3); at('uv', uv, 2); at('color', col, 3);
  const mat = new THREE.MeshLambertMaterial({ map: flagTile(paved[0]), vertexColors: true });
  mat.onBeforeCompile = sh => effects(sh); mat.customProgramCacheKey = () => 'capital-floor';
  const m = new THREE.Mesh(g, mat); m.receiveShadow = true; m.renderOrder = 2;
  return m;
}
