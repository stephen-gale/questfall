// The sample body (the thread "Make characters look more like WoW"): off the live game, opened as sample.html on the dev server.
import * as THREE from 'three';
import { wornOf, lights, settle, renderer, canvas, ready } from './gearShots';
import { dress, ours } from './ui/gearLook';
import { figureOf, loadGltf, makeFigure, request, type Figure } from './ui/models';
import { Face, TargetFace } from './ui/portrait';
import { propGroup } from './ui/world';
import { paintFigure, figureHeights } from './ui/paint';

export interface Made { root: THREE.Group; mixer: THREE.AnimationMixer; clips: THREE.AnimationClip[]; mesh: THREE.SkinnedMesh; tris: number; bones: Map<string, THREE.Bone>; leg: number }
const files = new Map<string, Promise<[any, Float32Array, Uint32Array, THREE.Texture]>>();
const fetched = (base: string, which: string) => { const k = `${base}/${which}`; let f = files.get(k); if (!f) files.set(k, f = Promise.all([fetch(`${k}.json`).then(r => r.json()), fetch(`${k}.bin`).then(r => r.arrayBuffer()).then(b => new Float32Array(b)), fetch(`${k}.idx`).then(r => r.arrayBuffer()).then(b => new Uint32Array(b)), new THREE.TextureLoader().loadAsync(`${k}.png`)])); return f; };
const shapes = new Map<string, THREE.BufferGeometry>();
export async function made(which: string, base = 'sample'): Promise<Made> {
  const [rig, v, idx, tex] = await fetched(base, which);
  const kay = await loadGltf('models/knight.glb'); kay.scene.updateMatrixWorld(true);
  const at = (n: string) => new THREE.Vector3(...rig.joint[n] as [number, number, number]), bones = new Map<string, THREE.Bone>(), world = new Map<string, THREE.Quaternion>();
  const root = new THREE.Bone(); root.name = 'root'; const parent: Record<string, string> = {};
  for (const n of rig.bones as string[]) { let p = kay.scene.getObjectByName(n)!.parent; while (p && !rig.bones.includes(p.name)) p = p.parent; if (p) parent[n] = p.name; }
  const add = (n: string): THREE.Bone => {
    if (bones.has(n)) return bones.get(n)!;
    const b = new THREE.Bone(); b.name = n; bones.set(n, b);
    const t = rig.turn[n], turn = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().set(t[0][0], t[0][1], t[0][2], 0, t[1][0], t[1][1], t[1][2], 0, t[2][0], t[2][1], t[2][2], 0, 0, 0, 0, 1));
    const q = turn.multiply(kay.scene.getObjectByName(n)!.getWorldQuaternion(new THREE.Quaternion())); world.set(n, q); const p = parent[n];
    if (p) { const pb = add(p), pq = world.get(p)!.clone().invert(); b.position.copy(at(n).sub(at(p)).applyQuaternion(pq)); b.quaternion.copy(pq.multiply(q)); pb.add(b); } else { b.position.copy(at(n)); b.quaternion.copy(q); root.add(b); }
    return b;
  };
  for (const n of rig.bones) add(n);
  const N = rig.verts, had = shapes.get(which), g = had ?? new THREE.BufferGeometry(), cut = (o: number, k: number) => { const a = new Float32Array(N * k); for (let i = 0; i < N; i++) for (let j = 0; j < k; j++) a[i * k + j] = v[i * 16 + o + j]; return new THREE.BufferAttribute(a, k); };
  if (!had) { shapes.set(which, g); g.setAttribute('position', cut(0, 3)); g.setAttribute('normal', cut(3, 3)); g.setAttribute('uv', cut(6, 2)); const si = cut(8, 4); g.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint16Array(si.array), 4)); g.setAttribute('skinWeight', cut(12, 4)); g.setIndex(new THREE.BufferAttribute(idx, 1)); }
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const mesh = new THREE.SkinnedMesh(g, new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85, metalness: 0 })); mesh.frustumCulled = false; mesh.castShadow = true;
  const body = new THREE.Group(); body.add(root, mesh); body.updateMatrixWorld(true);
  mesh.bind(new THREE.Skeleton((rig.bones as string[]).map(n => bones.get(n)!)));
  // The game's own clips: every turn as it is, only his hips' rise and fall drawn to his longer legs.
  const clips = kay.animations.map(c => { const d = c.clone(); d.tracks = d.tracks.filter(t => bones.has(t.name.split('.')[0]) && (/quaternion$/.test(t.name) || t.name === 'hips.position')).map(t => {
    const u = t.clone(); if (/position$/.test(u.name)) { const r = kay.scene.getObjectByName('hips')!.position, h = at('hips'); u.values = u.values.slice(); for (let i = 0; i < u.values.length; i += 3) { u.values[i] = h.x + (u.values[i] - r.x) * rig.leg; u.values[i + 1] = h.y + (u.values[i + 1] - r.y) * rig.leg; u.values[i + 2] = h.z + (u.values[i + 2] - r.z) * rig.leg; } } return u; }); for (const t of d.tracks) if (/^upperarm/.test(t.name)) { const by = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), (/^upperarml/.test(t.name) ? -1 : 1) * 0.24), q = new THREE.Quaternion(); t.values = t.values.slice(); for (let i = 0; i < t.values.length; i += 4) q.fromArray(t.values, i).premultiply(by).toArray(t.values, i); } return d; });
  const out = new THREE.Group(); out.add(body); return { root: out, mixer: new THREE.AnimationMixer(body), clips, mesh, tris: rig.tris, bones, leg: rig.leg };
}
export async function hold(m: Made, main?: string, off?: string, k = 1) {
  const kay = await loadGltf('models/knight.glb');
  if (main) { const p = await propGroup(main); p.applyMatrix4(new THREE.Matrix4().makeRotationY(Math.PI)); p.scale.multiplyScalar(k); ours(p); m.bones.get('handslotr')!.add(p); }
  if (off) { const p = await propGroup(off), at = kay.scene.getObjectByName('Round_Shield')!, h = new THREE.Group(); p.applyMatrix4(new THREE.Matrix4().makeRotationZ(-Math.PI / 2)); p.scale.multiplyScalar(1.7 * k); ours(p); h.position.copy(at.position).multiplyScalar(k); h.quaternion.copy(at.quaternion); h.add(p); m.bones.get('handslotl')!.add(h); }
}
/** One of them as the game's own kind of figure. */
export async function figure(which: string, main?: string, off?: string, tall = 1.9): Promise<Figure> {
  const m = await made(which); await hold(m, main, off, 0.6);
  figureHeights(m.root); const mat = m.mesh.material as THREE.MeshStandardMaterial; mat.emissive = new THREE.Color(0, 0, 0); paintFigure(mat);
  const body = m.root.children[0], actions: Record<string, THREE.AnimationAction> = {}; for (const c of m.clips) actions[c.name] = m.mixer.clipAction(c);
  const root = new THREE.Group(); root.add(body); body.userData.hips = m.leg;
  return { root, body, tall, key: `sample_${which}` as Figure['key'], mixer: m.mixer, actions, current: null, materials: [mat], upper: null, reach: 1.6 };
}
type Enemy = { type: string; pos: { x: number; z: number } }; type EnemyView = { fig: Figure };
interface Seen { player: Figure; enemies: Map<number, EnemyView>; addEnemy(e: Enemy): EnemyView }
/** Put him in the running game (#autotest's __view) in the player's place, with his portrait. */
export async function swap(which: string, main?: string, off?: string) {
  const view = (window as unknown as { __view: Seen }).__view, old = view.player, fig = await figure(which, main, off);
  fig.root.position.copy(old.root.position); fig.root.rotation.copy(old.root.rotation); old.root.parent!.add(fig.root); old.root.removeFromParent(); view.player = { ...old, ...fig };
  const face = await figure(which); // (the HUD's portrait: every Face draws him from now on)
  let done: unknown = null; const P = Face.prototype as unknown as { tick(): void }, own = plainTick ??= P.tick;
  P.tick = function (this: any) {
    if (this.fig && this.fig !== done && this.renderer) { if (!done || this.fig.key !== face.key) { this.scene.remove(this.fig.root); this.fig = done = face; still(face); this.scene.add(face.root); const h = face.root.getObjectByName('head')!.getWorldPosition(new THREE.Vector3()); this.camera.position.set(h.x + 0.06, h.y + 0.13, h.z + 1.32); this.camera.lookAt(h.x, h.y + 0.075, h.z); this.left = 8; this.acc = 1; } }
    own.call(this);
  };
  return Object.keys(fig.actions).length;
}
let plainTick: (() => void) | null = null;
function still(f: Figure) { f.root.rotation.y = 0.35; f.actions.Idle.play(); f.mixer.update(0.01); f.root.updateMatrixWorld(true); }
/** Every mob of these kinds drawn as `which` (the target's portrait too), those there and those to come: `n` made ready. */
export async function mobs(kinds: string[], which: string, main?: string, off?: string, n = 14) {
  const view = (window as unknown as { __view: Seen }).__view, game = (window as unknown as { __game: () => { player: { pos: { x: number; z: number } }; enemies: (Enemy & { id: number })[] } }).__game, spare = await Promise.all(Array.from({ length: n }, () => figure(which, main, off))), face = await figure(which);
  let short = 0; (window as unknown as { __short: unknown }).__short = () => short;
  const wear = (v: EnemyView) => { const f = spare.pop(); if (!f) { short++; return; } void figure(which, main, off).then(o => spare.push(o)); const root = v.fig.root; root.remove(v.fig.body); root.add(f.body); Object.assign(v.fig, { ...f, root, reach: v.fig.reach }); };
  const near = (e: Enemy) => { const p = game().player.pos; return Math.hypot(e.pos.x - p.x, e.pos.z - p.z) < 38; }; // (the zone's others as they were: they're out of sight)
  for (const e of game().enemies) { const v = view.enemies.get(e.id); if (v && kinds.includes(e.type) && near(e)) wear(v); }
  const add = view.addEnemy; view.addEnemy = function (e) { const v = add.call(this, e); if (kinds.includes(e.type) && near(e)) wear(v); return v; };
  const show = TargetFace.prototype.show; TargetFace.prototype.show = function (key, make, idle) { show.call(this, key, kinds.includes(key.split('|')[0]) ? () => face : make, idle); };
  return spare.length;
}
/** The Character screen's figure, as him (standing still). */
export async function doll(which: string, main?: string, off?: string) {
  const d = (window as unknown as { __dollFig: Figure }).__dollFig, f = await figure(which, main, off), tall = new THREE.Box3().setFromObject(d.body, true).getSize(new THREE.Vector3()).y; f.actions.Idle.play(); f.mixer.setTime(0.4);
  d.root.remove(d.body); d.root.add(f.body); f.body.scale.setScalar(tall / 1.95); return tall;
}
interface Shot { key?: Figure['key']; which?: string; today?: Parameters<typeof wornOf>[1]; clip?: string; t?: number; yaw?: number; w?: number; h?: number; bg?: string; at?: number; size?: number; pitch?: number; main?: string; off?: string; k?: number; tall?: number; x?: number }
async function shot(o: Shot) {
  await ready; const scene = new THREE.Scene(); lights(scene); scene.background = new THREE.Color(o.bg ?? '#55606e'); let root: THREE.Object3D;
  if (o.which) { const m = await made(o.which); await hold(m, o.main, o.off, o.k); const c = m.clips.find(c => c.name === (o.clip ?? 'Idle')); if (o.clip !== 'bind' && c) { m.mixer.clipAction(c).play(); m.mixer.setTime((o.t ?? 0.3) * c.duration); } root = m.root; }
  else if (o.key) { await request([o.key]); const f = makeFigure(o.key), a = f.actions[o.clip ?? 'Idle']; a.play(); f.mixer.setTime(0.4); root = f.root; }
  else { await request([figureOf('knight')]); const f = makeFigure(figureOf('knight')), worn = wornOf('knight', o.today ?? {}); dress(f, worn, 'shield', 'knight'); await settle(); dress(f, worn, 'shield', 'knight'); await settle(); const a = f.actions[o.clip ?? 'Idle']; a.reset().play(); f.mixer.setTime((o.t ?? 0.3) * a.getClip().duration); root = f.root; if (o.tall) root.scale.setScalar(o.tall); }
  root.rotation.y = o.yaw ?? 0.45; scene.add(root); const w = o.w ?? 420, h = o.h ?? 640, cam = new THREE.PerspectiveCamera(20, w / h, 0.1, 60), at = o.at ?? 0.98, d = (o.size ?? 2.15) / 2 / Math.tan(THREE.MathUtils.degToRad(10)), p = o.pitch ?? 0.06;
  cam.position.set(o.x ?? 0, at + d * Math.sin(p), d * Math.cos(p)); cam.lookAt(o.x ?? 0, at, 0); renderer.setSize(w, h, false); renderer.toneMappingExposure = 1.2; renderer.render(scene, cam); return canvas.toDataURL('image/png');
}
async function clipNames() { return (await made('bare')).clips.map(c => c.name); }
Object.assign(window, { sample: { shot, clipNames, swap, mobs, doll } });
