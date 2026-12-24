// A dungeon's built halls (Steve, 2026-12-23, his pick 6 from the Immortal clips: "moonlight through windows, misty
// drops"). What was flat black past their walls is a drop: the halls stand on sheer stone going down into drifting mist,
// each style's in its own colour. By the north walls, and here and there out in the wide rooms, the moon comes in at a
// window or a hole in the roof and lies across the floor with a branch's shadow in it.
//
// It costs less than what it replaces: the black was the zone's lit ground, drawn for every pixel of it.
import * as THREE from 'three';
import { MAPS, type HallStyle, type ZoneId } from '../engine/maps';
import { CELL, type Cave, type ZoneKind } from '../engine/world';
import { U, effects } from './gfx';
import { HAZE, HAZE_GLSL, type Lamp } from './light';

/** Each style's mist (its dark, its light), its stone below the floor, and the light that comes in (none: deep underground). */
const HALL: Record<HallStyle, { deep: number; mist: number; stone: number; moon?: number; roof?: boolean }> = {
  keep: { deep: 0x070b16, mist: 0x44587c, stone: 0x596070, moon: 0x7fa4ff }, gaol: { deep: 0x090a0e, mist: 0x3c4450, stone: 0x5c5a56, moon: 0x86a0d8 },
  tinker: { deep: 0x06100a, mist: 0x3a6a3c, stone: 0x4c5a50 }, scarlet: { deep: 0x0a0812, mist: 0x4e4a6c, stone: 0x6a5450, moon: 0x8fa8ff },
  temple: { deep: 0x060e08, mist: 0x34583c, stone: 0x55583e, moon: 0x84d8b0, roof: true }, blackrock: { deep: 0x120402, mist: 0x8c2c0a, stone: 0x3e3434 },
  titan: { deep: 0x0c0804, mist: 0x6a5430, stone: 0x6e6248 }, elven: { deep: 0x080a14, mist: 0x4c4a78, stone: 0x6a6a72, moon: 0x9aa0ff, roof: true },
  scourge: { deep: 0x070c0c, mist: 0x34584e, stone: 0x445048, moon: 0x86c8d8 }, sunk: { deep: 0x040c12, mist: 0x245a6a, stone: 0x40565e, moon: 0x70d0e8, roof: true },
};
/** Where a dungeon's own light isn't its style's (Steve, 2026-12-24: each to match its WoW self; the census: docs/dungeon-rooms.md):
 *  no moon in a cellar without a window, and a warm dark where it's lit by torches. */
