// How each ability looks as it's used, in flight, as it lands and while it lasts (Steve, 2026-12-24: every one its own,
// after WoW's; the census and each one's picture: docs/ability-effects.md). Two tables by the ability's own name, CAST and
// LAND, and FLIGHT for what's thrown, all made of the shapes in marks.ts with the rings, sweeps, smoke and rubble the
// effects already had. Looks only: when a thing lands, and what it sounds like, is not decided here.
import * as THREE from 'three';
import type { Enemy, State } from '../engine/types';
import type { ClassId } from '../engine/loot';
import type { AbilityId } from '../engine/tuning';
import type { Made } from './burst';
import type { Fx } from './fx';
import { flashLight } from './light';
import type { Shape } from './marks';

/** Where something lands: `k`, how big what it lands on is (1: a man), and `at`, where that is now (it may be moving). */
export interface Spot { x: number; z: number; k: number; at?: () => THREE.Vector3 }
type P = { x: number; z: number };

/** What a spell or arrow looks like on its way: what it's made of, its colour, its hot part, its size (m) and how long its tail is. */
export interface Thrown { made: Made; colour: number; core: number; size: number; tail: number }
const f = (made: Made, colour: number, core: number, size: number, tail = 5): Thrown => ({ made, colour, core, size, tail });
const FLIGHT: Partial<Record<AbilityId, Thrown>> = {
  // The Hunter's: the arrow itself, and its streak.
  arcane: f('arrow', 0xa050ff, 0xf4e4ff, 0.5, 7), concussive: f('arrow', 0xff9a30, 0xfff0c8, 0.5, 7), multishot: f('arrow', 0x58d890, 0xecfff4, 0.4, 7), sting: f('arrow', 0x60c820, 0xeaffb0, 0.5, 7),
  scatter: f('arrow', 0xffc050, 0xfff4d0, 0.5, 6), killshot: f('arrow', 0xff3020, 0xffe0c0, 0.75, 9), aimedshot: f('arrow', 0xffa226, 0xffffff, 0.75, 9), explosiveshot: f('fire', 0xff6a10, 0xffe8a0, 0.42),
  disengage: f('arrow', 0x60c8ff, 0xf0fcff, 0.5, 7), chimerashot: f('arrow', 0x60e050, 0xf0ffd8, 0.85, 9),
  // The Mage's.
  missiles: f('dart', 0xb060ff, 0xfaf0ff, 0.42, 6), frostbolt: f('ice', 0x48b4ff, 0xf0fcff, 0.52),
  icelance: f('ice', 0x78d8ff, 0xffffff, 0.75, 7), pyroblast: f('fire', 0xff4a10, 0xffe8b0, 1.05), scorch: f('fire', 0xff8a30, 0xfff0b0, 0.5),
  // The Priest's.
  mindflay: f('dart', 0x8a40e0, 0xf0dcff, 0.3, 4), penance: f('holy', 0xffb43c, 0xffffff, 0.5, 6),
  // The Warlock's.
  shadowbolt: f('shadow', 0x8a34e8, 0xf0ccff, 0.75), deathcoil: f('shadow', 0x48c028, 0xe4ffb8, 0.68), drainsoul: f('shadow', 0x7a5aff, 0xe4dcff, 0.42),
  drainlife: f('dart', 0x58e038, 0xeaffd0, 0.3, 4), seedofcorruption: f('shadow', 0x70c828, 0xf0ffa0, 0.68), chaosbolt: f('fire', 0x50f030, 0xf4ffc8, 0.95), soulfire: f('fire', 0xff5010, 0xfff0a0, 1.15),
  // The Shaman's (a bolt of lightning is drawn from his hand to its mark as it's cast: only its spark goes with it).
  lightningbolt: f('spark', 0x6aa8ff, 0xffffff, 0.42, 4), lavaburst: f('lava', 0xff6a10, 0xffe060, 0.72, 5),
  // The Death Knight's.
  plaguebolt: f('shadow', 0x7ab030, 0xeaffb0, 0.75, 6),
};
/** The wand's or staff's bolt, by class; the Hunter's plain arrow has the faintest streak. */
const PLAIN: Partial<Record<ClassId, Thrown>> = {
  archer: f('arrow', 0xd8d0b8, 0xffffff, 0.24, 6), mage: f('dart', 0x9a5aff, 0xf0e0ff, 0.36), priest: f('holy', 0xffb43c, 0xffffff, 0.34, 4), warlock: f('shadow', 0x9a40e0, 0xe8c8ff, 0.36), shaman: f('spark', 0x5aa0ff, 0xf0f8ff, 0.34, 4),
};
export const thrownLook = (cls: ClassId, id: AbilityId | undefined): Thrown => (id && FLIGHT[id]) || PLAIN[cls] || PLAIN.mage!;

const BLOOD = 0xa80c10, BLOODY = 0xff8070, STEEL = 0xc8d4e8, GOLD = 0xffa226, WHITE = 0xffffff, FROST = 0x70ccff, FEL = 0x68d828, VIOLET = 0x9040f0;
const UP = new THREE.Vector3(0, 0.9, 0), rnd = (a: number, b: number) => a + Math.random() * (b - a);

export class SkillLooks {
  private v = new THREE.Vector3();
  /** `me`: where the player is drawn now. */
  constructor(readonly fx: Fx, readonly me: () => P) {}
  /** The channelled spell going on (which casting of it, counted up; 0: none): its beam holds as long. */
  channel = 0;
  /** A channelled spell's beam: light drawn back out of the target, for as long as it's held. */
  stream(to: Spot, colour: number, core: number) { const mine = this.channel; this.fx.beams.add('drain', this.chest(to), this.hand, colour, core, 0.5, 0.75, 0, () => mine > 0 && this.channel === mine); }

