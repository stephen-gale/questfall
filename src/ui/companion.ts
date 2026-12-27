// The companion out with you (src/engine/companions.ts): its looks, and its own way of following, which is only for
// show, so it's worked out here and not in the engine. It trots along the very track you ran (so it never cuts through a
// wall), a little way behind; while you stand it potters about you; when something good happens it hops.
import * as THREE from 'three';
import type { CompanionId } from '../engine/companions';
import { obstaclesNear, standable, zone } from '../engine/world';
import type { State } from '../engine/types';
import { loop, freeFigure, makeFigure, ready, request, type Figure, type ModelKey } from './models';
import { asset } from './asset';
import { sunk, wetAt } from './terrain';

/** How a companion is drawn: whose model, how tall (m), its clips for standing and going, how quick its feet go at a
 *  trot; `head`: how much bigger its head is than the grown one's (young things have big heads); `up`: a flier's height off
 *  the ground, m; `fangless`: the big cat without its sabre fangs, for a house cat. */
export interface CompanionLook { model: ModelKey; tall: number; idle: string; run: string; pace: number; head?: number; up?: number; fangless?: true }
const BEAST = { idle: 'Idle', run: 'Gallop', pace: 1 }, TROT = { idle: 'Idle', run: 'Run', pace: 1.4 }, FOLK = { idle: 'Idle', run: 'Running_A', pace: 1.4 }, FLIER = { idle: 'Idle', run: 'Fly', pace: 1.2 };
const WHELP = { ...TROT, tall: 0.95, head: 1.25 }, HATCHLING = { ...TROT, tall: 0.95 };
export const COMPANION_LOOK: Record<CompanionId, CompanionLook> = {
  bombaycat: { model: 'panther', fangless: true, tall: 0.62, head: 1.35, ...BEAST },
  treefrog: { model: 'frog', tall: 0.45, idle: 'Frog_Idle', run: 'Frog_Jump', pace: 1.4 },
  crimsonsnake: { model: 'pet_crimsonsnake', tall: 0.4, idle: 'Adder_Idle', run: 'Adder_Slither', pace: 1.4 },
  dunmoroghcub: { model: 'pet_dunmoroghcub', tall: 0.7, head: 1.35, ...BEAST },
  mulgorehatchling: { model: 'pet_mulgorehatchling', tall: 0.85, head: 1.35, ...TROT },
  durotarscorpion: { model: 'pet_durotarscorpion', tall: 0.55, idle: 'Scorpid_Idle', run: 'Scorpid_Walk', pace: 1.5 },
  hornedowl: { model: 'pet_hornedowl', tall: 0.75, up: 0.8, ...FLIER },
  tirisfalbatling: { model: 'bat', tall: 0.6, head: 1.2, up: 0.8, ...FLIER },
  sproutling: { model: 'pet_sproutling', tall: 0.85, head: 1.15, ...FOLK },
  mechanopeep: { model: 'gnomestrider', tall: 0.85, ...TROT },
  crimsonwhelp: { model: 'whelp', ...WHELP },
  emeraldwhelp: { model: 'emeraldwhelp', ...WHELP },
  azurewhelp: { model: 'azurewhelp', ...WHELP },
  darkwhelp: { model: 'blackwhelp', ...WHELP },
  razormaw: { model: 'pet_razormaw', ...HATCHLING },
  leaping: { model: 'pet_leaping', ...HATCHLING },
  deviate: { model: 'pet_deviate', ...HATCHLING },
  darting: { model: 'pet_darting', ...HATCHLING },
  razzashi: { model: 'pet_razzashi', ...HATCHLING },
  ravasaur: { model: 'pet_ravasaur', ...HATCHLING },
  gundrak: { model: 'pet_gundrak', ...HATCHLING },
  worgpup: { model: 'pet_worgpup', tall: 0.7, head: 1.35, ...BEAST },
  smoulderweb: { model: 'pet_smoulderweb', tall: 0.45, idle: 'Spider_Idle', run: 'Spider_Walk', pace: 1.6 },
  spritedarter: { model: 'faerie', tall: 0.7, head: 1.2, up: 0.7, ...FLIER },
  oozeling: { model: 'baby_oozeling', tall: 0.42, idle: 'Idle', run: 'Walk', pace: 1.6 },
  smoky: { model: 'pet_smoky', tall: 0.75, idle: 'Idle', run: 'Run', pace: 1.4 },
  crashin: { model: 'gnometank', tall: 0.7, idle: 'Idle', run: 'Run', pace: 1.4 },
  sewerrat: { model: 'rat', tall: 0.45, idle: 'Rat_Idle', run: 'Rat_Run', pace: 1.3 },
  strandcrawler: { model: 'pet_strandcrawler', tall: 0.4, idle: 'Idle', run: 'Run', pace: 1.5 },
  crawdad: { model: 'makrura', tall: 0.7, head: 1.15, ...FOLK },
  toothy: { model: 'baby_toothy', tall: 0.5, ...TROT },
  cobra: { model: 'pet_cobra', tall: 0.95, idle: 'Serpent_Idle', run: 'Serpent_Slither', pace: 1.4 },
  frostling: { model: 'iceelemental', tall: 0.85, head: 1.15, ...FOLK },
  protowhelp: { model: 'pet_protowhelp', tall: 0.9, head: 1.3, ...TROT },
  murky: { model: 'pet_murky', tall: 0.85, head: 1.25, ...FOLK },
  hippogryph: { model: 'pet_hippogryph', tall: 0.95, head: 1.3, ...TROT },
  gryphon: { model: 'gryphon', tall: 0.9, head: 1.3, ...TROT },
  blizzardbear: { model: 'baby_cub', tall: 0.8, idle: 'Sit', run: 'Gallop', pace: 1 },
  bananas: { model: 'baby_bananas', tall: 0.85, idle: 'Knuckles', run: 'Running_A', pace: 1.4 },
  windridercub: { model: 'pet_windridercub', tall: 0.9, head: 1.3, ...TROT },
  goldenpig: { model: 'baby_pig', tall: 0.65, ...BEAST },
  corehound: { model: 'baby_corepup', tall: 0.75, ...BEAST },
  spectraltiger: { model: 'pet_spectraltiger', tall: 0.65, head: 1.35, ...BEAST },
  frosty: { model: 'baby_frosty', ...TROT, tall: 1.15 },
  netherwhelp: { model: 'netherwhelp', ...WHELP },
};
/** Its picture, for the Collections screen and the market (scripts/companion_icons.py). */
export const companionIcon = (id: CompanionId) => `<img class="paint" src="${asset(`companions/${id}.webp`)}" alt="" draggable="false">`;

