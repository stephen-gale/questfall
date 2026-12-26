// The Professions screen (Character → Professions; there only once PROFESSIONS.on): what's made for each place on you, gear
// and glyphs to make, the materials you have, and how far each profession has come. Tap a row for its other choices.
import type { Item, ItemKind } from '../engine/loot';
import { CLASS_GEAR, KIND_NAMES } from '../engine/loot';
import { shotOf } from './races';
import {
  GATHERED, MAT_KINDS, PLACES, PLACE_NAMES, PROFESSION_IDS, PROFESSION_NAMES, TIERS, TITLES, covers, epicCost, epicsFor, forge, forgeCost, gatherRank, glyphCost, glyphSlots, kindOf, lineCost, lineFx,
  lineLock, lineOf, linesFor, makeEpic, makeGlyph, makeLine, makerOf, mat, matName, nextTier, noWorks, pay, ranksOf, setGlyph, tierAt, tierOf, titleOf, transmute, type Cost, type Line, type MatId, type MatKind, type Mats, type Place, type Profession, type Tier, type Works,
} from '../engine/professions';
import { COOLS, glyphable, type Effects } from '../engine/talents';
import { MAX_LEVEL, PROFESSIONS, type AbilityId } from '../engine/tuning';
import { sfx } from './audio';
import { money } from './money';
import { saveStore, type Store } from './materials';
import { addItem, bagSize, saveProfile, type Profile } from './profile';

/** What the screen needs of the game round it. */
export interface Desk {
  profile: Profile; store: Store;
  show(html: string, refresh: boolean): void;
  tip(at: HTMLElement, html: string): HTMLElement;
  itemIcon(it: Item, size?: number): string; itemCard(it: Item): string; bagIcon: string;
  abilityIcon(id: AbilityId): string; abilityName(id: AbilityId): string; resource: string;
  /** What's worn, made or carried has changed: the game takes it on. */
  changed(): void;
  close(): void; closeIcon: string;
}

export const craftIcon = (id: string, size = 44) => `<img class="craft" src="./crafts/${id}.webp" width="${size}" height="${size}" alt="" draggable="false">`;
/** Each line's picture. */
const LOOK: Record<string, string> = {
  striking: 'm_blade', spellpower: 'm_blade', fiery: 'm_fire', lifesteal: 'm_drain', crusader: 'm_rally', stone: 'm_stone', oil: 'm_oil', scope: 'm_scope', goggles: 'm_goggles', axe: 'm_quill', storm: 'm_quill', pinnacle: 'm_quill',
  health: 'm_vigour', stats: 'm_stats', kit: 'm_kit', bracer: 'm_vigour', strength: 'm_might', agility: 'm_might', blasting: 'm_might', buckle: 'm_buckle', cobra: 'm_legs', cleft: 'm_legs', runic: 'm_thread', golden: 'm_thread',
  boots: 'm_vigour', swift: 'm_speed', rocket: 'm_rocket', red: 'm_red', redagi: 'm_red', redint: 'm_red', yellow: 'm_yellow', blue: 'm_blue', relentless: 'm_meta', swiftsky: 'm_meta', flask: 'm_flask', flaskint: 'm_flaskint',
  titans: 'm_titans', feast: 'm_feast', nightfin: 'm_soup', bandage: 'm_bandage', philosopher: 'm_philosopher',
};
export const lineLook = (l: Line) => LOOK[l.id];

