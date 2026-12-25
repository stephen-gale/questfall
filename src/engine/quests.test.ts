// Quests, levelling and the board (every zone's own quests: maps.test.ts).
import { describe, expect, it } from 'vitest';
import { freshQuest, questTier, tidyBounties, trainerOf, fixCounts, boardAt, boardZones, bountyZones, tracked, questWay, exploredIn, zoneQuests, giverAt, giverHere, objective, objectives, questDef, step, zoneOpen } from './sim';
import { type QuestId, killQuest, MOB, QUESTS, RUN, campLevel, con, dealtBy, mobScale, takenFrom, xpFor, XP, mods, mobBase, DIFFICULTY, NORMAL, weaponFactor, xpToNext, killPay } from './talents';
import { EPIC, EPIC_SETS, epicItem, epicsLeft, isSetPiece, setTier, OWN_RATING, kitOf, ratingFor, usable, type Item } from './loot';
import { doorOf } from './town';
import { CELL, ZONES, standable, zone, zoneSeed } from './world';
import { landingPlace, placeAt, placesOf } from './explore';
import { rareNamed, rareType } from './rares';
import { ARPG, BOUNTY, LEVELLING, pace, HEARTH, QUEST, ENEMIES } from './tuning';
import { newGame, O, arena, run, secs, kill, killLoot, sure, take, there, home, flyTo, idle } from './testkit';

