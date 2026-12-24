// What a skill throws about (Steve, 2026-12-23: keep raising the graphics; and his pick 4 from the Immortal clips, skills
// that break the ground): boulders that burst up out of the floor, stand a moment and crumble; dust, smoke and frost
// that billow and thin; and comets, a burning head with a tail of flame, for spells in flight and what falls from the
// sky. Each is one instanced mesh for all there are, so a whole pack's worth is three draws.
import * as THREE from 'three';
import type { DungeonKind } from '../engine/world';
import type { HallStyle } from '../engine/maps';

const raw = (hex: number, out = new THREE.Color()) => out.setHex(hex, THREE.LinearSRGBColorSpace);
const rand = (a: number, b: number) => a + Math.random() * (b - a);

// ---- boulders ----

/** `rise`: how long they take to burst up (s); `stand`: how long they stay up; `fall`: how long they take to crumble. */
const ROCKS = { most: 110, rise: 0.11, stand: 0.75, fall: 0.35, chip: 0.8 };
/** The stone under each kind of ground (its rock where it's cracked open: a touch redder and darker than the surface). */
const STONE: Partial<Record<DungeonKind, number>> & { other: number } = {
  other: 0x6a6054, snow: 0x9db4c8, desert: 0x8c7050, cove: 0xb09468, canyons: 0x865442, barrens: 0x80644a, peaks: 0x4e403c, crypt: 0x66686a, cave: 0x6e5a48, moonwood: 0x56606a, felwood: 0x4c5238, plague: 0x6a6044,
};
interface Rock { x: number; y: number; z: number; w: number; h: number; q: THREE.Quaternion; t: number; delay: number; stand: number; colour: THREE.Color; vel?: THREE.Vector3; spin?: THREE.Vector3; ice: boolean }

/** A rough lump, taller than wide, darker at its foot, its faces flat. */
function lump() {
  const g = new THREE.IcosahedronGeometry(1, 1), p = g.attributes.position, seen = new Map<string, number>(), col = new Float32Array(p.count * 3);
  for (let k = 0; k < p.count; k++) {
    const key = [p.getX(k), p.getY(k), p.getZ(k)].map(n => n.toFixed(2)).join(), s = seen.get(key) ?? seen.set(key, 0.72 + ((seen.size * 7919) % 97) / 97 * 0.42).get(key)!;
    p.setXYZ(k, p.getX(k) * s, p.getY(k) * s * (p.getY(k) > 0 ? 1.15 : 0.9), p.getZ(k) * s);
  }
  for (let k = 0; k < p.count; k += 3) { // (each face its own shade)
    const y = (p.getY(k) + p.getY(k + 1) + p.getY(k + 2)) / 3, s = Math.min(1.15, Math.max(0.35, 0.8 + y * 0.35)) * (0.86 + ((k * 31) % 17) / 17 * 0.28);
    for (let j = 0; j < 3; j++) col.set([s, s, s], (k + j) * 3);
  }
  g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.computeVertexNormals();
  return g;
}

export class Rubble {
  private mesh: THREE.InstancedMesh;
  private rocks: Rock[] = [];
  private stone = new THREE.Color(STONE.other);
  private m4 = new THREE.Matrix4(); private p = new THREE.Vector3(); private s = new THREE.Vector3(); private e = new THREE.Euler(); private q = new THREE.Quaternion();

