import { PACT_KITS, pactModel, SHARED_KITS, YARD } from './pactTowns';
import { describe, expect, it } from 'vitest';
import { hasQuests, MAPS, type ZoneId } from './maps';
import { mapFor, PACT_TOWNS, questsFor } from './maps/pact';
import { postsOf } from './maps/posts';
import { CLASSES } from './loot';
import { markRadius } from './landmarks';
import { outOf } from './orgrimar';
import { seedFor, sideOf } from './sides';
import { sideHeld } from './garrison';
import { slayLine } from './story';
import { askedBy, boardAt, carryOver, newGame, objectives, questDef, stockBoard, tidyBounties, trainerOf, zoneQuests } from './sim';
import type { Enemy, State } from './types';
import { doorOf, SETTLEMENT } from './town';
import { standable, zone, ZONES, zoneSeed, type WildKind } from './world';

const HOME = seedFor(1234, 'horde'), city = zone(zoneSeed(HOME, 'town')), at = (k: WildKind) => zone(zoneSeed(HOME, k));
/** Everywhere he can walk to from where he lands (half-metre steps). */
function walked(z: typeof city, reach: number) {
  const key = (x: number, y: number) => `${x},${y}`, o = z.start, seen = new Set([key(0, 0)]), todo: [number, number][] = [[0, 0]];
  for (const [x, y] of todo) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
    const n: [number, number] = [x + dx, y + dy], k = key(...n);
    if (seen.has(k) || Math.hypot(...n) > reach * 2 || !standable(z, { x: o.x + n[0] / 2, z: o.z + n[1] / 2 })) continue;
    seen.add(k); todo.push(n);
  }
  return (p: { x: number; z: number }, near: number) => todo.some(([x, y]) => Math.hypot(o.x + x / 2 - p.x, o.z + y / 2 - p.z) <= near);
}

describe('Orgrimar', () => {
  const t = city.town!, there = walked(city, 140);
  it('is where the Blood Pact lives', () => { expect(sideOf(HOME)).toBe('horde'); expect(city.name).toBe('Orgrimar'); expect(t.canyon).toBe(true); });
  it("has every class's trainer, the board, the stone, the market, the smithy, the inn and the flight master, each to be walked to", () => {
    for (const cls of CLASSES) { const s = newGame(1, zoneSeed(HOME, 'town'), { level: 10, xp: 0, cls }), hall = trainerOf(s); expect(hall, cls).toBeTruthy(); expect(there(doorOf(hall!), 2.2), cls).toBe(true); expect(there(boardAt(s)!, 3.2)).toBe(true); }
    for (const k of ['t_meeting_stone', 't_market_', 't_blacksmith_', 't_tavern_']) { const p = t.pieces.find(q => q.kind.startsWith(k))!; expect(p, k).toBeTruthy(); expect(there(k === 't_meeting_stone' ? p : doorOf(p), 3.6), k).toBe(true); }
    expect(there(t.flight.at, 2.5)).toBe(true);
  });
  it('keeps everyone and everything inside the canyon', () => {
    for (const f of t.folk) for (const p of [f.at, ...(f.walk ?? [])]) expect(outOf(p.x, p.z), `${f.kind} ${p.x},${p.z}`).toBeLessThan(0);
    for (const [a, b] of t.streets) for (const p of [a, b]) expect(outOf(p.x, p.z)).toBeLessThan(1.5);
  });
});

it("the other side's towns, and the Commonwealth's landings in the Blood Pact's country, stand clear of every landmark and lair", () => {
  for (const side of ['alliance', 'horde'] as const) for (const k of Object.keys(MAPS) as ZoneId[]) {
    const m = mapFor(k, side); if (m === MAPS[k]) continue;
    for (const at of [m.settle, ...(m.rival ? [m.rival.at] : [])]) {
      const far = (x: number, y: number, r: number) => Math.max((Math.abs(x - at[0]) * 4 - r) - SETTLEMENT.wide / 2, (Math.abs(y - at[1]) * 4 - r) - SETTLEMENT.deep / 2);
      for (const [name, kind, x, y] of m.marks) if (kind) expect(far(x, y, markRadius(kind)), `${side} ${k}: ${name}`).toBeGreaterThan(-1);
      expect(far(...m.lair, 12), `${side} ${k}: lair`).toBeGreaterThan(-1);
    }
    if (m.rival) expect(Math.abs(m.rival.at[0] - m.settle[0]) * 4 > SETTLEMENT.wide + 8 || Math.abs(m.rival.at[1] - m.settle[1]) * 4 > SETTLEMENT.deep + 8, `${side} ${k}: the towns`).toBe(true);
    for (const p of m.posts ?? []) expect(m.marks.some(q => q[0] === p.at), `${side} ${k}: ${p.at}`).toBe(true);
  }
});
it('every post is a landmark of its zone', () => {
  for (const side of ['alliance', 'horde'] as const) for (const [k, posts] of Object.entries(postsOf(side))) for (const n of Object.keys(posts)) expect(MAPS[k as ZoneId].marks.some(q => q[0] === n), `${k}: ${n}`).toBe(true);
});

