// What the warrior's wearing, on him: each armour piece in its class's colours (the knight's own palette with the
// metal and cloth recoloured: public/models/armour_N.webp, made by scripts/make-armour.py), plate pieces as their
// class's own set over that (a helm, pauldrons, chest, gloves, leggings and boots per class, built by
// scripts/blender/plate.py into his model as plate<N>_<slot>; the Archer's leather likewise, leather.py), and the weapons of the
// style he's fighting in (a model per class and weapon type, tinted to the class's metal). Empty armour slots show
// him unarmoured: bare-headed, a wool shirt (no cape), wool trousers, bare hands and leather boots (clothes.ts); empty
// hands show the knight's own sword and round shield.
import { underHelm } from './hairdo';
import { drape } from './drape';
import { figureHeights, keepPaint, paintFigure } from './paint';
import { asset } from './asset';
import { clothe, cutClothes, stuffOf } from './clothes';
import * as THREE from 'three';
import { ARMOUR_SLOTS, armourType, bracketOf, setOf as classSet, setTier, type ClassId, type GearSlot, type Item, type Style } from '../engine/loot';
import { armOf } from '../engine/bossLoot';
import type { Figure } from './models';
import { propGroup } from './world';
import { ACHERUS, BLUE_SHIELDS, GREEN_SHIELDS, SOULBLADE, armFor, suitOf, type Suit } from '../engine/gearNames';
import { HELMS, SKINS, setSheet } from './armourSkins';
import type { Costume } from './costume';
import { buildOf, heroOf } from './physique';
import { repainted } from './repaint';
import { caped } from './capes';
import { coversOf, TIER_COVERS, hangShared, tierFile, wearTiers, type SharedSet } from './tierSets';

// ── Armour ───────────────────────────────────────────────────────────────────────────────────────────────────────
/** The knight's parts by slot: the helmet, the body (and cape, in the chest's cloth), and the arms and legs split in
 *  two at the elbow and the knee (shoulders and gloves, leggings and boots). */
const PART: Record<string, GearSlot | ['shoulders' | 'legs', 'hands' | 'feet', number]> = {
  Knight_Helmet: 'head', Knight_Body: 'chest', Knight_Cape: 'chest',
  // (split by how far along the arm or down the leg a triangle is: the arm's first 62% from the shoulder; the leg's top 55%)
  Knight_ArmLeft: ['shoulders', 'hands', 0.62], Knight_ArmRight: ['shoulders', 'hands', 0.62],
  Knight_LegLeft: ['legs', 'feet', 0.45], Knight_LegRight: ['legs', 'feet', 0.45],
  // The Archer (the Rogue): her hood is the helm (a head of its own, shown in place of her bare head).
  Rogue_Head_Hooded: 'head', Rogue_Body: 'chest', Rogue_Cape: 'chest',
  Rogue_ArmLeft: ['shoulders', 'hands', 0.62], Rogue_ArmRight: ['shoulders', 'hands', 0.62],
  Rogue_LegLeft: ['legs', 'feet', 0.45], Rogue_LegRight: ['legs', 'feet', 0.45],
  // The Mage: her hat is the helm, her robe the chest (and her cape, in its trim).
  Mage_Hat: 'head', Mage_Body: 'chest', Mage_Cape: 'chest',
  Mage_ArmLeft: ['shoulders', 'hands', 0.62], Mage_ArmRight: ['shoulders', 'hands', 0.62],
  Mage_LegLeft: ['legs', 'feet', 0.45], Mage_LegRight: ['legs', 'feet', 0.45],
};
const textures: Partial<Record<'armour' | 'leather' | 'cloth', THREE.Texture[]>> = {};
/** Plate's six classes (on the Knight: armour_N, scripts/make-armour.py), leather's (on the Rogue: leather_N,
 *  scripts/make-leather.py) or cloth's (on the Mage: cloth_N, scripts/make-cloth.py). */
function armourTextures(kind: 'armour' | 'leather' | 'cloth' = 'armour'): THREE.Texture[] {
  if (textures[kind]) return textures[kind];
  const loader = new THREE.TextureLoader();
  return (textures[kind] = Array.from({ length: 6 }, (_, i) => {
    const t = loader.load(asset(`models/${kind}_${i}.webp`));
    t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; // (as glTF textures are)
    return t;
  }));
}

/** Split a part's triangles into two groups, the first (shoulder or thigh) then the second (glove or boot), once per
 *  geometry (clones share it). */
function splitGeometry(g: THREE.BufferGeometry, along: 'x' | 'y', cut: number) {
  if (g.userData.split) return;
  const pos = g.getAttribute('position'), idx = g.getIndex();
  if (!idx) return;
  // (Measured in the figure at rest where it can be: a packed model's own points run from -1 to 1 whichever way, so an arm had no near end.)
  const rest = g.getAttribute('paintP') ?? pos, a = along === 'x' ? 0 : 1, at = (v: number) => a ? rest.getY(v) : Math.abs(rest.getX(v));
  let lo = Infinity, hi = -Infinity; for (let v = 0; v < rest.count; v++) { const d = at(v); lo = Math.min(lo, d); hi = Math.max(hi, d); }
  const first: number[] = [], second: number[] = [];
  for (let i = 0; i < idx.count; i += 3) {
    let c = 0;
    for (let k = 0; k < 3; k++) { c += at(idx.getX(i + k)); }
    const t = (c / 3 - lo) / (hi - lo || 1);
    // arms: near the shoulder first; legs: near the hip (high up) first
    ((a ? 1 - t : t) < cut ? first : second).push(idx.getX(i), idx.getX(i + 1), idx.getX(i + 2));
  }
  const arr = idx.array.constructor as new (n: number) => Uint16Array | Uint32Array, out = new arr(idx.count);
  out.set(first, 0); out.set(second, first.length);
  g.setIndex(new THREE.BufferAttribute(out, 1));
  g.clearGroups(); g.addGroup(0, first.length, 0); g.addGroup(first.length, second.length, 1);
  g.userData.split = true;
}

/** His hair is black, not the model's blond: the head's own material gets a copy of its texture with the atlas's
 *  blond hair swatch painted near-black. Done once per head; only shows with no helm. */
const hairTex = new Map<THREE.Texture, THREE.Texture>();
function blackHair(head: THREE.Mesh | undefined) {
  if (!head?.isMesh || head.userData.blackHair) return;
  const mat = head.material as THREE.MeshStandardMaterial, src = mat.map, img = src?.image as (CanvasImageSource & { width: number; height: number }) | undefined;
  if (!src || !img?.width) return; // (not loaded yet: tried again next time he's dressed)
  head.userData.blackHair = true;
  let tex = hairTex.get(src);
  if (!tex) {
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
    const g = c.getContext('2d')!; g.drawImage(img, 0, 0);
    g.fillStyle = '#17120f'; g.fillRect(c.width / 8, 0, c.width / 8, c.height / 4); // (the atlas's hair swatch: second along the top row; the skin is the first)
    tex = new THREE.CanvasTexture(c); tex.flipY = src.flipY; tex.colorSpace = src.colorSpace; tex.magFilter = src.magFilter; tex.minFilter = src.minFilter;
    hairTex.set(src, tex);
  }
  const m = mat.clone(); m.map = tex; keepPaint(m); head.material = m;
}

/** A Human's hands, bare. (A slot with no armour in it shows the plain clothes underneath: clothes.ts. The helmet is simply hidden.) */
const BARE_SKIN = 0xd9a983;

/** A race's model carries its skin's colour (and its race) on its rig (glTF extras, scripts/blender/race.py): bare
 *  hands in that colour; Human's carry none. */
function raceSkin(f: Figure): { race?: string; skin?: number } {
  if (!f.body.userData.raceSkin) {
    let found: { race?: string; skin?: number } = {};
    f.body.traverse(o => { const u = o.userData as { race?: string; skin?: string }; if (u.race && !found.race) found = { race: u.race, skin: u.skin ? parseInt(u.skin.slice(1), 16) : undefined }; });
    f.body.userData.raceSkin = found;
  }
  return f.body.userData.raceSkin as { race?: string; skin?: number };
}

interface Dressing { mats: Partial<Record<GearSlot, THREE.MeshStandardMaterial>>; own: THREE.Texture | null }
/** Give each slot its own material on the knight (once per figure). */
function prepare(f: Figure): Dressing {
  if (f.body.userData.dressing) return f.body.userData.dressing as Dressing;
  const d: Dressing = { mats: {}, own: null };
  const mat = (slot: GearSlot, from: THREE.MeshStandardMaterial, part?: string) => {
    if (!d.mats[slot]) { const m = from.clone(); keepPaint(m); m.userData.metal = m.metalness; m.userData.rough = m.roughness; d.mats[slot] = m; f.materials.push(m); d.own ??= from.map; }
    if (part) clothe(d.mats[slot]!, part, (f.body.userData.ownSkin as number | undefined) ?? raceSkin(f).skin ?? BARE_SKIN);
    return d.mats[slot]!;
  };
  f.body.traverse(o => {
    const m = o as THREE.SkinnedMesh, part = PART[o.name];
    if (!m.isMesh || !part) return;
    const base = (Array.isArray(m.material) ? m.material[0] : m.material) as THREE.MeshStandardMaterial;
    if (typeof part === 'string') { m.material = mat(part, base, /_Body$/.test(o.name) ? o.name : undefined); return; }
    splitGeometry(m.geometry, part[0] === 'shoulders' ? 'x' : 'y', part[2]);
    const of = o.name.replace(/Left|Right/, ''); m.material = [mat(part[0], base, of), mat(part[1], base, of)];
  });
  f.body.userData.dressing = d;
  return d;
}

