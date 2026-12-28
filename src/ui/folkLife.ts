// How the townsfolk go about their day (Steve 2026-12-27; who does what and where is src/engine/townLife.ts): work and rests from it, errands to a door, a stall
// or someone they know, a guard's beat; stepping round you and one another; and what they do as you come by, each in their own way: a glance, a nod, a turn, nothing at all,
// a guard's salute to a seasoned fighter. Never a wave or a cheer (Steve 2026-12-16).
import * as THREE from 'three';
import { isFree, isGuard, nearFree, placesOf, wayTo, type Job, type Place } from '../engine/townLife';
import type { Town } from '../engine/town';
import type { Vec } from '../engine/types';
import { loop, type Figure } from './models';
import { moveOf } from './moves';
import { propGroup } from './world';

/** Walking pace (m/s); how near you are when they notice (m), and how far you go before they'd notice again; how far they step aside, for you and for your mount; from what level a
 *  guard salutes, and how long till the next (s); how high a seat is (m); how far off a blow of work is heard (m);
 *  how fast they go in out of the rain (m/s), how long till the last of them makes a move, and how long after it they come out (s). */
export const LIFE = { walk: 1.2, look: 6, forget: 10, aside: 0.75, mounted: 1.25, salute: 40, saluted: 45, seat: 0.46, heard: 13, hurry: 2.2, notice: 7, linger: [2, 18] } as const;
/** Each job's move, how long at it and how long at rest (s), what they do meanwhile, and what's in their hand. */
const WORK: Partial<Record<Job, { move: string; at: [number, number]; rest: string; off: [number, number]; tool?: string; blow?: 'anvil' | 'block' }>> = {
  smith: { move: 'Hammering', at: [6, 11], rest: 'Idle', off: [3, 6], tool: 'lm_tl_hammer', blow: 'anvil' },
  chop: { move: 'Chopping', at: [7, 12], rest: 'Idle', off: [4, 7], tool: 'lm_tl_axe', blow: 'block' },
  sweep: { move: 'Working_C', at: [7, 14], rest: 'Holding_A', off: [3, 6], tool: 'lm_tl_broom' },
  stall: { move: 'Interact', at: [1.2, 1.2], rest: 'Idle', off: [6, 13] },
};

/** You, as they see you. */
export interface You { at: Vec; mounted: boolean; level: number; /** Raining on you all. */ rain: boolean }
interface Nod { head: THREE.Object3D; held: THREE.Quaternion; chain: THREE.Object3D[]; on: boolean; yaw: number; pitch: number }
interface Arm { bones: THREE.Object3D[]; held: THREE.Quaternion[]; on: boolean }

/** One of them. */
export interface One {
  giver?: number; flight?: boolean; fig: Figure; kind: string; at: Vec; face: number; yaw: number; idle: string; animDt?: number;
  job?: Job; beat?: Vec[]; dir: 1 | -1; walks: boolean; lead?: One; talk: boolean; seed: number;
  /** Where they're bound, what's there, how long they've still to stay, and whether they're indoors. */
  route: Vec[]; bound?: Place & { friend?: One }; wait: number; going?: 'in' | 'out'; inside: boolean;
  /** One of WoW's own: what they're called (cityPeople.ts). */
  named?: { name: string; title?: string };
  /** How far aside they've stepped. */
  off: Vec;
  busy: boolean; clock: number; beatAt: number;
  way: 'glance' | 'nod' | 'turn' | 'none'; noticed: number; near: boolean; salute: number; saluted: number;
  nod: Nod | null; arm: Arm | null;
  /** How far they were lifted on to their seat. */
  raised: number;
  /** In out of the rain: how long till they make a move (s), whether they're off yet, and what they were at, if they weren't walking about. */
  dry?: { wait: number; off: boolean; was?: { at: Vec; face: number; job?: Job; talk: boolean } };
}

