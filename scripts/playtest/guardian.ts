// One dungeon's or raid's last boss, one life, for weighing the classes: every class meets the same guardians (by seed), full of health.
import { Play, SIDE, bestFor, character, STYLES, TICK, zone, standable } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { guardianIn } from '../../src/engine/guardians';
import { zoneSeed } from '../../src/engine/world';
import { mods } from '../../src/engine/talents';
import { stoneAt } from '../../src/engine/sim';
import { roadOf, stepOf } from '../../src/engine/rifts';
import { BOSS_CLASS, ENEMIES, RIFT, TOUGH } from '../../src/engine/tuning';
import { BOSS_EASE } from '../../src/engine/bossEase';
import { appendFileSync, readFileSync } from 'fs';
const E = process.env, ROAD = roadOf(SIDE), CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], T = E.Z === 'stone' ? ROAD.filter(st => (st.set ?? 0) === 0).map(st => st.id) : E.Z === 'half' ? ROAD.filter(st => st.set === 1).map(st => st.id) : E.Z === 'all' ? ROAD.filter(st => (st.set ?? 0) > 0).map(st => st.id) : E.Z ? E.Z.split(',') : ROAD.filter((st, i) => st.set !== null && ROAD[i - 1]?.set !== st.set).map(st => st.id), N = +(E.N ?? 12), out = E.OUT ?? '/tmp/guardian.jsonl';
/** SUB=1: a raid's other bosses, each in its own room, instead of its last (BOSS= only these). */
const SUB = !!E.SUB, foes = (id: string) => { const z = zone(zoneSeed(7, stepOf(id)!.zone)), only = E.BOSS?.split(','); return SUB ? z.camps.filter(c => c.boss && c.enemies[0] !== guardianIn(z.kind) && (!only || only.includes(c.enemies[0]))).map(c => c.id) : [0]; };
/** LV=: another level (with HOW=green). Z=stone: the levelling dungeons' and Tier 0's, each at its own level; half: Tier 0.5's. LESS=1: in the set before that (2: two before); ONE=1: one style a round; DODGE=0: standing in every blow a boss winds up. */
const less = (how: string) => { for (let k = +(E.LESS ?? 0); k > 0; k--) how = how.startsWith('set') ? how === 'set0' ? 'blue' : `set${+how.slice(3) - 1}` : how; return how; };
// (To try a change before making it: BHP=, BBLOW= × the bosses' health and blows, QUICK= RIFT.quick, EASE= a file of rows of BOSS_EASE, CLASS= rows of BOSS_CLASS as JSON, SIDEX= × a raid's other bosses' both.)
if (E.BHP) for (const row of TOUGH.boss) row[1] *= +E.BHP; if (E.BBLOW) for (const row of RIFT.blow) row[1] *= +E.BBLOW; if (E.EASE) Object.assign(BOSS_EASE, JSON.parse(readFileSync(E.EASE, 'utf8'))); if (E.CLASS) for (const [k, v] of Object.entries(JSON.parse(E.CLASS))) (BOSS_CLASS as any)[k] = { ...(BOSS_CLASS as any)[k], ...v as any }; if (E.QUICK) RIFT.quick = +E.QUICK; if (E.SIDEX) (RIFT as any).side *= +E.SIDEX;
/** One fight, his blows `x` as hard. */
function fight(c: ClassId, style: string, tier: string, camp: number, r: number, x = 1) {
  const was = RIFT.blow.map(q => q[1]); RIFT.blow.forEach(q => { q[1] *= x; });
  try {
  const s = character(c, +(E.LV ?? stepOf(tier)!.level), style, 900 + r * 17, 'town', E.HOW ?? less(bestFor(stepOf(tier)!))); s.player.pos = { ...stoneAt(s)! };
  const P = new Play(s); if (E.DODGE === '0') P.dodge = false; const dealt: Record<string, number> = {}, taken: Record<string, number> = {}; let healed = 0;
  P.do({ rift: { id: tier }, riftAny: true }); P.s.camps.forEach(c => { if (c.id !== camp) { c.status = 'cleared' as typeof c.status; c.timer = 1e9; } }); P.s.enemies = []; P.do({});
  if (SUB) { const def = zone(P.s.worldSeed).camps.find(c => c.id === camp)!; if (!def) return null; P.s.player.pos = { x: def.x, z: def.z + 0.1 }; for (let k = 0; k < 60 && !P.s.enemies.some(e => e.camp === camp); k++) P.do({}); }
  { const b = P.s.enemies.find(e => SUB ? e.camp === camp : e.id === P.s.boss)!, z = zone(P.s.worldSeed); for (let k = 0; k < 64; k++) { const d = 9 - (k >> 4) * 1.5, at = { x: b.pos.x + Math.sin(k * 0.39) * d, z: b.pos.z + Math.cos(k * 0.39) * d }; if (standable(z, at)) { P.s.player.pos = at; P.s.player.hp = P.s.player.maxHp; if (P.s.pet) P.s.pet.pos = { ...at }; break; } } } // (beside him: he rises in his own room)
  const id = SUB ? P.s.enemies.find(e => e.camp === camp)!.id : P.s.boss!, over = () => SUB ? !P.s.enemies.some(e => e.id === id && e.state !== 'dead') : !!P.s.rift?.home, boss = P.s.enemies.find(e => e.id === id)!, max = mods(P.s).maxHp, t0 = P.ticks; let low = 1, least = 1;
  for (let k = 0; k < 240 / TICK && P.s.player.hp > 0 && !over(); k++) {
    const hp = P.s.player.hp, foe = P.foe(e => e.id === id) ?? P.s.enemies.find(e => e.id === id && e.state !== 'dead');
    if (foe) P.fight(foe); else P.do({});
    let hurt = 0; least = Math.min(least, Math.max(0, P.s.player.hp) / max);
    for (const e of P.lastEv as any[]) { if (e.type === 'hit') dealt[e.kind] = (dealt[e.kind] ?? 0) + e.damage; if (e.type === 'hurt' || e.type === 'blocked') { hurt += e.damage; taken[e.type] = (taken[e.type] ?? 0) + e.damage; } if (e.type === 'dodge' || e.type === 'parry') taken[e.type] = (taken[e.type] ?? 0) + 1; }
    healed += Math.max(0, P.s.player.hp - hp + hurt);
    const b = P.s.enemies.find(e => e.id === id); if (b) low = Math.max(0, Math.min(low, b.hp / b.maxHp));
  }
  const t = (P.ticks - t0) * TICK, round = (o: Record<string, number>) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, Math.round(v)]));
  return ({ c, style, tier, r, boss: boss.type, bossHp: boss.maxHp, ranged: !!ENEMIES[boss.type].ranged, won: P.s.player.hp > 0 && over(), t: +t.toFixed(1), left: +low.toFixed(2), max, least: +least.toFixed(2), hpLeft: +(Math.max(0, P.s.player.hp) / max).toFixed(2), healed: Math.round(healed), dealt: round(dealt), taken: round(taken), casts: P.casts });
  } finally { RIFT.blow.forEach((q, k) => { q[1] = was[k]; }); }
}
const [part, of] = (E.PART ?? '0/1').split('/').map(Number); let n = 0;
for (let r = 0; r < N; r++) for (const tier of T) for (const camp of foes(tier)) for (const c of CL) for (const style of E.STYLE ? E.STYLE.split(',') : E.ONE ? [(STYLES[c] ?? ['shield'])[r % (STYLES[c]?.length ?? 1)]] : STYLES[c] ?? ['shield']) {
  if (n++ % of !== part) continue;
  // FIND=1: how many times as hard his blows would have to be for this one to lose to him (halving the gap five times), rather than one fight.
  let row: any = null;
  if (E.FIND) { let lo = -3, hi = 4, f: any; for (let k = 0; k < 5; k++) { const m = (lo + hi) / 2; f = fight(c, style, tier, camp, r, 2 ** m); if (!f) break; if (f.won) { lo = m; row = f; } else hi = m; } if (f) row = { ...(row ?? f), x: +(2 ** ((lo + hi) / 2)).toFixed(2) }; }
  else row = fight(c, style, tier, camp, r);
  if (row) appendFileSync(out, JSON.stringify(row) + '\n');
}