const OWN: Partial<Record<ZoneKind, Partial<(typeof HALL)[HallStyle]>>> = {
  blackfathom: { deep: 0x04080e, mist: 0x2c4a68, stone: 0x3e4c5a, moon: 0 },
  shadowfang: { mist: 0x3c4458, moon: 0 },
  stockade: { deep: 0x0c0804, mist: 0x4a3420, stone: 0x6e5a44, moon: 0 },
  gnomeregan: { deep: 0x041012, mist: 0x2c6468, stone: 0x5e4a3a },
  scarletlibrary: { deep: 0x0c0806, mist: 0x4a3a2c, stone: 0x7a6a56, moon: 0 }, scarletarmoury: { deep: 0x0c0806, mist: 0x4a3424, stone: 0x7a6a56, moon: 0 },
  scarletcathedral: { deep: 0x0c0806, mist: 0x4e4030, stone: 0x86745e, moon: 0xffc890 },
  sunkentemple: { deep: 0x060c0a, mist: 0x2c4c44, stone: 0x5a6660, moon: 0 },
  blackrockdepths: { deep: 0x120602, stone: 0x5a4a3a }, lowerblackrock: { deep: 0x100603, mist: 0x5a2c14, stone: 0x544438 }, upperblackrock: { deep: 0x100603, mist: 0x5a2c14, stone: 0x50443c },
  diremauleast: { deep: 0x0c1210, mist: 0x5a7060, stone: 0x8a9086, moon: 0x5c5a4c }, diremaulwest: { deep: 0x0c0e14, mist: 0x585a78, stone: 0x8a9086, moon: 0x4a4c70 }, diremaulnorth: { deep: 0x0c1210, mist: 0x5a6860, stone: 0x8a9086, moon: 0x5c5a4c },
  crypt: { deep: 0x080610, mist: 0x3a2c54, stone: 0x4a4c4e, moon: 0 },
  ramparts: { mist: 0x5a2c3c, moon: 0 }, bloodfurnace: { deep: 0x040c0a, mist: 0x2a5a4c, stone: 0x5a6462, moon: 0 },
  shatteredhalls: { deep: 0x100604, mist: 0x5a2c1c, stone: 0x5e443a, moon: 0 }, slavepens: { mist: 0x5a4a80 },
  underbog: { mist: 0x5a3040 }, steamvault: { deep: 0x030c10, mist: 0x2c6468, stone: 0x4c6462, moon: 0 },
  manatombs: { deep: 0x030a10, mist: 0x24545c, stone: 0x446468, moon: 0 }, auchenai: { deep: 0x080a12, mist: 0x3c4460, stone: 0x565a70, moon: 0 },
  sethekk: { deep: 0x0a0614, mist: 0x46326c, stone: 0x544a78, moon: 0 }, shadowlab: { deep: 0x020c08, mist: 0x1e5e48, stone: 0x4a6458, moon: 0 },
  mechanar: { deep: 0x0a0618, mist: 0x4a3490, stone: 0x5650a0, moon: 0 }, botanica: { deep: 0x0a0618, mist: 0x4a3488, stone: 0x5650a0, moon: 0 },
  arcatraz: { deep: 0x0c0618, mist: 0x542c84, stone: 0x504c9c, moon: 0 }, magisters: { deep: 0x140a06, mist: 0x7a5434, stone: 0x9a8468, moon: 0xffd890 },
  utgardekeep: { deep: 0x0c0704, mist: 0x4e3a28, stone: 0x5e4e3e, moon: 0 }, utgardepinnacle: { deep: 0x0c080c, mist: 0x4c3a50, stone: 0x5e5048, moon: 0 },
  oculus: { deep: 0x060820, mist: 0x34409c, stone: 0x46549a, moon: 0 }, ahnkahet: { deep: 0x0a0418, mist: 0x4c2c7c, stone: 0x50507e, moon: 0 },
  draktharon: { deep: 0x0a060c, mist: 0x46344e, stone: 0x5e5248, moon: 0 }, gundrak: { deep: 0x0a0618, mist: 0x4a3880, stone: 0x5c5064, moon: 0 },
  violethold: { deep: 0x0a0618, mist: 0x483470, stone: 0x5a4e68, moon: 0 }, hallsofstone: { deep: 0x060c0a, mist: 0x2c5a50, stone: 0x6a5c44, moon: 0 },
  hallsoflightning: { deep: 0x0a0a06, mist: 0x3c5a48, stone: 0x6e5e40, moon: 0 }, trialchampion: { deep: 0x0c0a08, mist: 0x4c5458, stone: 0x6a6258, moon: 0 },
  forgeofsouls: { deep: 0x020a0c, mist: 0x1e5054, stone: 0x3e5456, moon: 0 }, pitofsaron: { deep: 0x020a0c, mist: 0x1e5458 },
  hallsofreflection: { deep: 0x020a10, mist: 0x1e5468, stone: 0x40606c, moon: 0 },
  blackwinglair: { deep: 0x100603, mist: 0x5a2c14, stone: 0x5c4838, moon: 0 },
  karazhan: { deep: 0x080814, mist: 0x3a3a64, stone: 0x5c5a74, moon: 0 }, gruulslair: { mist: 0x5a3424, stone: 0x6a4a3a, moon: 0 }, magtheridonslair: { deep: 0x040c0a, mist: 0x28584a, stone: 0x4e6460, moon: 0 },
  serpentshrine: { deep: 0x040c10, mist: 0x30545c, stone: 0x5e4c40, moon: 0 }, tempestkeep: { deep: 0x100820, mist: 0x5a3c8c, stone: 0x7466a4, moon: 0 },
  blacktemple: { deep: 0x080a08, mist: 0x443c40, stone: 0x5c504c, moon: 0 }, sunwell: { mist: 0xa87c50, stone: 0xb8a47c, moon: 0 },
  naxxramas: { deep: 0x080610, mist: 0x44305c, stone: 0x524660, moon: 0 },
  eyeofeternity: { deep: 0x04081c, mist: 0x2c4490, stone: 0x4a5690, moon: 0 }, archavon: { mist: 0x5a4c34, stone: 0x6a5e48, moon: 0 },
  ulduar: { mist: 0x545050, stone: 0x6c6050, moon: 0 }, trialcrusader: { mist: 0x4c4238, moon: 0 }, icecrowncitadel: { mist: 0x28505c, moon: 0 },
};
/** The dungeons under the open sky: graveyards, ruins, streets and heights. Every other one is under a roof or the ground,
 *  so from behind him no sky shows past its walls, only the dark. */
