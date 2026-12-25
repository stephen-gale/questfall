// No invisible walls (Steve, 2026-12-25): walks every zone, city, dungeon and raid along everything that stops you, and lists each
// stretch where nothing you can see is near enough to be what did. What's seen is measured from the models themselves.
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import { appendFileSync, existsSync, writeFileSync } from 'fs';
import { CELL, ZONES, cellProps, collide, obstaclesNear, zone, zoneSeed } from '../../src/engine/world';
import { CITIES, seedFor, withCity, type Faction } from '../../src/engine/sides';
import { GIRTH } from '../../src/engine/girth';
import { PLAYER } from '../../src/engine/tuning';
import { modelOf } from '../../src/ui/world';

const STEP = 0.5, PX = 0.25, R = PLAYER.radius;
/** How far (m) from where you're stopped something must be seen; what counts: standing this high (m) or more, and not only over your head. */
const NEAR = 1.4, HIGH = 0.3, HEAD = 1.7;

await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
type Tri = [number, number, number, number, number, number, number, number, number];
const tris = new Map<string, Tri[]>();
/** A model's triangles as the game draws them, at size 1. */
async function load(kind: string) {
  if (tris.has(kind)) return;
  const out: Tri[] = [], m = modelOf(kind), file = `public/models/props/${m.file}.glb`; tris.set(kind, out);
  if (!existsSync(file)) { console.log('no model', kind, file); return; }
  let top = 0;
  for (const node of (await io.read(file)).getRoot().listNodes()) {
    const M = node.getWorldMatrix(), sq = m.squash ?? [1, 1, 1]; if (!node.getMesh()) continue;
    for (const prim of node.getMesh()!.listPrimitives()) {
      const P = prim.getAttribute('POSITION')!, I = prim.getIndices(), n = I ? I.getCount() : P.getCount();
      const v = (t: number) => { const p = P.getElement(I ? I.getScalar(t) : t, []); return [0, 1, 2].map(k => (M[k] * p[0] + M[4 + k] * p[1] + M[8 + k] * p[2] + M[12 + k]) * sq[k]); };
      for (let t = 0; t + 2 < n; t += 3) { const tri = [...v(t), ...v(t + 1), ...v(t + 2)] as Tri; top = Math.max(top, tri[1], tri[4], tri[7]); out.push(tri); }
    }
  }
  if (m.lift) for (const t of out) for (const k of [1, 4, 7]) t[k] = t[k] < top * m.lift.at ? t[k] * m.lift.by : t[k] + top * m.lift.at * (m.lift.by - 1);
}
/** The spots (from its middle, m) a piece of scenery is seen to stand on, at this size and turn. */
function footprint(p: { kind: string; scale: number; rot: number; sy?: number }, put: (x: number, z: number) => void) {
  const low = /_(rim|cliff)_/.test(p.kind) ? 0.02 : HIGH; // (a mesa's edge is seen by its kerb and the drop past it, a canyon's by its rock's foot)
  const c = Math.cos(p.rot) * p.scale, s = Math.sin(p.rot) * p.scale, h = p.scale * (p.sy ?? 1);
  for (const t of tris.get(p.kind)!) {
    const lo = Math.min(t[1], t[4], t[7]) * h, hi = Math.max(t[1], t[4], t[7]) * h; if (hi < low || lo > HEAD) continue;
    const q = [0, 3, 6].map(k => [t[k] * c + t[k + 2] * s, t[k + 2] * c - t[k] * s, t[k + 1] * h]);
    const n = Math.max(1, Math.ceil(Math.max(Math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1], q[1][2] - q[0][2]), Math.hypot(q[2][0] - q[0][0], q[2][1] - q[0][1], q[2][2] - q[0][2]), Math.hypot(q[2][0] - q[1][0], q[2][1] - q[1][1], q[2][2] - q[1][2])) / PX));
    for (let i = 0; i <= n; i++) for (let j = 0; j <= n - i; j++) {
      const a = i / n, b = j / n, y = q[0][2] + (q[1][2] - q[0][2]) * a + (q[2][2] - q[0][2]) * b;
      if (y >= low && y <= HEAD) put(q[0][0] + (q[1][0] - q[0][0]) * a + (q[2][0] - q[0][0]) * b, q[0][1] + (q[1][1] - q[0][1]) * a + (q[2][1] - q[0][1]) * b);
    }
  }
}

