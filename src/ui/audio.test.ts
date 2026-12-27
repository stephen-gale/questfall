// Everything is heard (Steve 2026-12-24: "ensure everything has coverage"): every place has a bed of ambience and music
// that exist, every mob a voice, every ability and event a cue that's in the sprite. A missing one is silence, and
// nothing else notices.
// @ts-expect-error (the game has no Node types; only this test reads files)
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { MAPS, OPEN_AIR, type ZoneId } from '../engine/maps';
import { RIVAL_TYPES } from '../engine/rivals';
import { SKILLS } from '../engine/skills';
import { ENEMIES, CLASS_CORE, CLASS_ABILITIES } from '../engine/tuning';
import type { ZoneKind } from '../engine/world';
import { castOf, landOf, missileOf, type Missile } from './audio';
import audio from './audio.ts?raw';
import { MOVE_SOUNDS, SKILL_SOUNDS } from './skillSounds';
import { scapeOf, TRACKS } from './soundscape';
import { VOICE } from './voices';
import view from './view.ts?raw';

const url = (f: string) => new URL(`../../public/sounds/${f}`, import.meta.url), has = (f: string) => existsSync(url(`${f}.ogg`));
const cues: Record<string, unknown> = JSON.parse(readFileSync(url('sfx.json'), 'utf8'));
const places: ZoneKind[] = ['town', ...Object.keys(MAPS) as ZoneId[]];

it('every zone, dungeon and raid has its ambience, music and far-off sounds', () => {
  for (const k of places) {
    const s = scapeOf(k);
    expect(has(`amb_${s.bed}`), `${k}: amb_${s.bed}`).toBe(true);
    for (let n = 1; n <= TRACKS[s.music]; n++) expect(has(`music_${s.music}${n > 1 ? `_${n}` : ''}`), `${k}: ${s.music} ${n}`).toBe(true);
    for (const f of s.far ?? []) expect(cues, `${k}: ${f.cue}`).toHaveProperty(f.cue);
  }
});
it('no bed or piece of music goes unheard', () => {
  const heard = new Set(places.flatMap(k => [`amb_${scapeOf(k).bed}`, ...Array.from({ length: TRACKS[scapeOf(k).music] }, (_, n) => `music_${scapeOf(k).music}${n ? `_${n + 1}` : ''}`)])).add('amb_fire').add('amb_rain').add('amb_gale'); // (the weather's: weather.ts)
  expect((readdirSync(url('')) as string[]).filter(f => /^(amb|music)_/.test(f) && !heard.has(f.replace('.ogg', '')))).toEqual([]);
});
it('nowhere under a roof has weather', () => {
  for (const k of places) if (k !== 'town' && MAPS[k].dungeon && !OPEN_AIR.has(k)) {
    expect(['haunted', 'snow', 'canyons', 'desert', 'forest', 'fields', 'highlands', 'jungle'], k).not.toContain(scapeOf(k).bed);
    if (k !== 'hallsoflightning') expect((scapeOf(k).far ?? []).map(f => f.cue), k).not.toContain('a_thunder'); // (its storm's indoors)
  }
});
it('every mob has a voice, for its call, its blow and its death', () => {
  const mute = Object.keys(ENEMIES).filter(t => !VOICE[t] && !(RIVAL_TYPES as string[]).includes(t));
  expect(mute).toEqual([]);
  for (const fam of new Set(Object.values(VOICE).map(v => v[0]))) for (const k of 'axd') expect(cues).toHaveProperty(`v_${fam}_${k}`);
});
it('every ability has its sound', () => {
  const ok = (key: string | undefined, of: string) => { if (key) expect(cues, `${of}: ${key}`).toHaveProperty(key); };
  for (const id of Object.keys(SKILLS) as (keyof typeof SKILLS)[]) {
    const s = SKILL_SOUNDS[id];
    expect(s && (s.shot || s.cast || s.land || s.pet), id).toBeTruthy();
    ok(s.cast, id); ok(s.land, id); ok(s.tick, id); if (s.shot) { ok(castOf(s.shot), id); ok(landOf(s.shot), id); }
  }
  for (const [id, key] of Object.entries(MOVE_SOUNDS)) ok(key, id);
  for (const cls of ['archer', 'mage', 'priest', 'warlock', 'shaman']) for (const a of ['', 'arcane', 'concussive', 'multishot', 'sting', 'rapidfire', 'killshot']) {
    const m: Missile = missileOf(cls === 'archer' ? 'arrow' : 'spell', a, cls); ok(castOf(m), `${cls} ${a}`); ok(landOf(m), `${cls} ${a}`);
  }
  expect(Object.keys(CLASS_CORE)).toEqual(Object.keys(CLASS_ABILITIES));
});
it('every recording asked for by name is in the sprite', () => {
  for (const src of [audio, view]) for (const [, key] of src.matchAll(/(?:play|cue|has)\('([a-z]+_\w+)'/g)) if (/^[psuav]_/.test(key)) expect(cues, key).toHaveProperty(key);
});
