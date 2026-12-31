// The later skills (skills.ts): every one learnt, paid for and doing what it's made of, and what sets the classes apart.
import { describe, expect, it } from 'vitest';
import { chargesLeft, debuffLeft, debuffTime, inRangeFor, newGame, opensNow, setStyle, step } from './sim';
import { abilityFigure, mods } from './talents';
import { CLASSES, isRanged, kitOf, ratingFor, type ClassId, type Item, type Style } from './loot';
import { ABILITIES, CHANNELS, CLASS_ABILITIES, ENEMIES, TICK, TWIN, ownMove, rankLevels, type AbilityId, type EnemyType } from './tuning';
import { CLASS_SKILLS, IDENTITY, SKILL_FALL, SKILLS, skillOf, strikes, SYNERGY, type SkillId } from './skills';
import { standable, zone } from './world';
import type { Enemy, GameEvent, Input, State } from './types';

const idle: Input = { move: { x: 0, z: 0 }, strike: false, ability: null };
const camp = [...zone(7).camps].filter(c => !c.boss).find(c => { for (let a = 0; a < 16; a++) for (const d of [3, 6, 9, 12]) if (!standable(zone(7), { x: c.x + Math.sin(a / 16 * 6.28) * d, z: c.z + Math.cos(a / 16 * 6.28) * d })) return false; return true; })!;
/** A character of a class and level with a weapon of that level, a full bar, and hardy enemies held still round them. */
function fight(cls: ClassId, level: number, spots: [number, number][] = [[0, -1.6]], style: Style = 'shield', type: EnemyType = 'goblin'): State {
  const s = newGame(1, 7, { level, xp: 0, cls });
  for (const c of s.camps) { c.status = 'cleared'; c.timer = 999; }
  s.player.pos = { x: camp.x, z: camp.z }; s.player.facing = Math.PI;
  const item = (kind: Item['kind'], weapon: Item['weapon']): Item => ({ id: 9, kind, name: 'w', level, weapon, damage: ratingFor(level), suffixes: [], stats: {} });
  s.kit = kitOf(isRanged(cls) ? { ranged: item('ranged', cls === 'archer' ? 'bow' : 'wand') } : style === 'two' ? { two: item('two', 'sword') } : { main: item('one', 'sword') }, cls, level);
  setStyle(s, style); s.fx = { ...s.fx, expertise: 1, crit: -1, dodge: -1, parry: -1, block: -1 };
  s.player.hp = s.player.maxHp = mods(s).maxHp; s.player.rage = 100; s.recent.places = {};
  s.enemies = spots.map(([x, z], k): Enemy => ({ id: 100 + k, type, level, camp: 0, home: { x: camp.x + x, z: camp.z + z }, pos: { x: camp.x + x, z: camp.z + z }, knock: { x: 0, z: 0 }, facing: 0, hp: 1e6, maxHp: 1e6, state: 'stunned', t: 99, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 }));
  s.nextId = 500;
  return s;
}
function run(s: State, seconds: number, ability: AbilityId | null = null) {
  const events: GameEvent[] = [];
  for (let k = 0; k < Math.max(1, Math.ceil(seconds / TICK)); k++) { const r = step(s, { ...idle, ability: k ? null : ability }); s = r.state; events.push(...r.events); }
  return { s, events };
}
const hits = (ev: GameEvent[]) => ev.filter((e): e is Extract<GameEvent, { type: 'hit' }> => e.type === 'hit');
/** Where an enemy stands for each skill to reach it. */
const spot = (cls: ClassId, id: SkillId): [number, number] => { const k = skillOf(id)!; return k.aim === 'self' ? [0, -2] : k.range && k.range > 5 ? [0, -7] : isRanged(cls) ? [0, -8] : [0, -1.6]; };

