// Professions (Steve 2026-12-24: "Build out professions but don't enable in game yet. Have them ready to go"): off until
// PROFESSIONS.on (tuning.ts), and while it's off nothing here is earned, shown or saved.
//
// Every character has all fourteen. Four gather and ten make. Materials come mostly from quests, and from mobs, veins,
// herbs and fishing pools along the way; all of a player's characters share them and they take no bag space. What's made
// goes on a place (the weapon's, the chest's), not on the piece worn there, so new gear never needs it doing again; it's
// kept for good, and whatever has been made can be swapped back in for nothing. Making takes materials and coin.
import { ARMOUR_OF, CLASS_GEAR, EPIC, LOOT, PRIMARY, armourFor, isCaster, ratingFor, rollItem, type ClassId, type GearSlot, type Item, type ItemKind, type ShotWith, type WeaponType } from './loot';
import { FAR, type FarZone } from './maps/continents';
import { JUNK_KINDS, MAX_LEVEL, MONEY, PROFESSIONS, type AbilityId, type EnemyType } from './tuning';
import type { Effects } from './talents';
import type { ZoneKind } from './world';

export type Profession = 'mining' | 'herbalism' | 'skinning' | 'fishing' | 'blacksmithing' | 'leatherworking' | 'tailoring' | 'enchanting' | 'jewelcrafting' | 'inscription' | 'alchemy' | 'engineering' | 'cooking' | 'firstaid';
export const PROFESSION_NAMES: Record<Profession, string> = {
  mining: 'Mining', herbalism: 'Herbalism', skinning: 'Skinning', fishing: 'Fishing',
  blacksmithing: 'Blacksmithing', leatherworking: 'Leatherworking', tailoring: 'Tailoring', enchanting: 'Enchanting', jewelcrafting: 'Jewelcrafting',
  inscription: 'Inscription', alchemy: 'Alchemy', engineering: 'Engineering', cooking: 'Cooking', firstaid: 'First Aid',
};
export const PROFESSION_IDS = Object.keys(PROFESSION_NAMES) as Profession[];
/** WoW's ranks of a profession, the lowest first. */
export const TITLES = ['Apprentice', 'Journeyman', 'Expert', 'Artisan', 'Master', 'Grand Master'] as const;

// ── Materials ────────────────────────────────────────────────────────────────────────────

export type Tier = 1 | 2 | 3 | 4 | 5 | 6;
export type MatKind = 'ore' | 'leather' | 'cloth' | 'herb' | 'dust' | 'gem' | 'fish';
export type MatId = `${MatKind}${Tier}` | 'rare4' | 'rare5' | 'rare6';
/** How many of each material there are. */
export type Mats = Partial<Record<MatId, number>>;
/** Every material, under WoW's own names, the lowest tier first. */
export const MAT_NAMES: Record<MatKind, readonly [string, string, string, string, string, string]> = {
  ore: ['Copper Ore', 'Iron Ore', 'Mithril Ore', 'Thorium Ore', 'Adamantite Ore', 'Saronite Ore'],
  leather: ['Light Leather', 'Heavy Leather', 'Thick Leather', 'Rugged Leather', 'Knothide Leather', 'Borean Leather'],
  cloth: ['Linen Cloth', 'Silk Cloth', 'Mageweave Cloth', 'Runecloth', 'Netherweave Cloth', 'Frostweave Cloth'],
  herb: ['Peacebloom', 'Kingsblood', 'Sungrass', 'Dreamfoil', 'Terocone', 'Lichbloom'],
  dust: ['Strange Dust', 'Vision Dust', 'Dream Dust', 'Illusion Dust', 'Arcane Dust', 'Infinite Dust'],
  gem: ['Tigerseye', 'Moss Agate', 'Citrine', 'Star Ruby', 'Living Ruby', 'Cardinal Ruby'],
  fish: ['Raw Brilliant Smallfish', 'Raw Bristle Whisker Catfish', 'Raw Mithril Head Trout', 'Raw Nightfin Snapper', 'Golden Darter', 'Dragonfin Angelfish'],
};
export const MAT_KINDS = Object.keys(MAT_NAMES) as MatKind[];
/** The rare one of the old world, Outland and Northrend, for the epics (rare elites and the bosses of quests, at 60). */
export const RARE_NAMES = { rare4: 'Living Essence', rare5: 'Primal Might', rare6: 'Frozen Orb' } as const;
export const TIERS = [1, 2, 3, 4, 5, 6] as const;
export const mat = (kind: MatKind, tier: Tier): MatId => `${kind}${tier}`;
export const MATS: MatId[] = [...TIERS.flatMap(t => MAT_KINDS.map(k => mat(k, t))), 'rare4', 'rare5', 'rare6'];
export const tierOf = (id: MatId) => Number(id.slice(-1)) as Tier;
export const kindOf = (id: MatId) => id.slice(0, -1) as MatKind | 'rare';
export const matName = (id: MatId): string => id in RARE_NAMES ? RARE_NAMES[id as keyof typeof RARE_NAMES] : MAT_NAMES[kindOf(id) as MatKind][tierOf(id) - 1];
const isMat = (id: string): id is MatId => (MATS as string[]).includes(id);
/** A stored count of materials, only what's real kept. */
export const asMats = (x: unknown): Mats => Object.fromEntries(Object.entries((x && typeof x === 'object' ? x : {}) as Record<string, unknown>).filter(([k, n]) => isMat(k) && typeof n === 'number' && Number.isFinite(n) && n > 0).map(([k, n]) => [k, Math.floor(n as number)]));

