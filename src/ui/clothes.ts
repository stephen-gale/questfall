// The plain clothes everyone starts in, wherever an armour slot is empty (Steve, 2026-12-27: "We need to improve ... these
// default armour textures"): a woollen shirt, a leather belt with a buckle, trousers and boots, on the heroes' own bodies.
// The bodies' models are flat colours from a palette, a swatch for each thing sewn on them, so the swatch says what each
// part is made of (CUT). How it hangs (folds, seams, stitches, a patch) is wrapped once round each part, and what it's made
// of (weave, leather, wear) laid over it: greys painted by scripts/clothes-tiles.py. All of it is worked out from the body
// itself as it's first dressed, so every race and both sexes have it with no files of their own.
import * as THREE from 'three';
import { asset } from './asset';

/** What a part is made of. (`none`: a crest, which a plain shirt hasn't.) */
const STUFF = ['shirt', 'trim', 'leather', 'metal', 'skin', 'trousers', 'boots', 'none', 'linen'] as const;
type Stuff = typeof STUFF[number];
/** How a point's told which it is (its `stuff`). */
export const stuffOf = (s: string) => STUFF.indexOf(s as Stuff);
/** What each swatch of the bodies' palettes is (its column of 8 and row of 4), by part. */
const CUT: Record<string, Record<string, Stuff>> = {
  Knight_Body: { '3,0': 'shirt', '6,0': 'leather', '7,1': 'linen', '2,1': 'metal', '7,0': 'trim', '0,1': 'none', '1,1': 'none' },
  Knight_Arm: { '3,0': 'shirt', '4,0': 'linen', '7,0': 'trim', '6,0': 'leather' },
  Knight_Leg: { '3,0': 'boots', '7,0': 'leather', '7,1': 'trousers', '6,0': 'leather' },
  Rogue_Body: { '0,1': 'shirt', '7,1': 'trousers', '5,0': 'leather', '6,0': 'boots', '3,0': 'metal', '1,1': 'trim' },
  Rogue_Arm: { '0,1': 'shirt', '5,2': 'skin', '5,0': 'leather', '1,1': 'trim' },
  Rogue_Leg: { '3,2': 'boots', '0,0': 'skin', '7,1': 'trousers' },
  Mage_Body: { '2,2': 'boots', '0,2': 'linen', '3,0': 'metal', '4,0': 'trim', '7,1': 'linen', '0,1': 'shirt', '5,0': 'leather' },
  Mage_Arm: { '0,1': 'shirt', '4,0': 'trim', '7,2': 'skin' },
  Mage_Leg: { '3,2': 'boots', '7,1': 'trousers' },
};
/** The colour of each stuff. */
const DYE: Record<Exclude<Stuff, 'skin' | 'none'>, number> = { shirt: 0x7c6048, trim: 0x9c8560, leather: 0x432c1d, metal: 0xa8956a, trousers: 0x4d463f, boots: 0x5a3f2a, linen: 0xb3a488 };
/** Height of what's measured in a figure's heights (`paintP`), in metres. */
const TALL = 1.8;

// ── The greys ────────────────────────────────────────────────────────────────────────────────────────────────────
const S = 512;
const plain = () => { const t = new THREE.DataTexture(new Uint8Array([128, 128, 128, 255]), 1, 1); t.needsUpdate = true; return t; };
const cutTex: { value: THREE.Texture } = { value: plain() }, stuffTex: { value: THREE.Texture } = { value: plain() };
let coming: Promise<void> | null = null;
/** Fetches the painted cloth, once: plain colours till it's in (and if it can't be had). */
export const loadClothes = () => coming ??= Promise.all([['cut', cutTex], ['stuff', stuffTex]].map(async ([name, to]) => {
  const im = new Image(); im.src = asset(`clothes/${name}.webp`);
  try { await im.decode(); } catch { return; }
  const c = document.createElement('canvas'); c.width = S * 3; c.height = S;
  const g = c.getContext('2d', { willReadFrequently: true })!; g.drawImage(im, 0, 0);
  const px = g.getImageData(0, 0, S * 3, S).data, out = new Uint8Array(S * S * 4);
  for (let y = 0, k = 0; y < S; y++) for (let x = 0; x < S; x++, k += 4) { // (three greys side by side, top row first, into one texture, bottom row first)
    const row = (S - 1 - y) * S * 3 + x; out[k] = px[row * 4]; out[k + 1] = px[(row + S) * 4]; out[k + 2] = px[(row + S * 2) * 4]; out[k + 3] = 255;
  }
  const t = new THREE.DataTexture(out, S, S); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter;
  t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; (to as typeof cutTex).value = t;
})).then(() => undefined);

