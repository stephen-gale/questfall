// Everyone's face (Steve 2026-12-27: "Improve face models. They need a lot more texture and definition"): a finely sculpted,
// painted mask for each race's men and women (public/models/faces/, made by scripts/faces/faces.py), laid over KayKit's
// flat one as a figure loads. It goes on whoever stands on a player's body, hero, boss or townsman, so a race has the one
// face everywhere; change it in scripts/faces/looks.py, never on one figure. The old head keeps its hair and ears, its
// shape and its helms: only its flat face, bead eyes, brows and nose are taken off.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { asset } from './asset';
import { between, plain } from './bodies';

interface Mask { rows: number; cols: number; points: Float32Array; normals: Float32Array; old: Set<number>; paint: THREE.Texture }
/** The faces there are: how big each race's head is beside a human's (`size`, scripts/faces/looks.py), its skin's middle shade on its
 *  own atlas (what a boss's own complexion is told by), and whether its eyes shine. */
const RACES: Record<string, { size: number; skin: string; shine?: boolean }> = {
  human: { size: 1, skin: '#f6c19d' }, dwarf: { size: 1, skin: '#daa587' }, nightelf: { size: 1, skin: '#a58ad3', shine: true }, draenei: { size: 1, skin: '#8d9edf', shine: true }, deathless: { size: 1, skin: '#b2b1bd', shine: true },
  bloodelf: { size: 1, skin: '#ebbea2', shine: true }, highelf: { size: 1, skin: '#e6bea6', shine: true }, gnome: { size: 1.25, skin: '#e6bdab' }, orc: { size: 0.74, skin: '#688b3a' }, troll: { size: 0.76, skin: '#66a4c3' }, tauren: { size: 0.93, skin: '#50331f' },
};
const masks = new Map<string, Promise<Mask | null>>(), ready = new Map<string, Mask>(), paints = new Map<string, THREE.Texture>();
/** A face's points, once it's in (for what grows on it: beards.ts). */
export const maskOn = (of: string) => ready.get(of);
/** The old points are looked up by the cube each is in (this many to a unit), near enough for a packed model's. */
const FINE = 250, cube = (x: number, y: number, z: number) => ((x + 512) << 20) + ((y + 512) << 10) + z + 512;

function fetchMask(race: string, woman: boolean, feature?: string): Promise<Mask | null> {
  const k = `${race}_${woman ? 'f' : 'm'}${feature ? `-${feature}` : ''}`; let p = masks.get(k);
  if (!p) {
    p = Promise.all([fetch(asset(`models/faces/${k}.bin`)).then(r => { if (!r.ok) throw new Error(k); return r.arrayBuffer(); }), new THREE.TextureLoader().loadAsync(asset(`models/faces/${k}.webp`))]).then(([b, paint]) => {
      const [rows, cols, spots] = new Uint32Array(b, 0, 3), n = rows * cols, at = new Int16Array(b, 12, (n + spots) * 3), old = new Set<number>();
      for (let i = n; i < n + spots; i++) {
        const [x, y, z] = [0, 1, 2].map(q => (at[i * 3 + q] / 16384) * FINE);
        for (const X of [Math.floor(x - 0.5), Math.floor(x + 0.5)]) for (const Y of [Math.floor(y - 0.5), Math.floor(y + 0.5)]) for (const Z of [Math.floor(z - 0.5), Math.floor(z + 0.5)]) old.add(cube(X, Y, Z));
      }
      paint.flipY = false; paint.colorSpace = THREE.SRGBColorSpace; paint.anisotropy = 4; paints.set(k, paint);
      return { rows, cols, old, paint, points: Float32Array.from(at.subarray(0, n * 3), v => v / 16384), normals: Float32Array.from(new Int8Array(b, 12 + (n + spots) * 6, n * 3), v => v / 127) };
    }).catch(() => { masks.delete(k); return null; }); // (offline: the plain face, and asked for again with the next)
    masks.set(k, p); void p.then(m => { if (m) ready.set(k, m); });
  }
  return p;
}

/** Mobs and bosses whose eyes burn in WoW's picture of them where their race's don't: the Dark Irons' and Blackrock's red. */
export const BURNING: Record<string, number> = {
  ...Object.fromEntries('deepfury galgann grebmar stilgiss fineous angerforge argelmach hurley doomrel gorosh goraluk rend zigris targorr ironguard firebinder gundwarf darkironambassador thaurisson'.split(' ').map(k => [k, 0xff3010])),
  krick: 0x50e8ff, servantdrakuru: 0x90ff30, irondwarf: 0x60e0ff, ironrunner: 0x60e0ff,
};
/** The Undead whose jaws, straps and sores are their own in WoW's pictures of them, and townsfolk of each kind a common one (FEATURES, scripts/faces/looks.py). */
export const FEATURED: Record<string, string> = {
  moroess: 'bonejawed', nathanos: 'rotkissed', putricide: 'jawsome', technician: 'jawsome', fairbanks: 'bonejawed', scourgedfootman: 'rottingdrooler', plaguebrewer: 'putrid',
  folk_bethor_deathless: 'cheeky', folk_faranell_deathless: 'rottingdrooler', folk_man_deathless: 'rotting', folk_elder_deathless: 'toothy', folk_flyer_deathless: 'toothy', folk_lady_deathless: 'stitched', folk_goodwife_deathless: 'cheeky',
};
/** And whose tongue hangs out, its colour. */
export const TONGUES: Record<string, number> = { folk_faranell_deathless: 0x1c5a40 };
/** Rares in a Dark Iron's armour who aren't one of them: their eyes don't burn (models.ts, by their coats). */
export const COOL_EYED = new Set('tamrastormpike bolgaff dugganwildhammer captaingerogghammertoe diggerflameforge hegginstonewhisker malginbarleybrew'.split(' ').map(n => `r-${n}`));
/** Give a just-loaded figure of this race its face. Call before the model's painted, joined or drawn to its build. `far`: a townsman,
 *  a mob or a boss, never seen as close as a hero is on the character screen, so a quarter of the triangles do; `eyes`: what they burn with (BURNING). */
