// Finds every doorway in the scenery's models (a dark or glowing flat face the size of a door) and writes them into
// src/ui/doorways.ts, which the game draws as rooms seen into (src/ui/doorway.ts) rather than as flat colours:
//   node scripts/doorways.mjs                (after adding or rebuilding a building, a cave or a gate)
//   node scripts/doorways.mjs sheet <out>    (their pictures from the game's camera, with `npx vite --port 5199` running)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import * as rules from './doorwayRules.mjs';

const DIR = 'public/models/props/', TABLE = 'src/ui/doorways.ts';
if (process.argv[2] === 'sheet') { await sheet(process.argv[3], process.argv[4]); process.exit(0); }

await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const at = (m, p) => [0, 1, 2].map(k => m[k] * p[0] + m[4 + k] * p[1] + m[8 + k] * p[2] + m[12 + k]);
const minus = (a, b) => a.map((v, k) => v - b[k]), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];

/** A model's dark or glowing upright faces, each whole: where, which way it looks, its size, how much of its box it fills. */
async function facesOf(file) {
  const planes = new Map();
  for (const node of (await io.read(DIR + file)).getRoot().listNodes()) {
    if (!node.getMesh()) continue;
    const M = node.getWorldMatrix();
    for (const prim of node.getMesh().listPrimitives()) {
      const P = prim.getAttribute('POSITION'), C = prim.getAttribute('COLOR_0'), I = prim.getIndices(); if (!C) continue;
      const burns = Math.max(...(prim.getMaterial()?.getEmissiveFactor() ?? [0])) > 0.02, n = I ? I.getCount() : P.getCount();
      for (let t = 0; t < n; t += 3) {
        const ix = [0, 1, 2].map(k => I ? I.getScalar(t + k) : t + k), v = ix.map(i => at(M, P.getElement(i, []))), c = [0, 0, 0, 0];
        for (const i of ix) { const e = C.getElement(i, []); for (let k = 0; k < 4; k++) c[k] += (e[k] ?? 1) / 3; }
        let nn = cross(minus(v[1], v[0]), minus(v[2], v[0])); const L = Math.hypot(...nn); if (L < 1e-6) continue;
        nn = nn.map(x => x / L); if (Math.abs(nn[1]) > 0.3) continue;
        const glow = burns || c[3] < 0.5; if (!glow && c[0] * 0.3 + c[1] * 0.6 + c[2] * 0.1 > 0.022) continue;
        const key = [...nn.map(x => Math.round(x * 12)), Math.round((nn[0] * v[0][0] + nn[1] * v[0][1] + nn[2] * v[0][2]) * 12), glow].join();
        const g = planes.get(key) ?? planes.set(key, { n: nn, glow, tris: [] }).get(key); g.tris.push({ v, c, a: L / 2 });
      }
    }
  }
  const out = [];
  for (const { n, glow, tris } of planes.values()) {
    // (Faces on one plane that don't touch are doors of their own.)
    const id = new Map(), up = [], find = i => up[i] === i ? i : (up[i] = find(up[i]));
    const vid = p => { const k = p.map(x => Math.round(x * 50)).join(); if (!id.has(k)) { id.set(k, up.length); up.push(up.length); } return id.get(k); };
    const first = tris.map(({ v }) => { const [a, b, c] = v.map(vid); up[find(b)] = find(a); up[find(c)] = find(a); return a; }), whole = new Map();
    tris.forEach((t, i) => { const r = find(first[i]); (whole.get(r) ?? whole.set(r, []).get(r)).push(t); });
    const h = Math.hypot(n[0], n[2]), nx = n[0] / h, nz = n[2] / h;
    for (const ts of whole.values()) {
      let u0 = 1e9, u1 = -1e9, y0 = 1e9, y1 = -1e9, d = 0, area = 0; const col = [0, 0, 0];
      for (const { v, c, a } of ts) { area += a; for (let k = 0; k < 3; k++) col[k] += c[k] * a; for (const p of v) { const u = p[0] * nz - p[2] * nx; u0 = Math.min(u0, u); u1 = Math.max(u1, u); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); d = p[0] * nx + p[2] * nz; } }
      const u = (u0 + u1) / 2, w = u1 - u0, H = y1 - y0;
      out.push({ x: nz * u + nx * d, y: y0, z: -nx * u + nz * d, nx, nz, w, h: H, fill: area / (w * H), area, glow, col: col.map(x => x / area) });
    }
  }
  return out;
}

