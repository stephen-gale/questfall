// Fighting: auto attack, the hit table, abilities, rage, talents, styles, shots, spells and moves for packs.
import { describe, expect, it } from 'vitest';
import { petOut, cycleTargets, mobAvoid, setStyle } from './sim';
import { crushing, glancing, CLASS_TALENTS, RUN, dealtBy, mobScale, TALENTS, canLearn, pointsAt, talent, mods, abilityFigure, rankGain, talentFx, validTalents } from './talents';
import { type ClassId, CLASSES, kitOf, ratingFor, stylesOf, type Item } from './loot';
import { ARPG, ATTACKERS, CAST, spellOf, TWIN, RANK, pace, rankLevels, ranksAt, CLASS_ABILITIES, CHANNELS, ABILITY_SCALE, ABILITIES, ABILITY_IDS, AUTO, CHARGE, DEFENCE, ENEMIES, GCD, MOUNT_LEVEL, RAGE, STYLE_LEVEL, SWING, THUNDERCLAP, WEAPON_TYPES, DEMON_IDS, demonLevel, type AbilityId, type EnemyType, CLASS_CORE, PASSIVES } from './tuning';
import type { Enemy, GameEvent, State } from './types';
import { lv, newGame, O, arena, run, secs, sure, at, press, defencePct } from './testkit';

describe('combat', () => {
  it('left alone, the warrior never moves; he attacks by himself only once an enemy fighting him is in reach, or attacks him', () => {
    const s = arena(['brute', 0, -5]); s.enemies[0].state = 'stunned'; s.enemies[0].t = 99;
    const { events, s: after } = run(s, secs(2));
    expect(after.player.pos).toEqual(O);
    expect(events.some(e => e.type === 'swing')).toBe(false);
    // One comes up to him: auto attack starts.
    const c = sure(arena(['goblin', 0, -4])); c.enemies[0].cd = 99; c.enemies[0].hp = 999;
    const cr = run(c, secs(3));
    expect(cr.s.player.pos).toEqual(O);
    expect(cr.events.some(e => e.type === 'autoOn')).toBe(true); expect(cr.events.some(e => e.type === 'swing')).toBe(true);
    // An archer shoots at him: auto attack is on, at the archer.
    const a = arena(['archer', 0, -8]); a.enemies[0].cd = 0;
    const ar = run(a, secs(3));
    expect(ar.s.player.auto).toBe(true); expect(ar.s.player.target).toBe(1);
  });

  it('Attack starts auto attack on the nearest enemy: a swing on its timer while it is in reach, and none out of reach', () => {
    const s = sure(arena(['brute', 0, -1.6])); s.enemies[0].hp = 9999; s.enemies[0].cd = 99;
    const r = run(s, secs(AUTO.shield.speed * ARPG.swing * 3 - 0.1), k => ({ strike: k === 0 }));
    expect(r.s.player.auto).toBe(true); expect(r.s.player.target).toBe(1);
    expect(r.events.filter(e => e.type === 'swing')).toHaveLength(3); // (three swings on its timer)
    expect(r.events.filter(e => e.type === 'hit').map(e => (e as { damage: number }).damage)[0]).toBe(Math.round(AUTO.shield.damage * dealtBy(s.level - 3, s.level)));
    // Out of reach: no swings, though auto attack stays on.
    const e = r.s.enemies[0]; e.pos = { x: O.x, z: O.z - 6 }; e.state = 'stunned'; e.t = 99;
    const away = run(r.s, secs(4));
    expect(away.events.some(x => x.type === 'swing')).toBe(false); expect(away.s.player.auto).toBe(true);
  });

  it('a hard killing blow throws a light mob a few metres, the way it was struck, and it lies where it lands; a boss stays put', () => {
    const fell = (type: EnemyType) => {
      const s = sure(arena([type, 0, -1.6])), e = s.enemies[0]; e.hp = 1; e.cd = 99; s.level = e.level = 60; s.player.rage = 100;
      let r = run(s, 1, press('heroic')), n = 0;
      while (r.s.enemies[0]?.state !== 'dead' && n++ < secs(6)) r = run(r.s, 1, { strike: true });
      return run(r.s, secs(2)).s.enemies[0];
    };
    const g = fell('goblin'), from = { x: O.x, z: O.z - 1.6 }, far = Math.hypot(g.pos.x - from.x, g.pos.z - from.z);
    expect(g.thrown).toBeDefined(); expect(far).toBeGreaterThan(2); expect(far).toBeLessThan(7); expect(g.pos.z).toBeLessThan(from.z);
    expect(Math.hypot(g.knock.x, g.knock.z)).toBeLessThan(0.1);
    expect(fell('chieftain').thrown).toBeUndefined();
  });

  it('tapping an enemy makes it your target and turns auto attack on at it', () => {
    const s = sure(arena(['goblin', 0, -1.4], ['goblin', 1.1, -1.1])); s.enemies.forEach(e => { e.cd = 99; e.hp = 999; });
    let r = run(s, secs(0.5), k => ({ strike: k === 0 }));
    expect(r.s.player.target).toBe(1);
    r = run(r.s, secs(2), k => ({ target: k === 0 ? 2 : null }));
    expect(r.s.player.target).toBe(2); expect(r.s.player.auto).toBe(true);
    expect(r.events.some(e => e.type === 'hit' && e.id === 2)).toBe(true);
  });

  it('the next and previous target buttons go round the pack you are fighting, left to right on screen, and back to the first', () => {
    // Four goblins round you (screen up is -z): ahead-left, ahead, ahead-right, and one behind; a fifth asleep further off.
    const s = sure(arena(['goblin', -3, -3], ['goblin', 0, -4], ['goblin', 3, -3], ['goblin', 0, 4.4], ['goblin', 8, 0]));
    s.enemies.forEach(e => { e.cd = 99; e.hp = 9999; e.pos = { ...e.home }; }); s.enemies[4].state = 'idle';
    expect(cycleTargets(s).map(e => e.id)).toEqual([1, 2, 3, 4]); // (left to right ahead, then the one behind: the sleeper isn't in it)
    const press = (st: State, cycle: 1 | -1) => { st.enemies[4].state = 'idle'; return run(st, 1, { cycle }).s; }; // (kept asleep)
    let t = press(s, 1);
    expect(t.player.target).toBe(2); expect(t.player.auto).toBe(true); // (none yet: the nearest)
    const seen: number[] = [];
    for (let k = 0; k < 4; k++) { t = press(t, 1); seen.push(t.player.target!); }
    expect(seen).toEqual([3, 4, 1, 2]); // (each once, then round again)
    t = press(t, -1); expect(t.player.target).toBe(1);
    t = press(t, -1); expect(t.player.target).toBe(4);
    // Nobody fighting you: the sleeping ones near enough are in it.
    const calm = sure(arena(['goblin', -3, -3], ['goblin', 3, -3], ['goblin', 30, 0]));
    calm.enemies.forEach(e => { e.state = 'idle'; e.cd = 99; });
    expect(cycleTargets(calm).map(e => e.id)).toEqual([1, 2]);
  });

  it('with the target dead, auto attack turns on the next enemy fighting you, or stops', () => {
    const s = sure(arena(['goblin', 0, -1.4], ['goblin', 1.2, -1.2])); s.enemies.forEach(e => { e.cd = 99; }); s.enemies[0].hp = 1; s.enemies[1].hp = 9999;
    const r = run(s, secs(1), k => ({ strike: k === 0 }));
    expect(r.s.enemies[0].hp).toBeLessThanOrEqual(0); expect(r.s.player.target).toBe(2); expect(r.s.player.auto).toBe(true);
    const lone = sure(arena(['goblin', 0, -1.4])); lone.enemies[0].hp = 1;
    expect(run(lone, secs(1), k => ({ strike: k === 0 })).s.player.auto).toBe(false);
  });

  it('a hit never breaks off a wind-up (Last Stand: quick swings would hold every mob still), a goblin\'s or a brute\'s', () => {
    let s = sure(arena(['goblin', 0, -1.4])); s.enemies[0].state = 'windup'; s.enemies[0].t = 0.6; s.enemies[0].hp = 999;
    s = run(s, secs(SWING.windup + 0.02), k => ({ strike: k === 0 })).s;
    expect(s.enemies[0].state).toBe('windup');
    s = sure(arena(['brute', 0, -1.6])); s.enemies[0].state = 'windup'; s.enemies[0].t = 0.6; s.enemies[0].hp = 999;
    s = run(s, secs(SWING.windup + 0.02), k => ({ strike: k === 0 })).s;
    expect(s.enemies[0].state).toBe('windup');
  });

  it('only so many enemies attack at once (ATTACKERS); the rest wait their turn', () => {
    const s = arena(...[0, 1, -1, 2, -2, 3, -3, 4, -4].map(x => ['goblin', x, -3] as [EnemyType, number, number]));
    let r = run(s, 1).s, most = 0;
    expect(r.enemies.filter(e => e.token)).toHaveLength(ATTACKERS);
    for (let n = 0; n < 120; n++) { r = run(r, 1).s; most = Math.max(most, r.enemies.filter(e => e.token).length); }
    expect(most).toBeLessThanOrEqual(ATTACKERS);
  });
});