// ── Cutting them out ─────────────────────────────────────────────────────────────────────────────────────────────
const partOf = (name: string) => name.replace(/Left$|Right$/, '');
interface Patch { p: THREE.Vector3; n: THREE.Vector3; area: number }

/** Work out, for each point of a body's parts: what it's made of (`stuff`), where it is round and along its part, and how hidden
 *  from the light it is (`cloth`: x and y across the part; along it; 0 open to 1 in a crease). Once per model, shared by its copies. */
export function cutClothes(body: THREE.Object3D) {
  const parts: THREE.SkinnedMesh[] = [], around: Patch[] = [];
  body.traverse(o => { if ((o as THREE.Mesh).isMesh && CUT[partOf(o.name)] && o.visible) parts.push(o as THREE.SkinnedMesh); });
  if (!parts.length || parts.every(m => m.geometry.getAttribute('cloth'))) return;
  for (const m of parts) if (!m.geometry.getAttribute('stuff')) { sort(m); if (m.name === 'Knight_Body') mend(m.geometry); }
  for (const m of parts) around.push(...patches(m.geometry));
  for (const m of parts) if (!m.geometry.getAttribute('cloth')) cut(m, around);
}
/** What each triangle's made of, by its swatch. */
function sort(m: THREE.SkinnedMesh) {
  const g = m.geometry, swatches = CUT[partOf(m.name)], uv = g.getAttribute('uv'), idx = g.getIndex()!;
  const map = ((Array.isArray(m.material) ? m.material[0] : m.material) as THREE.MeshStandardMaterial).map;
  const stuff = new Float32Array(uv.count), at = new THREE.Vector2();
  for (let i = 0; i < idx.count; i += 3) {
    let u = 0, v = 0;
    for (let k = 0; k < 3; k++) { at.set(uv.getX(idx.getX(i + k)), uv.getY(idx.getX(i + k))); if (map) at.applyMatrix3(map.matrix); u += at.x / 3; v += at.y / 3; }
    const s = STUFF.indexOf(swatches[`${Math.floor(u * 8)},${Math.floor(v * 4)}`] ?? 'shirt');
    for (let k = 0; k < 3; k++) stuff[idx.getX(i + k)] = s;
  }
  g.setAttribute('stuff', new THREE.BufferAttribute(stuff, 1));
}
/** The Knight's shirt has a hole behind his crest: closed from its own edge, for when the crest's off. */
function mend(g: THREE.BufferGeometry) {
  const P = g.getAttribute('paintP'), idx = g.getIndex()!, stuff = g.getAttribute('stuff'), none = STUFF.indexOf('none'), shirt = STUFF.indexOf('shirt');
  const place = (i: number) => `${Math.round(P.getX(i) * 4e3)},${Math.round(P.getY(i) * 4e3)},${Math.round(P.getZ(i) * 4e3)}`, edges = new Map<string, [number, number]>(), crest = new THREE.Box3(), p = new THREE.Vector3();
  for (let i = 0; i < idx.count; i += 3) {
    const t = [idx.getX(i), idx.getX(i + 1), idx.getX(i + 2)];
    if (stuff.getX(t[0]) === none) { for (const v of t) crest.expandByPoint(p.fromBufferAttribute(P, v)); continue; }
    for (let k = 0; k < 3; k++) { const a = t[k], b = t[(k + 1) % 3]; if (!edges.delete(`${place(b)}|${place(a)}`)) edges.set(`${place(a)}|${place(b)}`, [a, b]); } // (an edge met again the other way is inside)
  }
  crest.expandByScalar(0.01);
  const gap = [...edges.values()].filter(e => e.every(v => stuff.getX(v) === shirt && crest.containsPoint(p.fromBufferAttribute(P, v))));
  if (gap.length < 3) return;
  const to = gap[0][0], more: number[] = [];
  for (const [a, b] of gap) if (place(a) !== place(to) && place(b) !== place(to)) more.push(b, a, to);
  g.setIndex([...Array.from(idx.array), ...more]);
}
/** A part's surface as a few hundred flat patches, for what shades what. */
function patches(g: THREE.BufferGeometry): Patch[] {
  const P = g.getAttribute('paintP'), N = g.getAttribute('normal'), idx = g.getIndex()!, stuff = g.getAttribute('stuff'), NONE = STUFF.indexOf('none'), cells = new Map<string, Patch>();
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), n = new THREE.Vector3(), out = new THREE.Vector3();
  for (let i = 0; i < idx.count; i += 3) {
    const [x, y, z] = [idx.getX(i), idx.getX(i + 1), idx.getX(i + 2)]; if (stuff.getX(x) === NONE) continue;
    a.fromBufferAttribute(P, x); b.fromBufferAttribute(P, y); c.fromBufferAttribute(P, z); out.fromBufferAttribute(N, x);
    n.copy(b).sub(a).cross(c.clone().sub(a)).multiplyScalar(TALL * TALL / 2); const area = n.length(); if (!area) continue;
    a.add(b).add(c).multiplyScalar(TALL / 3);
    const key = [a.x, a.y, a.z].map(v => Math.round(v / 0.08)).join() + (Math.abs(out.x) > 0.7 ? 'x' + Math.sign(out.x) : Math.abs(out.y) > 0.7 ? 'y' + Math.sign(out.y) : 'z' + Math.sign(out.z));
    const q = cells.get(key) ?? { p: new THREE.Vector3(), n: new THREE.Vector3(), area: 0 };
    q.p.addScaledVector(a, area); q.n.add(n); q.area += area; cells.set(key, q);
  }
  return [...cells.values()].map(q => ({ p: q.p.divideScalar(q.area), n: q.n.normalize(), area: q.area }));
}
function cut(m: THREE.SkinnedMesh, around: Patch[]) {
  const g = m.geometry, name = partOf(m.name), P = g.getAttribute('paintP'), N = g.getAttribute('normal'), n = P.count;
  const stuff = g.getAttribute('stuff').array, cloth = new Float32Array(n * 4);
  // Along the part: an arm out from the shoulder, the body and legs up. Marks on the way (its joints, or the belt) come at the same place in the picture whatever the build.
  const arm = name.endsWith('_Arm'), leg = name.endsWith('_Leg'), along = (i: number) => arm ? Math.abs(P.getX(i)) : P.getY(i);
  const most = new Uint8Array(n), W = g.getAttribute('skinWeight'), B = g.getAttribute('skinIndex'); // (the bone each point goes with most)
  for (let i = 0; i < n; i++) { let best = 0; for (let k = 1; k < 4; k++) if (W.getComponent(i, k) > W.getComponent(i, best)) best = k; most[i] = B.getComponent(i, best); }
  const bone = (re: RegExp) => { const on = m.skeleton.bones.map(b => re.test(b.name)); return (i: number) => on[most[i]]; };
  const range = (of: (i: number) => boolean) => { let lo = Infinity, hi = -Infinity; for (let i = 0; i < n; i++) if (of(i)) { lo = Math.min(lo, along(i)); hi = Math.max(hi, along(i)); } return [lo, hi]; };
  const [lo, hi] = range(() => true), marks: [number, number][] = [];
  if (arm) { const [elbow] = range(bone(/^lowerarm/)), [hand] = range(bone(/^(wrist|hand)/)); marks.push([lo, 0], [elbow, 0.5 / 1.3], [hand, 1 / 1.3], [hi, 1]); }
  else if (leg) { const [, ankle] = range(bone(/^(foot|toes)/)), [, knee] = range(bone(/^lowerleg/)); marks.push([lo, 0], [ankle, 0.2], [knee, 0.55], [hi, 1]); }
  else { const [a, b] = range(i => STUFF[stuff[i]] === 'leather'); marks.push([lo, 0], [(a + b) / 2, 0.3], [hi, 1]); }
  const ok = marks.filter(([v], k) => Number.isFinite(v) && (k === 0 || v > marks[k - 1][0] + 1e-4 || k === marks.length - 1));
  const place = (v: number) => { let k = 1; while (k < ok.length - 1 && v > ok[k][0]) k++; const [a, s] = ok[k - 1], [b, t] = ok[k]; return s + (t - s) * (v - a) / (b - a || 1); };
  // Across it, from its middle.
  const foot = bone(/^(foot|toes)/), hand = bone(/^hand/); let cx = 0, cy = 0; const X = (i: number) => arm ? P.getY(i) : P.getX(i), Z = (i: number) => P.getZ(i);
  { let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity; for (let i = 0; i < n; i++) { if (leg && foot(i)) continue; x0 = Math.min(x0, X(i)); x1 = Math.max(x1, X(i)); z0 = Math.min(z0, Z(i)); z1 = Math.max(z1, Z(i)); } cx = (x0 + x1) / 2; cy = (z0 + z1) / 2; }
  let unit = TALL;
  if (arm) { let a = Infinity, b = -Infinity; for (let i = 0; i < n; i++) if (hand(i)) { a = Math.min(a, Z(i)); b = Math.max(b, Z(i)); } if (b > a) { cy = (a + b) / 2; unit = 2 / (b - a); } } // (an arm in hands' widths, for the fingers)
  // How hidden it is: what of the clothes round about stands over it. (Points at one place share it, and their mean way out.)
  const places = new Map<string, number[]>();
  for (let i = 0; i < n; i++) { const k = `${Math.round(P.getX(i) * 4e3)},${Math.round(P.getY(i) * 4e3)},${Math.round(P.getZ(i) * 4e3)}`; const l = places.get(k); if (l) l.push(i); else places.set(k, [i]); }
  const R = 0.26, near = new Float64Array(around.length * 4), A = Float64Array.from(around.flatMap(q => [q.p.x, q.p.y, q.p.z, q.n.x, q.n.y, q.n.z, q.area]));
  for (const l of places.values()) {
    const x = P.getX(l[0]) * TALL, y = P.getY(l[0]) * TALL, z = P.getZ(l[0]) * TALL; let many = 0; // (the patches near it: which way each is, how far, how much of the sky it could take)
    for (let a = 0; a < A.length; a += 7) {
      const dx = A[a] - x, dy = A[a + 1] - y; if (dx > R || dx < -R || dy > R || dy < -R) continue;
      const dz = A[a + 2] - z, r2 = dx * dx + dy * dy + dz * dz; if (r2 > R * R || r2 < 1e-6) continue;
      const r = Math.sqrt(r2), o = many++ * 4; near[o] = dx / r; near[o + 1] = dy / r; near[o + 2] = dz / r;
      near[o + 3] = A[a + 6] / (A[a + 6] + Math.PI * r2) * (1 - r / R) * Math.max(0.25, -(dx * A[a + 3] + dy * A[a + 4] + dz * A[a + 5]) / r);
    }
    for (const i of l) {
      const nx = N.getX(i), ny = N.getY(i), nz = N.getZ(i), long = Math.hypot(nx, ny, nz) || 1; let hid = 0;
      for (let o = 0; o < many * 4; o += 4) { const c = (near[o] * nx + near[o + 1] * ny + near[o + 2] * nz) / long; if (c > 0.12) hid += c * near[o + 3]; }
      const t = place(along(i)), nick = name.endsWith('_Body') && STUFF[stuff[i]] === 'linen' && t < 0.8 && (t > 0.3 || name.startsWith('Mage')); // (a nick in the cloth, too small to be a hole)
      cloth[i * 4] = (X(i) - cx) * unit; cloth[i * 4 + 1] = (Z(i) - cy) * unit; cloth[i * 4 + 2] = t; cloth[i * 4 + 3] = nick ? 0.2 : Math.min(1, hid * 1.6);
    }
  }
  g.setAttribute('cloth', new THREE.BufferAttribute(cloth, 4));
}

