// The armour that's fetched as it's first worn, each set a file of its own on each race's body.
// The sets shared by level and the classes' Tiers 0 to 1 (scripts/blender/plate.py, leather.py, cloth.py): taken out of the
// heroes' own files by scripts/wear.mjs (2026-12-24), so a hero comes down with none but what's on him.
// The class sets of Tiers 2, 2.5 and 3, and two helms and shoulders of Tier 0 and 0.5 (Steve 2026-12-23: "a census of all tiers from vanilla and build them", "every 10
// rifts"): each is a file of its own on each race's body (scripts/blender/tiers.py, scripts/build-tiers.mjs), fetched the
// first time it's worn, so the heroes themselves stay as quick to load. The piece is a skin of the hero's own bones.
import * as THREE from 'three';
import { asset } from './asset';
import { loadGltf, type Figure } from './models';
import { gnaw } from './barebones';
import { figureHeights, paintFigure } from './paint';
import { cloaked } from './cloak';
import { BARE, caped, uncapeSet } from './capes';
import { buildOf, heroOf, skin } from './physique';
import { tessellateScene } from './tessellate';
import { ARMOUR_SLOTS, type ClassId, type GearSlot, type SetTier } from '../engine/loot';

/** What each tier's files are called after the class (SETS in loot.ts: by tier). */
const FILE: Partial<Record<SetTier, string>> = { 3: '2', 4: '25', 5: '3', 6: '4', 7: '5', 8: '6', 9: '7', 10: '8', 11: '9', 12: '10' };
/** The classes whose Tier 0 and 0.5 have helms and shoulders here too, in place of the heroes' own (scripts/blender/tier0.py); the Dread
 *  Knight has no such set (his begin at Tier 7), but the suit he starts in is a file as Tier 0's are (dread.py). */
const FIRST: Partial<Record<ClassId, readonly GearSlot[]>> = { druid: ['head', 'shoulders'], priest: ['head', 'shoulders'], dreadknight: ARMOUR_SLOTS };
/** The file a piece of a class's set is in, if it has one: `tier` undefined for gear that shares the class's Tier 0 look. */
export const tierFile = (cls: ClassId, slot: GearSlot, tier: SetTier | undefined): string | undefined =>
  (tier ?? 0) > 1 ? FILE[tier!] : FIRST[cls]?.includes(slot) ? (tier ? '05' : '0') : undefined;
/** What each one's helm covers, as COVERS in gearLook.ts: `h` a race's beard and hair, `e` its ears, `n` its nose. */
export const TIER_COVERS: Record<ClassId, Record<string, string>> = {
  knight: { 2: 'hen', 25: 'en', 3: 'hen', 4: 'hen', 5: 'hen', 6: 'hen', 7: 'hen', 8: 'he', 9: 'he', 10: 'hen', 90: 'hn', 93: 'h' },
  paladin: { 2: 'hen', 25: 'en', 3: 'en', 4: 'he', 5: 'hen', 7: 'he', 8: 'hen', 9: 'he', 10: 'he', 90: 'hn' },
  rogue: { 2: 'hen', 25: 'hen', 3: 'hn', 4: 'hen', 5: 'hen', 7: 'hen', 8: 'hen', 9: 'hen', 10: 'hen', 90: 'h', 96: 'n' },
  archer: { 2: 'hen', 25: 'he', 3: 'hen', 4: 'hen', 5: 'hen', 6: 'he', 7: 'hen', 8: 'hen', 9: 'hen', 10: 'hen', 90: 'h' },
  druid: { '0': 'h', '05': 'h', 2: 'he', 25: 'he', 3: 'hen', 6: 'he', 7: 'he', 9: 'he', 10: 'he', 90: 'h' },
  mage: { 3: 'he', 5: 'he', 7: 'he', 8: 'hen', 9: 'he', 10: 'he', 90: 'n', 93: 'he' },
  priest: { 5: 'hen', 6: 'he', 8: 'hen', 9: 'he', 10: 'he', 90: 'n' },
  warlock: { 2: 'hen', 3: 'hen', 4: 'hen', 5: 'hen', 6: 'hen', 7: 'hen', 8: 'hen', 9: 'he', 10: 'hen', 90: 'n' },
  shaman: { 2: 'e', 25: 'he', 3: 'hen', 4: 'hen', 5: 'hen', 6: 'hen', 7: 'hen', 8: 'he', 9: 'hen', 10: 'hen', 90: 'h' },
  dreadknight: { '0': 'hen', 7: 'hen', 8: 'hen', 9: 'he', 10: 'hen', 90: 'hn' },
};

/** The same for the helms bosses leave that are models of their own (src/engine/bossArmour.ts, scripts/blender/iconic.py), by
 *  their ids. Their files are <material>_<id>[_<race>], one piece each. */