const some = (o: One) => { o.seed = (o.seed * 16807) % 2147483647; return o.seed / 2147483647; }, among = (o: One, [a, b]: readonly [number, number]) => a + (b - a) * some(o);
const Y = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3(1, 0, 0), q = new THREE.Quaternion(), r = new THREE.Quaternion(), up = new THREE.Quaternion(), v = new THREE.Vector3(), w = new THREE.Vector3();
const turnTo = (a: number, b: number) => Math.atan2(Math.sin(b - a), Math.cos(b - a)), gap = (a: Vec, b: Vec) => Math.hypot(a.x - b.x, a.z - b.z);
const bone = (f: Figure, name: string) => f.body.getObjectByName(name) ?? f.body.getObjectByName(name.replace('.', ''));

function nodOf(f: Figure): Nod | null {
  const head = bone(f, 'head'); if (!head) return null;
  const chain: THREE.Object3D[] = []; for (let o = head.parent; o && o !== f.root; o = o.parent) chain.unshift(o);
  return { head, held: new THREE.Quaternion(), chain, on: false, yaw: 0, pitch: 0 };
}
const armOf = (f: Figure): Arm | null => { const bones = ['upperarm.l', 'lowerarm.l'].map(n => bone(f, n)); return bones.every(b => !!b) ? { bones: bones as THREE.Object3D[], held: bones.map(() => new THREE.Quaternion()), on: false } : null; };
/** The fist to the heart: which way the left upper arm and forearm point (left, up, ahead). */
const SALUTE: [number, number, number][] = [[0.42, -0.75, 0.5], [-0.8, 0.52, 0.3]];

/** When a working move's blow lands: the moment the tool's hand is lowest (share of the clip), found once for each. */
const lows = new Map<string, number>();
function lowOf(f: Figure, name: string) {
  const id = `${f.key}|${name}`; let at = lows.get(id); if (at !== undefined) return at;
  const a = moveOf(f, name), hand = bone(f, 'hand.r'); if (!a || !hand) return 0.5;
  const was = a.time, T = a.getClip().duration; let y = 9; at = 0.5;
  for (let k = 0; k < 16; k++) { a.time = T * k / 16; f.mixer.update(0); hand.updateWorldMatrix(true, false); v.setFromMatrixPosition(hand.matrixWorld); if (v.y < y) { y = v.y; at = k / 16; } }
  a.time = was; f.mixer.update(0); lows.set(id, at);
  return at;
}

/** Someone set down in the town, at whatever they do. */
export function settle(fig: Figure, f: Town['folk'][number], k: number): One {
  const h = ((f.at.x * 7.3 + f.at.z * 3.1) % 1 + 1) % 1, idles = ['Idle', ...['UAL_Idle', 'UAL_Idle_Talk'].filter(c => fig.actions[c])], n = (k * 0.37 + h) % 1;
  const o: One = {
    giver: f.giver, flight: f.flight, named: f.named, fig, kind: f.kind, at: { ...f.at }, face: f.face, yaw: f.face, idle: f.talk ? 'Idle' : idles[Math.floor(h * 31) % idles.length], job: f.job, dir: 1, walks: !!f.walk, talk: !!f.talk, seed: 1 + Math.floor((h * 9973 + k * 131) % 9999) * 7,
    route: [], wait: 0, inside: false, off: { x: 0, z: 0 }, busy: false, clock: 0, beatAt: 0, way: f.job === 'sit' || f.job === 'guard' || f.walk ? (n < 0.6 ? 'glance' : n < 0.85 ? 'nod' : 'none') : n < 0.38 ? 'glance' : n < 0.6 ? 'nod' : n < 0.8 ? 'turn' : 'none',
    noticed: -1, near: false, salute: -1, saluted: 0, nod: nodOf(fig), arm: isGuard(f.kind) ? armOf(fig) : null, raised: 0,
  };
  if (f.walk && f.job === 'guard' && f.walk.length > 1) { o.beat = f.walk; o.route = f.walk.slice(1); }
  const work = f.job && WORK[f.job], hand = bone(fig, 'handslot.r');
  if (work?.tool && hand) void propGroup(work.tool).then(g => hand.add(g)).catch(() => {});
  if (f.walk && !f.job && /_(goodwife|woman|lass|cook|worker)_/.test(f.kind) && k % 3 === 0 && hand) void propGroup('lm_tl_basket').then(g => hand.add(g)).catch(() => {});
  loop(fig, f.walk ? 'Walking_A' : f.job === 'sit' ? 'Sit_Chair_Idle' : o.idle, 0);
  fig.mixer.update(some(o) * 2); // (not all in step)
  if (f.job === 'sit') { const hips = bone(fig, 'hips'); if (hips) { fig.root.updateMatrixWorld(true); fig.body.position.y += o.raised = LIFE.seat + 0.1 * fig.tall / 1.8 - (v.setFromMatrixPosition(hips.matrixWorld).y - fig.root.position.y); } }
  return o;
}
/** Those who stand face to face are talking. */
export function pairUp(list: One[]) { for (const o of list) if (!o.walks && !o.job && !o.flight) for (const p of list) if (p !== o && !p.walks && !p.job && gap(o.at, p.at) < 1.9 && Math.abs(turnTo(o.face, Math.atan2(p.at.x - o.at.x, p.at.z - o.at.z))) < 0.7) o.talk = true; }

