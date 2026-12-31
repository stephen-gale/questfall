import { ALLIANCE_KITS, CAMP_KITS } from './allianceTowns';
import { GOBLIN_KITS, HUMAN_CAMPS, HUMAN_KITS, modelOf, PACT_KITS, pactModel, SHARED_KITS, YARD } from './pactTowns';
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
import { askedBy, boardAt, carryOver, flights, newGame, zoneLevelOf, objectives, questDef, stockBoard, tidyBounties, trainerOf, zoneQuests } from './sim';
import { con } from './talents';
import { run } from './testkit';
import type { Enemy, State } from './types';
import { route } from './nav';
import { doorOf, inTown, SETTLEMENT } from './town';
import { TOWN_MORE } from './townMore';
import { collide, standable, zone, ZONES, zoneSeed, type WildKind } from './world';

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

describe('Orgrimmar', () => {
  const t = city.town!, there = walked(city, 140);
  it('is where the Horde lives', () => { expect(sideOf(HOME)).toBe('horde'); expect(city.name).toBe('Orgrimmar'); expect(t.canyon).toBe(true); });
  it("has every class's trainer, the stone, the market, the smithy, the inn and the flight master, each to be walked to", () => {
    for (const cls of CLASSES) { const s = newGame(1, zoneSeed(HOME, 'town'), { level: 10, xp: 0, cls }), hall = trainerOf(s); expect(hall, cls).toBeTruthy(); expect(there(doorOf(hall!), 2.2), cls).toBe(true); }
    for (const k of ['t_meeting_stone', 't_market_', 't_blacksmith_', 't_tavern_', 't_library_']) { const p = t.pieces.find(q => q.kind.startsWith(k))!; expect(p, k).toBeTruthy(); expect(there(k === 't_meeting_stone' ? p : doorOf(p), 3.6), k).toBe(true); }
    expect(there(t.flight.at, 2.5)).toBe(true);
  });
  it('keeps everyone and everything inside the canyon', () => {
    for (const f of t.folk) for (const p of [f.at, ...(f.walk ?? [])]) expect(outOf(p.x, p.z), `${f.kind} ${p.x},${p.z}`).toBeLessThan(0);
    for (const [a, b] of t.streets) for (const p of [a, b]) expect(outOf(p.x, p.z)).toBeLessThan(1.5);
  });
});

it("the other side's towns, and the Alliance's landings in the Horde's country, stand clear of every landmark and lair", () => {
  for (const side of ['alliance', 'horde'] as const) for (const k of Object.keys(MAPS) as ZoneId[]) {
    const m = mapFor(k, side); if (m === MAPS[k]) continue;
    for (const at of [m.settle, ...(m.rival ? [m.rival.at] : [])]) {
      const far = (x: number, y: number, r: number) => Math.max((Math.abs(x - at[0]) * 4 - r) - SETTLEMENT.wide / 2, (Math.abs(y - at[1]) * 4 - r) - SETTLEMENT.deep / 2);
      for (const [i, [name, kind, x, y]] of m.marks.entries()) if (kind) expect(far(x, y, markRadius(kind, k, m.marks.slice(0, i).filter(q => q[1] === kind).length)), `${side} ${k}: ${name}`).toBeGreaterThan(-1);
      expect(far(...m.lair, 12), `${side} ${k}: lair`).toBeGreaterThan(-1);
    }
    if (m.rival) expect(Math.abs(m.rival.at[0] - m.settle[0]) * 4 > SETTLEMENT.wide + 8 || Math.abs(m.rival.at[1] - m.settle[1]) * 4 > SETTLEMENT.deep + 8, `${side} ${k}: the towns`).toBe(true);
    for (const p of m.posts ?? []) expect(m.marks.some(q => q[0] === p.at), `${side} ${k}: ${p.at}`).toBe(true);
  }
});
it('every post is a landmark of its zone', () => {
  for (const side of ['alliance', 'horde'] as const) for (const [k, posts] of Object.entries(postsOf(side))) for (const n of Object.keys(posts)) expect(MAPS[k as ZoneId].marks.some(q => q[0] === n), `${k}: ${n}`).toBe(true);
});