/** GIRTH=1: how far out each kind of wild scenery that walls ground off is seen to stand (m, at size 1), into src/engine/girth.ts. */
if (process.env.GIRTH) {
  const kinds = new Map<string, number[]>();
  for (const k of ZONES) {
    const seed = zoneSeed(7, k), z = zone(seed), dg = z.dungeons[0]; if (dg.dungeon) continue;
    for (let cx = dg.box.cx0; cx <= dg.box.cx1; cx++) for (let cz = dg.box.cz0; cz <= dg.box.cz1; cz++) if (!dg.open.has(`${cx},${cz}`)) for (const p of cellProps(seed, cx, cz)) if (!p.kind.startsWith('_')) { const n = p.kind.split('~')[0]; (kinds.get(n) ?? kinds.set(n, []).get(n)!).push(p.scale); }
  }
  const rows: string[] = [];
  for (const [kind, sizes] of [...kinds].sort((a, b) => (a[0] < b[0] ? -1 : 1))) {
    // (At the size it's mostly drawn, as a crown that hangs over your head at one is at your waist at another. All but a little of the way round it reaches at least this far.)
    await load(kind); const size = sizes.sort((a, b) => a - b)[sizes.length >> 1], far = new Array(16).fill(0);
    footprint({ kind, scale: size, rot: 0 }, (x, y) => { const a = Math.floor((Math.atan2(y, x) / Math.PI + 1) * 8) % 16; far[a] = Math.max(far[a], Math.hypot(x, y)); });
    if (process.env.GIRTH === kind) console.log(kind, size, far.map(d => d.toFixed(1)).join(' '));
    rows.push(`  ${kind}: ${+(far.sort((a, b) => a - b)[2] / size).toFixed(3)},`);
  }
  writeFileSync('src/engine/girth.ts', `/** How far out each kind of scenery round the wild zones' solid ground is seen to stand, at size 1 (m), from its middle, between a
 *  man's shins and his head. Measured from the models by \`GIRTH=1\` scripts/playtest/walls.ts: never edit by hand. */
export const GIRTH: Record<string, number> = {\n${rows.join('\n')}\n};\n`);
  process.exit(0);
}