describe('the hit table', () => {
  it('as Classic WoW\'s: you miss and enemies dodge, more the higher their level above yours; armed ones parry too; well below you, rarely', () => {
    const e = (type: EnemyType, level: number) => ({ type, level } as Enemy), me = (level: number, cls: ClassId = 'knight') => ({ level, cls, fx: {} });
    expect(mobAvoid(e('wolf', 5), me(5))).toEqual({ miss: 0.05, dodge: 0.05, parry: 0 });
    expect(mobAvoid(e('goblin', 5), me(5)).parry).toBeCloseTo(0.05);
    const up3 = mobAvoid(e('goblin', 8), me(5)); expect(up3.miss).toBeCloseTo(0.08); expect(up3.dodge).toBeCloseTo(0.065); expect(up3.parry).toBeCloseTo(0.14); // (a level-63 boss to a 60)
    expect(mobAvoid(e('goblin', 9), me(5)).miss).toBeCloseTo(0.1);
    expect(mobAvoid(e('wolf', 1), me(5)).dodge).toBeCloseTo(DEFENCE.mobMin); // (even well below you, now and then)
    // Spells: resisted 4%, 5%, 6%, then 17%, 28%; never dodged or parried. Arrows can be dodged, not parried.
    expect([0, 1, 2, 3, 4].map(g => +mobAvoid(e('goblin', 5 + g), me(5, 'mage')).miss.toFixed(3))).toEqual([0.04, 0.05, 0.06, 0.17, 0.28]);
    expect(mobAvoid(e('goblin', 8), me(5, 'mage')).dodge).toBe(0);
    expect(mobAvoid(e('goblin', 8), me(5, 'archer')).parry).toBe(0);
    // Glancing blows: 10% even (about 95% of the hit), 40% three above (about 65%); crushing blows from three above.
    const g0 = glancing(0), g3 = glancing(3);
    expect(g0.chance).toBeCloseTo(0.1); expect((g0.lo + g0.hi) / 2).toBeCloseTo(0.95);
    expect(g3.chance).toBeCloseTo(0.4); expect((g3.lo + g3.hi) / 2).toBeCloseTo(0.65);
    expect(glancing(-1).chance).toBeCloseTo(0);
    expect(crushing(2)).toBe(0); expect(crushing(3)).toBeCloseTo(0.15); expect(crushing(4)).toBeCloseTo(0.25);
    // Over many swings at a same-level goblin (armed): dodges and parries both turn up; a wolf only dodges.
    const tally = (type: EnemyType) => {
      const s = arena([type, 0, -1.4]); s.fx = { dodge: -1, parry: -1, block: -1 }; s.enemies[0].hp = 99999; s.enemies[0].maxHp = 99999; s.enemies[0].cd = 99;
      const r = run(s, secs(160), k => ({ strike: k === 0 }));
      return { dodge: r.events.filter(x => x.type === 'miss' && x.how === 'dodge').length, parry: r.events.filter(x => x.type === 'miss' && x.how === 'parry').length, swings: r.events.filter(x => x.type === 'swing').length };
    };
    const g = tally('goblin'), w = tally('wolf');
    expect(g.dodge).toBeGreaterThan(0); expect(g.parry).toBeGreaterThan(0); expect(w.parry).toBe(0);
    expect(g.dodge / g.swings).toBeLessThan(0.15);
  });

  it('you dodge (more with Agility), parry (by style) and block (with a shield, stopping most of the hit)', () => {
    const s = arena(); expect(mods(s).dodge).toBeCloseTo(DEFENCE.dodge); expect(mods(s).parry).toBeCloseTo(DEFENCE.parry.shield); expect(mods(s).blockChance).toBeGreaterThan(0);
    // One blow, over many seeds; each chance pushed to its cap (30% for dodge and parry, 50% for block).
    const hit = (fx: object, seed: number) => { const t = arena(['goblin', 0, -1.3]); t.seed = Math.imul(seed, 0x9e3779b9); t.fx = { dodge: -1, parry: -1, block: -1, ...fx }; const e = t.enemies[0]; e.state = 'windup'; e.t = 0.05; return run(t, 10); };
    const seeds = Array.from({ length: 80 }, (_, k) => k + 1);
    const share = (fx: object, type: GameEvent['type']) => seeds.map(k => hit(fx, k)).filter(r => r.events.some(e => e.type === type));
    const d = share({ dodge: 2 }, 'dodge'); expect(d.length / 80).toBeGreaterThan(0.15); expect(d.length / 80).toBeLessThan(0.45); expect(d.every(r => r.s.player.hp === 100)).toBe(true);
    const p = share({ parry: 2 }, 'parry'); expect(p.length / 80).toBeGreaterThan(0.15); expect(p.every(r => r.s.player.hp === 100)).toBe(true);
    const b = share({ block: 2 }, 'blocked'); expect(b.length / 80).toBeGreaterThan(0.3); expect(b.length / 80).toBeLessThan(0.7);
    const gob = ENEMIES.goblin.damage * mobScale(1).damage; // (a level-1 goblin: Run I's gentler)
    expect(100 - b[0].s.player.hp).toBe(Math.round(gob * defencePct(b[0].s) * (1 - DEFENCE.blockReduce)));
    const full = hit({}, 1); expect(100 - full.s.player.hp).toBe(Math.round(gob * defencePct(full.s)));
    // Only a shield blocks.
    const two = arena(); two.kit = kitOf({ two: { id: 1, kind: 'two', name: 'x', level: 1, weapon: 'axe', damage: 10, suffixes: [], stats: {} } }); two.level = 12; setStyle(two, 'two');
    expect(mods(two).blockChance).toBe(0); expect(mods(two).parry).toBeLessThan(mods(arena()).parry); // (the shield parries most: two-handed is the riskier style)
  });
});

