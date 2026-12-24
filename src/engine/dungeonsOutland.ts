// Outland's dungeons, furnished room by room (dungeons.ts says what each word means; models: scripts/blender/dg_outland.py;
// the rooms: scripts/wow-maps/outland/dungeons.txt).
import type { Dress } from './dungeons';
import type { ZoneId } from './maps';

export const OUT_DRESS: Partial<Record<ZoneId, Dress>> = {
  // ---- Hellfire Citadel ----
  ramparts: {
    code: 'hfr', build: 'halls', pillars: 6, bits: [['bones', 0.03], ['pikes', 0.02]],
    plain: { second: 'spots', walls: 'aaabc', by: [['crates', 0.05], ['pikes', 0.05]] },
    rooms: [
      [['The Rampart Yard', 'The West Parapet', 'The Spiral Tower'], { set: [['tent', 5, 5, 1, 1, 'any'], ['fire', 5, 5, 3, 3]], second: 'spots', walls: 'aab', by: [['rack', 0.12], ['crates', 0.1]] }],
      [['The Warhound Pens', 'The Hound Runs', "The Beastmaster's Yard"], { set: [['bones', 4, 4, 1, 2, 'any']], walls: 'aacc', by: [['bones', 0.14], ['pikes', 0.1]] }],
      [["Omor's Platform", "The Herald's Perch", 'The Broken Gallery'], { second: 'edge', walls: 'bba', by: [['pikes', 0.16], ['bones', 0.08]] }],
    ],
  },
  bloodfurnace: {
    code: 'bfu', build: 'halls', pillars: 5, bits: [['slime', 0.03], ['bones', 0.02]],
    plain: { second: 'spots', walls: 'aabc', by: [['pipes', 0.08], ['crates', 0.05]] },
    rooms: [
      [["The Maker's Cells", 'The Guard Post', 'The Bent Passage'], { set: [['table', 4, 3, 1, 1], ['vat', 5, 4, 3, 2]], second: 'all', walls: 'accb', by: [['vat', 0.12], ['pipes', 0.12]] }],
      [['The Prison Block', 'The Spillway'], { set: [['slime', 4, 3, 2, 1, 'any']], walls: 'cca', by: [['bones', 0.16]] }],
      [["Broggok's Pit"], { set: [['vat', 4, 4, 1, 2]], second: 'all', walls: 'ac', by: [['pipes', 0.2], ['slime', 0.08]] }],
      [['The Legion Gate', 'The Summoning Step', "Keli'dan's Ring"], { second: 'edge', walls: 'bba', by: [['pikes', 0.12], ['vat', 0.06]] }],
      [['The Furnace Foot', 'The Long Stair', 'The Stairhead'], { second: 'strip', walls: 'aab', by: [['rack', 0.12]] }],
    ],
  },
  shatteredhalls: {
    code: 'shh', build: 'halls', pillars: 5, bits: [['bones', 0.025]],
    plain: { second: 'spots', walls: 'aabc', by: [['crates', 0.05], ['brazier', 0.05]] },
    rooms: [
      [['Hall of the Father', "The Acolytes' Hall", "Throne of the Damn'd", "The Warchief's Walk", 'Hall of the Blades'], { second: 'strip', walls: 'aab', by: [['brazier', 0.12], ['pikes', 0.08]] }],
      [['The Sparring Hall', 'The North Pit', 'The South Pit'], { set: [['dummy', 4, 4, 1, 2]], walls: 'aab', by: [['rack', 0.22]] }],
      [["The Scouts' Room", "Porung's Post", 'Gauntlet of Flames'], { set: [['rack', 5, 4, 1, 1]], walls: 'aac', by: [['crates', 0.16], ['rack', 0.1]] }],
      [["The Warbringer's Ring", 'The Hound Walk'], { second: 'edge', walls: 'aabc', by: [['pikes', 0.16], ['bones', 0.08]] }],
      [['The Sewers', 'The First Niche', 'The Second Niche', 'The Third Niche'], { walls: 'c', by: [['bones', 0.16]] }],
    ],
  },
  // ---- Coilfang ----
  slavepens: {
    code: 'spn', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b', 'rock_c'], bits: [['weed', 0.05], ['stalag', 0.03], ['shrooms', 0.02]],
    plain: { by: [['shrooms', 0.12], ['coral', 0.12], ['stalag', 0.08]] },
    rooms: [
      [['The Crystal Cave', 'The Glowing Pool', "Rokmar's Cleft", "Quagmirran's Pool"], { set: [['shrooms', 4, 4, 1, 1, 'any']], by: [['coral', 0.2], ['shrooms', 0.16]] }],
      [['The First Pens', 'The Waste Pens', 'The Far Pens', 'The Last Pens'], { set: [['stalag', 5, 5, 2, 2, 'any']], by: [['weed', 0.2], ['stalag', 0.1]] }],
    ],
  },
  underbog: {
    code: 'ubg', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_c', 'rock_a'], bits: [['weed', 0.06], ['pods', 0.03], ['shrooms', 0.03]],
    plain: { by: [['shrooms', 0.2], ['weed', 0.16]] },
    rooms: [
      [['The Lurking Ground', "Hungarfen's Glade", 'The Raised Bank', "The Bog Lord's Crossing", 'The Shaded Dell'], { set: [['shrooms', 3, 3, 1, 1, 'any']], by: [['shrooms', 0.25], ['pods', 0.1]] }],
      [['The Lykul Nests', "The Stalker's Pool", "The Stalker's Brood", 'The Ray Pools'], { set: [['pods', 3, 3, 1, 1, 'any']], by: [['pods', 0.2], ['stalag', 0.1]] }],
      [["Ghazan's Cistern", 'The Curving Stair', 'The Wrathfin Gate'], { by: [['coral', 0.25], ['weed', 0.12]] }],
    ],
  },
  steamvault: {
    code: 'stv', build: 'halls', pillars: 6, bits: [['coral', 0.02], ['valve', 0.015]],
    plain: { second: 'spots', walls: 'aabc', by: [['valve', 0.06], ['barrels', 0.05], ['coral', 0.05]] },
    rooms: [
      [['The Condenser Hall', 'The North Works', 'The Steam Pits', 'The Main Reservoir', 'The Outflow'], { set: [['valve', 5, 5, 2, 2]], second: 'edge', walls: 'acc', by: [['tank', 0.12], ['valve', 0.1]] }],
      [["Steamrigger's Shop", 'The Leper Workshop', 'The Dreghood Quarter'], { set: [['gears', 4, 4, 1, 2, 'any'], ['barrels', 5, 5, 3, 1, 'any']], walls: 'aac', by: [['gears', 0.16], ['barrels', 0.12]] }],
      [["Thespia's Font", "Kalithrash's Hall", 'The East Gantry'], { second: 'strip', walls: 'ab', by: [['coral', 0.2]] }],
      [['The Distillery'], { set: [['tank', 4, 4, 2, 2]], second: 'all', walls: 'bcc', by: [['tank', 0.16], ['valve', 0.12]] }],
    ],
  },
  // ---- Auchindoun ----
  manatombs: {
    code: 'mnt', build: 'halls', pillars: 6, bits: [['rubble', 0.03], ['bones', 0.015]],
    plain: { second: 'spots', walls: 'aabc', by: [['urn', 0.08], ['rubble', 0.06]] },
    rooms: [
      [['The Ravaged Crypts', 'The Drained Bier', "The Leeches' Alcove"], { set: [['sarc', 4, 4, 2, 2]], walls: 'aac', by: [['urn', 0.14], ['bones', 0.1]] }],
      [["The Smugglers' Crypt", 'The Crescent Halls'], { set: [['urn', 5, 5, 2, 1, 'any']], second: 'edge', walls: 'aab', by: [['urn', 0.16], ['rubble', 0.08]] }],
      [["The Stalkers' Rotunda", "The Binders' Rotunda", 'The Lower Twilight', 'Hall of the Twilight'], { second: 'strip', walls: 'ab', by: [['candles', 0.12], ['urn', 0.08]] }],
    ],
  },
  auchenai: {
    code: 'auc', build: 'halls', pillars: 5, bits: [['bones', 0.03], ['rubble', 0.02]],
    plain: { second: 'spots', walls: 'aacb', by: [['urn', 0.08], ['bones', 0.06]] },
    rooms: [
      [['Halls of the Hereafters', 'The Upper Tombs', 'Crypt of Remembrances', 'Chamber of the Restful'], { set: [['sarc', 3, 4, 1, 2]], second: 'strip', walls: 'acc', by: [['candles', 0.12], ['bones', 0.12]] }],
      [['The Phasing Hall', 'The Fallen Stair', "Maladar's Rest"], { second: 'edge', walls: 'ab', by: [['candles', 0.16], ['urn', 0.08]] }],
    ],
  },
  sethekk: {
    code: 'sth', build: 'halls', pillars: 6, bits: [['bones', 0.02], ['rubble', 0.02]],
    plain: { second: 'spots', walls: 'aab', by: [['totem', 0.08], ['urn', 0.05]] },
    rooms: [
      [['Veil Sethek', 'The Broken Rotunda', "The Raven's Roost"], { set: [['nest', 5, 5, 2, 2], ['fire', 8, 8, 4, 0]], walls: 'aac', by: [['nest', 0.12], ['totem', 0.14]] }],
      [['Halls of the Silence', 'Halls of the Mourning'], { set: [['totem', 5, 5, 2, 2]], second: 'strip', walls: 'aab', by: [['totem', 0.12], ['urn', 0.1], ['nest', 0.06]] }],
      [["Syth's Circle", 'The Serpent Stair'], { second: 'edge', walls: 'ab', by: [['candles', 0.14], ['totem', 0.08]] }],
    ],
  },
  shadowlab: {
    code: 'shl', build: 'halls', pillars: 6, bits: [['bones', 0.025], ['rubble', 0.02]],
    plain: { second: 'spots', walls: 'aabc', by: [['banner', 0.06], ['brazier', 0.05]] },
    rooms: [
      [["The Acolytes' Vault", 'The Arcanum', "Vorpil's Dais", 'Sanctum of the Shadows'], { set: [['brazier', 6, 5, 2, 2]], second: 'strip', walls: 'aab', by: [['banner', 0.14], ['candles', 0.1]] }],
      [['The Refectories'], { set: [['table', 4, 3, 1, 1]], walls: 'aa', by: [['banner', 0.12], ['urn', 0.08]] }],
      [['The Rubble Hall', 'The Screaming Halls'], { set: [['rubble', 4, 4, 1, 1, 'any']], walls: 'acc', by: [['bones', 0.16], ['rubble', 0.12]] }],
    ],
  },
  // ---- the Caverns of Time ----
  oldhillsbrad: {
    code: 'ohb', build: 'rock', solid: ['rock_a', 'rock_c', 'rock_a', 'rock_b'], bare: true, bits: [['fern', 0.05], ['logs', 0.01]],
    plain: { by: [['fern', 0.12], ['logs', 0.03]] },
    rooms: [
      [['Durnhold Keep', 'The Armoury Court', "The Prisoners' Yard", 'Southshores'], { set: [['crates', 5, 5, 2, 2, 'any']], by: [['crates', 0.16], ['fence', 0.08]] }],
      [['Hillsbrad Field', 'The Mill Field', 'Tarren Mills'], { set: [['fence', 4, 5, 1, 2]], by: [['fence', 0.14], ['fern', 0.1]] }],
    ],
  },
  blackmorass: {
    code: 'bmo', build: 'rock', solid: ['rock_a', 'rock_c', 'rock_a', 'rock_b'], bare: true, bits: [['reeds', 0.07], ['fern', 0.05], ['roots', 0.02], ['log', 0.01]],
    plain: { by: [['reeds', 0.2], ['roots', 0.08], ['fern', 0.12]] },
    rooms: [[['The Second Rift', 'The Third Rift'], { set: [['rift', 9, 9, 4, 4, 'any']], by: [['reeds', 0.15], ['roots', 0.08]] }],
      [['The Reed Isle', 'The Lily Water', 'The Far Banks', 'The Sunken Loop'], { set: [['reeds', 2, 3, 1, 1, 'any']], by: [['reeds', 0.35], ['log', 0.06]] }]],
  },
  // ---- Tempest Keep ----
  mechanar: {
    code: 'mec', build: 'halls', pillars: 6, bits: [['gears', 0.015]],
    plain: { second: 'spots', walls: 'aabc', by: [['cubes', 0.06], ['crystal', 0.04]] },
    rooms: [
      [['The West Forge', 'The East Forge', 'The Gear Works', 'The Assembly Pits'], { set: [['bench', 5, 4, 1, 2]], walls: 'aac', by: [['gears', 0.14], ['cubes', 0.1], ['bench', 0.06]] }],
      [['The Loading Floor'], { set: [['cubes', 4, 4, 1, 2, 'any']], walls: 'aac', by: [['cubes', 0.25]] }],
      [["Sepethrea's Study", 'The Long Gantry', "The Calculator's Bridge"], { second: 'strip', walls: 'aab', by: [['crystal', 0.14]] }],
    ],
  },
  botanica: {
    code: 'bot', build: 'halls', pillars: 6, bits: [['fern', 0.03]],
    plain: { second: 'spots', walls: 'aabc', by: [['planter', 0.1], ['fern', 0.05]] },
    rooms: [
      [['The Glass Porch', 'The Potting Walk', "The Peacekeepers' Court", "Sarannas's Post"], { set: [['tree', 5, 5, 2, 2]], second: 'strip', walls: 'aab', by: [['planter', 0.16]] }],
      [['The Seed Hall', 'The Nursery Stair', 'The Splicing Room'], { set: [['planter', 4, 4, 1, 2]], walls: 'aac', by: [['pods', 0.16], ['planter', 0.08]] }],
      [['The Nethervine Bower', "Thorngrinn's Bed", "Laj's Basin", 'The Arboretum'], { set: [['fern', 3, 3, 1, 1, 'any'], ['bloom', 4, 4, 2, 3, 'any']], walls: 'aab', by: [['bloom', 0.16], ['fern', 0.2], ['tree', 0.06]] }],
    ],
  },
  arcatraz: {
    code: 'arc', build: 'halls', pillars: 6, bits: [['rubble', 0.02], ['chains', 0.02]],
    plain: { second: 'spots', walls: 'aabc', by: [['crystal', 0.05], ['chains', 0.05]] },
    rooms: [
      [['Stasis Block Trione', 'Stasis Block Maximum', 'The Containment Hall', "The Watchers' Curl"], { set: [['pod', 4, 4, 1, 2]], second: 'edge', walls: 'aac', by: [['pod', 0.14], ['chains', 0.08]] }],
      [["The Butcher's Block", 'The Empty Cells'], { set: [['bones', 5, 4, 2, 1, 'any']], walls: 'cca', by: [['rubble', 0.14], ['chains', 0.12]] }],
      [['The Lock Chamber', 'The Containment Heart', "The Sentinels' Lock"], { second: 'strip', walls: 'aab', by: [['crystal', 0.16]] }],
    ],
  },
  // ---- Quel'Danas ----
  magisters: {
    code: 'mgt', build: 'halls', pillars: 6, bits: [],
    plain: { second: 'strip', walls: 'aabc', by: [['urn', 0.06], ['planter', 0.06]] },
    rooms: [
      [['Halls of the Theory', 'The Lower Library'], { set: [['desk', 5, 4, 2, 1]], second: 'edge', walls: 'aac', by: [['shelf', 0.3]] }],
      [['The Observing Balcony', 'The Solar Vigils', 'The Upper Walk', 'The Terrace Door'], { set: [['bench', 5, 5, 2, 2]], second: 'strip', walls: 'aac', by: [['planter', 0.16]] }],
      [["Selin's Font", 'The Assembly Chambers', 'The Vexed Vault'], { second: 'edge', walls: 'aab', by: [['crystal', 0.16], ['urn', 0.08]] }],
      [['The Sunblade Court', 'Observation Ground', "Delrissa's Garden", "The Tormentors' Lawn"], { set: [['planter', 4, 4, 2, 2]], second: 'edge', walls: 'abc', by: [['planter', 0.2], ['bench', 0.08]] }],
      [["The Grand Magister's Asylum"], { second: 'strip', walls: 'bbc', by: [['urn', 0.12], ['planter', 0.1]] }],
    ],
  },
  // ---- Outland's raids ----
  karazhan: {
    code: 'kz', build: 'halls', pillars: 6, bits: [['web', 0.003]],
    plain: { second: 'strip', walls: 'abac', by: [['bust', 0.07], ['chairs', 0.04]] },
    rooms: [
      [['The Grand Ballrooms'], { second: 'edge', walls: 'aab', by: [['bust', 0.14], ['chairs', 0.08]] }],
      [['The Banqueting Hall', "Moroess's Table"], { set: [['feast', 5, 5, 1, 2]], second: 'edge', walls: 'ab', by: [['bust', 0.1]] }],
      [["The Servant's Quarters", 'The Scullery', 'The Guardhouses'], { set: [['web', 5, 5, 1, 1, 'any']], walls: 'bbc', by: [['web', 0.14], ['barrel', 0.14]] }],
      [['The Livery Stable'], { set: [['hay', 4, 4, 1, 1, 'any']], walls: 'b', by: [['hay', 0.22], ['barrel', 0.1]] }],
      [['The Guest Chamber', "The Maiden's Rest"], { second: 'strip', walls: 'aac', by: [['bust', 0.18], ['chairs', 0.05]] }],
      [['The Opera Halls'], { set: [['pew', 3, 3, 1, 2]], second: 'strip', walls: 'ab', by: [['chairs', 0.08]] }],
      [['Behind the Curtain', 'The Balconies'], { set: [['pew', 4, 4, 1, 2]], walls: 'bb', by: [['barrel', 0.16], ['chairs', 0.08]] }],
      [['The Broken Stairs', "The Master's Terraces"], { walls: 'ba', by: [['shard', 0.08], ['barrel', 0.05]] }],
      [['The Menageries'], { second: 'edge', walls: 'ac', by: [['orb', 0.16], ['crystal', 0.08]] }],
      [["The Guardian's Libraries", 'The Study of Arann', 'The Repositories'], { set: [['books', 4, 4, 1, 2]], second: 'strip', walls: 'c', by: [['books', 0.2], ['orb', 0.06]] }],
      [['The Celestial Watches', "Medivhe's Chambers"], { second: 'edge', walls: 'ac', by: [['orb', 0.14], ['books', 0.08]] }],
      [["The Gamesman's Halls"], { second: 'edge', walls: 'ab', by: [['bust', 0.18]] }],
      [['The Netherspace'], { set: [['shard', 4, 4, 1, 1, 'any']], second: 'spots', walls: 'ba', by: [['crystal', 0.14], ['shard', 0.18]] }],
    ],
  },
  gruulslair: {
    code: 'grl', build: 'halls', pillars: 7, bits: [['bones', 0.012]],
    plain: { second: 'spots', walls: 'abab', by: [['thorns', 0.16], ['bones', 0.08]] },
    rooms: [
      [["The Doormen's Camp", "The Priests' Hearth"], { set: [['spit', 5, 5, 1, 1, 'any']], walls: 'abc', by: [['crates', 0.16], ['bones', 0.08]] }],
      [["High King's Court"], { second: 'spots', walls: 'cab', by: [['thorns', 0.12], ['crates', 0.08]] }],
      [["The Dragon's Spire", 'The Long Climb', 'The Boulder Walk', 'The Lower Climb', "The Dragonkiller's Den"], { set: [['rib', 5, 5, 1, 1, 'any']], second: 'spots', walls: 'ab', by: [['thorns', 0.2], ['bones', 0.12]] }],
    ],
  },
  magtheridonslair: {
    code: 'mag', build: 'halls', pillars: 6, bits: [['chain', 0.006]],
    plain: { second: 'strip', walls: 'abac', by: [['spikes', 0.1], ['chain', 0.05]] },
    rooms: [
      [['The Upper Gate', 'The Long Stair', 'The Lower Landing', 'The West Walk', 'The East Walk'], { second: 'strip', walls: 'ac', by: [['spikes', 0.12], ['crate', 0.06]] }],
      [['The Blood Press'], { set: [['pool', 4, 4, 1, 1, 'any']], second: 'spots', walls: 'ab', by: [['crate', 0.16], ['cage', 0.1]] }],
      [['The Warding Cubes'], { second: 'edge', walls: 'ab', by: [['cage', 0.14], ['chain', 0.1]] }],
      [["The Pit Lord's Cell"], { second: 'edge', walls: 'abb', by: [['spikes', 0.12], ['chain', 0.12]] }],
    ],
  },
  serpentshrine: {
    code: 'ssc', build: 'halls', pillars: 7, bits: [['shroom', 0.008], ['coral', 0.006]],
    plain: { second: 'strip', walls: 'abac', by: [['coral', 0.12], ['urn', 0.05]] },
    rooms: [
      [['The Pumping Deck'], { set: [['pump', 5, 5, 1, 1, 'any']], second: 'edge', walls: 'ab', by: [['pump', 0.08], ['net', 0.1]] }],
      [['The Purifying Pools'], { set: [['shroom', 4, 4, 1, 1, 'any']], second: 'spots', walls: 'ba', by: [['shroom', 0.24], ['coral', 0.1]] }],
      [['The South Platforms', 'The North Platforms', 'The Drowned Rail'], { second: 'spots', walls: 'aab', by: [['fish', 0.14], ['net', 0.1]] }],
      [['The West Platform', 'The East Platform'], { second: 'edge', walls: 'ac', by: [['urn', 0.16], ['coral', 0.1]] }],
      [['The Broken Bridge', "The Lurker's Pool"], { walls: 'bab', by: [['coral', 0.2], ['fish', 0.12]] }],
      [["The Blind Man's Cell"], { second: 'edge', walls: 'cb', by: [['cage', 0.16], ['urn', 0.06]] }],
      [["The Tidelord's Hall", 'Coilfang Throne'], { second: 'strip', walls: 'acc', by: [['urn', 0.18], ['coral', 0.08]] }],
      [["Tidewalker's Tunnels"], { set: [['fish', 4, 4, 1, 1, 'any']], walls: 'bb', by: [['net', 0.18], ['fish', 0.14]] }],
      [['The Broken Console'], { set: [['pump', 5, 5, 1, 1, 'any']], second: 'spots', walls: 'ab', by: [['cage', 0.12], ['shroom', 0.1]] }],
    ],
  },
  tempestkeep: {
    code: 'tk', build: 'halls', pillars: 7, bits: [['crystal', 0.004]],
    plain: { second: 'strip', walls: 'abac', by: [['brazier', 0.06], ['drape', 0.08]] },
    rooms: [
      [["The Eye's Approach", 'The West Bridge', 'The East Bridge'], { second: 'strip', walls: 'aab', by: [['brazier', 0.12], ['drape', 0.1]] }],
      [['The Phoenix Halls'], { set: [['brazier', 6, 6, 1, 1, 'any']], second: 'edge', walls: 'ab', by: [['brazier', 0.16], ['drape', 0.1]] }],
      [['The Crucibles', "The Mechanics' Bay"], { set: [['parts', 4, 5, 1, 1, 'any']], second: 'spots', walls: 'bab', by: [['parts', 0.2], ['crystal', 0.08]] }],
      [['The Solariums', 'The Star Gallery'], { set: [['globe', 5, 5, 1, 1, 'any']], second: 'edge', walls: 'ac', by: [['globe', 0.12], ['books', 0.16]] }],
      [['The Tempest Bridges'], { second: 'strip', walls: 'ca', by: [['crystal', 0.14], ['drape', 0.12]] }],
    ],
  },
  hyjalsummit: {
    code: 'hyj', build: 'rock', solid: ['rock_a', 'rock_c', 'rock_a', 'rock_b'], bare: true, bits: [['fern', 0.05], ['grave', 0.004]],
    plain: { by: [['fern', 0.14], ['stakes', 0.04]] },
    rooms: [
      [['The Alliance Bases'], { set: [['crates', 5, 5, 2, 2, 'any']], by: [['crates', 0.16], ['stakes', 0.12]] }],
      [['The Broken Wall', 'The Last Barricade'], { set: [['stakes', 4, 5, 1, 2]], by: [['stakes', 0.18], ['grave', 0.08], ['fel', 0.04]] }],
      [['The Horde Gate', 'The Horde Encampments', 'The Watchtowers'], { set: [['spikes', 5, 5, 1, 1, 'any']], by: [['spikes', 0.18], ['crates', 0.1], ['fel', 0.04]] }],
      [['The Crossways', 'The Snowmelt'], { set: [['fel', 6, 6, 1, 1, 'any']], by: [['grave', 0.12], ['fel', 0.08], ['fern', 0.1]] }],
      [['The Lower Pool', "The Elves' Village"], { by: [['fern', 0.24], ['wisp', 0.06]] }],
      [['Nordrassill'], { set: [['wisp', 6, 6, 2, 2, 'any']], by: [['wisp', 0.14], ['fern', 0.16], ['fel', 0.04]] }],
    ],
  },
  blacktemple: {
    code: 'bt', build: 'halls', pillars: 7, bits: [['bones', 0.004]],
    plain: { second: 'strip', walls: 'abac', by: [['urn', 0.06], ['bones', 0.05]] },
    rooms: [
      [["Karabor's Sewers", 'The Drowned Cistern', "The Warlord's Pools"], { set: [['pipe', 5, 5, 1, 1, 'any']], second: 'edge', walls: 'ac', by: [['pipe', 0.16], ['bones', 0.06]] }],
      [['The Training Grounds'], { set: [['dummy', 4, 4, 1, 1, 'any']], second: 'edge', walls: 'cca', by: [['dummy', 0.1], ['rack', 0.14], ['anvil', 0.08]] }],
      [['The Dragonmaw Pens'], { set: [['cage', 5, 5, 1, 1, 'any']], walls: 'ca', by: [['cage', 0.16], ['bones', 0.12]] }],
      [['The Sanctuary of Shades', 'The Refectories'], { second: 'spots', walls: 'ab', by: [['crystal', 0.12], ['urn', 0.1]] }],
      [["Gorefiend's Vigils", 'The Shrine of Lost Soul'], { set: [['soul', 5, 5, 1, 1, 'any']], second: 'spots', walls: 'ac', by: [['soul', 0.14], ['bones', 0.12]] }],
      [['The Halls of Anguishes'], { second: 'strip', walls: 'cac', by: [['rack', 0.16], ['cage', 0.1], ['bones', 0.1]] }],
      [['The Den of Mortal Delight'], { set: [['cushion', 5, 5, 1, 1, 'any']], second: 'strip', walls: 'bb', by: [['drape', 0.2], ['cushion', 0.12], ['urn', 0.08]] }],
      [['The Grand Promenades', 'The Chamber of Commands'], { second: 'strip', walls: 'bab', by: [['drape', 0.12], ['urn', 0.1], ['crystal', 0.06]] }],
      [['The Temple Summits'], { second: 'edge', walls: 'ac', by: [['bones', 0.08], ['soul', 0.05]] }],
    ],
  },
  zulaman: {
    code: 'za', build: 'blocks', solid: ['block', 'block_c', 'block_b', 'block_c'], bits: [['fern', 0.05], ['pine', 0.012], ['stele', 0.005]],
    plain: { by: [['fern', 0.16], ['pine', 0.12], ['stele', 0.05]] },
    rooms: [
      [['The Amani Gates', "The Warlord's Yard"], { set: [['bowl', 5, 5, 2, 2, 'any']], by: [['pikes', 0.12], ['drums', 0.1], ['pine', 0.1], ['urns', 0.08]] }],
      [["The Eagle's Stair", "Akil'zonn's Platform"], { second: 'all', by: [['urns', 0.1], ['stele', 0.08], ['pine', 0.12]] }],
      [["Nalorrak's Temple"], { set: [['bones', 5, 5, 2, 2, 'any']], by: [['bones', 0.16], ['mat', 0.08], ['pine', 0.1]] }],
      [['The Drowned Temples', 'The Round Bridge'], { second: 'all', by: [['fern', 0.2], ['stele', 0.1], ['bowl', 0.05]] }],
      [["Jan'allai's Hatchery"], { set: [['eggs', 5, 5, 1, 1, 'any']], second: 'strip', by: [['eggs', 0.28], ['bowl', 0.06]] }],
      [["Halazzii's Hall", 'The Lynx Runs'], { by: [['plum', 0.12], ['fern', 0.2], ['bones', 0.1]] }],
      [["The Hex Lord's Halls"], { set: [['bowl', 5, 5, 2, 2, 'any']], second: 'all', by: [['drums', 0.12], ['pikes', 0.12], ['urns', 0.12]] }],
      [["Zul'jinn's Court"], { set: [['mat', 6, 6, 2, 2, 'any']], second: 'all', by: [['pikes', 0.14], ['drums', 0.12], ['bowl', 0.08]] }],
    ],
  },
  sunwell: {
    code: 'sw', build: 'halls', pillars: 7, bits: [],
    plain: { second: 'strip', walls: 'aabac', by: [['planter', 0.08], ['poplar', 0.06], ['basin', 0.05]] },
    rooms: [
      [['Apex Points', 'The Dawn Watch', 'The Dusk Watch', 'The Eastern Round'], { second: 'strip', walls: 'abac', by: [['poplar', 0.12], ['basin', 0.1], ['planter', 0.1]] }],
      [['Parhelion Plazas', 'Terrace of the Suns', "The Hounds' Garden", "The Protectors' Round"], { set: [['planter', 5, 5, 1, 2]], walls: 'abc', by: [['goldtree', 0.1], ['winetree', 0.08], ['basin', 0.1], ['poplar', 0.1]] }],
      [['The Spectral Realms'], { second: 'all', set: [['void', 5, 5, 1, 1, 'any']], walls: 'eed', by: [['void', 0.16], ['urn', 0.06]] }],
      [['The Broken Walk', 'The Den of Iniquities'], { set: [['felorb', 5, 5, 1, 1, 'any']], walls: 'aab', by: [['felorb', 0.12], ['wreck', 0.1]] }],
      [['The Dead Scars'], { set: [['burnt', 5, 5, 1, 1, 'any']], walls: 'aa', by: [['burnt', 0.14], ['embers', 0.16], ['wreck', 0.1]] }],
      [["The Witch's Sanctums"], { second: 'all', walls: 'dfe', by: [['urn', 0.14], ['shard', 0.08]] }],
      [['The Shrine of the Eclipses', 'The Shadowsword Galleries', 'The Last Door'], { walls: 'dfde', second: 'all', by: [['void', 0.08], ['shard', 0.1], ['urn', 0.08]] }],
      [['The Sanguine Chambers'], { second: 'all', set: [['shard', 4, 4, 1, 1, 'any']], walls: 'fdf', by: [['shard', 0.2]] }],
      [['The Sunwell'], { second: 'all', walls: 'dfe', by: [['urn', 0.1]] }],
    ],
  },
};