/** A companion's figure at its own size, its young head on it. `after` is called each frame once its clips have moved it. */
export function companionFigure(id: CompanionId): { fig: Figure; after: () => void } {
  const L = COMPANION_LOOK[id], fig = makeFigure(L.model, L.tall), heads: [THREE.Object3D, THREE.Vector3][] = [];
  if (L.head) fig.body.traverse(o => { if ((o as THREE.Bone).isBone && /^head$/i.test(o.name)) heads.push([o, o.scale.clone().multiplyScalar(L.head!)]); });
  if (L.fangless) fig.body.traverse(o => { // (the fangs hang at the front of the big cat's claws-and-teeth mesh: x, y, z in its own space)
    const m = o as THREE.Mesh; if (!m.isMesh || !m.name.startsWith('bigcat_bits')) return;
    const g = m.geometry = m.geometry.clone(), at = g.getAttribute('position'), ix = g.index!, keep: number[] = [];
    for (let i = 0; i < ix.count; i += 3) { const a = ix.getX(i), y = at.getY(a), z = at.getZ(a); if (!(y > 0 && y < 0.31 && z > 0.6 && z < 0.85)) keep.push(a, ix.getX(i + 1), ix.getX(i + 2)); }
    g.setIndex(keep);
  });
  return { fig, after: () => { for (const [o, k] of heads) o.scale.copy(k); } }; // (set again each frame: some clips key it)
}

