// The raids, furnished room by room (dungeons.ts says what each word means; models: scripts/blender/dg_raids.py; the rooms:
// scripts/wow-maps/raids/dungeons.txt).
import type { Dress } from './dungeons';
import type { ZoneId } from './maps';

export const RAID_DRESS: Partial<Record<ZoneId, Dress>> = {
  // ---- Blackrock Mountain ----
  moltencore: {
    code: 'mc', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_a', 'rock_b', 'rock_c'], bits: [['cracks', 0.04], ['fang', 0.03], ['slag', 0.02]],
    plain: { by: [['fang', 0.16], ['slag', 0.1]] },
    rooms: [
      [["The Giants' Cavern", 'The West Shelf', 'The High Road'], { by: [['slag', 0.24], ['fang', 0.1]] }],
      [["The Annihilators' Slope", "Gharr's Hollow"], { set: [['slag', 4, 4, 1, 2, 'any']], by: [['slag', 0.2], ['fang', 0.1]] }],
      [["Gehennash's Post", "Lucifronn's Pass", "Sulfuronn's Post", "Executis's Chamber"], { set: [['glyph', 5, 5, 2, 2]], by: [['fang', 0.24]] }],
      [["Geddonn's Flats", "Shazrah's Point", "The Imps' Bridge"], { set: [['vent', 5, 5, 2, 1, 'any']], by: [['fang', 0.12], ['ashes', 0.16]] }],
      [["Magmadarr's Cavern", "Golemmag's Hall"], { by: [['bones', 0.2], ['ashes', 0.1], ['fang', 0.1]] }],
      [["Ragnarros's Lair"], { set: [['cracks', 4, 4, 1, 1, 'any']], by: [['fang', 0.26]] }],
    ],
  },
  blackwinglair: {
    code: 'bwl', build: 'halls', pillars: 6, bits: [['rubble', 0.02], ['bones', 0.006]],
    plain: { second: 'spots', walls: 'abac', by: [['rack', 0.06], ['rubble', 0.06]] },
    rooms: [
      [['The Hatching Hall'], { set: [['eggs', 3, 4, 1, 1, 'any']], second: 'edge', walls: 'bab', by: [['eggs', 0.14]] }],
      [["Vaelastrass's Chamber", "Nefarion's Terrace"], { second: 'strip', walls: 'bbc', by: [['bones', 0.1], ['rubble', 0.1]] }],
      [['The Halls of Strifes', "The Whelps' Hall"], { set: [['device', 5, 5, 2, 2]], walls: 'abc', by: [['eggs', 0.1], ['rubble', 0.08]] }],
      [["The Technicians' Hall", 'The Crimson Laboratories'], { set: [['vials', 4, 4, 1, 2]], second: 'edge', walls: 'cca', by: [['kettle', 0.12], ['vials', 0.1]] }],
      [['The Broken Garrison', "Lashlayer's Landing", "The Wyrmguards' Hall"], { second: 'strip', walls: 'abc', by: [['rack', 0.2]] }],
      [["Chromaggos's Pen"], { walls: 'a', by: [['bones', 0.2]] }],
    ],
  },
  // ---- the Dustwallow ----
  onyxiaslair: {
    code: 'ony', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_a', 'rock_c'], bits: [['stalag', 0.03], ['bones', 0.012]],
    plain: { by: [['stalag', 0.2], ['bones', 0.06]] },
    rooms: [
      [['The West Hatchery', 'The East Hatchery', 'The Upper Den'], { set: [['eggs', 3, 3, 1, 1, 'any']], by: [['eggs', 0.28], ['stalag', 0.08]] }],
      [['The Bone Hollow', 'The Long Fall'], { set: [['ribs', 5, 6, 2, 3, 'any']], by: [['bones', 0.18], ['charred', 0.14]] }],
      [["The Broodmother's Nest"], { set: [['cracks', 3, 3, 1, 1, 'any'], ['charred', 7, 6, 4, 2, 'any']], by: [['stalag', 0.24], ['bones', 0.08]] }],
    ],
  },
};
