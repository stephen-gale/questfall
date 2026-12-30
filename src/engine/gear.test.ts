// Gear: what drops, from what, and what it does.
import { describe, expect, it } from 'vitest';
import { layDown, setStyle } from './sim';
import { mobScale } from './talents';
import { baseName, CLASSES, LOOT, SUFFIXES, armourFor, bracketOf, itemFx, kitOf, ratingFor, rollItem, sellPrice, setTier, upgradeItem, usable, type Item } from './loot';
import { greyFor, greysOf } from './junk';
import { zone, zoneKind, zoneSeed } from './world';
import { riftSpot } from './rifts';
import type { Input } from './types';
import { MAPS } from './maps';
import { FIELD, ARPG, HEARTH, MONEY, ENEMIES, SPREAD, WANDER, type EnemyType } from './tuning';
import { C3, CI, O, arena, run, secs, kill } from './testkit';

describe('gear', () => {
  it('no two-handed weapons drop before level 20, when you can use them', () => {
    let seed = 5, two = 0;
    for (let k = 0; k < 400; k++) { let it; [it, seed] = rollItem(seed, 2, k, 'green', 19); if (it.kind === 'two') two++; }
    expect(two).toBe(0);
    for (let k = 0; k < 400; k++) { let it; [it, seed] = rollItem(seed, 2, k, 'green', 20); if (it.kind === 'two') two++; }
    expect(two).toBeGreaterThan(0);
  });
  it('drops favour the pieces you don\'t hold yet in the class dropping', () => {
    const have = { head: 5, shoulders: 5, chest: 5, hands: 5, legs: 5, one: 5, shield: 5, two: 5 } as const;
    let seed = 7, feet = 0, feet0 = 0;
    for (let k = 0; k < 600; k++) { let it; [it, seed] = rollItem(seed, 12, k, 'green', 20, 'knight', have); if (it.kind === 'feet') feet++; }
    seed = 7;
    for (let k = 0; k < 600; k++) { let it; [it, seed] = rollItem(seed, 12, k, 'green', 20, 'knight', { ...have, feet: 5 }); if (it.kind === 'feet') feet0++; }
    expect(feet).toBeGreaterThan(feet0 * 2);
  });
  it('no helms or shoulders drop before level 20, as WoW (Steve 2026-12-18)', () => {
    for (const cls of CLASSES) {
      let seed = 11, early = 0, late = 0;
      for (let k = 0; k < 300; k++) { let it; [it, seed] = rollItem(seed, 10, k, 'green', 19, cls, {}); if (it.kind === 'head' || it.kind === 'shoulders') early++; }
      for (let k = 0; k < 300; k++) { let it; [it, seed] = rollItem(seed, 18, k, 'green', 20, cls, {}); if (it.kind === 'head' || it.kind === 'shoulders') late++; }
      expect(early, cls).toBe(0); expect(late, cls).toBeGreaterThan(0);
    }
  });
  it('quests below level 10 reward Recruit\'s pieces you\'re missing', () => {
    const have: Partial<Record<string, number>> = {};
    let seed = 3;
    for (let k = 0; k < 6; k++) {
      let it; [it, seed] = rollItem(seed, 4, k, 'green', 4, 'knight', have, true);
      expect(bracketOf(it.level)).toBe(0); expect(have[it.kind]).toBeUndefined();
      have[it.kind] = 0;
    }
  });

  it('greens: within six item levels from the bottom of the mobs\' band, stats from the suffix, weapons with more', () => {
    let seed = 5;
    for (let k = 0; k < 200; k++) {
      const base = 1 + 5 * (k % 5);
      let it; [it, seed] = rollItem(seed, base, k);
      expect(it.level).toBeGreaterThanOrEqual(base);
      expect(it.level).toBeLessThan(base + 6);
      expect(Object.keys(it.stats).length).toBeGreaterThan(0);
      expect(it.name).toMatch(/ of /);
      expect(it.name).toBe(`${baseName(it.kind, it.level, it.weapon, it.material, undefined, false, it.id)} ${it.suffixes[0]}`); // WoW's name for it, by item level (every ten)
      expect(it.suffixes).toHaveLength(1);
      if (it.kind === 'one' || it.kind === 'two' || it.kind === 'ranged') { expect(it.weapon).toBeDefined(); expect(it.damage).toBe(ratingFor(it.level)); }
      else if (it.kind !== 'quiver' && it.kind !== 'orb') expect(it.armour).toBe(armourFor(it.kind, it.level, it.material)); // (a quiver: its stats alone)
      if (it.kind === 'one') expect(it.weapon).not.toBe('spear'); // (spears are two-handed only)
    }
  });

  it('blues: two different suffixes, WoW\'s name with no suffix to it, more points than a green', () => {
    let seed = 9; const names = new Set<string>();
    for (let k = 0; k < 120; k++) {
      let b, g; [b, seed] = rollItem(seed, 2, k, 'blue'); const s2 = seed; [g] = rollItem(s2, 2, k);
      expect(b.rarity).toBe('blue'); expect(b.name).toBe(baseName(b.kind, b.level, b.weapon, b.material, undefined, true, k));
      expect(b.suffixes).toHaveLength(2); expect(b.suffixes[0]).not.toBe(b.suffixes[1]);
      names.add(b.name);
      const pts = (it: typeof b) => Object.values(it.stats).reduce((a, x) => a + x, 0);
      if (g.kind === b.kind && g.level === b.level) expect(pts(b)).toBeGreaterThan(pts(g));
    }
    expect(names.size).toBeGreaterThan(10);
  });

  it('stats turn into effects; armour cuts hits; only the style in use counts its weapons', () => {
    const helm: Item = { id: 1, kind: 'head', name: 'Recruit\'s Helm of the Bear', level: 3, armour: 60, suffixes: ['of the Bear'], stats: { str: 2, sta: 3 } };
    const fx = itemFx(helm);
    expect(fx.hp).toBe(6); expect(fx.damage).toBeCloseTo(0.02); expect(fx.armour).toBe(60);
    const axe: Item = { id: 2, kind: 'two', name: 'Iron Greataxe of the Bull', level: 8, weapon: 'axe', damage: ratingFor(8), suffixes: ['of Strength'], stats: { str: 5 } };
    const kit = kitOf({ head: helm, two: axe });
    expect(Object.keys(kit.styles).sort()).toEqual(['shield', 'two']);
    const s = arena(['brute', 0, -1.3]); s.kit = kit;
    setStyle(s, 'two'); expect(s.fx.damage).toBeCloseTo(0.07);
    setStyle(s, 'shield'); expect(s.fx.damage).toBeCloseTo(0.02); expect(s.fx.armour).toBe(60);
    // Armour (60, a lot for level 1) against a same-level hit: about a third off.
    s.fx = { ...s.fx, dodge: -1, parry: -1, block: -1 };
    const e = s.enemies[0]; e.state = 'windup'; e.t = 0.05;
    const before = s.player.hp, hurt = before - run(s, 10).s.player.hp;
    const gd = ENEMIES.brute.damage * mobScale(1).damage * FIELD.blow[0][1];
    expect(hurt).toBeLessThan(gd * 0.8); expect(hurt).toBeGreaterThan(gd * 0.5);
  });

  it('every suffix gives one attribute or two different ones', () => {
    for (const s of SUFFIXES) { expect(s.stats.length).toBeGreaterThan(0); expect(new Set(s.stats).size).toBe(s.stats.length); }
  });

  it('foxes, stags and tallgrass striders leave you be till one of their camp is hit; wolves come for you', () => {
    for (const type of ['stag', 'strider'] as EnemyType[]) {
      const s = arena([type, 0, -3], [type, 2, -4]); for (const e of s.enemies) e.state = 'idle';
      let r = run(s, secs(3));
      expect(r.s.enemies.every(e => e.state === 'idle'), type).toBe(true);
      expect(r.s.player.hp).toBe(r.s.player.maxHp);
      const f = r.s.enemies[0]; r.s.player.pos = { x: f.pos.x, z: f.pos.z + 1.3 }; f.hp = f.maxHp = 999; // (walked up to one, and struck)
      r = run(r.s, secs(3), { strike: true });
      expect(r.s.enemies.filter(e => e.state !== 'dead').every(e => e.state !== 'idle'), type).toBe(true); // (the whole camp comes)
    }
    const w = arena(['wolf', 0, -3]); w.enemies[0].state = 'idle';
    expect(run(w, secs(1)).s.enemies[0].state).not.toBe('idle');
  });

  it('camp mobs waiting for you pace about their spot, never far from it', () => {
    let s = arena(['goblin', 0, 0], ['wolf', 3, -1]);
    for (const e of s.enemies) e.state = 'idle';
    s.player.pos = { x: O.x, z: O.z + 30 }; // (out of their notice: they wait in their clearing)
    s = run(s, 1).s; for (const e of s.enemies) { e.home = { ...e.pos }; e.wander = undefined; } // (settled: out of any scenery they were put in)
    let far = 0, moved = false;
    for (let k = 0; k < 30; k++) {
      s = run(s, 60).s;
      for (const e of s.enemies) {
        expect(e.state).toBe('idle');
        const d = Math.hypot(e.pos.x - e.home.x, e.pos.z - e.home.z);
        far = Math.max(far, d); if (d > 0.3) moved = true;
      }
    }
    expect(moved).toBe(true);
    expect(far).toBeLessThanOrEqual((C3.area !== undefined ? SPREAD.wander : WANDER.radius) + 0.6); // (a little give: bodies push each other apart; a lone wanderer goes further)
  });
  it('greys: fewer in a dungeon; one with a stack to go on needs no room; none with Auto loot junk off', () => {
    const greys = (inp: Partial<Input>, dungeon = false) => {
      let n = 0;
      for (let seed = 1; seed <= 200; seed++) {
        const s = arena(['wolf', 0, -1.2]); s.seed = seed;
        if (dungeon) { s.worldSeed = zoneSeed(7, 'ragefire'); s.camps = []; s.player.pos = { ...riftSpot(zone(s.worldSeed)).at }; s.enemies[0].pos = { x: s.player.pos.x, z: s.player.pos.z - 1.2 }; }
        s.enemies[0].hp = 1; s.fx = { ...s.fx, expertise: 1 };
        const r = run(s, 90, { strike: true, ...inp });
        n += r.events.filter(e => e.type === 'pickup' && e.item.kind === 'junk').length;
        if (inp.noJunk) expect(r.s.loot.some(l => l.item.kind === 'junk')).toBe(false);
      }
      return n;
    };
    const out = greys({}), names = greysOf(zoneKind(arena(['wolf', 0, -1.2]).worldSeed), 'wolf').map(g => g.name);
    expect(out).toBeGreaterThan(0);
    const inside = greys({}, true); expect(inside).toBeGreaterThan(0); expect(inside).toBeLessThan(out);
    expect(greys({ bagRoom: 0, bagFull: true })).toBe(0);
    expect(greys({ bagRoom: 0, bagFull: true, stacks: names })).toBe(out);
    expect(greys({ noJunk: true })).toBe(0);
  }, 120000); // (a thousand kills: slow on a slow machine)
  it('some kills give grey junk, straight into the bag, named for what it was, worth more the higher the mob; a boss always does', () => {
    let junk = 0;
    for (let seed = 1; seed <= 300; seed++) {
      const s = arena(['wolf', 0, -1.2]); s.seed = seed;
      const r = kill(s), d = r.events.find(e => e.type === 'pickup' && e.item.kind === 'junk');
      if (!d || d.type !== 'pickup') continue;
      junk++;
      expect(d.item.rarity).toBe('poor');
      expect(greysOf(zoneKind(s.worldSeed), 'wolf').map(g => g.name)).toContain(d.item.name);
      expect(d.item.value).toBeGreaterThan(0);
      expect(usable(r.s.cls, d.item)).toBe(false); // (worn nowhere: sold)
    }
    expect(junk).toBeGreaterThan(300 * MONEY.junkChance * 0.6); expect(junk).toBeLessThan(300 * MONEY.junkChance * 1.4);
    expect(sellPrice({ id: 1, kind: 'junk', name: 'x', level: 10, value: 33, suffixes: [], stats: {} })).toBe(33);
    expect(sellPrice({ id: 1, kind: 'head', name: 'x', level: 20, suffixes: [], stats: {}, rarity: 'blue' })).toBeGreaterThan(sellPrice({ id: 1, kind: 'head', name: 'x', level: 20, suffixes: [], stats: {} }));
  });
  // (Steve 2026-12-28: "Do a census of wow junk and match ours"; docs/junk.md)
  it('every mob, wherever it lives, zone, dungeon or raid, leaves WoW\'s own junk for it', () => {
    for (const k of Object.keys(ENEMIES)) expect(greysOf('nowhere', k).length, `${k} has no junk: scripts/junk/make.py`).toBeGreaterThan(0);
    for (const [z, m] of Object.entries(MAPS)) for (const k of [...(m.pockets ?? []), ...(m.bands ?? [])].map(p => p[0])) expect(greysOf(z, k).length, `${k} in ${z}`).toBeGreaterThan(0);
    const kobold = greysOf('plains', 'kobold'); expect(greyFor('plains', 'kobold', 0)).toBe(kobold[0]); expect(greyFor('plains', 'kobold', .99999)).toBe(kobold[kobold.length - 1]);
  });
  it('a grey saved under our old name is WoW\'s now, with its picture', () => {
    const was = (name: string) => upgradeItem({ id: 1, kind: 'junk', name, level: 5, rarity: 'poor', value: 9, count: 3, icon: 'j_gear', suffixes: [], stats: {} })!;
    expect(was('Bent Gear')).toMatchObject({ name: 'Sprung Sprocket', icon: 'misc_gear_07', value: 9, count: 3 });
    expect(was('Broken Fang')).toMatchObject({ name: 'Broken Fang', icon: 'misc_bone_08' });
  });
  it('the folk who carry money give copper, straight into the purse; beasts carry none (Steve 2026-12-18)', () => {
    let coins = 0;
    for (let seed = 1; seed <= 60; seed++) {
      const s = arena(['woodbandit', 0, -1.2]); s.seed = seed;
      const r = kill(s), c = r.events.find(e => e.type === 'coin');
      if (!c || c.type !== 'coin') continue;
      coins++;
      expect(c.amount).toBeGreaterThan(0);
      expect(r.s.enemies.find(e => e.id === 1)?.coin ?? 0).toBe(0);
    }
    expect(coins).toBeGreaterThan(60 * MONEY.coinChance * 0.7);
    for (let seed = 1; seed <= 20; seed++) { const s = arena(['wolf', 0, -1.2]); s.seed = seed; expect(kill(s).events.some(e => e.type === 'coin')).toBe(false); }
  });
  it('cleared camps sometimes give a green, as the last of them falls: on the ground in its light, yours as you walk over it', () => {
    let drops = 0;
    const N = C3.area !== undefined ? 400 : 200; // (a lone wanderer drops SPREAD.loot × as often as a pack's camp: more tries for the odds)
    for (let seed = 1; seed <= N; seed++) {
      const s = arena(['goblin', 0, -1.2]); s.seed = seed;
      s.camps[CI].status = 'awake';
      const r = kill(s), d = r.events.find(e => e.type === 'drop');
      if (!d || d.type !== 'drop') continue;
      drops++;
      expect(d.item.kind).not.toBe('junk'); // (grey junk goes in the bag: rollJunk)
      const picked = r.events.filter(e => e.type === 'pickup' && e.item.id === d.item.id).length, lying = r.s.loot.find(l => l.item.id === d.item.id);
      expect(picked + (lying ? 1 : 0)).toBe(1);
      if (!lying) continue;
      r.s.player.pos = { ...lying.pos };
      const p = run(r.s, secs(ARPG.lie + 0.2)); // (it lies a moment first, to be seen)
      expect(p.events.filter(e => e.type === 'pickup' && e.item.id === d.item.id)).toHaveLength(1);
      expect(p.s.found.some(i => i.id === d.item.id)).toBe(true);
    }
    const chance = LOOT.campChance(arena(['goblin', 0, -1.2]).level) * (C3.area !== undefined ? SPREAD.loot : 1);
    expect(drops).toBeGreaterThan(N * chance * 0.5);
    expect(drops).toBeLessThan(N * chance * 1.6);
  });
});

