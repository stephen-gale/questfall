// The Undead's bare bones (Steve 2026-12-29: "Try matching wow now"; docs/races.md): the flesh and whatever's worn over it gone at the elbows and
// knees, a knob of bone at each shoulder, the spine through the back, and claws on hands and feet, as every one of them has in WoW. Nothing's
// modelled again: each limb's points are told how far along it they are as they load (`gnaw`), what's by a joint isn't drawn (`GNAWED`, put into
// their paint: paint.ts), and one set of bones is made to each body's own measure.
import * as THREE from 'three';
import { headOf, maskOn, toHead } from './faces';
import type { Build } from './physique';
import { drawn } from './physique';

/** Half of what's missing at the joint, each side of it (m, on KayKit's figure): the upper arm's, the forearm's, the thigh's, the shin's. */
const GONE = { arm: [0.07, 0.085], leg: [0.062, 0.05] } as const;
/** How far off its bone a sleeve or a trouser leg may be: past it it's a gown's skirt or a bell sleeve, which hangs over the bones whole. */
const LOOSE = { arm: 0.3, leg: 0.24 } as const;
const LIMBS = (['arm', 'leg'] as const).flatMap(limb => (['l', 'r'] as const).map(side => ({ limb, side })));

type Skin = THREE.SkinnedMesh;
const boneOf = (m: Skin, name: string) => m.skeleton.bones.findIndex(b => b.name.replace('.', '') === name);
/** Tell every point how far along an arm or leg it is from the joint (1 at it, a unit each `GONE`; 0: neither), and their paint to leave out what's by one. Before the model's drawn to its build. */
export function gnaw(scene: THREE.Object3D, legs = true) {
  const done = new Set<THREE.BufferGeometry>(), v = new THREE.Vector3(), to = new THREE.Matrix4();
  scene.traverse(o => {
    const m = o as Skin, g = m.geometry; if (!m.isSkinnedMesh) return;
    for (const mat of [m.material].flat()) mat.userData.gnawed = true;
    if (done.has(g)) return; done.add(g);
    const p = g.getAttribute('position'), si = g.getAttribute('skinIndex'), sw = g.getAttribute('skinWeight'), out = new Float32Array(p.count);
    if (!/_shoulders$/.test(m.name)) for (const { limb, side } of LIMBS) if (legs || limb === 'arm') { // (a mantle's horns and fins, out over the elbow, were left as shards in the air)
      const up = boneOf(m, `upper${limb}${side}`), low = boneOf(m, `lower${limb}${side}`); if (up < 0 || low < 0) continue;
      const ends = new Set(['wrist', 'hand', 'handslot', 'foot', 'toes'].map(n => boneOf(m, n + side)).filter(i => i >= 0)), long = m.skeleton.bones[low].position.y, mine: [number, number][] = []; let loose = 0, near = 0;
      const by = [up, low].map(b => m.skeleton.boneInverses[b].clone().multiply(m.bindMatrix));
      for (let i = 0; i < p.count; i++) {
        let a = 0, b = 0, e = 0; for (let k = 0; k < 4; k++) { const w = sw.getComponent(i, k), n = si.getComponent(i, k); if (n === up) a += w; else if (n === low) b += w; else if (ends.has(n)) e += w; }
        if (a + b + e < 0.5) continue;
        const upper = a > b + e; to.copy(by[upper ? 0 : 1]); v.fromBufferAttribute(p, i).applyMatrix4(to);
        const along = upper ? v.y - long : v.y, off = Math.hypot(v.x, v.z), gone = GONE[limb][along < 0 ? 0 : 1];
        if (Math.abs(along) < 0.14) { near++; if (off > LOOSE[limb]) loose++; }
        mine.push([i, Math.max(-3, Math.min(3, along / gone))]);
      }
      if (loose > near * 0.12) continue;
      for (const [i, at] of mine) out[i] = 4 + at;
    }
    g.setAttribute('gnawed', new THREE.BufferAttribute(out, 1));
  });
}
/** Put into a figure's paint: nothing drawn at the joint, the edge of what's left torn (a plate's cut straighter), dark and dry; inside it, dark. */
export const GNAWED = {
  vertexHead: 'attribute float gnawed;\nvarying float vGnawed;', vertex: 'vGnawed = gnawed;', head: 'varying float vGnawed;',
  body: (metal: boolean) => `
  if (vGnawed > 1.5) {
    float tear = texture2D(tPaintB, vFigP.xy * 3.1 + vFigP.z * 2.3).g + 0.6 * texture2D(tPaintB, vFigP.zy * 7.0 + vFigP.x * 5.0).b - 0.8, off = abs(vGnawed - 4.0) - 1.0 + tear * ${metal ? '0.35' : '1.5'};
    if (off < 0.0) discard;
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.04, 0.026, 0.045), ${metal ? '0.55' : '0.88'} * smoothstep(0.55, 0.1, off));
    if (!gl_FrontFacing) diffuseColor.rgb = vec3(0.035, 0.018, 0.022);
  }`,
};

