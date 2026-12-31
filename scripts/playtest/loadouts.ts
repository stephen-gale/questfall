// What every ability is worth, and every set of four a player could pick (Steve 2026-12-30: "Ensure there's a reason for each and choosing a loadout is
// just based on playstyle preference"): each played on one ordinary mob after another, on packs of three, and on a boss. An ability earns its place if a
// loadout holding it comes near the best without it somewhere, or if it does what no other of its class does.
//   npx rolldown scripts/playtest/loadouts.ts --platform node --format esm -o /tmp/playtest/loadouts.mjs
//   CL=rogue LV=60 [WORTH=1] [STYLE=dual] [N=1] [OUT=file] node /tmp/playtest/loadouts.mjs
import { writeFileSync } from 'fs';
import { newGame, setStyle, step, inRangeFor, chargesLeft, countLeft, countOf } from '../../src/engine/sim';
import { mods, mobScale } from '../../src/engine/talents';
import { CLASSES, isRanged, type ClassId } from '../../src/engine/loot';
import { ABILITIES, CHANNELS, CLASS_ABILITIES, ENEMIES, TICK, TOUGH, TRAINED, TWIN, ranksAt, tough, type AbilityId } from '../../src/engine/tuning';
import { skillOf } from '../../src/engine/skills';
import { bigsOf, popsOf, slotSkillsOf } from '../../src/ui/classes';
import { clearAround, farFromMarks } from '../../src/engine/testkit';
import { zone } from '../../src/engine/world';
import type { Enemy, State } from '../../src/engine/types';
import { gear, tal } from './lib';

const E = process.env, camp = [...zone(7).camps].filter(c => !c.boss && farFromMarks(c)).sort((a, b) => Math.hypot(a.x, a.z) - Math.hypot(b.x, b.z)).find(clearAround)!;
const base = (i: AbilityId) => (TWIN[i] ?? i) as AbilityId;
function start(cls: ClassId, level: number, style: string, seed: number): State {
  const s = newGame(seed * 7919, 7, { level, xp: 0, cls, opened: true, ...(cls === 'archer' && level >= 10 ? { pet: 'wolf' } : cls === 'warlock' ? { pet: 'imp' } : {}) } as any);
  s.kit = gear(cls, level, style); s.talents = E.BARE ? {} : tal(cls, level); s.trained = TRAINED(cls).filter(i => ABILITIES[i].level <= level);
  s.ranks = Object.fromEntries(CLASS_ABILITIES[cls].map(i => [i, Math.max(1, ranksAt(i, level))])); setStyle(s, style as any);
  s.recent.places = {}; s.camps = []; s.givers = []; s.npcs = [] as any;
  s.player.pos = { x: camp.x, z: camp.z }; s.player.facing = Math.PI; s.player.hp = s.player.maxHp = mods(s).maxHp; s.player.rage = 30; return s;
}
const foes = (s: State, n: number, hp: number, id: number, at = isRanged(s.cls) ? -8 : -3): Enemy[] => Array.from({ length: n }, (_, k) => { const pos = { x: s.player.pos.x + (k - (n - 1) / 2) * 1.6, z: Math.max(camp.z - 9, s.player.pos.z + at) };
  return { id: id + k, type: 'bandit', level: s.level, camp: 0, home: { ...pos }, pos: { ...pos }, knock: { x: 0, z: 0 }, facing: 0, hp, maxHp: hp, state: 'chase', t: 0, cd: 1, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 } as Enemy; });
const mobHp = (level: number, n: number) => Math.round(ENEMIES.bandit.hp * mobScale(level).hp * tough(level, 'bandit') * (n > 2 ? TOUGH.three : n > 1 ? TOUGH.pair : 1));

