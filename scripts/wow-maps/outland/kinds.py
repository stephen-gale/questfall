"""Which of our mobs a creature of Outland is, by its name (kinds.py's twin for WOW_SET=outland)."""
import re
NOT=r'trigger|bunny|invis|alarm bot|trip wire|guard post|\bstalker origin|target|marker|camera|dummy|visual|spawner|swamp gas|windy cloud|felmist|disturbance|vortex|vacillating|collapsing|rain \(|cannon|turret|ballista|\btent\b|relay|energy cell|simon|floaty|flavor|\bph\b|totem|lightsworn|clamp|tuber|fly target|kneel|\begg\b|corpse|slain|wounded|injured|captive|captured|prisoner|suspended|debilitated|enslaved netherwing|refugee|villager|orphan|citizen|vagrant|vagabond|pilgrim|\bkid\b|child|calf|peon|peasant|worker|slave$|drudge|drudger|wrekt slave|husk|riding|war horse|pink elekk|spawn$(?<!voidspawn)(?<!muck spawn)|recruit|trainee|neophyte combatant|grunt$(?<!bleeding hollow grunt)(?<!shattered hand grunt)|garadar|telaari|telhamat|telredor|orebor|allerian|honor hold|stormwind|nethergarde|darnassian|thrallmar|orgrimmar|darkspear|kor.kron|mag.har|stonebreaker|zabra.jin|swamprat|falcon watch|expedition|sporeggar|sylvanaar|evergrove|thunderlord|mok.nathal|ogri.la|skyguard|toshley|station |ruuan weald sister|area 52|stormspire|cosmowrench|protectorate|consortium|kirin.var apprentice|wildhammer|aldor|scryer|anchorite|sha.tar|sha.tari|shattered sun|caravan|high elf|bat rider|tuurem|redeemed|sober|shock|unyielding (footman|knight|sorcerer)|spirit of the past|ancient orc|agitated orc|orc ancestor|cleric of karabor|fallen druid|garrosh|halaani|fei fei|heckling|boom bot|death machine|shadowmoon peon|dragonmaw peon|elekk demolisher|cavalier$(?<!eclipsion cavalier)|vindicator$(?<!disembodied vindicator)|cosmetic|event|overseer.s|eye stalk|death.s (might|watch)|slaver x|razaani light|electromental|eye of'
K=[
 # the Legion and its works
 (r'fel reaver','felreaver'),(r'mo.arg|cyber-rage|over-smith|doomsmith|deathforge (technician|guardian|smith)|furnace guard|cataclysm overseer','moarg'),(r'gan.arg|artifact seeker|doomforge|deathforge attendant','ganarg'),
 (r'wrathguard|wrath (herald|bringer|corruptor)|wrathbringer|felguard|terrorguard|terrormaster|anger guard|forge camp legionnaire|legionnaire|fel soldier|fel handler|illidari (taskmaster|agonizer|overseer|jailor|painlasher)|mageslayer','felguard'),
 (r'wrathwalker|abyssal|infernal|flamebringer','infernal'),(r'doomguard','doomguard'),(r'eredar','eredar'),(r'felblade|dreadcaller|dread','dreadlord'),
 (r'terrorfiend|fear fiend|flesh beast|horror|fiendling|terror','terrorfiend'),(r'felhound|wrath hound|netherhound|hound of culuthas|mana seeker','felhound'),
 (r'sister of|mistress|maiden|deathwhisperer|temptress','succubus'),(r'imp$|fel spark|fel sprite|scorch imp','imp'),(r'satyr|shadowhoof','satyr'),(r'demon hunter|shadowstalker|illidari (shocktrooper|ravager)','demonhunter'),
 (r'infernal warbringer|shadow council|cabal|kil.sorrow|deathforge summoner|razaani x','pactwarlock'),
 # void and arcane
 (r'voidwraith|voidshrieker|void waste|warp (aberration|monstrosity)|voidcaller','voidwraith'),(r'void','voidwalker'),(r'mana wraith|mana beast|nether anomaly|arcane|abjurist x','arcaneelemental'),
 # the peoples
 (r'arakkoa|skettis|shienor|skithian|lithic|shalassi|haal.eshi|grishna|vekh.nir|lashh.an|ruuan.ok|dark conclave|time-lost|raven-priest|deathtalon','ARAK'),
 (r'(shattered hand|bleeding hollow|bonechewer).*(warlock|mage|necrolyte|evoker|shaman|tormentor|neophyte)|felblood','felorccaster'),(r'shadowmoon (zealot|darkweaver|chosen|harbinger)|sunfury warlock x','felorccaster'),
 (r'bleeding hollow worg|dire wolf|dark worg|battle worg|timber worg','worg'),(r'shattered hand|bleeding hollow|bonechewer|shadowmoon (slayer|scout)|warbringer','felorc'),
 (r'dragonmaw.*(shaman|subjugator|ascendant)','orccaster'),(r'dragonmaw','orc'),
 (r'(murkblood|vir.aani|dreghood|ashtongue|wrekt).*(shaman|seer|oracle|mystic|druid|arcanist|putrifier|witchdoctor|handler)','brokenseer'),(r'murkblood|vir.aani|dreghood|ashtongue|wrekt','broken'),
 (r'(umbrafen|feralfen|daggerfen|windyreed).*(shaman|seer|oracle|mystic|druid|arcanist|putrifier|witchdoctor|handler)','lostone'),(r'murkblood|vir.aani|wrekt|dreghood|ashtongue|umbrafen|feralfen|daggerfen|windyreed|mana-debt','lostone'),
 (r'(firewing|sunfury|eclipsion).*(warder|magister|nethermancer|warp|arcanist|spellbinder|archmage|conjurer|geologist|researcher|arch mage|astromancer|summoner|flamekeeper|eradicator|bloodwarder)','bloodelfcaster'),(r'firewing|sunfury|eclipsion|seasoned magister','bloodelf'),(r'dragonhawk','dragonhawk'),
 (r'(ethereal|ethereum|zaxxis|bash.ir|razaani|unbound|nexus).*(nethermancer|arcanist|nullifier|nexus|archon|researcher)','etherealcaster'),(r'ethereal|ethereum|zaxxis|bash.ir|razaani|ethereum','ethereal'),
 (r'(ango.rosh|boulderfist|warmaul|gordunni|bladespire|bloodmaul|boulder.mok|dullgrom).*(shaman|mage|mystic|warlock|souleater|elementalist|geomancer|battlemage)','ogremage'),(r'ango.rosh|boulderfist|warmaul|gordunni|bladespire (brute|crusher|enforcer|cook)|bloodmaul|boulder.mok|dullgrom|crippler','ogre'),
 (r'(bloodscale|darkcrest|coilskar|coilfang).*(siren|sorceress|enchantress|wavecaller|oracle|emissary)','nagacaster'),(r'bloodscale|darkcrest|coilskar (?!cobra)|coilfang','naga'),
 (r'auchenai (death-speaker|doomsayer|soulpriest|necromancer)','auchenaipriest'),(r'auchenai','auchenai'),(r'twilight|cryomancer','duskdoomsayer'),(r'wyrmcult|felsworn','pactenforcer'),(r'auchenai|lost spirit|unliving|ghostly|apparition|spirit$(?<!earth spirit)(?<!lake spirit)|disembodied|severed|tormented|ancestor|vengeful draenei|kirin.var','apparition'),(r'skeleton|broken skel|husk|withered corpse','brute'),
 # beasts
 (r'ravager|lashtail|daggermaw|razorfang|thornfang|quillfang|gore-scythe|razorthorn|rip-blade|flayer x','ravager'),(r'helboar|felboar|shard-hide','helboar'),(r'sporebat','sporebat'),(r'eel$|frenzy','EEL'),
 (r'fungal giant|bog lord|withered giant|marsh lurker|sporelok','fungalgiant'),(r'marshfang|marsh walker x','ravager'),(r'fen strider|marsh walker|lagoon walker|bog strider|fenclaw|fen walker','marshstrider'),
 (r'umbraglow|bogflare|fenglow|marshlight|stinger|needler','silithidwasp'),(r'hydra','hydra'),(r'bogstrok','bogstrok'),(r'threshalisk','threshadon'),(r'stomper|trampler','marshstrider'),
 (r'clefthoof','clefthoof'),(r'talbuk','talbuk'),(r'elekk','elekk'),(r'windroc|bonelasher|carrion|vulture|buzzard','windroc'),(r'kaliri|swooper|raven$','windroc'),
 (r'warp (stalker|hunter|chaser)|blackwind warp|ridgespine','warpstalker'),(r'phase hunter|phase wyrm|nether beast|mana snapper','manawyrm'),(r'nether ray|aether ray|netherskate|netherwing ray','netherray'),(r'nether drake|netherwing drake|fey drake|netherwing','netherdrake'),(r'swiftwing','felhound'),
 (r'dreadfang|widow|lurker','spiderlurker'),(r'teromoth|silkwing|moth','moth'),(r'scorpid|pincer','scorpid'),(r'basilisk|petrifier|chomper|devourer|gazer','basilisk'),(r'crust burster|burster|tunneler|tunneller','borer'),
 (r'rock flayer|flayer|ripper','rockflayer'),(r'lynx|sabercat','frostsaber'),(r'diemetradon','sailback'),(r'cobra|serpent','serpent'),(r'chimaera|scalewing','chimaera'),(r'owl$','owl'),(r'raptor','raptor'),(r'crocolisk','crocolisk'),(r'stonescythe whelp|blackwhelp|whelp','blackwhelp'),(r'stonescythe|dredger|crawler|bonecrawler','rockflayer'),
 # stone, storm, root and rot
 (r'colossus|crimson|crystal','colossus'),(r'rumbler|earth spirit|enraged crusher|crusher$|breaker$|thunderer|farahlon giant|son of corok','rockelemental'),(r'dust howler|storm rager|cyclone|windcaller','airelemental'),(r'lake|wave-spirit|elemental$(?<!searing elemental)|water','waterelemental'),(r'searing|fire-soul|flame','golemling'),
 (r'lasher|snapper','lasher'),(r'leafbeard|root-walker|forest-rager|sapling','treant'),(r'ooz|blistering|sludge|muck|black blood|mutant','ooze'),(r'cave bat|shredder','bat'),
]
ARAK=r'soulcaller|high priest|worshipper|windwalker|sorcerer|oracle|harbinger|stormcaller|cloudgazer|shadowmancer|raven-priest|scorncrow|keeneye|surger'
def kind(n,c):
    n=n.lower()
    if c['type'] in(8,11,12) or c['npc'] or re.search(NOT,n):return None
    for r,k in K:
        if re.search(r,n):
            if k=='EEL':return None
            if k=='ARAK':return 'arakkoamage' if re.search(ARAK,n) else 'arakkoa'
            return k
    return None
