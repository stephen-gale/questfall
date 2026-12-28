// The world: the city, camps waking and coming back, falling, travel, and saving.
import { patrolOf } from './patrols';
import { barred } from './risen';
import { describe, expect, it } from 'vitest';
import { fitCamps, mixOf, questTier, freshQuest, zoneQuests, carryOver, objectives, flights } from './sim';
import { questsFor } from './maps/pact';
import { type QuestId, killQuest, mods } from './talents';
import type { } from './loot';
import { ZONES, cellProps, collide, standable, zone, zoneSeed } from './world';
import { CITY_NAME, SIDE_OUT, inTown } from './town';
import { hasQuests } from './maps';
import { GHOST, HEARTH, PASSIVE, ZONE_LEVEL, AWAKEN, CAMP, ENEMIES, MOUNT, MOUNT_LEVEL, PLAYER, SPREAD, type EnemyType } from './tuning';
import type { Enemy, Giver, Input, State } from './types';
import { newGame, idle, C3, CI, O, packed, arena, run, secs, land, sure, take, there, flyTo } from './testkit';

describe('the world', () => {
  const near = (s: State, id: number, d: number) => { const c = zone(s.worldSeed).camps.find(x => x.id === id)!; s.player.pos = { x: c.x, z: c.z + d }; return c; };
  const sleep = (s: State) => { for (const c of s.camps) { c.status = 'cleared'; c.timer = 999; } return s; };

  it('starts in your town, a zone of its own, by its flight master; one hand-built city, the same whatever the seed', () => {
    const s = newGame(3, zoneSeed(3, 'town'));
    expect(zone(s.worldSeed).kind).toBe('town'); expect(s.townSeed).toBe(3);
    expect(s.player.pos).toEqual(zone(s.worldSeed).start);
    expect(s.enemies).toHaveLength(0); expect(s.camps).toHaveLength(0);
    const names = new Set<string>(), colours = new Set<string>();
    for (let seed = 1; seed < 4; seed++) {
      const ws = zoneSeed(seed * 31, 'town'), z = zone(ws), t = z.town!;
      expect(z.kind).toBe('town'); expect(z.camps).toHaveLength(0);
      names.add(t.name); colours.add(t.colour);
      expect([t.wide, t.deep]).toEqual([112, 64]); // (grown with its buildings, 2026-12-17; wider, 2026-12-23)
      // Inside the walls, on open ground, the flight master beside you, buildings in sight (within 14 m).
      expect(inTown(t, z.start, -4)).toBe(true);
      for (const g of t.gates) expect(t.pieces.some(p => (g.side === 'n' ? p.kind === 'lm_city_gate' : p.kind === 't_gate_shut') && Math.hypot(p.x - g.at.x, p.z - g.at.z) < 0.5) || g.side === 's').toBe(true); // (a shut gate on each side but the grand north one)
      const v = { ...z.start }; collide(ws, v, PLAYER.radius); expect(Math.hypot(v.x - z.start.x, v.z - z.start.z)).toBeLessThan(0.3);
      expect(z.flight).toBe(t.flight); expect(inTown(t, z.flight.at, -1)).toBe(true);
      expect(Math.hypot(z.flight.at.x - z.start.x, z.flight.at.z - z.start.z)).toBeLessThan(6.1);
      // (His gryphon beside him, perched in its bed of hay: Steve, 2026-12-17.)
      const ro = t.flight.roost!; expect(Math.hypot(ro.at.x - t.flight.at.x, ro.at.z - t.flight.at.z)).toBeLessThan(3.5);
      expect(t.pieces.some(p => p.kind === 'lm_roost_gryphon' && p.x === ro.at.x && p.z === ro.at.z && p.r > 0)).toBe(true);
      expect(t.pieces.filter(p => /^t_(home|tavern|blacksmith|church|market|well|windmill|lumbermill)/.test(p.kind) && Math.hypot(p.x - z.start.x, p.z - z.start.z) < 14).length).toBeGreaterThanOrEqual(2);
      expect(t.pieces.filter(p => /^t_(home|tavern|blacksmith|church|market|well|windmill|lumbermill)/.test(p.kind)).length).toBeGreaterThanOrEqual(18);
      expect(t.pieces.filter(p => p.kind.startsWith('t_tavern'))).toHaveLength(1);
    }
    expect([...names]).toEqual([CITY_NAME]); expect([...colours]).toEqual(['blue']); // (one city, Steve 2026-12-16)
    // The same seed, the same town.
    expect(JSON.stringify(zone(zoneSeed(77, 'town')).town!.pieces.slice(0, 40))).toBe(JSON.stringify(zone(zoneSeed(77, 'town')).town!.pieces.slice(0, 40)));
  });

  it('arriving in the forest names its settlement, with the zone under it, and walking out of the gate the zone', () => {
    const z = zone(7), s = newGame(1, 7); s.enemies = []; s.camps.forEach(c => { c.status = 'cleared'; c.timer = 1e9; });
    const r = run(s, 2), e = r.events.find(x => x.type === 'cave');
    expect(e).toMatchObject({ name: 'Feathermoon Stronghold', label: 'Feralas' });
    r.s.player.pos = { ...z.town!.start };
    const g = z.town!.gates[0], out = run(r.s, secs(4), { move: SIDE_OUT[g.side] }).events.find(x => x.type === 'cave');
    if (out?.type !== 'cave') throw new Error('no name on the way out');
    expect(out.name).toBe('Feralas'); expect(out.label).toBe('');
  });

  it('your city has barracks, an archery range (drawn bigger) and a Wizard\'s Sanctum, watchtowers along its walls, its gates shut', () => {
    for (const seed of [5, 6, 7, 8, 9]) {
      const t = zone(zoneSeed(seed, 'town')).town!;
      for (const k of ['barracks', 'archery']) { const b = t.pieces.find(p => p.kind.startsWith(`t_${k}_`)); expect(b, `${seed} ${k}`).toBeTruthy(); expect(b!.scale).toBeGreaterThan(4); }
      expect(t.pieces.filter(p => p.kind.startsWith('t_watch_')).length).toBeGreaterThanOrEqual(4);
      // A path from each building's door to a street.
      const houses = t.pieces.filter(p => /^t_(home|tavern|blacksmith|church|windmill|lumbermill|barracks|archery|sanctum|hall|lodge|totems|barrow|library)(_|$)/.test(p.kind));
      // The Wizard's Sanctum (the Mage's trainer) and the Slaughtered Lamb (the Warlock's), each clear of every other building.
      for (const k of ['t_sanctum_', 't_hall_', 't_grove_', 't_totems_', 't_barrow_']) {
        const sanc = t.pieces.filter(p => p.kind.startsWith(k));
        expect(sanc, `${seed} ${k}`).toHaveLength(1);
        for (const h of houses) if (h !== sanc[0]) expect(Math.hypot(h.x - sanc[0].x, h.z - sanc[0].z), `${seed} ${h.kind}`).toBeGreaterThan(sanc[0].r + h.r);
      }
      // The Slaughtered Lamb small and tucked into a north corner; no Shaman's tent (the Horde's, out for now); nothing built
      // in front of the barracks' door.
      const hall = t.pieces.find(p => p.kind.startsWith('t_hall_'))!;
      expect(hall.scale).toBeLessThan(1); expect(hall.z - (t.z - t.deep / 2), `${seed}`).toBeLessThan(8);
      expect(Math.min(Math.abs(hall.x - (t.x - t.wide / 2)), Math.abs(hall.x - (t.x + t.wide / 2))), `${seed}`).toBeLessThan(14);
      expect(t.pieces.some(p => p.kind.startsWith('t_lodge_'))).toBe(false);
      const bar = t.pieces.find(p => p.kind.startsWith('t_barracks_'))!, door = { x: bar.x + Math.sin(bar.rot) * (bar.r / 0.85 + 2), z: bar.z + Math.cos(bar.rot) * (bar.r / 0.85 + 2) };
      for (const h of t.pieces.filter(p => p.r > 0.6 && p !== bar && !p.kind.startsWith('_'))) expect(Math.hypot(h.x - door.x, h.z - door.z), `${seed} ${h.kind}`).toBeGreaterThan(h.r + 1);
      expect(t.lanes).toHaveLength(houses.length);
      for (const [door, to] of t.lanes) expect(t.streets.some(([a, b]) => Math.abs(Math.hypot(b.x - a.x, b.z - a.z) - Math.hypot(to.x - a.x, to.z - a.z) - Math.hypot(b.x - to.x, b.z - to.z)) < 1e-6)).toBe(true), expect(Math.hypot(door.x - to.x, door.z - to.z)).toBeLessThan(40);
      expect(t.gates.map(g => g.side)).toEqual(['n']); // (the grand north gate open on to Elwynn Forest)
      // (The old south, east and west gates walled up, Steve 2026-12-18: no gates, banners, guards or streets by those walls.)
      const byWall = (p: { x: number; z: number }, d: number) => t.z + t.deep / 2 - p.z < d || Math.abs(p.x - t.x) > t.wide / 2 - d;
      expect(t.pieces.filter(p => (p.kind.startsWith('t_flag_') && byWall(p, 4)) || p.kind.startsWith('t_gate')), `${seed}`).toHaveLength(0);
      expect(t.folk.filter(f => f.kind === 'folk_guard_human' && !f.walk && byWall(f.at, 4))).toHaveLength(0);
      expect(t.streets.some(([a, b]) => byWall(a, 4) || byWall(b, 4)), `${seed}`).toBe(false);
      // (One quest giver, the gate warden just inside the grand north gate; the rest are out in the settlements.)
      const north = t.gates.find(g => g.side === 'n')!;
      expect(t.givers).toHaveLength(1); expect(t.givers[0].z - north.at.z).toBeGreaterThan(3); expect(Math.hypot(t.givers[0].x - north.at.x, t.givers[0].z - north.at.z)).toBeLessThan(10);
      expect(t.folk.filter(f => f.giver !== undefined)).toHaveLength(0); // (the warden's gone: the board gives every quest)
      expect(t.folk.filter(f => f.job === 'guard').length).toBeGreaterThanOrEqual(10); // (Steve 2026-12-27: its guards, at the great doors and walking the streets)
      // Its zone is just the walls and the forest round them (on the maps; no scenery past what you'd see).
      const z = zone(zoneSeed(seed, 'town'));
      expect(z.bounds!.x1 - z.bounds!.x0).toBeLessThan(156); expect(inTown(t, { x: (z.bounds!.x0 + z.bounds!.x1) / 2, z: (z.bounds!.z0 + z.bounds!.z1) / 2 })).toBe(true);
      expect(cellProps(zoneSeed(seed, 'town'), Math.floor((z.bounds!.x1 + 60) / 4), Math.floor(t.z / 4))).toHaveLength(0);
    }
  });

  it('from MOUNT_LEVEL, running 3 s mounts you (60% faster); attacking or being hurt puts you back on foot', () => {
    const open = (riding = 1) => { const s = newGame(1, 7); s.level = riding ? MOUNT_LEVEL : MOUNT_LEVEL - 1; s.enemies = []; s.camps.forEach(c => { c.status = 'cleared'; c.timer = 1e9; }); s.player.pos = { x: 0, z: 0 }; return s; };
    const away = { move: { x: 1, z: 0 } };
    // Not without it.
    expect(run(open(0), secs(5), away).s.player.mounted).toBe(false);
    let r = run(open(), secs(2.9), away);
    expect(r.s.player.mounted).toBe(false);
    r = run(r.s, secs(0.2), away);
    expect(r.s.player.mounted).toBe(true);
    expect(r.events.filter(e => e.type === 'mount' && e.on)).toHaveLength(1);
    r = run(r.s, secs(1), away);
    expect(Math.hypot(r.s.player.vel.x, r.s.player.vel.z)).toBeCloseTo(PLAYER.speed * mods(r.s).move * (1 + MOUNT.speed), 1);
    // Standing still, you stay up; a Strike puts you down.
    r = run(r.s, secs(0.5));
    expect(r.s.player.mounted).toBe(true);
    r = run(r.s, 2, { strike: true });
    expect(r.s.player.mounted).toBe(false);
    expect(r.events.some(e => e.type === 'mount' && !e.on)).toBe(true);
    // Stopping resets the count.
    r = run(open(), secs(2), away); r = run(r.s, secs(0.3)); r = run(r.s, secs(2), away);
    expect(r.s.player.mounted).toBe(false);
  });

  it('the town\'s gates are shut: walking any way, you stay inside its walls', () => {
    for (const ts of [7, 101, 202]) {
      const ws = zoneSeed(ts, 'town'), t = zone(ws).town!;
      for (const o of [{ x: 0, z: -1 }, { x: 0, z: 1 }, { x: 1, z: 0 }, { x: -1, z: 0 }]) {
        const s = newGame(1, ws); s.player.pos = { x: t.x, z: t.z + 4 };
        expect(inTown(t, run(s, secs(25), { move: o }).s.player.pos), `${ts}`).toBe(true);
      }
    }
  });

  it('a thunder lizard throws lightning from beyond its reach, still coming (never backing off), and butts up close', () => {
    const s = arena(['thunderlizard', 0, 9]); s.enemies[0].cd = 0;
    const far = (x: State) => Math.hypot(x.enemies[0].pos.x - x.player.pos.x, x.enemies[0].pos.z - x.player.pos.z);
    const d0 = far(s);
    let r = run(s, secs(1.5));
    expect(r.s.shots.some(sh => sh.kind === 'lightning')).toBe(true); // (a bolt, thrown from out of reach)
    expect(far(r.s)).toBeLessThanOrEqual(d0);
    r = run(r.s, secs(6));
    expect(far(r.s)).toBeLessThan(5); // (it came on, to butt)
  });

  it('a camp wakes as you approach: its enemies rise and wait until you come close, then all of them come', () => {
    let s = sleep(newGame(1));
    const id = zone(s.worldSeed).camps.find(x => x.enemies.every(e => !PASSIVE.includes(e)) && !patrolOf(zone(s.worldSeed), s.worldSeed, x))!.id; // (one that comes for you, and keeps to its spot)
    s.camps[id - 1].status = 'dormant';
    const c = near(s, id, 20);
    let r = run(s, 1);
    expect(r.events.some(e => e.type === 'campWoke')).toBe(true);
    expect(r.s.enemies).toHaveLength(packed(c.enemies).length);
    for (const e of r.s.enemies) expect(mixOf(zone(s.worldSeed), c.enemies[e.slot!])).toContain(e.type); // (each pack one kind and its variants)
    r = run(r.s, secs(2.5));
    expect(r.s.enemies.every(e => e.state === 'idle')).toBe(true);
    s = r.s; s.player.pos = { x: c.x, z: c.z + CAMP.aggro - 2.5 };
    const st = run(s, 2).s.enemies; // (a caster already in range has begun its first cast)
    expect(st.every(e => e.state === 'chase' || (!!(ENEMIES[e.type].ranged || ENEMIES[e.type].bolt) && e.state === 'windup')), st.map(e => e.type + ':' + e.state).join()).toBe(true);
  });

  it('chase too far from their camp and they give up and walk home, healing', () => {
    const s = arena(['goblin', 0, -1.5]);
    s.enemies[0].hp = 5; s.enemies[0].home = { x: O.x, z: O.z - 30 };
    const after = run(s, 2).s.enemies[0];
    expect(after.state).toBe('home');
    expect(after.hp).toBeGreaterThan(5);
  });

  it('kited, hit as you go, they follow however far from camp; run off without hitting and they give up', () => {
    const s = arena(['goblin', 0, -1.5]);
    s.enemies[0].home = { x: O.x, z: O.z - 60 };
    s.enemies[0].hp = 999; s.enemies[0].maxHp = 999;
    const kited = run(sure(s), secs(3), { strike: true }).s;
    expect(kited.enemies[0].fought).toBeDefined();
    expect(kited.enemies[0].state).not.toBe('home');
    kited.enemies[0].fought = { x: O.x, z: O.z + 30 }; // (last hit far back the way you came)
    kited.enemies[0].state = 'chase';
    expect(run(kited, 2).s.enemies[0].state).toBe('home');
  });

  it('follow you into a settlement and they give up at the gate, walk home and heal, and none there take you on', () => {
    const s = arena(['goblin', 0, -1.5], ['goblin', 2, 0]);
    const t = zone(s.worldSeed).town!, g = t.gates[0].at;
    s.player.pos = { x: t.x, z: t.z };
    s.enemies[0].hp = 5; s.enemies[0].pos = { x: g.x, z: g.z }; s.enemies[0].home = { x: g.x, z: g.z - 6 }; // (well within its leash)
    s.enemies[1].state = 'idle'; s.enemies[1].pos = s.enemies[1].home = { x: t.x + 3, z: t.z };
    const after = run(s, 30).s.enemies;
    expect(after[0].state).toBe('home');
    expect(after[0].hp).toBeGreaterThan(5);
    expect(after[1].state).toBe('idle');
    // (Out through that gate, whichever side it's on.)
    const l = Math.hypot(g.x - t.x, g.z - t.z), out = (m: number) => ({ x: g.x + (g.x - t.x) / l * m, z: g.z + (g.z - t.z) / l * m });
    s.player.pos = out(12); s.enemies[0].pos = out(14); s.enemies[0].home = out(16); s.enemies[0].state = 'chase'; s.enemies.length = 1; // (its camp-mate, left in the town, would have the pair give up)
    expect(run(s, 30).s.enemies[0].state).not.toBe('home'); // (outside the walls it fights on)
  });

  it('clearing a camp says so; each of it comes back on its own spot a minute after it fell, in sight or not', () => {
    const s = arena(['goblin', 0, -1.2]);
    s.camps[CI].status = 'awake'; s.enemies[0].hp = 1;
    const cleared = run(sure(s), secs(0.4), { strike: true });
    expect(cleared.events.some(e => e.type === 'campCleared' && e.id === C3.id)).toBe(true);
    const c = cleared.s.camps[CI];
    expect(c.status).toBe('cleared');
    expect(Object.keys(c.down!).length).toBe(C3.enemies.length);
    for (const k of Object.keys(c.down!)) c.down![+k] = 0.01;
    const back = run(cleared.s, 3); // (still in sight: they rise where they stood)
    expect(back.s.camps[CI].status).toBe('awake');
    const up = back.s.enemies.filter(e => e.camp === C3.id && e.state !== 'dead');
    expect(up.length).toBe(packed(C3.enemies).length);
    for (const e of up) expect([C3.enemies[e.slot!], ...mixOf(zone(s.worldSeed), C3.enemies[e.slot!])]).toContain(e.type); // (packs mix their kind's variants)
    expect(back.events.filter(e => e.type === 'spawn').length).toBe(packed(C3.enemies).length);
    // Out of sight, the camp simply has them again for when you come.
    const far = structuredClone(cleared.s); far.player.pos = { x: O.x + (O.x < 0 ? 1 : -1) * (CAMP.wake + 20), z: O.z };
    expect(run(far, 3).s.camps[CI].status).toBe('dormant');
  });

  it('packs mix their kind\'s variants (quilboar and their geomancers), now and then all one', () => {
    const s = there(newGame(7), 'barrens'), z = zone(s.worldSeed);
    expect(mixOf(z, 'lion').sort()).toEqual(['lion', 'lioness']);
    expect(mixOf(z, 'centaurbrute')).not.toContain('centaurbrute'); // (a heavy only heads a pack)
    s.camps = z.camps.map(c => ({ id: c.id, status: 'dormant' as const, timer: 0 }));
    const packs: EnemyType[][] = [];
    for (const def of z.camps.filter(c => mixOf(z, c.enemies[0]).length > 1)) {
      s.enemies = []; s.player.pos = { x: def.x, z: def.z };
      const after = run(s, 1).s;
      def.enemies.forEach((_, k) => { const p = after.enemies.filter(e => e.camp === def.id && e.slot === k).map(e => e.type); if (p.length > 1) packs.push(p); });
      after.camps.forEach(c => (c.status = 'dormant'));
      Object.assign(s, { camps: after.camps, seed: after.seed });
    }
    expect(packs.length).toBeGreaterThan(10);
    const mixed = packs.filter(p => new Set(p).size > 1).length;
    expect(mixed).toBeGreaterThan(packs.length / 3);
    expect(mixed).toBeLessThan(packs.length);
    expect(packs.some(p => p.includes('quilboar') && p.includes('earthcaller'))).toBe(true);
  });

  it('one killed comes back by itself after a while, not when you walk away and back', () => {
    const s = sleep(newGame(1));
    const id = zone(s.worldSeed).camps.find(x => x.enemies.every(e => !PASSIVE.includes(e)))!.id;
    s.camps[id - 1].status = 'dormant';
    const c = near(s, id, 20);
    let r = run(s, 1);
    const mine = (st: State) => st.enemies.filter(e => e.camp === id && e.state !== 'dead');
    expect(mine(r.s)).toHaveLength(packed(c.enemies).length);
    const one = mine(r.s)[0], pack = mine(r.s).filter(e => e.slot === one.slot); // (Last Stand: its whole pack)
    for (const e of pack) { e.hp = 0; e.state = 'dead'; e.t = 0; } r.s.camps[id - 1].down = { [one.slot!]: CAMP.respawn };
    // Walk off and come back: it's still gone.
    r.s.player.pos = { x: c.x + CAMP.sleep + 10, z: c.z };
    r = run(r.s, secs(3));
    r.s.player.pos = { x: c.x, z: c.z + 20 };
    r = run(r.s, secs(3));
    expect(mine(r.s)).toHaveLength(packed(c.enemies).length - pack.length);
    // After its wait it rises again on its spot, in sight.
    for (const e of pack) e.t = 99;
    r = run(r.s, secs(CAMP.respawn));
    expect(mine(r.s)).toHaveLength(packed(c.enemies).length);
  });

  it('health comes back after a few seconds out of the fight', () => {
    const s = arena(); s.player.hp = 40; s.player.calm = 0;
    expect(run(s, secs(3)).s.player.hp).toBe(40);
    expect(run(s, secs(8)).s.player.hp).toBeGreaterThan(60);
  });

  it('falling leaves your corpse where you fell, and everything after you goes home', () => {
    const s = arena(['brute', 0, -1.5], ['goblin', 1.5, 0]);
    s.player.hp = 0;
    const dead = run(s, 1);
    expect(dead.events.some(e => e.type === 'die')).toBe(true);
    expect(dead.s.phase).toBe('dead');
    expect(dead.s.corpse).toEqual(s.player.pos);
    expect(dead.s.enemies.every(e => e.state === 'home')).toBe(true);
    // Lying there, nothing happens till you release (and they walk home, whole again).
    const later = run(dead.s, secs(10));
    expect(later.s.phase).toBe('dead');
    expect(later.s.enemies.every(e => e.state === 'idle' && e.hp === e.maxHp)).toBe(true);
  });

  it('Release Spirit: a ghost at the zone\'s graveyard (its flight master), running back faster, unseen', () => {
    const s = arena(['goblin', 0, -1.5]); s.player.hp = 0;
    const r = run(run(s, 1).s, 1, { release: true });
    expect(r.s.phase).toBe('ghost');
    expect(r.events.some(e => e.type === 'release')).toBe(true);
    const land = zone(r.s.worldSeed).flight.land;
    expect(Math.hypot(r.s.player.pos.x - land.x, r.s.player.pos.z - land.z)).toBeLessThan(1.5);
    // Faster than alive, on open ground by the corpse.
    const g = r.s; g.player.pos = { x: O.x, z: O.z + 6 }; g.player.vel = { x: 0, z: 0 };
    const alive = arena(); alive.player.pos = { ...g.player.pos };
    const ran = (x: State) => { const e = run(x, secs(1), { move: { x: 0, z: -1 } }).s.player.pos; return Math.hypot(e.x - O.x, e.z - O.z - 6); };
    expect(ran(structuredClone(g))).toBeGreaterThan(ran(alive) * 1.3);
    // Walking through their camp, they don't see you.
    const after = run(g, secs(2), { move: { x: 0, z: -0.5 } }).s;
    expect(after.enemies.every(e => e.state !== 'chase' && e.state !== 'windup')).toBe(true);
    expect(after.player.hp).toBe(0);
  });

  it('a ghost comes back to life by its corpse, with half its health; not from far off', () => {
    const s = arena(); s.player.hp = 0;
    const g = run(run(s, 1).s, 1, { release: true }).s;
    expect(run(g, 1, { revive: true }).s.phase).toBe('ghost'); // (at the graveyard: too far)
    // (Somewhere open just within reach of the corpse: nothing solid there to push you off it.)
    const at = Array.from({ length: 16 }, (_, a) => ({ x: O.x + Math.cos(a / 16 * 6.28) * (GHOST.reach - 1), z: O.z + Math.sin(a / 16 * 6.28) * (GHOST.reach - 1) }))
      .find(p => standable(zone(7), p) && [-1, 0, 1].every(i => [-1, 0, 1].every(j => !cellProps(7, Math.floor(p.x / 4) + i, Math.floor(p.z / 4) + j).some(q => q.r > 0 && Math.hypot(q.x - p.x, q.z - p.z) < q.r + 1.5))))!;
    g.player.pos = { ...at };
    const r = run(g, 1, { revive: true });
    expect(r.s.phase).toBe('fight');
    expect(r.events.some(e => e.type === 'revive')).toBe(true);
    expect(r.s.player.hp).toBe(Math.round(r.s.player.maxHp * GHOST.hp));
    expect(r.s.corpse).toBeNull();
    expect(Math.hypot(r.s.player.pos.x - at.x, r.s.player.pos.z - at.z)).toBeLessThan(0.2); // (where you stand)
  });

  it('the sim is deterministic for a seed', () => {
    const a = run(newGame(42), 600, k => ({ move: { x: 0.2, z: -1 }, strike: k % 40 < 5 })).s;
    const b = run(newGame(42), 600, k => ({ move: { x: 0.2, z: -1 }, strike: k % 40 < 5 })).s;
    expect(a).toEqual(b);
  });
});

