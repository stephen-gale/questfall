// What each place sounds like (Steve 2026-12-24: "ensure everything has coverage and is the best out of the options"):
// its bed of ambience (scripts/build-sfx.py), its music (scripts/build-music.py), what's underfoot, and the odd sound off
// in the distance. A zone goes by its look, a dungeon or raid by who built its halls, and PLACES says where one differs:
// before, a dungeon went by its look alone, so the Scarlet halls, Gnomeregan and Naxxramas had a thunderstorm indoors.
import { CAPITAL_LOOK, isCapital, MAPS, type HallStyle } from '../engine/maps';
import type { DungeonKind, Scene } from '../engine/world';

/** What's underfoot: the footsteps for each kind of ground (STEPS in audio.ts). */
export type Ground = 'town' | 'forest' | 'cave' | 'crypt' | 'swamp' | 'desert' | 'snow' | 'peaks' | 'haunted' | 'plains' | 'jungle' | 'cove' | 'canyons' | 'moonwood' | 'crater' | 'plague' | 'hinterlands' | 'barrens' | 'felwood';
/** The beds (amb_<bed>.ogg). */
export type Bed = 'forest' | 'moonwood' | 'haunted' | 'swamp' | 'jungle' | 'crater' | 'desert' | 'snow' | 'peaks' | 'cove' | 'canyons' | 'fields' | 'highlands'
  | 'savanna' | 'plague' | 'felwood' | 'nether' | 'cave' | 'crypt' | 'scarlet' | 'scourge' | 'gaol' | 'keep' | 'blackrock' | 'tinker' | 'titan' | 'elven' | 'sunk' | 'hive';
/** The music, and how many pieces of each (music_<key>.ogg, then music_<key>_2.ogg and so on). */
export const TRACKS = {
  town: 2, plains: 3, forest: 3, moonwood: 3, cave: 2, crypt: 2, haunted: 3, swamp: 2, desert: 2, snow: 3, peaks: 2, jungle: 2, cove: 2, canyons: 2,
  hinterlands: 2, felwood: 2, crater: 3, plague: 2, barrens: 2, nether: 2, scarlet: 2, scourge: 2, blackrock: 2, titan: 2, elven: 2, sunk: 2, tinker: 2, keep: 2,
} as const;
export type Music = keyof typeof TRACKS;
/** A sound heard now and then, far off: its cue, how loud, and how many seconds between (from, to). */
export type Far = { cue: string; vol: number; every: [number, number] };
const FAR = {
  thunder: { cue: 'a_thunder', vol: 0.3, every: [25, 65] }, drip: { cue: 'a_drip', vol: 0.22, every: [5, 16] }, chains: { cue: 'a_chains', vol: 0.16, every: [35, 90] },
  stones: { cue: 'a_stones', vol: 0.3, every: [30, 80] }, groan: { cue: 'a_groan', vol: 0.16, every: [40, 100] }, steam: { cue: 'a_steam', vol: 0.2, every: [15, 45] },
  whisper: { cue: 'a_whisper', vol: 0.14, every: [40, 100] }, chime: { cue: 'a_chime', vol: 0.12, every: [40, 100] }, toll: { cue: 'a_bells', vol: 0.14, every: [90, 200] },
} satisfies Record<string, Far>;

export type Scape = { bed: Bed; music: Music; step: Ground; far?: Far[]; /** Hears only what's below `lp` Hz of its bed. */ lp?: number; /** Footsteps ring. */ echo?: boolean };

