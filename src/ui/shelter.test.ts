// The townsfolk in the rain (Steve 2026-12-28): whoever has nothing to do goes in, whoever has stays, and all are back at what they were at once it's over.
import * as THREE from 'three';
import { expect, it, vi } from 'vitest';
import { seedFor } from '../engine/sides';
import { zone, zoneSeed } from '../engine/world';
import type { One } from './folkLife';
import type { Figure } from './models';

// (what draws paints a few small canvases as it's read: a page whose every part takes anything asked of it)
const page: any = new Proxy(function () {}, { get: (_, k) => k === Symbol.toPrimitive ? () => 0 : k === Symbol.iterator ? undefined : page, apply: () => page, set: () => true });
vi.stubGlobal('document', page);
const { atOnce, isIdle, live, settle } = await import('./folkLife'), { weatherOf } = await import('./weather');

const stub = () => { const root = new THREE.Group(), body = new THREE.Group(); root.add(body); return { root, body, actions: {}, mixer: { update() {} }, materials: [], key: 'x', tall: 1.8 } as unknown as Figure; };
const town = (k: 'forest' | 'town' = 'forest') => { const t = zone(zoneSeed(seedFor(7, 'alliance'), k)).town!, list: One[] = t.folk.map((f, k) => settle(stub(), f, k)); return { t, list }; };
const pass = (w: ReturnType<typeof town>, s: number, rain: boolean) => { for (let k = 0; k < s * 20; k++) for (const o of w.list) live(o, 0.05, w.t, w.list, { at: { x: 1e4, z: 1e4 }, mounted: false, level: 1, rain }, k * 0.05, () => {}); };

it('it rains in Stormwind', () => expect(weatherOf(zoneSeed(seedFor(7, 'alliance'), 'town'))).toBe('rain'));
it("and its idle go in out of it too", () => {
  const w = town('town'), idle = w.list.filter(isIdle); expect(idle.length).toBeGreaterThan(4);
  pass(w, 60, true); expect(idle.filter(o => !o.inside).length).toBe(0);
});
it('those with nothing to do go in out of the rain, and back after', () => {
  const w = town(), idle = w.list.filter(isIdle), busy = w.list.filter(o => !isIdle(o)), were = w.list.map(o => ({ ...o.at, job: o.job, walks: o.walks }));
  expect(idle.length).toBeGreaterThan(4); expect(busy.length).toBeGreaterThan(4);
  pass(w, 60, true); expect(idle.every(o => o.inside)).toBe(true); expect(busy.some(o => o.inside)).toBe(false);
  // (Raining again as they come out: in they go again.)
  pass(w, 8, false); pass(w, 60, true); expect(idle.every(o => o.inside)).toBe(true);
  pass(w, 90, false);
  w.list.forEach((o, k) => { if (were[k].walks) return; expect(o.inside).toBe(false); expect(o.walks).toBe(false); expect(o.job).toBe(were[k].job); expect(Math.hypot(o.at.x - were[k].x, o.at.z - were[k].z)).toBeLessThan(0.01); });
});
it("they're in already if it was raining when you came", () => {
  const w = town(), idle = w.list.filter(isIdle); for (const o of w.list) atOnce(o, w.t, true);
  expect(idle.every(o => o.inside)).toBe(true); expect(w.list.filter(o => o.inside).length).toBe(idle.length);
  for (const o of w.list) atOnce(o, w.t, false); expect(idle.filter(o => !o.walks).length).toBeGreaterThan(2);
});
