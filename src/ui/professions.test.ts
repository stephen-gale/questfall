// The Professions screen's side (professions.ts, materials.ts): every picture and model there, the store kept only while they're on.
// @ts-expect-error (the game has no Node types; only this test reads files)
import { existsSync, readFileSync } from 'node:fs';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { LINES, MATS, PROFESSION_IDS, TIERS, ranksOf } from '../engine/professions';
import { PROFESSIONS } from '../engine/tuning';
import { localBundle, parseBundle } from './cloud';
import { MATERIALS_KEY, loadStore, parseStore, saveStore, takeIn } from './materials';
import { lineLook, lineText } from './professions';

const kept = new Map<string, string>();
vi.stubGlobal('localStorage', { getItem: (k: string) => kept.get(k) ?? null, setItem: (k: string, v: string) => { kept.set(k, v); }, removeItem: (k: string) => { kept.delete(k); } });
afterEach(() => { PROFESSIONS.on = false; kept.clear(); });

describe('pictures and models', () => {
  it('every material, profession and thing made has its picture; every vein, herb and pool its model', () => {
    const missing = [...MATS, ...PROFESSION_IDS, ...LINES.filter(l => l.id !== 'bag').map(lineLook)].filter(id => !existsSync(`public/crafts/${id}.webp`));
    expect(missing).toEqual([]);
    for (const t of TIERS) for (const k of ['ore', 'herb']) expect(existsSync(`public/models/props/gn_${k}_${t}.glb`), `${k} ${t}`).toBe(true);
    expect(existsSync('public/models/props/gn_fish.glb')).toBe(true);
  });
  it('every line says what it does at every tier', () => {
    for (const l of LINES) for (const t of ranksOf(l)) expect(lineText(l, t), l.id).toMatch(/\d/);
  });
  it('docs/mechanics.md lists every line with its names', () => {
    const doc = readFileSync('docs/mechanics.md', 'utf8');
    for (const l of LINES) expect(doc, l.id).toContain(TIERS.map(t => l.names[t] ?? '–').join(' | '));
  });
});

describe('the store', () => {
  it('keeps nothing while professions are off', () => {
    takeIn(loadStore(), { ore1: 5 }); expect(kept.has(MATERIALS_KEY)).toBe(false);
  });
  it('is shared, saved, and carried in the GitHub save', () => {
    PROFESSIONS.on = true;
    const s = loadStore(); takeIn(s, { ore1: 5, cloth2: 3 }); takeIn(s, { ore1: 2 });
    expect(loadStore()).toEqual({ mats: { ore1: 7, cloth2: 3 }, gathered: { mining: 7 } });
    expect(parseStore(parseBundle(JSON.stringify(localBundle()))!.materials!).mats).toEqual({ ore1: 7, cloth2: 3 });
    s.mats = {}; saveStore(s); expect(loadStore().mats).toEqual({});
  });
  it('drops what isn\'t real', () => {
    expect(parseStore('{"mats":{"ore1":2,"ore9":4,"gem2":-1},"gathered":{"mining":3,"cooking":9}}')).toEqual({ mats: { ore1: 2 }, gathered: { mining: 3 } });
    expect(parseStore('nonsense')).toEqual({ mats: {}, gathered: {} });
  });
});
