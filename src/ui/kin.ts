/** One body for each kind (Steve, 2026-12-24: "Any boss that shares the same race as the player characters should use the same models ...
 *  aside from being scaled up"; "If a human model needs an update it should apply to all"; "If a centaur boss uses the standard centaur
 *  model, ours should too. If they have bespoke armour, appearance etc then we should copy").
 *
 *  Every model below stands on the body named: a player's own figure for a playable race (WEARS), or its kind's standard mob (KIN),
 *  with its own clothes, armour, colours and weapon over it. A body is never built twice: a new human, orc or centaur, boss or not, goes in here.
 *  kin.test.ts holds each to its body's bones, and to the version of it that it was built from (kin.json): change a body, and
 *  the test names everyone to be built again (scripts/kin.mjs). */
export const WEARS: Record<string, string[]> = {
  knight: ['zp_taelan', 'zp_herod', 'zp_vishas', 'zp_renault', 'mastrogonde', 'enslavedservant', 'forgottenpeasant', 'cursedmarine', 'cursedpaladin', 'cursedjusticar', 'condemnedmonk', 'condemnedcleric', 'condemnedacolyte', 'corpseman', 'servitor', 'guardsman', 'tormentedofficer', 'spectralcoat', 'spectralgent', 'ghostlycharcoal', 'ghostlyorange', 'residentspiky', 'residentlong', 'deckhand', 'kirinvar', 'wyrmculthewer', 'tirisfalfarmer', 'deserter', 'dalaranworker', 'apothecary', 'falconer', 'dalronn', 'urom', 'eadric', 'alerius', 'bronjahm', 'zalaphil', 'spellscribe', 'azshir', 'deathsworn', 'forresten', 'minerjohnson', 'krastinov', 'alexei', 'willey', 'malor', 'galford', 'maleki', 'vishas', 'loksey', 'mograine', 'silverlaine', 'springvale', 'lorgusjett', 'dextren', 'fleetdefender', 'scarletinfantry', 'scarletmarksman', 'scarletminer', 'scarletpeasant', 'valroth', 'guardhuman', 'bowhuman', 'arugal', 'bandit', 'banditmage', 'buccaneer', 'caliph', 'crusader', 'cultzealot', 'doane', 'durnholde', 'footpad', 'herod', 'inquisitor', 'lichking', 'naxcult', 'nothh', 'phantomman', 'razuvius', 'romullo', 'shadearan', 'thredd', 'trialknight', 'vancleeve', 'woodbandit', 'lieutenantdrake', 'skarloc'],
  knight_bloodelf: ['convertedelf', 'lorthander', 'guardhighelf', 'bloodelf', 'bloodknight', 'champpaladin', 'demonhunter', 'gathios', 'kaelthas', 'leotheras', 'pathaleon', 'sanguinar', 'tactician', 'telonicus', 'thaladred', 'valanar', 'veras', 'zerevor', 'darkhan', 'selin', 'freywinn'],
  knight_deathless: ['marauderman', 'cursedsailor', 'fairbanks', 'scourgedfootman', 'unyieldingfootman', 'technician', 'visceri', 'falric', 'marduk', 'guarddeathless', 'gravewarden', 'deathknight', 'deathstalker', 'duskdoomsayer', 'gandling', 'heigann', 'helculer', 'marwyn', 'moroess', 'nathanos', 'plaguebrewer', 'putricide', 'teron'],
  knight_draenei: ['colosos', 'jurim', 'auchenai', 'maladaar'],
  knight_dwarf: ['stoutbeard', 'bruegal', 'darkironambassador', 'grebmar', 'stilgiss', 'fineous', 'angerforge', 'argelmach', 'hurley', 'doomrel', 'galgann', 'deepfury', 'guarddwarf', 'gundwarf', 'firebinder', 'irondwarf', 'ironguard', 'ironrunner', 'sjonnir', 'thaurisson'],
  knight_gnome: ['leprousservant', 'ambrose', 'krick', 'guardgnome', 'gnome', 'plaguegnome', 'sparkwright'],
  knight_nightelf: ['torturedruid', 'darnassianscout', 'kalendris', 'cobrahn', 'pythas', 'serpentis', 'tortheldrim'],
  knight_orc: ['kolurg', 'mokra', 'mekthorg', 'gorosh', 'zigris', 'goraluk', 'rend', 'jergosh', 'kelris', 'targorr', 'guardorc', 'shamanorc', 'blackhande', 'champwarlock', 'felorc', 'felorccaster', 'gathilzog', 'gorgrim', 'gurtogg', 'kargath', 'kelidan', 'nekrosk', 'orc', 'orccaster', 'overlord', 'pactenforcer', 'saurfang', 'gargolmar', 'nethekurse', 'porung', 'vorpil'],
  knight_tauren: ['runok', 'loregrain', 'smite', 'guardtauren', 'shamantauren', 'naxxcaptain', 'champwarrior', 'tauren', 'taurencaster'],
  knight_troll: ['servantdrakuru', 'convertedtroll', 'moorabi', 'zultore', 'wushoolay', 'veyzhak', 'zekkis', 'dustwraith', 'voone', 'antusul', 'theka', 'zumrah', 'nekrum', 'sezzziz', 'jammalan', 'akilzon', 'zulmarosh', 'champrogue', 'drakkari', 'drakkarioracle', 'foresttroll', 'foresttrollaxe', 'foresttrollhexer', 'galdarah', 'halazzi', 'icetroll', 'icetrollhexer', 'janalai', 'jindoo', 'malacrass', 'mosscannibal', 'mossflayer', 'nalorakk', 'sandtroll', 'troll', 'trollaxe', 'trollhexer', 'ukorz', 'zuljin'],
  knight_goblin: ['zp_gazlowe', 'zp_ricket', 'zp_umi', 'zp_willix', 'zp_kernobee', 'zp_weegli', 'zp_bijou', 'zp_knot', 'zp_blastwrench', 'zp_revilgaz', 'zp_noggenfogger', 'zp_fuselage', 'ribbly', 'plugger', 'greenskin'],
  mage: ['zp_pamela', 'zp_sally', 'writhingmage', 'corpsewoman', 'servitress', 'spectralblouse', 'spectralblond', 'ghostlyblack', 'ghostlyindigo', 'residentauburn', 'residentdark', 'felcorrupter', 'telestra', 'paletress', 'jandice', 'illucia', 'gerstahn', 'scarletmedic', 'magus', 'argentpriest', 'cultadherent', 'faerlinna', 'julianne', 'necromancer', 'oldcrone', 'shadowmage', 'whitemane'],
  mage_bloodelf: ['surveyor', 'eressea', 'sepethrea', 'lethtendris', 'malicia', 'bowhighelf', 'bloodelfcaster', 'capernian', 'darkmage', 'malande', 'solarian'],
  mage_deathless: ['marauderwoman', 'champpriest'],
  mage_draenei: ['auchenaipriest'],
  mage_nightelf: ['nightelfdruid'],
  mage_orc: ['nagrandspirit', 'hellchanneler', 'hellwarder', 'pactwarlock'],
  mage_troll: ['voshgajin', 'velratha', 'sandtrollhexer', 'arlokk', 'hexx', 'witheredmistress'],
  mage_gnome: ['magegnome'],
  rogue: ['morgaine', 'syreian', 'argent'],
  rogue_nightelf: ['torturedsentinel', 'jedoga', 'jaelyne', 'tsuzee', 'illyanna', 'anacondra', 'duskzealot', 'nightelf'],
  rogue_dwarf: ['lana'],
  rogue_deathless: ['eva'],
  rogue_bloodelf: ['sarannis'],
};

