import { ABILITIES, type AbilityId, type PetFamily, type Weapon } from '../engine/tuning';
import { asset } from './asset';
// The button cluster, Diablo Immortal style: Charge big in the bottom-right corner, the other abilities in an arc
// round it, and the fighting-style button. (Auto attack has no button: it starts by itself.)

/** What each button is called. */
export const NAMES = Object.fromEntries(Object.entries(ABILITIES).map(([k, a]) => [k, a.name])) as Record<AbilityId, string>;
/** Each move's colours, light and dark: what it does in the world is drawn in the first (skillFx.ts), and so is its button's glow. */
export const ARCHER_GLYPH: Partial<Record<AbilityId, [string, string]>> = {
  arcane: ['#7a4ad8', '#201040'], concussive: ['#c86a2a', '#3a1608'], multishot: ['#3aa86a', '#0c2a18'], sting: ['#6aa82a', '#16280a'],
  mark: ['#d8a02a', '#3a2606'], pet: ['#c8843a', '#2e1a08'], trap: ['#6ad8f0', '#0a2a3a'], pierce: ['#2a8ad8', '#0a2040'], rapidfire: ['#e0d040', '#3a3008'], killshot: ['#d83a3a', '#3a0a0a'],
  // The Mage's: fire orange and red, frost icy blue, arcane violet
  fireblast: ['#ff8a2a', '#4a1404'], frostbolt: ['#7ad0ff', '#0a2448'], missiles: ['#c07aff', '#2a0a4a'], ignite: ['#ff5a1a', '#3a0a02'],
  weakness: ['#d070ff', '#2a0640'], wandspec: ['#b08aff', '#1e0e40'], nova: ['#a8ecff', '#0a3048'], icelance: ['#9ae4ff', '#06284a'], pyroblast: ['#ff4a2a', '#4a0602'],
  // The Rogue's: steel, poison green, blood red, gold
  cheapshot: ['#f0c86a', '#3a2a08'], sinister: ['#d8d8e8', '#20222e'], bladeflurry: ['#e0e070', '#2e2e08'], garrote: ['#a8b8e0', '#141a30'],
  expose: ['#c88a4a', '#2e1806'], riposte: ['#f0e0a0', '#2e2810'], fanofknives: ['#9ad8c0', '#0a2a22'], eviscerate: ['#ff4a4a', '#3a0808'],
  // The Priest's: holy gold and shadow violet
  mindblast: ['#b070ff', '#200a40'], mindflay: ['#8a5ad8', '#1a0a34'], holynova: ['#ffe070', '#3a2a06'], swpain: ['#9a4ae0', '#1a0630'],
  weaving: ['#7a3ac8', '#160628'], pwshield: ['#fff0a0', '#3a3010'], psychicscream: ['#d08aff', '#2a0a44'], smite: ['#ffe890', '#3a2c08'], holyfire: ['#ffa040', '#4a1a04'],
  // The Warlock's: fel green, shadow and hellfire
  shadowbolt: ['#a060ff', '#1e0838'], deathcoil: ['#70d040', '#122a06'], rainoffire: ['#ff7a2a', '#481004'], corruption: ['#8ad040', '#1a2a06'],
  shadowvuln: ['#c050ff', '#280640'], demon: ['#e05a3a', '#3a0a06'], howl: ['#b08ad8', '#1e1030'], shadowburn: ['#d050ff', '#2a0040'], drainsoul: ['#9a7aff', '#140a3a'],
  // The Shaman's: storm, frost, flame and earth
  lightningbolt: ['#7ab0ff', '#0a1a48'], frostshock: ['#8ae4ff', '#06284a'], chainlightning: ['#a0c8ff', '#0e1e48'], flameshock: ['#ff6a1a', '#3a0a02'],
  stormstrike: ['#90b8ff', '#0a1a3a'], searing: ['#ff9a3a', '#3a1404'], earthbind: ['#c8a060', '#2e1e08'], earthshock: ['#b08a50', '#2a1a06'], elemastery: ['#60a0ff', '#081c48'],
  // The Paladin's: holy gold and white
  judgement: ['#ffe080', '#3a2a06'], hammerjustice: ['#f0d070', '#382806'], sealcommand: ['#ffd060', '#3a2404'], consecration: ['#fff0a0', '#3a3008'],
  crusader: ['#f0c060', '#362204'], reckoning: ['#e8e0c0', '#2e2810'], holywrath: ['#fff4b0', '#3a3410'], hammerwrath: ['#ffc040', '#3a1e04'],
  // The Druid's: claws and the wild, Faerie Fire's violet
  claw: ['#e0a060', '#3a1a06'], pounce: ['#d8b070', '#2e2008'], swipe: ['#e08a40', '#3a1404'], rake: ['#e0402a', '#3a0806'],
  faeriefire: ['#e070ff', '#300840'], shred: ['#f0b060', '#3a1e04'], roar: ['#c0a070', '#2a1e0a'], bite: ['#ff5a3a', '#3a0a06'],
  // The Death Knight's: frost, rot and dried blood
  rimestrike: ['#8ad4f0', '#0a2432'], gravegrip: ['#8fae7a', '#141e10'], marrowcleave: ['#d8ccb0', '#2a1614'], blightstrike: ['#9ac840', '#1a2408'], creepingrot: ['#7a9a40', '#161e0a'], thrall: ['#a8b890', '#1a1e18'],
  grimanswer: ['#c8d0dc', '#1c2028'], gravechill: ['#a8e0f0', '#12282e'], reap: ['#d84048', '#2c0a10'], throttle: ['#b89ad8', '#20142c'],
  gravehunger: ['#d04058', '#2c0a14'], defiledground: ['#8a9a38', '#1c2008'], boneward: ['#e8e0c8', '#28241c'], hoarblast: ['#90dcf8', '#0c2836'], runebreaker: ['#60c8f0', '#0c202c'], plaguebolt: ['#a0d048', '#1c280c'], barrowlegion: ['#a8b878', '#1c2014'],
  // The interrupts
  pummel: ['#d8602a', '#3a1004'], kick: ['#c8b070', '#2a2208'], rebuke: ['#f0d070', '#382806'], bash: ['#c07a40', '#2a1404'], scatter: ['#c8a040', '#2e2006'],
  counterspell: ['#9a5aff', '#1c0838'], silence: ['#b070ff', '#1e0838'], spelllock: ['#70d040', '#0e2a06'], windshear: ['#6ab8ff', '#08204a'],
  // The later skills (skills.ts), a line a class; what each does in the world is drawn in the same colour (skillFx.ts)
  whirlwind: ['#e8d8b0', '#2e2b23'], victoryrush: ['#ff9040', '#331c0c'], mortalstrike: ['#ff3a2a', '#330b08'], heroicleap: ['#ffb050', '#332310'], intimidatingshout: ['#d0a060', '#292013'], concussionblow: ['#ffe080', '#332c19'], bladestorm: ['#ff6030', '#331309'],
  aimedshot: ['#ffe070', '#332c16'], explosiveshot: ['#ff8030', '#331909'], killcommand: ['#ff5030', '#331009'], volley: ['#d8c070', '#2b2616'], disengage: ['#70d8ff', '#162b33'], bestialwrath: ['#ff4030', '#330c09'], chimerashot: ['#90e040', '#1c2c0c'],
  coneofcold: ['#90dcff', '#1c2c33'], manashield: ['#a070ff', '#201633'], blizzard: ['#70c8ff', '#162833'], blink: ['#c080ff', '#261933'], flamestrike: ['#ff7020', '#331606'], presence: ['#d090ff', '#291c33'], meteor: ['#ff5a18', '#331204'],
  vanish: ['#8a90b8', '#141624'], instantpoison: ['#a0e040', '#18260a'], ambush: ['#a080e0', '#20192c'], envenom: ['#80d030', '#192909'], gouge: ['#e0b060', '#2c2313'], shadowstep: ['#8050d0', '#191029'], sliceanddice: ['#f0d850', '#302b10'], killingspree: ['#ff4040', '#330c0c'],
  devouringplague: ['#8a50d0', '#1b1029'], flashheal: ['#fff0a0', '#333020'], swdeath: ['#b040f0', '#230c30'], mindsear: ['#9050e8', '#1c102e'], penance: ['#ffe890', '#332e1c'], powerinfusion: ['#f0c0ff', '#302633'], halo: ['#ffe070', '#332c16'],
  immolate: ['#ff6a20', '#331506'], drainlife: ['#70e050', '#162c10'], curseofagony: ['#b050e0', '#23102c'], seedofcorruption: ['#90d040', '#1c290c'], chaosbolt: ['#60f040', '#13300c'], soulfire: ['#ff5020', '#331006'], inferno: ['#60e030', '#132c09'],
  magmatotem: ['#ff7a20', '#331806'], healingstream: ['#50c8f0', '#102830'], lavaburst: ['#ff5a10', '#331203'], windfury: ['#a0e0ff', '#202c33'], thunderstorm: ['#80b0ff', '#192333'], healingwave: ['#60e0a0', '#132c20'], earthquake: ['#c89050', '#281c10'],
  flashoflight: ['#fff0a0', '#333020'], divinestorm: ['#ffe080', '#332c19'], avengersshield: ['#ffd860', '#332b13'], exorcism: ['#fff0b0', '#333023'], crusaderstrike: ['#ffc850', '#332810'], divineshield: ['#fff4b0', '#333023'], avengingwrath: ['#ffd040', '#33290c'],
  mangle: ['#f08a40', '#301b0c'], rip: ['#e03028', '#2c0908'], frenziedregeneration: ['#70d050', '#162910'], thrash: ['#e85030', '#2e1009'], wildcharge: ['#e0c060', '#2c2613'], savageroar: ['#e0a040', '#2c200c'], berserk: ['#ff5028', '#331008'],
};
const ANY: readonly Weapon[] = ['sword', 'axe', 'mace', 'spear', 'dagger', 'fist'], ROGUES: readonly Weapon[] = ['dagger', 'sword', 'axe', 'mace', 'fist'], KNIGHTS: readonly Weapon[] = ['sword', 'axe', 'mace', 'spear']; // (KNIGHTS: the Paladin and the Death Knight)
/** The moves that show the weapon in hand, and the kinds each has a picture for (what its class fights with), the first
 *  shown for any other. The rest have one picture: those that are always a dagger (Ambush, Gouge, Fan of Knives) or a
 *  hammer of Light too, and those whose own in WoW shows no weapon, or always the same (Expose Armor, Obliterate). All painted by `scripts/icons/paint.py`. */
