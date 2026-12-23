// The companions collected, shared by every character (Steve 2026-12-23: "shared across characters due to their low drop
// chance"): kept apart from any one character (`laststand-companions`, a list of ids), so deleting one loses none, and
// only ever added to. Which one is out is each character's own (`petOut`).
import { COMPANION_WAS, isCompanion, type CompanionId } from '../engine/companions';

export const POOL_KEY = 'laststand-companions';

/** Companions as stored, under today's names, each once. */
export const companionsIn = (ids: unknown): CompanionId[] => Array.isArray(ids) ? [...new Set(ids.map(id => COMPANION_WAS[id as string] ?? id).filter(isCompanion))] : [];

const listed = (json: string | null | undefined): CompanionId[] => { try { return companionsIn(JSON.parse(json ?? '[]')); } catch { return []; } };

/** Add to the shared collection, and what it holds now. */
export function pool(ids: readonly CompanionId[] = []): CompanionId[] {
  try {
    const had = localStorage.getItem(POOL_KEY), all = [...new Set([...listed(had), ...ids])], json = JSON.stringify(all);
    if (all.length && json !== had) localStorage.setItem(POOL_KEY, json);
    return all;
  } catch { return [...ids]; /* storage unavailable */ }
}
/** The same, from another copy of it (GitHub's). */
export const poolFrom = (json: string | null | undefined) => pool(listed(json));

/** What the characters waiting in the roster found before the collection was shared. */
export function rosterCompanions(): CompanionId[] {
  try {
    const r = JSON.parse(localStorage.getItem('laststand-roster') ?? 'null') as { chars?: Record<string, { character: string | null }> } | null;
    return Object.values(r?.chars ?? {}).flatMap(c => { try { return companionsIn((JSON.parse(c.character ?? '{}') as { pets?: unknown }).pets); } catch { return []; } });
  } catch { return []; }
}
