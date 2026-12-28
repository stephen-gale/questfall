// The mount under you (src/engine/mounts.ts says which there are): its looks, and how you sit it. A kind is one model
// (scripts/blender/mounts.py) with both its sets of tack in it, the plain and the swift ones' finery; the colours of the
// tack are painted here, a mount at a time, onto a small strip of a texture its corners pick from.
import * as THREE from 'three';
import { FIRST_MOUNT, isMount, mountDef, type MountId, type MountKind } from '../engine/mounts';
import { loop, makeFigure, ready, request, type Figure, type MountKey } from './models';
import { asset } from './asset';

/** The tack's colours: its saddlecloth, the trim round it, leather, metal, fleece (or pelt, or bone edging), the hide of a beast painted in the strip itself, and on a swift one the gems. */
interface Tack { cloth: number; trim: number; leather?: number; metal?: number; gem?: number; fleece?: number; hide?: number }
/** `plain`: a swift one in the ordinary set of tack. */
interface MountLook { model: MountKey; tack: Tack; plain?: boolean }
const BROWN = 0x8a5230, TAN = 0xb27a44, DUN = 0x5e4030, STEEL = 0x8a94a4, GOLD = 0xc8963a, BRONZE = 0x96704a, SILVER = 0xa4b0c0, BONE = 0xe6d8b8, PIPE = 0xd2d0c8;
const L = (model: MountKey, cloth: number, trim: number, more: Partial<Tack> = {}): MountLook => ({ model, tack: { cloth, trim, ...more } });
// Vanilla's own colours, mount by mount (the census and its table: mobs/mount_*/reference-brief.md, models branch): the ordinary
// horses are all in blue edged with gold, the rams in green, the cats in violet, the wolves on a red seat over a pelt.
const ROYAL = 0x2444a4, GREEN = 0x2c7a34, VIOLET = 0x5a3a86, RED = 0xa82a26;
const horse = (m: MountKey) => L(m, ROYAL, GOLD, { leather: TAN }), ram = (m: MountKey) => L(m, GREEN, GOLD, { leather: DUN, fleece: 0xb8a488 }), sabre = (m: MountKey) => L(m, VIOLET, SILVER, { leather: DUN });
const wolf = (m: MountKey, fleece: number) => L(m, RED, GOLD, { leather: BROWN, fleece }), raptor = (m: MountKey) => L(m, BROWN, BONE), strider = (m: MountKey) => L(m, 0x5c4630, GOLD, { leather: 0x6a4a34 });
export const MOUNT_LOOK: Record<MountId, MountLook> = {
  brownhorse: horse('mount_horse'), chestnutmare: horse('mount_horse_chestnut'), blackstallion: horse('mount_horse_black'), palomino: horse('mount_horse_palomino'), pinto: horse('mount_horse_pinto'), whitestallion: horse('mount_horse_white'),
  swiftbrownsteed: L('mount_horse', 0x244470, 0xc8a040, { leather: 0x7a5428, metal: 0x4c4852, gem: 0xe82aff }), swiftpalomino: L('mount_horse_palomino', 0x244c7c, 0xd8b040, { leather: 0x4a5870, metal: 0x587084, gem: 0xffa01c }), swiftwhitesteed: L('mount_horse_white', 0x244c80, 0xd8a838, { leather: 0x8a6428, metal: 0x68645a, gem: 0x2ac8ff }),
  whiteram: ram('mount_ram'), greyram: ram('mount_ram_grey'), brownram: ram('mount_ram_brown'), blackram: ram('mount_ram_black'), frostram: ram('mount_ram_frost'),
  swiftwhiteram: L('mount_ram_storm', 0x1c5a48, GOLD, { metal: GOLD, gem: 0x7aff5a, fleece: 0xc8b490 }), swiftgreyram: L('mount_ram_dun', 0x4a3440, 0xc0a070, { leather: DUN, metal: GOLD, gem: 0x5ae0ff, fleece: 0xb8a488 }), swiftbrownram: L('mount_ram_brown', 0x7a1c58, 0xd0ac6c, { leather: DUN, metal: GOLD, gem: 0xff7ad8, fleece: 0xd8c4a0 }),
  nightsabre: sabre('mount_sabre_night'), spottedfrostsabre: sabre('mount_sabre_spotted'), stripedfrostsabre: sabre('mount_sabre_frost'), bengaltiger: sabre('mount_sabre'),
  swiftfrostsabre: L('mount_sabre_snow', 0x7a2030, 0xb4bcc0, { metal: 0x84928e, gem: 0x3aff4a }), swiftmistsabre: L('mount_sabre_mist', 0x6a3a34, 0x8c98a8, { leather: DUN, metal: 0x6c7c92, gem: 0x3ab0ff }), swiftstormsabre: L('mount_sabre_storm', 0x7c3a4e, GOLD, { metal: 0x98a07c, gem: 0x3aa8ff }),
  redstrider: strider('mount_strider'), bluestrider: strider('mount_strider_blue'), greenstrider: strider('mount_strider_green'), barestrider: strider('mount_strider_bare'),
  swiftgreenstrider: L('mount_strider_lime', 0x1e9a34, 0xd8c83a, { leather: 0x3c4450, metal: PIPE, gem: 0xffa040 }), swiftwhitestrider: L('mount_strider_white', 0xc8c8c0, 0xb02c28, { leather: 0x3c4450, metal: PIPE, gem: 0xff8a3a }), swiftyellowstrider: L('mount_strider_yellow', 0xb89c38, 0x6c7464, { leather: 0x3c4450, metal: PIPE, gem: 0x7aff6a }),
  timberwolf: wolf('mount_wolf_timber', 0xe8cc98), direwolf: wolf('mount_wolf', 0x8c8478), brownwolf: wolf('mount_wolf_brown', 0xd8b890), blackwolf: wolf('mount_wolf_black', 0x6a5c52), arcticwolf: wolf('mount_wolf_silver', 0xe8e4dc),
  swifttimberwolf: L('mount_wolf_silver', 0x4a3a34, STEEL, { leather: 0x6a4430, metal: 0x5e5a58, fleece: 0xe0d8cc }), swiftbrownwolf: L('mount_wolf_brown', 0x5c6440, STEEL, { leather: 0x5c5a48, metal: 0x626c7a, fleece: 0xd8c4a0 }), swiftgreywolf: L('mount_wolf', 0x8a3a24, BRONZE, { leather: 0x7a4228, metal: 0x7c6248, fleece: 0xd2bc98 }),
  violetraptor: raptor('mount_raptor_violet'), emeraldraptor: raptor('mount_raptor_green'), redraptor: raptor('mount_raptor_red'), turquoiseraptor: raptor('mount_raptor_turquoise'),
  swiftblueraptor: L('mount_raptor_turquoise', 0x1c5a54, 0xd8a83a, { fleece: BONE }), swiftoliveraptor: L('mount_raptor_olive', 0x5a3494, 0xd048c8, { leather: DUN, fleece: 0xd0b8a0 }), swiftorangeraptor: L('mount_raptor_orange', 0x6e6a68, 0x1f5a4c, { leather: DUN, fleece: 0xb4aca0 }),
  dunpackhorn: L('mount_packhorn_dun', 0xb4562c, 0x3c7c78, { leather: DUN, fleece: BONE }), slatepackhorn: L('mount_packhorn_slate', 0x2c6c7c, 0xd09a3c, { leather: BROWN, fleece: BONE }), umberpackhorn: L('mount_packhorn', 0x3c6a3c, 0xd8b060, { leather: DUN, fleece: BONE }),
  sunpackhorn: L('mount_packhorn_dun', 0xc83c1c, 0xe8b83c, { leather: DUN, metal: 0xd89030, gem: 0xffe05a, fleece: BONE }), rainpackhorn: L('mount_packhorn_slate', 0x246ca4, 0xb8c8d0, { leather: DUN, metal: 0x7c98a8, gem: 0x5ae8ff, fleece: 0xe8f0f0 }), duskpackhorn: L('mount_packhorn', 0x5c2c74, 0xd08a4c, { leather: DUN, metal: 0x8c5c48, gem: 0xff6ab8, fleece: 0xe8d0c0 }),
  bluepalemane: L('mount_grave', 0x34384c, 0x7c8494, { leather: 0x4c4040, gem: 0x4ab8ff }), greenpalemane: L('mount_grave', 0x3c4a38, 0x8c8a5c, { leather: 0x5c4a34, gem: 0x6aff6a }), redpalemane: L('mount_grave', 0x4c2c2c, 0x9c6c4c, { leather: 0x54382c, gem: 0xff6a2a }),
  mourningpalemane: L('mount_grave', 0x242430, 0xb0b8c4, { leather: 0x3c3438, metal: 0x5c6470, gem: 0x9ad8ff }), vigilpalemane: L('mount_grave', 0xc8c0ac, 0xa8803c, { leather: 0x5c4838, metal: 0x6c5c48, gem: 0xffc84a }), requiempalemane: L('mount_grave', 0x54205c, 0xc09ad0, { leather: 0x40303c, metal: 0x685c78, gem: 0xd86aff }),
  roseribbonwing: L('mount_heron', 0x8c2444, 0xe0a848, { leather: BROWN, fleece: 0xfae8e0, hide: 0xe08c98 }), azureribbonwing: L('mount_heron', 0x1c3c8c, 0xd8b050, { leather: DUN, fleece: 0xe0f0fa, hide: 0x4c94cc }), inkribbonwing: L('mount_heron', 0x3c2c5c, 0xc89040, { leather: DUN, fleece: 0xc8c0d4, hide: 0x40405a }),
  dawnribbonwing: L('mount_heron', 0xd0482c, 0xf0c050, { leather: BROWN, metal: 0xe0a840, gem: 0xffe88a, fleece: 0xfff0d0, hide: 0xf0a860 }), jaderibbonwing: L('mount_heron', 0x146450, 0xe8c050, { leather: DUN, metal: 0xc8a048, gem: 0x6affc0, fleece: 0xe0f4e0, hide: 0x4cb08c }), pearlribbonwing: L('mount_heron', 0x6c8cc0, 0xd8b868, { leather: 0x6c6478, metal: 0xc0c8d8, gem: 0xb8a0ff, fleece: 0xffffff, hide: 0xe4e4ee }),
  greyprismback: L('mount_crystal', 0x3c4c8c, 0xc8a050, { leather: BROWN, gem: 0x5ad8ff, fleece: BONE, hide: 0x7c849c }), sandprismback: L('mount_crystal', 0x7c3c5c, 0xd8b868, { leather: DUN, gem: 0xff9ad0, fleece: BONE, hide: 0xb89c78 }), mossprismback: L('mount_crystal', 0x34604c, 0xc89c50, { leather: DUN, gem: 0xa8ff7a, fleece: BONE, hide: 0x74866c }),
  skyprismback: L('mount_crystal', 0x2458a8, 0xe0c068, { leather: DUN, metal: 0xa8b8d0, gem: 0x4ac8ff, fleece: 0xf0f0f0, hide: 0x6880a8 }), roseprismback: L('mount_crystal', 0x9c2c6c, 0xe8c078, { leather: DUN, metal: 0xc8a8b8, gem: 0xff6ac0, fleece: 0xfaf0f0, hide: 0x947c94 }), goldprismback: L('mount_crystal', 0x8c2c24, 0xf0c860, { leather: DUN, metal: 0xd0a850, gem: 0xffc83a, fleece: 0xfaf0d8, hide: 0x9c8468 }),
  duskspirehorn: L('mount_kudu', 0x4c2c6c, 0xc89048, { leather: DUN, gem: 0x9ae0ff, fleece: 0xe0d8e8, hide: 0x5c5478 }), rustspirehorn: L('mount_kudu', 0x2c5c54, 0xd8b060, { leather: BROWN, gem: 0xffb04a, fleece: 0xf0dcc0, hide: 0xa8603c }), palespirehorn: L('mount_kudu', 0x8c3c2c, 0xc8a050, { leather: DUN, gem: 0x6ae0b0, fleece: 0xffffff, hide: 0xc8b898 }),
  glassspirehorn: L('mount_kudu', 0x1c5c7c, 0xc87c48, { leather: DUN, metal: 0x78b8c0, gem: 0x7affff, fleece: 0xe8f8f8, hide: 0x54788c }), emberspirehorn: L('mount_kudu', 0x7c1c1c, 0xe8a83c, { leather: DUN, metal: 0xa8583c, gem: 0xff8a2a, fleece: 0xf0c8a0, hide: 0x5c3430 }), stormspirehorn: L('mount_kudu', 0x343c80, 0xc8d0e0, { leather: DUN, metal: 0x707c98, gem: 0xc89aff, fleece: 0xe0e4f0, hide: 0x808898 }),
  browndrifttusk: L('mount_mammoth', 0x8c3024, 0xc89848, { leather: DUN, gem: 0xffc05a }), frostdrifttusk: L('mount_mammoth_frost', 0x28588c, 0xb8c4d0, { leather: DUN, gem: 0xffc05a, fleece: 0xf0f4f8 }), irondrifttusk: L('mount_mammoth', 0x3c4450, 0xa8703c, { leather: DUN, metal: 0x6c7480, gem: 0xff9a3a }), auroradrifttusk: L('mount_mammoth_frost', 0x1c6c6c, 0xd8c078, { leather: DUN, metal: 0x88a4b8, gem: 0x6affc8, fleece: 0xf4f8fa }),
  brownrimepaw: L('mount_bear', 0x2c5c44, 0xc89848, { leather: DUN, gem: 0xffc05a }), whiterimepaw: L('mount_bear_white', 0x9c2c30, 0xc8a058, { leather: BROWN, gem: 0xffc05a, fleece: 0xb8a088 }), ironrimepaw: L('mount_bear', 0x5c2420, 0xa87848, { leather: DUN, metal: 0x687078, gem: 0xff9a3a, fleece: 0xc8b8a0 }), aurorarimepaw: L('mount_bear_white', 0x443880, 0xc8c8dc, { leather: DUN, metal: 0x7890b0, gem: 0x6affc8, fleece: 0xe0e4f0 }),
  // The rare ones, dropped (their census and table: the same briefs, and mobs/mount_charger's, _fel's, _bones', _kodo's and _tank's).
  zuliantiger: L('mount_sabre', 0x5c2c5c, 0xa8bca0, { leather: DUN, metal: 0x8fa890, gem: 0xc8d048 }), wintersabre: { ...L('mount_sabre_winter', 0x5c4630, SILVER, { leather: DUN }), plain: true }, wartiger: L('mount_sabre_war', 0x6c3048, 0xb08a80, { leather: DUN, metal: 0x8c6460, gem: 0xe82ac8 }),
  razzashiraptor: L('mount_raptor_moss', 0x9c2a2a, 0x2c9c94, { leather: DUN, fleece: BONE }), warraptor: L('mount_raptor_black', 0xa02430, 0xd0482c, { leather: DUN, fleece: BONE }),
  warsteed: L('mount_horse_black', 0x244470, 0xd0a03c, { leather: 0xa06420, metal: 0x7c5a4e, gem: 0xe82aff }), warram: L('mount_ram_war', 0x54201c, 0x8c6a4c, { leather: DUN, metal: BRONZE, gem: 0x5affe8, fleece: 0x6c5c50 }), stormpike: L('mount_ram_storm', 0xa42420, 0xd8a848, { leather: DUN, metal: GOLD, gem: 0x5ac8ff, fleece: 0xc8b490 }),
  battlestrider: L('mount_strider_black', 0x121418, 0x24282e, { leather: 0x3c4450, metal: PIPE, gem: 0xffc83a }),
  warwolf: L('mount_wolf_black', 0x8a2420, STEEL, { leather: 0x7a2c20, metal: 0xa8a8a4, fleece: 0x4c4440 }), frostwolf: L('mount_wolf_silver', 0x2c5a94, STEEL, { leather: 0x3c4c6c, metal: 0x7c94b0, fleece: 0xe8eef4 }),
  warhorse: L('mount_charger', 0x24406c, 0x9caab8, { leather: 0x7c5434, metal: 0x74849a, fleece: 0xdce4f0 }), charger: L('mount_charger', 0x1c3c78, 0xf0c04c, { leather: 0x4a4038, metal: 0xc88a24, gem: 0x7ae0a0, fleece: 0xe8f0ff }),
  felsteed: L('mount_fel', 0, 0), dreadsteed: L('mount_fel_dread', 0, 0), // (no tack: painted whole, scripts/blender/felsteed.py)
  deathcharger: L('mount_bones', 0x38407c, 0x4c4858, { leather: 0x5c4438, metal: 0x8480a0, gem: 0x6ae0d0, fleece: 0xe4e0d4 }), redwarhorse: L('mount_bones', 0x8c3030, 0x46504c, { leather: 0x48685c, metal: 0x7c8478, gem: 0xe04a8c, fleece: 0xf0e4e0 }),
  warkodo: L('mount_kodo', 0x7c2018, 0x96543c, { leather: 0x7c8890, metal: 0x7e3620, gem: 0xff5a3a, fleece: 0xe8e4dc }),
  bluetank: L('mount_tank', 0x1c5ce0, 0x3ca4e8, { leather: 0x2c2838, gem: 0xb4ff4a, fleece: 0x4c80a0 }), redtank: L('mount_tank', 0xd0181c, 0xe88a3c, { leather: 0x34282c, gem: 0xffc82a, fleece: 0xe4c4a4 }), yellowtank: L('mount_tank', 0xe8a41c, 0xf4cc5c, { leather: 0x34302c, gem: 0x3ae8ff, fleece: 0x4c5470 }),
  greentank: L('mount_tank', 0x1ca070, 0x5cc498, { leather: 0x40302c, gem: 0xf03af0, fleece: 0xd4b898 }), blacktank: L('mount_tank', 0x3c2450, 0xc89a3c, { leather: 0x3c2c30, gem: 0xfff03a, fleece: 0xb0823c }),
};
/** A kind's own ways. `at`: the middle of its saddle on the model (its own measure); `high`: how high that is in the game
 *  (m), which sets its size; `run`: its running clip, at `pace` × the ground covered; `astride`: how far your thighs go out
 *  round it from hanging straight (radians); `foot`: what it's heard going on. */
