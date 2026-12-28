// Each critter's picture, as the game draws it: opened as critters.html on the dev server by scripts/critters/sheet.cjs, which calls `__shoot(name, pose, turn)` for each. Not part of the game's build.
import * as THREE from 'three';
import { CRITTERS, SHAPES, type ShapeWay } from './ui/critterKinds';
import { critterShapes, herdOf } from './ui/critters';

const canvas = document.getElementById('c') as HTMLCanvasElement;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.35;
const camera = new THREE.PerspectiveCamera(24, 1, 0.05, 80);
type Pose = 'stand' | 'walk' | 'eat' | 'sit' | 'dead';

async function shoot(name: string, pose: Pose = 'stand', turn = 0.7, above = 0.25) {
  await critterShapes();
  const scene = new THREE.Scene(), kind = CRITTERS[name], w: ShapeWay = SHAPES[kind.shape], h = herdOf(scene, name, 1);
  scene.add(new THREE.HemisphereLight(0xdce6f4, 0x5a5044, 1.9)); const key = new THREE.DirectionalLight(0xffeed0, 2.8); key.position.set(2, 4, 4); scene.add(key);
  const roll = pose === 'dead' ? (w.bug ? Math.PI : Math.PI / 2) : 0;
  h.put(new THREE.Matrix4().compose(new THREE.Vector3(0, roll ? w.lies : 0, 0), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, turn, roll, 'YXZ')), new THREE.Vector3(1, 1, 1)), pose === 'walk' ? 1.1 : 0, pose === 'walk' ? 1 : 0, pose === 'eat' ? w.eat : 0, pose === 'sit' ? 1 : 0); h.done();
  const box = h.mesh.geometry.boundingBox ?? (h.mesh.geometry.computeBoundingBox(), h.mesh.geometry.boundingBox!), size = box.getSize(new THREE.Vector3()), r = Math.max(size.y, Math.hypot(size.x, size.z) * 0.92) * 0.6, d = r / Math.tan(THREE.MathUtils.degToRad(12)), y = (box.min.y + box.max.y) / 2;
  camera.position.set(0, y + d * Math.sin(above), d * Math.cos(above)); camera.lookAt(0, y, 0); renderer.render(scene, camera);
  const out = canvas.toDataURL('image/png'); h.free(); return out;
}
Object.assign(window, { __names: Object.keys(CRITTERS), __shoot: shoot, __ready: true });
