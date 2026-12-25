// docs/mechanics.md must keep up with the game: every talent and enemy listed, with the real numbers.
import { describe, expect, it } from 'vitest';
import { CLASS_TALENTS, TREE_NAMES, XP } from './talents';
import { CLASSES, CLASS_NAMES, BRACKETS, CLOTH_BRACKETS, MAIL_BRACKETS, MAGE_SUFFIXES, STAT_NAMES, SUFFIXES } from './loot';
import { ABILITIES, DEFENCE, WEAPON_TYPES } from './tuning';
import { ENEMIES, ENEMY_NAMES, type EnemyType } from './tuning';

import guide from '../../docs/mechanics.md?raw';

const rows = (name: string) => guide.split('\n').filter((l: string) => l.startsWith(`| ${name} |`)).map(l => l.split('|').slice(1, -1).map((c: string) => c.trim()));
const row = (name: string) => rows(name)[0];

describe('docs/mechanics.md', () => {
  it('lists every talent with its effect per rank and maximum', () => {
    for (const c of CLASSES) {
      const from = guide.indexOf(`### The ${CLASS_NAMES[c]}'s talents`), rows = guide.slice(from, guide.indexOf('\n#', from + 4));
      expect(from, c).toBeGreaterThan(0);
      expect(new Set(CLASS_TALENTS[c].map(t => t.name)).size, c).toBe(CLASS_TALENTS[c].length);
      for (const t of CLASS_TALENTS[c]) expect(rows, `${c}: ${t.name}`).toContain(`| ${t.name} | ${t.tier + 1} | ${t.text} | ${t.max} | ${TREE_NAMES[c][t.col]} |`);
    }
  });

  it('lists every suffix with its stats, every class of gear, each weapon type\'s speed, each style\'s parry and each ability\'s level and rage', () => {
    for (const s of [...SUFFIXES, ...MAGE_SUFFIXES]) expect(row(s.name)?.[1], s.name).toBe(s.stats.map(k => STAT_NAMES[k]).join(', '));
    for (const br of [BRACKETS, CLOTH_BRACKETS, MAIL_BRACKETS]) br.forEach((b, i) => expect(row(b)?.[1], b).toBe(`${i * 10 + 1}–${i * 10 + 10}`));
    for (const [w, d] of Object.entries(WEAPON_TYPES)) expect(row(w[0].toUpperCase() + w.slice(1))?.[1], w).toBe(`×${d.speed}`);
    expect(row('Weapon and shield')?.[1]).toBe(`${DEFENCE.parry.shield * 100}%`);
    expect(row('Two-handed')?.[1]).toBe(`${DEFENCE.parry.two * 100}%`);
    expect(row('Dual wield')?.[1]).toBe(`${DEFENCE.parry.dual * 100}%`);
    for (const a of Object.values(ABILITIES)) expect(rows(a.name).map(r => r.slice(1, 3)), a.name).toContainEqual([ // (a Warlock's Death Coil and a Death Knight's)
      String(a.level), a.rage < 0 ? `+${-a.rage}` : String(a.rage)]);
  });

  it('lists every enemy with its health, hit, wind-up and XP', () => {
    for (const type of Object.keys(ENEMIES) as EnemyType[]) {
      const d = ENEMIES[type]; // (a few bosses share a name, as WoW's: Stratholme's Baron Rivendare and Naxxramas's)
      expect(rows(ENEMY_NAMES[type]).map(r => r.slice(1, 5)), ENEMY_NAMES[type]).toContainEqual([String(d.hp), String(d.damage), `${d.windup} s`, String(XP[type])]);
    }
  });
});

