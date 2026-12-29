// What the ordinary (green) and rare (blue) gear is, by the class of its level (1–10, 11–20 … 51–60): each one of World of Warcraft's
// own, under its exact name (Steve 2026-12-25: "Use the exact names for everything you can") and after its picture ("especially greens
// and blues, to ensure they look like wow models"; gear_weapons/greens-brief.md on the models branch). Greens wear WoW's plain suits and
// weapons, blues (and epics of no set) the famous ones. loot.ts names an item from here and gearLook.ts and itemIcons.ts draw it. Pure.
import type { ArmourType, ItemKind, WeaponType } from './loot';

type Piece = Exclude<ItemKind, 'one' | 'two' | 'ranged' | 'quiver' | 'orb' | 'junk' | 'shield'>;
export const PIECES: readonly Piece[] = ['head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet'];
/** A suit: its name (one that begins with "of" follows the piece), WoW's words for its eight pieces in PIECES' order, its model
 *  (scripts/blender/plate.py, leather.py, cloth.py: none for a class's own Tier 0 look). */
export interface Suit { name: string; pieces: string[]; set?: number }
const suit = (name: string, set: number | undefined, pieces: string): Suit => ({ name, set, pieces: pieces.split(', ') });

/** The greens' suits, by class of level. (Mail's are drawn on the cloth body, so numbered with cloth's.) */
export const GREEN_SUITS: Record<ArmourType, Suit[]> = {
  plate: [
    suit('Recruit\'s', 0, 'Helm, Pauldrons, Tunic, Bracers, Gauntlets, Belt, Pants, Boots'),
    suit('Outrunner\'s', 9, 'Helm, Pauldrons, Chestguard, Cuffs, Gloves, Cord, Legguards, Slippers'),
    suit('Heavy Mithril', 10, 'Helm, Shoulder, Breastplate, Bracers, Gauntlet, Belt, Pants, Boots'),
    suit('Ornate Mithril', 11, 'Helm, Shoulder, Breastplate, Bracers, Gloves, Girdle, Pants, Boots'),
    suit('Imperial Plate', 3, 'Helm, Shoulders, Chest, Bracers, Gauntlets, Belt, Leggings, Boots'),
    suit('Warleader\'s', 12, 'Crown, Shoulders, Breastplate, Bracers, Gauntlets, Belt, Leggings, Greaves'),
  ],
  leather: [
    suit('Scout\'s', 0, 'Hood, Shoulderpads, Jerkin, Bracers, Gloves, Belt, Pants, Boots'),
    suit('Forest Leather', 11, 'Cap, Mantle, Chestpiece, Bracers, Gloves, Belt, Pants, Boots'),
    suit('Insignia', 12, 'Cap, Mantle, Chestguard, Bracers, Gloves, Belt, Leggings, Boots'),
    suit('Glyphed', 13, 'Helm, Epaulets, Breastplate, Bracers, Mitts, Belt, Leggings, Boots'),
    suit('Heraldic', 14, 'Headpiece, Spaulders, Breastplate, Bracers, Gloves, Belt, Leggings, Boots'),
    suit('Wicked Leather', 15, 'Headband, Pauldrons, Armor, Bracers, Gauntlets, Belt, Pants, Boots'),
  ],
  cloth: [
    suit('Linen', 0, 'Cowl, Mantle, Robe, Cuffs, Gloves, Belt, Leggings, Boots'),
    suit('Shimmering', 18, 'Circlet, Amice, Robe, Bracers, Gloves, Sash, Trousers, Boots'),
    suit('Black Mageweave', 2, 'Headband, Shoulders, Robe, Cuffs, Gloves, Sash, Leggings, Boots'),
    suit('Windchaser', 20, 'Coronet, Amice, Robes, Cuffs, Handguards, Cinch, Woolies, Footpads'),
    suit('Imperial Red', 21, 'Circlet, Mantle, Robe, Bracers, Gloves, Sash, Pants, Boots'),
    suit('Arcane', 22, 'Cover, Pads, Robe, Bands, Gloves, Sash, Leggings, Boots'),
  ],
  mail: [
    suit('Light Mail', 13, 'Coif, Spaulders, Armor, Bracers, Gloves, Belt, Leggings, Boots'),
    suit('Chainmail', 14, 'Coif, Spaulders, Armor, Bracers, Gloves, Belt, Pants, Boots'),
    suit('Scalemail', 15, 'Coif, Shoulders, Vest, Bracers, Gloves, Belt, Pants, Boots'),
    suit('Turtle Scale', 23, 'Helm, Shoulders, Breastplate, Bracers, Gloves, Belt, Leggings, Boots'),
    suit('Ebonhold', 25, 'Helmet, Shoulderpads, Armor, Wristguards, Gauntlets, Girdle, Leggings, Boots'),
    suit('Bloodlust', 26, 'Helm, Epaulets, Breastplate, Bracelets, Gauntlets, Belt, Britches, Boots'),
  ],
};
/** The Death Knight's own at levels 51 to 60: the suit he wakes in. */
export const ACHERUS = suit('Acherus Knight\'s', undefined, 'Hood, Pauldrons, Tunic, Wristguard, Gauntlets, Girdle, Legplates, Greaves');

