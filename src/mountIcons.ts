// The mounts' pictures (public/mounts/*.webp), as the companions' (companionIcons.ts): mounts.html on the dev server, opened
// by scripts/companion_icons.py, which calls `__shoot(id)` for each. `__shoot(id, rider)` sits a hero on it, for checking
// how they ride. Not part of the game's build.
import * as THREE from 'three';
import { MOUNT_IDS, type MountId } from './engine/mounts';
import { blaze, makeMount, requestMount, sit, strideMount } from './ui/mounts';
import { loop, makeFigure, request, type ModelKey } from './ui/models';

const canvas = document.getElementById('c') as HTMLCanvasElement;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 80);

async function shoot(id: MountId, rider?: ModelKey, turn = 0.75, speed = 0, t = 0.3, high = 0.2, zoom = 2) {
  await requestMount(id);
  const scene = new THREE.Scene(), root = new THREE.Group(), steed = makeMount(id);
  scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7));
  const key = new THREE.DirectionalLight(0xffe0b8, 2.8); key.position.set(2, 3, 4); scene.add(key);
  const rim = new THREE.DirectionalLight(0x9abcff, 2); rim.position.set(-3, 2.5, -3); scene.add(rim);
  root.rotation.y = turn; root.add(steed.fig.root); scene.add(root);
  strideMount(steed, speed); steed.fig.mixer.update(0.25); steed.fig.mixer.update(t);
  if (rider) { await request([rider]); const f = makeFigure(rider); root.add(f.root); f.root.updateMatrixWorld(true); loop(f, 'Sit_Chair_Pose', 0); f.mixer.update(0.1); f.root.add(steed.fig.root); sit(steed, f, f.root); }
  root.updateMatrixWorld(true); blaze(steed, 3); if (steed.blaze?.smoke) steed.blaze.points.visible = false; // (its puffs are smudges, held still)
  const box = new THREE.Box3().setFromObject(root, false), mid = box.getCenter(new THREE.Vector3());
  if (rider) { mid.set(0, 1.6, 0); root.traverse(o => { if (/sword|shield|knife|staff|wand|book/i.test(o.name)) o.visible = false; }); }
  const size = box.getSize(new THREE.Vector3()), r = rider ? zoom : Math.max(size.y, size.x * 0.88) * 0.85, d = r / Math.tan(THREE.MathUtils.degToRad(12));
  camera.position.set(mid.x, mid.y + d * high, mid.z + d); camera.lookAt(mid);
  await new Promise(f => setTimeout(f, 60)); // (its textures up on the card)
  renderer.render(scene, camera);
  return canvas.toDataURL('image/png');
}
Object.assign(window, { __ids: MOUNT_IDS, __shoot: shoot });
