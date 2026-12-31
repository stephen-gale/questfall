export type DungeonKindName = 'cave' | 'crypt' | 'swamp' | 'desert' | 'snow' | 'peaks' | 'haunted' | 'plains' | 'jungle';
import type { Mats, Works } from './professions';
import type { CompanionId } from './companions';
import type { MountId } from './mounts';
import type { City } from './sides';
import type { ZoneKind } from './world';
import type { QuestId } from './talents';
import type { MarkKind } from './landmarks';
import type { AbilityId, RageAbility } from './tuning';
import type { ClassId, Item, ItemKind, Kit, ShotWith, Style, SetTier } from './loot';
import type { Effects, Talents } from './talents';
import type { SkillId } from './skills';
import type { Rival } from './rivals';
import type { Fight, FightId } from './encounters';
import type { RepId, Standing } from './reputation';
import type { EnemyType, PetFamily } from './tuning';

export interface Vec { x: number; z: number }

export type PlayerAction =
  | { kind: 'none' }
  | { kind: 'swing'; hand: 'main' | 'off'; t: number; target: number | null; hit: boolean; with: 'auto' | 'heroic' | 'cleave'; n: number } // n: which of the style's swings (for the animation)
  | { kind: 'charge'; t: number; target: number | null; dir: Vec; hit: boolean; skill?: SkillId } // (skill: a leap in, landing as that skill does)
  | { kind: 'dash'; t: number; dur: number; dir: Vec } // sprung back (Blink, Disengage)
  | { kind: 'rocket'; t: number; dur: number; from: Vec; to: Vec } // across from ship to ship by rocket pack (encounters.ts)
  | { kind: 'recover'; t: number; dur: number }
  | { kind: 'ability'; id: 'rend' | 'sunder' | 'overpower' | 'execute'; t: number; target: number | null; hit: boolean; skill?: SkillId } // (skill: one of skills.ts, swung as `id` is)
  | { kind: 'clap'; t: number; hit: boolean; skill?: SkillId }
  | { kind: 'channel'; id: AbilityId; t: number; n: number; target: number; held?: true }; // (CHANNELS: `n` ticks so far; held: the drag it was pressed on hasn't let go)

/** Anything flying: archers' bolts, skeleton mages' fireballs, and shots parried back. */
export interface Shot {
  id: number; kind: 'spear' | 'bolt' | 'fireball' | 'waterbolt' | 'rock' | 'lightning' | 'axe' | 'hex' | 'shadow' | 'moonfire' | 'arrow' | 'spell' | 'hammer'; // (arrow: the Archer's; spell: the casters' bolts, the same rules; hammer: the Paladin's Hammer of Justice)
  ability?: 'arcane' | 'concussive' | 'multishot' | 'sting' | 'mark' | 'killshot' | 'charge' | 'execute' | SkillId; // an Archer's ability's arrow (else Auto Shot); charge: Hammer of Justice; execute: Hammer of Wrath
  target?: number; // (Multi-Shot's: the enemy it's for, so it passes others by)
  part?: number; early?: true; // (a channel's: this much of what the move does; early: not its last, so nothing that comes once a cast comes with it)
  fall?: number; // (Rain of Fire's: seconds till it comes down out of the sky on its target, following it; it never flies along the ground)
  direct?: true; // (a spell that strikes where its target stands, DIRECT: `fall` is till it does, and there's nothing to see till then)
  mine: boolean; // the player's (or reflected by the player)
  owner: number; // who fired it (an enemy id, or 0 for the player)
  pos: Vec; vel: Vec; damage: number; life: number;
  pierce: number; hit: number[]; // enemies it has already hit
}

