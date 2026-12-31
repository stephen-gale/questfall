// Every kind of mob drawn in a place is looked at beside WoW's own picture of that very mob, part by part (Steve, 2026-12-28: "a lot are missing a lot of
// detail... This should have been caught using our improved build rules"). They had been given the nearest body we had, recoloured, and passed on a sheet of
// small pictures for being the right colour. scripts/wow-maps/looks.txt holds, for each, what WoW's shows and the model that was found to show it.
import { expect, it } from 'vitest';
import SHEET from '../../docs/reviews.csv?raw';
import LOOKS from '../../scripts/wow-maps/looks.txt?raw';
import VIEW from './view.ts?raw';
import type { EnemyType } from '../engine/tuning';
import { drawnHere } from './drawnAs';
import { COAT_NAMES, LOCAL_NAMES } from './localNames';

/** The day the list was begun: a place live by then may still owe a look (`~`), one added since may not. */
const BEGUN = '2026-12-28', PARTS = 4;
const live = Object.fromEntries(SHEET.trim().split(/\r?\n/).slice(1).map(l => l.split(',')).map(c => [c[0], c[2]]));
/** Which models a kind is drawn with in a place, as view.ts has it (`ZONE_COATS`), or drawnAs.ts, which comes first. */
const COATS = Object.fromEntries([...VIEW.slice(VIEW.indexOf('const ZONE_COATS')).matchAll(/^\s+(\w+): \{ coats: \[([^\]]*)\], in: \{(.*?)\} \}/gm)].map(m => [m[1], { coats: m[2].match(/\w+/g)!, at: m[3] }]));
function drawn(type: string, place: string): string[] {
  const here = drawnHere(place, type as EnemyType);
  if (here) return [...new Set(here)];
  const c = COATS[type];
  if (!c) return [type];
  const at = c.at.match(new RegExp(`\\b${place}: (\\[[^\\]]*\\]|\\d+)`))?.[1] ?? '0';
  return [...new Set(at.match(/\d+/g)!.map(i => c.coats[Number(i)]))];
}
const places = Object.fromEntries(LOOKS.split('\n@').slice(1).map(p => {
  const [place, ...lines] = p.trim().split('\n'), owed = lines.filter(l => l[0] === '~').flatMap(l => l.slice(2).split(' '));
  return [place, { owed, seen: lines.filter(l => l[0] !== '~').map(l => { const [, type, models, name, parts] = l.match(/^(\w+) ([\w,]+) = (.+?) \d+: (.+)$/) ?? [, l, '', '', '']; return { type, models: models!.split(','), name, parts: parts!.split(', ') }; }) }];
}));
const named = Object.entries(LOCAL_NAMES).map(([place, kinds]) => [place, kinds as Record<string, string>] as const);

it('no mob is given a place without being set beside its own picture, part by part', () => {
  const unseen: string[] = [];
  for (const [place, kinds] of named) for (const type of Object.keys(kinds)) {
    const p = places[place];
    if (!p?.seen.some(s => s.type === type) && !p?.owed.includes(type)) unseen.push(`${place} ${type} (${kinds[type]})`);
    if (p?.owed.includes(type) && !(live[place] <= BEGUN)) unseen.push(`${place} ${type}: a new place may owe none`);
  }
  expect(unseen, 'open its large picture, write its parts in scripts/wow-maps/looks.txt, and see that ours has each').toEqual([]);
});

it('what was looked at is what is drawn', () => {
  const wrong: string[] = [];
  for (const [place, { seen }] of Object.entries(places)) for (const s of seen) {
    // (a camp of several of WoW's kinds has a line each: between them, every model drawn there)
    const now = drawn(s.type, place), all = seen.filter(o => o.type === s.type).flatMap(o => o.models), name = COAT_NAMES[s.models[0] as keyof typeof COAT_NAMES] ?? (LOCAL_NAMES as Record<string, Record<string, string>>)[place]?.[s.type];
    if ([...now].sort().join() !== [...all].sort().join()) wrong.push(`${place} ${s.type}: ${now} is drawn, ${all} was looked at`);
    if (name !== s.name) wrong.push(`${place} ${s.type}: called ${name}, looked at as ${s.name}`);
    if (s.parts.length < PARTS) wrong.push(`${place} ${s.type}: only ${s.parts.length} parts named`);
  }
  expect(wrong).toEqual([]);
});

it('nothing is owed that is gone, or that has been looked at', () => {
  const stale = Object.entries(places).flatMap(([place, p]) => p.owed.filter(t => !(LOCAL_NAMES as Record<string, Record<string, string>>)[place]?.[t] || p.seen.some(s => s.type === t)).map(t => `${place} ${t}`));
  expect(stale, 'take it off the `~` line').toEqual([]);
});
