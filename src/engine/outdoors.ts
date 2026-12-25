// Where you're under the open sky, and so may ride (Steve, 2026-12-25: "Mounts should only be usable outside. Dungeons can
// have outside elements so it should work in those parts"). Every zone and city is; a dungeon or raid is as OPEN_AIR
// (maps/index.ts) has it, but for the places named here, which are the other way: roofed halls in an open one, courtyards,
// terraces and rooftops in a roofed one, each as it is in WoW. A spot goes by the named place it's nearest.
//
// Pure: no DOM, no randomness.
import { isRift, OPEN_AIR, type ZoneId } from './maps';
import type { Vec } from './types';
import { zone, zoneKind } from './world';

export const UNLIKE_THE_REST: Partial<Record<ZoneId, string[]>> = {
  // ---- open, but for these roofed places ----
  scarletgraveyard: ["The Pilgrims' Corridor", 'The Chamber of Atonement', "The Honor's Tomb"],
  razorfendowns: ["The Caller's Chamber", "Plaguemaw's Hall", 'The Hog Barrow', 'The Webbed Barrow'],
  diremauleast: ["Pusillin's Run", 'The Warpwood Quarter', "Hydrospawn's Hall"],
  diremaulwest: ["The Athenaeum of Eldre'Thalas", 'The North Gallery', 'The South Gallery', "The Prison of Immol'thor", 'The Hall of Whispers'],
  diremaulnorth: ['The Halls of Gordok', "Captain Kromcrush's Hall", 'The Sealed Archive'],
  stratholmeliving: ['The Hall of Lights', 'The Hall of the High Command', 'The Crimson Throne Way', "Balnazzar's Chamber"],
  stratholmedead: ["Rivendare's Hall"],
  trialchampion: ["The Monks' Hall", "The Squires' Hall"],
  pitofsaron: ['The Icicle Tunnel'],
  oldhillsbrad: ["Keeper's Cave"],
  zulaman: ["Halazzi's Hall", "The Hex Lord's Hall"],
  sunwell: ["Witch's Sanctum", 'Shrine of the Eclipse', 'Shadowsword Gallery', 'The Last Door', 'The Sanguine Chamber'],
  // ---- roofed, but for these open ones ----
  shadowfang: ['The Courtyard', 'The Battlements'],
  scarletlibrary: ["The Huntsman's Cloister", 'The Reading Cloister', 'The Kennel Yard', "Houndmaster's Rest"],
  scarletcathedral: ['The Chapel Gardens', 'The Fountain Court'],
  utgardekeep: ["Tyr's Terrace", "Ingvar's Rest"],
  utgardepinnacle: ['The Ruined Court', "The Eagle's Eye", "The Raven's Watch"],
  draktharon: ['The Raptor Pens', 'The Overlook', "The Riders' Balcony", "The Prophet's Dais"],
  hallsofreflection: ['The First Ice Wall', 'The Second Ice Wall', 'The Third Ice Wall', 'The Narrow Way', 'The Last Climb', 'The Broken Ledge'],
  magisters: ['The Observing Balcony', 'The Sunblade Court', 'Observation Grounds', "Delrissa's Garden", "The Tormentors' Lawn"],
  karazhan: ['The Broken Stair Balcony', "The Master's Terrace"],
  blacktemple: ['The Training Grounds', 'The Dragonmaw Pens', 'Temple Summit'],
  blackwinglair: ["Nefarian's Terrace"],
  ahntemple: ["Skeram's Temple"],
  ulduar: ["The Expedition's Base Camp", 'The Iron Concourse', 'The Broken Towers', 'The Formation Ground', "Razorscale's Aerie", 'The Scrapyard'],
  trialcrusader: ["The Crusaders' Gate", "Crusaders' Coliseum", "The Alliance's Stand", 'The Argent Stand', "The Horde's Stand", "The Beasts' Gate", "The Worms' Gate", 'The Summoning Circle', 'The Gates of Light and Dark'],
  icecrowncitadel: ['The Rampart of Skulls', 'The Western Rampart', "The Deck of Orgrimm's Hammer", "Deathbringer's Rise", 'The Frozen Throne'],
};

/** Whether a spot in the world is under the open sky. */
export function outdoors(seed: number, at: Vec): boolean {
  const k = zoneKind(seed);
  if (!isRift(k)) return true;
  const open = OPEN_AIR.has(k), unlike = UNLIKE_THE_REST[k as ZoneId];
  if (!unlike) return open;
  let near = '', d = Infinity;
  for (const p of zone(seed).dungeons.flatMap(c => c.places)) { const e = (p.x - at.x) ** 2 + (p.z - at.z) ** 2; if (e < d) { d = e; near = p.name; } }
  return unlike.includes(near) ? !open : open;
}
