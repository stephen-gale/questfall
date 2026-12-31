// What each class does.
import { describe, expect, it } from 'vitest';
import { inRangeFor, setStyle, step } from './sim';
import { moreOf, mods, validTalents } from './talents';
import { CLASSES, itemFx, kitOf, ratingFor, rollItem, styleIn, stylesOf, usable, type ClassId, type Item } from './loot';
import { zoneSeed } from './world';
import { SKILLS } from './skills';
import { CLASS_ABILITIES, DIRECT, GCD, TRAINED, TWIN, between, ABILITIES, CAMP, ENEMIES, STEALTH, PET_FAMILIES, DEMON_IDS, demonLevel, isBoss, type AbilityId, type EnemyType } from './tuning';
import type { State, GameEvent } from './types';
import { lv, newGame, idle, C3, CI, run, secs, sure, at, press } from './testkit';
/** How much harder a class hits for the global cooldown at `lv(18)` (GCD.power). */
const power = (cls: 'archer' | 'mage' | 'priest') => between(GCD.power[cls] ?? [[1, 1]], lv(18));

describe('the Archer', () => {
  /** An Archer of `level` in the arena, with a bow of her level. */
  const archer = (old: number, ...placed: [EnemyType, number, number][]) => { const level = lv(old); // (levels as they were with the cap at 30)
    const s = at(level, ...placed); s.cls = 'archer';
    s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'bow', level, weapon: 'bow', damage: ratingFor(level), suffixes: [], stats: {} } }, 'archer');
    setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1 }; return s; // (never dodged: the tests check what lands)
  };
  it('Auto Shot: by herself at an enemy fighting her anywhere in range, close up too, moving or not', () => {
    for (const z of [-1.4, -12]) {
      const s = archer(5, ['brute', 0, z]); s.enemies[0].hp = 99999;
      const { events } = run(s, secs(3), { move: { x: 1, z: 0 } });
      expect(events.filter(e => e.type === 'shoot').length, `at ${-z} m`).toBeGreaterThanOrEqual(1);
      expect(events.some(e => e.type === 'hit' && e.id === 1), `at ${-z} m`).toBe(true);
      expect(events.some(e => e.type === 'swing')).toBe(false); // (no melee: her auto attack is Auto Shot)
    }
  });
  it('knows only her own moves, by level (Concussive Shot first); Arcane Shot fires an instant arrow that hits hard', () => {
    expect(mods(archer(1)).knows('concussive')).toBe(true); expect(mods(archer(1)).knows('arcane')).toBe(false);
    const s = archer(4, ['brute', 0, -10]); s.enemies[0].hp = 99999; s.player.rage = 100;
    expect(mods(s).knows('arcane')).toBe(true); expect(mods(s).knows('heroic')).toBe(false);
    expect(run(structuredClone(s), 1, press('arcane')).s.player.rage).toBeLessThan(100); // (paid as pressed: her Auto Shots soon build it back)
    const r = run(s, secs(3), press('arcane')); // (at once, on the global cooldown)
    expect(r.events.some(e => e.type === 'hit' && e.id === 1 && e.kind === 'heroic')).toBe(true);
  });
  it('Frost Trap waits at her feet till an enemy comes near, then slows all round it', () => {
    const s = archer(ABILITIES.trap.level, ['brute', 0, -9], ['goblin', 2, -10]); s.player.rage = 100;
    for (const e of s.enemies) { e.hp = 99999; e.state = 'stunned'; e.t = 0.5; }
    const r = run(s, 2, press('trap'));
    expect(r.s.trap).toBeTruthy();
    const after = run(r.s, secs(6));
    expect(after.events.some(e => e.type === 'trap')).toBe(true);
    expect(after.s.trap).toBeNull();
  });
  it('Concussive Shot, as Charge: gives Focus, slows its target, has a cooldown', () => {
    const s = archer(9, ['brute', 0, -8]); s.enemies[0].hp = 99999;
    const r = run(s, secs(0.6), press('concussive'));
    expect(r.s.player.rage).toBeGreaterThanOrEqual(-ABILITIES.concussive.rage);
    expect(r.s.enemies[0].slow).toBeGreaterThan(0);
    expect(r.s.player.chargeCd).toBeGreaterThan(0);
  });
  it('Tame Beast (from 10): her tamed pet at her side, none before or untamed', () => {
    for (const [lv, fam, want] of [[5, 'wolf', false], [6, null, false], [6, 'wolf', true]] as const) { // (levels 8 and 10)
      const s = archer(lv); s.petFamily = fam;
      expect(!!run(s, 2).s.pet, `level ${lv}, ${fam}`).toBe(want);
    }
  });
  it('her pet bites her target, and what it bites turns on it (Growl)', () => {
    const s = archer(10, ['brute', 0, -5]); s.petFamily = 'wolf'; s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.enemies[0].cd = 0;
    s.player.auto = true; s.player.target = 1;
    const r = run(s, secs(8));
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'pet' && e.id === 1)).toBe(true);
    expect(r.events.some(e => e.type === 'petHurt')).toBe(true); // (the brute fights the wolf)
    expect(r.events.some(e => e.type === 'hurt')).toBe(false); // (and leaves her be)
  });
  it('a fallen pet lies there till the fight is over, then gets up (no timers)', () => {
    const s = archer(10, ['brute', 0, -5]); s.petFamily = 'wolf'; s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.enemies[0].cd = 0;
    s.player.auto = true; s.player.target = 1;
    let r = run(s, 2); r.s.pet!.hp = 1;
    r = run(r.s, secs(8));
    expect(r.events.some(e => e.type === 'petDown')).toBe(true);
    expect(r.s.pet!.state).toBe('down');
    expect(run(r.s, secs(30)).s.pet!.state).toBe('down'); // (still fighting her)
    for (const e of r.s.enemies) { e.state = 'dead'; e.t = 99; }
    const up = run(r.s, 3);
    expect(up.events.some(e => e.type === 'petUp')).toBe(true);
    expect(up.s.pet!.hp).toBeGreaterThanOrEqual(up.s.pet!.maxHp * 0.5 - 1);
  });
  it('a pet adds over a quarter of her Auto Shot damage', () => {
    const s = archer(10, ['brute', 0, -5]); s.petFamily = 'wolf';
    for (const e of s.enemies) { e.hp = e.maxHp = 999999; e.state = 'stunned'; e.t = 999; e.level = lv(7); }
    s.player.auto = true; s.player.target = 1;
    const ev = run(s, secs(60)).events.filter(e => e.type === 'hit') as Extract<GameEvent, { type: 'hit' }>[];
    const pet = ev.filter(e => e.kind === 'pet').reduce((a, e) => a + e.damage, 0), shots = ev.filter(e => e.kind !== 'pet').reduce((a, e) => a + e.damage, 0);
    expect(pet / shots).toBeGreaterThan(0.24); expect(pet / shots).toBeLessThan(0.42); // (0.26 to 0.3, by the dice)
  });
  it('only a Hunter can tame, only in the city', () => {
    const s = archer(10); s.petFamily = null;
    expect(run(s, 1, { tame: 'bear' }).s.petFamily).toBe(null); // (out in the forest)
  });
  it("Hunter's Mark (a passive from 8): Arcane Shot marks its target", () => {
    const s = archer(8, ['brute', 0, -8]); s.enemies[0].hp = 99999; s.player.rage = 100;
    expect(run(s, secs(3), press('arcane')).s.enemies[0].markT).toBeGreaterThan(0);
  });
  it('Kill Shot only at a target under 20% health', () => {
    const s = archer(18, ['brute', 0, -8]); s.player.rage = 100; s.enemies[0].hp = 99999; s.enemies[0].maxHp = 99999;
    expect(run(s, 2, press('killshot')).events.some(e => e.type === 'noRage')).toBe(true);
    const t = archer(18, ['brute', 0, -8]); t.player.rage = 100; t.enemies[0].hp = 100; t.enemies[0].maxHp = 1000;
    const r = run(t, 2, press('killshot')); expect(r.events.some(e => e.type === 'ability' && e.id === 'killshot')).toBe(true); expect(r.s.player.rage).toBe(100);
  });
  it('can only wear leather and use bows and crossbows (and a quiver from 30); the Knight not those', () => {
    const leather = { id: 1, kind: 'head', name: 'h', level: lv(1), material: 'leather', suffixes: [], stats: {} } as Item;
    const plate = { id: 2, kind: 'head', name: 'h', level: lv(1), suffixes: [], stats: {} } as Item;
    const xbow = { id: 3, kind: 'ranged', name: 'x', level: lv(1), weapon: 'crossbow', suffixes: [], stats: {} } as Item;
    const sword = { id: 4, kind: 'one', name: 's', level: lv(1), weapon: 'sword', suffixes: [], stats: {} } as Item;
    const quiver = { id: 5, kind: 'quiver', name: 'q', level: lv(1), suffixes: [], stats: {} } as Item;
    expect([leather, plate, xbow, sword].map(i => usable('archer', i))).toEqual([true, false, true, false]);
    expect([leather, plate, xbow, sword].map(i => usable('knight', i))).toEqual([false, true, false, true]);
    expect([29, 30].map(l => usable('archer', quiver, l))).toEqual([false, true]);
  });
  it('Agility is her damage, Strength the Knight\'s', () => {
    expect(itemFx({ id: 1, kind: 'head', name: 'h', level: 1, suffixes: [], stats: { agi: 10 } }, 'archer').damage).toBeCloseTo(0.1);
    expect(itemFx({ id: 1, kind: 'head', name: 'h', level: 1, suffixes: [], stats: { str: 10 } }, 'knight').damage).toBeCloseTo(0.1);
    expect(itemFx({ id: 1, kind: 'head', name: 'h', level: 1, suffixes: [], stats: { agi: 10 } }, 'knight').damage ?? 0).toBe(0);
  });
  it('her own talent tree; its talents work on her moves', () => {
    expect(validTalents({ cruelty: 5, lethalShots: 3 }, 28, 'archer')).toEqual({ lethalShots: 3 }); // (the Knight's don't carry over)
    const s = archer(9); s.talents = { barrage: 3 };
    expect(mods(s).rank('multishot') / mods(archer(9)).rank('multishot')).toBeCloseTo(1.21); expect(mods(s).rank('arcane')).toBeCloseTo(mods(archer(9)).rank('arcane'));
  });
  it('drops: all her own class\'s', () => {
    let seed = 3, own = 0;
    for (let k = 0; k < 400; k++) { let it; [it, seed] = rollItem(seed, 2, k, 'green', 20, 'archer'); if (usable('archer', it)) own++; }
    expect(own).toBe(400);
  });
});

