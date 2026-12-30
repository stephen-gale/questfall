import { barred } from '../engine/risen';
import { describe, expect, it } from 'vitest';
import { ACHIEVEMENTS, achievementsOf, pointsIn, BOSS_TYPES, CATEGORIES, FAMILIES, FOES, FOES_MET, IN_ORDER, REGIONS, newlyEarned, progressOf, tally, type Progress } from './achievements';
import { emptyStats, track, getAccountStats, getStats, checkAchievements, earnedBy, progress } from './stats';
import { parseProfile } from './profile';
import { newborn } from './roster';
import { ENEMY_NAMES, type EnemyType } from '../engine/tuning';
import { ZONES } from '../engine/world';
import { MAPS, hasQuests, isRift } from '../engine/maps';
import { ROAD, roadOf } from '../engine/rifts';
import { offLimits } from '../engine/maps/pact';
import { GUARDIANS, GUARDIAN_IDS, guardianIn } from '../engine/guardians';
import { ZONE_VILLAINS } from '../engine/villains';
import { ZONE_RARES, rareType } from '../engine/rares';
import { ARMOUR_SLOTS, CLASSES, SETS, epicItem, type Item } from '../engine/loot';
import { COMPANIONS, COMPANION_IDS } from '../engine/companions';
import { MOUNT_IDS, mountDef, mountsFor } from '../engine/mounts';
import { REP_MAX, repsOf } from '../engine/reputation';
import type { GameEvent, State } from '../engine/types';

const at = (over: Partial<Progress['stats']> = {}, level = 1): Progress => ({ stats: { ...emptyStats(), ...over }, level, worn: {} });

