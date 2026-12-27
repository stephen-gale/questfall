// Which of a quest's places get a picture on the zone's map (zoneMap.ts): too many stood in a heap.
import type { Vec } from '../engine/types';

/** Spots gathered into stands no closer than `gap`: each stand's picture goes where one of them really is. */
export function stands(spots: Vec[], gap: number): Vec[] {
  const left = [...spots], out: Vec[] = [];
  while (left.length) {
    // (From the thickest part first, so a big ground is shared out evenly.)
    let from = left[0], most = 0;
    for (const a of left) { const n = left.reduce((t, b) => t + (Math.hypot(a.x - b.x, a.z - b.z) < gap ? 1 : 0), 0); if (n > most) { most = n; from = a; } }
    const near = left.filter(b => Math.hypot(from.x - b.x, from.z - b.z) < gap); for (const b of near) left.splice(left.indexOf(b), 1);
    out.push(from);
  }
  return out;
}