describe('a run', () => {

  it('starts at level 1; kills give XP', () => {
    const s = arena(['goblin', 0, -1.2]);
    expect(s.level).toBe(1);
    const r = kill(s);
    expect(r.s.xp).toBe(Math.round(XP.goblin * ARPG.kill * mobScale(1).xp));
    expect(r.s.kills).toBe(1);
  });

  it('a level-up is the ding: it heals fully and makes the character stronger, and the fight carries on', () => {
    const s = arena(['goblin', 0, -1.2], ['goblin', 3, -3]);
    s.xp = xpToNext(1) - 1; s.player.hp = 40;
    const r = kill(s);
    expect(r.events.some(e => e.type === 'levelUp' && e.level === 2)).toBe(true);
    expect(r.s.level).toBe(2);
    expect(r.s.player.maxHp).toBe(102);
    expect(r.s.player.hp).toBe(102);
    expect(mods(r.s).out / weaponFactor(OWN_RATING, 2)).toBeCloseTo(Math.pow(RUN.hp, (pace(2) - 1) / 6)); // level power keeps pace with the run levels' health (×1.5 every six levels; his own sword falls behind)
    expect(run(r.s, 30, { move: { x: 1, z: 0 } }).s.player.pos).not.toEqual(r.s.player.pos);
  });

  it('level and XP carry over from the character into the run, and XP gained is counted', () => {
    const s = newGame(1, 7, { level: 9, xp: 120 });
    expect(s.level).toBe(9); expect(s.xp).toBe(120);
    expect(s.player.maxHp).toBe(116);
  });
  it('quest names are each their own (the Chieftain\'s aren\'t all "The Chieftain\'s …")', () => {
    expect(new Set(QUESTS.map(q => q.name.split(' ')[0])).size).toBeGreaterThan(QUESTS.length / 2);
    expect(QUESTS.filter(q => q.kind === 'slay').every(q => !q.name.startsWith('The Chieftain'))).toBe(true);
  });

  it('exploring: each place found once for good, for XP and its name, then the zone explored', () => {
    const seed = zoneSeed(7, 'moonwood'), z = zone(seed), places = placesOf(z);
    expect(places.length).toBeGreaterThanOrEqual(15);
    expect(new Set(places.map(p => p.name)).size).toBe(places.length); // (no two of one name)
    // (Somewhere open in a place, nearest its middle.)
    const inPlace = (p: typeof places[number]) => [...z.dungeons[0].open].map(k => k.split(',').map(Number)).map(([cx, cz]) => ({ x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL }))
      .sort((a, b) => Math.hypot(a.x - p.x, a.z - p.z) - Math.hypot(b.x - p.x, b.z - p.z))[0];
    const m = z.marks![0], withMark = places[placeAt(z, m)]; // (a landmark has a name of its own)
    expect(Math.hypot(withMark.x - m.x, withMark.z - m.z)).toBeLessThan(CELL * 3);
    let s = newGame(7, seed); s.enemies = []; s.camps = [];
    s = run(s, 16).s;
    expect(exploredIn(s, z.kind)).toContain(landingPlace(z)); // (where you stand found at once)
    // (A new character's finds give just 1 XP: walking out of the city mustn't level you, Steve 2026-12-17.)
    const fresh = structuredClone(s); fresh.player.pos = inPlace(withMark);
    const early = run(fresh, 16).events.find(e => e.type === 'discover');
    expect(early && early.type === 'discover' && early.xp).toBe(1);
    s.level = 10;
    const k = places.indexOf(withMark);
    s.player.pos = inPlace(withMark);
    const r = run(s, 16), found = r.events.find(e => e.type === 'discover');
    expect(found && found.type === 'discover' && found.name).toBe(withMark.name);
    expect(found && found.type === 'discover' && found.xp).toBeGreaterThan(0);
    expect(found && found.type === 'discover' && found.xp).toBeLessThan(xpToNext(10) / 50); // (very small)
    expect(exploredIn(r.s, z.kind)).toContain(k);
    expect(run(r.s, 32).events.some(e => e.type === 'discover')).toBe(false);
    // (Every other place: the zone explored, once.)
    let t = r.s, explored = 0;
    for (const p of places) { t.player.pos = inPlace(p); const q = run(t, 16); explored += q.events.filter(e => e.type === 'explored').length; t = q.s; }
    expect(exploredIn(t, z.kind).length).toBe(places.length);
    expect(explored).toBe(1);
  });

  it('a rare elite always drops a blue or better, never a piece of a rift’s set (rifts.test.ts)', () => {
    const at30 = (have = {}) => { const s = newGame(7, zoneSeed(7, 'town'), { level: 60, xp: 0, cls: 'knight', have }); there(s); s.enemies = []; return s; };
    // A rare elite at 1 hp: a blue always (LOOT.epicShare of them an epic instead).
    let epics = 0, blues = 0, alone = 0;
    for (let seed = 1; seed <= 50; seed++) {
      const s = at30(); s.seed = seed;
      s.enemies = [{ id: 900, type: 'goblin', camp: 5, home: { ...s.player.pos }, pos: { x: s.player.pos.x, z: s.player.pos.z - 1.2 }, knock: { x: 0, z: 0 }, facing: 0, hp: 1, maxHp: 50, state: 'chase', t: 0, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0, level: 60, rare: 'Gorefang' }];
      const r = run(s, 40, { strike: true }), drops = r.events.filter(e => e.type === 'drop').map(e => (e as { item: Item }).item);
      if (!r.events.some(e => e.type === 'kill')) continue;
      blues += drops.filter(i => i.rarity === 'blue').length; epics += drops.filter(i => setTier(i)).length; alone += drops.filter(i => i.rarity === 'epic' && !isSetPiece(i)).length;
    }
    expect(blues + alone).toBeGreaterThan(40); expect(alone).toBeGreaterThan(0); expect(alone).toBeLessThan(blues / 3); expect(epics).toBe(0);
    // Holding every piece: none left.
    const all = Object.fromEntries(Object.keys(EPIC_SETS.knight.pieces).map(k => [k, EPIC.bracket[2]]));
    expect(epicsLeft('knight', all)).toEqual([]);
    const piece = epicItem('mage', 'chest', 1);
    expect(piece.rarity).toBe('epic'); expect(piece.level).toBe(60); expect(piece.stats.int).toBeGreaterThan(0); expect(usable('mage', piece)).toBe(true);
  });

  it('a rare elite now and then among a camp waking: its own name, tougher', () => {
    let found = 0;
    for (let seed = 1; seed <= 60 && !found; seed++) {
      const s = newGame(seed, zoneSeed(seed, 'moonwood'), { level: 12, xp: 0 });
      for (const c of zone(s.worldSeed).camps.slice(0, 40)) {
        const off = [30, -30, 26, -26, 34, -34].map(d => ({ x: c.x, z: c.z + d })).find(p => standable(zone(s.worldSeed), p)); // (30 m off, on open ground)
        if (!off) continue;
        const t = structuredClone(s); t.player.pos = off;
        const r = run(t, 2), rare = r.events.find(e => e.type === 'rare');
        if (rare && rare.type === 'rare') { const e = r.s.enemies.find(x => x.id === rare.id)!; expect(rareType(rareNamed(e.rare!)!)).toBe(e.type); expect(e.maxHp).toBeGreaterThan(ENEMIES[e.type].hp * 2); found++; break; }
      }
    }
    expect(found).toBe(1);
  });

  it("Questfall: a mob's grey goes straight into the bag, a green or better lies on the ground in its light, quest items count at the kill", () => {
    const s = sure(arena(['goblin', 0, -1.2]));
    s.enemies[0].rare = 'Gorefang'; // (a rare: always a blue or better, and a grey)
    take(s, 'ears'); s.givers[0].have = 0;
    let r = kill(s);
    const picked = r.events.filter(e => e.type === 'pickup').map(e => e.type === 'pickup' ? e.item.rarity : '');
    expect(picked).toContain('poor');
    expect(r.events.some(e => e.type === 'drop' && (e.item.rarity === 'blue' || e.item.rarity === 'epic'))).toBe(true); // (on the ground, its light seen; walked over, it's picked up)
    expect(r.events.some(e => e.type === 'bodyDrop')).toBe(false);
    expect(r.s.enemies.flatMap(e => e.items ?? [])).toHaveLength(0);
    expect(r.s.enemies.some(e => e.loot?.length || e.coin)).toBe(false);
    if (r.events.some(e => e.type === 'questItem')) expect(r.s.givers[0].have).toBe(1); // (no looting to do)
    const blue = r.s.loot.find(l => l.item.rarity === 'blue' || l.item.rarity === 'epic');
    if (blue) { r.s.player.pos = { ...blue.pos }; r = run(r.s, secs(ARPG.lie + 0.2)); }
    expect(r.s.found.some(i => i.rarity === 'blue' || i.rarity === 'epic')).toBe(true);
  });

  it('Questfall: with the bag full, a grey lies on the ground till you leave the zone (a trip to town keeps it); a body from before gives up what it holds, wherever you are', () => {
    const s = sure(arena(['goblin', 0, -1.2]));
    s.enemies[0].rare = 'Gorefang'; // (a rare: always a grey)
    s.enemies[0].hp = 1; s.fx = { ...s.fx, expertise: 1 };
    const r = run(s, secs(5), { strike: true, bagRoom: 0, bagFull: true });
    expect(r.events.some(e => e.type === 'pickup' && e.item.rarity === 'poor')).toBe(false);
    expect(r.s.loot.some(l => l.item.rarity === 'poor')).toBe(true); // (on the ground, there till you leave)
    expect(r.s.enemies.some(e => e.items?.length)).toBe(false);
    // Off to town (to sell), it waits; back in the zone, it's there again.
    let h = run(r.s, 1, { hearth: true, bagRoom: 0, bagFull: true }); h = run(h.s, secs(HEARTH.cast + 0.5), { bagRoom: 0, bagFull: true });
    expect(zone(h.s.worldSeed).kind).not.toBe('forest');
    expect(h.s.loot).toHaveLength(0); expect(h.s.lying?.at).toBe('forest');
    h.s.player.pos = { ...zone(h.s.worldSeed).flight.at }; h.s.recent.paths = [...new Set([...(h.s.recent.paths ?? []), 'forest' as const])];
    const f = run(h.s, secs(60), k => ({ fly: k === 0 ? 'forest' : undefined, bagRoom: 0, bagFull: true }));
    expect(zone(f.s.worldSeed).kind).toBe('forest');
    expect(f.s.loot.some(l => l.item.rarity === 'poor')).toBe(true); expect(f.s.lying).toBeUndefined();
    // A body left from an older build, far off, with an ear and a grey in it.
    const o = structuredClone(s); take(o, 'ears'); o.givers[0].have = 0;
    const old = structuredClone(o.enemies[0]);
    Object.assign(old, { id: 998, state: 'dead', hp: 0, t: 50, rare: undefined, pos: { x: O.x + 60, z: O.z + 60 }, loot: ['ears'], items: [{ id: 5000, kind: 'junk', name: 'Rag', level: 1, rarity: 'poor', value: 3, suffixes: [], stats: {} }] });
    o.enemies.push(old);
    const g = run(o, 1);
    expect(g.s.givers[0].have).toBe(1);
    expect(g.events.some(e => e.type === 'pickup' && e.item.name === 'Rag')).toBe(true);
    expect(g.s.enemies.find(e => e.id === 998)?.items ?? []).toHaveLength(0);
  });

  it('a kill counts for every quest taken that wants it (not those only on offer)', () => {
    const s = sure(arena(['goblin', 0, -1.2]));
    s.givers = [{ quest: 'chiefGoblins', have: 0, status: 'taken', where: 'forest' }, { quest: 'chiefWolves', have: 0, status: 'taken', where: 'forest' }, { quest: 'ears', have: 0, status: 'offer', where: 'forest' }];
    expect(killLoot(s).s.givers.map(g => g.have)).toEqual([1, 0, 0]);
    let both = false;
    for (let seed = 1; seed < 40 && !both; seed++) {
      const t = structuredClone(s); t.seed = seed; t.givers[2].status = 'taken';
      const h = killLoot(t).s.givers.map(g => g.have);
      expect(h[0]).toBe(1);
      both = h[2] === 1;
    }
    expect(both).toBe(true);
  });

  it('the Hearthstone: a cast, then by the city\'s flight master, wherever you were; moving stops it, a hit sets it back, and it can be used again straight away', () => {
    const s = arena(), z = zone(s.worldSeed);
    let r = run(s, 1, { hearth: true });
    expect(r.s.player.hearthT).toBeGreaterThan(HEARTH.cast - 0.1);
    r = run(r.s, secs(HEARTH.cast - 0.5));
    expect(r.s.player.pos).toEqual(O); // (still casting)
    r = run(r.s, secs(0.6));
    expect(r.events.some(e => e.type === 'hearthed')).toBe(true);
    expect(zone(r.s.worldSeed).kind).toBe('town'); expect(z.kind).toBe('forest');
    const by = zone(r.s.worldSeed).flight.land; expect(Math.hypot(r.s.player.pos.x - by.x, r.s.player.pos.z - by.z)).toBeLessThan(1.5);
    // Moving stops it; it can be cast again at once (no cooldown).
    const m = run(run(s, 1, { hearth: true }).s, 2, { move: { x: 1, z: 0 } });
    expect(m.s.player.hearthT).toBe(0); expect(m.events.some(e => e.type === 'hearth' && !e.on)).toBe(true);
    expect(run(m.s, 1, { hearth: true }).s.player.hearthT).toBeGreaterThan(0);
    // A hit sets it back.
    const g = sure(arena(['goblin', 0, -1.2])); g.enemies[0].cd = 0; g.enemies[0].hp = 9999; g.fx = { ...g.fx, dodge: -1, parry: -1, block: -1 };
    let c = run(g, 1, { hearth: true });
    c = run(c.s, secs(3));
    expect(c.events.some(e => e.type === 'hurt')).toBe(true);
    expect(c.s.player.hearthT).toBeGreaterThan(HEARTH.cast - 3 + 0.5);
  });

  it('slay and loot quests ask a count by level', () => {
    const s = arena();
    for (const [level, slay] of [[6, 5], [10, 6]]) { s.level = level; expect(questDef(s, 'chiefGorillas').need).toBe(slay); }
    expect(questDef(s, 'dreadsignets').need).toBe(5);
  });

  it('mobs that stand alone are asked for by a quarter fewer', () => {
    const s = arena();
    for (const [level, slay, collect] of [[1, 3, 3], [4, 4, 3], [6, 5, 4], [10, 6, 5]]) {
      s.level = level; // (three quarters of QUEST.ramp's 4, 5, 6, 8 and 3, 4, 5, 6)
      expect(questDef(s, 'chiefCrabs').need).toBe(slay); expect(questDef(s, 'crabclaws').need).toBe(collect);
    }
    expect(questDef(s, 'dinohides').need).toBe(5);
    expect(questDef(s, 'chiefWolves').need).toBe(6); expect(questDef(s, 'chiefKobolds').need).toBe(8);
  });

  it('a quest keeps the count it was taken at, whatever level you reach', () => {
    let s = newGame(7, zoneSeed(7, 'town'), { level: 5, xp: 0 }); const at = boardAt(s)!;
    s.player.pos = { x: at.x, z: at.z + 2 };
    s = run(s, 1, { board: 'town' }).s;
    const g = s.givers.map(g => questDef(s, g.quest).need);
    expect(s.givers.every(x => x.status === 'taken' && x.need !== undefined)).toBe(true);
    s.level = 30;
    expect(s.givers.map(x => questDef(s, x.quest).need)).toEqual(g);
  });

  it('a quest held in an older save is fixed at its count now, and done if that is met', () => {
    const s = arena(); s.level = 5;
    s.givers = [{ quest: 'chiefCrabs', have: 8, status: 'taken', where: 'cove' }, { quest: 'chiefWolves', have: 2, status: 'taken', where: 'forest' }];
    fixCounts(s); s.level = 12;
    expect(s.givers[0]).toMatchObject({ status: 'done', have: 4, need: 4 });
    expect(s.givers[1]).toMatchObject({ status: 'taken', have: 2, need: 4 }); expect(questDef(s, 'chiefWolves').need).toBe(4);
  });

  it('a slay quest counts its kills and finishes on the last, with no boss', () => {
    const q = QUESTS.find(x => x.id === 'chiefWolves')!;
    const s = arena(['wolf', 0, -1.2]); take(s, q.id, questDef(s, q.id).need - 1);
    const r = kill(s);
    expect(r.events.some(e => e.type === 'bossRises')).toBe(false);
    expect(r.events.some(e => e.type === 'questReady')).toBe(true);
    expect(r.s.boss).toBeNull();
  });

  it('a boss quest: he waits in his lair (the forest\'s in the ruins) with two guards, rising as you near it; defeating him finishes it, and the run goes on', () => {
    const q = QUESTS.find(x => x.id === 'bossForest')!, z = zone(7);
    const s = take(newGame(1, 7), q.id);
    s.camps.forEach(c => { c.status = 'cleared'; c.timer = 999; });
    const far = run(s, 2);
    expect(far.s.boss).toBeNull(); // (not while you're far off)
    expect(objective(far.s)!.target).toEqual(z.lairs.forest!); // the arrow leads to his lair
    s.player.pos = { x: z.lairs.forest!.x, z: z.lairs.forest!.z + 20 };
    let r = run(s, 2);
    expect(r.events.some(e => e.type === 'bossRises')).toBe(true);
    const boss = r.s.enemies.find(e => e.id === r.s.boss)!;
    expect(boss.type).toBe('chieftain');
    expect(Math.hypot(boss.pos.x - z.lairs.forest!.x, boss.pos.z - z.lairs.forest!.z)).toBeLessThan(10);
    const guards = r.s.enemies.filter(e => e.type === 'guard');
    expect(guards).toHaveLength(2);
    for (const g of guards) { expect(g.maxHp).toBeGreaterThan(ENEMIES.brute.hp / 2); expect(g.maxHp).toBeLessThan(boss.maxHp / 2); }
    // He waits for you rather than coming for you.
    r = run(r.s, secs(3));
    expect(['spawn', 'idle']).toContain(r.s.enemies.find(e => e.id === r.s.boss)!.state);
    // Leave him be and he sinks back; come back and he's there again.
    const distant = [...z.camps].sort((a, b) => Math.hypot(b.x - z.lairs.forest!.x, b.z - z.lairs.forest!.z) - Math.hypot(a.x - z.lairs.forest!.x, a.z - z.lairs.forest!.z))[0];
    const away = run({ ...r.s, player: { ...r.s.player, pos: { x: distant.x, z: distant.z } } }, 2); // (well away: the camp furthest from the lair)
    expect(away.s.boss).toBeNull(); expect(away.s.enemies.filter(e => e.camp === 0)).toHaveLength(0);
    const t = r.s; t.enemies = [{ ...boss, pos: { x: t.player.pos.x, z: t.player.pos.z - 1.6 }, state: 'chase', hp: 1 }]; t.fx = { ...t.fx, expertise: 1 }; // (sure to land: he's far above a new character)
    r = run(t, secs(5), { strike: true });
    expect(r.events.some(e => e.type === 'bossDown')).toBe(true);
    expect(r.events.some(e => e.type === 'questReady')).toBe(true);
    expect(r.events.filter(e => (e.type === 'drop' || e.type === 'bodyDrop') && e.item.kind !== 'junk')).toHaveLength(0); // nothing of his own but junk: the quest's reward comes from the board
    expect(r.s.boss).toBeNull();
    expect(r.s.phase).toBe('fight');
    expect(r.s.givers[0].status).toBe('done');
    expect(run(r.s, 30, { move: { x: 1, z: 0 } }).s.player.pos).not.toEqual(r.s.player.pos);
  });

});

