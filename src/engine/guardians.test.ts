// The zones' guardians (guardians.ts): one to a zone, each of his moves works and can be answered.
import { isFight } from './encounters';
import { describe, expect, it } from 'vitest';
import { GUARDIANS, GUARDIAN_IDS, type GuardianId } from './guardians';
import { castName, casting, newGame, step, zoneQuests } from './sim';
import { questsFor } from './maps/pact';
import { seedFor } from './sides';
import { ENEMIES, TICK, bossIn, isBoss, type EnemyType } from './tuning';
import { RARE_CALLS, RARE_MOVES, rareNamed, rareType } from './rares';
import { QUESTS } from './talents';
import { isRift, MAPS } from './maps';
import { placesOf } from './explore';
import { zoneSeed, zone } from './world';
import type { Enemy, GameEvent, Input, State } from './types';

const idle = { move: { x: 0, z: 0 } } as Input;
/** The guardian `gap` m from you out in the open, fighting, you strong enough to stand and watch. */
function face(id: EnemyType, gap: number, over: Partial<Enemy> = {}): State {
  const s = newGame(1), z = zone(s.worldSeed), c = z.camps.find(c => !c.boss && Math.hypot(c.x - z.start.x, c.z - z.start.z) > 30)!;
  s.recent.places = { [z.kind]: placesOf(z).map((_, k) => k) };
  for (const o of s.camps) { o.status = 'cleared'; o.timer = 999; }
  s.level = 60; s.player.pos = { x: c.x, z: c.z }; s.player.maxHp = s.player.hp = 1e6; s.fx = { ...s.fx, dodge: -1, parry: -1, block: -1 };
  const hp = 1e6, at = { x: c.x, z: c.z - gap };
  s.enemies = [{ id: 1, type: id, level: 1, camp: 0, home: at, pos: { ...at }, knock: { x: 0, z: 0 }, facing: 0, hp, maxHp: hp, state: 'chase', t: 0, cd: 0, token: true, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0, ...over }];
  s.nextId = 10;
  return s;
}
function watch(s: State, time: number, until?: (s: State, ev: GameEvent[]) => boolean) {
  const all: GameEvent[] = [];
  for (let k = 0; k < time / TICK; k++) { const r = step(s, idle); s = r.state; all.push(...r.events); if (until?.(s, r.events)) break; }
  return { s, ev: all };
}
const ready = (id: GuardianId, kind: string) => GUARDIANS[id].moves.map(m => (m.kind === kind ? 0 : 99));
const which = (id: GuardianId, kind: string) => GUARDIANS[id].moves.findIndex(m => m.kind === kind);

