# What stands round each capital's open ground (scripts/capitals/plans.py): Ironforge's hall walls, Darnassus' banks, the Exodar's hull,
# the edge of Dalaran's rock and Thunder Bluff's mesas... cut from the plan's own strips, so it stands exactly where you can't walk.
# The camera looks north from 45 degrees up, so a wall is only as high as the ground to its north lets it be. In 30 m tiles,
# `lm_<code>_rim_<n>`, each about its own middle; which there are goes back into the plan (`cliffs`), with any trees behind the walls.
#
#   python scripts/blender/capital_rim.py <out dir> <city>        (needs shapely)
import json, random
from capitalkit import *
from shapely.geometry import Point, LineString, Polygon, box
from shapely.ops import unary_union
from shapely.affinity import translate, scale as stretch
import shapely
from mathutils import noise

OUT, CITY = [a for a in sys.argv[1:] if a != '--'][:2]
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'../../src/engine/capitals/{CITY}.json'); PLAN = json.load(open(FILE))
CODE = dict(ironforge='if', darnassus='da', exodar='ex', thunderbluff='tb', undercity='uc', silvermoon='sm', shattrath='sh', dalaran='dl', kingsreach='sw')[CITY]
T, HX, HY = 30, math.ceil((PLAN['wide'] / 2 + 26) / 15) * 15, math.ceil((PLAN['deep'] / 2 + 26) / 15) * 15
strip = lambda a, b, c, d, r: (LineString([(a, -b), (c, -d)]) if (a, b) != (c, d) else Point(a, -b)).buffer(r, 12)
BRIDGES = [[a, -b, c, -d] for a, b, c, d in PLAN['bridges']]
ISLES = unary_union([strip(*s) for s in PLAN['open'] if not (BRIDGES and s[4] < 2)]); OPEN = unary_union([strip(*s) for s in PLAN['open']])
POOLS = unary_union([box(x - rx, -z - rz, x + rx, -z + rz) if sq else stretch(Point(x, -z).buffer(1, 24), rx, rz) for x, z, rx, rz, *sq in PLAN['pools']]) if PLAN['pools'] else Polygon()
ALL = box(-HX, -HY, HX, HY); R = random.Random(7)
if CITY == 'kingsreach': # (its canals run right up to the ground you walk: any strip between too thin for a wall is water)
    _land = ALL.buffer(20).difference(OPEN.union(POOLS)); _thin = _land.difference(_land.buffer(-3.4).buffer(3.5)); POOLS = unary_union([POOLS] + [g for g in getattr(_thin, 'geoms', [_thin]) if g.area > 0.4 and g.distance(POOLS) < 0.5]).buffer(0.05).intersection(ALL.buffer(8))

