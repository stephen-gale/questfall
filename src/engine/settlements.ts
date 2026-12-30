// How each zone's settlement looks (Steve, 2026-12-23: "add variety to the settlements so they look appropriate for the
// zone", with no new house models): the same Medieval Hexagon houses everywhere, their roofs, plaster, stone and timber
// repainted in the zone's own colours (`SETTLE_PAINT`, drawn over the pack's palette in src/ui/world.ts), the buildings a
// place of its kind would have, and what stands about between them, taken from the zone's own scenery.

import { ALLIANCE_KITS, CAMP_KITS } from './allianceTowns';
import { PACT_KITS, SHARED_KITS, type Kit } from './pactTowns';
import type { Faction } from './sides';
import { CAMP_LIES, LIES, PACT_LIES, SHARED_FLY, type Lie } from './townLies';

/** Colours for a style's roofs (and awnings), plaster, stone and timber: the pack's own where left out. */
export interface Paint { roof: number; plaster?: number; stone?: number; wood?: number }
export const SETTLE_PAINT = {
  farm: { roof: 0x9a5a34, plaster: 0xe8dcc0 },
  lake: { roof: 0xb0482e, plaster: 0xe2dac8, stone: 0x9a8a7c },
  straw: { roof: 0xc09a4c, plaster: 0xdccca4, wood: 0x86603e },
  gloom: { roof: 0x4c4860, plaster: 0xa8a49c, stone: 0x66686e, wood: 0x57453c },
  snowy: { roof: 0xe6eef6, plaster: 0xc4bcae, stone: 0x7c8894, wood: 0x6a4a38 },
  highland: { roof: 0x6e5238, plaster: 0xd2c8b0, stone: 0x86867a, wood: 0x6c4c36 },
  marsh: { roof: 0x5a6a3a, plaster: 0xb8b494, stone: 0x74786a, wood: 0x5c4a36 },
  harbour: { roof: 0x3e6486, plaster: 0xdcdcd2, stone: 0x929a9c, wood: 0x6e5644 },
  blight: { roof: 0x6a6048, plaster: 0xaaa488, stone: 0x78766a, wood: 0x5a4c3e },
  elven: { roof: 0x5c4694, plaster: 0xccc8e0, stone: 0x9a9cb8, wood: 0x5e4658 },
  jade: { roof: 0x3a6c5a, plaster: 0xb4bcb0, stone: 0x747e78, wood: 0x4c4040 },
  clay: { roof: 0xa8482a, plaster: 0xdcb088, stone: 0xb0785a, wood: 0x744430 },
  hide: { roof: 0xb08450, plaster: 0xd8bc8c, stone: 0xb09470, wood: 0x7a5234 },
  dust: { roof: 0x7e766c, plaster: 0xbeb6a8, stone: 0x8c8880, wood: 0x665a50 },
  sand: { roof: 0xc8743a, plaster: 0xecd6a6, stone: 0xd0b07c, wood: 0x94683e },
  palm: { roof: 0x9a8440, plaster: 0xcbb88c, stone: 0x868a70, wood: 0x76522e },
  fern: { roof: 0x6e7a3a, plaster: 0xbcae88, stone: 0x6c625a, wood: 0x60482e },
  ember: { roof: 0x4a3a38, plaster: 0x9a8a7e, stone: 0x5a504e, wood: 0x4e3830 },
  sunlit: { roof: 0xb03028, plaster: 0xe4d8c0, stone: 0xb0a48c, wood: 0xa8742c },
  shade: { roof: 0x8a7838, plaster: 0x98a4a8, stone: 0x707c84, wood: 0x5c5044 },
  azure: { roof: 0x34427c, plaster: 0xa8b4c4, stone: 0x7c8694, wood: 0x54444c },
  crimson: { roof: 0x34427c, plaster: 0xb0a4b0, stone: 0x746a74, wood: 0x54444c },
  scourge: { roof: 0x2c3c50, plaster: 0x8c8494, stone: 0x565264, wood: 0x40343c },
  wood: { roof: 0x3e6430, plaster: 0xc8c49c, stone: 0x747c66, wood: 0x6a4e30 },
} satisfies Record<string, Paint>;
export type SettleStyle = keyof typeof SETTLE_PAINT;