  constructor(scene: THREE.Scene, private smoke: Smoke) {
    this.mesh = new THREE.InstancedMesh(lump(), new THREE.MeshLambertMaterial({ vertexColors: true, flatShading: true }), ROCKS.most);
    this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(ROCKS.most * 3), 3);
    this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; scene.add(this.mesh);
  }
  /** The ground you're on, for what comes up out of it. */
  ground(kind: DungeonKind | undefined, hall?: HallStyle) { this.stone.setHex(hall ? 0x6c6e76 : STONE[kind as DungeonKind] ?? STONE.other); }

  private add(r: Rock) { if (this.rocks.length >= ROCKS.most) this.rocks.shift(); this.rocks.push(r); }
  /** A ring of boulders bursting up `radius` m out, leaning away from the blow, and chips flying. `ice`: shards of it. */
  ring(x: number, z: number, radius: number, size = 1, ice = false) {
    const n = Math.max(5, Math.min(20, Math.round(radius * 5))), turn = Math.random() * 6.28;
    for (let k = 0; k < n; k++) {
      const a = turn + (k + rand(-0.3, 0.3)) / n * 6.283, r = radius * rand(0.86, 1.08), big = size * rand(0.7, 1.25), lean = rand(0.25, 0.6);
      const q = new THREE.Quaternion().setFromAxisAngle(this.p.set(Math.cos(a), 0, -Math.sin(a)), lean).multiply(new THREE.Quaternion().setFromAxisAngle(this.s.set(0, 1, 0), Math.random() * 6.28));
      this.rock(x + Math.sin(a) * r, z + Math.cos(a) * r, ice ? big * 0.26 : big * 0.6, ice ? big * 1.25 : big * 0.86, q, rand(0, 0.06), ice);
      if (k % 2) { const b = rand(0, 6.28); this.rock(x + Math.sin(a) * r + Math.sin(b) * 0.5, z + Math.cos(a) * r + Math.cos(b) * 0.5, big * (ice ? 0.15 : 0.32), big * (ice ? 0.65 : 0.4), q, rand(0.02, 0.1), ice); }
    }
    this.chips(x, z, radius * 0.8, Math.round(n * 0.9), ice);
    this.smoke.puff(x, z, radius * 0.95, Math.min(9, 3 + Math.round(radius * 1.4)), ice ? 0xc8e4f4 : this.dust(), { size: 1.1 * size, up: 0.7, out: 1.1, alpha: 0.5 });
  }
  /** Bits flung up out of the ground. */
  chips(x: number, z: number, radius: number, n: number, ice = false) {
    for (let k = 0; k < n; k++) {
      const a = Math.random() * 6.28, r = radius * Math.sqrt(Math.random()), s = rand(0.06, 0.17), v = rand(1.2, 3.4);
      this.add({ x: x + Math.sin(a) * r, y: 0.1, z: z + Math.cos(a) * r, w: s, h: s, q: new THREE.Quaternion(), t: 0, delay: 0, stand: 0, colour: this.shade(ice), ice, vel: new THREE.Vector3(Math.sin(a) * v, rand(3.5, 7.5), Math.cos(a) * v), spin: new THREE.Vector3(rand(-12, 12), rand(-12, 12), 0) });
    }
  }
  private shade(ice: boolean) { return ice ? new THREE.Color(0xa8dcff).multiplyScalar(rand(0.85, 1.15)) : this.stone.clone().multiplyScalar(rand(0.75, 1.15)); }
  /** The dust of this ground, as it's drawn. */
  dust() { const c = this.stone.clone().convertLinearToSRGB().lerp(new THREE.Color(1, 1, 1), 0.22); return (Math.round(c.r * 255) << 16) | (Math.round(c.g * 255) << 8) | Math.round(c.b * 255); }
  private rock(x: number, z: number, w: number, h: number, q: THREE.Quaternion, delay: number, ice: boolean) {
    this.add({ x, y: 0, z, w, h, q, t: 0, delay, stand: ROCKS.stand * rand(0.8, 1.35), colour: this.shade(ice), ice });
  }

  update(dt: number) {
    if (!this.rocks.length) { this.mesh.visible = false; return; }
    let n = 0;
    this.rocks = this.rocks.filter(o => {
      if ((o.delay -= dt) > 0) return true;
      const was = o.t; o.t += dt;
      let y = 0, k = 1; this.q.copy(o.q);
      if (o.vel) { // (a chip: thrown up, one bounce, gone)
        o.vel.y -= 17 * dt; o.x += o.vel.x * dt; o.z += o.vel.z * dt; o.y += o.vel.y * dt;
        if (o.y < 0.05 && o.vel.y < 0) { o.y = 0.05; o.vel.y *= -0.32; o.vel.x *= 0.5; o.vel.z *= 0.5; o.spin!.multiplyScalar(0.4); }
        if (o.t > ROCKS.chip) return false;
        k = Math.min(1, (ROCKS.chip - o.t) * 5); y = o.y; this.q.setFromEuler(this.e.set(o.spin!.x * o.t, o.spin!.y * o.t, 0));
      } else {
        const down = o.t - ROCKS.rise - o.stand;
        if (down > ROCKS.fall) return false;
        if (o.t < ROCKS.rise * 2) { const u = o.t / ROCKS.rise; y = o.h * (u < 1 ? -1.3 + 1.65 * u : 0.35 - 0.2 * Math.min(1, u - 1)); } // (up past where it rests, then settling)
        else y = o.h * 0.15;
        if (down > 0) { const u = down / ROCKS.fall; k = 1 - u * 0.55; y -= o.h * u * u * 1.5; if (was <= ROCKS.rise + o.stand && o.w > 0.2 && Math.random() < 0.6) { this.crumble(o); } }
      }
      if (n < ROCKS.most) { this.m4.compose(this.p.set(o.x, y, o.z), this.q, this.s.set(o.w * k, o.h * k, o.w * k)); this.mesh.setMatrixAt(n, this.m4); this.mesh.setColorAt(n++, o.colour); }
      return true;
    });
    this.mesh.count = n; this.mesh.visible = n > 0; this.mesh.instanceMatrix.needsUpdate = true; this.mesh.instanceColor!.needsUpdate = true;
  }
  private crumble(o: Rock) { this.smoke.puff(o.x, o.z, 0.15, 1, o.ice ? 0xc8e4f4 : this.dust(), { size: o.w * 1.8, up: 0.35, out: 0.3, alpha: 0.4 }); }
}

