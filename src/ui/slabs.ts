// The dungeons' laid floors, stone by stone (Steve 2026-12-25: "Do a review of floor textures everywhere"): their models are flat
// rectangles over a dark sheet, so each stone, board or plate is found here by its shape, and paint.ts (role `floor`) gives it a
// worn edge that catches the light, a tone of its own, and chips, grain or scratches. No model needs anything done to it.
import * as THREE from 'three';

/** The places floored with metal. */
const METAL = /^dg_(gno|mec|bot|arc|tk)_/;
/** A copy of a floor's geometry with, at every corner, `slab`: how far it is from the middle of its stone (x, z) and half the stone's
 *  size (0 for what isn't one: the sheet under them, rings, rivets), and `stuff`: 0 stone, 1 wood, 2 metal. */
export function slabbed(kind: string, from: THREE.BufferGeometry, matrix: THREE.Matrix4): THREE.BufferGeometry {
  const pos = from.getAttribute('position'), n = pos.count, ix = from.getIndex(), P: THREE.Vector3[] = [];
  for (let k = 0; k < n; k++) P.push(new THREE.Vector3().fromBufferAttribute(pos, k).applyMatrix4(matrix));
  const up = Array.from({ length: n }, (_, k) => k), top = (k: number) => { while (up[k] !== k) k = up[k] = up[up[k]]; return k; };
  for (let t = 0, m = ix?.count ?? n; t < m; t += 3) { const [a, b, c] = [0, 1, 2].map(j => top(ix ? ix.getX(t + j) : t + j)); up[a] = b; up[top(c)] = top(b); }
  const bits = new Map<number, number[]>();
  for (let k = 0; k < n; k++) { const r = top(k), list = bits.get(r); if (list) list.push(k); else bits.set(r, [k]); }
  const slab = new Float32Array(n * 4), stuff = new Float32Array(n).fill(METAL.test(kind) ? 2 : 0);
  const stones: { list: number[]; w: number; h: number }[] = [];
  for (const list of bits.values()) {
    const box = new THREE.Box3().setFromPoints(list.map(k => P[k])), w = box.max.x - box.min.x, h = box.max.z - box.min.z;
    const x = (box.max.x + box.min.x) / 2, z = (box.max.z + box.min.z) / 2;
    if (box.max.y - box.min.y > 0.02 || Math.min(w, h) < 0.3 || Math.min(w, h) > 3.4) continue;
    if (list.length > 9 || list.some(k => Math.abs(Math.abs(P[k].x - x) - w / 2) > 0.02 && Math.abs(Math.abs(P[k].z - z) - h / 2) > 0.02 && Math.hypot(P[k].x - x, P[k].z - z) > 0.02)) continue; // (not a rectangle: a lozenge, a ring's piece)
    for (const k of list) slab.set([P[k].x - x, P[k].z - z, w / 2, h / 2], k * 4);
    stones.push({ list, w, h });
  }
  const boards = stones.filter(s => Math.max(s.w, s.h) > 3.5 && Math.min(s.w, s.h) < 0.9); // (long and narrow, side by side)
  if (boards.length > 4) for (const s of boards) for (const k of s.list) stuff[k] = 1;
  const g = from.clone();
  g.setAttribute('slab', new THREE.BufferAttribute(slab, 4)); g.setAttribute('stuff', new THREE.BufferAttribute(stuff, 1));
  return g;
}
/** The painting itself, as paint.ts puts it in its shader: its varyings, how they're set, and `d` and `amt` worked out from them. */
export const SLABS = {
  vertexHead: 'attribute vec4 slab; attribute float stuff;\nvarying vec4 vSlab; varying vec2 vSlabX, vSlabZ; varying float vStuff;',
  vertex: `vSlab = slab; vStuff = stuff;
{ mat3 lies = mat3(modelMatrix);
#ifdef USE_INSTANCING
  lies = lies * mat3(instanceMatrix);
#endif
  vSlabX = normalize((lies * vec3(1.0, 0.0, 0.0)).xz); vSlabZ = normalize((lies * vec3(0.0, 0.0, 1.0)).xz); }`,
  head: 'uniform sampler2D tSlab; varying vec4 vSlab; varying vec2 vSlabX, vSlabZ; varying float vStuff;',
  body: `if (ay > 0.8) {
      bool one = vSlab.z > 0.1; // (a stone, not the sheet they lie on or a pattern drawn over them)
      vec2 mine = one ? floor((pw.xz - vSlabX * vSlab.x - vSlabZ * vSlab.y) * 4.0 + 0.5) : vec2(0.0);
      vec2 luck = fract(sin(vec2(dot(mine, vec2(12.99, 78.23)), dot(mine, vec2(39.35, 11.14)))) * vec2(4375.85, 2571.31));
      vec2 at = vec2(pw.x, -pw.z);
      if (vStuff > 0.5 && vStuff < 1.5) at = vSlab.z > vSlab.w ? vSlab.xy : vSlab.yx; // (a board's grain runs along it)
      vec3 face = texture2D(tSlab, at / 3.6 + luck).rgb;
      d = vStuff < 0.5 ? face.r : vStuff < 1.5 ? face.g : face.b; amt = 1.0;
      if (one) {
        // How far in from its edge, the edge worn and chipped by the noise; then the light on its rim, from the top left as on all the ground.
        float rough = texture2D(tPaintB, pw.xz / 1.7).g - 0.5, hard = vStuff > 0.5 ? 0.35 : 1.0;
        vec2 room = vSlab.zw - abs(vSlab.xy), r = max(0.09 - room, 0.0);
        float e = min(min(room.x, room.y), 0.09 - length(r)) + rough * 0.05 * hard - 0.012;
        vec2 out2 = room.x < room.y ? vSlabX * sign(vSlab.x) : vSlabZ * sign(vSlab.y);
        float rim = 1.0 - smoothstep(0.02, 0.11, e), lit = dot(out2, vec2(-0.55, -0.83));
        diffuseColor.rgb *= (1.0 + (luck.x - 0.5) * 0.26 * (0.6 + 0.4 * hard)) * (1.0 + rim * (lit > 0.0 ? lit * 0.55 : lit * 0.42)) * mix(0.3, 1.0, smoothstep(-0.012, 0.022, e));
      }
    }`,
};
