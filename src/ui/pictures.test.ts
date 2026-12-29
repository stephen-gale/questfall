// Nothing worn or held goes live drawn after a small or cropped picture (Steve 2026-12-29: "Seems that small or cropped images is the source of most
// issues. Why is this still happening?"): every weapon, shield and piece of the shared suits says which picture of WoW's own model it was drawn after.
import { expect, it } from 'vitest';
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync, readdirSync } from 'node:fs';
import { BLUE_SUITS, GREEN_SUITS } from '../engine/gearNames';
import { ARMOUR_SLOTS } from '../engine/loot';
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
  const list = rows('scripts/suits/pictures.txt'), from = new Map(list.map(([mat, suit, slot, name, pic]) => [`${mat} ${suit} ${slot}`, { name, pic }])), missing: string[] = [];
  for (const suits of [GREEN_SUITS, BLUE_SUITS]) for (const [mat, six] of Object.entries(suits)) for (const s of new Set(six)) for (const slot of ARMOUR_SLOTS)
    if (!/^(worn \d+|near \d+|style)$/.test(from.get(`${mat} ${s.name} ${slot}`)?.pic ?? '')) missing.push(`${mat} ${s.name} ${slot}`);
  expect(missing, 'a piece with no picture recorded in scripts/suits/pictures.txt').toEqual([]);
  expect(list.filter(r => r[4] === 'style').length, 'pieces made to go with their suit, with no picture').toBeLessThanOrEqual(STYLED);
});
/** How many of WoW's pieces have no picture of one worn. */
const STYLED = 77;