describe('bounties (Last Stand, as Diablo 3\'s)', () => {
  it('three bounties at a time, one objective each in three zones; handed in at the board only once all three are done, for one green or blue falling out of it; then three more', () => {
    const s0 = newGame(7, zoneSeed(7, 'town'), { level: 12, xp: 0 });
    expect(s0.givers).toHaveLength(BOUNTY.board);
    expect(new Set(boardZones(s0)).size).toBe(BOUNTY.board); // (up on the board, to take there yourself)
    expect(bountyZones(s0)).toEqual([]);
    expect(s0.givers.every(g => g.status === 'offer' && BOUNTY.kinds.includes(questDef(s0, g.quest).kind))).toBe(true);
    expect(ZONES.every(k => zoneOpen(s0, k))).toBe(true); // (every zone open, its mobs at your level)
    const at0 = boardAt(s0)!;
    s0.player.pos = { x: at0.x, z: at0.z + 2 };
    let r = run(s0, 1, { board: 'town' });
    expect(r.events.some(e => e.type === 'bountiesTaken')).toBe(true);
    const s = r.s;
    expect(s.givers.every(g => g.status === 'taken')).toBe(true);
    expect(new Set(bountyZones(s)).size).toBe(BOUNTY.board);
    const [k] = bountyZones(s);
    r = flyTo(s, k);
    expect(r.s.givers).toHaveLength(BOUNTY.board);
    expect(r.s.givers.some((_, j) => giverHere(r.s, j))).toBe(false); // (no one in the settlement takes them or hands them in (Steve 2026-12-20))
    expect(objectives(r.s).some(o => r.s.givers.some((_, j) => { const p = giverAt(r.s, j); return p.x === o.x && p.z === o.z; }))).toBe(false); // (the arrow's on the quest, not a settlement giver)
    const xp0 = r.s.xp + r.s.level * 1e6;
    const g = r.s.givers.find(x => x.where === k)!;
    g.have = questDef(r.s, g.quest).need; g.status = 'done';
    r = run(r.s, 1);
    expect(r.s.givers[tracked(r.s)!].status).toBe('taken'); // (the next unfinished one active)
    r = flyTo(r.s, 'town');
    const at = boardAt(r.s)!;
    r.s.player.pos = { x: at.x, z: at.z + 2 };
    r = run(r.s, 1, { board: 'town' });
    expect(r.events.some(e => e.type === 'bountiesDone')).toBe(false); // (not till all three are done)
    for (const x of r.s.givers) { x.have = questDef(r.s, x.quest).need; x.status = 'done'; }
    const before = r.s.givers.map(x => x.quest);
    r = run(r.s, 1, { board: 'town' });
    expect(r.events.filter(e => e.type === 'questDone')).toHaveLength(BOUNTY.board);
    expect(r.events.some(e => e.type === 'bountiesDone')).toBe(true);
    const drops = r.events.filter(e => e.type === 'drop');
    expect(drops).toHaveLength(BOUNTY.cache);
    for (const d of drops) if (d.type === 'drop') { expect(['green', 'blue']).toContain(d.item.rarity ?? 'green'); expect(Math.hypot(d.pos.x - at.x, d.pos.z - at.z)).toBeLessThan(BOUNTY.drop + 2.5); }
    expect(r.s.xp + r.s.level * 1e6).toBeGreaterThan(xp0);
    // The first time, a visit to your trainer first (no reward), the next three once you've opened the building.
    expect(r.s.givers.map(x => x.quest)).toEqual(['trainer']);
    expect(bountyZones(r.s)).toEqual([]);
    expect(objectives(r.s)).toEqual([doorOf(trainerOf(r.s)!)]); // (the guide leads to its door)
    r = run(r.s, 1, { visit: 'market' });
    expect(r.s.givers.map(x => x.quest)).toEqual(['trainer']);
    const lvl = r.s.level, xp1 = r.s.xp;
    r = run(r.s, 1, { visit: 'trainer' });
    expect(r.events.some(e => e.type === 'bountiesUp')).toBe(true);
    expect(r.s.level === lvl && r.s.xp === xp1).toBe(true);
    expect(r.s.givers).toHaveLength(BOUNTY.board);
    expect(r.s.givers.every(x => x.status === 'offer')).toBe(true);
    expect(r.s.givers.map(x => x.quest)).not.toEqual(before);
    r = run(r.s, 1, { board: 'town' });
    expect(r.s.givers.every(x => x.status === 'taken')).toBe(true);
    // Later: from level 10 with a talent point to spend, to the trainer again; the bag full, to the market too.
    for (const x of r.s.givers) { x.have = questDef(r.s, x.quest).need; x.status = 'done'; }
    r.s.level = Math.max(r.s.level, 12); r.s.talents = {};
    r = run(r.s, 1, { board: 'town', bagFull: true });
    expect(r.s.givers.map(x => x.quest).sort()).toEqual(['market', 'talents']);
    r = run(r.s, 1, { visit: 'trainer' });
    expect(r.s.givers.map(x => x.quest)).toEqual(['market']);
    r = run(r.s, 1, { visit: 'market' });
    expect(r.s.givers).toHaveLength(BOUNTY.board);
  });
});

