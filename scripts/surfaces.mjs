// Finds what's wet, lit from inside, burning or bottomless in the scenery's models (pools, windows, fires and pits) and writes
// it into src/ui/surfaces.ts, which the game draws as moving water, panes of glass, flames and drops (src/ui/living.ts)
// rather than as flat colours; whatever else glows is drawn as crystal, and needs no row:
//   node scripts/surfaces.mjs                  (after adding or rebuilding a landmark or a dungeon's piece)
//   node scripts/surfaces.mjs sheet <out> <name ...>   (pictures of those models, with `npx vite --port 5199` running)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import * as rules from './surfaceRules.mjs';

const DIR = 'public/models/props/', TABLE = 'src/ui/surfaces.ts';
if (process.argv[2] === 'sheet') { await sheet(process.argv[3], process.argv.slice(4)); process.exit(0); }
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const at = (m, p) => [0, 1, 2].map(k => m[k] * p[0] + m[4 + k] * p[1] + m[8 + k] * p[2] + m[12 + k]);
const DOORS = Object.fromEntries([...readFileSync('src/ui/doorways.ts', 'utf8').matchAll(/^ {2}(\w+): (\[\[.*\]\]),$/gm)].map(m => [m[1], JSON.parse(m[2].replace(/0x\w+/g, '0'))]));
const inDoor = (kind, p) => (DOORS[kind] ?? []).some(d => Math.abs((p[0] - d[0]) * d[3] + (p[2] - d[2]) * d[4]) < (d[7] === 3 ? 0.9 : 0.1) && Math.abs((p[0] - d[0]) * d[4] - (p[2] - d[2]) * d[3]) < d[5] / 2 + 0.05 && p[1] > d[1] - 0.05 && p[1] < d[1] + d[6] + 0.05);