const OPEN_AIR = new Set<ZoneKind>(['scarletgraveyard', 'razorfenkraul', 'razorfendowns', 'zulfarak', 'diremauleast', 'diremaulwest', 'diremaulnorth', 'stratholmeliving', 'stratholmedead', 'ramparts', 'oldhillsbrad', 'blackmorass', 'oculus', 'culling', 'trialchampion', 'pitofsaron', 'zulgurub', 'zulaman', 'sunwell', 'eyeofeternity', 'rubysanctum', 'ahnruins', 'hyjalsummit']);
/** The dark a roofed dungeon's far end goes into (null: not one), given its haze's colour. */
export function darkOf(k: ZoneKind, fog: number): THREE.Color | null {
  const m = MAPS[k as ZoneId]; if (!m || !(m.dungeon || m.hall) || OPEN_AIR.has(k)) return null;
  const L = m.hall && { ...HALL[m.hall], ...OWN[k] };
  return L ? new THREE.Color(L.deep).lerp(new THREE.Color(L.mist), 0.16) : dim(new THREE.Color(fog));
}
/** A haze's colour as near to black as the halls' own dark. */
const dim = (c: THREE.Color) => c.multiplyScalar(0.016 / Math.max(c.r, c.g, c.b));
/** How far you see in one, looking along it from behind him (m): to where the haze starts, and where it's all dark. */
export const DARK = { near: 26, far: 88 };
/** How far the drop goes (m), and how far the ledge stands out past the cells, under the walls. */
const DROP = 12, LEDGE = 0.55;

/** The cells that have ground: the halls', and any lava's or water's with the bank round it. */
function footing(c: Cave) {
  const out = new Set(c.open);
  for (const s of [c.lava, c.water]) for (const k of s) { const [x, z] = k.split(',').map(Number); for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) out.add(`${x + i},${z + j}`); }
  return out;
}
/** Leave only the ground under those cells in a floor's geometry (its middle at `ox`, `oz`). */
export function cutFloor(geo: THREE.BufferGeometry, c: Cave, ox: number, oz: number) {
  const on = footing(c), p = geo.getAttribute('position'), idx = geo.getIndex()!, keep: number[] = [];
  for (let i = 0; i < idx.count; i += 3) {
    const v = [0, 1, 2].map(k => idx.getX(i + k)), x = (p.getX(v[0]) + p.getX(v[1]) + p.getX(v[2])) / 3 + ox, z = (p.getZ(v[0]) + p.getZ(v[1]) + p.getZ(v[2])) / 3 + oz;
    if (on.has(`${Math.floor(x / CELL)},${Math.floor(z / CELL)}`)) keep.push(...v);
  }
  geo.setIndex(keep);
}

const rnd = (x: number, z: number, s: number) => { const v = Math.sin(x * 127.1 + z * 311.7 + s * 74.7) * 43758.5453; return v - Math.floor(v); };

/** Courses of rough blocks, lit from above, 256 px for 6 m. */
let blocks: THREE.CanvasTexture | null = null;
function blockTex() {
  if (blocks) return blocks;
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d')!;
  g.fillStyle = '#3a3a3a'; g.fillRect(0, 0, 256, 256);
  for (let r = 0; r < 6; r++) for (let k = 0; k < 4; k++) {
    const h = 256 / 6, w = 64, x = k * w + (r % 2) * 32, y = r * h, v = 130 + rnd(k, r, 1) * 80;
    for (const dx of [0, -256]) {
      g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(x + dx + 2, y + 2, w - 4, h - 4);
      g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(x + dx + 2, y + 2, w - 4, 4);
      g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(x + dx + 2, y + h - 8, w - 4, 6); g.fillRect(x + dx + w - 7, y + 4, 5, h - 8);
    }
  }
  blocks = new THREE.CanvasTexture(c); blocks.wrapS = blocks.wrapT = THREE.RepeatWrapping; blocks.colorSpace = THREE.SRGBColorSpace;
  return blocks;
}

