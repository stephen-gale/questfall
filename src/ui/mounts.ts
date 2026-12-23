// The mount under you (src/engine/mounts.ts says which there are): its looks, and how you sit it. A kind is one model
// (scripts/blender/mounts.py) with both its sets of tack in it, the plain and the swift ones' finery; the colours of the
// tack are painted here, a mount at a time, onto a small strip of a texture its corners pick from.
import * as THREE from 'three';
import { FIRST_MOUNT, isMount, mountDef, type MountId, type MountKind } from '../engine/mounts';
import { loop, makeFigure, ready, request, type Figure, type MountKey } from './models';
import { asset } from './asset';

/** The tack's colours: its saddlecloth, the trim round it, leather, metal, and on a swift one the gems. */
interface Tack { cloth: number; trim: number; leather?: number; metal?: number; gem?: number }
interface MountLook { model: MountKey; tack: Tack }
const BROWN = 0x8a5230, TAN = 0xb27a44, BLACK = 0x3a3238, STEEL = 0x7e8a9c, GOLD = 0xd8962a, BRONZE = 0xa8622a, SILVER = 0x9aa8bc;
const L = (model: MountKey, cloth: number, trim: number, more: Partial<Tack> = {}): MountLook => ({ model, tack: { cloth, trim, ...more } });
export const MOUNT_LOOK: Record<MountId, MountLook> = {
  brownhorse: L('mount_horse', 0x9a2f2a, 0xc89a50), chestnutmare: L('mount_horse_chestnut', 0x2f6a44, 0xd0b070), blackstallion: L('mount_horse_black', 0x7a2030, 0x9aa0ac, { leather: BLACK }),
  palomino: L('mount_horse_palomino', 0x2f4f8c, 0xd8c890), pinto: L('mount_horse_pinto', 0xa8662a, 0xe0c890, { leather: TAN }), whitestallion: L('mount_horse_white', 0x34509a, 0xc8ccd8),
  swiftbrownsteed: L('mount_horse', 0x2a48a0, GOLD, { metal: GOLD, gem: 0x4aa8ff }), swiftpalomino: L('mount_horse_palomino', 0x8a2434, GOLD, { metal: SILVER, gem: 0xff5a4a }), swiftwhitesteed: L('mount_horse_white', 0x5a2c96, GOLD, { metal: SILVER, gem: 0xc07aff }),
  whiteram: L('mount_ram', 0x34608c, 0xb8a070), greyram: L('mount_ram_grey', 0x8a3a24, 0xc09a58), brownram: L('mount_ram_brown', 0x3c6a4c, 0xc8a868), blackram: L('mount_ram_black', 0x8c2a28, 0xa8acb4, { leather: BLACK }), frostram: L('mount_ram_frost', 0x2c4c7c, 0xd4dce8),
  swiftwhiteram: L('mount_ram', 0x24509c, GOLD, { metal: STEEL, gem: 0x5ac8ff }), swiftgreyram: L('mount_ram_grey', 0x94281e, GOLD, { metal: BRONZE, gem: 0xffa03a }), swiftbrownram: L('mount_ram_brown', 0x1f6a54, GOLD, { metal: BRONZE, gem: 0x5affa0 }),
  nightsabre: L('mount_sabre_night', 0x54408c, 0xa8b0c8), spottedfrostsabre: L('mount_sabre_spotted', 0x2f7478, 0xb8c4cc), stripedfrostsabre: L('mount_sabre_frost', 0x445c9c, 0xc8d0dc), bengaltiger: L('mount_sabre', 0x2c6a50, 0xd0a850),
  swiftfrostsabre: L('mount_sabre_frost', 0x2c58a8, SILVER, { metal: SILVER, gem: 0x7ad8ff }), swiftmistsabre: L('mount_sabre_mist', 0x1f7a78, GOLD, { metal: SILVER, gem: 0x6affd8 }), swiftstormsabre: L('mount_sabre_storm', 0x5c2f98, SILVER, { metal: STEEL, gem: 0xc88aff }),
  redstrider: L('mount_strider', 0x5c4630, 0xc09048), bluestrider: L('mount_strider_blue', 0x70482c, 0xc8a050), greenstrider: L('mount_strider_green', 0x6c5030, 0xc8a050), barestrider: L('mount_strider_bare', 0x8c3a24, 0xb89058),
  swiftgreenstrider: L('mount_strider_green', 0x3a4a5c, GOLD, { metal: GOLD, gem: 0x7aff5a }), swiftwhitestrider: L('mount_strider_white', 0x28509c, GOLD, { metal: SILVER, gem: 0x5ac0ff }), swiftyellowstrider: L('mount_strider_yellow', 0x33363e, STEEL, { metal: STEEL, gem: 0xff8a3a }),
  timberwolf: L('mount_wolf', 0x8c2c22, 0xa88858), brownwolf: L('mount_wolf_brown', 0x46603c, 0xb09058), blackwolf: L('mount_wolf_black', 0x9a2a22, 0x9a9ca4, { leather: BLACK }), arcticwolf: L('mount_wolf_silver', 0x2f5a88, 0xb8c4d0),
  swifttimberwolf: L('mount_wolf', 0x8c1f1c, BRONZE, { metal: STEEL, gem: 0xff5a30 }), swiftbrownwolf: L('mount_wolf_brown', 0x8a4a18, GOLD, { metal: BRONZE, gem: 0xffc03a }), swiftgreywolf: L('mount_wolf_silver', 0x34406c, SILVER, { metal: STEEL, gem: 0x6ab0ff }),
  violetraptor: L('mount_raptor', 0x2f7a6c, 0xc8a458), emeraldraptor: L('mount_raptor_green', 0x8c3420, 0xd0a850), redraptor: L('mount_raptor_red', 0x2c5480, 0xc8a050), orangeraptor: L('mount_raptor_orange', 0x2c6c5c, 0xc8a458),
  swiftvioletraptor: L('mount_raptor', 0x1c7488, GOLD, { metal: GOLD, gem: 0x5affe8 }), swiftoliveraptor: L('mount_raptor_green', 0x94301c, GOLD, { metal: BRONZE, gem: 0xffb03a }), swiftorangeraptor: L('mount_raptor_orange', 0x283f94, GOLD, { metal: GOLD, gem: 0x5a9cff }),
};
/** A kind's own ways. `at`: the middle of its saddle on the model (its own measure); `high`: how high that is in the game
 *  (m), which sets its size; `run`: its running clip, at `pace` × the ground covered; `astride`: how far your thighs go out
 *  round it from hanging straight (radians); `foot`: what it's heard going on. */