export async function wearMask(scene: THREE.Object3D, race = 'human', woman = false, far = false, eyes?: number, feature?: string) {
  const kind = RACES[race]; if (!kind) return;
  const skins: THREE.SkinnedMesh[] = [];
  scene.traverse(o => { if ((o as THREE.SkinnedMesh).isSkinnedMesh) skins.push(o as THREE.SkinnedMesh); });
  // (a hero's or townsman's head is a mesh of its own, and his hood another; a boss is all one)
  const own = skins.filter(m => named(m) || named(m.parent)), heads = own.length ? own : skins, [mask] = heads.length ? await Promise.all([fetchMask(race, woman, feature), own.length && !far ? hairReady() : null]) : [null];
  if (!mask) return;
  if (!woman && LOWER[race]) for (const m of own.length ? skins.filter(m => LOWER[race]![0].test(m.name)) : skins) lower(m, LOWER[race]![1], LOWER[race]![2], kind.size, !own.length);
  if (race === 'gnome') for (const m of skins) if (/^Race_Ear/.test(m.name)) roundEar(m, kind.size, woman ? 0.065 : 0);
  if (race === 'gnome' && woman) for (const m of skins) if (/^Race_Hair/.test(m.name)) clearOfEars(m, kind.size);
  if (ELF_EAR[race]) for (const m of skins) if (/^Race_Ear/.test(m.name)) elfEar(m, ELF_EAR[race]!);
  if (ELF_EAR[race]) for (const m of heads) oneEar(m);
  if (race === 'dwarf' && !woman) for (const m of own.length ? skins.filter(m => /^Race_Beard/.test(m.name)) : skins) whiskers(m, mask, !!own.length);
  // (a Draenei man's plates are his own skin, as WoW's, where the model's were bone)
  if (race === 'draenei') for (const m of skins) if (/^Race_Crest/.test(m.name)) { const g = m.geometry = m.geometry.clone(), at = g.getAttribute('uv'), uv = new Float32Array(at.count * 2); for (let i = 0; i < at.count; i++) { uv[i * 2] = ((at.getX(i) * 8) % 1) / 8; uv[i * 2 + 1] = 0.02 + ((at.getY(i) * 4) % 1) * 0.12; } g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); }
  if (race === 'draenei' && !woman) for (const m of skins) if (/^Race_Beard/.test(m.name)) m.geometry = tendrils(m);
  if (race === 'nightelf' && own.length) for (const m of heads.filter(m => !/Hooded/.test(m.name + m.parent?.name)).slice(0, 1)) skins.push(...[1, -1].map(side => { const b = new THREE.SkinnedMesh(longBrow(m, mask, side, woman, false), m.material); b.name = `Race_Brow_${side > 0 ? 'L' : 'R'}`; b.bind(m.skeleton, m.bindMatrix); (named(m.parent) ? m.parent!.parent : m.parent)!.add(b); return b; }));
  if (race === 'bloodelf' || race === 'highelf') for (const m of skins) if (/^Race_Brow/.test(m.name)) m.geometry = longBrow(m, mask, /_L/.test(m.name) ? 1 : -1, woman, true);
  for (const m of heads) mend(m, race, kind.size, !own.length);
  if (race === 'tauren' && !woman) for (const m of heads) noseRing(m, mask, kind.size, !!own.length);
  if (race === 'troll') for (const m of heads) drawnUp(m, kind.size);
  if (own.length && !far) strands([...own.filter(m => !/Hooded/.test(m.name + m.parent?.name)), ...skins.filter(m => /^Race_(Beard|Hair|Brow)/.test(m.name))], kind.size);
  // A face for each head (the bare one and the hooded one), whatever materials it's in.
  for (const host of new Set(heads.map(m => (named(m.parent) ? m.parent! : own.length ? m : scene)))) {
    const parts = heads.filter(m => m === host || m.parent === host || !own.length), off = parts.map(m => bareOf(m, mask.old));
    if (off.reduce((n, o) => n + o.gone, 0) < 60) continue; // (a shut helm, or a head of its own)
    const shines = (i: number) => /_glow/.test((parts[i].material as THREE.Material).name), order = parts.map((_, i) => i).sort((a, b) => +shines(a) - +shines(b) || off[b].gone - off[a].gone), on = parts[order[0]], face = maskOf(mask, on, far, !!feature), mat = face.material as THREE.Material;
    mat.userData.face = { of: `${race}_${woman ? 'f' : 'm'}${feature ? `-${feature}` : ''}`, shine: !!kind.shine, skin: kind.skin, at: off[order[0]].at };
    const lit = parts.findIndex((_, i) => off[i].gone > 0 && shines(i));
    if (!own.length && lit >= 0) { mat.userData.face.shine = true; mat.userData.face.eyes = glowOf(parts[lit].material as THREE.MeshStandardMaterial, off[lit].at); }
    if (eyes !== undefined) { mat.userData.face.shine = true; mat.userData.face.eyes = new THREE.Color().setHex(eyes).toArray(); }
    if (!own.length) complexion(mat, (on.material as THREE.MeshStandardMaterial).map);
    (own.length ? on : on.parent!).add(face);
  }
}

/** The mask as a mesh on this one's bones. Where it drops from one row to the next (under the nose), both are kept however few it has: without, an Orc's nostrils were smeared to his lip. */
function maskOf(mask: Mask, on: THREE.SkinnedMesh, far: boolean, whole = false): THREE.SkinnedMesh {
  const { rows, cols } = mask, step = far ? 2 : 1, some = (n: number) => { const o: number[] = []; for (let i = 0; i < n - 1; i += step) o.push(i); o.push(n - 1); return o; };
  const high = (r: number) => mask.points[(r * cols + (cols >> 1)) * 3 + 1], falls = Array.from({ length: rows - 1 }, (_, r) => r).filter(r => high(r) - high(r + 1) > 0.035),
    R = [...new Set([...(whole ? Array.from({ length: rows }, (_, r) => r) : some(rows)), ...falls.flatMap(r => [r, r + 1])])].sort((a, b) => a - b), C = some(cols), w = C.length, n = R.length * w, pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), index: number[] = [];
  R.forEach((r, y) => C.forEach((c, x) => { const i = y * w + x, q = (r * cols + c) * 3; for (let k = 0; k < 3; k++) { pos[i * 3 + k] = mask.points[q + k]; nor[i * 3 + k] = mask.normals[q + k]; } uv[i * 2] = c / (cols - 1); uv[i * 2 + 1] = r / (rows - 1); }));
  const long = (a: number, b: number) => Math.hypot(pos[a * 3] - pos[b * 3], pos[a * 3 + 1] - pos[b * 3 + 1], pos[a * 3 + 2] - pos[b * 3 + 2]);
  for (let y = 0; y < R.length - 1; y++) for (let x = 0; x < w - 1; x++) { const a = y * w + x, b = a + 1, c = a + w, d = c + 1; if (long(b, c) < long(a, d)) index.push(a, c, b, b, c, d); else index.push(a, c, d, a, d, b); }
  const g = new THREE.BufferGeometry(), bone = headOf(on);
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(index);
  g.applyMatrix4(toHead(on).invert());
  const si = new Uint16Array(n * 4), sw = new Float32Array(n * 4); for (let i = 0; i < n; i++) { si[i * 4] = bone; sw[i * 4] = 1; }
  g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
  const mat = (on.material as THREE.MeshStandardMaterial).clone(); mat.name = 'face'; mat.map = mask.paint; mat.emissiveMap = null; mat.userData = {};
  const face = new THREE.SkinnedMesh(g, mat); face.name = 'Face'; face.userData.on = on.material; face.userData.put = toHead(on).invert().toArray(); face.bind(on.skeleton, on.bindMatrix); return face;
}
/** A face that's been put on changed for another of its people's: one of the Undead's Features (bare jaws, straps, sores). */
export async function refaced(face: THREE.SkinnedMesh, race: string, woman: boolean, feature: string) {
  const mask = await fetchMask(race, woman, feature); if (!mask) return;
  const was = face.geometry, g = cut.get(was) ?? new Map<string, THREE.BufferGeometry>(); cut.set(was, g);
  if (!g.has(feature)) {
    const made = maskOf(mask, face, false).geometry;
    // (its paint goes by where it is on the figure: worked out from the old one's, which stands in the same place)
    const p = was.getAttribute('position'), a = was.getAttribute('paintP'), y = was.getAttribute('paintY'), n = p.count, w = new THREE.Vector3(), q = new THREE.Vector3(), of = (at: THREE.BufferAttribute | THREE.InterleavedBufferAttribute, i: number[]) => new THREE.Matrix4().set(...([0, 1, 2].flatMap(k => i.map(j => at.getComponent(j, k))).concat(1, 1, 1, 1) as Parameters<THREE.Matrix4['set']>));
    if (a && y) {
      const far = (score: (v: THREE.Vector3) => number) => { let b = 0, s = -Infinity; for (let i = 0; i < n; i++) { const k = score(w.fromBufferAttribute(p, i)); if (k > s) { s = k; b = i; } } return b; }, i0 = far(v => v.x), i1 = far(v => -v.x), i2 = far(v => v.y), i3 = far(v => v.z - Math.abs(v.y) * 0.1), i = [i0, i1, i2, i3], by = of(a, i).multiply(of(p, i).invert());
      const np = made.getAttribute('position'), P = new Float32Array(np.count * 3), Y = new Float32Array(np.count); for (let k = 0; k < np.count; k++) { q.fromBufferAttribute(np, k).applyMatrix4(by).toArray(P, k * 3); Y[k] = P[k * 3 + 1]; }
      made.setAttribute('paintP', new THREE.BufferAttribute(P, 3)); made.setAttribute('paintY', new THREE.BufferAttribute(Y, 1));
    }
    g.set(feature, made);
  }
  face.geometry = g.get(feature)!; const mat = face.material as THREE.MeshStandardMaterial; mat.map = mask.paint; mat.userData.face = { ...mat.userData.face, of: `${race}_${woman ? 'f' : 'm'}-${feature}` };
}
const cut = new WeakMap<THREE.BufferGeometry, Map<string, THREE.BufferGeometry>>();
export const headOf = (m: THREE.SkinnedMesh) => m.skeleton.bones.findIndex(b => b.name === 'head');
/** Moustaches (and the dwarves' beards under them) were hung for the old, longer noses: how far down and back they go to sit under these, in a human head's measure. */
const LOWER: Partial<Record<string, [RegExp, number, number]>> = { gnome: [/^Race_Hair/, 0.027, 0.045], dwarf: [/^Race_Beard/, 0.013, 0.03] };
function lower(m: THREE.SkinnedMesh, down: number, back: number, size: number, find: boolean) {
  if (headOf(m) < 0) return;
  const by = toHead(m), home = by.clone().invert(), p = m.geometry.getAttribute('position'), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size));
  let move = at.map((_, i) => i);
  if (find) { // (a mob is all one mesh: his moustache is its two loose parts that start under the nose and run out to the cheeks)
    move = []; const box = new THREE.Box3();
    for (const l of partsOf(at, m.geometry.getIndex()!)) {
      box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]);
      const { min, max } = box, wide = Math.max(max.x, -min.x), over = Math.min(max.x, -min.x);
      if (min.z > 0.35 && max.y > 0.25 && max.y < 0.34 && wide > 0.23 && wide < 0.38 && over > -0.02 && over < 0.03) move.push(...l);
    }
  }
  if (!move.length) return;
  const moved = new Float32Array(p.count * 3), g = m.geometry = m.geometry.clone(); for (let i = 0; i < p.count; i++) moved.set([p.getX(i), p.getY(i), p.getZ(i)], i * 3);
  for (const i of move) { const v = at[i]; v.y -= down; v.z -= back; v.multiplyScalar(size).applyMatrix4(home).toArray(moved, i * 3); }
  g.setAttribute('position', new THREE.BufferAttribute(moved, 3));
}
/** A shape of a head's own put on its bones: its points in a human head's measure. */
export function onHead(m: THREE.SkinnedMesh, size: number, pos: number[], uv: number[], index: number[]): THREE.BufferGeometry {
  const g = new THREE.BufferGeometry(), n = pos.length / 3, bone = headOf(m), si = new Uint16Array(n * 4), sw = new Float32Array(n * 4);
  for (let i = 0; i < n; i++) { si[i * 4] = bone; sw[i * 4] = 1; }
  g.setAttribute('position', new THREE.BufferAttribute(Float32Array.from(pos, v => v * size), 3)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(uv), 2)); g.setIndex(index); g.computeVertexNormals();
  g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
  return g.applyMatrix4(toHead(m).invert());
}
/** The heads built whole: a tusk or horn that came out twisted (its fellow the other side is sound) is that one's mirror image, and a
 *  Tauren's ears are broad leaves, open to the front, where the model's were sticks. */