/** His plain clothes cut out, if he's a slot with nothing in it to show them. */
const plainly = (f: Figure, d: Dressing) => { if (!f.body.userData.partly && Object.entries(d.mats).some(([slot, m]) => slot !== 'head' && !m.map)) cutClothes(f.body); };

// ── Weapons ──────────────────────────────────────────────────────────────────────────────────────────────────────
// (which model each green and blue is: src/engine/gearNames.ts; all our own, scripts/blender/weapons.py, docs/mechanics.md, Weapon looks)
/** The Death Knight's runeblades, in one hand and in two (scripts/blender/weapons_dread.py): the ordinary ones of his last class. */
const RUNEBLADES = ['runed_soulsaber', 'runed_soulblade'] as const;
/** A rare (blue) or epic one of the last two classes is drawn bigger: the super-sized look is kept for the end game's. */
const RARE_SIZE = 1.12;
/** Shields beside his own round shield's size (a buckler): drawn bigger, as WoW's: a heater from his shoulder to his knee. */
const SHIELD_SIZE = 1.85;
/** Where a fist weapon sits from the place a sword is gripped: back along the arm and up into the palm (metres of KayKit's rig). */
const FIST = { along: 0.02, up: 0.056, size: 0.88, turn: new THREE.Vector3(0, 0, 1) };
/** What a race holds is as big as its hands, partly, as WoW's; and a shield stands off a thick forearm (metres). */
const heldBy = (race: string | undefined) => { const b = buildOf(race, false); return { size: 1 + (b.hand / 1.15 - 1) * 0.7, fist: FIST.size * Math.max(1, b.hand / 1.15), off: Math.max(0, b.fore - 1.2) * 0.55 }; };
/** Whether it's one of the famous ones (a blue, an epic) or a plain green. */
export const fineOf = (it: Item) => it.rarity === 'blue' || it.rarity === 'epic';
/** The suit an armour piece belongs to (gearNames.ts), if it's no class's set nor a boss's own. */
export const suitFor = (it: Item): Suit | undefined => { const m = armourType(it); return !m || classSet(it) || armOf(it) ? undefined : suitOf(m, bracketOf(it.level), fineOf(it), it.name.startsWith(ACHERUS.name), it.kind, it.name); };
/** A piece of somebody's costume (costume.ts): its shape, a shared set's or a file of its own, and its colours if not its own. */
const costumeOf = (it: Item | undefined) => (it as Costume | undefined)?.costume;
const SHARED_SHAPE = /^(plate|leather|cloth)(\d+)$/;
/** The shape and colours of a piece in other paint than its own (armourSkins.ts), if any: a boss's own, or a costume's. */
const skinOf = (it: Item): readonly [shape: string, colours?: string] | undefined => { const c = costumeOf(it); return c ? c[1] && SHARED_SHAPE.test(c[0]) ? [c[0], c[1]] : undefined : SKINS[armOf(it)?.skin ?? '']; };
/** Whose shared sets a piece is from: a costume may have another kind's hat on. */
const cutOf = <K extends string>(it: Item | undefined, kind: K) => (SHARED_SHAPE.exec(costumeOf(it)?.[0] ?? '')?.[1] ?? kind) as K;
/** The file a piece has to itself (a boss's own model, or a costume's from any class's set), by its name in models/tiers. */
const fileOf = (it: Item, kind: string): string | undefined => { const c = costumeOf(it), arm = c ? undefined : armOf(it); return c ? SHARED_SHAPE.test(c[0]) ? undefined : c[0] : arm?.skin && !SKINS[arm.skin] ? `${kind === 'cloth' ? arm.material : kind}_${arm.skin}` : undefined; };
/** An item's model and scale. A boss's own (bossLoot.ts) has one of its own. */
export function lookOf(it: Item): { key: string; scale: number } {
  const own = costumeOf(it); if (own) return { key: `gw_${own[0]}`, scale: 1 };
  const b = bracketOf(it.level), arm = armOf(it);
  if (arm) return { key: `gw_${arm.look}`, scale: b >= 4 ? RARE_SIZE : 1 };
  const w = it.weapon ?? 'sword';
  if (w === 'sword' && it.name.startsWith(SOULBLADE)) return { key: `gw_${RUNEBLADES[it.kind === 'two' ? 1 : 0]}`, scale: b >= 4 ? RARE_SIZE : 1 };
  if (it.rarity === 'poor' && (w === 'bow' || w === 'gun')) return { key: w === 'bow' ? 'gw_worn_bow' : 'gw_old_blunderbuss', scale: 1 }; // (what a Hunter starts with)
  const fine = fineOf(it), row = it.kind === 'shield' ? (fine ? BLUE_SHIELDS : GREEN_SHIELDS)[b] : undefined;
  const [look] = row?.find(([, name]) => it.name.startsWith(name)) ?? armFor(it.kind, b, w, fine, it.id);
  return { key: `gw_${look}`, scale: fine && b >= 4 ? RARE_SIZE : 1 };
}

/** What burns or shines in our own models (their `gw_glow` corners): its own colour, whatever the light, a little
 *  brighter where it faces up and to the left and deeper at its edges, so an orb is round. Made as it's first needed. */
let glow: THREE.MeshMatcapMaterial | undefined;
function glowing(): THREE.Material {
  if (glow) return glow;
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const x = c.getContext('2d')!, r = x.createRadialGradient(24, 20, 2, 32, 32, 34);
  r.addColorStop(0, '#fff'); r.addColorStop(0.45, '#dcdcdc'); r.addColorStop(1, '#8c8c8c'); x.fillStyle = r; x.fillRect(0, 0, 64, 64);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return (glow = new THREE.MeshMatcapMaterial({ matcap: t, vertexColors: true }));
}
/** A model of our own (weapons.py) made ready to hold: painted grain, its lights lit, and a glint for a rare one. */
export function ours(g: THREE.Object3D, glint?: number) {
  g.traverse(o => {
    const m = o as THREE.Mesh;
    if (!m.isMesh) return;
    m.castShadow = true;
    const x = m.material as THREE.MeshStandardMaterial;
    if (x.name === 'gw_glow') { m.material = glowing(); return; }
    const c = x.clone();
    if (glint !== undefined) c.userData.glint = glint;
    paintFigure(c, true); m.material = c;
  });
}

/** Weapons put away by what they are rather than by how they're held. */
const REST_AS: Partial<Record<string, string>> = { staff: 'staff', spear: 'spear', bow: 'bow', crossbow: 'crossbow', gun: 'gun', fist: 'fist' };

/** How far up a two-handed sword is moved in the right hand: its hilt below where it was held, less what stays under the fist (the hand's own measure). */
const POMMEL = 0.12;
function hiltOf(holder: THREE.Object3D, up: THREE.Vector3) {
  let low = 0; const p = new THREE.Vector3(); holder.updateMatrixWorld(true);
  holder.traverse(o => { const P = (o as THREE.Mesh).isMesh ? (o as THREE.Mesh).geometry.attributes.position : null; if (P) for (let i = 0; i < P.count; i++) low = Math.min(low, p.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld).dot(up)); });
  return Math.max(0, -low - POMMEL);
}

/** Hang an item's model where the knight's own piece of that kind sits (`ref`: his sword, off-hand sword, two-handed
 *  sword or shield, keeping its place in the hand), replacing what was there; `own` is his own piece there, shown when
 *  the hand is otherwise empty and `useOwn` is set. The Fantasy Weapons models face the other way and sit at the hand
 *  itself, so they're turned to match (`fw`: from the hand's frame into `ref`'s). */
