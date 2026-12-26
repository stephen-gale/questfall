"""Which of our mobs a creature of the Burning Crusade's four starting zones is, by its name (kinds.py's twin for WOW_SET=newlands)."""
import re
NOT=r'trigger|bunny|invis|dummy|target|emitter|controller|shaker|corpse|captive|captured|survivor|citizen|apprentice|ranger$|silvermoon|guardian$|magister|warlock|royal guard|trainee|instructor|champion|worker|miner|logger|axeman|defender|peacekeeper|bodyguard|gladiator|peon|frenzy|webbed|elekk|hawkstrider|minor |spirit of|restless spirit|aspect of|watery aspect|proselyte|injured|event|hatchling$(?<!hatchling)|leper gnome|void critter|stillpine|hand of argus|blade of argus|headless|scout$(?<!sentinel scout)(?<!blood elf scout)(?<!darnassian scout)|generator|eye of'
K=[
 (r'fleet (defender|guard)','fleetdefender'),(r'scarlet miner','scarletminer'),(r'scarlet peasant','scarletpeasant'),(r'scarlet infantry','scarletinfantry'),(r'scarlet marksman','scarletmarksman'),(r'scarlet medic','scarletmedic'),(r'scarlet captain','scarletcaptain'),(r'scarlet preacher','inquisitor'),
 (r'havenshire (stallion|mare|colt|horse)','havenhorse'),(r'(farm|havenshire|avalon).*hound','warhound'),(r'(scarlet|hearthglen|tirisfal) (crusader|commander|champion|soldier|cavalier)','crusader'),
 (r'dragonhawk','dragonhawk'),(r'springpaw|ghostclaw','lynx'),(r'nightstalker','panther'),
 (r'wretched','wretched'),(r'zombified grimscale','murloc'),(r'(grimscale|siltfin|blacksilt) (seer|oracle|tidecaller)','tideseer'),(r'grimscale|siltfin|blacksilt','murloc'),
 (r'mana wyrm|mana serpent|arcane devourer','manawyrm'),(r'mana stalker|arcane wraith','arcaneelemental'),(r'arcane patroller|arcane reaver','arcaneguard'),
 (r'tender|green keeper|corrupted (treant|stomper)','treant'),
 (r'mummified headhunter','mossflayer'),(r'(amani|shadowpine).*(shadowpriest|hexxer|witch|oracle|shadowcaster)','foresttrollhexer'),(r'amani axe','foresttrollaxe'),(r'shadowpine|amani','foresttroll'),
 (r'rotlimb|gangled|risen (hungerer|stalker)','ghoul'),(r'plaguebone|dreadbone|deathcage','minion'),(r'angershade|darkwraith|phantasmal','apparition'),(r'nerubis|creeper','nerubian'),
 (r"quel.dorei ghost|ravening apparition",'apparition'),(r'fallen ranger','apparition'),(r'wailer','banshee'),(r'stonewing','gargoyle'),(r'deatholme','necromancer'),
 (r'mistbat|scourgebat','bat'),(r'spindleweb|myst (spinner|leecher)','spider'),(r'blackpaw shaman','gnollmystic'),(r'blackpaw','gnoll'),
 (r'sentinel (spy|infiltrator)|darnassian (scout|huntress)','nightelf'),(r'darnassian druid','nightelfdruid'),
 (r'snapper|rotting crawler','turtle'),
 (r'root (trapper|thresher)|root lasher|lasher|mutated (constrictor|tangler)','lasher'),(r'crawler','crab'),(r'moongraze','stag'),(r'moth|flutterer','moth'),(r'volatile mutation','proteanhorror'),
 (r'ravager|bloodmyst hatchling','ravager'),(r'timberstrider','strider'),(r'owlkin|owlbeast|wildkin','owlbeast'),
 (r'(wrathscale|bloodcursed).*(siren|sorceress|screamer)','nagacaster'),(r'wrathscale|bloodcursed naga','naga'),(r'bloodcursed voyager','naga'),
 (r'sunhawk (reclaimer|pyromancer)','bloodelfcaster'),(r'sunhawk|blood elf (scout|bandit)','bloodelf'),
 (r'bristlelimb (windcaller|shaman)','furbolgshaman'),(r'bristlelimb','furbolg'),(r'gemologist','goblincaster'),(r'venture co','goblin'),(r'flaming aspect','golemling'),
 (r'bear$','bear'),(r'veridian','whelp'),(r'fouled water','waterelemental'),(r'(nazzivus|axxarien) (hellcaller|summoner|felsworn)','satyrcaster'),(r'(nazzivus|axxarien) (rogue|shadowstalker|trickster)','satyrrogue'),(r'nazzivus|axxarien','satyr'),
 (r'void anomaly','voidwalker'),(r'stinkhorn','silithidwasp'),
]
# (names a rule of NOT would drop: Blood Elf Scouts are Shadow Ridge's, Darnassian ones the West Sanctum's.)
KEEP=r'^(?!.*(citizen|ghoul|ghost|cannon|worker)).*(scarlet|hearthglen|tirisfal|havenshire)|blood elf scout|darnassian scout|crazed wildkin$|grimscale'
def kind(n,c):
    n=n.lower()
    if c['type'] in(8,10,11,12) or c['npc'] or (re.search(NOT,n) and not re.search(KEEP,n)):return None
    for r,k in K:
        if re.search(r,n):return k
    return None