export interface Player {
  pos: Vec; vel: Vec; facing: number; hp: number; maxHp: number;
  calm: number; // seconds since last hurt (health comes back after a while)
  action: PlayerAction;
  /** Auto attack: on, at whom, and each hand's swing timer (seconds to the next swing; it waits at 0 until the target is
   *  in reach). `next`: Heroic Strike or Cleave queued on the next main-hand swing. */
  auto: boolean; target: number | null; swingT: number; offT: number; swings: number; next: 'heroic' | 'cleave' | 'arcane' | 'multishot' | null; // (the Archer's on her next Auto Shot)
  shotT: number; // the Archer: seconds to the next Auto Shot
  trapCd: number; // seconds till Frost Trap can be set again
  gcd: number; // seconds left of the global cooldown
  chargeCd: number; clapCd: number; invuln: number;
  ran?: number; // seconds you've been running without a stop (HUNT)
  dazeT?: number; // seconds left of being dazed (DAZE)
  overpowerT: number; // > 0: Overpower ready (a target dodged or parried); it keeps until used or nothing's fighting you
  rage: number; // kept for the whole run: it never drains
  mounted: boolean; runT: number; // on your mount; seconds run (moving, not fighting) toward mounting
  shield?: number; // Power Word: Shield (or Mana Shield, Divine Shield): what's left of it (taken before health; the Priest's full again between fights)
  cds?: Partial<Record<AbilityId, number>>; // the later skills' cooldowns (skills.ts): seconds left
  boost?: { id: SkillId; n: number; bonus: number }; // the next `n` auto attacks hit `bonus` harder (Skill.next): counted in blows, never by the clock
  quick?: { n: number; haste: number }; // Slice and Dice (Skill.quick): auto attacks left of it
  /** Counted buffs (skills.ts), each what's left of it and never by the clock: `surge` (Power Infusion, Avenging Wrath), `seal` (Seal of Command), `again` (Windfury),
   *  `immune` (Divine Shield), `bones` (Bone Shield), `frenzy` (Berserk), `reckon` (Reckoning's double swings). `now`, `sureNext`: your next move has no cooldown, or is a sure
   *  crit (Presence of Mind, Elemental Mastery), `crits` the one that is. `victory`: Victory Rush is up. `primed`: the move a talent has made free. */
  surge?: { id: SkillId; n: number; haste?: number; cheap?: number; more?: number }; seal?: number; again?: number; immune?: number; bones?: number; frenzy?: number; reckon?: number;
  now?: true; sureNext?: true; crits?: AbilityId; victory?: true; primed?: AbilityId;
  poison?: number; // Instant Poison (Skill.poison): auto attacks left of it
  unseen?: number; // Vanish: seconds left before you're found again
  flurry?: number; enraged?: number; free?: true; sure?: true; saved?: true; // (talents: Effects.flurry's quick blows left, .enrage's hard ones, a move that costs nothing, a finisher that works on anyone, and .cheat used this fight)
  press?: { id: AbilityId; t: number; fight?: true }; // a button pressed while a move was still on its way (PRESS): it goes off as soon as it can
  hearthT: number; // > 0: casting the Hearthstone, seconds left (moving or using anything stops it; a hit sets it back)
  /** On a flight master's gryphon (sim.ts, flyOn): flying the leg from `from` to `end` (`d` m along it), `leg` 0 out of
   *  the zone you took off from, 1 in over the zone you're bound for (`to`) to its flight master. */
  flight?: Flight;
}
export interface Flight { to: ZoneKind; /** Bound for a capital: which. */ city?: City; leg: 0 | 1; from: Vec; end: Vec; d: number }

/** A quest giver in the quest zone's settlement: the quest they offer (!), the one you've taken from them (a grey ? till
 *  it's done, then a gold ? to hand it in), or nothing more once it's handed in ('turned'). */
export interface Giver { risen?: true; /* (the Death Knight's own first quests: the hill's words, risen.ts) */ quest: QuestId; have: number; need?: number; /* (how many it asks, fixed as it's taken, whatever levels follow: Steve 2026-12-23) */ times?: number; /* (Diablo mode's first builds: how many times over it was counted) */ plain?: number; /* (in Diablo mode, what it asks without: DIABLO.quest) */ status: 'offer' | 'taken' | 'done' | 'turned'; at?: number; where: ZoneKind; step?: number; rewards?: Item[]; dest?: MarkKind; prev?: QuestId; intro?: true } // (intro: a new character's first giver, in Goldshire: their boars, then the visit to the class trainer) // (dest: an errand taken, handed in to whoever's out at that landmark (every quest is offered in the settlement). prev: the quest before this one in their chain)
/** A thing in the world for a gather or use quest (a crate to pick up, a tent to burn): laid out for the layout you're in. */
export interface QuestNode { id: number; quest: QuestId; pos: Vec; done?: boolean } // (step: which of their follow-ups this is, from 1 (CHAIN.steps in all). rewards: the items on offer for it, one picked on handing it in) // (at: which of the settlement's giver spots they stand at. where: the zone it's in, whose mobs count: the quest zone)

export type EnemyState = 'lying' | 'spawn' | 'idle' | 'home' | 'chase' | 'windup' | 'strike' | 'recover' | 'hurt' | 'stunned' | 'staggered' | 'dead';

