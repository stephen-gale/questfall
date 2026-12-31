// Who leaves which piece of a class set (Steve 2026-12-29: "Do they drop from the right sub bosses? For pieces you've made up like bracers etc
// make it consistent with other dungeons where they do exist"). From WoW's own drop tables (docs/set-drops.md); the pieces WoW's set never had are
// marked so there and here, each left by what leaves that slot in the sets that do have it: a dungeon's trash its bracers and belt, a raid's early bosses
// the small pieces. How often: RIFT_LOOT (tuning.ts). Tokens are still the last boss's alone.
import { standIns } from './bossLoot';
import { CLASSES, hasSet, SETS, type ClassId, type ItemKind, type SetTier } from './loot';
import { GUARDIANS, type GuardianId } from './guardians';
import { ORDER, type Step } from './rifts';
import { rareId, ZONE_RARES } from './rares';

/** At the steps of the set `at` (its place in SETS): `who` leaves these kinds, to all or only these classes; `set`: of another set than the place's; `needs`: once you've beaten that step or the one before it (stepReached).
 *  `who`: a boss, several that are one fight (a+b: a share each), `trash:<place>` (any pack of its ordinary mobs) or a rare elite (rareId). */
interface Row { at: SetTier; who: string; kinds: string; to?: string; set?: SetTier; needs?: string }
const rows = (at: SetTier, ...list: [who: string, kinds: string, to?: string, set?: SetTier, needs?: string][]): Row[] => list.map(([who, kinds, to, set, needs]) => ({ at, who, kinds, to, set, needs }));

const LBRS = 'trash:lowerblackrock', UBRS = 'trash:upperblackrock', SCHOLO = 'trash:crypt', LIVING = 'trash:stratholmeliving', DEAD = 'trash:stratholmedead';
/** Tier 0, and Tier 0.5 with it (WoW's was the same pieces, made better). None in Blackrock Depths or Dire Maul. */
const TIER0: readonly [cls: string, kind: string, ...who: string[]][] = [
  ['', 'head', 'gandling'], ['', 'chest', 'drakkisath'], ['', 'legs', 'rivendere'],
  ['knight', 'shoulders', 'rend'], ['knight', 'hands', 'ramstein'], ['knight', 'feet', 'kirtonos'], ['knight', 'wrists', LBRS, UBRS], ['knight', 'waist', DEAD, LBRS],
  ['archer', 'shoulders', 'wyrmthalak'], ['archer', 'hands', 'voone'], ['archer', 'feet', 'nerubenkan'], ['archer', 'wrists', DEAD, LIVING, UBRS], ['archer', 'waist', LBRS, UBRS],
  ['mage', 'shoulders', 'rasfrostwhisper'], ['mage', 'hands', 'krastinov', SCHOLO], ['mage', 'feet', 'rare:hearthsinger_forresten'], ['mage', 'wrists', LBRS, UBRS], ['mage', 'waist', LIVING, DEAD, LBRS, SCHOLO],
  ['rogue', 'shoulders', 'willey'], ['rogue', 'hands', 'voshgajin'], ['rogue', 'feet', 'rattlegore'], ['rogue', 'wrists', SCHOLO, LBRS, LIVING], ['rogue', 'waist', LBRS, UBRS],
  ['priest', 'shoulders', 'solakar'], ['priest', 'hands', 'galford'], ['priest', 'feet', 'maleki'], ['priest', 'wrists', LIVING, DEAD], ['priest', 'waist', LBRS, UBRS],
  ['warlock', 'shoulders', 'jandice'], ['warlock', 'hands', 'polkelt'], ['warlock', 'feet', 'anastari'], ['warlock', 'wrists', LBRS, UBRS], ['warlock', 'waist', SCHOLO, LIVING, DEAD],
  ['paladin', 'shoulders', 'thebeast'], ['paladin', 'hands', 'timmy'], ['paladin', 'feet', 'balnazzar'], ['paladin', 'wrists', SCHOLO], ['paladin', 'waist', LIVING, DEAD],
  ['shaman', 'shoulders', 'gyth'], ['shaman', 'hands', 'emberseer'], ['shaman', 'feet', 'omokk'], ['shaman', 'wrists', LIVING, DEAD, SCHOLO], ['shaman', 'waist', LBRS, UBRS],
  ['druid', 'shoulders', 'gizrul'], ['druid', 'hands', 'unforgiven', LBRS, UBRS], ['druid', 'feet', 'smolderweb'], ['druid', 'wrists', LIVING, DEAD, SCHOLO], ['druid', 'waist', SCHOLO, LBRS],
];
const tier0 = (at: SetTier) => TIER0.flatMap(([to, kinds, ...who]): Row[] => who.map(w => ({ at, who: w, kinds, to: to || undefined })));
/** A continent's dungeons, whose sets WoW gives no bracers, belt or boots: as Tier 0's dungeons, the first two from the trash, the boots from a boss, their first. */
const DUNGEONS = (at: SetTier, first: Record<string, string>) => Object.entries(first).flatMap(([k, boss]) => rows(at, [`trash:${k}`, 'wrists waist'], [boss, 'feet']));
const REAL = 'head shoulders chest hands legs', NAXX = 'shoulders wrists waist feet';

