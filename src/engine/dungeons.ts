// The dungeons' own scenery (Steve, 2026-12-23: "give each dungeon its own walls, rooms and props"): every dungeon has its
// own floors, walls, pillars and torches (or its own rock, brambles or houses, where nobody built halls), and its rooms are
// furnished for what they were: cells with bunks, a library's stacks, a cathedral's pews. Its named places' set pieces are
// landmarks like any other (`dg_*` marks: landmarks.ts, scripts/wow-maps/dungeons.txt).
//
// The models are built in headless Blender (scripts/blender/dungeonkit.py, dg_*.py) as `dg_<code>_<thing>`; DG_MODEL
// (dungeonModels.ts) has what's known of each. A dungeon with no row here keeps its hall style's look (world.ts
// HALL_DRESS); a row is all a new one needs.
//
// Pure: no DOM; its randomness is the cell's own stream, handed in.
import { DG_MODEL } from './dungeonModels';
import { NORTH_DRESS } from './dungeonsNorthrend';
import { OUT_DRESS } from './dungeonsOutland';
import { RAID_DRESS } from './dungeonsRaids';
import { guardianIn } from './guardians';
import { LAIRS, type Lair } from './lairs';
import type { ZoneId } from './maps';
import type { Vec } from './types';
import type { Cave, Prop, Zone } from './world';

/** A piece of furniture set out over a room: every so many cells across and down from the room's middle, moved on by so
 *  many, turned so many degrees (its front south; 'any': each its own way), `run` of them side by side. */
type Set_ = [thing: string, across: number, down: number, dx?: number, dz?: number, turn?: number | 'any', run?: number];
/** What stands by the walls: the thing, and how much of the wall has one. */
type By = [thing: string, odds: number];
interface Room {
  set?: Set_[]; by?: By[];
  /** Where the second floor is laid: all over, a strip up the middle (a carpet or the like: floor3, if it has one), all over with that strip (`carpet`), every fourth tile, or round the walls. */
  second?: 'all' | 'strip' | 'carpet' | 'spots' | 'edge';
  /** Which of its walls (a, b, c), by how often each letter comes. */
  walls?: string;
  /** Which posts, low walls and torches it has, where they aren't the dungeon's usual (`col_ice` for 'ice': a cavern under a hall). */
  kin?: string;
  /** Under a roof, in a dungeon that's outdoors (walls round it, not houses, and a floor laid). */
  indoors?: boolean;
}
export interface Dress {
  code: string;
  /** Its set pieces' code, where the rest of its look is another dungeon's. */
  marks?: string;
  /** How its rock's shown: built halls, each edge walled ('halls'); heaps of its own rock ('rock'); walls to the north,
   *  blocks of masonry or houses filling the rest ('blocks'); or whole streets of houses ('houses'). */
  build: 'halls' | 'rock' | 'blocks' | 'houses';
  /** Its rocks, or its blocks. */
  solid?: string[];
  /** Its pillar, how many cells apart they stand out on the floor (0: none), and whether it lays a floor at all. */
  pillars?: number; bare?: boolean;
  /** Its floor is of odd-sized stones, so each cell of it lies turned its own way. */
  flags?: boolean | 'first';
  /** What lies about its floor (the thing, the odds a cell has one). */
  bits: By[];
  /** Its rooms: the places each is (a place in none is like `plain`). */
  plain: Room; rooms: [places: string[], room: Room][];
  /** What its way in is furnished as, where that isn't `plain`. */
  way?: Room;
}

