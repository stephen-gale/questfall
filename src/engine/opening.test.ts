// A new character's first quest (OPENING), and packs that grow with your level (ARPG.pack).
import { describe, expect, it } from 'vitest';
import { boardAt, hereKind, homeOf, packSize, questDef, trainerOf } from './sim';
import { mods } from './talents';
import { ZONES, standable, zone, zoneSeed } from './world';
import { inTown } from './town';
import { RACES, RACE_CITY, homeSeed } from '../ui/races';
import { startsIn } from '../ui/profile';
import { hasQuests } from './maps';
import { questsFor } from './maps/pact';
import { cityOf, seedFor } from './sides';
import { CLASS_ABILITIES, HEARTH, MONEY, ZONE_LEVEL } from './tuning';
import { byBoard, newGame, run, secs } from './testkit';

describe('packs, and the opening (Steve 2026-12-23 and 25)', () => {
  it('out in the zones beasts and heavies stand alone, folk in twos and threes; in a dungeon packs grow with your level', () => {
    expect((['wolf', 'bear', 'ogre', 'kodo', 'treant'] as const).map(t => packSize(t, 60))).toEqual([1, 1, 1, 1, 1]);
    expect((['orc', 'quilboar', 'harpy', 'kobold', 'murloc', 'imp'] as const).map(t => packSize(t, 60))).toEqual([2, 2, 2, 3, 3, 3]);
    expect([1, 29, 30, 60].map(l => packSize('wolf', l, true))).toEqual([2, 2, 3, 3]); expect(packSize('ogre', 60, true)).toBe(2); expect(packSize('hogger', 60, true)).toBe(1);
  });
  const start = (seed: number, k: 'plains' | 'teldrassil' | 'dunmorogh' | 'durotar' | 'mulgore' | 'tirisfal' = 'plains') => byBoard(seed, k, { level: 1, xp: 0, cls: 'knight', trained: [], ranks: {} }, seedFor(7, questsFor(k, 'alliance') ? 'alliance' : 'horde'));
  it('a new character has one move, and in every starting zone three quests to slay or loot from the slain', () => {
    for (const k of ZONES.filter(k => hasQuests(k) && ZONE_LEVEL[k] === 1)) for (let seed = 1; seed <= 6; seed++) {
      const s = start(seed, k as 'plains');
      expect(CLASS_ABILITIES.knight.filter(id => mods(s).knows(id)).sort()).toEqual(['charge']);
      expect(s.givers).toHaveLength(3);
      for (const g of s.givers) { const q = questDef(s, g.quest); expect(['slay', 'collect'], k).toContain(q.kind); expect(q.assault).toBeUndefined(); expect(g.where).toBe(k); }
    }
  });
  it('a new character of any race is set down in their own starting zone\'s settlement, its board stocked and the city a Hearthstone away', () => {
    for (const race of RACES) {
      const k = startsIn({ level: 1, race }), s = newGame(5, zoneSeed(homeSeed(7, race), k), { cls: 'knight', trained: [], ranks: {}, lands: true, city: RACE_CITY[race] }), z = zone(s.worldSeed), at = boardAt(s)!;
      expect(ZONE_LEVEL[k as 'plains'], race).toBe(1); expect(z.kind).toBe(k); expect(s.questZone).toBe(k); expect(inTown(z.town!, s.player.pos), race).toBe(true);
      expect(s.player.pos).toEqual(z.flight.land); expect(s.camps.some(c => c.swarm), race).toBe(true); expect(Math.hypot(at.x - s.player.pos.x, at.z - s.player.pos.z), race).toBeLessThan(40);
      expect(homeOf(s), race).toBe(k); // (no city, nor its flight master, till they've been to a board)
      s.player.pos = { x: at.x, z: at.z + 2 }; const r = run(s, 30, { board: k }); expect(r.s.givers.filter(g => g.status === 'taken' && g.where === k), race).toHaveLength(3); expect(homeOf(r.s)).toBe('town'); expect(cityOf(r.s.townSeed), race).toBe(RACE_CITY[race]);
      const home = run(r.s, secs(HEARTH.cast + 1), { hearth: true }).s; expect(hereKind(home), race).toBe('town'); expect(trainerOf(home), race).toBeTruthy(); // (out of the settlement and into their own capital)
    }
    expect(startsIn({ level: 2, race: 'orc' })).toBe('town'); expect(startsIn({ level: 55, asleep: true })).toBe('enclave');
  }, 30_000); // (ten races' zones and cities laid out)
  it('the first camp of the first quest is an easy one, once, its last dropping the copper for a second move', () => {
    let r = run(start(3), 1, { board: 'plains' }); expect(r.s.givers.every(g => g.status === 'taken')).toBe(true);
    const c = r.s.camps.filter(c => c.swarm); expect(c).toHaveLength(1);
    const d = zone(r.s.worldSeed).camps.find(x => x.id === c[0].id)!;
    r.s.player.pos = { x: d.x + 12, z: d.z }; r = run(r.s, 1);
    const mine = () => r.s.enemies.filter(e => e.camp === d.id && e.state !== 'dead');
    expect(mine()).toHaveLength(packSize(d.enemies[0], 1)); expect(mine().every(e => e.weak && standable(zone(r.s.worldSeed), e.pos))).toBe(true);
    // Cut down one by one: the coin comes with the last, and it's an ordinary camp from then on.
    let coin = 0; r.s.player.pos = { x: d.x, z: d.z };
    for (let n = 0; n < 60 && mine().length; n++) { for (const e of mine()) e.hp = 1; r.s.player.hp = r.s.player.maxHp; r.s.fx = { ...r.s.fx, expertise: 1 }; r = run(r.s, secs(1), { strike: true }); coin += r.events.filter(e => e.type === 'coin').reduce((t, e) => t + (e.type === 'coin' ? e.amount : 0), 0); }
    expect(mine()).toHaveLength(0); expect(coin).toBeGreaterThanOrEqual(MONEY.train(2));
    expect(r.s.givers.some(g => g.have > 0)).toBe(true); // (each has the quest's item)
    expect(r.s.opened).toBe(true); expect(r.s.camps.some(c => c.swarm)).toBe(false);
  });
});
