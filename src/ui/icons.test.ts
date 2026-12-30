// Every ability, talent, pet and piece of grey loot has its painted picture (scripts/icons/).
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readdirSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { CLASS_TALENTS } from '../engine/talents';
import { CLASSES, CLASS_GEAR, type ClassId } from '../engine/loot';
import { JUNK_NAMES } from '../engine/junkList';
import { ABILITIES, CLASS_ABILITIES, PET_FAMILIES, type AbilityId, type PetFamily, type Weapon } from '../engine/tuning';
import { ABILITY_ICON, WITH_WEAPON, petIcon } from './layout';
import { talentIcon } from './talentIcons';
import { REP_IDS } from '../engine/reputation';
import { ICON_AUTHORS } from './gameIcons';
import { CREST_AUTHORS } from './reputation';

const files = (dir: string) => new Set(readdirSync(`public/${dir}`) as string[]);
const shown = (html: string) => /\/([^/]+\.webp)/.exec(html)![1];

describe('painted icons', () => {
  it('whoever drew the symbols we use is credited, and nobody else (Steve 2026-12-27)', () => {
    const by = (file: string, re: RegExp) => [...new Set([...(readFileSync(`scripts/${file}`, 'utf8') as string).matchAll(re)].map(m => m[1]))].sort();
    const used = /'\w+': '([\w-]+)\/[\w-]+'/g;
    expect([...new Set([...by('icons.py', used), ...by('zone_glyphs.py', used)])].sort()).toEqual(ICON_AUTHORS);
    expect(by('crests.py', /(?:L|pair)\('([\w-]+)\/[\w-]+'/g)).toEqual(CREST_AUTHORS);
  });
  it('abilities, whatever the weapon', () => {
    const have = files('abilities');
    for (const id of Object.keys(ABILITIES) as AbilityId[]) for (const w of [undefined, 'sword', 'axe', 'mace', 'spear', 'dagger', 'fist'] as (Weapon | undefined)[]) expect(have, id).toContain(ABILITY_ICON(id, w).split('/').pop());
  });
  it('the weapon shown is the one held, for every kind its class fights with', () => {
    for (const cls of ['knight', 'rogue', 'paladin', 'dreadknight'] as const) for (const id of CLASS_ABILITIES[cls]) if (WITH_WEAPON[id]) for (const w of CLASS_GEAR[cls].weapons) expect(ABILITY_ICON(id, w as Weapon)).toContain(`${id}_${w}.webp`);
  });
  it('talents', () => {
    const have = new Set([...files('abilities'), ...files('talents')]);
    for (const [cls, talents] of Object.entries(CLASS_TALENTS)) for (const t of talents) expect(have, `${cls} ${t.id}`).toContain(shown(talentIcon(cls as ClassId, t.id)));
  });
  it("the zone map's pictures", () => {
    const named = /MAP_ICONS = \[([^\]]+)\]/.exec(readFileSync('src/ui/mapPins.ts', 'utf8') as string)![1].match(/\w+/g)!;
    for (const k of named) expect(files('map')).toContain(`${k}.webp`);
  });
  it('the Hearthstone', () => expect(files('items')).toContain('hearthstone.webp'));
  it('classes', () => { for (const c of CLASSES) expect(files('classes')).toContain(`${c}.webp`); });
  it('pets and grey loot', () => {
    for (const f of Object.keys(PET_FAMILIES) as PetFamily[]) expect(files('pets')).toContain(shown(petIcon(f)));
    expect([...files('junk')].sort()).toEqual([...new Set(JUNK_NAMES.map(n => `${n.split('|')[1]}.webp`))].sort());
  });
  it('factions', () => { for (const id of REP_IDS) expect(files('crests')).toContain(`${id}.webp`); });
  // (Steve 2026-12-26, "Debuff pictures are too large": a rule cut off after its comma took the next rule's place, and the pictures' size with it)
  it('no style rule cut short, and a size for a debuff under a frame', () => {
    const css = (readFileSync('src/ui/style.css', 'utf8') as string).replace(/\/\*[^]*?\*\//g, '~');
    expect(css.match(/,\s*(~|\n\s*\n|\})[^]{0,60}/g)).toBeNull();
    expect(css).toMatch(/\.debuffs img \{ width: 20px; height: 20px;/);
  });
});
