// One-thumb touch controls. The big Charge button doubles as the movement wheel: tap it to Charge, or press and drag
// it to walk that way. Dragging anywhere else below the top of his head also moves (a floating stick appears under
// your thumb); swiping left or right above him turns the camera round him instead (he stays put): swipe right and the
// view turns right (not dragged like a map, Steve 2026-12-18). The ability buttons are taps
// (they go off as the thumb lifts); holding one (or Charge, without dragging) for HOLD_MS shows its tooltip instead, gone
// as the thumb lifts, with nothing used. In a fight (Steve 2026-12-23) they go off as they're touched and go again as they're
// ready while held, the big button too if the thumb stays put on it; no tooltips then. The next and previous target buttons act as they're touched. Keyboard for
// testing on a computer (WASD move, J attack, 1–7 the abilities in ABILITY_IDS order, O the style button, Tab and
// Shift+Tab the next and previous target, Num Lock auto-run). Auto-run (its own button, as WoW's Num Lock): on, he runs
// on the way the camera looks till it's tapped off (or the big button's double-tapped), you drag the big button, or the
// Hearthstone is cast; a swipe anywhere steers it: swipe right and he heads right.
// In a fight a swipe left or right off the buttons (Steve 2026-12-31) is the previous or next target, as those buttons are;
// on auto-run it steers as ever.
// Two fingers on the world, off the buttons (Steve 2026-12-31), pinch the view nearer or further, and do nothing else till both have lifted.
// Arrows (Settings → Movement, Steve 2026-12-19: WoW's WASD on a phone): four arrow keys bottom left, ↑ runs the way he
// faces, ↓ backs off, ← and → turn him (a thumb slid from ↑ into a top corner does both); a drag anywhere else turns the
// camera round him (left and right, up and down) without turning him, as holding WoW's left mouse button. The keyboard's
// WASD and arrow keys do the same then.
import type { Input, Vec } from '../engine/types';
import { ABILITY_IDS, AUTORUN, DOUBLE_TAP, SWIPE, type AbilityId } from '../engine/tuning';

/** How far the camera turns for a swipe across the whole screen (radians). */
export const LOOK_SWIPE = Math.PI * 1.1;
/** Pixels the thumb must move before the warrior runs (then always at full speed). */
const STICK_DEAD = 8;
const STICK_R = 56; // px the knob can travel
/** How long a button is held before its tooltip shows (ms); lifting sooner is a tap. */
export const HOLD_MS = 420;

/** The way a stroke of the thumb goes round the targets, if it's a swipe: right the next, left the previous. */
export const swipeOf = (dx: number, dy: number, ms: number): 1 | -1 | null =>
  ms <= SWIPE.ms && Math.abs(dx) >= SWIPE.px && Math.abs(dx) >= Math.abs(dy) * SWIPE.slope ? (dx > 0 ? 1 : -1) : null;

/** Two fingers must part or close by this much (px) before it's a pinch, so two resting don't zoom; and a finger that has been moving you for `walk` ms
 *  goes on doing so whatever a second one does. */
const PINCH = { px: 10, walk: 250 };

export type Arrow = 'up' | 'down' | 'left' | 'right';

