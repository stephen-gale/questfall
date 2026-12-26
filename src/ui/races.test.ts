import { describe, expect, it } from 'vitest';
import { OPEN_CLASSES } from '../engine/loot';
import { FACTIONS, RACES, RACES_FOR, factionOf, racesFor, RACE_BLURB, RACE_NAMES, raceOf, sexOf } from './races';
import { figureFor, figureOf } from './models';
import { heroOf } from './physique';

const DAIS = import.meta.glob('../../public/dais/*.webp', { query: '?url' });
const MODELS = import.meta.glob('../../public/models/*.glb', { query: '?url' });
describe('races', () => {
  it('reads a stored race, and anything else (or none) as Human', () => {
    expect(raceOf({ race: 'dwarf' })).toBe('dwarf');
    expect(raceOf({})).toBe('human');
    expect(raceOf({ race: 'kobold' })).toBe('human');
  });
  it('names and describes every race', () => {
    for (const r of RACES) { expect(RACE_NAMES[r]).toBeTruthy(); expect(RACE_BLURB[r]).toBeTruthy(); }
  });
  it('has a homeland filmed for the dais screen of every race, and its map (docs/dais.md)', () => {
    for (const r of RACES) for (const f of [r, `${r}-map`]) expect(DAIS, f).toHaveProperty([`../../public/dais/${f}.webp`]);
  });
  it('puts every race on one side', () => {
    expect([...FACTIONS.alliance.races, ...FACTIONS.horde.races].sort()).toEqual([...RACES].sort());
    expect(factionOf('deathless')).toBe('horde');
    expect(factionOf('gnome')).toBe('alliance');
  });
  it('gives every class a race to be, as vanilla WoW allows', () => {
    for (const c of OPEN_CLASSES) { expect(RACES_FOR[c].length).toBeGreaterThan(0); for (const r of RACES_FOR[c]) expect(RACES).toContain(r); }
    expect(RACES_FOR.archer).not.toContain('human');
    expect(RACES_FOR.mage).not.toContain('dwarf');
    expect(RACES_FOR.archer).toContain('orc');
    expect(RACES_FOR.mage).not.toContain('orc');
    expect(RACES_FOR.mage).toContain('troll');
    expect(RACES_FOR.archer).not.toContain('gnome');
    expect(RACES_FOR.druid).toContain('tauren');
    expect(RACES_FOR.rogue).not.toContain('tauren');
  });
  it("offers both sides' races now the Horde has its city (Steve 2026-12-24)", () => {
    for (const c of OPEN_CLASSES) expect(racesFor(c)).toEqual(RACES_FOR[c]);
  });
  it('has a man and a woman of every race and class (Steve 2026-12-26), each a model of their own', () => {
    for (const c of OPEN_CLASSES) for (const r of RACES_FOR[c]) {
      const he = figureOf(c, r, 'he'), she = figureOf(c, r, 'she');
      expect(he).not.toBe(she);
      expect([heroOf(he)?.woman, heroOf(she)?.woman], `${r} ${c}`).toEqual([false, true]);
      for (const k of [he, she]) expect(`../../public/models/${k}.glb` in MODELS, k).toBe(true);
    }
  });
  it('leaves a character from before the choice as they were', () => {
    for (const r of RACES) for (const [c, base] of [['knight', 'knight'], ['archer', 'rogue'], ['mage', 'mage']] as const) {
      expect(figureFor({ cls: c, race: r })).toBe(r === 'human' ? base : `${base}_${r}`);
      expect(figureFor({ cls: c, race: r, sex: 'neither' })).toBe(figureFor({ cls: c, race: r }));
    }
    expect([sexOf({ cls: 'knight' }), sexOf({ cls: 'mage' }), sexOf({ cls: 'mage', sex: 'he' })]).toEqual(['he', 'she', 'he']);
  });
});