export const DRESS: Partial<Record<ZoneId, Dress>> = {
  ...OUT_DRESS, ...NORTH_DRESS, ...RAID_DRESS,
  // ---- caves ----
  ragefire: {
    code: 'rfc', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b'], bits: [['cracks', 0.004], ['spikes', 0.03]],
    plain: { by: [['spikes', 0.22], ['vent', 0.02]] },
    rooms: [
      [["Oggleflint's Rest", 'Trogg Warrens'], { set: [['tent', 5, 5, 1, 2, 'any']], by: [['spikes', 0.12]] }],
      [['The Molten Rise', 'The Burning Hollow', "Taragaman's Maw"], { set: [['vent', 7, 8, 2, 3, 'any']], by: [['spikes', 0.22]] }],
      [['Searing Blade Hold', "Jergosh's Circle", "Bazzalan's Ledge"], { set: [['tent', 6, 5, 2, 1, 'any'], ['vent', 6, 5, 5, 3, 'any']], by: [['spikes', 0.12]] }],
    ],
  },
  wailingcaverns: {
    code: 'wc', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b'], bits: [['fern', 0.06], ['drip', 0.03], ['shrooms', 0.03]],
    plain: { by: [['fern', 0.25], ['shrooms', 0.08]] },
    rooms: [
      [['Screaming Gully', "Verdan's Bough", "Dreamer's Rock", "Lady Anacondra's Grove"], { set: [['fern', 4, 4, 1, 1, 'any']], by: [['fern', 0.3], ['shrooms', 0.08]] }],
      [['Crag of the Everliving', 'The Dripping Fork', "Skum's Wallow", 'The Webbed Dead End'], { set: [['drip', 4, 4, 1, 2, 'any']], by: [['shrooms', 0.18], ['drip', 0.12]] }],
    ],
  },
  cave: {
    code: 'dm', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b'], bits: [['planks', 0.035], ['cart', 0.012]],
    plain: { by: [['frame', 0.1], ['crates', 0.12], ['cart', 0.06]] },
    rooms: [
      [['The Mast Room Way', 'The Winding Shaft', "Miners' Rest", "Rhahk'Zor's Chamber"], { set: [['rails', 1, 40, 0, 0, 90], ['cart', 6, 5, 2, 3, 'any']], by: [['frame', 0.16], ['crates', 0.1]] }],
      [['The Lumber Hall'], { set: [['planks', 3, 3, 1, 1, 'any']], by: [['crates', 0.14], ['frame', 0.1]] }],
      [['The Goblin Foundry'], { set: [['cart', 4, 5, 1, 2, 'any'], ['powder', 6, 5, 4, 0]], by: [['powder', 0.12], ['crates', 0.1]] }],
      [['Ironclad Cove', 'The Iron Deck', "The Smuggler's Beach"], { set: [['cannon', 5, 5, 1, 1, 90], ['powder', 5, 5, 3, 3, 'any'], ['crates', 7, 5, 5, 2, 'any']], by: [['crates', 0.14], ['powder', 0.1]] }],
      [['The Defias Hideout'], { set: [['crates', 5, 4, 2, 1, 'any']], by: [['crates', 0.2], ['powder', 0.08]] }],
    ],
  },
  razorfenkraul: {
    code: 'rfk', build: 'rock', bare: true, solid: ['thorn_a', 'thorn_a', 'thorn_b'], bits: [['sprig', 0.02], ['gourds', 0.012]],
    plain: { set: [['vine', 5, 4, 2, 1, 'any']], by: [['vine', 0.12], ['sprig', 0.16], ['gourds', 0.06]] },
    rooms: [
      [["Overlord Ramtusk's Ground", "Roogug's Stand", "Death Speaker's Hollow", "Aggem's Ring"], { set: [['hut', 5, 5, 1, 2], ['totem', 5, 5, 3, 0, 'any']], by: [['gourds', 0.14], ['sprig', 0.12]] }],
      [['The Winding Briar', 'The Spirit Thorns', "Charlga's Roots", 'The Sealed Way'], { set: [['vine', 4, 5, 1, 1, 'any'], ['totem', 7, 6, 3, 3, 'any']], by: [['sprig', 0.3]] }],
    ],
  },
  razorfendowns: {
    code: 'rfd', build: 'rock', solid: ['thorn_a', 'thorn_a', 'thorn_b'], bits: [['bones', 0.02], ['sprig', 0.03]],
    plain: { set: [['vine', 6, 6, 2, 1, 'any'], ['fence', 6, 6, 5, 4]], by: [['fence', 0.14], ['sprig', 0.16], ['bones', 0.06]] },
    rooms: [
      [['The Boneyard', "Glutton's Larder", 'The Bonewind Way', "Mordresh's Pit"], { set: [['ribs', 5, 5, 2, 1, 'any'], ['bones', 4, 4, 0, 3, 'any']], by: [['bones', 0.24]] }],
      [['The Spiral of Thorns', 'Withered Thorns', "Amnennar's Approach"], { set: [['vine', 4, 5, 1, 2, 'any']], by: [['sprig', 0.28], ['fence', 0.1]] }],
    ],
  },
  maraudon: {
    code: 'mar', build: 'rock', solid: ['rock_c'], bits: [['fern', 0.035]],
    plain: { set: [['pods', 5, 5, 2, 1, 'any']], by: [['fern', 0.2], ['pods', 0.08]] },
    rooms: [
      [['The Orange Crystal Way', "Khan Kolk's Rest"], { set: [['orange', 4, 4, 1, 1, 'any']], by: [['orange', 0.2]] }],
      [['The Purple Way', "Vyletongue's Seat", "Lord Vyletongue's Court"], { set: [['purple', 4, 4, 1, 1, 'any']], by: [['purple', 0.2]] }],
      [['Earthsong Falls', 'The Thorn Garden', "Celebras's Grove", "Zaetar's Bank", "Zaetar's Grave", "Rotgrip's Wallow"], { set: [['fern', 4, 3, 1, 1, 'any']], by: [['fern', 0.35]] }],
    ],
  },
  // ---- halls ----
  shadowfang: {
    code: 'sfk', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.01]],
    plain: { by: [['barrels', 0.08], ['urn', 0.06], ['bones', 0.04]] },
    rooms: [
      [['The Kennels', 'The Holding Cells', "Fenrus's Lair"], { set: [['hay', 4, 4, 1, 1, 'any'], ['bones', 5, 5, 3, 3, 'any']], by: [['hay', 0.16], ['bones', 0.14]] }],
      [['The Stables'], { set: [['hay', 3, 4, 1, 1, 'any']], by: [['hay', 0.24], ['barrels', 0.12]] }],
      [['The Dining Hall', 'The Banquet Hall'], { set: [['table', 3, 4, 1, 1]], by: [['barrels', 0.12], ['urn', 0.1]], second: 'strip' }],
      [['The Kitchens'], { set: [['table', 4, 4, 1, 2], ['barrels', 4, 4, 3, 0]], by: [['shelf', 0.2], ['barrels', 0.2]] }],
      [["Baron Silverlaine's Chapel"], { set: [['bench', 2, 3, 1, 1]], by: [['urn', 0.16]], second: 'strip', walls: 'bbca' }],
      [['The Laboratory', "Arugal's Chamber"], { set: [['shelf', 4, 5, 1, 2, 0, 2]], by: [['shelf', 0.34], ['urn', 0.08]], second: 'all' }],
      [['The Battlements'], { set: [['bed', 3, 4, 1, 1]], by: [['barrels', 0.16]] }],
    ],
  },
  blackfathom: {
    code: 'bfd', build: 'halls', pillars: 6, bits: [['weed', 0.06], ['clam', 0.02], ['pool', 0.03]],
    plain: { by: [['coral', 0.12], ['weed', 0.2]], second: 'spots' },
    rooms: [
      [["Ghamoo-ra's Bank", 'The Tidepools', 'The Shallow Way', "The Pool of Ask'ar"], { set: [['coral', 4, 4, 1, 1, 'any'], ['clam', 5, 5, 3, 3, 'any']], by: [['coral', 0.24], ['weed', 0.2]] }],
      [['The Moonshrine Sanctum', 'Moonshrine Ruins', "Gelihast's Shrine", "Lady Sarevess's Rest"], { set: [['stump', 5, 5, 2, 2]], by: [['weed', 0.16], ['coral', 0.08]], second: 'strip', walls: 'aabb' }],
    ],
  },
  stockade: {
    code: 'stk', build: 'halls', flags: true, pillars: 0, bits: [['straw', 0.012]],
    plain: { set: [['bunk', 4, 5, 1, 2, 90], ['cage', 4, 5, 3, 0], ['barrels', 6, 5, 5, 1]], by: [['barrels', 0.16], ['cage', 0.1], ['straw', 0.05]] },
    rooms: [
      [['The Guard Hall', "The Warden's Row"], { set: [['table', 4, 4, 1, 1]], by: [['barrels', 0.22], ['bunk', 0.1]] }],
      [['The Hanging Cells', "Bazil Thredd's Ring", "Kam Deepfury's Ring"], { set: [['stocks', 4, 4, 1, 1]], by: [['barrels', 0.14], ['cage', 0.12]] }],
    ],
  },
  gnomeregan: {
    code: 'gno', build: 'halls', pillars: 7, bits: [['scrap', 0.04]],
    plain: { set: [['barrier', 5, 5, 2, 1], ['drums', 6, 6, 4, 4]], by: [['drums', 0.12], ['scrap', 0.1], ['barrier', 0.05]], second: 'spots' },
    rooms: [
      [['The Dormitory'], { set: [['bunk', 3, 3, 1, 1]], by: [['bunk', 0.2], ['drums', 0.08]] }],
      [['The Engineering Labs', 'The Launch Bay', "Thermaplugg's Platform", 'The Hall of Gears'], { set: [['bench', 4, 4, 1, 1], ['drums', 5, 5, 3, 3, 'any']], by: [['bench', 0.14], ['drums', 0.14]], walls: 'abcc' }],
      [["The Tinkers' Court", "Crowd Pummeller's Way", "Grubbis's Tunnel"], { set: [['leak', 6, 6, 1, 2, 'any'], ['scrap', 4, 5, 3, 0, 'any']], by: [['drums', 0.16], ['scrap', 0.14]] }],
    ],
  },
  scarletlibrary: {
    code: 'sml', build: 'halls', flags: true, pillars: 0, bits: [['books', 0.03]],
    plain: { by: [['bench', 0.12], ['candle', 0.12], ['case', 0.05]], second: 'strip' },
    rooms: [
      [['The Athenaeum', 'The Restricted Stacks', 'The Scriptorium', "Doan's Study"], { set: [['shelf', 4, 3, 0, 1, 0, 2], ['desk', 8, 6, 3, 0], ['books', 5, 5, 2, 2, 'any']], by: [['shelf', 0.45], ['candle', 0.1]], second: 'strip', walls: 'aabc' }],
      [['The Gallery of Treasures'], { set: [['case', 3, 3, 1, 1]], by: [['case', 0.24], ['candle', 0.08]], second: 'strip' }],
      [['The Reading Cloister', "The Huntsman's Cloister"], { set: [['bench', 5, 5, 1, 2], ['tree', 7, 6, 3, 0]], by: [['bench', 0.16], ['candle', 0.08]], kin: 'yard', walls: 'd' }],
      [['The Kennel Yard', "Houndmaster's Rest"], { set: [['cage', 4, 4, 1, 1], ['hay', 4, 4, 3, 3, 'any']], by: [['cage', 0.18], ['hay', 0.12]], walls: 'd' }],
    ],
  },
  scarletarmoury: {
    code: 'sma', build: 'halls', flags: true, pillars: 7, bits: [['crates', 0.012]],
    plain: { set: [['cannon', 6, 6, 2, 2]], by: [['rack', 0.2], ['crates', 0.08], ['cannon', 0.05]], second: 'strip' },
    rooms: [
      [['The Training Ground', 'The Drill Passage'], { set: [['dummy', 3, 4, 1, 1], ['target', 6, 6, 4, 3]], by: [['rack', 0.2], ['target', 0.12]] }],
      [['The Barracks', "The Footman's Hall", "The Hounds' Hall"], { set: [['bunk', 2, 4, 0, 1], ['table', 6, 4, 1, 3]], by: [['rack', 0.12], ['crates', 0.12]] }],
      [['The Hall of Champions', "Herod's Ring"], { set: [['rack', 5, 5, 2, 2]], by: [['rack', 0.24]], second: 'strip', walls: 'abab' }],
    ],
  },
  scarletcathedral: {
    code: 'smc', build: 'halls', flags: true, pillars: 6, bits: [],
    plain: { by: [['urn', 0.1], ['candle', 0.12]], second: 'strip' },
    rooms: [
      [['The Crimson Cathedral', 'The High Altar'], { set: [['pew', 2, 2, 1, 1]], by: [['candle', 0.14], ['urn', 0.08]], second: 'strip', walls: 'aabb' }],
      [['The Chapel Gardens', 'The Fountain Court'], { set: [['hedge', 4, 4, 1, 1, 0, 2], ['cypress', 6, 5, 4, 3]], by: [['cypress', 0.2], ['hedge', 0.2], ['urn', 0.06]], walls: 'd' }],
      [['The West Barracks', 'The East Barracks'], { set: [['bunk', 2, 4, 0, 1]], by: [['bunk', 0.12], ['candle', 0.06]] }],
      [["Fairbanks's Chamber", 'The Vestry'], { set: [['lectern', 5, 5, 2, 2]], by: [['urn', 0.18], ['candle', 0.12]] }],
    ],
  },
  // (Roofed from the way in to the cloister; then the burial ground under the sky, a wide paved way down its middle to Honor's Tomb.)
  scarletgraveyard: {
    code: 'smg', build: 'halls', bare: true, bits: [['grave_c', 0.012]], way: { by: [['urn', 0.12], ['tombs', 0.05]] },
    plain: { set: [['grave_a', 2, 3, 0, 1], ['grave_b', 2, 3, 1, 0], ['yew', 7, 7, 3, 2, 'any']], by: [['yew', 0.12], ['urn', 0.05], ['tombs', 0.04]] },
    rooms: [
      [["The Pilgrims' Corridor", 'The Chamber of Atonement', 'The Cloister'], { by: [['urn', 0.12], ['tombs', 0.05]], indoors: true, kin: 'hall', walls: 'dde' }],
      [["The Honor's Tomb", "The Fallen Champion's Rest", "Ironspine's Row"], { set: [['tombs', 3, 3, 1, 1], ['yew', 7, 6, 4, 3, 'any']], by: [['urn', 0.14], ['yew', 0.08]] }],
    ],
  },
  uldaman: {
    code: 'uld', build: 'halls', flags: true, pillars: 6, bits: [['rubble', 0.02]],
    plain: { set: [['tent', 7, 6, 2, 1, 'any'], ['dig', 5, 5, 4, 3, 'any']], by: [['dig', 0.14], ['rubble', 0.08]], kin: 'dig', walls: 'dde' },
    rooms: [
      [["Baelog's Camp", 'The Hall of the Keepers', 'The South Vault', 'The North Vault', 'The Fallen Vault'], { set: [['dig', 5, 5, 2, 1, 'any'], ['rubble', 5, 5, 4, 3, 'any']], by: [['urn', 0.12], ['dig', 0.06], ['rubble', 0.08]], walls: 'aab' }],
      [['The Map Room', "Ironaya's Chamber", "The Chamber of Khaz'mul", "The Discs' Vault", 'The Stone Cells'], { set: [['post', 6, 6, 1, 1]], by: [['urn', 0.16], ['post', 0.06]], second: 'edge', walls: 'ab' }],
    ],
  },
  zulfarak: {
    code: 'zf', build: 'blocks', solid: ['block', 'block', 'block_b'], bare: true, bits: [['urns', 0.008]],
    plain: { set: [['ruin', 6, 6, 2, 3, 'any'], ['skulls', 8, 7, 5, 1, 'any']], by: [['urns', 0.1], ['skulls', 0.05], ['ruin', 0.05]] },
    rooms: [
      [["The Chief's Ground", 'The Sacred Rise', "Ukorz's Court", "The Prisoners' Stair"], { set: [['col', 5, 5, 2, 2], ['urns', 6, 6, 4, 1, 'any']], by: [['urns', 0.14], ['skulls', 0.08]] }],
    ],
  },
  sunkentemple: {
    code: 'st', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.012], ['rubble', 0.015]],
    plain: { set: [['slab', 5, 5, 2, 2], ['bones', 8, 7, 5, 3, 'any']], by: [['urns', 0.1], ['moss', 0.12], ['stele', 0.08], ['bones', 0.05]] },
    rooms: [
      [['The Hall of Masks', 'The Hall of Serpents', "Jammal'an's Door"], { set: [['stele', 4, 4, 1, 1]], by: [['idol', 0.14], ['urns', 0.1], ['moss', 0.08]] }],
      [['The Butchery of Atal', "Zolo's Corner", 'The North-West Tomb'], { set: [['hook', 4, 4, 1, 1], ['urns', 5, 5, 3, 3, 'any']], by: [['urns', 0.16], ['hook', 0.08]] }],
      [['The Pit of Worms', 'The Pit of Refuse', 'The Sludge Well'], { set: [['moss', 4, 4, 1, 1, 'any'], ['bones', 6, 6, 2, 3, 'any']], by: [['rubble', 0.14], ['bones', 0.1], ['moss', 0.1]] }],
      [['The Chamber of the Dreamers', 'The Lair of the Green', "The Shade's Chamber"], { set: [['idol', 6, 6, 2, 2]], by: [['moss', 0.14], ['stele', 0.1], ['urns', 0.08]] }],
    ],
  },
  blackrockdepths: {
    code: 'brd', build: 'halls', flags: true, pillars: 6, bits: [['ingots', 0.015]],
    plain: { set: [['lamps', 5, 5, 2, 2]], by: [['lamps', 0.1], ['ingots', 0.06], ['keg', 0.06], ['rack', 0.05]] },
    rooms: [
      [['The Prison Gate', 'The Detention Block'], { set: [['cage', 4, 4, 1, 1]], by: [['cage', 0.24]] }],
      [['The Grim Guzzler'], { set: [['table', 3, 4, 1, 1]], by: [['keg', 0.34]] }],
      [['The Domicile'], { set: [['bed', 3, 4, 1, 1], ['table', 6, 4, 2, 3]], by: [['keg', 0.12], ['rack', 0.1]] }],
      [["Fineous's Works", 'The Black Anvil', 'The Mould Foundry', 'The Lava Causeway', 'The Molten Bridge'], { set: [['anvil', 4, 4, 1, 1], ['ingots', 4, 4, 3, 3, 'any']], by: [['ingots', 0.18], ['rack', 0.12]], second: 'spots', walls: 'abb' }],
      [['The Vault'], { set: [['ingots', 2, 3, 0, 1, 'any']], by: [['ingots', 0.4]] }],
      [["The Summoners' Tomb", 'The Shrine of Thaurissan'], { set: [['sarc', 3, 4, 1, 1]], by: [['sarc', 0.12], ['lamps', 0.08]] }],
      [['The Lyceum', 'The Imperial Seat', 'The Ring of Law'], { set: [['pew', 4, 4, 1, 1]], by: [['lamps', 0.14], ['rack', 0.06]], walls: 'abcc' }],
    ],
  },
  lowerblackrock: {
    code: 'lbrs', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.008]],
    plain: { set: [['bedroll', 4, 4, 1, 1, 'any'], ['tusks', 6, 6, 4, 2], ['fire', 7, 8, 3, 3]], by: [['crates', 0.12], ['rack', 0.1], ['tusks', 0.08]] },
    rooms: [
      [["Butcher's Row", 'The Ogre Pens', "Crystal Fang's Lair", "Urok's Doom"], { set: [['bones', 6, 6, 1, 1, 'any'], ['table', 6, 6, 3, 3]], by: [['bones', 0.08], ['cage', 0.1], ['crates', 0.08]] }],
      [["Quartermaster's Hold", 'The Lower Stores', 'The Armory Way'], { set: [['crates', 3, 4, 1, 1, 'any'], ['rack', 5, 4, 3, 3]], by: [['crates', 0.28], ['rack', 0.14]] }],
      [["Mother Smolderweb's Nest", 'Skitterweb Ledge'], { set: [['web', 5, 5, 2, 2, 'any'], ['bones', 5, 5, 4, 0, 'any']], by: [['web', 0.24], ['bones', 0.08]] }],
      [["Hearthsinger's Court", 'The Hordemar Gate', 'The Lower Barracks'], { set: [['tent', 5, 5, 1, 2], ['fire', 6, 7, 4, 4], ['bedroll', 4, 4, 3, 1, 'any']], by: [['crates', 0.12], ['rack', 0.08]] }],
      [["Halycon's Kennels", "Gizrul's Den", 'The Side Cell'], { set: [['cage', 4, 4, 1, 1], ['bones', 6, 6, 3, 3, 'any']], by: [['cage', 0.18], ['bones', 0.06]] }],
      [["War Master's Hall", "Overlord's Seat"], { set: [['rack', 4, 4, 1, 1]], by: [['rack', 0.2], ['tusks', 0.08]] }],
    ],
  },
  upperblackrock: {
    code: 'ubrs', build: 'halls', pillars: 6, bits: [['bones', 0.008]],
    plain: { set: [['tusks', 5, 5, 2, 2], ['brazier', 8, 7, 5, 4]], by: [['tusks', 0.14], ['rack', 0.08], ['brazier', 0.05]] },
    rooms: [
      [['The Rookery', "Solakar's Watch", "Drakkisath's Hall"], { set: [['eggs', 3, 3, 1, 1, 'any'], ['bones', 5, 6, 3, 3, 'any']], by: [['eggs', 0.24], ['bones', 0.08]] }],
      [["Goraluk's Forge", 'The Furnace'], { set: [['rack', 4, 4, 1, 1], ['bench', 5, 5, 3, 3]], by: [['rack', 0.2], ['spikes', 0.08]] }],
      [['The Blackrock Stadium', "Rend's Balcony", 'The Spire Stair', 'The East Walk'], { set: [['bench', 3, 4, 1, 1]], by: [['tusks', 0.2]], second: 'all', walls: 'aac' }],
      [["The Beast's Lair", 'The Dragonspire Cells'], { set: [['cage', 4, 5, 1, 1], ['bones', 7, 7, 3, 3, 'any']], by: [['cage', 0.18], ['bones', 0.07]] }],
      [['The Hall of Blackhand', "General's Reach", 'The Hall of Binding'], { set: [['table', 4, 4, 1, 1]], by: [['tusks', 0.12], ['rack', 0.12]], walls: 'abc' }],
    ],
  },
  diremauleast: {
    code: 'dme', build: 'halls', flags: true, pillars: 6, bits: [['fern', 0.07], ['root', 0.02]],
    plain: { set: [['stump', 6, 6, 2, 3], ['fern', 4, 4, 0, 1, 'any']], by: [['root', 0.14], ['hedge', 0.12], ['fern', 0.16], ['banner', 0.05]], second: 'spots' },
    rooms: [
      [['The Conservatory', 'The Side Garden', "Alzzin's Glade"], { set: [['planter', 3, 4, 1, 1], ['sapling', 5, 5, 3, 3, 'any'], ['bloom', 7, 6, 2, 3, 'any']], by: [['planter', 0.14], ['fern', 0.24]] }],
      [['The Warpwood Quarter', 'The Overgrown Court', "Lethtendris's Web"], { set: [['bloom', 6, 6, 1, 2, 'any'], ['stump', 6, 6, 4, 4], ['fern', 3, 3, 0, 1, 'any']], by: [['root', 0.28], ['fern', 0.2]] }],
    ],
  },
  diremaulwest: {
    code: 'dmw', build: 'halls', flags: true, pillars: 5, bits: [['urn', 0.012]],
    plain: { set: [['tree', 6, 6, 2, 2, 'any'], ['banner', 6, 6, 5, 4]], by: [['banner', 0.1], ['urn', 0.08], ['hedge', 0.12], ['statue', 0.05]], second: 'spots' },
    rooms: [
      [["The Athenaeum of Eldre'Thalas", 'The North Gallery'], { set: [['shelf', 4, 3, 0, 1, 0, 2], ['desk', 7, 6, 3, 0]], by: [['shelf', 0.45]], second: 'strip', walls: 'aac' }],
      [['The Court of the Highborne', "Tendris's Bough", 'The South Gallery'], { set: [['tree', 4, 4, 1, 1, 'any'], ['bench', 4, 4, 3, 3]], by: [['hedge', 0.2], ['statue', 0.08], ['bench', 0.12]], second: 'spots' }],
      [["The Prison of Immol'thor", 'The Northern Pylon', 'The South Pylon', 'The Western Pylon'], { set: [['crystal', 5, 5, 2, 2, 'any']], by: [['crystal', 0.06], ['banner', 0.1], ['statue', 0.08]] }],
      [['The Hall of Whispers'], { set: [['statue', 4, 4, 1, 1]], by: [['urn', 0.18], ['banner', 0.06]] }],
    ],
  },
  diremaulnorth: {
    code: 'dmn', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.012], ['rubble', 0.015]],
    plain: { set: [['furs', 4, 5, 1, 1, 'any'], ['stump', 6, 6, 3, 3]], by: [['clubs', 0.08], ['kegs', 0.08], ['hedge', 0.08], ['rubble', 0.06]] },
    rooms: [
      [['The Gordok Commons', "Stomper Kreeg's Rest"], { set: [['tent', 5, 5, 1, 1], ['table', 5, 5, 3, 3], ['fire', 7, 7, 4, 1]], by: [['kegs', 0.18], ['bones', 0.1]] }],
      [["The Hounds' Stair"], { set: [['bones', 3, 3, 1, 1, 'any'], ['stump', 6, 6, 4, 2]], by: [['bones', 0.24]] }],
      [["King Gordok's Seat", "Captain Kromcrush's Hall", 'The Halls of Gordok'], { set: [['clubs', 5, 5, 1, 1], ['furs', 5, 5, 3, 3, 'any'], ['stump', 7, 7, 5, 2]], by: [['clubs', 0.16], ['kegs', 0.08]] }],
    ],
  },
  crypt: {
    code: 'sch', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.01]],
    plain: { set: [['rug', 6, 5, 2, 1], ['web', 7, 6, 4, 3, 'any']], by: [['shelf', 0.1], ['web', 0.08], ['bones', 0.05], ['candle', 0.07]] },
    rooms: [
      [['The Reliquary', 'The Upper Study', 'The Hall of Secrets', "Gandling's Study"], { set: [['desk', 3, 3, 1, 1]], by: [['shelf', 0.4], ['candle', 0.06]], second: 'all', walls: 'abc' }],
      [['The Laboratory', 'The Hall of the Damned', 'The Coven'], { set: [['slab', 3, 4, 1, 1], ['vat', 5, 4, 3, 3], ['jars', 7, 6, 5, 2, 'any']], by: [['vat', 0.14], ['jars', 0.12], ['cage_red', 0.08], ['shelf', 0.1]] }],
      [['The Great Ossuary', "Rattlegore's Hall"], { set: [['bones', 3, 3, 1, 1, 'any'], ['coffin', 5, 5, 3, 3]], by: [['bones', 0.26], ['coffin', 0.08]] }],
      [['The Viewing Room', "Ras's Chapel"], { set: [['pew', 2, 3, 1, 1]], by: [['candle', 0.14]], second: 'strip' }],
      [['The Hatchery', 'The Dragon Pens'], { set: [['cage', 4, 4, 1, 1], ['bones', 5, 5, 3, 3, 'any']], by: [['cage', 0.16], ['bones', 0.14]] }],
      [['The Shadow Vault', 'The Entry Hall', 'The Chamber of Summoning'], { set: [['coffin', 3, 4, 1, 1]], by: [['coffin', 0.14], ['candle', 0.06]], second: 'strip' }],
    ],
  },
  stratholmeliving: {
    code: 'stl', build: 'houses', flags: true, solid: ['block', 'block_b', 'block_c'], bits: [['rubble', 0.02]],
    plain: { set: [['cart', 6, 7, 2, 3, 'any'], ['fire', 8, 8, 5, 6]], by: [['crates', 0.14], ['rubble', 0.14]] },
    rooms: [
      [['Market Row', 'Festival Lane'], { set: [['stall', 5, 5, 1, 1], ['stall_b', 5, 5, 3, 3], ['well', 11, 11, 6, 6], ['crates', 6, 5, 5, 2, 'any']], by: [['crates', 0.22], ['rubble', 0.08]] }],
      [["Crusaders' Square", 'The Scarlet Bastion Gate'], { set: [['barricade', 4, 4, 1, 1], ['crates', 6, 6, 3, 3, 'any']], by: [['crates', 0.18], ['barricade', 0.1]] }],
      [['The Hall of Lights'], { set: [['pew', 2, 3, 1, 1]], by: [['candle', 0.14]], second: 'carpet', indoors: true }],
      [['The Hall of the High Command'], { set: [['bunk', 2, 4, 0, 1]], by: [['crates', 0.12], ['candle', 0.06]], second: 'all', indoors: true }],
      [['The Crimson Throne Way', "Balnazzar's Chamber"], { set: [['col', 4, 4, 1, 1]], by: [['candle', 0.1]], second: 'carpet', indoors: true }],
    ],
  },
  stratholmedead: {
    code: 'std', build: 'houses', flags: true, solid: ['block', 'block_b', 'block_c'], bits: [['rubble', 0.02], ['bones', 0.02]],
    plain: { set: [['cart', 7, 7, 2, 3, 'any'], ['corpses', 6, 6, 4, 1, 'any']], by: [['rubble', 0.14], ['bones', 0.1]] },
    rooms: [
      [["Nerub'enkan's Ziggurat"], { set: [['cocoon', 4, 4, 1, 1, 'any'], ['spike', 6, 6, 3, 4]], by: [['cocoon', 0.18], ['bones', 0.1]] }],
      [["Baroness Anastari's Ziggurat", "Maleki's Ziggurat", 'The Gauntlet'], { set: [['spike', 5, 5, 1, 1]], by: [['spike', 0.12], ['bones', 0.1]] }],
      [['Slaughter Row', 'Slaughter Square', 'The Slaughter Gate'], { set: [['corpses', 4, 4, 1, 1, 'any'], ['cauldron', 6, 6, 3, 3], ['slime', 6, 6, 4, 3, 'any'], ['spike', 7, 6, 5, 1]], by: [['corpses', 0.14], ['bones', 0.14]] }],
      [["Elders' Square"], { set: [['grave', 3, 4, 1, 1], ['fence', 5, 4, 2, 3]], by: [['rubble', 0.12], ['bones', 0.1]] }],
      [["Rivendare's Hall"], { set: [['col', 4, 4, 1, 1]], by: [['spike', 0.1], ['bones', 0.1]], second: 'carpet', indoors: true }],
    ],
  },
};
/** A dungeon's own scenery, if it has any. */
export const dressOf = (zone: string | undefined): Dress | undefined => DRESS[zone as ZoneId];