function hold(hand: THREE.Object3D | undefined, slotName: string, it: Item | undefined, ref: THREE.Object3D | undefined, own: THREE.Object3D | undefined, useOwn: boolean, fw: THREE.Matrix4, by = heldBy(undefined)) {
  if (!hand) return;
  const want = it ? `${it.id}:${lookOf(it).key}` : null;
  const name = `wielded-${slotName}`, old = hand.getObjectByName(name);
  if (own) own.visible = !it && useOwn;
  if ((hand.userData[name] ?? null) === want) return;
  hand.userData[name] = want;
  if (old) hand.remove(old);
  if (!it) return;
  const { key, scale } = lookOf(it);
  void propGroup(key).then(g => {
    if (hand.userData[name] !== want) return; // (changed again while it loaded)
    figureHeights(g); // (the painted grain: paint.ts)
    const holder = new THREE.Group(); holder.name = name; holder.userData.sort = (it.kind === 'two' || it.kind === 'ranged' || it.weapon === 'fist' ? REST_AS[it.weapon ?? ''] : undefined) ?? (it.kind === 'two' || it.kind === 'shield' ? it.kind : 'one'); // (where it's put away: sheath.ts)
    // (A crossbow, and a gun as it, lies as KayKit's does, its way out along the hand its own: so it takes only her piece's turn and size.)
    const placed = it.weapon === 'crossbow' || it.weapon === 'gun';
    if (ref) { if (!placed) holder.position.copy(ref.position); holder.quaternion.copy(ref.quaternion); holder.scale.copy(ref.scale); }
    // (A shield sits where his round shield does, as KayKit's do: the sword's place isn't for it. Our own
    // axes and halberds have the blade out along +X, his along -X: turned half round so the edge faces down as his.)
    // (A fist weapon is worn, not gripped: the middle of the fist at its origin, its blades along the forearm's line, its back to the
    // back of the hand. The hand's own frame, so it goes on without his sword's place.)
    const worn = it.weapon === 'fist';
    if (worn) { holder.position.set(slotName === 'off' ? FIST.along : -FIST.along, 0, FIST.up); holder.quaternion.setFromAxisAngle(FIST.turn, slotName === 'off' ? Math.PI / 2 : -Math.PI / 2); holder.scale.setScalar(by.fist / by.size); }
    else if (slotName === 'shield') { g.applyMatrix4(new THREE.Matrix4().makeRotationZ(-Math.PI / 2)); g.scale.multiplyScalar(SHIELD_SIZE); g.position.z += by.off; } // (a heater's point down, not along his fist)
    else if (!placed) {
      if (it.weapon === 'axe' || it.weapon === 'spear') g.applyMatrix4(new THREE.Matrix4().makeRotationY(Math.PI));
      g.applyMatrix4(fw);
    }
    g.scale.multiplyScalar(scale * by.size);
    ours(g, it.rarity === 'epic' ? 0xb98cff : it.rarity === 'blue' ? 0x9cc8ff : undefined);
    if (it.weapon === 'gun') g.traverse(o => { const m = (o as THREE.Mesh).material as THREE.MeshLambertMaterial | undefined; if (m?.color && /metal/.test(m.name)) m.color.multiplyScalar(0.34); }); // (its barrel lies face up to the sun, and would be white)
    holder.add(g);
    if (slotName === 'two' && it.weapon === 'sword') { // (held by the hilt in both hands: the right by the pommel, so the left has the room under the guard where it was: `Grip`, ik.ts)
      const up = new THREE.Vector3(0, 1, 0).applyQuaternion(g.quaternion).applyQuaternion(holder.quaternion); holder.position.addScaledVector(up, holder.userData.hilt = hiltOf(holder, up));
    }
    hand.add(holder);
  }).catch(() => { if (own && hand.userData[name] === want) own.visible = useOwn; });
}

/** The shared plate sets' cloaks: which class's cloth, and its dye. */
const CLOAKS: Record<number, readonly [cloth: number, dye: number]> = {
  1: [1, 0xffffff], 2: [2, 0xffffff], 3: [3, 0xffffff], 4: [4, 0xffffff], 9: [5, 0x8a68b0], 10: [5, 0x6e5a78], 11: [3, 0xffffff], 12: [5, 0x3c7478], 13: [5, 0x78808c],
};
/** What's under a class's own plate from Tier 1 on, or a tailored breastplate, seen only between collar and shoulders: darkened, where it was pale as skin. */
const UNDER = 0x4c4650;
/** What a plain body's belt is made of (clothes.ts). */
const BELT = new Set(['trim', 'leather', 'metal', 'boots'].map(stuffOf));
/** The suits cut from cloth of their own (scripts/suits/): from which number on, by kind. Under them are the plain clothes, as in WoW. */
const TAILORED = { plate: 20, leather: 20, cloth: 30 };
/** Dress the knight (or the Archer) in what's worn, holding the weapons of `style`. */
export function dress(f: Figure, worn: Partial<Record<GearSlot, Item>>, style: Style, cls?: ClassId) { putOn(f, worn, style, cls); if (!f.body.userData.partly) drape(f); }
function putOn(f: Figure, worn: Partial<Record<GearSlot, Item>>, style: Style, cls?: ClassId) {
  if (cls) f.body.userData.cls = cls;
  f.body.userData.wearing = { worn, style }; // (whose class sets to show: the Champion's class and the epics are each class's own)
  if (f.body.getObjectByName('Rogue_Body')) { dressArcher(f, worn, style); return; }
  if (f.body.getObjectByName('Mage_Body')) { dressMage(f, worn); return; }
  const d = prepare(f), tex = armourTextures(), on = setOf(worn, 'plate', classOf(f, worn)), cloak = CLOAKS[on.chest ?? -1];
  for (const [slot, m] of Object.entries(d.mats) as [GearSlot, THREE.MeshStandardMaterial][]) {
    const it = (on[slot] ?? 0) >= TAILORED.plate ? undefined : worn[slot], map = it ? tex[slot === 'chest' && cloak ? cloak[0] : bracketOf(it.level)] : null;
    if (m.map !== map) { m.map = map; m.needsUpdate = true; }
    m.color.setHex(!it ? (on.chest ?? 0) >= TAILORED.plate && (slot === 'chest' || slot === 'shoulders') ? UNDER : 0xffffff : slot === 'chest' && cloak ? cloak[1] : (slot === 'chest' || slot === 'shoulders') && (on[slot] === 7 || on[slot] === 8) ? UNDER : 0xffffff);
    m.metalness = it ? m.userData.metal ?? m.metalness : 0; m.roughness = it ? m.userData.rough ?? m.roughness : 0.95;
  }
  plainly(f, d);
  // Each plate piece shows its class's own set (leather or cloth on him shows only as the colours). No helm: his head
  // shows (a set's helm takes the place of his own helmet). No chest piece, or the Recruit's padded gambeson: no cape.
  const set = setOf(worn, 'plate', classOf(f, worn));
  wearSet(f, 'plate', set, worn); unbelted(f, 'Knight_Body', (set.chest ?? 0) >= TAILORED.plate || !!f.body.userData.bareChest);
  const helm = f.body.getObjectByName('Knight_Helmet'), cape = f.body.getObjectByName('Knight_Cape');
  if (helm) helm.visible = !!worn.head && set.head === undefined;
  wearFace(f, 'plate', set.head, set.head === undefined && !!worn.head, !!worn.chest); // (his own helmet is a closed one)
  if (!raceSkin(f).race && !heroOf(f.key)?.other && !f.body.userData.dyedHair) blackHair(f.body.getObjectByName('Knight_Head') as THREE.Mesh | undefined); // (a race's hair is painted its own colour)
  if (cape) cape.visible = caped(f) && !!worn.chest && (set.chest ?? 0) < TAILORED.plate && set.chest !== 0 && set.chest !== 7 && set.chest !== 8 && !(set.chest === 5 && classOf(f, worn) === 'dreadknight'); // (the Tier 1 chests have capes of their own, and all the Death Knight's)
  // His own pieces mark where things go (three.js loads 'handslot.r' as 'handslotr'); the off-hand and two-handed
  // swords are only markers.
  const sword = f.body.getObjectByName('1H_Sword'), shield = f.body.getObjectByName('Round_Shield');
  const offRef = f.body.getObjectByName('1H_Sword_Offhand'), twoRef = f.body.getObjectByName('2H_Sword');
  if (offRef) offRef.visible = false;
  if (twoRef) twoRef.visible = false;
  const by = heldBy(raceSkin(f).race), right = sword?.parent ?? f.body.getObjectByName('handslotr'), left = shield?.parent ?? f.body.getObjectByName('handslotl');
  // A Fantasy Weapons model sat straight on the hand, turned half round, matched his own sword: so inside his sword's
  // place it's that, undone by his sword's own turn.
  const fw = sword ? new THREE.Matrix4().compose(sword.position, sword.quaternion, sword.scale).invert().multiply(new THREE.Matrix4().makeRotationY(Math.PI)) : new THREE.Matrix4().makeRotationY(Math.PI);
  hold(right, 'main', style === 'two' ? undefined : worn.main, sword, sword, style !== 'two' && !f.body.userData.empty, fw, by);
  hold(twoRef?.parent ?? right, 'two', style === 'two' ? worn.two : undefined, twoRef, undefined, false, fw, by);
  hold(left, 'shield', style === 'shield' ? worn.shield : undefined, shield, shield, style === 'shield' && classOf(f, worn) !== 'dreadknight', fw, by); // (he never holds one)
  hold(offRef?.parent ?? left, 'off', style === 'dual' ? worn.off : undefined, offRef, undefined, false, fw, by);
}

/** The sets that are one class's own, by kind of armour (scripts/blender/plate.py's list): in the last class (bracket),
 *  each class wears its own Tier 0 look (`own`), its Tier 0.5 set the same repainted (coatOf), as WoW's Tier 0.5, and its Tier 1 set its own look (`epic`). A class with none
 *  listed shows the bracket's shared set. */
