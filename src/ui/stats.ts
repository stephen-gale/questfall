// Lifetime stats, kept in the browser: the character's (`laststand-stats`) and the account's (`laststand-account`, every
// character there is rolled up). They feed the character's achievements (src/ui/achievements.ts),
// which replaced the Stats screen; which achievements are earned, and when, is kept here too (`earned`).
import type { GameEvent, Recent, State } from '../engine/types';
import { homeSide } from '../engine/sides';
import { markSaved } from './cloud';
import { ACHIEVEMENTS, newlyEarned, type Achievement, type Progress } from './achievements';
import { asRareMounts, sharedFinds, type Found } from './sharedPool';
import { isClassMount } from '../engine/mounts';

export interface Stats {
  timePlayed: number; // seconds in runs (not paused or on menus)
  enemiesDefeated: number;
  runs: number;
  runsCompleted: number; // Chieftain killed
  fastestRun: number; // seconds, 0 = none yet
  deaths: number;
  bossesSlain: number;
  bestLevel: number;
  mostKillsInRun: number;
  longestRun: number; // seconds
  parries: number;
  overpowers: number;
  charges: number;
  crits: number;
  damageDealt: number;
  damageTaken: number;
  kills: Record<string, number>; // by enemy type
  itemsFound: number;
  dodges: number;
  campsCleared: number;
  quests: number; // handed in
  questZones: Record<string, number>; // quests handed in, by the zone they sent you to
  zones: Record<string, number>; // flights to each zone (and hearths home to the city)
  blues: number; // rare items picked up
  discovered?: number; // places discovered (once a visit each: explore.ts)
  explored?: Record<string, number>; // visits to each zone in which every place was found
  bestRift?: number; // the hardest Nether Rift completed, when there were such (till 2026-12-24)
  rares?: Record<string, number>; // rare elites defeated, by name
  rifts?: number; // Nether Rifts completed, then
  dungeons?: number; // dungeons of the Meeting Stone's completed
  rungs?: number; // which numbering of the rifts these are by (RUNGS)
  cleanRift?: number; // the hardest completed without falling, then
  riftZones?: Record<string, number>; cleanZones?: Record<string, number>; // the steps of the road (rifts.ts) beaten, and without falling: what's kept is that they're in it
  chests?: number; // treasure chests opened
  coin?: number; // copper from quests and bodies
  epics?: number; // epic items picked up
  boards?: number; // the board's three quests handed in together
  interrupts?: number; // spells you broke off
  furies?: number; // the fury ring filled
  bigHit?: number; // the most damage in one hit
  atOnce?: number; // the most enemies defeated within AT_ONCE seconds
  streak?: number; bestStreak?: number; // enemies defeated since you last fell, and the most
  classes?: Record<string, number>; // the highest level reached as each class (the account's only)
  had?: Found; // the companions and mounts found by any character, as the account's shared achievements last saw them
  earned: Record<string, number>; // achievements earned: when (ms since 1970); the account's: those shared by every character
}

const KEY = 'laststand-stats';
/** The rifts' numbering: 2 since 2026-12-24, when what was Rift 10 became Rift 1 (the first nine the Meeting Stone's dungeons now); 3 since later that day, when they went and what was counted as rifts joined the dungeons. */
const RUNGS = 3;
export const emptyStats = (): Stats => ({ timePlayed: 0, enemiesDefeated: 0, runs: 0, runsCompleted: 0, fastestRun: 0, deaths: 0, bossesSlain: 0, bestLevel: 1, mostKillsInRun: 0,
  longestRun: 0, parries: 0, overpowers: 0, charges: 0, crits: 0, damageDealt: 0, damageTaken: 0, kills: {}, itemsFound: 0,
  dodges: 0, campsCleared: 0, quests: 0, questZones: {}, zones: {}, blues: 0, earned: {}, rungs: RUNGS });

/** Saved stats as they stand now (call it before they're filled in from emptyStats): bests by the rifts' old numbers brought to the new; the red canyons' code name was `savanna` till 2026-12-15 (now `canyons`), so its
 *  flights, quests handed in and achievement move to the new key. */