/** Somewhere to go next: a word with someone standing about, or one of the town's places. */
function errand(o: One, t: Town, list: One[]) {
  const all = placesOf(t);
  for (let k = 0; k < 4; k++) {
    let to: One['bound'];
    if (some(o) < 0.25) {
      const f = list[Math.floor(some(o) * list.length)]; if (f === o || f.walks || f.flight || f.job === 'sit' || f.job === 'smith' || f.job === 'chop' || f.talk) continue;
      const a = f.job === 'stall' || f.job === 'guard' ? f.face : f.yaw, at = nearFree(t, { x: f.at.x + Math.sin(a) * 1.25, z: f.at.z + Math.cos(a) * 1.25 }, 0.6); if (!at) continue;
      to = { at, face: Math.atan2(f.at.x - at.x, f.at.z - at.z), friend: f };
    } else to = all[Math.floor(some(o) * all.length)];
    if (!to || gap(to.at, o.at) < 4 || list.some(p => p !== o && p.bound && gap(p.bound.at, to!.at) < 1) || list.some(p => !p.walks && p !== to!.friend && gap(p.at, to!.at) < 0.9)) continue;
    const route = wayTo(t, o.at, to.at); if (!route) continue;
    o.route = route; o.bound = to; return;
  }
  o.wait = 3; loop(o.fig, o.idle);
}

/** Whether they've nothing to keep them out in the rain (Steve 2026-12-28: "only have the people working out"): whoever has work, a watch to keep, quests or a gryphon stays, and so do a city's leaders, for you to find. */
export const isIdle = (o: { flight?: boolean; giver?: number; job?: Job; named?: unknown }) => !o.flight && !o.named && o.giver === undefined && (!o.job || o.job === 'sit');
/** Up from their seat, or from their talk, to walk; and back to it. */
function rise(o: One) { o.dry!.was = { at: { ...o.at }, face: o.face, job: o.job, talk: o.talk }; o.fig.body.position.y -= o.raised; o.job = undefined; o.talk = o.busy = false; o.walks = true; o.wait = 0; }
function resume(o: One) {
  const was = o.dry!.was!; o.dry = undefined; o.at = { ...was.at }; o.face = was.face; o.job = was.job; o.talk = was.talk; o.fig.body.position.y += o.raised; o.walks = o.inside = false; o.route = []; o.bound = o.going = undefined; o.wait = 0;
  loop(o.fig, o.job === 'sit' ? 'Sit_Chair_Idle' : o.idle, 0.3);
}
/** The way to the nearest door. */
function inside(o: One, t: Town) {
  for (const p of placesOf(t).filter(p => p.in).sort((a, b) => gap(a.at, o.at) - gap(b.at, o.at)).slice(0, 3)) { const route = wayTo(t, o.at, p.at); if (route) { o.route = route; o.bound = p; o.wait = 0; return true; } }
  return false;
}
/** The rain coming on and going off, for one with nothing to do in it: in at the nearest door, and out again to what they were at. */
function shelter(o: One, dt: number, t: Town, rain: boolean) {
  if (rain) {
    o.dry ??= { wait: some(o) * LIFE.notice, off: false };
    if (o.inside) { o.dry.off = true; o.wait = among(o, LIFE.linger); return; } // (and stay in till it's over)
    if (o.going || (o.dry.off && o.bound?.in) || (o.dry.wait -= dt) > 0) return;
    if (!o.walks) rise(o);
    if (inside(o, t)) o.dry.off = true; else o.dry.wait = 5;
  } else if (o.dry && !o.inside && !o.going) {
    // (Out again, or never in: back to their place.)
    const was = o.dry.was; if (!was) { o.dry = undefined; return; }
    if (o.bound?.at !== was.at) { o.wait = 0; o.route = [...(wayTo(t, o.at, was.at) ?? []), was.at]; o.bound = { at: was.at, face: was.face }; }
    else if (!o.route.length) resume(o);
  }
}
/** As you come to a town: those who'd be in are in, and those who'd be out are out. */
export function atOnce(o: One, t: Town | null, rain: boolean) {
  if (!t || !isIdle(o)) return;
  if (!rain) { if (o.dry?.was) resume(o); return; }
  if (o.inside) return;
  o.dry ??= { wait: 0, off: false }; if (!o.walks) rise(o);
  if (!o.going && !inside(o, t)) return;
  o.dry.off = true; o.going = undefined; o.route = []; o.inside = true; o.at = { ...(o.bound!.in ?? o.bound!.at) }; o.wait = among(o, LIFE.linger);
}

