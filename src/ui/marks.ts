// The shapes a move strikes with (Steve, 2026-12-24: every ability its own look, after WoW's): claws, blades, hammers,
// jaws, wings, tongues of fire, blood, crystals; and what runs from one to another, lightning and beams. Each shape is
// drawn by its own few lines in one shader, on a flat square facing the camera (or lying on the ground), all of them one
// instanced mesh, so a pack burning and bleeding is one draw; the beams are a second.
import * as THREE from 'three';

const raw = (hex: number, out: THREE.Color) => out.setHex(hex, THREE.LinearSRGBColorSpace);
/** What each shape is, in the order the shader knows them. */
const SHAPES = ['slash', 'claw', 'star', 'hammer', 'bite', 'wing', 'flame', 'blood', 'wave', 'blade', 'sun', 'void', 'shield', 'skull', 'crystal', 'leaf', 'drop', 'rune', 'gust'] as const;
export type Shape = typeof SHAPES[number];
const MARKS = 140, BEAMS = 20;

const NOISE = `float gH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float gN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(gH(i), gH(i + vec2(1.0, 0.0)), f.x), mix(gH(i + vec2(0.0, 1.0)), gH(i + vec2(1.0, 1.0)), f.x), f.y); }`;
const over = { transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor } as const; // (glow.ts: keeps its own colour over bright grass)

