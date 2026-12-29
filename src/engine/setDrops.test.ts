// Who leaves which set piece (Steve 2026-12-29: "Do they drop from the right sub bosses?").
import { describe, expect, it } from 'vitest';
import { bossesAt } from '../ui/dungeonLeft';
import { GUARDIANS, guardianIn, type GuardianId } from './guardians';
import { CLASSES, SETS, tiersOf, type ItemKind } from './loot';
import { ORDER, ROAD } from './rifts';
import { LEAVERS, leaversOf, piecesAt, piecesFrom, placeOf } from './setDrops';
import guide from '../../docs/set-drops.md?raw';
import { ENEMY_NAMES } from './tuning';

const from = (id: string, who: string, cls: (typeof CLASSES)[number]) => piecesFrom(ROAD.find(s => s.id === id)!, who, cls).map(d => d.kind);

describe('who leaves the set pieces', () => {
  it('everyone named is in a place that leaves the set, and in the guide', () => {
    for (const w of LEAVERS) {
      const at = placeOf(w); expect(ORDER.flat(), w).toContain(at);
      if (!w.includes(':')) { expect(bossesAt(at as never), w).toContain(w); expect(guide, w).toContain(ENEMY_NAMES[w as GuardianId]); expect(GUARDIANS[w as GuardianId]).toBeTruthy(); }
    }
    for (const cls of CLASSES) for (let at = 0; at < ORDER.length; at++) {
      const whos = new Set(ROAD.filter(s => s.set === at).flatMap(s => piecesAt(s, bossesAt(s.zone), cls).map(d => d.who)));
      for (const w of LEAVERS) if (piecesFrom({ set: at as never }, w, cls).length) expect(whos.has(w), `${cls} ${at} ${w}`).toBe(true); // (his place is a step of that set)
    }
  });
  it('every piece of every class\'s sets is left by somebody', () => {
    for (const cls of CLASSES) for (const t of tiersOf(cls)) for (const k of Object.keys(SETS[t][cls].pieces) as ItemKind[]) expect(leaversOf(t, k, cls).length, `${cls} ${t} ${k}`).toBeGreaterThan(0);
  });
  it('as in WoW', () => {
    expect(from('upperblackrock', 'rend', 'knight')).toEqual(['shoulders']); expect(from('upperblackrock+', 'thebeast', 'paladin')).toEqual(['shoulders']); expect(from('upperblackrock', 'rend', 'mage')).toEqual([]);
    expect(from('crypt', 'gandling', 'druid')).toEqual(['head']); expect(from('blackrockdepths', guardianIn('blackrockdepths')!, 'knight')).toEqual([]);
    expect(from('moltencore', 'gharr', 'mage')).toEqual(['head']); expect(piecesFrom(ROAD.find(s => s.id === 'moltencore')!, 'ragnarros', 'mage')).toMatchObject([{ set: 3, kind: 'legs' }]);
    expect(from('naxxramas', 'thadius', 'rogue')).toEqual(['head']); expect(from('naxxramas+', 'thadius', 'rogue')).toEqual(['legs']); expect(from('naxxramas', 'kelthuzadd', 'rogue')).toEqual([]);
    expect(from('blacktemple', 'illidan', 'priest')).toEqual(['chest']); expect(piecesFrom({ set: 8 }, 'malande', 'priest')).toMatchObject([{ kind: 'legs', share: 0.25 }]);
  });
});
