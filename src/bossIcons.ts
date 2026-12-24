// The bosses' pictures for the Lore Library (public/bosses/*.webp), as the companions' (companionIcons.ts): bosses.html on the
// dev server, opened by scripts/companion_icons.py bosses, which calls `__shoot(id)` for each (any mob works, `__shoot(id, 0)` head on, `__shoot(id, 0, name)` in a rare's coat). Not part of the game's build.
import * as THREE from 'three';
import { GUARDIAN_IDS, GUARDIANS, type GuardianId } from './engine/guardians';
import { loop, makeFigure, rareModel, request } from './ui/models';
import { enemyModel, idleClip } from './ui/view';

const canvas = document.getElementById('c') as HTMLCanvasElement;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 200);

async function shoot(id: GuardianId, turn = 0.5, rare = '') {
  const [body, height] = enemyModel(id), model = rare ? rareModel(body, rare) : body; await request([model]);
  const scene = new THREE.Scene(), fig = makeFigure(model, height);
  scene.add(new THREE.HemisphereLight(0xdce6f4, 0x3a3024, 1.7));
  const key = new THREE.DirectionalLight(0xffe0b8, 2.8); key.position.set(2, 3, 4); scene.add(key);
  const rim = new THREE.DirectionalLight(0x9abcff, 2); rim.position.set(-3, 2.5, -3); scene.add(rim);
  fig.root.rotation.y = turn; scene.add(fig.root);
  loop(fig, GUARDIANS[id]?.idle ?? idleClip(id), 0); fig.mixer.update(0.3); fig.root.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(fig.root, true), mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
  // (Room all round: scripts/companion_icons.py trims it to what's drawn.)
  const r = Math.max(size.y, size.x * 0.88) * 0.85, d = r / Math.tan(THREE.MathUtils.degToRad(12));
  camera.position.set(mid.x, mid.y + d * 0.12, mid.z + d); camera.lookAt(mid);
  await new Promise(f => setTimeout(f, 60)); // (its textures up on the card)
  renderer.render(scene, camera);
  return canvas.toDataURL('image/png');
}
Object.assign(window, { __ids: GUARDIAN_IDS, __shoot: shoot });
