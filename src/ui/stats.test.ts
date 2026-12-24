import { describe, expect, it } from 'vitest';
import { emptyStats, getAccountStats, getStats, migrateStats, rollUp, track } from './stats';
import { ACHIEVEMENTS, pointsOf, worth } from './achievements';
import type { GameEvent, State } from '../engine/types';

describe('account stats', () => {
  it('roll every character up: counts summed, bests kept', () => {
    const a = rollUp(rollUp(emptyStats(), { timePlayed: 60, enemiesDefeated: 5, bestLevel: 7, fastestRun: 300, kills: { wolf: 3 }, zones: { cave: 1 } }), { timePlayed: 30, enemiesDefeated: 2, bestLevel: 4, fastestRun: 200, kills: { wolf: 1, rat: 1 }, zones: { cave: 2, swamp: 1 } });
    expect([a.timePlayed, a.enemiesDefeated, a.bestLevel, a.fastestRun, a.kills, a.zones]).toEqual([90, 7, 7, 200, { wolf: 4, rat: 1 }, { cave: 3, swamp: 1 }]);
  });
  it('keep the hardest rift and the rare elites by name, for the character and the account', () => {
    const s = { enemies: [{ id: 1, type: 'wolf', rare: 'Bushytail' }, { id: 2, type: 'wolf' }], givers: [] } as unknown as State;
    const pos = { x: 0, z: 0 }, ev: GameEvent[] = [{ type: 'kill', id: 1, pos }, { type: 'kill', id: 2, pos }, { type: 'riftClear', pos, zone: 'crypt', tier: 7 }, { type: 'riftClear', pos, zone: 'crypt', tier: 3 }];
    track(ev, s);
    for (const st of [getStats(), getAccountStats()]) { expect(st.bestRift).toBe(7); expect(st.rares).toEqual({ Bushytail: 1 }); }
    const a = rollUp(rollUp(emptyStats(), { bestRift: 4, rares: { Fenras: 1 } }), { bestRift: 9, rares: { Fenras: 2 } });
    expect([a.bestRift, a.rares]).toEqual([9, { Fenras: 3 }]);
  });
  it('count what the achievements ask for', () => {
    const s = (tick: number) => ({ tick, enemies: [], givers: [] }) as unknown as State, st = getStats(), pos = { x: 0, z: 0 }, kill = { type: 'kill', id: 1, pos } as const;
    const was = st.streak ?? 0;
    track([kill, kill], s(1000)); track([kill], s(1060)); track([kill], s(1300));
    expect([st.atOnce, st.streak]).toEqual([3, was + 4]);
    track([{ type: 'die', pos }, { type: 'riftClear', pos, zone: 'crypt', tier: 20 }, { type: 'riftClear', pos, zone: 'crypt', tier: 12, clean: true }, { type: 'coin', amount: 40, pos }, { type: 'hit', id: 1, damage: 99.6, pos, heavy: false, hitstop: 0, kind: 'strike', crit: false }] as GameEvent[], s(1400));
    expect([st.streak, st.bestStreak, st.bestRift, st.cleanRift, st.coin, st.bigHit]).toEqual([0, was + 4, 20, 12, 40, 100]);
    expect([st.riftZones, st.cleanZones]).toEqual([{ crypt: 20 }, { crypt: 12 }]);
    expect(rollUp(rollUp(emptyStats(), st), { riftZones: { crypt: 30 } }).riftZones).toEqual({ crypt: 30 });
  });
  it('add up the points of what is earned', () => {
    const [a, b] = ACHIEVEMENTS;
    expect(pointsOf({ [a.id]: 1, [b.id]: 2, gone: 3 })).toBe(worth(a) + worth(b));
  });

  it('bests by the rifts\' old numbers come down by nine, once; the Meeting Stone\'s dungeons count apart', () => {
    const old = { bestRift: 14, cleanRift: 6, riftZones: { crypt: 14, nexus: 3 }, cleanZones: { crypt: 6 } }, now = migrateStats({ ...old });
    expect(now).toMatchObject({ bestRift: 5, cleanRift: 0, riftZones: { crypt: 5, nexus: 0 }, cleanZones: { crypt: 0 } });
    expect(migrateStats({ ...now })).toEqual(now); expect(migrateStats({ ...emptyStats(), bestRift: 7 }).bestRift).toBe(7);
    const st = getStats(), was = [st.rifts, st.bestRift, st.dungeons ?? 0];
    track([{ type: 'riftClear', pos: { x: 0, z: 0 }, tier: 0, zone: 'ragefire', clean: true }], { tick: 1, enemies: [] } as never);
    expect([st.rifts, st.bestRift, st.dungeons]).toEqual([was[0], was[1], was[2]! + 1]); expect(st.riftZones!.ragefire).toBe(0);
  });
});
