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
  | 'roogug' | 'aggem' | 'jargba' | 'ramtusk' | 'agathelos';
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
const call = (name: string, look: MoveLook, type: EnemyType, n = 2, at = [0.6]): GuardianMove => ({ kind: 'call', name, look, at, type, n });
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
};
/** Whether he's one of them. */
export const isDungeonBoss = (g: GuardianId): g is DungeonBossId => g in DUNGEON_BOSSES;