# A kind of ours not in the game yet, and the nearest that stands in for it.
UNTIL={}
EXTRA=dict(enclave=[('fleetdefender',62,81.5),('fleetdefender',62.5,85),('scarletmarksman',63.5,74.5),('scarletinfantry',57,55.5)])   # (the harbour's guard and the Overlook's, there only for a quest)
WOW=dict(enclave='Plaguelands: The Scarlet Enclave',eversong='Eversong Woods',ghostlands='Ghostlands',azuremyst='Azuremyst Isle',bloodmyst='Bloodmyst Isle')
# What each zone is known for, placed first: the spawn tables' crowds would else push out the thinly spread.
ICON=dict(enclave=['fleetdefender','scarletminer','scarletpeasant','scarletinfantry','scarletmarksman','scarletmedic','scarletcaptain','havenhorse','crusader','inquisitor','warhound'],
 eversong=['dragonhawk','lynx','wretched','murloc','manawyrm','treant','foresttroll','foresttrollaxe','ghoul','arcaneelemental','arcaneguard'],
 ghostlands=['foresttroll','foresttrollhexer','nerubian','gargoyle','gnoll','lynx','murloc','nightelf','necromancer','apparition','bat','mossflayer','ghoul'],
 azuremyst=['moth','stag','owlbeast','furbolg','naga','lasher','murloc','ravager','bloodelf','goblin','strider','panther','proteanhorror'],
 bloodmyst=['satyr','bloodelf','bloodelfcaster','owlbeast','whelp','ravager','furbolg','naga','lasher','waterelemental','spider','bear','voidwalker'])
# Where each guardian waits (map %): Chieftain Zul'Marosh by Zeb'Watha, Dar'Khan in Deatholme, Warlord Sriss'tiz by Tides' Hollow, Sironas under the Vector Coil, Valroth before Scarlet Hold.
LAIR=dict(enclave=(63,65),eversong=(61,86),ghostlands=(34,88),azuremyst=(29,74),bloodmyst=(14,58))
# Where each zone lies in the world (WORLD_AT's scale, src/engine/maps/index.ts): Quel'Thalas north of the Plaguelands, the isles off Teldrassil.
AT=dict(enclave=(12.9,1.7),eversong=(9.4,-.3),ghostlands=(9.5,.4),azuremyst=(.3,1.6),bloodmyst=(.4,.7))

# Which of the old continents each is on (they aren't one of their own).
CONTINENT=dict(enclave='eastern',eversong='eastern',ghostlands='eastern',azuremyst='kalimdor',bloodmyst='kalimdor')
