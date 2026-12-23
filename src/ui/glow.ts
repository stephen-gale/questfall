// The glowing shapes skills are drawn with (the premium look's third step, Steve 2026-12-23), after Diablo Immortal's:
// a sweep or a ring in three tones (its colour deep at the back, bright, then white-hot along the edge) with streaks in
// it; the mark a big blow leaves on the ground, scorched with cracks that glow in the skill's colour and cool; and
// ground that burns. Each lets as much of what's behind through as it wants (premultiplied), so a skill keeps its own
// colour over bright grass, where plain added light turns everything yellow.
import * as THREE from 'three';

/** A colour as it's drawn on the screen (these shaders write screen colours, not light). */
const raw = (hex: number) => new THREE.Color().setHex(hex, THREE.LinearSRGBColorSpace);
export type GlowMat = THREE.ShaderMaterial & { uniforms: { c: { value: THREE.Color }; t: { value: number }; a: { value: number } } };
export function tint(m: THREE.ShaderMaterial, colour: number) { (m.uniforms.c.value as THREE.Color).setHex(colour, THREE.LinearSRGBColorSpace); }

const VERT = `#include <common>
varying vec2 vUv; void main() { vUv = uv; vec3 transformed = position;
#include <project_vertex>
}`; // (the standard chunk, so the hills lift it as they do all else: terrain.ts)
const NOISE = `float gH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float gN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(gH(i), gH(i + vec2(1.0, 0.0)), f.x), mix(gH(i + vec2(0.0, 1.0)), gH(i + vec2(1.0, 1.0)), f.x), f.y); }`;
const make = (fragment: string, uniforms: Record<string, THREE.IUniform> = {}) => new THREE.ShaderMaterial({
  uniforms: { c: { value: raw(0xffffff) }, t: { value: 0 }, a: { value: 1 }, ...uniforms },
  vertexShader: VERT, fragmentShader: `uniform vec3 c; uniform float t, a; varying vec2 vUv;\n${NOISE}\n${fragment}`,
  transparent: true, depthWrite: false, side: THREE.DoubleSide,
  blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
}) as GlowMat;

/** A sweep: u along it, v across (1 the edge). It's drawn from one end to the other, then thins away towards the edge. */
export const sweepMat = () => make(`void main() {
  float head = min(1.0, 0.25 + t * 3.0), tail = max(0.0, t * 1.4 - 0.6);
  float along = smoothstep(tail - 0.02, tail + 0.35, vUv.x) * (1.0 - smoothstep(head - 0.06, head + 0.01, vUv.x));
  float ends = smoothstep(0.0, 0.18, vUv.x) * smoothstep(1.0, 0.9, vUv.x);
  // (A crescent: full in its middle, thin at its ends.)
  float width = max(0.05, pow(sin(vUv.x * 3.1416), 0.6)) * (1.0 - t * 0.45), v = 1.0 - (1.0 - vUv.y) / width;
  float streak = 0.5 + 0.8 * gN(vec2(vUv.x * 5.0 - t * 3.0, v * 11.0));
  float body = smoothstep(0.0, 0.7, v) * streak, edge = smoothstep(0.76, 0.93, v) * smoothstep(1.0, 0.96, vUv.y);
  float k = along * ends * a * (1.0 - t * t);
  gl_FragColor = vec4((c * 0.9 * body + c * edge * 0.8 + vec3(1.0, 0.97, 0.9) * edge * edge * 0.8) * k, min(0.85, body * 0.75) * k); }`);

/** A ring: v across (0 inside). A hot line with its glow trailing inward, broken up by streaks going out. */
export const ringMat = () => make(`void main() {
  float line = smoothstep(0.62, 0.8, vUv.y) * smoothstep(1.0, 0.86, vUv.y), glow = pow(vUv.y, 2.2) * smoothstep(1.0, 0.8, vUv.y);
  float streak = 0.55 + 0.75 * gN(vec2(vUv.x * 46.0, vUv.y * 2.0 - t * 5.0));
  float k = a * (1.0 - t * t);
  gl_FragColor = vec4((c * (glow * 0.6 * streak + line * 0.9) + vec3(1.0, 0.97, 0.9) * line * line * 0.45 * (1.0 - t)) * k, glow * 0.4 * k); }`);