/** The tier a zone's mobs, veins and quests give: Outland's and Northrend's their own, the old world's by your level. */
export function tierHere(zone: ZoneKind, level: number): Tier {
  const far = (FAR as Partial<Record<ZoneKind, FarZone>>)[zone]?.continent;
  return far === 'outland' ? 5 : far === 'northrend' ? 6 : tierAt(level);
}
export const tierAt = (level: number): Tier => (level >= PROFESSIONS.levels[3] ? 4 : level >= PROFESSIONS.levels[2] ? 3 : level >= PROFESSIONS.levels[1] ? 2 : 1);
/** What a mob leaves (JUNK_KINDS: by its family), and so what a quest for it pays. */
export const leavings = (type: EnemyType): MatKind => (JUNK_KINDS.find(k => k.match.test(type)) ?? JUNK_KINDS[JUNK_KINDS.length - 1]).mat;

// ── Gathering ────────────────────────────────────────────────────────────────────────────

/** Which profession a material comes by: the gatherers' own; dust is disenchanted, gems come up with the ore, cloth is only found. */
export const GATHERED: Partial<Record<MatKind, Profession>> = { ore: 'mining', gem: 'mining', herb: 'herbalism', leather: 'skinning', fish: 'fishing' };
/** How much each gathering profession has brought in, by all the player's characters. */
export type Gathered = Partial<Record<Profession, number>>;
/** A gatherer's rank (0 to 5) for that much gathered. */
export const gatherRank = (n: number) => PROFESSIONS.gather.filter(x => n >= x).length;
/** Materials that come in, with what the gatherer's rank adds: the store and the count gathered both added to. */
export function bank(store: Mats, gathered: Gathered, got: Mats): Mats {
  const all: Mats = {};
  for (const [id, n] of Object.entries(got) as [MatId, number][]) {
    const by = GATHERED[kindOf(id) as MatKind], more = by ? Math.floor(n * PROFESSIONS.rankYield * gatherRank(gathered[by] ?? 0) + 1e-6) : 0;
    all[id] = n + more; store[id] = (store[id] ?? 0) + n + more;
    if (by) gathered[by] = (gathered[by] ?? 0) + n;
  }
  return all;
}

// ── What's made ──────────────────────────────────────────────────────────────────────────

/** Where it goes. One thing is on each at a time. */
export type Place = 'weapon' | 'edge' | 'head' | 'shoulders' | 'chest' | 'kit' | 'wrists' | 'hands' | 'waist' | 'legs' | 'feet' | 'red' | 'yellow' | 'blue' | 'meta' | 'flask' | 'meal' | 'bandage' | 'bags' | 'stone';
export const PLACE_NAMES: Record<Place, string> = {
  weapon: 'Weapon', edge: 'Edge', head: 'Goggles', shoulders: 'Shoulders', chest: 'Chest', kit: 'Armour kit', wrists: 'Wrists', hands: 'Hands', waist: 'Belt', legs: 'Legs', feet: 'Feet',
  red: 'Red gem', yellow: 'Yellow gem', blue: 'Blue gem', meta: 'Meta gem', flask: 'Flask', meal: 'Meal', bandage: 'Bandages', bags: 'Bag', stone: 'Trinket',
};
export const PLACES = Object.keys(PLACE_NAMES) as Place[];

type Who = 'melee' | 'hunter' | 'caster';
const whoOf = (cls: ClassId): Who => isCaster(cls) ? 'caster' : cls === 'archer' ? 'hunter' : 'melee';