  // ---- the pieces ----
  /** Where the hand held out in a cast is (null: none is). */
  held: THREE.Vector3 | null = null;
  hand = () => { if (this.held) return this.held.clone(); const m = this.me(); return new THREE.Vector3(m.x, 1.25, m.z); };
  chest(o: Spot) { return () => { const p = o.at?.(); return new THREE.Vector3(p?.x ?? o.x, 1 * o.k, p?.z ?? o.z); }; }
  mark(shape: Shape, o: Spot, size: number, colour: number, opt: Parameters<Fx['marks']['add']>[6] & { y?: number } = {}) { this.fx.marks.add(shape, o.x, (opt.y ?? 1) * o.k, o.z, size * o.k * (opt.flat ? 1 : 1.2), colour, opt); }
  /** A blade's cut across it, at `turn`, `flip`ped to run the other way. */
  cut(o: Spot, colour: number, size: number, turn: number, core = WHITE, delay = 0, life = 0.34) { this.mark('slash', o, size, colour, { core, turn, delay, life }); flashLight(o.x, o.z, 3, colour, 0.2); }
  claws(o: Spot, colour: number, size = 1.15, turn = rnd(-0.5, 0.1), core = 0xfff0d8, delay = 0) { this.mark('claw', o, size, colour, { core, turn, delay, life: 0.4 }); flashLight(o.x, o.z, 3, colour, 0.2); }
  star(o: Spot, colour: number, size = 1, core = WHITE, delay = 0) { this.mark('star', o, size, colour, { core, delay, life: 0.28, turn: rnd(0, 6) }); flashLight(o.x, o.z, 2.5 + size, colour, 0.2); }
  blood(o: Spot, size = 1.1, delay = 0) { this.mark('blood', o, size, BLOOD, { core: BLOODY, life: 0.6, delay }); }
  flames(o: Spot, n = 4, colour = 0xff6a10, core = 0xffe8a0, wide = 0.55, size = 0.7) { for (let i = 0; i < n; i++) { const a = rnd(0, 6.28); this.fx.marks.add('flame', o.x + Math.sin(a) * wide * o.k, (size * 0.8 + rnd(0, 0.4)) * o.k, o.z + Math.cos(a) * wide * o.k, size * rnd(0.7, 1.15) * o.k, colour, { core, life: rnd(0.4, 0.75), delay: rnd(0, 0.14), vy: 0.9 }); } }
  bubbles(o: Spot, n: number, colour: number, core = 0xf0ffd0) { for (let i = 0; i < n; i++) { const a = rnd(0, 6.28), r = rnd(0.1, 0.7) * o.k; this.fx.marks.add('drop', o.x + Math.sin(a) * r, rnd(0.4, 1.3) * o.k, o.z + Math.cos(a) * r, rnd(0.08, 0.2) * o.k, colour, { core, life: rnd(0.45, 0.9), vy: rnd(0.8, 1.7), delay: rnd(0, 0.15) }); } }
  /** A shaft of light standing on the spot. */
  pillar(o: P, colour: number, height = 6, width = 0.85, life = 0.55, core = WHITE, delay = 0) { const a = new THREE.Vector3(o.x, 0, o.z), b = new THREE.Vector3(o.x, height, o.z); this.fx.beams.add('pillar', () => a, () => b, colour, core, life, width * 1.35, delay); flashLight(o.x, o.z, 3.4, colour, life); }
  ring(o: P, r: number, colour: number, life = 0.4, width = 0.2) { this.fx.ring(this.v.set(o.x, 0, o.z), r * 0.42, colour, life, width); }
  sparks(o: P, n: number, colour: number, y = 1) { this.fx.sparksAt(this.v.set(o.x, y, o.z), UP, n, colour); }
  /** Light (leaves, motes, plus-shaped or not) rising round someone healed. */
  heal(o: P, colour: number, shape: Shape = 'star', n = 9) {
    for (let i = 0; i < n; i++) { const a = i / n * 6.28 + rnd(-0.3, 0.3), r = rnd(0.45, 0.85); this.fx.marks.add(shape, o.x + Math.sin(a) * r, rnd(0.1, 0.9), o.z + Math.cos(a) * r, rnd(0.16, 0.3), colour, { core: 0xffffff, life: rnd(0.6, 1), delay: rnd(0, 0.25), vy: rnd(1.2, 2.1), turn: rnd(0, 6), spin: rnd(-2, 2) }); }
  }
  /** Shadow opening where someone vanished, or stepped out. */
  puff(o: P, colour: number, core: number, size = 1.1) { this.fx.marks.add('void', o.x, 1, o.z, size, colour, { core, life: 0.45, grow: 0.3 }); this.fx.smoke.puff(o.x, o.z, 0.4, 4, 0x3a2a4c, { size: 0.8, up: 0.9, alpha: 0.4 }); }
  /** A cry: waves of it going out along the ground. */
  roar(o: P, r: number, colour: number, core = WHITE) { this.fx.marks.add('wave', o.x, 0.25, o.z, r, colour, { core, life: 0.65, flat: true }); this.fx.marks.add('wave', o.x, 1.4, o.z, r * 0.45, colour, { core, life: 0.5, alpha: 0.8 }); this.ring(o, r, colour, 0.5, 0.2); }
  skulls(o: P, r: number, n: number, colour: number, eyes: number) { for (let i = 0; i < n; i++) { const a = i / n * 6.28 + 0.4, out = r * 0.5; this.fx.marks.add('skull', o.x + Math.sin(a) * out * 0.5, 1.2, o.z + Math.cos(a) * out * 0.5, 0.62, colour, { core: eyes, life: 0.85, delay: i * 0.03, vx: Math.sin(a) * out * 0.9, vz: Math.cos(a) * out * 0.9, vy: 0.7, grow: 0.3 }); } }
  /** Lightning from one spot to another. */
  bolt(a: () => THREE.Vector3, b: () => THREE.Vector3, colour = 0x60a4ff, width = 0.75, delay = 0, life = 0.34) { this.fx.beams.add('bolt', a, b, colour, WHITE, life, width, delay); }
  sky(o: P, colour = 0x60a4ff, width = 0.95, delay = 0) { const a = new THREE.Vector3(o.x + rnd(-1.4, 1.4), 9, o.z - rnd(0.5, 1.5)), b = new THREE.Vector3(o.x, 0.05, o.z); this.bolt(() => a, () => b, colour, width, delay); }
  /** Light sweeping up off you, a blow readied. */
  ready(colour: number, core = WHITE) { const m = this.me(); this.pillar(m, colour, 4, 0.8, 0.5, core); this.ring(m, 3, colour, 0.5); this.heal(m, colour, 'star', 8); }
  /** A spell broken off: its circle cracked across. */
  broken(o: Spot, colour: number, ray = 0) { this.mark('rune', o, 1.15, colour, { y: 1.5, core: WHITE, life: 0.6 }); this.star({ ...o, z: o.z }, colour, 0.7); if (ray) this.fx.beams.add('ray', this.hand, this.chest(o), ray, WHITE, 0.25, 0.28); }
  crystals(o: Spot, size: number, n = 1) { for (let i = 0; i < n; i++) this.mark('crystal', o, size * (i ? 0.7 : 1), FROST, { core: 0xf4fdff, life: 0.42, turn: rnd(0, 6), y: 0.9 + i * 0.3 }); this.fx.smoke.puff(o.x, o.z, 0.3, 2, 0xc8e4f4, { size: 0.7, up: 0.5, alpha: 0.35 }); flashLight(o.x, o.z, 3.5, FROST, 0.3); }

  // ---- the moves ----
  /** As it's used: `to`, whom it's aimed at; `all`, everyone it's on its way to. False: nothing of its own. */
  cast(id: AbilityId, to: Spot | null, all: Spot[] = []): boolean { const go = CAST[id]; if (go) go(this, { ...this.me(), k: 1 }, to, all); return !!go; }
  /** As it lands, at `o` (`r`: how far round it reaches; `to`: each it landed on). */
  land(id: AbilityId, o: Spot, r = 0, to: Spot[] = []): boolean { const go = LAND[id]; if (go) go(this, o, r, to); return !!go; }

  /** Cleave and its twins: the blade (or claws) across everyone in front, the way `facing` goes. */
  sweep(id: AbilityId, me: THREE.Vector3, facing: number, all: Spot[]) {
    if (id === 'swipe') { all.forEach((o, i) => this.claws(o, 0xff9038, 1.35, -0.5, 0xfff0d8, i * 0.03)); for (const r of [2.4, 3.2]) this.fx.slash(me, facing, 2.6, r, 0xe08030); return; }
    if (id === 'bladeflurry') { for (const [r, tilt] of [[2.7, 0.22], [3.3, -0.22]] as const) this.fx.slash(me, facing, 2.9, r, tilt > 0 ? 0xc8d4e8 : 0xf0e080, tilt); all.forEach((o, i) => { this.cut(o, 0xd8e0f0, 1.1, -0.7, WHITE, i * 0.03); this.cut(o, 0xf0e080, 1.1, 0.8, WHITE, 0.05 + i * 0.03); }); return; }
    if (id === 'marrowcleave') { for (const r of [2.4, 3.2]) this.fx.slash(me, facing, 2.9, r, 0xe0d4b8); all.forEach((o, i) => { this.cut(o, 0xe8dcc0, 1.25, -0.5, WHITE, i * 0.03); this.blood(o, 0.8, 0.05 + i * 0.03); }); return; }
    for (const r of [2.3, 2.9, 3.4]) this.fx.slash(me, facing, 2.8, r, 0x3cff70); all.forEach(o => this.star(o, 0x60ff90, 0.7));
  }

  /** The light held in the hand a spell's cast from, `t` s into it, at `at`. */
  palm(id: AbilityId, t: number, at: THREE.Vector3) {
    const c = PALM[id] ?? (FLIGHT[id] && [FLIGHT[id].colour, FLIGHT[id].core]), life = 0.55; if (!c || t > life) return;
    const u = t / life, a = Math.min(1, (1 - u) * 1.6);
    this.fx.marks.put('star', at.x, at.y, at.z, 0.34 + 0.16 * Math.sin(Math.PI * Math.min(1, u * 2)), c[0], c[1], 0.2 + u * 0.4, a, t * 2, 0, false, 1, 0.12); // (in the hand itself: her head hides it, when it's in the way)
  }