describe("the Blood Pact's towns", () => {
  const theirs = Object.keys(PACT_TOWNS) as ZoneId[];
  it('stand clear of every landmark and lair, on named places that exist', () => {
    for (const k of theirs) {
      const m = mapFor(k, 'horde'), a = PACT_TOWNS[k]!.at;
      if (typeof a === 'string') expect(MAPS[k].marks.some(q => q[0] === a), `${k} ${a}`).toBe(true);
      const far = (x: number, y: number, r: number) => Math.max((Math.abs(x - m.settle[0]) * 4 - r) - SETTLEMENT.wide / 2, (Math.abs(y - m.settle[1]) * 4 - r) - SETTLEMENT.deep / 2);
      for (const [name, kind, x, y] of m.marks) if (kind) expect(far(x, y, markRadius(kind)), `${k}: ${name}`).toBeGreaterThan(-1);
      expect(far(...m.lair, 12), `${k}: lair`).toBeGreaterThan(-1);
      expect(m.settle[0], k).toBeGreaterThan(8); expect(m.settle[1], k).toBeGreaterThan(6); expect(m.w - m.settle[0], k).toBeGreaterThan(8); expect(m.h - m.settle[1], k).toBeGreaterThan(6);
    }
  });
  it('are laid out with a way in, a market, his flight master and his own people', () => {
    for (const k of theirs) {
      const z = at(k as WildKind), t = z.town!;
      expect(t.name).toBe(mapFor(k, 'horde').sett); expect(z.camps.length, k).toBeGreaterThan(20); expect(standable(z, z.start), k).toBe(true);
      expect(['wyvern', 'bat'], k).toContain(t.flight.beast); expect(t.pieces.some(p => p.kind.startsWith('t_market_')), k).toBe(true); expect(t.gates.length, k).toBeGreaterThan(0);
      for (const f of t.folk) expect(f.kind, k).toMatch(/_(orc|troll|tauren|deathless)$/);
      expect(z.camps.every(c => Math.abs(c.x - t.x) > t.wide / 2 || Math.abs(c.z - t.z) > t.deep / 2), k).toBe(true);
    }
  });
  it('are built of their own people\'s buildings (docs/horde-towns.md), every one standing and every one a model', () => {
    const models = import.meta.glob('../../public/models/props/lm_*.glb');
    for (const [k, kit] of Object.entries({ ...SHARED_KITS, ...PACT_KITS })) {
      const p = at(k as WildKind).town!.pieces, count = (kind: string) => p.filter(q => q.kind === kind).length;
      const built = [...kit.halls, ...kit.homes];
      for (const id of built) expect(count(`t_home_pt${id}`), `${k} ${id}`).toBe(built.filter(x => x === id).length);
      for (const w of kit.watch ?? []) expect(count(`t_watch_pt${w}`), `${k} ${w}`).toBeGreaterThan(0);
      for (const [kind] of [kit.heart, ...(kit.about ?? [])]) expect(count(kind), `${k} ${kind}`).toBeGreaterThan(0);
      expect(p.filter(q => q.kind.slice(6) in YARD).length, `${k}: things about its yards`).toBeGreaterThanOrEqual(10);
      for (const q of p) { const m = pactModel(q.kind) ?? (q.kind.startsWith('lm_pt_') ? q.kind : ''); if (m) expect(`../../public/models/props/${m}.glb` in models, m).toBe(true); }
    }
  });
  it("gives quests in every zone but the Commonwealth's own country, and a new character's three in his", () => {
    const s = newGame(1, zoneSeed(HOME, 'town'), { level: 1, xp: 0, bounty: true });
    for (const k of ZONES) if (hasQuests(k)) { if (questsFor(k, 'horde')) expect(zoneQuests(s, k).length, k).toBeGreaterThanOrEqual(3); else expect(zoneQuests(s, k)).toEqual([]); }
    for (let n = 0; n < 12; n++) { s.givers = []; s.seed = 100 + n; stockBoard(s); expect(new Set(s.givers.map(g => g.where))).toEqual(new Set(['durotar', 'mulgore', 'tirisfal'])); }
  });
});

it('sets a character moved to the other side down afresh', () => {
  const was = newGame(1, zoneSeed(1234, 'town'), { level: 20, xp: 0 }); was.player.pos = { x: was.player.pos.x + 3, z: was.player.pos.z };
  const now = carryOver(newGame(1, zoneSeed(HOME, 'town'), { level: 20, xp: 0 }), was);
  expect(now.player.pos).toEqual(city.start);
});