/** Something stood about a settlement: its kind, size and how solid it is (m); `edge`: tall, so only out by its edges. */
type Bit = [kind: string, scale: number, r: number, edge?: boolean];
const HW = 0.9, MK = 1.1, F = 0.73;
const DRESS: Record<SettleStyle, Bit[]> = {
  farm: [['un_oak_2', 1.6, 0.5, true], ['un_birch_3', 1.6, 0.4, true], ['lm_haybale', 1, 0.6], ['lm_haystack', 0.9, 0.9], ['f_bush_2_a', F * 1.4, 0], ['sw_flower_3', 2.6, 0], ['mk_barrel', MK, 0.4]],
  lake: [['un_birch_1', 1.7, 0.4, true], ['un_oak_4', 1.6, 0.5, true], ['lm_rowboat', 0.9, 1], ['lm_net', 1, 0.5], ['f_bush_2_a', F * 1.4, 0], ['sw_flower_3', 2.6, 0], ['mk_barrel', MK, 0.4]],
  straw: [['un_oak_2', 1.4, 0.5, true], ['lm_haybale', 1, 0.6], ['lm_haybale', 1, 0.6], ['lm_haystack', 1, 0.9], ['ds_grass_3', 1.8, 0], ['hw_pumpkin', HW, 0.3], ['mk_barrel', MK, 0.4]],
  gloom: [['hw_dead_l', HW * 1.4, 0.4, true], ['hw_pine_o', HW * 1.5, 0.5, true], ['hw_post_lantern', HW * 1.2, 0.2], ['hw_post_lantern', HW * 1.2, 0.2], ['hw_pumpkin', HW, 0.3], ['hw_dead_s', HW * 1.2, 0], ['hw_fence_broken', HW, 0]],
  snowy: [['sn_pine_2', 1.7, 0.5, true], ['sn_pine_4', 1.6, 0.5, true], ['sn_bush_1', 1.5, 0], ['sn_log', 1.4, 0.5], ['sn_rock_2', 1.2, 0.6], ['lm_firepit', 0.8, 0.7], ['mk_barrel', MK, 0.4]],
  highland: [['un_pine_2', 1.7, 0.5, true], ['un_pine_4', 1.7, 0.5, true], ['lm_drystone', 0.9, 0.9], ['f_rock_2_b', F * 1.6, 0], ['f_bush_3_a', F * 1.2, 0], ['un_log', 1.4, 0.5], ['mk_barrel', MK, 0.4]],
  marsh: [['un_willow_1', 1.6, 0.5, true], ['sw_reed_3', 2.2, 0], ['sw_reed_2', 2.2, 0], ['sw_mush_3', 2.6, 0], ['sw_bush_4', 1.2, 0], ['mk_lantern', MK, 0], ['mk_barrel', MK, 0.4]],
  harbour: [['un_willow_2', 1.5, 0.5, true], ['pk_anchor', 1.2, 0.5], ['lm_rowboat', 0.9, 1], ['lm_net', 1, 0.5], ['lm_crabpot', 1, 0.4], ['pk_barrel', 1.3, 0.4], ['sw_reed_3', 2.2, 0]],
  blight: [['pl_dead', 1.7, 0.4, true], ['pl_orchard', 1.6, 0.5, true], ['hw_post_lantern', HW * 1.2, 0.2], ['mk_weaponstand', MK, 0.5], ['lm_firepit', 0.8, 0.7], ['pl_tuft', F * 1.2, 0], ['hw_fence_broken', HW, 0]],
  elven: [['mw_oak_1', 1.8, 0.5, true], ['mw_willow', 1.7, 0.5, true], ['mw_mush', 2.6, 0], ['mw_flower', 2.6, 0], ['mw_bush', F * 1.4, 0], ['mw_column', 0.9, 0.5], ['mk_lantern', MK, 0]],
  jade: [['lm_feltree_rust', 0.8, 0.5, true], ['mw_willow', 1.6, 0.5, true], ['mw_mush', 2.4, 0], ['fw_bush', F * 1.4, 0], ['fw_rock', 0.9, 0.5], ['mw_column', 0.9, 0.5], ['mk_lantern', MK, 0]],
  clay: [['sv_acacia', 1.4, 0.4, true], ['sv_rock_e', 1, 0.6], ['sv_tuft', F * 1.2, 0], ['sv_grass_b', 1.6, 0], ['mk_pot', MK, 0.3], ['lm_firepit', 0.8, 0.7], ['mk_weaponstand', MK, 0.5]],
  hide: [['sv_acacia_b', 1.4, 0.4, true], ['lm_totem', 0.9, 0.4], ['sv_grass_a', 1.7, 0], ['sv_tuft', F * 1.2, 0], ['mk_pot', MK, 0.3], ['lm_firepit', 0.8, 0.7], ['bn_rock_e', 1, 0.6]],
  dust: [['dl_dead', 1.6, 0.4, true], ['dl_rock_e', 1, 0.6], ['dl_tuft', F * 1.2, 0], ['mk_pot', MK, 0.3], ['lm_firepit', 0.8, 0.7], ['mk_barrel', MK, 0.4]],
  sand: [['pk_palm_1', 1.1, 0.4, true], ['pk_palm_3', 1.1, 0.4, true], ['ds_cactus_2', 2, 0.4], ['ds_grass_3', 1.8, 0], ['mk_pot', MK, 0.3], ['mk_pot', MK * 1.2, 0.3], ['mk_barrel', MK, 0.4]],
  palm: [['sw_palm_3', 1.9, 0.4, true], ['sw_palm_4', 1.8, 0.4, true], ['sw_bush_4', 1.3, 0], ['pk_barrel', 1.3, 0.4], ['pk_anchor', 1.2, 0.5], ['pk_cannon', 1.2, 0.6], ['lm_net', 1, 0.5]],
  fern: [['lm_tree_fern', 0.8, 0.4, true], ['lm_fern_low', 0.9, 0], ['lm_fern_low', 0.8, 0], ['cr_rock_c', 1.1, 0.6], ['lm_firepit', 0.8, 0.7], ['mk_pot', MK, 0.3], ['mk_barrel', MK, 0.4]],
  ember: [['un_dead_2', 1.4, 0.4, true], ['lm_obsidian_b', 0.4, 0.5], ['lm_basalt', 0.35, 0.6], ['mk_anvil', MK, 0.4], ['mk_weaponstand', MK, 0.5], ['lm_firepit', 0.8, 0.7], ['mk_barrel', MK, 0.4]],
  sunlit: [['lm_ft_ever_a', 0.8, 0.5, true], ['lm_ft_everrose', 0.8, 0.5, true], ['lm_fd_everbloom', 1, 0], ['lm_fd_everpetals', 1, 0], ['lm_fd_evergrass', 1, 0]],
  shade: [['lm_ft_ghost_a', 0.8, 0.5, true], ['lm_ft_ghost_c', 0.8, 0.5, true], ['lm_fd_ghostfern', 1, 0], ['lm_fd_ghostbloom', 1, 0], ['lm_fd_ghostcaps', 1, 0]],
  azure: [['lm_ft_azurefir_a', 0.8, 0.5, true], ['lm_ft_azurepink', 0.8, 0.5, true], ['lm_fd_azureorchid', 1, 0], ['lm_fd_ammenbloom', 1, 0], ['lm_fd_azuregrass', 1, 0]],
  crimson: [['lm_ft_bloodfir', 0.8, 0.5, true], ['lm_ft_bloodbare', 0.8, 0.5, true], ['lm_fd_bloodgrass', 1, 0], ['lm_fd_curlweed', 1, 0]],
  scourge: [['un_dead_2~brown', 1.5, 0.4, true], ['lm_ft_shroom_b~tan', 0.9, 0.4, true], ['lm_fd_havenweed', 1, 0], ['hw_bone_a', 1.2, 0], ['rock_e~scourge', 0.6, 0]],
  wood: [['fe_oak_2', 1.5, 0.5, true], ['fe_willow_1', 1.5, 0.5, true], ['fe_bush_a', F * 1.4, 0], ['fe_rock_b', F * 1.2, 0.5], ['sw_flower_3', 2.6, 0], ['un_log', 1.4, 0.5], ['mk_barrel', MK, 0.4]],
};

