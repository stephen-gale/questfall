// A companion's body turned right round in eight views as WoW's own viewer turns its models, to be set under them (scripts/companions/look.cjs): `__turn(body, coat, clip, share of it)`. Opened as
// companions.html?turn on the dev server. Not part of the game's build.
import * as THREE from 'three';
import { asset } from './ui/asset';
import { loop, makeFigure, request, type ModelKey } from './ui/models';

const W = 400, canvas = document.getElementById('c') as HTMLCanvasElement; canvas.width = W * 8; canvas.height = W;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true }); renderer.setSize(W * 8, W, false); renderer.setScissorTest(true);
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 50);
async function turn(key: string, coat = '', clip = 'Idle', at = 0.2, high = 0.22) {
  await request([key as ModelKey]);
  const scene = new THREE.Scene(), fig = makeFigure(key as ModelKey, 1); scene.background = new THREE.Color(0x59606c);
  if (coat) { const t = await new THREE.TextureLoader().loadAsync(asset(`models/pet-${coat}.webp`)); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; fig.body.traverse(o => { const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial; if (m?.map) { m.map = t; if (m.emissiveMap) m.emissiveMap = t; } }); }
  scene.add(new THREE.HemisphereLight(0xe4ecf8, 0x6a6258, 2.1)); const sun = new THREE.DirectionalLight(0xfff0dc, 2.2), rim = new THREE.DirectionalLight(0xb0c8ff, 0.8); scene.add(sun, rim, fig.root);
  if (!fig.actions[clip]) throw new Error(`no clip ${clip}: ${Object.keys(fig.actions)}`);
  loop(fig, clip, 0); fig.mixer.update(at * fig.actions[clip].getClip().duration); fig.root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(fig.root, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3()), r = Math.max(size.y, Math.hypot(size.x, size.z) * 0.95) * 0.56, d = r / Math.tan(THREE.MathUtils.degToRad(12));
  for (let i = 0; i < 8; i++) {
    const a = i * Math.PI / 4; camera.position.set(mid.x + Math.sin(a) * d, mid.y + d * high, mid.z + Math.cos(a) * d); camera.lookAt(mid);
    sun.position.set(Math.sin(a - 0.5) * 4, 5, Math.cos(a - 0.5) * 4); rim.position.set(Math.sin(a + 2.6) * 4, 3, Math.cos(a + 2.6) * 4);
    renderer.setViewport(i * W, 0, W, W); renderer.setScissor(i * W, 0, W, W); if (!i) await new Promise(f => setTimeout(f, 60)); renderer.render(scene, camera);
  }
  let tris = 0; fig.body.traverse(o => { const g = (o as THREE.Mesh).geometry; if (g?.index) tris += g.index.count / 3; });
  return { png: canvas.toDataURL('image/jpeg', 0.92), tris, clips: Object.keys(fig.actions), size: size.toArray().map(v => +v.toFixed(2)) };
}
Object.assign(window, { __turn: turn });