describe('abilities', () => {
  it('learned by level, as WoW orders them: Charge 1, Heroic Strike 2, Rend 4, Thunder Clap 6, Cleave 8, Overpower 12, Sunder Armor 14, Pummel 26, Execute 34; the horse at 40', () => {
    expect(Object.fromEntries([...ABILITY_IDS, 'sunder' as const].map(k => [k, ABILITIES[k].level]))).toEqual({ heroic: 2, charge: 1, cleave: 8, rend: 4, sunder: 14, overpower: 12, thunderclap: 6, execute: 34, pummel: 26 });
    const s = at(ABILITIES.heroic.level - 1, ['goblin', 0, -1.4]); s.player.rage = 100;
    expect(run(s, 5, press('heroic')).events.some(e => e.type === 'ability')).toBe(false);
    expect(run(at(ABILITIES.heroic.level, ['goblin', 0, -1.4]), 1, k => ({ ability: k === 0 ? 'heroic' : null })).events.some(e => e.type === 'noRage')).toBe(true); // (no rage)
    const h = at(ABILITIES.heroic.level, ['goblin', 0, -1.4]); h.player.rage = 100;
    const r = run(h, 1, press('heroic'));
    expect(r.events.some(e => e.type === 'ability' && e.id === 'heroic')).toBe(true); // (straight away)
    expect(mods(at(19)).riding).toBe(false); expect(mods(at(MOUNT_LEVEL)).riding).toBe(true);
    // Training (Steve, 2026-12-17): an ability past level 1 only once trained; riding only once bought.
    const u = at(ABILITIES.thunderclap.level); u.trained = [];
    expect(mods(u).knows('heroic')).toBe(ABILITIES.heroic.level <= 1);
    expect(mods(u).knows('thunderclap')).toBe(false);
    u.trained = ['thunderclap']; expect(mods(u).knows('thunderclap')).toBe(true);
    // Passives too (Steve 2026-12-21: "nothing auto acquired"): Sunder Armor, Tame Beast, Searing Totem once bought.
    const sv = at(ABILITIES.sunder.level); sv.trained = []; expect(mods(sv).knows('sunder')).toBe(false);
    sv.trained = ['sunder']; expect(mods(sv).knows('sunder')).toBe(true);
    const sh = { ...at(ABILITIES.searing.level), cls: 'shaman' as const, trained: [] as AbilityId[] }; expect(petOut(sh)).toBe(false);
    sh.trained = ['searing']; expect(petOut(sh)).toBe(true);
    const nr = at(MOUNT_LEVEL); nr.rides = false; expect(mods(nr).riding).toBe(false);
    nr.rides = true; expect(mods(nr).riding).toBe(true);
    expect(newGame(1, 7, { level: 12, xp: 0, trained: ['thunderclap'], rides: false }).trained).toEqual(['thunderclap']);
  });

  it('ranks (Steve 2026-12-18): a new one every RANK.every levels; the rank carries the growth (each hits as halfway to the next), so one untrained falls behind', () => {
    expect(rankLevels('heroic')).toEqual([2, 8, 16, 24, 32, 40, 48, 56]); // (Rend's 4, 12, 20 …, so something every two levels: Steve 2026-12-19)
    expect(rankLevels('rend')).toEqual([4, 12, 20, 28, 36, 44, 52, 60]); expect(rankLevels('sinister')).toEqual(rankLevels('heroic')); expect(rankLevels('ignite')).toEqual(rankLevels('rend'));
    // Every skill and rank to train comes at an even level (Steve 2026-12-18), those learnt at level 1 too.
    expect(rankLevels('charge')).toEqual([1, 10, 18, 26, 34, 42, 50, 58]);
    for (const id of Object.keys(ABILITIES) as AbilityId[]) for (const l of rankLevels(id)) if (l > 1) expect(l % 2, `${id} at ${l}`).toBe(0);
    for (const l of [...Object.values(STYLE_LEVEL), ...DEMON_IDS.map(demonLevel), MOUNT_LEVEL]) if (l > 1) expect(l % 2).toBe(0);
    expect(rankLevels('trap')).toEqual([ABILITIES.trap.level]); expect(rankLevels('psychicscream')).toHaveLength(1); expect(rankLevels('sunder')).toHaveLength(1);
    expect(ranksAt('heroic', 30)).toBe(4); expect(ranksAt('execute', ABILITIES.execute.level - 1)).toBe(0);
    // Every class has something new to train every two levels from 2 to 60 (Steve 2026-12-19), its moves in WoW's order.
    for (const [c, ids] of Object.entries(CLASS_ABILITIES)) {
      const at = new Set([...ids, ...PASSIVES[c as keyof typeof PASSIVES]].flatMap(id => rankLevels(id)));
      for (let l = 2; l <= 60; l += 2) expect(at.has(l), `${c} ${l}`).toBe(true);
    }
    const s = at(30); s.ranks = {}; s.trained = [...CLASS_ABILITIES.knight];
    expect(mods(s).rank('heroic')).toBeLessThan(0.6); // (rank 1 of 4 open: hits as at level 6)
    expect(mods(s).rank('heroic')).toBeCloseTo(Math.pow(RUN.hp, (pace(6) - pace(30)) / 6));
    s.ranks = { heroic: 4 }; expect(mods(s).rank('heroic')).toBeCloseTo(Math.pow(RUN.hp, (pace(28) - pace(30)) / 6)); // (the newest rank: as at level 28)
    s.ranks = { heroic: 3 }; expect(mods(s).rank('heroic')).toBeCloseTo(Math.pow(RUN.hp, (pace(20) - pace(30)) / 6));
    // A new rank is a clear step up: about a third more.
    expect(Math.pow(RUN.hp, (pace(32) - pace(24)) / 6)).toBeGreaterThan(1.25);
    // The trainer shows it as gear comparisons do (Steve 2026-12-18): what a rank adds to the one before, at any level.
    expect(rankGain('heroic', 4)).toBeCloseTo(mods({ ...s, ranks: { heroic: 4 } }).rank('heroic') / mods({ ...s, ranks: { heroic: 3 } }).rank('heroic') - 1);
    expect(rankGain('heroic', 4)).toBeGreaterThan(0.25); expect(rankGain('heroic', 1)).toBe(0); expect(rankGain('trap', 2)).toBe(0);
    // And in numbers, with your gear as it stands (Steve 2026-12-18): every ranked move deals some, each rank more.
    for (const id of CLASS_ABILITIES.knight) if (rankLevels(id).length > 1) expect(abilityFigure(s, id, 2)!.amount, id).toBeGreaterThan(abilityFigure(s, id, 1)!.amount);
    // Ranks lengthen Charge's stun and Thunder Clap's slow, and Charge gives more rage (Steve 2026-12-18, as WoW's).
    expect(mods({ ...s, ranks: { charge: 3 } }).chargeStun).toBeCloseTo(CHARGE.stun + 2 * RANK.extra.stun);
    expect(mods({ ...s, ranks: { thunderclap: 2 } }).clapSlow).toBe(ABILITIES.thunderclap.slow + RANK.extra.slow);
    expect(mods({ ...s, ranks: { charge: 2 } }).chargeGain).toBe(-ABILITIES.charge.rage + RANK.extra.gain); expect(mods({ ...s, ranks: undefined }).chargeStun).toBe(CHARGE.stun);
    // A rank's figure is its own, as WoW's tooltips: the same at any level (Steve 2026-12-18: "just show what WoW shows").
    expect(abilityFigure(at(50), 'heroic', 3)).toEqual(abilityFigure(s, 'heroic', 3));
    expect(abilityFigure(s, 'rend', 1)!.over).toBe(ABILITIES.rend.ticks * ABILITIES.rend.every); expect(abilityFigure(s, 'trap')).toBeNull();
    s.ranks = undefined; expect(mods(s).rank('heroic')).toBe(1); // (none given: as before ranks)
    // A twin class's move answers for its own ranks: the Rogue's Sinister Strike for Heroic Strike.
    const r = at(30); r.cls = 'rogue'; r.ranks = { sinister: 4 }; expect(mods(r).rank('heroic')).toBeCloseTo(Math.pow(RUN.hp, (pace(28) - pace(30)) / 6)); r.ranks = {}; expect(mods(r).rank('heroic')).toBeLessThan(1);
    // Heroic Strike's extra lands held back while untrained.
    const hit = (ranks: State['ranks']) => { const h = sure(at(30, ['brute', 0, -1.6])); h.ranks = ranks; h.enemies[0].hp = 99999; h.enemies[0].cd = 99; h.player.rage = 100;
      const ev = run(h, secs(0.5), k => ({ strike: k === 0, ability: k === 0 ? 'heroic' : null })).events.find(e => e.type === 'hit' && e.kind === 'heroic'); return ev && ev.type === 'hit' ? ev.damage : 0; };
    expect(hit({ heroic: 1 })).toBeLessThan(hit({ heroic: 4 }));
  });

  it('Heroic Strike: a blow of its own at once (more damage), paid when used, on the global cooldown; it gives no rage', () => {
    const s = sure(at(4, ['brute', 0, -1.6])); s.enemies[0].hp = 9999; s.enemies[0].cd = 99; s.player.rage = 50; s.player.swingT = 9;
    const r = run(s, secs(0.5), k => ({ strike: k === 0, ability: k === 0 ? 'heroic' : null }));
    const hit = r.events.find(e => e.type === 'hit') as { damage: number; kind: string };
    expect(hit.kind).toBe('heroic');
    expect(hit.damage).toBe(Math.round((AUTO.shield.damage + 43 * ABILITY_SCALE.shield * ABILITIES.heroic.bonus) * dealtBy(s.level - 3, s.level) * mods(s).out));
    expect(r.s.player.rage).toBeCloseTo(50 - ABILITIES.heroic.rage);
    // Out of reach, nothing (and nothing paid).
    const far = sure(at(4, ['brute', 0, -9])); far.player.rage = 50;
    const f = run(far, 5, k => ({ ability: k === 0 ? 'heroic' : null }));
    expect(f.s.player.rage).toBe(50); expect(f.events.some(e => e.type === 'noRage')).toBe(true);
    // A plain swing gives rage.
    const p = sure(at(4, ['brute', 0, -1.6])); p.enemies[0].hp = 9999; p.enemies[0].cd = 99;
    expect(run(p, secs(0.5), k => ({ strike: k === 0 })).s.player.rage).toBeCloseTo(RAGE.swing * AUTO.shield.speed * ARPG.swing);
  });

  it('Cleave: a blow that hits several (more with Improved Cleave)', () => {
    const make = (cleave = 0) => { const s = sure(at(ABILITIES.cleave.level, ['goblin', 0, -1.3], ['goblin', 1, -1], ['goblin', -1, -1], ['goblin', 0.6, -1.5], ['goblin', -0.6, -1.5], ['goblin', 0, -1.8])); s.enemies.forEach(e => { e.hp = 999; e.cd = 99; }); s.player.rage = 50; if (cleave) s.fx = { ...s.fx, ...talentFx({ cleave }) }; return s; };
    const hits = (s: State) => run(s, secs(0.5), k => ({ strike: k === 0, ability: k === 0 ? 'cleave' : null })).events.filter(e => e.type === 'hit' && e.kind === 'cleave').length;
    expect(hits(make())).toBe(ABILITIES.cleave.targets); expect(hits(make(1))).toBe(ABILITIES.cleave.targets + 1);
  });

  it('the global cooldown (Steve 2026-12-25): a press while it runs goes off as it ends, and an interrupt never waits', () => {
    const s = sure(at(lv(18), ['brute', 0, -1.6])); s.enemies[0].hp = 9999; s.enemies[0].cd = 99; s.player.rage = 100; s.player.overpowerT = 1;
    const r = run(s, 2, press('rend'));
    expect(r.s.player.gcd).toBeGreaterThan(GCD - 0.1); r.s.enemies[0].cd = 99;
    const early = run(r.s, secs(0.5), press('overpower')); early.s.enemies[0].cd = 99;
    expect(early.events.some(e => e.type === 'overpower' || e.type === 'noRage')).toBe(false);
    const on = run(early.s, secs(GCD)); expect(on.events.some(e => e.type === 'overpower')).toBe(true);
    // (The fight over before it's done: it doesn't start another.)
    const gone = structuredClone(early.s); gone.enemies[0].state = 'idle'; gone.player.auto = false; gone.player.gcd = 0; gone.player.press = { id: 'rend', t: 1, fight: true };
    const still = run(gone, 1); expect(still.s.player.press).toBeUndefined(); expect(still.events.some(e => e.type === 'ability')).toBe(false);
    const kick = sure(at(lv(18), ['goblin', 0, -1.6])), foe = kick.enemies[0]; kick.player.gcd = 1; kick.player.rage = 100; kick.player.target = foe.id; kick.player.auto = true; foe.hp = 9999; foe.state = 'windup'; foe.t = 1; foe.castT = 2;
    const cut = run(kick, 1, press('pummel')); expect(cut.events.some(e => e.type === 'ability' && e.id === 'pummel')).toBe(true); expect(cut.s.player.gcd).toBeLessThan(1);
  });

  it('Rend: a bleed, three ticks three seconds apart', () => {
    const s = sure(at(lv(8), ['brute', 0, -1.6])); s.enemies[0].hp = 9999; s.enemies[0].maxHp = 9999; s.enemies[0].cd = 99; s.player.rage = 50;
    const first = run(s, 2, press('rend'));
    expect(first.s.player.rage).toBeCloseTo(50 - ABILITIES.rend.rage);
    const r = run(first.s, secs(7));
    expect([...first.events, ...r.events].filter(e => e.type === 'hit' && e.kind === 'bleed')).toHaveLength(ABILITIES.rend.ticks);
  });

  it('Sunder Armor (a passive): Heroic Strike makes its target take more from everything for a while', () => {
    const s = sure(at(ABILITIES.sunder.level, ['brute', 0, -1.6])); s.enemies[0].hp = 99999; s.enemies[0].maxHp = 99999; s.enemies[0].cd = 99; s.player.rage = 50;
    const r = run(s, secs(2.5), press('heroic'));
    expect(r.events.some(e => e.type === 'sunder')).toBe(true);
    expect(r.s.enemies[0].sunderT).toBeGreaterThan(ABILITIES.sunder.time - 3);
    const before = sure(at(ABILITIES.sunder.level - 1, ['brute', 0, -1.6])); before.enemies[0].hp = 99999; before.enemies[0].cd = 99; before.player.rage = 50;
    expect(run(before, secs(2.5), press('heroic')).events.some(e => e.type === 'sunder')).toBe(false);
    // A swing on it hits harder by the bonus.
    const hitOn = (sundered: boolean) => { const t = sure(at(1, ['brute', 0, -1.6])); t.enemies[0].hp = 99999; t.enemies[0].cd = 99; t.enemies[0].sunderT = sundered ? 10 : 0; return (run(t, secs(0.4), k => ({ strike: k === 0 })).events.find(e => e.type === 'hit') as { damage: number }).damage; };
    expect(hitOn(true)).toBe(Math.round(hitOn(false) * (1 + ABILITIES.sunder.bonus)));
    expect(run(r.s, secs(ABILITIES.sunder.time)).s.enemies[0].sunderT).toBe(0);
  });

  it('Thunder Clap: damage to everything near you and slowed attacks; a short cooldown', () => {
    const s = sure(at(ABILITIES.thunderclap.level, ['goblin', 0, -2], ['brute', 3, 1], ['goblin', 0, 8])); s.enemies.forEach(e => { e.hp = 999; e.cd = 99; }); s.player.rage = 60; s.player.swingT = 9;
    const r = run(s, secs(THUNDERCLAP.windup + 0.1), press('thunderclap'));
    expect(r.events.filter(e => e.type === 'hit' && e.kind === 'clap')).toHaveLength(2);
    expect(r.s.enemies[0].slow).toBeGreaterThan(5); expect(r.s.enemies[2].slow).toBe(0);
    expect(r.s.player.rage).toBeCloseTo(60 - ABILITIES.thunderclap.rage);
    expect(r.s.player.clapCd).toBeGreaterThan(0);
  });

  it('Overpower: ready once your target dodges or parries, can\'t be dodged, keeps until used', () => {
    const s = sure(at(ABILITIES.overpower.level, ['minion', 0, -1.5])); s.enemies[0].hp = 999; s.enemies[0].cd = 99; s.player.rage = 50;
    expect(run(s, 3, press('overpower')).events.some(e => e.type === 'overpower')).toBe(false);
    s.player.overpowerT = 1;
    const r = run(s, secs(0.5), press('overpower'));
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'overpower')).toBe(true);
    expect(r.s.player.overpowerT).toBe(0);
    // A dodge readies it (once you know it), and it waits.
    const d = arena(['wolf', 0, -1.4]); d.level = lv(14); d.enemies[0].level = lv(30); d.enemies[0].hp = 99999; d.enemies[0].cd = 99;
    const dr = run(d, secs(30), k => ({ strike: k === 0 }));
    expect(dr.events.some(e => e.type === 'overpowerReady')).toBe(true);
    expect(dr.s.player.overpowerT).toBe(1);
    // Out of the fight (nothing left fighting you), it goes.
    dr.s.enemies = [];
    expect(run(dr.s, 2, () => ({})).s.player.overpowerT).toBe(0);
  });

  it('Execute: only on a target under 20% health, for a heavy blow', () => {
    const s = sure(at(ABILITIES.execute.level, ['brute', 0, -1.6])); s.enemies[0].hp = 999; s.enemies[0].maxHp = 999; s.enemies[0].cd = 99; s.player.rage = 50;
    expect(run(s, 3, press('execute')).events.some(e => e.type === 'hit')).toBe(false);
    s.enemies[0].hp = 150;
    const r = run(s, secs(0.5), press('execute'));
    expect(r.events.some(e => e.type === 'hit' && e.kind === 'execute')).toBe(true);
  });

  it('Charge rushes an enemy (however close), stuns everyone near the impact, gives rage and goes on cooldown', () => {
    const s = sure(at(4, ['minion', 0, -6], ['minion', 1, -6.6], ['minion', 4, 6])); s.enemies.forEach(e => { e.hp = 999; e.cd = 99; });
    const { s: after, events } = run(s, secs(0.6), press('charge'));
    expect(events.filter(x => x.type === 'hit' && x.kind === 'charge')).toHaveLength(2);
    expect(after.enemies.filter(e => e.state === 'stunned')).toHaveLength(2);
    expect(after.player.pos.z).toBeLessThan(O.z - 4.5);
    expect(after.player.rage).toBeGreaterThanOrEqual(ABILITIES.heroic.rage); // (costs none, gives enough for a Heroic Strike)
    expect(after.player.chargeCd).toBeGreaterThan(CHARGE.cooldown - 1);
    expect(after.player.auto).toBe(true);
    const near = at(4, ['minion', 0, -1.5]);
    expect(run(near, 3, press('charge')).events.some(x => x.type === 'charge')).toBe(true);
  });
});

