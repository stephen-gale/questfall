// The companions' pictures (public/companions/*.webp): each one's own model at its own proportions, stood in its idle
// clip and turned a little, lit as the paper doll is. Opened as companions.html on the dev server by
// scripts/companion_icons.py, which calls `__shoot(id)` for each. Not part of the game's build.
import * as THREE from 'three';
import { COMPANION_IDS, type CompanionId } from './engine/companions';
import { COMPANION_LOOK, companionFigure } from './ui/companion';
import { loop, request } from './ui/models';

const canvas = document.getElementById('c') as HTMLCanvasElement;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 50);

async function shoot(id: CompanionId) {
  const L = COMPANION_LOOK[id]; await request([L.model]);
  const scene = new THREE.Scene(), { fig, after } = companionFigure(id);
  scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7));
  const key = new THREE.DirectionalLight(0xffe0b8, 2.8); key.position.set(2, 3, 4); scene.add(key);
  const rim = new THREE.DirectionalLight(0x9abcff, 2); rim.position.set(-3, 2.5, -3); scene.add(rim);
  fig.root.rotation.y = 0.6; scene.add(fig.root);
  loop(fig, L.idle, 0); fig.mixer.update(0.3); after(); fig.root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(fig.root, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
  // (Room all round: scripts/companion_icons.py trims it to what's drawn.)
  const r = Math.max(size.y, size.x * 0.88) * 0.85, d = r / Math.tan(THREE.MathUtils.degToRad(12));
  camera.position.set(mid.x, mid.y + d * 0.22, mid.z + d); camera.lookAt(mid);
  await new Promise(f => setTimeout(f, 60)); // (its textures up on the card)
  renderer.render(scene, camera);
  return canvas.toDataURL('image/png');
}
Object.assign(window, { __ids: COMPANION_IDS, __shoot: shoot });