function mend(m: THREE.SkinnedMesh, race: string, size: number, mob: boolean) {
  if (headOf(m) < 0 || !(mob ? /^(orc|troll)$/ : /^(orc|troll|tauren)$/).test(race) || !m.geometry.getIndex()) return;
  const g = m.geometry, p = g.getAttribute('position'), uv = g.getAttribute('uv'), x = g.getIndex()!, by = toHead(m), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size));
  const cell = (i: number) => Math.floor(uv.getY(i) * 4) * 8 + Math.floor(uv.getX(i) * 8), off = new Set<number>(), add: THREE.BufferGeometry[] = [], q = new THREE.Vector3(), r = new THREE.Vector3();
  const parts = [...partsOf(at, x)].map(l => { const box = new THREE.Box3(); for (const i of l) box.expandByPoint(at[i]); return { l, box, of: cell(l[0]), mid: box.getCenter(new THREE.Vector3()), tris: [] as number[], fill: 0 }; }), whose = new Map<number, typeof parts[number]>();
  for (const t of parts) for (const i of t.l) whose.set(i, t);
  for (let i = 0; i < x.count; i += 3) whose.get(x.getX(i))!.tris.push(x.getX(i), x.getX(i + 1), x.getX(i + 2));
  const horns = parts.filter(t => (mob ? t.box.min.z > 0.2 && Math.abs(t.mid.x) > 0.1 && Math.abs(t.mid.x) < 0.45 && t.mid.y > 0 && t.mid.y < 0.5 && t.box.max.y - t.box.min.y > Math.max(0.12, (t.box.max.x - t.box.min.x) * 1.2) : t.of === 30) && t.tris.length > 60); // (a mob is all one mesh in colours of his own: his tusks are told by where they are)
  for (const t of horns) { let v = 0, a = 0; for (let i = 0; i < t.tris.length; i += 3) { const [A, B, C] = [0, 1, 2].map(k => at[t.tris[i + k]]); v += A.dot(q.crossVectors(B, C)) / 6; a += q.copy(B).sub(A).cross(r.copy(C).sub(A)).length() / 2; } t.fill = Math.abs(v) / a ** 1.5; }
  for (const t of horns) {
    const other = horns.find(o => o !== t && Math.abs(o.mid.x + t.mid.x) < 0.06 && Math.abs(o.mid.y - t.mid.y) < 0.06 && Math.abs(o.mid.z - t.mid.z) < 0.06);
    if (!other || other.fill < t.fill * 1.03) continue;
    for (const i of t.l) off.add(i);
    const pos: number[] = [], on: number[] = [], index = other.tris.map((_, i) => (i % 3 === 0 ? i : i % 3 === 1 ? i + 1 : i - 1)); for (const i of other.tris) { pos.push(-at[i].x, at[i].y, at[i].z); on.push(uv.getX(i), uv.getY(i)); }
    const made = onHead(m, size, pos, on, index), n = g.getAttribute('normal'), back = by.clone().invert(), turned = new Float32Array(pos.length);   // (lit as its fellow is)
    other.tris.forEach((i, k) => { q.fromBufferAttribute(n, i).transformDirection(by); q.x = -q.x; q.transformDirection(back).toArray(turned, k * 3); }); made.setAttribute('normal', new THREE.BufferAttribute(turned, 3)); add.push(made);
  }
  if (race === 'tauren') for (const t of parts) {
    if (t.of !== 27 || t.tris.length > 120 || Math.abs(t.mid.x) < 0.3 || t.mid.y < 0.1 || t.mid.y > 0.4) continue;
    for (const i of t.l) off.add(i);
    const side = Math.sign(t.mid.x), pos: number[] = [], on: number[] = [], index: number[] = [], N = 10, S = 10;
    for (let i = 0; i <= N; i++) for (let k = 0; k <= S; k++) {
      const f = i / N, a = (k / S) * Math.PI * 2, wide = 0.1 * Math.sin(Math.PI * Math.min(1, 0.12 + f * 0.88) ** 0.8) + 0.004, c = Math.cos(a), s = Math.sin(a), front = s > 0;
      pos.push(side * (0.25 + 0.4 * f), 0.3 - 0.05 * f - 0.1 * f * f + c * wide, 0.4 - 0.02 * f + s * (front ? 0.02 : 0.035) - (front ? s * 0.045 * Math.sin(Math.PI * f) : 0)); on.push(0.44, front ? 0.8 : 0.95);
    }
    for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const a = i * (S + 1) + k, b = a + 1, c = a + S + 1, d = c + 1; if (side > 0) index.push(a, b, c, b, d, c); else index.push(a, c, b, b, c, d); }
    add.push(onHead(m, size, pos, on, index));
  }
  if (!off.size) return;
  const keep: number[] = []; for (let i = 0; i < x.count; i += 3) if (!off.has(x.getX(i))) keep.push(x.getX(i), x.getX(i + 1), x.getX(i + 2));
  const rest = g.clone(); rest.setIndex(keep); const base = plain(rest, new THREE.Matrix4()), all = [base, ...add.map(a => plain(a, new THREE.Matrix4()))];
  for (const name of Object.keys(base.attributes)) if (all.some(a => !a.getAttribute(name))) for (const a of all) a.deleteAttribute(name);
  const whole = mergeGeometries(all); if (whole) m.geometry = whole;
}
/** How much broader a Troll's face is than it was modelled (`broad`, scripts/faces/looks.py). */
const BROAD = 1.3;
/** A Troll's tusks and teeth, moved up with his mouth: his face is drawn up under his eyes (`short`, scripts/faces/looks.py), where the model's muzzle was a
 *  third again as long (Steve 2026-12-28: "Troll faces seem too long"). */
