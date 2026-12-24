// What every character shares, since it's so rarely found: the companions (Steve 2026-12-23: "shared across characters due to
// their low drop chance") and the mounts found (Steve 2026-12-24: "Mounts that are dropped should be shared across the
// account"; those bought stay each character's). Each a list of ids kept apart from any one character, so deleting one
// loses none, and only ever added to. Which one is out or ridden is each character's own (`petOut`, `mount`).
import { COMPANION_WAS, isCompanion, type CompanionId } from '../engine/companions';
import type { ClassId } from '../engine/loot';
import { isClassMount, isMount, mountDef, mountNow, type MountId } from '../engine/mounts';

/** A shared list: its browser key, the ids it takes from a stored list (under today's names, each once), and where a
 *  character keeps its own copy; `own`: those a class has anyway, so never taken from its characters' copies. */
const shared = <T extends string>(key: string, among: (ids: unknown) => T[], field: string, own: (cls: ClassId | undefined, id: T) => boolean = () => false) => {
  /** What a character found, of all it has. */
  const foundBy = (p: object): T[] => { const c = p as Record<string, unknown>; return among(c[field]).filter(id => !own(c.cls as ClassId | undefined, id)); };
  const listed = (json: string | null | undefined): T[] => { try { return among(JSON.parse(json ?? '[]')); } catch { return []; } };
  /** Add to it, and what it holds now. */
  const add = (ids: readonly T[] = []): T[] => {
    try {
      const had = localStorage.getItem(key), all = [...new Set([...listed(had), ...ids])], json = JSON.stringify(all);
      if (all.length && json !== had) localStorage.setItem(key, json);
      return all;
    } catch { return [...ids]; /* storage unavailable */ }
  };
  return {
    key, among, foundBy, add,
    /** The same, from another copy of it (GitHub's). */
    addFrom: (json: string | null | undefined) => add(listed(json)),
    /** What the characters waiting in the roster found before it was shared. */
    inRoster: (): T[] => {
      try {
        const r = JSON.parse(localStorage.getItem('laststand-roster') ?? 'null') as { chars?: Record<string, { character: string | null }> } | null;
        return Object.values(r?.chars ?? {}).flatMap(c => { try { return foundBy(JSON.parse(c.character ?? '{}') as object); } catch { return []; } });
      } catch { return []; }
    },
  };
};
const each = (ids: unknown): string[] => Array.isArray(ids) ? [...new Set(ids.filter(id => typeof id === 'string'))] : [];

export const companionPool = shared<CompanionId>('laststand-companions', ids => [...new Set(each(ids).map(id => COMPANION_WAS[id] ?? id).filter(isCompanion))], 'pets');
/** Only those found (`from`): a character's own list has those it bought, or its class taught it, too. */
export const mountPool = shared<MountId>('laststand-mounts', ids => [...new Set(each(ids).map(mountNow).filter(isMount))].filter(id => !!mountDef(id).from), 'mounts', isClassMount);