describe('what hits one, and what hits a crowd (Steve 2026-12-27: "We need the aoe abilities to mean something")', () => {
  /** The moves made for a crowd: all else is for the one enemy. */
  const CROWD: Record<ClassId, readonly AbilityId[]> = {
    knight: ['cleave', 'thunderclap', 'whirlwind', 'heroicleap', 'bladestorm'], archer: ['trap', 'multishot', 'volley', 'disengage'],
    mage: ['nova', 'coneofcold', 'blizzard', 'flamestrike', 'meteor'], rogue: ['bladeflurry', 'fanofknives', 'killingspree'], priest: ['holynova', 'mindsear', 'halo'],
    warlock: ['rainoffire', 'seedofcorruption', 'inferno'], paladin: ['consecration', 'holywrath', 'divinestorm', 'avengersshield'],
    shaman: ['magmatotem', 'chainlightning', 'thunderstorm', 'earthquake'], druid: ['swipe', 'thrash'], dreadknight: ['marrowcleave', 'gravechill', 'defiledground', 'hoarblast', 'barrowlegion'],
  };
  /** How many of a crowd standing close about the target a move (none: auto attacks alone) hurts; the pet's bites aside. */
  const caught = (cls: ClassId, id: AbilityId | null, style: Style = 'shield') => {
    const z = isRanged(cls) && !CROWD[cls].includes(id!) ? -6 : -1.6, s = fight(cls, 60, [[0, z], [0.9, z], [-0.9, z], [0.6, z - 1], [-0.6, z - 1]], style), low = !!id && ['execute', 'killshot'].includes(TWIN[id] ?? id);
    if (low) for (const e of s.enemies) e.hp = e.maxHp * 0.1;
    s.player.overpowerT = 9; s.player.victory = true; if (id) s.player.swingT = s.player.offT = s.player.shotT = 99;
    return new Set(hits(run(s, id ? 2.4 : 4, id).events).filter(h => h.kind !== 'pet').map(h => h.id)).size;
  };
  for (const cls of CLASSES) it(`${cls}: only the moves made for a crowd hit more than one, and one is learnt before level 20`, () => {
    for (const id of [null, ...CLASS_ABILITIES[cls]]) if (id && CROWD[cls].includes(id)) expect(caught(cls, id), id).toBeGreaterThan(1); else expect(caught(cls, id), id ?? 'auto attacks').toBeLessThanOrEqual(1);
    for (const st of ['two', 'dual'] as const) if (!isRanged(cls)) expect(caught(cls, null, st), st).toBe(1);
    expect(CROWD[cls].some(id => ABILITIES[id].level < 20 && caught(cls, id) > 2)).toBe(true);
  });
  // (Steve 2026-12-28, of Blade Flurry on two mobs: "it's not worth it. May as well sinister strike spam the first".)
  for (const cls of CLASSES) if (cls !== 'mage' && cls !== 'priest' && cls !== 'paladin') it(`${cls}: Cleave, Multi-Shot or its twin: for what it costs, well over the single-target move on two enemies, and under it on one`, () => { // (Arcane Missiles are for one; the Priest's and Paladin's are bursts round them)
    for (const level of [18, 60]) for (const style of (isRanged(cls) ? ['shield'] : ['shield', 'dual', 'two']) as Style[]) {
      const [crowd, single] = (isRanged(cls) ? ['multishot', 'arcane'] : ['cleave', 'heroic']).map(b => ownMove(cls, b as AbilityId));
      const worth = (id: AbilityId, n: number) => {
        const z = isRanged(cls) ? -6 : -1.6, s = fight(cls, level, [[0, z], [0.9, z]].slice(0, n) as [number, number][], style); s.player.swingT = s.player.offT = s.player.shotT = 99;
        const set = SYNERGY[cls]?.on === 'stun' && id === single ? 1 + SYNERGY[cls]!.more : 1; // (they're held still here, which isn't its doing)
        return hits(run(s, 2.4, id).events).filter(h => h.kind !== 'pet').reduce((a, h) => a + h.damage, 0) / set / ABILITIES[id].rage;
      };
      expect(worth(crowd, 2) / worth(single, 2), `${crowd} ${level} ${style}`).toBeGreaterThan(1.15); expect(worth(crowd, 1) / worth(single, 1), `${crowd} ${level} ${style}`).toBeLessThan(1);
    }
  });
});

