// A Nether Rift as it stands in the world (Steve 2026-12-23): a tear in the air with the Twisting Nether turning in it,
// shards of the ground it broke hanging round it. Sealed it's a thin dark seam; open, it swells wide and burns violet,
// and throws its light on everything near.
import * as THREE from 'three';
import { riftMat, riftPoolMat, type GlowMat } from './glow';

export type RiftState = 'sealed' | 'open';
const RIFT_LOOK = { wide: 3.4, high: 4.6, colour: 0x9a3cff, shards: 9, light: 9, swell: 1.6, seam: 0.3 };

export class RiftGate {
  readonly group = new THREE.Group();
  private readonly tear: THREE.Mesh<THREE.PlaneGeometry, GlowMat>;
  private readonly pool: THREE.Mesh<THREE.PlaneGeometry, GlowMat>;
  private readonly shards: THREE.Mesh[] = [];
  private time = 0;
  private open = 0;

  constructor(scene: THREE.Scene) {
    const far = (g: THREE.BufferGeometry) => { g.computeBoundingSphere(); g.boundingSphere!.radius += 10; return g; }; // (the hills lift it in the shader)
    this.tear = new THREE.Mesh(far(new THREE.PlaneGeometry(RIFT_LOOK.wide, RIFT_LOOK.high)) as THREE.PlaneGeometry, riftMat());
    this.tear.position.y = RIFT_LOOK.high / 2 + 0.1; this.tear.renderOrder = 4;
    this.pool = new THREE.Mesh(far(new THREE.PlaneGeometry(5, 5, 6, 6).rotateX(-Math.PI / 2)) as THREE.PlaneGeometry, riftPoolMat());
    this.pool.position.y = 0.05; this.pool.renderOrder = 3;
    this.group.add(this.tear, this.pool);
    const stone = new THREE.MeshLambertMaterial({ color: 0x5a4a78, flatShading: true, emissive: 0x2a1048 });
    for (let k = 0; k < RIFT_LOOK.shards; k++) {
      const s = new THREE.Mesh(far(new THREE.DodecahedronGeometry(0.16 + (k * 7 % 5) * 0.05, 0)), stone);
      s.scale.y = 1.5; s.castShadow = true; this.shards.push(s); this.group.add(s);
    }
    this.group.visible = false; scene.add(this.group);
  }

  /** Where it stands and how, or not here at all. */
  set(at: { x: number; z: number } | null, state: RiftState = 'sealed') {
    const on = !!at;
    if (at && (!this.group.visible || this.group.position.x !== at.x || this.group.position.z !== at.z)) { this.group.position.set(at.x, 0, at.z); this.open = state === 'open' ? 1 : 0; } // (come upon as it is, not opening before you)
    this.group.visible = on; this.want = state === 'open' ? 1 : 0;
  }
  private want = 0;

  /** The light it throws, if it's open. */
  light() { return this.group.visible && this.open > 0.05 ? { x: this.group.position.x, z: this.group.position.z, r: RIFT_LOOK.light * this.open, colour: RIFT_LOOK.colour } : null; }

  update(dt: number, camera: THREE.Camera) {
    if (!this.group.visible) return;
    this.time += dt; this.open += Math.sign(this.want - this.open) * Math.min(Math.abs(this.want - this.open), dt * RIFT_LOOK.swell);
    const o = this.open, t = this.time;
    // (Turned to the camera, and leant back a little, or from up there it would be a sliver.)
    this.tear.rotation.set(-0.35, Math.atan2(camera.position.x - this.group.position.x, camera.position.z - this.group.position.z), 0, 'YXZ');
    this.tear.scale.set(RIFT_LOOK.seam + (1 - RIFT_LOOK.seam) * o + Math.sin(t * 2.1) * 0.02, 0.8 + 0.2 * o, 1);
    for (const m of [this.tear.material, this.pool.material]) { m.uniforms.t.value = t; m.uniforms.a.value = 0.45 + 0.55 * o; }
    this.shards.forEach((s, k) => {
      const a = k / this.shards.length * Math.PI * 2 + t * (0.1 + 0.25 * o), r = 1 + 0.75 * o + (k % 3) * 0.22;
      s.position.set(Math.cos(a) * r, 0.5 + (k * 5 % 9) * 0.42 * (0.4 + 0.6 * o) + Math.sin(t * 1.3 + k * 2) * 0.12, Math.sin(a) * r);
      s.rotation.set(t * 0.4 + k, t * 0.3 + k * 2, 0);
    });
  }
}
