// Stepping about never saves you from a blow or a shot, nor a mob from yours: the hit table alone does (Steve 2026-12-27).
import { describe, expect, it } from 'vitest';
import { arena, idle, run, secs } from './testkit';
import { step } from './sim';
import { ENEMIES, type EnemyType } from './tuning';
import type { GameEvent, State, Vec } from './types';

const BARE = { dodge: -1, parry: -1, block: -1 };
const OUTCOME = ['hurt', 'dodge', 'parry', 'blocked'];
/** One of `type`, `z` m off, about to attack someone who can't fall. */
const facing = (type: EnemyType, z: number, fx: object = BARE): State => {
  const s = arena([type, 0, z]), e = s.enemies[0]; e.cd = 0; e.hp = e.maxHp = 1e9; s.player.hp = s.player.maxHp = 1e7; s.fx = { ...s.fx, ...fx }; return s;
};
/** Ways to step out of it: off at a run, round it, and to and fro. */
const STEPS: Record<string, (k: number, away: Vec) => Vec> = {
  away: (_, a) => a, round: (_, a) => ({ x: a.z, z: -a.x }), about: (k, a) => (k % 40 < 20 ? { x: a.z, z: -a.x } : { x: -a.z, z: a.x }),
};
/** Steps from the moment it begins its attack till `over`. */
function stepping(s: State, how: keyof typeof STEPS, over: (ev: GameEvent[]) => boolean) {
  for (let k = 0; k < 600 && s.enemies[0].state !== 'windup'; k++) s = step(s, idle).state;
  expect(s.enemies[0].state).toBe('windup');
  const all: GameEvent[] = [];
  for (let k = 0; k < secs(9) && !over(all); k++) {
    const e = s.enemies[0].pos, p = s.player.pos, l = Math.hypot(p.x - e.x, p.z - e.z) || 1;
    const r = step(s, { ...idle, move: STEPS[how](k, { x: (p.x - e.x) / l, z: (p.z - e.z) / l }) }); s = r.state; all.push(...r.events);
  }
  return { s, all };
}
const settled = (ev: GameEvent[]) => ev.some(e => OUTCOME.includes(e.type));

describe('stepping aside saves nobody', () => {
  for (const how of Object.keys(STEPS)) {
    it(`a blow begun in reach lands (${how}), a quick one, a slow heavy one and a narrow thrust`, () => {
      for (const type of ['goblin', 'brute', 'warlord'] as const) expect(stepping(facing(type, -1.6), how, settled).all.some(e => e.type === 'hurt'), type).toBe(true);
    });
    it(`a shot let go lands (${how})`, () => {
      for (const type of ['scarletmarksman', 'banditmage'] as const) expect(stepping(facing(type, -8), how, settled).all.some(e => e.type === 'hurt'), type).toBe(true);
    });
    it(`a pack leader's great blow lands (${how})`, () => {
      const s = facing('orc', -1.6); s.enemies[0].lead = true; s.enemies[0].cds = [0];
      const r = stepping(s, how, ev => ev.some(e => e.type === 'move' && e.at === 'land'));
      expect(r.all.some(e => e.type === 'hurt')).toBe(true);
    });
  }
  it('standing or running, you dodge just as often', () => {
    const share = (move: (k: number) => Vec) => {
      let s = arena(['brute', 0, -9]), n = 0, dodged = 0; s.enemies[0].state = 'stunned'; s.enemies[0].t = 999; s.player.hp = s.player.maxHp = 1e7; s.fx = { ...s.fx, ...BARE, dodge: 0.2 };
      for (let k = 0; k < 7200; k++) {
        const p = s.player.pos; if (k % 24 === 0) s.shots.push({ id: 5000 + k, kind: 'bolt', mine: false, owner: 1, pos: { x: p.x, z: p.z - 2 }, vel: { x: 0, z: 12 }, damage: 5, life: 3, pierce: 0, hit: [] });
        const r = step(s, { ...idle, move: move(k) }); s = r.state; s.player.hp = s.player.maxHp; for (const e of r.events) if (OUTCOME.includes(e.type)) { n++; if (e.type === 'dodge') dodged++; }
      }
      expect(n).toBeGreaterThan(290); return dodged / n; // (every one of the 300 settled)
    };
    const still = share(() => ({ x: 0, z: 0 })), about = share(k => (k % 120 < 60 ? { x: 1, z: 0 } : { x: -1, z: 0 }));
    expect(still).toBeGreaterThan(0.1); expect(Math.abs(still - about)).toBeLessThan(0.12);
  });
  it('one left behind makes no blow at the air: it comes after you again', () => {
    let s = facing('goblin', -1.6); for (let k = 0; k < 600 && s.enemies[0].state !== 'windup'; k++) s = step(s, idle).state;
    s.player.pos = { x: s.player.pos.x, z: s.player.pos.z + 9 }; s.enemies[0].slow = 5; // (blinked away, it chilled)
    const r = run(s, secs(ENEMIES.goblin.windup * 2) + 5);
    expect(r.events.some(e => e.type === 'enemySwing' || e.type === 'hurt')).toBe(false);
  });
  it('your Auto Shot follows its target, past any other', () => {
    const s = arena(['goblin', 0, -12], ['goblin', 0, -5]); s.cls = 'archer'; s.fx = { ...s.fx, expertise: 1 };
    s.enemies.forEach(e => { e.hp = e.maxHp = 1e6; e.state = 'stunned'; e.t = 99; }); s.player.auto = true; s.player.target = 1;
    s.shots.push({ id: 900, kind: 'arrow', mine: true, owner: 0, pos: { ...s.player.pos }, vel: { x: 0, z: -30 }, damage: 5, life: 3, pierce: 0, hit: [], target: 1 }); s.player.shotT = 9;
    s.enemies[0].pos = { x: s.enemies[0].pos.x + 5, z: s.enemies[0].pos.z }; // (stepped aside as it flew)
    const hits = run(s, secs(1)).events.filter(e => e.type === 'hit' && e.kind !== 'pet');
    expect(hits.length).toBeGreaterThan(0); expect((hits[0] as { id: number }).id).toBe(1);
  });
});
