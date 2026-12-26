// The talent trees (Steve 2026-12-25: "Improve the talent trees. Copy wows if you need to"): three for each class, each
// one whole, every talent in words, and what the new kinds of talent do in a fight.
import { describe, expect, it } from 'vitest';
import { finishable, newGame, setStyle, step } from './sim';
import { CLASS_TALENTS, TREE_NAMES, addFx, canLearn, mainTree, mods, spentIn, talentFx, talentLock } from './talents';
import { CLASSES, kitOf, ratingFor, type ClassId, type Item } from './loot';
import { ABILITIES, ENRAGE, FLURRY, TICK, TWIN, type AbilityId } from './tuning';
import { arena } from './testkit';
import type { GameEvent, State } from './types';

const ROWS = 7, idle = { move: { x: 0, z: 0 }, strike: false, ability: null as AbilityId | null };
/** One level 60 with these talents, and an enemy in reach that lasts and (held still, unless `loose`) doesn't answer. */
function fight(cls: ClassId, talents: Record<string, number>, loose = false, fx = {}): State {
  const s = arena(['goblin', 0, -1.6]), w = (weapon: Item['weapon']): Item => ({ id: 9, kind: 'one', name: 'w', level: 60, weapon, damage: ratingFor(60), suffixes: [], stats: {} });
  Object.assign(s, { cls, level: 60, talents, ranks: newGame(1, 7, { level: 60, xp: 0, cls }).ranks }); s.kit = kitOf({ main: w('sword') }, cls, 60); setStyle(s, 'shield');
  s.fx = addFx(talentFx(talents, cls), { expertise: 1, crit: -1, dodge: -1, parry: -1, block: -1, ...fx });
  s.player.hp = s.player.maxHp = mods(s).maxHp; s.player.rage = 50;
  Object.assign(s.enemies[0], { hp: 1e6, maxHp: 1e6, level: 60, ...(loose ? {} : { state: 'stunned', t: 999, cd: 999 }) });
  return s;
}
function run(s: State, seconds: number, press: (k: number) => AbilityId | null = () => null, strike = true) {
  const events: GameEvent[] = [];
  for (let k = 0; k < Math.ceil(seconds / TICK); k++) { const r = step(s, { ...idle, strike: strike && k === 0, ability: press(k) }); s = r.state; events.push(...r.events); }
  return { s, events };
}
const hits = (ev: GameEvent[]) => ev.filter(e => e.type === 'hit').length;

describe('the trees', () => {
  it('three for each class, seven rows each, with room for 31 points in any one', () => {
    for (const cls of CLASSES) for (const tree of [0, 1, 2]) {
      const all = CLASS_TALENTS[cls].filter(t => t.tree === tree), at = `${cls} ${TREE_NAMES[cls][tree]}`;
      expect(new Set(all.map(t => t.name)).size, at).toBe(all.length);
      for (let tier = 0; tier < ROWS; tier++) {
        const row = all.filter(t => t.tier === tier);
        expect(row.length, `${at} row ${tier + 1}`).toBeGreaterThan(0); expect(row.length, `${at} row ${tier + 1}`).toBeLessThan(5); // (four across a phone)
        expect(all.filter(t => t.tier < tier).reduce((a, t) => a + t.max, 0), `${at} row ${tier + 1}`).toBeGreaterThanOrEqual(tier * 5);
      }
      // Straight down it from level 10: the last row by level 40.
      const have: Record<string, number> = {};
      for (let level = 10; level <= 40; level++) { const next = [...all].reverse().find(t => canLearn(have, level, t.id, cls)); expect(next, `${at} level ${level}`).toBeTruthy(); have[next!.id] = (have[next!.id] ?? 0) + 1; }
      expect(all.some(t => t.tier === 6 && have[t.id]), at).toBe(true);
      expect(spentIn(have, tree, cls)).toBe(31); expect(mainTree(have, cls)).toBe(tree);
    }
    for (const cls of CLASSES) expect(new Set(CLASS_TALENTS[cls].map(t => t.id)).size, cls).toBe(CLASS_TALENTS[cls].length);
  });
  it('every talent says what it does at every rank, and works only on moves of its own class', () => {
    for (const cls of CLASSES) for (const t of CLASS_TALENTS[cls]) {
      const at = `${cls} ${t.name}`;
      expect(t.text(1), at).toMatch(/^[A-Z+0-9]/); expect(t.text(1), at).not.toMatch(/undefined|NaN|\.\d{3}/);
      if (t.max > 1) expect(t.text(t.max), at).not.toBe(t.text(1));
      for (const id of [...(t.mod?.skills ?? []), ...(t.ready?.skills ?? []), ...(Array.isArray(t.ready?.by) ? t.ready!.by : []), ...(t.bonus ? [t.bonus.skill] : [])]) { expect(ABILITIES[id], at).toBeTruthy(); expect(mods({ ...newGame(1, 7, { level: 60, xp: 0, cls }) }).knows(TWIN[id] ?? id), `${at}: ${ABILITIES[id].name}`).toBe(true); }
    }
  });
  it('says why one can’t be had yet', () => {
    expect(talentLock({}, 'cruelty', 'knight')).toBeFalsy();
    expect(talentLock({ cruelty: 3 }, 'flurry', 'knight')).toBe('Needs 25 points in Fury');
  });
});