describe("the Horde's towns", () => {
  const theirs = Object.keys(PACT_TOWNS) as ZoneId[];
  it('stand clear of every landmark and lair, on named places that exist', () => {
    for (const k of theirs) {
      const m = mapFor(k, 'horde'), a = PACT_TOWNS[k]!.at;
      if (typeof a === 'string') expect(MAPS[k].marks.some(q => q[0] === a), `${k} ${a}`).toBe(true);
      const far = (x: number, y: number, r: number) => Math.max((Math.abs(x - m.settle[0]) * 4 - r) - SETTLEMENT.wide / 2, (Math.abs(y - m.settle[1]) * 4 - r) - SETTLEMENT.deep / 2);
      for (const [i, [name, kind, x, y]] of m.marks.entries()) if (kind) expect(far(x, y, markRadius(kind, k, m.marks.slice(0, i).filter(q => q[1] === kind).length)), `${k}: ${name}`).toBeGreaterThan(-1);
      expect(far(...m.lair, 12), `${k}: lair`).toBeGreaterThan(-1);
      expect(m.settle[0], k).toBeGreaterThan(8); expect(m.settle[1], k).toBeGreaterThan(6); expect(m.w - m.settle[0], k).toBeGreaterThan(8); expect(m.h - m.settle[1], k).toBeGreaterThan(6);
    }
  });
  it('are laid out with a way in, a market, his flight master and his own people', () => {
    for (const k of theirs) {
      const z = at(k as WildKind), t = z.town!;
      expect(t.name).toBe(mapFor(k, 'horde').sett); expect(z.camps.length, k).toBeGreaterThan(20); expect(standable(z, z.start), k).toBe(true);
      expect(['wyvern', 'bat', 'dragonhawk'], k).toContain(t.flight.beast); expect(t.pieces.some(p => p.kind.startsWith('t_market_')), k).toBe(true); expect(t.gates.length, k).toBeGreaterThan(0);
      for (const f of t.folk) expect(f.kind, k).toMatch(/_(orc|troll|tauren|deathless|bloodelf)$/);
      expect(z.camps.every(c => Math.abs(c.x - t.x) > t.wide / 2 || Math.abs(c.z - t.z) > t.deep / 2), k).toBe(true);
    }
  }, 120000);
  it('are built of their own people\'s buildings (docs/horde-towns.md, docs/alliance-towns.md, docs/human-towns.md), every one standing and every one a model', () => {
    const models = import.meta.glob('../../public/models/props/lm_*.glb');
    const all = [...Object.entries({ ...GOBLIN_KITS, ...SHARED_KITS, ...PACT_KITS }).map(([k, kit]) => ({ k, kit, side: 'horde' as const })), ...Object.entries({ ...ALLIANCE_KITS, ...CAMP_KITS, ...HUMAN_KITS }).map(([k, kit]) => ({ k, kit, side: 'alliance' as const })), ...Object.entries(HUMAN_CAMPS).map(([k, kit]) => ({ k, kit, side: 'alliance' as const }))];
    for (const { k, kit, side } of all) {
      const p = (side === 'horde' ? at(k as WildKind) : zone(zoneSeed(seedFor(1234, side), k as WildKind))).town!.pieces, count = (kind: string) => p.filter(q => q.kind === kind).length;
      const built = [...kit.halls, ...kit.homes];
      for (const id of built) expect(count(`t_home_pt${id}`), `${k} ${id}`).toBe(built.filter(x => x === id).length);
      for (const w of kit.watch ?? []) expect(count(`t_watch_pt${w}`), `${k} ${w}`).toBeGreaterThan(0);
      for (const [kind] of [kit.heart, ...(kit.about ?? [])]) expect(count(kind), `${k} ${kind}`).toBeGreaterThan(0);
      expect(p.filter(q => q.kind.slice(6) in YARD || kit.yard.some(y => modelOf(y) === q.kind) || (TOWN_MORE[`${k}/${side}`] ?? []).some(m => m[0] === q.kind)).length, `${k}: things about its yards`).toBeGreaterThanOrEqual(7);
      for (const q of p) { const m = pactModel(q.kind) ?? (q.kind.startsWith('lm_pt_') ? q.kind : ''); if (m) expect(`../../public/models/props/${m}.glb` in models, m).toBe(true); }
    }
  }, 120000);
  it("gives quests in every zone but the Alliance's own country, and a new character's in his", () => {
    const s = newGame(1, zoneSeed(HOME, 'town'), { level: 1, xp: 0, bounty: true });
    for (const k of ZONES) if (hasQuests(k)) { if (questsFor(k, 'horde')) expect(zoneQuests(s, k).length, k).toBeGreaterThanOrEqual(3); else expect(zoneQuests(s, k)).toEqual([]); }
    expect(ZONES.filter(k => questsFor(k, 'horde') && hasQuests(k) && k !== 'enclave' /* (the Death Knights') */ && con(zoneLevelOf(s, k), 1) === 'white').sort()).toEqual(['durotar', 'eversong', 'mulgore', 'tirisfal']);
  });
});

