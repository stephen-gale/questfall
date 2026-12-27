// Cloaks that stream behind you as you run or ride, swing out as you turn, and settle as you stop (Steve, 2026-12-27: "Do all 7"). Every cape is a sheet
// hung stiffly on the chest bone (scripts/blender), the same shape in every set: it's found by that, its corners marked with how far down they hang, and
// each is blown along in the shader by one push, a spring worked out once a frame. Only yours: everyone else's hangs still.
import * as THREE from 'three';
import type { Figure } from './models';
import { bitsOf } from './stirring';

/** `lag`: how far its hem is left behind at each m/s (m); `most`: at most (m); `side`: how much of that sideways; `lift`: how much it rises for that; `spring`,
 *  `damp`: how it follows; `flap`: how hard it flaps at a run (m); `air`: how it stirs when you stand (m). */
const CLOAK = { lag: 0.085, most: 0.62, side: 0.4, lift: 0.42, spring: 70, damp: 9.5, flap: 0.05, air: 0.02 } as const;
interface Blown { push: THREE.IUniform<THREE.Vector4>; back: THREE.IUniform<THREE.Vector4>; v: THREE.Vector3; was: THREE.Vector2 | null; go: THREE.Vector2 }
/** Told apart by the figure they're on: `back` is the way out from the wearer's back, and in w the time. */
const blownOf = (body: THREE.Object3D) => (body.userData.cloak ??= { push: { value: new THREE.Vector4() }, back: { value: new THREE.Vector4() }, v: new THREE.Vector3(), was: null, go: new THREE.Vector2() } satisfies Blown) as Blown;

/** How far down a cape each corner hangs (0: not on it; 1: its hem), as `aCape`; false if there's no cape in the piece. */
function capeIn(g: THREE.BufferGeometry, chest: number): boolean {
  if (g.userData.cape !== undefined) return g.userData.cape as boolean;
  const P = g.attributes.position, n = P.count, p = new Float32Array(n * 3), J = g.attributes.skinIndex, W = g.attributes.skinWeight, hung = new Float32Array(n);
  for (let i = 0; i < n * 3; i++) p[i] = P.getComponent((i / 3) | 0, i % 3);
  const bits = bitsOf(p, g.index?.array ?? Uint32Array.from({ length: n }, (_, i) => i)).filter(b => !J || b.v.every(i => { let w = 0; for (let k = 0; k < 4; k++) if (J.getComponent(i, k) === chest) w += W.getComponent(i, k); return w > 0.98; }));
  const tall = (b: typeof bits[number]) => b.hi[1] - b.lo[1];
  // (Far taller than it's thick, and all behind: a back plate is as thick as it's tall; a Tauren's cape slants out over the hump, but is cut finer than any plate.)
  const cape = J ? bits.filter(b => tall(b) > (b.v.length > 200 ? 1.15 : 2) * (b.hi[2] - b.lo[2]) && b.hi[0] - b.lo[0] > 0.3 * tall(b) && b.lo[2] + b.hi[2] < 0 && b.n > 24).sort((a, b) => tall(b) - tall(a))[0] : bits.sort((a, b) => tall(b) - tall(a))[0];
  if (cape) for (const b of bits) if (b === cape || (b.hi[1] < cape.hi[1] - 0.25 * tall(cape) && b.lo[1] > cape.lo[1] - 0.05 * tall(cape) && b.hi[2] < cape.hi[2] + 0.05 * tall(cape) && b.lo[2] > cape.lo[2] - 0.1 * tall(cape))) // (and a badge sewn on it)
    for (const i of b.v) hung[i] = Math.min(1, Math.max(0, (cape.hi[1] - p[i * 3 + 1]) / tall(cape)));
  if (cape) g.setAttribute('aCape', new THREE.BufferAttribute(hung, 1));
  return g.userData.cape = !!cape;
}

/** Have what a figure wears blow about, if there's a cape in it (a piece just hung on them, or a cape of their own). */
export function cloaked(body: THREE.Object3D, m: THREE.Mesh) {
  const sk = (m as THREE.SkinnedMesh).isSkinnedMesh ? (m as THREE.SkinnedMesh).skeleton : null, mat = m.material as THREE.Material;
  if (Array.isArray(mat) || mat.userData.cape || !capeIn(m.geometry, sk ? sk.bones.findIndex(b => b.name === 'chest') : -1)) return;
  mat.userData.cape = true;
  const on = blownOf(body), before = mat.onBeforeCompile.bind(mat), key = mat.customProgramCacheKey.bind(mat);
  mat.onBeforeCompile = (sh, r) => {
    before(sh, r);
    if (!sh.vertexShader.includes('vec4 tWorld')) return; // (the character screens' cloaks hang still)
    sh.uniforms.uCape = on.push; sh.uniforms.uCapeBack = on.back;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float aCape; uniform vec4 uCape, uCapeBack;')
      .replace('#include <logdepthbuf_vertex>', `if (aCape > 0.0) {
  float cU = aCape * aCape * (1.35 - 0.35 * aCape), cT = uCapeBack.w, cX = dot(tWorld.xz - modelMatrix[3].xz, vec2(-uCapeBack.z, uCapeBack.x));
  tWorld.xyz += uCape.xyz * cU + uCapeBack.xyz * (cU * uCape.w * (1.0 + sin(cT * 11.0 - aCape * 5.5 + cX * 4.0)) + aCape * aCape * ${CLOAK.air.toFixed(3)} * (1.0 + sin(cT * 1.9 + cX * 2.0 - aCape * 2.0)));
  mvPosition = viewMatrix * tWorld; gl_Position = projectionMatrix * mvPosition;
#ifndef FLAT_SHADED
  vec3 cN = (vec4(vNormal, 0.0) * viewMatrix).xyz; // (streaming out flat, its outside faces up, so it's lit so)
  if (dot(cN.xz, uCapeBack.xz) > 0.0) cN.y += 4.5 * length(uCape.xz) * aCape; vNormal = normalize((viewMatrix * vec4(cN, 0.0)).xyz);
#endif
}
#include <logdepthbuf_vertex>`);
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
  p.w = still ? 0 : CLOAK.flap * k * Math.min(1.4, out / 0.4); o.back.value.set(bx, 0, bz, still ? 0 : o.back.value.w + dt);
}