const CELL = 4; // (world.ts's: scenery cells, in metres)
/** How far (m) furniture keeps from the mobs' spots, from the boss's lair, and from the way in's camp. */
const CLEAR = { camp: 3.2, lair: 14, wall: 9, /* (nearer a boss along a built hall's walls, so a small lair isn't bare) */ chest: 3 };
/** How full the rooms are: times the odds of something by a wall, and of something loose on the floor (`wild`: a cave's or a ruin's). */
const FILL = { by: 2.2, bits: 2.6, wild: 2.6 };
/** How big its rocks are drawn beside open ground and further in, and how tall a side wall and its pillars are (all of
 *  it lower than the wall to the north, which hides nothing). */
const SIZE = { rock: 1.12, deep: 1.7, side: 0.62, post: 0.75 };
/** The middles of built rooms (Steve, 2026-12-24: the raids' rooms "look very devoid of content"): a room is far wider than the
 *  camera sees, so its floor is set out in bays `size` cells across, a pillar at their corners and in most of them a group of
 *  the room's own furniture, square to the floor; every other one, `open` of the time, left clear to fight in. A boss's own floor
 *  and what stands round it come from the census of the real rooms (lairs.ts), never from here. */
const BAY = { size: 4, open: 0.25 };
/** What hangs on a wall or lies against it, so never stands out on the floor. */
const ON_WALLS = /_?(drape|web|pipe|banner|curtain|icicle|window|vines?)$/;
const AROUND = [-1, 0, 1].flatMap(i => [-1, 0, 1].map(j => [i, j]));
const pick = <T,>(r: number, list: T[]) => list[Math.min(list.length - 1, Math.floor(r * list.length))];
const mod = (n: number, m: number) => ((n % m) + m) % m;