export interface Enemy {
  lift?: number; // fights as one so many levels above its own (a boss, his guards, a rare elite, a villain or a heavy out in the zones, where every mob is the zone's level)
  id: number; type: EnemyType; camp: number; home: Vec;
  level: number; // its level (shown by its health bar, coloured by how it compares with yours)
  pos: Vec; knock: Vec; facing: number; hp: number; maxHp: number;
  state: EnemyState; t: number; cd: number; token: boolean;
  orbit: number; // which way it circles while waiting
  slow: number; // seconds left of being slowed (Thunder Clap: everything it does at a little over half speed)
  bleed: number; bleedT: number; bleedDmg: number; // Rend: ticks left, seconds to the next, and each tick's damage
  sunderT: number; // Sunder Armor: seconds left of taking more damage
  stacks?: number; // how many times over it (or Hunter's Mark) is on
  markT?: number; // Hunter's Mark: the same, the Archer's
  soft?: { by: number; t: number }; meek?: { by: number; t: number }; fear?: { t: number; from: Vec; spins?: true }; // (a pet's bite: takes this much more, or hits this much softer, and for how long: PetTrait)
  dots?: { id: SkillId; n: number; t: number; dmg: number }[]; // the later skills' damage over time, each on its own beside `bleed`: ticks left, seconds to the next, a tick's damage
  wound?: { n: number; t: number; dmg: number }; // what a crit left (Effects.wound): ticks left, seconds to the next, a tick's damage
  poison?: boolean; // its damage over time is Serpent Sting's (shown so), not Rend's
  wander?: Vec; // waiting at camp: where it's pacing to
  march?: true; // on patrol with its camp (patrols.ts): `home` is its place in the walk, moving on
  bolting?: boolean; // this wind-up is for its bolt (EnemyDef.bolt), not a blow
  castT?: number; // casting a spell (CAST): the whole cast, s (its wind-up's length this time); 0 or none when not
  move?: number; // a guardian's: which of his moves (GuardianMove) this wind-up, strike or recovery is; none for a blow
  windT?: number; // the move's whole wind-up, s
  cds?: number[]; // seconds till he can use each of his moves again
  called?: number; // how many times he has called for help this fight
  raging?: boolean; // his enrage is on
  via?: Vec; lostT?: number; // after you out of sight: the spot on your trail it's making for, and how long it's had none (HUNT)
  dry?: number; // (what swims: how long you have been out of the water and out of its reach, s)
  lockT?: number; // interrupted: s till it can cast again (it fights in melee meanwhile)
  as?: string; // one called in who goes by a name of his own (`call.as`, guardians.ts), not his kind's here
  named?: string; // one of WoW's named villains (villains.ts, WANTED): his own name; tougher, always on his own spot
  weak?: true; // one of the opening's swarm (OPENING)
  lead?: true; // a pack's leader (LEADER)
  rare?: string; // a rare elite (RARE): its own name; tougher, a silver frame, always a blue, likelier an epic
  rival?: Rival; // a rival adventurer (rivals.ts)
  left?: true; // a rival who has given up on you: off he goes
  foe?: string; blow?: number; // one of a raid's fight (encounters.ts): its name there (FOES), and how hard it hits beside its kind
  owner?: number; // a rival's pet or demon: whose (it goes when he does, and is worth nothing)
  fought?: Vec; // where you stood when you last hurt its camp: it gives up the chase only once you're CAMP.leash past it (so kiting it, hitting as you go, is fine)
  onPet?: boolean; // the Hunter's pet bit it (Growl): it fights the pet till the pet falls
  slot?: number; // a camp's: which of its camp's enemies it is (CampDef.enemies), so that one alone comes back once it's killed
  loot?: QuestId[]; // dead: quest items its body holds, one per quest, till you loot it (CORPSE: one Loot takes every body near)
  thrown?: { air: number; high: number }; // dead: sent flying by the blow (THROW): s in the air (from its fall, `t` 0), and how high, m
  coin?: number; // dead: copper in its pockets (MONEY.coin), till you loot it
  items?: Item[]; // dead: gear its body holds (a rare's blue, an epic, its camp's green), till you loot it with room in your bag
}

/** The Hunter's pet (PET): following her, going for her target, or fallen (it gets up once the fight is over). */
export interface Pet {
  family: PetFamily; pos: Vec; facing: number; hp: number; maxHp: number;
  state: 'follow' | 'attack' | 'down';
  target: number | null; // whom it's biting
  biteT: number; // seconds to its next bite
  calm: number; // seconds since it was last hurt
  boost?: { n: number; bonus: number }; // (Bestial Wrath: its next `n` bites, each this much harder)
  charged: number[]; // (whom it has already held still with a first bite: PetTrait.opens)
  look?: string; // which beast it's drawn as (petLooks.ts; none: its family's plainest)
  bites?: { on: number; n: number }; // (bites running on one enemy: PetTrait.ramp, .every)
}

export type Phase = 'fight' | 'dead' | 'ghost'; // (a run goes on, quest after quest, until you quit: fallen ('dead'), you release your spirit and run back to your corpse as a ghost, as WoW)

/** (walk: on patrol, how far round its beat it is, m: patrols.ts.)
 *  A camp sleeps until you come near, wakes (its enemies rise), and once cleared comes back after a while. */
export interface CampState { id: number; status: 'dormant' | 'awake' | 'cleared'; timer: number; rare?: { slot: number; name: string }; down?: Record<number, number>; swarm?: true; walk?: number } // swarm: a new character's first pack, big and easy (OPENING); rare: its rare elite, decided as it (re)appears so the maps can show it (the `slot`th of its enemies); down: its killed enemies by slot, and seconds till each comes back (CAMP.respawn, wherever you are)