/** A line of things made one better than the last: `at` full rank (tier 6) its effects are `most`, less by RAMP below. */
export interface Line {
  id: string; prof: Profession; place: Place; who?: Who[]; // (none: everyone)
  uses: [MatKind, MatKind]; // its main material and the other
  names: Partial<Record<Tier, string>>; // by tier (none: that tier has none)
  most: Effects; // at tier 6
  what: string; // what it does, for its line on the screen, if its effects don't say (a chance on a blow)
}
/** What each tier's is worth, against the best. */
const RAMP: Record<Tier, number> = { 1: 0.18, 2: 0.3, 3: 0.44, 4: 0.6, 5: 0.8, 6: 1 };
const six = (...n: (string | 0)[]) => Object.fromEntries(n.map((x, i) => [i + 1, x]).filter(([, x]) => x)) as Partial<Record<Tier, string>>;
const L = (id: string, prof: Profession, place: Place, uses: [MatKind, MatKind], names: (string | 0)[], most: Effects, who?: Who[], what = ''): Line => ({ id, prof, place, uses, names: six(...names), most, what, ...(who ? { who } : {}) });

export const LINES: Line[] = [
  // The weapon: a plain enchantment, or one that goes off now and then.
  L('striking', 'enchanting', 'weapon', ['dust', 'ore'], ['Minor Striking', 'Lesser Striking', 'Striking', 'Superior Striking', 'Major Striking', 'Superior Potency'], { might: 0.05 }, ['melee', 'hunter']),
  L('spellpower', 'enchanting', 'weapon', ['dust', 'gem'], ['Lesser Intellect', 'Winter\'s Might', 'Mighty Intellect', 'Spellpower', 'Major Spellpower', 'Mighty Spellpower'], { might: 0.05 }, ['caster']),
  L('fiery', 'enchanting', 'weapon', ['dust', 'ore'], [0, 0, 'Fiery Weapon', 0, 'Sunfire', 'Icebreaker'], { burn: 0.45 }, undefined, `${pc(PROFESSIONS.burn)} chance to burn`),
  L('lifesteal', 'enchanting', 'weapon', ['dust', 'herb'], [0, 0, 0, 'Lifestealing', 'Battlemaster', 'Lifeward'], { drain: 0.045 }, undefined, `${pc(PROFESSIONS.drain)} chance to heal`),
  L('crusader', 'enchanting', 'weapon', ['dust', 'gem'], [0, 0, 0, 'Crusader', 'Mongoose', 'Berserking'], { rally: 0.25 }, undefined, `every ${PROFESSIONS.rally.every} blows, the next ${PROFESSIONS.rally.blows}`),
  // Its edge: a smith's stone, an enchanter's oil, an engineer's scope.
  L('stone', 'blacksmithing', 'edge', ['ore', 'cloth'], ['Rough Sharpening Stone', 'Heavy Sharpening Stone', 'Solid Sharpening Stone', 'Dense Sharpening Stone', 'Adamantite Sharpening Stone', 'Titanium Weapon Chain'], { crit: 0.02 }, ['melee']),
  L('oil', 'enchanting', 'edge', ['dust', 'herb'], ['Minor Wizard Oil', 'Lesser Wizard Oil', 'Wizard Oil', 'Brilliant Wizard Oil', 'Superior Wizard Oil', 'Exceptional Wizard Oil'], { crit: 0.02 }, ['caster']),
  L('scope', 'engineering', 'edge', ['ore', 'gem'], ['Crude Scope', 'Standard Scope', 'Deadly Scope', 'Sniper Scope', 'Khorium Scope', 'Heartseeker Scope'], { crit: 0.02 }, ['hunter']),
  // The armour, piece by piece.
  L('goggles', 'engineering', 'head', ['ore', 'gem'], ['Flying Tiger Goggles', 'Green Tinted Goggles', 'Rose Colored Goggles', 'Master Engineer\'s Goggles', 'Deathblow X11 Goggles', 'Armored Titanium Goggles'], { crit: 0.012 }),
  L('axe', 'inscription', 'shoulders', ['herb', 'dust'], [0, 0, 0, 'Lesser Inscription of the Axe', 'Greater Inscription of Vengeance', 'Master\'s Inscription of the Axe'], { might: 0.03 }, ['melee', 'hunter']),
  L('storm', 'inscription', 'shoulders', ['herb', 'dust'], [0, 0, 0, 'Lesser Inscription of the Storm', 'Greater Inscription of Discipline', 'Master\'s Inscription of the Storm'], { might: 0.03 }, ['caster']),
  L('pinnacle', 'inscription', 'shoulders', ['herb', 'dust'], [0, 0, 0, 'Lesser Inscription of the Pinnacle', 'Greater Inscription of Warding', 'Master\'s Inscription of the Pinnacle'], { vigour: 0.03 }),
  L('health', 'enchanting', 'chest', ['dust', 'cloth'], ['Minor Health', 'Lesser Health', 'Greater Health', 'Major Health', 'Exceptional Health', 'Super Health'], { vigour: 0.06 }),
  L('stats', 'enchanting', 'chest', ['dust', 'gem'], [0, 0, 'Minor Stats', 'Greater Stats', 'Exceptional Stats', 'Powerful Stats'], { might: 0.02, vigour: 0.03 }),
  L('kit', 'leatherworking', 'kit', ['leather', 'cloth'], ['Light Armor Kit', 'Heavy Armor Kit', 'Thick Armor Kit', 'Rugged Armor Kit', 'Heavy Knothide Armor Kit', 'Heavy Borean Armor Kit'], { plating: 0.1 }),
  L('bracer', 'enchanting', 'wrists', ['dust', 'leather'], ['Minor Stamina', 'Lesser Stamina', 'Stamina', 'Superior Stamina', 'Fortitude', 'Major Stamina'], { vigour: 0.03 }),
  L('strength', 'enchanting', 'hands', ['dust', 'ore'], [0, 'Strength', 'Greater Strength', 'Assault', 'Major Strength', 'Crusher'], { might: 0.02 }, ['melee']),
  L('agility', 'enchanting', 'hands', ['dust', 'leather'], [0, 'Agility', 'Greater Agility', 'Superior Agility', 'Major Agility', 'Crusher'], { might: 0.02 }, ['hunter']),
  L('blasting', 'enchanting', 'hands', ['dust', 'cloth'], [0, 'Frost Power', 'Fire Power', 'Shadow Power', 'Major Spellpower', 'Exceptional Spellpower'], { might: 0.02 }, ['caster']),
  L('buckle', 'blacksmithing', 'waist', ['ore', 'leather'], [0, 0, 0, 0, 0, 'Eternal Belt Buckle'], { vigour: 0.02 }),
  L('cobra', 'leatherworking', 'legs', ['leather', 'gem'], [0, 0, 0, 'Cobrahide Leg Armor', 'Nethercobra Leg Armor', 'Icescale Leg Armor'], { might: 0.03 }, ['melee', 'hunter']),
  L('cleft', 'leatherworking', 'legs', ['leather', 'ore'], [0, 0, 0, 'Clefthide Leg Armor', 'Nethercleft Leg Armor', 'Frosthide Leg Armor'], { vigour: 0.05 }, ['melee', 'hunter']),
  L('runic', 'tailoring', 'legs', ['cloth', 'dust'], [0, 0, 0, 'Mystic Spellthread', 'Runic Spellthread', 'Brilliant Spellthread'], { might: 0.03 }, ['caster']),
  L('golden', 'tailoring', 'legs', ['cloth', 'gem'], [0, 0, 0, 'Silver Spellthread', 'Golden Spellthread', 'Sapphire Spellthread'], { vigour: 0.05 }, ['caster']),
  L('boots', 'enchanting', 'feet', ['dust', 'leather'], ['Minor Stamina', 'Lesser Stamina', 'Stamina', 'Greater Stamina', 'Fortitude', 'Greater Fortitude'], { vigour: 0.03 }),
  L('swift', 'enchanting', 'feet', ['dust', 'gem'], [0, 0, 'Minor Speed', 0, 'Cat\'s Swiftness', 'Tuskarr\'s Vitality'], { move: 0.06, vigour: 0.012 }),
  L('rocket', 'engineering', 'feet', ['ore', 'leather'], [0, 0, 'Goblin Rocket Boots', 0, 'Rocket Boots Xtreme', 'Nitro Boosts'], { move: 0.1 }),
  // The sockets.
  L('red', 'jewelcrafting', 'red', ['gem', 'ore'], ['Bold Tigerseye', 'Bold Moonstone', 'Bold Citrine', 'Bold Star Ruby', 'Bold Living Ruby', 'Bold Cardinal Ruby'], { might: 0.03 }, ['melee']),
  L('redagi', 'jewelcrafting', 'red', ['gem', 'ore'], ['Delicate Tigerseye', 'Delicate Moonstone', 'Delicate Citrine', 'Delicate Star Ruby', 'Delicate Living Ruby', 'Delicate Cardinal Ruby'], { might: 0.03 }, ['hunter']),
  L('redint', 'jewelcrafting', 'red', ['gem', 'ore'], ['Runed Tigerseye', 'Runed Moonstone', 'Runed Citrine', 'Runed Star Ruby', 'Runed Living Ruby', 'Runed Cardinal Ruby'], { might: 0.03 }, ['caster']),
  L('yellow', 'jewelcrafting', 'yellow', ['gem', 'dust'], ['Smooth Malachite', 'Smooth Jade', 'Smooth Golden Pearl', 'Smooth Large Opal', 'Smooth Dawnstone', 'Smooth King\'s Amber'], { crit: 0.018 }),
  L('blue', 'jewelcrafting', 'blue', ['gem', 'fish'], ['Solid Shadowgem', 'Solid Moss Agate', 'Solid Aquamarine', 'Solid Blue Sapphire', 'Solid Star of Elune', 'Solid Majestic Zircon'], { vigour: 0.04 }),
  L('relentless', 'jewelcrafting', 'meta', ['gem', 'ore'], [0, 0, 0, 0, 'Relentless Earthstorm Diamond', 'Relentless Earthsiege Diamond'], { critDamage: 0.06 }),
  L('swiftsky', 'jewelcrafting', 'meta', ['gem', 'dust'], [0, 0, 0, 0, 'Swift Skyfire Diamond', 'Swift Skyflare Diamond'], { haste: 0.02, move: 0.02 }),
  // Drunk, eaten and kept: once, for good.
  L('flask', 'alchemy', 'flask', ['herb', 'fish'], ['Elixir of Lion\'s Strength', 'Elixir of Ogre\'s Strength', 'Elixir of Greater Agility', 'Elixir of the Mongoose', 'Flask of Relentless Assault', 'Flask of Endless Rage'], { might: 0.03 }, ['melee', 'hunter']),
  L('flaskint', 'alchemy', 'flask', ['herb', 'dust'], ['Elixir of Wisdom', 'Elixir of Firepower', 'Arcane Elixir', 'Flask of Supreme Power', 'Flask of Blinding Light', 'Flask of the Frost Wyrm'], { might: 0.03 }, ['caster']),
  L('titans', 'alchemy', 'flask', ['herb', 'ore'], ['Elixir of Minor Fortitude', 'Elixir of Fortitude', 'Elixir of Giants', 'Flask of the Titans', 'Flask of Fortification', 'Flask of Stoneblood'], { vigour: 0.05 }),
  L('feast', 'cooking', 'meal', ['fish', 'leather'], ['Brilliant Smallfish', 'Bristle Whisker Catfish', 'Mithril Head Trout', 'Baked Salmon', 'Fisherman\'s Feast', 'Fish Feast'], { vigour: 0.03 }),
  L('nightfin', 'cooking', 'meal', ['fish', 'herb'], [0, 0, 0, 'Nightfin Soup', 'Golden Fish Sticks', 'Firecracker Salmon'], { haste: 0.03, regenRes: 0.05 }),
  L('bandage', 'firstaid', 'bandage', ['cloth', 'herb'], ['Linen Bandage', 'Silk Bandage', 'Mageweave Bandage', 'Runecloth Bandage', 'Netherweave Bandage', 'Frostweave Bandage'], { regen: 0.6 }),
  // And what isn't for fighting.
  L('bag', 'tailoring', 'bags', ['cloth', 'leather'], ['Linen Bag', 'Small Silk Pack', 'Mageweave Bag', 'Runecloth Bag', 'Netherweave Bag', 'Frostweave Bag'], {}, undefined, 'bag'),
  L('philosopher', 'alchemy', 'stone', ['gem', 'herb'], [0, 0, 'Philosopher\'s Stone'], {}, undefined, 'transmutes'),
];
function pc(x: number) { return `${Math.round(x * 100)}%`; }
export const lineOf = (id: string) => LINES.find(l => l.id === id);
export const linesFor = (cls: ClassId) => LINES.filter(l => !l.who || l.who.includes(whoOf(cls)));
/** The tiers a line has, in order. */
export const ranksOf = (l: Line) => TIERS.filter(t => l.names[t]);
/** A line's effects at a tier. */
export const lineFx = (l: Line, tier: Tier): Effects => Object.fromEntries(Object.entries(l.most).map(([k, v]) => [k, Math.round(v * RAMP[tier] * 1e4) / 1e4]));