describe('the board and the mobs its quests are on', () => {
  it('never the same mobs twice in a set, nor again in the next (Steve 2026-12-19)', () => {
    for (const level of [1, 12, 40, 60]) for (let seed = 1; seed <= 15; seed++) {
      let s = newGame(seed, zoneSeed(7, 'town'), { level }), before: string[] = [];
      const at = boardAt(s)!; s.player.pos = { x: at.x, z: at.z + 2 };
      for (let set = 0; set < 5; set++) {
        expect(s.givers).toHaveLength(BOUNTY.board);
        const mobs = s.givers.flatMap(g => [...new Set<string>(questDef(s, g.quest).from)]), where = `level ${level}, seed ${seed}, set ${set}: ${s.givers.map(g => g.quest)}`;
        expect(new Set(mobs).size, where).toBe(mobs.length);
        expect(mobs.filter(m => before.includes(m)), where).toEqual([]);
        before = mobs;
        s = run(s, 1, { board: 'town' }).s;
        for (const g of s.givers) { g.have = questDef(s, g.quest).need; g.status = 'done'; }
        s = run(s, 1, { board: 'town' }).s;
        s = run(s, 1, { visit: 'trainer' }).s; // (an errand between sets, if there's one)
      }
    }
  });
});

describe('the quest log', () => {
  it('one can be given up from the log, anywhere, its count lost', () => {
    const s = take(arena(), 'ears', 3);
    const r = run(s, 1, { abandon: 0 });
    expect(r.s.givers[0]).toMatchObject({ status: 'offer', have: 0 });
    expect(r.events.some(e => e.type === 'questAbandon')).toBe(true);
    expect(run(r.s, 1, { abandon: 0 }).events.some(e => e.type === 'questAbandon')).toBe(false); // (only on offer: nothing to give up)
  });
});

