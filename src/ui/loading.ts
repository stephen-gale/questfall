// The loading screen (Steve 2026-12-25: "a slow moving image of zones ... like the netflix profile selector screen"): the place
// you're bound for, its picture drifting slowly by, its name in the corner as small as a photograph's credit, and "Loading" over a bar in the middle;
// then it dissolves into the game. Its elements and first picture are index.html's own, up before any of the game's code is in
// (`laststand-place`: the place the character was last in; nothing kept yet: Stormwind). It moves only by `transform` and
// `opacity`, which the phone goes on drawing while the game's busy laying a zone out (a bar grown by its width stood still).
// The pictures: public/vistas/, taken in the game by scripts/vistas.cjs.
import { asset } from './asset';

const KEY = 'laststand-place';
const box = () => document.getElementById('loading')!;
const pic = () => box().querySelector('img')!;
const fill = () => box().querySelector<HTMLElement>('i')!;
const src = (place: string) => asset(`vistas/${place}.webp`);
/** Seconds the last picture takes to dissolve, once what's behind it is ready (index.html, `#loading`). */
const FADE = 900;
let far = 0.12, off = 0; // (how far the bar is: index.html has sent it that far)

/** The bar on to `to` (0 to 1) over `secs`, never back. */
export function loadBar(to: number, secs: number) {
  if (to <= far) return;
  far = to;
  const el = fill();
  el.style.transition = `transform ${secs}s cubic-bezier(.2, .6, .4, 1)`; el.style.transform = `scaleX(${to})`;
}

/** Where the character is, kept for the next time the game opens (index.html reads it before anything else). */
export function keepPlace(place: string, name: string) {
  try { localStorage.setItem(KEY, JSON.stringify({ place, name, src: src(place) })); } catch { /* storage unavailable */ }
}

/** Whether it's up (not dissolving). */
export const loadingUp = () => !box().hidden && !box().classList.contains('off');

/** The loading screen up, on this place. Already up on it: left as it is, its picture drifting on. */
export function showLoading(place: string, name: string, creep = true) {
  const el = box(), img = pic(), up = loadingUp();
  clearTimeout(off);
  el.querySelector('span')!.textContent = name;
  if (!up) {
    far = 0; const i = fill(); i.style.transition = 'none'; i.style.transform = 'scaleX(0)';
    el.hidden = false; el.classList.remove('off'); void i.offsetWidth;
  }
  if (el.dataset.place !== place || !img.getAttribute('src')) {
    el.dataset.place = place;
    img.classList.remove('in'); img.onload = () => img.classList.add('in'); img.src = src(place);
  }
  if (!up) { img.style.animation = 'none'; void img.offsetWidth; img.style.animation = ''; }
  if (creep) loadBar(0.94, 6); // (how long it'll take isn't known: quickly most of the way, then creeping on; not if there's a count to go by)
}

/** What's behind it is ready: it dissolves. */
export function hideLoading() {
  const el = box();
  if (el.hidden || el.classList.contains('off')) return;
  loadBar(1, 0.25); el.classList.add('off');
  off = window.setTimeout(() => { el.hidden = true; far = 0; }, FADE + 100);
}

/** A place's picture fetched ahead (the Hearthstone's being cast, a dungeon's looked at), so it's there at once. */
const asked = new Set<string>();
export function fetchPicture(place: string) {
  if (asked.has(place)) return;
  asked.add(place); new Image().src = src(place);
}
