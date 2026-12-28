import { describe, expect, it } from 'vitest';
import { emptyStats, getAccountStats, getStats, migrateStats, rollUp, track } from './stats';
import { ACHIEVEMENTS, pointsOf, worth } from './achievements';
import type { GameEvent, State } from '../engine/types';

describe('account stats', () => {
  it('roll every character up: counts summed, bests kept', () => {
    const a = rollUp(rollUp(emptyStats(), { timePlayed: 60, enemiesDefeated: 5, bestLevel: 7, fastestRun: 300, kills: { wolf: 3 }, zones: { cave: 1 } }), { timePlayed: 30, enemiesDefeated: 2, bestLevel: 4, fastestRun: 200, kills: { wolf: 1, rat: 1 }, zones: { cave: 2, swamp: 1 } });
    expect([a.timePlayed, a.enemiesDefeated, a.bestLevel, a.fastestRun, a.kills, a.zones]).toEqual([90, 7, 7, 200, { wolf: 4, rat: 1 }, { cave: 3, swamp: 1 }]);
  });
  it('keep the dungeons beaten, the rare elites and the villains by name, for the character and the account', () => {
    const s = { enemies: [{ id: 1, type: 'wolf', rare: 'Bushtail' }, { id: 2, type: 'wolf', named: 'Hogger' }], givers: [] } as unknown as State;
    const pos = { x: 0, z: 0 }, ev: GameEvent[] = [{ type: 'kill', id: 1, pos }, { type: 'kill', id: 2, pos }, { type: 'riftClear', pos, zone: 'crypt', id: 'crypt+' }];
    track(ev, s);
    for (const st of [getStats(), getAccountStats()]) { expect(st.riftZones).toEqual({ 'crypt+': 1 }); expect(st.rares).toEqual({ Bushtail: 1 }); expect(st.villains).toEqual({ Hogger: 1 }); }
    const a = rollUp(rollUp(emptyStats(), { bestRift: 4, rares: { Fenros: 1 } }), { bestRift: 9, rares: { Fenros: 2 } });
    expect([a.bestRift, a.rares]).toEqual([9, { Fenros: 3 }]);
  });
  it('count what the achievements ask for', () => {
    const s = (tick: number) => ({ tick, enemies: [], givers: [] }) as unknown as State, st = getStats(), pos = { x: 0, z: 0 }, kill = { type: 'kill', id: 1, pos } as const;
    const was = st.streak ?? 0;
    track([kill, kill], s(1000)); track([kill], s(1060)); track([kill], s(1300));
    expect([st.atOnce, st.streak]).toEqual([3, was + 4]);
    track([{ type: 'die', pos }, { type: 'riftClear', pos, zone: 'moltencore', id: 'moltencore' }, { type: 'riftClear', pos, zone: 'crypt', id: 'crypt+', clean: true }, { type: 'coin', amount: 40, pos }, { type: 'hit', id: 1, damage: 199.6, level: 60, pos, heavy: false, hitstop: 0, kind: 'strike', crit: false }] as GameEvent[], s(1400));
    expect([st.streak, st.bestStreak, st.coin, st.bigHit]).toEqual([0, was + 4, 40, 100]);
    expect([st.riftZones, st.cleanZones]).toEqual([{ 'crypt+': 1, moltencore: 1 }, { 'crypt+': 1, crypt: 1 }]);
    expect(rollUp(rollUp(emptyStats(), st), { riftZones: { crypt: 0 } }).riftZones).toEqual({ 'crypt+': 1, moltencore: 1, crypt: 0 });
  });
  it('add up the points of what is earned', () => {
    const [a, b] = ACHIEVEMENTS;
    expect(pointsOf({ [a.id]: 1, [b.id]: 2, gone: 3 })).toBe(worth(a) + worth(b));
  });

  it('bests by the rifts\' old numbers come down by nine, once; what was counted as rifts are dungeons now', () => {
    const old = { rifts: 4, dungeons: 2, bestRift: 14, cleanRift: 6, riftZones: { crypt: 14, nexus: 3 }, cleanZones: { crypt: 6 } }, now = migrateStats({ ...old });
    expect(now).toMatchObject({ dungeons: 6, bestRift: 5, cleanRift: 0, riftZones: { crypt: 5, nexus: 0 }, cleanZones: { crypt: 0 } });
    expect(migrateStats({ ...now })).toEqual(now); expect(migrateStats({ ...emptyStats(), bestRift: 7 }).bestRift).toBe(7);
    expect(migrateStats({ rungs: 2, bestRift: 5, rifts: 1 })).toMatchObject({ bestRift: 5, dungeons: 1 });
  });
});
