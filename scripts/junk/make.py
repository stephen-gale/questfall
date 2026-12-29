"""Grey junk after WoW's own (Steve 2026-12-28; docs/junk.md): works out what each of our mobs leaves in each place it lives, from what
WoW's creature of its name there leaves, and writes src/engine/junkList.ts and the list in docs/junk.md. First loot.py and dump.ts, into $WORK; then
    WORK=<dir> python3 scripts/junk/make.py
Each is WoW's own creature's by name (its pockets' too where its body has little); else what the three of its kind nearest its level
leave; else what all of its type (beast, undead...) near its level do. Which of WoW's pictures each has is icons.txt."""
import json, os, re
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.environ['WORK'] + '/'; ROOT = HERE + '/../../'
O = json.load(open(W + 'ours.json')); L = json.load(open(W + 'loot.json'))
norm = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower())
ITEM = {k: n for k, (n, cls, _) in L['items'].items() if cls not in (2, 4) and not re.search(r'\(old\)|deprecated|test|monster -', n, re.I)}
WHO, by = L['who'], defaultdict(list)
for e, (n, *_) in WHO.items(): by[norm(n)].append(e)
# A kind of ours no creature of WoW's stands for by name takes after its like.
LIKE = dict(re.findall(r'(\w+)=(\w+)', """spore=treant flamespitter=nerubian worgen=worg worgencaster=worg blackdrake=drake seagiant=giant treantcaster=treant giraffe=stag zhevra=stag gorloc=wolvar vrykulmaiden=vrykul argent=crusader argentpriest=crusader
 powerspark=manawyrm marshstrider=sporebat eyetentacle=deathwatcher tarooze=ooze silvermane=wolf gryphon=hippogryph tarbeast=ooze shredder=mechagnome gnomestrider=mechagnome gnometank=mechagnome radguard=gnome
 blackflamecaller=blackdrakonid drakonid=blackdrakonid shoveltusk=tuskcalf waterrevenant=stormrevenant crusher=nerubian shardling=rockelemental throneservant=tempestgolem darkmage=bloodelf bloodknight=bloodelf
 tactician=bloodelf cultadherent=pactwarlock cultzealot=pactwarlock pusthorror=abomination thedamned=ghoul plaguegnome=gnome nexuslord=ethereal eternityscion=netherdrake frostwarder=protodrake
 constellation=arcaneelemental bomberbot=mechagnome colossus=wargolem lairbrute=ogre gronnpriest=ogremage hellwarder=felguard demonhunter=bloodelf dragonturtle=turtle reaverguard=felguard doomfire=golemling
 flamewaker=golemling flamepriest=golemling witheredmistress=succubus scarletmarksman=crusader scarletminer=crusader scarletinfantry=crusader scarletmedic=crusader scarletcaptain=crusader fleetdefender=crusader
 foresttrollhexer=foresttroll ruinsdweller=naga"""))


def mean(how, name):
    rows = [d for e in by.get(norm(name), []) if (d := {k: v for k, v in L[how].get(e, {}).items() if k in ITEM})]; out = Counter()
    for d in rows:
        for k, v in d.items(): out[k] += v / len(rows)
    return out
def level(name): v = [WHO[e][1] for e in by.get(norm(name), [])]; return sum(v) / len(v) if v else None
def own(name):
    k, p = mean('body', name), mean('pocket', name)
    if sum(k.values()) < 40 and p:
        f = max(20, 40 - sum(k.values())) / sum(p.values())
        for i, v in p.items(): k[i] += v * f
    return k
def trim(c, n=8):
    t = sum(c.values()); return Counter({i: v / t * 100 for i, v in c.most_common(n) if v / t >= .015})


# ---- who lives where, by WoW's names ----
who = defaultdict(list)
for z, m in O['local'].items():
    for k, n in m.items(): who[z, k].append(n)
for f in ('groups.txt', 'crowds.txt'):
    z = None
    for l in open(f'{HERE}/../wow-maps/{f}'):
        if l.startswith('@'): z = l[1:].strip()
        if m := re.match(r'[=+] (\w+) \d+ (?:[\d.]+,[\d.]+ )?([^|\n]*)', l): who[z, m[1]] += [x.strip() for x in m[2].split(',')]
live = [(z, k) for z, ks in O['maps'].items() for k in ks]; S, how, pool = {}, {}, defaultdict(dict)
for zk in live:
    for n in dict.fromkeys(who[zk]):
        if g := own(n):
            pool[zk[1]][n] = (level(n) or 60, g)
            if zk not in S: S[zk] = trim(g); how[zk] = 'own'
ZL = {}
for z, ks in O['maps'].items(): v = [x for k in ks for n in who[z, k][:1] if (x := level(n))]; ZL[z] = sum(v) / len(v) if v else 60
def near(k, lv):
    p = pool.get(k) or pool.get(LIKE.get(k, '')); c = Counter()
    for _, g in sorted((p or {}).values(), key=lambda x: abs(x[0] - lv))[:3]:
        for i, v in g.items(): c[i] += v / sum(g.values())
    return trim(c) if c else None
