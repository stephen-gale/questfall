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
  // Netherstorm: violet rock breaking up in the Twisting Nether.
  netherstorm: { floor: ['#2c2638', '#6a5e80'], road: '#94889e', light: [0x3c2a60, 50, 110, 1.7, 0xe6dcff, 2.2, 0xf4e4ff],
    sky: { zenith: 0x160a30, cloud: 0x5c2c80, glow: 0xe080ff, stars: true, land: 0x3a2660 }, map: { open: '#7c64ac', shut: '#2a1c48' } },
  // Shadowmoon Valley: black ash under a fel-green sky.
  shadowmoon: { floor: ['#161616', '#45463f'], road: '#706e60', light: [0x202c22, 48, 106, 1.7, 0xdcead8, 2.3, 0xe8f0d4],
    sky: { zenith: 0x0c1c10, cloud: 0x2c5c2c, glow: 0x90f060, land: 0x141e16 }, map: { open: '#566454', shut: '#141c16' } },
};