/** Cracks spreading from the middle (red) and how scorched it is (green), drawn once. */
let crackTex: THREE.DataTexture | null = null;
function cracks() {
  if (crackTex) return crackTex;
  const S = 256, H = S / 2, c = document.createElement('canvas'); c.width = c.height = S;
  const g = c.getContext('2d')!; let s = 77; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  g.fillStyle = '#000'; g.fillRect(0, 0, S, S); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round';
  for (let k = 0; k < 46; k++) { const a = r() * 6.28, d = r() * r() * 70, R = 24 + r() * 34, x = H + Math.cos(a) * d, y = H + Math.sin(a) * d, f = g.createRadialGradient(x, y, 0, x, y, R); f.addColorStop(0, 'rgba(0,60,0,1)'); f.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = f; g.fillRect(0, 0, S, S); }
  const vein = (x: number, y: number, a: number, len: number, w: number) => {
    for (let n = 0; n < len; n++) {
      const x2 = x + Math.cos(a) * 9, y2 = y + Math.sin(a) * 9, k = w * (1 - n / len);
      for (const [wide, tone] of [[k * 4, 'rgb(46,0,0)'], [k * 1.6, 'rgb(150,0,0)']] as const) { g.strokeStyle = tone; g.lineWidth = Math.max(0.8, wide); g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke(); }
      x = x2; y = y2; a += (r() - 0.5) * 1.1;
      if (r() < 0.22 && len > 4) vein(x, y, a + (r() < 0.5 ? 0.8 : -0.8), len * 0.45, k * 0.7);
    }
  };
  for (let k = 0; k < 9; k++) vein(H, H, k / 9 * 6.28 + r() * 0.5, 8 + r() * 4, 2.6);
  crackTex = new THREE.DataTexture(new Uint8Array(g.getImageData(0, 0, S, S).data.buffer), S, S, THREE.RGBAFormat); // (copied out of the canvas: bake.ts)
  crackTex.magFilter = THREE.LinearFilter; crackTex.minFilter = THREE.LinearMipmapLinearFilter; crackTex.generateMipmaps = true; crackTex.needsUpdate = true;
  return crackTex;
}
/** What a big blow leaves on the ground: `dark`, how scorched; the cracks burn bright, cool, then the mark fades. */
export const scorchMat = () => make(`uniform sampler2D map; uniform float dark; void main() {
  vec4 m = texture2D(map, vUv); float d = distance(vUv, vec2(0.5)) * 2.0;
  float reach = smoothstep(0.0, 0.08, t) * 1.1, on = 1.0 - smoothstep(reach - 0.25, reach, d), rim = 1.0 - smoothstep(0.75, 1.0, d);
  float heat = pow(1.0 - t, 2.5), burn = min(1.0, m.g * 1.5) * dark * rim * (1.0 - smoothstep(0.55, 1.0, t));
  float crack = m.r * on * rim;
  vec3 hot = c * crack * 1.7 * heat + vec3(1.0, 0.9, 0.7) * smoothstep(0.5, 1.0, crack) * heat * heat * 0.8 + c * (1.0 - d) * max(0.0, 1.0 - t * 6.0) * step(d, 1.0) * 0.8;
  gl_FragColor = vec4(hot * a, max(burn, crack * 0.6 * (1.0 - t)) * a); }`, { map: { value: cracks() }, dark: { value: 0.6 } });

