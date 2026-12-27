// The other side's towns and posts, held against you (Steve 2026-12-25: "Areas where there is the rival faction ... have the mobs
// be the relevant race(s)"): each people's guards, one who fights hand to hand and one from afar, as they are in WoW round their
// own towns (docs/rival-towns.md). Which places are whose: maps/pact.ts (the towns), maps/posts.ts (the rest); where each pack
// stands: `garrisonCamps`. They're mobs like any others, in packs; quests against them: assaults.ts.
import { rand } from './rng';
import type { People } from './peoples';
import type { Faction } from './sides';
import type { EnemyDef, EnemyType } from './tuning';
import type { Vec } from './types';

export type GarrisonType = 'guardhuman' | 'bowhuman' | 'guarddwarf' | 'gundwarf' | 'guardgnome' | 'magegnome' | 'guardnightelf' | 'druidnightelf' | 'guardhighelf' | 'bowhighelf' | 'guarddraenei' | 'priestdraenei'
  | 'guardorc' | 'shamanorc' | 'guardtroll' | 'axetroll' | 'guardtauren' | 'shamantauren' | 'guarddeathless' | 'brewerdeathless' | 'guardbloodelf' | 'magebloodelf';
/** The peoples who have guards (a goblin town is neutral). */
export type Garrisoned = Exclude<People, 'goblin'>;
interface Guard {
  people: Garrisoned;
  /** What they're called, alone and after their place's name ("Astranaar Sentinel"). */
  name: string; label: string;
  def: EnemyDef; xp: number;
}
const MELEE: EnemyDef = { hp: 170, radius: 0.5, speed: 3.6, windup: 0.9, active: 0.08, recover: 0.55, cooldown: 1.3, reach: 1.9, damage: 13, arc: 1.4, poise: false, knockScale: 0.8, spawn: 0.5, hurt: 0.35, clipAttack: '1H_Melee_Attack_Chop', clipFrom: 0.1, clipImpact: 0.55, clipTo: 1.0 };
const CASTER: EnemyDef = { hp: 115, radius: 0.45, speed: 3.0, windup: 1.0, active: 0.05, recover: 0.65, cooldown: 2.1, reach: 1.2, damage: 13, arc: 1, poise: false, knockScale: 1, spawn: 0.5, hurt: 0.4, clipAttack: 'Spellcast_Shoot', clipFrom: 0.1, clipImpact: 0.5, clipTo: 0.9 };
const SHOOTER: EnemyDef = { ...CASTER, clipAttack: '2H_Ranged_Shoot', clipImpact: 0.4, clipTo: 1.0, ranged: { shot: 'bolt', speed: 13, range: 9 } };
const THROWER: EnemyDef = { ...CASTER, clipAttack: 'Throw', clipImpact: 0.55, clipTo: 0.95 };
export const GARRISON: Record<GarrisonType, Guard> = {
  guardhuman: { people: 'human', name: 'Stormwind City Guard', label: 'Guard', xp: 5, def: MELEE },
  bowhuman: { people: 'human', name: 'Alliance Archer', label: 'Archer', xp: 5, def: SHOOTER },
  guarddwarf: { people: 'dwarf', name: 'Ironforge Mountaineer', label: 'Mountaineer', xp: 5, def: { ...MELEE, hp: 190, speed: 3.2, reach: 1.7 } },
  gundwarf: { people: 'dwarf', name: 'Alliance Rifleman', label: 'Rifleman', xp: 5, def: SHOOTER },
  guardgnome: { people: 'gnome', name: 'Gnomeregan Guard', label: 'Tinker Guard', xp: 5, def: { ...MELEE, hp: 150, radius: 0.42, reach: 1.6 } },
  magegnome: { people: 'gnome', name: 'Gnomish Mage', label: 'Mage', xp: 5, def: { ...CASTER, radius: 0.42, ranged: { shot: 'waterbolt', speed: 10, range: 9 } } },
  guardnightelf: { people: 'nightelf', name: 'Darnassus Sentinel', label: 'Sentinel', xp: 5, def: { ...MELEE, hp: 155, radius: 0.45, speed: 3.9, clipAttack: '1H_Melee_Attack_Slice_Diagonal', clipImpact: 0.45 } },
  druidnightelf: { people: 'nightelf', name: 'Druid of the Grove', label: 'Druid', xp: 5, def: { ...CASTER, ranged: { shot: 'lightning', speed: 11, range: 9 } } },
  guardhighelf: { people: 'highelf', name: 'High Elf Guard', label: 'Swordsman', xp: 5, def: { ...MELEE, hp: 160, speed: 3.8 } },
  bowhighelf: { people: 'highelf', name: 'High Elf Ranger', label: 'Ranger', xp: 5, def: { ...SHOOTER, clipAttack: 'Bow_Draw', clipImpact: 0.9, clipTo: 1.2 } },
  guarddraenei: { people: 'draenei', name: 'Exodar Peacekeeper', label: 'Peacekeeper', xp: 6, def: { ...MELEE, hp: 190, radius: 0.6, reach: 2.1 } },
  priestdraenei: { people: 'draenei', name: 'Draenei Anchorite', label: 'Anchorite', xp: 5, def: { ...CASTER, radius: 0.55, ranged: { shot: 'moonfire', speed: 10, range: 9 } } },
  guardorc: { people: 'orc', name: 'Orgrimmar Grunt', label: 'Grunt', xp: 5, def: { ...MELEE, speed: 3.4, damage: 14 } },
  shamanorc: { people: 'orc', name: 'Horde Shaman', label: 'Shaman', xp: 5, def: { ...CASTER, ranged: { shot: 'lightning', speed: 11, range: 9 } } },
  guardtroll: { people: 'troll', name: 'Sen\'jin Watcher', label: 'Watcher', xp: 5, def: { ...MELEE, hp: 155, reach: 2.2, arc: 0.9 } },
  axetroll: { people: 'troll', name: 'Horde Headhunter', label: 'Headhunter', xp: 5, def: { ...THROWER, ranged: { shot: 'axe', speed: 11, range: 8 } } },
  guardtauren: { people: 'tauren', name: 'Bluffwatcher', label: 'Brave', xp: 6, def: { ...MELEE, hp: 215, radius: 0.6, speed: 3.2, windup: 1.1, recover: 0.7, cooldown: 1.6, reach: 2.1, damage: 16, knockScale: 0.6, clipAttack: '2H_Melee_Attack_Chop', clipFrom: 0.3, clipImpact: 0.78, clipTo: 1.4 } },
  shamantauren: { people: 'tauren', name: 'Tauren Spiritwalker', label: 'Spiritwalker', xp: 6, def: { ...CASTER, hp: 145, radius: 0.6, knockScale: 0.7, ranged: { shot: 'lightning', speed: 11, range: 9 } } },
  guarddeathless: { people: 'deathless', name: 'Deathguard', label: 'Deathguard', xp: 5, def: MELEE },
  brewerdeathless: { people: 'deathless', name: 'Forsaken Apothecary', label: 'Apothecary', xp: 5, def: { ...THROWER, ranged: { shot: 'hex', speed: 9, range: 9 } } },
  guardbloodelf: { people: 'bloodelf', name: 'Silvermoon Guardian', label: 'Guardian', xp: 5, def: { ...MELEE, speed: 3.9 } },
  magebloodelf: { people: 'bloodelf', name: 'Blood Elf Magister', label: 'Magister', xp: 5, def: { ...CASTER, ranged: { shot: 'fireball', speed: 9, range: 9 } } },
};
export const GARRISON_TYPES = Object.keys(GARRISON) as GarrisonType[];
export const isGarrison = (t: EnemyType): t is GarrisonType => t in GARRISON;
/** Whose guards a people are (a tauren lives at Talrendis Point, but doesn't hold it). */
export const sideHeld = (p: Garrisoned): Faction => (['orc', 'troll', 'tauren', 'deathless', 'bloodelf'].includes(p) ? 'horde' : 'alliance');
/** A people's guards: him who fights hand to hand first. */
export const guardsOf = (p: Garrisoned): GarrisonType[] => GARRISON_TYPES.filter(t => GARRISON[t].people === p);
/** Everyone on a people's side: whoever stands in a place of theirs. */
export const guardsWith = (p: Garrisoned): GarrisonType[] => GARRISON_TYPES.filter(t => sideHeld(GARRISON[t].people) === sideHeld(p));

