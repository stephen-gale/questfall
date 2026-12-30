// The zones' maps (src/engine/maps): what Steve's rules ask of every zone's layout (docs/zone-rules.md), all 66 of them.
// Each is laid out once and everything asked of it there: a zone's map is the same whatever the seed (the first test),
// and laying one out is what takes the time, so a new rule for every zone belongs here rather than in a loop of its own.
import { settleOf } from './settlements';
import { FLY_OUT, WAY } from './townLies';
import { beforeAll, describe, expect, test } from 'vitest';
import { endOf, hasQuests, MAPS, mapRows } from './maps';
import { FAR, FAR_LEVEL, FAR_ORDER, isFar } from './maps/continents';
import { assaultAt, assaultIn } from './assaults';
import { GARRISON, HOLD, isGarrison, type GarrisonType } from './garrison';
import { mapFor, questsFor } from './maps/pact';
import { VILLAGES } from './villages';
import { metBy } from './guardians';
import { flierOf, peoplesOf } from './peoples';
import { seedFor, type Faction } from './sides';
import { SETTLES } from './settlements';
import { BY_WATER, CELL, WORLD, ZONES, cellProps, dungeonAt, standable, zone, zoneAreas, zoneKind, zoneSeed, type Zone, type ZoneKind } from './world';
import { chestSpots } from './chests';
import { DG_MODEL } from './dungeonModels';
import { DRESS, madeOf } from './dungeons';
import { placesOf } from './explore';
import { markProps } from './landmarks';
import { BIOME_LABEL, settlementName } from './names';
import { route } from './nav';
import { ZONE_RARES } from './rares';
import { killQuest, QUESTS } from './talents';
import { FIRE, SETTLEMENT, SIDE_OUT, sizeOf, walledOf, inTown } from './town';
import { bossIn, CHEST, SPREAD, VARIANTS, ZONE_LEVEL } from './tuning';
import { zoneQuests, fitCamps } from './sim';
import { newGame, run, secs, take, there } from './testkit';

const FIGURES = import.meta.glob('../../public/models/folk_*.glb');
const key = (p: { x: number; z: number }) => `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`;
const reach = (from: string, ok: (k: string) => boolean, diagonal = false) => {
  const seen = new Set([from]), todo = [from];
  while (todo.length) { const [x, y] = todo.pop()!.split(',').map(Number); for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) { if (!diagonal && dx && dy) continue; const n = `${x + dx},${y + dy}`; if (!seen.has(n) && ok(n)) { seen.add(n); todo.push(n); } } }
  return seen;
};

test('every vanilla zone and dungeon is a zone, 40 and 26 (Steve, 2026-12-23)', () => {
  expect(ZONES).toHaveLength(66 + FAR_ORDER.length);
  expect(ZONES.filter(k => MAPS[k].dungeon && !(k in FAR))).toHaveLength(26);
  expect(Object.keys(ZONE_LEVEL).sort()).toEqual([...ZONES].sort()); // (every one with its level)
  expect(new Set(ZONES.map(k => MAPS[k].name)).size).toBe(ZONES.length); expect(new Set(ZONES.map(k => MAPS[k].sett)).size).toBe(ZONES.length);
});

test('other continents: every zone in the seeds\' order once, at their level, and every zone its own seed', () => {
  expect([...FAR_ORDER].sort()).toEqual(Object.keys(FAR).sort());
  for (const k of FAR_ORDER) if (isFar(k)) expect(ZONE_LEVEL[k], k).toBe(FAR_LEVEL);
  expect(new Set(ZONES.map(k => zoneSeed(7, k))).size).toBe(ZONES.length);
  for (const k of ZONES) expect(zoneKind(zoneSeed(7, k)), k).toBe(k);
});

test('the city has no chests', () => { expect(chestSpots(zoneSeed(1, 'town'))).toEqual([]); });

