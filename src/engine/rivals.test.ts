import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { castName, step } from './sim';
import { standable, zone } from './world';
import { RIVALS, RIVAL_TYPES, rankAt, rankName, rollRival, type RivalType } from './rivals';
import { RIVAL } from './tuning';
import { idle, newGame, secs } from './testkit';
import type { GameEvent, State } from './types';

const alive = (s: State) => s.enemies.filter(e => e.state !== 'dead');
/** Out in the forest with its camps asleep, the next rival (of this class) as near as `m` metres. */
function wild(level = 30, type: RivalType = 'rivalwarrior', m = 0): State {
  const s = newGame(3, 7, { level });
  for (const c of s.camps) { c.status = 'cleared'; c.timer = 999; }
  const z = zone(s.worldSeed), at = z.camps.find(c => !c.boss && [0, 1, 2, 3, 4, 5, 6, 7].every(a => standable(z, { x: c.x + Math.sin(a * 0.785) * 8, z: c.z + Math.cos(a * 0.785) * 8 })))!;
  s.player.pos = { x: at.x, z: at.z }; s.enemies = [];
  s.rival = { m, who: { cls: RIVALS[type].cls, race: RIVALS[type].races[0], name: 'Grokmar', rank: 0, seed: 5 } };
  return s;
}
function until(s: State, done: (s: State, ev: GameEvent[]) => boolean, max = 60, each?: (s: State) => void) {
  const events: GameEvent[] = [];
  for (let k = 0; k < secs(max); k++) { each?.(s); const r = step(s, idle); s = r.state; events.push(...r.events); if (done(s, r.events)) break; }
  return { s, events };
}
const safe = (s: State) => { s.player.hp = s.player.maxHp; };

const was = RIVAL.on;
beforeEach(() => { RIVAL.on = true; }); afterEach(() => { RIVAL.on = was; });

describe('rival adventurers', () => {
  it('switched off, none comes and one left in a save goes', () => {
    const met = until(wild(30), s => s.enemies.some(e => e.rival), 5).s;
    RIVAL.on = false;
    const r = until(met, () => false, 1).s;
    expect(r.enemies.some(e => e.rival)).toBe(false); expect(r.rival).toBeUndefined();
    expect(until(wild(30), () => false, 5).events.some(e => e.type === 'rival')).toBe(false);
  });
  it('comes for you once you have gone far enough, never below his level', () => {
    const near = until(wild(30), s => s.enemies.some(e => e.rival), 5);
    expect(near.events.find(e => e.type === 'rival')).toMatchObject({ level: 30 });
    expect(near.s.rival!.m).toBeGreaterThanOrEqual(RIVAL.every[0] - 5); // (the next well off)
    for (const s of [wild(RIVAL.level - 1), wild(30, 'rivalmage', 50)]) expect(until(s, s => s.enemies.some(e => e.rival), 5).events.some(e => e.type === 'rival')).toBe(false);
  });
  it('stays out of the city', () => {
    const s = newGame(3, undefined, { level: 30 }); s.rival = wild().rival;
    if (zone(s.worldSeed).kind === 'town') expect(until(s, () => false, 5).events.some(e => e.type === 'rival')).toBe(false);
  });
  it('fights with his class’s own moves, whatever the class', () => {
    for (const t of RIVAL_TYPES) {
      const seen = new Set<string>();
      const r = until(wild(30, t), () => false, 45, s => { safe(s); const e = s.enemies.find(e => e.rival); if (e) { if (e.state !== 'idle') e.hp = Math.max(e.hp, e.maxHp * 0.4); if (e.move !== undefined && castName(e)) seen.add(castName(e)!); } });
      const names = RIVALS[t].moves.filter(m => m.kind === 'nova' || m.kind === 'bolt').map(m => m.name);
      expect([...seen].filter(n => names.includes(n)).length, t).toBeGreaterThan(0);
      if (RIVALS[t].pets) expect(r.s.enemies.some(e => e.owner), t).toBe(true);
    }
  });
  it('slain: an Honourable Kill, his gear in his body and his pet gone with him', () => {
    const r = until(wild(30, 'rivalhunter'), s => s.enemies.some(e => e.owner), 30, safe);
    r.s.enemies.find(e => e.rival)!.hp = 1;
    const k = until(r.s, (_, ev) => ev.some(e => e.type === 'honour'), 20, s => { safe(s); s.enemies.find(e => e.rival)!.pos = { x: s.player.pos.x + 1.2, z: s.player.pos.z }; });
    expect(k.events.find(e => e.type === 'honour')).toMatchObject({ kills: 1, rank: 'Private' });
    expect(k.s.recent.honour).toBe(1);
    const after = until(k.s, () => false, 0.5);
    expect(alive(after.s).filter(e => e.owner)).toEqual([]);
    const got = after.s.enemies.find(e => e.rival)?.loot ?? [];
    expect(JSON.stringify([got, k.events, after.events])).toMatch(/"rarity":"(blue|epic)"/); // (a rank gained)
  });
  it('falls back once you have fallen, and is gone when you release', () => {
    const r = until(wild(30), (_, ev) => ev.some(e => e.type === 'die'), 40, s => { if (s.enemies.some(e => e.state !== 'idle')) s.player.hp = 1; });
    expect(r.events.some(e => e.type === 'gloat')).toBe(true);
    const g = step(until(r.s, () => false, 3).s, { ...idle, release: true } as never).state;
    expect(alive(g).some(e => e.rival)).toBe(false);
  });
  it('keeps your Honourable Kills with the character', () => { expect(newGame(1, undefined, { recent: { ...newGame(1).recent, honour: 7 } }).recent.honour).toBe(7); });
  it('ranks climb and never fall; no two rivals running are of a class', () => {
    expect(rankName(0)).toBeUndefined(); expect(rankName(1)).toBe('Private'); expect(rankName(1e6)).toBe('Grand Marshal');
    for (let n = 1; n < 120; n++) expect(rankAt(n)).toBeGreaterThanOrEqual(rankAt(n - 1));
    let [who, seed] = rollRival(1, 40);
    for (let n = 0; n < 200; n++) { const [next, s] = rollRival(seed, 40, who); expect(next.cls).not.toBe(who.cls); expect(RIVALS[RIVAL_TYPES.find(t => RIVALS[t].cls === next.cls)!].races).toContain(next.race); who = next; seed = s; }
  });
});
