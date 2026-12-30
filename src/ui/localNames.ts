import type { EnemyType } from '../engine/tuning';
import type { ZoneKind } from '../engine/world';
import type { ModelKey } from './models';

/** What each zone calls its mobs: WoW's own creatures there (Steve 2026-12-25: "Use the exact names for everything you can"), the commonest
 *  of the kind in that zone; a kind it leaves out goes by its name everywhere (ENEMY_NAMES). */
export const LOCAL_NAMES: Partial<Record<ZoneKind, Partial<Record<EnemyType, string>>>> = {
  plains: {
    murloc: 'Murloc Forager', gnoll: 'Riverpaw Outrunner', wolf: 'Gray Forest Wolf', boar: 'Stonetusk Boar', tarantula: 'Forest Spider', bear: 'Young Forest Bear',
  },
  haunted: {
    worgen: 'Nightbane Dark Runner', zombie: 'Rotted One', ogre: 'Splinter Fist Warrior', woodbandit: 'Defias Night Runner', spider: 'Venom Web Spider',
    worg: 'Starving Dire Wolf', ghoul: 'Flesh Eater', wolf: 'Young Black Ravager', abomination: 'Plague Spreader', banditmage: 'Defias Enchanter',
    brute: 'Skeletal Horror', ogremage: 'Splinter Fist Fire Weaver',
  },
  westfall: {
    woodbandit: 'Defias Pillager', gnoll: 'Riverpaw Mongrel', murloc: 'Murloc Hunter', zombie: 'Undead Excavator', harvestgolem: 'Harvest Watcher',
    vulture: 'Fleshripper', boar: 'Young Goretusk', ghoul: 'Rotten Ghoul', kobold: 'Kobold Digger', gnollbrute: 'Riverpaw Taskmaster', minion: 'Skeletal Miner',
    banditmage: 'Defias Conjurer', roc: 'Greater Fleshripper',
  },
  redridge: {
    gnoll: 'Redridge Basher', orc: 'Blackrock Outrunner', murloc: 'Murloc Flesheater', orccaster: 'Blackrock Shadowcaster', spiderlurker: 'Greater Tarantula',
    boar: 'Great Goretusk', vulture: 'Dire Condor', gnollmystic: 'Redridge Mystic', gnollbrute: 'Shadowhide Warrior', tideseer: 'Murloc Minor Tidecaller',
    blackwhelp: 'Black Dragon Whelp',
  },
  dunmorogh: {
    trogg: 'Rockjaw Trogg', wolf: 'Ragged Timber Wolf', yeti: 'Young Wendigo', boar: 'Crag Boar', ironguard: 'Dark Iron Spy', frostsaber: 'Snow Leopard',
    bear: 'Ice Claw Bear',
  },
  lochmodan: {
    kobold: 'Tunnel Rat Kobold', ogre: 'Mo\'grosh Ogre', ironguard: 'Shadowforge Digger', boar: 'Mangy Mountain Boar', crocolisk: 'Loch Crocolisk',
    vulture: 'Mountain Buzzard', spiderlurker: 'Cliff Lurker', bear: 'Elder Black Bear', tarantula: 'Forest Lurker', troggcaster: 'Stonesplinter Seer',
    rockcaller: 'Tunnel Rat Geomancer', frenzy: 'Loch Frenzy', firebinder: 'Shadowforge Surveyor', ogremage: "Mo'grosh Shaman",
  },
  wetlands: {
    orc: 'Dragonmaw Raider', ironguard: 'Dark Iron Tunneler', murloc: 'Bluegill Raider', gnoll: 'Mosshide Fenrunner', spectralfootman: 'Cursed Marine',
    raptor: 'Highland Razormaw', spider: 'Leech Stalker', scalebane: 'Scalebane Royal Guard', wyrmkin: 'Red Wyrmkin', crocolisk: 'Wetlands Crocolisk',
    orccaster: 'Dragonmaw Shadowwarder', tideseer: 'Bluegill Oracle', gnollmystic: 'Mosshide Mystic', gnollbrute: 'Mosshide Brute', dragonspawn: 'Red Dragonspawn',
    firebinder: 'Dark Iron Demolitionist',
  },
  arathi: {
    footpad: 'Syndicate Highwayman', kobold: 'Drywhisker Kobold', rockelemental: 'Rumbling Exile', waterelemental: 'Cresting Exile', ironguard: 'Dark Iron Saboteur',
    raptor: 'Highland Strider', spiderlurker: 'Plains Creeper', naga: 'Daggerspine Raider', vulture: 'Mesa Buzzard', nagacaster: 'Daggerspine Sorceress',
    buccaneer: 'Blackwater Deckhand', firebinder: 'Dark Iron Shadowcaster', roc: 'Elder Mesa Buzzard', rockcaller: 'Drywhisker Surveyor',
    shadowmage: 'Syndicate Conjuror',
  },
  hillsbrad: {
    footpad: 'Syndicate Watchman', yeti: 'Cave Yeti', murloc: 'Torn Fin Coastrunner', naga: 'Daggerspine Shorestalker', gnoll: 'Mudsnout Gnoll', lioness: 'Mountain Lion',
    spiderlurker: 'Giant Moss Creeper', tideseer: 'Torn Fin Oracle', gnollmystic: 'Mudsnout Shaman', shadowmage: 'Syndicate Shadow Mage',
    spectralfootman: 'Cursed Paladin', ghostlypriest: 'Condemned Cleric', phantommage: 'Writhing Mage',
  },
  alterac: {
    ogre: 'Crushridge Ogre', murloc: 'Vile Fin Lakestalker', lioness: 'Mountain Lion', spiderlurker: 'Giant Moss Creeper', pactwarlock: 'Argus Shadow Mage',
    tideseer: 'Vile Fin Tidecaller', footpad: 'Dalaran Worker', rockelemental: 'Elemental Slave', ogremage: 'Crushridge Mage', shadowmage: 'Syndicate Wizard',
  },
  hinterlands: {
    foresttroll: 'Vilebranch Headhunter', scalebane: 'Verdantine Boughguard', wyrmkin: 'Verdantine Oracle', turtle: 'Saltwater Snapjaw', spider: 'Witherbark Broodguard',
    dragonspawn: 'Verdantine Tree Warder', wolf: 'Vilebranch Raiding Wolf', foresttrollaxe: 'Vilebranch Axe Thrower', foresttrollhexer: 'Vilebranch Witch Doctor',
  },
  silverpine: {
    gnoll: 'Rot Hide Gladerunner', murloc: 'Vile Fin Lakestalker', worgen: 'Moonrage Glutton', spiderlurker: 'Moss Stalker', minion: 'Ravenclaw Guardian',
    worg: 'Mottled Worg', bear: 'Ferocious Grizzled Bear', zombie: 'Rot Hide Brute', fencreeper: 'Mist Creeper', waterelemental: 'Corrupt Water Spirit',
    tideseer: 'Vile Fin Tidecaller', frenzy: 'Lake Frenzy', ghoul: 'Ravenclaw Slave', brute: 'Ravenclaw Champion', gnollbrute: 'Rot Hide Savage',
    gnollmystic: 'Rot Hide Mystic', worgencaster: 'Moonrage Whitescalp',
  },
  tirisfal: {
    crusader: 'Scarlet Zealot', minion: 'Rattlecage Skeleton', murloc: 'Vile Fin Muckdweller', spider: 'Night Web Spider', banshee: 'Wailing Ancestor',
    worg: 'Cursed Darkhound', bat: 'Vampiric Duskbat', wolf: 'Ragged Scavenger', gnoll: 'Rot Hide Gnoll', tideseer: 'Vile Fin Minor Oracle',
    scarletpeasant: 'Tirisfal Farmer', brute: 'Cracked Skull Soldier', inquisitor: 'Scarlet Friar', skelmage: 'Darkeye Bonecaster',
  },
  plague: {
    banshee: 'Hungering Wraith', crusader: 'Scarlet Paladin', ghoul: 'Searing Ghoul', minion: 'Skeletal Acolyte', zombie: 'Rotting Cadaver', bogbeast: 'Rotting Behemoth',
    spiderlurker: 'Venom Mist Lurker', ooze: 'Vile Slime', wolf: 'Diseased Wolf', spider: 'Plague Lurker', abomination: 'Rotting Behemoth', grub: 'Carrion Lurker',
    brute: 'Skeletal Executioner', inquisitor: 'Scarlet Invoker', skelmage: 'Skeletal Sorcerer',
  },
  epl: {
    crusader: 'Scarlet Praetorian', zombie: 'Mossflayer Zombie', mosscannibal: 'Mossflayer Shadowhunter', cryptfiend: 'Crypt Slayer', necromancer: 'Death Singer',
    mossflayer: 'Dread Weaver', minion: 'Scourge Champion', waterelemental: 'Blighted Surge', bat: 'Noxious Plaguebat', ooze: 'Living Decay', ghoul: 'Cannibal Ghoul',
    skelmage: 'Cursed Mage', spectralfootman: 'Spectral Corpse', gargoyle: 'Putrid Gargoyle', brute: 'Scourge Warder', inquisitor: 'Scarlet Cleric', nightwing: 'Monstrous Plaguebat',
  },
  badlands: {
    ironguard: 'Shadowforge Warrior', trogg: 'Stonevault Bonesnapper', ogre: 'Dustbelcher Ogre', blackwhelp: 'Scalding Whelp', canyonwolf: 'Crag Coyote',
    lioness: 'Ridge Huntress', wargolem: 'Stone Golem', firebinder: 'Shadowforge Chanter', troggcaster: 'Stonevault Shaman', dragonspawn: 'Scorched Guardian',
    blackdrake: 'Scorched Guardian', lion: 'Ridge Stalker Patriarch', ogremage: 'Dustbelcher Ogre Mage', roc: 'Giant Buzzard',
  },
  searinggorge: {
    orc: 'Scarshield Grunt', ironguard: 'Dark Iron Slaver', spider: 'Glassweb Spider', duskzealot: 'Twilight Fire Guard', waterelemental: 'Muck Splash',
    golemling: 'Magma Elemental', woodbandit: 'Shadowsilk Poacher', wargolem: 'Heavy War Golem', tarantula: 'Greater Lava Spider', gnoll: 'Slave Worker',
    sailback: 'Incendosaur',
  },
  peaks: {
    ogre: 'Firegut Ogre', ironguard: 'Thaurissan Spy', golemling: 'Flamekin Torcher', orc: 'Blackrock Slayer', dragonspawn: 'Flamescale Dragonspawn',
    wyrmkin: 'Flamescale Wyrmkin', wargolem: 'War Reaver', blackwhelp: 'Black Broodling', scorpid: 'Deathlash Scorpid', worg: 'Ember Worg',
    firebinder: 'Thaurissan Firewalker', ogremage: 'Firegut Ogre Mage',
  },
  swamp: {
    troll: 'Cursed Atal\'ai', murloc: 'Marsh Inkspewer', fencreeper: 'Tangled Horror', spiderlurker: 'Deathstrike Tarantula', mossflayer: 'Mummified Atal\'ai',
    scalebane: 'Scalebane Captain', whelp: 'Dreaming Whelp', panther: 'Shadow Panther', dragonspawn: 'Elder Dragonkin', crab: 'Silt Crawler',
    crocolisk: 'Sawtooth Crocolisk', wyrmkin: 'Wyrmkin Dreamwalker', tideseer: 'Marsh Oracle', snake: 'Murk Spitter', frenzy: 'Sawfin Frenzy',
    trollhexer: "Atal'ai Priest",
  },
  blastedlands: {
    pactwarlock: 'Shadowsworn Cultist', ogre: 'Dreadmaul Ogre', felguard: 'Felguard Elite', hyena: 'Starving Snickerfang', scorpid: 'Scorpok Stinger',
    boar: 'Ashmane Boar', basilisk: 'Redstone Crystalhide', vulture: 'Black Slayer', pactenforcer: 'Shadowsworn Thug', helboar: 'Helboar',
    ogremage: 'Dreadmaul Ogre Mage',
  },
  deadwind: {
    banshee: 'Wailing Spectre', phantomguest: 'Unliving Resident', spectralpatron: 'Damned Soul', ogremage: 'Deadwind Ogre Mage', ogre: 'Deadwind Brute',
    vulture: 'Sky Shadow', pactwarlock: 'Deadwind Warlock', zombie: 'Unliving Caretaker',
  },
  jungle: {
    troll: 'Bloodscalp Warrior', woodbandit: 'Kurzen Jungle Fighter', zombie: 'Zanzil Zombie', goblin: 'Venture Co. Miner', ogre: 'Mosh\'Ogg Warmonger',
    naga: 'Naga Explorer', raptor: 'Stranglethorn Raptor', murloc: 'Murkgill Warrior', panther: 'Shadowmaw Panther', basilisk: 'Ironjaw Basilisk',
    waterelemental: 'Lesser Water Elemental', tideseer: 'Saltscale Oracle', frenzy: 'Sharptooth Frenzy', banditmage: 'Kurzen Medicine Man',
    goblincaster: 'Venture Co. Tinkerer', hobgoblin: 'Venture Co. Foreman', ogremage: "Mosh'Ogg Spellcrafter",
  },
  teldrassil: {
    furbolg: 'Gnarlpine Warrior', imp: 'Grell', spiderlurker: 'Webwood Spider', treant: 'Timberling Bark Ripper', frostsaber: 'Nightsaber', boar: 'Young Thistle Boar',
    furbolgshaman: 'Gnarlpine Shaman', voidwalker: 'Shadow Sprite',
  },
  darkshore: {
    banshee: 'Writhing Highborne', naga: 'Stormscale Myrmidon', pactwarlock: 'Dark Strand Fanatic', moonkin: 'Raging Moonkin', furbolg: 'Blackwood Warrior',
    murloc: 'Greymist Coastrunner', imp: 'Wild Grell', duskdoomsayer: 'Twilight Disciple', crab: 'Tide Crawler', bear: 'Thistle Bear', strider: 'Foreststrider',
    frostsaber: 'Moonstalker', wargolem: 'Cracked Golem', threshadon: 'Darkshore Thresher', nagacaster: 'Wrathtail Priestess', pactenforcer: 'Jaedenar Enforcer',
    furbolgshaman: 'Blackwood Totemic', tideseer: 'Greymist Seer', duskzealot: 'Twilight Thug', rockelemental: 'Stone Behemoth', satyr: 'Fallenroot Satyr',
  },
  moonwood: {
    furbolg: 'Foulweald Warrior', satyr: 'Bleakheart Trickster', treant: 'Shadethicket Bark Ripper', murloc: 'Saltspittle Puddlejumper', naga: 'Wrathtail Myrmidon',
    pactwarlock: 'Dark Strand Cultist', waterelemental: 'Befouled Water Elemental', succubus: 'Mannoroc Lasher', infernal: 'Searing Infernal',
    felguard: 'Roaming Felguard', worgen: 'Terrowulf Fleshripper', scalebane: 'Emeraldon Boughguard', wolf: 'Ghostpaw Runner', banshee: 'Highborne Apparition',
    bear: 'Ashenvale Bear', felhound: 'Legion Hound', crab: 'Spined Crawler', spiderlurker: 'Wildthorn Stalker', ooze: 'Rotting Slime',
    furbolgshaman: 'Foulweald Totemic', satyrcaster: 'Xavian Hellcaller', treantcaster: 'Shadethicket Wood Shaper', tideseer: 'Blackfathom Oracle',
    nagacaster: 'Wrathtail Priestess', pactenforcer: 'Dark Strand Enforcer', worgencaster: 'Terrowulf Shadow Weaver', wyrmkin: 'Emeraldon Oracle',
    dragonspawn: 'Emeraldon Tree Warder', faerie: 'Blink Dragon',
  },
  canyons: {
    harpy: 'Bloodfury Harpy', tauren: 'Grimtotem Ruffian', kobold: 'Windshear Digger', goblin: 'Venture Co. Logger', spiderlurker: 'Deepmoss Venomspitter',
    wyvern: 'Pridewing Wyvern', jadeooze: 'Sap Beast', panther: 'Twilight Runner', thunderlizard: 'Elder Thunder Lizard', stag: 'Antlered Courser',
    golemling: 'Rogue Flame Spirit', basilisk: 'Blackened Basilisk', harpycaster: 'Bloodfury Windcaller', taurencaster: 'Grimtotem Sorcerer',
    rockcaller: 'Windshear Geomancer', trogg: 'Gogger Geomancer', chimaera: 'Fledgling Chimaera', goblincaster: 'Venture Co. Deforester',
    rockelemental: 'Enraged Stone Spirit', treant: 'Blackened Ancient',
  },
  barrens: {
    goblin: 'Venture Co. Worker', harpy: 'Witchwing Slayer', quilboar: 'Bristleback Hunter', buccaneer: 'Southsea Brigand', crocolisk: 'Dreadmaw Crocolisk',
    strider: 'Greater Plainstrider', lioness: 'Savannah Prowler', thunderlizard: 'Cliff Stormer', raptor: 'Sunscale Screecher', turtle: 'Oasis Snapjaw',
    windserpent: 'Greater Thunderhawk', hyena: 'Hecklefang Hyena', centaurcaster: 'Kolkar Stormer', centaurbrute: 'Galak Mauler', harpycaster: 'Witchwing Harpy',
    earthcaller: 'Bristleback Geomancer', grub: 'Silithid Grub', ooze: 'Devouring Ectoplasm', pactenforcer: 'Burning Blade Bruiser', snake: 'Deviate Lurker',
    silithidreaver: 'Silithid Creeper', skycoil: 'Thunderhawk Cloudscraper',
  },
  durotar: {
    quilboar: 'Razormane Battleguard', pactwarlock: 'Burning Blade Fanatic', imp: 'Vile Familiar', harpy: 'Dustwind Harpy', boar: 'Elder Mottled Boar',
    centaur: 'Kolkar Drudge', scorpid: 'Clattering Scorpid', crab: 'Surf Crawler', crocolisk: 'Dreadmaw Crocolisk', golemling: 'Fire Spirit',
    raptor: 'Bloodtalon Taillasher', pactenforcer: 'Burning Blade Thug', harpycaster: 'Dustwind Storm Witch', earthcaller: 'Razormane Dustrunner', felhound: 'Felstalker',
  },
  mulgore: {
    goblin: 'Venture Co. Worker', harpy: 'Windfury Matriarch', quilboar: 'Bristleback Quilboar', gnoll: 'Palemane Tanner', lioness: 'Flatland Prowler',
    boar: 'Bristleback Battleboar', canyonwolf: 'Prairie Wolf', kodo: 'Kodo Bull', vulture: 'Taloned Swoop', harpycaster: 'Windfury Sorceress',
    earthcaller: 'Bristleback Shaman', gnollmystic: 'Palemane Skinner', hobgoblin: 'Venture Co. Taskmaster', roc: 'Swoop',
  },
  thousandneedles: {
    centaur: 'Galak Wrangler', tauren: 'Grimtotem Bandit', harpy: 'Screeching Harpy', silithid: 'Silithid Searcher', basilisk: 'Saltstone Crystalhide',
    quilboar: 'Razorfen Battleguard', turtle: 'Sparkleshell Snapper', windserpent: 'Elder Cloud Serpent', hyena: 'Pesterhide Hyena', scorpid: 'Scorpid Terror',
    rockelemental: 'Thundering Boulderkin', lioness: 'Needles Cougar', vulture: 'Salt Flats Vulture', kobold: 'Gravelsnout Kobold', centaurcaster: 'Galak Windchaser',
    centaurbrute: 'Galak Mauler', harpycaster: 'Screeching Windcaller', silithidreaver: 'Silithid Invader', earthcaller: 'Razorfen Thornweaver',
    waterelemental: 'Boiling Elemental', lynx: 'Crag Stalker', airelemental: 'Swirling Vortex', roc: 'Salt Flats Scavenger', rockcaller: 'Gravelsnout Surveyor',
  },
  desolace: {
    satyr: 'Hatefury Betrayer', centaur: 'Gelkis Stamper', pactwarlock: 'Burning Blade Felsworn', zombie: 'Undead Ravager', centaurghost: 'Ghostly Marauder',
    naga: 'Slitherblade Myrmidon', kodo: 'Aged Kodo', vulture: 'Dread Swoop', makrura: 'Drysnap Pincer', succubus: 'Nether Maiden', scorpid: 'Scorpashi Snapper',
    basilisk: 'Gritjaw Basilisk', felhound: 'Ley Hunter', thunderlizard: 'Raging Thunder Lizard', satyrcaster: 'Hatefury Hellcaller',
    satyrrogue: 'Hatefury Shadowstalker', centaurcaster: 'Gelkis Windchaser', pactenforcer: 'Burning Blade Reaver', nagacaster: 'Slitherblade Sea Witch',
    airelemental: 'Whirlwind Shredder', felguard: 'Doomwarder Captain', infernal: 'Lesser Infernal', necromancer: 'Outcast Necromancer',
    rockelemental: 'Shadowshard Rumbler', crab: 'Enraged Reef Crawler', hyena: 'Magram Bonepaw', roc: 'Dread Ripper',
  },
  forest: {
    gnoll: 'Woodpaw Reaver', ogre: 'Gordunni Brute', harpy: 'Northspring Harpy', tauren: 'Grimtotem Raider', silithid: 'Zukk\'ash Tunneler', yeti: 'Feral Scar Yeti',
    giant: 'Land Walker', wyrmkin: 'Jademir Oracle', dragonspawn: 'Jademir Tree Warder', waterelemental: 'Sea Spray', gorilla: 'Groddoc Ape', hyena: 'Rabid Longtooth',
    wolf: 'Longtooth Runner', scalebane: 'Jademir Boughguard', bear: 'Ironfur Bear', gnollmystic: 'Woodpaw Mystic', gnollbrute: 'Woodpaw Alpha',
    harpycaster: 'Northspring Windcaller', taurencaster: 'Grimtotem Naturalist', silithidwasp: 'Zukk\'ash Wasp', faerie: 'Sprite Dragon', ogremage: 'Gordunni Ogre Mage',
    silithidreaver: "Zukk'ash Worker", silverback: 'Groddoc Thunderer', treant: 'Cursed Sycamore', windserpent: 'Rogue Vale Screecher',
  },
  dustwallow: {
    murloc: 'Mirefin Muckdweller', spiderlurker: 'Darkfang Spider', makrura: 'Muckshell Scrabbler', blackwhelp: 'Searing Hatchling', raptor: 'Bloodfen Raptor',
    ooze: 'Swamp Ooze', crocolisk: 'Drywallow Snapper', wyrmkin: 'Firemane Flamecaller', scalebane: 'Firemane Scalebane', dragonspawn: 'Firemane Scout',
    turtle: 'Mudrock Spikeshell', threshadon: 'Young Murk Thresher', tideseer: 'Mirefin Oracle', makrurabrute: 'Muckshell Razorclaw', durnholde: 'Theramore Deserter',
    fencreeper: 'Withervine Rager', spider: 'Darkmist Spider', windserpent: 'Noxious Flayer', naga: 'Strashaz Warrior', nagacaster: 'Strashaz Siren', hydra: 'Strashaz Hydra',
  },
  desert: {
    silithid: 'Hazzali Wasp', buccaneer: 'Southsea Freebooter', ogre: 'Dunemaul Enforcer', sandtroll: 'Sandfury Hideskinner', fencreeper: 'Thistleshrub Dew Collector',
    hyena: 'Blisterpaw Hyena', turtle: 'Steeljaw Snapper', vulture: 'Fire Roc', seagiant: 'Coast Strider', basilisk: 'Glasshide Gazer', scorpid: 'Scorpid Dunestalker',
    silithidreaver: 'Hazzali Tunneler', giant: 'Dune Smasher', airelemental: 'Gusting Vortex', ogremage: 'Dunemaul Ogre Mage', rockelemental: 'Land Rager',
    sandtrollhexer: 'Sandfury Firecaller',
  },
  crater: {
    silithid: 'Gorishi Worker', gorilla: 'Un\'Goro Stomper', lasher: 'Bloodpetal Flayer', golemling: 'Scorching Elemental', pterrordax: 'Frenzied Pterrordax',
    trex: 'Ironhide Devilsaur', thunderlizard: 'Plated Stegodon', ooze: 'Glutinous Ooze', rockelemental: 'Stone Guardian', silithidreaver: 'Gorishi Reaver',
    silithidwasp: 'Gorishi Wasp', silverback: "Un'Goro Thunderer",
  },
  silithus: {
    silithid: 'Hive\'Ashi Worker', duskdoomsayer: 'Twilight Geolord', spectralfootman: 'Tortured Sentinel', airelemental: 'Dust Stormer', rockelemental: 'Desert Rumbler',
    scorpid: 'Stonelash Flayer', tarantula: 'Sand Skitterer', borer: 'Dredge Striker', spider: 'Rock Stalker', drake: 'Brood of Nozdormu',
    silithidreaver: 'Hive\'Zora Reaver', silithidwasp: 'Hive\'Zora Wasp',
  },
  cove: {
    naga: 'Spitelash Myrmidon', furbolg: 'Timbermaw Ursa', satyr: 'Legashi Satyr', banshee: 'Highborne Apparition', makrura: 'Arkkoran Clacker',
    wyrmkin: 'Draconic Mageweaver', hippogryph: 'Thunderhead Hippogryph', scalebane: 'Blue Scalebane', giant: 'Cliff Walker', murloc: 'Arkkoran Muckdweller',
    stag: 'Mosshoof Stag', seagiant: 'Son of Arkkoroc', turtle: 'Coralshell Lurker', spiderlurker: 'Timberweb Recluse', nagacaster: 'Spitelash Siren',
    furbolgshaman: 'Timbermaw Shaman', satyrcaster: 'Legashi Hellcaller', satyrrogue: 'Legashi Rogue', makrurabrute: 'Makrinni Razorclaw', tideseer: 'Arkkoran Oracle',
    bloodelfcaster: 'Blood Elf Surveyor', hydra: 'Wavethrasher', chimaera: 'Mistwing Rogue', dragonspawn: 'Blue Dragonspawn', ooze: 'Forest Ooze',
  },
  felwood: {
    deadfurbolg: 'Deadwood Avenger', pactwarlock: 'Jaedenar Darkweaver', satyr: 'Jadefire Felsworn', furbolg: 'Deadwood Den Watcher', voidwalker: 'Entropic Beast',
    waterelemental: 'Toxic Horror', plaguebear: 'Angerclaw Bear', wolf: 'Felpaw Wolf', felhound: 'Jaedenar Hound', owl: 'Ironbeak Hunter', infernal: 'Infernal Sentry',
    pactenforcer: 'Jaedenar Enforcer', satyrcaster: 'Jadefire Hellcaller', satyrrogue: 'Jadefire Rogue', felguard: 'Jaedenar Legionnaire',
  },
  snow: {
    owlbeast: 'Crazed Owlbeast', banshee: 'Suffering Highborne', yeti: 'Ice Thistle Yeti', wyrmkin: 'Cobalt Wyrmkin', furbolg: 'Winterfall Den Watcher',
    giant: 'Frostmaul Giant', whelp: 'Cobalt Broodling', bear: 'Shardtooth Bear', felhound: 'Hederine Manastalker', chimaera: 'Chillwind Ravager',
    owl: 'Winterspring Owl', succubus: 'Hederine Initiate', scalebane: 'Cobalt Scalebane', furbolgshaman: 'Winterfall Shaman',
  },
  moonglade: {
    silvermane: 'Minion of Omen',
  },
  ragefire: {
    trogg: 'Ragefire Trogg', golemling: 'Molten Elemental', pactwarlock: 'Searing Blade Cultist', pactenforcer: 'Searing Blade Enforcer',
    borer: 'Earthborer', troggcaster: 'Ragefire Shaman',
  },
  wailingcaverns: {
    raptor: 'Deviate Ravager', snake: 'Deviate Viper', crocolisk: 'Deviate Crocolisk', ooze: 'Evolving Ectoplasm', lasher: 'Deviate Lasher', bogbeast: 'Deviate Shambler',
    windserpent: 'Deviate Dreadfang',
  },
  cave: {
    woodbandit: 'Defias Overseer', goblin: 'Goblin Engineer', shredder: 'Sneed\'s Shredder', banditmage: 'Defias Evoker', buccaneer: 'Defias Pirate',
    goblincaster: 'Goblin Engineer',
  },
  shadowfang: {
    worgen: 'Shadowfang Ragetooth', zombie: 'Lupine Horror', worg: 'Slavering Worg', spectralfootman: 'Haunted Servitor', bat: 'Vile Bat', worgencaster: 'Shadowfang Moonwalker',
    voidwalker: 'Arugal\'s Voidwalker',
  },
  blackfathom: {
    murloc: 'Blindlight Murloc', naga: 'Blackfathom Myrmidon', turtle: 'Aku\'mai Snapjaw', crab: 'Snapping Crustacean', satyr: 'Fallenroot Satyr',
    duskdoomsayer: 'Twilight Aquamancer', duskzealot: 'Twilight Reaver', waterelemental: 'Aku\'mai Servant', tideseer: 'Blindlight Oracle',
    nagacaster: 'Blackfathom Sea Witch', satyrcaster: 'Fallenroot Hellcaller', satyrrogue: 'Fallenroot Shadowstalker',
    threshadon: 'Deep Pool Threshfin',
  },
  stockade: {
    woodbandit: 'Defias Prisoner', footpad: 'Defias Captive', banditmage: 'Defias Insurgent', ironguard: 'Dark Iron Insurgent',
  },
  gnomeregan: {
    trogg: 'Irradiated Pillager', gnome: 'Leprous Defender', ooze: 'Irradiated Slime', gnometank: 'Irradiated Mechano-Tank',
    ironguard: 'Dark Iron Agent', troggcaster: 'Caverndeep Reaver',
  },
  razorfenkraul: {
    quilboar: 'Razorfen Warrior', earthcaller: 'Razorfen Earthbreaker', bat: 'Kraul Bat',
    nightwing: 'Greater Kraul Bat',
  },
  scarletgraveyard: {
    crusader: 'Scarlet Scryer', inquisitor: 'Scarlet Torturer', zombie: 'Anguished Dead', ghoul: 'Anguished Dead', minion: 'Fallen Champion',
    banshee: 'Haunting Phantasm',
  },
  scarletlibrary: {
    crusader: 'Scarlet Monk', wolf: 'Scarlet Tracking Hound', inquisitor: 'Scarlet Adept',
  },
  scarletarmoury: {
    crusader: 'Scarlet Myrmidon', inquisitor: 'Scarlet Evoker', wolf: 'Scarlet Tracking Hound',
  },
  scarletcathedral: {
    crusader: 'Scarlet Centurion',
  },
  razorfendowns: {
    quilboar: 'Death\'s Head Geomancer', minion: 'Splinterbone Skeleton', skelmage: 'Splinterbone Captain', ghoul: 'Boneflayer Ghoul', zombie: 'Withered Warrior',
    abomination: 'Glutton', plagueboar: 'Battle Boar Horror', necromancer: 'Thuzadin Necromancer', spider: 'Tomb Reaver', cryptfiend: 'Tomb Fiend',
    earthcaller: 'Death\'s Head Necromancer',
    banshee: 'Frozen Soul', brute: 'Splinterbone Centurion',
  },
  uldaman: {
    ironguard: 'Shadowforge Ruffian', trogg: 'Stonevault Brawler', firebinder: 'Shadowforge Darkcaster', bat: 'Shrike Bat', scorpid: 'Cleft Scorpid',
    basilisk: 'Jadespine Basilisk', rockelemental: 'Stone Steward', wargolem: 'Ancient Stone Keeper', troggcaster: 'Stonevault Oracle',
  },
  zulfarak: {
    sandtroll: 'Sandfury Blood Drinker', zombie: 'Zul\'Farrak Zombie', basilisk: 'Sul\'lithuz Broodling',
    serpent: 'Sandfury Guardian',
  },
  maraudon: {
    satyr: 'Putridus Trickster', centaur: 'Spirit of Maraudos', lasher: 'Constrictor Vine', ooze: 'Noxious Slime', satyrcaster: 'Putridus Shadowstalker',
    imp: 'Poison Sprite', rockelemental: 'Deeprot Stomper', borer: 'Deep Borer', crocolisk: 'Subterranean Diemetradon', giant: 'Primordial Behemoth',
    dryad: 'Sister of Celebrian', leafent: 'Corrupt Force of Nature', fencreeper: 'Cavern Lurker', grub: 'Vile Larva', hydra: 'Thessala Hydra', satyrrogue: 'Putridus Shadowstalker', treant: 'Deeprot Stomper', treantcaster: 'Deeprot Tangler', turtle: 'Stolid Snapjaw',
  },
  sunkentemple: {
    troll: 'Atal\'ai Warrior', trollhexer: 'Atal\'ai Witch Doctor', mossflayer: 'Atal\'ai Corpse Eater', whelp: 'Nightmare Whelp', wyrmkin: 'Nightmare Wyrmkin',
    scalebane: 'Nightmare Scalebane', grub: 'Slime Maggot', ooze: 'Saturated Ooze',
    borer: 'Murk Worm', mosscannibal: 'Atal\'ai Corpse Eater', windserpent: 'Hakkari Frostwing',
  },
  blackrockdepths: {
    ironguard: 'Anvilrage Guardsman', duskzealot: 'Twilight Bodyguard', borer: 'Dredge Worm', wargolem: 'Ragereaver Golem', golemling: 'Blazing Fireguard',
    firebinder: 'Twilight Emissary',
    duskdoomsayer: 'Twilight Emissary',
  },
  lowerblackrock: {
    orc: 'Scarshield Legionnaire', scarab: 'Spire Scarab', ogre: 'Spirestone Enforcer', trollhexer: 'Smolderthorn Witch Doctor', orccaster: 'Blackhand Dreadweaver',
    spider: 'Spire Spider', worg: 'Bloodaxe Worg', ogremage: 'Spirestone Ogre Magus', troll: 'Smolderthorn Axe Thrower',
    scorpid: 'Spire Scorpid', trollaxe: 'Smolderthorn Axe Thrower',
  },
  upperblackrock: {
    orc: 'Blackhand Elite', firebinder: 'Blackhand Incarcerator', blackwhelp: 'Rookery Whelp', orccaster: 'Blackhand Summoner', dragonspawn: 'Rage Talon Dragonspawn',
    wyrmkin: 'Rage Talon Flamescale', drakonid: 'Chromatic Elite Guard', worg: 'Bloodaxe Worg', scalebane: 'Rage Talon Dragon Guard',
  },
  diremauleast: {
    treant: 'Warpwood Treant', satyr: 'Wildspawn Satyr', ogre: 'Gordok Brute', imp: 'Wildspawn Imp', satyrcaster: 'Wildspawn Hellcaller', lasher: 'Whip Lasher',
    satyrrogue: 'Wildspawn Shadowstalker',
  },
  diremaulwest: {
    nightelf: 'Eldreth Sorcerer', apparition: 'Eldreth Spirit', nightelfdruid: 'Eldreth Darter', minion: 'Rotting Highborne', zombie: 'Eldreth Seether',
    treant: 'Petrified Treant',
  },
  diremaulnorth: {
    ogre: 'Gordok Brute', scarab: 'Carrion Swarmer', hyena: 'Gordok Mastiff', ogremage: 'Gordok Mage-Lord',
  },
  crypt: {
    zombie: 'Reanimated Corpse', minion: 'Risen Guard', ghoul: 'Diseased Ghoul', skelmage: 'Risen Bonewarder', abomination: 'Risen Construct',
    banshee: 'Spectral Researcher', whelp: 'Plagued Hatchling',
  },
  stratholmeliving: {
    zombie: 'Ravaged Cadaver', ghoul: 'Plague Ghoul', skelmage: 'Skeletal Berserker', crusader: 'Crimson Guardsman', inquisitor: 'Crimson Priest',
    abomination: 'Bile Spewer',
    phantomguest: 'Spectral Citizen', brute: 'Skeletal Berserker', minion: 'Skeletal Guardian',
  },
  stratholmedead: {
    ghoul: 'Plague Ghoul', minion: 'Skeletal Guardian', cryptfiend: 'Crypt Crawler', banshee: 'Shrieking Banshee', abomination: 'Bile Spewer', zombie: 'Mangled Cadaver',
    skelmage: 'Thuzadin Shadowcaster', gargoyle: 'Rockwing Gargoyle', deathknight: 'Risen Champion',
    abomspewer: 'Venom Belcher', brute: 'Skeletal Berserker', necromancer: 'Thuzadin Necromancer',
  },
  borean: {
    nerubian: 'Nerub\'ar Skitterer', gorloc: 'Gorloc Steam Belcher', kvaldir: 'Skadir Raider', magnataur: 'Magnataur Huntress', shadowmage: 'Beryl Reclaimer',
    brute: 'Ziggurat Defender', zombie: 'Risen Longrunner', snobold: 'Magmoth Forager', waterelemental: 'Steam Rager', necromancer: 'Naxxanar Caster',
    wyrmkin: 'Coldarra Spellbinder', gnomebot: 'Sentry-bot 57-K', mechagnome: 'Fizzcrank Mechagnome', ghoul: 'En\'kilah Ghoul', apparition: 'Vengeful Taunka Spirit',
    buccaneer: 'Northsea Mercenary', stag: 'Marsh Caribou', wolf: 'Tundra Wolf', vulture: 'Carrion Condor', eagle: 'Oil-covered Hawk', abomination: 'Warsong Aberration',
    airelemental: 'Enraged Tempest', flamespitter: 'Scourged Flamespitter', crab: 'Landing Crawler', gargoyle: 'En\'kilah Gargoyle', goblin: 'Goblin Siege Engineer',
    iceelemental: 'Frozen Elemental', manawyrm: 'Arcane Serpent', moth: 'Bloodspore Moth', murloc: 'Winterfin Warrior', taurencaster: 'Bloodspore Firestarter',
    whelp: 'Nexus Drake Hatchling', arachnobot: 'Defendo-tank 66D', compactbot: '55-D Collect-a-tron', harvestgolem: 'Harvest Collector', mammothcalf: 'Mammoth Calf',
    rhinocalf: 'Wooly Rhino Calf', spectralfootman: 'Scourged Footman', turtle: 'Sand Turtle', bogbeast: 'Magic-bound Ancient', minion: 'Brittle Skeleton',
    skelmage: 'Naxxanar Skeletal Mage',
  },
  howlingfjord: {
    eagle: 'Fjord Hawk', worg: 'Dragonflayer Hunting Hound', bogbeast: 'Thornvine Creeper', ironguard: 'Iron Rune Laborer', wolvar: 'Howling Wolvar Lookout',
    murloc: 'Unstable Mur\'ghoul', bat: 'Darkclaw Bat', snobold: 'Gjalerhorn Worker', vargul: 'Risen Vrykul Ancestor', valkyr: 'Val\'kyr Watcher',
    ironrunner: 'Iron Rune Binder', wolf: 'Fanggore Worg', bear: 'Rabid Brown Bear', crab: 'Fjord Crawler', chimaera: 'Frostwing Chimaera', spider: 'Riven Widow',
    tideseer: 'Chillmere Oracle', apparition: 'Iron Rune Sage', buccaneer: 'Crazed Northsea Slaver', fencreeper: 'Thornvine Creeper', footpad: 'Deranged Explorer',
    gargoyle: 'Wildervar Sentry', ghoul: 'Decomposing Ghoul', hippogryph: 'Spotted Hippogryph', brute: 'Putrid Wight', necromancer: 'Necrotech',
    rockelemental: 'Rampaging Earth Elemental', spore: 'Spore', wargolem: 'Iron Rune Destroyer', magnataur: 'Icehollow Behemoth', seal: 'Lion Seal',
    tuskcalf: 'Shoveltusk Calf', vulture: 'Fjord Crow', giant: 'Stone Giant',
  },
  dragonblight: {
    nerubian: 'Anub\'ar Slayer', wolvar: 'Snowfall Glade Reaver', ghoul: 'Mindless Ghoul', jormungar: 'Hulking Jormungar', crusader: 'Onslaught Footman',
    shadowmage: 'Dragonblight Mage Hunter', abomination: 'Hulking Atrocity', mammoth: 'Emaciated Mammoth', manawyrm: 'Arcane Wyrm', apparition: 'Moonrest Highborne',
    magnataur: 'Magnataur Patriarch', waterelemental: 'Corrupted Rager', geist: 'Vengeful Geist', frostwyrm: 'Reanimated Frost Wyrm', drakkari: 'Tormented Drakkari',
    lasher: 'Emerald Lasher', brute: 'Dreadbone Construct', stag: 'Snowfall Elk', vulture: 'Dragonbone Condor', bear: 'Arctic Grizzly', airelemental: 'Whispering Wind',
    deathknight: 'Onslaught Death Knight', frostgiant: 'Crystalline Ice Giant', gargoyle: 'Frenzied Gargoyle', golemling: 'Raging Flame', harpy: 'Coldwind Witch',
    iceelemental: 'Crystalline Ice Elemental', necromancer: 'Burning Depths Necromancer', ram: 'Arctic Ram', stonerevenant: 'Ice Revenant', vargul: 'Angrathar Necrolord',
    wolf: 'Onslaught Bloodhound', zombie: 'Risen Wintergarde Mage', bearcub: 'Arctic Grizzly Cub', drake: 'Emerald Skytalon', gnome: 'Leprous Servant',
    plaguebrewer: 'Scourge Technician', mammothcalf: 'Emaciated Mammoth Calf', scarletpeasant: 'Onslaught Deckhand', spectralfootman: 'Forgotten Peasant',
    tuskarr: 'Deranged Indu\'le Villager', inquisitor: 'Onslaught Raven Priest', minion: 'Dreadbone Invader', skelmage: 'Risen Wintergarde Mage',
  },
  grizzly: {
    furbolg: 'Frostpaw Warrior', drakkari: 'Diseased Drakkari', irondwarf: 'Iron Rune-Smith', vrykul: 'Dragonflayer Huscarl', bear: 'Grizzly Bear',
    zombie: 'Famished Scourge Troll', orc: 'Conquest Hold Berserker', wargolem: 'Lightning Sentry', frostgiant: 'Runed Giant', earthen: 'Earthen Warrior',
    footpad: 'Silverbrook Hunter', ooze: 'Entropic Ooze', stag: 'Tallhorn Stag', serpent: 'Ice Serpent', wolf: 'Fanggore Worg', worg: 'Graymist Hunter',
    furbolgshaman: 'Frostpaw Shaman', ironrunner: 'Iron Rune-Shaper', frostsaber: 'Duskhowl Prowler', goblin: 'Venture Co. Straggler', iceelemental: 'Iceshard Elemental',
    moth: 'Fern Feeder Moth', necromancer: 'Scourge Deathspeaker', threshadon: 'River Thresher', havenhorse: 'Highland Mustang', vrykulseer: 'Dragonflayer Flamebinder',
  },
  zuldrak: {
    geist: 'Blight Geist', nerubian: 'Hath\'ar Necromagus', drakkarioracle: 'Priest of Rhunok', banshee: 'Banshee Soulclaimer', iceelemental: 'Icetouched Earthrager',
    zombie: 'Withered Troll', apparition: 'Lost Drakkari Spirit', ghoul: 'Decaying Ghoul', waterelemental: 'Crazed Water Spirit', basilisk: 'Lurking Basilisk',
    spider: 'Trapdoor Crawler', bat: 'Zul\'Drak Bat', frostsaber: 'Male Frost Leopard', velociraptor: 'Gundrak Raptor', abomination: 'Putrid Abomination',
    mammoth: 'Enraged Mammoth', rockelemental: 'Mossy Rampager', snobold: 'Mam\'toth Disciple', wolvar: 'Rageclaw Berserker', bear: 'Icepaw Bear',
    mossflayer: 'Servant of Drakuru', ooze: 'Blood of Mam\'toth', runeconstruct: 'Guardian of Zim\'Rhuk', shade: 'Blightguard', stormrevenant: 'Altar Warden',
    windserpent: 'Scion of Quetz\'lun', drakkari: 'Drakkari Skullcrusher',
  },
  sholazar: {
    wolvar: 'Frenzyheart Hunter', gorloc: 'Sparktouched Warrior', sapphirewasp: 'Sapphire Hive Drone', ghoul: 'Snowblind Ghoul', goblin: 'Venture Co. Ruffian',
    crocolisk: 'Mangal Crocolisk', mammoth: 'Shattertusk Mammoth', hydra: 'Bittertide Hydra', rhino: 'Shardhorn Rhino', necromancer: 'Cultist Infiltrator',
    rockelemental: 'Lifeblood Elemental', eagle: 'Goretalon Roc', drake: 'Primordial Drake', gorilla: 'Hardknuckle Forager', stormrevenant: 'Storm Revenant',
    harpy: 'Frosthowl Screecher', brute: 'Monstrous Wight', ravager: 'Bonescythe Ravager', stag: 'Longneck Grazer', treant: 'Servant of Freya',
    waterelemental: 'Aqueous Spirit', zombie: 'Risen Reaver', runeconstruct: 'Sholazar Guardian', frostsaber: 'Dreadsaber', giraffe: 'Longneck Grazer',
    silverback: 'Hardknuckle Charger', threshadon: 'Stranded Thresher',
  },
  stormpeaks: {
    irondwarf: 'Stormforged Raider', jormungar: 'Roaming Jormungar', ironrunner: 'Stormforged Magus', vrykulmaiden: 'Brunnhildar Challenger', protodrake: 'Wild Wyrm',
    yeti: 'Icemane Yeti', earthen: 'Earthen Warder', snobold: 'Snowblind Follower', wargolem: 'Library Guardian', ram: 'Tundra Ram', eagle: 'Stormcrest Eagle',
    apparition: 'Niffelem Forefather', vrykulseer: 'Sifreldar Runekeeper', gnoll: 'Snowblind Digger', harpy: 'Frostfeather Screecher', goblin: 'Goblin Sapper',
    arcaneelemental: 'Frostfloe Rift', wolf: 'Frostworg', rhino: 'Ice Steppe Rhino', bear: 'Hyldsmeet Warbear', mammoth: 'Stoic Mammoth',
    harpycaster: 'Frostfeather Witch', airelemental: 'Scion of Storm', spiderlurker: 'Crystalweb Weaver', vrykul: 'Garm Watcher', mechagnome: 'Mechagnome Laborer',
    valkyr: 'Nascent Val\'kyr', goblincaster: 'Copperpot Goon',
  },
  icecrown: {
    vrykul: 'Jotunheim Warrior', vargul: 'Valhalas Vargul', ghoul: 'Decomposed Ghoul', brute: 'Skeletal Footsoldier', zombie: 'Reanimated Crusader',
    necromancer: 'Frostskull Magus', abomination: 'Hulking Horror', apparition: 'Fallen Hero\'s Spirit', valkyr: 'Val\'kyr Taskmistress', whelp: 'Frostbrood Whelp',
    plaguehound: 'Hungering Plaguehound', nerubian: 'Forgotten Depths Slayer', frostwyrm: 'Frostbrood Sentry', jormungar: 'Hungry Jormungar',
    fleshgiant: 'Lumbering Atrocity', wolf: 'Sentry Worg', protodrake: 'Savage Proto-Drake', vrykulmaiden: 'Njorndar Spear-Sister', vrykulseer: 'Mjordin Water Magus',
    crusader: 'Onslaught Harbor Guard', gargoyle: 'Iceskin Sentry', vulture: 'Scourgebeak Fleshripper', wargolem: 'Aldur\'thar Sentry', waterelemental: 'Water Terror',
    bonewhelp: 'Frostbrood Whelp', convertedhero: 'Converted Hero', geist: 'Vile Creeper', plaguebrewer: 'Damned Apothecary', deathstalker: 'Blight Falconer',
    minion: 'Reanimated Miner', shark: 'Ravenous Jaws', voidwalker: 'Enslaved Minion', skelmage: 'Skeletal Archmage',
  },
  crystalsong: {
    apparition: 'Shandaral Warrior Spirit', treant: 'Unbound Ent', satyr: 'Unbound Trickster', arcaneelemental: 'Azure Manabeast', wyrmkin: 'Azure Spellweaver',
    dryad: 'Unbound Dryad', iceelemental: 'Unbound Seer', brute: 'Skeletal Woodcutter', drake: 'Crystal Wyrm', stag: 'Dappled Stag', wolf: 'Sinewy Wolf',
    scalebane: 'Azure Scalebane', satyrcaster: 'Unbound Seer', treantcaster: 'Unbound Ancient',
  },
  wintergrasp: {
    waterelemental: 'Water Revenant', orc: 'Warsong Champion', stonerevenant: 'Earthbound Revenant', lasher: 'Glacial Spirit', rockelemental: 'Chilled Earth Elemental',
    airelemental: 'Whispering Wind', flamerevenant: 'Flame Revenant', golemling: 'Raging Flame', apparition: 'Glacial Spirit', shade: 'Wandering Shadow',
  },
  utgardekeep: {
    vrykul: 'Dragonflayer Ironhelm', vrykulseer: 'Dragonflayer Runecaster', ghoul: 'Tunneling Ghoul', geist: 'Frenzied Geist', worg: 'Savage Worg',
    vrykulmaiden: 'Dragonflayer Heartsplitter',
    protodrake: 'Enslaved Proto-Drake',
  },
  utgardepinnacle: {
    abomination: 'Scourge Hulk', worg: 'Bloodthirsty Tundra Wolf', vrykul: 'Dragonflayer Fanatic', vrykulseer: 'Dragonflayer Seer',
    brute: 'Mindless Servant',
  },
  nexus: {
    wyrmkin: 'Azure Scale-Binder', arcaneelemental: 'Crazed Mana-Surge', whelp: 'Azure Enforcer', frayer: 'Crystalline Frayer', treant: 'Crystalline Protector',
    dragonspawn: 'Azure Warder', drake: 'Azure Skyrazor', footpad: 'Mage Slayer', manawyrm: 'Crazed Mana-Wyrm', treantcaster: 'Crystalline Tender',
  },
  oculus: {
    whelp: 'Azure Ley-Whelp', wyrmkin: 'Azure Spellbinder', dragonspawn: 'Azure Inquisitor', shadowmage: 'Ring-Lord Sorceress', drake: 'Azure Ring Guardian',
  },
  azjolnerub: {
    spiderlurker: 'Skittering Infector', scarab: 'Skittering Swarmer', cryptfiend: 'Anub\'ar Crypt Fiend',
  },
  ahnkahet: {
    spiderlurker: 'Ahn\'kahar Web Winder', nerubian: 'Ahn\'kahar Slasher', scarab: 'Ahn\'kahar Swarmer', geist: 'Bonegrinder', duskdoomsayer: 'Twilight Darkcaster',
    duskzealot: 'Twilight Worshipper', fungalgiant: 'Savage Cave Beast',
    airelemental: 'Bound Air Elemental', golemling: 'Bound Fire Elemental', skelmage: 'Frostbringer', waterelemental: 'Bound Water Elemental',
  },
  draktharon: {
    drakkari: 'Drakkari Guardian', mossflayer: 'Risen Drakkari Warrior', ghoul: 'Ghoul Tormentor', abomination: 'Hulking Corpse', spiderlurker: 'Darkweb Recluse',
    brute: 'Risen Drakkari Soulmage', bat: 'Drakkari Bat', velociraptor: 'Drakkari Gutripper', drakkarioracle: 'Drakkari Shaman',
  },
  violethold: {
    wyrmkin: 'Azure Spellbreaker', dragonspawn: 'Azure Invader', voidwalker: 'Void Sentry', waterelemental: 'Ichor Globule', arakkoa: 'Erekem Guard',
    scalebane: 'Azure Captain',
  },
  gundrak: {
    drakkari: 'Drakkari Lancer', snake: 'Spitting Cobra', waterelemental: 'Living Mojo', drakkarioracle: 'Drakkari Fire Weaver', rhino: 'Drakkari Rhino',
    serpent: 'Unyielding Constrictor',
    frenzy: 'Drakkari Frenzy', runeconstruct: 'Drakkari Golem',
  },
  hallsofstone: {
    irondwarf: 'Dark Rune Warrior', ironrunner: 'Dark Rune Stormcaller',
  },
  hallsoflightning: {
    ironrunner: 'Stormforged Runeshaper', irondwarf: 'Stormforged Tactician', rockelemental: 'Titanium Thunderer', waterelemental: 'Blistering Steamrager',
    stormrevenant: 'Storming Vortex', runeconstruct: 'Hardened Steel Reaver', irongiant: 'Stormforged Giant',
    flamerevenant: 'Unbound Firestorm', golemling: 'Slag',
  },
  culling: {
    zombie: 'Risen Zombie', ghoul: 'Ravenous Ghoul', necromancer: 'Dark Necromancer', infinite: 'Infinite Agent', abomination: 'Patchwork Construct',
    infinitecaster: 'Infinite Adversary', abomspewer: 'Bile Golem',
  },
  forgeofsouls: {
    brute: 'Spectral Warden', necromancer: 'Soulguard Bonecaster', voidwraith: 'Soulguard Watchman', skelmage: 'Soulguard Animator', apparition: 'Spiteful Apparition',
  },
  pitofsaron: {
    necromancer: 'Deathwhisper Necrolyte', minion: 'Wrathbone Laborer', brute: 'Wrathbone Coldwraith', gargoyle: 'Stonespine Gargoyle', geist: 'Geist Ambusher',
    fleshgiant: 'Plagueborn Horror', protodrake: 'Iceborn Proto-Drake', skelmage: 'Wrathbone Sorcerer',
    ghoul: 'Hungering Ghoul',
  },
  hallsofreflection: {
    apparition: 'Tortured Rifleman', ghoul: 'Raging Ghoul', mossflayer: 'Risen Witch Doctor', abomination: 'Lumbering Abomination',
  },
  icecrowncitadel: {
    cryptfiend: 'Nerub\'ar Broodkeeper', gargoyle: 'Spire Gargoyle', orc: 'Kor\'kron Reaver', orccaster: 'Kor\'kron Battle-Mage', fleshgiant: 'Decaying Colossus',
    abomination: 'Blighted Abomination', ymirjar: 'Ymirjar Battle-Maiden', ymirjarseer: 'Ymirjar Frostbinder', geist: 'Vengeful Fleshreaper',
    valkyr: 'Val\'kyr Shadowguard', fleshbeast: 'Blood Beast', ooze: 'Volatile Ooze',
    bonyconstruct: 'Deathbound Ward', brute: 'Ancient Skeletal Soldier',
  },
  trialcrusader: {
    shivarra: 'Mistress of Pain', infernal: 'Felflame Infernal', scarab: 'Swarm Scarab', nerubian: 'Nerubian Burrower',
  },
  obsidiansanctum: {
    talonguard: 'Onyx Sanctum Guardian', wyrmkin: 'Onyx Blaze Mistress', scalebane: 'Onyx Flight Captain', whelp: 'Twilight Whelp', talonwing: 'Onyx Brood General',
  },
  archavon: {
    stonerevenant: 'Archavon Warder', flamerevenant: 'Flame Warder', stormrevenant: 'Tempest Warder',
  },
  rubysanctum: {
    wyrmkin: 'Charscale Invoker', scalebane: 'Charscale Elite', talonguard: 'Charscale Assaulter', talonwing: 'Charscale Commander',
  },
  ulduar: {
    irondwarf: 'Steelforged Defender', runeconstruct: 'Runeforged Sentry', flamerevenant: 'Molten Colossus', ironvrykul: 'Dark Rune Ravager', panther: 'Sanctum Sentry',
    lasher: 'Forest Swarmer', frayer: 'Guardian Lasher', iceelemental: 'Winter Rumbler', jormungar: 'Winter Jormungar', mechagnome: 'Clockwork Sapper',
    duskzealot: 'Twilight Guardian', faceless: 'Faceless Horror', duskdoomsayer: 'Twilight Frost Mage', ironrunner: 'Dark Rune Acolyte', stonerevenant: 'Rubble',
    powerspark: 'Charged Sphere',
  },
  hellfire: {
    felorc: 'Bonechewer Scavenger', ganarg: 'Gan\'arg Servant', windroc: 'Bonestripper Buzzard', felguard: 'Forge Camp Legionnaire', arakkoa: 'Haal\'eshi Talonguard',
    ooze: 'Blistering Oozeling', rockflayer: 'Stonescythe Ambusher', broken: 'Dreghood Brute', apparition: 'Ghostly Denizen', worg: 'Bleeding Hollow Worg',
    brokenseer: 'Dreghood Geomancer', borer: 'Marauding Crust Burster', dreadlord: 'Dreadcaller', felhound: 'Netherhound', imp: 'Flamewaker Imp',
    infernal: 'Infernal Warbringer', moarg: 'Mo\'arg Overseer', succubus: 'Sister of Grief', terrorfiend: 'Terrorfiend', crusader: 'Unyielding Footman',
    shivarra: 'Doomwhisperer', voidwraith: 'Collapsing Voidwalker', arakkoamage: "Haal'eshi Windwalker",
  },
  zangarmarsh: {
    lostone: 'Feralfen Hunter', naga: 'Darkcrest Slaver', bogstrok: 'Bogstrok Clacker', ogre: 'Ango\'rosh Ogre', nagacaster: 'Darkcrest Sorceress',
    sporebat: 'Greater Sporebat', threshadon: 'Marshrock Threshalisk', silithidwasp: 'Umbraglow Stinger', basilisk: 'Ironspine Gazer', ogremage: 'Warmaul Warlock',
    ravager: 'Marshfang Ripper', broken: 'Dreghood Drudge', eel: 'Lagoon Eel', frenzy: 'Mudfin Frenzy',
  },
  terokkar: {
    apparition: 'Lost Spirit', arakkoa: 'Shienor Talonite', bloodelfcaster: 'Firewing Bloodwarder', windroc: 'Bonelasher', worg: 'Timber Worg',
    auchenai: 'Auchenai Initiate', pactwarlock: 'Cabal Skirmisher', auchenaipriest: 'Auchenai Death-Speaker', ravager: 'Razorthorn Ravager',
    ogremage: 'Gordunni Elementalist', ogre: 'Gordunni Back-Breaker', clefthoof: 'Decrepit Clefthoof', spiderlurker: 'Dreadfang Lurker', basilisk: 'Dampscale Basilisk',
    scorpid: 'Scorpid Bonecrawler', etherealcaster: 'Ethereal Arcanist', brokenseer: 'Wrekt Seer', fungalgiant: 'Marsh Lurker', brute: 'Broken Skeleton',
    treant: 'Infested Root-Walker', eel: 'Shimmerscale Eel', felguard: 'Illidari Shocktrooper', lostone: 'Tuurem Hunter', zombie: 'Vengeful Husk',
    bloodelf: 'Firewing Defender', borer: 'Bone Crawler', pactenforcer: 'Shadowy Executioner',
  },
  nagrand: {
    pactwarlock: 'Kil\'sorrow Deathsworn', windroc: 'Ravenous Windroc', waterelemental: 'Lake Spirit', ogre: 'Boulderfist Warrior', rockelemental: 'Enraged Crusher',
    brokenseer: 'Vir\'aani Arcanist', lostone: 'Windyreed Wretch', ogremage: 'Boulderfist Mage', worg: 'Dark Worg', airelemental: 'Dust Howler', felguard: 'Terrorguard',
    moarg: 'Mo\'arg Engineer', ooze: 'Muck Spawn', orcspirit: 'Agitated Orc Spirit', rhinocalf: 'Clefthoof Calf', voidwalker: 'Voidspawn',
  },
  bladesedge: {
    moth: 'Mature Silkwing', arakkoa: 'Grishna Falconwing', ogre: 'Bladespire Brute', ravager: 'Gore-Scythe Ravager', netherdrake: 'Lesser Nether Drake',
    ogremage: 'Bladespire Shaman', felguard: 'Wrath Corruptor', netherray: 'Aether Ray', ethereal: 'Unbound Ethereal', felhound: 'Felhound Defender',
    arakkoamage: 'Ancient Raven-Priest', borer: 'Greater Crust Burster', helboar: 'Shard-Hide Boar', golemling: 'Searing Elemental', raptor: 'Bladespire Raptor',
    basilisk: 'Scalded Basilisk', frostsaber: 'Grovestalker Lynx', worg: 'Bloodmaul Dire Wolf', etherealcaster: 'Bash\'ir Arcanist', blackwhelp: 'Wyrmcult Blackwhelp',
    ganarg: 'Gan\'arg Underling', imp: 'Scorch Imp', infernal: 'Abyssal Flamebringer', manawyrm: 'Phase Wyrm', moarg: 'Deathforge Technician',
    serpent: 'Scalewing Serpent', treant: 'Raven\'s Wood Leafbeard', windroc: 'Vekh\'nir Dreadhawk', beholder: 'Death\'s Watch', chimaera: 'Bladewing Bloodletter',
    pactwarlock: 'Fel Corrupter', spiderlurker: 'Cavern Crawler', woodbandit: 'Wyrmcult Hewer', warpstalker: 'Ridgespine Stalker',
  },
  netherstorm: {
    bloodelfcaster: 'Sunfury Nethermancer', ethereal: 'Zaxxis Raider', manawyrm: 'Phase Hunter', lasher: 'Farahlon Lasher', ganarg: 'Gan\'arg Engineer',
    arcaneelemental: 'Mana Wraith', warpstalker: 'Warp Chaser', felhound: 'Hound of Culuthas', apparition: 'Disembodied Protector', terrorfiend: 'Congealed Void Horror',
    moarg: 'Mo\'arg Warp-Master', frostsaber: 'Ripfang Lynx', raptor: 'Scythetooth Raptor', ooze: 'Seeping Sludge', basilisk: 'Craghide Basilisk',
    crocolisk: 'Barbscale Crocolisk', doomguard: 'Felblade Doomguard', felguard: 'Wrathbringer', moth: 'Shimmerwing Moth', netherdrake: 'Nether Drake',
    rockelemental: 'Sundered Rumbler', rockflayer: 'Shaleskin Flayer', talbuk: 'Talbuk Doe', beholder: 'Eye of Culuthas', fleshbeast: 'Fleshfiend',
    shivarra: 'Daughter of Destiny', phantommage: 'Kirin\'Var Apprentice',
  },
  shadowmoon: {
    bloodelf: 'Eclipsion Soldier', felorc: 'Shadowmoon Slayer', rockflayer: 'Overmine Flayer', broken: 'Ashtongue Warrior', infernal: 'Dormant Infernal',
    felguard: 'Illidari Overseer', orc: 'Dragonmaw Enforcer', brokenseer: 'Ashtongue Shaman', naga: 'Coilskar Myrmidon', helboar: 'Domesticated Felboar',
    sailback: 'Felfire Diemetradon', netherdrake: 'Mature Netherwing Drake', ganarg: 'Gan\'arg Technician', moarg: 'Mo\'arg Weaponsmith', owl: 'Shadowwing Owl',
    ooze: 'Black Blood of Draenor', scorpid: 'Scorchshell Pincer', bloodelfcaster: 'Eclipsion Spellbinder', felorccaster: 'Shadowmoon Darkweaver',
    orccaster: 'Dragonmaw Shaman', nagacaster: 'Coilskar Siren', arakkoa: 'Dark Conclave Talonite', borer: 'Nethermine Burster', dreadlord: 'Dreadwarden',
    frostsaber: 'Blackwind Sabercat', imp: 'Deathforge Imp', netherray: 'Netherskate', pactwarlock: 'Shadow Council Felsworn', ravager: 'Nethermine Ravager',
    rockelemental: 'Son of Corok', satyr: 'Shadowhoof Summoner', serpent: 'Coilskar Cobra', terrorfiend: 'Mutant Horror', airelemental: 'Enraged Air Spirit',
    blackdrakonid: 'Shadowsworn Drakonid', elekk: 'Elekk Demolisher', golemling: 'Enraged Fire Spirit', waterelemental: 'Enraged Water Spirit',
    chimaera: 'Vilewing Chimaera',
  },
  ramparts: {
    felorc: 'Bonechewer Ravener', felorccaster: 'Bleeding Hollow Darkcaster',
  },
  bloodfurnace: {
    felorccaster: 'Shadowmoon Warlock', felorc: 'Laughing Skull Rogue', imp: 'Hellfire Imp', felguard: 'Felguard Brute',
  },
  shatteredhalls: {
    felorc: 'Shattered Hand Brawler', felorccaster: 'Shadowmoon Darkcaster', jadeooze: 'Creeping Ooze', warhound: 'Rabid Warhound',
  },
  slavepens: {
    broken: 'Wastewalker Worker', naga: 'Coilfang Defender', nagacaster: 'Coilfang Enchantress', fenray: 'Coilfang Ray',
  },
  underbog: {
    fungalgiant: 'Bog Giant', naga: 'Wrathfin Warrior', broken: 'Murkblood Spearman', sapphirewasp: 'Underbog Frenzy', nagacaster: 'Wrathfin Sentry',
    silithidwasp: 'Lykul Wasp',
  },
  steamvault: {
    naga: 'Coilfang Myrmidon', waterelemental: 'Steam Surger', nagacaster: 'Coilfang Sorceress', broken: 'Dreghood Slave', gnome: 'Coilfang Leper',
    sparkwright: 'Coilfang Engineer',
    fungalgiant: 'Bog Overlord',
  },
  manatombs: {
    ethereal: 'Ethereal Crypt Raider', etherealcaster: 'Ethereal Spellbinder', manawyrm: 'Mana Leech', voidwraith: 'Nexus Terror',
  },
  auchenai: {
    minion: 'Raging Skeleton', brute: 'Angered Skeleton',
  },
  sethekk: {
    arakkoamage: 'Sethekk Oracle', windserpent: 'Cobalt Serpent', eagle: 'Avian Darkhawk',
  },
  shadowlab: {
    pactwarlock: 'Cabal Warlock', pactenforcer: 'Cabal Assassin', felguard: 'Fel Overseer', minion: 'Tortured Skeleton', imp: 'Cabal Familiar',
    shivarra: 'Maiden of Discipline',
  },
  mechanar: {
    bloodelf: 'Bloodwarder Slayer', tempestgolem: 'Tempest-Forge Destroyer', ganarg: 'Mechanar Tinkerer', moarg: 'Mechanar Wrecker',
    bloodelfcaster: 'Sunseeker Astromage',
  },
  botanica: {
    bloodelf: 'Bloodwarder Protector', eagle: 'Bloodwarder Falconer', frayer: 'Frayer', satyr: 'Nethervine Trickster', bloodelfcaster: 'Sunseeker Botanist',
    proteanhorror: 'Mutate Horror',
    lasher: 'Mutate Fleshlasher', satyrcaster: 'Nethervine Inciter', satyrrogue: 'Nethervine Reaper',
  },
  arcatraz: {
    bloodelf: 'Arcatraz Defender', voidwraith: 'Negaton Warp-Master', eredar: 'Eredar Soul-Eater', tempestgolem: 'Arcatraz Sentinel', shivarra: 'Skulking Witch',
    satyr: 'Sargeron Hellcaller', succubus: 'Spiteful Temptress', ethereal: 'Ethereum Slayer', etherealcaster: 'Ethereum Wave-Caster',
  },
  oldhillsbrad: {
    bear: 'Vicious Gray Bear', lioness: 'Feral Mountain Lion', spiderlurker: 'Forest Moss Creeper', orc: 'Orc Prisoner', infinitecaster: 'Infinite Defiler',
    wolf: 'Durnholde Tracking Hound',
  },
  blackmorass: {
    tarantula: 'Blackfang Tarantula', crocolisk: 'Darkwater Crocolisk', infinite: 'Infinite Assassin', panther: 'Sable Jaguar',
  },
  magisters: {
    bloodelf: 'Sunblade Blood Knight', bloodelfcaster: 'Sunblade Magister', tempestgolem: 'Sunblade Sentinel', succubus: 'Sister of Torment',
    ethereal: 'Ethereum Smuggler', manawyrm: 'Brightscale Wyrm',
  },
  karazhan: {
    spider: 'Coldmist Widow', bat: 'Shadowbat', arcaneelemental: 'Arcane Anomaly', manawyrm: 'Mana Feeder', orc: 'Blackrock Grunt',
    apparition: 'Spell Shade', ethereal: 'Ethereal Thief', infernal: 'Netherspite Infernal', minion: 'Skeletal Waiter', nightwing: 'Greater Shadowbat', plaguehound: 'Dreadbeast', succubus: 'Wanton Hostess',
  },
  magtheridonslair: {
    infernal: 'Burning Abyssal',
  },
  serpentshrine: {
    naga: 'Coilfang Shatterer', fungalgiant: 'Underbog Colossus', nagacaster: 'Coilfang Priestess', marshstrider: 'Coilfang Strider', sporebat: 'Toxic Sporebat',
    broken: 'Greyheart Technician', tideseer: 'Tidewalker Shaman', brokenseer: 'Greyheart Shield-Bearer', murloc: 'Tidewalker Warrior',
    boglurker: 'Serpentshrine Lurker',
  },
  tempestkeep: {
    bloodelf: 'Bloodwarder Legionnaire', dragonhawk: 'Phoenix-Hawk', bloodelfcaster: 'Astromancer', arcaneguard: 'Crystalcore Sentinel', moarg: 'Crystalcore Mechanic',
  },
  hyjalsummit: {
    ghoul: 'Ghoul', abomination: 'Abomination', banshee: 'Banshee', gargoyle: 'Gargoyle', felhound: 'Fel Stalker', necromancer: 'Shadowy Necromancer',
    infernal: 'Towering Infernal',
  },
  blacktemple: {
    naga: 'Coilskar Wrangler', dragonturtle: 'Leviathan', waterelemental: 'Aqueous Lord', felorc: 'Bonechewer Taskmaster', felorccaster: 'Shadowmoon Deathshaper',
    broken: 'Ashtongue Stalker', brokenseer: 'Ashtongue Mystic', warhound: 'Shadowmoon Riding Hound', banshee: 'Hungering Soul Fragment', succubus: 'Temple Concubine',
    bloodelfcaster: 'Illidari Nightlord', nagacaster: 'Coilskar Sea-Caller',
    arcaneguard: 'Promenade Sentinel', bloodelf: 'Illidari Boneslicer', doomguard: 'Illidari Fearbringer', felguard: 'Illidari Centurion', orc: 'Dragonmaw Sky Stalker',
    scarletpeasant: 'Enslaved Servant',
  },
  zulaman: {
    gurubashi: 'Amani\'shi Tribesman', gurubashaxe: 'Amani\'shi Axe Thrower', hakkaripriest: 'Amani\'shi Medicine Man', crocolisk: 'Amani Crocolisk',
    dragonhawk: 'Amani Dragonhawk', gurubashberserker: 'Amani\'shi Berserker',
  },
  sunwell: {
    bloodelf: 'Sunblade Vindicator', homunculus: 'Volatile Felfire Fiend', bloodelfcaster: 'Sunblade Arch Mage', arcaneguard: 'Sunblade Protector',
    deathwatcher: 'Chaos Gazer', doomguard: 'Apocalypse Guard', eredar: 'Shadowsword Deathbringer', shivarra: 'Priestess of Torment', corehound: 'Cataclysm Hound',
    voidwraith: 'Void Sentinel',
  },
  naxxramas: {
    spiderlurker: 'Venom Stalker', cryptfiend: 'Crypt Reaver', fleshgiant: 'Sludge Belcher', zombie: 'Zombie Chow', geist: 'Marauding Geist', ooze: 'Embalming Slime',
    bat: 'Plagued Bat', grub: 'Rotting Maggot', ghoul: 'Plagued Ghoul', minion: 'Skeletal Smith',
    banshee: 'Spirit of Naxxramas', cavalier: 'Deathknight Cavalier', eyetentacle: 'Eye Stalk', naxxcaptain: 'Deathknight Captain', nightwing: 'Frenzied Bat', plaguehound: 'Plagued Deathhound', skelmage: 'Necro Knight Guardian',
  },
  moltencore: {
    golemling: 'Firelord', imp: 'Flame Imp',
  },
  blackwinglair: {
    whelp: 'Corrupted Red Whelp', dragonspawn: 'Death Talon Seether', orc: 'Blackwing Legionnaire', orccaster: 'Blackwing Warlock', scalebane: 'Death Talon Overseer',
    wyrmkin: 'Death Talon Wyrmkin',
  },
  onyxiaslair: {
    scalebane: 'Onyxian Warder', blackwhelp: 'Onyxian Whelp', dragonspawn: 'Onyxian Warder',
  },
  eversong: {
    dragonhawk: 'Crazed Dragonhawk', lynx: 'Springpaw Stalker', wretched: 'Wretched Urchin', murloc: 'Grimscale Forager', tideseer: 'Grimscale Seer',
    manawyrm: 'Mana Serpent', treant: 'Feral Tender', foresttrollaxe: 'Amani Axe Thrower', foresttroll: 'Amani Berserker', foresttrollhexer: 'Amani Shadowpriest',
    ghoul: 'Rotlimb Marauder', apparition: 'Angershade', arcaneelemental: 'Mana Stalker', arcaneguard: 'Arcane Patroller', turtle: 'Lake Snapper',
    nerubian: 'Nerubis Guard', minion: 'Plaguebone Pillager', bat: 'Mistbat', nightelf: 'Darnassian Scout',
  },
  ghostlands: {
    dragonhawk: 'Crazed Dragonhawk', lynx: 'Ghostclaw Lynx', murloc: 'Zombified Grimscale', bat: 'Vampiric Mistbat', spider: 'Spindleweb Lurker',
    foresttroll: 'Shadowpine Catlord', foresttrollaxe: 'Shadowpine Headhunter', foresttrollhexer: 'Shadowpine Hexxer', gnoll: 'Blackpaw Gnoll',
    gnollmystic: 'Blackpaw Shaman', manawyrm: 'Arcane Devourer', gargoyle: 'Stonewing Slayer', ghoul: 'Risen Hungerer', nerubian: 'Nerubis Centurion',
    apparition: 'Phantasmal Seeker', nightelf: 'Sentinel Infiltrator', nightelfdruid: 'Darnassian Druid', mossflayer: 'Mummified Headhunter', banshee: 'Wailer',
    necromancer: 'Deatholme Necromancer', minion: 'Dreadbone Sentinel', arcaneguard: 'Arcane Reaver', turtle: 'Plagued Snapper', shade: 'Eye of Dar\'Khan',
  },
  enclave: {
    crusader: 'Scarlet Crusader', inquisitor: 'Scarlet Preacher', warhound: 'Scarlet Hound',
  },
  azuremyst: {
    crab: 'Skittering Crawler', lasher: 'Root Trapper', stag: 'Moongraze Stag', panther: 'Infected Nightstalker Runt', moth: 'Vale Moth',
    proteanhorror: 'Volatile Mutation', ravager: 'Ravager Specimen', murloc: 'Siltfin Murloc', tideseer: 'Siltfin Oracle', owlbeast: 'Mutated Owlkin',
    strider: 'Timberstrider', naga: 'Wrathscale Myrmidon', nagacaster: 'Wrathscale Siren', bloodelf: 'Blood Elf Scout', furbolg: 'Bristlelimb Ursa',
    furbolgshaman: 'Bristlelimb Windcaller', goblin: 'Venture Co. Saboteur', goblincaster: 'Venture Co. Gemologist',
  },
  bloodmyst: {
    lasher: 'Thistle Lasher', ravager: 'Enraged Ravager', bear: 'Grizzled Brown Bear', naga: 'Bloodcursed Voyager', nagacaster: 'Bloodcursed Naga',
    whelp: 'Veridian Whelp', murloc: 'Blacksilt Shorestriker', tideseer: 'Blacksilt Seer', waterelemental: 'Fouled Water Spirit', bloodelf: 'Sunhawk Agent',
    bloodelfcaster: 'Sunhawk Reclaimer', spider: 'Myst Spinner', treant: 'Corrupted Treant', satyr: 'Nazzivus Satyr', satyrrogue: 'Nazzivus Rogue',
    satyrcaster: 'Axxarien Hellcaller', furbolg: 'Bristlelimb Warrior', furbolgshaman: 'Bristlelimb Shaman', owlbeast: 'Irradiated Wildkin', moth: 'Royal Blue Flutterer',
    voidwalker: 'Void Anomaly', silithidwasp: 'Stinkhorn Striker',
  },
  zulgurub: {
    serpent: 'Razzashi Serpent', bat: 'Bloodseeker Bat', crocolisk: 'Zulian Crocolisk', panther: 'Zulian Panther', tiger: 'Zulian Tiger',
    spiderlurker: 'Razzashi Venombrood', raptor: 'Razzashi Raptor',
    imp: 'Mad Servant', snake: 'Razzashi Adder', windserpent: 'Soulflayer',
    frenzy: 'Hooktooth Frenzy',
  },
  ahnruins: {
    silithidreaver: 'Hive\'Zara Soldier', scarab: 'Vile Scarab', grub: 'Hive\'Zara Larva', silithidwasp: 'Hive\'Zara Stinger', silithid: 'Hive\'Zara Drone',
    frenzy: 'Canal Frenzy', ooze: 'Flesh Hunter',
  },
  ahntemple: {
    anubisath: 'Anubisath Sentinel', obsidian: 'Obsidian Eradicator', silithidreaver: 'Vekniss Warrior', swarmguard: 'Vekniss Guardian', silithid: 'Vekniss Drone',
    ooze: 'Glob of Viscidus', scorpid: 'Qiraji Scorpion', silithidwasp: 'Vekniss Stinger',
    scarab: 'Qiraji Scarab',
  },
};

/** Where several of WoW's kinds share one camp, each is called by its own name: by the model it's drawn with (`ZONE_COATS`, view.ts). */
export const COAT_NAMES: Partial<Record<ModelKey, string>> = {
  cursedsailor: 'Cursed Sailor', guardsman_ghost: 'Wailing Guardsman', tormentedofficer_ghost: 'Tormented Officer', torturedruid_ghost: 'Tortured Druid', centaurraider_ghost: 'Ghostly Raider',
  marauderman_ghost: 'Spectral Marauder', marauderwoman_ghost: 'Spectral Marauder', ghostlycharcoal_ghost: 'Ghostly Citizen', ghostlyorange_ghost: 'Ghostly Citizen', ghostlyblack_ghost: 'Ghostly Citizen', ghostlyindigo_ghost: 'Ghostly Citizen',
};