describe('mob areas (WoW-style, Steve 2026-12-16)', () => {
  it('pulling one brings only it (and any of its area that wandered within reach), not the next one along', () => {
    const s = flyTo(newGame(7, 7), 'plains').s, z = zone(s.worldSeed);
    // (A wanderer with room round it to come at it from a side where no other of its area can see you.)
    const ring = (c: { x: number; z: number }) => Array.from({ length: 16 }, (_, k) => ({ x: c.x + Math.sin(k / 16 * 6.28) * CAMP.aggro * 0.8, z: c.z + Math.cos(k / 16 * 6.28) * CAMP.aggro * 0.8 }));
    const sibOf = (c: typeof z.camps[number]) => z.camps.filter(o => o.area === c.area && o !== c);
    const clearOf = (c: typeof z.camps[number], p: { x: number; z: number }) => sibOf(c).slice(1).every(o => Math.hypot(o.x - p.x, o.z - p.z) > CAMP.aggro + 1);
    const c = z.camps.find(c => c.area !== undefined && !PASSIVE.includes(c.enemies[0]) && sibOf(c).length > 1 && ring(c).some(p => clearOf(c, p)))!, sib = sibOf(c);
    s.enemies = [c, ...sib].map((d, k): Enemy => ({ id: 900 + k, type: d.enemies[0], level: s.level, camp: d.id, home: { x: d.x, z: d.z }, pos: { x: d.x, z: d.z }, knock: { x: 0, z: 0 }, facing: 0,
      hp: 50, maxHp: 50, state: 'idle', t: 99, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 }));
    for (const x of s.camps) x.status = [c, ...sib].some(d => d.id === x.id) ? 'awake' : 'cleared';
    // One stands right beside it: it comes too; the rest, further off, stay.
    s.enemies[1].pos = { x: c.x + SPREAD.link * 0.5, z: c.z }; s.enemies[1].home = { ...s.enemies[1].pos };
    // (You come at it from the side away from the rest.)
    s.player.pos = ring(c).filter(p => clearOf(c, p))
      .sort((a, b) => Math.min(...sib.map(o => Math.hypot(o.x - b.x, o.z - b.z))) - Math.min(...sib.map(o => Math.hypot(o.x - a.x, o.z - a.z))))[0];
    const r = run(s, 2).s;
    expect(r.enemies[0].state).toBe('chase'); expect(r.enemies[1].state).toBe('chase');
    expect(r.enemies.slice(2).every(e => e.state === 'idle' || Math.hypot(e.pos.x - c.x, e.pos.z - c.z) < SPREAD.link + 1)).toBe(true);
  });
});