/** What was settled for a zone's rare elite, at which tick: the one standing and his camp, if there's one. */
export interface RareRoll { tick: number; up?: { camp: number; name: string; seen?: true /* on the maps (spotRare) */; near?: true /* and you've come near him */ } }

/** The zones flown to and quests taken lately, most recent first (kept with the character). */
export interface Recent { honour?: number; /* Honourable Kills (rivals.ts), kept for good */ reps?: Partial<Record<RepId, number>>; /* points with each faction (reputation.ts), kept for good */ zones: ZoneKind[]; quests: QuestId[]; been?: ZoneKind[]; rifts?: string[]; /* the steps of the road you've beaten (Step.id) */ arms?: string[]; /* the bosses' own weapons and shields you've had (BossArm.look) */ tokens?: Record<string, number>; /* bosses' tokens not yet traded, by set (SetTier) */ done?: Partial<Record<ZoneKind, number>>; paths?: ZoneKind[]; places?: Partial<Record<ZoneKind, number[]>>; home?: ZoneKind } // home: where the Hearthstone is set (an inn's tavern; none: Goldshire, Elwynn Forest's settlement) // paths: the zones whose flight master you've found (talked to), so can fly to (the city's always); places: each zone's places (`placesOf`) found, kept for good (once `explored`, by the chunks of the old maps) // been: every zone the quests have been in for this character, in order (a zone newly opened that isn't among them comes next: ZONE_LEVEL)

/** Your dungeon or raid (rifts.ts), kept as you left it till you reset it: which step of the road and
 *  where you stepped out. `on`: you're in it (else it waits as you left it while you're in the city). */
export interface Rift {
  id: string; /* Step.id */ zone: ZoneKind; at: Vec; face: number;
  on?: true;
  home?: Vec; // its boss down, the dungeon over: the portal back to the city
  fell?: true; // you've fallen in it
  rep?: number; // the reputation it's earned so far (REPUTATION), told once it's done
  slain?: Record<number, Record<number, number>>; // what you've killed in it, by camp and slot: how many of that pack, or -1 for all of it. None come back till it's reset (Steve 2026-12-30)
  lay?: number; // how its camps were laid out then (layOf): laid out otherwise since, its mobs are all back
  times?: number; // how many times over `slain` is counted (DIABLO.pack in Diablo mode)
  rare?: true; // its rare elite slain: no other till it's reset
  met?: number[]; left?: number[]; // a raid's other bosses you've come up to, and those you then went on past (the arrow leaves them be)
  armed?: true; // (and you've been clear of that since, so stepping in is meant)
}

