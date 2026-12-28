// Mounts (mounts.ts): how fast each goes, what riding and each one cost, and that every one can be had and drawn.
import { describe, expect, it } from 'vitest';
import { FOR_SALE, soldIn, soldAt, repFor, wouldSell, mayHave, RACE_MOUNTS, MOUNT_IDS, RARE_MOUNT, classMount, mountDef, mountsFor, ridingPrice, mountDrop, mountPrice, type MountId } from './mounts';
import { isRift, MAPS, type ZoneId } from './maps';
import { outdoors, UNLIKE_THE_REST } from './outdoors';
import { zone, zoneSeed } from './world';
import { ENEMIES } from './tuning';
import { mods } from './talents';
import type { ClassId } from './loot';
import { CITIES, SIDE_RACES, homeSide, type City } from './sides';
import { repOf } from './reputation';
import { achievementsOf } from '../ui/achievements';
import { MONEY, MOUNT_LEVEL, PLAYER, REPUTATION, SWIFT_LEVEL } from './tuning';
import { newGame, run, secs } from './testkit';
import { addMount, buyMount, buyRiding, buildOf, parseProfile } from '../ui/profile';

const rider = (level: number, more: object = {}) => parseProfile(JSON.stringify({ cls: 'knight', cap60: true, level, rides: false, gold: 1e6, ...more }));