describe('zones', () => {
  it("the Plaguelands' skeletons and the rotting dead lie in the ground (out of reach) until you come close, then all get up", () => {
    const s = flyTo(newGame(7, 7), 'plague').s, z = zone(s.worldSeed), crypt = z.dungeons[0];
    const camp = z.camps.find(k => k.enemies.every(e => ['zombie', 'ghoul'].includes(e)))!;
    // Somewhere open, near enough to wake the camp but not to stir it.
    const spot = [...crypt.open].map(k => k.split(',').map(Number)).map(([cx, cz]) => ({ x: (cx + 0.5) * 4, z: (cz + 0.5) * 4 }))
      .find(p => { const d = Math.hypot(p.x - camp.x, p.z - camp.z); return d > AWAKEN.range + 5 && d < CAMP.wake - 2 && z.camps.every(c => Math.hypot(p.x - c.x, p.z - c.z) > AWAKEN.range + 5); })!;
    s.player.pos = spot;
    s.enemies = [];
    let r = run(s, 2);
    const mine = r.s.enemies.filter(e => e.camp === camp.id);
    expect(mine.length).toBe(packed(camp.enemies).length);
    expect(mine.every(e => e.state === 'lying')).toBe(true);
    expect(r.events.some(e => e.type === 'awaken')).toBe(false);
    // Walk up: they all start to get up, and stand ready once the awakening is done.
    r.s.player.pos = { x: camp.x, z: camp.z + AWAKEN.range - 1 };
    r = run(r.s, 2);
    const ids = new Set(mine.map(e => e.id)); // (a neighbouring wanderer may get up too)
    expect(r.events.filter(e => e.type === 'awaken' && ids.has(e.id))).toHaveLength(packed(camp.enemies).length);
    expect(r.s.enemies.filter(e => e.camp === camp.id).every(e => e.state === 'spawn')).toBe(true);
    r = run(r.s, secs(AWAKEN.time + AWAKEN.stagger + 0.2));
    expect(r.s.enemies.filter(e => e.camp === camp.id).every(e => e.state !== 'lying' && e.state !== 'spawn')).toBe(true);
  });

  it('the flight master flies you to any zone your side has quests in (only from beside him); you land by its own, its camps asleep, its name comes up; the Hearthstone (or a flight) brings you home', () => {
    const town = zoneSeed(5, 'town'), s = newGame(5, town, { level: 30 }); s.player.pos = { ...zone(s.worldSeed).flight.at, z: zone(s.worldSeed).flight.at.z + 12 };
    expect(flights(s)).toHaveLength(ZONES.filter(k => hasQuests(k) && !barred(k) && questsFor(k, 'alliance') && ZONE_LEVEL[k] < 60).length); // (whatever its level: you choose, Steve 2026-12-25; the dungeons are rifts: 2026-12-24)
    expect(land(s, 'jungle').s.worldSeed).toBe(town); // (too far from him)
    for (const k of ['jungle', 'haunted'] as const) {
      let r = flyTo(newGame(5, town, { level: 30 }), k);
      const z = zone(r.s.worldSeed);
      expect(z.kind).toBe(k); expect(r.events.some(e => e.type === 'flew' && e.to === k && e.name === z.name)).toBe(true);
      expect(r.s.player.pos).toEqual(z.flight.land);
      expect(r.s.camps).toHaveLength(z.camps.length); expect(r.s.camps.filter(c => c.status !== 'dormant').length).toBeLessThan(40); // (only those near enough to wake)
      const landed = r.events; r = run(r.s, secs(0.5));
      expect([...landed, ...r.events].some(e => e.type === 'cave' && e.name === z.town!.name)).toBe(true); // (its settlement)
      // On to another zone, and home.
      r = land(r.s, 'plains'); expect(zone(r.s.worldSeed).kind).toBe('plains');
      r = land(r.s, 'town'); expect(r.s.worldSeed).toBe(town);
    }
    const c = flyTo(newGame(5, town), 'jungle').s; c.enemies = [];
    const r = run(c, secs(HEARTH.cast + 0.5), (n: number) => ({ hearth: n === 0 }));
    expect(r.s.worldSeed).toBe(town);
    const by = zone(town).flight.land; expect(Math.hypot(r.s.player.pos.x - by.x, r.s.player.pos.z - by.z)).toBeLessThan(1.5); // (by the city's flight master)
  });

  it('a giver\'s quests are of the camps at your level (RAMP, Steve: "based on my current level")', () => {
    const s0 = newGame(3, zoneSeed(3, 'town'), { bounty: false }); // (the first Questfall's: a board's are all of the zone's one level)
    // (At a zone's entry level: its easiest camps, every zone; the other continents' is the level cap, where every camp is yours.)
    for (const k of ZONES.filter(k => hasQuests(k) && !barred(k) && questsFor(k, 'alliance') && ZONE_LEVEL[k] < 60)) {
      const sd = zoneSeed(s0.townSeed, k), qs = zoneQuests(s0, k, sd), s = structuredClone(s0);
      Object.assign(s, { questZone: k, zoneQuests: [], givers: [], quests: 5, level: ZONE_LEVEL[k as keyof typeof ZONE_LEVEL] });
      for (let n = 0; n < 3; n++) { const id = freshQuest(s, k)!; s.zoneQuests!.push(id); expect(questTier(qs.find(q => q.id === id)!, sd), `${k} ${id}`).toBe(0); }
    }
    // (Higher: the camps of your level, back in a zone you've outgrown too (not level 1 boars): the hardest work Elwynn has, the boss aside, is a tier short of the top.)
    for (const [k, level, want] of [['plains', 12, 2]] as const) {
      const sd = zoneSeed(s0.townSeed, k), qs = zoneQuests(s0, k, sd), s = structuredClone(s0);
      Object.assign(s, { questZone: k, zoneQuests: [], givers: [], quests: 5, level });
      for (let n = 0; n < 3; n++) { const id = freshQuest(s, k)!; s.zoneQuests!.push(id); const q = qs.find(x => x.id === id)!; if (killQuest(q)) expect(questTier(q, sd), `${k} ${level} ${id}`).toBeGreaterThanOrEqual(n < 2 ? want : want - 1); }
    }
  }, 30000);

  it('a quest names its zone: only kills there count, and away from it the guide leads to the flight master', () => {
    const s = take(arena(['canyonwolf', 0, -1.2]), 'dustpelts', 0, 'westfall');
    expect(objectives(s)).toEqual([zone(s.worldSeed).flight.at]);
    s.enemies[0].hp = 1;
    expect(run(s, secs(5), { strike: true }).s.givers[0].have).toBe(0); // (a canyon wolf in the forest doesn't count)
    const r = flyTo(take(newGame(1, 7), 'dustpelts', 0, 'westfall'), 'westfall'), z = zone(r.s.worldSeed);
    expect(objectives(r.s).length).toBeGreaterThan(1); // (the canyons' wolf packs: fewer as more kinds share the canyons)
    for (const o of objectives(r.s)) expect(z.camps.some(c => c.x === o.x && c.z === o.z && c.enemies.includes('canyonwolf')) || r.s.enemies.some(e => e.type === 'canyonwolf' && e.pos.x === o.x && e.pos.z === o.z)).toBe(true); // (a pack by the landing may already be up and about)
  });

  it('the rock is solid: you can\'t walk out of the cave\'s open cells', () => {
    const s = flyTo(newGame(1), 'cave').s, c = zone(s.worldSeed).dungeons[0];
    for (const dir of [{ x: 1, z: 0 }, { x: -1, z: 0 }, { x: 0, z: 1 }]) {
      const p = run(structuredClone(s), secs(4), { move: dir }).s.player.pos;
      expect(c.open.has(`${Math.floor(p.x / 4)},${Math.floor(p.z / 4)}`)).toBe(true);
    }
  });

});

