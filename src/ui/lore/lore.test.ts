// The Lore Library says something of every place and boss in the game (the types see to that), and every name in it is filled in.
import { describe, expect, it } from 'vitest';
import { GUARDIAN_IDS } from '../../engine/guardians';
import { ROAD } from '../../engine/rifts';
import { ZONES } from '../../engine/world';
import { REGIONS } from '../achievements';
import { bossesIn, bossLore, fillNames, loreOpen, placeLore } from './index';

import { MOUNTS, type MountDef } from '../../engine/mounts';
import { RISEN_STORY, STORY } from '../../engine/story';
import { QUESTS } from '../../engine/talents';

/** Races and classes, but for "undead" and "hunter", which are ordinary words too. */
const NOUNS = /(?<![{\w])(warriors?|mages?|rogues?|priest(ess)?(es|s)?|paladins?|warlocks?|druids?|shamans?|[Dd]eath knights?|[Dd]emon hunters?|humans?|dwarf|dwarves|el(f|ves)|elven|orcs?|orcish|trolls?|gnomes?|tauren|draenei|draenai|forsaken|deathless)\b/;
describe('names of races and classes', () => {
  it('have capitals wherever they are read (Steve 2026-12-26)', () => {
    const said = [...ZONES.map(placeLore), ...GUARDIAN_IDS.map(bossLore), ...Object.values({ ...STORY, ...RISEN_STORY }).flat(), ...QUESTS.flatMap(q => [q.name, q.item, q.items]), ...Object.values(MOUNTS as Record<string, MountDef>).map(m => m.from?.who ?? '')];
    expect(said.filter(t => typeof t === 'string' && NOUNS.test(t))).toEqual([]);
  });
});

describe('the Lore Library', () => {
  it('fills in every name', () => {
    for (const text of [...ZONES.map(placeLore), ...GUARDIAN_IDS.map(bossLore)]) expect(text).not.toMatch(/[{}]|\b[Tt]he [Tt]he\b|undefined/);
  });
  it('lists every place once, and every boss at his own', () => {
    expect(REGIONS.flatMap(r => r.zones).sort()).toEqual([...ZONES].sort());
    expect(ZONES.flatMap(k => bossesIn(k)).sort()).toEqual([...GUARDIAN_IDS].sort());
  });
  it('opens a place as you unlock it: a zone once visited, a dungeon once open at the Meeting Stone', () => {
    const [first, second] = ROAD;
    expect(loreOpen(60, {}, 'plains', 'horde')).toBe(false);
    expect(loreOpen(1, { places: { plains: [0] } }, 'plains', 'horde')).toBe(true);
    expect(loreOpen(first.level - 1, {}, first.zone, 'horde')).toBe(false);
    expect(loreOpen(first.level, {}, first.zone, 'horde')).toBe(true); // (not beaten)
    expect(loreOpen(60, {}, second.zone, 'horde')).toBe(false);
    expect(loreOpen(60, { rifts: [first.id] }, second.zone, 'horde')).toBe(true);
  });
  it('writes a "The" small unless it starts a sentence', () => {
    expect(fillNames('{barrens} are dry. {barrens} end at {barrens}.')).toBe('The Barrens are dry. The Barrens end at the Barrens.');
  });
});