describe('the Mage', () => {
  /** A Mage of `level` in the arena, with a wand of her level. */
  const mage = (old: number, ...placed: [EnemyType, number, number][]) => { const level = lv(old); // (levels as they were with the cap at 30)
    const s = at(level, ...placed); s.cls = 'mage';
    s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'wand', level, weapon: 'wand', damage: ratingFor(level), suffixes: [], stats: {} } }, 'mage');
    setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1 }; return s; // (never dodged: the tests check what lands)
  };
  it('Shoot: by herself at an enemy fighting her anywhere in range, moving or not (her bolts, the Archer\'s Auto Shot)', () => {
    const s = mage(5, ['brute', 0, -12]); s.enemies[0].hp = 99999;
    const { events } = run(s, secs(3), { move: { x: 1, z: 0 } });
    expect(events.some(e => e.type === 'shot' && e.mine && e.kind === 'spell')).toBe(true);
    expect(events.some(e => e.type === 'hit' && e.id === 1)).toBe(true);
    expect(events.some(e => e.type === 'swing')).toBe(false);
  });
  it('her spells by level (Frostbolt first), each answering under its own name; Fire Blast hits hard', () => {
    expect(mods(mage(1)).knows('frostbolt')).toBe(true); expect(mods(mage(1)).knows('fireblast')).toBe(false); expect(mods(mage(4)).knows('arcane')).toBe(true);
    const s = mage(4, ['brute', 0, -10]); s.enemies[0].hp = 99999; s.player.rage = 100;
    expect(run(structuredClone(s), 1, press('fireblast')).s.player.rage).toBeLessThan(100); // (paid as pressed: her Auto Shots soon build it back)
    const r = run(s, secs(3), press('fireblast'));
    expect(r.events.some(e => e.type === 'ability' && e.id === 'fireblast')).toBe(true);
    expect(r.events.some(e => e.type === 'hit' && e.id === 1 && e.kind === 'heroic')).toBe(true);
    const f = run(mage(4, ['brute', 0, -8]), secs(0.6), press('frostbolt'));
    expect(f.s.player.rage).toBeGreaterThanOrEqual(-ABILITIES.frostbolt.rage); expect(f.s.enemies[0].slow).toBeGreaterThan(0); expect(f.s.player.chargeCd).toBeGreaterThan(0);
  });
  it('the same damage as the Archer, move for move', () => {
    const dealt = (cls: 'archer' | 'mage', id: AbilityId) => {
      const s = mage(18, ['brute', 0, -8]); s.cls = cls; s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'w', level: 18, weapon: cls === 'mage' ? 'wand' : 'bow', damage: ratingFor(18), suffixes: [], stats: {} } }, cls);
      s.trained = [id]; // (without Wand Specialization, hers alone)
      s.player.rage = 100; s.enemies[0].hp = 99999; s.enemies[0].maxHp = 99999; s.enemies[0].state = 'stunned'; s.enemies[0].t = 99; s.fx = { expertise: 1, crit: -1 };
      return run(s, secs(2), press(id)).events.filter(e => e.type === 'hit').reduce((a, e) => a + (e as { damage: number }).damage, 0);
    };
    for (const [m, a] of [['fireblast', 'arcane'], ['frostbolt', 'concussive']] as const) expect(dealt('mage', m) / dealt('archer', a), m).toBeCloseTo(power('mage') / power('archer'), 2);
  });
  it('Arcane Missiles go one after another at her target; Frost Nova chills everything near her at once', () => {
    const s = mage(14, ['brute', 0, -3], ['goblin', 1, -4], ['goblin', -1, -4], ['goblin', 0, -5], ['goblin', 0, -14], ['goblin', 1.5, -3]); s.player.rage = 100;
    for (const e of s.enemies) { e.hp = 99999; e.maxHp = 99999; e.state = 'stunned'; e.t = 99; }
    const r = run(s, secs(2.4), press('missiles')), shots = r.events.filter(e => e.type === 'shot' && e.mine && e.ability === 'multishot');
    expect(shots.length).toBe(5); expect(r.events.filter(e => e.type === 'channel').every(e => e.target === s.player.target || e.target === r.s.player.target)).toBe(true);
    const n = run(r.s, secs(1.5)), nova = run(n.s, secs(0.3), press('nova'));
    expect(nova.events.some(e => e.type === 'ability' && e.id === 'nova')).toBe(true);
    expect(nova.s.enemies.filter(e => e.slow > 0).length).toBeGreaterThanOrEqual(4);
    expect(nova.s.enemies.find(e => e.id === 5)!.slow).toBe(0); // (too far)
  });
  it('can only wear cloth and use staves and wands (and an orb from 30); Intellect is her damage', () => {
    const cloth = { id: 1, kind: 'head', name: 'h', level: lv(1), material: 'cloth', suffixes: [], stats: {} } as Item;
    const staff = { id: 3, kind: 'ranged', name: 'x', level: lv(1), weapon: 'staff', suffixes: [], stats: {} } as Item;
    const bow = { id: 4, kind: 'ranged', name: 'b', level: lv(1), weapon: 'bow', suffixes: [], stats: {} } as Item;
    const orb = { id: 5, kind: 'orb', name: 'o', level: lv(1), suffixes: [], stats: {} } as Item;
    expect([cloth, staff, bow].map(i => usable('mage', i))).toEqual([true, true, false]);
    expect([cloth, staff].map(i => usable('archer', i) || usable('knight', i))).toEqual([false, false]);
    expect([29, 30].map(l => usable('mage', orb, l))).toEqual([false, true]);
    expect(itemFx({ id: 1, kind: 'head', name: 'h', level: lv(1), suffixes: [], stats: { int: 10 } }, 'mage').damage).toBeCloseTo(0.1);
  });
  it('drops: all her own class\'s, her gear with Intellect and never Strength', () => {
    let seed = 3, own = 0;
    for (let k = 0; k < 400; k++) {
      let it; [it, seed] = rollItem(seed, 2, k, 'green', 20, 'mage'); if (usable('mage', it)) { own++; expect(it.stats.str).toBeUndefined(); }
    }
    expect(own).toBe(400);
  });
});

