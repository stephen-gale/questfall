// Everyone's face (Steve 2026-12-27: "Improve face models. They need a lot more texture and definition"): a finely sculpted,
// painted mask for each race's men and women (public/models/faces/, made by scripts/faces/faces.py), laid over KayKit's
// flat one as a figure loads. It goes on whoever stands on a player's body, hero, boss or townsman, so a race has the one
// face everywhere; change it in scripts/faces/looks.py, never on one figure. The old head keeps its hair and ears, its
// shape and its helms: only its flat face, bead eyes, brows and nose are taken off.
import * as THREE from 'three';
import { asset } from './asset';

interface Mask { points: Float32Array; normals: Float32Array; uv: Float32Array; index: Uint16Array; paint: THREE.Texture; size: number }
/** The faces there are, and how big each race's head is beside a human's (`size`, scripts/faces/looks.py). */
const SIZE: Record<string, number> = { human: 1, dwarf: 1, nightelf: 1, draenei: 1, deathless: 1, bloodelf: 1, highelf: 1, gnome: 1.25, orc: 0.74, troll: 0.76, tauren: 0.93 };
/** Races with heads of their own: theirs is a whole head, in place of the old one's skin, brows, nose, jaw and eyes. */
const OWN = new Set(['orc', 'troll', 'tauren']);
const masks = new Map<string, Promise<Mask | null>>();

function fetchMask(race: string, woman: boolean): Promise<Mask | null> {
  const k = `${race}_${woman ? 'f' : 'm'}`; let p = masks.get(k);
  if (!p) {
    p = Promise.all([fetch(asset(`models/faces/${k}.bin`)).then(r => { if (!r.ok) throw new Error(k); return r.arrayBuffer(); }), new THREE.TextureLoader().loadAsync(asset(`models/faces/${k}.webp`))]).then(([b, paint]) => {
      const [n, m] = new Uint32Array(b, 0, 2), at = 8 + n * 12;
      paint.flipY = false; paint.colorSpace = THREE.SRGBColorSpace; paint.anisotropy = 4;
      return { points: new Float32Array(b, 8, n * 3), normals: new Float32Array(b, at, n * 3), uv: new Float32Array(b, at + n * 12, n * 2), index: new Uint16Array(b, at + n * 20, m), paint, size: SIZE[race] };
    }).catch(() => { masks.delete(k); return null; }); // (offline: the plain face, and asked for again with the next)
    masks.set(k, p);
  }
  return p;
}

/** The middle of the head the mask was cast from (faces.py), and how much of the old skin it covers (rad, round and up). */
const MIDDLE = new THREE.Vector3(0, 0.27, 0.03), COVERS = { round: 1.8, under: -1.15, over: 0.72 };

/** Give a just-loaded figure of this race its face. Call before the model's painted, joined or drawn to its build. */
export async function wearMask(scene: THREE.Object3D, race: string | undefined, woman: boolean) {
  if (!SIZE[race ?? 'human']) return;
  const heads: THREE.SkinnedMesh[] = [];
  scene.traverse(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh && /^(Knight|Rogue|Mage)_Head$/.test(m.name + '') || (m.isSkinnedMesh && /^(Knight|Rogue|Mage)_Head$/.test(m.parent?.name ?? ''))) heads.push(m); });
  if (!heads.length) return;
  const mask = await fetchMask(race ?? 'human', woman);
  if (!mask) return;
  const host = heads.reduce((a, b) => (b.geometry.getAttribute('position').count > a.geometry.getAttribute('position').count ? b : a));
  const bone = host.skeleton.bones.findIndex(b => b.name === 'head'); if (bone < 0) return;
  const toHead = host.skeleton.boneInverses[bone].clone().multiply(host.bindMatrix), back = toHead.clone().invert();
  bareOf(heads, toHead, mask.size, OWN.has(race ?? ''), race === 'tauren' && woman);
  const locks: THREE.SkinnedMesh[] = []; scene.traverse(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh && /^Race_(Beard|Hair|Brow)/.test(m.name)) locks.push(m); });
  strands([...heads, ...locks], toHead, mask.size);
  const g = new THREE.BufferGeometry(), pos = mask.points.slice(), nor = mask.normals.slice(), n = pos.length / 3;
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.BufferAttribute(mask.uv, 2)); g.setIndex(new THREE.BufferAttribute(mask.index, 1));
  g.applyMatrix4(back);
  const si = new Uint16Array(n * 4), sw = new Float32Array(n * 4); for (let i = 0; i < n; i++) { si[i * 4] = bone; sw[i * 4] = 1; }
  g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
  const from = host.material as THREE.MeshStandardMaterial, mat = from.clone(); mat.name = 'face'; mat.userData.face = true; mat.map = mask.paint; mat.emissiveMap = null;
  const face = new THREE.SkinnedMesh(g, mat); face.name = 'Face'; face.bind(host.skeleton, host.bindMatrix); face.userData.size = mask.size;
  host.add(face);
}