describe('levelling pace', () => {
  it('the first levels come quickly; then the same pace to 20 (Steve 2026-12-20: no slowing at 7), and a little longer each to 60 (Steve 2026-12-25)', () => {
    expect(xpToNext(1)).toBeLessThanOrEqual(8 * 4 * XP.goblin * ARPG.kill * mobScale(1).xp); // (a few camps of goblins to level 2)
    const quests = (level: number) => xpToNext(level) / (QUEST.xp * mobScale(level).xp); // (quests' XP at your level)
    const kills = (level: number) => xpToNext(level) / (XP.goblin * ARPG.kill * mobScale(level).xp); // (kills of your own level)
    for (let l = LEVELLING.from; l <= 20; l++) {
      expect(quests(l), `level ${l}`).toBeCloseTo(LEVELLING.quests, 1);
      expect(kills(l) / kills(LEVELLING.from), `level ${l}`).toBeGreaterThan(0.95);
      expect(kills(l) / kills(LEVELLING.from), `level ${l}`).toBeLessThan(1.05);
    }
  });
  it('past 20 each level takes about 2% longer than the last, 59 twice as long as 20', () => {
    const work = (level: number) => xpToNext(level) / mobScale(level).xp;
    for (let l = 20; l < 59; l++) { expect(work(l + 1) / work(l), `level ${l + 1}`).toBeGreaterThan(1.01); expect(work(l + 1) / work(l), `level ${l + 1}`).toBeLessThan(1.03); }
    expect(work(59) / work(20)).toBeCloseTo(2, 1);
  });
  it('no level is a wall after the one before (Steve 2026-12-25: "super fast 1-5 then progress stalled suddenly")', () => {
    const pays = (level: number) => XP.goblin * killPay(level) * mobScale(level).xp, kills = (level: number) => xpToNext(level) / pays(level);
    for (let l = 4; l < 59; l++) {
      expect(kills(l + 1) / kills(l), `level ${l + 1}`).toBeLessThan(1.8); // (more kills each, never twice as many)
      expect(pays(l + 1) / pays(l), `level ${l + 1}`).toBeGreaterThan(0.98); // (a kill of your own level never suddenly gives less)
    }
  });

  it('kills give little XP: the quest is most of a run', () => {
    const q = QUESTS[1], kills = 2 * q.need / q.chance;
    expect(kills * XP.goblin).toBeLessThan(q.xp / 2);
  });

  it('the guide points to the nearest of a quest\'s mobs, one you\'re fighting too', () => {
    const s = take(arena(['goblin', 0, -1.4]), 'ears');
    s.enemies[0].hp = 999; s.enemies[0].maxHp = 999; s.enemies[0].cd = 99;
    const r = run(s, secs(0.3), { strike: true });
    expect(objective(r.s)!.target).toEqual(r.s.enemies[0].pos); // (the screen hides it when it's in view)
  });

  it('the active quest: the golden arrow head leads to its nearest mob, and from another zone the way there; the one for the zone you\'re in active by itself', () => {
    const s = take(arena(['goblin', 0, -6], ['goblin', 0, 30]), 'ears');
    s.givers[1] = { ...s.givers[1], quest: 'chiefBoars', where: 'plains', status: 'taken' };
    expect(questWay(s)).toBeNull(); // (none active yet)
    let r = step(s, idle).state;
    expect(r.track).toEqual({ k: 0, quest: 'ears' }); // (the zone you're in first)
    for (const e of r.enemies) e.state = 'idle'; // (not walking home: out where they can be fought)
    expect(questWay(r)!.target).toEqual(r.enemies[0].pos); // the nearest of its mobs
    r.track = { k: 1, quest: 'chiefBoars' };
    expect(questWay(r)!.target).toEqual(zone(r.worldSeed).flight.at); // (another zone's: the flight master)
    r.givers[1] = { ...r.givers[1], quest: 'chiefWolves' };
    expect(questWay(r)).toBeNull(); // a different quest in its place isn't the one made active
  });

  it('mob levels, as in WoW: the gap to yours colours its level and changes the fight both ways (and the XP)', () => {
    expect(con(1, 11)).toBe('grey'); expect(con(2, 11)).toBe('green'); expect(con(8, 11)).toBe('green');
    expect(con(9, 11)).toBe('white'); expect(con(13, 11)).toBe('white'); expect(con(14, 11)).toBe('red');
    expect(con(20, 11)).toBe('red'); expect(con(21, 11)).toBe('skull');
    expect(dealtBy(10, 10)).toBe(1); expect(takenFrom(10, 10)).toBe(1);
    expect(dealtBy(5, 10)).toBeGreaterThan(1.7); expect(takenFrom(5, 10)).toBeLessThan(0.6); // green: easy
    expect(dealtBy(15, 10)).toBeLessThan(0.6); expect(takenFrom(15, 10)).toBeGreaterThan(1.7); // red: hard
    expect(dealtBy(25, 10)).toBe(MOB.dealt[0]); expect(takenFrom(25, 10)).toBe(MOB.taken[1]); // skull: no chance
    const at = (level: number, mob: number) => {
      const s = newGame(1, 7, { level, xp: 0 });
      // (Out in the arena, not inside the settlement's walls where it would evade; nothing else about, the zone explored.)
      s.recent.places = { [zone(s.worldSeed).kind]: placesOf(zone(s.worldSeed)).map((_, k) => k) }; for (const c of s.camps) { c.status = 'cleared'; c.timer = 999; }
      s.player.pos = { ...O };
      const p = s.player.pos; s.enemies = [{ id: 900, type: 'brute', level: mob, camp: 0, home: { ...p }, pos: { x: p.x, z: p.z - 1.6 }, knock: { x: 0, z: 0 }, facing: 0, hp: 1, maxHp: 130, state: 'chase', t: 0, cd: 99, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 }];
      return run(s, secs(6), { strike: true }).s.xpRun;
    };
    expect(at(5, 5)).toBe(Math.round(XP.brute * ARPG.kill * mobScale(5).xp));
    expect(at(20, 20)).toBe(Math.round(XP.brute * ARPG.kill * LEVELLING.kill * mobScale(20).xp)); // (from level 20 a kill pays half: Steve 2026-12-25)
    expect(at(5, 8)).toBeGreaterThan(at(5, 5)); // higher: more
    expect(at(10, 5)).toBeLessThan(Math.round(XP.brute * ARPG.kill * mobScale(5).xp)); // lower: less
    expect(at(15, 5)).toBe(0); // grey: none
    // Farming a lower run's quests isn't worth it: a quest two run levels down (grey) gives a twentieth, one run level
    // down (green) well under half.
    expect(xpFor(3, 14, true)).toBe(MOB.greyQuest);
    expect(xpFor(4, 14 + 1, true)).toBeLessThan(0.5);
  });

  it('a fight with a mob of your own level is about the same at every level (Easy\'s a little below you, Hard\'s above), gentler for a new character', () => {
    // Hits for a goblin of your level on the difficulty, by a character of `me` level with a weapon of his level (combo damage).
    const hits = (me: number, difficulty = NORMAL) => {
      const s = newGame(1, 7, { level: me, xp: 0, difficulty, kit: kitOf({ main: { id: 1, kind: 'one', name: 'x', level: me, weapon: 'sword', damage: ratingFor(me), suffixes: [], stats: {} } }) }), lv = mobBase(me, difficulty);
      return ENEMIES.goblin.hp * mobScale(lv).hp / (mods(s).out * dealtBy(lv, me) * 12);
    };
    for (const l of [24, 36, 48, 60]) expect(hits(l)).toBeCloseTo(hits(16), 0);
    expect(hits(2)).toBeLessThan(hits(16) * 0.9); expect(hits(9)).toBeLessThan(hits(16) * 0.8); // (mobs of levels 1–9 gentler, to learn on)
    expect(hits(32, 0)).toBeLessThan(hits(32)); expect(hits(32, 2)).toBeGreaterThan(hits(32)); // (Easy, Hard)
  });

});