describe('the Priest', () => {
  const priest = (old: number, ...placed: [EnemyType, number, number][]) => { const level = lv(old); // (levels as they were with the cap at 30)
    const s = at(level, ...placed); s.cls = 'priest';
    s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'wand', level, weapon: 'wand', damage: ratingFor(level), suffixes: [], stats: {} } }, 'priest');
    setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1 }; return s;
  };
  it('her spells by level (Mind Flay first), each answering under its own name, dealing what the Hunter\'s twin deals', () => {
    expect(mods(priest(1)).knows('smite')).toBe(true); expect(mods(priest(1)).knows('mindblast')).toBe(false);
    const s = priest(4, ['brute', 0, -10]); s.enemies[0].hp = 99999; s.player.rage = 100;
    const r = run(s, secs(3), press('mindblast'));
    expect(r.events.some(e => e.type === 'ability' && e.id === 'mindblast')).toBe(true);
    expect(r.events.some(e => e.type === 'ability' && e.id === 'arcane')).toBe(false);
    const dealt = (cls: 'archer' | 'priest', id: AbilityId) => {
      const t = priest(18, ['brute', 0, -8]); t.cls = cls; t.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'w', level: 18, weapon: cls === 'priest' ? 'wand' : 'bow', damage: ratingFor(18), suffixes: [], stats: {} } }, cls);
      t.player.rage = 100; t.enemies[0].hp = 99999; t.enemies[0].maxHp = 99999; t.enemies[0].state = 'stunned'; t.enemies[0].t = 99; t.fx = { expertise: 1, crit: -1 };
      return run(t, secs(2), press(id)).events.filter(e => e.type === 'hit').reduce((a, e) => a + (e as { damage: number }).damage, 0);
    };
    for (const [m, a] of [['mindblast', 'arcane']] as const) { const r = dealt('priest', m) / dealt('archer', a) / (power('priest') / power('archer')); expect(r, m).toBeGreaterThan(0.99); expect(r, m).toBeLessThan(moreOf(m) + 0.01); }
  });
  it('the spells WoW gives no missile strike their target where it stands, as fast from far off as close up; Shadow Bolt still flies', () => {
    const cast = (cls: ClassId, id: AbilityId, far: number) => {
      const s = priest(60, ['brute', 0, -far]); s.cls = cls; s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'w', level: 60, weapon: 'wand', damage: ratingFor(60), suffixes: [], stats: {} } }, cls);
      s.trained = TRAINED(cls); s.player.rage = 100; s.player.sure = true; s.fx = { expertise: 1, crit: -1 }; Object.assign(s.enemies[0], { hp: 99999, maxHp: 99999, state: 'stunned', t: 9 });
      return run(s, 2, press(id));
    };
    for (const id of DIRECT.ids) for (const far of [4, 14]) {
      const cls = CLASSES.find(c => (CLASS_ABILITIES[c] as readonly AbilityId[]).includes(id))!;
      let r = cast(cls, id, far); const sh = r.s.shots.find(o => o.ability === (TWIN[id] ?? id))!;
      expect(sh?.direct, id).toBe(true); expect(sh.pos, id).toEqual(r.s.enemies[0].pos); expect(r.events.some(e => e.type === 'shotHit'), id).toBe(false);
      r = run(r.s, Math.ceil(secs(DIRECT.after)) + 1, idle); expect(r.events.some(e => e.type === 'shotHit' && e.ability === (TWIN[id] ?? id)), id).toBe(true);
    }
    expect(cast('warlock', 'shadowbolt', 14).s.shots.some(o => o.mine && !o.direct && o.ability === 'arcane')).toBe(true);
  });
  it('Hammer of Wrath and the Death Knight\'s Death Coil fly to their target, from out of a blade\'s reach', () => {
    for (const [cls, id, as] of [['paladin', 'hammerwrath', 'execute'], ['dreadknight', 'plaguebolt', 'plaguebolt']] as const) {
      const s = priest(60, ['brute', 0, -8]); s.cls = cls; s.kit = kitOf({}, cls); s.trained = TRAINED(cls); s.player.rage = 100; s.fx = { expertise: 1 }; Object.assign(s.enemies[0], { hp: 999, maxHp: 99999, state: 'stunned', t: 9 });
      expect(inRangeFor(s, id), id).toBe(true);
      let r = run(s, 2, press(id)); expect(r.s.shots.some(o => o.ability === as && !o.direct), id).toBe(true); expect(r.events.some(e => e.type === 'hit'), id).toBe(false);
      r = run(r.s, secs(0.6), idle); expect(r.events.some(e => e.type === 'hit' || e.type === 'miss'), id).toBe(true); expect(r.s.shots.some(o => o.ability === as), id).toBe(false);
    }
  });
  it('Psychic Scream sends those near her running, who come back when it wears off or a blow brings them round; never a boss', () => {
    const s = priest(60, ['brute', 0, -3], ['goblin', 1, -3], ['goblin', 0, -14]); s.player.rage = 100; s.player.shotT = 99;
    for (const e of s.enemies) { e.hp = 99999; e.maxHp = 99999; }
    const far = (t: State, k: number) => Math.hypot(t.enemies[k].pos.x - t.player.pos.x, t.enemies[k].pos.z - t.player.pos.z);
    const r = run(s, secs(2), k => (k ? {} : { ability: 'psychicscream' })); r.s.player.shotT = 99;
    expect(r.s.enemies.map(e => !!e.fear)).toEqual([true, true, false]); expect(far(r.s, 0)).toBeGreaterThan(far(s, 0) + 1.5);
    const back = run(r.s, secs(SKILLS.psychicscream.fear)).s; expect(back.enemies.some(e => e.fear)).toBe(false);
  });
  it('Power Word: Shield (from 6): pressed, takes blows before her health, and never fills again by itself', () => {
    const { level, guard } = SKILLS.pwshield, s = priest(1, ['brute', 0, -1.5]); s.level = level; s.trained = TRAINED('priest').filter(id => ABILITIES[id].level <= level); s.enemies[0].hp = 99999; s.enemies[0].state = 'idle'; s.player.rage = 100;
    expect(run(s, 2).s.player.shield ?? 0).toBe(0);
    const a = run(s, 2, press('pwshield')); expect(a.s.player.shield).toBe(Math.round(a.s.player.maxHp * guard)); expect(a.events.some(e => e.type === 'shieldUp')).toBe(true);
    a.s.enemies[0].state = 'chase'; a.s.enemies[0].cd = 0; a.s.fx = { ...a.s.fx, dodge: -1 };
    const b = run(a.s, secs(4)); expect(b.events.some(e => e.type === 'shieldHit')).toBe(true); expect(b.s.player.shield ?? 0).toBeLessThan(a.s.player.shield!);
  });
  it('cloth, wands and staves', () => {
    const cloth = { id: 1, kind: 'head', name: 'h', level: 1, material: 'cloth', suffixes: [], stats: {} } as Item;
    const bow = { id: 4, kind: 'ranged', name: 'b', level: 1, weapon: 'bow', suffixes: [], stats: {} } as Item;
    expect([cloth, bow].map(i => usable('priest', i))).toEqual([true, false]);
  });
});