/** A zone's settlement: its style, its banners' colour, the big building it's sure to have, how many hide tents stand
 *  among its houses, and whether its wall (WALLED, town.ts) is a palisade of stakes. */
export interface Settle { style: SettleStyle; banner: 'blue' | 'red' | 'green' | 'yellow'; big?: 'church' | 'lumbermill' | 'windmill' | 'blacksmith'; tents?: number; stakes?: boolean; /** Which side of it things stand on, as in WoW's (townLies.ts). */ lie?: Lie; /** The building WoW's town is known by (`OWN`, below). */ own?: string; /** The Horde's own buildings, where it's a town of theirs (pactTowns.ts), in place of the pack's houses. */ kit?: Kit }
const s = (style: SettleStyle, banner: Settle['banner'], big?: Settle['big'], tents = 0, stakes = false): Settle => ({ style, banner, big, tents, stakes });
/** Each settlement after its WoW town (a dungeon's camp after the country round its way in). */
export const SETTLES: Record<string, Settle> = {
  plains: s('farm', 'blue', 'blacksmith'), westfall: s('straw', 'red', 'church'), redridge: s('lake', 'blue', 'church'), mulgore: s('hide', 'red', 'windmill', 3),
  haunted: s('gloom', 'blue', 'church'), silverpine: s('gloom', 'green', 'church'), tirisfal: s('gloom', 'yellow', 'windmill'), deadwind: s('gloom', 'red', 'church'),
  dunmorogh: s('snowy', 'blue', 'blacksmith'), alterac: s('snowy', 'red', 'lumbermill'), snow: s('snowy', 'yellow', 'blacksmith'),
  lochmodan: s('highland', 'blue', 'blacksmith'), arathi: s('highland', 'red', 'church'), hillsbrad: s('lake', 'yellow', 'church'), hinterlands: s('highland', 'yellow', 'lumbermill'),
  wetlands: s('harbour', 'blue', 'church'), dustwallow: s('harbour', 'yellow', 'blacksmith'), swamp: s('marsh', 'red', 'blacksmith', 2, true),
  plague: s('blight', 'blue', 'church'), epl: s('blight', 'yellow', 'church'),
  badlands: s('clay', 'red', 'blacksmith', 2, true), canyons: s('clay', 'green', 'lumbermill', 2), durotar: s('clay', 'red', 'blacksmith', 3, true), thousandneedles: s('hide', 'green', 'windmill', 3), desolace: s('dust', 'blue', 'church', 1),
  barrens: s('hide', 'red', 'blacksmith', 2, true), searinggorge: s('ember', 'yellow', 'blacksmith'), peaks: s('ember', 'blue', 'blacksmith'), blastedlands: s('ember', 'red', 'church'),
  jungle: s('palm', 'red', 'blacksmith'), crater: s('fern', 'yellow', 'blacksmith', 2),
  teldrassil: s('elven', 'blue', 'lumbermill'), darkshore: s('elven', 'green', 'church'), moonwood: s('elven', 'yellow', 'blacksmith'), moonglade: s('elven', 'green', 'church'), cove: s('elven', 'red', 'lumbermill'), felwood: s('jade', 'green', 'lumbermill'),
  forest: s('wood', 'red', 'lumbermill', 2), desert: s('sand', 'yellow', 'blacksmith'), silithus: s('sand', 'green', 'church'),
  // The lands round Silvermoon, and the draenei's isles.
  eversong: s('sunlit', 'red'), ghostlands: s('shade', 'red'), azuremyst: s('azure', 'blue'), bloodmyst: s('crimson', 'blue'), enclave: s('scourge', 'green'),
  // Northrend's.
  borean: s('harbour', 'blue', 'blacksmith'), howlingfjord: s('highland', 'blue', 'church'), dragonblight: s('snowy', 'blue', 'church'), grizzly: s('wood', 'blue', 'lumbermill', 2), zuldrak: s('dust', 'yellow', 'church', 3),
  sholazar: s('fern', 'green', 'lumbermill', 3, true), stormpeaks: s('ember', 'green', 'blacksmith', 2), icecrown: s('snowy', 'yellow', 'church', 3), crystalsong: s('elven', 'blue', 'church'), wintergrasp: s('snowy', 'red', 'blacksmith', 3, true),
  // Outland's.
  hellfire: s('ember', 'blue', 'blacksmith'), zangarmarsh: s('marsh', 'green', 'lumbermill', 2), terokkar: s('wood', 'blue', 'lumbermill', 2), nagrand: s('dust', 'blue', 'church', 2), bladesedge: s('elven', 'blue', 'lumbermill', 2), netherstorm: s('sand', 'red', 'blacksmith', 2), shadowmoon: s('highland', 'yellow', 'blacksmith', 2),
  // The dungeons' camps.
  ramparts: s('ember', 'blue'), bloodfurnace: s('ember', 'green'), shatteredhalls: s('ember', 'red'), slavepens: s('marsh', 'blue'), underbog: s('marsh', 'yellow'), steamvault: s('marsh', 'red'),
  manatombs: s('gloom', 'blue'), auchenai: s('gloom', 'red'), sethekk: s('gloom', 'yellow'), shadowlab: s('gloom', 'green'), oldhillsbrad: s('lake', 'yellow'), blackmorass: s('marsh', 'green'),
  mechanar: s('elven', 'red'), botanica: s('elven', 'green'), arcatraz: s('elven', 'yellow'), magisters: s('elven', 'blue'),
  moltencore: s('ember', 'red'), blackwinglair: s('ember', 'yellow'), onyxiaslair: s('dust', 'blue'), zulgurub: s('fern', 'red'), ahnruins: s('dust', 'yellow'), ahntemple: s('gloom', 'yellow'), naxxramas: s('blight', 'yellow'), karazhan: s('gloom', 'yellow'), serpentshrine: s('marsh', 'blue'), zulaman: s('fern', 'yellow'), icecrowncitadel: s('snowy', 'blue'), trialcrusader: s('snowy', 'red'), ulduar: s('lake', 'yellow'), obsidiansanctum: s('ember', 'blue'), eyeofeternity: s('dust', 'green'), archavon: s('clay', 'blue'), rubysanctum: s('fern', 'green'), sunwell: s('dust', 'red'), blacktemple: s('gloom', 'red'), tempestkeep: s('elven', 'red'), hyjalsummit: s('lake', 'blue'), gruulslair: s('gloom', 'yellow'), magtheridonslair: s('blight', 'yellow'),
  utgardekeep: s('highland', 'red'), utgardepinnacle: s('snowy', 'yellow'), nexus: s('elven', 'blue'), oculus: s('elven', 'yellow'), azjolnerub: s('gloom', 'blue'), ahnkahet: s('gloom', 'green'),
  draktharon: s('dust', 'red'), gundrak: s('fern', 'yellow'), violethold: s('elven', 'red'), hallsofstone: s('ember', 'blue'), hallsoflightning: s('ember', 'yellow'), culling: s('lake', 'blue'),
  trialchampion: s('snowy', 'red'), forgeofsouls: s('gloom', 'red'), pitofsaron: s('snowy', 'green'), hallsofreflection: s('snowy', 'blue'),
  ragefire: s('clay', 'red'), wailingcaverns: s('hide', 'green'), cave: s('straw', 'red'), shadowfang: s('gloom', 'green'), blackfathom: s('elven', 'blue'), stockade: s('farm', 'blue'), gnomeregan: s('snowy', 'yellow'), razorfenkraul: s('hide', 'red'),
  scarletgraveyard: s('gloom', 'red'), scarletlibrary: s('gloom', 'red'), scarletarmoury: s('gloom', 'red'), scarletcathedral: s('gloom', 'red'), razorfendowns: s('hide', 'yellow'), uldaman: s('clay', 'blue'), zulfarak: s('sand', 'yellow'), maraudon: s('dust', 'green'),
  sunkentemple: s('marsh', 'green'), blackrockdepths: s('ember', 'yellow'), lowerblackrock: s('ember', 'red'), upperblackrock: s('ember', 'blue'), diremauleast: s('wood', 'green'), diremaulwest: s('wood', 'blue'), diremaulnorth: s('wood', 'yellow'),
  crypt: s('blight', 'green'), stratholmeliving: s('blight', 'red'), stratholmedead: s('blight', 'yellow'),
};
for (const [k, kit] of Object.entries({ ...SHARED_KITS, ...ALLIANCE_KITS })) SETTLES[k].kit = kit;
/** The building each town is known by in WoW (Steve 2026-12-27: "Sentinel hill is missing its iconic watch tower"), standing among the houses
 *  every town shares: `lm_pt_<id>`, scripts/blender/lm_towns.py and lm_towns2.py. The pictures, and the places WoW gave none: docs/landmark-census.md. */
