"""Which of our mobs a dungeon's or raid's creature is, for crowds.py: by dungeon, a pattern in its name (lower case) and our mob, the first that fits;
`-` is no mob to fight there (a prisoner, a friend, a fish, a prop, a boss's helper), None goes by its name. Told by its model (creatures that share one are the
same kind) and by its race on warcraft.wiki.gg. A creature no row names and none of ours is named after is a boss of WoW's that ours lacks."""
import re
MAP=dict(ragefire=389,wailingcaverns=43,cave=36,shadowfang=33,blackfathom=48,stockade=34,gnomeregan=90,razorfenkraul=47,scarletgraveyard=189,scarletlibrary=189,scarletarmoury=189,scarletcathedral=189,razorfendowns=129,uldaman=70,zulfarak=209,maraudon=349,sunkentemple=109,blackrockdepths=230,lowerblackrock=229,upperblackrock=229,diremauleast=429,diremaulwest=429,diremaulnorth=429,crypt=289,stratholmeliving=329,stratholmedead=329,utgardekeep=574,utgardepinnacle=575,nexus=576,oculus=578,azjolnerub=601,ahnkahet=619,draktharon=600,violethold=608,gundrak=604,hallsofstone=599,hallsoflightning=602,culling=595,trialchampion=650,forgeofsouls=632,pitofsaron=658,hallsofreflection=668,icecrowncitadel=631,trialcrusader=649,obsidiansanctum=615,eyeofeternity=616,archavon=624,rubysanctum=724,ulduar=603,ramparts=543,bloodfurnace=542,shatteredhalls=540,slavepens=547,underbog=546,steamvault=545,manatombs=557,auchenai=558,sethekk=556,shadowlab=555,mechanar=554,botanica=553,arcatraz=552,oldhillsbrad=560,blackmorass=269,magisters=585,karazhan=532,gruulslair=565,magtheridonslair=544,serpentshrine=548,tempestkeep=550,hyjalsummit=534,blacktemple=564,zulaman=568,sunwell=580,naxxramas=533,moltencore=409,blackwinglair=469,onyxiaslair=249,zulgurub=309,ahnruins=509,ahntemple=531) # (WoW's map ids)
NOT=re.compile(r"trigger|bunny|target|dummy|invis|stalker \(|controller|\(dnd\)|chess|\[ph\]|vacuum|teleport|spawn stalker|visual stalker|generator|marker$|helper$|scientist stalker|koralon stalker|vault stalker|^skul$|hearthsinger|kilrogg|necrofiend|energy ball|steamrigger mech|targorr|ironknuckle|dextren|lorgus|bannok|bashguud|swarm egg|lady anacondra",re.I)
NORTH={'utgardekeep','utgardepinnacle','nexus','oculus','azjolnerub','ahnkahet','draktharon','violethold','gundrak','hallsofstone','hallsoflightning','culling','trialchampion','forgeofsouls','pitofsaron','hallsofreflection','icecrowncitadel','trialcrusader','obsidiansanctum','eyeofeternity','archavon','rubysanctum','ulduar'}
UPPER=('Blackhand','Rage Talon','Chromatic','The Beast','Pyroguard','General Drak','Goraluk','Jed') # (Upper Blackrock Spire's, on the lower's map)
def wing(z,n,x,y,h):
    """whether a spawn is in this one of the dungeons sharing a map"""
    return dict(scarletgraveyard=x>1600 and y>0,scarletlibrary=x<600,scarletarmoury=x>1600 and y<0,scarletcathedral=700<x<1500,diremauleast=y<-100 and x<400,diremaulwest=y>200 and x<290,diremaulnorth=x>=290,
     stratholmeliving=n.startswith('Crimson') or x<3700,stratholmedead=not n.startswith('Crimson') and x>=3640,upperblackrock=n.startswith(UPPER),lowerblackrock=not n.startswith(UPPER)).get(z,True)
