// Every other boss of WoW's smaller dungeons (Steve 2026-12-28, of the 58 that had only their last: "Yes do all"): each waits in his own
// room (`ZoneMap.bosses`, set by scripts/wow-maps/dungeonbosses.txt), on his kind's body in his WoW picture's colours and clothes, with
// what WoW has him cast. You may walk past any of them. The list, whose picture, and who's left out: docs/dungeon-bosses.md.
import type { EnemyDef, EnemyType } from './tuning';
import type { Guardian, GuardianId, GuardianMove, MoveLook } from './guardians';
import type { ZoneId } from './maps/zones';

export type DungeonBossId = 'oggleflint' | 'jergosh' | 'bazzalan'
  | 'anacondra' | 'cobrahn' | 'kresh' | 'pythas' | 'skum' | 'serpentis' | 'verdan'
  | 'rhahkzor' | 'sneedshredder' | 'sneed' | 'gilnid' | 'smite' | 'cookie' | 'greenskin'
  | 'rethilgore' | 'razorclaw' | 'silverlaine' | 'springvale' | 'odo' | 'fenrus' | 'nandos'
  | 'ghamoora' | 'sarevess' | 'gelihast' | 'lorgusjett' | 'serrakis' | 'kelris'
  | 'targorr' | 'deepfury' | 'hamhock' | 'dextren'
  | 'techbot' | 'grubbis' | 'fallout' | 'electrocutioner' | 'pummeler'
  | 'roogug' | 'aggem' | 'jargba' | 'ramtusk' | 'agathelos'
  | 'vishas'
  | 'loksey'
  | 'fairbanks' | 'mograine'
  | 'tutenkash' | 'mordresh' | 'glutton'
  | 'revelosh' | 'ironaya' | 'stonekeeper' | 'galgann' | 'grimlok'
  | 'antusul' | 'theka' | 'zumrah' | 'nekrum' | 'sezzziz' | 'velratha' | 'gahzrilla'
  | 'noxxion' | 'razorlash' | 'vyletongue' | 'celebras' | 'landslide' | 'gizlock' | 'rotgrip'
  | 'atalalarion' | 'dreamscythe' | 'weaver' | 'jammalan' | 'morphaz' | 'hazzas' | 'hakkaravatar'
  | 'gerstahn' | 'roccor' | 'grebmar' | 'gorosh' | 'grizzle' | 'eviscerator' | 'okthor' | 'anubshiah' | 'hedrum' | 'loregrain' | 'incendius' | 'stilgiss' | 'fineous' | 'baelgar' | 'angerforge' | 'argelmach' | 'hurley' | 'phalanx' | 'ribbly' | 'plugger' | 'flamelash' | 'doomrel' | 'magmus'
  | 'omokk' | 'voshgajin' | 'voone' | 'smolderweb' | 'urok' | 'zigris' | 'halycon' | 'gizrul'
  | 'emberseer' | 'solakar' | 'goraluk' | 'rend' | 'gyth' | 'thebeast'
  | 'zevrim' | 'hydrospawn' | 'lethtendris'
  | 'tendris' | 'illyanna' | 'kalendris' | 'immolthar'
  | 'moldar' | 'kreeg' | 'fengus' | 'slipkik' | 'kromcrush' | 'chorush'
  | 'kirtonos' | 'jandice' | 'rattlegore' | 'marduk' | 'vectus' | 'rasfrostwhisper' | 'malicia' | 'krastinov' | 'polkelt' | 'ravenian' | 'alexei' | 'illucia'
  | 'unforgiven' | 'timmy' | 'willey' | 'malor' | 'galford'
  | 'anastari' | 'nerubenkan' | 'maleki' | 'barthilas' | 'ramstein'
  | 'gargolmar' | 'omor'
  | 'themaker' | 'broggok'
  | 'nethekurse' | 'porung' | 'omrogg'
  | 'mennu' | 'rokmar'
  | 'hungarfen' | 'ghazan' | 'muselek'
  | 'thespia' | 'steamrigger'
  | 'pandemonius' | 'tavarok' | 'yor'
  | 'shirrak'
  | 'syth' | 'anzu'
  | 'hellmaw' | 'blackheart' | 'vorpil'
  | 'lieutenantdrake' | 'skarloc'
  | 'deja' | 'temporus'
  | 'gyrokill' | 'ironhand' | 'capacitus' | 'sepethrea'
  | 'sarannis' | 'freywinn' | 'thorngrin' | 'laj'
  | 'zereketh' | 'dalliah' | 'soccothrates'
  | 'selin' | 'vexallus' | 'delrissa';
/** A kind's boss, a third bigger than it: how wide, how far he reaches, how long he winds up, how fast he goes, his health and his blow. */
const BODIES = {
  man: [0.56, 1.9, 0.95, 3.6, 950, 21], heavy: [0.62, 2.1, 1.1, 3.1, 1150, 24], caster: [0.56, 1.8, 1.05, 3.1, 850, 19], big: [0.8, 2.6, 1.2, 3.1, 1150, 25], giant: [1.13, 3.1, 1.4, 2.4, 1250, 28],
  trogg: [0.66, 2.1, 1.05, 3.3, 1000, 22], goblin: [0.52, 1.7, 0.85, 3.8, 850, 19], murloc: [0.56, 1.9, 0.85, 3.7, 900, 20], worgen: [0.73, 2.1, 0.9, 4, 1050, 23], wolf: [0.6, 1.8, 0.8, 4.6, 1000, 22], boar: [0.75, 2.2, 1, 4.2, 1150, 24],
  turtle: [1.1, 2.5, 1.1, 2.6, 1250, 23], lizard: [1.4, 3, 1.1, 3.4, 1300, 26], threshadon: [1.13, 3, 1.15, 3.2, 1200, 25], bot: [0.95, 2.6, 1.15, 2.8, 1150, 24], spiderbot: [0.95, 2.5, 1.05, 3.4, 1150, 23], shapeless: [0.86, 2.3, 1.05, 2.9, 1150, 22],
} satisfies Record<string, [number, number, number, number, number, number]>;
type Body = keyof typeof BODIES;
type Shot = NonNullable<EnemyDef['ranged']>['shot'];

const nova = (name: string, look: MoveLook, hit = 1.3, radius = 4.2, every = 11): GuardianMove => ({ kind: 'nova', name, look, every, time: 1.5, radius, hit });
const blow = (name: string, look: MoveLook, hit = 1.5, every = 9): GuardianMove => ({ kind: 'blow', name, look, every, time: 1.1, reach: 3.4, hit });
const charge = (name: string, look: MoveLook, hit = 1.3): GuardianMove => ({ kind: 'charge', name, look, every: 12, time: 0.8, from: 5, hit });
const bolt = (name: string, look: MoveLook, shot: Shot, hit = 1.4, every = 8): GuardianMove => ({ kind: 'bolt', name, look, every, time: 1.6, hit, shot, speed: 10 });
const heal = (name: string, look: MoveLook = 'water', share = 0.08): GuardianMove => ({ kind: 'heal', name, look, every: 22, time: 2.4, below: 0.6, share });
const call = (name: string, look: MoveLook, type: EnemyType, n = 2, at = [0.6], as?: string): GuardianMove => ({ kind: 'call', name, look, at, type, n, ...(as ? { as } : {}) });
const enrage = (name: string, look: MoveLook = 'blood', hit = 1.3): GuardianMove => ({ kind: 'enrage', name, look, below: 0.35, hit });

/** (`shot`: he casts from a few strides off.) */
const boss = (zone: ZoneId, name: string, base: Guardian['base'], body: Body, moves: GuardianMove[], q: { shot?: Shot; clip?: string; at?: number; idle?: string } = {}): Guardian => {
  const [radius, reach, windup, speed, hp, damage] = BODIES[body];
  return { zone, room: true, name, base, escort: base, moves, ...(q.idle ? { idle: q.idle } : {}), def: { hp, damage, radius, reach, windup, speed, ...(q.shot ? { ranged: { shot: q.shot, speed: 10, range: 5 } } : {}), ...(q.clip ? { clipAttack: q.clip, clipImpact: q.at ?? 0.55 } : {}) } };
};
const CHOP = { clip: '1H_Melee_Attack_Chop' }, TWO = { clip: '2H_Melee_Attack_Chop', at: 0.78 }, PAIR = { clip: 'Dualwield_Melee_Attack_Slice', at: 0.45 };