export const CLASS_SETS: Record<'plate' | 'leather' | 'cloth', Partial<Record<ClassId, { own: number; epic: number }>>> = {
  plate: { knight: { own: 5, epic: 7 }, paladin: { own: 6, epic: 8 }, dreadknight: { own: 5, epic: 7 } }, // (the Death Knight's: only till his own have been fetched, tierSets.ts)
  leather: { rogue: { own: 5, epic: 8 }, archer: { own: 6, epic: 9 }, druid: { own: 7, epic: 10 } },
  cloth: { mage: { own: 5, epic: 9 }, priest: { own: 6, epic: 10 }, warlock: { own: 7, epic: 11 }, shaman: { own: 8, epic: 12 } }, // (the Shaman's mail: drawn on the cloth body)
};
/** The sheet a class set's piece was drawn on by the tailor, if it was (a costume shows its own). */
const tailored = (it: Item | undefined, slot: GearSlot): number | undefined => { const cls = it && !costumeOf(it) ? classSet(it) : undefined; return cls && setSheet(cls, setTier(it), slot); };
/** Whose class sets a figure shows: the class it was dressed as, or else the class an epic it wears belongs to. */
function classOf(f: Figure, worn: Partial<Record<GearSlot, Item>>): ClassId | undefined {
  if (f.body.userData.cls) return f.body.userData.cls as ClassId;
  for (const it of Object.values(worn)) { const c = classSet(it); if (c) return c; }
  return undefined;
}
/** Where mail's shared sets start among cloth's (scripts/blender/cloth.py: the Shaman's mail is drawn on the same body). */
export const MAIL_SETS = 13;
/** The set each piece of `kind` worn shows: its class (bracket)'s shared set, or in the last class and for an epic set's piece,
 *  `cls`'s own (CLASS_SETS). */
export function setOf(worn: Partial<Record<GearSlot, Item>>, kind: 'plate' | 'leather' | 'cloth' = 'plate', cls?: ClassId): Partial<Record<GearSlot, number>> {
  const out: Partial<Record<GearSlot, number>> = {}, own = cls ? CLASS_SETS[kind][cls] : undefined;
  for (const slot of ARMOUR_SLOTS) {
    const it = worn[slot];
    const t = it && armourType(it);
    if (!it || (t !== kind && !(kind === 'cloth' && t === 'mail'))) continue;
    const b = bracketOf(it.level), skin = costumeOf(it) ?? skinOf(it), shared = suitFor(it)?.set, drawn = tailored(it, slot);
    const n = drawn ?? (skin ? +(SHARED_SHAPE.exec(skin[0])?.[2] ?? 0) : own && (setTier(it) ?? 0) >= 2 ? own.epic : shared ?? (own && b === 5 ? own.own : t === 'mail' ? (b === 5 ? 8 : MAIL_SETS + b) : b));
    out[slot] = n;
  }
  return out;
}
/** The files of the sets a character has on, for fetching ahead of him: the shared ones and his class's tiers'. */
export function setsWorn(worn: Partial<Record<GearSlot, Item>>, cls: ClassId): { shared: SharedSet[]; tiers: string[] } {
  const shared = new Set<SharedSet>(), tiers = new Set<string>();
  for (const kind of ['plate', 'leather', 'cloth'] as const) {
    const set = setOf(worn, kind, cls), own = CLASS_SETS[kind][cls]?.own;
    if (!CLASS_SETS[kind][cls]) continue; // (another class's kind of armour isn't drawn)
    for (const [slot, n] of Object.entries(set) as [GearSlot, number][]) {
      const arm = worn[slot] && armOf(worn[slot]!);
      const file = worn[slot] && fileOf(worn[slot]!, kind);
      if (file) { tiers.add(file); continue; }
      if (arm?.skin || costumeOf(worn[slot])) { shared.add(`${cutOf(worn[slot], kind)}${n}`); continue; }
      const t = setTier(worn[slot]), tier = tailored(worn[slot], slot) !== undefined ? undefined : (t === undefined ? n === own : classSet(worn[slot]) === cls) ? tierFile(cls, slot, t) : undefined;
      if (tier) tiers.add(cls + tier); else shared.add(`${kind}${n}`);
    }
  }
  return { shared: [...shared], tiers: [...tiers] };
}
/** Show the set pieces worn (<kind><N>_<slot>, each set a file of its own, hung on him as it's first worn: tierSets.ts; built
 *  by scripts/blender/plate.py, leather.py and cloth.py). */
function wearSet(f: Figure, kind: 'plate' | 'leather' | 'cloth', set: Partial<Record<GearSlot, number>>, worn: Partial<Record<GearSlot, Item>>) {
  // (Tiers 2 to 3 come from files of their own: until one's in, the heroes' own Tier 1 stands in for it.)
  const want: Partial<Record<GearSlot, string>> = {}, cls = classOf(f, worn), wearing = f.body.userData.wearing as { worn: typeof worn; style: Style };
  const own = cls && CLASS_SETS[kind][cls]?.own;
  for (const slot of ARMOUR_SLOTS) {
    const t = setTier(worn[slot]), arm = worn[slot] && armOf(worn[slot]!), file = worn[slot] && set[slot] !== undefined ? fileOf(worn[slot]!, kind) : undefined;
    if (file) want[slot] = `@${file}`;
    else if (arm?.skin || costumeOf(worn[slot]) || tailored(worn[slot], slot) !== undefined) { /* (a skin, below, or a sheet of its own) */ }
    else if (cls && set[slot] !== undefined && (t === undefined ? set[slot] === own : classSet(worn[slot]) === cls)) want[slot] = tierFile(cls, slot, t);
  }
  const again = () => { if (f.body.userData.wearing === wearing) { dress(f, wearing.worn, wearing.style); f.redressed?.(); } };
  const waiting = wearTiers(f, cls, raceSkin(f).race, want, again);
  for (const slot of waiting) if (costumeOf(worn[slot])) delete set[slot]; // (nothing stands in for a costume's)
  for (const slot of ARMOUR_SLOTS) { const c = costumeOf(worn[slot]); if (c?.[1] && want[slot] && !waiting.has(slot)) coat(f, (f.body.userData.tierOn as Record<string, { parts: THREE.Mesh[] }>)[slot].parts, (map, piece) => repainted(`${c[0]} ${slot} ${c[1]}`, map, piece, c[1]!, slot === 'head')); }
  const tier = want.head !== undefined && !waiting.has('head') ? want.head : undefined;
  f.body.userData.tierHelm = tier === undefined ? undefined : tier[0] === '@' ? coversOf(tier.slice(1)) : TIER_COVERS[cls!][tier] ?? '';
  if (costumeOf(worn.head) && set.head !== undefined && !want.head) { const by = COVERS[cutOf(worn.head, kind)]; f.body.userData.tierHelm = HELMS[`${cutOf(worn.head, kind)}${set.head}`] ?? (['hair', 'ears', 'nose'] as const).filter(k => by[k].includes(set.head!)).map(k => k[0]).join(''); }
  // (A shared set not in yet: what's on that slot stays till it is, or the body's own armour in its colours if there's nothing.)
  const on = (f.body.userData.setOn ??= {}) as Partial<Record<GearSlot, number>>, late = new Set<Promise<void>>();
  for (const slot of ARMOUR_SLOTS) {
    const bySelf = want[slot] !== undefined && !waiting.has(slot); // (its tier's own piece is on)
    const wait = set[slot] !== undefined && !bySelf ? hangShared(f, `${cutOf(worn[slot], kind)}${set[slot]!}`, slot, raceSkin(f).race) : null;
    if (wait) { late.add(wait); if (on[slot] === undefined) delete set[slot]; else set[slot] = on[slot]; }
    const n = bySelf ? undefined : set[slot];
    if (on[slot] !== undefined && on[slot] !== n) { const o = f.body.getObjectByName(`${kind}${on[slot]}_${slot}`); if (o) o.visible = false; }
    on[slot] = n;
    const o = n === undefined ? undefined : f.body.getObjectByName(`${cutOf(worn[slot], kind)}${n}_${slot}`);
    if (!o) continue;
    o.visible = true;
    const skin = skinOf(worn[slot]!), first = setTier(worn[slot]) === 1 && tailored(worn[slot], slot) === undefined ? classSet(worn[slot]) : undefined;
    coat(f, o, skin?.[1] ? (map, piece) => repainted(`${slot} ${skin.join(' ')}`, map, piece, skin[1]!, slot === 'head') : first && (map => coatOf(first, map)));
  }
  underHem(f);
  if (late.size) void Promise.all(late).then(again, () => { /* (offline: what he had on stays) */ });
}
/** Where a robe's or a kilt's skirt is on the tailor's taller sheets (scripts/suits/tailor.py, `SHEET`, `TALL_ROBE`), from its top; the later suits' files say it themselves (`skirt`, hang.mjs), whatever's painted below it. */
const SKIRT = { sheet: 2282 / 1024, from: 1645 / 2282, to: 1985 / 2282 };
/** Boots under a long skirt: only what's below its hem, as in WoW, where a wide cuff came out through it. */
const cutBoots = new WeakMap<THREE.BufferGeometry, Map<number, THREE.BufferGeometry>>();
function underHem(f: Figure) {
  const on = (slot: GearSlot) => { const out: THREE.SkinnedMesh[] = []; for (const o of f.body.children) if (o.visible && o.name.endsWith(`_${slot}`)) o.traverse(x => { if ((x as THREE.SkinnedMesh).isSkinnedMesh) out.push(x as THREE.SkinnedMesh); }); return out; };
  // (Each piece's points are packed to their own scale: how high one is, is asked of the hips.)
  const heights = (m: THREE.SkinnedMesh) => { const e = m.skeleton.boneInverses[m.skeleton.bones.findIndex(b => b.name === 'hips')]?.elements, p = m.geometry.getAttribute('position'); return (i: number) => e ? e[1] * p.getX(i) + e[5] * p.getY(i) + e[9] * p.getZ(i) + e[13] : 0; };
  let hem = Infinity;
  for (const m of [...on('chest'), ...on('legs')]) {
    const map = (m.material as THREE.MeshStandardMaterial).map?.image as { width: number; height: number } | undefined, uv = m.geometry.getAttribute('uv');
    const said = (m.material as THREE.Material).userData.skirt as [number, number] | undefined, [from, to] = said ?? [SKIRT.from, SKIRT.to];
    if (!map || !uv || !said && Math.abs(map.height / map.width - SKIRT.sheet) > 0.01) continue;
    hem = Math.min(hem, (m.geometry.userData.hem ??= (() => { const y = heights(m); let low = Infinity; for (let i = 0; i < uv.count; i++) if (uv.getY(i) > from && uv.getY(i) < to) low = Math.min(low, y(i)); return low; })()) as number);
  }
  for (const m of on('feet')) {
    const whole = (m.userData.whole ??= m.geometry) as THREE.BufferGeometry, idx = whole.getIndex();
    if (hem === Infinity || !idx) { m.geometry = whole; continue; }
    m.geometry = whole; const by = cutBoots.get(whole) ?? cutBoots.set(whole, new Map()).get(whole)!, at = Math.round(hem * 200); let cut = by.get(at);
    if (!cut) {
      const y = heights(m), kept: number[] = []; for (let i = 0; i < idx.count; i += 3) { const t = [idx.getX(i), idx.getX(i + 1), idx.getX(i + 2)]; if (t.reduce((n, k) => n + y(k), 0) / 3 < hem + 0.02) kept.push(...t); }
      cut = new THREE.BufferGeometry(); for (const [k, a] of Object.entries(whole.attributes)) cut.setAttribute(k, a);
      cut.setIndex(kept); cut.boundingBox = whole.boundingBox; cut.boundingSphere = whole.boundingSphere; by.set(at, cut);
    }
    m.geometry = cut;
  }
}
/** A class's Tier 0.5 set's atlas: its Tier 0 look repainted in WoW's Tier 0.5 colours (scripts/tier05.py), fetched as it's first worn. */
const coats = new Map<ClassId, THREE.Texture>();
function coatOf(cls: ClassId, like: THREE.Texture): THREE.Texture {
  let t = coats.get(cls);
  if (!t) {
    t = new THREE.TextureLoader().load(asset(`models/coats/${cls}.webp`));
    t.flipY = like.flipY; t.colorSpace = like.colorSpace; t.wrapS = like.wrapS; t.wrapT = like.wrapT; t.channel = like.channel; t.anisotropy = like.anisotropy;
    coats.set(cls, t);
  }
  return t;
}
/** A piece in other paint (a class's first set's colours, a boss's own piece's), or as it comes. */
export function coat(f: Figure, o: THREE.Object3D | THREE.Mesh[], paint?: (own: THREE.Texture, piece: THREE.Mesh[]) => THREE.Texture) {
  const piece: THREE.Mesh[] = Array.isArray(o) ? o : []; if (!Array.isArray(o)) o.traverse(x => { const m = x as THREE.Mesh; if (m.isMesh && !Array.isArray(m.material)) piece.push(m); });
  for (const m of piece) {
    if (!paint && !m.userData.coat) continue;
    const own = (m.userData.uncoated ??= m.material) as THREE.MeshStandardMaterial;
    if (!paint) { m.material = own; continue; }
    const c = (m.userData.coat ??= own.clone()) as THREE.MeshStandardMaterial;
    if (m.material !== c && !f.materials.includes(c)) { keepPaint(c); f.materials.push(c); }
    if (own.map) { c.map = paint(own.map, piece); if (own.emissiveMap) c.emissiveMap = c.map; }
    m.material = c;
  }
}
/** What each set's helm covers (scripts/blender/plate.py, leather.py and cloth.py; from 20 on, cloth 30, scripts/suits), so a race's own features there
 *  don't come out through it: `hair` (closed over the chin, or a hood: a dwarf's beard or braids, a gnome's moustache or
 *  pigtails), `ears` (its sides come down over them) and `nose` (closed in front, or a mask). Caps, circlets and open
 *  faces leave them showing. A new set with such a helm goes here. */
