// The zones' rare elites (rareList.ts, made from scripts/rares/rares.txt): WoW's own, each where its kind camps.
// @ts-expect-error (the game has no Node types; only this test looks for files)
import { existsSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import guide from '../../docs/rares.md?raw';
import mechanics from '../../docs/mechanics.md?raw';
import { fitCamps, hereKind, newGame as fresh, raresUp, step } from './sim';
import { idle } from './testkit';
import { RARE_MOVES, ZONE_RARES, rareMoves, rareNamed, rareType } from './rares';
import { ENEMIES, RARE, isBoss } from './tuning';
import type { State } from './types';
import { ZONES, zone, zoneSeed, type ZoneKind } from './world';

const all = Object.entries(ZONE_RARES).flatMap(([z, rs]) => rs.map(r => ({ z, r })));

describe('the rare elites', () => {
  it('each an ordinary kind with moves of its own, a name nobody else has, its coat painted and its place in the guide', () => {
    expect(new Set(all.map(({ r }) => r.name)).size).toBe(all.length);
    for (const { z, r } of all) {
      const t = rareType(r);
      expect((ZONES as readonly string[]).includes(z), z).toBe(true);
      expect(ENEMIES[t], r.name).toBeDefined(); expect(isBoss(t), r.name).toBe(false); expect(rareMoves(t)?.length, `${r.name}: ${t}`).toBeGreaterThan(0);
      expect(rareNamed(r.name)).toBe(r);
      expect(existsSync(new URL(`../../public/models/r-${r.name.toLowerCase().replace(/[^a-z]/g, '')}.webp`, import.meta.url)), r.name).toBe(true);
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

  it('a world saved with several keeps one', () => {
    const s = at(1); delete s.rares; for (const c of s.camps) delete c.rare;
    s.camps[0].rare = { slot: 0, name: names[0] }; s.camps[1].rare = { slot: 0, name: names[1] }; s.camps[2].rare = { slot: 0, name: names[2] };
    fitCamps(s); expect(upIn(s)).toEqual([names[0]]); expect(upIn(step(s, idle).state)).toEqual([names[0]]);
  });

  it('named as up only while alive: not once slain, nor while its camp is on its way back', () => {
    const s = [...Array(40).keys()].map(k => at(k, {}, 'mulgore')).find(s => upIn(s).length)!, c = s.camps.find(o => o.rare)!, { name, slot } = c.rare!, up = () => raresUp(s).map(r => r.name);
    expect(up()).toContain(name);
    const def = zone(s.worldSeed).camps.find(o => o.id === c.id)!; expect(raresUp(s).find(r => r.name === name)).toEqual({ name, x: def.x, z: def.z });
    c.status = 'cleared'; expect(up()).not.toContain(name);
    c.status = 'dormant'; c.down = { [slot]: 5 }; expect(up()).not.toContain(name);
    c.down = {}; expect(up()).toContain(name);
    delete c.rare; expect(up()).not.toContain(name);
  });
});
