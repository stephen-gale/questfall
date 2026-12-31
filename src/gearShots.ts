// Pictures of gear, drawn with the game's own models and light: a hero dressed in something (`hero`), and the painted
// icons of the bag (`weaponIcon`, `armourIcon`), each a weapon or a piece of armour on a dark painted ground in its own colours, as
// WoW's are. Opened as gear.html on the dev server by scripts/gear-shots.mjs. Not part of the game's build.
import { BOSS_ARMS, bossItem } from './engine/bossLoot';
import { aim, kindOf, TURN } from './gearArms';
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { dress, ours } from './ui/gearLook';
import { figureOf, freeFigure, loadModels, loop, makeFigure, request } from './ui/models';
import { moveOf } from './ui/moves';
import { Poser } from './ui/poser';
import { dressPerson, type Person } from './ui/costume';
import type { RaceId, Sex } from './ui/races';
import { trousers, type Stuff, type Waist, type Worn } from './gearTrousers';
import { boot, tailored } from './gearBoots';
import { chest } from './gearChests';
import { propGroup } from './ui/world';
import { PAINTED } from './ui/paint';
import { armourType, epicItem, type ClassId, type GearSlot, type Item, type SetTier, type Style } from './engine/loot';

const canvas = document.createElement('canvas');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.setPixelRatio(1);
// (the heroes of the races that a class with no humans is drawn on, besides the human ones)
const ready = loadModels(import.meta.env.BASE_URL, undefined, [figureOf('archer', 'dwarf'), figureOf('druid', 'nightelf'), figureOf('shaman', 'dwarf')]);

/** A piece by a short name: `slot: [level, weapon or material, id, rarity, name]` (a green, unless it says), or `t<tier>` for the class's set piece. */
type Spec = Partial<Record<GearSlot, [number, string?, number?, Item['rarity']?, string?] | `t${number}` | `@${string}` | `=${string}`>>; // (`@look`: a boss's own, bossLoot.ts; `=plate100`: that piece of one of the tailor's sheets)
const KIND: Partial<Record<GearSlot, Item['kind']>> = { main: 'one', off: 'one' };
function wornOf(cls: ClassId, spec: Spec): Partial<Record<GearSlot, Item>> {
  const worn: Partial<Record<GearSlot, Item>> = {};
  for (const [slot, s] of Object.entries(spec) as [GearSlot, [number, string?, number?, Item['rarity']?, string?] | string][]) {
    if (!s) continue;
    const kind = KIND[slot] ?? (slot as Item['kind']);
    if (typeof s === 'string' && s[0] === '@') { worn[slot] = bossItem(BOSS_ARMS.find(a => a.look === s.slice(1))!, cls, 1, { level: 60, set: 2 }); continue; }
    if (typeof s === 'string' && s[0] === '=') { worn[slot] = { id: 0, kind, name: 'x', level: 60, rarity: 'epic', suffixes: [], stats: {}, material: s.startsWith('=cloth') ? 'cloth' : s.startsWith('=leather') ? 'leather' : 'plate', costume: [s.slice(1)] } as unknown as Item; continue; }
    if (typeof s === 'string') { worn[slot] = epicItem(cls, kind, 1, +s.slice(1) as SetTier); continue; }
    const it = { id: s[2] ?? 0, kind, name: s[4] ?? 'x', level: s[0], rarity: s[3] ?? 'green', suffixes: [], stats: {} } as unknown as Item;
    if (['main', 'off', 'two', 'ranged'].includes(slot)) it.weapon = s[1] as Item['weapon']; else if (s[1]) it.material = s[1] as Item['material'];
    if (slot === 'quiver' && s[1] === 'orb') { it.kind = 'orb'; delete it.material; }
    worn[slot] = it as Item;
  }
  return worn;
}
performance.setResourceTimingBufferSize(1e5); // (counted below: a sheet of many asks for more than the usual 250)
const settle = async () => { // (every texture and model asked for is in)
  let last = -1;
  for (let quiet = 0; quiet < 3;) { await new Promise(r => setTimeout(r, 60)); const n = performance.getEntriesByType('resource').length; quiet = n === last ? quiet + 1 : 0; last = n; }
};
const lights = (scene: THREE.Scene, k = 1) => {
  scene.add(new THREE.HemisphereLight(0xc8d4e8, 0x2a2016, 1.2 * k));
  const a = new THREE.DirectionalLight(0xffe2bc, 2.8 * k); a.position.set(-2, 4, 4); scene.add(a);
  const b = new THREE.DirectionalLight(0x8ab0ff, 2 * k); b.position.set(3, 2, -3); scene.add(b);
};