/** What a place's guards are called after: its name, less "The" and what sort of place it is (unless it's someone's). */
export const placeTag = (name: string): string => {
  const n = name.replace(/^(The|Camp) /, ''), short = n.replace(/ (Keep|Hold|Fort|Harbor|Stronghold|Lodge|Hamlet|Village|Camp|Landing|Outpost|Post|Tower|Encampment|Crash Site|Watch|Pointe?)$/, '');
  return short === n || short === 'Honor' || /['’]s?$/.test(short) || / of$/.test(short) ? n : short;
};
/** What one of a garrison is called, standing where it does. */
export const guardName = (t: GarrisonType, place: string) => `${placeTag(place)} ${GARRISON[t].label}`;

/** Garrisons: how far apart their packs stand (m), how near another camp may be (`tight`: where there's no room else), how many packs a town and a post have, how far
 *  out from a landmark's foot they stand; the first `area` they're numbered from (clear of the map's own pockets). */
export const HOLD = { gap: 12.5, camps: 11, tight: 8, town: 8, post: 4, ring: [3, 17], area: 1000 } as const;

/** A garrison's packs: `from` spots (tried in a random order), each people by its share, by turns hand to hand and from afar. */
export function garrisonCamps(seed: number, spots: Vec[], most: number, peoples: [Garrisoned, number][], ok: (p: Vec) => boolean): { x: number; z: number; type: GarrisonType }[] {
  let s = seed >>> 0;
  const r = () => { let v: number; [v, s] = rand(s); return v; };
  const all = peoples.reduce((n, [, k]) => n + k, 0), owed = peoples.map(() => 0), had = peoples.map(() => 0), out: { x: number; z: number; type: GarrisonType }[] = [];
  for (const { p } of spots.map(p => ({ p, at: r() })).sort((a, b) => a.at - b.at)) {
    if (out.length >= most) break;
    if (out.some(o => Math.hypot(o.x - p.x, o.z - p.z) < HOLD.gap) || !ok(p)) continue;
    let best = 0;
    peoples.forEach(([, k], n) => { owed[n] += k / all; if (owed[n] > owed[best] + 1e-9) best = n; });
    owed[best]--;
    const guards = guardsOf(peoples[best][0]);
    out.push({ ...p, type: guards[had[best]++ % 3 === 2 ? 1 : 0] });
  }
  return out;
}