/** What the light through a window (left half) and through a hole in the roof (right half) leaves on a floor. */
let shapes: THREE.CanvasTexture | null = null;
function shapeTex() {
  if (shapes) return shapes;
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d')!;
  g.fillStyle = '#000'; g.fillRect(0, 0, 512, 256);
  // (The window: an arched pair of lights, leaded into panes, the glass uneven.)
  g.save(); g.filter = 'blur(2px)';
  for (const x of [34, 134]) {
    g.save(); g.beginPath(); g.moveTo(x, 20); g.lineTo(x, 190); g.quadraticCurveTo(x + 4, 226, x + 44, 240); g.quadraticCurveTo(x + 84, 226, x + 88, 190); g.lineTo(x + 88, 20); g.closePath(); g.clip();
    for (let i = 0; i < 3; i++) for (let j = 0; j < 7; j++) { const v = 150 + rnd(i + x, j, 3) * 105; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(x + i * 30 + 2, 20 + j * 32 + 2, 25, 27); }
    g.restore();
  }
  // (The hole: what's left between broken beams.)
  g.beginPath();
  for (let k = 0; k < 22; k++) { const a = k / 22 * Math.PI * 2, r = 74 + rnd(k, 0, 5) * 40; g[k ? 'lineTo' : 'moveTo'](384 + Math.cos(a) * r, 128 + Math.sin(a) * r); }
  g.closePath(); g.fillStyle = '#d8d8d8'; g.fill();
  g.strokeStyle = '#000'; g.lineWidth = 9; for (const o of [-60, 2, 58]) { g.beginPath(); g.moveTo(384 + o - 22, 10); g.lineTo(384 + o + 22, 246); g.stroke(); }
  g.restore();
  // (Bare branches across both.)
  g.filter = 'blur(1.5px)'; g.strokeStyle = 'rgba(0,0,0,0.85)'; g.lineCap = 'round';
  const limb = (x: number, y: number, a: number, len: number, w: number, s: number) => {
    if (w < 1) return;
    const X = x + Math.cos(a) * len, Y = y + Math.sin(a) * len; g.lineWidth = w; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo((x + X) / 2 + 6 * (rnd(s, w, 1) - 0.5), (y + Y) / 2 + 8 * (rnd(s, w, 2) - 0.5), X, Y); g.stroke();
    limb(X, Y, a + 0.25 + rnd(s, w, 6) * 0.5, len * 0.78, w * 0.66, s + 1); limb(X, Y, a - 0.3 - rnd(s, w, 7) * 0.5, len * 0.7, w * 0.6, s + 7);
  };
  g.save(); g.beginPath(); g.rect(0, 0, 256, 256); g.clip(); limb(-6, 236, -0.75, 74, 11, 1); g.restore();
  g.save(); g.beginPath(); g.rect(256, 0, 256, 256); g.clip(); limb(520, 214, -2.5, 70, 10, 4); g.restore();
  shapes = new THREE.CanvasTexture(c); return shapes;
}