# Each look: its courses' heights, how far each stands back, the paints of its faces and tops, how rough, what stands against the walls.
NV = lambda *c: [P(x, None, 0.9, 0.22) for x in c]
STYLES = {
    'ironforge': dict(h=[1.5, 3.0, 4.6, 6.4], inset=[0, 0.1, 0.2, 0.32], face=NV('#7c604c', '#8c6c54', '#6e5444', '#947460'), joint='#3a2c24', top='#231b18', lip='#6a5a50', post='dwarf', every=7.5, block=2.0),
    'undercity': dict(h=[1.4, 2.9, 4.5, 6.2], inset=[0, 0.12, 0.24, 0.4], face=NV('#5a5c70', '#4e5064', '#66687c', '#46485a'), joint='#22222c', top='#16161e', lip='#444656', post='scourge', every=8, block=1.6),
    'exodar': dict(h=[1.3, 2.9, 4.7, 6.4], inset=[0, 0.05, 0.35, 0.95], face=NV('#5e5274', '#6e6086', '#524866', '#786a90'), joint='#2a2240', top='#1c1628', lip='#6e5c4c', post='naaru', every=8, block=3.2),
    'silvermoon': dict(h=[1.2, 2.5, 3.9, 5.2], inset=[0, 0.05, 0.1, 0.16], face=NV('#cdb490', '#c0a680', '#d8c2a0', '#b49a78'), joint='#8c7458', top='#8a6a34', lip='#6e2420', post='sunfury', every=8.5, block=2.4, trees='gold'),
    'shattrath': dict(h=[1.3, 2.7, 4.2, 5.6], inset=[0, 0.2, 0.45, 0.8], face=NV('#8a7a5c', '#7a6c52', '#988868', '#6c614c'), joint='#3e3a2e', top='#4a5a44', lip='#6e664e', post='draenei', every=9, block=2.4, trees='olemba'),
    'darnassus': dict(h=[0.7, 1.8, 3.2], inset=[0, 1.0, 2.4], face=[V('#8a94a0', None, 0.85), V('#3c5238', None, 0.8, 0.35), V('#34482e', None, 0.8, 0.35)], joint='#4c5660', top='#2e4a34', lip='#a4aeb8', post='lamp', every=99, block=1.7, trees='teldrassil', rough=0.5),
    'stormwind': dict(h=[1.0, 2.3, 3.7, 5.1], inset=[0, 0.05, 0.1, 0.16], face=NV('#a6acb6', '#969eaa', '#b2b5ba', '#a0a5ae'), joint='#6c6c6c', top='#80848a', lip='#b4b7bb', post='turret', every=11, block=1.9, trees='city', canal=1.05),
    'dalaran': dict(drop=34, face=NV('#a48c9c', '#947c90', '#b49cac'), joint='#5c4c60', lip='#c8b4bc', rock='#7a7086', rock2='#625a72'),
    'thunderbluff': dict(drop=26, face=NV('#80664c', '#8e7458', '#725a42'), joint='#4c3828', lip='#6c543c', rock='#8a6c50', rock2='#785c44'),
}
S = STYLES[PLAN['style']]
TILES = {}
LOW = [0] # (1: what never stands over your head, in pieces of its own, so it isn't turned to glass with the walls: behind.ts)
tile = lambda x, y: (min(int(2 * HX / T) - 1, max(0, int((x + HX) / T))), min(int(2 * HY / T) - 1, max(0, int((y + HY) / T))), LOW[0])
mid = lambda t: ((t[0] + 0.5) * T - HX, (t[1] + 0.5) * T - HY)
def put(x, y, paint, quads): TILES.setdefault(tile(x, y), dict(q={}, make=[]))['q'].setdefault(paint, []).extend(quads)
def make(x, y, f): TILES.setdefault(tile(x, y), dict(q={}, make=[]))['make'].append((x, y, f))
def polys(g, least=1.2): return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > least]
def sweep(p, d): n = max(1, int(d / 0.7)); return unary_union([translate(p, 0, -d * i / n) for i in range(n + 1)])
def rings(g):
    """Each edge ring of a shape, its inside on the left."""
    for q in polys(g):
        for hole, ring in enumerate([q.exterior, *q.interiors]):
            c = list(ring.coords)[:-1]; yield (c if shapely.is_ccw(ring) == (not hole) else c[::-1])
def cut(c, step):
    """A ring in lengths of about `step`, its corners kept."""
    L = LineString(c + c[:1]); n = max(4, round(L.length / step)); return [(p.x, p.y) for p in (L.interpolate(i / n, normalized=True) for i in range(n))]
def tris(g, z, G=4, paint=None, wave=0.0):
    """A flat top (or water) in squares, so its paint has somewhere to vary."""
    if g.is_empty: return
    x0, y0, x1, y1 = g.bounds
    for i in range(math.floor(x0 / G), math.ceil(x1 / G)):
        for j in range(math.floor(y0 / G), math.ceil(y1 / G)):
            for q in polys(box(i * G, j * G, (i + 1) * G, (j + 1) * G).intersection(g), 0.01):
                for t in shapely.constrained_delaunay_triangles(q).geoms:
                    if not q.buffer(0.01).contains(t.centroid) or (z > 0.2 and OPEN.contains(t.centroid)): continue # (it can bridge a gap)
                    v = [(x, y, z + wave * noise.noise((x * 0.4, y * 0.4, z))) for x, y in list(t.exterior.coords)[:3]]; put((i + 0.5) * G, (j + 0.5) * G, paint, [v if shapely.is_ccw(t.exterior) else v[::-1]])
JOINT, LIP = P(S['joint'], None, 0.95, 0.1), P(S['lip'], None, 0.9, 0.2)
def course(ring, z0, z1, paints, step, off=0, proud=0.09, back=0.0, lip=False):
    """A course of blocks along a ring's outside (its right), the ones the camera never sees left flat."""
    c = cut(ring, step); n = len(c); up = Vector((0, 0, 1))
    for i in range(n):
        a, b = Vector((*c[i], 0)), Vector((*c[(i + 1) % n], 0)); d = b - a
        if d.length < 0.05: continue
        d.normalize(); out = Vector((d.y, -d.x, 0)); m = (a + b) / 2
        if abs(m.x) > HX - 0.6 or abs(m.y) > HY - 0.6: continue
        q = [a + up * z0, b + up * z0, b + up * z1 - out * back, a + up * z1 - out * back]
        if out.y > 0.45: put(m.x, m.y, JOINT, [[tuple(v) for v in q]]); continue
        ctr = sum(q, Vector()) / 4; e = [ctr + (v - ctr) * 0.9 + out * proud * R.uniform(0.7, 1.4) for v in q]; e = [ctr + (v - ctr) * 0.92 + out * proud * 1.0 for v in q]; p = R.choice(paints)
        put(m.x, m.y, p, [[tuple(v) for v in e]]); put(m.x, m.y, JOINT, [[tuple(v) for v in (q[k], q[(k + 1) % 4], e[(k + 1) % 4], e[k])] for k in range(4)])