// ── Drawing them ─────────────────────────────────────────────────────────────────────────────────────────────────
const rgb = (hex: number) => { const c = new THREE.Color(hex); return `vec3(${[c.r, c.g, c.b].map(v => v.toFixed(4)).join()})`; };
const is = (s: Stuff) => STUFF.indexOf(s);
/** Bare skin, cloth of a colour, or a short top of that colour over a bare waist. */
export type Plain = number | 'bare' | { crop: number };
/** Where a short top ends, up the body as `place` measures it. */
const CROP = 0.7;
/** A villain's own plain clothes in one slot (costume.ts). */
export function plainAs(mat: THREE.Material, as: Plain | undefined, skin?: number) {
  const u = mat.userData.plain as { uAs: { value: number }; uDye: { value: THREE.Color }; uSkin: { value: THREE.Color } } | undefined; if (!u) return;
  u.uAs.value = as === 'bare' ? 1 : as === undefined ? 0 : typeof as === 'number' ? 2 : 3; if (typeof as === 'number') u.uDye.value.setHex(as); else if (typeof as === 'object') u.uDye.value.setHex(as.crop); if (skin !== undefined) u.uSkin.value.setHex(skin);
}
/** A slot's material drawn as plain clothes whenever it has no armour's colours on (no `map`). `skin`: whoever wears them's. */
export function clothe(mat: THREE.Material, part: string, skin: number) {
  if (mat.userData.clothed) return;
  mat.userData.clothed = true; void loadClothes();
  const own = mat.userData.plain = { uSkin: { value: new THREE.Color(skin) }, uAs: { value: 0 }, uDye: { value: new THREE.Color() } };
  const arm = part.endsWith('_Arm'), chan = arm ? 'g' : part.endsWith('_Leg') ? 'b' : 'r', round = part.endsWith('_Body') ? 4 : 2; // (how often the weave goes round it)
  const before = mat.onBeforeCompile.bind(mat), key = mat.customProgramCacheKey.bind(mat);
  mat.onBeforeCompile = (sh, r) => {
    before(sh, r);
    Object.assign(sh.uniforms, own); sh.uniforms.tCut = cutTex; sh.uniforms.tStuff = stuffTex;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n#ifndef USE_MAP\nattribute float stuff; attribute vec4 cloth; varying float vStuff; varying vec4 vCloth;\n#endif')
      .replace('#include <begin_vertex>', `#include <begin_vertex>\n#ifndef USE_MAP\nvStuff = stuff; vCloth = cloth;\n#endif`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n#ifndef USE_MAP\nuniform sampler2D tCut, tStuff; uniform vec3 uSkin, uDye; uniform float uAs; varying float vStuff; varying vec4 vCloth;\n#endif')
      .replace('#include <color_fragment>', `#include <color_fragment>
#ifndef USE_MAP
  {
    int of = int(vStuff + 0.5);
    if (of == ${is('none')}) discard;
    // (Round the part, its front the middle: the way it changes is taken without the jump where it meets itself.)
    vec2 at = vec2(atan(vCloth.x, vCloth.y) / 6.28318 + 0.5, clamp(vCloth.z, 0.004, 0.996)), ax = dFdx(at), ay = dFdy(at); ax.x -= round(ax.x); ay.x -= round(ay.x);
    float hang = textureGrad(tCut, at, ax, ay).${chan} - 0.5;
    vec2 many = vec2(${round}.0, ${part.endsWith('_Body') ? '2.0' : '2.0'});
    vec3 made = textureGrad(tStuff, at * many, ax * many, ay * many).rgb - 0.5;
${arm ? `    if (vCloth.z > ${(1 / 1.3).toFixed(4)}) { if (of == ${is('shirt')}) of = ${is('skin')}; } // (a hand past the wrist, whatever it's one piece with: a sleeve, or a cuff of leather)
    else if (of == ${is('skin')}) of = ${is(part.startsWith('Rogue') ? 'leather' : 'skin')};` : ''}
    ${part.endsWith('_Body') ? `if (of == ${is('linen')} && vCloth.z < 0.8) of = vCloth.z < 0.3 ? ${is(part.startsWith('Mage') ? 'shirt' : 'trousers')} : ${is('shirt')};` : ''} // (one swatch is the linen at the neck, the seat of the trousers and nicks in the cloth)
    bool sewn = of != ${is('metal')} && of != ${is('skin')}${part.endsWith('_Body') ? ` && of != ${is('leather')}` : ''}; // (all but his belt)
    float hem = uAs > 2.5 ? vCloth.z - ${CROP.toFixed(2)} : 1.0;
    if (sewn && ((uAs > 0.5 && uAs < 1.5) || (hem < 0.0 && vCloth.z > 0.3))) { of = ${is('skin')}; sewn = false; }
    vec3 dye = ${rgb(DYE.shirt)}; float weave = 0.4, folds = 1.3, worn = 0.9; bool hide = false;
    if (of == ${is('trim')}) { dye = ${rgb(DYE.trim)}; folds = 0.35; }
    else if (of == ${is('linen')}) { dye = ${rgb(DYE.linen)}; weave = 0.3; folds = 1.0; }
    else if (of == ${is('trousers')}) { dye = ${rgb(DYE.trousers)}; }
    else if (of == ${is('leather')}) { dye = ${rgb(DYE.leather)}; hide = true; folds = 0.0; }
    else if (of == ${is('boots')}) { dye = ${rgb(DYE.boots)}; hide = true; folds = 1.0; }
    else if (of == ${is('metal')}) { dye = ${rgb(DYE.metal)}; weave = 0.0; folds = 0.0; }
    else if (of == ${is('skin')}) { dye = uSkin; weave = 0.0; folds = 0.0; worn = 0.25; }
    if (sewn && uAs > 1.5) dye = of == ${is('trim')} ? uDye * 0.8 : uDye;
    if (sewn && uAs > 2.5) dye *= hem < 0.035 ? 1.5 : 1.0; // (its hem)
    ${arm ? `if (of == ${is('skin')}) { // (a closed hand, its fingers drawn on it)
      float f = vCloth.y * 2.0, near = abs(f - round(f)), on = smoothstep(1.1, 1.14, vCloth.z * 1.3) * step(abs(f), 1.6), w = fwidth(f);
      dye *= mix(vec3(1.0), vec3(0.5, 0.36, 0.32), on * (1.0 - smoothstep(0.05, 0.11 + w, near))); dye *= 1.0 + on * 0.1 * smoothstep(0.2, 0.5, near);
      dye *= mix(vec3(1.0), vec3(0.72, 0.6, 0.56), exp(-pow((vCloth.z * 1.3 - 1.1) / 0.012, 2.0)) * 0.6);
    }` : ''}
    float shade = vCloth.w;
    dye *= 1.0 + hang * folds; dye *= 1.0 + (hide ? made.g * 0.8 : made.r * weave) + made.b * worn;
    if (hide) dye *= 1.0 + 0.7 * smoothstep(0.0, 0.3, made.b + made.g * 0.3); // (rubbed pale)
    dye *= mix(vec3(1.0), vec3(0.3, 0.27, 0.3), smoothstep(0.05, 0.9, shade));
    diffuseColor.rgb *= dye;
  }
#endif`);
  };
  mat.customProgramCacheKey = () => `${key()}-clothes-${part}`;
}