// Each shape gives `b`, its body (its colour), `h`, its hot part (its second colour), and `k`, how much it hides what's behind.
const FRAG = `uniform float time; varying vec2 vP; varying vec3 vC, vK; varying vec4 vA;
${NOISE}
float box(vec2 p, vec2 s, float r) { vec2 d = abs(p) - s; return length(max(d, 0.0)) + min(max(d.x, d.y), 0.0) - r; }
float ink(float d, float w) { return 1.0 - smoothstep(-w, w, d); }
// (a cut: a thin crescent, drawn from its left end to its right, t 0 to 1)
vec2 cut(vec2 p, float bend, float thick, float t) {
  float x = p.x, y = p.y + bend * x * x - bend * 0.35, w = thick * max(0.0, 1.0 - x * x) , head = -1.1 + min(1.0, t * 4.0) * 2.3, tail = -1.3 + max(0.0, t * 1.9 - 0.7) * 2.2;
  float on = smoothstep(head, head - 0.12, x) * smoothstep(tail, tail + 0.5, x);
  on *= step(abs(x), 0.985); float b = smoothstep(w, w * 0.25, y > 0.0 ? y * 1.7 : -y * 0.55) * step(0.012, w); return vec2(b, smoothstep(w * 0.42, 0.0, abs(y - w * 0.12)) * step(0.012, w)) * on; }
void main() {
  vec2 p = vP; float t = vA.y, s = vA.w, b = 0.0, h = 0.0, k = 0.8, r = length(p), a = atan(p.x, p.y); int kind = int(vA.x + 0.5); float out1 = 1.0 - t * t;
  if (kind == 0) { vec2 c = cut(p, 0.55, 0.34, t); b = c.x * (0.65 + 0.5 * gN(vec2(p.x * 3.0 + s, p.y * 14.0))); h = c.y; }
  else if (kind == 1) { // (three gouges side by side, the middle one longest, torn from top to bottom)
    for (int i = -1; i <= 1; i++) { float f = float(i); vec2 q = vec2(-(p.y + abs(f) * 0.1) / (1.0 - abs(f) * 0.16), p.x - f * 0.42 - 0.05 * f * p.y); vec2 c = cut(q, 0.22, 0.2, clamp(t * 1.15 - 0.05 * (f + 1.0), 0.0, 1.0)); b = max(b, c.x); h = max(h, c.y); } }
  else if (kind == 2) { // (a blow landing: spikes of light, no two as long)
    float n = 9.0, q = a / 6.2832 * n, i = floor(q), f = abs(fract(q) - 0.5) * 2.0, len = mix(0.45, 1.0, gH(vec2(mod(i, n), s))) * (0.5 + min(1.0, t * 5.0) * 0.5), ray = smoothstep(1.0, 0.0, r / len) * smoothstep(0.62 * (1.0 - r / len) + 0.02, 0.0, 1.0 - f) ;
    float core = smoothstep(0.42, 0.0, r); b = max(ray, core) * out1; h = max(core * core, ray * ray * 0.7) * (1.0 - t); k = 0.55; }
  else if (kind == 3) { // (a war hammer of light, its head up)
    float haft = box(p + vec2(0.0, 0.32), vec2(0.045, 0.5), 0.02), head = box(p - vec2(0.0, 0.42), vec2(0.4, 0.2), 0.05), band = min(box(p - vec2(0.0, 0.42), vec2(0.1, 0.25), 0.03), min(box(p - vec2(0.42, 0.42), vec2(0.03, 0.26), 0.03), box(p - vec2(-0.42, 0.42), vec2(0.03, 0.26), 0.03)));
    float d = min(haft, min(head, band)); b = ink(d, 0.03) * 0.95 + exp(-max(d, 0.0) * 7.0) * 0.5; h = ink(band, 0.03) * 0.8 + ink(abs(d + 0.05) - 0.012, 0.03) * 0.7; b *= 1.0 - smoothstep(0.6, 1.0, t); h *= 1.0 - smoothstep(0.6, 1.0, t); }
  else if (kind == 4) { // (jaws: two rows of fangs snapping to)
    float open = 0.62 * (1.0 - smoothstep(0.0, 0.28, t)) + 0.02, on = 1.0 - smoothstep(0.5, 1.0, t);
    float y = abs(p.y) - open + p.x * p.x * 0.35, u = p.x * 4.0 + (p.y > 0.0 ? 0.0 : 0.5), f = abs(fract(u) - 0.5) * 2.0, big = mix(0.32, 0.6, step(0.8, abs(p.x) * 2.0) * step(abs(p.x), 0.72));
    float tooth = smoothstep(0.05, -0.05, f - y / big) * step(0.0, y) * smoothstep(0.74, 0.7, abs(p.x)), gum = smoothstep(big + 0.12, big, y) * smoothstep(big - 0.1, big, y) * smoothstep(0.78, 0.7, abs(p.x));
    h = tooth * step(y, big) * on; b = max(gum, h) * on; }
  else if (kind == 5) { // (one wing, its shoulder at the left, long feathers sweeping up and out)
    vec2 q = vec2(p.x * 0.5 + 0.5, p.y); float beat = 0.05 * sin(time * 2.6); q.y -= q.x * (0.45 + beat);
    for (int i = 0; i < 7; i++) { float f = float(i) / 6.0; vec2 o = vec2(0.02 + f * 0.36, 0.12 + f * 0.3 - f * f * 0.12); float an = mix(-1.9, 0.18, f) , len = mix(0.4, 0.62, f); vec2 d = q - o, e = vec2(cos(an), sin(an)); float x = dot(d, e) / len, y = dot(d, vec2(-e.y, e.x)) + 0.05 * x * x; float w = 0.125 * smoothstep(0.0, 0.3, x) * sqrt(max(0.0, 1.0 - x)); float m = smoothstep(w + 0.012, w - 0.02, abs(y)) * step(0.0, x) * step(x, 1.0); b = max(b, m * (0.62 + 0.38 * x)); h = max(h, m * smoothstep(0.02, 0.0, abs(y)) * 0.8 + m * smoothstep(0.75, 1.0, x) * 0.5); }
    float arm = smoothstep(0.075, 0.03, abs(q.y - 0.14 - q.x * 0.85 + q.x * q.x * 0.7)) * step(0.0, q.x) * step(q.x, 0.5); b = max(b, arm); h = max(h, arm * 0.8); b *= smoothstep(0.0, 0.12, t) * (1.0 - smoothstep(0.85, 1.0, t)); h *= b; k = 0.6; }
  else if (kind == 6) { // (a tongue of fire, licking up)
    float y = p.y * 0.5 + 0.5, n = gN(vec2(p.x * 2.4 + s, y * 2.2 - time * 3.4)) * 0.6 + gN(vec2(p.x * 5.0 - s, y * 4.5 - time * 5.5)) * 0.4, w = 1.15 * pow(y, 0.6) * pow(max(0.0, 1.0 - y), 1.15) * (0.75 + 0.5 * n), x = abs(p.x + (n - 0.5) * 1.1 * y);
    float f = smoothstep(w, w * 0.45, x) * smoothstep(1.0, 0.7, y + (n - 0.5) * 0.7) * smoothstep(0.02, 0.2, y); b = f * mix(1.15, 0.62, y); h = smoothstep(w * 0.5, 0.0, x) * smoothstep(0.62, 0.12, y + (n - 0.5) * 0.4) * f * 0.85; float e = smoothstep(0.0, 0.12, t) * (1.0 - smoothstep(0.7, 1.0, t)); b *= e; h *= e; k = 0.65; }
  else if (kind == 7) { // (blood: drops flung out and falling)
    for (int i = 0; i < 9; i++) { float f = float(i), an = gH(vec2(f, s)) * 6.2832, sp = mix(0.35, 1.0, gH(vec2(s, f + 3.0))); vec2 o = vec2(sin(an), cos(an) * 0.8 + 0.25) * sp * (1.0 - pow(1.0 - t, 2.5)) * 0.9; o.y -= t * t * 0.75; float R = mix(0.05, 0.14, gH(vec2(f + 7.0, s))) * (1.0 - t * 0.5); vec2 d = p - o; float m = smoothstep(R, R * 0.6, length(d * vec2(1.0, 0.75))); b = max(b, m); h = max(h, smoothstep(R * 0.4, 0.0, length(d - vec2(-0.3, 0.35) * R)) * 0.45); }
    b *= 1.0 - smoothstep(0.7, 1.0, t); h *= b; k = 1.0; }
  else if (kind == 8) { // (a roar: broken waves of sound going out)
    float e = (r - t * 0.35) * 4.2, w = fract(e - 0.2), on = smoothstep(0.12, 0.3, r) * smoothstep(min(1.0, 0.25 + t * 1.6), min(1.0, 0.25 + t * 1.6) - 0.15, r), wob = gN(vec2(cos(a), sin(a)) * 5.0 + vec2(s, r * 3.0)); b = smoothstep(0.5, 0.95, w) * smoothstep(1.0, 0.95, w) * on * smoothstep(0.28, 0.6, wob) * out1; h = b * smoothstep(0.85, 0.97, w) * 0.7; k = 0.45; }
  else if (kind == 9) { // (a throwing knife, point up)
    float w = 0.13 * smoothstep(1.0, 0.35, p.y), blade = p.y > -0.1 && p.y < 1.0 ? abs(p.x) - w : 1.0, grip = box(p + vec2(0.0, 0.5), vec2(0.045, 0.32), 0.02), guard = box(p + vec2(0.0, 0.13), vec2(0.2, 0.03), 0.02); b = max(ink(blade, 0.02) * (p.x > 0.0 ? 1.0 : 0.62), max(ink(grip, 0.02) * 0.35, ink(guard, 0.02) * 0.7)); h = ink(abs(blade) - 0.012, 0.015) * step(-0.1, p.y) * 0.8; float e = 1.0 - smoothstep(0.75, 1.0, t); b *= e; h *= e; k = 1.0; }
  else if (kind == 10) { // (holy light: a bright disc and long rays turning)
    float ray = pow(0.5 + 0.5 * cos(a * 8.0 + s + time * 0.7), 6.0) * 0.8 + pow(0.5 + 0.5 * cos(a * 8.0 + s + 3.14 - time * 0.5), 10.0) * 0.6, reach = min(1.0, 0.3 + t * 4.0); float halo = smoothstep(0.05, 0.0, abs(r - 0.5 * reach) - 0.012), disc = smoothstep(0.34, 0.12, r); b = (ray * smoothstep(reach, 0.1, r) + halo * 0.8 + disc) * out1; h = (disc + halo * 0.5 + ray * smoothstep(0.6, 0.0, r) * 0.6) * out1; k = 0.55; }
  else if (kind == 11) { // (shadow: a swirl drawing in on a dark heart)
    float R = r + 0.02, turn = a + 3.2 * log(R + 0.15) + time * 3.0 + t * 4.0, arms = 0.5 + 0.5 * sin(turn * 3.0 + gN(p * 4.0 + s) * 2.5), body = smoothstep(1.0, 0.25, r + (gN(vec2(a * 2.0, time * 2.0 + s)) - 0.5) * 0.3), e = smoothstep(0.0, 0.12, t) * (1.0 - smoothstep(0.6, 1.0, t)); b = body * (0.25 + 0.95 * arms) * smoothstep(0.05, 0.35, r) * e; h = body * smoothstep(0.75, 1.0, arms) * smoothstep(0.1, 0.3, r) * 0.55 * e; k = 1.2 * body * e / max(0.001, b + 0.001); k = min(k, 3.0); }
  else if (kind == 12) { // (a round shield with a star on it, seen a little from the side)
    vec2 q = p * vec2(1.15, 1.15); float R = length(q), an = atan(q.x, q.y), st = cos(3.14159 / 5.0) / cos(mod(an + 6.2832, 6.2832 / 5.0) - 3.14159 / 5.0), star = R - 0.5 * mix(0.55, 1.05, abs(mod(an / 6.2832 * 5.0 + 5.0, 1.0) - 0.5) * 2.0); b = ink(R - 0.88, 0.02) * (R > 0.7 ? 1.0 : 0.55) ; h = max(ink(star, 0.02), ink(abs(R - 0.79) - 0.05, 0.02) * 0.6); b += exp(-max(0.0, R - 0.85) * 14.0) * 0.4 * step(0.85, R); float e = 1.0 - smoothstep(0.8, 1.0, t); b *= e; h *= e; k = 0.95; }
  else if (kind == 13) { // (a skull of shadow, its eyes burning)
    vec2 q = vec2(abs(p.x), p.y); float dome = length((p - vec2(0.0, 0.18)) * vec2(1.0, 0.95)) - 0.56, jaw = box(p + vec2(0.0, 0.48), vec2(0.24, 0.2), 0.06), d = min(dome, jaw), eye = length((q - vec2(0.23, 0.08)) * vec2(1.0, 1.15)) - 0.15, nose = length((q - vec2(0.04, -0.17)) * vec2(1.3, 0.8)) - 0.06, teeth = max(abs(p.y + 0.52) - 0.17, abs(fract(p.x * 6.0) - 0.5) * 0.16 - 0.012); float hole = max(ink(eye, 0.03), max(ink(nose, 0.02), ink(teeth, 0.012))); float e = smoothstep(0.0, 0.15, t) * (1.0 - smoothstep(0.55, 1.0, t)); b = (ink(d, 0.03) * (1.0 - hole * 0.92) * (0.7 + 0.4 * p.y) + exp(-max(d, 0.0) * 6.0) * 0.35 * step(0.0, d)) * e; h = smoothstep(0.0, -0.13, eye) * 1.2 * e + ink(d, 0.03) * (1.0 - hole) * 0.12 * e; k = 1.0; }
  else if (kind == 14) { // (ice bursting out: six-sided spikes, one face lit)
    float n = 8.0, q = a / 6.2832 * n + s, i = floor(q), f = (fract(q) - 0.5) * 2.0, len = mix(0.5, 1.0, gH(vec2(mod(i - floor(s), n), 5.0))) * min(1.0, 0.35 + t * 6.0), w = 0.6 * smoothstep(1.0, 0.55, r / len) * smoothstep(0.02, 0.4, r / len) + 0.05, m = smoothstep(w + 0.06, w - 0.04, abs(f)) * step(r, len); b = m * (f > 0.0 ? 1.0 : 0.68) * out1; h = (m * smoothstep(0.12, 0.0, abs(f)) * 0.7 + smoothstep(0.3, 0.0, r) * (1.0 - t)) * out1; k = 0.85; }
  else if (kind == 15) { float w = 0.42 * sqrt(max(0.0, 1.0 - p.y * p.y)) * (0.75 - 0.25 * p.y), x = p.x + 0.12 * p.y * p.y; float m = smoothstep(w + 0.05, w - 0.02, abs(x)); b = m * (x > 0.0 ? 1.0 : 0.72); h = m * smoothstep(0.06, 0.0, abs(x)) * 0.5; float e = 1.0 - smoothstep(0.65, 1.0, t); b *= e; h *= e; k = 1.0; } // (a leaf)
  else if (kind == 16) { float d = length(p) , rim = smoothstep(1.0, 0.86, d); b = rim * (0.35 + 0.75 * smoothstep(0.4, 0.95, d)); h = smoothstep(0.3, 0.0, length(p - vec2(-0.35, 0.4))) * 0.9; float e = 1.0 - smoothstep(0.8, 1.0, t); b *= e; h *= e; k = 0.8; } // (a bubble, or a drop)
  else if (kind == 17) { // (a spell broken: its circle cracked across and flying apart)
    float side = sign(p.x * 0.8 + p.y * 0.6), go = max(0.0, t - 0.2); vec2 q = p - side * vec2(0.8, 0.6) * go * 0.45; float R = length(q), A = atan(q.x, q.y), ring = smoothstep(0.045, 0.01, abs(R - 0.6)) + smoothstep(0.03, 0.008, abs(R - 0.43)), tick = smoothstep(0.4, 0.8, sin(A * 9.0 + s)) * smoothstep(0.07, 0.05, abs(R - 0.515)), gap = smoothstep(0.02, 0.07, abs(q.x * 0.8 + q.y * 0.6)); float slashy = smoothstep(0.05, 0.0, abs(p.x * 0.8 + p.y * 0.6)) * smoothstep(1.0, 0.2, r) * (1.0 - smoothstep(0.0, 0.45, t)); b = max((ring + tick * 0.8) * mix(1.0, gap, step(0.12, t)), slashy) * out1; h = max(slashy, ring * 0.35 * (1.0 - t)) ; k = 0.7; }
  else { for (int i = 0; i < 4; i++) { float f = float(i), R0 = 0.42 + 0.15 * f, tr = fract(a / 6.2832 + time * (1.5 - f * 0.2) + s + f * 0.37), wob = 0.03 * sin(a * 3.0 + s + f), line = smoothstep(0.07 * tr + 0.012, 0.0, abs(r - R0 - wob)) * tr * tr * smoothstep(1.0, 0.94, tr); b = max(b, line); h = max(h, line * smoothstep(0.7, 0.95, tr) * 0.8); }
    float e = smoothstep(0.0, 0.15, t) * (1.0 - smoothstep(0.6, 1.0, t)); b *= e; h *= e; k = 0.6; } // (wind going round)
  b = clamp(b, 0.0, 1.3); h = clamp(h, 0.0, 1.0);
  vec3 col = mix(vC * b, vK, h); float hide = clamp(max(b * k, h * 0.9), 0.0, 1.0);
  gl_FragColor = vec4(col, hide) * vA.z; if (gl_FragColor.a + col.r + col.g + col.b < 0.004) discard; }`;

