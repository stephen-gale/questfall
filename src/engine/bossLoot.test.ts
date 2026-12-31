// Bosses' own weapons, shields and armour (Steve 2026-12-24).
import { describe, expect, it } from 'vitest';
import { BOSS_ARMS, armKey, armOf, armsAt, armsFrom, bossItem } from './bossLoot';
import { isDungeonBoss } from './dungeonBosses';
import { GUARDIANS, guardianIn, type GuardianId } from './guardians';
import { CLASSES, hasSet, EPIC_SETS, SETS, epicItem, isSetPiece, upgradeItem, usable, type Item } from './loot';
import { isRift, mapOf } from './maps';
import { rareId, ZONE_RARES } from './rares';
import { ROAD, stepOf } from './rifts';
import { idle, newGame, run } from './testkit';
import { step, stoneAt } from './sim';
import { RIFT_LOOT } from './tuning';
import { RACES_FOR } from '../ui/races';
import type { WildKind } from './world';
import { zoneSeed } from './world';
import { SKINS } from '../ui/armourSkins';
import { OWN_COVERS } from '../ui/tierSets';
import guide from '../../docs/mechanics.md?raw';
import armourGuide from '../../docs/boss-armour.md?raw';

const RARES = new Set(Object.values(ZONE_RARES).flat().map(r => rareId(r.name)));
const files = (g: Record<string, unknown>, end: string) => new Set(Object.keys(g).map(p => p.split('/').pop()!.replace(end, '')));
const models = files(import.meta.glob('../../public/models/props/gw_*.glb', { query: '?url' }), '.glb');
const tiers = files(import.meta.glob('../../public/models/tiers/*_*.glb', { query: '?url' }), '.glb');
const pictures = files(import.meta.glob('../../public/item-icons/[wb]_*.webp', { query: '?url' }), '.webp');
const bossesOf = (k: WildKind) => mapOf(k)?.bosses?.map(b => b[0] as GuardianId) ?? [guardianIn(k)!];
const old = ROAD.slice(0, ROAD.findIndex(s => s.zone === 'naxxramas') + 1), far = ROAD.slice(old.length);
// (no weapon, shield, helm, shoulders or chest of theirs was picked; they leave a set-less epic)
const NONE = ['thredd', 'stalag', 'feugenn', 'rokadd', 'thaladred', 'sanguinar', 'capernian', 'telonicus', 'gathios', 'zerevor', 'malande', 'veras', 'shadron', 'tenebron', 'vesperon', 'flamewatcher', 'stormwatcher', 'icewatcher', 'stonewatcher', 'svalna', 'saviana', 'baltharus', 'zarithrian', 'halion'];

