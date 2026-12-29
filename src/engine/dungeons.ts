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
  /** Under a roof, in a dungeon that's outdoors or in the rock (walls round it, not houses, and a floor laid). */
  indoors?: boolean;
  /** Its own rock, where the rest of the cave's is another. */
  solid?: string[];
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
  /** What each place has that's its own (Steve, 2026-12-25: "I want the game to feel alive not copy pasted areas"), from pictures of the real
   *  one (docs/dungeon-walkthroughs.md): `thing thing*3 thing! thing~`, each stood once (or so many times) where there's room for it, well apart:
   *  out on the floor, `!` with its back to a wall, `~` in the water. */
  own?: Record<string, string>;
  /** What its way in is furnished as, where that isn't `plain`. */
  way?: Room;
}

export const DRESS: Partial<Record<ZoneId, Dress>> = {
  ...OUT_DRESS, ...NORTH_DRESS, ...RAID_DRESS,
  // ---- caves ----
  ragefire: {
    code: 'rfc', build: 'rock', solid: ['rock_c', 'rock_c', 'rock_d', 'rock_a', 'rock_b'], bits: [['cracks', 0.006], ['spikes', 0.03]],
    plain: { set: [['spire', 6, 6, 2, 2, 'any']], by: [['spikes', 0.16], ['vent', 0.03], ['boulders', 0.1], ['spire', 0.06]] },
    rooms: [
      [["Oggleflint's Rest", 'Trogg Warrens'], { set: [['boulders', 5, 5, 1, 2, 'any']], by: [['spikes', 0.14], ['boulders', 0.12]] }],
      [['The Molten Rise', 'The Burning Hollow', "Taragaman's Maw"], { set: [['vent', 7, 8, 2, 3, 'any'], ['spire', 6, 6, 4, 1, 'any']], by: [['spikes', 0.2], ['spire', 0.1]] }],
      [['Searing Blade Hold', "Jergosh's Circle", "Bazzalan's Ledge"], { set: [['spire', 6, 5, 2, 1, 'any'], ['vent', 6, 5, 5, 3, 'any']], by: [['spikes', 0.12], ['boulders', 0.08]] }],
    ],
    own: {
      'The Cavern Mouth': 'stores! banner boulders', 'The Molten Rise': 'lavafall! melt arch boulders lavafall!', 'Trogg Warrens': 'slab bonefire boulders melt', 'The Burning Hollow': 'melt*2 lavafall! arch spire', 'Ember Nook': 'melt',
      "Oggleflint's Rest": 'bonefire slab boulders melt lavafall!', 'Searing Blade Hold': 'ring stores! banner*2 altar drum tent*2 melt lavafall!', "Taragaman's Maw": 'lavafall! melt*2 altar', "Jergosh's Circle": 'banner*2 ring altar stores! tent lavafall! melt', "Bazzalan's Ledge": 'banner stores! drum melt',
    },
  },
  wailingcaverns: {
    code: 'wc', build: 'rock', solid: ['rock_c', 'rock_d', 'rock_a', 'rock_b'], bits: [['fern', 0.03], ['drip', 0.03], ['moss', 0.03], ['shrooms', 0.015]],
    plain: { set: [['boulders', 6, 6, 1, 3, 'any'], ['moss', 5, 6, 4, 1, 'any']], by: [['fern', 0.12], ['boulders', 0.12], ['reeds', 0.08], ['shrooms', 0.04]] },
    rooms: [
      [['Screaming Gully', "Verdan's Bough", "Dreamer's Rock", "The Serpents' Hollow"], { set: [['fern', 5, 5, 1, 1, 'any'], ['boulders', 7, 6, 4, 3, 'any']], by: [['fern', 0.2], ['reeds', 0.12], ['boulders', 0.08]] }],
      [['Crag of the Everliving', 'The Dripping Fork', "Skum's Wallow", 'The Webbed Dead End'], { set: [['drip', 5, 5, 1, 2, 'any'], ['toadstools', 7, 7, 4, 4, 'any']], by: [['shrooms', 0.1], ['drip', 0.12], ['boulders', 0.1]] }],
    ],
    own: {
      'The Weeping Tunnel': 'archv boulders toadstools', 'Fang Pool': 'tall*3 lilies~ camp', "Kresh's Water": 'reeds*3 horned lilies~*2 geyser', 'Screaming Gully': 'giant tall*2 reeds*3 lilies~*2 camp logbridge', 'Crag of the Everliving': 'geyser*2 archv toadstools*2',
      'The Crocolisk Bank': 'horned reeds*3 geyser toadstools lilies~*2', 'The Coiled Grotto': 'eggs*3 toadstools horned', "Lord Pythas's Den": 'camp tall*3 eggs', 'The Webbed Dead End': 'eggs*2 horned toadstools', "Dreamer's Rock": 'tall*4 camp logbridge', "Verdan's Bough": 'logbridge archv toadstools reeds*2',
      "Lord Serpentis's Terrace": 'tall*3 eggs*2 camp', 'The Dripping Fork': 'archv geyser toadstools', "Skum's Wallow": 'giant geyser reeds*2 lilies~', "The Serpents' Hollow": 'tall*3 camp toadstools eggs',
    },
  },
  cave: {
    code: 'dm', build: 'rock', solid: ['rock_c', 'rock_d', 'rock_a', 'rock_b'], bits: [['planks', 0.03], ['cart', 0.008], ['ore', 0.01]],
    plain: { by: [['frame', 0.1], ['crates', 0.08], ['cart', 0.04], ['ore', 0.04], ['lantern', 0.04]] },
    rooms: [
      [["Miners' Rest", "Rhahk'Zor's Chamber"], { set: [['rails', 1, 40, 0, 0, 90], ['cart', 6, 6, 2, 3, 'any'], ['ore', 7, 6, 4, 1, 'any']], by: [['frame', 0.14], ['ore', 0.07], ['lantern', 0.05]] }],
      [['The Mast Room Way', 'The Winding Shaft'], { set: [['rails', 1, 40, 0, 0, 90]], by: [['frame', 0.2], ['lantern', 0.06], ['cart', 0.05]] }],
      [['The Lumber Hall'], { set: [['planks', 4, 4, 1, 1, 'any'], ['sawhorse', 6, 5, 3, 3]], by: [['sawhorse', 0.1], ['crates', 0.06], ['frame', 0.1]] }],
      [['The Goblin Foundry'], { set: [['cart', 6, 5, 1, 2, 'any'], ['powder', 7, 5, 4, 0], ['ore', 8, 7, 2, 4, 'any']], by: [['powder', 0.08], ['ore', 0.1], ['crates', 0.05]] }],
      [['Ironclad Cove', 'The Iron Deck', "The Smuggler's Beach"], { set: [['cannon', 6, 5, 1, 1, 90], ['balls', 6, 6, 4, 3], ['crates', 7, 6, 5, 2, 'any'], ['nets', 7, 7, 3, 5, 'any']], by: [['crates', 0.1], ['powder', 0.06], ['nets', 0.08], ['lantern', 0.04]] }],
      [['The Defias Hideout'], { set: [['crates', 6, 5, 2, 1, 'any'], ['hammock', 6, 6, 4, 4]], by: [['crates', 0.12], ['powder', 0.04], ['lantern', 0.05]] }],
    ],
    own: {
      'The Defias Hideout': 'table hammock*2 door! vat ribarch', "Miners' Rest": 'barrow hammock anvil', "Rhahk'Zor's Chamber": 'barrow ribarch anvil lantern', 'The Mast Room Way': 'ribarch*2 door! barrow', 'The Lumber Hall': 'sawlog*2 crane pipes! door! gears', 'The Winding Shaft': 'ribarch*2 barrow lantern',
      'The Goblin Foundry': 'pour*3 gears*2 pipes!*2 brewvat*2 anvil*2 powderkeg vat', 'Ironclad Cove': 'crane boat boat~*2 moor~*3 powderkeg door! table', 'The Iron Deck': 'balls powderkeg*2 crane hammock*2 moor~*2', "The Smuggler's Beach": 'boat*2 moor~*3 boat~ crane lantern*2',
    },
  },
  razorfenkraul: {
    code: 'rfk', build: 'rock', bare: true, solid: ['thorn_c', 'thorn_d', 'thorn_a', 'thorn_b'], bits: [['sprig', 0.02], ['gourds', 0.008]],
    plain: { set: [['vine', 6, 6, 2, 1, 'any'], ['reds', 7, 7, 4, 4, 'any']], by: [['vine', 0.08], ['sprig', 0.12], ['gourds', 0.03], ['reds', 0.05]] },
    rooms: [
      [["Overlord Ramtusk's Ground", "Roogug's Stand", 'The Thorn Ring'], { set: [['stakes', 6, 6, 1, 2, 'any'], ['totem', 7, 6, 4, 0, 'any']], by: [['stakes', 0.1], ['gourds', 0.06], ['sprig', 0.12]] }],
      [["Death Speaker's Hollow", 'The Hog Pens', "Willix's Shaft"], { set: [['reds', 6, 6, 1, 2, 'any'], ['stores', 7, 6, 4, 4, 'any']], by: [['stakes', 0.06], ['sprig', 0.14], ['gourds', 0.05]] }],
      [['The Winding Briar', 'The Spirit Thorns', "Charlga's Roots", 'The Sealed Way'], { set: [['vine', 4, 5, 1, 1, 'any'], ['grove', 7, 7, 3, 3, 'any']], by: [['sprig', 0.24], ['reds', 0.08]] }],
    ],
    own: {
      'The Bramble Gate': 'stakes*2 trunk spears!', "Roogug's Stand": 'dome drums crystals*2 spit stores', 'The Hog Pens': 'wallow*2 stores trunk stakes*2', 'The Thorn Ring': 'dome*2 hides spears! drums', "Death Speaker's Hollow": 'dome suncrystal*2 grove trunk', 'Kraul Roost': 'roostbones*3 trunk grove kodo',
      "Overlord Ramtusk's Ground": 'drums spit hides spears! dome stakes', 'The Spirit Thorns': 'crystals suncrystal grove', 'The Winding Briar': 'trunk*2 grove kodo', "Agathelos's Wallow": 'wallow trunk stores', "Charlga's Roots": 'crystals*2 trunk*2 suncrystal grove', "Blind Hunter's Lair": 'roostbones*2 kodo grove', "Willix's Shaft": 'ore*2 suncrystal trunk', 'The Sealed Way': 'trunk crystals suncrystal',
    },
  },
  razorfendowns: {
    code: 'rfd', build: 'rock', solid: ['rock_a', 'rock_a', 'rock_b', 'thorn_a', 'thorn_b'], bits: [['bones', 0.02], ['sprig', 0.03]],
    plain: { set: [['vine', 6, 6, 2, 1, 'any'], ['boulders', 7, 6, 5, 4, 'any']], by: [['fence', 0.08], ['sprig', 0.14], ['boulders', 0.1], ['bones', 0.05]] },
    rooms: [
      [['The Boneyard', 'The Crypt Burrow', 'The Bonewind Way', "Mordresh's Pit"], { set: [['ribs', 6, 6, 2, 1, 'any'], ['bones', 5, 5, 0, 3, 'any']], by: [['bones', 0.18], ['boulders', 0.08]] }],
      [['The Spiral of Thorns', 'Withered Thorns', "Amnennar's Approach"], { set: [['vine', 5, 6, 1, 2, 'any']], by: [['sprig', 0.24], ['boulders', 0.08], ['fence', 0.06]], solid: ['thorn_a', 'thorn_b', 'rock_a'] }],
    ],
    own: {
      "The Caller's Chamber": 'frost*2 corpses wisp*2 idol', 'Withered Thorns': 'bigvine*2 hut*2 wisp*2 heap larder', "Mordresh's Pit": 'heap*2 ribgate wisp*2', 'The Bonewind Way': 'ribgate*2 bigvine wisp boulders heap',
      "Tuten'kash's Gong": 'web_bit*2 eggs*2 drum holding', "Plaguemaw's Hall": 'plague_bit corpses*2 caskets wisp larder', 'The Boneyard': 'heap*3 ribgate corpses wisp*2', 'The Hog Barrow': 'hut*3 spit holding*2 wicker*2 bigvine',
      'The Spiral of Thorns': 'bigvine*3 wisp*2 idol caskets', 'The Webbed Barrow': 'web_bit*4 eggs*3 bigvine corpses', 'The Crypt Burrow': 'larder*3 spit*2 heap wicker', "Amnennar's Approach": 'frost*3 caskets*2 wisp*2 idol',
    },
  },
  // (Three caves in one: orange and gone bad, purple with crystal, then the green valley and its falls.)
  maraudon: {
    code: 'mar', build: 'rock', solid: ['rock_g', 'rock_g2', 'rock_c'], bits: [['fern', 0.03]],
    plain: { set: [['ferns', 7, 6, 2, 1, 'any'], ['rocks', 7, 7, 5, 4, 'any']], by: [['fern', 0.16], ['rocks', 0.1], ['bush', 0.06]] },
    rooms: [
      [['The Orange Crystal Way', "Khan Kolk's Rest", 'The Noxious Bough', "Noxxion's Hollow"], { set: [['orange', 6, 6, 1, 1, 'any'], ['pods', 6, 6, 4, 4, 'any']], by: [['orange', 0.12], ['pods', 0.1], ['caps', 0.06]], solid: ['rock_o', 'rock_o', 'rock_o2'] }],
      [['The Purple Way', 'The Wicked Grotto', "Lord Vyletongue's Court"], { set: [['purple', 6, 6, 1, 1, 'any']], by: [['purple', 0.14], ['pods', 0.05]], solid: ['rock_v', 'rock_v', 'rock_v2'] }],
      [['Earthsong Falls', 'The Thorn Garden', "Celebras's Grove", "Zaetar's Bank", "Zaetar's Grave", "Rotgrip's Wallow"], { set: [['fern', 5, 4, 1, 1, 'any'], ['ferns', 7, 7, 4, 3, 'any']], by: [['fern', 0.22], ['reeds', 0.1], ['bush', 0.08]] }],
    ],
    own: {
      'The Orange Crystal Way': 'ambercrystal*2 podtree*2 caps*2 slime', "Khan Kolk's Rest": 'khanstone*2 podtree caps vylestem bones', 'The Noxious Bough': 'vylestem*3 podtree*2 slime*2 caps*2', "Noxxion's Hollow": 'vylestem*3 slime*2 toxfall caps*2 podtree',
      'The Purple Way': 'purplecrystal*3 khanstone rocks vylehealed', 'The Wicked Grotto': 'satyr_bit*3 purplecrystal*2 bones', "Lord Vyletongue's Court": 'satyr_bit*2 purplecrystal*2 vylestem*2 bones', 'The Poison Falls': 'toxfall*3 vylestem*2 slime rocks*2 arch',
      'Earthsong Falls': 'waterfall*3 rocks*2 bush*2 ferns lily_bit~*3', 'The Thorn Garden': 'bush*3 ferns*2 vylehealed*2 rocks', "Landslide's Shelf": 'giantstone*3 rocks*3 arch ferns', "Celebras's Grove": 'bush*3 ferns*3 vylehealed*2 waterfall',
      "Zaetar's Bank": 'reeds*3 waterfall lily_bit~*4 rocks*2 bush*2', "Rotgrip's Wallow": 'bones*2 reeds*3 lily_bit~*3 rocks*2', "Zaetar's Grave": 'waterfall*2 bush*3 ferns*3 arch rocks*2',
    },
  },
  // ---- halls ----
  shadowfang: {
    code: 'sfk', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.01]],
    plain: { by: [['barrels', 0.08], ['urn', 0.06], ['bones', 0.04]] },
    rooms: [
      [['The Kennels', 'The Holding Cells', "Fenrus's Lair"], { set: [['hay', 4, 4, 1, 1, 'any'], ['bones', 5, 5, 3, 3, 'any']], by: [['hay', 0.16], ['bones', 0.14]] }],
      [['The Stables'], { set: [['hay', 3, 4, 1, 1, 'any']], by: [['hay', 0.24], ['barrels', 0.12]] }],
      [['The West Gallery', 'The Banquet Hall'], { set: [['table', 3, 4, 1, 1]], by: [['barrels', 0.12], ['urn', 0.1]], second: 'strip' }],
      [['The Kitchens'], { set: [['table', 4, 4, 1, 2], ['barrels', 4, 4, 3, 0]], by: [['shelf', 0.2], ['barrels', 0.2]] }],
      [["Commander Springvale's Chapel"], { set: [['bench', 2, 3, 1, 1]], by: [['urn', 0.16]], second: 'strip', walls: 'bbca' }],
      [['The Laboratory', "Arugal's Chamber"], { set: [['shelf', 4, 5, 1, 2, 0, 2]], by: [['shelf', 0.34], ['urn', 0.08]], second: 'all' }],
      [['The Battlements'], { set: [['bed', 3, 4, 1, 1]], by: [['barrels', 0.16]] }],
    ],
    own: {
      'The Kennels': 'kennel!*3 gore trough stall!', 'The Holding Cells': 'kennel!*2 webs! gore stairs', 'The Courtyard': 'trough ballista stall! casks! fleshtree', 'The Stables': 'stall!*4 saddles trough', 'The West Gallery': 'bighearth! feast upturned portrait!*2 candelabra*2',
      'The Kitchens': 'bighearth! larder!*2 block casks!', 'The Banquet Hall': 'feast*2 bighearth! upturned organ! candelabra*2 webs!', "Commander Springvale's Chapel": 'organ! candelabra*2 portrait! webs!', 'The Battlements': 'ballista*2 arms! stairs bed4 wardrobe!', "Fenrus's Lair": 'fleshtree*2 gore*2 upturned webs!', 'The Laboratory': 'alchemy*2 orrery tomes*2 wardrobe!', "Arugal's Chamber": 'orrery alchemy tomes*2 candelabra*2',
    },
  },
  // (A sea cave, with the night elves' temple standing in it only where it still stands: the runs' own pictures, 2026-12-25.)
  blackfathom: {
    code: 'bfd', build: 'rock', solid: ['rock_a', 'rock_b', 'rock_c', 'rock_d'], bits: [['weed', 0.04], ['clam', 0.015], ['fangs', 0.02]],
    plain: { set: [['boulders', 6, 6, 1, 2, 'any'], ['fangs', 6, 7, 4, 4, 'any']], by: [['weed', 0.14], ['boulders', 0.12], ['kelp', 0.08], ['crystal', 0.04]] },
    rooms: [
      [["Ghamoo-ra's Bank", 'The Tidepools', 'The Shallow Way', "The Pool of Ask'ar"], { set: [['coral', 5, 5, 1, 1, 'any'], ['anemone', 6, 6, 3, 3, 'any'], ['kelp', 5, 6, 2, 4, 'any']], by: [['coral', 0.12], ['weed', 0.12], ['kelp', 0.12], ['boulders', 0.08]] }],
      [["Gelihast's Shrine"], { set: [['slop', 5, 5, 1, 1, 'any'], ['kelp', 6, 6, 4, 3, 'any']], by: [['weed', 0.16], ['slop', 0.08], ['boulders', 0.1]] }],
      [['The Moonshrine Sanctum', 'Moonshrine Ruins', "Lady Sarevess's Rest"], { set: [['stump', 5, 5, 2, 2]], by: [['weed', 0.12], ['urns', 0.1], ['coral', 0.04]], second: 'strip', walls: 'aabb', indoors: true }],
    ],
    own: {
      'The Drowned Stair': 'roots boulders wreck kelp', "The Pool of Ask'ar": 'roots crystal*2 shell kelp~*2', "Ghamoo-ra's Bank": 'whale roots shell kelp*2', "Lady Sarevess's Rest": 'urns*2 wreck skullfire', 'The Tidepools': 'shell*2 anemone~ kelp~*3 roots nets',
      "Gelihast's Shrine": 'hut*4 banner*2 nets*2 slop*2', 'The Forgotten Tunnel': 'roots*2 crystal*2 skullfire', 'Moonshrine Ruins': 'hand wreck*2 urns skullfire', 'The Moonshrine Sanctum': 'skullfire*2 urns*2 wreck', 'The Shallow Way': 'whale crystal roots kelp~*2', "Aku'mai's Pool": 'crystal*3 roots*2 hand skullfire',
    },
  },
  stockade: {
    code: 'stk', build: 'halls', flags: true, pillars: 0, bits: [['straw', 0.012]],
    plain: { set: [['bunk', 4, 5, 1, 2, 90], ['cage', 4, 5, 3, 0], ['barrels', 6, 5, 5, 1]], by: [['barrels', 0.16], ['cage', 0.1], ['straw', 0.05]] },
    rooms: [
      [['The Guard Hall', "The Warden's Row"], { set: [['table', 4, 4, 1, 1]], by: [['barrels', 0.22], ['bunk', 0.1]] }],
      [['The Hanging Cells', "Bazil Thredd's Ring", "Kam Deepfury's Cells"], { set: [['stocks', 4, 4, 1, 1]], by: [['barrels', 0.14], ['cage', 0.12]] }],
    ],
    own: {
      'The Guard Hall': 'keys! feast arms!*2 brazier', 'The South Cells': 'pallet!*2 shackled! irons drain', 'The Riot Cells': 'riot*2 dead*2 bunkdown*2', "The Warden's Row": 'keys! arms! brazier irons chop', 'The West Cells': 'shackled!*2 rackt webs! pallet!', 'The Hanging Cells': 'hanging*3 chop dead drain',
      'The West Block': 'riot dead bunkdown pallet!', 'The East Cells': 'pallet!*2 webs! shackled! hanging', "Bazil Thredd's Ring": 'riot*2 feast brazier dead', "Kam Deepfury's Cells": 'rackt chop irons hanging gate!',
    },
  },
  gnomeregan: {
    code: 'gno', build: 'halls', pillars: 7, bits: [['scrap', 0.04]],
    plain: { set: [['barrier', 5, 5, 2, 1], ['drums', 6, 6, 4, 4]], by: [['drums', 0.12], ['scrap', 0.1], ['barrier', 0.05]], second: 'spots' },
    rooms: [
      [['The Dormitory'], { set: [['bunk', 3, 3, 1, 1]], by: [['bunk', 0.2], ['drums', 0.08]] }],
      [['The Engineering Labs', 'The Launch Bay', 'The Waste Pit', 'The Hall of Gears'], { set: [['bench', 4, 4, 1, 1], ['drums', 5, 5, 3, 3, 'any']], by: [['bench', 0.14], ['drums', 0.14]], walls: 'abcc' }],
      [["The Tinkers' Court", 'The Lower Labs', "Grubbis's Tunnel"], { set: [['leak', 6, 6, 1, 2, 'any'], ['scrap', 4, 5, 3, 0, 'any']], by: [['drums', 0.16], ['scrap', 0.14]] }],
    ],
    own: {
      'The Hall of Gears': 'piston*2 boiler belt fan!*2 siren', 'The Clean Zone': 'shower!*3 glass valve emblem!', 'The Dormitory': 'emblem! siren screen! robot', "Grubbis's Tunnel": 'dig*3 muck robot spot', "The Tinkers' Court": 'emblem!*2 console*2 belt glass spot*2',
      'The Engineering Labs': 'blueprints*2 screen! boiler glass*2 console wallpipes!', 'The Launch Bay': 'spot*3 valve*2 fan!*2 screen! belt', 'The Lower Labs': 'piston robot*2 wallpipes!*2 valve muck', 'The Waste Pit': 'console*2 glass*2 siren*2 boiler emblem!',
    },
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
    own: {
      "The Huntsman's Cloister": 'bed*2 stbench*2 houndstat*2 apple', 'The Kennel Yard': 'dogs!*3 bowls*2 hay_bit!*2 houndstat', "Houndmaster's Rest": 'dogs!*2 bowls hearth! houndstat*2 hay_bit!', 'The Reading Cloister': 'bed*2 apple*2 stbench*3 kneel',
      'The Gallery of Treasures': 'plunder*3 kneel*2 portrait!*2 glasswin!', 'The Athenaeum': 'tomes*2 globe desks armchairs ladder!*2 hearth! shelfdown', 'The Restricted Stacks': 'shelfdown*2 tomes*2 ladder!*2 lectern',
      'The Scriptorium': 'desks*3 lectern globe glasswin!*2', "Doan's Study": 'armchairs globe ladder! lectern tomes hearth!',
    },
  },
  scarletarmoury: {
    code: 'sma', build: 'halls', flags: true, pillars: 7, bits: [['crates', 0.012]],
    plain: { set: [['cannon', 6, 6, 2, 2]], by: [['rack', 0.2], ['crates', 0.08], ['cannon', 0.05]], second: 'strip' },
    rooms: [
      [['The Training Ground', 'The Drill Passage'], { set: [['dummy', 3, 4, 1, 1], ['target', 6, 6, 4, 3]], by: [['rack', 0.2], ['target', 0.12]] }],
      [['The Barracks', "The Footman's Hall", "The Hounds' Hall"], { set: [['bunk', 2, 4, 0, 1], ['table', 6, 4, 1, 3]], by: [['rack', 0.12], ['crates', 0.12]] }],
      [['The Hall of Champions', "Herod's Ring"], { set: [['rack', 5, 5, 2, 2]], by: [['rack', 0.24]], second: 'strip', walls: 'abab' }],
    ],
    own: {
      'The Drill Passage': 'lances! banners! armoury!', 'The Training Ground': 'sparring*3 lances!*2 armoury! balls ballista', "The Footman's Hall": 'feast*2 hearth! casks! statue banners!', 'The Barracks': 'beds!*3 armoury! hearth! casks!',
      "The Hounds' Hall": 'dogs!*3 grind casks!', 'The Hall of Champions': 'statue*4 banners!*3 armoury!*2 anvil bellows', "Herod's Ring": 'armoury!*2 banners!*2 lances!',
    },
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
    own: {
      'The Lower Cloister': 'arches*2 planter*2 stbench kneel', 'The Chapel Gardens': 'bed*4 roses*3 stbench*3 kneel planter*2', 'The West Barracks': 'beds!*3 feast arms!*2 wardrobe!', 'The East Barracks': 'beds!*3 arms! wardrobe! feast',
      'The Fountain Court': 'bed*3 roses*2 planter*2 stbench*2', 'The West Walk': 'arches*2 saint planter stbench', 'The East Walk': 'arches*2 kneel planter stbench', 'The Crimson Cathedral': 'saint*2 candelabra*4 organ! font bell',
      "Fairbanks's Chamber": 'altar_bit! kneel wardrobe!', 'The Vestry': 'wardrobe!*2 bell lectern_bit candelabra', 'The High Altar': 'saint*2 candelabra*2 kneel*2',
    },
  },
  // (Roofed from the way in to the cloister; then the burial ground under the sky, a wide paved way down its middle to Honor's Tomb.)
  scarletgraveyard: {
    code: 'smg', build: 'halls', bare: true, bits: [['grave_c', 0.012]], way: { by: [['urn', 0.12], ['tombs', 0.05]] },
    plain: { set: [['grave_a', 2, 3, 0, 1], ['grave_b', 2, 3, 1, 0], ['yew', 7, 7, 3, 2, 'any']], by: [['yew', 0.12], ['urn', 0.05], ['tombs', 0.04]] },
    rooms: [
      [["The Pilgrims' Corridor", 'The Chamber of Atonement', 'The Cloister'], { by: [['urn', 0.12], ['tombs', 0.05]], indoors: true, kin: 'hall', walls: 'dde' }],
      [["The Honor's Tomb", "The Fallen Champion's Rest", "Ironspine's Row"], { set: [['tombs', 3, 3, 1, 1], ['yew', 7, 6, 4, 3, 'any']], by: [['urn', 0.14], ['yew', 0.08]] }],
    ],
    own: {
      "The Pilgrims' Corridor": 'candelabra*2 coals keys!', 'The Chamber of Atonement': 'wheel rackt*2 redcage*2 keys! coals*2 candelabra', 'The Cloister': 'bench*2 cross candelabra', 'The North Plots': 'dug*2 deadtree*3 angel cross*3 wall*2 bench',
      'The South Plots': 'dug*2 deadtree*2 cross*3 vault wall*2 pyre', 'The Forlorn Graveyard': 'angel*2 deadtree*2 cross*2 wall', "Azshir's Grave": 'dug cross angel vault', "The Fallen Champion's Rest": 'angel*2 deadtree wall cross*2',
      "Ironspine's Row": 'dug*2 cross*2 pyre deadtree vault', "The Honor's Tomb": 'angel*2 deadtree*2 cross*2',
    },
  },
  // (The titans' halls, green-floored, and the dig in the red earth through them.)
  uldaman: {
    code: 'uld', build: 'rock', flags: true, pillars: 6, solid: ['rock_a', 'rock_a', 'rock_b'], bits: [['rubble', 0.02]],
    plain: { set: [['dig', 6, 6, 4, 3, 'any'], ['boulders', 7, 7, 1, 5, 'any']], by: [['dig', 0.08], ['rubble', 0.1], ['boulders', 0.1]], kin: 'dig' },
    rooms: [
      [["Baelog's Camp", 'The Hall of the Keepers', 'The South Vault', 'The North Vault', 'The Fallen Vault'], { set: [['rubble', 6, 6, 4, 3, 'any']], by: [['urn', 0.1], ['dig', 0.05], ['rubble', 0.08]], walls: 'aab', indoors: true }],
      [['The Map Room', "Ironaya's Chamber", "The Chamber of Khaz'mul", "The Discs' Vault", 'The Stone Cells'], { set: [['post', 7, 7, 1, 1]], by: [['urn', 0.12], ['post', 0.04]], second: 'edge', walls: 'ab', indoors: true }],
    ],
    own: {
      'The Hall of the Keepers': 'mural!*3 atlas*2 hall circles!', 'The North Vault': 'hall mural! roofs circles!', 'The South Vault': 'hall*2 circles! mural! idolbits', "Baelog's Camp": 'brew digtable mural! hall', 'The Map Room': 'staff roofs*3 mural! circles!',
      'The Fallen Vault': 'hall*2 idolbits roofs circles!', 'The Bat Hollow': 'boulders*2 tent_bit spoil digtable props', 'The Echomok Cavern': 'cart*2 winch digtable spoil props*2 tent_bit boulders*2', "Ironaya's Chamber": 'atlas*2 mural!*2 plate',
      'Stonevault Warrens': 'boulders*3 scorpids tipped props spoil', 'The Scorpid Run': 'scorpids*3 boulders*3 tipped', 'The Obsidian Hollow': 'obsid*4 boulders*2 winch', 'The Stone Cells': 'cells!*4 atlas hall', "Annora's Room": 'digtable brew props boulders',
      'The Shadowforge Way': 'cart*2 tipped dforge props*2 boulders', 'Shadowforge City Gate': 'dforge*2 dbar cart winch', "Galgann's Hearth": 'dbar dforge spoil boulders', "Grimlok's Hold": 'boulders*3 idolbits tipped brew',
      "The Khaz'gor Walk": 'props*2 cart idolbits boulders*2 spoil', "The Chamber of Khaz'mul": 'plate atlas*2 mural!*2 console!', "The Discs' Vault": 'console!*2 circles!*2 atlas',
    },
  },
  zulfarak: {
    code: 'zf', build: 'blocks', solid: ['block', 'block', 'block_b'], bare: true, bits: [['urns', 0.008]],
    plain: { set: [['ruin', 6, 6, 2, 3, 'any'], ['skulls', 8, 7, 5, 1, 'any']], by: [['urns', 0.1], ['skulls', 0.05], ['ruin', 0.05]] },
    rooms: [
      [["The Chief's Ground", 'The Sacred Rise', "Ukorz's Court", "The Prisoners' Stair"], { set: [['col', 5, 5, 2, 2], ['urns', 6, 6, 4, 1, 'any']], by: [['urns', 0.14], ['skulls', 0.08]] }],
    ],
    own: {
      'The Sand Gate': 'snake*2 mask palms skullpile dune', 'The Scarab Ground': 'beetles*3 dune*2 downed coffer', "Theka's Court": 'snake*2 coffer altar_bit dune mask', "The Hexers' Ground": 'voodoo skullpile*2 coffer palms downed',
      "Zum'rah's Graves": 'coffer*2 skullpile dune voodoo', "Antu'sul's Den": 'hut cookpot dune*2 palms cages', "Gahz'rilla's Pool": 'gong palms*3 fisher*2 awning', 'The Sacred Rise': 'altar_bit snake*2 mask*2 skullpile*2',
      "The Prisoners' Stair": 'cages*2 skullpile*2 totem*2 downed', "The Chief's Ground": 'totem*2 hut*2 cookpot awning mask', "Ukorz's Court": 'totem*2 mask skullpile*2 altar_bit',
    },
  },
  sunkentemple: {
    code: 'st', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.012], ['rubble', 0.015]],
    plain: { set: [['slab', 5, 5, 2, 2], ['bones', 8, 7, 5, 3, 'any']], by: [['urns', 0.1], ['moss', 0.12], ['stele', 0.08], ['bones', 0.05]] },
    rooms: [
      [['The Hall of Masks', 'The Hall of Serpents', "Jammal'an's Door"], { set: [['stele', 4, 4, 1, 1]], by: [['idol', 0.14], ['urns', 0.1], ['moss', 0.08]] }],
      [['Sanctum of the Fallen God', "Zolo's Corner", 'The North-West Tomb'], { set: [['hook', 4, 4, 1, 1], ['urns', 5, 5, 3, 3, 'any']], by: [['urns', 0.16], ['hook', 0.08]] }],
      [['The Lower West Hall', 'The Pit of Refuse', 'The Sludge Well'], { set: [['moss', 4, 4, 1, 1, 'any'], ['bones', 6, 6, 2, 3, 'any']], by: [['rubble', 0.14], ['bones', 0.1], ['moss', 0.1]] }],
      [['The Chamber of the Dreamers', 'The Lower East Hall', "The Shade's Chamber"], { set: [['idol', 6, 6, 2, 2]], by: [['moss', 0.14], ['stele', 0.1], ['urns', 0.08]] }],
    ],
    own: {
      'The Hall of Masks': 'mask!*4 eflame*2 urnrow tablet', 'The Hall of Serpents': 'snakepost*4 serpentstone*2 urnrow!', 'The North-West Tomb': 'urnrow!*2 tablet rubbleheap captive', 'Sanctum of the Fallen God': 'captive*2 altarb hexfeast jail!',
      'The Lower West Hall': 'worms*3 roots rubbleheap dragonbones', 'The Chamber of the Dreamers': 'moonwell dragonbones*2 bigfern*3 vinefall', 'The Lower East Hall': 'dragonbones*2 dragonegg*3 bigfern*2 roots font', "Zolo's Corner": 'hexbench hexfeast captive jail!',
      "Jammal'an's Door": 'eflame*2 snakepost*2 altarb mask!*2', "The Shade's Chamber": 'dragonegg*2 font*2 serpentstone vinefall bigfern', 'The Pit of Refuse': 'worms*2 rubbleheap*2 roots jail!', 'The Sludge Well': 'sludge_bit*3 roots rubbleheap tablet',
    },
  },
  blackrockdepths: {
    code: 'brd', build: 'halls', flags: true, pillars: 6, bits: [['ingots', 0.015]],
    plain: { set: [['lamps', 5, 5, 2, 2]], by: [['lamps', 0.1], ['ingots', 0.06], ['keg', 0.06], ['rack', 0.05]] },
    rooms: [
      [['The Prison Gate', 'The Detention Block'], { set: [['cage', 4, 4, 1, 1]], by: [['cage', 0.24]] }],
      [['The Grim Guzzler'], { set: [['table', 3, 4, 1, 1]], by: [['keg', 0.34]] }],
      [['West Garrison'], { set: [['bed', 3, 4, 1, 1], ['table', 6, 4, 2, 3]], by: [['keg', 0.12], ['rack', 0.1]] }],
      [["Fineous's Works", 'The Black Anvil', 'The Manufactory', 'The Lava Causeway', 'The Molten Bridge'], { set: [['anvil', 4, 4, 1, 1], ['ingots', 4, 4, 3, 3, 'any']], by: [['ingots', 0.18], ['rack', 0.12]], second: 'spots', walls: 'abb' }],
      [['The Black Vault'], { set: [['ingots', 2, 3, 0, 1, 'any']], by: [['ingots', 0.4]] }],
      [["The Summoners' Tomb", 'The Shrine of Thaurissan'], { set: [['sarc', 3, 4, 1, 1]], by: [['sarc', 0.12], ['lamps', 0.08]] }],
      [['The Lyceum', 'The Imperial Seat', 'The Ring of Law'], { set: [['pew', 4, 4, 1, 1]], by: [['lamps', 0.14], ['rack', 0.06]], walls: 'abcc' }],
    ],
    own: {
      'The Prison Gate': 'cells!*3 rackt barricade banners!', 'The Detention Block': 'cells!*3 rackt*2 banners!', 'The Ring of Law': 'stands*3 cells banners!*2', 'The Shrine of Thaurissan': 'statue*2 relief!*2 flamering*2',
      'The Black Anvil': 'anvilset*2 bellows grind golemdown moulds', 'The Black Vault': 'vaultdoor*2 safes*3 minecart', 'The Dark Iron Highway': 'statue*2 barricade siege*2 minecart*2 relief!', 'West Garrison': 'beds*3 trophies hearth longfeast',
      "Fineous's Works": 'golem golemdown anvilset pump moulds minecart', 'The Grim Guzzler': 'bar*2 stage longfeast*3 kegstack*2 brawl hearth', "The Summoners' Tomb": 'flamering*3 statue*2 relief!*2', 'The Manufactory': 'golem*2 moulds*2 pump bellows golemdown',
      'The Lava Causeway': 'minecart moulds pump siege flamering', 'The Molten Bridge': 'golem*2 siege barricade flamering', 'The Lyceum': 'flamering*3 relief!*3 statue*2', 'The Imperial Seat': 'statue*4 banners!*3 relief!*2 flamering*2',
    },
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
    own: {
      'The Hordemar Gate': 'tuskgate barricade spikes*2 warbanner*2 spit', "Tazz'Alor": 'bigmush*2 mush*3 totem*2 roots mask!', 'Skitterweb Ledge': 'webbed*3 eggs*3 silkpit mush roots', 'The Lower Stores': 'stores*3 ore anvil armoury!',
      "Butcher's Row": 'larder*2 cook spit stores', "Hearthsinger's Court": 'hexpot totem*2 mask! tent_bit*2 cook', "War Master's Hall": 'armoury!*2 drums totem feast warbanner', "Mother Smolderweb's Nest": 'webbed*3 silkpit*2 eggs*3', 'The Side Cell': 'pens ogrebed',
      'The Armory Way': 'armoury!*3 anvil stores barricade', "Halycon's Kennels": 'wolfden*2 pens larder', "Gizrul's Den": 'wolfden*2 pens hide', "Overlord's Seat": 'warbanner*2 feast drums ogrebed tuskgate', "Crystal Fang's Lair": 'crystals*3 webbed larder',
      "Quartermaster's Hold": 'stores*2 armoury! feast anvil', 'The Lower Barracks': 'tent_bit*3 spit hide*2 feast', "Urok's Doom": 'ogrebed*2 spikes drums cook', 'The Ogre Pens': 'ogrebed*2 pens*2 spit larder',
    },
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
    own: {
      'The Hall of Binding': 'runering*3 chained*2 warbanner', "Emberseer's Altar": 'runering*2 chained*2 dragonstat*2', 'The Rookery': 'nest*4 clutch*3 brokeneggs*2 dragonskel', "Solakar's Watch": 'nest*2 clutch*2 brokeneggs chained',
      "Goraluk's Forge": 'blackforge moulds anvil armoury!*2 stuckarms', 'The Blackrock Stadium': 'stands!*4 arenabones*3 pitgate!*2 stuckarms*2', "Rend's Balcony": 'warbanner*2 stands!*2 drums feast', 'The East Walk': 'armoury! barricade warbanner spikes_bit',
      'The Furnace': 'blackforge*2 moulds*2 anvil stores', "The Beast's Lair": 'dragonskel arenabones chained*2 hide', 'The Hall of Blackhand': 'spit tent*3 cook feast wartable warbanner*2 hide', 'The Spire Stair': 'dragonstat*2 barricade warbanner',
      "Drakkisath's Hall": 'dragonstat*4 nest*2 warbanner*2', 'The Dragonspire Cells': 'chained*2 dragonskel pitgate!*2 brokeneggs', "General's Reach": 'wartable tuskgate armoury! warbanner*2',
    },
  },
  diremauleast: {
    code: 'dme', build: 'halls', flags: true, pillars: 6, bits: [['fern', 0.07], ['root', 0.02]],
    plain: { set: [['stump', 6, 6, 2, 3], ['fern', 4, 4, 0, 1, 'any']], by: [['root', 0.14], ['hedge', 0.12], ['fern', 0.16], ['banner', 0.05]], second: 'spots' },
    rooms: [
      [['The Conservatory', 'The Side Garden', "Alzzin's Glade"], { set: [['planter', 3, 4, 1, 1], ['sapling', 5, 5, 3, 3, 'any'], ['bloom', 7, 6, 2, 3, 'any']], by: [['planter', 0.14], ['fern', 0.24]] }],
      [['The Warpwood Quarter', 'The Overgrown Court', "Lethtendris's Web"], { set: [['bloom', 6, 6, 1, 2, 'any'], ['stump', 6, 6, 4, 4], ['fern', 3, 3, 0, 1, 'any']], by: [['root', 0.28], ['fern', 0.2]] }],
    ],
    own: {
      'The Warpwood Quarter': 'oak*2 rootarch*2 ruin downed trellis toad', "Pusillin's Run": 'imps*2 ruin fountain lamp deadtree', 'The Overgrown Court': 'rootarch*2 downed*2 oak fountain toad*2', "Alzzin's Glade": 'felpool*3 felthorn*3 deadtree*2',
      "Hydrospawn's Hall": 'downed*2 fountain pots*2 rootarch', "Lethtendris's Web": 'webbed*3 silkeggs*3 ruin deadtree', 'The Conservatory': 'appletree*3 planter_bit*2 trellis*2 flowerbed*2 pots stbench', 'The Side Garden': 'appletree flowerbed*2 trellis pots stbench',
    },
  },
  diremaulwest: {
    code: 'dmw', build: 'halls', flags: true, pillars: 5, bits: [['urn', 0.012]],
    plain: { set: [['tree', 6, 6, 2, 2, 'any'], ['banner', 6, 6, 5, 4]], by: [['banner', 0.1], ['urn', 0.08], ['hedge', 0.12], ['statue', 0.05]], second: 'spots' },
    rooms: [
      [["The Athenaeum of Eldre'Thalas", 'The North Gallery'], { set: [['shelf', 4, 3, 0, 1, 0, 2], ['desk', 7, 6, 3, 0]], by: [['shelf', 0.45]], second: 'strip', walls: 'aac' }],
      [['The Court of the Highborne', "Tendris's Bough", 'The Northwest Pylon'], { set: [['tree', 4, 4, 1, 1, 'any'], ['bench', 4, 4, 3, 3]], by: [['hedge', 0.2], ['statue', 0.08], ['bench', 0.12]], second: 'spots' }],
      [["The Prison of Immol'thor", 'The Northern Pylon', 'The South Pylon', 'The Western Pylon'], { set: [['crystal', 5, 5, 2, 2, 'any']], by: [['crystal', 0.06], ['banner', 0.1], ['statue', 0.08]] }],
      [['The Hall of Whispers'], { set: [['statue', 4, 4, 1, 1]], by: [['urn', 0.18], ['banner', 0.06]] }],
    ],
    own: {
      'The Court of the Highborne': 'fountain leafy*2 autumn planter*2 lamp*2 topiary*2', 'The Hall of Whispers': 'beast*2 portal lamp arches*2', 'The North Gallery': 'shelfdown tomes globe armchairs lectern desks',
      'The Northwest Pylon': 'leafy*2 autumn*2 bluecaps*2 planter ruin deadtree', "The Athenaeum of Eldre'Thalas": 'tomes*2 desks*2 globe orrery armchairs shelfdown', "The Prison of Immol'thor": 'wardring*2 pylonm*2 beast*2 ruin',
      'The Northern Pylon': 'bluecaps*2 beast lamp downed ruin', 'The South Pylon': 'bluecaps*2 deadtree arches downed', "Tendris's Bough": 'leafy*2 deadtree bluecaps*2 downed ruin', 'The Western Pylon': 'bluecaps*2 beast wardring arches',
    },
  },
  diremaulnorth: {
    code: 'dmn', build: 'halls', flags: true, pillars: 6, bits: [['bones', 0.012], ['rubble', 0.015]],
    plain: { set: [['furs', 4, 5, 1, 1, 'any'], ['stump', 6, 6, 3, 3]], by: [['clubs', 0.08], ['kegs', 0.08], ['hedge', 0.08], ['rubble', 0.06]] },
    rooms: [
      [['The Gordok Commons', "Stomper Kreeg's Rest"], { set: [['tent', 5, 5, 1, 1], ['table', 5, 5, 3, 3], ['fire', 7, 7, 4, 1]], by: [['kegs', 0.18], ['bones', 0.1]] }],
      [["The Hounds' Stair"], { set: [['bones', 3, 3, 1, 1, 'any'], ['stump', 6, 6, 4, 2]], by: [['bones', 0.24]] }],
      [["King Gordok's Seat", "Captain Kromcrush's Hall", 'The Halls of Gordok'], { set: [['clubs', 5, 5, 1, 1], ['furs', 5, 5, 3, 3, 'any'], ['stump', 7, 7, 5, 2]], by: [['clubs', 0.16], ['kegs', 0.08]] }],
    ],
    own: {
      'The Gordok Commons': 'bonfire hut*2 autumn spit cookpot ogrebed', "Guard Mol'dar's Post": 'clubrack trophy*2 bonfire statuebroke', "Stomper Kreeg's Rest": 'kegs_bit*3 feast ogrebed*2 hut', 'The Halls of Gordok': 'tuskgate drums hides*2 statuebroke downed feast',
      'The Sealed Archive': 'downed*2 statuebroke ruin jail', "Captain Kromcrush's Hall": 'clubrack*2 trophy*2 drums feast', "The Hounds' Stair": 'hounds_bit*3 stonethrow autumn trophy', "King Gordok's Seat": 'trophy*2 bonfire*2 feast hides*2 stonethrow',
    },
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
    own: {
      'The Reliquary': 'tomes globe armchairs portrait!*2 shelfdown', 'The Entry Hall': 'statue*2 candelabra*2 portrait! coffins!', 'The Chamber of Summoning': 'ritual*2 candelabra*2 hands*2 bonewall!', 'The Great Ossuary': 'bonewall!*4 coffins!*2 hands*2 sarcoph',
      'The Viewing Room': 'desks*3 lectern dissect portrait!', 'The Laboratory': 'alchemy*3 dissect*2 vats!*2', "Rattlegore's Hall": 'bonewall!*3 bodies hands*2 candelabra', 'The Hall of Secrets': 'desks tomes*2 shelfdown globe lectern hearth!',
      'The Hall of the Damned': 'hooks*2 vats!*2 dissect*2 bodies', 'The Coven': 'vats! alchemy ritual web_bit*2 bodies', 'The Upper Study': 'armchairs*2 tomes globe hearth! shelfdown portrait!', "Gandling's Study": 'feast tomes lectern candelabra*2 portrait!*2',
      "Ras's Chapel": 'altar! frost*2 statue*2 candelabra*2', 'The Hatchery': 'iceeggs*3 whelpcage*2 dragonskel', 'The Dragon Pens': 'whelpcage*3 dragonskel iceeggs hooks', 'The Shadow Vault': 'sarcoph*2 coffins!*2 statue*2 candelabra*2',
    },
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
    own: {
      "King's Square": 'lamppost*3 wagondown beams*2 housefront signpost', 'Market Row': 'awning*4 wagon trunks lamppost*2 dead', 'Festival Lane': 'awning*2 well_bit lamppost*2 wagondown signpost housefront', 'The Burnt Street': 'housefront*3 beams*3 pyre dead lamppost',
      "Crusaders' Square": 'cannon*2 sandbags*2 pyre*2 wagon lamppost', 'The Scarlet Bastion Gate': 'cannon*2 sandbags*2 lamppost*2 wagon', 'The Hall of Lights': 'saint*4 candelabra*4 kneel*2 altar', 'The Hall of the High Command': 'wartable arms!*2 feast*2 beds!*3',
      'The Crimson Throne Way': 'saint*2 candelabra*3 arms!', "Balnazzar's Chamber": 'felbrazier*2 candelabra*2 dead', "The Elders' Square Gate": 'beams wagondown sandbags lamppost trunks',
    },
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
    own: {
      "Elders' Square": 'housefront*2 deadtree*2 dirt*2 lamppost*2 bodies', 'The Gauntlet': 'plaguecart*2 lamppost*2 ruin wagondown spire*2', "Nerub'enkan's Ziggurat": 'webs*4 eggs*3 spire deadtree',
      "Baroness Anastari's Ziggurat": 'coffins*2 statue*2 deadtree lamppost dirt', 'Slaughter Row': 'hooks*2 choptable*2 bodies*2 plaguecart cauldrons', 'The Ruined Lane': 'housefront*3 wagondown signpost lamppost awning well',
      "Maleki's Ziggurat": 'frost*3 spire*2 gargoyle', 'The Slaughter Gate': 'gargoyle*2 bodies*2 spire*2 cauldrons', 'Slaughter Square': 'hooks*2 choptable bodies*2 cauldrons*2 spire*2', "Rivendare's Hall": 'runeblade coffins!*2 swords*2 gargoyle*2 bodies',
    },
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
/** What people do set out in rows: the rest of a bay's things are missing here, or another there. */
const IN_ROWS = /pew|shelf|desk|bench|bed|cage|sarc|target|cell/;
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
    const luck = bayOf(cx * 7 + Math.round(x), cz * 7 + Math.round(z0), 9), loose = !wide && !IN_ROWS.test(a);
    if (loose && luck < 0.18) continue; // (never quite the same bay twice)
    const thing = wide ? (what === 'b' ? a : what === 'a' ? c : c) : loose && luck > 0.72 && others.length ? pick((luck - 0.72) / 0.28, others) : what === 'a' ? a : what === 'b' ? b : c; if (!thing) continue;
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
    if (D.build === 'halls' || room.indoors) {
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

/** What each place has of its own (`Dress.own`), by cell, and where each stands so nothing loose is put on top of it. Worked out once a zone. */
interface Own { props: Map<string, Prop[]>; near: (x: number, z: number, r: number) => boolean }
const owns = new WeakMap<Zone, Own>();
function ownOf(z: Zone, dg: Cave, D: Dress, plan: Plan): Own {
  const had = owns.get(z);
  if (had) return had;
  const props = new Map<string, Prop[]>(), all: { x: number; z: number; r: number }[] = [], out: Own = { props, near: (x, zz, r) => all.some(o => Math.hypot(o.x - x, o.z - zz) < o.r + r) };
  owns.set(z, out);
  const places = (dg.places ?? []).slice(1).map(p => ({ name: p.name, x: p.x, z: p.z, cells: [] as [number, number][] }));
  if (!D.own || !places.length) return out;
  const wet = (i: number, j: number) => dg.water.has(`${i},${j}`), has = (i: number, j: number) => dg.open.has(`${i},${j}`), hot = (i: number, j: number) => dg.lava.has(`${i},${j}`);
  for (const k of [...dg.open, ...[...dg.water].filter(q => !dg.open.has(q))]) {
    const [cx, cz] = k.split(',').map(Number), x = (cx + 0.5) * CELL, zz = (cz + 0.5) * CELL;
    let b = places[0], bd = Infinity; for (const p of places) { const d = Math.hypot(p.x - x, p.z - zz); if (d < bd) { bd = d; b = p; } }
    if (bd < 60) b.cells.push([cx, cz]);
  }
  for (const p of places) {
    const mine: { x: number; z: number }[] = [];
    for (const word of (D.own[p.name] ?? '').split(' ').filter(Boolean)) {
      const [, thing, way, times] = /^(\w+)([!~]?)(?:\*(\d+))?$/.exec(word)!, kind = madeOf(D.code, thing), r = DG_MODEL[kind]?.r;
      if (r === undefined) continue;
      for (let n = 0; n < Number(times ?? 1); n++) {
        let best: { x: number; z: number; rot: number } | undefined, most = -Infinity;
        for (const [cx, cz] of p.cells) {
          const h = Math.abs(Math.sin(cx * 91.7 + cz * 47.3 + (all.length + 1) * 13.1) * 43758.5453) % 1;
          let x = (cx + 0.5) * CELL, zz = (cz + 0.5) * CELL, rot = (h - 0.5) * (D.build === 'halls' ? 0 : 1.1);
          if (way === '~' ? !wet(cx, cz) : wet(cx, cz) || !has(cx, cz)) continue;
          const reach = Math.ceil((r - 1.6) / CELL);
          if (way === '!') {
            // (Its back to a wall that runs on past both its ends: the north one first, where the camera sees it best.)
            const w = ([[0, -1], [-1, 0], [1, 0]] as const).find(([i, j]) => [-reach, 0, reach].every(q => !has(cx + i + (j ? q : 0), cz + j + (i ? q : 0)) && !hot(cx + i, cz + j) && has(cx + (j ? q : 0), cz + (i ? q : 0))));
            if (!w) continue;
            const off = CELL / 2 - Math.min(r * 0.72, 2.4); x += w[0] * off; zz += w[1] * off; rot = Math.atan2(-w[0], -w[1]);
          } else if (way !== '~' && ![[1, 0], [-1, 0], [0, 1], [0, -1]].every(([i, j]) => Array.from({ length: Math.max(1, reach) }, (_, q) => has(cx + i * (q + 1), cz + j * (q + 1)) && !wet(cx + i * (q + 1), cz + j * (q + 1))).every(Boolean))) continue;
          if (dg.road?.has(`${cx},${cz}`) || dg.deck?.has(`${cx},${cz}`) || dg.torches.some(t => Math.hypot(t.x - x, t.z - zz) < r + 0.8) || plan.spots(x, zz, way === '!' ? CLEAR.wall : CLEAR.lair, r + 1.6)) continue;
          if (z.siteClear?.has(`${cx},${cz}`) || z.marks?.some(m => Math.hypot(m.x - x, m.z - zz) < m.r + r + 0.8) || out.near(x, zz, r + 1.2)) continue;
          const score = Math.min(18, ...mine.map(o => Math.hypot(o.x - x, o.z - zz)), 18) - Math.hypot(p.x - x, p.z - zz) * 0.45 + h * 3 + (way === '!' && rot === 0 ? 5 : 0);
          if (score > most) { most = score; best = { x, z: zz, rot }; }
        }
        if (!best) break;
        const k = `${Math.floor(best.x / CELL)},${Math.floor(best.z / CELL)}`;
        (props.get(k) ?? props.set(k, []).get(k)!).push(...placed(kind, best.x, best.z, best.rot)); all.push({ ...best, r }); mine.push(best);
      }
    }
  }
  return out;
}

/** A dungeon's floor in one cell, if it lays one there: its room's second floor where the room says. */
function floorOf(dg: Cave, D: Dress, cx: number, cz: number, room: Room, i: number): Prop[] {
  const k = `${cx},${cz}`, laid = !(D.bare || D.build === 'rock');
  if (dg.water.has(k) || dg.skirt?.has(k) || dg.soft?.has(k) || !(laid || room.indoors || dg.paved?.has(k))) return [];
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

/** Another floor running out over a cell's own from the cell next to it, `dx`, `dz` away: two floors never meet along a line (Steve 2026-12-28: "make a
 *  rule to never have harsh lines like this"). */
export interface Seam { kind: string; rot: number; dx: number; dz: number }
/** What a cell's floor is, and whether it's a carpet or the like, whose edge is its own. */
interface Lay { room: Room; own?: Prop; kerbed: boolean; strip: boolean }
const lays = new WeakMap<Zone, Map<string, Lay>>();
function layOf(z: Zone, dg: Cave, D: Dress, cx: number, cz: number): Lay {
  let known = lays.get(z); if (!known) lays.set(z, known = new Map());
  const k = `${cx},${cz}`, had = known.get(k); if (had) return had;
  const { room, i } = planOf(z, dg, D).at(cx, cz), all = floorOf(dg, D, cx, cz, room, i), own = all.find(p => !p.kind.endsWith('_kerb'));
  const lay = { room, own, kerbed: all.length > 1, strip: (room.second === 'strip' || room.second === 'carpet') && i === 0 };
  known.set(k, lay); return lay;
}
/** Which floors run out over a cell. Of two that meet the later by name lies over the other, and any over bare ground; not a pattern within one room, a carpet's edge, or
 *  where a kerb is built between. */
export function floorSeams(z: Zone, cx: number, cz: number): Seam[] {
  const dg = z.dungeons[0], D = dressOf(z.kind), out: Seam[] = []; if (!dg || !D) return out;
  const open = (a: number, b: number) => dg.open.has(`${a},${b}`) && !dg.water.has(`${a},${b}`) && !dg.lava.has(`${a},${b}`) && !dg.deck?.has(`${a},${b}`);
  if (!open(cx, cz)) return out;
  const here = layOf(z, dg, D, cx, cz); if (here.strip) return out;
  for (let dx = -1; dx <= 1; dx++) for (let dz = -1; dz <= 1; dz++) {
    if (!dx && !dz || !open(cx + dx, cz + dz) || dx && dz && !open(cx + dx, cz) && !open(cx, cz + dz)) continue;
    const there = layOf(z, dg, D, cx + dx, cz + dz);
    if (!there.own || there.strip || there.own.kind === here.own?.kind || here.own && (there.room === here.room || there.own.kind < here.own.kind) || !here.own && there.kerbed) continue;
    out.push({ kind: there.own.kind, rot: there.own.rot, dx, dz });
  }
  return out;
}

/** Whether a dungeon lays a floor at a spot. */
export function laidAt(z: Zone, p: Vec): boolean {
  const dg = z.dungeons[0], D = dressOf(z.kind); return !!dg && !!D && dungeonFloor(z, dg, D, Math.floor(p.x / CELL), Math.floor(p.z / CELL)).length > 0;
}

/** What's in one cell, but for what the place has of its own. */
function cellProps(z: Zone, dg: Cave, D: Dress, cx: number, cz: number, rnd: () => number, mine: boolean, its: Own): Prop[] {
  const k = `${cx},${cz}`, has = (i: number, j: number) => dg.open.has(`${i},${j}`), hot = (i: number, j: number) => dg.lava.has(`${i},${j}`), x = (cx + 0.5) * CELL, zz = (cz + 0.5) * CELL, H = CELL / 2;
  const made = (thing: string) => madeOf(D.code, thing), plan = planOf(z, dg, D);
  if (dg.deck?.has(k) && (dg.water.has(k) || dg.overLava?.has(k) || dg.overDrop?.has(k) || dg.gully?.has(k))) return []; // (a bridge: nothing on it but its own rails)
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
    if (!(D.build === 'halls' || room.indoors || (D.build === 'blocks' && (south || !blockAt(dg, D, cx + dx, cz + dz))))) continue;
    const low = south || (D.build === 'halls' && causeway(dx, dz)) || (D.build === 'blocks' && (!DG_MODEL[made('wall_a')] || (!!dx && has(cx + dx, cz - 1)))); // (a causeway's walls low on both sides, over the drop)
    if (!low && !DG_MODEL[made('wall_a')]) continue; // (blocks with no wall of their own stand bare)
    out.push({ kind: low ? own('low') : made(`wall_${pick(v, [...(room.walls ?? (DG_MODEL[made('wall_c')] ? 'aabc' : 'aab'))])}`), x: x + dx * H, z: zz + dz * H, rot: Math.atan2(-dx, -dz), scale: 1, r: 0, ...(!low && dx ? { sy: SIZE.side } : {}) });
    if (!low && mod(dx ? cz : cx, 3) === 0) out.push({ kind: own('col'), x: x + dx * H + (dz ? H : 0), z: zz + dz * H + (dx ? H : 0), rot: 0, scale: 1, r: 0, ...(dx ? { sy: SIZE.post } : {}) });
  }
  const t = dg.torches.find(q => Math.floor(q.x / CELL) === cx && Math.floor(q.z / CELL) === cz);
  if (t) { out.push({ kind: own('torch'), x: t.x, z: t.z, rot: wall ? Math.atan2(-wall[0], -wall[1]) : 0, scale: 1, r: 0 }); return out; }
  if (its.near(x, zz, 2.2)) return out; // (what the place has of its own stands clear of the rest)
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

/** A dungeon's scenery for one cell. `mine`: the cell is a landmark's, so it gets its walls and floor but nothing loose. */
export function dungeonProps(z: Zone, dg: Cave, D: Dress, cx: number, cz: number, rnd: () => number, mine = false): Prop[] {
  const own = ownOf(z, dg, D, planOf(z, dg, D)), ours = own.props.get(`${cx},${cz}`);
  return [...cellProps(z, dg, D, cx, cz, rnd, mine, own), ...(ours ?? [])];
}

/** The way in, where you land (Steve, 2026-12-25): set out in bays like the halls past it, the dungeon's own pillars, torches and furniture where a
 *  settlement would have its stall, tents and stores. Its flight master, his beast's roost and banner stay. */
export function arrivalPieces(town: { x: number; z: number; wide: number; deep: number; pieces: Prop[] }, D: Dress, clear: (x: number, z: number, r: number) => boolean): Prop[] {
  const way = D.way ?? D.plain;
  // (What its first few rooms have of their own comes first, so no two dungeons begin alike and no camp is one thing over and over.)
  const first = [...new Set(Object.values(D.own ?? {}).slice(0, 3).join(' ').split(' ').filter(q => q && !q.includes('!')).map(q => q.replace(/[~*].*/, '')))].filter(t => (DG_MODEL[madeOf(D.code, t)]?.r ?? 9) <= 1.95);
  const own = [...first, ...floorThings(D, way, 1.95)], all = own.length > 1 ? own : [...new Set([way, ...D.rooms.map(q => q[1])].flatMap(q => floorThings(D, q, 2.35)))], small = [...floorThings(D, way, 1.15), ...D.bits.map(q => q[0]).filter(t => (DG_MODEL[madeOf(D.code, t)]?.r ?? 9) <= 1.15)], out = town.pieces.filter(p => /^lm_(roost|flag)_/.test(p.kind));
  const put = (thing: string, x: number, z: number, rot: number) => { const kind = madeOf(D.code, thing), r = DG_MODEL[kind]?.r; if (r !== undefined && clear(x, z, r)) out.push(...(thing === 'col' ? placed(kind, x, z, 0) : stood(kind, x, z, rot))); };
  for (const p of town.pieces) if (p.kind.startsWith('t_flag_')) put('torch', p.x, p.z, 0);
  const size = BAY.size * CELL, x0 = town.x - town.wide / 2, z0 = town.z - town.deep / 2;
  for (let i = 0; i <= town.wide / size; i++) for (let j = 0; j <= town.deep / size; j++) {
    if (i && j && i < town.wide / size && j < town.deep / size) put('col', x0 + i * size, z0 + j * size, 0);
    if (i === town.wide / size || j === town.deep / size || !all.length) continue;
    const n = i + j * 3, turn = D.build === 'halls' ? 0 : n * 1.3; // (nothing square in a cave)
    let k = -1;
    for (const [what, x, z, face] of GROUPS[n % GROUPS.length]) { k++; const t = what === 'c' ? (small.length ? small[(n + k) % small.length] : '') : all[(n * 2 + k) % all.length]; if (t) put(t, x0 + (i + 0.5) * size + x * Math.cos(turn) + z * Math.sin(turn), z0 + (j + 0.5) * size - x * Math.sin(turn) + z * Math.cos(turn), face * Math.PI / 180 + turn); }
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
    const by = near.length ? plan.at(cx + near[0][0], cz + near[0][1]).room : undefined;
    if (by?.indoors && near.every(([i, j]) => plan.at(cx + i, cz + j).room.indoors)) return []; // (it has walls)
    if (!near.length) return [-2, -1, 0, 1, 2].some(i => [-2, -1, 0, 1, 2].some(j => has(cx + i, cz + j))) && b < 0.45 ? [{ kind, x: x + (b - 0.2) * 3, z: z + (c - 0.5) * 3, rot: c * 6.28, scale: SIZE.deep, r: 0 }] : [];
    // (Its front to where you walk.)
    const dx = near.reduce((s, n) => s + n[0], 0), dz = near.reduce((s, n) => s + n[1], 0), face = dx || dz ? Math.atan2(dx, dz) : b * 6.28;
    return [{ kind: by?.solid ? `dg_${D.code}_${pick(a, by.solid)}` : kind, x: x + (b - 0.5) * 0.5, z: z + (c - 0.5) * 0.5, rot: face + (c - 0.5) * 0.7, scale: SIZE.rock * (0.92 + b * 0.25), r: 0 }];
  }
  if (!near.length) return D.build === 'houses' && [-2, -1, 0, 1, 2].some(i => [-2, -1, 0, 1, 2].some(j => has(cx + i, cz + j))) && b < 0.5 ? [{ kind, x, z, rot: 0, scale: 1, r: 0 }] : [];
  // (Rooms under a roof have walls round them already: but a corner that's also on a street needs its house.)
  const beside = [[0, 1], [1, 0], [-1, 0], [0, -1]].find(([i, j]) => has(cx + i, cz + j));
  if (D.build === 'houses' && (beside ? AROUND.filter(([i, j]) => (!i || !j) && has(cx + i, cz + j)) : [near[0]]).every(([i, j]) => plan.at(cx + i, cz + j).room.indoors)) return [];
  if (D.build === 'blocks') return !beside || !blockAt(dg, D, cx, cz) ? [] : [{ kind, x, z, rot: 0, scale: 1, r: 0, sy: 0.8 }];
  const south = [-1, 0, 1].some(i => has(cx + i, cz - 1)) && !has(cx, cz + 1); // (south of where you walk: between you and the camera)
  return [{ kind: south ? `dg_${D.code}_${pick(a, ['low', 'low', 'low_b'])}` : kind, x, z, rot: south ? 0 : beside && beside[0] ? Math.atan2(beside[0], beside[1]) : 0, scale: 1, r: 0 }];
}