export interface Hero { cls: ClassId; race?: RaceId; sex?: Sex; worn: Spec; style?: Style; yaw?: number; clip?: string; time?: number; w?: number; h?: number; bg?: string; face?: boolean; turns?: number[]; heads?: number[] /* the same, seen again from each of these beside it, whole or close to the head */ }
async function hero(o: Hero & { person?: Person }): Promise<string> {
  await ready; await request([figureOf(o.cls, o.race, o.sex)]);
  const w = o.w ?? 420, h = o.h ?? 560, scene = new THREE.Scene(); lights(scene);
  if (o.bg) scene.background = new THREE.Color(o.bg);
  const f = makeFigure(figureOf(o.cls, o.race, o.sex)), worn = o.person ? {} : wornOf(o.cls, o.worn), put = () => { if (o.person) dressPerson(f, o.person); else dress(f, worn, o.style ?? 'shield', o.cls); };
  put(); await settle(); put(); await settle();
  loop(f, o.clip && moveOf(f, o.clip) ? o.clip : f.actions.Idle_Combat ? 'Idle_Combat' : 'Idle', 0); f.mixer.update(o.time ?? 0.3);
  f.root.rotation.y = o.yaw ?? 0.45; scene.add(f.root);
  const box = new THREE.Box3().setFromObject(f.root, true), size = box.getSize(new THREE.Vector3()), mid = box.getCenter(new THREE.Vector3());
  const cam = new THREE.PerspectiveCamera(26, w / h, 0.1, 50), d = Math.max(size.y, size.x * h / w) * 0.56 / Math.tan(THREE.MathUtils.degToRad(13));
  cam.position.set(mid.x, mid.y + size.y * 0.1, mid.z + d); cam.lookAt(mid);
  const close = () => { f.root.updateMatrixWorld(true); const head = f.body.getObjectByName('head')!.getWorldPosition(new THREE.Vector3()); head.y += size.y * 0.09; if (o.person?.hat) head.y += size.y * 0.06; cam.position.set(head.x, head.y + 0.1, head.z + d * (o.person?.hat ? 0.46 : 0.38)); cam.lookAt(head); };
  if (o.face) close();
  const whole = 1 + (o.turns?.length ?? 0), views = [f.root.rotation.y, ...(o.turns ?? []), ...(o.heads ?? [])];
  renderer.setSize(w * views.length, h, false); renderer.toneMappingExposure = 1.2; renderer.setScissorTest(true);
  views.forEach((yaw, i) => { f.root.rotation.y = yaw; if (i >= whole) close(); renderer.setViewport(w * i, 0, w, h); renderer.setScissor(w * i, 0, w, h); renderer.render(scene, cam); });
  renderer.setScissorTest(false); renderer.setViewport(0, 0, w * views.length, h);
  const out = canvas.toDataURL('image/png'); freeFigure(f.root);
  return out;
}