export function migrateStats<T extends Partial<Stats>>(s: T): T {
  const was = 'savanna', now = 'canyons';
  for (const m of ['zones', 'questZones'] as const) {
    const o = s[m];
    if (o && was in o) { o[now] = (o[now] ?? 0) + o[was]; delete o[was]; }
  }
  if ((s.rungs ?? 1) < 2) {
    const now = (n: number) => Math.max(0, n - 9);
    for (const k of ['bestRift', 'cleanRift'] as const) if (s[k]) s[k] = now(s[k]!);
    for (const m of ['riftZones', 'cleanZones'] as const) if (s[m]) s[m] = Object.fromEntries(Object.entries(s[m]!).map(([k, v]) => [k, now(v)]));
  }
  if (s.rungs !== RUNGS) { if (s.rifts) s.dungeons = (s.dungeons ?? 0) + s.rifts; s.rungs = RUNGS; } // (all dungeons now)
  const e = s.earned;
  if (e && `zonequests-${was}` in e) { e[`zonequests-${now}`] ??= e[`zonequests-${was}`]; delete e[`zonequests-${was}`]; }
  return s;
}

export function loadStats(): Stats {
  try { return { ...emptyStats(), ...migrateStats(JSON.parse(localStorage.getItem(KEY) ?? '{}') as Partial<Stats>) }; } catch { return emptyStats(); }
}

/** Account-wide stats (`laststand-account`): every character's there is (the one in play and the roster's), rolled up as
 *  the game opens, so one deleted no longer counts (Steve 2026-12-26). Only two things are the account's own: the time
 *  played, deleted characters' too, and when the shared achievements were earned. */
export const ACCOUNT_KEY = 'laststand-account';
/** One set of stats added into another: counts summed, bests kept. */
export function rollUp(into: Stats, s: Partial<Stats>) {
  const sums = ['timePlayed', 'enemiesDefeated', 'runs', 'runsCompleted', 'deaths', 'bossesSlain', 'parries', 'overpowers', 'charges', 'crits', 'damageDealt', 'damageTaken', 'itemsFound', 'dodges', 'campsCleared', 'quests', 'blues'] as const;
  for (const k of sums) into[k] += s[k] ?? 0;
  if (s.discovered) into.discovered = (into.discovered ?? 0) + s.discovered;
  for (const [k, v] of Object.entries(s.explored ?? {})) (into.explored ??= {})[k] = (into.explored[k] ?? 0) + v;
  into.bestLevel = Math.max(into.bestLevel, s.bestLevel ?? 1);
  into.mostKillsInRun = Math.max(into.mostKillsInRun, s.mostKillsInRun ?? 0);
  into.longestRun = Math.max(into.longestRun, s.longestRun ?? 0);
  for (const k of ['rifts', 'dungeons', 'chests', 'coin', 'epics', 'boards', 'interrupts', 'furies'] as const) if (s[k]) into[k] = (into[k] ?? 0) + s[k]!;
  for (const k of ['bestRift', 'cleanRift', 'bigHit', 'atOnce', 'bestStreak'] as const) if (s[k]) into[k] = Math.max(into[k] ?? 0, s[k]!);
  for (const [k, v] of Object.entries(s.rares ?? {})) (into.rares ??= {})[k] = (into.rares[k] ?? 0) + v;
  for (const m of ['riftZones', 'cleanZones'] as const) for (const [k, v] of Object.entries(s[m] ?? {})) (into[m] ??= {})[k] = Math.max(into[m]![k] ?? 0, v);
  if (s.fastestRun) into.fastestRun = into.fastestRun ? Math.min(into.fastestRun, s.fastestRun) : s.fastestRun;
  for (const m of ['kills', 'questZones', 'zones'] as const) for (const [k, v] of Object.entries(s[m] ?? {})) into[m][k] = (into[m][k] ?? 0) + v;
  return into;
}
const keptAccount = (): Partial<Stats> | null => { try { const kept = localStorage.getItem(ACCOUNT_KEY); return kept ? migrateStats(JSON.parse(kept) as Partial<Stats>) : null; } catch { return null; } };
function loadAccount(): Stats {
  try {
    const a = rollUp(emptyStats(), loadStats());
    const roster = JSON.parse(localStorage.getItem('laststand-roster') ?? 'null') as { chars?: Record<string, { stats: string | null }> } | null;
    for (const c of Object.values(roster?.chars ?? {})) if (c.stats) rollUp(a, migrateStats(JSON.parse(c.stats) as Partial<Stats>));
    a.timePlayed = Math.max(a.timePlayed, was?.timePlayed ?? 0); a.earned = { ...was?.earned };
    if (!was) localStorage.setItem(ACCOUNT_KEY, JSON.stringify(a));
    return a;
  } catch { return { ...emptyStats(), ...was }; }
}

