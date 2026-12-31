// The Horde's towns in the zones, each built of its own people's buildings (Steve 2026-12-25: "Do a review of horde buildings and
// settlements. Do a census and use visual references"): the orcs' stone inns and burrows, the tauren's tepees and hide tents, the
// trolls' thatched halls, the Forsaken' slate-roofed houses, the clay halls of Outland and the iron holds of Northrend. The census,
// town by town with the pictures: docs/horde-towns.md. The lands round Silvermoon and the draenei's isles
// (2026-12-26) have theirs here too, the Alliance's among them. The models: scripts/blender/lm_pact.py, lm_pact2.py, lm_pact3.py and lm_newtowns.py, and Death's Breach lm_breach.py (`lm_pt_<id>.glb`); a town's piece is
// `t_<home|market|wall|gate|watch|flag>_pt<id>`.
import { ALLIANCE_TALL, ALLIANCE_YARD } from './allianceTowns';
import { SOLIDS } from './capitals/solids';
import { PACT_SOLIDS as OWN_SOLIDS } from './pactSolids';

/** Pieces of Dalaran's, which stand in its settlement too. */
const BORROWED: Record<string, string> = Object.fromEntries(['home_a', 'home_b', 'tavern', 'blacksmith', 'market', 'fountain', 'lamp', 'planter'].map(k => [`dl${k.replace('_', '')}`, `lm_dl_${k}`]));
const PACT_SOLIDS: Record<string, [number, number, number][]> = { ...OWN_SOLIDS, ...Object.fromEntries(Object.entries(BORROWED).map(([k, model]) => [k, SOLIDS[model]])) };
/** The model of a piece, by its id. */
export const modelOf = (id: string) => BORROWED[id] ?? `lm_pt_${id}`;

/** What a town is built of: ids of the models, but for `heart` and `about`, which are any piece's kind. */
export interface Kit {
  /** Its great buildings, the one it's known by first: along the back, facing you. */
  halls: string[];
  homes: string[];
  stall: string;
  /** What stands in the middle, and how wide it's solid (m). */
  heart: [kind: string, r: number];
  /** Its fence and gateway, if it has any. */
  wall?: string; gate?: string;
  /** A length of its wall without a post, by turns with the other. */
  between?: string;
  /** Broken lengths of it, one in four of what's not a gate; and a fallen tower, at every other corner. */
  broken?: string[]; ruined?: string;
  /** Its watchtowers: the first at a corner of its fence, the rest inside. */
  watch?: string[];
  /** A tower at every corner of its wall, and at the ends of its harbour's, the south ones low. */
  corner?: string;
  /** What stands either side of each way in. */
  flag: string;
  /** One of each about the place. */
  about?: [kind: string, r: number][];
  /** Its people's own things, over and over wherever the ground's barest (`YARD`). */
  yard: string[];
  /** Its great buildings face the camera, whichever side of the green they're on. */
  fronts?: boolean;
}
/** What stands about the yards (scripts/blender/lm_pact3.py), and how wide each is solid (m). */
export const YARD: Record<string, number> = { stores: 1.3, hidestores: 1.3, spit: 1.2, tanrack: 1.1, spears: 1, fishrack: 1.2, logpile: 1.2, bones: 0.8, headstones: 1,
  fwlamp: 0.5, fwplanter: 0.8, fwbench: 1.2, fwtopiary: 0.6, trlamp: 0.5, trbarrels: 0.8, azgems: 0.8, azcrates: 1, azscrap: 0.9, aztorch: 0.4, blgems: 0.8, bltorch: 0.4, ebrack: 1.1, ebribs: 2.2, ebtorch: 1, ebcage: 0.8,
  gobcans: 0.8, gobcrates: 0.9, gobmachine: 1.6, gobspot: 0.7, bbgoods: 1.2, bbpile: 0.5, bbshark: 1.7,
  ...Object.fromEntries(['hulampe', 'hulampr', 'hulampd', 'hulampw', 'hulampv', 'hutorch', 'huflag', 'nhlamp', 'nhlamps', 'nhfire', 'nhfires', 'agflag', 'agflags'].map(k => [k, 0.45])),
  hufencee: 1.1, hufenced: 1.1, hufencew: 1.1, nhfence: 1.1, nhfences: 1.1, hugraves: 1.2, hugravesv: 1.2, huhay: 0.9, hubales: 1.1, hustores: 1, hucasks: 1.1, hutrain: 1.3, huarms: 1.2, hucannon: 0.9, nhtarp: 1.2, nhtarps: 1.2, nhcrane: 1.6, nhbarrier: 1.4, nhbarriers: 1.4, nhcoffins: 1.5, nhcoffinss: 1.5, dllamp: 0.45, dlplanter: 0.9, ...ALLIANCE_YARD };
