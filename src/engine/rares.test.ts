// The zones' rare elites (rareList.ts, made from scripts/rares/rares.txt): WoW's own, each where its kind camps.
// @ts-expect-error (the game has no Node types; only this test looks for files)
import { existsSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import guide from '../../docs/rares.md?raw';
import mechanics from '../../docs/mechanics.md?raw';
import { newGame as fresh, raresUp, step } from './sim';
import { idle } from './testkit';
import { RARE_MOVES, ZONE_RARES, rareMoves, rareNamed, rareType } from './rares';
import { ENEMIES, RARE, isBoss } from './tuning';
import { ZONES, zone, zoneSeed } from './world';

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

  it('as many about as RARE says, one to a camp, none twice', () => {
    let about = 0; const seen = new Set<string>();
    for (let seed = 1; seed <= 12; seed++) {
      const at = fresh(seed, zoneSeed(seed, 'mulgore'), { level: 30, xp: 0 }), s = step(at, idle).state, names = s.camps.flatMap(c => (c.rare ? [c.rare.name] : []));
      expect(names.length).toBeLessThanOrEqual(RARE.most); expect(new Set(names).size).toBe(names.length);
      for (const n of names) { expect(ZONE_RARES.mulgore.map(r => r.name)).toContain(n); seen.add(n); }
      about += names.length;
    }
    expect(about).toBeGreaterThan(12); expect(seen.size).toBeGreaterThan(3);
  });

  it('named as up only while alive: not once slain, nor while its camp is on its way back', () => {
    const s = step(fresh(1, zoneSeed(1, 'mulgore'), { level: 30, xp: 0 }), idle).state, c = s.camps.find(o => o.rare)!, { name, slot } = c.rare!, up = () => raresUp(s).map(r => r.name);
    expect(up()).toContain(name);
    const at = zone(s.worldSeed).camps.find(o => o.id === c.id)!; expect(raresUp(s).find(r => r.name === name)).toEqual({ name, x: at.x, z: at.z });
    c.status = 'cleared'; expect(up()).not.toContain(name);
    c.status = 'dormant'; c.down = { [slot]: 5 }; expect(up()).not.toContain(name);
    c.down = {}; expect(up()).toContain(name);
    delete c.rare; expect(up()).not.toContain(name);
  });
});
