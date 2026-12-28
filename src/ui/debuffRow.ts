/** A row of an enemy's debuffs (under its nameplate, and in your target's frame). Each darkens round from the top as its time
 *  runs out; about to end it grows and shakes, and as it ends it drops and fades (Steve 2026-12-28: "so players know to re
 *  apply if they wish"; `.deb`, style.css). An icon is kept for as long as its debuff is on, so nothing starts its shake again. */

/** When a debuff is about to end (seconds left): this share of its whole time, but never less or more than these. */
export const EXPIRING = { share: 0.4, least: 1, most: 4 };
export const expiring = ({ left, whole }: { left: number; whole: number }) =>
  left > 0 && left <= Math.max(EXPIRING.least, Math.min(EXPIRING.most, whole * EXPIRING.share));

export interface Debuffed { id: string; /** its icon's picture */ src: string; /** how many times over it's on */ deep: number; left: number; whole: number }

/** The shade goes round in steps, and is written only as one's reached, so a pack's costs nothing to draw. */
const SPENT = 24;
interface Icon { el: HTMLElement; img: HTMLImageElement; shade: HTMLElement; count: HTMLElement; src: string; deep: number; gone: number; due: boolean }

export class DebuffRow {
  private who = 0;
  private icons = new Map<string, Icon>();
  constructor(private el: HTMLElement) {}

  /** Empties it at once: nobody's row now. */
  clear() { if (this.who || this.icons.size) { this.who = 0; this.icons.clear(); this.el.replaceChildren(); } }

  /** Enemy `who`'s debuffs, in the order they went on. `lifted`: one that's still on but not to be shown just now (popping up
   *  over the enemy, laid afresh), which goes without dropping. */
  show(who: number, on: readonly Debuffed[], lifted: (id: string) => boolean = () => false) {
    if (who !== this.who) { this.clear(); this.who = who; }
    for (const [id, o] of this.icons) if (!on.some(d => d.id === id)) {
      this.icons.delete(id);
      if (lifted(id)) o.el.remove();
      else { o.el.classList.add('out'); o.el.addEventListener('animationend', () => o.el.remove()); }
    }
    on.forEach((d, k) => {
      let o = this.icons.get(d.id);
      if (!o) {
        const el = document.createElement('span'); el.className = 'deb';
        const img = document.createElement('img'), shade = document.createElement('i'), count = document.createElement('b');
        img.alt = ''; el.append(img, shade, count);
        const next = on.slice(k + 1).map(n => this.icons.get(n.id)).find(n => n);
        this.el.insertBefore(el, next?.el ?? null);
        this.icons.set(d.id, o = { el, img, shade, count, src: '', deep: 1, gone: -1, due: false });
      }
      if (o.src !== d.src) o.img.src = o.src = d.src;
      if (o.deep !== d.deep) { o.deep = d.deep; o.count.textContent = d.deep > 1 ? String(d.deep) : ''; }
      const gone = Math.round((1 - d.left / d.whole) * SPENT), due = expiring(d);
      if (o.gone !== gone) { o.gone = gone; o.shade.style.setProperty('--gone', `${gone / SPENT}turn`); }
      if (o.due !== due) { o.due = due; o.el.classList.toggle('due', due); }
    });
  }
}
