// The dungeons' laid floors, stone by stone (Steve 2026-12-25: "Do a review of floor textures everywhere"): their models are flat
// rectangles over a dark sheet, so each stone, board or plate is found here by its shape, and paint.ts (role `floor`) gives it a
// worn edge that catches the light, a tone of its own, and chips, grain or scratches. No model needs anything done to it.
import * as THREE from 'three';

/** The places floored with metal. */
const METAL = /^dg_(gno|mec|bot|arc|tk)_/;
/** What has gathered on each dungeon's floor over the years (Steve 2026-12-25: a better looking game; every floor had been swept clean,
 *  which made them all look alike): by its models' code, its colour and how much of the floor it covers (0 to 1). It lies in drifts,
 *  thickest in the joints, and where there's none the stones are trodden bare. */
const MOSS = 0x47562a, DUST = 0x6e5e48, SAND = 0xa8864f, FROST = 0xc2d4e2, SOOT = 0x1e1816, RED = 0x6a3220;
export const LAIN: Record<string, [colour: number, much: number]> = {
  wc: [MOSS, 0.6], mar: [MOSS, 0.55], st: [MOSS, 0.6], zg: [MOSS, 0.55], za: [MOSS, 0.5], gdk: [MOSS, 0.5], dtk: [0x5a5a30, 0.5], bot: [0x4a6a34, 0.4], dme: [MOSS, 0.55], dmw: [0x5a6a4a, 0.45], dmn: [0x5e5638, 0.5], ubg: [MOSS, 0.6], spn: [0x4a5a4a, 0.5], bfd: [0x2c5e50, 0.6], ssc: [0x2f625c, 0.5], stv: [0x3a5e54, 0.45], sml: [0x5c4632, 0.4], sma: [0x5c4632, 0.5], smc: [0x5c4632, 0.35], smg: [MOSS, 0.55],
  sfk: [0x4a4238, 0.5], stk: [0x7a6844, 0.5], kz: [0x5c4e4a, 0.45], ohb: [DUST, 0.5], uld: [0x96733f, 0.5], hos: [0x8c7c5c, 0.45], hol: [0x8c7c5c, 0.4], ulr: [0x84785e, 0.35], vau: [0x8a7a56, 0.4], toc: [SAND, 0.45], tcr: [0x5c564c, 0.35], sch: [0x43382e, 0.55], stl: [0x6c6054, 0.5], std: [0x4c423a, 0.55], dm: [DUST, 0.5],
  zf: [SAND, 0.6], aqr: [0xa06a48, 0.55], aqt: [0x9a6440, 0.5], sw: [0xb09058, 0.35], mgt: [0xa88a54, 0.35], tk: [0x7a64a0, 0.25], mec: [0x5a4a66, 0.3], arc: [0x54446a, 0.35],
  utk: [0x5a4c40, 0.5], utp: [FROST, 0.45], nex: [FROST, 0.45], ocu: [0x9ab0d8, 0.35], azn: [0x7f9ab0, 0.45], fos: [0x8fb0bc, 0.4], pos: [FROST, 0.5], hor: [0xa8c4d4, 0.4], icc: [0x9ab4c2, 0.4], eye: [0x90a8e0, 0.35], ahk: [0x54406e, 0.5], vlh: [0x4a4470, 0.3],
  brd: [SOOT, 0.55], lbrs: [SOOT, 0.5], ubrs: [SOOT, 0.5], bwl: [SOOT, 0.5], mc: [SOOT, 0.5], rfc: [0x4a2a1c, 0.5], hfr: [RED, 0.55], bfu: [0x3a3a26, 0.5], shh: [RED, 0.5], mag: [RED, 0.45], grl: [0x6a5a4a, 0.5], bt: [0x3a3a30, 0.5], gno: [0x3e3418, 0.5], nax: [0x3a4428, 0.45], auc: [0x8a8496, 0.45], mnt: [0x4c6664, 0.45], sth: [0x5a4c60, 0.45], shl: [0x33283c, 0.5],
};
/** A floor's own, for its shader: the colour, and how much. */
export function lainOn(kind: string): THREE.Vector4 {
  const [hex, much] = LAIN[/^dg_([a-z]+)_/.exec(kind)?.[1] ?? ''] ?? [DUST, 0.4], c = new THREE.Color(hex);
  return new THREE.Vector4(c.r, c.g, c.b, much);
}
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
  vertexHead: 'uniform sampler2D tPaintB; attribute vec4 slab; attribute float stuff;\nvarying vec4 vSlab; varying vec2 vSlabX, vSlabZ; varying float vStuff, vBroad;',
  vertex: `vSlab = slab; vStuff = stuff;
{ mat3 lies = mat3(modelMatrix);
#ifdef USE_INSTANCING
  lies = lies * mat3(instanceMatrix);
#endif
  vSlabX = normalize((lies * vec3(1.0, 0.0, 0.0)).xz); vSlabZ = normalize((lies * vec3(0.0, 0.0, 1.0)).xz);
  vec4 stands = vec4(position, 1.0); // (how much has gathered hereabouts: it changes slowly, so once a corner does)
#ifdef USE_INSTANCING
  stands = instanceMatrix * stands;
#endif
  stands = modelMatrix * stands;
  vBroad = clamp((textureLod(tPaintB, (stands.xz + stands.y) / 23.0, 3.0).g - 0.5) * 2.0 + 0.5, 0.0, 1.0); }`,
  head: 'uniform sampler2D tSlab; uniform vec4 uLain; varying vec4 vSlab; varying vec2 vSlabX, vSlabZ; varying float vStuff, vBroad;',
  body: `if (ay > 0.8) {
      bool one = vSlab.z > 0.1; // (a stone, not the sheet they lie on or a pattern drawn over them)
      vec2 mine = one ? floor((pw.xz - vSlabX * vSlab.x - vSlabZ * vSlab.y) * 4.0 + 0.5) : vec2(0.0);
      vec3 toss = fract(mine.xyx * vec3(0.1031, 0.1030, 0.0973)); toss += dot(toss, toss.yzx + 33.33); vec2 luck = fract((toss.xx + toss.yz) * toss.zy);
      vec2 at = vec2(pw.x, -pw.z);
      if (vStuff > 0.5 && vStuff < 1.5) at = vSlab.z > vSlab.w ? vSlab.xy : vSlab.yx; // (a board's grain runs along it)
      vec3 face = texture2D(tSlab, at / 3.6 + luck).rgb;
      d = vStuff < 0.5 ? face.r : vStuff < 1.5 ? face.g : face.b; amt = 1.0;
      float rough = texture2D(tPaintB, pw.xz / 1.7).g - 0.5, joint = 1.0;
      if (one) {
        // How far in from its edge, the edge worn and chipped by the noise; then the light on its rim, from the top left as on all the ground.
        float hard = vStuff > 0.5 ? 0.35 : 1.0;
        vec2 room = vSlab.zw - abs(vSlab.xy), r = max(0.09 - room, 0.0);
        float e = min(min(room.x, room.y), 0.09 - length(r)) + rough * 0.05 * hard - 0.012;
        vec2 out2 = room.x < room.y ? vSlabX * sign(vSlab.x) : vSlabZ * sign(vSlab.y);
        float rim = 1.0 - smoothstep(0.02, 0.11, e), lit = dot(out2, vec2(-0.55, -0.83));
        diffuseColor.rgb *= (1.0 + (luck.x - 0.5) * 0.26 * (0.6 + 0.4 * hard)) * (1.0 + rim * (lit > 0.0 ? lit * 0.55 : lit * 0.42)) * mix(0.3, 1.0, smoothstep(-0.012, 0.022, e));
        joint = rim;
      }
      // What's gathered on it, in drifts a few strides across.
      float drift = vBroad + rough * 0.5 + joint * 0.12 - (d - 0.5) * 0.25, lain = smoothstep(0.0, 0.16, drift - 0.78 + uLain.a * 0.4);
      vec3 heap = uLain.rgb * (0.75 + 0.9 * (rough + 0.5) * d);
      diffuseColor.rgb = mix(diffuseColor.rgb * (1.0 + 0.16 * (0.5 - vBroad) * (1.0 - lain)), heap, lain * 0.72);
    }`,
};