const FIRE: Kit['heart'] = ['lm_org_bonfire', 1.4], PIT: Kit['heart'] = ['lm_firepit', 0.7];
const pt = (id: string, r: number): [string, number] => [`lm_pt_${id}`, r];
const ORC = { yard: ['stores', 'spit', 'spears', 'tanrack', 'logpile', 'bones', 'stores', 'spears'], stall: 'stall', heart: FIRE, flag: 'banner' }, STAKES = { wall: 'stakes', gate: 'gate' };
const TAUREN = { yard: ['tanrack', 'hidestores', 'spit', 'logpile', 'tanrack', 'hidestores', 'spears', 'bones'], stall: 'tstall', heart: pt('drums', 2.2), flag: 'totem' }, HIDE = { wall: 'hidefence', gate: 'tgate' };
const TROLL = { yard: ['fishrack', 'hidestores', 'spit', 'fishrack', 'logpile', 'tanrack', 'bones', 'spears'], stall: 'trolstall', heart: pt('cauldron', 1.6), flag: 'maskpost' };
const BRILL = { yard: ['headstones', 'hidestores', 'logpile', 'headstones'], stall: 'cartstall', heart: pt('gibbet', 1.8), flag: 'dbanner' };
const CLAY = { yard: ['tanrack', 'stores', 'spit', 'bones', 'spears', 'tanrack', 'logpile'], stall: 'stall', heart: FIRE, flag: 'banner' }, IRON = { yard: ['stores', 'spears', 'logpile', 'spit', 'stores', 'spears', 'tanrack'], stall: 'ironstall', heart: FIRE, flag: 'banner', wall: 'ironwall', gate: 'irongate' };
/** The blood elves' two (lm_newtowns.py): Falconwing Square's cream court, and Tranquillien, half of it gone to the Scourge's blight. */
const SQUARE = { yard: ['fwtopiary', 'fwlamp', 'fwplanter', 'fwbench', 'fwtopiary', 'fwplanter', 'fwlamp'], stall: 'fwstall', heart: pt('fwfount', 2.5), flag: 'fwbanner' };
/** The draenei's: the Exodar's hull plates and navy cloth. */
const HULL = { stall: 'azstall', heart: pt('azcrystal', 1.7), flag: 'aztorch' };
/** A blood elves' camp on the draenei's isles: silk tents. */
const SILK: Kit = { ...SQUARE, yard: ['fwlamp', 'fwplanter', 'spears', 'fwlamp', 'fwplanter'], heart: PIT, halls: ['qpavilion'], homes: ['qtent', 'qtent', 'qtent', 'qtent'], about: [['mk_weaponstand', 0.5]] };
/** A scouts' camp in the Alliance's country, where WoW's Horde has no town: tents and burrows round a fire. */
const camp = (fence = false): Kit => ({ ...ORC, heart: PIT, halls: ['barrack'], homes: ['bivouac', 'burrow', 'bivouac', 'burrow', 'bivouac'], about: [pt('warcart', 1.8), ['mk_weaponstand', 0.5]], ...(fence && { ...STAKES, watch: ['campwatch'] }) });