function drawnUp(m: THREE.SkinnedMesh, size: number) {
  if (headOf(m) < 0) return;
  const g = m.geometry, p = g.getAttribute('position'), by = toHead(m), home = by.clone().invert(), at = Array.from({ length: p.count }, (_, i) => { const v = new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size); v.y += 0.05 / size; return v; }), box = new THREE.Box3(), move: number[] = [];
  for (const l of partsOf(at, g.getIndex()!)) { box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]); if (box.min.x > -0.36 && box.max.x < 0.36 && box.min.z > 0.29 && box.max.z < 0.7 && box.min.y > 0.02 && box.max.y < 0.56 && box.min.y < 0.2) move.push(...l); }
  if (!move.length) return;
  const moved = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) moved.set([p.getX(i), p.getY(i), p.getZ(i)], i * 3);
  for (const i of move) { const v = at[i]; if (v.y < 0.52) v.y = 0.52 - (0.52 - v.y) * 0.74; v.x *= BROAD; v.y -= 0.05 / size; v.multiplyScalar(size).applyMatrix4(home).toArray(moved, i * 3); }
  m.geometry = g.clone(); m.geometry.setAttribute('position', new THREE.BufferAttribute(moved, 3));
}
/** A tube along a curve, for `onHead`: how thick it is at `t`, and where on the atlas it's coloured from. */
function tube(line: THREE.Curve<THREE.Vector3>, wide: (t: number) => number, on: (t: number, k: number) => [number, number], to: { pos: number[]; uv: number[]; index: number[] }, N = 16, S = 10, from = 0, till = 1, square?: THREE.Vector3 /* (to a ring's own plane) */) {
  const first = to.pos.length / 3, side = new THREE.Vector3(), up = new THREE.Vector3();
  for (let i = 0; i <= N; i++) {
    const t = from + (till - from) * (i / N), p = line.getPoint(t), way = line.getTangent(t); if (square) side.copy(square); else side.set(1, 0, 0).addScaledVector(way, -way.x).normalize(); if (side.lengthSq() < 0.5) side.set(0, 0, 1); up.crossVectors(way, side);
    for (let k = 0; k <= S; k++) { const a = (k / S) * Math.PI * 2, w = wide(i / N); to.pos.push(p.x + (side.x * Math.cos(a) + up.x * Math.sin(a)) * w, p.y + (side.y * Math.cos(a) + up.y * Math.sin(a)) * w, p.z + (side.z * Math.cos(a) + up.z * Math.sin(a)) * w); to.uv.push(...on(i / N, k / S)); }
  }
  for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const a = first + i * (S + 1) + k, b = a + 1, c = a + S + 1, d = c + 1; to.index.push(a, b, c, b, d, c); }
}
const GOLD = (_: number, k: number): [number, number] => [0.3125, 0.86 + 0.1 * Math.abs(1 - 2 * k)];
/** A Draenei man's tendrils grow out of his jaw, from inside its edge to a gold band close under it, as WoW's, and in his skin's own colour, where the model's were stuck on it by round ends
 *  (Steve 2026-12-28). The jaw swells to meet them (`roots`, scripts/faces/faces.py). */
function tendrils(m: THREE.SkinnedMesh): THREE.BufferGeometry {
  if (headOf(m) < 0) return m.geometry;
  const to = { pos: [] as number[], uv: [] as number[], index: [] as number[] };
  const ways: [number[][], number, number[]][] = [
    [[[0.08, 0.095, 0.22], [0.088, 0.035, 0.26], [0.1, -0.02, 0.31], [0.115, -0.1, 0.385], [0.125, -0.23, 0.46], [0.11, -0.37, 0.455], [0.085, -0.47, 0.47]], 0.053, [0.26]],
    [[[0.17, 0.145, 0.1], [0.193, 0.088, 0.145], [0.216, 0.03, 0.205], [0.25, -0.06, 0.295], [0.28, -0.19, 0.38], [0.255, -0.33, 0.4], [0.2, -0.45, 0.43]], 0.06, [0.34, 0.62]]];
  for (const [way, w, bands] of ways) for (const s of [1, -1]) {
    const line = new THREE.CatmullRomCurve3(way.map(([x, y, z]) => new THREE.Vector3(s * x, y, z))), wide = (t: number) => w * (1.25 - 0.5 * t) * Math.sqrt(Math.max(0, 1 - t ** 5)) * (1 + 0.035 * Math.sin(t * 46));
    tube(line, wide, (t, k) => [0.03 + 0.06 * Math.abs(1 - 2 * k), 0.03 + 0.1 * t], to, 26);
    for (const b of bands) tube(line, t => wide(b - 0.05 + 0.1 * t) * (1.03 + 0.17 * Math.sin(Math.PI * t) ** 0.4), GOLD, to, 6, 12, b - 0.05, b + 0.05);
  }
  return onHead(m, 1, to.pos, to.uv, to.index);
}
/** A Tauren man's ring goes through his nose, from one nostril to the other, where the model's hung in the air before his chin (Steve 2026-12-28).
 *  A mob's or a boss's, part of his one mesh, keeps its own metal. */
function noseRing(m: THREE.SkinnedMesh, mask: Mask, size: number, own: boolean) {
  if (headOf(m) < 0) return;
  const g = m.geometry, p = g.getAttribute('position'), x = g.getIndex()!, by = toHead(m), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size)), box = new THREE.Box3();
  const ring = [...partsOf(at, x)].find(l => { box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]); const { min, max } = box; return min.x > -0.2 && max.x < 0.2 && min.x < -0.09 && max.x > 0.09 && min.z > 0.6 && max.z < 0.85 && min.y > -0.2 && max.y < 0.14 && max.y - min.y > 0.2; });
  if (!ring) return;
  // (how far out the nose stands between the nostrils)
  const y0 = 0.162; let z0 = 0; for (let i = 0; i < mask.points.length; i += 3) if (Math.abs(mask.points[i] / size) < 0.05 && Math.abs(mask.points[i + 1] / size - y0) < 0.03) z0 = Math.max(z0, mask.points[i + 2] / size);
  const off = new Set(ring), keep: number[] = []; for (let i = 0; i < x.count; i += 3) if (!off.has(x.getX(i))) keep.push(x.getX(i), x.getX(i + 1), x.getX(i + 2));
  const to = { pos: [] as number[], uv: [] as number[], index: [] as number[] }, R = 0.118, line = new THREE.CatmullRomCurve3(Array.from({ length: 24 }, (_, i) => { const a = (0.75 + (i / 23) * 1.5) * Math.PI, y = -0.062 + R * Math.sin(a); return new THREE.Vector3(R * Math.cos(a), y0 + y * 0.94, z0 - 0.035 - y * 0.34); }));
  const uv = g.getAttribute('uv'), had = ring.filter(i => Math.abs(uv.getX(i) - uv.getX(ring[0])) < 0.03 && Math.abs(uv.getY(i) - uv.getY(ring[0])) < 0.2).sort((a, b) => uv.getY(a) - uv.getY(b)), gold: typeof GOLD = own ? GOLD : (_, k) => { const i = had[Math.round(Math.abs(1 - 2 * k) * (had.length - 1))]; return [uv.getX(i), uv.getY(i)]; };
  tube(line, () => 0.02, gold, to, 36, 10, 0, 1, new THREE.Vector3(0, 0.34, 0.94)); // (a round ring, its top inside the nose, leaning out a little at the bottom)
  const rest = g.clone(); rest.setIndex(keep); join(m, rest, onHead(m, size, to.pos, to.uv, to.index), ring[0]);
}
/** A Gnome's ears are WoW's: big, round and cupped, pink within, where the model's were an elf's points. */
function roundEar(m: THREE.SkinnedMesh, size: number, clear: number /* (out past a woman's hair) */) {
  if (headOf(m) < 0) return;
  const side = /_L/.test(m.name) ? 1 : -1, pos: number[] = [], uv: number[] = [], index: number[] = [], S = 20;
  // Rings from the middle of the cup out over its rolled rim and round to the back: how far out, how far forward, how light.
  const rings = [[0, -0.02, 0.965], [0.3, -0.025, 0.955], [0.55, -0.012, 0.935], [0.72, 0.008, 0.9], [0.84, 0.034, 0.87], [0.95, 0.036, 0.85], [1, 0.012, 0.86], [0.93, -0.022, 0.88], [0.6, -0.052, 0.9], [0, -0.06, 0.93]];
  for (const [r, z, v] of rings) for (let k = 0; k <= S; k++) {
    const t = (k / S) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), out = 0.13 + 0.155 * r * c * (1 + 0.16 * s), up = 0.035 + 0.185 * r * s + 0.04 * r * c;
    pos.push(side * (0.335 + clear + out * 0.86 + z * 0.5), 0.31 + up, 0.03 - out * 0.45 + z * 0.9); uv.push(0.44, v);
  }
  for (let r = 0; r < rings.length - 1; r++) for (let k = 0; k < S; k++) { const a = r * (S + 1) + k, b = a + 1, c = a + S + 1, d = c + 1; if (side > 0) index.push(a, c, b, b, c, d); else index.push(a, b, c, b, d, c); }
  m.geometry = onHead(m, size, pos, uv, index);
}
/** A Gnome woman's pigtails hang behind her ears, where they came down through them (Steve 2026-12-28). */
function clearOfEars(m: THREE.SkinnedMesh, size: number) {
  if (headOf(m) < 0) return;
  const g = m.geometry = m.geometry.clone(), p = g.getAttribute('position'), by = toHead(m), home = by.clone().invert(), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size)), moved = new Float32Array(p.count * 3);
  for (const l of partsOf(at, g.getIndex()!)) { const top = Math.max(...l.map(i => at[i].y)), foot = Math.min(...l.map(i => at[i].y)); if (top - foot > 0.3) for (const i of l) { const f = Math.min(1, (top - at[i].y) / 0.34); at[i].z -= 0.3 * f * f * (3 - 2 * f); } } // (the tails; the knots and rings they hang from stay)
  at.forEach((v, i) => v.multiplyScalar(size).applyMatrix4(home).toArray(moved, i * 3));
  g.setAttribute('position', new THREE.BufferAttribute(moved, 3));
}
/** How a long ear runs, in a human head's measure: a point on its way, its tip, and half its width. */
const ELF_EAR: Partial<Record<string, [THREE.Vector3Tuple, THREE.Vector3Tuple, number]>> = { nightelf: [[0.56, 0.45, -0.12], [0.92, 0.79, -0.4], 0.1], bloodelf: [[0.46, 0.5, -0.08], [0.69, 1.02, -0.3], 0.088], highelf: [[0.46, 0.5, -0.08], [0.69, 1.02, -0.3], 0.088], draenei: [[0.5, 0.36, -0.09], [0.69, 0.53, -0.28], 0.09] };
/** A long ear that grows from where an ear is, lobe and all, cupped and thick at the root, where the model's was a flat blade that stopped
 *  short of the head (Steve 2026-12-28: "2 sets of ears"). */
