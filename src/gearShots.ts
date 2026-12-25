// Pictures of gear, drawn with the game's own models and light: a hero dressed in something (`hero`), and the painted
// icons of the bag (`weaponIcon`, `armourIcon`), each a weapon or a piece of armour on a dark painted ground in its own colours, as
// WoW's are. Opened as gear.html on the dev server by scripts/gear-shots.mjs. Not part of the game's build.
import { BOSS_ARMS, bossItem } from './engine/bossLoot';
import * as THREE from 'three';
import { dress, ours } from './ui/gearLook';
import { figureOf, freeFigure, loadModels, loop, makeFigure, request } from './ui/models';
import type { RaceId } from './ui/races';
import { propGroup } from './ui/world';
import { epicItem, type ClassId, type GearSlot, type Item, type SetTier, type Style } from './engine/loot';

export const canvas = document.createElement('canvas');
export const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.setPixelRatio(1);
// (the heroes of the races that a class with no humans is drawn on, besides the human ones)
export const ready = loadModels(import.meta.env.BASE_URL, undefined, [figureOf('archer', 'dwarf'), figureOf('druid', 'nightelf'), figureOf('shaman', 'dwarf')]);

/** A piece by a short name: `slot: [level, weapon or material, id, rarity]` (a green, unless it says), or `t<tier>` for the class's set piece. */
type Spec = Partial<Record<GearSlot, [number, string?, number?, Item['rarity']?] | `t${number}` | `@${string}`>>; // (`@look`: a boss's own, bossLoot.ts)
const KIND: Partial<Record<GearSlot, Item['kind']>> = { main: 'one', off: 'one' };
export function wornOf(cls: ClassId, spec: Spec): Partial<Record<GearSlot, Item>> {
  const worn: Partial<Record<GearSlot, Item>> = {};
  for (const [slot, s] of Object.entries(spec) as [GearSlot, [number, string?, number?, Item['rarity']?] | string][]) {
    const kind = KIND[slot] ?? (slot as Item['kind']);
    if (typeof s === 'string' && s[0] === '@') { worn[slot] = bossItem(BOSS_ARMS.find(a => a.look === s.slice(1))!, cls, 1, { level: 60, set: 2 }); continue; }
    if (typeof s === 'string') { worn[slot] = epicItem(cls, kind, 1, +s.slice(1) as SetTier); continue; }
    const it = { id: s[2] ?? 0, kind, name: 'x', level: s[0], rarity: s[3] ?? 'green', suffixes: [], stats: {} } as unknown as Item;
    if (['main', 'off', 'two', 'ranged'].includes(slot)) it.weapon = s[1] as Item['weapon']; else if (s[1]) it.material = s[1] as Item['material'];
    if (slot === 'quiver' && s[1] === 'orb') { it.kind = 'orb'; delete it.material; }
    worn[slot] = it as Item;
  }
  return worn;
}
export const settle = async () => { // (every texture and model asked for is in)
  let last = -1;
  for (let quiet = 0; quiet < 3;) { await new Promise(r => setTimeout(r, 60)); const n = performance.getEntriesByType('resource').length; quiet = n === last ? quiet + 1 : 0; last = n; }
};
export const lights = (scene: THREE.Scene, k = 1) => {
  scene.add(new THREE.HemisphereLight(0xc8d4e8, 0x2a2016, 1.2 * k));
  const a = new THREE.DirectionalLight(0xffe2bc, 2.8 * k); a.position.set(-2, 4, 4); scene.add(a);
  const b = new THREE.DirectionalLight(0x8ab0ff, 2 * k); b.position.set(3, 2, -3); scene.add(b);
};

