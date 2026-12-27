// Footprints in snow and sand (Steve, 2026-12-27: "Do all"): a boot's, a paw's or a hoof's behind whoever walks, pressed in and filling slowly. One draw for all of them,
// written to only as each is made: how old it is, the shader works out.
import * as THREE from 'three';
import { effects } from './gfx';
import type { Ground } from './soundscape';

/** `most` at once (the oldest go first), `life`: how long one lasts (s). */
const PRINTS = { most: 220, life: 22 } as const;
/** Where they show: how deep they're pressed, and their colour in the hollow and on its far rim. */
const IN: Partial<Record<Ground, { deep: number; dark: number; pale: number }>> = {
  snow: { deep: 0.62, dark: 0x6480a8, pale: 0xffffff }, desert: { deep: 0.55, dark: 0x6e5638, pale: 0xffe6b4 }, canyons: { deep: 0.4, dark: 0x5c3424, pale: 0xe8b890 }, barrens: { deep: 0.34, dark: 0x64441e, pale: 0xe8d09a },
};
export const BOOT = 0, PAW = 1, HOOF = 2;
interface Walker { x: number; z: number; gone: number; side: number; seen: number }

export class Prints {
  readonly mesh: THREE.InstancedMesh; private k: THREE.InstancedBufferAttribute; private next = 0; private clock = { value: 0 }; private walkers = new Map<string | number, Walker>();
  private dark = { value: new THREE.Color() }; private pale = { value: new THREE.Color() }; private deep = 0; private ground: Ground | null = null;
  private m = new THREE.Matrix4(); private p = new THREE.Vector3(); private q = new THREE.Quaternion(); private s = new THREE.Vector3(); private up = new THREE.Vector3(0, 1, 0);

  constructor(scene: THREE.Scene) {
    const g = new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2).rotateY(Math.PI); this.k = new THREE.InstancedBufferAttribute(new Float32Array(PRINTS.most * 3).fill(-1e4), 3); g.setAttribute('aPrint', this.k); // (kind, when, how deep)
    const m = new THREE.MeshLambertMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 });
    m.onBeforeCompile = (sh, r) => {
      sh.uniforms.uClock = this.clock; sh.uniforms.uDark = this.dark; sh.uniforms.uPale = this.pale;
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 aPrint; varying vec3 vPr; varying vec2 vPq; uniform float uClock;')
        .replace('#include <begin_vertex>', `#include <begin_vertex>\nvPr = vec3(aPrint.x, (uClock - aPrint.y) / ${PRINTS.life}.0, aPrint.z); vPq = uv * 2.0 - 1.0; if (vPr.y > 1.0) transformed *= 0.0;`);
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vPr; varying vec2 vPq; uniform vec3 uDark, uPale;
float oval(vec2 p, vec2 at, vec2 r) { return length((p - at) / r); }
float pressed(vec2 p) { // (under 1 inside it)
  if (vPr.x < 0.5) return min(oval(p, vec2(0.0, 0.3), vec2(0.42, 0.5)), oval(p, vec2(0.0, -0.56), vec2(0.34, 0.3)));
  if (vPr.x < 1.5) return min(oval(p, vec2(0.0, -0.25), vec2(0.46, 0.4)), min(oval(p, vec2(0.0, 0.52), vec2(0.17, 0.24)), min(oval(p, vec2(0.42, 0.34), vec2(0.17, 0.24)), oval(p, vec2(-0.42, 0.34), vec2(0.17, 0.24)))));
  return max(oval(p, vec2(0.0, 0.0), vec2(0.6, 0.72)), 1.0 + (0.16 - abs(p.x) + max(0.0, p.y) * 0.1) * 2.2);
}`).replace('#include <map_fragment>', `{
  float d = pressed(vPq), in1 = smoothstep(1.05, 0.72, d), rim = smoothstep(1.4, 1.08, d) * (1.0 - in1) * smoothstep(-0.5, 0.6, -vPq.y + 0.2);
  float a = vPr.z * (1.0 - smoothstep(0.55, 1.0, vPr.y)) * max(in1, rim * 0.6); if (a < 0.01) discard;
  diffuseColor = vec4(mix(uPale, uDark, in1), a);
}`);
      effects(sh); THREE.Material.prototype.onBeforeCompile.call(m, sh, r); // (the hills: terrain.ts)
    };
    m.customProgramCacheKey = () => THREE.Material.prototype.customProgramCacheKey.call(m) + 'prints';
    this.mesh = new THREE.InstancedMesh(g, m, PRINTS.most); this.mesh.frustumCulled = false; this.mesh.visible = false; this.mesh.renderOrder = 1; scene.add(this.mesh);
  }

  /** Each frame: what's underfoot here (null: nothing that takes a print, as in a town or another world's first). */
  update(ground: Ground | null, dt: number) {
    this.clock.value += dt; const G = ground && IN[ground];
    if (ground !== this.ground) { this.ground = ground; this.deep = G ? G.deep : 0; if (G) { this.dark.value.setHex(G.dark); this.pale.value.setHex(G.pale); } }
    if (this.walkers.size > 60) for (const [id, w] of this.walkers) if (this.clock.value - w.seen > 2) this.walkers.delete(id);
  }
  /** Another world: none of the last one's. */
  clear() { this.walkers.clear(); (this.k.array as Float32Array).fill(-1e4); this.k.needsUpdate = true; this.mesh.visible = false; }

  /** Someone on their feet this frame; `kind`: what they walk on, `size`: how long a foot is (m), `wide`: how far apart they go. */
  walk(id: string | number, x: number, z: number, kind: number, size: number, wide: number) {
    if (!this.deep) return;
    let w = this.walkers.get(id); if (!w || Math.hypot(x - w.x, z - w.z) > 3) this.walkers.set(id, w = { x, z, gone: 0, side: 1, seen: 0 });
    const dx = x - w.x, dz = z - w.z, d = Math.hypot(dx, dz); w.seen = this.clock.value; if (d < 0.02) return;
    w.gone += d; w.x = x; w.z = z; if (w.gone < (kind === BOOT ? 0.78 : Math.max(0.5, wide * 1.5))) return;
    w.gone = 0; w.side = -w.side; const way = Math.atan2(dx, dz), feet = kind === BOOT ? 1 : 2;
    for (let f = 0; f < feet; f++) {
      const s = (f ? -w.side : w.side) * wide / 2, on = f ? -wide * 0.55 : 0; this.p.set(x + dz / d * -s + dx / d * on, 0.06, z + dx / d * s + dz / d * on);
      this.mesh.setMatrixAt(this.next, this.m.compose(this.p, this.q.setFromAxisAngle(this.up, way), this.s.set(size * (kind === BOOT ? 0.5 : 0.62), 1, size * 0.62))); this.k.setXYZ(this.next, kind, this.clock.value, this.deep * (0.85 + Math.random() * 0.15)); this.next = (this.next + 1) % PRINTS.most;
    }
    this.mesh.instanceMatrix.needsUpdate = this.k.needsUpdate = true; this.mesh.visible = true;
  }
}
