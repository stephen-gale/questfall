from paths import W,HERE
import re,pickle,sys
sys.path.insert(0,W+'py')
def rows(line):
    # split SQL VALUES into tuples
    i=line.index('VALUES')+6; out=[];n=len(line);cur=None
    while i<n:
        c=line[i]
        if cur is None:
            if c=='(' : cur=[];buf='' ;i+=1;continue
            i+=1;continue
        if c=="'":
            j=i+1;s=[]
            while line[j]!="'":
                if line[j]=='\\': s.append(line[j+1]);j+=2
                else:s.append(line[j]);j+=1
            buf=''.join(s);i=j+1;continue
        if c==',': cur.append(buf);buf='';i+=1;continue
        if c==')': cur.append(buf);out.append(cur);cur=None;i+=1;continue
        k=i
        while line[k] not in ",)'": k+=1
        buf=line[i:k];i=k
    return out
want={'creature_template','creature','creature_movement','gameobject','gameobject_template','creature_spawn_entry','areatrigger_teleport'}
T={k:[] for k in want}
for l in open(W+'db.sql',encoding='utf8',errors='replace'):
    if l.startswith('INSERT INTO `'):
        t=l[13:l.index('`',13)]
        if t in want:T[t]+=rows(l)
f=float
D={}
D['ct']={int(r[0]):dict(name=r[1],sub=r[2],lo=int(r[3]),hi=int(r[4]),fac=int(r[9]),fam=int(r[11]),type=int(r[12]),npc=int(r[16]),rank=int(r[33]),loot=int(r[56])) for r in T['creature_template']}
alt={}
for r in T['creature_spawn_entry']: alt.setdefault(int(r[0]),[]).append(int(r[1]))
D['cr']=[(int(r[0]),int(r[1]) or alt.get(int(r[0]),[0])[0],int(r[2]),f(r[4]),f(r[5]),f(r[6]),f(r[7])) for r in T['creature']]
D['mv']={}
for r in T['creature_movement']: D['mv'].setdefault(int(r[0]),[]).append((f(r[2]),f(r[3]),f(r[4])))
D['gt']={int(r[0]):(int(r[1]),r[3]) for r in T['gameobject_template']}
D['go']=[(int(r[1]),int(r[2]),f(r[4]),f(r[5]),f(r[6])) for r in T['gameobject']]
D['at']=T['areatrigger_teleport']
import lupa
def lua(files):
    L=lupa.LuaRuntime(register_eval=False,attribute_filter=lambda o,a,s:(_ for _ in ()).throw(AttributeError()))
    L.execute('os=nil io=nil require=nil package=nil debug=nil pfDB=setmetatable({},{__index=function(t,k) local v={} rawset(t,k,v) return v end})')
    for x in files: L.execute(open(x,encoding='utf8').read())
    return L.globals().pfDB
p=W+'ext/shagu_pfQuest/db/'
db=lua([p+'units.lua',p+'objects.lua',p+'zones.lua',p+'enUS/units.lua',p+'enUS/objects.lua',p+'enUS/zones.lua'])
def co(t):return {int(k):dict(c=[tuple(v2.values()) for v2 in v['coords'].values()] if v['coords'] else [],fac=v['fac'],lvl=v['lvl']) for k,v in t.items()}
D['un']=co(db.units.data);D['ob']=co(db.objects.data)
D['unn']=dict(db.units.enUS.items());D['obn']=dict(db.objects.enUS.items());D['zn']=dict(db.zones.enUS.items())
D['zs']={int(k):tuple(v.values()) for k,v in db.zones.data.items()}
pickle.dump(D,open(W+'d.pkl','wb'))
print({k:len(v) for k,v in D.items()})
