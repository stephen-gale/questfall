import { describe, expect, it, vi } from 'vitest';
// @ts-expect-error (the game has no Node types; only this test reads files)
import { existsSync } from 'node:fs';
import { ARMOUR_SLOTS, CLASSES, SETS, type ItemKind, type SetTier } from '../engine/loot';
import { RACES_FOR } from './races';

// (what draws paints a few small canvases as it's read: a page whose every part takes anything asked of it)
const page: any = new Proxy(function () {}, { get: (_, k) => k === Symbol.toPrimitive ? () => 0 : k === Symbol.iterator ? undefined : page, apply: () => page, set: () => true });
vi.stubGlobal('document', page);
const { lookOf } = await import('./gearLook'), { tierFile } = await import('./tierSets');

describe('the class sets', () => {
  it("have a file on every race's body their class may be", () => {
    const missing = CLASSES.flatMap(cls => SETS.flatMap((_, tier) => {
      const files = new Set(ARMOUR_SLOTS.map(slot => tierFile(cls, slot, tier as SetTier)).filter(Boolean));
      return [...files].flatMap(f => [`${cls}${f}.webp`, ...RACES_FOR[cls].map(r => `${cls}${f}${r === 'human' ? '' : `_${r}`}.glb`)]);
    })).filter(f => !existsSync(`public/models/tiers/${f}`));
    expect(missing).toEqual([]);
  });
  it("give the Dread Knight a runeblade of his own with each, and its picture", () => {
    for (const [tier, sets] of SETS.entries()) for (const kind of ['one', 'two'] as ItemKind[]) {
      const { key } = lookOf({ id: 1, kind, name: sets.dreadknight.pieces[kind]!.name, weapon: 'sword', level: 60, rarity: 'epic', set: true } as never);
      expect(key, `Tier step ${tier}`).toMatch(tier < 2 ? /runed_soul/ : /ramskull_runeblade|ebon_greatsword/);
      expect(existsSync(`public/models/props/${key}.glb`) && existsSync(`public/item-icons/${key.replace('gw_', 'w_')}.webp`), key).toBe(true);
    }
  });
});