describe('rage', () => {
  it('your swings give rage, and so does being hit; it never drains', () => {
    const s = sure(at(4, ['brute', 0, -1.6])); s.enemies[0].hp = 9999; s.enemies[0].cd = 99;
    expect(run(s, secs(0.4), k => ({ strike: k === 0 })).s.player.rage).toBeCloseTo(RAGE.swing * AUTO.shield.speed * ARPG.swing);
    const h = at(4, ['goblin', 0, -1.2]); h.fx = { dodge: -1, parry: -1, block: -1 }; h.enemies[0].cd = 0; h.enemies[0].token = true; h.enemies[0].hp = 9999; // (a kill would heal him)
    const hr = run(h, secs(1.5));
    expect(hr.s.player.hp).toBeLessThan(100);
    expect(hr.s.player.rage).toBeGreaterThanOrEqual(RAGE.taken * (100 - hr.s.player.hp) / 100 - 0.01); // (and he hits back, which gives more)
    const k = arena(); k.player.rage = 50;
    expect(run(k, secs(60)).s.player.rage).toBe(50);
  });

  it('Battle Fury adds damage only at half rage or more', () => {
    const s = arena(); s.fx = talentFx({ battleFury: 3 });
    s.player.rage = 49; const low = mods(s).out;
    s.player.rage = 50; expect(mods(s).out).toBeCloseTo(low * 1.15);
  });
});

