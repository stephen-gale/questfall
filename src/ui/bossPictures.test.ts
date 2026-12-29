// The bosses' pictures (public/bosses/) are of the bosses as they are now. Steve 2026-12-29 saw the lords of Wailing Caverns at the Meeting Stone in beards
// that had been remade the night before: nothing had said their pictures were old. Each is stamped, as it's taken, with what he's drawn from.
// @ts-expect-error (the game has no Node types; only tests read files)
import { createHash } from 'node:crypto';
// @ts-expect-error (as above)
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { GUARDIAN_IDS, type GuardianId } from '../engine/guardians';
import { BEARDS } from './beards';
import { FACIAL } from './facialStyles';
import { BOSS_PEOPLE } from './foePeople';
import { HAIRSTYLES } from './hairStyles';
import { WEARS } from './kin';
import { BARBERED } from './mobHair';
import { madeFrom, type ModelKey } from './models';

declare const process: { env: Record<string, string | undefined> };
const STAMPS = 'src/ui/bossPictures.json', sha = (...of: (string | Uint8Array)[]) => { const h = createHash('sha1'); for (const o of of) h.update(o); return h.digest('hex').slice(0, 10) as string; };
/** A file's code, without its words or its table of who wears what (each boss's own row is stamped by itself). */
const code = (f: string) => readFileSync(`src/ui/${f}.ts`, 'utf8').replace(/export const (BEARDS|BARBERED)\b[\s\S]*?\n};/, '').replace(/\/\*[\s\S]*?\*\/|\/\/ .*/g, '').replace(/\s+/g, '');
const beard = sha(...['beards', 'facial', 'hairdo', 'mobHair'].map(code)), faces = readdirSync('public/models/faces').sort() as string[], body = new Map(Object.entries(WEARS).flatMap(([b, ids]) => ids.map(i => [i, b])));
const facesOf = (race: string) => sha(...faces.filter(f => f.startsWith(`${race}_`) || f.startsWith('hair')).map(f => readFileSync(`public/models/faces/${f}`))), byRace = new Map<string, string>();
/** All that shows in his picture. */
function drawnFrom(id: GuardianId) {
  const { file, coat } = madeFrom(id as ModelKey), of: (string | Uint8Array)[] = [JSON.stringify([file, coat, BOSS_PEOPLE[id]])];
  for (const f of [`${file}.glb`, `${coat?.tex}.webp`]) if (existsSync(`public/models/${f}`)) of.push(readFileSync(`public/models/${f}`));
  const race = body.get(id)?.split('_')[1] ?? (body.has(id) ? 'human' : undefined); if (race) { if (!byRace.has(race)) byRace.set(race, facesOf(race)); of.push(byRace.get(race)!); }
  const b = BEARDS[id], c = BARBERED[id]; if (b || c) of.push(beard, JSON.stringify([b, c, c?.hair && HAIRSTYLES[c.who][c.hair], c?.face && FACIAL[c.who][c.face]]));
  return sha(...of);
}

it('every boss is pictured as he looks now: if not, scripts/companion_icons.py bosses <id ...>', () => {
  const was = JSON.parse(readFileSync(STAMPS, 'utf8')) as Record<string, string>, taken = process.env.TAKEN?.split(' '); // (`TAKEN`: whose have just been, from the script)
  if (taken) { for (const id of taken) if ((GUARDIAN_IDS as string[]).includes(id)) was[id] = drawnFrom(id as GuardianId); writeFileSync(STAMPS, `{\n${GUARDIAN_IDS.filter(i => was[i]).sort().map(i => `  "${i}": "${was[i]}"`).join(',\n')}\n}\n`); }
  expect(GUARDIAN_IDS.filter(id => !existsSync(`public/bosses/${id}.webp`)), 'no picture').toEqual([]);
  if (!taken) expect(GUARDIAN_IDS.filter(id => was[id] !== drawnFrom(id)).join(' '), 'pictured before he was changed').toBe('');
}, 30000);
