"""Which mobs leave you be till you hit them, as WoW has each by its own name in its own place (Steve 2026-12-30) -> src/engine/temperList.ts and tempers.txt.
    npx esbuild scripts/temper/dump.ts ...; python3 load.py /tmp/temper ...; python3 temper.py /tmp/temper    (dump.ts and load.py say how; dbc/ out of github
    wowgaming/client-data's data.zip beside them: Faction.dbc, FactionTemplate.dbc)
A creature minds a side by its faction (FactionTemplate.dbc: whom it counts as enemies; for one with a reputation, what a new character's starts at). The old world's go by
cmangos's Classic tables; Outland's and Northrend's, and the named, by its WotLK ones, and only where AzerothCore's don't call them hostile."""
import json,re,struct,sys,os
from collections import defaultdict
D=sys.argv[1];HERE=os.path.dirname(os.path.abspath(__file__))
def dbc(n):
    b=open(f'{D}/dbc/{n}.dbc','rb').read();_,r,f,s,t=struct.unpack_from('<4s4I',b)
    return {x[0]:x for x in(struct.unpack_from(f'<{s//4}i',b,20+i*s) for i in range(r))}
FT,FA=dbc('FactionTemplate'),dbc('Faction')
RACES={'A':(1,3,4,7,11),'H':(2,5,6,8,10)}
def minds(f,side):
    r=FT.get(f)
    if not r:return None
    bit,own=((2,1),(4,2))[side=='H'];fa=FA.get(r[1])
    if fa and fa[1]>=0:
        for i in range(4):
            if fa[2+i] and any(fa[2+i]>>(x-1)&1 for x in RACES[side]) or(not fa[2+i] and i==0):return fa[10+i]<-3000
    return bool(r[5]&(1|bit)) or own in r[6:10]
T=json.load(open(D+'/wow.json'));O=json.load(open(D+'/ours.json'));N=defaultdict(list)
for x in T['all']:N[x['name']].append(x)
# Settled by hand: the tables' own oddities.
BY_HAND={'Felhound Defender':'both',"Gan'arg Underling":'both', # (the Legion's own, friendly in the tables only while an event's off)
  'Mature Netherwing Drake':'none', # (hated, but you feed them within arm's reach: cmangos has them never come at you)
  "Kor'kron Reaver":'A',"Kor'kron Battle-Mage":'A',"Nal'taszar":'none',
  'Rockjaw Trogg':'both'} # (neutral in WoW, alone of its troggs; Steve 2027-01-02: "troggs temper should be aggressive")
def temper(name,strict=False):
    """Whom it comes at on sight: both, A, H or none; None: WoW's tables have nobody of that name."""
    if name in BY_HAND:return BY_HAND[name]
    r=N.get(name,[]);c=[x for x in r if x['w']=='classic' and x['n']] or [x for x in r if x['n']] or r
    if not c:return None
    f=[x['faction'] for x in c]
    if strict or c[0]['w']=='wotlk':f+=[T['ac'][str(x['e'])] for x in c if str(x['e']) in T['ac']]
    s=''.join(k for k in'AH' if any(minds(q,k) for q in f));return{'AH':'both','':'none'}.get(s,s)
# (These turn on you once spoken to or shown, or when their quest is under way: a side that sees a friend till then still fights them here.)
TURNS={'Garwal','Nexus-King Salhadaar','Talonpriest Ishaal','Talonpriest Skizzik','Talonpriest Zellek','Mogor','Instructor Hroegar','Ricter','Alina','Dermot','Kegan Darkmar'}
seen=defaultdict(set);calm=defaultdict(set);angry=defaultdict(set);sides={'A':defaultdict(set),'H':defaultdict(set)};P=set(O['passive']);unknown=[]
for z,ks in O['local'].items():
    for k,n in ks.items():
        t=temper(n)
        if t is None:unknown.append(n);t='none' if k in P else 'both'
        seen[t].add(n)
        if t=='none' and k not in P:calm[z].add(k)
        if t in'AH' or t=='both':
            if k in P:angry[z].add(k)
            if t in'AH':sides['H' if t=='A' else 'A'][z].add(k)
named={'none':set(),'A':set(),'H':set()}
for l in(O['rares'],O['villains']):
    for z,v in l.items():
        for k,n in v:
            t='both' if n in TURNS else temper(n,True) or 'both';seen[t].add(n)
            if t!='both':named[t].add(n)
for n in O['coats'].values():seen[temper(n) or 'both'].add(n)
row=lambda d:'{\n'+''.join(f"  {z}: '{' '.join(sorted(d[z]))}',\n" for z in O['local'] if d.get(z))+'}'
q=lambda s:'['+', '.join("'"+n.replace("'","\\'")+"'" for n in sorted(s))+']'
open(HERE+'/../../src/engine/temperList.ts','w').write(f"""// Made by scripts/temper/temper.py from WoW's own tables (who counts whom an enemy): change that and make it again.
type Rows = Readonly<Record<string, string>>;
/** Kinds that leave you be in a place, though not everywhere (PASSIVE, tuning.ts). */
export const CALM: Rows = {row(calm)};
/** Those of PASSIVE that come for you there. */
export const ANGRY: Rows = {row(angry)};
/** Kinds that leave only one side be: friends of theirs, or no quarrel with them. */
export const CALM_TO: Readonly<Record<'alliance' | 'horde', Rows>> = {{ alliance: {row(sides['A'])}, horde: {row(sides['H'])} }};
/** The rare elites and villains that leave you be (every other comes for you, whatever its kind does), and those that leave only one side be. */
export const CALM_NAMED = {{ both: {q(named['none'])},
  alliance: {q(named['H'])},
  horde: {q(named['A'])} }};
""")
HEAD={'none':'leaves you be till you hit it','both':'comes for you','A':'comes for the Alliance only','H':'comes for the Horde only'}
open(HERE+'/tempers.txt','w').write("# Every mob, rare elite and villain by its name in WoW, and whom it comes for on sight there. Made by temper.py; src/engine/temper.test.ts fails if a mob isn't here.\n"+''.join(f"\n@{k}  ({HEAD[k]})\n"+'\n'.join(sorted(seen[k]))+'\n' for k in('none','A','H','both')))
print({k:len(v) for k,v in seen.items()},'not in the tables:',len(unknown),unknown[:20])