  // ---- what lasts ----
  private worn = 0;
  /** How far round your bones have gone. */
  private round = 0;
  /** Before the frame's enemies: how many show what's on them starts again. */
  begin() { this.worn = 0; }
  /** What burns, bleeds, festers or haunts an enemy, for as long as it's on it, drawn at (x, z); `k` its size. */
  wears(e: Enemy, x: number, z: number, k: number, cls: ClassId, dt: number) {
    if (e.state === 'dead' || (e.bleed <= 0 && !e.dots?.length) || this.worn >= 12) return;
    this.worn++;
    const on = new Set<Lasts>(); if (e.bleed > 0) { const l = FIRST_DOT[cls]; if (l) on.add(l); } for (const d of e.dots ?? []) { const l = LASTS[d.id]; if (l) on.add(l); }
    for (const l of on) {
      if (l === 'fire') { for (let i = 0; i < 2; i++) { const a = e.id * 1.7 + i * 3.1 + 0.6; this.fx.marks.put('flame', x + Math.sin(a) * 0.32 * k, (0.75 + i * 0.35) * k, z + Math.cos(a) * 0.32 * k, 0.5 * k, 0xff6a10, 0xffe8a0, 0.4, 0.85, 0, e.id * 3 + i * 5); } if (Math.random() < dt * 5) this.fx.embers(x, z, 0.4 * k, 1, 0xff8a30); continue; }
      if (Math.random() > dt * (l === 'blood' ? 6 : 5)) continue;
      const a = rnd(0, 6.28), r = rnd(0.1, 0.45) * k, px = x + Math.sin(a) * r, pz = z + Math.cos(a) * r;
      if (l === 'blood') this.fx.marks.add('drop', px, rnd(0.8, 1.2) * k, pz, rnd(0.07, 0.12), 0xc01014, { core: 0xffa090, life: 0.5, vy: -1.9 });
      else if (l === 'poison') this.fx.marks.add('drop', px, rnd(0.6, 1.3) * k, pz, rnd(0.09, 0.17), 0x70d828, { core: 0xf4ffd0, life: 0.8, vy: 0.9 });
      else this.fx.marks.add('void', px, rnd(0.7, 1.5) * k, pz, rnd(0.24, 0.38) * k, l === 'curse' ? 0xb040e0 : VIOLET, { core: 0xf0d8ff, life: 0.8, vy: 0.6, alpha: 0.85 });
    }
  }
  /** What's readied on you, till its last blow. */
  aura(s: State, x: number, z: number, dt: number) {
    const q = s.player.quick; if (q && s.phase === 'fight') { this.fx.marks.put('gust', x, 0.35, z, 1.35, 0xf0b828, 0xffe890, 0.4, 0.95, 0, 2, true); if (Math.random() < dt * 6) this.fx.embers(x, z, 0.7, 1, 0xf0b828); }
    if (s.player.poison && s.phase === 'fight' && Math.random() < dt * 5) this.fx.marks.add('drop', x + rnd(-0.55, 0.55), rnd(0.6, 1), z + rnd(-0.3, 0.3), rnd(0.06, 0.11), 0x70d828, { core: 0xf4ffd0, life: 0.5, vy: -1.4 }); // (dripping off the blades)
    if (s.phase !== 'fight') return;
    const id = readied(s.player), a = id && AURA[id]; if (!a) return;
    if (id === 'avengingwrath') for (const side of [-1, 1]) this.fx.marks.put('wing', x + side * 1.05, 2, z - 0.12, 1.3, 0xffa226, 0xfff4c8, 0.5, 0.95, side * 0.38, 0, false, side);
    else if (id === 'boneward') { this.round += dt * 1.4; for (let i = 0; i < 4; i++) { const t = this.round + i * 1.57; this.fx.marks.put('blade', x + Math.sin(t) * 0.95, 1.05, z + Math.cos(t) * 0.95, 0.6, a[0], a[1], 0.4, 0.95, t); } return; }
    else this.fx.marks.put('gust', x, 0.35, z, 1.35, a[0], a[1], 0.4, 0.95, 0, 2, true);
    if (Math.random() < dt * 6) this.fx.embers(x, z, 0.7, 1, a[0]);
  }
}

/** What shines in the hand of each spell cast from it: its colour and its light (WoW's Holy_Precast_Low_Hand and the like). */
const PALM: Partial<Record<AbilityId, [number, number]>> = {
  smite: [0xffa226, 0xfffbe0], mindblast: [0x9040f0, 0xf0d8ff], holynova: [0xffa226, 0xffffff], swpain: [0x7a2ad0, 0xe0c0ff], holyfire: [0xffb020, 0xffffe0], silence: [0x9a50f0, 0xf0d8ff], devouringplague: [0x7a3ac0, 0xb8f070], swdeath: [0xa028f0, 0xffffff],
  fireblast: [0xff6a10, 0xfff0a0], ignite: [0xff4a10, 0xffd080], scorch: [0xff8a30, 0xfff0b0], counterspell: [0xb070ff, 0xf4e8ff], corruption: [0x58a028, 0xd0ff90], shadowburn: [0xa030ff, 0xffd8ff], immolate: [0xff5a10, 0xffe090], curseofagony: [0xa038d8, 0xffb8f0], spelllock: [0x60d030, 0xf0ffc0],
  frostshock: [0x58d4ff, 0xf4ffff], flameshock: [0xff6010, 0xffe090], earthshock: [0xb8b040, 0xffffd8], chainlightning: [0x80c0ff, 0xffffff], windshear: [0x90d8ff, 0xffffff],
  judgement: [0xffa226, 0xfffbe0], exorcism: [0xffb43c, 0xfffbe0], gravegrip: [0x7fa86a, 0xe4f0d0], hoarblast: [0x70ccff, 0xffffff], throttle: [0x70ccff, 0xf4ffff],
};

type Lasts = 'fire' | 'blood' | 'poison' | 'shadow' | 'curse';
/** What each class's first damage over time looks like on whom it's on (its twin of Rend or Serpent Sting). */
const FIRST_DOT: Partial<Record<ClassId, Lasts>> = { knight: 'blood', rogue: 'blood', druid: 'blood', archer: 'poison', mage: 'fire', priest: 'shadow', warlock: 'poison', shaman: 'fire', dreadknight: 'poison' };
const LASTS: Partial<Record<AbilityId, Lasts>> = { rip: 'blood', thrash: 'blood', flamestrike: 'fire', immolate: 'fire', devouringplague: 'poison', curseofagony: 'curse', seedofcorruption: 'poison', plaguebolt: 'poison' };
/** Which of what you've readied shows round you (one at a time). */
const readied = (p: State['player']): AbilityId | undefined =>
  p.surge?.id ?? p.boost?.id ?? (p.now ? 'presence' : p.sureNext ? 'elemastery' : p.again ? 'windfury' : p.frenzy ? 'berserk' : p.bones ? 'boneward' : p.seal ? 'sealcommand' : undefined);
/** Its colour and its light. */
const AURA: Partial<Record<AbilityId, [number, number]>> = { avengingwrath: [0xffa226, 0xfffbe0], powerinfusion: [0xffa226, 0xffe080], presence: [0xa048ff, 0xe0b0ff], windfury: [0x70c8ff, 0xf0fcff], savageroar: [0xff7818, 0xffd080], elemastery: [0x60a8ff, 0xf0f8ff], berserk: [0xff5028, 0xffd0a0], boneward: [0xe8e0c8, 0xffffff], sealcommand: [0xffa226, 0xfffbe0] };