interface Kind { at: [number, number, number]; high: number; run: string; pace: number; astride: number; foot: 'hoof' | 'paw' | 'cog'; shadow: number }
export const KINDS: Record<MountKind, Kind> = {
  horse: { at: [0, 3.45, 0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  ram: { at: [0, 4.048, 0.21], high: 1.4, run: 'Gallop', pace: 1.1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  sabre: { at: [0, 1.897, 0.078], high: 1.35, run: 'Gallop', pace: 1.05, astride: 1.15, foot: 'paw', shadow: 1.5 },
  wolf: { at: [0, 2.19, 0.04], high: 1.4, run: 'Gallop', pace: 1.05, astride: 1.15, foot: 'paw', shadow: 1.5 },
  raptor: { at: [0, 1.194, 0.288], high: 1.55, run: 'Run', pace: 1.1, astride: 1.15, foot: 'paw', shadow: 1.4 },
  strider: { at: [0, 1.835, -0.063], high: 1.6, run: 'Run', pace: 1.1, astride: 1.15, foot: 'cog', shadow: 1.3 },
};
/** A swift one stands a little taller. */
const SWIFT_TALL = 1.08;
/** How far your hips' bone is over the beast's back: the saddle, and yourself (m). */
const SEAT = 0.11;

/** The strip its tack's corners pick from: a column a colour (mounts.py: cloth, trim, leather, metal, dark, gem, wood, spare),
 *  dark at the foot to light at the top. */
function tackTexture(t: Tack): THREE.CanvasTexture {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d')!, css = (x: THREE.Color) => `#${x.getHexString()}`;
  [t.cloth, t.trim, t.leather ?? BROWN, t.metal ?? STEEL, 0x34343c, t.gem ?? 0x5ab0ff, 0xa06e46, 0x808080].forEach((hex, k) => {
    const base = new THREE.Color(hex), ramp = g.createLinearGradient(0, 0, 0, 64);
    ramp.addColorStop(0, css(base.clone().lerp(new THREE.Color(0xfff4e0), 0.3))); ramp.addColorStop(0.4, css(base)); ramp.addColorStop(1, css(base.clone().multiplyScalar(0.22)));
    g.fillStyle = ramp; g.fillRect(k * 8, 0, 8, 64);
  });
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.flipY = false; tex.generateMipmaps = false; tex.minFilter = THREE.LinearFilter;
  return tex;
}
const strips = new Map<MountId, THREE.CanvasTexture>();

/** A mount's figure, in its own tack and at its own size; `seat`: the bone the saddle rides on, and where on it. */
export interface Steed { id: MountId; kind: Kind; fig: Figure; seat: { bone: THREE.Object3D; at: THREE.Vector3 } }
export const mountReady = (id: MountId) => ready(MOUNT_LOOK[id].model);
export const requestMount = (id: MountId) => request([MOUNT_LOOK[id].model]);
export function makeMount(id: MountId): Steed {
  const def = mountDef(id), look = MOUNT_LOOK[id], kind = KINDS[def.kind], fig = makeFigure(look.model);
  const k = kind.high * (def.swift ? SWIFT_TALL : 1) / kind.at[1];
  fig.body.scale.multiplyScalar(k); fig.reach *= k;
  let map = strips.get(id); if (!map) strips.set(id, map = tackTexture(look.tack));
  let coat: THREE.SkinnedMesh | null = null;
  fig.body.traverse(o => {
    const set = /^tack_(plain|epic|both)/.exec(o.name)?.[1]; // (a set in two materials comes in as a group and its parts, named alike)
    if (set) o.visible = set === 'both' || (set === 'epic') === !!def.swift;
    const m = o as THREE.SkinnedMesh; if (!m.isMesh) return;
    if (!coat && m.isSkinnedMesh && (m.name === 'coat' || m.parent?.name === 'coat')) coat = m;
    for (const x of (Array.isArray(m.material) ? m.material : [m.material]) as THREE.MeshStandardMaterial[]) if (x.name.startsWith('mount_tack')) {
      x.map = map!; x.emissiveMap = null; x.needsUpdate = true;
      if (x.name.endsWith('_glow')) { x.emissive = new THREE.Color(look.tack.gem ?? 0x5ab0ff); x.emissiveIntensity = 0.45; }
    }
  });
  // The bone under the saddle: the one that has most say over the skin nearest its middle.
  fig.root.updateMatrixWorld(true);
  const at = fig.body.localToWorld(new THREE.Vector3(...kind.at)), v = new THREE.Vector3();
  let bone: THREE.Object3D = fig.body, best = Infinity;
  const c = coat as THREE.SkinnedMesh | null;
  if (c) {
    const ix = c.geometry.getAttribute('skinIndex'), w = c.geometry.getAttribute('skinWeight');
    c.skeleton.update();
    for (let i = 0; i < ix.count; i++) {
      const d = c.localToWorld(c.getVertexPosition(i, v)).distanceToSquared(at);
      if (d >= best) continue;
      best = d; let top = 0; for (let j = 1; j < 4; j++) if (w.getComponent(i, j) > w.getComponent(i, top)) top = j;
      bone = c.skeleton.bones[ix.getComponent(i, top)];
    }
  }
  loop(fig, 'Idle', 0);
  return { id, kind, fig, seat: { bone, at: bone.worldToLocal(at) } };
}
/** Its legs: running at this speed (m/s), or stood. */
export function strideMount(s: Steed, speed: number) {
  if (speed > 0.6) loop(s.fig, s.kind.run, 0.15, Math.max(0.7, speed / 9) * s.kind.pace); else loop(s.fig, 'Idle', 0.2);
}

const hipsAt = new THREE.Vector3(), seatAt = new THREE.Vector3(), from = new THREE.Vector3(), to = new THREE.Vector3(), way = new THREE.Vector3(), turn = new THREE.Quaternion(), up = new THREE.Quaternion();
const boneOf = (f: Figure, name: string) => f.body.getObjectByName(name) ?? f.body.getObjectByName(name.replace(/(l|r)$/, '.$1'));
/** Turn a bone so its child lies this way from it, as `root` has it. */
function aim(bone: THREE.Object3D, child: THREE.Object3D, root: THREE.Object3D) {
  child.updateWorldMatrix(true, false);
  root.worldToLocal(from.setFromMatrixPosition(bone.matrixWorld)); root.worldToLocal(to.setFromMatrixPosition(child.matrixWorld));
  turn.setFromUnitVectors(to.sub(from).normalize(), way.normalize());
  up.identity(); for (let o = bone.parent; o && o !== root; o = o.parent) up.premultiply(o.quaternion);
  turn.multiply(up); bone.quaternion.premultiply(turn.premultiply(up.invert()));
}
/** A bone turned here after its clip: the mixer only sets one its clip has moved on, so in a held pose last frame's aim would
 *  still be on it. The clip's own turn is put back first. */
interface Held { was: THREE.Quaternion; now: THREE.Quaternion }
function unheld(b: THREE.Object3D) {
  const h = b.userData.astride as Held | undefined;
  if (h && b.quaternion.equals(h.now)) b.quaternion.copy(h.was);
  return b.quaternion.clone();
}

/** Sit the rider in the saddle, both their clips having moved them this frame: hips to the saddle as it rises and falls, a
 *  leg down either side. The mount and the rider's body share a parent, `root`. */
export function sit(s: Steed, rider: Figure, root: THREE.Object3D) {
  const hips = boneOf(rider, 'hips'); if (!hips) return;
  root.updateWorldMatrix(true, false); s.seat.bone.updateWorldMatrix(true, false); hips.updateWorldMatrix(true, false);
  root.worldToLocal(s.seat.bone.localToWorld(seatAt.copy(s.seat.at))); root.worldToLocal(hipsAt.setFromMatrixPosition(hips.matrixWorld));
  rider.body.position.add(seatAt).sub(hipsAt); rider.body.position.x = 0; rider.body.position.y += SEAT;
  for (const [end, side] of [['l', 1], ['r', -1]] as const) {
    const thigh = boneOf(rider, `upperleg${end}`), shin = boneOf(rider, `lowerleg${end}`), foot = boneOf(rider, `foot${end}`);
    if (!thigh || !shin || !foot) continue;
    const was = [unheld(thigh), unheld(shin)];
    way.set(side * Math.sin(s.kind.astride), -Math.cos(s.kind.astride), 0.45); aim(thigh, shin, root);
    way.set(side * 0.22, -1, -0.12); aim(shin, foot, root);
    [thigh, shin].forEach((b, i) => { b.userData.astride = { was: was[i], now: b.quaternion.clone() } satisfies Held; });
  }
}
/** The one ridden: that of the game's state, or the first. */
export const riddenOf = (s: { mount?: string }): MountId => isMount(s.mount) ? s.mount : FIRST_MOUNT;
/** Its picture, for Collections, the market and the trainer (scripts/companion_icons.py). */
export const mountIcon = (id: MountId) => `<img class="paint" src="${asset(`mounts/${id}.webp`)}" alt="" draggable="false">`;
