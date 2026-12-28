// Companions (companions.ts): where each is found, once only, and that everyone can be.
import { describe, expect, it } from 'vitest';
import { COMPANIONS, COMPANION_WAS, COMPANION, COMPANION_IDS, companionDrop, type CompanionId } from './companions';
import { ZONES, zone, zoneSeed } from './world';
import { FOES } from '../ui/achievements';
import { step } from './sim';
import { idle, arena } from './testkit';

describe('companions', () => {
  it('each comes from foes there are, in a zone that has them', () => {
    const laid = new Map<string, Set<string>>(), types = (z: (typeof ZONES)[number]) => { let t = laid.get(z); if (!t) laid.set(z, t = new Set(zone(zoneSeed(1, z)).camps.flatMap(c => c.enemies))); return t; }; // (laid out only as far as it takes to find each)
    for (const id of COMPANION_IDS) {
      const f = COMPANIONS[id];
      for (const t of f.types) expect(FOES, `${id}: ${t}`).toContain(t);
      expect(ZONES.some(z => (!f.zones || f.zones.includes(z)) && f.types.some(t => types(z).has(t))), id).toBe(true);
    }
  }, 120000); // (lays out many zones)
  it('the first line-up\'s names all lead somewhere', () => { for (const id of Object.values(COMPANION_WAS)) expect(COMPANION_IDS).toContain(id); });
  it('drops about as often as it says, a whelpling by its zone, and never one you have', () => {
    const count = (have: string[]) => { const n: Partial<Record<CompanionId, number>> = {}; for (let s = 0; s < 200000; s++) { const id = companionDrop('whelp', 'wetlands', have, s * 7919); if (id) n[id] = (n[id] ?? 0) + 1; } return n; };
    const n = count([]);
    expect(Object.keys(n)).toEqual(['crimsonwhelp']);
    expect(n.crimsonwhelp! / 200000).toBeCloseTo(COMPANION.chance, 3);
    expect(count(['crimsonwhelp'])).toEqual({});
    for (let s = 0, got = false; !got; s++) { const id = companionDrop('whelp', 'snow', [], s * 7919); if (id) { expect(id).toBe('azurewhelp'); got = true; } }
  });
  it('a kill that leaves one gives it to you once', () => {
    let found = 0;
    for (let n = 0; n < 4000 && !found; n++) {
      const s = arena(['blackwhelp', 1, 0]); s.seed = n * 104729; s.pets = COMPANION_IDS.filter(id => id !== 'darkwhelp'); s.enemies[0].hp = 1;
      s.enemies[0].bleed = 1; s.enemies[0].bleedT = 0.001; s.enemies[0].bleedDmg = 50;
      const r = step(s, idle); if (r.events.some(e => e.type === 'companion')) { found++; expect(r.state.pets).toContain('darkwhelp'); expect(new Set(r.state.pets).size).toBe(r.state.pets!.length); }
    }
    expect(found).toBe(1);
  });
});
