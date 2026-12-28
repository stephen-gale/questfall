// FlipPad mode (Steve 2026-12-28; Settings → Gameplay): the game played by the buttons of 8BitDo's FlipPad, or any controller the browser
// knows. The D-pad runs, A is the big button (and whatever's by you: loot, a building, the board), B X Y and R1 the four slots, R2 whichever
// pop-up is up, L1 the next target, L2 auto-run, Start the pause menu, Select a gold frame to go round the screen's own buttons with. On
// any menu the D-pad moves the frame, A presses, B goes back. How the page keeps clear of the pad: `FLIP`, layout.ts.

export type Pad = 'up' | 'down' | 'left' | 'right' | 'a' | 'b' | 'x' | 'y' | 'l1' | 'r1' | 'l2' | 'r2' | 'start' | 'select';
/** The browser's standard numbering of a controller's buttons. */
const ORDER: (Pad | null)[] = ['a', 'b', 'x', 'y', 'l1', 'r1', 'l2', 'r2', 'select', 'start', null, null, 'up', 'down', 'left', 'right'];
const SWAP: Partial<Record<Pad, Pad>> = { a: 'b', b: 'a', x: 'y', y: 'x' };
/** What's held on a controller. `swapped`: A for B and X for Y (which of them a pad calls first differs). */
export function held(gp: Pick<Gamepad, 'axes'> & { buttons: readonly { pressed: boolean; value: number }[] }, swapped = false): Set<Pad> {
  const on = new Set<Pad>();
  ORDER.forEach((p, i) => { const b = gp.buttons[i]; if (p && b && (b.pressed || b.value > 0.5)) on.add(swapped ? SWAP[p] ?? p : p); });
  const [x = 0, y = 0] = gp.axes; // (a stick, or a D-pad that comes as one)
  if (x < -0.5) on.add('left'); if (x > 0.5) on.add('right'); if (y < -0.5) on.add('up'); if (y > 0.5) on.add('down');
  return on;
}
/** The way the D-pad points, a unit vector (z down the screen), or null. */
export function wayOf(on: ReadonlySet<Pad>): { x: number; z: number } | null {
  const x = +on.has('right') - +on.has('left'), z = +on.has('down') - +on.has('up'), d = Math.hypot(x, z);
  return d ? { x: x / d, z: z / d } : null;
}

export interface Box { left: number; top: number; right: number; bottom: number }
const mid = (b: Box) => ({ x: (b.left + b.right) / 2, y: (b.top + b.bottom) / 2 });
/** Which of `all` lies next from `from` that way: the nearest, one in line with it before one off to the side. -1: none. */
export function nextTo(from: Box, all: readonly Box[], way: 'up' | 'down' | 'left' | 'right'): number {
  const flat = way === 'left' || way === 'right', sign = way === 'right' || way === 'down' ? 1 : -1, a = mid(from);
  let best = -1, least = Infinity;
  all.forEach((b, i) => {
    const m = mid(b), on = (flat ? m.x - a.x : m.y - a.y) * sign;
    if (on < 4) return;
    const gap = flat ? Math.max(0, b.top - from.bottom, from.top - b.bottom) : Math.max(0, b.left - from.right, from.left - b.right), off = Math.abs(flat ? m.y - a.y : m.x - a.x);
    if (flat && gap > 0) return; // (sideways keeps to its own row)
    const d = on + gap * 3 + off * 0.3;
    if (d < least) { least = d; best = i; }
  });
  return best;
}

/** How long a direction's held on a menu before the frame goes on by itself, then how often (ms). */
const REPEAT = { after: 380, every: 110 };
const PRESSABLE = 'button:not([disabled]), summary, input, select, a[href], [data-worn], [data-item], [data-comp], [data-title], [data-mount], [data-col], [data-rep], [data-sell], [data-train], [data-tal], [data-mog], [data-giver], #minimap';
const BACK = '#topback, #back, #resume, #achclose, #eno, #cno, #rno, .x, .close, .no';

export interface Hooks {
  /** The part of the page the buttons work (a card, a menu), or null in the world itself. */
  menu: () => HTMLElement | null;
  /** In the world: the way to run, a button down, a button up. */
  run: (way: { x: number; z: number } | null) => void;
  down: (p: Pad) => void;
  up: (p: Pad) => void;
  swapped: () => boolean;
}

export class FlipPad {
  private before = new Set<Pad>(); private on = false; private raf = 0;
  private at: HTMLElement | null = null; private sign = ''; private layer: HTMLElement | null = null;
  private box: Box | null = null; private again = 0;
  /** Select pressed in the world: the frame's going round the screen's own buttons. */
  private roaming = false;
  constructor(private hooks: Hooks) {}

  set(on: boolean) {
    if (on === this.on) return;
    this.on = on; cancelAnimationFrame(this.raf);
    if (on) this.raf = requestAnimationFrame(this.tick); else { this.letGo(); this.frame(null); this.roaming = false; }
  }
  private letGo() { for (const p of this.before) this.hooks.up(p); this.before.clear(); this.hooks.run(null); }

