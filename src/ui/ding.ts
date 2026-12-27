// The three dings (Steve, 2026-12-27: "Make it truly exciting to see a ding"; "lesser green dings for reputation increases"; "an achievement
// ding"): a level gold, an achievement purple, a new standing with a faction green, one pillar of light in three sizes, after WoW's own
// ("ditch the runic symbol and wings. It's too much. I want the pillar of light similar to wow"). For a moment light gathers at your feet,
// then it lands (`DING.land`, when the drum does: `u_levelUp`, build-sfx.py): a curtain of streaks up round your body, white hot at your feet,
// one thin beam shooting up out of the middle, and two ribbons of light winding up round it. It stays with you if you run. Six draws in all.
import * as THREE from 'three';
import { flatDisc, ON_GROUND } from './gfx';
import { LIFTED, NOISE, OVER, raw } from './glow';

export type DingKind = 'level' | 'achieve' | 'standing';
export const DING = {
  land: 0.27, // s from its start till the light lands
  /** `wide` the curtain's radius and `tall` its height (m), `high` the beam's, `glow` the light at your feet (m across its half), `motes` how many sparks, `kick` the shake, `lift` how far it raises you off the ground, `life` s. */
  level: { colour: 0xffa60c, core: 0xfff3b4, wide: 1.15, tall: 4.6, high: 13, glow: 2.1, motes: 60, size: 0.3, kick: 0.7, lift: 0.5, life: 3 },
  achieve: { colour: 0xa048ff, core: 0xf0dcff, wide: 0.95, tall: 3.4, high: 9, glow: 1.7, motes: 40, size: 0.28, kick: 0.3, lift: 0, life: 2.6 },
  standing: { colour: 0x2cd048, core: 0xdcffd0, wide: 0.8, tall: 2.5, high: 5.5, glow: 1.35, motes: 26, size: 0.25, kick: 0, lift: 0, life: 2.1 },
} as const;
const MOST = DING.level.motes, TWIST = 64;

const uniforms = () => ({ c: { value: raw(0xffffff) }, k: { value: raw(0xffffff) }, T: { value: 0 }, L: { value: 1 } }); // (its colour, its hot heart, s since it landed (less than 0 before), and s it lasts from there)
const HEAD = `uniform vec3 c, k; uniform float T, L; varying vec2 vUv;\n${NOISE}\n`;

/** The curtain round you: fine streaks running up it, solid at the foot, gone to threads by its top. Its far side is behind you, its
 *  near one so thin that you're seen through it (`near`). */
const curtainMat = (near: number) => new THREE.ShaderMaterial({ uniforms: uniforms(), ...OVER, side: near < 1 ? THREE.FrontSide : THREE.BackSide, depthTest: near === 1, // (the near one never masked by a post turned to glass before you)
  vertexShader: LIFTED, fragmentShader: `${HEAD}void main() {
  float y = vUv.y, a = vUv.x, rise = 1.0 - smoothstep(T * 6.0 - 0.3, T * 6.0, y), out1 = 1.0 - smoothstep(0.32, 0.72, T / L), hot = exp(-T * 4.5);
  float n = gN(vec2(a * 46.0, y * 0.9 - T * 2.2)) * 0.6 + gN(vec2(a * 110.0, y * 1.6 - T * 4.0)) * 0.4, len = 0.45 + 0.55 * gN(vec2(a * 30.0, T * 1.6));
  float streak = smoothstep(0.3, 0.75, n) * (1.0 - smoothstep(len * 0.35, len, y)), foot = pow(1.0 - y, 4.5) * 0.8;
  float v = (streak * 0.85 + foot * 0.8) * smoothstep(0.0, 0.09, y) * rise * out1 * ${near.toFixed(2)} * (0.75 + 0.6 * hot);
  gl_FragColor = vec4(c * v * 1.05 + k * v * (foot * 0.5 + hot * 0.35 + streak * n * 0.25), min(1.0, v * 0.6)); }` });