/** The old head's flat face taken off: its eyes, brows and nose (loose parts at the front), and the skin the mask covers. */
function bareOf(heads: THREE.Mesh[], toHead: THREE.Matrix4, size: number, own: boolean, fringe: boolean) {
  const v = new THREE.Vector3();
  // Points at one place are one point; the triangles join them into the head's loose parts, across its materials.
  const places = new Map<string, number>(), up: number[] = [], at: Vec[] = [], ids = heads.map(m => {
    const p = m.geometry.getAttribute('position');
    return Array.from({ length: p.count }, (_, i) => {
      v.fromBufferAttribute(p, i).applyMatrix4(toHead).divideScalar(size); const k = `${Math.round(v.x * 800)},${Math.round(v.y * 800)},${Math.round(v.z * 800)}`;
      let q = places.get(k); if (q === undefined) { places.set(k, q = places.size); up.push(q); at.push([v.x, v.y, v.z]); } return q;
    });
  });
  const part = (i: number) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  heads.forEach((m, h) => { const x = m.geometry.getIndex()!; for (let i = 0; i < x.count; i += 3) for (const k of [1, 2]) up[part(ids[h][x.getX(i + k)])] = part(ids[h][x.getX(i)]); });
  const box = new Map<number, THREE.Box3>(); at.forEach((p, i) => { const r = part(i); if (!box.has(r)) box.set(r, new THREE.Box3()); box.get(r)!.expandByPoint(v.fromArray(p)); });
  const c = new THREE.Vector3(), loose = (r: number) => { const b = box.get(r)!; b.getCenter(c); return b.max.x - b.min.x < 0.3 && c.z > 0.18 && Math.abs(c.x) < 0.3 && c.y > 0.1 && c.y < 0.5; };
  const under = (i: number) => { const [x, y, z] = at[i], X = x - MIDDLE.x, Y = y - MIDDLE.y, Z = z - MIDDLE.z, el = Math.atan2(Y, Math.hypot(X, Z)); return Math.abs(Math.atan2(X, Z)) < COVERS.round && el > COVERS.under && el < COVERS.over; };
  heads.forEach((m, h) => {
    const x = m.geometry.getIndex()!, uv = m.geometry.getAttribute('uv'), map = (m.material as THREE.MeshStandardMaterial).map, keep: number[] = [], q = new THREE.Vector2();
    // (skin is the atlas's first square; its place on it as the loader left it, packed or not)
    const skin = (i: number) => { q.set(uv.getX(i), uv.getY(i)); if (map?.matrixAutoUpdate) map.updateMatrix(); if (map) q.applyMatrix3(map.matrix); return q; };
    for (let i = 0; i < x.count; i += 3) {
      const t = [0, 1, 2].map(k => x.getX(i + k)), r = part(ids[h][t[0]]); if (!own && loose(r)) continue;
      let cu = 0, cv = 0; for (const k of t) { const w = skin(k); cu += w.x / 3; cv += w.y / 3; }
      const b = box.get(r)!;
      if (own) {
        // (the head itself and its eyes; and, by their place, its brows, nose, jaw and gums: not the ears, out to the sides, or the neck behind)
        const cell = Math.floor(cv * 4) * 8 + Math.floor(cu * 8); b.getCenter(c);
        if (cell === 24 || cell === 31 || ([0, 27, 28, 29].includes(cell) && b.min.z > -0.13 && Math.abs(c.x) < 0.25 / size && c.y * size < 0.5 && !(cell === 29 && Math.abs(c.x) > 0.15))) continue;
        if (fringe && cell === 1 && b.min.z * size > 0.17 && Math.abs(c.x) * size < 0.24) continue; // (the Tauren women's locks that hung over their eyes)
        keep.push(...t); continue;
      }
      if (cu < 0.125 && cv < 0.25 && b.max.x - b.min.x > 0.4 && t.every(k => under(ids[h][k]))) continue;
      keep.push(...t);
    }
    const g = m.geometry.clone(); g.setIndex(keep); m.geometry = g;
  });
}
type Vec = [number, number, number];

/** Where each point of the head is, in a human head's measurements, for the hair to be painted by (`HAIR`). */
function strands(heads: THREE.Mesh[], toHead: THREE.Matrix4, size: number) {
  const v = new THREE.Vector3();
  for (const m of heads) {
    const p = m.geometry.getAttribute('position'), out = new Float32Array(p.count * 3);
    for (let i = 0; i < p.count; i++) v.fromBufferAttribute(p, i).applyMatrix4(toHead).divideScalar(size).toArray(out, i * 3);
    m.geometry.setAttribute('headP', new THREE.BufferAttribute(out, 3)); m.material = (m.material as THREE.Material).clone(); m.material.userData.hair = true; // (its own: the body's is painted from the same atlas)
  }
}
/** Hair painted in locks: they run out from the crown and fall, each its own shade, with a band of light round them. Only on the hair's
 *  own square of the atlas. (Put into a figure's painted material: paint.ts.) */
export const HAIR = {
  vertexHead: 'attribute vec3 headP;\nvarying vec3 vHeadP;', vertex: 'vHeadP = headP;', head: 'varying vec3 vHeadP;',
  body: `
  vec2 cell = floor(vMapUv * vec2(8.0, 4.0));
  if (cell == vec2(1.0, 0.0) || (cell.y == 3.0 && cell.x < 2.0)) {
    float up = vHeadP.y - 0.3, round = atan(vHeadP.x, vHeadP.z + 0.06), wob = texture2D(tPaintB, vHeadP.xy * 1.3 + vHeadP.z).g - 0.5, at = round + wob * 0.12;
    float lock = texture2D(tPaintB, vec2(at * 0.62, up * 0.13)).a - 0.44, fine = texture2D(tPaintB, vec2(at * 1.9, up * 0.3 + 0.4)).a - 0.44;
    float band = smoothstep(0.12, 0.0, abs(up - 0.31 - wob * 0.1 - lock * 0.16));
    diffuseColor.rgb *= max(0.25, 0.98 + lock * 0.8 + fine * 0.5) * (1.0 + band * (0.5 + fine * 1.0)); diffuseColor.rgb += band * 0.02;
  }`,
};
/** What glows in a painted face (the elves' eyes): told by the painting's alpha. */
export const EYESHINE = 'totalEmissiveRadiance += diffuseColor.rgb * (1.0 - eyeshine) * 1.6;';
