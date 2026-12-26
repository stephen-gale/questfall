// The raids, furnished room by room (dungeons.ts says what each word means; models: scripts/blender/dg_raids.py; the rooms:
// scripts/wow-maps/raids/dungeons.txt).
import type { Dress } from './dungeons';
import type { ZoneId } from './maps';

export const RAID_DRESS: Partial<Record<ZoneId, Dress>> = {
  // ---- Blackrock Mountain ----
  moltencore: {
    code: 'mc', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_a', 'rock_b', 'rock_c'], bits: [['fang', 0.03], ['cracks', 0.006], ['slag', 0.02]],
    plain: { by: [['fang', 0.16], ['slag', 0.1]] },
    rooms: [
      [["The Giants' Cavern", 'The West Shelf', 'The High Road'], { by: [['slag', 0.24], ['fang', 0.1]] }],
      [["The Annihilators' Slope", "Garr's Hollow"], { set: [['slag', 4, 4, 1, 2, 'any']], by: [['slag', 0.2], ['fang', 0.1]] }],
      [["Gehennas's Post", "Lucifron's Pass", "Sulfuron's Post", "Executus's Chamber"], { by: [['fang', 0.24]] }],
      [["Geddon's Flats", "Shazzrah's Point", "The Imps' Bridge"], { set: [['vent', 5, 5, 2, 1, 'any']], by: [['fang', 0.12], ['ashes', 0.16]] }],
      [["Magmadar's Cavern", "Golemagg's Hall"], { by: [['bones', 0.2], ['ashes', 0.1], ['fang', 0.1]] }],
      [["Ragnaros's Lair"], { by: [['fang', 0.26], ['slag', 0.1]] }],
    ],
    own: {
      "The Giants' Cavern": 'columns*2 boulder*2 lavarun lavafall! hornrock', "The Annihilators' Slope": 'boulder*2 lavapit drips columns scorched', "Gehennas's Post": 'runering embers drips*2 lavafall!',
      'The West Shelf': 'columns*2 lavarun boulder scorched', "Garr's Hollow": 'runering boulder*2 columns lavapit', "Geddon's Flats": 'lavarun*2 embers*2 scorched lavapit', "Shazzrah's Point": 'runering embers drips*2 lavarun',
      "The Imps' Bridge": 'bridge embers*2 lavapit columns', "Lucifron's Pass": 'houndkill*2 corebones drips runering scorched', "Magmadar's Cavern": 'corebones*2 houndkill*3 runering lavarun*2 hornrock',
      "Golemagg's Hall": 'corebones houndkill runering boulder*2 lavafall!*2 columns', 'The High Road': 'columns*2 hornrock boulder lavarun', "Sulfuron's Post": 'runering embers*2 lavafall! drips',
      "Executus's Chamber": 'embers*3 columns*2 lavafall!*2 lavapit', "Ragnaros's Lair": 'lavapit*3 columns*3 hornrock lavafall!*2 scorched*2',
    },
  },
  blackwinglair: {
    code: 'bwl', build: 'halls', flags: true, pillars: 6, bits: [['rubble', 0.02]],
    plain: { walls: 'abac', by: [['rack', 0.06], ['rubble', 0.06]] },
    rooms: [
      [['The Hatching Hall'], { set: [['eggs', 3, 4, 1, 1, 'any']], second: 'edge', walls: 'bab', by: [['eggs', 0.14]] }],
      [["Vaelastrasz's Chamber", "Nefarian's Terrace"], { walls: 'bbc', by: [['rack', 0.08], ['rubble', 0.1]] }],
      [['Halls of Strife', "The Whelps' Hall"], { set: [['device', 5, 5, 2, 2]], walls: 'abc', by: [['eggs', 0.1], ['rubble', 0.08]] }],
      [["The Technicians' Hall", 'Crimson Laboratories'], { set: [['vials', 4, 4, 1, 2]], second: 'edge', walls: 'cca', by: [['kettle', 0.12], ['vials', 0.1]] }],
      [['The Broken Garrison', "Lashlayer's Landing", "The Wyrmguards' Hall"], { walls: 'abc', by: [['rack', 0.2]] }],
      [["Chromaggus's Pen"], { walls: 'a', by: [['bones', 0.2]] }],
    ],
    own: {
      'The Hatching Hall': 'bigegg*4 hatched*3 console dragoncloths!*2 fallenblock', "Vaelastrasz's Chamber": 'dragoncloths!*2 fallenblock*2 dragonstat*2 scales axes!',
      'The Broken Garrison': 'bunks*2 armoury!*2 maptable axes! fallenblock', 'Halls of Strife': 'bigegg*2 hatched*2 dragoncloths!*2 armoury! meatpile', "The Whelps' Hall": 'hatched*3 bigegg*2 meatpile chained',
      "Lashlayer's Landing": 'axes!*2 dragonstat*2 maptable dragoncloths!', "The Technicians' Hall": 'gobtable*2 tanks!*2 console crucible*2', 'Crimson Laboratories': 'tanks!*2 gobtable*2 crucible chained scales*2 console',
      "The Wyrmguards' Hall": 'armoury!*2 axes! bunks dragonstat*2', "Chromaggus's Pen": 'meatpile*3 scales*2 chained', 'The Last Stair': 'dragonstat*2 dragoncloths!',
      "Nefarian's Terrace": 'hoard*2 dragonstat*2 fallenblock*2 dragoncloths!*2',
    },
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
    own: {
      'The Entrance Cave': 'firepocket fallen warderbanner stakes columns', 'The Upper Den': 'eggdrift*2 eggwall burnt columns', 'The Bend': 'columns*2 firepocket warderbanner burnt',
      "The Warders' Tunnel": 'stakes*2 warderbanner*2 fallen firepocket arch', 'The Long Fall': 'dragonribs claws columns*2 lavapit burnt', 'The Bone Hollow': 'wyrmskull dragonribs fallen*2 burnt*2 claws',
      "The Broodmother's Nest": 'lavapit*2 firepocket*2 eggwall*2 claws*2 hoard fallen', 'The West Hatchery': 'eggdrift*4 eggwall*2 hoard firepocket', 'The East Hatchery': 'eggdrift*4 eggwall*2 dragonribs firepocket',
    },
  },
  // ---- Stranglethorn and Silithus ----
  zulgurub: {
    code: 'zg', build: 'blocks', solid: ['block', 'block_c', 'block_b', 'block_c'], bare: true, bits: [['fern', 0.07], ['bamboo', 0.06], ['tree', 0.014], ['stele', 0.006]],
    plain: { by: [['tree', 0.05], ['fern', 0.2], ['bamboo', 0.16], ['head', 0.04]] },
    rooms: [
      [['The Gurubashi Gate', 'The Blood Stair', "Mandokir's Domain"], { set: [['pikes', 5, 5, 2, 2, 'any']], by: [['head', 0.12], ['pikes', 0.1], ['fern', 0.12]] }],
      [['Altar of the Blood God'], { set: [['skulls', 5, 5, 3, 3]], second: 'all', by: [['pikes', 0.16], ['skulls', 0.1]] }],
      [["The Devils' Terrace", "The Drummers' Rise"], { set: [['drums', 4, 4, 2, 2, 'any']], by: [['drums', 0.16], ['skulls', 0.12], ['fern', 0.08]] }],
      [['Temple of Bethekk', "The Tiger's Den", 'The Coil'], { second: 'all', by: [['urns', 0.16], ['stele', 0.08], ['bamboo', 0.12]] }],
      [['The Edge of Madness'], { set: [['thorns', 4, 5, 1, 2, 'any']], by: [['thorns', 0.28], ['fern', 0.1]] }],
      [["Mar'li's Web"], { set: [['eggs', 4, 4, 1, 2, 'any']], by: [['eggs', 0.24], ['fern', 0.1]] }],
      [['The Raptor Run', "Jeklik's Roost"], { by: [['fern', 0.2], ['skulls', 0.1], ['bamboo', 0.12]] }],
    ],
    own: {
      'The Gurubashi Gate': 'totempole*2 bambooclump*3 ruin*2 firepit gongstand mask', 'The Coil': 'snakepost*4 bambooclump*2 downed flowers skullstair', "Jeklik's Roost": 'batposts*3 bambooclump*2 bloodbowl rockmoss',
      "Pagle's Pointe": 'fishing bambooclump*2 downed ropebridge flowers', 'The Blood Stair': 'skullstair bloodbowl totempole*2 firepit', 'Altar of the Blood God': 'bloodbowl*3 mask*2 snakepost*2 cages',
      "The Devils' Terrace": 'voodoo hut*2 campcook cages mask', 'Temple of Bethekk': 'bambooclump*3 downed*2 flowers firepit ruin', "The Drummers' Rise": 'hut*2 gongstand campcook firepit totempole*2',
      "The Tiger's Den": 'cages*2 bambooclump*3 rockmoss flowers', 'The Edge of Madness': 'teeth*2 voodoo*2 rockmoss*2 mask', 'The Broken Causeway': 'ropebridge downed*2 ruin bambooclump*2',
      "Mar'li's Web": 'voodoo ruin bambooclump rockmoss*2 cages', "Mandokir's Domain": 'hut*2 totempole*2 cages gongstand ruin', 'The Raptor Run': 'bambooclump*3 rockmoss*2 flowers*2 hut firepit',
    },
  },
  ahnruins: {
    code: 'aqr', build: 'blocks', solid: ['block', 'block', 'block_b', 'block', 'block_c'], bare: true, bits: [['rubble', 0.015]],
    plain: { set: [['pillar', 6, 6, 2, 3, 'any']], by: [['pillar', 0.12], ['rubble', 0.1]] },
    rooms: [
      [["General's Terrace", 'Scarab Terrace'], { second: 'strip', by: [['pillar', 0.14], ['rubble', 0.1]] }],
      [["Watchers' Terrace", 'The Reservoir'], { set: [['shards', 5, 5, 2, 2, 'any']], by: [['shards', 0.14], ['pillar', 0.1]] }],
      [['The Sand Trap'], { by: [['chitin', 0.18], ['rubble', 0.14]] }],
      [['The Hatchery', 'The Comb', 'The Swarm Steps', 'The Flesh Nest'], { set: [['growth', 5, 5, 2, 2, 'any'], ['eggs', 6, 5, 4, 4, 'any']], by: [['growth', 0.24], ['chitin', 0.12], ['eggs', 0.08]] }],
    ],
    own: {
      'Scarab Terrace': 'obelisks*2 doorstone obeliskdown amberlamp anubis', 'The Sand Trap': 'burrow*3 dunes*2 husk*2 fallenmen', "General's Terrace": 'anubis*2 obelisks sarc scarabcoffer anubisdown',
      'The Canal Bank': 'obeliskdown dunes*2 hornarch expedition stores standard', 'The Reservoir': 'obelisks*2 dunes scarabcoffer amberlamp*2', 'The Comb': 'amberlamp*2 webcoc*2 burrow husk hornarch',
      "Watchers' Terrace": 'anubis*3 obelisks doorstone anubisdown*2', 'The Hatchery': 'webcoc*3 amberlamp*2 burrow hornarch', 'The Swarm Steps': 'husk*2 fallenmen*2 ballista burrow dunes',
      'The Flesh Nest': 'amberlamp*3 webcoc*2 hornarch*2 husk',
    },
  },
  ahntemple: {
    code: 'aqt', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_a', 'rock_c'], bits: [['curl', 0.008]],
    plain: { by: [['curl', 0.12], ['comb', 0.14], ['drops', 0.06]] },
    rooms: [
      [['The West Colonnade', "Skeram's Temple", 'The East Court', 'The Long Ascent', "The Emperors' Hall"], { set: [['pillar', 5, 5, 2, 2]], by: [['pillar', 0.16], ['block', 0.14]] }],
      [["The Mindslayers' Cross"], { set: [['glyph', 4, 4, 2, 2]], by: [['curl', 0.2], ['comb', 0.1]] }],
      [["Fankriss's Nest", 'The Royal Cell', 'The Drone Tunnel'], { set: [['eggs', 4, 4, 1, 1, 'any']], by: [['eggs', 0.2], ['comb', 0.14]] }],
      [['The Slime Vat', 'The Green Pool'], { set: [['slime', 4, 4, 1, 1, 'any']], by: [['slime', 0.14], ['comb', 0.14]] }],
      [["Huhuran's Hive", "Sartura's Hall", "The Crawlers' Bend"], { set: [['drops', 6, 6, 3, 3, 'any']], by: [['comb', 0.26], ['curl', 0.1]] }],
      [['The Whispering Cave', 'The Chamber of the Eye'], { set: [['eyes', 5, 5, 2, 2, 'any']], by: [['eyes', 0.2], ['pillar', 0.08], ['curl', 0.1]] }],
      [["The Worm's Pit"], { by: [['curl', 0.14], ['block', 0.14]] }],
    ],
    own: {
      'The West Colonnade': 'obelisks*2 anubis*2 glyphslab jewelurns', "Skeram's Temple": 'anubis*2 obelisks*2 glyphslab*2 jewelurns', 'The East Court': 'anubisdown obelisks jewelurns fallenheroes glyphslab',
      'The First Burrow': 'duct burrow*2 ambers*2 husks podstack', 'The Royal Cell': 'swarmeggs*2 honeywall ambers*2 podstack', "Sartura's Hall": 'honeywall*2 podstack*2 duct ambers fallenheroes',
      'The Drone Tunnel': 'burrow*2 swarmeggs*2 ambers husks', "Fankriss's Nest": 'swarmeggs*3 burrow*3 honeywall husks', 'The Slime Vat': 'slimepit*3 slimefall!*2 podstack',
      "The Crawlers' Bend": 'ambers*2 podstack duct burrow husks', 'The Green Pool': 'slimepit*2 ambers husks podstack', "Huhuran's Hive": 'honeywall*2 podstack*2 ambers*2 swarmeggs',
      "The Mindslayers' Cross": 'glyphslab*2 tentacles duct jewelurns', "The Worm's Pit": 'burrow*3 obelisks anubisdown*2 fallenheroes', 'The Long Ascent': 'obelisks*2 anubis*2 ambers glyphslab',
      "The Emperors' Hall": 'anubis*4 obelisks*2 glyphslab*2 jewelurns*2', 'The Whispering Cave': 'eyestalks*3 tentacles*3 ambers', 'The Chamber of the Eye': 'eyestalks*4 tentacles*4 fallenheroes*2',
    },
  },
  // ---- the floating necropolis ----
  naxxramas: {
    code: 'nax', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.012]],
    plain: { walls: 'abac', by: [['bones', 0.06], ['crate', 0.05]] },
    rooms: [
      [['The Arachnid Quarter', "Anub'Rekhan's Vault", 'The Webbed Gallery', 'The Arachnid Ring', "Maexxna's Nest"], { set: [['eggs', 4, 4, 1, 1, 'any']], walls: 'abab', by: [['web', 0.16], ['eggs', 0.1]] }],
      [["The Worshippers' Chapel"], { set: [['pew', 3, 3, 1, 2]], second: 'strip', walls: 'bab', by: [['bones', 0.08]] }],
      [['The Construct Quarter', "Patchwerk's Hall", "Grobbulus's Vat", "Gluth's Grate", 'The Construct Ring'], { set: [['slime', 4, 4, 1, 1, 'any']], second: 'edge', walls: 'cac', by: [['vat', 0.12], ['crate', 0.08]] }],
      [['The Operating Floor'], { set: [['slab', 4, 4, 1, 2]], second: 'edge', walls: 'cb', by: [['bench', 0.14], ['vat', 0.1]] }],
      [['Halls of Reanimation'], { walls: 'cac', by: [['vat', 0.16]] }],
      [['The Military Quarter', 'The Hall of Axes', 'The Military Ring', "Razuvious's Post"], { second: 'strip', walls: 'bab', by: [['rack', 0.18], ['crate', 0.06]] }],
      [['The Training Yard'], { set: [['dummy', 4, 4, 1, 2]], second: 'edge', walls: 'ab', by: [['hay', 0.12], ['rack', 0.1]] }],
      [["Gothik's Gate", "The Horsemen's Chapel"], { second: 'strip', walls: 'bba', by: [['bones', 0.1], ['rack', 0.06]] }],
      [['The Plague Quarter', "Noth's Balcony", 'The Plague Ring'], { set: [['slime', 4, 4, 1, 1, 'any']], walls: 'acb', by: [['bench', 0.12], ['shroom', 0.08]] }],
      [['The Rotting Garden', "The Maggots' Tunnel", "Loatheb's Chamber", "Heigan's Dance Floor"], { set: [['slime', 5, 5, 1, 1, 'any']], walls: 'ca', by: [['shroom', 0.22], ['bones', 0.06]] }],
      [["Sapphiron's Lair", 'The Upper Necropolis'], { set: [['frost', 4, 4, 1, 1, 'any']], walls: 'aba', by: [['ice', 0.24], ['bones', 0.06]] }],
      [["Kel'Thuzad's Chamber"], { second: 'strip', walls: 'bab', by: [['ice', 0.08], ['bones', 0.08]] }],
    ],
    own: {
      'The Arachnid Quarter': 'cobweb*2 wrapped*2 lantern*2 deathbanner', "Anub'Rekhan's Vault": 'cobweb*2 wrapped*2 harpoon phylact pallets!', "The Worshippers' Chapel": 'worship candles*4 books deathbanner*2',
      'The Webbed Gallery': 'cobweb*2 wrapped*3 lantern harpoon', 'The Arachnid Ring': 'lantern*2 wrapped cobweb gargstat*2', "Maexxna's Nest": 'wrapped*4 harpoon*3 cobweb*3',
      'The Construct Quarter': 'slimespout! hooks limbs lantern*2 slimepit', "Patchwerk's Hall": 'slimespout!*2 hooks*2 limbs*2 slimepit lantern', 'The Operating Floor': 'surgery*3 canisters! limbs*2 hooks',
      "Grobbulus's Vat": 'canisters!*2 plaguecaul*3 slimepit slimespout!', "Gluth's Grate": 'hooks*2 limbs*2 cage*2', 'The Construct Ring': 'lantern*2 slimepit limbs gargstat',
      'Halls of Reanimation': 'canisters!*2 slimespout!*2 surgery*2 lantern*2', 'The Military Quarter': 'armoury!*2 deathbanner*2 runeforge lantern*2', 'The Training Yard': 'sparring*3 armoury!*2 deathstall harpoon',
      "Razuvious's Post": 'runeforge sparring armoury! deathbanner*2', 'The Hall of Axes': 'armoury!*2 deathbanner*2 runeforge lantern', "Gothik's Gate": 'cage*2 pallets!*2 candles*2 deathstall*2',
      'The Military Ring': 'lantern*2 deathbanner gargstat*2 deathstall', "The Horsemen's Chapel": 'deathstall*4 worship candles*4 pallets!*2', 'The Plague Quarter': 'plaguecaul*2 rotgarden rottree*2 slimepit lantern',
      "Noth's Balcony": 'plaguecaul*2 books candles pallets!*2 rottree', 'The Rotting Garden': 'rotgarden*3 rottree*3 maggothole slimepit', "Heigan's Dance Floor": 'slimespout!*2 slimepit*3 plaguecaul',
      "The Maggots' Tunnel": 'maggothole*3 rotgarden slimepit', 'The Plague Ring': 'lantern*2 rottree rotgarden plaguecaul', "Loatheb's Chamber": 'rotgarden*4 rottree*2 maggothole slimespout!',
      'The Upper Necropolis': 'icespikes*3 frozen*2 gargstat*2 spire', "Sapphiron's Lair": 'wyrmbones*2 icespikes*4 frozen*3', "Kel'Thuzad's Chamber": 'phylact*2 icespikes*2 candles*4 books deathbanner*2 spire',
    },
  },
};
