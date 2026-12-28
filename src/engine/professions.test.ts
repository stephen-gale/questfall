// Professions (professions.ts, gather.ts): built, and off until PROFESSIONS.on.
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { gatherSpots } from './gather';
import { CLASSES, CLASS_GEAR, PRIMARY, usable, type ClassId } from './loot';
import { hasQuests } from './maps';
import { EPICS, LINES, MATS, MAT_KINDS, PLACES, PROFESSION_IDS, asMats, asWorks, bank, bestMakeable, covers, disenchant, epicCost, epicsFor, forge, forgeCost, leavings, lineCost, lineFx, lineLock, linesFor, makeEpic, makeGlyph, makeLine, makerOf, mat, matName, nextTier, noWorks, pay, ranksOf, setGlyph, tierHere, titleOf, transmute, worksFx, type Mats, type Works } from './professions';
import { questMats, step } from './sim';
import { allFx, glyphable, mods, QUESTS } from './talents';
import { ABILITIES, ENEMIES, PROFESSIONS, type AbilityId, type EnemyType } from './tuning';
import type { GameEvent, State } from './types';
import { CELL, ZONES, zone, zoneSeed } from './world';
import { arena, idle, kill, newGame, run, secs, sure, take } from './testkit';

/** Everything a class can have made, the best of each, its first line on each place. */
export const full = (cls: ClassId): Works => { const w = noWorks(); for (const l of linesFor(cls)) { const on = w.on[l.place]; makeLine(w, l, ranksOf(l).pop()!); if (on) w.on[l.place] = on; } return w; };
const working = (s: State, w: Works) => { s.works = w; s.fx = allFx(s); s.player.maxHp = mods(s).maxHp; return s; };
const matsOf = (ev: GameEvent[]) => ev.filter(e => e.type === 'mats');

describe('switched off', () => {
  it('nothing is earned, nothing counts and nothing is kept', () => {
    expect(PROFESSIONS.on).toBe(false);
    const w = full('knight'), s = newGame(1, undefined, { level: 60, works: w });
    expect(s.works).toBeUndefined(); expect(worksFx(w)).toEqual({});
    const before = mods(s); expect(mods(working(s, w))).toEqual({ ...before, cooldown: expect.anything(), charges: expect.anything(), skill: expect.anything(), cost: expect.anything(), rank: expect.anything(), rankN: expect.anything(), knows: expect.anything() });
    const k = kill(arena(['wolf', 0, -1.2])); expect(matsOf(k.events)).toEqual([]); expect(k.s.picked).toBeUndefined();
    expect(questMats(s, s.givers[0])).toBeNull();
  });
});