const GREEN_IRON = 'Helm, Shoulders, Hauberk, Bracers, Gauntlets, Belt, Leggings, Boots', SCARLET = 'Helm, Pauldrons, Chestpiece, Wristguards, Gauntlets, Belt, Leggings, Boots';
const six = (a: Suit, b: Suit, c: Suit, d: Suit) => [a, a, b, c, d, d]; // (1–20, 21–30, 31–40, 41–60)
/** The blues' (and the epics' of no set). */
export const BLUE_SUITS: Record<ArmourType, Suit[]> = {
  plate: six(suit('Green Iron', 1, GREEN_IRON), suit('Scarlet', 2, SCARLET), suit('Savage Gladiator', 13, 'Helm, Shoulders, Chain, Bracers, Grips, Belt, Leggings, Greaves'),
    suit('Deathbone', 4, 'Helm, Pauldrons, Chestplate, Bracers, Gauntlets, Girdle, Legguards, Sabatons')),
  leather: six(suit('Blackened Defias', 1, 'Mask, Shoulderpads, Armor, Bracers, Gloves, Belt, Leggings, Boots'), suit('of the Fang', 2, 'Mask, Mantle, Armor, Bracers, Gloves, Belt, Leggings, Footpads'),
    suit('Devilsaur', 3, 'Helm, Shoulders, Armor, Bracers, Gauntlets, Belt, Leggings, Boots'), suit('Cadaverous', 4, 'Hood, Mantle, Armor, Bracers, Gloves, Belt, Leggings, Walkers')),
  cloth: six(suit('Azure Silk', 1, 'Hood, Mantle, Vest, Cuffs, Gloves, Belt, Pants, Boots'), suit('of Doan', 19, 'Hood, Mantle, Robe, Bracers, Gloves, Sash, Leggings, Boots'),
    suit('Shadoweave', 3, 'Mask, Shoulders, Robe, Cuffs, Gloves, Belt, Pants, Boots'), suit('Necropile', 4, 'Cowl, Mantle, Robe, Cuffs, Gloves, Sash, Leggings, Boots')),
  mail: six(suit('Green Iron', 27, GREEN_IRON), suit('Scarlet', 28, SCARLET), suit('Blue Dragonscale', 24, 'Helm, Shoulders, Breastplate, Bracers, Gauntlets, Belt, Leggings, Boots'),
    suit('Green Dragonscale', 17, 'Helm, Shoulders, Breastplate, Bracers, Gauntlets, Belt, Leggings, Boots')),
};