export const DUNGEON_BOSSES: Record<DungeonBossId, Guardian> = {
  // Ragefire Chasm.
  oggleflint: boss('ragefire', 'Oggleflint', 'trogg', 'trogg', [nova('Cleave', 'earth', 1.4, 3.6), blow('Strike', 'blood')]),
  jergosh: boss('ragefire', 'Jergosh the Invoker', 'pactenforcer', 'caster', [bolt('Immolate', 'fire', 'fireball'), nova('Curse of Weakness', 'venom', 1, 5, 14)], CHOP),
  bazzalan: boss('ragefire', 'Bazzalan', 'satyrrogue', 'man', [blow('Sinister Strike', 'blood', 1.4, 7), blow('Poison', 'venom', 1.6, 12)]),
  // Wailing Caverns: the Druids of the Fang, and what grew there.
  anacondra: boss('wailingcaverns', 'Lady Anacondra', 'nightelfdruid', 'caster', [bolt('Lightning Bolt', 'storm', 'lightning'), heal('Healing Touch')], { shot: 'lightning' }),
  cobrahn: boss('wailingcaverns', 'Lord Cobrahn', 'nightelfdruid', 'man', [bolt('Lightning Bolt', 'storm', 'lightning'), blow('Poison', 'venom', 1.5, 10), heal('Healing Touch'), enrage('Cobrahn Serpent Form', 'venom')], CHOP),
  kresh: boss('wailingcaverns', 'Kresh', 'turtle', 'turtle', [blow('Bite', 'blood', 1.6), nova('Trample', 'earth', 1.1, 3.8, 13)]),
  pythas: boss('wailingcaverns', 'Lord Pythas', 'nightelfdruid', 'man', [nova('Thunderclap', 'storm', 1.3, 4.6), bolt('Lightning Bolt', 'storm', 'lightning'), heal('Healing Touch')], TWO),
  skum: boss('wailingcaverns', 'Skum', 'thunderlizard', 'lizard', [bolt('Chained Bolt', 'storm', 'lightning', 1.3, 7), charge('Gore', 'earth')]),
  serpentis: boss('wailingcaverns', 'Lord Serpentis', 'nightelfdruid', 'man', [bolt('Lightning Bolt', 'storm', 'lightning', 1.5, 7), heal('Healing Touch', 'water', 0.1)], TWO),
  verdan: boss('wailingcaverns', 'Verdan the Everliving', 'bogbeast', 'giant', [nova('Grasping Vines', 'venom', 1.3, 5.6, 12), blow('Slam', 'earth')]),
  // The Deadmines.
  rhahkzor: boss('cave', 'Rhahk\'Zor', 'ogre', 'giant', [nova('Rhahk\'Zor Slam', 'earth', 1.4, 4.6), blow('Strike', 'blood')]),
  sneedshredder: boss('cave', 'Sneed\'s Shredder', 'shredder', 'giant', [nova('Terrify', 'storm', 1, 5, 14), blow('Distracting Pain', 'blood', 1.6)]),
  sneed: boss('cave', 'Sneed', 'goblin', 'goblin', [blow('Disarm', 'earth', 1.3, 8), blow('Gouge', 'blood', 1.6, 12)]),
  gilnid: boss('cave', 'Gilnid', 'goblin', 'goblin', [bolt('Molten Metal', 'fire', 'fireball', 1.5), nova('Melt Ore', 'fire', 1.1, 4, 14)]),
  smite: boss('cave', 'Mr. Smite', 'tauren', 'big', [nova('Smite Stomp', 'earth', 1.3, 5.2, 12), blow('Smite Slam', 'earth', 1.7, 9), enrage('Thrash')], CHOP),
  cookie: boss('cave', 'Cookie', 'murloc', 'murloc', [bolt('Acid Splash', 'venom', 'hex', 1.3), heal('Cookie\'s Cooking', 'fire', 0.12)]),
  greenskin: boss('cave', 'Captain Greenskin', 'goblin', 'goblin', [nova('Cleave', 'blood', 1.4, 3.6), bolt('Poisoned Harpoon', 'venom', 'spear', 1.5, 11)]),
  // Shadowfang Keep.
  rethilgore: boss('shadowfang', 'Rethilgore', 'worgen', 'worgen', [bolt('Soul Drain', 'venom', 'shadow', 1.4, 10), blow('Rend', 'blood')]),
  razorclaw: boss('shadowfang', 'Razorclaw the Butcher', 'worgen', 'worgen', [heal('Butcher Drain', 'blood', 0.1), nova('Cleave', 'blood', 1.4, 3.6), blow('Rend', 'blood')]),
  silverlaine: boss('shadowfang', 'Baron Silverlaine', 'crusader', 'man', [nova('Veil of Shadow', 'venom', 1.2, 5, 12), blow('Strike', 'blood')], CHOP),
  springvale: boss('shadowfang', 'Commander Springvale', 'crusader', 'heavy', [blow('Hammer of Justice', 'storm', 1.6, 11), heal('Holy Light', 'storm', 0.12)], CHOP),
  odo: boss('shadowfang', 'Odo the Blindwatcher', 'worgen', 'worgen', [nova('Howling Rage', 'blood', 1.1, 5, 12), enrage('Howling Rage')]),
  fenrus: boss('shadowfang', 'Fenrus the Devourer', 'wolf', 'wolf', [bolt('Toxic Saliva', 'venom', 'hex', 1.4), charge('Pounce', 'blood')]),
  nandos: boss('shadowfang', 'Wolf Master Nandos', 'worgen', 'worgen', [call('Call Bleak Worg', 'blood', 'worg', 1, [0.8, 0.5, 0.25]), blow('Rend', 'blood')]),
  // Blackfathom Deeps.
  ghamoora: boss('blackfathom', 'Ghamoo-ra', 'turtle', 'turtle', [nova('Trample', 'earth', 1.4, 4.8), blow('Bite', 'blood')]),
  sarevess: boss('blackfathom', 'Lady Sarevess', 'nagacaster', 'caster', [bolt('Forked Lightning', 'storm', 'lightning', 1.5), nova('Frost Nova', 'frost', 1.1, 5, 13)], { shot: 'waterbolt' }),
  gelihast: boss('blackfathom', 'Gelihast', 'murloc', 'murloc', [blow('Net', 'water', 1.3, 10), nova('Cleave', 'blood', 1.4, 3.6)]),
  lorgusjett: boss('blackfathom', 'Lorgus Jett', 'duskdoomsayer', 'heavy', [bolt('Lightning Bolt', 'storm', 'lightning', 1.4), nova('Lightning Shield', 'storm', 1.1, 3.8, 12)], CHOP),
  serrakis: boss('blackfathom', 'Old Serra\'kis', 'threshadon', 'threshadon', [heal('Leech Pulse', 'blood', 0.08), nova('Leech Pulse', 'blood', 1.1, 5, 12), blow('Bite', 'blood')]),
  kelris: boss('blackfathom', 'Twilight Lord Kelris', 'duskdoomsayer', 'caster', [bolt('Mind Blast', 'venom', 'shadow', 1.6, 7), nova('Sleep', 'storm', 1, 5, 14)], { shot: 'shadow' }),
  // The Stockade.
  targorr: boss('stockade', 'Targorr the Dread', 'orc', 'heavy', [blow('Thrash', 'blood', 1.6, 8), enrage('Enrage')], PAIR),
  deepfury: boss('stockade', 'Kam Deepfury', 'ironguard', 'heavy', [blow('Shield Slam', 'earth', 1.6, 9), nova('Shield Wall', 'earth', 1, 3.8, 14)], CHOP),
  hamhock: boss('stockade', 'Hamhock', 'ogremage', 'giant', [bolt('Chain Lightning', 'storm', 'lightning', 1.4), enrage('Bloodlust')], { shot: 'lightning' }),
  dextren: boss('stockade', 'Dextren Ward', 'bandit', 'man', [nova('Frightening Shout', 'blood', 1.1, 5, 13), blow('Strike', 'blood')], CHOP),
  // Gnomeregan.
  techbot: boss('gnomeregan', 'Techbot', 'compactbot', 'bot', [nova('Battle Net', 'storm', 1.2, 4.6, 12), heal('Patch', 'storm', 0.08)]),
  grubbis: boss('gnomeregan', 'Grubbis', 'trogg', 'trogg', [nova('Ground Slam', 'earth', 1.4, 4), blow('Strike', 'blood')]),
  fallout: boss('gnomeregan', 'Viscous Fallout', 'waterelemental', 'shapeless', [nova('Toxic Volley', 'venom', 1.2, 6, 12), blow('Radiation', 'venom')]),
  electrocutioner: boss('gnomeregan', 'Electrocutioner 6000', 'arachnobot', 'spiderbot', [bolt('Chain Bolt', 'storm', 'lightning', 1.3), nova('Megavolt', 'storm', 1.4, 5, 13), blow('Shock', 'storm', 1.4, 10)]),
  pummeler: boss('gnomeregan', 'Crowd Pummeler 9-60', 'compactbot', 'bot', [nova('Crowd Pummel', 'earth', 1.3, 4.6), nova('Trample', 'earth', 1.1, 4, 15), blow('Arcing Smash', 'blood')]),
  // Razorfen Kraul.
  roogug: boss('razorfenkraul', 'Roogug', 'earthcaller', 'caster', [bolt('Lightning Bolt', 'storm', 'lightning'), call('Summon Earth Rumbler', 'earth', 'rockelemental', 1)], { shot: 'lightning' }),
  aggem: boss('razorfenkraul', 'Aggem Thorncurse', 'quilboar', 'trogg', [call('Summon Boar Spirit', 'storm', 'boar', 1, [0.75]), heal('Chain Heal', 'storm', 0.1), blow('Strike', 'blood')]),
  jargba: boss('razorfenkraul', 'Death Speaker Jargba', 'quilboar', 'heavy', [bolt('Shadow Bolt', 'venom', 'shadow', 1.5, 7), nova('Dominate Mind', 'venom', 1, 5, 15)], CHOP),
  ramtusk: boss('razorfenkraul', 'Overlord Ramtusk', 'quilboar', 'heavy', [nova('Thunderclap', 'storm', 1.3, 4.8), blow('Whirling Barrage', 'blood', 1.6)], CHOP),
  agathelos: boss('razorfenkraul', 'Agathelos the Raging', 'warboar', 'boar', [charge('Rushing Charge', 'earth', 1.4), blow('Rampage', 'blood', 1.4, 8), enrage('Enrage')]),
  // The Scarlet Monastery's four wings (the Armory has only Herod).
  vishas: boss('scarletgraveyard', 'Interrogator Vishas', 'crusader', 'man', [bolt('Immolate', 'fire', 'fireball', 1.4), blow('Interrogate', 'blood', 1.5, 10)], CHOP),
  loksey: boss('scarletlibrary', 'Houndmaster Loksey', 'crusader', 'heavy', [nova('Battle Shout', 'blood', 1, 4.6, 14), blow('Strike', 'blood'), enrage('Bloodlust')], TWO),
  fairbanks: boss('scarletcathedral', 'High Inquisitor Fairbanks', 'inquisitor', 'caster', [bolt('Curse of Blood', 'blood', 'shadow', 1.4), nova('Fear', 'venom', 1.1, 5, 14), heal('Heal', 'storm', 0.1)], { shot: 'shadow' }),
  mograine: boss('scarletcathedral', 'Scarlet Commander Mograine', 'crusader', 'heavy', [blow('Crusader Strike', 'fire', 1.6, 8), nova('Hammer of Justice', 'storm', 1.2, 4.2, 13)], TWO),
  // Razorfen Downs.
  tutenkash: boss('razorfendowns', 'Tuten\'kash', 'cryptfiend', 'lizard', [bolt('Web Spray', 'venom', 'hex', 1.3, 9), nova('Curse of Tuten\'kash', 'venom', 1.2, 5, 13), blow('Virulent Poison', 'venom', 1.5, 10)]),
  mordresh: boss('razorfendowns', 'Mordresh Fire Eye', 'minion', 'caster', [bolt('Fireball', 'fire', 'fireball', 1.5, 7), nova('Fire Nova', 'fire', 1.3, 5, 12)], { shot: 'fireball' }),
  glutton: boss('razorfendowns', 'Glutton', 'abomination', 'giant', [blow('Thrash', 'blood', 1.6, 8), enrage('Frenzy')]),
  // Uldaman.
  revelosh: boss('uldaman', 'Revelosh', 'troggcaster', 'trogg', [bolt('Chain Lightning', 'storm', 'lightning', 1.5, 9), bolt('Lightning Bolt', 'storm', 'lightning', 1.3, 6)], { shot: 'lightning' }),
  ironaya: boss('uldaman', 'Ironaya', 'titankeeper', 'giant', [nova('War Stomp', 'earth', 1.3, 5.6, 12), nova('Arcing Smash', 'earth', 1.4, 4.4, 9), blow('Knock Away', 'earth', 1.6, 11)], { clip: 'Unarmed_Melee_Attack_Punch_A' }),
  stonekeeper: boss('uldaman', 'Ancient Stone Keeper', 'wargolem', 'giant', [nova('Sand Storms', 'earth', 1.3, 6, 11), blow('Slam', 'earth')]),
  galgann: boss('uldaman', 'Galgann Firehammer', 'firebinder', 'heavy', [bolt('Flame Lash', 'fire', 'fireball', 1.4), nova('Fire Nova', 'fire', 1.3, 5, 12), blow('Flame Shock', 'fire', 1.5, 10)], CHOP),
  grimlok: boss('uldaman', 'Grimlok', 'trogg', 'trogg', [bolt('Chain Bolt', 'storm', 'lightning', 1.4), blow('Strike', 'blood'), enrage('Bloodlust')]),
  // Zul'Farrak.
  antusul: boss('zulfarak', 'Antu\'sul', 'sandtrollhexer', 'heavy', [call('Summon Sul\'lithuz Broodling', 'venom', 'basilisk', 2), heal('Healing Wave of Antu\'sul', 'water', 0.1), blow('Strike', 'blood')], TWO),
  theka: boss('zulfarak', 'Theka the Martyr', 'sandtroll', 'man', [bolt('Fevered Plague', 'venom', 'hex', 1.4), enrage('Theka Transform', 'earth')], CHOP),
  zumrah: boss('zulfarak', 'Witch Doctor Zum\'rah', 'sandtrollhexer', 'caster', [bolt('Shadow Bolt', 'venom', 'shadow', 1.5, 7), nova('Shadow Bolt Volley', 'venom', 1.2, 6, 13), heal('Healing Wave')], { ...TWO, shot: 'shadow' }),
  nekrum: boss('zulfarak', 'Nekrum Gutchewer', 'sandtroll', 'man', [bolt('Fevered Plague', 'venom', 'hex', 1.4, 10), blow('Strike', 'blood', 1.5, 7)], CHOP),
  sezzziz: boss('zulfarak', 'Shadowpriest Sezz\'ziz', 'sandtrollhexer', 'caster', [bolt('Shadow Bolt', 'venom', 'shadow', 1.5, 7), nova('Psychic Scream', 'venom', 1.1, 5, 14), heal('Heal', 'storm', 0.1)], { ...TWO, shot: 'shadow' }),
  velratha: boss('zulfarak', 'Hydromancer Velratha', 'sandtrollhexer', 'caster', [bolt('Shadow Bolt', 'venom', 'shadow', 1.4), nova('Crashing Wave', 'water', 1.3, 5, 11), heal('Healing Wave')], { shot: 'waterbolt' }),
  gahzrilla: boss('zulfarak', 'Gahz\'rilla', 'hydra', 'lizard', [nova('Freeze Solid', 'frost', 1.2, 6, 13), bolt('Icicle', 'frost', 'waterbolt', 1.4), blow('Gahz\'rilla Slam', 'earth', 1.7, 10)]),
  // Maraudon.
  noxxion: boss('maraudon', 'Noxxion', 'waterelemental', 'shapeless', [nova('Toxic Volley', 'venom', 1.3, 6, 11), blow('Uppercut', 'earth', 1.5)]),
  razorlash: boss('maraudon', 'Razorlash', 'lasher', 'big', [nova('Cleave', 'venom', 1.4, 4.2, 9), blow('Puncture', 'blood', 1.5, 11), blow('Thrash', 'blood', 1.5, 7)]),
  vyletongue: boss('maraudon', 'Lord Vyletongue', 'satyr', 'heavy', [bolt('Multi-Shot', 'venom', 'bolt', 1.4, 7), nova('Smoke Bomb', 'venom', 1.1, 4.6, 13), charge('Blink', 'venom', 1.2)]),
  celebras: boss('maraudon', 'Celebras the Cursed', 'dryad', 'caster', [bolt('Wrath', 'storm', 'hex', 1.5, 7), call('Corrupt Forces of Nature', 'venom', 'leafent', 2), nova('Entangling Roots', 'venom', 1.2, 5, 13), heal('Twisted Tranquility', 'water', 0.08)], { shot: 'hex', clip: 'Throw' }),
  landslide: boss('maraudon', 'Landslide', 'giant', 'giant', [nova('Trample', 'earth', 1.2, 4.6, 10), blow('Knock Away', 'earth', 1.6, 11), nova('Landslide', 'earth', 1.4, 6, 16)]),
  gizlock: boss('maraudon', 'Tinkerer Gizlock', 'goblin', 'goblin', [bolt('Bomb', 'fire', 'fireball', 1.4, 7), nova('Goblin Dragon Gun', 'fire', 1.3, 4.6, 12), blow('Flash Bomb', 'storm', 1.2, 13)]),
  rotgrip: boss('maraudon', 'Rotgrip', 'crocolisk', 'lizard', [blow('Fatal Bite', 'blood', 1.8, 10), blow('Puncture', 'blood', 1.4, 7), charge('Lunge', 'water')]),
  // The Temple of Atal'Hakkar.
  atalalarion: boss('sunkentemple', 'Atal\'alarion', 'diretroll', 'giant', [nova('Ground Tremor', 'earth', 1.2, 6, 12), nova('Sweeping Slam', 'earth', 1.5, 4.4, 9)]),
  dreamscythe: boss('sunkentemple', 'Dreamscythe', 'drake', 'threshadon', [bolt('Acid Breath', 'venom', 'hex', 1.5), nova('Wing Flap', 'storm', 1.1, 5.4, 12)]),
  weaver: boss('sunkentemple', 'Weaver', 'drake', 'threshadon', [bolt('Acid Breath', 'venom', 'hex', 1.5, 9), nova('Wing Flap', 'storm', 1.1, 5.4, 11)]),
  jammalan: boss('sunkentemple', 'Jammal\'an the Prophet', 'trollhexer', 'caster', [nova('Flamestrike', 'fire', 1.4, 5, 10), bolt('Hex of Jammal\'an', 'venom', 'hex', 1.3, 9), heal('Healing Wave', 'water', 0.1)], { ...TWO, shot: 'fireball' }),
  morphaz: boss('sunkentemple', 'Morphaz', 'drake', 'threshadon', [bolt('Acid Breath', 'venom', 'hex', 1.5), nova('Wing Flap', 'storm', 1.1, 5.4, 12)]),
  hazzas: boss('sunkentemple', 'Hazzas', 'drake', 'threshadon', [bolt('Acid Breath', 'venom', 'hex', 1.5, 9), nova('Wing Flap', 'storm', 1.1, 5.4, 11)]),
  hakkaravatar: boss('sunkentemple', 'Avatar of Hakkar', 'windserpent', 'threshadon', [nova('Cause Insanity', 'venom', 1.2, 6, 14), blow('Lash', 'blood', 1.6, 8), bolt('Curse of Tongues', 'venom', 'shadow', 1.3, 10)], { clip: 'Bite' }),
  // Blackrock Depths.
  gerstahn: boss('blackrockdepths', 'High Interrogator Gerstahn', 'pactwarlock', 'caster', [bolt('Shadow Word: Pain', 'venom', 'shadow', 1.4), nova('Psychic Scream', 'venom', 1.1, 5, 14), blow('Mana Burn', 'storm', 1.4, 11)], { ...CHOP, shot: 'shadow' }),
  roccor: boss('blackrockdepths', 'Lord Roccor', 'rockelemental', 'big', [nova('Ground Tremor', 'earth', 1.2, 5.6, 12), bolt('Flame Shock', 'fire', 'fireball', 1.4), blow('Earth Shock', 'earth', 1.5, 10)]),
  grebmar: boss('blackrockdepths', 'Houndmaster Grebmar', 'ironguard', 'heavy', [nova('Demoralizing Shout', 'blood', 1, 4.8, 13), blow('Pummel', 'earth', 1.5, 8), enrage('Bloodlust')], CHOP),
  gorosh: boss('blackrockdepths', 'Gorosh the Dervish', 'orc', 'heavy', [nova('Whirlwind', 'blood', 1.4, 4.2, 9), blow('Mortal Strike', 'blood', 1.7, 10), enrage('Bloodlust')], CHOP),
  grizzle: boss('blackrockdepths', 'Grizzle', 'diretroll', 'giant', [nova('Ground Tremor', 'earth', 1.2, 5.6, 12), nova('Cleave', 'earth', 1.4, 4, 9), enrage('Frenzy')]),
  eviscerator: boss('blackrockdepths', 'Eviscerator', 'worgen', 'worgen', [blow('Vicious Rend', 'blood', 1.6, 8), bolt('Shadow Bolt', 'venom', 'shadow', 1.3, 11)]),
  okthor: boss('blackrockdepths', 'Ok\'thor the Breaker', 'ogremage', 'big', [nova('Arcane Explosion', 'storm', 1.3, 5, 10), bolt('Arcane Bolt', 'storm', 'moonfire', 1.4, 7)], { shot: 'moonfire' }),
  anubshiah: boss('blackrockdepths', 'Anub\'shiah', 'cryptfiend', 'lizard', [bolt('Shadow Bolt', 'venom', 'shadow', 1.5, 7), nova('Enveloping Web', 'venom', 1.2, 5, 12), blow('Curse of Weakness', 'venom', 1.3, 13)]),
  hedrum: boss('blackrockdepths', 'Hedrum the Creeper', 'spider', 'wolf', [blow('Baneful Poison', 'venom', 1.6, 9), nova('Web Explosion', 'venom', 1.2, 5, 12)]),
  loregrain: boss('blackrockdepths', 'Pyromancer Loregrain', 'taurencaster', 'caster', [bolt('Molten Blast', 'fire', 'fireball', 1.5, 7), blow('Flame Shock', 'fire', 1.5, 10)], { ...TWO, shot: 'fireball' }),
  incendius: boss('blackrockdepths', 'Lord Incendius', 'golemling', 'shapeless', [nova('Fire Storm', 'fire', 1.3, 5.4, 11), bolt('Fiery Burst', 'fire', 'fireball', 1.4, 8), blow('Mighty Blow', 'fire', 1.6, 12)]),
  stilgiss: boss('blackrockdepths', 'Warder Stilgiss', 'firebinder', 'caster', [bolt('Frostbolt', 'frost', 'waterbolt', 1.5, 7), nova('Frost Nova', 'frost', 1.2, 5, 12)], { ...CHOP, shot: 'waterbolt' }),
  fineous: boss('blackrockdepths', 'Fineous Darkvire', 'ironguard', 'heavy', [blow('Holy Strike', 'storm', 1.6, 8), blow('Kick', 'earth', 1.3, 12), heal('Holy Light', 'storm', 0.1)], CHOP),
  baelgar: boss('blackrockdepths', 'Bael\'Gar', 'moltengiant', 'giant', [nova('Magma Splash', 'fire', 1.3, 5.4, 11), call('Summon Spawn of Bael\'Gar', 'fire', 'golemling', 3, [0.6], 'Spawn of Bael\'Gar'), blow('Slam', 'fire', 1.6, 9)]),
  angerforge: boss('blackrockdepths', 'General Angerforge', 'ironguard', 'heavy', [blow('Sundering Strike', 'earth', 1.6, 8), blow('Hamstring', 'blood', 1.3, 11), call('Call for Help', 'blood', 'ironguard', 2, [0.35], 'Anvilrage Reservist'), enrage('Enrage')], CHOP),
  argelmach: boss('blackrockdepths', 'Golem Lord Argelmach', 'firebinder', 'caster', [bolt('Chain Lightning', 'storm', 'lightning', 1.5, 8), nova('Lightning Shield', 'storm', 1.2, 4.4, 11), blow('Shock', 'storm', 1.5, 9)], { ...TWO, shot: 'lightning' }),
  hurley: boss('blackrockdepths', 'Hurley Blackbreath', 'ironguard', 'heavy', [nova('Flame Breath', 'fire', 1.4, 4.8, 10), blow('Strike', 'blood', 1.4, 8), enrage('Drunken Rage')], CHOP),
  phalanx: boss('blackrockdepths', 'Phalanx', 'wargolem', 'giant', [nova('Thunderclap', 'storm', 1.3, 5.4, 11), blow('Mighty Blow', 'earth', 1.7, 9), bolt('Fireball Volley', 'fire', 'fireball', 1.3, 13)]),
  ribbly: boss('blackrockdepths', 'Ribbly Screwspigot', 'goblin', 'goblin', [blow('Gouge', 'blood', 1.4, 8), blow('Hamstring', 'blood', 1.5, 11)], PAIR),
  plugger: boss('blackrockdepths', 'Plugger Spazzring', 'goblin', 'goblin', [bolt('Shadow Bolt', 'venom', 'shadow', 1.4, 7), bolt('Immolate', 'fire', 'fireball', 1.4, 10), nova('Curse of Tongues', 'venom', 1, 4.8, 14)], { ...CHOP, shot: 'shadow' }),
  flamelash: boss('blackrockdepths', 'Ambassador Flamelash', 'flamewaker', 'big', [nova('Fire Blast', 'fire', 1.4, 5, 9), call('Burning Spirits', 'fire', 'golemling', 2, [0.75, 0.4], 'Burning Spirit')]),
  doomrel: boss('blackrockdepths', 'Doom\'rel', 'firebinder', 'caster', [nova('Shadow Bolt Volley', 'venom', 1.3, 6, 10), bolt('Immolate', 'fire', 'fireball', 1.5, 7), nova('Curse of Weakness', 'venom', 1, 5, 15)], { ...TWO, shot: 'shadow' }),
  magmus: boss('blackrockdepths', 'Magmus', 'moltengiant', 'giant', [nova('War Stomp', 'earth', 1.3, 5.6, 11), blow('Fiery Burst', 'fire', 1.7, 8)]),
  // Lower Blackrock Spire.
  omokk: boss('lowerblackrock', 'Highlord Omokk', 'ogre', 'giant', [nova('War Stomp', 'earth', 1.3, 5.4, 11), blow('Knock Away', 'earth', 1.7, 9), enrage('Enrage')], { ...TWO, idle: '2H_Melee_Idle' }),
  voshgajin: boss('lowerblackrock', 'Shadow Hunter Vosh\'gajin', 'trollhexer', 'man', [bolt('Hex', 'venom', 'hex', 1.4, 9), nova('Cleave', 'blood', 1.4, 3.8, 8), blow('Curse of Blood', 'blood', 1.4, 12)], TWO),
  voone: boss('lowerblackrock', 'War Master Voone', 'troll', 'heavy', [bolt('Throw Axe', 'blood', 'axe', 1.4, 8), blow('Mortal Strike', 'blood', 1.7, 10), nova('Cleave', 'blood', 1.4, 3.8, 9), blow('Snap Kick', 'earth', 1.3, 13)], CHOP),
  smolderweb: boss('lowerblackrock', 'Mother Smolderweb', 'spider', 'boar', [nova('Crystallize', 'frost', 1.2, 5.4, 12), blow('Mother\'s Milk', 'venom', 1.6, 9), call('Summon Spire Spiderling', 'venom', 'spider', 2, [0.5], 'Spire Spiderling')]),
  urok: boss('lowerblackrock', 'Urok Doomhowl', 'ogre', 'giant', [nova('Intimidating Roar', 'blood', 1.1, 5.6, 13), blow('Rend', 'blood', 1.5, 8), blow('Strike', 'earth', 1.6, 11)], { ...TWO, idle: '2H_Melee_Idle' }),
  zigris: boss('lowerblackrock', 'Quartermaster Zigris', 'orc', 'heavy', [bolt('Shoot', 'blood', 'bolt', 1.4, 7), nova('Stun Bomb', 'fire', 1.3, 4.6, 12), heal('Drink Healing Potion', 'water', 0.12)], { ...CHOP, shot: 'bolt' }),
  halycon: boss('lowerblackrock', 'Halycon', 'worg', 'wolf', [blow('Rend', 'blood', 1.6, 8), blow('Thrash', 'blood', 1.5, 11)]),
  gizrul: boss('lowerblackrock', 'Gizrul the Slavener', 'worg', 'wolf', [blow('Fatal Bite', 'blood', 1.8, 10), blow('Infected Bite', 'venom', 1.4, 7), enrage('Enrage')]),
  // Upper Blackrock Spire.
  emberseer: boss('upperblackrock', 'Pyroguard Emberseer', 'golemling', 'shapeless', [nova('Fire Nova', 'fire', 1.3, 5.6, 10), bolt('Pyroblast', 'fire', 'fireball', 1.8, 12), blow('Flame Buffet', 'fire', 1.4, 8)]),
  solakar: boss('upperblackrock', 'Solakar Flamewreath', 'scalebane', 'lizard', [nova('War Stomp', 'earth', 1.3, 5.4, 11), call('Hatch Eggs', 'fire', 'blackwhelp', 3), blow('Strike', 'fire', 1.5, 8)]),
  goraluk: boss('upperblackrock', 'Goraluk Anvilcrack', 'orc', 'heavy', [blow('Backhand', 'earth', 1.5, 9), blow('Head Crack', 'earth', 1.6, 12), blow('Strike', 'blood', 1.4, 7)], CHOP),
  rend: boss('upperblackrock', 'Warchief Rend Blackhand', 'orc', 'heavy', [nova('Whirlwind', 'blood', 1.4, 4.4, 9), blow('Mortal Strike', 'blood', 1.7, 11), nova('Cleave', 'blood', 1.4, 3.8, 13), enrage('Enrage')], CHOP),
  gyth: boss('upperblackrock', 'Gyth', 'drake', 'threshadon', [bolt('Corrosive Acid', 'venom', 'hex', 1.5, 8), nova('Freeze', 'frost', 1.2, 5.4, 13), nova('Flame Breath', 'fire', 1.4, 5, 10)]),
  thebeast: boss('upperblackrock', 'The Beast', 'corehound', 'lizard', [nova('Flamebreak', 'fire', 1.3, 5.6, 12), charge('Berserker Charge', 'blood', 1.4), bolt('Fireball', 'fire', 'fireball', 1.4, 9), nova('Terrifying Roar', 'blood', 1.1, 5.6, 17)]),
  // Dire Maul.
  zevrim: boss('diremauleast', 'Zevrim Thornhoof', 'satyr', 'big', [bolt('Intense Pain', 'venom', 'shadow', 1.4, 8), blow('Sacrifice', 'blood', 1.8, 12)]),
  hydrospawn: boss('diremauleast', 'Hydrospawn', 'waterelemental', 'shapeless', [nova('Massive Geyser', 'water', 1.4, 5.6, 11), bolt('Riptide', 'water', 'waterbolt', 1.4, 8), call('Summon Hydroling', 'water', 'waterelemental', 2, [0.6], 'Hydroling')]),
  lethtendris: boss('diremauleast', 'Lethtendris', 'bloodelfcaster', 'caster', [bolt('Void Bolt', 'venom', 'shadow', 1.6, 7), nova('Shadow Bolt Volley', 'venom', 1.3, 6, 11), blow('Immolate', 'fire', 1.4, 14)], { ...TWO, shot: 'shadow' }),
  tendris: boss('diremaulwest', 'Tendris Warpwood', 'treant', 'giant', [nova('Trample', 'earth', 1.3, 5.6, 10), blow('Uppercut', 'earth', 1.7, 8), nova('Grasping Vines', 'venom', 1.2, 5, 14)]),
  illyanna: boss('diremaulwest', 'Illyanna Ravenoak', 'nightelf', 'caster', [bolt('Multi-Shot', 'blood', 'bolt', 1.5, 7), nova('Volley', 'earth', 1.3, 5.6, 11), nova('Immolation Trap', 'fire', 1.3, 4.4, 14)], { clip: '1H_Ranged_Shoot', shot: 'bolt' }),
  kalendris: boss('diremaulwest', 'Magister Kalendris', 'nightelf', 'caster', [bolt('Mind Blast', 'venom', 'shadow', 1.6, 8), bolt('Mind Flay', 'venom', 'shadow', 1.4, 11), blow('Shadow Word: Pain', 'venom', 1.4, 13)], { ...TWO, shot: 'shadow' }),
  immolthar: boss('diremaulwest', 'Immol\'thar', 'corehound', 'lizard', [nova('Trample', 'earth', 1.4, 5.8, 10), blow('Infected Bite', 'venom', 1.6, 8), call('Eye of Immol\'thar', 'venom', 'eyetentacle', 2, [0.7, 0.35], 'Eye of Immol\'thar'), enrage('Frenzy')]),
  moldar: boss('diremaulnorth', 'Guard Mol\'dar', 'ogre', 'giant', [blow('Shield Bash', 'earth', 1.4, 8), charge('Shield Charge', 'earth', 1.4), enrage('Frenzy')], { ...TWO, idle: '2H_Melee_Idle' }),
  kreeg: boss('diremaulnorth', 'Stomper Kreeg', 'ogre', 'giant', [nova('War Stomp', 'earth', 1.3, 5.4, 11), nova('Whirlwind', 'blood', 1.4, 4.4, 9), bolt('Booze Spit', 'water', 'waterbolt', 1.3, 13), enrage('Drunken Rage')]),
  fengus: boss('diremaulnorth', 'Guard Fengus', 'ogre', 'giant', [blow('Knock Away', 'earth', 1.6, 9), charge('Shield Charge', 'earth', 1.4), enrage('Frenzy')], { ...TWO, idle: '2H_Melee_Idle' }),
  slipkik: boss('diremaulnorth', 'Guard Slip\'kik', 'ogre', 'giant', [blow('Strike', 'blood', 1.6, 7), blow('Knock Away', 'earth', 1.5, 11), enrage('Frenzy')], { ...TWO, idle: '2H_Melee_Idle' }),
  kromcrush: boss('diremaulnorth', 'Captain Kromcrush', 'ogre', 'giant', [nova('Mortal Cleave', 'blood', 1.6, 4.4, 9), nova('Frightening Shout', 'blood', 1.1, 5.6, 14), call('Call Reavers', 'blood', 'ogre', 2, [0.5], 'Gordok Reaver'), enrage('Enrage')], { ...TWO, idle: '2H_Melee_Idle' }),
  chorush: boss('diremaulnorth', 'Cho\'Rush the Observer', 'ogremage', 'big', [bolt('Chain Lightning', 'storm', 'lightning', 1.5, 7), nova('Arcane Explosion', 'storm', 1.3, 5, 11), heal('Healing Wave', 'water', 0.12)], { shot: 'lightning' }),
  // Scholomance.
  kirtonos: boss('crypt', 'Kirtonos the Herald', 'gargoyle', 'big', [nova('Shadow Bolt Volley', 'venom', 1.3, 6, 10), charge('Swoop', 'blood', 1.4), nova('Wing Flap', 'earth', 1.2, 4.8, 13)]),
  jandice: boss('crypt', 'Jandice Barov', 'necromancer', 'caster', [nova('Curse of Blood', 'blood', 1.2, 5, 12), blow('Shadow Strike', 'venom', 1.6, 7)], CHOP),
  rattlegore: boss('crypt', 'Rattlegore', 'bonyconstruct', 'big', [nova('War Stomp', 'earth', 1.3, 5.4, 11), blow('Knock Away', 'earth', 1.6, 8), blow('Strike', 'blood', 1.5, 13)]),
  marduk: boss('crypt', 'Marduk Blackpool', 'deathknight', 'heavy', [nova('Shadow Bolt Volley', 'venom', 1.3, 5.6, 10), nova('Cleave', 'blood', 1.4, 3.8, 8), nova('Defiling Aura', 'venom', 1.1, 4.6, 14)], CHOP),
  vectus: boss('crypt', 'Vectus', 'necromancer', 'caster', [nova('Blast Wave', 'fire', 1.4, 5, 10), bolt('Flamestrike', 'fire', 'fireball', 1.5, 7), nova('Fire Shield', 'fire', 1.1, 3.8, 14)], { shot: 'fireball' }),
  rasfrostwhisper: boss('crypt', 'Ras Frostwhisper', 'lich', 'big', [nova('Chill Nova', 'frost', 1.3, 5.4, 11), nova('Frostbolt Volley', 'frost', 1.3, 6, 9), blow('Knock Away', 'frost', 1.5, 13)], { shot: 'waterbolt' }),
  malicia: boss('crypt', 'Instructor Malicia', 'bloodelfcaster', 'caster', [bolt('Corruption', 'venom', 'shadow', 1.4, 7), nova('Call of the Grave', 'venom', 1.3, 5, 11), heal('Flash Heal', 'storm', 0.12)], { ...TWO, shot: 'shadow' }),
  krastinov: boss('crypt', 'Doctor Theolen Krastinov', 'necromancer', 'heavy', [blow('Rend', 'blood', 1.6, 7), blow('Backhand', 'blood', 1.5, 11), enrage('Enrage')], CHOP),
  polkelt: boss('crypt', 'Lorekeeper Polkelt', 'zombie', 'big', [bolt('Corrosive Acid', 'venom', 'hex', 1.5, 8), nova('Noxious Catalyst', 'venom', 1.3, 5, 12), blow('Volatile Infection', 'venom', 1.5, 10)]),
  ravenian: boss('crypt', 'The Ravenian', 'livingmonstrosity', 'giant', [nova('Trample', 'earth', 1.3, 5.4, 11), nova('Sundering Cleave', 'blood', 1.5, 4.2, 8), blow('Knock Away', 'earth', 1.6, 13)]),
  alexei: boss('crypt', 'Lord Alexei Barov', 'deathknight', 'heavy', [bolt('Immolate', 'fire', 'fireball', 1.4, 8), nova('Veil of Shadow', 'venom', 1.3, 5, 12)], CHOP),
  illucia: boss('crypt', 'Lady Illucia Barov', 'necromancer', 'caster', [bolt('Shadow Shock', 'venom', 'shadow', 1.5, 7), blow('Curse of Agony', 'venom', 1.5, 10), nova('Silence', 'venom', 1, 5, 14)], { ...CHOP, shot: 'shadow' }),
  // Stratholme.
  unforgiven: boss('stratholmeliving', 'The Unforgiven', 'apparition', 'shapeless', [nova('Frost Nova', 'frost', 1.3, 5.4, 10), blow('Frost Armor', 'frost', 1.5, 8)]),
  timmy: boss('stratholmeliving', 'Timmy the Cruel', 'ghoul', 'man', [blow('Ravenous Claw', 'blood', 1.6, 7), blow('Thrash', 'blood', 1.5, 10), enrage('Enrage')]),
  willey: boss('stratholmeliving', 'Cannon Master Willey', 'crusader', 'heavy', [bolt('Shoot', 'blood', 'bolt', 1.5, 6), blow('Knock Away', 'earth', 1.5, 10), blow('Pummel', 'earth', 1.4, 13), call('Call Riflemen', 'fire', 'scarletmarksman', 2, [0.65, 0.3], 'Crimson Rifleman')], { clip: '1H_Ranged_Shoot', shot: 'bolt' }),
  malor: boss('stratholmeliving', 'Malor the Zealous', 'crusader', 'heavy', [nova('Ground Smash', 'earth', 1.4, 5, 10), blow('Head Crack', 'earth', 1.6, 8), heal('Holy Light', 'storm', 0.12)], TWO),
  galford: boss('stratholmeliving', 'Archivist Galford', 'inquisitor', 'caster', [nova('Fire Nova', 'fire', 1.4, 5.2, 10), bolt('Pyroblast', 'fire', 'fireball', 1.8, 9), nova('Burning Winds', 'fire', 1.2, 4.6, 14)], { ...CHOP, shot: 'fireball' }),
  anastari: boss('stratholmedead', 'Baroness Anastari', 'banshee', 'big', [nova('Banshee Wail', 'frost', 1.3, 5.6, 10), bolt('Banshee Curse', 'venom', 'shadow', 1.4, 8), nova('Silence', 'venom', 1, 5, 14)]),
  nerubenkan: boss('stratholmedead', 'Nerub\'enkan', 'cryptfiend', 'lizard', [nova('Encasing Webs', 'venom', 1.2, 5.2, 12), blow('Pierce Armor', 'blood', 1.6, 8), call('Raise Undead Scarab', 'venom', 'scarab', 3, [0.7, 0.35], 'Undead Scarab')]),
  maleki: boss('stratholmedead', 'Maleki the Pallid', 'necromancer', 'caster', [bolt('Frostbolt', 'frost', 'waterbolt', 1.6, 7), nova('Ice Tomb', 'frost', 1.3, 5, 12), blow('Drain Life', 'venom', 1.4, 10)], { ...TWO, shot: 'waterbolt' }),
  barthilas: boss('stratholmedead', 'Magistrate Barthilas', 'livingmonstrosity', 'giant', [blow('Draining Blow', 'blood', 1.5, 8), nova('Crowd Pummel', 'earth', 1.4, 4.8, 11), enrage('Furious Anger')]),
  ramstein: boss('stratholmedead', 'Ramstein the Gorger', 'abomination', 'giant', [nova('Trample', 'earth', 1.3, 5.6, 10), blow('Knockout', 'earth', 1.7, 9), blow('Flurry', 'blood', 1.4, 13)]),
  // Hellfire Ramparts, the Blood Furnace and the Shattered Halls.
  gargolmar: boss('ramparts', 'Watchkeeper Gargolmar', 'felorc', 'heavy', [blow('Mortal Wound', 'blood', 1.5, 9), charge('Surge', 'earth', 1.3), nova('Retaliation', 'blood', 1.1, 3.8, 14)], PAIR),
  omor: boss('ramparts', 'Omor the Unscarred', 'doomguard', 'giant', [bolt('Shadow Bolt', 'venom', 'shadow', 1.4, 7), nova('Treacherous Aura', 'venom', 1.3, 5.4, 11), blow('Shadow Whip', 'venom', 1.4, 13), call('Summon Fiendish Hound', 'venom', 'felhound', 1, [0.6], 'Fiendish Hound')]),
  themaker: boss('bloodfurnace', 'The Maker', 'moarg', 'giant', [bolt('Exploding Beaker', 'fire', 'fireball', 1.4, 7), nova('Acid Spray', 'venom', 1.3, 5, 10), blow('Domination', 'venom', 1.4, 14)]),
  broggok: boss('bloodfurnace', 'Broggok', 'deathwatcher', 'giant', [nova('Poison Cloud', 'venom', 1.3, 5.4, 11), bolt('Poison Bolt', 'venom', 'shadow', 1.4, 7), nova('Slime Spray', 'venom', 1.2, 4.4, 14)]),
  nethekurse: boss('shatteredhalls', 'Grand Warlock Nethekurse', 'felorccaster', 'caster', [bolt('Death Coil', 'venom', 'shadow', 1.5, 8), nova('Shadow Fissure', 'venom', 1.3, 5, 10), nova('Dark Spin', 'venom', 1.4, 4.2, 14)], { shot: 'shadow' }),
  porung: boss('shatteredhalls', 'Blood Guard Porung', 'felorc', 'heavy', [nova('Cleave', 'earth', 1.4, 3.8, 9), charge('Charge', 'earth', 1.4)], TWO),
  omrogg: boss('shatteredhalls', 'Warbringer O\'mrogg', 'ogre', 'giant', [nova('Blast Wave', 'fire', 1.4, 5.4, 11), nova('Thunderclap', 'storm', 1.2, 5, 14), blow('Beatdown', 'blood', 1.6, 9), enrage('Burning Maul', 'fire')], TWO),
  // Coilfang Reservoir: the Slave Pens, the Underbog and the Steamvault.
  mennu: boss('slavepens', 'Mennu the Betrayer', 'brokenseer', 'heavy', [bolt('Lightning Bolt', 'storm', 'lightning', 1.4, 7), nova('Corrupted Nova Totem', 'fire', 1.4, 5, 12), heal('Mennu\'s Healing Ward', 'water', 0.1)], TWO),
  rokmar: boss('slavepens', 'Rokmar the Crackler', 'bogstrok', 'big', [blow('Grievous Wound', 'blood', 1.6, 9), nova('Water Spit', 'water', 1.3, 5.4, 11), enrage('Frenzy')]),
  hungarfen: boss('underbog', 'Hungarfen', 'fungalgiant', 'giant', [nova('Foul Spores', 'venom', 1.3, 5.6, 11), bolt('Acid Geyser', 'venom', 'waterbolt', 1.4, 8), blow('Slam', 'earth', 1.5, 13)]),
  ghazan: boss('underbog', 'Ghaz\'an', 'hydra', 'lizard', [nova('Acid Breath', 'venom', 1.4, 5.4, 11), bolt('Acid Spit', 'venom', 'waterbolt', 1.4, 7), nova('Tail Sweep', 'earth', 1.2, 4.6, 14), enrage('Enrage')]),
  muselek: boss('underbog', 'Swamplord Musel\'ek', 'broken', 'heavy', [bolt('Aimed Shot', 'blood', 'spear', 1.6, 8), nova('Multi-Shot', 'blood', 1.2, 5.2, 12), blow('Knock Away', 'earth', 1.4, 11)], TWO),
  thespia: boss('steamvault', 'Hydromancer Thespia', 'nagacaster', 'big', [nova('Lightning Cloud', 'storm', 1.4, 5, 10), bolt('Lung Burst', 'water', 'waterbolt', 1.4, 7)], { shot: 'waterbolt' }),
  steamrigger: boss('steamvault', 'Mekgineer Steamrigger', 'compactbot', 'bot', [blow('Saw Blade', 'blood', 1.6, 8), bolt('Super Shrink Ray', 'venom', 'lightning', 1.3, 9), nova('Electrified Net', 'storm', 1.2, 4.8, 13), call('Summon Steamrigger Mechanics', 'fire', 'gnome', 2, [0.7, 0.35], 'Steamrigger Mechanic')]),
  // Auchindoun: the Mana-Tombs, the Auchenai Crypts, the Sethekk Halls and the Shadow Labyrinth.
  pandemonius: boss('manatombs', 'Pandemonius', 'voidwraith', 'giant', [bolt('Void Blast', 'venom', 'shadow', 1.3, 5), nova('Dark Shell', 'venom', 1.3, 4.8, 13)], { shot: 'shadow', clip: 'Dualwield_Melee_Attack_Chop' }),
  tavarok: boss('manatombs', 'Tavarok', 'colossus', 'giant', [nova('Earthquake', 'earth', 1.4, 5.8, 11), blow('Arcing Smash', 'earth', 1.6, 8), nova('Crystal Prison', 'frost', 1.1, 4.4, 15)]),
  yor: boss('manatombs', 'Yor', 'corehound', 'lizard', [nova('Double Breath', 'venom', 1.4, 5.4, 9), nova('Stomp', 'earth', 1.3, 4.8, 13)]),
  shirrak: boss('auchenai', 'Shirrak the Dead Watcher', 'deathwatcher', 'giant', [bolt('Focus Fire', 'fire', 'fireball', 1.6, 8), nova('Attract Magic', 'venom', 1.1, 6, 14), blow('Carnivorous Bite', 'blood', 1.5, 9)]),
  syth: boss('sethekk', 'Darkweaver Syth', 'arakkoamage', 'big', [nova('Chain Lightning', 'storm', 1.3, 5.4, 10), bolt('Flame Shock', 'fire', 'fireball', 1.4, 7), bolt('Shadow Shock', 'venom', 'shadow', 1.4, 9)], { shot: 'shadow' }),
  anzu: boss('sethekk', 'Anzu', 'arakkoa', 'big', [nova('Paralyzing Screech', 'storm', 1.2, 6, 13), bolt('Flesh Rip', 'blood', 'shadow', 1.5, 8), bolt('Spell Bomb', 'venom', 'shadow', 1.4, 10), call('Summon Brood of Anzu', 'venom', 'eagle', 2, [0.75, 0.35], 'Brood of Anzu')]),
  hellmaw: boss('shadowlab', 'Ambassador Hellmaw', 'doomguard', 'giant', [nova('Corrosive Acid', 'venom', 1.4, 5.2, 9), nova('Fear', 'venom', 1, 6, 14), blow('Strike', 'blood', 1.5, 11)]),
  blackheart: boss('shadowlab', 'Blackheart the Inciter', 'ogre', 'giant', [charge('Charge', 'earth', 1.4), nova('War Stomp', 'earth', 1.4, 5.2, 10), nova('Incite Chaos', 'venom', 1.1, 6, 16)]),
  vorpil: boss('shadowlab', 'Grandmaster Vorpil', 'pactwarlock', 'caster', [nova('Rain of Fire', 'fire', 1.4, 5.6, 11), nova('Shadow Bolt Volley', 'venom', 1.2, 6, 8), call('Summon Void Traveler', 'venom', 'voidwalker', 1, [0.75, 0.4], 'Void Traveler')], { shot: 'shadow' }),
  // The Caverns of Time: Old Hillsbrad Foothills and the Black Morass.
  lieutenantdrake: boss('oldhillsbrad', 'Lieutenant Drake', 'durnholde', 'heavy', [blow('Mortal Strike', 'blood', 1.7, 9), nova('Whirlwind', 'blood', 1.3, 4.2, 12), nova('Frightening Shout', 'storm', 1, 5, 16)], CHOP),
  skarloc: boss('oldhillsbrad', 'Captain Skarloc', 'durnholde', 'heavy', [nova('Consecration', 'fire', 1.3, 4.8, 11), heal('Holy Light', 'storm', 0.12), blow('Hammer of Justice', 'storm', 1.4, 10)], TWO),
  deja: boss('blackmorass', 'Chrono Lord Deja', 'drakonid', 'big', [bolt('Arcane Blast', 'storm', 'moonfire', 1.6, 8), nova('Arcane Discharge', 'storm', 1.3, 5.6, 11), nova('Time Lapse', 'venom', 1.1, 4.6, 15)]),
  temporus: boss('blackmorass', 'Temporus', 'drake', 'giant', [blow('Mortal Wound', 'blood', 1.5, 7), nova('Wing Buffet', 'earth', 1.3, 5.2, 11), enrage('Hasten', 'storm')]),
  // Tempest Keep: the Mechanar, the Botanica and the Arcatraz.
  gyrokill: boss('mechanar', 'Gatewatcher Gyro-Kill', 'moarg', 'giant', [bolt('Saw Blade', 'blood', 'axe', 1.4, 7), nova('Stream of Machine Fluid', 'venom', 1.3, 5, 11), enrage('Shadow Power', 'venom')]),
  ironhand: boss('mechanar', 'Gatewatcher Iron-Hand', 'moarg', 'giant', [blow('Hammer Punch', 'earth', 1.6, 8), nova('Jackhammer', 'earth', 1.5, 4.8, 12), nova('Stream of Machine Fluid', 'venom', 1.2, 5, 15)]),
  capacitus: boss('mechanar', 'Mechano-Lord Capacitus', 'compactbot', 'bot', [blow('Head Crack', 'earth', 1.6, 8), nova('Nether Charge', 'storm', 1.4, 5.2, 11), nova('Polarity Shift', 'storm', 1.1, 6, 15)]),
  sepethrea: boss('mechanar', 'Nethermancer Sepethrea', 'bloodelfcaster', 'caster', [bolt('Frost Attack', 'frost', 'waterbolt', 1.4, 6), nova('Dragon\'s Breath', 'fire', 1.4, 5, 11), call('Summon Raging Flames', 'fire', 'firehound', 2, [0.8], 'Raging Flames')], { shot: 'waterbolt' }),
  sarannis: boss('botanica', 'Commander Sarannis', 'bloodelf', 'heavy', [blow('Arcane Devastation', 'storm', 1.6, 8), nova('Arcane Resonance', 'storm', 1.3, 4.8, 11), call('Summon Reinforcements', 'storm', 'bloodelf', 2, [0.55], 'Summoned Bloodwarder Reservist')], CHOP),
  freywinn: boss('botanica', 'High Botanist Freywinn', 'bloodelfcaster', 'caster', [heal('Tranquility', 'water', 0.12), nova('Tree Form', 'earth', 1.3, 5, 11), call('Plant Seedlings', 'venom', 'frayer', 2, [0.75, 0.4], 'Frayer Protector')], { shot: 'moonfire' }),
  thorngrin: boss('botanica', 'Thorngrin the Tender', 'satyr', 'big', [nova('Hellfire', 'fire', 1.4, 5.4, 10), blow('Sacrifice', 'blood', 1.6, 12), enrage('Enrage')]),
  laj: boss('botanica', 'Laj', 'lasher', 'big', [nova('Allergic Reaction', 'venom', 1.3, 5, 10), blow('Lash', 'earth', 1.5, 8), call('Summon Thorn Lasher', 'venom', 'frayer', 2, [0.7, 0.35], 'Thorn Lasher')]),
  zereketh: boss('arcatraz', 'Zereketh the Unbound', 'voidwraith', 'big', [nova('Shadow Nova', 'venom', 1.4, 5.6, 10), bolt('Seed of Corruption', 'venom', 'shadow', 1.5, 8), nova('Void Zone', 'venom', 1.3, 4, 13)]),
  dalliah: boss('arcatraz', 'Dalliah the Doomsayer', 'shivarra', 'giant', [nova('Whirlwind', 'blood', 1.4, 4.8, 10), bolt('Shadow Wave', 'venom', 'shadow', 1.4, 8), heal('Heal', 'storm', 0.1)]),
  soccothrates: boss('arcatraz', 'Wrath-Scryer Soccothrates', 'felguard', 'giant', [charge('Charge', 'fire', 1.4), bolt('Felfire Shock', 'fire', 'fireball', 1.4, 8), nova('Knock Away', 'earth', 1.3, 4.6, 11)], { ...CHOP, idle: 'Idle' }),
  // The Magisters' Terrace.
  selin: boss('magisters', 'Selin Fireheart', 'bloodelf', 'heavy', [nova('Fel Explosion', 'fire', 1.3, 5.4, 9), bolt('Drain Life', 'blood', 'shadow', 1.4, 8), enrage('Mana Rage', 'venom')], CHOP),
  vexallus: boss('magisters', 'Vexallus', 'voidwraith', 'big', [nova('Chain Lightning', 'storm', 1.3, 5.6, 10), bolt('Arcane Shock', 'storm', 'lightning', 1.5, 8), enrage('Overload', 'storm'), call('Summon Pure Energy', 'storm', 'manawyrm', 1, [0.85, 0.5], 'Pure Energy')]),
  delrissa: boss('magisters', 'Priestess Delrissa', 'shivarra', 'giant', [bolt('Shadow Word: Pain', 'venom', 'shadow', 1.4, 7), heal('Flash Heal', 'storm', 0.1), nova('Psychic Scream', 'venom', 1, 5.2, 14)]),
};
/** Whether he's one of them. */
export const isDungeonBoss = (g: GuardianId): g is DungeonBossId => g in DUNGEON_BOSSES;
