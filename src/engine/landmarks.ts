// The wild zones' landmarks, as Feralas has its mill, tower, farmstead and stones: one or two great set pieces in each
// zone (the bones of a dragon on the peaks, a wreck on the cove's sand, a ruined chapel in the haunted woods...), each
// standing behind one of the zone's camps (that camp's mobs guarding it), dressed round with its own clutter. The
// models are built in headless Blender (scripts/blender/lm_*.py) as `lm_*` scenery.
import { SOLID } from './landmarkSolids';
import { VILLAGES } from './villages';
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
  | 'eggclutch' | 'dwarfgate' | 'treasure' | 'barn' | 'wraithstones' | 'felcircle' | 'sentineltower' | 'caravan' | 'barrow' | 'crystals' | 'koboldcamp'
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
  | 'elfpool' | 'waterfall' | 'homestead' | 'tunnelgate' | 'cabin' | 'trollruin' | 'overlook' | 'crag' // (for the smaller places, several zones each)
  | 'nexus' | 'utgarde' | 'wyrmrest' | 'naxxramas' | 'ulduar' | 'icecrown' | 'drakaltar' | 'gundrak' | 'crystaltree' | 'greattree' | 'pillarglimmer' | 'pillarsun' | 'pillarmoss' | 'pillarsky' | 'lifeblood' | 'grizzlemaw' | 'scourgewall' | 'wrathgate' | 'gorlochut' | 'vrykulred' | 'vrykulblue' | 'titantemple' | 'makerhall' | 'makerengine' | 'wgtower' | 'siegeshop' | 'tuskarrcamp' | 'taunkacamp' | 'warsonghold' | 'niffelem' | 'wolvarcamp' | 'beastshrine' | 'azureshrine' | 'rubyshrine' | 'quelspire' | 'loglodge' | 'icebattle' // (Northrend's, 2026-12-23)
  | 'hellfirecitadel' | 'felorctower' | 'felorchold' | 'forgecamp' | 'fallenreaver' | 'voidrift' | 'felpool' | 'felthrone' | 'draeneitemple' | 'draeneiruin' | 'draeneitomb' | 'elftower' | 'maghar' | 'redcrystal' | 'floatkeep' | 'spikepost' | 'sporeggar' | 'greatshrooms' | 'deadshrooms' | 'spawnglen' | 'shroomcave' | 'coilfang' | 'coilpump' | 'nagatemple' | 'brokenhuts' | 'shattrath' | 'auchindoun' | 'arakkoavillage' | 'greatoaks' | 'terokkrest' | 'halaa' | 'oshugun' | 'elementthrone' | 'ogrehall' | 'gruullair' | 'bladespires' | 'apexis' | 'bloodring' | 'ringoftrials' | 'ancestors' | 'manakeep' | 'etherealcamp' | 'manaforge' | 'tempestkeep' | 'ecodome' | 'stormspire' | 'kirinvar' | 'minetent' | 'goblinfort' | 'gyrobridge' | 'blacktemple' | 'handofguldan' | 'felforge' | 'altardamnation' // (Outland's, 2026-12-23)
  | 'acherus' | 'havenmine' | 'havenmill' | 'havenstables' | 'havenfarms' | 'lighttower' | 'lightspoint' | 'remembrancecrypt' | 'avalongate' | 'avalonforge' | 'avalonhall' | 'scarlettavern' | 'scarlethold' | 'avalonorchard' | 'crimsonchapel' | 'scarletoverlook' | 'kingsharbor' // (the Scarlet Enclave's)
  | 'sunspire' | 'dathremar' | 'falthrien' | 'silvermoonruin' | 'bloodsanctum' | 'sunsail' | 'murlochuts' | 'saltheril' | 'elfvillage' | 'scorchedgrove' | 'runestone' | 'livingwood' | 'amanivillage' | 'farstriders' | 'duskwither' | 'livery' | 'elrendarbridge' | 'dawnstar' | 'windrunner' | 'scourgetomb' | 'andilien' | 'nightcamp' | 'deatholme' | 'thalassiangate' | 'amanigate' | 'amanitomb' | 'tribulations' | 'exodarhull' | 'odesyus' | 'furbolgvillage' | 'emberglade' | 'crashsite' | 'ammenfields' | 'owlkinden' | 'elfscouts' | 'geezle' | 'wrathscale' | 'tidecave' | 'silvermyst' | 'valaar' | 'podwreck' | 'kessel' | 'satyrhold' | 'warppiston' | 'vectorcoil' | 'cryocore' | 'amberweb' | 'wyrmscar' | 'bloodcurse' | 'lorethruin' | 'vindicators' // (the blood elves' and draenei's zones, 2026-12-26)
  | 'garrison' | 'stormgate' | 'vineyard' | 'ruintower' | 'anvilmar' | 'steelgrill' | 'dunalgaz' | 'algazstation' | 'grimbatol' | 'faolsrest' | 'basilica' | 'janeiro' | 'silverwing' | 'thalassian' | 'arcanepinnacle' | 'baeldunkeep' | 'ratchet' | 'steamwheedle' | 'frayisland' | 'greatgate' | 'mudsprocket' | 'swarmpillar' | 'valorsrest' | 'pathofglory' | 'atamal' | 'oronok' | 'surgeneedle' | 'templeoflife' | 'cathedral' // (the places WoW names that had none: docs/landmark-census.md, 2026-12-27)
  | 'arkkoran' | 'atalhakkar' | 'blackfathom' | 'internment' | 'farstriderlodge' | 'dragonmawgate' | 'southwind' | 'irontree' | 'kodorock' | 'lariss' | 'scarabdais' | 'timbermaw' | 'ventureco' | 'stratgate' | 'ravencrest' | 'maultower' | 'bearpost' | 'vordheart' | 'speartower' | 'ivald' | 'scarlettower' | 'crimsoncathedral' | 'kulgalar' | 'titanbridge' | 'zimidol' | 'nozronn' | 'fleshwerks' // (what the second look found: 2026-12-27)
  | 'forlorn' | 'arathor' | 'swampmanor' | 'fordragon' | 'westguardinn' | 'transitus' | 'reliquary' | 'mamcrater' | 'waygate' | 'halfshell' | 'balargarde' | 'battlescar' | 'voldrune' | 'slagwatch' | 'netherwingmine' | 'shaftzeon' | 'ancestorhall' | 'fangpit' // (what the third look found: 2026-12-27)
  | 'fjordlift' | 'ancientlift' | 'draenethyst' | 'farshiremine' | 'honormine' | 'thrallmine' | 'frozenmine' | 'forlornmine' | 'underlight' // (the lifts and mines passed over as repeats: 2026-12-28, lm_wayside.py)
  | 'outpost' | 'alcaz' | 'ravenholdt' | 'blackhoof' | 'hatchethills' | 'barrierhills' | 'mosswalker' | 'palea' | 'bloodmaulcamp' | 'bouldermok' | 'veilvekh' | 'veillithic' | 'veilreskk' | 'wyrmskull' | 'mightstone' | 'skethcamp' | 'skethwreck' | 'westwind' | 'ivar' | 'valgan' | 'bohamu' | 'magharground' | 'drakagal' | 'jinthakalar' | 'purgation'
  | 'mill' | 'tower' | 'stones'; // (Feralas')
/** What stands at a place: one of the landmarks below, or a dungeon's own set piece (dungeons.ts), known by its model. */
export type MarkKind = OwnMark | `dg_${string}`;
export interface Mark { kind: MarkKind; x: number; z: number; r: number; rot: number; /** Its own zone's model (`DRESSED`). */ look?: string }