export class Controls {
  private move: Vec = { x: 0, z: 0 };
  private stickId: number | null = null;
  private origin = { x: 0, y: 0 };
  private held = { strike: false };
  private pressed = { style: false, strike: false };
  private ability: AbilityId | null = null; // (the last tapped, kept until a tick uses it)
  private target: number | null = null; // (an enemy tapped, kept until a tick uses it)
  private cycle: 1 | -1 | null = null; // (the next or previous target button, kept until a tick uses it)
  private tapAt = { x: 0, y: 0, t: 0 }; // (when the thumb touched, not when a slow frame got round to it)
  /** A tap on the world (not a drag): the enemy there, if any (main.ts finds it on screen). */
  enemyAt: (x: number, y: number) => number | null = () => null;
  /** A tap on the world: a quest giver there? (main.ts speaks to them and says so; then it's not a tap on an enemy.) */
  npcAt: (x: number, y: number) => boolean = () => false;
  /** The screen height above which a drag turns the camera (the top of his head; main.ts finds it on screen). */
  lookAbove: () => number = () => innerHeight * 0.45;
  /** While auto-running, touches that start above this screen y steer too, not the stick (main.ts: anywhere). */
  lookAboveAuto: () => number = () => -1;
  /** Called with how far to turn the camera (radians) as a swipe above him goes. */
  onLook: (dYaw: number) => void = () => {};
  /** Arrows: called with how far to tilt the camera (radians, up the screen: looking up) as a drag goes. */
  onPitch: (dPitch: number) => void = () => {};
  /** Last Stand (Steve 2026-12-19): only the big button moves you, so you learn it as the joystick; a touch anywhere
   *  else is only ever a tap (an enemy or someone tapped). */
  bigOnly = false;
  private tapOnly = false;
  /** This touch has changed target: nothing more comes of it till it's lifted. */
  private swiped = false;
  /** A drag across in a fight, held back while it may yet be a swipe (where a drag also moves you): the thumb's place. */
  private maybe: { x: number; y: number } | null = null;
  /** Movement by the arrow keys (Settings → Movement: Arrows): every drag off the buttons turns the camera. */
  arrowMode = false;
  /** The on-screen arrow keys held (by each touch on them). */
  private arrowTouch = new Map<number, Arrow[]>();
  private arrowKeys: Partial<Record<Arrow, HTMLElement>> = {};
  private lookY = 0;
  /** The fingers on the world, and a pinch between two of them: how far apart they were as it began (0: not yet far enough moved to be one). */
  private fingers = new Map<number, { x: number; y: number }>();
  private pinch: { a: number; b: number; from: number; on: boolean } | null = null;
  /** A pinch: how many times as far apart the fingers are as when it began (`first`: it's just begun), and its end. */
  onPinch: (times: number, first: boolean) => void = () => {};
  onPinchEnd: () => void = () => {};
  /** Whether a drag is turning the camera now. */
  get lookingNow() { return this.looking; }
  private looking = false; private lookX = 0;
  // Strike's wheel: 'pending' until the thumb either lifts (a tap), stays put (a held combo) or drags (walking).
  private wheel: { id: number; x: number; y: number; t: number; mode: 'pending' | 'tip' | 'again' | 'move'; second: boolean } | null = null;
  /** Holding a button: its timer till the tooltip shows, and whether it has. */
  private holdTimer = 0; private tipShown = false;
  /** Whether you're in a fight (buttons act as they're touched, and repeat held), and whether a move could go now. */
  fighting: () => boolean = () => false;
  canGo: (id: AbilityId) => boolean = () => false;
  private holding: { id: AbilityId; by: number; from: number } | null = null;
  /** Show a button's tooltip (held: `big` is Charge's, else the ability's id), and hide it. */
  onHold: (name: string, el: HTMLElement) => void = () => {};
  onHoldEnd: () => void = () => {};
  private wheelMove: Vec = { x: 0, z: 0 };
  private keys = new Set<string>();
  /** Auto-run: on, he runs the way the camera looks with no thumb on the screen (main.ts steers it by the camera). */
  autoRun = false;
  /** The big button tapped twice, out of a fight: auto-run on or off. */
  onDoubleBig: () => void = () => {};
  /** Whether a second tap would be auto-run's, so the first waits for it (not mid-fight). */
  mayDouble: () => boolean = () => false;
  /** The big button tapped: true if it was taken (a building, the board or the flight master by you used), so it isn't also a Charge. */
  onBigUse: () => boolean = () => false;
  /** A tap of the big button waiting to see if there's a second: when its wait is up (0: none). */
  private bigTapDue = 0;
  /** Called as auto-run turns on or off (main.ts lights its button). */
  onAutoRun: (on: boolean) => void = () => {};
  /** Turn auto-run on or off. */
  setAutoRun(on: boolean) { if (this.autoRun === on) return; this.autoRun = on; this.onAutoRun(on); }
  onFirstTouch: () => void = () => {};

