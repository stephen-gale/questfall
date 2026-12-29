// Cloaks that stream behind you as you run or ride, swing out as you turn, and settle as you stop (Steve, 2026-12-27: "Do all 7"). Every cape is a sheet
// hung stiffly on the chest bone (scripts/blender), the same shape in every set: it's found by that, its corners marked with how far down they hang, and
// each is blown along in the shader by one push, a spring worked out once a frame. Only yours: everyone else's hangs still.
// Once it's in the air it's cloth, not a board (Steve, 2026-12-28: "it looks too flat"): long uneven folds from the shoulders to the hem, waves running down it,
// its edges drooping and drawn in, lit by its own true slopes and darker down in the folds. The modelled sheet is cut finer for it (`fine`).
import * as THREE from 'three';
import type { Figure } from './models';
import { bitsOf } from './stirring';
import { tessellate } from './tessellate';

/** `lag`: how far its hem is left behind at each m/s (m); `most`: at most (m); `side`: how much of that sideways; `lift`: how much it rises for that; `spring`,
 *  `damp`: how it follows; `air`: how it stirs when you stand (m); `full`: how far out it's blown when its folds are at their deepest (m). */
const CLOAK = { lag: 0.085, most: 0.62, side: 0.4, lift: 0.42, spring: 70, damp: 9.5, air: 0.02, full: 0.4 } as const;
/** The cloth in the air, each a share of the cape's own length: `fold`: how deep its folds are; `wave`: the waves running down it; `droop`: how far its edges fall
 *  below its middle; `curl`: how its hem whips; `narrow`: how much of its width the folds take up,
 *  most at its middle, its hem flaring out again; `sway`: how far it snakes from side to side; `shade`: how much darker it is down in a fold. */
const CLOTH = { fold: 0.08, wave: 0.07, droop: 0.15, curl: 0.06, narrow: 0.17, sway: 0.065, shade: 0.5 } as const;
const n = (x: number) => x.toFixed(4);
interface Blown { push: THREE.IUniform<THREE.Vector4>; back: THREE.IUniform<THREE.Vector4>; v: THREE.Vector3; was: THREE.Vector2 | null; go: THREE.Vector2 }
/** Told apart by the figure they're on: `back` is the way out from the wearer's back, and in w the time. */
const blownOf = (body: THREE.Object3D) => (body.userData.cloak ??= { push: { value: new THREE.Vector4() }, back: { value: new THREE.Vector4() }, v: new THREE.Vector3(), was: null, go: new THREE.Vector2() } satisfies Blown) as Blown;

/** The cape's triangles cut finer (each in sixteen), so it can fold; the rest of the piece as it was. */
function fine(g: THREE.BufferGeometry, hung: Float32Array) {
  const at = g.index ? Array.from(g.index.array) : Array.from({ length: hung.length }, (_, i) => i), on: number[] = [], off: number[] = [];
  for (let t = 0; t < at.length; t += 3) { const c = at.slice(t, t + 3); (c.some(i => hung[i] > 0) ? on : off).push(...c); }
  const whole = [...new Set(on)], to = new Map(whole.map((i, k) => [i, k])), names = Object.keys(g.attributes), cape = new THREE.BufferGeometry();
  const some = (a: THREE.BufferAttribute | THREE.InterleavedBufferAttribute, of: number[]) => { const v = new Float32Array(of.length * a.itemSize); of.forEach((i, k) => { for (let c = 0; c < a.itemSize; c++) v[k * a.itemSize + c] = a.getComponent(i, c); }); return new THREE.BufferAttribute(v, a.itemSize); };
  for (const k of names) cape.setAttribute(k, some(g.attributes[k], whole));
  cape.setIndex(on.map(i => to.get(i)!));
  const cut = tessellate(tessellate(cape)), was = hung.length, more = cut.attributes.position.count;
  for (const k of names) {
    const a = g.attributes[k], b = cut.attributes[k], Kind = a.array.constructor as new (n: number) => THREE.TypedArray, all = new THREE.BufferAttribute(new Kind((was + more) * a.itemSize), a.itemSize, a.normalized);
    for (let i = 0; i < was + more; i++) for (let c = 0; c < a.itemSize; c++) all.setComponent(i, c, i < was ? a.getComponent(i, c) : b.getComponent(i - was, c));
    g.setAttribute(k, all);
  }
  const ix = cut.index ? Array.from(cut.index.array) : Array.from({ length: more }, (_, i) => i);
  g.setIndex([...off, ...ix.map(i => i + was)]);
}