interface Kind { at: [number, number, number]; high: number; idle?: string; run: string; pace: number; astride: number; foot: 'hoof' | 'paw' | 'cog'; shadow: number }
export const KINDS: Record<MountKind, Kind> = {
  horse: { at: [0, 3.45, 0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  ram: { at: [0, 3.564, -0.193], high: 1.4, run: 'Gallop', pace: 1.1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  sabre: { at: [0, 1.888, -0.112], high: 1.3, run: 'Gallop', pace: 1.05, astride: 1.15, foot: 'paw', shadow: 1.5 },
  wolf: { at: [0, 2.333, -0.164], high: 1.4, run: 'Gallop', pace: 1.05, astride: 1.15, foot: 'paw', shadow: 1.5 },
  raptor: { at: [0, 1.194, 0.288], high: 1.55, run: 'Run', pace: 1.1, astride: 1.15, foot: 'paw', shadow: 1.4 },
  strider: { at: [0, 1.791, -0.058], high: 1.6, run: 'Run', pace: 1.1, astride: 1.15, foot: 'cog', shadow: 1.3 },
  charger: { at: [0, 3.45, 0.223], high: 1.55, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  fel: { at: [0, 3.367, -0.223], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  bones: { at: [0, 3.275, 0.216], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  kodo: { at: [0, 4.51, 0.398], high: 1.85, run: 'Gallop', pace: 0.9, astride: 1.25, foot: 'hoof', shadow: 2 },
  tank: { at: [0, 1.4, 0.06], high: 1.35, idle: 'Silithid_Idle', run: 'Silithid_Walk', pace: 1.6, astride: 1.15, foot: 'paw', shadow: 1.8 },
  packhorn: { at: [0, 4.51, 0.398], high: 1.85, run: 'Gallop', pace: 0.9, astride: 1.25, foot: 'hoof', shadow: 2 },
  grave: { at: [0, 3.275, 0.216], high: 1.5, run: 'Gallop', pace: 1, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  heron: { at: [0, 1.401, 0.177], high: 1.6, run: 'Run', pace: 1.1, astride: 1.15, foot: 'paw', shadow: 1.3 },
  kudu: { at: [0, 3.332, 0.218], high: 1.5, run: 'Gallop', pace: 1.05, astride: 1.15, foot: 'hoof', shadow: 1.5 },
  mammoth: { at: [0, 4.266, -0.099], high: 2, run: 'Gallop', pace: 0.85, astride: 1.25, foot: 'hoof', shadow: 2.2 },
  bear: { at: [0, 2.05, 0.019], high: 1.45, run: 'Gallop', pace: 1, astride: 1.2, foot: 'paw', shadow: 1.7 },
  crystal: { at: [0, 4.259, 0.226], high: 1.95, run: 'Gallop', pace: 0.85, astride: 1.25, foot: 'hoof', shadow: 2.1 },
};
/** A swift one stands a little taller. */
const SWIFT_TALL = 1.08;
/** How far your hips' bone is over the beast's back: the saddle, and yourself (m). */
const SEAT = 0.11;

/** The strip its tack's corners pick from: a column a colour (mounts.py: cloth, trim, leather, metal, dark, gem, fleece, hide),
 *  dark at the foot to light at the top. */
function tackTexture(t: Tack): THREE.CanvasTexture {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d')!, css = (x: THREE.Color) => `#${x.getHexString()}`;
  [t.cloth, t.trim, t.leather ?? BROWN, t.metal ?? STEEL, 0x34343c, t.gem ?? 0x5ab0ff, t.fleece ?? 0xe4d6bc, t.hide ?? 0x808080].forEach((hex, k) => {
    const base = new THREE.Color(hex), ramp = g.createLinearGradient(0, 0, 0, 64);
    ramp.addColorStop(0, css(base.clone().lerp(new THREE.Color(0xfff4e0), 0.3))); ramp.addColorStop(0.4, css(base)); ramp.addColorStop(1, css(base.clone().multiplyScalar(0.22)));
    g.fillStyle = ramp; g.fillRect(k * 8, 0, 8, 64);
  });
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.flipY = false; tex.generateMipmaps = false; tex.minFilter = THREE.LinearFilter;
  return tex;
}
const strips = new Map<MountId, THREE.CanvasTexture>();

/** The flames on the warlocks' (and on the rare of the Felsteed's kind, Shleipnarr), as WoW's burn: where each rises from (the bone it goes with, the place on the model in its own
 *  measure), how far up it licks, and how many tongues. */
type Fire = readonly [bone: string, at: readonly [number, number, number], rise: number, n: number];
const HOOVES: Fire[] = (['L', 'R'] as const).flatMap((n, i): Fire[] => [[`FF.${n}`, [i ? -0.42 : 0.42, 0.22, 1.42], 0.9, 8], [`FFB.${n}`, [i ? -0.42 : 0.42, 0.22, -1.7], 0.9, 8]]);
const FIRES: Partial<Record<MountId, Fire[]>> = {
  felsteed: HOOVES,
  dreadsteed: [...HOOVES, ['Head', [0, 4.5, 2.35], 0.9, 4], ['Neck3', [0, 4.4, 2.1], 0.95, 5], ['Neck2', [0, 4.1, 1.8], 0.95, 5], ['Neck1', [0, 3.8, 1.45], 0.85, 5], ['Torso3', [0, 3.5, 1.1], 0.6, 3]],
};
/** The mechanostriders' exhausts smoke, a puff at a time: the same table, drawn grey. */
const PIPES: Fire[] = [['tail', [0, 1.97, -1.15], 0.95, 5], ['tail', [0.38, 1.81, -1.04], 0.95, 4], ['tail', [-0.38, 1.81, -1.04], 0.95, 4]];
const BANKS: Fire[] = [1, -1].flatMap((s): Fire[] => [['hips', [0.82 * s, 1.84, -0.95], 1.05, 6], ['hips', [0.77 * s, 1.55, -0.82], 1.05, 4]]);
const smokeOf = (id: MountId): Fire[] | undefined => mountDef(id).kind !== 'strider' ? undefined : mountDef(id).swift ? BANKS : PIPES;
interface Tongue { bone: THREE.Object3D; at: THREE.Vector3; rise: number; off: number; pace: number; x: number; z: number }
export interface Blaze { points: THREE.Points; tongues: Tongue[]; smoke?: boolean }
/** How wide a tongue is on a horse you ride (m), and that horse's size (its model's scale): a bigger one's are as much wider. */
const FLAME = 0.42, RIDDEN = 0.445;
let flameLook: THREE.PointsMaterial | null = null;
function flameMaterial() {
  if (flameLook) return flameLook;
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d')!, r = g.createRadialGradient(32, 36, 0, 32, 36, 28);
  r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.35, 'rgba(255,255,255,0.55)'); r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r; g.fillRect(0, 0, 64, 64);
  return flameLook = new THREE.PointsMaterial({ map: new THREE.CanvasTexture(c), size: FLAME, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
}
let smokeLook: THREE.PointsMaterial | null = null;
/** A puff: wide (m), soft and grey. */
const PUFF = 0.6;
const smokeMaterial = () => smokeLook ??= new THREE.PointsMaterial({ map: flameMaterial().map, size: PUFF, vertexColors: true, transparent: true, depthWrite: false });
function light(fires: Fire[], fig: Figure, scale: number, smoke = false): Blaze {
  fig.root.updateMatrixWorld(true);
  const tongues = fires.flatMap(([name, at, rise, n]) => {
    const bone = boneOf(fig, name) ?? fig.body.getObjectByName(name.replace('.', '')); if (!bone) return [];
    const local = bone.worldToLocal(fig.body.localToWorld(new THREE.Vector3(...at)));
    return Array.from({ length: n }, (_, i): Tongue => ({ bone, at: local, rise: rise * scale, off: (i + (at[0] * 7.3 + at[2] * 3.1) % 1) / n, pace: 1.1 + 0.25 * ((i * 0.618) % 1), x: Math.sin(i * 2.4 + at[2]) * 0.12 * scale, z: Math.cos(i * 2.4 + at[2]) * 0.12 * scale }));
  });
  const g = new THREE.BufferGeometry(), n = tongues.length, wide = smoke ? PUFF : FLAME * scale / RIDDEN, look = smoke ? smokeMaterial() : flameMaterial();
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 4), 4));
  const points = new THREE.Points(g, look); points.frustumCulled = false; points.renderOrder = 2; points.onBeforeRender = (_r, _s, camera) => { look.size = wide * camera.projectionMatrix.elements[5]; }; fig.root.add(points);
  return { points, tongues, smoke };
}
/** What burns is drawn after the shadow under it on the ground, not dimmed by it. */
function overShadow(fig: Figure) {
  fig.body.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh) for (const x of Array.isArray(m.material) ? m.material : [m.material]) if (x.name === 'mount_fel_glow') { x.transparent = true; m.renderOrder = 1; } });
}
/** A mob of the Felsteed's kind set alight as the Felsteed is (once it's at its size). */
export function burning(fig: Figure): Blaze { overShadow(fig); return light(HOOVES, fig, fig.body.scale.y); }
const flameAt = new THREE.Vector3();
/** The flames this frame, once its bones have moved: each tongue rises, streams back as it runs, and burns down from yellow to red. */
export function blaze(s: { fig: Figure; speed: number; blaze?: Blaze }, now = performance.now() / 1000) {
  const b = s.blaze; if (!b) return;
  const p = b.points.geometry.getAttribute('position') as THREE.BufferAttribute, c = b.points.geometry.getAttribute('color') as THREE.BufferAttribute;
  s.fig.root.updateWorldMatrix(true, false);
  let bone: THREE.Object3D | null = null;
  b.tongues.forEach((f, i) => {
    if (f.bone !== bone) (bone = f.bone).updateWorldMatrix(true, false);
    const t = (now * f.pace * (b.smoke ? 0.5 : 1) + f.off) % 1, heat = Math.min(1, t * 6) * (1 - t);
    s.fig.root.worldToLocal(f.bone.localToWorld(flameAt.copy(f.at)));
    p.setXYZ(i, flameAt.x + f.x * (1 - t * 0.5) + Math.sin(now * 5 + i * 1.7) * 0.03 * t, flameAt.y + f.rise * t, flameAt.z + f.z * (1 - t * 0.5) - s.speed * (b.smoke ? 0.09 : 0.035) * t);
    if (b.smoke) { const grey = 0.08 + 0.2 * t; c.setXYZW(i, grey, grey, grey * 1.04, 0.85 * heat); } else c.setXYZW(i, 1, 0.52 - 0.34 * t, 0.12 * (1 - t), heat);
  });
  p.needsUpdate = c.needsUpdate = true;
}

/** A mount's figure, in its own tack and at its own size; `seat`: the bone the saddle rides on, and where on it. */
export interface Steed { id: MountId; kind: Kind; fig: Figure; seat: { bone: THREE.Object3D; at: THREE.Vector3 }; speed: number; blaze?: Blaze }
export const mountReady = (id: MountId) => ready(MOUNT_LOOK[id].model);
export const requestMount = (id: MountId) => request([MOUNT_LOOK[id].model]);
export function makeMount(id: MountId): Steed {
  const def = mountDef(id), look = MOUNT_LOOK[id], kind = KINDS[def.kind], fig = makeFigure(look.model);
  const k = kind.high * (def.swift ? SWIFT_TALL : 1) / kind.at[1];
  fig.body.scale.multiplyScalar(k); fig.reach *= k;
  let map = strips.get(id); if (!map) strips.set(id, map = tackTexture(look.tack));
  let coat: THREE.SkinnedMesh | null = null;
  fig.body.traverse(o => {
    const set = /^tack_(plain|epic|both|battle)/.exec(o.name)?.[1]; // (a set in two materials comes in as a group and its parts, named alike)
    if (set) o.visible = set === 'both' || set === 'battle' ? set === 'both' || id === 'battlestrider' : (set === 'epic') === (!!def.swift && !look.plain);
    const m = o as THREE.SkinnedMesh; if (!m.isMesh) return;
    if (!coat && m.isSkinnedMesh && (m.name === 'coat' || m.parent?.name === 'coat')) coat = m;
    const list = (Array.isArray(m.material) ? m.material : [m.material]) as THREE.MeshStandardMaterial[];
    for (const x of list) if (x.name.startsWith('mount_tack')) {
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
  const seat = { bone, at: bone.worldToLocal(at) }, fires = FIRES[id], pipes = smokeOf(id), fire = fires ? light(fires, fig, k) : pipes && light(pipes, fig, k, true); overShadow(fig);
  loop(fig, kind.idle ?? 'Idle', 0);
  return { id, kind, fig, seat, speed: 0, blaze: fire };
}
/** Its legs: running at this speed (m/s), or stood. */
export function strideMount(s: Steed, speed: number) {
  s.speed = speed;
  if (speed > 0.6) loop(s.fig, s.kind.run, 0.15, Math.max(0.7, speed / 9) * s.kind.pace); else loop(s.fig, s.kind.idle ?? 'Idle', 0.2);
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
  blaze(s);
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
