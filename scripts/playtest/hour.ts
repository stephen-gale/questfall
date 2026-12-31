import { Play, D, SIDE, boardAt, zone, TICK, QUESTS, tal } from './lib';
import { con } from '../../src/engine/talents';
import { RACE_CITY, RACE_HOME, homeSeed, type RaceId } from '../../src/ui/races';
import { newGame, bountiesReady, isErrand, setStyle, trainerOf, flights, zoneLevelOf } from '../../src/engine/sim';
import { zoneSeed } from '../../src/engine/world';
import { CLASSES, starterGear, slotsFor, usable, type ClassId } from '../../src/engine/loot';
import { ABILITIES, PROFESSIONS } from '../../src/engine/tuning';
import { WAKING } from '../../src/engine/risen';
import { xpToNext } from '../../src/engine/talents';
import { parseProfile, buildOf, addItem, compare, equip, toTrain, trainPrice, trainNext, sellJunk } from '../../src/ui/profile';
import { appendFileSync } from 'fs';
// A new character's first hour, as a newcomer plays it: a white zone (COL=green or red for another), its board, quests by the arrow, the board, home when there's something to train, again. CL= classes, MAX= minutes, SEED=, OUT=. CRAFTS=1: with professions on, counting the materials that come in.
if (process.env.CRAFTS) PROFESSIONS.on = true;
const E = process.env, out = E.OUT ?? '/tmp/hour.jsonl', MAX = +(E.MAX ?? 60) * 60 / TICK, RACE = (E.RACE ?? (SIDE === 'horde' ? 'orc' : 'human')) as RaceId; // (RACE=: whose starting zone they wake in; SIDE= must be its side)
for (const cls of (E.CL ?? CLASSES.join()).split(',') as ClassId[]) {
  const risen = cls === 'dreadknight', HOME = risen ? WAKING.zone : RACE_HOME[RACE]; // (a Death Knight wakes in the Scarlet Enclave, on quests of their own: risen.ts)
  const t00 = Date.now(), pr: any = { ...parseProfile(null), cls, trained: [], ranks: {}, gold: 0, skills: [], worn: { ...starterGear(cls) }, bag: [] };
  const seed = +(E.SEED ?? 3), P = new Play(newGame(seed, zoneSeed(homeSeed(seed, RACE), HOME), { ...buildOf(pr), level: 1, xp: 0, bounty: true, ...(risen ? { risen } : { lands: true }), city: RACE_CITY[RACE] } as any));
  const got = { hand: 0, kill: 0, find: 0 }, lv: any[] = [], sum = { ...got }; let killLv = 0; // (XP by where it's from, each level's: handed in at the board, kills, places found; killLv: kills' XP so far, in levels)
  const quests: any[] = [], train: string[] = [], dry: string[] = []; const T: any = {}, mats: Record<string, number> = {}; let mark: any = null, items: string[] = [];
  const now = () => +(P.ticks * TICK / 60).toFixed(1);
  const sync = () => { const b: any = buildOf(pr); P.s.kit = b.kit; P.s.trained = [...pr.trained]; P.s.ranks = { ...pr.ranks }; setStyle(P.s, P.s.style); };
  const orig = P.do.bind(P); let mode = 'town', seen = 1, k0 = 0, tl = 0, low = 1;
  (P as any).do = (i: any) => {
    const was = P.s.level, ev = orig(i) as any[]; T[mode] = (T[mode] ?? 0) + TICK; if (P.ticks > MAX) throw 'time';
    if (P.s.player.hp > 0) low = Math.min(low, P.s.player.hp / P.s.player.maxHp);
    for (const e of ev) { if (e.type === 'xp') { const k = !e.quest ? 'kill' : mode === 'quest' ? 'find' : 'hand'; got[k] += e.amount; sum[k] += e.amount / xpToNext(was); if (k === 'kill') killLv += e.amount / xpToNext(was); }
      if (e.type === 'mats') for (const [k, v] of Object.entries(e.got)) { mats[k] = (mats[k] ?? 0) + (v as number); mats[`from ${e.from}`] = (mats[`from ${e.from}`] ?? 0) + (v as number); }
      if (e.type === 'coin') pr.gold += e.amount;
      if (e.type === 'pickup') { if (e.item.kind === 'junk') pr.gold += e.item.value ?? 1; else { const was = JSON.stringify(pr.worn); addItem(pr, e.item); for (const it of [...pr.bag]) if (compare(pr, it) === 'up') equip(pr, it.id); items.push(`${now()} L${P.s.level} ${e.item.rarity ?? ''} ${e.item.name}${was !== JSON.stringify(pr.worn) ? ' worn' : ''}`); sync(); } } }
    if (P.s.level !== seen) { seen = pr.level = P.s.level; P.s.talents = tal(cls, seen); sync(); lv.push({ to: seen, at: now(), took: +(now() - tl).toFixed(1), kills: P.kills - k0, low: +low.toFixed(2), deaths: P.deaths, xp: { ...got } }); got.hand = got.kill = got.find = 0; tl = now(); k0 = P.kills; low = 1; if (!toTrain(pr).length) dry.push('L' + seen); }
    return ev; };
  const walk = (to: any, near: number, secs = 90) => { for (let i = 0; i < secs / TICK && D(to, P.s.player.pos) > near; i++) P.toward(to, i); if (D(to, P.s.player.pos) > near) P.note('cannot reach', JSON.stringify(to)); };
  // Which zone next, as a player picks off the flight master's list: their race's own first, then a white one not been to if there is one; COL=green or red for those who like it otherwise.
  const COL = E.COL ?? 'white', been = new Set<string>([HOME]);
  const colour = (k: any) => con(zoneLevelOf(P.s, k), P.s.level), near = (k: any) => Math.abs(zoneLevelOf(P.s, k) - P.s.level);
  const pick = () => { const all = flights(P.s).filter(k => k !== 'town'), of = (c: string) => all.filter(k => colour(k) === c); let l = of(COL); if (!l.length) l = of('white'); if (!l.length) { P.note('no white zone', `L${P.s.level}`); l = all; }
    const fresh = l.filter(k => !been.has(k)); return (fresh.length ? fresh : l).sort((a, b) => near(a) - near(b))[0]; };
  const zones: any[] = [`${HOME} (1) L1 0m`]; let at: string = HOME;
  const fly = (k: any) => { mode = 'town'; walk(zone(P.s.worldSeed).flight.at, 3); mode = 'fly'; P.do({ fly: k }); for (let i = 0; i < 200 / TICK && P.s.player.flight; i++) P.do({}); if (zone(P.s.worldSeed).kind !== k) { P.note('never landed', k); throw 'time'; } };
  try { while (true) {
    mode = 'town';
    const tr: any = trainerOf(P.s), can = () => toTrain(pr).find(id => trainPrice(id) <= pr.gold);
    if (pr.bag.length) sellJunk(pr);
    if (tr && (can() || P.s.givers.some(g => g.quest === 'trainer'))) { walk({ x: tr.x, z: tr.z + 7 }, 4); P.do({ visit: 'trainer' }); P.wait(3); for (let w; (w = can());) { pr.gold -= trainPrice(w); trainNext(pr, w); if (!pr.trained.includes(w)) pr.trained.push(w); sync(); train.push(`${ABILITIES[w].name} L${P.s.level} ${now()}m`); } }
    if (P.s.givers.some(g => g.quest === 'market')) P.do({ visit: 'market' } as any);
    if (P.s.givers.some(g => isErrand(g.quest))) P.note('errand never done', JSON.stringify(P.s.givers));
    // On to the zone (the same one while its colour holds, or there are quests left in hand), and its board, set after set, till there's something to train.
    if (!at || !P.s.givers.some(g => g.where === at && g.status !== 'offer') && colour(at) !== COL && (COL === 'red' || colour(at) !== 'red')) { at = pick(); been.add(at); zones.push(`${at} (${zoneLevelOf(P.s, at as any)}) L${P.s.level} ${now()}m`); }
    if (zone(P.s.worldSeed).kind !== at) fly(at);
    for (let q = 0; q < 12; q++) {
      const g = P.s.givers.find(g => g.status === 'taken' && g.where === at);
      if (!g && P.s.givers.some(g => g.risen)) break; // (sent to the trainer)
      if (!g) {
        mode = 'board'; const n = P.s.sets ?? 0; P.wait(0.6); walk(boardAt(P.s)!, 2.5); for (let i = 0; i < 6 && P.foe(); i++) P.play(20, () => !P.foe()); P.do({ board: at }); P.wait(4);
        if ((P.s.sets ?? 0) > n) { if (can() || pr.bag.length > 20 || colour(at) !== COL) break; P.do({ board: at }); P.wait(1); }
        if (!P.s.givers.some(g => g.status === 'taken' && g.where === at)) { if (++P.lost > 20) { P.note('board gave nothing', JSON.stringify(P.s.givers)); throw 'time'; } P.play(10, () => !P.foe()); }
        continue;
      }
      mode = 'quest'; const a = P.ticks, x = killLv, k = P.kills, d = P.deaths, id = g.quest, first = !pr.trained.length;
      const st = () => P.s.givers.find(x => x.quest === id)?.status, stop = () => st() !== 'taken' || (first && !!can() && !P.foe());
      const def = QUESTS.find(q => q.id === id)!, from = def.from as string[]; P.only = id;
      const ok = P.play(1200, stop, undefined, e => from.includes(e.type)); P.only = null;
      quests.push(`${id}@${g.where} ${def.kind} ${now()}m ${((P.ticks - a) * TICK / 60).toFixed(1)}min ${P.kills - k}k ${P.deaths - d}d ${(killLv - x).toFixed(2)}lv ${P.s.givers.find(x => x.quest === id)?.have ?? '-'}/${P.s.givers.find(x => x.quest === id)?.need ?? g.need}${st() === 'taken' ? ' (left)' : ''}`);
      if (!ok) { P.note('quest never done', id); P.s.givers = P.s.givers.filter(x => x.quest !== id); }
      if (first && can()) break;
    }
    mode = 'home'; for (let q = 0; q < 40 && zone(P.s.worldSeed).kind !== 'town'; q++) { P.play(60, () => P.s.player.hp > 0 && P.s.phase !== 'ghost' && !P.foe()); P.do({ hearth: true }); for (let i = 0; i < 3 / TICK && zone(P.s.worldSeed).kind !== 'town'; i++) P.do({}); }
  } } catch (e: any) { if (e !== 'time') P.note('ERROR', String(e.stack ?? e).slice(0, 500)); }
  appendFileSync(out, JSON.stringify({ cls, seed, level: P.s.level, mins: now(), T: Object.fromEntries(Object.entries(T).map(([k, v]) => [k, +(v as number / 60).toFixed(1)])), mats: E.CRAFTS ? mats : undefined, levels: Object.fromEntries(Object.entries(sum).map(([k, v]) => [k, +v.toFixed(1)])), deaths: P.deaths, killers: P.killers, gold: pr.gold, lv, zones, quests, train, dry, items, casts: P.casts, notes: P.notes.filter(n => !n.what.startsWith('=')), ms: Date.now() - t00 }) + '\n');
}