const n1 = (x: number) => `${+(x * 100).toFixed(1)}`;
/** What a line's does at a tier, in the game's own words. */
export function lineText(l: Line, tier: Tier, resource = 'Mana'): string {
  const { burn, drain, rally, ...fx } = lineFx(l, tier) as Effects, P = PROFESSIONS;
  if (l.id === 'bag') return `+${P.bag * tier} inventory slots`;
  if (l.id === 'philosopher') return `Turns ${P.transmute} of a material into 1 of another`;
  if (burn) return `${n1(P.burn)}% chance to burn for ${n1(burn)}% of the blow`;
  if (drain) return `${n1(P.drain)}% chance to heal ${n1(drain)}% of your health`;
  if (rally) return `Every ${P.rally.every} blows, heal ${n1(P.rally.heal)}% and hit ${n1(rally)}% harder for ${P.rally.blows}`;
  const WORDS: Partial<Record<keyof Effects, string>> = { might: 'damage', vigour: 'health', plating: 'armour', crit: 'crit', critDamage: 'critical damage', haste: 'attack speed', move: 'run speed', regen: 'health regeneration', regenRes: `${resource} regeneration` };
  return (Object.entries(fx) as [keyof Effects, number][]).map(([k, v]) => `+${n1(v)}% ${WORDS[k] ?? k}`).join(', ');
}
/** Where a kind of material comes from besides quests. */
const FROM: Record<MatKind | 'rare', string> = {
  ore: 'Veins, elementals, machines', leather: 'Beasts', cloth: 'Humanoids', herb: 'Herbs, insects, plants', dust: 'Spellcasters, demons, dragonkin, disenchanting', gem: 'Veins', fish: 'Schools of fish, sea creatures', rare: `Rare elites and quest bosses at level ${MAX_LEVEL}`,
};
/** What a cost asks for, each in red if you're short of it. */
export const costLine = (c: Cost, have: Mats, gold: number) => `<span class="cost">${(Object.entries(c.mats) as [MatId, number][]).map(([id, n]) => `<span class="${(have[id] ?? 0) < n ? 'short' : ''}" title="${matName(id)}">${craftIcon(id, 22)}${n}</span>`).join('')}${money(c.coin, gold)}</span>`;
/** Materials as a line: each one's picture and how many. */
export const matsLine = (m: Mats) => (Object.entries(m) as [MatId, number][]).map(([id, n]) => `<span class="mat">${craftIcon(id, 22)}${n} ${matName(id)}</span>`).join('');

type Tab = 'made' | 'gear' | 'glyphs' | 'mats' | 'skills';
const TABS: [Tab, string][] = [['made', 'Upgrades'], ['gear', 'Gear'], ['glyphs', 'Glyphs'], ['mats', 'Materials'], ['skills', 'Skills']];
let tab: Tab = 'made';

/** The line shown for a place: what's on it, or the first there is. */
const lineAt = (p: Profile, w: Works, at: Place): Line | undefined => lineOf(w.on[at] ?? '') ?? linesFor(p.cls).find(l => l.place === at);
/** A line's next tier, if it can be made here and now. */
function ready(p: Profile, s: Store, w: Works, l: Line): Tier | null {
  const t = nextTier(w, l, p.level);
  return t && !lineLock(w, l, t, p.level) && covers(s.mats, p.gold ?? 0, lineCost(l, t)) ? t : null;
}
/** How many places something better can be made for. */
export const readyCount = (p: Profile, s: Store) => { const w = p.works ?? noWorks(); return PLACES.filter(at => { const l = lineAt(p, w, at); return l && ready(p, s, w, l); }).length; };