describe('the guardians', () => {
  it('one to a zone, each its zone\'s only boss quest, a boss with moves of his own', () => {
    const chiefs = GUARDIAN_IDS.filter(g => !GUARDIANS[g].room);
    expect(new Set(chiefs.map(g => GUARDIANS[g].zone)).size).toBe(chiefs.length);
    const s = newGame(1);
    const theirs = newGame(1, zoneSeed(seedFor(1, 'horde'), 'town')); // (a zone only the Horde has quests in)
    for (const g of GUARDIAN_IDS) {
      expect(isBoss(g)).toBe(true); expect(ENEMIES[g].poise).toBe(true); if (!isFight(g)) expect(GUARDIANS[g].moves.length).toBeGreaterThan(1); // (a raid's fight of its own kind: encounters.test.ts)
      if (GUARDIANS[g].room) { expect(MAPS[GUARDIANS[g].zone].bosses!.map(b => b[0])).toContain(g); expect(QUESTS.filter(q => q.id === `guardian_${g}`)).toHaveLength(1); continue; } // (one of a raid's bosses, each with a quest of his own)
      expect(bossIn(GUARDIANS[g].zone, 'forest').boss).toBe(g);
      if (MAPS[GUARDIANS[g].zone].bosses) continue;
      expect(zoneQuests(questsFor(GUARDIANS[g].zone, 'alliance') ? s : theirs, GUARDIANS[g].zone).filter(q => q.kind === 'boss').map(q => q.id)).toEqual(isRift(GUARDIANS[g].zone) ? [] : [`guardian_${g}`]); // (a dungeon's is only its rift's)
      expect(QUESTS.filter(q => q.in === GUARDIANS[g].zone && !q.named)).toHaveLength(1);
    }
  });

  // (a test each: one over all of them took a minute, right on its limit)
  it.each(GUARDIAN_IDS)('%s uses all his moves in a fight, and none stops him fighting', g => {
    const ms = GUARDIANS[g].moves, seen = new Set<number>(); let blows = 0, s = face(g, ms.some(m => m.kind === 'charge') ? 10 : 3);
    for (const left of [1, 0.68, 0.3, 0.2]) { if (seen.size === ms.length && blows >= 10) break; s.enemies[0].hp = s.enemies[0].maxHp * left; const r = watch(s, 24); s = r.s; for (const e of r.ev) { if (e.type === 'move' && e.at === 'land') seen.add(e.move); if (e.type === 'hurt') blows++; } }
    expect([...seen].sort(), g).toEqual(ms.map((_, k) => k)); expect(blows, g).toBeGreaterThanOrEqual(10); // (his own, with nobody called in to add to them)
  });

  it.each(RARE_MOVES.map(m => [m.of[0], m.moves] as const))('a rare elite %s uses all its moves; its ordinary kin have none', (type, moves) => {
    const fight = (over: Partial<Enemy>, lefts = [1, 0.45, 0.2]) => {
      const seen = new Set<number>(); let s = face(type, 8, over);
      const close = (s: State) => { const e = s.enemies.find(e => e.id === 1)!; if (ENEMIES[type].ranged) s.player.pos = { x: e.pos.x, z: e.pos.z + 2 }; return seen.size === moves.length; }; // (a caster stands off, so you keep up with it)
      for (const left of lefts) { if (seen.size === moves.length) break; s.enemies[0].hp = s.enemies[0].maxHp * left; const r = watch(s, 24, close); s = r.s; for (const e of r.ev) if (e.type === 'move' && e.at === 'land') seen.add(e.move); }
      return [...seen].sort();
    };
    expect(fight({ rare: 'Old One' })).toEqual(moves.map((_, k) => k)); expect(fight({}, [0.2])).toEqual([]);
  });

  it('an area move lands on you within its ring, and not outside it', () => {
    const k = which('fozruk', 'nova'), m = GUARDIANS.fozruk.moves[k]; if (m.kind !== 'nova') throw 0;
    const s = face('fozruk', 3, { cds: ready('fozruk', 'nova') }), r = watch(s, 5, (_, ev) => ev.some(e => e.type === 'move' && e.at === 'land'));
    expect(r.ev.some(e => e.type === 'hurt')).toBe(true);
    const far = face('fozruk', 3, { state: 'windup', move: k, t: 0.01, windT: m.time }); far.player.pos.z += m.radius;
    expect(watch(far, 0.1).ev.filter(e => e.type === 'hurt')).toHaveLength(0);
  });

  it('a charge covers the ground to you and lands one blow', () => {
    const r = watch(face('hogger', 11, { cds: ready('hogger', 'charge') }), 4, (_, ev) => ev.some(e => e.type === 'move' && e.at === 'land'));
    expect(r.ev.filter(e => e.type === 'hurt')).toHaveLength(1);
    expect(Math.hypot(r.s.enemies[0].pos.x - r.s.player.pos.x, r.s.enemies[0].pos.z - r.s.player.pos.z)).toBeLessThan(3);
  });

  it('Hogger eats below half health: the cast has a name to interrupt, and gives his health back if it isn\'t', () => {
    const start = face('hogger', 2, { cds: ready('hogger', 'heal') }); start.enemies[0].hp = start.enemies[0].maxHp * 0.34;
    const cast = watch(start, 1); const e = cast.s.enemies[0];
    expect(casting(e)).toBe(true); expect(castName(e)).toBe('Eating');
    expect(watch(cast.s, 4).s.enemies[0].hp).toBeGreaterThan(start.enemies[0].hp);
    e.state = 'stunned'; e.t = 1; const cut = watch(cast.s, 4);
    expect(cut.ev.some(x => x.type === 'interrupted')).toBe(true); expect(cut.s.enemies[0].hp).toBeLessThanOrEqual(e.hp);
  });

  // Whoever summons, hatches or is joined by help in his own fight in WoW, by the wiki's page on each (Steve 2026-12-27: "it shouldn't be a general rule that they all do").
  const CALLERS = `princekeleseth dalronn anomalus krikthir nadox trollgore novos kingdred zuramat sladran volkhan salramm paletress omor steamrigger anzu vorpil sepethrea sarannis freywinn laj vexallus
    hydrospawn immolthar kromcrush willey nerubenkan baelgar angerforge flamelash smolderweb solakar antusul celebras aggem nandos roogug hogger bangalash zalazane banehollow alzzin wyrmthalak vancleeve gandling helculer araj amnennar thermaplugg archaedus rivendere
    blackknight dimensius vazruden kargath blackstalker shaffar maladaar pathaleon warpsplinter skyriss kaelthas ymiron eregos anubarak
    volazj sjonnir trialknight devourer ragnarros razorgorr nefarion onyxea venoxis jeklikk marlii thekall arlokk hazzarah jindoo
    hakkarr rajax moamm buruu ayamis skeramm fankris viscidius veknilosh veklorr ourro cthunn anubrekhan maexna
    nothh lothebb gothikk grobulus glutt kelthuzadd curattor shadearan illhooff nightbayne malchezzar olmm hydross lurkerbelow
    morogrim vashj alar solarian kaelthass anetheron azgalor shadeakama teron reliquary illidan janalai halazzi felmyst
    muru kiljaeden tenebron malygos zarithrian ignis xt molgeim auriaya freya mimiron algalon yoggsaron gormok
    jaraxxus anubarakk deathwhisper saurfang rotface putricide svalna lichking`.split(/\s+/);
  it('only those who call help in WoW do, once at each mark; the rest fight alone', () => {
    expect(GUARDIAN_IDS.filter(g => GUARDIANS[g].moves.some(m => m.kind === 'call')).sort()).toEqual([...CALLERS].sort());
    for (const m of RARE_MOVES) expect(m.moves.some(m => m.kind === 'call'), m.of[0]).toBe(false);
    for (const [g, n] of [['alzzin', 4], ['herod', 0]] as const) {
      const s = face(g, 2, { cds: [99, 99, 99, 99] }); s.enemies[0].hp *= 0.48;
      expect(watch(s, 6).s.enemies.length - 1, g).toBe(n);
    }
  });
  it.each(Object.entries(RARE_CALLS))('%s calls its help, by name', (name, call) => {
    if (call.kind !== 'call') throw 0;
    const s = face(rareType(rareNamed(name)!), 2, { rare: name }); s.enemies[0].hp *= call.at[0] - 0.01;
    expect(watch(s, 2).s.enemies.filter(e => e.id !== 1).map(e => e.type)).toEqual([call.type]);
  });
});