describe('the Warlock', () => {
  const warlock = (old: number, ...placed: [EnemyType, number, number][]) => { const level = lv(old); // (levels as they were with the cap at 30)
    const s = at(level, ...placed); s.cls = 'warlock'; s.petFamily = null;
    s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'wand', level, weapon: 'wand', damage: ratingFor(level), suffixes: [], stats: {} } }, 'warlock');
    setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1 }; return s;
  };
  it('his Imp from level 1, by itself: it keeps its distance and throws firebolts, never drawing enemies off him', () => {
    const s = warlock(1, ['brute', 0, -6]); s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.enemies[0].cd = 0;
    s.player.auto = true; s.player.target = 1;
    const r = run(s, secs(8));
    expect(r.s.pet?.family).toBe('imp');
    expect(r.events.some(e => e.type === 'shot' && e.mine && e.kind === 'fireball')).toBe(true);
    expect(r.s.enemies[0].onPet).toBeFalsy();
    expect(r.events.some(e => e.type === 'shot' && e.mine && e.kind === 'spell')).toBe(true); // (and his own Shoot)
  });
  it('his other demons answer him by level (Voidwalker 10, Succubus 20, Felhunter 30), summoned at the Slaughtered Lamb', () => {
    expect([1, 10, 20, 30].map(l => DEMON_IDS.filter(f => demonLevel(f) <= l))).toEqual([['imp'], ['imp', 'voidwalker'], ['imp', 'voidwalker', 'succubus'], ['imp', 'voidwalker', 'succubus', 'felhound']]);
    const town = (level: number) => newGame(7, zoneSeed(7, 'town'), { level, xp: 0, cls: 'warlock' });
    expect(run(town(9), 2, { tame: 'voidwalker' }).s.petFamily).toBeNull(); // (not yet)
    expect(run(town(10), 2, { tame: 'voidwalker' }).s.pet?.family).toBe('voidwalker');
    expect(run(town(19), 2, { tame: 'succubus' }).s.petFamily).toBeNull();
    expect(run(town(20), 2, { tame: 'succubus' }).s.pet?.family).toBe('succubus');
    expect(run(town(29), 2, { tame: 'felhound' }).s.petFamily).toBeNull();
    expect(run(town(30), 2, { tame: 'felhound' }).s.pet?.family).toBe('felhound');
    const low = warlock(5); low.petFamily = 'succubus'; low.enemies = []; // (a demon above his level: the Imp till then)
    expect(run(low, 2).s.pet?.family).toBe('imp');
  });
  it('the Voidwalker tanks, drawing his foes off him', () => {
    const s = warlock(10, ['brute', 0, -6]); s.petFamily = 'voidwalker'; s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.enemies[0].cd = 0;
    s.player.auto = true; s.player.target = 1;
    const r = run(s, secs(8));
    expect(r.s.pet?.family).toBe('voidwalker');
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'pet' && e.id === 1)).toBe(true);
  });
  it('the Succubus seduces each foe with her first lash (it stands still a while)', () => {
    const s = warlock(20, ['brute', 0, -4]); s.petFamily = 'succubus'; s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.enemies[0].cd = 0;
    s.player.auto = true; s.player.target = 1;
    let stunned = 0, bit = false;
    let st = s;
    for (let i = 0; i < secs(8) && !(bit && stunned); i++) { const r = step(st, idle); st = r.state; if (r.events.some(e => e.type === 'petBite')) bit = true; if (bit && st.enemies[0].state === 'stunned') stunned = st.enemies[0].t; }
    expect(stunned).toBeGreaterThan(PET_FAMILIES.boar.does!.opens!);
  });
  it('the Felhunter bites casters harder', () => {
    const hit = (type: EnemyType) => { const s = warlock(30, [type, 0, -4]); s.petFamily = 'felhound'; s.fx = { ...s.fx, crit: -1 }; s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.enemies[0].cd = 99; s.player.auto = true; s.player.target = 1;
      const r = run(s, secs(6)); return Math.max(0, ...r.events.filter(e => e.type === 'hit' && e.kind === 'pet').map(e => (e as { damage: number }).damage)); };
    const caster = (Object.keys(ENEMIES) as EnemyType[]).find(t => ENEMIES[t].ranged && !isBoss(t))!;
    expect(hit(caster)).toBeGreaterThan(hit('brute') * 1.2);
  });
  it('the Imp: bound at his Slaughtered Lamb in the city (no Hunter can), it keeps its distance and throws firebolts, never drawing enemies off him', () => {
    const s = warlock(10); s.enemies = [];
    expect(run(s, 1, { tame: 'imp' }).s.petFamily).toBeNull(); // (out in the forest)
    const t = newGame(7, zoneSeed(7, 'town'), { level: 10, xp: 0, cls: 'warlock' });
    const b = run(t, 2, { tame: 'imp' });
    expect(b.s.petFamily).toBe('imp'); expect(b.s.pet?.family).toBe('imp');
    const f = warlock(10, ['brute', 0, -6]); f.petFamily = 'imp'; f.enemies[0].hp = f.enemies[0].maxHp = 99999; f.enemies[0].cd = 0;
    f.player.auto = true; f.player.target = 1;
    const r = run(f, secs(8));
    expect(r.s.pet?.family).toBe('imp');
    expect(r.events.some(e => e.type === 'shot' && e.mine && e.kind === 'fireball')).toBe(true);
    expect(r.s.enemies[0].onPet).toBeFalsy();
    expect(run(newGame(7, zoneSeed(7, 'town'), { level: 10, xp: 0, cls: 'archer' }), 1, { tame: 'imp' }).s.petFamily).toBeNull();
    expect(run(b.s, 1, { tame: 'wolf' }).s.petFamily).toBe('imp');
  });
  it('his spells as the Hunter\'s moves, under their own names', () => {
    const s = warlock(4, ['brute', 0, -10]); s.enemies[0].hp = 99999; s.player.rage = 100;
    const r = run(s, secs(3), press('shadowbolt'));
    expect(r.events.some(e => e.type === 'ability' && e.id === 'shadowbolt')).toBe(true);
    expect(r.events.some(e => e.type === 'hit' && e.id === 1 && e.kind === 'heroic')).toBe(true);
  });
});