/** Step them on by `dt`. `sound`: a blow of someone's work heard, how near (0 to 1). Returns whether their animation need be stepped at all. */
export function live(o: One, dt: number, t: Town | null, list: One[], you: You, now: number, sound: (what: 'anvil' | 'block', near: number) => void) {
  const dx = you.at.x - o.at.x, dz = you.at.z - o.at.z, d = Math.hypot(dx, dz); let want = o.face, moving = false; if (t && (you.rain || o.dry) && isIdle(o)) shelter(o, dt, t, you.rain); const pace = you.rain && o.dry?.off ? LIFE.hurry : LIFE.walk;
  if (o.lead) {
    // The second of a pair on patrol keeps by the first's side; behind, where there's no room.
    const l = o.lead, s = { x: l.at.x - Math.cos(l.yaw) * 1.05, z: l.at.z + Math.sin(l.yaw) * 1.05 }, to = t && !isFree(t, s.x, s.z) ? { x: l.at.x - Math.sin(l.yaw) * 1.3, z: l.at.z - Math.cos(l.yaw) * 1.3 } : s;
    const g = gap(to, o.at), step = Math.min(g, LIFE.walk * (g > 0.5 ? 1.5 : 1.05) * dt); moving = l.wait <= 0 ? g > 0.02 : g > 0.3;
    if (moving && g > 0.001) { o.at.x += (to.x - o.at.x) / g * step; o.at.z += (to.z - o.at.z) / g * step; }
    want = g > 0.6 ? Math.atan2(to.x - o.at.x, to.z - o.at.z) : l.yaw;
  } else if (o.walks && t) {
    if (o.wait > 0) {
      o.wait -= dt; want = o.bound?.face ?? o.face;
      if (o.bound?.friend) want = Math.atan2(o.bound.friend.at.x - o.at.x, o.bound.friend.at.z - o.at.z);
      if (o.wait <= 0) { if (o.inside) { o.inside = false; o.going = 'out'; o.route = [o.bound!.at]; } else if (o.beat) { o.dir = o.dir === 1 ? -1 : 1; o.route = o.dir === 1 ? o.beat.slice(1) : [...o.beat].reverse().slice(1); } else o.bound = undefined; }
    } else if (!o.route.length) { if (!o.beat) errand(o, t, list); }
    else {
      const to = o.route[0], g = gap(to, o.at);
      // (Someone right in the way and no room to step round: they wait.)
      const held = !o.going && d < 0.75 && Math.abs(turnTo(o.yaw, Math.atan2(dx, dz))) < 0.7;
      if (held) want = o.yaw;
      else if (g < 0.12) {
        o.route.shift();
        if (!o.route.length) {
          if (o.going === 'out') { o.going = undefined; o.bound = undefined; }
          else if (o.going === 'in') { o.going = undefined; o.inside = true; o.wait = among(o, [5, 14]); }
          else if (o.bound?.in) { o.going = 'in'; o.route = [o.bound.in]; }
          else { o.face = o.bound?.face ?? o.face; o.wait = among(o, o.beat ? [3, 7] : o.bound?.friend ? [7, 13] : [4, 9]); }
        }
        moving = o.wait <= 0;
      } else { const step = Math.min(g, pace * dt); o.at.x += (to.x - o.at.x) / g * step; o.at.z += (to.z - o.at.z) / g * step; want = o.face = Math.atan2(to.x - o.at.x, to.z - o.at.z); moving = true; }
    }
  }
  if (o.walks && moving && pace > LIFE.walk) loop(o.fig, 'Jogging', 0.25, LIFE.hurry / (1.04 * o.fig.tall)); // (its own pace for their height: gaits.ts)
  else if (o.walks) loop(o.fig, moving ? 'Walking_A' : o.bound?.friend && o.fig.actions.UAL_Idle_Talk && o.wait > 0 && Math.floor(o.wait / 3.2) % 2 ? 'UAL_Idle_Talk' : 'Idle', 0.25);

  // Work, and a rest from it; talk, one and then the other.
  const work = o.job && !o.walks ? WORK[o.job] : undefined;
  if (work) {
    if (o.job === 'stall' && d < 4) { if (o.busy) o.busy = false; o.clock = Math.max(o.clock, 1.5); want = Math.atan2(dx, dz); }
    else o.clock -= dt;
    if (o.clock <= 0) { o.busy = !o.busy; o.clock = among(o, o.busy ? work.at : work.off); o.beatAt = 0; }
    loop(o.fig, o.busy ? work.move : work.rest, 0.3);
    if (o.busy && work.blow && d < LIFE.heard && o.fig.root.visible) { const a = moveOf(o.fig, work.move); if (a) { const at = a.time / a.getClip().duration, low = lowOf(o.fig, work.move); if (o.beatAt < low && at >= low && at - low < 0.3) sound(work.blow, 1 - d / LIFE.heard); o.beatAt = at; } }
  } else if (o.talk && o.fig.actions.UAL_Idle_Talk) { o.clock -= dt; if (o.clock <= 0) { o.busy = !o.busy; o.clock = among(o, [3, 6]); } loop(o.fig, o.busy ? 'UAL_Idle_Talk' : 'Idle', 0.3); }

  // Stepping aside: for you, more for your mount, and for one another; never into anything.
  let ax = 0, az = 0;
  if (!o.going && !o.inside && o.job !== 'sit' && (!o.job || o.walks)) {
    const room = you.mounted ? LIFE.mounted : LIFE.aside, hx = Math.sin(o.yaw), hz = Math.cos(o.yaw);
    const shun = (px: number, pz: number, wide: number, far: number) => {
      const x = px - o.at.x, z = pz - o.at.z, g = Math.hypot(x, z); if (g > far || g < 0.01) return;
      if (moving) { const ahead = x * hx + z * hz, side = x * hz - z * hx; if (ahead < -0.3 || Math.abs(side) > wide) return; const s = side > 0.05 ? -1 : 1, by = (wide - Math.abs(side)) * Math.min(1, (far - g) / (far * 0.4)); ax += hz * s * by; az -= hx * s * by; } // (to whichever side they're not)
      else { const by = Math.max(0, wide - g); ax -= x / g * by; az -= z / g * by; }
    };
    shun(you.at.x, you.at.z, moving ? room : you.mounted ? 1.7 : 0.8, you.mounted ? 4 : 2.6);
    if (moving && d < 45) for (const p of list) if (p !== o && !p.inside && p !== o.lead && p.lead !== o && p !== o.bound?.friend && Math.abs(p.at.x - o.at.x) < 2.2 && Math.abs(p.at.z - o.at.z) < 2.2) shun(p.at.x + p.off.x, p.at.z + p.off.z, 0.7, 2.2);
    const n = Math.hypot(ax, az); if (n > LIFE.mounted) { ax *= LIFE.mounted / n; az *= LIFE.mounted / n; }
    if (n > 0.01 && t && !isFree(t, o.at.x + ax, o.at.z + az)) { if (isFree(t, o.at.x - ax, o.at.z - az) && moving) { ax = -ax; az = -az; } else ax = az = 0; }
  }
  const ease = 1 - Math.exp(-dt * 4); o.off.x += (ax - o.off.x) * ease; o.off.z += (az - o.off.z) * ease;

  // You, coming by.
  if (d < LIFE.look && !o.near) { o.near = true; o.noticed = 0; if (o.arm && you.level >= LIFE.salute && now > o.saluted) { o.salute = -0.35; o.saluted = now + LIFE.saluted; } }
  else if (d > LIFE.forget) { o.near = false; o.noticed = -1; }
  if (o.noticed >= 0) o.noticed += dt;
  const free = !o.busy || !work, bearing = turnTo(o.yaw, Math.atan2(dx, dz)), looking = o.near && free && !o.talk && ((o.way !== 'none' && o.noticed < (o.way === 'glance' ? 2.2 : 3.2)) || o.salute >= 0);
  if (!moving && (o.way === 'turn' || o.flight || o.giver !== undefined) && d < LIFE.look && free && !o.talk && !o.walks && o.job !== 'sit') want = Math.atan2(dx, dz);
  o.yaw += turnTo(o.yaw, want) * Math.min(1, dt * (o.way === 'turn' || moving ? 5 : 3.5));
  if (o.nod) {
    const see = looking && Math.abs(bearing) < 1.9, yaw = see ? Math.max(-1.05, Math.min(1.05, bearing)) : 0, k = 1 - Math.exp(-dt * 5);
    const bow = see && o.way === 'nod' && o.noticed > 0.7 && o.noticed < 1.5 ? 0.34 * Math.sin((o.noticed - 0.7) / 0.8 * Math.PI) : 0;
    o.nod.yaw += (yaw - o.nod.yaw) * k; o.nod.pitch = bow;
  }
  if (o.salute > -1) { o.salute += dt; if (o.salute > 2.4) o.salute = -1; }
  return !o.inside;
}

