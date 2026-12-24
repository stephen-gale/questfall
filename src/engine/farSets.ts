// The class sets of Outland (Tiers 4 to 6) and Northrend (7 to 10): WoW's own names, a letter or a word changed only where
// it can't be (Tier 9's are named after WoW's characters: Steve 2026-12-23), and what wearing enough of one does. A set is
// its name, how its pieces are called (`*` the piece) and the eight pieces' names, boots, bracers and belts by ours where WoW's set has none (all but Tier 6's).
// A bonus is a skill and its parts, by letter (PARTS), its line and strength made from them, so none is written twice.
import type { ClassId } from './loot';
import type { SetBonus } from './sets';
import { ABILITIES, type AbilityId } from './tuning';

export type FarSet = readonly [name: string, as: string, head: string, shoulders: string, chest: string, wrists: string, hands: string, waist: string, legs: string, feet: string];
export const FAR_SETS: readonly Record<ClassId, FarSet>[] = [
  { // Tier 4
    knight: ['Warbringer Battlegear', 'Warbringer *', 'Battle-Helm', 'Shoulderplates', 'Breastplate', 'Bracers', 'Gauntlets', 'Belt', 'Greaves', 'Sabatons'],
    paladin: ['Justicar Battlegear', 'Justicar *', 'Crown', 'Shoulderplates', 'Breastplate', 'Vambraces', 'Gauntlets', 'Girdle', 'Greaves', 'Boots'],
    rogue: ['Netherblade', 'Netherblade *', 'Facemask', 'Shoulderpads', 'Chestpiece', 'Bracers', 'Gloves', 'Belt', 'Breeches', 'Boots'],
    archer: ['Demon Stalker Armour', 'Demon Stalker *', 'Greathelm', 'Shoulderguards', 'Harness', 'Wristguards', 'Gauntlets', 'Belt', 'Greaves', 'Boots'],
    druid: ['Malorne Harness', '* of Malorne', 'Stag-Helm', 'Mantle', 'Breastplate', 'Wristguards', 'Gauntlets', 'Waistguard', 'Greaves', 'Treads'],
    mage: ['Aldor Regalia', '* of the Aldor', 'Collar', 'Pauldrons', 'Vestments', 'Bindings', 'Gloves', 'Sash', 'Legwraps', 'Boots'],
    priest: ['Incarnate Regalia', '* of the Incarnate', 'Soul-Collar', 'Soul-Mantle', 'Shroud', 'Cuffs', 'Gloves', 'Cord', 'Leggings', 'Treads'],
    warlock: ['Voidheart Raiment', 'Voidheart *', 'Crown', 'Mantle', 'Robe', 'Bracers', 'Gloves', 'Cord', 'Leggings', 'Boots'],
    shaman: ['Cyclone Regalia', 'Cyclone *', 'Faceguard', 'Shoulderguards', 'Chestguard', 'Bracers', 'Handguards', 'Girdle', 'Legguards', 'Treads'],
    dreadknight: ['Ogreskull Boneplate Battlegear', 'Ogreskull Boneplate *', 'Greathelm', 'Pauldrons', 'Breastplate', 'Bracers', 'Gauntlets', 'Girdle', 'Greaves', 'Sabatons'],
  },
  { // Tier 5
    knight: ['Destroyer Battlegear', 'Destroyer *', 'Battle-Helm', 'Shoulderblades', 'Breastplate', 'Bracers', 'Gauntlets', 'Belt', 'Greaves', 'Sabatons'],
    paladin: ['Crystalforge Battlegear', 'Crystalforge *', 'War-Helm', 'Shoulderbraces', 'Breastplate', 'Vambraces', 'Gauntlets', 'Girdle', 'Greaves', 'Boots'],
    rogue: ['Deathmantle', 'Deathmantle *', 'Helm', 'Shoulderpads', 'Chestguard', 'Bracers', 'Handguards', 'Belt', 'Legguards', 'Boots'],
    archer: ['Rift Stalker Armour', 'Rift Stalker *', 'Helm', 'Mantle', 'Hauberk', 'Wristguards', 'Gauntlets', 'Belt', 'Leggings', 'Boots'],
    druid: ['Nordrassil Harness', 'Nordrassil *', 'Headdress', 'Feral-Mantle', 'Chestplate', 'Wristguards', 'Handgrips', 'Waistguard', 'Feral-Kilt', 'Treads'],
    mage: ['Tirisfal Regalia', '* of Tirisfal', 'Cowl', 'Mantle', 'Robes', 'Bindings', 'Gloves', 'Sash', 'Leggings', 'Boots'],
    priest: ['Avatar Regalia', '* of the Avatar', 'Hood', 'Wings', 'Shroud', 'Cuffs', 'Handguards', 'Cord', 'Leggings', 'Treads'],
    warlock: ['Corruptor Raiment', '* of the Corruptor', 'Hood', 'Mantle', 'Robe', 'Bracers', 'Gloves', 'Cord', 'Leggings', 'Boots'],
    shaman: ['Cataclysm Regalia', 'Cataclysm *', 'Headpiece', 'Shoulderpads', 'Chestpiece', 'Bracers', 'Handgrips', 'Girdle', 'Leggings', 'Treads'],
    dreadknight: ['Battleplate of the All-Consuming Maw', '* of the All-Consuming Maw', 'Helmet', 'Pauldrons', 'Breastplate', 'Bracers', 'Gauntlets', 'Girdle', 'Greaves', 'Sabatons'],
  },
  { // Tier 6
    knight: ['Onslaught Battlegear', 'Onslaught *', 'Battle-Helm', 'Shoulderblades', 'Breastplate', 'Bracers', 'Gauntlets', 'Belt', 'Greaves', 'Treads'],
    paladin: ['Lightbringer Battlegear', 'Lightbringer *', 'War-Helm', 'Shoulderbraces', 'Breastplate', 'Bands', 'Gauntlets', 'Girdle', 'Greaves', 'Boots'],
    rogue: ["Slayer's Armour", "Slayer's *", 'Helm', 'Shoulderpads', 'Chestguard', 'Bracers', 'Handguards', 'Belt', 'Legguards', 'Boots'],
    archer: ["Gronnstalker's Armour", "Gronnstalker's *", 'Helmet', 'Spaulders', 'Chestguard', 'Bracers', 'Gloves', 'Belt', 'Leggings', 'Boots'],
    druid: ['Thunderheart Harness', 'Thunderheart *', 'Cover', 'Pauldrons', 'Chestguard', 'Wristguards', 'Gauntlets', 'Waistguard', 'Leggings', 'Treads'],
    mage: ['Tempest Regalia', '* of the Tempest', 'Cowl', 'Mantle', 'Robes', 'Bracers', 'Gloves', 'Belt', 'Leggings', 'Boots'],
    priest: ['Absolution Regalia', '* of Absolution', 'Hood', 'Shoulderpads', 'Shroud', 'Bracers', 'Handguards', 'Cord', 'Leggings', 'Treads'],
    warlock: ['Malefic Raiment', '* of the Malefic', 'Hood', 'Mantle', 'Robe', 'Bracers', 'Gloves', 'Belt', 'Leggings', 'Boots'],
    shaman: ['Skyshatter Regalia', 'Skyshatter *', 'Headguard', 'Mantle', 'Breastplate', 'Bands', 'Gauntlets', 'Cord', 'Legguards', 'Treads'],
    dreadknight: ['Demongaze Armour', 'Demongaze *', 'Helm', 'Pauldrons', 'Chestplate', 'Bracers', 'Gauntlets', 'Girdle', 'Legplates', 'Sabatons'],
  },
  { // Tier 7 (WoW's 25-man names: the sets are Tier 3's again)
    knight: ['Valorous Dreadnaught Battlegear', 'Valorous Dreadnaught *', 'Helmet', 'Shoulderplates', 'Battleplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Sabatons'],
    paladin: ['Valorous Redemption Battlegear', 'Valorous Redemption *', 'Helm', 'Shoulderplates', 'Chestpiece', 'Vambraces', 'Gauntlets', 'Girdle', 'Legplates', 'Boots'],
    rogue: ['Valorous Bonescythe Battlegear', 'Valorous Bonescythe *', 'Helmet', 'Pauldrons', 'Breastplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Boots'],
    archer: ['Valorous Cryptstalker Battlegear', 'Valorous Cryptstalker *', 'Headpiece', 'Spaulders', 'Tunic', 'Wristguards', 'Handguards', 'Belt', 'Legguards', 'Boots'],
    druid: ['Valorous Dreamwalker Battlegear', 'Valorous Dreamwalker *', 'Headguard', 'Shoulderpads', 'Raiments', 'Wristguards', 'Handgrips', 'Waistguard', 'Legguards', 'Treads'],
    mage: ['Valorous Frostfire Garb', 'Valorous Frostfire *', 'Circlet', 'Shoulderpads', 'Robe', 'Bindings', 'Gloves', 'Sash', 'Leggings', 'Boots'],
    priest: ['Valorous Garb of Faith', 'Valorous * of Faith', 'Circlet', 'Mantle', 'Raiments', 'Cuffs', 'Handwraps', 'Cord', 'Pants', 'Treads'],
    warlock: ['Valorous Plagueheart Garb', 'Valorous Plagueheart *', 'Circlet', 'Shoulderpads', 'Robe', 'Bracers', 'Gloves', 'Cord', 'Leggings', 'Boots'],
    shaman: ['Valorous Earthshatter Garb', 'Valorous Earthshatter *', 'Helm', 'Shoulderpads', 'Hauberk', 'Bracers', 'Gloves', 'Girdle', 'Kilt', 'Treads'],
    dreadknight: ['Scourgeborne Battlegear', 'Scourgeborne *', 'Helmet', 'Pauldrons', 'Battleplate', 'Bracers', 'Gauntlets', 'Girdle', 'Legplates', 'Sabatons'],
  },
  { // Tier 8
    knight: ['Siegebreaker Battlegear', 'Siegebreaker *', 'Helmet', 'Shoulderplates', 'Battleplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Sabatons'],
    paladin: ['Aegis Battlegear', 'Aegis *', 'Helm', 'Shoulderplates', 'Battleplate', 'Vambraces', 'Gauntlets', 'Girdle', 'Legplates', 'Boots'],
    rogue: ['Terrorblade Battlegear', 'Terrorblade *', 'Helmet', 'Pauldrons', 'Breastplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Boots'],
    archer: ['Scourgestalker Battlegear', 'Scourgestalker *', 'Headpiece', 'Spaulders', 'Tunic', 'Wristguards', 'Handguards', 'Belt', 'Legguards', 'Boots'],
    druid: ['Nightsong Battlegear', 'Nightsong *', 'Headguard', 'Shoulderpads', 'Raiments', 'Wristguards', 'Handgrips', 'Waistguard', 'Legguards', 'Treads'],
    mage: ['Kirin Tor Garb', 'Kirin Tor *', 'Hood', 'Shoulderpads', 'Tunic', 'Bindings', 'Gauntlets', 'Sash', 'Leggings', 'Boots'],
    priest: ['Sanctification Garb', '* of Sanctification', 'Circlet', 'Mantle', 'Raiments', 'Cuffs', 'Handwraps', 'Cord', 'Pants', 'Treads'],
    warlock: ['Deathbringer Garb', 'Deathbringer *', 'Hood', 'Shoulderpads', 'Robe', 'Bracers', 'Gloves', 'Cord', 'Leggings', 'Boots'],
    shaman: ['Worldbreaker Garb', 'Worldbreaker *', 'Helm', 'Shoulderpads', 'Hauberk', 'Bracers', 'Gloves', 'Girdle', 'Kilt', 'Treads'],
    dreadknight: ['Darkruned Battlegear', 'Darkruned *', 'Helmet', 'Pauldrons', 'Battleplate', 'Bracers', 'Gauntlets', 'Girdle', 'Legplates', 'Sabatons'],
  },
  { // Tier 9
    knight: ["Wryn's Battlegear", "Wryn's * of Triumph", 'Helmet', 'Shoulderplates', 'Battleplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Sabatons'],
    paladin: ["Turalyan's Battlegear", "Turalyan's * of Triumph", 'Helm', 'Shoulderplates', 'Battleplate', 'Vambraces', 'Gauntlets', 'Girdle', 'Legplates', 'Boots'],
    rogue: ["VanCleaf's Battlegear", "VanCleaf's * of Triumph", 'Helmet', 'Pauldrons', 'Breastplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Boots'],
    archer: ["Windrunner's Battlegear", "Windrunner's * of Triumph", 'Headpiece', 'Spaulders', 'Tunic', 'Wristguards', 'Handguards', 'Belt', 'Legguards', 'Boots'],
    druid: ["Malfurian's Battlegear", "Malfurian's * of Triumph", 'Headguard', 'Shoulderpads', 'Raiments', 'Wristguards', 'Handgrips', 'Waistguard', 'Legguards', 'Treads'],
    mage: ["Khadgor's Regalia", "Khadgor's * of Triumph", 'Hood', 'Shoulderpads', 'Robe', 'Bindings', 'Gauntlets', 'Sash', 'Leggings', 'Boots'],
    priest: ["Velan's Regalia", "Velan's * of Triumph", 'Circlet', 'Mantle', 'Raiments', 'Cuffs', 'Handwraps', 'Cord', 'Pants', 'Treads'],
    warlock: ["Kel'Thuzar's Regalia", "Kel'Thuzar's * of Triumph", 'Hood', 'Shoulderpads', 'Robe', 'Bracers', 'Gloves', 'Cord', 'Leggings', 'Boots'],
    shaman: ["Nobunda's Regalia", "Nobunda's * of Triumph", 'Helm', 'Shoulderpads', 'Hauberk', 'Bracers', 'Gloves', 'Girdle', 'Kilt', 'Treads'],
    dreadknight: ["Thassarion's Battlegear", "Thassarion's *", 'Helmet', 'Pauldrons', 'Battleplate', 'Bracers', 'Gauntlets', 'Girdle', 'Legplates', 'Sabatons'],
  },
  { // Tier 10
    knight: ["Ymirjar Lord's Battlegear", "Ymirjar Lord's *", 'Helmet', 'Shoulderplates', 'Battleplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Sabatons'],
    paladin: ['Lightsworn Battlegear', 'Lightsworn *', 'Helmet', 'Shoulderplates', 'Battleplate', 'Vambraces', 'Gauntlets', 'Girdle', 'Legplates', 'Boots'],
    rogue: ["Shadowblade's Battlegear", 'Shadowblade *', 'Helmet', 'Pauldrons', 'Breastplate', 'Bracers', 'Gauntlets', 'Belt', 'Legplates', 'Boots'],
    archer: ["Ahn'Kahar Blood Hunter's Battlegear", "Ahn'Kahar Blood Hunter's *", 'Headpiece', 'Spaulders', 'Tunic', 'Wristguards', 'Handguards', 'Belt', 'Legguards', 'Boots'],
    druid: ['Lasherweave Battlegear', 'Lasherweave *', 'Headguard', 'Shoulderpads', 'Raiment', 'Wristguards', 'Handgrips', 'Waistguard', 'Legguards', 'Treads'],
    mage: ["Bloodmage's Regalia", 'Bloodmage *', 'Hood', 'Shoulderpads', 'Robe', 'Bindings', 'Gloves', 'Sash', 'Leggings', 'Boots'],
    priest: ["Crimson Acolyte's Regalia", 'Crimson Acolyte *', 'Cowl', 'Mantle', 'Raiments', 'Cuffs', 'Handwraps', 'Cord', 'Pants', 'Treads'],
    warlock: ["Dark Coven's Regalia", 'Dark Coven *', 'Hood', 'Shoulderpads', 'Robe', 'Bracers', 'Gloves', 'Cord', 'Leggings', 'Boots'],
    shaman: ["Frost Witch's Regalia", "Frost Witch's *", 'Helm', 'Shoulderpads', 'Hauberk', 'Bracers', 'Gloves', 'Girdle', 'Kilt', 'Treads'],
    dreadknight: ["Scourgelord's Battlegear", "Scourgelord's *", 'Helmet', 'Pauldrons', 'Battleplate', 'Bracers', 'Gauntlets', 'Girdle', 'Legplates', 'Sabatons'],
  },
];

