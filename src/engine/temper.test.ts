// Every mob comes for you, or leaves you be, as the creature it stands for does in WoW (Steve 2026-12-30: about eighty had attacked on sight that WoW leaves neutral,
// as whether they did went by their kind and not by the place).
import { expect, it } from 'vitest';
import TEMPERS from '../../scripts/temper/tempers.txt?raw';
import { LOCAL_NAMES } from '../ui/localNames';
import { ZONE_RARES } from './rareList';
import { seedFor } from './sides';
import { leavesBe, mild } from './temper';
import { byBoard } from './testkit';
import type { EnemyType } from './tuning';
import type { Enemy } from './types';
import { ZONE_VILLAINS } from './villainList';
import type { ZoneKind } from './world';

const blocks = Object.fromEntries(TEMPERS.split('\n@').slice(1).map(b => { const [head, ...l] = b.trim().split('\n'); return [head.split(' ')[0], new Set(l.filter(Boolean))]; }));
const of = (name: string) => Object.keys(blocks).filter(k => blocks[k].has(name));

it('every mob has its temper looked up in WoW, and keeps to it', () => {
  const wrong: string[] = [];
  for (const [k, kinds] of Object.entries(LOCAL_NAMES)) for (const [t, name] of Object.entries(kinds!)) {
    const want = of(name!), at = (side: 'alliance' | 'horde') => leavesBe(t as EnemyType, k as ZoneKind, side);
    if (want.length !== 1) { wrong.push(`${name} (${k}): not in tempers.txt: run scripts/temper/temper.py`); continue; }
    const now = at('alliance') ? at('horde') ? 'none' : 'H' : at('horde') ? 'A' : 'both';
    if (now !== want[0]) wrong.push(`${name} (${t}, ${k}): comes for ${now}, in WoW ${want[0]}: run scripts/temper/temper.py`);
  }
  for (const name of [...Object.values(ZONE_RARES).flat(), ...Object.values(ZONE_VILLAINS).flat()].map(r => r.name)) if (of(name).length !== 1) wrong.push(`${name}: not in tempers.txt`);
  expect(wrong).toEqual([]);
});

it('goes by the place, the side and the name', () => {
  expect([leavesBe('turtle', 'hinterlands'), leavesBe('boar', 'plains'), leavesBe('boar', 'blastedlands'), leavesBe('giant', 'forest'), leavesBe('wolf', 'plains')]).toEqual([true, true, false, false, false]);
  expect([leavesBe('orc', 'grizzly', 'horde'), leavesBe('orc', 'grizzly', 'alliance'), leavesBe('orc', 'grizzly')]).toEqual([true, false, false]);
  const s = byBoard(1, 'plains'), e = (o: Partial<Enemy>) => ({ type: 'boar', ...o }) as Enemy;
  expect([mild(s, e({})), mild(s, e({ rare: 'Princess' })), mild(s, e({ named: 'Bellygrub' })), mild(s, e({ as: 'Helper' })), mild(s, e({ type: 'wolf', rare: 'Skoll' }))]).toEqual([true, true, false, false, true]);
  expect(['alliance', 'horde'].map(side => mild({ ...s, townSeed: seedFor(s.townSeed, side as 'horde') }, e({ type: 'crusader', rare: 'Watch Commander Zalaphil' })))).toEqual([true, false]);
});