export const WITH_WEAPON: Partial<Record<AbilityId, readonly Weapon[]>> = {
  charge: ANY, heroic: ANY, cleave: ANY, rend: ANY, overpower: ANY, execute: ANY, whirlwind: ANY, victoryrush: ANY, mortalstrike: ANY, bladestorm: ANY, pummel: ANY,
  sinister: ROGUES, bladeflurry: ROGUES, riposte: ROGUES, eviscerate: ROGUES, envenom: ROGUES, sliceanddice: ROGUES, killingspree: ROGUES,
  reckoning: KNIGHTS, divinestorm: KNIGHTS, crusaderstrike: KNIGHTS,
  marrowcleave: KNIGHTS, grimanswer: KNIGHTS, gravehunger: KNIGHTS,
};
export const ABILITY_ICON = (id: AbilityId, weapon?: Weapon) => {
  const kinds = WITH_WEAPON[id];
  return asset(`abilities/${id}${kinds ? `_${weapon && kinds.includes(weapon) ? weapon : kinds[0]}` : ''}.webp`);
};
export const iconFor = (id: AbilityId, weapon?: Weapon) => `<img class="paint" src="${ABILITY_ICON(id, weapon)}" alt="">`;
/** A pet's or demon's portrait. */
export const petIcon = (f: PetFamily) => `<img class="paint" src="${asset(`pets/${f}.webp`)}" alt="">`;

