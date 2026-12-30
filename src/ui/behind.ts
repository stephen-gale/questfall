// Seeing whoever's (or whatever treasure chest is) behind something (Steve, 2026-12-26: the old fuzzy cut "makes trees look like they are chopped in half";
// "Just do glass"). Nothing is ever cut: whatever stands between the camera and him, or a mob by him, turns to glass whole,
// and turns back once it's clear. Of a tree only the trunk and boughs are left as glass: its leaves go altogether (Steve,
// 2026-12-28: as glass "looks like the screen is buzzing"; which they are: crowns.ts).

/** `glass`: how much is left of what's turned (0 to 1), `house` of what's built, `crown` of what rises right up to the camera.
 *  `leaves`: a tree's leaves are quite gone by the time this much of it is left.
 *  (Steve 2026-12-26 tried 0.55, 0.6 and 0.45, and went back.) `near`: how near that is (m). `ease`: how fast it turns (a second). `head`: what's no taller than this (m) hides nobody.
 *  `small`: what's built and no bigger than this (m: high, across) he walks behind, whole: a quest board, a well, a cart (Steve
 *  2026-12-26: "go behind small points of interest like the bounty board, not make it invisible"). `reach`: a mob this near (m) is
 *  kept in sight, `fight` one that's fighting him, `chest` a treasure chest. */
export const BEHIND = { glass: 0.3, house: 0.38, crown: 0.2, leaves: 0.35, near: 26, ease: 9, head: 2.2, small: [3.8, 4.5], reach: 9, fight: 13, chest: 18 };

/** One piece of scenery turning to glass, shared by every part of it: `a` how much of it is left, `to` where that's going; `tall` and
 *  `wide`: the piece's own size (m); `bits`: a village's houses, each turning by itself (apart.ts). */
export interface Glass { a: number; to: number; tall: number; wide: number; bits?: Glass[] }

/** A place that's to be seen. */
export interface Seen { x: number; y: number; z: number }