/** Those sat on a mount, on a rig of the beast's own: the player's figure in the saddle (herokit.py's `seated`). */
export const RIDES: Record<string, string> = { scarletcaptain: 'knight', zelliek: 'knight', rivendair: 'knight', rivendere: 'knight', attumenn: 'knight', korthaz: 'knight_dwarf', blaumeuxx: 'mage', mandokirr: 'knight_troll' };

/** Everyone on the standard body of a kind that players can't be (scripts/blender/kinds.py builds the two-legged ones). */
export const KIN: Record<string, string[]> = {
  alythess: ['sironas'],
  arakkoa: ['zp_lakka', 'okrek', 'anzu', 'arakkoamage', 'ikiss'],
  amnennar: ['araj'],
  broken: ['mennu', 'muselek', 'akama', 'zp_akama', 'zp_olum', 'zp_kanai', 'zp_okuno', 'brokenseer'],
  centaur: ['kromzer'],
  corehound: ['lavanthor', 'immolthar', 'chromaggos', 'magmadarr'],
  doomguard: ['omor', 'hellmaw', 'azrethok', 'kazzek'],
  doomwalker: ['felreaver'],
  dreadlord: ['malganis', 'sathrovarr'],
  drakonid: ['epoch', 'baltharus'],
  earthcaller: ['charlgah'],
  celebras: ['zp_remulos'],
  ethereal: ['zp_haramad', 'zp_ythyar', 'xevozz', 'etherealcaster', 'shaffar'],
  felguard: ['taragamon'],
  frostwyrm: ['sindragosa'],
  gnollbrute: ['hogger'],
  grulloc: ['durn'],
  magnataur: ['gormok', 'gortok'],
  quilboar: ['jargba', 'ramtusk'],
  naga: ['sladran', 'kalithresh', 'karathress', 'najentus'],
  nerubian: ['anubarak'],
  ogre: ['brogaz', 'margrom', 'logrosh', 'gorgonoch', 'mojo', 'cyclok', 'lordmagus', 'skarr', 'omrogg', 'blackheart', 'gordokk', 'mugthul', 'rareogre'],
  protodrake: ['razorscale'],
  deathwatcher: ['moragg'],
  colossus: ['ormorok', 'tavarok'],
  moarg: ['themaker', 'gyrokill', 'ironhand'],
  satyr: ['jerrikar', 'illhooff', 'satyrcaster', 'satyrrogue'],
  scalebane: ['drakkisath'],
  valkyr: ['svala', 'eydis', 'fjola'],
  worgen: ['marus'],
  tuskarr: ['zp_orfus'],
  murloc: ['zp_mrglmrgl'],
  lostone: ['zp_kumisha'],
  tendris: ['zp_onu', 'zp_ironbark'],
  succubus: ['zp_nagmara'],
  thorim: ['zp_thorim'],
  freya: ['zp_freya'],
  vrykulmaiden: ['zp_loklira', 'vigdis'],
  vrykul: ['jorfus', 'skadi', 'skarvald', 'bjarngrim', 'ingvar', 'ironvrykul', 'tyrannus', 'vrykulseer', 'ymirjar', 'ymirjarseer', 'ymiron'],
  wyrm: ['cyanigosa', 'eregos', 'halion', 'kalecgos', 'keristrasza', 'malygos', 'nefarion', 'onyxea', 'sartharion', 'vaelastrass', 'valithria'],
};