/** Each landmark's name, as it comes up when you find it (discovery XP, DISCOVER in tuning.ts). */
export const MARK_NAMES: Record<OwnMark, string> = {
  mill: 'The Lumber Mill', tower: 'The Old Tower', stones: 'The Standing Stones',
  dragon: "The Dragon's Bones", forge: 'The Dark Iron Forge', emberaltar: 'The Ember Altar', dwarfgate: 'The Dwarven Gate', eggclutch: 'The Egg Clutch',
  wreck: 'The Shipwreck', nagashrine: 'The Naga Shrine', lookout: "The Smugglers' Lookout", treasure: 'The Buried Hoard',
  chapel: 'The Ruined Chapel', plaguecamp: 'The Plague Camp', witchhut: "The Witch's Hut", graveyard: 'The Graveyard', bonepit: 'The Bone Pit', ritual: 'The Ritual Circle', wraithstones: 'The Wraith Stones', barn: 'The Abandoned Barn',
  moonwell: 'The Moonwell', furbolgden: 'The Furbolg Den', webnest: 'The Web Nest', sentineltower: "The Sentinels' Tower",
  felcircle: 'The Fel Circle', demonportal: 'The Demon Gate', corruptwell: 'The Tainted Moonwell', infernalcrater: 'The Infernal Crater', jadesprings: 'The Jadefire Springs',
  farmstead: 'The Farmstead', centaurcamp: 'The Centaur Camp', beastbones: 'The Great Bones', waterhole: 'The Waterhole', barrow: 'The Barrow', caravan: 'The Wrecked Caravan', highkeep: 'The Highland Keep', stonecircle: 'The Stone Circle', trollterrace: 'The Troll Terraces', aerie: 'The Aerie', trollcamp: 'The Troll Village',
  minehead: 'The Mine Head', shrooms: 'The Glowcap Grotto', spidernest: "The Widows' Nest", crystals: 'The Crystal Field', koboldcamp: 'The Kobold Camp',
  mausoleum: 'The Mausoleum',
  sunken: 'The Temple of Atal\'Hakkar', warcamp: 'The Orc War Camp', stilthut: 'The Stilt Huts', mangrove: 'The Great Mangrove', oozepit: 'The Ooze Pit',
  gnomewreck: 'The Gnomish Wreck', snowden: 'The Frostfur Den', yeticave: 'The Yeti Cave', gnomedrill: 'The Gnomish Drill', icespire: 'The Ice Spire',
  fireplume: 'The Fire Plume', pylon: 'The Crystal Pylon',
  ziggurat: 'Troll Ziggurat', dinonest: 'The Great Nest', idolhead: 'The Idol Head', tarpit: 'The Tar Pits',
  statue: 'The Fallen Statue', banditcamp: 'The Bandit Camp', trollaltar: 'The Troll Altar', ruins: 'The Sand-Swept Ruins', oasis: 'The Oasis', hive: 'The Hive', twilightcamp: 'The Twilight Camp',
  windmill: 'The Old Windmill', burntvillage: 'The Burnt Village', gnollcamp: 'The Gnoll Camp', lakekeep: 'The Lakeside Keep', orchard: 'The Old Orchard', abbey: 'The Abbey', magetower: "The Mage's Tower",
  greatruin: 'The Fallen Citadel', ogrecamp: 'The Ogre Camp', colossi: 'The Twin Colossals', dreamgate: 'The Dream Gate',
  scourgespire: 'The Scourge Ziggurat', cauldron: 'The Plague Cauldron', towngate: 'The Fallen Gate', herotomb: "The Hero's Tomb", necropolis: 'The Necropolis',
  arena: 'The Blood Arena', huntcamp: "The Hunters' Camp", darkkeep: 'The Dark Keep', darkspire: 'The Dark Spire',
  starfallruins: 'The Starfallen Ruins', glaive: 'The Great Glaive', moontree: 'The Moon Tree', scarabgate: 'The Scarab Gate', hourglass: 'The Hourglass Cave',
  watchpost: 'The Watch Post', hotsprings: 'The Hot Springs', burntinn: 'The Burnt Inn', dragoncave: "The Dragon's Cave",
  mountaingate: 'The Mountain Gate', snowruins: 'The Snowbound Ruins', frozenlake: 'The Frozen Lake', icetrolls: 'Frostmane Hollow', crusade: 'The Crimson Bastion', piratelanding: 'Bloodsail Landing', slagpit: 'The Slag Pit', blackcrag: 'The Black Crag', ashpillar: 'The Ash Pillar',
  searuins: 'The Drowned Ruins', lighthouse: 'The Lighthouse', sharkarch: "The Shark's Maw", shadowhold: 'The Shadow Hold', violetdome: 'The Violet Dome',
  loggingcamp: 'The Logging Camp', digsite: 'The Dig Site', greatlift: 'The Great Lift', racetrack: 'The Salt Flats Track',
  roost: 'The Harpy Roost', greattotem: 'The Great Totem', brambleden: 'The Bramble Den', wolfden: 'The Wolf Den', raptornest: 'The Raptor Nest', kodograve: 'Kodo Graveyard',
  lordaeron: 'The Ruined Capital', thunderbluff: 'The High Mesa', orgrimmar: 'The Great Gate', darkportal: 'The Dark Portal', dam: 'The Stonewrought Dam', thandol: 'The Broken Span',
  greymane: 'The Greymane Wall', darnassus: 'The Temple Gate', gnomeregan: 'The Vault Door', zulgurub: 'The Masked Gate',
  bulwark: 'The Barricade', longwall: 'The Broken Wall', orchold: 'The Orc Hold', zeppelin: 'The Airship Tower', blackrock: 'The Black Hold', seafort: 'The Sea Fort', ruinkeep: 'The Sacked Keep', manor: 'The Haunted Manor',
  islekeep: 'The Island Keep', magetown: 'The Mages\' Hamlet', monastery: 'The Scarlet Abbey', moonbridge: 'The Moon Bridge', elflodge: 'The Elven Lodge', cursedtower: 'The Cursed Tower', fallenhero: 'The Fallen Monument', taurencamp: 'The Tauren Camp',
  hidehut: 'The Hunter\'s Hut', watchers: 'The Stone Watcher', taurenwell: 'The Water Well', thornmaw: 'The Thorn Maw', wailingcave: 'The Wailing Cave', earthgate: 'The Earthen Gate', dwarfkings: 'The Dwarven Kings',
  elfpool: 'The Moonlit Pool', waterfall: 'The Waterfall', homestead: 'The Old Homestead', tunnelgate: 'The Tunnel Gate', cabin: 'The Mountain Cabin', trollruin: 'The Troll Ruin', overlook: 'The Overlook', crag: 'The Great Crag',
  hellfirecitadel: 'The Iron Citadel', felorctower: 'The Spiked Tower', felorchold: 'The Spiked Hold', forgecamp: 'The Forge Camp', fallenreaver: 'The Fallen Reaver', voidrift: 'The Torn Sky', felpool: 'The Fel Pools', felthrone: 'The Fel Throne', draeneitemple: 'The Shell Temple', draeneiruin: 'The Broken Shells', draeneitomb: 'The Bone Tomb', elftower: 'The Red Spire', maghar: 'The Clay Huts', redcrystal: 'The Fallen Crystal', floatkeep: 'The Sundered Keep', spikepost: 'The Tusked Post', sporeggar: 'The Mushroom Houses', greatshrooms: 'The Great Mushrooms', deadshrooms: 'The Withered Mushrooms', spawnglen: 'The Spore Glen', shroomcave: 'The Mushroom Cave', coilfang: 'The Great Pump', coilpump: 'The Naga Pump', nagatemple: 'The Coiled Shrines', brokenhuts: 'The Bark Huts', shattrath: 'The City of Light', auchindoun: 'The Shattered Tomb', arakkoavillage: 'The High Nests', greatoaks: 'The Dark Oaks', terokkrest: 'The Raven Circle', halaa: 'The High Village', oshugun: 'The Crystal Mountain', elementthrone: "The Elements' Throne", ogrehall: 'The Horned Halls', gruullair: "The Gronn's Mouth", bladespires: 'The Blade Rocks', apexis: 'The Apexis Crystals', bloodring: 'The Blood Ring', ringoftrials: 'The Trial Ring', ancestors: "The Ancestors' Stones", manakeep: "The Cult's Keep", etherealcamp: 'The Violet Post', manaforge: 'The Manaforge', tempestkeep: 'The Crystal Keep', ecodome: 'The Living Dome', stormspire: 'The Stormspire', kirinvar: 'The Drowned Tower', minetent: 'The Tented Mine', goblinfort: "The Tinkers' Fort", gyrobridge: 'The Plank Bridge', blacktemple: 'The Black Gate of Gold', handofguldan: 'The Fel Volcano', felforge: 'The Deathforge', altardamnation: 'The Altar of the Damned',
  nexus: 'The Floating Spire', utgarde: 'The Horned Keep', wyrmrest: "The Dragons' Tower", naxxramas: 'The Floating Necropolis', ulduar: "The Titans' City", icecrown: 'The Frozen Citadel', drakaltar: "The Animal God's Altar", gundrak: 'The Drakkari Citadel', crystaltree: 'The Crystal Tree', greattree: 'The Great Oak', pillarglimmer: 'The White Pillar', pillarsun: 'The Golden Pillar', pillarmoss: 'The Green Pillar', pillarsky: 'The Blue Pillar', lifeblood: 'The Red Pillar', grizzlemaw: 'The Fallen World Tree', scourgewall: 'The Black Gate', wrathgate: 'The Burning Gate', gorlochut: 'The Bough Huts', vrykulred: 'The Dragon-Prowed Hall', vrykulblue: 'The Frost-Roofed Hall', titantemple: "The Titans' Temple", makerhall: "The Makers' Hall", makerengine: "The Titans' Engine", wgtower: 'The Siege Tower', siegeshop: 'The Siege Workshop', tuskarrcamp: 'The Whalebone Huts', taunkacamp: 'The Winged Totems', warsonghold: 'The Iron Fortress', niffelem: "The Giants' Ice Gate", wolvarcamp: 'The Bone-Spiked Dens', beastshrine: 'The Log Beast', azureshrine: 'The Violet Hollow', rubyshrine: 'The Red-Gold Hollow', quelspire: "The High Elves' Spire", loglodge: "The Trappers' Lodge", icebattle: 'The Frozen Duel',
  // The places WoW names that had none (docs/landmark-census.md).
  fjordlift: "The Dragon's Lift", ancientlift: 'The Ancient Lift', draenethyst: 'The Draenethyst Mine', farshiremine: 'The Log-walled Mine', honormine: 'Honor Hold Mine', thrallmine: 'Thrallmar Mine', frozenmine: 'The Frozen Mine', forlornmine: 'The Forlorn Mine', underlight: 'Underlight Mines',
  forlorn: 'Forlorn Rowe', arathor: 'The Tower of Arathor', swampmanor: 'Swamplight Manor', fordragon: 'Fordragon Hold', westguardinn: 'The Westguard Inn', transitus: 'The Transitus Shield', reliquary: 'The Reliquary', mamcrater: "Mam'toth Crater", waygate: 'The Waygate', halfshell: 'The Half Shell', balargarde: 'Balargarde Fortress', battlescar: 'Battlescar Spire', voldrune: 'The Voldrune Dwelling', slagwatch: 'The Fel Tower', netherwingmine: 'The Netherwing Mines', shaftzeon: 'Access Shaft Zeon', ancestorhall: 'The Halls of the Ancestors', fangpit: 'The Pit of the Fang',
  arkkoran: 'The Temple of Arkkoran', atalhakkar: "The Temple of Atal'Hakkar", blackfathom: 'The Blackfathom Deeps', internment: 'The Internment Camp', farstriderlodge: 'The Farstrider Lodge', dragonmawgate: 'The Dragonmaw Gates', southwind: 'The Fallen Village', irontree: 'The Ironwood Ancients', kodorock: 'Kodo Rock', lariss: 'The Elven Pavilion', scarabdais: 'The Scarab Dais', timbermaw: 'Timbermaw Hold', ventureco: 'The Operations Center', stratgate: 'Stratholme', ravencrest: 'The Ravencrest Monument', maultower: 'The Ogre Tower', bearpost: 'The Trading Post', vordheart: 'The Fallen Limb', speartower: 'The Spear Tower', ivald: 'The Titan Ruin', scarlettower: 'The Scarlet Tower', crimsoncathedral: 'The Crimson Cathedral', kulgalar: 'The Skull Keep', titanbridge: "The Titans' Bridge", zimidol: "The Loa's Idol", nozronn: "The Giant's Skull", fleshwerks: 'The Fleshwerks',
  garrison: 'The Old Garrison', stormgate: 'The Gate of Stormwind', vineyard: 'The Vineyards', ruintower: 'The Ruined Watchtower', anvilmar: 'Anvilmar', steelgrill: "Steelgrill's Depot", dunalgaz: 'Dun Algaz', algazstation: 'Algaz Station', grimbatol: 'Grim Batol', faolsrest: "Faol's Rest", basilica: 'The Scarlet Basilica', janeiro: "Janeiro's Point", silverwing: 'The Silverwing Outpost', thalassian: 'The Thalassian Camp', arcanepinnacle: 'The Arcane Pinnacle', baeldunkeep: "Bael'dun Keep", ratchet: 'Ratchet', steamwheedle: 'Steamwheedle Port', frayisland: 'Fray Island', greatgate: 'The Great Gate', mudsprocket: 'Mudsprocket', swarmpillar: 'The Swarming Pillar', valorsrest: "Valor's Rest", pathofglory: 'The Path of Glory', atamal: "Ata'mal Terrace", oronok: "Oronok's Farm", surgeneedle: 'The Surge Needle', templeoflife: 'The Temple of Life', cathedral: 'The Cathedral of Darkness',
  // The settlements our lists had passed over as land (Steve 2026-12-30).
  outpost: 'the outpost', alcaz: 'Alcaz Island', ravenholdt: 'Ravenholdt Manor', blackhoof: 'Blackhoof Village', hatchethills: 'Hatchet Hills', barrierhills: 'The Barrier Hills', mosswalker: 'Mosswalker Village', palea: "Pal'ea", bloodmaulcamp: 'Bloodmaul Camp', bouldermok: "Boulder'mok", veilvekh: 'Veil Vekh', veillithic: 'Veil Lithic', veilreskk: 'Veil Reskk', wyrmskull: 'Wyrmskull Village', mightstone: 'Mightstone Quarry', skethcamp: "Sketh'lon Base Camp", skethwreck: "Sketh'lon Wreckage", westwind: 'Westwind Refugee Camp', ivar: 'Ivar Patch', valgan: "Valgan's Field", bohamu: "Boha'mu Ruins", magharground: "Mag'har Grounds", drakagal: "Drak'Agal", jinthakalar: "Jintha'kalar", purgation: 'Purgation Isle',
  // The blood elves' and the draenei's zones'.
  acherus: "Acherus: The Ebon Hold", havenmine: "Havenshire Mine", havenmill: "Havenshire Lumber Mill", havenstables: "Havenshire Stables", havenfarms: "Havenshire Farms", lighttower: "Light's Point Tower", lightspoint: "Light's Point", remembrancecrypt: "Crypt of Remembrance", avalongate: "New Avalon", avalonforge: "New Avalon Forge", avalonhall: "New Avalon Town Hall", scarlettavern: "Scarlet Raven Tavern", scarlethold: "Scarlet Hold", avalonorchard: "New Avalon Orchard", crimsonchapel: "Chapel of the Crimson Flame", scarletoverlook: "Scarlet Overlook", kingsharbor: "King's Harbor",
  sunspire: "The Sunspire", dathremar: "Shrine of Dath'Remar", falthrien: "Falthrien Academy", silvermoonruin: "Ruins of Silvermoon", bloodsanctum: "Arcane Sanctum",
  sunsail: "Sunsail Anchorage", murlochuts: "Murloc Huts", saltheril: "Saltheril's Haven", elfvillage: "Elven Village", scorchedgrove: "The Scorched Grove",
  runestone: "Elven Runestone", livingwood: "The Living Wood", amanivillage: "Amani Village", farstriders: "Farstrider Lodge", duskwither: "Duskwither Spire",
  livery: "Thuron's Livery", elrendarbridge: "Elrendar Crossing", dawnstar: "Dawnstar Spire", windrunner: "Windrunner Spire", scourgetomb: "Scourge Ziggurat",
  andilien: "Andilien Estate", nightcamp: "Night Elf Camp", deatholme: "Deatholme", thalassiangate: "Thalassian Pass", amanigate: "Amani Pass",
  amanitomb: "Amani Catacombs", tribulations: "Isle of Tribulations", exodarhull: "The Exodar", odesyus: "Odesyus' Landing", furbolgvillage: "Furbolg Village",
  emberglade: "Emberglade", crashsite: "Crash Site", ammenfields: "Ammen Fields", owlkinden: "Owlbeast Den", elfscouts: "Shadow Ridge",
  geezle: "Geezle's Camp", wrathscale: "Wrathscale Ruins", tidecave: "Tides' Hollow", silvermyst: "Silvermyst Isle", valaar: "Valaar's Berth",
  podwreck: "Pod Wreckage", kessel: "Kessel's Crossing", satyrhold: "Satyr Ruins", warppiston: "The Warp Piston", vectorcoil: "The Vector Coil",
  cryocore: "The Cryo-Core", amberweb: "Amberweb Pass", wyrmscar: "Wyrmscar Island", bloodcurse: "Bloodcurse Isle", lorethruin: "Ruins of Loreth'Aran",
  vindicators: "Vindicator's Rest",
};
/** Each landmark's ground (m: kept clear of the zone's own scenery), how far behind its camp it stands, and the mobs
 *  whose camp it would rather stand behind (any camp will do if none of theirs has room). */
