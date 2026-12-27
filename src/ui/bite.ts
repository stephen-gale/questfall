// How much a blow took (Steve, 2026-12-27: "Do all 7"): the health just lost stays on its bar a moment, pale, then drains away after the rest.

/** `hold`: how long it stays after the last blow (s); `drain`: how fast it goes then (of a whole bar a second, at least; it starts faster the more there is). */
const BITE = { hold: 0.38, drain: 0.35, rush: 3.2 } as const;
interface Lag { at: number; hp: number; hold: number; asked: number }
const lags = new Map<string, Lag>();
/** Where the pale part of a bar ends now (0 to 1): `hp`, how full it really is; `now`, the time (s). */
export function biteOf(who: string, hp: number, now: number): number {
  let o = lags.get(who);
  if (!o || now - o.asked > 1) { // (not seen lately: nothing to show of what it lost meanwhile)
    if (lags.size > 60) for (const [k, l] of lags) if (now - l.asked > 1) lags.delete(k);
    lags.set(who, o = { at: hp, hp, hold: 0, asked: now });
  }
  const dt = Math.min(0.1, now - o.asked); o.asked = now;
  if (hp < o.hp - 1e-4) o.hold = BITE.hold;
  o.hp = hp; o.hold -= dt;
  if (o.hold <= 0) o.at -= Math.max(BITE.drain, (o.at - hp) * BITE.rush) * dt;
  return o.at = Math.max(hp, o.at);
}
const drawn = new WeakMap<HTMLElement, number>();
/** Draw it, only when it has changed. */
export function drawBite(el: HTMLElement, k: number) { k = Math.round(k * 500) / 500; if (drawn.get(el) !== k) { drawn.set(el, k); el.style.transform = `scaleX(${k})`; } }