// Steve 2026-12-25: no quests, for either side, where only the other has a town.
describe("a zone that's only the other side's", () => {
  const his = (side: 'alliance' | 'horde', level = 20) => newGame(1, zoneSeed(seedFor(1234, side), 'town'), { level, xp: 0, bounty: true });
  it('gives no quests, and the board is still full at every level', () => {
    for (const side of ['alliance', 'horde'] as const) for (let level = 1; level <= 60; level += level < 10 ? 1 : 7) for (let n = 0; n < 6; n++) {
      const s = his(side, level); s.givers = []; s.seed = 100 + n; stockBoard(s);
      expect(s.givers.length, `${side} ${level}`).toBe(3);
      for (const g of s.givers) expect(questsFor(g.where, side), `${side} ${g.where}`).toBe(true);
    }
    expect(ZONES.filter(k => hasQuests(k) && !questsFor(k, 'alliance')).sort()).toEqual(['badlands', 'barrens', 'durotar', 'mulgore', 'silverpine', 'tirisfal']);
  });
  it('has its quests off the board of one who had them, given up or not begun; one done is still handed in', () => {
    const quest = zoneQuests(newGame(1, zoneSeed(HOME, 'town'), { level: 20, xp: 0 }), 'durotar')[0].id, held = (status: 'offer' | 'taken' | 'done', where: 'durotar' | 'plains' | 'forest' = 'durotar') => ({ quest: where === 'durotar' ? quest : zoneQuests(his('alliance'), where).find(q => q.kind === 'slay' || q.kind === 'collect')!.id, have: status === 'done' ? 9 : 0, status, at: 0, where, step: 1 });
    const both = (givers: State['givers']) => [true, false].map(update => { const old: State = { ...his('alliance'), givers }, s = update ? carryOver(his('alliance'), structuredClone(old)) : old; tidyBounties(s); return s.givers; });
    for (const g of both([held('offer'), held('offer', 'plains'), held('offer', 'forest')])) { expect(g.map(x => x.where)).not.toContain('durotar'); expect(g).toHaveLength(3); }
    for (const g of both([held('offer'), held('taken', 'plains'), held('done', 'forest')])) expect(g.map(x => x.where).sort()).toEqual(['forest', 'plains']);
    for (const g of both([held('taken')])) { expect(g.map(x => x.where)).not.toContain('durotar'); expect(g.length).toBeGreaterThan(0); }
    for (const g of both([held('done'), held('done', 'plains')])) expect(g.map(x => x.where)).toContain('durotar');
  });
});

describe("quests against the other side's towns (Steve 2026-12-25)", () => {
  const taken = (quest: 'assault_nightelf', where: WildKind): State => { const s = newGame(1, zoneSeed(HOME, where), { level: 30, xp: 0 }); s.givers = [{ quest, have: 0, status: 'taken', at: 0, where, step: 1 }]; return s; };
  it("name the place, and only its own guards count: the arrow leads to them, not to another post's", () => {
    const s = taken('assault_nightelf', 'moonwood'), q = questDef(s, 'assault_nightelf'), z = at('moonwood');
    expect([q.name, q.items, q.held]).toEqual(['The Sack of Astranar', 'Astranar guards', 'Astranar']); expect(slayLine(q)).toBe(`Slay ${q.need} Astranar guards`);
    const camp = (own: boolean) => z.camps.find(c => c.held && (c.held === 'Astranar') === own)!, mob = (own: boolean) => { const c = camp(own); return { type: c.enemies[0], camp: c.id } as Enemy; };
    expect(askedBy(s, q, mob(true))).toBe(true); expect(askedBy(s, q, mob(false))).toBe(false);
    const goals = objectives(s); expect(goals.length).toBeGreaterThan(0); for (const g of goals) expect(Math.hypot(g.x - z.rival!.x, g.z - z.rival!.z)).toBeLessThan(40);
  });
  it('are kept over an update, given only against the other side, and never in a new character\'s first set', () => {
    const s = taken('assault_nightelf', 'moonwood'); expect(carryOver(newGame(1, zoneSeed(HOME, 'moonwood'), { level: 30, xp: 0 }), s).givers[0]).toMatchObject({ quest: 'assault_nightelf', where: 'moonwood' });
    for (const side of ['alliance', 'horde'] as const) {
      const g = newGame(1, zoneSeed(seedFor(1234, side), 'town'), { level: 60, xp: 0 }), all = ZONES.flatMap(k => zoneQuests(g, k)).filter(q => q.assault);
      expect(new Set(all.map(q => q.assault)).size).toBe(side === 'horde' ? 6 : 5); for (const q of all) expect(sideHeld(q.assault!)).not.toBe(side);
    }
    for (let n = 0; n < 40; n++) { const g = newGame(n, zoneSeed(HOME, 'town')); g.givers = []; stockBoard(g); expect(g.givers.some(x => x.quest.startsWith('assault'))).toBe(false); }
  });
});
