// No mob is of our own making (Steve, 2026-12-28, of the Skeletal Archer: "made up wasn't it? If so remove"). It had stood in nine zones since before
// WoW's names were the rule, and every review went from WoW's list to ours, so nothing asked whether WoW had it at all.
// scripts/wow-maps/names.txt holds every mob's name found in WoW's own creature tables; `?` those that aren't there.
import { expect, it } from 'vitest';
import { GUARDIANS } from '../engine/guardians';
import { ENEMY_NAMES } from '../engine/tuning';
import NAMES from '../../scripts/wow-maps/names.txt?raw';
import { COAT_NAMES, LOCAL_NAMES } from './localNames';

it('every mob is one of WoW\'s, by its name in WoW\'s own tables', () => {
  const known = new Set(NAMES.split(/\r?\n/).filter(l => l && l[0] !== '#').map(l => l.replace(/^\? /, '')));
  const ours = [...Object.entries(ENEMY_NAMES).filter(([t]) => !(t in GUARDIANS)).map(([, n]) => n), ...Object.values(COAT_NAMES as Record<string, string>), ...Object.values(LOCAL_NAMES).flatMap(k => Object.values(k!))];
  expect([...new Set(ours)].filter(n => !known.has(n)), 'look the name up in WoW\'s creature tables, then add it to names.txt; if it isn\'t there, WoW has no such mob').toEqual([]);
});