let stats = loadStats();
/** The account as it was last saved: with any character deleted since. */
const was = keptAccount();
let account = loadAccount();
let dirty = false;
export const getStats = () => stats;
export const getAccountStats = () => account;
/** Both: the character's and the account's (every change goes to both). */
const both = () => [stats, account];

let frozen = false;
/** Stop saving (another save is about to be loaded in its place). */
export const freezeStats = () => { frozen = true; };

export function saveStats() {
  if (!dirty || frozen) return;
  try { localStorage.setItem(KEY, JSON.stringify(stats)); localStorage.setItem(ACCOUNT_KEY, JSON.stringify(account)); dirty = false; markSaved(); } catch { /* storage unavailable */ }
}

/** How close together (s) kills count as at once. */
const AT_ONCE = 2;
let lately: number[] = []; // (the ticks of the last few kills)

/** Record what a tick's events say about the run. */
export function track(events: GameEvent[], s: State) {
  for (const e of events) {
    if (e.type === 'kill') lately = [...lately.filter(t => t <= s.tick && s.tick - t < AT_ONCE * 60), s.tick];
    for (const st of both()) switch (e.type) {
      case 'kill': {
        st.enemiesDefeated++;
        st.streak = (st.streak ?? 0) + 1; st.bestStreak = Math.max(st.bestStreak ?? 0, st.streak);
        st.atOnce = Math.max(st.atOnce ?? 0, lately.length);
        const who = s.enemies.find(x => x.id === e.id), type = who?.type ?? 'unknown';
        st.kills[type] = (st.kills[type] ?? 0) + 1;
        if (who?.rare) (st.rares ??= {})[who.rare] = (st.rares[who.rare] ?? 0) + 1;
        break;
      }
      case 'hit': st.damageDealt += e.damage; if (e.crit) st.crits++; st.bigHit = Math.max(st.bigHit ?? 0, Math.round(e.damage)); break;
      case 'hurt': st.damageTaken += e.damage; break;
      case 'blocked': st.damageTaken += e.damage; break;
      case 'parry': st.parries++; break;
      case 'overpower': st.overpowers++; break;
      case 'charge': st.charges++; break;
      case 'bossDown': st.bossesSlain++; break;
      case 'riftClear':
        st.dungeons = (st.dungeons ?? 0) + 1; (st.riftZones ??= {})[e.id] = 1;
        if (e.clean) { st.cleanZones ??= {}; st.cleanZones[e.id] = 1; st.cleanZones[e.zone] = 1; } // (its harder time counts for the place)
        break;
      case 'die': st.streak = 0; break;
      case 'chest': st.chests = (st.chests ?? 0) + 1; break;
      case 'coin': st.coin = (st.coin ?? 0) + e.amount; break;
      case 'bountiesDone': st.boards = (st.boards ?? 0) + 1; break;
      case 'interrupted': if (!e.by) continue; st.interrupts = (st.interrupts ?? 0) + 1; break;
      case 'furyReady': st.furies = (st.furies ?? 0) + 1; break;
      case 'levelUp': st.bestLevel = Math.max(st.bestLevel, e.level); break;
      case 'pickup': st.itemsFound++; if (e.item.rarity === 'blue') st.blues++; if (e.item.rarity === 'epic') st.epics = (st.epics ?? 0) + 1; break;
      case 'dodge': st.dodges++; break;
      case 'campCleared': st.campsCleared++; break;
      case 'questDone': {
        st.quests++; if (e.coin) st.coin = (st.coin ?? 0) + e.coin;
        const where = e.where ?? s.givers[e.giver]?.where;
        if (where) st.questZones[where] = (st.questZones[where] ?? 0) + 1;
        break;
      }
      case 'flew': st.zones[e.to] = (st.zones[e.to] ?? 0) + 1; break;
      case 'discover': st.discovered = (st.discovered ?? 0) + 1; break;
      case 'explored': st.explored = { ...st.explored, [e.zone]: (st.explored?.[e.zone] ?? 0) + 1 }; break;
      default: continue;
    }
    dirty = true;
  }
}

