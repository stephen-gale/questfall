import { Play, character, styleFor, D, TICK } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { ZONE_LEVEL, PASSIVE, isBoss, ARPG, PLAYER } from '../../src/engine/tuning';
import { mods } from '../../src/engine/talents';
import { appendFileSync } from 'fs';
// What questing costs in health: each class goes from camp to camp in a zone of its level, and every fight is written down: who was in it, the lowest your
// health fell, what was lost and won back, and how long till you were whole again. CL=, Z=, SEED=, MINS= of play a class and zone; REST= the share of health they rest to
// (0: a careless one, who never stops); PRESS= ticks between presses (15, or 60 for a player's pace). To try a change: MD= × mobs' damage, GLOBE=, HEAL= (a kill's), AFTER=, SHARE= (health coming back). TAG= names the run.
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/health.jsonl', A = ARPG as any, PL = PLAYER as any;
if (E.MD) A.damage *= +E.MD; if (E.GLOBE) A.globe = +E.GLOBE; if (E.HEAL) A.heal = +E.HEAL; if (E.AFTER) PL.regenAfter = +E.AFTER; if (E.SHARE) { PL.regenShare = +E.SHARE; PL.regen = +E.SHARE * 100; }
const ZN = (E.Z ?? 'westfall,redridge,desolace,crater,icecrown').split(','), CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[]; let n = 0;
for (const seed of (E.SEED ?? '1').split(',').map(Number)) for (const [zi, k] of ZN.entries()) for (const [ci, c] of CL.entries()) {
  if (n++ % of !== part) continue;
  const t0 = Date.now(), level = Math.max(4, Math.min(60, (ZONE_LEVEL as any)[k] + +(E.OVER ?? 0))); if (c === 'dreadknight' && level < 55) continue;
  const style = styleFor(c, level, ci + seed), P = new Play(character(c, level, style, 100 + zi * 9 + ci + 1000 * seed, k as any)), fights: any[] = [];
  let f: any = null, clear = 0, whole: any = null, rest = 0; const orig = P.do.bind(P), hits: number[] = [], other: any = {}, born = new Map<number, number>(), life: number[] = [];
  (P as any).do = (i: any) => {
    const h0 = P.s.player.hp / P.s.player.maxHp, ev = orig(i) as any[], p = P.s.player, h = p.hp / p.maxHp, foes = P.s.enemies.filter(e => P.hostile(e) && !PASSIVE.includes(e.type) && (e.hp < e.maxHp || D(e.pos, p.pos) < 9));
    if (P.s.phase !== 'fight' && P.s.phase !== 'ghost' && f) { f.fell = 1; f.low = 0; fights.push(f); f = null; whole = null; return ev; }
    if (P.s.phase !== 'fight') return ev;
    if (foes.length) { if (!f) { f = { at: h0, low: h, lost: 0, back: 0, t: 0, ids: new Set(), boss: 0 }; if (whole) whole = null; } clear = 0; for (const e of foes) { f.ids.add(e.id); if (isBoss(e.type) || e.rare || e.rival) f.boss = 1; } }
    for (const e of ev) if (e.type === 'hurt' || e.type === 'blocked') { hits.push(+((e.damage ?? 0) / p.maxHp).toFixed(3)); } else if (['dodge', 'parry', 'petHurt'].includes(e.type)) other[e.type] = (other[e.type] ?? 0) + 1;
    for (const e of P.s.enemies) if (P.hostile(e) && e.hp < e.maxHp && !born.has(e.id)) born.set(e.id, P.ticks); for (const [id, t] of born) if (!P.s.enemies.some(e => e.id === id && e.state !== 'dead')) { life.push((P.ticks - t) * TICK); born.delete(id); }
    if (f) { f.t += TICK; f.low = Math.min(f.low, h); if (h < h0) f.lost += h0 - h; else f.back += h - h0; if (!foes.length && (clear += TICK) > 1) { fights.push(f); whole = { f, t: 0 }; f = null; } }
    else if (whole) { whole.t += TICK; if (h > 0.98) { whole.f.whole = whole.t; whole = null; } }
    return ev;
  };
  const done = new Map<any, number>(), goal = () => { const p = P.s.player.pos, l = P.s.camps.map((x: any, i: number) => ({ x: P.z.camps[i], i })).filter(q => q.x && !q.x.boss && !(done.get(q.i)! > P.ticks)).sort((a, b) => D(a.x, p) - D(b.x, p)); for (const q of l) { if (D(q.x, p) < 4) { done.set(q.i, P.ticks + 120 / TICK); continue; } return { x: q.x.x, z: q.x.z }; } return null; };
  let err; try { P.play(+(E.MINS ?? 8) * 60, () => false, goal, (e: any) => !PASSIVE.includes(e.type)); } catch (e: any) { err = String(e.stack).slice(0, 300); }
  appendFileSync(out, JSON.stringify({ tag: E.TAG ?? '', c, k, level, style, seed, deaths: P.deaths, kills: P.kills, mins: P.ticks * TICK / 60, max: mods(P.s).maxHp, regen: mods(P.s).regen, after: mods(P.s).regenAfter, err, hits, other, life, ms: Date.now() - t0, fights: fights.map(f => ({ ...f, ids: undefined, n: f.ids.size })) }) + '\n');
}