describe('every ability has a job of its own in its class (Steve 2026-12-30: "Ensure there\'s a reason for each")', () => {
  /** What a move does besides damage: the reasons to take it that its damage doesn't show. */
  const besides = (id: AbilityId): string[] => {
    const k = skillOf(id), base = TWIN[id] ?? id;
    if (!k) return [...(base === 'trap' || base === 'thunderclap' ? ['slow'] : []), ...((ABILITIES[id] as { stun?: number }).stun ? ['stun all'] : []), ...(base === 'heroic' || base === 'arcane' ? ['mark'] : []), ...(base === 'trap' || base === 'thunderclap' ? [] : ['far'])];
    return [...(k.aim === 'target' ? ['far'] : []), ...(k.stun ? [k.radius ? 'stun all' : 'stun'] : []), ...(k.slow || k.ground?.slow ? ['slow'] : []), ...(['vanish', 'next', 'quick', 'poison', 'petNext', 'renew', 'fear', 'breaks', 'weaken', 'marks', 'stunKind', 'after', 'surge', 'ready', 'seal', 'again', 'immune', 'bones', 'frenzy', 'primes', 'move'] as const).filter(x => k[x])];
  };
  const mends = (id: AbilityId) => { const k = skillOf(id), g = id === 'consecration' ? IDENTITY.ground : k?.ground; return (k?.heal ?? 0) + (g?.heal ?? 0) * (g?.ticks ?? 0) + (k?.dot?.leech ? 0.02 : 0); };
  for (const cls of CLASSES) it(`${cls}: no move is beaten by another at everything`, () => {
    /** What a press does to three close together, set up for whatever it works with: to the first in all, to the three, and to the first at once. */
    const did = (id: AbilityId) => {
      const z = isRanged(cls) && besides(id).includes('far') ? -6 : -1.6, w = fight(cls, 60, [[0, z], [0.9, z], [-0.9, z]]); if (cls === 'archer') w.petFamily = 'wolf' as never;
      const s = run(w, 0.1).s; s.player.swingT = s.player.offT = s.player.shotT = 99; s.player.rage = 100; s.player.poison = 9; s.player.victory = true;
      for (const e of s.enemies) { e.hp = e.maxHp; e.slow = 30; e.bleed = 30; e.bleedT = 1; e.bleedDmg = 0; e.sunderT = e.markT = 30; e.stacks = 5; if (cls === 'warlock' && id !== 'immolate') e.dots = [{ id: 'immolate', n: 30, t: 1, dmg: 0 }]; }
      const a = run(s, 1.2, id), h = hits(a.events), all = [...h, ...hits(run(a.s, 9.5).events)].filter(x => x.kind !== 'pet' || skillOf(id)?.pet), sum = (l: typeof h) => l.reduce((n, x) => n + x.damage, 0);
      return { one: sum(all.filter(x => x.id === 100)), three: sum(all), now: sum(h.filter(x => x.id === 100 && (x.kind !== 'pet' || !!skillOf(id)?.pet))) };
    };
    const all = CLASS_ABILITIES[cls].filter(id => ABILITIES[id].rage > 0 || id === 'vanish').map(id => ({ id, ...(!skillOf(id) || strikes(skillOf(id)!) ? did(id) : { one: 0, three: 0, now: 0 }), cost: ABILITIES[id].rage, wait: mods(fight(cls, 60)).cooldown(id), hold: (CHANNELS[id]?.ticks ?? 0) * (CHANNELS[id]?.every ?? 0), mends: mends(id), shield: skillOf(id)?.guard ?? 0, besides: besides(id) }));
    for (const a of all) expect(all.filter(b => b !== a && (['one', 'three', 'now', 'mends', 'shield'] as const).every(x => b[x] >= a[x]) && (['cost', 'wait', 'hold'] as const).every(x => b[x] <= a[x]) && a.besides.every(x => b.besides.includes(x))).map(b => `${b.id} does all ${a.id} does`)).toEqual([]);
  });
});

