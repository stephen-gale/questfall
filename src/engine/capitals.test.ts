// The capitals besides Stormwind and Orgrimmar (docs/capitals.md): each works like home, and flying between them changes nothing else.
import { describe, expect, it } from 'vitest';
import { capitalModel, CODE, hallAt, outOfCapital, poolOf, TRAINERS, wardOf } from './capitals';
import { CLASSES } from './loot';
import { townWay } from './nav';
import { capitals, newGame, step, trainerOf } from './sim';
import { CITIES, CITY_LABEL, cityless, cityOf, seedFor, sideOf, withCity, type Capital, type City } from './sides';
import { doorOf, offWalls, trainerPiece, twin } from './town';
import { USE } from './tuning';
import type { Faction } from './sides';
import { idle } from './testkit';
import { collide, runSeed, zone, ZONES, zoneKind, zoneSeed } from './world';

const SIDES: Faction[] = ['alliance', 'horde'], ALL = SIDES.flatMap(side => CITIES[side].filter((c): c is Capital => c in CODE).map(c => [side, c] as const));
const home = (side: Faction, c: City) => withCity(seedFor(1234, side), c);
/** Whether he can stand there: nothing pushes him off it. */
const clear = (seed: number, x: number, z: number) => { const v = { x, z }; collide(seed, v, 0.45); return Math.hypot(v.x - x, v.z - z) < 0.1; };
/** Everywhere he can walk to from where he sets out (half-metre steps). */
function walked(seed: number) {
  const o = zone(seed).start, seen = new Set(['0,0']), todo: [number, number][] = [[0, 0]];
  for (const [x, y] of todo) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
    const n: [number, number] = [x + dx, y + dy], k = `${n[0]},${n[1]}`;
    if (seen.has(k) || Math.hypot(...n) > 280 || !clear(seed, o.x + n[0] / 2, o.z + n[1] / 2)) continue;
    seen.add(k); todo.push(n);
  }
  return (p: { x: number; z: number }, near: number) => todo.some(([x, y]) => Math.hypot(o.x + x / 2 - p.x, o.z + y / 2 - p.z) <= near);
}
const models = import.meta.glob('../../public/models/props/lm_*.glb');

describe('a seed\'s capital', () => {
  it('goes there and back, and leaves its side and every other zone as they were', () => {
    for (const side of SIDES) for (const c of CITIES[side]) {
      const s = home(side, c); expect(cityOf(s)).toBe(c); expect(sideOf(s)).toBe(side); expect(cityless(s)).toBe(seedFor(1234, side)); expect(runSeed(zoneSeed(s, 'town'))).toBe(s);
      for (const k of ZONES) { const z = zoneSeed(s, k); expect(zoneKind(z)).toBe(k); expect(sideOf(z)).toBe(side); }
    }
    expect(zone(zoneSeed(home('horde', 'silvermoon'), 'durotar')).camps).toEqual(zone(zoneSeed(seedFor(1234, 'horde'), 'durotar')).camps);
  });
  it('is its side\'s first if it isn\'t its side\'s', () => { expect(cityOf(withCity(seedFor(1, 'horde'), 'ironforge'))).toBe('orgrimar'); });
});

describe('the cities\' lamps', () => {
  const at = SIDES.flatMap(side => CITIES[side].map(c => [side, c] as const));
  it.each(at)('are never odd ones (%s, %s): across a street, either side of a door or of the city\'s middle', (side, c) => {
    const t = zone(zoneSeed(home(side, c), 'town')).town!, lamps = t.pieces.filter(p => /_(lamp|brazier|lantern)$/.test(p.kind)), is = (q: { x: number; z: number }) => lamps.some(p => Math.hypot(p.x - q.x, p.z - q.z) < 0.2);
    for (const p of lamps) {
      const across = t.streets.some(([a, b]) => { const q = twin(p, a, b); return q && Math.hypot(q.x - p.x, q.z - p.z) > 4 && is(q); }), door = lamps.some(q => { const d = Math.hypot(q.x - p.x, q.z - p.z); return d > 4 && d < 7.2; });
      expect(across || door || is({ x: 2 * t.x - p.x, z: p.z }), `${p.kind} ${(p.x - t.x).toFixed(1)}, ${(p.z - t.z).toFixed(1)}`).toBe(true);
    }
  });
});

