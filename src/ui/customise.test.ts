// @ts-expect-error (vitest runs in Node; the project has no Node types)
import { existsSync } from 'node:fs';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import DOC from '../../docs/customisation.md?raw';
import { FEATURED, TONGUES } from './faces';
import { SKULLS } from './skulls';
import { FACIAL } from './facialStyles';
import { choicesOf, fitting, randomLook, whoOf } from './groom';
import { made } from './hairdo';
import { HAIRSTYLES, HORNS } from './hairStyles';
import { loadProfile } from './profile';
import { RACES } from './races';
import { changeLook, changeSex, characters, newCharacter } from './roster';

const kept = new Map<string, string>();
beforeEach(() => {
  kept.clear();
  vi.stubGlobal('localStorage', { getItem: (k: string) => kept.get(k) ?? null, setItem: (k: string, v: string) => void kept.set(k, v), removeItem: (k: string) => void kept.delete(k) });
});
const PEOPLE = RACES.flatMap(r => [whoOf(r, false), whoOf(r, true)]);

describe('how a character looks', () => {
  it("is chosen from WoW's own, each listed in docs/customisation.md", () => {
    const doc = DOC.split('\n');
    for (const who of PEOPLE) {
      const c = choicesOf(who), row = doc.find(l => l.includes(`(\`${who}\`)`))?.split('|').map(s => s.trim());
      expect(row, who).toBeDefined();
      expect([row![2], row![3], row![4]], who).toEqual([c.hairs, c.faces, c.horns].map(l => l.join(', ')));
      expect([+row![5], +row![6]], who).toEqual([c.skins.length, c.dyes.length]); expect(c.skins.length, who).toBeGreaterThan(4);
    }
  });
  it('makes every hairstyle and set of horns whole', () => {
    for (const all of [HAIRSTYLES, HORNS]) for (const who in all) for (const [name, style] of Object.entries(all[who])) if (style) {
      const m = made(SKULLS[who], style, 2); expect(m.pos.every(Number.isFinite), `${who} ${name}`).toBe(true); expect(m.index.length, `${who} ${name}`).toBeGreaterThan(0); expect(Math.max(...m.index)).toBeLessThan(m.pos.length / 3);
      expect(m.index.length / 3, `${who} ${name}: triangles`).toBeLessThan(12000);
    }
    expect(Object.keys(FACIAL).every(w => PEOPLE.includes(w))).toBe(true);
  });
  it("has a face made for every one of the Undead's Features, whoever wears it", () => {
    const worn = Object.entries(FACIAL).flatMap(([who, all]) => Object.values(all).flatMap(f => f.feature ? [`${who}-${f.feature}`] : [])); expect(worn.length).toBe(23);
    for (const [k, f] of Object.entries(FEATURED)) { expect(existsSync(`public/models/${k}.glb`), k).toBe(true); expect(worn.some(w => w.endsWith(`-${f}`)), k).toBe(true); }
    for (const f of worn) for (const e of ['bin', 'webp']) expect(existsSync(`public/models/faces/${f}.${e}`), f).toBe(true);
    for (const k in TONGUES) expect(FEATURED[k], k).toMatch(/drooler$/);
  });
  it('at random is always one they can have', () => {
    let n = 1; const r = () => (n = (n * 16807) % 2147483647) / 2147483647;
    for (const who of PEOPLE) for (let i = 0; i < 20; i++) { const l = randomLook(who, r); expect(fitting(l, who)).toEqual(l); }
  });
  it('is kept with the character, in play or put away, and a change of sex drops only what the other has not got', () => {
    const his = { skin: 2, hair: 'Samson', dye: 3, face: 'Goatee' };
    newCharacter('knight', 'Ann', 'human', 'he', his); expect(loadProfile().look).toEqual(his);
    newCharacter('mage', 'Bob', 'human', 'he');
    const ann = characters().find(r => !r.active)!; expect(ann.look).toEqual(his);
    changeSex(ann.id, 'she'); expect(fitting(characters()[1].look, 'human_f')).toEqual({ skin: 2, dye: 3 });
    changeLook(ann.id, { skin: 1, hair: 'Bun' }); expect(characters()[1].look).toEqual({ skin: 1, hair: 'Bun' });
  });
});
