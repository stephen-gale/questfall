# Mobs the spawns' families can't tell apart, set by hand: (map, the kind the pocket came out as, which of them (None: all), what lives there in WoW).
SWAP=[('hinterlands','ooze',None,'jadeooze'),('hinterlands','wolf',0,'gryphon'), # Jade Oozes, Razorbeak Gryphons
('wetlands','ooze',0,'tarooze'), # Black Oozes
('desolace','banshee',None,'centaurghost'),('epl','banshee',None,'skelmage'),('silithus','banshee',None,'spectralfootman'),('silithus','zombie',None,'spectralfootman'), # Ghostly Raiders; Cursed Mages; Tortured Sentinels and Druids (Steve 2026-12-30)
('wetlands','banshee',None,'spectralfootman'), # Cursed Marines (WoW's are Human soldiers, see-through: Steve 2026-12-30)
('felwood','treant',0,'bogbeast'), # Warpwood Moss Flayers
('blastedlands','pactwarlock',1,'succubus'), # the Shadowsworn's demons
('tanaris','giant',0,'seagiant'), # Coast Striders
('azshara','naga',2,'seagiant'), # the Sons of Arkkoroc, whose own spots are out in the bay
('darkshore','crab',2,'threshadon'), # Darkshore Threshers, whose own spots are out at sea
# Spiders, by the body WoW's have: long smooth legs (spider), legs of thick spikes (spiderlurker, what they come out as), round and shaggy (tarantula).
('elwynn','spiderlurker',None,'tarantula'),('duskwood','spiderlurker',None,'spider'), # Forest Spiders; Black Widows, Green Recluses
('lochmodan','spiderlurker',(1,4),'tarantula'),('wetlands','spiderlurker',None,'spider'), # Forest Lurkers; Leech Stalkers
('hinterlands','spiderlurker',None,'spider'),('tirisfal','spiderlurker',None,'spider'), # the Witherbark's spiders; Night Web Spiders
('wpl','spiderlurker',1,'spider'),('deadwind','spiderlurker',None,'spider'), # Plague Lurkers; Deadwind Widows
('searinggorge','spiderlurker',(1,4,7),'spider'),('searinggorge','spiderlurker',None,'tarantula'), # Glassweb Spiders; Lava Spiders
('dustwallow','spiderlurker',1,'spider'), # Darkmist Spiders
('silithus','spiderlurker',(1,3),'spider'),('silithus','spiderlurker',None,'tarantula'), # Rock Stalkers; Sand Skitterers
('howlingfjord','spiderlurker',None,'spider'),('zuldrak','spiderlurker',None,'spider')] # Riven Widows; Trapdoor Crawlers
# The review of 2026-12-24 (every camp against WoW's own spawns and pictures): camps by their number in the zone (its `pockets`, from 0),
# set last of all. Most were a neighbouring zone's mobs, whose spawns WoW's tables list on both sides of a border; Deadwind's, Wintergrasp's
# and Crystalsong's had been made up. A zone built again from the source maps may number its camps otherwise: check its rows then.
PLACED={
'elwynn':{11:'gnoll',17:'wolf'},
'duskwood':{12:'worg'},
'westfall':{19:'boar'},
'arathi':{(15, 16):'vulture',7:'footpad'},
'hillsbrad':{5:'yeti'},
'silverpine':{(0, 10, 15):'gnoll',14:'zombie',21:'fencreeper'},
'tirisfal':{11:'bat',16:'gnoll'},
'wpl':{(5, 7):'ghoul',(8, 18, 27):'spiderlurker',6:'bogbeast',(11, 21):'plaguebear',15:'wolf',19:'minion'},
'epl':{16:'waterelemental'},
'badlands':{5:'blackdrake'},
'searinggorge':{3:'spider',18:'ironguard'},
'burningsteppes':{15:'blackdrake'},
'swampofsorrows':{17:'whelp'},
'deadwind':{(1, 9, 28):'phantomguest',(2, 6, 18, 22):'spectralpatron',(3, 10, 19):'ogremage',(4, 13, 24):'banshee',(8, 23, 29):'vulture',(14, 30):'ogre',(7, 25):'zombie',16:'phantomguest',26:'spectralpatron',31:'banshee'},
'darkshore':{7:'furbolg',14:'bear'},
'ashenvale':{8:'infernal',(15, 24):'bear'},
'stonetalon':{(4, 16):'kobold',5:'spiderlurker',21:'golemling'},
'barrens':{3:'kodo',12:'goblin',(16, 20):'windserpent'},
'mulgore':{(11, 20):'strider'},
'desolace':{3:'centaur',15:'satyr'},
'tanaris':{19:'scorpid'},
'ungoro':{6:'pterrordax',8:'lasher',12:'sailback',20:'ooze'},
'silithus':{12:'borer'},
'blastedlands':{3:'felhound'},
'azshara':{(7, 17, 19, 21, 22):'hippogryph'},
'felwood':{6:'satyr',14:'wolf',25:'owl',(8, 21, 23, 26):'plaguebear'},
'borean':{(10, 17):'snobold'},
'howlingfjord':{9:'bogbeast',10:'ironguard',17:'snobold',20:'iceelemental'},
'dragonblight':{19:'lasher'},
'grizzly':{14:'footpad',17:'ooze',(23, 28):'worg'},
'zuldrak':{9:'drakkari'},
'sholazar':{5:'sapphirewasp',28:'giraffe'},
'stormpeaks':{9:'snobold',17:'gnoll',18:'protodrake'},
'icecrown':{22:'fleshgiant',23:'frostwyrm'},
'crystalsong':{(2, 11):'satyr',(5, 18):'dryad',10:'treant',12:'wolf',14:'scalebane',15:'stag'},
'wintergrasp':{(0, 17, 22):'waterelemental',(3, 27):'stormrevenant',(4, 25):'lasher',(6, 16, 19, 28):'rockelemental',(7, 23, 26):'airelemental',(10, 30):'flamerevenant',(11, 24):'waterrevenant',(15, 20):'stonerevenant',(18, 29):'orc'},
'hellfire':{14:'rockflayer'},
'zangarmarsh':{19:'sporebat',7:'threshadon',(22, 25, 27):'basilisk',23:'marshstrider',26:'sporebat',29:'silithidwasp'},
'terokkar':{17:'ogremage',24:'spiderlurker'},
'nagrand':{(23, 25, 30):'waterelemental',26:'ogremage',28:'talbuk',31:'rockelemental',33:'clefthoof'},
'bladesedge':{19:'raptor'},
'shadowmoon':{22:'helboar'}}
def swapped(k,mobs):
    for z,a,n,b in SWAP:
        if z==k:
            at=[i for i,m in enumerate(mobs) if m==a]
            for i in at if n is None else [at[i] for i in n] if type(n) is tuple else at[n:n+1]:mobs[i]=b
    for at,b in PLACED.get(k,{}).items():
        for i in at if type(at) is tuple else (at,):mobs[i]=b
    return mobs