export const OWN: Record<string, string> = {
  plains: 'lionspride', westfall: 'senttower', redridge: 'lakehall', haunted: 'darkhall', hillsbrad: 'southhall', dunmorogh: 'thunderbrew', lochmodan: 'stoutlager', wetlands: 'menethilkeep', dustwallow: 'foothold', blastedlands: 'nethergarde',
  epl: 'lhchapel', searinggorge: 'thoriumtower', peaks: 'morganruin', jungle: 'bootybay', desert: 'gadgetzan', snow: 'everlook',
  teldrassil: 'dolanaar', darkshore: 'auberdine', moonwood: 'astranaar', moonglade: 'nighthaven', felwood: 'sanctuary', desolace: 'nijeltower', silithus: 'cenhold',
  hellfire: 'honorhold', zangarmarsh: 'cenrefuge', terokkar: 'allerian', nagrand: 'telaar', bladesedge: 'sylvanaar', netherstorm: 'rocket', shadowmoon: 'wildhammer',
  borean: 'northkeep', howlingfjord: 'northkeep', dragonblight: 'northkeepsnow', grizzly: 'amberpine', zuldrak: 'argentstand', stormpeaks: 'kthree', icecrown: 'argentgate', crystalsong: 'violetcitadel',
};
/** The same of the Alliance's towns in the Horde's country. */
export const CAMP_OWN: Record<string, string> = { canyons: 'stonecolonnade', thousandneedles: 'thalanaar', forest: 'feathermoon' };
/** The towns WoW gave no such building, and what stands there. */
export const PLAIN: Record<string, string> = {
  arathi: 'Refuge Pointe: tents by a broken wall', alterac: "Chillwind Point: the Argent Dawn's tents", plague: "Chillwind Camp: the Argent Dawn's tents", hinterlands: "Aerie Peak: the gryphon, a landmark of the zone's own", crater: "Marshal's Refuge: tents by a cave",
  cove: 'Talrendis Point: a few tents and lamps', deadwind: 'no town in WoW', sholazar: "Nesingwary Base Camp: hunters' tents", wintergrasp: 'Valiance Landing: a camp',
  // (The Alliance's in the Horde's country: scouts by a landmark that's there already, and the draenei's Harborage, a camp of tents.)
  durotar: 'scouts by Tiragarde Keep', barrens: 'scouts by Northwatch Hold', mulgore: "scouts by Bael'dun", badlands: "scouts by Hammertoe's Digsite", swamp: 'The Harborage: tents', silverpine: 'scouts by Ambermill', tirisfal: 'scouts in a vale',
  eversong: 'scouts at the pass', ghostlands: "scouts by An'daroth",
};
/** The Horde's own towns (maps/pact.ts), dressed in the style of the country round them. */
const PACT_STYLE: Record<string, SettleStyle> = {
  hillsbrad: 'gloom', plague: 'blight', howlingfjord: 'gloom', arathi: 'clay', alterac: 'snowy', hinterlands: 'palm', peaks: 'ember', moonwood: 'wood', desolace: 'palm',
  dustwallow: 'marsh', cove: 'clay', felwood: 'jade', jungle: 'palm', borean: 'snowy', dragonblight: 'snowy', grizzly: 'wood', wintergrasp: 'snowy', hellfire: 'ember',
  zangarmarsh: 'marsh', terokkar: 'wood', nagrand: 'hide', bladesedge: 'clay', shadowmoon: 'ember', plains: 'farm', westfall: 'straw', redridge: 'lake', haunted: 'gloom',
  dunmorogh: 'snowy', lochmodan: 'highland', wetlands: 'marsh', teldrassil: 'elven', darkshore: 'elven', deadwind: 'gloom', blastedlands: 'ember', azuremyst: 'azure', bloodmyst: 'crimson',
};
/** The Alliance's camps in the Horde's zones (CAMPS, maps/pact.ts). */
const CAMP_SETTLES: Record<string, Settle> = {
  durotar: s('harbour', 'blue', 'blacksmith', 1, true), barrens: s('harbour', 'blue', 'church', 1, true), mulgore: s('highland', 'blue', 'blacksmith', 3), canyons: s('elven', 'blue', 'lumbermill'), badlands: s('clay', 'blue', 'blacksmith', 4), swamp: s('marsh', 'blue', 'lumbermill', 4),
  silverpine: s('lake', 'blue', 'church'), tirisfal: s('gloom', 'blue', 'blacksmith', 4), thousandneedles: s('elven', 'green', 'church'), forest: s('elven', 'blue', 'church', 0, true), eversong: s('elven', 'blue', 'lumbermill'), ghostlands: s('elven', 'green', 'lumbermill'),
};
for (const [k, kit] of Object.entries(CAMP_KITS)) CAMP_SETTLES[k].kit = kit;
const DEATHLESS = new Set(['hillsbrad', 'plague', 'howlingfjord']);
const PACT_SETTLES: Record<string, Settle> = Object.fromEntries(Object.entries(PACT_STYLE).map(([k, style]) => [k, { ...s(style, DEATHLESS.has(k) ? 'green' : 'red'), kit: PACT_KITS[k] }]));
for (const [all, own] of [[SETTLES, OWN], [CAMP_SETTLES, CAMP_OWN]] as const) for (const [k, id] of Object.entries(own)) all[k].own = id;
for (const [all, lies] of [[SETTLES, LIES], [PACT_SETTLES, PACT_LIES], [CAMP_SETTLES, CAMP_LIES]] as const) for (const [k, lie] of Object.entries(lies)) all[k].lie = lie;
/** The towns both sides share, as the Horde finds them: their own flight master stands elsewhere in them. */
const SHARED: Record<string, Settle> = Object.fromEntries(Object.entries(SHARED_FLY).map(([k, fly]) => [k, { ...SETTLES[k], lie: { ...SETTLES[k].lie, fly } }]));
/** A zone's settlement, as a side finds it. */
export const settleOf = (k: string, side: Faction): Settle | undefined => awayOf(k, side) ?? (side === 'horde' ? SHARED[k] : undefined) ?? SETTLES[k];
/** The same, only where a side's town isn't the zone's own. */
export const awayOf = (k: string, side: Faction): Settle | undefined => (side === 'horde' ? PACT_SETTLES : CAMP_SETTLES)[k];
/** What stands about a settlement of this style. */
export const settleBits = (style: SettleStyle) => DRESS[style];
/** A building repainted in a settlement's style (`t_home_a_snowy`): the pack's own it's painted over, and the style. */
export function repainted(kind: string): { file: string; style: SettleStyle } | null {
  const m = /^t_(.+)_([a-z]+)$/.exec(kind);
  if (!m || !(m[2] in SETTLE_PAINT)) return null;
  return { file: m[1] === 'wall' || m[1] === 'gate' ? `t_${m[1]}` : m[1] === 'wallstakes' ? 't_fence' : `t_${m[1]}_blue`, style: m[2] as SettleStyle };
}
