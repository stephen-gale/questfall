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
  bat: { coats: [['bat', 'bat', 'Vampiric Duskbat'], ['nightwing', 'nightwing', 'Monstrous Plaguebat'], ['bat', 'bat_shadow', 'Shadowbat'], ['bat', 'bat_mist', 'Mistbat']], named: ['Ressan the Needler', 'Blind Hunter'] },
  bear: { coats: [['bear', 'bear', 'Young Forest Bear'], ['plaguebear', 'plaguebear', 'Angerclaw Bear'], ['bear', 'bear_grizzled', 'Grizzled Brown Bear'], ['bear', 'bear_icepaw', 'Icepaw Bear']],
    named: ['Bjarn', 'Mangeclaw', 'Old Vicejaw', 'Big Samras', 'Deathclaw', "Ursol'lok", 'Old Grizzlegut', 'Mongress', 'Ursius', 'Hozzer'], bosses: [['sooty', "Ol' Sooty"]] },
  birdofprey: { coats: [['owl', 'owl', 'Winterspring Owl'], ['eagle', 'eagle_imperial', 'Fjord Hawk'], ['drake', 'skytalon', 'Emerald Skytalon'], ['eagle', 'eagle_goretalon', 'Goretalon Roc'], ['owl', 'aviandarkhawk', 'Avian Darkhawk'], ['windroc', 'windroc', 'Ravenous Windroc']], named: ['Olm the Wise', 'Gutripper', 'Aotona'] },
  boar: { coats: [['boar', 'boar', 'Stonetusk Boar']], named: ['Princess', 'Bellygrub', 'Grunter'] },
  carrion: { coats: [['vulture', 'vulture', 'Fleshripper'], ['roc', 'roc', 'Greater Fleshripper'], ['vulture', 'fjordcrow', 'Fjord Crow'], ['windroc', 'bonelasher', 'Bonelasher'], ['vulture', 'carrioncondor', 'Carrion Condor'], ['vulture', 'dragonbonecondor', 'Dragonbone Condor']],
    named: ['Vultros', 'Lord Condar', 'Spiteflayer', 'Greater Firebird', 'Dreadtalon'], bosses: [['zaricotl', 'Zaricotl']] },
  cat: { coats: [['tiger', 'tiger', 'Zulian Tiger'], ['panther', 'panther', 'Shadow Panther'], ['frostsaber', 'frostsaber', 'Frostsaber'], ['panther', 'tiger_nightstalker', 'Infected Nightstalker Runt'], ['lioness', 'lioness', 'Mountain Lion'], ['lion', 'lion', 'Ridge Stalker Patriarch'],
    ['lynx', 'lynx_springpaw', 'Springpaw Stalker'], ['lynx', 'lynx', 'Ghostclaw Lynx'], ['lynx', 'cragstalker', 'Crag Stalker'], ['lynx', 'grovestalkerlynx', 'Grovestalker Lynx'], ['tiger', 'dreadsaber', 'Dreadsaber']],
    named: ['Duskstalker', 'Shadowclaw', 'The Rake', 'Dishu', 'Echeyakee', 'Humar the Pridelord', 'Araga', 'Broken Tooth', "Bhag'thera", "Sin'Dall", 'Sian-Rotam', 'Shy-Rotam', "Rak'shiri", 'Shango', 'Pitch'], bosses: [['bangalash', 'King Bangalash']] },
  chimaera: { coats: [['chimaera', 'chimaera', 'Fledgling Chimaera'], ['chimaera', 'chimaera_bladewing', 'Bladewing Bloodletter'], ['chimaera', 'vilewingchimaera', 'Vilewing Chimaera']], named: ['Chimaera Matriarch', 'The Razza', 'Lord Lakmaeran', 'The Evalcharr', 'Nuramoc'], bosses: [['brumeran', 'Brumeran']] },
  corehound: { coats: [['corehound', 'corehound', 'Ancient Core Hound']], named: ['Uvuros'], bosses: [['thebeast', 'The Beast']] },
  crab: { coats: [['crab', 'crab', 'Tide Crawler']], named: ['Crusty'] },
  crocolisk: { coats: [['crocolisk', 'crocolisk', 'Loch Crocolisk']], named: ['Large Loch Crocolisk', 'Ripscale', 'Deadmire', 'Goretooth'] },
  devilsaur: { coats: [['trex', 'trex', 'Ironhide Devilsaur']], named: ['Tyrantus'], bosses: [['mosh', 'King Mosh'], ['kingdred', 'King Dred'], ['krush', 'King Krush']] },
  dragonhawk: { coats: [['dragonhawk', 'dragonhawk_crazed', 'Crazed Dragonhawk'], ['dragonhawk', 'dragonhawk_phoenix', 'Phoenix-Hawk']] },
  gorilla: { coats: [['gorilla', 'gorilla', 'Groddoc Ape'], ['silverback', 'silverback', 'Groddoc Thunderer']], named: ['Kurmokk', 'King Mukla', "U'cha", "Uhk'loc"] },
  hyena: { coats: [['hyena', 'hyena', 'Hecklefang Hyena'], ['hyena', 'scarlettrackinghound', 'Scarlet Tracking Hound'], ['hyena', 'onslaughtbloodhound', 'Onslaught Bloodhound']], named: ['Snort the Heckler', 'Steelsnap', 'Giggler', 'Ravage', 'Murderous Blisterpaw'] },
  moth: { coats: [['moth', 'moth', 'Royal Blue Flutterer'], ['moth', 'moth_vale', 'Vale Moth']], named: ['Aspatha the Broodmother'] },
  netherray: { coats: [['fenray', 'fenray', 'Coilfang Ray'], ['netherray', 'netherray', 'Netherskate'], ['netherray', 'marshfangripper', 'Marshfang Ripper']] },
  raptor: { coats: [['raptor', 'raptor', 'Bloodfen Raptor'], ['raptor', 'raptor_razzashi', 'Razzashi Raptor'], ['velociraptor', 'velociraptor', 'Gundrak Raptor'], ['raptor', 'bladespireraptor', 'Bladespire Raptor'], ['raptor', 'drakkarigutripper', 'Drakkari Gutripper']], named: ['Takk the Leaper', 'Ishamuhale', 'Sarltooth', 'Razormaw Matriarch', 'Dart', 'Tethis', "Lar'korwi Mate", "Lar'korwi"] },
  ravager: { coats: [['ravager', 'ravager', 'Nethermine Ravager'], ['ravager', 'ravager_specimen', 'Ravager Specimen'], ['ravager', 'ravager_bloodmyst', 'Enraged Ravager']] },
  rhino: { coats: [['rhino', 'rhino', 'Shardhorn Rhino'], ['rhinocalf', 'rhinocalf', 'Wooly Rhino Calf']], named: ['Icehorn'] },
  scorpid: { coats: [['scorpid', 'scorpid', 'Clattering Scorpid'], ['scorpid', 'silithidcreeper', 'Silithid Creeper']], named: ['Sarkoth', 'Death Flayer', 'Vile Sting', 'Clack the Reaver', 'Krellack'] },
  serpent: { coats: [['snake', 'snake', 'Deviate Viper'], ['serpent', 'serpent', 'Coilskar Cobra'], ['serpent', 'serpent_sandfury', 'Sandfury Guardian'], ['serpent', 'serpent_razzashi', 'Razzashi Serpent']], named: ['Venomtip'] },
  silithid: { coats: [['silithidreaver', 'silithidreaver', "Hive'Zora Reaver"], ['silithidreaver', 'reaver_green', "Hive'Zara Soldier"], ['silithidreaver', 'reaver_yellow', "Hive'Zara Soldier"]],
    named: ['Silithid Ravager', 'Haarka the Ravenous', 'Soriid the Devourer', 'Clutchmother Zavas', 'Lapress'] },
  spider: { coats: [['spider', 'spider', 'Venom Web Spider'], ['tarantula', 'tarantula_orange', 'Forest Spider'], ['tarantula', 'tarantula', 'Forest Lurker'], ['tarantula', 'tarantula_lava', 'Greater Lava Spider'], ['spiderlurker', 'lurker_lime', 'Webwood Spider'], ['spiderlurker', 'lurker_grey', 'Plains Creeper'],
    ['spiderlurker', 'lurker_orange', 'Greater Tarantula'], ['spiderlurker', 'lurker_red', 'Cliff Lurker'], ['spiderlurker', 'venomstalker', 'Venom Stalker'], ['spiderlurker', 'venommistlurker', 'Venom Mist Lurker'], ['spiderlurker', 'dreadfanglurker', 'Dreadfang Lurker'], ['maexna', 'mystspinner', 'Myst Spinner'], ['maexna', 'darkwebrecluse', 'Darkweb Recluse'], ['tarantula', 'mistcreeper', 'Mist Creeper'], ['tarantula', 'carrionlurker', 'Carrion Lurker'], ['spiderlurker', 'rarebonespider', 'Razzashi Venombrood'], ['spiderlurker', 'caverncrawler', 'Cavern Crawler'],
    ['spider', 'spider_pale', 'Plague Lurker'], ['spider', 'spider_amber', 'Leech Stalker'], ['spider', 'spider_green', 'Darkmist Spider'], ['spider', 'spider_glass', 'Glassweb Spider'], ['maexna', 'trapdoorcrawler', 'Trapdoor Crawler'], ['spider', 'spider_coldmist', 'Coldmist Widow']],
    named: ['Lady Sathrah', 'Mother Fang', "Sri'skulk", 'Zarakh', 'Naraxis', 'Chatter', 'Shanda the Spinner', 'Leech Widow', 'Creepthess', 'Darkmist Widow', "Rekk'tilac", 'Shadra', 'Gretheer', 'Terror Spinner'], bosses: [['besseleth', 'Besseleth']] },
  spiritbeast: { coats: [], named: ["Loque'nahak", 'Gondria', 'Skoll', 'Arcturis'] },
  sporebat: { coats: [['sporebat', 'sporebat', 'Greater Sporebat']], named: ['Sporewing'] },
  tallstrider: { coats: [['strider', 'strider', 'Foreststrider'], ['strider', 'strider_timber', 'Timberstrider']], named: ['Strider Clutchmother', 'Mazzranache'] },
  turtle: { coats: [['turtle', 'turtle', 'Oasis Snapjaw'], ['turtle', 'turtle_snapper', 'Lake Snapper'], ['turtle', 'turtle_sand', 'Sand Turtle']], named: ['Cranky Benj', 'Ironback', 'Gammerita', 'Scalebeard'], bosses: [['kresh', 'Kresh'], ['ghamoora', 'Ghamoo-ra']] },
  warpstalker: { coats: [['warpstalker', 'warpstalker', 'Warp Stalker'], ['warpstalker', 'warpchaser', 'Warp Chaser']] },
  wasp: { coats: [['silithidwasp', 'firefly', 'Umbraglow Stinger'], ['sapphirewasp', 'sapphirewasp', 'Sapphire Hive Drone']], named: ['Blacksting'] },
  windserpent: { coats: [['windserpent', 'windserpent', 'Greater Thunderhawk'], ['skycoil', 'skycoil', 'Thunderhawk Cloudscraper'], ['windserpent', 'quetzscion', "Scion of Quetz'lun"], ['windserpent', 'cobaltserpent', 'Cobalt Serpent'], ['windserpent', 'scalewingserpent', 'Scalewing Serpent']], named: ['Azzere the Skyblade', 'Hayoc', 'Arash-ethis'], bosses: [['arikara', 'Arikara']] },
  wolf: { coats: [['wolf', 'wolf', 'Gray Forest Wolf'], ['canyonwolf', 'canyonwolf', 'Prairie Wolf'], ['worg', 'worg', 'Mottled Worg'], ['warhound', 'warhound', 'Rabid Warhound'], ['worg', 'saberworg', 'Tundra Wolf'], ['worg', 'fanggoreworg', 'Fanggore Worg'], ['worg', 'frostworg', 'Frostworg'], ['wolf', 'youngblackravager', 'Young Black Ravager'], ['wolf', 'starvingdirewolf', 'Starving Dire Wolf'], ['wolf', 'rabidlongtooth', 'Rabid Longtooth'], ['wolf', 'bloodmauldirewolf', 'Bloodmaul Dire Wolf']],
    named: ['Timber', 'Lupos', 'Gorefang', 'Barnabus', 'Old Cliff Jumper', 'Mist Howler', 'Snarler', 'Deathmaw', 'Death Howl', 'Ironjaw', 'Rema', 'Varg', 'Bjomolf'] },
  worm: { coats: [['borer', 'borer', 'Dredge Worm'], ['borer', 'borer_red', 'Earthborer'], ['borer', 'borer_teal', 'Murk Worm'], ['jormungar', 'jormungar', 'Roaming Jormungar']], named: ['Oozeworm', 'Grubthor'] },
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
const ONCE_AS: Record<string, string> = { silithidwasp: 'firefly' };
for (const [was, now] of Object.entries(ONCE_AS)) BY_ID.set(was, BY_ID.get(now)!);
export const petLook = (id: string | null | undefined): PetLook | undefined => (id ? BY_ID.get(id) : undefined);
export const looksOf = (f: PetFamily) => PET_LOOKS.filter(l => l.family === f);

/** Drawn as one of the beasts above, but WoW lets no Hunter tame it: slaying one gains nothing. */
export const UNTAMED = new Set<string>([
  'Hazzali Wasp',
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
  for (const [t, n] of Object.entries(kills)) { const id = ONCE[t as EnemyType] ?? t; if (BY_ID.get(id)?.model) out[id] = (out[id] ?? 0) + n; }
  return out;
};