/** What a character has made: the best tier of each line, which line is on each place (none said: the last made), and the
 *  glyphs (every one made, and those set). */
export interface Works { made: Record<string, Tier>; on: Partial<Record<Place, string>>; glyphs?: AbilityId[]; set?: AbilityId[] }
export const noWorks = (): Works => ({ made: {}, on: {} });
/** Works as stored, only what's real kept. */
export function asWorks(x: unknown, cls: ClassId): Works {
  const w = (x && typeof x === 'object' ? x : {}) as Partial<Works>, out = noWorks(), mine = linesFor(cls);
  for (const l of mine) { const t = Number(w.made?.[l.id]) as Tier; if (l.names[t]) out.made[l.id] = t; }
  for (const p of PLACES) { const id = w.on?.[p]; if (id && out.made[id] && lineOf(id)!.place === p) out.on[p] = id; }
  if (Array.isArray(w.glyphs)) out.glyphs = [...new Set(w.glyphs.filter(g => typeof g === 'string'))];
  if (Array.isArray(w.set)) out.set = [...new Set(w.set.filter(g => out.glyphs?.includes(g)))].slice(0, PROFESSIONS.glyphs.length);
  return out;
}
/** Everything your works add to you, with talents' and gear's (`allFx` in talents.ts); nothing while professions are off. */
export function worksFx(w: Works | undefined): Effects {
  const out: Record<string, number> = {};
  if (!PROFESSIONS.on || !w) return out;
  for (const id of Object.values(w.on)) { const l = lineOf(id), t = w.made[id]; if (l && t) for (const [k, v] of Object.entries(lineFx(l, t))) out[k] = (out[k] ?? 0) + v; }
  return out;
}
/** A glyph set on one of your moves: what it does to it, as a talent's `mod`. */
export const glyphMod = (w: Works | undefined, own: AbilityId, cools: boolean) => PROFESSIONS.on && w?.set?.includes(own) ? cools ? { damage: 0, cooldown: PROFESSIONS.glyph.cooldown } : { damage: PROFESSIONS.glyph.damage, cooldown: 0 } : null;
/** How many glyphs can be set at a level. */
export const glyphSlots = (level: number) => PROFESSIONS.glyphs.filter(l => level >= l).length;
/** The bag slots a Tailor's bag adds. */
export const bagMore = (w: Works | undefined) => PROFESSIONS.on && w?.on.bags ? PROFESSIONS.bag * (w.made.bag ?? 0) : 0;