// ---- dust and smoke ----

/** Four billows, painted in lumps lit from above (red: how light; green: how thick). */
function billows() {
  const S = 128, c = document.createElement('canvas'); c.width = c.height = S * 2; const g = c.getContext('2d')!; let s = 991; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  g.fillStyle = '#000'; g.fillRect(0, 0, S * 2, S * 2);
  for (let q = 0; q < 4; q++) {
    const X = (q % 2) * S + S / 2, Y = (q >> 1) * S + S / 2;
    const lumps = Array.from({ length: 26 }, () => { const a = r() * 6.28, d = Math.sqrt(r()) * 34; return [X + Math.cos(a) * d, Y + Math.sin(a) * d * 0.85, 11 + r() * 13]; }).sort((a, b) => a[1] - b[1]);
    for (const [x, y, R] of lumps) {
      const lit = 0.55 + 0.45 * (1 - (y - Y + 40) / 80), f = g.createRadialGradient(x - R * 0.25, y - R * 0.4, R * 0.1, x, y, R);
      const tone = (k: number, a: number) => `rgba(${Math.round(255 * Math.min(1, lit * k))},255,0,${a})`;
      f.addColorStop(0, tone(1.15, 0.75)); f.addColorStop(0.55, tone(0.85, 0.5)); f.addColorStop(1, tone(0.6, 0)); g.fillStyle = f; g.fillRect(x - R, y - R, R * 2, R * 2);
    }
  }
  const t = new THREE.CanvasTexture(c); t.minFilter = THREE.LinearMipmapLinearFilter; return t;
}
interface Puff { p: THREE.Vector3; v: THREE.Vector3; t: number; life: number; size: number; grow: number; turn: number; spin: number; alpha: number; colour: THREE.Color; cell: number }
const PUFFS = 90;