describe('the later skills', () => {
  it('learnt at even levels to 50, in order, all told apart by level; every class has two builders for the big button', () => {
    for (const cls of CLASSES) {
      const ids = CLASS_SKILLS[cls] as readonly SkillId[];
      expect(CLASS_ABILITIES[cls].filter(id => ABILITIES[id].rage < 0), cls).toHaveLength(2);
      expect(ids.map(id => ABILITIES[id].level)).toEqual([...ids.map(id => ABILITIES[id].level)].sort((a, b) => a - b));
      for (const id of ids) { expect(ABILITIES[id].level % 2, id).toBe(0); expect(ABILITIES[id].level).toBeLessThanOrEqual(50); expect(rankLevels(id).length > 1, id).toBe(strikes(SKILLS[id])); }
    }
  });
  for (const cls of CLASSES) it(`${cls}: each goes off, costs what it says, waits out its cooldown, and does what it's made of`, () => {
    for (const id of CLASS_ABILITIES[cls].filter((i): i is SkillId => !!skillOf(i))) {
      const k = skillOf(id)!, s = fight(cls, 60, [spot(cls, id)]);
      s.player.hp = 20; if (cls === 'archer') { s.petFamily = 'wolf' as never; }
      s.player.swingT = s.player.shotT = 9; s.player.shield = 0;
      const w = run(s, 0.1).s; w.player.shotT = 9; w.player.swingT = 9; w.player.rage = k.rage < 0 ? 0 : 100; w.player.hp = 20; w.player.shield = 0; w.player.victory = true;
      expect(inRangeFor(w, id), id).toBe(true);
      const one = run(w, 0, id);
      expect(one.events.some(e => e.type === 'ability' && e.id === id), id).toBe(true);
      if (k.rage >= 0) expect(one.s.player.rage, id).toBeLessThanOrEqual(100 - k.rage + 1); else expect(one.s.player.rage, id).toBeGreaterThan(0);
      // (One with charges has another left; with none, it waits.)
      expect(chargesLeft(one.s.player, mods(one.s), id), id).toBe(k.cooldown ? (k.charges ?? 1) - 1 : 1);
      if (k.cooldown && !k.charges) expect(run({ ...one.s, player: { ...one.s.player, rage: 100, gcd: 0, action: { kind: 'none' } } }, 0, id).events.some(e => e.type === 'noRage'), id).toBe(true);
      const r = run(one.s, 1.2), e = r.s.enemies[0];
      expect(r.events.concat(one.events).some(x => x.type === 'skill' && x.id === id), id).toBe(true);
      if (k.damage || k.ground?.damage) expect(hits(r.events.concat(one.events)).length, id).toBeGreaterThan(0);
      if (k.dot) expect(e.dots?.some(d => d.id === id), id).toBe(true);
      if (k.heal || k.ground?.heal) expect(r.s.player.hp, id).toBeGreaterThan(20 + r.s.player.maxHp * 0.02);
      if (k.guard) expect(r.s.player.shield, id).toBe(Math.round(r.s.player.maxHp * k.guard));
      if (k.slow || k.ground?.slow) expect(e.slow, id).toBeGreaterThan(0);
      if (k.next) expect(r.s.player.boost?.id, id).toBe(id);
      if (strikes(k)) expect(abilityFigure(w, id)!.amount, id).toBeGreaterThan(0); else expect(abilityFigure(w, id), id).toBeNull();
    }
  });
  it('several at once: a burst takes in everything near, Avenger\'s Shield no more than its four', () => {
    const ring: [number, number][] = [[0, -2], [1.5, -1], [-1.5, -1], [1, 2], [-1, 2], [0, 3]];
    const n = (cls: ClassId, id: SkillId) => new Set(hits(run(fight(cls, 60, ring), 0.5, id).events).filter(e => e.kind !== 'strike').map(e => e.id)).size;
    expect(n('mage', 'coneofcold')).toBe(6); expect(n('paladin', 'avengersshield')).toBe(4);
  });
  it('what falls takes a moment to land, where the target stood', () => {
    const s = fight('mage', 60, [[0, -8]]); s.player.shotT = 9;
    const a = run(s, SKILL_FALL - 0.1, 'meteor'); expect(hits(a.events)).toHaveLength(0); expect(a.events.some(e => e.type === 'falling')).toBe(true);
    expect(hits(run(a.s, 0.2).events)).toHaveLength(1);
  });
  it('Envenom bites harder where Garrote bleeds, however often it was laid', () => {
    const bite = (laid: number) => { let s = fight('rogue', 60); for (let k = 0; k < laid; k++) { s.player.rage = 100; s = run(s, 1.1, 'garrote').s; }
      s.player.rage = 100; s.player.swingT = s.player.offT = 9; return hits(run(s, 0.3, 'envenom').events).find(e => e.kind === 'heroic')!.damage; };
    const n = [0, 1, 3].map(bite); expect(n[1]).toBeGreaterThan(n[0] * 1.4); expect(n[2]).toBe(n[1]);
  });
  it('Slice and Dice: auto attacks come faster, one of them spent each time she swings, never by the clock', () => {
    const s = fight('rogue', 60), was = mods(s).swingTime, on = run(s, 0.1, 'sliceanddice').s, { n, haste } = SKILLS.sliceanddice.quick;
    const swings = (ev: GameEvent[]) => ev.filter(e => e.type === 'swing').length, left = on.player.quick!.n;
    expect(mods(on).swingTime).toBeCloseTo(was / (1 + haste)); expect(left).toBeGreaterThan(n - 3);
    const r = run(on, 6), made = swings(r.events); expect(made).toBeGreaterThan(3); expect(r.s.player.quick!.n).toBe(left - made);
    const spent = run(r.s, 60).s; expect(spent.player.quick).toBeUndefined(); expect(mods(spent).swingTime).toBeCloseTo(was);
    const away = structuredClone(on); away.enemies = []; expect(run(away, 30).s.player.quick!.n).toBe(left);
  });
  it('Instant Poison: auto attacks hit harder, one of its blows spent each time one lands, never by the clock', () => {
    const calm = (s: State) => { s.player.swingT = s.player.offT = 0.3; s.enemies[0].hp = s.enemies[0].maxHp = 1e6; return s; }, { n } = SKILLS.instantpoison.poison;
    const on = run(calm(fight('rogue', 60)), 0.1, 'instantpoison').s; expect(on.player.poison).toBe(n);
    const r = run(calm(on), 6), landed = r.events.filter(e => e.type === 'venom').length;
    expect(landed).toBeGreaterThan(3); expect(r.s.player.poison).toBe(n - landed);
    const away = on; away.enemies = []; expect(run(away, 30).s.player.poison).toBe(n);
  });
  it('Vanish: what fights you loses you, no blow lands, and Ambush opens at full strength on a hurt enemy', () => {
    const s = fight('rogue', 60); s.enemies[0].state = 'windup'; s.enemies[0].t = 0.4; s.enemies[0].hp = s.enemies[0].maxHp * 0.5; s.player.cds = { ambush: 3 };
    const v = run(s, 0.2, 'vanish').s, hp = v.player.hp; expect(v.player.unseen).toBeGreaterThan(0); expect(v.enemies[0].state).toBe('chase');
    const still = run(v, 4); expect(hits(still.events)).toHaveLength(0); expect(still.s.player.hp).toBeGreaterThanOrEqual(hp);
    still.s.player.rage = 100; const open = run(still.s, 0.4, 'ambush'), big = hits(open.events)[0].damage; expect(open.s.player.unseen).toBeUndefined();
    const plain = fight('rogue', 60); plain.enemies[0].hp = plain.enemies[0].maxHp * 0.5; plain.player.swingT = plain.player.offT = 9;
    expect(big).toBeGreaterThan(hits(run(plain, 0.4, 'ambush').events)[0].damage * 1.3);
  });
  it('Ambush: still a strong opener after a few auto attacks, down to three quarters of its target\'s health (Steve 2026-12-29)', () => {
    const at = (share: number) => { const s = fight('rogue', 60); s.enemies[0].hp = s.enemies[0].maxHp * share; s.player.swingT = s.player.offT = 9; return hits(run(s, 0.4, 'ambush').events)[0].damage; };
    expect(at(0.8)).toBeGreaterThan(at(0.7) * 1.3); expect(at(0.8)).toBeGreaterThan(at(1) * 0.7);
  });
  it('Ambush\'s button glows only while it would hit at full strength (Steve 2026-12-29)', () => {
    const at = (share: number, z = -1.6) => { const s = fight('rogue', 60, [[0, z]]); s.enemies[0].hp = s.enemies[0].maxHp * share; return s; };
    expect(opensNow(at(1), 'ambush')).toBe(true); expect(opensNow(at(0.76), 'ambush')).toBe(true); expect(opensNow(at(0.74), 'ambush')).toBe(false);
    expect(opensNow(at(1, -9), 'ambush')).toBe(false); expect(opensNow(at(1), 'envenom')).toBe(false);
    expect(opensNow(run(at(0.5), 0.2, 'vanish').s, 'ambush')).toBe(true);
    const two = fight('rogue', 60, [[0, -1.6], [0.8, -1.4]]); two.enemies[0].hp = two.enemies[0].maxHp * 0.5; two.player.target = two.enemies[0].id; expect(opensNow(two, 'ambush')).toBe(false); // (by your target, not the one beside it)
  });
  it('Vanish wearing off: one far away gives up', () => {
    const v = run(fight('rogue', 60), 0.1, 'vanish').s; v.enemies[0].camp = 1; v.player.pos = { x: v.player.pos.x, z: v.player.pos.z + 12 };
    expect(run(v, SKILLS.vanish.vanish).s.enemies[0].state).not.toBe('chase');
  });
  it('Blink takes her away from the target; Shadowstep comes up behind it; Heroic Leap closes in', () => {
    const d = (s: State) => Math.hypot(s.enemies[0].pos.x - s.player.pos.x, s.enemies[0].pos.z - s.player.pos.z);
    expect(d(run(fight('mage', 60, [[0, -5]]), 0.6, 'blink').s)).toBeGreaterThan(9);
    const r = run(fight('rogue', 60, [[0, -7]]), 0, 'shadowstep').s; expect(r.player.pos.z).toBeLessThan(r.enemies[0].pos.z);
    expect(d(run(fight('knight', 60, [[0, -8]]), 0.6, 'heroicleap').s)).toBeLessThan(2.5);
  });
  it('a skill already trained stays known if its level has since moved up, hitting no harder than your level allows', () => {
    const s = fight('archer', 8); s.trained = ['multishot']; s.ranks = { multishot: 2 };
    expect(mods(s).knows('multishot')).toBe(true); expect(mods(s).knows('sting')).toBe(false); expect(mods(s).rank('multishot')).toBeLessThan(1.3);
  });
});