describe('talents', () => {
  it('a point every level from 10, as WoW\'s (51 by 60); rows of three, each opening after 5 points per row above (so a row opens all at once)', () => {
    expect(TALENTS.every(x => TALENTS.filter(y => y.tier === x.tier).length === 3)).toBe(true);
    expect(TALENTS.every(x => !x.level)).toBe(true); // (nothing on a row waits for a level of its own)
    expect(pointsAt(9)).toBe(0); expect(pointsAt(10)).toBe(1); expect(pointsAt(11)).toBe(2); expect(pointsAt(60)).toBe(51);
    expect(canLearn({}, 9, 'cruelty')).toBe(false); // no point before level 10
    expect(canLearn({}, 10, 'cruelty')).toBe(true); // the first at level 10
    expect(canLearn({ cruelty: 4 }, 20, 'flurry')).toBe(false); // row 2 needs 5 points above
    expect(canLearn({ cruelty: 2, toughness: 3 }, 20, 'flurry')).toBe(true); // (any of the rows above count)
    expect(canLearn({ cruelty: 2, toughness: 3 }, 14, 'flurry')).toBe(false); // (only five points by level 14)
    expect(talent('cleave')!.max).toBe(3);
    // Every class: with the points above spent on anything, the whole row can be learned (Steve 2026-12-23).
    for (const [cls, tree] of Object.entries(CLASS_TALENTS) as [ClassId, typeof TALENTS][]) for (let tier = 0; tier < 6; tier++) for (const skip of [0, 1, 2]) {
      const t: Record<string, number> = {}; let left = tier * 5;
      for (const x of tree.filter(x => x.tier < tier).sort((a, b) => (a.col === skip ? 1 : 0) - (b.col === skip ? 1 : 0))) { const n = Math.min(left, x.max); if (n) t[x.id] = n; left -= n; }
      expect(tree.filter(x => x.tier === tier && canLearn(t, 60, x.id, cls)).length, `${cls} row ${tier + 1}`).toBe(3);
    }
    expect(canLearn({ cruelty: 5 }, 40, 'cruelty')).toBe(false);
    expect(validTalents({ cruelty: 2, whirlwind: 1 }, 24)).toEqual({ cruelty: 2 }); // (talents that went are given back)
  });

  it('there are more ranks than points, so the tree is a choice', () => {
    expect(TALENTS.reduce((a, t) => a + t.max, 0)).toBeGreaterThan(pointsAt(60));
  });

  it('talents do what they say', () => {
    const fx = talentFx({ toughness: 5, cruelty: 3 });
    expect(fx.hp).toBe(40); expect(fx.crit).toBeCloseTo(0.06);
    const s = newGame(1, 7, { level: 28, xp: 0, talents: { toughness: 5 } });
    expect(s.player.maxHp).toBe(100 + 40 + 53); // (level 28's Stamina)
  });

  it('Shockwave: Charge stuns everything near where you land', () => {
    const s = sure(at(4, ['brute', 0, -6], ['minion', 2.2, -6.5])); s.fx = { ...s.fx, ...talentFx({ shockwave: 1 }) };
    s.enemies[1].cd = 99;
    const r = run(s, secs(0.6), press('charge'));
    expect(r.events.some(e => e.type === 'shock')).toBe(true);
    expect(r.s.enemies[1].state).toBe('stunned');
  });

  it('Sweeping Strikes: Overpower hits everything around you', () => {
    const s = sure(at(lv(14), ['minion', 0, -1.6], ['minion', 0, 1.6])); s.fx = { ...s.fx, ...talentFx({ sweep: 1 }) };
    s.enemies.forEach(e => { e.hp = 999; e.cd = 99; });
    s.player.overpowerT = 1; s.player.rage = 50;
    const r = run(s, secs(0.5), press('overpower'));
    expect(r.events.filter(e => e.type === 'hit' && e.kind === 'overpower')).toHaveLength(2);
  });
});

