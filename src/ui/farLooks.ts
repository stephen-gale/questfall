// The far continents' own ground, light, sky, water and map colours (Steve 2026-12-23), where a zone's shared look is too far
// from its WoW zone's: Netherstorm shares the canyons' scenery rules, but its ground is violet under a violet sky.
// What a zone leaves out it takes from its look.
import type { Scene } from '../engine/world';

export interface FarLook {
  /** Its rock's floor, its open ground and its roads. */
  floor?: [rock: string, open: string]; road?: string;
  /** Its other country's (`Cave.patch`): the same, and its colour on the map. */
  patch?: { floor: [rock: string, open: string]; road: string; map: string };
  /** A built hall's courts of grass, or bare earth (`Cave.soft`). */
  lawn?: string;
  /** As `View.LIGHT`'s rows. */
  light?: [fog: number, near: number, far: number, hemi: number, hemiColour: number, sun: number, sunColour: number];
  /** Over its look's sky. */
  sky?: { zenith: number; cloud: number; glow: number; stars?: boolean; moon?: number; land?: number };
  /** As `View.WATER`'s rows. */
  water?: [shallow: number, deep: number, glow: number, bank: number, glint?: number, foam?: number, murk?: number];
  /** The minimap's ground and rock. */
  map?: { open: string; shut: string };
}
export const FAR_LOOK: Partial<Record<Scene, FarLook>> = {
  // ---- the capitals (docs/capitals.md; paving and drops: capitalLook.ts) ----
  // (Stormwind's: the yards behind its walls.)
  kingsreach: { floor: ['#3a4438', '#566048'], road: '#a8a498', light: [0xa8c4dc, 54, 122, 1.45, 0xf0f4fc, 2.9, 0xfff0d4] },
  ironforge: { floor: ['#0e0b0a', '#1a1411'], road: '#8a7460', light: [0x2c1810, 44, 96, 1.5, 0xe8e0e0, 1.7, 0xffe4cc] },
  darnassus: { floor: ['#1c3428', '#34604a'], road: '#8a88a0', light: [0x3c3a68, 46, 102, 1.5, 0xd8d0f4, 1.8, 0xe4dcf4], sky: { zenith: 0x2a2458, cloud: 0x8a78b8, glow: 0xb0a0f0, stars: true, moon: 0xe8e8ff } },
  exodar: { floor: ['#120d1c', '#1c142a'], road: '#8a78a8', light: [0x3a2858, 44, 98, 1.35, 0xe8def4, 1.6, 0xf8e4f0] },
  thunderbluff: { floor: ['#a89a5c', '#c8b878'], road: '#c0a070', light: [0xd8cca0, 56, 126, 1.5, 0xfff4e0, 3.0, 0xffecc8] },
  undercity: { floor: ['#0a0c0a', '#141814'], road: '#6a6e60', light: [0x1a1c2c, 42, 94, 1.5, 0xd4d4e8, 1.7, 0xf0e4d4] },
  silvermoon: { floor: ['#7a7a3c', '#a8a050'], road: '#dcc098', light: [0xe0c094, 54, 118, 1.3, 0xf8f0ec, 2.0, 0xfff0dc] },
  shattrath: { floor: ['#4c5a48', '#7c7a5c'], road: '#b8a884', light: [0x64807c, 48, 106, 1.55, 0xe4f4ec, 2.6, 0xfff0d8] },
  dalaran: { floor: ['#7c84a8', '#98a4c4'], road: '#b098a8', light: [0xa0acd0, 54, 122, 1.5, 0xf4ecff, 2.8, 0xfff0e4] },
  // ---- the old world's, where a zone's ground or light isn't its look's (Steve, 2026-12-24: every zone to match its WoW zone; the census: docs/environment.md) ----
  // Westfall: gold grass.
  westfall: { floor: ['#6a5626', '#a8863a'], road: '#b89660', map: { open: '#c0a04c', shut: '#5e4c24' } },
  // Redridge: red-orange earth under olive grass.
  redridge: { floor: ['#4e4226', '#7e7038'], road: '#ac7c52', map: { open: '#947446', shut: '#483420' } },
  // Mulgore: pale gold-green grass to the horizon.
  mulgore: { floor: ['#6e6c30', '#a6a24a'], road: '#b8a06c', map: { open: '#a8b058', shut: '#565c2a' } },
  // Duskwood: dark green-blue grass, brown paths.
  haunted: { floor: ['#20302a', '#465e4c'], road: '#7a6850', light: [0x1c3038, 42, 94, 1.75, 0xb8dce0, 1.8, 0xd4ecdc], map: { open: '#405a4a', shut: '#14201c' } },
  // Silverpine: grey-green grass in a cold mist.
  silverpine: { floor: ['#1c2a24', '#3e5a46'], road: '#6a6454', light: [0x244a4c, 44, 98, 1.65, 0xbce4e0, 1.9, 0xd4ece4], map: { open: '#4e6e58', shut: '#1a2822' } },
  // Tirisfal: olive grass, orange-brown bare earth, a green dusk.
  tirisfal: { floor: ['#2e2c18', '#56582e'], road: '#7a6242', light: [0x4c5034, 44, 98, 1.6, 0xe0e4bc, 2.0, 0xece4b0], map: { open: '#6a6c38', shut: '#2a2814' } },
  // Deadwind Pass: grey-blue dust and rock.
  deadwind: { floor: ['#2c3238', '#565e66'], road: '#7a7e80', light: [0x464e58, 44, 98, 1.6, 0xd4dce8, 1.9, 0xe0e4ec], map: { open: '#68727c', shut: '#262c34' } },
  // The Western Plaguelands: brown earth in an orange-brown haze.
  plague: { floor: ['#2e261a', '#5e5034'], road: '#7e6c50', light: [0x8c6c48, 42, 94, 1.5, 0xf0dec4, 2.2, 0xf4dcb0], map: { open: '#76643e', shut: '#2e261a' } },
  // The Eastern Plaguelands: burnt-orange ground in a brown haze.
  epl: { floor: ['#3a2418', '#7a4a30'], road: '#86705a', light: [0x9c7c58, 42, 96, 1.5, 0xf0e2cc, 2.2, 0xf6deb4], map: { open: '#8c5c38', shut: '#34201a' } },
  // Badlands: red earth, orange in the sun.
  badlands: { floor: ['#663a28', '#98684a'], road: '#c48a5c', map: { open: '#b86e44', shut: '#582818' } },
  // The Blasted Lands: blood-red earth.
  blastedlands: { floor: ['#46221a', '#7a4432'], road: '#a8664a', light: [0xa0543c, 50, 112, 1.45, 0xffdccc, 2.8, 0xffc49c], map: { open: '#9c4a30', shut: '#401810' } },
  // Durotar: orange-red dust.
  durotar: { floor: ['#74402a', '#a26a48'], road: '#d49460', map: { open: '#c47442', shut: '#6a3018' } },
  // Thousand Needles: cracked tan ground under a bright, pale haze.
  thousandneedles: { floor: ['#84664a', '#c0a07a'], road: '#d8bc94', light: [0xd4b890, 54, 118, 1.45, 0xfff0dc, 3.0, 0xffe0b8], map: { open: '#c8a880', shut: '#74583e' } },
  // The Searing Gorge: burnt brown rock and ash.
  searinggorge: { floor: ['#241a16', '#5c4234'], road: '#7a5e4a', map: { open: '#6e5040', shut: '#221814' } },
  // The Burning Steppes: grey-brown ash over black rock.
  peaks: { floor: ['#1a1412', '#544842'], road: '#6e6058' },
  // The Swamp of Sorrows: brown mire in an orange-brown gloom.
  swamp: { floor: ['#1e1c10', '#4e4a2c'], road: '#6e6040', light: [0x3e3420, 42, 94, 1.35, 0xe4d8b8, 1.8, 0xf4dcae], map: { open: '#66623a', shut: '#24220f' } },
  // Wetlands: green-brown marsh under open sky.
  wetlands: { floor: ['#383a20', '#6c6c3a'], road: '#8a7a54', light: [0x7c9484, 48, 106, 1.4, 0xe4ecdc, 2.3, 0xf6ecc8], map: { open: '#74823f', shut: '#2a381c' } },
  // Dustwallow: grey-brown mud in a heavy mist.
  dustwallow: { floor: ['#28221a', '#5e5238'], road: '#7e6c4e', light: [0x5e5c4c, 42, 94, 1.45, 0xe0dccc, 1.9, 0xf0e4c4], map: { open: '#726444', shut: '#2a241a' } },
  // Loch Modan: fresh green on tan earth.
  lochmodan: { floor: ['#38441f', '#64843a'], road: '#a08a64' },
  // The Hinterlands: deep green under its pines.
  hinterlands: { floor: ['#263218', '#4a6a2e'], road: '#8a7654' },
  // Hillsbrad: green turning gold.
  hillsbrad: { floor: ['#3c4420', '#74823a'], road: '#a08a5c', map: { open: '#84923f', shut: '#3a421f' } },
  // Arathi: golden-green moor.
  arathi: { floor: ['#4c5628', '#82904a'], road: '#ac9466', map: { open: '#a4a450', shut: '#50502a' } },
  // Alterac: thin snow over grey stone and dull green.
  alterac: { floor: ['#74808a', '#b2bcbc'], road: '#9a968c', map: { open: '#c0cac8', shut: '#5c646c' } },
  // Teldrassil: green grass in a violet dusk.
  teldrassil: { floor: ['#1a3020', '#3a6a3c'], road: '#6a6a58', map: { open: '#4a7e4a', shut: '#1e3426' } },
  // Darkshore: grey ground, a cold grey-blue dusk.
  darkshore: { floor: ['#262c2c', '#505a50'], road: '#747468', light: [0x3e4c58, 44, 98, 1.7, 0xd0dcec, 1.9, 0xdce4ec], map: { open: '#5e6a60', shut: '#242a2c' } },
  // Moonglade: teal-green grass by moonlight.
  moonglade: { floor: ['#122a24', '#2a5e46'], road: '#5e6e5c', light: [0x145056, 44, 98, 1.85, 0xb0f0e4, 2.0, 0xc8f4e8], map: { open: '#3a7258', shut: '#12281f' } },
  // Stonetalon: red-brown earth, dull green grass on it.
  canyons: { floor: ['#6a3622', '#9c6c40'], road: '#c09468' },
  // The old world's dungeons in the rock and under the sky (the census: docs/dungeon-rooms.md).
  ragefire: { floor: ['#2a1a14', '#5e3e30'], road: '#7a5440', light: [0x2a140a, 40, 90, 1.6, 0xf4dcc4, 1.9, 0xffd8b0], map: { open: '#7a4c38', shut: '#2a1812' } },
  wailingcaverns: { floor: ['#26261a', '#5a5440'], road: '#6e6650', light: [0x12302c, 40, 90, 1.6, 0xd4e4d4, 1.9, 0xf0ecd4], water: [0x1c7468, 0x0a3a3a, 0x1c6c60, 0x4a4434, 0.8, 0.3, 0.8], map: { open: '#5e6248', shut: '#22261a' } },
  cave: { floor: ['#241a12', '#5e4a36'], road: '#765e44' },
  razorfenkraul: { floor: ['#46281c', '#7e5038'], road: '#94644a', light: [0x2a2838, 42, 94, 1.55, 0xe8d8d0, 2.0, 0xf4d8b8], map: { open: '#8a563c', shut: '#3e2618' } },
  razorfendowns: { floor: ['#2e3426', '#5e5e44'], road: '#726c54', light: [0x28423c, 42, 94, 1.6, 0xcce0d0, 1.8, 0xe0e4c8], map: { open: '#666a4c', shut: '#2a3226' } },
  // The roofed dungeons: only their light (their floors are built).
  bloodfurnace: { light: [0x18382e, 44, 96, 1.6, 0xd8ece4, 1.9, 0xe4ecd8] },
  shatteredhalls: { light: [0x3a1810, 44, 96, 1.55, 0xf0dcd0, 1.9, 0xffd0a4] },
  steamvault: { light: [0x1c4448, 44, 96, 1.6, 0xd0ece8, 1.9, 0xdcf0e4] },
  manatombs: { light: [0x143840, 44, 96, 1.6, 0xccecec, 1.9, 0xd4f0ec] },
  auchenai: { light: [0x1c383c, 44, 96, 1.6, 0xdce4f0, 1.9, 0xf0ecdc] },
  sethekk: { light: [0x1a3444, 44, 96, 1.6, 0xd0e4f4, 1.9, 0xdcecec] },
  shadowlab: { light: [0x103c2c, 44, 96, 1.55, 0xc4ecd8, 1.9, 0xc8f4dc] },
  oldhillsbrad: { floor: ['#33401c', '#6c743a'], road: '#7a5a3c', map: { open: '#847848', shut: '#2a2814' } },
  mechanar: { light: [0x2c1c5c, 46, 104, 1.6, 0xe0dcff, 1.9, 0xecdcff] },
  botanica: { light: [0x301c58, 46, 104, 1.6, 0xe4deff, 1.9, 0xf0e0fc] },
  arcatraz: { light: [0x34185a, 46, 104, 1.6, 0xe4d8ff, 1.9, 0xf0d8f8] },
  magisters: { lawn: '#5c6a30', light: [0x70482c, 48, 108, 1.55, 0xfff0dc, 2.1, 0xffe4b4] },
  ahnkahet: { light: [0x2c1450, 44, 96, 1.65, 0xe0d4ff, 1.9, 0xe8dcf8] },
  forgeofsouls: { light: [0x103438, 46, 100, 1.6, 0xc8e8e8, 1.9, 0xdcecd0] },
  hallsofreflection: { light: [0x10343c, 46, 100, 1.6, 0xc4e8f0, 1.9, 0xd0f0f4] },
  shadowfang: { light: [0x2c2c38, 44, 96, 1.55, 0xece8ec, 2.0, 0xffe4c4] },
  gnomeregan: { light: [0x1c4444, 44, 96, 1.55, 0xe4ece0, 1.95, 0xf8e8c0] },
  blackrockdepths: { light: [0x34140a, 44, 96, 1.55, 0xf4e0cc, 2.0, 0xffcc98] },
  lowerblackrock: { light: [0x2c1810, 44, 96, 1.55, 0xf0e0d0, 2.0, 0xffd4a8] },
  upperblackrock: { light: [0x2c1610, 44, 96, 1.55, 0xf0e0d0, 2.0, 0xffd0a4] },
  stockade: { light: [0x2c2014, 44, 96, 1.55, 0xf4e4d0, 2.0, 0xffd4a0] },
  diremauleast: { lawn: '#4a5a30', light: [0x5c6450, 46, 102, 1.5, 0xecece0, 2.1, 0xf4ecd4] },
  diremaulwest: { lawn: '#4e5a3a', light: [0x484868, 46, 100, 1.5, 0xe4e4f0, 2.0, 0xece4ec] },
  diremaulnorth: { lawn: '#50582e', light: [0x585c54, 46, 102, 1.5, 0xecece4, 2.1, 0xf4e8d4] },
  scarletlibrary: { lawn: '#4c5a30', light: [0x2c2018, 44, 96, 1.55, 0xf4e4d0, 2.0, 0xffd4a0] },
  scarletarmoury: { lawn: '#4c5a30', light: [0x2c2018, 44, 96, 1.55, 0xf4e4d0, 2.0, 0xffd4a0] },
  scarletcathedral: { lawn: '#4e6430', light: [0x342818, 44, 98, 1.55, 0xf4e8d4, 2.0, 0xffdcac] },
  stratholmeliving: { floor: ['#2a1e18', '#54402f'], road: '#5e4a3a', light: [0x3a100a, 40, 92, 1.5, 0xf4d4bc, 2.0, 0xffbc90], map: { open: '#6a4632', shut: '#24120e' } },
  stratholmedead: { floor: ['#241a18', '#4a3a34'], road: '#5a4840', light: [0x2c0e0a, 38, 88, 1.45, 0xe8ccc0, 1.8, 0xf0b898], map: { open: '#5c4038', shut: '#20100e' } },
  scarletgraveyard: { floor: ['#1c241a', '#3e4a2e'], road: '#746a80', light: [0x2c4034, 42, 94, 1.65, 0xcce4d0, 1.9, 0xe4ecd0], map: { open: '#4a5638', shut: '#1e261a' } },
  zulfarak: { floor: ['#a48a60', '#d6bc8c'], road: '#e0caa0', map: { open: '#dcc494', shut: '#8a6e48' } },
  maraudon: { floor: ['#22362a', '#46683e'], road: '#7a6e58', light: [0x1c3c3c, 42, 94, 1.65, 0xcceadc, 1.9, 0xe4ecd0], water: [0x2c948c, 0x0c4a54, 0x0a3434, 0x2e4a30, 0.8, 0.4, 0.8], map: { open: '#4e7444', shut: '#20342a' } },
  // Tanaris: pale cream sand under a clear, white-hot sky.
  desert: { floor: ['#a88458', '#dcc08c'], road: '#ecd8a8', light: [0xdcc49c, 54, 118, 1.35, 0xfff0d8, 2.8, 0xffeac4], map: { open: '#e2c890', shut: '#8e6e48' } },
  // Silithus: tan-brown dust in an orange haze.
  silithus: { floor: ['#5a4430', '#947048'], road: '#b08c60', map: { open: '#a07c50', shut: '#4a3826' } },
  // Azshara: orange grass above a cold sea.
  cove: { floor: ['#5a4024', '#9e6a38'], road: '#b89a70', light: [0xc4b8a0, 54, 118, 1.5, 0xfff0e0, 2.7, 0xffe4c0], map: { open: '#b87c42', shut: '#523820' } },
  // The far continents.
  // Hellfire Peninsula: cracked blood-red earth under a black, starry sky.
  hellfire: { floor: ['#40201a', '#7e4430'], road: '#a4705a', light: [0x5a2c22, 50, 112, 1.55, 0xffdccc, 2.6, 0xffd0b0],
    sky: { zenith: 0x0c0610, cloud: 0x4a1c1c, glow: 0xff8050, stars: true, land: 0x4a1a14 }, map: { open: '#a8503a', shut: '#4a1a12' } },
  // Zangarmarsh: blue-green mud in a blue dusk, the water glowing teal.
  zangarmarsh: { floor: ['#1a2c36', '#46626a'], road: '#76867e', light: [0x24486a, 46, 102, 1.9, 0xcce4ff, 2.2, 0xd4ecf4],
    sky: { zenith: 0x10284a, cloud: 0x2c5070, glow: 0x70c8e8, stars: true, land: 0x14304a }, water: [0x2c8ca0, 0x124a68, 0x062430, 0x12242c, 0.9, 0.3, 0.6], map: { open: '#4a7a88', shut: '#142a3a' } },
  // Terokkar Forest: teal-green gloom under pale trees.
  terokkar: { floor: ['#1c2e24', '#46684f'], road: '#7a7c66', light: [0x3a625c, 46, 102, 1.6, 0xd4f0e4, 2.5, 0xf0f6dc],
    sky: { zenith: 0x4a7c84, cloud: 0xb8d8d0, glow: 0xd8f0d0, land: 0x24483f }, map: { open: '#4e8070', shut: '#1a3a30' } },
  // Hellfire Citadel's ramparts: dark purple-brown stone in an orange and violet dusk.
  ramparts: { floor: ['#2c1e22', '#5c4244'], road: '#84685e', light: [0x4a2836, 46, 104, 1.6, 0xf4d4cc, 2.4, 0xffc090],
    sky: { zenith: 0x1a0c20, cloud: 0x5c2838, glow: 0xff8c50, stars: true, land: 0x40202a }, map: { open: '#84545a', shut: '#321a22' } },
  // The Slave Pens: violet-grey rock round teal water.
  slavepens: { floor: ['#33403c', '#6c8068'], road: '#8a8c78', light: [0x3c3460, 44, 96, 1.7, 0xdce4ec, 2.1, 0xe8f0dc],
    sky: { zenith: 0x0c1424, cloud: 0x28405c, glow: 0x60b8c8, land: 0x142438 }, water: [0x3090a0, 0x14506c, 0x062838, 0x1c2234, 0.9, 0.3, 0.6], map: { open: '#646a8c', shut: '#1c2036' } },
  // The Underbog: olive moss in a wine-red dusk.
  underbog: { floor: ['#24281a', '#565c3a'], road: '#6e6a4c', light: [0x3c2028, 44, 96, 1.65, 0xf0dcd0, 2.1, 0xf8e0b8],
    sky: { zenith: 0x0c1810, cloud: 0x30482c, glow: 0x90c890, land: 0x18281a }, water: [0x3c8c80, 0x1c4c4c, 0x08221c, 0x241f14, 0.9, 0.3, 0.7], map: { open: '#6c6a48', shut: '#24261a' } },
  // The Black Morass: olive swamp under a heavy sky.
  blackmorass: { floor: ['#222614', '#4a4e2a'], road: '#5c4a30', light: [0x3c4a34, 46, 100, 1.55, 0xe4ecd0, 2.4, 0xf4ecc0],
    sky: { zenith: 0x34442c, cloud: 0x74805c, glow: 0xb8c880, land: 0x28321e }, water: [0x4c7c50, 0x28482c, 0x0c1c0c, 0x242616, 0.9, 0.3, 0.8], map: { open: '#686c40', shut: '#23281a' } },
  // The Molten Core: black-violet rock in the red light of its own lava.
  moltencore: { floor: ['#1a1610', '#42362a'], road: '#5e4c3a', light: [0x54200c, 44, 100, 1.25, 0xe8d8dc, 1.35, 0xffc8a8],
    sky: { zenith: 0x180608, cloud: 0x5a1c10, glow: 0xff6a28, land: 0x30100c }, map: { open: '#7a4a3c', shut: '#24100e' } },
  // Blackwing Lair: brown flags by red lamps, the dark blue above.
  blackwinglair: { floor: ['#30221a', '#6a503c'], road: '#76604e', light: [0x3a2214, 44, 98, 1.25, 0xe8e2e4, 1.4, 0xffd8b8],
    sky: { zenith: 0x10101c, cloud: 0x4a2420, glow: 0xff7a38, stars: true, land: 0x221818 }, map: { open: '#7a6250', shut: '#241c1c' } },
  // Onyxia's Lair: scorched brown rock over lava.
  onyxiaslair: { floor: ['#2c1c12', '#6a4a30'], road: '#765e48', light: [0x4c2810, 44, 98, 1.25, 0xece4e0, 1.45, 0xffd8b4],
    sky: { zenith: 0x140c0c, cloud: 0x50281a, glow: 0xff8a40, land: 0x281812 }, map: { open: '#7c6248', shut: '#281c16' } },
  // Zul'Gurub: deep jungle in green haze, warm stone where the sun finds it.
  zulgurub: { floor: ['#2e3a1c', '#5c6c34'], road: '#9a8054', light: [0x6c8c60, 46, 104, 1.3, 0xe8f0e4, 1.9, 0xfff0d0],
    sky: { zenith: 0x4c8c8c, cloud: 0xd8e4c0, glow: 0xffe8a8, land: 0x3c5c38 }, water: [0x4c9c88, 0x1c5c54, 0x061814, 0x5a4c30, 1, 0.4, 0.6], map: { open: '#6c803c', shut: '#26381c' } },
  // The Ruins of Ahn'Qiraj: pale sand and violet stone under an orange sky.
  ahnruins: { floor: ['#5c444e', '#9a767e'], road: '#a88890', light: [0xb87048, 48, 108, 1.3, 0xf0e8e8, 1.85, 0xffe4c8],
    sky: { zenith: 0x8c4428, cloud: 0xf0a048, glow: 0xffd070, land: 0x7a4c34 }, water: [0x6a8c80, 0x2c4c50, 0x0a1614, 0x6a5034, 1, 0.3, 0.6], map: { open: '#b08458', shut: '#4a3834' } },
  // The Temple of Ahn'Qiraj: brown sand under violet hive walls, orange light hanging in them.
  ahntemple: { floor: ['#3a2430', '#86583a'], road: '#96683e', light: [0x3c2444, 44, 100, 1.25, 0xe4e0f0, 1.35, 0xffe0c8],
    sky: { zenith: 0x140c28, cloud: 0x50286c, glow: 0xff9048, land: 0x2a1840 }, water: [0x40c0a0, 0x146858, 0x04201c, 0x50382c, 1, 0.3, 0.7], map: { open: '#86603f', shut: '#2a1e48' } },
  // Icecrown Citadel: navy steel and cobbles under blue fire, a teal night outside.
  icecrowncitadel: { floor: ['#2c384c', '#4c6274'], road: '#5c7088', light: [0x28505c, 50, 116, 1.2, 0xdce8ff, 1.15, 0xc0d8ff],
    sky: { zenith: 0x04141c, cloud: 0x14404c, glow: 0x2c7c88, land: 0x0c1c24 }, water: [0xa0e0f0, 0x2c88a8, 0x0c3c54, 0x243c50, 1, 0.5, 0.7], map: { open: '#7088a8', shut: '#141c2c' } },
  // The Trial of the Crusader: warm boards and pale stone under braziers (the cavern below is lit blue by its own ice).
  trialcrusader: { floor: ['#342c26', '#544a40'], road: '#665a4c', light: [0x4c443c, 50, 116, 1.15, 0xf2f2f6, 1.2, 0xf4ecdc],
    sky: { zenith: 0x182034, cloud: 0x40506c, glow: 0x80a0c0, land: 0x1c1c24 }, water: [0xa0d8f0, 0x3c88b0, 0x183c5c, 0x2c4458, 1, 0.5, 0.7], map: { open: '#a08c70', shut: '#241e1c' } },
  // Ulduar: blue-grey stone and bright bronze under the storm peaks' cold light.
  ulduar: { lawn: '#46602c', floor: ['#33393c', '#5e686c'], road: '#747a70', light: [0x484a54, 50, 116, 1.15, 0xeef4ff, 1.25, 0xe0ecff],
    sky: { zenith: 0x182034, cloud: 0x3c5068, glow: 0x78a0c8, land: 0x182028 }, water: [0x50d8b0, 0x1c7c68, 0x0c3c38, 0x243c3c, 1, 0.5, 0.7], map: { open: '#808c9c', shut: '#1c2430' } },
  // The Obsidian Sanctum: near-black rock with fire in its seams, a sea of lava round it.
  obsidiansanctum: { floor: ['#1e1a1c', '#403a3c'], road: '#4c4446', light: [0x4a2a24, 50, 112, 1.1, 0xf8f0ee, 1.15, 0xffdcc0],
    sky: { zenith: 0x1c1014, cloud: 0x4c2820, glow: 0xb84820, land: 0x1c1212 }, water: [0xff6a20, 0xc83408, 0x64140c, 0x3c1c14, 1, 0.5, 0.7], map: { open: '#74584a', shut: '#241818' } },
  // The Eye of Eternity: violet-grey stone and blue runes, adrift in a violet dark.
  eyeofeternity: { floor: ['#3a3858', '#625f80'], road: '#6c6a90', light: [0x28408c, 50, 116, 1.15, 0xeef0ff, 1.15, 0xd8d8ff],
    sky: { zenith: 0x100c28, cloud: 0x4c3480, glow: 0x8068c8, land: 0x100c20 }, water: [0x6c7cd0, 0x34408c, 0x141840, 0x282848, 1, 0.5, 0.7], map: { open: '#8c8496', shut: '#1a1830' } },
  // The Vault of Archavon: green-grey stone, bronze and teal lamps.
  archavon: { floor: ['#343a30', '#5c6250'], road: '#8c8060', light: [0x54482e, 50, 116, 1.1, 0xf4f6ea, 1.15, 0xffe8c0],
    sky: { zenith: 0x1c2824, cloud: 0x38483c, glow: 0x9c8850, land: 0x18201c }, water: [0x58c8b8, 0x287468, 0x123c38, 0x2c3c34, 1, 0.5, 0.7], map: { open: '#848c74', shut: '#222a24' } },
  // The Ruby Sanctum: a dark green vale and red leaves under a rose-pink sky.
  rubysanctum: { floor: ['#2c3a20', '#465830'], road: '#54402e', light: [0x74605c, 54, 124, 1.1, 0xfff2ea, 1.2, 0xffdccc],
    sky: { zenith: 0xb06cb0, cloud: 0xf0a8b8, glow: 0xffc8b8, land: 0x4c3c34 }, water: [0xb0c0cc, 0x7890a4, 0x445c70, 0x586048, 1, 0.5, 0.7], map: { open: '#74904c', shut: '#3a3028' } },
  // Zul'Aman: northern moss and pine needles, blue shade, torchlight.
  zulaman: { floor: ['#4c4226', '#70603a'], road: '#7a6c50', light: [0x5c5840, 48, 112, 1.1, 0xe8f0ec, 1.15, 0xffecd0],
    sky: { zenith: 0x3c6484, cloud: 0xa8b8b8, glow: 0xd8e0d0, land: 0x24382c }, water: [0x4c7c7c, 0x28504c, 0x122c2c, 0x384030, 1, 0.5, 0.7], map: { open: '#6e8054', shut: '#22301f' } },
  // The Sunwell: pink paving and gold leaves under a violet evening.
  sunwell: { lawn: '#6a7434', floor: ['#aa8c5e', '#d6c096'], road: '#c0a074', light: [0xb87c48, 50, 116, 1.1, 0xfff0e4, 1.2, 0xffdcb0],
    sky: { zenith: 0x6050a8, cloud: 0xe8a880, glow: 0xffd098, land: 0x584838 }, water: [0xe8c060, 0xb88430, 0x5c3c14, 0x705030, 1, 0.5, 0.7], map: { open: '#c0a07c', shut: '#3c2c28' } },
  // The Black Temple: slate gone green under black iron, fel light.
  blacktemple: { floor: ['#30262a', '#6a5850'], road: '#745c60', light: [0x443a3c, 46, 106, 1.08, 0xe8f0e4, 1.05, 0xf4f4e4],
    sky: { zenith: 0x0c1814, cloud: 0x2c4838, glow: 0x80ff60, land: 0x16241c }, water: [0x3c9078, 0x1c5444, 0x0a241c, 0x2c4038, 1, 0.5, 0.7], map: { open: '#6c8074', shut: '#1c2a24' } },
  // Serpentshrine: blue-green plates over the pools. The Eye: violet and gold. Hyjal: the burnt slopes under the World Tree.
  serpentshrine: { floor: ['#2e3a22', '#5a6638'], road: '#7c8a44', light: [0x30505a, 44, 102, 1.05, 0xe0f0f0, 1.0, 0xf0f8f0],
    sky: { zenith: 0x06181c, cloud: 0x1c4850, glow: 0x50d8e0, land: 0x0c2428 }, water: [0x2c8c98, 0x144c60, 0x0a2c38, 0x2c5054, 1, 0.5, 0.8], map: { open: '#649090', shut: '#183034' } },
  tempestkeep: { floor: ['#6a3c58', '#9a6680'], road: '#b080a0', light: [0x4c3080, 46, 105, 1.05, 0xece8f4, 1.05, 0xfff4e0],
    sky: { zenith: 0x180c30, cloud: 0x503078, glow: 0xff9ce0, land: 0x20143c }, water: [0x7c50b0, 0x402070, 0x20103c, 0x54407c, 1, 0.5, 0.7], map: { open: '#8c7cb0', shut: '#302448' } },
  hyjalsummit: { floor: ['#4a5a2c', '#74803e'], road: '#7c7058', light: [0x44504c, 48, 112, 1.1, 0xeef0e8, 1.15, 0xfff0dc],
    sky: { zenith: 0x243040, cloud: 0x5c6460, glow: 0xffb070, land: 0x2c3828 }, water: [0x3c8ca8, 0x1c4c68, 0x10303c, 0x4c5c44, 1, 0.6, 0.8], map: { open: '#7c8860', shut: '#303c2c' } },
  // Karazhan: blue-violet flags under gold light. Gruul's Lair: red earth. Magtheridon's: iron and green.
  karazhan: { floor: ['#33324a', '#605e74'], road: '#706a80', light: [0x302e50, 44, 100, 1.0, 0xe4e4f0, 0.95, 0xf8ecdc],
    sky: { zenith: 0x0c0c24, cloud: 0x30305c, glow: 0x7090ff, land: 0x18183c }, water: [0x70b0ff, 0x2c509c, 0x0c1c44, 0x3c3864, 1, 0.5, 0.7], map: { open: '#7470a0', shut: '#24223c' } },
  gruulslair: { floor: ['#4c2e22', '#7a4a34'], road: '#8a6046', light: [0x5c3420, 46, 105, 0.92, 0xe8e8f0, 0.95, 0xf4f0ec],
    sky: { zenith: 0x2c1410, cloud: 0x5c3020, glow: 0xff9050, land: 0x2c1810 }, water: [0xc06840, 0x6c3020, 0x2c140c, 0x5c3c30, 1, 0.5, 0.7], map: { open: '#94705c', shut: '#3c2820' } },
  magtheridonslair: { floor: ['#1c3430', '#3e6a62'], road: '#5c6c68', light: [0x1c4034, 46, 105, 1.0, 0xe0ece8, 1.0, 0xf4f8f0],
    sky: { zenith: 0x081814, cloud: 0x1c443a, glow: 0x50ff80, land: 0x102420 }, water: [0x60ff90, 0x20803c, 0x082c14, 0x2c3c38, 1, 0.5, 0.7], map: { open: '#647870', shut: '#1c2826' } },
  // Naxxramas: violet flags and brown brick, the slime's green under everything.
  naxxramas: { floor: ['#2a2234', '#584a64'], road: '#6c5470', light: [0x3a2c54, 44, 100, 1.05, 0xe0dcec, 1.15, 0xffe8d0],
    sky: { zenith: 0x140c24, cloud: 0x3c2458, glow: 0x70e030, land: 0x1c1430 }, water: [0x70e820, 0x2c7a10, 0x0a2404, 0x4c3428, 1, 0.5, 0.7], map: { open: '#76607c', shut: '#241a34' } },
  // Utgarde Keep and its Pinnacle: near-black flags by the fires, then snow-dusted blue-grey stone under the peaks.
  utgardekeep: { floor: ['#23242a', '#4c4a4c'], road: '#6c625a', light: [0x2c2018, 44, 96, 1.6, 0xf4e4d0, 2.0, 0xffcc94],
    sky: { zenith: 0x141420, cloud: 0x3c3a44, glow: 0xffa060, land: 0x1c1c24 }, map: { open: '#646068', shut: '#1e1e26' } },
  utgardepinnacle: { floor: ['#2c323c', '#626c78'], road: '#7c7c80', light: [0x342838, 46, 100, 1.6, 0xf0e2dc, 2.0, 0xffd4a8],
    sky: { zenith: 0x3c5878, cloud: 0xb0c4d8, glow: 0xffe0b0, land: 0x34465a }, map: { open: '#78828e', shut: '#262c38' } },
  // The Nexus: pale blue ice, lit from inside.
  nexus: { floor: ['#24406a', '#5a86b4'], road: '#8ca4c4', light: [0x3464a0, 44, 98, 1.5, 0xd8ecff, 1.6, 0xe4f0ff],
    sky: { zenith: 0x103060, cloud: 0x4c80b8, glow: 0xa0d8ff, stars: true, land: 0x204878 }, water: [0x64b8e0, 0x2868a0, 0x0c3058, 0x5880a8, 1, 0.4, 0.5], map: { open: '#8cb4d8', shut: '#203c64' } },
  // The Oculus: rings of blue stone over a violet void.
  oculus: { floor: ['#2c305c', '#7078a4'], road: '#949cc0', light: [0x202470, 48, 108, 1.6, 0xd0dcff, 2.0, 0xd8e4ff],
    sky: { zenith: 0x0c0c34, cloud: 0x4438a0, glow: 0x90a0ff, stars: true, land: 0x201c58 }, map: { open: '#7c84b8', shut: '#1c1c44' } },
  // Azjol-Nerub: blue-black rock.
  azjolnerub: { floor: ['#18222e', '#3c4c5a'], road: '#56646c', light: [0x16303c, 42, 94, 1.75, 0xccecf0, 1.9, 0xc8f0ec],
    sky: { zenith: 0x081018, cloud: 0x183440, glow: 0x40c8b8, land: 0x101c28 }, map: { open: '#50687a', shut: '#121a26' } },
  // The Pit of Saron: trodden snow over grey rock, a green glint of saronite.
  pitofsaron: { floor: ['#1c2c2c', '#42605c'], road: '#4c5c58', light: [0x1c4448, 46, 102, 1.55, 0xc8e8e8, 2.0, 0xd8f0ec],
    sky: { zenith: 0x24384c, cloud: 0x6c8498, glow: 0xb0d8e8, land: 0x34485a }, water: [0x5c9cb4, 0x2c5c74, 0x103444, 0x4c5c68, 1, 0.4, 0.6], map: { open: '#8494a4', shut: '#28323e' } },
  // Ulduar's halls: the titans' cold steel-blue stone; Loken's the same under a yellow light.
  hallsofstone: { lawn: '#5a4234', floor: ['#262c38', '#545e6e'], road: '#6c7480', light: [0x1c3c34, 46, 102, 1.55, 0xf0ecd4, 2.0, 0xffe4b0],
    sky: { zenith: 0x101828, cloud: 0x384c68, glow: 0x80c0ff, stars: true, land: 0x1c2636 }, map: { open: '#647084', shut: '#1e2430' } },
  hallsoflightning: { floor: ['#2a2a34', '#5c5c66'], road: '#74706c', light: [0x2c3c30, 46, 102, 1.55, 0xf4ecd0, 2.0, 0xffe0a0],
    sky: { zenith: 0x14141e, cloud: 0x484858, glow: 0xffe880, stars: true, land: 0x24242e }, map: { open: '#706e78', shut: '#22222c' } },
  // Drak'Tharon: brown-grey stone; Gundrak: the same gone mossy.
  draktharon: { floor: ['#2a2620', '#5c5446'], road: '#766a58', light: [0x2c2030, 44, 98, 1.55, 0xece0e0, 1.95, 0xffd8b0],
    sky: { zenith: 0x1c1e18, cloud: 0x5c5c4a, glow: 0xffd090, land: 0x2a2a20 }, map: { open: '#706856', shut: '#24221a' } },
  gundrak: { floor: ['#222a22', '#4e5c4a'], road: '#6c705c', light: [0x302058, 44, 98, 1.6, 0xe4dcf8, 1.95, 0xf0dcf0],
    sky: { zenith: 0x14201a, cloud: 0x48604c, glow: 0xb0e0a0, land: 0x1e2c22 }, map: { open: '#5e705c', shut: '#1c261e' } },
  // The Violet Hold: brown stone, its cells' windows violet.
  violethold: { floor: ['#2c2420', '#64503e'], road: '#80684e', light: [0x2c1c44, 44, 98, 1.55, 0xf0e0e0, 1.95, 0xffdcc4],
    sky: { zenith: 0x181428, cloud: 0x504468, glow: 0xd0a0ff, stars: true, land: 0x262036 }, map: { open: '#6e6684', shut: '#201c2e' } },
  // The Trial of the Champion: the coliseum's sand under a clear winter sun.
  trialchampion: { floor: ['#6a5c48', '#b09c78'], road: '#c0ac88', light: [0x4c5c60, 50, 112, 1.5, 0xf0ece0, 2.0, 0xffe4bc],
    sky: { zenith: 0x5c94d0, cloud: 0xe4f0fc, glow: 0xfff4d8, land: 0x8498ac }, map: { open: '#c0ac88', shut: '#5c5244' } },
  // The Culling of Stratholme: the city's cobbles in smoke and firelight.
  culling: { floor: ['#33302c', '#6c645a'], road: '#857a6c', light: [0x5c4438, 44, 98, 1.6, 0xf4e4d8, 2.2, 0xffd0a8],
    sky: { zenith: 0x2c1c1c, cloud: 0x84503c, glow: 0xff9850, land: 0x482c20 }, map: { open: '#857868', shut: '#352820' } },
  // Netherstorm: violet rock breaking up in the Twisting Nether.
  netherstorm: { floor: ['#2c2638', '#6a5e80'], road: '#94889e', light: [0x3c2a60, 50, 110, 1.7, 0xe6dcff, 2.2, 0xf4e4ff],
    sky: { zenith: 0x160a30, cloud: 0x5c2c80, glow: 0xe080ff, stars: true, land: 0x3a2660 }, map: { open: '#7c64ac', shut: '#2a1c48' } },
  // Shadowmoon Valley: black ash under a fel-green sky.
  shadowmoon: { floor: ['#161616', '#45463f'], road: '#706e60', light: [0x202c22, 48, 106, 1.7, 0xdcead8, 2.3, 0xe8f0d4],
    sky: { zenith: 0x0c1c10, cloud: 0x2c5c2c, glow: 0x90f060, land: 0x141e16 }, map: { open: '#566454', shut: '#141c16' } },
  // Ashenvale: blue-green turf under its purple trees.
  moonwood: { floor: ['#1e3a30', '#3e8058'], road: '#5a6450' },
  // Felwood: brown, blighted earth, the green only in its pools and light.
  felwood: { floor: ['#32220f', '#7a5226'], road: '#7c6654' },
  // Un'Goro: deep wet green.
  crater: { floor: ['#26361c', '#4c6a34'] },
  // Borean Tundra: russet moor under a wide pale-blue sky.
  borean: { floor: ['#443c34', '#8a6a48'], road: '#a89880', light: [0xa0b4c4, 52, 116, 1.4, 0xe4ecf8, 2.6, 0xfff0d8],
    sky: { zenith: 0x4c8cc4, cloud: 0xdce8f0, glow: 0xfff0d0, land: 0x8a7a68 }, water: [0x5cb0c0, 0x24688c, 0x06141c, 0x6a5a48, 1, 0.6, 0.55], map: { open: '#b08050', shut: '#403830' } },
  // Howling Fjord: deep green turf over grey cliffs, a hazy blue air.
  howlingfjord: { floor: ['#3c463c', '#5c7440'], road: '#8c8470', light: [0x7c98a8, 48, 108, 1.4, 0xd8e8f4, 2.6, 0xffeccc],
    sky: { zenith: 0x4c7ca4, cloud: 0xc8dce4, glow: 0xffe4bc, land: 0x4c6464 }, map: { open: '#6c8c4c', shut: '#2c3a34' } },
  // Dragonblight: blown snow with a green-blue light in it.
  dragonblight: { floor: ['#7c929c', '#c4d2da'], road: '#a8a498', light: [0x9cbcc4, 48, 106, 1.35, 0xd8f0f4, 2.0, 0xf4fcff],
    sky: { zenith: 0x3c7488, cloud: 0xc0dce0, glow: 0xa8f0d8, land: 0x84a4b0 }, map: { open: '#c8dce4', shut: '#54707c' } },
  // Grizzly Hills: autumn turf in the shade of the redwoods, a warm sky.
  grizzly: { floor: ['#302f22', '#5e6038'], road: '#94784e', light: [0x7c8078, 48, 108, 1.45, 0xecece0, 2.7, 0xffdca0],
    sky: { zenith: 0x5c84a8, cloud: 0xe8d8c8, glow: 0xffc890, land: 0x4c5438 }, map: { open: '#807c40', shut: '#2c3820' } },
  // Zul'Drak: ashen snow over stone in a teal-violet dusk.
  zuldrak: { floor: ['#444e54', '#8c989c'], road: '#847c70', light: [0x4c5c70, 46, 102, 1.6, 0xd0dcec, 2.1, 0xe8ece8],
    sky: { zenith: 0x24304c, cloud: 0x64708c, glow: 0x90c8c4, land: 0x38485c }, water: [0x3c8c90, 0x1c4c5c, 0x062024, 0x4a5458, 0.9, 0.4, 0.7], map: { open: '#8ca0a4', shut: '#2c3c44' } },
  // Sholazar Basin: deep jungle green in a golden haze.
  sholazar: { floor: ['#34341e', '#505c34'], road: '#a08458', light: [0x90b08c, 48, 108, 1.5, 0xecf8dc, 2.8, 0xfff0b8],
    sky: { zenith: 0x4c98b8, cloud: 0xf0f0d8, glow: 0xffeca8, land: 0x4c7c54 }, water: [0x4cb4a4, 0x207468, 0x061c18, 0x5a4c30, 1, 0.5, 0.6], map: { open: '#689038', shut: '#28441c' } },
  // The Storm Peaks: blue-white snow under a violet, storm-lit sky.
  stormpeaks: { floor: ['#646c84', '#c0c8dc'], road: '#908c98', light: [0x8890b8, 46, 104, 1.35, 0xd8dcf8, 2.0, 0xf0f0ff],
    sky: { zenith: 0x3c3c78, cloud: 0xa8a8d4, glow: 0xb4d8ff, stars: true, land: 0x5c6490 }, map: { open: '#c4cce4', shut: '#484c68' } },
  // Icecrown: blue-black ice under a dark teal sky.
  icecrown: { floor: ['#2c3a46', '#748c9c'], road: '#5c646c', light: [0x1c3c4c, 44, 98, 1.7, 0xb8dcf0, 1.9, 0xc8ecf8],
    sky: { zenith: 0x081c28, cloud: 0x1c5464, glow: 0x50c8dc, stars: true, land: 0x14303c }, water: [0x3c9cb4, 0x14485c, 0x083040, 0x3c505c, 1, 0.4, 0.6], map: { open: '#6c8c9c', shut: '#142430' } },
  // Crystalsong Forest: violet turf in a lilac twilight.
  crystalsong: { floor: ['#4a4258', '#8a80a0'], road: '#a89ca8', light: [0x8474ac, 46, 104, 1.55, 0xece0ff, 2.3, 0xffe8d8],
    sky: { zenith: 0x34285c, cloud: 0xa88cc8, glow: 0xffd0a0, stars: true, land: 0x5c4c84 }, water: [0x7c9ce0, 0x40509c, 0x141438, 0x4c4060, 1, 0.5, 0.6], map: { open: '#9080b4', shut: '#3c3058' } },
  // Wintergrasp: trodden snow and brown earth under a mauve sky.
  wintergrasp: { floor: ['#5c5050', '#a89ca0'], road: '#7c6a5c', light: [0x8c8498, 48, 106, 1.4, 0xe4dcec, 2.2, 0xffe8d8],
    sky: { zenith: 0x4c4c74, cloud: 0xc0b0c0, glow: 0xffc8a8, land: 0x74687c }, map: { open: '#b4a8ac', shut: '#4c4048' } },
  // ---- the lands round Silvermoon, and the draenei's isles ----
  // Eversong Woods: gold-green turf in a gold light, cream roads; the Dead Scar's ash through the middle.
  eversong: { floor: ['#4c4c28', '#6c7c34'], road: '#c8ac80', patch: { floor: ['#2c241e', '#4a3c30'], road: '#5a4838', map: '#54443a' }, light: [0xdccfb8, 52, 116, 1.3, 0xfff6ea, 2.35, 0xffe8c0],
    sky: { zenith: 0x6ca4d0, cloud: 0xfff0cc, glow: 0xffe094, land: 0xb49c54 }, water: [0x58b8c8, 0x206c94, 0x0c2c40, 0xa08c58, 1, 0.8, 0.45], map: { open: '#8c9444', shut: '#5c4c2c' } },
  // The Ghostlands: blue-green turf in teal night; Deathholme and the Scar brown murk.
  ghostlands: { floor: ['#26343c', '#3e625e'], road: '#707c8c', patch: { floor: ['#2a2018', '#4c3a28'], road: '#5c4a38', map: '#5a4634' }, light: [0x264858, 46, 102, 1.55, 0xb4d8e4, 1.75, 0xb8e4ec],
    sky: { zenith: 0x10283c, cloud: 0x3c7080, glow: 0x70c8c0, stars: true, moon: 0xd8f0f4, land: 0x20404c }, water: [0x3c8c94, 0x144050, 0x081c28, 0x34484c, 1, 0.4, 0.6], map: { open: '#4c7470', shut: '#1c2c38' } },
  // The Scarlet Enclave: olive turf with gold through it in an autumn dusk, the farms' brown lanes; the Breach's scorched purple earth.
  enclave: { floor: ['#3c4028', '#646834'], road: '#8a765c', patch: { floor: ['#30222c', '#523c46'], road: '#644a50', map: '#6c4c5c' }, light: [0xa8a080, 46, 104, 1.35, 0xf6ecd8, 2.3, 0xffdcac],
    sky: { zenith: 0x5c5468, cloud: 0xe0b088, glow: 0xffc070, land: 0x8c6c44 }, water: [0x5c8c94, 0x28505c, 0x101c28, 0x7c6448, 1, 0.8, 0.5], map: { open: '#8c8c48', shut: '#40382c' } },
  // Azuremyst Isle: deep teal-green turf under a violet sky; Ammen Vale brighter.
  azuremyst: { floor: ['#2c4450', '#3c6c58'], road: '#5c6450', patch: { floor: ['#3c3460', '#6c3c70'], road: '#6c6860', map: '#94609c' }, light: [0x8878b4, 48, 108, 1.45, 0xe0dcfc, 2.1, 0xf4e4f8],
    sky: { zenith: 0x483c80, cloud: 0xb8a4d8, glow: 0xf0c0e8, land: 0x5c5490 }, water: [0x4ca8c4, 0x1c5c94, 0x0c2444, 0x4c6458, 1, 0.8, 0.45], map: { open: '#4c8470', shut: '#243c50' } },
  // Bloodmyst Isle: wine-dark earth under a burning sky, the water red.
  bloodmyst: { floor: ['#30202c', '#5c3638'], road: '#74504a', patch: { floor: ['#2c4450', '#446c50'], road: '#6c6850', map: '#4c7c5c' }, light: [0xa87068, 46, 104, 1.4, 0xfce4d8, 2.1, 0xffd0a4],
    sky: { zenith: 0x64283c, cloud: 0xe08c5c, glow: 0xffb060, land: 0x7c3c3c }, water: [0xb43c40, 0x641c2c, 0x280c18, 0x58342c, 1, 0.6, 0.55], map: { open: '#8c5444', shut: '#382030' } },
};
