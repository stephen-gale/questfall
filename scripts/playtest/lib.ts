// The playtest bot: plays any class in any zone as a middling player would, following the game's own arrow.
import { newGame, setStyle, step, inRangeFor, chargesLeft, countLeft, countOf, questWay, boardAt, canRevive, bountiesReady, zoneQuests, casting, tidyBounties } from '../../src/engine/sim';
import { mods, talentLock, pointsAt, CLASS_TALENTS, QUESTS, killQuest } from '../../src/engine/talents';
import { isRanged, kitOf, rollItem, slotsFor, usable, epicItem, hasSet, SETS, type ClassId } from '../../src/engine/loot';
import { TICK, TWIN, ABILITIES, ENEMIES, isBoss, PASSIVE, type AbilityId } from '../../src/engine/tuning';
import { suggested, setFor } from '../../src/ui/loadout';
import { popsOf } from '../../src/ui/classes';
import { CELL, standable, zone, zoneSeed, type ZoneKind } from '../../src/engine/world';
import { GUARDIANS, guardianIn, movesFor } from '../../src/engine/guardians';
import { armsAt, bossItem } from '../../src/engine/bossLoot';
import { ROAD } from '../../src/engine/rifts';
import { mapOf } from '../../src/engine/maps';
import { route, along, detour, townWay } from '../../src/engine/nav';
import { seedFor, withCity, type City } from '../../src/engine/sides';
import type { State, GameEvent, Vec } from '../../src/engine/types';

const gears: any = {};
const bossesIn = (k: any): any[] => mapOf(k)?.bosses?.map(b => b[0]) ?? [guardianIn(k)!];
export const gear = (cls: ClassId, level: number, style: string, how = 'green') => gears[[cls, level, style, how].join()] ??= kitOf(wornFor(cls, level, style, how), cls, level);
/** What such a character has on, piece by piece. */
export function wornFor(cls: ClassId, level: number, style: string, how = 'green') {
  const worn: any = {}; let seed = 1234;
  if (/^set\d+$/.test(how)) { let id = 1; for (const k of Object.keys(SETS[1][hasSet(cls, 1) ? cls : 'knight'].pieces).filter(k => hasSet(cls, 1) || k !== 'shield')) { const set = +how.slice(3) as 0, own = hasSet(cls, set), it = own ? epicItem(cls, k as any, id++, set) : { ...epicItem('knight', k as any, id++, set), name: 'Of no set' }; worn[({ one: 'main', orb: 'quiver' } as any)[k] ?? k] = it; } }
  // (A set is armour alone: what's in the hands is off that tier's bosses, or the tier before's.)
  if (/^set\d+$/.test(how)) for (let set = +how.slice(3), id = 50; set >= 0; set--) for (const st of ROAD.filter(x => x.set === set)) for (const a of armsAt(bossesIn(st.zone), cls)) { if (a.material) continue; const it = bossItem(a, cls, id++, st);
    if (!usable(cls, it, level)) continue; for (const sl of slotsFor(it.kind)) { if (sl === 'off' && style !== 'dual') continue; if (!worn[sl]) { worn[sl] = it; break; } } }
  for (let n = 0; n < 2500; n++) { let it: any; [it, seed] = rollItem(seed, Math.max(1, level - 2), n + 100, how === 'blue' ? 'blue' : 'green', level, cls);
    if (!usable(cls, it, level)) continue;
    for (const sl of slotsFor(it.kind)) { if (sl === 'off' && style !== 'dual') continue; if (!worn[sl]) { worn[sl] = it; break; } } }
  return worn;
}
/** Every point they'd have, spent straight down the class's first tree, then the next. */
export function tal(cls: ClassId, level: number) { const t: any = {}; let pts = pointsAt(level);
  for (let g = 0; pts > 0 && g < 500; g++) { const c = CLASS_TALENTS[cls].filter(x => (t[x.id] ?? 0) < x.max && !talentLock(t, x.id, cls)).sort((a, b) => b.tier - a.tier || a.col - b.col)[0]; if (!c) break; t[c.id] = (t[c.id] ?? 0) + 1; pts--; }
  return t; }