/** What the achievements are read from, for the character in play. */
export type Has = Pick<Progress, 'worn' | 'bags' | 'rides' | 'swiftRides' | 'looks' | 'pets' | 'mounts' | 'cls'> & { recent?: Pick<Recent, 'reps'>; race?: string };
export const progress = (level: number, p: Has): Progress => ({ stats, account, level, worn: p.worn, bags: p.bags, rides: p.rides, swiftRides: p.swiftRides, looks: p.looks, pets: p.pets, mounts: p.mounts, cls: p.cls, side: homeSide(p.race), reps: p.recent?.reps });
/** Every achievement the character in play has: its own, and those every character shares. */
export const allEarned = (): Record<string, number> => ({ ...account.earned, ...stats.earned });

/** The highest level reached as a class, by any character. */
export function noteClass(cls: string, level: number) {
  if ((account.classes?.[cls] ?? 0) >= level) return;
  (account.classes ??= {})[cls] = level; dirty = true;
}

/** As the game opens, once every character's class is noted: the shared achievements that only characters since deleted had
 *  made good are the account's no more. (One that asks for all of something stays if its list has only grown since.) */
export function dropUnearned() {
  const now = sharedFinds(), of = (a: Partial<Stats>, had: Found): Progress => ({ stats: account, account: { ...emptyStats(), ...a }, level: 1, worn: {}, pets: had.pets, mounts: had.mounts } as Progress);
  const before = of(was ?? account, was?.had ?? now), after = of(account, now);
  for (const a of ACHIEVEMENTS) if (a.shared && account.earned[a.id] && a.have(after) < a.goal && (!a.parts || a.have(after) < a.have(before))) { delete account.earned[a.id]; dirty = true; }
  account.had = now;
}

/** Mark the achievements whose goals are now reached as earned (now), and say which. */
export function checkAchievements(level: number, p: Has): Achievement[] {
  if (p.cls) noteClass(p.cls, level);
  const had = account.had ??= { pets: [], mounts: [] };
  for (const id of p.pets ?? []) if (!had.pets.includes(id)) had.pets.push(id);
  for (const id of asRareMounts(p.mounts)) if (!had.mounts.includes(id) && !isClassMount(p.cls, id)) had.mounts.push(id);
  const fresh = newlyEarned(progress(level, p)), now = Date.now();
  for (const a of fresh) (a.shared ? account : stats).earned[a.id] = now;
  if (fresh.length) dirty = true;
  return fresh;
}

export function trackTime(seconds: number) { for (const st of both()) st.timePlayed += seconds; dirty = true; }
export function trackRunStart() { for (const st of both()) st.runs++; dirty = true; saveStats(); }
export function trackRunEnd(s: State, seconds: number, died: boolean, completed = false) {
  for (const st of both()) {
    if (died) st.deaths++;
    if (completed) { st.runsCompleted++; st.fastestRun = st.fastestRun ? Math.min(st.fastestRun, seconds) : seconds; }
    st.mostKillsInRun = Math.max(st.mostKillsInRun, s.kills);
    st.longestRun = Math.max(st.longestRun, seconds);
  }
  dirty = true; saveStats();
}

/** You fell (the run goes on: a ghost runs back to its corpse). */
export function trackDeath() {
  for (const st of both()) st.deaths++;
  dirty = true; saveStats();
}
