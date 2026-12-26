// Outland's dungeons, furnished room by room (dungeons.ts says what each word means; models: scripts/blender/dg_outland.py;
// the rooms: scripts/wow-maps/outland/dungeons.txt).
import type { Dress } from './dungeons';
import type { ZoneId } from './maps';

export const OUT_DRESS: Partial<Record<ZoneId, Dress>> = {
  // ---- Hellfire Citadel ----
  ramparts: {
    code: 'hfr', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.008], ['pikes', 0.01]],
    plain: { walls: 'aaabc', by: [['crates', 0.05], ['pikes', 0.05]] },
    rooms: [
      [['The Rampart Yard', 'The West Parapet', 'The Spiral Tower'], { set: [['tent', 5, 5, 1, 1, 'any'], ['fire', 5, 5, 3, 3]], second: 'spots', walls: 'aab', by: [['rack', 0.12], ['crates', 0.1]] }],
      [['The Warhound Pens', 'The Hound Runs', "The Beastmaster's Yard"], { set: [['bones', 4, 4, 1, 2, 'any']], walls: 'aacc', by: [['bones', 0.08], ['pikes', 0.1]] }],
      [["Omor's Platform", "The Herald's Perch", 'The Broken Gallery'], { second: 'edge', walls: 'bba', by: [['pikes', 0.16], ['bones', 0.08]] }],
    ],
    own: {
      'The Rampart Yard': 'awnpair awnred*2 clawfire*2 baskets barrelsup hornpost*2', 'The Broken Gallery': 'wreckwall*2 slagheap fallen chainring firebowls',
      'The West Parapet': 'awnred ballista*2 mess barrelsup wingbanner!*2 clawfire', 'The Spiral Tower': 'chainring hooklift arms! baskets awnred mess', 'The Warhound Pens': 'wolfden*3 slagheap baskets hornpost',
      'The Hound Runs': 'wolfden*2 tuskrow*2 fallen firebowls', "The Beastmaster's Yard": 'wolfden tuskrow*2 mess clawfire*2 hooklift', "Omor's Platform": 'clawfire*2 tuskrow*2 chainring*2 fallen',
      "The Herald's Perch": 'wreckwall ballista fallen*2 clawfire*2 wingbanner!*2',
    },
  },
  bloodfurnace: {
    code: 'bfu', build: 'halls', flags: true, pillars: 5, bits: [['bones', 0.006]],
    plain: { walls: 'aabc', by: [['brazier', 0.06], ['pipes', 0.08], ['crates', 0.05]] },
    rooms: [
      [["The Maker's Cells", 'The Guard Post', 'The Bent Passage'], { set: [['table', 4, 3, 1, 1], ['vat', 5, 4, 3, 2]], second: 'all', walls: 'accb', by: [['vat', 0.12], ['pipes', 0.12]] }],
      [['The Prison Block', 'The Spillway'], { set: [['slime', 4, 3, 2, 1, 'any']], walls: 'cca', by: [['bones', 0.16]] }],
      [["Broggok's Pit"], { set: [['vat', 4, 4, 1, 2]], second: 'all', walls: 'ac', by: [['pipes', 0.2], ['brazier', 0.08]] }],
      [['The Legion Gate', 'The Summoning Step', "Keli'dan's Ring"], { second: 'edge', walls: 'bba', by: [['brazier', 0.12], ['pikes', 0.06]] }],
      [['The Furnace Foot', 'The Long Stair', 'The Stairhead'], { walls: 'aab', by: [['brazier', 0.12], ['rack', 0.08]] }],
    ],
    own: {
      'The Furnace Foot': 'hornpost*2 redfire*2 felglass machine!', 'The Long Stair': 'redfire*2 ribcol grate heads', 'The Stairhead': 'magfire*2 hornpost pumps! felglass*2',
      'The Guard Post': 'magfire felbarrel*2 console! cagepair heads', "The Maker's Cells": 'surgery*2 tubes! fellamp*2 felspill machine! blooddrip', 'The Bent Passage': 'fellamp*2 felspill tubes! felbarrel ribcol',
      'The Prison Block': 'cagepair*2 shackled!*2 magfire*2 grate heads', "Broggok's Pit": 'fellamp*3 felspill*3 pumps!*2 redfire*2', 'The Spillway': 'felspill*2 grate*2 felbarrel machine!',
      'The Summoning Step': 'magfire*2 ribcol*2 felglass*2 blooddrip', 'The Legion Gate': 'magfire*2 hornpost*2 ribcol grate', "Keli'dan's Ring": 'magfire*3 hornpost*2 cagepair*2 blooddrip',
    },
  },
  shatteredhalls: {
    code: 'shh', build: 'halls', flags: true, pillars: 5, bits: [['bones', 0.008]],
    plain: { walls: 'aabc', by: [['crates', 0.05], ['brazier', 0.05]] },
    rooms: [
      [['Halls of the Fathers', "The Acolytes' Hall", "Throne of the Damned", "The Warchief's Walk", 'Hall of the Blades'], { walls: 'aab', by: [['brazier', 0.12], ['pikes', 0.08]] }],
      [['The Sparring Hall', 'The North Pit', 'The South Pit'], { set: [['dummy', 4, 4, 1, 2]], walls: 'aab', by: [['rack', 0.22]] }],
      [["The Scouts' Room", "Porung's Post", 'Gauntlet of Flames'], { set: [['rack', 5, 4, 1, 1]], walls: 'aac', by: [['crates', 0.16], ['rack', 0.1]] }],
      [["The Warbringer's Ring", 'The Hound Walk'], { second: 'edge', walls: 'aabc', by: [['pikes', 0.16], ['bones', 0.08]] }],
      [['The Sewers', 'The First Niche', 'The Second Niche', 'The Third Niche'], { walls: 'c', by: [['bones', 0.16]] }],
    ],
    own: {
      'Halls of the Fathers': 'moltenrun*2 hornpost*2 warcloth!*2 clawfire', 'The Third Niche': 'chainpile bloodpit', 'The Second Niche': 'cagedpair felorc', 'The First Niche': 'shelves! chainpile',
      "The Acolytes' Hall": 'feast bunks shelves! clawfire*2 standards', 'Throne of the Damned': 'warcloth!*2 clawfire*2 moltenrun*2 drums', 'The Sewers': 'bloodpit slabdown chainpile*2 cagedpair',
      "The Scouts' Room": 'bunks*2 archer*2 arms! feast shelves!', 'Gauntlet of Flames': 'moltenrun*2 archer slabdown clawfire*2 felorc', "Porung's Post": 'standards archer arms! clawfire meatspit',
      'The Sparring Hall': 'arms!*2 archer blades_bit drums', 'The North Pit': 'arms! anvil forge blades_bit meatspit', 'The South Pit': 'archer arms! blades_bit felorc cagedpair',
      'The Hound Walk': 'cagedpair*2 meatspit chainpile hornpost', "The Warbringer's Ring": 'clawfire*2 standards*2 drums felorc blades_bit', "The Warchief's Walk": 'moltenrun*2 hornpost*2 warcloth!*2 slabdown',
      'Hall of the Blades': 'clawfire*2 warcloth!*2 moltenrun blades_bit*2 drums',
    },
  },
  // ---- Coilfang ----
  slavepens: {
    code: 'spn', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b', 'rock_c'], bits: [['weed', 0.05], ['stalag', 0.03], ['shrooms', 0.02]],
    plain: { by: [['shrooms', 0.14], ['weed', 0.12], ['lamp', 0.05]] },
    rooms: [
      [['The Crystal Cave', 'The Glowing Pool', "Rokmar's Cleft", "Quagmirran's Pool"], { set: [['shrooms', 4, 4, 1, 1, 'any']], by: [['coral', 0.2], ['shrooms', 0.16]] }],
      [['The First Pens', 'The Waste Pens', 'The Far Pens', 'The Last Pens'], { set: [['stalag', 5, 5, 2, 2, 'any']], by: [['weed', 0.2], ['lamp', 0.08], ['shrooms', 0.06]] }],
    ],
    own: {
      'The Dripping Way': 'dripfall! kelp*2 shelllamp stalags', 'Bogstrok Shallows': 'pearls*2 kelp*2 bluecaps pipelow', 'The First Pens': 'slavecage*2 slavebeds shelllamp*2 overseer',
      "The Overseers' Turn": 'overseer finbanner*2 shelllamp gangway', 'The Crystal Cave': 'icestone*2 stalags*2 mossrock', 'The Mud Flats': 'kelp*2 capgiant pipelow mossrock pearls',
      'The Waste Pens': 'slavecage tools slavebeds*2 shelllamp', "The Slavehandlers' Post": 'finbanner*2 overseer slavecage gangway shelllamp', "Mennu's Pump": 'pipetree*2 pipelow hexstand*2 shelllamp',
      'The Pumping Bridge': 'gangway*2 pipetree finbanner*2 shelllamp', 'The Lower Works': 'pipetree*2 pipelow*2 tools finbanner', "Rokmar's Cleft": 'pearls*2 kelp*2 dripfall! stalags',
      'The Far Pens': 'slavecage*2 slavebeds tools capgiant', 'The Glowing Pool': 'bluecaps kelp', "Skar'this's Watch": 'icestone finbanner*2 shelllamp*2 pearls',
      'The Last Pens': 'slavecage slavebeds*2 hexstand shelllamp', "Quagmirran's Pool": 'capgiant*2 bluecaps dripfall! mossrock kelp*2',
    },
  },
  underbog: {
    code: 'ubg', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_c', 'rock_a'], bits: [['weed', 0.03], ['thicket', 0.035], ['pods', 0.02]],
    plain: { by: [['thicket', 0.25], ['shrooms', 0.12]] },
    rooms: [
      [['The Lurking Ground', "Hungarfen's Glade", 'The Raised Bank', "The Bog Lord's Crossing", 'The Shaded Dell'], { set: [['shrooms', 3, 3, 1, 1, 'any']], by: [['thicket', 0.25], ['shrooms', 0.18]] }],
      [['The Lykul Nests', "The Stalker's Pool", "The Stalker's Brood", 'The Ray Pools'], { set: [['pods', 3, 3, 1, 1, 'any']], by: [['pods', 0.16], ['thicket', 0.2]] }],
      [["Ghaz'an's Cistern", 'The Curving Stair', 'The Wrathfin Gate'], { by: [['coral', 0.25], ['weed', 0.12]] }],
    ],
    own: {
      'The Bat Roost': 'coil spores hanging pinkbush', 'The Lurking Ground': 'bigcaps*2 smallcaps rootspan sporesred', 'The Hanging Gardens': 'hanging*2 pinkbush*2 shelllamp coil',
      'The Shaded Dell': 'spores*2 bogmound smallcaps rootspan', 'The South Grotto': 'coilglow bogmound sporesred kelp', "Hungarfen's Glade": 'bigcaps*3 smallcaps*2 coilglow spores',
      'The Island': 'kelp raybones spores shelllamp', 'The Raised Bank': 'rootspan bogmound*2 pinkbush sporesred coil', 'The Wrathfin Gate': 'finbanner*2 shelllamp*2 pipetree gangway kelp',
      'The Curving Stair': 'pipetree*2 filigree finbanner shelllamp', "Ghaz'an's Cistern": 'pipetree filigree', 'The Ray Pools': 'eggs_bit raybones kelp*2 coil', 'The Lykul Nests': 'lykulhut*4 smallcaps*2 spores',
      "Musel'ek's Rest": 'lykulhut bogmound coilglow pinkbush raybones', "The Bog Lord's Crossing": 'gangway bogmound*2 spores*2 pinkbush shelllamp', "The Stalker's Brood": 'eggs_bit*3 coil*2 raybones',
      "The Stalker's Pool": 'coilglow*2 coil eggs_bit sporesred spores kelp',
    },
  },
  steamvault: {
    code: 'stv', build: 'halls', flags: true, pillars: 6, bits: [['coral', 0.01]],
    plain: { walls: 'aabc', by: [['valve', 0.06], ['barrels', 0.05], ['coral', 0.05]] },
    rooms: [
      [['The Condenser Hall', 'The North Works', 'The Steam Pits', 'The Main Reservoir', 'The Outflow'], { set: [['valve', 5, 5, 2, 2]], second: 'edge', walls: 'acc', by: [['tank', 0.12], ['valve', 0.1]] }],
      [["Steamrigger's Shop", 'The Leper Workshop', 'The Dreghood Quarter'], { set: [['gears', 4, 4, 1, 2, 'any'], ['barrels', 5, 5, 3, 1, 'any']], walls: 'aac', by: [['gears', 0.16], ['barrels', 0.12]] }],
      [["Thespia's Font", "Kalithresh's Hall", 'The East Gantry'], { walls: 'ab', by: [['coral', 0.2]] }],
      [['The Distillery'], { set: [['tank', 4, 4, 2, 2]], second: 'all', walls: 'bcc', by: [['tank', 0.16], ['valve', 0.12]] }],
    ],
    own: {
      'The Condenser Hall': 'dome boiler*2 pipetree shelllamp*2 gangway', 'The North Works': 'pressurerow! pipelow dome steamvent*2 finbanner', 'The Steam Pits': 'steamvent*4 boiler pipetree shelllamp',
      "Thespia's Font": 'finbanner*2 shelllamp*2 slimefall! kelp*2 bogmoss*2', 'The East Gantry': 'gangway pipelow shelllamp blueport!', 'The Dreghood Quarter': 'prison*2 bogmoss kelp shelllamp',
      'The Leper Workshop': 'spanner robot gears_bit!*2 boiler pressurerow!', "Steamrigger's Shop": 'spanner*2 robot*2 gears_bit! console! dome', 'The Outflow': 'slimefall! pipetree bogmoss*2 kelp',
      'The Distillery': 'tankbroken boiler*2 pressurerow!*2 pipelow steamvent', "Kalithresh's Hall": 'finbanner*4 shelllamp*2 blueport!*2 tankbroken*2',
    },
  },
  // ---- Auchindoun ----
  manatombs: {
    code: 'mnt', build: 'halls', flags: true, pillars: 6, bits: [['rubble', 0.02]],
    plain: { walls: 'aabc', by: [['urn', 0.08], ['waymark', 0.06]] },
    rooms: [
      [['The Ravaged Crypts', 'The Drained Bier', "The Leeches' Alcove"], { set: [['sarc', 4, 4, 2, 2]], walls: 'aac', by: [['urn', 0.14], ['bones', 0.1]] }],
      [["The Smugglers' Crypt", 'The Crescent Hall'], { set: [['urn', 5, 5, 2, 1, 'any']], second: 'edge', walls: 'aab', by: [['urn', 0.16], ['rubble', 0.08]] }],
      [["The Stalkers' Rotunda", "The Binders' Rotunda", 'The Lower Twilight', 'Hall of Twilight'], { walls: 'ab', by: [['candles', 0.1], ['waymark', 0.1]] }],
    ],
    own: {
      'The Ravaged Crypts': 'bier*2 stolenbier rootweb!*2 clawfire*2 etherlamp', "The Smugglers' Crypt": 'ethercrates*3 tent etherlamp*2 relics siphon', "The Leeches' Alcove": 'rootrun*2 bonedrift bier swirl',
      'The Crescent Hall': 'clawfire*2 elder!*2 etherlamp*2 ethercrates slabdown', 'The Drained Bier': 'stolenbier siphon rootweb! bonedrift', "Tavarok's Vault": 'manacrystal*3 rootrun bonedrift slabdown*2',
      "The Stalkers' Rotunda": 'carved etherlamp*2 clawfire*2 ethercrates', "The Binders' Rotunda": 'carved siphon*2 etherlamp*2 swirl*2', 'The Lower Twilight': 'tombgate! elder!*2 clawfire*2 tent ethercrates',
      'Hall of Twilight': 'etherlamp*4 archring! ethercrates*2 clawfire*2 relics',
    },
  },
  auchenai: {
    code: 'auc', build: 'halls', flags: true, pillars: 5, bits: [['rubble', 0.012]],
    plain: { walls: 'aacb', by: [['heaps', 0.14], ['waymark', 0.07]] },
    rooms: [
      [['Halls of the Hereafter', 'The Upper Tombs', 'Crypt of Remembrance', 'Chamber of the Rested'], { set: [['sarc', 3, 4, 1, 2]], walls: 'acc', by: [['heaps', 0.24], ['candles', 0.08]] }],
      [['The Phasing Hall', 'The Fallen Stair', "Maladaar's Rest"], { second: 'edge', walls: 'ab', by: [['heaps', 0.12], ['waymark', 0.12], ['candles', 0.08]] }],
    ],
    own: {
      'Halls of the Hereafter': 'clawfire*2 bier*3 elder!*2 rootweb!*2 tombwall!', 'The Upper Tombs': 'coffinstand!*2 bonedrift*2 bier rootrun clawfire', 'The Fallen Stair': 'slabdown*2 rootweb! bonedrift',
      'The Phasing Hall': 'soulwell ghostlamp*2 obelisk*2 clawfire', 'The Bridge Head': 'redfire*2 redbanner deadpriests draenei!', 'Bridge of Souls': 'redfire*2 redtomb*2 ghostlamp',
      "Shirrak's Watch": 'redfire*2 bonedrift*2 candlebank! deadpriests redtomb', 'Chamber of the Rested': 'redtomb*3 tombwall!*2 candlebank! ghostlamp incense',
      'Crypt of Remembrance': 'draenei!*2 redtomb incense*2 candlebank! redbanner*2', "Maladaar's Rest": 'redfire*2 redbanner*2 redtomb*2 soulwell deadpriests obelisk*2',
    },
  },
  sethekk: {
    code: 'sth', build: 'halls', flags: true, pillars: 6, bits: [['rubble', 0.012]],
    plain: { walls: 'aab', by: [['cloth', 0.08], ['totem', 0.06]] },
    rooms: [
      [['Veil Sethekk', 'The Broken Rotunda', "The Raven's Roost"], { set: [['nest', 5, 5, 2, 2], ['talonlamp', 8, 8, 4, 0]], walls: 'aac', by: [['nest', 0.12], ['totem', 0.14]] }],
      [['Halls of Silence', 'Halls of Mourning'], { set: [['totem', 5, 5, 2, 2]], walls: 'aab', by: [['cloth', 0.14], ['totem', 0.08], ['nest', 0.06]] }],
      [["Syth's Circle", 'The Serpent Stair'], { second: 'edge', walls: 'ab', by: [['candles', 0.14], ['totem', 0.08]] }],
    ],
    own: {
      'Veil Sethekk': 'broodnest*2 talonpair roostpoles feathertotem cookfire', 'The Broken Rotunda': 'talonlamp*2 slabdown*2 ravenstat! looted', "Syth's Circle": 'runecircle talonlamp*2 feathertotem scrolls',
      'The Serpent Stair': 'twigcage*2 talonlamp rootweb! cages', 'Halls of Silence': 'talonpair*2 bier rootweb!*2 elder! twigcage', "The Raven's Roost": 'broodnest*3 roostpoles*2 ravenstat! bonedrift',
      'Halls of Mourning': 'talonpair*2 ravenstat!*2 looted*2 scrolls elder! rootrun',
    },
  },
  shadowlab: {
    code: 'shl', build: 'halls', flags: true, pillars: 6, bits: [['rubble', 0.012]],
    plain: { walls: 'aabc', by: [['banner', 0.1], ['brazier', 0.05]] },
    rooms: [
      [["The Acolytes' Vault", 'The Arcanum', "Vorpil's Dais", 'Sanctum of Shadows'], { set: [['brazier', 6, 5, 2, 2]], walls: 'aab', by: [['banner', 0.14], ['candles', 0.1]] }],
      [['The Refectory'], { set: [['table', 4, 3, 1, 1]], walls: 'aa', by: [['banner', 0.12], ['urn', 0.08]] }],
      [['The Rubble Hall', 'The Screaming Hall'], { set: [['rubble', 4, 4, 1, 1, 'any']], walls: 'acc', by: [['heaps', 0.16], ['rubble', 0.1]] }],
    ],
    own: {
      "The Acolytes' Vault": 'cabal!*2 prayrugs clawfire bier darkbooks!', 'The Arcanum': 'cabal! summoning darkbooks!*2 soulcage clawfire', 'The Refectory': 'cabaltent*2 mealpile*2 prayrugs feltorch treecol',
      "Blackheart's Stage": 'treecol*2 cabal!*3 prayrugs*2 clawfire*2 feltorch', 'The Rubble Hall': 'slabdown*2 bonedrift*2 rootrun rootweb!',
      'Sanctum of Shadows': 'voidrift! soulcage*2 darkaltar! clawfire*2 cabal!*2 treecol', "Vorpil's Dais": 'prayrugs*3 clawfire*2 cabal!*2 summoning darkaltar!',
      'The Screaming Hall': 'elder!*2 clawfire*2 shockrock bier rootweb! bonedrift', "Murmur's Prison": 'shockrock*4 clawfire*2 rootrun*2',
    },
  },
  // ---- the Caverns of Time ----
  oldhillsbrad: {
    code: 'ohb', build: 'rock', solid: ['rock_a', 'rock_c', 'rock_a', 'rock_b'], bare: true, bits: [['fern', 0.03], ['pine', 0.02], ['pine_b', 0.012]],
    plain: { set: [['pine', 7, 7, 2, 2, 'any']], by: [['pine', 0.14], ['pine_b', 0.1], ['fern', 0.1]] },
    rooms: [
      [['Durnholde Keep', 'The Armory Court', "The Prisoners' Yard", 'Southshore'], { set: [['crates', 5, 5, 2, 2, 'any'], ['well', 10, 10, 6, 6]], by: [['crates', 0.16], ['fence', 0.08]] }],
      [['Hillsbrad Fields', 'The Mill Field', 'Tarren Mill'], { set: [['fence', 4, 5, 1, 2]], by: [['fence', 0.14], ['pine', 0.08], ['logs', 0.04]] }],
    ],
    own: {
      'Hillsbrad Fields': 'field*3 corn*2 haystack*2 wagon', 'Azurelode Mine': 'powder*2 lamppost wagon signpost', 'The Moss Hollow': 'redtree goldtree*2 cookfire',
      'Southshore': 'cottage*3 stall*2 dockset fishrack clothesline lamppost*2', 'Nethander Stead': 'cottage field haystack trough clothesline', 'The River Road': 'signpost lamppost ruinfence*2 goldtree',
      'The Lower River': 'fishrack goldtree redtree', 'Durnholde Keep': 'tower*2 arms*2 stables lodge', "The Prisoners' Yard": 'lodge*2 powder*2 cookfire tower',
      'The Armory Court': 'arms*2 stables*2 trough powder lodge', 'The Hillside': 'redtree*2 goldtree*2 ruinfence', 'The Mill Wood': 'goldtree*2 wagon cookfire',
      'Tarren Mill': 'cottage*3 gravepair stall lamppost*2 clothesline', 'The Mill Field': 'field*2 corn*2 haystack wagon ruinfence',
    },
  },
  blackmorass: {
    code: 'bmo', build: 'rock', solid: ['rock_a', 'rock_c', 'rock_a', 'rock_b'], bare: true, bits: [['reeds', 0.07], ['fern', 0.05], ['roots', 0.02], ['tree', 0.02]],
    plain: { set: [['tree', 6, 7, 2, 2, 'any']], by: [['tree', 0.14], ['reeds', 0.16], ['roots', 0.08], ['fern', 0.12]] },
    rooms: [[['The Second Rift', 'The Third Rift'], { set: [['rift', 9, 9, 4, 4, 'any']], by: [['reeds', 0.15], ['roots', 0.08]] }],
      [['The Reed Isle', 'The Lily Water', 'The Far Banks', 'The Sunken Loop'], { set: [['reeds', 2, 3, 1, 1, 'any']], by: [['reeds', 0.35], ['log', 0.06]] }]],
    own: {
      'The North Isles': 'willow*2 puddle*2 bigfern mossboulder', 'The Sunken Loop': 'willowold rootknot lilies bigfern*2', 'The Fallen Rock': 'mossboulder*3 stumpcaps willow idol',
      'The First Rift': 'arcanering sandglass willow bigfern', 'The Reed Isle': 'lilies*2 puddle willowold fallenmammoth', 'The Eastern Isle': 'willow*2 dragonbones rootknot stumpcaps',
      'The Second Rift': 'timerent arcanering sandglass dragonbones', 'The Third Rift': 'timerent arcanering warlockcamp willowold', 'The Far Banks': 'warlockcamp*2 idol willow*2 fallenmammoth',
      'The Lily Water': 'lilies*3 willowold bigfern', 'The Dark Portal': 'warlockcamp*2 idol*2 barricade*2 willow*2 arcanering dragonbones',
    },
  },
  // ---- Tempest Keep ----
  mechanar: {
    code: 'mec', build: 'halls', flags: true, pillars: 6, bits: [],
    plain: { walls: 'aabc', by: [['cubes', 0.06], ['crystal', 0.04]] },
    rooms: [
      [['The West Forge', 'The East Forge', 'The Gear Works', 'The Assembly Pits'], { set: [['bench', 5, 4, 1, 2]], walls: 'aac', by: [['gears', 0.14], ['cubes', 0.1], ['bench', 0.06]] }],
      [['The Loading Floor'], { set: [['cubes', 4, 4, 1, 2, 'any']], walls: 'aac', by: [['cubes', 0.25]] }],
      [["Sepethrea's Study", 'The Long Gantry', "The Calculator's Bridge"], { walls: 'aab', by: [['crystal', 0.14]] }],
    ],
    own: {
      'The West Forge': 'armrig*2 cubestack*2 crystaltwin console_bit!', 'The East Forge': 'golemframe*2 armrig cubefew*2 felvat! bigcrystal*2', 'The Gear Works': 'bigcog!*2 scrap*2 belt coil*2',
      'The Loading Floor': 'cubestack*4 cubefew*3 belt*2 crystaltwin', 'The Assembly Pits': 'golemup*2 golemframe*2 belt*2 felvat! scrap', "Sepethrea's Study": 'rosewin!*2 crystaltwin nether*2 console_bit! coil',
      'The Long Gantry': 'nether*2 rail*2 crystaltwin*2 cubefew wreckage', "The Calculator's Bridge": 'bigcrystal*4 rosewin!*2 rail*2 cubestack nether',
    },
  },
  botanica: {
    code: 'bot', build: 'halls', flags: true, pillars: 6, bits: [['fern', 0.012]],
    plain: { walls: 'aabc', by: [['planter', 0.08], ['tree_b', 0.05]] },
    rooms: [
      [['The Glass Porch', 'The Potting Walk', "The Peacekeepers' Court", "Sarannis's Post"], { set: [['tree', 5, 5, 2, 2]], walls: 'aab', by: [['tree_b', 0.1], ['planter', 0.08]] }],
      [['The Seed Hall', 'The Nursery Stair', 'The Splicing Room'], { set: [['planter', 4, 4, 1, 2]], walls: 'aac', by: [['cap', 0.12], ['planter', 0.08], ['crystal', 0.08]] }],
      [['The Nethervine Bower', "Thorngrin's Bed", "Laj's Basin", 'The Arboretum'], { set: [['fern', 3, 3, 1, 1, 'any'], ['bloom', 4, 4, 2, 3, 'any']], walls: 'aab', by: [['bloom', 0.16], ['fern', 0.2], ['tree', 0.08], ['cap', 0.06]] }],
    ],
    own: {
      'The Glass Porch': 'rosewin!*2 crystaltwin*2 potgold hedge', 'The Potting Walk': 'pottingtable*2 bed*2 potred hedge trellis!', "The Peacekeepers' Court": 'potgold*2 hedge*2 bigcrystal*2 lawn',
      'The Falconry': 'potblue lawn hedge crystaltwin', "Sarannis's Post": 'crystaltwin rosewin! bed*2 rail wreckage', 'The Seed Hall': 'seedpods*3 pottingtable*2 glasscase*2 potred',
      'The Nursery Stair': 'orchids*2 glasscase*2 bed seedpods', 'The Nethervine Bower': 'frayer*3 trellis!*2 orchid*2 bed', "Thorngrin's Bed": 'orchids*2 lawn potred bigcrystal*2 frayer',
      'The Splicing Room': 'glasscase*3 seedpods pottingtable potblue*2 crystaltwin', "Laj's Basin": 'waterlily*2 orchids lawn frayer potblue',
      'The Arboretum': 'potgold*2 potred*2 potblue*2 lawn*2 hedge*2 bigcrystal*2',
    },
  },
  arcatraz: {
    code: 'arc', build: 'halls', flags: true, pillars: 6, bits: [['rubble', 0.006]],
    plain: { walls: 'aabc', by: [['crystal', 0.05], ['chains', 0.05]] },
    rooms: [
      [['Stasis Block: Trion', 'Stasis Block: Maximus', 'The Containment Hall', "The Watchers' Curl"], { set: [['pod', 4, 4, 1, 2]], second: 'edge', walls: 'aac', by: [['pod', 0.14], ['chains', 0.08]] }],
      [["The Butcher's Block", 'The Empty Cells'], { set: [['bones', 5, 4, 2, 1, 'any']], walls: 'cca', by: [['rubble', 0.14], ['chains', 0.12]] }],
      [['The Lock Chamber', 'Containment Core', "The Sentinels' Lock"], { walls: 'aab', by: [['crystal', 0.16]] }],
    ],
    own: {
      "The Butcher's Block": 'devourer*2 cellbroken wardens manacles! bigcrystal', "The Warders' Turn": 'crystaltwin rail cellring!', 'Stasis Block: Trion': 'stasis*3 console! redblock*2 bigcrystal*2',
      "The Watchers' Curl": 'stasis cellbroken*2 cellring! wardens', 'The Containment Hall': 'hexpad cellring!*2 stasis*2 arcfence*2 crystaltwin', "The Soul-Eaters' Turn": 'wardens devourer redblock crystaltwin',
      "The Sentinels' Lock": 'arcfence*2 console! wreckage*2 redblock bigcrystal', "The Devastators' Post": 'wreckage redblock*2 cellring! wardens',
      'Stasis Block: Maximus': 'stasis*4 hexpad console! arcfence*2 rosewin!', "The Scryer's Cell": 'voidpool cellbroken manacles! rosewin!', "The Doomsayer's Cell": 'voidpool warpgate! cellbroken devourer',
      'The Empty Cells': 'cellring!*2 cellbroken*2 manacles! wardens', 'The Third Turn': 'crystaltwin rail redblock wreckage', 'The Lock Chamber': 'arcfence*2 hexpad console! bigcrystal*2',
      'Containment Core': 'bigcrystal*3 warpgate!*2 stasis*3 hexpad*2 redblock*2',
    },
  },
  // ---- Quel'Danas ----
  magisters: {
    code: 'mgt', build: 'halls', flags: true, pillars: 6, bits: [],
    plain: { walls: 'aabc', by: [['urn', 0.06], ['planter', 0.08]] },
    rooms: [
      [['Halls of Theory', 'The Lower Library'], { set: [['desk', 5, 4, 2, 1]], second: 'edge', walls: 'aac', by: [['shelf', 0.3]] }],
      [['The Observing Balcony', 'The Solar Vigils', 'The Upper Walk', 'The Terrace Door'], { set: [['bench', 5, 5, 2, 2]], walls: 'aac', by: [['planter', 0.12], ['hedge', 0.06]] }],
      [["Selin's Font", 'The Assembly Chambers', 'The Vault'], { second: 'edge', walls: 'aab', by: [['crystal', 0.16], ['urn', 0.08]] }],
      [['The Sunblade Court', 'Observation Grounds', "Delrissa's Garden", "The Tormentors' Lawn"], { set: [['planter', 4, 4, 2, 2]], second: 'edge', walls: 'abc', by: [['planter', 0.16], ['hedge', 0.16], ['bench', 0.06]] }],
      [["Grand Magister's Asylum"], { second: 'strip', walls: 'bbc', by: [['urn', 0.12], ['planter', 0.1]] }],
    ],
    own: {
      'The Terrace Door': 'redcurtain!*2 topiary*2 firebowl magistat!', 'The Observing Balcony': 'railing*2 lavatree*2 cypress*2 lounge', 'The Upper Walk': 'railing topiary*2 elfbanner!',
      'The Assembly Chambers': 'elfcol*2 felcase! firebowl*2 bluecurtain! elfcandle*2 arcaneorb', "Selin's Font": 'elfcol*2 felcase!*2 elfcandle*2 bluecurtain! runner',
      'Halls of Theory': 'runner*4 elfcandle*3 magistat!*3 bookcase!*2 floatbooks elfcol*2', 'The Vault': 'arcaneorb*2 bookcase! elfcandle*2 bluecurtain!',
      'The Solar Vigils': 'redcurtain!*2 topiary*2 lounge magistat! elfcandle', 'The Lower Library': 'bookcase!*3 floatbooks*2 runner*2 elfcandle*2', 'The Sunblade Court': 'lawnbed*3 lavatree*3 cypress*3 railing*2',
      'Observation Grounds': 'lavatree*4 lawnbed*3 cypress*4 topiary*3 railing*2 firebowl', "The Tormentors' Lawn": 'lounge*2 wineset lavatree cypress', "Delrissa's Garden": 'lawnbed*2 cypress*2 lavatree*2 lounge',
      "Grand Magister's Asylum": 'bluecurtain!*4 elfcol*4 elfcandle*3 runner*2 arcaneorb*2 elfbanner!*2',
    },
  },
  // ---- Outland's raids ----
  karazhan: {
    code: 'kz', build: 'halls', flags: true, pillars: 6, bits: [['web', 0.003]],
    plain: { second: 'strip', walls: 'abac', by: [['bust', 0.07], ['chairs', 0.04]] },
    rooms: [
      [['The Grand Ballroom'], { walls: 'aab', by: [['bust', 0.14], ['chairs', 0.08]] }],
      [['The Banquet Hall', "Moroes's Table"], { set: [['feast', 5, 5, 1, 2]], walls: 'ab', by: [['bust', 0.1]] }],
      [["Servants' Quarters", 'The Scullery', 'The Guardhouse'], { set: [['web', 5, 5, 1, 1, 'any']], walls: 'bbc', by: [['web', 0.14], ['barrel', 0.14]] }],
      [['The Livery Stables'], { set: [['hay', 4, 4, 1, 1, 'any']], walls: 'b', by: [['hay', 0.22], ['barrel', 0.1]] }],
      [['The Guest Chambers', "The Maiden's Rest"], { second: 'strip', walls: 'aac', by: [['bust', 0.18], ['chairs', 0.05]] }],
      [['The Opera Hall'], { set: [['pew', 3, 3, 1, 2]], second: 'strip', walls: 'ab', by: [['chairs', 0.08]] }],
      [['Behind the Curtain', 'The Broken Stair Balcony'], { set: [['pew', 4, 4, 1, 2]], walls: 'bb', by: [['barrel', 0.16], ['chairs', 0.08]] }],
      [['The Broken Stairs', "The Master's Terrace"], { walls: 'ba', by: [['shard', 0.08], ['barrel', 0.05]] }],
      [['The Menagerie'], { walls: 'ac', by: [['orb', 0.16], ['crystal', 0.08]] }],
      [["Guardian's Library", 'The Study of Aran', 'The Repository'], { set: [['books', 4, 4, 1, 2]], second: 'edge', walls: 'c', by: [['books', 0.2], ['orb', 0.06]] }],
      [['The Celestial Watch', "Medivh's Chambers"], { walls: 'ac', by: [['orb', 0.14], ['books', 0.08]] }],
      [["Gamesman's Hall"], { walls: 'ab', by: [['bust', 0.18]] }],
      [['Netherspace'], { set: [['shard', 4, 4, 1, 1, 'any']], walls: 'ba', by: [['crystal', 0.14], ['shard', 0.18]] }],
    ],
  },
  gruulslair: {
    code: 'grl', build: 'halls', pillars: 7, bits: [['bones', 0.012]],
    plain: { walls: 'abab', by: [['thorns', 0.16], ['bones', 0.08]] },
    rooms: [
      [["The Doormen's Camp", "The Priests' Hearth"], { set: [['spit', 5, 5, 1, 1, 'any']], walls: 'abc', by: [['crates', 0.16], ['bones', 0.08]] }],
      [["High King's Court"], { walls: 'cab', by: [['thorns', 0.12], ['crates', 0.08]] }],
      [["The Dragon's Spire", 'The Long Climb', 'The Boulder Walk', 'The Lower Climb', "The Dragonkiller's Den"], { set: [['rib', 5, 5, 1, 1, 'any']], walls: 'ab', by: [['thorns', 0.2], ['bones', 0.12]] }],
    ],
  },
  magtheridonslair: {
    code: 'mag', build: 'halls', flags: true, pillars: 6, bits: [['chain', 0.006]],
    plain: { walls: 'abac', by: [['spikes', 0.1], ['chain', 0.05]] },
    rooms: [
      [['The Upper Gate', 'The Long Stair', 'The Lower Landing', 'The West Walk', 'The East Walk'], { walls: 'ac', by: [['spikes', 0.12], ['crate', 0.06]] }],
      [['The Blood Press'], { set: [['pool', 4, 4, 1, 1, 'any']], walls: 'ab', by: [['crate', 0.16], ['cage', 0.1]] }],
      [['The Warding Cubes'], { second: 'edge', walls: 'ab', by: [['cage', 0.14], ['chain', 0.1]] }],
      [["The Pit Lord's Cell"], { second: 'edge', walls: 'abb', by: [['spikes', 0.12], ['chain', 0.12]] }],
    ],
  },
  serpentshrine: {
    code: 'ssc', build: 'halls', flags: true, pillars: 7, bits: [['shroom', 0.008], ['coral', 0.006]],
    plain: { second: 'edge', walls: 'abac', by: [['coral', 0.12], ['urn', 0.05]] },
    rooms: [
      [['The Pumping Deck'], { set: [['pump', 5, 5, 1, 1, 'any']], second: 'edge', walls: 'ab', by: [['pump', 0.08], ['net', 0.1]] }],
      [['The Purifying Pools'], { set: [['shroom', 4, 4, 1, 1, 'any']], walls: 'ba', by: [['shroom', 0.24], ['coral', 0.1]] }],
      [['The South Platforms', 'The North Platforms', 'The Drowned Rail'], { walls: 'aab', by: [['fish', 0.14], ['net', 0.1]] }],
      [['The West Platform', 'The East Platform'], { second: 'edge', walls: 'ac', by: [['urn', 0.16], ['coral', 0.1]] }],
      [['The Broken Bridge', "The Lurker's Pool"], { walls: 'bab', by: [['coral', 0.2], ['fish', 0.12]] }],
      [["The Blind Man's Cell"], { second: 'edge', walls: 'cb', by: [['cage', 0.16], ['urn', 0.06]] }],
      [["The Tidelord's Hall", 'Coilfang Throne'], { second: 'edge', walls: 'acc', by: [['urn', 0.18], ['coral', 0.08]] }],
      [["Tidewalker's Tunnels"], { set: [['fish', 4, 4, 1, 1, 'any']], walls: 'bb', by: [['net', 0.18], ['fish', 0.14]] }],
      [['The Broken Console'], { set: [['pump', 5, 5, 1, 1, 'any']], walls: 'ab', by: [['cage', 0.12], ['shroom', 0.1]] }],
    ],
  },
  tempestkeep: {
    code: 'tk', build: 'halls', flags: true, pillars: 7, bits: [['crystal', 0.004]],
    plain: { second: 'strip', walls: 'abac', by: [['brazier', 0.06], ['drape', 0.08]] },
    rooms: [
      [["The Eye", 'The West Bridge', 'The East Bridge'], { second: 'strip', walls: 'aab', by: [['brazier', 0.12], ['drape', 0.1]] }],
      [['The Phoenix Hall'], { set: [['brazier', 6, 6, 1, 1, 'any']], second: 'edge', walls: 'ab', by: [['brazier', 0.16], ['drape', 0.1]] }],
      [['The Crucible', "The Mechanics' Bay"], { set: [['parts', 4, 5, 1, 1, 'any']], walls: 'bab', by: [['parts', 0.2], ['crystal', 0.08]] }],
      [['The Solarium', 'The Star Gallery'], { set: [['globe', 5, 5, 1, 1, 'any']], second: 'edge', walls: 'ac', by: [['globe', 0.12], ['books', 0.16]] }],
      [['Tempest Bridge'], { second: 'strip', walls: 'ca', by: [['crystal', 0.14], ['drape', 0.12]] }],
    ],
  },
  hyjalsummit: {
    code: 'hyj', build: 'rock', solid: ['rock_a', 'rock_c', 'rock_a', 'rock_b'], bare: true, bits: [['fern', 0.05], ['grave', 0.004]],
    plain: { by: [['fern', 0.14], ['stakes', 0.04]] },
    rooms: [
      [['Alliance Base'], { set: [['crates', 5, 5, 2, 2, 'any']], by: [['crates', 0.16], ['stakes', 0.12]] }],
      [['The Broken Wall', 'The Last Barricade'], { set: [['stakes', 4, 5, 1, 2]], by: [['stakes', 0.18], ['grave', 0.08]] }],
      [['The Horde Gate', 'Horde Encampment', 'The Watchtowers'], { set: [['spikes', 5, 5, 1, 1, 'any']], by: [['spikes', 0.18], ['crates', 0.1]] }],
      [['The Crossways', 'The Snowmelt'], { set: [['fel', 6, 6, 1, 1, 'any']], by: [['grave', 0.12], ['fel', 0.08], ['fern', 0.1]] }],
      [['The Lower Pool', "The Elves' Village"], { by: [['fern', 0.24], ['wisp', 0.06]] }],
      [['Nordrassil'], { set: [['wisp', 6, 6, 2, 2, 'any']], by: [['wisp', 0.14], ['fern', 0.16]] }],
    ],
  },
  blacktemple: {
    code: 'bt', build: 'halls', flags: true, pillars: 7, bits: [['bones', 0.004]],
    plain: { second: 'strip', walls: 'abac', by: [['urn', 0.06], ['bones', 0.05]] },
    rooms: [
      [["Karabor's Sewers", 'The Drowned Cistern', "The Warlord's Pools"], { set: [['pipe', 5, 5, 1, 1, 'any']], second: 'edge', walls: 'ac', by: [['pipe', 0.16], ['bones', 0.06]] }],
      [['The Training Grounds'], { set: [['dummy', 4, 4, 1, 1, 'any']], second: 'edge', walls: 'cca', by: [['dummy', 0.1], ['rack', 0.14], ['anvil', 0.08]] }],
      [['The Dragonmaw Pens'], { set: [['cage', 5, 5, 1, 1, 'any']], walls: 'ca', by: [['cage', 0.16], ['bones', 0.12]] }],
      [['The Sanctuary of Shades', 'The Refectory'], { walls: 'ab', by: [['crystal', 0.12], ['urn', 0.1]] }],
      [["Gorefiend's Vigil", 'Shrine of Lost Souls'], { set: [['soul', 5, 5, 1, 1, 'any']], walls: 'ac', by: [['soul', 0.14], ['bones', 0.12]] }],
      [['Halls of Anguish'], { second: 'strip', walls: 'cac', by: [['rack', 0.16], ['cage', 0.1], ['bones', 0.1]] }],
      [['Den of Mortal Delights'], { set: [['cushion', 5, 5, 1, 1, 'any']], second: 'strip', walls: 'bb', by: [['drape', 0.2], ['cushion', 0.12], ['urn', 0.08]] }],
      [['Grand Promenade', 'Chamber of Command'], { second: 'strip', walls: 'bab', by: [['drape', 0.12], ['urn', 0.1], ['crystal', 0.06]] }],
      [['Temple Summit'], { second: 'edge', walls: 'ac', by: [['bones', 0.08], ['soul', 0.05]] }],
    ],
  },
  zulaman: {
    code: 'za', build: 'blocks', solid: ['block', 'block_c', 'block_b', 'block_c'], bits: [['fern', 0.05], ['pine', 0.008], ['pine_b', 0.02], ['stele', 0.005]],
    plain: { by: [['fern', 0.16], ['pine_b', 0.14], ['stele', 0.05]] },
    rooms: [
      [['The Amani Gates', "The Warlord's Yard"], { set: [['bowl', 5, 5, 2, 2, 'any']], by: [['pikes', 0.12], ['drums', 0.1], ['pine_b', 0.12], ['urns', 0.08]] }],
      [["The Eagle's Stair", "Akil'zon's Platform"], { second: 'all', by: [['urns', 0.1], ['stele', 0.08], ['pine_b', 0.14]] }],
      [["Nalorakk's Temple"], { set: [['bones', 5, 5, 2, 2, 'any']], by: [['bones', 0.16], ['mat', 0.08], ['pine_b', 0.12]] }],
      [['The Drowned Temple', 'The Round Bridge'], { second: 'all', by: [['fern', 0.2], ['stele', 0.1], ['bowl', 0.05]] }],
      [["Jan'alai's Hatchery"], { set: [['eggs', 5, 5, 1, 1, 'any']], by: [['eggs', 0.28], ['bowl', 0.06]] }],
      [["Halazzi's Hall", 'The Lynx Runs'], { by: [['plum', 0.12], ['fern', 0.2], ['bones', 0.1]] }],
      [["The Hex Lord's Hall"], { set: [['bowl', 5, 5, 2, 2, 'any']], second: 'all', by: [['drums', 0.12], ['pikes', 0.12], ['urns', 0.12]] }],
      [["Zul'jin's Court"], { set: [['mat', 6, 6, 2, 2, 'any']], second: 'all', by: [['pikes', 0.14], ['drums', 0.12], ['bowl', 0.08]] }],
    ],
  },
  sunwell: {
    code: 'sw', build: 'halls', flags: true, pillars: 7, bits: [],
    plain: { second: 'strip', walls: 'aabac', by: [['planter', 0.08], ['poplar', 0.06], ['basin', 0.05]] },
    rooms: [
      [['Apex Point', 'The Dawn Watch', 'The Dusk Watch', 'The Eastern Round'], { second: 'strip', walls: 'abac', by: [['poplar', 0.12], ['basin', 0.1], ['planter', 0.1]] }],
      [['Parhelion Plaza', 'Terrace of the Sun', "The Hounds' Garden", "The Protectors' Round"], { set: [['planter', 5, 5, 1, 2]], walls: 'abc', by: [['goldtree', 0.1], ['winetree', 0.08], ['basin', 0.1], ['poplar', 0.1]] }],
      [['The Spectral Realm'], { second: 'all', set: [['void', 5, 5, 1, 1, 'any']], walls: 'eed', by: [['void', 0.16], ['urn', 0.06]] }],
      [['The Broken Walk', 'The Den of Iniquity'], { set: [['felorb', 5, 5, 1, 1, 'any']], walls: 'aab', by: [['felorb', 0.12], ['wreck', 0.1]] }],
      [['The Dead Scar'], { set: [['burnt', 5, 5, 1, 1, 'any']], walls: 'aa', by: [['burnt', 0.14], ['embers', 0.16], ['wreck', 0.1]] }],
      [["Witch's Sanctum"], { second: 'all', walls: 'dfe', by: [['urn', 0.14], ['shard', 0.08]] }],
      [['Shrine of the Eclipse', 'Shadowsword Gallery', 'The Last Door'], { walls: 'dfde', second: 'all', by: [['void', 0.08], ['shard', 0.1], ['urn', 0.08]] }],
      [['The Sanguine Chamber'], { second: 'all', set: [['shard', 4, 4, 1, 1, 'any']], walls: 'fdf', by: [['shard', 0.2]] }],
      [['The Sunwell'], { second: 'all', walls: 'dfe', by: [['urn', 0.1]] }],
    ],
  },
};
