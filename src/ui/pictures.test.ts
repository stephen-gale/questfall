// Nothing worn or held goes live drawn after a small or cropped picture (Steve 2026-12-29: "Seems that small or cropped images is the source of most
// issues. Why is this still happening?"): every weapon, shield and piece of the shared suits says which picture of WoW's own model it was drawn after.
import { expect, it } from 'vitest';
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync, readdirSync } from 'node:fs';
import { BLUE_SUITS, GREEN_SUITS } from '../engine/gearNames';
import { BOSS_ARMS } from '../engine/bossLoot';
import { ARMOUR_SLOTS } from '../engine/loot';
import { HELMS, SKINS } from './armourSkins';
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
  const list = rows('scripts/suits/pictures.txt').filter(r => !r[1].startsWith('boss ')), from = new Map(list.map(([mat, suit, slot, name, pic]) => [`${mat} ${suit} ${slot}`, { name, pic }])), missing: string[] = [];
  for (const suits of [GREEN_SUITS, BLUE_SUITS]) for (const [mat, six] of Object.entries(suits)) for (const s of new Set(six)) for (const slot of ARMOUR_SLOTS)
    if (!/^(worn \d+|near \d+|style)$/.test(from.get(`${mat} ${s.name} ${slot}`)?.pic ?? '')) missing.push(`${mat} ${s.name} ${slot}`);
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
    if (!r || r[0] !== a.material || r[1] !== `boss ${sheet}` || r[2] !== a.kind || !/^(worn \d+|style)$/.test(pic)) wrong.push(`${a.name}: no picture recorded in scripts/suits/pictures.txt`);
    if (+sheet.replace(/\D/g, '') < 100) wrong.push(`${a.name}: an older shape in other colours`);
    // (Two pieces are one drawing only where WoW's are one model, or neither has a picture.)
    const at = `${sheet} ${a.kind}`, had = on.get(at); if (had !== undefined && had !== pic) wrong.push(`${a.name}: shares ${at} with a piece of another model`); on.set(at, pic);
    for (const r of ['', '_bloodelf', '_deathless', '_draenei', '_dwarf', '_gnome', '_nightelf', '_orc', '_tauren', '_troll']) if (!files.has(`${sheet}${r}.glb`)) wrong.push(`${sheet}${r}.glb`);
    if (!(readFileSync(`public/models/wear/${sheet}.glb`, 'latin1') as string).includes(`"${at.replace(' ', '_')}"`)) wrong.push(`${a.name}: isn't on its sheet`);
    if (a.kind === 'head' && HELMS[sheet] === undefined) wrong.push(`${a.name}: what it covers isn't in HELMS`);
  }
  expect(wrong).toEqual([]);
  expect(list.filter(r => r[4] === 'style').length, 'bosses\' pieces with no picture of one worn').toBeLessThanOrEqual(155);
});