type Made = { pos: number[]; index: number[]; bone: number[] };
type P3 = readonly [side: number, along: number, out: number];
/** Bone along a way: `r` how thick at each place on it; its cut faces are left broad, as WoW's are. */
function bar(m: Made, put: (p: THREE.Vector3) => THREE.Vector3, bone: number, way: readonly P3[], r: readonly number[], flat = 1, S = 7, cut = false) {
  const line = new THREE.CatmullRomCurve3(way.map(p => new THREE.Vector3(...p)), false, 'centripetal'), N = (way.length - 1) * 3, d = new THREE.Vector3(), e = new THREE.Vector3(), f = new THREE.Vector3(), p = new THREE.Vector3(), first = m.pos.length / 3;
  for (let i = 0; i <= N; i++) {
    const t = i / N, u = t * (r.length - 1), j = Math.min(r.length - 2, Math.floor(u)), k = u - j, s = k * k * (3 - 2 * k), w = r[j] + (r[j + 1] - r[j]) * s; line.getPoint(t, p); line.getTangent(t, d);
    e.set(1, 0, 0).addScaledVector(d, -d.x); if (e.lengthSq() < 0.05) e.set(0, 0, 1).addScaledVector(d, -d.z); e.normalize(); f.crossVectors(d, e);
    for (let q = 0; q < S; q++) { const a = q / S * Math.PI * 2, v = p.clone().addScaledVector(e, Math.cos(a) * w * flat).addScaledVector(f, Math.sin(a) * w); put(v); m.pos.push(v.x, v.y, v.z); m.bone.push(bone); }
  }
  for (let i = 0; i < N; i++) for (let q = 0; q < S; q++) { const a = first + i * S + q, b = first + i * S + (q + 1) % S; m.index.push(a, b, a + S, b, b + S, a + S); }
  if (cut) for (let i = first; i < m.pos.length / 3; i++) for (let j = 0; j < 3; j++) m.pos[i * 3 + j] += (((i * 37 + j * 17) % 11) / 10 - 0.5) * 0.012; // (chipped)
  for (const [end, turn] of [[0, 1], [N, 0]]) { const c = m.pos.length / 3; put(line.getPoint(end / N, p)); m.pos.push(p.x, p.y, p.z); m.bone.push(bone); for (let q = 0; q < S; q++) { const a = first + end * S + q, b = first + end * S + (q + 1) % S; if (turn) m.index.push(c, b, a); else m.index.push(c, a, b); } }
}
/** Whether what's worn covers this from here to there (a cloak over the shoulder: only chips of the bone would show). */
function hidden(on: Skin, from: THREE.Vector3, to: THREE.Vector3): boolean {
  const p = on.geometry.getAttribute('position'), x = on.geometry.getIndex(), n = x ? x.count : p.count, far = from.distanceTo(to), ray = new THREE.Ray(from, to.clone().sub(from).normalize()), t = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()], hit = new THREE.Vector3();
  for (let i = 0; i < n; i += 3) { t.forEach((v, k) => v.fromBufferAttribute(p, x ? x.getX(i + k) : i + k)); if (ray.intersectTriangle(t[0], t[1], t[2], false, hit) && hit.distanceTo(from) < far * 1.3) return true; }
  return false;
}
/** The bones themselves, on this figure's own: in its true size once it's drawn to `build`, so the build's stretch is taken out beforehand. */
export function addBones(scene: THREE.Object3D, build: Build, claws = true) {
  scene.updateMatrixWorld(true);
  const bodies: Skin[] = []; scene.traverse(o => { const m = o as Skin; if (m.isSkinnedMesh && boneOf(m, 'upperarml') >= 0 && boneOf(m, 'upperlegl') >= 0) bodies.push(m); });
  const on = bodies.find(m => /Body/.test(m.name + m.parent?.name)) ?? bodies[0]; if (!on) return;
  const m: Made = { pos: [], index: [], bone: [] }, back = on.bindMatrix.clone().invert();
  const frame = (name: string, out: THREE.Vector3) => { // (a place by this bone: across it, along it, and out the way its joint sticks out)
    const n = boneOf(on, name), b = on.skeleton.bones[n], k = drawn(build, b.name) ?? [1, 1, 1], turn = b.getWorldQuaternion(new THREE.Quaternion()).invert(), f = out.clone().applyQuaternion(turn); f.y = 0; f.normalize(); const s = new THREE.Vector3(0, 1, 0).cross(f), inv = on.skeleton.boneInverses[n].clone().invert();
    return { n, long: (b.children.find(c => (c as THREE.Bone).isBone && /^(lower|wrist|foot|toes|hand)/.test(c.name))?.position.y ?? 0.1) * k[1], put: (p: THREE.Vector3) => { const [x, y, z] = [p.x, p.y, p.z]; p.set(0, y, 0).addScaledVector(s, x).addScaledVector(f, z); p.set(p.x / k[0], p.y / k[1], p.z / k[2]).applyMatrix4(inv).applyMatrix4(back); return p; } };
  };
  const BACK = new THREE.Vector3(0, 0, -1), AHEAD = new THREE.Vector3(0, 0, 1), UP = new THREE.Vector3(0, 1, 0);
  for (const side of ['l', 'r'] as const) {
    const h = side === 'l' ? 1 : -1, upper = frame(`upperarm${side}`, BACK), fore = frame(`lowerarm${side}`, BACK), L = upper.long;
    // The elbow: the arm's one bone down to its two knuckles; the forearm's two, one hooked up behind the joint to a point.
    bar(m, upper.put, upper.n, [[0, L - 0.17, 0], [0, L - 0.07, 0.004], [0, L - 0.005, 0.008]], [0.046, 0.036, 0.034, 0.044, 0.05]);
    bar(m, upper.put, upper.n, [[-0.056, L, 0.006], [0, L + 0.004, 0.012], [0.056, L, 0.006]], [0.03, 0.043, 0.034, 0.043, 0.03]);
    bar(m, fore.put, fore.n, [[0.022, 0.19, 0], [0.018, 0.1, 0.01], [0.006, 0.02, 0.045], [0, -0.05, 0.082]], [0.034, 0.028, 0.03, 0.038, 0.036, 0.012]);
    bar(m, fore.put, fore.n, [[-0.034, 0.19, -0.004], [-0.04, 0.1, -0.012], [-0.034, 0.02, -0.02]], [0.028, 0.022, 0.024, 0.034]);
    // The knob at the top of the arm, up through the shoulder.
    const top = frame(`upperarm${side}`, UP);
    if (!hidden(on, top.put(new THREE.Vector3(0.03 * h, 0.055, 0.1)), top.put(new THREE.Vector3(0.035 * h, 0.01, 0.17)))) bar(m, top.put, top.n, [[0.02 * h, 0.1, 0.04], [0.03 * h, 0.055, 0.1], [0.035 * h, 0.02, 0.14]], [0.05, 0.046, 0.05, 0.062, 0.052], 1.2, 5, true);
    // The knee: the thigh's bone, its two knuckles, the cap before it; the shin's two.
    const thigh = frame(`upperleg${side}`, AHEAD), shin = frame(`lowerleg${side}`, AHEAD), T = thigh.long;
    bar(m, thigh.put, thigh.n, [[0, T - 0.17, 0], [0, T - 0.08, 0.004], [0, T, 0]], [0.056, 0.044, 0.042, 0.054, 0.056]);
    bar(m, thigh.put, thigh.n, [[-0.056, T - 0.004, 0], [0, T, 0.008], [0.056, T - 0.004, 0]], [0.034, 0.05, 0.04, 0.05, 0.034]);
    bar(m, thigh.put, thigh.n, [[0, T - 0.06, 0.05], [0, T - 0.008, 0.074], [0, T + 0.045, 0.05]], [0.014, 0.036, 0.04, 0.014], 1.3);
    bar(m, shin.put, shin.n, [[0.01, 0.17, 0], [0.008, 0.08, 0.008], [0, 0.02, 0.004]], [0.044, 0.038, 0.042, 0.064, 0.05]);
    bar(m, shin.put, shin.n, [[-0.052, 0.16, -0.012], [-0.056, 0.09, -0.016], [-0.05, 0.03, -0.012]], [0.024, 0.018, 0.02, 0.03]);
    if (claws) {
      const foot = frame(`toes${side}`, UP), n = boneOf(on, `hand${side}`), size = drawn(build, 'hand') ?? [1, 1, 1], inv = on.skeleton.boneInverses[n].clone().invert(), hand = (p: THREE.Vector3) => p.set(p.x / size[0], p.y / size[1], p.z / size[2]).applyMatrix4(inv).applyMatrix4(back);
      for (const x of [-0.078, -0.027, 0.027, 0.078]) bar(m, hand, n, [[x, 0.15, 0], [x, 0.215, -0.02], [x, 0.25, -0.075]], [0.02, 0.022, 0.015, 0.003], 0.9, 5);
      for (const [x, w] of [[-0.07, 0.9], [0, 1.1], [0.07, 0.9]]) bar(m, foot.put, foot.n, [[x, 0.06, 0.03], [x * 1.12, 0.13, 0.036], [x * 1.18, 0.19, -0.006]], [0.026 * w, 0.03 * w, 0.02 * w, 0.004], 1, 5);
    }
  }
  // The spine: a knuckle of it standing out at each step down the back, from where that body's own back is.
  const chest = boneOf(on, 'chest'), to = on.skeleton.boneInverses[chest].clone().multiply(on.bindMatrix), v = new THREE.Vector3(), pos = on.geometry.getAttribute('position'), k = drawn(build, 'chest') ?? [1, 1, 1], home = to.clone().invert();
  for (const [i, y] of [-0.03, 0.04, 0.11, 0.175].entries()) {
    let z = 0; for (let q = 0; q < pos.count; q++) { v.fromBufferAttribute(pos, q).applyMatrix4(to); if (Math.abs(v.x) < 0.09 && Math.abs(v.y - y) < 0.06) z = Math.min(z, v.z); } if (!z || z < -0.36) continue; // (that's a cape)
    const put = (p: THREE.Vector3) => p.set(p.x / k[0], y + p.y / k[1], z + p.z / k[2]).applyMatrix4(home), big = [0.8, 1, 1, 0.8][i];
    bar(m, put, chest, [[0, 0.02, 0.03], [0, 0.004, -0.012], [0, -0.012, -0.055 * big]], [0.04, 0.036, 0.024, 0.008], 0.8, 5, true);
  }
  hang(m, on, 'Bones', new THREE.MeshStandardMaterial({ name: 'bare_bone', color: 0xa08058, roughness: 0.85, metalness: 0, side: THREE.DoubleSide }));
}
/** A Drooler's tongue out over his chin, on a mob's or townsman's face (a player's: facialStyles.ts). */
export function addTongue(scene: THREE.Object3D, colour: number) {
  const face = scene.getObjectByName('Face') as Skin | undefined, put = face?.userData.put as number[] | undefined, grid = face && maskOn(((face.material as THREE.Material).userData.face as { of: string }).of); if (!face || !put || !grid) return;
  const m: Made = { pos: [], index: [], bone: [] }, by = toHead(face), out = by.clone().invert(), lip = new THREE.Vector3().fromArray(grid.points, (28 * grid.cols + (grid.cols >> 1)) * 3).applyMatrix4(new THREE.Matrix4().fromArray(put)).applyMatrix4(by);
  bar(m, p => p.add(lip).applyMatrix4(out), headOf(face), [[0, 0.005, -0.05], [0, -0.03, 0.01], [0, -0.075, 0.047], [0, -0.15, 0.045], [0, -0.225, 0.025]], [0.018, 0.02, 0.018, 0.014, 0.003], 2);
  hang(m, face, 'Tongue', new THREE.MeshStandardMaterial({ name: 'tongue', color: colour, roughness: 0.5, metalness: 0 }));
}
function hang(m: Made, on: Skin, name: string, mat: THREE.Material) {
  const n = m.bone.length, g = new THREE.BufferGeometry(), si = new Uint16Array(n * 4), sw = new Float32Array(n * 4), uv = new Float32Array(n * 2); m.bone.forEach((b, i) => { si[i * 4] = b; sw[i * 4] = 1; });
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(m.pos), 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(m.index); g.computeVertexNormals(); g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
  const mesh = new THREE.SkinnedMesh(g, mat); mesh.name = name; mesh.position.copy(on.position); mesh.quaternion.copy(on.quaternion); mesh.scale.copy(on.scale); mesh.castShadow = true; mesh.frustumCulled = on.frustumCulled; on.parent!.add(mesh); mesh.bind(on.skeleton, on.bindMatrix);
}