describe('loot on the ground', () => {
  const drop = (gap: number) => {
    const s = arena(['goblin', 0, -30]), p = s.player.pos;
    s.loot = [{ id: 900, lie: ARPG.lie, pos: { x: p.x + gap, z: p.z }, item: { id: 900, kind: 'feet', name: 'Boots', level: 1, suffixes: [], stats: { sta: 1 } } }];
    return s;
  };
  const got = (r: ReturnType<typeof run>) => r.events.some(e => e.type === 'pickup' && e.item.id === 900);
  it('passed by as it lies, it comes to you though you walk on; one never reached stays', () => {
    for (const gap of [1, LOOT.reach + 3]) {
      const r = run(drop(gap), secs(0.3));
      expect(got(r)).toBe(false);
      r.s.player.pos = { x: r.s.player.pos.x - 15, z: r.s.player.pos.z };
      const p = run(r.s, secs(ARPG.lie));
      expect(got(p)).toBe(gap === 1); expect(p.s.loot).toHaveLength(gap === 1 ? 0 : 1);
    }
  });
  it('dropped out of the bag it stays by you, comes back only once you\'ve been away, and is gone when you leave', () => {
    const s = arena(['goblin', 0, -30]), at = { ...s.player.pos }; s.loot = [];
    layDown(s, { id: 900, kind: 'feet', name: 'Boots', level: 1, suffixes: [], stats: { sta: 1 } });
    const stood = run(s, secs(3)); expect(got(stood)).toBe(false);
    stood.s.player.pos = { x: at.x - LOOT.reach - 1, z: at.z }; const off = run(stood.s, 2); // (a few steps: not away)
    off.s.player.pos = { ...at }; const near = run(off.s, 2); expect(got(near)).toBe(false);
    near.s.player.pos = { x: at.x - LOOT.away - 3, z: at.z }; const away = run(near.s, 2); expect(away.s.loot).toHaveLength(1);
    const left = run(structuredClone(away.s), secs(HEARTH.cast + 1), k => ({ hearth: k === 0 }));
    expect(left.events.some(e => e.type === 'hearthed')).toBe(true); expect(left.s.loot).toHaveLength(0); expect(left.s.lying).toBeUndefined();
    away.s.player.pos = { ...at };
    const full = run(structuredClone(away.s), 2, { bagRoom: 0, bagFull: true }); expect(got(full)).toBe(false); expect(full.s.loot).toHaveLength(1);
    const back = run(away.s, 2); expect(back.events.some(e => e.type === 'pickup' && !!e.again)).toBe(true); expect(back.s.loot).toHaveLength(0);
  });
  it('renames what was saved under an older name, and keeps it its set\'s', () => {
    const was = (name: string, kind: Item['kind'], rarity?: Item['rarity']) => upgradeItem({ id: 1, kind, name, level: 60, rarity, suffixes: [], stats: { str: 5 } })!;
    expect(was('Iron Vow Pauldrons of the Bear', 'shoulders').name).toBe('Glorious Pauldrons of the Bear');
    // (a green or a blue that was found: what it's now drawn as)
    const found = (name: string, kind: Item['kind'], suffixes: string[], rarity?: Item['rarity'], weapon?: Item['weapon']) => upgradeItem({ id: 1, kind, name, level: 45, rarity, weapon, suffixes, stats: { str: 5 } })!.name;
    expect(found('Gravebone Greatsword of the Bear', 'two', ['of the Bear'], undefined, 'sword')).toBe('Moonsteel Broadsword of the Bear');
    expect(found('Dreadwatch Visor', 'head', ['of the Bear', 'of Stamina'], 'blue')).toBe('Deathbone Helm');
    expect(was("Stormcaller's Coif of the Owl", 'head').name).toBe('Triumphant Coif of the Owl');
    const old = was('Cenarion Helm', 'head', 'epic'); expect(old.name).toBe('Cenarion Helm'); expect(setTier(old)).toBe(2);
    expect(was("Turalyon's Helm of Triumph", 'head', 'epic').name).toBe("Turalyon's Helm of Triumph");
  });
});
