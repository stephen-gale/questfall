// WoW's own beards, tusks and rings (docs/customisation.md): each by its name there, after its picture. What's worn on the face goes by the painted
// face's own grid (faces.ts), so it sits on every race's lip, cheek and chin; what hangs from it, by the head's measure.
import * as THREE from 'three';
import type { Figure } from './models';
import { asset } from './asset';
import { grown, type Shell } from './beards';
import { maskOn, refaced, toHead } from './faces';
import { dressFace, made, skullOf, type Lock, type Made, type Style } from './hairdo';

/** A place on the face: columns out from its middle (the mouth's corner is 12, the ear 31), the row (brow 16, nose 26, mouth 28, chin 38), off the skin;
 *  and from there across, up and forward. */
export type On = readonly [x: number, row: number, off: number, dx?: number, dy?: number, dz?: number];
export interface Facial {
  /** Not worn but the face itself: one of the Undead's Features, a face of its own (`public/models/faces/<who>-<feature>`). */
  feature?: string;
  /** A Tauren's one ring through the nose, as he was modelled with. */
  ring?: true;
  /** Its hair that lies on the skin. */
  shell?: Shell | readonly Shell[];
  locks?: readonly (Omit<Lock, 'p' | 'to'> & { p: readonly On[]; to?: readonly On[] })[];
  /** What runs on round the head from the face (`At`, hairdo.ts). */
  wraps?: readonly Lock[];
  /** Rings and studs through the ears and nose: from the middle of the head, across, up and forward, or on the face. `across`: seen edge on from before. */
  rings?: readonly { at?: readonly [number, number, number]; on?: On; r: number; both?: true; dye?: number; fine?: number; across?: true }[];
  /** Painted on the skin: shapes on the face's picture, across from its middle and down it (hundredths), in the hair's colour or their own. */
  marks?: readonly Mark[];
  ties?: readonly { at: On; way: On; r: number; both?: true; gold?: true; dye?: number; fine?: number }[];
}
export interface Mark { shape: readonly (readonly [number, number])[]; both?: true; colour?: number; strength?: number; soft?: number }
const SILVER = 0xc6ccd4;
const HAIR = [0.1875, 0.1];
/** What a style is made of, for this face (a mob's too: mobHair.ts). */
export function facialMade(face: THREE.SkinnedMesh | undefined, race: string, woman: boolean, style: Facial): Made | undefined {
  const put = face?.userData.put as number[] | undefined, grid = face && maskOn(((face.material as THREE.Material).userData.face as { of: string }).of); if (!face || !put || !grid) return;
  const by = toHead(face).multiply(new THREE.Matrix4().fromArray(put)), turn = new THREE.Matrix3().getNormalMatrix(by), mid = (grid.cols - 1) / 2, a = new THREE.Vector3(), n = new THREE.Vector3(), v = new THREE.Vector3();
  const spot = ([x, row, off, dx = 0, dy = 0, dz = 0]: On): [number, number, number] => {
    const c = Math.min(grid.cols - 1.001, Math.max(0, mid + x)), r = Math.min(grid.rows - 1.001, Math.max(0, row)), i = Math.floor(c), j = Math.floor(r); a.set(0, 0, 0); n.set(0, 0, 0);
    for (const [ii, jj, w] of [[i, j, (1 - c + i) * (1 - r + j)], [i + 1, j, (c - i) * (1 - r + j)], [i, j + 1, (1 - c + i) * (r - j)], [i + 1, j + 1, (c - i) * (r - j)]]) { const k = (jj * grid.cols + ii) * 3; a.addScaledVector(v.fromArray(grid.points, k), w); n.addScaledVector(v.fromArray(grid.normals, k), w); }
    a.applyMatrix4(by); n.applyMatrix3(turn).normalize(); a.addScaledVector(n, off); return [a.x + dx, a.y + dy, a.z + dz];
  };
  const m: Made = made(skullOf(race, woman), { locks: [...(style.locks ?? []).map(l => ({ ...l, p: l.p.map(spot), to: l.to?.map(spot), clear: true })), ...(style.wraps ?? [])], ties: [
    ...(style.ties ?? []).map(t => ({ ...t, at: spot(t.at), way: spot(t.way), clear: true as const })),
    ...(style.rings ?? []).map(({ at, on, r, both, dye = SILVER, fine = 0.2, across }) => { const [x, y, z] = at ?? spot(on!); return { at: [x, y, z] as const, way: (across ? [x + 1, y, z + 0.4] : [x + 0.35, y, z + 1]) as [number, number, number], r, both, dye, fine, clear: true as const }; }),
  ] } as Style, 2);
  for (const s of style.shell ? [style.shell].flat() as Shell[] : []) {
    const { P, U, I } = grown(grid, s), first = m.pos.length / 3;
    for (let i = 0; i < P.length / 3; i++) { v.fromArray(P, i * 3).applyMatrix4(by); m.pos.push(v.x, v.y, v.z); m.uv.push(...HAIR); const round = U[i * 2] * 0.2 / 0.16; m.run.push(Math.sin(round), Math.cos(round), U[i * 2 + 1] * 0.3, 3); }
    for (const i of I) m.index.push(first + i); m.strands!.push({ from: first, to: m.pos.length / 3, shell: true });
  }
  m.chin = spot([0, 38, 0])[1];
  if (race === 'dwarf' && !woman) { // (his chest's as deep as he is wide: what hangs below his chin lies over what he wears on it, not down inside)
    const chin = spot([0, 38, 0])[1];
    for (let i = 0; i < m.pos.length; i += 3) { const k = Math.min(1, Math.max(0, (chin + 0.02 - m.pos[i + 1]) / 0.14)); m.pos[i + 2] += 0.14 * k * k * (3 - 2 * k); }
  }
  return m;
}
/** `out`: how far a long beard is brought forward (m), to hang over what's on the chest. */
export function wearFacial(f: Figure, race: string, woman: boolean, style: Facial, out = 0) {
  const face = f.body.getObjectByName('Face') as THREE.SkinnedMesh | undefined, m = facialMade(face, race, woman, style); if (!face || !m) return;
  if (out) for (let i = 0; i < m.pos.length; i += 3) { const k = Math.min(1, Math.max(0, (-0.22 - m.pos[i + 1]) / 0.22)); m.pos[i + 2] += out * k * k * (3 - 2 * k); }
  dressFace(f, race, woman, m, style.ring);
  if (style.feature) face.userData.coming = refaced(face, race, woman, style.feature);
  if (style.marks) void marked(face, `${race}_${woman ? 'f' : 'm'}`, style.marks);
}