describe('what they do', () => {
  it('a specialization counts only with its own weapon', () => {
    expect(talentFx({ twohandedWeaponSpecialization: 5 }, 'knight', 'two').damage).toBeCloseTo(0.1);
    expect(talentFx({ twohandedWeaponSpecialization: 5 }, 'knight', 'shield').damage ?? 0).toBe(0);
  });
  it('Flurry: after a crit the next few auto attacks come faster, then it’s spent', () => {
    const crit = fight('knight', { flurry: 5 }, false, { crit: 2 }); expect(run(crit, 1).s.player.flurry).toBe(FLURRY);
    const plain = fight('knight', { flurry: 5 }), hot = fight('knight', { flurry: 5 }); hot.player.flurry = FLURRY;
    const fourth = (s: State) => { let n = 0, k = 0; for (; n < 4; k++) { const r = step(s, { ...idle, strike: k === 0 }); s = r.state; n += hits(r.events); } return { t: k * TICK, s }; };
    const a = fourth(plain), b = fourth(hot);
    expect(b.t).toBeLessThan(a.t * 0.9); expect(b.s.player.flurry).toBe(0);
  });
  it('Enrage: being hit makes the next hits harder', () => {
    const s = fight('knight', { enrage: 5 }, true); s.enemies[0].cd = 0;
    const r = run(s, 4, () => null, false); expect(r.events.some(e => e.type === 'hurt')).toBe(true); expect(r.s.player.enraged).toBeGreaterThan(0); expect(r.s.player.enraged).toBeLessThanOrEqual(ENRAGE);
    const calm = fight('knight', { enrage: 5 }), angry = fight('knight', { enrage: 5 }); angry.player.enraged = ENRAGE;
    expect(mods(angry).out / mods(calm).out).toBeCloseTo(1.2, 1);
  });
  it('Deep Wounds: a crit goes on bleeding, and that sets nothing off itself', () => {
    const s = fight('knight', { deepWounds: 3 }, false, { crit: 2 }), r = run(s, 0.6);
    const hit = r.events.find(e => e.type === 'hit') as { damage: number }, w = r.s.enemies[0].wound!;
    expect(w.dmg * w.n / hit.damage).toBeCloseTo(0.21, 1);
  });
  it('Clearcasting: the next move is free, once', () => {
    const s = fight('knight', {}); s.player.free = true;
    const r = run(s, 0.5, k => k ? null : 'heroic', false);
    expect(r.events.some(e => e.type === 'ability' && e.id === 'heroic')).toBe(true); expect(r.s.player.rage).toBeGreaterThanOrEqual(50); expect(r.s.player.free).toBeFalsy();
  });
  it('Last Stand: a killing blow leaves you standing, once a fight', () => {
    let s = fight('knight', { lastStand: 1 }, true); const events: GameEvent[] = []; s.enemies[0].cd = 0;
    for (let k = 0; k < 600 && !s.player.saved; k++) { s.player.hp = 1; const r = step(s, idle); s = r.state; events.push(...r.events); }
    expect(events.some(e => e.type === 'proc' && e.what === 'saved')).toBe(true); expect(s.player.hp).toBeCloseTo(s.player.maxHp * 0.3, 0); expect(s.phase).toBe('fight');
  });
  it('Sudden Death: Execute may be used on anyone, once', () => {
    const s = fight('knight', { suddenDeath: 1 }), e = s.enemies[0];
    expect(finishable(s.player, e)).toBe(false);
    s.player.sure = true; expect(finishable(s.player, e)).toBe(true);
    const r = run(s, 0.6, k => k ? null : 'execute', false);
    expect(r.events.some(e => e.type === 'ability' && e.id === 'execute')).toBe(true); expect(r.s.player.sure).toBeFalsy();
    let up = 0; for (let k = 1; k < 12; k++) { const t = fight('knight', { suddenDeath: 1 }); t.seed = k * 7919; if (run(t, 6).s.player.sure) up++; } expect(up).toBeGreaterThan(0);
  });
});
