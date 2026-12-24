// Every zone walked on foot by the arrow's way with nothing in it: to every camp, landmark, chest spot, lair, pass.
import { zone, D, standable } from './lib';
import { ZONES, zoneSeed, collide } from '../../src/engine/world';
import { route, detour, along, wayRound } from '../../src/engine/nav';
import { chestSpots } from '../../src/engine/chests';
import { PLAYER, TICK } from '../../src/engine/tuning';
import { appendFileSync } from 'fs';
const [part, of] = (process.env.PART ?? '0/1').split('/').map(Number), ZN = process.env.Z ? process.env.Z.split(',') : ZONES as string[], out = process.env.OUT ?? '/tmp/walk.jsonl';
ZN.forEach((k, i) => {
  if (i % of !== part) return;
  const row: any = { k, bad: [] };
  try {
    const seed = zoneSeed(7, k as any), z = zone(seed); let p = { ...z.flight.land };
    const goals = [...z.camps.map(c => ({ n: 'camp ' + c.id + ' ' + c.enemies[0], x: c.x, z: c.z })), ...(z.marks ?? []).map(m => ({ n: 'mark ' + m.kind, x: m.x, z: m.z, r: m.r + 3 })), ...chestSpots(seed).map((c, n) => ({ n: 'chest ' + n, ...c })), ...Object.entries(z.lairs).map(([n, v]) => ({ n: 'lair ' + n, ...v! })), ...(z.exits ?? []).map(e => ({ n: 'pass ' + e.to, x: e.land.x, z: e.land.z }))] as any[];
    for (const g of goals) if (g.n.startsWith('camp')) collide(seed, g, PLAYER.radius); // (as its mobs are kept out of the rock)
    row.goals = goals.length; let left = [...goals], walked = 0; const step = PLAYER.speed * TICK * 2;
    while (left.length) {
      left.sort((a, b) => D(a, p) - D(b, p)); const g = left.shift()!, near = g.r ?? 2, from = { ...p };
      if (D(p, g) <= near) continue;
      const r = route(z, p, [g]), f = (v: any) => `${v.x.toFixed(1)},${v.z.toFixed(1)}`; if (!r) { row.bad.push(`no way to ${g.n} at ${f(g)} from ${f(p)}${standable(z, g) ? '' : ' (not on open ground)'}`); continue; }
      walked += r.d; const lim = (Math.max(r.d, wayRound(z, seed, p, [g])?.d ?? 0) * 1.4 + 40) / step; /* (the way round the edge's mountains, not the straight one) */ let last = { ...p }, caught = '', to: any = null;
      for (let n = 0; n < lim && D(p, g) > near; n++) {
        if (n % 6 === 0) { const w = wayRound(z, seed, p, [g]); to = w ? detour(z, p, along(p, w.way, 12)) : g; }
        const l = D(to, p) || 1, m = Math.min(step, l); p = { x: p.x + (to.x - p.x) / l * m, z: p.z + (to.z - p.z) / l * m }; collide(seed, p, PLAYER.radius);
        if (n % 60 === 59) { if (D(p, last) < 1 && !caught) caught = `caught at ${f(p)} heading ${f(to)}`; last = { ...p }; }
      }
      if (D(p, g) > near) { row.bad.push(`never got to ${g.n} at ${f(g)} from ${f(from)}: ${D(p, g).toFixed(1)} m short at ${f(p)} ${caught}`); p = standable(z, g) ? { x: g.x, z: g.z } : { ...z.flight.land }; }
      else if (caught) row.bad.push(`${g.n}: ${caught}`);
    }
    row.walked = Math.round(walked);
  } catch (e: any) { row.error = String(e.stack ?? e).slice(0, 600); }
  appendFileSync(out, JSON.stringify(row) + '\n');
});