type Cast = (l: SkillLooks, me: Spot, to: Spot | null, all: Spot[]) => void;
const CAST: Partial<Record<AbilityId, Cast>> = {
  // The Warrior's, Rogue's and Druid's (most show as they land).
  charge: (l, me) => { l.mark('wave', me, 1.4, 0xffe0a0, { y: 0.2, flat: true, life: 0.35 }); },
  cheapshot: (l, me) => l.puff(me, 0x6a4aa0, 0xd0b0ff, 0.9),
  heroicleap: (l, me) => { l.fx.rubble.chips(me.x, me.z, 0.7, 5); },
  shadowstep: (l, _me, to) => { if (to) l.puff(to, 0x6a30c8, 0xd8b0ff, 1.3); },
  // The Death Knight's.
  gravegrip: (l, _me, to) => { if (to) { l.fx.beams.add('drain', l.chest(to), l.hand, 0x7fa86a, 0xe4f0d0, 0.45, 0.7); l.mark('void', to, 1.1, 0x7fa86a, { life: 0.4, grow: 0.3 }); } },
  // The Hunter's.
  killshot: (l, me) => l.star(me, 0xff4020, 0.8), aimedshot: (l, me) => l.star(me, GOLD, 0.8), chimerashot: (l, me) => l.star(me, 0x70e050, 0.9),
  disengage: (l, me) => { l.fx.smoke.puff(me.x, me.z, 0.5, 5, l.fx.rubble.dust(), { size: 0.95, out: 1.2, alpha: 0.5 }); l.mark('gust', me, 1.2, 0xc8e8f0, { y: 0.3, flat: true, life: 0.45 }); },
  // The Mage's.
  pyroblast: (l, me) => l.flames(me, 4, 0xff5a10, 0xffe8a0, 0.7, 0.6),
  blink: (l, me) => { l.mark('void', me, 1.4, 0xb060ff, { core: 0xffffff, life: 0.5, grow: 0.4 }); l.pillar(me, 0xb060ff, 3.4, 0.9, 0.35); l.sparks(me, 14, 0xd8a8ff); },
  // The Priest's.
  penance: (l, _me, to) => { if (to) for (let i = 0; i < 3; i++) l.fx.beams.add('ray', l.hand, l.chest(to), 0xffa226, WHITE, 0.24, 0.34, i * 0.12); },
  mindflay: (l, _me, to) => { if (to) l.stream(to, 0x9040f0, 0xf0d8ff); },
  // The Warlock's.
  drainlife: (l, _me, to) => { if (to) l.stream(to, 0x48e030, 0xf0ffd8); },
  drainsoul: (l, _me, to) => { if (to) l.stream(to, 0x7050ff, 0xe8e0ff); },
  soulfire: (l, me) => l.flames(me, 5, 0xff5010, 0xfff0a0, 0.7, 0.65),
  chaosbolt: (l, me) => l.mark('void', me, 1, 0x48d828, { core: 0xf0ffc0, life: 0.4, y: 1.2 }),
  // The Shaman's.
  lightningbolt: (l, _me, to) => { if (to) l.bolt(l.hand, l.chest(to)); },
  chainlightning: (l, _me, _to, all) => { let from = l.hand as () => THREE.Vector3; all.forEach((o, i) => { const to = l.chest(o); l.bolt(from, to, 0x70b8ff, 0.7, i * 0.05, 0.42); from = to; }); },
  elemastery: (l, me, to) => { l.sky(me, 0x4a90ff, 1.1); if (to) l.bolt(l.hand, l.chest(to), 0x4a90ff, 1.15, 0.06, 0.4); },
  // The Paladin's.
  consecration: (l, me) => { l.pillar(me, 0xffa226, 3.6, 0.9, 0.5); l.mark('sun', { ...me, k: 1 }, 2, 0xffa226, { y: 0.15, flat: true, life: 0.6 }); },
};