describe('the Druid', () => {
  const weapon = (id: number, level: number, kind: 'one' | 'two' = 'one'): Item => ({ id, kind, name: 'm', level, weapon: kind === 'two' ? 'spear' : 'mace', damage: ratingFor(level), suffixes: [], stats: {} });
  const druid = (level: number, ...placed: [EnemyType, number, number][]) => {
    const s = at(level, ...placed); s.cls = 'druid';
    s.kit = kitOf({ main: weapon(9, level) }, 'druid'); setStyle(s, 'shield'); return s;
  };
  it('her forms are her styles: Bear Form (one weapon) from 1, Cat Form (a two-hander) from 10; no shield, no two weapons, never a block', () => {
    expect(stylesOf(kitOf({ main: weapon(1, 20), two: weapon(2, 20, 'two') }, 'druid'), 20)).toEqual(['shield', 'two']);
    // Bought at the trainer (Steve 2026-12-21: "nothing auto acquired"): a style only once held.
    expect(stylesOf(kitOf({ main: weapon(1, 20), two: weapon(2, 20, 'two') }, 'druid'), 20, [])).toEqual(['shield']);
    expect(stylesOf(kitOf({ main: weapon(1, 20), two: weapon(2, 20, 'two') }, 'druid'), 20, ['two'])).toEqual(['shield', 'two']);
    expect(stylesOf(kitOf({ main: weapon(1, 9), two: weapon(2, 9, 'two') }, 'druid'), 9)).toEqual(['shield']);
    expect(usable('druid', { id: 3, kind: 'shield', name: 's', level: 1, suffixes: [], stats: {} })).toBe(false);
    expect(mods(druid(10)).blockChance).toBe(0);
  });
  it('her moves as the Warrior\'s, under their own names', () => {
    const s = sure(druid(4, ['brute', 0, -1.6])); s.enemies[0].hp = 9999; s.player.rage = 50;
    const r = run(s, secs(0.5), press('claw'));
    expect(r.events.some(e => e.type === 'ability' && e.id === 'claw')).toBe(true);
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'heroic')).toBe(true);
    const p = run(druid(1, ['brute', 0, -9]), secs(1), press('pounce'));
    expect(p.events.some(e => e.type === 'ability' && e.id === 'pounce')).toBe(true);
  });
});

