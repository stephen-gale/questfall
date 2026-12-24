// The wild zones' landmarks, as Ferallas has its mill, tower, farmstead and stones: one or two great set pieces in each
// zone (the bones of a dragon on the peaks, a wreck on the cove's sand, a ruined chapel in the haunted woods...), each
// standing behind one of the zone's camps (that camp's mobs guarding it), dressed round with its own clutter. The
// models are built in headless Blender (scripts/blender/lm_*.py) as `lm_*` scenery.
import { rand } from './rng';
import { TOWN_SCALE } from './town';
import { DG_MODEL } from './dungeonModels';
import { placed } from './dungeons';
import { MAPS } from './maps/data';
import type { EnemyType } from './tuning';
import type { Vec } from './types';
import type { Cave, Prop } from './world';

type OwnMark = 'dragon' | 'forge' | 'emberaltar' | 'wreck' | 'nagashrine' | 'lookout' | 'chapel' | 'plaguecamp' | 'witchhut' | 'moonwell' | 'furbolgden' | 'webnest'
  | 'centaurcamp' | 'beastbones' | 'waterhole' | 'wolfden' | 'minehead' | 'shrooms' | 'spidernest' | 'mausoleum' | 'bonepit' | 'ritual' | 'sunken' | 'warcamp' | 'stilthut'
  | 'gnomewreck' | 'snowden' | 'yeticave' | 'ziggurat' | 'dinonest' | 'statue' | 'banditcamp' | 'trollaltar' | 'roost' | 'greattotem' | 'brambleden' | 'graveyard'
  | 'eggclutch' | 'dwarfgate' | 'jetty' | 'treasure' | 'barn' | 'wraithstones' | 'felcircle' | 'sentineltower' | 'caravan' | 'barrow' | 'crystals' | 'koboldcamp'
  | 'mangrove' | 'oozepit' | 'icespire' | 'gnomedrill' | 'idolhead' | 'tarpit' | 'oasis' | 'ruins' | 'raptornest'
  | 'hive' | 'twilightcamp' | 'highkeep' | 'stonecircle' | 'trollterrace' | 'kodograve' | 'farmstead' | 'fireplume' | 'pylon' | 'aerie' | 'trollcamp'
  | 'demonportal' | 'corruptwell' | 'infernalcrater' | 'jadesprings'
  | 'windmill' | 'burntvillage' | 'gnollcamp' | 'lakekeep' | 'orchard' | 'abbey' | 'magetower' | 'greatruin' | 'ogrecamp' | 'colossi' | 'dreamgate'
  | 'scourgespire' | 'cauldron' | 'towngate' | 'herotomb' | 'necropolis' | 'arena' | 'huntcamp' | 'darkkeep' | 'darkspire' | 'starfallruins' | 'glaive'
  | 'moontree' | 'scarabgate' | 'hourglass' | 'watchpost' | 'hotsprings' | 'burntinn' | 'dragoncave' | 'mountaingate' | 'snowruins' | 'frozenlake'
  | 'slagpit' | 'blackcrag' | 'ashpillar' | 'searuins' | 'lighthouse' | 'sharkarch' | 'shadowhold' | 'violetdome' | 'loggingcamp' | 'digsite'
  | 'greatlift' | 'racetrack' // (the WoW zone census's, 2026-12-16)
  | 'icetrolls' | 'crusade' | 'piratelanding' // (the census's, built with their people, 2026-12-16)
  | 'lordaeron' | 'thunderbluff' | 'orgrimmar' | 'darkportal' | 'dam' | 'thandol' | 'greymane' | 'darnassus' | 'gnomeregan' | 'zulgurub' // (WoW's best-known sights, 2026-12-23)
  | 'bulwark' | 'longwall' | 'orchold' | 'zeppelin' | 'blackrock' | 'seafort' | 'ruinkeep' | 'manor' | 'islekeep' | 'magetown' | 'monastery' | 'moonbridge'
  | 'elflodge' | 'cursedtower' | 'fallenhero' | 'taurencamp' | 'hidehut' | 'watchers' | 'taurenwell' | 'thornmaw' | 'wailingcave' | 'earthgate' | 'dwarfkings' // (the rest of the zones' named sights, 2026-12-23)
  | 'boatlanding' | 'elfpool' | 'waterfall' | 'homestead' | 'tunnelgate' | 'cabin' | 'trollruin' | 'overlook' | 'crag' // (for the smaller places, several zones each)
  | 'nexus' | 'utgarde' | 'wyrmrest' | 'naxxramas' | 'ulduar' | 'icecrown' | 'drakaltar' | 'gundrak' | 'crystaltree' | 'greattree' | 'pillarglimmer' | 'pillarsun' | 'pillarmoss' | 'pillarsky' | 'lifeblood' | 'grizzlemaw' | 'scourgewall' | 'wrathgate' | 'gorlochut' | 'vrykulred' | 'vrykulblue' | 'titantemple' | 'makerhall' | 'makerengine' | 'wgtower' | 'siegeshop' | 'tuskarrcamp' | 'taunkacamp' | 'warsonghold' | 'niffelem' | 'wolvarcamp' | 'beastshrine' | 'azureshrine' | 'rubyshrine' | 'quelspire' | 'loglodge' | 'icebattle' // (Northrend's, 2026-12-23)
  | 'hellfirecitadel' | 'felorctower' | 'felorchold' | 'forgecamp' | 'fallenreaver' | 'voidrift' | 'felpool' | 'felthrone' | 'draeneitemple' | 'draeneiruin' | 'draeneitomb' | 'elftower' | 'maghar' | 'redcrystal' | 'floatkeep' | 'spikepost' | 'sporeggar' | 'greatshrooms' | 'deadshrooms' | 'spawnglen' | 'shroomcave' | 'coilfang' | 'coilpump' | 'nagatemple' | 'brokenhuts' | 'shattrath' | 'auchindoun' | 'arakkoavillage' | 'greatoaks' | 'terokkrest' | 'halaa' | 'oshugun' | 'elementthrone' | 'ogrehall' | 'gruullair' | 'bladespires' | 'apexis' | 'bloodring' | 'ringoftrials' | 'ancestors' | 'manakeep' | 'etherealcamp' | 'manaforge' | 'tempestkeep' | 'ecodome' | 'stormspire' | 'kirinvar' | 'minetent' | 'goblinfort' | 'gyrobridge' | 'blacktemple' | 'handofguldan' | 'felforge' | 'altardamnation' // (Outland's, 2026-12-23)
  | 'mill' | 'tower' | 'stones'; // (Ferallas')
/** What stands at a place: one of the landmarks below, or a dungeon's own set piece (dungeons.ts), known by its model. */
export type MarkKind = OwnMark | `dg_${string}`;
export interface Mark { kind: MarkKind; x: number; z: number; r: number; rot: number; /** Its own zone's model (`DRESSED`). */ look?: string }

/** Each landmark's name, as it comes up when you find it (discovery XP, DISCOVER in tuning.ts). */
export const MARK_NAMES: Record<OwnMark, string> = {
  mill: 'The Lumber Mill', tower: 'The Old Tower', stones: 'The Standing Stones',
  dragon: "The Dragon's Bones", forge: 'The Embervein Forge', emberaltar: 'The Ember Altar', dwarfgate: 'The Dwarven Gate', eggclutch: 'The Egg Clutch',
  wreck: 'The Shipwreck', nagashrine: 'The Naga Shrine', lookout: "The Smugglers' Lookout", jetty: 'The Old Jetty', treasure: 'The Buried Hoard',
  chapel: 'The Ruined Chapel', plaguecamp: 'The Plague Camp', witchhut: "The Witch's Hut", graveyard: 'The Graveyard', bonepit: 'The Bone Pit', ritual: 'The Ritual Circle', wraithstones: 'The Wraith Stones', barn: 'The Abandoned Barn',
  moonwell: 'The Moonwell', furbolgden: 'The Furbolg Den', webnest: 'The Web Nest', sentineltower: "The Sentinels' Tower",
  felcircle: 'The Fel Circle', demonportal: 'The Demon Gate', corruptwell: 'The Tainted Moonwell', infernalcrater: 'The Infernal Crater', jadesprings: 'The Jadefire Springs',
  farmstead: 'The Farmstead', centaurcamp: 'The Centaur Camp', beastbones: 'The Great Bones', waterhole: 'The Waterhole', barrow: 'The Barrow', caravan: 'The Wrecked Caravan', highkeep: 'The Highland Keep', stonecircle: 'The Stone Circle', trollterrace: 'The Troll Terraces', aerie: 'The Aerie', trollcamp: 'The Troll Village',
  minehead: 'The Mine Head', shrooms: 'The Glowcap Grotto', spidernest: "The Widows' Nest", crystals: 'The Crystal Field', koboldcamp: 'The Kobold Camp',
  mausoleum: 'The Mausoleum',
  sunken: 'The Sunken Temple', warcamp: 'The Orc War Camp', stilthut: 'The Stilt Huts', mangrove: 'The Great Mangrove', oozepit: 'The Ooze Pit',
  gnomewreck: 'The Gnomish Wreck', snowden: 'The Frostfur Den', yeticave: 'The Yeti Cave', gnomedrill: 'The Gnomish Drill', icespire: 'The Ice Spire',
  fireplume: 'The Fire Plume', pylon: 'The Crystal Pylon',
  ziggurat: 'The Troll Ziggurat', dinonest: 'The Great Nest', idolhead: 'The Idol Head', tarpit: 'The Tar Pits',
  statue: 'The Fallen Statue', banditcamp: 'The Bandit Camp', trollaltar: 'The Troll Altar', ruins: 'The Sand-Swept Ruins', oasis: 'The Oasis', hive: 'The Hive', twilightcamp: 'The Twilight Camp',
  windmill: 'The Old Windmill', burntvillage: 'The Burnt Village', gnollcamp: 'The Gnoll Camp', lakekeep: 'The Lakeside Keep', orchard: 'The Old Orchard', abbey: 'The Abbey', magetower: "The Mage's Tower",
  greatruin: 'The Fallen Citadel', ogrecamp: 'The Ogre Camp', colossi: 'The Twin Colossi', dreamgate: 'The Dream Gate',
  scourgespire: 'The Scourge Ziggurat', cauldron: 'The Plague Cauldron', towngate: 'The Fallen Gate', herotomb: "The Hero's Tomb", necropolis: 'The Necropolis',
  arena: 'The Blood Arena', huntcamp: "The Hunters' Camp", darkkeep: 'The Dark Keep', darkspire: 'The Dark Spire',
  starfallruins: 'The Starfallen Ruins', glaive: 'The Great Glaive', moontree: 'The Moon Tree', scarabgate: 'The Scarab Gate', hourglass: 'The Hourglass Cave',
  watchpost: 'The Watch Post', hotsprings: 'The Hot Springs', burntinn: 'The Burnt Inn', dragoncave: "The Dragon's Cave",
  mountaingate: 'The Mountain Gate', snowruins: 'The Snowbound Ruins', frozenlake: 'The Frozen Lake', icetrolls: 'Icetusk Hollow', crusade: 'The Crimson Bastion', piratelanding: 'Redwake Landing', slagpit: 'The Slag Pit', blackcrag: 'The Black Crag', ashpillar: 'The Ash Pillar',
  searuins: 'The Drowned Ruins', lighthouse: 'The Lighthouse', sharkarch: "The Shark's Maw", shadowhold: 'The Shadow Hold', violetdome: 'The Violet Dome',
  loggingcamp: 'The Logging Camp', digsite: 'The Dig Site', greatlift: 'The Great Lift', racetrack: 'The Salt Flats Track',
  roost: 'The Harpy Roost', greattotem: 'The Great Totem', brambleden: 'The Bramble Den', wolfden: 'The Wolf Den', raptornest: 'The Raptor Nest', kodograve: 'The Kodo Graveyard',
  lordaeron: 'The Ruined Capital', thunderbluff: 'The High Mesa', orgrimmar: 'The Great Gate', darkportal: 'The Dark Gate', dam: 'The Stonewrought Weir', thandol: 'The Broken Span',
  greymane: 'The Greymane Walls', darnassus: 'The Temple Gate', gnomeregan: 'The Vault Door', zulgurub: 'The Masked Gate',
  bulwark: 'The Barricade', longwall: 'The Broken Wall', orchold: 'The Orc Hold', zeppelin: 'The Airship Tower', blackrock: 'The Black Hold', seafort: 'The Sea Fort', ruinkeep: 'The Sacked Keep', manor: 'The Haunted Manor',
  islekeep: 'The Island Keep', magetown: 'The Mages\' Hamlet', monastery: 'The Scarlet Abbey', moonbridge: 'The Moon Bridge', elflodge: 'The Elven Lodge', cursedtower: 'The Cursed Tower', fallenhero: 'The Fallen Monument', taurencamp: 'The Oxkin Camp',
  hidehut: 'The Hunter\'s Hut', watchers: 'The Stone Watchers', taurenwell: 'The Water Well', thornmaw: 'The Thorn Maw', wailingcave: 'The Wailing Cave', earthgate: 'The Earthen Gate', dwarfkings: 'The Dwarven Kings', boatlanding: 'The Boat Landing',
  elfpool: 'The Moonlit Pool', waterfall: 'The Waterfall', homestead: 'The Old Homestead', tunnelgate: 'The Tunnel Gate', cabin: 'The Mountain Cabin', trollruin: 'The Troll Ruin', overlook: 'The Overlook', crag: 'The Great Crag',
  hellfirecitadel: 'The Iron Citadel', felorctower: 'The Spiked Tower', felorchold: 'The Spiked Hold', forgecamp: 'The Forge Camp', fallenreaver: 'The Fallen Reaver', voidrift: 'The Torn Sky', felpool: 'The Fel Pools', felthrone: 'The Fel Throne', draeneitemple: 'The Shell Temple', draeneiruin: 'The Broken Shells', draeneitomb: 'The Bone Tomb', elftower: 'The Red Spire', maghar: 'The Clay Huts', redcrystal: 'The Fallen Crystal', floatkeep: 'The Sundered Keep', spikepost: 'The Tusked Post', sporeggar: 'The Mushroom Houses', greatshrooms: 'The Great Mushrooms', deadshrooms: 'The Withered Mushrooms', spawnglen: 'The Spore Glen', shroomcave: 'The Mushroom Cave', coilfang: 'The Great Pump', coilpump: 'The Naga Pump', nagatemple: 'The Coiled Shrines', brokenhuts: 'The Bark Huts', shattrath: 'The City of Light', auchindoun: 'The Shattered Tomb', arakkoavillage: 'The High Nests', greatoaks: 'The Dark Oaks', terokkrest: 'The Raven Circle', halaa: 'The High Village', oshugun: 'The Crystal Mountain', elementthrone: "The Elements' Throne", ogrehall: 'The Horned Halls', gruullair: "The Gronn's Mouth", bladespires: 'The Blade Rocks', apexis: 'The Apexis Crystals', bloodring: 'The Blood Ring', ringoftrials: 'The Trial Ring', ancestors: "The Ancestors' Stones", manakeep: "The Cult's Keep", etherealcamp: 'The Violet Post', manaforge: 'The Manaforge', tempestkeep: 'The Crystal Keep', ecodome: 'The Living Dome', stormspire: 'The Storm Spire', kirinvar: 'The Drowned Tower', minetent: 'The Tented Mine', goblinfort: "The Tinkers' Fort", gyrobridge: 'The Plank Bridge', blacktemple: 'The Black Gate of Gold', handofguldan: 'The Fel Volcano', felforge: 'The Death Forge', altardamnation: 'The Altar of the Damned',
  nexus: 'The Floating Spire', utgarde: 'The Horned Keep', wyrmrest: "The Dragons' Tower", naxxramas: 'The Floating Necropolis', ulduar: "The Titans' City", icecrown: 'The Frozen Citadel', drakaltar: "The Animal God's Altar", gundrak: 'The Drakkari Citadel', crystaltree: 'The Crystal Tree', greattree: 'The Great Oak', pillarglimmer: 'The White Pillar', pillarsun: 'The Golden Pillar', pillarmoss: 'The Green Pillar', pillarsky: 'The Blue Pillar', lifeblood: 'The Red Pillar', grizzlemaw: 'The Fallen World Tree', scourgewall: 'The Black Gate', wrathgate: 'The Burning Gate', gorlochut: 'The Bough Huts', vrykulred: 'The Dragon-Prowed Hall', vrykulblue: 'The Frost-Roofed Hall', titantemple: "The Titans' Temple", makerhall: "The Makers' Hall", makerengine: "The Titans' Engine", wgtower: 'The Siege Tower', siegeshop: 'The Siege Workshop', tuskarrcamp: 'The Whalebone Huts', taunkacamp: 'The Winged Totems', warsonghold: 'The Iron Fortress', niffelem: "The Giants' Ice Gate", wolvarcamp: 'The Bone-Spiked Dens', beastshrine: 'The Log Beast', azureshrine: 'The Violet Hollow', rubyshrine: 'The Red-Gold Hollow', quelspire: "The High Elves' Spire", loglodge: "The Trappers' Lodge", icebattle: 'The Frozen Duel',
};
/** Each landmark's ground (m: kept clear of the zone's own scenery), how far behind its camp it stands, and the mobs
 *  whose camp it would rather stand behind (any camp will do if none of theirs has room). */
