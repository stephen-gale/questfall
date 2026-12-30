/** Whose turn the banner is (`#banner`, one at a time). A ding's words (a level, an achievement, a new standing) are never wiped by the next
 *  thing said, nor is a rare elite or a villain nearby (`near`: they stand in the very places you're discovering): that waits till they've been read (Steve 2026-12-30: Pathfinder, earned by the place that made fifty, had "Discovered" put over
 *  it in the same instant, so only its light was seen). A plain line gives way to a newer one, and an achievement lets it be read first. */
export type BannerKind = 'level' | 'achieve' | 'standing' | 'near' | 'plain';
/** How long each has the banner, ms (its animation, style.css). A plain line's is given with it. */
export const TURN = { level: 3800, achieve: 5200, standing: 3000, near: 2200 } as const;
/** An achievement waits this long after it's earned, so whatever earned it is said first; a standing longer (its hand-in, then the light). Cut off by a level before `READ`, either comes again. */
const AFTER = { level: 0, plain: 0, achieve: 60, standing: 4200, near: 0 } as const, READ = 3000;
const MOST = 3; // plain lines kept waiting: older ones are no longer news

interface Turn { kind: BannerKind; ms: number; from: number; show: () => void }
export class BannerTurns {
  private up: (Turn & { at: number }) | null = null; private waiting: Turn[] = []; private timer: unknown = null;
  /** `busy`: a card or a screen is up, so whatever's waiting goes on waiting. */
  constructor(private busy: () => boolean, private now = () => performance.now(), private later: (f: () => void, ms: number) => unknown = (f, ms) => setTimeout(f, ms), private drop: (t: unknown) => void = t => clearTimeout(t as number)) {}

  say(kind: BannerKind, show: () => void, ms: number = kind === 'plain' ? 1800 : TURN[kind]) {
    const now = this.now(), t: Turn = { kind, ms, from: now + AFTER[kind], show }, up = this.up && now < this.up.at + this.up.ms ? this.up : null;
    if (kind === 'level') { // (its number lands with its light, so it can't wait)
      if (up && up.kind !== 'level' && up.kind !== 'plain' && now - up.at < READ) this.waiting.unshift({ ...up, from: now });
      this.put(t);
    } else if (kind === 'plain' && (!up || up.kind === 'plain') && !this.waiting.some(w => w.kind === 'plain')) this.put(t);
    else {
      this.waiting.push(t);
      const plain = this.waiting.filter(w => w.kind === 'plain'); if (plain.length > MOST) this.waiting.splice(this.waiting.indexOf(plain[0]), 1);
    }
    this.next();
  }
  /** Nothing more to come (logged out). */
  clear() { this.waiting = []; this.up = null; this.next(); }

  private put(t: Turn) { this.up = { ...t, at: this.now() }; t.show(); }
  private next() {
    if (this.timer !== null) { this.drop(this.timer); this.timer = null; }
    if (!this.waiting.length) return;
    const now = this.now(), free = this.up ? this.up.at + this.up.ms : 0;
    let wait = free - now;
    if (wait <= 0) {
      if (this.busy()) wait = 400;
      else {
        const due = this.waiting.filter(w => w.from <= now), t = due.find(w => w.kind === 'plain') ?? due[0]; // (what happened, then what it earned)
        if (t) { this.waiting.splice(this.waiting.indexOf(t), 1); this.put(t); if (!this.waiting.length) return; wait = t.ms; }
        else wait = Math.min(...this.waiting.map(w => w.from)) - now;
      }
    }
    this.timer = this.later(() => { this.timer = null; this.next(); }, Math.max(1, wait));
  }
}