type Covers = Record<'hair' | 'ears' | 'nose', readonly number[]>;
const COVERS: Record<'plate' | 'leather' | 'cloth', Covers> = {
  plate: { hair: [1, 3, 4, 5, 7, 8, 10, 11, 12, 13, 22, 23, 24, 26, 27, 28, 29], ears: [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 20, 21, 22, 23, 24, 26, 27, 28, 29], nose: [1, 3, 4, 5, 8, 10, 11, 12, 13, 22, 23, 24, 26, 27, 28, 29] },
  leather: { hair: [4, 5, 6, 8, 9, 12, 13, 14, 20, 29], ears: [4, 5, 6, 8, 9, 12, 13, 14, 20, 21, 22, 23, 24, 28, 29], nose: [1, 5, 8, 20, 26, 27] },
  cloth: { hair: [1, 4, 7, 12, 14, 16, 17, 23, 30, 36, 37, 39, 40, 41, 42, 44, 45, 46, 47, 48, 49], ears: [1, 4, 7, 8, 12, 14, 15, 16, 17, 23, 30, 36, 37, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49], nose: [3, 7, 38, 44, 45, 46, 47] },
};
/** Show a race's own features (scripts/blender/race.py) unless the helm of set `n` covers them (`closed`: a helm of no
 *  set that covers everything; `collar`: they wear a robe or breastplate, whose collar long hair is tucked into). Ears and nose are the gnomes': the elves' long ears stand out of a helm, as WoW's. */
function wearFace(f: Figure, kind: 'plate' | 'leather' | 'cloth', n: number | undefined, closed = false, collar = false) {
  const own = f.body.userData.tierHelm as string | undefined; // (a helm of Tiers 2 to 3)
  const hides = (what: keyof Covers) => closed || (own !== undefined ? own.includes(what[0]) : n !== undefined && (HELMS[`${kind}${n}`]?.includes(what[0]) ?? COVERS[kind][what].includes(n)));
  const race = raceSkin(f).race, letters = own ?? HELMS[`${kind}${n}`] ?? '';
  const covered = (what: keyof Covers) => hides(what) || (what === 'hair' && /^(troll|orc)$/.test(race ?? '') && letters.includes('t')); // (a hat, hair showing below it: but a Troll's and an Orc's stands straight up)
  const modelled = underHelm(f, race, covered('hair'), covered('ears'), covered('nose')); // (a player's own style, or what the figure was modelled with)
  const show = (name: string, on: boolean) => { const o = f.body.getObjectByName(name); if (o) o.visible = on && (!o.userData.stowed || modelled && name === 'Race_Crest'); };
  if (race === 'dwarf' && covered('nose')) { const beard = f.body.getObjectByName('Facial'); if (beard) beard.visible = false; } // (his great beard came out over a mask)
  // (A blood elf's hair falls down the back: a helm that comes down over the ears has it inside. A gnome man's is his moustache, under a mask.)
  show('Race_Beard', !covered('hair') && !(race === 'dwarf' && covered('nose')));
  show('Race_Hair', !covered('hair') && !(race === 'bloodelf' && covered('ears')) && !(race === 'gnome' && covered('nose') && !heroOf(f.key)?.woman));
  if (race === 'bloodelf') f.body.getObjectByName('Race_Hair')?.traverse(o => {
    const m = o as THREE.Mesh; if (!m.isMesh) return;
    const loose = (m.userData.loose ??= m.geometry) as THREE.BufferGeometry;
    m.geometry = collar ? tucked(loose) : loose;
  });
  for (const s of ['L', 'R']) show(`Race_Brow_${s}`, !covered('hair') && !covered('ears') && !covered('nose')); // (the blood elves' long brows)
  show('Race_Crest', !covered('ears')); // (the plates on a draenei man's forehead: out over a mask, never through a helm)
  if (race === 'gnome') { show('Race_Ear_L', !covered('ears')); show('Race_Ear_R', !covered('ears')); }
  // (The knot of hair at the nape of KayKit's Mage came out through collars and hoods. A man's head has none: what's behind his face there is his neck and ears, wanted over a collar.)
  const nape = heroOf(f.key)?.woman !== false;
  f.body.getObjectByName('Mage_Head')?.traverse(o => {
    const m = o as THREE.Mesh; if (!m.isMesh) return;
    const knotted = (m.userData.knotted ??= m.geometry) as THREE.BufferGeometry;
    m.geometry = race !== 'tauren' && (collar && nape || covered('ears')) ? knotless(knotted) : knotted;
  });
  const head = ['Knight_Head', 'Rogue_Head', 'Mage_Head'].map(k => f.body.getObjectByName(k) as THREE.Mesh | undefined).find(o => o?.isMesh);
  if (letters.includes('x')) for (const o of [head, f.body.getObjectByName('Face')]) if (o) o.visible = false; // (a beast's whole head worn over one's own: a Troll's long ears came out of it)
  if (!head) { // (a head in several parts, as the Blood Elves')
    const open = kind === 'plate' && covered('hair') && !covered('ears') && heroOf(f.key)?.woman; // (a helm open at the eyes: her fringe filled the gap)
    f.body.getObjectByName('Knight_Head')?.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh || !m.geometry.attributes.uv) return; const all = (m.userData.whole ??= m.geometry) as THREE.BufferGeometry; m.geometry = open ? fringeless(all) : all; });
    return;
  }
  const whole = (head.name === 'Mage_Head' ? head.geometry : head.userData.whole ??= head.geometry) as THREE.BufferGeometry;
  head.geometry = !covered('nose') ? whole : race === 'gnome' ? noseless(whole) : race === 'tauren' ? flatFaced(whole) : race === 'orc' || race === 'troll' && (kind === 'plate' || n! >= 20) ? tusksIn(whole) : whole;
  const mask = race === 'troll' ? f.body.getObjectByName('Face') as THREE.Mesh | undefined : undefined; // (the painted face, faces.ts)
  if (mask) { const own = (mask.userData.whole ??= mask.geometry) as THREE.BufferGeometry; mask.geometry = covered('nose') && n! >= 100 ? shortNosed(own) : own; }
  if (race === 'dwarf' && covered('ears')) head.geometry = flattened(whole); // (his thick hair came through a hood's side)
  if (race === 'orc') head.geometry = napeless(head.geometry);
  if (race === 'tauren' && head.name !== 'Rogue_Head') head.geometry = maneOut(head.geometry, head.name === 'Mage_Head' || !collar);
}

