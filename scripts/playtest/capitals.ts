// Every class of a side round its capitals, as the arrow leads: the board, the Meeting Stone, their trainer, the market, the smithy, the inn,
// then the flight master and on to the next. CL= classes, PART=0/2, OUT=; SIDE=horde for the Blood Pact.
import { appendFileSync } from 'fs';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { CITIES, cityOf } from '../../src/engine/sides';
import { stoneAt, trainerOf } from '../../src/engine/sim';
import { HEARTH } from '../../src/engine/tuning';
import { doorOf } from '../../src/engine/town';
import { boardAt, character, D, Play, SIDE, styleFor, TICK, zone } from './lib';

const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/capitals.jsonl';
const go = CITIES[SIDE], round = [...go.slice(1), go[0]];
((E.CL ?? CLASSES.join()).split(',') as ClassId[]).forEach((c, i) => {
  if (i % of !== part) return;
  const P = new Play(character(c, 20, styleFor(c, 20, i), 50 + i)), row: Record<string, unknown> = { c, side: SIDE }, secs: Record<string, number> = {};
  try {
    for (const next of round) {
      const city = cityOf(P.s.townSeed), t0 = P.ticks, t = zone(P.s.worldSeed).town!, piece = (k: string) => { const p = t.pieces.find(q => q.kind.startsWith(k))!, d = doorOf(p); return { x: d.x + Math.sin(p.rot) * 1.5, z: d.z + Math.cos(p.rot) * 1.5 }; }; // (in front of its door, to be tapped from HEARTH.inn off)
      const walk = (what: string, to: { x: number; z: number }, near: number) => { for (let k = 0; k < 90 / TICK && D(to, P.s.player.pos) > near; k++) P.toward(to, k); if (D(to, P.s.player.pos) > near) P.note(`${city}: cannot reach ${what}`); };
      walk('the board', boardAt(P.s)!, 2.5); walk('the stone', stoneAt(P.s)!, 5); walk('the trainer', doorOf(trainerOf(P.s)!), 2);
      walk('the market', piece('t_market_'), HEARTH.inn - 1); walk('the smithy', piece('t_blacksmith_'), HEARTH.inn - 1); walk('the inn', piece('t_tavern_'), HEARTH.inn - 1); walk('the flight master', zone(P.s.worldSeed).flight.at, 3);
      secs[city] = Math.round((P.ticks - t0) * TICK);
      P.do({ fly: 'town', city: next }); for (let k = 0; k < 60 / TICK && P.s.player.flight; k++) P.do({});
      if (cityOf(P.s.townSeed) !== next) P.note(`never flew to ${next}`);
    }
  } catch (e) { row.error = String((e as Error).stack ?? e).slice(0, 600); }
  appendFileSync(out, JSON.stringify({ ...row, secs, notes: P.notes.filter(x => !x.what.startsWith('=')) }) + '\n');
});
