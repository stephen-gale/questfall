// One dungeon's or raid's last boss, one life, for weighing the classes: every class meets the same guardians (by seed), full of health.
import { Play, bestFor, character, STYLES, TICK, zone, standable } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { mods } from '../../src/engine/talents';
import { stoneAt } from '../../src/engine/sim';
import { ROAD, stepOf } from '../../src/engine/rifts';
import { ENEMIES } from '../../src/engine/tuning';
import { appendFileSync } from 'fs';
const E = process.env, CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], T = E.Z === 'all' ? ROAD.filter(st => (st.set ?? 0) > 0).map(st => st.id) : E.Z ? E.Z.split(',') : ROAD.filter((st, i) => st.set !== null && ROAD[i - 1]?.set !== st.set).map(st => st.id), N = +(E.N ?? 12), out = E.OUT ?? '/tmp/guardian.jsonl';
/** LESS=1: in the set before that; ONE=1: one style a round. */
const less = (how: string) => E.LESS && how.startsWith('set') ? how === 'set0' ? 'blue' : `set${+how.slice(3) - 1}` : how;
const [part, of] = (E.PART ?? '0/1').split('/').map(Number); let n = 0;
for (let r = 0; r < N; r++) for (const tier of T) for (const c of CL) for (const style of E.STYLE ? E.STYLE.split(',') : E.ONE ? [(STYLES[c] ?? ['shield'])[r % (STYLES[c]?.length ?? 1)]] : STYLES[c] ?? ['shield']) {
  if (n++ % of !== part) continue;
  const s = character(c, 60, style, 900 + r * 17, 'town', E.HOW ?? less(bestFor(stepOf(tier)!))); s.player.pos = { ...stoneAt(s)! };
  const P = new Play(s), dealt: Record<string, number> = {}, taken: Record<string, number> = {}; let healed = 0;
  P.do({ rift: { id: tier }, riftAny: true }); P.s.rift!.fill = 100; P.s.camps.forEach(c => { c.status = 'cleared' as typeof c.status; }); P.s.enemies = []; P.do({}); { const b = P.s.enemies.find(e => e.id === P.s.boss)!, z = zone(P.s.worldSeed); for (let k = 0; k < 64; k++) { const d = 9 - (k >> 4) * 1.5, at = { x: b.pos.x + Math.sin(k * 0.39) * d, z: b.pos.z + Math.cos(k * 0.39) * d }; if (standable(z, at)) { P.s.player.pos = at; if (P.s.pet) P.s.pet.pos = { ...at }; break; } } } // (beside him: he rises in his own room)
  const id = P.s.boss!, boss = P.s.enemies.find(e => e.id === id)!, max = mods(P.s).maxHp, t0 = P.ticks; let low = 1;
  for (let k = 0; k < 240 / TICK && P.s.player.hp > 0 && !P.s.rift?.home; k++) {
    const hp = P.s.player.hp, foe = P.foe(e => e.id === id) ?? P.s.enemies.find(e => e.id === id && e.state !== 'dead');
    if (foe) P.fight(foe); else P.do({});
    let hurt = 0;
    for (const e of P.lastEv as any[]) { if (e.type === 'hit') dealt[e.kind] = (dealt[e.kind] ?? 0) + e.damage; if (e.type === 'hurt' || e.type === 'blocked') { hurt += e.damage; taken[e.type] = (taken[e.type] ?? 0) + e.damage; } if (e.type === 'dodge' || e.type === 'parry') taken[e.type] = (taken[e.type] ?? 0) + 1; }
    healed += Math.max(0, P.s.player.hp - hp + hurt);
    const b = P.s.enemies.find(e => e.id === id); if (b) low = Math.max(0, Math.min(low, b.hp / b.maxHp));
  }
  const t = (P.ticks - t0) * TICK, round = (o: Record<string, number>) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, Math.round(v)]));
  appendFileSync(out, JSON.stringify({ c, style, tier, r, boss: boss.type, bossHp: boss.maxHp, ranged: !!ENEMIES[boss.type].ranged, won: !!P.s.rift?.home, t: +t.toFixed(1), left: +low.toFixed(2), max, hpLeft: +(Math.max(0, P.s.player.hp) / max).toFixed(2), healed: Math.round(healed), dealt: round(dealt), taken: round(taken), casts: P.casts }) + '\n');
}
