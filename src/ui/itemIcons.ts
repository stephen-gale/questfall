// Item icons: a painted picture of the very piece, drawn from its model (scripts/item-icons.mjs, public/item-icons/),
// framed in the item's rarity colour. Grey junk's are painted (scripts/icons/extras.py, public/junk/). While one loads, the piece's shape (game-icons.net, credited),
// tinted by its class. Empty slots show the shape faintly.
import { ARMOUR_SLOTS, armourType, bracketOf, setOf, setTier, type ClassId, type GearSlot, type Item } from '../engine/loot';
import { armOf } from '../engine/bossLoot';
import { asset } from './asset';
import { iconPath } from './gameIcons';
import { lookOf, offLook, suitFor } from './gearLook';

/** Each class's metal, light to dark (the same colours as the armour on the warrior: BRACKET_METAL in gearLook.ts). */
export const TINT: [string, string][] = [
  ['#b8a690', '#5a4a3a'], ['#c0c4c8', '#585e66'], ['#eef2f6', '#7a8590'],
  ['#c8d8f0', '#3e5272'], ['#8a8e98', '#2a2c32'], ['#f6e0a0', '#8a6420'],
];
/** Grey junk's tint: dull, whatever its level. */
const JUNK_TINT: [string, string] = ['#b4aca0', '#4a4440'];
/** The icon for an item: its slot's shape, a weapon's by its type. */
const iconKey = (it: Item) => (it.kind === 'junk' ? 'bag' : it.kind === 'wrists' || it.kind === 'waist' ? it.kind : it.kind === 'one' ? (it.weapon === 'sword' ? 'weapon' : it.weapon === 'fist' ? 'hands' : `one_${it.weapon}`) : it.kind === 'two' ? (it.weapon === 'staff' ? 'ranged_staff' : `two_${it.weapon}`) : it.kind === 'ranged' ? `ranged_${it.weapon}` : it.material === 'leather' ? `l_${it.kind}` : it.material === 'cloth' ? `c_${it.kind}` : it.material === 'mail' ? `m_${it.kind}` : it.kind);
const SLOT_ICON: Record<GearSlot, string> = { head: 'head', shoulders: 'shoulders', chest: 'chest', wrists: 'wrists', hands: 'hands', waist: 'waist', legs: 'legs', feet: 'feet', main: 'weapon', off: 'weapon', shield: 'shield', two: 'two_sword', ranged: 'ranged_bow', quiver: 'quiver' };

/** Each icon's tint gets an id of its own: shared ids pointed every icon at the first one in the page, and when that
 *  one sat in something hidden (the closed quest card's rewards) the gradient wasn't drawn and the icons came out blank. */
let nextGrad = 0;
/** An item's picture: its file in public/item-icons/, and for armour which of the strip's pieces it is. `cls`: whose it is
 *  (the last class of armour looks different on each). */
export function pictureOf(it: Item, cls?: ClassId): { file: string; at?: number } | undefined {
  if (it.kind === 'junk') return { file: `junk/${(it.icon ?? 'j_cloth').slice(2)}` };
  if (it.kind === 'quiver' || it.kind === 'orb') return { file: offLook(it).replace('gw_', 'w_') };
  const type = armourType(it), at = (ARMOUR_SLOTS as readonly string[]).indexOf(it.kind);
  if (at < 0) return { file: lookOf(it).key.replace('gw_', 'w_') };
  const own = setOf(it), arm = armOf(it), suit = suitFor(it);
  if (arm) return { file: `b_${arm.skin}` };
  if (own) return { file: `a_${own}_t${setTier(it)}`, at };
  if (suit?.set !== undefined) return { file: `a_${type}${suit.set}`, at };
  return cls ? { file: `a_${cls}_t0`, at } : undefined;
}
/** An item's icon, `size` px square, `cls` the class looking at it. */
export function itemIcon(it: Item, size = 56, cls?: ClassId): string {
  const b = bracketOf(it.level), [a, c] = it.kind === 'junk' ? JUNK_TINT : TINT[b], id = `ig${nextGrad++}`;
  return `<span class="iicon ${it.rarity ?? 'green'}" style="width:${size}px;height:${size}px">
    <svg viewBox="0 0 512 512" style="fill:url(#${id})"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${c}"/></linearGradient></defs>${iconPath(iconKey(it))}</svg>${picture(pictureOf(it, cls))}</span>`;
}
const picture = (p: ReturnType<typeof pictureOf>) => (p ? `<em class="pic" style="background-image:url('${asset(p.file.includes('/') ? `${p.file}.webp` : `item-icons/${p.file}.webp`)}');${p.at === undefined ? '' : `background-size:${ARMOUR_SLOTS.length * 100}% 100%;background-position:${p.at * 100 / (ARMOUR_SLOTS.length - 1)}% 0`}"></em>` : '');

/** The Mage's empty slots: her cloth, a wand, an orb. */
const MAGE_SLOT_ICON: Partial<Record<GearSlot, string>> = { head: 'c_head', shoulders: 'c_shoulders', chest: 'c_chest', hands: 'c_hands', legs: 'c_legs', feet: 'c_feet', ranged: 'ranged_wand', quiver: 'orb' };
/** An empty slot: the shape, faint (the Mage's her own). */
export function slotIcon(slot: GearSlot, size = 56, mage = false): string {
  return `<span class="iicon empty" style="width:${size}px;height:${size}px"><svg viewBox="0 0 512 512">${iconPath((mage && MAGE_SLOT_ICON[slot]) || SLOT_ICON[slot])}</svg></span>`;
}
