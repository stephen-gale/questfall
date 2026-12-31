// Companions (Steve 2026-12-18: a vanity pet that follows you, such as a dragon whelp, on the Collections screen; built
// 2026-12-23): small creatures kept for good, one out at a time, that trot after you and do nothing else: no help in a
// fight, and nothing hurts them. All of WoW's are here, from vanilla, The Burning Crusade and Wrath of the Lich King (the
// census: docs/companions.md), and every one is come by the same way: a very rare drop from its own mob (Steve 2026-12-23:
// "super simple", "they all just have a chance of dropping. No other mechanics or things to track"), in the zone it's named
// for or WoW has it in, if it has one.
// Their looks are in src/ui/companion.ts.
import type { EnemyType } from './tuning';
import type { ZoneKind } from './world';
import { rand } from './rng';

export type CompanionId = 'bombaycat' | 'treefrog' | 'crimsonsnake' | 'dunmoroghcub' | 'mulgorehatchling' | 'durotarscorpion' | 'hornedowl' | 'tirisfalbatling' | 'sproutling' | 'mechanopeep' | 'crimsonwhelp' | 'emeraldwhelp'
  | 'azurewhelp' | 'darkwhelp' | 'razormaw' | 'leaping' | 'deviate' | 'darting' | 'razzashi' | 'ravasaur' | 'gundrak' | 'worgpup' | 'smoulderweb' | 'spritedarter'
  | 'oozeling' | 'smoky' | 'crashin' | 'sewerrat' | 'strandcrawler' | 'crawdad' | 'toothy' | 'cobra' | 'frostling' | 'protowhelp' | 'murky' | 'hippogryph'
  | 'gryphon' | 'blizzardbear' | 'bananas' | 'windridercub' | 'goldenpig' | 'corehound' | 'spectraltiger' | 'frosty' | 'netherwhelp' | 'silvertabby' | 'orangetabby' | 'blacktabby'
  | 'whitekitten' | 'cornishrex' | 'siamese' | 'calicocat' | 'jadetiger' | 'onyxpanther' | 'zipaotiger' | 'pandacub' | 'poley' | 'perkypug' | 'brownrabbit' | 'snowshoerabbit'
  | 'springrabbit' | 'prairiedog' | 'stinker' | 'wolpertinger' | 'elwynnlamb' | 'littlefawn' | 'reindeer' | 'mrwiggles' | 'silverpig' | 'lucky' | 'peanut' | 'pachyderm'
  | 'zergling' | 'hawkowl' | 'westfallchicken' | 'anconachicken' | 'plumpturkey' | 'egbert' | 'pengu' | 'mrchilly' | 'greenwingmacaw' | 'hyacinthmacaw' | 'bloodparrot' | 'cockatiel'
  | 'senegal' | 'miniwing' | 'tickbird' | 'whitetickbird' | 'goldendragonhawk' | 'reddragonhawk' | 'silverdragonhawk' | 'bluedragonhawk' | 'phoenix' | 'bluemoth' | 'whitemoth' | 'yellowmoth'
  | 'redmoth' | 'firefly' | 'vampiricbatling' | 'sporebat' | 'netherray' | 'onyxianwhelpling' | 'tinygreendragon' | 'tinyreddragon' | 'essence' | 'spirit' | 'celestialdragon' | 'manawyrmling'
  | 'shimmeringwyrmling' | 'obsidian' | 'blackkingsnake' | 'brownsnake' | 'albinosnake' | 'chuck' | 'muckbreath' | 'snarly' | 'speedy' | 'woodfrog' | 'jubling' | 'mojo'
  | 'whiskers' | 'cockroach' | 'terky' | 'gurky' | 'lurky' | 'murkimus' | 'grunty' | 'oraclehatchling' | 'wolvarpup' | 'argentsquire' | 'argentgruntling' | 'fatherwinter'
  | 'winterslittle' | 'pandarenmonk' | 'soultrader' | 'peddlefeet' | 'minidiablo' | 'minityrael' | 'willy' | 'lilkt' | 'lichling' | 'marionette' | 'ghostlyskull' | 'senjinfetish'
  | 'broom' | 'dragonkite' | 'tuskarrkite' | 'lashling' | 'squashling' | 'wasteling' | 'tinysnowman' | 'familiar' | 'scorchling' | 'spiritofsummer' | 'mechchicken' | 'rocketchicken'
  | 'mechsquirrel' | 'walkingbomb' | 'lifeliketoad' | 'mechyeti' | 'rocketbot' | 'bluerocketbot' | 'warbot' | 'lilxt' | 'minithor';