/** What something costs: materials and copper. */
export interface Cost { mats: Mats; coin: number }
const costs = (main: MatKind, other: MatKind, tier: Tier, k = 1): Cost => ({ mats: { [mat(main, tier)]: Math.ceil(PROFESSIONS.cost.main[tier - 1] * k), [mat(other, tier)]: Math.ceil(PROFESSIONS.cost.other[tier - 1] * k) }, coin: Math.round(coinAt(tier) * k / 10) * 10 });
const coinAt = (tier: Tier) => MONEY.train(PROFESSIONS.levels[tier - 1]) * PROFESSIONS.cost.coin * (tier > 4 ? tier - 3.5 : 1);
export const lineCost = (l: Line, tier: Tier): Cost => costs(l.uses[0], l.uses[1], tier);
/** Whether there's enough in hand for a cost. */
export const covers = (have: Mats, gold: number, c: Cost) => gold >= c.coin && (Object.entries(c.mats) as [MatId, number][]).every(([id, n]) => (have[id] ?? 0) >= n);
/** Take a cost out of the store (the copper is the caller's to take: `spend`). */
export function pay(store: Mats, c: Cost) { for (const [id, n] of Object.entries(c.mats) as [MatId, number][]) { store[id] = (store[id] ?? 0) - n; if (store[id]! <= 0) delete store[id]; } }