/** The Horde's own towns in WoW, found by both sides (settlements.ts, SETTLES). */
export const SHARED_KITS: Record<string, Kit> = {
  durotar: { ...ORC, ...STAKES, halls: ['inn', 'warhall'], homes: ['orcsmith', 'burrow', 'burrow', 'burrow'], watch: ['watch'], about: [pt('warcart', 1.8)] },
  barrens: { ...ORC, ...STAKES, halls: ['inn', 'orcsmith'], homes: ['belltentm', 'ttepee', 'belltent', 'chicken'], watch: ['watch'], about: [pt('warcart', 1.8)] },
  badlands: { ...ORC, ...STAKES, halls: ['tuskhall'], homes: ['bivouac', 'burrow', 'bivouac', 'bivouac'], watch: ['watch'], about: [pt('warcart', 1.8)] },
  swamp: { ...ORC, ...STAKES, halls: ['boggreat', 'boghall'], homes: ['bogsmith', 'burrow', 'burrow', 'burrow'], watch: ['watch'], about: [pt('warcart', 1.8)] },
  mulgore: { ...TAUREN, halls: ['tepee', 'tlodge'], homes: ['druidtent', 'belltentm', 'huta', 'ttepee', 'hutc', 'chicken'], about: [pt('tmillsmall', 1.1)] },
  canyons: { ...TAUREN, halls: ['tlodge', 'druidtent'], homes: ['ttepee', 'ttepee', 'ttepee'], about: [pt('totem', 0.8), pt('eagle', 1.8)] },
  thousandneedles: { ...TAUREN, heart: pt('totem', 0.8), halls: ['roundtent', 'ttepee'], homes: ['ttepee', 'roundtent', 'ttepee'], about: [pt('drums', 2.2), pt('eagle', 1.8)] },
  forest: { ...TAUREN, ...HIDE, halls: ['tlodge', 'hutbig'], homes: ['roundtent', 'ttepee', 'huta'], about: [pt('eagle', 1.8)] },
  tirisfal: { ...BRILL, halls: ['brillhall', 'huinnd'], homes: ['husmithd', 'hustabled', 'brillhouse', 'crypt'], about: [['hw_post_lantern', 0.2], pt('dbanner', 0.4)] },
  silverpine: { ...BRILL, heart: ['hw_post_lantern', 0.3], halls: ['crypt', 'brillhouse'], homes: ['ridgetent', 'crypt', 'ridgetent'], about: [pt('dbanner', 0.4), pt('gibbet', 1.8)] },
  eversong: { ...SQUARE, wall: 'fwwall', gate: 'fwgate', halls: ['fwinn', 'fwspire'], homes: ['fwhouse', 'fwhouse2', 'fwhouse', 'fwhouse2'], about: [pt('fwbench', 1.2)] },
  ghostlands: { yard: ['trlamp', 'trbarrels', 'headstones', 'trlamp', 'trbarrels', 'logpile'], stall: 'trstall', heart: pt('trheart', 2), flag: 'trbanner', wall: 'trrail', gate: 'trgate', halls: ['trinn', 'trtower'], homes: ['trhouse', 'trhouse2', 'trhouse', 'trhouse2'], about: [pt('trbarrels', 0.8)] },
  azuremyst: { ...HULL, yard: ['azgems', 'azcrates', 'aztorch', 'azscrap', 'azgems', 'azcrates'], halls: ['azinn', 'azhull'], homes: ['azhull', 'aztent', 'aztent2', 'aztent'], about: [pt('azscrap', 0.9)] },
  bloodmyst: { yard: ['blgems', 'azcrates', 'bltorch', 'azscrap', 'blgems', 'azcrates'], stall: 'blstall', heart: pt('blcrystal', 1.7), flag: 'bltorch', halls: ['blpods', 'bltower'], homes: ['blpod', 'bltent', 'blpod', 'bltent'], about: [pt('azscrap', 0.9)] },
  // Death's Breach, the Ebon Blade's, whichever side they were born to.
  enclave: { yard: ['ebrack', 'ebtorch', 'ebcage', 'headstones', 'ebtorch', 'ebrack', 'bones'], stall: 'ebstall', heart: pt('ebfire', 2.2), flag: 'ebflag', halls: ['ebdais', 'ebforge'], homes: ['ebtent', 'ebtent2', 'ebtent', 'ebtent2'], about: [pt('ebribs', 2.2)] },
};
/** The goblins' towns, whichever side finds them (docs/goblin-towns.md; lm_goblin.py, lm_goblin2.py): clay and steel in Tanaris, ice and steel in the
 *  north, pink clay and copper out in the Netherstorm, and Booty Bay's crooked planks and red tiles. */
const clay = (p: string, tank = 'gobtank') => ({ stall: `${p}stall`, wall: `${p}wall`, between: `${p}wall2`, gate: `${p}gate`, fronts: true, flag: 'gobflag', watch: [tank] });
export const GOBLIN_KITS: Record<string, Kit> = {
  jungle: { fronts: true, yard: ['bbgoods', 'bbpile', 'gobcans', 'bbgoods', 'bbpile', 'gobcrates'], stall: 'bbstall', heart: pt('bbshark', 1.7), flag: 'bbpile', halls: ['bbport', 'bbsailor'], homes: ['bbware', 'bbhouse1', 'bbhouse2', 'bbhouse1'] },
  desert: { ...clay('gz'), yard: ['gobcans', 'gobcrates', 'gobmachine', 'gobcans', 'gobcrates'], heart: pt('gzwrench', 1.9), halls: ['gzinn', 'gzcage'], homes: ['gzdome', 'gzvault', 'gzhut', 'gzhut', 'gzdome', 'gzhut'] },
  snow: { ...clay('ev', 'gobtanksnow'), yard: ['gobcrates', 'gobcans', 'gobmachine', 'gobcrates', 'gobcans'], heart: pt('gobmachine', 1.6), halls: ['evobs', 'evinn'], homes: ['evdome', 'evhut', 'evhut', 'evhut'] },
  stormpeaks: { ...clay('k3', 'gobtanksnow'), yard: ['gobcans', 'gobspot', 'gobcrates', 'gobmachine', 'gobcans'], heart: pt('gobmachine', 1.6), halls: ['k3stack', 'k3inn'], homes: ['k3dome', 'k3hut', 'k3hut'], about: [pt('gobspot', 0.7)] },
  netherstorm: { ...clay('a5'), yard: ['gobcans', 'gobmachine', 'gobcrates', 'gobcans', 'gobcrates'], heart: pt('gobmachine', 1.6), halls: ['a5inn', 'a5rocket'], homes: ['a5dome', 'a5vault', 'a5hut', 'a5hut', 'a5dome', 'a5hut', 'a5hut'] },
};
/** The Alliance's Human towns, the Argent Dawn's and Crusade's, and Northrend's (Steve 2026-12-30: "How were these missed?"; docs/human-towns.md; lm_humantowns.py, lm_northtowns.py): the buildings
 *  WoW puts in each, in its own country's colours: Elwynn's blue tiles, Redridge's red, Duskwood's grey slate, Westfall's bleached boards, the violet stone of the Blasted Lands and Outland. */