/** A hall dungeon's drop and moonlight, and the light the moonlight gives. */
export function hallBits(c: Cave): { group: THREE.Group; lamps: Lamp[] } {
  const L = { ...HALL[c.hall!], ...OWN[c.zone as ZoneKind] }, group = new THREE.Group(), lamps: Lamp[] = [], on = footing(c), has = (x: number, z: number) => on.has(`${x},${z}`), b = c.box;
  // ---- the mist, far down ----
  const w = (b.cx1 - b.cx0 + 1) * CELL + 400, h = (b.cz1 - b.cz0 + 1) * CELL + 400; // (out past the haze, for the view from behind him: its end showed as a line)
  const mist = new THREE.Mesh(new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), new THREE.ShaderMaterial({
    uniforms: { uTime: U.time, uDeep: { value: new THREE.Color(L.deep) }, uMist: { value: new THREE.Color(L.mist) }, tSoft: { value: softTex() }, uHazeOn: HAZE.on, uHazeCol: HAZE.colour, uHazeEnds: HAZE.ends },
    vertexShader: 'varying vec3 vP; void main() { vec4 p = modelMatrix * vec4(position, 1.0); vP = p.xyz; gl_Position = projectionMatrix * viewMatrix * p; }',
    fragmentShader: `${HAZE_GLSL}uniform vec3 uHazeCol; uniform vec2 uHazeEnds; varying vec3 vP; uniform float uTime; uniform vec3 uDeep, uMist; uniform sampler2D tSoft;
void main() {
  // (Two banks of it, one nearer: they slide over each other as you walk.)
  vec3 d = (cameraPosition - vP) / (cameraPosition.y - vP.y);
  vec2 lo = vP.xz, hi = vP.xz + d.xz * 5.0;
  float a = texture2D(tSoft, lo / 46.0 + vec2(0.006, 0.002) * uTime).r, n = texture2D(tSoft, hi / 29.0 + vec2(-0.009, 0.005) * uTime + a * 0.12).r;
  float m = smoothstep(0.25, 0.8, a) * 0.6 + smoothstep(0.3, 0.85, n) * 0.6;
  gl_FragColor = vec4(mix(mix(uDeep, uMist, m * m), uHazeCol, smoothstep(uHazeEnds.x, uHazeEnds.y, distance(cameraPosition, vP)) * uHazeOn), 1.0);
  #include <colorspace_fragment>
}` }));
  mist.position.set((b.cx0 + b.cx1 + 1) / 2 * CELL, -DROP, (b.cz0 + b.cz1 + 1) / 2 * CELL); mist.renderOrder = 5; // (after everything solid, so it's drawn only where it shows: first, it was drawn under the whole screen's floor too)
  group.add(mist);

  // ---- the stone the halls stand on, going down into it ----
  // (In blocks of cells, so those off the screen aren't drawn.)
  const B = 16, parts = new Map<string, { pos: number[]; nrm: number[]; uv: number[]; col: number[]; idx: number[] }>();
  for (const k of on) {
    const [cx, cz] = k.split(',').map(Number), x0 = cx * CELL, z0 = cz * CELL, x1 = x0 + CELL, z1 = z0 + CELL, key = `${Math.floor(cx / B)},${Math.floor(cz / B)}`;
    const quad = (p: number[][], n: number[], shade: number[], a: number[]) => {
      let q = parts.get(key); if (!q) parts.set(key, q = { pos: [], nrm: [], uv: [], col: [], idx: [] });
      const i = q.pos.length / 3; q.idx.push(i, i + 1, i + 2, i, i + 2, i + 3);
      p.forEach((v, j) => { q!.pos.push(...v); q!.nrm.push(...n); q!.uv.push((n[2] || n[1] ? v[0] : v[2]) / 6, (n[1] ? v[2] : v[1]) / 6); q!.col.push(shade[j], shade[j], shade[j], a[j]); });
    };
    /** From a to b along an edge (anticlockwise from outside), out by the ledge, then down. */
    const face = (ax: number, az: number, bx: number, bz: number, nx: number, nz: number) => {
      const o = LEDGE, A = [ax + nx * o, az + nz * o], C = [bx + nx * o, bz + nz * o], n = [nx, 0, nz];
      quad([[ax, 0.04, az], [A[0], 0.04, A[1]], [C[0], 0.04, C[1]], [bx, 0.04, bz]], [0, 1, 0], [0.9, 0.9, 0.9, 0.9], [1, 1, 1, 1]);
      const s = nz ? 1 : 0.7;
      quad([[A[0], 0.04, A[1]], [A[0], -4, A[1]], [C[0], -4, C[1]], [C[0], 0.04, C[1]]], n, [s, s * 0.6, s * 0.6, s], [1, 0.72, 0.72, 1]);
      quad([[A[0], -4, A[1]], [A[0], -DROP + 0.5, A[1]], [C[0], -DROP + 0.5, C[1]], [C[0], -4, C[1]]], n, [s * 0.6, s * 0.4, s * 0.4, s * 0.6], [0.72, 0, 0, 0.72]);
    };
    if (!has(cx, cz + 1)) face(x0 - (has(cx - 1, cz) ? 0 : LEDGE), z1, x1 + (has(cx + 1, cz) ? 0 : LEDGE), z1, 0, 1);
    if (!has(cx + 1, cz)) face(x1, z1, x1, z0, 1, 0);
    if (!has(cx - 1, cz)) face(x0, z0, x0, z1, -1, 0);
  }
  const stone = new THREE.MeshLambertMaterial({ map: blockTex(), color: L.stone, vertexColors: true, transparent: true });
  stone.onBeforeCompile = sh => effects(sh); stone.customProgramCacheKey = () => 'hall-stone';
  for (const q of parts.values()) {
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(q.pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(q.nrm, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(q.uv, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(q.col, 4)); g.setIndex(q.idx);
    const m = new THREE.Mesh(g, stone); m.renderOrder = -3.5; group.add(m);
  }

  // ---- the moonlight ----
  if (!L.moon) return { group, lamps };
  const pos: number[] = [], uv: number[] = [], k: number[] = [], idx: number[] = [];
  const quad = (p: number[][], t: number[][], a: number[]) => { const i = pos.length / 3; idx.push(i, i + 1, i + 2, i, i + 2, i + 3); p.forEach((v, j) => { pos.push(...v); uv.push(...t[j]); k.push(a[j]); }); };
  const dry = (x: number, z: number) => c.open.has(`${x},${z}`) && !c.water.has(`${x},${z}`), at: [number, number][] = [];
  for (const cell of [...c.open].sort()) {
    const [cx, cz] = cell.split(',').map(Number), r = rnd(cx, cz, 9), clear = (x: number, z: number, d: number) => !at.some(q => Math.hypot(q[0] - x, q[1] - z) < d) && !c.torches.some(t => Math.hypot(t.x - x, t.z - z) < 7);
    const x = (cx + 0.5) * CELL, z = cz * CELL;
    if (!L.roof && !on.has(`${cx},${cz - 1}`) && r < 0.6 && [0, 1, 2].every(j => dry(cx, cz + j) && dry(cx + 1, cz + j)) && clear(x + 1, z + 5, 12)) {
      at.push([x + 1, z + 5]); lamps.push({ x: x + 1.4, z: z + 5, r: 5.5, colour: L.moon, kind: 'moon' });
      quad([[x - 1.5, 0.12, z + 1.4], [x + 0.3, 0.12, z + 8.6], [x + 4.1, 0.12, z + 8.6], [x + 1.5, 0.12, z + 1.4]], [[0, 1], [0, 0], [0.5, 0], [0.5, 1]], [1, 0.8, 0.8, 1]); // (the light on the floor)
    } else if (r > (L.roof ? 0.8 : 0.93) && [-1, 0, 1].every(i => [-1, 0, 1].every(j => dry(cx + i, cz + j))) && clear(x, z + 2, L.roof ? 13 : 20)) {
      at.push([x, z + 2]); lamps.push({ x, z: z + 2, r: 5.5, colour: L.moon, kind: 'moon' });
      const s = 4 + rnd(cx, cz, 4) * 1.5; quad([[x - s, 0.12, z + 2 - s], [x - s + 1, 0.12, z + 2 + s], [x + s + 1, 0.12, z + 2 + s], [x + s, 0.12, z + 2 - s]], [[0.5, 1], [0.5, 0], [1, 0], [1, 1]], [0.9, 0.9, 0.9, 0.9]);
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('aK', new THREE.Float32BufferAttribute(k, 1)); g.setIndex(idx);
  // (It multiplies the floor, so the tiles' own joints and chips show brighter in it, not a film laid over them.)
  const moon = new THREE.Mesh(g, new THREE.ShaderMaterial({
    uniforms: { tMap: { value: shapeTex() }, uCol: { value: new THREE.Color().setHex(L.moon, THREE.LinearSRGBColorSpace) } }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.DstColorFactor, blendDst: THREE.OneFactor,
    vertexShader: 'attribute float aK; varying vec2 vUv; varying float vK; void main() { vUv = uv; vK = aK; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: 'varying vec2 vUv; varying float vK; uniform sampler2D tMap; uniform vec3 uCol; void main() { gl_FragColor = vec4(uCol * texture2D(tMap, vUv).r * vK * 0.8, 1.0); }',
  }));
  moon.frustumCulled = false; moon.renderOrder = -0.4; if (idx.length) group.add(moon);
  return { group, lamps };
}

/** Soft noise, repeating, drawn once. */
let soft: THREE.DataTexture | null = null;
function softTex() {
  if (soft) return soft;
  const S = 128, d = new Uint8Array(S * S * 4), f = new Float32Array(S * S);
  for (const [n, amp] of [[5, 0.5], [11, 0.3], [23, 0.2]]) for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const u = x / S * n, v = y / S * n, i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, p = a * a * (3 - 2 * a), q = b * b * (3 - 2 * b), at = (k: number, l: number) => rnd(k % n, l % n, n);
    f[y * S + x] += amp * ((at(i, j) * (1 - p) + at(i + 1, j) * p) * (1 - q) + (at(i, j + 1) * (1 - p) + at(i + 1, j + 1) * p) * q);
  }
  for (let k = 0; k < S * S; k++) { d[k * 4] = d[k * 4 + 1] = d[k * 4 + 2] = f[k] * 255; d[k * 4 + 3] = 255; }
  soft = new THREE.DataTexture(d, S, S, THREE.RGBAFormat); soft.wrapS = soft.wrapT = THREE.RepeatWrapping; soft.magFilter = soft.minFilter = THREE.LinearFilter; soft.needsUpdate = true;
  return soft;
}
