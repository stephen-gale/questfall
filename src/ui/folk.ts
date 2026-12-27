// The townsfolk, only for show, drawn: each settlement's own people (peoples.ts), at what they do (folkLife.ts) and what they say (folkTalk.ts), the
// flight master and his beast, and the marks over quest givers' heads.
import * as THREE from 'three';
import { blobMesh } from './gfx';
import type { Town } from '../engine/town';
import { FLIER, type Beast } from '../engine/peoples';
import type { Zone } from '../engine/world';
import { SIGHT } from './world';
import type { Vec } from '../engine/types';
import { FOLK_HEIGHT, letGoFolk, loadFolk, loop, freeFigure, makeFigure, ready, request, type Figure, type FolkKey } from './models';
import { heightAt } from './terrain';
import { dress } from './gearLook';
import { after, before, LIFE, live, pairUp, settle, type One, type You } from './folkLife';
import { greeting, lineFor } from './folkTalk';
import { loadMoves } from './moves';
import { sfx } from './audio';
import { isGuard } from '../engine/townLife';
import type { City } from '../engine/sides';
import { risenGear } from '../engine/risen';
import type { Eye } from './cull';

/** Someone out in the zone, by a landmark, with quests (a delivery's someone: State.givers' `out`/`dest`, story.ts). */
export interface Contact { giver: number; at: Vec; look: string; mark: GiverMark }

/** The flight master's beast on its roost (scripts/blender/lm_flight.py): its model, how tall it stands, how high its feet
 *  are (in the trough's hay, on top of the logs) and how far forward of the roost's middle. A bat hangs by them. */
const ROOSTED: Record<Beast, { height: number; up: number; on: number; hung?: boolean }> = {
  gryphon: { height: 2.3, up: 0.5, on: 0 }, hippogryph: { height: 2.5, up: 0.4, on: 0 }, wyvern: { height: 2.2, up: 1.62, on: 0 }, bat: { height: 2.0, up: 3.0, on: 0.75, hung: true }, dragonhawk: { height: 2.2, up: 0.72, on: 0 }, scourgegryphon: { height: 2.7, up: 0.42, on: 0 },
};
/** Skin tones (linear colour), pale to dark. */
const SKIN: [number, number, number][] = [[0.88, 0.6, 0.42], [0.8, 0.5, 0.32], [0.7, 0.42, 0.25], [0.52, 0.28, 0.15], [0.34, 0.17, 0.08], [0.2, 0.09, 0.04]];

/** Which way each bone of a sleeping bat's wing points (out, up, forward, as it would be the right way up): elbows out,
 *  wrists by its cheeks, the fingers drawn down round its body like a cloak. */
const FOLDED: [string, number, number, number][] = [['wing1', 0.8, 0.1, -0.25], ['wing2', -0.12, 0.65, 0.6], ['finger0', -0.22, -1, 0.12], ['finger1', -0.12, -1, -0.05], ['finger2', 0, -1, -0.25], ['finger3', 0.1, -1, -0.45]];
/** One of Death's Breach's put into the plate a Death Knight wakes in, most of them helmed, runeblade in hand. */
const RAISED = risenGear();
const raise = (kind: string, fig: Figure, h: number) => { if (/^folk_ebon_/.test(kind)) dress(fig, Math.floor(h * 773) % 3 ? RAISED : { ...RAISED, head: undefined }, 'two', 'dreadknight'); };
/** A bat hung up to sleep: turned upside down by its feet, its wings folded round it. */
function foldWings(fig: Figure): () => void {
  const held: { bone: THREE.Object3D; q: THREE.Quaternion }[] = [], base = new THREE.Quaternion(), now = new THREE.Quaternion(), up = new THREE.Quaternion(), turn = new THREE.Quaternion(), along = new THREE.Vector3(), to = new THREE.Vector3();
  fig.root.updateMatrixWorld(true); fig.body.getWorldQuaternion(base);
  for (const side of ['L', 'R']) for (const [name, x, y, z] of FOLDED) {
    const bone = fig.body.getObjectByName(name + side);
    if (!bone?.parent) continue;
    // (Turned the shortest way from where it points, along its own length, to where it should.)
    to.set(side === 'L' ? x : -x, y, z).normalize().applyQuaternion(base);
    along.set(0, 1, 0).applyQuaternion(bone.getWorldQuaternion(now));
    bone.quaternion.copy(bone.parent.getWorldQuaternion(up).invert().multiply(turn.setFromUnitVectors(along, to)).multiply(now));
    bone.updateMatrixWorld(true);
    held.push({ bone, q: bone.quaternion.clone() });
  }
  fig.body.rotation.z = Math.PI;
  return () => { for (const h of held) h.bone.quaternion.copy(h.q); };
}

