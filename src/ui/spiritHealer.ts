// The Spirit Healer (docs/wayside.md): over each graveyard, and at each dungeon's way in, hovers WoW's great pale angel, seen only by the dead (Steve 2026-12-28, "Yes all";
// light is never solid: Steve 2026-12-27). She's drawn as light alone, thick at her edges and all but clear in the middle, her wings' ribbons
// stirring. Fetched as you first rise a ghost.
import * as THREE from 'three';
import type { HealerSpot } from '../engine/packs';
import { OVER } from './glow';
import { loadProp } from './world';

const time = { value: 0 };
const light = () => new THREE.ShaderMaterial({
  name: 'spirit', uniforms: { uT: time }, ...OVER, side: THREE.DoubleSide,
  vertexShader: `#include <common>
uniform float uT; varying vec3 vN, vV; varying float vUp, vOut;
void main() {
  vec3 transformed = position; float out_ = abs(position.x), loose = smoothstep(0.5, 3.0, out_), low = smoothstep(1.6, 0.3, position.y);
  transformed.z += sin(uT * 1.3 + out_ * 1.7 + position.y * 1.1) * (0.32 * loose + 0.12 * low); transformed.y += sin(uT * 1.1 - out_ * 0.6) * 0.16 * loose + sin(uT * 0.8) * 0.12;
  vUp = position.y; vOut = out_;
  #include <project_vertex>
  vN = normalMatrix * normal; vV = -mvPosition.xyz;
}`,
  fragmentShader: `uniform float uT; varying vec3 vN, vV; varying float vUp, vOut;
void main() {
  float face = abs(dot(normalize(vN), normalize(vV))), rim = pow(1.0 - face, 1.6), run = 0.5 + 0.5 * sin(vUp * 5.0 - uT * 1.6 + vOut * 2.0);
  float a = (0.2 + 0.55 * rim + 0.1 * run) * smoothstep(0.35, 1.3, vUp + vOut * 0.3) * (1.0 - 0.35 * smoothstep(1.6, 3.4, vOut));
  vec3 c = mix(vec3(0.42, 0.68, 1.0), vec3(0.94, 0.98, 1.0), rim * 0.7 + 0.25);
  gl_FragColor = vec4(c * a, a * 0.55);
}`,
});

export class SpiritHealers {
  private on: THREE.Group | null = null;
  private yards: HealerSpot[] | null = null;
  constructor(private scene: THREE.Scene) {}
  /** Each frame: where they hover (`healersIn`, packs.ts) while you're a ghost, nothing else. */
  update(yards: HealerSpot[] | null, dt: number) {
    time.value += dt;
    if (yards === this.yards) return;
    this.yards = yards;
    if (this.on) { this.scene.remove(this.on); this.on = null; }
    if (!yards?.length) return;
    void loadProp('lm_spirit_healer').then(g => {
      if (this.yards !== yards) return;
      const all = new THREE.Group(), mat = light();
      // (Her shape in metres: a packed model's own numbers aren't, and her wings stir by how far out they are.)
      const shapes: THREE.BufferGeometry[] = [], v = new THREE.Vector3(); g.scene.updateMatrixWorld(true);
      g.scene.traverse(o => {
        const m = o as THREE.Mesh; if (!m.isMesh) return;
        const shape = new THREE.BufferGeometry(), at = m.geometry.attributes.position, n = m.geometry.attributes.normal, turn = new THREE.Matrix3().getNormalMatrix(m.matrixWorld), P: number[] = [], N: number[] = [];
        for (let i = 0; i < at.count; i++) { v.fromBufferAttribute(at, i).applyMatrix4(m.matrixWorld); P.push(v.x, v.y, v.z); v.fromBufferAttribute(n, i).applyMatrix3(turn).normalize(); N.push(v.x, v.y, v.z); }
        shape.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); shape.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); shape.setIndex(m.geometry.index); shapes.push(shape);
      });
      for (const y of yards) for (const shape of shapes) { const m = new THREE.Mesh(shape, mat); m.position.set(y.healer.x, 0.35, y.healer.z); m.rotation.y = y.rot; m.frustumCulled = false; m.renderOrder = 6; all.add(m); }
      this.scene.add(all); this.on = all;
    }, () => { this.yards = null; });
  }
}
