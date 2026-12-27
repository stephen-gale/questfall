// The three dings (Steve, 2026-12-27: "Make it truly exciting to see a ding"; "lesser green dings for reputation increases"; "an achievement
// ding"): a level gold, an achievement purple, a new standing with a faction green, each the same few shapes, larger or smaller. For a
// moment light is drawn in to your feet, then it lands (`DING.land`, when the drum does: `u_levelUp`, build-sfx.py): a column of light, a seal
// turning on the ground, waves going out, motes winding up round you and drifting down. It stays with you if you run. Four draws in all.
import * as THREE from 'three';
import { flatDisc, ON_GROUND } from './gfx';
import { LIFTED, NOISE, OVER, raw } from './glow';
import type { Marks } from './marks';

export type DingKind = 'level' | 'achieve' | 'standing';
export const DING = {
  land: 0.27, // s from its start till the light lands
  /** `r` the seal (m), `wide` and `high` the column (m), `motes` how many, `size` how big each (m), `kick` the shake, `lift` how far it raises you off the ground, `life` s. */
  level: { colour: 0xff7a06, core: 0xffdf9c, r: 3.5, wide: 1.2, high: 15, motes: 170, size: 0.42, kick: 0.7, lift: 0.5, life: 3.4 },
  achieve: { colour: 0xa048ff, core: 0xf0dcff, r: 2.6, wide: 0.95, high: 10, motes: 90, size: 0.36, kick: 0.3, lift: 0, life: 2.8 },
  standing: { colour: 0x2cd048, core: 0xdcffd0, r: 1.9, wide: 0.7, high: 6, motes: 50, size: 0.32, kick: 0, lift: 0, life: 2.1 },
  /** Every tenth level: this much larger, and wings of light open behind you. */
  tenth: 1.25,
} as const;
const MOST = DING.level.motes;

const uniforms = () => ({ c: { value: raw(0xffffff) }, k: { value: raw(0xffffff) }, T: { value: 0 }, L: { value: 1 } }); // (its colour, its hot heart, s since it landed (less than 0 before), and s it lasts from there)
const HEAD = `uniform vec3 c, k; uniform float T, L; varying vec2 vUv;\n${NOISE}\n`;

/** The column: streaks rushing up it, brightest down its middle (so it's round, not a tube with edges), thinning to a thread as it goes. */
const columnMat = () => new THREE.ShaderMaterial({ uniforms: { ...uniforms(), high: { value: 1 } }, ...OVER, side: THREE.FrontSide, depthTest: false, // (never masked by a post turned to glass before you)
  vertexShader: `#include <common>
varying vec2 vUv; varying float vF; void main() { vUv = uv; vec3 transformed = position;
#include <project_vertex>
  vec3 n = normalize(normalMatrix * normal), v = normalize(-mvPosition.xyz), u = normalize(normalMatrix * vec3(0.0, 1.0, 0.0)); vF = max(0.0, dot(n, normalize(v - u * dot(v, u)))); }`,
  fragmentShader: `varying float vF; uniform float high; ${HEAD}void main() {
  float y = vUv.y, x = vUv.x * 26.0, up = y * high, rise = 1.0 - smoothstep(T * 7.0 - 0.15, T * 7.0, y), fade = 1.0 - smoothstep(0.25, 0.8, T / L);
  float n = gN(vec2(x, up * 0.35 - T * 9.0)) * 0.65 + gN(vec2(x * 2.3, up * 0.8 - T * 15.0)) * 0.35, body = vF * vF * (0.3 + 0.9 * n), heart = pow(vF, 7.0) * (0.55 + 0.45 * n);
  float a = rise * fade * pow(1.0 - y, 1.2), hot = exp(-T * 5.0), thin = (0.4 + 0.6 * hot) * mix(1.0, smoothstep(1.0, 3.4, up), 0.75 * (1.0 - hot)); // (soon thin round you, so you're seen in it)
  gl_FragColor = vec4((c * body * 1.1 + k * (heart * 0.75 + body * hot * 0.8)) * a * thin, min(1.0, body * 0.55 + heart * 0.5) * a * thin); }` });

