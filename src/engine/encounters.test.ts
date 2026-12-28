import { describe, expect, it } from 'vitest';
import { CHAMPIONS, DREAM, FIGHTS, FOES, GUNSHIP, SHIPS, fightName, teamOf, type FightId } from './encounters';
import { GUARDIANS } from './guardians';
import { ROAD } from './rifts';
import { standable, zone, zoneSeed } from './world';
import { padsHere, questWay, step, stoneAt } from './sim';
import { otherSide, seedFor, type Faction } from './sides';
import { ENEMIES } from './tuning';
import type { Enemy, State } from './types';
import { idle, newGame, sure } from './testkit';

const up = (s: State) => s.enemies.filter(e => e.foe && e.state !== 'dead');
/** Come to a fight in its raid, its other mobs away and you too tough to fall. */
function come(boss: FightId, side: Faction = 'alliance'): State {
  let s = newGame(5, zoneSeed(seedFor(7, side), 'town'), { level: 60 }); s.recent.road = ROAD[ROAD.length - 1].id;
  s.player.pos = { ...stoneAt(s)! };
  s = step(s, { ...idle, rift: { id: ROAD.find(st => st.zone === GUARDIANS[boss].zone)!.id }, riftAny: true }).state;
  const def = zone(s.worldSeed).camps.find(c => c.enemies[0] === boss)!;
  s.enemies = []; for (const c of s.camps) if (c.id !== def.id) { c.status = 'cleared'; c.timer = 1e9; }
  s.player.pos = { x: def.x, z: def.z + 4 };
  return on(s, 60);
}
const on = (s: State, ticks: number, each?: (s: State) => void) => { for (let k = 0; k < ticks; k++) { s.player.hp = s.player.maxHp = 1e6; each?.(s); s = step(s, idle).state; } return s; };
/** One of them slain, by your own weapon. */
function slay(s: State, which: (e: Enemy) => boolean = () => true): State {
  const e = up(s).find(which)!; expect(e).toBeTruthy();
  for (let k = 0; k < 900; k++) {
    const o = s.enemies.find(o => o.id === e.id); if (!o || o.state === 'dead') return s;
    s = on(s, 1, s => { sure(s); const o = s.enemies.find(o => o.id === e.id)!; o.hp = Math.min(o.hp, 1); s.player.target = o.id; s.player.auto = true; if (s.player.action.kind === 'none') s.player.pos = { x: o.pos.x + 1.2, z: o.pos.z }; });
  }
  throw Error(`${e.foe} won't fall`);
}
const won = (s: State, boss: FightId) => { expect(s.fight).toBeUndefined(); expect(s.killsBy[boss]).toBe(1); expect(s.loot.length).toBeGreaterThan(0); expect(on(s, 120).fight, 'never again').toBeUndefined(); };

