// Every rare elite's own model has all the clips of the mob it's of (a missing one leaves it gliding along).
// @ts-expect-error (the game has no Node types; only this test reads files)
import { readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { RARE_FORMS, RARE_IDS } from '../engine/rares';

const clips = (key: string) => {
  const b = readFileSync(new URL(`../../public/models/${key}.glb`, import.meta.url));
  return (JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString()).animations as { name: string }[]).map(a => a.name);
};
it.each(RARE_IDS)('%s has its kind’s clips', id => {
  const have = clips(id);
  expect(clips(RARE_FORMS[id].of[0]).filter(c => !have.includes(c))).toEqual([]);
});