export const OWN_COVERS: Record<string, string> = {
  raging_berserkers_helm: 'he', horned_viking_helmet: 'he', golem_skull_helm: 'he', helm_of_endless_rage: 'hen', thundering_greathelm: 'e', faceplate_of_the_impenetrable: 'hen',
  crown_of_anasterian: 'hen', broken_ram_skull_helm: 'hen', landsouls_horned_greathelm: 'hen', big_bad_wolfs_head: 'hen', maulgars_warhelm: 'he', steelspine_faceguard: 'hn',
  blue_aspect_helm: 'e', cowl_of_defiance: 'hen', malefic_mask_of_the_shadows: 'hen', geistlords_punishment_sack: 'hen', uni_mind_headdress: 'he',
};

/** What a helm that's put on by its file covers: a boss's own (`plate_golem_skull_helm`), or one of any class's set (`warlock7`, in a costume). */
export const coversOf = (file: string): string => { const t = /^([a-z]+)(\d+)$/.exec(file); return t ? TIER_COVERS[t[1] as ClassId]?.[t[2]] ?? '' : OWN_COVERS[file.slice(file.indexOf('_') + 1)] ?? ''; };

/** Helms with a beard of their own, modelled as their one part that isn't metal or alight: left off a woman (`<class><file>`). */
const BEARDED = new Set(['knight8']);

/** How bright their gems, eyes and orbs burn (over the light on them): short of white, so each keeps its colour. */
const GLOW = 0.5;
const sets = new Map<string, THREE.Group>(), asked = new Map<string, Promise<void>>(), atlases = new Map<string, Promise<THREE.Texture>>();
/** What a set on a body is kept as: by race, and apart for the other sex on that body (the same file, drawn to their build). */
const setKey = (set: string, race?: string, other = false) => `${set}${race ? `_${race}` : ''}${other ? '+' : ''}`;
/** Fetch a set for a race; done at once if it's in. */
function fetchSet(set: string, race?: string, other = false): Promise<void> {
  const file = race ? `${set}_${race}` : set, key = setKey(set, race, other);
  let p = asked.get(key);
  if (p) return p;
  if (!atlases.has(set)) atlases.set(set, new THREE.TextureLoader().loadAsync(asset(`models/tiers/${set}.webp`)).then(t => { t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t; }));
  p = Promise.all([loadGltf(`models/tiers/${file}.glb`), atlases.get(set)!]).then(([g, map]) => {
    g.scene.traverse(o => {
      const m = o as THREE.Mesh;
      if (!m.isMesh) return;
      const mat = m.material as THREE.MeshStandardMaterial;
      mat.map = map; if (/_glow$/.test(mat.name)) mat.emissiveIntensity = GLOW;
    });
    uncapeSet(set, g.scene); if (race === 'deathless') gnaw(g.scene); figureHeights(g.scene); skin(g.scene, buildOf(race, !/^(knight|paladin|dreadknight|plate_)/.test(set) !== other, other)); // (cut for KayKit's figure: drawn to its wearer's)
    sets.set(key, g.scene);
  });
  p.catch(() => { asked.delete(key); atlases.delete(set); }); // (offline or a bad fetch: asked for again the next time it's put on)
  asked.set(key, p);
  return p;
}

/** Put the slots' pieces on a figure (`want`: each slot's tierFile) and take the others off. Returns the slots whose
 *  set isn't in yet; `again` is called once when it is. */