/** A model's glowing pieces (all that touch are one), and its level sheets of each colour. */
async function piecesOf(file) {
  const kind = file.slice(0, -4), glow = [], level = [];
  for (const node of (await io.read(DIR + file)).getRoot().listNodes()) {
    if (!node.getMesh()) continue;
    const M = node.getWorldMatrix();
    for (const prim of node.getMesh().listPrimitives()) {
      const P = prim.getAttribute('POSITION'), C = prim.getAttribute('COLOR_0'), I = prim.getIndices(); if (!C) continue;
      const burns = Math.max(...prim.getMaterial().getEmissiveFactor()) > 0.02, n = I ? I.getCount() : P.getCount();
      for (let t = 0; t < n; t += 3) {
        const ix = [0, 1, 2].map(k => I ? I.getScalar(t + k) : t + k), c = [0, 0, 0, 0];
        for (const i of ix) { const e = C.getElement(i, []); for (let k = 0; k < 4; k++) c[k] += (e[k] ?? 1) / 3; }
        const lit = burns || c[3] < 0.5, v = ix.map(i => at(M, P.getElement(i, [])));
        const a = v[1].map((x, k) => x - v[0][k]), b = v[2].map((x, k) => x - v[0][k]), nn = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], L = Math.hypot(...nn); if (L < 1e-7) continue;
        const tri = { v, c: c.slice(0, 3), a: L / 2, n: nn.map(x => x / L), lit };
        if (lit && !inDoor(kind, v[0].map((_, k) => (v[0][k] + v[1][k] + v[2][k]) / 3))) glow.push(tri);
        if (!lit && tri.n[1] > 0.9) level.push(tri);
      }
    }
  }
  // A sheet joined to what falls into it or holds it up is still a sheet: what's level is looked at by itself first.
  const top = joined(glow.filter(t => t.n[1] > 0.9)).filter(p => isPool(kind, p) && (rules.WET.test(kind) || rules.HELD.test(kind) || rules.TROUGH.test(kind))), taken = new Set(top.flatMap(p => p.ts));
  return { glow: [...top, ...joined(glow.filter(t => !taken.has(t)))], level: joined(level) };
}
function joined(tris) {
  const id = new Map(), up = [], find = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  const vid = (p, c) => { const k = p.map(x => Math.round(x * 100)).join() + c; if (!id.has(k)) { id.set(k, up.length); up.push(up.length); } return id.get(k); };
  const first = tris.map(({ v, c, lit }) => { const tone = lit ? '' : c.map(x => Math.round(x * 12)).join(), [a, b, d] = v.map(p => vid(p, tone)); up[find(b)] = find(a); up[find(d)] = find(a); return a; }), whole = new Map();
  tris.forEach((t, i) => { const r = find(first[i]); (whole.get(r) ?? whole.set(r, []).get(r)).push(t); });
  return [...whole.values()].map(ts => {
    const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9], col = [0, 0, 0], sides = new Map(); let area = 0;
    for (const { v, c, a, n } of ts) {
      area += a; for (let k = 0; k < 3; k++) col[k] += c[k] * a;
      for (const p of v) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], p[k]); hi[k] = Math.max(hi[k], p[k]); }
      const key = n.map(x => Math.round(x * 6)).join(), s = sides.get(key) ?? sides.set(key, { n: [0, 0, 0], a: 0 }).get(key); s.a += a; for (let k = 0; k < 3; k++) s.n[k] += n[k] * a;
    }
    const big = [...sides.values()].sort((a, b) => b.a - a.a)[0], l = Math.hypot(...big.n);
    return { ts, lo, hi, area, col: col.map(x => x / area), n: big.n.map(x => x / l), side: big.a, size: hi.map((x, k) => x - lo[k]), mid: hi.map((x, k) => (x + lo[k]) / 2) };
  });
}
const isPool = (kind, p) => { const across = Math.min(p.size[0], p.size[2]); return p.n[1] > 0.9 && p.size[1] < 0.3 * across && across > (rules.TROUGH.test(kind) ? 0.25 : 0.45) && p.side / Math.max(0.01, p.size[0] * p.size[2]) > 0.3 && !rules.DRY.test(kind); };
/** Hue (0 to 1), how strong and how bright, as painted. */
function hsv(col) { const [r, g, b] = col.map(x => Math.max(0, Math.min(1, x)) ** (1 / 2.2)), m = Math.max(r, g, b), d = m - Math.min(r, g, b); return [d ? ((m === r ? (g - b) / d + 6 : m === g ? (b - r) / d + 2 : (r - g) / d + 4) % 6) / 6 : 0, m ? d / m : 0, m]; }
/** 0 water, 1 slime, 2 lava. */
const liquid = c => { const [h, s] = hsv(c); return s > 0.45 && (h < 0.17 || h > 0.95) ? 2 : s > 0.4 && h > 0.17 && h < 0.42 ? 1 : 0; };
const hex = c => '0x' + c.map(v => Math.round(255 * Math.min(1, Math.max(0, v)) ** (1 / 2.2)).toString(16).padStart(2, '0')).join('');
const r2 = v => +v.toFixed(2);

async function sheet(out, kinds) {
  const { chromium } = await import('playwright').catch(async () => (await import('node:module')).createRequire('/')('playwright'));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1200, height: 600 } }), pics = [];
  p.on('pageerror', e => console.log(e.message)); p.on('console', m => { if (m.type() === 'error') console.log(m.text().slice(0, 900)); });
  await p.goto('http://localhost:5199/doors.html'); await p.waitForFunction(() => window.shot);
  for (const k of kinds) pics.push(await p.evaluate(k => window.shot(k, { x: 0, y: 0, z: 0, nx: 0, nz: 1, w: 1, h: 1 }, 300, true), k));
  await p.setContent(`<body style="margin:0;background:#222;display:grid;grid-template-columns:repeat(4,300px);font:12px sans-serif;color:#fff">${kinds.map((k, i) => `<div><img src="${pics[i]}" style="display:block">${k}</div>`).join('')}`);
  await p.screenshot({ path: out, type: 'jpeg', quality: 88, fullPage: true }); await b.close();
}