/** Where on a cape each corner is, as `aCape`: how far down it hangs (0: not on it; 1: its hem) and how far across (-1 to 1); false if there's no cape in the piece. */
export function capeIn(g: THREE.BufferGeometry, chest: number): boolean {
  if (g.userData.cape !== undefined) return g.userData.cape as boolean;
  const P = g.attributes.position, n = P.count, p = new Float32Array(n * 3), J = g.attributes.skinIndex, W = g.attributes.skinWeight, hung = new Float32Array(n), across = new Float32Array(n);
  for (let i = 0; i < n * 3; i++) p[i] = P.getComponent((i / 3) | 0, i % 3);
  const bits = bitsOf(p, g.index?.array ?? Uint32Array.from({ length: n }, (_, i) => i)).filter(b => !J || b.v.every(i => { let w = 0; for (let k = 0; k < 4; k++) if (J.getComponent(i, k) === chest) w += W.getComponent(i, k); return w > 0.98; }));
  const tall = (b: typeof bits[number]) => b.hi[1] - b.lo[1];
  // (Far taller than it's thick, and all behind: a back plate is as thick as it's tall; a Tauren's cape slants out over the hump, but is cut finer than any plate.)
  const cape = J ? bits.filter(b => tall(b) > (b.v.length > 200 ? 1.15 : 2) * (b.hi[2] - b.lo[2]) && b.hi[0] - b.lo[0] > 0.3 * tall(b) && b.lo[2] + b.hi[2] < 0 && b.n > 24).sort((a, b) => tall(b) - tall(a))[0] : bits.sort((a, b) => tall(b) - tall(a))[0];
  if (cape) for (const b of bits) if (b === cape || (b.hi[1] < cape.hi[1] - 0.25 * tall(cape) && b.lo[1] > cape.lo[1] - 0.05 * tall(cape) && b.hi[2] < cape.hi[2] + 0.05 * tall(cape) && b.lo[2] > cape.lo[2] - 0.1 * tall(cape))) // (and a badge sewn on it)
    for (const i of b.v) { hung[i] = Math.min(1, Math.max(0, (cape.hi[1] - p[i * 3 + 1]) / tall(cape))); across[i] = (p[i * 3] * 2 - cape.lo[0] - cape.hi[0]) / (cape.hi[0] - cape.lo[0]); }
  if (cape) {
    const a = new Float32Array(n * 2); for (let i = 0; i < n; i++) { a[i * 2] = hung[i]; a[i * 2 + 1] = across[i]; }
    g.setAttribute('aCape', new THREE.BufferAttribute(a, 2)); g.userData.capeSize = new THREE.Vector2(tall(cape), (cape.hi[0] - cape.lo[0]) / 2);
    if (g.attributes.normal) fine(g, hung);
  }
  return g.userData.cape = !!cape;
}