export interface Hero { cls: ClassId; race?: RaceId; worn: Spec; style?: Style; yaw?: number; clip?: string; w?: number; h?: number; bg?: string; face?: boolean }
async function hero(o: Hero): Promise<string> {
  await ready; await request([figureOf(o.cls, o.race)]);
  const w = o.w ?? 420, h = o.h ?? 560, scene = new THREE.Scene(); lights(scene);
  if (o.bg) scene.background = new THREE.Color(o.bg);
  const f = makeFigure(figureOf(o.cls, o.race)), worn = wornOf(o.cls, o.worn), put = () => dress(f, worn, o.style ?? 'shield', o.cls);
  put(); await settle(); put(); await settle();
  loop(f, o.clip && f.actions[o.clip] ? o.clip : f.actions.Idle_Combat ? 'Idle_Combat' : 'Idle', 0); f.mixer.update(0.3);
  f.root.rotation.y = o.yaw ?? 0.45; scene.add(f.root);
  const box = new THREE.Box3().setFromObject(f.root, true), size = box.getSize(new THREE.Vector3()), mid = box.getCenter(new THREE.Vector3());
  const cam = new THREE.PerspectiveCamera(26, w / h, 0.1, 50), d = Math.max(size.y, size.x * h / w) * 0.56 / Math.tan(THREE.MathUtils.degToRad(13));
  cam.position.set(mid.x, mid.y + size.y * 0.1, mid.z + d); cam.lookAt(mid);
  if (o.face) { const head = f.body.getObjectByName('head')!.getWorldPosition(new THREE.Vector3()); head.y += size.y * 0.09; cam.position.set(head.x, head.y + 0.1, head.z + d * 0.38); cam.lookAt(head); }
  renderer.setSize(w, h, false); renderer.toneMappingExposure = 1.2; renderer.render(scene, cam);
  const out = canvas.toDataURL('image/png'); freeFigure(f.root);
  return out;
}

// ── Icons ────────────────────────────────────────────────────────────────────────────────────────────────────────
const S = 96, BIG = S * 4; // px (drawn four times the size, then brought down)
let seed = 7;
const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
/** The drawn piece on its painted ground: dark, in the piece's own hue, lighter behind it, with loose brush strokes; a soft shadow under it. */
function paint(ground?: [number, number]): string {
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
  o.filter = `brightness(${lift})`; o.drawImage(canvas, 0, 0, BIG, BIG);
  const fin = document.createElement('canvas'); fin.width = fin.height = S; const e = fin.getContext('2d')!; e.imageSmoothingQuality = 'high'; e.drawImage(out, 0, 0, S, S);
  return fin.toDataURL('image/png');
}
/** Draw what's in `scene` filling the frame, looked at from straight ahead. `fill`: how much of it the piece takes (over 1, it's cropped,
 *  `toHead` of the way from its middle to its top right corner). */
function frame(scene: THREE.Scene, of: THREE.Object3D, fill = 0.9, dir = new THREE.Vector3(0, 0, 1), toHead = 0, side?: THREE.Plane) {
  of.updateMatrixWorld(true);
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.01, 60), up = new THREE.Vector3(0, 1, 0), pts: THREE.Vector3[] = [], v = new THREE.Vector3();
  cam.position.copy(dir).multiplyScalar(20); cam.up.copy(up); cam.lookAt(0, 0, 0); cam.updateMatrixWorld(true);
  of.traverseVisible(x => {
    const m = x as THREE.Mesh; if (!m.isMesh || (!Array.isArray(m.material) && m.material === HIDDEN)) return;
    const p = m.geometry.getAttribute('position'), idx = m.geometry.getIndex(), put = (i: number) => { m.getVertexPosition(i, v); pts.push(v.clone().applyMatrix4(m.matrixWorld).applyMatrix4(cam.matrixWorldInverse)); };
    if (Array.isArray(m.material)) { for (const gr of m.geometry.groups) if (m.material[gr.materialIndex!] !== HIDDEN) for (let i = gr.start; i < gr.start + gr.count; i++) put(idx ? idx.getX(i) : i); } else for (let i = 0; i < p.count; i++) put(i);
  });
  renderer.clippingPlanes = side ? [side] : [];
  const seen = side ? pts.filter(p => side.distanceToPoint(v.copy(p).applyMatrix4(cam.matrixWorld)) > 0) : pts;
  const b = new THREE.Box3().setFromPoints(seen), c = b.getCenter(new THREE.Vector3()), s = b.getSize(new THREE.Vector3()), half = Math.max(s.x, s.y) / 2 / fill;
  c.x += s.x / 2 * toHead; c.y += s.y / 2 * toHead;
  cam.left = c.x - half; cam.right = c.x + half; cam.bottom = c.y - half; cam.top = c.y + half; cam.updateProjectionMatrix();
  renderer.setSize(BIG, BIG, false); renderer.toneMappingExposure = 1.55; renderer.render(scene, cam);
}
const HIDDEN = new THREE.MeshBasicMaterial({ visible: false });