type Arm = readonly [look: string, name: string]; // (the model, public/models/props/gw_<look>.glb)
type Rack = Partial<Record<WeaponType, readonly Arm[]>>;
const SPEARS: Arm[] = [['worn_spear', 'Short Spear'], ['mire_spear', 'Muckdweller Spear'], ['minuteman_pike', 'Minuteman Pike'], ['nether_trident', 'Nether Trident'], ['irontree_spear', 'Irontree Spear'], ['huntmasters_halberd', 'Huntmaster\'s Halberd']];
const STAVES: Arm[] = [['gnarled_staff', 'Gnarled Staff'], ['medicine_staff', 'Medicine Staff'], ['magician_staff', 'Magician Staff'], ['monks_staff', 'Monk\'s Staff'], ['solstice_staff', 'Solstice Staff'], ['magus_staff', 'Magus Long Staff']]; // (the casters', and the Druid's in both hands)
/** The greens' weapons, by class of level: in one hand, in two, and those shot. */
export const GREEN_ARMS: Record<'one' | 'two' | 'ranged', Rack> = {
  one: {
    sword: [['worn_sword', 'Militia Shortsword'], ['north_shortsword', 'Northern Shortsword'], ['raider_scimitar', 'Scimitar'], ['jade_serpentblade', 'Jade Serpentblade'], ['mithril_sabre', 'Wicked Mithril Blade'], ['dimensional_blade', 'Dimensional Blade']],
    axe: [['worn_axe', 'Dwarven Hatchet'], ['scalping_tomahawk', 'Scalping Tomahawk'], ['smiths_axe', 'Thun\'grim\'s Axe'], ['glittering_axe', 'Blue Glittering Axe'], ['heavy_mithril_axe', 'Heavy Mithril Axe'], ['ebondrake_axe', 'Axe of the Ebon Drake']],
    mace: [['worn_mace', 'Militia Hammer'], ['ringed_blackjack', 'Wicked Blackjack'], ['stout_hammer', 'Stout Battlehammer'], ['blackrock_mace', 'Blackrock Mace'], ['sequoia_hammer', 'Sequoia Hammer'], ['volcanic_hammer', 'Volcanic Hammer']],
    spear: SPEARS,
    dagger: [['worn_dagger', 'Militia Dagger'], ['webfang', 'Venom Web Fang'], ['hook_dagger', 'Hook Dagger'], ['battle_knife', 'Battle Knife'], ['cross_dagger', 'Cross Dagger'], ['deadly_kris', 'Deadly Kris']],
    fist: [['brass_knuckles', 'Brass Knuckles'], ['heavy_knuckles', 'Heavy Iron Knuckles'], ['slicing_claw', 'Slicing Claw'], ['deadly_fist_blades', 'Deadly Fist Blades'], ['bone_shredder', 'White Bone Shredder'], ['jagged_bone_fist', 'Jagged Bone Fist']],
  },
  two: {
    sword: [['worn_greatsword', 'Tarnished Bastard Sword'], ['merc_sword', 'Merc Sword'], ['espadon', 'Espadon'], ['long_falx', 'Dacian Falx'], ['moonsteel_broadsword', 'Moonsteel Broadsword'], ['dark_zweihander', 'Zweihander']],
    axe: [['worn_battleaxe', 'Large Axe'], ['copper_battleaxe', 'Copper Battle Axe'], ['bearded_axe', 'Bearded Axe'], ['twin_battleaxe', 'Battle Axe'], ['midnight_axe', 'Midnight Axe'], ['silveredged_axe', 'Silver-Edged Axe']],
    mace: [['worn_club', 'Large Club'], ['gnoll_warclub', 'Heavy Gnoll War Club'], ['solid_maul', 'Solid Iron Maul'], ['barons_baton', 'Baron\'s Baton'], ['rock_pulverizer', 'Rock Pulverizer'], ['demon_smasher', 'Demon Smasher']],
    spear: SPEARS,
    staff: STAVES,
  },
  ranged: {
    bow: [['ash_shortbow', 'Hornwood Recurve Bow'], ['foresters_bow', 'Farstrider\'s Forest Bow'], ['recruits_bow', 'Thalassian Recruit\'s Bow'], ['broad_recurve', 'Huntsman\'s Recurve Bow'], ['nightwatch_bow', 'Sentinel\'s Night Bow'], ['silver_ranger_bow', 'Silver Ranger\'s Shortbow']],
    crossbow: [['xbow_hunting', 'Light Crossbow'], ['xbow_hunting', 'Light Crossbow'], ['xbow_hunting', 'Light Crossbow'], ['xbow_vigil', 'Silver Crossbow'], ['xbow_loyalist', 'Gilneas Loyalist Boltshot'], ['xbow_rebel', 'Pyrewood Rebel Boltshot']],
    gun: [['compact_shotgun', 'Compact Shotgun'], ['muzzle_loader', 'Hunter\'s Muzzle Loader'], ['mage_eye', '"Mage-Eye" Blunderbuss'], ['explosive_shotgun', 'Explosive Shotgun'], ['thorium_rifle', 'Thorium Rifle'], ['dalsons_shotgun', 'Farmer Dalson\'s Shotgun']],
    staff: STAVES,
    wand: [['starshard_wand', 'Lesser Magic Wand'], ['briar_wand', 'Shadow Wand'], ['opaque_wand', 'Opaque Wand'], ['dire_wand', 'Dire Wand'], ['greatermystic_wand', 'Greater Mystic Wand'], ['lunar_wand', 'Lunar Wand']],
  },
};
const rise = (a: Arm, b: Arm, c: Arm, d: Arm, e: Arm) => [a, a, b, c, d, e]; // (the first from level 1 to 20)
const PIKES = rise(['tribal_spear', 'Headhunter\'s Spear'], ['gargoyles_bite', 'Gargoyle\'s Bite'], ['frostbarb_spear', 'Ice Barbed Spear'], ['diabolic_skiver', 'Diabolic Skiver'], ['needler', 'The Needler']);
const FINE_STAVES = rise(['staff_westfall', 'Staff of Westfall'], ['crescent_staff', 'Crescent Staff'], ['duskwood_staff', 'Black Duskwood Staff'], ['soulkeeper', 'Soulkeeper'], ['hale_magefire', 'Staff of Hale Magefire']);
/** And the blues': none a boss's own (bossLoot.ts), but the bows and crossbows, of which WoW's blues are nearly all his. */
export const BLUE_ARMS: Record<'one' | 'two' | 'ranged', Rack> = {
  one: {
    sword: rise(['blackwater_cutlass', 'Blackwater Cutlass'], ['phantom_blade', 'Phantom Blade'], ['dark_iron_reaver', 'Dark Iron Reaver'], ['frostguard', 'Frostguard'], ['moonsong', 'Quel\'Serrar']),
    axe: rise(['grizzles_skinner', 'Grizzle\'s Skinner'], ['wraith_scythe', 'Wraith Scythe'], ['tooth_eranikus', 'Tooth of Eranikus'], ['sunderer', 'Annihilator'], ['dawns_edge', 'Dawn\'s Edge']),
    mace: rise(['barons_scepter', 'Baron\'s Scepter'], ['cold_forged', 'Cold Forged Hammer'], ['cruel_hand', 'The Cruel Hand of Timmy'], ['bludstone', 'Bludstone Hammer'], ['serenity', 'Serenity']),
    spear: PIKES,
    dagger: rise(['toxic_revenger', 'Toxic Revenger'], ['scarlet_kris', 'Scarlet Kris'], ['shadowmancer_claw', 'Claw of the Shadowmancer'], ['frightalon', 'Frightalon'], ['heartseeker', 'Heartseeker']),
    fist: rise(['bone_knuckles', 'Bone Knuckles'], ['cell_keepers_claws', 'Cell Keeper\'s Claws'], ['muggs_crosser', 'Mugg\'s Crosser'], ['vilerend_slicer', 'Vilerend Slicer'], ['blood_talon', 'Blood Talon']),
  },
  two: {
    sword: rise(['archaic_defender', 'Archaic Defender'], ['silverwrought_champion', 'Truesilver Champion'], ['sandlash', 'Sul\'thraze the Lasher'], ['witchfury', 'Witchfury'], ['blade_hanna', 'Blade of Hanna']),
    axe: rise(['rockslicer', 'Rockslicer'], ['taskmaster_axe', 'Taskmaster Axe'], ['bonesplitter_greataxe', 'Whirlwind Axe'], ['headsmans_cleaver', 'Executioner\'s Cleaver'], ['runeglass_reaper', 'Arcanite Reaper']),
    mace: rise(['foe_reaper', 'Foe Reaper'], ['enchanted_battlehammer', 'Enchanted Battlehammer'], ['malowns_slam', 'Malown\'s Slam'], ['earthshaker_maul', 'Hammer of the Titans'], ['pulverizer', 'Dark Iron Pulverizer']),
    spear: PIKES,
    staff: FINE_STAVES,
  },
  ranged: {
    bow: rise(['searing_bow', 'Bow of Searing Arrows'], ['venomspit_bow', 'Venomstrike'], ['baelog_bow', 'Baelog\'s Shortbow'], ['houndmaster_bow', 'Houndmaster\'s Bow'], ['bonewing_bow', 'Ancient Bone Bow']),
    crossbow: rise(['xbow_talon', 'Blackcrow'], ['xbow_talon', 'Blackcrow'], ['xbow_talon', 'Blackcrow'], ['stoneshatter', 'Stoneshatter'], ['xbow_carver', 'Bloodseeker']),
    gun: rise(['peashooter', 'Lil Timmy\'s Peashooter'], ['supergun', 'Hi-Tech Supergun'], ['bushmaster', 'Shadowforge Bushmaster'], ['guttbuster', 'Guttbuster'], ['arcanite_rifle', 'Flawless Arcanite Rifle']),
    staff: FINE_STAVES,
    wand: rise(['gravestone_rod', 'Gravestone Scepter'], ['gravestone_rod', 'Gravestone Scepter'], ['frostsnap_wand', 'Cold Snap'], ['banshee_finger', 'Banshee Finger'], ['wand_allistarj', 'Wand of Allistarj']),
  },
};
const same = (...xs: Arm[]) => xs; // (two of a level: which, by the item's number)
export const GREEN_SHIELDS: Arm[][] = [same(['worn_shield', 'Worn Wooden Shield']), same(['planked_shield', 'Ancient Defender']), same(['eagle_shield', 'Furen\'s Favor'], ['collection_shield', 'Collection Plate']),
  same(['salbac_shield', 'Salbac Shield'], ['jade_deflector', 'Jade Deflector']), same(['ebonhold_buckler', 'Ebonhold Buckler']), same(['overlords_shield', 'Overlord\'s Shield'], ['bloodlust_buckler', 'Bloodlust Buckler'])];