describe('the trainers\' halls', () => {
  // (halls.json is what stands in Stormwind and Orgrimmar, and so everywhere.)
  it.each(SIDES)("are the %s's first city's own buildings, the same size and just as solid, wherever its halls stand (Steve 2026-12-27)", side => {
    const { pieces } = zone(zoneSeed(home(side, CITIES[side][0]), 'town')).town!, r2 = (v: number) => Math.round(v * 100) / 100 + 0;
    for (const [k, h] of Object.entries(TRAINERS[side])) {
      const i = pieces.findIndex(p => p.kind === h.kind || hallAt(p.kind)?.hall === h), p = pieces[i], c = Math.cos(p?.rot), s = Math.sin(p?.rot), solid: number[][] = []; expect(p, k).toBeTruthy();
      const add = (q: { x: number; z: number; r: number }) => { const x = q.x - p.x, z = q.z - p.z; solid.push([r2(x * c - z * s), r2(x * s + z * c), r2(q.r)]); };
      if (p.r) add(p); for (let n = i + 1; pieces[n]?.kind === '_wall'; n++) add(pieces[n]);
      const d = doorOf(p, 0); expect([p.scale, p.sy, Math.hypot(d.x - p.x, d.z - p.z)].map(v => v && r2(v)), k).toEqual([h.scale, h.sy, h.door].map(v => v && r2(v))); expect(solid, k).toEqual(h.solid);
    }
  });
});

describe('the flight master', () => {
  it('flies a side round all its capitals, and never to the other side\'s', () => {
    for (const side of SIDES) {
      let s = newGame(1, zoneSeed(home(side, CITIES[side][0]), 'town'), { level: 20, xp: 0 });
      const ask = (city: City) => { s.player.pos = { ...zone(s.worldSeed).flight.at }; s = step(s, { ...idle, fly: 'town', city }).state; };
      for (const c of CITIES[side === 'horde' ? 'alliance' : 'horde']) if (!CITIES[side].includes(c)) { ask(c); expect(s.player.flight, c).toBeFalsy(); }
      for (const to of [...CITIES[side].slice(1), CITIES[side][0]]) {
        expect(capitals(s)).not.toContain(cityOf(s.townSeed)); expect(capitals(s)).toContain(to);
        ask(to); expect(s.player.flight, to).toBeTruthy();
        for (let n = 0; n < 6000 && s.player.flight; n++) s = step(s, idle).state;
        expect(cityOf(s.townSeed)).toBe(to); expect(zone(s.worldSeed).name).toBe(CITY_LABEL[to]);
        const land = zone(s.worldSeed).flight.land; expect(Math.hypot(s.player.pos.x - land.x, s.player.pos.z - land.z)).toBeLessThan(1);
      }
    }
  });
});

describe('Stormwind (Steve 2026-12-28: "Ensure stormwind looks like stormwind")', () => {
  const t = zone(zoneSeed(home('alliance', 'kingsreach'), 'town')).town!, there = walked(zoneSeed(home('alliance', 'kingsreach'), 'town'));
  it('has every district WoW has, each to be walked to, and what each is known by in its own', () => {
    const IN: Record<string, string[]> = { valley: ['lm_sw_turalyon', 'lm_sw_khadgar', 'lm_sw_alleria', 'lm_sw_kurdran', 'lm_sw_danath'], trade: ['lm_sw_bank', 't_home_rose_sw', 't_market_sw', 't_blacksmith_sw', 't_meeting_stone'], cathedral: ['lm_sw_cathedral', 'lm_sw_cityhall', 't_church_asw'],
      dwarven: ['lm_sw_forge', 'lm_sw_tram', 't_archery_asw'], keep: ['lm_sw_keep', 't_library_asw'], oldtown: ['lm_sw_si7', 'lm_sw_champions', 't_barracks_asw', 't_tavern_asw'], mage: ['t_sanctum_asw', 't_hall_asw', 't_home_recluse_sw'], park: ['lm_sw_lionsrest', 't_grove_asw'], harbour: ['lm_sw_lion', 'lm_sw_ship'] };
    for (const [ward, kinds] of Object.entries(IN)) for (const k of kinds) { const p = t.pieces.find(q => q.kind === k)!; expect(p, k).toBeTruthy(); expect(wardOf('kingsreach', p.x - t.x, p.z - t.z), k).toBe(ward); if (!/ship|khadgar|alleria|kurdran|danath/.test(k)) expect(there(p, 12), k).toBe(true); }
    expect(t.pieces.some(p => p.kind === 'lm_sw_stockade')).toBe(true); expect(t.folk.filter(f => f.job === 'guard').length).toBeGreaterThanOrEqual(10); // (its guards, at the great doors and walking the streets: Steve 2026-12-27)
  });
  it('has the sea only along its harbour side, a lake under the Valley of Heroes and canals between; land and walls elsewhere (Steve 2026-12-28)', () => {
    const wet = (x: number, z: number) => poolOf('kingsreach', x, z);
    for (const z of [-60, -40, -20, 0]) expect(wet(-80, z), `the sea at ${z}`).toBe(true);
    for (const z of [45, 60, 75]) for (const x of [-10, 20]) expect(wet(x, z), `the lake at ${x}, ${z}`).toBe(true);
    for (const [x, z] of [[-60, 40], [-40, 42], [45, 40], [60, 40], [80, 10], [80, -30], [-30, -60], [20, -58], [60, -52]]) expect(wet(x, z), `land at ${x}, ${z}`).toBe(false);
  });
});