function elfEar(m: THREE.SkinnedMesh, [way, tip, half]: [THREE.Vector3Tuple, THREE.Vector3Tuple, number]) {
  if (headOf(m) < 0) return;
  const side = /_L/.test(m.name) ? 1 : -1, pos: number[] = [], uv: number[] = [], index: number[] = [], N = 18, S = 14;
  const line = new THREE.CatmullRomCurve3([[0.27, 0.262, 0.015], [0.365, 0.3, -0.01], way, tip].map(p => new THREE.Vector3(...(p as THREE.Vector3Tuple)))), out = new THREE.Vector3(), up = new THREE.Vector3(), q = new THREE.Vector3();
  for (let i = 0; i <= N; i++) {
    const t = i / N, p = line.getPoint(t), d = line.getTangent(t); out.set(0.45, 0, 1).addScaledVector(d, -(d.x * 0.45 + d.z)).normalize(); up.crossVectors(out, d).normalize(); // (which way it's open: forward and a little out)
    const w = half * (0.72 + 0.28 * Math.sin(Math.min(1, t / 0.3) * Math.PI / 2)) * (1 - t ** 1.7) + 0.002, cup = 0.5 * w * Math.sin(Math.PI * Math.min(1, 0.15 + t));
    for (let k = 0; k <= S; k++) {
      const a = (k / S) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), front = s > 0, in_ = 1 - c * c;
      q.copy(p).addScaledVector(up, c * w).addScaledVector(out, front ? 0.016 * (1 - t) - cup * in_ + 0.2 * w * (1 - in_) : 0.2 * w * (1 - in_) - (0.016 * (1 - t) + cup + 0.012 * (1 - t)) * in_);
      pos.push(side * q.x, q.y, q.z); uv.push(0.44, front ? 0.86 + 0.095 * in_ : 0.86 + 0.03 * in_);
    }
  }
  for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const a = i * (S + 1) + k, b = a + 1, c = a + S + 1, d = c + 1; if (side > 0) index.push(a, b, c, b, d, c); else index.push(a, c, b, b, c, d); }
  m.geometry = onHead(m, 1, pos, uv, index);
}
/** KayKit's own round ears taken off a head that has long ones. */
function oneEar(m: THREE.SkinnedMesh) {
  if (headOf(m) < 0) return;
  const g = m.geometry, p = g.getAttribute('position'), x = g.getIndex()!, by = toHead(m), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by)), box = new THREE.Box3(), off = new Set<number>();
  for (const l of partsOf(at, x)) { box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]); const { min, max } = box, far = Math.min(Math.abs(min.x), Math.abs(max.x)), out = Math.max(Math.abs(min.x), Math.abs(max.x)); if (min.x * max.x > 0 && far > 0.22 && far < 0.32 && out > 0.31 && out < 0.42 && min.y > 0.13 && min.y < 0.22 && max.y > 0.29 && max.y < 0.4 && min.z > -0.08 && max.z < 0.07) for (const i of l) off.add(i); }
  if (!off.size) return;
  const keep: number[] = []; for (let i = 0; i < x.count; i += 3) if (!off.has(x.getX(i))) keep.push(x.getX(i), x.getX(i + 1), x.getX(i + 2));
  m.geometry = g.clone(); m.geometry.setIndex(keep);
}
/** A Dwarf's beard grows out of his cheeks: locks of all lengths from his sideburns and cheeks down over its top edge, which was cut off
 *  straight (Steve 2026-12-28). */
function whiskers(m: THREE.SkinnedMesh, mask: Mask, own: boolean) {
  if (headOf(m) < 0) return;
  const g = m.geometry, p = g.getAttribute('position'), uv0 = g.getAttribute('uv'), by = toHead(m), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by));
  const beard = [...partsOf(at, g.getIndex()!)].sort((a, b) => b.length - a.length).find(l => l.some(i => at[i].y < -0.5) && l.some(i => at[i].y > 0.15) && l.every(i => at[i].z > 0.08 && at[i].y < 0.4 && Math.abs(at[i].x) < 0.6)); if (!beard) return;
  const top = Math.max(...beard.map(i => at[i].y)), rim = beard.filter(i => at[i].y > top - 0.012), mid = new THREE.Vector3(); for (const i of rim) mid.addScaledVector(at[i], 1 / rim.length); mid.x = 0;
  const edge = (a: number) => { let best = 9, e = at[rim[0]]; for (const i of rim) { const d = Math.abs(Math.atan2(Math.abs(at[i].x), (at[i].z - mid.z) * 3) - a); if (d < best) { best = d; e = at[i]; } } return new THREE.Vector3(Math.abs(e.x), e.y, e.z); };
  const cheek = (a: number, y: number, off: number) => { let best = 9, k = 0; for (let i = 0; i < mask.points.length; i += 3) { const d = (Math.atan2(mask.points[i], mask.points[i + 2]) - a) ** 2 * 0.1 + (mask.points[i + 1] - y) ** 2; if (d < best) { best = d; k = i; } } return new THREE.Vector3(mask.points[k] + mask.normals[k] * off, y, mask.points[k + 2] + mask.normals[k + 2] * off); };
  const to = { pos: [] as number[], uv: [] as number[], index: [] as number[] }, u = uv0.getX(beard[0]), v = uv0.getY(rim[0]), wild = (n: number) => { const f = Math.sin(n * 127.1) * 43758.5; return f - Math.floor(f); };
  const COUNT = own ? 26 : 16, N = own ? 9 : 6, S = own ? 7 : 4, stout = own ? 1 : 1.5;
  for (const side of [1, -1]) for (let n = 0; n < COUNT; n++) {
    // (from beside the moustache, 0, round to the sideburn before the ear, 1)
    const f = (n + 0.5) / COUNT, r1 = wild(n + side * 40), r2 = wild(n * 3 + 7 + side), a = 0.42 + 0.98 * f, over = edge(0.55 + 2.0 * f), burn = Math.max(0, f - 0.62) / 0.38;
    const root = cheek(a, 0.232 + 0.045 * r1 + 0.03 * Math.sin(f * 9) + 0.17 * burn, 0.002), next = cheek(a * 0.98, root.y - 0.055 - 0.05 * burn, 0.016), out = new THREE.Vector3(over.x, 0, (over.z - mid.z) * 2).normalize();
    const lip = over.clone().addScaledVector(out, 0.012 + 0.012 * r2), low = lip.clone().add(new THREE.Vector3(0.004, -0.11 - 0.05 * r1, 0.03)), end = low.clone().addScaledVector(out, -0.05).add(new THREE.Vector3(0, -0.1, 0.02));
    const line = new THREE.CatmullRomCurve3([root, next, lip, low, end]), first = to.pos.length / 3, w = (0.026 + 0.016 * r2) * stout, flat = new THREE.Vector3(), face = new THREE.Vector3();
    for (let i = 0; i <= N; i++) {
      const t = i / N, c = line.getPoint(t), d = line.getTangent(t); face.copy(out).addScaledVector(d, -d.dot(out)).normalize(); flat.crossVectors(d, face).normalize(); const wide = w * Math.min(1, 0.06 + t * 2.6) ** 0.8 * (t > 0.7 ? 1 - ((t - 0.7) / 0.3) ** 2 * 0.8 : 1);
      for (let k = 0; k <= S; k++) { const b = (k / S) * Math.PI * 2; const q = c.clone().addScaledVector(flat, Math.cos(b) * wide).addScaledVector(face, Math.sin(b) * wide * 0.5); to.pos.push(side * q.x, q.y, q.z); to.uv.push(u, v); }
    }
    for (let i = 0; i < N; i++) for (let k = 0; k < S; k++) { const a0 = first + i * (S + 1) + k, b = a0 + 1, c = a0 + S + 1, d = c + 1; if (side > 0) to.index.push(a0, c, b, b, c, d); else to.index.push(a0, b, c, b, d, c); }
  }
  join(m, g, onHead(m, 1, to.pos, to.uv, to.index), rim[0]);
}
/** Something made put into a mesh with what's kept of it (`rest`), its colours and the like as the point `like` has them. */
function join(m: THREE.SkinnedMesh, rest: THREE.BufferGeometry, made: THREE.BufferGeometry, like: number) {
  const a = plain(rest, new THREE.Matrix4()), b = plain(made, new THREE.Matrix4());
  for (const name of Object.keys(b.attributes)) if (!a.getAttribute(name)) b.deleteAttribute(name);
  for (const [name, had] of Object.entries(a.attributes)) if (!b.getAttribute(name)) { const n = b.getAttribute('position').count, k = had.itemSize, all = new Float32Array(n * k); for (let i = 0; i < all.length; i++) all[i] = had.getComponent(like, i % k); b.setAttribute(name, new THREE.BufferAttribute(all, k)); }
  const whole = mergeGeometries([a, b]); if (whole) m.geometry = whole;
}
/** The elves' long brows, from over the nose along the face's own brow and out past the temple: a Night Elf's level, their ends turned
 *  up; a Blood Elf's finer and rising. (Under a helm they're tucked away: gearLook.ts.) */