def kerb(ring, h, w, step=1.6, z=0.0, clear=None):
    """A low stone edge along a ring's outside (`clear`: where it's wanted)."""
    c = cut(ring, step); n = len(c)
    for i in range(n):
        a, b = Vector((*c[i], z)), Vector((*c[(i + 1) % n], z)); d = (b - a)
        if d.length < 0.05 or abs(a.x) > HX - 1 or abs(a.y) > HY - 1 or (clear and not clear((a + b) / 2)): continue
        d.normalize(); o = Vector((d.y, -d.x, 0)); g = d * 0.03; u = Vector((0, 0, h * R.uniform(0.92, 1.08))); q = [a + g, b - g, b - g + o * w, a + g + o * w]; t = [v + u for v in q]
        put(a.x, a.y, LIP, [[tuple(v) for v in f] for f in ([t[3], t[2], t[1], t[0]][::-1], [q[3], q[2], t[2], t[3]][::-1], [q[0], q[1], t[1], t[0]], [q[1], q[2], t[2], t[1]], [q[3], q[0], t[0], t[3]])])

def teeth(ring, z, clear, h=0.55, step=1.5, thick=0.5):
    """Battlements along a ring's edge, where `clear` says it's open above."""
    c = cut(ring, step); n = len(c)
    for i in range(n):
        a, b = Vector((*c[i], 0)), Vector((*c[(i + 1) % n], 0)); d = b - a
        if d.length < 0.3: continue
        d.normalize(); o = Vector((d.y, -d.x, 0)); a, b = a.lerp(b, 0.2), a.lerp(b, 0.8); m = (a + b) / 2 - o * 0.3
        if abs(m.x) > HX - 1 or abs(m.y) > HY - 1 or not clear(m): continue
        u = Vector((0, 0, h * R.uniform(0.92, 1.1))); lo = [v + Vector((0, 0, z)) for v in (a + o * 0.08, b + o * 0.08, b - o * thick, a - o * thick)]; hi = [v + u for v in (lo[0] + o * 0.1, lo[1] + o * 0.1, lo[2], lo[3])]
        put(m.x, m.y, R.choice(S['face']), [[tuple(v) for v in f] for f in (hi, [lo[0], lo[1], hi[1], hi[0]], [lo[1], lo[2], hi[2], hi[1]], [lo[2], lo[3], hi[3], hi[2]], [lo[3], lo[0], hi[0], hi[3]])])
# ---- what stands against the walls ----
MOLTEN = lit('#ffa028', '#e87010', 0.35); SLIME = Paint('#5cc428', top='#90e048', dark=0.9, blotch=0.5, freq=0.5, glow=('#3c9810', 0.2)); PINK = lit('#f080d8', '#d048b8', 0.32); LAKE = Paint('#2c6a86', top='#3c86a0', dark=0.95, blotch=0.35, freq=0.4, glow=('#184a60', 0.12))
def p_dwarf(k, h, i):
    st = dw.Stone('#8a6c54', '#7a5e4a', '#967860', '#b08a68', '#5a483c', '#3a2c24'); k.st = st
    k.box((1.9, 1.3, 1.0), (0, -0.5, 0), paint=st.foot, taper=0.92); k.box((1.35, 0.95, h - 1.0), (0, -0.35, 1.0), paint=st.tones[0]); k.box((0.75, 0.2, h - 2.4), (0, -0.85, 1.3), paint=st.trim)
    n = int((h - 2.4) / 0.62)
    for j in range(n):
        for s in (-1, 1): k.box((0.86, 0.1, 0.13), (0, -0.98 - 0.02 * (s > 0), 1.5 + j * 0.62), rot=(0, s * 38, 0), paint=st.foot)
    k.box((1.75, 1.35, 0.5), (0, -0.4, h - 0.75), paint=GOLD); k.knot(1.7, 0, -1.05, h - 0.72, 0.42); k.box((1.95, 1.5, 0.35), (0, -0.4, h - 0.25), paint=st.foot)
    if i % 2: k.box((0.5, 0.4, 0.12), (0, -1.15, 2.3), paint=IRON); k.lathe([(0.16, 0), (0.36, 0.3), (0.3, 0.3)], (0, -1.35, 2.35), 8, IRON); k.flame(0, -1.35, 2.55, 0.62)
