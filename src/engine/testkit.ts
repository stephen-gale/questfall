// What the engine's tests share: an arena to fight in, and ways to play a few seconds, kill, fly and take a quest.
import { boardAt, packSize, newGame as freshGame, step, zoneOpen } from './sim';
import { type QuestId, QUESTS, mods } from './talents';
import { cellProps, standable, zone, zoneSeed, type ZoneKind } from './world';
import { placesOf } from './explore';
import { ZONE_LEVEL, DEFENCE, ENEMIES, TICK, type EnemyType } from './tuning';
import type { Enemy, GameEvent, Input, State } from './types';
/** A level from when the cap was 30, on today's scale for what unlocks at it (2L − 2: Rend 6 → 10). */

/** A level from when the cap was 30, on today's scale for what unlocks at it (2L − 2: Rend 6 → 10). */
export const lv = (old: number) => (old <= 1 ? 1 : 2 * old - 2);
/** A new game as it's played: quests from each zone's board (State.bounty). */
export const newGame = (seed: number, worldSeed?: number, build?: Partial<Parameters<typeof freshGame>[2]>) => freshGame(seed, worldSeed, { level: 1, xp: 0, bounty: true, ...build });

/** By a zone's quest board, its three quests up. */
export const byBoard = (seed: number, k: ZoneKind, build?: Parameters<typeof newGame>[2], townSeed = 7) => { const s = newGame(seed, zoneSeed(townSeed, k), build), at = boardAt(s)!; s.player.pos = { x: at.x, z: at.z + 2 }; return run(s, 30 - s.tick % 30 + 1).s; };
/** Those you hold there, done. */
export const finish = (s: State) => { for (const g of s.givers) if (g.status === 'taken') { g.have = g.need ?? 1; g.status = 'done'; } return s; };

export const idle: Input = { move: { x: 0, z: 0 }, strike: false, ability: null };

/** A fight in the middle of a cleared camp's clearing (open ground), with the given enemies placed exactly relative
 *  to the warrior, already risen and chasing. Every camp is cleared, so nothing else wakes. */
// The test arena: the forest camp nearest the middle of the default world (clear of its edges).
// (One with nothing solid within 8 m of its middle: no tent or crate in the way.)
export const clearAround = (c: { x: number; z: number }) => { for (let a = 0; a < 16; a++) for (const d of [3, 6, 9]) if (!standable(zone(7), { x: c.x + Math.sin(a / 16 * 6.28) * d, z: c.z + Math.cos(a / 16 * 6.28) * d })) return false; for (let cx = Math.floor((c.x - 9) / 4); cx <= Math.floor((c.x + 9) / 4); cx++) for (let cz = Math.floor((c.z - 9) / 4); cz <= Math.floor((c.z + 9) / 4); cz++) if (cellProps(7, cx, cz).some(p => p.r > 0 && Math.hypot(p.x - c.x, p.z - c.z) < 8)) return false; return true; };
// (Nor near a landmark: finding one gives XP, and a level-up heals.)
export const farFromMarks = (c: { x: number; z: number }) => (zone(7).marks ?? []).every(m => Math.hypot(m.x - c.x, m.z - c.z) > m.r + 30);
export const C3 = [...zone(7).camps].filter(c => !c.boss && farFromMarks(c)).sort((a, b) => Math.hypot(a.x, a.z) - Math.hypot(b.x, b.z)).find(clearAround)!, CI = C3.id - 1, O = { x: C3.x, z: C3.z };
export const packed = (list: EnemyType[], level = 1) => list.flatMap(t => Array<EnemyType>(packSize(t, level)).fill(t)); // (Last Stand: each camp slot a pack)
export function arena(...placed: [EnemyType, number, number][]): State {
  const s = newGame(1);
  s.recent.places = { [zone(s.worldSeed).kind]: placesOf(zone(s.worldSeed)).map((_, k) => k) }; // (the zone explored: no discovery XP unless a test wants it)
  for (const c of s.camps) { c.status = 'cleared'; c.timer = 999; }
  s.player.pos = { ...O }; s.player.facing = Math.PI;
  s.enemies = placed.map(([type, x, z], k): Enemy => ({ id: k + 1, type, level: s.level, camp: C3.id, home: { x: O.x + x, z: O.z + z }, pos: { x: O.x + x, z: O.z + z }, knock: { x: 0, z: 0 }, facing: 0, hp: ENEMIES[type].hp, maxHp: ENEMIES[type].hp, state: 'chase', t: 0, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 }));
  return s;
}