// ── Icons ────────────────────────────────────────────────────────────────────────────────────────────────────────
const S = 96, BIG = S * 4; // px (drawn four times the size, then brought down)
let seed = 7;
const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
/** The drawn piece on its painted ground: dark, in the piece's own hue, lighter behind it, with loose brush strokes; a soft shadow under it. */
function paint(ground?: [number, number], piece: HTMLCanvasElement = canvas): string {
  const small = document.createElement('canvas'); small.width = small.height = S;
  const g = small.getContext('2d', { willReadFrequently: true })!; g.imageSmoothingQuality = 'high'; g.drawImage(canvas, 0, 0, S, S);
  const px = g.getImageData(0, 0, S, S).data, sum = [0, 0, 0]; let wt = 0;
  for (let k = 0; k < px.length; k += 4) { const mx = Math.max(px[k], px[k + 1], px[k + 2]), mn = Math.min(px[k], px[k + 1], px[k + 2]), q = px[k + 3] / 255 * (mx - mn + 2); wt += q; for (let c = 0; c < 3; c++) sum[c] += px[k + c] * q; }
  // (a dark piece is lifted till its shape reads on the dark ground, at the bag's size on a phone)
  let light = 0, solid = 0; for (let k = 0; k < px.length; k += 4) if (px[k + 3] > 128) { solid++; light += px[k] * 0.3 + px[k + 1] * 0.59 + px[k + 2] * 0.11; }
  const lift = Math.min(2, Math.max(1, 66 / (light / (solid || 1) || 1)));
  const hsl = { h: 0, s: 0, l: 0 }; new THREE.Color(...sum.map(v => v / (wt || 1) / 255) as [number, number, number]).getHSL(hsl);
  const hue = ground?.[0] ?? hsl.h * 360, sat = ground?.[1] ?? Math.min(48, 14 + hsl.s * 60);
  const out = document.createElement('canvas'); out.width = out.height = BIG; const o = out.getContext('2d')!;
  const back = o.createRadialGradient(BIG * 0.46, BIG * 0.42, BIG * 0.05, BIG / 2, BIG / 2, BIG * 0.74);
  back.addColorStop(0, `hsl(${hue} ${sat}% 30%)`); back.addColorStop(0.55, `hsl(${hue} ${sat}% 15%)`); back.addColorStop(1, `hsl(${hue} ${sat * 0.8}% 5%)`);
  o.fillStyle = back; o.fillRect(0, 0, BIG, BIG);
  seed = 7; o.lineCap = 'round';
  for (let k = 0; k < 90; k++) { // (strokes, all leaning one way)
    const x = rnd() * BIG, y = rnd() * BIG, l = 20 + rnd() * 70; o.lineWidth = 5 + rnd() * 16;
    o.strokeStyle = rnd() < 0.5 ? `hsl(${hue} ${sat}% 45% / 0.05)` : 'rgb(0 0 0 / 0.09)';
    o.beginPath(); o.moveTo(x, y); o.quadraticCurveTo(x + l * 0.5, y - l * 0.2, x + l, y - l * 0.7); o.stroke();
  }
  o.shadowColor = 'rgb(0 0 0 / 0.75)'; o.shadowBlur = BIG * 0.05; o.shadowOffsetX = BIG * 0.015; o.shadowOffsetY = BIG * 0.025;
  o.filter = `brightness(${lift})`; o.drawImage(piece, 0, 0, BIG, BIG);
  const fin = document.createElement('canvas'); fin.width = fin.height = S; const e = fin.getContext('2d')!; e.imageSmoothingQuality = 'high'; e.drawImage(out, 0, 0, S, S);
  return fin.toDataURL('image/png');
}
/** What's drawn, its broad flat faces given a painter's marks, for close up they're bare: mottled light and dark, worn and scratched, its outline darker. */
let marks: HTMLCanvasElement | undefined;
function handled(marked = 0.8): HTMLCanvasElement {
  const make = () => { const c = document.createElement('canvas'); c.width = c.height = BIG; return c; };
  if (!marks) {
    marks = make(); const m = marks.getContext('2d')!; m.fillStyle = 'rgb(128 128 128)'; m.fillRect(0, 0, BIG, BIG); seed = 11; m.lineCap = 'round';
    for (const [n, r, a] of [[60, 60, 0.12], [260, 26, 0.13], [900, 9, 0.16]]) for (let k = 0; k < n; k++) { // (blots, from broad to small)
      const x = rnd() * BIG, y = rnd() * BIG, q = r * (0.5 + rnd()), c = rnd() < 0.5 ? 255 : 0, f = m.createRadialGradient(x, y, 0, x, y, q); f.addColorStop(0, `rgb(${c} ${c} ${c} / ${a})`); f.addColorStop(1, `rgb(${c} ${c} ${c} / 0)`); m.fillStyle = f; m.fillRect(x - q, y - q, q * 2, q * 2);
    }
    for (let k = 0; k < 170; k++) { // (nicks and scratches, each with its lit lip)
      const x = rnd() * BIG, y = rnd() * BIG, l = 8 + rnd() * 34, t = 0.6 + (rnd() - 0.5) * 1.1, dx = Math.cos(t) * l, dy = -Math.sin(t) * l; m.lineWidth = 1.2 + rnd() * 2.2;
      for (const [c, off, a] of [[0, 0, 0.3], [255, 2, 0.28]]) { m.strokeStyle = `rgb(${c} ${c} ${c} / ${a})`; m.beginPath(); m.moveTo(x + off, y + off); m.lineTo(x + dx + off, y + dy + off); m.stroke(); }
    }
  }
  const out = make(), o = out.getContext('2d')!, edge = make(), e = edge.getContext('2d')!;
  o.drawImage(canvas, 0, 0, BIG, BIG); o.globalCompositeOperation = 'overlay'; o.globalAlpha = marked; o.drawImage(marks, 0, 0); o.globalAlpha = 1;
  e.fillStyle = '#000'; e.fillRect(0, 0, BIG, BIG); e.globalCompositeOperation = 'destination-out'; e.drawImage(canvas, 0, 0, BIG, BIG); // (all but the piece, whose shadow falls inward)
  o.globalCompositeOperation = 'source-over'; o.shadowColor = 'rgb(0 0 0 / 0.8)'; o.shadowBlur = BIG * 0.03; o.drawImage(edge, 0, 0); o.shadowColor = 'transparent';
  o.globalCompositeOperation = 'destination-in'; o.drawImage(canvas, 0, 0, BIG, BIG);
  return out;
}
/** Draw what's in `scene` filling the frame, looked at from straight ahead. `fill`: how much of it the piece takes (over 1, it's cropped,
 *  `toHead` of the way from its middle to its top right corner), or `just` a square of it: where its middle is, and half its width. */
function frame(scene: THREE.Scene, of: THREE.Object3D, fill = 0.9, dir = new THREE.Vector3(0, 0, 1), toHead: number | [number, number] = 0, side?: THREE.Plane, just?: { at: THREE.Vector3; half: number }, plain = false) {
  of.updateMatrixWorld(true);
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.01, 60), up = new THREE.Vector3(0, 1, 0), pts: THREE.Vector3[] = [], v = new THREE.Vector3();
  cam.position.copy(dir).multiplyScalar(20); cam.up.copy(up); cam.lookAt(0, 0, 0); cam.updateMatrixWorld(true);
  of.traverseVisible(x => {
    const m = x as THREE.Mesh; if (!m.isMesh || (!Array.isArray(m.material) && m.material === HIDDEN)) return;
    const p = m.geometry.getAttribute('position'), idx = m.geometry.getIndex(), put = (i: number) => { m.getVertexPosition(i, v); pts.push(v.clone().applyMatrix4(m.matrixWorld).applyMatrix4(cam.matrixWorldInverse)); };
    if (Array.isArray(m.material)) { for (const gr of m.geometry.groups) if (m.material[gr.materialIndex!] !== HIDDEN) for (let i = gr.start; i < gr.start + gr.count; i++) put(idx ? idx.getX(i) : i); } else for (let i = 0, n = idx ? idx.count : p.count; i < n; i++) put(idx ? idx.getX(i) : i);
  });
  renderer.clippingPlanes = side ? [side] : [];
  const seen = side ? pts.filter(p => side.distanceToPoint(v.copy(p).applyMatrix4(cam.matrixWorld)) > 0) : pts;
  const b = new THREE.Box3().setFromPoints(seen), c = b.getCenter(new THREE.Vector3()), s = b.getSize(new THREE.Vector3()); let half = Math.max(s.x, s.y) / 2 / fill;
  const [tx, ty] = typeof toHead === 'number' ? [toHead, toHead] : toHead; c.x += s.x / 2 * tx; c.y += s.y / 2 * ty; if (just) { c.copy(just.at).applyMatrix4(cam.matrixWorldInverse); half = just.half; }
  cam.left = c.x - half; cam.right = c.x + half; cam.bottom = c.y - half; cam.top = c.y + half; cam.updateProjectionMatrix();
  renderer.setSize(BIG, BIG, false); renderer.toneMappingExposure = 1.55; const tone = renderer.toneMapping; if (plain) renderer.toneMapping = THREE.NoToneMapping; renderer.render(scene, cam); renderer.toneMapping = tone;
}
const GAP = new THREE.MeshBasicMaterial({ color: 0x0b0806 });
const HIDDEN = new THREE.MeshBasicMaterial({ visible: false });