describe('the raids\' fights that aren\'t one boss', () => {
  it('everyone in them has a kind, moves of his own name and a share of the boss', () => {
    for (const [name, f] of Object.entries(FOES)) { expect(ENEMIES[f.type], name).toBeTruthy(); expect(f.hp, name).toBeGreaterThan(0); for (const m of f.moves ?? []) expect(m.kind, `${name} calls none`).not.toBe('call'); }
    for (const w of DREAM.waves.flat()) expect(FOES[w].gives, w).toBeGreaterThan(0);
    for (const side of ['alliance', 'horde'] as Faction[]) for (const n of [...SHIPS[side].boarders, SHIPS[side].mage, SHIPS[side].shooter, SHIPS[side].captain]) expect(FOES[n], n).toBeTruthy();
  });
  it('a side sends fourteen champions, WoW\'s, and six fight: two of them healers', () => {
    for (const side of ['alliance', 'horde'] as Faction[]) {
      expect(new Set(CHAMPIONS[side].map(c => c[1])).size).toBe(14); const seen = new Set<string>();
      for (let seed = 1; seed < 60; seed++) { const [team] = teamOf(side, seed); expect(new Set(team).size).toBe(6); expect(team.filter(n => FOES[n].heals)).toHaveLength(2); for (const n of team) seen.add(n); }
      expect(seen.size).toBe(14);
    }
  });
  it('the Faction Champions: the other side\'s, won once all six are down', () => {
    let s = come('gorgrim');
    const team = up(s).filter(e => !e.owner); expect(team).toHaveLength(6); for (const e of team) expect(CHAMPIONS.horde.map(c => c[1])).toContain(e.foe);
    for (let k = 0; k < 6; k++) { expect(s.fight).toBeTruthy(); s = slay(s, e => !e.owner); }
    won(on(s, 5), 'gorgrim');
  });
  it('Valithria is never hurt: each who comes for her and falls gives her health, less with a Suppresser up', () => {
    let s = come('valithria'); expect(s.fight!.hp).toBe(DREAM.start); expect(s.enemies.some(e => e.type === 'valithria')).toBe(false);
    s = slay(s); expect(s.fight!.hp).toBeCloseTo(DREAM.start + FOES['Risen Archmage'].gives!, 5);
    for (let k = 0; k < 40 && s.fight; k++) { s = on(s, 90); if (s.fight) { const was = s.fight.hp; s = slay(s); expect(s.fight?.hp ?? 1).toBeGreaterThan(was); } }
    won(on(s, 5), 'valithria');
  });
  it('the Gunship Battle: boarders slain, the guns frozen twice, over by rocket pack and home again', () => {
    for (const side of ['alliance', 'horde'] as Faction[]) {
      let s = come('overlord', side); const crew = SHIPS[otherSide(side)], pads = padsHere(s)!;
      expect(fightName('overlord', otherSide(side))).toBe(crew.name);
      let ices = 0;
      for (let k = 0; k < 20 && s.fight; k++) {
        s = on(s, 30); if (!s.fight) break;
        if (!s.fight.frozen) { s = slay(s, e => crew.boarders.includes(e.foe!)); continue; }
        ices++; expect(questWay(s)!.target).toEqual(pads[0]);
        s.player.pos = { ...pads[0] }; s = on(s, 1); expect(s.player.action.kind).toBe('rocket'); s = on(s, Math.ceil((GUNSHIP.flight + 0.2) * 60));
        expect(s.fight!.over).toBe(true); expect(Math.hypot(s.player.pos.x - pads[1].x, s.player.pos.z - pads[1].z)).toBeLessThan(12);
        s = slay(s, e => e.foe === crew.mage); expect(s.fight!.frozen).toBeUndefined(); expect(up(s).some(e => e.foe === crew.captain), 'never killed').toBe(true);
        s.player.pos = { ...pads[1] }; s = on(s, Math.ceil((GUNSHIP.flight + 0.3) * 60)); expect(s.fight!.over).toBeUndefined();
      }
      expect(ices).toBe(GUNSHIP.ice.length); won(on(s, 5), 'overlord');
    }
  });
  it('the decks are open ground at every mark, and one is never walked to from the other', () => {
    const s = come('overlord'), z = zone(s.worldSeed), g = z.gunship!;
    for (const [k, at] of Object.entries({ pad0: g.pads[0], pad1: g.pads[1], out0: g.out[0], out1: g.out[1], captain: g.captain, mage: g.mage, ...Object.fromEntries([...g.shooters, ...g.board].map((v, n) => [`spot${n}`, v])) })) expect(standable(z, at), k).toBe(true);
    let t = come('overlord'); for (let k = 0; k < 240; k++) { t.player.hp = t.player.maxHp = 1e6; t.enemies = []; t = step(t, { ...idle, move: { x: 1, z: 0 } }).state; }
    expect(t.player.pos.x).toBeLessThan((g.pads[0].x + g.pads[1].x) / 2);
  });
  it('got clear of, or you fall, and it starts afresh', () => {
    for (const boss of Object.keys(FIGHTS) as FightId[]) {
      let s = on(come(boss), 60); expect(s.fight, boss).toBeTruthy(); const at = { ...s.player.pos };
      s.player.pos = { x: at.x + FIGHTS[boss].leave + 60, z: at.z }; s = on(s, 2); expect(s.fight, boss).toBeUndefined(); expect(up(s), boss).toHaveLength(0);
    }
  });
});