// (Every zone as the Alliance finds it, and those the Horde finds otherwise as they do: maps/pact.ts.)
describe.each(ZONES.flatMap(k => (mapFor(k, 'horde') === MAPS[k] ? ['alliance' as const] : ['alliance' as const, 'horde' as const]).map(side => [k, side] as [typeof k, Faction])))('%s, %s', (k, side) => {
  const m = mapFor(k, side), seed = (n: number) => zoneSeed(seedFor(n, side), k);
  let z!: Zone, d!: Zone['dungeons'][number];
  beforeAll(() => { z = zone(seed(7)); d = z.dungeons[0]; });
  test('one map, the same whatever the seed (Steve 2026-12-17), under its own name and its settlement\'s', () => {
    const plain = (v: unknown) => JSON.stringify(v, (_, x) => x instanceof Set ? [...x] : x instanceof Map ? [...x] : x);
    expect(plain(zone(seed(101))) === plain(z)).toBe(true);
    expect(z.kind).toBe(k); expect(z.name).toBe(BIOME_LABEL[k]); expect(z.town!.name).toBe(settlementName(k, side));
    expect(z.dungeons).toHaveLength(1); expect(d.zone).toBe(k); expect(d.kind).toBe(m.look);
    expect((d.box.cx1 - d.box.cx0 + 1) * CELL).toBeLessThanOrEqual(WORLD.hw * 2);
  });
  test('at least three landmarks (Steve), all placed', () => {
    expect(d.places).toHaveLength(m.marks.length + 1); // (what's explored is counted by the map: dungeonLeft.ts)
    const kinds = m.marks.map(x => x[1]).filter(Boolean);
    expect(kinds.length).toBeGreaterThanOrEqual(3);
    expect(z.marks!.map(x => x.kind).sort()).toEqual([...kinds, ...Object.values(VILLAGES).filter(v => v.spot && v.at.startsWith(`${k}/`)).map(() => 'outpost')].sort()); // (WoW's lone buildings with no name are on no list of places: outposts.txt)
    expect(z.marks!.filter(x => !markProps(x, () => 0.5).some(p => p.kind !== '_block')).map(x => x.kind), 'named, and nothing stands there').toEqual([]); // (Winterfin's huts, 2026-12-27)
  });
  if (ZONE_RARES[k]) test('every rare elite of its has a camp of its kind to stand in (Steve, 2026-12-23)', () => {
    expect(ZONE_RARES[k].filter(r => !z.camps.some(c => !c.boss && (r.at ? c.rare && c.who === r.name : !c.who && c.enemies.includes(r.of)))).map(r => r.name)).toEqual([]);
  });
  const dress = DRESS[k];
  if (dress) test('a dungeon with its own scenery: every room it names is there, every piece is built, no set piece is another dungeon\'s', () => {
    const names = m.marks.map(x => x[0]), own = (t: string) => `dg_${dress.code}_${t}`;
    const rooms = [dress.plain, ...dress.rooms.map(([, r]) => r)];
    expect(dress.rooms.flatMap(([n]) => n).filter(n => !names.includes(n))).toEqual([]);
    expect([...dress.bits.map(b => b[0]), ...(dress.solid ?? []), ...rooms.flatMap(r => r.solid ?? []), ...rooms.flatMap(r => [...(r.set ?? []), ...(r.by ?? [])].map(s => s[0]))].filter(t => !DG_MODEL[own(t)])).toEqual([]);
    const kinds = m.marks.map(x => x[1]).filter(Boolean) as string[];
    expect(kinds.filter(t => !t.startsWith(`dg_${dress.marks ?? dress.code}_`) || !DG_MODEL[t])).toEqual([]);
    expect(new Set(kinds).size).toBe(kinds.length);
    // (one piece that isn't there leaves its whole stretch of the zone undrawn)
    const laid = new Set([...z.dungeons[0].open].flatMap(c => { const [x, y] = c.split(',').map(Number); return cellProps(seed(7), x, y).map(p => p.kind); }));
    expect([...laid].filter(t => t.startsWith('dg_') && !DG_MODEL[t])).toEqual([]);
    // (What each place has that's its own finds room there: Steve, 2026-12-25.)
    expect(Object.keys(dress.own ?? {}).filter(n => !names.includes(n))).toEqual([]);
    expect([...new Set(Object.values(dress.own ?? {}).join(' ').split(' ').filter(Boolean).map(w => madeOf(dress.code, w.replace(/[!~*].*/, ''))))].filter(t => !laid.has(t))).toEqual([]);
  });
  test('its settlement, where you land: walled where its WoW town is, the flight master inside, gates toward its passes you can walk out of', () => {
    const t = z.town!;
    expect({ wide: t.wide, deep: t.deep }).toEqual(m.dungeon ? SETTLEMENT : sizeOf(m.sett));
    expect(inTown(t, z.flight.at, -1)).toBe(true); expect(inTown(t, z.start, -1)).toBe(true);
    expect(Math.hypot(z.flight.at.x - z.start.x, z.flight.at.z - z.start.z)).toBeLessThan(4);
    expect(t.flight.roost && t.pieces.some(p => p.kind === `lm_roost_${t.flight.beast}`)).toBe(true); // (the flight master's beast on its roost, his banner by him)
    expect(t.pieces.filter(p => p.kind === `lm_flag_${t.flight.beast}`)).toHaveLength(1);
    if (!m.dungeon) expect([t.folk.find(f => f.flight)!.kind, t.flight.beast]).toEqual(flierOf(k, side)); // (its WoW town's own: Steve 2026-12-24)
    // (A dungeon's way in has the dungeon's own things about it and nothing of a village's: Steve 2026-12-25.)
    if (m.dungeon) { expect(t.pieces.filter(p => !/^(dg_|_block|lm_roost_|lm_flag_)/.test(p.kind))).toEqual([]); expect(t.pieces.filter(p => p.kind.startsWith('dg_')).length).toBeGreaterThanOrEqual(12); }
    else { expect(t.pieces.filter(p => /^t_(home|tavern|blacksmith|church|lumbermill|windmill)_/.test(p.kind)).length).toBeGreaterThanOrEqual(side === 'horde' || settleOf(k, side)?.kit ? 3 : 4); expect(t.pieces.filter(p => p.kind.startsWith('t_market_'))).toHaveLength(1); }
    expect(t.pieces.filter(p => p.kind.startsWith('t_tavern_'))).toHaveLength(0); // (the city's tavern is the only one: Steve 2026-12-20)
    // (Its people are its WoW town's own, each with a model: Steve 2026-12-24.)
    if (!m.dungeon) {
      const own = peoplesOf(k, side).map(([p]) => p as string), of = (f: { kind: string }) => f.kind.split('_')[2].replace('broken', 'draenei');
      expect(t.folk.filter(f => !f.flight && !own.includes(of(f)) && f.kind !== 'folk_guard_orc')).toEqual([]);
      expect(t.folk.filter(f => of(f) === own[0]).length).toBeGreaterThanOrEqual(Math.floor(t.folk.length / 3));
    }
    expect(t.folk.filter(f => !f.kind.startsWith('folk_ebon_') && !(`../../public/models/${f.kind}.glb` in FIGURES))).toEqual([]);
    // (Its board, if it has one, clear of the flight master's wing, which floats over his head and so over whatever's just behind him on the screen; and never right against a building: 2026-12-26.)
    if (t.board) { const b = t.board, f = t.flight.at; expect(Math.abs(b.x - f.x) >= 2.7 || b.z < f.z - 5 || b.z > f.z + 2).toBe(true); expect(Math.min(...t.pieces.filter(p => p.r > 1.5).map(p => Math.hypot(p.x - b.x, p.z - b.z) - p.r))).toBeGreaterThan(1.9); }
    expect(t.folk.filter(f => f.giver !== undefined)).toHaveLength(0); // (nor quests: the board's in the city)
    if (walledOf(k, side)) expect(t.pieces.some(p => p.kind.startsWith('t_wall'))).toBe(true); else expect(t.pieces.some(p => p.kind.startsWith('t_wall') || p.kind.startsWith('t_tower'))).toBe(false);
    // (Every landmark's road comes in at a gate (Steve 2026-12-19); a lone building has none (outposts.txt).)
    if (!m.dungeon) for (const e of z.marks!.filter(m => m.kind !== 'outpost')) {
      const by = [...d.road!].find(c => { const [x, y] = c.split(',').map(Number); return Math.hypot((x + 0.5) * CELL - e.x, (y + 0.5) * CELL - e.z) < 26; })!;
      const seen = [...reach(by, c => d.road!.has(c), true)].map(c => c.split(',').map(Number));
      expect(t.gates.some(g => seen.some(([x, y]) => Math.hypot((x + 0.5) * CELL - g.at.x, (y + 0.5) * CELL - g.at.z) < 8)), `-> ${e.kind}`).toBe(true);
    }
    const s = newGame(1, seed(7)); s.enemies = []; s.camps.forEach(c => { c.status = 'cleared'; c.timer = 1e9; });
    s.player.pos = { ...t.start };
    expect(inTown(t, run(s, secs(4), { move: SIDE_OUT[t.gates[0].side] }).s.player.pos)).toBe(false);
    for (const c of z.camps) expect(inTown(t, c, 6)).toBe(false); // (no camp inside or right outside its walls)
  });
  // Steve 2026-12-26: "Ensure when players fly to a zone they aren't surrounded by buildings or obstacles. It should be a clear path around and out the town".
  if (!m.dungeon) test('where you land is open ground, with a broad way to the middle, the quest board, every door and out of every gate', () => {
    const t = z.town!, f = t.flight, land = f.land, solid = t.pieces.filter(p => p.r > 0), off = (a: { x: number; z: number }, b: { x: number; z: number }) => Math.hypot(a.x - b.x, a.z - b.z);
    const his = (p: { x: number; z: number }) => off(p, f.roost!.at) < 1.5;
    expect(solid.filter(p => !his(p) && off(p, land) < p.r + 3).map(p => p.kind)).toEqual([]);
    // (The flight master out by the town's edge on his WoW town's side, inside it, and you on the middle's side of him: Steve 2026-12-28.)
    const way = settleOf(k, side)?.lie?.fly; expect(inTown(t, f.at, -2)).toBe(true); expect(off(land, t)).toBeLessThan(off(f.at, t) + 1);
    if (way) { expect(Math.abs(f.at.x - t.x - WAY[way].x * FLY_OUT.x)).toBeLessThanOrEqual(3); expect(Math.abs(f.at.z - t.z - WAY[way].z * FLY_OUT.z)).toBeLessThanOrEqual(3); }
    expect(t.pieces.filter(p => /^t_(home|market|church|blacksmith|windmill|lumbermill|watch)/.test(p.kind) && Math.abs(p.x - land.x) < 3 && p.z > land.z && p.z - land.z < 7).map(p => p.kind)).toEqual([]); // (no house between you and the camera)
    expect(Math.abs(land.x - f.at.x) > 2.6 || land.z > f.at.z + 1.4).toBe(true); // (nor his wing over you)
    if (t.board) { expect(off(t.board, t)).toBeLessThan(6.5); expect(off(t.board, land)).toBeLessThan(20); } // (Steve 2026-12-26: "in the centre or near center of the town")
    // (Clear of every building, and never across a door: Steve 2026-12-26, "almost blocking the door".)
    if (t.board) {
      const b = t.board;
      expect(solid.filter(p => /^_wall|^t_(?!well)|tent/.test(p.kind) && off(p, b) < p.r + 4).map(p => p.kind)).toEqual([]);
      expect(t.lanes.filter(([d]) => off(d, b) < 5 || (Math.abs(d.x - b.x) < 2.4 && b.z > d.z && b.z - d.z < 7.5))).toEqual([]);
    }
    // (On foot from there over half-metre squares, `wide` clear either side of you.)
    const N = t.wide * 2 + 9, M = t.deep * 2 + 9, at = (i: number) => ({ x: t.x + (i % N - (N - 1) / 2) / 2, z: t.z + (Math.floor(i / N) - (M - 1) / 2) / 2 }), cell = (p: { x: number; z: number }) => Math.round((p.z - t.z) * 2 + (M - 1) / 2) * N + Math.round((p.x - t.x) * 2 + (N - 1) / 2);
    const walked = (wide: number) => {
      const shut = Array.from({ length: N * M }, (_, i) => { const p = at(i); return solid.some(q => off(q, p) < q.r + wide); }), seen = new Set([cell(land)]), todo = [...seen];
      while (todo.length) { const i = todo.pop()!, x = i % N; for (const j of [x ? i - 1 : -1, x < N - 1 ? i + 1 : -1, i - N, i + N]) if (j >= 0 && j < N * M && !shut[j] && !seen.has(j)) { seen.add(j); todo.push(j); } }
      return (p: { x: number; z: number }, d: number) => [...seen].some(i => off(at(i), p) < d);
    };
    const near = walked(1), squeeze = walked(0.6);
    for (const g of t.gates) expect(near({ x: g.at.x + SIDE_OUT[g.side].x, z: g.at.z + SIDE_OUT[g.side].z }, 0.8), `gate ${g.side}`).toBe(true);
    for (const [door] of t.lanes) expect(squeeze(door, 2.2), `door ${door.x - t.x},${door.z - t.z}`).toBe(true);
    if (t.board) expect(near({ x: t.board.x, z: t.board.z + 1.8 }, 0.8)).toBe(true);
  });
  test('its fires burn clear of every wall, tent, door and store (Steve, 2026-12-26)', () => {
    for (const t of [z.town!, ...(z.rival ? [z.rival] : [])]) for (const f of t.pieces.filter(p => FIRE.test(p.kind))) {
      const off = (q: { x: number; z: number }) => Math.hypot(q.x - f.x, q.z - f.z) - (f.r || 0.5);
      expect(t.pieces.filter(q => q !== f && (/^_wall|tent/.test(q.kind) ? off(q) < q.r + 2.9 : (q.r > 0 || /^t_(barrel|crate|sack|bucket|lumber|wheelbarrow)/.test(q.kind)) && off(q) < Math.max(q.r, 0.5) + 1.7)).map(q => `${f.kind} by ${q.kind}`), t.name).toEqual([]);
      if (!m.dungeon) expect(t.lanes.filter(([d]) => off(d) < 2.4)).toEqual([]);
    }
  });
  test('closed in by its rim: no zone is walked out of (Steve, 2026-12-24)', () => {
    for (let n = 0; n < 40; n++) {
      const f = n / 40, side = [{ x: WORLD.hw - 2, z: -WORLD.hh + f * 2 * WORLD.hh }, { x: -WORLD.hw + 2, z: -WORLD.hh + f * 2 * WORLD.hh }, { x: -WORLD.hw + f * 2 * WORLD.hw, z: -WORLD.hh + 2 }, { x: -WORLD.hw + f * 2 * WORLD.hw, z: WORLD.hh - 2 }];
      for (const p of side) expect(standable(z, p)).toBe(false);
    }
  });
  test('its chests\' spots: on open ground and well apart', () => {
    const spots = chestSpots(seed(7));
    for (const p of spots) expect(standable(z, p)).toBe(true);
    for (const a of spots) for (const b of spots) if (a !== b) expect(Math.hypot(a.x - b.x, a.z - b.z)).toBeGreaterThanOrEqual(CHEST.gap);
  });
  test('its mobs keep to areas of one kind each, spread apart: its map\'s own and their kind\'s other forms', () => {
    // (Moonglade has only Omen's Minions, by his pool: nothing else fights there in WoW. Steve, 2026-12-28.)
    if (k === 'moonglade') { expect(z.camps.length).toBeGreaterThanOrEqual(16); expect(z.camps.every(c => c.held || c.enemies.every(e => e === 'silvermane'))).toBe(true); }
    else { expect(z.camps.length).toBeGreaterThanOrEqual(40); expect(new Set(z.camps.map(x => x.tier))).toEqual(new Set([0, 1, 2, 3])); }
    const areas = new Map<number, typeof z.camps>();
    // (Its quiet ground has only a few lone wildlife, LONE: its pockets are what count here.)
    for (const c of z.camps) if (c.area !== undefined && !c.held) { expect(c.boss).toBeFalsy(); expect(c.enemies).toHaveLength(1); if (!c.lone) areas.set(c.area, [...(areas.get(c.area) ?? []), c]); }
    expect(areas.size).toBeGreaterThanOrEqual(k === 'moonglade' ? 2 : 7); // (the Scarlet armoury the fewest)
    expect([...areas].filter(([n, a]) => a.length + z.camps.filter(c => c.was === n).length >= SPREAD.count - 3).length).toBeGreaterThanOrEqual(areas.size * 0.65); // (the cove's shallows are tight)
    for (const a of areas.values()) {
      const tier = Math.max(...a.map(c => c.tier)); expect(a.every(c => c.tier === tier)).toBe(true);
      const near = a.map(c => Math.min(...a.filter(o => o !== c).map(o => Math.hypot(o.x - c.x, o.z - c.z))));
      expect(near.filter(n => n >= SPREAD.gap * 0.5).length).toBeGreaterThanOrEqual(a.length * (k === 'cove' || BY_WATER.includes(a[0].enemies[0]) ? 0.5 : 0.6)); // (the shore is tight)
    }
    const of = [...m.pockets, ...(m.bands ?? [])].map(p => p[0]), kin = new Set([...of, ...VARIANTS.filter(v => [...v.kinds, ...v.lead ?? []].some(e => of.includes(e))).flatMap(v => [...v.kinds, ...v.lead ?? []]), ...(of.includes('goblin') ? ['shredder'] : [])]);
    for (const e of new Set(z.camps.filter(x => !x.boss && !x.held && !x.who).flatMap(x => x.enemies))) expect(kin.has(e), e).toBe(true);
  });
  test('its boss waits in his lair, far off, with two of his toughest', () => {
    const q = QUESTS.find(x => x.kind === 'boss' && x.in === k), who = bossIn(k);
    if (!q || q.off) return; // (a dungeon's: no quest)
    const s = there(take(newGame(1, seedFor(7, side)), q.id, 0, k), k);
    s.player.pos = { ...z.lairs[k]! };
    const r = run(s, 2).s;
    if (m.bosses) { // (a raid's bosses are always in, each in his own room, the last in the lair)
      expect(new Set(m.bosses.map(b => b[0])).size).toBe(m.bosses.length); expect(m.bosses.map(b => b[0])).toContain(who.boss);
      expect(z.camps.filter(c => c.boss).map(c => c.enemies[0]).sort()).toEqual(m.bosses.map(b => b[0]).filter(b => metBy(b, side)).sort()); // (some fight for one side, and only the other meets them)
      fitCamps(s); expect(run(s, 40).s.enemies.some(e => e.type === who.boss)).toBe(true); return;
    }
    expect(r.enemies.find(e => e.id === r.boss)!.type).toBe(who.boss);
    expect(r.enemies.filter(e => e.type === who.escort && e.camp === 0)).toHaveLength(2);
    expect(Math.hypot(z.lairs[k]!.x - z.start.x, z.lairs[k]!.z - z.start.z)).toBeGreaterThan(side === 'horde' ? 36 : 100); // (the Horde's towns stand where WoW's do, some of them nearer it)
  });
  test('its rows fill its box, and everything there can be walked to', () => {
    const rows = mapRows(m); expect(rows).toHaveLength(m.h); for (const r of rows) expect(r).toHaveLength(m.w);
    const seen = reach(key(z.flight.land), c => d.open.has(c) || !!d.woods?.has(c));
    // (A place nobody walks to, the other gunship's deck: all of a piece, and cut off.)
    if (m.apart) { const there = key({ x: (d.box!.cx0 + m.apart[0]) * 4, z: (d.box!.cz0 + m.apart[1]) * 4 }); expect(seen.has(there)).toBe(false); for (const c of reach(there, c => d.open.has(c))) seen.add(c); }
    // (The sea, lakes' middles and lava can't be walked into; the shallows can.)
    for (const c of [...d.deep, ...d.lava]) expect(d.open.has(c)).toBe(false);
    for (const c of d.water) expect(d.open.has(c)).toBe(true);
    for (const c of d.road!) expect(seen.has(c)).toBe(true);
    for (const p of [...z.camps, ...z.marks!, z.lairs[k]!, ...chestSpots(seed(7))]) expect(seen.has(key(p)), `${Math.round(p.x)},${Math.round(p.z)}`).toBe(true);
    expect(chestSpots(seed(7))).toHaveLength(6);
    expect(placesOf(z).length).toBeGreaterThanOrEqual(5);
  });
  test('from the flight point the guide finds a way to the lair and every area of mobs, no leg of it through a wall', () => {
    expect(standable(z, z.start)).toBe(true);
    const one = new Map(z.camps.map(c => [c.area, c])); // (a camp of each: that every one can be walked to is checked above)
    for (const t of [z.lairs[k]!, ...one.values()]) {
      const r = route(z, z.start, [t]); expect(r).not.toBeNull();
      let at = z.start, clear = true;
      for (const p of r!.way) {
        for (let n = 1; n <= 20; n++) { const q = { x: at.x + (p.x - at.x) * n / 20, z: at.z + (p.z - at.z) * n / 20 }; if (dungeonAt(z, q) ? !d.open.has(key(q)) : n === 20 && !standable(z, q)) clear = false; }
        at = p;
      }
      expect(clear, `${Math.round(t.x)},${Math.round(t.z)}`).toBe(true);
    }
  });
  test('its roads are joined up and end only at somewhere', () => {
    if (m.dungeon) { expect(d.road!.size).toBe(0); return; }
    const road = d.road!, first = [...road][0], all = reach(first, c => road.has(c), true);
    // (All one network, but where the settlement itself stands between two gates' roads.)
    const gates = z.town!.gates; let left = [...road].filter(c => !all.has(c)), parts = 1;
    while (left.length) { const s = reach(left[0], c => road.has(c), true); left = left.filter(c => !s.has(c)); parts++; }
    expect(parts).toBeLessThanOrEqual(gates.length);
    const ends = [...z.marks!, ...(z.bridges ?? []).flatMap(b => [endOf(b, -1), endOf(b, 1)]), z.lairs[k]!, ...gates.map(g => g.at), ...(z.rival?.gates ?? []).map(g => g.at)];
    for (const c of road) {
      const [x, y] = c.split(',').map(Number); let n = 0;
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) if ((dx || dy) && road.has(`${x + dx},${y + dy}`)) n++;
      if (n <= 1) expect(Math.min(...ends.map(p => Math.hypot(p.x - (x + 0.5) * CELL, p.z - (y + 0.5) * CELL))), c).toBeLessThan(26);
    }
  });
  test('no mob is the other side of a wall from the spots its kind keeps to', () => {
    // (Gnomeregan's sentries had one in the room next door: the arrow led there and back, 14 minutes of it.)
    const rounds = m.pockets.map(p => p[3].map(([hx, hy]) => {
      const cx = hx + d.box.cx0, cz = hy + d.box.cz0, far = new Map([[`${cx},${cz}`, 0]]);
      for (const c of far.keys()) { const [x, y] = c.split(',').map(Number), w = far.get(c)! + CELL; if (w <= SPREAD.walk) for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) { const n = `${x + dx},${y + dy}`; if (!far.has(n) && d.open.has(n) && !d.lava.has(n)) far.set(n, w); } }
      return { x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL, far };
    }));
    // (The cove's sea folk aside: their spots are moved out into the shallows as it's laid out, `coveDressing`.)
    // (Nor an area moved whole, its own spots cut off: layMap.)
    const cut = (area: number) => m.pockets[area][3].every(([hx, hy]) => !d.open.has(`${hx + d.box.cx0},${hy + d.box.cz0}`));
    for (const c of z.camps) if (c.area !== undefined && c.area < m.pockets.length && !c.boss && !cut(c.area) && !(m.look === 'cove' && ['naga', 'waterelemental'].includes(m.pockets[c.area][0]))) expect(rounds[c.area].some(h => (h.far.get(key(c)) ?? Infinity) <= Math.hypot(h.x - c.x, h.z - c.z) * SPREAD.round + 2 * CELL), `${c.enemies[0]} ${Math.round(c.x)},${Math.round(c.z)}`).toBe(true);
  });
  test('no farm field on a road or the verge it spills over (Steve, 2026-12-27)', () => {
    for (const [c, props] of z.siteCells) if (props.some(p => p.kind.startsWith('lm_field_'))) {
      const [x, y] = c.split(',').map(Number);
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) expect(d.road!.has(`${x + dx},${y + dy}`), c).toBe(false);
    }
  });
  test('its mobs: off the roads and out of the settlement, murlocs by water, enough for its quests', () => {
    for (const c of z.camps) expect(d.road!.has(key(c)), `${c.enemies[0]} ${Math.round(c.x)},${Math.round(c.z)}`).toBe(false);
    // (Blackfathom's murlocs stand by Gelihast's Shrine, where WoW has them, with no water in walking reach.)
    for (const c of z.camps) if (BY_WATER.includes(c.enemies[0]) && !(c.who && k === 'blastedlands') && k !== 'blackfathom') { const [x, y] = key(c).split(',').map(Number); let wet = false; for (let dx = -6; dx <= 6; dx++) for (let dy = -6; dy <= 6; dy++) if (d.water.has(`${x + dx},${y + dy}`) || d.deep.has(`${x + dx},${y + dy}`)) wet = true; expect(wet, c.enemies[0]).toBe(true); }
    if (!hasQuests(k)) return; // (a dungeon is a rift: rifts.test.ts)
    const s = newGame(5, zoneSeed(seedFor(5, side), 'town')), qs = zoneQuests(s, k).filter(killQuest), areas = zoneAreas(seed(5));
    if (!questsFor(k, side)) return;
    expect(qs.length).toBeGreaterThanOrEqual(k === 'moonglade' ? 1 : 2); // (the Scarlet cathedral's: slay the Scarlets, or take their insignia)
    // (And standing there, not only on the map's list: Elwynn Forest's worgs were crowded out, their quests still given.)
    // (One against the other side: at the place it names, enough for it there but for a pack or so that comes back, and as hard as the board took it to be.)
    for (const q of qs.filter(q => q.assault)) {
      const at = assaultAt(k, side, q.assault!)!, there = z.camps.filter(c => c.held === at.place), of = there.map(c => GARRISON[c.enemies[0] as GarrisonType].people as string), n = (p: string) => of.filter(o => o === p).length;
      expect(there.length, `${q.id} ${at.place}`).toBeGreaterThanOrEqual(4); expect(of.some(p => n(p) > n(q.assault!)), `${q.id} ${at.place}`).toBe(false); expect(there.every(c => c.tier === at.tier)).toBe(true);
      const said = assaultIn(q, k, side); expect(said.held).toBe(at.place); expect(said.name + said.items).not.toContain('{');
    }
    for (const q of qs) expect(z.camps.filter(c => c.enemies.some(e => q.from.includes(e))).length, q.id).toBeGreaterThanOrEqual(3);
    for (const q of qs.filter(q => !q.assault)) expect(Math.max(...areas.map(a => a.filter(e => q.from.includes(e)).length)), q.id).toBeGreaterThanOrEqual(q.need / q.chance);
  });
  // Steve 2026-12-25: "Areas where there is the rival faction ... include the settlement / landmark and have the mobs be the relevant race(s)".
  if (m.rival || m.posts) test('the other side\'s town and posts stand there, held by their own people and no others, and can be walked into', () => {
    const held = z.camps.filter(c => c.held), other = side === 'horde' ? 'alliance' : 'horde';
    for (const c of held) { expect(c.area).toBeGreaterThanOrEqual(HOLD.area); expect(c.enemies.every(isGarrison)).toBe(true); }
    const who = (place: string) => new Set(held.filter(c => c.held === place).flatMap(c => c.enemies).map(t => GARRISON[t as GarrisonType].people as string));
    for (const p of m.posts ?? []) {
      expect(held.filter(c => c.held === p.at).length, p.at).toBeGreaterThanOrEqual(2);
      for (const t of who(p.at)) expect(p.who, p.at).toContain(t);
    }
    if (!m.rival) { expect(z.rival).toBeUndefined(); return; }
    const t = z.rival!, seen = reach(key(z.flight.land), c => d.open.has(c) || !!d.woods?.has(c));
    expect(t.name).toBe(m.rival.name); expect(t.folk).toEqual([]);
    expect(held.filter(c => c.held === t.name).length).toBeGreaterThanOrEqual(4);
    for (const p of who(t.name)) expect(peoplesOf(k, other).map(q => q[0] as string)).toContain(p);
    expect(seen.has(key(t.gates[0].at))).toBe(true);
    for (const c of held.filter(c => c.held === t.name)) { expect(inTown(t, c, -2)).toBe(true); expect(standable(z, c)).toBe(true); expect(route(z, z.start, [c]), `${Math.round(c.x)},${Math.round(c.z)}`).not.toBeNull(); }
    for (const c of z.camps) if (!c.held) expect(inTown(t, c, 4), c.enemies[0]).toBe(false);
  });
});

// Steve 2026-12-23: a settlement looks right for its zone.
test('every zone has a settlement style of its own', () => {
  for (const k of Object.keys(MAPS)) expect(SETTLES[k], k).toBeTruthy();
});

// Steve 2026-12-24: "Why are there blighted grizzlies in ashenvale?" WoW's sick beasts keep to the lands that made them sick.
test('the plague\'s beasts live only where WoW has them', () => {
  const HOME: [string, string[]][] = [['plaguebear', ['plague', 'epl', 'felwood']], ['plaguehound', ['haunted', 'tirisfal', 'silverpine', 'plague', 'epl', 'icecrown']], ['deadfurbolg', ['felwood']]];
  for (const [mob, homes] of HOME) expect(Object.keys(MAPS).filter(k => hasQuests(k as ZoneKind) && !homes.includes(k) && MAPS[k as keyof typeof MAPS]!.pockets.some(p => p[0] === mob)), mob).toEqual([]);
});
