// The far continents' own ground, light, sky, water and map colours (Steve 2026-12-23), where a zone's shared look is too far
// from its WoW zone's: Netherstorm shares the canyons' scenery rules, but its ground is violet under a violet sky.
// What a zone leaves out it takes from its look.
import type { ZoneKind } from '../engine/world';

export interface FarLook {
  /** Its rock's floor, its open ground and its roads. */
  floor: [rock: string, open: string]; road: string;
  /** As `View.LIGHT`'s rows. */
  light: [fog: number, near: number, far: number, hemi: number, hemiColour: number, sun: number, sunColour: number];
  /** Over its look's sky. */
  sky: { zenith: number; cloud: number; glow: number; stars?: boolean; moon?: number; land?: number };
  /** As `View.WATER`'s rows. */
  water?: [shallow: number, deep: number, glow: number, bank: number, glint?: number, foam?: number, murk?: number];
  /** The minimap's ground and rock. */
  map: { open: string; shut: string };
}
export const FAR_LOOK: Partial<Record<ZoneKind, FarLook>> = {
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
  slavepens: { floor: ['#26283a', '#565a72'], road: '#74788a', light: [0x1c2c48, 44, 96, 1.7, 0xccd8ff, 2.0, 0xd0e4f0],
    sky: { zenith: 0x0c1424, cloud: 0x28405c, glow: 0x60b8c8, land: 0x142438 }, water: [0x3090a0, 0x14506c, 0x062838, 0x1c2234, 0.9, 0.3, 0.6], map: { open: '#646a8c', shut: '#1c2036' } },
  // The Underbog: brown mud and dark green under the mushrooms' light.
  underbog: { floor: ['#26241a', '#56553a'], road: '#7c7656', light: [0x24342c, 44, 96, 1.65, 0xe0ecd0, 2.1, 0xf0e8c4],
    sky: { zenith: 0x0c1810, cloud: 0x30482c, glow: 0x90c890, land: 0x18281a }, water: [0x3c8c80, 0x1c4c4c, 0x08221c, 0x241f14, 0.9, 0.3, 0.7], map: { open: '#6c6a48', shut: '#24261a' } },
  // The Black Morass: olive swamp under a heavy sky.
  blackmorass: { floor: ['#26281a', '#53562f'], road: '#7a7250', light: [0x3c4a34, 46, 100, 1.55, 0xe4ecd0, 2.4, 0xf4ecc0],
    sky: { zenith: 0x34442c, cloud: 0x74805c, glow: 0xb8c880, land: 0x28321e }, water: [0x4c7c50, 0x28482c, 0x0c1c0c, 0x242616, 0.9, 0.3, 0.8], map: { open: '#686c40', shut: '#23281a' } },
  // The Molten Core: black-violet rock in the red light of its own lava.
  moltencore: { floor: ['#1e1418', '#4a3434'], road: '#6a4a40', light: [0x4a1810, 44, 100, 1.25, 0xe8d8dc, 1.35, 0xffc8a8],
    sky: { zenith: 0x180608, cloud: 0x5a1c10, glow: 0xff6a28, land: 0x30100c }, map: { open: '#7a4a3c', shut: '#24100e' } },
  // Blackwing Lair: brown flags by red lamps, the dark blue above.
  blackwinglair: { floor: ['#241c1c', '#5a463a'], road: '#76604e', light: [0x2c2226, 44, 98, 1.25, 0xe8e2e4, 1.4, 0xffd8b8],
    sky: { zenith: 0x10101c, cloud: 0x4a2420, glow: 0xff7a38, stars: true, land: 0x221818 }, map: { open: '#7a6250', shut: '#241c1c' } },
  // Onyxia's Lair: scorched brown rock over lava.
  onyxiaslair: { floor: ['#241c18', '#5c4838'], road: '#765e48', light: [0x40241a, 44, 98, 1.25, 0xece4e0, 1.45, 0xffd8b4],
    sky: { zenith: 0x140c0c, cloud: 0x50281a, glow: 0xff8a40, land: 0x281812 }, map: { open: '#7c6248', shut: '#281c16' } },
  // Zul'Gurub: deep jungle in green haze, warm stone where the sun finds it.
  zulgurub: { floor: ['#2e3a1c', '#5c6c34'], road: '#9a8054', light: [0x6c8c60, 46, 104, 1.3, 0xe8f0e4, 1.9, 0xfff0d0],
    sky: { zenith: 0x4c8c8c, cloud: 0xd8e4c0, glow: 0xffe8a8, land: 0x3c5c38 }, water: [0x4c9c88, 0x1c5c54, 0x061814, 0x5a4c30, 1, 0.4, 0.6], map: { open: '#6c803c', shut: '#26381c' } },
  // The Ruins of Ahn'Qiraj: pale sand and violet stone under an orange sky.
  ahnruins: { floor: ['#544840', '#94765a'], road: '#a88c70', light: [0xa87858, 48, 108, 1.3, 0xf0e8e8, 1.85, 0xffe4c8],
    sky: { zenith: 0x8c4428, cloud: 0xf0a048, glow: 0xffd070, land: 0x7a4c34 }, water: [0x6a8c80, 0x2c4c50, 0x0a1614, 0x6a5034, 1, 0.3, 0.6], map: { open: '#b08458', shut: '#4a3834' } },
  // The Temple of Ahn'Qiraj: brown sand under violet hive walls, orange light hanging in them.
  ahntemple: { floor: ['#2c2438', '#6e5442'], road: '#866850', light: [0x342454, 44, 100, 1.25, 0xe4e0f0, 1.35, 0xffe0c8],
    sky: { zenith: 0x140c28, cloud: 0x50286c, glow: 0xff9048, land: 0x2a1840 }, water: [0x40c0a0, 0x146858, 0x04201c, 0x50382c, 1, 0.3, 0.7], map: { open: '#86603f', shut: '#2a1e48' } },
  // Icecrown Citadel: navy steel and cobbles under blue fire, a teal night outside.
  icecrowncitadel: { floor: ['#38435c', '#5c7088'], road: '#5c7088', light: [0x3c4c6c, 50, 116, 1.2, 0xdce8ff, 1.15, 0xc0d8ff],
    sky: { zenith: 0x04141c, cloud: 0x14404c, glow: 0x2c7c88, land: 0x0c1c24 }, water: [0xa0e0f0, 0x2c88a8, 0x0c3c54, 0x243c50, 1, 0.5, 0.7], map: { open: '#7088a8', shut: '#141c2c' } },
  // The Trial of the Crusader: warm boards and pale stone under braziers (the cavern below is lit blue by its own ice).
  trialcrusader: { floor: ['#5c5044', '#8a7860'], road: '#8a7860', light: [0x505a70, 50, 116, 1.15, 0xf2f2f6, 1.2, 0xf4ecdc],
    sky: { zenith: 0x182034, cloud: 0x40506c, glow: 0x80a0c0, land: 0x1c1c24 }, water: [0xa0d8f0, 0x3c88b0, 0x183c5c, 0x2c4458, 1, 0.5, 0.7], map: { open: '#a08c70', shut: '#241e1c' } },
  // Ulduar: blue-grey stone and bright bronze under the storm peaks' cold light.
  ulduar: { floor: ['#48525e', '#6a7684'], road: '#7c7c7c', light: [0x46566c, 50, 116, 1.15, 0xeef4ff, 1.25, 0xe0ecff],
    sky: { zenith: 0x182034, cloud: 0x3c5068, glow: 0x78a0c8, land: 0x182028 }, water: [0x50d8b0, 0x1c7c68, 0x0c3c38, 0x243c3c, 1, 0.5, 0.7], map: { open: '#808c9c', shut: '#1c2430' } },
  // The Obsidian Sanctum: brown-black rock, lit from under by lava.
  obsidiansanctum: { floor: ['#40322e', '#5c4a42'], road: '#6c564a', light: [0x5c4440, 50, 112, 1.1, 0xfff0e4, 1.15, 0xffd0a4],
    sky: { zenith: 0x1c1014, cloud: 0x4c2820, glow: 0xb84820, land: 0x1c1212 }, water: [0xff6a20, 0xc83408, 0x64140c, 0x3c1c14, 1, 0.5, 0.7], map: { open: '#74584a', shut: '#241818' } },
  // The Eye of Eternity: old stone and blue runes, adrift in a violet dark.
  eyeofeternity: { floor: ['#6c625e', '#8a7e74'], road: '#7c7484', light: [0x4c4870, 50, 116, 1.15, 0xeef0ff, 1.15, 0xd8d8ff],
    sky: { zenith: 0x100c28, cloud: 0x4c3480, glow: 0x8068c8, land: 0x100c20 }, water: [0x6c7cd0, 0x34408c, 0x141840, 0x282848, 1, 0.5, 0.7], map: { open: '#8c8496', shut: '#1a1830' } },
  // The Vault of Archavon: green-grey stone, bronze and teal lamps.
  archavon: { floor: ['#5c6656', '#78826e'], road: '#8c8060', light: [0x4c5c54, 50, 116, 1.1, 0xf4f6ea, 1.15, 0xffe8c0],
    sky: { zenith: 0x1c2824, cloud: 0x38483c, glow: 0x9c8850, land: 0x18201c }, water: [0x58c8b8, 0x287468, 0x123c38, 0x2c3c34, 1, 0.5, 0.7], map: { open: '#848c74', shut: '#222a24' } },
  // The Ruby Sanctum: a green vale and red leaves under a rose-pink sky.
  rubysanctum: { floor: ['#40562a', '#607a3c'], road: '#7a6448', light: [0x74605c, 54, 124, 1.1, 0xfff2ea, 1.2, 0xffdccc],
    sky: { zenith: 0xb06cb0, cloud: 0xf0a8b8, glow: 0xffc8b8, land: 0x4c3c34 }, water: [0xb0c0cc, 0x7890a4, 0x445c70, 0x586048, 1, 0.5, 0.7], map: { open: '#74904c', shut: '#3a3028' } },
  // Zul'Aman: northern moss and pine needles, blue shade, torchlight.
  zulaman: { floor: ['#44502e', '#66703e'], road: '#7a6c50', light: [0x3c5058, 48, 112, 1.1, 0xe8f0ec, 1.15, 0xffecd0],
    sky: { zenith: 0x3c6484, cloud: 0xa8b8b8, glow: 0xd8e0d0, land: 0x24382c }, water: [0x4c7c7c, 0x28504c, 0x122c2c, 0x384030, 1, 0.5, 0.7], map: { open: '#6e8054', shut: '#22301f' } },
  // The Sunwell: pink paving and gold leaves under a violet evening.
  sunwell: { floor: ['#8c7058', '#ac8c70'], road: '#a88468', light: [0x8c6478, 50, 116, 1.1, 0xfff0e4, 1.2, 0xffdcb0],
    sky: { zenith: 0x6050a8, cloud: 0xe8a880, glow: 0xffd098, land: 0x584838 }, water: [0xe8c060, 0xb88430, 0x5c3c14, 0x705030, 1, 0.5, 0.7], map: { open: '#c0a07c', shut: '#3c2c28' } },
  // The Black Temple: slate gone green under black iron, fel light.
  blacktemple: { floor: ['#36423c', '#58685e'], road: '#5e6c60', light: [0x3c5048, 46, 106, 1.08, 0xe8f0e4, 1.05, 0xf4f4e4],
    sky: { zenith: 0x0c1814, cloud: 0x2c4838, glow: 0x80ff60, land: 0x16241c }, water: [0x3c9078, 0x1c5444, 0x0a241c, 0x2c4038, 1, 0.5, 0.7], map: { open: '#6c8074', shut: '#1c2a24' } },
  // Serpentshrine: blue-green plates over the pools. The Eye: violet and gold. Hyjal: the burnt slopes under the World Tree.
  serpentshrine: { floor: ['#28484c', '#4c7474'], road: '#5c8484', light: [0x1c4c58, 44, 102, 1.05, 0xe0f0f0, 1.0, 0xf0f8f0],
    sky: { zenith: 0x06181c, cloud: 0x1c4850, glow: 0x50d8e0, land: 0x0c2428 }, water: [0x2c8c98, 0x144c60, 0x0a2c38, 0x2c5054, 1, 0.5, 0.8], map: { open: '#649090', shut: '#183034' } },
  tempestkeep: { floor: ['#4c3c68', '#8070a0'], road: '#9080b0', light: [0x443060, 46, 105, 1.05, 0xece8f4, 1.05, 0xfff4e0],
    sky: { zenith: 0x180c30, cloud: 0x503078, glow: 0xff9ce0, land: 0x20143c }, water: [0x7c50b0, 0x402070, 0x20103c, 0x54407c, 1, 0.5, 0.7], map: { open: '#8c7cb0', shut: '#302448' } },
  hyjalsummit: { floor: ['#46543a', '#6c7850'], road: '#7c7058', light: [0x44504c, 48, 112, 1.1, 0xeef0e8, 1.15, 0xfff0dc],
    sky: { zenith: 0x243040, cloud: 0x5c6460, glow: 0xffb070, land: 0x2c3828 }, water: [0x3c8ca8, 0x1c4c68, 0x10303c, 0x4c5c44, 1, 0.6, 0.8], map: { open: '#7c8860', shut: '#303c2c' } },
  // Karazhan: blue-violet flags under gold light. Gruul's Lair: red earth. Magtheridon's: iron and green.
  karazhan: { floor: ['#34325a', '#605c84'], road: '#706a90', light: [0x2c2c5c, 44, 100, 1.0, 0xe4e4f0, 0.95, 0xf8ecdc],
    sky: { zenith: 0x0c0c24, cloud: 0x30305c, glow: 0x7090ff, land: 0x18183c }, water: [0x70b0ff, 0x2c509c, 0x0c1c44, 0x3c3864, 1, 0.5, 0.7], map: { open: '#7470a0', shut: '#24223c' } },
  gruulslair: { floor: ['#4c3026', '#7c5442'], road: '#8a6450', light: [0x5c3428, 46, 105, 0.92, 0xe8e8f0, 0.95, 0xf4f0ec],
    sky: { zenith: 0x2c1410, cloud: 0x5c3020, glow: 0xff9050, land: 0x2c1810 }, water: [0xc06840, 0x6c3020, 0x2c140c, 0x5c3c30, 1, 0.5, 0.7], map: { open: '#94705c', shut: '#3c2820' } },
  magtheridonslair: { floor: ['#26302f', '#4c5c58'], road: '#5c6c68', light: [0x1c3c34, 46, 105, 1.0, 0xe0ece8, 1.0, 0xf4f8f0],
    sky: { zenith: 0x081814, cloud: 0x1c443a, glow: 0x50ff80, land: 0x102420 }, water: [0x60ff90, 0x20803c, 0x082c14, 0x2c3c38, 1, 0.5, 0.7], map: { open: '#647870', shut: '#1c2826' } },
  // Naxxramas: violet flags and brown brick, the slime's green under everything.
  naxxramas: { floor: ['#2c2438', '#5a4a62'], road: '#74584c', light: [0x3a2c54, 44, 100, 1.05, 0xe0dcec, 1.15, 0xffe8d0],
    sky: { zenith: 0x140c24, cloud: 0x3c2458, glow: 0x70e030, land: 0x1c1430 }, water: [0x70e820, 0x2c7a10, 0x0a2404, 0x4c3428, 1, 0.5, 0.7], map: { open: '#76607c', shut: '#241a34' } },
  // Utgarde Keep and its Pinnacle: near-black flags by the fires, then snow-dusted blue-grey stone under the peaks.
  utgardekeep: { floor: ['#23242a', '#4c4a4c'], road: '#6c625a', light: [0x2c2a30, 44, 96, 1.6, 0xf0e4d8, 2.0, 0xffd0a0],
    sky: { zenith: 0x141420, cloud: 0x3c3a44, glow: 0xffa060, land: 0x1c1c24 }, map: { open: '#646068', shut: '#1e1e26' } },
  utgardepinnacle: { floor: ['#2c323c', '#626c78'], road: '#7c7c80', light: [0x56687c, 46, 102, 1.55, 0xe0ecf8, 2.3, 0xfff0dc],
    sky: { zenith: 0x3c5878, cloud: 0xb0c4d8, glow: 0xffe0b0, land: 0x34465a }, map: { open: '#78828e', shut: '#262c38' } },
  // The Nexus: pale blue ice, lit from inside.
  nexus: { floor: ['#24406a', '#5a86b4'], road: '#8ca4c4', light: [0x3464a0, 44, 98, 1.5, 0xd8ecff, 1.6, 0xe4f0ff],
    sky: { zenith: 0x103060, cloud: 0x4c80b8, glow: 0xa0d8ff, stars: true, land: 0x204878 }, water: [0x64b8e0, 0x2868a0, 0x0c3058, 0x5880a8, 1, 0.4, 0.5], map: { open: '#8cb4d8', shut: '#203c64' } },
  // The Oculus: rings of blue stone over a violet void.
  oculus: { floor: ['#2c305c', '#7078a4'], road: '#949cc0', light: [0x343074, 48, 108, 1.65, 0xdcdcff, 2.2, 0xf0e4ff],
    sky: { zenith: 0x0c0c34, cloud: 0x4438a0, glow: 0x90a0ff, stars: true, land: 0x201c58 }, map: { open: '#7c84b8', shut: '#1c1c44' } },
  // Azjol-Nerub: blue-black rock.
  azjolnerub: { floor: ['#18222e', '#3c4c5a'], road: '#56646c', light: [0x16303c, 42, 94, 1.75, 0xccecf0, 1.9, 0xc8f0ec],
    sky: { zenith: 0x081018, cloud: 0x183440, glow: 0x40c8b8, land: 0x101c28 }, map: { open: '#50687a', shut: '#121a26' } },
  // The Pit of Saron: trodden snow over grey rock, a green glint of saronite.
  pitofsaron: { floor: ['#38424c', '#8c9aa4'], road: '#686e74', light: [0x54687c, 44, 100, 1.55, 0xd4e4f0, 2.1, 0xe8f0f8],
    sky: { zenith: 0x24384c, cloud: 0x6c8498, glow: 0xb0d8e8, land: 0x34485a }, water: [0x5c9cb4, 0x2c5c74, 0x103444, 0x4c5c68, 1, 0.4, 0.6], map: { open: '#8494a4', shut: '#28323e' } },
  // Ulduar's halls: the titans' cold steel-blue stone; Loken's the same under a yellow light.
  hallsofstone: { floor: ['#262c38', '#545e6e'], road: '#6c7480', light: [0x2c3a50, 44, 98, 1.55, 0xdce6f8, 1.9, 0xe4ecff],
    sky: { zenith: 0x101828, cloud: 0x384c68, glow: 0x80c0ff, stars: true, land: 0x1c2636 }, map: { open: '#647084', shut: '#1e2430' } },
  hallsoflightning: { floor: ['#2a2a34', '#5c5c66'], road: '#74706c', light: [0x3a3848, 44, 98, 1.5, 0xe8e6f0, 1.9, 0xfff0c8],
    sky: { zenith: 0x14141e, cloud: 0x484858, glow: 0xffe880, stars: true, land: 0x24242e }, map: { open: '#706e78', shut: '#22222c' } },
  // Drak'Tharon: brown-grey stone; Gundrak: the same gone mossy.
  draktharon: { floor: ['#2a2620', '#5c5446'], road: '#766a58', light: [0x3c3a2c, 44, 98, 1.5, 0xece6d8, 1.9, 0xffe4c0],
    sky: { zenith: 0x1c1e18, cloud: 0x5c5c4a, glow: 0xffd090, land: 0x2a2a20 }, map: { open: '#706856', shut: '#24221a' } },
  gundrak: { floor: ['#222a22', '#4e5c4a'], road: '#6c705c', light: [0x2c4034, 44, 98, 1.5, 0xe0ece0, 1.9, 0xf4ecd0],
    sky: { zenith: 0x14201a, cloud: 0x48604c, glow: 0xb0e0a0, land: 0x1e2c22 }, map: { open: '#5e705c', shut: '#1c261e' } },
  // The Violet Hold: Dalaran's lilac stone.
  violethold: { floor: ['#2a2638', '#5c566e'], road: '#7c748c', light: [0x3c3450, 44, 98, 1.5, 0xe8e2f4, 1.8, 0xfff0f4],
    sky: { zenith: 0x181428, cloud: 0x504468, glow: 0xd0a0ff, stars: true, land: 0x262036 }, map: { open: '#6e6684', shut: '#201c2e' } },
  // The Trial of the Champion: the coliseum's sand under a clear winter sun.
  trialchampion: { floor: ['#6a5c48', '#b09c78'], road: '#c0ac88', light: [0xb0c8e0, 52, 116, 1.45, 0xf4f0e8, 2.1, 0xfff0d0],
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
  sholazar: { floor: ['#3a3c20', '#587038'], road: '#a08458', light: [0x90b08c, 48, 108, 1.5, 0xecf8dc, 2.8, 0xfff0b8],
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
};