describe('what sets the classes apart', () => {
  const dying = (s: State, k = 0) => { s.enemies[k].hp = 1; return s; };
  it('the Warrior: a kill with Execute readies Charge', () => {
    const s = dying(fight('knight', 60)); s.player.rage = 0; s.player.swingT = 9; s.player.chargeCd = 9;
    const r = run(s, 0.3, 'execute').s; expect(r.player.chargeCd).toBe(0); expect(r.player.rage).toBe(0);
  });
  it('the Rogue: Garrote is on one enemy, and laid again it only starts afresh', () => {
    let s = fight('rogue', 60, [[0, -1.6], [1, -1.6]]); const dmg: number[] = [];
    for (let k = 0; k < 2; k++) { s.player.rage = 100; s = run(s, 1.3, 'garrote').s; dmg.push(s.enemies[0].bleedDmg); }
    expect(dmg[1]).toBe(dmg[0]); expect(s.enemies[1].bleed).toBe(0);
  });
  for (const [cls, y] of Object.entries(SYNERGY)) it(`${cls}: ${ownMove(cls as ClassId, y!.move)} hits harder on an enemy set up for it`, () => {
    const blow = (on: boolean) => { const s = fight(cls as ClassId, 60, [[0, isRanged(cls as ClassId) ? -6 : -1.6]]), e = s.enemies[0]; e.hp = e.maxHp = 1e7; s.player.swingT = s.player.offT = s.player.shotT = 9; s.player.rage = 100;
      e.state = 'recover'; e.t = 9; if (on) { if (y!.on === 'slow') e.slow = 9; else if (y!.on === 'stun') e.state = 'stunned'; else { e.bleed = 9; e.bleedT = 9; e.bleedDmg = 1; } }
      return hits(run(s, 1, ownMove(cls as ClassId, y!.move)).events).find(h => h.kind !== 'bleed' && !h.crit)?.damage; };
    const plain = blow(false), set = blow(true); if (plain && set) expect(set / plain).toBeCloseTo(1 + y!.more, 1); else expect([plain, set]).not.toEqual([undefined, undefined]);
  });
  it('the Warrior: Rend readies Overpower now and then', () => {
    let s = fight('knight', 60), n = 0; s.enemies[0].hp = s.enemies[0].maxHp = 1e7;
    for (let k = 0; k < 12; k++) { s.player.rage = 100; s.player.swingT = s.player.offT = 9; s.player.overpowerT = 0; s.player.hp = s.player.maxHp; s.enemies[0].state = 'stunned'; s.enemies[0].t = 9; const r = run(s, 4, 'rend'); s = r.s; n += r.events.filter(e => e.type === 'proc' && e.what === 'ready').length; }
    expect(n).toBeGreaterThan(0); expect(n).toBeLessThan(24);
  });
  it('the Shaman: Stormstrike lays the whole mark at once', () => {
    const r = run(fight('shaman', 60, [[0, -6]]), 0.6, 'stormstrike'); expect(r.events.flatMap(e => (e.type === 'sunder' ? [e.n] : []))).toEqual([1, 2, 3, 4, 5]); expect(r.s.enemies[0].stacks).toBe(5);
  });
  for (const cls of CLASSES) if (cls !== 'shaman') it(`${cls}: the main attack stacks its mark on an enemy, up to ${ABILITIES.sunder.stacks}, and it all goes together`, () => {
    let s = fight(cls, 60, [[0, isRanged(cls) ? -8 : -1.6]]); s.enemies[0].hp = s.enemies[0].maxHp = 1e7; const from = { ...s.enemies[0].pos }, still = (s: State) => { s.enemies[0].pos = { ...from }; s.enemies[0].knock = { x: 0, z: 0 }; }; // (knocked back, it's set where it stood)
    const id = ownMove(cls, isRanged(cls) ? 'arcane' : 'heroic'), on: number[] = [];
    for (let k = 0; k < 40 && (on.at(-1) ?? 0) < ABILITIES.sunder.stacks; k++) { s.player.rage = 100; still(s); s.enemies[0].hp = s.enemies[0].maxHp; s.player.hp = s.player.maxHp; const r = run(s, 1.5, id); s = r.s; for (const e of r.events) if (e.type === 'sunder') on.push(e.n); }
    expect(on).toEqual([1, 2, 3, 4, 5]);
    s.enemies[0].sunderT = Math.min(s.enemies[0].sunderT, 0.01); s.enemies[0].markT = Math.min(s.enemies[0].markT ?? 0, 0.01); s = run(s, 0.1).s; s.player.rage = 100; s.enemies[0].hp = s.enemies[0].maxHp;
    let next: number | undefined; for (let k = 0; k < 10 && !next; k++) { s.player.rage = 100; still(s); const r = run(s, 1.5, id); s = r.s; next = r.events.find(e => e.type === 'sunder')?.n; } expect(next).toBe(1);
  });
  it('the Priest: her spells give health back', () => {
    const s = fight('priest', 20, [[0, -6]]); s.player.hp = 30; expect(run(s, 1, 'mindblast').s.player.hp).toBeGreaterThan(30);
  });
  for (const [cls, id, style] of [['rogue', 'garrote', 'shield'], ['warlock', 'curseofagony', 'shield'], ['druid', 'rip', 'two']] as const) it(`${cls}: damage over time ends with its target`, () => {
    let s = fight(cls, 60, isRanged(cls) ? [[0, -6], [1, -9.5]] : [[0, -1.6], [1, -4]], style); s = run(s, 1.2, id).s; expect(s.enemies[0].bleed + (s.enemies[0].dots?.length ?? 0)).toBeGreaterThan(0);
    const r = run(dying(s), 2.2), o = r.s.enemies.find(e => e.id === 101)!; expect(r.events.some(e => e.type === 'kill' && e.id === 100)).toBe(true);
    expect(o.bleed).toBe(0); expect(o.dots ?? []).toHaveLength(0);
  });
  it('the Druid: Swipe takes in more as a bear, and her bleeds bite harder as a cat', () => {
    expect(mods(fight('druid', 60)).cleaveTargets).toBe(mods(fight('druid', 60, [[0, -1.6]], 'two')).cleaveTargets + IDENTITY.bear);
    expect(mods(fight('druid', 60, [[0, -1.6]], 'two')).bleeds).toBeCloseTo(1 + IDENTITY.cat);
  });
  it('up close: the Warrior takes less the more he is hurt, the Paladin less throughout, the Rogue slips and rolls with blows', () => {
    const { level, grit, hurt, faith, evade, slip } = IDENTITY.close, hurtTo = (s: State, share: number) => { s.player.hp = s.player.maxHp * share; return mods(s).taken; };
    const w = fight('knight', 60); expect(hurtTo(w, 1)).toBeCloseTo(1 - grit); expect(hurtTo(w, 0.5)).toBeCloseTo(1 - (grit + hurt) / 2);
    expect(mods(fight('paladin', 60)).taken).toBeCloseTo(1 - faith); expect(mods(fight('paladin', level - 1)).taken).toBe(1);
    const dodges = (l: number) => { const s = fight('rogue', l); s.fx = {}; return mods(s).dodge; }; expect(dodges(level) - dodges(level - 1)).toBeCloseTo(evade, 1);
    let r = fight('rogue', 60); r.fx = { ...r.fx, dodge: 9 }; r.player.hp = r.player.maxHp * 0.5; Object.assign(r.enemies[0], { state: 'chase', t: 0, cd: 0, token: true });
    const was = r.player.hp; let ev: GameEvent[] = []; for (let k = 0; k < 300 && !ev.some(e => e.type === 'dodge'); k++) { const o = step(r, idle); r = o.state; ev = o.events; }
    expect(ev.some(e => e.type === 'dodge')).toBe(true); expect(r.player.hp).toBeGreaterThanOrEqual(was + r.player.maxHp * slip - 1);
  });
  it('up close: the Druid has more health as a bear, and as a cat crits heal', () => {
    const { hide, lick, level } = IDENTITY.close, most = (l: number, style: Style) => { const s = fight('druid', l, [[0, -1.6]], style); s.fx = {}; return mods(s).maxHp; };
    expect(most(60, 'shield') / most(60, 'two')).toBeCloseTo(1 + hide, 1); expect(most(level - 1, 'shield')).toBe(most(level - 1, 'two'));
    const healed = (crit: number) => { const s = fight('druid', 60, [[0, -1.6]], 'two'); s.fx = { ...s.fx, crit }; s.enemies[0].hp = s.enemies[0].maxHp = 1e6; s.player.hp = s.player.maxHp * 0.5; return run(s, 2).s.player.hp - s.player.maxHp * 0.5; };
    expect(healed(9)).toBeGreaterThanOrEqual(mods(fight('druid', 60, [[0, -1.6]], 'two')).maxHp * lick - 1); expect(healed(-1)).toBeLessThan(healed(9));
  });
  it('nothing burning is left behind on changing zones, and nobody of theirs is hurt out of reach', () => {
    const s = fight('shaman', 60, [[0, -2], [0, -9]]); const r = run(s, 0.3, 'magmatotem');
    expect(new Set(hits(r.events).filter(e => e.kind === 'bleed').map(e => e.id))).toEqual(new Set([100])); expect(ENEMIES.goblin.radius).toBeLessThan(2);
  });
});

