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
 *  the ground, m; `shade: 0`: made of light, so it casts none. */
export interface CompanionLook { model: ModelKey; tall: number; idle: string; run: string; pace: number; head?: number; up?: number; shade?: 0 }
const BEAST = { idle: 'Idle', run: 'Gallop', pace: 1 }, TROT = { idle: 'Idle', run: 'Run', pace: 1.4 }, FOLK = { idle: 'Idle', run: 'Running_A', pace: 1.4 }, FLIER = { idle: 'Idle', run: 'Fly', pace: 1.2 };
const WHELP = { ...TROT, tall: 0.95, head: 1.25 }, HATCHLING = { ...TROT, tall: 0.95 };
export const COMPANION_LOOK: Record<CompanionId, CompanionLook> = {
  bombaycat: { model: 'pet_bombaycat', ...TROT, tall: 0.6 },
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
  toothy: { model: 'pet_toothy', ...TROT, tall: 0.36 },
  cobra: { model: 'pet_cobra', tall: 0.95, idle: 'Serpent_Idle', run: 'Serpent_Slither', pace: 1.4 },
  frostling: { model: 'iceelemental', tall: 0.85, head: 1.15, ...FOLK },
  protowhelp: { model: 'pet_protowhelp', tall: 0.9, head: 1.3, ...TROT },
  murky: { model: 'pet_murky', tall: 0.85, head: 1.25, ...FOLK },
  hippogryph: { model: 'pet_hippogryph', tall: 0.95, head: 1.3, ...TROT },
  gryphon: { model: 'gryphon', tall: 0.9, head: 1.3, ...TROT },
  blizzardbear: { model: 'baby_cub', tall: 0.8, idle: 'Sit', run: 'Gallop', pace: 1 },
  bananas: { model: 'baby_bananas', tall: 0.85, idle: 'Knuckles', run: 'Running_A', pace: 1.4 },
  windridercub: { model: 'pet_windridercub', tall: 0.9, head: 1.3, ...TROT },
  goldenpig: { model: 'pet_goldenpig', ...TROT, tall: 0.65 },
  corehound: { model: 'baby_corepup', tall: 0.75, ...BEAST },
  spectraltiger: { model: 'pet_spectraltiger', tall: 0.65, head: 1.35, ...BEAST },
  frosty: { model: 'baby_frosty', ...TROT, tall: 1.15 },
  netherwhelp: { model: 'netherwhelp', ...WHELP },
  // (bodies of their own, each after WoW's model: scripts/companions/)
  silvertabby: { model: 'comp_cat', ...TROT, tall: 0.6 },
  orangetabby: { model: 'pet_orangetabby', ...TROT, tall: 0.6 },
  blacktabby: { model: 'pet_blacktabby', ...TROT, tall: 0.6 },
  whitekitten: { model: 'pet_whitekitten', ...TROT, tall: 0.52 },
  cornishrex: { model: 'pet_cornishrex', ...TROT, tall: 0.6 },
  siamese: { model: 'pet_siamese', ...TROT, tall: 0.6 },
  calicocat: { model: 'pet_calicocat', ...TROT, tall: 0.6 },
  jadetiger: { model: 'comp_tigercub', ...TROT, tall: 0.5 },
  onyxpanther: { model: 'pet_onyxpanther', ...TROT, tall: 0.5 },
  zipaotiger: { model: 'pet_zipaotiger', ...TROT, tall: 0.5 },
  pandacub: { model: 'comp_panda', ...TROT, tall: 0.65 },
  poley: { model: 'pet_poley', ...TROT, tall: 0.65 },
  perkypug: { model: 'comp_pug', ...TROT, tall: 0.65 },
  brownrabbit: { model: 'comp_rabbit', ...TROT, tall: 0.55 },
  snowshoerabbit: { model: 'pet_snowshoerabbit', ...TROT, tall: 0.55 },
  springrabbit: { model: 'pet_springrabbit', ...TROT, tall: 0.55 },
  prairiedog: { model: 'comp_prairiedog', ...TROT, tall: 0.6 },
  stinker: { model: 'comp_skunk', ...TROT, tall: 0.75 },
  wolpertinger: { model: 'comp_wolpertinger', ...TROT, tall: 0.75 },
  elwynnlamb: { model: 'comp_lamb', ...TROT, tall: 0.8 },
  littlefawn: { model: 'comp_fawn', ...TROT, tall: 1 },
  reindeer: { model: 'comp_reindeer', ...TROT, tall: 1.15 },
  mrwiggles: { model: 'comp_pig', ...TROT, tall: 0.65 },
  silverpig: { model: 'pet_silverpig', ...TROT, tall: 0.65 },
  lucky: { model: 'pet_lucky', ...TROT, tall: 0.65 },
  peanut: { model: 'comp_elephant', ...TROT, tall: 0.85 },
  pachyderm: { model: 'pet_pachyderm', ...TROT, tall: 0.85 },
  zergling: { model: 'comp_zergling', ...TROT, tall: 0.75 },
  hawkowl: { model: 'comp_hawkowl', ...TROT, tall: 0.8, up: 0.45 },
  westfallchicken: { model: 'comp_chicken', ...TROT, tall: 0.65 },
  anconachicken: { model: 'pet_anconachicken', ...TROT, tall: 0.65 },
  plumpturkey: { model: 'comp_turkey', ...TROT, tall: 0.7 },
  egbert: { model: 'comp_egbert', ...TROT, tall: 0.7 },
  pengu: { model: 'comp_penguin', ...TROT, tall: 0.65 },
  mrchilly: { model: 'pet_mrchilly', ...TROT, tall: 0.65 },
  greenwingmacaw: { model: 'pet_greenwingmacaw', ...TROT, tall: 0.55, up: 0.75 },
  hyacinthmacaw: { model: 'comp_parrot', ...TROT, tall: 0.55, up: 0.75 },
  bloodparrot: { model: 'pet_bloodparrot', ...TROT, tall: 0.55, up: 0.75 },
  cockatiel: { model: 'pet_cockatiel', ...TROT, tall: 0.5, up: 0.75 },
  senegal: { model: 'pet_senegal', ...TROT, tall: 0.5, up: 0.75 },
  miniwing: { model: 'pet_miniwing', ...TROT, tall: 0.55, up: 0.75 },
  tickbird: { model: 'comp_tickbird', ...TROT, tall: 0.6, up: 0.5 },
  whitetickbird: { model: 'pet_whitetickbird', ...TROT, tall: 0.6, up: 0.5 },
  goldendragonhawk: { model: 'pet_goldendragonhawk', ...TROT, tall: 0.9, up: 0.35 },
  reddragonhawk: { model: 'pet_reddragonhawk', ...TROT, tall: 0.9, up: 0.35 },
  silverdragonhawk: { model: 'pet_silverdragonhawk', ...TROT, tall: 0.9, up: 0.35 },
  bluedragonhawk: { model: 'comp_dragonhawk', ...TROT, tall: 0.9, up: 0.35 },
  phoenix: { model: 'comp_phoenix', ...TROT, tall: 0.85, up: 0.4 },
  bluemoth: { model: 'comp_moth', ...TROT, tall: 0.5, up: 0.6 },
  whitemoth: { model: 'pet_whitemoth', ...TROT, tall: 0.5, up: 0.6 },
  yellowmoth: { model: 'pet_yellowmoth', ...TROT, tall: 0.5, up: 0.6 },
  redmoth: { model: 'pet_redmoth', ...TROT, tall: 0.5, up: 0.6 },
  firefly: { model: 'comp_firefly', ...TROT, tall: 0.5, up: 0.6 },
  vampiricbatling: { model: 'comp_batling', ...TROT, tall: 0.6, up: 0.5 },
  sporebat: { model: 'comp_sporebat', ...TROT, tall: 0.9, up: 0.45 },
  netherray: { model: 'comp_netherray', ...TROT, tall: 0.6, up: 0.6 },
  onyxianwhelpling: { model: 'comp_onyxian', ...TROT, tall: 0.9, up: 0.5 },
  tinygreendragon: { model: 'comp_easterndragon', ...TROT, tall: 0.9, up: 0.35 },
  tinyreddragon: { model: 'pet_tinyreddragon', ...TROT, tall: 0.9, up: 0.35 },
  essence: { model: 'pet_essence', ...TROT, tall: 0.9, up: 0.35 },
  spirit: { model: 'pet_spirit', ...TROT, tall: 0.9, up: 0.35 },
  celestialdragon: { model: 'comp_celestial', ...TROT, tall: 0.9, up: 0.4 },
  manawyrmling: { model: 'comp_wyrm', ...TROT, tall: 0.4, up: 0.6 },
  shimmeringwyrmling: { model: 'pet_shimmeringwyrmling', ...TROT, tall: 0.4, up: 0.6 },
  obsidian: { model: 'pet_obsidian', ...HATCHLING },
  blackkingsnake: { model: 'comp_snake', ...TROT, tall: 0.35 },
  brownsnake: { model: 'pet_brownsnake', ...TROT, tall: 0.35 },
  albinosnake: { model: 'pet_albinosnake', ...TROT, tall: 0.35 },
  chuck: { model: 'comp_croc', ...TROT, tall: 0.36 },
  muckbreath: { model: 'pet_muckbreath', ...TROT, tall: 0.36 },
  snarly: { model: 'pet_snarly', ...TROT, tall: 0.36 },
  speedy: { model: 'comp_speedy', ...TROT, tall: 0.5 },
  woodfrog: { model: 'comp_frog', ...TROT, tall: 0.4 },
  jubling: { model: 'pet_jubling', ...TROT, tall: 0.4 },
  mojo: { model: 'pet_mojo', ...TROT, tall: 0.4 },
  whiskers: { model: 'comp_whiskers', ...TROT, tall: 0.6 },
  cockroach: { model: 'comp_cockroach', ...TROT, tall: 0.22 },
  terky: { model: 'comp_murloc', ...TROT, tall: 0.7 },
  gurky: { model: 'pet_gurky', ...TROT, tall: 0.7 },
  lurky: { model: 'pet_lurky', ...TROT, tall: 0.7 },
  murkimus: { model: 'comp_murkimus', ...TROT, tall: 0.75 },
  grunty: { model: 'comp_grunty', ...TROT, tall: 0.75 },
  oraclehatchling: { model: 'comp_oracle', ...TROT, tall: 0.75 },
  wolvarpup: { model: 'comp_wolvar', ...TROT, tall: 0.8 },
  argentsquire: { model: 'comp_squire', ...TROT, tall: 1 },
  argentgruntling: { model: 'comp_gruntling', ...TROT, tall: 1 },
  fatherwinter: { model: 'comp_helper', ...TROT, tall: 0.9 },
  winterslittle: { model: 'comp_helperf', ...TROT, tall: 0.9 },
  pandarenmonk: { model: 'comp_pandaren', ...TROT, tall: 0.95 },
  soultrader: { model: 'comp_soultrader', ...TROT, tall: 1 },
  peddlefeet: { model: 'comp_peddlefeet', ...TROT, tall: 0.8, up: 0.4 },
  minidiablo: { model: 'comp_diablo', ...TROT, tall: 0.9 },
  minityrael: { model: 'comp_tyrael', ...TROT, tall: 1, up: 0.25 },
  willy: { model: 'comp_willy', ...TROT, tall: 0.75, up: 0.5 },
  lilkt: { model: 'comp_lich', ...TROT, tall: 0.9, up: 0.15 },
  lichling: { model: 'pet_lichling', ...TROT, tall: 0.9, up: 0.15 },
  marionette: { model: 'comp_marionette', ...TROT, tall: 1 },
  ghostlyskull: { model: 'comp_skull', ...TROT, tall: 0.8, up: 0.4 },
  senjinfetish: { model: 'comp_fetish', ...TROT, tall: 0.8, up: 0.3 },
  broom: { model: 'comp_broom', ...TROT, tall: 1 },
  dragonkite: { model: 'comp_dragonkite', ...TROT, tall: 0.4, up: 0.8 },
  tuskarrkite: { model: 'comp_tuskarrkite', ...TROT, tall: 1.1, up: 0.4 },
  lashling: { model: 'comp_lashling', ...TROT, tall: 0.85 },
  squashling: { model: 'comp_squashling', ...TROT, tall: 0.95 },
  wasteling: { model: 'comp_wasteling', ...TROT, tall: 0.4 },
  tinysnowman: { model: 'comp_tinysnowman', ...TROT, tall: 0.8 },
  familiar: { model: 'comp_familiar', ...TROT, tall: 0.95 },
  scorchling: { model: 'comp_scorchling', ...TROT, tall: 0.95 },
  spiritofsummer: { model: 'comp_summer', ...TROT, tall: 0.55, up: 0.6, shade: 0 },
  mechchicken: { model: 'comp_mechchicken', ...TROT, tall: 0.75 },
  rocketchicken: { model: 'comp_rocketchicken', ...TROT, tall: 0.75 },
  mechsquirrel: { model: 'comp_mechsquirrel', ...TROT, tall: 0.6 },
  walkingbomb: { model: 'comp_walkingbomb', ...TROT, tall: 0.75 },
  lifeliketoad: { model: 'pet_lifeliketoad', ...TROT, tall: 0.4 },
  mechyeti: { model: 'comp_mechyeti', ...TROT, tall: 0.9 },
  rocketbot: { model: 'comp_rocketbot', ...TROT, tall: 0.8 },
  bluerocketbot: { model: 'pet_bluerocketbot', ...TROT, tall: 0.8 },
  warbot: { model: 'comp_warbot', ...TROT, tall: 0.8 },
  lilxt: { model: 'comp_xt', ...TROT, tall: 0.8 },
  minithor: { model: 'comp_thor', ...TROT, tall: 0.85 },
};
/** Its picture, for the Collections screen and the market (scripts/companion_icons.py). */
export const companionIcon = (id: CompanionId) => `<img class="paint" src="${asset(`companions/${id}.webp`)}" alt="" draggable="false">`;

/** A companion's figure at its own size, its young head on it. `after` is called each frame once its clips have moved it. */
export function companionFigure(id: CompanionId): { fig: Figure; after: () => void } {
  const L = COMPANION_LOOK[id], fig = makeFigure(L.model, L.tall), heads: [THREE.Object3D, THREE.Vector3][] = [];
  if (L.head) fig.body.traverse(o => { if ((o as THREE.Bone).isBone && /^head$/i.test(o.name)) heads.push([o, o.scale.clone().multiplyScalar(L.head!)]); });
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
      this.one = { id, fig, after, shadow: this.blob(COMPANION_LOOK[id].tall * 0.42 * (COMPANION_LOOK[id].shade ?? 1)) };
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