it('sets a character moved to the other side down afresh', () => {
  const was = newGame(1, zoneSeed(1234, 'town'), { level: 20, xp: 0 }); was.player.pos = { x: was.player.pos.x + 3, z: was.player.pos.z };
  const now = carryOver(newGame(1, zoneSeed(HOME, 'town'), { level: 20, xp: 0 }), was);
  expect(now.player.pos).toEqual(city.start);
});

// Steve 2026-12-25: "Each zones settlement will have a bounty board".
it("has a quest board in every settlement, both sides': near where you land, with room to stand and read it, and a way to it", () => {
  for (const side of ['alliance', 'horde'] as const) for (const k of ZONES) {
    if (!hasQuests(k) || !questsFor(k, side)) continue;
    const s = newGame(1, zoneSeed(seedFor(1234, side), k), { level: Math.max(1, zoneLevelOf(newGame(1, zoneSeed(1234, 'town'), { level: 1, xp: 0, bounty: true }), k)), xp: 0, bounty: true }), z = zone(s.worldSeed), at = boardAt(s)!, land = z.flight.land, why = `${side} ${k}`;
    expect(at, why).toBeTruthy(); expect(inTown(z.town!, at), why).toBe(true); const far = Math.hypot(at.x - land.x, at.z - land.z); expect(far, why).toBeGreaterThan(2.3); expect(far, why).toBeLessThan(20);
    const read = { x: at.x, z: at.z + 1.8 }, there = { ...read }; collide(s.worldSeed, there, 0.45); expect(Math.hypot(there.x - read.x, there.z - read.z), why).toBeLessThan(0.05);
    expect(route(z, land, [read]), why).toBeTruthy();
    tidyBounties(s); expect(s.givers.length, why).toBe(k === 'moonglade' ? 2 : 3); expect(s.givers.every(g => g.where === k), why).toBe(true);
  }
}, 120000);

