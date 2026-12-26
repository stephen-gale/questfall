import { Play, SIDE, character, styleFor, zoneQuests, QUESTS, killQuest, boardAt, zone, GUARDIANS, ENEMIES, TICK, D } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { ZONES } from '../../src/engine/world';
import { hasQuests } from '../../src/engine/maps';
import { questsFor } from '../../src/engine/maps/pact';
import { ZONE_LEVEL } from '../../src/engine/tuning';
import { mobScale } from '../../src/engine/talents';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/play.jsonl';
const CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], ZN = (E.Z ? E.Z.split(',') : ZONES as string[]).filter(k => hasQuests(k as any) && questsFor(k as any, SIDE)); // (a dungeon is a rift: rift.ts; nor where only the other side has a town)
const todo = ZN.flatMap((k, zi) => CL.map(c => ({ c, k, zi, ci: CLASSES.indexOf(c) })));
let n = 0;
for (const { c, k, zi, ci } of todo) {
  if (n++ % of !== part) continue;
  const raid = false, level = +(E.LV ?? 0) || (raid ? 60 : Math.max(4, Math.min(60, (ZONE_LEVEL as any)[k]))), style = E.STYLE ?? styleFor(c, level, zi + ci), t0 = Date.now();
  const row: any = { c, k, level, style }; let P: Play | undefined;
  try {
    const s = character(c, level, style, 100 + zi * 9 + ci + 1000 * +(E.SEED ?? 0), 'town', E.HOW ?? (raid ? 'blue' : 'green')); P = new Play(s);
    if (E.DODGE === '0') P.dodge = false;
    // Which quests: one of the zone's fights, a different one for each class, and its boss.
    const all = zoneQuests(s, k as any), fights = all.filter(q => killQuest(q) || q.kind === 'wanted'), bosses = all.filter(q => q.kind === 'boss'), boss = bosses[+(E.BOSS ?? ci) % Math.max(1, bosses.length)]; // (a raid has several: BOSS picks one)
    row.offers = [fights.length, boss?.id];
    const asked = E.QUEST ? fights.filter(q => q.id.startsWith(E.QUEST!)) : fights, q = asked.length && E.ONLY !== 'boss' ? asked[(ci + zi) % asked.length] : undefined; // (QUEST: only those whose id starts so: `assault`)
    s.quests = 9; s.sets = 3; s.givers = [q, boss].filter(Boolean).map((x, at) => ({ quest: x!.id, have: 0, status: 'offer', at, where: k, step: 1 })) as any;
    // Walked to the flight master by the arrow, flown, and taken at the settlement's board (which would draw its own, so they're put in by hand).
    const walk = (to: any, near: number, secs: number) => { for (let i = 0; i < secs / TICK && D(to, P!.s.player.pos) > near; i++) P!.toward(to, i); return D(to, P!.s.player.pos) <= near; };
    const mine = P.s.givers; P.s.givers = [];
    if (!walk(zone(P.s.worldSeed).flight.at, 3, 90)) P.note('cannot reach the flight master');
    P.do({ fly: k }); for (let i = 0; i < 200 / TICK && P.s.player.flight; i++) P.do({});
    if (zone(P.s.worldSeed).kind !== k) { P.note('never landed'); throw new Error('never landed'); }
    if (!boardAt(P.s) || !walk(boardAt(P.s)!, 2.5, 60)) P.note('cannot reach the board');
    P.do({ board: k }); P.s.givers = mine.map(g => ({ ...g, status: 'taken' as const }));
    row.fly = Math.round(P.ticks * TICK);
    const idx = (id?: string) => P!.s.givers.findIndex(g => g.quest === id), st = (id?: string) => P!.s.givers[idx(id)]?.status;
    if (q) {
      const t = P.ticks, d = P.deaths, kk = P.kills, i = idx(q.id), need = () => P!.s.givers[i]?.need;
      const want = (e: any) => q.from.includes(e.type) || (q.kind === 'wanted' && !!e.named);
      const ok = P.play(+(E.MAX ?? 900), () => st(q.id) !== 'taken', undefined, want);
      row.quest = { id: q.id, kind: q.kind, ok, t: Math.round((P.ticks - t) * TICK), deaths: P.deaths - d, kills: P.kills - kk, need: need(), have: P.s.givers[i]?.have };
      if (!ok) P.s.givers[i].status = 'done' as any;
    }
    const bossFight = (type: string, goal: () => any, over: () => boolean) => {
      let t = 0, d = P!.deaths, seen = 0, lowest = 1, tries = 0; const start = P!.ticks;
      const spy = () => { const b = P!.s.enemies.find(e => e.type === type); if (b && b.state !== 'dead' && P!.hostile(b)) { t++; seen = Math.max(seen, b.maxHp); lowest = Math.min(lowest, b.hp / b.maxHp); } return over() || P!.deaths - d >= 4; };
      const ok = P!.play(700, spy, goal, e => e.type === type) && over(); void tries;
      return { boss: type, ok, fight: +(t * TICK).toFixed(0), deaths: P!.deaths - d, left: ok ? 0 : +lowest.toFixed(2), t: Math.round((P!.ticks - start) * TICK) };
    };
    if (boss) {
      const type = boss.from[0];
      row.boss = bossFight(type, undefined as any, () => st(boss.id) !== 'taken');
    }
    if (raid) { row.captains = []; for (const def of zone(P.s.worldSeed).camps.filter(x => x.boss)) { let down = false; const typ = def.enemies[0];
      row.captains.push(bossFight(typ, () => { const e = P!.s.enemies.find(x => x.type === typ && x.state !== 'dead'); return e ? e.pos : { x: def.x, z: def.z }; }, () => down ||= P!.notes.some(x => x.what === '=down ' + typ))); } }
    // Back to the board by the arrow, handed in, the next three up; then home by the Hearthstone.
    if (P.s.phase === 'fight') {
      P.s.givers = P.s.givers.map(g => ({ ...g, status: 'done' as const, have: g.need ?? g.have }));
      const sets = P.s.sets ?? 0, by = () => D(boardAt(P!.s)!, P!.s.player.pos) < 2.5 && !P!.foe();
      if (!P.play(400, by)) P.note('cannot reach the board after');
      P.do({ board: k }); P.wait(4); if ((P.s.sets ?? 0) <= sets) P.note('board did not take them in'); if (P.s.givers.filter(g => g.where === k).length !== 3) P.note('board not restocked', JSON.stringify(P.s.givers));
      row.back = Math.round(P.ticks * TICK);
      for (let a = 0; a < 6 && zone(P.s.worldSeed).kind !== 'town'; a++) { P.play(30, () => !P!.foe()); P.do({ hearth: true }); for (let i = 0; i < 3 / TICK && zone(P.s.worldSeed).kind !== 'town'; i++) P.do({}); }
      if (zone(P.s.worldSeed).kind !== 'town') P.note('hearthstone never took');
    }
  } catch (e: any) { row.error = String(e.stack ?? e).slice(0, 700); }
  if (P) Object.assign(row, { mins: +(P.ticks * TICK / 60).toFixed(1), deaths: P.deaths, kills: P.kills, notes: P.notes.filter(x => !x.what.startsWith('=')), killers: P.killers, casts: P.casts, refused: P.refused, end: P.s.level, ms: Date.now() - t0 });
  appendFileSync(out, JSON.stringify(row) + '\n');
}