  /** The class's moves, for the keys 1–8, and the big button's (Charge, or the Archer's Arcane Shot). */
  keyIds: readonly AbilityId[] = ABILITY_IDS;
  big: AbilityId = 'charge';
  constructor(zone: HTMLElement, private base: HTMLElement, private knob: HTMLElement, buttons: Partial<Record<'big' | 'style' | 'next' | 'prev' | AbilityId, HTMLElement>>) {
    zone.addEventListener('pointerdown', e => this.stickDown(e));
    window.addEventListener('pointermove', e => this.stickMove(e));
    window.addEventListener('pointerup', e => this.stickUp(e));
    window.addEventListener('pointercancel', e => this.stickUp(e));
    this.setupWheel(buttons.big!);
    for (const [name, el] of Object.entries(buttons) as [keyof typeof buttons, HTMLElement][]) {
      if (name === 'big') continue;
      const down = (e: PointerEvent) => {
        e.preventDefault(); this.onFirstTouch();
        el.setPointerCapture(e.pointerId);
        el.classList.add('down');
        if (name === 'next' || name === 'prev') { this.cycle = name === 'next' ? 1 : -1; return; } // (at once, no tooltip)
        if (name !== 'style' && this.fighting()) { this.ability = name; this.holding = { id: name, by: e.pointerId, from: performance.now() }; return; }
        this.startHold(name, el);
      };
      // Lifted before the tooltip showed: a tap, so it goes off (a cancelled touch or a held one doesn't).
      const up = (tap: boolean) => {
        if (!el.classList.contains('down')) return;
        el.classList.remove('down');
        const held = this.endHold(), used = this.holding?.id === name;
        if (used) this.holding = null;
        if (tap && !held && !used && name !== 'next' && name !== 'prev') { if (name === 'style') this.pressed.style = true; else this.ability = name; }
      };
      el.addEventListener('pointerdown', down);
      el.addEventListener('pointerup', () => up(true));
      el.addEventListener('pointercancel', () => up(false));
      el.addEventListener('lostpointercapture', () => up(false));
    }
    window.addEventListener('keydown', e => {
      if (e.repeat) return;
      this.onFirstTouch();
      this.keys.add(e.code);
      const n = Number(e.key);
      if (n >= 1 && n <= this.keyIds.length) this.ability = this.keyIds[n - 1];
      if (e.code === 'KeyJ') this.pressed.strike = true;
      if (e.code === 'KeyO') this.pressed.style = true;
      if (e.code === 'Tab') { e.preventDefault(); this.cycle = e.shiftKey ? -1 : 1; }
      if (e.code === 'NumLock') this.setAutoRun(!this.autoRun);
    });
    window.addEventListener('keyup', e => this.keys.delete(e.code));
    window.addEventListener('blur', () => this.releaseAll());
    // Going to the background (minimising): a finger on the screen then never lifts as far as the game knows, so let
    // go of everything, or he'd walk off on his own once you're back.
    document.addEventListener('visibilitychange', () => { if (document.hidden) this.releaseAll(); });
  }

