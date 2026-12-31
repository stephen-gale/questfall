// WoW's named quest villains (docs/villains.md; Steve 2026-12-28: "How were these all missed?"): held against WoW's own list.
// @ts-expect-error (the game has no Node types; only this test looks for files)
import { existsSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import CENSUS from '../../scripts/villains/census.txt?raw';
import TABLE from '../../scripts/villains/villains.txt?raw';
import { FAR_FIGHTERS, rareMoves, rareNamed } from './rares';
import { seedFor } from './sides';
import { carryOver, objectives, questDef, villainsSeen, stockBoard, zoneQuests } from './sim';
import { byBoard, kill, newGame, run } from './testkit';
import { ENEMIES, isBoss } from './tuning';
import type { State } from './types';
import { villainNamed, villainQuest, villainsIn, ZONE_VILLAINS } from './villains';
import { VILLAIN_PEOPLE } from '../ui/villainPeople';
import { placesOf } from './explore';
import { guardianIn } from './guardians';
import { CELL, zone, zoneSeed, type ZoneKind } from './world';

const all = Object.entries(ZONE_VILLAINS).flatMap(([z, l]) => l.map(v => ({ z: z as ZoneKind, v })));
/** Zones whose villains are still to come. */
const OWED = CENSUS.split('@').slice(1).map(p => p.split('\n')[0]).filter(z => !TABLE.includes(`[${z}]`));

describe("WoW's named villains", () => {
  it("everyone on WoW's list is in the game or left out with a reason, in every zone", () => {
    const left = new Set(TABLE.split('\n').filter(l => l.startsWith('- ')).map(l => l.slice(2).split(' | ')[0])), lost: string[] = [];
    for (const part of CENSUS.split('@').slice(1)) {
      const [z, ...rows] = part.trim().split('\n');
      if (!OWED.includes(z)) for (const r of rows) { const name = r.split(' | ')[0]; if (!villainNamed(name) && !left.has(name)) lost.push(`${z}: ${name}`); }
    }
    expect(lost).toEqual([]);
    expect(OWED.length).toBeLessThanOrEqual(0); // (goes down as they're built)
  });

  it('each is an ordinary kind, with moves of its own, a name nobody else has, its coat painted and its words said', () => {
    expect(new Set(all.map(({ v }) => v.name)).size).toBe(all.length);
    for (const { v } of all) {
      expect(ENEMIES[v.type], v.name).toBeDefined(); expect(isBoss(v.type), v.name).toBe(false);
      if (!rareMoves(v.type)) expect(FAR_FIGHTERS.has(v.type), `${v.name}: ${v.type}`).toBe(!!ENEMIES[v.type].ranged); expect(rareNamed(v.name), v.name).toBeUndefined();
      const coat = existsSync(new URL(`../../public/models/r-${v.name.toLowerCase().replace(/[^a-z0-9]/g, '')}.webp`, import.meta.url)); expect(coat, v.name).toBe(!VILLAIN_PEOPLE[v.name]); // (a coat for his kind's body, or clothes of his own)
      for (const w of v.said) expect(w.length, v.name).toBeGreaterThan(30);
    }
  });

  // (A robe hides the legs.)
  // (Steve 2026-12-28: "missing iconic hood": a Human in his kind's colours has none of what WoW put on him.)
  it('everyone of a playable people is dressed, piece by piece, as in his picture', () => {
    const people = new Set(all.filter(({ v }) => VILLAIN_PEOPLE[v.name]).map(({ v }) => v.type));
    const bodies = new Set(['Devlin Agamand', 'Masophet the Black', 'Artruis the Heartless', 'Thurman Agamand']); // (skeletons, a lich and a rotting corpse, whatever they were)
    expect(all.filter(({ v }) => people.has(v.type) && !VILLAIN_PEOPLE[v.name] && !bodies.has(v.name)).map(({ v }) => v.name)).toEqual([]);
    for (const [name, p] of Object.entries(VILLAIN_PEOPLE)) {
      expect(villainNamed(name), name).toBeDefined();
      for (const slot of ['chest', 'legs', 'feet'] as const) expect(p.worn[slot] ?? p.plain?.[slot] ?? (slot === 'legs' && /^cloth[2-9]\d\d$/.test(p.worn.chest ?? '') || undefined), `${name}: ${slot}`).toBeDefined();
    }
  });

  it('each stands near its spot in WoW, for the side whose enemy it is', () => {
    const far: string[] = [];
    for (const side of ['alliance', 'horde'] as const) for (const z of Object.keys(ZONE_VILLAINS) as ZoneKind[]) {
      const Z = zone(zoneSeed(seedFor(1, side), z)), box = Z.dungeons[0].box!, who = Z.camps.filter(c => c.who && !c.rare);
      expect(who.map(c => c.who).sort(), z).toEqual(villainsIn(z, side).map(v => v.name).sort());
      for (const c of who) { const [x, y] = villainNamed(c.who!)!.at, d = Math.hypot(c.x - (box.cx0 + x) * CELL, c.z - (box.cz0 + y) * CELL); if (d > 16 * CELL) far.push(`${z}: ${c.who} ${Math.round(d)} m`); }
    }
    expect(far).toEqual([]);
  }, 120000);

  it('is there quest or no quest, tougher than its kind; its quest leads to it and is done as it falls', () => {
    const s = newGame(3, zoneSeed(seedFor(3, 'alliance'), 'plains')), c = zone(s.worldSeed).camps.find(c => c.who === 'Garrick Padfoot')!;
    s.enemies = []; s.player.pos = { x: c.x - 20, z: c.z }; s.givers = [];
    const up = run(s, 2).s, o = up.enemies.find(e => e.named === 'Garrick Padfoot')!;
    expect(o.maxHp).toBeGreaterThan(up.enemies.find(e => e.type === o.type && !e.named)?.maxHp ?? 0);
    up.givers = [{ quest: villainQuest('Garrick Padfoot'), have: 0, status: 'taken', at: 0, where: 'plains', step: 1 }];
    expect(objectives(up).some(p => Math.hypot(p.x - o.pos.x, p.z - o.pos.z) < 1)).toBe(true);
    up.player.pos = { x: o.pos.x, z: o.pos.z - 1.2 }; up.enemies = [o]; o.state = 'chase';
    const k = kill(up);
    expect(k.events.some(e => e.type === 'questItem' && e.id === villainQuest('Garrick Padfoot'))).toBe(true);
    expect(k.s.givers[0].status).toBe('done');
  });

  it('on the maps once you\u2019ve been near, or all left with the boss and places done, till he\u2019s slain (Steve 2026-12-30)', () => {
    const s = newGame(3, zoneSeed(seedFor(3, 'alliance'), 'westfall')), mine = villainsIn('westfall', 'alliance').map(v => v.name).sort(), seen = (s: State, got = {}) => villainsSeen(s, got).map(v => v.name).sort();
    s.enemies = []; expect(mine.length).toBeGreaterThan(1); expect(seen(run(s, 16).s)).toEqual([]);
    const c = zone(s.worldSeed).camps.find(c => c.who === mine[0])!, near = structuredClone(s); near.player.pos = { x: c.x, z: c.z };
    const told = (s: State, input = {}) => run(s, 16, input).events.filter(e => e.type === 'nearby').map(e => e.type === 'nearby' && e.name);
    expect(told(near)).toEqual([mine[0]]); expect(told(run(near, 16).s)).toEqual([]); expect(told(near, { villainsGot: { [mine[0]]: 1 } })).toEqual([]); expect(told(s)).toEqual([]);
    const met = run(near, 16).s; expect(seen(met)).toEqual([mine[0]]); expect(seen(met, { [mine[0]]: 1 })).toEqual([]);
    expect(seen(carryOver(newGame(5, s.worldSeed), JSON.parse(JSON.stringify(met))))).toEqual([mine[0]]);
    s.recent.places = { westfall: placesOf(zone(s.worldSeed)).map((_, i) => i) };
    expect(seen(run(s, 16).s)).toEqual([]); const slain = { [guardianIn('westfall')!]: 1 };
    // (All of them only as you next come in, never as the boss falls: Steve 2026-12-30.)
    const go = (s: State, to: ZoneKind, input: object) => { const t = structuredClone(s), at = t.player.pos; t.phase = 'fight'; t.player.flight = { to, leg: 0, from: { ...at }, end: { x: at.x + 1, z: at.z }, d: 1 }; const down = run(t, 1, input).s; delete down.player.flight; return run(down, 16, input); };
    const end = run(s, 16, { slain }).s, back = (input: object) => go(go(end, 'town', input).s, 'westfall', input); expect(seen(end)).toEqual([]);
    expect(seen(back({ slain }).s)).toEqual(mine); expect(back({ slain }).events.filter(e => e.type === 'marked')).toEqual([{ type: 'marked', villains: mine.length }]);
    expect(seen(back({ slain, villainsGot: { [mine[0]]: 1 } }).s)).toEqual(mine.slice(1));
  });

  it("the board: one named enemy a set at most, none in a character's first, and each has its turn", () => {
    const seen = new Set<string>();
    for (let seed = 1; seed <= 60; seed++) {
      const s = byBoard(seed, 'teldrassil', { level: 8 }); s.givers = []; s.quests = seed % 2 ? 0 : 9; stockBoard(s, 'teldrassil');
      const named = s.givers.filter(g => ['boss', 'wanted'].includes(questDef(s, g.quest).kind));
      expect(named.length).toBeLessThanOrEqual(seed % 2 ? 0 : 1); named.forEach(g => seen.add(g.quest));
    }
    expect(seen.size).toBeGreaterThan(4);
    expect(zoneQuests(newGame(3), 'plains').some(q => q.named === 'Garrick Padfoot')).toBe(true); expect(zoneQuests(newGame(3), 'redridge').some(q => q.named === 'Garrick Padfoot')).toBe(false);
  });
});
