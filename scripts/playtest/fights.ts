// The raids' fights that aren't one boss (encounters.ts), played through one life each by every class: who wins, how long it takes, and what's left.
//   npx vite-node scripts/playtest/fights.ts    BOSS=gorgrim,valithria,overlord CL=knight,mage N=3 SIDE=7 HOW=set10 PART=0/3 (side: the world's seed)
import { appendFileSync } from 'fs';
import { bestFor, character, Play, STYLES, TICK, zone } from './lib';
import { FIGHT_IDS, FOES, GUNSHIP, type FightId } from '../../src/engine/encounters';
import { GUARDIANS } from '../../src/engine/guardians';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { ROAD, stepOf } from '../../src/engine/rifts';
import { stoneAt } from '../../src/engine/sim';

const E = process.env, N = +(E.N ?? 1), CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], B = (E.BOSS?.split(',') ?? FIGHT_IDS) as FightId[], [part, of] = (E.PART ?? '0/1').split('/').map(Number);
const D = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);
let n = 0;
for (let r = 0; r < N; r++) for (const boss of B) for (const c of CL) {
  if (n++ % of !== part) continue;
  const step = ROAD.find(st => st.zone === GUARDIANS[boss].zone)!, styles = STYLES[c] ?? ['shield'], style = styles[r % styles.length];
  const s = character(c, 60, style, 700 + r * 31, 'town', E.HOW ?? bestFor(stepOf(step.id)!));
  s.player.pos = { ...stoneAt(s)! };
  const P = new Play(s); P.do({ rift: { id: step.id }, riftAny: true });
  const def = P.z.camps.find(q => q.enemies[0] === boss)!;
  for (const q of P.s.camps) if (q.id !== def.id) { q.status = 'cleared' as typeof q.status; q.timer = 1e9; }
  P.s.enemies = []; P.s.player.pos = { x: def.x + (boss === 'overlord' ? -4 : 0), z: def.z + (boss === 'gorgrim' ? 14 : 7) }; P.s.player.hp = P.s.player.maxHp;
  let won = false, k = 0; const seen = new Set<string>(), log: string[] = [];
  for (; k < 300 / TICK && P.s.player.hp > 0 && !won; k++) {
    const f = P.s.fight, g = P.z.gunship, p = P.s.player, up = P.s.enemies.filter(e => e.foe && e.state !== 'dead');
    for (const e of up) seen.add(e.foe!);
    if (g && f && p.action.kind === 'rocket') P.do({});
    else if (g && f?.frozen && !f.over && D(p.pos, g.pads[0]) > GUNSHIP.pad * 0.5) P.toward(g.pads[0], k);
    else if (g && f?.over && !f.frozen && D(p.pos, g.pads[1]) > GUNSHIP.pad * 0.5) P.toward(g.pads[1], k);
    else {
      const mage = f?.over ? up.find(e => FOES[e.foe!].type.startsWith('mage')) : undefined;
      const foe = mage ?? P.foe(e => !!e.foe) ?? up.filter(e => f?.boss !== 'overlord').sort((a, b) => D(a.pos, p.pos) - D(b.pos, p.pos))[0];
      if (foe) P.fight(foe); else P.do({});
    }
    for (const e of P.lastEv as { type: string; what?: string }[]) if (e.type === 'fight') { log.push(`${e.what}@${Math.round(k * TICK)}`); if (e.what === 'won') won = true; }
  }
  const line = { boss, c, style, r, won, t: Math.round(k * TICK), hp: +(P.s.player.hp / P.s.player.maxHp).toFixed(2), left: +(P.s.fight?.hp ?? 0).toFixed(2), loot: P.s.loot.length, seen: seen.size, ...(E.V ? { log: log.join(' '), notes: P.notes, seen: [...seen] } : {}) };
  console.log(JSON.stringify(line)); if (E.OUTF) appendFileSync(E.OUTF, JSON.stringify(line) + '\n');
}
