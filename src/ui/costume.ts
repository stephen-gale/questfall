// People dressed in clothes of their own, piece by piece (the named villains, villainPeople.ts): a player's figure of their people,
// each piece a shape the heroes' armour already has (a shared set's, `cloth7`; any class's set's, `warlock7`; or a boss's own,
// `cloth_captains_tricorne`) repainted in three colours (repaint.ts), so nobody needs a model of their own.
import * as THREE from 'three';
import type { GearSlot, Item, Style } from '../engine/loot';
import { wearBeard, type Beard } from './beards';
import { HELMS } from './armourSkins';
import { cutClothes, plainAs, type Plain } from './clothes';
import type { RivalType } from '../engine/rivals';
import { ENEMIES, type EnemyType } from '../engine/tuning';
import { coat, dress, setsWorn } from './gearLook';
import { wearFacial, type Facial } from './facial';
import { FACIAL } from './facialStyles';
import { HAIRSTYLES, HORNS } from './hairStyles';
import { drape } from './drape';
import { dressHair, dressHorns, type Style as Hairdo } from './hairdo';
import { hatted } from './hats';
import { cutHair, type Cut } from './locks';
import { figureOf, haunt, type Figure, type ModelKey } from './models';
import { keepPaint } from './paint';
import { dyed, groom, whoOf, type Look } from './groom';
import type { RaceId, Sex } from './races';
import { heroOf } from './physique';
import { fetchWorn, hangShared, type SharedSet } from './tierSets';

export type Costume = Item & { costume?: readonly [shape: string, colours?: string] };
/** Somebody: whose armour they can wear (which figure), their people, and what they've on. `hair` and `skin`: if not their people's own. */
export interface Person {
  cls: 'knight' | 'rogue' | 'mage'; race: RaceId; sex: Sex;
  hair?: number; skin?: number;
  /** What his eyes burn with, if his people's don't: a Dark Iron's red. */
  eyes?: number;
  worn: Partial<Record<GearSlot, string>>; style?: Style;
  /** Slots with no armour in them: `bare` skin, or plain clothes in a colour of their own (clothes.ts). The sleeves are the shoulders'. */
  plain?: Partial<Record<GearSlot, Plain>>;
  /** A robe's shape and colours worn from the waist down only, under a short top. */
  skirt?: string;
  /** How his hair's cut, if not cropped close as the figure's is (locks.ts). */
  cut?: Cut;
  /** Or a style of WoW's own (hairStyles.ts; null: bald), or its name among his people's. */
  hairdo?: Hairdo | string | null;
  /** His beard, tusks or tendrils, or her rings (facialStyles.ts). */
  facial?: Facial;
  /** Or by its name among his people's (an Undead's Features). */
  face?: string;
  /** A Tauren's horns, or their name among his people's, and which of their three colours (dark, brown, pale). */
  horns?: Hairdo | string; hornColour?: number;
  /** War paint all over his head. */
  paint?: number;
  /** A cloak over a set that has none: the sheet it's alone on (`plate550`). */
  cape?: string;
  /** A tall hat of his own (`HATS`, hats.ts): its shape, colour and trim. */
  hat?: string;
  /** His beard's shape (beards.ts), and its colour if not his hair's. */
  beard?: Beard; beardhair?: number;
  /** How far his long beard (`facial`) is brought forward, to hang over his clothes (m). */
  beardout?: number;
  /** What the tailored helm drawn for them alone hides (as `HELMS`): h hair, e ears, n nose and mouth. */
  covers?: string;
  /** As a player's own is chosen (groom.ts). */
  look?: Look;
  /** Nothing in their hands (a knight's figure has a sword of its own). */
  empty?: true;
  /** In a Priest's Shadowform: dark, violet and half seen through. */
  shadow?: true;
}
const STUFF = { knight: 'plate', rogue: 'leather', mage: 'cloth' } as const;
const WEAPON = { main: 'one', off: 'one', two: 'two', ranged: 'ranged', shield: 'shield', quiver: 'orb' } as const;

export const personModel = (p: Person): ModelKey => figureOf(p.cls, p.race, p.sex);
/** What they've on, as things to dress a figure in. A weapon is its model's name, and its kind if not a sword (`frostbite_staff staff`). */
function wornBy(p: Person): Partial<Record<GearSlot, Item>> {
  const worn: Partial<Record<GearSlot, Item>> = {};
  let id = 9e8;
  for (const [slot, what] of Object.entries(p.skirt ? { ...p.worn, chest: p.skirt } : p.worn) as [GearSlot, string][]) {
    const [shape, ...rest] = what.split(' '), held = slot in WEAPON;
    worn[slot] = { id: id++, kind: held ? WEAPON[slot as keyof typeof WEAPON] : slot, name: '', level: 55, rarity: 'green', suffixes: [], stats: {},
      ...(held ? { weapon: rest[0] ?? 'sword' } : { material: STUFF[p.cls] }), costume: [shape, !held && rest.length ? rest.join(' ') : undefined] } as unknown as Costume;
  }
  return worn;
}
/** Whose ways he moves and fights in: the hero's he's dressed as, by what he holds, or a caster's if his kind casts. */
export function waysOfPerson(p: Person, type: EnemyType): RivalType {
  const by = ENEMIES[type].clipAttack;
  return by.startsWith('Spellcast') ? 'rivalmage' : by.includes('Ranged') ? 'rivalhunter' : p.worn.two ? 'rivalwarrior' : p.worn.off ? 'rivalrogue' : 'rivaldruid'; // (the one of them who swings one weapon in one hand)
}
/** Their figure (already made) dressed as they are, `ghost`: see-through. What they wear is fetched, then put on a piece or two a frame, for each is
 *  painted as it's first seen; they're not to be seen till they're dressed. */