/** The plain clothes under a suit cut close: their belt, its buckle, pouches and the book on it, and their trim are left off, where a dwarf's came out through it. */
const beltless = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function unbelted(f: Figure, name: string, off: boolean) {
  f.body.getObjectByName(name)?.traverse(o => {
    const m = o as THREE.Mesh; if (!m.isMesh) return;
    const whole = (m.userData.belted ??= m.geometry) as THREE.BufferGeometry, stuff = whole.getAttribute('stuff'), idx = whole.getIndex(); let bare = beltless.get(whole);
    if (off && !bare && stuff && idx) {
      bare = new THREE.BufferGeometry(); for (const [k, a] of Object.entries(whole.attributes)) bare.setAttribute(k, a);
      const kept: number[] = [];
      for (const g of whole.groups.length ? whole.groups : [{ start: 0, count: idx.count, materialIndex: 0 }]) {
        const from = kept.length;
        for (let i = g.start; i < Math.min(idx.count, g.start + g.count); i += 3) if (!BELT.has(stuff.getX(idx.getX(i)))) kept.push(idx.getX(i), idx.getX(i + 1), idx.getX(i + 2));
        if (whole.groups.length) bare.addGroup(from, kept.length - from, g.materialIndex);
      }
      const by = name === 'Rogue_Body' ? undefined : BROAD[raceSkin(f).race ?? ''] ?? (name === 'Mage_Body' ? ROBED : undefined); if (by) bare.setAttribute('position', shrugged(whole, by));
      bare.setIndex(kept); bare.boundingBox = whole.boundingBox; bare.boundingSphere = whole.boundingSphere; beltless.set(whole, bare);
    }
    let plain = whole; // (a Tauren man's plain collar is turned down behind, under his mane, which it cut across: Steve 2026-12-31)
    if (!off && /^(knight_tauren|mage_tauren_m)$/.test(f.key)) { plain = turned.get(whole) ?? whole.clone(); if (!turned.has(whole)) { plain.setAttribute('position', shrugged(whole, TURNED)); turned.set(whole, plain); } }
    m.geometry = off && bare ? bare : plain;
  });
}

/** (Not under leather, whose open backs show the shirt.) Whose broad or stooping backs come out through a suit cut close, between the shoulders and at the collar: how far the clothes under it are drawn in there (`back`, `down`: of how tall the trunk is). */
const BROAD: Partial<Record<string, readonly [back: number, down: number]>> = { dwarf: [0.14, 0.08], tauren: [0.1, 0.1] };
const TURNED = [0.06, 0.16] as const, turned = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
/** Anyone else's under a robe, whose neck came out behind its collar. */
const ROBED = [0.08, 0.06] as const;
/** The trunk with its upper back drawn in, and its collar down behind. Its front, which an open neck shows, stays. */
function shrugged(g: THREE.BufferGeometry, [back, down]: readonly [number, number]): THREE.BufferAttribute {
  const at = g.getAttribute('position').clone() as THREE.BufferAttribute, box = new THREE.Box3().setFromBufferAttribute(at), mid = (box.min.z + box.max.z) / 2, tall = box.max.y - box.min.y, deep = mid - box.min.z;
  for (let i = 0; i < at.count; i++) {
    const y = (at.getY(i) - box.min.y) / tall, z = at.getZ(i), behind = THREE.MathUtils.smoothstep((mid - z) / deep, 0, 0.45);
    at.setZ(i, z + (mid - z) * Math.min(1, back * tall / deep) * behind * THREE.MathUtils.smoothstep(y, 0.4, 0.62)); at.setY(i, at.getY(i) - down * tall * behind * THREE.MathUtils.smoothstep(y, 0.72, 0.95));
  }
  return at;
}
const napes = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>(), manes = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
/** An Orc's head with the thick back of his neck drawn in, which came out between his shoulders through a suit cut close. */
function napeless(g: THREE.BufferGeometry): THREE.BufferGeometry {
  let out = napes.get(g); if (out) return out;
  out = g.clone(); const at = g.getAttribute('position').clone() as THREE.BufferAttribute, box = new THREE.Box3().setFromBufferAttribute(at), tall = box.max.y - box.min.y, mid = box.min.z + (box.max.z - box.min.z) * 0.45;
  for (let i = 0; i < at.count; i++) { const z = at.getZ(i), low = 1 - THREE.MathUtils.smoothstep((at.getY(i) - box.min.y) / tall, 0.18, 0.32); if (z < mid && low > 0) { at.setZ(i, z + (mid - z) * 0.85 * low); at.setX(i, at.getX(i) * (1 - 0.45 * low)); } }
  out.setAttribute('position', at); napes.set(g, out); return out;
}
/** A Tauren's mane lying over the back of his collar, where the ends of its locks came out through it one by one (`robe`: a collar that stands off the neck, as robes' and plain clothes' do). */
function maneOut(g: THREE.BufferGeometry, robe: boolean): THREE.BufferGeometry {
  const kept = robe ? manes : napes; let out = kept.get(g); if (out) return out;
  out = g.clone(); const at = g.getAttribute('position').clone() as THREE.BufferAttribute, box = new THREE.Box3().setFromBufferAttribute(at), tall = box.max.y - box.min.y, deep = box.max.z - box.min.z;
  for (let i = 0; i < at.count; i++) { const z = at.getZ(i); at.setZ(i, z - tall * (robe ? 0.075 : 0.045) * (1 - THREE.MathUtils.smoothstep((z - box.min.z) / deep, 0.1, 0.26)) * (1 - THREE.MathUtils.smoothstep((at.getY(i) - box.min.y) / tall, robe ? 0.72 : 0.6, robe ? 0.84 : 0.72))); }
  out.setAttribute('position', at); kept.set(g, out); return out;
}
const pressed = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
/** A head with the hair on its top, sides and back pressed close, as under a hood: whatever's behind the brow is drawn in. */
function flattened(g: THREE.BufferGeometry): THREE.BufferGeometry {
  const had = pressed.get(g);
  if (had) return had;
  const out = g.clone(), pos = out.getAttribute('position').clone() as THREE.BufferAttribute, box = new THREE.Box3().setFromBufferAttribute(pos);
  const mid = box.getCenter(new THREE.Vector3()), size = box.getSize(new THREE.Vector3());
  for (let i = 0; i < pos.count; i++) {
    const up = THREE.MathUtils.smoothstep((pos.getY(i) - box.min.y) / size.y, 0.45, 0.65), back = 1 - THREE.MathUtils.smoothstep((pos.getZ(i) - box.min.z) / size.z, 0.68, 0.88), k = 1 - 0.15 * up * back;
    pos.setXYZ(i, mid.x + (pos.getX(i) - mid.x) * k, pos.getY(i), mid.z + (pos.getZ(i) - mid.z) * k);
  }
  out.setAttribute('position', pos);
  pressed.set(g, out);
  return out;
}
/** A Tauren's head under a closed helm: the muzzle, and the ring in it, drawn back inside, where they came out at the jaw. Worked out once per head. */
const flat = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function flatFaced(g: THREE.BufferGeometry): THREE.BufferGeometry {
  const had = flat.get(g); if (had) return had;
  const out = g.clone(), pos = out.attributes.position; g.computeBoundingBox();
  const { min, max } = g.boundingBox!, far = min.z + 0.6 * (max.z - min.z);
  for (let i = 0; i < pos.count; i++) if (pos.getZ(i) > far) pos.setZ(i, far + 0.1 * (pos.getZ(i) - far));
  flat.set(g, out); return out;
}
/** An Orc's or Troll's head in a closed helm or behind a mask: the tusks drawn in and down to the jaw, where their tips came out through its cheeks and stood up in
 *  the eye opening (over an older cloth or leather mask a Troll's stand out). Worked out once per head. */