/** Ground that burns (or freezes, or is hallowed) in a skill's colour: licks of it moving over a stain, a bright uneven rim. */
export const burnMat = () => make(`void main() {
  vec2 p = (vUv - 0.5) * 2.0; float d = length(p);
  float n = gN(p * 3.2 + vec2(0.0, t * 0.9)) * 0.6 + gN(p * 7.5 - vec2(t * 0.7, t * 1.3)) * 0.4;
  float in1 = 1.0 - smoothstep(0.86, 1.0, d + (n - 0.5) * 0.16), rim = smoothstep(0.72, 0.9, d) * in1;
  float lick = smoothstep(0.42, 0.68, n) * in1;
  gl_FragColor = vec4((c * (0.18 * in1 + lick * 0.7 + rim * 0.45) + vec3(1.0, 0.95, 0.8) * smoothstep(0.62, 0.78, n) * in1 * 0.4) * a, (0.3 * in1 + lick * 0.3) * a); }`);

/** A soft streak, for sparks: bright in the middle, gone at the edges. */
export function sparkTexture() {
  const W = 16, H = 64, d = new Uint8Array(W * H * 4);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const u = Math.abs((x + 0.5) / W * 2 - 1), w = Math.abs((y + 0.5) / H * 2 - 1), k = Math.max(0, 1 - Math.hypot(u, w)), v = Math.round(255 * Math.min(1, k * k * 1.2 + (k > 0.72 ? 0.5 : 0)));
    d.set([v, v, v, 255], (y * W + x) * 4);
  }
  const t = new THREE.DataTexture(d, W, H, THREE.RGBAFormat); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true;
  return t;
}

/** A Nether Rift's tear: ragged at its edges, the Nether turning inside it, its rim burning (riftGate.ts). */
export const riftMat = () => { const m = make(`void main() {
  vec2 p = (vUv - 0.5) * 2.0; float ragged = (gN(vec2(p.y * 4.0 + t * 0.25, p.x * 1.5 + t * 0.5)) - 0.5) * 0.3;
  float d = length(vec2(p.x * (1.05 + p.y * p.y * 1.5), p.y * 1.02)) + ragged;
  float a1 = atan(p.y, p.x), r = length(p), turn = a1 + r * 5.0 - t * 0.9;
  float n = gN(vec2(cos(turn), sin(turn)) * 2.2 + vec2(r * 4.0 - t * 0.8, 0.0)) * 0.65 + gN(vec2(cos(turn * 2.0), sin(turn * 2.0)) * 3.4 - vec2(0.0, r * 7.0 - t)) * 0.35;
  float in1 = 1.0 - smoothstep(0.78, 0.86, d), rim = smoothstep(0.6, 0.8, d) * (1.0 - smoothstep(0.8, 0.98, d));
  vec3 deep = vec3(0.07, 0.01, 0.16) + c * smoothstep(0.38, 0.8, n) * 0.95 + vec3(0.55, 0.85, 1.0) * smoothstep(0.72, 0.92, n) * 0.6 + c * 0.5 * exp(-r * 4.0);
  gl_FragColor = vec4((deep * in1 + (c * 1.1 + vec3(0.5, 0.35, 0.55) * smoothstep(0.75, 0.84, d)) * rim) * (0.35 + 0.65 * a), max(in1 * 0.94, rim * 0.5)); }`); tint(m, 0x9a3cff); return m; };
/** The light and cracks of it on the ground under it. */
export const riftPoolMat = () => { const m = make(`uniform sampler2D map; void main() {
  vec4 m = texture2D(map, vUv); float d = distance(vUv, vec2(0.5)) * 2.0, rim = 1.0 - smoothstep(0.3, 1.0, d), beat = 0.8 + 0.2 * sin(t * 2.4);
  gl_FragColor = vec4((c * m.r * 1.5 + c * rim * 0.35) * rim * a * beat, max(m.g, m.r) * rim * 0.6 * a); }`, { map: { value: cracks() } }); tint(m, 0x9a3cff); return m; };