/** Markings and warpaint, painted over a copy of the face's own picture; what's the hair's colour is told by its alpha, as the brows are (`FACE`, faces.ts). */
const paintings = new Map<readonly Mark[], Promise<THREE.Texture>>();
const image = (t: THREE.Texture) => t.image as CanvasImageSource & { width: number; height: number };
async function marked(face: THREE.SkinnedMesh, of: string, marks: readonly Mark[]) {
  const was = (face.material as THREE.MeshStandardMaterial).map; if (!was) return;
  let p = paintings.get(marks);
  if (!p) paintings.set(marks, p = (async () => {
    // (a Night Elf woman's picture has a marking of its own: hers is put on a face without)
    const from = image(of === 'nightelf_f' ? await new THREE.TextureLoader().loadAsync(asset('models/faces/nightelf_f_bare.webp')) : was), S = 512, sheet = () => { const c = document.createElement('canvas'); c.width = c.height = S; return c.getContext('2d', { willReadFrequently: true })!; };
    const g = sheet(); g.drawImage(from, 0, 0, S, S); const d = g.getImageData(0, 0, S, S);
    for (const { shape, both, colour, strength = 0.9, soft = 1.2 } of marks) {
      const h = sheet(); h.filter = `blur(${soft}px)`; h.fillStyle = '#fff';
      for (const side of both ? [1, -1] : [1]) { const at = shape.map(([x, y]) => [(50 + x * side) / 100 * S, y / 100 * S]), n = at.length; h.beginPath(); for (let i = 0; i < n; i++) { const a = at[i], b = at[(i + 1) % n]; if (!i) h.moveTo((at[n - 1][0] + a[0] * 7) / 8, (at[n - 1][1] + a[1] * 7) / 8); h.quadraticCurveTo(a[0], a[1], (a[0] * 7 + b[0]) / 8, (a[1] * 7 + b[1]) / 8); } h.fill(); }
      const m = h.getImageData(0, 0, S, S).data, c = colour === undefined ? null : [colour >> 16, (colour >> 8) & 255, colour & 255];
      for (let i = 0; i < d.data.length; i += 4) {
        const k = m[i + 3] / 255 * strength; if (k < 0.02 || d.data[i + 3] < 196) continue; // (never over the eyes)
        const light = (d.data[i] + d.data[i + 1] + d.data[i + 2]) / 3; if (c) { const v = 0.55 + 0.45 * Math.min(1, light / 150); for (let j = 0; j < 3; j++) d.data[i + j] += (c[j] * v - d.data[i + j]) * k; d.data[i + 3] += (255 - d.data[i + 3]) * k; }
        else { const v = 90 + light * 0.3; for (let j = 0; j < 3; j++) d.data[i + j] += (v - d.data[i + j]) * k; d.data[i + 3] = Math.min(d.data[i + 3], 255 - 50 * k); }
      }
    }
    g.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(g.canvas); t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
  })());
  const t = await p.catch(() => { paintings.delete(marks); return null; }); if (t) (face.material as THREE.MeshStandardMaterial).map = t;
}
