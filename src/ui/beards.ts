// Beards and moustaches (Steve 2026-12-28: "The humans facial hair isn't on their face properly"): grown out of the painted face
// itself (faces.ts), so they follow its cheeks, lip and jaw, where the models' own were tufts stuck near it. The face is a grid of points:
// a beard is the part of it a style covers, raised off the skin, its edge sunk back into it, and drawn down below the chin.
// For any man with a Human's face: Humans, Night Elves, the Forsaken, Blood and High Elves. Dwarves and Gnomes have their own.
// Orcs' and Trolls' too: theirs hung in the air below the chin.
import * as THREE from 'three';
import { asset } from './asset';
import { coloursAt, headOf, maskOn, partsOf, toHead } from './faces';
import { keepPaint } from './paint';

/** `lip`: a moustache, and how far its ends hang by the mouth (m); `join`: it runs down into the beard; `chin`: half the chin's beard, in columns of the
 *  face (its mouth is 12); `cheeks`: along the jaw and up to the ears; `hang`: how far below the chin; `point`: how much it narrows to its end; `out`: how far it leans off his breast as it falls (a dwarf's stands out further than a man's). */
export interface Shell { /** How much broader it grows as it falls. */ wide?: number; /** The row a chin's beard starts at, if not close under the lip. */ top?: number; /** Whiskers down before the ears to this row; and up the cheeks from this column to this row, the chin left bare. */ burns?: number; chops?: readonly [from: number, foot: number];  lip?: number; join?: boolean; chin?: number; cheeks?: boolean; hang?: number; point?: number; thick?: number; out?: number }
export const STYLES = {
  full: { lip: 0.05, join: true, chin: 15, cheeks: true, hang: 0.06, point: 0.25 },
  long: { lip: 0.07, join: true, chin: 15, cheeks: true, hang: 0.22, point: 0.5, thick: 1.15 },
  dwarf: { lip: 0.1, join: true, chin: 15, cheeks: true, hang: 0.44, point: 0.12, thick: 1.5, out: 0.42 },
  belt: { lip: 0.13, join: true, chin: 15, cheeks: true, hang: 0.72, point: 0.3, thick: 1.6, out: 0.46 },
  goatee: { lip: 0.05, join: true, chin: 13, hang: 0.06, point: 0.45 },
  moustache: { lip: 0.05 },
  droop: { lip: 0.15, chin: 5, hang: 0.05, point: 0.6 },
  tuft: { lip: 0.05, chin: 5.5, hang: 0.05, point: 0.6 },
  chin: { chin: 5, hang: 0.05, point: 0.6 },
  jaw: { chin: 15, hang: 0.07, point: 0.45 },
  braid: { chin: 15, hang: 0.26, point: 0.6 },
  /** None: only what he was modelled with taken off (an Undead whose own jaw shows, FEATURED in faces.ts). */
  shaven: {},
  point: { chin: 9, hang: 0.3, point: 0.85 },
} satisfies Record<string, Shell>;
export type Beard = keyof typeof STYLES;