const human = (lamp: string, stall = 'hupav') => ({ fronts: true, stall, flag: lamp }), wallOf = (d = '') => ({ wall: `huwall${d}`, gate: `hugate${d}`, corner: `huwatch${d}` }), north = (s = '') => ({ fronts: true, stall: 'nhpav', flag: `nhlamp${s}` }), northWall = (s = '') => ({ wall: `nhwall${s}`, between: `nhwallb${s}`, gate: `nhgate${s}` });
const TENTS = { fronts: true, stall: 'hupav', heart: PIT, flag: 'hutorch' }, ARGENT = { fronts: true, stall: 'nhpav', flag: 'agflag' };
export const HUMAN_KITS: Record<string, Kit> = {
  plains: { ...human('hulampe'), yard: ['hulampe', 'hufencee', 'hutrain', 'hustores', 'hulampe', 'huarms', 'hufencee', 'hucasks'], heart: pt('huwell', 1.3), halls: ['huinn', 'husmith'], homes: ['hutwo'], about: [pt('huwagon', 1.6)] },
  westfall: { ...human('hulampw'), yard: ['hufencew', 'hustores', 'huhay', 'hulampw', 'hufencew', 'hubales', 'hutrain', 'hulampw'], heart: pt('huwellw', 1.3), halls: ['senttower', 'humillw'], homes: ['huprison'], about: [pt('huwagon', 1.6), pt('huwaggon', 1.7), pt('huwagon', 1.6)] },
  redridge: { ...human('hulampr'), yard: ['hulampr', 'hucasks', 'hufencee', 'hustores', 'hulampr', 'hugraves', 'hufencee', 'hustores'], heart: pt('huwell', 1.3), halls: ['lakehall', 'huinnr'], homes: ['hutwor', 'hustabler', 'hufarmr', 'hufarmr2', 'hufarmr'], about: [pt('huwagon', 1.6)] },
  haunted: { ...human('hulampd'), yard: ['hulampd', 'hufenced', 'hulampd', 'huhay', 'hufenced', 'hulampd', 'hugraves', 'hustores'], heart: pt('hufount', 2), halls: ['darkhall', 'huinnd'], homes: ['husmithd', 'hutwod', 'hustabled', 'hufarmd', 'hufarmd2', 'hufarmd', 'hufarmd2', 'hufarmd', 'hutwod'], about: [pt('huwell', 1.3)] },
  hillsbrad: { ...human('hulampw'), yard: ['hufencew', 'huhay', 'hulampw', 'huflag', 'hustores', 'hufencew', 'hulampw', 'hucasks'], heart: pt('huwell', 1.3), halls: ['southhall', 'senttower'], homes: ['huinnw', 'hutwow', 'hustablew', 'hufarmw', 'hufarmw2'] },
  wetlands: { ...human('hulampe'), ...wallOf('m'), yard: ['hutorch', 'hustores', 'huarms', 'hulampe', 'hucasks', 'hutorch', 'hustores', 'hutorch'], heart: pt('huwell', 1.3), halls: ['menethilkeep', 'huinn'], homes: ['husmith', 'hutwo', 'hustable', 'hufarm', 'hufarm', 'hufarm'], about: [pt('huballista', 1.4)] },
  dustwallow: { ...human('hulampe'), ...wallOf(), yard: ['hucannon', 'hulampe', 'hustores', 'huarms', 'hutrain', 'hulampe', 'hucannon', 'hucannon'], heart: pt('hufountw', 2), halls: ['foothold', 'hutowerb'], homes: ['huinn', 'husmith', 'humill', 'hutwo', 'hufarm', 'hustable'], about: [pt('huballista', 1.4)] },
  arathi: { ...TENTS, yard: ['hutorch', 'huflag', 'hustores', 'huarms', 'hutorch', 'hutrain', 'hutorch', 'huflag'], halls: ['hurefuge', 'hutentl'], homes: ['hutent', 'hupavarm', 'hutent'], about: [pt('huwagon', 1.6)] },
  alterac: { ...TENTS, yard: ['hutorch', 'huflag', 'hustores', 'huarms', 'hutorch', 'hutorch', 'huflag', 'hustores'], halls: ['hurefugecave', 'hutentl', 'hupavarm'], homes: ['hutent', 'hutent', 'hutent'], about: [pt('huwaggonc', 1.7)] },
  plague: { ...TENTS, yard: ['hugraves', 'hutorch', 'huflag', 'hustores', 'hugraves', 'huarms', 'hutorch', 'hugraves'], heart: pt('huwellw', 1.3), halls: ['huburntd', 'hutentl'], homes: ['hutent', 'hushed'], about: [pt('hucauldron', 1.2), pt('huwaggont', 1.7)] },
  epl: { ...TENTS, yard: ['hutorch', 'hutrain', 'hugraves', 'hustores', 'hutorch', 'huarms', 'hugraves', 'hutorch'], heart: pt('hufount', 2), halls: ['lhchapel', 'hutentl'], homes: ['hutent', 'hupavarm'], about: [pt('huwell', 1.3), pt('huwaggon', 1.7)] },
  peaks: { ...TENTS, yard: ['hutorch', 'hustores', 'huarms', 'hutorch', 'huflag', 'hutorch', 'hustores', 'huarms'], halls: ['morganruin', 'huburntw'], homes: ['huburntd', 'hutentl', 'hushed', 'hutent'] },
  deadwind: { ...human('hulampd'), yard: ['hulampd', 'hufenced', 'hugraves', 'huhay', 'hufenced', 'hulampd', 'hufenced', 'hugraves'], heart: pt('huwellw', 1.3), halls: ['hufarmd', 'huburntd'], homes: ['hushed', 'hutent'], about: [pt('huwagon', 1.6), pt('huwaggonc', 1.7)] },
  crater: { ...TENTS, yard: ['hustores', 'hutorch', 'hucasks', 'huarms', 'hustores', 'hustores', 'hutorch', 'hucasks'], halls: ['hurefugecave', 'hutentl', 'hupavarm'], homes: ['hutent', 'hutent', 'hutent'], about: [pt('huwaggonc', 1.7)] },
  blastedlands: { ...human('hulampv'), ...wallOf('v'), yard: ['hutorch', 'huarms', 'huhay', 'hustores', 'hutorch', 'hutrain', 'hulampv', 'hutorch'], heart: pt('huoubliette', 1.4), halls: ['nethergarde', 'hutowerv'], homes: ['hubarv', 'husmithv', 'hustablev', 'hulanding'], about: [pt('huballista', 1.4), pt('huwaggon', 1.7)] },
  hellfire: { ...human('hulampv'), ...wallOf('h'), yard: ['hugravesv', 'huarms', 'hulampv', 'hustores', 'hutrain', 'hugravesv', 'hutorch', 'hugravesv'], heart: pt('humonument', 1.4), halls: ['honorhold', 'hubarhh'], homes: ['huinnv', 'husmithv', 'hustablev'], about: [pt('huballista', 1.4), pt('huwaggon', 1.7)] },
  terokkar: { ...human('hulampe'), ...wallOf('a'), ruined: 'huwatchda', yard: ['hulampe', 'huarms', 'hustores', 'hutrain', 'hulampe', 'hucasks', 'hulampe', 'huarms'], heart: pt('huwell', 1.3), halls: ['allerian', 'huallhall'], homes: ['husmith', 'huelf'], about: [pt('huballista', 1.4), pt('huwagon', 1.6)] },
  borean: { ...north(), ...northWall(), yard: ['nhtarp', 'hucannon', 'nhlamp', 'nhcrane', 'nhfence', 'nhtarp', 'nhlamp', 'nhtarp'], heart: pt('huwell', 1.3), halls: ['nhkeep', 'nhinn'], homes: ['nhstable', 'nhframe', 'nhpavarm'], watch: ['nhtower'] },
  howlingfjord: { ...north(), ...northWall(), yard: ['hucannon', 'nhtarp', 'nhbarrier', 'nhlamp', 'hucannon', 'nhtarp', 'nhfence', 'hucannon'], heart: PIT, halls: ['nhtower', 'nhinn'], homes: ['nhruin', 'nhtent', 'nhtent'] },
  dragonblight: { ...north('s'), ...northWall('s'), broken: ['nhwallds', 'nhwalles'], corner: 'nhtowers', yard: ['nhlamps', 'nhcoffinss', 'hucannon', 'nhfences', 'nhbarriers', 'nhfires', 'nhtarps', 'nhlamps'], heart: pt('huwellw', 1.3), halls: ['nhkeeps', 'nhinns', 'nhalls'], homes: ['nhcrypts', 'nhouse2s', 'nhouse3s', 'nhouse1s', 'nhstables', 'nhruins', 'huelf', 'nhruins', 'nhstables'], watch: ['nhtowers'] },
  grizzly: { ...north(), yard: ['nhfence', 'hubales', 'nhlamp', 'nhcoffins', 'nhfence', 'hucasks', 'nhtarp', 'nhfence'], heart: PIT, halls: ['amberpine', 'nhtent'], homes: ['nhpavarm', 'nhtent'], about: [pt('huwaggon', 1.7)] },
  zuldrak: { ...ARGENT, yard: ['nhfire', 'agflag', 'hutrain', 'nhtarp', 'nhfire', 'huarms', 'agflag', 'nhfire'], heart: PIT, halls: ['argentstand', 'hutentl'], homes: ['agtent', 'agtent', 'hutent', 'agtent'], about: [pt('huballista', 1.4), pt('huwaggonc', 1.7)] },
  sholazar: { ...TENTS, stall: 'nhpav', yard: ['hustores', 'hutorch', 'hucasks', 'hutorch', 'nhtarp', 'hustores', 'hutorch', 'hucasks'], halls: ['nhwreck', 'nhpavarm'], homes: ['nhtent', 'nhpavarm', 'nhtent'], about: [pt('nhtrophies', 1.4)] },
  icecrown: { ...ARGENT, wall: 'agwall', between: 'agwallb', gate: 'aggate', corner: 'agwatch', flag: 'agflags', yard: ['nhbarriers', 'agflags', 'nhcoffinss', 'nhfires', 'nhtarps', 'agflags', 'nhbarriers', 'nhbarriers'], heart: PIT, halls: ['agwatch', 'nhtents'], homes: ['agtents', 'agtents', 'agtents', 'nhpavarm'], about: [pt('huballista', 1.4)] },
  crystalsong: { fronts: true, stall: 'dlmarket', flag: 'dllamp', yard: ['dllamp', 'dlplanter', 'dlplanter', 'dllamp', 'dlplanter', 'dllamp', 'dlplanter', 'dlplanter'], heart: ['lm_dl_fountain', 2.7], halls: ['violetcitadel', 'dltavern'], homes: ['dlhomea', 'dlhomeb', 'dlblacksmith', 'dlhomea'] },
  wintergrasp: { ...north('s'), flag: 'nhfires', yard: ['nhbarriers', 'huflag', 'nhfires', 'nhtarps', 'nhbarriers', 'nhcoffinss', 'nhbarriers', 'huflag'], heart: PIT, halls: ['nhtents', 'nhpavarm'], homes: ['nhtents', 'nhatents', 'nhatents', 'nhatents'] },
};
/** The same of its towns in the Horde's country (maps/pact.ts, CAMPS): Ambermill's mages in Duskwood's houses, Northwatch Hold's white wall, and two scouts' camps. */
const ELVEN_CAMP: Kit = { fronts: true, stall: 'nestall', heart: PIT, flag: 'nelamp', yard: ['nelamp', 'necrates', 'neroost', 'nepots', 'nelamp', 'netarget', 'necrates', 'nerune'], halls: ['netentw', 'netent'], homes: ['netent', 'netentw', 'netent', 'netentw', 'netentw', 'netent'] };
export const HUMAN_CAMPS: Record<string, Kit> = {
  silverpine: { ...human('hulampd'), yard: ['hulampd', 'hufenced', 'huhay', 'hulampd', 'hustores', 'hufenced', 'hulampd', 'hufenced'], heart: pt('huwell', 1.3), halls: ['darkhall', 'hustabled'], homes: ['hutwod', 'hufarmd', 'huburntd', 'hufarmd2', 'hutwod', 'hustabled'] },
  barrens: { ...human('hulampw'), ...wallOf('m'), yard: ['hucannon', 'huarms', 'hulampw', 'hutrain', 'hustores', 'hutorch', 'hucannon', 'huarms'], heart: pt('huwell', 1.3), halls: ['hutowerb', 'senttower'], homes: ['husmith', 'hustablew', 'senttower'], about: [pt('huballista', 1.4)] },
  durotar: { ...TENTS, yard: ['hucannon', 'hutorch', 'hustores', 'huarms', 'hutrain', 'hucannon', 'hutorch', 'hustores'], halls: ['morganruin', 'hutentl'], homes: ['hutent', 'hupavarm', 'hutent', 'morganruin'], about: [pt('huflag', 0.5)] },
  tirisfal: { ...TENTS, yard: ['hutorch', 'hustores', 'huarms', 'hutorch', 'hutorch', 'hustores', 'huarms', 'hutorch'], halls: ['hutentl', 'hupavarm'], homes: ['hutent', 'hutent'], about: [pt('huwaggonc', 1.7)] },
  // (The Broken's huts: lm_harborage.py. The rest nobody can visit yet: camps of tents.)
  swamp: { fronts: true, stall: 'nhpav', heart: PIT, flag: 'hutorch', yard: ['hidestores', 'hutorch', 'spit', 'telgems', 'logpile', 'hutorch', 'hidestores', 'tanrack'], halls: ['drhood', 'drhut'], homes: ['drhut', 'hutent'] },
  badlands: { ...TENTS, yard: ['hutorch', 'dwbarrow', 'hustores', 'dwkegs', 'hutorch', 'huarms', 'dwbarrow', 'hustores'], halls: ['hutentl', 'titent'], homes: ['hutent', 'titent', 'hutent'] },
  mulgore: { ...TENTS, yard: ['hutorch', 'dwbarrow', 'hustores', 'dwkegs', 'hutorch', 'huarms', 'dwbarrow', 'hustores'], halls: ['hutentl', 'titent'], homes: ['hutent', 'titent', 'hutent'] },
  eversong: { ...ELVEN_CAMP }, ghostlands: { ...ELVEN_CAMP },
};
/** His own where the Alliance has another (maps/pact.ts). */
export const PACT_KITS: Record<string, Kit> = {
  hillsbrad: { ...BRILL, halls: ['brillchapel', 'hutwod'], homes: ['brillhouse', 'brillhouse', 'hustabled'], about: [pt('dbanner', 0.4)] },
  plague: { ...BRILL, wall: 'spikebar', gate: 'bargate', heart: pt('cauldron', 1.6), halls: ['ridgetent', 'crypt'], homes: ['ridgetent', 'ridgetent', 'ridgetent', 'ridgetent'], about: [pt('gibbet', 1.8), pt('dbanner', 0.4), pt('vatwagon', 1.8)] },
  howlingfjord: { yard: BRILL.yard, stall: 'gothstall', heart: pt('vatwagon', 2), flag: 'dbanner', wall: 'gothwall', gate: 'gothgate', halls: ['gothinn', 'gothapoth'], homes: ['gothhouse', 'gothgaz', 'ridgetent'], watch: ['gothtower', 'gothpost'], about: [pt('dbanner', 0.4)] },
  arathi: { ...ORC, ...STAKES, halls: ['campinn', 'hurefuge'], homes: ['barrack', 'barrack', 'bivouac'], watch: ['campwatch', 'campwatch', 'campwatch'], about: [pt('warcart', 1.8)] },
  alterac: { ...ORC, halls: ['frostkeep', 'frosthut'], homes: ['frosthut', 'burrow', 'frosthut', 'bivouac'], watch: ['campwatch'], about: [pt('warcart', 1.8)] },
  hinterlands: { ...TROLL, halls: ['trolhall', 'trolmall'], homes: ['trolhut', 'patchtent', 'patchtent'], about: [pt('maskpost', 0.6)] },
  desolace: { ...TROLL, halls: ['trolhall', 'trolmall'], homes: ['trolmall', 'trolhut', 'trolhut', 'trolhut', 'trolhut'], about: [pt('maskpost', 0.6), pt('drums', 2.2)] },
  zangarmarsh: { ...TROLL, wall: 'tuskfence', gate: 'trolgate', halls: ['trolhall', 'zanghold'], homes: ['zanghold', 'trolhut', 'trolhut', 'trolhut'], about: [pt('maskpost', 0.6)] },
  peaks: { ...ORC, halls: ['cragden'], homes: ['bivouac', 'burrow', 'bivouac', 'burrow'], about: [pt('warcart', 1.8)] },
  moonwood: { ...ORC, ...STAKES, halls: ['inn', 'orchut'], homes: ['bivouac', 'burrow', 'bivouac'], watch: ['watch', 'watch', 'watch'], about: [pt('warcart', 1.8)] },
  dustwallow: { ...ORC, ...STAKES, halls: ['ogremound', 'ogremound'], homes: ['burrow', 'bivouac', 'burrow', 'bivouac'], watch: ['ogrewatch'], about: [pt('drums', 2.2)] },
  cove: { ...ORC, halls: ['barrack', 'campinn'], homes: ['burrow', 'bivouac', 'burrow', 'bivouac'], watch: ['campwatch'], about: [pt('warcart', 1.8)] },
  felwood: { ...TAUREN, halls: ['ttepee'], homes: ['ttepee', 'bivouac', 'ttepee'], about: [pt('totem', 0.8)] },
  jungle: { ...ORC, ...STAKES, halls: ['zeptower', 'orcsmith'], homes: ['bivouac', 'burrow', 'bivouac'], watch: ['watch', 'watch'], about: [pt('warcart', 1.8)] },
  hellfire: { ...ORC, ...STAKES, halls: ['inn', 'warhall'], homes: ['magetower', 'orcsmith', 'kennel'], watch: ['watch', 'watch'], about: [pt('warcart', 1.8), pt('drums', 2.2)] },
  terokkar: { ...CLAY, ...STAKES, halls: ['clayhall', 'clayhut'], homes: ['claysmall', 'bivouac', 'claysmall'], watch: ['claywatch', 'claywatch'], about: [pt('warcart', 1.8)] },
  nagrand: { ...CLAY, ...STAKES, halls: ['clayhall', 'claymill'], homes: ['clayfarm', 'clayhut', 'clayfarm', 'clayhut', 'clayhut', 'claysmall', 'claysmall', 'claysmall', 'claysmall', 'claysmall'], watch: ['claywatch', 'claywatch', 'claywatch', 'claywatch'], about: [pt('drums', 2.2), pt('totem', 0.8)] },
  bladesedge: { ...CLAY, ...STAKES, halls: ['clayhall', 'claymill'], homes: ['clayhut', 'clayfarm', 'bivouac'], watch: ['claywatch', 'claywatch'], about: [pt('warcart', 1.8), pt('drums', 2.2)] },
  shadowmoon: { ...ORC, ...STAKES, halls: ['magetower', 'twostorey'], homes: ['orcsmith', 'kennel', 'pigfarm'], watch: ['watch'], about: [pt('ebribs', 2.2), pt('warcart', 1.8)] },
  borean: { ...IRON, halls: ['ironhold', 'ironhovel'], homes: ['ironhovel', 'bivouac', 'ironhovel', 'bivouac'], watch: ['irontower'], about: [pt('warcart', 1.8)] },
  dragonblight: { ...IRON, halls: ['ironbarr'], homes: ['bivouac', 'bivouac', 'bivouac'], watch: ['irontower', 'irontower'], about: [pt('warcart', 1.8)] },
  grizzly: { ...IRON, halls: ['ironbarr', 'ironhovel'], homes: ['ironhovel', 'bivouac', 'bivouac'], watch: ['irontower'], about: [pt('warcart', 1.8)] },
  wintergrasp: { ...IRON, halls: ['ironhold', 'ironhovel'], homes: ['bivouac', 'bivouac', 'bivouac'], watch: ['irontower'], about: [pt('warcart', 1.8), ['mk_weaponstand', 0.5]] },
  ...Object.fromEntries(['plains', 'westfall', 'redridge', 'haunted', 'dunmorogh', 'lochmodan', 'teldrassil', 'darkshore', 'deadwind'].map(k => [k, camp()])), wetlands: camp(true), blastedlands: camp(true), azuremyst: SILK, bloodmyst: SILK,
};