def p_scourge(k, h, i):
    st = V('#5e6458', '#74786a'); k.box((1.7, 1.2, 0.9), (0, -0.45, 0), paint=V('#3e443c')); k.box((1.1, 0.8, h - 0.9), (0, -0.3, 0.9), paint=st, taper=0.9)
    for s in (-1, 1): k.tube([(s * 0.75, -0.6, 0.8), (s * 0.95, -0.95, h * 0.5), (s * 0.45, -0.9, h * 0.85), (s * 0.2, -0.7, h)], [0.16, 0.18, 0.13, 0.05], V('#8a8672', '#a8a48c'), n=6)
    k.skull(0, -0.85, h * 0.62, 0.62); 
    if i % 2: k.lathe([(0.14, 0), (0.34, 0.28), (0.28, 0.28)], (0, -1.15, 2.0), 8, BLACK); k.flame(0, -1.15, 2.2, 0.6, lit('#7ce030', '#48b010', 0.35), lit('#d8f8a0', '#a0e050', 0.4))
def p_naaru(k, h, i):
    GOLDEN = P('#a8823c', '#d0a858', 0.75, 0.2); k.fin([(0, -0.2, 0), (0, -0.75, h * 0.35), (0, -0.45, h * 0.72), (0, 0.6, h * 1.02)], [1.7, 1.25, 1.0, 0.5], [0.7, 0.6, 0.5, 0.3], V('#8c78b4', '#a894cc')); k.fin([(0, -0.62, 0.5), (0, -1.1, h * 0.36), (0, -0.74, h * 0.7), (0, 0.2, h * 0.94)], [0.34, 0.4, 0.3, 0.12], [0.14] * 4, PINK)
    for s in (-1, 1): k.fin([(s * 0.75, -0.5, 0), (s * 0.68, -1.0, h * 0.35), (s * 0.5, -0.7, h * 0.7)], [0.22, 0.2, 0.12], [0.3, 0.28, 0.2], GOLDEN)
    k.crystal((0, -1.0, 0.1), (0.1, -0.5, 1), 1.3, 0.24, lit('#b890f8', '#8860d8', 0.25))
def p_sunfury(k, h, i):
    RED, GO = P('#9c2218', '#b83226', 0.8, 0.15), P('#b88a34', '#d8ac4c', 0.8, 0.2); st = V('#d4c0a0', '#e4d2b4')
    k.box((1.6, 1.1, 0.7), (0, -0.4, 0), paint=GO); k.box((1.15, 0.8, h - 0.7), (0, -0.3, 0.7), paint=st); k.box((0.5, 0.16, h - 2.2), (0, -0.74, 1.1), paint=RED); k.box((1.5, 1.1, 0.3), (0, -0.35, h - 0.3), paint=GO)
    for s in (-1, 1): k.fin([(s * 0.5, -0.4, h), (s * 1.0, -0.45, h + 0.6), (s * 0.75, -0.4, h + 1.7)], [0.34, 0.3, 0.03], [0.2, 0.18, 0.03], RED, side=(0, 1, 0)); 
    k.lathe([(0.02, 0), (0.3, 0.45), (0.02, 1.1)], (0, -0.35, h + 0.35), 6, lit('#6ce87c', '#38b850', 0.25)); k.star(0, -0.82, h * 0.62, 0.42, GO)
def p_turret(k, h, i):
    """Stormwind's: a round turret flared at its head under great teeth, the lion's blue banner on every other."""
    st = k.st = WHITE; r = 1.25; k.lathe([(r * 1.16, -0.2), (r * 1.12, 0.45), (r, 0.6), (r * 0.96, h * 0.72), (r * 1.0, h * 0.8), (r * 1.24, h + 0.35), (r * 1.24, h + 0.75), (r * 1.0, h + 0.75)], (0, 0.1, 0), 12, st.tones[0]); k.disc(r * 1.1, (0, 0.1, h + 0.7), n=12, paint=st.foot)
    for z in (h * 0.3, h * 0.55): k.lathe([(r * 1.01, z), (r * 1.03, z + 0.06), (r * 1.0, z + 0.12)], (0, 0.1, 0), 12, st.joint)
    k.merlons(r * 1.22, h + 0.72, 7, (0, 0.1), h=0.75, thick=0.4, turn=0.5)
    if i % 2: lion_flag(k, 0, -r * 1.02, h * 0.28, h * 0.82, 0.95)
    else: k.hole(-r * 0.93, 0.3, 1.0, 0, h * 0.42, 0, VOID, 0.2)
def lion_flag(k, x, y, z0, z1, w):
    BLU, GO = P('#1c3a86', '#2c52a8', 0.85, 0.12), P('#c8a044', '#e4c46c', 0.85, 0.1); k.box((w + 0.25, 0.14, 0.12), (x, y, z1), paint=TIMBER_D); k.prism([(x - w / 2, z1), (x + w / 2, z1), (x + w / 2, z0 + 0.3), (x, z0), (x - w / 2, z0 + 0.3)], y - 0.09, y - 0.03, BLU); c = (z0 + z1) / 2 + 0.1; k.star(x, y - 0.09, c, w * 0.32, GO, 8, 0.05); k.ball(w * 0.17, (x, y - 0.13, c), scale=(1, 0.4, 1.1), paint=GO, sub=1)