IS={
'ragefire':[('shaman','troggcaster')],
'wailingcaverns':[('nightmare','-'),('faerie','-')],
'cave':[('squallshaper','magus'),('miner','woodbandit'),('craftsman|woodcarver|shipbuilder','goblin'),('engineer','goblincaster')],
'shadowfang':[('son of arugal','worgen'),('fel steed','-')],
'blackfathom':[('threshfin','-')],
'stockade':[],
'gnomeregan':[('assistant|machinesmith','gnome'),('holdout|alert|alarm','-'),('flamewalker','gnomestrider'),('dark iron','ironguard'),('suit','gnometank'),('technician','sparkwright'),('reaver','troggcaster'),('caverndeep','trogg'),('defender','radguard')],
'razorfenkraul':[("agam'ar",'warboar'),('greater kraul bat','nightwing'),('geomancer|sage|priest|adept|seer|groundshaker|totemic|dustweaver|acolyte','earthcaller'),('blood of|ward guardian','-')],
'scarletgraveyard':[('suffering','-')],
'razorfendowns':[('battle boar','plagueboar'),('freezing spirit','banshee'),('centurion','brute'),('frostweaver|summoner|captain','skelmage'),('quilguard|warrior|skeleton','minion'),('frozen soul','banshee'),('spearhide|reaver','zombie'),("death's head necromancer",'earthcaller')],
'uldaman':[('^earthen','earthen'),('oracle|geomancer|flameweaver','troggcaster')],
'zulfarak':[("sul'lithuz",'basilisk'),('guardian|dustwraith|sandarr|raven','-'),('witch doctor|shadowcaster','sandtrollhexer')],
'maraudon':[('corruptor','imp'),('deeprot stomper','treant'),('tangler','treantcaster'),('cavern (lurker|shambler)','fencreeper'),('corrupt force','-'),('larva','grub'),('snapjaw','turtle'),('celebrian','dryad'),('hydra','hydra'),('shadowstalker','satyrrogue'),('satyr$','satyrcaster'),('trickster','satyr')],
'sunkentemple':[('slave','troll'),('deathwalker|unliving','mossflayer'),('corpse eater','mosscannibal'),('zolo','-'),('frostwing','windserpent'),('high priest','trollhexer')],
'blackrockdepths':[('spectator|slave|crest|jaz|ograbisi|verek','-'),('bloodhound','firehound'),('warbringer|wrath hammer','wargolem'),('ironhand','golem'),('medic|arcanasmith|flame keeper|geologist','firebinder'),('ambassador|emissary','duskdoomsayer'),("twilight",'duskzealot')],
'lowerblackrock':[('scarshield (spellbinder|warlock|acolyte)|bloodaxe (summoner|evoker)|firebrand (dark|dread|pyro|invoker)','orccaster'),('bloodaxe worg|scarshield worg','worg'),('bloodaxe|firebrand|scarshield','orc'),('spire scorpid','scorpid'),('axe thrower','trollaxe'),('smolderthorn (witch|shadow priest|seer|mystic|shadow hunter)','trollhexer'),('smolderthorn','troll'),('spiderling','spider'),('mystic|battle mage|magus','ogremage')],
'upperblackrock':[('incarcerator','firebinder'),('summoner|dreadweaver','orccaster'),('chromatic elite','drakonid'),('flamescale','wyrmkin'),('captain','scalebane'),('blackhand','orc')],
'diremauleast':[('death lash|phase lasher|fel lash','lasher'),('crusher|guardian|stomper|treant','treant'),('hellcaller|betrayer|felsworn','satyrcaster'),('rogue|shadowstalker','satyrrogue'),('trickster','satyr'),('crystal totem|eye of','-')],
'diremaulwest':[('arcane (feedback|torrent)|mana remnant|residual|aberration','arcaneelemental'),('death lash|phase lasher|fel lash','lasher'),('petrified|ironbark','treant'),('eldreth (seether|phantasm|spectre|apparition)|eldreth spirit','apparition'),('highborne summoner','nightelf'),('(rotting|skeletal) highborne','minion'),('darter','nightelfdruid'),('sorcerer','nightelf'),('crystal totem|eye of','-')],
'diremaulnorth':[('gordok spirit','-'),('mastiff','hyena'),('mage|warlock','ogremage')],
'crypt':[('occultist','necromancer'),('splintered','minion'),('bonewarder','skelmage'),('risen (guard|warrior)','minion')],
'stratholmeliving':[('spectral|ghostly|phantom','banshee'),('priest|conjuror|sorcerer|battle mage|inquisitor','inquisitor'),('crimson','crusader'),('belcher','abomspewer'),('berserker','brute'),('skeletal guardian','minion'),('eye of|courier|crystal|broken','-')],
'stratholmedead':[('spectral|ghostly|phantom','banshee'),('belcher','abomspewer'),('berserker','brute'),('skeletal guardian','minion'),('eye of|courier|crystal|broken','-')],
'utgardekeep':[('worker|smith|forge','vrykul'),('skeleton','-')],
'utgardepinnacle':[('spectator|ritual|brazier','-'),('dusk shaman|necromancer','ymirjarseer'),('^ymirjar','ymirjar'),('mindless servant','brute'),('ranulf|haldor|bjorn|king tor','-')],
'nexus':[('skyrazor','drake'),('azure warder','dragonspawn'),('crystalline (keeper|protector)','treant'),('tender','treantcaster'),('mana-wyrm','manawyrm'),('wraith|chaotic','arcaneelemental'),('mage slayer|steward','footpad'),('^breath|bunny|azure magus','-'),('enforcer','whelp')],
'oculus':[('conjurer','shadowmage'),('core','-')],
'azjolnerub':[('infector','spiderlurker')],
'ahnkahet':[('egg|channel|eye of','-'),('apostle|initiate','duskzealot'),('spell flinger','nerubian'),('frostbringer','skelmage'),('bound water','waterelemental'),('bound air','airelemental'),('bound fire','golemling'),('deep crawler','spiderlurker')],
'draktharon':[('victim|cosmetic|reanimator','-'),('risen drakkari soulmage','brute'),('risen drakkari','mossflayer'),('hatchling','spiderlurker'),('scytheclaw','velociraptor'),('belcher|flesheating','abomination')],
'violethold':[('guard$|portal|door|prison','-')],
'gundrak':[('frenzy','-'),('pit viper','snake'),('constrictor','serpent'),('golem|colossus','-')],
'hallsofstone':[('theurgist|shaper|elementalist|scholar','ironrunner'),('worker','irondwarf'),('construct','runeconstruct'),('earthen|abedneum|kaddrak|marnak|tribunal|matter|brann','-')],
'hallsoflightning':[('^slag$','golemling'),('vanguard|berserker','ironvrykul'),('skycaller|thunderer','rockelemental'),('construct|reaver','runeconstruct'),('firestorm','flamerevenant'),('mender','ironrunner'),('monitor|anvil','-')],
'culling':[('.','-')],
'trialchampion':[('.','-')],
'forgeofsouls':[('horror|ambient','apparition'),('adept','necromancer')],
'pitofsaron':[('fallen warrior|slave$|eye of|rimefang|drakuru','-'),('skeletal slave|skeleton','brute'),('shadowcaster|torturer','necromancer'),('siegesmith','minion'),('hungering','ghoul')],
'icecrowncitadel':[("skybreaker|kor'kron|argent|ebon|captain|crok|torgo|valithria|minion$|kunz|puddle|frost freeze|steam|rope|trap",'-'),('frostwarden','ymirjarseer'),('deathbound ward','bonyconstruct'),('ambient|bolvar|spinestalker|rimefang|stinky|precious|fury|archmage$(?<!darkfallen archmage)','-'),('darkfallen (advisor|archmage|noble)','darkmage'),('darkfallen (commander|lieutenant|blood)','bloodknight'),('tactician','tactician'),('ymirjar (warlord|huntress|deathbringer)','ymirjar'),('ancient skeletal','brute'),('deathspeaker (servant|disciple|attendant|high)','cultadherent')],
'trialcrusader':[('.','-')],
'obsidiansanctum':[('egg|tsunami|cyclone|safe','-')],
'eyeofeternity':[('.','-')],
'archavon':[('tempest minion','stormrevenant')],
'rubysanctum':[('ruby','-'),('demolisher','-')],
'ulduar':[('mechanolift|generator|orb|kirin|hired|cloud|cannon|expedition|slain|wreck|snow mound|guardian of life|mortar|toy|earthen|iron ring|iron honor|iron mender|rubble|salvage|computer|brain|dellorah|rhydian|goran|sara|voice|elder|keeper projection|colossus$|trash|^thorim|razorscale h|harpoon|nymph|servitor|champion of hodir|orbital|leviathan mk|heart|pit kill|armsweep|xr-|channel|spider','-'),('winter jormungar','jormungar'),('dark rune (warbringer|champion|commoner)|lightning charged','irondwarf'),('dark rune (evoker|acolyte|thunderer)','ironrunner'),('ravager','ironvrykul'),('construct|rune etched|golem$','runeconstruct'),('twilight (adherent|frost|pyromancer|shadowblade)','duskdoomsayer'),('twilight','duskzealot'),('technician|clockwork','mechagnome'),('magma rager|fire elemental','flamerevenant'),("nature's blade",'lasher'),('ironroot','lasher'),('battletank|disposalbot','compactbot'),('overseer','titankeeper')],
'ramparts':[('scryer','felorccaster'),('sentry|watcher','-')],
'bloodfurnace':[('captive','-'),('fel orc|laughing skull','felorc'),('^shadowmoon','felorccaster'),('familiar','imp'),('felguard','felguard')],
'shatteredhalls':[('blade dance|dummy|arrow|brazier|portal|timer','-'),('acolyte|darkcaster','felorccaster'),('warhound','warhound'),('ooze','jadeooze'),('shattered hand|convert','felorc')],
'slavepens':[('captive|slave$|totem','-'),('wastewalker','broken'),('soothsayer|scale-healer|tempest|enchantress','nagacaster'),('coilfang ray','fenray')],
'underbog':[('large aoi|claw','-'),('lykul','silithidwasp'),('shambler','fungalgiant'),('myrmidon','naga'),('healer|oracle','brokenseer')],
'steamvault':[('distiller|gas|door|coilfang water','-'),('overlord','fungalgiant'),('surger','waterelemental'),('oracle|siren|sorceress','nagacaster')],
'manatombs':[('beacon','-'),('stalker$|raider|scavenger','ethereal'),('spellbinder|priest|darkcaster|sorcerer|theurgist','etherealcaster')],
'auchenai':[('phasing|soul$|souls$','-'),('reanimated bones','brute'),('necromancer|soulpriest','auchenaipriest')],
'sethekk':[('flyer|controller','-'),('avian','eagle'),('oracle|prophet|shaman|scryer|shadowmage','arakkoamage'),('talon lord|ravenguard|initiate|guard','arakkoa')],
'shadowlab':[('beam|target|guardhound','-'),('instructor','shivarra'),('assassin|executioner|zealot|fanatic|deathsworn','pactenforcer'),('familiar','imp'),('cabal','pactwarlock')],
'mechanar':[('patroller','tempestgolem'),('physician|engineer|netherbinder|astromage','bloodelfcaster'),('centurion|slayer','bloodelf'),('driller|wrecker','moarg')],
'botanica':[('fleshlasher','lasher'),('mutate','proteanhorror'),('frayer','frayer'),('bloodfalcon|falconer','eagle'),('nethervine inciter','satyrcaster'),('nethervine reaper','satyrrogue'),('nethervine','satyr'),('sunseeker|mender|greenkeeper','bloodelfcaster'),('bloodwarder','bloodelf')],
'arcatraz':[('corpse|felfire|mellichar','-'),('abyssal','infernal'),('warder$|defender$','bloodelf'),('negaton','voidwraith'),('nightmare','proteanhorror'),('doombringer|devastator','doomguard'),('sargeron archer','satyrrogue'),('sargeron','satyrcaster'),('soul devourer','-'),('life-binder','etherealcaster')],
'oldhillsbrad':[('tracking hound','wolf'),('durnholde (rifleman|warden|sentry|veteran)','durnholde'),('mountain lion','lioness'),('bear','bear'),('moss creeper','spiderlurker'),('snapjaw','turtle'),('orc prisoner','orc'),('.','-')],
'blackmorass':[('dummy|medivh','-')],
'magisters':[('sunwell|sentinel$(?<!sunblade sentinel)|energy|anveena|marker|crystal|coilskar|keeper','-'),('brightscale','manawyrm'),('warlock|physician|magister','bloodelfcaster'),('mage guard|blood knight','bloodelf'),('wretched','wretched'),('smuggler','ethereal')],
'karazhan':[('infernal|status|bunny|helper|midnight|blizzard|gryphon|skeletal gr','-'),('orc|chess','-'),('syphoner','manawyrm'),('spell shade|sorcerous shade','apparition'),('hostess','succubus'),('stalker|widow','spider'),('sentience|mana warp|horror|watchman','arcaneelemental'),('dreadbeast|shadowbeast','plaguehound'),('skeletal','minion'),('thief','ethereal'),('stallion|charger','spectralcharger'),('phase hound','phasehound'),('fleshbeast','fleshbeast'),('greater shadowbat|vampiric','nightwing'),('shadow pillager','homunculus'),('phantom stagehand|performer','operaplayer'),('ghastly|ghostly|retainer|patron|servant|chef|apprentice|stable','spectralpatron'),('phantom (guest|attendant|valet|guardsman)|sentry','phantomguest')],
'gruulslair':[],'magtheridonslair':[],
'serpentshrine':[('corpse|fathom-guard','-'),('depth-seer','tideseer'),('greyheart (tidecaller|nether|shield|spellbinder)','brokenseer'),('greyheart','broken'),('honor guard','naga'),('serpentshrine lurker','boglurker'),('sporebat','sporebat'),('priestess|fathom-witch','nagacaster')],
'tempestkeep':[('scryer|astromancer|battle mage|inquisitor','bloodelfcaster'),('hatchling|phoenix','dragonhawk'),('crimson hand|squire|marshal|vindicator|falconer|legionnaire','bloodelf'),('smith|mechanic','moarg'),('crystalcore','arcaneguard')],
'hyjalsummit':[('^(ghoul|abomination|banshee|gargoyle)$',None),('^shadowy','necromancer'),('^crypt','cryptfiend'),('.','-')],
'blacktemple':[('captive|storm fury|enslaved|spellbound|hand of gore|flayer|trigger|glaive|^the ','-'),('courtesan|priestess|concubine|sister','succubus'),('aqueous','waterelemental'),('dragonmaw','orc'),('fearbringer','doomguard'),('centurion','felguard'),('soul fragment','banshee'),('war hound','warhound'),('houndmaster|blood mage|deathshaper|defiler','felorccaster'),('promenade','arcaneguard'),('illidari (nightlord|archon|battle|heartseeker|blood lord)','bloodelfcaster'),('illidari','bloodelf'),('^shadowmoon|^bonechewer','felorc'),('primalist|stormcaller|mystic|channeler|spirit','brokenseer'),('ashtongue','broken'),('soothsayer|sea-caller','nagacaster')],
'zulaman':[('egg|eagle|lookout|spirit$|warbringer','-'),('lynx','lynx'),('flame caster|wind walker|tempest|medicine','hakkaripriest'),('berserker','gurubashberserker'),('axe','gurubashaxe'),("amani'shi",'gurubashi')],
'sunwell':[('shattered sun|crystal|narama|elbadon|realm','-'),('volatile','homunculus'),('scout|slayer|vindicator','bloodelf'),('dragonhawk','dragonhawk'),('protector','arcaneguard'),('^sunblade','bloodelfcaster'),('oblivion|painbringer','shivarra'),('guardian','reaverguard')],
'naxxramas':[('dummy|gas|wave|tunnel|steed|mograine|death lord|lich king|unholy swords|tesla|plague beast|follower|worshipper(?!)','-'),('deathhound','plaguehound'),('frenzied bat','nightwing'),('eye stalk','eyetentacle'),('spinner|skitterer|creeper|stalker','spiderlurker'),('grub|maggot','grub'),('spirit|shade','banshee'),('retcher|spewer','fleshgiant'),('worshipper|necropolis acolyte|cultist','naxcult'),('surgical|scientist|acolyte','plaguebrewer'),('unholy (axe|staff)','unholyaxe'),('cavalier','cavalier'),('captain|vindicator','naxxcaptain'),('deathknight|touched warrior','naxxknight'),('necro knight guardian','skelmage'),('skeletal smith','minion'),('plagued gargoyle','gargoyle'),('ghoul','ghoul'),('horror|crypt','cryptfiend')],
'moltencore':[('surger|firewalker|flameguard|reaver|firesworn','golemling'),('core hound|core rager','corehound'),('destroyer','moltengiant')],
'blackwinglair':[('taskmaster|guardsman|legionnaire','orc'),('spellbinder|warlock','orccaster'),('hatcher|wyrmkin','wyrmkin'),('tortured|flamescale|troops|victor','-')],
'onyxiaslair':[],
'zulgurub':[('frenzy|slave|speaker|zealot|sacrificed','-'),('crocolisk','crocolisk'),('mad servant','imp'),('soulflayer','windserpent'),('skitterer','spiderlurker'),('cobra|adder','snake'),('champion|bat rider|headhunter','gurubashi'),("witch|shadow|mistress(?<!withered mistress)|blood priest",'hakkaripriest')],
'ahnruins':[('frenzy|egg|flesh hunter','-'),('feeder|spitting|shrieker','scarab'),('gladiator','qirajiwarrior'),('needler','swarmguard'),('wasp','silithidwasp'),('sandstalker|soldier','silithidreaver'),('collector|tail','silithid')],
'ahntemple':[('eye of|portal|master','-'),('scarab','scarab'),('wasp','silithidwasp'),('champion|brainwasher','mindslayer'),('nullifier','obsidian'),('soldier|royal','silithidreaver'),('crawler','silithid'),('warder|defender','anubisath')],
}
for a in('scarletlibrary','scarletarmoury','scarletcathedral'):IS[a]=[('suffering','-')]
for a in('scarletgraveyard','scarletlibrary','scarletarmoury','scarletcathedral'):IS[a]+=[('hound$','wolf'),('conjuror|sorcerer|wizard|diviner|adept|abbot|chaplain|evoker|torturer|scryer','inquisitor'),('^scarlet','crusader')]
# Crowds there's no place for: Magtheridon's channelers, seen through the Blood Furnace's grating; the other wings', over the wall; Gnomeregan's three bosses, one of a kind each.
OUT={('bloodfurnace','hellchanneler'),('diremaulnorth','lasher'),('diremaulnorth','treant'),('gnomeregan','rockelemental')}
# Where a crowd stands when neither the fit nor its neighbours tell: our rooms, one camp in each (a place of many floors, laid out side by side).
ROOM={('karazhan','spider'):["Servants' Quarters",'The Scullery'],('karazhan','succubus'):['The Guest Chambers'],('karazhan','apparition'):["Guardian's Library"],('karazhan','minion'):['The Banquet Hall','The Grand Ballroom'],
 ('karazhan','ethereal'):['The Menagerie'],('karazhan','plaguehound'):["Servants' Quarters"],('karazhan','phasehound'):['The Guardhouse'],('naxxramas','plaguehound'):['The Plague Ring','Halls of Reanimation'],('ulduar','jormungar'):['The Halls of Winter','The Halls of Winter']}