function longBrow(m: THREE.SkinnedMesh, mask: Mask, side: number, woman: boolean, rising: boolean): THREE.BufferGeometry {
  // (how far out the face stands there)
  const front = (x: number, y: number) => { let best = 9, z = 0.45; for (let i = 0; i < mask.points.length; i += 3) if (mask.points[i + 2] > 0.15) { const d = Math.hypot(mask.points[i] - x, mask.points[i + 1] - y); if (d < best) { best = d; z = mask.points[i + 2]; } } return z; };
  const lift = woman ? 0 : 0.047, h = 0.335 + lift + (woman ? 0.076 : 0.06), start = [[0.06, -0.008], [0.11, 0.004], [0.165, 0.016]].map(([x, y]) => new THREE.Vector3(x, h + y, front(x, h + y) + 0.006));
  const z0 = start[2].z, end = (rising ? [[0.26, 0.45, 0.02], [0.36, 0.51, -0.02], [0.47, 0.6, -0.09], [0.57, 0.71, -0.16]] : [[0.26, 0.425, 0.02], [0.37, 0.43, -0.03], [0.48, 0.44, -0.11], [0.57, 0.48, -0.18], [0.62, 0.54, -0.22]]).map(([x, y, z]) => [x, y + lift, z0 + z]);
  const line = new THREE.CatmullRomCurve3([...start, ...end.map(([x, y, z]) => new THREE.Vector3(x, y, z))]), N = 18, pos: number[] = [], uv: number[] = [], index: number[] = [], w0 = (woman ? 0.017 : 0.022) * (rising ? 0.85 : 1);
  for (let i = 0; i <= N; i++) {
    const t = i / N, p = line.getPoint(t), way = line.getTangent(t), up = new THREE.Vector3(0, 1, 0).addScaledVector(way, -way.y).normalize(), out = new THREE.Vector3().crossVectors(way, up).negate(), w = w0 * Math.min(1, 0.45 + t * 4) * (1 - t ** 2.6);
    for (let k = 0; k <= 5; k++) { const a = (k / 5) * Math.PI * 2, q = p.clone().addScaledVector(up, Math.cos(a) * w).addScaledVector(out, Math.sin(a) * w * 0.55); pos.push(side * q.x, q.y, q.z); uv.push(0.13 + 0.115 * (k / 5), 0.02 + 0.1 * t); }
  }
  for (let i = 0; i < N; i++) for (let k = 0; k < 5; k++) { const a = i * 6 + k, b = a + 1, c = a + 6, d = c + 1; if (side > 0) index.push(a, b, c, b, d, c); else index.push(a, c, b, b, c, d); }
  return onHead(m, 1, pos, uv, index);
}
/** A mob's long brow, by the face he has on. */
export const browOn = (m: THREE.SkinnedMesh, of: string, side: number, woman: boolean, rising: boolean) => { const mask = ready.get(of); return mask && longBrow(m, mask, side, woman, rising); };
const named = (o: THREE.Object3D | null) => /^(Knight|Rogue|Mage)_Head(_Hooded)?$/.test(o?.name ?? '');
export const toHead = (m: THREE.SkinnedMesh) => m.skeleton.boneInverses[headOf(m)].clone().multiply(m.bindMatrix);

/** A townsman's or mob's face joined to his body, so he's drawn in as few goes as before he had one: its points say where they are on the
 *  face's painting (`faceUv`), which the body's material then has beside its own atlas. After his parts are joined (bodies.ts). */
export function meld(scene: THREE.Object3D) {
  scene.updateMatrixWorld(true);
  const all: THREE.SkinnedMesh[] = []; scene.traverse(o => { if ((o as THREE.SkinnedMesh).isSkinnedMesh) all.push(o as THREE.SkinnedMesh); });
  for (const face of all.filter(m => m.name === 'Face')) {
    let by: THREE.Matrix4 | null = null;
    const body = all.find(m => m !== face && m.material === face.userData.on && m.matrixWorld.equals(face.matrixWorld) && (by = between(m, face)));
    if (!body) continue; // (drawn by itself, then)
    const a = plain(body.geometry, new THREE.Matrix4()), b = plain(face.geometry, by!), n = b.getAttribute('position').count, uv = b.getAttribute('uv'), on = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { on[i * 3] = uv.getX(i); on[i * 3 + 1] = uv.getY(i); on[i * 3 + 2] = 1; }
    a.setAttribute('faceUv', new THREE.BufferAttribute(new Float32Array(a.getAttribute('position').count * 3), 3)); b.setAttribute('faceUv', new THREE.BufferAttribute(on, 3));
    for (const [name, at] of Object.entries(a.attributes)) if (!b.getAttribute(name)) b.setAttribute(name, new THREE.BufferAttribute(new Float32Array(n * at.itemSize).fill(name === 'color' ? 1 : 0), at.itemSize));
    for (const name of Object.keys(b.attributes)) if (!a.getAttribute(name)) b.deleteAttribute(name);
    const g = mergeGeometries([a, b]); if (!g) continue;
    const mat = (body.material as THREE.Material).clone(); mat.userData.face = { ...(face.material as THREE.Material).userData.face as FaceLook, inBody: true };
    body.geometry = g; body.material = mat; face.removeFromParent();
  }
}

/** What the mask takes the place of taken off a mesh: every triangle with all its corners among the old face's. How many went, and where
 *  some of them were on the atlas. */