/** Lines over their heads: how near one is to be heard (m), how long between them (s), how long each stays (s, and more by the letter), how high over them (m). */
const SAY = { near: 8, every: [16, 34], stay: 2.2, letter: 0.055, up: 0.42 } as const;

/** What floats over a quest giver, as in WoW: a gold ! (a quest to take), a gold ? (one to hand in), a grey ? (yours,
 *  not done yet), or nothing. */
export type GiverMark = '!' | '?' | 'grey?' | null;
export const MARK = { y: 2.9, size: 1.05, bob: 0.25, speed: 1.8, big: 1.35, bold: 4.5 }; // (bold: the stroke thickening the font's ! and ?, px of 96)
/** A mark's sprite scale for its texture (the ! and ? drawn with room round them; gold ones `MARK.big` bigger still). */
export const markScale = (sp: THREE.Sprite, m: Exclude<GiverMark, null>) => { const k = MARK.size * 1.5 * (m === 'grey?' ? 1 : MARK.big); sp.scale.set(k, k * 1.5, 1); };
/** The green of a flight master with a flight path to teach you (light, mid, dark). */
export const FLIGHT_NEW = ['#b8ff8a', '#3fdc3a', '#1d8a1a'] as const;
const markTex = new Map<string, THREE.Texture>();
export function markTexture(m: Exclude<GiverMark, null> | 'wing' | 'newwing') {
  let t = markTex.get(m);
  if (t) return t;
  const c = document.createElement('canvas'); c.width = 64; c.height = 96;
  const g = c.getContext('2d')!;
  if (m === 'wing' || m === 'newwing') {
    // The flight master's mark: a gold wing, its leading edge sweeping up to the tip and its feathers scalloped
    // underneath (lifted by a soft shadow, as the ! and ?); green while he has a flight path to teach you (as WoW's).
    g.beginPath(); g.moveTo(8, 50); g.quadraticCurveTo(22, 10, 60, 12);
    g.quadraticCurveTo(58, 26, 50, 28); g.quadraticCurveTo(52, 40, 40, 42); g.quadraticCurveTo(40, 54, 28, 56); g.quadraticCurveTo(24, 68, 12, 66); g.closePath();
    const grad = g.createLinearGradient(0, 12, 0, 70), [hi, mid, lo] = m === 'newwing' ? FLIGHT_NEW : ['#fff27a', '#ffd200', '#c88a00'];
    grad.addColorStop(0, hi); grad.addColorStop(0.55, mid); grad.addColorStop(1, lo);
    g.save(); g.shadowColor = '#000000d0'; g.shadowBlur = 7; g.shadowOffsetY = 2; g.fillStyle = grad; g.fill(); g.restore(); // (a soft shadow, no dark outline: Steve 2026-12-18)
    g.strokeStyle = '#6a4a0a80'; g.lineJoin = 'round'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(18, 44); g.lineTo(50, 28); g.moveTo(18, 50); g.lineTo(40, 42); g.moveTo(16, 56); g.lineTo(28, 56); g.stroke(); // (the feathers' lines)
    t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
    markTex.set(m, t);
    return t;
  }
  // (The ! and ?: drawn in a canvas half as big again as the wing's, room round them for the gold ones' glow, so a new
  // player can't miss them: Steve's kids, 2026-12-19. The font's heaviest weight, thickened further by a stroke in the
  // same gold: Steve 2026-12-20 wanted it bolder; a hand-drawn ? looked droopy.)
  c.width = 96; c.height = 144;
  const ch = m[m.length - 1];
  g.font = '900 92px "Arial Black", Impact, system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.lineJoin = 'round'; g.lineWidth = MARK.bold;
  const grad = g.createLinearGradient(0, 30, 0, 118);
  if (m === 'grey?') { grad.addColorStop(0, '#d8d8d8'); grad.addColorStop(1, '#8a8a8a'); } else { grad.addColorStop(0, '#fff27a'); grad.addColorStop(0.55, '#ffd200'); grad.addColorStop(1, '#c88a00'); }
  // (The dot drawn apart from the rest: the stroke would join them, so the glyph is cut at the gap above its dot, found
  // in whatever font the device has, and the dot nudged down clear of it: Steve 2026-12-20.)
  const cut = dotGap(ch, g.font), drop = MARK.bold + 6, canvas = () => { const k = document.createElement('canvas'); k.width = 96; k.height = 144; return k; };
  const shape = canvas(), sg = shape.getContext('2d')!;
  for (const top of [true, false]) {
    const part = canvas(), pg = part.getContext('2d')!; // (the part, filled; then thickened by stamping it round a ring, as a stroke would be)
    pg.font = g.font; pg.textAlign = 'center'; pg.textBaseline = 'middle'; pg.fillStyle = '#fff';
    pg.beginPath(); if (top) pg.rect(0, 0, 96, cut); else pg.rect(0, cut, 96, 144); pg.clip(); pg.fillText(ch, 48, 66);
    const r = MARK.bold / 2, dy = top ? 0 : drop;
    sg.drawImage(part, 0, dy); for (let i = 0; i < 16; i++) sg.drawImage(part, Math.cos(i * Math.PI / 8) * r, dy + Math.sin(i * Math.PI / 8) * r);
  }
  sg.globalCompositeOperation = 'source-in'; sg.fillStyle = grad; sg.fillRect(0, 0, 96, 144);
  const draw = () => g.drawImage(shape, 0, 0);
  if (m !== 'grey?') { g.shadowColor = '#ffd200'; g.shadowBlur = 18; draw(); draw(); } // (a gold glow)
  g.shadowColor = '#000000d8'; g.shadowBlur = 8; g.shadowOffsetY = 2; draw(); draw();
  g.shadowColor = 'transparent'; draw(); // (once more without the shadow, so the stroke and the fill read as one)
  t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  markTex.set(m, t);
  return t;
}