export function run(s: State, ticks: number, input: Partial<Input> | ((k: number) => Partial<Input>) = {}) {
  const all: GameEvent[] = [];
  for (let k = 0; k < ticks; k++) {
    const r = step(s, { ...idle, ...(typeof input === 'function' ? input(k) : input) });
    s = r.state; all.push(...r.events);
  }
  return { s, events: all };
}
export const secs = (t: number) => Math.ceil(t / TICK);
/** Ask the flight master for a zone and ride the gryphon all the way there (a real flight, a few seconds of ticks). */
export function land(s: State, k: ZoneKind) {
  let r = run(s, 1, { fly: k });
  const all = [...r.events];
  for (let n = 0; r.s.player.flight && n < secs(120); n++) { r = run(r.s, 1); all.push(...r.events); }
  return { s: r.s, events: all };
}
/** Kill the first enemy: one hit is enough (auto attack; sure to land, whatever its level), and a moment for what falls. */
export const kill = (s: State) => {
  s.enemies[0].hp = 1; s.fx = { ...s.fx, expertise: 1 };
  const id = s.enemies[0].id, events: GameEvent[] = [];
  for (let n = 0; n < secs(5) && s.enemies.some(e => e.id === id && e.state !== 'dead'); n++) { const r = run(s, 1, { strike: true }); s = r.s; events.push(...r.events); }
  const r = run(s, secs(0.25), { strike: true }); return { s: r.s, events: [...events, ...r.events] };
};
/** Kill it, then loot its body (a collect quest's items are in it): the events of both. */
export const killLoot = (s: State) => { const k = kill(s), l = run(k.s, 1, { loot: true }); return { s: l.s, events: [...k.events, ...l.events] }; };
/** No chance in it: the enemies can't dodge or parry (three levels below you) and you can't dodge, parry or block. */
export const sure = (s: State) => { for (const e of s.enemies) e.level = s.level - 3; s.fx = { ...s.fx, dodge: -1, parry: -1, block: -1, expertise: 1 }; return s; };
/** A character of `level` (abilities known by level), in the arena. */
export const at = (level: number, ...placed: [EnemyType, number, number][]) => { const s = arena(...placed); s.level = level; for (const e of s.enemies) e.level = level; return s; };
/** Take a quest from the first giver (the others' left on offer), `have` of it done already. */
export const take = (s: State, id: QuestId, have = 0, where: ZoneKind = QUESTS.find(q => q.id === id)!.ground ?? 'forest') => { s.questZone = where; s.givers = [{ ...s.givers[0], quest: id, have, status: 'taken', where, at: 0 }, ...s.givers.slice(1).map((g, k) => ({ ...g, status: 'offer' as const, where, at: k + 1 }))]; return s; };
/** In the quest zone (or another, `to`), as if flown there. */
export const there = (s: State, to = s.questZone) => { if (zone(s.worldSeed).kind !== to) { s.worldSeed = zoneSeed(s.townSeed, to); s.camps = []; s.loot = []; } return s; };
export const home = (s: State) => { if (zone(s.worldSeed).kind !== 'town') { s.worldSeed = zoneSeed(s.townSeed, 'town'); s.camps = []; s.loot = []; } return s; };
export const press = (id: Input['ability']) => (k: number): Partial<Input> => ({ ability: k === 0 ? id : null });

/** Fly from the town's flight master to a zone. */
export const flyTo = (s: State, k: ZoneKind) => { s.player.pos = { ...zone(s.worldSeed).flight.at }; if (k !== 'town' && !zoneOpen(s, k)) { s.level = Math.max(s.level, ZONE_LEVEL[k as keyof typeof ZONE_LEVEL]); (s.recent.been ??= []).push(k as never); } // (up to the zone's level, and counted as been in: zoneLock)
  return land(s, k); };
export const defencePct = (s: State) => 1 - mods(s).armour / (mods(s).armour + DEFENCE.armourK);
