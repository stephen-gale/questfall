// The picture of leg armour. The models' legs are two short stubs whose hips are part of the body, which on their own read as two floating
// posts (Steve 2026-12-29), so what's drawn is a pair of trousers, as WoW's are: hips, a waistband and two legs made here in the piece's own
// colours and stuff, with the set's own thigh and knee pieces laid over them. For gearShots.ts; not part of the game's build.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

export type Stuff = 'plate' | 'mail' | 'leather' | 'cloth';
/** How the waist is made, after the piece's own icon in WoW (which has which: scripts/leg-waists.json). */
export type Waist = 'buttons' | 'rings' | 'lames' | 'woven' | 'stud' | 'fur' | 'furtop' | 'shield' | 'engraved' | 'gem' | 'strap' | 'oval' | 'panel' | 'kilt' | 'sash';
export type RGB = [number, number, number];
const ink = (c: RGB, k = 1) => new THREE.MeshLambertMaterial({ color: css(c, k).replace(/ \/ 1\)/, ')').replace(/ /g, ',') });
/** A part of the piece as the model wears it: which corners of it show, and whether it's the leg itself or the set's armour over it. */
export interface Worn { m: THREE.Mesh; shows: (k: number) => boolean; bare: boolean }

// The trousers' own measurements: the sole of the leg at 0, its top at LEG, legs parted below FORK, the band's top at TOP.
const LEG = 0.47, FORK = 0.37, HIP = 0.54, TOP = 0.7, BAND = 0.075, R = 0.108, WIDE = 0.222, WAIST = 0.196, DEEP = 0.135;
const smooth = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** Where a leg's middle runs, from its foot (0) to its top (LEG): apart at the knee, together at the fork. */
const axis = (y: number) => mix(0.168, 0.108, Math.min(1, Math.max(0, y / LEG)));

export const css = (c: RGB, k = 1, a = 1) => { const v = c.map(x => Math.round(Math.min(255, k > 1 ? x + (255 - x) * (k - 1) : x * k))); return `rgb(${v[0]} ${v[1]} ${v[2]} / ${a})`; };
export const lum = (c: RGB) => c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11;

