// The beasts a Hunter can have at her side (docs/pets.md): each family's, by WoW's own families and names. A pet looks like the beast that was slain and
// tamed: one of a zone's own (a coat its kind wears there: `ZONE_COATS`, src/ui/view.ts), a rare elite, a named villain or a dungeon's boss in theirs.
// Only what WoW lets a Hunter tame is here (scripts/pets/tameable.txt); src/ui/petLooks.test.ts fails if a mob of ours that WoW lets her tame isn't.
// A new body or coat: a row in COATS (its kind, the model, whose it is in WoW); a new rare, villain or boss: its name or id. Then its picture:
// `python3 scripts/companion_icons.py pets <id>` (public/pets/looks/).
import { rareCoat, rareNamed, rareType } from './rares';
import { villainNamed } from './villains';
import type { EnemyType, PetFamily } from './tuning';

export interface PetLook {
  id: string; family: PetFamily; name: string; type: EnemyType; // (type: the mob it is, for how it moves)
  model?: string; // one of a kind's own coats; none for a rare, a villain (by `name`) or a boss (by `type`)
  boss?: true;
}
type Coat = [type: EnemyType, model: string, name: string];
type Beasts = { coats: Coat[]; named?: string[]; bosses?: [EnemyType, string][] };
const BEASTS: Partial<Record<PetFamily, Beasts>> = {
  bat: { coats: [['bat', 'vampiricduskbat', 'Vampiric Duskbat'], ['nightwing', 'nightwing', 'Greater Kraul Bat'], ['bat', 'noxiousplaguebat', 'Shadowbat'], ['bat', 'darkclawbat', 'Mistbat'],
    ['bat', 'zuldrakbat', "Zul'Drak Bat"]], named: ['Ressan the Needler', 'Blind Hunter'] },
  bear: { coats: [['bear', 'youngforestbear', 'Young Forest Bear'], ['plaguebear', 'angerclawbear', 'Angerclaw Bear'], ['bear', 'bear_icepaw', 'Icepaw Bear'],
    ['bear', 'iceclawbear', 'Ice Claw Bear'], ['bear', 'elderblackbear', 'Elder Black Bear'], ['bear', 'ashenvalebear', 'Ashenvale Bear'], ['bear', 'shardtoothbear', 'Shardtooth Bear']],
    named: ['Bjarn', 'Mangeclaw', 'Old Vicejaw', 'Big Samras', 'Deathclaw', "Ursol'lok", 'Old Grizzlegut', 'Mongress', 'Ursius', 'Hozzer'], bosses: [['sooty', "Ol' Sooty"]] },
  birdofprey: { coats: [['owl', 'owl', 'Winterspring Owl'], ['eagle', 'fjordhawk', 'Fjord Hawk'], ['drake', 'skytalon', 'Emerald Skytalon'], ['eagle', 'goretalonroc', 'Goretalon Roc'], ['owl', 'aviandarkhawk', 'Avian Darkhawk'], ['windroc', 'ravenouswindroc', 'Ravenous Windroc'],
    ['owl', 'ironbeakhunter', 'Ironbeak Hunter']], named: ['Olm the Wise', 'Gutripper', 'Aotona'] },
  boar: { coats: [['boar', 'stonetuskboar', 'Stonetusk Boar'],
    ['boar', 'younggoretusk', 'Young Goretusk'], ['boar', 'greatgoretusk', 'Great Goretusk'], ['boar', 'cragboar', 'Crag Boar']], named: ['Princess', 'Bellygrub', 'Grunter'] },
  carrion: { coats: [['vulture', 'vulture', 'Mesa Buzzard'], ['roc', 'roc', 'Dire Condor'], ['vulture', 'fjordcrow', 'Fjord Crow'], ['windroc', 'bonelasher', 'Bonelasher'], ['vulture', 'carrioncondor', 'Carrion Condor'], ['vulture', 'dragonbonecondor', 'Dragonbone Condor'],
    ['vulture', 'saltflatsscavenger', 'Fleshripper'], ['roc', 'greaterfleshripper', 'Greater Fleshripper'], ['vulture', 'dreadripper', 'Sky Shadow'], ['windroc', 'bonestripperbuzzard', 'Bonestripper Buzzard']],
    named: ['Vultros', 'Lord Condar', 'Spiteflayer', 'Greater Firebird', 'Dreadtalon'], bosses: [['zaricotl', 'Zaricotl']] },
  cat: { coats: [['tiger', 'tiger', 'Zulian Tiger'], ['panther', 'panther', 'Shadow Panther'], ['frostsaber', 'snowleopard', 'Snow Leopard'], ['panther', 'nightsaber', 'Infected Nightstalker Runt'], ['lioness', 'lioness', 'Mountain Lion'], ['lion', 'lion', 'Savannah Prowler'],
    ['lynx', 'springpawstalker', 'Springpaw Stalker'], ['lynx', 'ghostclawlynx', 'Ghostclaw Lynx'], ['lynx', 'cragstalker', 'Crag Stalker'], ['lynx', 'grovestalkerlynx', 'Grovestalker Lynx'], ['tiger', 'dreadsaber', 'Dreadsaber'],
    ['lioness', 'ridgestalkerpatriarch', 'Ridge Huntress'], ['frostsaber', 'moonstalker', 'Moonstalker']],
    named: ['Duskstalker', 'Shadowclaw', 'The Rake', 'Dishu', 'Echeyakee', 'Humar the Pridelord', 'Araga', 'Broken Tooth', "Bhag'thera", "Sin'Dall", 'Sian-Rotam', 'Shy-Rotam', "Rak'shiri", 'Shango', 'Pitch'], bosses: [['bangalash', 'King Bangalash']] },
  chimaera: { coats: [['chimaera', 'fledglingchimaera', 'Fledgling Chimaera'], ['chimaera', 'chimaera_bladewing', 'Bladewing Bloodletter'], ['chimaera', 'vilewingchimaera', 'Vilewing Chimaera'],
    ['chimaera', 'chillwindravager', 'Chillwind Ravager']], named: ['Chimaera Matriarch', 'The Razza', 'Lord Lakmaeran', 'The Evalcharr', 'Nuramoc'], bosses: [['brumeran', 'Brumeran']] },
  corehound: { coats: [['corehound', 'corehound', 'Ancient Core Hound']], named: ['Uvuros'], bosses: [['thebeast', 'The Beast']] },
  crab: { coats: [['crab', 'tidecrawler', 'Tide Crawler'],
    ['crab', 'siltcrawler', 'Silt Crawler'], ['crab', 'spinedcrawler', 'Spined Crawler'], ['crab', 'surfcrawler', 'Surf Crawler']], named: ['Crusty'] },
  crocolisk: { coats: [['crocolisk', 'lochcrocolisk', 'Loch Crocolisk'],
    ['crocolisk', 'wetlandscrocolisk', 'Wetlands Crocolisk'], ['crocolisk', 'dreadmawcrocolisk', 'Dreadmaw Crocolisk'], ['crocolisk', 'deviatecrocolisk', 'Deviate Crocolisk']], named: ['Large Loch Crocolisk', 'Ripscale', 'Deadmire', 'Goretooth'] },
  devilsaur: { coats: [['trex', 'ironhidedevilsaur', 'Ironhide Devilsaur']], named: ['Tyrantus'], bosses: [['mosh', 'King Mosh'], ['kingdred', 'King Dred'], ['krush', 'King Krush']] },
  dragonhawk: { coats: [['dragonhawk', 'crazeddragonhawk', 'Crazed Dragonhawk'], ['dragonhawk', 'phoenixhawk', 'Phoenix-Hawk']] },
  gorilla: { coats: [['gorilla', 'groddocape', 'Groddoc Ape'], ['silverback', 'groddocthunderer', 'Groddoc Thunderer'],
    ['gorilla', 'ungorostomper', "Un'Goro Stomper"], ['silverback', 'ungorothunderer', "Un'Goro Thunderer"], ['gorilla', 'hardknuckleforager', 'Hardknuckle Forager'], ['silverback', 'hardknucklecharger', 'Hardknuckle Charger']], named: ['Kurmokk', 'King Mukla', "U'cha", "Uhk'loc"] },
  hyena: { coats: [['hyena', 'hecklefanghyena', 'Hecklefang Hyena'], ['hyena', 'scarlettrackinghound', 'Scarlet Tracking Hound'], ['hyena', 'onslaughtbloodhound', 'Onslaught Bloodhound'],
    ['hyena', 'starvingsnickerfang', 'Starving Snickerfang'], ['hyena', 'pesterhidehyena', 'Pesterhide Hyena'], ['hyena', 'blisterpawhyena', 'Blisterpaw Hyena']], named: ['Snort the Heckler', 'Steelsnap', 'Giggler', 'Ravage', 'Murderous Blisterpaw'] },
  moth: { coats: [['moth', 'moth', 'Mature Silkwing'], ['moth', 'valemoth', 'Vale Moth'],
    ['moth', 'bloodsporemoth', 'Bloodspore Moth'], ['moth', 'shimmerwingmoth', 'Shimmerwing Moth']], named: ['Aspatha the Broodmother'] },
  netherray: { coats: [['fenray', 'coilfangray', 'Coilfang Ray'], ['netherray', 'netherskate', 'Netherskate'], ['netherray', 'marshfangripper', 'Marshfang Ripper']] },
  raptor: { coats: [['raptor', 'raptor', 'Sunscale Screecher'], ['raptor', 'raptor_razzashi', 'Razzashi Raptor'], ['velociraptor', 'gundrakraptor', 'Gundrak Raptor'], ['raptor', 'bladespireraptor', 'Bladespire Raptor'], ['raptor', 'drakkarigutripper', 'Drakkari Gutripper'],
    ['raptor', 'highlandrazormaw', 'Highland Razormaw'], ['raptor', 'highlandstrider', 'Highland Strider'], ['raptor', 'bloodtalontaillasher', 'Bloodtalon Taillasher']], named: ['Takk the Leaper', 'Ishamuhale', 'Sarltooth', 'Razormaw Matriarch', 'Dart', 'Tethis', "Lar'korwi Mate", "Lar'korwi"] },
  ravager: { coats: [['ravager', 'nethermineravager', 'Nethermine Ravager'], ['ravager', 'razorthornravager', 'Enraged Ravager']] },
  rhino: { coats: [['rhino', 'shardhornrhino', 'Shardhorn Rhino'], ['rhinocalf', 'rhinocalf', 'Wooly Rhino Calf'],
    ['rhino', 'icestepperhino', 'Ice Steppe Rhino']], named: ['Icehorn'] },
  scorpid: { coats: [['scorpid', 'scorpid', 'Scorpid Dunestalker'], ['scorpid', 'silithidcreeper', 'Silithid Creeper'],
    ['scorpid', 'deathlashscorpid', 'Deathlash Scorpid'], ['scorpid', 'scorpokstinger', 'Scorpok Stinger'], ['scorpid', 'clatteringscorpid', 'Clattering Scorpid'], ['scorpid', 'scorpashisnapper', 'Scorpashi Snapper'],
    ['scorpid', 'stonelashflayer', 'Stonelash Flayer'], ['scorpid', 'cleftscorpid', 'Cleft Scorpid']], named: ['Sarkoth', 'Death Flayer', 'Vile Sting', 'Clack the Reaver', 'Krellack'] },
  serpent: { coats: [['snake', 'deviateviper', 'Deviate Viper'], ['serpent', 'unyieldingconstrictor', 'Coilskar Cobra'], ['serpent', 'serpent_sandfury', 'Sandfury Guardian'], ['serpent', 'serpent_razzashi', 'Razzashi Serpent'],
    ['snake', 'murkspitter', 'Murk Spitter'], ['snake', 'razzashiadder', 'Razzashi Adder']], named: ['Venomtip'] },
  silithid: { coats: [['silithidreaver', 'silithidreaver', "Hive'Zora Reaver"], ['silithidreaver', 'reaver_green', "Hive'Zara Soldier"], ['silithidreaver', 'reaver_yellow', "Hive'Zara Soldier"],
    ['silithidreaver', 'veknisswarrior', 'Vekniss Warrior']],
    named: ['Silithid Ravager', 'Haarka the Ravenous', 'Soriid the Devourer', 'Clutchmother Zavas', 'Lapress'] },
  spider: { coats: [['spider', 'spider', 'Night Web Spider'], ['tarantula', 'tarantula_orange', 'Forest Spider'], ['tarantula', 'tarantula', 'Forest Lurker'], ['tarantula', 'tarantula_lava', 'Greater Lava Spider'], ['spiderlurker', 'lurker_lime', 'Webwood Spider'], ['spiderlurker', 'lurker_grey', 'Plains Creeper'],
    ['spiderlurker', 'lurker_orange', 'Greater Tarantula'], ['spiderlurker', 'clifflurker', 'Cliff Lurker'], ['spiderlurker', 'venomstalker', 'Venom Stalker'], ['spiderlurker', 'venommistlurker', 'Venom Mist Lurker'], ['spiderlurker', 'dreadfanglurker', 'Dreadfang Lurker'], ['maexna', 'mystspinner', 'Myst Spinner'], ['maexna', 'darkwebrecluse', 'Darkweb Recluse'], ['tarantula', 'mistcreeper', 'Mist Creeper'], ['tarantula', 'carrionlurker', 'Carrion Lurker'], ['spiderlurker', 'razzashivenombrood', 'Razzashi Venombrood'], ['spiderlurker', 'caverncrawler', 'Cavern Crawler'],
    ['spider', 'spider_pale', 'Witherbark Broodguard'], ['spider', 'spider_amber', 'Leech Stalker'], ['spider', 'spider_green', 'Darkmist Spider'], ['spider', 'glasswebspider', 'Glassweb Spider'], ['maexna', 'trapdoorcrawler', 'Trapdoor Crawler'], ['spider', 'coldmistwidow', 'Coldmist Widow'],
    ['spider', 'venomwebspider', 'Venom Web Spider'], ['spider', 'plaguelurker', 'Plague Lurker'], ['spider', 'ridgespinestalker', 'Ridgespine Stalker'], ['tarantula', 'blackfangtarantula', 'Blackfang Tarantula']],
    named: ['Lady Sathrah', 'Mother Fang', "Sri'skulk", 'Zarakh', 'Naraxis', 'Chatter', 'Shanda the Spinner', 'Leech Widow', 'Creepthess', 'Darkmist Widow', "Rekk'tilac", 'Shadra', 'Gretheer', 'Terror Spinner'], bosses: [['besseleth', 'Besseleth']] },
  spiritbeast: { coats: [], named: ["Loque'nahak", 'Gondria', 'Skoll', 'Arcturis'] },
  sporebat: { coats: [['sporebat', 'sporebat', 'Greater Sporebat']], named: ['Sporewing'] },
  tallstrider: { coats: [['strider', 'foreststrider', 'Foreststrider']], named: ['Strider Clutchmother', 'Mazzranache'] },
  turtle: { coats: [['turtle', 'turtle', 'Oasis Snapjaw'], ['turtle', 'turtle_snapper', 'Lake Snapper'], ['turtle', 'turtle_sand', 'Sand Turtle'],
    ['turtle', 'saltwatersnapjaw', 'Saltwater Snapjaw'], ['turtle', 'sparkleshellsnapper', 'Sparkleshell Snapper'], ['turtle', 'mudrockspikeshell', 'Mudrock Spikeshell']], named: ['Cranky Benj', 'Ironback', 'Gammerita', 'Scalebeard'], bosses: [['kresh', 'Kresh'], ['ghamoora', 'Ghamoo-ra']] },
  warpstalker: { coats: [['warpstalker', 'warpchaser', 'Warp Chaser']] },
  wasp: { coats: [['silithidwasp', 'firefly', 'Umbraglow Stinger'], ['sapphirewasp', 'sapphirewasp', 'Sapphire Hive Drone']], named: ['Blacksting'] },
  windserpent: { coats: [['windserpent', 'windserpent', 'Noxious Flayer'], ['skycoil', 'thunderhawkcloudscraper', 'Thunderhawk Cloudscraper'], ['windserpent', 'quetzscion', "Scion of Quetz'lun"], ['windserpent', 'cobaltserpent', 'Cobalt Serpent'], ['windserpent', 'scalewingserpent', 'Scalewing Serpent'],
    ['windserpent', 'eldercloudserpent', 'Elder Cloud Serpent'], ['windserpent', 'roguevalescreecher', 'Rogue Vale Screecher'], ['windserpent', 'deviatedreadfang', 'Deviate Dreadfang']], named: ['Azzere the Skyblade', 'Hayoc', 'Arash-ethis'], bosses: [['arikara', 'Arikara']] },
  wolf: { coats: [['wolf', 'wolf', 'Gray Forest Wolf'], ['canyonwolf', 'cragcoyote', 'Prairie Wolf'], ['worg', 'worg', 'Mottled Worg'], ['warhound', 'warhound', 'Rabid Warhound'], ['worg', 'saberworg', 'Tundra Wolf'], ['worg', 'fanggoreworg', 'Fanggore Worg'], ['worg', 'frostworg', 'Frostworg'], ['wolf', 'youngblackravager', 'Young Black Ravager'], ['wolf', 'starvingdirewolf', 'Starving Dire Wolf'], ['wolf', 'rabidlongtooth', 'Rabid Longtooth'], ['wolf', 'bloodmauldirewolf', 'Bloodmaul Dire Wolf'],
    ['wolf', 'raggedtimberwolf', 'Ragged Timber Wolf'], ['wolf', 'vilebranchraidingwolf', 'Vilebranch Raiding Wolf'], ['worg', 'emberworg', 'Ember Worg'], ['worg', 'timberworg', 'Timber Worg']],
    named: ['Timber', 'Lupos', 'Gorefang', 'Barnabus', 'Old Cliff Jumper', 'Mist Howler', 'Snarler', 'Deathmaw', 'Death Howl', 'Ironjaw', 'Rema', 'Varg', 'Bjomolf'] },
  worm: { coats: [['borer', 'dredgeworm', 'Dredge Worm'], ['borer', 'murkworm', 'Murk Worm'], ['jormungar', 'jormungar', 'Roaming Jormungar'],
    ['borer', 'dredgestriker', 'Dredge Striker'], ['borer', 'deepborer', 'Deep Borer']], named: ['Oozeworm', 'Grubthor'] },
};
/** How tall one stands as a pet (m), where its body's far longer or wider than its family's others. */
export const PET_HEIGHT: Partial<Record<EnemyType, number>> = { snake: 0.45, netherray: 0.95, fenray: 1.2, windroc: 1.05, spiderlurker: 0.65, tarantula: 0.65, skycoil: 1.7, maexna: 0.65 };
const kindOf = (name: string): EnemyType => { const r = rareNamed(name); return r ? rareType(r) : villainNamed(name)!.type; };
/** Every beast a Hunter can have, in the order the stable master shows them. */
export const PET_LOOKS: PetLook[] = (Object.entries(BEASTS) as [PetFamily, Beasts][]).flatMap(([family, b]) => [
  ...b.coats.map(([type, model, name]): PetLook => ({ id: model, family, name, type, model })),
  ...(b.named ?? []).map((name): PetLook => ({ id: rareCoat(name), family, name, type: kindOf(name) })),
  ...(b.bosses ?? []).map(([type, name]): PetLook => ({ id: type, family, name, type, boss: true })),
]);
const BY_ID = new Map(PET_LOOKS.map(l => [l.id, l]));
/** A beast given a body of its own since it was tamed: what it was called before, for characters who have it. */
const ONCE_AS: Record<string, string> = {
  silithidwasp: 'firefly', warpstalker: 'warpchaser', bat: 'vampiricduskbat', bat_shadow: 'noxiousplaguebat', bat_mist: 'darkclawbat', bear: 'youngforestbear', plaguebear: 'angerclawbear', bear_grizzled: 'youngforestbear', eagle_imperial: 'fjordhawk', eagle_goretalon: 'goretalonroc', windroc: 'ravenouswindroc', boar: 'stonetuskboar', frostsaber: 'snowleopard', tiger_nightstalker: 'nightsaber', lynx_springpaw: 'springpawstalker', lynx: 'ghostclawlynx', chimaera: 'fledglingchimaera', crab: 'tidecrawler', crocolisk: 'lochcrocolisk', trex: 'ironhidedevilsaur', dragonhawk_crazed: 'crazeddragonhawk', dragonhawk_phoenix: 'phoenixhawk', gorilla: 'groddocape', silverback: 'groddocthunderer', hyena: 'hecklefanghyena', moth_vale: 'valemoth', fenray: 'coilfangray', netherray: 'netherskate', velociraptor: 'gundrakraptor', ravager: 'nethermineravager', ravager_specimen: 'nethermineravager', ravager_bloodmyst: 'razorthornravager', rhino: 'shardhornrhino', snake: 'deviateviper', serpent: 'unyieldingconstrictor', lurker_red: 'clifflurker', rarebonespider: 'razzashivenombrood', spider_glass: 'glasswebspider', spider_coldmist: 'coldmistwidow', strider: 'foreststrider', strider_timber: 'foreststrider', skycoil: 'thunderhawkcloudscraper', canyonwolf: 'cragcoyote', borer: 'dredgeworm', borer_red: 'dredgeworm', borer_teal: 'murkworm',
};
for (const [was, now] of Object.entries(ONCE_AS)) BY_ID.set(was, BY_ID.get(now)!);
export const petLook = (id: string | null | undefined): PetLook | undefined => (id ? BY_ID.get(id) : undefined);
export const looksOf = (f: PetFamily) => PET_LOOKS.filter(l => l.family === f);