/** Where a boss has a floor of his own laid (`LAIRS`): nothing grows there and the ground lies level. */
const floorsOf = new WeakMap<Zone, Vec[]>();
export function bossFloors(z: Zone): Vec[] {
  let f = floorsOf.get(z);
  if (!f) {
    const last = guardianIn(z.kind);
    f = [...z.camps.filter(c => c.boss && LAIRS[c.enemies[0]]?.floor), ...(last && LAIRS[last]?.floor ? Object.values(z.lairs) : [])];
    floorsOf.set(z, f);
  }
  return f;
}

/** A dungeon's rooms by cell, worked out once: whose room each open cell is (the nearest place's). */
interface Plan { at: (cx: number, cz: number) => { room: Room; i: number; j: number }; spots: (x: number, z: number, lair?: number, camp?: number) => boolean; rooms: { at: Vec; lair: Lair }[] }
const plans = new WeakMap<Zone, Plan>();
function planOf(z: Zone, dg: Cave, D: Dress): Plan {
  const had = plans.get(z);
  if (had) return had;
  const places = (dg.places ?? []).slice(1).map(p => ({ cx: Math.floor(p.x / CELL), cz: Math.floor(p.z / CELL), room: D.rooms.find(([names]) => names.includes(p.name))?.[1] ?? D.plain })); // (the first is the camp at its way in)
  const near = new Map<string, Vec[]>(), lairs = [...Object.values(z.lairs), ...z.camps.filter(c => c.boss)], key = (x: number, zz: number) => `${Math.floor(x / 8)},${Math.floor(zz / 8)}`;
  for (const c of z.camps) (near.get(key(c.x, c.z)) ?? near.set(key(c.x, c.z), []).get(key(c.x, c.z))!).push(c);
  const plan: Plan = {
    at: (cx, cz) => { let b = places[0], bd = Infinity; for (const p of places) { const d = Math.hypot(p.cx - cx, p.cz - cz); if (d < bd) { bd = d; b = p; } } return b ? { room: b.room, i: cx - b.cx, j: cz - b.cz } : { room: D.plain, i: cx, j: cz }; },
    /** The bosses' own rooms. */
    rooms: [...z.camps.flatMap(c => c.boss ? [{ at: c as Vec, boss: c.enemies[0] }] : []), ...Object.values(z.lairs).map(at => ({ at, boss: guardianIn(z.kind)! }))].flatMap(({ at, boss }, i, all) => {
      const lair = LAIRS[boss]; return lair && all.findIndex(o => o.boss === boss) === i ? [{ at, lair }] : [];
    }),
    /** Whether something standing there would be in anybody's way. */
    spots: (x, zz, lair = CLEAR.lair, camp = CLEAR.camp) => {
      if (lairs.some(l => Math.hypot(l.x - x, l.z - zz) < lair)) return true;
      if (dg.chests?.some(c => Math.hypot(c.x - x, c.z - zz) < CLEAR.chest)) return true;
      for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) if (near.get(key(x + i * 8, zz + j * 8))?.some(c => Math.hypot(c.x - x, c.z - zz) < camp)) return true;
      return false;
    },
  };
  plans.set(z, plan);
  return plan;
}