/** Why a tier of a line can't be made yet, or null if it can (materials and coin aside): your level, or the one before (Outland's
 *  and Northrend's go on top of the last; any of the old world's can be made outright). */
export function lineLock(w: Works, l: Line, tier: Tier, level: number): string | null {
  if (!l.names[tier] || (w.made[l.id] ?? 0) >= tier) return 'made';
  if (level < PROFESSIONS.levels[tier - 1]) return `Level ${PROFESSIONS.levels[tier - 1]}`;
  const before = ranksOf(l).filter(t => t < tier).pop();
  return tier > 4 && before && (w.made[l.id] ?? 0) < before ? `Needs ${l.names[before]}` : null;
}
/** The tier of a line to make next: the best open to you, stepping over the old world's lesser ones; or else the next to
 *  come; null once there's no better. */
export function nextTier(w: Works, l: Line, level: number): Tier | null {
  const left = ranksOf(l).filter(t => t > (w.made[l.id] ?? 0));
  return left.filter(t => !lineLock(w, l, t, level)).pop() ?? left[0] ?? null;
}
/** The best tier of a line the store has the materials for (a lower one, if the best is out of reach). */
export const bestMakeable = (w: Works, l: Line, level: number, have: Mats, gold: number): Tier | null =>
  ranksOf(l).filter(t => !lineLock(w, l, t, level) && covers(have, gold, lineCost(l, t))).pop() ?? null;