function bareOf(m: THREE.SkinnedMesh, old: Set<number>): { gone: number; at: number[] } {
  if (headOf(m) < 0) return { gone: 0, at: [] };
  const g = m.geometry, p = g.getAttribute('position'), uv = g.getAttribute('uv') as THREE.BufferAttribute | undefined /* (what only glows may have none) */, x = g.getIndex()!, by = toHead(m), v = new THREE.Vector3(), keep: number[] = [], at: number[] = [], big: number[] = [], w = new THREE.Vector3(), o = new THREE.Vector3();
  const is = Uint8Array.from({ length: p.count }, (_, i) => { v.fromBufferAttribute(p, i).applyMatrix4(by).multiplyScalar(FINE); return Math.max(Math.abs(v.x), Math.abs(v.y), Math.abs(v.z)) < 500 && old.has(cube(Math.floor(v.x), Math.floor(v.y), Math.floor(v.z))) ? 1 : 0; });
  for (let i = 0; i < x.count; i += 3) {
    const a = x.getX(i), b = x.getX(i + 1), c = x.getX(i + 2);
    if (!(is[a] && is[b] && is[c])) keep.push(a, b, c); else { v.fromBufferAttribute(p, a); big.push(w.fromBufferAttribute(p, b).sub(v).cross(o.fromBufferAttribute(p, c).sub(v)).length()); at.push(uv ? (uv.getX(a) + uv.getX(b) + uv.getX(c)) / 3 : 0, uv ? (uv.getY(a) + uv.getY(b) + uv.getY(c)) / 3 : 0); }
  }
  const gone = big.length;
  if (gone) { const c = g.clone(); c.setIndex(keep); m.geometry = c; }
  // Some of them, spread evenly over what went, so most are of its skin and not its eyes and brows. (As places on the picture itself, from its top left: a tribe's coat is laid out the same.)
  const map = (m.material as THREE.MeshStandardMaterial).map, q = new THREE.Vector2(), on: number[] = []; if (map?.matrixAutoUpdate) map.updateMatrix();
  const all = big.reduce((n, a) => n + a, 0); let sum = 0, next = 0;
  for (let i = 0; i < at.length; i += 2) { sum += big[i / 2] / all; if (sum < next) continue; while (next <= sum) next += 1 / 48; q.set(at[i], at[i + 1]); if (map) q.applyMatrix3(map.matrix); on.push(q.x, map?.flipY ? 1 - q.y : q.y); }
  return { gone, at: on };
}

/** The colours of a picture at these places (sRGB, 0 to 255 each). */
export function coloursAt(map: THREE.Texture | null, at: number[]): number[][] {
  if (!map?.image) return [];
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const ctx = c.getContext('2d', { willReadFrequently: true })!, out: number[][] = [];
  ctx.drawImage(map.image as CanvasImageSource, 0, 0, 128, 128); const d = ctx.getImageData(0, 0, 128, 128).data, px = (v: number) => Math.min(127, Math.max(0, Math.floor(v * 128)));
  for (let i = 0; i < at.length; i += 2) { const o = (px(at[i + 1]) * 128 + px(at[i])) * 4; out.push([d[o], d[o + 1], d[o + 2]]); }
  return out;
}
const middle = (l: number[]) => l.sort((a, b) => a - b)[l.length >> 1];
function glowOf(m: THREE.MeshStandardMaterial, at: number[]): number[] {
  const c = coloursAt(m.emissiveMap ?? m.map, at), e = m.emissive, l = c.length ? new THREE.Color().setRGB(middle(c.map(q => q[0])) / 255, middle(c.map(q => q[1])) / 255, middle(c.map(q => q[2])) / 255, THREE.SRGBColorSpace) : new THREE.Color(1, 1, 1);
  if (Math.max(e.r, e.g, e.b) > 0) l.multiply(e); return l.multiplyScalar(1 / Math.max(0.01, l.r, l.g, l.b)).toArray();
}
/** A face's skin brought to its wearer's own (an ice troll's, a fel orc's, a ghost's), told from the atlas the rest of him is painted
 *  from: ask again when he's given another (a tribe's or a rare's coat). `exact`: a player's choice, a shade off or not. */
export function complexion(mat: THREE.Material, map: THREE.Texture | null, exact = false) {
  const f = mat.userData.face as FaceLook, c = coloursAt(map, f.at); if (!c.length) return;
  const his = new THREE.Color().setRGB(middle(c.map(q => q[0])) / 255, middle(c.map(q => q[1])) / 255, middle(c.map(q => q[2])) / 255, THREE.SRGBColorSpace), theirs = new THREE.Color(f.skin);
  const by = [his.r / theirs.r, his.g / theirs.g, his.b / theirs.b]; f.by = !exact && by.every(k => Math.abs(k - 1) < 0.22) ? undefined : by.map(k => Math.min(3, k));
  // (Too far from his race's for a shade over it, a green Orc's gone grey or to a ghost: the painting's light and dark only, in his own skin's colour.)
  f.own = by.some(k => k > 3) ? [his.r, his.g, his.b].map(k => k / (0.2126 * theirs.r + 0.7152 * theirs.g + 0.0722 * theirs.b)) : undefined;
}
/** (On a face's material, as plain numbers, so a copy of it keeps them.) `of`: which painting; `inBody`: drawn with the body, by `meld`; `at`: where the old skin was on the atlas; `by`: how his skin
 *  differs from his race's; `own`: his skin's colour instead, over the painting's light and dark; `eyes`: the colour his shine, if not his race's; `brow`: his brows', likewise. */
export interface FaceLook { of: string; inBody?: boolean; shine: boolean; skin: string; at: number[]; by?: number[]; own?: number[]; eyes?: number[]; brow?: number[] }

/** A mesh's loose parts, each the points in it: points at one place are one, and triangles join them. */
export function partsOf(at: THREE.Vector3[], x: THREE.BufferAttribute): Iterable<number[]> {
  const places = new Map<string, number>(), up: number[] = [], id = at.map(q => { const k = `${Math.round(q.x * 800)},${Math.round(q.y * 800)},${Math.round(q.z * 800)}`; let n = places.get(k); if (n === undefined) { places.set(k, n = up.length); up.push(n); } return n; });
  const part = (i: number) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let i = 0; i < x.count; i += 3) for (const k of [1, 2]) up[part(id[x.getX(i + k)])] = part(id[x.getX(i)]);
  const parts = new Map<number, number[]>(); id.forEach((n, i) => { const r = part(n); if (!parts.has(r)) parts.set(r, []); parts.get(r)!.push(i); });
  return parts.values();
}
/** Which way the hair runs, for each point of a hero's head, beard and braids: how far it is out from the middle of its lock (or of
 *  the head, for what covers it), how far down, and how many times the tile (scripts/faces/hair.py) goes round (`HAIR`). */
