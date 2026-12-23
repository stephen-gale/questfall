// Whole rifts: from the city's portal through floors to the guardian and home.
import { Play, character, styleFor, zone, TICK, D } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { riftAt } from '../../src/engine/sim';
import { RIFT } from '../../src/engine/tuning';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/rift.jsonl';
const CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], T = (E.TIERS ?? '1,5,10').split(',').map(Number), N = +(E.N ?? 3), HOW = E.HOW ?? '';
let n = 0;
for (let r = 0; r < N; r++) for (const c of CL) for (const tier of T) {
  if (n++ % of !== part) continue;
  const how = HOW || (tier >= 5 ? 'first' : 'blue'), style = styleFor(c, 60, r), s = character(c, 60, style, 900 + r * 17 + CLASSES.indexOf(c), 'town', how), row: any = { c, tier, how, style, r };
  const P = new Play(s); s.player.pos = { ...riftAt(s)! };
  try {
    P.do({ rift: tier }); if (!P.s.rift?.on) throw new Error('rift did not open');
    row.floors = []; let t = P.ticks;
    while (P.s.rift?.on && !P.s.rift.home && P.ticks * TICK < 1800 && P.deaths < 40) {
      const f = P.s.rift.floor, k = P.s.rift.zone, d0 = P.deaths, t0 = P.ticks, f0 = P.s.rift.fill;
      const goal = () => { const s = P.s, rf = s.rift!; if (rf.fill < RIFT.need && rf.fill - rf.from >= RIFT.floor) return rf.gate; const z = zone(s.worldSeed);
        const open = s.camps.filter(c => c.status !== 'cleared').map(c => z.camps.find(x => x.id === c.id)!).filter(Boolean); const p = s.player.pos;
        return open.sort((a, b) => D(a, p) - D(b, p))[0] ?? rf.gate; };
      const ended = P.play(1500, () => !P.s.rift?.on || P.s.rift.floor !== f || !!P.s.rift.home || P.s.boss !== null, goal, e => true);
      row.floors.push({ k, t: Math.round((P.ticks - t0) * TICK), deaths: P.deaths - d0, fill: Math.round((P.s.rift?.fill ?? 0) - f0) });
      if (P.s.boss !== null && P.s.rift?.on && !P.s.rift.home) { const b = P.s.enemies.find(e => e.id === P.s.boss)!; row.guardian = b?.type; const tb = P.ticks, db = P.deaths; const id = P.s.boss; let lowest = 1;
        P.play(600, () => { const e = P.s.enemies.find(e => e.id === id); if (e) lowest = Math.min(lowest, e.hp / e.maxHp); return !!P.s.rift?.home || P.deaths > db + 3; }, () => P.s.enemies.find(e => e.id === id)?.pos ?? P.s.rift!.at, e => true);
        row.first = P.deaths === db && !!P.s.rift?.home; row.boss = { t: Math.round((P.ticks - tb) * TICK), deaths: P.deaths - db, won: !!P.s.rift?.home, left: +lowest.toFixed(2) }; break; }
      if (!ended) { P.note('floor never finished', k); break; }
    }
    if (P.s.rift?.home) { P.play(60, () => !P.foe()); const h = P.s.rift.home; for (let i = 0; i < 6 / TICK && D(P.s.player.pos, h) < 4; i++) P.do({ move: { x: 1, z: 0 } }); P.play(60, () => zone(P.s.worldSeed).kind === 'town', () => P.s.rift?.home ?? null); if (zone(P.s.worldSeed).kind !== 'town') P.note('portal home did not take'); }
    row.t = Math.round((P.ticks - t) * TICK);
  } catch (e: any) { row.error = String(e.stack ?? e).slice(0, 600); }
  Object.assign(row, { deaths: P.deaths, notes: P.notes.filter(x => !x.what.startsWith('=')), killers: P.killers, casts: P.casts });
  appendFileSync(out, JSON.stringify(row) + '\n');
}
