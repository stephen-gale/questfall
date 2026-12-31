// Whole dungeons and raids: from the city's Meeting Stone through to the boss and home. (Z: these steps of the road by id, `all` of them, or `stone` (the levelling ones and Tier 0's), `half` (Tier 0.5's), `raids` or `far`: each by one class, the classes in
// turn, in the set the places before leave (RUN=1: running past everything to the boss; STYLE= one way of fighting, SEED= other luck; HOW says another; LESS=1: the set before that), at its own level, or LV.)
import { Play, SIDE, bestFor, character, styleFor, zone, TICK, D } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { stoneAt } from '../../src/engine/sim';
import { xpToNext } from '../../src/engine/talents';
import { bossRoom, roadOf, type Step } from '../../src/engine/rifts';
import { isRaid } from '../../src/engine/maps';
import { ARPG, DEEP, TOUGH, isBoss } from '../../src/engine/tuning';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/rift.jsonl';
const CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], N = +(E.N ?? 3), PICK: Record<string, (st: Step) => boolean> = { all: () => true, stone: st => (st.set ?? 0) === 0, half: st => st.set === 1, raids: st => isRaid(st.zone), far: st => (st.set ?? 0) > 1 && !isRaid(st.zone) };
const ROAD = roadOf(SIDE), Z = E.Z ?? 'all', ZN = PICK[Z] ? ROAD.filter(PICK[Z]) : ROAD.filter(st => Z.split(',').includes(st.id));
const less = (how: string) => E.LESS && how.startsWith('set') ? how === 'set0' ? 'blue' : `set${+how.slice(3) - 1}` : how;
// (To try a change before making it: HP=, BLOW= in place of DEEP's, PACK= 2,3 its two sizes, SHARE= × TOUGH.deep.)
if (E.HP) DEEP.hp = +E.HP; if (E.BLOW) DEEP.blow = +E.BLOW; if (E.PACK) E.PACK.split(',').forEach((n, i) => { ARPG.pack[i][1] = +n; }); if (E.SHARE) for (const row of TOUGH.deep) row[1] *= +E.SHARE;
let n = 0;
for (let r = 0; r < N; r++) for (const c of CL) for (let z = 0; z < ZN.length; z++) {
  if (CL[(z + r) % CL.length] !== c || n++ % of !== part) continue;
  const st = ZN[z], lv = +(E.LV ?? st.level), how = E.HOW || less(bestFor(st)), style = E.STYLE ?? styleFor(c, lv, r), s = character(c, lv, style, 900 + (r + 100 * +(E.SEED ?? 0)) * 17 + CLASSES.indexOf(c), 'town', how), row: any = { c, id: st.id, k: st.zone, tier: Math.round(st.hard), lv, how, style, r };
  // How far down each fight took you, ordinary packs and bosses apart: [fights, their lowest health added up, seconds, falls].
  const fights = { pack: [0, 0, 0, 0], boss: [0, 0, 0, 0] }; const from = { mobs: 0, big: 0, n: 0 }; let low = 1, since = 0, big = false;
  const P = new Play(s), once = P.do.bind(P); (P as any).do = (i: any) => { const ev = once(i) as any[], p = P.s.player, on = P.s.rift?.on && P.s.enemies.some(e => !['dead', 'idle', 'home', 'lying', 'spawn'].includes(e.state));
    for (const e of ev) if (e.type === 'xp') { const l = e.amount / xpToNext(lv); if (l > 0.03) { from.big += l; from.n++; } else from.mobs += l; } // (a boss's kill, or a rare's, and everything else)
    if (on && p.hp > 0 && P.s.phase === 'fight') { since ||= P.ticks; low = Math.min(low, p.hp / p.maxHp); big ||= P.s.enemies.some(e => isBoss(e.type) && !['dead', 'idle', 'home', 'lying', 'spawn'].includes(e.state)); }
    else if (since) { const f = fights[big ? 'boss' : 'pack'], fell = p.hp <= 0 || P.s.phase !== 'fight'; f[0]++; f[1] += fell ? 0 : low; f[2] += (P.ticks - since) * TICK; f[3] += +fell; low = 1; since = 0; big = false; }
    return ev; }; s.player.pos = { ...stoneAt(s)! };
  try {
    P.do({ rift: { id: st.id }, riftAny: true }); if (!P.s.rift?.on) throw new Error('it did not open');
    const t = P.ticks, x0 = P.s.xpRun, levels = () => +((P.s.xpRun - x0) / xpToNext(lv)).toFixed(2); // (levels' worth of XP so far)
    // The way in to the boss, by the arrow, killing all that's by it (RUN=1: straight for him, fighting nothing); then him, four falls at most.
    let hits = 0, dazes = 0; const room = bossRoom(zone(P.s.worldSeed)), end = P.ticks + +(E.MAX ?? 1500) / TICK, there = () => !P.s.rift?.on || !!P.s.rift.home || D(P.s.player.pos, room) < 11;
    if (E.RUN) for (let k = 0; !there() && P.ticks < end && P.deaths < 12;) { if (P.s.phase !== 'fight') { P.rise(); k = 0; continue; } P.toward(room, k++); for (const e of P.lastEv) { if (e.type === 'hurt') hits++; if (e.type === 'dazed') dazes++; } }
    else P.play(+(E.MAX ?? 1500), there, undefined, e => true);
    Object.assign(row, { run: !!E.RUN, way: Math.round((P.ticks - t) * TICK), wayDeaths: P.deaths, wayKills: P.kills, wayLevels: levels(), hits, dazes, after: P.s.enemies.filter(P.hostile).length });
    if (!there()) P.note('never reached the boss', P.s.rift?.zone ?? '');
    if (P.s.boss !== null && P.s.rift?.on) {
      const id = P.s.boss, tb = P.ticks, db = P.deaths; let lowest = 1; row.guardian = P.s.enemies.find(e => e.id === id)?.type;
      P.play(1800, () => { const e = P.s.enemies.find(e => e.id === id); if (e) lowest = Math.min(lowest, e.hp / e.maxHp); return !!P.s.rift?.home || P.deaths > db + 3; }, undefined, e => true);
      row.first = P.deaths === db && !!P.s.rift?.home; row.boss = { boss: row.guardian, t: Math.round((P.ticks - tb) * TICK), deaths: P.deaths - db, won: !!P.s.rift?.home, left: +lowest.toFixed(2) };
    }
    row.won = !!P.s.rift?.home; // (his room's packs may have brought him into the way in)
    if (P.s.rift?.home) { P.play(60, () => !P.foe()); const h = P.s.rift?.home; if (h) for (let i = 0; i < 6 / TICK && D(P.s.player.pos, h) < 4; i++) P.do({ move: { x: Math.sin(i / 90 | 0), z: Math.cos(i / 90 | 0) } }); P.play(60, () => zone(P.s.worldSeed).kind === 'town', () => P.s.rift?.home ?? null); if (zone(P.s.worldSeed).kind !== 'town') P.note('portal home did not take'); }
    row.t = Math.round((P.ticks - t) * TICK); row.levels = levels(); row.from = { mobs: +from.mobs.toFixed(2), bosses: +from.big.toFixed(2), n: from.n }; row.kills = P.kills;
  } catch (e: any) { row.error = String(e.stack ?? e).slice(0, 600); }
  row.fights = Object.fromEntries(Object.entries(fights).map(([k, f]) => [k, { n: f[0], low: +(f[1] / (f[0] || 1)).toFixed(2), t: +(f[2] / (f[0] || 1)).toFixed(1), falls: f[3] }])); Object.assign(row, { deaths: P.deaths, notes: P.notes.filter(x => !x.what.startsWith('=')), killers: P.killers, casts: P.casts });
  appendFileSync(out, JSON.stringify(row) + '\n');
}
