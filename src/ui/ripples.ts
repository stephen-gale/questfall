// What the water does round whoever stands in it (Steve, 2026-12-27: "Character needs to look like they are in water, not like they're walking on blue grass"). They wade: the
// ground dips under the shallows and they stand down in it (terrain.ts: `sunk`), so the water's own sheet (water.ts) covers their legs. Here is the rest: a collar of foam where
// it meets them, rings going out from each step, and a wake spreading behind them as they go. One instanced mesh for all of it, whoever's wading, so it's one draw.
import * as THREE from 'three';
import { U, effects } from './gfx';
import { wavesTex } from './water';

/** `most`: shapes drawn at once; `stride`: a ring every so many m gone, `still`: or so many s stood; `life`: how long a ring lasts (s); `wake`: how long the wake is (m) at a run. */
const RIPPLE = { most: 96, stride: 1.25, still: 1.7, life: 1.7, wake: 4.6, run: 5.5, y: 0.075 };
const COLLAR = 0, RING = 1, WAKE = 2;
/** Foam on water, and the dull gleam of tar. */
const FOAM = new THREE.Color(0xd4ecec), TAR = new THREE.Color(0x4a423a);

interface Ring { x: number; z: number; r: number; t: number; k: number; tar: boolean; seed: number }
interface Wader { x: number; z: number; gone: number; still: number; speed: number; way: number; foot: number; seen: number }

const FRAG = `{
  vec2 q = vRip * 2.0 - 1.0; float d = length(q), a = 0.0, lit = 1.0;
  float n = texture2D(tWaves, vRipAt / 2.6 + vec2(0.05, 0.03) * uWetT).a, lace = texture2D(tWaves, vRipAt / 1.9 - vec2(0.03, 0.05) * uWetT).b;
  if (vRipK.x < 0.5) { // (the collar: an uneven band close round them, breaking up outwards, bobbing)
    float e = d + (n - 0.5) * 0.34 + sin(uWetT * 2.6 + vRipK.w * 6.28) * 0.025;
    a = smoothstep(0.34, 0.46, e) * smoothstep(0.84, 0.52, e) * (0.45 + 0.55 * smoothstep(0.5, 0.15, lace));
  } else if (vRipK.x < 1.5) { // (a ring: a bright crest, the dark trough inside it, a fainter one following)
    float at = 0.12 + 0.8 * (1.0 - pow(1.0 - vRipK.y, 1.7)), w = 0.05 + 0.08 * vRipK.y, e = d + (n - 0.5) * 0.16;
    float crest = exp(-pow((e - at) / w, 2.0)) + 0.5 * exp(-pow((e - at * 0.6) / w, 2.0)), dip = exp(-pow((e - at + w * 2.1) / (w * 1.3), 2.0));
    a = max(crest, dip * 0.55); lit = mix(0.16, 1.0, smoothstep(0.0, 0.5, crest - dip * 0.55 + 0.1));
    a *= mix(1.0, smoothstep(0.32, 0.6, texture2D(tWaves, vRipAt / 3.4 + vRipK.w).a), 0.35 + 0.65 * vRipK.y); // (breaking into arcs as it goes)
    a *= pow(1.0 - vRipK.y, 1.3) * smoothstep(0.0, 0.12, vRipK.y) * smoothstep(1.0, 0.9, d);
  } else { // (the wake: two lines of foam opening out behind, churned water between them)
    float v = 1.0 - vRip.y, u = abs(q.x) + (n - 0.5) * 0.16, arm = 0.17 + 0.62 * v;
    a = exp(-pow((u - arm) / (0.09 + 0.08 * v), 2.0)) * (0.65 + 0.35 * smoothstep(0.55, 0.15, lace)) + (1.0 - smoothstep(arm * 0.4, arm, u)) * smoothstep(0.42, 0.1, lace) * 0.5 * (1.0 - v);
    a *= (1.0 - v) * smoothstep(0.0, 0.12, v);
  }
  a *= vRipK.z; if (a < 0.01) discard;
  diffuseColor = vec4(vec3(lit), min(a, 0.9));
}`;

export class Ripples {
  /** (Built with the rest of the effects' shaders: Fx.warm.) */
  readonly mesh: THREE.InstancedMesh;
  private look: THREE.InstancedBufferAttribute;
  private rings: Ring[] = [];
  private waders = new Map<string | number, Wader>();
  private frame = 0; private n = 0;
  private m4 = new THREE.Matrix4(); private p = new THREE.Vector3(); private s = new THREE.Vector3(); private q = new THREE.Quaternion(); private up = new THREE.Vector3(0, 1, 0);

