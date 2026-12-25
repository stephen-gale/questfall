// Whole dungeons and raids: from the city's Meeting Stone through to the boss and home. (Z: these steps of the road by id, `all` of them, or `stone` (the levelling ones and Tier 0's), `half` (Tier 0.5's), `raids` or `far`: each by one class, the classes in
// turn, in the set the places before leave (STYLE= one way of fighting, SEED= other luck; HOW says another; LESS=1: the set before that), at its own level, or LV.)
import { Play, bestFor, character, styleFor, zone, TICK, D } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { stoneAt } from '../../src/engine/sim';
import { xpToNext } from '../../src/engine/talents';
import { ROAD, type Step } from '../../src/engine/rifts';
import { isRaid } from '../../src/engine/maps';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/rift.jsonl';
const CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], N = +(E.N ?? 3), PICK: Record<string, (st: Step) => boolean> = { all: () => true, stone: st => (st.set ?? 0) === 0, half: st => st.set === 1, raids: st => isRaid(st.zone), far: st => (st.set ?? 0) > 1 && !isRaid(st.zone) };
const Z = E.Z ?? 'all', ZN = PICK[Z] ? ROAD.filter(PICK[Z]) : ROAD.filter(st => Z.split(',').includes(st.id));
const less = (how: string) => E.LESS && how.startsWith('set') ? how === 'set0' ? 'blue' : `set${+how.slice(3) - 1}` : how;
let n = 0;
for (let r = 0; r < N; r++) for (const c of CL) for (let z = 0; z < ZN.length; z++) {
  if (CL[(z + r) % CL.length] !== c || n++ % of !== part) continue;
  const st = ZN[z], lv = +(E.LV ?? st.level), how = E.HOW || less(bestFor(st)), style = E.STYLE ?? styleFor(c, lv, r), s = character(c, lv, style, 900 + (r + 100 * +(E.SEED ?? 0)) * 17 + CLASSES.indexOf(c), 'town', how), row: any = { c, id: st.id, k: st.zone, tier: Math.round(st.hard), lv, how, style, r };
  const P = new Play(s); s.player.pos = { ...stoneAt(s)! };
  try {
    P.do({ rift: { id: st.id }, riftAny: true }); if (!P.s.rift?.on) throw new Error('it did not open');
    const t = P.ticks, x0 = P.s.xpRun, levels = () => +((P.s.xpRun - x0) / xpToNext(lv)).toFixed(2); // (levels' worth of XP so far)
    // The bar, by the arrow; then the guardian, four falls at most.
    const full = P.play(+(E.MAX ?? 1500), () => !P.s.rift?.on || P.s.boss !== null, undefined, e => true);
    Object.assign(row, { bar: Math.round((P.ticks - t) * TICK), barDeaths: P.deaths, barKills: P.kills, barLevels: levels(), fill: Math.round(P.s.rift?.fill ?? 0) });
    if (!full) P.note('bar never filled', P.s.rift?.zone ?? '');
    if (P.s.boss !== null && P.s.rift?.on) {
      const id = P.s.boss, tb = P.ticks, db = P.deaths; let lowest = 1; row.guardian = P.s.enemies.find(e => e.id === id)?.type;
      P.play(1800, () => { const e = P.s.enemies.find(e => e.id === id); if (e) lowest = Math.min(lowest, e.hp / e.maxHp); return !!P.s.rift?.home || P.deaths > db + 3; }, undefined, e => true);
      row.first = P.deaths === db && !!P.s.rift?.home; row.boss = { boss: row.guardian, t: Math.round((P.ticks - tb) * TICK), deaths: P.deaths - db, won: !!P.s.rift?.home, left: +lowest.toFixed(2) };
    }
    if (P.s.rift?.home) { P.play(60, () => !P.foe()); const h = P.s.rift?.home; if (h) for (let i = 0; i < 6 / TICK && D(P.s.player.pos, h) < 4; i++) P.do({ move: { x: Math.sin(i / 90 | 0), z: Math.cos(i / 90 | 0) } }); P.play(60, () => zone(P.s.worldSeed).kind === 'town', () => P.s.rift?.home ?? null); if (zone(P.s.worldSeed).kind !== 'town') P.note('portal home did not take'); }
    row.t = Math.round((P.ticks - t) * TICK); row.levels = levels(); row.kills = P.kills;
  } catch (e: any) { row.error = String(e.stack ?? e).slice(0, 600); }
  Object.assign(row, { deaths: P.deaths, notes: P.notes.filter(x => !x.what.startsWith('=')), killers: P.killers, casts: P.casts });
  appendFileSync(out, JSON.stringify(row) + '\n');
}
