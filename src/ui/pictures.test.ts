// Nothing worn or held goes live drawn after a small or cropped picture (Steve 2026-12-29: "Seems that small or cropped images is the source of most
// issues. Why is this still happening?"): every weapon, shield and piece of the shared suits says which picture of WoW's own model it was drawn after.
import { expect, it } from 'vitest';
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync, readdirSync } from 'node:fs';
import { BLUE_SUITS, GREEN_SUITS, MORE_BLUE, MORE_GREEN, pieceName } from '../engine/gearNames';
import { BOSS_ARMS } from '../engine/bossLoot';
import { ARMOUR_SLOTS, type ClassId, type ItemKind, type SetTier } from '../engine/loot';
import { FOE_CLOTHES } from './foeClothes';
import { LORD_PEOPLE } from './lordPeople';
import { VILLAIN_PEOPLE } from './villainPeople';
import { ZONE_LOOKS } from './zonePeopleLooks';
import type { Person } from './costume';
import { HELMS, PIECE, SET_SHEETS, SKINS, setSheet } from './armourSkins';
const ZONE_DRESSED = Object.fromEntries(Object.entries(ZONE_LOOKS).filter((e): e is [string, Person] => !('model' in e[1])));
const rows = (f: string) => (readFileSync(f, 'utf8') as string).split('\n').filter(l => l && l[0] !== '#').map(l => l.split(' | '));
/** The few with no picture but an icon, or Blizzard's painting: looked at by eye, and never to be added to. */
const ICONS = 'bastion_purity blood_knight_shield bone_knuckles cell_keepers_claws citadel_door creepjacker fallenroot_bow pierces_pistol prophet_spine rimebane stonekeeper_spire'.split(' ');
it("draws every weapon and shield after WoW's own model", () => {
  const from = new Map(rows('scripts/arms/pictures.txt').map(([look, name, pic]) => [look, { name, pic }]));
  const models = (readdirSync('public/models/props') as string[]).filter(f => /^gw_.*\.glb$/.test(f)).map(f => f.slice(3, -4));
  expect(models.filter(m => !/^(model \d+|shot|near( \d+)?|art( \d+)?|icon( \d+)?)$/.test(from.get(m)?.pic ?? '')), 'a weapon with no picture recorded in scripts/arms/pictures.txt').toEqual([]);
  expect([...from].filter(([, v]) => v.pic.startsWith('icon')).map(([k]) => k).sort(), 'drawn after an icon alone').toEqual(ICONS);
  expect([...from.keys()].filter(k => !models.includes(k)), 'a picture for no weapon').toEqual([]);
});
it("paints every piece of the shared suits after WoW's own, worn", () => {
  const list = rows('scripts/suits/pictures.txt').filter(r => !/^(boss|set|people) /.test(r[1])), from = new Map(list.map(([mat, suit, slot, name, pic]) => [`${mat} ${suit} ${slot}`, { name, pic }])), missing: string[] = [];
  for (const suits of [GREEN_SUITS, BLUE_SUITS, MORE_GREEN, MORE_BLUE]) for (const [mat, six] of Object.entries(suits)) for (const s of new Set(six)) for (const slot of ARMOUR_SLOTS) {
    const name = pieceName(s, slot as ItemKind), its = `${mat} ${s.name || `finds ${s.set}`} ${slot}`; if (!name) continue; // (WoW has none)
    const r = from.get(its); if (!/^(worn \d+|near \d+|style)$/.test(r?.pic ?? '') || (!s.name && r!.name !== name)) missing.push(its);
  }
  expect(missing, 'a piece with no picture recorded in scripts/suits/pictures.txt').toEqual([]);
  expect(list.filter(r => r[4] === 'style').length, 'pieces made to go with their suit, with no picture').toBeLessThanOrEqual(STYLED);
});
/** How many of WoW's pieces have no picture of one worn. */
const STYLED = 77;
it("draws every boss's own piece by itself, after WoW's own model", () => {
  const list = rows('scripts/suits/pictures.txt').filter(r => r[1].startsWith('boss ')), from = new Map(list.map(r => [r[3], r])), files = new Set(readdirSync('public/models/wear') as string[]), wrong: string[] = [], on = new Map<string, string>();
  for (const a of BOSS_ARMS) {
    const sheet = a.skin && SKINS[a.skin]?.[0]; if (!sheet) continue;
    const r = from.get(a.name), pic = r?.[4] ?? '';
    if (!r || r[0] !== a.material || r[1] !== `boss ${sheet}` || r[2] !== a.kind || !/^(worn \d+|near \d+|style)$/.test(pic)) wrong.push(`${a.name}: no picture recorded in scripts/suits/pictures.txt`);
    if (+sheet.replace(/\D/g, '') < 100) wrong.push(`${a.name}: an older shape in other colours`);
    // (Two pieces are one drawing only where WoW's are one model, or neither has a picture.)
    const at = `${sheet} ${a.kind}`, had = on.get(at); if (had !== undefined && had !== pic) wrong.push(`${a.name}: shares ${at} with a piece of another model`); on.set(at, pic);
    for (const r of ['', '_bloodelf', '_deathless', '_draenei', '_dwarf', '_gnome', '_nightelf', '_orc', '_tauren', '_troll']) if (!files.has(`${sheet}${r}.glb`)) wrong.push(`${sheet}${r}.glb`);
    if (!(readFileSync(`public/models/wear/${sheet}.glb`, 'latin1') as string).includes(`"${at.replace(' ', '_')}"`)) wrong.push(`${a.name}: isn't on its sheet`);
    if (a.kind === 'head' && HELMS[sheet] === undefined) wrong.push(`${a.name}: what it covers isn't in HELMS`);
  }
  expect(wrong).toEqual([]);
  expect(list.filter(r => r[4] === 'style').length, 'bosses\' pieces with no picture of one worn').toBeLessThanOrEqual(151);
});
it("draws the classes' own sets after WoW's own models", () => {
  const from = new Map(rows('scripts/suits/pictures.txt').filter(r => r[1].startsWith('set ')).map(r => [`${r[1].slice(4)} ${r[2]}`, r[4]])), files = new Set(readdirSync('public/models/wear') as string[]), wrong: string[] = [];
  const KIND: Record<ClassId, string> = { knight: 'plate', paladin: 'plate', dreadknight: 'plate', rogue: 'leather', druid: 'leather', archer: 'leather', mage: 'cloth', priest: 'cloth', warlock: 'cloth', shaman: 'cloth' };
  for (const [cls, tiers] of Object.entries(SET_SHEETS) as [ClassId, Partial<Record<SetTier, string>>][]) for (const [tier, letters] of Object.entries(tiers)) {
    const sheet = `${KIND[cls]}${setSheet(cls, +tier as SetTier, 'chest')}`, glb = readFileSync(`public/models/wear/${sheet}.glb`, 'latin1') as string;
    for (const r of ['', '_bloodelf', '_deathless', '_draenei', '_dwarf', '_gnome', '_nightelf', '_orc', '_tauren', '_troll']) if (!files.has(`${sheet}${r}.glb`)) wrong.push(`${sheet}${r}.glb`);
    for (const slot of ARMOUR_SLOTS) {
      if (!letters.includes(PIECE[slot]!)) continue;
      if (!/^(worn \d+|style)$/.test(from.get(`${sheet} ${slot}`) ?? '')) wrong.push(`${sheet} ${slot}: no picture recorded in scripts/suits/pictures.txt`);
      if (!glb.includes(`"${sheet}_${slot}"`)) wrong.push(`${sheet} ${slot}: isn't on its sheet`);
      if (slot === 'head' && HELMS[sheet] === undefined) wrong.push(`${sheet}: what its helm covers isn't in HELMS`);
    }
  }
  expect(wrong).toEqual([]);
});
it("draws the villains', champions', crews', bosses' and well-known people's own clothes after WoW's own models", () => {
  const from = new Map(rows('scripts/suits/pictures.txt').filter(r => r[1].startsWith('people ')).map(r => [r[1].slice(7), r[4]])), files = new Set(readdirSync('public/models/wear') as string[]), wrong = new Set<string>(), worn = new Set<string>();
  for (const [name, p] of [VILLAIN_PEOPLE, FOE_CLOTHES, LORD_PEOPLE, ZONE_DRESSED].flatMap(l => Object.entries(l as Record<string, Person>))) for (const [slot, what] of Object.entries({ ...p.worn, ...(p.cape && { cape: p.cape }) })) {
    const sheet = /^(plate|leather|cloth)[3-9]\d\d\b/.exec(what)?.[0]; if (!sheet) continue;
    worn.add(sheet);
    if (!/^(npc|worn) \d+$/.test(from.get(sheet) ?? '')) wrong.add(`${sheet} (${name}): no picture recorded in scripts/suits/pictures.txt`);
    if (!files.has(`${sheet}${p.race === 'human' ? '' : `_${p.race}`}.glb`)) wrong.add(`${sheet} isn't cut for ${name}, ${p.race}`);
    else if (slot === 'head' && HELMS[sheet] === undefined && p.covers === undefined && (readFileSync(`public/models/wear/${sheet}${p.race === 'human' ? '' : `_${p.race}`}.glb`, 'latin1') as string).includes(`"${sheet}_head"`)) wrong.add(`${sheet} (${name}): what it covers isn't in HELMS`);
  }
  expect([...wrong]).toEqual([]);
  expect([...from.keys()].filter(s => !worn.has(s)), 'a picture for clothes nobody wears').toEqual([]);
});