/** Whether a weapon has a picture of its own on it (scripts/arms/forge.py), light and wear and all. */
const pictured = (g: THREE.Object3D) => { let is = false; g.traverse(o => { is ||= ((o as THREE.Mesh).material as THREE.Material | undefined)?.name === PAINTED; }); return is; };
/** Lit as it is in the game by day, near enough: its own picture shows. */
function softly(scene: THREE.Scene) { for (const l of scene.children.filter(o => (o as THREE.Light).isLight)) scene.remove(l); const sun = new THREE.DirectionalLight(0xfff4e0, 1.5); sun.position.set(-3, 5, 6); scene.add(new THREE.AmbientLight(0xffffff, 2.0), sun); }
/** One of our weapons (public/models/props/gw_<name>), laid from the bottom left to the top right, close up as WoW's icons are (src/gearArms.ts). */
async function weaponIcon(name: string): Promise<string> {
  await ready;
  const kind = kindOf(name); if (!kind) throw new Error(`${name} is in none of the game's lists of weapons (src/gearArms.ts)`);
  const g = await propGroup(`gw_${name}`), scene = new THREE.Scene(), turn = new THREE.Group(), e = TURN[kind]; lights(scene, 1.1); ours(g);
  turn.add(g); scene.add(turn); g.rotation.x = e[0]; g.rotation.y = e[1]; turn.rotation.z = e[2]; if (kind === 'sword' || kind === 'dagger') turn.scale.x = kind === 'sword' ? 1.35 : 1.25; // (blades broader for their length than they are, as WoW's icons draw them, or they're a sliver)
  const p = pictured(g); if (p) softly(scene); frame(scene, turn, 1, undefined, 0, undefined, aim(turn, kind), p);
  return paint(undefined, handled(p ? 0.15 : 0.8)); // (painted already)
}
/** The same, whole and lying flat on nothing, to set beside WoW's own model of it (scripts/item-icons.mjs, FLAT=<dir>). */
async function weaponFlat(name: string): Promise<string> {
  await ready;
  const kind = kindOf(name), g = await propGroup(`gw_${name}`), scene = new THREE.Scene(), turn = new THREE.Group(); lights(scene, 1.1); ours(g);
  turn.add(g); scene.add(turn); if (kind === 'bow') g.rotation.x = Math.PI / 2; else if (kind === 'gun' || kind === 'crossbow') { g.rotation.y = Math.PI / 2; } else if (kind === 'fist') turn.rotation.z = Math.PI; else if (!['shield', 'orb', 'quiver'].includes(kind)) turn.rotation.z = -Math.PI / 2;
  const p = pictured(g); if (p) softly(scene); frame(scene, turn, 0.94, undefined, 0, undefined, undefined, p); return canvas.toDataURL('image/png');
}
/** The models' hands are closed blocks, which on their own read as nothing, so a glove's picture gets a loose fist's fingers and thumb,
 *  in the glove's own colour, size and stuff (`hard`: plate, its joints squarer). Gives back what puts them away. */