/** A cone of fire: comes to a point, widest near its foot. */
function flameOf(p, lean = false) {
  const h = p.size[1], w = Math.max(p.size[0], p.size[2]); if (h < 0.18 || h / w < 0.75 || h / w > 7) return null;
  const pts = p.ts.flatMap(t => t.v), top = pts.filter(q => q[1] > p.hi[1] - h * 0.03), tx = top.map(q => q[0]), tz = top.map(q => q[2]);
  if (Math.max(...tx) - Math.min(...tx) > w * 0.12 || Math.max(...tz) - Math.min(...tz) > w * 0.12) return null;
  const cx = p.mid[0], cz = p.mid[2]; let best = 0, where = 0;
  for (const q of pts) { const r = Math.hypot(q[0] - cx, q[2] - cz); if (r > best + 0.01) { best = r; where = (q[1] - p.lo[1]) / h; } }
  const foot = Math.max(...pts.filter(q => q[1] < p.lo[1] + h * 0.03).map(q => Math.hypot(q[0] - cx, q[2] - cz))) / best, [hue, s, v] = hsv(p.col); if (v < 0.4) return null;
  // The kits' own flame swells a fifth of the way up; a plain cone may be a crystal, so it has to be fire's colour or stand by a flame.
  const sure = where > 0.17 && where < 0.31 && foot > 0.42 && foot < 0.62, cone = where < 0.04 && foot > 0.85;
  const lick = lean && h > 0.3 && h / w > 1.3 && h / w < 4.6 && s > 0.12; // (a tongue that leans)
  if (!sure && !cone && !lick) return null;
  return { x: cx, y: p.lo[1], z: cz, r: w / 2, h, col: p.col, sure: sure || lick, warm: hue > 0.02 && hue < 0.16 && s > 0.25 };
}