kinds = defaultdict(list)
for src in ('body', 'pocket'):
    for e, g in L[src].items():
        if d := {i: v for i, v in g.items() if i in ITEM}: kinds[WHO[e][2]].append((WHO[e][1], d))
def typed(t, lv):
    c = Counter()
    for l, g in kinds.get(t, []):
        if abs(l - lv) <= 4:
            for i, v in g.items(): c[i] += v
    return trim(Counter(dict(trim(c).most_common(5)))) if c else None
def sort(name): e = by.get(norm(name), []); return WHO[e[0]][2] if e else None
FOLK = 7
for zk in live:
    if zk in S: continue
    z, k = zk; S[zk] = near(k, ZL[z]); how[zk] = 'kind'
    if not S[zk]: S[zk] = typed(sort((who[zk] or [O['names'].get(k)])[0]) or FOLK, ZL[z]) or typed(FOLK, ZL[z]); how[zk] = 'type'
ANY, anyhow = {}, Counter()  # (bosses, rares, villains and whoever's met away from home)
for k, n in O['names'].items():
    base, zone = O['bosses'].get(k, (None, None)); lv = level(n) or ZL.get(zone, 60)
    g, h = trim(own(n)) if own(n) else None, 'own'
    if not g: g, h = near(k, lv) or (near(base, lv) if base else None), 'kind'
    if not g: g, h = typed(sort(n), lv) or typed(FOLK, lv) or typed(FOLK, 60), 'type'
    ANY[k] = g; anyhow[h] += 1

# ---- written down ----
PIC = dict(l.rstrip('\n').split('|') for l in open(HERE + '/icons.txt') if '|' in l)
names = sorted({ITEM[i] for s in [*S.values(), *ANY.values()] for i in s}); lost = [n for n in names if n not in PIC]
if lost: raise SystemExit(f'no picture in icons.txt for: {lost}')
NO = {n: j for j, n in enumerate(names)}; sets, order = {}, []
def put(c):
    d = Counter()
    for i, v in c.items(): d[ITEM[i]] += v
    k = ' '.join(f'{NO[n]}:{max(1, round(v))}' for n, v in d.most_common())
    if k not in sets: sets[k] = len(order); order.append(k)
    return sets[k]
every = {k: put(s) for k, s in sorted(ANY.items())}; at = defaultdict(dict)
for (z, k), s in S.items():
    if (j := put(s)) != every.get(k): at[z][k] = j
row = lambda d: ' '.join(f'{k}:{v}' for k, v in sorted(d.items()))
def wrap(s, n=230):
    out, l = [], ''
    for w in s.split(' '):
        if len(l) + len(w) > n: out.append(l); l = ''
        l += w + ' '
    return ' +\n  '.join(json.dumps(x) for x in [*out, l.rstrip()])
body = json.dumps([f'{n}|{PIC[n]}' for n in names], ensure_ascii=False)[1:-1].replace('", "', '",\n  "')
open(ROOT + 'src/engine/junkList.ts', 'w').write(f"""// Made by scripts/junk/make.py from WoW's own loot (docs/junk.md): never edit by hand.
/** WoW's grey junk, each with its picture (public/junk/). */
export const JUNK_NAMES = [
  {body},
];
/** What a body may leave: which of them, and how often against the rest. */
export const JUNK_SETS = {json.dumps(order).replace(', ', ',').replace('","', '",' + chr(10) + '  "').replace('["', '[' + chr(10) + '  "').replace('"]', '",' + chr(10) + ']')};
/** Which set each kind of mob leaves wherever it's met... */
export const JUNK_BY = {wrap(row(every))};
/** ...and in the places where its own creature leaves something else. */
export const JUNK_AT: Record<string, string> = {{
""" + ''.join(f'  {json.dumps(z) if not z.isidentifier() else z}: {wrap(row(m))},\n' for z, m in sorted(at.items())) + '};\n')
left = defaultdict(Counter)
for (z, k), s in S.items():
    for i, v in s.items(): left[ITEM[i]][who[z, k][0] if how[z, k] == 'own' else (O['local'].get(z, {}).get(k) or O['names'].get(k, k))] += v
doc = ROOT + 'docs/junk.md'; head = open(doc).read().split('## The list')[0]
open(doc, 'w').write(head + '## The list\n\n| Junk | WoW\'s picture | Left by, most often |\n|---|---|---|\n' + ''.join(f"| {n} | `{PIC[n]}` | {', '.join(k for k, _ in left[n].most_common(4)) or 'bosses, rares and villains only'} |\n" for n in names))
print(len(live), 'kinds in their places', Counter(how.values()), '; anywhere', anyhow, ';', len(names), 'items', len({PIC[n] for n in names}), 'pictures', len(order), 'sets')
