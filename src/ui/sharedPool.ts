// What each character has found itself, and, while sharing is on (SHARED in tuning.ts; off for now, Steve 2026-12-26: "Scrap shared
// achievements and collectables for now"), what every character shares, since it's so rarely found: the companions (Steve 2026-12-23: "shared across characters due to
// their low drop chance") and the mounts found (Steve 2026-12-24: "Mounts that are dropped should be shared across the
// account"; those bought stay each character's). Each character keeps those it found itself (`found`), and what's shared is
// all of theirs together, never a list of its own: so a character deleted takes its finds with it (Steve 2026-12-26), and
// sharing could be turned off without anything lost. Which one is out or ridden is each character's own (`petOut`, `mount`).
import { COMPANIONS, COMPANION_WAS, isCompanion, type CompanionId } from '../engine/companions';
import type { ClassId } from '../engine/loot';
import { SHARED } from '../engine/tuning';
import { RARE_MOUNT, isClassMount, isMount, mountDef, mountNow, type MountId } from '../engine/mounts';

export interface Found { pets: CompanionId[]; mounts: MountId[] }

const each = (ids: unknown): string[] => Array.isArray(ids) ? ids.filter(id => typeof id === 'string') : [];
export const asPets = (ids: unknown): CompanionId[] => [...new Set(each(ids).map(id => COMPANION_WAS[id] ?? id).filter(isCompanion))];
/** Only those that are found (`from`): a character's own list has those it bought too. */
export const asRareMounts = (ids: unknown): MountId[] => [...new Set(each(ids).map(mountNow).filter(isMount))].filter(id => !!mountDef(id).from);
export const together = (...all: Found[]): Found => ({ pets: [...new Set(all.flatMap(f => f.pets))], mounts: [...new Set(all.flatMap(f => f.mounts))] });

/** A character as stored, as much of it as matters here. */
interface Raw { cls?: ClassId; race?: string; level?: number; pets?: unknown; mounts?: unknown; found?: { pets?: unknown; mounts?: unknown } }
/** What a stored character found; one from before that was kept (2026-12-26), all it had but its class's own mounts. */
export const foundOf = (c: Raw): Found => c.found ? { pets: asPets(c.found.pets), mounts: asRareMounts(c.found.mounts) }
  : { pets: asPets(c.pets), mounts: asRareMounts(c.mounts).filter(id => !isClassMount(c, id)) };

const CHARACTER = 'laststand-character', STATS = 'laststand-stats', ROSTER = 'laststand-roster';
/** The shared lists there were till 2026-12-26, which didn't say who had found what (GitHub's older saves have them still). */
export const POOL_KEYS = { companions: 'laststand-companions', mounts: 'laststand-mounts' } as const;

const parse = <T>(json: string | null | undefined): T | null => { try { return JSON.parse(json ?? 'null') as T | null; } catch { return null; } };
interface Roster { active?: string; chars?: Record<string, { character: string | null; stats?: string | null }> }
interface Kept { id: string; raw: Raw; kills: Record<string, number> }
/** Every character kept in this browser, the one in play first (its id '' before there's a roster). */
function everyone(): Kept[] {
  const r = parse<Roster>(localStorage.getItem(ROSTER));
  const one = (id: string, character: string | null, stats?: string | null): Kept[] => { const raw = parse<Raw>(character); return raw ? [{ id, raw, kills: parse<{ kills?: Record<string, number> }>(stats)?.kills ?? {} }] : []; };
  return [...one(r?.active ?? '', localStorage.getItem(CHARACTER), localStorage.getItem(STATS)), ...Object.entries(r?.chars ?? {}).flatMap(([id, c]) => one(id, c.character, c.stats))];
}
/** Write down what characters found, by id. */
function keep(finds: Map<string, Found>) {
  if (!finds.size) return;
  const r = parse<Roster>(localStorage.getItem(ROSTER)), now = localStorage.getItem(CHARACTER);
  const put = (json: string | null, found: Found | undefined) => { const raw = found && parse<Raw>(json); return raw ? JSON.stringify({ ...raw, found }) : json; };
  const mine = put(now, finds.get(r?.active ?? ''));
  if (mine !== null && mine !== now) localStorage.setItem(CHARACTER, mine);
  let changed = false;
  for (const [id, c] of Object.entries(r?.chars ?? {})) if (finds.has(id)) { c.character = put(c.character, finds.get(id)); changed = true; }
  if (changed) localStorage.setItem(ROSTER, JSON.stringify(r));
}

/** Characters from before what each found was kept: every one had a copy of the shared lists as they were when it was last
 *  played, so a find is given to those who have it and could have found it (they've killed what drops it; a mount, at the
 *  level they drop from), to all who have it if that's nobody, and to the one in play if nobody has it (a deleted
 *  character's). Nothing's lost by it: one given to several goes only with the last of them. */
export function settleFinds() {
  try {
    const all = everyone(), old = all.filter(k => !k.raw.found);
    const pool: Found = { pets: asPets(parse(localStorage.getItem(POOL_KEYS.companions))), mounts: asRareMounts(parse(localStorage.getItem(POOL_KEYS.mounts))) };
    if (!all.length || (!old.length && !pool.pets.length && !pool.mounts.length)) return;
    const finds = new Map(all.map(k => [k.id, k.raw.found ? foundOf(k.raw) : { pets: [], mounts: [] } as Found]));
    const share = <T extends string>(of: 'pets' | 'mounts', pooled: T[], has: (k: Kept) => T[], could: (k: Kept, id: T) => boolean) => {
      const give = (k: Kept, id: T) => { const list = finds.get(k.id)![of] as string[]; if (!list.includes(id)) list.push(id); };
      const copies = old.map(k => ({ k, ids: has(k) }));
      for (const id of new Set([...pooled, ...copies.flatMap(c => c.ids)])) {
        const holders = copies.filter(c => c.ids.includes(id)).map(c => c.k), likely = holders.filter(k => could(k, id));
        if (holders.length) for (const k of likely.length ? likely : holders) give(k, id);
        else if (!all.some(k => (finds.get(k.id)![of] as string[]).includes(id))) give(all[0], id);
      }
    };
    const killed = (k: Kept, types: readonly string[]) => types.some(t => k.kills[t]);
    share('pets', pool.pets, k => asPets(k.raw.pets), (k, id) => killed(k, COMPANIONS[id].types));
    // (A class's own mount counts as found only if it was among those shared.)
    share('mounts', pool.mounts, k => asRareMounts(k.raw.mounts).filter(id => !isClassMount(k.raw, id) || pool.mounts.includes(id)),
      (k, id) => (k.raw.level ?? 1) >= RARE_MOUNT.level && killed(k, mountDef(id).from!.types));
    keep(finds);
    for (const k of Object.values(POOL_KEYS)) localStorage.removeItem(k);
  } catch { /* storage unavailable */ }
}

/** What each character has found, by id. */
export function findsById(): Map<string, Found> {
  try { return new Map(everyone().map(k => [k.id, foundOf(k.raw)])); } catch { return new Map(); }
}
/** What every character shares: all they've found; nothing while sharing is off. */
export const sharedFinds = (): Found | undefined => !SHARED.on ? undefined : together(...findsById().values());
/** Another copy of the same characters (GitHub's) has taken this one's place: what they'd found here is theirs still. */
export function joinFinds(here: Map<string, Found>) {
  try { keep(new Map([...findsById()].flatMap(([id, f]) => here.has(id) ? [[id, together(f, here.get(id)!)] as const] : []))); } catch { /* storage unavailable */ }
}