export function strands(heads: THREE.SkinnedMesh[], size: number) {
  const v = new THREE.Vector3(), copies = new Map<THREE.Material, THREE.Material>();
  for (const m of heads) {
    if (headOf(m) < 0) continue;
    const g = m.geometry = m.geometry.clone(), p = g.getAttribute('position'), x = g.getIndex()!, by = toHead(m), from = m.material as THREE.Material, at = Array.from({ length: p.count }, (_, i) => v.fromBufferAttribute(p, i).applyMatrix4(by).divideScalar(size).clone());
    const parts = partsOf(at, x);
    const run = new Float32Array(p.count * 4);
    for (const l of parts) flow(l, at, run);
    g.setAttribute('hairAt', new THREE.BufferAttribute(run, 4));
    if (!copies.has(from)) { const c = from.clone(); c.userData.hair = true; copies.set(from, c); } // (its own: the body's is painted from the same atlas)
    m.material = copies.get(from)!;
  }
}
/** One loose part's: `l` its points, `at` all the points' places. */
function flow(l: number[], at: THREE.Vector3[], run: Float32Array) {
  const box = new THREE.Box3(); for (const i of l) box.expandByPoint(at[i]);
  const s = box.getSize(new THREE.Vector3());
  if (s.x > 0.5 && box.max.y > 0.55) { // (what covers the head: out from the crown, then down)
    for (const i of l) { const { x, y, z } = at[i], out = Math.hypot(x, z + 0.05), over = Math.atan2(out, Math.max(0, y - 0.32)); run.set([x, z + 0.05, (over * 0.4 + Math.max(0, 0.32 - y)) + 0.55, 2], i * 4); }
    return;
  }
  // A lock, a braid's knot, a beard: along its longest way (a knot's is askew, this way and that down the braid), round the line down its middle.
  const mid = box.getCenter(new THREE.Vector3()), long = new THREE.Vector3(0, 1, 0), q = new THREE.Vector3(), r = new THREE.Vector3();
  if (Math.max(s.x, s.y, s.z) < 1.5 * Math.min(s.x, s.y, s.z) && s.y < 0.3) long.set(Math.floor(mid.y / Math.max(0.04, s.y * 0.8)) % 2 ? 0.8 : -0.8, 1, 0).normalize();
  else for (let k = 0; k < 12; k++) { r.set(0, 0, 0); for (const i of l) { q.copy(at[i]).sub(mid); r.addScaledVector(q, q.dot(long)); } if (r.lengthSq() > 1e-12) long.copy(r).normalize(); }
  if (long.y > 0) long.negate();
  const e = new THREE.Vector3(Math.abs(long.x) > 0.8 ? 0 : 1, 0, Math.abs(long.x) > 0.8 ? 1 : 0).addScaledVector(long, -(Math.abs(long.x) > 0.8 ? long.z : long.x)).normalize(), f = new THREE.Vector3().crossVectors(long, e);
  const far = l.map(i => q.copy(at[i]).sub(mid).dot(long)), lo = Math.min(...far), hi = Math.max(...far), B = 7, sum = Array.from({ length: B }, () => new THREE.Vector4());
  l.forEach((i, k) => { const b = Math.min(B - 1, Math.floor((far[k] - lo) / Math.max(1e-6, hi - lo) * B)); q.copy(at[i]); sum[b].add(new THREE.Vector4(q.x, q.y, q.z, 1)); });
  const line = sum.map(c => (c.w ? new THREE.Vector3(c.x, c.y, c.z).divideScalar(c.w) : null)), near = (b: number) => { for (let d = 0; d < B; d++) { const c = line[b - d] ?? line[b + d]; if (c) return c; } return mid; };
  let wide = 0; const outs = l.map((i, k) => {
    const t = (far[k] - lo) / Math.max(1e-6, hi - lo) * B - 0.5, b = Math.max(0, Math.min(B - 2, Math.floor(t))); r.copy(near(b)).lerp(near(b + 1), Math.max(0, Math.min(1, t - b)));
    q.copy(at[i]).sub(r); const o = [q.dot(e), q.dot(f)]; wide += Math.hypot(o[0], o[1]) / l.length; return o;
  });
  const lanes = Math.max(1, Math.round(wide * 6)), step = lanes / Math.max(0.25, wide * 2 * Math.PI);
  l.forEach((i, k) => run.set([outs[k][0], outs[k][1], (far[k] - lo) * Math.min(step, 1.6) + mid.x * 3.1 + mid.z * 1.7, lanes], i * 4));
}
let hairTile: THREE.Texture | undefined, hairComing: Promise<unknown> | undefined;
/** The hair's tile, got ready with the first hero's face. (Offline without it, the hair is painted in the tile's own middle shade.) */
function hairReady() {
  return hairComing ??= new THREE.TextureLoader().loadAsync(asset('models/faces/hair.webp')).then(t => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.flipY = false; t.anisotropy = 4; hairTile = t; }, () => { hairComing = undefined; });
}
const PLAIN = new THREE.DataTexture(new Uint8Array([144, 128, 128, 255]), 1, 1); PLAIN.needsUpdate = true;
/** Hair painted in locks and lit as they stand, each its own shade, with a band of light round the head. Only on the hair's own squares of
 *  the atlas, and the dark one under a fringe, which was the old eyes' black. (Put into a figure's painted material: paint.ts.) */
export const HAIR = {
  uniforms: () => ({ tHair: { value: hairTile ?? PLAIN } }),
  vertexHead: 'attribute vec4 hairAt;\nvarying vec4 vHair;', vertex: 'vHair = hairAt;', head: 'varying vec4 vHair;\nuniform sampler2D tHair;\nvec2 hairLean = vec2(0.0); float isHair = 0.0;',
  body: `
  vec2 cell = floor(vMapUv * vec2(8.0, 4.0));
  if (cell == vec2(1.0, 0.0) || cell == vec2(2.0, 0.0) || (cell.y == 3.0 && cell.x < 2.0)) {
    float turn = atan(vHair.x, vHair.y) / 6.2831853, other = fract(turn), across = fwidth(turn) <= fwidth(other) + 1e-6 ? turn : other;
    vec2 on = vec2(across * vHair.w, vHair.z), dx = dFdx(on), dy = dFdy(on);
    vec3 lay = texture2D(tHair, on).rgb, base = cell.y == 3.0 ? mix(texture2D(map, (cell + 0.5) / vec2(8.0, 4.0), 4.0).rgb, texture2D(map, vec2(0.1875, 0.125), 3.0).rgb, 0.6) : cell.x == 2.0 ? texture2D(map, vec2(0.1875, 0.2)).rgb * 0.75 : diffuseColor.rgb;
    float cut = cell.x == 2.0 ? 1.0 : smoothstep(-0.2, -0.6, vFigN.y); lay = mix(lay, vec3(0.45, 0.5, 0.5), cut); // (the underside of a fringe: the locks' cut ends)
    base = max(base, vec3(0.034, 0.027, 0.024)); // (black hair is only very dark, or its locks are lost)
    float k = lay.r * 1.9 - 0.02 + (lay.b - 0.5) * 0.45; isHair = 1.0 - cut; hairLean = vec2(texture2D(tHair, on + dx).g, texture2D(tHair, on + dy).g) - lay.g;
    diffuseColor.rgb = base * mix(mix(vec3(0.75, 0.6, 0.62), vec3(1.0), smoothstep(0.15, 0.95, k)) * k, vec3(k), 0.35) + vec3(0.03, 0.028, 0.034) * smoothstep(0.5, 0.95, lay.r);
    totalEmissiveRadiance += diffuseColor.rgb * cut * 0.4; // (its underside is turned from every light: black, without this)
  }`,
  relief: `
  if (isHair > 0.01) {
    vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), r1 = cross(sy, normal), r2 = cross(normal, sx); float dt = dot(sx, r1);
    vec3 lean = sign(dt) * (hairLean.x * r1 + hairLean.y * r2) * 0.011 * isHair; normal = normalize(abs(dt) * normal - lean);
  }`,
};
/** A painted face's own shader: the eyes told by the painting's alpha, shining if they do; the skin brought to its wearer's (paint.ts). */
export const FACE = {
  uniforms: (f: FaceLook) => ({ tFace: { value: paints.get(f.of) ?? null }, uSkinBy: { value: new THREE.Vector3(...(f.by ?? [1, 1, 1])) }, uSkinOwn: { value: new THREE.Vector4(...(f.own ?? [1, 1, 1]) as [number, number, number], f.own ? 1 : 0) }, uEyes: { value: new THREE.Vector4(...(f.eyes ?? [1, 1, 1]), f.eyes ? 1 : 0) }, uBrow: { value: new THREE.Vector4(...(f.brow ?? [1, 1, 1]), f.brow ? 1 : 0) }, uShine: { value: f.shine ? 1.25 : 0 } }),
  head: 'uniform vec3 uSkinBy; uniform vec4 uSkinOwn; uniform vec4 uEyes; uniform vec4 uBrow; uniform float uShine;\nfloat eyeshine = 0.0;',
  body: `eyeshine = clamp((0.78 - diffuseColor.a) * 1.8, 0.0, 1.0); float brow = clamp((1.0 - diffuseColor.a) * 5.1, 0.0, 1.0) * step(0.76, diffuseColor.a); diffuseColor.a = opacity; vec3 browed = uBrow.rgb * (0.45 + 2.6 * dot(diffuseColor.rgb, vec3(0.333))); diffuseColor.rgb = mix(uSkinOwn.a > 0.5 ? dot(diffuseColor.rgb, vec3(0.2126, 0.7152, 0.0722)) * uSkinOwn.rgb : diffuseColor.rgb * uSkinBy, diffuseColor.rgb, eyeshine); diffuseColor.rgb = mix(diffuseColor.rgb, browed, brow * uBrow.a);
    diffuseColor.rgb = mix(diffuseColor.rgb, uEyes.rgb * (0.45 + 0.7 * dot(diffuseColor.rgb, vec3(0.333))), eyeshine * uEyes.a);`,
  // (in a body's own material: which points are the face's, and their colour off its painting)
  vertexIn: 'attribute vec3 faceUv;\nvarying vec3 vFaceUv;', vertexAt: 'vFaceUv = faceUv;', headIn: 'varying vec3 vFaceUv;\nuniform sampler2D tFace;',
  mapIn: '\n  float isFace = step(0.5, vFaceUv.z); vec4 facePaint = texture2D(tFace, vFaceUv.xy); diffuseColor = mix(diffuseColor, vec4(facePaint.rgb, facePaint.a), isFace);',
  glow: 'totalEmissiveRadiance += diffuseColor.rgb * eyeshine * uShine;',
};