  private tick = (now: number) => {
    this.raf = requestAnimationFrame(this.tick);
    const pads = navigator.getGamepads?.() ?? [], on = new Set<Pad>();
    for (const gp of pads) if (gp?.connected) for (const p of held(gp, this.hooks.swapped())) on.add(p);
    const fresh = [...on].filter(p => !this.before.has(p)), gone = [...this.before].filter(p => !on.has(p));
    this.before = on;
    const menu = this.hooks.menu();
    if (menu) this.roaming = false;
    for (const p of gone) this.hooks.up(p);
    if (!menu && fresh.includes('select')) { this.roaming = !this.roaming; this.frame(null); if (this.roaming) this.settle(document.body); return; }
    if (!menu && !this.roaming) { if (this.at) this.frame(null); this.layer = null; this.hooks.run(wayOf(on)); for (const p of fresh) this.hooks.down(p); return; }
    this.hooks.run(null);
    const layer = menu ?? document.body;
    if (fresh.length || on.size) this.settle(layer);
    for (const way of ['up', 'down', 'left', 'right'] as const) {
      if (fresh.includes(way)) { this.again = now + REPEAT.after; this.go(layer, way); } else if (on.has(way) && now >= this.again) { this.again = now + REPEAT.every; this.go(layer, way); }
    }
    if (fresh.includes('a')) this.press();
    else if (fresh.includes('b') || fresh.includes('start')) this.back(layer);
  };

  /** Everything on `layer` that can be pressed and isn't hidden: on a tooltip, only its own. */
  private all(layer: HTMLElement): HTMLElement[] {
    const root = layer.querySelector<HTMLElement>(':scope > .tip') ?? layer;
    return [...root.querySelectorAll<HTMLElement>(PRESSABLE)].filter(e => {
      const r = e.getBoundingClientRect();
      return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden' && (layer !== document.body || r.bottom > 0 && !e.closest('#buttons, #procs, #tcycle, #overlay, #worldmap'));
    });
  }
  private static signOf = (e: HTMLElement) => e.id || `${e.tagName}${JSON.stringify(e.dataset)}`;
  /** The frame on something still there: where it was, the same button on a page drawn again, else the page's first. */
  private settle(layer: HTMLElement) {
    const all = this.all(layer);
    if (this.at && all.includes(this.at) && this.layer === layer) return;
    const same = this.layer === layer && this.sign ? all.find(e => FlipPad.signOf(e) === this.sign) : undefined;
    this.layer = layer;
    this.frame(same ?? all.find(e => e.id === 'go') ?? all.find(e => !e.matches(`${BACK}, .corner`)) ?? all[0] ?? null);
  }
  private frame(e: HTMLElement | null) {
    this.at?.classList.remove('padat'); this.at = e;
    if (e) { e.classList.add('padat'); this.sign = FlipPad.signOf(e); this.box = e.getBoundingClientRect(); }
  }
  /** What scrolls round the frame, or the page's own list. */
  private scroller(layer: HTMLElement): HTMLElement | null {
    const can = (e: HTMLElement) => e.scrollHeight > e.clientHeight + 4 && /auto|scroll/.test(getComputedStyle(e).overflowY);
    for (let e = this.at; e && e !== document.body; e = e.parentElement) if (can(e)) return e;
    return [layer, ...layer.querySelectorAll<HTMLElement>('div')].find(can) ?? null;
  }
  private go(layer: HTMLElement, way: 'up' | 'down' | 'left' | 'right') {
    const all = this.all(layer).filter(e => e !== this.at), from = this.at?.getBoundingClientRect() ?? this.box;
    const to = from ? all[nextTo(from, all.map(e => e.getBoundingClientRect()), way)] : all[0], s = way === 'up' || way === 'down' ? this.scroller(layer) : null;
    // (Words with nothing to press among them: scrolled through, not leapt over.)
    if (s) {
      const v = s.getBoundingClientRect(), r = to?.getBoundingClientRect(), leap = v.height * 0.5, d = way === 'down' ? 1 : -1;
      const room = d > 0 ? s.scrollTop + s.clientHeight < s.scrollHeight - 2 : s.scrollTop > 2;
      if (room && (!r || (d > 0 ? r.top > v.bottom + leap : r.bottom < v.top - leap))) { s.scrollTop += d * leap; return; }
    }
    if (!to) return;
    this.frame(to); to.scrollIntoView({ block: 'nearest' });
  }
  private press() {
    const e = this.at; if (!e) return;
    if (this.roaming) this.roaming = false;
    if (e instanceof HTMLInputElement && !/^(checkbox|radio|button)$/.test(e.type)) { e.focus(); return; }
    e.click();
  }
  private back(layer: HTMLElement) {
    if (this.roaming) { this.roaming = false; this.frame(null); return; }
    const cover = layer.querySelector<HTMLElement>(':scope > .tipcover'); if (cover) { cover.click(); return; }
    this.all(layer).find(e => e.matches(BACK))?.click();
  }
}
