// WoW's own beards, tusks and rings (docs/customisation.md): each by its name there, after its picture. What's worn on the face goes by the painted
// face's own grid (faces.ts), so it sits on every race's lip, cheek and chin; what hangs from it, by the head's measure.
import * as THREE from 'three';
import type { Figure } from './models';
import { grown, type Shell } from './beards';
import { maskOn, toHead } from './faces';
import { dressFace, made, skullOf, type Lock, type Made, type Style } from './hairdo';

/** A place on the face: columns out from its middle (the mouth's corner is 12, the ear 31), the row (brow 16, nose 26, mouth 28, chin 38), off the skin;
 *  and from there across, up and forward. */
export type On = readonly [x: number, row: number, off: number, dx?: number, dy?: number, dz?: number];
export interface Facial {
  /** A Tauren's one ring through the nose, as he was modelled with. */
  ring?: true;
  /** Its hair that lies on the skin. */
  shell?: Shell | readonly Shell[];
  locks?: readonly (Omit<Lock, 'p' | 'to'> & { p: readonly On[]; to?: readonly On[] })[];
  ties?: readonly { at: On; way: On; r: number; both?: true; gold?: true; dye?: number; fine?: number }[];
}
const HAIR = [0.1875, 0.1];
export function wearFacial(f: Figure, race: string, woman: boolean, style: Facial) {
  const face = f.body.getObjectByName('Face') as THREE.SkinnedMesh | undefined, put = face?.userData.put as number[] | undefined, grid = face && maskOn(((face.material as THREE.Material).userData.face as { of: string }).of); if (!face || !put || !grid) return;
  const by = toHead(face).multiply(new THREE.Matrix4().fromArray(put)), turn = new THREE.Matrix3().getNormalMatrix(by), mid = (grid.cols - 1) / 2, a = new THREE.Vector3(), n = new THREE.Vector3(), v = new THREE.Vector3();
  const spot = ([x, row, off, dx = 0, dy = 0, dz = 0]: On): [number, number, number] => {
    const c = Math.min(grid.cols - 1.001, Math.max(0, mid + x)), r = Math.min(grid.rows - 1.001, Math.max(0, row)), i = Math.floor(c), j = Math.floor(r); a.set(0, 0, 0); n.set(0, 0, 0);
    for (const [ii, jj, w] of [[i, j, (1 - c + i) * (1 - r + j)], [i + 1, j, (c - i) * (1 - r + j)], [i, j + 1, (1 - c + i) * (r - j)], [i + 1, j + 1, (c - i) * (r - j)]]) { const k = (jj * grid.cols + ii) * 3; a.addScaledVector(v.fromArray(grid.points, k), w); n.addScaledVector(v.fromArray(grid.normals, k), w); }
    a.applyMatrix4(by); n.applyMatrix3(turn).normalize(); a.addScaledVector(n, off); return [a.x + dx, a.y + dy, a.z + dz];
  };
  const m: Made = made(skullOf(race, woman), { locks: style.locks?.map(l => ({ ...l, p: l.p.map(spot), to: l.to?.map(spot), clear: true })), ties: style.ties?.map(t => ({ ...t, at: spot(t.at), way: spot(t.way), clear: true })) } as Style, 2);
  for (const s of style.shell ? [style.shell].flat() as Shell[] : []) {
    const { P, U, I } = grown(grid, s), first = m.pos.length / 3;
    for (let i = 0; i < P.length / 3; i++) { v.fromArray(P, i * 3).applyMatrix4(by); m.pos.push(v.x, v.y, v.z); m.uv.push(...HAIR); const round = U[i * 2] * 0.2 / 0.38; m.run.push(Math.sin(round), Math.cos(round), U[i * 2 + 1] * 0.3, 3); }
    for (const i of I) m.index.push(first + i);
  }
  dressFace(f, race, woman, m, style.ring);
}