const sheathed = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function tusksIn(g: THREE.BufferGeometry): THREE.BufferGeometry {
  const had = sheathed.get(g); if (had) return had;
  const out = g.clone(), pos = out.attributes.position, uv = g.attributes.uv, ivory: number[] = []; let low = Infinity;
  for (let i = 0; i < pos.count; i++) if (Math.floor(uv.getX(i) * 8) === 6 && Math.floor(uv.getY(i) * 4) === 3) { ivory.push(i); low = Math.min(low, pos.getY(i)); } // (the atlas's horn)
  for (const i of ivory) pos.setXYZ(i, pos.getX(i) * 0.6, low + (pos.getY(i) - low) * 0.3, pos.getZ(i) * 0.85);
  sheathed.set(g, out); return out;
}
/** A Troll's face behind a mask that lies close: the end of the long nose drawn in, where its tip came through. Worked out once per face. */
const snubbed = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function shortNosed(g: THREE.BufferGeometry): THREE.BufferGeometry {
  const had = snubbed.get(g); if (had) return had;
  const out = g.clone(), pos = out.attributes.position; let min = Infinity, max = -Infinity;
  for (let i = 0; i < pos.count; i++) { min = Math.min(min, pos.getZ(i)); max = Math.max(max, pos.getZ(i)); }
  const far = min + SNUB.from * (max - min); for (let i = 0; i < pos.count; i++) if (pos.getZ(i) > far) pos.setZ(i, far + SNUB.keep * (pos.getZ(i) - far));
  snubbed.set(g, out); return out;
}
const SNUB = { from: 0.6, keep: 0.35 };
/** A woman's head with her fringe drawn back off her eyes, up into the helm. Worked out once per head. */
const swept = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function fringeless(g: THREE.BufferGeometry): THREE.BufferGeometry {
  const had = swept.get(g); if (had) return had;
  const out = g.clone(), pos = out.attributes.position, uv = g.attributes.uv; g.computeBoundingBox();
  const { min, max } = g.boundingBox!, mid = (min.z + max.z) / 2;
  for (let i = 0; i < pos.count; i++) if (Math.floor(uv.getX(i) * 8) === 1 && Math.floor(uv.getY(i) * 4) === 0 && pos.getZ(i) > mid) pos.setXYZ(i, pos.getX(i) * 0.85, pos.getY(i), mid + 0.45 * (pos.getZ(i) - mid)); // (the atlas's hair)
  swept.set(g, out); return out;
}
/** Long hair ending inside a collar, where its ends came out through the back of it: its lower part drawn up. Worked out once per head. */
const tucks = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function tucked(g: THREE.BufferGeometry): THREE.BufferGeometry {
  let out = tucks.get(g);
  if (out) return out;
  out = g.clone(); g.computeBoundingBox();
  const pos = out.getAttribute('position'), { min, max } = g.boundingBox!, tall = max.y - min.y, neck = min.y + tall * TUCK.from;
  for (let i = 0; i < pos.count; i++) {
    const y = pos.getY(i), low = (min.y + tall * TUCK.bend - y) / (tall * TUCK.bend); // (0 where it begins to draw in to the neck .. 1 at its ends)
    if (low > 0) pos.setZ(i, pos.getZ(i) * (1 - TUCK.in * Math.min(1, low * 2)));
    if (y < neck) pos.setY(i, neck - (neck - y) * TUCK.keep);
  }
  tucks.set(g, out);
  return out;
}
const TUCK = { from: 0.57, keep: 0.06, bend: 0.85, in: 0.55 };
/** A head without its nose: the loose parts (its bridge, its underside) that reach furthest forward, well past the face. Worked out once per head (its points shared). */
const noNose = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function noseless(g: THREE.BufferGeometry): THREE.BufferGeometry {
  const had = noNose.get(g);
  if (had) return had;
  const pos = g.getAttribute('position'), idx = g.getIndex();
  if (!idx) return g;
  // Points at one place are one point; the triangles join them into the head's loose parts.
  const places = new Map<string, number>(), at = Array.from({ length: pos.count }, (_, i) => {
    const k = [pos.getX(i), pos.getY(i), pos.getZ(i)].map(v => Math.round(v * 1e4)).join();
    if (!places.has(k)) places.set(k, places.size);
    return places.get(k)!;
  });
  const up = Array.from({ length: places.size }, (_, i) => i);
  const part = (i: number) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let i = 0; i < idx.count; i += 3) for (const k of [1, 2]) up[part(at[idx.getX(i + k)])] = part(at[idx.getX(i)]);
  let tip = -Infinity, back = Infinity;
  for (let i = 0; i < pos.count; i++) { tip = Math.max(tip, pos.getZ(i)); back = Math.min(back, pos.getZ(i)); }
  const nose = new Set<number>(), kept: number[] = [];
  for (let i = 0; i < pos.count; i++) if (pos.getZ(i) > tip - 0.05 * (tip - back)) nose.add(part(at[i]));
  for (let i = 0; i < idx.count; i += 3) if (!nose.has(part(at[idx.getX(i)]))) kept.push(idx.getX(i), idx.getX(i + 1), idx.getX(i + 2));
  const out = new THREE.BufferGeometry();
  for (const [name, a] of Object.entries(g.attributes)) out.setAttribute(name, a);
  out.setIndex(kept);
  noNose.set(g, out);
  return out;
}
/** The Mage's head without the knot of hair at its nape and its band (the pieces wholly behind the face), the gap they
 *  leave closed from its own edge. Worked out once per head (its points shared). */
const knots = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>();
function knotless(g: THREE.BufferGeometry): THREE.BufferGeometry {
  const had = knots.get(g);
  if (had) return had;
  const pos = g.getAttribute('position'), idx = g.getIndex();
  if (!idx) return g;
  const up = Array.from({ length: pos.count }, (_, i) => i);
  const part = (i: number) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (let i = 0; i < idx.count; i += 3) for (const k of [1, 2]) up[part(idx.getX(i + k))] = part(idx.getX(i));
  const fore = new Map<number, number>();
  for (let i = 0; i < pos.count; i++) fore.set(part(i), Math.max(fore.get(part(i)) ?? -Infinity, pos.getZ(i)));
  const place = (i: number) => [pos.getX(i), pos.getY(i), pos.getZ(i)].map(v => Math.round(v * 1e3)).join();
  const kept: number[] = [], touched = new Set<string>(), edges = new Map<string, [number, number]>();
  for (let i = 0; i < idx.count; i += 3) {
    const t = [idx.getX(i), idx.getX(i + 1), idx.getX(i + 2)];
    if (fore.get(part(t[0]))! < 0) { for (const v of t) touched.add(place(v)); continue; }
    kept.push(...t);
    // (An edge met again the other way is inside; one met once is an edge of the gap.)
    for (let k = 0; k < 3; k++) {
      const from = t[k], to = t[(k + 1) % 3], back = `${place(to)}|${place(from)}`;
      if (!edges.delete(back)) edges.set(`${place(from)}|${place(to)}`, [from, to]);
    }
  }
  const gap = [...edges.values()].filter(([a, b]) => touched.has(place(a)) && touched.has(place(b)));
  const crown = gap.flat().reduce((m, i) => m < 0 || pos.getY(i) > pos.getY(m) ? i : m, -1);
  for (const [a, b] of gap) if (place(a) !== place(crown) && place(b) !== place(crown)) kept.push(b, a, crown);
  const out = new THREE.BufferGeometry();
  for (const [name, a] of Object.entries(g.attributes)) out.setAttribute(name, a);
  out.setIndex(kept);
  knots.set(g, out);
  return out;
}
/** The Archer: leather on the Rogue (only leather goes on; anything else is ignored), each piece its class's own set
 *  over the recoloured body (a headband, a cap or a hood for a helm), her bow (in
 *  her left hand), or crossbow or gun (her right) always in hand, her quiver on her back. The Rogue (the class) is the same
 *  figure with no bow: a blade in the right hand, and another in the left when dual wielding. */