describe('bosses\' own weapons, shields and armour', () => {
  it('each has a boss, a model and a picture of its own, and is in docs/mechanics.md', () => {
    for (const a of BOSS_ARMS) {
      for (const b of a.from) expect(b.startsWith('rare:') ? RARES.has(b) : b.startsWith('trash:') ? isRift(b.slice(6) as WildKind) : GUARDIANS[b as GuardianId], `${a.name}: ${b}`).toBeTruthy();
      expect(a.skin ? armourGuide : guide, a.name).toContain(a.name);
      if (a.skin) expect(pictures.has(`b_${a.skin}`), `b_${a.skin}.webp`).toBe(true);
      else { expect(models.has(`gw_${a.look}`), `gw_${a.look}.glb`).toBe(true); expect(pictures.has(`w_${a.look}`), `w_${a.look}.webp`).toBe(true); }
    }
    expect(new Set(BOSS_ARMS.map(armKey)).size).toBe(BOSS_ARMS.length);
  });
  it('armour is a shared shape in its own colours, or a model of its own on every race that can wear it', () => {
    const wearers = { plate: ['knight', 'paladin'], leather: ['rogue', 'archer', 'druid'], cloth: ['mage', 'priest', 'warlock'], mail: ['shaman'] } as const;
    const own = BOSS_ARMS.filter(a => a.skin && !SKINS[a.skin]); expect(own.length).toBe(50);
    for (const a of own) for (const cls of wearers[a.material!]) for (const r of RACES_FOR[cls]) { const f = `${a.material}_${a.skin}${r === 'human' ? '' : `_${r}`}`; expect(tiers.has(f), `${f}.glb`).toBe(true); }
    for (const id of Object.keys(OWN_COVERS)) expect(own.some(a => a.skin === id && a.kind === 'head'), id).toBe(true);
    for (const id of Object.keys(SKINS)) expect(BOSS_ARMS.some(a => a.skin === id), id).toBe(true);
  });
  it('none shares its name with another or a set\'s piece', () => {
    const names = BOSS_ARMS.map(a => a.name); expect(new Set(names).size).toBe(names.length);
    const pieces = new Set([EPIC_SETS, ...SETS].flatMap(s => Object.values(s).flatMap(c => Object.values(c.pieces).map(p => p!.name))));
    for (const n of names) expect(pieces.has(n), n).toBe(false);
  });
  it('nearly every boss leaves something, and every class has plenty to find in each world', () => {
    const none = [...new Set(ROAD.flatMap(st => bossesOf(st.zone)))].filter(b => !BOSS_ARMS.some(a => a.from.includes(b)) && !isDungeonBoss(b)); // (a smaller dungeon's others leave a rare or epic of any kind, if none of their own)
    expect(none).toEqual(NONE);
    for (const st of ROAD) expect(bossesOf(st.zone).some(b => !none.includes(b)) || st.zone === 'archavon' || st.zone === 'rubysanctum', st.id).toBe(true);
    for (const cls of CLASSES) for (const [w, road] of [['old', old], ['far', far]] as const) expect(new Set(road.flatMap(st => armsAt(bossesOf(st.zone), cls))).size, `${cls}, ${w}`).toBeGreaterThan(15);
  });
  it('is one your class can use, rare till Tier 0.5 and epic past it, never a set\'s, and its armour not as good', () => {
    for (const cls of CLASSES) {
      for (const st of ROAD) for (const a of armsAt(bossesOf(st.zone), cls)) {
        const item = bossItem(a, cls, 7, st);
        expect(usable(cls, item), `${cls}: ${a.name}`).toBe(true); expect(item.rarity).toBe(st.set ? 'epic' : 'blue');
        expect(isSetPiece(item)).toBe(false); expect(armOf(item)).toBe(a); expect(upgradeItem({ ...item })!.stats).toEqual(item.stats);
        if (st.set && hasSet(cls, st.set) && a.material) { const mine = epicItem(cls, item.kind, 0, st.set), sum = (i: Item) => Object.values(i.stats).reduce((x, y) => x + y!, 0); if (mine && isSetPiece(mine)) expect(sum(item)).toBeLessThan(sum(mine)); }
      }
    }
  });
  it('fist weapons go to those who punch, and a Druid\'s staff is a two-hander while a caster\'s stays ranged', () => {
    const at = (n: string, cls: (typeof CLASSES)[number]) => { const a = BOSS_ARMS.find(x => x.name === n)!, st = ROAD.find(s => bossesOf(s.zone).some(b => a.from.includes(b)))!; return armsAt(bossesOf(st.zone), cls).includes(a) ? bossItem(a, cls, 7, st) : null; };
    for (const c of ['knight', 'rogue', 'druid'] as const) expect(at('Bloodfist', c)).toMatchObject({ kind: 'one', weapon: 'fist' });
    expect(at('Bloodfist', 'mage')).toBeNull(); expect(at('Hydrocane', 'druid')).toMatchObject({ kind: 'two', weapon: 'staff' }); expect(at('Hydrocane', 'mage')).toMatchObject({ kind: 'ranged', weapon: 'staff' });
  });
  it('comes from the boss you beat, about as often as RIFT_LOOT says', () => {
    const fell = (id: string, n: number) => {
      let own = 0; const boss = guardianIn(stepOf(id)!.zone)!, mine = armsFrom(boss, 'knight').map(a => a.name); expect(mine.length).toBeGreaterThan(0);
      let s0 = newGame(5, zoneSeed(7, 'town'), { level: 60 }); s0.player.pos = { ...stoneAt(s0)! }; s0 = step(s0, { ...idle, rift: { id } }).state;
      s0 = run(s0, 1).s;
      for (let k = 0; k < n; k++) {
        let s = structuredClone(s0); s.seed = k * 7919 + 1; const g = s.enemies.find(e => e.id === s.boss)!;
        s.enemies = [g]; g.state = 'chase'; g.t = 0; g.hp = 1; s.player.hp = s.player.maxHp = 1e6; s.player.pos = { x: g.pos.x + 1.6, z: g.pos.z };
        const got: Item[] = [];
        for (let t = 0; t < 600 && !s.rift!.home; t++) {
          s.player.hp = s.player.maxHp = 1e6;
          for (const e of s.enemies) if (e.state !== 'dead') e.hp = Math.min(e.hp, 1);
          const r = step(s, { ...idle, strike: t % 20 === 0 }); s = r.state; got.push(...r.events.flatMap(e => e.type === 'drop' && armOf(e.item) ? [e.item] : []));
        }
        own += got.length; expect(s.rift!.home).toBeTruthy();
        for (const i of got) { expect(mine).toContain(i.name); expect(got.length).toBe(1); }
      }
      return own / n;
    };
    const place = fell('cave', 40), end = fell('blackwinglair', 40), far = fell('blacktemple', 40);
    expect(Math.abs(place - RIFT_LOOT.own)).toBeLessThan(0.25); expect(Math.abs(end - RIFT_LOOT.own)).toBeLessThan(0.25); expect(Math.abs(far - RIFT_LOOT.own)).toBeLessThan(0.25);
  });
});