/** The beam: thin, shooting up out of you, the last of it all to go. */
const beamMat = () => new THREE.ShaderMaterial({ uniforms: { ...uniforms(), high: { value: 1 } }, ...OVER, side: THREE.FrontSide, depthTest: false,
  vertexShader: `#include <common>
varying vec2 vUv; varying float vF; void main() { vUv = uv; vec3 transformed = position;
#include <project_vertex>
  vec3 n = normalize(normalMatrix * normal), v = normalize(-mvPosition.xyz), u = normalize(normalMatrix * vec3(0.0, 1.0, 0.0)); vF = max(0.0, dot(n, normalize(v - u * dot(v, u)))); }`,
  fragmentShader: `varying float vF; uniform float high; ${HEAD}void main() {
  float y = vUv.y, up = y * high, rise = 1.0 - smoothstep(T * 5.0 - 0.2, T * 5.0, y), fade = 1.0 - smoothstep(0.55, 0.95, T / L), clear = smoothstep(0.9, 2.1, up); // (from your shoulders, so you're not hidden)
  float n = 0.75 + 0.25 * gN(vec2(vUv.x * 9.0, up * 0.7 - T * 12.0)), body = vF * vF, heart = pow(vF, 9.0), a = rise * fade * clear * pow(1.0 - y, 0.9) * n;
  gl_FragColor = vec4((c * body * 0.75 + k * heart * 0.95) * a, min(1.0, body * 0.35 + heart * 0.5) * a); }` });

/** The light at your feet: gathering as it comes in, struck white as it lands, a soft ball of it after. */
const glowMat = () => new THREE.ShaderMaterial({ uniforms: uniforms(), ...OVER, ...ON_GROUND.mat, vertexShader: LIFTED,
  fragmentShader: `${HEAD}void main() {
  float r = length(vUv - 0.5) * 2.0, in1 = clamp(T / 0.27 + 1.0, 0.0, 1.0), hot = T < 0.0 ? in1 * in1 * 0.45 : exp(-T * 2.6), fade = 1.0 - smoothstep(0.45, 0.95, T / L);
  float soft = pow(max(0.0, 1.0 - r), 1.7), heart = 1.0 - smoothstep(0.05, 0.6, r), v = (T < 0.0 ? in1 * 0.55 : 0.75 + 0.35 * hot) * fade;
  gl_FragColor = vec4((c * soft * 1.2 + k * heart * (0.6 + hot * 0.5)) * v, min(1.0, soft * 0.6 + heart * 0.5) * v); }` });

/** The ribbons: two, winding up round the beam, wide about your head and drawn in to a point above it, each fading along its tail. */
const ribbonMat = () => new THREE.ShaderMaterial({ uniforms: { ...uniforms(), wide: { value: 1 }, tall: { value: 1 } }, ...OVER, side: THREE.DoubleSide, depthTest: false,
  vertexShader: `#include <common>
uniform float T, wide, tall; varying vec2 vUv; varying float vY;
vec3 at(float s, float w) { float a = s * 7.5 + w * 3.1416 + T * 2.0; return vec3(sin(a) * wide * (0.12 + 0.88 * sin(3.1416 * clamp(s, 0.0, 1.0))), 0.15 + s * tall * 1.55, cos(a) * wide * (0.12 + 0.88 * sin(3.1416 * clamp(s, 0.0, 1.0)))); }
void main() {
  float q = T * 0.95 - (1.0 - uv.x) * 0.5, w = position.z; vUv = uv; vY = q; // (its head runs on ahead, its tail half the way behind)
  vec3 transformed = at(q, w);
#include <project_vertex>
  vec4 ahead = modelViewMatrix * vec4(at(q + 0.02, w), 1.0), here = modelViewMatrix * vec4(transformed, 1.0); vec2 d = normalize(ahead.xy - here.xy + 1e-5);
  mvPosition.xy += vec2(-d.y, d.x) * (uv.y - 0.5) * 0.42 * wide * (0.35 + 0.65 * uv.x); gl_Position = projectionMatrix * mvPosition; }`,
  fragmentShader: `uniform vec3 c, k; varying vec2 vUv; varying float vY; void main() {
  float e = 1.0 - abs(vUv.y - 0.5) * 2.0, a = smoothstep(0.0, 0.08, vY) * (1.0 - smoothstep(0.82, 1.0, vY)) * vUv.x * vUv.x * (1.0 - smoothstep(0.97, 1.0, vUv.x));
  gl_FragColor = vec4((c * e * 0.9 + k * e * e * e * 0.8) * a, min(1.0, e * 0.7) * a); }` });

