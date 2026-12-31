// @ts-expect-error (vitest runs in Node; the project has no Node types)
import { existsSync } from 'node:fs';
import { expect, it } from 'vitest';
import { FORM_COATS, druidForm, rivalForm, type FormKey } from './druidForms';
import { HAIR_COLOURS, SKIN_COLOURS } from './lookColours';
import { madeFrom } from './models';

const drawn = (k: ReturnType<typeof druidForm>) => { const m = madeFrom(k); expect(existsSync(`public/models/${m.file}.glb`), k).toBe(true); if (m.coat?.tex) expect(existsSync(`public/models/${m.coat.tex}.webp`), k).toBe(true); return k; };
it('a Druid has a bear and a cat of their own people, in every one of the five coats, whatever they look like', () => {
  for (const cat of [false, true]) for (const [people, colours, of] of [['nightelf', HAIR_COLOURS, 'dye'], ['tauren', SKIN_COLOURS, 'skin']] as const) {
    const body = `${people === 'tauren' ? 'ta' : 'ne'}${cat ? 'cat' : 'bear'}` as FormKey, seen = new Set<string>();
    for (const sex of ['m', 'f']) for (let i = 0; i < colours[`${people}_${sex}`].length; i++) { const k = drawn(druidForm(`rogue_${people}${sex === 'm' ? '_m' : ''}`, { [of]: i }, cat)); expect(k.startsWith(body)).toBe(true); seen.add(k); }
    expect(drawn(druidForm(`rogue_${people}`, undefined, cat)).startsWith(body)).toBe(true); seen.add(druidForm(`rogue_${people}`, undefined, cat));
    expect(seen.size).toBe(FORM_COATS[body].length);
  }
  for (let i = 0; i < 5; i++) { drawn(rivalForm('tauren', i)); drawn(rivalForm('nightelf', i)); }
});
