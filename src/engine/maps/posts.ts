// Each side's smaller places in the zones, besides its town (Steve 2026-12-25: "Areas where there is the rival faction ... have the
// mobs be the relevant race(s)"): the farms, lodges, towers, camps and holds that are the Commonwealth's or the Blood Pact's in
// WoW, by the landmark standing there, and who holds each, the most first. To the other side they're guarded (garrison.ts); to
// their own they're a landmark like any other. The census they're from: docs/rival-towns.md.
import type { People } from '../peoples';
import type { Faction } from '../sides';
import type { ZoneMap } from './types';
import type { ZoneId } from './zones';

type Posts = Partial<Record<ZoneId, Record<string, People[]>>>;
const POSTS: Record<Faction, Posts> = {
  alliance: {
    plains: { 'East Vale Logging Camp': ['human'] }, hillsbrad: { 'Hillsbrand Fields': ['human'], 'Dun Garrok': ['dwarf'] }, arathi: { "Dabyrie's Farm": ['human'] }, hinterlands: { "Quel'Danil Hall": ['highelf'] }, alterac: { Dalaren: ['human', 'gnome'] },
    lochmodan: { "The Farstrider's Lodge": ['dwarf'], 'North Gate Way': ['dwarf'] }, dunmorogh: { 'South Gate Post': ['dwarf'], 'North Gate Post': ['dwarf'], "Amberstill's Ranch": ['dwarf'], 'Gates of Ironforge Hold': ['dwarf'], 'Brewnal Village': ['dwarf', 'gnome'] },
    darkshore: { 'Grove of the Ancient': ['nightelf'] }, teldrassil: { 'Darnasus Gate': ['nightelf'] }, moonwood: { "Maestra's Camp": ['nightelf'], 'Raynewood Tower': ['nightelf'] },
    durotar: { 'Tiragarde Fort': ['human'] }, barrens: { 'Northwatch Fort': ['human'], 'Bael Moden': ['dwarf'], "Honour's Stand": ['human'] }, mulgore: { "Bael'dun Dig": ['dwarf'] }, canyons: { 'Stonetalon Summit': ['nightelf'] },
    badlands: { "Hammertoe's Dig": ['dwarf'] }, swamp: { 'The Harbourage': ['draenei'] }, silverpine: { Ambermills: ['human'] }, jungle: { "The Rebels' Camp": ['human'] }, felwood: { 'Talonbranch Glades': ['nightelf'] },
    dustwallow: { 'Sentry Point': ['human'], 'North Point Watch': ['human'] }, snow: { 'Starfall Hamlet': ['nightelf'] },
    borean: { 'Fizzcrank Airstrips': ['gnome'], 'Fizzcrank Pumping Stations': ['gnome'], 'Farshire Fields': ['human'] }, howlingfjord: { 'Westguarde Keep': ['human', 'dwarf'], 'Fort Wildervarr': ['human'], "Explorers' League Outposts": ['dwarf'], 'Steel Gates': ['dwarf'] },
    dragonblight: { "Stars' Rests": ['nightelf'] }, grizzly: { 'Westfall Brigade Encampments': ['human'] }, crystalsong: { "Windrunner's Overlooks": ['highelf'] },
    stormpeaks: { Frosthild: ['dwarf'] },
    hellfire: { 'Temple of Telhamatt': ['draenei'] }, zangarmarsh: { Telredorr: ['draenei'], 'Orebor Harbourage': ['draenei'] }, bladesedge: { "Toshley's Stations": ['gnome'] },
  },
  horde: {
    arathi: { Hammerfell: ['orc', 'troll'], "Go'Shek's Farm": ['orc'] }, moonwood: { 'Warsong Logging Camp': ['orc'] }, canyons: { "Malaka'jinn": ['troll'], 'Camp Aparache': ['tauren'] },
    barrens: { 'Camp Taurajoe': ['tauren'], 'Far Watch': ['orc'], "The Mor'shan Ramparts": ['orc'], "Grol'dom Farmstead": ['orc'] }, durotar: { 'Valley of Trial': ['orc'], "Sen'jin Hamlet": ['troll'], 'Orgrimar Gate': ['orc'] },
    mulgore: { 'Red Cloud Mesas': ['tauren'], 'Thunder Bluffs': ['tauren'] }, tirisfal: { Deathknells: ['deathless'], 'The Bulwarks': ['deathless'], 'Ruins of Lordaeran': ['deathless'] }, thousandneedles: { 'Whitereach Camp': ['tauren'], 'The Great Lifts': ['tauren'] },
    borean: { 'Warsong Fortress': ['orc', 'tauren'], "Garrosh's Landings": ['orc'], "Bor'gorok Outposts": ['orc'], "Taunka'lee Village": ['tauren'] }, howlingfjord: { 'New Agamande': ['deathless'], 'Apothecary Camps': ['deathless'], 'Camp Winterhoofs': ['tauren'] },
    dragonblight: { "Agmar's Hammers": ['orc', 'troll'], Venomspites: ['deathless'] }, grizzly: { 'Camp Oneqwa': ['tauren'] }, wintergrasp: { 'Horde Landings': ['orc', 'troll'] }, stormpeaks: { "Grom'arsh Crash Sites": ['orc'], "Camp Tunka'loh": ['tauren'] }, crystalsong: { "Sunreaver's Commands": ['bloodelf'] },
    hellfire: { Thrallmarr: ['orc', 'troll'], "Falcon's Watch": ['bloodelf'], "Mag'harr Post": ['orc'], 'Spinebreaker Posts': ['orc'] }, zangarmarsh: { 'Swamprat Posts': ['orc', 'troll'] }, terokkar: { 'Stonebreaker Holds': ['orc', 'troll'] }, nagrand: { Garadarr: ['orc'] },
    bladesedge: { 'Thunderlord Strongholds': ['orc'], "Mok'Nathal Hamlet": ['orc'] }, shadowmoon: { 'Shadowmoon Hamlet': ['orc', 'troll'] },
  },
};
/** The places in a zone held against a character of `side`: the other side's. */
export const postsIn = (k: ZoneId, side: Faction): NonNullable<ZoneMap['posts']> => Object.entries(POSTS[side === 'horde' ? 'alliance' : 'horde'][k] ?? {}).map(([at, who]) => ({ at, who }));
/** Every one of a side's posts, by zone (the census's check). */
export const postsOf = (side: Faction): Posts => POSTS[side];