/** Made: on its place at once. */
export function makeLine(w: Works, l: Line, tier: Tier) { w.made[l.id] = tier; w.on[l.place] = l.id; }

/** A glyph's cost, at your level's tier. */
export const glyphCost = (level: number): Cost => costs('herb', 'dust', tierAt(level));
export function makeGlyph(w: Works, id: AbilityId, level: number) { (w.glyphs ??= []).push(id); setGlyph(w, id, level); }
/** A glyph set (in place of the first, every place taken) or taken out. */
export function setGlyph(w: Works, id: AbilityId, level: number) {
  const on = w.set ??= [];
  if (on.includes(id)) { w.set = on.filter(x => x !== id); return; }
  if (!w.glyphs?.includes(id) || !glyphSlots(level)) return;
  on.push(id); while (on.length > glyphSlots(level)) on.shift();
}

// ── Gear ─────────────────────────────────────────────────────────────────────────────────

/** Who makes a class's piece of a kind: the smith plate, shields and blades; the leatherworker leather, mail and quivers; the tailor cloth;
 *  the engineer bows; the enchanter wands and staves; the scribe what a caster holds. */
export function makerOf(cls: ClassId, kind: ItemKind): { prof: Profession; uses: [MatKind, MatKind] } {
  if (kind === 'one' || kind === 'two' || kind === 'shield') return { prof: 'blacksmithing', uses: ['ore', 'leather'] };
  if (kind === 'ranged') return cls === 'archer' ? { prof: 'engineering', uses: ['ore', 'leather'] } : { prof: 'enchanting', uses: ['dust', 'gem'] };
  if (kind === 'orb') return { prof: 'inscription', uses: ['herb', 'gem'] };
  if (kind === 'quiver') return { prof: 'leatherworking', uses: ['leather', 'cloth'] };
  const a = ARMOUR_OF[cls];
  return a === 'plate' ? { prof: 'blacksmithing', uses: ['ore', 'cloth'] } : a === 'cloth' ? { prof: 'tailoring', uses: ['cloth', 'dust'] } : { prof: 'leatherworking', uses: ['leather', a === 'mail' ? 'ore' : 'cloth'] };
}
export const forgeCost = (cls: ClassId, kind: ItemKind, level: number): Cost => costs(...makerOf(cls, kind).uses, tierAt(level), PROFESSIONS.cost.forge);
/** A blue of your level for a slot you choose (below 60, where the dungeons' sets begin); null if none comes of it. */
export function forge(cls: ClassId, kind: ItemKind, level: number, seed: number, id: number, shot?: ShotWith): Item | null {
  if (level >= MAX_LEVEL || !CLASS_GEAR[cls].kinds.includes(kind)) return null;
  let s = seed, it: Item, any: Item | null = null;
  for (let n = 0; n < 900; n++) {
    [it, s] = rollItem(s, Math.max(1, level - 2), id, 'blue', level, cls, undefined, false, undefined, shot);
    if (it.kind !== kind) continue;
    any ??= it;
    if (Object.keys(it.stats).every(k => k === PRIMARY[cls] || k === 'sta') && it.stats[PRIMARY[cls]]) return it; // (made for you: nothing on it you've no use for)
  }
  return any;
}

