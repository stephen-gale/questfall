// Rain of Fire's fireballs coming down out of the sky (Steve 2026-12-23): one on each enemy it hits (the engine's shots
// with a `fall`), and a few more on the ground between them so it looks a downpour with only one or two there. All of
// them are two instanced meshes (a hot core and its tail of flame), so a whole pack costs two draw calls.
import * as THREE from 'three';
import type { Shot, Vec } from '../engine/types';
import type { Fx } from './fx';

/** `drop`: s from first seen to landing; `from`: where that is, from where it lands (m); `total`: fireballs to a cast,
 *  the ground's making up what the enemies' don't (never fewer than `ground`), landing `first` to `last` s after it. */
const RAIN = { most: 48, drop: 0.42, from: new THREE.Vector3(-3.2, 11, -2.4), total: 11, ground: 4, first: 0.35, last: 0.95 };

export class Meteors {
  private core: THREE.InstancedMesh; private tail: THREE.InstancedMesh;
  private strays: { x: number; z: number; t: number }[] = [];
  private m4 = new THREE.Matrix4(); private p = new THREE.Vector3(); private one = new THREE.Vector3(1, 1, 1);
  private q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), RAIN.from.clone().normalize());

  constructor(scene: THREE.Scene, private fx: Fx) {
    const flame = new THREE.ConeGeometry(0.5, 3.4, 10, 4, true); flame.translate(0, 1.6, 0); // (its point trailing up the way it came)
    // Orange round the core, reddening and clearing to nothing at the point. (Not drawn additively: over grass that goes yellow.)
    const at = flame.attributes.position, shade = new Float32Array(at.count * 4), hot = new THREE.Color(0xff6a10), end = new THREE.Color(0xc01800), c = new THREE.Color();
    for (let k = 0; k < at.count; k++) { const up = (at.getY(k) + 0.1) / 3.4; c.copy(hot).lerp(end, up).toArray(shade, k * 4); shade[k * 4 + 3] = 0.9 * (1 - up); }
    flame.setAttribute('color', new THREE.BufferAttribute(shade, 4));
    this.core = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.4, 1), new THREE.MeshBasicMaterial({ color: 0xffb848 }), RAIN.most);
    this.tail = new THREE.InstancedMesh(flame, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide }), RAIN.most);
    for (const m of [this.core, this.tail]) { m.count = 0; m.frustumCulled = false; scene.add(m); }
  }

  /** A cast at `c`: the ground's share of the fireballs, scattered within `radius` m. */
  rain(c: Vec, radius: number, hits: number) {
    const n = Math.max(RAIN.ground, RAIN.total - hits);
    for (let k = 0; k < n && this.strays.length < RAIN.most; k++) {
      const a = Math.random() * Math.PI * 2, r = radius * Math.sqrt(0.08 + Math.random() * 0.92);
      this.strays.push({ x: c.x + Math.sin(a) * r, z: c.z + Math.cos(a) * r, t: RAIN.first + (RAIN.last - RAIN.first) * (k + Math.random()) / n });
    }
  }

  update(shots: readonly Shot[], dt: number) {
    let n = 0;
    const put = (x: number, z: number, t: number) => {
      if (t > RAIN.drop || n >= RAIN.most) return;
      this.p.copy(RAIN.from).multiplyScalar(Math.max(0, t) / RAIN.drop); this.p.x += x; this.p.y += 0.4; this.p.z += z;
      this.m4.compose(this.p, this.q, this.one);
      this.core.setMatrixAt(n, this.m4); this.tail.setMatrixAt(n++, this.m4);
    };
    for (const sh of shots) if (sh.fall !== undefined) put(sh.pos.x, sh.pos.z, sh.fall);
    if (this.strays.length) this.strays = this.strays.filter(o => {
      if ((o.t -= dt) > 0) { put(o.x, o.z, o.t); return true; }
      this.fx.sparksAt(this.p.set(o.x, 0.3, o.z), UP, 5, 0xff5a10);
      return false;
    });
    for (const m of [this.core, this.tail]) { m.visible = n > 0; m.count = n; if (n) m.instanceMatrix.needsUpdate = true; }
  }
}
const UP = new THREE.Vector3(0, 0.9, 0);