const MARK: Record<OwnMark, { r: number; back: number; mobs: EnemyType[]; wet?: boolean; alt?: boolean; face?: number }> = {
  // Ferallas': the mill the Redmask outlaws have taken, the abandoned tower with an ogre's camp in its ruins (goblins
  // serving him), the ruined farmstead's squatters (goblins, then an orc warband), and the stones where wolves den.
  mill: { r: 13, back: 7, mobs: ['woodbandit', 'banditmage', 'footpad', 'shadowmage'] },
  tower: { r: 11, back: 6.5, mobs: ['ogre', 'ogremage'] },
  stones: { r: 11, back: 0, mobs: ['wolf'] },
  dragon: { r: 13, back: 10, mobs: ['dragonspawn', 'wyrmkin', 'scalebane', 'drake', 'drakonid', 'drakonidcaster', 'whelp', 'blackwhelp', 'blackdrake', 'blackdrakonid', 'blackflamecaller'] },
  forge: { r: 8, back: 6.5, mobs: ['ironguard', 'firebinder'] },
  wreck: { r: 12, back: 9, mobs: ['buccaneer', 'magus', 'crab'] }, // (the Redwake's since the old pirates went, 2026-12-17)
  chapel: { r: 11, back: 8.5, mobs: ['gravewarden', 'plaguebrewer', 'deathstalker'] }, // (the Deathless keep it since the ghosts went, 2026-12-17)
  plaguecamp: { r: 9, back: 5, mobs: ['necromancer', 'zombie', 'ghoul'] }, // (the Plaguelands': the Cult of the Damned's, its dead about it)
  moonwell: { r: 9, back: 6.5, mobs: ['nightelfdruid', 'nightelf'] },
  centaurcamp: { r: 10, back: 4, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] },
  minehead: { r: 9, back: 6.5, mobs: ['kobold', 'rockcaller', 'goblin'] },
  mausoleum: { r: 9, back: 7, mobs: ['skelmage', 'brute', 'minion', 'archer'] },
  graveyard: { r: 14, back: 10, mobs: ['zombie', 'minion', 'archer', 'skelmage', 'brute', 'ghoul'] },
  sunken: { r: 10, back: 7, mobs: ['murloc', 'tideseer', 'mirefin'], wet: true }, // (half sunk: in the shallows will do)
  gnomewreck: { r: 9, back: 6.5, mobs: ['gnome', 'radguard', 'sparkwright'] },
  ziggurat: { r: 12, back: 9, mobs: ['troll', 'trollaxe', 'trollhexer'] },
  emberaltar: { r: 8, back: 6, mobs: ['golem', 'golemling'] },
  nagashrine: { r: 8, back: 6, mobs: ['naga', 'nagacaster', 'tentacle'], wet: true },
  lookout: { r: 7, back: 5.5, mobs: ['buccaneer', 'magus'] },
  witchhut: { r: 7, back: 5.5, mobs: ['banshee', 'plaguebrewer'] }, // (the banshees haunt it since the witches went, 2026-12-17)
  furbolgden: { r: 8, back: 6.5, mobs: ['furbolg', 'furbolgshaman', 'deadfurbolg'] },
  webnest: { r: 7, back: 5.5, mobs: ['spiderlurker'] },
  beastbones: { r: 9, back: 6.5, mobs: ['kodo', 'thunderlizard', 'strider'] },
  waterhole: { r: 9, back: 6.5, mobs: ['strider', 'kodo', 'lion', 'lioness', 'hyena'] },
  wolfden: { r: 8, back: 6.5, mobs: ['wolf', 'canyonwolf'] }, // (the red canyons': in their red stone)
  shrooms: { r: 8, back: 6, mobs: ['mushnub', 'mushbrute', 'tarooze'] }, // (the crater's fungal rock since 2026-12-16)
  spidernest: { r: 7, back: 5.5, mobs: ['spider'] },
  bonepit: { r: 7, back: 5.5, mobs: ['ghoul'] },
  ritual: { r: 8, back: 6, mobs: ['skelmage', 'minion', 'brute'] },
  warcamp: { r: 10, back: 7, mobs: ['orc', 'orccaster', 'whelp', 'drake'] }, // (the Wetlands' Dragonmaw: the orcs and the red whelps they keep, 2026-12-17)
  stilthut: { r: 7, back: 5.5, mobs: ['murloc', 'tideseer', 'frog', 'snake'], wet: true },
  snowden: { r: 9, back: 7, mobs: ['furbolg', 'furbolgshaman'] }, // (Winterspring's Winterfall furbolgs, 2026-12-17)
  yeticave: { r: 8, back: 6.5, mobs: ['yeti'] },
  dinonest: { r: 7, back: 5.5, mobs: ['velociraptor', 'trex', 'pterrordax'] },
  fireplume: { r: 12.5, back: 11, mobs: ['golem', 'golemling'] }, // (the crater's volcano: its fire elementals' ground)
  pylon: { r: 7.5, back: 6, mobs: ['pterrordax', 'velociraptor', 'trex'] },
  statue: { r: 10, back: 7.5, mobs: ['ogre', 'ogremage'] }, // (Tanaris's Dunemaul ogres camp by it, 2026-12-17)
  banditcamp: { r: 9, back: 4, mobs: ['bandit'] },
  trollaltar: { r: 8, back: 6, mobs: ['sandtroll', 'sandtrollhexer'] },
  roost: { r: 8, back: 6, mobs: ['harpy', 'harpycaster'] },
  greattotem: { r: 8, back: 4.5, mobs: ['tauren', 'taurencaster'] },
  brambleden: { r: 8, back: 6.5, mobs: ['quilboar', 'earthcaller'] },
  eggclutch: { r: 7, back: 5.5, mobs: ['whelp', 'drake', 'blackwhelp', 'blackdrake'] },
  dwarfgate: { r: 9, back: 7, mobs: ['ironguard', 'firebinder'] },
  jetty: { r: 8, back: 6, mobs: ['crab', 'corsair', 'gunner'], wet: true },
  treasure: { r: 7, back: 5.5, mobs: ['buccaneer', 'crab'] },
  barn: { r: 9, back: 7, mobs: ['worgen', 'worg'] }, // (Duskwood's: the worgen's)
  wraithstones: { r: 7.5, back: 6, mobs: ['banshee', 'bat', 'nightwing'] },
  felcircle: { r: 8, back: 6, mobs: ['dreadlord', 'infernal', 'voidwalker', 'felguard', 'succubus', 'satyr', 'satyrcaster', 'satyrrogue', 'felhound', 'pactwarlock', 'pactenforcer', 'imp'] },
  sentineltower: { r: 7, back: 5.5, mobs: ['nightelf', 'nightelfdruid'] },
  caravan: { r: 8, back: 6, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] },
  barrow: { r: 9.5, back: 7, mobs: ['centaurcaster', 'centaur', 'centaurbrute'] },
  crystals: { r: 7, back: 5.5, mobs: ['troggcaster', 'trogg', 'rockelemental'] }, // (the red canyons' since the cave went: the troggs' crystal field)
  koboldcamp: { r: 7, back: 5.5, mobs: ['kobold'] },
  mangrove: { r: 7, back: 5.5, mobs: ['crocolisk', 'serpent', 'snake', 'frog'], wet: true },
  oozepit: { r: 7, back: 5.5, mobs: ['crocolisk', 'ooze', 'tarooze', 'jadeooze'], wet: true },
  icespire: { r: 7, back: 5.5, mobs: ['frostsaber', 'chimaera'] }, // (Winterspring's Frostsaber Rock, 2026-12-17)
  gnomedrill: { r: 7, back: 5.5, mobs: ['gnome', 'radguard', 'sparkwright'] },
  idolhead: { r: 7, back: 5.5, mobs: ['troll', 'trollaxe', 'trollhexer'] },
  tarpit: { r: 7, back: 5.5, mobs: ['tarbeast', 'tarooze', 'fencreeper'] },
  oasis: { r: 7.5, back: 6, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] }, // (the Barrens' centaur oasis, moved from the desert, 2026-12-15)
  ruins: { r: 9, back: 6.5, mobs: ['sandtroll', 'sandtrollhexer'] },
  raptornest: { r: 7.5, back: 6, mobs: ['raptor'] },
  hive: { r: 9, back: 7, mobs: ['silithid', 'silithidwasp', 'silithidreaver'] }, // (Silithus's hive: the Sandhive's silithids keep it)
  twilightcamp: { r: 8, back: 5, mobs: ['bandit'] },
  highkeep: { r: 10, back: 7.5, mobs: ['silvermane', 'owlbeast'] }, // (the Hinterlands' ruined keep, Quel'Danil's or Stromgarde's)
  stonecircle: { r: 8, back: 6, mobs: ['gryphon', 'silvermane'] }, // (the gryphons' and the silvermanes' standing stones)
  trollterrace: { r: 9, back: 7, mobs: ['foresttroll', 'foresttrollaxe', 'foresttrollhexer'] }, // (Jintha'Alor's and Shadra'Alor's)
  aerie: { r: 10, back: 7, mobs: ['gryphon'] }, // (Aerie Peak's: the gryphons' nests at the foot of a great crag)
  trollcamp: { r: 9, back: 6.5, mobs: ['foresttroll', 'foresttrollaxe', 'foresttrollhexer'] }, // (a forest troll village, as the Hinterlands' Vilebranch and Witherbark camps)
  farmstead: { r: 9, back: 7, mobs: ['harvestgolem', 'harvestwatcher'] }, // (Westfall's: the harvest golems' farm, Steve 2026-12-15)
  demonportal: { r: 9, back: 7, mobs: ['dreadlord', 'felguard', 'imp', 'pactwarlock', 'pactenforcer'] }, // (the Legion's way in: its lords and the warlocks who opened it)
  corruptwell: { r: 8.5, back: 6.5, mobs: ['satyrcaster', 'satyr', 'satyrrogue', 'bogbeast'] }, // (a moonwell the satyrs fouled)
  infernalcrater: { r: 9, back: 6.5, mobs: ['infernal', 'felhound'] },
  jadesprings: { r: 8, back: 6, mobs: ['bogbeast', 'felhound', 'succubus'] },
  kodograve: { r: 9, back: 7, mobs: ['kodo', 'raptor', 'canyonwolf'], alt: true }, // (the canyons' Desolace)
  // The WoW zone census's (2026-12-16), each after the Classic place named beside it:
  windmill: { r: 9, back: 7, mobs: ['harvestgolem', 'harvestwatcher'] }, // (Westfall's mills)
  burntvillage: { r: 12, back: 8, mobs: ['woodbandit', 'banditmage', 'footpad', 'shadowmage'] }, // (Moonbrook)
  gnollcamp: { r: 9, back: 5, mobs: ['gnoll', 'gnollmystic', 'gnollbrute'] }, // (the Riverpaw's, Redridge's)
  lakekeep: { r: 10, back: 7, mobs: ['gnoll', 'gnollbrute', 'gnollmystic'] }, // (Lakeshire and Stonewatch, Redridge folded in)
  orchard: { r: 11, back: 7, mobs: ['boar'] }, // (Elwynn's vineyards, Westfall's orchards: the boars among the windfalls; in the Old Dam's place, Steve 2026-12-17)
  abbey: { r: 12, back: 8, mobs: ['wolf', 'boar'], face: -63 }, // (Northshire: its porch looks west-south-west, down the road, as on WoW's map)
  magetower: { r: 8, back: 6, mobs: ['banditmage', 'woodbandit', 'footpad', 'shadowmage'] }, // (Azora, Ilgalar's tower)
  greatruin: { r: 13, back: 9, mobs: ['ogre', 'ogremage'] }, // (Dire Maul's broken gate)
  ogrecamp: { r: 9, back: 6, mobs: ['ogre', 'ogremage'] }, // (the Gordunni's)
  colossi: { r: 11, back: 8, mobs: ['hippogryph', 'treant', 'treantcaster'] }, // (the Twin Colossals)
  dreamgate: { r: 10, back: 7, mobs: ['faerie', 'treant', 'treantcaster'] }, // (the Emerald portal trees)
  scourgespire: { r: 11, back: 8, mobs: ['necromancer', 'abomination', 'abomspewer', 'gargoyle'] }, // (the Scourge's ziggurats)
  cauldron: { r: 8, back: 6, mobs: ['zombie', 'ghoul', 'necromancer'] }, // (the plague cauldrons)
  towngate: { r: 11, back: 8, mobs: ['ghoul', 'zombie', 'banshee'] }, // (Stratholme's and Andorhal's gates)
  herotomb: { r: 9, back: 7, mobs: ['banshee', 'zombie'] }, // (Uther's tomb)
  necropolis: { r: 9, back: 7, mobs: ['gargoyle', 'cryptfiend', 'necromancer'] }, // (Naxxramas overhead)
  arena: { r: 13, back: 9, mobs: ['troll', 'trollaxe', 'trollhexer'] }, // (the Gurubashi Arena)
  huntcamp: { r: 9, back: 5, mobs: ['tiger', 'panther', 'gorilla', 'frostsaber'] }, // (Nesingwary's)
  darkkeep: { r: 13, back: 9, mobs: ['worgen', 'worgencaster', 'worg'] }, // (Shadowfang Keep from outside)
  darkspire: { r: 11, back: 8, mobs: ['skelmage', 'archer', 'minion', 'brute'] }, // (Karazhan from outside)
  starfallruins: { r: 10, back: 7, mobs: ['apparition'] }, // (Bashal'Aran, Ameth'Aran)
  glaive: { r: 8, back: 6, mobs: ['moonkin', 'moonkincaster'] }, // (the Master's Glaive)
  moontree: { r: 10, back: 7, mobs: ['dryad', 'nightelfdruid'] }, // (Raynewood, Aessina's tree)
  scarabgate: { r: 12, back: 8, mobs: ['scarab', 'silithid', 'silithidreaver', 'silithidwasp'] }, // (the Scarab Wall and gong)
  hourglass: { r: 10, back: 7, mobs: ['scorpid', 'airelemental'] }, // (the Caverns of Time's mouth)
  watchpost: { r: 8, back: 6, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] }, // (the Far Watch)
  hotsprings: { r: 8, back: 6, mobs: ['gorilla', 'silverback', 'pterrordax', 'sailback'] }, // (Golakka)
  burntinn: { r: 10, back: 7, mobs: ['crocolisk', 'snake', 'serpent'] }, // (Shady Rest)
  dragoncave: { r: 9, back: 7, mobs: ['whelp', 'drake'] }, // (Onyxia's lair, Grim Batol: the Wetlands folded in)
  mountaingate: { r: 12, back: 9, mobs: ['gnome', 'radguard', 'sparkwright'] }, // (the Gates of Ironforge)
  snowruins: { r: 10, back: 7, mobs: ['bear', 'yeti'] }, // (the Ruins of Alterac)
  frozenlake: { r: 10, back: 7, mobs: ['yeti', 'bear'] }, // (Lake Kel'Theril)
  icetrolls: { r: 9, back: 7, mobs: ['icetroll', 'icetrollhexer'] }, // (Frostmane Hold: the ice trolls' cave)
  crusade: { r: 9, back: 7, mobs: ['crusader', 'inquisitor'] }, // (the Scarlet Crusade's towers, Hearthglen, Tyr's Hand)
  piratelanding: { r: 9, back: 6.5, mobs: ['buccaneer', 'magus'] }, // (Lost Rigger Cove, the Bloodsail camps)
  slagpit: { r: 9, back: 7, mobs: ['ironguard', 'firebinder', 'golem', 'golemling'] }, // (Searing Gorge's Cauldron)
  blackcrag: { r: 10, back: 8, mobs: ['ironguard', 'firebinder'] }, // (Blackrock Mountain's chain bridge)
  ashpillar: { r: 8, back: 6, mobs: ['golem', 'golemling'] }, // (the Pillar of Ash)
  searuins: { r: 9, back: 7, mobs: ['naga', 'nagacaster'], wet: true }, // (the Ruins of Eldarath)
  lighthouse: { r: 9, back: 7, mobs: ['naga', 'nagacaster', 'crab'] }, // (Westfall's lighthouse, Sentry Point)
  sharkarch: { r: 9, back: 7, mobs: ['makrura', 'crab'] }, // (Booty Bay's jaws)
  shadowhold: { r: 10, back: 8, mobs: ['pactwarlock', 'pactenforcer', 'voidwalker'] }, // (Jaedenar)
  violetdome: { r: 11, back: 8, mobs: ['shadowmage', 'footpad'] }, // (Dalaran under its dome)
  loggingcamp: { r: 11, back: 7, mobs: ['goblin', 'goblincaster', 'shredder', 'hobgoblin'] }, // (Windshear Crag's; the jungle's since the goblin crews moved there, as Stranglethorn's Venture Co., 2026-12-17)
  digsite: { r: 10, back: 7, mobs: ['trogg', 'troggcaster'] }, // (Uldaman's and Bael Modan's digs)
  greatlift: { r: 10, back: 7, mobs: ['windserpent', 'basilisk'] }, // (the Great Lift)
  racetrack: { r: 10, back: 7, mobs: ['basilisk', 'kodo'] }, // (the Shimmering Flats)
  // WoW's best-known sights, where only a stand-in was (Steve, 2026-12-23), each after the place named beside it:
  lordaeron: { r: 14, back: 9, mobs: ['zombie', 'minion', 'ghoul'] }, // (the Undercity's ruined keep)
  thunderbluff: { r: 12.5, back: 9, mobs: ['kodo', 'strider'] }, // (Thunder Bluff)
  orgrimmar: { r: 14, back: 9, mobs: ['orc', 'orccaster', 'boar'] }, // (Orgrimmar's gate)
  darkportal: { r: 10, back: 8, mobs: ['dreadlord', 'felguard', 'imp', 'felhound'] }, // (the Dark Portal)
  dam: { r: 14, back: 9, mobs: ['trogg', 'troggcaster', 'murloc'] }, // (the Stonewrought Dam)
  thandol: { r: 13, back: 8, mobs: ['ironguard', 'firebinder'] }, // (the Thandol Span)
  greymane: { r: 14, back: 9, mobs: ['worgen', 'worgencaster', 'worg'] }, // (the Greymane Wall)
  darnassus: { r: 11.5, back: 8, mobs: ['nightelf', 'nightelfdruid'] }, // (Darnassus's gate)
  gnomeregan: { r: 12, back: 8, mobs: ['gnome', 'radguard', 'sparkwright'] }, // (Gnomeregan's door)
  zulgurub: { r: 13.5, back: 9, mobs: ['troll', 'trollaxe', 'trollhexer'] }, // (Zul'Gurub's gate)
  bulwark: { r: 12, back: 8.5, mobs: ['zombie', 'minion', 'ghoul'] }, // (the Bulwark)
  longwall: { r: 14.5, back: 9, mobs: ['raptor', 'gryphon'] }, // (Thoradin's Wall)
  orchold: { r: 11, back: 7.5, mobs: ['orc', 'orccaster'] }, // (Hammerfall, Thunder Axe)
  zeppelin: { r: 12, back: 8.5, mobs: ['orc', 'troll'] }, // (Grom'gol)
  blackrock: { r: 13, back: 9, mobs: ['orc', 'orccaster', 'blackwhelp'] }, // (Blackrock Stronghold)
  seafort: { r: 11, back: 7.5, mobs: ['woodbandit', 'banditmage'] }, // (Tiragarde, Northwatch)
  ruinkeep: { r: 13, back: 9, mobs: ['footpad', 'shadowmage'] }, // (Durnholde)
  manor: { r: 10.5, back: 7.5, mobs: ['banshee', 'zombie'] }, // (Mistmantle's, Cold Hearth)
  islekeep: { r: 11.5, back: 8.0, mobs: ['worgen', 'skelmage'] }, // (Caer Darrow, Fenris Keep)
  magetown: { r: 10, back: 7.0, mobs: ['shadowmage', 'banditmage'] }, // (Ambermill)
  monastery: { r: 12, back: 8.5, mobs: ['crusader', 'inquisitor'] }, // (the Scarlet Monastery)
  moonbridge: { r: 9, back: 6.5, mobs: ['nightelf', 'nightelfdruid'] }, // (Moonglade's)
  elflodge: { r: 8.5, back: 6.0, mobs: ['nightelf', 'nightelfdruid'] }, // (Stonetalon Peak)
  cursedtower: { r: 8, back: 5.5, mobs: ['pactwarlock', 'pactenforcer'] }, // (the Tower of Althalaxx)
  fallenhero: { r: 10.5, back: 7.5, mobs: ['naga', 'satyr'] }, // (the Ravencrest Monument)
  taurencamp: { r: 9.5, back: 6.5, mobs: ['tauren', 'taurencaster'] }, // (Red Cloud Mesa, Taurajo, Aparaje)
  hidehut: { r: 7, back: 5.0, mobs: ['orc', 'centaur'] }, // (Kormek's, Tanner's)
  watchers: { r: 11.5, back: 8.0, mobs: ['silithid', 'scorpid'] }, // (the Valley of the Watchers)
  taurenwell: { r: 6.5, back: 4.5, mobs: ['strider', 'kodo'] }, // (Mulgore's three)
  thornmaw: { r: 12, back: 8.5, mobs: ['quilboar', 'earthcaller'] }, // (Razorfen Kraul and Downs)
  wailingcave: { r: 11.5, back: 8.0, mobs: ['raptor', 'centaur'] }, // (the Wailing Caverns)
  earthgate: { r: 12, back: 8.5, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] }, // (Maraudon)
  dwarfkings: { r: 9.5, back: 6.5, mobs: ['trogg', 'troggcaster'] }, // (the Valley of Kings)
  boatlanding: { r: 10, back: 7.0, mobs: ['murloc', 'tideseer', 'crocolisk'] }, // (lakes)
  elfpool: { r: 9.5, back: 6.5, mobs: ['nightelf', 'dryad'] }, // (the elves' lakes)
  waterfall: { r: 11, back: 7.5, mobs: ['murloc', 'bear'] }, // (Stonewatch Falls, Cragpool)
  homestead: { r: 9, back: 6.5, mobs: ['harvestgolem', 'harvestwatcher'] }, // (farms long left)
  tunnelgate: { r: 10.5, back: 7.5, mobs: ['trogg', 'icetroll'] }, // (the dwarves' road tunnels)
  cabin: { r: 8, back: 5.5, mobs: ['bear', 'wolf'] }, // (Brewnall, Misty Pine)
  trollruin: { r: 9, back: 6.5, mobs: ['troll', 'trollaxe', 'trollhexer'] }, // (Stranglethorn's lesser ruins)
  overlook: { r: 9.5, back: 6.5, mobs: ['wolf', 'harpy'] }, // (Gavin's Naze)
  crag: { r: 9.5, back: 6.5, mobs: ['wolf', 'harpy'] }, // (the Overlook Cliffs, Ironstone Plateau: bare rock, nothing built on it, in the zone's own stone: `markLook` in world.ts)
  // Outland's (scripts/blender/lm_outland.py), each after the place named beside it:
  hellfirecitadel: { r: 14, back: 9.5, mobs: ['orc', 'orccaster'] }, // (Hellfire Citadel)
  felorctower: { r: 9, back: 6.0, mobs: ['orc', 'orccaster'] }, // (Broken Hill)
  felorchold: { r: 10, back: 7.0, mobs: ['orc', 'orccaster'] }, // (Zeth'Gor, Bonechewer Ruins)
  forgecamp: { r: 9.5, back: 6.5, mobs: ['infernal', 'felguard'] }, // (the Legion's forge camps)
  fallenreaver: { r: 10, back: 7.0, mobs: ['infernal', 'felguard'] }, // (Expedition Point)
  voidrift: { r: 8, back: 5.5, mobs: ['voidwalker'] }, // (Void Ridge, the Warp Fields)
  felpool: { r: 9.5, back: 6.5, mobs: ['infernal', 'felguard'] }, // (the Pools of Aggonar)
  felthrone: { r: 9.5, back: 6.5, mobs: ['infernal', 'felguard'] }, // (the Throne of Kil'jaeden)
  draeneitemple: { r: 10, back: 7.0, mobs: ['lostone'] }, // (Telhamat, Telredor, Orebor)
  draeneiruin: { r: 9, back: 6.0, mobs: ['lostone'] }, // (Sha'naar, Tuurem, the Twin Spires)
  draeneitomb: { r: 9, back: 6.0, mobs: ['ghoul'] }, // (the Bone Wastes' tombs)
  elftower: { r: 9.5, back: 6.5, mobs: ['nightelf'] }, // (Falcon Watch, Firewing Point)
  maghar: { r: 10, back: 7.0, mobs: ['orc', 'orccaster'] }, // (Mag'har Post, Garadar's villages)
  redcrystal: { r: 8, back: 5.5, mobs: ['infernal'] }, // (Fallen Sky Ridge)
  floatkeep: { r: 8, back: 5.5, mobs: [] }, // (Shatter Point)
  spikepost: { r: 10, back: 7.0, mobs: ['orc', 'orccaster'] }, // (the Horde's posts)
  sporeggar: { r: 10, back: 7.0, mobs: ['crab'] }, // (Sporeggar)
  greatshrooms: { r: 9.5, back: 6.5, mobs: ['crab'] }, // (the Lagoon, Quagg Ridge)
  deadshrooms: { r: 9, back: 6.0, mobs: ['crab'] }, // (the Dead Mire)
  spawnglen: { r: 9, back: 6.0, mobs: ['crab'] }, // (the Spawning Glen)
  shroomcave: { r: 10, back: 7.0, mobs: ['crab'] }, // (Funggor Cavern)
  coilfang: { r: 10, back: 7.0, mobs: ['naga', 'nagacaster'] }, // (Coilfang Reservoir)
  coilpump: { r: 7.5, back: 5.0, mobs: ['naga', 'nagacaster'] }, // (the Bloodscale Grounds)
  nagatemple: { r: 9, back: 6.0, mobs: ['naga', 'nagacaster'] }, // (Darkcrest Shore, Bloodscale Enclave)
  brokenhuts: { r: 9, back: 6.0, mobs: ['lostone'] }, // (the Broken's hamlets)
  shattrath: { r: 14, back: 9.5, mobs: ['lostone'] }, // (Shattrath)
  auchindoun: { r: 12.5, back: 8.5, mobs: ['ghoul'] }, // (Auchindoun)
  arakkoavillage: { r: 10, back: 7.0, mobs: ['arakkoa'] }, // (the arakkoa's veils)
  greatoaks: { r: 9.5, back: 6.5, mobs: ['wolf'] }, // (Raastok Glade, Blackwind Lake)
  terokkrest: { r: 8, back: 5.5, mobs: ['arakkoa'] }, // (Terokk's Rest)
  halaa: { r: 11, back: 7.5, mobs: ['lostone'] }, // (Halaa)
  oshugun: { r: 11, back: 7.5, mobs: ['voidwalker'] }, // (Oshu'gun)
  elementthrone: { r: 11, back: 7.5, mobs: [] }, // (the Throne of the Elements)
  ogrehall: { r: 10.5, back: 7.0, mobs: ['ogre', 'ogremage'] }, // (the ogres' holds)
  gruullair: { r: 11, back: 7.5, mobs: ['ogre', 'ogremage'] }, // (Gruul's Lair)
  bladespires: { r: 10, back: 7.0, mobs: ['boar'] }, // (Blade's Run, Bladespire)
  apexis: { r: 8.5, back: 6.0, mobs: ['blackwhelp'] }, // (Ogri'la, the Crystal Spine)
  bloodring: { r: 9.5, back: 6.5, mobs: ['ogre', 'ogremage'] }, // (the Ring of Blood)
  ringoftrials: { r: 10, back: 7.0, mobs: ['ogre'] }, // (the Ring of Trials)
  ancestors: { r: 9.5, back: 6.5, mobs: [] }, // (the Ancestral Grounds)
  manakeep: { r: 10, back: 7.0, mobs: [] }, // (Kil'sorrow Fortress)
  etherealcamp: { r: 9, back: 6.0, mobs: ['voidwalker'] }, // (the ethereals' camps)
  manaforge: { r: 10.5, back: 7.0, mobs: ['nightelf'] }, // (the manaforges)
  tempestkeep: { r: 12, back: 8.0, mobs: ['voidwalker'] }, // (Tempest Keep)
  ecodome: { r: 9, back: 6.0, mobs: ['nightelf'] }, // (the eco-domes)
  stormspire: { r: 9, back: 6.0, mobs: ['voidwalker'] }, // (the Stormspire)
  kirinvar: { r: 9.5, back: 6.5, mobs: ['apparition'] }, // (Kirin'Var Village)
  minetent: { r: 9, back: 6.0, mobs: ['goblin'] }, // (Trelleum Mine)
  goblinfort: { r: 10.5, back: 7.0, mobs: ['goblin'] }, // (Cosmowrench)
  gyrobridge: { r: 10.5, back: 7.0, mobs: ['goblin'] }, // (the Gyro-Plank Bridge)
  blacktemple: { r: 13, back: 9.0, mobs: ['infernal', 'felguard'] }, // (the Black Temple)
  handofguldan: { r: 12, back: 8.0, mobs: ['infernal', 'felguard'] }, // (the Hand of Gul'dan)
  felforge: { r: 10, back: 7.0, mobs: ['infernal', 'felguard'] }, // (the Deathforge)
  altardamnation: { r: 12, back: 8.0, mobs: [] }, // (the Altar of Damnation)
  // Northrend's (scripts/blender/lm_north.py), each after the place named beside it:
  nexus: { r: 11, back: 7.5, mobs: ['drakonid', 'blackwhelp'] }, // (the Nexus)
  utgarde: { r: 13, back: 9.0, mobs: ['vrykul'] }, // (Utgarde Keep)
  wyrmrest: { r: 13, back: 9.0, mobs: ['dragonspawn', 'drakonid'] }, // (Wyrmrest Temple)
  naxxramas: { r: 12, back: 8.0, mobs: ['geist', 'ghoul', 'nerubian'] }, // (Naxxramas)
  ulduar: { r: 15, back: 10.0, mobs: ['vrykul', 'magnataur'] }, // (Ulduar)
  icecrown: { r: 13, back: 9.0, mobs: ['geist', 'valkyr', 'ghoul'] }, // (Icecrown Citadel)
  drakaltar: { r: 12, back: 8.0, mobs: ['troll', 'trollhexer'] }, // (Zul'Drak's altars)
  gundrak: { r: 13, back: 9.0, mobs: ['troll', 'trollhexer'] }, // (Gundrak)
  crystaltree: { r: 10, back: 7.0, mobs: ['faerie'] }, // (the Unbound Thicket)
  greattree: { r: 10, back: 7.0, mobs: ['faerie', 'stag'] }, // (Crystalsong's Great Tree)
  pillarglimmer: { r: 8.5, back: 6.0, mobs: ['gorilla', 'raptor'] }, // (the Glimmering Pillar)
  pillarsun: { r: 8.5, back: 6.0, mobs: ['gorilla', 'raptor'] }, // (the Suntouched Pillar)
  pillarmoss: { r: 8.5, back: 6.0, mobs: ['gorilla', 'raptor'] }, // (the Mosslight Pillar)
  pillarsky: { r: 8.5, back: 6.0, mobs: ['gorilla', 'raptor'] }, // (the Skyreach Pillar)
  lifeblood: { r: 9.5, back: 6.5, mobs: ['gorilla', 'raptor'] }, // (the Lifeblood Pillar)
  grizzlemaw: { r: 12, back: 8.0, mobs: ['furbolg'] }, // (Grizzlemaw)
  scourgewall: { r: 13, back: 9.0, mobs: ['geist', 'ghoul', 'valkyr'] }, // (Icecrown's gates)
  wrathgate: { r: 13, back: 9.0, mobs: ['geist', 'ghoul'] }, // (Angrathar)
  gorlochut: { r: 9.5, back: 6.5, mobs: ['gorloc'] }, // (the Oracles' villages)
  vrykulred: { r: 10.5, back: 7.0, mobs: ['vrykul'] }, // (Skorn, Nifflevar and the vrykul's villages)
  vrykulblue: { r: 10.5, back: 7.0, mobs: ['vrykul'] }, // (Brunnhildar and the Hyldnir's villages)
  titantemple: { r: 10, back: 7.0, mobs: ['vrykul'] }, // (the Storm Peaks' temples)
  makerhall: { r: 11, back: 7.5, mobs: ['earthen', 'vrykul'] }, // (Bouldercrag's Refuge, the Makers' Perch)
  makerengine: { r: 10, back: 7.0, mobs: ['earthen', 'golem'] }, // (the Engine of the Makers)
  wgtower: { r: 10, back: 7.0, mobs: ['orc', 'vrykul'] }, // (Wintergrasp's towers)
  siegeshop: { r: 9.5, back: 6.5, mobs: ['goblin', 'gnome'] }, // (Wintergrasp's workshops)
  tuskarrcamp: { r: 10, back: 7.0, mobs: ['crab', 'naga'] }, // (the tuskarr's villages)
  taunkacamp: { r: 10.5, back: 7.0, mobs: ['tauren', 'taurencaster'] }, // (the taunka's villages)
  warsonghold: { r: 12, back: 8.0, mobs: ['orc', 'orccaster'] }, // (Warsong Hold)
  niffelem: { r: 12, back: 8.0, mobs: ['frostgiant'] }, // (Dun Niffelem)
  wolvarcamp: { r: 9.5, back: 6.5, mobs: ['wolvar'] }, // (the Frenzyheart's camps)
  beastshrine: { r: 9, back: 6.0, mobs: ['furbolg'] }, // (Rage Fang and Heart's Blood Shrines)
  azureshrine: { r: 10, back: 7.0, mobs: ['drakonid'] }, // (the Azure Dragonshrine)
  rubyshrine: { r: 9.5, back: 6.5, mobs: ['drakonid'] }, // (the Ruby Dragonshrine)
  quelspire: { r: 7.5, back: 5.0, mobs: ['faerie'] }, // (Windrunner's Overlook, Sunreaver's Command)
  loglodge: { r: 10.5, back: 7.0, mobs: ['worgen', 'woodbandit'] }, // (Silverbrook, Solstice Village)
  icebattle: { r: 10, back: 7.0, mobs: ['frostgiant', 'protodrake'] }, // (Thunderfall)
};