/** Have what a figure wears blow about, if there's a cape in it (a piece just hung on them, or a cape of their own). */
export function cloaked(body: THREE.Object3D, m: THREE.Mesh) {
  const sk = (m as THREE.SkinnedMesh).isSkinnedMesh ? (m as THREE.SkinnedMesh).skeleton : null, mat = m.material as THREE.Material;
  if (Array.isArray(mat) || mat.userData.cape || /_(metal|glow)$/.test(mat.name)) return; // (no cape is metal, but a back plate can be shaped like one, and flew off a Warrior's back)
  if (!capeIn(m.geometry, sk ? sk.bones.findIndex(b => b.name === 'chest') : -1)) return;
  mat.userData.cape = true;
  const on = blownOf(body), before = mat.onBeforeCompile.bind(mat), key = mat.customProgramCacheKey.bind(mat);
  mat.onBeforeCompile = (sh, r) => {
    before(sh, r);
    if (!sh.vertexShader.includes('vec4 tWorld')) return; // (the character screens' cloaks hang still)
    sh.uniforms.uCape = on.push; sh.uniforms.uCapeBack = on.back; sh.uniforms.uCapeSize = { value: m.geometry.userData.capeSize };
    sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>
#define CAPE_SIDE normalize(vec3(modelMatrix[0].x, 0.0, modelMatrix[0].z)) // (across it: the wearer's own left to right)
attribute vec2 aCape; uniform vec4 uCape, uCapeBack; uniform vec2 uCapeSize; varying vec2 vFold;
// (Its folds, uneven, wandering a little: -1 to 1.)
float capeFold(float u, float v) { float t = uCapeBack.w, w = v + 0.1 * u * sin(t * 2.6 + u * 3.0); return 0.62 * sin(w * 7.2 + 0.6 + 0.5 * sin(t * 1.9)) + 0.38 * sin(w * 12.5 - 1.9 + u * 2.2 + t * 1.4); }
// (How far the wind takes the cape from where it hangs, u down it and v across; L: its length.)
vec3 capeBlown(float u, float v, float L) {
  float t = uCapeBack.w, k = uCape.w; vec3 out3 = normalize(uCapeBack.xyz + vec3(0.0, k, 0.0));
  float off = smoothstep(0.02, 0.6, u) * ${n(CLOTH.fold)} * capeFold(u, v) + u * ${n(CLOTH.wave)} * sin(t * 9.0 - u * 6.0 + v * 1.1) - u * v * v * ${n(CLOTH.droop)} + u * u * u * ${n(CLOTH.curl)} * sin(t * 13.0 - v * 2.4);
  return uCape.xyz * (u * u * (1.35 - 0.35 * u)) + out3 * (k * L * off) + CAPE_SIDE * (k * L * (u * sin(t * 4.3 - u * 3.4) * ${n(CLOTH.sway)} - v * uCapeSize.y / uCapeSize.x * sin(min(u * 2.6, 2.5)) * ${n(CLOTH.narrow)}))
    + uCapeBack.xyz * (u * u * ${n(CLOAK.air)} * (1.0 + sin(t * 1.9 + v - u * 2.0)));
}`)
      .replace('#include <logdepthbuf_vertex>', `vFold = vec2(0.0);
if (aCape.x > 0.0) {
  float cL = uCapeSize.x * length(modelMatrix[1].xyz), cU = aCape.x, cV = aCape.y; vec3 cOff = capeBlown(cU, cV, cL);
  tWorld.xyz += cOff; mvPosition = viewMatrix * tWorld; gl_Position = projectionMatrix * mvPosition;
#ifndef FLAT_SHADED
  // (Lit by the slopes it has now: down it and across it, a little further on.)
  vec3 cN = (vec4(vNormal, 0.0) * viewMatrix).xyz, cS = CAPE_SIDE * cL * uCapeSize.y / uCapeSize.x;
  vec3 cD = vec3(0.0, -cL, 0.0) + (capeBlown(cU + 0.02, cV, cL) - cOff) / 0.02, cA = cS + (capeBlown(cU, cV + 0.02, cL) - cOff) / 0.02, cF = normalize(cross(cD, cA));
  if (dot(cF, uCapeBack.xyz + vec3(0.0, 0.3, 0.0)) < 0.0) cF = -cF;
  float cOut = dot(cN, uCapeBack.xyz) < 0.0 ? -1.0 : 1.0; vNormal = normalize((viewMatrix * vec4(mix(cN, cF * cOut, uCape.w), 0.0)).xyz);
  vFold = uCape.w * vec2(cOut * smoothstep(0.02, 0.5, cU) * capeFold(cU, cV), 1.0);
#endif
}
#include <logdepthbuf_vertex>`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vFold;')
      .replace('#include <color_fragment>', `#include <color_fragment>\ndiffuseColor.rgb *= 1.0 + ${n(CLOTH.shade)} * (vFold.x < 0.0 ? vFold.x : 0.6 * vFold.x);`)
      .replace('float rimF = 1.0 -', 'float rimF = 1.0 - 0.5 * vFold.y -'); // (the rim light is for outlines: on every fold it turned the cloth white)
  };
  mat.customProgramCacheKey = () => key() + '-cape';
  mat.needsUpdate = true;
}
/** A figure's own cape (the KayKit one he comes with). */
export const ownCape = (f: Figure) => f.body.traverse(o => { if ((o as THREE.Mesh).isMesh && /_Cape$/.test(o.name)) cloaked(f.body, o as THREE.Mesh); });

/** Each frame, for you: where you are and which way you face (rad), `still` when you've fallen or are thrown about by nothing of your own. */
export function blowCloak(f: Figure, x: number, z: number, facing: number, dt: number, still: boolean) {
  const o = blownOf(f.body); if (dt <= 0) return;
  if (!o.was || Math.hypot(x - o.was.x, z - o.was.y) > 4) { o.was = new THREE.Vector2(x, z); o.go.set(0, 0); }
  const ease = 1 - Math.exp(-dt * 14); o.go.x += ((x - o.was.x) / dt - o.go.x) * ease; o.go.y += ((z - o.was.y) / dt - o.go.y) * ease; o.was.set(x, z);
  // (Left behind, but never through the back it hangs on: only out from it, and to either side.)
  const bx = -Math.sin(facing), bz = -Math.cos(facing), k = f.tall / 1.8, wx = -o.go.x * CLOAK.lag, wz = -o.go.y * CLOAK.lag;
  const out = still ? 0 : Math.min(CLOAK.most, Math.max(0, wx * bx + wz * bz)), side = still ? 0 : Math.max(-CLOAK.most, Math.min(CLOAK.most, wx * -bz + wz * bx)) * CLOAK.side;
  const to = [(bx * out - bz * side) * k, out * CLOAK.lift * k, (bz * out + bx * side) * k], p = o.push.value, h = Math.min(dt, 1 / 30);
  for (const [i, a] of (['x', 'y', 'z'] as const).entries()) { o.v[a] += ((to[i] - p[a]) * CLOAK.spring - o.v[a] * CLOAK.damp) * h; p[a] += o.v[a] * h; }
  const into = p.x * bx + p.z * bz; if (into < 0) { p.x -= bx * into; p.z -= bz * into; } if (p.y < 0) p.y = 0;
  p.w = still ? 0 : Math.min(1, Math.hypot(p.x, p.z) / (CLOAK.full * k)); o.back.value.set(bx, 0, bz, still ? 0 : o.back.value.w + dt);
}