def p_draenei(k, h, i):
    k.st = dr.Stone('#8e8064', '#7e7058', '#9c8e70', '#b0a07c', '#5e5644', '#3c382c'); k.dspire(0, -0.3, h * 1.12, 0.72); [k.crystal((s * 0.7, -0.9, 0), (s * 0.3, -0.3, 1), 1.1, 0.18, lit('#5cd8d0', '#28a098', 0.22)) for s in ((-1, 1) if i % 2 else (1,))]
POSTS = dict(dwarf=p_dwarf, scourge=p_scourge, naaru=p_naaru, sunfury=p_sunfury, draenei=p_draenei, turret=p_turret)
TREES = {'gold': [('lm_ft_song_gold', 1.3), ('lm_ft_song_gold', 1.05)], 'olemba': [('lm_ft_terok_a', 1.1), ('lm_ft_terok_b', 1.0), ('un_oak_2~moss', 2.0)], 'teldrassil': [('un_oak_1~magenta', 2.7), ('un_oak_3~purple', 2.8), ('un_oak_4~magenta', 2.5), ('un_oak_5~olive', 2.5), ('un_oak_2~purple', 2.7)]}

def walls():
    H, small = S['h'], [q for q in PLAN['spots'] if not q[0].startswith('t_meeting')]; levels = []
    for k, z1 in enumerate(H):
        g = ALL.difference(OPEN.union(POOLS).buffer(0.12 + S['inset'][k], 8))
        if z1 > 1.6: g = g.difference(sweep(OPEN, z1 - 1.3))
        if S.get('canal') and k: g = g.intersection(unary_union([translate(OPEN.union(POOLS), 0, 0.7 * i) for i in range(5)])).buffer(-1.05).buffer(1.05, join_style=2) # (Stormwind's walls stand tall only along the north, where you see their faces and they hide nothing: grass and houses behind them, never a solid block)
        g = g.buffer(-0.6, join_style=2).buffer(0.6, join_style=2).simplify(0.12); levels.append(unary_union(polys(g, 4 if k else 1.5)))
    for k, g in enumerate(levels):
        LOW[0] = int(k == 0 and 'canal' in S) # (Stormwind's lowest course is a parapet you see over: always drawn whole, so a wall by you never leaves the paving's edge bare)
        z0, z1 = (H[k - 1] if k else -0.2 - 1.4 * ('canal' in S)), H[k]; rough = S.get('rough', 0) if k else 0
        parapet = S.get('canal') and k == 0 # (Stormwind's lowest course is a wall with grass behind it, not a slab)
        if S.get('canal') and k == 1: [course(c, -1.6, z0, S['face'], S['block']) for c in rings(g)]
        for c in rings(g.difference(g.buffer(-0.7)) if parapet else g):
            if rough: c = [(x + rough * noise.noise((x * 0.4, y * 0.4, k)), y + rough * noise.noise((x * 0.4, y * 0.4, k + 9))) for x, y in cut(c, 1.4)]
            course(c, z0, z1, S['face'] if not rough else [S['face'][k]], S['block'] if not rough else 1.4, proud=0.09 if not rough else 0.02, back=0.0 if not rough else 0.5)
        nxt = levels[k + 1].buffer(-0.3) if k + 1 < len(levels) else Polygon(); top = g.difference(nxt)
        # (The coping along its edge, and the dark beyond it.)
        edge = top.intersection(g.difference(g.buffer(-0.7)).union(Polygon() if parapet else OPEN.buffer(2.4))) if not rough else Polygon(); tris(edge, z1, 6, LIP); tris(Polygon() if parapet else top.difference(g.buffer(-0.7)) if rough else top.difference(edge), z1, 5, P(S['top'], None, 0.95, 0.3), 0.0 if not rough else 0.3)
        if S.get('canal'):
            above = levels[k + 1].buffer(0.9) if k + 1 < len(levels) else Polygon(); near = OPEN.union(POOLS).buffer(3.4)
            for c in rings(g): teeth(c, z1, lambda m: near.contains(Point(m.x, m.y)) and not above.contains(Point(m.x, m.y)), 0.4 if k == 0 else 0.7)
            if k == 0: # (the parapet's coping, stone by stone)
                for c in rings(g): kerb(c[::-1], 0.16, 0.72, 1.9, z1, lambda m: near.contains(Point(m.x, m.y)))
    LOW[0] = 0
    # Piers against the tall walls that face the camera, clear of whatever stands before them.
    if S['post'] in POSTS:
        top, had, i = levels[-1], [], 0
        for c in rings(levels[0]):
            c = cut(c, 0.8)
            for j, p in enumerate(c):
                q = c[(j + 1) % len(c)]; d = Vector((q[0] - p[0], q[1] - p[1])); 
                if not d.length: continue
                d.normalize(); o = Vector((d.y, -d.x))
                if o.y > -0.72 or not top.contains(Point(p[0] - o.x * 1.6, p[1] - o.y * 1.6)) or any(math.dist(p, h) < S['every'] for h in had): continue
                if any(abs(p[0] - x) < (6 if s.startswith('t_') or s[-5:] in ('forge', 'tram', 'inker', 'hrone') else 2.2) and abs(p[1] + z) < 8 for s, x, z, *_ in small): continue
                had.append(p); i += 1; turn = math.degrees(math.atan2(o.y, o.x)) + 90; make(*p, lambda k, x, y, i=i, turn=turn: (lambda m: (POSTS[S['post']](k, S['h'][-1], i), k.at(m, x, y, 0, turn)))(k.mark()))
    trees = []
    if S.get('trees') == 'city': trees = town()
    elif S.get('trees'):
        # (Trees behind the walls, only where none hides the ground you walk.)
        kinds = TREES[S['trees']]; clear = ALL.buffer(-4).difference(OPEN.union(POOLS).buffer(2.6)).difference(sweep(OPEN, 7.5))
        for _ in range(900):
            p = Point(R.uniform(-HX, HX), R.uniform(-HY, HY))
            if len(trees) < 64 and OPEN.distance(p) < 15 and clear.contains(p) and all(math.dist((p.x, -p.y), t[1:3]) > 4.4 for t in trees): m, s = R.choice(kinds); trees.append([m, round(p.x, 1), round(-p.y, 1), round(R.uniform(0, 6), 1), round(s * R.uniform(0.85, 1.15), 2)])
    return trees
