// A Hunter's pet looks like the beast she slew and tamed, and any beast WoW lets her tame can be (docs/pets.md): every mob of ours is held here to
// WoW's own list (scripts/pets/tameable.txt), so one in a new body or a new coat can't be left out unsaid, nor one WoW doesn't let her have be let in.
import { expect, it } from 'vitest';
import TAMEABLE from '../../scripts/pets/tameable.txt?raw';
import DOC from '../../docs/pets.md?raw';
import VIEW from './view.ts?raw';
import { PET_LOOKS, UNTAMED, beastsFromKills, lookSlain, lookUnlocked, looksOf, petLook } from '../engine/petLooks';
import { ZONE_RARES } from '../engine/rares';
import { ENEMIES, PET_FAMILIES, PET_IDS } from '../engine/tuning';
import { ZONE_VILLAINS } from '../engine/villains';
import { LOCAL_NAMES } from './localNames';
import { drawnHere } from './drawnAs';
import type { EnemyType } from '../engine/tuning';

const FAMILY = new Map<string, string>(), EXOTIC: string[] = [];
for (const l of TAMEABLE.trim().split('\n').slice(1)) { const [f, names] = l.split(/: (.*)/), id = f.replace('*', ''); if (f.endsWith('*')) EXOTIC.push(id); for (const n of names.split('; ')) FAMILY.set(n, id); }
/** WoW lets a Hunter tame these, and ours can't be yet: why. */
const LEFT_OUT: Record<string, string> = {
  '"Count" Ungula': 'a nether ray in WoW, drawn as a ravager',
  'Alystros the Verdant Keeper': 'a bird in WoW, drawn as a dragon',
  'Vekniss Guardian': 'a silithid in WoW, drawn as a qiraji guard',
};
const PICTURES = Object.keys(import.meta.glob('../../public/pets/looks/*.webp')).map(p => p.split('/').pop());
/** Which models a kind is drawn with in a place, as view.ts has it (another body there: drawnAs.ts; else `ZONE_COATS`, as looks.test.ts reads it). */
const COATS = Object.fromEntries([...VIEW.slice(VIEW.indexOf('const ZONE_COATS')).matchAll(/^\s+(\w+): \{ coats: \[([^\]]*)\], in: \{(.*?)\} \}/gm)].map(m => [m[1], { coats: m[2].match(/\w+/g)!, at: m[3] }]));
function drawn(type: string, place: string): string[] {
  const here = drawnHere(place, type as EnemyType); if (here) return [...new Set(here)];
  const c = COATS[type]; if (!c) return [type];
  const at = c.at.match(new RegExp(`\\b${place}: (\\[[^\\]]*\\]|\\d+)`))?.[1] ?? '0';
  return [...new Set((at.match(/\d+/g) as string[]).map(i => c.coats[Number(i)]))];
}
const standing = Object.entries(LOCAL_NAMES).flatMap(([place, kinds]) => Object.entries(kinds!).flatMap(([type, name]) => drawn(type, place).map(model => ({ place, type, name: name!, model }))));

import { writeFileSync } from 'node:fs';
it('dump', () => { writeFileSync('/tmp/w/stand.json', JSON.stringify(standing.map(x => ({ ...x, fam: FAMILY.get(x.name), out: !!LEFT_OUT[x.name], slain: lookSlain(x.model, x.name) })))); writeFileSync('/tmp/w/looksnow.json', JSON.stringify(PET_LOOKS)); });
it('has all of WoW\'s families, the exotic ones from level 60', () => {
  expect([...PET_IDS].sort()).toEqual([...new Set(FAMILY.values())].sort());
  expect(PET_IDS.filter(f => PET_FAMILIES[f].exotic).sort()).toEqual(EXOTIC.sort());
  for (const f of PET_IDS) { expect(looksOf(f).length, f).toBeGreaterThan(0); expect(PET_FAMILIES[f].exotic ? PET_FAMILIES[f].level : 60).toBe(60); expect(f === 'spiritbeast' || looksOf(f).some(l => l.model === PET_FAMILIES[f].model) || f === 'dragonhawk', `${f}: its plainest look`).toBe(true); }
});
it('every beast WoW lets a Hunter tame can be tamed, wherever it stands', () => {
  const missing = standing.filter(s => FAMILY.has(s.name) && !LEFT_OUT[s.name] && !lookSlain(s.model, s.name)).map(s => `${s.name} (${s.place} ${s.type}, drawn as ${s.model}): ${FAMILY.get(s.name)}`);
  const named = [...Object.values(ZONE_RARES).flat(), ...Object.values(ZONE_VILLAINS).flat()].map(r => r.name).filter(n => FAMILY.has(n) && !LEFT_OUT[n] && !PET_LOOKS.some(l => l.name === n));
  expect([...missing, ...named], 'a row in BEASTS, src/engine/petLooks.ts').toEqual([]);
});
it('and none it does not', () => {
  const free = [...new Set(standing.filter(s => !FAMILY.has(s.name) && lookSlain(s.model, s.name)).map(s => s.name))];
  expect(free, 'its name in UNTAMED, src/engine/petLooks.ts').toEqual([]);
  const stale = [...UNTAMED].filter(n => FAMILY.has(n) || !standing.some(s => s.name === n));
  expect(stale, 'gone, or tameable after all: take it out of UNTAMED').toEqual([]);
});
it('each is one of WoW\'s own, in its own family, with its picture', () => {
  expect(new Set(PET_LOOKS.map(l => l.id)).size).toBe(PET_LOOKS.length);
  for (const l of PET_LOOKS) {
    expect(FAMILY.get(l.name), l.name).toBe(l.family);
    expect(ENEMIES[l.type], l.id).toBeDefined();
    expect(PICTURES, `python3 scripts/companion_icons.py pets ${l.id}`).toContain(`${l.id}.webp`);
  }
});
it('a coat is somewhere to be found', () => {
  for (const l of PET_LOOKS) if (l.model && l.id !== 'corehound') expect(standing.some(s => lookSlain(s.model, s.name) === l.id), l.id).toBe(true); // (Molten Core's stand by crowds.txt)
});
it('what was slain before each was counted still counts', () => {
  expect(beastsFromKills({ wolf: 3, silvermane: 2, plagueboar: 1, spiderlurker: 4, kobold: 9 })).toEqual({ wolf: 5, boar: 1, lurker_lime: 4 });
  expect(lookUnlocked(petLook('wolf')!, { kills: { wolf: 3 } })).toBe(false); expect(lookUnlocked(petLook('wolf')!, { beasts: { wolf: 1 } })).toBe(true);
  expect(lookUnlocked(petLook('r-loquenahak')!, { rares: { "Loque'nahak": 1 } })).toBe(true); expect(lookUnlocked(petLook('kingdred')!, { kills: { kingdred: 1 } })).toBe(true);
});
it('the guide has every family', () => { for (const f of PET_IDS) expect(DOC).toContain(`\n| ${PET_FAMILIES[f].name}${PET_FAMILIES[f].exotic ? " *" : ""} |`); });