describe('the Shaman', () => {
  const shaman = (old: number, ...placed: [EnemyType, number, number][]) => { const level = lv(old); // (levels as they were with the cap at 30)
    const s = at(level, ...placed); s.cls = 'shaman'; s.petFamily = null;
    s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'staff', level, weapon: 'staff', damage: ratingFor(level), suffixes: [], stats: {} } }, 'shaman');
    setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1 }; return s;
  };
  it('his Searing Totem from 10: planted, it throws fire at his target, and nothing fights it', () => {
    expect(run(shaman(5), 2).s.pet).toBeNull(); // (level 8)
    const s = shaman(10, ['brute', 0, -8]); s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.enemies[0].cd = 0;
    s.player.auto = true; s.player.target = 1;
    const a = run(s, 2), at0 = { ...a.s.pet!.pos };
    const r = run(a.s, secs(6), k => (k < secs(1) ? { move: { x: 1, z: 0 } } : {}));
    expect(r.s.pet?.family).toBe('searing');
    expect(Math.hypot(r.s.pet!.pos.x - at0.x, r.s.pet!.pos.z - at0.z)).toBeLessThan(0.01); // (it never walks)
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'pet' && e.id === 1)).toBe(true);
    expect(r.s.enemies[0].onPet).toBeFalsy();
  });
  it('mail and staves; his spells under their own names', () => {
    const mail = { id: 1, kind: 'head', name: 'h', level: 1, material: 'mail', suffixes: [], stats: {} } as Item;
    const plate = { id: 2, kind: 'head', name: 'h', level: 1, suffixes: [], stats: {} } as Item;
    expect([mail, plate].map(i => usable('shaman', i))).toEqual([true, false]);
    let seed = 3;
    for (let k = 0; k < 60; k++) { let it; [it, seed] = rollItem(seed, 2, k, 'green', 20, 'shaman'); if (['head', 'chest', 'legs'].includes(it.kind)) expect(it.material).toBe('mail'); }
    const s = shaman(4, ['brute', 0, -10]); s.enemies[0].hp = 99999; s.player.rage = 100;
    expect(run(s, secs(3), press('lightningbolt')).events.some(e => e.type === 'ability' && e.id === 'lightningbolt')).toBe(true);
  });
});