/** `who`: what drops it, in words. A drop is from any kill of `types`, in the zones named (none: anywhere). */
export interface CompanionDef { name: string; who: string; types: EnemyType[]; zones?: ZoneKind[] }

/** A kill's chance of its kind's companion. */
export const COMPANION = { chance: 0.0075 };

/** In the order Collections shows them (Steve 2026-12-24: "a defined sensible order"): like with like. */
export const COMPANIONS: Record<CompanionId, CompanionDef> = {
  // Cats
  bombaycat: { name: 'Bombay Cat', who: 'panthers', types: ['panther'] },
  spectraltiger: { name: 'Spectral Tiger Cub', who: 'tigers', types: ['tiger'] },
  silvertabby: { name: 'Silver Tabby Cat', who: 'frostsabers', types: ['frostsaber'], zones: ['zuldrak'] },
  orangetabby: { name: 'Orange Tabby Cat', who: 'cougars', types: ['lioness'], zones: ['thousandneedles'] },
  blacktabby: { name: 'Black Tabby Cat', who: 'mountain lions', types: ['lioness'], zones: ['hillsbrad'] },
  whitekitten: { name: 'White Kitten', who: 'frostsabers', types: ['frostsaber'], zones: ['snow'] },
  cornishrex: { name: 'Cornish Rex Cat', who: 'lynxes', types: ['frostsaber'], zones: ['bladesedge'] },
  siamese: { name: 'Siamese Cat', who: 'lynxes', types: ['frostsaber'], zones: ['netherstorm'] },
  calicocat: { name: 'Calico Cat', who: 'prowlers', types: ['frostsaber'], zones: ['grizzly'] },
  jadetiger: { name: 'Jade Tiger', who: 'tigers', types: ['tiger'], zones: ['jungle'] },
  onyxpanther: { name: 'Onyx Panther', who: 'panthers', types: ['panther'], zones: ['jungle'] },
  zipaotiger: { name: 'Zipao Tiger', who: 'tigers', types: ['tiger'], zones: ['zulgurub'] },
  // Bears
  dunmoroghcub: { name: 'Dun Morogh Cub', who: 'bears', types: ['bear'], zones: ['dunmorogh'] },
  blizzardbear: { name: 'Baby Blizzard Bear', who: 'bears', types: ['bear'], zones: ['snow'] },
  pandacub: { name: 'Panda Cub', who: 'bears', types: ['bear'], zones: ['grizzly'] },
  poley: { name: 'Poley', who: 'bears', types: ['bear'], zones: ['stormpeaks'] },
  // Other beasts
  worgpup: { name: 'Worg Pup', who: 'worgs', types: ['worg'], zones: ['lowerblackrock'] },
  corehound: { name: 'Core Hound Pup', who: 'core hounds', types: ['firehound'] },
  goldenpig: { name: 'Golden Pig', who: 'boars', types: ['boar'] },
  bananas: { name: 'Bananas', who: 'gorillas', types: ['gorilla'] },
  perkypug: { name: 'Perky Pug', who: 'wolves', types: ['wolf'], zones: ['moonwood'] },
  brownrabbit: { name: 'Brown Rabbit', who: 'wolves', types: ['wolf'], zones: ['hinterlands'] },
  snowshoerabbit: { name: 'Snowshoe Rabbit', who: 'wolves', types: ['wolf'], zones: ['dunmorogh', 'stormpeaks'] },
  springrabbit: { name: 'Spring Rabbit', who: 'wolves', types: ['wolf'], zones: ['crystalsong'] },
  prairiedog: { name: 'Brown Prairie Dog', who: 'wolves', types: ['canyonwolf'], zones: ['mulgore'] },
  stinker: { name: 'Stinker', who: 'bears', types: ['bear'], zones: ['forest'] },
  wolpertinger: { name: 'Wolpertinger', who: 'boars', types: ['boar'], zones: ['dunmorogh', 'durotar'] },
  elwynnlamb: { name: 'Elwynn Lamb', who: 'wolves', types: ['wolf'], zones: ['plains'] },
  littlefawn: { name: 'Little Fawn', who: 'stags', types: ['stag'], zones: ['moonwood'] },
  reindeer: { name: 'Winter Reindeer', who: 'elk', types: ['stag'], zones: ['dragonblight'] },
  mrwiggles: { name: 'Mr. Wiggles', who: 'boars', types: ['boar'], zones: ['plains', 'durotar'] },
  silverpig: { name: 'Silver Pig', who: 'boars', types: ['boar'], zones: ['redridge', 'durotar'] },
  lucky: { name: 'Lucky', who: 'boars', types: ['boar'], zones: ['dunmorogh', 'mulgore'] },
  peanut: { name: 'Peanut', who: 'elekks', types: ['elekk'], zones: ['nagrand'] },
  pachyderm: { name: 'Pint-Sized Pink Pachyderm', who: 'elekks', types: ['elekk'], zones: ['shadowmoon'] },
  zergling: { name: 'Zergling', who: 'silithid', types: ['silithid'], zones: ['silithus'] },
  // Winged
  hornedowl: { name: 'Great Horned Owl', who: 'owls', types: ['owl'], zones: ['teldrassil'] },
  mulgorehatchling: { name: 'Mulgore Hatchling', who: 'striders', types: ['strider'], zones: ['mulgore'] },
  tirisfalbatling: { name: 'Tirisfal Batling', who: 'bats', types: ['bat', 'nightwing'], zones: ['tirisfal'] },
  gryphon: { name: 'Gryphon Hatchling', who: 'gryphons', types: ['gryphon'] },
  hippogryph: { name: 'Hippogryph Hatchling', who: 'hippogryphs', types: ['hippogryph'] },
  windridercub: { name: 'Wind Rider Cub', who: 'wyverns', types: ['wyvern'] },
  hawkowl: { name: 'Hawk Owl', who: 'owls', types: ['owl'], zones: ['teldrassil'] },
  westfallchicken: { name: 'Westfall Chicken', who: 'vultures', types: ['vulture'], zones: ['westfall'] },
  anconachicken: { name: 'Ancona Chicken', who: 'vultures', types: ['vulture'], zones: ['thousandneedles'] },
  plumpturkey: { name: 'Plump Turkey', who: 'hawks', types: ['eagle'], zones: ['howlingfjord'] },
  egbert: { name: 'Egbert', who: 'striders', types: ['strider'], zones: ['darkshore', 'barrens'] },
  pengu: { name: 'Pengu', who: 'seals', types: ['seal'], zones: ['howlingfjord'] },
  mrchilly: { name: 'Mr. Chilly', who: 'seals', types: ['seal'], zones: ['howlingfjord'] },
  greenwingmacaw: { name: 'Green Wing Macaw', who: 'Defias pirates', types: ['buccaneer'], zones: ['cave'] },
  hyacinthmacaw: { name: 'Hyacinth Macaw', who: 'trolls', types: ['troll', 'trollaxe', 'trollhexer'], zones: ['jungle'] },
  bloodparrot: { name: 'Blood Parrot', who: 'pirates', types: ['buccaneer'], zones: ['jungle'] },
  cockatiel: { name: 'Cockatiel', who: 'pirates', types: ['buccaneer'], zones: ['jungle'] },
  senegal: { name: 'Senegal', who: 'pirates', types: ['buccaneer'], zones: ['desert'] },
  miniwing: { name: 'Miniwing', who: 'bonelashers', types: ['windroc'], zones: ['terokkar'] },
  tickbird: { name: 'Tickbird Hatchling', who: 'gorlocs', types: ['gorloc'], zones: ['sholazar'] },
  whitetickbird: { name: 'White Tickbird Hatchling', who: 'gorlocs', types: ['gorloc'], zones: ['borean'] },
  goldendragonhawk: { name: 'Golden Dragonhawk Hatchling', who: 'dragonhawks', types: ['dragonhawk'], zones: ['eversong', 'sunwell'] },
  reddragonhawk: { name: 'Red Dragonhawk Hatchling', who: 'dragonhawks', types: ['dragonhawk'], zones: ['eversong', 'zulaman'] },
  silverdragonhawk: { name: 'Silver Dragonhawk Hatchling', who: 'dragonhawks', types: ['dragonhawk'], zones: ['zulaman'] },
  bluedragonhawk: { name: 'Blue Dragonhawk Hatchling', who: 'dragonhawks', types: ['dragonhawk'], zones: ['sunwell'] },
  phoenix: { name: 'Phoenix Hatchling', who: 'Blood Elves', types: ['bloodelf', 'bloodelfcaster'], zones: ['magisters'] },
  bluemoth: { name: 'Blue Moth', who: 'moths', types: ['moth'], zones: ['azuremyst', 'borean'] },
  whitemoth: { name: 'White Moth', who: 'moths', types: ['moth'], zones: ['azuremyst', 'terokkar'] },
  yellowmoth: { name: 'Yellow Moth', who: 'moths', types: ['moth'], zones: ['bloodmyst', 'bladesedge'] },
  redmoth: { name: 'Red Moth', who: 'moths', types: ['moth'], zones: ['netherstorm'] },
  firefly: { name: 'Firefly', who: 'stingers', types: ['silithidwasp'], zones: ['zangarmarsh'] },
  vampiricbatling: { name: 'Vampiric Batling', who: 'bats', types: ['bat', 'nightwing'], zones: ['karazhan'] },
  sporebat: { name: 'Tiny Sporebat', who: 'sporebats', types: ['sporebat'], zones: ['zangarmarsh'] },
  netherray: { name: 'Nether Ray Fry', who: 'nether rays', types: ['netherray'], zones: ['bladesedge'] },
  // Whelps
  crimsonwhelp: { name: 'Crimson Whelpling', who: 'whelps', types: ['whelp'], zones: ['wetlands'] },
  emeraldwhelp: { name: 'Emerald Whelpling', who: 'whelps', types: ['whelp'], zones: ['swamp', 'sunkentemple'] },
  azurewhelp: { name: 'Azure Whelpling', who: 'whelps', types: ['whelp'], zones: ['snow'] },
  darkwhelp: { name: 'Dark Whelpling', who: 'black whelps', types: ['blackwhelp'] },
  netherwhelp: { name: 'Netherwhelp', who: 'black whelps', types: ['blackwhelp'], zones: ['bladesedge'] },
  protowhelp: { name: 'Proto-Drake Whelp', who: 'protodrakes', types: ['protodrake'] },
  frosty: { name: 'Frosty', who: 'whelps', types: ['whelp'], zones: ['icecrown'] },
  onyxianwhelpling: { name: 'Onyxian Whelpling', who: 'black whelps', types: ['blackwhelp'], zones: ['onyxiaslair'] },
  tinygreendragon: { name: 'Tiny Green Dragon', who: 'green dragonkin', types: ['scalebane', 'wyrmkin', 'dragonspawn'], zones: ['hinterlands'] },
  tinyreddragon: { name: 'Tiny Red Dragon', who: 'dragonkin', types: ['scalebane', 'wyrmkin', 'dragonspawn'], zones: ['wetlands', 'rubysanctum'] },
  essence: { name: 'Essence of Competition', who: 'dragonkin', types: ['scalebane', 'wyrmkin', 'dragonspawn'], zones: ['moonwood'] },
  spirit: { name: 'Spirit of Competition', who: 'dragonkin', types: ['scalebane', 'wyrmkin', 'dragonspawn'], zones: ['swamp'] },
  celestialdragon: { name: 'Celestial Dragon', who: 'living constellations', types: ['constellation'], zones: ['ulduar'] },
  manawyrmling: { name: 'Mana Wyrmling', who: 'phase hunters', types: ['manawyrm'], zones: ['netherstorm'] },
  shimmeringwyrmling: { name: 'Shimmering Wyrmling', who: 'arcane serpents', types: ['manawyrm'], zones: ['borean'] },
  // Raptors
  razormaw: { name: 'Razormaw Hatchling', who: 'raptors', types: ['raptor'], zones: ['wetlands'] },
  leaping: { name: 'Leaping Hatchling', who: 'raptors', types: ['raptor'], zones: ['barrens'] },
  deviate: { name: 'Deviate Hatchling', who: 'raptors', types: ['raptor'], zones: ['wailingcaverns'] },
  darting: { name: 'Darting Hatchling', who: 'raptors', types: ['raptor'], zones: ['dustwallow'] },
  razzashi: { name: 'Razzashi Hatchling', who: 'raptors', types: ['raptor'], zones: ['jungle'] },
  ravasaur: { name: 'Ravasaur Hatchling', who: 'raptors', types: ['velociraptor'], zones: ['crater'] },
  gundrak: { name: 'Gundrak Hatchling', who: 'raptors', types: ['velociraptor'], zones: ['zuldrak'] },
  obsidian: { name: 'Obsidian Hatchling', who: 'raptors', types: ['raptor'], zones: ['arathi'] },
  // Snakes and the like
  crimsonsnake: { name: 'Crimson Snake', who: 'adders', types: ['snake'] },
  cobra: { name: 'Cobra Hatchling', who: 'hooded serpents', types: ['serpent'] },
  toothy: { name: 'Toothy', who: 'crocolisks', types: ['crocolisk'] },
  treefrog: { name: 'Tree Frog', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['swamp'] }, // (no frogs or rats in any zone: from those who'd keep them)
  blackkingsnake: { name: 'Black Kingsnake', who: 'vipers', types: ['snake'], zones: ['wailingcaverns'] },
  brownsnake: { name: 'Brown Snake', who: 'snakes', types: ['snake'], zones: ['swamp'] },
  albinosnake: { name: 'Albino Snake', who: 'cobras', types: ['snake'], zones: ['gundrak'] },
  chuck: { name: 'Chuck', who: 'crocolisks', types: ['crocolisk'], zones: ['netherstorm'] },
  muckbreath: { name: 'Muckbreath', who: 'crocolisks', types: ['crocolisk'], zones: ['dustwallow'] },
  snarly: { name: 'Snarly', who: 'crocolisks', types: ['crocolisk'], zones: ['sholazar'] },
  speedy: { name: 'Speedy', who: 'turtles', types: ['turtle'] },
  woodfrog: { name: 'Wood Frog', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['moonwood'] },
  jubling: { name: 'Jubling', who: 'Dark Iron dwarves', types: ['ironguard'], zones: ['blackrockdepths'] },
  mojo: { name: 'Mojo', who: 'Amani trolls', types: ['gurubashi', 'hakkaripriest', 'gurubashaxe', 'gurubashberserker'], zones: ['zulaman'] },
  // Vermin and shellfish
  sewerrat: { name: 'Giant Sewer Rat', who: 'kobolds', types: ['kobold', 'rockcaller'] },
  durotarscorpion: { name: 'Durotar Scorpion', who: 'scorpids', types: ['scorpid'], zones: ['durotar'] },
  smoulderweb: { name: 'Smolderweb Hatchling', who: 'spiders', types: ['spider', 'spiderlurker'], zones: ['lowerblackrock'] },
  strandcrawler: { name: 'Strand Crawler', who: 'crabs', types: ['crab'] },
  crawdad: { name: 'Magical Crawdad', who: 'makrura', types: ['makrura', 'makrurabrute'] },
  whiskers: { name: 'Whiskers the Rat', who: 'kobolds', types: ['kobold', 'rockcaller'], zones: ['arathi'] },
  cockroach: { name: 'Undercity Cockroach', who: 'the undead', types: ['zombie', 'ghoul'], zones: ['tirisfal', 'plague'] },
  // Oddities
  murky: { name: 'Murky', who: 'murlocs', types: ['murloc', 'tideseer'] },
  spritedarter: { name: 'Sprite Darter Hatchling', who: 'faerie dragons', types: ['faerie'] },
  sproutling: { name: 'Teldrassil Sproutling', who: 'treants', types: ['treant', 'treantcaster'], zones: ['teldrassil'] },
  oozeling: { name: 'Disgusting Oozeling', who: 'oozes', types: ['ooze', 'jadeooze', 'tarooze'] },
  frostling: { name: 'Frigid Frostling', who: 'ice elementals', types: ['iceelemental'] },
  terky: { name: 'Terky', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['borean'] },
  gurky: { name: 'Gurky', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['dustwallow'] },
  lurky: { name: 'Lurky', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['cove'] },
  murkimus: { name: 'Murkimus the Gladiator', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['howlingfjord'] },
  grunty: { name: 'Grunty', who: 'murlocs', types: ['murloc', 'tideseer'], zones: ['hillsbrad'] },
  oraclehatchling: { name: 'Curious Oracle Hatchling', who: 'gorlocs', types: ['gorloc'], zones: ['sholazar'] },
  wolvarpup: { name: 'Curious Wolvar Pup', who: 'wolvar', types: ['wolvar'], zones: ['sholazar'] },
  argentsquire: { name: 'Argent Squire', who: 'Argent champions', types: ['argent', 'argentpriest'], zones: ['trialchampion'] },
  argentgruntling: { name: 'Argent Gruntling', who: 'Argent champions', types: ['argent', 'argentpriest'], zones: ['trialchampion'] },
  fatherwinter: { name: "Father Winter's Helper", who: 'yetis', types: ['yeti'], zones: ['alterac'] },
  winterslittle: { name: "Winter's Little Helper", who: 'yetis', types: ['yeti'], zones: ['stormpeaks'] },
  pandarenmonk: { name: 'Pandaren Monk', who: 'furbolgs', types: ['furbolg', 'furbolgshaman'], zones: ['grizzly'] },
  soultrader: { name: 'Ethereal Soul-Trader', who: 'ethereals', types: ['ethereal', 'etherealcaster'] },
  peddlefeet: { name: 'Peddlefeet', who: 'succubi', types: ['succubus'], zones: ['desolace'] },
  minidiablo: { name: 'Mini Diablo', who: 'Felguards', types: ['felguard'], zones: ['hellfire'] },
  minityrael: { name: 'Mini Tyrael', who: "Val'kyr", types: ['valkyr'], zones: ['icecrown'] },
  willy: { name: 'Willy', who: 'beholders', types: ['beholder'] },
  lilkt: { name: "Lil' K.T.", who: 'cultists and knights', types: ['naxcult', 'necroknight'], zones: ['naxxramas'] },
  lichling: { name: "Landro's Lichling", who: 'necromancers', types: ['necromancer'], zones: ['crypt'] },
  marionette: { name: 'Macabre Marionette', who: 'skeletons', types: ['minion', 'skelmage'], zones: ['plague'] },
  ghostlyskull: { name: 'Ghostly Skull', who: 'ghosts', types: ['apparition'], zones: ['dragonblight'] },
  senjinfetish: { name: "Sen'jin Fetish", who: 'trolls', types: ['drakkari', 'drakkarioracle'], zones: ['zuldrak'] },
  broom: { name: 'Enchanted Broom', who: 'ghosts', types: ['phantomguest', 'spectralpatron'], zones: ['karazhan'] },
  dragonkite: { name: 'Dragon Kite', who: 'whelps', types: ['whelp'], zones: ['borean'] },
  tuskarrkite: { name: 'Tuskarr Kite', who: 'tuskarr', types: ['tuskarr'], zones: ['dragonblight'] },
  lashling: { name: 'Ammen Vale Lashling', who: 'lashers', types: ['lasher'], zones: ['azuremyst'] },
  squashling: { name: 'Sinister Squashling', who: 'the undead', types: ['zombie', 'minion', 'banshee'], zones: ['scarletgraveyard'] },
  wasteling: { name: 'Toxic Wasteling', who: 'oozes', types: ['ooze'], zones: ['plague'] },
  tinysnowman: { name: 'Tiny Snowman', who: 'ice elementals', types: ['iceelemental'], zones: ['zuldrak'] },
  familiar: { name: 'Kirin Tor Familiar', who: 'manabeasts', types: ['arcaneelemental'], zones: ['crystalsong'] },
  scorchling: { name: 'Searing Scorchling', who: 'fire elementals', types: ['golemling'], zones: ['searinggorge'] },
  spiritofsummer: { name: 'Spirit of Summer', who: 'naga', types: ['naga', 'nagacaster'], zones: ['slavepens'] },
  // Machines
  mechanopeep: { name: 'Mechanopeep', who: 'Mechanized Sentries', types: ['gnomestrider'] },
  smoky: { name: "Lil' Smoky", who: 'Arcane Nullifiers', types: ['gnomebot'], zones: ['gnomeregan'] },
  crashin: { name: "Crashin' Thrashin' Robot", who: 'Mechano-Tanks', types: ['gnometank'] },
  mechchicken: { name: 'Mechanical Chicken', who: 'harvest golems', types: ['harvestgolem', 'harvestwatcher'], zones: ['westfall', 'borean'] },
  rocketchicken: { name: 'Rocket Chicken', who: 'mechagnomes', types: ['mechagnome'], zones: ['stormpeaks'] },
  mechsquirrel: { name: 'Mechanical Squirrel', who: 'leper gnomes', types: ['gnome', 'sparkwright'], zones: ['gnomeregan'] },
  walkingbomb: { name: 'Tiny Walking Bomb', who: 'leper gnomes', types: ['gnome', 'sparkwright'], zones: ['gnomeregan'] },
  lifeliketoad: { name: 'Lifelike Toad', who: 'leper gnomes', types: ['gnome', 'sparkwright'], zones: ['gnomeregan'] },
  mechyeti: { name: 'Tranquil Mechanical Yeti', who: 'yetis', types: ['yeti'], zones: ['snow'] },
  rocketbot: { name: 'Clockwork Rocket Bot', who: 'robots', types: ['gnomebot'], zones: ['borean'] },
  bluerocketbot: { name: 'Blue Clockwork Rocket Bot', who: 'robots', types: ['gnomebot'], zones: ['borean'] },
  warbot: { name: 'Warbot', who: 'robots', types: ['compactbot'], zones: ['borean'] },
  lilxt: { name: "Lil' XT", who: 'scrap robots', types: ['compactbot'], zones: ['ulduar'] },
  minithor: { name: 'Mini Thor', who: 'scrap robots', types: ['bomberbot'], zones: ['ulduar'] },
};
/** The first line-up's (an hour on 2026-12-23), renamed or swapped: nobody loses one. */
export const COMPANION_WAS: Record<string, CompanionId> = { panthercub: 'bombaycat', snowyowl: 'hornedowl', redfox: 'dunmoroghcub', strider: 'mechanopeep', murki: 'murky', snowling: 'frostling', fiendimp: 'corehound', voidling: 'spectraltiger' };
export const COMPANION_IDS = Object.keys(COMPANIONS) as CompanionId[];
export const isCompanion = (id: unknown): id is CompanionId => typeof id === 'string' && id in COMPANIONS;

/** The companion a kill leaves, if any: one of those its kind can have here that you don't. `seed` is the kill's own, so
 *  the run's other rolls come out as they did. */
export function companionDrop(type: EnemyType, zone: ZoneKind, have: readonly string[], seed: number): CompanionId | null {
  let r: number;
  for (const id of COMPANION_IDS) {
    const c = COMPANIONS[id];
    if (have.includes(id) || !c.types.includes(type) || (c.zones && !c.zones.includes(zone))) continue;
    [r, seed] = rand(seed);
    if (r < COMPANION.chance) return id;
  }
  return null;
}