export const STYLES: Record<string, string[]> = { knight: ['shield', 'two', 'dual'], rogue: ['shield', 'dual'], paladin: ['shield', 'two'], druid: ['shield', 'two'], dreadknight: ['two', 'dual'] };
export function styleFor(cls: ClassId, level: number, k: number) { const l = (STYLES[cls] ?? ['shield']).filter(s => s === 'shield' || (cls === 'druid' ? level >= 20 : s === 'two' ? level >= 20 : level >= (cls === 'rogue' ? 20 : 30))); return l[k % l.length]; }
/** Whose side they play: SIDE=horde for a Horde character, from Orgrimmar. */
export const SIDE = process.env.SIDE === 'horde' ? 'horde' as const : 'alliance' as const;
/** Their town: CITY=ironforge for another of their side's capitals. */
export const TOWN_SEED = process.env.CITY ? withCity(seedFor(7, SIDE), process.env.CITY as City) : seedFor(7, SIDE);
export function character(cls: ClassId, level: number, style: string, seed: number, at: ZoneKind = 'town', how = 'green') {
  const s = newGame(seed, zoneSeed(TOWN_SEED, at), { level, xp: 0, cls, bounty: true, opened: true, talents: tal(cls, level), kit: gear(cls, level, style, how), ...(cls === 'archer' && level >= 10 ? { pet: 'wolf' } : {}) } as any);
  s.opened = true; setStyle(s, style as any); s.player.hp = s.player.maxHp = mods(s).maxHp; s.player.rage = 0; return s;
}
/** What a player coming to a step of the road (rifts.ts) would wear: the set the places before leave, by its place in EPIC.budget; blues while levelling, Tier 0 in Tier 0.5's places (Steve 2026-12-30: what quests and dungeons leave is enough till Molten Core). */
export const bestFor = (st: { set: number | null; hard: number }) => st.set === null || st.set === 0 ? 'blue' : `set${st.set - 1}`;
const D = (a: Vec, b: Vec) => Math.hypot(a.x - b.x, a.z - b.z);
const bad = (n: unknown) => typeof n === 'number' && !Number.isFinite(n);
export interface Note { t: number; what: string; at?: Vec; more?: string }
/** One play: the state, everything noted, and the clock. */
export class Play {
  s: State; notes: Note[] = []; ticks = 0; deaths = 0; killers: Record<string, number> = {}; hurtBy = '';
  casts: Record<string, number> = {}; refused: Record<string, number> = {}; kills = 0; low = 1;
  still = 0; last: Vec; away = 0; side: Vec | null = null; sideT = 0; way: { at: Vec; target: Vec } | null = null; held: AbilityId | null = null; heldT = 0; fightT = 0; fightHp = 0; ignore = new Map<number, number>(); rng = 12345; bossT = 0; dodge = true; react = new Map<string, number>(); lost = 0; mark = 0; lastEv: GameEvent[] = []; farm = false; xp = 0;
  constructor(s: State) { this.s = s; this.last = { ...s.player.pos }; }
  rand() { this.rng = (this.rng * 1103515245 + 12345) & 0x7fffffff; return this.rng / 0x7fffffff; }
  get z() { return zone(this.s.worldSeed); }
  note(what: string, more = '') { if (this.notes.filter(n => n.what === what).length < 6) this.notes.push({ t: Math.round(this.ticks * TICK), what, at: { x: +this.s.player.pos.x.toFixed(1), z: +this.s.player.pos.z.toFixed(1) }, more }); }
  /** One tick, with what's always checked. */
  do(input: any) {
    const was = this.s, r = step(was, { move: { x: 0, z: 0 }, strike: false, bagRoom: 30, ...(process.env.DIABLO ? { diablo: true } : {}), ...input }), s = this.s = r.state, p = s.player; this.ticks++; this.lastEv = r.events;
    if (bad(p.pos.x) || bad(p.pos.z) || bad(p.hp) || bad(p.rage) || bad(s.xp)) { this.note('NaN player', JSON.stringify({ pos: p.pos, hp: p.hp, rage: p.rage })); throw new Error('NaN player'); }
    if (this.ticks % 30 === 0) {
      if (!p.flight && this.z.kind !== 'town' && !this.ok(p.pos)) { if (++this.away > 3) { this.note('player off the ground'); this.away = 0; } } else this.away = 0;
      for (const e of s.enemies) if (bad(e.hp) || bad(e.pos.x) || bad(e.pos.z)) { this.note('NaN enemy', e.type); throw new Error('NaN enemy'); }
      for (const e of s.enemies) if (e.state !== 'dead' && !ENEMIES[e.type].flies && D(e.pos, p.pos) < 25 && !this.ok(e.pos)) { const k = 'o' + e.id, n = (this.react.get(k) ?? 0) + 1; this.react.set(k, n); if (n === 6) this.note('mob in a wall', `${e.type} ${e.state} at ${e.pos.x.toFixed(1)},${e.pos.z.toFixed(1)}`); }
      if (p.rage > mods(s).rageMax + 1 || p.rage < -0.01) this.note('rage out of range', String(p.rage));
      if (p.hp > p.maxHp + 1) this.note('hp over max', `${p.hp}/${p.maxHp}`);
    }
    for (const e of r.events as any[]) {
      if (e.type === 'ability') this.casts[e.id] = (this.casts[e.id] ?? 0) + 1;
      if (e.type === 'noRage') this.refused[e.id] = (this.refused[e.id] ?? 0) + 1;
      if (e.type === 'kill') this.kills++;
      if (e.type === 'xp') this.xp += e.amount;
      if (e.type === 'bossDown') this.notes.push({ t: Math.round(this.ticks * TICK), what: '=down ' + e.boss });
      if (e.type === 'drop' && this.z.kind !== 'town' && !this.ok(e.pos)) this.note('drop off the ground', e.item.name);
      if (e.type === 'die') { this.deaths++; const near = s.enemies.filter(x => x.state !== 'dead' && D(x.pos, p.pos) < 18), by: any = {}; near.forEach(x => by[(x.rare ? 'rare ' : x.lead ? 'leader ' : '') + x.type] = (by[(x.rare ? 'rare ' : x.lead ? 'leader ' : '') + x.type] ?? 0) + 1); this.note('died', JSON.stringify(by)); for (const k in by) this.killers[k] = (this.killers[k] ?? 0) + 1; }
    }
    return r.events;
  }
  wait(secs: number, input: any = {}) { for (let k = 0; k < secs / TICK; k++) this.do(k ? {} : input); }
  /** Up again after a fall, as a player does it: release, run back, resurrect. */
  rise() {
    this.wait(1); this.do({ release: true });
    for (let k = 0; k < 300 / TICK && this.s.phase === 'ghost'; k++) {
      if (canRevive(this.s)) { this.do({ revive: true }); break; }
      this.toward(this.s.corpse!, k);
    }
    if (this.s.phase !== 'fight') { this.note('ghost cannot reach the body', JSON.stringify(this.s.corpse)); return false; }
    for (let k = 0; k < 25 / TICK && this.s.phase === 'fight' && this.s.player.hp < this.s.player.maxHp * 0.9 && !this.foe(); k++) this.do({});
    return true;
  }
  /** Open ground, or woods you run through. */
  ok(p: Vec) { const c = `${Math.floor(p.x / CELL)},${Math.floor(p.z / CELL)}`; return standable(this.z, p) || !!this.z.dungeons.some(d => d.woods?.has(c)); }
  gpath: Vec | null = null;
  toward(to: Vec, k: number, extra: any = {}) {
    const p = this.s.player.pos;
    if (k % 12 === 0 || !this.gpath) { const c = this.z.kind === 'town' ? townWay(this.z, this.s.worldSeed, p, [to], 12) : null, r = c ? null : route(this.z, p, [to]); this.gpath = c ? c.at : r ? detour(this.z, p, along(p, r.way, 12)) : to; }
    this.walk(this.gpath, extra);
  }
  /** A step towards a point, noticing when it gets nowhere (and stepping aside, as a player would). */
  walk(to: Vec, extra: any = {}) {
    const p = this.s.player.pos;
    let d = { x: to.x - p.x, z: to.z - p.z }; const l = Math.hypot(d.x, d.z) || 1; d = { x: d.x / l, z: d.z / l };
    if (this.sideT > 0) { this.sideT--; d = this.side!; }
    this.do({ move: d, ...extra });
    if (++this.still >= 240) { // (four seconds of pushing)
      const got = D(this.last, this.s.player.pos);
      if (got < 1.5) { this.note('stuck walking', `to ${to.x.toFixed(1)},${to.z.toFixed(1)}`); const a = this.rand() * 6.28; this.side = { x: Math.sin(a), z: Math.cos(a) }; this.sideT = 90; }
      this.still = 0; this.last = { ...this.s.player.pos };
    }
  }
  hostile = (e: any) => !['dead', 'idle', 'home', 'lying', 'spawn'].includes(e.state);
  /** Whether one not fighting yet is in the same room, or not far round to it: what lies behind a wall is left till the way leads there
   *  (going for it, 14 m off through the wall, took you out of its reach and back again for ever). Kept a second. */
  nears = new Map<number, [number, boolean]>();
  near(e: any): boolean {
    const was = this.nears.get(e.id); if (was && was[0] > this.ticks) return was[1];
    const at = this.s.player.pos, g = detour(this.z, at, e.pos), ok = D(g, e.pos) < 0.01 || (route(this.z, at, [e.pos])?.d ?? 99) < 20;
    this.nears.set(e.id, [this.ticks + 60, ok]); return ok;
  }
  /** Who's being fought: whoever is after you, nearest first. */
  foe(want?: (e: any) => boolean) {
    const p = this.s.player, near = (l: any[]) => l.sort((a, b) => D(a.pos, p.pos) - D(b.pos, p.pos))[0];
    const at = this.s.enemies.filter(e => this.hostile(e) && D(e.pos, p.pos) < 24 && !(this.ignore.get(e.id)! > this.ticks));
    return near(at) ?? (want ? near(this.s.enemies.filter(e => e.state !== 'dead' && e.state !== 'home' && e.state !== 'spawn' && want(e) && D(e.pos, p.pos) < 14 && !(this.ignore.get(e.id)! > this.ticks) && this.near(e))) : undefined);
  }
  /** One tick of fighting one of them. */
  fight(e: any) {
    const s = this.s, p = s.player, m = mods(s), cls = s.cls, base = (i: AbilityId) => (TWIN[i] ?? i) as AbilityId, tgt = s.enemies.find(x => x.id === p.target) ?? e, d = D(e.pos, p.pos);
    let ability: AbilityId | null = null;
    if (this.heldT > 0) this.heldT--;
    if (this.ticks % +(process.env.PRESS ?? 15) === 0) {
      const lo = suggested(cls, setFor(cls, s.style), id => m.knows(base(id))), pops = popsOf(cls);
      for (const i of [...pops, lo.big, ...lo.slots]) {
        const b = base(i), sk = (ABILITIES as any)[i];
        if (!m.knows(b) || p.rage < m.cost(b) || !inRangeFor(s, b) || !chargesLeft(p, m, b)) continue;
        if (b === 'overpower' && !(p.overpowerT > 0) || sk.after && !p.victory || sk.ready && (p.now || p.sureNext) || sk.guard && !sk.damage && (p.shield ?? 0) > 0) continue;
        if ((b === 'execute' || b === 'killshot') && !(tgt.hp <= tgt.maxHp * 0.2)) continue;
        if ((b === 'pummel' || b === 'counterspell' || b === 'scatter' || b === 'bash') && !casting(tgt)) continue;
        if ((b === 'rend' || b === 'sting') && tgt.bleed > 1 && cls !== 'paladin') continue;
        if (tgt.dots?.some((q: any) => q.id === b) || (s.grounds ?? []).some(g => (g.id as string) === i && g.n > 1)) continue;
        if (sk.heal && !sk.damage && p.hp > p.maxHp * 0.7 || countOf(b) && countLeft(s, b) > countOf(b) * 0.15 || sk.perMark && m.knows("sunder") && (tgt.stacks ?? 0) < 3 && tgt.hp > tgt.maxHp * 0.25 || sk.vanish && p.hp > p.maxHp * 0.35) continue;
        ability = i; break;
      }
    }
    const reach = e.state === 'lying' ? 2 : isRanged(cls) ? 11 : 1.6 + ENEMIES[e.type as 'orc'].radius * 0.8; let move = { x: 0, z: 0 };
    if (d > reach) { if (this.ticks % 12 === 0 || !this.gpath) this.gpath = detour(this.z, p.pos, e.pos); const g = this.gpath!, l = D(g, p.pos) || 1; move = { x: (g.x - p.pos.x) / l, z: (g.z - p.pos.z) / l }; }
    // A guardian's ring: out of it if there's time, half a second after it starts (a player's eyes).
    if (this.dodge) for (const b of s.enemies) if (b.state === 'windup' && b.move !== undefined && (isBoss(b.type) || b.foe)) {
      const mv = movesFor(b)?.[b.move]; if (mv?.kind !== 'nova') continue;
      const gone = (b.windT ?? mv.time) - b.t, q = D(b.pos, p.pos);
      if (gone > 0.5 && q < mv.radius + 0.8) { const l = q || 1; move = { x: (p.pos.x - b.pos.x) / l, z: (p.pos.z - b.pos.z) / l }; }
    }
    const seen = this.last, at = this.s.player.pos;
    this.do({ move, strike: this.ticks % 30 === 0, ability, loot: this.ticks % 60 === 0 });
    void seen; void at;
    this.low = Math.min(this.low, this.s.player.hp / this.s.player.maxHp);
    // A fight in which nothing's health moves for 20 s: note it, and leave that one be.
    const hp = this.s.enemies.reduce((a, x) => a + (this.hostile(x) ? x.hp : 0), 0) + this.kills * 1e7;
    if (Math.abs(hp - this.fightHp) < 0.5) { if (++this.fightT > 20 / TICK) { this.note('fight going nowhere', `${e.type} ${e.state} ${d.toFixed(1)} m, at ${e.pos.x.toFixed(1)},${e.pos.z.toFixed(1)} hp ${Math.round(e.hp)}/${e.maxHp}`); this.ignore.set(e.id, this.ticks + 3600); this.fightT = 0; } } else { this.fightT = 0; this.fightHp = hp; }
    this.still = 0; this.last = { ...this.s.player.pos };
  }
  /** The one quest to follow the arrow for, others left be (none: whichever's nearest, as the game's). */
  only: string | null = null;
  /** Follow the arrow (or `goal`), fighting what comes, until `done` or the time's up. */
  play(limit: number, done: () => boolean, goal?: () => Vec | null, want?: (e: any) => boolean): boolean {
    const end = this.ticks + limit / TICK; let k = 0, none = 0;
    while (this.ticks < end) {
      if (done()) return true;
      if (this.s.phase !== 'fight') { if (this.deaths > 25) { this.note('gave up: too many deaths'); return false; } if (!this.rise()) return false; continue; }
      const p = this.s.player, e = this.foe(want);
      if (e) { this.fight(e); k = 0; none = 0; continue; }
      if (p.hp < p.maxHp * +(process.env.REST ?? 0.6) && !p.flight) { this.do({ loot: true }); if (++none > 60 / TICK) { this.note('health never comes back', `${p.hp}/${p.maxHp}`); none = 0; p.hp = p.maxHp; } continue; }
      if (goal) { const g = goal(); if (!g) { this.do({}); if (++none > 30 / TICK) { this.note('nowhere to go'); return false; } continue; } none = 0; this.toward(g, k++, { loot: k % 30 === 0 }); continue; }
      if (k++ % 12 === 0) this.way = questWay(this.only ? { ...this.s, givers: this.s.givers.filter(g => g.quest === this.only) } : this.s);
      if (!this.way) { this.do({}); if (++none > 30 / TICK) { this.note('the arrow leads nowhere'); return false; } continue; }
      none = 0;
      if (D(this.way.target, p.pos) < 1 || D(this.way.at, p.pos) < 0.6) { this.do({ loot: true }); this.mark++; if (this.mark % (20 / TICK) === 0) this.note('at the arrow with nothing there', JSON.stringify(this.way.target)); continue; }
      this.walk(this.way.at, { loot: k % 30 === 0 });
    }
    return done();
  }
}
export { D, zoneQuests, QUESTS, killQuest, boardAt, bountiesReady, tidyBounties, zone, zoneSeed, standable, GUARDIANS, ENEMIES, TICK };
