// @ts-expect-error (the game has no Node types; only this test reads files)
import { existsSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { BOSS_ARMS } from '../engine/bossLoot';
import { ARMOUR_SLOTS, type ItemKind } from '../engine/loot';
import { HELMS } from './armourSkins';
import { ACHERUS, BLUE_ARMS, BLUE_SHIELDS, BLUE_SUITS, GREEN_ARMS, GREEN_SHIELDS, GREEN_SUITS, MORE_BLUE, MORE_GREEN, pieceName } from '../engine/gearNames';

const RACES = ['', '_bloodelf', '_deathless', '_draenei', '_dwarf', '_gnome', '_nightelf', '_orc', '_tauren', '_troll'];
const arms = (racks: typeof GREEN_ARMS) => Object.values(racks).flatMap(r => Object.values(r).flat());

describe('green and blue gear', () => {
  it('has a model and a picture for every weapon and shield, and no blue is a boss\'s own but the bows and crossbows', () => {
    const all = [...arms(GREEN_ARMS), ...arms(BLUE_ARMS), ...GREEN_SHIELDS.flat(), ...BLUE_SHIELDS.flat()], missing = all.filter(([k]) => !existsSync(`public/models/props/gw_${k}.glb`) || !existsSync(`public/item-icons/w_${k}.webp`));
    expect(missing).toEqual([]);
    const own = new Set(BOSS_ARMS.map(a => a.look)), hand = [...Object.values(BLUE_ARMS.one), ...Object.values(BLUE_ARMS.two), BLUE_ARMS.ranged.staff!, BLUE_ARMS.ranged.wand!].flat();
    expect([...arms(GREEN_ARMS), ...GREEN_SHIELDS.flat(), ...BLUE_SHIELDS.flat(), ...hand].filter(([k]) => own.has(k))).toEqual([]);
  });
  it('has a suit of each kind for every ten levels, and a second, eight pieces each, on every race', () => {
    for (const suits of [GREEN_SUITS, BLUE_SUITS, MORE_GREEN, MORE_BLUE]) for (const [m, of] of Object.entries(suits)) {
      expect(of).toHaveLength(6);
      for (const s of of) {
        expect(s.pieces, s.name).toHaveLength(8);
        const kind = m === 'mail' ? 'cloth' : m;
        for (const r of RACES) expect(existsSync(`public/models/wear/${kind}${s.set}${r}.glb`), `${kind}${s.set}${r}`).toBe(true);
        expect(existsSync(`public/item-icons/a_${m}${s.set}.webp`), `${s.name} (${m})`).toBe(true);
      }
    }
    // (the second suits': each piece WoW has is on its sheet, and only those)
    for (const suits of [MORE_GREEN, MORE_BLUE]) for (const [m, of] of Object.entries(suits)) for (const s of of) {
      const sheet = `${m === 'mail' ? 'cloth' : m}${s.set}`, glb = readFileSync(`public/models/wear/${sheet}.glb`, 'latin1') as string;
      expect(ARMOUR_SLOTS.filter(k => glb.includes(`"${sheet}_${k}"`)), sheet).toEqual(ARMOUR_SLOTS.filter(k => pieceName(s, k as ItemKind)));
      expect(HELMS[sheet] !== undefined, `what ${sheet}'s helm covers, in HELMS`).toBe(!!pieceName(s, 'head'));
    }
    expect(ACHERUS.pieces).toHaveLength(8);
  });
});