# How they stand in till they're built: a kind of ours that isn't in the game yet falls to the nearest that is.
UNTIL={} # (a kind not in the game yet, and the nearest of ours that stands in for it)
EXTRA={}
WOW=dict(hellfire='Hellfire Peninsula',zangarmarsh='Zangarmarsh',terokkar='Terokkar Forest',nagrand='Nagrand',bladesedge="Blade's Edge Mountains",netherstorm='Netherstorm',shadowmoon='Shadowmoon Valley')
# What each zone is known for, placed first: the spawn tables' crowds would else push out the thinly spread beasts.
ICON=dict(hellfire=['felorc','felorccaster','helboar','ravager','felguard','voidwalker','ganarg','windroc','arakkoa','colossus'],zangarmarsh=['sporebat','fungalgiant','marshstrider','naga','nagacaster','lostone','ogre','hydra','silithidwasp','bogstrok'],
 terokkar=['arakkoa','arakkoamage','warpstalker','worg','spiderlurker','bloodelfcaster','ethereal','moth','windroc','auchenai','apparition'],nagrand=['talbuk','clefthoof','elekk','windroc','ogre','broken','brokenseer','voidwalker','rockelemental','waterelemental','pactwarlock'],
 bladesedge=['ogre','ogremage','rockflayer','arakkoa','netherray','netherdrake','felguard','ravager','moth','terrorfiend'],netherstorm=['manawyrm','bloodelf','terrorfiend','bloodelfcaster','ethereal','warpstalker','felhound','voidwraith','netherray','lasher','arcaneelemental','ganarg'],
 shadowmoon=['felorc','bloodelf','helboar','demonhunter','naga','broken','brokenseer','netherdrake','orc','sailback','rockflayer','felguard','infernal'])