/** Whether it's a dungeon's own set piece, and how far (radians) it may turn from facing south: thrones, altars and
 *  shelves have backs, and the camera looks from the south. */
const isSet = (k: MarkKind): k is `dg_${string}` => k.startsWith('dg_');
const SET_TURN = 0.35;
/** The way a landmark faces whatever is near it (`face` in MARK, degrees from south, east positive), if its WoW one's is known. */
const turned = (k: MarkKind) => { const d = MARK[k as OwnMark]?.face; return d === undefined ? undefined : d * Math.PI / 180; };

const CELL = 4; // (world.ts's: scenery cells, in metres)

/** The plains' farmland's fields (Cave.farm, Steve 2026-12-15): Westfall's patchwork. The farmland is cut into plots
 *  (PLOT cells by PLOT_Z, the last row and column of each left as a grassy track between them), each plot one crop
 *  turned one way; plots thin out toward the farmland's fraying edge (a patch here and there, then none) so it fades
 *  into the plains. Broken fences along some of the fields' edges, hay, barrels, crates and sacks about them and on the
 *  fallow ground. Flat props, no collision; field cells join `clear`, so the zone's own scenery and ground cover leave
 *  them be (the fallow cells keep the farmland's own: `WILD_FARM`, `plains_farm` cover). A random stream of its own. */
const PLOT = 5, PLOT_Z = 4;
const FIELDS: [string, number][] = [['lm_field_wheat', 0.45], ['lm_field_furrow', 0.2], ['lm_field_cabbage', 0.15], ['lm_field_pumpkin', 0.2]];
export function farmFields(seed: number, cave: Cave, avoid: Vec[], cells: Map<string, Prop[]>, clear: Set<string>): void {
  const farm = cave.farm;
  if (!farm) return;
  let s = (seed ^ 0x5f1e1d5) >>> 0;
  const r = () => { let v: number; [v, s] = rand(s); return v; };
  const key = (cx: number, cz: number) => `${cx},${cz}`;
  const ox = Math.floor(r() * PLOT), oz = Math.floor(r() * PLOT_Z), plots = new Map<string, { crop: string; turn: number; on: boolean }>();
  const plotOf = (cx: number, cz: number) => {
    const px = Math.floor((cx + ox) / PLOT), pz = Math.floor((cz + oz) / PLOT_Z), k = key(px, pz);
    if (!plots.has(k)) {
      // (Whether the plot's sown at all: all of them in the middle, fewer and fewer out toward the edge.)
      const mx = (px * PLOT - ox + PLOT / 2) * CELL, mz = (pz * PLOT_Z - oz + PLOT_Z / 2) * CELL, d = Math.hypot(mx - farm.x, mz - farm.z);
      let t = r(), crop = FIELDS[0][0];
      for (const [f, w] of FIELDS) { if (t < w) { crop = f; break; } t -= w; }
      plots.set(k, { crop, turn: r() < 0.5 ? 0 : Math.PI / 2, on: r() < 1.05 - Math.max(0, d - farm.r * 0.45) / (farm.r * 0.6) });
    }
    return plots.get(k)!;
  };
  const mod = (n: number, m: number) => ((n % m) + m) % m, track = (cx: number, cz: number) => mod(cx + ox, PLOT) === PLOT - 1 || mod(cz + oz, PLOT_Z) === PLOT_Z - 1;
  const sown = new Set<string>(), fallow: [number, number][] = [];
  for (const k of [...farm.cells].sort()) {
    const [cx, cz] = k.split(',').map(Number), x = (cx + 0.5) * CELL, z = (cz + 0.5) * CELL;
    if (!cave.open.has(k) || cave.water.has(k) || cave.lava.has(k) || cave.built.has(k) || clear.has(k) || cells.has(k)) continue;
    if (avoid.some(a => Math.hypot(a.x - x, a.z - z) < 6)) continue;
    const p = plotOf(cx, cz);
    // (No field right up against the farmland's edge: a cell of its own grass first, so the fields never stop dead at the plains.)
    const rim = [-1, 0, 1].some(i => [-1, 0, 1].some(j => !farm.cells.has(key(cx + i, cz + j))));
    if (track(cx, cz) || !p.on || rim) { fallow.push([cx, cz]); continue; }
    cells.set(k, [{ kind: p.crop, x, z, rot: p.turn + (r() < 0.5 ? 0 : Math.PI), scale: 1, r: 0 }]);
    clear.add(k); sown.add(k);
  }
  // (Steve, 2026-12-15: "a few broken fences and other props like barrels, hay bales": a broken split-rail fence
  // along some of the fields' edges, and hay, barrels, crates and sacks left about the fields and the fallow ground.)
  const bits = (cx: number, cz: number, here: Prop[], odds: number) => {
    if (r() > odds) return;
    const x = (cx + 0.5) * CELL, z = (cz + 0.5) * CELL, [kind, scale, rad] = pick(r(), FARM_BITS), dx = (r() - 0.5) * 2.4, dz = (r() - 0.5) * 2.4;
    here.push({ kind, x: x + dx, z: z + dz, rot: r() * 6.28, scale: scale * (0.9 + r() * 0.2), r: rad });
    if (kind === 'mk_barrel' && r() < 0.6) here.push({ kind: 'mk_barrel', x: x + dx + 0.75, z: z + dz + 0.2, rot: r() * 6.28, scale, r: rad });
  };
  for (const k of sown) {
    const [cx, cz] = k.split(',').map(Number), x = (cx + 0.5) * CELL, z = (cz + 0.5) * CELL, here = cells.get(k)!;
    for (const [dx, dz] of [[1, 0], [-1, 0], [0, 1], [0, -1]] as const) {
      if (sown.has(key(cx + dx, cz + dz)) || r() > 0.3) continue;
      here.push({ kind: 'lm_fence_broken', x: x + dx * (CELL / 2 - 0.1), z: z + dz * (CELL / 2 - 0.1), rot: (dx ? Math.PI / 2 : 0) + (r() < 0.5 ? 0 : Math.PI), scale: 1, r: 0 });
    }
    bits(cx, cz, here, 0.07);
  }
  // (On the fallow ground and the tracks: the props only, the farmland's own grass and scenery left round them.)
  for (const [cx, cz] of fallow) {
    const here: Prop[] = [];
    bits(cx, cz, here, 0.05);
    if (here.length) cells.set(key(cx, cz), here);
  }
}

/** The mobs whose camps a landmark would rather stand behind. */
export const markMobs = (k: MarkKind): EnemyType[] => MARK[k as OwnMark]?.mobs ?? [];
/** How much ground a landmark keeps clear round it (m). */
export const markRadius = (k: MarkKind): number => MARK[k as OwnMark]?.r ?? DG_MODEL[k].r + 0.8;
/** A landmark's name, as it's spoken of (a dungeon's set piece: its place's). */
export const markName = (k: MarkKind): string => MARK_NAMES[k as OwnMark] ?? Object.values(MAPS).flatMap(m => m.marks).find(m => m[1] === k)?.[0] ?? 'the landmark';

/** The landmarks rebuilt from WoW's pictures (Steve 2026-12-24), by what they are and whose zone they're in: the model drawn for each
 *  (a list goes to the zone's own in turn, '' keeps the landmark's first model; `all` is any zone not named). Models:
 *  scripts/blender/lm_human.py. */