/** The middle of the gap between a ! or ? and its dot, in the mark's 96 × 144 canvas (the glyph drawn at 48, 66). */
function dotGap(ch: string, font: string) {
  const c = document.createElement('canvas'); c.width = 96; c.height = 144;
  const g = c.getContext('2d', { willReadFrequently: true })!; g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#fff'; g.fillText(ch, 48, 66);
  const px = g.getImageData(0, 0, 96, 144).data, inked = (y: number) => { for (let x = 0; x < 96; x++) if (px[(y * 96 + x) * 4 + 3] > 40) return true; return false; };
  let y = 143; while (y > 0 && !inked(y)) y--; // (the dot's foot,
  while (y > 0 && inked(y)) y--;              //  up through the dot,
  const below = y; while (y > 0 && !inked(y)) y--; // up through the gap)
  return y > 0 ? Math.round((y + below) / 2) : 104;
}

export class Folk {
  readonly group = new THREE.Group();
  private list: One[] = [];
  private frameN = 0;
  private town: { x: number; z: number; folk: Town['folk'] } | null = null;
  private reach = 0; // (half the town's width: they show from anywhere in it)
  /** The givers' marks, one sprite each (made with the town; shown as their quests stand). */
  private marks: THREE.Sprite[] = [];
  private want: GiverMark[] = [];
  /** The flight master's wing, and whether it's green (a flight path to learn). */
  private wing: THREE.Sprite | null = null;
  private flightNew = false;
  private flightOff = false;
  /** The flight master's beast on its roost (if the town has one). */
  private mount: Figure | null = null;
  /** Holds a hung bat's wings folded (its clips are all for the wing). */
  private hung: (() => void) | null = null;