describe.each(ALL)("%s's %s", (side, c) => {
  const seed = zoneSeed(home(side, c), 'town'), t = zone(seed).town!, there = walked(seed);
  it("has every class's hall, the stone, the market, the smithy, the inn and the flight master, each to be walked to", () => {
    expect(t.name).toBe(CITY_LABEL[c]);
    for (const cls of CLASSES) {
      const s = newGame(1, zoneSeed(home(side, c), 'town'), { level: 10, xp: 0, cls }), hall = trainerOf(s);
      expect(hall?.kind.startsWith(trainerPiece(cls, c)), cls).toBe(true); expect(there(doorOf(hall!), 2.2), cls).toBe(true);
      expect(TRAINERS[c === 'thunderbluff' ? 'horde' : 'alliance'], cls).toHaveProperty(/^t_([a-z]+)_/.exec(hall!.kind)![1], hallAt(hall!.kind)!.hall);
    }
    for (const k of ['t_meeting_stone', 't_market_', 't_blacksmith_', 't_tavern_', 't_library_']) { const p = t.pieces.find(q => q.kind.startsWith(k))!; expect(p, k).toBeTruthy(); expect(there(k === 't_meeting_stone' ? p : doorOf(p), 3.6), k).toBe(true); }
    expect(there(t.flight.at, 2.5)).toBe(true); expect(there(t.flight.land!, 1)).toBe(true);
  });
  it('has a way for the arrow to lead you from where you land to each trainer, shop and stone', () => {
    const z = zone(seed), to = [...CLASSES.map(cls => trainerPiece(cls, c)), 't_market_', 't_blacksmith_', 't_tavern_', 't_library_', 't_meeting_stone'];
    expect([...new Set(to)].filter(k => !townWay(z, seed, t.flight.land!, [doorOf(t.pieces.find(p => p.kind.startsWith(k))!)], 12))).toEqual([]);
  });
  it('lands you on open ground, nothing within 2.8 m but the flight master and his beast (Steve 2026-12-26)', () => {
    const f = t.flight, l = f.land; expect(Math.hypot(l.x - f.at.x, l.z - f.at.z)).toBeLessThan(6.1);
    expect(t.pieces.filter(p => p.r > 0 && Math.hypot(p.x - f.roost!.at.x, p.z - f.roost!.at.z) > 1.5 && Math.hypot(p.x - l.x, p.z - l.z) < p.r + 2.8).map(p => p.kind)).toEqual([]);
  });
  it('keeps its people on open ground, and has a model for everything in it', () => {
    for (const f of t.folk) for (const p of [f.at, ...(f.walk ?? [])]) { expect(outOfCapital(c, p.x - t.x, p.z - t.z), `${f.kind} ${p.x},${p.z}`).toBeLessThan(0); expect(there(p, 1.2), `${f.kind} ${p.x},${p.z}`).toBe(true); }
    // (Nobody walks through a wall.)
    for (const { walk = [] } of t.folk) walk.slice(1).forEach((b, i) => { const a = walk[i], n = Math.ceil(Math.hypot(b.x - a.x, b.z - a.z) * 2); for (let k = 0; k <= n; k++) { const x = a.x + (b.x - a.x) * k / n, z = a.z + (b.z - a.z) * k / n; expect(clear(seed, x, z), `walks ${x},${z}`).toBe(true); } });
   
    for (const q of t.pieces) { const m = capitalModel(q.kind); if (m.startsWith(`lm_${CODE[c]}_`)) expect(`../../public/models/props/${m}.glb` in models, m).toBe(true); }
  });
});

// (Every zone of both sides laid out: a part at a time, so no one test runs past its limit on the deploy's slower machine.)
describe('the big button reaches every building it uses from its door, however wide it is (Steve 2026-12-27)', () => {
  const PARTS = [0, 1, 2, 3], far = (seed: number, name: string, kinds: string[]) => {
    const t = zone(seed).town; if (!t) return [];
    return [...new Set(kinds)].flatMap(k => { const q = t.pieces.find(p => p.kind.startsWith(k)), off = q ? offWalls(t.pieces, q, doorOf(q, 1)) : 0; return off > USE.reach ? [`${name} ${q!.kind} ${off.toFixed(1)}`] : []; });
  };
  it.each(SIDES)("in the %s's cities", side => {
    expect(CITIES[side].flatMap(c => { const seed = zoneSeed(home(side, c), 'town'); return far(seed, c, ['t_market_', 't_blacksmith_', 't_tavern_', 't_library_', ...CLASSES.map(cls => trainerOf(newGame(1, seed, { level: 10, xp: 0, cls }))!.kind)]); })).toEqual([]);
  });
  it.each(SIDES.flatMap(side => PARTS.map(part => [side, part] as const)))("in the %s's settlements, part %i", (side, part) => {
    expect(ZONES.filter((_, i) => i % PARTS.length === part).flatMap(k => far(zoneSeed(home(side, CITIES[side][0]), k), `${side} ${k}`, ['t_market_']))).toEqual([]);
  }, 15000); // (each lays out a dozen settlements)
});
