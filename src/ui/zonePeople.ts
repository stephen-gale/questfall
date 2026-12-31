// WoW's well-known people out in the zones, drawn (docs/zone-people.md; who and where: engine/zonePeople.ts, how each looks: zonePeopleLooks.ts, made by
// scripts/zone-people/make.py). Each is fetched and dressed as you come near and let go as you leave. Only for show: they stand, turn to you as you
// come up to them, and never speak; no name is shown over them.
import * as THREE from 'three';
import type { Vec } from '../engine/types';
import { GREAT, wellKnown, type Well } from '../engine/zonePeople';
import { dressPerson, personModel, type Person } from './costume';
import type { Eye } from './cull';
import { LIFE } from './folkLife';
import { blobMesh } from './gfx';
import { freeFigure, heightOf, loadFolk, loop, makeFigure, ready, requestMob, type Figure, type FolkKey, type ModelKey } from './models';
import { sunk } from './terrain';
import { ZONE_LOOKS } from './zonePeopleLooks';

/** How near they're made, how far off they're let go, and how near they turn to you (m). */
export const NEAR = { make: 46, drop: 62, turn: LIFE.look * 1.5 } as const;
/** The few WoW makes bigger than their people. */
const GROWN: Record<string, number> = { 'High Overlord Saurfang': 1.12, 'Garrosh Hellscream': 1.1, Garrosh: 1.06, Rexxar: 1.15, 'Highlord Tirion Fordring': 1.1, 'Highlord Bolvar Fordragon': 1.1, 'Highlord Darion Mograine': 1.1 };

const lookOf = (name: string) => ZONE_LOOKS[name];
const modelOf = (l: (typeof ZONE_LOOKS)[string]): ModelKey => ('model' in l ? l.model : personModel(l));
const tallOf = (name: string, l: (typeof ZONE_LOOKS)[string]) => ('model' in l ? l.tall : (heightOf(personModel(l as Person)) ?? 1.9) * (GROWN[name] ?? 1));
const fetched = (k: ModelKey) => (k.startsWith('folk_') ? loadFolk(import.meta.env.BASE_URL, [k as FolkKey]) : requestMob(k));
/** The models a zone's well-known people stand on, not to be let go while you're there. */
export const peopleModels = (seed: number): ModelKey[] => wellKnown(seed).map(w => modelOf(lookOf(w.name)));

interface One { who: Well; fig: Figure | null; asked: boolean; yaw: number }
export class ZonePeople {
  readonly group = new THREE.Group();
  private list: One[] = [];
  private seed = NaN;
  constructor(scene: THREE.Scene) { this.group.name = 'zone people'; scene.add(this.group); }

  reset(seed: number) {
    if (seed === this.seed) return;
    for (const o of this.list) this.drop(o);
    this.seed = seed; this.list = wellKnown(seed).map(who => ({ who, fig: null, asked: false, yaw: who.face }));
  }
  private drop(o: One) { if (o.fig) { this.group.remove(o.fig.root); freeFigure(o.fig.root); o.fig = null; } o.asked = false; }

  /** Everyone near enough to see in and dressed, for the loading screen. */
  whenReady(me: Vec): Promise<unknown> { return Promise.all(this.list.filter(o => Math.hypot(o.who.at.x - me.x, o.who.at.z - me.z) < NEAR.make).map(o => fetched(modelOf(lookOf(o.who.name))))); }

  update(dt: number, me: Vec) {
    let made = false;
    for (const o of this.list) {
      const { at, name } = o.who, dx = me.x - at.x, dz = me.z - at.z, d = Math.hypot(dx, dz);
      if (d > NEAR.drop) { if (o.fig || o.asked) this.drop(o); continue; }
      if (!o.fig) {
        const look = lookOf(name), key = modelOf(look);
        if (d > NEAR.make) continue;
        if (!o.asked) { o.asked = true; void fetched(key); }
        if (made || !ready(key)) continue;
        made = true; // (one a frame)
        const fig = o.fig = makeFigure(key, tallOf(name, look));
        fig.root.position.set(at.x, -sunk(at.x, at.z, fig.tall), at.z); fig.root.rotation.y = o.yaw; fig.root.add(blobMesh(GREAT[name] ?? 0.4));
        if (!('model' in look)) dressPerson(fig, look);
        loop(fig, 'Idle', 0); fig.mixer.update((at.x * 7.3 + at.z * 3.1) % 2 + 2); this.group.add(fig.root);
        continue;
      }
      if (!(name in GREAT)) {
        const to = d < NEAR.turn ? Math.atan2(dx, dz) : o.who.face, diff = Math.atan2(Math.sin(to - o.yaw), Math.cos(to - o.yaw));
        o.yaw += diff * Math.min(1, dt * (d < NEAR.turn ? 5 : 1.5)); o.fig.root.rotation.y = o.yaw;
      }
      if (o.fig.root.visible) o.fig.mixer.update(dt);
    }
  }

  /** Who stands within `r` of you, not to be lost behind the scenery. */
  near(me: Vec, r: number): Figure[] { return this.list.flatMap(o => (o.fig?.root.visible && Math.hypot(o.who.at.x - me.x, o.who.at.z - me.z) < r ? [o.fig] : [])); }

  cull(eye: Eye) { for (const o of this.list) if (o.fig) eye.figure(o.fig.root, o.fig.reach); }
}
