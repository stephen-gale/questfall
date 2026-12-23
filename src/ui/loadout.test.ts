import { describe, expect, it } from 'vitest';
import { ABILITIES, CLASS_ABILITIES, type AbilityId } from '../engine/tuning';
import { CLASSES } from '../engine/loot';
import { SUGGESTED, SUGGESTED_CAT, loadoutOf, suggested, withSkill } from './loadout';
import { bigsOf, popsOf, slotSkillsOf } from './classes';

const upTo = (level: number) => (id: AbilityId) => ABILITIES[id].level <= level;
describe('the skill loadout', () => {
  it('every button skill is a builder, a slot skill or a pop-up, and only one of them', () => {
    for (const c of CLASSES) expect([...bigsOf(c), ...slotSkillsOf(c), ...popsOf(c)].sort()).toEqual([...CLASS_ABILITIES[c]].sort());
  });
  it('fills itself as skills are learnt, then leaves your choice alone', () => {
    expect(loadoutOf('warlock', undefined, 'main', upTo(4))).toEqual({ big: 'deathcoil', slots: ['shadowbolt', 'corruption'] });
    expect(loadoutOf('warlock', undefined, 'main', upTo(60)).slots.sort()).toEqual(['corruption', 'drainlife', 'immolate', 'shadowbolt']);
    const mine = { main: { big: 'chaosbolt' as const, slots: ['curseofagony', 'immolate', 'corruption', 'rainoffire'] as AbilityId[] } };
    expect(loadoutOf('warlock', mine, 'main', upTo(60))).toEqual(mine.main);
    expect(loadoutOf('warlock', mine, 'main', upTo(20))).toEqual({ big: 'deathcoil', slots: ['curseofagony', 'immolate', 'corruption', 'rainoffire'] }); // (a big one not known: the first)
  });
  it('swaps: a new skill takes the slot, one already on a button changes places, a builder goes big', () => {
    const l = { big: 'charge' as const, slots: ['heroic', 'cleave', 'rend', 'thunderclap'] as AbilityId[] };
    expect(withSkill(l, 'knight', 'whirlwind', 1).slots).toEqual(['heroic', 'whirlwind', 'rend', 'thunderclap']);
    expect(withSkill(l, 'knight', 'rend', 0).slots).toEqual(['rend', 'cleave', 'heroic', 'thunderclap']);
    expect(withSkill(l, 'knight', 'heroicleap', 0)).toEqual({ ...l, big: 'heroicleap' });
    expect(withSkill({ ...l, slots: ['heroic'] }, 'knight', 'rend', 3).slots).toEqual(['heroic', 'rend']);
  });
  it('the Druid keeps a set for each form; a suggested set for every class at every level', () => {
    const kept = { main: { slots: ['swipe', 'roar', 'claw', 'thrash'] as AbilityId[] }, cat: { slots: ['rip', 'rake', 'mangle', 'claw'] as AbilityId[] } };
    expect(loadoutOf('druid', kept, 'cat', upTo(60)).slots).toEqual(kept.cat.slots); expect(loadoutOf('druid', kept, 'main', upTo(60)).slots).toEqual(kept.main.slots);
    for (const c of CLASSES) for (const w of c === 'druid' ? [SUGGESTED.druid, SUGGESTED_CAT] : [SUGGESTED[c]]) { expect(bigsOf(c)).toContain(w.big); for (const id of w.slots) expect(slotSkillsOf(c), id).toContain(id); }
    for (const c of CLASSES) for (const l of [1, 6, 20, 60]) { const s = suggested(c, 'main', upTo(l)); expect(new Set(s.slots).size).toBe(Math.min(4, slotSkillsOf(c).filter(upTo(l)).length)); }
  });
});