  constructor(scene: THREE.Scene) {
    const g = new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2).rotateY(Math.PI); // (its uv's top towards +Z, the way they're going)
    this.look = new THREE.InstancedBufferAttribute(new Float32Array(RIPPLE.most * 4), 4).setUsage(THREE.DynamicDrawUsage) as THREE.InstancedBufferAttribute; g.setAttribute('aRip', this.look);
    const m = new THREE.MeshLambertMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 });
    m.onBeforeCompile = (sh, r) => {
      sh.uniforms.tWaves = { value: wavesTex() }; sh.uniforms.uWetT = U.time;
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aRip; varying vec4 vRipK; varying vec2 vRip; varying vec2 vRipAt;')
        .replace('#include <begin_vertex>', '#include <begin_vertex>\nvRipK = aRip; vRip = uv; vRipAt = (modelMatrix * instanceMatrix * vec4(position, 1.0)).xz;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tWaves; uniform float uWetT; varying vec4 vRipK; varying vec2 vRip; varying vec2 vRipAt;')
        .replace('#include <map_fragment>', FRAG);
      effects(sh);
      THREE.Material.prototype.onBeforeCompile.call(m, sh, r); // (the hills: terrain.ts)
    };
    m.customProgramCacheKey = () => THREE.Material.prototype.customProgramCacheKey.call(m) + 'ripples';
    this.mesh = new THREE.InstancedMesh(g, m, RIPPLE.most);
    this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(RIPPLE.most * 3), 3);
    this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; this.mesh.renderOrder = 3; // (over the water, 1 and 2)
    scene.add(this.mesh);
  }

  private put(kind: number, x: number, z: number, wide: number, long: number, turn: number, age: number, k: number, seed: number, tar: boolean) {
    if (this.n >= RIPPLE.most) return;
    this.mesh.setMatrixAt(this.n, this.m4.compose(this.p.set(x, RIPPLE.y, z), this.q.setFromAxisAngle(this.up, turn), this.s.set(wide, 1, long)));
    this.look.setXYZW(this.n, kind, age, k, seed); this.mesh.setColorAt(this.n++, tar ? TAR : FOAM);
  }

  /** A ring going out over the water, to `r` m. */
  ring(x: number, z: number, r: number, k = 1, tar = false) {
    if (this.rings.length >= RIPPLE.most / 2) this.rings.shift();
    this.rings.push({ x, z, r, t: 0, k, tar, seed: Math.random() });
  }

  /** Someone in the water this frame, `r` m across at the waterline, `k` how far down in it they are (0 to 1). */
  wade(id: string | number, x: number, z: number, r: number, k: number, dt: number, tar = false) {
    let w = this.waders.get(id);
    if (!w || Math.hypot(x - w.x, z - w.z) > 3) this.waders.set(id, w = { x, z, gone: RIPPLE.stride, still: 0, speed: 0, way: 0, foot: 1, seen: 0 });
    const dx = x - w.x, dz = z - w.z, d = Math.hypot(dx, dz);
    w.seen = this.frame; w.x = x; w.z = z;
    if (dt > 0) w.speed += (Math.min(RIPPLE.run * 1.6, d / dt) - w.speed) * (1 - Math.exp(-dt * 7));
    if (d > 1e-3) { const to = Math.atan2(dx, dz); w.way += Math.atan2(Math.sin(to - w.way), Math.cos(to - w.way)) * (1 - Math.exp(-dt * 12)); }
    const go = Math.min(1, w.speed / RIPPLE.run);
    w.gone += d; w.still += dt;
    k = Math.min(1, k * 3); // (ankle deep, it ripples as much)
    if (w.gone > RIPPLE.stride || w.still > RIPPLE.still) { // (one foot, then the other)
      const side = go > 0.2 ? (w.foot = -w.foot) * r * 0.45 : 0;
      this.ring(x + Math.cos(w.way) * side, z - Math.sin(w.way) * side, r * (go > 0.2 ? 3.6 : 2.8), k * (go > 0.2 ? 0.55 : 0.6), tar); w.gone = 0; w.still = 0;
    }
    const seed = (typeof id === 'number' ? id * 0.37 : 0.2) % 1;
    this.put(COLLAR, x, z, r * 1.75, r * 1.75, seed * 6.28, 0, k * 0.85, seed, tar);
    if (go > 0.12) { const long = RIPPLE.wake * go * (0.6 + r * 0.8) / 2; this.put(WAKE, x - Math.sin(w.way) * (long - r * 0.5), z - Math.cos(w.way) * (long - r * 0.5), r * 1.3 + long * 0.45, long, w.way, 0, k * go * (tar ? 0.5 : 1), seed, tar); }
  }

  /** Each frame, once everyone who's wading has been told of. */
  update(dt: number) {
    for (const [id, w] of this.waders) if (w.seen !== this.frame) this.waders.delete(id);
    this.frame++;
    this.rings = this.rings.filter(o => (o.t += dt) < RIPPLE.life);
    for (const o of this.rings) this.put(RING, o.x, o.z, o.r, o.r, o.seed * 6.28, o.t / RIPPLE.life, o.k, o.seed, o.tar);
    const m = this.mesh; m.count = this.n; m.visible = this.n > 0;
    if (this.n) { m.instanceMatrix.needsUpdate = true; m.instanceColor!.needsUpdate = true; this.look.needsUpdate = true; }
    this.n = 0;
  }
  /** Another world: nothing's left on the last one's water. */
  clear() { this.rings = []; this.waders.clear(); }
}