/** Who of the mobs and bosses has one, as WoW's picture of him; its colour is that of the hair he was modelled with, unless it's given. */
export const BEARDS: Record<string, Beard | [Beard, number]> = {
  ironguard: ['belt', 0xe07428], irondwarf: ['belt', 0xa9adb6], ironrunner: ['belt', 0xb8662c],
  kolurg: 'point', mokra: 'jaw', jergosh: 'braid', kelris: 'braid', vorpil: 'braid', folk_eitrigg_orc: 'braid', folk_kraggosh_orc: 'jaw', folk_neeru_orc: 'braid', folk_runthak_orc: 'jaw', folk_thrall_orc: 'jaw',
  servantdrakuru: ['point', 0xc89a3c], wushoolay: 'chin', dustwraith: 'point', sezzziz: 'chin', jammalan: 'chin',
  bruegal: ['dwarf', 0x23234e], darkironambassador: 'belt', folk_greywhisker_dwarf: 'dwarf', folk_magellas_dwarf: 'dwarf', folk_magni_dwarf: ['dwarf', 0xe08a34], folk_rohan_dwarf: ['dwarf', 0x8f8d9a], folk_mekkatorque_gnome: 'full', folk_jepetto_gnome: 'full', folk_overspark_gnome: 'full',
  mastrogonde: 'goatee', forgottenpeasant: 'goatee', wyrmculthewer: 'droop', tirisfalfarmer: 'goatee', deserter: 'goatee', dalaranworker: 'full', apothecary: 'goatee', unyieldingfootman: 'goatee',
  scarletinfantry: 'long', scarletmarksman: 'full', scarletminer: 'full', scarletpeasant: 'goatee', valroth: 'full', caliph: 'chin', doane: 'full', naxcult: 'full', shadearan: 'long', moroess: 'shaven', fairbanks: 'shaven', nathanos: 'shaven', plaguebrewer: 'shaven', gravewarden: 'shaven', deathstalker: 'shaven', veras: 'goatee',
  zalaphil: 'full', deathsworn: 'full', azshir: 'droop', minerjohnson: 'tuft', spellscribe: 'goatee', forresten: 'goatee', lorthander: ['chin', 0xc8702c],
  folk_shaw_human: 'goatee', folk_benedictus_human: ['full', 0xd4d0c8], folk_topper_human: 'full', folk_trias_human: 'tuft', folk_staghelm_nightelf: 'long', folk_mordent_nightelf: 'goatee',
  folk_faranell_deathless: 'shaven', folk_khadgar_human: ['long', 0xe0dedc], folk_rhonin_human: 'goatee', folk_vargoth_human: 'full',
  cobrahn: 'droop', pythas: 'goatee', serpentis: 'long', silverlaine: ['goatee', 0xb4aca4], springvale: 'full', lorgusjett: 'goatee', loksey: ['moustache', 0x6a3c1c], mograine: 'full', krastinov: 'goatee', alexei: 'goatee', willey: ['moustache', 0x3a2820], galford: 'full', skarloc: 'full',
  dalronn: 'long', urom: 'full', eadric: ['moustache', 0x9a968e], alerius: 'full', krick: 'full',
  guarddwarf: ['dwarf', 0xc8642a], gundwarf: ['dwarf', 0x6e4a30], firebinder: ['belt', 0xd8702a], stoutbeard: 'belt', galgann: 'full', deepfury: 'belt', grebmar: 'dwarf', stilgiss: 'dwarf', fineous: 'dwarf', angerforge: 'dwarf', argelmach: 'dwarf', hurley: 'belt', doomrel: 'dwarf',
};

/** Bald men with a fringe of hair round the back, which hung in the air beside the head. */
const FRINGE = new Set(['naxcult', 'apothecary', 'scarletmarksman', 'spellscribe', 'loksey', 'willey', 'galford']);
/** Whose face is set forward of where the others' is (m), clear of what he wears. */
const FORWARD: Record<string, number> = { shamanorc: 0.028 };
/** A mob's, boss's or townsman's own, as he loads. */
export async function bearded(k: string, body: THREE.Object3D) {
  const face = body.getObjectByName('Face') as THREE.SkinnedMesh | undefined, dwarf = face && /^dwarf_m/.test((face.material as THREE.Material).userData.face?.of ?? ''); // (a dwarf's own great beard has locks up his cheeks: let be)
  if (face && (!dwarf || k in BEARDS)) body.traverse(o => { if ((o as THREE.SkinnedMesh).isSkinnedMesh && o.name !== 'Face') combed(o as THREE.SkinnedMesh); });
  if (face && FORWARD[k]) { const to = new THREE.Matrix4().fromArray(face.userData.put as number[]), by = new THREE.Vector3(0, 0, FORWARD[k]).applyMatrix4(to).sub(new THREE.Vector3().applyMatrix4(to)); face.geometry.translate(by.x, by.y, by.z); } // (his hood's lining lay before his eyes)
  const b = BEARDS[k]; if (!b) return;
  if (FRINGE.has(k)) body.traverse(o => { if ((o as THREE.SkinnedMesh).isSkinnedMesh && o.name !== 'Face') fringe(o as THREE.SkinnedMesh); });
  await (Array.isArray(b) ? wearBeard(body, b[0], b[1], true) : wearBeard(body, b, undefined, true));
}