const rows = [], count = { l: 0, w: 0, f: 0, p: 0, s: 0 };
for (const f of readdirSync(DIR).filter(f => /^(lm_|dg_)/.test(f) && !/_rim_/.test(f)).sort()) {
  const kind = f.slice(0, -4), { glow, level } = await piecesOf(f), out = { l: [], w: [], f: [], p: [], s: [] }, flames = [], streams = [];
  for (const p of glow) {
    if (isPool(kind, p)) { out.l.push([p.mid[0], p.hi[1], p.mid[2], p.size[0] / 2, p.size[2] / 2, liquid(p.col)]); continue; }
    const fl = rules.COLD_STONE.test(kind) ? null : flameOf(p, rules.BLAZE.test(kind)); if (fl) { flames.push(fl); continue; }
    if (Math.abs(p.n[1]) < 0.35) { // (a pane: thin through, whole across)
      const h = Math.hypot(p.n[0], p.n[2]), nx = p.n[0] / h, nz = p.n[2] / h; let u0 = 1e9, u1 = -1e9, d0 = 1e9, d1 = -1e9;
      for (const { v } of p.ts) for (const q of v) { const u = q[0] * nz - q[2] * nx, d = q[0] * nx + q[2] * nz; u0 = Math.min(u0, u); u1 = Math.max(u1, u); d0 = Math.min(d0, d); d1 = Math.max(d1, d); }
      const w = u1 - u0, H = p.size[1], u = (u0 + u1) / 2, thick = d1 - d0;
      if (w > 0.16 && H > 0.22 && w < 5 && H < 9 && H / w < 7 && thick < Math.max(0.12, 0.55 * Math.min(w, H)) && p.side / (w * H) > 0.45 && !rules.NOT_PANES.test(kind)) { out.w.push([nz * u + nx * (d0 + d1) / 2, p.mid[1], -nx * u + nz * (d0 + d1) / 2, nx, nz, w, H, thick / 2, p.col]); continue; }
      if (H > 0.7) streams.push(p);
    }
  }
  if (rules.WET.test(kind) && !rules.DRY.test(kind)) for (const p of level) {
    const [h, s, v] = hsv(p.col), fill = p.area / Math.max(0.01, p.size[0] * p.size[2]);
    if (p.size[1] < 0.12 && Math.min(p.size[0], p.size[2]) > 0.9 && fill > 0.45 && h > 0.24 && h < 0.7 && s > 0.3 && v > 0.12) out.l.push([p.mid[0], p.hi[1], p.mid[2], p.size[0] / 2, p.size[2] / 2, liquid(p.col), hex(p.col)]);
  }
  if (rules.LOW.test(kind)) out.l = out.l.filter(q => q[1] > 0.06 && q[1] < 0.5);
  const pit = rules.PIT[kind];
  if (pit) for (const p of level) if (hsv(p.col)[2] < (pit[2] ? 0.1 : 0.16) && Math.min(p.size[0], p.size[2]) > (pit[2] ? 0.7 : 1.5) && p.size[1] < 0.05 && p.area / (p.size[0] * p.size[2]) > 0.45) out.p.push([p.mid[0], p.hi[1], p.mid[2], p.size[0] / 2, p.size[2] / 2, `0x${pit[0].toString(16)}`, pit[1], pit[2] ?? 0]);
  if (rules.TAR.test(kind)) for (const p of level) if (hsv(p.col)[2] < 0.2 && Math.min(p.size[0], p.size[2]) > 2) out.l.push([p.mid[0], p.hi[1], p.mid[2], p.size[0] / 2, p.size[2] / 2, 1, hex(p.col)]);
  // What runs down into a pool, in its colour (or a pane's shape over one): falls.
  if (out.l.length) {
    const wetNear = (x, z, c) => out.l.some(l => Math.hypot(Math.max(0, Math.abs(x - l[0]) - l[3]), Math.max(0, Math.abs(z - l[2]) - l[4])) < 1.6) && (hsv(c)[1] > 0.12 || /waterfall/.test(kind));
    if (rules.WET.test(kind) || /slime|slag|vent|ooze|lair|arch|ragnaros|barracks|pits|peak|press|spores|vats|bloom/.test(kind)) {
      out.w = out.w.filter(w => { const c = w[8]; if (!wetNear(w[0], w[2], c)) return true; streams.push({ mid: [w[0], w[1], w[2]], size: [Math.abs(w[4]) * w[5] + Math.abs(w[3]) * w[7] * 2, w[6], Math.abs(w[3]) * w[5] + Math.abs(w[4]) * w[7] * 2], col: c }); return false; });
      for (const p of streams) if (wetNear(p.mid[0], p.mid[2], p.col)) out.s.push([...p.mid, p.size[0] / 2, p.size[1] / 2, p.size[2] / 2, liquid(p.col)]);
    }
  }
  // Tongues close together are one fire.
  flames.sort((a, b) => b.sure - a.sure || b.h * b.r - a.h * a.r);
  for (const a of flames) {
    const o = out.f.find(o => Math.hypot(o.x - a.x, o.z - a.z) < Math.max(o.r, o.h * 0.35) + a.r * 0.6 && a.y < o.y + o.h && a.y + a.h > o.y);
    if (!o && !a.sure && !(a.warm || rules.COLD_FIRE.test(kind))) continue;
    if (!o) { out.f.push({ ...a, parts: [a] }); continue; }
    o.parts.push(a); const x0 = Math.min(o.x - o.r, a.x - a.r), x1 = Math.max(o.x + o.r, a.x + a.r), top = Math.max(o.y + o.h, a.y + a.h); o.y = Math.min(o.y, a.y); o.h = top - o.y; o.x = (x0 + x1) / 2; o.r = (x1 - x0) / 2; o.warm ||= a.warm;
  }
  out.f = out.f.map(o => [o.x, o.y, o.z, o.r, o.h, hex(o.col)]);
  out.w = out.w.map(w => w.slice(0, 8));
  if (!Object.values(out).some(l => l.length)) continue;
  for (const k in out) count[k] += !!out[k].length;
  rows.push(`  ${kind}: { ${Object.entries(out).filter(([, l]) => l.length).map(([k, l]) => `${k}: [${l.map(e => `[${e.map(v => typeof v === 'number' ? r2(v) : v).join(', ')}]`).join(', ')}]`).join(', ')} },`);
}
writeFileSync(TABLE, `/** What's wet, lit, burning or bottomless in the scenery's models. Written by \`node scripts/surfaces.mjs\`: never by hand (what it can't tell
 *  by itself: scripts/surfaceRules.mjs). Each in its model's own space (m):
 *  \`l\` sheets of liquid [x, y, z, half across, half deep, 0 water 1 slime 2 lava, its colour if it doesn't glow];
 *  \`s\` streams running down into one [x, y, z, half each way, which]; \`w\` panes of glass [x, y, z, facing x, z, wide, high, half as thick];
 *  \`f\` fires [x, foot, z, radius, height, colour]; \`p\` pits [x, y, z, half across, half deep]. */
export interface Surfaces { l?: number[][]; s?: number[][]; w?: number[][]; f?: number[][]; p?: number[][] }
export const SURFACES: Record<string, Surfaces> = {
${rows.join('\n')}
};
`);
console.log(rows.length, 'models:', JSON.stringify(count));