/** The paint of the hips and legs seen from the front, `x` from -0.3 to 0.3 and `y` from 0 to TOP. */
function painted(stuff: Stuff, waist: Waist, hips: RGB, legs: RGB, trim: RGB, rnd: () => number): THREE.Texture {
  const W = 768, H = Math.round(W * TOP / 0.6), c = Object.assign(document.createElement('canvas'), { width: W, height: H }), g = c.getContext('2d')!;
  const X = (x: number) => (x + 0.3) / 0.6 * W, Y = (y: number) => H - y / TOP * H, line = (pts: number[][], w: number, ink: string) => { g.lineWidth = w; g.strokeStyle = ink; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y))); g.stroke(); };
  const curve = (a: number[], b: number[], d: number[], w: number, ink: string) => { g.lineWidth = w; g.strokeStyle = ink; g.beginPath(); g.moveTo(X(a[0]), Y(a[1])); g.quadraticCurveTo(X(b[0]), Y(b[1]), X(d[0]), Y(d[1])); g.stroke(); };
  g.lineCap = g.lineJoin = 'round';
  const fall = g.createLinearGradient(0, Y(TOP), 0, Y(0)); fall.addColorStop(0, css(hips, 1.08)); fall.addColorStop(0.36, css(hips)); fall.addColorStop(0.5, css(legs, 0.95)); fall.addColorStop(1, css(legs, 0.7)); g.fillStyle = fall; g.fillRect(0, 0, W, H);
  // (worn and brushed: loose strokes, light and dark, down the cloth)
  for (let k = 0; k < 420; k++) { const x = rnd() * 0.6 - 0.3, y = rnd() * TOP, l = 0.02 + rnd() * 0.07; line([[x, y], [x + (rnd() - 0.5) * 0.02, y - l]], 2 + rnd() * 9, rnd() < 0.5 ? 'rgb(255 255 255 / 0.05)' : 'rgb(0 0 0 / 0.07)'); }
  if (stuff === 'mail') { // (rows of rings)
    const s = 0.0165; for (let r = 0, y = TOP; y > 0; y -= s * 0.72, r++) for (let x = -0.3 + (r % 2) * s / 2; x < 0.3; x += s) {
      g.lineWidth = 4.5; g.strokeStyle = css(hips, 0.38); g.beginPath(); g.arc(X(x), Y(y), s / 0.6 * W * 0.5, 0.1, Math.PI - 0.1); g.stroke();
      g.lineWidth = 3; g.strokeStyle = css(hips, 1.45); g.beginPath(); g.arc(X(x), Y(y) - 3.5, s / 0.6 * W * 0.46, 0.5, Math.PI - 0.7); g.stroke(); }
  }
  const dark = css(hips, 0.42, 0.75), pale = css(hips, 1.32, 0.6);
  for (const s of [-1, 1]) {
    if (stuff === 'plate') {
      // (a plate over each hip, lapped over the one below it, edged and riveted)
      for (const [top, foot, inn] of [[0.52, 0.4, 0.075], [0.66, 0.5, 0.06]]) {
        const edge = () => { g.beginPath(); g.moveTo(X(s * inn), Y(top)); g.lineTo(X(s * 0.3), Y(top)); g.lineTo(X(s * 0.3), Y(foot + 0.045)); g.quadraticCurveTo(X(s * 0.15), Y(foot - 0.02), X(s * (inn + 0.012)), Y(foot + 0.05)); g.closePath(); };
        g.save(); g.shadowColor = 'rgb(0 0 0 / 0.85)'; g.shadowBlur = 20; g.shadowOffsetY = 9; const sheen = g.createLinearGradient(X(0.03 * s), 0, X(0.25 * s), 0); sheen.addColorStop(0, css(hips, 0.62)); sheen.addColorStop(0.36, css(hips, 1.05)); sheen.addColorStop(0.5, css(hips, 1.5)); sheen.addColorStop(0.62, css(hips, 1.05)); sheen.addColorStop(1, css(hips, 0.6)); g.fillStyle = sheen; edge(); g.fill(); g.restore();
        g.save(); edge(); g.clip(); for (let k = 0; k < 26; k++) { const x = s * (0.05 + rnd() * 0.22), y = foot + rnd() * 0.16; line([[x, y], [x + (rnd() - 0.5) * 0.05, y - 0.01 - rnd() * 0.02]], 1.5 + rnd() * 2, rnd() < 0.5 ? 'rgb(255 255 255 / 0.22)' : 'rgb(0 0 0 / 0.25)'); } g.restore();
        edge(); g.lineWidth = 17; g.strokeStyle = css(trim, 0.35); g.stroke(); g.lineWidth = 11; g.strokeStyle = css(trim); g.stroke(); g.lineWidth = 3; g.strokeStyle = css(trim, 1.6); g.stroke();
      }
    } else {
      // (the side seam, a pocket's welt, and the folds that gather at the fork)
      const seam = s * 0.185; line([[seam, TOP], [seam * 1.03, 0.4], [seam * 1.1, 0]], 5, dark); line([[seam - 0.006 * s, TOP], [seam * 1.03 - 0.006 * s, 0.4], [seam * 1.1 - 0.006 * s, 0]], 2.5, pale);
      if (stuff !== 'mail') {
        curve([s * 0.085, TOP - BAND], [s * 0.115, 0.565], [seam, 0.545], 7, dark); curve([s * 0.085, TOP - BAND - 0.008], [s * 0.115, 0.557], [seam, 0.537], 2.5, pale);
        if (stuff === 'leather') { g.setLineDash([9, 9]); curve([s * 0.098, TOP - BAND], [s * 0.125, 0.578], [seam, 0.558], 3, css(trim, 1.25)); line([[seam - 0.014 * s, TOP], [seam * 1.03 - 0.014 * s, 0.4], [seam * 1.1 - 0.014 * s, 0]], 3, css(trim, 1.2, 0.9)); g.setLineDash([]); }
      }
      if (stuff !== 'mail') for (const [x0, y0, x1, y1, w] of [[0.012, 0.44, 0.13, 0.5, 24], [0.014, 0.405, 0.16, 0.42, 30], [0.03, 0.36, 0.14, 0.33, 24], [0.24, 0.27, 0.12, 0.23, 26], [0.07, 0.2, 0.2, 0.16, 26], [0.25, 0.13, 0.13, 0.1, 24]]) {
        g.filter = 'blur(7px)'; curve([s * x0, y0], [s * (x0 + x1) / 2, y0 + 0.004], [s * x1, y1], w, css(hips, 0.42, 0.6)); g.filter = 'blur(4px)'; curve([s * x0, y0 + 0.02], [s * (x0 + x1) / 2, y0 + 0.024], [s * x1, y1 + 0.02], w * 0.45, css(hips, 1.4, 0.55)); g.filter = 'none';
      }
    }
  }
  if (stuff === 'plate') { // (the plate between them, to a point)
    const mid = () => { g.beginPath(); g.moveTo(X(-0.075), Y(TOP)); g.lineTo(X(0.075), Y(TOP)); g.lineTo(X(0.058), Y(0.5)); g.lineTo(X(0), Y(0.385)); g.lineTo(X(-0.058), Y(0.5)); g.closePath(); };
    g.save(); g.shadowColor = 'rgb(0 0 0 / 0.9)'; g.shadowBlur = 22; g.shadowOffsetY = 6; const sheen = g.createLinearGradient(X(-0.075), 0, X(0.075), 0); sheen.addColorStop(0, css(hips, 1.12)); sheen.addColorStop(0.47, css(hips, 1.35)); sheen.addColorStop(0.53, css(hips, 0.8)); sheen.addColorStop(1, css(hips, 0.6)); g.fillStyle = sheen; mid(); g.fill(); g.restore();
    mid(); g.lineWidth = 17; g.strokeStyle = css(trim, 0.35); g.stroke(); g.lineWidth = 11; g.strokeStyle = css(trim); g.stroke(); g.lineWidth = 3; g.strokeStyle = css(trim, 1.6); g.stroke();
  } else { line([[0, TOP], [0, 0.38]], 6, dark); if (stuff !== 'mail') { curve([0.036, TOP], [0.04, 0.49], [0.002, 0.455], 4, dark); curve([0.03, TOP], [0.034, 0.495], [0.002, 0.463], 2, pale); } }
  for (const s of [-1, 1]) {
    if (waist === 'fur') { g.fillStyle = css(hips, 0.4); g.beginPath(); g.moveTo(X(s * 0.3), Y(TOP)); for (let k = 0; k <= 16; k++) g.lineTo(X(s * (k % 2 ? 0.132 : 0.168)), Y(TOP * (1 - k / 16))); g.lineTo(X(s * 0.3), Y(0)); g.fill(); g.lineWidth = 5; g.strokeStyle = css(hips, 1.4); g.stroke(); }
    if (waist === 'panel') { // (a robe's skirts, parted down the middle, edged twice)
      const flap = (o: number) => { g.beginPath(); g.moveTo(X(s * (0.022 + o)), Y(TOP)); g.bezierCurveTo(X(s * (0.03 + o)), Y(0.5), X(s * (0.035 + o)), Y(0.4), X(s * (0.115 + o)), Y(0)); };
      flap(0); g.lineTo(X(s * 0.3), Y(0)); g.lineTo(X(s * 0.3), Y(TOP)); g.closePath(); g.save(); g.shadowColor = 'rgb(0 0 0 / 0.9)'; g.shadowBlur = 24; g.globalAlpha = 0.45; g.fillStyle = css(hips); g.fill(); g.restore();
      for (const o of [0.006, 0.05]) { flap(o); g.lineWidth = o < 0.01 ? 20 : 11; g.strokeStyle = css(trim, 0.4); g.stroke(); flap(o); g.lineWidth = o < 0.01 ? 13 : 6; g.strokeStyle = css(trim, 1.1); g.stroke(); }
    }
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
/** The waistband's paint, once round it (its front at both ends, 1024 px to the whole). */
function bandPaint(waist: Waist, c0: RGB, trim: RGB, rnd: () => number): THREE.Texture {
  const c = Object.assign(document.createElement('canvas'), { width: 1024, height: 96 }), g = c.getContext('2d')!; const f = g.createLinearGradient(0, 0, 0, 96);
  f.addColorStop(0, css(c0, 1.3)); f.addColorStop(0.3, css(c0)); f.addColorStop(1, css(c0, 0.55)); g.fillStyle = f; g.fillRect(0, 0, 1024, 96);
  for (let k = 0; k < 160; k++) { g.fillStyle = rnd() < 0.5 ? 'rgb(255 255 255 / 0.07)' : 'rgb(0 0 0 / 0.1)'; g.fillRect(rnd() * 1024, rnd() * 96, 10 + rnd() * 60, 2 + rnd() * 5); }
  const rim = (ink: RGB, w = 12) => { for (const y of [2, 94 - w]) { g.fillStyle = css(ink, 0.35); g.fillRect(0, y - 2, 1024, w + 6); g.fillStyle = css(ink, 1.1); g.fillRect(0, y, 1024, w); g.fillStyle = css(ink, 1.5); g.fillRect(0, y + 1, 1024, 3); } };
  g.lineCap = g.lineJoin = 'round';
  if (waist === 'woven') { rim(trim, 15); for (const [o, ink] of [[3, css(c0, 0.35)], [0, css(trim, 1.15)]] as const) { g.lineWidth = 6; g.strokeStyle = ink; g.beginPath(); for (let x = 0; x <= 1024; x += 16) g.lineTo(x, (x / 16) % 2 ? 34 + o : 60 + o); g.stroke(); } }
  else if (waist === 'engraved' || waist === 'gem') { rim(trim, 12); for (const [o, ink] of [[3, css(c0, 0.3)], [0, css(trim, 1.2)]] as const) { g.lineWidth = 5; g.strokeStyle = ink; for (let x = 0; x < 1024; x += 51.2) { g.beginPath(); g.arc(x + 14, 44 + o, 13, 0.4, 5.4); g.stroke(); g.beginPath(); g.moveTo(x + 24, 38 + o); g.quadraticCurveTo(x + 36, 78 + o, x + 50, 48 + o); g.stroke(); } } }
  else if (waist === 'stud' || waist === 'shield' || waist === 'lames') rim(trim);
  else if (waist === 'sash') for (let k = 0; k < 34; k++) { const x = k * 32 - 20; g.lineWidth = 9; g.strokeStyle = css(c0, 0.5, 0.7); g.beginPath(); g.moveTo(x, 100); g.quadraticCurveTo(x + 50, 60, x + 90, -4); g.stroke(); g.lineWidth = 4; g.strokeStyle = css(c0, 1.5, 0.7); g.beginPath(); g.moveTo(x + 9, 100); g.quadraticCurveTo(x + 59, 60, x + 99, -4); g.stroke(); }
  else { g.setLineDash([12, 9]); g.lineWidth = 4; g.strokeStyle = css(c0, 1.5); for (const y of [15, 80]) { g.beginPath(); g.moveTo(0, y); g.lineTo(1024, y); g.stroke(); } }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 8; return t;
}

/** A kilt's front, edged, with bars across it. */
function kilted(c0: RGB, trim: RGB, rnd: () => number): THREE.Texture {
  const c = Object.assign(document.createElement('canvas'), { width: 256, height: 512 }), g = c.getContext('2d')!; const f = g.createLinearGradient(0, 0, 256, 0); f.addColorStop(0, css(c0, 0.7)); f.addColorStop(0.45, css(c0, 1.15)); f.addColorStop(1, css(c0, 0.6)); g.fillStyle = f; g.fillRect(0, 0, 256, 512);
  for (let k = 0; k < 120; k++) { g.fillStyle = rnd() < 0.5 ? 'rgb(255 255 255 / 0.06)' : 'rgb(0 0 0 / 0.1)'; g.fillRect(rnd() * 256, rnd() * 512, 3 + rnd() * 6, 20 + rnd() * 60); }
  for (const [w, ink] of [[34, css(trim, 0.35)], [22, css(trim)], [5, css(trim, 1.5)]] as const) { g.strokeStyle = ink; g.lineWidth = w; g.strokeRect(12, -40, 232, 536); g.lineWidth = w * 0.6; for (let y = 90; y < 460; y += 76) { g.beginPath(); g.moveTo(62, y); g.quadraticCurveTo(128, y + 34, 194, y); g.stroke(); } }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
/** One side's cloth, waist to foot: half of the hips above, a whole leg below. */
function half(s: number, stuff: Stuff, full: number, cuff: number): THREE.BufferGeometry {
  const rows = 64, cols = 48, at: number[] = [], uv: number[] = [], idx: number[] = [], soft = stuff === 'cloth' ? 1 : stuff === 'leather' ? 0.6 : 0;
  for (let r = 0; r <= rows; r++) {
    const y = r / rows * (TOP - 0.01), up = full > 1 ? smooth(FORK - 0.01, HIP, y) : smooth(FORK + 0.045, HIP + 0.01, y), out = y > HIP ? mix(WIDE, WAIST, smooth(HIP, TOP, y)) : WIDE, cx = axis(y), rad = R * (full > 1 ? mix(0.93, full, smooth(LEG * (cuff - 0.09), LEG * (cuff - 0.02), y)) : full) * mix(0.9, 1, y / LEG);
    for (let k = 0; k <= cols; k++) {
      const a = k / cols, outer = a < 0.75, t = outer ? a / 0.75 : (a - 0.75) / 0.25;
      const phi = outer ? mix(-Math.PI / 4, Math.PI * 1.25, t) : mix(Math.PI * 1.25, Math.PI * 1.75, t); // (round the leg from the front of its inside)
      const fold = soft * 0.0045 * (Math.sin(y * 85 + Math.cos(phi) * 2.2 + s) * smooth(0.5, 0.1, y) + Math.sin(phi * 7 + y * 12) * 0.6);
      const lx = cx + (rad + fold) * Math.sin(phi), lz = (rad + fold) * Math.cos(phi), hx = outer ? out * Math.sin(Math.PI * t) : 0, hz = outer ? DEEP * Math.cos(Math.PI * t) : mix(-DEEP, DEEP, t);
      const x = s * mix(lx, hx, up), z = mix(lz, hz, up); at.push(x, y, z); uv.push((x + 0.3) / 0.6, y / TOP);
      if (r && k && (k <= cols * 0.75 || y < HIP)) { const n = cols + 1, q = r * n + k, f = [q - n - 1, q - n, q, q - n - 1, q, q - 1]; idx.push(...(s > 0 ? f : [f[0], f[2], f[1], f[3], f[5], f[4]])); }
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(at, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
/** The waistband: a flat hoop with a thickness, open at the top. */
function hoop(): THREE.BufferGeometry {
  const prof = [[0.004, -BAND], [0.014, -BAND + 0.006], [0.014, -0.006], [0.008, 0], [-0.012, 0], [-0.016, -0.006], [-0.016, -BAND * 1.6]], V = [0, 0.06, 0.94, 1, 1, 1, 1], at: number[] = [], uv: number[] = [], idx: number[] = [], n = prof.length;
  for (let k = 0; k <= 72; k++) for (let j = 0; j < n; j++) { const a = k / 72 * Math.PI * 2, [o, y] = prof[j]; at.push((WAIST + 0.006 + o) * Math.sin(a), TOP + y, (DEEP + o) * Math.cos(a)); uv.push(k / 72, V[j]); if (k && j) { const q = k * n + j; idx.push(q - n - 1, q - 1, q, q - n - 1, q, q - n); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(at, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
}

/** The set's own pieces as they're worn, moved on to the trousers' legs. `box`: the model's leg, by side: its foot, its top, its middle low and high, how thick it is. */
/** One of the tailor's (scripts/suits). */
const sewn = (w: Worn) => !w.bare && [w.m.material].flat().some(m => m.name === 'gw_painted');
function moved(w: Worn, legs: Leg[], cuff: number, ease: number): THREE.Mesh {
  const g = w.m.geometry, pos = g.getAttribute('position'), nor = g.getAttribute('normal'), idx = g.getIndex(), n = pos.count, out = new Float32Array(n * 3), nout = new Float32Array(n * 3), v = new THREE.Vector3(), e = new THREE.Vector3(), sk = w.m as THREE.SkinnedMesh, P: THREE.Vector3[] = [];
  const root = Array.from({ length: n }, (_, i) => i), find = (i: number): number => { while (root[i] !== i) i = root[i] = root[root[i]]; return i; }, seen = new Map<string, number>();
  for (let k = 0; k < n; k++) { const key = [pos.getX(k), pos.getY(k), pos.getZ(k)].map(q => q.toFixed(4)).join(); if (seen.has(key)) root[find(k)] = find(seen.get(key)!); else seen.set(key, k); P.push(sk.getVertexPosition(k, new THREE.Vector3()).applyMatrix4(w.m.matrixWorld)); }
  if (idx) for (let i = 0; i < idx.count; i += 3) { root[find(idx.getX(i))] = find(idx.getX(i + 1)); root[find(idx.getX(i + 2))] = find(idx.getX(i + 1)); }
  const span = new Map<number, [number, number]>(); for (let k = 0; k < n; k++) { const r = find(k), s = span.get(r) ?? [9, -9]; span.set(r, [Math.min(s[0], P[k].x), Math.max(s[1], P[k].x)]); }
  const put = (p: THREE.Vector3, [lo, hi]: [number, number]) => {
    const L = legs[(lo + hi) / 2 > 0 ? 0 : 1], y = (p.y - L.foot) / (L.top - L.foot) * LEG;
    if (lo < -0.05 && hi > 0.05) { const mid = (legs[0].hi.x + legs[1].hi.x) / 2, k = sewn(w) ? WAIST * 1.16 / ((hi - lo) / 2) : WAIST / 0.21 * 1.05, top = mix(TOP + 0.012, 0, 0); return p.set((p.x - mid) * k, top - (skirt - p.y) * 1.2, (p.z - (legs[0].hi.y + legs[1].hi.y) / 2) * k * 0.95); } // (one hung round the waist)
    const t = (p.y - L.foot) / (L.top - L.foot), k = R / L.thick, cx = mix(L.lo.x, L.hi.x, (t - 0.12) / 0.55), cz = mix(L.lo.y, L.hi.y, (t - 0.12) / 0.55), s = L === legs[0] ? 1 : -1;
    return p.set(s * axis(y) + (p.x - cx) * k, y, (p.z - cz) * k + ease);
  };
  let skirt = -9; for (let k = 0; k < n; k++) { const s = span.get(find(k))!; if (s[0] < -0.05 && s[1] > 0.05) skirt = Math.max(skirt, P[k].y); }
  for (let k = 0; k < n; k++) {
    const s = span.get(find(k))!; v.fromBufferAttribute(pos, k); e.fromBufferAttribute(nor, k).multiplyScalar(0.01).add(v);
    if (sk.isSkinnedMesh) sk.applyBoneTransform(k, e); e.applyMatrix4(w.m.matrixWorld);
    const a = put(P[k].clone(), s), b = put(e.clone(), s).sub(a).normalize(); a.toArray(out, k * 3); b.toArray(nout, k * 3);
  }
  const G = g.clone(); G.deleteAttribute('skinIndex'); G.deleteAttribute('skinWeight'); G.morphAttributes = {}; G.setAttribute('position', new THREE.BufferAttribute(out, 3)); G.setAttribute('normal', new THREE.BufferAttribute(nout, 3));
  // (a plain set's bare tube is cut away above the knee)
  if (idx && cuff) { const keep: number[] = [], groups: { start: number; count: number; materialIndex: number }[] = []; for (const gr of g.groups.length ? g.groups : [{ start: 0, count: idx.count, materialIndex: 0 }]) { const from = keep.length; for (let i = gr.start; i < gr.start + gr.count; i += 3) { const c = [0, 1, 2].map(j => idx.getX(i + j)), s = span.get(find(c[0]))!; if ((s[0] < -0.05 && s[1] > 0.05) || c.every(k => out[k * 3 + 1] < LEG * cuff)) keep.push(...c); } groups.push({ start: from, count: keep.length - from, materialIndex: gr.materialIndex ?? 0 }); } G.setIndex(keep); G.clearGroups(); if (Array.isArray(w.m.material)) for (const q of groups) G.addGroup(q.start, q.count, q.materialIndex); }
  const m = new THREE.Mesh(G, w.m.material); m.frustumCulled = false; return m;
}
interface Leg { foot: number; top: number; lo: THREE.Vector2; hi: THREE.Vector2; thick: number }
function measure(worn: Worn[], s: number): Leg {
  const pts: THREE.Vector3[] = []; for (const w of worn) if (w.bare) for (let k = 0; k < w.m.geometry.getAttribute('position').count; k++) { if (!w.shows(k)) continue; const p = (w.m as THREE.SkinnedMesh).getVertexPosition(k, new THREE.Vector3()).applyMatrix4(w.m.matrixWorld); if (p.x * s > 0) pts.push(p); }
  const b = new THREE.Box3().setFromPoints(pts), h = b.max.y - b.min.y, slice = (a: number, c: number) => new THREE.Box3().setFromPoints(pts.filter(p => p.y >= b.min.y + h * a && p.y <= b.min.y + h * c)), of = (x: THREE.Box3) => new THREE.Vector2((x.min.x + x.max.x) / 2, (x.min.z + x.max.z) / 2), hi = slice(0.45, 0.85), lo = slice(0, 0.25);
  return { foot: b.min.y, top: b.max.y, lo: of(lo), hi: of(hi), thick: (hi.max.x - hi.min.x) / 2 };
}

/** The trousers, standing on their own. `inks`: the piece's own colours, commonest first (`set`: of the armour over the leg, `leg`: of the leg itself). */
export function trousers(worn: Worn[], stuff: Stuff, waist: Waist, inks: { set: RGB[]; leg: RGB[] }, rnd: () => number): THREE.Group {
  const out = new THREE.Group(), lit = (c?: RGB) => c?.map(v => Math.min(255, v * 1.2 + 6)) as RGB | undefined, legC = (lit(inks.leg[0]) ?? lit(inks.set[0]))!, hips = lit(inks.set[0]) ?? legC, far = (a: RGB, b: RGB) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
  const trim = [...inks.set.slice(1), ...inks.leg].filter(c => far(c, hips) > 60).sort((a, b) => lum(b) - lum(a))[0] ?? (lum(hips) > 120 ? hips.map(v => v * 0.5) : hips.map(v => v + (255 - v) * 0.45)) as RGB;
  // (a set whose thighs are one plain colour, or rings, shows only its cuffs and knees: the folds and rings painted here are better than its bare tube)
  const whole = worn.some(sewn), plain = !whole && (stuff === 'cloth' || stuff === 'mail' || (stuff === 'leather' && inks.set.length < 2)); // (the tailor's are painted all over: scripts/suits)
  const cuff = stuff === 'mail' ? 0.31 : 0.5; // (how far up the leg those are kept: mail's stand open above that)
  const skin = new THREE.MeshLambertMaterial({ map: painted(stuff, waist, hips, stuff === 'plate' ? legC : hips, trim, rnd), side: THREE.DoubleSide });
  for (const s of [1, -1]) { const h = new THREE.Mesh(half(s, stuff, plain ? 1.09 : 0.93, cuff), skin); if (whole) h.scale.set(0.93, 1, 0.9); out.add(h); }
  const belt: RGB = [128, 76, 40], bright = (lum(trim) > 90 ? trim : trim.map(v => v + (255 - v) * 0.4)) as RGB, metal: RGB = stuff === 'plate' || stuff === 'mail' ? bright : [214, 170, 84]; // (a buckle's brass, where the set has no metal of its own)
  const bandC = (waist === 'rings' || waist === 'strap' ? belt : waist === 'engraved' || waist === 'gem' ? bright.map(v => v * 0.55) : waist === 'sash' ? bright.map(v => v * 0.9) : waist === 'stud' || waist === 'shield' ? hips.map(v => v * 0.5) : waist === 'fur' || waist === 'furtop' ? [206, 200, 190] : hips.map(v => v * 0.78)) as RGB;
  const legs = [measure(worn, 1), measure(worn, -1)], over = worn.filter(w => !w.bare).map(w => moved(w, legs, plain ? cuff : 0, stuff === 'leather' && !plain ? 0.016 : 0)); if (over.length) out.add(...over);
  const own = over.some(m => { m.geometry.computeBoundingBox(); return m.geometry.boundingBox!.max.y > TOP; }); // (a set with a skirt of its own round the waist needs no band)
  const well = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshBasicMaterial({ color: 0x0b0806 })); well.scale.set(WAIST, DEEP, 1); well.rotation.x = -Math.PI / 2; well.position.y = TOP - BAND * 0.7; out.add(well); // (the dark inside)
  if (own) return out;
  out.add(new THREE.Mesh(hoop(), new THREE.MeshLambertMaterial({ map: bandPaint(waist, bandC, waist === 'stud' || waist === 'shield' ? bright.map(v => v * 0.5 + 105) as RGB : bright, rnd), side: THREE.DoubleSide })));
  const z = DEEP + 0.014, mid = TOP - BAND / 2, add = (g: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, zz = z, rot = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, zz); o.rotation.z = rot; out.add(o); return o; };
  /** Set round the band at `a` from its front, facing out. */
  const round = (g: THREE.BufferGeometry, m: THREE.Material, a: number, y = mid, off = 0.02) => { const o = add(g, m, (WAIST + off) * Math.sin(a), y, (DEEP + off) * Math.cos(a)); o.rotation.y = Math.atan2(Math.sin(a) / WAIST, Math.cos(a) / DEEP); return o; };
  /** A flat plate cut to an outline, with an edge: `pts` from its middle. */
  const plate = (pts: number[][], face: THREE.Material, edge: THREE.Material, x: number, y: number, zz: number, rim = 0.8) => [[1, 0.012, edge, 0], [rim, 0.016, face, 0.003]].forEach(([k, d, m, o]) => { const sh = new THREE.Shape(pts.map(p => new THREE.Vector2(p[0] * (k as number), p[1] * (k as number)))); add(new THREE.ExtrudeGeometry(sh, { depth: d as number, bevelSize: 0.003, bevelThickness: 0.003, bevelSegments: 2 }), m as THREE.Material, x, y, zz + (o as number)); });
  const cord = ink(bright, 1.05), tube = (pts: number[][], r = 0.0062, m = cord) => out.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p as [number, number, number]))), 24, r, 8), m)), ball = new THREE.SphereGeometry(0.0145, 16, 12), stud = (a: number) => { round(ball, ink(metal, 1.1), a).scale.z = 0.7; };
  const gem = () => { const c = [...inks.set, ...inks.leg].map(c => lit(c)!).sort((a, b) => (Math.max(...b) - Math.min(...b)) - (Math.max(...a) - Math.min(...a)))[0]; return Math.max(...c) - Math.min(...c) > 70 ? c : [70, 150, 220] as RGB; };
  switch (waist) {
    case 'buttons': for (const y of [mid, 0.585, 0.535]) { const b = add(ball, ink(metal), 0.012, y, y === mid ? z : DEEP * 0.985); b.scale.z = 0.6; } for (const s of [-1, 1]) round(new RoundedBoxGeometry(0.02, BAND * 1.18, 0.012, 3, 0.004), ink(hips, 0.6), 0.75 * s); break;
    case 'rings': for (let k = -3; k <= 3; k++) { round(new THREE.TorusGeometry(0.025, 0.0075, 10, 24), ink(metal), k * 0.5, mid, 0.022); if (k < 3) stud(k * 0.5 + 0.25); } break;
    case 'lames': case 'strap': { const k = waist === 'strap' ? 1.35 : 1; add(new RoundedBoxGeometry(0.096 * k, 0.092 * k, 0.022, 3, 0.01), ink(metal), 0, mid, z + 0.004); add(new RoundedBoxGeometry(0.064 * k, 0.058 * k, 0.022, 3, 0.008), ink(waist === 'strap' ? belt : hips, 0.5), 0, mid, z + 0.009); add(new RoundedBoxGeometry(waist === 'strap' ? 0.075 : 0.014, waist === 'strap' ? 0.016 : 0.07, 0.02, 3, 0.006), ink(metal, 1.25), waist === 'strap' ? -0.02 : 0, mid, z + 0.016);
      if (waist === 'strap') for (const a of [0.55, 0.75, 0.95, -0.6, -0.85]) stud(a); break; }
    case 'woven': break;
    case 'stud': case 'shield': for (const a of [0.45, 0.72, 0.99, 1.26]) { stud(a); stud(-a); }
      if (waist === 'stud') { const loop = add(new THREE.TorusGeometry(0.034, 0.009, 10, 30), ink(bright.map(v => v * 0.5 + 105) as RGB), 0, mid - 0.055, z + 0.006); loop.scale.y = 1.9; add(ball, ink(metal, 1.1), 0, mid, z + 0.012); }
      else { plate([[-0.066, 0.05], [0.066, 0.05], [0.066, -0.05], [0.04, -0.1], [0, -0.135], [-0.04, -0.1], [-0.066, -0.05]], ink(hips, 0.45), ink(bright.map(v => v * 0.5 + 115) as RGB), 0, mid, z); for (const y of [0.012, -0.04]) add(ball, ink(metal, 1.1), 0, mid + y, z + 0.024); } break;
    case 'fur': case 'furtop': { const cone = new THREE.ConeGeometry(0.0125, 0.052, 6), low = waist === 'furtop' ? 5 : 2; for (let r = 0; r < low; r++) for (let k = 0; k < 64; k++) { const a = (k + rnd()) / 64 * Math.PI * 2; if (waist === 'fur' && Math.abs(a > Math.PI ? a - Math.PI * 2 : a) < 0.13) continue; const o = round(cone, ink(bandC, 0.62 + rnd() * 0.6), a, TOP + 0.004 - r * 0.027, 0.018); o.rotateX(r || waist === 'furtop' ? Math.PI - 0.35 : 0.55); o.rotateZ((rnd() - 0.5) * 0.7); }
      if (waist === 'fur') { const slit = ink([22, 16, 14], 1), lace = ink([70, 62, 60]); plate([[-0.026, 0.02], [0.026, 0.02], [0, -0.15]], slit, ink(bandC), 0, TOP - 0.02, DEEP - 0.002, 0.7); for (const y of [0.63, 0.59]) for (const s of [-1, 1]) tube([[-0.042 * s, y + 0.017, z + 0.006], [0, y, z + 0.018], [0.042 * s, y - 0.017, z + 0.006]], 0.0055, lace); for (const s of [-1, 1]) tube([[0, 0.59, z + 0.014], [s * 0.03, 0.57, z + 0.01], [s * 0.024, 0.52, z + 0.004]], 0.005, lace); } break; }
    case 'engraved': plate([[-0.085, 0.038], [0.085, 0.038], [0.045, -0.035], [0, -0.095], [-0.045, -0.035]], ink(hips, 0.8), ink(bright), 0, mid, z, 0.78); add(ball, ink(bright, 1.2), 0, mid - 0.012, z + 0.022); break;
    case 'gem': plate([[-0.1, 0.02], [-0.045, 0.052], [0.045, 0.052], [0.1, 0.02], [0.055, -0.05], [0, -0.1], [-0.055, -0.05]], ink(hips, 0.6), ink(bright), 0, mid, z, 0.8); { const g = add(new THREE.SphereGeometry(0.031, 20, 16), ink(gem(), 1.15), 0, mid - 0.004, z + 0.018); g.scale.set(0.9, 1.15, 0.6); const r = add(new THREE.TorusGeometry(0.033, 0.007, 10, 28), ink(bright, 1.2), 0, mid - 0.004, z + 0.02); r.scale.y = 1.15; } break;
    case 'oval': { const o = add(new THREE.SphereGeometry(0.05, 24, 16), ink(metal), 0, mid, z); o.scale.set(1.3, 0.85, 0.3); const i = add(new THREE.SphereGeometry(0.036, 24, 16), ink(metal, 0.5), 0, mid, z + 0.006); i.scale.set(1.3, 0.75, 0.34); const m = add(ball, ink(metal, 1.2), 0, mid, z + 0.018); m.scale.x = 1.6; break; }
    case 'panel': plate([[-0.05, 0.035], [0.05, 0.035], [0.034, -0.03], [0, -0.075], [-0.034, -0.03]], ink(gem()), ink(bright), 0, mid, z, 0.72); break;
    case 'kilt': { const g = new THREE.PlaneGeometry(1, 1, 12, 24), p = g.getAttribute('position'), uv = g.getAttribute('uv'); for (let k = 0; k < p.count; k++) { const u = uv.getX(k) * 2 - 1, v = uv.getY(k), w = mix(0.17, 0.125, v); p.setXYZ(k, u * w, mix(0.02, TOP - BAND * 0.6, v), z + 0.012 + 0.03 * (1 - u * u) * (1 - v * 0.4)); } g.computeVertexNormals(); add(g, new THREE.MeshLambertMaterial({ map: kilted(hips, bright, rnd), side: THREE.DoubleSide }), 0, 0, 0); break; }
    case 'sash': { const k = add(new THREE.SphereGeometry(0.04, 20, 14), ink(bright, 0.95), 0, mid, z); k.scale.set(1.1, 1, 0.5); for (const s of [-0.3, 0.75]) tube([[0, mid - 0.02, z + 0.004], [s * 0.04, mid - 0.09, z + 0.012], [s * 0.05, mid - 0.17, z + 0.002]], 0.014, ink(bright, 0.85)); break; }
  }
  return out;
}
