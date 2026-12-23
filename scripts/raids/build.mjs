// The raids' maps, drawn from our own plans (raids.mjs) on to the game's 4 m cells -> src/engine/maps/raids.ts:
//   node scripts/raids/build.mjs          (`--show` prints each map too)
// Unlike the zones of scripts/wow-maps, these are Questfall's own designs, traced from nothing.
import { writeFileSync } from 'node:fs';
import { RAIDS } from './raids.mjs';

const inside = (s, x, y) => {
  const [kind, cx, cy, a, b] = s;
  if (kind === 'way') { // (a way between points, `cx` cells wide)
    const pts = s.slice(2);
    return pts.slice(1).some(([x1, y1], k) => { const [x0, y0] = pts[k], dx = x1 - x0, dy = y1 - y0, t = Math.max(0, Math.min(1, ((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy))); return Math.hypot(x - x0 - dx * t, y - y0 - dy * t) <= cx / 2; });
  }
  if (kind === 'ring') { const d = Math.hypot(x - cx, y - cy); return d >= a && d <= b; }
  return kind === 'round' ? ((x - cx) / a) ** 2 + ((y - cy) / b) ** 2 <= 1 : Math.abs(x - cx) <= a && Math.abs(y - cy) <= b;
};
const runs = row => row.replace(/(.)\1+/g, (m, c) => m.length + c);

const out = [];
for (const [key, r] of Object.entries(RAIDS)) {
  // (Each shape over the ones before it: a floor laid over lava is a bridge, lava laid over a floor a pool.)
  const g = Array.from({ length: r.h }, (_, y) => Array.from({ length: r.w }, (_, x) => {
    let c = '#';
    for (const [letter, ...s] of r.ground) if (inside(s, x + 0.5, y + 0.5)) c = letter;
    return x < 2 || y < 2 || x >= r.w - 2 || y >= r.h - 2 ? '#' : c;
  }));
  const stands = [...r.pockets.flatMap(([mob, , , spots]) => spots.map(p => [mob, ...p])), ...r.captains, ...r.chests.map(p => ['chest', ...p]), ...r.marks.map(([n, , ...p]) => [n, ...p]), ['camp', ...r.settle], ['lair', ...r.lair]];
  const off = stands.filter(([, x, y]) => g[y][x] !== '.'); if (off.length) throw new Error(`${key}: not on its floor: ${off.map(([n, x, y]) => `${n} ${x},${y} (${g[y][x]})`).join('; ')}`);
  if (process.argv.includes('--show')) console.log(g.filter((_, y) => y % 2 === 0).map(l => l.join('')).join('\n'));
  const { ground: _, ...rest } = r;
  out.push(`  ${key}: {\n${Object.entries({ ...rest, dungeon: true, exits: [], rows: g.map(l => runs(l.join(''))).join('|') }).map(([k, v]) => `    ${k}: ${JSON.stringify(v)},`).join('\n')}\n  },`);
}
writeFileSync(new URL('../../src/engine/maps/raids.ts', import.meta.url), `// The raids' maps, our own designs: written by scripts/raids/build.mjs from raids.mjs, never by hand (docs/raids.md).
import type { ZoneMap } from './types';

export type RaidId = ${Object.keys(RAIDS).map(k => `'${k}'`).join(' | ')};

export const RAIDS: Record<RaidId, ZoneMap> = {
${out.join('\n')}
};
`);
