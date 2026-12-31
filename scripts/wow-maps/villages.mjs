// Lays out the villages of villages.txt, every house WoW has in them, into src/engine/villages.ts:
//   node scripts/wow-maps/villages.mjs [id ...]        (those named; the rest are kept as they are)
// Each house goes as near as it can to where WoW's lies from the middle, drawn in to our ground: walls LANE m apart, off the roads, the water, the
// town and the other landmarks, its door toward the middle but never so far round that it's lost from the camera (south).
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { execFile } from 'node:child_process';
import { createServer } from 'vite';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { getBounds } from '@gltf-transform/functions';
import { MeshoptDecoder } from 'meshoptimizer';
const LANE = 2.4, SMALL = 2.2, MOST = 26, LEAST = 0.8, TURN = 1.25, C = 4, only = process.argv.slice(2), OUT = 'src/engine/villages.ts';
const list = []; for (const l of readFileSync('scripts/wow-maps/villages.txt', 'utf8').split('\n')) {
  const [a, ...b] = l.trim().split(' '); if (!a || a === '#') continue;
  if (a === '=') list.push({ id: b[0], zone: b[1], kind: b[2], nth: +b[3], name: b.slice(4).join(' '), houses: [], small: [] });
  else if (a === '+') list.at(-1).core = b[0]; else if (a === '.') list.at(-1).small.push(b[0]); else list.at(-1).houses.push([a, +b[0] / 100, +b[1] / 100]);
}
const old = existsSync(OUT) ? Object.fromEntries([...readFileSync(OUT, 'utf8').matchAll(/^  (\w+): \{.*\},$/gm)].map(m => [m[1], m[0]])) : {};
if (!process.env.PART) { // (four at once: each takes some seconds)
  const todo = list.filter(v => !only.length || only.includes(v.id)).map(v => v.id), N = 4;
  await Promise.all(Array.from({ length: N }, (_, i) => new Promise((ok, no) => { const mine = todo.filter((_, j) => j % N === i); if (!mine.length) return ok(); execFile('node', [process.argv[1], ...mine], { env: { ...process.env, PART: '1' }, maxBuffer: 1e8 }, (e, out, err) => { if (e) return no(new Error(err)); for (const l of out.split('\n')) { const m = l.match(/^  (\w+): \{.*\},$/); if (m) old[m[1]] = l; else if (l) console.log(l); } ok(); }); })));
  writeFileSync(OUT, `/** The villages with every house WoW has in them (Steve 2026-12-30), laid out by scripts/wow-maps/villages.mjs from villages.txt there: never edit
 *  by hand. \`at\` is the zone, the kind of landmark and which of that kind there it is; a piece is its model, how far east and south of the
 *  middle (m), its turn from the south and its size. Those at \`<zone>/outpost/<n>\` are the lone buildings, camps, caves and islands of outposts.txt (outposts.mjs):
 *  a \`spot\` (cells) is one with no name in WoW, so it's on no list of places. */
export interface Village { r: number; at: string; spot?: [number, number]; pieces: [model: string, x: number, z: number, turn: number, scale: number][] }
export const VILLAGES: Record<string, Village> = {\n${[...list.map(v => old[v.id]).filter(Boolean), ...Object.values(old).filter(l => l.includes('/outpost/'))].join('\n')}\n};\n`);
  process.exit(0);
}
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }), boxes = {};
const box = async k => boxes[k] ??= await io.read(`public/models/props/${k}.glb`).then(d => { const b = getBounds(d.getRoot().listScenes()[0]); return [b.min[0], b.max[0], b.min[2], b.max[2]]; });
for (const v of list) for (const k of [v.core, ...v.houses.map(h => h[0]), ...v.small]) if (k && only.includes(v.id)) await box(k);
const vite = await createServer({ server: { middlewareMode: true }, appType: 'custom', logLevel: 'error', optimizeDeps: { noDiscovery: true } });
const { mapFor } = await vite.ssrLoadModule('/src/engine/maps/pact.ts'), { layMap } = await vite.ssrLoadModule('/src/engine/maps/index.ts'), { zoneSeed } = await vite.ssrLoadModule('/src/engine/world.ts'), { markRadius } = await vite.ssrLoadModule('/src/engine/landmarks.ts');