describe('achievements', () => {
  it('have unique ids, a known category and a goal', () => {
    expect(new Set(ACHIEVEMENTS.map(a => a.id)).size).toBe(ACHIEVEMENTS.length);
    for (const a of ACHIEVEMENTS) { expect(CATEGORIES.map(c => c.id)).toContain(a.cat); expect(a.goal).toBeGreaterThan(0); }
    for (const c of CATEGORIES) expect(ACHIEVEMENTS.some(a => a.cat === c.id), c.id).toBe(true);
  });
  it('put every enemy that is not a boss in exactly one family', () => {
    const all = Object.keys(ENEMY_NAMES) as EnemyType[];
    for (const t of all) expect(FAMILIES.filter(f => f.types.includes(t)).length + (BOSS_TYPES.includes(t) ? 1 : 0), t).toBe(1);
    expect(FOES.length + BOSS_TYPES.length).toBe(all.length);
  });
  it('a fresh character has none', () => expect(newlyEarned(at())).toEqual([]));
  it('read progress from what the stats already counted (and cap it at the goal)', () => {
    const p = at({ enemiesDefeated: 10500, kills: { wolf: 600, bear: 500, taragamon: 1 }, bossesSlain: 1 }, 24);
    const ids = newlyEarned(p).map(a => a.id);
    expect(ids).toEqual(expect.arrayContaining(['kills10000', 'thousand-beasts', 'boss-taragamon', 'level10', 'level20']));
    expect(ids).not.toContain('kills50000');
    expect(ids).not.toContain('level30');
    const k = ACHIEVEMENTS.find(a => a.id === 'kills50000')!;
    expect(progressOf(k, p)).toBe(10500);
    expect(progressOf(ACHIEVEMENTS.find(a => a.id === 'kills10000')!, p)).toBe(10000);
  });
  it('count the zones flown to and the quests handed in for each', () => {
    const half = Object.fromEntries(ZONES.filter(hasQuests).slice(0, 5).map(z => [z, 1]));
    const p = at({ zones: half, questZones: half, quests: 50 });
    expect(ACHIEVEMENTS.some(a => a.id === 'zones-all' || a.id.startsWith('zone-'))).toBe(false); // (flying to each zone went, for quests in each)
    expect(progressOf(ACHIEVEMENTS.find(a => a.id === 'quests-zones')!, p)).toBe(5);
    expect(progressOf(ACHIEVEMENTS.find(a => a.id === `zonequests-${ZONES[0]}`)!, p)).toBe(1);
    expect(newlyEarned(p).map(a => a.id)).toEqual(expect.arrayContaining(['quests50']));
  });
  it('count rare armour worn in every slot', () => {
    const blue = { id: 1, kind: 'head', name: 'x', level: 5, rarity: 'blue', suffixes: [], stats: {} } as const;
    const p: Progress = { ...at(), worn: { head: blue, shoulders: blue, chest: blue, hands: blue, legs: blue, feet: { ...blue, rarity: 'green' } } } as unknown as Progress;
    expect(progressOf(ACHIEVEMENTS.find(a => a.id === 'blue-set')!, p)).toBe(5);
  });
  it('tally what is earned per category', () => {
    const t = tally({ level10: 1, level20: 1, quests50: 1 }, 'character');
    expect(t.earned).toBe(2);
    expect(t.total).toBe(ACHIEVEMENTS.filter(a => a.cat === 'character').length);
    expect(tally({ level10: 1, quests50: 1 }).earned).toBe(2);
  });
  it('are earned from the game events, once each', () => {
    const s = { enemies: [], givers: [{ quest: 'bones', have: 0, status: 'done', where: 'cave' }] } as unknown as State;
    const ev: GameEvent[] = [{ type: 'flew', to: 'cave', name: 'Deepdelve' }, { type: 'discover', name: 'The Mine Head', xp: 5, pos: { x: 0, z: 0 } }, { type: 'questDone', id: 'bones', xp: 10, giver: 0 }, { type: 'pickup', id: 1, item: { id: 1, kind: 'head', name: 'x', level: 1, rarity: 'blue', suffixes: [], stats: {} } }];
    track(ev, s);
    const st = getStats();
    expect(checkAchievements(1, { worn: {} })).toEqual([]); // (nothing for a first quest or a first rare item)
    expect([st.zones.cave, st.quests, st.questZones.cave, st.blues, st.discovered]).toEqual([1, 1, 1, 1, 1]);
    for (let i = 1; i < 50; i++) track([ev[2]], s);
    expect(checkAchievements(1, { worn: {} }).map(a => a.id)).toEqual(['quests50']);
    expect(st.earned.quests50).toBeGreaterThan(0);
    expect(checkAchievements(1, { worn: {} })).toEqual([]);
  });
  it('have every zone, dungeon and raid in one region, and ask only for bosses that are in one', () => {
    for (const z of ZONES) expect(REGIONS.filter(r => r.zones.includes(z)).length, z).toBe(1);
    const asked = ACHIEVEMENTS.find(a => a.id === 'bosses-all')!;
    expect(asked.goal).toBe(GUARDIAN_IDS.filter(g => !barred(GUARDIANS[g].zone)).length); expect(achievementsOf('dreadknight').find(a => a.id === 'bosses-all')!.goal).toBe(GUARDIAN_IDS.length); // (the Scarlet Enclave is the Death Knight's alone)
    for (const z of ZONES) if ((MAPS[z].bosses?.length ?? 0) > 1) expect(ACHIEVEMENTS.find(a => a.id === `cleared-${z}`)?.goal, z).toBe(MAPS[z].bosses!.length); // (a raid cleared)
    for (const g of GUARDIAN_IDS) expect(ZONES as string[], g).toContain(GUARDIANS[g].zone);
  });
  it('ask for every kind of foe there is, those only in a zone\'s small camps too', () => {
    const bosses = new Set<string>(BOSS_TYPES), camped = Object.values(MAPS).flatMap(m => [...m.pockets, ...(m.bands ?? [])].map(p => p[0]));
    expect([...new Set(camped)].filter(t => !bosses.has(t) && !FOES_MET.includes(t))).toEqual([]);
  });
  it('can each be earned: a character with everything has them all', () => {
    const much = 1e11, all = (ks: readonly string[]) => Object.fromEntries(ks.map(k => [k, much]));
    const stats = { ...emptyStats(), ...Object.fromEntries(['enemiesDefeated', 'bossesSlain', 'crits', 'damageDealt', 'itemsFound', 'dodges', 'campsCleared', 'quests', 'blues', 'discovered', 'dungeons', 'chests', 'coin', 'epics', 'boards', 'interrupts', 'bigHit', 'atOnce', 'bestStreak'].map(k => [k, much])),
      kills: all(Object.keys(ENEMY_NAMES)), questZones: all(ZONES.filter(hasQuests)), riftZones: all(ROAD.map(st => st.id)), cleanZones: all(ZONES.filter(isRift)), explored: all(ZONES), rares: all(Object.values(ZONE_RARES).flat().map(r => r.name)), villains: all(Object.values(ZONE_VILLAINS).flat().map(v => v.name)), classes: all(CLASSES) };
    const worn = Object.fromEntries(ARMOUR_SLOTS.map((sl, i) => [sl, epicItem('knight', sl as Item['kind'], i, 3)]));
    const p: Progress = { stats, account: stats, level: 60, worn, bags: 99, rides: true, swiftRides: true, pets: [...COMPANION_IDS], mounts: [...MOUNT_IDS], looks: SETS.flatMap((_, t) => ARMOUR_SLOTS.map(sl => `${sl}:t${t}`)),
      reps: Object.fromEntries(repsOf('alliance').map(id => [id, REP_MAX])) };
    const got = new Set(newlyEarned(p));
    expect(ACHIEVEMENTS.filter(a => !got.has(a)).map(a => a.id)).toEqual([]);
    for (const a of ACHIEVEMENTS) if (a.parts) expect([a.id, a.parts(p).length, new Set(a.parts(p).map(x => x.name)).size]).toEqual([a.id, a.goal, a.goal]);
  });
  it('ask for real progress, not small steps (Steve 2026-12-27: "Make all the cuts")', () => {
    // (A first evening's play: what four bots had done by level 27 to 43, and a boss of each zone they were in.)
    const p = at({ enemiesDefeated: 1000, kills: { wolf: 500, zombie: 300, goblin: 200, hogger: 1, foereaper: 1, stitches: 1, fozruk: 1 }, bossesSlain: 6, quests: 45, crits: 1200, dodges: 98, itemsFound: 430, blues: 8, epics: 2, coin: 23000, damageDealt: 1.1e6, bigHit: 750, atOnce: 5, bestStreak: 240, interrupts: 58, campsCleared: 8, discovered: 45, chests: 1, dungeons: 1 }, 27);
    expect(newlyEarned({ ...p, bags: 2, rides: true }).map(a => a.id)).toEqual(['level10', 'level20', 'rides']);
    for (const z of ZONES) expect(ACHIEVEMENTS.some(a => a.id === `explore-${z}`), z).toBe(!isRift(z) && !barred(z, 'knight'));
  });
  it('ask the Death Knight only for the four tiers he has', () => {
    const his = achievementsOf('dreadknight'), sets = his.filter(a => /^set\d/.test(a.id));
    // (Nine fewer sets, the five levels he wakes past, and the other nine classes'.)
    expect(sets.map(a => a.name)).toEqual(['Tier 7', 'Tier 8', 'Tier 9', 'Tier 10']); expect(his.filter(a => !/enclave|valroth/.test(a.id)).length).toBe(ACHIEVEMENTS.length - 9 - 6 - 9); // (sets, what they wake past, the other classes' levels)
    expect(his.find(a => a.id === 'sets-all')!.goal).toBe(4); expect(tally({}, undefined, 'dreadknight').total).toBe(his.length); expect(pointsIn('dreadknight')).toBeLessThan(pointsIn('knight'));
    for (const a of his) expect(`${a.name} ${a.line} ${a.parts?.({ stats: emptyStats(), level: 60, worn: {}, cls: 'dreadknight' }).map(x => x.name).join() ?? ''}`, a.id).not.toMatch(/Tier [0-6]\b/);
    const p: Progress = { stats: emptyStats(), level: 60, worn: {}, cls: 'dreadknight', looks: [9, 10, 11, 12].flatMap(t => ARMOUR_SLOTS.map(sl => `${sl}:t${t}`)) };
    expect(newlyEarned(p).map(a => a.id)).toEqual(expect.arrayContaining(['set9', 'set12', 'sets-all']));
  });
  it('count a dungeon, and how far along the road', () => {
    const z = ZONES.find(z => isRift(z) && !MAPS[z].raid)!, p = at({ cleanZones: { [z]: 1 }, riftZones: { [z]: 1, [ROAD[30].id]: 1 }, dungeons: 1 });
    expect(['cleanrifts-in-dungeons', 'cleanrifts-all', 'dungeons50', 'road10'].map(id => progressOf(ACHIEVEMENTS.find(a => a.id === id)!, p))).toEqual([1, 1, 1, 2]);
  });
  it('ask nobody for a place their side never goes to, and each can still be earned (Steve 2026-12-28)', () => {
    for (const side of ['alliance', 'horde'] as const) {
      const his = achievementsOf('knight', side), shut = ZONES.filter(z => offLimits(z, side));
      expect(shut).toContain(side === 'horde' ? 'stockade' : 'ragefire');
      for (const z of shut) for (const id of [`explore-${z}`, `zonequests-${z}`, `rares-${z}`, `boss-${guardianIn(z)}`]) expect(his.some(a => a.id === id), id).toBe(false);
      const parts = (id: string) => his.find(a => a.id === id)!.parts!({ stats: emptyStats(), level: 60, worn: {}, side }).map(x => x.name);
      expect(parts('pets-all').length).toBe(COMPANION_IDS.length - (side === 'horde' ? 5 : 4)); expect(parts('bestiary').includes('Kolkar Mauler')).toBe(side === 'horde'); expect(parts('bestiary').includes('Harvest Watcher')).toBe(side === 'alliance');
      const road = roadOf(side).map(st => st.id), p: Progress = { stats: { ...emptyStats(), riftZones: Object.fromEntries(road.map(id => [id, 1])), cleanZones: Object.fromEntries(roadOf(side).map(st => [st.zone, 1])), explored: Object.fromEntries(ZONES.filter(z => !shut.includes(z)).map(z => [z, 1])) }, level: 60, worn: {}, side, reps: Object.fromEntries(repsOf(side).map(id => [id, REP_MAX])) };
      const got = newlyEarned(p).map(a => a.id); expect(got).toEqual(expect.arrayContaining(['road-all', 'cleanrifts-all', 'explore-all', 'exalted-cities', ...repsOf(side).map(id => `exalted-${id}`)]));
    }
  });
  it('ask everyone for all there is, and only for what somebody they can meet leaves (Steve 2026-12-30: each of the 20 can reach 100%)', () => {
    for (const side of ['alliance', 'horde'] as const) for (const cls of CLASSES) {
      const his = achievementsOf(cls, side), of = (id: string) => his.find(a => a.id === id)!.parts!({ stats: emptyStats(), level: 60, worn: {}, cls, side }).map(x => x.name);
      for (const id of ['sets-all', 'mounts-all', 'pets-all', 'exalted-all', 'villains-all', 'rares-all', 'bosses-all', 'road-all', 'explore-all']) expect(his.some(a => a.id === id), id).toBe(true);
      expect(of('exalted-all').length).toBe(repsOf(side).length);
      const goes = ZONES.filter(z => !offLimits(z, side) && !barred(z, cls)), lives = new Map(goes.map(z => [z as string, new Set<string>([...MAPS[z].pockets, ...(MAPS[z].bands ?? [])].map(p => p[0] as string).concat((MAPS[z].bosses ?? []).map(b => b[0]), guardianIn(z) ?? [], (ZONE_RARES[z] ?? []).map(rareType)))]));
      const met = (d: { zones?: readonly string[]; types: readonly string[] }) => goes.some(z => (!d.zones || d.zones.includes(z)) && d.types.some(t => lives.get(z)!.has(t)));
      const race = side === 'alliance' ? 'human' : cls === 'paladin' ? 'bloodelf' : 'orc', mounts = new Set(of('mounts-all')), pets = new Set(of('pets-all'));
      const lost = [...mountsFor({ cls, race }).filter(id => mounts.has(mountDef(id).name) && mountDef(id).from && !met(mountDef(id).from!)), ...COMPANION_IDS.filter(id => pets.has(COMPANIONS[id].name) && !met(COMPANIONS[id]))];
      expect(lost, `${cls} ${side}`).toEqual([]);
    }
  });
  it('come in the order you meet them: by level, then the raids, Outland and Northrend', () => {
    expect([...IN_ORDER].sort()).toEqual([...ZONES].sort());
    const at = (z: string) => ACHIEVEMENTS.findIndex(a => a.id === `boss-${z}`), order = ['ragefire', 'shadowfang', 'stratholmedead', 'moltencore', 'naxxramas', 'ramparts', 'karazhan', 'sunwell', 'utgardekeep', 'ulduar'].map(z => at(guardianIn(z as (typeof ZONES)[number])!));
    expect(order).not.toContain(-1); expect(order).toEqual([...order].sort((a, b) => a - b));
  });
  it('are each character\'s own: none for a new one of any class, whatever others have done or found', () => {
    const account = { ...emptyStats(), rares: { Bushtail: 1 }, classes: Object.fromEntries(CLASSES.map(c => [c, 60])), earned: { pets1: 1, 'class-mage': 1 } };
    for (const cls of CLASSES) {
      const p = parseProfile(newborn(cls), { pets: [...COMPANION_IDS], mounts: MOUNT_IDS.filter(id => mountDef(id).from) });
      expect(newlyEarned({ ...progress(p.level, p, emptyStats()), account }).map(a => a.id), cls).toEqual([]);
      expect(achievementsOf(cls).filter(a => a.cls).map(a => a.id)).toEqual([`class-${cls}`]);
    }
    // What others' finds had earned while they were shared goes; what's its own stays.
    const lent = earnedBy(60, { cls: 'mage', worn: {}, pets: ['cobra'], found: { pets: ['cobra'], mounts: [] } }, { ...emptyStats(), earned: { pets1: 5, pets5: 5, quests1: 5 } });
    expect(lent.pets1).toBe(5); expect(lent.quests1).toBe(5); expect(lent.pets5).toBeUndefined(); expect(ACHIEVEMENTS.some(x => x.id === 'classes60')).toBe(false);
    const got = checkAchievements(12, { cls: 'mage', worn: {}, pets: ['murky', 'cobra'], found: { pets: ['murky'], mounts: [] } }).map(a => a.id);
    expect(got).toEqual(expect.arrayContaining(['pets1', 'level10']));
    expect(getStats().earned.pets1).toBeGreaterThan(0); expect(getAccountStats().earned.pets1).toBeUndefined(); expect(getAccountStats().classes).toEqual({ mage: 12 });
  });
});

it("ask a character only for what their side can do: the other side's guards, and the zones and bosses its own quests send it to (Steve 2026-12-25)", () => {
  for (const side of ['alliance', 'horde'] as const) {
    const his = achievementsOf('knight', side), parts = (id: string) => his.find(a => a.id === id)!.parts!({ stats: { kills: {}, questZones: {} } } as unknown as Progress).map(x => x.name);
    expect(his.some(a => a.id === 'zonequests-durotar')).toBe(side === 'horde'); expect(his.some(a => a.id === 'zonequests-plains')).toBe(side === 'alliance');
    expect(parts('bestiary').includes('Orgrimmar Grunt')).toBe(side === 'alliance'); expect(parts('bestiary').includes('Stormwind City Guard')).toBe(side === 'horde');
    expect(parts('quests-zones')).not.toContain(side === 'horde' ? 'Elwynn Forest' : 'Durotar');
  }
});
