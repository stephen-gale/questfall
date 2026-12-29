// Stands every boss of dungeonbosses.txt in his room, in the maps' data as it stands (`bosses`, the last at the lair):
//   node scripts/wow-maps/bosses.mjs [zone ...]
// and writes the list in docs/dungeon-bosses.md again.
// Each goes to the open ground nearest WoW's spot for him (spots.txt), or, where it has none, the middle of the room he's named for, clear of what's solid and of the others by APART m.
import { readFileSync, writeFileSync } from 'node:fs';
import { createServer } from 'vite';
const APART = 20, FILES = ['data', 'outland', 'northrend'].map(f => `src/engine/maps/${f}.ts`), only = process.argv.slice(2);
const want = {}; let z;
for (const l of readFileSync('scripts/wow-maps/dungeonbosses.txt', 'utf8').split('\n')) {
  if (l[0] === '@') want[z = l.slice(1).trim()] = { at: [], last: null };
  else if (l.startsWith('last ')) want[z].last = l.slice(5).trim();
  else { const m = l.match(/^(\w+) (.+?)(?: \+(-?[\d.]+),(-?[\d.]+))?$/); if (m && l[0] !== '#') want[z].at.push([m[1], m[2], +(m[3] ?? 0), +(m[4] ?? 0)]); }
}
// Where WoW has them (spots.txt, by spots.py), in the maps' cells (laid.json, by redun.py): a boss it has a spot for stands there, and his place only says which room that is.
const laid = JSON.parse(readFileSync('scripts/wow-maps/laid.json', 'utf8')), spots = {};
for (const l of readFileSync('scripts/wow-maps/spots.txt', 'utf8').split('\n')) {
  if (l[0] === '@') spots[z = l.slice(1).trim()] = {};
  else if (l.startsWith('b ') && laid[z]) { const [, id, at] = l.split(' '), [u, v] = at.split(',').map(Number), [S, x0, y0] = laid[z]; spots[z][id] = [(u - x0) * S + 14, (v - y0) * S + 14]; }
}
const text = Object.fromEntries(FILES.map(f => [f, readFileSync(f, 'utf8')]));
/** Where a zone's entry starts and ends in its file. */
const entry = k => { for (const f of FILES) { const m = text[f].match(new RegExp(`^  '?${k}'?: \\{$`, 'm')); if (m) return [f, m.index, text[f].indexOf('\n  },', m.index)]; } throw new Error(`no zone ${k}`); };
const zones = Object.keys(want).filter(k => !only.length || only.includes(k));
// (Laid out as they are without their bosses, or they'd make their own room.)
for (const k of zones) { const [f, a, b] = entry(k); text[f] = text[f].slice(0, a) + text[f].slice(a, b).replace(/\n    bosses: .*/, '') + text[f].slice(b); }
for (const f of FILES) writeFileSync(f, text[f]);
const vite = await createServer({ server: { middlewareMode: true }, appType: 'custom', logLevel: 'error', optimizeDeps: { noDiscovery: true } });
const { MAPS } = await vite.ssrLoadModule('/src/engine/maps/index.ts'), { zone, zoneSeed, standable, cellProps, CELL } = await vite.ssrLoadModule('/src/engine/world.ts'), { ENEMIES } = await vite.ssrLoadModule('/src/engine/tuning.ts'), { GUARDIANS } = await vite.ssrLoadModule('/src/engine/guardians.ts');
/** Whether nothing solid is within r m of p (a big set piece reaches cells away from its own). */
const clear = (seed, p, r) => { const cx = Math.floor(p.x / CELL), cz = Math.floor(p.z / CELL); for (let i = -4; i <= 4; i++) for (let j = -4; j <= 4; j++) for (const q of cellProps(seed, cx + i, cz + j)) if (q.r > 0 && Math.hypot(q.x - p.x, q.z - p.z) < q.r + r) return false; return true; };
for (const k of zones) {
  const { at, last } = want[k], map = MAPS[k], Z = zone(zoneSeed(7, k)), lair = Z.lairs[k], [mx, my] = map.lair, taken = [lair], out = [], seed = zoneSeed(7, k);
  const toWorld = (x, y) => ({ x: lair.x + (x - mx) * 4, z: lair.z + (y - my) * 4 });
  for (const [id, place, dx, dy] of at) {
    const m = map.marks.find(q => q[0] === place), [px, py] = spots[k]?.[id] ?? (m ? [m[2] + dx, m[3] + dy] : place.split(',').map(Number));
    if (Number.isNaN(px + py)) throw new Error(`${k}: no place ${place}`);
    const r = (ENEMIES[id]?.radius ?? 1) + 1.2; let best = null;
    for (let i = 0; i <= 24 && !best; i++) for (let a = 0; a < Math.max(1, i * 4) && !best; a++) {
      const x = Math.round((px + Math.sin(a / Math.max(1, i * 4) * 6.283) * i * 0.5) * 2) / 2, y = Math.round((py + Math.cos(a / Math.max(1, i * 4) * 6.283) * i * 0.5) * 2) / 2, p = toWorld(x, y);
      // (Two who fight for their sides may share a spot: nobody meets both.)
      if (taken.some(q => !(q.fights && GUARDIANS[id].fights && q.fights !== GUARDIANS[id].fights) && Math.hypot(q.x - p.x, q.z - p.z) < APART) || Math.hypot(Z.flight.land.x - p.x, Z.flight.land.z - p.z) < 30) continue;
      if ([0, 1, 2, 3, 4, 5, 6, 7].every(n => standable(Z, { x: p.x + Math.sin(n * 0.785) * r, z: p.z + Math.cos(n * 0.785) * r })) && standable(Z, p) && clear(seed, p, r)) best = [x, y, p];
    }
    if (!best) throw new Error(`${k}: nowhere to stand ${id} by ${place}`);
    taken.push({ ...best[2], fights: GUARDIANS[id].fights }); out.push([id, best[0], best[1]]);
    if (Math.hypot(best[0] - px, best[1] - py) > 4) console.log(k, id, `stands ${Math.hypot(best[0] - px, best[1] - py).toFixed(1)} cells from ${spots[k]?.[id] ? "WoW's spot" : `the middle of ${place}`}`);
  }
  out.push([last, mx, my]);
  const [f, a, b] = entry(k), e = text[f].slice(a, b).replace(/\n    lair: .*/, l => `${l}\n    bosses: ${JSON.stringify(out)},`);
  text[f] = text[f].slice(0, a) + e + text[f].slice(b); console.log(k, out.map(o => o.join(' ')).join(', '));
}
for (const f of FILES) writeFileSync(f, text[f]);
// The list, for reading: every boss with the body he stands on, where, and what he does; and who's left out, and why.
{
  const { ENEMY_NAMES } = await vite.ssrLoadModule('/src/engine/tuning.ts'), { BIOME_LABEL } = await vite.ssrLoadModule('/src/engine/names.ts');
  const DOC = 'docs/dungeon-bosses.md', MARK = '<!-- The list (scripts/wow-maps/bosses.mjs writes it) -->', rows = readFileSync('scripts/wow-maps/dungeonbosses.txt', 'utf8').split('\n@').slice(1).map(part => {
    const [k, ...lines] = part.trim().split('\n');
    return `### ${BIOME_LABEL[k]}\n\n| Boss | Stands on | Where | Moves |\n|---|---|---|---|\n${lines.filter(l => l && !l.startsWith('- ')).map(l => {
      const last = l.startsWith('last '), id = l.split(' ')[last ? 1 : 0], g = GUARDIANS[id];
      return `| ${ENEMY_NAMES[id]}${last ? ' (the last)' : ''} | ${ENEMY_NAMES[g.base]} | ${last ? 'the lair' : l.slice(id.length + 1).replace(/ \+.*/, '')} | ${g.moves.map(m => m.name).join(', ')} |`;
    }).join('\n')}${lines.filter(l => l.startsWith('- ')).map(l => `\n\nLeft out: ${l.slice(2)}`).join('')}\n`;
  });
  writeFileSync(DOC, `${readFileSync(DOC, 'utf8').split(MARK)[0]}${MARK}\n\n${rows.join('\n')}`);
}
await vite.close();
