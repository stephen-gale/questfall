"""Which of our mobs a creature of Northrend is, by its name (kinds.py's twin for WOW_SET=northrend)."""
import re
NOT=r'lion seal|valiant|steam vent|sentry-bot|sunreaver|silver covenant|tournament|argent |ebon blade|invisman|containment|focus crystal|scourging crystal|onslaught (gryphon|destrier|deckhand)|den mother(?=x)|bunny|trigger|dummy|invisible|corpse|dead |slain|defeated|wounded|injured|captive|captured|prisoner|villager|victim|citizen|visitor|spectator|refugee|evacuee|cocoon|\begg\b|cloud|credit|cannon|turret|tank\b|wagon|helpless|trapped|worker|peon|miner$|target|crate|totem|image of|\bpup\b|calf|cub$|fawn|tadpole|fledgeling|whelp pet|recruit|warhorse|mule|riding|converted|risen laborer|spear gun|sprayer|drool|poi|mummy|ornament|databank|lothalor|woodlands walker'
K=[
 # (names the rules below would take for something else)
 (r'death knight|deathbringer(?! rev)','deathknight'),(r'(flame|fire|seething) revenant','flamerevenant'),(r'(brittle|earthbound|ice|icebound|glacial|winter) revenant','stonerevenant'),(r'water revenant','waterrevenant'),(r'revenant','stormrevenant'),
 (r'frostbrood (sentry|destroyer|matriarch|slayer|vanquisher)|frost ?wyrm(?! rider)|reconstructed wyrm','frostwyrm'),(r'arcane (wyrm|serpent)|mana wyrm','manawyrm'),
 (r'snowblind ghoul|restless lookout|wastes scavenger|enraged fleshrender','ghoul'),(r'grizzly hills giant','frostgiant'),(r'banshee','banshee'),(r'forgotten depths|faceless','nerubian'),
 (r'conquest hold|warsong (elite|champion)|horde conscript','orc'),(r'bloodspore (harvester|firestarter|roaster)','taurencaster'),(r'(iceskin|wildervar) sentry','gargoyle'),
 (r'dormant vrykul','vrykul'),(r'reanimated crusader|morbid carcass','zombie'),(r'plaguehound','plaguehound'),(r'blood drinker','drakkari'),(r'tiki warrior','drakkari'),
 (r'stitched brute|umbral brute','abomination'),(r'mam.toth disciple','kobold'),(r'zealot$(?<!snowplain zealot)|naxxanar caster|dark ritualist|shadow adept|shadow channeler|wyrm reanimator','necromancer'),
 (r'frosthowl','harpy'),(r'flamespitter','flamespitter'),(r'^spore$','spore'),(r'shattertusk','mammoth'),(r'darkfallen','necromancer'),(r'water terror|viscous oil','waterelemental'),(r'stormfleet','kvaldir'),
 # the vrykul, alive, dead and drowned
 (r'kvaldir|skadir','kvaldir'),(r'vargul|risen vrykul|reanimated corpse|vrykul soul|necrolord$(?<!en.kilah necrolord)|deathless watcher|fearsome horror|ymirheim|ymirjar','vargul'),
 (r'val.kyr|soulclaimer|servitor shade|blood shade|restless frostborn ghost','valkyr'),
 (r'(winterskorn|dragonflayer|gjalerbron|jotunheim|hyldsmeet|brunnhildar|sifreldar|njorndar|mjordin|plagued dragonflayer).*(rune|oracle|seer|skald|caster|flamebinder|priest|death weaver|sleep-watcher|storm|bonegrinder)','vrykulseer'),
 (r'shield-maiden|brunnhildar|hyldsmeet dr|sifreldar|challenger|maiden','vrykulmaiden'),
 (r'(winterskorn|dragonflayer).*(hound|worg)','worg'),
 (r'winterskorn|dragonflayer|gjalerbron|jotunheim|njorndar|savage hill|rune reaver|mjordin|garm','vrykul'),
 (r'proto-whelp|proto-drake|wild wyrm|proto','protodrake'),
 # beasts
 (r'magnataur|magmothregar|mam.toth disciple(?=x)','magnataur'),(r'snobold|magmoth (shaman|forager|crusher)|gjalerhorn|den vermin|snowblind|garm watcher','kobold'),
 (r'scourged mammoth|mammoth','mammoth'),(r'rhino','rhino'),(r'shoveltusk','shoveltusk'),(r'jormungar|roaming worm|crystalweb(?=x)','jormungar'),
 (r'sapphire hive','sapphirewasp'),(r'wolvar|frenzyheart|snowfall glade|rageclaw|bloodpaw|snowplain|frostpaw(?=x)','wolvar'),
 (r'gorloc|sparktouched|mistwhisper|rainspeaker|mosswalker','gorloc'),
 (r'winterfin|chillmere|murloc|mur.ghoul','murloc'),(r'redfang|frostpaw','furbolg'),(r'snowfall elk|caribou|stag$|grazer|blighted elk|gazelle|elk','stag'),
 (r'darkclaw bat|zul.drak bat|sky terror|bat$','bat'),(r'riven widow|crystalweb|trapdoor|recluse|spider','spiderlurker'),
 (r'plagued|scavenger$(?<!wastes scavenger)(?<!tundra scavenger)(?<!plagued scavenger)|condor','vulture'),(r'goretalon|roc$','eagle'),
 (r'grizzly|bear$|ursus|den mother(?=x)|icepaw','bear'),(r'dreadsaber|frost leopard|prowler|offspring of har|bonescythe(?=x)|loque|har.koan(?=x)','frostsaber'),
 (r'worg|wolf|graymist|blighthound|bloodhound|hunting hound|tundra scavenger','wolf'),
 (r'crocolisk','crocolisk'),(r'hardknuckle','gorilla'),(r'cobra|serpent|adder','serpent'),(r'basilisk','basilisk'),(r'raptor$|drakuru raptor','velociraptor'),
 (r'chimaera','chimaera'),(r'hippogryph|skytalon','hippogryph'),(r'crab|crawler$(?<!crypt crawler)','crab'),(r'thresher','threshadon'),(r'hydra','hydra'),
 (r'frosthorn|ram$','ram'),(r'moth$','moth'),(r'yeti','yeti'),(r'harpy|frostfeather|coldwind','harpy'),(r'stormcrest|eagle|hawk','eagle'),
 # the Scourge and its cult
 (r'geist','geist'),(r'anub|nerub|hath.ar|crypt|underlord|web lord|flying fiend|broodmaster','nerubian'),(r'skimmer|scarab','scarab'),
 (r'gargoyle','gargoyle'),(r'abomination|atrocity|aberration|blightbeast|corpulent|hulking horror|fleshrender|flesh|ooze|horror','abomination'),
 (r'siegesmith|ghoul|hungering dead|slayer|wastes digger|carrion eater|unliving|bonescythe','ghoul'),
 (r'necro|acolyte|cultist|cult |necrolyte|plaguebringer|deathspeaker|frostskull|shard watcher|initiate|corpserender','necromancer'),
 (r'troll|withered|drakkari (plague|tribes)|undead miner|frostbitten|undying|risen|mindless|decomposed','zombie'),
 (r'skelet|bone|boneguard|dreadbone|warsong aberration|ziggurat defender|footsoldier|construct|ymir|citadel watcher|wight','brute'),
 (r'highborne|tormentor|ghost|spirit$(?<!crazed water spirit)(?<!aqueous spirit)(?<!boiling spirit)|soul|shade|sage$|indu.le|forgotten|wraith|ancestor|forefather|frostborn warrior','apparition'),
 # Drakkari
 (r'(drakkari|gundrak|heb|jin.alai|akali|har.koa|claw of).*(oracle|shaman|witch|medicine|snake|fire|binder|subduer)|priest of|worshipper|oracle','drakkarioracle'),
 (r'drakkari|gundrak|jin.alai|heb.drakkar|champion of ss|claw of har|akali|berserker|warmonger','drakkari'),(r'tiki|guardian of zim','trollhexer(?!)'),
 # iron, stone and storm
 (r'iron.*(golem|giant|sentinel)|runic|war golem|library guardian|reaver|sentry|destroyer','wargolem'),
 (r'iron.*(magus|sage|runemaster|weaver|shaper|binder|caller)|stormforged (magus|artificer)','ironrunner'),(r'iron|stormforged','irondwarf'),(r'earthen|earthrager(?=x)','earthen'),
 (r'son of hodir|frost giant|ice giant|storm giant|stone giant|runed giant|hills giant|behemoth|giant','frostgiant'),
 (r'ice elemental|iceshard|frozen e|crystalline|frost nymph|chill nymph|icebound|icetouched|glacial','iceelemental'),
 (r'tempest|stormrider|scion of storm|whispering wind|storm','airelemental'),(r'water spirit|aqueous|boiler|steam rager|boiling|corrupted rager|simmer','waterelemental'),
 (r'raging flame|smoldering|burning depths','golemling'),(r'earth|mossy|rampager|lifeblood','rockelemental'),(r'crystal|magic-bound|mana|rift','arcaneelemental'),
 (r'thornvine|lasher|spore|ancient$|servant of freya|ent$|mangal|creeper','treant'),
 # dragons of the blue flight and their hunters
 (r'whelp|hatchling$','whelp'),(r'scalesworn|spellweaver|spellbinder|wyrmkin|drakonid|mage slayer|manashaper|supplicant|nexus watcher','wyrmkin'),(r'azure dr|drake|dragon$|stormpeak wyrm','drake'),
 (r'mage hunter|focus wizard|surge needle|beryl|moonrest|sunreaver(?=x)|unbound','shadowmage'),
 # people
 (r'onslaught (raven|priest|knight)','inquisitor'),(r'onslaught','crusader'),(r'bloodspore|solstice|howling wolvar(?=x)','taurencaster'),
 (r'venture|copperpot|swindle|saboteur|goblin','goblin'),(r'northsea|pirate|buccaneer|deckhand','buccaneer'),(r'loot crazed|minion of kaw|deranged|silverbrook hunter|silverbrook trapper','footpad'),
 (r'fizzcrank mechagnome|sentry-bot|defendo|scavenge-bot','gnomebot'),(r'conquest hold|warsong (elite|champion)|horde conscript','orc'),
]
def kind(n,c):
    n=n.lower()
    if c['type'] in(8,11,12) or c['npc'] or re.search(NOT,n):return None
    for r,k in K:
        if re.search(r,n):
            # (wounds of WoW's own: a passive bird is none of ours)
            return None if '(' in k else k
    return None