describe('difficulty', () => {
  it('the mobs are your level wherever you go (Steve 2026-12-20): Easy two below, Hard two above; Normal by default', () => {
    expect(DIFFICULTY.map(d => d.name)).toEqual(['Easy', 'Normal', 'Hard']);
    expect(newGame(1, 7).difficulty).toBe(NORMAL);
    const camp = (level: number, difficulty: number) => {
      const s = newGame(1, 7, { level, xp: 0, difficulty }), c = zone(7).camps[0];
      s.camps[0].status = 'dormant'; s.player.pos = { x: c.x, z: c.z + 10 };
      return run(s, 2).s.enemies.filter(e => e.camp === c.id)[0];
    };
    const heavy = !!ENEMIES[camp(10, NORMAL).type].poise;
    for (const [lv, d] of [[10, 0], [10, 1], [10, 2], [20, 1], [3, 0]] as const) expect(camp(lv, d).level, `${lv} ${d}`).toBe(campLevel(mobBase(lv, d), 0, heavy));
    expect(mobBase(10, 0)).toBe(8); expect(mobBase(10, 1)).toBe(10); expect(mobBase(10, 2)).toBe(12); expect(mobBase(1, 0)).toBe(1);
  });
});

describe('fresh quests', () => {
  it('a new set on the board forgets what the zones gave before: Elwynn Forest\'s bosses come up again', () => {
    const s = newGame(5, zoneSeed(5, 'town'), { level: 30 }); s.quests = 10; s.zoneQuests = zoneQuests(s, 'plains').map(q => q.id);
    s.givers = []; tidyBounties(s);
    expect(s.zoneQuests.length).toBeLessThan(3); expect(s.givers).toHaveLength(BOUNTY.board);
  });
  it('at 60 the board draws on easy camps\' quests in every zone, not only the hardest (Steve\'s backlog)', () => {
    const tiers = (level: number) => {
      const s = newGame(5, zoneSeed(5, 'town'), { level }), seen = new Set<number>(); s.quests = 10;
      for (let n = 0; n < 60; n++) { s.givers = []; s.zoneQuests = []; const id = freshQuest(s, 'plains')!, q = QUESTS.find(q => q.id === id)!; if (killQuest(q)) seen.add(questTier(q, zoneSeed(s.townSeed, 'plains'))); s.recent.quests = [q.id, ...s.recent.quests].slice(0, 8); }
      return seen;
    };
    expect(Math.min(...tiers(60))).toBe(0); expect(Math.min(...tiers(59))).toBeGreaterThan(0);
  });
  it('remembers the zones flown to and the quests taken, most recent first, and carries them over', () => {
    let s = home(newGame(7, 7));
    s = flyTo(s, 'jungle').s; s = flyTo(s, 'desert').s; s = flyTo(s, 'jungle').s; s = flyTo(s, 'town').s;
    expect(s.recent.zones).toEqual(['jungle', 'desert']); // (the town isn't a zone you're sent to)
    s.recent.quests = ['ears'];
    expect(newGame(8, 7, { recent: s.recent }).recent).toMatchObject({ zones: ['jungle', 'desert'], quests: ['ears'] });
    expect(newGame(8, 7, { recent: { zones: ['nowhere' as 'jungle', 'jungle'], quests: ['gone' as QuestId] } }).recent).toMatchObject({ zones: ['jungle'], quests: [] }); // (what's gone from the game is forgotten)
  });

});