/** How it follows: m behind you at a run and on the horse; how much faster than you it can go to catch up; further off
 *  than `lost` it's simply at your side; pottering: s you must stand first, s between goes, how far from you, how fast. */
const FOLLOW = { gap: 1.7, ridden: 2.8, catch: 1.35, lost: 22, step: 0.4, calm: 3, rest: [2.5, 6] as const, near: [1.1, 2.4] as const, stroll: 1.6, turn: 9 };
const HOP = { n: 3, t: 0.34, high: 0.38 };

export class Companion {
  private one: { id: CompanionId; fig: Figure; after: () => void; shadow: THREE.Mesh } | null = null;
  private pos = new THREE.Vector2(); private face = 0; private going = 0;
  private you = new THREE.Vector2(); private track: THREE.Vector2[] = [];
  private still = 0; private rest = 0; private goal: THREE.Vector2 | null = null;
  private hopT = Infinity; private placed = false; private world = NaN;
  constructor(private scene: THREE.Scene, private blob: (r: number) => THREE.Mesh) {}

  /** Something good has happened: it hops about. */
  cheer() { this.hopT = 0; }
  /** Where it is now, while it's out (for its arrival's sparkle). */
  get at() { return this.one && this.placed ? this.pos : null; }

  /** `px`, `pz`: you, as drawn. */
  update(id: CompanionId | null, s: State, px: number, pz: number, dt: number) {
    const p = s.player;
    if (this.one && this.one.id !== id) { this.scene.remove(this.one.fig.root, this.one.shadow); freeFigure(this.one.fig.root); this.one = null; this.placed = false; }
    if (!id) return;
    if (!this.one) {
      const m = COMPANION_LOOK[id].model;
      if (!ready(m)) { void request([m]); return; }
      const { fig, after } = companionFigure(id);
      this.one = { id, fig, after, shadow: this.blob(COMPANION_LOOK[id].tall * 0.42) };
      this.scene.add(fig.root);
    }
    const o = this.one, L = COMPANION_LOOK[id], shown = !p.flight && s.phase !== 'ghost'; // (left behind in the air, and by a ghost)
    o.fig.root.visible = o.shadow.visible = shown;
    if (!shown) { this.placed = false; return; }
    const off = Math.hypot(px - this.pos.x, pz - this.pos.y);
    if (!this.placed || this.world !== s.worldSeed || off > FOLLOW.lost) this.beside(s, px, pz);
    const x0 = this.pos.x, z0 = this.pos.y, speed = dt > 0 ? Math.hypot(px - this.you.x, pz - this.you.y) / dt : 0; // (as drawn: a charge or a leap counts)
    this.you.set(px, pz);
    if (speed > 0.6) { // Following: along your track.
      if (this.goal || !this.track.length) { this.goal = null; this.track = [new THREE.Vector2(px, pz)]; }
      this.still = 0;
      const last = this.track[this.track.length - 1];
      if (Math.hypot(px - last.x, pz - last.y) > FOLLOW.step) this.track.push(new THREE.Vector2(px, pz));
    } else this.still += dt;
    if (!this.goal) {
      let left = this.track.length ? Math.hypot(this.track[0].x - this.pos.x, this.track[0].y - this.pos.y) : 0;
      for (let k = 1; k < this.track.length; k++) left += this.track[k].distanceTo(this.track[k - 1]);
      const gap = p.mounted ? FOLLOW.ridden : FOLLOW.gap, over = left - gap;
      this.walk(Math.max(0, Math.min(over, Math.min(over * 8, Math.max(speed, 6) * FOLLOW.catch) * dt)));
    }
    if (this.still > FOLLOW.calm && s.phase === 'fight') this.potter(s, px, pz, dt);
    // Its feet, and the way it faces: where it's going, or, sat still, at you.
    const dx = this.pos.x - x0, dz = this.pos.y - z0, v = Math.hypot(dx, dz) / Math.max(dt, 1e-4);
    this.going += (v - this.going) * (1 - Math.exp(-dt * 12));
    const to = v > 0.3 ? Math.atan2(dx, dz) : Math.atan2(px - this.pos.x, pz - this.pos.y), d = Math.atan2(Math.sin(to - this.face), Math.cos(to - this.face));
    this.face += d * (1 - Math.exp(-dt * (v > 0.3 ? FOLLOW.turn : 3)));
    if (this.going > 0.4) loop(o.fig, L.run, 0.15, L.pace * Math.max(0.55, Math.min(1.5, this.going / 6))); else loop(o.fig, L.idle, 0.2);
    this.hopT += dt;
    const hop = this.hopT < HOP.n * HOP.t ? Math.abs(Math.sin(this.hopT / HOP.t * Math.PI)) * HOP.high : 0;
    const wet = L.up ? 0 : wetAt(this.pos.x, this.pos.y); o.shadow.visible = wet < 0.04; // (one on the wing keeps over the water)
    o.fig.root.position.set(this.pos.x, (L.up ?? 0) + hop - (wet && sunk(this.pos.x, this.pos.y, L.tall)), this.pos.y); o.fig.root.rotation.y = this.face;
    o.shadow.position.set(this.pos.x, 0.06, this.pos.y);
    o.fig.mixer.update(dt); o.after();
  }

