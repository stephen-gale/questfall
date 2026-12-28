// Characters. The one being played lives in the usual browser keys (`laststand-character`, `laststand-stats`,
// `laststand-run`); the others wait in `laststand-roster` as `{ active, chars: { id: { character, stats, run, created } } }`.
// New, select and delete swap saves between them; the caller reloads the game afterwards so everything starts from the
// character now in play.
import { WAKING } from '../engine/risen';
import { markSaved } from './cloud';
import { raceOf, type RaceId, type Sex } from './races';
import type { Look } from './groom';
import { CLASSES, type ClassId } from '../engine/loot';

export const ROSTER_KEY = 'laststand-roster';
const LIVE = { character: 'laststand-character', stats: 'laststand-stats', run: 'laststand-run' } as const;

interface Stored { character: string | null; stats: string | null; run: string | null; created: string; left?: string } // left: when they were last put away (last played)
interface Roster { active: string; created: string; chars: Record<string, Stored> }

const read = (k: string) => { try { return localStorage.getItem(k); } catch { return null; } };
const write = (k: string, v: string | null) => {
  try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch { /* storage unavailable */ }
};
const newId = () => `c${Date.now().toString(36)}${Math.floor(Math.random() * 1e4).toString(36)}`;

function load(): Roster {
  try {
    const r = JSON.parse(read(ROSTER_KEY) ?? 'null') as Roster | null;
    if (r?.active && r.chars) return { ...r, created: r.created ?? new Date().toISOString() };
  } catch { /* a fresh roster below */ }
  return { active: newId(), created: new Date().toISOString(), chars: {} };
}
/** The character being played (as this browser has it now), or null before there's a roster. */
export function activeId(): string | null {
  try { return (JSON.parse(read(ROSTER_KEY) ?? 'null') as Roster | null)?.active ?? null; } catch { return null; }
}
/** The character this page is playing: who was active when it opened, then whoever it switches to. Another copy of the
 *  game (they share this browser's saves) that switches character makes this page stale. */
let mine = activeId();
/** No roster when this page opened: a first-time player. */
export const newcomer = mine === null;
export const isStale = () => { const now = activeId(); return !!(mine && now && now !== mine); };
const save = (r: Roster) => { mine = r.active; write(ROSTER_KEY, JSON.stringify(r)); markSaved(true); };

/** What a character row shows (and how they're stored: their character, stats and run). */
export interface CharacterRow { id: string; active: boolean; character: string | null; stats: string | null; run: string | null; cls: ClassId; race: RaceId; sex?: Sex; look?: Look; name: string | null; level: number; itemLevel: number | null; played: number }

function summary(id: string, active: boolean, character: string | null, stats: string | null, run: string | null): CharacterRow {
  let level = 1, itemLevel: number | null = null, played = 0, cls: CharacterRow['cls'] = 'knight', name: string | null = null, race: RaceId = 'human', sex: Sex | undefined, look: Look | undefined;
  try {
    const p = JSON.parse(character ?? '{}') as { level?: number; cls?: string; race?: string; sex?: Sex; look?: Look; name?: string; worn?: Record<string, { level: number }> };
    race = raceOf(p); sex = p.sex; look = p.look; level = p.level ?? 1; if (CLASSES.includes(p.cls as ClassId)) cls = p.cls as ClassId; name = p.name?.trim() || null;
    const items = Object.values(p.worn ?? {});
    if (items.length) itemLevel = Math.round(items.reduce((a, it) => a + it.level, 0) / items.length);
  } catch { /* defaults */ }
  try { played = (JSON.parse(stats ?? '{}') as { timePlayed?: number }).timePlayed ?? 0; } catch { /* none */ }
  return { id, active, character, stats, run, cls, race, sex, look, name, level, itemLevel, played };
}

/** When a stored character was last played: put away (`left`), or, from before that was kept, made. */
const lastPlayed = (c: Stored) => c.left ?? c.created;
/** Every character by last played (Steve, 2026-12-17): the one in play first, then the most recently played. */
export function characters(): CharacterRow[] {
  const r = load();
  const others = Object.entries(r.chars).sort(([, a], [, b]) => lastPlayed(b).localeCompare(lastPlayed(a)))
    .map(([id, c]) => summary(id, false, c.character, c.stats, c.run));
  return [summary(r.active, true, read(LIVE.character), read(LIVE.stats), read(LIVE.run)), ...others];
}