/** One padding round the screen (px, Steve 2026-12-26): everything at its edge lines up to it by what's seen, rims included
 *  (`--pad` in style.css, set from here in main.ts). `floor`: how high what stands over the XP bar starts (the bar's 10 px and a 7 px gap over
 *  the padding; `--floor`). `rim`: the steel rim drawn outside a round button or key. */
const PADDING = 12;
export const EDGE = { pad: PADDING, floor: PADDING + 17, rim: 3 };

/** The cluster sits in the bottom-right corner (300 × 280): Charge big in the corner (dragging it also walks); round
 *  its upper left a fan of 60 px circles (style.css; Steve, 2026-12-17: "let's try them as circles"), centred on 135°
 *  (straight up-left), so it widens evenly both ways as more are learned. The fan hugs Charge (Steve, 2026-12-18: they
 *  "feel very far away"): its rims 10 px off Charge's and 10 px off each other's (`FAN`), and it only reaches out
 *  further if that many buttons would sweep past `FAN.sweep` round it. The style button (52 px) at the far left.
 *  Positions are centres in px from the cluster's bottom-left corner. */
export const CLUSTER = { w: 300, h: 280 };
export const STRIKE = { x: 222, y: 80, size: 104 };
export const SLOT_SIZE = 60;
const at = (r: number, deg: number) => ({ x: Math.round(STRIKE.x + Math.cos(deg * Math.PI / 180) * r), y: Math.round(STRIKE.y + Math.sin(deg * Math.PI / 180) * r) });
/** Overpower and Execute aren't in the cluster: they pop up in a second arc outside it (`procSpots`) only while they can be used. */
export const POPUPS = ['overpower', 'execute', 'pummel'] as const;
export type ArcAbility = AbilityId;
export const ARC_IDS: ArcAbility[] = ['heroic', 'cleave', 'rend', 'thunderclap'];
/** How far a button reaches from its centre: a circle's radius plus its 4 px rim. */
export const REACH = (size: number) => size / 2 + 4;
/** The fan: rims `gap` px off Charge's, `apart` px off each other's, centred on `mid`, sweeping at most `sweep` degrees
 *  (centre to centre) before it moves out to fit. */