describe('the Paladin', () => {
  const mace = (id: number, level: number, kind: 'one' | 'two' = 'one'): Item => ({ id, kind, name: 'm', level, weapon: 'mace', damage: ratingFor(level), suffixes: [], stats: {} });
  const paladin = (level: number, ...placed: [EnemyType, number, number][]) => {
    const s = at(level, ...placed); s.cls = 'paladin';
    s.kit = kitOf({ main: mace(9, level), shield: { id: 8, kind: 'shield', name: 's', level, armour: 10, suffixes: [], stats: {} } }, 'paladin'); setStyle(s, 'shield'); return s;
  };
  it('Hammer of Justice is thrown: he stays put, it flies, stuns where it lands and gives Mana', () => {
    const s = paladin(4, ['brute', 0, -9]); s.enemies[0].hp = 99999; s.player.rage = 0;
    const r = run(s, secs(1), press('hammerjustice'));
    expect(r.events.some(e => e.type === 'ability' && e.id === 'hammerjustice')).toBe(true);
    expect(r.events.some(e => e.type === 'shot' && e.mine && e.kind === 'hammer')).toBe(true);
    expect(Math.hypot(r.s.player.pos.x - s.player.pos.x, r.s.player.pos.z - s.player.pos.z)).toBeLessThan(0.5);
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'charge')).toBe(true);
    expect(r.s.player.rage).toBeGreaterThan(0);
    expect(run(paladin(4, ['brute', 0, -1.5]), secs(1), press('hammerjustice')).events.some(e => e.type === 'ability' && e.id === 'hammerjustice')).toBe(true); // (close up too)
  });
  it('the Warrior\'s numbers move for move; plate, maces and swords, a shield or a two-hander, never two weapons', () => {
    const dealt = (cls: 'knight' | 'paladin', id: AbilityId) => {
      const t = sure(paladin(30, ['brute', 0, -1.6])); t.cls = cls; t.kit = kitOf({ main: mace(9, 30) }, cls); setStyle(t, 'shield');
      t.player.rage = 100; t.enemies[0].maxHp = 99999; t.enemies[0].hp = 99999; t.enemies[0].state = 'stunned'; t.enemies[0].t = 99; t.fx = { ...t.fx, crit: -1 };
      return run(t, secs(0.6), press(id)).events.filter(e => e.type === 'hit' && e.kind !== 'strike').reduce((a, e) => a + (e as { damage: number }).damage, 0); // (his auto attacks aside: IDENTITY.close)
    };
    for (const [m, w] of [['judgement', 'heroic']] as const) expect(dealt('paladin', m), m).toBe(dealt('knight', w));
    expect(usable('paladin', { id: 1, kind: 'head', name: 'h', level: 1, suffixes: [], stats: {} })).toBe(true);
    expect(stylesOf(kitOf({ main: mace(1, 20), off: mace(2, 20) }, 'paladin'), 20)).not.toContain('dual');
  });
});

describe('the Rogue', () => {
  const blade = (id: number, level: number, weapon: 'sword' | 'mace' | 'dagger' = 'sword'): Item => ({ id, kind: 'one', name: 'b', level, weapon, damage: ratingFor(level), suffixes: [], stats: {} });
  /** A Rogue (or, for comparing, a Warrior) of `level` in the arena, a sword of her level in hand. */
  const rogue = (old: number, ...placed: [EnemyType, number, number][]) => { const level = lv(old); // (levels as they were with the cap at 30)
    const s = at(level, ...placed); s.cls = 'rogue';
    s.kit = kitOf({ main: blade(9, level) }, 'rogue'); setStyle(s, 'shield'); return s;
  };
  it('her moves by level (Cheap Shot first, then as WoW orders them), each answering under its own name', () => {
    expect(mods(rogue(1)).knows('cheapshot')).toBe(true); expect(mods(rogue(1)).knows('sinister')).toBe(false); expect(mods(rogue(4)).knows('heroic')).toBe(true);
    const knows = (id: AbilityId, l: number) => { const g = at(l); g.cls = 'rogue'; return mods(g).knows(id); }; // (her own levels, in WoW's order: Steve 2026-12-19)
    for (const id of ['garrote', 'eviscerate'] as const) { expect(knows(id, ABILITIES[id].level - 1)).toBe(false); expect(knows(id, ABILITIES[id].level)).toBe(true); }
    const s = sure(rogue(18, ['brute', 0, -1.6])); s.enemies[0].hp = 9999; s.player.rage = 50;
    const r = run(s, secs(0.5), press('sinister'));
    expect(r.events.some(e => e.type === 'ability' && e.id === 'sinister')).toBe(true);
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'heroic')).toBe(true);
  });
  it('the same damage as the Warrior, move for move', () => {
    const dealt = (cls: 'knight' | 'rogue', id: AbilityId) => {
      const s = sure(rogue(18, ['brute', 0, -1.6])); s.cls = cls; s.kit = kitOf({ main: blade(9, 18) }, cls); setStyle(s, 'shield');
      s.player.rage = 100; s.enemies[0].maxHp = 99999; s.enemies[0].hp = id === 'execute' ? 15000 : 99999; // (under 20%: the Warrior's Execute needs it) s.enemies[0].state = 'stunned'; s.enemies[0].t = 99; s.fx = { ...s.fx, crit: -1, block: -1 };
      return run(s, secs(0.6), press(id)).events.filter(e => e.type === 'hit').reduce((a, e) => a + (e as { damage: number }).damage, 0);
    };
    // (within a few per cent: her Strength adds a little damage as the Hunter's does, where the Warrior's Agility adds crit)
    for (const [r, w] of [['sinister', 'heroic'], ['bladeflurry', 'cleave']] as const) expect(dealt('rogue', r) / dealt('knight', w), r).toBeGreaterThan(0.97), expect(dealt('rogue', r) / dealt('knight', w), r).toBeLessThan(1.04);
  });
  it('Eviscerate hits harder for each stack of Expose Armor, on a target of any health', () => {
    const hit = (n: number) => { const s = sure(rogue(18, ['brute', 0, -1.6])), e = s.enemies[0]; Object.assign(e, { maxHp: 99999, hp: 99999, state: 'stunned', t: 99 }); if (n) { e.sunderT = 9; e.stacks = n; } s.player.rage = 100; s.player.swingT = s.player.offT = 99; s.fx = { ...s.fx, expertise: 1, crit: -1 };
      return run(s, secs(0.6), press('eviscerate')).events.filter(x => x.type === 'hit').reduce((a, x) => a + (x as { damage: number }).damage, 0); };
    expect(hit(5)).toBeGreaterThan(hit(0) * 2);
  });
  it('wears leather and fights with any one-handed weapon only: one blade, or two from level 20', () => {
    const leather = { id: 1, kind: 'head', name: 'h', level: lv(1), material: 'leather', suffixes: [], stats: {} } as Item;
    const plate = { id: 2, kind: 'head', name: 'h', level: lv(1), suffixes: [], stats: {} } as Item;
    const axe = { ...blade(3, 1), weapon: 'axe' } as Item, two = { ...blade(4, 1), kind: 'two' } as Item, shield = { id: 5, kind: 'shield', name: 's', level: lv(1), suffixes: [], stats: {} } as Item;
    expect([leather, blade(6, 1), blade(7, 1, 'mace')].map(i => usable('rogue', i))).toEqual([true, true, true]);
    expect([plate, two, shield].map(i => usable('rogue', i))).toEqual([false, false, false]);
    const dagger = { ...blade(8, 1), weapon: 'dagger' } as Item, fist = { ...dagger, weapon: 'fist' } as Item;
    const wields = (i: Item) => CLASSES.filter(c => usable(c, i)); // (WoW's proficiencies)
    expect(wields(fist).sort()).toEqual(['druid', 'knight', 'rogue']); expect(wields(dagger).sort()).toEqual(['druid', 'knight', 'rogue']);
    expect(wields(axe)).toContain('rogue'); expect(wields({ ...two, weapon: 'staff' })).toEqual(['druid']);
    const kit = kitOf({ main: blade(1, 10), off: blade(2, 10) }, 'rogue');
    expect(stylesOf(kit, 9)).toEqual(['shield']); expect(stylesOf(kit, 10)).toEqual(['dual']); // (Steve 2026-12-27: as WoW's; both blades worn, both used, nothing to pick)
    expect([styleIn(kit, 'shield', 10), styleIn(kit, undefined, 10, []), styleIn(kitOf({ main: blade(1, 10) }, 'rogue'), 'dual', 10)]).toEqual(['dual', 'shield', 'shield']);
    expect(stylesOf(kitOf({ main: blade(1, 10), off: blade(2, 10) }, 'knight'), 20)).toEqual(['shield']); // (the Warrior's at 30)
    expect(kit.styles.shield!.block).toBe(0); // (no shield, no block)
    expect(itemFx({ id: 1, kind: 'head', name: 'h', level: lv(1), suffixes: [], stats: { agi: 10 } }, 'rogue').damage).toBeCloseTo(0.1);
  });
  it('stealth: a camp notices her only at half the distance', () => {
    const wakes = (cls: 'knight' | 'rogue', d: number) => {
      const s = at(5, ['goblin', 0, -d]); s.cls = cls; s.enemies[0].state = 'idle'; s.enemies[0].camp = C3.id; s.camps[CI].status = 'awake';
      return run(s, 3).s.enemies[0].state !== 'idle';
    };
    const mid = CAMP.aggro * (1 + STEALTH) / 2;
    expect(wakes('knight', mid)).toBe(true); expect(wakes('rogue', mid)).toBe(false);
    expect(wakes('rogue', CAMP.aggro * STEALTH * 0.8)).toBe(true);
  });
  it('drops: all her own class\'s, her gear with Agility and never Intellect', () => {
    let seed = 5, own = 0;
    for (let k = 0; k < 400; k++) { let it; [it, seed] = rollItem(seed, 2, k, 'green', 20, 'rogue'); if (usable('rogue', it)) { own++; expect(it.stats.int).toBeUndefined(); } }
    expect(own).toBe(400);
  });
});