ROOFS = dict(valley='blue', stockade='blue', trade='blue', oldtown='red', keep='blue', dwarven='brown', cathedral='gold', harbour='blue', park='purple', mage='purple')
YARD = -1.45 # (how far below the paving the grass behind Stormwind's walls lies: `yard`, capitalLook.ts)
GROWTH = [('f_bush_2_a', 1.5), ('f_bush_2_c', 1.5), ('f_bush_1_c', 1.5), ('lm_fd_bracken~frond', 0.7), ('lm_fd_bracken~frond', 0.6), ('f_grass_1_a', 1.5), ('f_grass_2_a', 1.5), ('sw_flower_3', 3), ('f_rock_1_a', 1.2)]
def town():
    """The rest of Stormwind behind its walls: the upper storeys of each district's houses, and trees among them, where none hides the ground you walk."""
    out = []; full = OPEN.union(POOLS); mass = ALL.buffer(-6).difference(full.buffer(3.6)).difference(sweep(OPEN, 9.5)); green = ALL.buffer(-4).difference(full.buffer(2.2)).difference(sweep(OPEN, 7))
    def ward(x, z): return min(PLAN['wards'], key=lambda w: max(w[1] - x, 0, x - w[3]) + max(w[2] - z, 0, z - w[4]))[0]
    for i in range(3200):
        p = Point(R.uniform(-HX, HX), R.uniform(-HY, HY)); house = i < 2200
        if OPEN.distance(p) > 17 or not (mass if house else green).contains(p): continue
        if any(math.dist((p.x, -p.y), t[1:3]) < (6.6 if house and 'roof' in t[0] else 4.4) for t in out): continue
        if house: out.append([f"lm_sw_roof_{ROOFS[ward(p.x, -p.y)]}", round(p.x, 1), round(-p.y, 1), R.choice([0, 0, 0.25, -0.25, 1.571, -1.571]), round(R.uniform(0.92, 1.1), 2), YARD])
        elif sum('roof' not in t[0] for t in out) < 60: out.append([R.choice(['un_oak_1', 'un_oak_3', 'un_oak_5']), round(p.x, 1), round(-p.y, 1), round(R.uniform(0, 6), 1), round(R.uniform(2.3, 2.9), 2), YARD])
    # (Low growth on the grass before your feet south of a wall, nothing that would hide you: ferns, tufts, flowers and small rocks, thickest by the wall.)
    low = ALL.buffer(-4).difference(full.buffer(1.3)).intersection(sweep(OPEN, 13)); had = []
    for i in range(2600):
        p = Point(R.uniform(-HX, HX), R.uniform(-HY, HY)); d = full.distance(p)
        if len(had) >= 170 or not low.contains(p) or R.random() < d / 16 or any(math.dist((p.x, p.y), h) < 1.5 for h in had): continue
        had.append((p.x, p.y)); m, s = R.choice(GROWTH); out.append([m, round(p.x, 1), round(-p.y, 1), round(R.uniform(0, 6), 1), round(s * R.uniform(0.8, 1.2), 2), YARD])
    return out