/** Drawn as one of the beasts above, but WoW lets no Hunter tame it: slaying one gains nothing. */
export const UNTAMED = new Set<string>([
  'Hazzali Wasp', 'Plagued Bat',
  'Cursed Darkhound', 'Deviate Lurker', 'Silithid Invader', "Zukk'ash Wasp", "Zukk'ash Worker", 'Hazzali Tunneler', 'Gorishi Wasp', "Hive'Zora Wasp", 'Tomb Reaver',
  'Subterranean Diemetradon', 'Spire Spider', 'Spire Scorpid', 'Dragonflayer Hunting Hound', 'Male Frost Leopard', 'Bonescythe Ravager', 'Hyldsmeet Warbear', 'Crystalweb Weaver', 'Hungry Jormungar',
  'Scourgebeak Fleshripper', 'Skittering Infector', "Ahn'kahar Web Winder", 'Spitting Cobra', 'Drakkari Rhino', 'Unyielding Constrictor', 'Sanctum Sentry', 'Winter Jormungar', 'Marauding Crust Burster',
  'Razorthorn Ravager', 'Bone Crawler', 'Aether Ray', 'Greater Crust Burster', "Vekh'nir Dreadhawk", 'Nethermine Burster', 'Underbog Frenzy', 'Bloodwarder Falconer', 'Durnholde Tracking Hound',
  'Toxic Sporebat', 'Shadowmoon Riding Hound', 'Frenzied Bat', 'Stinkhorn Striker', 'Qiraji Scorpion',
]);
/** A slain mob's look, if it's one of a kind's own that can be tamed. (`model`: what it was drawn with; `name`: what it's called there.) */
export const lookSlain = (model: string, name: string) => { const l = BY_ID.get(model); return l?.model && !UNTAMED.has(name) ? l.id : undefined; };

/** What's been slain, as the stats have it. */
export interface Slain { beasts?: Record<string, number>; kills?: Record<string, number>; rares?: Record<string, number>; villains?: Record<string, number> }
export const lookUnlocked = (l: PetLook, s: Slain) => !!(l.model ? s.beasts?.[l.id] || Object.entries(ONCE_AS).some(([was, now]) => now === l.id && s.beasts?.[was]) : s.kills?.[l.id] || s.rares?.[l.name] || s.villains?.[l.name]);

/** Kills counted by kind alone, till each beast's own were (2026-12-30): the kind's plainest look, or its family's for kinds with none here that could be tamed then. */
const ONCE: Partial<Record<EnemyType, string>> = { silvermane: 'wolf', plagueboar: 'boar', warboar: 'boar', spiderlurker: 'lurker_lime', dragonhawk: 'dragonhawk_crazed', eagle: 'eagle_imperial' };
export const beastsFromKills = (kills: Record<string, number> = {}): Record<string, number> => {
  const out: Record<string, number> = {};
  for (const [t, n] of Object.entries(kills)) { const l = BY_ID.get(ONCE[t as EnemyType] ?? t), id = l?.id ?? t; if (l?.model) out[id] = (out[id] ?? 0) + n; }
  return out;
};