let tile: Promise<HTMLImageElement> | undefined;
/** The heroes' tile of locks (scripts/faces/hair.py): how light each is. */
const locks = () => tile ??= new THREE.ImageLoader().loadAsync(asset('models/faces/hair.webp')).catch(e => { tile = undefined; throw e; });
let grey: THREE.Texture | undefined;
function hairMap(img: HTMLImageElement) {
  if (grey) return grey;
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d', { willReadFrequently: true })!; g.drawImage(img, 0, 0, 256, 256);
  const d = g.getImageData(0, 0, 256, 256); for (let i = 0; i < d.data.length; i += 4) d.data.fill(Math.min(255, 40 + d.data[i] * 1.05 + (d.data[i + 2] - 128) * 0.3), i, i + 3); g.putImageData(d, 0, 0);
  grey = new THREE.CanvasTexture(c); grey.flipY = false; grey.wrapS = grey.wrapT = THREE.RepeatWrapping; grey.colorSpace = THREE.SRGBColorSpace; grey.anisotropy = 4; return grey;
}

/** Give this figure's face a beard of this colour (hers or his own hair's), in place of any he was modelled with (`mob`: one mesh, before his parts are joined). */
export async function wearBeard(body: THREE.Object3D, style: Beard, colour?: THREE.ColorRepresentation, mob = false) {
  const img = await locks().catch(() => null); if (!img) return;
  const faces: THREE.SkinnedMesh[] = [], skins: THREE.SkinnedMesh[] = [];
  body.traverse(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh) (m.name === 'Face' ? faces : skins).push(m); });
  const tusks = faces.some(f => /^(orc|troll)/.test((f.material as THREE.Material).userData.face?.of ?? ''));
  let his: { colour: THREE.Color; at: number[] } | undefined; if (mob) for (const m of skins) his = (shave(m, 'cheeks' in STYLES[style], tusks) ?? (colour === undefined ? undefined : crown(m, new THREE.Color(colour)))) ?? his;
  if (style === 'shaven') return;
  for (const face of faces) {
    const of = ((face.material as THREE.Material).userData.face as { of: string }).of, grid = maskOn(of), put = face.userData.put as number[] | undefined; if (!grid || !put || face.parent!.getObjectByName('Beard')) continue;
    const g = geometryOf(grown(grid, STYLES[style])).applyMatrix4(new THREE.Matrix4().fromArray(put)), n = g.getAttribute('position').count, bone = headOf(face), si = new Uint16Array(n * 4), sw = new Float32Array(n * 4);
    for (let i = 0; i < n; i++) { si[i * 4] = bone; sw[i * 4] = 1; }
    g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
    const mat = new THREE.MeshStandardMaterial({ map: hairMap(img), color: colour ?? his?.colour ?? 0x4a3020, roughness: 0.9, side: THREE.DoubleSide }); mat.name = 'beard_mane'; if (his) mat.userData.beardAt = his.at; // (where on the atlas its colour is: a coat brings its own, models.ts)
    const beard = new THREE.SkinnedMesh(g, mat); beard.name = 'Beard'; beard.bind(face.skeleton, face.bindMatrix); beard.position.copy(face.position); beard.quaternion.copy(face.quaternion); beard.scale.copy(face.scale);
    if (!mob) { // (put on a figure already painted: the grain by the face's own place)
      const y = face.geometry.getAttribute('paintY'), at = face.geometry.getAttribute('paintP');
      if (y && at) { const k = Math.floor(y.count * 0.7); g.setAttribute('paintY', new THREE.BufferAttribute(new Float32Array(n).fill(y.getX(k)), 1)); const p = g.getAttribute('position'), all = new Float32Array(n * 3); for (let i = 0; i < n; i++) all.set([p.getX(i), p.getY(i), p.getZ(i)], i * 3); g.setAttribute('paintP', new THREE.BufferAttribute(all, 3)); mat.userData.fig = true; keepPaint(mat); }
      beard.frustumCulled = false; beard.castShadow = true;
    }
    face.parent!.add(beard);
  }
}