function fingers(root: THREE.Object3D, hard: boolean): () => void {
  root.updateMatrixWorld(true);
  const added: THREE.Object3D[] = [], v = new THREE.Vector3(), arms: THREE.SkinnedMesh[] = [];
  root.traverseVisible(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh && [m.material].flat().some(x => x !== HIDDEN)) arms.push(m); });
  for (const side of ['l', 'r']) {
    let best: { m: THREE.SkinnedMesh; bone: THREE.Bone; at: number[]; w: number; y: number; z: number } | undefined;
    for (const m of arms) {
      const i = m.skeleton.bones.findIndex(b => b.name === `hand${side}`), W = m.geometry.getAttribute('skinWeight'), I = m.geometry.getAttribute('skinIndex'), at: number[] = [], box = new THREE.Box3(); if (i < 0) continue;
      const bone = m.skeleton.bones[i], inv = bone.matrixWorld.clone().invert();
      for (let k = 0; k < W.count; k++) {
        let b = 0; for (let j = 1; j < 4; j++) if (W.getComponent(k, j) > W.getComponent(k, b)) b = j;
        if (I.getComponent(k, b) !== i || matAt(m, k) === HIDDEN) continue;
        m.getVertexPosition(k, v); box.expandByPoint(v.applyMatrix4(m.matrixWorld).applyMatrix4(inv)); if (v.y > 0.02) at.push(k);
      }
      if (at.length > (best?.at.length ?? 0)) best = { m, bone, at, w: Math.min(box.max.x, 0.13), y: Math.min(box.max.y, 0.19), z: Math.min(box.max.z, 0.12) };
    }
    if (!best) continue;
    // (its commonest colour: the spot on the atlas most of it is painted from)
    const uv = best.m.geometry.getAttribute('uv'), seen = new Map<string, number[]>();
    for (const k of best.at) { const key = `${uv.getX(k).toFixed(2)},${(uv.getY(k) * 4).toFixed(0)}`; seen.set(key, [...seen.get(key) ?? [], k]); }
    const from = [...seen.values()].sort((p, q) => q.length - p.length)[0], k0 = from[from.length >> 1], mat = matAt(best.m, k0)!, { w, y, z } = best, s = side === 'l' ? 1 : -1;
    /** One joint of a finger: a block with its edges worn round, from `a` to `b`, `wide` across and `deep` through, its end a little narrower. */
    const joint = (a: number[], b: number[], wide: number, deep: number, stuff = mat) => {
      const from = new THREE.Vector3(...a), to = new THREE.Vector3(...b), along = to.clone().sub(from), long = along.length(), g = new RoundedBoxGeometry(wide, long + deep * 0.5, deep, 4, Math.min(wide, deep) * (hard ? 0.3 : 0.42)), p = g.getAttribute('position');
      for (let i = 0; i < p.count; i++) { const k = 1 - 0.14 * (p.getY(i) / long + 0.5); p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); }
      for (const [name, a] of Object.entries(best!.m.geometry.attributes)) if (!['position', 'normal', 'skinIndex', 'skinWeight'].includes(name)) {
        const out = new Float32Array(p.count * a.itemSize); for (let i = 0; i < p.count; i++) for (let j = 0; j < a.itemSize; j++) out[i * a.itemSize + j] = a.getComponent(k0, j);
        g.setAttribute(name, new THREE.BufferAttribute(out, a.itemSize));
      }
      const mesh = new THREE.Mesh(g, stuff), across = new THREE.Vector3(1, 0, 0), up = along.normalize(), out = across.clone().cross(up).normalize(); across.copy(up).cross(out);
      mesh.matrixAutoUpdate = false; mesh.matrix.makeBasis(across, up, out).setPosition(from.add(to).multiplyScalar(0.5)); mesh.frustumCulled = false; best!.bone.add(mesh); added.push(mesh);
    };
    // (a loose fist, as WoW's: four fingers side by side over a dark gap, bent at the knuckle and again at the joint, and the thumb folded along the first)
    const wide = w * 0.56, deep = w * 0.56, top = z * 0.34;
    for (let i = 0; i < 4; i++) {
      const x = (i - 1.5) * w * 0.53, n = s > 0 ? i : 3 - i, L = w * [0.92, 1, 0.94, 0.8][n], k = y - w * [0.22, 0.12, 0.2, 0.36][n];
      joint([x, k - L * 0.15, top - L * 0.08], [x, k + L * 0.72, top - L * 0.3], wide, deep);
      joint([x, k + L * 0.8, top - L * 0.42], [x, k + L * 0.72, top - L * 1.15], wide * 0.96, deep * 0.94);
      joint([x, k + L * 0.6, top - L * 1.3], [x, k, top - L * 1.35], wide * 0.92, deep * 0.9);
    }
    joint([0, y - w * 0.5, top - w * 0.3], [0, y + w * 0.35, top - w * 0.5], w * 1.6, w * 0.4, GAP);
    joint([-s * w * 0.85, y - w * 0.95, top - w * 0.75], [-s * w * 1.18, y - w * 0.3, top - w * 0.85], wide * 1.1, deep * 1.1);
    joint([-s * w * 1.2, y - w * 0.2, top - w * 0.9], [-s * w * 0.95, y + w * 0.3, top - w * 1.05], wide * 1.02, deep);
  }
  return () => { for (const a of added) { a.removeFromParent(); (a as THREE.Mesh).geometry.dispose(); } };
}
/** What a corner of a mesh is made of, whichever of its groups it's in. */
function matAt(m: THREE.Mesh, k: number): THREE.Material | undefined {
  if (!Array.isArray(m.material)) return m.material;
  const idx = m.geometry.getIndex();
  let of = cornerOf.get(m.geometry);
  if (!of) { of = new Map(); for (const g of m.geometry.groups) for (let i = g.start; i < g.start + g.count; i++) of.set(idx ? idx.getX(i) : i, g.materialIndex!); cornerOf.set(m.geometry, of); }
  return m.material[of.get(k) ?? 0];
}
const cornerOf = new WeakMap<THREE.BufferGeometry, Map<number, number>>();
/** The colours of whatever shows, as painted (no light or shade), commonest first and none too like another. */
function colours(show: THREE.Object3D): [number, number, number][] {
  const scene = new THREE.Scene(), was = show.parent, tone = renderer.toneMapping; scene.add(new THREE.AmbientLight(0xffffff, Math.PI), show); renderer.toneMapping = THREE.NoToneMapping;
  frame(scene, show, 0.95); renderer.toneMapping = tone; was?.add(show);
  const small = Object.assign(document.createElement('canvas'), { width: S, height: S }), g = small.getContext('2d', { willReadFrequently: true })!; g.drawImage(canvas, 0, 0, S, S);
  const px = g.getImageData(0, 0, S, S).data, bins: { n: number; c: [number, number, number] }[] = [];
  for (let k = 0; k < px.length; k += 4) {
    if (px[k + 3] < 250) continue;
    const b = bins.find(b => Math.hypot(b.c[0] - px[k], b.c[1] - px[k + 1], b.c[2] - px[k + 2]) < 42);
    const n = k < px.length / 2 ? 4 : 1; // (its upper half says most of what the whole is made of)
    if (b) { b.n += n; for (let j = 0; j < 3; j++) b.c[j] += (px[k + j] - b.c[j]) * n / b.n; } else bins.push({ n, c: [px[k], px[k + 1], px[k + 2]] });
  }
  const all = bins.reduce((n, b) => n + b.n, 0); return bins.filter(b => b.n > all * 0.025).sort((a, b) => b.n - a.n).map(b => b.c);
}
/** What's made round the set's own pieces, as WoW draws it: leg armour as a pair of trousers (gearTrousers.ts), boots as one boot (gearBoots.ts), a chest empty, with its shoulders (gearChests.ts), in the colours of what `meshes` show of it. */
function madeIcon(slot: 'legs' | 'feet' | 'chest', root: THREE.Object3D, meshes: THREE.Mesh[], stuff: Stuff, waist: Waist): string {
  const yaw = root.rotation.y, tilt = root.parent!.rotation.z; root.rotation.y = 0; root.parent!.rotation.z = 0; root.parent!.updateMatrixWorld(true);
  const worn: Worn[] = meshes.filter(m => shown(m) && !m.userData.shell).map(m => ({ m, shows: k => matAt(m, k) !== HIDDEN, bare: /_(Leg(Left|Right)|Body)/.test(m.name + m.parent?.name) }));
  const inks = (bare: boolean) => { const some = worn.filter(w => w.bare === bare); if (!some.length) return []; const off = worn.filter(w => w.bare !== bare).map(w => [w.m, w.m.material] as const); for (const [m] of off) m.material = HIDDEN; const got = colours(root); for (const [m, mat] of off) m.material = mat; return got; };
  seed = 7; const all = { set: inks(false), leg: inks(true) }, top = slot === 'chest' ? chest(worn, stuff, all, rnd) : undefined, t = top?.chest ?? (slot === 'legs' ? trousers(worn, stuff, waist, all, rnd) : boot(worn, stuff, all, rnd)), scene = new THREE.Scene(), turn = new THREE.Group(), metal = stuff === 'plate' || stuff === 'mail'; lights(scene, 1.05); turn.add(t); scene.add(turn);
  // (as WoW's: the waist to the knee, filling the picture, armour turned a little; a boot from its outside, toe to the left)
  if (slot === 'legs') turn.rotation.set(0, metal ? 0.42 : 0.2, metal ? -0.12 : 0); else turn.rotation.y = top ? 0.22 : worn.some(w => !w.bare) && tailored(worn) ? -1.3 : -1.1;
  turn.updateMatrixWorld(true);
  frame(scene, turn, slot === 'legs' ? 1.38 : 0.98, new THREE.Vector3(0, 0.2, 1).normalize(), slot === 'legs' ? [0, 0.3] : 0, undefined, top && { at: top.at.applyMatrix4(turn.matrixWorld), half: top.half });
  const pic = paint(); root.rotation.y = yaw; root.parent!.rotation.z = tilt;
  t.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh) m.geometry.dispose(); }); return pic;
}
/** The square of a belt that WoW's pictures show: close on its front, whatever hangs from it. */
function buckle(root: THREE.Object3D, belt: THREE.Mesh[]): { at: THREE.Vector3; half: number } {
  const back = root.matrixWorld.clone().invert(), pts: THREE.Vector3[] = []; for (const m of belt) for (let k = 0; k < m.geometry.getAttribute('position').count; k++) if (matAt(m, k) !== HIDDEN) pts.push(m.getVertexPosition(k, new THREE.Vector3()).applyMatrix4(m.matrixWorld).applyMatrix4(back));
  const b = new THREE.Box3().setFromPoints(pts), behind = new THREE.Box3().setFromPoints(pts.filter(p => p.z < b.min.z + (b.max.z - b.min.z) * 0.3)), wide = behind.max.x - behind.min.x; // (its back has nothing hung on it, so says how high the band lies)
  if (behind.max.y - behind.min.y > wide * 0.35) return { at: root.localToWorld(new THREE.Vector3((b.min.x + b.max.x) / 2, (b.min.y + b.max.y) / 2, (b.min.z + b.max.z) / 2)), half: wide * 0.6 }; // (one that's all skirt is shown whole)
  return { at: root.localToWorld(new THREE.Vector3((b.min.x + b.max.x) / 2 + wide * 0.06, Math.max((behind.min.y + behind.max.y) / 2, behind.max.y - wide * 0.14), b.max.z)), half: wide * 0.27 };
}
/** Whether any of a mesh is to be drawn. */
const shown = (m: THREE.Mesh) => { for (let p: THREE.Object3D | null = m; p; p = p.parent) if (!p.visible) return false; return [m.material].flat().some(x => x !== HIDDEN); };
/** How each slot's piece is laid in its picture: turned, leant, seen from above (`down`), stretched upwards (`deep`), and how much of the picture it fills (over 1, it's cropped, towards `to`). */
const LAID: Record<string, { yaw: number; lean?: number; down?: number; deep?: number; fill: number; to?: [number, number] }> = {
  head: { yaw: 0.55, fill: 1.02 }, shoulders: { yaw: -0.35, fill: 1.06 }, wrists: { yaw: -0.9, lean: 0.35, down: 0.5, fill: 0.92 },
  hands: { yaw: -1.75, lean: -2.45, down: 0.1, fill: 1.12, to: [-0.12, 0.2] }, waist: { yaw: -0.25, lean: -0.2, down: 0.75, deep: 1.55, fill: 1 },
};
/** A piece of armour as it's worn, the rest of whoever wears it hidden. */
async function armourIcons(cls: ClassId, worn: Spec, race?: RaceId, waist: Waist = 'buttons'): Promise<Record<string, string>> {
  await ready; await request([figureOf(cls, race)]);
  const f = makeFigure(figureOf(cls, race)), items = wornOf(cls, worn), put = () => dress(f, items, 'shield', cls), scene = new THREE.Scene(); lights(scene, 1.05);
  put(); await settle(); put(); await settle();
  f.root.traverse(o => { const m = o as THREE.Mesh; if (/_feet$/.test(m.name) && m.userData.whole) m.geometry = m.userData.whole; }); // (boots cut off at the hem of the robe drawn with them: `underHem`)
  const low = new THREE.DirectionalLight(0xffe8d0, 2.2); low.position.set(-2, -3, 4); scene.add(low); // (up at a glove, whose cuff hangs in its own shade)
  loop(f, 'Idle', 0); f.mixer.update(0.3); const turn = new THREE.Group(); turn.add(f.root); scene.add(turn);
  const mats = f.body.userData.dressing.mats as Partial<Record<GearSlot, THREE.Material>>, own = new Map<THREE.Mesh, THREE.Material | THREE.Material[]>(), out: Record<string, string> = {};
  f.root.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh) { own.set(m, m.material); m.frustumCulled = false; } });
  for (const slot of Object.keys(worn) as GearSlot[]) {
    const setOn = [...own.keys()].some(m => { let on = false; for (let p: THREE.Object3D | null = m; p; p = p.parent) { if (!p.visible) return false; if (p.name.endsWith(`_${slot}`)) on = true; } return on; });
    for (const [m, mat] of own) {
      let set: string | undefined;
      for (let p: THREE.Object3D | null = m; p && !set; p = p.parent) set = /_(head|shoulders|chest|wrists|hands|waist|legs|feet)$/.exec(p.name)?.[1];
      const cape = /_Cape$/.test(m.name) || /_Cape$/.test(m.parent?.name ?? '');
      m.material = set ? (set === slot ? mat : HIDDEN) : cape || (slot === 'shoulders' && setOn) ? HIDDEN : Array.isArray(mat) ? mat.map(x => (x === mats[slot] ? x : HIDDEN)) : mat === mats[slot] ? mat : HIDDEN;
    }
    if (slot === 'legs' || slot === 'feet' || slot === 'chest') { out[slot] = madeIcon(slot, f.root, [...own.keys()], armourType(items[slot]!) ?? 'plate', waist); continue; }
    // (as WoW lays each out: a helm or a shoulder filling the picture, a belt close on its buckle. One glove, bracer and shoulder,
    //  large; chests, leggings and boots: `madeIcon`. A glove is turned knuckles up and to the left, a bracer leant to show its face, a belt drawn as deep as WoW's)
    const at = LAID[slot as string] ?? LAID.head, one = slot === 'shoulders' || slot === 'hands' || slot === 'wrists', { yaw } = at;
    low.visible = slot === 'hands'; f.root.rotation.y = yaw; turn.rotation.z = at.lean ?? 0; turn.scale.set(1, at.deep ?? 1, 1); turn.updateMatrixWorld(true);
    const away = slot === 'hands' ? fingers(f.root, cls === 'knight' || cls === 'paladin' || cls === 'dreadknight') : undefined;
    frame(scene, f.root, at.fill, new THREE.Vector3(0, at.down ?? 0.18, 1).normalize(), at.to ?? 0, one ? new THREE.Plane(new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw))).applyMatrix4(turn.matrixWorld) : undefined, slot === 'waist' ? buckle(f.root, [...own.keys()].filter(shown)) : undefined);
    turn.scale.set(1, 1, 1);
    out[slot] = paint(); away?.();
  }
  for (const [m, mat] of own) m.material = mat;
  freeFigure(f.root);
  return out;
}
/** A hero as a statue is carved from them (scripts/statues.mjs, scripts/blender/capital_stormwind.py): stood by hand, in shares of their height in their own space (x their left,
 *  y up, z the way they face; `[left, right]` for a limb), then every triangle seen of them, and its colour, and where their hands are. Nothing they hold comes with them. */