/** What one press adds over `T` s on `n` who never die, in normal swings or shots (nothing: auto attacks alone); `set` pressed first, uncounted. */
export function worth(cls: ClassId, level: number, style: string, n: number, id: AbilityId | null, set: AbilityId[] = [], T = 16, seeds = 6) {
  let sum = 0, unit = 1;
  for (let seed = 1; seed <= seeds; seed++) {
    let s = start(cls, level, style, seed); s.enemies = foes(s, n, 1e9, 9000, isRanged(cls) ? -3 : -1.7); s.fx = { ...s.fx, crit: -9, expertise: 1 }; // (no luck in it: every blow lands, none crits)
    const m0 = mods(s); unit = (isRanged(cls) ? m0.shotUnit : m0.unit) * m0.out;
    const press = [...set, ...(id ? [id] : [])]; let count = !press.length || !set.length, t0 = 0;
    for (let t = 0; t < (T + 3) / TICK; t++) {
      s.player.hp = s.player.maxHp * 0.6; s.player.rage = 60; for (const e of s.enemies) { e.state = 'recover'; e.t = 9; e.stacks = 0; e.sunderT = 0; e.markT = 0; }
      const busy = s.player.action.kind !== 'none' && s.player.action.kind !== 'recover', ab = press.length && !busy && t % 6 === 0 ? press[0] : null;
      const b = ab && base(ab); if (b === 'overpower') s.player.overpowerT = 1; s.player.victory = true; if (b === 'execute' || b === 'killshot') s.player.sure = true;
      const r = step(s, { move: { x: 0, z: 0 }, strike: t % 30 === 0, ability: ab } as any); s = r.state;
      if (ab && r.events.some((e: any) => e.type === 'ability')) { press.shift(); if (!press.length) { count = true; t0 = t; } }
      if (count && t - t0 < T / TICK) for (const e of r.events) if (e.type === 'hit') sum += e.damage;
    }
  }
  return sum / seeds / unit;
}

/** What each ability of a class adds, on so many enemies: what the bot goes by. */
type Worth = Record<string, Record<number, number>>;
export function worths(cls: ClassId, level: number, style: string, ns = [1, 3], seeds = 4): Worth {
  const out: Worth = {}, none = Object.fromEntries(ns.map(n => [n, worth(cls, level, style, n, null, [], 16, seeds)]));
  for (const id of CLASS_ABILITIES[cls]) if (ABILITIES[id].level <= level) out[id] = Object.fromEntries(ns.map(n => [n, worth(cls, level, style, n, id, [], 16, seeds) - none[n]]));
  return out;
}

