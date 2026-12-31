// What's left to do in a dungeon or raid, and when it's completed (dungeonLeft.ts).
import { describe, expect, it } from 'vitest';
import { ZONE_VILLAINS, villainsIn } from '../engine/villains';
import { bossesAt, completed, doneOf, dropsAt, tallies, zoneTallies, type Found } from './dungeonLeft';
import { CLASSES } from '../engine/loot';
import { ROAD, stepOf } from '../engine/rifts';
import { hasQuests, mapOf } from '../engine/maps';
import { mapFor } from '../engine/maps/pact';
import { GUARDIANS } from '../engine/guardians';
import { ZONES } from '../engine/world';
import { ZONE_RARES } from '../engine/rares';
import { COMPANION_IDS } from '../engine/companions';
import { MOUNT_IDS } from '../engine/mounts';

const none = (): Found => ({ cls: 'knight', recent: {}, kills: {}, piece: () => false });
/** Everything there is, done and found. */
const all = (): Found => ({
  villains: Object.fromEntries(Object.values(ZONE_VILLAINS).flat().map(v => [v.name, 1])),
  cls: 'knight', recent: { rifts: ROAD.map(s => s.id), places: Object.fromEntries(ROAD.map(s => [s.zone, [...Array(mapOf(s.zone)!.marks.length + 1).keys()]])) },
  kills: Object.fromEntries(ROAD.flatMap(s => mapOf(s.zone)!.bosses?.map(b => [b[0], 1]) ?? [])), rares: Object.fromEntries(Object.values(ZONE_RARES).flat().map(r => [r.name, 1])),
  pets: COMPANION_IDS, mounts: MOUNT_IDS, piece: () => true,
});
const kinds = (id: string) => Object.fromEntries(tallies(stepOf(id)!, none()).map(t => [t.kind, t.of]));

describe("what's left in a dungeon", () => {
  it('every one starts with something to do and can be completed', () => {
    for (const st of ROAD) { expect(completed(st, none()), st.id).toBe(false); expect(completed(st, all()), st.id).toBe(true); }
  });
  it('counts only what a place has: no set before Tier 0, a companion or mount only where it drops nowhere else, never its places', () => {
    expect(kinds('ragefire')).toEqual({ bosses: 4 });
    for (const st of ROAD) expect(kinds(st.id).places, st.id).toBeUndefined();
    expect(kinds('gnomeregan').pets).toBe(6); // (Lil' Smoky, the Mechanopeep, Crashin' Thrashin' Robot, and the leper gnomes' three)
    expect(kinds('stockade').mounts).toBeUndefined(); expect(kinds('stratholmedead').mounts).toBe(1);
    expect(kinds('blackrockdepths').set).toBeUndefined(); expect(kinds('stratholmedead').set).toBe(3); /* (legs, gauntlets and belt) */ expect(kinds('icecrowncitadel').bosses).toBeGreaterThan(5);
  });
  it('one thing missing leaves it uncompleted: a set piece, a companion, a mount, a raid\'s boss, or its second time round', () => {
    const mc = stepOf('moltencore')!;
    expect(completed(mc, { ...all(), piece: k => k !== 'head' })).toBe(false);
    expect(completed(mc, { ...all(), kills: {} })).toBe(false);
    expect(completed(stepOf('gnomeregan')!, { ...all(), pets: [] })).toBe(false); expect(completed(stepOf('stratholmedead')!, { ...all(), mounts: [] })).toBe(false);
    const once = all(); once.recent.rifts = ['crypt'];
    expect(completed(stepOf('crypt')!, once)).toBe(true); expect(completed(stepOf('crypt+')!, once)).toBe(false);
  });
});

describe("what's left in a zone", () => {
  const wild = ZONES.filter(hasQuests), of = (k: (typeof wild)[number]) => Object.fromEntries(zoneTallies(k, 'alliance', none()).map(t => [t.kind, t.of]));
  it('every one can be completed, by either side, and starts at nothing', () => {
    for (const k of wild) for (const side of ['alliance', 'horde'] as const) {
      const f = { ...all(), kills: Object.fromEntries(Object.keys(GUARDIANS).map(g => [g, 1])), recent: { places: { [k]: [...Array(mapFor(k, side).marks.length + 1).keys()] } } };
      expect(doneOf(zoneTallies(k, side, none())), k).toBe(0); expect(doneOf(zoneTallies(k, side, f)), k).toBe(100);
    }
  });
  it('counts whatever its own mobs can leave, there alone or not', () => {
    expect(of('wetlands').pets).toBeGreaterThanOrEqual(2); // (the Crimson Whelpling and the Razormaw Hatchling)
    expect(of('teldrassil').pets).toBeGreaterThanOrEqual(2);
  });
  it('counts its named villains, those a side fights', () => {
    for (const k of wild) for (const side of ['alliance', 'horde'] as const) expect(zoneTallies(k, side, none()).find(t => t.kind === 'villains')?.of ?? 0, k).toBe(villainsIn(k, side).length);
    expect(villainsIn('nagrand', 'horde').length).toBeGreaterThan(3);
  });
  it('is never 100% with one thing missing', () => {
    expect(doneOf([{ kind: 'places', got: 299, of: 300 }])).toBe(99);
  });
  it("lists every boss's drops, not only the last's, with the set pieces they and the packs leave", () => {
    for (const st of ROAD) for (const cls of CLASSES) {
      const all = dropsAt(st, cls);
      expect(all.filter(l => l.as === 'boss').map(l => l.who).sort(), st.id).toEqual([...bossesAt(st.zone)].sort());
      for (const l of all) if (l.as === 'boss') for (const a of l.arms) expect(a.from, a.name).toContain(l.who);
      expect(new Set(all.flatMap(l => l.pieces.map(d => `${d.set} ${d.kind}`))).size, st.id).toBe(tallies(st, { ...none(), cls }).find(t => t.kind === 'set')?.of ?? 0);
    }
    expect(dropsAt(stepOf('cave')!, 'knight').filter(l => l.arms.length).length).toBeGreaterThan(3); // (The Deadmines)
    expect(dropsAt(stepOf('stratholmeliving')!, 'mage').filter(l => l.as !== 'boss').map(l => l.who)).toEqual(['Skul', 'Hearthsinger Forresten', 'trash']);
  });
});