const ROWS: readonly Row[] = [
  ...tier0(0), ...tier0(1),
  ...rows(2, ['gharr', 'head'], ['magmadarr', 'legs'], ['golemmag', 'chest'], ['sulfuronn', 'shoulders', 'knight archer rogue priest'], ['geddonn', 'shoulders', 'mage warlock paladin shaman druid'],
    ['lucifronn', 'hands', 'knight warlock'], ['shazrah', 'hands', 'archer mage druid'], ['gehennash', 'hands', 'rogue priest paladin shaman'],
    ['gehennash', 'feet', 'knight archer'], ['lucifronn', 'feet', 'mage paladin shaman druid'], ['shazrah', 'feet', 'rogue priest warlock'],
    ['trash:moltencore', 'wrists waist'], ['ragnarros', 'legs', undefined, 3]),
  ...rows(3, ['onyxea', 'head'], ['razorgorr', 'wrists'], ['vaelastrass', 'waist'], ['lashlayar', 'feet'], ['firemawe', 'hands'], ['ebonrocc', 'hands'], ['flamegorr', 'hands'], ['chromaggos', 'shoulders'], ['nefarion', 'chest']),
  // (Ours: bracers and belt, where Zul'Gurub's own sets have theirs, and gloves, from the first of the Ruins.)
  ...rows(4, ['cthunn', 'chest'], ['veknilosh', 'head', 'knight priest mage warlock'], ['veklorr', 'head', 'paladin archer rogue shaman druid'], ['ourro', 'legs'], ['viscidius', 'shoulders feet'], ['huhurann', 'shoulders feet'],
    ...['venoxis', 'jeklikk', 'arlokk', 'thekall', 'marlii'].map((b): [string, string] => [b, 'wrists waist']), ['kurinnax', 'hands'], ['rajax', 'hands']),
  ...rows(5, ['anubrekhan', 'wrists'], ['faerlinna', 'wrists'], ['maexna', 'hands'], ['patchwerck', 'shoulders'], ['grobulus', 'shoulders'], ['glutt', NAXX], ['nothh', 'waist'], ['heigann', 'waist'], ['razuvius', 'feet'], ['gothikk', 'feet'],
    ['lothebb', 'legs'], ['korthaz+blaumeuxx+zelliek+rivendair', 'chest'], ['thadius', 'head']),
  ...rows(6, ['curattor', 'hands'], ['malchezzar', 'head'], ['maulgarr', 'shoulders'], ['gruull', 'legs'], ['magtheridonn', 'chest']),
  ...DUNGEONS(6, { ramparts: 'gargolmar', bloodfurnace: 'themaker', slavepens: 'mennu', underbog: 'hungarfen', manatombs: 'pandemonius', auchenai: 'shirrak', oldhillsbrad: 'lieutenantdrake', sethekk: 'syth', shadowlab: 'hellmaw',
    shatteredhalls: 'nethekurse', steamvault: 'thespia', blackmorass: 'deja', mechanar: 'gyrokill', botanica: 'sarannis', arcatraz: 'zereketh', magisters: 'selin' }),
  // (Ours: bracers, belt and boots, by the Sunwell's order.)
  ...rows(7, ['leotheras', 'hands'], ['karathress', 'legs'], ['vashj', 'head'], ['voidreaver', 'shoulders'], ['kaelthass', 'chest'], ['hydross', 'wrists'], ['lurkerbelow', 'waist'], ['morogrim', 'feet'], ['alar', 'wrists waist'], ['solarian', 'feet']),
  ...rows(8, ['azgalor', 'hands'], ['archimonde', 'head'], ['shahraz', 'shoulders'], ['gathios+zerevor+malande+veras', 'legs'], ['illidan', 'chest'], ['kalecgos+sathrovarr', 'wrists'], ['brutallus', 'waist'], ['felmyst', 'feet'], ['alythess+sacrolash', 'wrists waist feet']),
  // (Ours: bracers, belt and boots, from those who left Tier 3's.)
  ...rows(9, ['kelthuzadd', 'head'], ['thadius', 'legs'], ['lothebb', 'shoulders'], ['korthaz+blaumeuxx+zelliek+rivendair', 'chest'], ['glutt', 'chest legs shoulders'], ['anubrekhan', 'wrists'], ['faerlinna', 'wrists'], ['nothh', 'waist'], ['heigann', 'waist'],
    ['razuvius', 'feet'], ['gothikk', 'feet'], ['sartharion', 'hands'], ['stonewatcher', 'chest hands legs'],
    // (The Vault's other three came to it with the raids whose sets they leave.)
    ['stormwatcher', 'hands legs', undefined, 10, 'ulduar'], ['flamewatcher', 'hands legs', undefined, 11, 'trialcrusader'], ['icewatcher', 'hands legs', undefined, 12, 'icecrowncitadel']),
  ...DUNGEONS(9, { utgardekeep: 'princekeleseth', nexus: 'telestra', azjolnerub: 'krikthir', ahnkahet: 'nadox', draktharon: 'trollgore', violethold: 'erekem', gundrak: 'sladran', hallsofstone: 'krystallus', hallsoflightning: 'bjarngrim', oculus: 'drakos',
    culling: 'meathook', utgardepinnacle: 'svala', trialchampion: 'eadric+paletress', forgeofsouls: 'bronjahm', pitofsaron: 'garfrost', hallsofreflection: 'falric' }),
  // (Ours from here on: bracers, belt and boots, from each raid's first.)
  ...rows(10, ['hodir', 'chest legs'], ['thorim', 'head shoulders'], ['mimiron', 'head hands'], ['freya', 'hands legs'], ['yoggsaron', 'chest shoulders'], ['leviathan', 'wrists'], ['ignis', 'waist'], ['razorscale', 'waist'], ['xt', 'feet']),
  ...rows(11, ['icehowl', REAL], ['jaraxxus', REAL], ['gorgrim', REAL], ['fjola+eydis', REAL], ['anubarakk', REAL], ['gormok', 'wrists'], ['dreadscale', 'waist'], ['acidmaw', 'feet']),
  ...rows(12, ['saurfang', REAL], ['putricide', REAL], ['lanathel', REAL], ['sindragosa', REAL], ['marrowgar', 'wrists'], ['deathwhisper', 'waist'], ['overlord', 'feet']),
];