describe('fighting styles and weapon types', () => {
  const weapon = (kind: 'one' | 'two', w: 'sword' | 'axe' | 'mace' | 'spear' | 'dagger' | 'fist' | 'staff', id = 1): Item => ({ id, kind, name: 'x', level: 1, weapon: w, damage: ratingFor(1), suffixes: [], stats: {} });

  it('two-handed and dual wield deal more and take more than weapon and shield', () => {
    const s = arena(); s.level = 18; s.kit = kitOf({ two: { id: 1, kind: 'two', name: 'x', level: 1, weapon: 'sword', damage: 10, suffixes: [], stats: {} }, off: { id: 2, kind: 'one', name: 'y', level: 1, weapon: 'sword', damage: 10, suffixes: [], stats: {} } });
    const at = (st: 'shield' | 'two' | 'dual') => { setStyle(s, st); const m = mods(s); return { out: m.out, taken: m.taken, parry: m.parry, block: m.blockChance }; };
    const sh = at('shield');
    for (const st of ['two', 'dual'] as const) {
      const x = at(st);
      expect(x.out, st).toBeGreaterThan(sh.out); expect(x.taken, st).toBeGreaterThan(sh.taken);
      expect(x.parry, st).toBeLessThan(sh.parry); expect(x.block, st).toBe(0);
    }
  });

  it('every style and weapon deals the same auto-attack damage over time', () => {
    const base = AUTO.shield.damage / AUTO.shield.speed;
    for (const style of ['shield', 'two', 'dual'] as const) for (const w of ['sword', 'axe', 'mace', 'spear', 'dagger', 'fist', 'staff'] as const) {
      const a = AUTO[style], wt = WEAPON_TYPES[w];
      const dps = a.damage * wt.speed / (a.speed * wt.speed) + (a.off ? a.off / a.speed : 0);
      expect(dps / base, `${style} ${w}`).toBeGreaterThan(0.98); expect(dps / base, `${style} ${w}`).toBeLessThan(1.02);
    }
  });

  it('the style button switches to the next style you have the weapons and the level for', () => {
    const s = arena(); s.kit = kitOf({ two: weapon('two', 'axe'), off: weapon('one', 'mace', 2) });
    expect(run(s, 2, k => ({ swap: k === 0 })).s.style).toBe('shield'); // (level 1: neither yet)
    s.level = STYLE_LEVEL.two;
    let r = run(s, 2, k => ({ swap: k === 0 }));
    expect(r.s.style).toBe('two'); expect(r.events.some(e => e.type === 'swapStyle')).toBe(true);
    r = run(r.s, 2, k => ({ swap: k === 0 })); expect(r.s.style, `${r.s.level} ${JSON.stringify(stylesOf(r.s.kit, r.s.level))}`).toBe('shield'); // (dual wield waits for level 30)
    r.s.level = STYLE_LEVEL.dual;
    r = run(r.s, 2, k => ({ swap: k === 0 })); r = run(r.s, 2, k => ({ swap: k === 0 })); expect(r.s.style).toBe('dual');
    expect(mods(r.s).offTime).toBeGreaterThan(0);
  });

  it('dual wield swings the off hand too, for half', () => {
    const s = at(18, ['brute', 0, -1.6]); s.kit = kitOf({ off: weapon('one', 'sword') }); setStyle(s, 'dual'); sure(s); s.enemies[0].hp = 99999; s.enemies[0].cd = 99;
    const r = run(s, secs(4), k => ({ strike: k === 0 }));
    expect(r.events.filter(e => e.type === 'swing' && e.hand === 'off').length).toBeGreaterThan(1);
  });

  it('a fist weapon\'s hand now and then strikes again at once', () => {
    const again = (w: 'fist' | 'dagger') => { // (how many of 200 first swings another follows before the timer would let it)
      let n = 0;
      for (let k = 0; k < 200; k++) {
        const s = at(18, ['brute', 0, -1.6]); s.kit = kitOf({ main: weapon('one', w) }); setStyle(s, 'shield'); sure(s); s.seed = k * 7919 + 1; s.enemies[0].hp = 99999; s.enemies[0].cd = 99;
        if (run(s, secs(mods(s).swingTime * 0.8), i => ({ strike: i === 0 })).events.filter(e => e.type === 'swing').length > 1) n++;
      }
      return n / 200;
    };
    expect(again('dagger')).toBe(0); const f = again('fist'); expect(f).toBeGreaterThan(0.02); expect(f).toBeLessThan(0.09);
  });

  it('two-handed swings catch a second enemy in reach for half; a spear reaches further', () => {
    const s = at(10, ['goblin', 0, -1.3], ['goblin', 0.9, -1.1]); s.kit = kitOf({ two: weapon('two', 'sword') }); setStyle(s, 'two'); sure(s); s.enemies.forEach(e => { e.hp = 999; e.cd = 99; }); // (sure after the style: it sets the effects afresh)
    expect(run(s, secs(0.4), k => ({ strike: k === 0 })).events.filter(e => e.type === 'hit')).toHaveLength(2);
    expect(mods((() => { const t = at(10); t.kit = kitOf({ two: weapon('two', 'spear') }); setStyle(t, 'two'); return t; })()).reach).toBeGreaterThan(mods(arena()).reach);
  });
});

describe('shots', () => {
  const incoming = (s: State, distance: number) => {
    s.shots.push({ id: 99, kind: 'bolt', mine: false, owner: 1, pos: { x: O.x, z: O.z - distance }, vel: { x: 0, z: 13 }, damage: 8, life: 3, pierce: 0, hit: [] });
    return s;
  };

  it('an arrow that reaches you hurts (unless you dodge it, or block it with a shield: it can\'t be parried)', () => {
    for (let seed = 1; seed < 20; seed++) {
      const s = incoming(arena(['archer', 0, -9]), 3); s.seed = seed; s.fx = { dodge: -1, parry: 2, block: -1 };
      expect(run(s, secs(0.4)).s.player.hp).toBe(100 - 8);
    }
    const blocked = Array.from({ length: 20 }, (_, k) => { const b = incoming(arena(['archer', 0, -9]), 3); b.seed = Math.imul(k + 1, 0x9e3779b9); b.fx = { dodge: -1, parry: -1, block: 2 }; return run(b, secs(0.4)); })
      .filter(r => r.events.some(e => e.type === 'blocked'));
    expect(blocked.length).toBeGreaterThan(3);
    expect(blocked[0].s.player.hp).toBe(100 - Math.round(8 * (1 - DEFENCE.blockReduce)));
  });

  it('archers keep their distance and shoot', () => {
    const s = arena(['archer', 0, -3]);
    s.enemies[0].cd = 0;
    const r = run(s, secs(2.5));
    const a = r.s.enemies[0];
    expect(Math.hypot(a.pos.x - r.s.player.pos.x, a.pos.z - r.s.player.pos.z)).toBeGreaterThan(4);
    expect(r.events.some(e => e.type === 'shot' && e.kind === 'bolt')).toBe(true);
  });

});

