# Mobs the spawns' families can't tell apart, set by hand: (map, the kind the pocket came out as, which of them (None: all), what lives there in WoW).
SWAP=[('hinterlands','ooze',None,'jadeooze'),('hinterlands','wolf',0,'gryphon'), # Jade Oozes, Razorbeak Gryphons
('wetlands','ooze',0,'tarooze'), # Black Oozes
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
def swapped(k,mobs):
    for z,a,n,b in SWAP:
        if z==k:
            at=[i for i,m in enumerate(mobs) if m==a]
            for i in at if n is None else [at[i] for i in n] if type(n) is tuple else at[n:n+1]:mobs[i]=b
    return mobs
