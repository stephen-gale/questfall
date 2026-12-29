import { expect, test } from 'vitest';
import taken from '../../scripts/vistas.json';
import { MAPS } from '../engine/maps';
import { CITIES } from '../engine/sides';

const PICTURES = new Set(Object.keys(import.meta.glob('../../public/vistas/*.webp')).map(f => f.split('/').pop()!.replace('.webp', '')));
const places = [...new Set([...Object.keys(MAPS).filter(k => k !== 'town'), ...Object.values(CITIES).flat()])];

test('every zone, dungeon, raid and city has its loading screen\'s picture, and how it was taken', () => {
  expect(places.filter(k => !PICTURES.has(k))).toEqual([]);
  expect(places.filter(k => !(k in taken))).toEqual([]);
});

test('each picture\'s sight, by name, is one its place has', () => {
  const sights = (k: string) => (MAPS as Record<string, { marks: (string | number)[][] }>)[k]?.marks.filter(m => m[1]).map(m => m[0]);
  const views = /^(town \w+|(bridge|dock) \d+ [ab]|lair|boss \w+|(square|hearth|landing|start) [nesw])$/;
  expect(Object.entries(taken).filter(([k, [name]]) => !views.test(name as string) && !sights(k)?.includes(name as string)).map(([k, [name]]) => `${k}: ${name}`)).toEqual([]);
});