describe('enemy spells and interrupts (Steve 2026-12-18, the WoW way)', () => {
  /** A Warrior of level 12 with a bandit mage casting at him from `z` m away (its whole cast still to come). */
  const casting = (z: number) => {
    const s = at(Math.max(ABILITIES.pummel.level, ABILITIES.scatter.level), ['banditmage', 0, z]), e = s.enemies[0];
    e.state = 'windup'; e.t = e.castT = ENEMIES.banditmage.windup * CAST.time; e.hp = 99999; e.cd = 0; s.player.rage = 100; s.player.target = e.id;
    return s;
  };
  it('a caster\'s spell winds up twice its wind-up, in a cast bar (castT), and comes off its cooldown', () => {
    const s = at(12, ['banditmage', 0, -8]), e = s.enemies[0]; e.cd = 0; e.hp = 99999;
    const r = run(s, 2);
    const c = r.s.enemies[0];
    expect(c.state).toBe('windup'); expect(c.castT).toBeCloseTo(ENEMIES.banditmage.windup * CAST.time);
    expect(spellOf('banditmage')).toBe('Fireball'); expect(spellOf('archer')).toBeUndefined(); expect(spellOf('whelp')).toBeUndefined();
  });
  it('a hit only pushes a spell back; Pummel breaks it off and locks the caster out', () => {
    const s = sure(casting(-1.4)), t0 = s.enemies[0].t; s.enemies[0].hp = s.enemies[0].maxHp = 99999;
    const hit = run(s, secs(0.5), { strike: true });
    expect(hit.events.some(e => e.type === 'hit' && e.id === 1)).toBe(true);
    expect(hit.s.enemies[0].state).toBe('windup');
    expect(hit.s.enemies[0].t).toBeGreaterThan(t0 - 0.5); // (pushed back)
    expect(hit.events.some(e => e.type === 'interrupted')).toBe(false);
    hit.s.player.gcd = 0; hit.s.player.action = { kind: 'none' };
    const r = run(hit.s, 1, { ability: 'pummel' });
    expect(r.events).toContainEqual({ type: 'interrupted', id: 1, by: 'pummel' });
    expect(r.s.enemies[0].state).toBe('chase'); expect(r.s.enemies[0].lockT).toBeCloseTo(ABILITIES.pummel.lock, 1);
    expect(r.s.player.rage).toBe(hit.s.player.rage - ABILITIES.pummel.rage);
    // Locked out: it comes in and fights in melee, no spell, till the lock's up.
    const after = run(r.s, secs(ABILITIES.pummel.lock - 0.5));
    expect(after.events.some(e => e.type === 'shot' && !e.mine)).toBe(false);
    expect(after.events.some(e => e.type === 'enemySwing')).toBe(true); // (a blow instead)
  });
  it('the interrupt only while the target casts, and in reach', () => {
    const s = at(ABILITIES.pummel.level, ['banditmage', 0, -1.4]); s.player.rage = 100; s.player.target = 1;
    expect(run(s, 1, { ability: 'pummel' }).events.some(e => e.type === 'noRage')).toBe(true);
    expect(run(casting(-6), 1, { ability: 'pummel' }).events.some(e => e.type === 'interrupted')).toBe(false); // (out of reach)
  });
  it('a twin class\'s: the Rogue\'s Kick, the Hunter\'s Scatter Shot at range', () => {
    const r = casting(-1.4); r.cls = 'rogue';
    expect(run(r, 1, { ability: 'kick' }).events).toContainEqual({ type: 'interrupted', id: 1, by: 'kick' });
    const h = casting(-8); h.cls = 'archer';
    h.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'bow', level: 12, weapon: 'bow', damage: ratingFor(12), suffixes: [], stats: {} } }, 'archer'); setStyle(h, 'shield');
    expect(run(h, 1, { ability: 'scatter' }).events).toContainEqual({ type: 'interrupted', id: 1, by: 'scatter' });
  });
  it('every pop-up, the interrupts too, is free: each goes off on an empty bar (Steve 2026-12-23)', () => {
    for (const cls of CLASSES) for (const id of CLASS_CORE[cls].slice(5)) {
      const base = TWIN[id] ?? id, far = base === 'rapidfire' || base === 'killshot' || base === 'scatter';
      const s = casting(far ? -8 : -1.4), e = s.enemies[0]; s.cls = cls; s.level = 60; s.player.rage = 0;
      if (far) {
        const kind = cls === 'archer' ? 'bow' : 'wand';
        s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: kind, level: 12, weapon: kind, damage: ratingFor(12), suffixes: [], stats: {} } }, cls); setStyle(s, 'shield');
      }
      if (base === 'overpower') s.player.overpowerT = 1;
      if (base === 'rapidfire') s.player.rapidT = 1;
      if (base === 'execute' || base === 'killshot') { e.maxHp = 99999; e.hp = 9999; }
      const ev = run(s, 1, { ability: id }).events;
      expect(ev.some(x => x.type === 'ability' && x.id === id), `${cls} ${id}`).toBe(true);
      expect(ev.some(x => x.type === 'noRage'), `${cls} ${id}`).toBe(false);
    }
  });
  it('a stun breaks a spell off too (no lock)', () => {
    const s = casting(-8);
    const r = run(s, secs(1), { ability: 'charge' });
    expect(r.events.some(e => e.type === 'interrupted' && e.id === 1 && !e.by)).toBe(true);
    expect(r.s.enemies[0].lockT ?? 0).toBe(0);
  });
  it('every class has one interrupt, popping up last, learned at an even level', () => {
    for (const [cls, ids] of Object.entries(CLASS_CORE)) {
      const last = ids[ids.length - 1];
      expect(['pummel', 'scatter'], cls).toContain(TWIN[last] ?? last);
      expect(ABILITIES[last].level % 2, cls).toBe(0);
    }
  });
});

