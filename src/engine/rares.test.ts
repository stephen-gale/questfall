// The zones' rare elites (rareList.ts, made from scripts/rares/rares.txt): WoW's own, each where its kind camps.
// @ts-expect-error (the game has no Node types; only this test looks for files)
import { existsSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import guide from '../../docs/rares.md?raw';
import census from '../../scripts/rares/census.txt?raw';
import mechanics from '../../docs/mechanics.md?raw';
import { carryOver, fitCamps, hereKind, zoneQuests, newGame as fresh, rareAt, rareSeen, sheltered, step } from './sim';
import { byBoard, idle, run } from './testkit';
import { GUARDIANS, guardianIn } from './guardians';
import { bossesAt } from '../ui/dungeonLeft';
import { placesOf } from './explore';
import { isRift } from './maps';
import { ZONE_VILLAINS, villainsIn } from './villains';
import { RARE_MOVES, RARE_OWN, ZONE_RARES, rareMoves, rareNamed, rareType } from './rares';
import { ENEMIES, RARE, isBoss } from './tuning';
import type { State } from './types';
import { CELL, ZONES, afloat, standable, zone, zoneSeed, type ZoneKind } from './world';

const all = Object.entries(ZONE_RARES).flatMap(([z, rs]) => rs.map(r => ({ z, r })));

describe('the rare elites', () => {
  it('each an ordinary kind with moves of its own, a name nobody else has, its coat painted and its place in the guide', () => {
    expect(new Set(all.map(({ r }) => r.name)).size).toBe(all.length);
    for (const { z, r } of all) {
      const t = rareType(r);
      expect((ZONES as readonly string[]).includes(z), z).toBe(true);
      expect(ENEMIES[t], r.name).toBeDefined(); expect(isBoss(t), r.name).toBe(false); expect(rareMoves(t, r.name)?.length, `${r.name}: ${t}`).toBeGreaterThan(0);
      expect(rareNamed(r.name)).toBe(r);
      expect(existsSync(new URL(`../../public/models/r-${r.name.toLowerCase().replace(/[^a-z0-9]/g, '')}.webp`, import.meta.url)), r.name).toBe(!r.plain);
      if (r.model) expect(existsSync(new URL(`../../public/models/${r.model}.glb`, import.meta.url)), r.name).toBe(true);
      expect(guide).toContain(`| ${z} | ${r.name} |`);
    }
  });

  it('every row of moves is some rare\u2019s, and in the guide', () => {
    const used = new Set(all.map(({ r }) => rareType(r)));
    for (const { of, moves } of RARE_MOVES) {
      expect(of.filter(t => !used.has(t))).toEqual([]);
      expect(mechanics).toContain(`| ${of.join(', ')} | ${moves.map(m => m.name).join(', ')} |`);
    }
  });

  it('none of WoW\u2019s is left out unsaid: in, a boss, or why not (ten of Northrend\u2019s and all of Outland\u2019s once were)', () => {
    const got = new Set([...all.map(({ r }) => r.name), ...Object.values(GUARDIANS).map(g => g.name)].map(n => n.toLowerCase()));
    const owed = census.split('\n').filter(l => l && l[0] !== '#' && !l.includes('|') && !got.has(l.toLowerCase()));
    expect(owed).toEqual([]); expect(census.split('\n').length).toBeGreaterThan(400);
  });

  it('a rare\u2019s own moves are some rare\u2019s, and in the guide', () => {
    for (const [name, moves] of Object.entries(RARE_OWN)) {
      expect(rareNamed(name), name).toBeDefined();
      expect(mechanics).toContain(`| ${name} | ${moves.map(m => m.name).join(', ')} |`);
    }
  });

  it('a fish has a spot of his own: nobody there but when he\u2019s up, wading distance from shore', () => {
    for (const name of ['Rippa', "Ol' Eary"]) {
      const s0 = fresh(3, zoneSeed(3, 'jungle'), { level: 45, xp: 0 }), z = zone(s0.worldSeed), def = z.camps.find(c => c.rare && c.who === name)!, in_ = (s: State) => s.enemies.filter(e => e.camp === def.id && e.state !== 'dead');
      expect(afloat(z, def)).toBe(true); expect(z.dungeons[0].open.has(`${Math.floor(def.x / CELL)},${Math.floor(def.z / CELL)}`)).toBe(true);
      s0.player.pos = { x: def.x, z: def.z }; s0.player.hp = s0.player.maxHp = 1e6; expect(sheltered(s0)).toBe(false);
      for (const c of s0.camps) delete c.rare;
      s0.rares = { jungle: { tick: s0.tick } };
      let { s } = run(s0, 120); expect(in_(s)).toEqual([]);
      s.rares = { jungle: { tick: s.tick, up: { camp: def.id, name } } };
      s = run(s, 240).s; expect(rareAt(s)?.name).toBe(name);
      const e = in_(s); expect(e.map(x => [x.rare, x.type, x.named])).toEqual([[name, rareNamed(name)!.of, undefined]]);
      expect(['chase', 'windup', 'active', 'recover']).toContain(e[0].state); expect(s.player.hp).toBeLessThan(1e6);
      for (let i = 0; i < 20; i++) { s.player.pos = { x: def.x + Math.sin(i) * 14, z: def.z + Math.cos(i) * 14 }; s = run(s, 30).s; for (const x of in_(s)) expect(afloat(z, x.pos)).toBe(true); }
    }
  });

  // (A zone arrived in at tick `n`, whoever's been slain.)
  const at = (n: number, raresGot: Record<string, number> = {}, zone: ZoneKind = 'darkshore') => {
    const s = fresh(n % 7 + 1, zoneSeed(3, zone), { level: 30, xp: 0 }); s.tick = n * 977; s.player.hp = s.player.maxHp = 1e6;
    return step(s, { ...idle, raresGot }).state;
  };
  const upIn = (s: State) => s.camps.flatMap(c => (c.rare ? [c.rare.name] : []));
  const names = ZONE_RARES.darkshore.map(r => r.name);

  it('one at most, about a visit in three, any of the zone\u2019s', () => {
    let n = 0; const seen = new Set<string>();
    for (let k = 0; k < 300; k++) { const up = upIn(at(k)); expect(up.length).toBeLessThanOrEqual(1); n += up.length; for (const u of up) seen.add(u); }
    expect(n / 300).toBeGreaterThan(0.25); expect(n / 300).toBeLessThan(0.42); expect([...seen].sort()).toEqual([...names].sort());
  });

  it('those not yet slain first; all slain, any of them (Steve 2026-12-24)', () => {
    const but = (left: string[]) => Object.fromEntries(names.filter(n => !left.includes(n)).map(n => [n, 1]));
    const seen = (got: Record<string, number>) => { const all = new Set<string>(); for (let k = 0; k < 200; k++) for (const u of upIn(at(k, got))) all.add(u); return [...all].sort(); };
    expect(seen(but([names[2]]))).toEqual([names[2]]); expect(seen(but(names.slice(0, 2)))).toEqual(names.slice(0, 2).sort());
    expect(seen(but([])).length).toBeGreaterThan(4);
  });

  it('the same on coming straight back, there or not; settled anew after RARE.hold', () => {
    const away = (s: State) => fly(fly(s, 'town'), 'darkshore');
    const fly = (s: State, to: ZoneKind) => { const t = structuredClone(s), at = t.player.pos; t.phase = 'fight'; t.player.flight = { to, leg: 0, from: { ...at }, end: { x: at.x + 1, z: at.z }, d: 1 }; const r = step(t, idle).state; expect(hereKind(r)).toBe(to); return r; };
    let some = 0, none = 0;
    for (let k = 0; k < 40 && (some < 2 || none < 3); k++) {
      const s = at(k), up = upIn(s);
      if (up.length ? some++ >= 2 : none++ >= 3) continue;
      expect(upIn(away(s))).toEqual(up);
    }
    expect(some).toBeGreaterThan(1); expect(none).toBeGreaterThan(2);
    let later = 0; const s = at([...Array(40).keys()].find(k => !upIn(at(k)).length)!);
    for (let k = 1; k < 20; k++) { const t = structuredClone(s); t.tick += k * RARE.hold * 60; later += upIn(step(t, idle).state).length; }
    expect(later).toBeGreaterThan(1);
  });

  const go = (s: State, to: ZoneKind, input = {}) => { const t = structuredClone(s), at = t.player.pos; t.phase = 'fight'; t.player.flight = { to, leg: 0, from: { ...at }, end: { x: at.x + 1, z: at.z }, d: 1 }; return step(t, { ...idle, ...input }).state; };
  const found = (s: State, k: ZoneKind) => { (s.recent.places ??= {})[k] = placesOf(zone(zoneSeed(3, k))).map((_, i) => i); return s; };
  const slay = (s: State) => { const c = s.camps.find(c => c.rare)!; delete c.rare; s.rares![hereKind(s)] = { tick: s.tick }; return s; }; // (as his death does)

  it('one up stays till slain: however long you\u2019re gone, and through an update (Steve 2026-12-28)', () => {
    const s = [...Array(40).keys()].map(k => at(k)).find(s => upIn(s).length)!, up = upIn(s), where = rareAt(s);
    const gone = go(s, 'town'); gone.tick += 50 * RARE.hold * 60;
    expect(upIn(go(gone, 'darkshore'))).toEqual(up); expect(rareAt(go(gone, 'darkshore'))).toEqual(where);
    for (let n = 1; n < 12; n++) { // (each reload with dice of its own)
      const kept = carryOver(fresh(n, s.worldSeed, { level: 30, xp: 0 }), JSON.parse(JSON.stringify(s)));
      expect(rareAt(kept)).toEqual(where); expect(upIn(step(kept, idle).state)).toEqual(up);
    }
    const none = [...Array(40).keys()].map(k => at(k)).find(s => !upIn(s).length)!;
    for (let n = 1; n < 12; n++) expect(upIn(step(carryOver(fresh(n, none.worldSeed, { level: 30, xp: 0 }), structuredClone(none)), idle).state)).toEqual([]);
    const moved = structuredClone(s); moved.rares!.darkshore!.up!.camp = -1; // (his camp gone from the layout)
    expect(upIn(step(carryOver(fresh(5, s.worldSeed, { level: 30, xp: 0 }), moved), idle).state)).toEqual(up);
  });

  // (Everything in a zone or dungeon done but its rares: its bosses and villains slain.)
  const rest = (k: ZoneKind) => ({ slain: Object.fromEntries((isRift(k) ? bossesAt(k as never) : [guardianIn(k)!]).map(b => [b, 1])), villainsGot: Object.fromEntries((ZONE_VILLAINS[k] ?? []).map(v => [v.name, 1])) });
  const wait = (s: State, secs: number, input: object) => { s = structuredClone(s); s.phase = 'fight'; for (let m = 0; m < secs * 60; m++) s = step(s, { ...idle, ...input }).state; return s; };

  it('with only rares left to do, one after another without leaving, all on the maps (Steve 2026-12-30; a dungeon, once in by its portal, holds to one till it\u2019s reset)', () => {
    const dungeon = (Object.keys(ZONE_RARES) as ZoneKind[]).find(k => isRift(k) && ZONE_RARES[k]!.length > 1)!;
    for (const k of ['darkshore', dungeon] as ZoneKind[]) {
      const names = ZONE_RARES[k]!.map(r => r.name), done = rest(k), raresGot: Record<string, number> = {}, input = { ...done, raresGot };
      let s = go(found(fresh(2, zoneSeed(3, 'town'), { level: 60, xp: 0 }), k), k, input); s.player.flight = undefined; s.player.hp = s.player.maxHp = 1e6;
      for (let n = 0; n < names.length; n++) {
        const [up] = upIn(s); expect(names, k).toContain(up); expect(raresGot[up]).toBeUndefined();
        s = wait(s, 0.6, input); expect(rareSeen(s)?.name, k).toBe(up);
        raresGot[up] = 1; s = slay(s);
        s = wait(s, RARE.next / 2, input); expect(upIn(s)).toEqual([]); s = wait(s, RARE.next, input);
      }
      expect(upIn(s), k).toEqual([]); // (all slain: no more at once)
      let n = 0; for (let m = 0; m < 60; m++) { const t = structuredClone(s); delete t.rares; t.tick = m * 977; n += upIn(go(t, k, input)).length; }
      expect(n, k).toBeGreaterThan(5); expect(n, k).toBeLessThan(40); // (as often as ever)
      const often = (input: object, of = found(fresh(2, zoneSeed(3, 'town'), { level: 60, xp: 0 }), k)) => { let n = 0; for (let m = 0; m < 60; m++) { const t = structuredClone(of); t.tick = m * 977; n += upIn(go(t, k, input)).length; } return n; };
      expect(often({ ...done, slain: {} }), k).toBeLessThan(40); // (its boss still to slay)
      if (isRift(k)) continue;
      expect(often(done, fresh(2, zoneSeed(3, 'town'), { level: 60, xp: 0 })), k).toBeLessThan(40); // (places still to find)
      expect(villainsIn(k, 'alliance').length).toBeGreaterThan(0); expect(often({ slain: done.slain }), k).toBeLessThan(40); // (villains still to slay)
    }
  });

  it('not begun by the boss falling while you\u2019re there, but the next time you come in (Steve 2026-12-30)', () => {
    const s = found([...Array(40).keys()].map(k => at(k)).find(s => !upIn(s).length)!, 'darkshore'), done = rest('darkshore');
    expect(upIn(wait(s, RARE.next + 0.1, { ...done, slain: {} }))).toEqual([]);
    const end = wait(s, RARE.next + 0.1, done); expect(upIn(end)).toEqual([]);
    expect(upIn(carryOver(fresh(4, s.worldSeed, { level: 30, xp: 0 }), JSON.parse(JSON.stringify(end))))).toEqual([]);
    expect(upIn(go(go(end, 'town', done), 'darkshore', done))).toHaveLength(1);
  });

  it('off the maps till you\u2019ve been near him, then on them till he\u2019s slain (Steve 2026-12-30)', () => {
    let s = [...Array(40).keys()].map(k => at(k)).find(s => { const r = rareAt(s); return r && Math.hypot(r.x - s.player.pos.x, r.z - s.player.pos.z) > 100; })!;
    s.phase = 'fight'; const r = rareAt(s)!, from = { ...s.player.pos }; s = wait(s, 1, {}); expect(rareSeen(s)).toBeNull();
    s.player.pos = [...Array(16).keys()].map(k => ({ x: r.x + Math.cos(k * Math.PI / 8) * (RARE.near - 5), z: r.z + Math.sin(k * Math.PI / 8) * (RARE.near - 5) })).find(p => standable(zone(s.worldSeed), p))!; const seen = step(s, idle); s = seen.state;
    expect(seen.events.filter(e => e.type === 'rare')).toEqual([{ type: 'rare', name: r.name }]); expect(rareSeen(s)?.name).toBe(r.name);
    const said = (s: State) => step(s, idle).events.filter(e => e.type === 'nearby');
    expect(seen.events.filter(e => e.type === 'nearby')).toEqual([{ type: 'nearby', who: 'rare', name: r.name }]); expect(said(s)).toEqual([]);
    const starred = structuredClone(s); delete starred.rares!.darkshore!.up!.near; expect(said(starred)).toHaveLength(1); // (starred from afar on the hunt: said as you reach him)
    s.player.pos = from; s = wait(s, 1, {}); expect(rareSeen(s)?.name).toBe(r.name);
    expect(rareSeen(go(go(s, 'town'), 'darkshore'))?.name).toBe(r.name);
    expect(rareSeen(carryOver(fresh(3, s.worldSeed, { level: 30, xp: 0 }), JSON.parse(JSON.stringify(s))))?.name).toBe(r.name);
  });

  it('a world saved with several keeps one', () => {
    const s = at(1); delete s.rares; for (const c of s.camps) delete c.rare;
    s.camps[0].rare = { slot: 0, name: names[0] }; s.camps[1].rare = { slot: 0, name: names[1] }; s.camps[2].rare = { slot: 0, name: names[2] };
    fitCamps(s); expect(upIn(s)).toEqual([names[0]]); expect(upIn(step(s, idle).state)).toEqual([names[0]]);
  });

  it('named as up only while alive: not once slain, nor while its camp is on its way back', () => {
    const s = [...Array(40).keys()].map(k => at(k, {}, 'mulgore')).find(s => upIn(s).length)!, c = s.camps.find(o => o.rare)!, { name, slot } = c.rare!, up = () => [rareAt(s)?.name];
    expect(up()).toContain(name);
    const def = zone(s.worldSeed).camps.find(o => o.id === c.id)!; expect(rareAt(s)).toEqual({ name, x: def.x, z: def.z });
    c.status = 'cleared'; expect(up()).not.toContain(name);
    c.status = 'dormant'; c.down = { [slot]: 5 }; expect(up()).not.toContain(name);
    c.down = {}; expect(up()).toContain(name);
    delete c.rare; expect(up()).not.toContain(name);
  });
});

describe('a zone\u2019s boss quest', () => {
  const bossUp = (s: State) => s.givers.filter(g => zoneQuests(s, 'westfall').some(q => q.id === g.quest && q.kind === 'boss')).length;
  const next = (seed: number, slain: Record<string, number> | undefined, all: boolean) => {
    const s = byBoard(seed, 'westfall', { level: 15 }); s.quests = 9; s.recent.quests = []; s.sets = 3;
    s.recent.places = { westfall: all ? placesOf(zone(s.worldSeed)).map((_, i) => i) : [0] };
    s.givers = [];
    return run(s, 31, { slain }).s;
  };
  it('is next on the board once every place is found, if he\u2019s never been slain (Steve 2026-12-28)', () => {
    let dice = 0;
    for (let seed = 1; seed <= 25; seed++) {
      const s = next(seed, {}, true); expect(bossUp(s), `${seed}`).toBe(1); expect(s.givers).toHaveLength(3); expect(new Set(s.givers.map(g => g.quest)).size).toBe(3);
      dice += bossUp(next(seed, {}, false));
    }
    expect(dice).toBeLessThan(25);
  });
  it('is left to the dice once he has', () => {
    let n = 0; for (let seed = 1; seed <= 25; seed++) n += bossUp(next(seed, { [guardianIn('westfall')!]: 1 }, true));
    expect(n).toBeLessThan(25);
  });
  it('takes a place on a board nobody\u2019s taken from, never one under way', () => {
    const seed = [...Array(30).keys()].find(n => !bossUp(next(n + 1, {}, false)))! + 1, s = next(seed, {}, false);
    s.recent.places!.westfall = placesOf(zone(s.worldSeed)).map((_, i) => i);
    const swapped = run(s, 31, { slain: {} }).s; expect(bossUp(swapped)).toBe(1); expect(swapped.givers.map(g => g.at)).toEqual([0, 1, 2]);
    for (const g of s.givers) g.status = 'taken';
    const on = run(s, 31, { slain: {} }).s; expect(on.givers.map(g => g.quest)).toEqual(s.givers.map(g => g.quest));
  });
});
