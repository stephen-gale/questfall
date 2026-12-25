// Each side's smaller places in the zones, besides its town (Steve 2026-12-25: "Areas where there is the rival faction ... have the
// mobs be the relevant race(s)"): the farms, lodges, towers, camps and holds that are the Alliance's or the Horde's in
// WoW, by the landmark standing there, and who holds each, the most first. To the other side they're guarded (garrison.ts); to
// their own they're a landmark like any other. The census they're from: docs/rival-towns.md.
import type { People } from '../peoples';
import type { Faction } from '../sides';
import type { ZoneMap } from './types';
import type { ZoneId } from './zones';

type Posts = Partial<Record<ZoneId, Record<string, People[]>>>;
const POSTS: Record<Faction, Posts> = {
  alliance: {
    plains: { 'Eastvale Logging Camp': ['human'] }, hillsbrad: { 'Hillsbrad Fields': ['human'], 'Dun Garok': ['dwarf'] }, arathi: { "Dabyrie's Farmstead": ['human'] }, hinterlands: { "Quel'Danil Lodge": ['highelf'] }, alterac: { Dalaran: ['human', 'gnome'] },
    lochmodan: { "The Farstrider Lodge": ['dwarf'], 'North Gate Pass': ['dwarf'] }, dunmorogh: { 'South Gate Outpost': ['dwarf'], 'North Gate Outpost': ['dwarf'], "Amberstill Ranch": ['dwarf'], 'Gates of Ironforge': ['dwarf'], 'Brewnall Village': ['dwarf', 'gnome'] },
    darkshore: { 'Grove of the Ancients': ['nightelf'] }, teldrassil: { 'Darnassus': ['nightelf'] }, moonwood: { "Maestra's Post": ['nightelf'], 'Raynewood Retreat': ['nightelf'] },
    durotar: { 'Tiragarde Keep': ['human'] }, barrens: { 'Northwatch Hold': ['human'], 'Bael Modan': ['dwarf'], "Honor's Stand": ['human'] }, mulgore: { "Bael'dun Digsite": ['dwarf'] }, canyons: { 'Stonetalon Peak': ['nightelf'] },
    badlands: { "Hammertoe's Digsite": ['dwarf'] }, swamp: { 'The Harborage': ['draenei'] }, silverpine: { Ambermill: ['human'] }, jungle: { "Rebel Camp": ['human'] }, felwood: { 'Talonbranch Glade': ['nightelf'] },
    dustwallow: { 'Sentry Point': ['human'], 'North Point Tower': ['human'] }, snow: { 'Starfall Village': ['nightelf'] },
    borean: { 'Fizzcrank Airstrip': ['gnome'], 'Fizzcrank Pumping Station': ['gnome'], 'Farshire': ['human'] }, howlingfjord: { 'Westguard Keep': ['human', 'dwarf'], 'Fort Wildervar': ['human'], "Explorers' League Outpost": ['dwarf'], 'Steel Gate': ['dwarf'] },
    dragonblight: { "Stars' Rest": ['nightelf'] }, grizzly: { 'Westfall Brigade Encampment': ['human'] }, crystalsong: { "Windrunner's Overlook": ['highelf'] },
    stormpeaks: { Frosthold: ['dwarf'] },
    hellfire: { 'Temple of Telhamat': ['draenei'] }, zangarmarsh: { Telredor: ['draenei'], 'Orebor Harborage': ['draenei'] }, bladesedge: { "Toshley's Station": ['gnome'] },
  },
  horde: {
    arathi: { Hammerfall: ['orc', 'troll'], "Go'Shek Farm": ['orc'] }, moonwood: { 'Warsong Lumber Camp': ['orc'] }, canyons: { "Malaka'jin": ['troll'], 'Camp Aparaje': ['tauren'] },
    barrens: { 'Camp Taurajo': ['tauren'], 'Far Watch Post': ['orc'], "The Mor'shan Rampart": ['orc'], "Grol'dom Farm": ['orc'] }, durotar: { 'Valley of Trials': ['orc'], "Sen'jin Village": ['troll'], 'Orgrimmar': ['orc'] },
    mulgore: { 'Red Cloud Mesa': ['tauren'], 'Thunder Bluff': ['tauren'] }, tirisfal: { Deathknell: ['deathless'], 'The Bulwark': ['deathless'], 'Ruins of Lordaeron': ['deathless'] }, thousandneedles: { 'Whitereach Post': ['tauren'], 'The Great Lift': ['tauren'] },
    borean: { 'Warsong Hold': ['orc', 'tauren'], "Garrosh's Landing": ['orc'], "Bor'gorok Outpost": ['orc'], "Taunka'le Village": ['tauren'] }, howlingfjord: { 'New Agamand': ['deathless'], 'Apothecary Camp': ['deathless'], 'Camp Winterhoof': ['tauren'] },
    dragonblight: { "Agmar's Hammer": ['orc', 'troll'], Venomspite: ['deathless'] }, grizzly: { 'Camp Oneqwah': ['tauren'] }, wintergrasp: { 'Warsong Camp': ['orc', 'troll'] }, stormpeaks: { "Grom'arsh Crash-Site": ['orc'], "Camp Tunka'lo": ['tauren'] }, crystalsong: { "Sunreaver's Command": ['bloodelf'] },
    hellfire: { Thrallmar: ['orc', 'troll'], "Falcon Watch": ['bloodelf'], "Mag'har Post": ['orc'], 'Spinebreaker Post': ['orc'] }, zangarmarsh: { 'Swamprat Post': ['orc', 'troll'] }, terokkar: { 'Stonebreaker Hold': ['orc', 'troll'] }, nagrand: { Garadar: ['orc'] },
    bladesedge: { 'Thunderlord Stronghold': ['orc'], "Mok'Nathal Village": ['orc'] }, shadowmoon: { 'Shadowmoon Village': ['orc', 'troll'] },
  },
};
/** The places in a zone held against a character of `side`: the other side's. */
export const postsIn = (k: ZoneId, side: Faction): NonNullable<ZoneMap['posts']> => Object.entries(POSTS[side === 'horde' ? 'alliance' : 'horde'][k] ?? {}).map(([at, who]) => ({ at, who }));
/** Every one of a side's posts, by zone (the census's check). */
export const postsOf = (side: Faction): Posts => POSTS[side];