describe('moves for packs (ARPG: Steve 2026-12-20, "do all, as long as classes stay balanced and consistent")', () => {
  type Cls = 'archer' | 'mage' | 'priest' | 'warlock' | 'shaman';
  const ranged = (cls: Cls, level: number, ...placed: [EnemyType, number, number][]) => {
    const s = at(level, ...placed); s.cls = cls;
    s.kit = kitOf({ ranged: { id: 9, kind: 'ranged', name: 'w', level, weapon: cls === 'archer' ? 'bow' : 'wand', damage: ratingFor(level), suffixes: [], stats: {} } }, cls);
    setStyle(s, 'shield'); s.fx = { ...s.fx, expertise: 1, crit: -1 };
    for (const e of s.enemies) { e.hp = 99999; e.maxHp = 99999; e.state = 'stunned'; e.t = 99; }
    s.player.rage = 100; return s;
  };
  const pack: [EnemyType, number, number][] = [['brute', 0, -8], ['goblin', 1, -8.5], ['goblin', -1, -8.5], ['goblin', 0, -9.5], ['goblin', 1.5, -9.5], ['goblin', 0, -20]];
  const bleeding = (s: State) => s.enemies.filter(e => e.bleed > 0).map(e => e.id);

  it('the level-4 DoTs take hold on the nearest two round the target too, one more a rank', () => {
    const r = run(ranged('warlock', 8, ...pack), secs(0.8), press('corruption'));
    expect(bleeding(r.s)).toHaveLength(1 + ARPG.dot.spread);
    const k = sure(at(8, ['brute', 0, -1.6], ['goblin', 1, -2], ['goblin', -1, -2], ['goblin', 0, -3], ['goblin', 1.5, -3]));
    k.enemies.forEach(e => { e.hp = 9999; e.maxHp = 9999; e.cd = 99; }); k.player.rage = 50; k.ranks = { rend: 2 };
    expect(bleeding(run(k, secs(1), press('rend')).s)).toHaveLength(1 + ARPG.dot.spread + 1);
  });
  it('Consecration burns everything on the ground he stands on, and heals him there', () => {
    const k = sure(at(8, ['brute', 0, -1.6], ['goblin', 1, -2], ['goblin', -1, -2], ['goblin', 0, -3], ['goblin', 1.5, -3], ['goblin', 0, -12]));
    k.cls = 'paladin'; k.enemies.forEach(e => { e.hp = 9999; e.maxHp = 9999; e.cd = 99; }); k.player.rage = 50;
    k.player.hp = 50;
    const r = run(k, secs(0.2), press('consecration'));
    expect(new Set(r.events.filter(e => e.type === 'hit' && e.kind === 'bleed').map(e => (e as { id: number }).id)).size).toBe(5);
    expect(r.s.player.hp).toBeGreaterThan(50);
  });
  it('Rain of Fire hits everything near the target; Multi-Shot and its other twins five', () => {
    const big: [EnemyType, number, number][] = [...pack, ['goblin', -1.5, -9.5], ['goblin', 2, -8]];
    const shots = (cls: Cls, id: AbilityId) => run(ranged(cls, 20, ...big), 1, press(id)).events.filter(e => e.type === 'shot' && e.mine).length - run(ranged(cls, 20, ...big), 1).events.filter(e => e.type === 'shot' && e.mine).length;
    expect(shots('warlock', 'rainoffire')).toBe(7);
    expect(shots('priest', 'holynova')).toBe(7);
    for (const [c, id] of [['archer', 'multishot'], ['shaman', 'chainlightning']] as const) expect(shots(c, id), id).toBe(ABILITIES.multishot.targets);
  });
  it('the channelled spells: a tick at a time while you stand, stopped by walking off, an interrupt or a heal, and by nothing else', () => {
    const cast = (cls: Cls, id: AbilityId) => {
      const s = ranged(cls, 30, ['brute', 0, -7]); for (const e of s.enemies) { e.hp = id === 'drainsoul' ? 9000 : 90000; e.maxHp = 90000; e.state = 'stunned'; e.t = 99; }
      s.player.rapidT = 1; s.player.hp = Math.round(s.player.maxHp / 2); return run(s, 1, press(id)).s;
    };
    const ticks = (r: { events: GameEvent[] }) => r.events.filter(e => e.type === 'channel').length;
    for (const [cls, id] of [['mage', 'missiles'], ['priest', 'mindflay'], ['warlock', 'drainlife'], ['warlock', 'drainsoul']] as const) {
      const c = CHANNELS[id]!, s = cast(cls, id), all = secs(c.ticks * c.every + 0.1);
      expect(s.player.action.kind, id).toBe('channel');
      const done = run(s, all); expect(ticks(done), id).toBe(c.ticks); expect(done.s.player.action.kind, id).not.toBe('channel');
      expect(done.s.enemies[0].hp, id).toBeLessThan(s.enemies[0].hp);
      expect(ticks(run(s, all, k => ({ move: { x: k > secs(c.every + 0.1) ? 1 : 0, z: 0 } }))), `${id}, walking off`).toBe(1);
    }
    // Another move waits for its end; what saves you doesn't.
    const drain = cast('warlock', 'drainlife'), c = CHANNELS.drainlife!, next = run(drain, secs(c.ticks * c.every + 0.2), k => ({ ability: k === 90 ? 'shadowbolt' as const : null }));
    expect(ticks(next)).toBe(c.ticks); expect(next.events.some(e => e.type === 'ability' && e.id === 'shadowbolt')).toBe(true);
    expect(run(drain, secs(c.ticks * c.every)).s.player.hp).toBeGreaterThan(drain.player.hp);
    const flay = run(cast('priest', 'mindflay'), secs(1.4), k => ({ ability: k === 75 ? 'flashheal' as const : null }));
    expect(ticks(flay)).toBe(1); expect(flay.s.enemies[0].slow).toBeGreaterThan(0);
  });
  it("Rain of Fire's fireballs come down on their targets one after another, none on one that's gone by then", () => {
    const cast = () => { const s = ranged('warlock', 20, ...pack.slice(0, 5)); for (const e of s.enemies) { e.hp = 9999; e.maxHp = 9999; e.cd = 99; } return run(s, 1, press('rainoffire')).s; };
    const lands = (s: State) => run(s, secs(ARPG.rain.last + 0.1)).events.flatMap((e, k) => e.type === 'shotHit' && e.ability === 'multishot' ? [k] : []);
    const s = cast(), falling = s.shots.filter(sh => sh.fall !== undefined);
    expect(falling).toHaveLength(5);
    expect(new Set(falling.map(sh => sh.target)).size).toBe(5);
    expect(run(s, secs(ARPG.rain.first - 0.1)).events.some(e => e.type === 'shotHit' && e.ability === 'multishot')).toBe(false);
    expect(lands(s)).toHaveLength(5);
    const k = cast(), last = k.shots.filter(sh => sh.fall !== undefined).at(-1)!, r = (k.enemies = k.enemies.filter(e => e.id !== last.target), run(k, secs(ARPG.rain.last + 0.1)));
    expect(r.s.shots.some(sh => sh.fall !== undefined)).toBe(false);
  });
  it('an Auto Shot or wand bolt bursts on the nearest few round where it lands', () => {
    for (const cls of ['archer', 'mage'] as const) {
      const s = at(6, ...pack.slice(0, 5), ['goblin', -1.5, -9.5], ['goblin', 2, -8], ['goblin', -2, -8], ['goblin', 0, -7]); s.cls = cls; s.fx = { ...s.fx, expertise: 1, crit: -1 }; for (const e of s.enemies) { e.hp = 99999; e.maxHp = 99999; e.cd = 99; }
      const r = run(s, secs(3)), first = r.events.findIndex(e => e.type === 'shotHit');
      const next = r.events.findIndex((e, k) => k > first && (e.type === 'shotHit' || e.type === 'petBite'));
      const hit = new Set(r.events.slice(first, next < 0 ? undefined : next).filter(e => e.type === 'hit' && e.kind === 'strike').map(e => (e as { id: number }).id));
      expect(hit.size, cls).toBe(1 + ARPG.burst.targets);
    }
  });
  it('a ranged mob on the very spot you stand on leaves everyone somewhere (no divide by nothing)', () => {
    const r = run(arena(['necromancer', 0, 0]), 10).s;
    for (const v of [r.player.pos, r.enemies[0].pos]) expect(Number.isFinite(v.x) && Number.isFinite(v.z)).toBe(true);
  });
  it('Frost Nova and its twins deal a little damage', () => {
    const s = ranged('mage', 14, ['brute', 0, -3], ['goblin', 1, -4]);
    const r = run(s, 1, press('nova'));
    expect(r.events.filter(e => e.type === 'hit')).toHaveLength(2);
  });
});