/** Bosses with a body of their own, as WoW gave them: nothing else in the game is of their kind, or theirs is a different shape from it. */
export const OWN = new Set([
  'akumei', 'alar', 'algalon', 'alythess', 'archaedus', 'archimonde', 'auriaya', 'ayamis', 'brutallus', 'buruu', 'cthunn', 'deathwhisper', 'devourer',
  'entropius', 'festergut', 'feugenn', 'flamewatcher', 'freya', 'glutt', 'grobulus', 'hakkarr', 'hodir', 'icehowl', 'icewatcher', 'celebras', 'hakkaravatar', 'ironaya', 'illidan', 'jaraxxus',
  'kazrogal', 'kelthuzadd', 'kiljaeden', 'kologarn', 'kurinnax', 'lanathel', 'leviathan', 'loken', 'lurkerbelow', 'maexna', 'magtheridonn',
  'maidenvirtue', 'malchezzar', 'marrowgar', 'maulgarr', 'mimiron', 'murmur', 'muru', 'omen', 'ourro', 'patchwerck', 'ragnarros', 'reliquary',
  'skyriss', 'volkhan', 'garfrost', 'krikthir', 'amanitar', 'stonewatcher', 'stormwatcher', 'supremus', 'thadius', 'thalnus', 'tharonja', 'theradris', 'thermaplugg', 'thorim', 'vashj', 'vazruden',
  'baelgar', 'drakos', 'eck', 'steamrigger', 'techbot', 'tendris', 'veklorr', 'veknilosh', 'vezax', 'warpsplinter', 'xt', 'yoggsaron',
]);

/** Everyone drawn at the players' proportions (a smaller head, a little taller and slimmer). */
export const WEARERS = new Set(Object.values(WEARS).flat());
