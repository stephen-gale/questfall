// A zone's quest boss in his lair, one life, every class in the greens of its level: won or lost, how long, the lowest your health got. Not logged; for weighing LAIR (tuning.ts).
// Z= zones, CL= classes, LV= another level, BLOW= in place of LAIR.blow, GCD=1 with the global cooldown on, PART=0/4, OUT=.
import { Play, SIDE, character, styleFor, zoneQuests, zone, standable, TICK } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { ZONES } from '../../src/engine/world';
import { hasQuests } from '../../src/engine/maps';
import { questsFor } from '../../src/engine/maps/pact';
import { LAIR, ZONE_LEVEL } from '../../src/engine/tuning';
import { mods } from '../../src/engine/talents';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/questboss.jsonl', CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[];
if (E.BLOW) for (const row of LAIR.blow) row[1] = +E.BLOW;
const ZN = (E.Z ? E.Z.split(',') : ZONES as string[]).filter(k => hasQuests(k as any) && questsFor(k as any, SIDE)); let n = 0;
for (const k of ZN) for (const c of CL) {
  if (n++ % of !== part) continue;
  const lv = +(E.LV ?? Math.max(4, Math.min(60, (ZONE_LEVEL as any)[k] + 2))), seed = 300 + n * 7 + 1000 * +(E.SEED ?? 0), s = character(c, lv, styleFor(c, lv, n), seed, k as any), P = new Play(s);
  const q = zoneQuests(P.s, k as any).find(q => q.kind === 'boss'), lair = zone(P.s.worldSeed).lairs[k as never] as { x: number; z: number } | undefined; if (!q || !lair) continue;
  P.s.givers = [{ quest: q.id, have: 0, status: 'taken', at: 0, where: k, step: 1 }] as any; P.s.quests = 9; P.s.sets = 3;
  for (let i = 0; i < 64; i++) { const d = 11 - (i >> 4) * 1.5, at = { x: lair.x + Math.sin(i * 0.39) * d, z: lair.z + Math.cos(i * 0.39) * d }; if (standable(zone(P.s.worldSeed), at)) { P.s.player.pos = at; break; } }
  P.s.camps.forEach(c => { c.status = 'cleared' as never; c.timer = 1e9; }); P.s.enemies = []; for (let i = 0; i < 30 && P.s.boss === null; i++) P.do({});
  const id = P.s.boss, boss = P.s.enemies.find(e => e.id === id); if (!boss) { appendFileSync(out, JSON.stringify({ c, tier: k, boss: 'none', won: false, t: 0, least: 0 }) + '\n'); continue; }
  const max = mods(P.s).maxHp, t0 = P.ticks; let least = 1; const up = () => P.s.enemies.some(e => e.id === id && e.state !== 'dead');
  for (let i = 0; i < 180 / TICK && P.s.player.hp > 0 && up(); i++) {
    const foe = P.foe(e => e.id === id) ?? P.s.enemies.find(e => e.id === id); if (foe) P.fight(foe); else P.do({});
    least = Math.min(least, Math.max(0, P.s.player.hp) / max);
  }
  appendFileSync(out, JSON.stringify({ c, tier: k, lv, boss: boss.type, won: P.s.player.hp > 0 && !up(), t: +((P.ticks - t0) * TICK).toFixed(1), least: +least.toFixed(2) }) + '\n');
}