export interface State {
  tick: number; seed: number; worldSeed: number; townSeed: number; // (worldSeed: the zone you're in; townSeed: your town's, kept from run to run)
  shots: Shot[];
  phase: Phase; camps: CampState[];
  /** How near a camp wakes (m), if not CAMP.wake: further with the camera behind him, which sees further (set by main.ts each tick). */
  wake?: number;
  /** The character's level and XP (kept between runs), XP gained this run, its talents, and their effects added up
   *  with gear's. Then this run's kills, its quest and the Chieftain. */
  level: number; xp: number; xpRun: number; rageAbility: RageAbility; talents: Talents; gear: Effects; fx: Effects; kills: number;
  /** What's worn (armour, and each fighting style's weapons) and the style in use: switch any time. */
  kit: Kit; style: Style;
  shot?: ShotWith; // what a Hunter shoots with, by race (none given: a bow)
  paced?: true; // the global cooldown is on (always, but in Diablo mode), and the enemies' health eased for it
  diablo?: true; // Diablo mode is on (Input.diablo; DIABLO)
  cls: ClassId; // the class: the Knight, the Archer (Auto Shot from range) or the Mage (Shoot from range, the Archer's twin)
  trained?: AbilityId[]; // the abilities trained at the class's trainer (MONEY.train; none given: every one its level allows, as before training cost gold)
  ranks?: Partial<Record<AbilityId, number>>; // each trained ability's rank bought (RANK; none listed: rank 1; none given: every rank, as before ranks)
  skills?: string[]; // fighting styles, the quiver's slot and demons bought at the trainer (`holds` in loot.ts; none: all)
  pets?: string[]; // the companions held (companions.ts), so none is found twice
  mounts?: string[]; // the mounts held (mounts.ts), likewise
  rides?: boolean; // riding bought (MONEY.riding): from MOUNT_LEVEL you mount up as you run
  mount?: string; // the mount you ride (mounts.ts; none: an ordinary one)
  trap?: Vec | null; // the Archer's Frost Trap, set and waiting
  /** Ground that burns, chills or heals (skills.ts, GroundDef), storms round you, and what's still falling (`land`: the
   *  skill lands as it comes down): ticks left, seconds to the next, a tick's damage before `out`. */
  grounds?: { key: number; id: AbilityId; pos: Vec; n: number; t: number; every: number; radius: number; dmg: number; heal?: number; slow?: number; follow?: true; land?: true; set?: true }[]; // (set: the class set's second burst, on its way: sets.ts)
  petFamily?: PetFamily | null; petLook?: string | null; // the Hunter's tamed beast and which it looks like (petLooks.ts; both kept with the character), and the pet itself while it's out
  pet?: Pet | null;
  killsBy: Partial<Record<EnemyType, number>>; // this run's kills by type
  givers: Giver[]; // the quest givers whose quests matter: the quest zone's three, the zone you're in's three, and any whose quest you've taken (how many of its items or kills you have)
  took?: ZoneKind; // the zone whose board you last took quests at (the Hearthstone's way back)
  opened?: true; // the opening's swarm met (OPENING)
  risen?: number; // which of the Death Knight's first quests this is (WAKING.quests; past them, off to the trainer); gone once on the board
  sets?: number; // sets of three quests handed in at a board
  trainerAt?: number; // your level when you last opened your trainer's building (TRAINER_CALL)
  bounty?: boolean; // Questfall as it's played: quests from the board in each zone's settlement, three at a time (BOUNTY; without it, the first Questfall's quest givers, which only tests still use)
  boards?: true; // begun since the boards stood in the settlements (2026-12-26); one from before is settled up on loading (carryOver)
  owed?: { quests: number; set?: true }; // quests done for the city's old board, paid on the next tick (and the item, if it was the whole set)
  questZone: ZoneKind; // the bonus zone (the flight master says): its quests pay QUEST.bonus × XP. Its three givers all done, it moves to another zone
  quests: number; // quests handed in this run
  zoneQuests?: QuestId[]; // the quests the quest zone's givers have given (since the quests moved there): their follow-ups are fresh ones
  hereQuests?: QuestId[]; // the same for the zone you're in this visit, if it isn't the quest zone (every zone's givers have quests)
  crumb?: ZoneKind | null; // the quests have moved: a breadcrumb, paid on reaching that zone (CHAIN.crumb)
  nodes?: { seed: number; list: QuestNode[] }; // the things for gather and use quests taken in the zone you're in (laid out afresh each visit: `seed` the layout's)
  recent: Recent; // the zones flown to and quests taken lately (kept with the character): offers lean away from them
  rift?: Rift;
  kept?: Record<string, string>; // the other dungeons and raids you've been in, by step, each till you reset it (as words, so a tick needn't copy them)
  trail?: Vec[]; // in a dungeon: the way you've come lately (HUNT), oldest first
  rival?: { m: number; who: Rival }; // the rival who'll come for you next, and metres till he does (RIVAL)
  fight?: Fight; // the raid's fight of its own kind you've come to (encounters.ts)
  boss: number | null; // the Chieftain's id while he's up (a Chieftain quest's kills are done)
  /** Items lying on the ground (walk over one to pick it up), and those picked up this run. */
  lying?: { at: ZoneKind; loot: State['loot'] }; // Questfall: a wild zone's loot left on the ground while you're in town (Steve 2026-12-20: to sell and come back for it)
  loot: { id: number; pos: Vec; item: Item; reward?: number; full?: boolean; lie?: number; near?: boolean; dropped?: 'by' | 'away' }[]; found: Item[]; looks?: string[]; /* every armour piece of a set ever found (pieceKey) */ have: Partial<Record<ItemKind, number>>; held?: string[]; // held: the names of the gear you hold, which drop less (heldOf); have: the best class (bracket) of each kind of your own gear you hold, for drops to fill in (loot.ts, haveOf); reward: a quest's, seconds till it comes to you by itself; lie: seconds it lies before it can be picked up (a bounty's, its light seen); near: you've been by it as it lay, so it comes to you once it can be picked up; dropped: put down out of your own bag (layDown), and whether you're still by it or have been away since
  player: Player; enemies: Enemy[]; nextId: number;
  place: string | null; // where you are, named as you walk in: an area's kind, 'town', or `forest:N` (a stretch of forest)
  /** Each wild zone's treasure chest (chests.ts, CHEST): at which of its spots one stands (-1: none just now), the spot
   *  the last one stood at, and seconds till the next might appear (counting wherever you are). */
  rares?: Partial<Record<ZoneKind, RareRoll>>; // each zone's rare elite, as last settled; one that's `up` is till he's slain (updateRare)
  hunt?: 'villains' | 'rares'; // what was all that was left to do here as you came in: every one of them on the maps this visit (huntOf)
  told?: string[]; // the named villains you've come near, by name: each is said once (spotVillains)
  met?: string[]; // the named villains on the maps, by name: those you've been near, or all of a zone's on the hunt (spotVillains)
  chests?: Partial<Record<ZoneKind, { at: number; last: number; t: number }>>;
  /** Professions (professions.ts; off until PROFESSIONS.on): what the character has made, each zone's veins, herbs and
   *  pools picked (which spot, seconds till it's back), and blows landed towards the next rally, or left of it (below 0). */
  works?: Works; picked?: Partial<Record<ZoneKind, Record<number, number>>>; rally?: number;
  corpse?: Vec | null; // fallen ('dead' or 'ghost'): where your body lies
}