const DRESSED: Partial<Record<MarkKind, Record<string, string | string[]>>> = {
  tower: { all: 'lm_watchtower' },
  watchpost: { redridge: 'lm_watchtower', epl: 'lm_watchtower', blastedlands: 'lm_watchtower', dustwallow: 'lm_watchtower' },
  magetower: { all: 'lm_azora', redridge: 'lm_ilgalar' }, cursedtower: { darkshore: 'lm_ilgalar' },
  lakekeep: { all: 'lm_stonewatch' }, seafort: { all: 'lm_tiragarde', howlingfjord: 'lm_stonewatch' }, islekeep: { all: 'lm_fenris_keep' },
  highkeep: { all: 'lm_stromgarde' }, ruinkeep: { hillsbrad: 'lm_stromgarde' }, crusade: { all: 'lm_hearthglen' },
  minehead: { plains: 'lm_mine_house', westfall: 'lm_mine_house', hillsbrad: 'lm_mine_house_brown', silverpine: 'lm_mine_house_brown', lochmodan: 'lm_mine_house_brown' },
  lighthouse: { westfall: 'lm_westfall_light' }, violetdome: { alterac: 'lm_dalaran_dome' },
  mill: { plains: 'lm_sawmill', redridge: 'lm_sawmill_red', hillsbrad: 'lm_pyrewood' }, loggingcamp: { plague: 'lm_sawmill_brown', grizzly: 'lm_sawmill_brown' },
  farmstead: { plains: 'lm_pumpkin_farm', westfall: ['lm_thatch_farm', 'lm_old_farm'], arathi: 'lm_red_farm', hillsbrad: 'lm_red_farm', borean: 'lm_red_farm', tirisfal: 'lm_grey_farm', plague: 'lm_grey_farm' },
  homestead: { westfall: 'lm_old_farm', haunted: 'lm_grey_farm', arathi: 'lm_red_farm' },
  barn: { all: 'lm_grey_farm', westfall: 'lm_old_farm', arathi: 'lm_red_farm', dunmorogh: '' },
  burntvillage: { westfall: 'lm_moonbrook', alterac: 'lm_pyrewood', silverpine: 'lm_pyrewood', epl: 'lm_pyrewood' }, towngate: { plague: 'lm_pyrewood' },
  stones: { all: 'lm_remembrance', desert: '' },
  // The night elves' (lm_elven.py): a list runs in the order of the zone's marks, '' keeping the old tree.
  moontree: { teldrassil: 'lm_raynewood', moonwood: ['', '', 'lm_raynewood'] }, moonwell: { all: 'lm_grove_well' }, corruptwell: { all: 'lm_tainted_well' },
  sentineltower: { all: 'lm_sentinel_post', epl: 'lm_quel_lodge', hinterlands: 'lm_quel_lodge', dustwallow: 'lm_watchtower' },
  elflodge: { all: 'lm_elven_hall' }, barrow: { all: 'lm_barrow_den', thousandneedles: '', howlingfjord: '' }, dreamgate: { all: 'lm_dream_portal' },
  starfallruins: { all: 'lm_marble_ruins', darkshore: ['lm_marble_ruins', 'lm_fallen_columns'], felwood: 'lm_fallen_columns', desolace: 'lm_fallen_columns' },
  searuins: { all: 'lm_fallen_columns', cove: 'lm_eldarath_temple', moonwood: 'lm_marble_ruins' }, greatruin: { forest: 'lm_dire_gate' }, glaive: { all: 'lm_masters_glaive' },
  furbolgden: { all: 'lm_furbolg_logs' },
};
DRESSED.burntvillage!.teldrassil = 'lm_elven_hall_violet'; DRESSED.lighthouse!.cove = 'lm_eldara_tower';
/** How far a rebuilt landmark turns from the camera (radians): toward its camp, but never so far that its front is lost. */
const FRONT_TURN = 0.6;
/** A zone's landmarks, each where its map puts it, facing its camp: their pieces and their
 *  cleared ground, as `placeMarks` lays them. */
export function placeMarksAt(seed: number, anchors: { kind: MarkKind; x: number; z: number; rot: number }[], cells: Map<string, Prop[]>, clear: Set<string>, square = false, zone = ''): Mark[] {
  let s = (seed ^ 0x2c1b3c6d) >>> 0;
  const r = () => { let v: number; [v, s] = rand(s); return v; };
  const key = (cx: number, cz: number) => `${cx},${cz}`;
  const seen: Partial<Record<MarkKind, number>> = {};
  return anchors.map(a => {
    const dress = DRESSED[a.kind], own = dress?.[zone] ?? dress?.all, nth = seen[a.kind] ?? 0, look = Array.isArray(own) ? own[nth % own.length] : own;
    seen[a.kind] = nth + 1;
    const R = markRadius(a.kind), m: Mark = { kind: a.kind, x: a.x, z: a.z, r: R, rot: square ? (isSet(a.kind) ? 0 : Math.round(a.rot / (Math.PI / 2)) * Math.PI / 2) : isSet(a.kind) ? Math.max(-SET_TURN, Math.min(SET_TURN, a.rot)) : turned(a.kind) ?? (look ? Math.max(-FRONT_TURN, Math.min(FRONT_TURN, a.rot)) : a.rot), ...(look ? { look } : {}) };
    for (const p of markProps(m, r)) { const k = key(Math.floor(p.x / CELL), Math.floor(p.z / CELL)); cells.set(k, [...(cells.get(k) ?? []), p]); }
    for (let cx = Math.floor((a.x - R) / CELL); cx <= Math.floor((a.x + R) / CELL); cx++) for (let cz = Math.floor((a.z - R) / CELL); cz <= Math.floor((a.z + R) / CELL); cz++) {
      if (Math.hypot((cx + 0.5) * CELL - a.x, (cz + 0.5) * CELL - a.z) < R) clear.add(key(cx, cz));
    }
    return m;
  });
}

const pick = <T,>(r: number, list: T[]) => list[Math.min(list.length - 1, Math.floor(r * list.length))];
const HW = 0.9, MK = 1.1, FOREST_K = 0.73; // (the Halloween Bits' and the Props MegaKit's sizes, as world.ts draws them)
/** What's left lying about the golems' fields: kind, size, collision radius. */
const FARM_BITS: [string, number, number][] = [['lm_haybale', 1, 0.6], ['lm_haybale', 1, 0.6], ['lm_haystack', 1, 0.9], ['mk_barrel', MK, 0.4], ['sack', 1, 0]];