interface Mark { shape: Shape; x: number; y: number; z: number; size: number; colour: number; core: number; t: number; life: number; delay: number; alpha: number; turn: number; flat: boolean; wide: number; vx: number; vy: number; vz: number; grow: number; seed: number; spin: number }
export interface MarkOpts { core?: number; life?: number; delay?: number; alpha?: number; turn?: number; flat?: boolean; wide?: number; vx?: number; vy?: number; vz?: number; grow?: number; spin?: number }

export class Marks {
  private mesh: THREE.InstancedMesh; private look: THREE.InstancedBufferAttribute; private core: THREE.InstancedBufferAttribute; private mat: THREE.ShaderMaterial;
  private list: Mark[] = []; private n = 0;
  private m4 = new THREE.Matrix4(); private q = new THREE.Quaternion(); private p = new THREE.Vector3(); private s = new THREE.Vector3(); private c = new THREE.Color();
  private z = new THREE.Vector3(0, 0, 1); private lying = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2);
  constructor(scene: THREE.Scene, private camera: THREE.Camera) {
    const g = new THREE.PlaneGeometry(2, 2), dyn = (k: number) => new THREE.InstancedBufferAttribute(new Float32Array(MARKS * k), k).setUsage(THREE.DynamicDrawUsage) as THREE.InstancedBufferAttribute;
    this.look = dyn(4); this.core = dyn(3); g.setAttribute('aLook', this.look); g.setAttribute('aCore', this.core);
    this.mat = new THREE.ShaderMaterial({ uniforms: { time: { value: 0 } }, vertexShader: `#include <common>
attribute vec4 aLook; attribute vec3 aCore; varying vec2 vP; varying vec3 vC, vK; varying vec4 vA; void main() { vP = position.xy; vC = instanceColor; vK = aCore; vA = aLook; vec3 transformed = position;
#include <project_vertex>
}`, fragmentShader: FRAG, ...over });
    this.mesh = new THREE.InstancedMesh(g, this.mat, MARKS); this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(MARKS * 3), 3);
    this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; this.mesh.renderOrder = 7; scene.add(this.mesh);
  }
  /** One this frame, `t` (0 to 1) of the way through: facing the camera, a little nearer it than where it stands so what it strikes doesn't hide it, turned by `turn`; or `flat` on the ground. */
  put(shape: Shape, x: number, y: number, z: number, size: number, colour: number, core: number, t: number, alpha = 1, turn = 0, seed = 0, flat = false, wide = 1, near = 0.7) { // (`near`: how much nearer the camera, m)
    if (this.n >= MARKS) return;
    const n = this.n++;
    this.q.setFromAxisAngle(this.z, turn); this.p.set(x, y, z);
    if (flat) this.q.premultiply(this.lying);
    else { this.q.premultiply(this.camera.quaternion); this.p.add(this.s.copy(this.camera.position).sub(this.p).normalize().multiplyScalar(near)); }
    this.mesh.setMatrixAt(n, this.m4.compose(this.p, this.q, this.s.set(size * wide, size, size)));
    this.mesh.setColorAt(n, raw(colour, this.c)); raw(core, this.c); this.core.setXYZ(n, this.c.r, this.c.g, this.c.b); this.look.setXYZW(n, SHAPES.indexOf(shape), Math.min(1, t), alpha, seed);
  }
  /** One that plays by itself for `life` s (after `delay`), moving at `v` and growing by `grow` over its life. */
  add(shape: Shape, x: number, y: number, z: number, size: number, colour: number, { core = 0xffffff, life = 0.4, delay = 0, alpha = 1, turn = 0, flat = false, wide = 1, vx = 0, vy = 0, vz = 0, grow = 0, spin = 0 }: MarkOpts = {}) {
    if (this.list.length >= MARKS) this.list.shift();
    this.list.push({ shape, x, y, z, size, colour, core, t: 0, life, delay, alpha, turn, flat, wide, vx, vy, vz, grow, spin, seed: Math.random() * 20 });
  }
  /** Drawn, and ready for the next frame's. */
  update(dt: number) {
    this.mat.uniforms.time.value = (this.mat.uniforms.time.value + dt) % 200;
    this.list = this.list.filter(o => {
      if ((o.delay -= dt) > 0) return true;
      if ((o.t += dt) >= o.life) return false;
      const k = o.t / o.life; o.x += o.vx * dt; o.y += o.vy * dt; o.z += o.vz * dt; o.turn += o.spin * dt;
      this.put(o.shape, o.x, o.y, o.z, o.size * (1 + o.grow * k), o.colour, o.core, k, o.alpha, o.turn, o.seed, o.flat, o.wide);
      return true;
    });
    this.mesh.count = this.n; this.mesh.visible = this.n > 0;
    if (this.n) { this.mesh.instanceMatrix.needsUpdate = true; this.mesh.instanceColor!.needsUpdate = true; this.look.needsUpdate = true; this.core.needsUpdate = true; }
    this.n = 0;
  }
}