// The old test character (Steve, 2026-12-17; taken out 2026-12-18): gone from every roster as the game opens.
const TEST_ID = 'test';
/** Take the test character out of the roster, if it's still there (as Delete character would). */
export function dropTestCharacter() {
  const r = load();
  if (r.active === TEST_ID || r.chars[TEST_ID]) deleteCharacter(TEST_ID);
}

/** Put the character in play away into the roster. */
const stash = (r: Roster) => {
  r.chars[r.active] = { character: read(LIVE.character), stats: read(LIVE.stats), run: read(LIVE.run), created: r.created, left: new Date().toISOString() };
};
/** Bring a stored character into play (or, with none, a new one at level 1). */
const bring = (r: Roster, id: string | null) => {
  const c = id ? r.chars[id] : undefined;
  write(LIVE.character, c?.character ?? null); write(LIVE.stats, c?.stats ?? null); write(LIVE.run, c?.run ?? null);
  if (id && c) { r.active = id; r.created = c.created; delete r.chars[id]; } else { r.active = newId(); r.created = new Date().toISOString(); }
};

/** Whether all there is on this device is the nameless level 1 the game starts with: no character made or played yet. */
export function untouched(): boolean {
  if (activeId() !== null || read(LIVE.run) !== null) return false;
  try { const p = JSON.parse(read(LIVE.character) ?? '{}') as { name?: string; level?: number; xp?: number }; return !p.name && (p.level ?? 1) <= 1 && !p.xp; } catch { return false; }
}
/** A new level-1 character as first stored: just its class, race, sex and name, till it's first loaded (profile.ts gives it its class's
 *  starting gear). */
export const newborn = (cls: ClassId, race: RaceId = 'human', sex?: Sex, name?: string, look?: Look) => JSON.stringify({ cls, name, sex, look, ...(race === 'human' ? {} : { race }), ...(cls === 'dreadknight' ? { level: WAKING.level, cap60: true, slots8: true, asleep: true } : {}) });
/** Start a new character (the current one is kept). */
export function newCharacter(cls: ClassId = 'knight', name?: string, race: RaceId = 'human', sex?: Sex, look?: Look) { const r = load(); if (!untouched()) stash(r); bring(r, null); write(LIVE.character, newborn(cls, race, sex, name, look)); save(r); }

/** Change a character waiting in the roster (the one in play is changed through its profile). */
function amend(id: string, change: (p: Record<string, unknown>) => void) {
  const r = load(), c = r.chars[id];
  if (!c) return;
  try { const p = JSON.parse(c.character ?? '{}') as Record<string, unknown>; change(p); c.character = JSON.stringify(p); save(r); } catch { /* left as it was */ }
}
/** Whether a class can be made yet: a Death Knight once any character has reached the level they wake at. */
export const canMake = (cls: ClassId) => cls !== 'dreadknight' || characters().some(c => c.level >= WAKING.level);
export const renameCharacter = (id: string, name: string) => amend(id, p => { p.name = name; });
/** A new race for a character in the roster (Human stored as none, as newCharacter does). */
export const changeRace = (id: string, race: RaceId) => amend(id, p => { if (race === 'human') delete p.race; else p.race = race; });
export const changeLook = (id: string, look: Look) => amend(id, p => { p.look = look; });
export const changeSex = (id: string, sex: Sex) => amend(id, p => { p.sex = sex; });

/** Play another character. */
export function selectCharacter(id: string) {
  const r = load();
  if (id === r.active || !r.chars[id]) return;
  stash(r); bring(r, id); save(r);
}

/** Delete a character. Deleting the one in play brings in the oldest other, or a new level-1 if it was the only one. */
export function deleteCharacter(id: string) {
  const r = load();
  if (id !== r.active) { delete r.chars[id]; save(r); return; }
  const next = Object.entries(r.chars).sort(([, a], [, b]) => a.created.localeCompare(b.created))[0]?.[0] ?? null;
  bring(r, next); save(r);
}