export const FAN = { gap: 10, apart: 10, mid: 135, sweep: 140 };
/** How far out (px, centre to centre) and how far apart (degrees) a fan of `n` buttons sits: as close in as fits. */
export const fanShape = (n: number) => {
  const chord = REACH(SLOT_SIZE) * 2 + FAN.apart, near = REACH(STRIKE.size) + REACH(SLOT_SIZE) + FAN.gap;
  const r = n < 2 ? near : Math.max(near, chord / 2 / Math.sin(FAN.sweep / (n - 1) / 2 * Math.PI / 180));
  return { r, step: 2 * Math.asin(chord / 2 / r) * 180 / Math.PI };
};
/** Where the abilities you have sit: a fan centred on `FAN.mid`, in ARC_IDS order (lower left first). */
export const fan = (ids: ArcAbility[]): Partial<Record<ArcAbility, { x: number; y: number }>> => {
  const { r, step } = fanShape(ids.length);
  return Object.fromEntries(ids.map((id, i) => [id, at(r, FAN.mid + ((ids.length - 1) / 2 - i) * step)]));
};
/** The Archer's: Concussive Shot big in the corner (her first move, as Charge is the Knight's), the rest in the fan,
 *  Rapid Fire and Kill Shot popping up. */
export const ARCHER_ARC: ArcAbility[] = ['arcane', 'multishot', 'sting', 'trap'];
export const ARCHER_POPUPS = ['rapidfire', 'killshot', 'scatter'] as const;
/** The Mage's, the Archer's twins in their places: Frostbolt big, Ice Lance and Pyroblast popping up. */
export const MAGE_ARC: ArcAbility[] = ['fireblast', 'missiles', 'ignite', 'nova'];
export const MAGE_POPUPS = ['icelance', 'pyroblast', 'counterspell'] as const;
/** The Rogue's, the Warrior's twins in their places: Cheap Shot big (Charge's), Riposte and Eviscerate popping up. */
export const ROGUE_ARC: ArcAbility[] = ['sinister', 'bladeflurry', 'garrote', 'fanofknives'];
export const ROGUE_POPUPS = ['riposte', 'eviscerate', 'kick'] as const;
/** All four learned. */
export const SLOTS = fan(ARC_IDS) as Record<ArcAbility, { x: number; y: number }>;
/** The pop-ups: a second arc round the big button, outside the fan (Steve 2026-12-28), `gap` px off its rims and `apart` px
 *  off each other's (`size` across, their gold ring included in `REACH`). `from`: where it starts (degrees), so the first clears his
 *  target's frame on a phone; from there it goes down to the left. What has no room on it stands over it. */
export const PROCS = { size: 46, gap: 8, apart: 6, from: 118.5 };
/** The round buttons in the other corner on a phone, with neither joystick nor arrow keys (style.css: #autorun, #hearth, #bagbtn):
 *  centres in px from the screen's bottom-left corner, above the safe area. */
export const CORNER = { autorun: { x: EDGE.pad + 93, y: EDGE.floor + 30 }, hearth: { x: EDGE.pad + 30, y: EDGE.floor + 30 }, bagbtn: { x: EDGE.pad + 30, y: EDGE.floor + 98 } };
/** The cluster's box from the screen's edges (px; #buttons). */
export const CLUSTER_AT = { right: EDGE.pad - 5, bottom: EDGE.floor - 7 };
/** Where the pop-ups go on a screen this wide, `n` of them, the first the most used: its place is the arc's middle one, then the
 *  one above it, then on down. `others`: the other corner's buttons (from the screen's corner), which they keep clear of; any
 *  with no room on the arc stand over it, between the two frames. Centres in the cluster's px. */