/** Each lock of a fringe moved in until it lies against the head. */
function fringe(m: THREE.SkinnedMesh) {
  const x = m.geometry.getIndex(); if (headOf(m) < 0 || !x) return;
  const p = m.geometry.getAttribute('position'), by = toHead(m), home = by.clone().invert(), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by)), box = new THREE.Box3(), mid = new THREE.Vector3(), held = onHeadOnly(m);
  for (const l of partsOf(at, x)) {
    box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]); box.getCenter(mid); const out = Math.hypot(mid.x, mid.z + 0.03);
    if (box.max.y > 0.7 || mid.z > 0.2 || out < 0.37 || out > 0.62 || box.max.y - box.min.y < 0.2 || !l.every(held)) continue;
    const k = (0.335 - out) / out; for (const i of l) { const v = at[i], f = 0.55 + 0.45 * Math.min(1, (box.max.y - v.y) / 0.2); v.x += mid.x * k * f; v.z += (mid.z + 0.03) * k * f; }
  }
  const all = new Float32Array(p.count * 3); at.forEach((v, i) => v.applyMatrix4(home).toArray(all, i * 3)); m.geometry = m.geometry.clone(); m.geometry.setAttribute('position', new THREE.BufferAttribute(all, 3));
}
/** Long hair as it was modelled stood off the head: the fringe swept out past the temples into the air, and a lock hung before each ear from nothing.
 *  Here the fringe is laid down against the skull, and the locks brought in to the cheeks and up under it. */