/** The zones, by their look. */
const LOOK: Record<DungeonKind | 'town', Scape> = {
  // (The city hears only the forest's wind, no birds: Steve, 2026-12-17, "The birdsong in the first zone is annoying".)
  town: { bed: 'forest', music: 'town', step: 'town', lp: 600 },
  plains: { bed: 'fields', music: 'plains', step: 'plains' }, forest: { bed: 'forest', music: 'forest', step: 'forest' }, moonwood: { bed: 'moonwood', music: 'moonwood', step: 'moonwood' },
  cave: { bed: 'cave', music: 'cave', step: 'cave', far: [FAR.drip, FAR.stones], echo: true }, crypt: { bed: 'crypt', music: 'crypt', step: 'crypt', far: [FAR.whisper], echo: true },
  haunted: { bed: 'haunted', music: 'haunted', step: 'haunted', far: [FAR.thunder] }, swamp: { bed: 'swamp', music: 'swamp', step: 'swamp' }, desert: { bed: 'desert', music: 'desert', step: 'desert' },
  snow: { bed: 'snow', music: 'snow', step: 'snow' }, peaks: { bed: 'peaks', music: 'peaks', step: 'peaks', far: [FAR.stones] }, jungle: { bed: 'jungle', music: 'jungle', step: 'jungle' },
  cove: { bed: 'cove', music: 'cove', step: 'cove' }, canyons: { bed: 'canyons', music: 'canyons', step: 'canyons' }, crater: { bed: 'crater', music: 'crater', step: 'crater' },
  plague: { bed: 'plague', music: 'plague', step: 'plague' }, hinterlands: { bed: 'highlands', music: 'hinterlands', step: 'hinterlands' }, barrens: { bed: 'savanna', music: 'barrens', step: 'barrens' },
  felwood: { bed: 'felwood', music: 'felwood', step: 'felwood' },
};
/** The built halls, by who built them. */
const HALL: Record<HallStyle, Scape> = {
  keep: { bed: 'keep', music: 'keep', step: 'crypt', echo: true }, gaol: { bed: 'gaol', music: 'crypt', step: 'crypt', far: [FAR.drip, FAR.chains], echo: true },
  tinker: { bed: 'tinker', music: 'tinker', step: 'crypt', far: [FAR.steam, FAR.groan], echo: true }, scarlet: { bed: 'scarlet', music: 'scarlet', step: 'crypt', far: [FAR.toll], echo: true },
  temple: { bed: 'cave', music: 'crater', step: 'crypt', far: [FAR.drip, FAR.stones], echo: true }, blackrock: { bed: 'blackrock', music: 'blackrock', step: 'crypt', far: [FAR.stones, FAR.chains], echo: true },
  titan: { bed: 'titan', music: 'titan', step: 'crypt', far: [FAR.stones], echo: true }, elven: { bed: 'elven', music: 'elven', step: 'crypt', far: [FAR.chime], echo: true },
  scourge: { bed: 'scourge', music: 'scourge', step: 'crypt', far: [FAR.whisper, FAR.chains], echo: true }, sunk: { bed: 'sunk', music: 'sunk', step: 'crypt', far: [FAR.drip, FAR.groan], echo: true },
};
/** The zones, dungeons and raids that differ from their look or halls. */
const PLACES: Partial<Record<Scene, Partial<Scape>>> = {
  // The capitals. (Stormwind hears only the wind, no birds: Steve, 2026-12-17, "The birdsong in the first zone is annoying".)
  kingsreach: { bed: 'forest', music: 'town', step: 'town', lp: 600 },
  ironforge: { bed: 'blackrock', music: 'keep', step: 'crypt', far: [FAR.stones, FAR.steam], echo: true }, darnassus: { bed: 'moonwood', music: 'moonwood', step: 'town', far: [FAR.chime] }, exodar: { bed: 'elven', music: 'nether', step: 'crypt', far: [FAR.chime], echo: true },
  thunderbluff: { bed: 'highlands', music: 'hinterlands', step: 'plains' }, undercity: { bed: 'gaol', music: 'crypt', step: 'crypt', far: [FAR.drip, FAR.whisper], echo: true }, silvermoon: { bed: 'elven', music: 'elven', step: 'town', far: [FAR.chime] },
  shattrath: { bed: 'highlands', music: 'nether', step: 'town' }, dalaran: { bed: 'highlands', music: 'elven', step: 'town', far: [FAR.chime] },
  // The old world.
  tirisfal: { bed: 'felwood', far: [FAR.whisper] }, silverpine: { far: undefined }, deadwind: { bed: 'plague', far: [FAR.whisper] }, epl: { far: [FAR.whisper] },
  desolace: { bed: 'savanna', music: 'barrens' }, durotar: { bed: 'savanna', music: 'barrens' }, mulgore: { music: 'hinterlands' }, blastedlands: { music: 'nether' },
  scarletgraveyard: { bed: 'plague', music: 'scarlet', far: [FAR.toll] }, stratholmeliving: { bed: 'plague', music: 'scarlet', step: 'crypt', far: [FAR.toll] }, stratholmedead: { bed: 'plague', music: 'scourge', step: 'crypt', far: [FAR.whisper] },
  wailingcaverns: { bed: 'cave', far: [FAR.drip], echo: true }, maraudon: { bed: 'cave', music: 'cave', far: [FAR.drip, FAR.chime], echo: true }, blackfathom: { far: [FAR.drip] }, razorfendowns: { music: 'scourge', far: [FAR.whisper] },
  ragefire: { bed: 'blackrock', music: 'blackrock', far: [FAR.stones], echo: true }, moltencore: { bed: 'blackrock', music: 'blackrock', far: [FAR.stones], echo: true }, onyxiaslair: { bed: 'blackrock', far: [FAR.stones], echo: true },
  diremaulnorth: { bed: 'highlands', echo: false }, diremauleast: { bed: 'felwood', echo: false }, diremaulwest: { echo: false }, zulgurub: { music: 'crater' },
  ahnruins: { far: [FAR.stones] }, ahntemple: { bed: 'hive', music: 'cave', step: 'cave', far: [FAR.whisper, FAR.stones], echo: true }, karazhan: { bed: 'keep', music: 'keep', far: [FAR.whisper, FAR.chime] },
  eversong: { bed: 'highlands', music: 'elven', far: [FAR.chime] }, ghostlands: { bed: 'felwood', music: 'haunted', far: [FAR.whisper] }, azuremyst: { bed: 'moonwood', music: 'moonwood', far: [FAR.chime] }, bloodmyst: { bed: 'felwood', music: 'nether', far: [FAR.chime] },
  enclave: { bed: 'plague', music: 'scarlet', far: [FAR.toll, FAR.whisper] },
  // Outland: its broken lands under the Nether, and what's built in them.
  hellfire: { bed: 'nether', music: 'nether' }, bladesedge: { bed: 'canyons', music: 'nether' }, netherstorm: { bed: 'nether', music: 'nether', far: [FAR.chime] }, shadowmoon: { music: 'nether' }, terokkar: { bed: 'felwood' },
  slavepens: { bed: 'sunk', music: 'sunk', far: [FAR.drip], echo: true }, underbog: { bed: 'sunk', far: [FAR.drip], echo: true }, steamvault: { far: [FAR.steam, FAR.drip] }, zulaman: { bed: 'jungle', music: 'jungle' },
  ramparts: { bed: 'nether', echo: false }, bloodfurnace: { music: 'blackrock', far: [FAR.steam, FAR.chains] },
  auchenai: { bed: 'crypt', music: 'crypt', far: [FAR.whisper] }, sethekk: { bed: 'crypt', music: 'haunted', far: [FAR.whisper] }, manatombs: { bed: 'crypt', music: 'nether', far: [FAR.chime] },
  mechanar: { music: 'nether' }, botanica: { music: 'nether' }, arcatraz: { music: 'nether' }, tempestkeep: { music: 'nether' }, magisters: { bed: 'elven', music: 'elven', far: [FAR.chime] }, sunwell: { bed: 'elven', music: 'elven', far: [FAR.chime], echo: false },
  gruulslair: { bed: 'cave', music: 'peaks', step: 'cave', far: [FAR.stones] }, magtheridonslair: { bed: 'crypt', music: 'blackrock', far: [FAR.chains] }, blacktemple: { bed: 'crypt', music: 'nether', far: [FAR.whisper, FAR.chains] },
  // Northrend.
  borean: { bed: 'highlands', music: 'snow' }, stormpeaks: { far: [FAR.thunder] }, crystalsong: { bed: 'elven', music: 'elven', far: [FAR.chime] }, icecrown: { music: 'scourge' },
  nexus: { bed: 'titan', music: 'elven', far: [FAR.chime], echo: true }, oculus: { bed: 'nether', echo: false }, eyeofeternity: { bed: 'nether', music: 'elven', far: [FAR.chime], echo: false },
  azjolnerub: { bed: 'hive', music: 'cave', far: [FAR.whisper, FAR.stones] }, ahnkahet: { bed: 'hive', music: 'scourge', far: [FAR.whisper, FAR.drip] }, violethold: { music: 'elven', far: [FAR.chains, FAR.chime] },
  culling: { bed: 'plague', music: 'plague', step: 'crypt' }, hallsoflightning: { far: [FAR.stones, FAR.thunder] }, archavon: { bed: 'titan', music: 'titan', far: [FAR.stones] },
  pitofsaron: { music: 'scourge', far: [FAR.chains] }, trialchampion: { bed: 'snow', music: 'keep', step: 'desert', far: undefined, echo: false }, trialcrusader: { bed: 'keep', music: 'keep', step: 'desert', far: undefined }, obsidiansanctum: { bed: 'blackrock', far: [FAR.stones], echo: true },
};

const made = new Map<Scene, Scape>();
/** What a zone sounds like, or a cave or crypt you've walked into in it (`place`: State.place). */
export function scapeOf(k: Scene, place: string | null = null): Scape {
  if (isCapital(k)) { let s = made.get(k); if (!s) made.set(k, s = { ...LOOK[CAPITAL_LOOK[k]], ...PLACES[k] }); return s; }
  if (k !== 'town' && !MAPS[k].dungeon && (place === 'cave' || place === 'crypt')) return LOOK[place];
  let s = made.get(k);
  if (!s) { const m = k === 'town' ? null : MAPS[k]; made.set(k, s = { ...(m?.hall ? HALL[m.hall] : LOOK[m ? m.look : 'town']), ...PLACES[k] }); }
  return s;
}
/** What's underfoot there: a settlement's cobbles, or the ground of the area you're in (a zone's others: State.place), or its own. */
export function stepOf(k: Scene, place: string | null): Ground {
  if (isCapital(k)) return scapeOf(k).step;
  if (place === 'town' && !(k !== 'town' && MAPS[k].dungeon)) return 'town';
  return scapeOf(k, place).step;
}