/** A piece of a dungeon's scenery, solid where its model is. */
export function placed(kind: string, x: number, z: number, rot: number, scale = 1, sy?: number): Prop[] {
  const c = Math.cos(rot), s = Math.sin(rot);
  return [{ kind, x, z, rot, scale, r: 0, ...(sy ? { sy } : {}) }, ...(DG_MODEL[kind]?.b ?? []).map(([bx, bz, r]) => ({ kind: '_block', x: x + (bx * c + bz * s) * scale, z: z + (bz * c - bx * s) * scale, rot: 0, scale: 1, r: r * scale }))];
}

/** A dungeon's piece by name: its small one, where a landmark has the same name (`model` in scripts/blender/dungeonkit.py). */
export const madeOf = (code: string, thing: string) => { const k = `dg_${code}_${thing}`; return DG_MODEL[`${k}_bit`] ? `${k}_bit` : k; };
/** A number 0 to 1 of a bay's own, the same for all its cells. */
const bayOf = (cx: number, cz: number, n: number) => Math.abs(Math.sin(Math.floor(cx / BAY.size) * 127.1 + Math.floor(cz / BAY.size) * 311.7 + n * 74.7) * 43758.5453) % 1;
/** Whether a bay's left clear (never two side by side). */
const clearBay = (cx: number, cz: number) => mod(Math.floor(cx / BAY.size) + Math.floor(cz / BAY.size), 2) === 0 && bayOf(cx, cz, 1) < BAY.open;
/** Whether a room's floor is set out in bays: a built hall's, unless its own furniture already fills it (a cathedral's pews). */
const inBays = (D: Dress, room: Room) => D.build === 'halls' && (room.set ?? []).reduce((n, [, across, down, , , , run = 1]) => n + run / (across * down), 0) < 1 / 6;
/** What of a room's own things can stand out on its floor (a room with none has the rest of the place's), no wider than `max`. */
function floorThings(D: Dress, room: Room, max = 9): string[] {
  const of = (q: Room) => [...new Set([...(q.set ?? []), ...(q.by ?? [])].map(p => p[0]))].filter(t => !ON_WALLS.test(t) && (DG_MODEL[madeOf(D.code, t)]?.r ?? 99) <= max), own = of(room);
  return own.length ? own : of(D.plain);
}
/** How a bay's furnished, metres from its middle (its edges are 6 m off, the aisles between the pillars past them): its main thing, a second kind to go with it, and small ones (`a`, `b`, `c`), each
 *  with its front that way. Every one leaves a way through. */
