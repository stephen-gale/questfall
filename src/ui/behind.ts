// Seeing whoever's behind something (Steve, 2026-12-26: the old fuzzy cut "makes trees look like they are chopped in half").
// Nothing is ever cut. Whatever stands between the camera and him, or one he's fighting, turns to glass whole, trunk and
// crown alike, and turns back once it's clear; and what's still hidden of anyone shows through as a plain shape of light.
import * as THREE from 'three';
import { shell } from './gfx';

/** `glass`: how much is left of what's turned (0 to 1), of what's built, and of what rises right up to the camera. `near`: how near that is
 *  (m). `ease`: how fast it turns (a second). `head`: what's no taller than this (m) hides nobody. `small`: what's built and no bigger than
 *  this (m: high, across) he walks behind, whole: a quest board, a well, a cart (Steve 2026-12-26: "go behind small points of interest like the bounty
 *  board, not make it invisible"). `most`: what's built wider
 *  than this (m) never turns, a keep or a city's wall: only the shapes show. `reach`: whom he's fighting counts within this. */
export const BEHIND = { glass: 0.3, house: 0.38, crown: 0.2, near: 26, ease: 9, head: 2.2, small: [3.8, 4.5], most: 15, reach: 13, glow: 0.5, line: 1.6 };

/** Which of the two are on (to compare them, `__see` under #autotest). */
export const SEE = { glass: true, shapes: true };
/** What's built stays whole, in a city: there's no fight there to lose sight of (its roofs kept, 2026-12-20). */
export const HOUSES = { whole: false };

/** One piece of scenery turning to glass, shared by every part of it: `a` how much of it is left, `to` where that's going; `tall` and
 *  `wide`: the piece's own size (m). */
export interface Glass { a: number; to: number; tall: number; wide: number }

/** A place that's to be seen: whether scenery there turns to glass for it, and whether anything hides it. */
export interface Seen { x: number; y: number; z: number; clear: boolean; hidden: boolean }

// ---- the shapes ----

const LINE = { value: 0 }, NONE = { value: 0 };
/** A shape's two materials: its body in soft light, and a bright line round it. Drawn after the scenery and before every
 *  figure (`renderOrder`), only where something nearer hides it, so whatever's in plain sight covers it; each pixel once. */
function shape(colour: number) {
  const nearer = -0.8; // (m towards the camera: grass, the ground and his own shield don't count as hiding him)
  const make = (key: string, w: { value: number }, opacity: number) => Object.assign(shell(key, colour, w, nearer), {
    transparent: false, opacity, blending: THREE.CustomBlending, blendSrc: THREE.SrcAlphaFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    depthWrite: false, depthFunc: THREE.GreaterDepth, fog: false,
    stencilWrite: true, stencilRef: 2, stencilFuncMask: 2, stencilWriteMask: 2, stencilFunc: THREE.NotEqualStencilFunc, stencilZPass: THREE.ReplaceStencilOp,
  });
  return [make('shape', NONE, BEHIND.glow), make('shape-line', LINE, 0.95)];
}
const LOOK = { him: shape(0x9fdcff), foe: shape(0xff5a48), friend: shape(0x9ff0a8) };
export type Side = keyof typeof LOOK;

type Drawn = THREE.Mesh[];
/** Everyone hidden, drawn as shapes. A figure's are made the first time it's hidden, on its own bones, and kept with it. */
export class Shapes {
  private group = new THREE.Group();
  private made = new WeakMap<THREE.Mesh, Drawn>();
  constructor(scene: THREE.Scene) { this.group.name = 'shapes'; scene.add(this.group); }
  /** Its line's width for the camera, in CSS pixels. */
  size(cam: THREE.PerspectiveCamera, cssHeight: number) { LINE.value = BEHIND.line * 2 * Math.tan(cam.fov * Math.PI / 360) / Math.max(1, cssHeight); }
  /** The figures hidden this frame. */
  show(hidden: [THREE.Object3D, Side][]) {
    this.group.clear();
    for (const [body, side] of hidden) this.add(body, side);
  }
  private add(o: THREE.Object3D, side: Side) {
    if (!o.visible || o.userData.shell || o.userData.outline) return;
    const m = o as THREE.SkinnedMesh;
    if (m.isMesh && !(Array.isArray(m.material) ? m.material : [m.material]).some(x => x.transparent && x.opacity < 0.9 || !x.visible)) {
      let d = this.made.get(m);
      if (!d || d[0].geometry !== m.geometry) this.made.set(m, d = this.make(m));
      d.forEach((s, k) => { s.material = LOOK[side][k]; this.group.add(s); });
    }
    for (const c of o.children) this.add(c, side);
  }
  private make(m: THREE.SkinnedMesh): Drawn {
    return [0, 1].map(k => {
      const s: THREE.Mesh = m.isSkinnedMesh ? new THREE.SkinnedMesh(m.geometry, LOOK.him[k] as THREE.Material) : new THREE.Mesh(m.geometry, LOOK.him[k] as THREE.Material);
      if (m.isSkinnedMesh) (s as THREE.SkinnedMesh).bind(m.skeleton, m.bindMatrix);
      s.matrixAutoUpdate = s.matrixWorldAutoUpdate = false; s.frustumCulled = false; s.renderOrder = -0.9 + k * 0.1; s.userData.shell = true;
      // (Stood where the part it's of stands, worked out by then.)
      s.onBeforeRender = () => { s.matrixWorld.copy(m.matrixWorld); if (m.isSkinnedMesh) (s as THREE.SkinnedMesh).bindMatrixInverse.copy(m.matrixWorld).invert(); };
      return s;
    });
  }
}