export function professionsScreen(d: Desk, refresh = false) {
  const p = d.profile, w = p.works ??= noWorks(), gold = p.gold ?? 0, s = d.store, again = () => professionsScreen(d, true);
  if (!refresh) tab = 'made';
  const done = () => { saveStore(s); saveProfile(p); d.changed(); };
  /** Pay for something, if it can be. */
  const buy = (c: Cost) => { if (!covers(s.mats, p.gold ?? 0, c)) return false; pay(s.mats, c); p.gold = (p.gold ?? 0) - c.coin; return true; };
  const enough = (c: Cost) => covers(s.mats, gold, c);
  const rowOf = (key: string, icon: string, title: string, under: string, end = '', cls = '') => `<div class="buyrow prow ${cls}" ${key}><span class="bi">${icon}</span><span class="bt"><b>${title}</b>${under}</span>${end}</div>`;
  const lookOf = (l: Line) => l.id === 'bag' ? d.bagIcon : craftIcon(LOOK[l.id]);

  // What's made: a row a place, with the next to make for it.
  const placeRow = (at: Place) => {
    const l = lineAt(p, w, at);
    if (!l) return '';
    const has = w.made[l.id], next = nextTier(w, l, p.level), lock = next && lineLock(w, l, next, p.level), more = linesFor(p.cls).filter(x => x.place === at).length > 1, t = next ?? has!, cost = next && !lock ? lineCost(l, next) : null;
    return rowOf(`data-place="${at}"`, lookOf(l), l.names[t]!, `<small class="place">${PLACE_NAMES[at]}${more ? ' <i class="caret">▾</i>' : ''}</small><small class="does">${lineText(l, t, d.resource)}${has && next ? ` <i>(now ${lineText(l, has, d.resource).split(' ')[0]})</i>` : ''}</small>${cost ? costLine(cost, s.mats, gold) : lock ? `<small class="lock">${lock}</small>` : ''}`,
      cost ? `<button data-make="${l.id}" ${enough(cost) ? '' : 'disabled'}>Make</button>` : '', lock && !has ? 'dim' : !next ? 'best' : '');
  };
  const made = () => `<button id="makeall" class="alt wide" ${readyCount(p, s) ? '' : 'disabled'}>Make all</button>${PLACES.map(placeRow).join('')}`;

  // Gear: a rare for any slot while levelling, the famous epics at 60.
  const full = p.bag.length >= bagSize(p);
  const kinds = [...new Set(CLASS_GEAR[p.cls].kinds)] as ItemKind[], sample = (k: ItemKind) => kindSample(p, k);
  const gear = () => (full ? '<small class="hint nouse">Your bag is full.</small>' : '') + (p.level < MAX_LEVEL
    ? kinds.map(k => { const c = forgeCost(p.cls, k, p.level), it = sample(k); return it ? rowOf('', d.itemIcon(it, 44), `<span class="blue">${KIND_NAMES[k]}</span>`, `<small>${PROFESSION_NAMES[makerOf(p.cls, k).prof]}</small>${costLine(c, s.mats, gold)}`, `<button data-forge="${k}" ${enough(c) && !full ? '' : 'disabled'}>Make</button>`) : ''; }).join('')
    : epicsFor(p.cls).map(e => { const c = epicCost(p.cls, e), it = makeEpic(p.cls, e, 0); return rowOf(`data-look="${e.id}"`, d.itemIcon(it, 44), `<span class="epic">${e.name}</span>`, `<small>${PROFESSION_NAMES[makerOf(p.cls, e.kind).prof]}</small>${costLine(c, s.mats, gold)}`, `<button data-epic="${e.id}" ${enough(c) && !full ? '' : 'disabled'}>Make</button>`); }).join(''));

  // Glyphs: those set at the top, then every move that can have one.
  const slots = glyphSlots(p.level), glyphs = glyphable(p.cls), glyphText = (id: AbilityId) => COOLS(id) ? `${n1(PROFESSIONS.glyph.cooldown)}% shorter cooldown` : `+${n1(PROFESSIONS.glyph.damage)}% damage`;
  const glyphTab = () => `<div class="gset">${PROFESSIONS.glyphs.map((lvl, n) => { const id = w.set?.[n]; return `<span class="gslot${id ? ' has' : ''}">${id ? d.abilityIcon(id) : n < slots ? '' : `<small>Level ${lvl}</small>`}</span>`; }).join('')}</div>`
    + (slots ? costHead('Each', glyphCost(p.level)) : '') + glyphs.map(id => {
      const own = w.glyphs?.includes(id), on = w.set?.includes(id), c = glyphCost(p.level);
      return rowOf('', d.abilityIcon(id), `Glyph of ${d.abilityName(id)}`, `<small class="does">${glyphText(id)}</small>`, own ? `<button class="${on ? '' : 'alt'}" data-set="${id}">${on ? 'Remove' : 'Use'}</button>` : `<button data-glyph="${id}" ${slots && enough(c) ? '' : 'disabled'}>Make</button>`, on ? 'best' : '');
    }).join('');
  const costHead = (word: string, c: Cost) => `<p class="costhead">${word} ${costLine(c, s.mats, gold)}</p>`;

  // Materials: every one, a row a tier.
  const top = Math.max(tierAt(p.level), ...(Object.keys(s.mats) as MatId[]).map(tierOf));
  const cell = (id: MatId) => `<button class="cell mcell${s.mats[id] ? '' : ' none'}" data-mat="${id}" aria-label="${matName(id)}, ${s.mats[id] ?? 0}">${craftIcon(id)}<b class="stack">${s.mats[id] ?? 0}</b></button>`;
  const mats = () => `<div class="mats">${TIERS.filter(t => t <= top).map(t => MAT_KINDS.map(k => cell(mat(k, t))).join('')).join('')}</div>${p.level >= MAX_LEVEL ? `<div class="mats rares">${(['rare4', 'rare5', 'rare6'] as const).map(cell).join('')}</div>` : ''}`;

  // Each profession's rank: a gatherer's with how far to the next.
  const skills = () => PROFESSION_IDS.map(id => {
    const rank = titleOf(id, w, s.gathered), by = (Object.values(GATHERED) as Profession[]).includes(id), n = s.gathered[id] ?? 0, r = gatherRank(n), to = PROFESSIONS.gather[r];
    return rowOf('', craftIcon(id), PROFESSION_NAMES[id], `<small>${rank < 0 ? 'Not begun' : TITLES[rank]}${by && r ? ` · +${n1(PROFESSIONS.rankYield * r)}% gathered` : ''}</small>${by && to ? `<span class="pbar"><i style="width:${Math.min(100, n / to * 100)}%"></i><b>${n} / ${to}</b></span>` : ''}`, '', rank < 0 ? 'dim' : '');
  }).join('');

  const body = { made, gear, glyphs: glyphTab, mats, skills }[tab]();
  d.show(`<button id="prclose" class="corner right" aria-label="Close">${d.closeIcon}</button><h1>Professions</h1>
    <div class="purse">${money(gold)}</div>
    <div class="tabs shoptabs proftabs">${TABS.map(([k, n]) => `<button class="${k === tab ? 'on' : 'alt'}" data-tab="${k}">${n}</button>`).join('')}</div>
    <div class="plist">${body}</div>
    <button id="back">Back</button>`, refresh);

  const all = (sel: string, fn: (el: HTMLElement) => void) => document.querySelectorAll<HTMLElement>(`#overlay ${sel}`).forEach(el => el.addEventListener('click', ev => { ev.stopPropagation(); fn(el); }));
  const byId = (id: string) => document.getElementById(id)!;
  all('[data-tab]', el => { tab = el.dataset.tab as Tab; sfx.pick(); professionsScreen(d, true); byId('overlay').scrollTop = 0; });
  const make = (l: Line) => { const t = ready(p, s, w, l); if (!t || !buy(lineCost(l, t))) return; makeLine(w, l, t); sfx.learn(); done(); again(); };
  all('[data-make]', el => make(lineOf(el.dataset.make!)!));
  document.getElementById('makeall')?.addEventListener('click', () => {
    for (const at of PLACES) { const l = lineAt(p, w, at); if (!l) continue; for (let t = ready(p, s, w, l); t; t = ready(p, s, w, l)) { buy(lineCost(l, t)); makeLine(w, l, t); } }
    sfx.learn(); done(); again();
  });
  // A place's choices: each kind there is for it, made or to make, and which is on.
  all('[data-place]', el => {
    const at = el.dataset.place as Place, ls = linesFor(p.cls).filter(l => l.place === at);
    if (ls.length < 2 && !ranksOf(ls[0]).some(t => t > (w.made[ls[0].id] ?? 0))) return;
    const box = d.tip(el, `<h3 class="phead">${PLACE_NAMES[at]}</h3>${ls.map(l => {
      const has = w.made[l.id], next = nextTier(w, l, p.level), lock = next && lineLock(w, l, next, p.level), on = w.on[at] === l.id, c = next && !lock ? lineCost(l, next) : null;
      return `<div class="pick${on ? ' on' : ''}"><span class="bi">${lookOf(l)}</span><span class="bt"><b>${l.names[has ?? next!]}</b><small class="does">${lineText(l, has ?? next!, d.resource)}</small>${!has && c ? costLine(c, s.mats, gold) : !has && lock ? `<small class="lock">${lock}</small>` : ''}</span>${on ? '<em>In use</em>' : has ? `<button data-use="${l.id}">Use</button>` : c ? `<button data-first="${l.id}" ${enough(c) ? '' : 'disabled'}>Make</button>` : ''}</div>`;
    }).join('')}`);
    sfx.pick();
    box.querySelectorAll<HTMLElement>('[data-use]').forEach(b => b.addEventListener('click', () => { w.on[at] = b.dataset.use!; sfx.equip(); done(); again(); }));
    box.querySelectorAll<HTMLElement>('[data-first]').forEach(b => b.addEventListener('click', () => make(lineOf(b.dataset.first!)!)));
  });
  /** Made: into the bag (or straight on), its card shown. */
  const give = (it: Item | null, c: Cost) => {
    if (!it || !buy(c)) return;
    addItem(p, it); sfx.epicDrop(); done(); again();
    d.tip(byId('overlay').querySelector<HTMLElement>('.tabs')!, d.itemCard(it));
  };
  all('[data-forge]', el => { const k = el.dataset.forge as ItemKind; give(forge(p.cls, k, p.level, (Math.random() * 2 ** 31) | 0, 0, shotOf(p)), forgeCost(p.cls, k, p.level)); });
  all('[data-epic]', el => { const e = epicsFor(p.cls).find(x => x.id === el.dataset.epic)!; give(makeEpic(p.cls, e, 0), epicCost(p.cls, e)); });
  all('[data-look]', el => { d.tip(el, d.itemCard(makeEpic(p.cls, epicsFor(p.cls).find(x => x.id === el.dataset.look)!, 0))); sfx.pick(); });
  all('[data-glyph]', el => { if (buy(glyphCost(p.level))) { makeGlyph(w, el.dataset.glyph as AbilityId, p.level); sfx.learn(); done(); again(); } });
  all('[data-set]', el => { setGlyph(w, el.dataset.set as AbilityId, p.level); sfx.equip(); done(); again(); });
  all('[data-mat]', el => {
    const id = el.dataset.mat as MatId, k = kindOf(id), t = tierOf(id), can = !!w.made.philosopher && k !== 'rare', others = can ? MAT_KINDS.filter(x => x !== k) : [];
    const box = d.tip(el, `<div class="mathead">${craftIcon(id)}<h3>${matName(id)}</h3></div><p class="what">${FROM[k]}</p>${can ? `<div class="trans"><small>${PROFESSIONS.transmute} for 1</small>${others.map(x => `<button class="cell" data-to="${mat(x, t)}" aria-label="${matName(mat(x, t))}" ${(s.mats[id] ?? 0) < PROFESSIONS.transmute ? 'disabled' : ''}>${craftIcon(mat(x, t))}<b class="stack">${s.mats[mat(x, t)] ?? 0}</b></button>`).join('')}</div>` : ''}`);
    sfx.pick();
    box.querySelectorAll<HTMLElement>('[data-to]').forEach(b => b.addEventListener('click', () => { if (transmute(s.mats, id, b.dataset.to as MatId)) { sfx.coin(); done(); again(); document.querySelector<HTMLElement>(`#overlay [data-mat="${id}"]`)?.click(); } }));
  });
  byId('prclose').addEventListener('click', d.close);
  byId('back').addEventListener('click', d.close);
}

/** A piece of a kind at your level, for its picture (the same each time it's looked at). */
const samples = new Map<string, Item | null>();
function kindSample(p: Profile, k: ItemKind) {
  const key = `${p.cls}:${k}:${p.level}`;
  if (!samples.has(key)) samples.set(key, forge(p.cls, k, p.level, 7, 0, shotOf(p)));
  return samples.get(key)!;
}