export class Smoke {
  private mesh: THREE.InstancedMesh; private look: THREE.InstancedBufferAttribute;
  private puffs: Puff[] = [];
  private m4 = new THREE.Matrix4(); private q = new THREE.Quaternion(); private z = new THREE.Vector3(0, 0, 1); private s = new THREE.Vector3();
  constructor(scene: THREE.Scene, private camera: THREE.Camera) {
    const g = new THREE.PlaneGeometry(2, 2); this.look = new THREE.InstancedBufferAttribute(new Float32Array(PUFFS * 2), 2).setUsage(THREE.DynamicDrawUsage) as THREE.InstancedBufferAttribute; g.setAttribute('aLook', this.look);
    this.mesh = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({
      uniforms: { map: { value: billows() } },
      vertexShader: `#include <common>
attribute vec2 aLook; varying vec2 vUv; varying vec3 vC; varying float vA; void main() { vUv = (uv + vec2(mod(aLook.y, 2.0), floor(aLook.y / 2.0))) * 0.5; vA = aLook.x; vC = instanceColor; vec3 transformed = position;
#include <project_vertex>
}`,
      // (It thins from its edges in, breaking up, rather than just fading.)
      fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying vec3 vC; varying float vA; void main() {
  vec4 m = texture2D(map, vUv); float k = smoothstep(1.0 - vA, 1.35 - vA * 0.6, m.g) * min(1.0, vA * 1.6);
  gl_FragColor = vec4(vC * (0.45 + 0.75 * m.r) * k, k); }`,
      transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    }), PUFFS);
    this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(PUFFS * 3), 3);
    this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; this.mesh.renderOrder = 4; scene.add(this.mesh);
  }
  /** `n` billows off the ground within `radius` m, rolling outward (`out` m/s) and rising (`up`). */
  puff(x: number, z: number, radius: number, n: number, colour: number, { size = 0.9, up = 0.6, out = 0.6, alpha = 0.5, life = 0.95, y = 0.35 } = {}) {
    const turn = Math.random() * 6.28;
    for (let k = 0; k < n; k++) {
      const a = turn + (k + Math.random() * 0.6) / n * 6.283, r = radius * rand(0.7, 1);
      if (this.puffs.length >= PUFFS) this.puffs.shift();
      this.puffs.push({ p: new THREE.Vector3(x + Math.sin(a) * r, y, z + Math.cos(a) * r), v: new THREE.Vector3(Math.sin(a) * out, up * rand(0.7, 1.4), Math.cos(a) * out), t: 0, life: life * rand(0.75, 1.25), size: size * rand(0.55, 0.85), grow: rand(1, 1.6), turn: Math.random() * 6.28, spin: rand(-0.7, 0.7), alpha: alpha * rand(0.8, 1.2), colour: raw(colour).multiplyScalar(rand(0.85, 1.1)), cell: Math.floor(Math.random() * 4) });
    }
  }
  update(dt: number) {
    if (!this.puffs.length) { this.mesh.visible = false; return; }
    let n = 0;
    this.puffs = this.puffs.filter(o => {
      if ((o.t += dt) >= o.life) return false;
      const k = o.t / o.life; o.p.addScaledVector(o.v, dt); o.v.multiplyScalar(1 - Math.min(1, dt * 2.2)); o.turn += o.spin * dt;
      this.m4.compose(o.p, this.q.setFromAxisAngle(this.z, o.turn).premultiply(this.camera.quaternion), this.s.setScalar(o.size * (0.6 + Math.sqrt(k) * o.grow)));
      this.mesh.setMatrixAt(n, this.m4); this.mesh.setColorAt(n, o.colour); this.look.setXY(n++, o.alpha * Math.min(1, k * 9) * (1 - k * k), o.cell);
      return true;
    });
    this.mesh.count = n; this.mesh.visible = n > 0; this.mesh.instanceMatrix.needsUpdate = true; this.mesh.instanceColor!.needsUpdate = true; this.look.needsUpdate = true;
  }
}

// ---- comets ----

const COMETS = 72;
/** What a spell in flight is made of: a burning head and its tail, a shard of ice, an orb of shadow (dark at its heart), a
 *  ball of light, a crackling spark, a thin dart, a lump of molten rock, or the streak behind an arrow. */
const MADE = ['fire', 'ice', 'shadow', 'holy', 'spark', 'dart', 'lava', 'arrow'] as const;
export type Made = typeof MADE[number];
/** Spells in flight and what falls from the sky: a white-hot head in its own colour and a tail of flame (or what else it's made of). Put in anew each frame. */
export class Comets {
  private mesh: THREE.InstancedMesh; private core: THREE.InstancedBufferAttribute; private made: THREE.InstancedBufferAttribute; private mat: THREE.ShaderMaterial;
  private n = 0; private m4 = new THREE.Matrix4(); private c = new THREE.Color();
  private eye = new THREE.Vector3(); private side = new THREE.Vector3(); private along = new THREE.Vector3(); private at = new THREE.Vector3();
  constructor(scene: THREE.Scene, private camera: THREE.Camera) {
    // (Across -1 to 1; along from the head's front, 1, back to its tail.)
    const g = new THREE.PlaneGeometry(2, 1); this.core = new THREE.InstancedBufferAttribute(new Float32Array(COMETS * 4), 4); g.setAttribute('aCore', this.core); this.made = new THREE.InstancedBufferAttribute(new Float32Array(COMETS), 1); g.setAttribute('aMade', this.made);
    this.mat = new THREE.ShaderMaterial({
      uniforms: { t: { value: 0 } },
      vertexShader: `#include <common>
attribute vec4 aCore; attribute float aMade; varying vec2 vP; varying vec3 vC, vK; varying float vS, vM, vT; void main() { vM = aMade; vT = aCore.w - 1.0; vP = vec2(position.x, (0.5 - position.y) * aCore.w - 1.0); vC = instanceColor; vK = aCore.rgb; vS = float(gl_InstanceID) * 7.3; vec3 transformed = position;
#include <project_vertex>
}`, // (vP.y: how far back along it, in heads: 0 the head's middle)
      fragmentShader: `uniform float t; varying vec2 vP; varying vec3 vC, vK; varying float vS, vM, vT;
float gH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float gN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(gH(i), gH(i + vec2(1.0, 0.0)), f.x), mix(gH(i + vec2(0.0, 1.0)), gH(i + vec2(1.0, 1.0)), f.x), f.y); }
void main() {
  int made = int(vM + 0.5);
  if (made > 0) {
    vec2 p = vP; float back = max(0.0, p.y), r = length(p), n = gN(vec2(p.x * 3.0 + vS, p.y * 1.4 - t * 10.0)), b = 0.0, h = 0.0, k = 0.8, go = clamp(back / vT, 0.0, 1.0);
    if (made == 1) { // (its point at the front, two long faces, frost trailing off it)
      float w = p.y < -0.1 ? (p.y + 1.0) * 0.5 : 0.45 * (1.0 - smoothstep(-0.1, 1.9, p.y)), m = smoothstep(w + 0.03, w - 0.05, abs(p.x)) * step(-1.0, p.y) * step(p.y, 1.9), mist = smoothstep(0.75 - go * 0.3, 0.0, abs(p.x) + (n - 0.5) * 0.6) * (1.0 - go) * smoothstep(0.6, 1.6, p.y);
      b = m * (p.x > 0.0 ? 1.1 : 0.6) + mist * 0.55 + smoothstep(1.0, 0.0, r) * 0.25; h = m * max(smoothstep(0.09, 0.0, abs(p.x)), smoothstep(0.1, 0.0, abs(w - abs(p.x))) * 0.7); k = 0.95; }
    else if (made == 2) { // (a dark heart ringed with its colour, wisps streaming back)
      float ang = atan(p.x, p.y), rim = smoothstep(0.95, 0.7, r + (n - 0.5) * 0.25) * smoothstep(0.25, 0.68, r), wisp = smoothstep(0.75 * (1.0 - go * 0.7), 0.05, abs(p.x + sin(p.y * 2.2 - t * 14.0) * 0.22 * go)) * (1.0 - go) * smoothstep(0.25, 0.75, n) * step(0.0, p.y);
      b = max(rim * (0.8 + 0.4 * sin(ang * 3.0 + t * 12.0)), wisp * 0.9); h = rim * smoothstep(0.6, 1.0, sin(ang * 3.0 + t * 12.0)) * 0.7; k = 0.8; float dark = smoothstep(0.62, 0.4, r); gl_FragColor = vec4(vC * b * (1.0 - dark * 0.7) + vK * h * (1.0 - dark), clamp(max(b * k, dark * 0.95), 0.0, 1.0)); return; }
    else if (made == 3) { // (a white-gold ball, four rays, a smooth tail)
      float ray = max(smoothstep(0.12, 0.0, abs(p.x)) , smoothstep(0.12, 0.0, abs(p.y))) * smoothstep(1.0, 0.2, r), tail = smoothstep(0.55 * (1.0 - go), 0.0, abs(p.x)) * (1.0 - go) * step(0.0, p.y);
      b = max(smoothstep(0.85, 0.2, r), max(ray, tail * 0.85)); h = max(smoothstep(0.5, 0.15, r), max(ray * 0.7, tail * tail * 0.5)); k = 0.65; }
    else if (made == 4) { float f = floor(t * 24.0) + vS, z = (gN(vec2(p.y * 2.3, f)) - 0.5) * 1.5 * min(1.0, back + 0.2), d1 = abs(p.x - z); b = max(smoothstep(0.8, 0.2, r) * 0.9, (smoothstep(0.26, 0.05, d1) + exp(-d1 * 5.0) * 0.3) * (1.0 - go) * step(0.0, p.y)); h = max(smoothstep(0.42, 0.1, r), smoothstep(0.12, 0.02, d1) * (1.0 - go) * step(0.0, p.y)); k = 0.6; } // (lightning)
    else if (made == 5) { float w = 0.4 * smoothstep(-1.0, -0.2, p.y) * (1.0 - go), m = smoothstep(w, w * 0.2, abs(p.x)); b = m + smoothstep(0.9, 0.0, r) * 0.35; h = m * smoothstep(0.3, 0.0, abs(p.x)) * (1.0 - go); k = 0.75; } // (a dart of the arcane)
    else if (made == 6) { float R = r + (gN(p * 3.0 + vS) - 0.5) * 0.35, rock = smoothstep(0.8, 0.72, R), crack = smoothstep(0.1, 0.0, abs(gN(p * 3.6 + vS * 2.0) - 0.5)); float fl = smoothstep(0.9 * (1.0 - go * 0.8), 0.1, abs(p.x) + (n - 0.5) * 0.5) * (1.0 - go) * step(-0.2, p.y); vec3 c = mix(vC * fl * (0.6 + n), mix(vec3(0.16, 0.08, 0.05), vK, crack), rock) + vC * 0.5 * smoothstep(1.0, 0.7, R) * (1.0 - rock); gl_FragColor = vec4(c, clamp(max(rock, fl * 0.75), 0.0, 1.0)); return; } // (molten rock)
    else { float w = 0.34 * (1.0 - go), m = smoothstep(w, 0.0, abs(p.x)) * smoothstep(-0.9, 0.0, p.y) * (1.0 - go); b = m; h = m * m * 0.8 * (1.0 - go); k = 0.6; } // (an arrow's streak)
    gl_FragColor = vec4(mix(vC * b, vK, clamp(h, 0.0, 1.0)), clamp(max(b * k, h * 0.9), 0.0, 1.0)); return;
  }
  float back = max(0.0, vP.y), d = length(vec2(vP.x, min(0.0, vP.y))), n = gN(vec2(vP.x * 2.6 + vS, vP.y * 1.1 - t * 9.0)) * 0.65 + gN(vec2(vP.x * 5.5 - vS, vP.y * 2.4 - t * 15.0)) * 0.35;
  float wide = max(0.08, 0.8 - back * 0.135), x = (d + (n - 0.5) * (0.25 + back * 0.22)) / wide;
  float flame = (1.0 - smoothstep(0.35, 1.0, x)) * (1.0 - smoothstep(1.5, 5.6, back + n * 1.6)), hot = 1.0 - smoothstep(0.1, 0.52, length(vP * vec2(1.0, 0.8)) + (n - 0.5) * 0.18);
  float halo = pow(max(0.0, 1.0 - length(vP * vec2(1.0, 0.75))), 2.0) * 0.5;
  vec3 col = vC * (flame * (0.55 + 0.75 * n) + halo) + mix(vC, vK, 0.7) * flame * smoothstep(0.55, 0.0, x) * exp(-back * 0.7) * 0.7 + vK * hot;
  gl_FragColor = vec4(col, clamp(flame * 0.7 + hot, 0.0, 1.0)); }`,
      transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    });
    this.mesh = new THREE.InstancedMesh(g, this.mat, COMETS); this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(COMETS * 3), 3);
    this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; this.mesh.renderOrder = 6; scene.add(this.mesh);
  }
  /** One this frame: its head's middle, which way it's going, its head's radius, and how long its tail is (in heads). */
  put(pos: THREE.Vector3, dir: THREE.Vector3, size: number, colour: number, core: number, tail = 5, made: Made = 'fire') {
    if (this.n >= COMETS) return;
    const n = this.n++, long = tail + 1;
    this.along.copy(dir).normalize(); this.eye.copy(this.camera.position).sub(pos).normalize(); this.side.crossVectors(this.along, this.eye).normalize(); this.eye.crossVectors(this.side, this.along);
    this.at.copy(pos).addScaledVector(this.along, size - long * size / 2);
    this.m4.makeBasis(this.side.multiplyScalar(size), this.along.multiplyScalar(long * size), this.eye).setPosition(this.at);
    this.mesh.setMatrixAt(n, this.m4); this.mesh.setColorAt(n, raw(colour, this.c)); raw(core, this.c); this.core.setXYZW(n, this.c.r, this.c.g, this.c.b, long); this.made.setX(n, MADE.indexOf(made));
  }
  /** Drawn, and ready for the next frame's. */
  update(dt: number) {
    this.mat.uniforms.t.value = (this.mat.uniforms.t.value + dt) % 100; this.mesh.count = this.n; this.mesh.visible = this.n > 0;
    if (this.n) { this.mesh.instanceMatrix.needsUpdate = true; this.mesh.instanceColor!.needsUpdate = true; this.core.needsUpdate = true; this.made.needsUpdate = true; }
    this.n = 0;
  }
}