  /** Those out in the zone (drawn wherever you are, not only near the settlement). */
  readonly away = new THREE.Group();
  private out: { giver: number; key: string; fig: Figure | null; mark: THREE.Sprite; at: Vec; yaw: number }[] = [];

  constructor(scene: THREE.Scene) { scene.add(this.group); scene.add(this.away); }

  /** Who's out in the zone just now, and what they have over their heads. */
  setContacts(list: Contact[]) {
    for (const o of [...this.out]) {
      const c = list.find(c => c.giver === o.giver && `${c.look}@${c.at.x.toFixed(1)},${c.at.z.toFixed(1)}` === o.key);
      if (c) { const m = c.mark; o.mark.visible = !!m; if (m && o.mark.material.map !== markTexture(m)) { o.mark.material.map = markTexture(m); o.mark.material.needsUpdate = true; markScale(o.mark, m); } continue; }
      if (o.fig) { this.away.remove(o.fig.root); freeFigure(o.fig.root); }
      this.away.remove(o.mark); this.out.splice(this.out.indexOf(o), 1);
    }
    for (const c of list) {
      const key = `${c.look}@${c.at.x.toFixed(1)},${c.at.z.toFixed(1)}`;
      if (this.out.some(o => o.key === key && o.giver === c.giver)) continue;
      const mark = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false, depthTest: false }));
      mark.scale.set(MARK.size, MARK.size * 1.5, 1); mark.renderOrder = 5; mark.position.set(c.at.x, MARK.y, c.at.z);
      mark.visible = !!c.mark; if (c.mark) { mark.material.map = markTexture(c.mark); markScale(mark, c.mark); }
      this.away.add(mark);
      const o = { giver: c.giver, key, fig: null as Figure | null, mark, at: { ...c.at }, yaw: 0 };
      this.out.push(o);
      void loadFolk(import.meta.env.BASE_URL, [c.look as FolkKey]).then(() => {
        if (!this.out.includes(o) || !ready(c.look as FolkKey)) return;
        const race = FOLK_HEIGHT[c.look.split('_')[2] ?? ''];
        const fig = makeFigure(c.look as FolkKey, race ?? 1.75); raise(c.look, fig, c.giver / 3);
        for (const m of fig.materials) if (m.name === 'Skin') m.color.setRGB(...SKIN[(c.giver * 3 + 1) % SKIN.length]);
        fig.root.position.set(c.at.x, 0, c.at.z); fig.root.add(blobMesh(0.4));
        loop(fig, 'Idle', 0);
        o.fig = fig; this.away.add(fig.root);
      });
    }
  }

  /** Someone out in the zone drawn nearest a point on the screen (their giver's index), for tapping them. */
  contactAt(x: number, y: number, camera: THREE.Camera, w: number, h: number): number | null {
    let best: number | null = null, bd = 48;
    for (const o of this.out) for (const up of [0.9, MARK.y]) {
      const p = new THREE.Vector3(o.at.x, heightAt(o.at.x, o.at.z) + up, o.at.z).project(camera);
      if (p.z > 1) continue;
      const d = Math.hypot((p.x + 1) / 2 * w - x, (1 - p.y) / 2 * h - y);
      if (d < bd) { bd = d; best = o.giver; }
    }
    return best;
  }

  /** A new run's town: its folk come in once their models have loaded. */
  private ready: Promise<void> = Promise.resolve();
  /** Resolves once the current town's folk are standing in it. */
  get loaded() { return this.ready; }

  reset(z: Zone, city?: City) {
    const town: { x: number; z: number; folk: Town['folk'] } = z.town ?? { x: z.flight.at.x, z: z.flight.at.z, folk: [{ kind: FLIER[0], at: z.flight.at, face: z.flight.face, flight: true }] };
    this.town = town; this.whole = z.town ?? null; this.place = { zone: z.kind, city: z.kind === 'town' ? city : undefined }; this.hush(); this.reach = z.town ? Math.hypot(z.town.wide, z.town.deep) / 2 : 0;
    for (const o of this.list) { this.group.remove(o.fig.root); freeFigure(o.fig.root); }
    for (const m of this.marks) this.group.remove(m);
    for (const w of this.group.children.filter(o => o.name === 'flight')) { this.group.remove(w); freeFigure(w); } // (the flight master's wing)
    if (this.mount) { this.group.remove(this.mount.root); freeFigure(this.mount.root); this.mount = null; } this.hung = null;
    this.list = []; this.marks = []; this.wing = null;
    // The flight master's beast on its roost beside him (Steve, 2026-12-17; each people's own, 2026-12-24: peoples.ts, the
    // roost the town's own piece): idling, its feet in the hay or on the logs, or hung from them. Not one of the folk: it
    // doesn't turn to look at you or walk.
    const roost = z.flight.roost, beast = z.flight.beast ?? 'gryphon';
    const turn = this.turn; if (roost) void request([beast]).then(() => {
      if (this.turn !== turn + 1) return;
      const fig = makeFigure(beast, ROOSTED[beast].height), r = ROOSTED[beast];
      fig.root.position.set(roost.at.x + Math.sin(roost.face) * r.on, r.up, roost.at.z + Math.cos(roost.face) * r.on); fig.root.rotation.y = roost.face;
      loop(fig, 'Idle', 0); fig.mixer.update(Math.random() * 2);
      this.hung = r.hung ? foldWings(fig) : null;
      this.group.add(fig.root); this.mount = fig;
    });
    const now = ++this.turn;
    this.ready = Promise.all([loadMoves(), loadFolk(import.meta.env.BASE_URL, [...town.folk.map(f => f.kind as FolkKey), 'folk_guard_human', 'folk_man_human'])]).then(() => {
      if (this.turn !== now) return; // (another town meanwhile, or this one asked for twice: once they're in, that's all of them)
      letGoFolk([...town.folk.map(f => f.kind as FolkKey), 'folk_guard_human', 'folk_man_human']); // (the last settlement's)
      const by: One[] = [];
      for (const [k, f] of town.folk.entries()) {
        if (!ready(f.kind as FolkKey)) continue; // (its file wouldn't come)
        const h = ((f.at.x * 7.3 + f.at.z * 3.1) % 1 + 1) % 1, race = FOLK_HEIGHT[f.kind.split('_')[2] ?? ''];
        const fig = makeFigure(f.kind as FolkKey, f.kind === 'folk_guard_human' ? 1.9 : race ? race * (0.96 + h * 0.08) : 1.6 + h * 0.2); raise(f.kind, fig, h);
        // (The models' skin is left near black, to be set: a range of skin tones.)
        const tone = SKIN[Math.floor(h * 997) % SKIN.length];
        for (const m of fig.materials) if (m.name === 'Skin') m.color.setRGB(tone[0], tone[1], tone[2]);
        fig.root.position.set(f.at.x, 0, f.at.z); fig.root.rotation.y = f.face;
        fig.root.add(blobMesh(0.4)); // (a soft shadow under them: gfx.ts)
        this.group.add(fig.root);
        const o = by[k] = settle(fig, f, k); if (f.with !== undefined) o.lead = by[f.with];
        this.list.push(o);
        if (f.flight) {
          const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: markTexture('wing'), transparent: true, depthWrite: false, depthTest: false }));
          sp.scale.set(MARK.size * 1.3, MARK.size * 1.95, 1); sp.renderOrder = 5; sp.position.set(f.at.x, MARK.y, f.at.z); sp.name = 'flight';
          this.group.add(sp); this.wing = sp;
        }
        if (f.giver !== undefined) {
          const sp = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false, depthTest: false }));
          sp.scale.set(MARK.size, MARK.size * 1.5, 1); sp.renderOrder = 5; sp.position.set(f.at.x, MARK.y, f.at.z);
          this.marks[f.giver] = sp; this.group.add(sp);
        }
      }
      pairUp(this.list);
      this.setMarks(this.want); this.setFlightNew(this.flightNew);
    });
  }

  /** The flight master's wing: green while he has a flight path to teach you, gold once you know it; hidden while he's off (a new character's first board comes first). */
  setFlightNew(fresh: boolean, hidden = this.flightOff) {
    this.flightNew = fresh; this.flightOff = hidden;
    if (this.wing) this.wing.visible = !hidden;
    const map = markTexture(fresh ? 'newwing' : 'wing');
    if (this.wing && this.wing.material.map !== map) { this.wing.material.map = map; this.wing.material.needsUpdate = true; }
  }

  /** What each giver has over their head. */
  setMarks(marks: GiverMark[]) {
    this.want = marks;
    this.marks.forEach((sp, k) => {
      const m = marks[k] ?? null;
      sp.visible = !!m;
      if (m && sp.material.map !== markTexture(m)) { sp.material.map = markTexture(m); sp.material.needsUpdate = true; markScale(sp, m); }
    });
  }

  /** The giver drawn nearest a point on the screen (within 48 px of their body), for tapping one to speak to them; or
   *  'flight', the flight master. */
  giverAt(x: number, y: number, camera: THREE.Camera, w: number, h: number): number | 'flight' | null {
    let best: number | 'flight' | null = null, bd = 48;
    for (const o of this.list) {
      if (o.giver === undefined && !o.flight) continue;
      for (const up of [0.9, MARK.y]) {
        const p = new THREE.Vector3(o.at.x, up, o.at.z).project(camera);
        if (p.z > 1) continue;
        const d = Math.hypot((p.x + 1) / 2 * w - x, (1 - p.y) / 2 * h - y);
        if (d < bd) { bd = d; best = o.flight ? 'flight' : o.giver!; }
      }
    }
    return best;
  }

  /** Only those on the screen drawn (cull.ts). */
  cull(eye: Eye) {
    for (const o of this.out) if (o.fig) eye.figure(o.fig.root, o.fig.reach);
    if (!this.group.visible) return;
    for (const o of this.list) if (o.inside) o.fig.root.visible = false; else eye.figure(o.fig.root, o.fig.reach);
    if (this.mount) eye.figure(this.mount.root, this.mount.reach);
  }

  /** The townsman or woman drawn nearest a point on the screen: they stop, turn to you and greet you. False: nobody there, or too far off to speak to. */
  greetAt(x: number, y: number, camera: THREE.Camera, w: number, h: number, me: Vec, far: number): boolean {
    let best: One | null = null, bd = 34;
    if (this.group.visible) for (const o of this.list) {
      if (o.flight || o.giver !== undefined || !o.fig.root.visible || Math.hypot(o.at.x - me.x, o.at.z - me.z) > far) continue;
      const p = this.over(o, o.fig.tall * 0.55, camera, w, h), d = Math.hypot(p.x - x, (p.y - y) * 0.8); if (d < bd) { bd = d; best = o; }
    }
    if (!best) return false;
    best.greet = 3.2; this.say(best, greeting(best.kind, this.said++));
    return true;
  }
  /** Whoever you've just beaten: the talk of the town for a few lines. */
  news(slain: string) { this.slain = { name: slain, left: 3 }; this.next = Math.min(this.next, 3); }
  private turn = 0; // (which asking this is)
  private slain: { name: string; left: number } | null = null;
  private whole: Town | null = null;
  private place: { zone: string; city?: City } = { zone: '' };
  private bubble: HTMLElement | null = null;
  private speaker: { o: One; left: number } | null = null;
  private next = 6;
  private said = Math.floor(Math.random() * 40);
  private readonly pt = new THREE.Vector3();
  /** Where a point `up` m over someone is on the screen. */
  private over(o: One, up: number, camera: THREE.Camera, w: number, h: number) { const x = o.at.x + o.off.x, z = o.at.z + o.off.z, p = this.pt.set(x, heightAt(x, z) + up, z).project(camera); p.x = (p.x + 1) / 2 * w; p.y = (1 - p.y) / 2 * h; return p; }
  private hush() { this.speaker = null; if (this.bubble) this.bubble.hidden = true; }
  private say(o: One, text: string) {
    if (!this.bubble) { this.bubble = document.createElement('div'); this.bubble.className = 'say'; document.getElementById('pops')?.append(this.bubble); }
    this.bubble.textContent = text; this.bubble.hidden = false; this.speaker = { o, left: SAY.stay + text.length * SAY.letter };
  }
  /** The line being said, kept over whoever says it; and now and then another, from someone near you. */
  speak(dt: number, camera: THREE.Camera, w: number, h: number, you: You) {
    const s = this.speaker;
    if (s) {
      s.left -= dt; const gone = s.left <= 0 || !s.o.fig.root.visible || !this.group.visible || Math.hypot(s.o.at.x - you.at.x, s.o.at.z - you.at.z) > SAY.near * 1.6;
      if (gone) { this.hush(); return; }
      const p = this.over(s.o, (s.o.job === 'sit' ? s.o.fig.tall * 0.8 : s.o.fig.tall) + SAY.up, camera, w, h); this.bubble!.style.transform = `translate(${Math.max(84, Math.min(w - 84, p.x)).toFixed(1)}px, ${p.y.toFixed(1)}px) translate(-50%, -100%)`;
      return;
    }
    if (!this.group.visible || !you.quiet || (this.next -= dt) > 0) return;
    const near = this.list.filter(o => !o.flight && o.giver === undefined && !o.inside && o.fig.root.visible && Math.hypot(o.at.x - you.at.x, o.at.z - you.at.z) < SAY.near), o = near[Math.floor(Math.random() * near.length)];
    if (!o) { this.next = 2; return; }
    this.next = SAY.every[0] + Math.random() * (SAY.every[1] - SAY.every[0]);
    const news = this.slain; if (news && --news.left <= 0) this.slain = null;
    this.say(o, lineFor(this.place, isGuard(o.kind), this.said++, news?.name));
  }

  update(dt: number, you: You, now: number) {
    const me = you.at;
    // (Only near the town: out of sight, they wait.)
    // (Those out in the zone: they turn to you as you come near, their marks bobbing.)
    for (const o of this.out) {
      o.mark.position.y = MARK.y + Math.sin(now * MARK.speed + o.giver) * MARK.bob;
      if (!o.fig) continue;
      const dx = me.x - o.at.x, dz = me.z - o.at.z, d = Math.hypot(dx, dz);
      if (d > 70) continue;
      if (d < LIFE.look * 1.5) { let diff = Math.atan2(dx, dz) - o.yaw; diff = Math.atan2(Math.sin(diff), Math.cos(diff)); o.yaw += diff * Math.min(1, dt * 6); }
      o.fig.root.rotation.y = o.yaw; if (o.fig.root.visible) o.fig.mixer.update(dt);
    }
    this.group.visible = !!this.town && Math.hypot(me.x - this.town.x, me.z - this.town.z) < 60 * SIGHT.k + this.reach;
    if (!this.group.visible) return;
    this.marks.forEach((sp, k) => { if (sp) sp.position.y = MARK.y + Math.sin(now * MARK.speed + k) * MARK.bob; });
    this.frameN++;
    for (const [k, o] of this.list.entries()) {
      const d = Math.hypot(me.x - o.at.x, me.z - o.at.z);
      live(o, dt, this.whole, this.list, you, now, (what, near) => sfx.work(what, near));
      o.fig.root.position.set(o.at.x + o.off.x, 0, o.at.z + o.off.z); o.fig.root.rotation.y = o.yaw;
      // (Far from you, their animation is stepped every second or fourth frame with the time saved up, as the mobs':
      // a city full of them cost a slower tablet much of its frame.)
      const every = d > 60 ? 4 : d > 35 ? 2 : 1; o.animDt = (o.animDt ?? 0) + dt;
      if (o.fig.root.visible && (this.frameN + k) % every === 0) { before(o); o.fig.mixer.update(o.animDt); after(o); o.animDt = 0; }
    }
    if (this.mount?.root.visible) { this.mount.mixer.update(dt * (this.hung ? 0.25 : 1)); this.hung?.(); }
  }
}