def canals():
    """Stormwind's: deep water between walls of pale stone, a parapet along the banks, the bridges arched over it."""
    w = POOLS.difference(OPEN); deep = S['canal']; LOW[0] = 1; SEA = Paint('#235a72', top='#2f728a', dark=0.95, blotch=0.35, freq=0.4, glow=('#123c50', 0.1)); tris(w.buffer(0.04), -deep, 3, SEA)
    for c in rings(w):
        course(c[::-1], -deep - 0.45, -0.42, S['face'], 1.9); course(c[::-1], -0.42, 0.02, [LIP], 2.6, proud=0.16); kerb([(x, y) for x, y in c[::-1]], 0.52, 0.42, 1.9)
    for a, b, c, d, r in PLAN['open']:
        if r > 2.7 or abs(a - c) < abs(b - d): continue
        run = LineString([(a, -b), (c, -d)]).intersection(POOLS.difference(unary_union([strip(*s) for s in PLAN['open'] if s[4] > 2.7])))
        if run.is_empty: continue
        m = run.interpolate(0.5, normalized=True); L = run.length
        def arch(k, x, y, L=L, r=r, turn=math.degrees(math.atan2(b - d, c - a))):
            q = k.mark(); wide = min(6.4, L - 1.6); n = 10; pts = [(math.cos(math.pi * i / n) * wide / 2, math.sin(math.pi * i / n) * 0.98 - deep - 0.1) for i in range(n + 1)]; k.prism(pts, -0.3, 0.2, P('#141c24', None, 1.0, 0.05))
            for i in range(n):
                (ax, az), (bx, bz) = pts[i], pts[i + 1]; k.prism([(ax, az), (ax * 1.1, az + 0.26 * math.sin(math.pi * i / n) + 0.02), (bx * 1.1, bz + 0.26 * math.sin(math.pi * (i + 1) / n) + 0.02), (bx, bz)], -0.42, 0, WHITE.trim if i % 2 else WHITE.foot)
            k.at(q, x, y - r - 0.44, 0, turn)
        make(m.x, m.y, arch)
def pools():
    if S.get('canal'): return canals()
    if POOLS.is_empty: return
    w = POOLS.difference(OPEN); paint = SLIME if CITY == 'undercity' else LAKE; tris(w.buffer(0.3).difference(OPEN.buffer(0.12)), 0.05, 3, paint)
    for c in rings(w): kerb(c[::-1], 0.34, 0.45)
