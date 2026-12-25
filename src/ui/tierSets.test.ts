import { describe, expect, it, vi } from 'vitest';
// @ts-expect-error (the game has no Node types; only this test reads files)
import { existsSync } from 'node:fs';
import { ARMOUR_SLOTS, CLASSES, SETS, baseName, tiersOf, type Item, type ItemKind } from '../engine/loot';
import { RACES_FOR } from './races';

// (what draws paints a few small canvases as it's read: a page whose every part takes anything asked of it)
const page: any = new Proxy(function () {}, { get: (_, k) => k === Symbol.toPrimitive ? () => 0 : k === Symbol.iterator ? undefined : page, apply: () => page, set: () => true });
vi.stubGlobal('document', page);
const { lookOf } = await import('./gearLook'), { tierFile } = await import('./tierSets');

describe('the class sets', () => {
  it("have a file on every race's body their class may be", () => {
    const missing = CLASSES.flatMap(cls => [undefined, ...tiersOf(cls)].flatMap(tier => {
      const files = new Set(ARMOUR_SLOTS.map(slot => tierFile(cls, slot, tier)).filter(Boolean));
      return [...files].flatMap(f => [`${cls}${f}.webp`, ...RACES_FOR[cls].map(r => `${cls}${f}${r === 'human' ? '' : `_${r}`}.glb`)]);
    })).filter(f => !existsSync(`public/models/tiers/${f}`));
    expect(missing).toEqual([]);
  });
  it("give the Death Knight a runeblade of his own, the ordinary ones of his last class too, each with its picture", () => {
    const look = (name: string, kind: ItemKind, level: number, rarity: string) => lookOf({ id: 1, kind, name, weapon: 'sword', level, rarity, suffixes: [], stats: {} } as Item).key;
    const keys = (['one', 'two'] as const).flatMap(kind => [...tiersOf('dreadknight').map(t => look(SETS[t].dreadknight.pieces[kind]!.name, kind, 60, 'epic')), look(baseName(kind, 55, 'sword', undefined, 'dreadknight'), kind, 55, 'green')]);
    expect([...new Set(keys)]).toEqual(['gw_ramskull_runeblade', 'gw_runed_soulsaber', 'gw_ebon_greatsword', 'gw_runed_soulblade']);
    for (const key of keys) expect(existsSync(`public/models/props/${key}.glb`) && existsSync(`public/item-icons/${key.replace('gw_', 'w_')}.webp`), key).toBe(true);
  });
});