describe('saving a run', () => {
  it('a quest held in a zone that no longer has its mobs moves to one that has them, its count kept', () => {
    const fresh = newGame(3), id = zoneQuests(fresh, 'crater').find(q => killQuest(q) && !zoneQuests(fresh, 'plains').some(p => p.id === q.id))!.id;
    const old = structuredClone(fresh); old.givers = [{ quest: id, have: 2, status: 'taken', where: 'plains', at: 0, step: 1 }];
    const g = carryOver(newGame(4), old).givers[0];
    expect(g.where).not.toBe('plains'); expect(zoneQuests(fresh, g.where).some(q => q.id === id)).toBe(true);
    expect([g.quest, g.have, g.status]).toEqual([id, 2, 'taken']);
  });

  it('the state survives JSON (as the run save stores it): a reloaded run plays on exactly the same', () => {
    let s = newGame(5, 5);
    const input = (k: number): Partial<Input> => ({ move: { x: Math.sin(k / 50), z: -0.6 }, strike: k % 30 === 0, ability: k % 97 === 0 ? 'heroic' : null });
    s = run(s, secs(20), input).s; // walk north into a camp, fighting
    const copy = JSON.parse(JSON.stringify(s)) as State;
    expect(copy).toEqual(s);
    const a = run(s, secs(10), k => input(k + 1200)).s, b = run(copy, secs(10), k => input(k + 1200)).s;
    expect(JSON.parse(JSON.stringify(b))).toEqual(JSON.parse(JSON.stringify(a))); // (the same values; a field set again may come back in another order)
  });
  it("a saved world whose camps aren't the zone's now plays on, its camps started afresh (Steve 2026-12-21: a black screen)", () => {
    let s = newGame(5, 5);
    s = run(s, secs(5), { move: { x: 0.3, z: -1 } }).s;
    const bad = JSON.parse(JSON.stringify(s)) as State;
    bad.camps = [...bad.camps, { id: 987654, status: 'dormant', timer: 0 }];
    bad.enemies = [...bad.enemies, ...(bad.enemies[0] ? [{ ...bad.enemies[0], id: 99999, camp: 987654 }] : [])];
    expect(() => run(JSON.parse(JSON.stringify(bad)) as State, secs(2), {})).not.toThrow(); // (skipped by the guard)
    expect(fitCamps(bad)).toBe(true);
    expect(bad.camps.some(c => c.id === 987654)).toBe(false);
    expect(bad.enemies.some(e => e.camp === 987654)).toBe(false);
    expect(fitCamps(bad)).toBe(false);
    expect(() => run(bad, secs(2), {})).not.toThrow();
  });
  it('a save from an older version is carried over: same place, health, resource and quests (Steve: "pick right back up where I was")', () => {
    const ws = zoneSeed(5, 'plains');
    let s = newGame(5, ws);
    s = run(s, secs(3), { move: { x: 0.4, z: -1 } }).s; // (walked out a way)
    for (const g of s.givers) g.status = 'taken';
    s.givers[0].have = 2;
    s.player.hp = Math.round(s.player.maxHp * 0.6); s.player.rage = 37; s.quests = 4; s.kills = 9;
    const old = JSON.parse(JSON.stringify(s)) as Record<string, unknown>;
    delete old.camps; (old as { brandNew?: number }).brandNew = 1; // (shapes changed: something gone, something unknown)
    (old.givers as Giver[]).push({ quest: 'noSuchQuest' as QuestId, have: 0, status: 'taken', where: 'plains' });
    const c = carryOver(newGame(5, ws, { level: s.level, xp: s.xp }), old as Partial<State>);
    expect(c.worldSeed).toBe(ws);
    expect(c.player.pos).toEqual(s.player.pos);
    expect(c.player.hp).toBe(s.player.hp);
    expect(c.player.rage).toBe(37);
    expect(c.givers).toEqual(s.givers); // (the unknown quest dropped)
    expect([c.quests, c.kills]).toEqual([4, 9]);
    run(c, secs(2), idle); // (and it plays on)
  });
  it('a carried-over spot now inside a wall falls back to the zone\'s landing place; a ghost stays a ghost', () => {
    const ws = zoneSeed(5, 'plains'), z = zone(ws);
    const fresh = newGame(5, ws, { level: 10, xp: 0 }), start = { ...fresh.player.pos };
    let bad = { x: 0, z: 0 };
    for (let x = -200; x < 200 && standable(z, bad); x += 3) for (let zz = -200; zz < 200; zz += 3) { const p = { x, z: zz }; const q = { ...p }; collide(ws, q, PLAYER.radius); if (!standable(z, q)) { bad = p; break; } }
    if (!standable(z, (() => { const q = { ...bad }; collide(ws, q, PLAYER.radius); return q; })())) {
      const c = carryOver(newGame(5, ws, { level: 10, xp: 0 }), { player: { ...fresh.player, pos: bad } });
      expect(c.player.pos).toEqual(start);
    }
    const ghost = carryOver(newGame(5, ws, { level: 10, xp: 0 }), { phase: 'ghost', corpse: { x: 3, z: 4 }, player: { ...fresh.player, hp: 0 } });
    expect(ghost.phase).toBe('ghost'); expect(ghost.corpse).toEqual({ x: 3, z: 4 });
  });
});

describe('landing', () => {
  it('faces the settlement gate on landing in a wild zone', () => {
    const s = newGame(5, zoneSeed(77, 'swamp'));
    const z = zone(s.worldSeed), g = z.town!.gates[0].at, p = s.player;
    const want = Math.atan2(g.x - p.pos.x, g.z - p.pos.z);
    expect(Math.abs(Math.atan2(Math.sin(p.facing - want), Math.cos(p.facing - want)))).toBeLessThan(1e-6);
  });
});