# How they stand in till they're built, and after: a kind of ours that isn't in the game yet falls to the nearest that is.
UNTIL=dict(ymirjar='vrykul',ymirjarseer='vrykulseer',ironvrykul='vrykul',runeconstruct='earthen',irongiant='frostgiant',crusher='nerubian',faceless='nerubian',diretroll='drakkari',fleshgiant='abomination',argent='crusader',argentpriest='inquisitor',soulreaper='necromancer',centrifuge='tempestgolem',
 vrykul='icetroll',vrykulmaiden='icetroll',vrykulseer='icetrollhexer',vargul='brute',kvaldir='apparition',valkyr='banshee',magnataur='ogre',mammoth='kodo',rhino='thunderlizard',shoveltusk='stag',
 jormungar='borer',sapphirewasp='silithidwasp',wolvar='gnoll',gorloc='murloc',nerubian='cryptfiend',geist='ghoul',protodrake='drake',drakkari='icetroll',drakkarioracle='icetrollhexer',irondwarf='ironguard',ironrunner='firebinder',frostgiant='giant',iceelemental='rockelemental')
# What stands where the spawn tables are thin (Lake Wintergrasp's are its battle's): kind, x, y.
EXTRA={'wintergrasp':[('iceelemental',28,28),('iceelemental',32,36),('waterelemental',40,52),('waterelemental',48,75),('golemling',82,70),('golemling',78,76),('treant',22,64),('treant',27,72),('arcaneelemental',57,20),('arcaneelemental',64,24),
  ('mammoth',34,72),('rhino',56,60),('wolf',42,38),('wolf',72,62),('frostgiant',50,24),('frostgiant',66,38),('apparition',50,53),('brute',68,84),('ghoul',72,78),('orc',22,47),('jormungar',62,34),('jormungar',36,38),('vrykul',80,48),('stormrevenant',72,42),('shoveltusk',58,66),('flamerevenant',78,68),('stonerevenant',34,32),('waterrevenant',44,64),('iceelemental',30,56)],
 'crystalsong':[('arcaneelemental',68,60),('arcaneelemental',84,68),('arcaneelemental',26,64),('treant',62,58),('treant',90,50),('faerie',46,46),('faerie',38,56),('apparition',73,66),('stag',44,40),('stag',14,30),('wyrmkin',24,57),('drake',20,66),('shadowmage',16,45),('ghoul',13,18),('geist',20,18),('iceelemental',68,34),('hippogryph',32,58),('frostsaber',50,62),('owl',40,42),('jormungar',64,46),('mammoth',62,40)]}

