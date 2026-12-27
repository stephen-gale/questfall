// New players' hints (Steve 2026-12-24, after Diablo Immortal's guide messages: "experienced players can ignore them and
// not be interrupted but it's there for players that need them"): one line over the frames naming the next thing to do,
// shown only once it's gone undone a few seconds (HINT in tuning.ts), never pausing, gone when it's done. What's been done
// is kept for every character on the device, so a second character isn't told again (but where its first quests are, each is told as it enters the world: Steve 2026-12-26); Settings → Gameplay → Reset hints
// forgets it all.

/** Every step taught, in the order a new character meets them. */
export const HINTS = ['move', 'body', 'big', 'board', 'map', 'back', 'handIn', 'home', 'train', 'gear', 'arrow'] as const;
export type HintId = typeof HINTS[number];

/** How things stand: what decides which hint is due. */
export interface Now {
  town: boolean; ghost: boolean;
  /** They've started moving: no need to say how, or any longer (Steve 2026-12-26). */
  moving: boolean;
  /** Something's fighting you; and whether the big button would land if pressed. */
  fighting: boolean; bigReady: boolean;
  /** Quests on the board where you are to take, and one done, to hand in there; and whether you're out of its settlement. */
  offers: boolean; handIn: boolean; away: boolean;
  /** The quest arrow's showing, out where the quest is. */
  arrow: boolean;
  /** A new character's first skill is waiting at the trainer, and paid for. */
  skill: boolean;
  /** Something in the bag is better than what's worn. */
  gear: boolean;
  /** This character's first quests are waiting on the board: said as soon as they've moved, to every new character, whatever's been done before. */
  first: boolean;
  /** Its first quests are taken, and it hasn't looked at the map for them. */
  map: boolean;
  /** It has never handed a quest in: how is said to every new character. */
  fresh: boolean;
  /** It hasn't run about yet, or nobody on this device has: how to move comes before all else. */
  unmoved: boolean;
}

/** The hint due as things stand, if it hasn't been done yet. Only the first thing to do is ever named. */
export function hintDue(n: Now, done: ReadonlySet<HintId>): HintId | null {
  const turnIn = n.handIn && (n.fresh || !done.has('handIn')) ? (n.away ? 'back' : 'handIn') : null;
  const gear = n.gear && !done.has('gear'); // (between the rest, never in a fight)
  const next: HintId | null = n.ghost ? 'body'
    : n.fighting ? (n.bigReady ? 'big' : null)
      : n.unmoved ? (n.moving ? null : 'move') : n.first ? 'board' : n.map ? 'map' : n.fresh && turnIn ? turnIn
        : gear ? 'gear'
        : n.town ? (n.skill ? 'train' : null)
          : turnIn ? turnIn : n.offers && !done.has('board') ? 'board' : n.skill ? 'home' : n.arrow ? 'arrow' : null;
  return next && (next === turnIn || next === 'move' || n.first && next === 'board' || n.map && next === 'map' || !done.has(next)) ? next : null;
}

/** A run one way: which way it set off (a unit vector), and for how long (s). */
export interface Straight { x: number; z: number; time: number }
/** The run, pushed on the way `push` for `dt` s more (0: held up by something, so it waits): afresh if that's off the way it began, or over with no push.
 *  By the push, not the ground covered: a wall slid along or a tree gone round is still the same run. */
export function runOn(run: Straight | null, push: { x: number; z: number }, dt: number, sway: number): Straight | null {
  const d = Math.hypot(push.x, push.z);
  if (!d) return null;
  const x = push.x / d, z = push.z / d;
  return run && x * run.x + z * run.z >= Math.cos(sway) ? { ...run, time: run.time + dt } : { x, z, time: dt };
}

export const HINTS_KEY = 'laststand-hints';
/** What's been done on this device. Till anything's kept there, a player with a character already past `veteran` has done it all, and
 *  one below it what that character was shown when each kept their own. */
export function loadHints(veteran: boolean, shown: readonly string[] = []): Set<HintId> {
  const known = (ids: unknown) => new Set(HINTS.filter(h => Array.isArray(ids) && ids.includes(h)));
  try {
    const kept = localStorage.getItem(HINTS_KEY);
    if (kept) return known(JSON.parse(kept));
  } catch { /* storage unavailable or unreadable: as the first time */ }
  return veteran ? new Set<HintId>(HINTS) : known(shown);
}
export function keepHints(done: ReadonlySet<HintId>) {
  try { localStorage.setItem(HINTS_KEY, JSON.stringify([...done])); } catch { /* storage unavailable */ }
}