type Block = [number, number, number];
/** A run of collision spots along a wall, from x0 to x1 across at lz (a landmark's own frame: x across, z toward its front). */
const row = (x0: number, x1: number, lz: number, rad: number): Block[] => { const n = Math.max(1, Math.ceil((x1 - x0) / (rad * 1.3))); return Array.from({ length: n + 1 }, (_, i): Block => [x0 + (x1 - x0) * i / n, lz, rad]); };
/** The same along part of an oval, `a0` to `a1` degrees (90 the back). */
const arc = (x: number, z: number, rx: number, rz: number, a0: number, a1: number, rad: number): Block[] => {
  const n = Math.ceil((a1 - a0) / 180 * Math.PI * Math.max(rx, rz) / (rad * 1.5));
  return Array.from({ length: n + 1 }, (_, i): Block => { const a = (a0 + (a1 - a0) * i / n) / 180 * Math.PI; return [x + Math.cos(a) * rx, z - Math.sin(a) * rz, rad]; });
};
/** Spots on the right, and the same on the left. */
const both = (b: Block[]): Block[] => b.flatMap(([x, z, r]): Block[] => [[x, z, r], [-x, z, r]]);
/** What's solid in each (its own frame, z toward its front), and what grows round it. */
const FARM: Block[] = [[-4.6, -5.2, 2.4], [-3.8, -2.4, 2.3], [3.0, -4.4, 1.7], [5.0, -4.0, 1.7], [6.9, 6.2, 1.2]];
const KEEP = (y: number): Block[] => [[0, -y - 0.6, 2.4], [0, 1.2 - y, 1.9], [-3.35, 1.1 - y, 1.6], [3.35, 0.9 - y, 1.6], [2.6, -2.4 - y, 1.3], [-1.2, -2 - y, 1.3]];
const COTTAGES: Block[] = [[-6.3, -2, 1.7], [-4.5, -3.2, 1.7], [-1.1, -5.4, 1.7], [1.4, -5.4, 1.7], [4.8, -3, 1.6], [6.4, -1.8, 1.6], [0, 1, 1.9], [4.2, 2, 0.9], [-8.3, 0.6, 0.6]];
const SAW: Block[] = [[-3, -1.6, 2.2], [0, -1.6, 2.2], [3, -1.6, 2.2], [-2.4, 2.4, 1.3], [1.0, 2.4, 1.3], [5.6, 3.4, 1.4], [-6.4, -0.6, 1.0], [-6.9, 3.6, 0.8], [3.6, 6.4, 0.7]];
const MINE: Block[] = [[0.4, -3.6, 3.4], [-1.5, 0, 0.7], [-1.5, 1.6, 0.5], [2.3, 0, 0.7], [2.3, 1.6, 0.5], [0.4, 0, 1.4], [-3.6, 1.6, 1.4], [-4, -1.6, 1.9], [4.1, -2.2, 2.0], [3.6, 3.2, 0.8]];
const LEAFY: [string, number][] = [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]], BARE: [string, number][] = [['rb_stone_l', 0.9], ['hw_dead_s', HW * 1.3]];
const ELVEN: [string, number][] = [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]], RUINED: [string, number][] = [['f_bush_2_a', 1.2], ['rubble_half', 0.6]];
const HALL: Block[] = [...row(-3.2, 3.2, -2.4, 2.1), ...row(-3.8, 3.8, -0.2, 1.0), ...both([[4, 1.6, 0.6], [2.4, 2, 0.4]]), [-5.4, 3.6, 0.6]];
const BUILT: Record<string, [blocks: Block[], ring: [string, number][]]> = {
  lm_watchtower: [[[0, 0, 3.0], ...arc(0, 0, 4.7, 14, -52, 232, 0.55), ...both([[2.75, 5.6, 0.4], [2.75, 7.2, 0.4]])], LEAFY],
  lm_azora: [[[0, 0, 3.3], [0, 3.4, 1.4], ...both([[1.75, 5.7, 0.4]])], LEAFY], lm_ilgalar: [[[0, 0, 3.3], [0, 3.4, 1.4], ...both([[1.75, 5.7, 0.4]])], LEAFY],
  lm_stonewatch: [[...KEEP(1.6), [-7.3, 3, 1.5], [7.3, 3.4, 1.5], [6.9, -5.6, 1.45], [-6.9, -5.8, 1.45], ...both([[7.2, 1, 0.6], [7.1, -0.6, 0.6], [7, -2.2, 0.6], [7, -3.8, 0.6], [5.2, 3.9, 0.6], [4, 4.4, 0.6]]), ...row(-5, 5, -5.9, 0.6)], LEAFY],
  lm_tiragarde: [[...KEEP(2.6), ...both([[5.4, 5.2, 1.95], [7.2, 3, 0.6], [7.7, 1.4, 0.6], [8.2, -0.1, 0.6], [8.4, -1.9, 1.2], [7.9, -3.6, 0.6], [7.2, -5, 0.6]]), ...row(-6.4, 6.4, -6.4, 0.6)], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  lm_fenris_keep: [[...KEEP(1.6), [7.2, 2.6, 1.6], [7, -5.4, 1.45], [-7, -5.4, 1.45], ...both([[7, 0.6, 0.6], [7, -1, 0.6], [7, -2.6, 0.6], [7, -3.8, 0.6]]), ...row(-5.4, 5.4, -5.8, 0.6)], LEAFY],
  lm_hearthglen: [[[-5, -1.6, 2.6], [-1.9, 3.4, 1.5], [4.9, 3.4, 1.5], [6.7, 2.7, 0.6], [7.8, 1.6, 0.6], [8, 0, 0.6], [8, -1.6, 0.6], [8, -3.2, 0.6], [8, -5.4, 1.3], [2.6, -2.2, 1.7], [3.2, -4.4, 1.7]], LEAFY],
  lm_mine_house: [MINE, LEAFY], lm_mine_house_brown: [MINE, LEAFY],
  lm_westfall_light: [[[0, -1.4, 2.4], [1.4, 1.5, 1.9], [-3.6, 0.6, 1.9], [4, -0.4, 1.9], [-2.4, -3.6, 1.8], [3.2, -3.4, 1.7]], [['pk_rock_3', 1.6], ['lm_driftwood', 1]]],
  lm_dalaran_dome: [[[0, -1.6, 6.4], ...both([[6.6, 5.0, 1.5], [2.8, 7.4, 1.4]])], [['un_pine_2', 1.9], ['f_rock_3_b', 0.9]]],
  lm_sawmill: [SAW, LEAFY], lm_sawmill_red: [SAW, LEAFY], lm_sawmill_brown: [SAW, LEAFY],
  lm_pumpkin_farm: [FARM, LEAFY], lm_red_farm: [FARM, LEAFY], lm_old_farm: [FARM, LEAFY], lm_grey_farm: [FARM, BARE],
  lm_thatch_farm: [[[-3.6, -2.6, 2.4], [-1, -2.6, 2.7], [1.6, -2.6, 2.7], [-3, 3.4, 0.9], [-7.3, 1.2, 0.8], [6.3, -0.6, 0.9], [7.1, 1.4, 0.7], [5.9, 3.2, 0.8]], LEAFY],
  lm_moonbrook: [COTTAGES, LEAFY], lm_pyrewood: [COTTAGES, BARE],
  lm_remembrance: [[[0, 0, 1.3], [-5.4, 0.6, 0.8], [-2.6, -2.9, 1.1], [-2.9, 3.2, 1.0], [3.4, -2.8, 1.1], [5.2, 0.8, 0.9], [5.9, -2.6, 0.6], [-5.6, -3, 0.7]], LEAFY],
  lm_raynewood: [[[0, 0, 4.0], [0, 3.4, 1.5], ...both([[1.25, 5.7, 0.45]]), [-5.6, 4.9, 1.0], [5.2, 0.6, 0.9], [-4.8, 0.6, 0.9]], ELVEN],
  lm_elven_hall: [HALL, ELVEN], lm_elven_hall_violet: [HALL, ELVEN],
  lm_sentinel_post: [[...both([[1.85, 1.85, 0.75], [1.85, -1.85, 0.75]]), [0, 0, 1.6], [-2.6, 1.2, 0.8]], ELVEN],
  lm_barrow_den: [[[0, -4, 4.0], [-4.2, -3.2, 2.6], [4.2, -3.2, 2.7], [0, -0.6, 1.8], ...both([[2.1, 0.3, 0.7]]), [-5.4, 0.2, 0.8], [5.7, 0, 0.8], [-3.6, 3.4, 0.6], [3.9, 2.8, 0.6]], ELVEN],
  lm_grove_well: [[[0, 0, 4.2], ...both([[3.5, -3.1, 0.7]]), [0, -4.1, 0.6]], ELVEN], lm_tainted_well: [[[0, 0, 4.4], [-3.3, -3.0, 0.7], [0, -3.9, 0.6]], [['hw_dead_s', HW * 1.3], ['mw_mush', 3]]],
  lm_dream_portal: [[[0, -5.8, 3.0], ...row(-2.6, 2.6, -0.4, 1.4), [0, 1.7, 1.2], ...both([[2.9, 2, 0.7], [4.4, -1.2, 0.8]])], ELVEN],
  lm_marble_ruins: [[...arc(0, -0.6, 5.6, 5.6, 22, 74, 0.6), ...arc(0, -0.6, 5.6, 5.6, 110, 166, 0.6), ...arc(0, -0.2, 7.6, 7.6, 62, 120, 0.6), ...arc(0, -0.6, 5.6, 5.6, 198, 230, 0.6), ...arc(0, -0.6, 5.6, 5.6, 318, 342, 0.6), ...both([[3.6, -5.2, 0.7], [1.3, -6.1, 0.7]]), [-6.2, -1.8, 0.7], [6.2, -2.2, 0.7], [-0.5, -0.2, 0.7]], RUINED],
  lm_fallen_columns: [[[-4.6, -3.6, 0.8], [-2.9, -3.8, 0.8], [4.4, -3.8, 0.8], [1.6, -5.4, 0.8], [-6.3, 0.4, 0.7], [6, 0.6, 0.7], [2.6, 3.8, 0.7], [-0.6, -5.6, 0.7], [4.2, -0.9, 0.7], [2.8, -0.9, 0.6], ...arc(0, -0.4, 4.6, 4.6, 202, 236, 0.6)], RUINED],
  lm_eldarath_temple: [[[0, -2.4, 5.2], [0, 2.6, 1.8], ...both([[6.8, -2.8, 1.7]]), [5, 3, 0.6], [-4.9, 3.4, 0.6]], RUINED],
  lm_eldara_tower: [[[0, 0, 3.1], ...both([[3.4, -1.4, 1.7], [2, -3.5, 1.5]]), [-3.8, 1.4, 0.9], [4, 1.2, 1.0]], [['pk_rock_3', 1.6], ['lm_driftwood', 1]]],
  lm_dire_gate: [[...both([[6.4, -0.6, 3.0], [1.9, -4, 0.7], [2.75, -4, 0.7], [9.8, -0.9, 0.7], [10.9, -0.9, 0.7]])], RUINED],
  lm_masters_glaive: [[[0, -1.6, 2.3], [0, 0.6, 1.7], [0, 2.4, 1.2], ...both([[8, -2.6, 1.0]]), [-3.6, -3.2, 1.0], [3.2, -4.4, 1.1], [7.6, -2.2, 1.1], [-7.2, 3.6, 0.8], [-3.4, 1.6, 0.8], [3.8, 1.4, 0.8], [7.4, 3.6, 0.8], [-2.4, -6, 0.8], [1.6, -6.4, 0.8]], ELVEN],
  lm_quel_lodge: [[...row(-1.4, 1.4, -0.4, 1.8), ...row(-1.4, 1.4, -3.6, 1.9), ...both([[4.8, -3.2, 1.8], [1.95, 3.7, 0.7]])], LEAFY],
  lm_furbolg_logs: [[[-3.1, -0.9, 1.6], [-4.1, -3, 1.7], [3.7, -1.7, 1.5], [4.8, -3.6, 1.5], [0.3, -5.6, 1.3], [0, -1, 0.7], [0, 3.4, 0.9]], LEAFY],
};
BUILT.lm_stromgarde = BUILT.lm_fenris_keep;
/** The landmarks that are one model and a little scenery round it: the model, where it's solid, and what grows or lies about. */
const SIGHTS: Partial<Record<MarkKind, [string, Block[], [string, number][]]>> = {
  bulwark: ['lm_bulwark', [...both(row(2.2, 10.5, -1.2, 0.8)), ...both(row(2.6, 9.6, 2.1, 0.7)), ...both([[4.2, -3.3, 1.7]]), [8.2, 4.2, 1.1]], [['hw_dead_s', HW * 1.3], ['rubble_half', 0.6], ['hw_grave_broken', HW * 1.2]]],
  longwall: ['lm_long_wall', [...row(-12, -3.6, -0.4, 1.8), ...row(4.2, 12, -0.4, 1.8), [12.2, -0.6, 2.7]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  orchold: ['lm_orc_hold', [[0, -2.2, 3.8], [-6.6, -0.6, 2.2], [6.4, -0.4, 1.8], [0, 4.2, 1.0], [-6.4, 3.3, 0.9], ...arc(0, -1, 9.2, 7, -28, 209, 0.7)], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  zeppelin: ['lm_zeppelin', [[4.6, -1.6, 2.7], [-3.4, -1, 2.4], ...row(-9, -5, 0.7, 0.5), ...row(7.8, 10.8, 0.6, 0.5), [1.5, 1.3, 0.8]], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  blackrock: ['lm_blackrock_hold', [...row(-6, 6, -1, 2), ...row(-9, 9, -3.4, 3), ...both([[3, 2.6, 0.9], [7.4, 1.8, 0.7], [8.8, 1.8, 0.7]])], [['lm_obsidian_a', 0.8], ['lm_basalt', 0.7]]],
  ruinkeep: ['lm_ruin_keep', [[1.6, -3, 4.1], ...row(-10, -3, -1.8, 0.9), ...row(6, 12, -0.8, 0.9), [-3.6, 2.6, 1.4], [1.2, 2.6, 1.4]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  manor: ['lm_haunted_manor', [...both([[4.6, -1.4, 3.0]]), ...row(-3, 3, -2, 2), ...both(row(1.6, 8.5, 4, 0.4))], [['hw_dead_s', HW * 1.3], ['rubble_half', 0.6], ['hw_grave_broken', HW * 1.2]]],
  magetown: ['lm_mage_town', [[-5.6, -1.4, 2.6], [5.8, -1, 2.6], [-0.8, -5.6, 3], [4, -5.8, 1.8], [0, -0.2, 0.9]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  monastery: ['lm_scarlet_monastery', [...row(-10, 10, -2.4, 2.2), ...both([[3.9, -1.4, 1.9], [2.7, 2.6, 0.3]]), [0, 1.2, 2]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  moonbridge: ['lm_moon_bridge', [...both([[3, 0, 3.7], [6.4, 0, 1.4], [7.4, 1.35, 0.4], [7.4, -1.35, 0.4]])], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  cursedtower: ['lm_cursed_tower', [[0, -1, 3.7], [-3.4, 3.8, 0.5], [0, 4.6, 0.5], [3.4, 3.8, 0.5]], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  fallenhero: ['lm_fallen_hero', [[-4.4, -2.6, 3.3], ...row(0.5, 7.5, 1.3, 1.7), [4.6, 3.2, 1.2]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  taurencamp: ['lm_tauren_camp', [[-5.2, -1.6, 2.4], [5, -1.8, 2.4], [-1, -5, 2.7], [3.2, -5, 0.8], [0, 0.8, 1.1], [-2.4, 1.6, 0.8], [7.4, 1.4, 0.9], [-7.6, 1.6, 0.9], ...both([[1.9, 5, 0.3]])], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  hidehut: ['lm_hide_hut', [[0, -1.6, 2.9], [4.6, 0.2, 1.2], [-4.2, 1, 1.1], [1.6, 2.8, 0.8]], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  watchers: ['lm_stone_watchers', [[0, -3.6, 2.9], ...both([[6.6, -1.4, 2.9]]), [4, 3, 1.2]], [['ds_cactus_4', 2], ['ds_grass_3', 2.4]]],
  taurenwell: ['lm_tauren_well', [[0, 0, 1.9], ...both([[2.3, 2.3, 0.35], [2.3, -2.3, 0.35]]), [-3.4, 1.2, 0.7], [3.4, 1.4, 0.5]], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  thornmaw: ['lm_thorn_maw', [...row(-7.5, 7.5, -3.2, 3.2), ...both([[3.6, 0, 1.2], [7, 0, 1.2], [9.2, 0.2, 0.7], [3, 3.4, 0.3]]), [0, -1, 1.9]], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  wailingcave: ['lm_wailing_cave', [...row(-7.5, 7.5, -3.6, 3.4), ...both([[2.1, 0, 1]]), [0, -1.4, 2.3], [3.4, 3.2, 2.2]], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  earthgate: ['lm_earth_gate', [...row(-8, 8, -3.4, 3), [0, -1.6, 2.5], ...both([[5, 0.4, 1.8], [8.2, 0.8, 0.9]])], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  dwarfkings: ['lm_dwarf_kings', [...both([[4.8, -1.2, 2.4], [2.1, 2.8, 0.8]]), [0, -4.6, 0.9]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  boatlanding: ['lm_boat_landing', [...both([[4.6, -2.2, 3.2]]), [0, -4, 3.2], [0, 0.4, 1.2], [0, 2.6, 1.2], ...row(-5.6, -3.2, 3.6, 0.3), [2.7, 4.1, 0.8]], [['rb_stone_l', 0.9]]],
  elfpool: ['lm_elf_pool', [...both([[2.4, 0, 3.4]]), [0, -4.4, 1.5], ...arc(0, 0, 6.8, 5.7, -10, 188, 0.5)], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  waterfall: ['lm_waterfall', [...row(-5, 5, -4.6, 3.3), ...both([[8, -1.4, 2.8], [2.6, 1.6, 3.4]])], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  homestead: ['lm_homestead', [[-3.2, -2.8, 2.5], [-0.4, -2.8, 2.5], [4.6, -0.4, 1.4], [3.2, 3.2, 1.2], [-4.6, 3.2, 0.4], ...row(-7, -2, 4.8, 0.3)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  tunnelgate: ['lm_tunnel_gate', [...row(-7, 7, -3.4, 3), [0, -1.4, 2.4], ...both([[2.7, -0.4, 1.2], [3.6, 3.4, 0.2]]), ...row(-2.6, 1.6, 2.4, 0.3), [5, 0.2, 0.9], [5.4, 1.6, 0.8]], [['rb_stone_l', 0.9]]],
  cabin: ['lm_mountain_cabin', [...row(-2.4, 2.4, -2, 2.7), ...row(-2.6, 2.6, 1, 0.9), [3.5, -3, 0.8], [-4.2, -0.8, 1], [-4, 3, 1]], [['rb_stone_l', 0.9]]],
  trollruin: ['lm_troll_ruin', [...row(-3.4, 3.4, -2, 3), ...both([[4.4, 0.6, 0.9]]), [6.2, 2.7, 1.2]], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  overlook: ['lm_overlook', [[3.6, -4, 3], [0.6, -3, 3.3], [-2.6, -2.2, 3], [-5, -1, 2.8], ...row(-2, 4, 0.6, 0.9)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  nexus: ['lm_nexus', [[0, 0, 4.6], ...both([[4.6, 0, 1.6], [3.4, 3.4, 1.4]])], [['rb_stone_l', 0.9]]],
  utgarde: ['lm_utgarde', [...row(-4.6, 4.6, -2, 2.8), ...both([[7.4, -4, 3.2]])], [['rb_stone_l', 0.9]]],
  wyrmrest: ['lm_wyrmrest', [[0, 0, 8.2]], [['rb_stone_l', 0.9]]],
  naxxramas: ['lm_naxxramas', [[0, 5.4, 2.2], ...both([[4.4, 2.6, 0.8]])], [['rb_stone_l', 0.9]]],
  ulduar: ['lm_ulduar', [...row(-11, 11, -1.6, 2.4), [0, 1.2, 2.2]], [['rb_stone_l', 0.9]]],
  icecrown: ['lm_icecrown', [[0, 0, 7.4]], [['rb_stone_l', 0.9]]],
  drakaltar: ['lm_drak_altar', [...row(-5.6, 5.6, -2, 3.4), ...row(-5.6, 5.6, 1.6, 1.6)], [['rb_stone_l', 0.9]]],
  gundrak: ['lm_gundrak', [...row(-5.4, 5.4, -2.6, 3.6), [0, 3, 1.6], [0, 8, 2.2], ...both([[5.4, 3.6, 1.0]])], [['rb_stone_l', 0.9]]],
  crystaltree: ['lm_crystal_tree', [[0, 0, 2.2]], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  greattree: ['lm_great_tree', [[0, -0.8, 2.8]], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  pillarglimmer: ['lm_pillar_glimmer', [[0, -0.6, 4.0], ...both([[2.9, 1.4, 1.2]])], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  pillarsun: ['lm_pillar_sun', [[0, -0.6, 4.0], ...both([[2.9, 1.4, 1.2]])], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  pillarmoss: ['lm_pillar_moss', [[0, -0.6, 4.0], ...both([[2.9, 1.4, 1.2]])], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  pillarsky: ['lm_pillar_sky', [[0, -0.6, 4.0], ...both([[2.9, 1.4, 1.2]])], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  lifeblood: ['lm_lifeblood', [...row(-4, 4, -1.8, 2.4), ...both([[2.4, 0.8, 1.3], [5, 1.6, 1.2]])], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  grizzlemaw: ['lm_grizzlemaw', [...arc(0, 0, 7.4, 7.4, -48, 228, 1.5)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  scourgewall: ['lm_scourge_wall', [...row(-10.5, 10.5, -1.2, 1.9)], [['rb_stone_l', 0.9]]],
  wrathgate: ['lm_wrathgate', [...row(-10.5, 10.5, -1.2, 1.9), ...both(row(4.4, 10, 3.2, 0.5))], [['rb_stone_l', 0.9]]],
  gorlochut: ['lm_gorloc_huts', [...both([[4.2, -0.4, 2.7]]), [0.2, -4, 2.5]], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  vrykulred: ['lm_vrykul_red', [[-4.4, -0.6, 2.2], ...row(3.1, 3.3, -3, 2.5), [3.2, 0, 2.5], ...both(row(2.4, 6.8, 4, 0.4))], [['rb_stone_l', 0.9]]],
  vrykulblue: ['lm_vrykul_blue', [[-4.4, -0.6, 2.2], ...row(3.1, 3.3, -3, 2.5), [3.2, 0, 2.5], ...both(row(2.4, 6.8, 4, 0.4))], [['rb_stone_l', 0.9]]],
  titantemple: ['lm_titan_temple', [[0, -0.4, 6.4]], [['rb_stone_l', 0.9]]],
  makerhall: ['lm_maker_hall', [...row(-4.4, 4.4, -0.6, 2.4), ...row(-6.4, 5.4, -4, 2.8)], [['rb_stone_l', 0.9]]],
  makerengine: ['lm_maker_engine', [[0, 0, 7]], [['rb_stone_l', 0.9]]],
  wgtower: ['lm_wg_tower', [[0, -0.6, 5.0], ...both([[6.4, -0.6, 1.5]]), [0, 5.6, 1.4]], [['rb_stone_l', 0.9]]],
  siegeshop: ['lm_siege_shop', [...row(-3.6, 3.6, -1, 3.0), [5.6, 1, 0.8]], [['rb_stone_l', 0.9]]],
  tuskarrcamp: ['lm_tuskarr', [...both([[4.5, -1.9, 2.7]]), [0, -5, 2.5], [0, 2.6, 1.6], [0, 5, 1.2], [3.4, 2.4, 0.9]], [['rb_stone_l', 0.9]]],
  taunkacamp: ['lm_taunka', [...row(-2.8, 2.8, -2.6, 2.8), ...both([[5.2, -0.6, 1.0]]), [0, -6, 1], [0, 2.4, 0.8], ...both(row(2.6, 6, 3.8, 0.5))], [['rb_stone_l', 0.9]]],
  warsonghold: ['lm_warsong', [[0, -2.4, 4.8], ...both(row(2.8, 7.4, 2.4, 1.1))], [['rb_stone_l', 0.9]]],
  niffelem: ['lm_niffelem', [...both([[6, 0, 2.2], [8.6, -1.4, 2.2]]), [0, -3.4, 1.7]], [['rb_stone_l', 0.9]]],
  wolvarcamp: ['lm_wolvar_den', [...both([[3.9, -0.8, 2.9]]), [0, -4.6, 2.5], [-1.4, 2.8, 0.6], [2.2, 3.2, 0.6]], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  beastshrine: ['lm_beast_shrine', [...arc(0, -0.6, 6, 6, -66, 246, 0.9), [0, -1.6, 1.8]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  azureshrine: ['lm_azure_shrine', [[0, 0, 3.2], ...arc(0, 0, 7, 7, -50, 230, 1.1)], [['rb_stone_l', 0.9]]],
  rubyshrine: ['lm_ruby_shrine', [[0, -0.6, 1.9], ...both([[3.4, 3.3, 1]]), [4.6, -1.2, 1]], [['rb_stone_l', 0.9]]],
  quelspire: ['lm_quel_spire', [[0, 0, 4.3]], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  loglodge: ['lm_log_lodge', [[-2.6, -1.4, 2.9], [4, -1.6, 2.9], [0.9, 1.4, 1], [-3.4, 3, 0.9], [7, -2.6, 0.7]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  icebattle: ['lm_ice_battle', [[-3.2, -0.2, 2.4], [3.4, -1.2, 2.3]], [['rb_stone_l', 0.9]]],
  hellfirecitadel: ['lm_hellfire_citadel', [...row(-11, 11, 0.8, 2.6), [0, 2.6, 3]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  felorctower: ['lm_felorc_tower', [...row(-6.4, 6.4, 1.2, 1.5), [0, 1.6, 2.6]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  felorchold: ['lm_felorc_hold', [[0.6, 2.4, 4.4], [-6, 0.6, 1.8], [3.4, -2.4, 0.9]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  forgecamp: ['lm_forge_camp', [[0.4, 2.6, 2.8], [-4.6, 0.6, 1.3], [4.8, -0.6, 1.2], [-1.2, -2.6, 1.2]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  fallenreaver: ['lm_fallen_reaver', [[0, 0.8, 3], ...both([[5, -4, 1.6], [2, 6, 1.4]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  voidrift: ['lm_void_rift', [[0, 0.4, 1.6], ...arc(0, 0, 5.2, 5.2, -50, 230, 1)], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  felpool: ['lm_fel_pool', [...both([[5, 2.6, 1.4]]), ...arc(0, 0, 6.4, 6.4, 0, 190, 1)], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  felthrone: ['lm_fel_throne', [[0, 1.8, 4], ...both([[6.2, -0.4, 1.3], [4.6, 3.6, 0.9]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  draeneitemple: ['lm_draenei_temple', [[0, 3.6, 2.9], ...both([[3.9, 1.6, 2.2]]), ...arc(0, 0.6, 6.7, 6.7, -64, 244, 0.8)], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  draeneiruin: ['lm_draenei_ruin', [...arc(0, 0, 6, 6, -40, 220, 1.1), [2.6, 0.8, 2]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  draeneitomb: ['lm_draenei_tomb', [[0, 1, 5], ...both([[3, -4.2, 0.8]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  elftower: ['lm_elf_spire', [[0.4, 2.6, 2], [-4, 0.6, 2.3], [4.6, 0.2, 2]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  maghar: ['lm_maghar', [[-4.4, 0.6, 2.3], [4.6, 0.2, 2.1], ...row(-1.8, 2.2, 4.2, 2), [0, -2, 0.8]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  redcrystal: ['lm_red_crystal', [[0, 0, 3.8], ...both([[3.6, -2.8, 0.7]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  floatkeep: ['lm_float_keep', [[0, 0.6, 4.4]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  spikepost: ['lm_spike_post', [[0, 2, 3], [4, -1.4, 1.4], [-2.4, -2.4, 0.9], ...arc(0, 0, 6.6, 6.6, 20, 230, 1)], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  sporeggar: ['lm_sporeggar', [[-4, 1.4, 1.5], [3.9, 1, 1.3], [0.2, 3.8, 1.8], [-6.4, 4.6, 1], [6, 4.4, 0.9]], [['mw_mush', 3], ['mw_bush', 1.2]]],
  greatshrooms: ['lm_great_shrooms', [[0, 1.6, 1.5], [-4.6, 0.2, 1], [4.6, 0.6, 1.1], [-2.6, 4.6, 1], [2, -2.4, 0.5]], [['mw_mush', 3], ['mw_bush', 1.2]]],
  deadshrooms: ['lm_dead_shrooms', [[0.4, 1.8, 1.4], [-4.4, 0.6, 1], [4.8, 1.2, 0.8], ...row(1.6, 6, -2.9, 0.8)], [['mw_mush', 3], ['mw_bush', 1.2]]],
  spawnglen: ['lm_spawning_glen', [[0, 1.6, 0.9], [-4, 0.4, 0.9], [4.2, 0.8, 0.9], [-2, 4.6, 0.8], [3, 4.4, 0.8]], [['mw_mush', 3], ['mw_bush', 1.2]]],
  shroomcave: ['lm_shroom_cave', [...both([[4.2, 2, 3], [6.4, 0.3, 1.8]]), [0, 3.6, 3.2], [-4.6, -1.8, 0.9]], [['mw_mush', 3], ['mw_bush', 1.2]]],
  coilfang: ['lm_coilfang', [[0, 1, 4.4], ...arc(0, 1, 6.4, 6.4, -40, 220, 0.8)], [['mw_mush', 3], ['mw_bush', 1.2]]],
  coilpump: ['lm_coil_pump', [[0, 1.4, 2.2], ...both([[4.8, -2.6, 0.8]]), [0, -3.4, 0.8]], [['mw_mush', 3], ['mw_bush', 1.2]]],
  nagatemple: ['lm_naga_temple', [[0, 2.4, 2.8], ...both([[4.4, 0, 2.2]])], [['mw_mush', 3], ['mw_bush', 1.2]]],
  brokenhuts: ['lm_broken_huts', [...both([[3.9, 0.6, 2.2]]), [0.2, 4.2, 2.5], [1.8, -2.8, 0.6]], [['mw_mush', 3], ['mw_bush', 1.2]]],
  shattrath: ['lm_shattrath', [[0, 0.8, 9.6]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  auchindoun: ['lm_auchindoun', [[0, 0.6, 7.8], ...both([[2.5, -5.6, 1.2]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  arakkoavillage: ['lm_arakkoa', [[-3.8, 1, 1.4], [3.8, 1.6, 1.4], [0.2, 4.8, 1.4], [-1, -2.4, 1.5], [4.6, -2.2, 1.4]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  greatoaks: ['lm_great_oaks', [[-3.4, 0.8, 2.2], [3.8, 1.8, 2.5], [0.2, 5.2, 1.9]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  terokkrest: ['lm_terokk_rest', [[0, 0.2, 0.7], ...arc(0, 0, 6, 6, -30, 210, 0.4)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  halaa: ['lm_halaa', [[0, 0.6, 6.4], ...both([[8, -0.4, 1.2]])], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  oshugun: ['lm_oshugun', [[0, 1.6, 6.4], [-5, -4, 1.7]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  elementthrone: ['lm_element_throne', [...row(-7, 6.6, 5.4, 2.4), ...arc(0, -0.6, 4.6, 4.6, -50, 230, 0.8)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  ogrehall: ['lm_ogre_hall', [[-3.8, 1.2, 3.1], [4, 0.8, 2.8], [0.4, 5.2, 3.3], ...both([[1.8, -2.7, 0.4]]), [4.8, -3, 0.9]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  gruullair: ['lm_gruul_lair', [...row(-7, 7, 3.4, 2.8), ...both([[3, -2.4, 0.8], [4.8, -1.2, 0.8]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  bladespires: ['lm_blade_spires', [[-4.6, 2, 1.6], [4.8, 1.6, 1.8], [0.2, 4.6, 1.9], ...both([[6.7, -0.7, 1]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  apexis: ['lm_apexis', [[0, 1.6, 1.8], [-4.2, 0, 1.2], [4.2, 0.4, 1.3], [0.6, 5, 1.3]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  bloodring: ['lm_blood_ring', [[1.2, 2.6, 1], ...arc(0, 0, 6.4, 6.4, -70, 250, 0.7)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  ringoftrials: ['lm_ring_trials', [...arc(0, 0.8, 5.8, 5.8, -60, 240, 1.1), ...row(-3.4, 3.4, -3.8, 1.5)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  ancestors: ['lm_ancestors', [[0, 3, 1.9], [-3.8, 1.2, 1.6], [3.8, 1.6, 1.7], ...both([[6, -1.5, 1.1]])], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  manakeep: ['lm_kilsorrow', [[-1, 2.4, 4.8], [5, 2.8, 1.8]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  etherealcamp: ['lm_ethereal_camp', [...[-1.8, 0.2, 2.2, 4.2].map((z): Block => [-3.4, z, 1.9]), [3, 2.6, 0.7], [5.6, -0.4, 0.6], [3, -2.4, 1], [0.2, 1.6, 0.7]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  manaforge: ['lm_manaforge', [[0, 1.4, 5], ...both([[6.8, 0.8, 1.2]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  tempestkeep: ['lm_tempest_keep', [...arc(0, 0, 5.6, 5.6, -50, 230, 0.9)], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  ecodome: ['lm_eco_dome', [[-1.8, 1.4, 0.7], [2.2, 2, 0.7], [0.6, -1.4, 0.5], ...arc(0, 0, 6.5, 6.5, -50, 230, 0.5)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  stormspire: ['lm_stormspire', [[0, 0.8, 5.6]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  kirinvar: ['lm_kirinvar', [[0, 1.4, 4.2], [-5.4, -0.6, 1.9], [5.6, 0.2, 1.9]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  minetent: ['lm_mine_tent', [...both([[3.3, 3.1, 2.9], [5.6, 1.1, 1.7]]), [0, 4, 3.1], [4.2, -2, 0.9]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  goblinfort: ['lm_goblin_fort', [[0, 0.8, 6.4], ...row(3, 4.6, -6.3, 0.8)], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  gyrobridge: ['lm_gyro_bridge', [...both([[6.4, 0.4, 3], [8.2, 2.2, 1.6]]), ...row(-3, 3, 0.4, 1.5)], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  blacktemple: ['lm_black_temple', [...row(-9, 9, 2, 2.6), ...both([[3.6, -2.6, 1.2], [6.8, -1.6, 1]])], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  handofguldan: ['lm_hand_guldan', [[0, 1.6, 7.2], [-1, -6.6, 1.8], [5.8, -4.6, 1.4], [-6, -4, 1.4]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  felforge: ['lm_death_forge', [...arc(0, 0.6, 5.8, 5.8, -50, 230, 1.6), [2.8, 2.8, 1.8], [-3, 0.2, 1.8]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
  altardamnation: ['lm_altar_damnation', [...both([[4.6, 2.2, 2.2], [3.6, -1.6, 1.2]]), [0, 1.6, 2.3], [0, 7.2, 4.4]], [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]]],
};

/** A landmark's pieces, round its middle, its front (rot) toward its camp and the flight point beyond. */
export function markProps(m: Mark, r: () => number): Prop[] {
  const out: Prop[] = [], f = m.rot;
  const at = (a: number, d: number) => ({ x: m.x + Math.sin(f + a) * d, z: m.z + Math.cos(f + a) * d });
  /** A piece `d` m out at angle `a` from the front (0 = toward the camp), turned `rot` (default: facing out). */
  const put = (kind: string, a: number, d: number, scale: number, rad = 0, rot = f + a) => out.push({ kind, ...at(a, d), rot, scale, r: rad });
  /** Somewhere in the model's own frame (x across, z toward its front), for its collision. */
  const local = (rot: number, lx: number, lz: number, rad: number) => out.push({ kind: '_block', x: m.x + lx * Math.cos(rot) + lz * Math.sin(rot), z: m.z - lx * Math.sin(rot) + lz * Math.cos(rot), rot: 0, scale: 1, r: rad });
  const ring = (n: number, d0: number, d1: number, list: [string, number][], rad = 0, gap = 0.7) => {
    for (let k = 0; k < n; k++) {
      const a = gap + r() * (Math.PI * 2 - 2 * gap); // (none in front, where the camp stands)
      const [kind, scale] = pick(r(), list);
      put(kind, a, d0 + r() * (d1 - d0), scale * (0.9 + r() * 0.2), rad, r() * 6.28);
    }
  };
  /** The landmark's model in the middle, facing its camp (turned `turn` more), solid where `blocks` say (its own frame). */
  const model = (kind: string, blocks: [number, number, number][], turn = 0) => {
    out.push({ kind, x: m.x, z: m.z, rot: f + turn, scale: 1, r: 0 });
    for (const [lx, lz, rad] of blocks) local(f + turn, lx, lz, rad);
  };
  if (isSet(m.kind)) return placed(m.kind, m.x, m.z, f);
  const built = m.look && BUILT[m.look];
  if (built) { model(m.look!, built[0]); ring(4, m.r - 1.5, m.r - 0.3, built[1], 0.4, 1.0); return out; }
  if (m.kind === 'mill' || m.kind === 'stones') return forestMark(m, r);
  const sight = SIGHTS[m.kind];
  if (sight) { model(sight[0], sight[1]); ring(4, m.r - 2, m.r - 0.5, sight[2], 0.4, 1.2); return out; }
  switch (m.kind) {
    case 'dragon': {
      // (Broadside on to the camp, its skull to one side; you can walk among the ribs but not through the skull or spine.)
      const rot = f + Math.PI / 2;
      out.push({ kind: 'lm_dragon_skeleton', x: m.x, z: m.z, rot, scale: 1, r: 0 });
      for (const [lx, lz, rad] of [[-10.6, -0.7, 1.7], [-6, -0.8, 0.7], [-2.5, -0.3, 0.9], [0.5, 0.2, 0.9], [3.2, 0.5, 1.2]] as const) local(rot, lx, lz, rad);
      ring(4, m.r - 2.5, m.r - 0.5, [['lm_obsidian_a', 0.9], ['lm_basalt', 0.8], ['lm_obsidian_b', 0.9]], 1.2, 1.2);
      break;
    }
    case 'forge': {
      out.push({ kind: 'lm_forge', ...at(0, 0), rot: f, scale: 1, r: 0 });
      local(f, 0, -0.4, 1.9); local(f, -1.2, 2.4, 0.5); local(f, 1.6, 2.0, 0.6);
      put('mk_weaponstand', 1.0, 4.5, MK, 0.4, f);
      put('mk_barrel', -1.2, 4.2, MK, 0.4); put('sack', -1.5, 4.8, 1, 0);
      put('lm_basalt', Math.PI * 0.8, 6.5, 0.7, 1.4, r() * 6.28);
      put('lm_obsidian_b', -Math.PI * 0.75, 6.8, 0.7, 1.0, r() * 6.28);
      break;
    }
    case 'wreck': {
      const rot = f + Math.PI / 2 + 0.3;
      out.push({ kind: 'lm_shipwreck', x: m.x, z: m.z, rot, scale: 1, r: 0 });
      for (const lx of [-5.5, -2, 1.5, 5]) local(rot, lx, 0, 2.2);
      ring(6, 7, m.r - 1, [['pk_barrel', 1.3], ['pk_chest', 1.2], ['lm_driftwood', 1], ['lm_crabpot', 1], ['pk_cannonball', 1.3], ['lm_seaweed', 1]]);
      put('lm_rowboat', 0.9, 8.5, 1, 1.1, f + 1.2);
      put('lm_net', -1.0, 8.5, 1, 0.6, f - 0.4);
      break;
    }
    case 'chapel': {
      out.push({ kind: 'lm_chapel', x: m.x, z: m.z, rot: f, scale: 1, r: 0 });
      for (const [lx, lz, rad] of [[-2.6, 0, 1.0], [2.6, 0, 1.0], [-2.6, -3.5, 1.0], [2.6, -3.5, 1.0], [0, -6.4, 2.0], [-2.6, 3.2, 0.9], [2.6, 3.2, 0.9]] as const) local(f, lx, lz, rad);
      put('lm_lychgate', 0, 8.5, 1, 0, f);
      for (const s of [-1, 1]) for (let k = 0; k < 3; k++) put(pick(r(), ['hw_grave_a', 'hw_grave_b', 'hw_gravestone', 'hw_grave_broken']), s * (1.1 + k * 0.35), 6.5 + k * 0.6, HW * 1.2, 0.3, f);
      put('lm_gallows', Math.PI * 0.62, 8.5, 1, 0.8, f + Math.PI / 2);
      put('hw_dead_l', -Math.PI * 0.6, 9, HW * 1.6, 0.4, r() * 6.28);
      put('hw_post_lantern', 0.35, 9.2, HW * 1.2, 0.2, f); put('hw_post_lantern', -0.35, 9.2, HW * 1.2, 0.2, f);
      break;
    }
    case 'plaguecamp': {
      // (Tents in a half ring behind the camp, the vats and the cart between, the brewing fire in the middle.)
      for (const [a, d] of [[Math.PI * 0.55, 6], [Math.PI, 6.5], [-Math.PI * 0.55, 6]] as const) put('lm_dtent', a, d, 1, 1.4, f + a + Math.PI);
      put('lm_plaguevat', 0.6, 2.5, 1, 0.8, r() * 6.28); put('lm_plaguevat', -0.9, 3, 0.85, 0.7, r() * 6.28);
      put('lm_plaguecart', Math.PI * 0.78, 3.5, 1, 1.0, f + 0.6);
      put('mk_cauldron', 0, 0, MK * 1.3, 0.5, r() * 6.28);
      ring(4, 6, 8.5, [['mk_barrel', MK], ['hw_post_lantern', HW * 1.2], ['mk_cage', MK]], 0.4, 1.0);
      break;
    }
    case 'centaurcamp': {
      // (Hide tents in a ring round a fire, totems at its mouth, bone fences between the tents.)
      put('lm_firepit', 0, 0, 1, 0.8, r() * 6.28);
      for (let k = 0; k < 5; k++) { const a = Math.PI * 0.45 + k * Math.PI * 0.275; put('lm_hidetent', a, 6.5 + r() * 0.8, 0.95 + r() * 0.15, 1.6, f + a + Math.PI); }
      for (let k = 0; k < 4; k++) { const a = Math.PI * 0.59 + k * Math.PI * 0.275; put('lm_bonefence', a, 8.2, 1, 0, f + a + Math.PI / 2); }
      put('lm_totem', 0.55, 4.5, 1, 0.4, f); put('lm_totem', -0.55, 4.5, 1, 0.4, f);
      break;
    }
    case 'minehead': {
      out.push({ kind: 'lm_minehead', x: m.x, z: m.z, rot: f, scale: 1, r: 0 });
      local(f, 0, -1.8, 3.2); local(f, -3.2, -0.5, 1.4); local(f, 3.2, -0.5, 1.4);
      put('lm_minecart', 0.12, 4.2, 1, 0.7, f + 0.05);
      put('rb_iron_l', 0.9, 4.5, 0.9 * 1.4, 0.6); put('rb_gold_l', -0.9, 4.8, 0.9 * 1.4, 0.6); put('rb_logs', -1.4, 5.5, 0.9 * 1.4, 0.6);
      put('mk_lantern', 0.6, 3, MK, 0); put('mk_lantern', -0.6, 3, MK, 0);
      break;
    }
    case 'graveyard': {
      // A walled-in graveyard (the crypt's zone, folded into the haunted woods): the mausoleum in the middle, an iron
      // railing round it (its gate toward the camp, a lamp either side), rows of headstones over their mounds, and dark
      // yews at its corners. (In its own frame: x across, z toward its front.)
      const xy = (lx: number, lz: number) => ({ x: m.x + lx * Math.cos(f) + lz * Math.sin(f), z: m.z - lx * Math.sin(f) + lz * Math.cos(f) });
      const add = (kind: string, lx: number, lz: number, scale: number, rot = f, rad = 0) => out.push({ kind, ...xy(lx, lz), rot, scale, r: rad });
      out.push({ kind: 'lm_mausoleum', x: m.x, z: m.z, rot: f, scale: 1, r: 0 });
      local(f, 0, -0.8, 3.0); local(f, -2.2, 1.6, 0.8); local(f, 2.2, 1.6, 0.8);
      const H = 11;
      for (let t = -H + 2; t <= H - 2; t += 4) {
        add('hw_fence', t, -H, HW * 1.1); add('hw_fence', -H, t, HW * 1.1, f + Math.PI / 2); add('hw_fence', H, t, HW * 1.1, f + Math.PI / 2);
        if (Math.abs(t) > 3) add('hw_fence', t, H, HW * 1.1);
      }
      for (const [lx, lz] of [[-H, -H], [H, -H], [-H, H], [H, H], [-3, H], [3, H]]) add('hw_fence_pillar', lx, lz, HW * 1.2);
      add('gy_lamp', -3.2, H + 0.8, HW * 1.2); add('gy_lamp', 3.2, H + 0.8, HW * 1.2);
      const STONES = ['hw_gravestone', 'hw_gravestone', 'hw_grave_a', 'hw_grave_b', 'hw_marker_a', 'hw_marker_b', 'hw_grave_broken'];
      for (const lz of [-8.5, -5.5, -2.5, 0.5, 3.5, 6.5]) for (const lx of [-8.6, -6.4, 6.4, 8.6, ...(lz > 3 ? [-4.2, 4.2] : [])]) {
        if (r() < 0.12) continue;
        add(pick(r(), STONES), lx + (r() - 0.5) * 0.2, lz, HW * 1.2, f + (r() - 0.5) * 0.12);
        if (r() < 0.8) add('hw_dirt_grave', lx, lz + 1.4, HW * 0.8, f + Math.PI / 2);
      }
      for (const [lx, lz] of [[-H - 1.8, -H - 1.5], [H + 1.8, -H - 1.5], [-H - 1.8, H - 2], [H + 1.8, H - 2], [0, -H - 2.2]]) add(pick(r(), ['gy_yew_1', 'gy_yew_2', 'gy_yew_3']), lx, lz, 2 + r() * 0.4, r() * 6.28, 0.5);
      break;
    }
    case 'mausoleum': {
      out.push({ kind: 'lm_mausoleum', x: m.x, z: m.z, rot: f, scale: 1, r: 0 });
      local(f, 0, -0.8, 3.0); local(f, -2.2, 1.6, 0.8); local(f, 2.2, 1.6, 0.8);
      for (const s of [-1, 1]) { put('lm_obelisk', s * 0.7, 6, 1, 0.5, f); put('hw_skull_candle', s * 0.35, 4.5, HW, 0, f); }
      ring(5, 6.5, m.r - 0.5, [['hw_grave_a', HW * 1.2], ['hw_grave_b', HW * 1.2], ['hw_gravestone', HW * 1.2], ['hw_grave_broken', HW * 1.2], ['hw_coffin', HW * 0.45]], 0.3, 1.0);
      break;
    }
    case 'sunken': {
      out.push({ kind: 'lm_sunken_ruin', x: m.x, z: m.z, rot: f, scale: 1, r: 0 });
      local(f, -2.8, -1.2, 2.0); local(f, 2.6, -2.2, 1.6); local(f, 4.8, 1.8, 0.7); local(f, -5, 2.2, 0.7);
      put('lm_murloc_hut', Math.PI * 0.6, 8, 1, 1.4, f + 2.4); put('lm_murloc_hut', -Math.PI * 0.62, 8, 0.9, 1.3, f - 2.2);
      ring(4, 6, m.r - 0.5, [['sw_reed_3', 2.6], ['sw_reed_2', 2.6], ['lm_seaweed', 1]], 0, 1.0);
      break;
    }
    case 'gnomewreck': {
      out.push({ kind: 'lm_gnome_wreck', x: m.x, z: m.z, rot: f + 0.4, scale: 1, r: 0 });
      local(f + 0.4, 0, 0, 2.4); local(f + 0.4, -3, -1.5, 1.0); local(f + 0.4, 3.2, 1.2, 0.8);
      ring(5, 5, m.r - 0.5, [['lm_cog', 1], ['lm_cog', 0.7], ['rb_iron', 0.9 * 1.4]], 0.4, 0.9);
      break;
    }
    case 'ziggurat': {
      out.push({ kind: 'lm_ziggurat', x: m.x, z: m.z, rot: f, scale: 1, r: 0 });
      local(f, 0, -1.2, 3.6); local(f, -3, 1.4, 1.6); local(f, 3, 1.4, 1.6); local(f, -3, -3.2, 1.6); local(f, 3, -3.2, 1.6);
      for (const s of [-1, 1]) { put('lm_tiki', s * 0.42, 8, 1, 0.6, f); put('torch', s * 0.32, 9.5, 1, 0.2, f); }
      ring(4, 8.5, m.r - 0.5, [['sw_palm_3', 2.4], ['sw_bush_4', 1.6], ['hw_post_skull', HW * 1.2]], 0.4, 1.0);
      break;
    }
    case 'emberaltar': model('lm_ember_altar', [[0, -0.2, 1.2]]); ring(3, 6, m.r - 0.5, [['lm_obsidian_b', 0.7], ['lm_basalt', 0.6]], 1.0, 1.0); break;
    case 'nagashrine': model('lm_naga_shrine', [[0, -1.2, 1.4], [0, 0.6, 1.4]]); ring(5, 5, m.r - 0.5, [['lm_seaweed', 1.2], ['pk_rock_3', 1.6], ['lm_seaweed', 1]], 0, 1.0); break;
    case 'lookout':
      model('lm_lookout', [[1.2, 1.2, 0.3], [-1.2, 1.2, 0.3], [1.2, -1.2, 0.3], [-1.2, -1.2, 0.3], [2.3, 1.6, 0.7]]);
      ring(4, 4.5, m.r - 0.5, [['pk_barrel', 1.3], ['pk_chest', 1.2], ['pk_cannonball', 1.3], ['lm_crabpot', 1]], 0.4, 1.0); break;
    case 'witchhut':
      model('lm_witch_hut', [[0, 0, 1.9], [-1.2, 2.4, 0.6]]);
      ring(5, 4, m.r - 0.5, [['hw_pumpkin', HW], ['hw_dead_s', HW * 1.3], ['hw_skull_candle', HW], ['mk_cauldron', MK], ['hw_post_skull', HW * 1.2]], 0.3, 1.0); break;
    case 'webnest': case 'spidernest':
      model('lm_web_nest', [[-2.2, -0.6, 0.4], [2.0, -1.2, 0.4], [0.2, -2.6, 0.4]]);
      if (m.kind === 'spidernest') ring(4, 5, m.r - 0.5, [['rock_c', 1.2], ['hw_bone_a', HW], ['hw_skull', HW], ['rb_stone_l', 0.9]], 0.4, 1.0);
      else ring(4, 5, m.r - 0.5, [['hw_bone_a', HW], ['hw_ribcage', HW * 1.2], ['mw_mush', 2.4]], 0.3, 1.0);
      break;
    case 'beastbones': model('lm_beast_bones', [[-4.2, 0, 1.3], [0, 0, 0.8], [2.5, 0, 0.8]], Math.PI / 2); ring(3, 7, m.r - 0.5, [['f_rock_3_b', 0.9], ['f_bush_2_a', 1.2]], 0.5, 1.0); break;
    case 'waterhole': model('lm_watering_hole', [[-4.2, -1.8, 0.5], [3.6, -2.8, 0.7]]); ring(3, 7, m.r - 0.5, [['f_bush_2_a', 1.2], ['f_rock_3_b', 0.9]], 0.3, 1.0); break;
    case 'wolfden': model('sv_wolf_den', [[0, -1.6, 2.8], [-2.6, -0.8, 1.6], [2.6, -1.0, 1.7]]); ring(3, 5.5, m.r - 0.5, [['hw_bone_a', HW], ['hw_skull', HW], ['sv_rock_e', 2.4]], 0.3, 1.0); break;
    case 'shrooms':
      model('lm_giant_shrooms', [[0, -0.6, 0.7], [-3, 0.4, 0.5], [2.8, 0.6, 0.5], [-1.2, -3.2, 0.5], [2, -2.8, 0.4]]);
      ring(4, 6, m.r - 0.5, [['sw_mush_3', 3], ['sw_mush_1', 3], ['rb_stone_s', 0.8]], 0, 1.0); break;
    case 'bonepit': model('lm_bone_pit', [[3.2, 2.6, 0.7]]); break;
    case 'ritual':
      model('lm_ritual_circle', [[0, 0, 0.9], ...[0, 1, 2, 3, 4, 5].map(i => [Math.cos(i / 6 * Math.PI * 2 + 0.3) * 4.2, -Math.sin(i / 6 * Math.PI * 2 + 0.3) * 4.2, 0.6] as [number, number, number])]);
      break;
    case 'warcamp': {
      // (Three hide tents, the banner, the chained eggs and the fire ring inside a crescent of stakes open to the front.)
      const stakes = [0, 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14].map(i => { const a = (200 + i * 10) * Math.PI / 180; return [Math.cos(a) * 7.2, -(Math.sin(a) * 7.2 + 0.4), 0.35] as [number, number, number]; });
      model('lm_orc_warcamp', [[-3.6, -1.6, 1.6], [3.8, -1.2, 1.4], [0.6, -4.4, 1.1], [-1.4, -2.2, 0.25], [2.2, 1.4, 1.1], [3.6, 0.5, 0.4], [-4.2, 1.6, 0.6], [4.6, 1.8, 0.6], ...stakes]);
      ring(3, 8.2, m.r - 0.5, [['sw_reed_3', 2.6], ['sw_bush_3', 1.6]], 0.4, 1.0); break;
    }
    case 'stilthut': model('lm_stilt_hut', [[0, 0, 2.0]]); ring(4, 5, m.r - 0.5, [['sw_reed_2', 2.6], ['sw_reed_3', 2.6], ['lm_seaweed', 1]], 0, 1.0); break;
    case 'snowden': model('lm_snow_den', [[0, -0.8, 2.6], [2.8, 1.9, 0.3], [-3.8, 0.2, 1.2]]); ring(4, 6, m.r - 0.5, [['rb_logs', 1.2], ['hw_bone_a', HW], ['rb_stone_l', 0.9]], 0.4, 1.0); break;
    case 'yeticave': model('lm_yeti_cave', [[0, -1.6, 2.8], [-3, -1, 1.8], [3, -1.2, 1.9], [-1.5, -3.4, 2.0], [1.8, -3.6, 1.9]]); ring(3, 6, m.r - 0.5, [['hw_bone_a', HW], ['hw_ribcage', HW * 1.2]], 0, 1.0); break;
    case 'dinonest': model('lm_dino_nest', []); ring(4, 5, m.r - 0.5, [['lm_fern_low', 1.2], ['lm_tree_fern', 1.0], ['hw_bone_a', HW]], 0.3, 1.0); break;
    case 'statue': model('lm_buried_statue', [[0, 0, 2.6], [5, -1.2, 0.8], [-4.6, 1.8, 0.4]]); ring(4, 7, m.r - 0.5, [['ds_cactus_2', 2.6], ['ds_grass_3', 2.4], ['hw_skull', HW]], 0.3, 1.0); break;
    case 'banditcamp':
      // (Three awnings round a fire, their loot between.)
      put('lm_firepit', 0, 0, 1, 0.8, r() * 6.28);
      for (const a of [Math.PI * 0.6, Math.PI, -Math.PI * 0.6]) put('lm_bandit_tent', a, 5.5, 1, 1.6, f + a + Math.PI);
      ring(4, 3.5, 7.5, [['mk_barrel', MK], ['mk_chest', MK], ['sack', 1]], 0.4, 1.1); break;
    case 'trollaltar': model('lm_troll_altar', [[0, -0.6, 1.6], [0, 0.6, 1.2]]); ring(4, 5.5, m.r - 0.5, [['hw_post_skull', HW * 1.2], ['ds_cactus_4', 2], ['hw_skull', HW]], 0.3, 1.0); break;
    case 'roost': model('lm_harpy_roost', [[0, 0, 2.8], [-2.2, -0.6, 1.6], [2, 0.6, 1.7], [0.6, -2.0, 1.8]]); ring(3, 5.5, m.r - 0.5, [['sv_rock_e', 2.6], ['hw_bone_a', HW], ['sv_pebble', FOREST_K]], 0.4, 1.0); break;
    case 'greattotem':
      model('lm_great_totem', [[0, 0, 0.8], [-2.4, 1.5, 0.5], [2.4, 1.5, 0.5]]);
      put('lm_firepit', 0, 3, 1, 0.8, r() * 6.28);
      ring(3, 6.5, m.r - 0.5, [['sv_rock_c', 2.4], ['sv_tuft', FOREST_K * 1.2]], 0.3, 1.0); break;
    case 'brambleden': model('lm_bramble_den', [[0, -0.6, 3.4]]); ring(3, 5.5, m.r - 0.5, [['sv_thorn', 2], ['sv_rock_e', 2.6]], 0.4, 1.2); break;
    case 'eggclutch': model('lm_egg_clutch', [[0, 0, 1.8]]); ring(3, 5, m.r - 0.5, [['lm_obsidian_b', 0.6], ['lm_basalt', 0.5]], 0.8, 1.0); break;
    case 'dwarfgate':
      model('lm_dwarf_gate', [[0, -1.6, 3.0], [-3.6, -1.2, 2.0], [3.8, -1.4, 2.2], [-1.6, -3.2, 2.2], [2.0, -3.4, 2.4], [0, 0.4, 1.2], [-3.4, 1.6, 0.8], [3.4, 1.6, 0.8]]);
      put('mk_barrel', 0.9, 6, MK, 0.4); put('sack', -0.9, 6.2, 1, 0); put('mk_weaponstand', 1.3, 6.8, MK, 0.4, f); break;
    case 'jetty': model('lm_jetty', [[-1.0, -4.4, 0.8], [1.7, -4.6, 0.5], [2.6, 6.6, 0.8]]); ring(3, 5, m.r - 0.5, [['pk_barrel', 1.3], ['lm_crabpot', 1], ['lm_seaweed', 1]], 0, 1.2); break;
    case 'treasure': model('lm_buried_treasure', [[0.6, -1.0, 1.6], [-0.6, 0.7, 0.7]]); ring(4, 4, m.r - 0.5, [['pk_cannonball', 1.3], ['lm_driftwood', 1], ['pk_barrel', 1.3], ['hw_skull', HW]], 0.3, 1.0); break;
    case 'barn':
      model('lm_ruined_barn', [[0, -1.5, 2.4], [0, 1.5, 2.4], [-3.8, 2.0, 0.9], [-4.2, -0.2, 0.8], [3.9, -1.6, 0.8]]);
      ring(4, 6, m.r - 0.5, [['hw_pumpkin', HW], ['hw_fence', HW], ['hw_dead_s', HW * 1.3]], 0.3, 1.0); break;
    case 'wraithstones':
      model('lm_wraith_stones', [[0, 0, 0.9], ...[0, 1, 2, 3, 4].map(i => [Math.cos(i / 5 * Math.PI * 2 + 0.6) * 4, -Math.sin(i / 5 * Math.PI * 2 + 0.6) * 4, 0.5] as [number, number, number])]);
      ring(3, 5.5, m.r - 0.5, [['hw_grave_broken', HW * 1.2], ['hw_dead_s', HW * 1.3]], 0.3, 1.2); break;
    case 'demonportal':
      model('lm_demon_portal', [[-2.6, 0, 1.0], [2.6, 0, 1.0], [0, 0.6, 0.6]]);
      ring(5, 5.5, m.r - 0.5, [['fw_dead_s', 1.2], ['fw_mush', 2.6], ['hw_skull', 0.9], ['fw_rock', 1.2]], 0, 1.2); break;
    case 'infernalcrater':
      model('lm_infernal_crater', [[0, 0, 1.4], [2.2, -1.2, 0.6], [-2.4, 1.0, 0.6]]);
      ring(5, 6, m.r - 0.5, [['fw_rock', 1.4], ['fw_rock', 0.9], ['fw_dead_s', 1.2], ['hw_bone_a', 0.9]], 0.4, 1.0); break;
    case 'jadesprings':
      model('lm_jade_springs', [[-2.2, 1.6, 0.8], [2.4, 1.2, 0.7]]);
      ring(5, 5.5, m.r - 0.5, [['fw_mush', 3], ['fw_mush_b', 3], ['fw_flower', 3], ['fw_dead_s', 1.1]], 0, 1.0); break;
    case 'felcircle':
      model('lm_fel_circle', [[0, 0, 0.8], [-2.6, -2.2, 0.5], ...[0, 1, 2, 3, 4, 5].map(i => [Math.cos(i / 6 * Math.PI * 2 + 0.4) * 4.2, -Math.sin(i / 6 * Math.PI * 2 + 0.4) * 4.2, 0.5] as [number, number, number])]);
      ring(3, 5.5, m.r - 0.5, [['fw_mush', 2.4], ['fw_bush', 1.2]], 0, 1.2); break;
    case 'caravan': model('lm_caravan', [[-0.4, -1.1, 1.1], [0.4, 1.1, 1.1], [2.8, 0.6, 0.5], [3.2, -1.2, 0.5]]); ring(3, 5, m.r - 0.5, [['f_bush_2_a', 1.2], ['sack', 1]], 0.3, 1.0); break;
    case 'barrow':
      model('lm_burial_mound', [[0, -0.8, 3.6], [0, 3.6, 1.6], ...[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => i / 10 * Math.PI * 2 + 0.3).filter(a => Math.abs(Math.sin(a) + 1) >= 0.25).map(a => [Math.cos(a) * 5, -(0.8 + Math.sin(a) * 5.6), 0.5] as [number, number, number])]);
      break;
    case 'crystals': model('lm_crystals', [[0, -0.8, 2.2]]); ring(3, 4.5, m.r - 0.5, [['rb_stone_l', 0.9], ['rock_c', 1.2]], 0.4, 1.0); break;
    case 'koboldcamp': model('lm_kobold_camp', [[0, -2.7, 2.0], [2.2, 1.4, 1.1], [-3.2, 0.2, 0.4]]); ring(3, 4.5, m.r - 0.5, [['mk_barrel', MK], ['rb_iron', 0.9 * 1.4]], 0.4, 1.0); break;
    case 'mangrove': model('lm_mangrove', [[0, 0, 1.0]]); ring(4, 4.5, m.r - 0.5, [['sw_reed_3', 2.6], ['sw_mush_1', 3], ['sw_bush_3', 1.6]], 0, 1.0); break;
    case 'oozepit': model('lm_ooze_pit', [[0, 0, 2.6]]); ring(3, 5, m.r - 0.5, [['sw_reed_2', 2.6], ['hw_skull', HW]], 0, 1.0); break;
    case 'icespire': model('lm_ice_spire', [[0, -0.4, 2.2]]); ring(3, 4.5, m.r - 0.5, [['hw_bone_a', HW], ['rb_stone_l', 0.9]], 0.3, 1.0); break;
    case 'gnomedrill':
      model('lm_gnome_drill', [[0, 0, 0.8], [2.4, -1.6, 1.1], [-2.3, -0.9, 0.9], ...[0, 1, 2].map(i => [Math.cos(0.8 + i * Math.PI * 2 / 3) * 2, -Math.sin(0.8 + i * Math.PI * 2 / 3) * 2, 0.2] as [number, number, number])]);
      ring(4, 4.5, m.r - 0.5, [['lm_cog', 0.8], ['rb_iron', 0.9 * 1.4]], 0.4, 1.0); break;
    case 'idolhead': model('lm_idol_head', [[0, 0, 2.3]]); ring(4, 4.5, m.r - 0.5, [['sw_palm_3', 2.2], ['sw_bush_4', 1.6], ['lm_tiki', 0.8]], 0.4, 1.0); break;
    case 'tarpit': model('lm_tar_pit', [[0, 0, 2.6]]); ring(3, 5, m.r - 0.5, [['lm_fern_low', 1.2], ['hw_bone_a', HW]], 0, 1.0); break;
    case 'fireplume':
      // (The volcano: solid across its body, its lava runnels and the pools at its foot its own; cooling rock round it.)
      model('lm_fire_plume', [[0, 0, 6.2], [3.4, 3.4, 3.2], [-3.4, 3.4, 3.2], [3.4, -3.4, 3.2], [-3.4, -3.4, 3.2], [0, 4.8, 3], [0, -4.8, 3], [4.8, 0, 3], [-4.8, 0, 3]]);
      ring(5, 10.5, m.r - 0.3, [['lm_obsidian_a', 0.8], ['lm_basalt', 0.7], ['lm_steam_vent', 0.9], ['cr_rock_c', 1.6]], 0.8, 1.0); break;
    case 'pylon': model('lm_crystal_pylon', [[0, 0, 1.2]]); ring(4, 4.5, m.r - 0.5, [['lm_shards_b', 0.7], ['lm_shards_a', 0.6], ['lm_fern_low', 1.1], ['lm_tree_fern', 1.0]], 0.4, 1.0); break;
    case 'oasis': model('lm_oasis', [[0, 0, 3.0], [-0.4, -4.4, 0.3], [-3.8, 2.2, 0.3], [-0.5, 4.4, 0.3]]); ring(3, 5.5, m.r - 0.5, [['sv_grass_b', 2.4], ['sv_acacia', 1.6], ['sv_bush', 1.2]], 0.3, 1.0); break;
    case 'ruins':
      model('lm_desert_ruins', [[-1.6, 0, 0.7], [1.6, 0, 0.7], [-4.4, -2.4, 0.6], [4.2, -2.6, 0.6], [-4.6, -5.0, 0.6], [4.4, -5.2, 0.6]]);
      ring(3, 6, m.r - 0.5, [['ds_cactus_4', 2], ['hw_skull', HW]], 0.3, 1.2); break;
    case 'hive':
      model('lm_hive', [[0, -0.8, 3.6], ...[0, 1, 2, 3, 4, 5, 6].map(i => [Math.cos(i / 7 * Math.PI * 2 + 0.2) * 5.6, -Math.sin(i / 7 * Math.PI * 2 + 0.2) * 5.6, 0.4] as [number, number, number])]);
      ring(4, 7, m.r - 0.5, [['lm_hive_spike', 1.2], ['lm_hive_spike', 0.8], ['hw_skull', HW]], 0.4, 1.0); break;
    case 'twilightcamp':
      model('lm_twilight_camp', [[Math.cos(Math.PI * 0.25) * 4, -Math.sin(Math.PI * 0.25) * 4, 1.6], [Math.cos(Math.PI * 0.75) * 4, -Math.sin(Math.PI * 0.75) * 4, 1.6], [Math.cos(Math.PI * 1.5 + 0.3) * 4.4, -Math.sin(Math.PI * 1.5 + 0.3) * 4.4, 1.6], [0, -0.4, 0.5]]);
      ring(3, 6, m.r - 0.5, [['mk_barrel', MK], ['lm_hive_spike', 0.7]], 0.4, 1.0); break;
    case 'crag':
      for (const [x, zz, k, rad] of [[0, -3, 3.6, 3.4], [-4.6, -1.4, 2.7, 2.5], [4.4, -1.8, 2.4, 2.3], [-1.4, 1.2, 1.5, 1.4]] as const) { out.push({ kind: 'lm_crag_b', x: m.x + x * Math.cos(f) + zz * Math.sin(f), z: m.z - x * Math.sin(f) + zz * Math.cos(f), rot: r() * 6.28, scale: k, r: 0 }); local(f, x, zz, rad); }
      ring(4, 6.5, m.r - 0.5, [['f_rock_3_b', 1]], 0.4, 1.2); break;
    case 'stonecircle':
      model('lm_stone_circle', [[0, 0, 0.9], ...[0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => [Math.cos(i / 9 * Math.PI * 2 + 0.2) * 4, -Math.sin(i / 9 * Math.PI * 2 + 0.2) * 4, 0.5] as [number, number, number])]);
      ring(3, 6.5, m.r - 0.5, [['f_rock_3_b', 0.9]], 0.4, 1.2); break;
    case 'trollterrace':
      model('lm_troll_terrace', [[-3, -0.6, 2.2], [3, -0.6, 2.2], [0, -1.6, 2.0], [-4.3, 2.6, 0.4], [4.3, 2.6, 0.4]]);
      ring(4, 7, m.r - 0.5, [['un_pine_1', 2.2], ['un_pine_3', 2.2], ['hw_post_skull', HW * 1.2]], 0.5, 1.2); break;
    case 'aerie':
      // (The aerie built into the foot of the crag: its rock and stairs behind, the nests on its ledges; feed troughs,
      // a hay pile and saddle racks out front.)
      model('lm_aerie', [[0, -5.6, 3.8], [-3.4, -5.0, 2.6], [3.6, -4.8, 2.6], [0.6, 0.2, 1.9], [-2.2, 1.6, 0.6], [3.4, 1.8, 0.8], [-4.2, 0.6, 0.5]]);
      ring(5, 7.5, m.r - 0.5, [['lm_haystack', 0.8], ['mk_barrel', MK], ['f_rock_3_b', 1], ['hw_bone_a', HW]], 0.4, 1.1); break;
    case 'trollcamp':
      // (Thatched troll huts round a bonfire, skull posts at its way in, a drying rack and a totem.)
      put('lm_firepit', 0, 0, 1, 0.8, r() * 6.28);
      for (let k = 0; k < 4; k++) { const a = Math.PI * 0.5 + k * Math.PI / 3; put('lm_troll_hut', a, 6 + r() * 0.6, 0.95 + r() * 0.15, 1.7, f + a + Math.PI); }
      put('hw_post_skull', 0.5, 4.6, HW * 1.3, 0.3, f); put('hw_post_skull', -0.5, 4.6, HW * 1.3, 0.3, f);
      put('lm_totem', Math.PI, 3, 1, 0.4, f);
      ring(3, 7.5, m.r - 0.5, [['un_pine_1', 2.2], ['mk_pot', MK], ['hw_skull', HW]], 0.4, 1.4); break;
    case 'kodograve': model('lm_kodo_graveyard', [[0.5, -0.5, 1.6], [-3.2, 2.8, 1.2]]); ring(4, 6.5, m.r - 0.5, [['dl_rock_e', 2.4], ['dl_dead', 1.6], ['hw_ribcage', HW * 1.2]], 0.5, 1.0); break;
    case 'farmstead':
      // (The farmhouse back left, the windmill back right, the fenced wheat in front of it, haystacks and the pumpkin cart.)
      model('lm_farmstead', [[-3.2, -2.4, 2.9], [4.2, -3.2, 1.5], [4.4, 2.6, 1.9], [-6.4, 0.6, 0.9], [-6.0, -1.3, 0.8], [0.9, -4.6, 0.9], [-1.2, 2.8, 0.9]]);
      ring(4, 7.5, m.r - 0.3, [['hw_pumpkin', HW], ['sack', 1], ['f_bush_2_a', 1.2]], 0.3, 1.0); break;
    case 'raptornest': model('lm_raptor_nest', [[-2.4, -1.6, 1.8], [2.4, -1.8, 2.0], [0, -3.0, 2.2]]); ring(3, 5, m.r - 0.5, [['hw_bone_a', HW], ['sv_rock_e', 2.4], ['sv_tuft', FOREST_K * 1.2]], 0.3, 1.0); break;
    // The WoW zone census's (2026-12-16): each its own model (scripts/blender/lm_census*.py), solid where it stands.
    case 'windmill':
      model('lm_windmill', [[0, 0, 2.6], [1.4, 2.4, 0.6]]);
      ring(4, 6, m.r - 0.5, [['lm_haybale', 1], ['sack', 1], ['f_bush_2_a', 1.2], ['mk_barrel', MK]], 0.4, 1.0); break;
    case 'burntvillage':
      model('lm_burnt_village', [[-5, 2, 2.2], [1, 5.6, 2.4], [6, 1.4, 2.0], [0, -0.4, 1.0]]);
      ring(4, 9, m.r - 0.5, [['hw_dead_s', HW * 1.3], ['f_bush_2_a', 1.2], ['rubble_half', 0.6]], 0.4, 1.0); break;
    case 'gnollcamp':
      model('lm_gnoll_camp', [[0, 0, 0.8], [-2.65, -2.43, 1.4], [2.63, -2.46, 1.4], ...[0, 1, 2, 3, 4].map(i => { const a = Math.PI * (0.15 + 0.7 * i / 4); return [Math.cos(a) * 5.4, -Math.sin(a) * 5.4, 0.6] as [number, number, number]; })]);
      ring(3, 6.5, m.r - 0.5, [['f_bush_2_a', 1.2], ['hw_bone_a', HW]], 0.4, 1.2); break;
    case 'orchard': {
      // (The press shed at the back, its yard of crates and the handcart in front; apple trees in rows either side and
      // behind, none in front where the boars root.)
      model('lm_orchard', [[-0.6, -2.6, 1.3], [0, -3.4, 1.6], [1.9, -2.8, 0.7], [-3.6, -0.2, 0.7], [2.2, 1.8, 0.8]]);
      for (const [lx, lz] of [[-6.5, 2.5], [-6.8, -1.5], [-7.0, -5.5], [-3.2, -6.8], [6.5, 2.2], [6.9, -1.8], [6.6, -5.8], [3.4, -7.4], [-10, 0.5], [-9.8, -4], [10, 0], [9.8, -4.2]] as const) {
        const a = Math.atan2(lx, lz), d = Math.hypot(lx, lz);
        put(r() < 0.5 ? 'lm_apple_tree' : 'lm_apple_tree_b', a + (r() - 0.5) * 0.05, d + (r() - 0.5) * 0.6, 0.92 + r() * 0.16, 0.45, r() * 6.28);
      }
      ring(3, 7, m.r - 0.5, [['lm_haybale', 1], ['f_bush_2_a', 1.2], ['sack', 1]], 0.4, 1.3); break;
    }
    case 'abbey':
      // (Northshire's, rebuilt from WoW's pictures: the tower house, two long wings on the diagonals behind, two short ones and the porch in front; graves to the right of its doors, a stable at the back.)
      model('lm_abbey', [[0, 0, 4.4], [0, 5.7, 1.9], ...both([4.6, 6.4, 8.2, 9.4].map(d => [d * 0.707, -d * 0.707, 2.1] as Block)), ...both([[3.7, 3.7, 2.4]]), ...both([[2.75, 8, 0.5]]), [4.6, 8.2, 1], [0, -9, 1.4],
        [9.1, -0.3, 0.4], [9.25, 0.6, 0.4], [9.45, 1.5, 0.4], [9.6, 2.3, 0.4], [7.3, 3, 0.4], [8.1, 2.75, 0.4], [8.9, 2.5, 0.4]]);
      for (const [a, d] of [[-1.25, 9.6], [-1.8, 9.2], [1.95, 9.6], [-2.85, 7.6]] as const) put('f_bush_2_a', a, d, 1.1 + r() * 0.3, 0.4, r() * 6.28);
      put('mk_barrel', -0.62, 9.4, MK, 0.4); break;
    case 'greatruin':
      model('lm_great_ruin', [...[-6, -3, 0, 3, 6].flatMap(x => [[x, -1.6, 1.8], [x, -4.2, 1.8]] as [number, number, number][])]);
      ring(4, 9, m.r - 0.5, [['rubble_half', 0.6], ['un_pine_2', 1.9], ['f_bush_2_a', 1.2]], 0.4, 1.2); break;
    case 'ogrecamp':
      model('lm_ogre_camp', [[0, -3.5, 3.2], [0, 1.4, 1.0]]);
      ring(4, 6.5, m.r - 0.5, [['hw_bone_a', HW], ['mk_barrel', MK], ['rb_logs', 1.2]], 0.4, 1.0); break;
    case 'colossi':
      model('lm_twin_colossi', [[-4.6, 0, 3.2], [4.6, 0, 3.2], [-3.6, -0.4, 2.4], [3.6, 0.4, 2.4]]);
      ring(4, 7.5, m.r - 0.5, [['f_rock_3_b', 1], ['un_pine_2', 1.9], ['f_bush_2_a', 1.2]], 0.4, 1.4); break;
    case 'scourgespire':
      model('lm_scourge_ziggurat', [[0, 0, 4.6]]);
      ring(4, 7.5, m.r - 0.5, [['hw_skull', HW], ['hw_bone_a', HW], ['hw_post_skull', HW * 1.2]], 0.3, 1.0); break;
    case 'cauldron':
      model('lm_plague_cauldron', [[0, 0, 2.5], [3.5, -0.6, 1.2], [-3.1, 0.8, 0.6]]);
      ring(3, 5.5, m.r - 0.5, [['hw_skull', HW], ['mk_barrel', MK], ['hw_bone_a', HW]], 0.3, 1.0); break;
    case 'towngate':
      model('lm_town_gate', [[-6.8, 0, 1], [-5, 0, 1], [-2.6, -0.2, 1.6], [2.6, -0.2, 1.6], [5, 0, 1], [6.8, 0, 1]]);
      ring(4, 7.5, m.r - 0.5, [['rubble_half', 0.6], ['hw_dead_s', HW * 1.3], ['hw_skull', HW]], 0.3, 1.2); break;
    case 'herotomb':
      model('lm_hero_tomb', [[0, -1, 3.6], [0, 3.6, 0.8], [-3.4, 2.6, 0.4], [3.4, 2.6, 0.4]]);
      ring(4, 6.5, m.r - 0.5, [['f_bush_2_a', 1.2], ['hw_dead_s', HW * 1.3]], 0.3, 1.2); break;
    case 'necropolis':
      // (Overhead on its chains, over a ring of jagged rock round a blight pool nobody can walk into.)
      model('lm_necropolis', [[0, 0, 4.4]]);
      ring(3, 6.5, m.r - 0.5, [['hw_skull', HW], ['hw_bone_a', HW]], 0.3, 1.0); break;
    case 'arena':
      model('lm_troll_arena', [...Array.from({ length: 16 }, (_, i) => i / 16 * Math.PI * 2).filter(a => Math.abs(Math.atan2(Math.sin(a), Math.cos(a)) - Math.PI / 2) > 0.6).map(a => [Math.cos(a) * 8.9, Math.sin(a) * 8.9, 1.9] as [number, number, number])]);
      ring(4, 11, m.r - 0.3, [['sw_palm_3', 2.4], ['sw_bush_4', 1.6], ['lm_tiki', 0.8]], 0.4, 1.0); break;
    case 'huntcamp':
      model('lm_hunt_camp', [[-3, -2, 1.8], [3.2, -2, 1.8]]);
      ring(4, 6, m.r - 0.5, [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]], 0.4, 1.0); break;
    case 'loggingcamp':
      model('lm_logging_camp', [[0.2, -0.4, 1.6], [-1.8, -0.4, 1.2], [5.2, 3.1, 1.5], [-0.8, -2.2, 1.6], [3.8, -3.2, 1.8], [-3.8, 2.8, 1.0]]);
      ring(4, 8, m.r - 0.5, [['un_stump', 1.8], ['rb_logs', 1.2], ['sv_rock_e', 2.4]], 0.4, 1.0); break;
    case 'darkkeep':
      model('lm_dark_keep', [[0, -1.2, 5.0], [-3.5, 2, 2.2], [3.5, 2, 2.2]]);
      ring(4, 9, m.r - 0.5, [['hw_dead_s', HW * 1.3], ['hw_dead_l', HW * 1.3], ['hw_grave_broken', HW * 1.2]], 0.4, 1.0); break;
    case 'darkspire':
      model('lm_dark_spire', [[0, 0, 3.5], [-2, 6, 0.9], [2, 6, 0.9], [-5, 5.8, 1.2], [5, 5.8, 1.2], [4.2, 4.2, 0.5], [-4.2, 4.2, 0.5], [4.2, -4.2, 0.5], [-4.2, -4.2, 0.5]]);
      ring(4, 7.5, m.r - 0.5, [['hw_dead_s', HW * 1.3], ['hw_grave_broken', HW * 1.2]], 0.4, 1.2); break;
    case 'moontree':
      model('lm_moon_tree', [[0, 0, 2.8], [0, 2.9, 0.6]]);
      ring(4, 7, m.r - 0.5, [['mw_mush', 3], ['mw_flower', 3], ['mw_column', 1.0]], 0, 1.0); break;
    case 'scarabgate':
      model('lm_scarab_gate', [...[-8, -6, -4, -2, 0, 2, 4, 6, 8].map(x => [x, -2, 1.6] as [number, number, number]), [-1.9, 4.2, 0.4], [1.9, 4.2, 0.4]]);
      ring(4, 8, m.r - 0.5, [['lm_hive_spike', 1.0], ['ds_cactus_4', 2], ['hw_skull', HW]], 0.4, 1.0); break;
    case 'hourglass':
      model('lm_hourglass_cave', [[0, -3.6, 4.2], [-3.8, -2.5, 2.5], [3.8, -2.5, 2.5], [-1.9, 0, 0.6], [1.9, 0, 0.6], [0, -0.8, 1.2]]);
      ring(3, 7, m.r - 0.5, [['ds_cactus_4', 2], ['ds_grass_3', 2.4], ['hw_skull', HW]], 0.4, 1.0); break;
    case 'watchpost':
      model('lm_watch_post', [[0, 0, 2.0], ...[0, 1, 2, 3, 4].map(i => { const a = Math.PI * (0.05 + 0.9 * i / 4); return [Math.cos(a) * 4, -Math.sin(a) * 4, 0.4] as [number, number, number]; })]);
      ring(3, 6, m.r - 0.5, [['sv_grass_b', 2.4], ['sv_acacia', 1.4]], 0.4, 1.0); break;
    case 'hotsprings':
      model('lm_hot_springs', [[-0.8, -1.8, 2.2], [1.6, 0, 1.6]]);
      ring(4, 5, m.r - 0.5, [['lm_fern_low', 1.2], ['lm_tree_fern', 1.0], ['lm_steam_vent', 0.9]], 0.3, 1.0); break;
    case 'burntinn':
      model('lm_burnt_inn', [[-2, -1, 2.4], [2, -1, 2.4], [3.9, -1.4, 0.8], [2.6, 3, 0.8]]);
      ring(4, 7, m.r - 0.5, [['sw_reed_3', 2.6], ['sw_bush_3', 1.6], ['hw_dead_s', HW * 1.3]], 0.4, 1.0); break;
    case 'dragoncave':
      model('lm_dragon_cave', [[0, -3.5, 4.5], [-4.5, -2.5, 2.5], [4.5, -2.5, 2.5], [0, -1.2, 2.2]]);
      ring(3, 6.5, m.r - 0.5, [['hw_bone_a', HW], ['hw_skull', HW], ['sw_reed_3', 2.4]], 0.3, 1.0); break;
    case 'mountaingate':
      model('lm_mountain_gate', [...[-8, -6, -4, -2, 0, 2, 4, 6, 8].map(x => [x, -4.2, 2.6] as [number, number, number]), [0, -2.2, 4.5], [-4, 0.6, 1.4], [4, 0.6, 1.4]]);
      ring(3, 8, m.r - 0.5, [['rb_stone_l', 0.9], ['mk_barrel', MK]], 0.4, 1.4); break;
    case 'snowruins':
      model('lm_alterac_ruins', [[-3.2, -2.4, 2.0], [0.6, -3, 0.9], [2.4, -3, 0.9], [4.2, -3, 0.9]]);
      ring(3, 7, m.r - 0.5, [['rb_stone_l', 0.9], ['hw_bone_a', HW]], 0.3, 1.0); break;
    case 'frozenlake':
      model('lm_frozen_lake', [[-3, -3.6, 0.6], [-1, -4.4, 0.6], [1.8, -4.2, 0.6], [3.8, -2, 0.6], [-4.2, -0.6, 0.6], [1.2, 0.2, 0.8]]);
      ring(3, 8, m.r - 0.5, [['rb_stone_l', 0.9]], 0.3, 1.0); break;
    case 'icetrolls':
      // (The crag behind with the cave in it, a hut, the totem and the hide rack before it.)
      model('lm_ice_troll_den', [[0, -3.8, 4.2], [-3.6, -3.4, 2.2], [3.6, -3.4, 2.2], [-4.8, -1.6, 1.6], [4.8, -1.6, 1.6], [-4.6, 1.8, 1.8], [3.4, 2.4, 0.4], [5.4, -0.2, 0.6]]);
      ring(3, 7.5, m.r - 0.5, [['rb_stone_l', 0.9], ['hw_bone_a', HW]], 0.3, 1.0); break;
    case 'piratelanding':
      model('lm_pirate_landing', [[0, -2.2, 1.4], [0, -4, 1.4], [-5.6, -0.6, 0.8], [3.4, 1.6, 0.8], [-2.4, -3.6, 0.2], [2.7, -3.3, 0.9], [4.2, -1.6, 0.6]]);
      ring(3, 7, m.r - 0.5, [['pk_barrel', 1.3], ['lm_driftwood', 1], ['pk_rock_3', 1.6]], 0.3, 1.2); break;
    case 'slagpit':
      model('lm_slag_pit', [[0, 0, 5.2]]);
      ring(3, 7, m.r - 0.5, [['lm_obsidian_b', 0.7], ['lm_basalt', 0.6]], 1.0, 1.0); break;
    case 'blackcrag':
      // (The crag behind its lava moat, the chain bridge the only way across to its gate.)
      model('lm_black_crag', [[0, -3.4, 4.2], [0, -5.4, 3.0], ...Array.from({ length: 9 }, (_, i) => Math.PI * (1.1 + 0.8 * i / 8)).filter(a => Math.abs(Math.cos(a)) > 0.3).map(a => [Math.cos(a) * 4, -(2.4 + Math.sin(a) * 4), 1.3] as [number, number, number])]);
      ring(3, 7.5, m.r - 0.5, [['lm_obsidian_a', 0.8], ['lm_basalt', 0.7]], 1.0, 1.2); break;
    case 'ashpillar':
      model('lm_ash_pillar', [[0, 0, 2.6]]);
      ring(4, 5, m.r - 0.5, [['lm_obsidian_b', 0.6], ['lm_basalt', 0.6]], 0.8, 1.0); break;
    case 'lighthouse':
      model('lm_lighthouse', [[0, 0, 3.0], [3.8, 1.6, 1.6]]);
      ring(3, 6, m.r - 0.5, [['lm_driftwood', 1], ['lm_crabpot', 1], ['pk_rock_3', 1.6]], 0.3, 1.0); break;
    case 'sharkarch':
      model('lm_shark_arch', [[-4.4, -0.4, 1.6], [4.4, -0.4, 1.6]]);
      ring(3, 6.5, m.r - 0.5, [['pk_barrel', 1.3], ['lm_crabpot', 1], ['lm_seaweed', 1]], 0.3, 1.2); break;
    case 'shadowhold':
      model('lm_shadow_hold', [[-2.5, -2.2, 2.6], [2.5, -2.2, 2.6], [-4.2, 0.6, 1.1], [4.2, 0.6, 1.1]]);
      ring(4, 7, m.r - 0.5, [['fw_dead_s', 1.2], ['fw_mush', 2.6], ['hw_skull', HW]], 0.3, 1.0); break;
    case 'violetdome':
      model('lm_violet_dome', [[0, -1.4, 1.0], [-2.6, 0.6, 1.0], [2.8, 0.2, 1.0], ...Array.from({ length: 12 }, (_, i) => i / 12 * Math.PI * 2).filter(a => Math.abs(Math.sin(a) + 1) >= 0.3).map(a => [Math.cos(a) * 7.2, -Math.sin(a) * 7.2, 1.5] as [number, number, number])]);
      ring(3, 9.5, m.r - 0.3, [['un_pine_2', 1.9], ['f_rock_3_b', 0.9]], 0.4, 1.4); break;
    case 'digsite':
      model('lm_dig_site', [[0, -3, 2.0], [2.6, 0.6, 0.6], [-3.4, 2, 1.2], [-1.4, 3.2, 0.6]]);
      ring(3, 7, m.r - 0.5, [['sv_rock_e', 2.4], ['rb_stone_l', 0.9]], 0.4, 1.0); break;
    case 'greatlift':
      model('lm_great_lift', [...[0, 1, 2, 3, 4, 5, 6].map(i => [-7.2 + i * 2.4, -3.6, 2.2] as [number, number, number]), [0, -1.2, 2.0]]);
      ring(3, 7, m.r - 0.5, [['sv_rock_e', 2.4]], 0.4, 1.4); break;
    case 'racetrack':
      model('lm_racetrack', [[-1.6, -7, 1.4], [1.6, -7, 1.4], [-4, 0.5, 0.8], [-4, -0.8, 0.8]]);
      ring(3, 9.3, m.r - 0.2, [['sv_rock_e', 2.0], ['mk_barrel', MK]], 0.4, 1.2); break;
    case 'lordaeron':
      model('lm_lordaeron', [...row(-12, 12, -0.9, 1.7), [6.4, -0.6, 2.3], [-6.4, -0.6, 2.3], [-8.4, 2.6, 1.4], [0, 1.6, 1.8]]);
      ring(4, m.r - 3, m.r - 0.5, [['hw_dead_s', HW * 1.3], ['hw_grave_broken', HW * 1.2], ['rubble_half', 0.6]], 0.4, 1.3); break;
    case 'thunderbluff':
      model('lm_thunder_bluff', [[-1.8, -1.6, 6.0], [7.4, -1.8, 3.3], [-1.7, 5, 0.5], [0.9, 5, 0.5]]);
      ring(4, m.r - 2.5, m.r - 0.5, [['sv_grass_b', 2.4], ['sv_rock_e', 2.4]], 0.4, 1.0); break;
    case 'orgrimmar':
      model('lm_orgrimmar_gate', [...row(-3, 3, 0, 1.2), [4.4, 0, 2.2], [-4.4, 0, 2.2], [8, -1.4, 2.8], [-8, -1.4, 2.8], [11.6, -2.2, 2.4], [-11.6, -2.2, 2.4], [4.4, 4, 1.0], [-4.4, 4, 1.0]]);
      ring(3, m.r - 3, m.r - 0.5, [['sv_rock_e', 2.4], ['hw_skull', HW]], 0.4, 1.4); break;
    case 'darkportal':
      model('lm_dark_portal', [...row(-5.4, 5.4, 0.2, 2.2), [6.6, 2.4, 0.9], [-6.6, 2.4, 0.9]]);
      ring(4, m.r - 2.5, m.r - 0.5, [['hw_skull', HW], ['hw_bone_a', HW], ['lm_obsidian_b', 0.7]], 0.3, 1.0); break;
    case 'dam':
      model('lm_stonewrought_dam', [...row(-9, 9, -1.6, 2.2), ...row(-6.6, 6.6, 2.4, 2.2), [11, -2.2, 2.6], [-11, -2.2, 2.6], [11.8, 0.2, 2], [-11.8, 0.2, 2]]);
      ring(3, m.r - 2.5, m.r - 0.5, [['f_rock_3_b', 1], ['f_bush_2_a', 1.2]], 0.4, 1.4); break;
    case 'thandol':
      model('lm_thandol_span', [...row(-10.6, 10.6, 0, 2.8), ...row(-5.5, 5.5, 2.6, 1.8), ...row(-5.5, 5.5, -2.6, 1.8)]);
      ring(3, m.r - 4, m.r - 0.5, [['f_rock_3_b', 1], ['f_bush_2_a', 1.2]], 0.4, 1.9); break;
    case 'greymane':
      model('lm_greymane_wall', [...row(-12, 12, 0, 2), [3.5, 0.8, 1.6], [-3.5, 0.8, 1.6]]);
      ring(4, m.r - 7, m.r - 1, [['hw_dead_s', HW * 1.3], ['rubble_half', 0.6]], 0.4, 1.9); break;
    case 'darnassus':
      model('lm_darnassus_gate', [[6.2, -1.6, 2.2], [-6.2, -1.6, 2.2], [3.3, 0.6, 1.0], [-3.3, 0.6, 1.0], [5, 3.6, 2.1], [-5, 3.6, 2.1]]);
      ring(5, m.r - 3, m.r - 0.5, [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]], 0.3, 1.0); break;
    case 'gnomeregan':
      model('lm_gnomeregan_gate', [...row(-8, 8, -2.6, 3.2), ...row(-4.4, 4.8, -0.2, 0.9), [-5.4, 2, 0.8], [5.8, 1.6, 0.5]]);
      ring(3, m.r - 3, m.r - 0.5, [['rb_stone_l', 0.9], ['mk_barrel', MK]], 0.4, 1.4); break;
    case 'zulgurub':
      model('lm_zulgurub_gate', [...row(-10.6, 10.6, -1.4, 2.4), ...row(-2.2, 2.2, 1.8, 1.6), [5, 2.2, 1.2], [-5, 2.2, 1.2], [3.1, 4.4, 0.8], [-3.1, 4.4, 0.8]]);
      ring(4, m.r - 3, m.r - 0.5, [['sw_palm_3', 2.4], ['sw_bush_4', 1.6], ['lm_tiki', 0.8]], 0.4, 1.3); break;
  }
  return out;
}

/** Ferallas' landmarks, built from the town's and the forest's own pieces (no model of their own): `put` as markProps's. */
function forestMark(m: Mark, r: () => number): Prop[] {
  const out: Prop[] = [], S = TOWN_SCALE, f = m.rot;
  const at = (a: number, d: number) => ({ x: m.x + Math.sin(f + a) * d, z: m.z + Math.cos(f + a) * d });
  const put = (kind: string, a: number, d: number, scale: number, rad: number, rot = f + a, sy?: number) => out.push({ kind, ...at(a, d), rot, scale, r: rad, ...(sy ? { sy } : {}) });
  const colour = ['blue', 'red', 'green', 'yellow'][Math.floor(r() * 4)];
  if (m.kind === 'mill') {
    // The lumber mill, with log piles and lumber stacked beside it, a barrow, and the stumps of the trees it felled.
    put(`t_lumbermill_${colour}`, 0, 0, S, 2.6, f);
    for (const a of [1.6, 2.0, -1.7]) { const logs = r() < 0.5; put(logs ? 'rb_logs' : 't_lumber', a, 5 + r(), logs ? 0.9 * 1.4 : S, 0.6, r() * 6.28); }
    put('t_wheelbarrow', -1.1, 5.2, S, 0, r() * 6.28);
    put('lumber', 2.6, 6, 5, 0.5, r() * 6.28);
    for (let k = 0; k < 7; k++) put('un_stump', r() * 6.28, 8 + r() * 4, 2 * (0.9 + r() * 0.3), 0.5, r() * 6.28);
  } else {
    // The standing stones: a ring of tall, narrow rocks (the Forest Nature Pack's tallest), open toward the front.
    for (let k = 0; k < 9; k++) {
      const a = k / 9 * Math.PI * 2 + 0.35;
      if (Math.abs(Math.sin(a / 2)) < 0.2) continue; // (the way in)
      put(['f_rock_1_n', 'f_rock_1_o', 'f_rock_1_p', 'f_rock_1_q'][k % 4], a, 7.5, FOREST_K * (1.1 + r() * 0.2), 1.1, r() * 6.28, 1.3);
    }
    for (let k = 0; k < 5; k++) put(`f_rock_2_${'abcdefgh'[Math.floor(r() * 8)]}`, r() * 6.28, r() * 4, FOREST_K * 1.6, 0, r() * 6.28);
  }
  return out;
}