export const BLUE_SHIELDS: Arm[][] = [same(['arctic_buckler', 'Arctic Buckler']), same(['arctic_buckler', 'Arctic Buckler']), same(['goldplated_buckler', 'Gold-Plated Buckler']), same(['highguard_heater', 'City Guard Heater Shield']),
  same(['skullfire_shield', 'Skullflame Shield']), same(['argent_defender', 'Argent Defender'], ['crest_retribution', 'Crest of Retribution'])];
/** The quivers and the casters' orbs. */
const GREEN_QUIVERS: Arm[] = [['quiver_light', 'Light Quiver'], ['quiver_light', 'Medium Quiver'], ['quiver_heavy', 'Heavy Quiver'], ['quiver_heavy', 'Quickdraw Quiver'], ['quiver_heavy', 'Quickdraw Quiver'], ['quiver_heavy', 'Quickdraw Quiver']];
const BLUE_QUIVERS: Arm[] = [...Array<Arm>(4).fill(['quiver_night', 'Quiver of the Night Watch']), ...Array<Arm>(2).fill(['quiver_sinew', 'Ancient Sinew Wrapped Lamina'])];
const GREEN_ORBS: Arm[] = [['orb_moss', 'Vital Orb'], ['orb_moss', 'Vital Orb'], ['orb_blue', 'Conjurer\'s Sphere'], ['orb_violet', 'Sorcerer Sphere'], ['orb_ember', 'Mystical Orb'], ['orb_sun', 'Celestial Orb']];
const BLUE_ORBS: Arm[] = [...rise(['orb_violet', 'Orb of Soran\'ruk'], ['orb_violet', 'Orb of Soran\'ruk'], ['orb_violet', 'Orb of the Forgotten Seer'], ['orb_ember', 'Orb of Noh\'Orahil'], ['orb_sun', 'Fordring\'s Seal'])];
/** The Death Knight's sword at levels 51 to 60. */
export const SOULBLADE = 'Runed Soulblade';

