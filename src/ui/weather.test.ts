// Each place has the weather WoW has there (Steve 2026-12-28, of sand blowing in Stonetalon): none goes without a row, so none borrows another's by its look.
import { expect, it, vi } from 'vitest';
import { MAPS, OPEN_AIR, isRift, type ZoneId } from '../engine/maps';
import { UNLIKE_THE_REST } from '../engine/outdoors';
import { CITIES } from '../engine/sides';

const page: any = new Proxy(function () {}, { get: (_, k) => k === Symbol.toPrimitive ? () => 0 : k === Symbol.iterator ? undefined : page, apply: () => page, set: () => true });
vi.stubGlobal('document', page);
const { WEATHER } = await import('./weather');
const having = (kind: string | null) => Object.keys(WEATHER).filter(k => WEATHER[k as ZoneId] === kind).sort();

it('every zone, city and open-air dungeon has its row', () => {
  const owed = [...(Object.keys(MAPS) as ZoneId[]).filter(k => !isRift(k) || OPEN_AIR.has(k)), ...Object.values(CITIES).flat().filter(c => c !== 'orgrimar')].filter(k => !(k in WEATHER));
  expect(owed).toEqual([]);
});
it('no dungeon with no open sky has any', () => {
  expect((Object.keys(MAPS) as ZoneId[]).filter(k => isRift(k) && !OPEN_AIR.has(k) && !UNLIKE_THE_REST[k] && WEATHER[k])).toEqual([]);
});
it('sand and snow only where WoW has them', () => {
  expect(having('sand')).toEqual(['ahnruins', 'ahntemple', 'badlands', 'desert', 'silithus']);
  expect(having('snow')).toEqual(['alterac', 'dragonblight', 'dunmorogh', 'snow', 'stormpeaks']);
});