function dressArcher(f: Figure, worn: Partial<Record<GearSlot, Item>>, style: Style = 'shield') {
  const d = prepare(f), tex = armourTextures('leather');
  const mine = (it: Item | undefined) => (it && it.material === 'leather' ? it : undefined), on = setOf(worn, 'leather', classOf(f, worn));
  for (const [slot, m] of Object.entries(d.mats) as [GearSlot, THREE.MeshStandardMaterial][]) {
    const it = (on[slot] ?? 0) >= TAILORED.leather ? undefined : mine(worn[slot]), map = it ? tex[bracketOf(it.level)] : null;
    if (m.map !== map) { m.map = map; m.needsUpdate = true; }
    m.color.setHex(0xffffff);
    m.metalness = 0; m.roughness = it ? m.userData.rough ?? m.roughness : 0.95;
  }
  plainly(f, d);
  // Her helm is her set's (her own hood stays off). No chest piece: no cape.
  const set = setOf(worn, 'leather', classOf(f, worn));
  wearSet(f, 'leather', set, worn); unbelted(f, 'Rogue_Body', (set.chest ?? 0) >= TAILORED.leather || !!f.body.userData.bareChest);
  wearFace(f, 'leather', set.head);
  const hood = f.body.getObjectByName('Rogue_Head_Hooded'), head = f.body.getObjectByName('Rogue_Head'), cape = f.body.getObjectByName('Rogue_Cape');
  if (hood) hood.visible = false;
  if (head) head.visible = true;
  if (cape) cape.visible = caped(f) && !!mine(worn.chest) && set.chest === undefined; // (each leather set's chest has a cape of its own)
  // Her own pieces mark where things go: her off-hand knife (the bow's hand) and two-handed crossbow; none show.
  const knife = f.body.getObjectByName('Knife'), offRef = f.body.getObjectByName('Knife_Offhand');
  const cb1 = f.body.getObjectByName('1H_Crossbow'), cb2 = f.body.getObjectByName('2H_Crossbow');
  for (const o of [knife, offRef, cb1, cb2]) if (o) o.visible = false;
  const by = heldBy(raceSkin(f).race), right = knife?.parent ?? f.body.getObjectByName('handslotr'), left = offRef?.parent ?? f.body.getObjectByName('handslotl');
  const fw = knife ? new THREE.Matrix4().compose(knife.position, knife.quaternion, knife.scale).invert().multiply(new THREE.Matrix4().makeRotationY(Math.PI)) : new THREE.Matrix4().makeRotationY(Math.PI);
  const r = worn.ranged?.kind === 'ranged' ? worn.ranged : undefined, bow = r?.weapon !== 'crossbow' && r?.weapon !== 'gun';
  const blades = !r; // (the Rogue's: no bow, so blades)
  hold(right, 'main', blades ? worn.main ?? worn.two : undefined, knife, undefined, false, fw, by);
  hold(left, 'off', blades && style === 'dual' ? worn.off : undefined, offRef, undefined, false, fw, by);
  hold(left, 'shield', blades && style === 'shield' ? worn.shield : undefined, SHIELD_AT, undefined, false, new THREE.Matrix4().makeRotationY(Math.PI), by); // (no player of theirs carries one, but people in the world do: costume.ts)
  hold(left, 'ranged-bow', bow ? r : undefined, offRef, undefined, false, fw, by);
  hold(cb2?.parent ?? right, 'ranged-xbow', bow ? undefined : r, cb2, undefined, false, fw, by);
  quiverOn(f, worn.quiver?.kind === 'quiver' ? worn.quiver : undefined);
}

/** The Mage: cloth on KayKit's Mage (only cloth goes on), her hat for a helm; her staff (or wand) in her right hand,
 *  its own model (lookOf), held where her model's own one sits; an orb, glowing in its class's colour, in her left. */
function dressMage(f: Figure, worn: Partial<Record<GearSlot, Item>>) {
  const d = prepare(f), tex = armourTextures('cloth');
  const mine = (it: Item | undefined) => (it && (it.material === 'cloth' || it.material === 'mail') ? it : undefined); // (the Shaman's mail: the robes' cut, steel-grey and a little metallic, till mail has looks of its own)
  const on = setOf(worn, 'cloth', classOf(f, worn));
  for (const [slot, m] of Object.entries(d.mats) as [GearSlot, THREE.MeshStandardMaterial][]) {
    const it = (on[slot] ?? 0) >= TAILORED.cloth ? undefined : mine(worn[slot]), map = it ? tex[bracketOf(it.level)] : null, mail = it?.material === 'mail';
    if (m.map !== map) { m.map = map; m.needsUpdate = true; }
    m.color.setHex(mail ? 0xa8b4c0 : 0xffffff);
    m.metalness = mail ? 0.35 : 0; m.roughness = it ? (mail ? 0.55 : m.userData.rough ?? m.roughness) : 0.95;
  }
  plainly(f, d);
  // Each cloth piece its class's own set (a set's helm in place of her own hat); no cape without a robe.
  const set = setOf(worn, 'cloth', classOf(f, worn));
  wearSet(f, 'cloth', set, worn); unbelted(f, 'Mage_Body', (set.chest ?? 0) >= TAILORED.cloth || !!f.body.userData.bareChest);
  wearFace(f, 'cloth', set.head, false, !!worn.chest);
  const hat = f.body.getObjectByName('Mage_Hat'), cape = f.body.getObjectByName('Mage_Cape');
  if (hat) hat.visible = false;
  if (cape) cape.visible = caped(f) && !!mine(worn.chest) && set.chest === undefined; // (each cloth or mail set's chest has a cape of its own)
  // Her staff or wand (her own models), the one she fights with showing, in its class's colours and size.
  const r = worn.ranged?.kind === 'ranged' && (worn.ranged.weapon === 'staff' || worn.ranged.weapon === 'wand') ? worn.ranged : undefined;
  const by = heldBy(raceSkin(f).race), own = !r && !f.body.userData.empty; // (nothing worn there: her model's own wand)
  for (const [name, w] of [['2H_Staff', 'staff'], ['1H_Wand', 'wand']] as const) {
    const o = f.body.getObjectByName(name);
    if (!o) continue;
    const fw = new THREE.Matrix4().compose(o.position, o.quaternion, o.scale).invert().multiply(new THREE.Matrix4().makeRotationY(Math.PI));
    hold(o.parent ?? undefined, `ranged-${w}`, !own && r?.weapon === w ? r : undefined, o, undefined, false, fw, by);
    o.visible = own && w === 'wand';
  }
  // (A Shaman of WoW's own may fight with maces, axes or a shield, where ours have only staves: src/ui/foePeople.ts.)
  const wand = f.body.getObjectByName('1H_Wand'), left = f.body.getObjectByName('handslotl'), arms = !r && !!worn.main, half = new THREE.Matrix4().makeRotationY(Math.PI);
  if (arms && wand) wand.visible = false;
  hold(wand?.parent ?? undefined, 'main', arms ? worn.main : undefined, undefined, undefined, false, half, by);
  hold(left, 'off', arms && !worn.shield ? worn.off : undefined, undefined, undefined, false, half, by);
  hold(left, 'shield', arms ? worn.shield : undefined, SHIELD_AT, undefined, false, half, by);
  orbOn(f, worn.quiver?.kind === 'orb' ? worn.quiver : undefined);
}
/** Where a shield hangs in a left hand whose model has none to go by: the Knight's own place for it. */
const SHIELD_AT = new THREE.Object3D(); SHIELD_AT.position.set(0, 0.017, 0.177); SHIELD_AT.scale.setScalar(0.4413);
/** Her orb (or what she holds in her off hand), by class. */
/** Her orb, held in her left hand. */
function orbOn(f: Figure, it: Item | undefined) {
  const hand = f.body.getObjectByName('handslotl');
  if (!hand) return;
  const want = it ? `${it.id}` : null;
  if ((hand.userData.orb ?? null) === want) return;
  hand.userData.orb = want;
  hand.getObjectByName('worn-orb')?.removeFromParent();
  if (!it) return;
  void propGroup(offLook(it)).then(g => {
    if (hand.userData.orb !== want) return;
    figureHeights(g); ours(g, it.rarity === 'epic' ? 0xb98cff : undefined);
    const holder = new THREE.Group(); holder.name = 'worn-orb'; holder.position.set(ORB.x, ORB.y, ORB.z);
    holder.add(g); hand.add(holder);
  });
}
/** Where the orb sits in her left hand (its frame). */
export const ORB = { x: 0, y: 0.08, z: 0.02 };

/** A quiver's or an orb's model. */
export const offLook = (it: Item) => `gw_${armOf(it)?.look ?? armFor(it.kind, bracketOf(it.level), undefined, fineOf(it), it.id)[0]}`;

/** Her quiver, on her back (on the chest bone, behind and over her left shoulder). */
function quiverOn(f: Figure, it: Item | undefined) {
  const chest = f.body.getObjectByName('chest');
  if (!chest) return;
  const want = it ? `${it.id}` : null;
  if ((chest.userData.quiver ?? null) === want) return;
  chest.userData.quiver = want;
  chest.getObjectByName('worn-quiver')?.removeFromParent();
  if (!it) return;
  void propGroup(offLook(it)).then(g => {
    if (chest.userData.quiver !== want) return;
    const holder = new THREE.Group(); holder.name = 'worn-quiver';
    holder.position.set(QUIVER.x, QUIVER.y, QUIVER.z); holder.rotation.set(QUIVER.rx, 0, QUIVER.rz);
    figureHeights(g); ours(g); g.scale.setScalar(1.05); g.position.y = -0.34;
    holder.add(g); chest.add(holder);
  });
}
/** Where the quiver sits on the chest bone (its frame: y up the spine, z out of her front). */
export const QUIVER = { x: 0.1, y: 0.35, z: -0.4, rx: 0, rz: -0.5 };