type Group = [thing: 'a' | 'b' | 'c', x: number, z: number, turn: number][];
const GROUPS: Group[] = [
  [['a', -4.4, -3, 0], ['a', 0, -3, 0], ['a', 4.4, -3, 0], ['b', -4.4, 3.2, 180], ['b', 4.4, 3.2, 180]], // a row, two more facing it
  [['a', -4.4, -2.4, 90], ['a', -4.4, 2.4, 90], ['a', 4.4, -2.4, -90], ['a', 4.4, 2.4, -90], ['c', 0, -4.6, 0]], // two sides facing
  [['a', -4.4, -4.4, 0], ['b', -0.6, -4.6, 0], ['c', -4.8, -1, 90], ['a', 4.4, 4.4, 180], ['b', 4.6, 0.4, -90], ['c', 1.2, 4.8, 180]], // two opposite corners stacked
  [['b', 0, 0, 0], ['c', -4, -4, 45], ['c', 4, -4, -45], ['c', -4, 4, 135], ['c', 4, 4, -135], ['a', -4.6, 0, 90], ['a', 4.6, 0, -90]], // one in the middle, the rest round it
  [['a', -2.4, -1.4, 180], ['a', 2.4, -1.4, 180], ['a', -2.4, 1.8, 0], ['a', 2.4, 1.8, 0], ['b', 0, -5, 0], ['c', -5.2, 0.2, 90], ['c', 5.2, 0.2, -90]], // back to back
];
/** A thing in its place in a group: small ones by the pair, side by side. */
function stood(kind: string, x: number, z: number, rot: number): Prop[] {
  const r = DG_MODEL[kind].r; if (r >= 0.95) return placed(kind, x, z, rot);
  const d = r + 0.15; return [-1, 1].flatMap(q => placed(kind, x + Math.cos(rot) * d * q, z - Math.sin(rot) * d * q, rot));
}
/** What stands in a cell of a bay. */
function bayProps(z: Zone, dg: Cave, D: Dress, plan: Plan, room: Room, cx: number, cz: number, i: number): Prop[] {
  const u = mod(cx, BAY.size), v = mod(cz, BAY.size), mx = (cx - u + 2.5) * CELL, mz = (cz - v + 2.5) * CELL, out: Prop[] = [];
  if (clearBay(cx, cz)) { // (left to fight in: only a square let into its floor)
    const edge = `dg_${D.code}_inlay`, laid = (room.second === 'strip' || room.second === 'carpet') && u - i >= 0 && u - i <= BAY.size; // (its carpet runs through it)
    if (laid || !DG_MODEL[edge] || room.second === 'all' || (room.kin && DG_MODEL[`dg_${D.code}_floor_${room.kin}`])) return out;
    for (let p = 0; p < 4; p++) for (let q = 0; q < 4; q++) { const k = `${cx - u + 1 + p},${cz - v + 1 + q}`; if (!dg.open.has(k) || dg.water.has(k) || z.siteClear?.has(k) || dg.road?.has(k)) return out; } // (whole or not at all)
    const flat = (kind: string, dx: number, dz: number, rot: number) => { if (Math.floor((mx + dx) / CELL) === cx && Math.floor((mz + dz) / CELL) === cz) out.push({ kind, x: mx + dx, z: mz + dz, rot, scale: 1, r: 0 }); };
    for (const q of [-1, 1]) for (const t of [-2, 2]) { flat(edge, t, q * 4, 0); flat(edge, q * 4, t, Math.PI / 2); }
    for (const q of [-1, 1]) for (const j of [-1, 1]) flat(`${edge}_c`, q * 4, j * 4, 0);
    return out;
  }
  if ((room.second === 'strip' || room.second === 'carpet') && i === 0) return out; // (nothing on the carpet)
  const all = floorThings(D, room), rest = floorThings(D, D.plain), small = [...floorThings(D, room, 1.15), ...D.bits.map(q => q[0]).filter(t => (DG_MODEL[madeOf(D.code, t)]?.r ?? 9) <= 1.15)];
  if (!all.length) return out;
  const n = Math.floor(bayOf(cx, cz, 2) * all.length) % all.length, a = all[n], others = all.length > 1 ? all.filter(t => t !== a) : rest.filter(t => t !== a), b = others.length ? pick(bayOf(cx, cz, 4), others) : a, c = small.length ? pick(bayOf(cx, cz, 5), small) : '';
  const big = (t: string) => DG_MODEL[madeOf(D.code, t)].r, flip = bayOf(cx, cz, 6) < 0.5 ? -1 : 1, wide = big(a) > 1.95;
  for (const [what, x, z0, turn] of GROUPS[wide ? 3 : Math.floor(bayOf(cx, cz, 3) * GROUPS.length)]) {
    const thing = wide ? (what === 'b' ? a : what === 'a' ? c : c) : what === 'a' ? a : what === 'b' ? b : c; if (!thing) continue;
    const px = mx + x * flip, pz = mz + z0, r = big(thing); if (Math.floor(px / CELL) !== cx || Math.floor(pz / CELL) !== cz) continue;
    if (r > 1.95 && (x || z0)) continue; // (too big for a place in a group)
    const near = [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]].some(([p, q]) => !dg.open.has(`${Math.floor((px + p * (r + 0.6)) / CELL)},${Math.floor((pz + q * (r + 0.6)) / CELL)}`));
    if (near || dg.road?.has(`${cx},${cz}`) || plan.spots(px, pz, CLEAR.lair, r + 1.4) || z.marks?.some(m => Math.hypot(m.x - px, m.z - pz) < m.r + r + 1.2)) continue;
    out.push(...stood(madeOf(D.code, thing), px, pz, turn * flip * Math.PI / 180));
  }
  return out;
}

/** The same for a cave or a ruin under the sky (Steve, 2026-12-24): nothing in rows, but in most bays a heap of the room's own things,
 *  a big one near the middle and small ones strewn about it. */
function heapProps(D: Dress, room: Room, cx: number, cz: number, x: number, z: number): Prop[] {
  const u = mod(cx, BAY.size) - 2, v = mod(cz, BAY.size) - 2, h = bayOf(cx, cz, 4);
  if (u === -2 || v === -2 || h < 0.12) return [];
  const fits = (t: string) => !ON_WALLS.test(t) && !!DG_MODEL[madeOf(D.code, t)], names = (q: Room) => [...(q.set ?? []), ...(q.by ?? [])].map(p => p[0]).filter(fits);
  const mine = [...new Set([...names(room), ...names(D.plain)])], small = D.bits.map(q => q[0]).filter(fits), a = Math.floor(bayOf(cx, cz, 5) * 3) - 1, b = Math.floor(bayOf(cx, cz, 6) * 3) - 1;
  const one = bayOf(cx * BAY.size, cz * BAY.size, 7), put = (list: string[], n: number, size: number) => list.length ? placed(madeOf(D.code, pick(n, list)), x + (one - 0.5) * 1.6, z + (bayOf(cx * BAY.size, cz * BAY.size, 8) - 0.5) * 1.6, one * 6.28, size) : [];
  if (u === a && v === b) return put(mine, bayOf(cx, cz, 2), 1 + one * 0.25);
  // (Where all its things are small, more of them to a heap.)
  const off = Math.abs(u - a) + Math.abs(v - b), more = mine.reduce((s, t) => s + DG_MODEL[madeOf(D.code, t)].r, 0) < mine.length * 1.5 ? 1.6 : 1;
  return off === 1 && one < 0.55 * more ? put(one < 0.25 * more ? mine : small, one * 1.8 / more, 0.85) : off === 2 && one < 0.2 * more ? put(more > 1 && one < 0.12 ? mine : small, one * 5 / more, 0.9) : [];
}

/** What frames each set piece (Steve, 2026-12-24: "I want all the dungeons and raids to have this level of detail also"), so none stands
 *  alone on bare floor. In built halls, square to the floor: the hall's own pillars at its back corners, its torches at the front ones, and the
 *  room's own furniture down either side, facing in. In a cave or a ruin: the room's growth and litter gathered round all but its front. */
const courts = new WeakMap<Zone, Map<string, Prop[]>>();
function courtsOf(z: Zone, dg: Cave, D: Dress, plan: Plan): Map<string, Prop[]> {
  const had = courts.get(z);
  if (had) return had;
  const out = new Map<string, Prop[]>(), marks = z.marks ?? [], H = CELL / 2; courts.set(z, out);
  const open = (x: number, y: number) => dg.open.has(`${Math.floor(x / CELL)},${Math.floor(y / CELL)}`);
  const pool = (room: Room, max: number) => floorThings(D, room, max);
  for (const m of marks) {
    if (!m.kind.startsWith('dg_') || plan.rooms.some(l => Math.hypot(l.at.x - m.x, l.at.z - m.z) < m.r + 16)) continue; // (a boss's room has its own round it)
    const { room } = plan.at(Math.floor(m.x / CELL), Math.floor(m.z / CELL)), kin = (t: string) => { const k = madeOf(D.code, `${t}_${room.kin}`); return room.kin && DG_MODEL[k] ? k : madeOf(D.code, t); };
    const put = (kind: string, x: number, y: number, rot: number, scale = 1) => {
      const r = (DG_MODEL[kind]?.r ?? 1) * scale, k = `${Math.floor(x / CELL)},${Math.floor(y / CELL)}`;
      if (!DG_MODEL[kind] || dg.water.has(k) || dg.road?.has(k) || plan.spots(x, y, 9) || dg.torches.some(t => Math.hypot(t.x - x, t.z - y) < 2.2)) return;
      if ([[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]].some(([i, j]) => !open(x + i * Math.min(r, H), y + j * Math.min(r, H)))) return;
      if (marks.some(o => o !== m && Math.hypot(o.x - x, o.z - y) < o.r + r + 1)) return;
      (out.get(k) ?? out.set(k, []).get(k)!).push(...placed(kind, x, y, rot, scale));
    };
    const h = (n: number) => Math.abs(Math.sin(m.x * 12.9898 + m.z * 78.233 + n * 37.719) * 43758.5453) % 1;
    if (D.build === 'halls' || (D.build !== 'rock' && room.indoors)) {
      // (A border let into the floor, whole 4 m lengths of it, with the pillars and torches at its corners.)
      const n = Math.max(2, Math.ceil((m.r * 1.48 + 3) / 4)), a = n * 2, things = pool(room, 2), edge = `dg_${D.code}_inlay`;
      if (DG_MODEL[edge] && room.second !== 'all' && !(room.kin && DG_MODEL[`dg_${D.code}_floor_${room.kin}`])) { // (only on the stone it's cut from, not a garden or a dig)
        const flat = (kind: string, x: number, y: number, rot: number) => { const k = `${Math.floor(x / CELL)},${Math.floor(y / CELL)}`; if (dg.open.has(k) && !dg.water.has(k) && !dg.lava.has(k)) (out.get(k) ?? out.set(k, []).get(k)!).push({ kind, x, z: y, rot, scale: 1, r: 0 }); };
        for (const q of [-1, 1]) for (let i = 0; i < n; i++) { const t = -a + 2 + i * 4; flat(edge, m.x + t, m.z + q * a, 0); flat(edge, m.x + q * a, m.z + t, Math.PI / 2); }
        for (const q of [-1, 1]) for (const j of [-1, 1]) flat(`${edge}_c`, m.x + q * a, m.z + j * a, 0);
      }
      for (const q of [-1, 1]) {
        put(kin('col'), m.x + q * a, m.z - a, 0, 0.85); put(kin('torch'), m.x + q * a, m.z + a, 0);
        if (things.length) { const t = madeOf(D.code, pick(h(1), things)), off = m.r + 1.4 + (DG_MODEL[t]?.r ?? 1); for (const j of [-1, 1]) if ((DG_MODEL[t]?.r ?? 1) < 1.3) put(t, m.x + q * off, m.z + j * 1.7, -q * Math.PI / 2); else if (j > 0) put(t, m.x + q * off, m.z, -q * Math.PI / 2); }
        const w = things.length ? madeOf(D.code, pick(h(2), things)) : '', wr = DG_MODEL[w]?.r ?? 1; if (w) put(w, m.x + q * (Math.min(a, 4) + 0.6), m.z + a + 3 + wr, -q * Math.PI / 2); // (and a pair before it, so you come up between them)
      }
    } else {
      const things = pool(room, 1.8), front = m.rot ?? 0; if (!things.length) continue;
      for (let n = 0; n < 8; n++) {
        const t = (n + h(n) * 0.5) / 8 * Math.PI * 2, d = m.r + 1.1 + h(n + 9) * 1.4;
        if (h(n + 20) < 0.2 || Math.cos(t - front) > 0.55 || Math.cos(t) > 0.8) continue; // (its front and the camera's side are left open)
        put(madeOf(D.code, pick(h(n + 30), things)), m.x + Math.sin(t) * d, m.z + Math.cos(t) * d, h(n + 40) * 6.28, 0.85 + h(n + 50) * 0.35);
      }
    }
  }
  return out;
}