export const procSpots = (width: number, others: readonly { x: number; y: number }[], n = 4) => {
  const own = REACH(PROCS.size), chord = own * 2 + PROCS.apart, left = width - CLUSTER_AT.right - CLUSTER.w;
  const r = fanShape(ARC_IDS.length).r + REACH(SLOT_SIZE) + PROCS.gap + own, step = 2 * Math.asin(chord / 2 / r) * 180 / Math.PI;
  const clear = (p: { x: number; y: number }) => others.every(o => Math.hypot(left + p.x - o.x, CLUSTER_AT.bottom + p.y - o.y) >= own + REACH(52));
  const arc: { x: number; y: number }[] = [];
  for (let i = 0; i < n; i++) { const p = at(r, PROCS.from + i * step); if (left + p.x < own || !clear(p)) break; arc.push(p); }
  const spots = arc.length > 1 ? [arc[1], arc[0], ...arc.slice(2)] : arc, x = Math.round(width / 2 - left);
  // (over the arc's top two, midway across the screen, each on top of the last)
  let y = Math.max(...arc.slice(0, 2).map(p => p.y + Math.sqrt(Math.max(0, chord ** 2 - (p.x - x) ** 2))));
  for (; spots.length < n; y += chord) spots.push({ x, y: Math.ceil(y) });
  return spots;
};
/** His frame and his target's (their bottoms): this many px above the cluster's top button (main.ts places them). */
export const FRAMES_CLEAR = 8;
/** The fighting-style button (shown once you have a second style's weapons and level): tap for the next style. */
export const STYLE_BTN = { x: 30, y: 192, size: 52 };
/** The previous and next target buttons: bare chevrons (no disc), either side of the screen's middle this far out (px,
 *  their centres), over his head (their centres this far above its top), for going round a pack without tapping the
 *  mobs themselves (as WoW's Tab); clear of the cast bar and the pop-ups between them. Their tap areas are 44 px. */
export const TARGET_BTNS = { apart: 100, above: 40, size: 44 };
/** Tablets (Steve, 2026-12-19): a joystick fixed in the bottom-left corner, the bag, Hearthstone and Auto-run in an arc
 *  round its upper right (the bag on top). A screen is a tablet's when its short side is at least `minSide` CSS px
 *  before its zoom (index.html; a phone's is under 450). Centres in px from the screen's bottom-left corner (above the safe area); `ring` is how far
 *  the buttons' centres sit from the joystick's; `travel` how far its knob goes. */
const inCorner = (size: number) => ({ x: EDGE.pad + EDGE.rim + size / 2, y: EDGE.floor + EDGE.rim + size / 2 });
export const PAD = { ...inCorner(124), size: 124, knob: 52, travel: 34, ring: 102, minSide: 600 }; // (in the tablet's zoomed px: index.html)
export const PAD_ARC = { bagbtn: 92, hearth: 46, autorun: 0 } as const;
/** Where each of the arc's buttons sits (its centre). */
/** The same joystick on a phone, if switched on in Settings (Steve's kids, 2026-12-19): smaller, its arc kept clear of
 *  his frame above it and the big button to the right. */
export const PAD_PHONE = { ...inCorner(118), size: 118, knob: 50, travel: 32, ring: 92, minSide: 0 };
export type Pad = typeof PAD;
export const padArc = (pad: Pad = PAD) => Object.fromEntries(Object.entries(PAD_ARC).map(([k, deg]) => [k, { x: Math.round(pad.x + Math.cos(deg * Math.PI / 180) * pad.ring), y: Math.round(pad.y + Math.sin(deg * Math.PI / 180) * pad.ring) }])) as Record<keyof typeof PAD_ARC, { x: number; y: number }>;
/** How much a tablet's page is zoomed (index.html: the screen laid out ÷ this, so everything is bigger). */
export const uiZoom = () => (typeof document === 'undefined' ? 1 : Number(document.documentElement.dataset.ui) || 1);
export const isTablet = (w: number, h: number, zoom = uiZoom()) => Math.min(w, h) * zoom >= PAD.minSide;
/** FlipPad mode (Steve 2026-12-28: "Have it as a setting to toggle on FlipPad mode"; `src/ui/flipPad.ts`): 8BitDo's FlipPad folds real
 *  buttons over the foot of an upright phone, so the whole page stops above it (`--cover`, style.css). It's 70 mm wide, as a phone's
 *  screen is, so how much it hides goes by the screen's width: `cover` of it to start with, set by eye in Settings in `step`s. Never more
 *  than `most` of the height, and nothing with the phone on its side. */