WOW=dict(borean='Borean Tundra',howlingfjord='Howling Fjord',dragonblight='Dragonblight',grizzly='Grizzly Hills',zuldrak="Zul'Drak",sholazar='Sholazar Basin',stormpeaks='The Storm Peaks',icecrown='Icecrown',crystalsong='Crystalsong Forest',wintergrasp='Wintergrasp')
# What each zone is known for, placed first: the spawn tables' crowds would else push out the thinly spread beasts.
ICON=dict(borean=['mammoth','rhino','kvaldir','nerubian','gorloc','magnataur'],howlingfjord=['vrykul','vrykulmaiden','vrykulseer','shoveltusk','kvaldir','protodrake','irondwarf','worg','ram','eagle'],dragonblight=['mammoth','magnataur','jormungar','nerubian','wyrmkin','wolvar','frostwyrm'],
 grizzly=['shoveltusk','bear','furbolg','drakkari','irondwarf','vrykul','eagle'],zuldrak=['drakkari','drakkarioracle','vargul','geist','nerubian'],sholazar=['rhino','wolvar','gorloc','sapphirewasp','mammoth','crocolisk','hydra','waterrevenant'],
 stormpeaks=['frostgiant','protodrake','jormungar','magnataur','vrykulmaiden','irondwarf','ironrunner','yeti','eagle','ram'],icecrown=['vrykul','vargul','geist','kvaldir','frostwyrm','jormungar','valkyr','deathknight'],crystalsong=[],wintergrasp=[])