/** The sparks: drawn in to your feet, then carried up in the light. */
const moteMat = () => new THREE.ShaderMaterial({ uniforms: { ...uniforms(), R: { value: 1 }, H: { value: 1 }, size: { value: 0.3 }, px: { value: 700 } }, ...OVER, depthTest: false,
  vertexShader: `#include <common>
attribute vec4 seed; uniform float T, L, R, H, size, px; varying float vK; void main() {
  float a = seed.x * 6.2832, r, y, s = 0.55 + seed.z * 0.75;
  if (T < 0.0) { float q = clamp(T / 0.27 + 1.0, 0.0, 1.0); r = mix(R * (1.4 + seed.y), 0.25, q * q); y = 0.2 + seed.w * 0.8 * (1.0 - q); a += q * q * 1.6; vK = q; }
  else { float t = T - seed.w * 0.9, e = 1.0 - exp(-1.5 * max(0.0, t)); r = R * (0.25 + 0.75 * sqrt(seed.y)); y = 0.1 + e * H * (0.6 + seed.z * 0.9); a += t * 0.6;
    vK = smoothstep(0.0, 0.08, t) * (1.0 - smoothstep(0.5, 1.3, t)) * (0.7 + 0.3 * sin(T * 17.0 + seed.x * 40.0)); }
  vec3 transformed = vec3(sin(a) * r, y, cos(a) * r);
#include <project_vertex>
  gl_PointSize = min(90.0, size * s * px / gl_Position.w); }`,
  fragmentShader: `uniform vec3 c, k; varying float vK; void main() {
  float d = length(gl_PointCoord * 2.0 - 1.0), g = pow(max(0.0, 1.0 - d), 2.0), h = smoothstep(0.4, 0.1, d);
  gl_FragColor = vec4((c * g * 1.2 + k * h * 0.8) * vK, min(1.0, g * 0.5 + h * 0.6) * vK); }` });