/** `bolt`: lightning, jagged, forking and jumping; `drain`: strands of light winding back along it; `ray`: a straight shaft of light; `pillar`: light standing on the ground, thinning upwards. */
export type BeamKind = 'bolt' | 'drain' | 'ray' | 'pillar';
interface Beam { from: () => THREE.Vector3; to: () => THREE.Vector3; kind: number; colour: number; core: number; t: number; life: number; delay: number; width: number; seed: number; held?: () => boolean }
export class Beams {
  private mesh: THREE.InstancedMesh; private look: THREE.InstancedBufferAttribute; private core: THREE.InstancedBufferAttribute; private mat: THREE.ShaderMaterial;
  private list: Beam[] = []; private m4 = new THREE.Matrix4(); private c = new THREE.Color();
  private along = new THREE.Vector3(); private side = new THREE.Vector3(); private eye = new THREE.Vector3(); private at = new THREE.Vector3();
  constructor(scene: THREE.Scene, private camera: THREE.Camera) {
    const g = new THREE.PlaneGeometry(2, 1, 1, 6), dyn = (k: number) => new THREE.InstancedBufferAttribute(new Float32Array(BEAMS * k), k).setUsage(THREE.DynamicDrawUsage) as THREE.InstancedBufferAttribute; // (cut along its length, to lie on the hills)
    this.look = dyn(4); this.core = dyn(4); g.setAttribute('aLook', this.look); g.setAttribute('aCore', this.core);
    this.mat = new THREE.ShaderMaterial({ uniforms: { time: { value: 0 } }, vertexShader: `#include <common>
attribute vec4 aLook, aCore; varying vec2 vP; varying vec3 vC, vK; varying vec4 vA; varying float vL; void main() { vP = vec2(position.x, position.y + 0.5); vC = instanceColor; vK = aCore.rgb; vL = aCore.w; vA = aLook; vec3 transformed = position;
#include <project_vertex>
}`, // (vP: across -1 to 1, along 0 to 1; vL: how many times as long as wide)
      fragmentShader: `uniform float time; varying vec2 vP; varying vec3 vC, vK; varying vec4 vA; varying float vL;
${NOISE}
float jag(float y, float s) { return (gN(vec2(y * 1.1, s)) - 0.5) * 1.1 + (gN(vec2(y * 3.1, s + 9.0)) - 0.5) * 0.55 + (gN(vec2(y * 8.0, s + 21.0)) - 0.5) * 0.2; }
void main() {
  float y = vP.y * vL, x = vP.x, t = vA.y, s = vA.w, ends = smoothstep(0.0, 0.06, vP.y) * smoothstep(1.0, 0.94, vP.y), b = 0.0, h = 0.0; int kind = int(vA.x + 0.5);
  if (kind == 0) { float f = floor(time * 22.0) + s * 7.0, pin = min(1.0, min(vP.y, 1.0 - vP.y) * 7.0), d = abs(x - jag(y, f) * pin), d2 = abs(x - (jag(y + 40.0, f + 3.0) * 1.35) * pin); float on = smoothstep(min(1.0, t * 9.0), min(1.0, t * 9.0) - 0.05, vP.y + step(1.0, t * 9.0) * -0.1) * (1.0 - smoothstep(0.55, 1.0, t)) * (0.7 + 0.3 * gH(vec2(f, 1.0)));
    b = (smoothstep(0.16, 0.04, d) + exp(-d * 5.0) * 0.55 + smoothstep(0.09, 0.02, d2) * 0.6 * step(0.35, gN(vec2(y * 1.3, f)))) * on; h = smoothstep(0.075, 0.02, d) * on; }
  else if (kind == 1) { float on = smoothstep(0.0, 0.12, t) * (1.0 - smoothstep(0.75, 1.0, t)) * ends; for (int i = 0; i < 3; i++) { float f = float(i), c = 0.42 * sin(y * 0.9 + time * 9.0 + f * 2.094) * (0.5 + 0.5 * sin(vP.y * 3.14159)), d = abs(x - c), pulse = 0.55 + 0.45 * sin(y * 1.7 + time * 16.0 + f * 1.7); b += (smoothstep(0.26, 0.05, d) * 0.65 + exp(-d * 4.0) * 0.22) * pulse; h += smoothstep(0.1, 0.02, d) * pulse * 0.7; } b *= on; h *= on; }
  else if (kind == 3) { float up = pow(1.0 - vP.y, 1.25) * smoothstep(0.0, 0.05, vP.y), on = smoothstep(0.0, 0.12, t) * (1.0 - t * t) * up, d = abs(x) * (1.0 + t * 0.4), n = gN(vec2(x * 5.0 + s, y * 0.9 - time * 6.0)), f = gN(vec2(x * 13.0 - s, y * 0.35 - time * 3.0)); b = pow(max(0.0, 1.0 - d), 1.3) * (0.3 + 0.55 * n + 0.45 * f) * on; h = smoothstep(0.3, 0.0, d) * (0.25 + 0.5 * f) * on; gl_FragColor = vec4(mix(vC * b * 1.25, vK, min(1.0, h)), clamp(max(b * 0.55, h * 0.8), 0.0, 1.0)); return; }
  else { float on = smoothstep(0.0, 0.1, t) * (1.0 - t * t) * ends, d = abs(x), n = gN(vec2(x * 7.0 + s, y * 0.5 - time * 7.0)); b = smoothstep(1.0, 0.1, d) * (0.5 + 0.7 * n) * on; h = smoothstep(0.38, 0.05, d) * on; }
  b = min(b, 1.2); h = clamp(h, 0.0, 1.0); gl_FragColor = vec4(mix(vC * b, vK, h), clamp(max(b * 0.7, h), 0.0, 1.0)); }`, ...over });
    this.mesh = new THREE.InstancedMesh(g, this.mat, BEAMS); this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(BEAMS * 3), 3);
    this.mesh.count = 0; this.mesh.visible = false; this.mesh.frustumCulled = false; this.mesh.renderOrder = 8; scene.add(this.mesh);
  }
  /** One from one spot to another (asked each frame, so it follows who holds it), `width` m to each side. */
  /** (`held`: it stays at its brightest while that's so, a channelled spell's, then fades.) */
  add(kind: BeamKind, from: () => THREE.Vector3, to: () => THREE.Vector3, colour: number, core = 0xffffff, life = 0.3, width = 0.55, delay = 0, held?: () => boolean) {
    if (this.list.length >= BEAMS) this.list.shift();
    this.list.push({ from, to, kind: kind === 'bolt' ? 0 : kind === 'drain' ? 1 : kind === 'ray' ? 2 : 3, colour, core, t: 0, life, delay, width, seed: Math.random() * 20, ...(held ? { held } : {}) });
  }
  update(dt: number) {
    if (!this.list.length) { this.mesh.visible = false; return; }
    this.mat.uniforms.time.value = (this.mat.uniforms.time.value + dt) % 200;
    let n = 0;
    this.list = this.list.filter(o => {
      if ((o.delay -= dt) > 0) return true;
      if (o.held && o.t + dt > o.life / 2) { if (o.held()) o.t = o.life / 2 - dt; else delete o.held; }
      if ((o.t += dt) >= o.life) return false;
      const a = o.from(); this.at.copy(a); this.along.copy(o.to()).sub(this.at); const long = Math.max(0.1, this.along.length());
      this.at.addScaledVector(this.along, 0.5); this.along.divideScalar(long); this.eye.copy(this.camera.position).sub(this.at).normalize(); this.side.crossVectors(this.along, this.eye).normalize(); this.eye.crossVectors(this.side, this.along);
      this.mesh.setMatrixAt(n, this.m4.makeBasis(this.side.multiplyScalar(o.width), this.along.multiplyScalar(long), this.eye).setPosition(this.at));
      this.mesh.setColorAt(n, raw(o.colour, this.c)); raw(o.core, this.c); this.core.setXYZW(n, this.c.r, this.c.g, this.c.b, long / o.width); this.look.setXYZW(n++, o.kind, o.t / o.life, 1, o.seed);
      return true;
    });
    this.mesh.count = n; this.mesh.visible = n > 0;
    if (n) { this.mesh.instanceMatrix.needsUpdate = true; this.mesh.instanceColor!.needsUpdate = true; this.look.needsUpdate = true; this.core.needsUpdate = true; }
  }
}