/** The parts of a bonus: Near bursts over all near, Twice strikes again a moment later, Pull drags them in, Ground lies burning,
 *  Heal, Spread the skill's own damage over time to all near. */
type Part = 'N' | 'T' | 'P' | 'G' | 'H' | 'S';
/** What each skill they change is like: where it bursts, its worth (a filler's about 0.9, the longest cooldown's 2.2: in units of
 *  a normal swing or shot), its colour, and what it leaves the ground. */
const MOVES: Partial<Record<AbilityId, readonly [at: 'you' | 'your target' | 'its middle' | 'where you land', worth: number, colour: number, ground?: string]>> = {
  heroic: ['your target', 0.9, 0xff7a20], cleave: ['you', 0.9, 0xd0e0ff], rend: ['your target', 1, 0xe03030, 'leaves a pool of burning blood'], thunderclap: ['you', 0.9, 0xffe0a0],
  mortalstrike: ['your target', 1.2, 0xff7a20], whirlwind: ['you', 1.1, 0xd0e0ff], heroicleap: ['where you land', 1.4, 0xff7a20], bladestorm: ['you', 2.1, 0xd0e0ff],
  arcane: ['your target', 0.9, 0xa060ff], sting: ['your target', 0.9, 0x70d040, 'leaves a pool of venom'], disengage: ['you', 1.2, 0xff7a20], aimedshot: ['your target', 1.2, 0xffe0a0], explosiveshot: ['its middle', 1.3, 0xff7a20], chimerashot: ['your target', 1.7, 0x70d040],
  fireblast: ['your target', 0.9, 0xff7a20], ignite: ['your target', 1, 0xff7a20], coneofcold: ['you', 1.1, 0x80d0ff, 'leaves the ground frozen'], blizzard: ['its middle', 1.1, 0x80d0ff], flamestrike: ['its middle', 1.2, 0xff7a20], meteor: ['its middle', 2.1, 0xff5a10, 'leaves the ground molten'],
  sinister: ['your target', 0.8, 0xe03030, 'leaves a pool of burning blood'], garrote: ['your target', 1, 0xe03030, 'leaves a pool of burning blood'], rupture: ['your target', 1, 0xe03030], envenom: ['your target', 1.2, 0x70d040, 'leaves a cloud of poison'], bladeflurry: ['you', 1.3, 0xd0e0ff], shadowstep: ['your target', 1.2, 0xa060ff], killingspree: ['your target', 2.1, 0xe03030],
  mindblast: ['your target', 0.9, 0xa060ff, 'fouls the ground'], swpain: ['your target', 0.9, 0xa060ff, 'fouls the ground'], swdeath: ['your target', 1.2, 0xa060ff, 'fouls the ground'], devouringplague: ['your target', 1.1, 0xa060ff, 'fouls the ground'], mindsear: ['its middle', 1.2, 0xa060ff], penance: ['your target', 1.7, 0xffe890], halo: ['you', 1.6, 0xffe890],
  shadowbolt: ['your target', 0.9, 0xa060ff], corruption: ['your target', 0.9, 0xa060ff], immolate: ['your target', 1, 0xff7a20], curseofagony: ['your target', 1, 0xa060ff, 'fouls the ground'], seedofcorruption: ['its middle', 1.2, 0x90ff50, 'fouls the ground'], chaosbolt: ['your target', 1.4, 0x90ff50], inferno: ['its middle', 2.1, 0x90ff50],
  judgement: ['your target', 0.9, 0xffe890], crusaderstrike: ['your target', 0.9, 0xffe890], sealcommand: ['your target', 1, 0xffc040], exorcism: ['your target', 1, 0xffe890], avengersshield: ['your target', 1.2, 0xffc040], consecration: ['you', 1.1, 0xffe890], divinestorm: ['you', 1.3, 0xffe890], avengingwrath: ['you', 2.1, 0xffc040],
  lightningbolt: ['your target', 0.9, 0x80b0ff, 'leaves the ground crackling'], flameshock: ['your target', 1, 0xff7a20], lavaburst: ['your target', 1.2, 0xff5a10, 'leaves the ground molten'], magmatotem: ['its middle', 1.1, 0xff7a20], thunderstorm: ['you', 1.3, 0x80b0ff, 'leaves the ground crackling'], earthquake: ['its middle', 1.9, 0xc89050],
  claw: ['your target', 0.8, 0xe03030, 'leaves the ground thick with thorns'], rake: ['your target', 1, 0xe03030], mangle: ['your target', 1.1, 0xe03030, 'leaves the ground thick with thorns'], swipe: ['you', 1, 0x70d050, 'leaves the ground thick with thorns'], thrash: ['you', 1.1, 0x70d050], wildcharge: ['where you land', 1.3, 0x70d050], berserk: ['you', 2.1, 0xffa040],
};
// The Dread Knight's.
Object.assign(MOVES, {
  rimestrike: ['your target', 0.9, 0x80d8ff, 'leaves the ground frozen'], blightstrike: ['your target', 1, 0x90d040, 'fouls the ground'], marrowcleave: ['you', 0.9, 0xd8d0b8], gravehunger: ['your target', 1.2, 0xc02840],
  hoarblast: ['its middle', 1.2, 0x80d8ff], plaguebolt: ['your target', 1.2, 0x90d040, 'fouls the ground'], runebreaker: ['your target', 1.1, 0x60c0ff], barrowlegion: ['you', 2.1, 0x90d040],
} satisfies typeof MOVES);
/** Each set's three bonuses, for 2, 4 and 6 pieces; by tier from 4. New changes at first, then two at once. */
const ROWS: Record<ClassId, readonly string[]> = {
  knight: ['heroic N, mortalstrike H, thunderclap P', 'heroic T, cleave H, heroicleap P', 'cleave N, mortalstrike T, whirlwind H', 'heroic G, rend G, bladestorm H', 'thunderclap H, mortalstrike P, heroicleap T', 'rend H, whirlwind PT, heroicleap NG', 'cleave PH, mortalstrike TG, bladestorm PT'],
  archer: ['arcane T, sting S, chimerashot P', 'arcane P, disengage N, explosiveshot H', 'sting T, aimedshot H, chimerashot H', 'disengage H, arcane H, explosiveshot PG', 'sting P, aimedshot NG, chimerashot PT', 'arcane TG, sting H, aimedshot PT', 'sting SG, explosiveshot PT, chimerashot TH'],
  mage: ['fireblast H, coneofcold N, flamestrike H', 'fireblast P, ignite H, blizzard N', 'ignite T, coneofcold P, meteor H', 'ignite G, coneofcold H, blizzard H', 'ignite PG, blizzard PH, flamestrike PT', 'fireblast TG, coneofcold PT, meteor PG', 'ignite SG, blizzard PT, meteor TG'],
  rogue: ['sinister T, rupture N, envenom T', 'garrote H, shadowstep P, bladeflurry H', 'sinister G, envenom P, killingspree P', 'rupture H, garrote G, bladeflurry T', 'sinister P, envenom H, killingspree T', 'rupture S, shadowstep H, bladeflurry PT', 'garrote SH, envenom TG, killingspree PT'],
  priest: ['mindblast H, swdeath P, halo N', 'swpain G, mindblast P, penance H', 'swdeath G, devouringplague S, penance P', 'swpain H, devouringplague H, mindsear T', 'mindblast TG, swdeath H, halo PT', 'swpain SH, devouringplague NG, penance PT', 'mindblast PH, swdeath TG, halo TG'],
  warlock: ['shadowbolt T, corruption N, inferno H', 'immolate S, curseofagony N, chaosbolt H', 'shadowbolt H, immolate T, seedofcorruption G', 'corruption H, curseofagony G, chaosbolt T', 'shadowbolt P, immolate H, inferno N', 'corruption SH, chaosbolt P, seedofcorruption PT', 'curseofagony SG, chaosbolt TG, inferno PT'],
  paladin: ['judgement T, exorcism N, divinestorm N', 'crusaderstrike H, avengersshield P, consecration H', 'judgement G, exorcism H, avengingwrath P', 'crusaderstrike T, sealcommand H, divinestorm G', 'judgement P, avengersshield T, consecration T', 'crusaderstrike P, exorcism P, avengingwrath H', 'judgement TG, avengersshield PG, divinestorm PT'],
  shaman: ['lightningbolt H, flameshock H, thunderstorm N', 'flameshock T, lavaburst H, earthquake H', 'lightningbolt G, magmatotem T, thunderstorm H', 'flameshock P, lavaburst T, thunderstorm G', 'lightningbolt P, magmatotem PH, earthquake PT', 'flameshock SH, magmatotem H, lavaburst PG', 'lightningbolt TG, thunderstorm PT, earthquake PH'],
  druid: ['claw T, mangle P, thrash H', 'rake N, swipe G, wildcharge P', 'claw G, mangle G, berserk H', 'rake H, thrash T, wildcharge T', 'claw P, swipe N, berserk T', 'rake SH, mangle T, thrash PT', 'claw TG, swipe PT, berserk PT'],
  dreadknight: ['rimestrike T, gravehunger N, hoarblast H', 'blightstrike N, marrowcleave G, runebreaker P', 'rimestrike G, runebreaker N, barrowlegion H', 'blightstrike H, plaguebolt T, hoarblast P', 'rimestrike P, gravehunger PT, barrowlegion T', 'blightstrike SH, runebreaker T, hoarblast PT', 'rimestrike TG, plaguebolt PT, barrowlegion PT'],
};
const round = (n: number) => Math.round(n * 100) / 100;
/** One bonus from its row: `k` how many tiers past 4 it is, each a little stronger. */
function bonus(row: string, at: number, k: number): SetBonus {
  const [id, parts] = row.split(' ') as [AbilityId, string], [where, worth, colour, ground = 'leaves the ground burning'] = MOVES[id]!, has = (p: Part) => parts.includes(p), w = worth * (1 + 0.08 * k), you = where === 'you', land = where === 'where you land';
  const words = [
    has('S') && 'takes hold of everything near your target', has('N') && (you ? 'erupts all round you' : land ? 'bursts over everything where you land' : where === 'its middle' ? 'bursts over everything round it' : `bursts over everything near ${where}`),
    has('P') && `drags enemies in to ${land ? 'where you land' : where}`, has('T') && 'strikes twice', has('G') && ground, has('H') && 'heals you'].filter(Boolean);
  const b: SetBonus = { at, skill: id, colour, line: `${ABILITIES[id].name} ${words.join(' and ')}` };
  if (has('S')) b.burst = { radius: 6, spread: true };
  else if (has('P')) b.burst = { radius: 8, damage: round(w * 0.6), pull: true, ...(has('T') ? { again: 0.6 } : {}) };
  else if (has('N') || has('T')) b.burst = { radius: you ? 6 : 5, damage: round(w), ...(has('T') ? { again: 0.6 } : {}) };
  if (has('G')) b.ground = { ticks: 5, every: 0.8, radius: 3.5, damage: round(0.35 * w) };
  if (has('H')) b.heal = round(worth > 1.8 ? 0.2 : worth > 1.25 ? 0.1 : 0.06);
  return b;
}
export const FAR_BONUSES: readonly Record<ClassId, readonly SetBonus[]>[] = FAR_SETS.map((_, k) => Object.fromEntries((Object.keys(ROWS) as ClassId[]).map(c => [c, ROWS[c][k].split(', ').map((r, i) => bonus(r, 2 + 2 * i, k))])) as unknown as Record<ClassId, SetBonus[]>);
