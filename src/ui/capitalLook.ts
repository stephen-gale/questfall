// How each capital's ground looks (src/engine/capitals): the paving it's floored with, or the bare ground its streets run over, and
// for those built up on high (Thunder Bluff's mesas, Dalaran) how far down the country under them lies.
import * as THREE from 'three';
import { outOfCapital } from '../engine/capitals';
import type { Capital } from '../engine/sides';
import type { Town } from '../engine/town';
import { effects } from './gfx';
import { flagTile, type Paving } from './ground';

interface CapitalLook {
  /** Floored all over with this, in this colour (none: its own ground, painted as a zone's, in `FAR_LOOK`'s `floor`). */
  paved?: [Paving, colour: number];
  /** Its streets' stones (0: none, where the floor's paved already). */
  street: number;
  /** Stands this far (m) above the country round it. */
  drop?: number;
  map: { open: string; edge: string; rock: string };
}
export const CAPITAL_LOOKS: Record<Capital, CapitalLook> = {
  ironforge: { paved: ['slabs', 0xa08a78], street: 0, map: { open: '#a08468', edge: '#e07a2a', rock: '#3e3630' } },
  darnassus: { street: 0xc2c0d8, map: { open: '#5a7a68', edge: '#2e4a58', rock: '#243a4a' } },
  exodar: { paved: ['plates', 0x786a90], street: 0, map: { open: '#8a78b0', edge: '#d088d8', rock: '#3a2c54' } },
  thunderbluff: { paved: ['turf', 0x748248], street: 0xa0948a, drop: 26, map: { open: '#8aa04c', edge: '#8a5430', rock: '#c0a868' } },
  undercity: { paved: ['slabs', 0x70727e], street: 0, map: { open: '#70727e', edge: '#58b030', rock: '#26262e' } },
  silvermoon: { paved: ['marble', 0xc8b49c], street: 0, map: { open: '#dcc094', edge: '#b03028', rock: '#6a4430' } },
  shattrath: { street: 0x8c867a, map: { open: '#a89a74', edge: '#4e6a54', rock: '#3c5244' } },
  dalaran: { paved: ['slabs', 0xa87c88], street: 0, drop: 34, map: { open: '#b49cac', edge: '#7a58a8', rock: '#8c96b4' } },
};
/** How far the paving runs in under the rim (m); over a drop, only to the kerb. */
const UNDER = { rim: 1.2, drop: 0.25 }, CELL = 1, REPEAT = 4;

/** A capital's floor: its paving under every bit of open ground, a shade lighter and darker in broad patches. */
export function capitalFloor(c: Capital, t: Town): THREE.Mesh | null {
  const { paved, drop } = CAPITAL_LOOKS[c]; if (!paved) return null;
  const pos: number[] = [], uv: number[] = [], col: number[] = [], nor: number[] = [], base = new THREE.Color(paved[1]), over = drop ? UNDER.drop : UNDER.rim;
  const shade = (x: number, z: number) => 1 + 0.07 * Math.sin(x * 0.21 + Math.sin(z * 0.13) * 2) + 0.06 * Math.sin(z * 0.27 - x * 0.08);
  for (let x = -t.wide / 2 - 4; x < t.wide / 2 + 4; x += CELL) for (let z = -t.deep / 2 - 4; z < t.deep / 2 + 4; z += CELL) {
    if (outOfCapital(c, x + CELL / 2, z + CELL / 2, !!drop) > over) continue;
    for (const [i, j] of [[0, 0], [0, 1], [1, 1], [0, 0], [1, 1], [1, 0]]) {
      const px = x + i * CELL, pz = z + j * CELL, s = shade(px, pz);
      pos.push(t.x + px, 0.02, t.z + pz); uv.push(px / REPEAT, -pz / REPEAT); nor.push(0, 1, 0); col.push(base.r * s, base.g * s, base.b * s);
    }
  }
  const g = new THREE.BufferGeometry(), at = (n: string, a: number[], k: number) => g.setAttribute(n, new THREE.BufferAttribute(new Float32Array(a), k));
  at('position', pos, 3); at('normal', nor, 3); at('uv', uv, 2); at('color', col, 3);
  const mat = new THREE.MeshLambertMaterial({ map: flagTile(paved[0]), vertexColors: true });
  mat.onBeforeCompile = sh => effects(sh); mat.customProgramCacheKey = () => 'capital-floor';
  const m = new THREE.Mesh(g, mat); m.receiveShadow = true; m.renderOrder = 2;
  return m;
}