const pictures = Object.keys(import.meta.glob('../../public/mounts/*.webp', { query: '?url' }));
describe('mounts', () => {
  it('a swift mount goes twice as fast as on foot, an ordinary one 60% faster', () => {
    for (const [mount, k] of [['brownhorse', 1.6], ['swiftwhiteram', 2], [undefined, 1.6]] as const) {
      const s = newGame(1, 7); s.level = SWIFT_LEVEL; s.mount = mount; s.enemies = []; s.camps.forEach(c => { c.status = 'cleared'; c.timer = 1e9; }); s.player.pos = { x: 0, z: 0 };
      const r = run(s, secs(3.6), { move: { x: 1, z: 0 } }).s;
      expect(r.player.mounted).toBe(true);
      expect(Math.hypot(r.player.vel.x, r.player.vel.z)).toBeCloseTo(PLAYER.speed * mods(r).move * k, 1);
    }
  });
  it("riding: Apprentice's from its level, no mount with it, then Journeyman's from 60, each paid for", () => {
    const p = rider(MOUNT_LEVEL - 1);
    expect(buyRiding(p)).toBe(false);
    p.level = MOUNT_LEVEL;
    expect(buyRiding(p, true)).toBe(false);
    expect(buyRiding(p)).toBe(true);
    expect([p.mounts, p.mount, p.gold]).toEqual([[], undefined, 1e6 - MONEY.riding]);
    expect(buildOf(p).rides).toBe(false); expect(parseProfile(JSON.stringify(p)).mounts).toEqual([]);
    const first = { ...p }; expect(buyMount(first, 'pinto')).toBe(true); expect([first.mounts, first.mount, buildOf(first).rides]).toEqual([['pinto'], 'pinto', true]);
    expect(buyRiding(p)).toBe(false); expect(buyRiding(p, true)).toBe(false);
    p.level = SWIFT_LEVEL;
    expect(buyRiding({ ...p, gold: MONEY.swiftRiding - 1 }, true)).toBe(false);
    expect(buyRiding(p, true)).toBe(true); expect(p.gold).toBe(1e6 - MONEY.riding - MONEY.swiftRiding);
  });
  it("a Paladin's and a Warlock's riding brings a mount of their own, for what an ability costs", () => {
    for (const [cls, race, first, swift] of [['paladin', 'human', 'warhorse', 'charger'], ['paladin', 'bloodelf', 'thalassianwarhorse', 'thalassiancharger'], ['warlock', 'orc', 'felsteed', 'dreadsteed']] as const) {
      const p = rider(MOUNT_LEVEL, { cls, race, gold: MONEY.train(MOUNT_LEVEL) });
      expect(buyRiding(p)).toBe(true); expect([p.gold, p.mounts, p.mount, buildOf(p).rides]).toEqual([0, [first], first, true]);
      p.gold = MONEY.train(SWIFT_LEVEL); expect(buyRiding(p, true)).toBe(false);
      p.level = SWIFT_LEVEL; expect(buyRiding(p, true)).toBe(true); expect([p.gold, p.mounts, p.mount]).toEqual([0, [first, swift], swift]);
      p.gold = 1e6; expect(buyMount(p, race === 'human' ? 'swiftpalomino' : race === 'orc' ? 'swiftgreywolf' : FOR_SALE.find(id => mountDef(id).kind === 'hawkstrider' && mountDef(id).swift)!)).toBe(true);
      // Whoever had paid for the riding before has the mount, and rides what it did.
      expect(rider(SWIFT_LEVEL, { cls, race, rides: true, mounts: ['blackram'], mount: 'blackram' })).toMatchObject({ mounts: ['blackram', first], mount: 'blackram' });
    }
    expect(classMount({ cls: 'knight' })).toBeUndefined(); expect(ridingPrice({ cls: 'knight' })).toBe(MONEY.riding); expect(ridingPrice({ cls: 'mage' }, true)).toBe(MONEY.swiftRiding);
    // A Blood Elf who was taught the Humans' two before theirs were here rides their own instead.
    expect(rider(SWIFT_LEVEL, { cls: 'paladin', race: 'bloodelf', rides: true, swiftRides: true, mounts: ['warhorse', 'charger'], mount: 'charger', found: { pets: [], mounts: [] } })).toMatchObject({ mounts: ['thalassianwarhorse', 'thalassiancharger'], mount: 'thalassiancharger' });
  });
  it("a Death Knight's swift riding brings the Acherus Deathcharger", () => {
    const p = rider(SWIFT_LEVEL, { cls: 'dreadknight', gold: MONEY.riding + MONEY.train(SWIFT_LEVEL) });
    expect(buyRiding(p)).toBe(true); expect([p.mounts, p.gold]).toEqual([[], MONEY.train(SWIFT_LEVEL)]);
    expect(buyRiding(p, true)).toBe(true); expect([p.gold, p.mounts, p.mount]).toEqual([0, ['acherus'], 'acherus']);
  });
  it('a mount needs its riding and its price, is bought once, and is the one ridden from then on', () => {
    const p = rider(SWIFT_LEVEL, { rides: true });
    expect(buyMount(p, 'swiftpalomino')).toBe(false);
    expect(buyMount(rider(SWIFT_LEVEL), 'pinto')).toBe(false);
    p.gold = mountPrice('pinto'); expect(buyMount(p, 'pinto')).toBe(true);
    expect([p.gold, p.mount]).toEqual([0, 'pinto']);
    p.gold = 1e6; expect(buyMount(p, 'pinto')).toBe(false);
    p.swiftRides = true; expect(buyMount(p, 'swiftpalomino')).toBe(true);
    expect(newGame(1, 7, buildOf(p)).mount).toBe('swiftpalomino');
  });
  it('whoever could ride before mounts came has the Brown Horse; anything unknown is dropped', () => {
    expect(rider(50, { rides: true })).toMatchObject({ mounts: ['brownhorse'], mount: 'brownhorse' });
    expect(rider(50, { rides: undefined })).toMatchObject({ rides: true, mount: 'brownhorse' });
    expect(rider(20).mounts).toEqual([]); expect(rider(20).mount).toBeUndefined();
    expect(rider(50, { rides: true, mounts: ['blackram', 'toString', 'nope'], mount: 'nope' })).toMatchObject({ mounts: ['blackram'], mount: 'blackram' });
    expect(rider(60, { rides: true, swiftRides: true, mounts: ['brownhorse', 'swiftvioletraptor'], mount: 'swiftvioletraptor' })).toMatchObject({ mounts: ['brownhorse', 'swiftblueraptor'], mount: 'swiftblueraptor' });
  });
  it('every one has its own name and its picture, and each kind sold has swift ones, and ordinary ones but for Northrend\'s two', () => {
    expect(new Set(MOUNT_IDS.map(id => mountDef(id).name)).size).toBe(MOUNT_IDS.length);
    for (const id of MOUNT_IDS) expect(pictures.some(p => p.endsWith(`/${id}.webp`)), id).toBe(true);
    const plain = FOR_SALE.filter(id => !mountDef(id).rep); for (const k of new Set(plain.map(id => mountDef(id).kind))) expect(new Set(plain.filter(id => mountDef(id).kind === k).map(id => !!mountDef(id).swift)).size, k).toBe(k === 'mammoth' || k === 'bear' || k === 'scourgegryphon' ? 1 : 2);
  });
  const RARE = MOUNT_IDS.filter(id => mountDef(id).from);
  it("a rare mount's owner is to be met in every place it's said to drop", () => {
    const met = new Map<string, string>(), folk = (z: ZoneId) => met.get(z) ?? met.set(z, JSON.stringify([zone(zoneSeed(7, z)).camps, newGame(1, zoneSeed(7, z)).enemies.map(e => e.type)])).get(z)!;
    for (const id of RARE) { const f = mountDef(id).from!; for (const z of f.zones ?? []) expect(f.types.some(t => folk(z as ZoneId).includes(`"${t}"`)), `${id}: ${f.types} in ${z}`).toBe(true); }
  }, 120000);
  it('a rare mount drops from its own enemy, in its own zone, at level 60 only, and never twice', () => {
    const tries = (id: MountId, level: number, have: string[] = [], n0 = 20000) => { const f = mountDef(id).from!, zone = f.zones?.[0] ?? 'plains'; let n = 0; for (let i = 0; i < n0; i++) if (mountDrop(f.types[0], zone, level, have, i * 7919, id === 'argentcharger' ? 'paladin' : 'knight') === id) n++; return n / n0; };
    for (const id of RARE) {
      const f = mountDef(id).from!, others = RARE.filter(o => o !== id);
      const often = tries(id, RARE_MOUNT.level, others), rate = f.chance ?? RARE_MOUNT.chance;
      expect(often, id).toBeGreaterThan(rate * 0.5); expect(often, id).toBeLessThan(rate * 1.6);
      expect(tries(id, RARE_MOUNT.level - 1, [], 2000), id).toBe(0); expect(tries(id, RARE_MOUNT.level, [id], 2000), id).toBe(0);
      for (const t of f.types) expect(ENEMIES[t], `${id}: ${t}`).toBeTruthy(); for (const z of f.zones ?? []) expect(MAPS[z as keyof typeof MAPS], `${id}: ${z}`).toBeTruthy();
    }
    expect(mountDrop('boar', 'plains', 60, [], 1)).toBeNull();
  });
  it("each race's are sold in its own city alone: to its people at once, to its side once Exalted, never to the other", () => {
    const sells = (city: City, race: string) => new Set(soldIn(city, { cls: 'knight', race }).map(id => mountDef(id).kind));
    expect([...sells('kingsreach', 'nightelf')]).toEqual(['horse']); expect([...sells('ironforge', 'human')].sort()).toEqual(['ram', 'strider']);
    expect([...sells('orgrimar', 'tauren')].sort()).toEqual(['raptor', 'wolf']); expect([...sells('undercity', 'human')]).toEqual([]);
    for (const [kind, m] of Object.entries(RACE_MOUNTS)) {
      const id = FOR_SALE.find(x => mountDef(x).kind === kind && !mountDef(x).rep)!, side = homeSide(m.race);
      expect(soldAt(id)).toEqual([m.city]); expect(repOf(m.rep).side).toBe(side); expect(CITIES[side]).toContain(m.city);
      for (const race of [...SIDE_RACES.alliance, ...SIDE_RACES.horde]) {
        expect(wouldSell({ race }, id), `${race} ${id}`).toBe(race === m.race);
        expect(wouldSell({ race }, id, { reps: { [m.rep]: 41999 } })).toBe(race === m.race); expect(wouldSell({ race }, id, { reps: { [m.rep]: 42000 } })).toBe(homeSide(race) === side);
      }
    }
    // A Human and the Night Elves' (Steve's own example).
    const p = rider(SWIFT_LEVEL, { race: 'human', rides: true, swiftRides: true }); expect(buyMount(p, 'swiftmistsabre')).toBe(false); expect(p.gold).toBe(1e6); expect(buyMount(p, 'swiftmistsabre', { reps: { darnassus: 42000 } })).toBe(true);
  });
  it('fliers are sold in Shattrath and Dalaran alone, gryphons to the Alliance and wind riders to the Horde', () => {
    const at = (c: City, race: string) => soldIn(c, { race }).filter(id => !mountDef(id).rep).map(id => mountDef(id).kind);
    for (const [race, kind] of [['human', 'gryphon'], ['orc', 'wyvern']] as const) { expect(at('shattrath', race)).toEqual(Array(7).fill(kind)); expect(at('dalaran', race).sort()).toEqual([...Array(8).fill(kind), 'bear', 'mammoth'].sort()); }
  });
  it("a faction's 35 are bought at the standing WoW asks, and drop from nothing", () => {
    const theirs = MOUNT_IDS.filter(id => mountDef(id).rep); expect(theirs).toHaveLength(35);
    for (const id of theirs) { const { of, at } = mountDef(id).rep!; expect(mountDef(id).from).toBeUndefined(); expect(FOR_SALE).toContain(id);
      const race = repOf(of[0]).side === 'horde' ? 'orc' : 'human'; expect(repFor({ race }, id)).toEqual({ rep: of[0], at }); expect(wouldSell({ race }, id, { reps: { [of[0]]: REPUTATION.steps[at] - 1 } })).toBe(false); expect(wouldSell({ race }, id, { reps: { [of[0]]: REPUTATION.steps[at] } })).toBe(true); }
    // The Argent Tournament's ten: Exalted with the city even for its own people, and sold there.
    expect(repFor({ race: 'nightelf' }, 'swiftmoonsabre')).toEqual({ rep: 'darnassus', at: 4 }); expect(soldAt('swiftmoonsabre')).toEqual(['darnassus']); expect(soldAt('turbostrider')).toEqual(['ironforge']); expect(mayHave({ race: 'human' }, 'goldenkodo')).toBe(false);
    expect(repFor({ race: 'orc' }, 'cobalttalbuk')).toEqual({ rep: 'maghar', at: 4 }); expect(mayHave({ race: 'orc' }, 'wintersabre')).toBe(false); expect(soldAt('wintersabre')).toEqual(['darnassus']); expect(soldAt('blueray')).toEqual(['shattrath']); expect(soldAt('reddrake')).toEqual(['dalaran']);
  });
  it('every mount for sale is sold somewhere its side can go', () => { for (const id of FOR_SALE) for (const race of ['human', 'orc']) if (mayHave({ race }, id)) expect(soldAt(id).every(c => CITIES[homeSide(race)].includes(c)) && soldAt(id).length > 0, `${id} ${race}`).toBe(true); });
  it("a class's mounts are its own: no one else finds, buys, keeps or counts them", () => {
    const all = (cls: ClassId, race = 'human') => mountsFor({ cls, race }), taught: MountId[] = ['warhorse', 'charger', 'thalassianwarhorse', 'thalassiancharger', 'felsteed', 'dreadsteed', 'acherus'];
    expect(all('knight').filter(id => [...taught, 'wingedsteed', 'argentcharger'].includes(id))).toEqual([]);
    const more = (cls: ClassId, race?: string) => all(cls, race).filter(id => !all('knight', race).includes(id)).sort();
    expect(more('paladin')).toEqual(['argentcharger', 'charger', 'warhorse']); expect(more('paladin', 'bloodelf')).toEqual(['argentcharger', 'thalassiancharger', 'thalassianwarhorse']);
    expect(more('warlock')).toEqual(['dreadsteed', 'felsteed']); expect(more('dreadknight')).toEqual(['acherus', 'wingedsteed']); expect(more('mage')).toEqual([]);
    for (const id of taught) { expect(mountDef(id).from, id).toBeUndefined(); expect(FOR_SALE).not.toContain(id); }
    for (let i = 0; i < 5000; i++) expect(mountDrop('argent', 'icecrown', 60, [], i * 7919, 'mage')).not.toBe('argentcharger');
    expect(wouldSell({ cls: 'mage', race: 'human' }, 'wingedsteed')).toBe(false); expect(wouldSell({ cls: 'dreadknight', race: 'human' }, 'wingedsteed')).toBe(true); expect(soldAt('wingedsteed')).toEqual(['dalaran']);
    expect(rider(SWIFT_LEVEL, { rides: true, swiftRides: true, mounts: ['blackram', 'charger', 'wingedsteed'], mount: 'charger', found: { pets: [], mounts: ['charger', 'wingedsteed'] } })).toMatchObject({ mounts: ['blackram'], mount: 'blackram' });
    // Whoever has all theirs has the whole collection, and its achievement.
    const herd = achievementsOf('mage', 'alliance').find(a => a.id === 'found-all')!; expect(herd.parts!({ mounts: all('mage') } as never).every(p => p.done)).toBe(true);
  });
  it('one found is kept whether or not you can ride it, is never sold, and is ridden once you can', () => {
    const p = rider(SWIFT_LEVEL); expect(addMount(p, 'deathcharger')).toBe(true); expect(addMount(p, 'deathcharger')).toBe(false);
    expect(p.mount).toBeUndefined(); expect(buildOf(p).rides).toBe(false); expect(buildOf(p).mounts).toEqual(['deathcharger']);
    expect(buyRiding(p)).toBe(true); expect(parseProfile(JSON.stringify(p)).mount).toBeUndefined();
    expect(buyRiding(p, true)).toBe(true); expect(p.mount).toBe('deathcharger');
    expect(FOR_SALE).not.toContain('charger'); expect(buyMount(p, 'charger')).toBe(false);
  });
  it('you ride only under the open sky: in a dungeon, its courtyards and terraces', () => {
    for (const [k, names] of Object.entries(UNLIKE_THE_REST)) {
      expect(isRift(k as ZoneId), k).toBe(true);
      const places = zone(zoneSeed(7, k as ZoneId)).dungeons[0].places.map(p => p.name);
      for (const n of names) expect(places, `${k}: a place renamed or gone (outdoors.ts)`).toContain(n);
    }
    const at = (k: ZoneId, name: string) => { const seed = zoneSeed(7, k), p = zone(seed).dungeons[0].places.find(q => q.name === name)!; return { seed, pos: { x: p.x, z: p.z } }; };
    const rides = (k: ZoneId, name: string, mounted = false) => {
      const { seed, pos } = at(k, name), s = newGame(1, seed); s.level = MOUNT_LEVEL; s.enemies = []; s.camps.forEach(c => { c.status = 'cleared'; c.timer = 1e9; }); s.player.pos = { ...pos }; s.player.mounted = mounted;
      // (To and fro, so he stays in it.)
      let r = run(s, 2, { move: { x: 1, z: 0 } }); if (!mounted) for (let i = 0; i < 8; i++) r = run(r.s, secs(0.5), { move: { x: i % 2 ? 1 : -1, z: 0 } });
      return r.s.player.mounted;
    };
    expect(rides('scarletcathedral', 'The Chapel Gardens')).toBe(true); expect(rides('scarletcathedral', 'The Crimson Cathedral')).toBe(false);
    expect(rides('stratholmeliving', 'Market Row')).toBe(true); expect(rides('stratholmeliving', 'The Hall of Lights')).toBe(false);
    expect(rides('ragefire', 'Trogg Warrens')).toBe(false);
    // Riding in under a roof puts you on foot.
    expect(rides('scarletcathedral', 'The Crimson Cathedral', true)).toBe(false); expect(rides('scarletcathedral', 'The Chapel Gardens', true)).toBe(true);
    expect(outdoors(zoneSeed(7, 'town'), { x: 0, z: 0 })).toBe(true); expect(outdoors(zoneSeed(7, 'plains'), { x: 0, z: 0 })).toBe(true);
  }, 120000); // (lays the dungeons out: slow on a busy machine)
});