export function wearTiers(f: Figure, cls: ClassId | undefined, race: string | undefined, want: Partial<Record<GearSlot, string>>, again: () => void): Set<GearSlot> {
  const waiting = new Set<GearSlot>(), on = (f.body.userData.tierOn ??= {}) as Partial<Record<GearSlot, { id: string; parts: THREE.Object3D[] }>>;
  const loads = new Set<Promise<void>>(), other = !!heroOf(f.key)?.other;
  for (const slot of new Set([...Object.keys(on), ...Object.keys(want)] as GearSlot[])) {
    const file = want[slot], set = file?.[0] === '@' ? file.slice(1) : cls && file ? `${cls}${file}` : undefined, id = set && setKey(set, race, other);
    if (on[slot] && on[slot]!.id !== id) { for (const p of on[slot]!.parts) { p.removeFromParent(); (p as THREE.SkinnedMesh).skeleton.dispose(); } delete on[slot]; }
    if (!set || !id || on[slot]) continue;
    const from = sets.get(id);
    if (!from) { waiting.add(slot); loads.add(fetchSet(set, race, other)); continue; }
    on[slot] = { id, parts: bind(f, pieceOf(f, from, `Tier_${slot}`), slot === 'head' && BEARDED.has(set) && !!heroOf(f.key)?.woman) };
  }
  if (loads.size) void Promise.all(loads).then(again, () => { /* (the set it stands in for stays on) */ });
  return waiting;
}
/** A set's piece as this figure wears it: a player's chest has no cape. */
const pieceOf = (f: Figure, from: THREE.Object3D, name: string) => (caped(f) ? undefined : from.getObjectByName(name + BARE)) ?? from.getObjectByName(name);
/** Light on armour (a ray, a halo, a flame: the tailor's `ray`, `halo`, `flame`): see-through and added to what's behind it, its strength in its corners' alpha. */
const LIGHT = 'gw_light';
let lightMat: THREE.MeshBasicMaterial | undefined;
const lightOf = () => (lightMat ??= Object.assign(new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }), { name: LIGHT }));
/** A piece's meshes on the figure's own bones (`shaven`: without its beard). */
function bind(f: Figure, piece: THREE.Object3D | undefined, shaven = false): THREE.Object3D[] {
  const out: THREE.Object3D[] = [], bones = (f.body.userData.bones ??= boneMap(f.body)) as Map<string, THREE.Bone>;
  piece?.traverse(o => {
    const m = o as THREE.SkinnedMesh;
    if (!m.isSkinnedMesh || shaven && !/_(metal|glow)$/.test((m.material as THREE.Material).name)) return;
    const shine = (m.material as THREE.Material).name === LIGHT, mat = shine ? lightOf() as unknown as THREE.MeshStandardMaterial : (m.material as THREE.MeshStandardMaterial).clone();
    if (!shine && !/_glow$/.test(mat.name)) { mat.emissive = new THREE.Color(0, 0, 0); paintFigure(mat); f.materials.push(mat); } // (as makeFigure's: a glow keeps its light, and stays out of the hit flash)
    const s = new THREE.SkinnedMesh(m.geometry, mat);
    s.name = piece.name.replace(BARE, ''); s.castShadow = !shine; s.frustumCulled = false;
    f.body.add(s);
    s.bind(new THREE.Skeleton(m.skeleton.bones.map(b => bones.get(b.name)!), m.skeleton.boneInverses), m.bindMatrix);
    if (caped(f) && /chest$/.test(piece.name)) cloaked(f.body, s); // (its cape blows about: cloak.ts)
    out.push(s);
  });
  return out;
}
const boneMap = (body: THREE.Object3D) => { const m = new Map<string, THREE.Bone>(); body.traverse(o => { if ((o as THREE.Bone).isBone && !m.has(o.name)) m.set(o.name, o as THREE.Bone); }); return m; };

/** A shared set's name: its kind of armour and its number there (setOf in gearLook.ts). */
export type SharedSet = `${'plate' | 'leather' | 'cloth'}${number}`;
/** Fetch a shared set for a race; done at once if it's in. */
function fetchShared(set: SharedSet, race?: string, other = false): Promise<void> {
  const file = race ? `${set}_${race}` : set, key = setKey(set, race, other);
  let p = asked.get(key);
  if (p) return p;
  if (!atlases.has(set)) atlases.set(set, new THREE.TextureLoader().loadAsync(asset(`models/wear/${set}.webp`)).then(t => { t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }));
  p = Promise.all([loadGltf(`models/wear/${file}.glb`), atlases.get(set)!]).then(([g, map]) => {
    g.scene.traverse(o => {
      const mat = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined;
      for (const slot of (mat?.userData.atlas ?? []) as ('map' | 'emissiveMap')[]) mat![slot] = map;
    });
    uncapeSet(set, g.scene); if (race === 'deathless') gnaw(g.scene); figureHeights(g.scene); skin(g.scene, buildOf(race, !set.startsWith('plate') !== other, other));
    tessellateScene(g.scene); // (the first plate, whose parts are plain ones; the rest are left as they are)
    sets.set(key, g.scene);
  });
  p.catch(() => { asked.delete(key); atlases.delete(set); });
  asked.set(key, p);
  return p;
}
/** Hang a shared set's piece on a figure, hidden, unless it's there already. Its set not in yet: what to wait for. */
export function hangShared(f: Figure, set: SharedSet, slot: GearSlot, race: string | undefined): Promise<void> | null {
  const name = `${set}_${slot}`;
  if (f.body.getObjectByName(name)) return null;
  const other = !!heroOf(f.key)?.other, from = sets.get(setKey(set, race, other));
  if (!from) return fetchShared(set, race, other);
  const piece = new THREE.Group(); piece.name = name; piece.visible = false; f.body.add(piece);
  const bits = bind(f, pieceOf(f, from, name)); if (bits.length) piece.add(...bits); // (some sheets have nothing for a slot)
  return null;
}
/** Fetch the sets a character wears, so they're on from the first frame. */
export const fetchWorn = (shared: SharedSet[], tiers: string[], race?: string, other = false) => Promise.all([...shared.map(s => fetchShared(s, race, other)), ...tiers.map(s => fetchSet(s, race, other))]).then(() => undefined, () => undefined);