/** One of our weapons (public/models/props/gw_<name>), laid from the bottom left to the top right as WoW's icons are. */
async function weaponIcon(name: string, how: 'long' | 'pole' | 'shield' | 'bow' | 'crossbow' | 'orb' | 'quiver'): Promise<string> {
  await ready;
  const g = await propGroup(`gw_${name}`), scene = new THREE.Scene(), turn = new THREE.Group(); lights(scene, 1.1); ours(g);
  turn.add(g); scene.add(turn);
  const e = { long: [0, 0.35, -Math.PI / 4], pole: [0, 0.35, -Math.PI / 4], bow: [-1.3, 0, Math.PI / 4], shield: [0.05, 0.45, 0], crossbow: [Math.PI / 2 - 0.5, 0, -Math.PI / 4], orb: [0.1, 0.4, 0], quiver: [0, 0.5, -0.5] }[how];
  g.rotation.y = e[1]; g.rotation.x = e[0]; turn.rotation.z = e[2];
  frame(scene, turn, how === 'long' ? 1.02 : how === 'pole' ? 1.75 : 0.9, undefined, how === 'pole' ? 0.42 : 0);
  return paint();
}
/** The models' hands are closed blocks, which on their own read as nothing, so a glove's picture gets fingers and a thumb,
 *  in the glove's own colour, size and stuff. Gives back what puts them away. */
function fingers(root: THREE.Object3D): () => void {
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
    const from = [...seen.values()].sort((p, q) => q.length - p.length)[0], k0 = from[from.length >> 1], mat = matAt(best.m, k0)!, { w, y, z } = best, r = w * 0.31, s = side === 'l' ? 1 : -1;
    const digit = (pts: [number, number, number][], thick: number) => {
      const g = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p))), 8, thick, 9), tip = new THREE.SphereGeometry(thick, 9, 7); tip.translate(...pts[pts.length - 1]);
      for (const part of [g, tip]) {
        for (const [name, a] of Object.entries(best!.m.geometry.attributes)) if (!['position', 'normal', 'skinIndex', 'skinWeight'].includes(name)) {
          const c = part.getAttribute('position').count, out = new Float32Array(c * a.itemSize); for (let i = 0; i < c; i++) for (let j = 0; j < a.itemSize; j++) out[i * a.itemSize + j] = a.getComponent(k0, j);
          part.setAttribute(name, new THREE.BufferAttribute(out, a.itemSize));
        }
        const mesh = new THREE.Mesh(part, mat); mesh.frustumCulled = false; best!.bone.add(mesh); added.push(mesh);
      }
    };
    for (let i = 0; i < 4; i++) { const x = (i - 1.5) * w * 0.55, L = w * [0.85, 1.1, 1.05, 0.7][s > 0 ? i : 3 - i], top = z * 0.35; digit([[x, y - w * 0.5, top], [x * 1.08, y + L * 0.45, top - w * 0.02], [x * 1.14, y + L * 0.85, top - w * 0.3], [x * 1.12, y + L * 1.02, top - w * 0.62]], r); }
    digit([[-s * w * 0.6, y * 0.15, -w * 0.1], [-s * w * 1.35, y * 0.75, -w * 0.12], [-s * w * 1.5, y * 1.35, -w * 0.3]], r * 1.12);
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
/** A piece of armour as it's worn, the rest of whoever wears it hidden. */
async function armourIcons(cls: ClassId, worn: Spec, race?: RaceId): Promise<Record<string, string>> {
  await ready; await request([figureOf(cls, race)]);
  const f = makeFigure(figureOf(cls, race)), items = wornOf(cls, worn), put = () => dress(f, items, 'shield', cls), scene = new THREE.Scene(); lights(scene, 1.05);
  put(); await settle(); put(); await settle();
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
    const yaw = { head: 0.55, shoulders: -0.35, chest: 0.35, wrists: -0.9, hands: -1.5, waist: 0.35, legs: 0.35, feet: 0.7 }[slot as string] ?? 0.4, one = slot === 'shoulders' || slot === 'hands' || slot === 'wrists';
    // (one glove, bracer and shoulder, large; boots and leggings as a pair. A glove is turned knuckles up and to the left, a bracer leant to show its face)
    const lean = { hands: -2.65, wrists: 0.35 }[slot as string] ?? 0, down = { hands: -0.45, wrists: 0.5 }[slot as string] ?? 0.18;
    low.visible = slot === 'hands'; f.root.rotation.y = yaw; turn.rotation.z = lean; turn.updateMatrixWorld(true);
    const away = slot === 'hands' ? fingers(f.root) : undefined;
    frame(scene, f.root, one ? 0.84 : 0.92, new THREE.Vector3(0, down, 1).normalize(), 0, one ? new THREE.Plane(new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw))).applyMatrix4(turn.matrixWorld) : undefined);
    out[slot] = paint(); away?.();
  }
  for (const [m, mat] of own) m.material = mat;
  freeFigure(f.root);
  return out;
}
Object.assign(window, { gear: { hero, weaponIcon, armourIcons } });