function combed(m: THREE.SkinnedMesh) {
  const x = m.geometry.getIndex(); if (headOf(m) < 0 || !x) return;
  const held = onHeadOnly(m), its: number[] = []; for (let i = 0; i < x.count; i += 3) if (held(x.getX(i)) && held(x.getX(i + 1)) && held(x.getX(i + 2))) its.push(x.getX(i), x.getX(i + 1), x.getX(i + 2));
  if (!its.length) return;
  const used = [...new Set(its)], as = new Map(used.map((v, i) => [v, i])), p = m.geometry.getAttribute('position'), by = toHead(m), at = used.map(i => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by)), box = new THREE.Box3(), moved = new Set<number>();
  for (const l of partsOf(at, new THREE.BufferAttribute(new Uint32Array(its.map(v => as.get(v)!)), 1))) {
    if (l.length < 20) continue;
    box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]);
    const near = Math.min(Math.abs(box.min.x), Math.abs(box.max.x)), far = Math.max(-box.min.x, box.max.x), tall = box.max.y - box.min.y;
    const fringe = (near < 0.13 || near > 0.42) && far > 0.42 && far < 0.62 && box.max.y > 0.8 && box.max.y < 0.96 && box.min.y > 0.36 && box.min.z > -0.12 && box.max.z > 0.28 && box.max.z < 0.62;
    const lock = box.min.x * box.max.x > 0 && near > 0.2 && far < 0.46 && box.max.y > 0.385 && box.max.y < 0.52 && box.min.z > 0.08 && box.max.z < 0.46 && tall > 0.28;
    if (!fringe && !lock) continue;
    for (const i of l) {
      const v = at[i], up = lock ? (v.y - box.min.y) / tall : 0; if (lock) v.y += 0.2 * up;
      const r = Math.hypot(v.x / 0.37, (Math.max(v.y, 0.42) - 0.42) / 0.4, (v.z - 0.03) / 0.38); let to = r > 1.05 ? 1.05 + (r - 1.05) * 0.3 : r; if (fringe) to += 0.045; else to *= 1 - 0.1 * smooth(0.7, 1, up);
      v.x *= to / r; v.z = 0.03 + (v.z - 0.03) * to / r; if (v.y > 0.42) v.y = 0.42 + (v.y - 0.42) * to / r; moved.add(i);
    }
  }
  if (!moved.size) return;
  const home = by.clone().invert(), all = new Float32Array(p.count * 3), q = new THREE.Vector3(); for (let i = 0; i < p.count; i++) q.fromBufferAttribute(p, i).toArray(all, i * 3);
  for (const i of moved) at[i].applyMatrix4(home).toArray(all, used[i] * 3); m.geometry = m.geometry.clone(); m.geometry.setAttribute('position', new THREE.BufferAttribute(all, 3));
}
/** Whether a point is moved by the head's bone alone. */
function onHeadOnly(m: THREE.SkinnedMesh) {
  const bone = headOf(m), si = m.geometry.getAttribute('skinIndex'), sw = m.geometry.getAttribute('skinWeight');
  return (i: number) => { let w = 0; for (let k = 0; k < 4; k++) if (si.getComponent(i, k) === bone) w += sw.getComponent(i, k); return w > 0.9; };
}
/** Where on the atlas the hair of his head is, if it's the colour of his beard: for the coats of one modelled with none. */
function crown(m: THREE.SkinnedMesh, like: THREE.Color): { colour: THREE.Color; at: number[] } | undefined {
  const x = m.geometry.getIndex(), p = m.geometry.getAttribute('position'), uv = m.geometry.getAttribute('uv'); if (headOf(m) < 0 || !x || !uv) return;
  const by = toHead(m), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by)), held = onHeadOnly(m), map = (m.material as THREE.MeshStandardMaterial).map;
  for (const l of partsOf(at, x)) {
    if (l.length < 20 || Math.max(...l.map(i => at[i].y)) < 0.75 || !l.every(held)) continue;
    const on = l.flatMap(i => [uv.getX(i), uv.getY(i)]), colour = hairOf(map, on), a = colour && colour.getHSL({ h: 0, s: 0, l: 0 }), b = like.getHSL({ h: 0, s: 0, l: 0 });
    if (colour && a && Math.abs(a.h - b.h) < 0.06 && Math.abs(a.s - b.s) < 0.35) return { colour, at: on };
  }
}
/** The colour of hair at these places on an atlas. */
export function hairOf(map: THREE.Texture | null, at: number[]): THREE.Color | undefined {
  const c = coloursAt(map, at).sort((a, b) => a[0] + a[1] + a[2] - b[0] - b[1] - b[2]); if (!c.length) return;
  const [r, g, b] = c[Math.floor(c.length * 0.7)]; return new THREE.Color().setRGB(r / 255, g / 255, b / 255, THREE.SRGBColorSpace);
}
/** The tufts he was modelled with taken off: loose parts hung on the head alone, before the face and under the nose. Gives their colour. */
function shave(m: THREE.SkinnedMesh, cheeks: boolean, tusks: boolean): { colour: THREE.Color; at: number[] } | undefined {
  const x = m.geometry.getIndex(); if (headOf(m) < 0 || !x) return;
  const g = m.geometry, p = g.getAttribute('position'), uv = g.getAttribute('uv'), by = toHead(m), off = new Set<number>(), box = new THREE.Box3(), on: number[] = [];
  const at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by)), held = onHeadOnly(m);
  for (const l of partsOf(at, x)) {
    box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]);
    const whisker = cheeks && l.length > 20 && box.max.y < 0.42 && box.max.y > 0.27 && box.min.y < 0.2 && box.max.y - box.min.y < 0.36; // (down before the ears)
    const sweep = cheeks && l.length > 20 && box.max.z > 0.48 && box.min.y < 0.05 && box.max.y < 0.46 && box.max.y - box.min.y < 0.5 && Math.min(Math.abs(box.min.x), Math.abs(box.max.x)) < 0.08; // (from the nose back to the ears)
    const lip = l.length > 20 && box.max.y < 0.34 && box.min.z > 0.33; // (a great moustache)
    if (tusks) { // (an Orc's or Troll's own tusks and teeth stay: only what hangs from below his chin goes, and eyes hung before his own)
      const eye = l.length > 100 && box.min.y > 0.34 && box.max.y < 0.43 && box.max.x - box.min.x < 0.1;
      if ((!eye && (l.length < 18 || box.max.y > 0.1 || box.min.y > -0.1 || box.max.z < 0.24)) || !l.every(held)) continue;
      for (const i of l) { off.add(i); if (uv && !eye) on.push(uv.getX(i), uv.getY(i)); } continue;
    }
    const block = cheeks && l.length > 80 && box.max.y > 0.1 && box.max.y < 0.42 && box.min.y < -0.6 && box.min.z > 0.15 && Math.max(-box.min.x, box.max.x) < 0.5; // (an iron dwarf's, hung on his chest too)
    if (!block && ((box.max.y > 0.27 && !whisker && !lip && !sweep) || box.max.z < 0.24 || box.min.z < -0.02 || Math.max(-box.min.x, box.max.x) > 0.62 || !l.every(held))) continue;
    for (const i of l) { off.add(i); if (uv && l.length > 20) on.push(uv.getX(i), uv.getY(i)); }
  }
  if (!off.size) return;
  const keep: number[] = []; for (let i = 0; i < x.count; i += 3) if (!off.has(x.getX(i))) keep.push(x.getX(i), x.getX(i + 1), x.getX(i + 2));
  m.geometry = g.clone(); m.geometry.setIndex(keep);
  const colour = hairOf((m.material as THREE.MeshStandardMaterial).map, on); return colour && { colour, at: on };
}