/** A box's corners and edges sampled a metre apart, turned and set down. */
const spots = (b, q) => { const out = [], c = Math.cos(q.t), s = Math.sin(q.t), nx = Math.max(1, Math.ceil((b[1] - b[0]) / 1.2)), nz = Math.max(1, Math.ceil((b[3] - b[2]) / 1.2)); for (let i = 0; i <= nx; i++) for (let j = 0; j <= nz; j++) { const x = (b[0] + (b[1] - b[0]) * i / nx) * q.k, z = (b[2] + (b[3] - b[2]) * j / nz) * q.k; out.push([q.x + x * c + z * s, q.z - x * s + z * c]); } return out; };
/** How far a point stands outside a box (m; less than nothing: inside). */
const off = (b, q, x, z) => { const c = Math.cos(q.t), s = Math.sin(q.t), dx = x - q.x, dz = z - q.z, X = dx * c - dz * s, Z = dx * s + dz * c, u = Math.max(b[0] * q.k - X, X - b[1] * q.k), v = Math.max(b[2] * q.k - Z, Z - b[3] * q.k); return u > 0 && v > 0 ? Math.hypot(u, v) : Math.max(u, v); };
const gap = (a, p, b, q) => { const ra = Math.hypot(a[1] - a[0], a[3] - a[2]) / 2 * p.k + 1.5, rb = Math.hypot(b[1] - b[0], b[3] - b[2]) / 2 * q.k + 1.5; if (Math.hypot(p.x - q.x, p.z - q.z) > ra + rb + 4) return 9; let m = 9; for (const [x, z] of spots(a, p)) m = Math.min(m, off(b, q, x, z)); for (const [x, z] of spots(b, q)) m = Math.min(m, off(a, p, x, z)); return m; };