# Where each guardian waits (map %): the reaver's round, the bog, Skettis's lake, the ogres' hill, Gruul's sons' valley, Manaforge Ultris's heights, the Black Temple's gate.
LAIR=dict(hellfire=(62,36),zangarmarsh=(84,42),terokkar=(74,84),nagrand=(33,22),bladesedge=(62,20),netherstorm=(70,46),shadowmoon=(66,42))
# Where each zone lies in the world (WORLD_AT's scale, src/engine/maps/index.ts): through the Dark Portal, east of the old continents.
AT=dict(hellfire=(13,2),zangarmarsh=(11.8,1.8),terokkar=(12.2,3),nagrand=(11.2,3),bladesedge=(11.8,.7),netherstorm=(13,.3),shadowmoon=(13.3,3.4),
  # its dungeons (dungeons.txt), each by its way in
  ramparts=(12.9,2),bloodfurnace=(13,2),shatteredhalls=(13,1.9),slavepens=(11.8,1.7),underbog=(11.9,1.7),steamvault=(11.8,1.6),manatombs=(12.2,3.3),auchenai=(12.1,3.4),sethekk=(12.3,3.4),shadowlab=(12.2,3.5),mechanar=(13.3,.4),botanica=(13.4,.3),arcatraz=(13.4,.5),
  oldhillsbrad=(8.4,9.1),blackmorass=(8.5,9.2),magisters=(9.6,.2),
  # its raids
  karazhan=(9.6,10.1),gruulslair=(11.7,.8),magtheridonslair=(13,2.1),serpentshrine=(11.9,1.6),tempestkeep=(13.5,.4),hyjalsummit=(8.6,9.1),blacktemple=(14.2,4.6),zulaman=(9.5,.6),sunwell=(9.7,.1))