  /** A tablet's fixed joystick: press anywhere on it and drag; he runs the way the knob is pushed from its centre (the
   *  same dead zone as the floating stick, then full speed). It never moves; the knob stops at `travel()` px. */
  attachPad(el: HTMLElement, knob: HTMLElement, travel: () => number) {
    let id: number | null = null;
    const push = (e: PointerEvent) => {
      const r = el.getBoundingClientRect(), dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2), d = Math.hypot(dx, dy) || 1;
      const k = Math.min(d, travel()) / d;
      knob.style.transform = `translate(${(dx * k).toFixed(1)}px, ${(dy * k).toFixed(1)}px)`;
      const mag = d < STICK_DEAD ? 0 : 1;
      if (mag) this.setAutoRun(false);
      this.padMove = { x: dx / d * mag, z: dy / d * mag };
    };
    const up = (e: PointerEvent) => {
      if (e.pointerId !== id) return;
      id = null; this.padMove = null; el.classList.remove('on'); knob.style.transform = '';
    };
    el.addEventListener('pointerdown', e => {
      e.preventDefault(); this.onFirstTouch();
      if (id !== null) return;
      id = e.pointerId; el.setPointerCapture(e.pointerId); el.classList.add('on'); push(e);
    });
    el.addEventListener('pointermove', e => { if (e.pointerId === id) push(e); });
    el.addEventListener('pointerup', up);
    el.addEventListener('pointercancel', up);
    el.addEventListener('lostpointercapture', up);
    this.releasePad = () => { if (id !== null) { id = null; this.padMove = null; el.classList.remove('on'); knob.style.transform = ''; } };
  }
  /** The arrow keys: an inverted T (↑ over ← ↓ →, its top corners the Hearthstone's and Auto-run's). A touch on a key
   *  holds it, and slides from key to key; slid into a top corner (from ↑) it holds ↑ and that side's turn. */
  attachArrows(keys: Record<Arrow, HTMLElement>) {
    this.arrowKeys = keys;
    const which = (e: PointerEvent): Arrow[] => {
      const l = keys.left.getBoundingClientRect(), rt = keys.right.getBoundingClientRect(), t = keys.up.getBoundingClientRect(), d = keys.down.getBoundingClientRect();
      const r = { left: l.left, top: t.top, width: rt.right - l.left, height: d.bottom - t.top }, col = Math.floor(Math.max(0, Math.min(2.999, (e.clientX - r.left) / r.width * 3))), top = e.clientY < r.top + r.height / 2;
      return top ? (col === 0 ? ['up', 'left'] : col === 2 ? ['up', 'right'] : ['up']) : [(['left', 'down', 'right'] as const)[col]];
    };
    const down = (e: PointerEvent) => {
      e.preventDefault(); this.onFirstTouch();
      (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId); this.arrowTouch.set(e.pointerId, which(e)); this.lightArrows();
    };
    const up = (e: PointerEvent) => { if (this.arrowTouch.delete(e.pointerId)) this.lightArrows(); };
    for (const k of Object.values(keys)) {
      k.addEventListener('pointerdown', down);
      k.addEventListener('pointermove', e => { if (this.arrowTouch.has(e.pointerId)) { this.arrowTouch.set(e.pointerId, which(e)); this.lightArrows(); } });
      k.addEventListener('pointerup', up);
      k.addEventListener('pointercancel', up);
      k.addEventListener('lostpointercapture', up);
    }
  }
  private lightArrows() {
    const on = new Set([...this.arrowTouch.values()].flat());
    for (const [k, b] of Object.entries(this.arrowKeys) as [Arrow, HTMLElement][]) b.classList.toggle('on', on.has(k));
  }
  /** The arrows held, on screen or (in arrow mode) on the keyboard: `fwd` 1 forward, -1 back; `turn` 1 right, -1 left. */
  steer(): { fwd: number; turn: number } {
    const on = new Set([...this.arrowTouch.values()].flat()), k = this.keys;
    if (this.arrowMode) {
      if (k.has('KeyW') || k.has('ArrowUp')) on.add('up');
      if (k.has('KeyS') || k.has('ArrowDown')) on.add('down');
      if (k.has('KeyA') || k.has('ArrowLeft')) on.add('left');
      if (k.has('KeyD') || k.has('ArrowRight')) on.add('right');
    }
    return { fwd: (on.has('up') ? 1 : 0) - (on.has('down') ? 1 : 0), turn: (on.has('right') ? 1 : 0) - (on.has('left') ? 1 : 0) };
  }
  private padMove: Vec | null = null;
  private releasePad = () => {};

  private setupWheel(el: HTMLElement) {
    el.addEventListener('pointerdown', e => {
      e.preventDefault(); this.onFirstTouch();
      el.setPointerCapture(e.pointerId);
      el.classList.add('down');
      this.wheel = { id: e.pointerId, x: e.clientX, y: e.clientY, t: performance.now(), mode: 'pending', second: this.bigTapDue > 0 };
      this.bigTapDue = 0;
      const w = this.wheel;
      this.startHold('big', el, () => { if (this.wheel !== w || w.mode !== 'pending') return false; w.mode = this.fighting() ? 'again' : 'tip'; if (w.second) this.ability = this.big; return w.mode === 'tip'; });
    });
    el.addEventListener('pointermove', e => {
      const w = this.wheel;
      if (!w || e.pointerId !== w.id) return;
      const dx = e.clientX - w.x, dy = e.clientY - w.y, d = Math.hypot(dx, dy);
      if (w.mode !== 'move' && d > 14) { w.mode = 'move'; if (w.second) this.ability = this.big; /* (the tap before was one by itself) */ this.endHold(); this.held.strike = false; el.classList.add('steer'); if (!this.bigOnly) this.setAutoRun(false); }
      if (w.mode !== 'move') return;
      const m = 1; // (once it's steering, full speed: a nudge is a run)
      this.wheelMove = { x: dx / (d || 1) * m, z: dy / (d || 1) * m };
      const k = Math.min(d, 26) / (d || 1);
      // The icon stays put; the button tilts towards the thumb and an arc on its rim points the way you're going.
      el.style.setProperty('--tx', (dx * k / 26).toFixed(3)); el.style.setProperty('--ty', (dy * k / 26).toFixed(3));
      el.style.setProperty('--wa', `${Math.atan2(dx, -dy) * 180 / Math.PI}deg`); el.style.setProperty('--wm', String(m));
    });
    const up = (e: PointerEvent) => {
      const w = this.wheel;
      if (!w || e.pointerId !== w.id) return;
      this.endHold();
      if (w.mode === 'move' && this.bigOnly && this.autoRun) this.flick(e.clientX - w.x, e.clientY - w.y, w.t);
      // A tap (not a drag, nor held for its tooltip): Charge (the Archer: Concussive Shot), or out of a fight, with a second soon after, only
      // auto-run on or off (Steve 2026-12-27: a double tap "should not initiate it, even if near a mob").
      if (w.mode === 'pending') {
        if (w.second && this.mayDouble()) this.onDoubleBig();
        else if (this.onBigUse()) { /* (a building, not a Charge) */ }
        else if (!w.second && this.mayDouble()) this.bigTapDue = performance.now() + DOUBLE_TAP;
        else this.ability = this.big;
      }
      this.wheel = null; this.held.strike = false; this.wheelMove = { x: 0, z: 0 };
      el.classList.remove('down', 'steer'); for (const v of ['--tx', '--ty', '--wa', '--wm']) el.style.removeProperty(v);
    };
    el.addEventListener('pointerup', up);
    el.addEventListener('pointercancel', up);
  }

  /** Start a button's hold: after HOLD_MS still down (and `still()` agreeing), its tooltip shows, with a tiny buzz. */
  /** A quick flick while auto-running (the big button the only stick): auto-run off. */
  private flick(dx: number, dy: number, t0: number, now = performance.now()) { if (now - t0 < AUTORUN.flickMs && Math.hypot(dx, dy) >= AUTORUN.flickPx) this.setAutoRun(false); }

  private startHold(name: string, el: HTMLElement, still: () => boolean = () => el.classList.contains('down')) {
    this.endHold();
    this.holdTimer = window.setTimeout(() => {
      this.holdTimer = 0;
      if (!still()) return;
      this.tipShown = true; this.onHold(name, el);
      try { navigator.vibrate?.(8); } catch { /* not supported */ }
    }, HOLD_MS);
  }
  /** End a hold: hide its tooltip. Whether the tooltip had shown (so the lift isn't a tap). */
  private endHold(): boolean {
    if (this.holdTimer) { clearTimeout(this.holdTimer); this.holdTimer = 0; }
    const was = this.tipShown;
    if (was) { this.tipShown = false; this.onHoldEnd(); }
    return was;
  }

  private apart(p: { a: number; b: number }) { const a = this.fingers.get(p.a)!, b = this.fingers.get(p.b)!; return Math.max(1, Math.hypot(a.x - b.x, a.y - b.y)); }
  private endPinch() { const p = this.pinch; this.pinch = null; if (p?.on) this.onPinchEnd(); }

  private stickDown(e: PointerEvent) {
    this.fingers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (this.fingers.size === 2 && !this.pinch && !(this.stickId !== null && (this.move.x || this.move.z) && e.timeStamp - this.tapAt.t > PINCH.walk)) {
      const [a, b] = this.fingers.keys(), p = { a, b }; this.release(); // (neither finger's a tap, a swipe or the stick now)
      this.pinch = { ...p, from: this.apart(p), on: false }; return;
    }
    if (this.stickId !== null || this.fingers.size > 1) return;
    this.onFirstTouch();
    this.stickId = e.pointerId;
    this.origin = { x: e.clientX, y: e.clientY };
    this.tapAt = { x: e.clientX, y: e.clientY, t: e.timeStamp };
    if (this.bigOnly && !this.autoRun) { // (behind him, a drag turns the camera; from above there's nothing to turn)
      if (e.clientY < this.lookAbove()) { this.looking = true; this.lookX = e.clientX; this.lookY = e.clientY; } else this.tapOnly = true;
      return;
    }
    if (this.bigOnly) { this.base.style.left = `${e.clientX}px`; this.base.style.top = `${e.clientY}px`; this.setKnob(0, 0); return; } // (auto-running: a drag anywhere steers, Steve 2026-12-20)
    // (Above him: a swipe turns the camera, no stick.)
    // (Auto-running, a swipe anywhere steers: Steve 2026-12-19, it was too fiddly to hit above his head, then over him.)
    const top = this.arrowMode ? Infinity : this.autoRun ? Math.max(this.lookAbove(), this.lookAboveAuto()) : this.lookAbove();
    if (e.clientY < top) { this.looking = true; this.lookX = e.clientX; this.lookY = e.clientY; return; }
    this.base.style.left = `${e.clientX}px`; this.base.style.top = `${e.clientY}px`;
    this.base.classList.add('on');
    this.setKnob(0, 0);
  }

  private stickMove(e: PointerEvent) {
    const f = this.fingers.get(e.pointerId), p = this.pinch; if (f) { f.x = e.clientX; f.y = e.clientY; }
    if (p && (e.pointerId === p.a || e.pointerId === p.b)) {
      const now = this.apart(p), first = !p.on;
      if (first) { if (Math.abs(now - p.from) < PINCH.px) return; p.on = true; p.from = now; }
      this.onPinch(now / p.from, first); return;
    }
    if (e.pointerId !== this.stickId || this.swiped) return;
    if (this.tapOnly) { this.trySwipe(e); return; } // (only the big button moves you: a swipe's told as soon as it's far enough)
    if (this.looking) {
      this.onLook(-(e.clientX - this.lookX) / innerWidth * LOOK_SWIPE); this.lookX = e.clientX;
      if (this.arrowMode) { this.onPitch(-(e.clientY - this.lookY) / innerHeight * LOOK_SWIPE * 0.6); this.lookY = e.clientY; }
      return;
    }
    const ax = Math.abs(e.clientX - this.tapAt.x), ay = Math.abs(e.clientY - this.tapAt.y);
    if (!this.autoRun && this.fighting() && !this.move.x && !this.move.z && ax >= ay * SWIPE.slope && e.timeStamp - this.tapAt.t < SWIPE.flick) { this.maybe = { x: e.clientX, y: e.clientY }; return; }
    this.push(e.clientX, e.clientY);
  }

  /** In a fight, a touch that's been a swipe changes your target (once a touch). Whether it has. */
  private trySwipe(e: PointerEvent): boolean {
    const dir = this.autoRun || !this.fighting() ? null : swipeOf(e.clientX - this.tapAt.x, e.clientY - this.tapAt.y, e.timeStamp - this.tapAt.t);
    if (dir) { this.cycle = dir; this.swiped = true; }
    return !!dir;
  }

  /** The floating stick, pushed to a place on the screen. */
  private push(x: number, y: number) {
    this.maybe = null;
    let dx = x - this.origin.x, dy = y - this.origin.y;
    const d = Math.hypot(dx, dy);
    // Dragging past the edge pulls the stick along, so you never run out of room.
    if (d > STICK_R) {
      const over = d - STICK_R;
      this.origin.x += dx / d * over; this.origin.y += dy / d * over;
      this.base.style.left = `${this.origin.x}px`; this.base.style.top = `${this.origin.y}px`;
      dx = x - this.origin.x; dy = y - this.origin.y;
    }
    this.setKnob(dx, dy);
    // A small dead zone (a few pixels, so a resting thumb doesn't wander), then full speed: however far you push it,
    // a nudge is a run.
    const mag = Math.hypot(dx, dy) < STICK_DEAD ? 0 : 1;
    if (mag && !this.bigOnly) this.setAutoRun(false); // (pushing takes over, as moving does in WoW; with the big button the only stick, it steers auto-run instead)
    const l = Math.hypot(dx, dy) || 1;
    this.move = { x: dx / l * mag, z: dy / l * mag };
  }

  private stickUp(e: PointerEvent) {
    this.fingers.delete(e.pointerId); if (this.pinch && (e.pointerId === this.pinch.a || e.pointerId === this.pinch.b)) this.endPinch();
    if (e.pointerId !== this.stickId) return;
    if (this.bigOnly && this.autoRun) this.flick(e.clientX - this.tapAt.x, e.clientY - this.tapAt.y, this.tapAt.t, e.timeStamp);
    // A swipe: all in one go by the lift, or a flick where a longer drag would move you.
    if (e.type === 'pointerup' && !this.swiped && !this.looking && (this.tapOnly || this.maybe && e.timeStamp - this.tapAt.t < SWIPE.flick)) this.trySwipe(e);
    // A tap (hardly moved, quickly lifted) on an enemy: target it.
    if (Math.hypot(e.clientX - this.tapAt.x, e.clientY - this.tapAt.y) < 14 && e.timeStamp - this.tapAt.t < 350) {
      let id = this.fighting() ? this.enemyAt(e.clientX, e.clientY) : null;
      if (id === null && !this.npcAt(e.clientX, e.clientY) && !this.fighting()) id = this.enemyAt(e.clientX, e.clientY);
      if (id !== null) this.target = id; // (in a fight an enemy comes before the body or chest beside it)
    }
    this.release();
  }

  private release() {
    this.stickId = null; this.move = { x: 0, z: 0 }; this.looking = false; this.tapOnly = false; this.swiped = false; this.maybe = null;
    this.base.classList.remove('on');
  }

  /** Let go of everything: the stick, a drag on Strike, held buttons and keys (the window lost focus, or the app went
   *  to the background, so no lift or key-up will come). */
  private releaseAll() {
    this.keys.clear(); this.held.strike = false; this.bigTapDue = 0; this.release(); this.fingers.clear(); this.endPinch(); this.setAutoRun(false);
    this.wheel = null; this.holding = null; this.wheelMove = { x: 0, z: 0 }; this.endHold(); this.releasePad(); this.arrowTouch.clear(); this.lightArrows();
    document.querySelectorAll('#buttons .down, #buttons .steer').forEach(el => el.classList.remove('down', 'steer'));
  }

  private setKnob(dx: number, dy: number) { this.knob.style.transform = `translate(${dx}px, ${dy}px)`; }

  /** Whether this tick's move is auto-run's (so main.ts turns it with the camera as it goes). */
  autoMoving = false;
  /** This tick's input. Taps are kept until a tick uses them. */
  read(): Input {
    if (this.maybe && performance.now() - this.tapAt.t >= SWIPE.flick) this.push(this.maybe.x, this.maybe.y); // (held longer than a flick: it's the stick)
    let { x, z } = this.wheel?.mode === 'move' ? this.wheelMove : this.padMove ?? this.move;
    const k = this.keys;
    if (k.size && !this.arrowMode) {
      const kx = (k.has('KeyD') || k.has('ArrowRight') ? 1 : 0) - (k.has('KeyA') || k.has('ArrowLeft') ? 1 : 0);
      const kz = (k.has('KeyS') || k.has('ArrowDown') ? 1 : 0) - (k.has('KeyW') || k.has('ArrowUp') ? 1 : 0);
      if (kx || kz) { const l = Math.hypot(kx, kz); x = kx / l; z = kz / l; this.setAutoRun(false); }
    }
    // Auto-run, with no push of your own: straight up the screen, the way the camera looks.
    this.autoMoving = this.autoRun && x === 0 && z === 0;
    if (this.autoMoving) z = -1;
    if (this.bigTapDue && performance.now() >= this.bigTapDue) { this.bigTapDue = 0; this.ability ??= this.big; }
    const held = this.holding && performance.now() - this.holding.from >= HOLD_MS ? this.holding.id : null; // (a tap a little long casts once: Steve 2026-12-26)
    const again = held ?? (this.wheel?.mode === 'again' ? this.big : null);
    if (!this.ability && again && this.canGo(again)) this.ability = again; // (held: again as soon as it's ready)
    const input: Input = {
      move: { x, z },
      strike: this.pressed.strike,
      ability: this.ability,
      swap: this.pressed.style,
      target: this.target,
      ...(this.cycle ? { cycle: this.cycle } : {}),
    };
    this.pressed.style = this.pressed.strike = false; this.ability = null; this.target = null; this.cycle = null;
    return input;
  }
}