export interface Stance { arms?: ([number, number, number] | null)[]; elbows?: [number, number, number][]; feet?: ([number, number, number] | null)[]; hips?: [number, number, number]; chest?: [number, number, number]; look?: [number, number, number]; head?: number; cape?: boolean; bald?: boolean }
async function statue(o: Hero, stance: Stance): Promise<{ tall: number; at: number[]; paint: number[]; hands: number[][]; head: number[] }> {
  await ready; await request([figureOf(o.cls, o.race, o.sex)]);
  const f = makeFigure(figureOf(o.cls, o.race, o.sex)), worn = wornOf(o.cls, o.worn), put = () => dress(f, worn, o.style ?? 'two', o.cls);
  put(); await settle(); put(); await settle();
  loop(f, 'Idle', 0); f.mixer.update(0.3); f.root.updateMatrixWorld(true);
  const p = new Poser(f), T = p.T, V = (a: readonly number[]) => new THREE.Vector3(...a as [number, number, number]), soles = p.legs.map(l => p.at(l.c)); p.begin();
  if (stance.hips) p.shift(p.trunk, V(stance.hips).multiplyScalar(T));
  p.legs.forEach((l, i) => { const to = stance.feet?.[i]; p.reach(l, to ? soles[i].clone().add(V(to).multiplyScalar(T)) : soles[i], new THREE.Vector3(i ? -0.25 : 0.25, 0, 1), true); });
  if (stance.chest) p.turn(p.bone('chest') ?? p.bone('spine'), ...stance.chest);
  if (stance.look) p.turn(p.head, ...stance.look);
  p.arms.forEach((l, i) => { const to = stance.arms?.[i]; if (to) p.reach(l, V(to).multiplyScalar(T), V(stance.elbows?.[i] ?? [i ? -1 : 1, -0.6, -0.4])); });
  if (stance.head) p.head!.scale.multiplyScalar(stance.head);
  f.root.updateMatrixWorld(true);
  const inv = f.body.matrixWorld.clone().invert(), out = { tall: T, at: [] as number[], paint: [] as number[], hands: p.arms.map(l => p.at(l.c).toArray()), head: p.at(p.head!).toArray() }, v = new THREE.Vector3(), c = new THREE.Color();
  const read = new Map<THREE.Texture, ImageData>(), pixels = (x: THREE.Texture) => { // (its paint, read back once)
    let d = read.get(x); if (d) return d; const i = x.image as CanvasImageSource & { width: number; height: number }, g = Object.assign(document.createElement('canvas'), { width: Math.min(1024, i.width), height: Math.min(1024, i.height) }), k = g.getContext('2d', { willReadFrequently: true })!;
    k.drawImage(i, 0, 0, g.width, g.height); d = k.getImageData(0, 0, g.width, g.height); read.set(x, d); return d; };
  f.body.traverseVisible(x => {
    const m = x as THREE.Mesh; if (!m.isMesh || m.userData.shell || !stance.cape && (/_Cape$/.test(m.name) || /_Cape$/.test(m.parent?.name ?? ''))) return;
    for (let q: THREE.Object3D | null = m; q; q = q.parent) if (/slot/i.test(q.name)) return;
    const g = m.geometry, idx = g.getIndex(), uv = g.getAttribute('uv'), n = idx ? idx.count : g.getAttribute('position').count, groups = Array.isArray(m.material) ? g.groups : [{ start: 0, count: n, materialIndex: 0 }];
    for (const gr of groups) {
      const mat = (Array.isArray(m.material) ? m.material[gr.materialIndex!] : m.material) as THREE.MeshLambertMaterial; if (!mat?.visible || stance.bald && mat.userData.hair) continue;
      const px = mat.map?.image ? pixels(mat.map) : null;
      for (let i = gr.start; i + 2 < Math.min(n, gr.start + gr.count); i += 3) {
        let U = 0, W = 0; const k = [0, 1, 2].map(j => idx ? idx.getX(i + j) : i + j);
        for (const j of k) { m.getVertexPosition(j, v).applyMatrix4(m.matrixWorld).applyMatrix4(inv); out.at.push(...v.toArray().map(q => Math.round(q * 1e4) / 1e4)); if (uv) { U += uv.getX(j) / 3; W += uv.getY(j) / 3; } }
        c.copy(mat.color).convertLinearToSRGB(); const rgb = [c.r * 255, c.g * 255, c.b * 255];
        if (px && uv) { const X = Math.floor((U - Math.floor(U)) * px.width), Y = Math.floor((W - Math.floor(W)) * px.height), y = mat.map!.flipY ? px.height - 1 - Y : Y; for (let j = 0; j < 3; j++) rgb[j] *= px.data[(y * px.width + X) * 4 + j] / 255; }
        out.paint.push(...rgb.map(Math.round));
      }
    }
  });
  freeFigure(f.root); return out;
}
Object.assign(window, { gear: { hero, weaponIcon, weaponFlat, armourIcons, statue } });