// Steve 2026-12-25: no quests, for either side, where only the other has a town.
describe("a zone that's only the other side's", () => {
  const his = (side: 'alliance' | 'horde', level = 20) => newGame(1, zoneSeed(seedFor(1234, side), 'town'), { level, xp: 0, bounty: true });
  it('gives no quests, has no board for them and no flight to it; at every level there are two zones or more that are white', () => {
    for (const side of ['alliance', 'horde'] as const) for (let level = 1; level <= 60; level++) {
      const s = his(side, level), to = flights(s).filter(k => k !== 'town');
      for (const k of to) expect(questsFor(k, side), `${side} ${k}`).toBe(true);
      expect(to.filter(k => con(zoneLevelOf(s, k), level) === 'white').length, `${side} ${level}`).toBeGreaterThanOrEqual(2);
    }
    for (const [side, k] of [['alliance', 'durotar'], ['horde', 'westfall']] as const) { const s = newGame(1, zoneSeed(seedFor(1234, side), k), { level: 20, xp: 0, bounty: true }); expect(boardAt(s)).toBeNull(); expect(run(s, 40).s.givers).toEqual([]); }
    expect(ZONES.filter(k => hasQuests(k) && !questsFor(k, 'alliance')).sort()).toEqual(['badlands', 'barrens', 'durotar', 'eversong', 'ghostlands', 'mulgore', 'silverpine', 'tirisfal']);
  });
  it('has its quests out of the log of one who had them', () => {
    const quest = zoneQuests(newGame(1, zoneSeed(HOME, 'town'), { level: 20, xp: 0 }), 'durotar')[0].id, mine = zoneQuests(his('alliance'), 'westfall').find(q => q.kind === 'slay')!.id;
    const s = his('alliance'); s.givers = [{ quest, have: 0, status: 'taken', at: 0, where: 'durotar', step: 1 }, { quest: mine, have: 0, status: 'taken', at: 0, where: 'westfall', step: 1 }];
    tidyBounties(s); expect(s.givers.map(g => g.where)).toEqual(['westfall']);
  });
});

describe("quests against the other side's towns (Steve 2026-12-25)", () => {
  const taken = (quest: 'assault_nightelf', where: WildKind): State => { const s = newGame(1, zoneSeed(HOME, where), { level: 30, xp: 0 }); s.givers = [{ quest, have: 0, status: 'taken', at: 0, where, step: 1 }]; return s; };
  it("name the place, and only its own guards count: the arrow leads to them, not to another post's", () => {
    const s = taken('assault_nightelf', 'moonwood'), q = questDef(s, 'assault_nightelf'), z = at('moonwood');
    expect([q.name, q.items, q.held]).toEqual(['The Sack of Astranaar', 'Astranaar guards', 'Astranaar']); expect(slayLine(q)).toBe(`Slay ${q.need} Astranaar guards`);
    const camp = (own: boolean) => z.camps.find(c => c.held && (c.held === 'Astranaar') === own)!, mob = (own: boolean) => { const c = camp(own); return { type: c.enemies[0], camp: c.id } as Enemy; };
    expect(askedBy(s, q, mob(true))).toBe(true); expect(askedBy(s, q, mob(false))).toBe(false);
    const goals = objectives(s); expect(goals.length).toBeGreaterThan(0); for (const g of goals) expect(Math.hypot(g.x - z.rival!.x, g.z - z.rival!.z)).toBeLessThan(40);
  });
  it('are kept over an update, given only against the other side, and never in a new character\'s first set', () => {
    const s = taken('assault_nightelf', 'moonwood'); expect(carryOver(newGame(1, zoneSeed(HOME, 'moonwood'), { level: 30, xp: 0 }), s).givers[0]).toMatchObject({ quest: 'assault_nightelf', where: 'moonwood' });
    for (const side of ['alliance', 'horde'] as const) {
      const g = newGame(1, zoneSeed(seedFor(1234, side), 'town'), { level: 60, xp: 0 }), all = ZONES.flatMap(k => zoneQuests(g, k)).filter(q => q.assault);
      expect(new Set(all.map(q => q.assault)).size).toBe(side === 'horde' ? 6 : 5); for (const q of all) expect(sideHeld(q.assault!)).not.toBe(side);
    }
    for (let n = 0; n < 40; n++) { const g = newGame(n, zoneSeed(HOME, 'durotar')); g.givers = []; stockBoard(g, 'durotar'); expect(g.givers).toHaveLength(3); expect(g.givers.some(x => x.quest.startsWith('assault'))).toBe(false); }
  });
});