/** The suit an armour piece of level class `b` belongs to. */
export const suitOf = (material: ArmourType, b: number, fine: boolean, dread = false): Suit => dread && !fine && b === 5 ? ACHERUS : (fine ? BLUE_SUITS : GREEN_SUITS)[material][b];
/** What a weapon, shield, quiver or orb is, by its kind, level class and number: its model and its name. */
export function armFor(kind: ItemKind, b: number, weapon: WeaponType | undefined, fine: boolean, id: number): Arm {
  if (kind === 'quiver') return (fine ? BLUE_QUIVERS : GREEN_QUIVERS)[b];
  if (kind === 'orb') return (fine ? BLUE_ORBS : GREEN_ORBS)[b];
  if (kind === 'shield') { const s = (fine ? BLUE_SHIELDS : GREEN_SHIELDS)[b]; return s[Math.abs(id) % s.length]; }
  const rack = (fine ? BLUE_ARMS : GREEN_ARMS)[kind as 'one' | 'two' | 'ranged'];
  return (rack[weapon!] ?? rack[kind === 'ranged' ? 'bow' : 'sword'])![b];
}
/** An item's name, less a green's "of the Bear". */
export function plainName(kind: ItemKind, b: number, weapon: WeaponType | undefined, material: ArmourType, fine: boolean, id: number, dread = false): string {
  const at = PIECES.indexOf(kind as Piece);
  if (at < 0) return dread && !fine && b === 5 && weapon === 'sword' ? SOULBLADE : armFor(kind, b, weapon, fine, id)[1];
  const s = suitOf(material, b, fine, dread);
  return s.name.startsWith('of ') ? `${s.pieces[at]} ${s.name}` : `${s.name} ${s.pieces[at]}`;
}