export function dressPerson(f: Figure, p: Person, ghost = false): Figure {
  const all = wornBy(p), slots = Object.keys(all) as GearSlot[], style = p.style ?? (p.worn.two ? 'two' : p.worn.shield ? 'shield' : 'dual'), sets = setsWorn(all, p.cls), race = p.race === 'human' ? undefined : p.race;
  if (p.cape) sets.shared.push(p.cape as SharedSet);
  if (p.covers !== undefined && p.worn.head) HELMS[p.worn.head.split(' ')[0]] = p.covers;
  let on = 0; f.body.visible = false; f.body.userData.bareChest = !!p.plain?.chest; if (p.empty) f.body.userData.empty = true; if (p.look) groom(f, p.look);
  const next = () => {
    const from = performance.now();
    do { f.body.userData.partly = on + 1 < slots.length; dress(f, Object.fromEntries(slots.slice(0, ++on).map(s => [s, all[s]])), style, p.cls); } while (on < slots.length && performance.now() - from < 4);
    if (on < slots.length) { requestAnimationFrame(next); return; }
    const mats = (f.body.userData.dressing as { mats: Partial<Record<GearSlot, THREE.Material>> } | undefined)?.mats ?? {};
    if (p.skirt) { skirted(f, p.skirt.split(' ')[0]); const m = mats.chest as THREE.MeshStandardMaterial | undefined; if (m?.map) { m.map = null; m.color.setHex(0xffffff); m.metalness = 0; m.roughness = 0.95; m.needsUpdate = true; } cutClothes(f.body); }
    for (const [slot, m] of Object.entries(mats) as [GearSlot, THREE.Material][]) plainAs(m, p.plain?.[slot], p.skin);
    if (p.cape) { hangShared(f, p.cape as SharedSet, 'chest', race); const o = f.body.getObjectByName(`${p.cape}_chest`); if (o) { o.visible = true; coat(f, o, undefined); } }
    if (p.hairdo !== undefined) dressHair(f, p.race, p.sex === 'she', typeof p.hairdo === 'string' ? HAIRSTYLES[whoOf(p.race, p.sex === 'she')][p.hairdo] : p.hairdo);
    const facial = p.facial ?? (p.face ? FACIAL[whoOf(p.race, p.sex === 'she')]?.[p.face] : undefined); if (facial) wearFacial(f, p.race, p.sex === 'she', facial, p.beardout);
    if (p.horns) dressHorns(f, p.race, p.sex === 'she', typeof p.horns === 'string' ? HORNS[whoOf(p.race, p.sex === 'she')][p.horns] : p.horns, p.hornColour, p.skin);
    if (p.hair !== undefined || p.skin !== undefined || p.eyes !== undefined) dyed(f, p, false, true);
    if (p.cut) cutHair(f, p.cut);
    if (p.hat) hatted(f, p.hat);
    drape(f);
    if (p.beard) void wearBeard(f.body, p.beard, p.beardhair ?? p.hair).then(show); else show();
  };
  const show = () => {
    f.body.traverse(o => { const m = o as THREE.Mesh; if (m.name === 'Beard' && !f.materials.includes(m.material as THREE.MeshStandardMaterial)) f.materials.push(m.material as THREE.MeshStandardMaterial); });
    if (ghost) haunt(f.body);
    if (p.shadow) f.body.traverse(o => { const mesh = o as THREE.Mesh; if (mesh.isMesh) mesh.material = Array.isArray(mesh.material) ? mesh.material.map(inShadow) : inShadow(mesh.material); });
    f.body.visible = true; f.redressed?.();
  };
  void fetchWorn(sets.shared, sets.tiers, race, !!heroOf(f.key)?.other).then(next);
  return f;
}

/** A robe cut off at the waist (`WAIST` of the way up them), its cape gone with its top. (A copied geometry shares its notes with the one it's copied from.) */
const WAIST = 0.36;
function skirted(f: Figure, shape: string) {
  f.body.getObjectByName('Race_Hair')?.traverse(o => { const m = o as THREE.Mesh; if (m.userData.loose) m.geometry = m.userData.loose as THREE.BufferGeometry; }); // (long hair isn't tucked into a collar that's gone)
  f.body.getObjectByName(`${shape}_chest`)?.traverse(o => {
    const m = o as THREE.Mesh; if (!m.isMesh || m.geometry.userData.skirt) return;
    const g = m.geometry.clone(), P = g.getAttribute('paintP'), x = g.getIndex()!, keep: number[] = [];
    for (let i = 0; i < x.count; i += 3) { const t = [x.getX(i), x.getX(i + 1), x.getX(i + 2)]; if (t.every(v => P.getY(v) < WAIST)) keep.push(...t); }
    g.setIndex(keep); g.userData = { ...g.userData, skirt: true }; m.geometry = g;
  });
}
const inShadow = (from: THREE.Material): THREE.Material => {
  const m = from.clone() as THREE.MeshStandardMaterial; keepPaint(m);
  m.color?.multiply(new THREE.Color(0x6a48b0)); m.emissive?.set(0x1c0c34); m.transparent = true; m.opacity = 0.78; return m;
};