/** A fight by someone who knows what each is worth: `waves` of `n`, one after another. */
export function fight(cls: ClassId, level: number, style: string, ids: AbilityId[], w: Worth, n: number, hp: number, waves: number, seed: number, until = 60) {
  let s = start(cls, level, style, seed), t = 0, net = 0, k = 0; const casts: Record<string, number> = {}, big = ids[0], pops = popsOf(cls).filter(i => ABILITIES[i].level <= level), at = Math.min(3, n) as 1 | 3, wn = n > 1 ? 3 : 1;
  const per = (i: AbilityId) => (w[i]?.[wn] ?? 0) / Math.max(5, ABILITIES[i].rage), order = ids.slice(1).sort((a, b) => per(b) - per(a)); void at;
  s.enemies = foes(s, n, hp, 9000); s.player.hp *= 0.75;
  for (; t < until / TICK; t++) {
    const p = s.player, left = s.enemies.filter(e => e.state !== 'dead' && e.id >= 9000);
    if (!left.length) { if (++k >= waves) break; s.enemies = foes(s, n, hp, 9000 + k * 10); s.shots = s.shots.filter(o => o.mine); continue; }
    let ability: AbilityId | null = null;
    if (t % 24 === 0) { // (two or three presses a second, as a player's thumb)
      const m = mods(s), tgt = left.find(e => e.id === p.target) ?? left[0], can = (i: AbilityId) => inRangeFor(s, base(i)) && chargesLeft(p, m, base(i)) > 0;
      for (const i of pops) { const b = base(i); if (b === 'overpower' ? p.overpowerT > 0 : skillOf(b)?.after ? !!p.victory : b === 'execute' || b === 'killshot' ? tgt.hp <= tgt.maxHp * 0.2 || p.sure : false) if (can(i)) { ability = i; break; } }
      if (!ability && can(big) && p.rage < 75) ability = big;
      if (!ability) for (const i of order) {
        const b = base(i), k2 = skillOf(b), cost = m.cost(b); if (!can(i)) continue;
        if ((b === 'rend' && cls !== 'paladin' || b === 'sting') && (tgt.bleed > 1 || tgt.hp < tgt.maxHp * 0.3)) continue;
        if (k2?.dot && !k2.damage && (tgt.dots?.some(d => d.id === b && d.n > 1) || tgt.hp < tgt.maxHp * 0.3)) continue;
        if ((s.grounds ?? []).some(g => g.id === i && g.n > 1)) continue;
        if (k2 && !k2.damage && !k2.dot && !k2.ground?.damage) {
          if (countOf(b) ? countLeft(s, b) > countOf(b) * 0.15 : k2.ready ? p.now || p.sureNext : false) continue;
          if (k2.vanish) { if (!ids.includes('ambush') || (p.cds?.ambush ?? 0) < 2) continue; }
          else if ((k2.heal || k2.ground?.heal) && !k2.next && p.hp > p.maxHp * 0.65) continue;
          else if (k2.guard && (p.shield ?? 0) > 0) continue;
          else if (k2.stun && (n < 2 || left.some(e => e.state === 'stunned'))) continue;
        }
        if (k2?.perMark && (tgt.stacks ?? 0) < 3 && tgt.hp > tgt.maxHp * 0.25) continue;
        if (b === 'trap' && left.every(e => e.slow > 1)) continue;
        if (n > 1 && left.length < 2 && per(i) > 0 && w[i][3] > w[i][1] * 1.8 && ids.some(o => o !== i && o !== big && (w[o]?.[1] ?? 0) / Math.max(5, ABILITIES[o].rage) > w[i][1] / ABILITIES[i].rage)) continue; // (a crowd's move on the last one)
        if (p.rage < cost) { if (cost && ABILITIES[i].rage <= 40) break; continue; } // (saved for)
        ability = i; break;
      }
    }
    const e = left.find(e => e.id === p.target) ?? left[0], d = { x: e.pos.x - p.pos.x, z: e.pos.z - p.pos.z }, l = Math.hypot(d.x, d.z) || 1, was = p.hp;
    const far = l > (isRanged(cls) ? 13 : 1.8) && !(p.action.kind === 'channel');
    const r = step(s, { move: far ? { x: d.x / l, z: d.z / l } : { x: 0, z: 0 }, strike: t % 30 === 0, ability } as any); s = r.state;
    for (const v of r.events as any[]) if (v.type === 'ability') casts[v.id] = (casts[v.id] ?? 0) + 1;
    net += (was - s.player.hp) / s.player.maxHp; const hpn = s.player.hp / s.player.maxHp; if (hpn < 0.35 || hpn > 0.98) s.player.hp = s.player.maxHp * 0.6; if (s.phase !== 'fight') { s.phase = 'fight'; s.player.hp = s.player.maxHp * 0.6; }
  }
  const hurt = s.enemies.filter(e => e.id >= 9000).reduce((a, e) => a + Math.max(0, 1 - e.hp / e.maxHp), 0), done = k * n + (k < waves ? hurt : 0);
  return { t: t * TICK / Math.max(0.01, done / (n * waves)), net, casts };
}
const choose = <T>(l: T[], k: number): T[][] => k === 0 ? [[]] : l.flatMap((x, i) => choose(l.slice(i + 1), k - 1).map(r => [x, ...r]));

