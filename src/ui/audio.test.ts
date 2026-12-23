// Every ground is heard: a bed of ambience and a piece of music, its own or borrowed, whose files exist (a missing one is
// silence, and nothing else notices: five of the grounds from WoW's maps had no ambience, 2026-12-23).
// @ts-expect-error (the game has no Node types; only this test reads files)
import { existsSync } from 'node:fs';
import { expect, it } from 'vitest';
import { MAPS } from '../engine/maps';
import audio from './audio.ts?raw';

const table = (name: string) => Object.fromEntries([...new RegExp(`const ${name}\\b[^=]*= \\{([^}]*)\\}`).exec(audio)![1].matchAll(/(\w+): '?(\w+)'?/g)].map(m => [m[1], m[2]]));
const has = (f: string) => existsSync(new URL(`../../public/sounds/${f}.ogg`, import.meta.url));
const amb = table('AMB_OF'), borrow = table('BORROW'), tracks = table('TRACKS');

it.each(['town', ...new Set(Object.values(MAPS).map(m => m!.look as string))])('%s has its ambience and music', look => {
  expect(has(`amb_${amb[look] ?? look}`)).toBe(true);
  const key = borrow[look] ?? look;
  for (let k = 1; k <= Number(tracks[key] ?? 1); k++) expect(has(`music_${key}${k > 1 ? `_${k}` : ''}`)).toBe(true);
});