const smooth = (a: number, b: number, v: number) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
/** The beard itself, in the head's own measure: rows down the face from the temple to under the jaw, drawn closer over the lip and round the chin. */
export interface Grid { rows: number; cols: number; points: Float32Array; normals: Float32Array }
export function grown(grid: Grid, s: Shell): { P: number[]; U: number[]; I: number[] } {
  const { cols, points, normals } = grid, mid = (cols - 1) / 2, V: number[] = []; for (let v = 11; v < 26; v++) V.push(v); for (let v = 26; v < 29; v += 0.25) V.push(v); for (let v = 29; v < 33; v += 0.5) V.push(v); for (let v = 33; v <= 43; v += 0.5) V.push(v);
  const point = (from: Float32Array, c: number, v: number, to = new THREE.Vector3()) => { const r = Math.min(42, Math.floor(v)), f = v - r, a = (r * cols + c) * 3, b = a + cols * 3; return to.set(from[a] + (from[b] - from[a]) * f, from[a + 1] + (from[b + 1] - from[a + 1]) * f, from[a + 2] + (from[b + 2] - from[a + 2]) * f); };
  // How far down the face each row is (m), by the column beside the nose; and how far out each column.
  const down: number[] = [0], side = Math.round(mid + 11), last = point(points, side, V[0]).clone(); for (let i = 1; i < V.length; i++) { const q = point(points, side, V[i]); down.push(down[i - 1] + q.distanceTo(last)); last.copy(q); }
  const deep = (v: number) => { let i = 1; while (i < V.length - 1 && V[i] < v) i++; return down[i - 1] + (down[i] - down[i - 1]) * Math.min(1, (v - V[i - 1]) / (V[i] - V[i - 1])); };
  const wide = 0.0098, T = 0.034 * (s.thick ?? 1), wild = (n: number) => { const q = Math.sin(n * 127.1) * 43758.5453; return q - Math.floor(q); };
  // Its edge: how far inside it a place is (m), less than nothing outside.
  const inside = (x: number, v: number, i: number) => {
    const a = Math.abs(x), y = down[i], rag = 0.012 * Math.abs(Math.sin(x * 1.13 + wild(Math.round(x)) * 1.2)); let m = -1;
    if (s.lip !== undefined) { // (over the lip, its lower edge to the mouth, then down past the corners)
      const foot = a < 11 ? deep(28.35) : deep(28.35) + s.lip * Math.min(1, (a - 11) / 1.5), top = deep(26.15) + Math.max(0, a - 7) * 0.0025;
      m = Math.max(m, Math.min(y - top, foot - y - rag * 0.5, (15.6 - a) * wide, a > 11 ? 1 : 1));
      if (s.join) m = Math.max(m, Math.min(y - deep(27.5), (a - 11.7) * wide, (17 - a) * wide, deep(36) - y));
    }
    if (s.chin) m = Math.max(m, Math.min(y - (s.top ? deep(s.top) : deep(32.4) + (a < 2.5 || a > 11 ? 0 : 0.012)) + rag * 0.4, (s.chin + (s.join ? 2.5 : 0) - a) * wide + (v > 36 ? 0.01 : 0), deep(43) - y));
    if (s.cheeks) { const top = a < 16 ? deep(32.4) : a < 25 ? deep(31 - (a - 16) * 1.1) : deep(21 - (a - 25) * 1.6); m = Math.max(m, Math.min(y - top + rag, (a - 11.8) * wide, deep(42.4) - y, (31.6 - a) * wide)); }
    if (s.chops) { const [from, foot] = s.chops, top = a < 16 ? deep(31.5) : a < 25 ? deep(30.5 - (a - 16) * 1.05) : deep(21 - (a - 25) * 1.6); m = Math.max(m, Math.min(y - top + rag, (a - from) * wide - rag * 0.5, deep(foot) - y - rag, (31.6 - a) * wide)); }
    if (s.burns) m = Math.max(m, Math.min(y - deep(21 - (a - 25) * 1.6) + rag, (a - 25 - Math.max(0, v - 24) * 0.42) * wide - rag * 0.3, deep(s.burns) - y - rag, (31.6 - a) * wide));
    return m;
  };
  const pos: number[] = [], uv: number[] = [], inOf: number[] = [], index: number[] = [], p = new THREE.Vector3(), n = new THREE.Vector3(), chin = deep(38), reach = (s.chin ?? 0) + (s.cheeks || s.chops ? 11 : s.join ? 3 : 0);
  V.forEach((v, i) => { for (let c = 0; c < cols; c++) {
    const x = c - mid, m = inside(x, v, i), full = Math.min(1, Math.max(0, m / 0.028)), lock = Math.abs(Math.sin(x * 0.62 + 0.5 * Math.sin(v * 0.5 + x * 0.3))), up = m < 0 ? -0.012 : T * Math.sqrt(1 - (1 - full) ** 2) * (0.72 + 0.28 * lock) - 0.003;
    point(points, c, v, p); point(normals, c, v, n).normalize(); p.addScaledVector(n, up);
    const h = s.hang ? smooth(deep(33.5), chin, down[i]) * (1 - smooth(chin + 0.01, deep(43), down[i])) * full : 0;
    if (h) { const out = Math.min(1, Math.abs(x) / Math.max(1, reach)), L = s.hang! * (1 - 0.65 * out * out) * (0.72 + 0.28 * lock) + 0.02; p.y -= L * h; p.z += L * h * (s.out ?? 0.22); p.x *= (1 + (s.wide ?? 0) * Math.min(1, h * 1.6)) * (1 - (s.point ?? 0) * h ** 1.5); }
    pos.push(p.x, p.y, p.z); uv.push(c * wide / 0.2, (down[i] + (h ? s.hang! * h : 0)) / 0.3); inOf.push(m);
  } });
  for (let r = 0; r < V.length - 1; r++) for (let c = 0; c < cols - 1; c++) { const a = r * cols + c, b = a + 1, d = a + cols, e = d + 1; if (Math.max(inOf[a], inOf[b], inOf[d], inOf[e]) <= 0) continue; if (c < mid) index.push(a, d, e, a, e, b); else index.push(a, d, b, b, d, e); }
  // (only the points it uses)
  const at = new Map<number, number>(), P: number[] = [], U: number[] = [], I = index.map(k => { let j = at.get(k); if (j === undefined) { at.set(k, j = P.length / 3); P.push(pos[k * 3], pos[k * 3 + 1], pos[k * 3 + 2]); U.push(uv[k * 2], uv[k * 2 + 1]); } return j; });
  return { P, U, I };
}
function geometryOf({ P, U, I }: { P: number[]; U: number[]; I: number[] }) {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(U), 2)); g.setIndex(I); g.computeVertexNormals(); return g;
}