describe("how much of a debuff's time is left (its icon darkens by it)", () => {
  it('runs from whole to nothing, never back up, for every one there is, and is whole again when laid afresh', () => {
    const cases: [ClassId, string, Style?][] = [['knight', 'rend'], ['archer', 'sting'], ['rogue', 'rend'], ['warlock', 'curseofagony'], ['warlock', 'immolate'], ['priest', 'devouringplague']];
    for (const [cls, id, style] of cases) {
      let s = fight(cls, 60, [[0, -1.6]], style); const cast = (s: State) => run(s, 0.6, id as AbilityId).s;
      for (let k = 0; k < 6 && !debuffLeft(s, s.enemies[0], id); k++) { s.player.rage = 100; s = cast(s); }
      let was = debuffLeft(s, s.enemies[0], id); expect(was, `${cls} ${id}`).toBeGreaterThan(0.6);
      for (let k = 0; k < 60 * 20 && was > 0; k++) { s = run(s, TICK).s; const now = debuffLeft(s, s.enemies[0], id); expect(now, `${cls} ${id}`).toBeLessThanOrEqual(was + 1e-9); was = now; }
      expect(was, `${cls} ${id}`).toBe(0);
    }
  });
  it("a mark's is by its own time", () => {
    const s = fight('knight', 60), e = s.enemies[0]; e.sunderT = ABILITIES.sunder.time / 2; e.markT = ABILITIES.mark.time;
    expect(debuffLeft(s, e, 'sunder')).toBe(0.5); expect(debuffTime(s, e, 'sunder')).toEqual({ left: 10, whole: 20 }); expect(debuffLeft(s, e, 'mark')).toBe(1); expect(debuffLeft(s, e, 'rip')).toBe(0);
  });
});
