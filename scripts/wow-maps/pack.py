"""The finished zones ($WOW_MAPS/zones/<key>.json) packed for the game -> src/engine/maps/data.ts"""
from paths import W,HERE,SET
import json,itertools,collections
# The game's ids: the zones that were there before keep theirs, so saves and seeds hold; the rest go by their map's key.
ID=dict(elwynn='plains',duskwood='haunted',ashenvale='moonwood',stonetalon='canyons',swampofsorrows='swamp',stranglethorn='jungle',feralas='forest',tanaris='desert',azshara='cove',ungoro='crater',burningsteppes='peaks',wpl='plague',winterspring='snow',deadmines='cave',scholomance='crypt')
ZONES='elwynn duskwood westfall redridge dunmorogh lochmodan wetlands arathi hillsbrad alterac hinterlands silverpine tirisfal wpl epl badlands searinggorge burningsteppes swampofsorrows blastedlands deadwind stranglethorn teldrassil darkshore ashenvale stonetalon barrens durotar mulgore thousandneedles desolace feralas dustwallow tanaris ungoro silithus azshara felwood winterspring moonglade'.split()
DUNGEONS='ragefire wailingcaverns deadmines shadowfang blackfathom stockade gnomeregan razorfenkraul scarletgraveyard scarletlibrary scarletarmoury scarletcathedral razorfendowns uldaman zulfarak maraudon sunkentemple blackrockdepths lowerblackrock upperblackrock diremauleast diremaulwest diremaulnorth scholomance stratholmeliving stratholmedead'.split()
of=lambda k:ID.get(k,k)
from swap import swapped
def rle(rows):
    """Each row its runs, a count before any run longer than one: '12#3.=' """
    return '|'.join(''.join((str(n) if n>1 else '')+c for c,g in itertools.groupby(r) for n in [len(list(g))]) for r in rows)
n1=lambda v:round(float(v),1)
def zone(k):
    d=json.load(open(W+'zones/%s.json'%k));look=d['look'];grey=look=='canyonsgrey'
    o=dict(name=d['name'],sett=d['sett'],w=d['w'],h=d['h'],look='canyons' if grey else look)
    if grey:o['grey']=True
    if d.get('dungeon'):o['dungeon']=True
    if d.get('hall'):o['hall']=d['hall']
    if d.get('bosses'):o['raid']=True
    o['settle']=[n1(v) for v in d['settle']];o['lair']=[n1(v) for v in d['lair']]
    if d.get('bosses'):o['bosses']=d['bosses']
    if d.get('apart'):o['apart']=d['apart']
    o['marks']=[[m['name'],'' if m['kind']=='-' else m['kind'],n1(m['x']),n1(m['y'])] for m in d['marks']]
    mobs=swapped(k,[p['mob'] for p in d['pockets']])
    o['pockets']=[[m,p['tier'],1 if p.get('lone') else 0,[[int(round(a)) for a in h] for h in p['homes']]] for m,p in zip(mobs,d['pockets'])]
    o['chests']=[[int(a) for a in c] for c in d['chests']]
    o['rows']=rle(d['rows'])
    if d.get('alt'):o['alt']=rle(d['alt'])
    return o
def far():
    """Another continent's zones (WOW_SET), to a file of their own that continents.ts takes in: src/engine/maps/<set>.ts"""
    import sys,os;sys.path.insert(0,HERE+SET);import importlib.util as u
    f=u.spec_from_file_location('far',HERE+SET+'/kinds.py');K=u.module_from_spec(f);f.loader.exec_module(K)
    have=set(json.load(open(W+'types.json'))['names']);T=SET.capitalize()
    L=['// %s\'s zones as laid out from their WoW maps: written by scripts/wow-maps/pack.py (WOW_SET=%s), never by hand (docs/zone-maps.md).'%(T,SET),"import type { FarZone } from './continents';",'',
        'export type %sId = '%T+' | '.join("'%s'"%k for k in K.AT)+';','','export const %s: Record<%sId, FarZone> = {'%(SET.upper(),T)]
    for k in K.AT:
        o=dict(zone(k),continent=getattr(K,'CONTINENT',{}).get(k,SET),at=K.AT[k])
        for p in o['pockets']:
            if p[0] not in have:p[0]=K.UNTIL[p[0]]
        L.append('  %s: {'%k)
        for a in o:L.append('    %s: %s,'%(a,json.dumps(o[a],ensure_ascii=False,separators=(',',':'))))
        L.append('  },')
    L.append('};\n');open(HERE+'../../src/engine/maps/%s.ts'%SET,'w').write('\n'.join(L));print(len(K.AT),sum(map(len,L))//1024,'KB')
if __name__=='__main__' and SET:far()
elif __name__=='__main__':
    L=['// Every zone and dungeon as laid out from its WoW map: written by scripts/wow-maps/pack.py, never by hand (docs/zone-maps.md).',"import type { ZoneMap } from './types';",'',
        "/** The zones, then the dungeons (zones like the rest: Steve, 2026-12-23), as `pack.py` lists them. */",
        'export type ZoneId = '+' | '.join("'%s'"%of(k) for k in ZONES+DUNGEONS)+';','','export const MAPS: Record<ZoneId, ZoneMap> = {']
    for k in ZONES+DUNGEONS:
        o=zone(k);L.append('  %s: {'%of(k))
        for a in o:L.append('    %s: %s,'%(a,json.dumps(o[a],ensure_ascii=False,separators=(',',':'))))
        L.append('  },')
    L.append('};\n')
    open(HERE+'../../src/engine/maps/data.ts','w').write('\n'.join(L))
    print(len(ZONES),len(DUNGEONS),sum(map(len,L))//1024,'KB')
