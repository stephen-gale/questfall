// The portal home from a dungeon (Steve 2026-12-23: "like wow portals, not open doors with light", "eye catching enough to not be
// missed"): a tall oval of swirling light with a burning white rim, as WoW's mages open, sparks drawn round it, its light
// on everything near.
import * as THREE from 'three';
import { moteMat, portalGroundMat, portalMat, portalTint, tint, type GlowMat } from './glow';

const LOOK = { colour: 0x1f7bff, second: 0x9ff0ff };
const PORTAL = { wide: 3.7, high: 5.3, motes: 26, light: 12, swell: 1.8 };

export class Portal {
  readonly group = new THREE.Group();
  private readonly oval: THREE.Mesh<THREE.PlaneGeometry, GlowMat>;
  private readonly ground: THREE.Mesh<THREE.PlaneGeometry, GlowMat>;
  private readonly motes: THREE.Mesh<THREE.PlaneGeometry, GlowMat>[] = [];
  private time = 0;
  private open = 1;
  /** The next one put down opens before you (else it's come upon as it is). */
  opening = false;

  constructor(scene: THREE.Scene) {
    const far = (g: THREE.PlaneGeometry) => { g.computeBoundingSphere(); g.boundingSphere!.radius += 10; return g; }; // (the hills lift it in the shader)
    // (Drawn 1.35 times its size, for the wisps outside its rim: portalMat.)
    this.oval = new THREE.Mesh(far(new THREE.PlaneGeometry(PORTAL.wide * 1.35, PORTAL.high * 1.35)), portalMat());
    this.oval.renderOrder = 4;
    this.ground = new THREE.Mesh(far(new THREE.PlaneGeometry(7, 7, 6, 6).rotateX(-Math.PI / 2) as THREE.PlaneGeometry), portalGroundMat());
    this.ground.position.y = 0.05; this.ground.renderOrder = 3;
    this.group.add(this.oval, this.ground);
    const spark = far(new THREE.PlaneGeometry(1, 1)), mat = moteMat();
    for (let k = 0; k < PORTAL.motes; k++) { const m = new THREE.Mesh(spark, mat); m.renderOrder = 5; this.motes.push(m); this.group.add(m); }
    portalTint(this.oval.material, LOOK.colour, LOOK.second); tint(this.ground.material, LOOK.colour); tint(mat, LOOK.second);
    this.group.visible = false; scene.add(this.group);
  }

  /** Where it stands, or not here at all. */
  set(at: { x: number; z: number } | null) {
    this.group.visible = !!at;
    if (!at) return;
    if (this.group.position.x !== at.x || this.group.position.z !== at.z) { this.group.position.set(at.x, 0, at.z); this.open = this.opening ? 0 : 1; this.opening = false; }
  }

  /** The light it throws. */
  light() { return this.group.visible ? { x: this.group.position.x, z: this.group.position.z, r: PORTAL.light * this.open, colour: LOOK.colour } : null; }

  update(dt: number, camera: THREE.Camera) {
    if (!this.group.visible) return;
    this.time += dt; this.open = Math.min(1, this.open + dt * PORTAL.swell);
    const t = this.time, o = 1 - (1 - this.open) ** 3, size = o, turn = Math.atan2(camera.position.x - this.group.position.x, camera.position.z - this.group.position.z);
    // (Turned to the camera, and leant back a little, or from up there it would be a sliver. It opens from a slit.)
    this.oval.rotation.set(-0.35, turn, 0, 'YXZ');
    this.oval.scale.set(size * (0.15 + 0.85 * o), size, 1); this.oval.position.y = PORTAL.high / 2 + 0.15;
    for (const m of [this.oval.material, this.ground.material, this.motes[0].material]) { m.uniforms.t.value = t; m.uniforms.a.value = o; }
    this.motes.forEach((m, k) => {
      // (Each rises round the oval and is drawn in at the top, over and over.)
      const n = (t * (0.16 + (k * 7 % 5) * 0.03) + k * 0.618) % 1, a = k * 2.4 + t * 0.7, r = (1.5 + (k * 5 % 7) * 0.17) * (1 - n * n * 0.75) * size;
      m.position.set(Math.cos(a) * r, (0.2 + n * PORTAL.high * 1.05), Math.sin(a) * r);
      m.scale.setScalar((0.16 + (k % 4) * 0.07) * Math.sin(n * Math.PI) * size + 1e-4); m.quaternion.copy(camera.quaternion);
    });
  }
}