describe('the Death Knight', () => {
  const sword = (id: number, level: number, kind: 'one' | 'two' = 'one'): Item => ({ id, kind, name: 's', level, weapon: 'sword', damage: ratingFor(level), suffixes: [], stats: {} });
  const knight = (level: number, ...placed: [EnemyType, number, number][]) => { const s = at(level, ...placed); s.cls = 'dreadknight'; s.kit = kitOf({ two: sword(9, level, 'two') }, 'dreadknight'); setStyle(s, level >= 20 ? 'two' : 'shield'); return s; };
  const gap = (s: State) => Math.hypot(s.enemies[0].pos.x - s.player.pos.x, s.enemies[0].pos.z - s.player.pos.z);
  it('Death Grip drags an enemy to him, stunned, and gives Dread; he stays put, and a boss does too', () => {
    const s = knight(4, ['brute', 0, -9]); s.enemies[0].hp = s.enemies[0].maxHp = 99999; s.player.rage = 0;
    const r = run(s, secs(0.8), press('gravegrip'));
    expect(r.events.some(e => e.type === 'grip')).toBe(true); expect(gap(r.s)).toBeLessThan(3.5); expect(gap(r.s)).toBeGreaterThan(0.8);
    expect(Math.hypot(r.s.player.pos.x - s.player.pos.x, r.s.player.pos.z - s.player.pos.z)).toBeLessThan(0.5); expect(r.s.player.rage).toBeGreaterThan(0);
    const b = knight(4, ['hogger', 0, -9]); b.enemies[0].hp = b.enemies[0].maxHp = 99999; expect(gap(run(b, secs(0.4), press('gravegrip')).s)).toBeGreaterThan(5);
  });
  it('his thrall rises at level 10 and fights beside him', () => {
    expect(run(knight(9), secs(0.1)).s.pet ?? null).toBeNull();
    const s = knight(20, ['brute', 0, -2]); s.enemies[0].hp = s.enemies[0].maxHp = 99999;
    const r = run(s, secs(4), press('rimestrike')); expect(r.s.pet?.family).toBe('thrall'); expect(r.events.some(e => e.type === 'petBite')).toBe(true);
  });
  it('plate, two-handers or two blades, never a shield', () => {
    expect(usable('dreadknight', { id: 1, kind: 'shield', name: 'h', level: 1, suffixes: [], stats: {} })).toBe(false);
    expect(stylesOf(kitOf({ main: sword(1, 40), off: sword(2, 40), two: sword(3, 40, 'two') }, 'dreadknight'), 40)).toEqual(expect.arrayContaining(['two', 'dual']));
  });
});
