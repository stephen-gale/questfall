// The sample body (the thread "Make characters look more like WoW"): off the live game, opened as sample.html on the dev server.
import * as THREE from 'three';
import { wornOf, lights, settle, renderer, canvas, ready } from './gearShots';
import { dress, ours } from './ui/gearLook';
import { figureOf, loadGltf, loop, makeFigure, request } from './ui/models';
import { propGroup } from './ui/world';
import { paintFigure, figureHeights } from './ui/paint';

export interface Made { root: THREE.Group; mixer: THREE.AnimationMixer; clips: THREE.AnimationClip[]; mesh: THREE.SkinnedMesh; tris: number; bones: Map<string, THREE.Bone> }
export async function made(which: string, base = 'sample'): Promise<Made> {
  const rig = await (await fetch(`${base}/${which}.json`)).json(), v = new Float32Array(await (await fetch(`${base}/${which}.bin`)).arrayBuffer()), idx = new Uint32Array(await (await fetch(`${base}/${which}.idx`)).arrayBuffer());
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
  const N = rig.verts, g = new THREE.BufferGeometry(), cut = (o: number, k: number) => { const a = new Float32Array(N * k); for (let i = 0; i < N; i++) for (let j = 0; j < k; j++) a[i * k + j] = v[i * 16 + o + j]; return new THREE.BufferAttribute(a, k); };
  g.setAttribute('position', cut(0, 3)); g.setAttribute('normal', cut(3, 3)); g.setAttribute('uv', cut(6, 2)); const si = cut(8, 4); g.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint16Array(si.array), 4)); g.setAttribute('skinWeight', cut(12, 4)); g.setIndex(new THREE.BufferAttribute(idx, 1));
  const tex = await new THREE.TextureLoader().loadAsync(`${base}/${which}.png`); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const mesh = new THREE.SkinnedMesh(g, new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85, metalness: 0 })); mesh.frustumCulled = false; mesh.castShadow = true;
  const body = new THREE.Group(); body.add(root, mesh); body.updateMatrixWorld(true);
  mesh.bind(new THREE.Skeleton((rig.bones as string[]).map(n => bones.get(n)!)));
  // The game's own clips: every turn as it is, only his hips' rise and fall drawn to his longer legs.
  const clips = kay.animations.map(c => { const d = c.clone(); d.tracks = d.tracks.filter(t => bones.has(t.name.split('.')[0]) && (/quaternion$/.test(t.name) || t.name === 'hips.position')).map(t => {
    const u = t.clone(); if (/position$/.test(u.name)) { const r = kay.scene.getObjectByName('hips')!.position, h = at('hips'); u.values = u.values.slice(); for (let i = 0; i < u.values.length; i += 3) { u.values[i] = h.x + (u.values[i] - r.x) * rig.leg; u.values[i + 1] = h.y + (u.values[i + 1] - r.y) * rig.leg; u.values[i + 2] = h.z + (u.values[i + 2] - r.z) * rig.leg; } } return u; }); for (const t of d.tracks) if (/^upperarm/.test(t.name)) { const by = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), (/^upperarml/.test(t.name) ? -1 : 1) * 0.24), q = new THREE.Quaternion(); t.values = t.values.slice(); for (let i = 0; i < t.values.length; i += 4) q.fromArray(t.values, i).premultiply(by).toArray(t.values, i); } return d; });
  const out = new THREE.Group(); out.add(body); return { root: out, mixer: new THREE.AnimationMixer(body), clips, mesh, tris: rig.tris, bones };
}
export async function hold(m: Made, main?: string, off?: string, k = 1) {
  const kay = await loadGltf('models/knight.glb');
  if (main) { const p = await propGroup(main); p.applyMatrix4(new THREE.Matrix4().makeRotationY(Math.PI)); p.scale.multiplyScalar(k); ours(p); m.bones.get('handslotr')!.add(p); }
  if (off) { const p = await propGroup(off), at = kay.scene.getObjectByName('Round_Shield')!, h = new THREE.Group(); p.applyMatrix4(new THREE.Matrix4().makeRotationZ(-Math.PI / 2)); p.scale.multiplyScalar(1.7 * k); ours(p); h.position.copy(at.position).multiplyScalar(k); h.quaternion.copy(at.quaternion); h.add(p); m.bones.get('handslotl')!.add(h); }
}
/** Put him in the running game in the player's place (#autotest's __view), for pictures of him there. */
export async function swap(which: string, main?: string, off?: string) {
  const view = (window as unknown as { __view: { player: any } }).__view, old = view.player, m = await made(which); await hold(m, main, off, 0.6);
  figureHeights(m.root); const mat = m.mesh.material as THREE.MeshStandardMaterial; mat.emissive = new THREE.Color(0, 0, 0); paintFigure(mat);
  const body = m.root.children[0], actions: Record<string, THREE.AnimationAction> = {}; for (const c of m.clips) actions[c.name] = m.mixer.clipAction(c);
  const root = new THREE.Group(); root.add(body); root.position.copy(old.root.position); root.rotation.copy(old.root.rotation); old.root.parent.add(root); old.root.removeFromParent();
  view.player = { ...old, root, body, tall: 1.9, mixer: m.mixer, actions, current: null, materials: [mat], upper: null }; return Object.keys(actions).length;
}
interface Shot { which?: string; today?: Parameters<typeof wornOf>[1]; clip?: string; t?: number; yaw?: number; w?: number; h?: number; bg?: string; at?: number; size?: number; pitch?: number; main?: string; off?: string; k?: number; tall?: number; x?: number }
async function shot(o: Shot) {
  await ready; const scene = new THREE.Scene(); lights(scene); scene.background = new THREE.Color(o.bg ?? '#55606e'); let root: THREE.Object3D;
  if (o.which) { const m = await made(o.which); await hold(m, o.main, o.off, o.k); const c = m.clips.find(c => c.name === (o.clip ?? 'Idle')); if (o.clip !== 'bind' && c) { m.mixer.clipAction(c).play(); m.mixer.setTime((o.t ?? 0.3) * c.duration); } root = m.root; }
  else { await request([figureOf('knight')]); const f = makeFigure(figureOf('knight')), worn = wornOf('knight', o.today ?? {}); dress(f, worn, 'shield', 'knight'); await settle(); dress(f, worn, 'shield', 'knight'); await settle(); const a = f.actions[o.clip ?? 'Idle']; a.reset().play(); f.mixer.setTime((o.t ?? 0.3) * a.getClip().duration); root = f.root; if (o.tall) root.scale.setScalar(o.tall); }
  root.rotation.y = o.yaw ?? 0.45; scene.add(root); const w = o.w ?? 420, h = o.h ?? 640, cam = new THREE.PerspectiveCamera(20, w / h, 0.1, 60), at = o.at ?? 0.98, d = (o.size ?? 2.15) / 2 / Math.tan(THREE.MathUtils.degToRad(10)), p = o.pitch ?? 0.06;
  cam.position.set(o.x ?? 0, at + d * Math.sin(p), d * Math.cos(p)); cam.lookAt(o.x ?? 0, at, 0); renderer.setSize(w, h, false); renderer.toneMappingExposure = 1.2; renderer.render(scene, cam); return canvas.toDataURL('image/png');
}
async function clipNames() { return (await made('bare')).clips.map(c => c.name); }
Object.assign(window, { sample: { shot, clipNames, swap } });
