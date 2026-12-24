from paths import W,HERE
import re
def first(n,T):
    for r,k in T:
        if re.search(r,n):return k
HUM=[(r'owlbeast|wildkin','owlbeast'),(r'moonkin|moontouched','moonkin'),(r'scarlet|crimson','crusader'),(r'murloc|bluegill|mirefin|blindlight|puddlejumper|greymist|slark|saltspray|vile ?fin|torn ?fin|marsh (flesheater|inkspewer|oracle|murloc)|saltscale|murkgill|murk|arkkoran (mud|muck|or)|saltspittle|fallenroot|coast crawl|drysnap(?! crawl)|lost one|slimeshell|firemane(?=x)|blackfathom oracle|muckdweller|muckrunner|bluegill','murloc'),
(r'naga|slitherblade|wrathtail|strashaz|hatecrest|spitelash|zulu|myrmidon|siren|daggerspine|stormscale|blackfathom|storm bay|wavecrest|servant of azora|nazjak|coil','naga'),(r'makrura|makrinni|clacker|mak.rura|muckshell|arkkoran|reef','makrura'),
(r'harpy|windfury|witchwing|bloodfury|screeching|snagglespear|rosewicker|roguefeather|northspring|dustwind|bloodfeather','harpy'),
(r'centaur|kolkar|galak|magram|gelkis|maraudine|maraudos|khan ','centaur'),(r'bristleback|razormane|razorfen|death.s head|quilguard|thornweaver|kraul|bramble','quilboar'),
(r'grimtotem','tauren'),(r'gnoll|riverpaw|redridge|rot ?hide|mosshide|shadowhide|woodpaw|palemane|snarlpaw|mudsnout|hogger','gnoll'),
(r'kobold|tunnel rat|drywhisker|gravelsnout|tallow|goldtooth|snuffle','kobold'),(r'trogg|stonesplinter|rockjaw|stonevault|irradiated|caverndeep|gogger','trogg'),(r'windshear','kobold'),
(r'witherbark|vilebranch|smolderthorn|firetree|mossflayer|amani|jintha|shadowtooth','foresttroll'),(r'frostmane|winterax','icetroll'),(r'sandfury|zul.farrak','sandtroll'),(r'bloodscalp|skullsplitter|troll|atal.ai|gurubashi|voodoo|hexed|hakkar|zulian|zanzil|razzashi','troll'),
(r'ogre|mo.grosh|gordunni|dustbelch|dunemaul|boulderfist|crushridge|splinter fist|bloodmaul|gordok|firegut|mosh.ogg|dreadmaul|spirestone|stonemaul|deadwind brute','ogre'),
(r'yeti|feral scar|wendigo|ice thistle|snow tracker','yeti'),
(r'thistlefur|gnarlpine|blackwood|foulweald|winterfall|timbermaw|furbolg|den watcher','furbolg'),(r'deadwood|felpaw','deadfurbolg'),
(r'venture|goblin|shredder','goblin'),(r'bloodsail|southsea|freebooter|pirate|buccaneer|swashbuck|kul tiras|blackwater deck','buccaneer'),
(r'burning blade|shadow council|jaedenar|dark strand|searing blade|shadowsworn|twilight|argus|cult|hederine|warlock|ragged','pactwarlock'),
(r'syndicate|hillsbrad|dalaran|ambermill|kirin|durnholde|southshore|dun garok','footpad'),
(r'dark ?iron|shadowforge|anvilrage|doomforge|bael|thaurissan|weapon technician|blackbreath|emberforge|fireguard|grim ?|shadowforge','ironguard'),(r'gnome|leper','gnome'),
(r'flamekin','golemling'),(r'blackrock|warsong|dragonmaw|orc|grunt|peon|scarshield|bonechewer|rage talon|blackhand|firebrand|smolderweb','orc'),
(r'defias|bandit|thug|kurzen|wastewander|colonel|smuggler|mercenar|brigand|prisoner|convict|insurgent|inmate|captive|poacher|surveyor|mistwing|rogue','woodbandit'),
(r'nightbane|worgen|moonrage|shadowfang|terrowulf|lupine|wolfguard|bloodhowl|nandos','worgen'),(r'grell','imp'),(r'sentinel|darnass','nightelf'),(r'necromancer|acolyte|scholomance|thuzadin|deathcult|dark (caster|adept|summoner)|risen','necromancer'),(r'forsaken|undercity|deathguard','gravewarden'),(r'ravenclaw|pyrewood','zombie'),(r'centipaar','silithid'),(r'cannibal','ghoul')]
BNAME=[(r'worg\b|darkhound|dire wolf|lupine|mist howler|bloodpaw','worg'),(r'silvermane','silvermane'),(r'coyote|canyon|crag coy|prairie|ember worg','canyonwolf'),
(r'hyena|snickerfang|hecklefang|bonepaw|blisterpaw|pesterhide(?! snar)|rabid','hyena'),(r'frostsaber|nightsaber|snow leopard|lynx|ice ?paw|duskstalker|moonstalker','frostsaber'),(r'panther|shadowmaw|black ravager','panther'),(r'savannah|lion|prowler|huntress|pride','lioness'),
(r'plague(d)? ?hound','plaguehound'),(r'plaguebat','bat'),(r'diseased.*(grizz|bear)|plagued? bear|angerclaw','plaguebear'),(r'thunderhead (hippogryph|skystormer|stagwing|consort|patriarch)','hippogryph'),(r'plagued (swine|boar)|diseased boar|swine|helboar','plagueboar'),
(r'grub|carrion (lurker|dev)|larva|maggot|worm','grub'),(r'silithid|hive|centipaar|gorishi|hazzali|scarab|clutch|skitterer','silithid'),(r'ravasaur','velociraptor'),(r'pterrordax','pterrordax'),(r'diemetradon|dimetrodon|saurok','sailback'),(r'devilsaur','trex'),(r'thunder lizard|stormsnout|thunderhead|stegodon|stormhide','thunderlizard'),(r'kodo','kodo'),(r'basilisk|crystalhide|gazer|petrifier|glasshide|gritjaw|scorched bas|crag basil','basilisk'),(r'crocolisk|snapper|snapjaw croc','crocolisk'),
(r'windserpent|wind serpent|cloud serpent|thunderhawk|venomtip|winged|skitter|arikara','windserpent'),(r'zhevra|gazelle|stag|buck|courser|runner$|antler|elk|deer|mosshoof|giraffe|steed|horse|stamper|horn','stag'),(r'hippogryph|frayfeather','hippogryph'),(r'gryphon|wyvern|highperch','gryphon'),(r'chimaera|chillwind|chimaerok','chimaera'),(r'owlbeast|wildkin','owlbeast'),(r'moonkin','moonkin'),(r'yeti|wendigo','yeti'),(r'sprite','faerie'),
(r'snake|serpent|adder|deviate|viper|moccasin|python|cobra|asp|thresh','snake'),(r'spider|widow|creeper|weaver|webwood|silk|recluse|tarantula|lurker','spiderlurker'),(r'crab|crawler|scrabbler','crab'),(r'roc|buzzard|vulture|condor|swoop|fleshripper','vulture'),(r'treant|ancient','treant'),(r'gorilla|thunderer|stomper','gorilla'),(r'spiderlurker|frenzy|shark','snake'),(r'incendosaur','golemling'),(r'core hound|dreadmaul','felhound'),(r'\brat\b','kobold')]
FAM={1:'wolf',2:'tiger',3:'spiderlurker',4:'bear',5:'boar',6:'crocolisk',7:'vulture',8:'crab',9:'gorilla',11:'raptor',12:'strider',20:'scorpid',21:'turtle',24:'bat',25:'hyena',26:'owl',27:'windserpent'}
DEM=[(r'satyr|legashi|jadefire|haldarr|felmusk|bleakheart|xavian|hatefury|wildspawn|rogue$|trickster|hellcaller|shadowhorn','satyr'),(r'void|shadow|manifest','voidwalker'),(r'imp\b|familiar|grell|sprite','imp'),(r'hunter|hound|fiend|stalker|beast|slayer','felhound'),(r'succub|sayaad|temptress|seduct','succubus'),(r'infernal|entropic','infernal'),(r'dreadlord|nathrez|balnaz','dreadlord')]
DF={15:'felhound',16:'voidwalker',17:'succubus',19:'felguard',23:'imp'}
UND=[(r'scarlet|crimson','crusader'),(r'banshee|ghost|spirit|specter|spectr|apparition|wraith|shade|phantom|haunt|wail|highborne|cursed|restless|tormented|hungering|spectral|mournful|ethereal|phase','banshee'),(r'gargoyle|stoneskin','gargoyle'),(r'abomination|patchwork|stitch|gorger|plague spreader|bile|flesh golem','abomination'),(r'crypt|nerub|tomb','cryptfiend'),(r'ghoul|flesh eater|cannibal|gravewalker|ravenous|corpse eater','ghoul'),(r'skelet|bone|minion|soldier|archer|mage|warder|guard|champion|darkeye|death.s head|rattle|sorcer','minion'),(r'necromancer|acolyte|scholomance|thuzadin|dark (caster|adept)|death singer|summoner|cultist','necromancer'),(r'forsaken|deathguard|apothec','gravewarden'),(r'deathstalker','gravewarden'),(r'hound','plaguehound'),(r'bat','bat')]
ELE=[(r'water|frothing|sea|tide|surge|aqua|swell|squall|spray|hydra','waterelemental'),(r'dust|air|wind|cyclon|gust|gale|storm|vortex','airelemental'),(r'ooze|slime|sludge','ooze'),(r'fire|magma|flame|ember|burning|blaz|inferno|scorch|lava|molten|cinder|heat','golemling'),(r'treant|ancient|thorn|vine|lasher|bark|protector|moss|timberling|sapling|oak|warpwood|shadethicket|root|bloom','treant'),(r'fen|bog|swamp|mire|tangled|marsh','fencreeper'),(r'tar ','tarbeast'),(r'bloodpetal','tarbeast')]
OVER=[(r'^(young |elder )?(darkshore|murk|lake) thresher|threshadon','threshadon'),(r'^twilight.*(avenger|thug|reaver|fire guard|bodyguard|torturer|marauder|loreseeker)','duskzealot'),(r'^twilight(?! runner)','duskdoomsayer'),(r'pridewing|highperch','wyvern'),(r'^mistwing','chimaera'),(r'^(stone|obsidian|siege|war|heavy war|tempered war|faulty war|cracked) golem$|war reaver|malfunctioning reaver','wargolem'),(r'bloodpetal|^(whip|phase|deviate|barbed) lasher|constrictor vine','lasher'),(r'^(dredge (striker|crusher)|deep borer|earthborer|rock borer|rock worm|murk worm)','borer'),(r'giraffe','giraffe'),(r'zhevra','zhevra'),(r'^skeletal (trooper|soldier|shocktrooper)$|^spectral (spirit|apparition|soldier)$|lunar festival|minion of omen|blood elf|thundering invader|vorlus|^unseen$|servant of ilgalar|^nightmare|festival',None),
(r'cresting exile|boiling elemental|toxic horror|muck splash','waterelemental'),(r'severed (druid|sleeper|dreamer)|damned soul|unliving resident|tortured sentinel','banshee'),(r'silithid (?!grub)|^hive.(regal|ashi|zora)','silithid'),(r'flamekin','golemling'),
(r'blackrock (warlock|sorc|shadowc|summoner)|dragonmaw (shadow|warlock)','orccaster'),(r'drysnap pincer','makrura'),(r'^bloodtalon|deviate (slayer|stalker)','raptor'),(r'unliving mossflayer|mummified atal|dread weaver|atal.ai corpse','mossflayer'),
(r'mossflayer (cannibal|shadowhunter)','mosscannibal'),(r'mossflayer scout','mossflayer'),(r'plague ravager|rotting behemoth|decaying horror','abomination'),(r'frayfeather','hippogryph'),(r'rift spawn|entropic beast|entropic horror','voidwalker'),(r'twilight runner|swamp jaguar|shadow panther','panther'),(r'cougar|ridge stalker|mountain lion|prowler$(?<!^prowler)','lioness'),
(r'grimtotem','tauren'),(r'^(gorishi|hazzali|centipaar|zukk.ash) (?!egg)','silithid'),(r'gordok mastiff|tracking hound','hyena'),(r'vile familiar','imp'),
(r'^(raging )?cliff stormer|lightning hide','thunderlizard'),(r'^shadowmage$',None),(r'flamekin','imp'),(r'incendosaur','sailback'),(r'living decay','ooze'),(r'sap beast','jadeooze'),(r'fallenroot shadowstalker','satyr'),(r'^nether (maiden|sister|sorceress)|hederine initiate|mannoroc lasher','succubus'),(r'lost one','lostone'),(r'^(shore|deep|wave|coast) strider$|^deepstrider|arkkoroc|^gorlash|^mok.rash','seagiant'),(r'frostmaul','giant'),(r'wastewander|caliph','bandit'),(r'carrion lurker','grub'),(r'war reaver|war golem','rockelemental')]
EXTRA={'moonglade':[('moonkin',56,32),('moonkin',60,34),('owl',35,45),('owl',38,40),('stag',52,60),('stag',66,60),('frostsaber',66,42),('frostsaber',69,50),('furbolg',37,70),('furbolg',34,75),('treant',50,75),('treant',57,76),('hippogryph',42,30),('hippogryph',46,34),('dryad',36,56),('satyr',68,66),('satyr',64,72),('faerie',58,24),('faerie',50,28),('spiderlurker',30,60)],
'deadwind':[('worg',45,45),('worg',50,38),('vulture',55,50),('vulture',42,34),('bat',44,68),('bat',50,64),('spiderlurker',58,62),('spiderlurker',42,55),('ghoul',46,74),('ghoul',40,72),('minion',50,78),('minion',44,78),('gargoyle',42,82),('felhound',58,72)]}
def kind(name,c,z=''):
    n=name.lower();t=c['type'];f=c['fam']
    for r,k in OVER:
        if re.search(r,n) and t not in(8,12):return k
    if t in(8,12):return None
    if re.search(r'plague ?hound|darkhound',n):return 'plaguehound' if 'plague' in n else 'worg'
    if re.search(r'owlbeast|wildkin',n):return 'owlbeast'
    if 'moonkin' in n:return 'moonkin'
    if re.search(r'frenzy|shark|cannon|\btotem\b|trigger|dummy|bruiser$|infantry|argent|worker(?<!(venture co. worker))$|farmer|farmhand|slave$|target|bunny|egg|spell',n) and 'scarlet' not in n and 'venture' not in n and 'gordunni' not in n:return None
    if re.search(r'ooze|slime|sludge|jelly',n) and t in(4,10,1,0,7):return 'ooze'
    if re.search(r'thistleshrub|bloodpetal|treant|lasher|warpwood|irontree|timberling|withervine|shadethicket|corrupted ancient|charred ancient',n) and not 'scorp' in n and t in(4,1,7,10,0):return 'treant' if not re.search('withervine|thistleshrub',n) else 'fencreeper'
    if t==1:
        k=first(n,BNAME)
        if f in FAM:
            if f==1 and k in('worg','silvermane','canyonwolf','hyena','plaguehound'):return k
            if f==2 and k in('frostsaber','panther','lioness'):return k
            if f==4 and k in('plaguebear','moonkin','owlbeast'):return k
            if f==5 and k=='plagueboar':return k
            if f==11 and k=='velociraptor':return k
            if f==7 and k=='pterrordax':return k
            if f==25:return 'hyena'
            if f==3 and k in('silithid',):return k
            return FAM[f]
        return k
    if t==2:
        if re.search('sprite|faerie|dreaming|darter',n):return 'faerie'
        if re.search('whelp|hatchling|broodling',n):return 'blackwhelp' if z in('burningsteppes','badlands','dustwallow','redridge','ubrs','lbrs') else 'whelp'
        if re.search('scalebane|boughguard|dragon guard|elite guard|(rage talon|death talon) captain',n):return 'scalebane'
        if re.search('dragonspawn|firemane scout|tree warder|elder dragonkin|magelord|seether',n):return 'dragonspawn'
        if re.search('wyrmkin|mageweaver|flamecaller|ash tail|oracle|rage talon flamescale|fire tongue|hatcher',n):return 'wyrmkin'
        if re.search('black|firemane|flamescale|scalding|searing|onyx|wyrmkin|chromatic|rage talon',n) and 'cobalt' not in n:return 'blackdrakonid'
        return 'drake'
    if t==3:return DF.get(f) or first(n,DEM) or 'felguard'
    if t==4:return first(n,ELE) or 'rockelemental'
    if t==5:return 'ogre' if re.search('ogre|maul|gutt',n) else 'giant'
    if t==6:return first(n,UND) or 'zombie'
    if t==9:return 'harvestgolem' if re.search('harvest|watcher|reaper|golem(?!.*stone)|shredder|alarm|walking bomb|peacekeep',n) and not re.search('stone|war|obsidian|sentin',n) else ('goblin' if 'shred' in n else 'rockelemental')
    if re.search('ooze|slime|sludge|jelly',n):return 'ooze'
    k=first(n,HUM)
    if k:return k
    if re.search('dryad|keeper|grove',n):return 'dryad'
    if t in(10,0):return first(n,ELE)
    return None
