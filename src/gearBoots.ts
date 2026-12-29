// The picture of boots. WoW shows one boot from the side, its shaft and cuff filling the picture (Steve 2026-12-29: "check other slots how they do theirs
// too"); the models' are two low stubs with the leg's lining showing, so the left one is drawn alone with a shaft made here in its own colours, whatever
// the set adds (toe plates, straps, a flared top) over it. For gearShots.ts; not part of the game's build.
import * as THREE from 'three';
import { css, lum, type RGB, type Stuff, type Worn } from './gearTrousers';

/** What shows of a piece as it's worn, less the triangles `drop` turns away, set down as a plain mesh. */
export function still(w: Worn, drop: (a: THREE.Vector3, b: THREE.Vector3, c: THREE.Vector3) => boolean): THREE.Mesh | null {
  const g = w.m.geometry, n = g.getAttribute('position').count, nor = g.getAttribute('normal'), idx = g.getIndex(), sk = w.m as THREE.SkinnedMesh, at = new Float32Array(n * 3), no = new Float32Array(n * 3), v = new THREE.Vector3(), e = new THREE.Vector3(), keep: number[] = [], groups: [number, number, number][] = [];
  if (!idx) return null;
  for (let k = 0; k < n; k++) {
    sk.getVertexPosition(k, v).applyMatrix4(w.m.matrixWorld).toArray(at, k * 3);
    e.fromBufferAttribute(g.getAttribute('position') as THREE.BufferAttribute, k).addScaledVector(new THREE.Vector3().fromBufferAttribute(nor as THREE.BufferAttribute, k), 0.01);
    if (sk.isSkinnedMesh) sk.applyBoneTransform(k, e); e.applyMatrix4(w.m.matrixWorld).sub(v).normalize().toArray(no, k * 3);
  }
  for (const gr of g.groups.length ? g.groups : [{ start: 0, count: idx.count, materialIndex: 0 }]) {
    const from = keep.length; for (let i = gr.start; i < Math.min(idx.count, gr.start + gr.count); i += 3) { const c = [0, 1, 2].map(j => idx.getX(i + j)); if (c.every(w.shows) && !drop(...c.map(k => new THREE.Vector3().fromArray(at, k * 3)) as [THREE.Vector3, THREE.Vector3, THREE.Vector3])) keep.push(...c); }
    groups.push([from, keep.length - from, gr.materialIndex ?? 0]);
  }
  if (!keep.length) return null;
  const G = g.clone(); G.deleteAttribute('skinIndex'); G.deleteAttribute('skinWeight'); G.morphAttributes = {}; G.setAttribute('position', new THREE.BufferAttribute(at, 3)); G.setAttribute('normal', new THREE.BufferAttribute(no, 3)); G.setIndex(keep); G.clearGroups(); if (Array.isArray(w.m.material)) for (const q of groups) G.addGroup(...q);
  const m = new THREE.Mesh(G, w.m.material); m.frustumCulled = false; return m;
}
/** Every corner of a mesh that's drawn. */
export const corners = (m: THREE.Mesh | null) => { if (!m) return []; const p = m.geometry.getAttribute('position') as THREE.BufferAttribute, i = m.geometry.getIndex()!; return Array.from({ length: i.count }, (_, k) => new THREE.Vector3().fromBufferAttribute(p, i.getX(k))); };
const right = (...c: THREE.Vector3[]) => c.some(p => p.x <= 0);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** The shaft's paint: once round it from the back (`x`), foot to top (`y`). */
function shaftPaint(stuff: Stuff, c0: RGB, trim: RGB, rnd: () => number): THREE.Texture {
  const W = 1024, H = 512, c = Object.assign(document.createElement('canvas'), { width: W, height: H }), g = c.getContext('2d')!; g.lineCap = g.lineJoin = 'round';
  const f = g.createLinearGradient(0, 0, 0, H); f.addColorStop(0, css(c0, 0.75)); f.addColorStop(0.3, css(c0, 1.08)); f.addColorStop(1, css(c0, 0.8)); g.fillStyle = f; g.fillRect(0, 0, W, H);
  for (let k = 0; k < 420; k++) { const x = rnd() * W, y = rnd() * H; g.lineWidth = 3 + rnd() * 12; g.strokeStyle = rnd() < 0.5 ? 'rgb(255 255 255 / 0.05)' : 'rgb(0 0 0 / 0.07)'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rnd() - 0.5) * 40, y + 20 + rnd() * 60); g.stroke(); }
  const line = (pts: number[][], w: number, ink: string) => { g.lineWidth = w; g.strokeStyle = ink; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); };
  if (stuff === 'plate') { // (lames up the shin, and the shin's own plate)
    for (let k = 0; k < 4; k++) { const y = 60 + k * 125; g.save(); g.shadowColor = 'rgb(0 0 0 / 0.9)'; g.shadowBlur = 16; g.shadowOffsetY = 8; const s = g.createLinearGradient(0, y, 0, y + 116); s.addColorStop(0, css(c0, 1.5)); s.addColorStop(0.35, css(c0, 1.05)); s.addColorStop(1, css(c0, 0.55)); g.fillStyle = s; g.fillRect(-20, y, W + 40, 112); g.restore(); line([[0, y + 108], [W, y + 108]], 12, css(trim, 0.4)); line([[0, y + 106], [W, y + 106]], 7, css(trim, 1.15)); for (let x = 64; x < W; x += 128) { g.fillStyle = css(trim, 0.4); g.beginPath(); g.arc(x, y + 60, 11, 0, 7); g.fill(); g.fillStyle = css(trim, 1.4); g.beginPath(); g.arc(x - 2, y + 57, 7, 0, 7); g.fill(); } }
    const shin = () => { g.beginPath(); g.moveTo(420, -10); g.lineTo(604, -10); g.lineTo(580, 380); g.lineTo(512, 470); g.lineTo(444, 380); g.closePath(); }; const s = g.createLinearGradient(420, 0, 604, 0); s.addColorStop(0, css(c0, 1.1)); s.addColorStop(0.48, css(c0, 1.55)); s.addColorStop(0.54, css(c0, 0.85)); s.addColorStop(1, css(c0, 0.6)); g.save(); g.shadowColor = 'rgb(0 0 0 / 0.9)'; g.shadowBlur = 22; shin(); g.fillStyle = s; g.fill(); g.restore(); shin(); g.lineWidth = 16; g.strokeStyle = css(trim, 0.4); g.stroke(); g.lineWidth = 9; g.strokeStyle = css(trim, 1.15); g.stroke();
  } else {
    if (stuff === 'mail') for (let r = 0, y = 0; y < H + 20; y += 21, r++) for (let x = r % 2 * 15; x < W; x += 30) { g.lineWidth = 6; g.strokeStyle = css(c0, 0.4); g.beginPath(); g.arc(x, y, 14, 0.1, 3.04); g.stroke(); g.lineWidth = 4; g.strokeStyle = css(c0, 1.45); g.beginPath(); g.arc(x, y - 4, 13, 0.5, 2.5); g.stroke(); }
    else for (let k = 0; k < 13; k++) { const x = rnd() * W, y = 130 + k * 28, w = 160 + rnd() * 200; g.filter = 'blur(6px)'; g.lineWidth = 17; g.strokeStyle = css(c0, 0.45, 0.6); g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + w / 2, y + 30, x + w, y - 6); g.stroke(); g.filter = 'blur(3px)'; g.lineWidth = 7; g.strokeStyle = css(c0, 1.45, 0.6); g.beginPath(); g.moveTo(x, y - 16); g.quadraticCurveTo(x + w / 2, y + 14, x + w, y - 22); g.stroke(); g.filter = 'none'; }
    // (the seam down its outside, and the lacing beside it)
    const x0 = 725; line([[x0, 0], [x0, H]], 9, css(c0, 0.35)); line([[x0 - 7, 0], [x0 - 7, H]], 3, css(c0, 1.5));
    if (stuff !== 'cloth') { const lace = lum(trim) > 100 ? trim : [214, 190, 150] as RGB; for (let y = 90; y < H; y += 74) for (const d of [-1, 1]) { line([[x0 - 34, y - d * 17 + 4], [x0 + 34, y + d * 17 + 4]], 15, 'rgb(0 0 0 / 0.55)'); line([[x0 - 34, y - d * 17], [x0 + 34, y + d * 17]], 9, css(lace)); } }
    else line([[0, 470], [W, 470]], 13, css(trim, 1.05));
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 8; return t;
}
/** A round of `prof` ([how far out, how high]), in the shape of the ankle, leaning back a little as it rises. */
function lathe(prof: number[][], a: number, b: number, x0: number, z0: number, lean: number, y0: number): THREE.BufferGeometry {
  const at: number[] = [], uv: number[] = [], idx: number[] = [], n = prof.length;
  for (let k = 0; k <= 56; k++) for (let j = 0; j < n; j++) { const t = k / 56 * Math.PI * 2, [o, y] = prof[j]; at.push(x0 - (a + o) * Math.sin(t), y, z0 - (b + o) * Math.cos(t) - (y - y0) * lean); uv.push(k / 56, j / (n - 1)); if (k && j) { const q = k * n + j; idx.push(q - n - 1, q, q - 1, q - n - 1, q - n, q); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(at, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
}

/** A piece's own colour and its trim's. */
export function twoOf(inks: { set: RGB[]; leg: RGB[] }): { main: RGB; trim: RGB } {
  const far = (p: RGB, q: RGB) => Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]), all = [...inks.set, ...inks.leg].map(c => c.map(v => Math.min(255, v * 1.2 + 6)) as RGB), main = all.find(c => lum(c) > 26) ?? all[0];
  return { main, trim: all.filter(c => far(c, main) > 60).sort((p, q) => lum(q) - lum(p))[0] ?? main.map(v => v + (255 - v) * 0.4) as RGB };
}
/** A piece of the tailor's (scripts/suits): cut whole and painted all over, so it needs less made up for its picture. */
export const cut = (w: Worn) => !w.bare && [w.m.material].flat().some(m => m.name === 'gw_painted');
export const tailored = (worn: Worn[]) => worn.some(cut);
/** The left boot with its shaft. `inks` as the trousers'. */
export function boot(worn: Worn[], stuff: Stuff, inks: { set: RGB[]; leg: RGB[] }, rnd: () => number): THREE.Group {
  if (tailored(worn)) { // (the whole boot is painted: its short shaft is only drawn up to WoW's, and its stub of a foot out)
    const own = worn.filter(cut).map(w => still(w, right)).filter(m => m !== null), all = own.flatMap(corners), box = new THREE.Box3().setFromPoints(all), tall = box.max.y - box.min.y, ankle = box.min.y + tall * 0.42, made = new THREE.Group(), x0 = (box.min.x + box.max.x) / 2;
    const shaft = new THREE.Box3().setFromPoints(all.filter(p => p.y > ankle)), z0 = (shaft.min.z + shaft.max.z) / 2, back = Math.max(...all.filter(p => p.z < z0 - (shaft.max.z - shaft.min.z) * 0.2).map(p => p.y)), S = THREE.MathUtils.smoothstep; // (the back of its top: a knee plate stands up higher in front)
    const lay = (v: THREE.Vector3) => { if (v.y > back) v.y = back + (v.y - back) * 0.3; const low = 1 - S(v.y, box.min.y + tall * 0.2, ankle), out = Math.max(0, v.z - z0); return v.set(x0 + (v.x - x0) * (1 - 0.14 * low), v.y < ankle ? v.y : ankle + (v.y - ankle) * 1.6, z0 + (v.z - z0) * (v.y < ankle ? 1 : 0.94) + out * 0.75 * low); };
    for (const m of own) { const at = m.geometry.getAttribute('position') as THREE.BufferAttribute, v = new THREE.Vector3(); for (let k = 0; k < at.count; k++) { lay(v.fromBufferAttribute(at, k)); at.setXYZ(k, v.x, v.y, v.z); } for (const q of [m.material].flat()) q.side = THREE.DoubleSide; made.add(m); }
    const rim = new THREE.Box3().setFromPoints(all.filter(p => p.y > back - tall * 0.15).map(p => lay(p.clone()))), mid = rim.getCenter(new THREE.Vector3()), size = rim.getSize(new THREE.Vector3());
    const well = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshBasicMaterial({ color: 0x0b0806 })); well.scale.set(size.x * 0.42, size.z * 0.44, 1); well.rotation.x = -Math.PI / 2; well.position.set(mid.x, ankle + (back - ankle) * 1.6 - tall * 0.12, mid.z); made.add(well); return made;
  }
  const out = new THREE.Group(), parts = worn.map(w => still(w, right)).filter(m => m !== null); out.add(...parts);
  const pts = worn.filter(w => w.bare).flatMap(w => corners(still(w, right)));
  const b = new THREE.Box3().setFromPoints(pts), h = b.max.y - b.min.y, neck = new THREE.Box3().setFromPoints(pts.filter(p => p.y > b.min.y + h * 0.7)), A = (neck.max.x - neck.min.x) / 2 * 1.06, B = (neck.max.z - neck.min.z) / 2 * 1.06, x0 = (neck.min.x + neck.max.x) / 2, z0 = (neck.min.z + neck.max.z) / 2;
  const { main, trim } = twoOf(inks.set.length ? { set: inks.set, leg: [] } : { set: inks.leg.slice(0, 1), leg: [] }); // (not the leg's lining, which shows in the model's)
  const low = b.min.y + h * 0.42, top = b.max.y + A * 1.35, rise = Array.from({ length: 15 }, (_, k) => { const t = k / 14; return [mix(0.004, stuff === 'plate' ? 0.022 : 0.014, t) + (stuff === 'cloth' ? 0.005 * Math.sin(t * 17) * (1 - t) : 0), mix(low, top, t)]; });
  const paint = (m: THREE.Texture) => new THREE.MeshLambertMaterial({ map: m, side: THREE.DoubleSide }), lean = 0.1;
  out.add(new THREE.Mesh(lathe(rise, A, B, x0, z0, lean, low), paint(shaftPaint(stuff, main, trim, rnd))));
  const well = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshBasicMaterial({ color: 0x0b0806 })); well.scale.set(A + 0.012, B + 0.012, 1); well.rotation.x = -Math.PI / 2; well.position.set(x0, top - 0.02, z0 - (top - low) * lean); out.add(well);
  // (its cuff: cloth and leather folded down, a rolled edge on armour)
  const soft = stuff === 'cloth' || stuff === 'leather', deep = A * (soft ? 0.62 : 0.2), cuffC = soft ? main.map((v, j) => stuff === 'cloth' ? trim[j] : v + (255 - v) * 0.22) as RGB : trim, cuff = document.createElement('canvas'); cuff.width = 512; cuff.height = 64; const g = cuff.getContext('2d')!;
  g.fillStyle = css(cuffC); g.fillRect(0, 0, 512, 64); for (let k = 0; k < 200; k++) { g.fillStyle = rnd() < 0.5 ? 'rgb(255 255 255 / 0.09)' : 'rgb(0 0 0 / 0.11)'; g.fillRect(rnd() * 512, rnd() * 64, 2 + rnd() * 5, 8 + rnd() * 30); } if (soft) { g.setLineDash([9, 7]); g.lineWidth = 3; g.strokeStyle = css(cuffC, 0.45); g.beginPath(); g.moveTo(0, 20); g.lineTo(512, 20); g.stroke(); }
  const tex = new THREE.CanvasTexture(cuff); tex.colorSpace = THREE.SRGBColorSpace; const o = 0.018;
  out.add(new THREE.Mesh(lathe([[o, top - deep], [o + 0.018, top - deep + 0.006], [o + 0.02, top - 0.01], [o + 0.012, top + 0.004], [o - 0.006, top + 0.002], [o - 0.01, top - 0.05]], A, B, x0, z0, lean, low), paint(tex)));
  return out;
}