/** The seal: drawn round as the light comes in, struck white as it lands, then its rings turning against each other as it cools. */
const sealMat = () => new THREE.ShaderMaterial({ uniforms: uniforms(), ...OVER, ...ON_GROUND.mat, vertexShader: LIFTED,
  fragmentShader: `${HEAD}float ln(float d, float w) { return smoothstep(w, w * 0.3, abs(d)); }
float square(vec2 p, float a) { p = mat2(cos(a), -sin(a), sin(a), cos(a)) * p; return max(abs(p.x), abs(p.y)); }
void main() {
  vec2 p = (vUv - 0.5) * 2.0; float r = length(p), a = atan(p.y, p.x) / 6.2832 + 0.5, turn = T * 0.35;
  float in1 = clamp(T / 0.27 + 1.0, 0.0, 1.0), drawn = smoothstep(in1, in1 - 0.1, a), fade = 1.0 - smoothstep(0.5, 1.0, T / L), hot = T < 0.0 ? in1 * 0.4 : exp(-T * 3.2);
  float rings = ln(r - 0.95, 0.018) + ln(r - 0.74, 0.014) + ln(r - 0.34, 0.014);
  float g = fract(a + turn * 0.12) * 24.0, id = floor(g), u = fract(g), v = (r - 0.785) / 0.12, h = gH(vec2(id, 3.0)), rune = 0.0;
  if (v > 0.0 && v < 1.0) rune = max(ln(u - 0.32, 0.09), max(ln(u - 0.32 - v * 0.38 * step(0.4, h), 0.09), ln(v - fract(h * 7.0), 0.13) * step(0.3, u) * step(u, 0.72)));
  float star = ln(square(p, turn) - 0.52, 0.014) + ln(square(p, 0.7854 - turn) - 0.52, 0.014);
  float wash = (1.0 - smoothstep(0.0, 0.96, r)), n = gN(p * 5.0 + T * 0.6), ray = pow(gN(vec2(a * 60.0, T * 1.5)), 2.0) * smoothstep(1.0, 0.25, r) * step(0.0, T);
  float line = min(1.0, rings + rune * 0.9 + star * 0.75) * drawn, glow = wash * (0.1 + 0.14 * n + ray * 0.7) * (0.3 + hot) + wash * wash * hot * 0.9;
  gl_FragColor = vec4((c * (line * 0.9 + glow) + k * (line * (0.1 + hot * 0.8) + wash * wash * hot * 0.55)) * fade, min(0.92, line * 0.9 + glow * 0.5) * fade); }` });

/** The motes: drawn in from all round, thrown up as it lands, some winding up round you, some bursting out, and drifting down as they go out. */
const moteMat = () => new THREE.ShaderMaterial({ uniforms: { ...uniforms(), R: { value: 1 }, size: { value: 0.3 }, px: { value: 700 } }, ...OVER, depthTest: false,
  vertexShader: `#include <common>
attribute vec4 seed; uniform float T, L, R, size, px; varying float vK, vH; void main() {
  float a = seed.x * 6.2832, r, y, s = 0.55 + seed.z * 0.75; vK = 1.0;
  if (T < 0.0) { float q = clamp(T / 0.27 + 1.0, 0.0, 1.0); r = mix(R * (0.9 + seed.y * 0.7), 0.25, q * q); y = 0.2 + seed.w * 1.4 * q; a += q * q * 2.2; vK = q; }
  else { float t = max(0.0, T - seed.w * 0.3), e = 1.0 - exp(-2.2 * t);
    if (seed.y < 0.62) { r = R * (0.24 + 0.14 * seed.z) * (1.0 + e * 0.7); y = 0.2 + e * (2.0 + seed.y * 9.0) * R / 3.5 - t * t * 0.32; a += e * (5.0 + seed.z * 2.0) + t * 0.5; }
    else { r = R * (0.2 + (0.6 + seed.z * 0.9) * (1.0 - exp(-3.5 * t))); y = 1.0 + (3.0 + seed.w * 3.0) * t * exp(-1.1 * t) - t * 0.35; s *= 0.8; }
    vK = smoothstep(0.0, 0.05, t) * (1.0 - smoothstep(0.45 + seed.z * 0.3, 0.8 + seed.z * 0.2, T / L)) * (0.72 + 0.28 * sin(T * 17.0 + seed.x * 40.0)); }
  vH = exp(-max(0.0, T) * 1.2) * 0.6 + 0.4; vec3 transformed = vec3(sin(a) * r, max(0.12, y), cos(a) * r);
#include <project_vertex>
  gl_PointSize = min(90.0, size * s * px / gl_Position.w); }`,
  fragmentShader: `uniform vec3 c, k; varying float vK, vH; void main() {
  vec2 p = gl_PointCoord * 2.0 - 1.0; float d = length(p), g = pow(max(0.0, 1.0 - d), 2.0), star = max(0.0, 1.0 - abs(p.x) * 7.0) * max(0.0, 1.0 - abs(p.y)) + max(0.0, 1.0 - abs(p.y) * 7.0) * max(0.0, 1.0 - abs(p.x)), h = min(1.0, smoothstep(0.34, 0.1, d) + star * 0.6);
  gl_FragColor = vec4((c * g * 1.2 + k * h * vH) * vK, min(1.0, g * 0.5 + h * 0.6) * vK); }` });

