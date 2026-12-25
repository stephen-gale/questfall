import { Play, character, styleFor, zoneQuests, QUESTS, killQuest, boardAt, zone, GUARDIANS, ENEMIES, TICK, D } from './lib';
import { CLASSES, type ClassId } from '../../src/engine/loot';
import { ZONES } from '../../src/engine/world';
import { hasQuests } from '../../src/engine/maps';
import { ZONE_LEVEL } from '../../src/engine/tuning';
import { mobScale } from '../../src/engine/talents';
import { appendFileSync } from 'fs';
const E = process.env, [part, of] = (E.PART ?? '0/1').split('/').map(Number), out = E.OUT ?? '/tmp/play.jsonl';
const CL = (E.CL ?? CLASSES.join()).split(',') as ClassId[], ZN = (E.Z ? E.Z.split(',') : ZONES as string[]).filter(k => hasQuests(k as any)); // (a dungeon is a rift: rift.ts)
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
    // Taken at the board, walked to the flight master by the arrow, flown.
    const b = boardAt(s)!; const walk = (to: any, near: number, secs: number) => { for (let i = 0; i < secs / TICK && D(to, P!.s.player.pos) > near; i++) P!.toward(to, i); return D(to, P!.s.player.pos) <= near; };
    if (!walk(b, 2.5, 60)) P.note('cannot reach the board');
    // (takeBounty would redraw one zone's second quest, so they're taken by hand here.)
    for (const g of P.s.givers) { const d = QUESTS.find(x => x.id === g.quest)!; void d; }
    P.do({ board: 'town' }); P.s.givers = P.s.givers.map((g, i) => ({ ...g, quest: [q, boss].filter(Boolean)[i]!.id, status: 'taken' as const }));
    if (!walk(zone(P.s.worldSeed).flight.at, 3, 90)) P.note('cannot reach the flight master');
    P.do({ fly: k }); for (let i = 0; i < 200 / TICK && P.s.player.flight; i++) P.do({});
    if (zone(P.s.worldSeed).kind !== k) { P.note('never landed'); throw new Error('never landed'); }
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
    // Home by the Hearthstone, and handed in at the board.
    if (P.s.phase === 'fight') {
      for (let a = 0; a < 6 && zone(P.s.worldSeed).kind !== 'town'; a++) { P.play(30, () => !P!.foe()); P.do({ hearth: true }); for (let i = 0; i < 3 / TICK && zone(P.s.worldSeed).kind !== 'town'; i++) P.do({}); }
      if (zone(P.s.worldSeed).kind !== 'town') P.note('hearthstone never took');
      else { P.s.givers = P.s.givers.map(g => ({ ...g, status: 'done' as const, have: g.need ?? g.have })); if (!walk(boardAt(P.s)!, 2.5, 60)) P.note('cannot reach the board after'); const sets = P.s.sets ?? 0, lv = P.s.level; P.do({ board: 'town' }); P.wait(4); if ((P.s.sets ?? 0) <= sets) P.note('board did not take them in'); if (P.s.givers.length !== 3 && P.s.level < 60 || !P.s.givers.length) if (P.s.givers.some(g => g.where !== 'town')) P.note('board not restocked', String(P.s.givers.length)); void lv; }
    }
  } catch (e: any) { row.error = String(e.stack ?? e).slice(0, 700); }
  if (P) Object.assign(row, { mins: +(P.ticks * TICK / 60).toFixed(1), deaths: P.deaths, kills: P.kills, notes: P.notes.filter(x => !x.what.startsWith('=')), killers: P.killers, casts: P.casts, refused: P.refused, end: P.s.level, ms: Date.now() - t0 });
  appendFileSync(out, JSON.stringify(row) + '\n');
}