/** A piece somebody may leave: `share` of the time he otherwise would, where he's one of several in a fight. */
export interface SetDrop { who: string; set: SetTier; kind: ItemKind; share: number; needs?: string }
/** Every piece left at the steps of a set, for a class: worked out once. */
const KNOWN = new Map<string, SetDrop[]>();
const dropsOf = (at: SetTier, cls: ClassId): SetDrop[] => {
  const key = `${at} ${cls}`, was = KNOWN.get(key); if (was) return was;
  const all = ROWS.filter(r => r.at === at && (!r.to || r.to.split(' ').includes(cls)) && hasSet(cls, r.set ?? at)).flatMap(r => {
    const who = r.who.split('+'), set = r.set ?? at;
    return who.flatMap(w => r.kinds.split(' ').filter(k => SETS[set][cls].pieces[k as ItemKind]).map((k): SetDrop => ({ who: w, set, kind: k as ItemKind, share: 1 / who.length, ...(r.needs ? { needs: r.needs } : {}) })));
  });
  // (Where a class has no set, what stands in for its pieces, by who leaves those in WoW: a share each of one boss's odds, where several do.)
  for (const [kind, a] of standIns(cls, at)) all.push(...a.from.map((who): SetDrop => ({ who, set: at, kind, share: 1 / a.from.length })));
  KNOWN.set(key, all); return all;
};
/** The pieces a boss (his id), a rare elite (rareId) or a place's ordinary mobs (`trash:<place>`) may leave a class at a step of the road. */
export const piecesFrom = (st: Pick<Step, 'set'>, who: string, cls: ClassId): SetDrop[] => st.set === null ? [] : dropsOf(st.set, cls).filter(d => d.who === who);
/** All a step's place may leave a class, by whom: `bosses` its own. */
export const piecesAt = (st: Pick<Step, 'set' | 'zone'>, bosses: readonly string[], cls: ClassId): SetDrop[] => st.set === null ? [] : dropsOf(st.set, cls).filter(d =>
  d.who === `trash:${st.zone}` || bosses.includes(d.who) || (ZONE_RARES[st.zone] ?? []).some(r => rareId(r.name) === d.who));
/** The place somebody in the table is in. */
export const placeOf = (who: string): string => who.startsWith('trash:') ? who.slice(6) : who.startsWith('rare:') ? Object.entries(ZONE_RARES).find(([, rs]) => rs.some(r => rareId(r.name) === who))![0] : GUARDIANS[who as GuardianId].zone;
/** Everyone who may leave one piece of a set, and where. */
export const leaversOf = (set: SetTier, kind: ItemKind, cls: ClassId): (SetDrop & { at: string })[] => ORDER.flatMap((_, at) => dropsOf(at as SetTier, cls)).filter(d => d.set === set && d.kind === kind).map(d => ({ ...d, at: placeOf(d.who) }));
/** Everyone named in the table (its test). */
export const LEAVERS = [...new Set(CLASSES.flatMap(c => ORDER.flatMap((_, at) => dropsOf(at as SetTier, c).map(d => d.who))))];