if (process.env.PLAN) { // (a model's plan, 0.5 m a letter, north up: PLAN=kind SCALE=)
  const kind = process.env.PLAN, on = new Set<string>(); await load(kind); footprint({ kind, scale: +(process.env.SCALE ?? 1), rot: 0 }, (x, y) => on.add(`${Math.floor(x * 2)},${Math.floor(y * 2)}`));
  for (let j = -14; j < 14; j++) console.log(String(j / 2).padStart(5), Array.from({ length: 32 }, (_, i) => (on.has(`${i - 16},${j}`) ? '#' : i === 16 || j === 0 ? '+' : '.')).join(''));
  process.exit(0);
}
const places: { name: string; seed: number }[] = [];
for (const side of ['alliance', 'horde'] as Faction[]) {
  for (const c of CITIES[side]) places.push({ name: `${c}${side === 'horde' ? ' (horde)' : ''}`, seed: zoneSeed(withCity(seedFor(7, side), c), 'town') });
  for (const k of ZONES) places.push({ name: `${k}${side === 'horde' ? ' (horde)' : ''}`, seed: zoneSeed(seedFor(7, side), k) });
}
const want = process.env.Z?.split(','), [part, of] = (process.env.PART ?? '0/1').split('/').map(Number), OUT = process.env.OUT ?? '/tmp/walls.jsonl';
for (const [n, { name, seed }] of places.entries()) {
  if (want ? !want.includes(name) : n % of !== part) continue;
  const z = zone(seed), dg = z.dungeons[0], key = (x: number, y: number) => `${Math.floor(x / CELL)},${Math.floor(y / CELL)}`;
  // ---- where you can stand, walking out from where you land ----
  const at = (i: number, j: number) => i * 8192 + j + 4096 * 8193, free = new Set<number>(), stops = new Map<number, [number, number]>();
  const s0 = [Math.round(z.start.x / STEP), Math.round(z.start.z / STEP)], todo: [number, number][] = [[s0[0], s0[1]]]; free.add(at(s0[0], s0[1]));
  for (let q = 0; q < todo.length; q++) {
    const [i, j] = todo[q];
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const I = i + a, J = j + b, k = at(I, J); if (free.has(k) || stops.has(k)) continue;
      const v = { x: I * STEP, z: J * STEP }; collide(seed, v, R);
      if (Math.hypot(v.x - I * STEP, v.z - J * STEP) > 0.02) stops.set(k, [I, J]); else { free.add(k); todo.push([I, J]); }
    }
  }
  // ---- what's seen near where you're stopped ----
  const cells = new Set<string>(); for (const [i, j] of stops.values()) for (let a = -5; a <= 5; a++) for (let b = -5; b <= 5; b++) cells.add(`${Math.floor(i * STEP / CELL) + a},${Math.floor(j * STEP / CELL) + b}`);
  const props = [...cells].flatMap(c => cellProps(seed, ...(c.split(',').map(Number) as [number, number]))).filter(p => !p.kind.startsWith('_'));
  for (const k of new Set(props.map(p => p.kind))) await load(k);
  const seen = new Set<number>(), G = (x: number, y: number) => (Math.floor(x / PX) + 8192) * 16384 + Math.floor(y / PX) + 8192;
  for (const p of props) footprint(p, (x, y) => seen.add(G(p.x + x, p.z + y)));
  const m = Math.ceil(NEAR / PX), round: [number, number][] = []; for (let a = -m; a <= m; a++) for (let b = -m; b <= m; b++) if (Math.hypot(a, b) * PX <= NEAR) round.push([a, b]);
  const cliffs = props.filter(p => (GIRTH[p.kind.split('~')[0]] ?? 0) * p.scale > 1.5), bad: [number, number][] = []; let wet = 0;
  for (const [i, j] of stops.values()) {
    const x = i * STEP, y = j * STEP;
    if (round.some(([a, b]) => seen.has(G(x + a * PX, y + b * PX)))) continue;
    if (cliffs.some(p => Math.hypot(p.x - x, p.z - y) < GIRTH[p.kind.split('~')[0]] * p.scale)) continue; // (in under a cliff's face, which is only its skin)
    if (dg && [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]].some(([a, b]) => dg.lava.has(key(x + a, y + b)))) { wet++; continue; } // (deep water, lava or a drop)
    bad.push([x, y]);
  }
  // (In a town: which of its things reach further than they're seen to.)
  if (z.kind === 'town' && bad.length) {
    const by = new Map<string, number>();
    for (const [x, y] of bad) { const o = obstaclesNear(seed, x, y).sort((a, b) => Math.hypot(a.x - x, a.z - y) - a.r - Math.hypot(b.x - x, b.z - y) + b.r)[0]; if (!o) continue; const own = o.kind.startsWith('_') ? props.filter(p => !/lamp|floor|crate|barrel|sack|bucket/.test(p.kind)).sort((a, b) => Math.hypot(a.x - o.x, a.z - o.z) - Math.hypot(b.x - o.x, b.z - o.z))[0].kind + ' post' : o.kind, k = `${own} r ${o.r.toFixed(2)}`; by.set(k, (by.get(k) ?? 0) + 1); }
    console.log('  ', [...by].map(([k, c]) => `${k}: ${c}`).join('; '));
  }
  appendFileSync(OUT, JSON.stringify({ name, stops: stops.size, wet, bad: bad.length, share: +(bad.length / (stops.size || 1)).toFixed(3), at: bad }) + '\n');
  console.log(name, 'stops', stops.size, 'wet', wet, 'bad', bad.length, bad.slice(0, 6).join(' '));
}
