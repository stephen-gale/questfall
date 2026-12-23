// Mounts (mounts.ts): how fast each goes, what riding and each one cost, and that every one can be had and drawn.
import { describe, expect, it } from 'vitest';
import { MOUNT_IDS, mountDef, mountPrice } from './mounts';
import { mods } from './talents';
import { MONEY, MOUNT_LEVEL, PLAYER, SWIFT_LEVEL } from './tuning';
import { newGame, run, secs } from './testkit';
import { buyMount, buyRiding, buildOf, parseProfile } from '../ui/profile';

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
    const first = { ...p }; expect(buyMount(first, 'timberwolf')).toBe(true); expect([first.mounts, first.mount, buildOf(first).rides]).toEqual([['timberwolf'], 'timberwolf', true]);
    expect(buyRiding(p)).toBe(false); expect(buyRiding(p, true)).toBe(false);
    p.level = SWIFT_LEVEL;
    expect(buyRiding({ ...p, gold: MONEY.swiftRiding - 1 }, true)).toBe(false);
    expect(buyRiding(p, true)).toBe(true); expect(p.gold).toBe(1e6 - MONEY.riding - MONEY.swiftRiding);
  });
  it('a mount needs its riding and its price, is bought once, and is the one ridden from then on', () => {
    const p = rider(SWIFT_LEVEL, { rides: true });
    expect(buyMount(p, 'swiftmistsabre')).toBe(false);
    expect(buyMount(rider(SWIFT_LEVEL), 'frostram')).toBe(false);
    p.gold = mountPrice('frostram'); expect(buyMount(p, 'frostram')).toBe(true);
    expect([p.gold, p.mount]).toEqual([0, 'frostram']);
    p.gold = 1e6; expect(buyMount(p, 'frostram')).toBe(false);
    p.swiftRides = true; expect(buyMount(p, 'swiftmistsabre')).toBe(true);
    expect(newGame(1, 7, buildOf(p)).mount).toBe('swiftmistsabre');
  });
  it('whoever could ride before mounts came has the Brown Horse; anything unknown is dropped', () => {
    expect(rider(50, { rides: true })).toMatchObject({ mounts: ['brownhorse'], mount: 'brownhorse' });
    expect(rider(50, { rides: undefined })).toMatchObject({ rides: true, mount: 'brownhorse' });
    expect(rider(20).mounts).toEqual([]); expect(rider(20).mount).toBeUndefined();
    expect(rider(50, { rides: true, mounts: ['blackram', 'toString', 'nope'], mount: 'nope' })).toMatchObject({ mounts: ['blackram'], mount: 'blackram' });
    expect(rider(60, { rides: true, mounts: ['brownhorse', 'swiftvioletraptor'], mount: 'swiftvioletraptor' })).toMatchObject({ mounts: ['brownhorse', 'swiftblueraptor'], mount: 'swiftblueraptor' });
  });
  it('every one has its own name and its picture, and each kind comes both ordinary and swift', () => {
    expect(new Set(MOUNT_IDS.map(id => mountDef(id).name)).size).toBe(MOUNT_IDS.length);
    for (const id of MOUNT_IDS) expect(pictures.some(p => p.endsWith(`/${id}.webp`)), id).toBe(true);
    for (const k of new Set(MOUNT_IDS.map(id => mountDef(id).kind))) expect(new Set(MOUNT_IDS.filter(id => mountDef(id).kind === k).map(id => !!mountDef(id).swift)).size, k).toBe(2);
  });
});