export interface Input {
  move: Vec; // drag to move, length 0..1, screen up = -z
  face?: number; // the arrow keys (Settings → Movement: Arrows): he faces this way whatever way he moves (backing off, turning on the spot)
  strike: boolean; // the big button pressed this tick: auto attack on the nearest enemy (or the one you're pushing at)
  ability?: AbilityId | null; // an ability's button pressed this tick
  swap?: boolean; // the style button pressed this tick: on to the next fighting style you have the weapons for
  target?: number | null; // an enemy tapped this tick: it becomes your target and auto attack turns on at it
  cycle?: 1 | -1; // the next (1, clockwise: to the right on screen) or previous (-1) target button pressed this tick: as a tap on that enemy
  talk?: number | null; // a quest giver spoken to (their index): take their quest, or hand it in
  pick?: number; // handing in: which of the quest's rewards you chose (its index)
  abandon?: number | null; // a taken quest given up (its giver's index), from the quest log
  bagFull?: boolean; // no room in your bag: a quest's reward is dropped at your feet, and items on the ground stay there
  board?: ZoneKind | null; // Last Stand: the three bounties handed in at the board in the city
  boardQuest?: QuestId | null; // with `board`: only this quest of it handed in (its own Hand in button)
  visit?: 'trainer' | 'market' | null; // Last Stand: you opened your trainer's building or the market (an errand there done)
  rift?: 'in' | { id: string; reset?: true } | null; // into a dungeon by the Meeting Stone: on with yours, or the one picked (Step.id), as you left it or `reset`
  trade?: { set: SetTier; kind: ItemKind } | null; // RIFT_LOOT.price tokens of a set for the piece picked, at the Meeting Stone
  diablo?: boolean; // (Settings: Diablo mode on, DIABLO)
  riftAny?: boolean; // (every dungeon open whatever your level: for the tests and playtests only)
  hearth?: boolean; // the Hearthstone used this tick: back to the inn it's set to, after its cast
  city?: City | null; // (with `fly: 'town'`: which of your side's capitals; the one you last left if it doesn't say)
  fly?: ZoneKind | null; // a zone picked from the flight master's list (standing by him): off you fly
  tame?: PetFamily | string | null; /* (a family, or a beast of petLooks.ts) */ // a beast picked at the stable master (the Hunter, in the city): her pet from now on
  release?: boolean; // fallen: Release Spirit (you rise as a ghost at the zone's graveyard)
  revive?: boolean; // a ghost by your corpse, or a dungeon's Spirit Healer: Resurrect (back to life where you stand)
  bagRoom?: number; // how many items your bag has room for (gear looted from bodies past it stays in them)
  stacks?: string[]; // the greys (by name) with a stack in your bag that isn't full: another needs no room
  raresGot?: Record<string, number>; // the rare elites slain, by any of the player's characters: the others turn up first
  villainsGot?: Record<string, number>; // the named villains slain, the same way: whether only rares are left to do (restDone)
  slain?: Record<string, number>; // what the character has slain, by kind: whether a zone's boss is still to do (bossNext, raresOwed)
  noJunk?: boolean; // Auto loot junk off: greys are left behind
  loot?: boolean; // Loot pressed (or a body tapped): by a body with quest items in it, every such body near gives them up (CORPSE); else a quest's thing within reach is picked up or used (NODE)
}

