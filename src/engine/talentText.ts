// What a talent does, in words made from its own numbers (Talent.text), so the two can never disagree: the talent
// screen, docs/mechanics.md and the tests all read these. A talent with something of its own to say (a burst, burning
// ground) is given its line in talentTrees.ts.
import type { Effects, SkillMod, Talent } from './talents';
import { ABILITIES, ARPG, ENRAGE, FLURRY, LOW, TWIN, ownMove, type AbilityId } from './tuning';
import type { ClassId } from './loot';

/** What fills each class's bar. (The Druid's is Rage as a bear and Energy as a cat.) */
const BAR: Record<ClassId, string> = { knight: 'Rage', archer: 'Focus', mage: 'Mana', rogue: 'Energy', priest: 'Mana', warlock: 'Mana', paladin: 'Mana', shaman: 'Mana', druid: 'Rage or Energy', dreadknight: 'Runic Power' };
const PET: Partial<Record<ClassId, string>> = { warlock: 'Your demon', shaman: 'Searing Totem', dreadknight: 'Your ghoul' };
const num = (n: number) => String(+n.toFixed(1)), pc = (n: number) => `${+(n * 100).toFixed(1)}%`;
/** "a 12%", "an 18%". */
const a = (n: number) => `a${/^(8|11%|18)/.test(pc(n)) ? 'n' : ''} ${pc(n)}`;
const list = (all: string[]) => all.length < 2 ? all[0] ?? '' : `${all.slice(0, -1).join(', ')} and ${all[all.length - 1]}`;

