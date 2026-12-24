// The materials every character of the player's shares, and how much each gathering profession has brought in (professions;
// nothing's read or written till PROFESSIONS.on). Kept apart from any one character, as the companions found are
// (sharedPool.ts), but spent as well as found, so GitHub's newer copy replaces this device's rather than joining it.
import { GATHERED, asMats, bank, type Gathered, type Mats, type Profession } from '../engine/professions';
import { PROFESSIONS } from '../engine/tuning';
import { markSaved } from './cloud';

export const MATERIALS_KEY = 'laststand-materials';
export interface Store { mats: Mats; gathered: Gathered }

/** The store as saved, only what's real kept. */
export function parseStore(json: string | null): Store {
  try {
    const s = JSON.parse(json ?? '{}') as Partial<Store> | null, ids = new Set(Object.values(GATHERED));
    const gathered = Object.fromEntries(Object.entries(s?.gathered ?? {}).filter(([k, n]) => ids.has(k as Profession) && typeof n === 'number' && n > 0).map(([k, n]) => [k, Math.floor(n as number)]));
    return { mats: asMats(s?.mats), gathered };
  } catch { return { mats: {}, gathered: {} }; }
}
export function loadStore(): Store {
  if (!PROFESSIONS.on) return { mats: {}, gathered: {} };
  try { return parseStore(localStorage.getItem(MATERIALS_KEY)); } catch { return { mats: {}, gathered: {} }; /* storage unavailable */ }
}
export function saveStore(s: Store) {
  if (!PROFESSIONS.on) return;
  try { localStorage.setItem(MATERIALS_KEY, JSON.stringify(s)); markSaved(); } catch { /* storage unavailable */ }
}
/** Materials come in: saved, and how many of each with the gatherers' ranks counted. */
export function takeIn(s: Store, got: Mats): Mats { const all = bank(s.mats, s.gathered, got); saveStore(s); return all; }