  /** At your side at once: behind you, or wherever by you there's room. */
  private beside(s: State, px: number, pz: number) {
    const a0 = s.player.facing + Math.PI;
    let at = new THREE.Vector2(px, pz);
    for (let k = 0; k < 8; k++) { const a = a0 + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 0.8, q = new THREE.Vector2(px + Math.sin(a) * FOLLOW.gap, pz + Math.cos(a) * FOLLOW.gap); if (this.free(s, q)) { at = q; break; } }
    this.pos.copy(at); this.track = []; this.goal = null; this.going = 0; this.placed = true; this.world = s.worldSeed; this.face = s.player.facing; this.rest = 1;
  }
  /** So many m along your track. */
  private walk(m: number) {
    while (m > 0 && this.track.length) {
      const t = this.track[0], d = this.pos.distanceTo(t);
      if (d > m) { this.pos.lerp(t, m / d); return; }
      this.pos.copy(t); this.track.shift(); m -= d;
    }
  }
  /** You're standing about: now and then it goes to look at something close by. */
  private potter(s: State, px: number, pz: number, dt: number) {
    if (this.goal && this.going >= 0) {
      const d = this.pos.distanceTo(this.goal), m = FOLLOW.stroll * dt;
      if (d > m) { this.pos.lerp(this.goal, m / d); return; }
      if (d > 0) { this.pos.copy(this.goal); this.rest = FOLLOW.rest[0] + Math.random() * (FOLLOW.rest[1] - FOLLOW.rest[0]); }
    }
    if ((this.rest -= dt) > 0) return;
    const a = Math.random() * Math.PI * 2, r = FOLLOW.near[0] + Math.random() * (FOLLOW.near[1] - FOLLOW.near[0]), q = new THREE.Vector2(px + Math.sin(a) * r, pz + Math.cos(a) * r);
    // (Only where it can walk straight to, and not through you.)
    for (let k = 1; k <= 6; k++) { const m = this.pos.clone().lerp(q, k / 6); if (!this.free(s, m) || Math.hypot(m.x - px, m.y - pz) < 0.7) { this.rest = 0.5; return; } }
    this.goal = q;
  }
  private free(s: State, q: THREE.Vector2) {
    return standable(zone(s.worldSeed), { x: q.x, z: q.y }) && obstaclesNear(s.worldSeed, q.x, q.y).every(b => Math.hypot(b.x - q.x, b.z - q.y) > b.r + 0.3);
  }
}
