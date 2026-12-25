// Pictures of the scenery's doorways, close up from where the game's camera looks (doors.html on the dev server, driven by
// scripts/doorways.mjs sheet). Not part of the game's build.
import * as THREE from 'three';
import { propGroup } from './ui/world';

const canvas = document.createElement('canvas');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.2;

interface At { x: number; y: number; z: number; nx: number; nz: number; w: number; h: number }
/** One doorway of a model: seen from the front as the game's camera is (`wide`: the whole model). */
async function shot(kind: string, d: At, S = 240, wide = false) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x5a6238);
  scene.add(new THREE.HemisphereLight(0xd8e0f0, 0x4a4030, 1.6));
  const sun = new THREE.DirectionalLight(0xffe8c8, 2.2); sun.position.set(-3, 6, 4); scene.add(sun);
  const g = await propGroup(kind); scene.add(g);
  const box = new THREE.Box3().setFromObject(g), size = wide ? box.getSize(new THREE.Vector3()).length() : Math.max(d.w, d.h) * 1.9;
  const at = wide ? box.getCenter(new THREE.Vector3()) : new THREE.Vector3(d.x, d.y + d.h * 0.45, d.z), far = 40;
  const cam = new THREE.PerspectiveCamera(THREE.MathUtils.radToDeg(2 * Math.atan(size / 2 / far)), 1, 0.5, 200);
  const yaw = Math.atan2(d.nx, d.nz) * 0.35, dir = new THREE.Vector3(Math.sin(yaw) * 0.72, 0.7, Math.cos(yaw) * 0.72).normalize();
  if (!wide) { // (cut away what stands between: a gate's far side, a porch's roof is left)
    cam.near = far - Math.max(d.w, d.h) * 1.6 - 3; }
  cam.position.copy(at).addScaledVector(dir, far); cam.lookAt(at); cam.updateProjectionMatrix();
  renderer.setSize(S, S, false); renderer.render(scene, cam);
  return canvas.toDataURL('image/jpeg', 0.88);
}
(window as unknown as { shot: typeof shot }).shot = shot;
