// Lays out the lone buildings, small camps, caves and islands of outposts.txt into src/engine/villages.ts, the named ones among their zone's marks too:
//   node scripts/wow-maps/outposts.mjs [zone ...]        (those zones' only; the rest are kept as they are)
// Each stands where WoW has it, or on the nearest ground clear of the roads, the towns, the lair, the bridges, deep water and the other landmarks. It says which had to move, and how far.
import { readFileSync, writeFileSync } from 'node:fs';
import { createServer } from 'vite';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { getBounds } from '@gltf-transform/functions';
import { MeshoptDecoder } from 'meshoptimizer';
const C = 4, LANE = 1.8, FAR = 16, OUT = 'src/engine/villages.ts', only = process.argv.slice(2), FILES = ['data', 'outland', 'northrend', 'newlands'].map(f => `src/engine/maps/${f}.ts`);
/** Landmarks named at one spot of wide ground, which an outpost may stand on: a lake, a field, a plain. */
const CAVE = /cave|titandoor|skulltunnel|slabden|goodden/, WIDE = /^(tarpit|waterhole)$/;
const Z = {}; let z; for (const l of readFileSync('scripts/wow-maps/outposts.txt', 'utf8').split('\n')) {
  if (l[0] === '@') { z = Z[l.slice(1).trim()] ??= []; continue; } const m = /^([\d.]+),([\d.]+) (~?)(.+?) \| (.+)$/.exec(l); if (!m) continue;
  z.push({ x: +m[1], y: +m[2], lone: !!m[3], name: m[4], pieces: m[5].split(' ').map(w => { const [k, at] = w.split('@'), [n, s] = k.split('*'), [e, t] = (at ?? '0,0').split(',').map(Number); return { m: n[0] === '=' ? n.slice(1) : `lm_${n}`, k: +(s ?? 1), x: e, z: t }; }) });
}
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }), boxes = {};
const box = async k => boxes[k] ??= await io.read(`public/models/props/${k}.glb`).then(d => { const b = getBounds(d.getRoot().listScenes()[0]); return [b.min[0], b.max[0], b.min[2], b.max[2]]; });
const vite = await createServer({ server: { middlewareMode: true }, appType: 'custom', logLevel: 'error', optimizeDeps: { noDiscovery: true } });
const load = f => vite.ssrLoadModule(`/src/engine/${f}.ts`), { VILLAGES } = await load('villages'), { MAPS, layMap } = await load('maps/index'), { mapFor } = await load('maps/pact'), { zoneSeed } = await load('world'), { markRadius } = await load('landmarks'), { sizeOf } = await load('town');
const ids = Object.fromEntries(Object.entries(VILLAGES).filter(([, v]) => v.at.includes('/outpost/')).map(([id, v]) => [id, v]));
for (const [id, v] of Object.entries(ids)) if (!only.length || only.includes(v.at.split('/')[0])) { delete ids[id]; delete VILLAGES[id]; }
const lines = [...readFileSync(OUT, 'utf8').matchAll(/^  (\w+): \{.*\},$/gm)].filter(m => VILLAGES[m[1]] && !m[0].includes('/outpost/')).map(m => m[0]), kept = [...readFileSync(OUT, 'utf8').matchAll(/^  (\w+): \{.*\},$/gm)].filter(m => ids[m[1]]).map(m => m[0]), text = FILES.map(f => readFileSync(f, 'utf8')), done = [];
const n1 = x => +x.toFixed(1), n2 = x => +x.toFixed(2);
for (const [zone, posts] of Object.entries(Z)) {
  if (only.length && !only.includes(zone)) continue;
  const names = new Set(posts.filter(p => !p.lone).map(p => p.name)), strip = M => ({ ...M, marks: M.marks.filter(m => m[1] !== 'outpost') }), sides = ['alliance', 'horde'].map(s => strip(mapFor(zone, s))), M = sides[0], W = M.w, H = M.h, open_ = posts.filter(p => !CAVE.test(p.pieces[0].m)), keys = open_.map((p, i) => { VILLAGES[`~${i}`] = { r: 5, at: `${zone}/outpost/~${i}`, spot: [p.x, p.y], pieces: [] }; return `~${i}`; });
  // (Laid out with room kept at WoW's own spot for each, so no road of ours is drawn over it.)
  const L = sides.map(m => layMap(m, zoneSeed(1, zone), (k, z, n) => k === 'outpost' ? 5 + 4 * (open_[n].pieces.length - 1) : markRadius(k, z, n), undefined, zone)); for (const k of keys) delete VILLAGES[k];
  const has = (set, x, y) => set.has(`${x + L[0].box.cx0},${y + L[0].box.cz0}`), m2 = ([x, y]) => [(x - W / 2) * C, (y - H / 2) * C];
  const taken = sides.flatMap(m => { const seen = {}; return m.marks.filter(q => q[1]).map(q => { const nth = seen[q[1]] = (seen[q[1]] ?? -1) + 1; const [x, z] = m2([q[2], q[3]]); return { x, z, r: WIDE.test(q[1]) ? 4 : markRadius(q[1], zone, nth), name: q[0] }; }); });
  const towns = sides.flatMap((m, i) => [[L[i].yard, m.sett], ...(L[i].rival ? [[L[i].rival.yard, m.rival.name]] : [])].map(([t, n]) => ({ x: t.x, z: t.z, w: sizeOf(n).wide / 2, d: sizeOf(n).deep / 2 })));
  posts.sort((a, b) => a.lone - b.lone); let nth = 0;
  for (const p of posts) {
    // Its pieces: spread till there's a lane between them, then their middle found.
    const P = p.pieces; for (const q of P) { q.b = await box(q.m); q.t = P.length > 1 && Math.hypot(q.x, q.z) > 2 && !/cave|tent|yurt/.test(q.m) ? Math.max(-0.5, Math.min(0.5, -q.x * 0.06)) : 0; }
    const rect = q => [q.x + q.b[0] * q.k, q.x + q.b[1] * q.k, q.z + q.b[2] * q.k, q.z + q.b[3] * q.k];
    for (let n = 0; n < 200; n++) { let moved = false; for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) {
      const a = rect(P[i]), b = rect(P[j]), ox = Math.min(a[1], b[1]) - Math.max(a[0], b[0]) + LANE, oz = Math.min(a[3], b[3]) - Math.max(a[2], b[2]) + LANE; if (ox <= 0.01 || oz <= 0.01) continue; moved = true;
      const dx = P[j].x - P[i].x, dz = P[j].z - P[i].z, across = Math.abs(dx) / (Math.abs(dz) + 0.01) > 0.6; if (across) { P[j].x += Math.sign(dx || 1) * ox / 2; P[i].x -= Math.sign(dx || 1) * ox / 2; } else { P[j].z += Math.sign(dz || 1) * oz / 2; P[i].z -= Math.sign(dz || 1) * oz / 2; } } if (!moved) break; }
    const R0 = P.map(rect), cx = (Math.min(...R0.map(r => r[0])) + Math.max(...R0.map(r => r[1]))) / 2, cz = (Math.min(...R0.map(r => r[2])) + Math.max(...R0.map(r => r[3]))) / 2; for (const q of P) { q.x -= cx; q.z -= cz; }
    const R = Math.max(5, Math.ceil(Math.max(...P.flatMap(q => { const r = rect(q); return [[r[0], r[2]], [r[0], r[3]], [r[1], r[2]], [r[1], r[3]]].map(([x, z]) => Math.hypot(x, z)); })) * 0.94 + 0.6)), cave = CAVE.test(P[0].m), c = R / C;
    let best = null;
    for (let j = -FAR * 2; j <= FAR * 2; j++) for (let i = -FAR * 2; i <= FAR * 2; i++) {
      const x = p.x + i / 2, y = p.y + j / 2, off = Math.hypot(i, j) / 2; if (off > FAR || x < c + 2.2 || y < c + 2.2 || x > W - c - 2.2 || y > H - c - 2.2 || (best && off > best.cost)) continue;
      const [mx, mz] = m2([x, y]); if (taken.some(o => Math.hypot(o.x - mx, o.z - mz) < o.r + R + 0.5) || towns.some(t => Math.abs(t.x - mx) < t.w + R + 5 && Math.abs(t.z - mz) < t.d + R + 5) || L.some(l => Math.hypot(l.lair.x - mx, l.lair.z - mz) < R + 17)) continue;
      let cost = off, n = 0, rock = 0, wet = 0, bad = false, back = 0;
      for (let v = Math.floor(y - c - 1.6); !bad && v <= y + c + 1.6; v++) for (let u = Math.floor(x - c - 1.6); u <= x + c + 1.6; u++) {
        const d = Math.hypot(u + 0.5 - x, v + 0.5 - y); if (d > c + 1.5) continue;
        if (d < c + 0.9 && L.some(l => has(l.road, u, v) || has(l.deck, u, v))) { bad = true; break; } if (d > c + 0.3) continue;
        n++; if (has(L[0].deep, u, v)) wet += 2.5; else if (has(L[0].lava, u, v)) wet += 4; else if (has(L[0].water, u, v)) wet++; else if (!has(L[0].open, u, v) && !has(L[0].woods, u, v)) { rock++; if (v + 0.5 < y) back++; }
      }
      if (bad) continue; cost += wet / n * 11 + (cave ? (rock - back) / n * 6 - back / n * 3 + 1.5 : rock / n * 4.5);
      if (!best || cost < best.cost) best = { x, y, cost, off, rock: rock / n, wet: wet / n };
    }
    if (!best) { console.log(`NO ROOM   ${zone} ${p.name}`); continue; }
    const at = [n1(best.x), n1(best.y)], [mx, mz] = m2(at); taken.push({ x: mx, z: mz, r: R, name: p.name });
    const id = `${zone}_o${nth}`; done.push(`  ${id}: { r: ${R}, at: '${zone}/outpost/${nth++}',${p.lone ? ` spot: [${at}],` : ''} pieces: [${P.map(q => `['${q.m}', ${n1(q.x)}, ${n1(q.z)}, ${n2(q.t)}, ${q.k}]`).join(', ')}] },`); if (!p.lone) p.at = at;
    if (best.off > 2.6 || best.rock > 0.7 || best.wet > 0.4) console.log(`${best.off.toFixed(1).padStart(5)} cells ${zone} ${p.name} r ${R} rock ${best.rock.toFixed(2)} wet ${best.wet.toFixed(2)} beside ${taken.slice(0, -1).map(o => [Math.hypot(o.x - (p.x - W / 2) * C, o.z - (p.y - H / 2) * C) / C, o.name]).sort((a, b) => a[0] - b[0])[0]?.[1]}`);
  }
  for (const [i, t] of text.entries()) { const m = new RegExp(`^  '?${zone}'?: \\{\\n[\\s\\S]*?^    marks: (.*),$`, 'm').exec(t); if (!m || m[0].includes('\n  },')) continue; const marks = JSON.parse(m[1]).filter(q => q[1] !== 'outpost' && !(names.has(q[0]) && !q[1])).concat(posts.filter(p => p.at).map(p => [p.name, 'outpost', ...p.at])), a = m.index + m[0].length - m[1].length - 1; text[i] = t.slice(0, a) + JSON.stringify(marks) + t.slice(a + m[1].length); }
}
FILES.forEach((f, i) => writeFileSync(f, text[i]));
const was = readFileSync(OUT, 'utf8'), head = was.slice(0, was.indexOf('Record<string, Village> = {') + 27);
writeFileSync(OUT, `${head}\n${[...lines, ...kept, ...done].join('\n')}\n};\n`); console.log(`${done.length} laid out`);
await vite.close(); process.exit(0);