type Line = (n: number, bar: string, pet: string, call: (base: AbilityId) => string) => string;
const SAID: Partial<Record<keyof Effects, Line>> = {
  damage: n => `+${pc(n)} damage`, might: n => `+${pc(n)} damage`, autos: n => `+${pc(n)} auto attack damage`, haste: n => `+${pc(n)} attack speed`,
  crit: n => `+${pc(n)} chance to crit`, critDamage: n => `Crits deal ${pc(n / 2)} more`,
  hp: n => `+${num(n)} max health`, vigour: n => `+${pc(n)} max health`, plating: n => `+${pc(n)} armour`, wards: n => `${pc(n)} less damage taken`,
  lowTaken: n => `${pc(n)} less damage taken under ${pc(LOW)} health`,
  dodge: n => `+${pc(n)} chance to dodge`, parry: n => `+${pc(n)} chance to parry`, block: n => `+${pc(n)} chance to block`,
  expertise: n => `Enemies avoid ${pc(n)} fewer of your attacks`, move: n => `+${pc(n)} movement speed`, regen: n => `Health comes back ${pc(n)} faster out of combat`,
  rageGain: (n, bar) => `+${pc(n)} ${bar} from everything`, rageCost: (n, bar) => `Everything costs ${num(n)} less ${bar}`, rageMax: (n, bar) => `Hold ${num(n)} more ${bar}`,
  regenRes: (n, bar) => `${bar} comes back ${pc(n)} faster`, rageDamage: (n, bar) => `+${pc(n)} damage with your ${bar} at least half full`,
  critRage: (n, bar) => `Crits give ${num(n)} ${bar}`, killRage: (n, bar) => `Kills give ${num(n)} ${bar}`, avoidRage: (n, bar) => `Avoiding or blocking an attack gives ${num(n)} ${bar}`,
  killCd: n => `Kills take ${num(n)} s off every cooldown`, killHeal: n => `Kills heal ${pc(n)} of your health`,
  dots: n => `+${pc(n)} damage over time`, dotLeech: n => `Damage over time heals you for ${pc(n)} of it`, dotCrit: n => `Damage over time has ${a(n)} chance to crit`,
  slowDamage: n => `+${pc(n)} damage to slowed enemies`, stunDamage: n => `+${pc(n)} damage to stunned enemies`, lowDamage: n => `+${pc(n)} damage to enemies under a third of their health`,
  slowCrit: n => `+${pc(n)} chance to crit slowed enemies`, stunCrit: n => `+${pc(n)} chance to crit stunned enemies`, shieldDamage: n => `+${pc(n)} damage while a shield is on you`,
  guard: n => `Your shields hold ${pc(n)} more`, healing: n => `Your healing does ${pc(n)} more`, drink: n => `Heal for ${pc(n)} of the damage you deal`,
  leech: n => `Heal ${num(n)} a hit`, cleave: (n, _, __, call) => `${call('cleave')} hits ${n} more ${n > 1 ? 'enemies' : 'enemy'}`, multishot: (n, _, __, call) => `${call('multishot')} hits ${n} more ${n > 1 ? 'enemies' : 'enemy'}`,
  trapStun: (n, _, __, call) => `${call('trap')} stuns for ${num(n)} s`, trapHeal: (n, _, __, call) => `${call('trap')} heals ${pc(n)} of your health`,
  sweep: (_, __, ___, call) => `${call('overpower')} hits everything around you`, shock: (n, _, __, call) => `${call('charge')} stuns everything near where you land for ${num(n)} s`, catch: n => `Auto attacks hit ${num(n)} more ${n > 1 ? 'enemies' : 'enemy'}`,
  flurry: n => `After a crit, your next ${FLURRY} auto attacks come ${pc(n)} faster`, enrage: n => `Being hit makes your next ${ENRAGE} hits do ${pc(n)} more`,
  wound: n => `Crits do ${pc(n)} of their damage again over time`, clear: n => `Auto attacks have ${a(n)} chance to make your next ability free`,
  extra: n => `Auto attacks have ${a(n)} chance to strike twice`, stunChance: n => `Auto attacks have ${a(n)} chance to stun`,
  cheat: n => `Once a fight, a killing blow leaves you at ${pc(n)} health`, counter: n => `Avoiding or blocking an attack strikes back for ${pc(n)} of an auto attack`,
  spikes: n => `Whatever hits you takes ${pc(n)} of an auto attack`, perDot: n => `+${pc(n)} damage for each of your afflictions on an enemy`,
  pet: (n, _, pet) => `${pet} deals ${pc(n)} more`, petHp: (n, _, pet) => `${pet} has ${pc(n)} more health`, petHaste: (n, _, pet) => `${pet} attacks ${pc(n)} faster`,
  petCrit: (n, _, pet) => `${pet} has ${a(n)} chance to crit`, petHeal: (n, _, pet) => `${pet} heals you for ${pc(n)} of its damage`,
};
const WHEN = { two: 'with a two-handed weapon', one: 'with a one-handed weapon', dual: 'with a weapon in each hand' } as const;
const names = (ids: AbilityId[]) => list(ids.map(id => (ABILITIES as Record<string, { name: string }>)[id].name));
/** What it does to some moves, as one sentence. */
function moves(cls: ClassId, m: Partial<SkillMod> & { skills: AbilityId[] }, n: number): string {
  const many = m.skills.length > 1 || m.skills[0] === 'missiles', v = (one: string, all: string) => (many ? all : one), x = (k: keyof SkillMod) => (m[k] ?? 0) * n, does: string[] = [];
  const next = (ABILITIES as Record<string, { petNext?: unknown }>)[m.skills[0]].petNext;
  if (m.damage) does.push(`${v('deals', 'deal')} ${pc(x('damage'))} more`);
  if (m.crit) does.push(`${v('has', 'have')} +${pc(x('crit'))} chance to crit`);
  if (m.cooldown) does.push(`${v('is', 'are')} ready ${pc(x('cooldown'))} sooner`);
  if (m.cost) does.push(`${v('costs', 'cost')} ${num(x('cost'))} less ${BAR[cls]}`);
  if (m.gain) does.push(`${v('gives', 'give')} ${pc(x('gain'))} more ${BAR[cls]}`);
  if (m.charges) does.push(`${v('has', 'have')} ${x('charges') > 1 ? `${x('charges')} more charges` : 'one more charge'}`);
  if (m.stun) does.push(`${v('stuns', 'stun')} for ${num(x('stun'))} s${(ABILITIES as Record<string, { stun?: number }>)[m.skills[0]].stun || (TWIN[m.skills[0]] ?? m.skills[0]) === 'charge' ? ' longer' : ''}`);
  if (m.slow) does.push(`${v('slows', 'slow')} for ${num(x('slow'))} s${(ABILITIES as Record<string, { slow?: number }>)[m.skills[0]].slow ? ' longer' : ''}`);
  if (m.next) does.push(`${v('empowers', 'empower')} ${x('next')} more ${next ? 'pet attacks' : 'auto attacks'}`);
  if (m.ticks) does.push(`${v('ticks', 'tick')} ${x('ticks') > 1 ? `${x('ticks')} more times` : 'once more'}`);
  if (m.heal) { const k = (ABILITIES as Record<string, { heal?: number; ground?: { heal?: number } }>)[m.skills[0]]; does.push(`${v('heals', 'heal')} ${pc(x('heal'))} ${k.heal || k.ground?.heal ? 'more ' : ''}of your health`); }
  return `${names(m.skills)} ${list(does)}`;
}
const BY = { auto: 'Auto attacks have', crit: 'Crits have', dot: 'Damage over time has', avoid: 'Avoiding or blocking an attack has' } as const;
/** Everything a talent does at `n` ranks (`own`: its own line, in place of the words its numbers make). */
export function describe(cls: ClassId, t: Pick<Talent, 'fx' | 'mod' | 'ready' | 'when'>, n: number, own?: string): string {
  if (own) return own;
  const parts: string[] = [], call = (base: AbilityId) => names([ownMove(cls, base)]);
  for (const [k, v] of Object.entries(t.fx) as [keyof Effects, number][]) parts.push((k === 'multishot' && (cls === 'warlock' || cls === 'priest') ? `${call(k)} reaches ${num(v * n * ARPG.areaTalent)} m further` : SAID[k]!(v * n, BAR[cls], PET[cls] ?? 'Your pet', call)) + (t.when ? ` ${WHEN[t.when]}` : '')); // (talents.test.ts: none without its words)
  if (t.mod) parts.push(moves(cls, t.mod, n));
  if (t.ready) {
    const { by, skills, chance } = t.ready, finish = skills.some(id => ['execute', 'killshot'].includes(TWIN[id] ?? id));
    parts.push(`${Array.isArray(by) ? `${names(by)} ${by.length > 1 ? 'have' : 'has'}` : BY[by]} ${a(Math.min(1, chance * n))} chance to ${finish ? `make ${names(skills)} usable on any enemy` : `ready ${names(skills)}`}`);
  }
  return parts.join('. ');
}