export const FLIP = { cover: 0.86, step: 0.04, min: 0, max: 1.2, most: 0.5 };
export const flipCover = (w: number, h: number, share: number) => (w > h ? 0 : Math.round(Math.min(w * share, h * FLIP.most)));
let covered = 0;
/** Told how much of the screen's foot is hidden (px); how high what's left is: ask this, never `innerHeight`, for where the page ends. */
export const setCovered = (px: number) => { covered = px; };
export const screenH = () => innerHeight - covered;
/** Its moves laid out as the pad's own buttons are (Steve 2026-12-28: "like a +"): X at the top, A (the big one) right, B at the bottom, Y left,
 *  B, X and Y drawn in close round it (Steve 2026-12-28), R1 above A and R2 (whichever pop-up is up) above Y, as they lie on the pad; a second
 *  pop-up, or Loot, goes by Y's foot. The Hearthstone and the bag are where they always are (`CORNER`; Steve 2026-12-28), `pause` above them only while no controller's there. Centres
 *  in px from the screen's bottom-left corner, all drawn smaller on a phone under `wide`; `at`: each from the middle of the + (px), the same
 *  gap between every two that lie side by side, R1's and R2's too (Steve 2026-12-28). */
export const FLIP_PAD = { wide: 393, big: 76, slot: 50, round: 54, pop: 50,
  at: { a: [56, 0], b: [0, -42], x: [0, 42], y: [-38.5, 0], r1: [49.8, 69.7], pops: [[-55.6, 54.4], [-77, -42], [-134, -42]] } };
export const flipSpots = (width: number) => {
  const F = FLIP_PAD, k = Math.min(1, (width - 2 * EDGE.pad) / (F.wide - 2 * EDGE.pad)), low = EDGE.floor + EDGE.rim;
  const mid = { x: width - EDGE.pad - (EDGE.rim + F.big / 2 + F.at.a[0]) * k, y: low + (F.slot / 2 - F.at.b[1]) * k }, by = ([x, y]: number[]) => ({ x: mid.x + x * k, y: mid.y + y * k });
  const { hearth, bagbtn } = CORNER;
  return { k, big: by(F.at.a), slots: [F.at.b, F.at.x, F.at.y, F.at.r1].map(by), pops: F.at.pops.map(by), top: mid.y + (F.at.r1[1] + F.slot / 2 + EDGE.rim) * k,
    hearth, bagbtn, pause: { x: bagbtn.x, y: 2 * bagbtn.y - hearth.y } };
};
/** The arrow keys (Settings → Movement: Arrows, Steve 2026-12-19): an inverted T in the bottom-left corner, `x`, `y` its
 *  bottom-left corner (px, above the safe area), `key` each key's side and `gap` between them; the Hearthstone and
 *  Auto-run sit in its top corners (either side of ↑), the bag over the Hearthstone. Phones' clear the style button and
 *  the cluster's fan to the right. */
export const ARROW_KEYS = { x: EDGE.pad + EDGE.rim, y: EDGE.floor + EDGE.rim, key: 50, gap: 6 };
export const ARROW_KEYS_TABLET = { x: EDGE.pad + EDGE.rim, y: EDGE.floor + EDGE.rim, key: 54, gap: 7 };
export type ArrowPad = typeof ARROW_KEYS;
/** Each key's centre and the arc buttons' (px from the screen's bottom-left corner). */
export const arrowSpots = (a: ArrowPad = ARROW_KEYS) => {
  const c = (i: number) => a.x + a.key / 2 + i * (a.key + a.gap), r = (j: number) => a.y + a.key / 2 + j * (a.key + a.gap);
  return { left: { x: c(0), y: r(0) }, down: { x: c(1), y: r(0) }, right: { x: c(2), y: r(0) }, up: { x: c(1), y: r(1) },
    hearth: { x: c(0), y: r(1) }, autorun: { x: c(2), y: r(1) }, bagbtn: { x: c(0), y: r(2) } };
};
