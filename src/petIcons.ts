// The stable master's pictures of each beast a Hunter can tame (public/pets/looks/*.webp), as the mounts' (mountIcons.ts): pets.html on the dev
// server, opened by scripts/companion_icons.py, which calls `__shoot(id)` for each. `__beside(ids)` stands several in a row, a hero before them,
// at the sizes they have in the game. Not part of the game's build.
import * as THREE from 'three';
import { PET_LOOKS, petLook } from './engine/petLooks';
import { idleClip, petDrawn } from './ui/view';
import { loop, makeFigure, request } from './ui/models';

const canvas = document.getElementById('c') as HTMLCanvasElement;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 120);

const lit = () => {
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7));
  const key = new THREE.DirectionalLight(0xffe0b8, 2.8); key.position.set(2, 3, 4); scene.add(key);
  const rim = new THREE.DirectionalLight(0x9abcff, 2); rim.position.set(-3, 2.5, -3); scene.add(rim);
  return scene;
};
async function figure(id: string, turn = 0.75) {
  const as = petDrawn(petLook(id)!.family, id); await request([as.model]);
  const f = makeFigure(as.model, as.height), idle = idleClip(as.type);
  f.root.rotation.y = turn; loop(f, f.actions[idle] ? idle : Object.keys(f.actions)[0], 0); f.mixer.update(0.3); f.root.updateMatrixWorld(true);
  return f;
}
function frame(scene: THREE.Scene, high: number, wide = 1) {
  scene.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(scene, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
  const d = Math.max(size.y, size.x / wide) * 0.6 / Math.tan(THREE.MathUtils.degToRad(12)) + size.z / 2;
  camera.aspect = wide; camera.updateProjectionMatrix(); camera.position.set(mid.x, mid.y + d * high, mid.z + d); camera.lookAt(mid);
}
async function shoot(id: string, turn?: number, high = 0.22) {
  const scene = lit(); scene.add((await figure(id, turn)).root); frame(scene, high);
  await new Promise(f => setTimeout(f, 60)); // (its textures up on the card)
  renderer.render(scene, camera);
  return canvas.toDataURL('image/png');
}
async function beside(ids: string[]) {
  const scene = lit(); await request(['rogue']);
  const all = [makeFigure('rogue'), ...await Promise.all(ids.map(i => figure(i)))]; let x = 0;
  loop(all[0], 'Idle', 0); all[0].mixer.update(0.2);
  for (const f of all) { f.root.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(f.root, true); f.root.position.x = x - b.min.x; x += b.max.x - b.min.x + 0.15; scene.add(f.root); }
  renderer.setSize(1500, 375); frame(scene, 0.15, 4); await new Promise(f => setTimeout(f, 100)); renderer.render(scene, camera);
  return canvas.toDataURL('image/png');
}
Object.assign(window, { __ids: PET_LOOKS.map(l => l.id), __shoot: shoot, __beside: beside });