/** The famous epics, WoW's own, at 60: each era's for each kind of armour, as good as a lone epic of its first raid. */
export interface Epic { id: string; name: string; tier: 4 | 5 | 6; kind: ItemKind; cls: ClassId[]; weapon?: WeaponType }
const E = (tier: 4 | 5 | 6, name: string, kind: ItemKind, cls: ClassId[], weapon?: WeaponType): Epic => ({ id: name.toLowerCase().replace(/[^a-z]+/g, '-'), name, tier, kind, cls, ...(weapon ? { weapon } : {}) });
const PLATE: ClassId[] = ['knight', 'paladin', 'dreadknight'], LEATHER: ClassId[] = ['rogue', 'druid', 'archer'];
export const EPICS: Epic[] = [
  E(4, 'Lionheart Helm', 'head', PLATE), E(4, 'Stronghold Gauntlets', 'hands', PLATE), E(4, 'Nightfall', 'two', PLATE, 'axe'), E(4, 'Persuader', 'one', ['rogue', 'druid', 'knight', 'paladin', 'dreadknight'], 'mace'),
  E(5, 'Breastplate of Kings', 'chest', PLATE), E(5, 'Lionheart Champion', 'two', PLATE, 'sword'), E(5, 'Dragonstrike', 'one', ['rogue', 'druid', 'knight', 'paladin', 'dreadknight'], 'mace'),
  E(6, 'Brilliant Titansteel Helm', 'head', PLATE), E(6, 'Titansteel Destroyer', 'two', ['knight', 'paladin', 'druid', 'dreadknight'], 'mace'), E(6, 'Titansteel Shield Wall', 'shield', ['knight', 'paladin']), E(6, 'Titansteel Bonecrusher', 'one', PLATE, 'mace'), E(6, 'Titansteel Shanker', 'one', ['rogue'], 'dagger'), E(6, 'Titansteel Guardian', 'one', ['druid'], 'mace'),
  E(4, 'Blood Tiger Breastplate', 'chest', LEATHER), E(5, 'Primalstrike Vest', 'chest', LEATHER), E(6, 'Windripper Leggings', 'legs', LEATHER),
  E(4, 'Black Dragonscale Breastplate', 'chest', ['shaman']), E(5, 'Netherstrike Breastplate', 'chest', ['shaman']), E(6, 'Stormhide Crown', 'head', ['shaman']),
  E(4, 'Robe of the Archmage', 'chest', ['mage']), E(4, 'Truefaith Vestments', 'chest', ['priest']), E(4, 'Robe of the Void', 'chest', ['warlock']),
  E(5, 'Spellfire Robe', 'chest', ['mage']), E(5, 'Primal Mooncloth Robe', 'chest', ['priest']), E(5, 'Frozen Shadoweave Robe', 'chest', ['warlock']),
  E(6, 'Spellweave Robe', 'chest', ['mage']), E(6, 'Moonshroud Robe', 'chest', ['priest']), E(6, 'Ebonweave Robe', 'chest', ['warlock']),
];
export const epicsFor = (cls: ClassId) => EPICS.filter(e => e.cls.includes(cls));
export function epicCost(cls: ClassId, e: Epic): Cost {
  const [a, b] = makerOf(cls, e.kind).uses;
  return { mats: { [mat(a, e.tier)]: PROFESSIONS.epic.main, [mat(b, e.tier)]: PROFESSIONS.epic.other, [`rare${e.tier}`]: PROFESSIONS.epic.rare }, coin: Math.round(coinAt(e.tier) * PROFESSIONS.epic.coin / 100) * 100 };
}
export function makeEpic(cls: ClassId, e: Epic, id: number): Item {
  const level = EPIC.level, share = LOOT.weight[e.kind] ?? 1, points = Math.round(LOOT.budget(level) * share * PROFESSIONS.epic.budget[e.tier - 4]), main = Math.round(points * 0.6);
  const armour = ARMOUR_OF[cls], worn = !e.weapon && e.kind !== 'shield';
  return { id, kind: e.kind, name: e.name, level, rarity: 'epic', suffixes: [], stats: { [PRIMARY[cls]]: main, sta: points - main }, ...(e.weapon ? { weapon: e.weapon, damage: ratingFor(level) } : { armour: armourFor(e.kind, level, worn ? armour : undefined) }), ...(worn && armour !== 'plate' ? { material: armour } : {}) };
}

/** What disenchanting a piece gives (greys nothing), and what a Philosopher's Stone asks for one of another. */
export const disenchant = (it: Item): Mats | null => it.kind === 'junk' || it.rarity === 'poor' ? null : { [mat('dust', tierAt(it.level))]: PROFESSIONS.disenchant[it.rarity ?? 'green'] };
export function transmute(store: Mats, from: MatId, to: MatId): boolean {
  if (from === to || tierOf(from) !== tierOf(to) || kindOf(from) === 'rare' || kindOf(to) === 'rare' || (store[from] ?? 0) < PROFESSIONS.transmute) return false;
  pay(store, { mats: { [from]: PROFESSIONS.transmute }, coin: 0 }); store[to] = (store[to] ?? 0) + 1;
  return true;
}

/** A profession's rank: a gatherer's by how much has come in, a maker's by the best it has made. -1: not begun. */
export function titleOf(prof: Profession, w: Works, gathered: Gathered): number {
  if (prof === 'mining' || prof === 'herbalism' || prof === 'skinning' || prof === 'fishing') return gathered[prof] ? gatherRank(gathered[prof]!) : -1;
  const best = Math.max(0, ...LINES.filter(l => l.prof === prof).map(l => w.made[l.id] ?? 0), prof === 'inscription' && w.glyphs?.length ? 1 : 0);
  return best - 1;
}
/** Which gear slot a place sits on, for the Character screen's look of it. */
export const SLOT_OF: Partial<Record<Place, GearSlot>> = { head: 'head', shoulders: 'shoulders', chest: 'chest', wrists: 'wrists', hands: 'hands', waist: 'waist', legs: 'legs', feet: 'feet' };
