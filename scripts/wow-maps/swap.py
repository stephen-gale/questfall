# Mobs the spawns' families can't tell apart, set by hand: (map, the kind the pocket came out as, which of them (None: all), what lives there in WoW).
SWAP=[('hinterlands','ooze',None,'jadeooze'),('hinterlands','wolf',0,'gryphon'), # Jade Oozes, Razorbeak Gryphons
('wetlands','ooze',0,'tarooze'), # Black Oozes
('felwood','treant',0,'bogbeast'), # Warpwood Moss Flayers
('blastedlands','pactwarlock',1,'succubus'), # the Shadowsworn's demons
('tanaris','giant',0,'seagiant'), # Coast Striders
('azshara','naga',2,'seagiant'), # the Sons of Arkkoroc, whose own spots are out in the bay
('darkshore','crab',2,'threshadon')] # Darkshore Threshers, whose own spots are out at sea
def swapped(k,mobs):
    for z,a,n,b in SWAP:
        if z==k:
            at=[i for i,m in enumerate(mobs) if m==a]
            for i in at if n is None else at[n:n+1]:mobs[i]=b
    return mobs