interface Playing { kind: DingKind; at: number; who: () => { x: number; z: number }; big: boolean; landed: boolean }
export class Dings {
  private column: THREE.Mesh; private heart: THREE.Mesh; private seal: THREE.Mesh; private motes: THREE.Points;
  private mats: THREE.ShaderMaterial[]; private now: Playing | null = null;
  /** What it does to you and the camera this frame: how far off the ground you're raised (m), how brightly you shine and in what colour, how far the view pushes in (0 to 1). */
  lift = 0; shine = 0; colour = 0; punch = 0;
  /** `land`: as the light lands, the waves, the shake and the light on all round. */
  constructor(scene: THREE.Scene, private camera: THREE.PerspectiveCamera, private marks: Marks, private land: (x: number, z: number, kind: DingKind, k: number) => void) {
    const tube = new THREE.CylinderGeometry(1, 1, 1, 32, 6, true).translate(0, 0.5, 0), col = columnMat(), seal = sealMat(), mote = moteMat();
    const g = new THREE.BufferGeometry(), seed = new Float32Array(MOST * 4).map(() => Math.random());
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(MOST * 3), 3)); g.setAttribute('seed', new THREE.BufferAttribute(seed, 4));
    this.mats = [col, seal, mote]; this.column = new THREE.Mesh(tube, col); this.heart = new THREE.Mesh(tube, col);
    this.seal = new THREE.Mesh(flatDisc(DING.level.r), seal); this.motes = new THREE.Points(g, mote);
    this.column.rotation.y = this.heart.rotation.y = Math.PI; // (its seam at the back)
    this.seal.renderOrder = 3; this.column.renderOrder = this.heart.renderOrder = 32; this.motes.renderOrder = 33; // (after glass, 30 and 31: cull.ts)
    for (const m of this.parts) { m.visible = false; m.frustumCulled = false; scene.add(m); }
  }
  private get parts() { return [this.column, this.heart, this.seal, this.motes]; }
  /** Shown for a moment behind the loading screen, so its shaders are built before the first is seen (Fx.warm). */
  warm(on: boolean) { if (!this.now) for (const m of this.parts) m.visible = on; }

  /** One begins on `who` (a new one takes the last one's place). `big`: a tenth level's. */
  play(kind: DingKind, who: () => { x: number; z: number }, big = false) {
    const d = DING[kind], u = this.mats.map(m => m.uniforms);
    this.now = { kind, at: performance.now(), who, big, landed: false }; this.colour = d.colour;
    for (const o of u) { raw(d.colour, o.c.value); raw(d.core, o.k.value); o.L.value = d.life - DING.land; }
    u[2].R.value = d.r * (big ? DING.tenth : 1); u[2].size.value = d.size; this.motes.geometry.setDrawRange(0, d.motes);
  }
  /** Each frame, by the clock on the wall (its sound is), not the game's slowed one. `height`: the canvas's, in its own pixels. `still`: how much you're standing (0 to 1). */
  update(height: number, still: number) {
    this.lift = this.shine = this.punch = 0;
    const n = this.now; if (!n) return;
    const d = DING[n.kind], big = n.big ? DING.tenth : 1, T = (performance.now() - n.at) / 1000 - DING.land, L = d.life - DING.land;
    if (T >= L) { this.now = null; for (const m of this.parts) m.visible = false; return; }
    const { x, z } = n.who(), on = T >= 0, wide = d.wide * big * (1 + Math.exp(-T * 9) * 0.9) * Math.max(0.02, 1 - Math.pow(Math.max(0, T / L) / 0.8, 3));
    if (on && !n.landed) { n.landed = true; this.land(x, z, n.kind, big); }
    for (const m of this.mats) m.uniforms.T.value = T;
    this.mats[0].uniforms.high.value = d.high * big; this.mats[2].uniforms.px.value = height * 0.5 * this.camera.projectionMatrix.elements[5];
    this.column.visible = this.heart.visible = on; this.seal.visible = this.motes.visible = true;
    this.column.position.set(x, 0, z); this.heart.position.set(x, 0, z); this.seal.position.set(x, ON_GROUND.y, z); this.motes.position.set(x, 0, z);
    this.column.scale.set(wide, d.high * big, wide); this.heart.scale.set(wide * 0.42, d.high * big, wide * 0.42);
    this.seal.scale.setScalar(d.r * big / DING.level.r * (on ? 1 + 0.12 * Math.exp(-T * 6) : 1.35 - 0.35 * (T / DING.land + 1)));
    this.shine = on ? 0.85 * Math.exp(-T * 2.4) : 0.25 * (T / DING.land + 1);
    if (d.lift) {
      this.lift = on && T < 1.7 ? d.lift * still * Math.sin(Math.PI * Math.min(1, Math.pow(T / 1.7, 0.6))) : 0;
      this.punch = on ? Math.exp(-T * 3.5) * Math.min(1, T * 14) : 0;
    }
    if (n.big && on) { // (its wings, opening and folding away)
      const t = Math.min(1, T / 2.2), open = Math.min(1, T * 3.5), s = 1.1 + 0.9 * open, a = 0.95 * Math.min(1, T * 6) * (1 - Math.max(0, t - 0.6) / 0.4);
      if (a > 0) for (const side of [-1, 1]) this.marks.put('wing', x + side * s * 0.92, 1.5 + this.lift, z - 1.25, s, d.colour, d.core, 0.5, a, side * (0.75 - 0.4 * open), 0, false, side);
    }
  }
}