interface Playing { kind: DingKind; at: number; who: () => { x: number; z: number }; landed: boolean }
export class Dings {
  private far: THREE.Mesh; private near: THREE.Mesh; private beam: THREE.Mesh; private glow: THREE.Mesh; private ribbons: THREE.Mesh; private motes: THREE.Points;
  private mats: THREE.ShaderMaterial[]; private now: Playing | null = null;
  /** What it does to you and the camera this frame: how far off the ground you're raised (m), how brightly you shine and in what colour, how far the view pushes in (0 to 1). */
  lift = 0; shine = 0; colour = 0; punch = 0;
  /** `land`: as the light lands, the shake and the light on all round. */
  constructor(scene: THREE.Scene, private camera: THREE.PerspectiveCamera, private land: (x: number, z: number, kind: DingKind) => void) {
    const tube = new THREE.CylinderGeometry(1, 1, 1, 40, 4, true).translate(0, 0.5, 0), far = curtainMat(1), near = curtainMat(0.38), beam = beamMat(), glow = glowMat(), ribbon = ribbonMat(), mote = moteMat();
    const band = new THREE.PlaneGeometry(1, 1, TWIST, 1), two = new THREE.BufferGeometry(), n = band.attributes.uv.count; // (both in one: which is its z)
    two.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([...band.attributes.uv.array, ...band.attributes.uv.array]), 2));
    two.setAttribute('position', new THREE.BufferAttribute(Float32Array.from({ length: n * 6 }, (_, i) => i % 3 === 2 && i >= n * 3 ? 1 : 0), 3));
    two.setIndex([...band.index!.array, ...Array.from(band.index!.array, i => i + n)]);
    const g = new THREE.BufferGeometry(), seed = new Float32Array(MOST * 4).map(() => Math.random());
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(MOST * 3), 3)); g.setAttribute('seed', new THREE.BufferAttribute(seed, 4));
    this.mats = [far, near, beam, glow, ribbon, mote];
    this.far = new THREE.Mesh(tube, far); this.near = new THREE.Mesh(tube, near); this.beam = new THREE.Mesh(tube, beam);
    this.glow = new THREE.Mesh(flatDisc(DING.level.glow), glow); this.ribbons = new THREE.Mesh(two, ribbon); this.motes = new THREE.Points(g, mote);
    this.near.rotation.y = this.beam.rotation.y = Math.PI; // (their seam at the back; the far side's is at the front)
    this.glow.renderOrder = 3; this.far.renderOrder = 5; this.near.renderOrder = this.beam.renderOrder = 32; this.ribbons.renderOrder = this.motes.renderOrder = 33; // (after glass, 30 and 31: cull.ts)
    for (const m of this.parts) { m.visible = false; m.frustumCulled = false; scene.add(m); }
  }
  private get parts() { return [this.far, this.near, this.beam, this.glow, this.ribbons, this.motes]; }
  /** Shown for a moment behind the loading screen, so its shaders are built before the first is seen (Fx.warm). */
  warm(on: boolean) { if (!this.now) for (const m of this.parts) m.visible = on; }

  /** One begins on `who` (a new one takes the last one's place). */
  play(kind: DingKind, who: () => { x: number; z: number }) {
    const d = DING[kind], [,, beam,, ribbon, mote] = this.mats.map(m => m.uniforms);
    this.now = { kind, at: performance.now(), who, landed: false }; this.colour = d.colour;
    for (const { uniforms: o } of this.mats) { raw(d.colour, o.c.value); raw(d.core, o.k.value); o.L.value = d.life - DING.land; }
    beam.high.value = d.high; ribbon.wide.value = d.wide * 0.8; ribbon.tall.value = d.tall;
    mote.R.value = d.wide; mote.H.value = d.tall; mote.size.value = d.size; this.motes.geometry.setDrawRange(0, d.motes);
    this.far.scale.set(d.wide, d.tall, d.wide); this.near.scale.copy(this.far.scale); this.glow.scale.setScalar(d.glow / DING.level.glow);
  }
  /** Each frame, by the clock on the wall (its sound is), not the game's slowed one. `height`: the canvas's, in its own pixels. `still`: how much you're standing (0 to 1). */
  update(height: number, still: number) {
    this.lift = this.shine = this.punch = 0;
    const n = this.now; if (!n) return;
    const d = DING[n.kind], T = (performance.now() - n.at) / 1000 - DING.land, L = d.life - DING.land;
    if (T >= L) { this.now = null; for (const m of this.parts) m.visible = false; return; }
    const { x, z } = n.who(), on = T >= 0;
    if (on && !n.landed) { n.landed = true; this.land(x, z, n.kind); }
    for (const m of this.mats) m.uniforms.T.value = T;
    this.mats[5].uniforms.px.value = height * 0.5 * this.camera.projectionMatrix.elements[5];
    for (const m of this.parts) { m.position.set(x, m === this.glow ? ON_GROUND.y : 0, z); m.visible = on || m === this.glow || m === this.motes; }
    const thin = d.wide * 0.2 * (1 + Math.exp(-T * 8) * 1.6) * Math.max(0.3, 1 - T / L); this.beam.scale.set(thin, d.high, thin);
    this.shine = on ? 0.8 * Math.exp(-T * 2.4) : 0.25 * (T / DING.land + 1);
    if (d.lift) {
      this.lift = on && T < 1.7 ? d.lift * still * Math.sin(Math.PI * Math.min(1, Math.pow(T / 1.7, 0.6))) : 0;
      this.punch = on ? Math.exp(-T * 3.5) * Math.min(1, T * 14) : 0;
    }
  }
}