def drop():
    D = S['drop']; RK, RK2 = Paint(S['rock'], dark=0.95, blotch=0.35, var=S['rock2']), Paint(S['rock2'], dark=0.95, blotch=0.35, var=S['rock'])
    solid = unary_union(polys(ISLES)); masonry = CITY == 'dalaran'; ways = unary_union([LineString([(a, b), (c, d)]).buffer(1.9) for a, b, c, d in BRIDGES]) if BRIDGES else Polygon()
    for c in rings(solid):
        c2 = cut(c, 1.5)
        # A kerb (or a lip of rock), open at the bridges; then the wall down, then the rock.
        n = len(c2)
        for i in range(n):
            a, b = Vector((*c2[i], 0)), Vector((*c2[(i + 1) % n], 0)); d = (b - a).normalized(); o = Vector((d.y, -d.x, 0)); m = (a + b) / 2
            if ways.contains(Point(m.x, m.y)): continue
            g = d * 0.02; h = 0.55 if masonry else R.uniform(0.18, 0.4); w = 0.5 if masonry else R.uniform(0.5, 0.9); q = [a + g - o * 0.25, b - g - o * 0.25, b - g + o * w, a + g + o * w]; t = [v + Vector((0, 0, h)) for v in q]; q = [v - Vector((0, 0, 0.4)) for v in q]
            put(m.x, m.y, LIP if masonry else R.choice(S['face']), [[tuple(v) for v in f] for f in (t, [q[3], q[2], t[2], t[3]][::-1], [q[0], q[1], t[1], t[0]], [q[1], q[2], t[2], t[1]], [q[3], q[0], t[0], t[3]])])
        if masonry:
            for j in range(3): course(c, -1.3 * (j + 1), -1.3 * j, S['face'], 2.2)
            kerb([(x, y) for x, y in c], 0.4, 0.45, 2.2, -4.2)
    z, k = (-4.0 if masonry else 0.0), 0; steps = [3.2, 2.6, 3.4, 4.2, 5, 6, 8] ; g = solid.buffer(-0.2)
    while z > -D and k < len(steps):
        z1 = max(-D, z - steps[k]); grow = (0.55 if not masonry else -1.2 - k * 0.8) * (1 if k else 0.3); nxt = g.buffer(grow)
        if nxt.is_empty: break
        for q in polys(g, 6):
            c = cut(list(q.exterior.coords)[:-1] if shapely.is_ccw(q.exterior) else list(q.exterior.coords)[:-1][::-1], 1.7); n = len(c); ctr = q.centroid
            def pt(i, zz, u):
                x, y = c[i % n]; a, b = Vector(c[(i - 1) % n]), Vector(c[(i + 1) % n]); t = (b - a).normalized(); o = Vector((t.y, -t.x)); f = 0.9 * noise.noise((x * 0.35, y * 0.35, zz * 0.12)) + 0.35 * noise.noise((x * 1.1, y * 1.1, zz * 0.5)) - (0.25 if zz > -0.2 else 0); return (x + o.x * (u + f), y + o.y * (u + f), zz)
            for i in range(n):
                x, y = c[i]; o = Vector((c[(i + 1) % n][1] - y, x - c[(i + 1) % n][0]))
                if o.y > 0.3 * o.length: continue
                put(x, y, JOINT, [[pt(i, z1, grow - 0.5), pt(i + 1, z1, grow - 0.5), pt(i + 1, z, -0.45), pt(i, z, -0.45)]])
                h = (z + z1) / 2; put(x, y, RK if (k + int(4 * noise.noise((x * 0.1, y * 0.1, k)))) % 2 else RK2, [[pt(i, h, grow * 0.6 + 0.15), pt(i + 1, h, grow * 0.6 + 0.15), pt(i + 1, z, 0), pt(i, z, 0)], [pt(i, z1, grow), pt(i + 1, z1, grow), pt(i + 1, h, grow * 0.6 + 0.15), pt(i, h, grow * 0.6 + 0.15)]])
        g, z, k = nxt, z1, k + 1
    ROPE, WOOD = V('#a88c5c', '#c0a470'), [V('#8a6440', '#a07a50'), V('#765434', '#8c6844')]
    for a, b, c, d in BRIDGES:
        def bridge(k, x, y, a=a, b=b, c=c, d=d):
            A, B = Vector((a, b, 0)), Vector((c, d, 0)); L = (B - A).length; u = (B - A).normalized(); s = Vector((-u.y, u.x, 0)); off = Vector((x - (a + c) / 2, y - (b + d) / 2, 0)); n = round(L / 0.5); turn = math.degrees(math.atan2(u.y, u.x))
            for i in range(n): p = A + u * (L * (i + 0.5) / n) + off; k.box((0.42, 3.5, 0.12), (p.x, p.y, -0.04 + R.uniform(-0.015, 0.015)), rot=(0, 0, turn + R.uniform(-2, 2)), paint=WOOD[i % 2])
            for q in (-1, 1):
                e = s * q * 1.85 + off; 
                for p in (A, B): v = p + e; k.tube([(v.x, v.y, -0.6), (v.x, v.y, 1.9)], [0.26, 0.2], WOOD[1], n=7); k.ball(0.27, (v.x, v.y, 1.95), paint=V('#a83c24', '#c05030'), sub=1)
                for zz, sag in ((1.35, 0.35), (0.7, 0.3)): k.tube([tuple(A + u * L * t + e + Vector((0, 0, zz - sag * 4 * t * (1 - t)))) for t in (0, 0.2, 0.4, 0.6, 0.8, 1)], 0.06, ROPE, n=4)
                for i in range(1, int(L / 1.4)): t = i / int(L / 1.4); v = A + u * L * t + e; k.tube([(v.x, v.y, -0.05), (v.x, v.y, 1.35 - 1.4 * t * (1 - t))], 0.04, ROPE, n=4)
        make((a + c) / 2, (b + d) / 2, bridge)
    return []

trees = (drop if 'drop' in S else walls)(); pools(); names = []
for n, (t, parts) in enumerate(sorted(TILES.items())):
    k = Cap(f'lm_{CODE}_rim_{n}', 500 + n); k.fine = 99; mx, my = mid(t)
    for paint, faces in parts['q'].items():
        bm = bmesh.new(); seen = {}
        def vert(p):
            key = tuple(round(c, 3) for c in p); seen[key] = seen.get(key) or bm.verts.new((p[0] - mx, p[1] - my, p[2])); return seen[key]
        for f in faces:
            vs = [vert(p) for p in f]
            if len(set(vs)) == len(vs):
                try: bm.faces.new(vs)
                except ValueError: pass
        k._add(bm, paint)
    for x, y, f in parts['make']: f(k, x - mx, y - my)
    k.export(OUT); names.append([n, round(mx, 1), round(-my, 1)])
text = open(FILE).read().split('\n'); old = json.loads('\n'.join(text)).get('trees', [])
bits = [b for b in PLAN['bits'] if b not in old] + trees
text = ['  "cliffs": ' + json.dumps(names) + ',' if l.startswith('  "cliffs"') else '  "trees": ' + json.dumps(trees) + ',' if l.startswith('  "trees"') else '  "bits": ' + json.dumps(bits) + ',' if l.startswith('  "bits"') else l for l in text]; open(FILE, 'w').write('\n'.join(text)); print(CITY, len(names), 'tiles', len(trees), 'trees')
