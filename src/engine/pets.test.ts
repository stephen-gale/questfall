// The Hunter's beasts: each family's trait (PetTrait, tuning.ts), which can be tamed when, and that none is much stronger than another.
import { describe, expect, it } from 'vitest';
import { newGame, run, secs, at } from './testkit';
import { kitOf, ratingFor } from './loot';
import { looksOf, petLook } from './petLooks';
import { setStyle } from './sim';
import { ABILITIES, PET, PET_FAMILIES, PET_IDS, type BeastFamily, type EnemyType } from './tuning';
import type { GameEvent } from './types';
import { zoneSeed } from './world';

const hunter = (family: BeastFamily, ...placed: [EnemyType, number, number][]) => {
  const s = at(60, ...placed); s.cls = 'archer'; s.petFamily = family;
  s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'bow', level: 60, weapon: 'bow', damage: ratingFor(60), suffixes: [], stats: {} } }, 'archer'); setStyle(s, 'shield');
  s.fx = { ...s.fx, expertise: 1, crit: -1 }; s.player.auto = true; s.player.target = 1;
  for (const e of s.enemies) { e.hp = e.maxHp = 9999999; e.level = 60; }
  return s;
};
const bitten = (r: { events: GameEvent[] }, id = 1) => r.events.filter(e => e.type === 'hit' && e.kind === 'pet' && e.id === id) as Extract<GameEvent, { type: 'hit' }>[];
const two: [EnemyType, number, number][] = [['brute', 0, -5], ['brute', 1.4, -5]];

describe("a pet's trait", () => {
  it('the breath of some catches every enemy near; a bat, one', () => {
    for (const f of ['dragonhawk', 'chimaera', 'corehound', 'bat'] as const) expect(bitten(run(hunter(f, ...two), secs(6)), 2).length, f).toBeGreaterThan(0);
    expect(bitten(run(hunter('cat', ...two), secs(6)), 2).length).toBe(0);
  });
  it('slows, softens, weakens and poisons what it bites, and near it if it says so', () => {
    const on = (f: BeastFamily) => run(hunter(f, ...two), secs(5)).s.enemies;
    expect(on('hyena')[0].slow).toBeGreaterThan(0); expect(on('chimaera')[1].slow).toBeGreaterThan(0);
    expect(on('wasp')[0].soft?.by).toBe(PET_FAMILIES.wasp.does!.soften); expect(on('wasp')[1].soft).toBeUndefined(); expect(on('sporebat')[1].soft).toBeDefined();
    expect(on('birdofprey')[0].meek).toBeDefined(); expect(on('birdofprey')[1].meek).toBeUndefined(); expect(on('carrion')[1].meek).toBeDefined();
    expect(on('scorpid')[0].poison).toBe(true); expect(on('serpent')[0].poison).toBe(true);
  });
  it('stuns: a boar at first, a rhino all round, a ravager every fifth bite', () => {
    const stuns = (f: BeastFamily, id: number, t = 12) => { let s = hunter(f, ...two), n = 0, was = false; for (let i = 0; i < secs(t); i++) { s = run(s, 1).s; const is = s.enemies[id].state === 'stunned'; if (is && !was) n++; was = is; } return n; };
    expect(stuns('boar', 0)).toBe(1); expect(stuns('boar', 1)).toBe(0); expect(stuns('rhino', 1)).toBe(1); expect(stuns('ravager', 0, 18)).toBeGreaterThan(1);
  });
  it('a gorilla breaks a spell; a devilsaur bites harder and harder; a moth heals her; a crocolisk hurts what strikes it', () => {
    const broken = (f: BeastFamily) => { let s = hunter(f, ['abomspewer', 0, -3]), n = 0; for (let i = 0; i < secs(6); i++) { Object.assign(s.enemies[0], { state: 'windup', t: 0.1 }); const r = run(s, 1); s = r.s; if (r.events.some(e => e.type === 'petBite') && s.enemies[0].state === 'hurt') n++; } return n; }; // (always half-way through its spell, and one no plain bite puts off)
    expect(broken('gorilla')).toBeGreaterThan(0); expect(broken('netherray')).toBeGreaterThan(0); expect(broken('cat')).toBe(0);
    const rex = bitten(run(hunter('devilsaur', ['brute', 0, -5]), secs(20))).map(e => e.damage); expect(rex.at(-1)! / rex[0]).toBeCloseTo(1.3, 1);
    const hurt = (f: BeastFamily) => { const s = hunter(f, ['brute', 0, -5]); s.player.hp = s.player.maxHp * 0.3; s.player.calm = 0; return run(s, secs(4)).s.player.hp; };
    expect(hurt('moth')).toBeGreaterThan(hurt('cat'));
    const foe = hunter('crocolisk', ['wyvern', 0, -5]); foe.enemies[0].cd = 0;
    expect(run(foe, secs(8)).events.some(e => e.type === 'hit' && e.kind === 'thorns')).toBe(true);
  });
  it('those that spit from range still draw what they hit', () => {
    for (const f of ['windserpent', 'serpent'] as const) { const r = run(hunter(f, ['brute', 0, -9]), secs(6)); expect(bitten(r).length, f).toBeGreaterThan(1); expect(r.s.enemies[0].onPet, f).toBe(true); }
  });
  it('a warp stalker is at its target at once', () => { const s = run(hunter('warpstalker', ['brute', 0, -14]), 3).s; expect(Math.hypot(s.pet!.pos.x - s.enemies[0].pos.x, s.pet!.pos.z - s.enemies[0].pos.z)).toBeLessThan(3); });
});

it('no family is much stronger than another, the exotic ones a little', () => {
  // (On one enemy: all its bites, poison and what it adds to hers do, beside a wolf's.)
  const dealt = (f: BeastFamily) => (run(hunter(f, ['brute', 0, -5]), secs(8)).events.filter(e => e.type === 'hit') as Extract<GameEvent, { type: 'hit' }>[]).reduce((a, e) => a + e.damage, 0);
  const wolf = dealt('wolf'), all = Object.fromEntries(PET_IDS.map(f => [f, dealt(f) / wolf]));
  for (const f of PET_IDS) { expect(all[f], f).toBeGreaterThan(0.88); expect(all[f], f).toBeLessThan(PET_FAMILIES[f].exotic ? 1.13 : 1.1); }
}, 30000);

it('tamed in a city: a beast by its look, an exotic one only from 60', () => {
  const town = (level: number) => newGame(7, zoneSeed(7, 'town'), { level, xp: 0, cls: 'archer' });
  const r = run(town(20), 1, { tame: 'r-lupos' }); expect(r.s.petFamily).toBe('wolf'); expect(r.s.petLook).toBe('r-lupos'); expect(r.events.find(e => e.type === 'tamed')).toMatchObject({ family: 'wolf', look: 'r-lupos' });
  expect(run(r.s, 1, { tame: 'tiger' }).s.petLook).toBe('tiger');
  expect(run(town(59), 1, { tame: 'trex' }).s.petFamily).toBeNull(); expect(run(town(60), 1, { tame: 'trex' }).s.petFamily).toBe('devilsaur');
  expect(run(town(60), 1, { tame: 'nosuchbeast' }).s.petFamily).toBeNull(); expect(petLook('r-lupos')!.name).toBe('Lupos'); expect(looksOf('spiritbeast').length).toBe(4);
  expect(PET.mark).toBeGreaterThan(PET.swing); expect(ABILITIES.pet.level).toBe(10);
});