/** A dungeon's floor in one cell, if it lays one there: its room's second floor where the room says. */
function floorOf(dg: Cave, D: Dress, cx: number, cz: number, room: Room, i: number): Prop[] {
  const k = `${cx},${cz}`, laid = !(D.bare || D.build === 'rock');
  if (dg.water.has(k) || dg.soft?.has(k) || !(laid || room.indoors || dg.paved?.has(k))) return [];
  const edge = room.second === 'edge' && AROUND.some(([a, b]) => !dg.open.has(`${cx + a},${cz + b}`));
  const strip = (room.second === 'strip' || room.second === 'carpet') && i === 0, second = room.second === 'all' || room.second === 'carpet' || edge || strip || (room.second === 'spots' && mod(cx, 4) === 0 && mod(cz, 4) === 0);
  const floor = `dg_${D.code}_floor`, plain = strip && DG_MODEL[`${floor}3`] ? `${floor}3` : second ? `${floor}2` : floor, kind = room.kin && DG_MODEL[`${plain}_${room.kin}`] ? `${plain}_${room.kin}` : plain;
  // (Paving out of doors has a kerb where it meets the grass.)
  const kerb = `dg_${D.code}_kerb`, open = (a: number, b: number) => dg.open.has(`${cx + a},${cz + b}`) && !dg.paved?.has(`${cx + a},${cz + b}`), kerbs: Prop[] = laid || room.indoors || !DG_MODEL[kerb] ? [] : ([[0, -1], [1, 0], [-1, 0], [0, 1]] as const).filter(([a, b]) => open(a, b)).map(([a, b]) => ({ kind: kerb, x: (cx + 0.5 + a / 2) * CELL, z: (cz + 0.5 + b / 2) * CELL, rot: Math.atan2(-a, -b), scale: 1, r: 0 }));
  return [...kerbs, { kind, x: (cx + 0.5) * CELL, z: (cz + 0.5) * CELL, rot: D.flags && !strip && !(second && D.flags === 'first') ? mod(cx * 7 + cz * 5 + (cx * cz) % 3, 4) * Math.PI / 2 : 0, scale: 1, r: 0 }];
}
/** The floor alone (under a landmark). */
export function dungeonFloor(z: Zone, dg: Cave, D: Dress, cx: number, cz: number): Prop[] {
  if (!dg.open.has(`${cx},${cz}`)) return [];
  const { room, i } = planOf(z, dg, D).at(cx, cz);
  return floorOf(dg, D, cx, cz, room, i);
}

/** Whether a dungeon lays a floor at a spot. */
export function laidAt(z: Zone, p: Vec): boolean {
  const dg = z.dungeons[0], D = dressOf(z.kind); return !!dg && !!D && dungeonFloor(z, dg, D, Math.floor(p.x / CELL), Math.floor(p.z / CELL)).length > 0;
}

/** A dungeon's scenery for one cell. `mine`: the cell is a landmark's, so it gets its walls and floor but nothing loose. */
export function dungeonProps(z: Zone, dg: Cave, D: Dress, cx: number, cz: number, rnd: () => number, mine = false): Prop[] {
  const k = `${cx},${cz}`, has = (i: number, j: number) => dg.open.has(`${i},${j}`), hot = (i: number, j: number) => dg.lava.has(`${i},${j}`), x = (cx + 0.5) * CELL, zz = (cz + 0.5) * CELL, H = CELL / 2;
  const made = (thing: string) => madeOf(D.code, thing), plan = planOf(z, dg, D);
  if (!has(cx, cz)) return hot(cx, cz) || dg.built.has(k) ? [] : solidProps(dg, D, plan, cx, cz, rnd);
  const { room, i, j } = plan.at(cx, cz), own = (thing: string) => made(room.kin && DG_MODEL[made(`${thing}_${room.kin}`)] ? `${thing}_${room.kin}` : thing), out = floorOf(dg, D, cx, cz, room, i);
  // ---- a boss's own room ----
  for (const l of plan.rooms) {
    if (Math.hypot(l.at.x - x, l.at.z - zz) > 22) continue;
    if (l.lair.floor && Math.floor(l.at.x / CELL) === cx && Math.floor(l.at.z / CELL) === cz) out.push(...placed(made(l.lair.floor), l.at.x, l.at.z, 0));
    if (!mine) for (const [thing, count, off, turn = 'any', from = 0] of l.lair.stand ?? []) for (let n = 0; n < count; n++) {
      const t = n / count * Math.PI * 2 + from * Math.PI / 180, bx = l.at.x + Math.sin(t) * off, bz = l.at.z + Math.cos(t) * off;
      if (Math.floor(bx / CELL) === cx && Math.floor(bz / CELL) === cz && !dg.water.has(k) && !plan.spots(bx, bz, 0)) out.push(...placed(made(thing), bx, bz, turn === 'in' ? t + Math.PI : n * 2.4));
    }
  }
  // ---- what frames a set piece ----
  const court = courtsOf(z, dg, D, plan).get(k); if (court) out.push(...court);
  // ---- its walls ----
  /** Whether the way here is narrow (to 9 cells) with a wide drop on either side: a bridge over it (ui/halls.ts). */
  const causeway = (dx: number, dz: number) => {
    const drop = (from: number) => [0, 1, 2, 3, 4].every(n => !has(cx + dx * (from + Math.sign(from) * n), cz + dz * (from + Math.sign(from) * n)));
    let far = -1; while (far > -9 && has(cx + dx * far, cz + dz * far)) far--;
    return drop(1) && far > -9 && drop(far);
  };
  let wall: readonly [number, number] | undefined;
  for (const [dx, dz] of [[0, -1], [1, 0], [-1, 0], [0, 1]] as const) {
    if (has(cx + dx, cz + dz) || hot(cx + dx, cz + dz)) continue; // (nothing between you and a pool of lava or deep water)
    if (dz !== 1 && !wall) wall = [dx, dz];
    const v = rnd(), south = dz === 1;
    // (Blocks: a wall down the side too, wherever no block of masonry stands there: Steve, 2026-12-25, "Invisible wall".)
    if (!(D.build === 'halls' || (D.build !== 'rock' && room.indoors) || (D.build === 'blocks' && (south || !blockAt(dg, D, cx + dx, cz + dz))))) continue;
    const low = south || (D.build === 'halls' && causeway(dx, dz)) || (D.build === 'blocks' && (!DG_MODEL[made('wall_a')] || (!!dx && has(cx + dx, cz - 1)))); // (a causeway's walls low on both sides, over the drop)
    if (!low && !DG_MODEL[made('wall_a')]) continue; // (blocks with no wall of their own stand bare)
    out.push({ kind: low ? own('low') : made(`wall_${pick(v, [...(room.walls ?? (DG_MODEL[made('wall_c')] ? 'aabc' : 'aab'))])}`), x: x + dx * H, z: zz + dz * H, rot: Math.atan2(-dx, -dz), scale: 1, r: 0, ...(!low && dx ? { sy: SIZE.side } : {}) });
    if (!low && mod(dx ? cz : cx, 3) === 0) out.push({ kind: own('col'), x: x + dx * H + (dz ? H : 0), z: zz + dz * H + (dx ? H : 0), rot: 0, scale: 1, r: 0, ...(dx ? { sy: SIZE.post } : {}) });
  }
  const t = dg.torches.find(q => Math.floor(q.x / CELL) === cx && Math.floor(q.z / CELL) === cz);
  if (t) { out.push({ kind: own('torch'), x: t.x, z: t.z, rot: wall ? Math.atan2(-wall[0], -wall[1]) : 0, scale: 1, r: 0 }); return out; }
  if (mine || court || dg.water.has(k) || (D.bare && !room.indoors && !wall && dg.paved?.has(k))) return out; // (a paved way's kept clear)
  // ---- what's by them ----
  const a = rnd(), b = rnd(), c = rnd();
  if (wall) {
    let odds = a;
    for (const [thing, p] of room.by ?? []) {
      if ((odds -= p * FILL.by) >= 0) continue;
      const deep = Math.min(1.5, (DG_MODEL[made(thing)]?.r ?? 1) * 0.72), at = { x: x + wall[0] * (H - deep) + (wall[1] ? (b - 0.5) * 1.2 : 0), z: zz + wall[1] * (H - deep) + (wall[0] ? (b - 0.5) * 1.2 : 0) };
      if (!plan.spots(at.x, at.z, D.build === 'halls' ? CLEAR.wall : CLEAR.lair)) out.push(...placed(made(thing), at.x, at.z, Math.atan2(-wall[0], -wall[1])));
      return out;
    }
    return out;
  }
  if (plan.rooms.some(l => Math.hypot(l.at.x - x, l.at.z - zz) < CLEAR.lair)) return out; // (a boss's floor has only what his room has)
  // ---- what's out on the floor ----
  if (!AROUND.some(([p, q]) => z.siteClear?.has(`${cx + p},${cz + q}`))) {
    const bays = inBays(D, room), wide = AROUND.every(([p, q]) => has(cx + p, cz + q)), gap = bays ? BAY.size : D.pillars;
    if (wide && !plan.spots(x, zz)) {
      if (!bays) for (const [thing, across, down, dx = 0, dz = 0, turn = 0, run = 1] of room.set ?? []) {
        if (mod(i - dx, across) >= run || mod(j - dz, down) !== 0) continue;
        return [...out, ...placed(made(thing), x, zz, turn === 'any' ? a * 6.28 : turn * Math.PI / 180)];
      }
      if (D.pillars && gap && mod(cx, gap) === 0 && mod(cz, gap) === 0) return [...out, ...placed(own('col'), x, zz, 0)];
    }
    const c = bays ? bayProps(z, dg, D, plan, room, cx, cz, i) : wide && !plan.spots(x, zz) ? heapProps(D, room, cx, cz, x, zz) : [];
    if (c.length) return [...out, ...c];
  }
  let odds = a;
  for (const [thing, p] of D.bits) if ((odds -= p * (D.build === 'halls' ? FILL.bits : FILL.wild)) < 0) { out.push(...placed(made(thing), x + (b - 0.5) * 1.8, zz + (c - 0.5) * 1.8, b * c * 40)); break; }
  return out;
}

