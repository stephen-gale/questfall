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
  // ---- Stranglethorn and Silithus ----
  zulgurub: {
    code: 'zg', build: 'blocks', solid: ['block', 'block_c', 'block_b', 'block_c'], bare: true, bits: [['fern', 0.07], ['bamboo', 0.03], ['stele', 0.006]],
    plain: { by: [['fern', 0.2], ['bamboo', 0.16], ['head', 0.04]] },
    rooms: [
      [['The Gurubash Gate', 'The Blood Stair', "Mandokirr's Domain"], { set: [['pikes', 5, 5, 2, 2, 'any']], by: [['head', 0.12], ['pikes', 0.1], ['fern', 0.12]] }],
      [['The Altar of the Bloodgod'], { set: [['skulls', 5, 5, 3, 3]], second: 'all', by: [['pikes', 0.16], ['skulls', 0.1]] }],
      [["The Devils' Terrace", "The Drummers' Rise"], { set: [['drums', 4, 4, 2, 2, 'any']], by: [['drums', 0.16], ['skulls', 0.12], ['fern', 0.08]] }],
      [['The Temple of Bethek', "The Tiger's Den", 'The Coil'], { second: 'all', by: [['urns', 0.16], ['stele', 0.08], ['bamboo', 0.12]] }],
      [['The Edge of Madnes'], { set: [['thorns', 4, 5, 1, 2, 'any']], by: [['thorns', 0.28], ['fern', 0.1]] }],
      [["Mar'lis's Web"], { set: [['eggs', 4, 4, 1, 2, 'any']], by: [['eggs', 0.24], ['fern', 0.1]] }],
      [['The Raptor Run', "Jekliks's Roost"], { by: [['fern', 0.2], ['skulls', 0.1], ['bamboo', 0.12]] }],
    ],
  },
  ahnruins: {
    code: 'aqr', build: 'blocks', solid: ['block', 'block', 'block_b', 'block', 'block_c'], bare: true, bits: [['drift', 0.05], ['rubble', 0.015]],
    plain: { set: [['pillar', 6, 6, 2, 3, 'any']], by: [['drift', 0.18], ['rubble', 0.1]] },
    rooms: [
      [["The General's Terrace", 'The Scarab Terraces'], { second: 'strip', by: [['pillar', 0.14], ['rubble', 0.1]] }],
      [["The Watchers' Terraces", 'The Dry Reservoir'], { set: [['shards', 5, 5, 2, 2, 'any']], by: [['shards', 0.14], ['pillar', 0.1], ['drift', 0.1]] }],
      [['The Sand Trap'], { by: [['chitin', 0.18], ['drift', 0.2]] }],
      [['The Hatcheries', 'The Combs', 'The Swarm Steps', 'The Flesh Nest'], { set: [['growth', 5, 5, 2, 2, 'any'], ['eggs', 6, 5, 4, 4, 'any']], by: [['growth', 0.24], ['chitin', 0.12], ['eggs', 0.08]] }],
    ],
  },
  ahntemple: {
    code: 'aqt', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_a', 'rock_c'], bits: [['sand', 0.03], ['curl', 0.008]],
    plain: { by: [['curl', 0.12], ['comb', 0.14], ['drops', 0.06]] },
    rooms: [
      [['The West Colonnade', "Skerram's Temple", 'The East Court', 'The Long Ascent', "The Emperors' Hall"], { set: [['pillar', 5, 5, 2, 2]], by: [['pillar', 0.16], ['block', 0.14]] }],
      [["The Mindslayers' Cross"], { set: [['glyph', 4, 4, 2, 2]], by: [['curl', 0.2], ['comb', 0.1]] }],
      [["Fankris's Nest", 'The Royal Cell', 'The Drone Tunnel'], { set: [['eggs', 4, 4, 1, 1, 'any']], by: [['eggs', 0.2], ['comb', 0.14]] }],
      [['The Slime Vat', 'The Green Pool'], { set: [['slime', 4, 4, 1, 1, 'any']], by: [['slime', 0.14], ['comb', 0.14]] }],
      [["Huhurans' Hive", "Sarturra's Hall", "The Crawlers' Bend"], { set: [['drops', 6, 6, 3, 3, 'any']], by: [['comb', 0.26], ['curl', 0.1]] }],
      [['The Whispering Cave', 'The Chamber of the Eye'], { set: [['eyes', 5, 5, 2, 2, 'any']], by: [['eyes', 0.2], ['pillar', 0.08], ['curl', 0.1]] }],
      [["The Worm's Pit"], { by: [['sand', 0.2], ['block', 0.14]] }],
    ],
  },
  // ---- the floating necropolis ----
  naxxramas: {
    code: 'nax', build: 'halls', pillars: 6, bits: [['bones', 0.012], ['slime', 0.01]],
    plain: { second: 'spots', walls: 'abac', by: [['bones', 0.06], ['crate', 0.05]] },
    rooms: [
      [['The Arachnid Quarters', "Anub'Rekkan's Vault", 'The Webbed Gallery', 'The Arachnid Ring', "Maexna's Nest"], { set: [['eggs', 4, 4, 1, 1, 'any']], walls: 'abab', by: [['web', 0.16], ['eggs', 0.1]] }],
      [["The Worshippers' Chapel"], { set: [['pew', 3, 3, 1, 2]], second: 'strip', walls: 'bab', by: [['bones', 0.08]] }],
      [['The Construct Quarters', "Patchwerck's Hall", "Grobulus's Vat", "Glutt's Grate", 'The Construct Ring'], { set: [['slime', 4, 4, 1, 1, 'any']], second: 'edge', walls: 'cac', by: [['vat', 0.12], ['crate', 0.08]] }],
      [['The Operating Floor'], { set: [['slab', 4, 4, 1, 2]], second: 'edge', walls: 'cb', by: [['bench', 0.14], ['vat', 0.1]] }],
      [['The Halls of Reanimations'], { walls: 'cac', by: [['vat', 0.16]] }],
      [['The Military Quarters', 'The Hall of Axes', 'The Military Ring', "Razuvius's Post"], { second: 'strip', walls: 'bab', by: [['rack', 0.18], ['crate', 0.06]] }],
      [['The Training Yard'], { set: [['dummy', 4, 4, 1, 2]], second: 'edge', walls: 'ab', by: [['hay', 0.12], ['rack', 0.1]] }],
      [["Gothikk's Gate", "The Horsemen's Chapel"], { second: 'strip', walls: 'bba', by: [['bones', 0.1], ['rack', 0.06]] }],
      [['The Plague Quarters', "Noth's Balcony", 'The Plague Ring'], { set: [['slime', 4, 4, 1, 1, 'any']], second: 'spots', walls: 'acb', by: [['bench', 0.12], ['shroom', 0.08]] }],
      [['The Rotting Garden', "The Maggots' Tunnel", "Lothebb's Chamber", "Heigann's Dance Floor"], { set: [['slime', 5, 5, 1, 1, 'any']], second: 'spots', walls: 'ca', by: [['shroom', 0.22], ['bones', 0.06]] }],
      [["Saphiron's Lair", 'The Upper Necropoliss'], { set: [['frost', 4, 4, 1, 1, 'any']], walls: 'aba', by: [['ice', 0.24], ['bones', 0.06]] }],
      [["Kel'Thuzar's Chamber"], { second: 'strip', walls: 'bab', by: [['ice', 0.08], ['bones', 0.08]] }],
    ],
  },
};
