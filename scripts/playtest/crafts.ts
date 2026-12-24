// What professions are worth to each class (professions.ts), whether or not they're switched on: every class against the same last bosses of
// dungeons and raids, one life, with nothing made and with everything made (T=4 for the old world's, 6 for Northrend's), in the same gear.
//   npx rolldown scripts/playtest/crafts.ts --platform node --format esm -o /tmp/playtest/crafts.mjs && T=6 node /tmp/playtest/crafts.mjs [PART=0/4]
import { Play, STYLES, TICK, bestFor, character } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { linesFor, makeLine, makeGlyph, noWorks, ranksOf, type Tier, type Works } from '../../src/engine/professions';
import { ROAD, stepOf } from '../../src/engine/rifts';
import { stoneAt } from '../../src/engine/sim';
import { allFx, glyphable, mods } from '../../src/engine/talents';
import { PROFESSIONS } from '../../src/engine/tuning';
PROFESSIONS.on = true;
const E = process.env, top = Number(E.T ?? 6) as Tier, CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], [part, of] = (E.PART ?? '0/1').split('/').map(Number);
const raids = ROAD.filter(st => (st.set ?? 0) > 0), steps = E.Z ? E.Z.split(',') : [2, 5, 8, 11].map(k => raids[Math.min(raids.length - 1, k * Math.floor(raids.length / 12))].id);
/** The best of each place's lines, and three glyphs. */
export function everything(cls: ClassId): Works {
  const w = noWorks();
  for (const l of [...linesFor(cls)].reverse()) { const t = ranksOf(l).filter(x => x <= top).pop(); if (t) makeLine(w, l, t); }
  for (const id of glyphable(cls).slice(0, 3)) makeGlyph(w, id, 60);
  return w;
}
let n = 0;
for (const id of steps) for (const c of CL) {
  if (n++ % of !== part) continue;
  const run = (works?: Works) => {
    const s = character(c, 60, (STYLES[c] ?? ['shield'])[0], Number(E.SEED ?? 917), 'town', bestFor(stepOf(id)!));
    if (works) { s.works = works; s.fx = allFx(s); const m = mods(s).maxHp; s.player.maxHp = s.player.hp = m; }
    s.player.pos = { ...stoneAt(s)! };
    const P = new Play(s); P.do({ rift: { id }, riftAny: true }); P.s.rift!.fill = 100; P.s.camps.forEach(x => { x.status = 'cleared' as typeof x.status; }); P.s.enemies = []; P.do({});
    const b = P.s.enemies.find(e => e.id === P.s.boss)!; b.pos = { x: P.s.player.pos.x, z: P.s.player.pos.z - 9 };
    const t0 = P.ticks; let low = 1;
    for (let k = 0; k < 200 / TICK && P.s.player.hp > 0 && !P.s.rift?.home; k++) { const foe = P.foe(e => e.id === b.id) ?? P.s.enemies.find(e => e.id === b.id && e.state !== 'dead'); if (foe) P.fight(foe); else P.do({}); const x = P.s.enemies.find(e => e.id === b.id); if (x) low = Math.min(low, Math.max(0, x.hp / x.maxHp)); }
    const t = (P.ticks - t0) * TICK, won = !!P.s.rift?.home;
    return { won, dps: Math.round((1 - (won ? 0 : low)) * b.maxHp / t), t: Math.round(t), hp: mods(P.s).maxHp, left: +(Math.max(0, P.s.player.hp) / P.s.player.maxHp).toFixed(2), low: +low.toFixed(2) };
  };
  const a = run(), b = run(everything(c));
  console.log(id.padEnd(18), c.padEnd(8), `dps x${(b.dps / Math.max(1, a.dps)).toFixed(2)} hp x${(b.hp / a.hp).toFixed(2)}`, `bare ${a.won ? 'won' : 'lost'} ${a.t}s ${a.won ? a.left : a.low}`, `| made ${b.won ? 'won' : 'lost'} ${b.t}s ${b.won ? b.left : b.low}`);
}