/** Before their clip is stepped on: the head and arm as it had them. */
export function before(o: One) {
  if (o.nod?.on) { o.nod.head.quaternion.copy(o.nod.held); o.nod.on = false; }
  if (o.arm?.on) { o.arm.bones.forEach((b, k) => b.quaternion.copy(o.arm!.held[k])); o.arm.on = false; }
}
/** After it: the head turned to you, the fist to the heart. */
export function after(o: One) {
  const n = o.nod;
  if (n && (Math.abs(n.yaw) > 0.01 || Math.abs(n.pitch) > 0.01)) {
    n.held.copy(n.head.quaternion); n.on = true; up.identity(); for (const b of n.chain) up.multiply(b.quaternion);
    r.setFromAxisAngle(Y, n.yaw).multiply(q.setFromAxisAngle(X, n.pitch)); n.head.quaternion.premultiply(q.copy(up).invert().multiply(r).multiply(up));
  }
  const a = o.arm; if (!a || o.salute <= 0) return;
  const s = Math.min(1, o.salute / 0.3, (2.4 - o.salute) / 0.45), k = s * s * (3 - 2 * s); a.on = true;
  o.fig.root.updateWorldMatrix(true, true); const base = o.fig.root.getWorldQuaternion(new THREE.Quaternion()), was = new THREE.Quaternion();
  a.bones.forEach((b, i) => {
    a.held[i].copy(b.quaternion); w.set(...SALUTE[i]).normalize().applyQuaternion(base); v.set(0, 1, 0).applyQuaternion(b.getWorldQuaternion(was));
    q.copy(b.parent!.getWorldQuaternion(up).invert().multiply(r.setFromUnitVectors(v, w)).multiply(was)); b.quaternion.slerp(q, k); b.updateWorldMatrix(false, true);
  });
}