if (process.argv[1]?.includes('loadouts')) {
  const out: string[] = [], say = (l: string) => { out.push(l); console.log(l); };
  for (const cls of (E.CL ?? CLASSES.join()).split(',') as ClassId[]) for (const level of (E.LV ?? '60').split(',').map(Number)) {
    const style = E.STYLE ?? (cls === 'rogue' && level >= 10 ? 'dual' : (cls === 'knight' && level >= 20) || cls === 'dreadknight' ? 'two' : 'shield');
    const ns = E.WORTH ? [1, 2, 3, 5] : [1, 3], w = worths(cls, level, style, ns, E.WORTH ? 14 : 4);
    if (E.WORTH) { say(`== ${cls} ${level} ${style}: what a press adds, in normal swings (on 1, 2, 3, 5), and for each 10 of the bar`);
      for (const [id, by] of Object.entries(w)) { const c = ABILITIES[id as AbilityId].rage; say(`${ABILITIES[id as AbilityId].name.padEnd(24)} L${String(ABILITIES[id as AbilityId].level).padEnd(2)} cost ${String(c).padStart(3)} | ${ns.map(n => by[n].toFixed(1).padStart(5)).join(' ')} | ${c > 0 ? ns.map(n => (by[n] / c * 10).toFixed(1).padStart(4)).join(' ') : ''}`); }
      if (E.WORTH === '1') continue; }
    const pool = slotSkillsOf(cls).filter(i => ABILITIES[i].level <= level), bigs = bigsOf(cls).filter(i => ABILITIES[i].level <= level), N = +(E.N ?? 1), boss = mobHp(level, 1) * 7;
    const all = bigs.flatMap(b => choose(pool, Math.min(4, pool.length)).map(l => [b, ...l])).filter((_, i) => !E.PART || i % +E.PART.split('/')[1] === +E.PART.split('/')[0]);
    const rows = all.map(ids => { const q = (n: number, hp: number, waves: number, until: number) => { let t = 0, net = 0; for (let k = 1; k <= N; k++) { const r = fight(cls, level, style, ids, w, n, hp, waves, k, until); t += r.t; net += r.net; } return { t: t / N, net: net / N }; };
      return { ids, one: q(1, mobHp(level, 1), 5, 90), pack: q(3, mobHp(level, 3), 4, 120), boss: q(1, boss, 1, 120) }; });
    const best = (r: typeof rows, k: 'one' | 'pack' | 'boss') => [...r].sort((a, b) => a[k].t - b[k].t);
    say(`== ${cls} ${level} ${style}: ${rows.length} loadouts; best and middling: ${(['one', 'pack', 'boss'] as const).map(k => { const b = best(rows, k); return `${k} ${b[0].one && b[0][k].t.toFixed(1)}s/${b[b.length >> 1][k].t.toFixed(1)}s`; }).join('  ')}`);
    for (const k of ['one', 'pack', 'boss'] as const) say(`   best ${k}: ${best(rows, k).slice(0, 3).map(r => r.ids.join('+') + ' ' + r[k].t.toFixed(1)).join(' | ')}`);
    say(`   ${'slower than the best without it, %'.padEnd(36)} one  pack  boss | health lost a fight against the rest, % (one, pack, boss)`);
    for (const id of [...bigs, ...pool]) { const inn = rows.filter(r => r.ids.includes(id)), no = rows.filter(r => !r.ids.includes(id)); if (!no.length || !inn.length) continue;
      const mean = (r: typeof rows, k: 'one' | 'pack' | 'boss') => r.reduce((a, x) => a + x[k].net, 0) / r.length;
      say(`   ${ABILITIES[id].name.padEnd(36)} ${(['one', 'pack', 'boss'] as const).map(k => String(Math.round((best(inn, k).slice(0, 3).reduce((a, r) => a + r[k].t, 0) / best(no, k).slice(0, 3).reduce((a, r) => a + r[k].t, 0) - 1) * 100)).padStart(4)).join(' ')} | ${(['one', 'pack', 'boss'] as const).map(k => String(Math.round((mean(inn, k) - mean(no, k)) * 100)).padStart(4)).join(' ')}`); }
  }
  if (E.OUT) writeFileSync(E.OUT, out.join('\n') + '\n');
}