/** A blow of an axe or sword with weight behind it: the cut, the flash where it bites, and blood. */
const heavy = (l: SkillLooks, o: Spot, colour: number, size: number, star = GOLD) => { l.cut(o, colour, size, -0.5, 0xfff0e0); l.star(o, star, size * 0.7, WHITE, 0.03); };
type Land = (l: SkillLooks, o: Spot, r: number, to: Spot[]) => void;
const LAND: Partial<Record<AbilityId, Land>> = {
  // ---- the Warrior's ----
  heroic: (l, o) => { l.cut(o, 0xff2a18, 1.5, -0.6, 0xffe0c0); l.cut(o, 0xff2a18, 1.1, -0.45, 0xffe0c0, 0.04); l.star(o, 0xff6030, 0.8); },
  rend: (l, o) => { l.cut(o, 0xc81818, 1.35, 0.5, 0xffb0a0); l.blood(o, 1.2, 0.04); },
  overpower: (l, o) => { l.cut(o, 0xffb030, 1.35, 0.3, WHITE); l.star(o, GOLD, 1.25); },
  execute: (l, o) => { l.mark('slash', o, 2, 0xb00c10, { core: 0xff9080, turn: -1.2, life: 0.45, y: 1.2 }); l.star(o, 0xff3020, 1.2, 0xffe0c0, 0.05); l.blood(o, 1.6, 0.05); l.fx.scorch(o.x, o.z, 1.1, 0xc01810); },
  pummel: (l, o) => { l.star(o, 0xffb040, 0.9); l.broken(o, 0xffc060); },
  charge: (l, o) => { l.star(o, 0xffe0a0, 1.2); l.mark('wave', o, 1.6, 0xffe0a0, { y: 0.2, flat: true, life: 0.4 }); },
  whirlwind: (l, o, r) => { for (const turn of [0, 2.1, 4.2]) l.fx.slash(new THREE.Vector3(o.x, 0, o.z), turn + Math.random(), 2.6, r * 0.85, 0xe0e6f4); l.mark('gust', o, r * 0.8, 0xd8dce8, { y: 0.3, flat: true, life: 0.5, spin: 6 }); },
  bladestorm: (l, o, r) => { l.mark('gust', o, r * 0.85, 0xff9060, { y: 0.3, flat: true, life: 0.6, spin: 7 }); l.ring(o, r, 0xff6030, 0.4); },
  victoryrush: (l, o) => { heavy(l, o, 0xff8020, 1.6, 0xffd060); l.heal(l.me(), 0xffa040); },
  mortalstrike: (l, o) => { l.mark('slash', o, 2.1, 0xe01c10, { core: 0xffe0d0, turn: -0.7, life: 0.45 }); l.star(o, 0xff4020, 1.3, WHITE, 0.03); l.blood(o, 1.7, 0.05); l.fx.scorch(o.x, o.z, 1.5, 0xe02010); },
  heroicleap: (l, o, r) => { l.ring(o, r, 0xffb050, 0.45, 0.35); l.sparks(o, 22, 0xffc870, 0.4); l.fx.scorch(o.x, o.z, r * 0.8, 0xffa040); l.fx.rubble.ring(o.x, o.z, r * 0.62, 1.1); l.fx.kick(0.6); },
  intimidatingshout: (l, o, r) => { l.roar(o, r, 0xff4030, 0xffd0a0); l.skulls(o, r, 4, 0xd03020, 0xffe060); },
  concussionblow: (l, o) => { l.star(o, 0xffa226, 1.8); l.mark('wave', o, 1.7, 0xffe890, { life: 0.45 }); },
  // ---- the Hunter's ----
  arcane: (l, o) => { l.star(o, 0xa050ff, 1); l.sparks(o, 7, 0xc890ff); },
  concussive: (l, o) => { l.star(o, 0xff9a30, 1); l.mark('wave', o, 1.1, 0xffc070, { life: 0.4 }); },
  multishot: (l, o) => l.star(o, 0x58d890, 0.75),
  sting: (l, o) => { l.star(o, 0x60c820, 0.7); l.bubbles(o, 7, 0x70d020); },
  rapidfire: (l) => { const m = { ...l.me(), k: 1 }; l.ready(0xffd838); l.mark('gust', m, 1.7, 0xffe060, { life: 0.7, spin: 7 }); },
  killshot: (l, o) => { l.star(o, 0xff3020, 1.6, 0xffe8d0); l.blood(o, 1.4, 0.03); },
  scatter: (l, o) => { l.star(o, 0xffc050, 1); l.fx.smoke.puff(o.x, o.z, 0.3, 3, 0xb8a888, { size: 0.7, alpha: 0.4 }); l.broken(o, 0xffc860); },
  aimedshot: (l, o) => { l.star(o, GOLD, 1.7); l.blood(o, 1, 0.04); },
  explosiveshot: (l, o, r) => { l.star(o, 0xff7a18, 2, 0xfff0b0); l.flames({ ...o, k: 1 }, 7, 0xff6a10, 0xffe8a0, r * 0.4, 0.85); l.fx.scorch(o.x, o.z, r * 0.75, 0xff6a18); l.ring(o, r, 0xff8030, 0.4, 0.3); },
  killcommand: (l, o) => { l.claws(o, 0xff3020, 1.5, -0.3); l.claws(o, 0xff3020, 1.3, 0.5, 0xffe0c0, 0.08); l.blood(o, 1.4, 0.06); },
  volley: () => {},
  disengage: (l, o) => { l.crystals(o, 1); l.star(o, 0x70d0ff, 0.8); },
  bestialwrath: (l, o) => { l.roar(o, 4, 0xff3020, 0xffc0a0); l.ready(0xff4030, 0xffd8c0); },
  chimerashot: (l, o) => { l.star(o, 0x70f050, 1.8); l.claws(o, 0x6070ff, 1.3, 0.3, 0xe8e0ff, 0.04); l.bubbles(o, 10, 0x70e030); },
  // ---- the Mage's ----
  fireblast: (l, o) => { l.star(o, 0xff6a10, 1.3, 0xfff0a0); l.flames(o, 5); },
  frostbolt: (l, o) => l.crystals(o, 1.15),
  missiles: (l, o) => { l.star(o, 0xb060ff, 0.9); l.sparks(o, 5, 0xd8a8ff); },
  ignite: (l, o) => l.flames(o, 6, 0xff5a10, 0xffe090, 0.5, 0.65),
  icelance: (l, o) => { l.crystals(o, 1.4, 2); l.star(o, 0xa8e8ff, 1); },
  pyroblast: (l, o) => { l.star(o, 0xff5a10, 2.1, 0xfff0b0); l.flames(o, 9, 0xff5a10, 0xffe8a0, 0.9, 1); l.fx.scorch(o.x, o.z, 1.7, 0xff5a18); l.ring(o, 3.4, 0xff7020, 0.4, 0.3); },
  counterspell: (l, o) => l.broken(o, 0xa060ff, 0xb070ff),
  coneofcold: (l, o, r) => { l.ring(o, r, 0x90dcff, 0.45, 0.35); l.fx.rubble.ring(o.x, o.z, r * 0.5, 0.9, true); l.fx.smoke.puff(o.x, o.z, r * 0.55, 9, 0xc8e8f8, { size: 1.5, out: 2.4, up: 0.35, alpha: 0.5 }); l.mark('crystal', { ...o, k: 1 }, r * 0.75, FROST, { y: 0.15, flat: true, life: 0.55, core: 0xf4fdff, alpha: 0.85 }); },
  manashield: (l, o) => { l.mark('rune', o, 1.2, 0xa070ff, { life: 0.5 }); l.ring(o, 3, 0xa070ff, 0.5, 0.25); l.sparks(o, 12, 0xc8a0ff); },
  blizzard: () => {},
  blink: (l, o) => l.sparks(o, 8, 0xd8a8ff),
  scorch: (l, o) => { l.flames(o, 5, 0xff7a20, 0xfff0b0, 0.45, 0.55); l.star(o, 0xff8a30, 1); l.fx.scorch(o.x, o.z, 1, 0xff6a18); },
  flamestrike: (l, o, r) => { l.pillar(o, 0xff6a10, 7, r * 0.42, 0.6, 0xffe8a0); l.flames({ ...o, k: 1 }, 14, 0xff6010, 0xffe090, r * 0.7, 1.05); l.fx.scorch(o.x, o.z, r * 0.8, 0xff6a18); l.ring(o, r, 0xff7a20, 0.45, 0.35); },
  presence: (l) => l.ready(0xb060ff, 0xf4e0ff),
  meteor: (l, o, r) => { l.ring(o, r, 0xff7a20, 0.45, 0.35); l.star({ ...o, k: 1 }, 0xff6a10, 3, 0xfff0b0); l.flames({ ...o, k: 1 }, 10, 0xff5a10, 0xffe090, r * 0.55, 1.1); l.sparks(o, 26, 0xff8030, 0.5); l.fx.scorch(o.x, o.z, r * 0.8, 0xff5a18); },
  // ---- the Rogue's ----
  cheapshot: (l, o) => { l.star(o, 0xffe060, 1.2);  },
  sinister: (l, o) => { l.cut(o, STEEL, 1.3, -0.7, WHITE); l.star(o, 0xffd8c0, 0.7); l.blood(o, 0.8, 0.04); },
  garrote: (l, o) => { l.cut(o, 0xa8b8e0, 1.05, 0.05, WHITE); l.blood(o, 0.7, 0.04); },
  riposte: (l, o) => { l.cut(o, STEEL, 1.4, -0.6, WHITE); l.cut(o, 0xf0e0a0, 1.4, 0.8, WHITE, 0.07); l.star(o, 0xfff0c0, 1); },
  eviscerate: (l, o) => { l.cut(o, 0xe01c18, 1.7, -0.8, 0xffd8c8); l.cut(o, 0xe01c18, 1.7, 0.8, 0xffd8c8, 0.07); l.blood(o, 1.8, 0.06); l.star(o, 0xff4030, 1, WHITE, 0.05); },
  kick: (l, o) => { l.star(o, 0xffe0a0, 0.9); l.broken(o, 0xe8d080); },
  vanish: (l) => { const m = { ...l.me(), k: 1 }; l.puff(m, 0x4a4468, 0xc8c0e8, 1.6); l.fx.smoke.puff(m.x, m.z, 0.9, 10, 0x55506a, { size: 1.3, out: 1.5, alpha: 0.6 }); },
  ambush: (l, o) => { l.puff(l.me(), 0x6a40c0, 0xd0b0ff, 1.1); l.cut(o, 0xa080f0, 1.8, -1.1, WHITE); l.star(o, 0xc0a0ff, 1.2); l.blood(o, 1.3, 0.05); },
  instantpoison: (l) => { const m = { ...l.me(), k: 1 }; l.ready(0x70d828); l.bubbles(m, 14, 0x70d820); l.puff(m, 0x3a8a18, 0xd0ff90, 0.9); },
  envenom: (l, o) => { l.cut(o, 0x70d828, 1.5, -0.6, 0xf4ffd0); l.cut(o, 0x70d828, 1.5, 0.7, 0xf4ffd0, 0.06); l.bubbles(o, 12, 0x70d820); },
  gouge: (l, o) => { l.cut(o, STEEL, 1, -0.2, WHITE); l.star(o, 0xffa226, 1.2); },
  shadowstep: (l, o) => { l.puff(l.me(), 0x6a30c8, 0xd8b0ff, 1.2); l.cut(o, 0x9060f0, 1.6, -0.8, WHITE); l.star(o, 0xb080ff, 1); },
  sliceanddice: (l) => { const m = { ...l.me(), k: 1 }; l.ready(0xf0d040); l.cut(m, 0xf0d850, 1.5, -0.7); l.cut(m, 0xf0d850, 1.5, 0.8, WHITE, 0.08); },
  killingspree: (l, _o, _r, to) => { let from = l.hand(); to.forEach((o, i) => { const t = l.chest(o)(); l.fx.streak(from, t, 0xff4040); from = t; l.cut(o, 0xff3028, 1.7, -0.7, 0xffe8e0, i * 0.03); l.cut(o, STEEL, 1.5, 0.9, WHITE, 0.05 + i * 0.03); l.blood(o, 1.3, 0.06); }); },
  // ---- the Priest's ----
  smite: (l, o) => { l.pillar(o, 0xffa226, 6.5, 0.75, 0.5, 0xfffbe0); l.star(o, 0xffb43c, 1.5, WHITE); l.mark('sun', o, 1.25, 0xffa226, { life: 0.5, delay: 0.03 }); l.sparks(o, 10, 0xffe890); }, // (light on the spot itself: nothing flies to it)
  mindblast: (l, o) => { l.mark('void', o, 1.5, VIOLET, { core: 0xf4d8ff, life: 0.5, y: 1.3 }); l.star(o, 0xb060ff, 1.2); },
  holynova: (l, o, r) => { const m = { ...o, k: 1 }; l.ring(o, r, 0xffa226, 0.5, 0.45); l.mark('sun', m, r * 0.8, 0xffa226, { y: 0.2, flat: true, life: 0.6 }); l.mark('sun', o, 1.6, 0xffb43c, { life: 0.5 }); l.sparks(o, 22, 0xffe890, 0.4); l.heal(l.me(), 0xffb43c, 'star', 5); },
  pwshield: (l, o) => { l.pillar(o, 0xffc050, 5, 1, 0.5); l.mark('sun', { ...o, k: 1 }, 1.4, 0xffb43c, { life: 0.5, y: 1.1 }); l.sparks(o, 10, 0xffe890); },
  swpain: (l, o) => { l.mark('void', o, 1.1, 0x8a34d8, { core: 0xe8c8ff, life: 0.55 }); },
  mindflay: (l, o) => { l.mark('void', o, 1, VIOLET, { core: 0xf0d8ff, life: 0.5, y: 1.4 }); },
  holyfire: (l, o) => { l.pillar(o, 0xffb020, 7, 0.95, 0.6, 0xfffbe0); l.flames(o, 8, 0xffa020, 0xfffbd0, 0.7, 0.95); l.mark('sun', o, 1.5, 0xffb830, { life: 0.5 }); l.fx.scorch(o.x, o.z, 1.4, 0xffb030); },
  silence: (l, o) => l.broken(o, 0xc080ff, 0x9a50f0),
  devouringplague: (l, o) => { l.mark('void', o, 1.3, 0x7a34c0, { core: 0xc8f080, life: 0.6 }); l.bubbles(o, 9, 0x80b838); },
  flashheal: (l) => { const m = l.me(); l.pillar(m, 0xffa226, 6, 0.95, 0.65); l.mark('sun', { ...m, k: 1 }, 1.2, 0xffa226, { y: 0.15, flat: true, life: 0.6 }); l.heal(m, 0xffb43c); },
  swdeath: (l, o) => { l.mark('void', o, 1.4, 0x7a18c0, { core: 0xd8a0ff, life: 0.5 }); l.mark('skull', o, 1.15, 0xe0b8ff, { core: 0xff40ff, y: 1.9, life: 1, vy: 0.6, delay: 0.05 }); },
  mindsear: () => {},
  penance: (l, o) => { l.mark('sun', o, 1.2, 0xffa226, { life: 0.5 }); l.star(o, 0xffe890, 1); l.heal(l.me(), 0xffb43c, 'star', 5); },
  powerinfusion: (l) => l.ready(0xffa226),
  halo: (l, o, r) => { const m = { ...o, k: 1 }; l.ring(o, r, 0xffa226, 0.7, 0.5); l.ring(o, r * 0.7, 0xffe890, 0.55, 0.4); l.mark('sun', m, r * 0.8, 0xffa226, { y: 0.2, flat: true, life: 0.7, alpha: 0.85 }); l.pillar(o, 0xffb43c, 6, 1, 0.6); l.fx.embers(o.x, o.z, r * 0.8, 18, 0xffb43c); l.heal(o, 0xffe890); },
  // ---- the Warlock's ----
  shadowbolt: (l, o) => { l.mark('void', o, 1.4, 0x8a34e8, { core: 0xf0ccff, life: 0.45 }); l.star(o, 0xa050ff, 1); },
  deathcoil: (l, o) => { l.mark('void', o, 1.2, 0x48c028, { core: 0xf0ffc0, life: 0.5 }); l.mark('skull', o, 0.9, 0xb0ff80, { core: 0xffffd0, y: 1.7, life: 0.7, vy: 0.8, delay: 0.05 }); l.heal(l.me(), 0x70f050, 'star', 5); },
  corruption: (l, o) => { l.mark('void', o, 1.1, 0x58a028, { core: 0xe0ffa0, life: 0.55 }); l.bubbles(o, 7, 0x68b828); },
  shadowburn: (l, o) => { l.flames(o, 7, 0xa030ff, 0xffd8ff, 0.6, 0.9); l.star(o, 0xc050ff, 1.3); },
  drainsoul: (l, o) => { l.mark('void', o, 1.4, 0x6a50f0, { core: 0xe8e4ff, life: 0.6 }); l.mark('skull', o, 1, 0xc8bcff, { core: WHITE, y: 1.6, life: 0.8, vy: 0.9 }); },
  spelllock: (l, o) => l.broken(o, 0x70e040, 0x60d030),
  immolate: (l, o) => { l.flames(o, 8, 0xff5a10, 0xffe090, 0.55, 0.85); l.star(o, 0xff7020, 0.9, 0xfff0b0); },
  drainlife: (l, o) => { l.mark('void', o, 1, 0x48d028, { core: 0xf0ffd0, life: 0.55 }); l.heal(l.me(), 0x70f050, 'star', 7); },
  curseofagony: (l, o) => { l.mark('void', o, 1.2, 0xa038d8, { core: 0xffc8f4, life: 0.6 }); l.mark('skull', o, 1, 0xe8a0ff, { core: 0xffd0f8, y: 2, life: 1, vy: 0.4 }); },
  seedofcorruption: (l, o, r) => { l.mark('void', { ...o, k: 1 }, r * 0.4, 0x68c028, { core: 0xf4ffb0, life: 0.55, grow: 0.4 }); l.star({ ...o, k: 1 }, FEL, 1.8, 0xf4ffc0); l.bubbles({ ...o, k: 2.4 }, 14, 0x70c828); l.ring(o, r, 0x80d838, 0.45, 0.3); },
  chaosbolt: (l, o) => { l.star(o, 0x50f030, 1.8, 0xf8ffd8); l.flames(o, 8, 0x48e028, 0xf4ffb8, 0.7, 0.95); l.fx.scorch(o.x, o.z, 1.4, 0x50e030); },
  soulfire: (l, o) => { l.star(o, 0xff5010, 2.3, 0xfff4b8); l.flames(o, 11, 0xff5010, 0xffe8a0, 1, 1.15); l.fx.scorch(o.x, o.z, 1.8, 0xff5018); l.ring(o, 4, 0xff6a20, 0.45, 0.35); },
  inferno: (l, o, r) => { l.ring(o, r, 0x60e030, 0.45, 0.35); l.star({ ...o, k: 1 }, 0x50e028, 3, 0xf4ffc0); l.flames({ ...o, k: 1 }, 10, 0x48d828, 0xf4ffb0, r * 0.55, 1.1); l.sparks(o, 26, 0x80f050, 0.5); l.fx.scorch(o.x, o.z, r * 0.8, 0x50e030); },
  // ---- the Shaman's ----
  lightningbolt: (l, o) => { l.star(o, 0x6aa8ff, 1.2); l.sparks(o, 9, 0xb8dcff); },
  frostshock: (l, o) => { l.crystals(o, 1.25, 2); },
  chainlightning: (l, o) => l.star(o, 0x80c0ff, 1),
  flameshock: (l, o) => { l.flames(o, 8, 0xff6010, 0xffe890, 0.55, 0.85); l.ring(o, 2.4, 0xff7a20, 0.35); },
  earthshock: (l, o) => { l.star(o, 0xc8b840, 1.2, 0xffffd8); l.fx.rubble.chips(o.x, o.z, 0.7, 10); l.fx.smoke.puff(o.x, o.z, 0.4, 3, l.fx.rubble.dust(), { size: 0.8, alpha: 0.45 }); },
  elemastery: (l, o) => { l.sky(o, 0x4a90ff, 1.1); l.ring(o, 3, 0x60a8ff, 0.45, 0.3); l.ready(0x60a8ff, 0xe8f4ff); },
  stormstrike: (l, o) => { l.sky(o, 0x4a90ff, 1.2); l.cut(o, 0x80b8ff, 1.5, -0.7, WHITE); l.cut(o, 0x80b8ff, 1.5, 0.8, WHITE, 0.08); l.star(o, 0x60a8ff, 1.5); l.sparks(o, 12, 0xb8dcff); },
  windshear: (l, o) => { l.mark('gust', o, 1.4, 0x90d8ff, { life: 0.5, spin: 8 }); l.broken(o, 0x90d0ff); },
  lavaburst: (l, o) => { l.star(o, 0xff6a10, 1.7, 0xfff0a0); l.flames(o, 6, 0xff5a10, 0xffe090, 0.7, 0.8); l.fx.rubble.chips(o.x, o.z, 0.8, 9); l.fx.scorch(o.x, o.z, 1.6, 0xff6010); },
  windfury: (l) => { const m = { ...l.me(), k: 1 }; l.mark('gust', m, 1.7, 0xa0e4ff, { life: 0.8, spin: 5 }); l.mark('gust', m, 2, 0xc8f0ff, { y: 0.25, flat: true, life: 0.9, spin: -6 }); l.ready(0x90dcff); },
  thunderstorm: (l, o, r) => { for (let i = 0; i < 7; i++) { const a = i / 7 * 6.28 + 0.3, k = r * (i % 2 ? 0.45 : 0.8); l.sky({ x: o.x + Math.sin(a) * k, z: o.z + Math.cos(a) * k }, i % 2 ? 0x80c0ff : 0x5090ff, 0.95, i * 0.035); } l.ring(o, r, 0x80b8ff, 0.5, 0.4); l.fx.scorch(o.x, o.z, r * 0.7, 0x80b0ff); l.fx.kick(0.3); },
  healingwave: (l) => { const m = l.me(); l.pillar(m, 0x40b8e8, 5.5, 0.95, 0.7, 0xe8fff4); l.mark('wave', { ...m, k: 1 }, 1.7, 0x60e0c0, { y: 0.2, flat: true, life: 0.7 }); l.heal(m, 0x58d8e8, 'drop', 12); },
  magmatotem: (l, o, r) => { l.ring(o, r, 0xff7a20, 0.5, 0.3); l.flames({ ...o, k: 1 }, 6, 0xff6010, 0xffe090, 0.6, 0.7); },
  healingstream: (l, o, r) => { l.ring(o, r, 0x50c8f0, 0.5, 0.3); l.heal(o, 0x60d0f0, 'drop', 9); },
  earthquake: () => {},
  // ---- the Paladin's ----
  judgement: (l, o) => { l.mark('hammer', o, 1, 0xffa226, { core: 0xfffbe0, y: 1.9, life: 0.55, vy: -1.6, turn: 0.25 }); l.mark('sun', o, 1.15, 0xffa226, { life: 0.45, delay: 0.06 }); },
  hammerjustice: (l, o) => { l.mark('hammer', o, 1.05, 0xffa226, { core: 0xfffbe0, y: 2, life: 0.8 }); l.star(o, 0xffa226, 1.3); },
  sealcommand: (l, o) => { l.pillar(o, 0xffa226, 5, 0.9, 0.5); l.mark('hammer', { ...o, k: 1 }, 1, 0xffa226, { core: 0xfffbe0, y: 2, life: 0.7 }); l.ready(0xffa226); },
  reckoning: (l, o) => { l.cut(o, 0xffa226, 1.6, -0.6); l.mark('sun', o, 1.2, 0xffa226, { life: 0.45 }); },
  hammerwrath: (l, o) => { l.star(o, 0xffc040, 2, WHITE); l.mark('sun', o, 1.6, 0xffa226, { life: 0.5 }); l.pillar(o, 0xffa226, 5, 0.9, 0.5, 0xfffbe0); l.sparks(o, 14, 0xffe890); l.ring(o, 3, 0xffa226, 0.4, 0.25); l.fx.scorch(o.x, o.z, 1.4, 0xffc040); },
  rebuke: (l, o) => { l.star(o, 0xffb43c, 0.9); l.broken(o, 0xffa226); },
  flashoflight: (l) => { const m = l.me(); l.pillar(m, 0xffb43c, 6, 0.95, 0.6); l.mark('sun', { ...m, k: 1 }, 1.1, 0xffa226, { life: 0.5, y: 1.2 }); l.heal(m, 0xffe890); },
  divinestorm: (l, o, r) => { for (const [t, c] of [[0, 0xffa226], [2.1, 0xffb43c], [4.2, 0xffa226]] as const) l.fx.slash(new THREE.Vector3(o.x, 0, o.z), t + Math.random(), 2.4, r * 0.85, c); for (let i = 0; i < 4; i++) { const a = i / 4 * 6.28 + 0.7; l.fx.marks.add('hammer', o.x + Math.sin(a) * r * 0.55, 1.5, o.z + Math.cos(a) * r * 0.55, 0.7, 0xffa226, { core: 0xfffbe0, life: 0.55, spin: 7, turn: a, delay: i * 0.03 }); } l.ring(o, r, 0xffa226, 0.4, 0.3); l.fx.embers(o.x, o.z, r * 0.8, 10, 0xffa226); },
  avengersshield: (l, _o, _r, to) => { let from = l.hand(); to.forEach((o, i) => { const t = l.chest(o)(), a = from; l.fx.beams.add('ray', () => a, () => t, 0xffa226, WHITE, 0.35, 0.3, i * 0.07); const d = 0.13; l.fx.marks.add('shield', a.x, a.y, a.z, 0.62, 0xffa226, { core: 0xfffbe0, life: d, delay: i * 0.07, vx: (t.x - a.x) / d, vz: (t.z - a.z) / d, spin: 14 }); l.mark('shield', o, 0.8, 0xffa226, { core: 0xfffbe0, life: 0.45, delay: i * 0.07 + 0.1, spin: 4 }); l.star(o, 0xffa226, 1.1, WHITE, i * 0.07 + 0.1); from = t; }); },
  exorcism: (l, o) => { l.pillar(o, 0xffb43c, 7, 1, 0.55); l.mark('sun', o, 1.6, 0xffa226, { life: 0.5 }); l.flames(o, 5, 0xffa226, 0xffffe0, 0.7, 0.8); },
  crusaderstrike: (l, o) => { l.cut(o, 0xff9c1c, 1.6, -0.7); l.cut(o, 0xffa226, 1.6, 0.8, WHITE, 0.07); l.star(o, 0xffb43c, 1.1, WHITE, 0.05); l.heal(l.me(), 0xffb43c, 'star', 5); },
  divineshield: (l, o) => { l.pillar(o, 0xffb43c, 6, 1.1, 0.6); l.ring(o, 3.4, 0xffb43c, 0.5, 0.35); l.mark('sun', { ...o, k: 1 }, 1.7, 0xffa226, { life: 0.6 }); },
  avengingwrath: (l, o) => { l.pillar(o, 0xffa226, 8, 1.2, 0.7); l.ring(o, 4, 0xffa226, 0.6, 0.4); l.mark('sun', { ...o, k: 1 }, 2.2, 0xffa226, { life: 0.6 }); l.heal(o, 0xffb43c, 'star', 12); },
  // (Thunder Clap's twins, which have nothing of its lightning.)
  fanofknives: (l, o, r) => { for (let i = 0; i < 14; i++) { const a = i / 14 * 6.28, v = r / 0.36; l.fx.marks.add('blade', o.x + Math.sin(a) * 0.6, 0.9, o.z + Math.cos(a) * 0.6, 0.85, 0xd8e4f4, { core: WHITE, life: 0.36, flat: true, turn: -a + Math.PI, vx: Math.sin(a) * v, vz: Math.cos(a) * v }); } l.ring(o, r, 0xc0d0e0, 0.35, 0.12); },
  holywrath: (l, o, r) => { l.pillar(o, 0xffa226, 7, 1.1, 0.6); l.mark('sun', { ...o, k: 1 }, r * 0.95, 0xffa226, { y: 0.2, flat: true, life: 0.6 }); l.ring(o, r, 0xffa226, 0.5, 0.4); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28; l.pillar({ x: o.x + Math.sin(a) * r * 0.65, z: o.z + Math.cos(a) * r * 0.65 }, 0xffa226, 3.6, 0.4, 0.45, WHITE, 0.05 + i * 0.02); } l.fx.embers(o.x, o.z, r * 0.8, 12, 0xffb43c); },
  roar: (l, o, r) => { l.roar(o, r, 0xd89040, 0xfff0d0); l.fx.smoke.puff(o.x, o.z, r * 0.4, 6, l.fx.rubble.dust(), { size: 1, out: 1.8, up: 0.3, alpha: 0.4 }); },
  // (Frost Trap's, sprung round them.)
  psychicscream: (l, o, r) => { l.roar(o, r, 0xa050ff, 0xf4d8ff); l.skulls(o, r, 6, 0x9a50e8, 0xffffff); l.mark('void', { ...o, k: 1 }, 1.1, VIOLET, { life: 0.45, alpha: 0.8 }); },
  howl: (l, o, r) => { l.roar(o, r, 0x8a50d8, 0xd0ff90); l.skulls(o, r, 6, 0x7a48c0, 0xa0ff50); },
  earthbind: (l, o, r) => { l.ring(o, r, 0xc8a060, 0.5, 0.35); l.fx.rubble.ring(o.x, o.z, r * 0.6, 0.75); l.fx.scorch(o.x, o.z, r * 0.6, 0xc89040); },
  // ---- the Druid's ----
  claw: (l, o) => { l.claws(o, 0xff9a40, 1.25); l.star(o, 0xffd090, 0.6); },
  pounce: (l, o) => { l.claws(o, 0xffa848, 1.5, -0.4); l.claws(o, 0xffa848, 1.3, 0.5, 0xfff0d8, 0.07); l.fx.smoke.puff(o.x, o.z, 0.5, 4, l.fx.rubble.dust(), { size: 0.85, out: 1.2, alpha: 0.42 }); },
  rake: (l, o) => { l.claws(o, 0xd82018, 1.3, 0.5, 0xffc0b0); l.blood(o, 1.1, 0.05); },
  shred: (l, o) => { l.claws(o, 0xffa030, 1.55, -0.6); l.claws(o, 0xff7030, 1.4, 0.7, 0xfff0d8, 0.08); l.blood(o, 1.1, 0.08); },
  bite: (l, o) => { l.mark('bite', o, 1.15, 0xc81414, { core: 0xfff4e0, life: 0.55 }); l.blood(o, 1.6, 0.14); },
  bash: (l, o) => { l.star(o, 0xffc060, 1.4); l.broken(o, 0xffb060); },
  mangle: (l, o) => { l.claws(o, 0xff7a20, 1.7, -0.3); l.star(o, 0xffb050, 1.2); l.blood(o, 1.2, 0.05); },
  rip: (l, o) => { l.claws(o, 0xb81014, 1.6, 0.2, 0xffa898); l.blood(o, 1.8, 0.05); l.blood(o, 1.2, 0.16); },
  frenziedregeneration: (l) => { const m = l.me(); l.pillar(m, 0x58c838, 5, 0.95, 0.65, 0xf4ffd0); l.heal(m, 0x68d040, 'leaf', 13); },
  thrash: (l, o, r) => { for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28; l.claws({ x: o.x + Math.sin(a) * r * 0.6, z: o.z + Math.cos(a) * r * 0.6, k: 1 }, 0xe83020, 1.25, -a + 0.4, 0xffd0c0, i * 0.03); } l.ring(o, r, 0xe85030, 0.4, 0.25); },
  wildcharge: (l, o) => { l.claws(o, 0xffc850, 1.6, -0.4); l.star(o, 0xffe090, 1.1); l.fx.smoke.puff(o.x, o.z, 0.6, 5, l.fx.rubble.dust(), { size: 0.95, out: 1.5, alpha: 0.45 }); },
  savageroar: (l, o) => { l.roar(o, 4, 0xff9030, 0xfff0c0); l.ready(0xffa040, 0xfff0c0); },
  // ---- the Death Knight's ----
  rimestrike: (l, o) => { l.cut(o, FROST, 1.45, -0.6); l.mark('crystal', o, 0.9, 0x8adcff, { life: 0.5, delay: 0.05 }); },
  gravegrip: (l, o) => { l.mark('void', o, 1.2, 0x7fa86a, { life: 0.5, grow: 0.3 }); l.star(o, 0xb8d8a0, 1); },
  blightstrike: (l, o) => { l.cut(o, 0x9ac840, 1.35, 0.6, 0xf0ffc0); l.bubbles(o, 8, 0x8ab838); },
  gravechill: (l, o, r) => { l.ring(o, r, 0x90dcf4, 0.5, 0.35); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.28; l.fx.marks.add('crystal', o.x + Math.sin(a) * r * 0.65, 0.5, o.z + Math.cos(a) * r * 0.65, 0.8, 0x90dcf4, { core: WHITE, life: 0.55, delay: i * 0.015 }); } },
  grimanswer: (l, o) => { l.cut(o, STEEL, 1.6, -0.5); l.cut(o, 0x9070c8, 1.3, 0.7, WHITE, 0.08); },
  reap: (l, o) => { l.cut(o, 0xc02840, 2, -0.2, 0xffd0d0); l.mark('skull', o, 0.9, 0xc8b8d8, { y: 1.8, life: 0.7, vy: 0.8 }); l.blood(o, 1.4, 0.08); },
  throttle: (l, o) => { l.mark('void', o, 0.8, 0x8a50d8, { y: 1.5, life: 0.4 }); l.broken(o, 0xb088f0); },
  gravehunger: (l, o) => { l.cut(o, 0xc02840, 1.5, 0.3, 0xffd0d0); l.fx.beams.add('drain', l.chest(o), l.hand, 0xc02840, 0xffc0c8, 0.55, 0.5); l.heal(l.me(), 0xd04058, 'drop', 8); },
  defiledground: (l, o, r) => { l.ring(o, r, 0x8a9a38, 0.5, 0.35); l.bubbles({ ...o, k: 1 }, 12, 0x8a9a38); l.skulls(o, r, 4, 0xa8b070, 0xe8ffb0); },
  boneward: (l) => { const m = l.me(); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28; l.fx.marks.add('blade', m.x + Math.sin(a) * 0.95, 1.1, m.z + Math.cos(a) * 0.95, 0.7, 0xe8e0c8, { core: WHITE, life: 0.9, turn: a, spin: 2 }); } l.ring(m, 2.4, 0xe8e0c8, 0.5); },
  hoarblast: (l, o, r) => { l.ring(o, r, FROST, 0.45, 0.35); l.star(o, FROST, 1.6); for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; l.fx.marks.add('crystal', o.x + Math.sin(a) * r * 0.4, 0.6, o.z + Math.cos(a) * r * 0.4, 0.85, 0x9ae4ff, { core: WHITE, life: 0.5, vx: Math.sin(a) * 4, vz: Math.cos(a) * 4 }); } },
  runebreaker: (l, o) => { l.cut(o, 0x60c8f0, 1.8, -0.8); l.mark('rune', o, 1.3, 0x60c8f0, { life: 0.55, delay: 0.05 }); l.fx.rubble.chips(o.x, o.z, 0.5, 6); },
  plaguebolt: (l, o) => { l.mark('void', o, 1.1, 0x7aa030, { core: 0xe8ffb0, life: 0.45 }); l.bubbles(o, 10, 0x9ac840); },
  barrowlegion: (l, o, r) => { l.roar(o, r, 0x90a860, 0xe8f0c8); l.skulls(o, r, 8, 0xa8b878, 0xd0ff80); l.fx.rubble.ring(o.x, o.z, r * 0.6, 0.7); },
  berserk: (l, o) => { l.roar(o, 4.5, 0xff4020, 0xffd0a0); l.ready(0xff5028, 0xffd0a0); },
};
/** Every ability with a look of its own as it lands (the test asks that none's left out: skillLooks.test.ts). */
export const looksOf = (id: AbilityId) => id in LAND || id in CAST;