describe('what quests ask', () => {
  it('only WoW\'s own kinds of objective are offered (Steve: no made-up ones)', () => {
    for (const id of ['snares', 'proclamations', 'holywater', 'felcauldrons', 'charges']) expect(QUESTS.find(q => q.id === id)!.off).toBe(true);
    const s = newGame(3);
    for (const k of ZONES) expect(zoneQuests(s, k).some(q => q.off)).toBe(false);
  });

});

describe('the quests\' story (Steve, 2026-12-17)', () => {
  it('every quest that can be given has its giver\'s words, offering it and on its handing in; every zone its three named givers', async () => {
    const { STORY, GIVERS, contactOf, questStory } = await import('./story');
    for (const q of QUESTS.filter(q => !q.off)) { expect(STORY[q.id], q.id).toBeDefined(); expect(STORY[q.id]![0].length).toBeGreaterThan(30); }
    for (const k of ZONES) if (GIVERS[k]) expect(new Set(GIVERS[k]!.map(p => p.name)).size, k).toBe(3); // (every quest is the board's: no zone needs givers of its own)
    expect(contactOf('plains', 'mill')).toEqual(contactOf('plains', 'mill')); // (always the same one there)
    const t = questStory(QUESTS.find(q => q.id === 'dispatch')!, { name: 'Brynja', cls: 'Warrior', zone: 'Elwynn Forest', settlement: 'Goldshire', to: 'Scout Edda Rook', mark: 'the lumber mill' });
    expect(t.tell).toContain('Scout Edda Rook'); expect(t.tell).toContain('the lumber mill'); expect(t.tell).not.toContain('{');
    // (Every placeholder filled, {class} too, in every quest's words.)
    const c = { name: 'Brynja', cls: 'Warrior', zone: 'Elwynn Forest', settlement: 'Goldshire', to: 'Scout Edda Rook', mark: 'the lumber mill', city: 'Stormwind' };
    for (const q of QUESTS) { const w = questStory(q, c, 2); expect(w.tell + w.wait + w.done, q.id).not.toContain('{'); }
  });

  it('no two quests share a title or their words, and none speaks of a land or a gang that isn\'t in every zone it\'s given in (Steve 2026-12-24)', async () => {
    const { STORY } = await import('./story'), { MAPS, hasQuests } = await import('./maps'), { lookOf } = await import('./maps');
    const s = newGame(3), given = new Map<QuestId, string[]>();
    for (const k of ZONES) for (const q of hasQuests(k) ? zoneQuests(s, k) : []) given.set(q.id, [...(given.get(q.id) ?? []), k]);
    const all = [...given.keys()], names = all.map(id => QUESTS.find(q => q.id === id)!.name), said = all.flatMap(id => STORY[id]!);
    expect(names.filter((n, i) => names.indexOf(n) !== i)).toEqual([]); expect(said.filter((n, i) => said.indexOf(n) !== i)).toEqual([]);
    const LAND: [RegExp, string[]][] = [[/\bsnow|frostbite/i, ['snow', 'hinterlands']], [/\bdunes?\b|\bsands\b/i, ['desert']], [/\bjungle/i, ['jungle', 'crater']], [/\bmarsh|\bmire\b|\bswamp/i, ['swamp']], [/\bmoonlit/i, ['moonwood']]];
    const GANG: [RegExp, string[]][] = [[/Defias/, ['woodbandit', 'banditmage']], [/Syndicate/, ['footpad', 'shadowmage']], [/tiger/i, ['tiger']], [/\btar\b/i, ['tarbeast']]];
    const wrong: string[] = [];
    for (const [id, zones] of given) {
      const q = QUESTS.find(q => q.id === id)!, words = [q.name, q.items, ...STORY[id]!].join(' ');
      if (q.in) continue; // (a guardian's is his own zone's)
      for (const [w, looks] of LAND) if (w.test(words)) for (const k of zones) if (!looks.includes(lookOf(k as never))) wrong.push(`${id} in ${k}: ${w}`);
      for (const [w, mobs] of GANG) if (w.test(words) && q.from.length) for (const k of zones) if (!MAPS[k as keyof typeof MAPS]!.pockets.some(p => mobs.includes(p[0]))) wrong.push(`${id} in ${k}: ${w}`);
    }
    expect(wrong).toEqual([]);
  });

  it('a slay quest names all of what it asks for: "Slay 10 wind serpents", not "Slay 10 wind"', async () => {
    const { slayLine } = await import('./story'), line = (id: QuestId) => slayLine(QUESTS.find(q => q.id === id)!);
    expect(line('chiefSerpents')).toBe('Slay 10 wind serpents'); expect(line('chiefBanshees')).toBe('Lay to rest 10 banshees'); expect(line('chiefTauren')).toBe('Slay 10 Grimtotem');
    for (const q of QUESTS.filter(q => q.kind === 'slay')) expect(slayLine(q), q.id).not.toMatch(/ (slain|felled|wrecked|uprooted|shattered|banished|broken|burned|rest)$/);
  });

  it('no one in a settlement gives or takes quests: the board in the city does (Steve 2026-12-20)', () => {
    for (const k of ['plains', 'forest', 'swamp'] as const) expect(zone(zoneSeed(3, k)).town!.folk.filter(f => f.giver !== undefined)).toHaveLength(0);
  });
});