function lay(v) {
  // (Ambermill and its like are a town to one side: laid out as the other finds it.)
  const whose = ['alliance', 'horde'].filter(s => { let n = -1; return mapFor(v.zone, s).marks.find(m => m[1] === v.kind && ++n === v.nth)?.[0] === v.name; }), M = mapFor(v.zone, whose[0] ?? 'alliance'), at = M.marks.find(m => m[0] === v.name);
  const sides = whose.map(s => layMap(mapFor(v.zone, s), zoneSeed(1, v.zone), markRadius, undefined, v.zone)); if (!sides.length) throw new Error(`${v.id}: ${at?.[0]} isn't ${v.name}`);
  const mx = (at[2] - M.w / 2) * C, mz = (at[3] - M.h / 2) * C, cell = (x, z) => `${Math.floor((x + mx) / C)},${Math.floor((z + mz) / C)}`;
  const seen = {}, others = M.marks.filter(m => m !== at && m[1]).map(m => ({ x: (m[2] - M.w / 2) * C - mx, z: (m[3] - M.h / 2) * C - mz, r: markRadius(m[1], v.zone, (seen[m[1]] = (seen[m[1]] ?? -1) + 1)) }));
  const towns = sides.flatMap(L => [L.yard, ...(L.rival ? [L.rival.yard] : [])]).map(t => ({ x: t.x - mx, z: t.z - mz })), lair = { x: sides[0].lair.x - mx, z: sides[0].lair.z - mz };
  /** What's wrong with a spot of the ground: a road, water, another's place. */
  const bad = (x, z) => { const k = cell(x, z); let c = 0; if (sides.some(L => L.road.has(k))) c += 1.4; if (sides[0].water.has(k)) c += 1.4; if (sides.some(L => L.deck.has(k) || L.skirt.has(k))) c += 5; if (sides[0].deep.has(k)) c += 2; for (const o of others) { const d = Math.hypot(o.x - x, o.z - z); if (d < o.r + 1) c += 4; } if (Math.hypot(lair.x - x, lair.z - z) < 14) c += 4; for (const t of towns) if (Math.abs(t.x - x) < 30 && Math.abs(t.z - z) < 30) c += 4; return c; };
  let seed = [...v.id].reduce((a, c) => a * 31 + c.charCodeAt(0) >>> 0, 7); const rnd = () => ((seed = Math.imul(seed ^ seed >>> 15, seed | 1), seed ^= seed + Math.imul(seed ^ seed >>> 7, seed | 61), (seed ^ seed >>> 14) >>> 0) / 4294967296);
  const need = k => v.houses.reduce((a, [m]) => { const b = boxes[m]; return a + ((b[1] - b[0]) * k + LANE) * ((b[3] - b[2]) * k + LANE); }, v.core ? (boxes[v.core][1] - boxes[v.core][0] + LANE) * (boxes[v.core][3] - boxes[v.core][2] + LANE) : 40);
  // (The biggest a little smaller, all alike, so they come within a walk of each other.)
  let k = 1; while (k > LEAST && need(k) > 1150) k -= 0.04; const area = need(k);
  const face = (x, z) => { let t = Math.atan2(-x, -z); if (Math.abs(t) > Math.PI - 0.5) t = 0; return Math.max(-TURN, Math.min(TURN, t)); };
  let best = null;
  for (let R = Math.max(12, Math.min(MOST, Math.floor(Math.sqrt(area * 1.15 / Math.PI)))); R <= MOST; R++) {
    for (let go = 0; go < 3; go++) {
      const far = (R - 4) * (v.houses.length < 9 ? 0.7 : 1); // (a few stand closer, or it's no village)
      const core = v.core ? { x: 0, z: -1, t: 0, k: 1 } : null, green = core ? 0 : 3.4;
      const P = v.houses.map(([m, e, s]) => { const a = go ? (rnd() - 0.5) * 0.5 : 0, x = (e * Math.cos(a) - s * Math.sin(a)) * far, z = (e * Math.sin(a) + s * Math.cos(a)) * far; return { m, x, z, t: face(x, z), k, X: x, Z: z }; });
      const cost = (i, p) => {
        const b = boxes[p.m]; let c = 0.012 * Math.hypot(p.x - p.X, p.z - p.Z);
        for (const [x, z] of spots(b, p)) { const d = Math.hypot(x, z); if (d > R - 0.6) c += (d - R + 0.6) * 1.2; if (d < green) c += green - d; c += bad(x, z) * 0.35; }
        if (core) { const g = gap(b, p, boxes[v.core], core); if (g < LANE) c += (LANE - g) * 4; if (Math.abs(p.x) < 5 && p.z > 0 && p.z < boxes[v.core][3] + 5) c += 1.5; }
        for (let j = 0; j < P.length; j++) if (j !== i) { const g = gap(b, p, boxes[P[j].m], P[j]); if (g < LANE) c += (LANE - g) * 4; }
        return c;
      };
      const costs = P.map((p, i) => cost(i, p));
      const STEPS = 260 * P.length; for (let s = 0; s < STEPS; s++) {
        const i = Math.floor(rnd() * P.length), was = P[i], heat = 1 - s / STEPS, w = 0.4 + 7 * heat * rnd(), a = rnd() * 6.283, now = { ...was, x: was.x + Math.cos(a) * w, z: was.z + Math.sin(a) * w };
        if (rnd() < 0.06) { now.x = (rnd() - 0.5) * 2 * R; now.z = (rnd() - 0.5) * 2 * R; }
        now.t = face(now.x, now.z) + (rnd() - 0.5) * 0.3;
        const a0 = cost(i, was), b0 = cost(i, now); if (b0 < a0 || rnd() < Math.exp((a0 - b0) / (0.25 * heat + 0.002))) P[i] = now;
      }
      const total = P.reduce((c, p, i) => c + cost(i, p) - 0.012 * Math.hypot(p.x - p.X, p.z - p.Z), 0);
      if (!best || total < best.total - 0.4) best = { R, P, core, total };
      if (total < 0.5) break;
    }
    if (best.total < 0.5) break;
  }
  const { R, P, core } = best, put = [...(core ? [{ m: v.core, ...core }] : []), ...P];
  for (const m of v.small) { let b = null; for (let t = 0; t < 500; t++) { const a = rnd() * 6.283, d = (put.length && m.match(/nhfire|spit|well|fount|totem|hanger|dwfire/) && !core ? t * 0.02 : 4 + rnd() * (R - 5)), p = { m, x: Math.cos(a) * d, z: Math.sin(a) * d, k: 1 }; p.t = face(p.x, p.z); const g = Math.min(...put.map(q => gap(boxes[m], p, boxes[q.m], q))), c = Math.max(0, SMALL + (/fire|spit/.test(m) ? 1.4 : 0) - g) * 5 + spots(boxes[m], p).reduce((s, [x, z]) => s + bad(x, z) + (Math.hypot(x, z) > R ? 2 : 0), 0) + d * 0.01; if (!b || c < b.c) b = { ...p, c }; } if (b.c < 0.35) put.push(b); }
  console.log(v.id.padEnd(16), `r ${R}`, `${P.length} houses`, `x${k.toFixed(2)}`, best.total > 0.5 ? `STRAYS ${best.total.toFixed(1)}` : '');
  const n1 = x => +x.toFixed(1), n2 = x => +x.toFixed(2);
  return `  ${v.id}: { r: ${R}, at: '${v.zone}/${v.kind}/${v.nth}', pieces: [${put.map(p => `['${p.m}', ${n1(p.x)}, ${n1(p.z)}, ${n2(p.t)}, ${n2(p.k)}]`).join(', ')}] },`;
}
for (const v of list) if (only.includes(v.id)) console.log(lay(v));
await vite.close(); process.exit(0);