const hex = c => { const m = Math.max(...c, 1e-4); return '0x' + c.map(v => Math.round(255 * Math.min(1, v / m) ** (1 / 2.2)).toString(16).padStart(2, '0')).join(''); };
const r2 = v => +v.toFixed(2);
const rows = [];
for (const f of readdirSync(DIR).filter(f => /^(lm_|dg_|t_)/.test(f)).sort()) {
  const kind = f.slice(0, -4), portal = rules.PORTAL.test(kind);
  if (!portal && (kind.startsWith('dg_') ? !rules.HALLS.test(kind) : rules.NOT.test(kind))) continue;
  const faces = await facesOf(f); let doors;
  if (rules.FIXED[kind]) doors = rules.FIXED[kind];
  else if (portal) { // (its biggest glowing face, and whatever's drawn on it)
    const best = faces.filter(d => d.glow && d.nz > 0.7).sort((a, b) => b.area - a.area)[0]; if (!best) continue;
    const on = faces.filter(d => d.glow && Math.hypot(d.x - best.x, d.z - best.z) < 0.9 * Math.max(best.w, 2) / 2 && d.nz > 0.7), lo = Math.min(...on.map(d => d.y)), hi = Math.max(...on.map(d => d.y + d.h)), w = Math.max(...on.map(d => 2 * Math.abs(d.x - best.x) + d.w));
    doors = [{ ...best, y: lo, h: hi - lo, w, floor: 3 }];
  } else doors = faces.filter(d => d.w >= (d.glow ? 0.8 : 0.65) && d.w <= 6 && d.h >= (d.glow ? 1.2 : 1.1) && d.h <= 7.5 && d.h / d.w > 0.62 && d.h / d.w < 3.4 && d.fill >= 0.72 && d.y < (d.glow ? 1.75 : 4.5));
  if (!doors.length) continue;
  const k = kind.replace(/^(lm|dg|t)_/, ''), floor = rules.STONE.test(k) || kind.startsWith('t_') ? 0 : rules.EARTH.test(k) ? 2 : rules.BOARDS.test(k) ? 1 : 0;
  rows.push(`  ${kind}: [${doors.map(d => {
    const light = d.glow ? hex(d.col) : rules.COLD.test(k) ? '0x58c8f0' : '0xffa850', bright = d.glow ? 1 : rules.DARK.test(k) || kind.startsWith('dg_') ? 0.12 : 0.55;
    return `[${[d.x, d.y, d.z, d.nx, d.nz, d.w, d.h].map(r2).join(', ')}, ${d.floor ?? floor}, ${light}, ${bright}${d.glow ? ', 1' : ''}]`;
  }).join(', ')}],`);
}
writeFileSync(TABLE, `/** Every doorway in the scenery's models: where its sill's middle is (x, y, z), which way it looks (x, z), how wide and high it is (m), what's
 *  underfoot inside (0 flagstones, 1 boards, 2 earth; 3: a portal), its light's colour and how bright, and whether the model has it glowing.
 *  Written by \`node scripts/doorways.mjs\`: never by hand (what it can't tell by itself: scripts/doorwayRules.mjs). */
export type Doorway = [x: number, y: number, z: number, nx: number, nz: number, w: number, h: number, floor: number, light: number, bright: number, glow?: 1];
export const DOORWAYS: Record<string, Doorway[]> = {
${rows.join('\n')}
};
`);
console.log(`${rows.length} models with doorways`);

/** Every model's first doorways, 8 to a row, \`only\`: those whose names match. */
async function sheet(out, only = '') {
  const { chromium } = await import('playwright').catch(async () => (await import('node:module')).createRequire('/')('playwright'));
  const table = readFileSync(TABLE, 'utf8'), items = [...table.matchAll(/^ {2}(\w+): (\[\[.*\]\]),$/gm)].filter(m => new RegExp(only).test(m[1])).map(m => { const l = JSON.parse(m[2].replace(/0x\w+/g, '0')); return [m[1], l.find(d => d[4] > 0.3) ?? l[0]]; });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), pics = []; let next = 0;
  await Promise.all([0, 1, 2].map(async () => {
    const p = await b.newPage(); p.on('pageerror', e => console.log(e.message)); p.on('console', m => { if (m.type() === 'error') console.log(m.text().slice(0, 900)); });
    await p.goto('http://localhost:5199/doors.html'); await p.waitForFunction(() => window.shot);
    while (next < items.length) { const i = next++, [k, [x, y, z, nx, nz, w, h]] = items[i]; pics[i] = await p.evaluate(a => window.shot(...a), [k, { x, y, z, nx, nz, w, h }]); }
  }));
  const p = await b.newPage({ viewport: { width: 1600, height: 800 } });
  for (let s = 0; s * 56 < items.length; s++) {
    await p.setContent(`<body style="margin:0;background:#222;display:grid;grid-template-columns:repeat(8,200px);font:11px sans-serif;color:#fff">${items.slice(s * 56, s * 56 + 56).map(([k], j) => `<div><img src="${pics[s * 56 + j]}" width=200 height=200 style="display:block">${k}</div>`).join('')}`);
    await p.screenshot({ path: `${out}-${s}.jpg`, type: 'jpeg', quality: 86, fullPage: true });
  }
  await b.close();
}
