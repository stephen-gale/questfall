import { FAN } from './tuning';
import type { Vec } from './types';

/** One of a group round whoever it's fighting. */
export interface Fanned { id: number; pos: Vec; radius: number; /** How far off it stands, middle to middle, m. */ hold: number; /** Can't step aside just now (mid-blow, stunned) or never does (a boss): the others make room. */ still: boolean }

const TURN = Math.PI * 2;
/** Where each of a group stands round `at`, as a bearing: as near as may be to the side it's coming from, with room between it
 *  and the next (Steve 2026-12-27: "Groups of mobs shouldn't attack you on top of each other"). A few make a fan before you; only
 *  a crowd goes all the way round, closer together if there isn't the room. */
export function fanOut(at: Vec, group: Fanned[]): Map<number, number> {
  const g = group.map(e => ({ ...e, a: Math.atan2(e.pos.x - at.x, e.pos.z - at.z) })).sort((u, v) => u.a - v.a || u.id - v.id), n = g.length;
  if (n > 1) {
    const room = g.map((u, i) => { const v = g[(i + 1) % n]; return 2 * Math.asin(Math.min(1, (u.radius + v.radius + FAN.gap) / (u.hold + v.hold))); });
    const all = room.reduce((a, b) => a + b, 0), fit = Math.min(1, TURN / all);
    for (let k = 0; k < FAN.passes; k++) for (let i = 0; i < n; i++) {
      const u = g[i], v = g[(i + 1) % n], short = room[i] * fit - (v.a - u.a + (i === n - 1 ? TURN : 0));
      if (short <= 0 || u.still && v.still) continue;
      const mine = u.still ? 0 : v.still ? 1 : 0.5;
      u.a -= short * mine; v.a += short * (1 - mine);
    }
  }
  return new Map(g.map(e => [e.id, e.a]));
}