/** The ones tall enough to hide what's behind them (over 6 m): only ever along the back of the town. */
const TALL = new Set([...ALLIANCE_TALL, 'hurefugecave', 'bbport', 'bbsailor', 'evobs', 'k3stack', 'a5rocket', 'inn', 'warhall', 'tepee', 'zeptower', 'watch', 'brillhall', 'brillchapel', 'gothinn', 'gothtower', 'gothpost', 'ironhold', 'irontower', 'trolhall', 'cragden', 'campinn', 'campwatch', 'frostkeep', 'ogrewatch', 'fwinn', 'fwspire', 'trinn', 'trtower', 'bltower', 'ebdais',
  'senttower', 'lakehall', 'darkhall', 'southhall', 'menethilkeep', 'foothold', 'nethergarde', 'lhchapel', 'thoriumtower', 'morganruin', 'dolanaar', 'auberdine', 'nighthaven', 'astranaar', 'sanctuary', 'nijeltower', 'cenhold', 'cenrefuge', 'feathermoon', 'sylvanaar', 'thalanaar',
  'honorhold', 'allerian', 'telaar', 'amberpine', 'argentstand', 'violetcitadel',
  'magetower', 'twostorey', 'boggreat', 'chicken', 'hutbig', 'trolmall', 'zanghold', 'ironbarr', 'gothhouse', 'gothapoth', 'hubarv', 'hubarhh', 'hutowerb', 'hutowerv', 'huallhall', 'nhkeep', 'nhkeeps', 'nhalls', 'nhtower', 'nhtowers', 'agwatch']);