describe('switched on', () => {
  beforeEach(() => { PROFESSIONS.on = true; });
  afterEach(() => { PROFESSIONS.on = false; });

  it('every material has a name, every mob leaves one, and every kind of material is left by something', () => {
    expect(new Set(MATS.map(matName)).size).toBe(MATS.length);
    const left = new Set((Object.keys(ENEMIES) as EnemyType[]).map(leavings));
    expect([...MAT_KINDS].filter(k => k !== 'gem' && !left.has(k))).toEqual([]); // (gems come up with the ore)
    expect(leavings('wolf')).toBe('leather'); expect(leavings('murloc')).toBe('fish'); expect(leavings('kobold')).toBe('ore');
    expect(asMats({ ore1: 3, junk: 4, fish2: -1, gem3: 'x' })).toEqual({ ore1: 3 });
  });
  it('the old world gives your level\'s, Outland and Northrend their own', () => {
    expect([4, 15, 30, 45, 60].map(l => tierHere('plains', l))).toEqual([1, 2, 3, 4, 4]);
    expect(tierHere('nagrand', 60)).toBe(5); expect(tierHere('icecrown', 60)).toBe(6);
  });
  it('a quest pays its mobs\' kind on being handed in', () => {
    const q = QUESTS.find(x => x.kind === 'slay' && x.from.length && hasQuests(x.ground ?? 'forest'))!, s = take(newGame(1, undefined, { level: 20 }), q.id);
    expect(questMats(s, s.givers[0])).toEqual({ [mat(leavings(q.from[0]), tierHere(s.givers[0].where, 20))]: PROFESSIONS.quest, [mat('gem', tierHere(s.givers[0].where, 20))]: PROFESSIONS.questGem });
  });
  it('mobs now and then leave one, never more often than said', () => {
    let got = 0; const most = 60;
    for (let n = 0; n < most; n++) { const s = sure(arena(['wolf', 0, -1.2])); s.seed = Math.imul(n + 1, 0x9e3779b9); got += matsOf(kill(s).events).length; }
    expect(got).toBeGreaterThan(0); expect(got).toBeLessThan(most * PROFESSIONS.kill * 3);
  });
  it('every open zone has veins and herbs, on open ground and apart; pools only in the water', () => {
    const short: string[] = [];
    for (const k of ZONES.filter(hasQuests)) {
      const seed = zoneSeed(7, k), all = gatherSpots(seed), cave = zone(seed).dungeons[0];
      for (const kind of ['ore', 'herb'] as const) if (all.filter(o => o.kind === kind).length < 3) short.push(`${k} ${kind}`);
      for (const o of all) {
        const c = `${Math.floor(o.x / CELL)},${Math.floor(o.z / CELL)}`;
        if (!cave.open.has(c) || cave.lava.has(c) || cave.water.has(c) !== (o.kind === 'fish')) short.push(`${k} ${o.kind} at ${c}`);
      }
      for (const a of all) for (const b of all) if (a !== b && Math.hypot(a.x - b.x, a.z - b.z) < PROFESSIONS.gap) short.push(`${k} too near`);
    }
    expect(short).toEqual([]);
  }, 120000);
  it('a vein is mined as you run up to it, once, and is back in a while', () => {
    const s = newGame(1, zoneSeed(7, 'plains'), { level: 20 }), at = gatherSpots(s.worldSeed).findIndex(o => o.kind === 'ore'), o = gatherSpots(s.worldSeed)[at];
    s.player.pos = { x: o.x + 1, z: o.z };
    const r = run(s, secs(1)), m = matsOf(r.events);
    expect(m).toHaveLength(1); expect(Object.keys((m[0] as { got: Mats }).got)[0]).toBe('ore2');
    expect(r.s.picked!.plains![at]).toBeGreaterThan(PROFESSIONS.back - 2);
    r.s.picked!.plains![at] = 0.5; expect(matsOf(run(r.s, secs(1)).events)).toHaveLength(1);
  });
  it('a gatherer\'s rank brings in more, and the count climbs', () => {
    const store: Mats = {}, by = {}; bank(store, by, { ore1: 10, cloth1: 2 }); expect(store).toEqual({ ore1: 10, cloth1: 2 }); expect(by).toEqual({ mining: 10 });
    const top = { mining: 5000 }; expect(bank({}, top, { ore1: 10 })).toEqual({ ore1: 15 }); expect(titleOf('mining', noWorks(), top)).toBe(5); expect(titleOf('fishing', noWorks(), top)).toBe(-1);
  });

  it('every profession that makes has something for some class, and every class something on every place but the edge cases', () => {
    const makers = new Set([...LINES.map(l => l.prof), ...CLASSES.flatMap(c => CLASS_GEAR[c].kinds.map(k => makerOf(c, k).prof)), 'mining', 'herbalism', 'skinning', 'fishing']);
    expect(PROFESSION_IDS.filter(p => !makers.has(p))).toEqual([]);
    expect(new Set(LINES.map(l => l.id)).size).toBe(LINES.length);
    for (const c of CLASSES) expect(PLACES.filter(p => !linesFor(c).some(l => l.place === p))).toEqual([]);
    for (const l of LINES) for (const [a, b] of ranksOf(l).slice(1).map((t, n) => [ranksOf(l)[n], t] as const)) for (const [k, v] of Object.entries(lineFx(l, b))) expect(v).toBeGreaterThan((lineFx(l, a) as Record<string, number>)[k]);
  });
  it('made once, kept, and swapped for nothing; the old world\'s made outright, Outland\'s and Northrend\'s on top', () => {
    const w = noWorks(), l = LINES.find(x => x.id === 'striking')!, fiery = LINES.find(x => x.id === 'fiery')!;
    expect(lineLock(w, l, 4, 44)).toBe('Level 45'); expect(lineLock(w, l, 4, 60)).toBeNull(); expect(lineLock(w, l, 5, 60)).toBe('Needs Superior Striking');
    expect(nextTier(w, l, 60)).toBe(4); expect(nextTier(w, l, 1)).toBe(1);
    const c = lineCost(l, 4), store: Mats = { ...c.mats }; expect(covers(store, c.coin, c)).toBe(true); expect(covers(store, c.coin - 1, c)).toBe(false);
    expect(bestMakeable(w, l, 60, store, 1e9)).toBe(4); expect(bestMakeable(w, l, 60, {}, 1e9)).toBeNull();
    pay(store, c); expect(store).toEqual({});
    makeLine(w, l, 4); makeLine(w, fiery, 3); expect(w.on.weapon).toBe('fiery'); w.on.weapon = 'striking'; expect(worksFx(w)).toEqual(lineFx(l, 4));
    expect(asWorks(JSON.parse(JSON.stringify(w)), 'knight')).toEqual(w); expect(asWorks(w, 'mage').made).toEqual({ fiery: 3 }); // (the Knight's own is no caster's)
  });
  it('all of it together is about one tier of armour, for every class', () => {
    for (const cls of CLASSES) {
      const s = newGame(1, undefined, { level: 60, cls }), a = mods(s), b = mods(working(s, full(cls)));
      const dealt = b.out / a.out * (1 + b.crit * (b.critMult - 1)) / (1 + a.crit * (a.critMult - 1)) * b.speed / a.speed, hp = b.maxHp / a.maxHp;
      expect(dealt).toBeGreaterThan(1.15); expect(dealt).toBeLessThan(1.4); expect(hp).toBeGreaterThan(1.1); expect(hp).toBeLessThan(1.3);
    }
  });
  it('enchantments go off on blows: fire, a little health, and a rally counted in blows', () => {
    const go = (id: string, tier: 4 | 5 | 6) => { const w = noWorks(); makeLine(w, LINES.find(l => l.id === id)!, tier); const s = sure(working(arena(['brute', 0, -1.4]), w)); s.fx = { ...s.fx, expertise: 1 }; s.enemies[0].hp = s.enemies[0].maxHp = 1e7; s.player.hp = s.player.maxHp * 0.5; return run(s, secs(60), { strike: true }).events.filter(e => e.type === 'proc').map(e => (e as { what: string }).what); };
    expect(new Set(go('fiery', 6))).toEqual(new Set(['burn'])); expect(new Set(go('lifesteal', 6))).toEqual(new Set(['drain'])); expect(new Set(go('crusader', 6))).toEqual(new Set(['rally']));
  }, 120000);
  it('a glyph makes one move better: three set at most, and none for the interrupt', () => {
    for (const cls of CLASSES) for (const id of glyphable(cls)) {
      const s = newGame(1, undefined, { level: 60, cls }), a = mods(s).skill, before = { ...a(id) }, w = noWorks(); makeGlyph(w, id, 60); s.works = w;
      const after = mods(s).skill(id); expect(after.damage + after.cooldown, `${cls} ${id}`).toBeGreaterThan(before.damage + before.cooldown);
    }
    const w = noWorks(); for (const id of glyphable('knight').slice(0, 5)) makeGlyph(w, id, 60);
    expect(w.set).toHaveLength(3); setGlyph(w, w.set![0], 60); expect(w.set).toHaveLength(2); expect(w.glyphs).toHaveLength(5);
    const low = noWorks(); makeGlyph(low, 'heroic' as AbilityId, 10); expect(low.set ?? []).toEqual([]); expect(ABILITIES.heroic).toBeTruthy();
  });

  it('gear can be made for any slot at any level: a blue you can wear; the famous epics at 60', () => {
    for (const cls of CLASSES) for (const kind of CLASS_GEAR[cls].kinds) {
      const it = forge(cls, kind, 40, 5, 9)!; expect(it, `${cls} ${kind}`).toBeTruthy(); expect(it.rarity).toBe('blue'); expect(usable(cls, it)).toBe(true); expect(Object.keys(it.stats).filter(k => k !== PRIMARY[cls] && k !== 'sta'), `${cls} ${kind}`).toEqual([]); expect(Object.keys(forgeCost(cls, kind, 40).mats)).toHaveLength(2);
    }
    expect(forge('knight', 'head', 60, 5, 9)).toBeNull();
    for (const cls of CLASSES) for (const t of [4, 5, 6]) expect(epicsFor(cls).some(e => e.tier === t), `${cls} ${t}`).toBe(true);
    for (const e of EPICS) for (const cls of e.cls) { const it = makeEpic(cls, e, 1); expect(usable(cls, it), `${cls} ${e.name}`).toBe(true); expect(Object.keys(epicCost(cls, e).mats)).toHaveLength(3); }
  });
  it('spare gear is disenchanted, and a Philosopher\'s Stone turns one thing into another', () => {
    const it = forge('mage', 'chest', 40, 5, 9)!; expect(disenchant(it)).toEqual({ dust3: PROFESSIONS.disenchant.blue }); expect(disenchant({ ...it, rarity: 'poor' })).toBeNull();
    const m: Mats = { ore3: 4 }; expect(transmute(m, 'ore3', 'fish3')).toBe(true); expect(m).toEqual({ ore3: 1, fish3: 1 }); expect(transmute(m, 'ore3', 'fish4')).toBe(false);
  });
  it('the engine stays plain: a step never changes the state it\'s given', () => {
    const s = working(arena(['wolf', 0, -1.2]), full('knight')), was = JSON.stringify(s); step(s, { ...idle, strike: true }); expect(JSON.stringify(s)).toBe(was);
  });
});