# Where each guardian waits (map %): the old tree in the south, by the worgs' wood, under Naxxramas, his own den, his necropolis...
LAIR=dict(borean=(72,46),howlingfjord=(37,26),dragonblight=(88,60),grizzly=(50,22),zuldrak=(28,52),sholazar=(48,72),stormpeaks=(35,68),icecrown=(70,28),crystalsong=(20,62),wintergrasp=(50,18))
# Where each zone lies in the world (WORLD_AT's scale, src/engine/maps/index.ts): north of both the old continents.
AT=dict(borean=(4.5,-2),howlingfjord=(7.7,-1),dragonblight=(6.3,-2),grizzly=(7.6,-2),zuldrak=(7.3,-3),sholazar=(4.8,-3),stormpeaks=(6.9,-4.3),icecrown=(5.9,-4),crystalsong=(6.4,-3),wintergrasp=(5.7,-2.8),
  # (the dungeons, by the zones their doors are in)
  utgardekeep=(7.8,-1),utgardepinnacle=(7.8,-1.1),nexus=(4.3,-2.1),oculus=(4.3,-2.2),azjolnerub=(6,-2),ahnkahet=(6,-2.1),draktharon=(7.4,-2.4),violethold=(6.4,-3.1),
  gundrak=(7.6,-3.1),hallsofstone=(6.9,-4.5),hallsoflightning=(7,-4.5),culling=(12.6,-1),trialchampion=(6.2,-4.4),forgeofsouls=(5.8,-3.7),pitofsaron=(5.7,-3.7),hallsofreflection=(5.75,-3.6),
  # (the raids)
  icecrowncitadel=(5.75,-3.75),trialcrusader=(6.25,-4.45),obsidiansanctum=(6.35,-2.05),eyeofeternity=(4.3,-2.3),archavon=(5.7,-2.9),rubysanctum=(6.4,-2.05),ulduar=(6.95,-4.6))