export const isTall = (id: string) => TALL.has(id);
const idOf = (kind: string) => /^(?:t_[a-z]+_pt|lm_pt_)(\w+)$/.exec(kind)?.[1] ?? '';
/** The model of one of their pieces (ui/world.ts). */
export const pactModel = (kind: string) => (/^t_[a-z]+_pt\w+$/.test(kind) ? modelOf(idOf(kind)) : undefined);
/** What's solid of one ([x, z toward the door, r], m), and how far in front of its middle its door is. */
export const pactSolids = (kind: string) => PACT_SOLIDS[idOf(kind)] ?? [];
export const pactDoor = (kind: string): number | undefined => {
  const s = PACT_SOLIDS[idOf(kind)];
  if (!s) return undefined;
  const mid = s.filter(([x]) => Math.abs(x) < 1.2); // (or, with its door to one side, whatever reaches the middle)
  const near = mid.length ? mid : s.filter(([x, , r]) => Math.abs(x) < r);
  return Math.max(...(near.length ? near : s).map(([, z, r]) => z + r)); // (open all round, a gazebo: its posts)
};
/** How much room one takes (m, from its middle). */
export const pactRoom = (id: string) => Math.max(...PACT_SOLIDS[id].map(([x, z, r]) => Math.max(Math.abs(x), Math.abs(z)) + r));