/** The way in, where you land (Steve, 2026-12-25): set out in bays like the halls past it, the dungeon's own pillars, torches and furniture where a
 *  settlement would have its stall, tents and stores. Its flight master, his beast's roost and banner stay. */
export function arrivalPieces(town: { x: number; z: number; wide: number; deep: number; pieces: Prop[] }, D: Dress, clear: (x: number, z: number, r: number) => boolean): Prop[] {
  const way = D.way ?? D.plain;
  const own = floorThings(D, way, 1.95), all = own.length > 1 ? own : [...new Set([way, ...D.rooms.map(q => q[1])].flatMap(q => floorThings(D, q, 2.35)))], small = [...floorThings(D, way, 1.15), ...D.bits.map(q => q[0]).filter(t => (DG_MODEL[madeOf(D.code, t)]?.r ?? 9) <= 1.15)], out = town.pieces.filter(p => /^lm_(roost|flag)_/.test(p.kind));
  const put = (thing: string, x: number, z: number, rot: number) => { const kind = madeOf(D.code, thing), r = DG_MODEL[kind]?.r; if (r !== undefined && clear(x, z, r)) out.push(...(thing === 'col' ? placed(kind, x, z, 0) : stood(kind, x, z, rot))); };
  for (const p of town.pieces) if (p.kind.startsWith('t_flag_')) put('torch', p.x, p.z, 0);
  const size = BAY.size * CELL, x0 = town.x - town.wide / 2, z0 = town.z - town.deep / 2;
  for (let i = 0; i <= town.wide / size; i++) for (let j = 0; j <= town.deep / size; j++) {
    if (i && j && i < town.wide / size && j < town.deep / size) put('col', x0 + i * size, z0 + j * size, 0);
    if (i === town.wide / size || j === town.deep / size || !all.length) continue;
    const n = i + j * 3, a = all[n % all.length], b = all[(n + 1) % all.length], c = small.length ? small[n % small.length] : '', turn = D.build === 'halls' ? 0 : n * 1.3; // (nothing square in a cave)
    for (const [what, x, z, face] of GROUPS[n % GROUPS.length]) { const t = what === 'a' ? a : what === 'b' ? b : c; if (t) put(t, x0 + (i + 0.5) * size + x * Math.cos(turn) + z * Math.sin(turn), z0 + (j + 0.5) * size - x * Math.sin(turn) + z * Math.cos(turn), face * Math.PI / 180 + turn); }
  }
  return out;
}

/** Whether a solid cell of a dungeon of blocks has one standing in it: never south of where you walk, to hide you, nor to its north where the dungeon has walls for that. */
const blockAt = (dg: Cave, D: Dress, cx: number, cz: number) => !dg.open.has(`${cx},${cz - 1}`) && (!dg.open.has(`${cx},${cz + 1}`) || !DG_MODEL[madeOf(D.code, 'wall_a')]);
/** What stands in a cell of a dungeon's solid ground: its rock heaped up beside where you walk, or a block of masonry or
 *  a house facing it (a ruin to the south, low, so it never hides you); a second row behind, here and there, then the dark. */
function solidProps(dg: Cave, D: Dress, plan: Plan, cx: number, cz: number, rnd: () => number): Prop[] {
  if (!D.solid) return [];
  const has = (i: number, j: number) => dg.open.has(`${i},${j}`), x = (cx + 0.5) * CELL, z = (cz + 0.5) * CELL, a = rnd(), b = rnd(), c = rnd();
  const near = AROUND.filter(([i, j]) => has(cx + i, cz + j)), kind = `dg_${D.code}_${pick(a, D.solid)}`;
  if (D.build === 'rock') {
    if (!near.length) return [-2, -1, 0, 1, 2].some(i => [-2, -1, 0, 1, 2].some(j => has(cx + i, cz + j))) && b < 0.45 ? [{ kind, x: x + (b - 0.2) * 3, z: z + (c - 0.5) * 3, rot: c * 6.28, scale: SIZE.deep, r: 0 }] : [];
    // (Its front to where you walk.)
    const dx = near.reduce((s, n) => s + n[0], 0), dz = near.reduce((s, n) => s + n[1], 0), face = dx || dz ? Math.atan2(dx, dz) : b * 6.28;
    return [{ kind, x: x + (b - 0.5) * 0.5, z: z + (c - 0.5) * 0.5, rot: face + (c - 0.5) * 0.7, scale: SIZE.rock * (0.92 + b * 0.25), r: 0 }];
  }
  if (!near.length) return D.build === 'houses' && [-2, -1, 0, 1, 2].some(i => [-2, -1, 0, 1, 2].some(j => has(cx + i, cz + j))) && b < 0.5 ? [{ kind, x, z, rot: 0, scale: 1, r: 0 }] : [];
  // (Rooms under a roof have walls round them already: but a corner that's also on a street needs its house.)
  const beside = [[0, 1], [1, 0], [-1, 0], [0, -1]].find(([i, j]) => has(cx + i, cz + j));
  if (D.build === 'houses' && (beside ? AROUND.filter(([i, j]) => (!i || !j) && has(cx + i, cz + j)) : [near[0]]).every(([i, j]) => plan.at(cx + i, cz + j).room.indoors)) return [];
  if (D.build === 'blocks') return !beside || !blockAt(dg, D, cx, cz) ? [] : [{ kind, x, z, rot: 0, scale: 1, r: 0, sy: 0.8 }];
  const south = [-1, 0, 1].some(i => has(cx + i, cz - 1)) && !has(cx, cz + 1); // (south of where you walk: between you and the camera)
  return [{ kind: south ? `dg_${D.code}_${pick(a, ['low', 'low', 'low_b'])}` : kind, x, z, rot: south ? 0 : beside && beside[0] ? Math.atan2(beside[0], beside[1]) : 0, scale: 1, r: 0 }];
}
