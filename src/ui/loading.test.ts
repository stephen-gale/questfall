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
