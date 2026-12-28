/** A row of an enemy's debuffs (under its nameplate, and in your target's frame). Each darkens round from the top as its time
 *  runs out, and its last moments are one animation, over just as the debuff is: it grows, shakes, drops and fades (Steve
 *  2026-12-28: "so players know to re apply if they wish"; "as the animation finishes the debuff goes"). An icon is kept for
 *  as long as its debuff is on, so nothing starts it again. */

/** How long the ending takes (s): it starts this long before the debuff ends. */
export const ENDING = 1.2;
/** How far into its ending a debuff with `left` seconds to go is (ms), or null before then. */
export const endingAt = (left: number) => left < ENDING ? (ENDING - Math.max(0, left)) * 1000 : null;
const turn = (deg: number, scale: number, offset: number) => ({ transform: `rotate(${deg}deg) scale(${scale})`, opacity: 1, offset });
const frames = (big: number): Keyframe[] => [
  turn(0, 1, 0), turn(0, big, 0.12), ...[-14, 14, -14, 14, -10, 6].map((deg, k) => turn(deg, big, 0.18 + k * 0.075)), { ...turn(0, big, 0.64), easing: 'ease-in' },
  { transform: `translateY(20px) scale(${big})`, opacity: 0, offset: 1 },
];

/** A button whose counted blows are nearly spent: the same grow and shake, once for each blow (Steve 2026-12-28: "make the
 *  button shake like the running out debuffs"). Laid over wherever the button's own transform puts it. */
export function runningOut(b: HTMLElement) {
  for (const a of b.getAnimations()) if (a.id === 'runningOut') a.cancel();
  b.animate([0, -9, 9, -9, 9, 0].map((deg, k) => ({ transform: `rotate(${deg}deg) scale(${k % 5 ? 1.12 : 1})` })), { duration: 380, composite: 'add', id: 'runningOut' });
}

export interface Debuffed { id: string; /** its icon's picture */ src: string; /** how many times over it's on */ deep: number; left: number; whole: number }

/** The shade goes round in steps, and is written only as one's reached, so a pack's costs nothing to draw. */
const SPENT = 24;
interface Icon { el: HTMLElement; img: HTMLImageElement; shade: HTMLElement; count: HTMLElement; src: string; deep: number; gone: number; ending: Animation | null }

export class DebuffRow {
  private who = 0;
  private icons = new Map<string, Icon>();
  /** `big`: how much an icon grows as it ends. */
  constructor(private el: HTMLElement, private big: number) {}

  /** Whether any is in its last moments. */
  get ending() { for (const o of this.icons.values()) if (o.ending) return true; return false; }

  /** Empties it at once: nobody's row now. */
  clear() { if (this.who || this.icons.size) { this.who = 0; this.icons.clear(); this.el.replaceChildren(); } }

  /** Enemy `who`'s debuffs, in the order they went on. */
  show(who: number, on: readonly Debuffed[]) {
    if (who !== this.who) { this.clear(); this.who = who; }
    for (const [id, o] of this.icons) if (!on.some(d => d.id === id)) { this.icons.delete(id); o.el.remove(); }
    on.forEach((d, k) => {
      let o = this.icons.get(d.id);
      if (!o) {
        const el = document.createElement('span'); el.className = 'deb';
        const img = document.createElement('img'), shade = document.createElement('i'), count = document.createElement('b');
        img.alt = ''; el.append(img, shade, count);
        const next = on.slice(k + 1).map(n => this.icons.get(n.id)).find(n => n);
        this.el.insertBefore(el, next?.el ?? null);
        this.icons.set(d.id, o = { el, img, shade, count, src: '', deep: 1, gone: -1, ending: null });
      }
      if (o.src !== d.src) o.img.src = o.src = d.src;
      if (o.deep !== d.deep) { o.deep = d.deep; o.count.textContent = d.deep > 1 ? String(d.deep) : ''; }
      const gone = Math.round((1 - d.left / d.whole) * SPENT), at = endingAt(d.left);
      if (o.gone !== gone) { o.gone = gone; o.shade.style.setProperty('--gone', `${gone / SPENT}turn`); }
      // (kept to the game's own time, so a blow's hit-stop or a pause holds it too; laid again, it's as it was)
      if (at !== null && !o.ending) { o.ending = o.el.animate(frames(this.big), { duration: ENDING * 1000, fill: 'both', id: 'ending' }); o.ending.pause(); }
      else if (at === null && o.ending) { o.ending.cancel(); o.ending = null; }
      if (o.ending && at !== null) o.ending.currentTime = at;
      o.el.classList.toggle('ending', !!o.ending);
    });
  }
}