const MARK: Record<OwnMark, { r: number; back: number; mobs: EnemyType[]; wet?: boolean; alt?: boolean; face?: number }> = {
  // Feralas': the mill the Defias outlaws have taken, the abandoned tower with an ogre's camp in its ruins (goblins
  // serving him), the ruined farmstead's squatters (goblins, then an orc warband), and the stones where wolves den.
  mill: { r: 13, back: 7, mobs: ['woodbandit', 'banditmage', 'footpad', 'shadowmage'] },
  tower: { r: 11, back: 6.5, mobs: ['ogre', 'ogremage'] },
  stones: { r: 11, back: 0, mobs: ['wolf'] },
  dragon: { r: 13, back: 10, mobs: ['dragonspawn', 'wyrmkin', 'scalebane', 'drake', 'drakonid', 'drakonidcaster', 'whelp', 'blackwhelp', 'blackdrake', 'blackdrakonid', 'blackflamecaller'] },
  forge: { r: 10, back: 6.5, mobs: ['ironguard', 'firebinder'] },
  wreck: { r: 12, back: 9, mobs: ['buccaneer', 'magus', 'crab'] }, // (the Bloodsail's since the old pirates went, 2026-12-17)
  chapel: { r: 11, back: 8.5, mobs: ['gravewarden', 'plaguebrewer', 'deathstalker'] }, // (the Forsaken keep it since the ghosts went, 2026-12-17)
  plaguecamp: { r: 9, back: 5, mobs: ['necromancer', 'zombie', 'ghoul'] }, // (the Plaguelands': the Cult of the Damned's, its dead about it)
  moonwell: { r: 9, back: 6.5, mobs: ['nightelfdruid', 'nightelf'] },
  centaurcamp: { r: 10, back: 4, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] },
  minehead: { r: 9, back: 6.5, mobs: ['kobold', 'rockcaller', 'goblin'] },
  mausoleum: { r: 9, back: 7, mobs: ['skelmage', 'brute', 'minion'] },
  graveyard: { r: 14, back: 10, mobs: ['zombie', 'minion', 'skelmage', 'brute', 'ghoul'] },
  sunken: { r: 10, back: 7, mobs: ['murloc', 'tideseer'], wet: true }, // (half sunk: in the shallows will do)
  gnomewreck: { r: 9, back: 6.5, mobs: ['gnome', 'radguard', 'sparkwright'] },
  ziggurat: { r: 12, back: 9, mobs: ['troll', 'trollaxe', 'trollhexer'] },
  emberaltar: { r: 8, back: 6, mobs: ['golem', 'golemling'] },
  nagashrine: { r: 8, back: 6, mobs: ['naga', 'nagacaster'], wet: true },
  lookout: { r: 7, back: 5.5, mobs: ['buccaneer', 'magus'] },
  witchhut: { r: 7, back: 5.5, mobs: ['banshee', 'plaguebrewer'] }, // (the banshees haunt it since the witches went, 2026-12-17)
  furbolgden: { r: 8, back: 6.5, mobs: ['furbolg', 'furbolgshaman', 'deadfurbolg'] },
  webnest: { r: 7, back: 5.5, mobs: ['spiderlurker'] },
  beastbones: { r: 9, back: 6.5, mobs: ['kodo', 'thunderlizard', 'strider'] },
  waterhole: { r: 9, back: 6.5, mobs: ['strider', 'kodo', 'lion', 'lioness', 'hyena'] },
  wolfden: { r: 8, back: 6.5, mobs: ['wolf', 'canyonwolf'] }, // (the red canyons': in their red stone)
  shrooms: { r: 8, back: 6, mobs: ['tarooze'] }, // (the crater's fungal rock since 2026-12-16)
  spidernest: { r: 7, back: 5.5, mobs: ['spider'] },
  bonepit: { r: 7, back: 5.5, mobs: ['ghoul'] },
  ritual: { r: 8, back: 6, mobs: ['skelmage', 'minion', 'brute'] },
  warcamp: { r: 10, back: 7, mobs: ['orc', 'orccaster', 'whelp', 'drake'] }, // (the Wetlands' Dragonmaw: the orcs and the red whelps they keep, 2026-12-17)
  stilthut: { r: 7, back: 5.5, mobs: ['murloc', 'tideseer', 'snake'], wet: true },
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
  dwarfgate: { r: 10.5, back: 7, mobs: ['ironguard', 'firebinder'] },
  treasure: { r: 7, back: 5.5, mobs: ['buccaneer', 'crab'] },
  barn: { r: 9, back: 7, mobs: ['worgen', 'worg'] }, // (Duskwood's: the worgen's)
  wraithstones: { r: 7.5, back: 6, mobs: ['banshee', 'bat', 'nightwing'] },
  felcircle: { r: 8, back: 6, mobs: ['dreadlord', 'infernal', 'voidwalker', 'felguard', 'succubus', 'satyr', 'satyrcaster', 'satyrrogue', 'felhound', 'pactwarlock', 'pactenforcer', 'imp'] },
  sentineltower: { r: 7, back: 5.5, mobs: ['nightelf', 'nightelfdruid'] },
  caravan: { r: 8, back: 6, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] },
  barrow: { r: 9.5, back: 7, mobs: ['centaurcaster', 'centaur', 'centaurbrute'] },
  crystals: { r: 7, back: 5.5, mobs: ['troggcaster', 'trogg', 'rockelemental'] }, // (the red canyons' since the cave went: the troggs' crystal field)
  koboldcamp: { r: 7, back: 5.5, mobs: ['kobold'] },
  mangrove: { r: 7, back: 5.5, mobs: ['crocolisk', 'serpent', 'snake'], wet: true },
  oozepit: { r: 7, back: 5.5, mobs: ['crocolisk', 'ooze', 'tarooze', 'jadeooze'], wet: true },
  icespire: { r: 7, back: 5.5, mobs: ['frostsaber', 'chimaera'] }, // (Winterspring's Frostsaber Rock, 2026-12-17)
  gnomedrill: { r: 7, back: 5.5, mobs: ['gnome', 'radguard', 'sparkwright'] },
  idolhead: { r: 7, back: 5.5, mobs: ['troll', 'trollaxe', 'trollhexer'] },
  tarpit: { r: 7, back: 5.5, mobs: ['tarbeast', 'tarooze', 'fencreeper'] },
  oasis: { r: 7.5, back: 6, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] }, // (the Barrens' centaur oasis, moved from the desert, 2026-12-15)
  ruins: { r: 9, back: 6.5, mobs: ['sandtroll', 'sandtrollhexer'] },
  raptornest: { r: 7.5, back: 6, mobs: ['raptor'] },
  hive: { r: 9, back: 7, mobs: ['silithid', 'silithidwasp', 'silithidreaver'] }, // (Silithus's hive: the Silithid's silithids keep it)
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
  darkspire: { r: 11, back: 8, mobs: ['skelmage', 'minion', 'brute'] }, // (Karazhan from outside)
  starfallruins: { r: 10, back: 7, mobs: ['apparition'] }, // (Bashal'Aran, Ameth'Aran)
  glaive: { r: 8, back: 6, mobs: ['moonkin', 'moonkincaster'] }, // (the Master's Glaive)
  moontree: { r: 10, back: 7, mobs: ['dryad', 'nightelfdruid'] }, // (Raynewood, Aessina's tree)
  scarabgate: { r: 12, back: 8, mobs: ['scarab', 'silithid', 'silithidreaver', 'silithidwasp'] }, // (the Scarab Wall and gong)
  hourglass: { r: 10, back: 7, mobs: ['scorpid', 'airelemental'] }, // (the Caverns of Time's mouth)
  watchpost: { r: 8, back: 6, mobs: ['centaur', 'centaurcaster', 'centaurbrute'] }, // (the Far Watch Post)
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
  gnomeregan: { r: 12, back: 8, face: 30, mobs: ['gnome', 'radguard', 'sparkwright'] }, // (Gnomeregan's door)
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
  // The blood elves' and the draenei's zones' (scripts/blender/lm_eversong.py, lm_ghostlands.py, lm_azuremyst.py, lm_bloodmyst.py).
  acherus: { r: 12, back: 8.4, mobs: ['scarletinfantry'] },
  havenmine: { r: 10.5, back: 7.3, mobs: ['scarletminer'] },
  havenmill: { r: 9, back: 6.3, mobs: ['scarletpeasant'] },
  havenstables: { r: 10, back: 7.0, mobs: ['havenhorse'] },
  havenfarms: { r: 11.5, back: 8.0, mobs: ['scarletpeasant', 'scarletinfantry'] },
  lighttower: { r: 10, back: 7.0, mobs: ['scarletmarksman', 'fleetdefender'] },
  lightspoint: { r: 11, back: 7.7, mobs: ['fleetdefender'], wet: true },
  remembrancecrypt: { r: 10, back: 7.0, mobs: ['scarletinfantry'] },
  avalongate: { r: 12.6, back: 8.8, mobs: ['crusader'] },
  avalonforge: { r: 10, back: 7.0, mobs: ['crusader'] },
  avalonhall: { r: 9, back: 6.3, mobs: ['crusader', 'inquisitor'] },
  scarlettavern: { r: 9, back: 6.3, mobs: ['crusader'] },
  scarlethold: { r: 10.5, back: 7.3, mobs: ['crusader', 'scarletcaptain'] },
  avalonorchard: { r: 10.5, back: 7.3, mobs: ['scarletpeasant', 'warhound'] },
  crimsonchapel: { r: 8.5, back: 5.9, mobs: ['inquisitor'] },
  scarletoverlook: { r: 12, back: 8.4, mobs: ['scarletmarksman'] },
  kingsharbor: { r: 13.6, back: 9.5, mobs: ['fleetdefender'], wet: true },
  sunspire: { r: 10, back: 7.0, mobs: ['bloodelf', 'wretched', 'manawyrm'] },
  dathremar: { r: 7.5, back: 5.0, mobs: ['lynx', 'treant'] },
  falthrien: { r: 9.5, back: 6.5, mobs: ['arcaneelemental', 'arcaneguard'] },
  silvermoonruin: { r: 13, back: 9.0, mobs: ['wretched', 'ghoul'] },
  bloodsanctum: { r: 9.5, back: 6.5, mobs: ['arcaneguard', 'manawyrm'] },
  sunsail: { r: 12.5, back: 9.0, mobs: ['wretched'], wet: true },
  murlochuts: { r: 8, back: 5.5, mobs: ['murloc'], wet: true },
  saltheril: { r: 10, back: 7.0, mobs: ['dragonhawk', 'lynx'] },
  elfvillage: { r: 11, back: 7.5, mobs: ['manawyrm', 'apparition'] },
  scorchedgrove: { r: 10.5, back: 7.5, mobs: ['treant'] },
  runestone: { r: 7.5, back: 5.0, mobs: ['lynx', 'arcaneguard', 'manawyrm'] },
  livingwood: { r: 9.5, back: 6.5, mobs: ['treant'] },
  amanivillage: { r: 9.5, back: 6.5, mobs: ['foresttroll', 'foresttrollaxe', 'foresttrollhexer'] },
  farstriders: { r: 9.5, back: 6.5, mobs: ['lynx', 'dragonhawk'] },
  duskwither: { r: 10, back: 7.0, mobs: ['manawyrm', 'arcaneelemental'] },
  livery: { r: 8.5, back: 6.0, mobs: ['dragonhawk'] },
  elrendarbridge: { r: 9.5, back: 6.5, mobs: ['lynx'], wet: true },
  dawnstar: { r: 9, back: 6.5, mobs: ['arcaneguard'] },
  windrunner: { r: 11.5, back: 8.0, mobs: ['ghoul', 'gargoyle'] },
  scourgetomb: { r: 10.5, back: 7.5, mobs: ['nerubian', 'necromancer', 'ghoul'] },
  andilien: { r: 9, back: 6.5, mobs: ['bat'] },
  nightcamp: { r: 8.5, back: 6.0, mobs: ['nightelf'] },
  deatholme: { r: 13, back: 9.0, mobs: ['necromancer', 'ghoul'] },
  thalassiangate: { r: 12, back: 8.5, mobs: ['bat'] },
  amanigate: { r: 12, back: 8.5, mobs: ['foresttroll'] },
  amanitomb: { r: 9, back: 6.5, mobs: ['mossflayer'] },
  tribulations: { r: 8, back: 5.5, mobs: ['turtle'] },
  exodarhull: { r: 14, back: 10.0, mobs: ['stag'] },
  odesyus: { r: 12, back: 8.5, mobs: ['crab'], wet: true },
  furbolgvillage: { r: 10, back: 7.0, mobs: ['furbolg'] },
  emberglade: { r: 8.5, back: 6.0, mobs: ['ravager'] },
  crashsite: { r: 11.5, back: 8.0, mobs: ['proteanhorror'] },
  ammenfields: { r: 9, back: 6.5, mobs: ['lasher'] },
  owlkinden: { r: 9.5, back: 6.5, mobs: ['owlbeast'] },
  elfscouts: { r: 10, back: 7.0, mobs: ['bloodelf'] },
  geezle: { r: 8.5, back: 6.0, mobs: ['goblin'] },
  wrathscale: { r: 10.5, back: 7.5, mobs: ['naga'], wet: true },
  tidecave: { r: 9, back: 6.5, mobs: ['naga'] },
  silvermyst: { r: 10.5, back: 7.5, mobs: ['panther'], wet: true },
  valaar: { r: 10, back: 7.0, mobs: ['panther'] },
  podwreck: { r: 8.5, back: 6.0, mobs: ['ravager', 'moth'] },
  kessel: { r: 9.5, back: 6.5, mobs: ['ravager'] },
  satyrhold: { r: 10, back: 7.0, mobs: ['satyr', 'satyrrogue'] },
  warppiston: { r: 11.5, back: 8.0, mobs: ['voidwalker'] },
  vectorcoil: { r: 12.5, back: 9.0, mobs: ['bloodelf'] },
  cryocore: { r: 10, back: 7.0, mobs: ['bloodelfcaster'] },
  amberweb: { r: 9.5, back: 6.5, mobs: ['spider'] },
  wyrmscar: { r: 10.5, back: 7.5, mobs: ['whelp'] },
  bloodcurse: { r: 10, back: 7.0, mobs: ['naga'], wet: true },
  lorethruin: { r: 9.5, back: 6.5, mobs: ['bear'] },
  vindicators: { r: 8.5, back: 6.0, mobs: ['lasher'] },
  // The places WoW names that had none (scripts/blender/lm_named.py, lm_named2.py; docs/landmark-census.md).
  garrison: { r: 9, back: 6, mobs: ['gnoll'] },
  stormgate: { r: 9, back: 6.5, mobs: [] },
  vineyard: { r: 8.5, back: 6, mobs: [] },
  ruintower: { r: 8.5, back: 6, mobs: [] },
  anvilmar: { r: 10, back: 7, mobs: [] },
  steelgrill: { r: 8, back: 6, mobs: [] },
  dunalgaz: { r: 10, back: 7, mobs: [] },
  algazstation: { r: 8.5, back: 6, mobs: [] },
  grimbatol: { r: 11, back: 7.5, mobs: [] },
  faolsrest: { r: 8, back: 5.5, mobs: [] },
  basilica: { r: 10, back: 7, mobs: ['crusader', 'inquisitor'] },
  janeiro: { r: 7.5, back: 5.5, mobs: [] },
  silverwing: { r: 8.5, back: 6, mobs: [] },
  thalassian: { r: 8, back: 5.5, mobs: [] },
  arcanepinnacle: { r: 8, back: 6, mobs: [] },
  baeldunkeep: { r: 8.5, back: 6, mobs: [] },
  ratchet: { r: 8.5, back: 6, mobs: [] },
  steamwheedle: { r: 8, back: 6, mobs: [] },
  frayisland: { r: 9, back: 6, mobs: [] },
  greatgate: { r: 10, back: 6, mobs: [] },
  mudsprocket: { r: 8.5, back: 6, mobs: [] },
  swarmpillar: { r: 8.5, back: 6, mobs: [] },
  valorsrest: { r: 8, back: 5.5, mobs: [] },
  pathofglory: { r: 10, back: 7, mobs: [] },
  atamal: { r: 8.5, back: 6, mobs: [] },
  oronok: { r: 8.5, back: 6, mobs: [] },
  surgeneedle: { r: 8, back: 6, mobs: [] },
  templeoflife: { r: 9, back: 6, mobs: [] },
  cathedral: { r: 11, back: 7.5, mobs: [] },
  // What the second look found (lm_named3.py, lm_named4.py).
  arkkoran: { r: 11, back: 7.5, mobs: ['murloc', 'tideseer'] },
  atalhakkar: { r: 10, back: 6, mobs: ['murloc', 'tideseer'], wet: true },
  blackfathom: { r: 9, back: 6, mobs: ['naga', 'satyr'], wet: true },
  internment: { r: 10, back: 7, mobs: ['bandit'] },
  farstriderlodge: { r: 10, back: 7.5, mobs: [] },
  dragonmawgate: { r: 11, back: 6, mobs: ['whelp', 'drake'] },
  southwind: { r: 9, back: 6, mobs: [] },
  irontree: { r: 10, back: 7, mobs: [] },
  kodorock: { r: 7, back: 4.5, mobs: [] },
  lariss: { r: 9.5, back: 6.5, mobs: [] },
  scarabdais: { r: 9, back: 6, mobs: [] },
  timbermaw: { r: 10, back: 7.5, mobs: ['furbolg', 'furbolgshaman', 'deadfurbolg'] },
  ventureco: { r: 9, back: 6, mobs: ['goblin', 'goblincaster', 'shredder', 'hobgoblin'] },
  stratgate: { r: 10, back: 7, mobs: ['ghoul', 'zombie', 'banshee'] },
  ravencrest: { r: 10, back: 6.5, mobs: ['naga', 'satyr'] },
  maultower: { r: 8.5, back: 5.5, mobs: [] },
  bearpost: { r: 9, back: 6, mobs: [] },
  vordheart: { r: 9.5, back: 7.5, mobs: [] },
  speartower: { r: 8, back: 5.5, mobs: [] },
  ivald: { r: 10, back: 7, mobs: [] },
  scarlettower: { r: 9.5, back: 6.5, mobs: [] },
  crimsoncathedral: { r: 11, back: 8, mobs: [] },
  kulgalar: { r: 11, back: 8.5, mobs: [] },
  titanbridge: { r: 10, back: 6, mobs: [] },
  zimidol: { r: 9, back: 6, mobs: [] },
  nozronn: { r: 9, back: 7, mobs: [] },
  fleshwerks: { r: 9.5, back: 7, mobs: ['ironguard', 'firebinder', 'golem', 'golemling'] },
  // What the third look found, parts of bigger places (lm_named5.py).
  forlorn: { r: 9.5, back: 6.5, mobs: ['skelmage', 'brute', 'minion'] },
  arathor: { r: 9.5, back: 6.5, mobs: [] },
  swampmanor: { r: 9.5, back: 6.5, mobs: [] },
  fordragon: { r: 9.5, back: 6, mobs: [] },
  westguardinn: { r: 9, back: 6, mobs: [] },
  transitus: { r: 10.5, back: 7.5, mobs: [] },
  reliquary: { r: 10.5, back: 7, mobs: [] },
  mamcrater: { r: 10.5, back: 7.5, mobs: [] },
  waygate: { r: 8.5, back: 5.5, mobs: [] },
  fjordlift: { r: 9.5, back: 6.5, mobs: [] },
  ancientlift: { r: 10.5, back: 6.5, mobs: [] },
  draenethyst: { r: 8.5, back: 6, mobs: [] },
  farshiremine: { r: 8.5, back: 6, mobs: [] },
  honormine: { r: 8.5, back: 6, mobs: [] },
  thrallmine: { r: 8.5, back: 6, mobs: [] },
  frozenmine: { r: 8.5, back: 5.5, mobs: [] },
  forlornmine: { r: 8.5, back: 6, mobs: [] },
  underlight: { r: 9, back: 6.5, mobs: [] },
  halfshell: { r: 11, back: 7.5, mobs: [] },
  balargarde: { r: 11, back: 8, mobs: [] },
  battlescar: { r: 10, back: 7, mobs: [] },
  voldrune: { r: 9.5, back: 6.5, mobs: [] },
  slagwatch: { r: 9, back: 6, mobs: [] },
  netherwingmine: { r: 10, back: 7, mobs: [] },
  shaftzeon: { r: 9.5, back: 6.5, mobs: [] },
  ancestorhall: { r: 10, back: 7, mobs: [] },
  fangpit: { r: 10.5, back: 7.5, mobs: [] },
  // The settlements passed over (lm_skipped.py): whole small places, so they need their ground.
  outpost: { r: 8, back: 6, mobs: [] }, // (a lone building, a camp or a cave: each its own, laid out in villages.ts)
  alcaz: { r: 15, back: 10.5, mobs: [] },
  ravenholdt: { r: 13.5, back: 9.4, mobs: [] },
  blackhoof: { r: 15, back: 10.5, mobs: [] },
  hatchethills: { r: 15, back: 10.5, mobs: [] },
  barrierhills: { r: 15, back: 10.5, mobs: [] },
  mosswalker: { r: 15, back: 10.5, mobs: [] },
  palea: { r: 15, back: 10.5, mobs: [] },
  bloodmaulcamp: { r: 15, back: 10.5, mobs: [] },
  bouldermok: { r: 13.5, back: 9.4, mobs: [] },
  veilvekh: { r: 15, back: 10.5, mobs: [] },
  veillithic: { r: 15, back: 10.5, mobs: [] },
  veilreskk: { r: 13, back: 9.1, mobs: [] },
  wyrmskull: { r: 15, back: 10.5, mobs: [] },
  mightstone: { r: 15, back: 10.5, mobs: [] },
  skethcamp: { r: 13.5, back: 9.4, mobs: [] },
  skethwreck: { r: 14, back: 9.8, mobs: [] },
  westwind: { r: 12.5, back: 8.8, mobs: [] },
  ivar: { r: 12, back: 8.4, mobs: [] },
  valgan: { r: 11.5, back: 8, mobs: [] },
  bohamu: { r: 14, back: 9.8, mobs: [] },
  magharground: { r: 13, back: 9.1, mobs: [] },
  drakagal: { r: 13, back: 9.1, mobs: [] },
  jinthakalar: { r: 14.5, back: 10.1, mobs: [] },
  purgation: { r: 12.5, back: 8.8, mobs: [] },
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
 *  them be (the fallow cells keep the farmland's own: `WILD_FARM`, `plains_farm` cover). None of it on the roads or
 *  their verges. A random stream of its own. */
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
    // (Nothing on a road or the verge beside it, which the road as drawn spills over: Steve, 2026-12-27, "there's fields on the main path".)
    if ([-1, 0, 1].some(i => [-1, 0, 1].some(j => cave.road?.has(key(cx + i, cz + j))))) continue;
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
/** How much ground a landmark keeps clear round it (m): a village laid out house by house (villages.ts), by whose zone and which of its kind there. */
export const markRadius = (k: MarkKind, zone = '', nth = 0): number => VILLAGE_AT[`${zone}/${k}/${nth}`]?.r ?? MARK[k as OwnMark]?.r ?? DG_MODEL[k].r + 0.8;
/** A landmark's name, as it's spoken of (a dungeon's set piece: its place's). */
export const markName = (k: MarkKind): string => MARK_NAMES[k as OwnMark] ?? Object.values(MAPS).flatMap(m => m.marks).find(m => m[1] === k)?.[0] ?? 'the landmark';

/** The landmarks rebuilt from WoW's pictures (Steve 2026-12-24), by what they are and whose zone they're in: the model drawn for each
 *  (a list goes to the zone's own in turn, '' keeps the landmark's first model; `all` is any zone not named). Models:
 *  scripts/blender/lm_human.py. */
const DRESSED: Partial<Record<MarkKind, Record<string, string | string[]>>> = {
  tower: { all: 'lm_watchtower' },
  watchpost: { dunmorogh: 'lm_coldridge_gate', redridge: 'lm_watchtower', epl: 'lm_watchtower', blastedlands: 'lm_watchtower', dustwallow: 'lm_watchtower', howlingfjord: 'lm_watchtower', grizzly: 'lm_watchtower', icecrown: 'lm_argent_pavilion' },
  magetower: { all: 'lm_azora', redridge: 'lm_ilgalar' }, cursedtower: { darkshore: 'lm_ilgalar' },
  lakekeep: { all: 'lm_stonewatch' }, seafort: { all: 'lm_tiragarde', howlingfjord: 'lm_stonewatch' }, islekeep: { all: 'lm_fenris_keep' },
  highkeep: { all: 'lm_stromgarde' }, ruinkeep: { hillsbrad: 'lm_stromgarde' }, crusade: { all: 'lm_hearthglen' },
  minehead: { plains: 'lm_mine_house', haunted: 'lm_mine_house_brown', westfall: 'lm_mine_house', hillsbrad: 'lm_mine_house_brown', silverpine: 'lm_mine_house_brown', lochmodan: 'lm_mine_house_brown', tirisfal: 'lm_mine_house_brown', howlingfjord: 'lm_mine_house', dragonblight: 'lm_mine_house' },
  lighthouse: { westfall: 'lm_westfall_light' }, violetdome: { alterac: 'lm_dalaran_dome', crystalsong: 'lm_dalaran_dome' },
  mill: { plains: 'lm_sawmill', redridge: 'lm_sawmill_red', hillsbrad: 'lm_pyrewood' }, loggingcamp: { plague: 'lm_sawmill_brown', grizzly: 'lm_sawmill_brown', epl: 'lm_sawmill_brown' },
  farmstead: { plains: 'lm_pumpkin_farm', westfall: ['lm_thatch_farm', 'lm_old_farm'], arathi: 'lm_red_farm', hillsbrad: 'lm_red_farm', borean: 'lm_red_farm', tirisfal: 'lm_grey_farm', plague: 'lm_grey_farm', zuldrak: 'lm_loa_spire' },
  homestead: { westfall: 'lm_old_farm', dustwallow: 'lm_grey_farm', haunted: 'lm_grey_farm', arathi: 'lm_red_farm' },
  barn: { all: 'lm_grey_farm', westfall: 'lm_old_farm', arathi: 'lm_red_farm', dunmorogh: '' },
  burntvillage: { westfall: 'lm_moonbrook', alterac: 'lm_pyrewood', silverpine: 'lm_pyrewood', epl: 'lm_pyrewood' }, towngate: { plague: 'lm_pyrewood' },
  stones: { all: 'lm_remembrance', desert: '' },
  // The night elves' (lm_elven.py): a list runs in the order of the zone's marks, '' keeping the old tree.
  moontree: { teldrassil: 'lm_raynewood', moonwood: ['', '', 'lm_raynewood'] }, moonwell: { all: 'lm_grove_well' }, corruptwell: { all: 'lm_tainted_well' },
  sentineltower: { all: 'lm_sentinel_post', epl: 'lm_quel_lodge', hinterlands: 'lm_quel_lodge', dustwallow: 'lm_watchtower' },
  elflodge: { all: 'lm_elven_hall' }, barrow: { all: 'lm_barrow_den', thousandneedles: '', howlingfjord: '' }, dreamgate: { all: 'lm_dream_portal' },
  starfallruins: { all: 'lm_marble_ruins', darkshore: ['lm_marble_ruins', 'lm_fallen_columns'], felwood: 'lm_fallen_columns', desolace: 'lm_fallen_columns' },
  searuins: { all: 'lm_fallen_columns', cove: 'lm_eldarath_temple', moonwood: 'lm_marble_ruins' }, greatruin: { grizzly: 'lm_loa_spire', forest: 'lm_dire_gate' }, glaive: { all: 'lm_masters_glaive' },
  furbolgden: { all: 'lm_furbolg_logs' },
  // The trolls', orcs', ogres' and tauren's (lm_horde.py), the dwarves' and gnomes' (lm_dwarven.py).
  trollaltar: { all: 'lm_altar_zul', desert: 'lm_altar_sand' }, trollterrace: { all: 'lm_troll_terrace' }, ziggurat: { all: 'lm_troll_faces', grizzly: '' }, zulgurub: { all: 'lm_zulgurub_gate' },
  trollruin: { hinterlands: 'lm_troll_faces', jungle: ['lm_troll_faces', 'lm_troll_terrace'] }, trollcamp: { all: 'lm_troll_huts' }, icetrolls: { all: 'lm_frostmane' },
  warcamp: { all: 'lm_orc_camp', wetlands: 'lm_tusk_camp', barrens: 'lm_tusk_camp', blastedlands: 'lm_ogre_mound', dustwallow: 'lm_ogre_mound' }, orchold: { all: 'lm_orc_stronghold', zuldrak: '' }, blackrock: { all: 'lm_blackrock_keep' },
  zeppelin: { jungle: 'lm_gromgol' }, ogrecamp: { all: 'lm_ogre_mound' }, hidehut: { desolace: 'lm_tusk_hut' }, taurencamp: { all: 'lm_taurajo' }, centaurcamp: { all: 'lm_centaur_yurts' },
  dwarfgate: { all: 'lm_dun_garok', badlands: 'lm_angor_fortress', searinggorge: 'lm_angor_fortress' }, forge: { badlands: 'lm_angor_fortress', grizzly: 'lm_dun_garok', stormpeaks: 'lm_nidavelir' },
  tunnelgate: { dunmorogh: 'lm_coldridge_gate', lochmodan: 'lm_coldridge_gate', stormpeaks: 'lm_dun_snow' }, gnomeregan: { all: 'lm_gnomeregan' }, cabin: { dunmorogh: ['', 'lm_dwarf_lodge'] },
  // The haunted and ruined (lm_fallen.py).
  windmill: { all: 'lm_agamand_mill', westfall: 'lm_jansen_mill' }, manor: { all: 'lm_mistmantle', tirisfal: 'lm_coldhearth' }, mausoleum: { haunted: 'lm_tranquil_chapel' }, graveyard: { haunted: 'lm_raven_cemetery', tirisfal: 'lm_deathknell', plague: 'lm_raven_cemetery', deadwind: 'lm_raven_cemetery' },
  burntinn: { all: 'lm_shady_rest', haunted: 'lm_raven_hill' }, orchard: { all: 'lm_rotten_farm' }, magetown: { all: 'lm_ambermill' }, snowruins: { all: 'lm_alterac_ruins' }, darkkeep: { all: 'lm_shadowfang' }, darkspire: { dragonblight: 'lm_pt_gothtower', deadwind: 'lm_karazhan' },
  greymane: { all: 'lm_greymane_gate' }, longwall: { arathi: 'lm_thoradin_wall' }, necropolis: { all: 'lm_necropolis_float', epl: 'lm_plague_arch' }, stonecircle: { all: 'lm_binding_circle' },
  digsite: { all: 'lm_whelgar_dig', lochmodan: 'lm_ironband_dig', darkshore: 'lm_ironband_dig', dunmorogh: '', borean: '', howlingfjord: '', sholazar: '', icecrown: '' },
  // The wild places and camps (lm_wild.py, lm_wild2.py).
  brambleden: { all: 'lm_quilboar_thorns' }, thornmaw: { all: 'lm_razorfen' }, roost: { all: 'lm_harpy_roost', darkshore: 'lm_harpy_roost_grey', cove: 'lm_harpy_roost_grey', canyons: 'lm_harpy_roost_grey', forest: 'lm_harpy_roost_grey' }, raptornest: { all: 'lm_raptor_den' },
  hive: { all: 'lm_silithid_hive', sholazar: '' }, twilightcamp: { all: 'lm_twilight_tents' }, hotsprings: { all: 'lm_geyser', snow: 'lm_geyser_ice', borean: 'lm_geyser_ice' }, banditcamp: { plains: 'lm_river_dock', jungle: 'lm_kurzen_camp' },
  piratelanding: { all: 'lm_pirate_ship' }, racetrack: { all: 'lm_raceway' }, shadowhold: { felwood: 'lm_jaedenar', barrens: 'lm_dreadmist', icecrown: 'lm_shadow_vault' }, jadesprings: { all: 'lm_jadefire_ruin' }, caravan: { deadwind: 'lm_wayside_camp', grizzly: 'lm_wayside_camp' }, idolhead: { all: 'lm_ballal_ring' },
  mountaingate: { all: 'lm_ironforge_gate' }, huntcamp: { jungle: 'lm_nesingwary_camp', sholazar: 'lm_nesingwary_camp', nagrand: 'lm_nesingwary_camp' }, koboldcamp: { plains: 'lm_jasper_mine', redridge: 'lm_jasper_mine', westfall: 'lm_jasper_mine' }, shrooms: { epl: 'lm_fungal_vale' }, plaguecamp: { epl: 'lm_noxious_glade' },
  stilthut: { swamp: 'lm_bog_camp' }, wreck: { dustwallow: 'lm_zeppelin_wreck', jungle: 'lm_bloodsail_beach' }, ruins: { forest: 'lm_isildien_ruin' }, yeticave: { all: 'lm_yeti_cave', dunmorogh: 'lm_grizzled_den', forest: 'lm_yeti_cave_bare', crater: 'lm_yeti_cave_bare' }, cauldron: { plague: 'lm_plague_stead', epl: 'lm_plague_stead' },
  earthgate: { all: 'lm_maraudon_giant' }, thunderbluff: { all: 'lm_thunder_bluff' }, orgrimmar: { all: 'lm_orgrimmar_gate' },
  // Outland's (lm_draenor.py, lm_draenor2.py).
  draeneiruin: { all: 'lm_draenei_broken', zangarmarsh: 'lm_twin_spire' }, draeneitemple: { all: 'lm_telhamat', zangarmarsh: ['lm_telredor', 'lm_telhamat'] }, draeneitomb: { all: 'lm_light_tomb' }, auchindoun: { all: 'lm_auchindoun_ring' }, halaa: { all: 'lm_halaa_mesa' }, shattrath: { all: 'lm_shattrath_city' },
  arakkoavillage: { all: 'lm_arakkoa_veil' }, terokkrest: { all: 'lm_terokk_circle' }, greatoaks: { all: 'lm_raven_trees' }, brokenhuts: { all: 'lm_broken_hamlet' }, nagatemple: { all: 'lm_naga_shrines' }, coilfang: { all: 'lm_coilfang_intake' }, coilpump: { all: 'lm_naga_pump' }, sporeggar: { all: 'lm_sporeggar_huts' },
  greatshrooms: { all: 'lm_marsh_giants' }, deadshrooms: { all: 'lm_mire_giants' }, spawnglen: { all: 'lm_spawn_pods' }, shroomcave: { all: 'lm_funggor_cave' }, ogrehall: { all: 'lm_bladespire_hold', zangarmarsh: 'lm_ogre_domes', nagrand: 'lm_ogre_domes' }, gruullair: { all: 'lm_gruul_maw' }, bladespires: { all: 'lm_blade_thorns' },
  bloodring: { all: 'lm_blood_fence' }, ringoftrials: { all: 'lm_trial_ring' }, blacktemple: { all: 'lm_dark_temple' }, hellfirecitadel: { all: 'lm_hellfire_hold' }, felorchold: { all: 'lm_zethgor' }, felorctower: { all: 'lm_fel_bastion' }, forgecamp: { all: 'lm_legion_forge', shadowmoon: ['lm_legion_hold', 'lm_legion_forge'] }, felthrone: { all: 'lm_kiljaeden_seat' },
  felpool: { all: 'lm_aggonar_bones', shadowmoon: 'lm_fel_pits' }, fallenreaver: { all: 'lm_reaver_wreck' }, handofguldan: { all: 'lm_guldan_peak' }, altardamnation: { all: 'lm_damned_altar' }, felforge: { all: 'lm_deathforge_rift' }, maghar: { all: 'lm_maghar_halls', nagrand: 'lm_garadar' }, spikepost: { all: 'lm_bone_village' }, manakeep: { all: 'lm_kilsorrow_keep' },
  elftower: { all: 'lm_falcon_tower', terokkar: 'lm_firewing_tower' }, manaforge: { all: 'lm_nether_forge' }, tempestkeep: { all: 'lm_tempest_ship' }, ecodome: { all: 'lm_ecodome_garden' }, stormspire: { all: 'lm_storm_spire' }, etherealcamp: { all: 'lm_ethereal_landing' }, goblinfort: { all: 'lm_cosmowrench' }, gyrobridge: { all: 'lm_gyro_span' },
  kirinvar: { all: 'lm_kirinvar_tower' }, minetent: { all: 'lm_nether_mine' }, apexis: { all: 'lm_crystal_spine', bladesedge: ['lm_ogrila', 'lm_crystal_spine'] }, redcrystal: { all: 'lm_fallen_shard' }, oshugun: { all: 'lm_oshugun_peak' }, ancestors: { all: 'lm_ancestor_stones' }, elementthrone: { all: 'lm_element_rock' }, floatkeep: { all: 'lm_shatter_keep' }, voidrift: { all: 'lm_void_ridge' },
  // Northrend's (lm_northrend.py, lm_northrend2.py).
  nexus: { all: 'lm_nexus_column' }, utgarde: { all: 'lm_utgarde_horns' }, wyrmrest: { all: 'lm_wyrmrest_tower' }, naxxramas: { all: 'lm_naxx_pyramid' }, ulduar: { all: 'lm_ulduar_city' }, icecrown: { all: 'lm_icecrown_crown' }, drakaltar: { all: 'lm_loa_spire' }, gundrak: { all: 'lm_gundrak_pagodas' }, warsonghold: { all: 'lm_warsong_keep' },
  crystaltree: { all: ['lm_crystal_grove', 'lm_azure_front'] }, greattree: { all: 'lm_emerald_shrine', crystalsong: 'lm_crystalsong_oak' }, rubyshrine: { all: 'lm_ruby_tree' }, azureshrine: { all: 'lm_azure_rift' }, hourglass: { dragonblight: 'lm_bronze_hourglass' }, ashpillar: { dragonblight: 'lm_obsidian_lake' }, dragon: { dragonblight: 'lm_galakrond_bones', icecrown: 'lm_sindragosa_pit' },
  pillarglimmer: { all: 'lm_glimmer_rock' }, pillarsun: { all: 'lm_sun_rock' }, pillarmoss: { all: 'lm_moss_rock' }, pillarsky: { all: 'lm_sky_rock' }, lifeblood: { all: 'lm_lifeblood_cleft' }, gorlochut: { all: 'lm_gorloc_leaves' }, wolvarcamp: { all: 'lm_wolvar_domes' }, grizzlemaw: { all: 'lm_grizzlemaw_stump' }, loglodge: { all: 'lm_log_towers' }, beastshrine: { all: ['lm_log_ring', 'lm_hollow_logs'] },
  scourgewall: { all: 'lm_saronite_wall' }, wrathgate: { all: 'lm_angrathar' }, scourgespire: { borean: 'lm_enkilah_wall' }, spidernest: { dragonblight: 'lm_nerubian_spires', stormpeaks: 'lm_nerubian_spires' }, icespire: { borean: 'lm_coldarra_arch', dragonblight: 'lm_crystal_vice' }, vrykulred: { all: 'lm_vrykul_skorn', icecrown: 'lm_vrykul_snow' }, vrykulblue: { all: 'lm_vrykul_snow' }, greatlift: { howlingfjord: 'lm_vrykul_lift' },
  titantemple: { all: 'lm_titan_colonnade' }, makerhall: { all: 'lm_maker_rotunda', wintergrasp: 'lm_winter_fortress' }, makerengine: { all: 'lm_engine_shaft' }, wgtower: { all: 'lm_winter_tower' }, siegeshop: { all: 'lm_goblin_works' }, tuskarrcamp: { all: 'lm_tuskarr_shore' }, taunkacamp: { all: 'lm_taunka_lodges' }, niffelem: { all: 'lm_niffelem_shards' }, icebattle: { all: 'lm_frozen_war' },
  quelspire: { all: ['lm_windrunner_spire', 'lm_sunreaver_spire'] }, gnomedrill: { borean: 'lm_pump_deck' }, gnomewreck: { borean: 'lm_fizzcrank_strip', bladesedge: 'lm_toshley' }, arena: { zuldrak: 'lm_anguish_ring', icecrown: 'lm_argent_pavilion' }, colossi: { howlingfjord: 'lm_giant_stones', grizzly: 'lm_giant_stones' },
  // The blood elves' and the draenei's zones' (lm_eversong.py, lm_ghostlands.py, lm_azuremyst.py, lm_bloodmyst.py): every place its own model.
  acherus: { all: 'lm_acherus' }, havenmine: { all: 'lm_havenmine' }, havenmill: { all: 'lm_havenmill' }, havenstables: { all: 'lm_havenstables' }, havenfarms: { all: 'lm_havenfarms' }, lighttower: { all: 'lm_lighttower' }, lightspoint: { all: 'lm_lightspoint' }, remembrancecrypt: { all: 'lm_remembrancecrypt' }, avalongate: { all: 'lm_avalongate' }, avalonforge: { all: 'lm_avalonforge' }, avalonhall: { all: 'lm_avalonhall' }, scarlettavern: { all: 'lm_scarlettavern' }, scarlethold: { all: 'lm_scarlethold' }, avalonorchard: { all: 'lm_avalonorchard' }, crimsonchapel: { all: 'lm_crimsonchapel' }, scarletoverlook: { all: 'lm_scarletoverlook' }, kingsharbor: { all: 'lm_kingsharbor' },
  sunspire: { all: 'lm_sunspire' }, dathremar: { all: 'lm_dathremar' }, falthrien: { all: 'lm_falthrien' }, silvermoonruin: { all: 'lm_silvermoonruin' }, sunsail: { all: 'lm_sunsail' }, saltheril: { all: 'lm_saltheril' }, scorchedgrove: { all: 'lm_scorchedgrove' }, livingwood: { all: 'lm_livingwood' }, duskwither: { all: 'lm_duskwither' }, livery: { all: 'lm_livery' }, elrendarbridge: { all: 'lm_elrendarbridge' }, dawnstar: { all: 'lm_dawnstar' }, windrunner: { all: 'lm_windrunner' }, andilien: { all: 'lm_andilien' }, deatholme: { all: 'lm_deatholme' }, thalassiangate: { all: 'lm_thalassiangate' }, amanigate: { all: 'lm_amanigate' }, amanitomb: { all: 'lm_amanitomb' }, tribulations: { all: 'lm_tribulations' }, exodarhull: { all: 'lm_exodarhull' }, odesyus: { all: 'lm_odesyus' }, emberglade: { all: 'lm_emberglade' }, crashsite: { all: 'lm_crashsite' }, ammenfields: { all: 'lm_ammenfields' }, elfscouts: { all: 'lm_elfscouts' }, geezle: { all: 'lm_geezle' }, tidecave: { all: 'lm_tidecave' }, silvermyst: { all: 'lm_silvermyst' }, valaar: { all: 'lm_valaar' }, kessel: { all: 'lm_kessel' }, warppiston: { all: 'lm_warppiston' }, vectorcoil: { all: 'lm_vectorcoil' }, cryocore: { all: 'lm_cryocore' }, amberweb: { all: 'lm_amberweb' }, wyrmscar: { all: 'lm_wyrmscar' }, bloodcurse: { all: 'lm_bloodcurse' }, lorethruin: { all: 'lm_lorethruin' }, vindicators: { all: 'lm_vindicators' },
  bloodsanctum: { eversong: ['lm_bloodsanctum_north', 'lm_bloodsanctum_west', 'lm_bloodsanctum_east'], ghostlands: ['lm_bloodsanctum_moon', 'lm_bloodsanctum_sun'] }, elfvillage: { eversong: 'lm_fairbreeze', ghostlands: ['lm_goldenmist', 'lm_suncrown', 'lm_windrunnervillage'] },
  runestone: { eversong: ['lm_runestone_shandor', 'lm_runestone_falithas'], ghostlands: ['lm_runestone_antelas', 'lm_runestone_anowyn'] }, amanivillage: { eversong: ['lm_zebwatha', 'lm_torwatha'], ghostlands: ['lm_zebnowa', 'lm_zebsora'] },
  farstriders: { eversong: 'lm_farstriders', ghostlands: 'lm_farstriders_enclave' }, scourgetomb: { all: ['lm_scourgetomb_bleeding', 'lm_scourgetomb_howling'] }, nightcamp: { all: ['lm_nightcamp_andaroth', 'lm_nightcamp_shalandis'] },
  murlochuts: { borean: 'lm_murlochuts_silting', eversong: 'lm_murlochuts_golden', azuremyst: ['lm_murlochuts_silting', 'lm_murlochuts_fairbridge'], bloodmyst: 'lm_murlochuts_blacksilt' }, furbolgvillage: { azuremyst: ['lm_bristlelimb_village', 'lm_stillpine'], bloodmyst: 'lm_bristlelimb_enclave' },
  owlkinden: { azuremyst: 'lm_owlkinden_nestlewood', bloodmyst: 'lm_owlkinden_ragefeather' }, wrathscale: { azuremyst: 'lm_wrathscale_point', bloodmyst: 'lm_wrathscale_lair' }, podwreck: { all: ['lm_podwreck_menagerie', 'lm_podwreck_cluster'] }, satyrhold: { all: ['lm_satyrhold_nazzivian', 'lm_satyrhold_axxarien'] },
  // The places WoW names that had none (lm_named.py, lm_named2.py).
  garrison: { all: 'lm_pl_garrison' }, stormgate: { all: 'lm_pl_stormgate' }, vineyard: { all: 'lm_pl_vineyard' }, ruintower: { all: 'lm_pl_beggars', epl: 'lm_pl_plaguetower' }, anvilmar: { all: 'lm_pl_anvilmar' }, steelgrill: { all: 'lm_pl_steelgrill' }, dunalgaz: { all: 'lm_pl_dunalgaz' }, algazstation: { all: 'lm_pl_algaz' }, grimbatol: { all: 'lm_pl_grimbatol' }, faolsrest: { all: 'lm_pl_faolsrest' }, basilica: { all: 'lm_pl_basilica' }, janeiro: { all: 'lm_pl_janeiro' }, silverwing: { all: 'lm_pl_silverwing' }, thalassian: { all: 'lm_pl_thalassian' }, arcanepinnacle: { all: 'lm_pl_arcane' }, baeldunkeep: { all: 'lm_pl_baeldun' }, ratchet: { all: 'lm_pl_ratchet' }, steamwheedle: { all: 'lm_pl_steamwheedle' }, frayisland: { all: 'lm_pl_fray' }, greatgate: { all: 'lm_pl_greatgate' }, mudsprocket: { all: 'lm_pl_mudsprocket' }, swarmpillar: { all: 'lm_pl_swarm' }, valorsrest: { all: 'lm_pl_valorsrest' }, pathofglory: { all: 'lm_pl_glory' }, atamal: { all: 'lm_pl_atamal' }, oronok: { all: 'lm_pl_oronok' }, surgeneedle: { all: 'lm_pl_surge' }, templeoflife: { all: 'lm_pl_templelife' }, cathedral: { all: 'lm_pl_cathedral' },
  // What the second look found (lm_named3.py, lm_named4.py).
  arkkoran: { all: 'lm_pl_arkkoran' }, atalhakkar: { all: 'lm_pl_hakkar' }, blackfathom: { all: 'lm_pl_blackfathom' }, internment: { all: 'lm_pl_internment' }, farstriderlodge: { all: 'lm_pl_farstrider' }, dragonmawgate: { all: 'lm_pl_dragonmaw' }, southwind: { all: 'lm_pl_southwind' }, irontree: { all: 'lm_pl_irontree' }, kodorock: { all: 'lm_pl_kodorock' }, lariss: { all: 'lm_pl_lariss' }, scarabdais: { all: 'lm_pl_scarabdais' }, timbermaw: { all: 'lm_pl_timbermaw' }, ventureco: { all: 'lm_pl_ventureco' }, stratgate: { all: 'lm_pl_stratholme' }, ravencrest: { all: 'lm_pl_ravencrest' }, maultower: { all: 'lm_pl_maultower' }, bearpost: { all: 'lm_pl_bearpost' }, vordheart: { all: 'lm_pl_vordheart' }, speartower: { all: 'lm_pl_speartower' }, ivald: { all: 'lm_pl_ivald' }, scarlettower: { all: 'lm_pl_scarlettower' }, crimsoncathedral: { all: 'lm_pl_crimson' }, kulgalar: { all: 'lm_pl_kulgalar' }, titanbridge: { all: 'lm_pl_titanbridge' }, zimidol: { all: 'lm_pl_idolhead' }, nozronn: { all: 'lm_pl_nozronn' }, fleshwerks: { all: 'lm_pl_fleshwerks' }, chapel: { howlingfjord: 'lm_pt_gothinn' },
  // The lifts and mines passed over as repeats (lm_wayside.py).
  fjordlift: { all: 'lm_pl_fjordlift' }, ancientlift: { all: 'lm_pl_ancientlift' }, draenethyst: { all: 'lm_pl_draenethyst' }, farshiremine: { all: 'lm_pl_farshiremine' }, honormine: { all: 'lm_pl_honormine' }, thrallmine: { all: 'lm_pl_thrallmine' }, frozenmine: { all: 'lm_pl_frozenmine' }, forlornmine: { all: 'lm_pl_forlornmine' }, underlight: { all: 'lm_pl_underlight' },
  // What the third look found, parts of bigger places (lm_named5.py).
  forlorn: { all: 'lm_pl_forlorn' }, arathor: { all: 'lm_pl_arathor' }, swampmanor: { all: 'lm_pl_swampmanor' }, fordragon: { all: 'lm_pl_fordragon' }, westguardinn: { all: 'lm_pl_westguardinn' }, transitus: { all: 'lm_pl_transitus' }, reliquary: { all: 'lm_pl_reliquary' }, mamcrater: { all: 'lm_pl_mamcrater' }, waygate: { all: 'lm_pl_waygate' }, halfshell: { all: 'lm_pl_halfshell' }, balargarde: { all: 'lm_pl_balargarde' }, battlescar: { all: 'lm_pl_battlescar' }, voldrune: { all: 'lm_pl_voldrune' }, slagwatch: { all: 'lm_pl_slagwatch' }, netherwingmine: { all: 'lm_pl_netherwingmine' }, shaftzeon: { all: 'lm_pl_shaftzeon' }, ancestorhall: { all: 'lm_pl_ancestors' }, fangpit: { all: 'lm_pl_fangpit' },
  // The settlements passed over (lm_skipped.py).
  alcaz: { all: 'lm_pl_alcaz' }, ravenholdt: { all: 'lm_pl_ravenholdt' }, blackhoof: { all: 'lm_pl_blackhoof' }, hatchethills: { all: 'lm_pl_hatchethills' }, barrierhills: { all: 'lm_pl_barrierhills' }, mosswalker: { all: 'lm_pl_mosswalker' }, palea: { all: 'lm_pl_palea' }, bloodmaulcamp: { all: 'lm_pl_bloodmaulcamp' }, bouldermok: { all: 'lm_pl_bouldermok' }, veilvekh: { all: 'lm_pl_veilvekh' }, veillithic: { all: 'lm_pl_veillithic' }, veilreskk: { all: 'lm_pl_veilreskk' }, wyrmskull: { all: 'lm_pl_wyrmskull' }, mightstone: { all: 'lm_pl_mightstone' }, skethcamp: { all: 'lm_pl_skethcamp' }, skethwreck: { all: 'lm_pl_skethwreck' }, westwind: { all: 'lm_pl_westwind' }, ivar: { all: 'lm_pl_ivar' }, valgan: { all: 'lm_pl_valgan' }, bohamu: { all: 'lm_pl_bohamu' }, magharground: { all: 'lm_pl_magharground' }, drakagal: { all: 'lm_pl_drakagal' }, jinthakalar: { all: 'lm_pl_jinthakalar' }, purgation: { all: 'lm_pl_purgation' },
};
/** What the look at every older one found (Steve 2026-12-27; lm_older.py): places whose shared model wasn't what WoW has there. */
const OLDER: [MarkKind, Record<string, string | string[]>][] = [
  ['necropolis', { borean: ['lm_od_talramas', 'lm_necropolis_float'], epl: 'lm_fungal_vale' }], ['plaguecamp', { borean: 'lm_od_deathsstand' }], ['frozenlake', { dunmorogh: 'lm_od_helmsbed' }], ['crystals', { jungle: 'lm_od_crystalvein' }], ['minehead', { dunmorogh: 'lm_od_golbolar' }],
  ['mangrove', { wetlands: 'lm_od_fentree' }], ['sunken', { wetlands: 'lm_od_fenpool' }], ['stilthut', { wetlands: ['lm_od_fenpool', ''] }], ['oozepit', { wetlands: 'lm_od_fenlog' }], ['shrooms', { crater: 'lm_od_fentree' }], ['bulwark', { all: 'lm_od_bulwark' }], ['wraithstones', { haunted: 'lm_od_brightwood', silverpine: 'lm_yeti_cave_bare' }],
  ['herotomb', { wetlands: 'lm_od_ironbeard' }], ['witchhut', { tirisfal: 'lm_od_stillwater' }], ['elfpool', { teldrassil: ['lm_od_elflake', ''], moonwood: 'lm_od_elflake', moonglade: 'lm_od_elflake', canyons: 'lm_od_stillwater' }], ['longwall', { icecrown: 'lm_od_brokenfront' }], ['cursedtower', { icecrown: 'lm_od_deathsrise' }],
  ['cauldron', { icecrown: 'lm_od_conflagration' }], ['waterhole', { barrens: 'lm_od_oasis' }], ['farmstead', { barrens: 'lm_od_orcfarm' }], ['ruinkeep', { hellfire: 'lm_od_expedition' }], ['barn', { dunmorogh: 'lm_od_amberstill' }], ['snowden', { snow: 'lm_od_frostsaber' }], ['towngate', { epl: 'lm_od_corins' }],
  ['scourgespire', { epl: 'lm_od_terrordale' }], ['chapel', { zuldrak: 'lm_od_lightsbreach' }], ['aerie', { hinterlands: 'lm_od_aeriepeak' }], ['trollruin', { grizzly: 'lm_troll_terrace' }], ['ziggurat', { grizzly: 'lm_gundrak_pagodas' }], ['orchold', { zuldrak: 'lm_troll_terrace' }], ['beastshrine', { all: 'lm_log_ring' }],
  ['corruptwell', { moonwood: 'lm_jadefire_ruin' }], ['greattotem', { canyons: 'lm_taurajo' }], ['barrow', { thousandneedles: 'lm_centaur_yurts' }], ['scarabgate', { desert: 'lm_silithid_hive' }], ['tunnelgate', { howlingfjord: 'lm_dig_site' }],
  ['digsite', { dunmorogh: 'lm_frostmane' }], ['icespire', { dunmorogh: 'lm_frostmane' }], ['stonecircle', { dunmorogh: 'lm_yeti_cave' }],
];
for (const [kind, own] of OLDER) DRESSED[kind] = { ...DRESSED[kind], ...own };
DRESSED.burntvillage!.teldrassil = 'lm_elven_hall_violet'; DRESSED.lighthouse!.cove = 'lm_eldara_tower';
/** The villages, by zone, kind and which of that kind. */
const VILLAGE_AT = Object.fromEntries(Object.entries(VILLAGES).map(([id, v]) => [v.at, { id, r: v.r }])) as Record<string, { id: string; r: number } | undefined>;
/** Which model of its own a landmark has in a zone, if any (`nth`: of its kind there; a kind with several takes them in turn). */
export const lookOf = (kind: MarkKind, zone: string, nth = 0): string | undefined => { const v = VILLAGE_AT[`${zone}/${kind}/${nth}`]; if (v) return `vg_${v.id}`; const own = DRESSED[kind]?.[zone] ?? DRESSED[kind]?.all; return (Array.isArray(own) ? own[nth % own.length] : own) || undefined; };
/** How far a rebuilt landmark turns from the camera (radians): toward its camp, but never so far that its front is lost. */
const FRONT_TURN = 0.6;
/** Those on a shared model with a plain back (a cliff, a slab), which is all that's seen from behind: they face the camera too. */
const BACKED = new Set<MarkKind>(['waterfall', 'dragoncave', 'watchers']);
/** A zone's landmarks, each where its map puts it, facing its camp: their pieces and their
 *  cleared ground, as `placeMarks` lays them. */
export function placeMarksAt(seed: number, anchors: { kind: MarkKind; x: number; z: number; rot: number }[], cells: Map<string, Prop[]>, clear: Set<string>, square = false, zone = ''): Mark[] {
  let s = (seed ^ 0x2c1b3c6d) >>> 0;
  const r = () => { let v: number; [v, s] = rand(s); return v; };
  const key = (cx: number, cz: number) => `${cx},${cz}`;
  const seen: Partial<Record<MarkKind, number>> = {};
  return anchors.map(a => {
    const nth = seen[a.kind] ?? 0, look = lookOf(a.kind, zone, nth);
    seen[a.kind] = nth + 1;
    const R = markRadius(a.kind, zone, nth), m: Mark = { kind: a.kind, x: a.x, z: a.z, r: R, rot: look?.startsWith('vg_') ? 0 : square ? (isSet(a.kind) ? 0 : Math.round(a.rot / (Math.PI / 2)) * Math.PI / 2) : isSet(a.kind) ? Math.max(-SET_TURN, Math.min(SET_TURN, a.rot)) : turned(a.kind) ?? (look || BACKED.has(a.kind) ? Math.max(-FRONT_TURN, Math.min(FRONT_TURN, a.rot)) : a.rot), ...(look ? { look } : {}) };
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

export type Block = [number, number, number];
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
BUILT.lm_stromgarde = BUILT.lm_fenris_keep; BUILT.lm_dig_site = [[[0, -3, 2.0], [2.6, 0.6, 0.6], [-3.4, 2, 1.2], [-1.4, 3.2, 0.6]], [['sv_rock_e', 2.4], ['rb_stone_l', 0.9]]];
/** What grows round the ones whose solid parts are measured from their models (`SOLID`): by name, or leafy. */
const MARSH: [string, number][] = [['mw_mush', 3], ['mw_bush', 1.2]], CRAG: [string, number][] = [['f_rock_3_b', 1], ['f_rock_2_a', 0.9]];
const JUNGLE: [string, number][] = [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]], DRY: [string, number][] = [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]], SNOWY: [string, number][] = [['rb_stone_l', 0.9]];
const GOLDEN: [string, number][] = [['lm_fd_evergrass', 1.1], ['lm_frock_ever', 0.35]], EERIE: [string, number][] = [['lm_fd_ghostfern', 1.1], ['lm_frock_ghost', 0.35]], BURNT_EARTH: [string, number][] = [['hw_skull', HW], ['hw_bone_a', HW]];
const ROUND: Record<string, [string, number][]> = {
  lm_altar_sand: [['ds_cactus_4', 2], ['ds_grass_3', 2.4]], lm_zulgurub_gate: JUNGLE, lm_gromgol: JUNGLE, lm_frostmane: SNOWY, lm_dun_snow: SNOWY, lm_coldridge_gate: SNOWY, lm_gnomeregan: SNOWY, lm_toshley: CRAG, lm_dwarf_lodge: SNOWY,
  lm_taurajo: DRY, lm_centaur_yurts: DRY, lm_tusk_hut: DRY, lm_tusk_camp: DRY, lm_orc_camp: DRY, lm_orc_stronghold: DRY, lm_angor_fortress: DRY, lm_blackrock_keep: [['lm_obsidian_a', 0.8], ['lm_basalt', 0.7]],
  lm_alterac_ruins: SNOWY, lm_necropolis_float: [['hw_skull', HW], ['hw_bone_a', HW]], lm_agamand_mill: BARE, lm_mistmantle: BARE, lm_coldhearth: BARE, lm_tranquil_chapel: BARE, lm_raven_cemetery: BARE, lm_deathknell: BARE, lm_raven_hill: BARE, lm_shady_rest: BARE, lm_rotten_farm: BARE, lm_shadowfang: BARE, lm_karazhan: BARE, lm_plague_arch: BARE, lm_greymane_gate: BARE,
  lm_quilboar_thorns: DRY, lm_razorfen: DRY, lm_harpy_roost: DRY, lm_raptor_den: DRY, lm_dreadmist: DRY, lm_thunder_bluff: DRY, lm_orgrimmar_gate: DRY, lm_maraudon_giant: DRY, lm_silithid_hive: [['hw_skull', HW]], lm_twilight_tents: [['hw_skull', HW]], lm_raceway: [['sv_rock_e', 2]], lm_wayside_camp: BARE, lm_plague_stead: BARE, lm_fungal_vale: BARE, lm_noxious_glade: BARE, lm_zeppelin_wreck: BARE,
  lm_kurzen_camp: JUNGLE, lm_ballal_ring: JUNGLE, lm_nesingwary_camp: JUNGLE, lm_bloodsail_beach: JUNGLE, lm_geyser: [['lm_fern_low', 1.2], ['lm_tree_fern', 1.0]], lm_geyser_ice: SNOWY, lm_ironforge_gate: SNOWY, lm_yeti_cave: SNOWY, lm_grizzled_den: SNOWY, lm_pirate_ship: [['pk_rock_3', 1.6], ['lm_driftwood', 1]],
  lm_aggonar_bones: CRAG, lm_cosmowrench: CRAG, lm_blade_thorns: CRAG, lm_bladespire_hold: CRAG, lm_broken_hamlet: MARSH, lm_coilfang_intake: MARSH, lm_crystal_spine: CRAG, lm_damned_altar: CRAG, lm_dark_temple: CRAG, lm_deathforge_rift: CRAG, lm_draenei_broken: CRAG, lm_ecodome_garden: CRAG, lm_ethereal_landing: CRAG, lm_falcon_tower: CRAG, lm_fallen_shard: CRAG, lm_fel_bastion: CRAG, lm_fel_pits: CRAG, lm_funggor_cave: MARSH, lm_gruul_maw: CRAG, lm_guldan_peak: CRAG, lm_gyro_span: CRAG, lm_hellfire_hold: CRAG, lm_kiljaeden_seat: CRAG, lm_kirinvar_tower: CRAG, lm_legion_forge: CRAG, lm_legion_hold: CRAG, lm_marsh_giants: MARSH, lm_mire_giants: MARSH, lm_naga_pump: MARSH, lm_naga_shrines: MARSH, lm_nether_forge: CRAG, lm_nether_mine: CRAG, lm_ogrila: CRAG, lm_reaver_wreck: CRAG, lm_shatter_keep: CRAG, lm_spawn_pods: MARSH, lm_sporeggar_huts: MARSH, lm_storm_spire: CRAG, lm_telredor: MARSH, lm_tempest_ship: CRAG, lm_twin_spire: MARSH, lm_void_ridge: CRAG, lm_zethgor: CRAG,
  lm_angrathar: SNOWY, lm_anguish_ring: SNOWY, lm_argent_pavilion: SNOWY, lm_bronze_hourglass: CRAG, lm_coldarra_arch: SNOWY, lm_crystal_vice: SNOWY, lm_engine_shaft: CRAG, lm_enkilah_wall: SNOWY, lm_fizzcrank_strip: CRAG, lm_frozen_war: SNOWY, lm_galakrond_bones: SNOWY, lm_giant_stones: CRAG, lm_glimmer_rock: JUNGLE, lm_goblin_works: SNOWY, lm_gorloc_leaves: JUNGLE, lm_grizzlemaw_stump: SNOWY, lm_gundrak_pagodas: SNOWY, lm_hollow_logs: SNOWY, lm_icecrown_crown: SNOWY, lm_lifeblood_cleft: JUNGLE, lm_loa_spire: SNOWY, lm_log_ring: SNOWY, lm_maker_rotunda: SNOWY, lm_moss_rock: JUNGLE, lm_naxx_pyramid: SNOWY, lm_nexus_column: CRAG, lm_nidavelir: SNOWY, lm_niffelem_shards: SNOWY, lm_obsidian_lake: CRAG, lm_pump_deck: CRAG, lm_saronite_wall: SNOWY, lm_shadow_vault: SNOWY, lm_sindragosa_pit: SNOWY, lm_sky_rock: JUNGLE, lm_sun_rock: JUNGLE, lm_taunka_lodges: SNOWY, lm_titan_colonnade: SNOWY, lm_tuskarr_shore: SNOWY, lm_ulduar_city: SNOWY, lm_utgarde_horns: SNOWY, lm_vrykul_snow: SNOWY, lm_warsong_keep: CRAG, lm_winter_fortress: SNOWY, lm_winter_tower: SNOWY, lm_wolvar_domes: SNOWY, lm_wyrmrest_tower: SNOWY,
  lm_pl_beggars: BARE, lm_pl_plaguetower: BARE, lm_pl_faolsrest: BARE, lm_pl_basilica: BARE, lm_pl_anvilmar: SNOWY, lm_pl_steelgrill: SNOWY, lm_pl_templelife: SNOWY, lm_pl_cathedral: SNOWY, lm_pl_surge: SNOWY, lm_pl_janeiro: JUNGLE, lm_pl_baeldun: DRY, lm_pl_ratchet: DRY, lm_pl_steamwheedle: DRY, lm_pl_fray: DRY, lm_pl_greatgate: DRY, lm_pl_swarm: DRY, lm_pl_valorsrest: DRY, lm_pl_glory: CRAG, lm_pl_atamal: CRAG, lm_pl_oronok: CRAG, lm_pl_grimbatol: CRAG, lm_pl_dunalgaz: CRAG, lm_pl_arcane: CRAG, lm_pl_mudsprocket: MARSH, lm_pl_silverwing: ELVEN,
  lm_pl_arkkoran: ELVEN, lm_pl_hakkar: MARSH, lm_pl_blackfathom: ELVEN, lm_pl_internment: SNOWY, lm_pl_farstrider: CRAG, lm_pl_dragonmaw: CRAG, lm_pl_southwind: DRY, lm_pl_irontree: MARSH, lm_pl_kodorock: CRAG, lm_pl_lariss: ELVEN, lm_pl_scarabdais: DRY, lm_pl_timbermaw: CRAG, lm_pl_ventureco: JUNGLE, lm_pl_stratholme: BARE, lm_pl_ravencrest: ELVEN, lm_pl_maultower: CRAG, lm_pl_bearpost: CRAG, lm_pl_vordheart: CRAG, lm_pl_speartower: CRAG, lm_pl_ivald: CRAG, lm_pl_scarlettower: SNOWY, lm_pl_crimson: SNOWY, lm_pl_kulgalar: SNOWY, lm_pl_titanbridge: SNOWY, lm_pl_idolhead: SNOWY, lm_pl_nozronn: JUNGLE, lm_pl_fleshwerks: SNOWY, lm_pt_gothinn: CRAG, lm_pt_gothtower: SNOWY,
  lm_pl_fjordlift: CRAG, lm_pl_ancientlift: CRAG, lm_pl_draenethyst: CRAG, lm_pl_farshiremine: CRAG, lm_pl_honormine: CRAG, lm_pl_thrallmine: CRAG, lm_pl_frozenmine: SNOWY, lm_pl_forlornmine: SNOWY, lm_pl_underlight: BARE,
  lm_pl_forlorn: BARE, lm_pl_arathor: CRAG, lm_pl_swampmanor: MARSH, lm_pl_fordragon: SNOWY, lm_pl_westguardinn: CRAG, lm_pl_transitus: SNOWY, lm_pl_reliquary: SNOWY, lm_pl_mamcrater: SNOWY, lm_pl_waygate: JUNGLE, lm_pl_halfshell: SNOWY, lm_pl_balargarde: SNOWY, lm_pl_battlescar: SNOWY, lm_pl_voldrune: CRAG, lm_pl_slagwatch: BARE, lm_pl_netherwingmine: BARE, lm_pl_shaftzeon: BARE, lm_pl_ancestors: SNOWY, lm_pl_fangpit: SNOWY,
  lm_pl_alcaz: MARSH, lm_pl_ravenholdt: CRAG, lm_pl_blackhoof: MARSH, lm_pl_hatchethills: EERIE, lm_pl_barrierhills: LEAFY, lm_pl_mosswalker: JUNGLE, lm_pl_palea: SNOWY, lm_pl_bloodmaulcamp: CRAG, lm_pl_bouldermok: CRAG, lm_pl_veilvekh: CRAG, lm_pl_veillithic: LEAFY, lm_pl_veilreskk: LEAFY, lm_pl_wyrmskull: CRAG, lm_pl_mightstone: SNOWY, lm_pl_skethcamp: CRAG, lm_pl_skethwreck: CRAG, lm_pl_westwind: SNOWY, lm_pl_ivar: BARE, lm_pl_valgan: BARE, lm_pl_bohamu: MARSH, lm_pl_magharground: DRY, lm_pl_drakagal: SNOWY, lm_pl_jinthakalar: SNOWY, lm_pl_purgation: LEAFY,
};
const SCARLET: [string, number][] = [['lm_fd_havengrass', 1.1], ['lm_frock_havenlow', 0.35]];
const MISTY: [string, number][] = [['lm_fd_azuregrass', 1.1], ['lm_fd_azurecrystal', 0.8]], BLOODY: [string, number][] = [['lm_fd_bloodgrass', 1.1], ['lm_fd_bloodcrystal', 0.8]];
for (const [bits, looks] of [
  [GOLDEN, 'sunspire dathremar falthrien silvermoonruin bloodsanctum_north bloodsanctum_west bloodsanctum_east sunsail saltheril fairbreeze runestone_shandor runestone_falithas livingwood farstriders duskwither livery zebwatha torwatha'],
  [EERIE, 'elrendarbridge goldenmist suncrown windrunnervillage dawnstar farstriders_enclave bloodsanctum_moon bloodsanctum_sun windrunner andilien nightcamp_andaroth nightcamp_shalandis runestone_antelas runestone_anowyn thalassiangate amanigate amanitomb zebnowa zebsora tribulations'],
  [BURNT_EARTH, 'scorchedgrove scourgetomb_bleeding scourgetomb_howling deatholme'],
  [MISTY, 'exodarhull bristlelimb_village stillpine emberglade crashsite ammenfields owlkinden_nestlewood elfscouts geezle silvermyst valaar podwreck_menagerie podwreck_cluster kessel bristlelimb_enclave'],
  [BLOODY, 'satyrhold_nazzivian satyrhold_axxarien warppiston vectorcoil cryocore amberweb wyrmscar bloodcurse owlkinden_ragefeather lorethruin vindicators wrathscale_lair'],
  [BURNT_EARTH, 'acherus remembrancecrypt'],
  [SCARLET, 'havenmill havenstables havenfarms avalongate avalonforge avalonhall scarlettavern scarlethold avalonorchard crimsonchapel'],
  [CRAG, 'havenmine lighttower lightspoint scarletoverlook kingsharbor murlochuts_golden murlochuts_silting murlochuts_fairbridge murlochuts_blacksilt odesyus wrathscale_point tidecave'],
  [SNOWY, 'od_talramas od_deathsstand od_helmsbed od_golbolar od_brokenfront od_deathsrise od_conflagration od_amberstill od_frostsaber od_lightsbreach'], [JUNGLE, 'od_crystalvein'], [MARSH, 'od_fenpool od_fentree od_fenlog od_ironbeard od_stillwater'],
  [BARE, 'od_bulwark od_brightwood od_corins od_terrordale'], [ELVEN, 'od_elflake'], [DRY, 'od_oasis od_orcfarm'], [CRAG, 'od_expedition od_aeriepeak'],
] as [[string, number][], string][]) for (const k of looks.split(' ')) ROUND[`lm_${k}`] = bits;
for (const k in SOLID) BUILT[k] = [SOLID[k], ROUND[k] ?? LEAFY];
/** The landmarks that are one model and a little scenery round it: the model, where it's solid, and what grows or lies about. */
const SIGHTS: Partial<Record<MarkKind, [string, Block[], [string, number][]]>> = {
  bulwark: ['lm_bulwark', [...both(row(2.2, 10.5, -1.2, 0.8)), ...both(row(2.6, 9.6, 2.1, 0.7)), ...both([[4.2, -3.3, 1.7]]), [8.2, 4.2, 1.1]], [['hw_dead_s', HW * 1.3], ['rubble_half', 0.6], ['hw_grave_broken', HW * 1.2]]],
  longwall: ['lm_long_wall', [...row(-12, -3.6, -0.4, 1.8), ...row(4.2, 12, -0.4, 1.8), [12.2, -0.6, 2.7]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  orchold: ['lm_orc_hold', [[0, -2.2, 3.8], [-6.6, -0.6, 2.2], [6.4, -0.4, 1.8], [0, 4.2, 1.0], [-6.4, 3.3, 0.9], ...arc(0, -1, 9.2, 7, -28, 209, 0.7)], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  zeppelin: ['lm_zeppelin', [[4.6, -1.6, 2.7], [-3.4, -1, 2.4], ...row(-9, -5, 0.7, 0.5), ...row(7.8, 10.8, 0.6, 0.5), [1.5, 1.3, 0.8]], SNOWY], // (stones: it stands in Tirisfal and the snow as well as Durotar)
  ruinkeep: ['lm_ruin_keep', [[1.6, -3, 4.1], ...row(-10, -3, -1.8, 0.9), ...row(6, 12, -0.8, 0.9), [-3.6, 2.6, 1.4], [1.2, 2.6, 1.4]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  monastery: ['lm_scarlet_monastery', [...row(-10, 10, -2.4, 2.2), ...both([[3.9, -1.4, 1.9], [2.7, 2.6, 0.3]]), [0, 1.2, 2]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  moonbridge: ['lm_moon_bridge', [...both([[3, 0, 3.7], [6.4, 0, 1.4], [7.4, 1.35, 0.4], [7.4, -1.35, 0.4]])], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  cursedtower: ['lm_cursed_tower', [[0, -1, 3.7], [-3.4, 3.8, 0.5], [0, 4.6, 0.5], [3.4, 3.8, 0.5]], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  fallenhero: ['lm_fallen_hero', [[-4.4, -2.6, 3.3], ...row(0.5, 7.5, 1.3, 1.7), [4.6, 3.2, 1.2]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  hidehut: ['lm_hide_hut', [[0, -1.6, 2.9], [4.6, 0.2, 1.2], [-4.2, 1, 1.1], [1.6, 2.8, 0.8]], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  watchers: ['lm_stone_watchers', [[0, -3.6, 2.9], ...both([[6.6, -1.4, 2.9]]), [4, 3, 1.2]], [['ds_cactus_4', 2], ['ds_grass_3', 2.4]]],
  taurenwell: ['lm_tauren_well', [[0, 0, 1.9], ...both([[2.3, 2.3, 0.35], [2.3, -2.3, 0.35]]), [-3.4, 1.2, 0.7], [3.4, 1.4, 0.5]], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  wailingcave: ['lm_wailing_cave', [...row(-7.5, 7.5, -3.6, 3.4), ...both([[2.1, 0, 1]]), [0, -1.4, 2.3], [3.4, 3.2, 2.2]], [['sv_rock_e', 2.4], ['sv_grass_b', 2.4]]],
  dwarfkings: ['lm_dwarf_kings', [...both([[4.8, -1.2, 2.4], [2.1, 2.8, 0.8]]), [0, -4.6, 0.9]], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  elfpool: ['lm_elf_pool', [...both([[2.4, 0, 3.4]]), [0, -4.4, 1.5], ...arc(0, 0, 6.8, 5.7, -10, 188, 0.5)], [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]]],
  waterfall: ['lm_waterfall', [...row(-5, 5, -4.6, 3.3), ...both([[8, -1.4, 2.8], [2.6, 1.6, 3.4], [4.1, -7.3, 3]])], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  homestead: ['lm_homestead', [[-3.2, -2.8, 2.5], [-0.4, -2.8, 2.5], [4.6, -0.4, 1.4], [3.2, 3.2, 1.2], [-4.6, 3.2, 0.4], ...row(-7, -2, 4.8, 0.3)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
  tunnelgate: ['lm_tunnel_gate', [...row(-7, 7, -3.4, 3), [0, -1.4, 2.4], ...both([[2.7, -0.4, 1.2], [3.6, 3.4, 0.2]]), ...row(-2.6, 1.6, 2.4, 0.3), [5, 0.2, 0.9], [5.4, 1.6, 0.8]], [['rb_stone_l', 0.9]]],
  cabin: ['lm_mountain_cabin', [...row(-2.4, 2.4, -2, 2.7), ...row(-2.6, 2.6, 1, 0.9), [3.5, -3, 0.8], [-4.2, -0.8, 1], [-4, 3, 1]], [['rb_stone_l', 0.9]]],
  trollruin: ['lm_troll_ruin', [...row(-3.4, 3.4, -2, 3), ...both([[4.4, 0.6, 0.9]]), [6.2, 2.7, 1.2]], [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]]],
  overlook: ['lm_overlook', [[3.6, -4, 3], [0.6, -3, 3.3], [-2.6, -2.2, 3], [-5, -1, 2.8], ...row(-2, 4, 0.6, 0.9)], [['f_bush_2_a', 1.2], ['f_rock_3_b', 1]]],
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
  const village = m.look?.startsWith('vg_') && VILLAGES[m.look.slice(3)];
  if (village) {
    for (const [kind, x, z, turn, k] of village.pieces) {
      const c = Math.cos(turn), s = Math.sin(turn); out.push({ kind, x: m.x + x, z: m.z + z, rot: turn, scale: k, r: 0 });
      for (const [lx, lz, rad] of BUILT[kind]?.[0] ?? []) out.push({ kind: '_block', x: m.x + x + (lx * c + lz * s) * k, z: m.z + z + (lz * c - lx * s) * k, rot: 0, scale: 1, r: rad * k });
    }
    return out;
  }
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
    case 'stilthut': model('lm_stilt_hut', [[0, 0, 2.0]]); ring(4, 5, m.r - 0.5, [['sw_reed_2', 2.6], ['sw_reed_3', 2.6], ['lm_seaweed', 1]], 0, 1.0); break;
    case 'snowden': model('lm_snow_den', [[0, -0.8, 2.6], [2.8, 1.9, 0.3], [-3.8, 0.2, 1.2]]); ring(4, 6, m.r - 0.5, [['rb_logs', 1.2], ['hw_bone_a', HW], ['rb_stone_l', 0.9]], 0.4, 1.0); break;
    case 'dinonest': model('lm_dino_nest', []); ring(4, 5, m.r - 0.5, [['lm_fern_low', 1.2], ['lm_tree_fern', 1.0], ['hw_bone_a', HW]], 0.3, 1.0); break;
    case 'statue': model('lm_buried_statue', [[0, 0, 2.6], [5, -1.2, 0.8], [-4.6, 1.8, 0.4]]); ring(4, 7, m.r - 0.5, [['ds_cactus_2', 2.6], ['ds_grass_3', 2.4], ['hw_skull', HW]], 0.3, 1.0); break;
    case 'banditcamp':
      // (Three awnings round a fire, their loot between.)
      put('lm_firepit', 0, 0, 1, 0.8, r() * 6.28);
      for (const a of [Math.PI * 0.6, Math.PI, -Math.PI * 0.6]) put('lm_bandit_tent', a, 5.5, 1, 1.6, f + a + Math.PI);
      ring(4, 3.5, 7.5, [['mk_barrel', MK], ['mk_chest', MK], ['sack', 1]], 0.4, 1.1); break;
    case 'greattotem':
      model('lm_great_totem', [[0, 0, 0.8], [-2.4, 1.5, 0.5], [2.4, 1.5, 0.5]]);
      put('lm_firepit', 0, 4.6, 1, 0.8, r() * 6.28);
      ring(3, 6.5, m.r - 0.5, [['sv_rock_c', 2.4], ['sv_tuft', FOREST_K * 1.2]], 0.3, 1.0); break;
    case 'eggclutch': model('lm_egg_clutch', [[0, 0, 1.8]]); ring(3, 5, m.r - 0.5, [['lm_obsidian_b', 0.6], ['lm_basalt', 0.5]], 0.8, 1.0); break;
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
    case 'crag':
      for (const [x, zz, k, rad] of [[0, -3, 3.6, 3.4], [-4.6, -1.4, 2.7, 2.5], [4.4, -1.8, 2.4, 2.3], [-1.4, 1.2, 1.5, 1.4]] as const) { out.push({ kind: 'lm_crag_b', x: m.x + x * Math.cos(f) + zz * Math.sin(f), z: m.z - x * Math.sin(f) + zz * Math.cos(f), rot: r() * 6.28, scale: k, r: 0 }); local(f, x, zz, rad); }
      ring(4, 6.5, m.r - 0.5, [['f_rock_3_b', 1]], 0.4, 1.2); break;
    case 'aerie':
      // (The aerie built into the foot of the crag: its rock and stairs behind, the nests on its ledges; feed troughs,
      // a hay pile and saddle racks out front.)
      model('lm_aerie', [[0, -5.6, 3.8], [-3.4, -5.0, 2.6], [3.6, -4.8, 2.6], [0.6, 0.2, 1.9], [-2.2, 1.6, 0.6], [3.4, 1.8, 0.8], [-4.2, 0.6, 0.5]]);
      ring(5, 7.5, m.r - 0.5, [['lm_haystack', 0.8], ['mk_barrel', MK], ['f_rock_3_b', 1], ['hw_bone_a', HW]], 0.4, 1.1); break;
    case 'kodograve': model('lm_kodo_graveyard', [[0.5, -0.5, 1.6], [-3.2, 2.8, 1.2]]); ring(4, 6.5, m.r - 0.5, [['dl_rock_e', 2.4], ['dl_dead', 1.6], ['hw_ribcage', HW * 1.2]], 0.5, 1.0); break;
    case 'farmstead':
      // (The farmhouse back left, the windmill back right, the fenced wheat in front of it, haystacks and the pumpkin cart.)
      model('lm_farmstead', [[-3.2, -2.4, 2.9], [4.2, -3.2, 1.5], [4.4, 2.6, 1.9], [-6.4, 0.6, 0.9], [-6.0, -1.3, 0.8], [0.9, -4.6, 0.9], [-1.2, 2.8, 0.9]]);
      ring(4, 7.5, m.r - 0.3, [['hw_pumpkin', HW], ['sack', 1], ['f_bush_2_a', 1.2]], 0.3, 1.0); break;
    // The WoW zone census's (2026-12-16): each its own model (scripts/blender/lm_census*.py), solid where it stands.
    case 'burntvillage':
      model('lm_burnt_village', [[-5, 2, 2.2], [1, 5.6, 2.4], [6, 1.4, 2.0], [0, -0.4, 1.0]]);
      ring(4, 9, m.r - 0.5, [['hw_dead_s', HW * 1.3], ['f_bush_2_a', 1.2], ['rubble_half', 0.6]], 0.4, 1.0); break;
    case 'gnollcamp':
      model('lm_gnoll_camp', [[0, 0, 0.8], [-2.65, -2.43, 1.4], [2.63, -2.46, 1.4], ...[0, 1, 2, 3, 4].map(i => { const a = Math.PI * (0.15 + 0.7 * i / 4); return [Math.cos(a) * 5.4, -Math.sin(a) * 5.4, 0.6] as [number, number, number]; })]);
      ring(3, 6.5, m.r - 0.5, [['f_bush_2_a', 1.2], ['hw_bone_a', HW]], 0.4, 1.2); break;
    case 'abbey':
      // (Northshire's, rebuilt from WoW's pictures: the tower house, two long wings on the diagonals behind, two short ones and the porch in front; graves to the right of its doors, a stable at the back.)
      model('lm_abbey', [[0, 0, 4.4], [0, 5.7, 1.9], ...both([4.6, 6.4, 8.2, 9.4].map(d => [d * 0.707, -d * 0.707, 2.1] as Block)), ...both([[3.7, 3.7, 2.4]]), ...both([[2.75, 8, 0.5]]), [4.6, 8.2, 1], [0, -9, 1.4],
        [9.1, -0.3, 0.4], [9.25, 0.6, 0.4], [9.45, 1.5, 0.4], [9.6, 2.3, 0.4], [7.3, 3, 0.4], [8.1, 2.75, 0.4], [8.9, 2.5, 0.4]]);
      for (const [a, d] of [[-1.25, 9.6], [-1.8, 9.2], [1.95, 9.6], [-2.85, 7.6]] as const) put('f_bush_2_a', a, d, 1.1 + r() * 0.3, 0.4, r() * 6.28);
      put('mk_barrel', -0.62, 9.4, MK, 0.4); break;
    case 'greatruin':
      model('lm_great_ruin', [...[-6, -3, 0, 3, 6].flatMap(x => [[x, -1.6, 1.8], [x, -4.2, 1.8]] as [number, number, number][])]);
      ring(4, 9, m.r - 0.5, [['rubble_half', 0.6], ['un_pine_2', 1.9], ['f_bush_2_a', 1.2]], 0.4, 1.2); break;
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
    case 'arena':
      model('lm_troll_arena', [...Array.from({ length: 16 }, (_, i) => i / 16 * Math.PI * 2).filter(a => Math.abs(Math.atan2(Math.sin(a), Math.cos(a)) - Math.PI / 2) > 0.6).map(a => [Math.cos(a) * 8.9, Math.sin(a) * 8.9, 1.9] as [number, number, number])]);
      ring(4, 11, m.r - 0.3, [['sw_palm_3', 2.4], ['sw_bush_4', 1.6], ['lm_tiki', 0.8]], 0.4, 1.0); break;
    case 'huntcamp':
      model('lm_hunt_camp', [[-3, -2, 1.8], [3.2, -2, 1.8]]);
      ring(4, 6, m.r - 0.5, [['sw_palm_3', 2.4], ['sw_bush_4', 1.6]], 0.4, 1.0); break;
    case 'loggingcamp':
      model('lm_logging_camp', [[0.2, -0.4, 1.6], [-1.8, -0.4, 1.2], [5.2, 3.1, 1.5], [-0.8, -2.2, 1.6], [3.8, -3.2, 1.8], [-3.8, 2.8, 1.0]]);
      ring(4, 8, m.r - 0.5, [['un_stump', 1.8], ['rb_logs', 1.2], ['sv_rock_e', 2.4]], 0.4, 1.0); break;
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
    case 'dragoncave':
      model('lm_dragon_cave', [[0, -3.5, 4.5], [-4.5, -2.5, 2.5], [4.5, -2.5, 2.5], [0, -1.2, 2.2]]);
      ring(3, 6.5, m.r - 0.5, [['hw_bone_a', HW], ['hw_skull', HW], ['sw_reed_3', 2.4]], 0.3, 1.0); break;
    case 'frozenlake':
      model('lm_frozen_lake', [[-3, -3.6, 0.6], [-1, -4.4, 0.6], [1.8, -4.2, 0.6], [3.8, -2, 0.6], [-4.2, -0.6, 0.6], [1.2, 0.2, 0.8]]);
      ring(3, 8, m.r - 0.5, [['rb_stone_l', 0.9]], 0.3, 1.0); break;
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
    case 'lordaeron':
      model('lm_lordaeron', [...row(-12, 12, -0.9, 1.7), [6.4, -0.6, 2.3], [-6.4, -0.6, 2.3], [-8.4, 2.6, 1.4], [0, 1.6, 1.8]]);
      ring(4, m.r - 3, m.r - 0.5, [['hw_dead_s', HW * 1.3], ['hw_grave_broken', HW * 1.2], ['rubble_half', 0.6]], 0.4, 1.3); break;
    case 'darkportal':
      model('lm_dark_portal', [...row(-5.4, 5.4, 0.2, 2.2), [6.6, 2.4, 0.9], [-6.6, 2.4, 0.9]]);
      ring(4, m.r - 2.5, m.r - 0.5, [['hw_skull', HW], ['hw_bone_a', HW], ['lm_obsidian_b', 0.7]], 0.3, 1.0); break;
    case 'dam':
      model('lm_stonewrought_dam', [...row(-9, 9, -1.6, 2.2), ...row(-6.6, 6.6, 2.4, 2.2), [11, -2.2, 2.6], [-11, -2.2, 2.6], [11.8, 0.2, 2], [-11.8, 0.2, 2]]);
      ring(3, m.r - 2.5, m.r - 0.5, [['f_rock_3_b', 1], ['f_bush_2_a', 1.2]], 0.4, 1.4); break;
    case 'thandol':
      model('lm_thandol_span', [...row(-10.6, 10.6, 0, 2.8), ...row(-5.5, 5.5, 2.6, 1.8), ...row(-5.5, 5.5, -2.6, 1.8)]);
      ring(3, m.r - 4, m.r - 0.5, [['f_rock_3_b', 1], ['f_bush_2_a', 1.2]], 0.4, 1.9); break;
    case 'darnassus':
      model('lm_darnassus_gate', [[6.2, -1.6, 2.2], [-6.2, -1.6, 2.2], [3.3, 0.6, 1.0], [-3.3, 0.6, 1.0], [5, 3.6, 2.1], [-5, 3.6, 2.1]]);
      ring(5, m.r - 3, m.r - 0.5, [['mw_mush', 3], ['mw_flower', 3], ['mw_bush', 1.2]], 0.3, 1.0); break;
  }
  return out;
}

/** Feralas' landmarks, built from the town's and the forest's own pieces (no model of their own): `put` as markProps's. */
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