export type GameEvent =
  | { type: 'mats'; got: Mats; from: 'quest' | 'mob' | 'ore' | 'herb' | 'fish'; pos: Vec; at?: number } // (professions: materials, straight to the store; `at`: which of the zone's spots)
  | { type: 'proc'; what: 'burn' | 'drain' | 'rally' | 'free' | 'ready' | 'saved'; id: number; pos: Vec } // (an enchantment going off)
  | { type: 'swing'; step: number; hand: 'main' | 'off'; with: 'auto' | 'heroic' | 'cleave' }
  | { type: 'bountiesDone'; zone: ZoneKind } | { type: 'bountiesTaken'; zone: ZoneKind } // (Last Stand: a zone's three bounties all done: the cache)
  | { type: 'bagFull' } // walked onto an item with no room for it in the bag (it stays on the ground)
  | { type: 'shoot' } // the Archer looses an arrow (Auto Shot)
  | { type: 'petBite'; target: number } // the Hunter's pet bites
  | { type: 'petHurt'; damage: number; by: number }
  | { type: 'petDown' } | { type: 'petUp' } // fallen; up again once the fight's over
  | { type: 'tamed'; family: PetFamily; look?: string }
  | { type: 'hit'; id: number; damage: number; /* the mob's, by which the damage is shown (SHOWN) */ level: number; pos: Vec; heavy: boolean; hitstop: number; kind: HitKind; crit: boolean }
  | { type: 'shot'; id: number; kind: Shot['kind']; mine: boolean; ability?: Shot['ability'] }
  | { type: 'shotHit'; kind: Shot['kind']; pos: Vec; ability?: Shot['ability'] }
  | { type: 'miss'; id: number; pos: Vec; how: 'miss' | 'resist' | 'dodge' | 'parry' } // your blow missed (a spell resisted), or dodged or parried by an enemy
  | { type: 'kill'; id: number; pos: Vec }
  | { type: 'charge' }
  | { type: 'grip'; from: Vec; target: number } // (the Death Knight's Death Grip takes hold, there)
  | { type: 'throw' } // (the Paladin's Hammer of Justice leaves his hand)
  | { type: 'shieldUp' } | { type: 'shieldHit'; left: number } // (the Priest's Power Word: Shield: whole again; a blow on it)
  | { type: 'windup'; id: number }
  | { type: 'interrupted'; id: number; by?: AbilityId } // a caster's spell broken off (by: the interrupt that did it, if one did)
  | { type: 'enemySwing'; id: number }
  | { type: 'hurt'; damage: number; crush?: true } // (crush: a crushing blow, from one three or more levels above you)
  | { type: 'blocked'; id: number; damage: number }
  | { type: 'parry'; id: number; pos: Vec } // you parried an enemy's blow
  | { type: 'dodge'; id: number } // you dodged an enemy's blow (or shot)
  | { type: 'venom'; id: number } // a poisoned auto attack landed (Instant Poison)
  | { type: 'sunder'; id: number; pos: Vec; n: number } // Sunder Armor cracked an enemy's armour
  | { type: 'overpowerReady' }
  | { type: 'channel'; id: AbilityId; target: number; pos: Vec; n: number } // a channel's tick (CHANNELS), on whom
  | { type: 'skill'; id: SkillId; pos: Vec; radius?: number; to?: Vec[] } // a later skill landing (skills.ts): round `pos`, or on each of `to`
  | { type: 'falling'; id: SkillId; pos: Vec; radius: number } // one on its way down (SKILL_FALL)
  | { type: 'ground'; id: AbilityId; pos: Vec; radius: number } // a tick of burning ground, or a storm's
  | { type: 'setBonus'; id: AbilityId; pos: Vec; radius: number; colour: number; pull?: true } // the class set's part in a skill (sets.ts)
  | { type: 'swapStyle'; style: Style }
  | { type: 'overpower' }
  | { type: 'ability'; id: AbilityId } // an ability used (Heroic Strike and Cleave: queued)
  | { type: 'autoOn'; target: number } // auto attack started (or turned on someone new)
  | { type: 'thunderclap'; pos: Vec; radius: number }
  | { type: 'bodyDrop'; id: number; pos: Vec; item: Item } // gear that went into a body (the enemy `id`'s), to be looted
  | { type: 'chest'; zone: ZoneKind; at: number; pos: Vec; item: Item } // a treasure chest opened (chests.ts): which of the zone's spots, and the item that was in it
  | { type: 'companion'; id: CompanionId; pos: Vec } // a companion found (companions.ts): yours for good
  | { type: 'mountFound'; id: MountId; pos: Vec } // a rare mount found (mounts.ts): yours for good
  | { type: 'coin'; amount: number; pos: Vec } // copper looted from the bodies (MONEY.coin), all of it at once
  | { type: 'looted'; ids: number[]; pos: Vec } // the bodies looted at once (AoE loot), and where you stood
  | { type: 'questItem'; id: QuestId; pos: Vec; have: number; need: number } // one more for a quest's count from a kill: a collect quest's item, or a slay quest's kill
  | { type: 'questNode'; id: number; quest: QuestId; pos: Vec } // a quest's thing picked up or used (it goes)
  | { type: 'risen'; step: number } // the Death Knight's next first quest (risen.ts)
  | { type: 'questReady'; id: QuestId } // a quest's done: hand it in to its giver
  | { type: 'questDone'; id: QuestId; xp: number; coin?: number; giver: number; where?: ZoneKind } // a quest handed in (its XP and coins (copper, MONEY.quest), and its reward flies out)
  | { type: 'questAccept'; id: QuestId; giver: number } // a quest taken from a giver
  | { type: 'questLogFull' } // a quest offered, but QUEST.log are on already
  | { type: 'questAbandon'; id: QuestId; giver: number } // a quest given up (its giver offers it again)
  | { type: 'hearth'; on: boolean } // the Hearthstone's cast begun (on) or stopped short
  | { type: 'hearthed'; from: Vec; to: Vec } // its cast done: back by the door of the inn it's set to (`homeOf`)
  | { type: 'questsMoved'; to: ZoneKind; xp: number } // (xp: the breadcrumb's, paid on reaching it)
  | { type: 'crumb'; to: ZoneKind; xp: number; name: string } // the breadcrumb's letter delivered: you've reached the settlement of the zone the quests moved to (name)
  | { type: 'rival'; id: number; who: Rival; level: number } // a rival adventurer comes for you
  | { type: 'rep'; id: RepId; points: number; quest?: true; boss?: true } // reputation earned with a faction (reputation.ts), by a quest, a dungeon's boss, or a whole dungeon (its bosses' in it)
  | { type: 'standing'; id: RepId; standing: Standing } // a new standing with one
  | { type: 'honour'; kills: number; who: Rival; rank?: string } // an Honourable Kill (all told), and the rank it brought
  | { type: 'fight'; what: 'on' | 'wave' | 'volley' | 'heal' | 'ice' | 'thaw' | 'rocket' | 'won'; boss: FightId; pos: Vec; to?: Vec } // (a raid's fight of its own kind, encounters.ts: begun, more of them, your cannons' answer, her health back, your guns frozen and free, off by rocket pack, and won)
  | { type: 'gloat'; who: Rival } // you fell to a rival
  | { type: 'nearby'; who: 'rare' | 'villain'; name: string } // a rare elite or a named villain you've just come near, for the first time (Steve 2026-12-30: "so it's not reliant on sound")
  | { type: 'marked'; villains: number } // the zone's villains still to slay put on the maps, as you come in on their hunt
  | { type: 'rare'; name: string } // a rare elite come onto the maps: you're near him, or he's the next of the hunt (spotRare)
  | { type: 'discover'; name: string; xp: number; pos: Vec } // a place found (once for good): its name and XP
  | { type: 'explored'; zone: ZoneKind } // every place in the zone found
  | { type: 'flightPath'; zone: ZoneKind; name: string } // a zone's flight master found: you can fly there from now on
  | { type: 'flew'; to: ZoneKind; name: string; shift?: Vec } // flown (or hearthed) to another zone: the view lays it out afresh. shift: crossed over without a break (over the edge on a gryphon): how far he moved in the swap, so the camera moves with him
  | { type: 'takeoff'; to: ZoneKind } // up on the flight master's gryphon, bound for a zone
  | { type: 'landed'; to: ZoneKind } // the gryphon down by the flight master there
  | { type: 'awaken'; id: number } // a skeleton lying on the crypt floor starts to get up
  | { type: 'noRage'; id: AbilityId } // an ability pressed without enough rage (or nothing in reach)
  | { type: 'spawn'; id: number }
  | { type: 'campCleared'; id: number; boss: boolean }
  | { type: 'xp'; amount: number; pos: Vec; quest?: true } // (quest: a quest's reward XP)
  | { type: 'levelUp'; level: number }
  | { type: 'mount'; on: boolean } // onto your mount (on) or back on foot
  | { type: 'cave'; enter: boolean; at: Vec; name: string; label: string; left?: boolean } // walked into somewhere new: its name, and what kind of place (`label`); `left`: out of the zone's town or settlement
  | { type: 'drop'; id: number; from: Vec; pos: Vec; item: Item } // flies from `from` (the camp or the Chieftain) to `pos`
  | { type: 'pickup'; id: number; item: Item; again?: true } // (again: one you'd dropped yourself)
  | { type: 'shock'; pos: Vec; radius: number }
  | { type: 'trap'; pos: Vec; radius: number } // the Archer's Frost Trap springs
  | { type: 'daze'; id: number; pos: Vec } // Concussive Shot slows its target
  | { type: 'riftIn'; id: string; zone: ZoneKind } // stepped into it (before its 'flew')
  | { type: 'dazed' } // a blow from behind as you ran: slowed (DAZE)
  | { type: 'riftClear'; pos: Vec; id: string; zone: ZoneKind; clean?: true } // its boss down, the dungeon over: a portal home opens here (clean: you never fell in it)
  | { type: 'token'; set: SetTier; n: number; pos: Vec } // a boss's token of his set, straight to you (n: how many you have)
  | { type: 'traded'; set: SetTier } // tokens given for a piece (its 'pickup' with it)
  | { type: 'riftHome' } // stepped into that (before its 'flew')
  | { type: 'bossRises'; id: number; pos: Vec }
  | { type: 'move'; id: number; move: number; at: 'start' | 'land'; pos: Vec } // a guardian's signature move begins, or lands (a heal, a call and an enrage only land)
  | { type: 'bossDown'; pos: Vec; boss: EnemyType }
  | { type: 'campWoke'; id: number }
  | { type: 'die'; pos: Vec } // you fell (pos: your corpse)
  | { type: 'release'; from: Vec; to: Vec } // Release Spirit: a ghost at the graveyard
  | { type: 'revive'; pos: Vec }; // back to life by your corpse

export type HitKind = 'pet' | 'strike' | 'heroic' | 'cleave' | 'rend' | 'bleed' | 'execute' | 'charge' | 'overpower' | 'thorns' | 'clap';
