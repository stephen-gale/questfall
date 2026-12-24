/** One body for each kind (Steve, 2026-12-24: "Any boss that shares the same race as the player characters should use the same models ...
 *  aside from being scaled up"; "If a human model needs an update it should apply to all"; "If a centaur boss uses the standard centaur
 *  model, ours should too. If they have bespoke armour, appearance etc then we should copy").
 *
 *  Every model below stands on the body named: a player's own figure for a playable race (WEARS), or its kind's standard mob (KIN),
 *  with its own clothes, armour, colours and weapon over it. A body is never built twice: a new human, orc or centaur, boss or not, goes in here.
 *  kin.test.ts holds each to its body's bones, and to the version of it that it was built from (kin.json): change a body, and
 *  the test names everyone to be built again (scripts/kin.mjs). */
export const WEARS: Record<string, string[]> = {
  knight: ['arugal', 'caliph', 'doane', 'herod', 'lichking', 'nothh', 'razuvius', 'romullo', 'shadearan', 'thredd', 'trialknight', 'vancleeve'],
  knight_bloodelf: ['bloodelf', 'bloodknight', 'champpaladin', 'demonhunter', 'gathios', 'kaelthas', 'leotheras', 'pathaleon', 'sanguinar', 'tactician', 'telonicus', 'thaladred', 'valanar', 'veras', 'zerevor'],
  knight_deathless: ['gandling', 'heigann', 'helculer', 'marwyn', 'moroess', 'nathanos', 'putricide', 'teron'],
  knight_draenei: ['auchenai', 'maladaar'],
  knight_dwarf: ['sjonnir', 'thaurisson'],
  knight_nightelf: ['tortheldrim'],
  knight_orc: ['blackhande', 'gathilzog', 'gorgrim', 'gurtogg', 'kargath', 'kelidan', 'nekrosk', 'overlord', 'saurfang'],
  knight_troll: ['akilzon', 'galdarah', 'halazzi', 'janalai', 'jindoo', 'malacrass', 'nalorakk', 'ukorz', 'zuljin'],
  mage: ['faerlinna', 'julianne', 'oldcrone', 'whitemane'],
  mage_bloodelf: ['bloodelfcaster', 'capernian', 'darkmage', 'malande', 'solarian'],
  mage_draenei: ['auchenaipriest'],
  mage_troll: ['arlokk', 'hexx'],
};

/** Those sat on a mount, on a rig of the beast's own: the player's figure in the saddle (herokit.py's `seated`). */
export const RIDES: Record<string, string> = { zelliek: 'knight', rivendair: 'knight', rivendere: 'knight', attumenn: 'knight', korthaz: 'knight_dwarf', blaumeuxx: 'mage', mandokirr: 'knight_troll' };

/** Everyone on the standard body of a kind that players can't be (scripts/blender/kinds.py builds the two-legged ones). */
export const KIN: Record<string, string[]> = {
  arakkoa: ['arakkoamage', 'ikiss'],
  amnennar: ['araj'],
  broken: ['akama', 'brokenseer'],
  centaur: ['kromzer'],
  corehound: ['chromaggos', 'magmadarr'],
  doomguard: ['azrethok', 'kazzek'],
  doomwalker: ['felreaver'],
  dreadlord: ['malganis', 'sathrovarr'],
  drakonid: ['baltharus'],
  earthcaller: ['charlgah'],
  ethereal: ['etherealcaster', 'shaffar'],
  felguard: ['taragamon'],
  frostwyrm: ['sindragosa'],
  gnollbrute: ['hogger'],
  grulloc: ['durn'],
  magnataur: ['gormok'],
  naga: ['kalithresh', 'karathress', 'najentus'],
  nerubian: ['anubarak'],
  ogre: ['gordokk', 'mugthul', 'rareogre'],
  protodrake: ['razorscale'],
  satyr: ['illhooff', 'satyrcaster', 'satyrrogue'],
  scalebane: ['drakkisath'],
  valkyr: ['eydis', 'fjola'],
  vrykul: ['ingvar', 'ironvrykul', 'tyrannus', 'vrykulseer', 'ymirjar', 'ymirjarseer', 'ymiron'],
  wyrm: ['cyanigosa', 'eregos', 'halion', 'kalecgos', 'keristrasza', 'malygos', 'nefarion', 'onyxea', 'sartharion', 'vaelastrass'],
};

/** Bosses with a body of their own, as WoW gave them: nothing else in the game is of their kind, or theirs is a different shape from it. */
export const OWN = new Set([
  'akumei', 'alar', 'algalon', 'alythess', 'archaedus', 'archimonde', 'auriaya', 'ayamis', 'brutallus', 'buruu', 'cthunn', 'deathwhisper', 'devourer',
  'entropius', 'festergut', 'feugenn', 'flamewatcher', 'freya', 'glutt', 'grobulus', 'hakkarr', 'hodir', 'icehowl', 'icewatcher', 'illidan', 'jaraxxus',
  'kazrogal', 'kelthuzadd', 'kiljaeden', 'kologarn', 'kurinnax', 'lanathel', 'leviathan', 'loken', 'lurkerbelow', 'maexna', 'magtheridonn',
  'maidenvirtue', 'malchezzar', 'marrowgar', 'maulgarr', 'mimiron', 'murmur', 'muru', 'omen', 'ourro', 'patchwerck', 'ragnarros', 'reliquary',
  'skyriss', 'stonewatcher', 'stormwatcher', 'supremus', 'thadius', 'thalnus', 'tharonja', 'theradris', 'thermaplugg', 'thorim', 'vashj', 'vazruden',
  'veklorr', 'veknilosh', 'vezax', 'warpsplinter', 'xt', 'yoggsaron',
]);

/** Everyone drawn at the players' proportions (a smaller head, a little taller and slimmer). */
export const WEARERS = new Set(Object.values(WEARS).flat());
