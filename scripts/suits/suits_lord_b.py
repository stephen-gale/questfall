# The Sunfury's great names (scripts/villains/lords/b.json), sheets 912 to 919: Kael'thas as the Magisters' Terrace has him, his four advisors, Pathaleon, Dar'Khan Drathir and Solarian,
# each after WoW's own model turned right round. WoW dresses the advisors and Solarian in the classes' own sets in other colours: those pieces are taken from the sets' sheets, every
# stuff in them dyed (`worn_as`), and what WoW's has that the set hasn't is painted here.
import copy, re
from bosshide import *
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat, bh, leaf, SP, BL
from suits_set_paladin import tilt, around, air, curl, sho, HEA, SHO
from suits_set_mage_b import SZ  # (read first, so its sheet is there to dye)
import suits_set_hunter_b, suits_set_warlock_b
import tailor as _t
from tailor import fingers as _fingers
CHE = dict(slot='chest', on='chest', both=False)

def two2(*l):
    """Each line and the same across the middle, with its width."""
    return [(r, w) for q, w in l for r in (q, neg(q))]

# ── A set's piece in another's colours ─────────────────────────────────────────────────────────────────────────────────────
HEX = re.compile(r'^([a-z]*:)?[0-9a-f]{6}$')
def _rgb(h): return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def _lum(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2] + 1
def dyer(ways, glow=None, kinds=None):
    """A stuff's new name. ways: (what it is, what it becomes), rrggbb each: a paint goes the way of the one nearest it in hue, as much lighter or darker than it as before. glow: the same for what shines (kept if None)."""
    def near(c, W):
        n = lambda q: np.array(q, float) / _lum(q)
        a, b = min(W, key=lambda w: np.linalg.norm(n(c) - n(_rgb(w[0]))) + 0.35 * abs(math.log(_lum(c) / _lum(_rgb(w[0])))) * 0.5); k = _lum(c) / _lum(_rgb(a)); q = _rgb(b); return ''.join(f'{max(0, min(255, int(v*k + max(0, k-1)*18))):02x}' for v in q)
    def f(m):
        if not HEX.match(m): return m
        kind, _, h = m.rpartition(':')
        if kind in ('glow', 'x', 'bright', 'gem', 'crystal', ''): return m if not glow else (kind + ':' if kind else '') + near(_rgb(h), glow)
        return f"{(kinds or {}).get(kind, kind)}:{near(_rgb(h), ways)}"
    return f
def _walk(v, f):
    if isinstance(v, str): return f(v)
    if isinstance(v, list): return [_walk(x, f) for x in v]
    if isinstance(v, tuple): return tuple(_walk(x, f) for x in v)
    if isinstance(v, dict): return {k: _walk(x, f) for k, x in v.items()}
    return v
def worn_as(sheet, slots, f, skip=None):
    """The pieces of a set's sheet for those slots, put on the one being drawn. f: a stuff's new name, or (piece, how many of its slot before it) -> one; skip: (piece, the same number): leave it out."""
    s, n = _t.NOW[0], {}
    for p in _t.SUITS[sheet].pieces:
        slot = p['slot'] if isinstance(p, dict) else p.slot
        if slot not in slots: continue
        i = n[slot] = n.get(slot, -1) + 1
        if skip and skip(p, i): continue
        g = f(p, i) if f.__code__.co_argcount == 2 else f
        if isinstance(p, dict): q = {k: (_walk(v, g) if k == 'm' else copy.deepcopy(v)) for k, v in p.items()}
        else:
            q = copy.copy(p); q.arm = copy.copy(p.arm); q.arm.parts = [_walk(copy.deepcopy(x), g) for x in p.arm.parts]; q.arm.piece = q; q.k = dict(p.k)
            if q.where.startswith('form'): s.forms = getattr(s, 'forms', 0) + 1; w = f'form{s.forms}:{s.name}'; _t.SHEET[w] = tuple(_t.SHEET[p.where]); q.where = w
        s.pieces.append(q)
        if not isinstance(q, dict) and q.where in ('skirt', 'gown'): robed(None)
def robed(p): _t.robed(p)

# ── What several of them have ─────────────────────────────────────────────────────────────────────────────────────────────
def cloak(m, paint, top=0.22, foot=0.37, y0=1.24, y1=0.17, z0=-0.26, z1=-0.50, folds=((-34, 3), (-17, -2), (2, 2), (19, -3), (35, 2)), edge_=None, **k):
    """A cloak hung from the shoulders: x -50 to 50 across it, y 0 its top, 80 its hem."""
    R = [' '.join(f'{x*(top+(foot-top)*t):.3f},{y0+(y1-y0)*t-0.02*abs(x):.3f},{z0+(z1-z0)*t+0.05*x*x+(0.013*math.cos(x*9) if t else 0):.3f}' for x in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)) for t in (0, 0.33, 0.66, 1)]
    with form(*R, slot='chest', on='chest', both=False, thick=0.02, rise=0.3, **{'step': (12, 10), **k}):
        P(edge_ or '~-50,0! 50,0! 50,80! -50,80!', m, t=3, b=2); [S(f'~{x*0.6:.0f},14 {x+d},44 {x*1.1:.0f},78', [3, 9, 6], 0.35, 0.35, 2) for x, d in folds]; paint()
def grain(m, x0=-46, x1=46, y0=4, y1=78, n=40, seed=3):
    """Coarse cloth, its threads hanging: long uneven streaks."""
    g = np.random.default_rng(seed)
    for _ in range(n): x, y, l = g.uniform(x0, x1), g.uniform(y0, y1 - 8), g.uniform(10, 34); I(f'~{x:.1f},{y:.1f} {x+g.uniform(-1,1):.1f},{min(y+l/2, y1):.1f} {x+g.uniform(-1,1):.1f},{min(y+l, y1):.1f}', g.uniform(0.6, 1.5), D(m, g.choice([0.6, 0.72, 0.85, 1.22])))
def dia(x, y, r, m, set_, two_=False, t=8):
    """A cut stone, lozenge-shaped, in its setting."""
    f = P2 if two_ else P; f(f'{x},{y-r*1.5} {x+r*1.25},{y} {x},{y+r*1.5} {x-r*1.25},{y}', set_, t=t - 2, b=2); f(f'{x},{y-r*1.05} {x+r*.85},{y} {x},{y+r*1.05} {x-r*.85},{y}', m, t=t, b=2); (I2 if two_ else I)(f'{x-r*.45},{y-r*.2} {x},{y-r*.75}', r * 0.2, D(m, 2.0))

# ── Thaladred the Darkener: the Destroyer's set as it is, and this cloak ──────────────────────────────────────────────────
with suit('plate913', 'knight'):
    CL, RE, HOT, BK = 'cloth:4a3c1c', 'cloth:842010', 'cloth:c03c18', 'cloth:17120e'
    def paint():
        grain(CL, y0=22, y1=70, n=60)
        P('~-50,0! 50,0! 50,20! 24,27 0,36! -24,27 -50,20!', 'cloth:5c140c', t=4, b=3)
        for s in (1, -1): f = lambda q: neg(q) if s < 0 else q; P(f('~2,3! 14,0 30,3! 32,10 18,14 4,12!'), HOT, t=7, b=6, dome=True); P(f('~3,14! 16,16 27,14! 20,23 4,28!'), D(HOT, 0.9), t=7, b=6, dome=True); [S(f(q), 3, 0.5, 0.5) for q in ('~10,3 16,8 14,12', '~10,17 14,21 10,25')]; [P(f(q), 'copper:c8682c', t=8, b=3) for q in ('~34,0! 50,0! 46,8! 50,16! 38,14! 42,8!',)]
        [edge(q, 2.6, RE) for q in ('~-50,21 -24,28 0,37 24,28 50,21', '~-50,15 -30,19 0,30 30,19 50,15')]
        for y, d in ((41, 13), (61, 7)):
            q = f'-50,{y} -34,{y+3} -25,{y-3} -13,{y+4} -5,{y+d-2} 0,{y+d+2} 5,{y+d-2} 13,{y+4} 25,{y-3} 34,{y+3} 50,{y}'; I(q, 4.4, D(RE, 0.35)); I(q, 2.6, D(RE, 0.85)); I(q, 0.7, HOT); I(' '.join(f'{a.split(",")[0]},{float(a.split(",")[1])+3.4}' for a in q.split()), 1.2, D(RE, 0.6))
        P('~-50,70! 50,70! 50,80! -50,80!', BK, t=5, b=2); [edge(f'-50,{y} 50,{y}', 2.2, RE) for y in (70.5, 78.6)]; [I(f'{x},72.5 {x+0.6},77', 0.9, 'bone:c8b89c') for x in range(-46, 49, 13)]; [I(f'{x},72 {x},77', 1.4, 'cloth:3a1c14') for x in range(-40, 49, 13)]
        [edge(f'~{s*48.6},16 {s*48.6},80', 2.6, RE) for s in (1, -1)]
    cloak(CL, paint, foot=0.36)

# ── Lord Sanguinar: the Lawbringer's helm and spaulders gone to blood red and slate; plate of slate over red, veined with rubies ──────────────
SG = dyer((('d8981c', '8c0e08'), ('ffe070', 'd02818'), ('b8701c', '6c0a06'), ('a29ea6', '46424a'), ('6c4838', '2c2426'), ('d4d0d4', '605e68')), kinds={'gold': 'steel', 'copper': 'steel', 'bone': 'steel'})
with suit('plate914', 'knight'):
    GY, DK, RD, HOT, RU, LE = 'steel:4c464c', 'steel:262024', 'steel:80100c', 'steel:c4241a', 'gem:ff3c34', 'leather:342a2a'; PK = 'glow:e04848'
    r_ = lambda q, w=3.4, m=RD: (I(q, w + 2.2, D(m, 0.28)), I(q, w, m), I(q, w * 0.34, HOT)); r2 = lambda q, w=3.4, m=RD: (I2(q, w + 2.2, D(m, 0.28)), I2(q, w, m), I2(q, w * 0.34, HOT))
    worn_as('plate222', ('head', 'shoulders'), SG)
    with chest():   # slate over the breast, a web of red lines from three stones at the throat out over each breast; the belly in ribs of slate, red plates at the flanks
        X('torso', -4, 126, DK, t=2); P2('~2,-4! 60,-4! 100,-2! 106,40! 96,58 70,66 34,64 4,54!', GY, t=5, b=8, dome=True); Z2('~36,18 78,14 90,40 60,54 36,46', 1.35, 9); [S2(q, 8, 0.4, 0.4) for q in ('~10,50 40,60 80,56 100,44', '~60,0 74,14 96,18', '~30,30 24,44 32,56')]; scr(-96, 0, 96, 60, GY, 34, 3)
        [r2(q, w) for q, w in (('~0,40 10,34! 22,20! 40,16! 52,24! 70,14! 88,8', 3.4), ('~10,34 18,44! 34,48! 46,60! 70,68 96,62', 3.4), ('~22,20 16,10! 26,2 40,4', 2.6), ('~0,56 14,60! 26,72! 46,76 66,82 98,74', 3.6), ('~40,16 46,8 60,4', 2.4), ('~34,48 44,38! 56,42', 2.2))]
        P('~-9,14! 0,9 9,14! 8,24 0,34! -8,24', D(RD, 0.4), t=9, b=2); P('~-6.5,15! 0,11.5 6.5,15! 5.5,23 0,30! -5.5,23', RU, t=11, b=4); I('~-3,16 -3.4,22 -1,26', 1.4, 'gem:ffd0c8'); [P2(q, m, t=t, b=2) for q, m, t in (('~12,9! 20,12! 17,26! 10,22!', D(RD, 0.4), 8), ('~13.4,11! 18.4,13.4! 16,23.4! 11.6,20.6!', RU, 10))]; P('0,38 5,46 0,56 -5,46', RU, t=10, b=3)
        for i, (y, w) in enumerate(((64, 26), (77, 23), (90, 21), (103, 18))): P(f'~{-w},{y+3}! 0,{y-2} {w},{y+3}! {w-3},{y+13} 0,{y+16} {-w+3},{y+13}!', D(GY, 1.0 - 0.06 * i), t=7 - i * 0.6, b=6, dome=True); S(f'~{-w+3},{y+12} 0,{y+15} {w-3},{y+12}', 5, 0.5, 0.35)
        [P2(q, m, t=6, b=5) for q, m in (('~34,80! 64,86 98,80! 98,92! 62,97 31,91!', RD), ('~31,95! 62,101 98,96! 98,104! 60,108 28,104!', D(GY, 0.8)), ('~27,108! 60,112 98,108! 98,122! 24,122!', D(RD, 0.85)))]; [r2(q, 2) for q in ('~34,80 64,86 98,80', '~27,108 60,112 98,108')]; [S2(q, 6, 0.5, 0.4) for q in ('~40,88 64,92 90,88', '~36,116 60,118 90,115')]; [dia(x, y, 3.2, RU, D(RD, 0.5), True, 10) for x, y in ((40, 71), (30, 82), (66, 101), (82, 70))]
        P2('~204,-4! 110,-4! 112,54! 150,66 204,60!', GY, t=5, b=7); P2('~204,64! 150,70 112,60! 112,122! 204,122!', D(RD, 0.8), t=4, b=4); [r2(q) for q in ('~200,14 170,22! 150,10 124,12', '~200,40 176,48! 150,40! 116,46', '~200,62 150,68 112,57')]; [S2(q, 9, 0.45, 0.4) for q in ('~196,28 160,32 126,28', '~190,80 150,86 116,78', '~192,102 150,106 116,100')]
    with sleeves(): X('arm', -4, 52, GY, t=2); Z('~14,0 60,0 56,14 18,14', 1.3, 6); [S(q, 8, 0.45, 0.4) for q in ('~0,12 37,20 73,12', '~-60,10 -30,16 -8,10')]; [(P(f'~-73,{y}! 0,{y+2} 37,{y+6} 73,{y}! 73,{y+11}! 37,{y+17} 0,{y+13} -73,{y+11}!', m, t=5, b=5), S(f'~-73,{y+9} 0,{y+11} 37,{y+15} 73,{y+9}', 5, 0.5, 0.3)) for y, m in ((20, RD), (36, D(RD, 0.75)))]; r_('~-73,20 0,22 37,26 73,20', 2); dia(37, 32, 3.4, RU, D(RD, 0.4), t=10); r_('~10,2 24,10 37,4 50,10 64,2', 2)
    with collar(lean=0.10, root=8): P('~-200,-10! 0,-6 200,-10! 200,12! -200,12!', D(GY, 0.75), t=4, b=3); [r_(f'~-200,{y} 0,{y+4} 200,{y}', 2.4) for y in (-8, 2)]
    with br(D(GY, 0.7), None, (62, 109)): P('~-73,72! 73,72! 73,100! -73,100!', RD, t=5, b=5); [S(q, 8, 0.45, 0.4) for q in ('~-60,82 -30,86 0,80', '~10,92 37,96 64,92')]; dia(37, 86, 6, RU, D(RD, 0.4), t=10); [rim('fore', a, b, GY, 7) for a, b in ((61, 72), (100, 109))]
    with gl(LE, None, None, 'black:141012', [(50, 0.03), (56, 0.052), (66, 0.056), (74, 0.030), (92, 0.026), (98, 0.036), (105, 0.030), (109, 0.003), (170, 0)], y=50):   # a round slate band at each end of a red sleeve, a red lozenge on every one
        X('hand', 72, 94, RD, t=3, b=3); [S(q, 9, 0.45, 0.45) for q in ('~4,76 37,84 70,76', '~-66,78 -36,86 -8,78', '~8,88 37,93 66,88')]; Z('~20,74 54,74 50,90 24,90', 1.25, 5); [(rim('hand', a, b, GY, 9), scr(-70, a + 1, 70, b - 1, GY, 16, a)) for a, b in ((49, 70), (92, 107))]; [r_(f'-73,{y} 73,{y}', 2) for y in (71, 91)]; [dia(x, y, r, RU, D(RD, 0.35), t=12) for x, y, r in ((37, 59, 5), (37, 82, 5.5), (37, 99.5, 4), (-36, 60, 4), (-36, 99.5, 3.4))]
        [S(q, 7, 0.4, 0.4) for q in ('~10,114 37,109 64,114', '~16,124 37,120 58,124', '~-60,116 -36,122 -12,116')]; [P(f'~{x-8},136! {x+8},136! {x+7},146! {x-7},146!', D(LE, 1.25), t=5, b=3) for x in (2, 25, 48)]
    with wb(RD, None, (104, 138)): [rim('belt', a, b, GY, 7) for a, b in ((103, 109), (133, 138))]; [r_(f'-200,{y} 200,{y}', 1.8) for y in (112, 130)]; [(P2(f'~{x-11},115! {x+11},115! {x+9},128! {x-9},128!', D(GY, 0.7), t=6, b=3), dia(x, 121.5, 3.6, RU, D(RD, 0.4), True, 9)) for x in (52, 92, 132, 172)]; P('~-30,108! 30,108! 34,121 30,134! -30,134! -34,121', GY, t=9, b=5); O(0, 121, 19, D(RD, 0.4), ry=10.5, t=10); O(0, 121, 16, PK, ry=8.2, t=12); I('~-10,117 -2,115.4 8,117', 1.8, 'glow:ffc0b8')
    with hips():   # a dark fold at the fork edged in a pale cord, red plates round it, slate on the hips
        X('torso', 116, 179, DK, t=2); P2('~24,122! 108,122! 108,150! 74,166 46,178! 30,160!', D(GY, 0.85), t=5, b=6); [S2(q, 9, 0.6, 0.6) for q in ('~40,132 70,140 100,134', '~44,146 70,154 104,146')]; P2('~16,122! 32,122! 42,140 48,158 52,178! 22,178! 24,150', RD, t=6, b=5); r2('~32,122 42,140 48,158 52,178', 2.4); P('~-19,121! 19,121! 21,150 10,178! -10,178! -21,150', 'cloth:2c2620', t=4, b=4); I2('~19,121 21,150 9,178', 3, 'leather:14100e'); I2('~19,121 21,150 9,178', 1.6, 'bone:8c8070'); S('0,126 0,176', 6, 0.7, 0.5)
        P2('~204,122! 130,122! 126,150! 150,170 204,176!', D(GY, 0.7), t=5, b=5); [r2(q, 3) for q in ('~200,140 170,146! 140,134 126,140', '~196,166 160,168 130,152')]; [S2(q, 8, 0.6, 0.6) for q in ('~190,150 164,158 138,150',)]
    with legs():   # slate ribs on the outer thigh, a great red bar down the front, red chevrons over the knee
        X('leg', -4, 88, D(GY, 0.75), t=2); [(P(f'~10,{y}! 40,{y+5} 66,{y}! 66,{y+9}! 40,{y+15} 10,{y+9}!', D(GY, 0.95 - 0.05 * i), t=5, b=5), S(f'~12,{y+8} 40,{y+14} 66,{y+8}', 5, 0.5, 0.3)) for i, y in enumerate((-2, 9, 20))]; P('~-30,-4! -2,-4! 8,12 6,34! -10,42! -24,30 -20,12', RD, t=7, b=6); r_('~-2,-4 8,12 6,34 -10,42', 2.4); S('~-14,0 -8,16 -10,32', 8, 0.4, 0.5); dia(-8, 34, 3.4, RU, D(RD, 0.4), t=10)
        [(P(f'~-40,{y+8}! -12,{y+12} 4,{y}! 20,{y+12} 60,{y+6}! 60,{y+18}! 20,{y+24} 4,{y+13}! -12,{y+24} -40,{y+20}!', m, t=6 + i, b=5), r_(f'~-40,{y+8} -12,{y+12} 4,{y} 20,{y+12} 60,{y+6}', 1.8)) for i, (y, m) in enumerate(((36, D(RD, 0.8)), (54, RD)))]; P('~-66,-4! -44,-4! -46,50! -66,50!', D(RD, 0.6), t=4, b=4); [S(q, 8, 0.5, 0.4) for q in ('~-64,14 -54,18 -46,12', '~-64,32 -54,36 -46,30')]
    with boots(flare=[(28, 0.045), (40, 0.066), (54, 0.060), (64, 0.030), (86, 0.020), (94, 0.030), (102, 0.026), (106, 0.003), (150, 0)]):   # a wide red cuff at the knee with a pink stone like a leaf in it, slate hide to a red band at the ankle
        X('boot', 28, 156, LE, t=2); wrx = [S(q, 10, 0.45, 0.4) for q in ('~-40,70 -10,78 20,70', '~-30,84 0,90 34,82', '~40,68 52,80 60,72', '~-60,72 -50,84 -44,76')]; X('boot', 28, 62, D(RD, 0.85), t=6, b=6); [S(q, 9, 0.45, 0.4) for q in ('~-60,36 -44,50 -30,40', '~30,38 44,52 60,38')]; r_('-66,30 66,30', 3); r_('~-66,59 -30,58 0,66 30,58 66,59', 3); O(0, 47, 15, D(RD, 0.35), ry=18, t=9); P('~0,31! 10,38 12,50 0,63! -12,50 -10,38', PK, t=12, b=6, dome=True); I('~-4,37 -7,46 -4,54', 2, 'glow:ffc0b8'); [S(q, 3, 0.35, 0.3) for q in ('0,36 0,60', '~4,40 6,48 3,56')]
        rim('boot', 91, 104, D(RD, 0.8), 7); [S(f'~{x},94 {x+3},102', 3, 0.5, 0.4) for x in range(-60, 64, 12)]; [S(q, 7, 0.4, 0.4) for q in ('~-40,114 0,108 40,114', '~-36,126 0,120 36,126')]; toe(D(LE, 0.75), 134, 4); X('boot', 151, 157, D(LE, 0.5), t=4, b=2)
    CL = 'cloth:4e4438'
    def paint():
        grain(CL, y0=8, y1=74, n=70); P('~-34,0! 34,0! 22,6 0,13! -22,6', RD, t=6, b=6, dome=True); S('~-22,4 0,9 22,4', 4, 0.45, 0.4); [edge(f'~{s*50},0 {s*48.4},40 {s*48.4},80', 3, RD) for s in (1, -1)]; edge('~-34,1 -22,7 0,14 22,7 34,1', 1.8, HOT)
        P('-50,72.6 50,72.6 50,80 -50,80', D(RD, 0.75), t=5, b=2); [edge(f'-50,{y} 50,{y}', 1.2, RD) for y in (73, 79)]; [I(f'{x},75 {x+3},75 {x+3},77.4 {x+1},77.4', 0.8, HOT) for x in range(-46, 46, 6)]
    cloak(CL, paint)

# ── Grand Astromancer Capernian: the Aldor's mantle and vest in slate with violet and red fire; a red robe of her own ───────────────────────
SLT = (('744c38', '46463e'), ('d0b898', '8c8c7c'), ('b08c60', '68665c'), ('4c2c20', '30302a'), ('845840', '4c4a40'), ('9c6034', '58564a'), ('3460b0', '8c1014'), ('7ca4e0', 'a0181c'), ('a4c0ec', '7c7a70'))
VIO = (('58a4ec', '7048f0'), ('d8f0ff', 'e0d4ff'), ('a0dcff', 'b090ff'), ('3c90e8', '7030f0')); FIR = (('58a4ec', 'f03420'), ('e0f2ff', 'fff0f0'), ('a0dcff', 'ff6050'), ('3c90e8', '9040f0')); PAL = (('58a4ec', 'b4a4ff'), ('e0f2ff', 'ffffff'), ('a0dcff', 'c0a8ff'), ('3c90e8', '8050f0'))
with suit('cloth915', 'mage'):
    GY, DK, LT, RD, HOT, VT = 'leather:46463e', 'leather:2a2a26', 'steel:828072', 'cloth:8e1014', 'cloth:c42428', 'glow:6c40f0'
    g2 = lambda q, w=3: (I2(q, w + 2.2, D(GY, 0.35)), I2(q, w, GY), I2(q, w * 0.35, LT))
    worn_as('cloth206', ('shoulders',), lambda p, i: dyer(SLT, (FIR, PAL, FIR, VIO)[i] if i < 4 else PAL))
    worn_as('cloth206', ('chest',), dyer(SLT, VIO), skip=lambda p, i: not isinstance(p, dict) and p.where in ('skirt', 'gown', 'arm'))
    def violet(x, y, w, h, t=10):   # (a violet stone cut long, in a slate setting)
        P(f'~{x-w-3},{y}! {x-w*.6},{y-h-3}! {x+w*.6},{y-h-3}! {x+w+3},{y}! {x+w*.6},{y+h+3}! {x-w*.6},{y+h+3}!', LT, t=t - 2, b=2); P(f'~{x-w},{y}! {x-w*.6},{y-h}! {x+w*.6},{y-h}! {x+w},{y}! {x+w*.6},{y+h}! {x-w*.6},{y+h}!', 'glow:4c24c8', t=t, b=2); P(f'~{x-w*.7},{y-h*.1}! {x-w*.45},{y-h*.7}! {x+w*.45},{y-h*.7}! {x+w*.7},{y-h*.1}!', 'glow:8c68ff', t=t + 1, b=1); I(f'{x-w*.4},{y-h*.5} {x+w*.2},{y-h*.5}', max(h * 0.16, 0.8), 'glow:d0c0ff')
    with gown(off=0.016, flare=[(0, 0.006), (44, 0.004), (74, 0.008), (92, 0.026), (111, 0.050), (113, 0.048)]):   # slate to the elbow, red between, a bell of slate drawn up to a point outside, a violet stone set in it
        X('gown', -4, 115, RD, t=2); [S(q, 7, 0.45, 0.45) for q in ('~10,58 37,64 64,58', '~-60,60 -36,66 -10,60', '~12,72 30,76 40,72')]; P('~-73,-4! 73,-4! 73,40! 56,48 37,54! 18,48 0,40! -73,42!', GY, t=5, b=6); [S(q, 9, 0.45, 0.45) for q in ('~4,14 37,22 70,14', '~-66,18 -36,26 -8,18', '~10,34 37,42 64,34')]; Z('~16,0 58,0 54,14 20,14', 1.35, 6); edge('~-73,42 0,40 18,48 37,54 56,48 73,40', 2.4, LT); scr(-70, 0, 70, 38, GY, 30, 3)
        P('~-73,98! -40,94 0,92! 14,84 37,66! 60,84 73,92! 73,115! -73,115!', GY, t=6, b=6); edge('~-73,98 -40,94 0,92 14,84 37,66 60,84 73,92', 2.4, LT); [S(q, 9, 0.45, 0.45) for q in ('~20,100 24,108', '~54,98 52,108', '~-50,100 -46,110', '~-20,98 -18,110')]; scr(-70, 94, 70, 112, GY, 20, 5); I('-73,113 73,113', 2.6, D(GY, 0.5)); O(37, 92, 8.4, LT, ry=9.6, t=9); O(37, 92, 6, 'glow:4c24c8', ry=7.4, t=11); O(36, 90, 3.4, 'glow:8c68ff', ry=4, t=12); O(35, 89, 1.2, 'glow:e0d4ff')
    with belt(off=0.046):   # two slate bands crossing over a third, a violet lozenge where they meet
        X('belt', 107, 134, DK, t=3, b=3); [(P(f'-200,{y} 200,{y} 200,{y+5} -200,{y+5}', GY, t=6, b=4), I(f'-200,{y+1} 200,{y+1}', 1.1, LT)) for y in (106, 130)]
        for a, b in ((110, 130), (130, 110)): q = f'~-96,120 -50,{a} -20,{(a+120)/2:.0f} 0,120 20,{(b+120)/2:.0f} 50,{b} 96,120'; I(q, 9.6, DK); I(q, 7.4, GY); I(q, 1.2, LT)
        I2('~96,120 130,117 170,122 200,119', 9.6, DK); I2('~96,120 130,117 170,122 200,119', 7.4, GY); I2('~96,118 130,115 170,120 200,117', 1.2, LT); P('-21,120 0,109 21,120 0,131', LT, t=10, b=3); P('-15.5,120 0,112 15.5,120 0,128', 'glow:4c24c8', t=12, b=2); P('-11,119 0,113.6 11,119', 'glow:8c68ff', t=13, b=1); I('-7,117 0,114', 1, 'glow:e0d4ff')
    with gloves(off=0.013, flare=[(98, 0.006), (112, 0.002), (170, 0)]):   # red mitts, the fingers bare
        SK = 'flesh:c07c60'; X('hand', 126, 173, SK, t=1); _fingers(D(SK, 0.35), 134, 1.5); X('hand', 96, 134, D(RD, 1.05), t=3.5, b=3); X('hand', 96, 108, GY, t=5, b=3); [S(q, 7, 0.45, 0.45) for q in ('~8,116 37,111 66,116', '~12,126 37,122 62,126', '~-60,114 -36,120 -12,114')]; [P(f'~{x-7},132! {x+7},132! {x},142!', D(RD, 0.9), t=4, b=2) for x in (2, 25, 48)]; I('-73,132 73,132', 1.6, D(RD, 0.45)); I('-73,108.4 73,108.4', 1.4, LT)
    with robe(off=0.02, wide=0.075, fold=0.03):   # red, darker in its folds; a panel before and behind with a chain of rings faint in it, slate corners at its foot; slate at the hips and round the hem, a violet stone in the hem before and behind
        X('skirt', -4, 134, D(RD, 0.85), t=2); [S2(q, 11, 0.5, 0.45) for q in ('~54,0 50,40 58,98', '~70,30 78,60 74,100', '~146,0 150,40 142,98', '~130,30 122,60 126,100')]
        P2('~66,-4! 134,-4! 130,40 122,66! 100,72 78,66! 70,40', GY, t=5, b=6); [S2(q, 8, 0.45, 0.45) for q in ('~82,4 86,30 84,56', '~104,2 102,30 106,58', '~120,6 116,34 114,56')]; edge('~66,-4 70,40 78,66 100,72 122,66 130,40 134,-4', 2.4, LT); edge('~-66,-4 -70,40 -78,66 -100,72 -122,66 -130,40 -134,-4', 2.4, LT)
        for c in (0, 200, -200):
            P(f'~{c-32},-4! {c+32},-4! {c+36},84! {c-36},84!', D(RD, 1.1), t=4, b=4); [I(f'~{c+s*32},-4 {c+s*36},84', 2, D(RD, 0.4)) for s in (1, -1)]; [I(f'~{c+s*26},-4 {c+s*30},84', 1.4, D(RD, 0.6)) for s in (1, -1)]; Z(f'~{c-16},0 {c+16},0 {c+18},60 {c-18},60', 1.25, 8)
            for y, r in ((8, 10), (24, 9), (39, 8), (53, 7)): I(G.circle(c, y, r * 1.25, r * 0.8), 2.4, D(RD, 0.75), closed=True); I(G.circle(c, y, r * 1.25, r * 0.8), 1.1, HOT, closed=True); [I(f'~{c+s*r*1.25},{y} {c+s*(r*1.25+7)},{y+5} {c+s*(r*1.25+4)},{y+11}', 1.0, HOT) for s in (1, -1)]
            [I(f'~{c+s*2},62 {c+s*7},70 {c+s*3},80', 1.1, HOT) for s in (1, -1)]; I(f'{c-36},84 {c+36},84', 3, D(RD, 0.4))
            [P(f'~{c+s*38},66! {c+s*30},64! {c+s*28},76! {c+s*14},78! {c+s*12},87! {c+s*38},87!', GY, t=8, b=4) for s in (1, -1)]; [I(f'{c+s*30},66 {c+s*28},77 {c+s*14},79', 1.2, LT) for s in (1, -1)]
        [(P(f'~{c-64},112! {c-44},106 {c-18},84 {c},76 {c+18},84 {c+44},106 {c+64},112! {c+64},134! {c-64},134!', DK, t=6, b=6), edge(f'~{c-62},111 {c-44},106 {c-18},84 {c},76 {c+18},84 {c+44},106 {c+62},111', 2.2, GY), S(f'~{c-46},120 {c-18},100 {c},94 {c+18},100 {c+46},120', 8, 0.5, 0.45)) for c in (100, -100)]
        X('skirt', 102, 134, GY, t=7, b=5); I('-200,103 200,103', 1.4, LT); [S2(q, 9, 0.4, 0.4) for q in ('~60,112 100,106 140,112', '~56,126 100,120 144,126')]; scr(-196, 106, 196, 130, GY, 60, 7); I('-200,131.6 200,131.6', 2.4, DK)
        for c in (0, 200, -200): P(f'~{c-46},116! {c-30},104! {c+30},104! {c+46},116! {c+32},129! {c-32},129!', D(GY, 1.15), t=9, b=5); I(f'{c-45},116 {c-30},105 {c+30},105 {c+45},116', 1.4, LT); violet(c, 116, 26, 6.4, 13)
    with boots(off=0.02): X('boot', 60, 157, 'leather:4c3028', t=2); [S(q, 7, 0.4, 0.4) for q in ('~-40,112 0,106 40,112', '~-34,124 0,119 34,124')]; toe('leather:4c3028', 134, 3); X('boot', 151, 157, 'leather:241612', t=4, b=2)

# ── Master Engineer Telonicus: the Demon Stalker's set in blue-black and bronze, and this cloak ────────────────────────────────────────
TL = (('62402a', '2c3e50'), ('4c3020', '202e3c'), ('78665e', '80694c'), ('6c6040', '5c4c38'), ('2e2420', '34261c'), ('4a2018', '6a584a'), ('7c706c', '54463c'), ('887870', '705e46'), ('685c44', '705e46'), ('140e0c', '0c0c0e'), ('a87c3c', 'b08c44'), ('a89868', 'a89868'), ('7c3830', '3c5064'), ('54492e', '6a583c'))
with suit('leather916', 'rogue'):
    f = dyer(TL, kinds={'leather': 'steel', 'flesh': 'steel'})
    worn_as('leather246', ('head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs'), f)
    for p in _t.NOW[0].pieces:   # (no fel stone in the beak: WoW's is shut there)
        if not isinstance(p, dict) and p.where == 'head': p.arm.parts = [q for q in p.arm.parts if not (str(q.get('m', '')).startswith('glow') and 'o' in q and abs(np.mean([a for a, b in q['o']])) < 4 and np.mean([b for a, b in q['o']]) > 160)]
    B, H, BK = 'steel:2c3e50', 'steel:80694c', 'leather:101418'
    with boots(flare=[(26, 0.030), (36, 0.044), (62, 0.066), (68, 0.062), (71, 0.006), (150, 0)]):   # a bell of blue plate over the knee, a dark stud in it, plain black boots under
        X('boot', 60, 157, BK, t=2); [S(q, 8, 0.5, 0.7) for q in ('~-40,76 0,80 40,76', '~-30,90 6,94 40,88', '~-40,112 0,106 40,112', '~-34,124 0,118 34,124')]; P('~-52,100! 0,94 52,100! 52,107! 0,101 -52,107!', D(BK, 1.6), t=4, b=3); X('boot', 26, 70, B, t=7, b=6); [S(q, 10, 0.45, 0.5) for q in ('~-40,36 -30,50 -34,62', '~40,36 30,50 34,62', '~-62,40 -56,52 -60,62')]; edge('-66,29 66,29', 4.4, H); edge('-66,67 66,67', 5, H); [edge(q, 3.6, H) for q in two('~34,30 26,40 36,50', '~66,46 50,56 44,66', '~20,67 14,60 0,58')]; O(0, 45, 9, D(B, 0.45), t=9); O(0, 45, 6.4, 'steel:22282c', t=11); O(-1.5, 43, 2, 'steel:5c6870'); scr(-60, 30, 60, 64, B, 26, 5); toe(D(BK, 1.5), 134, 4); X('boot', 151, 157, D(BK, 0.5), t=4, b=2)
    CL, RB, OR, PK = 'cloth:5a3458', 'leather:58221c', 'leather:9c5830', 'cloth:b88078'
    def paint():
        [S(q, 5, 0.45, 0.5) for q in ('~-40,20 -18,30 0,34 18,30 40,20', '~-36,27 -14,40 0,45 14,40 36,27')]
        P('~-46,0! 46,0! 40,13 0,18! -40,13', 'leather:8c4c40', t=5, b=4); [(edge(f'~-46,{y} -20,{y+5} 0,{y+7} 20,{y+5} 46,{y}', 2.8, OR)) for y in (10, 14.5)]
        for y in (2.5, 8): P(f'-44,{y-1.6} 44,{y-1.6} 44,{y+1.6} -44,{y+1.6}', RB, t=7, b=2); P(f'{-7},{y-2.6} 7,{y-2.6} 7,{y+2.6} -7,{y+2.6}', OR, t=9, b=2); F(f'-4,{y-1} 4,{y-1} 4,{y+1} -4,{y+1}', 'black:2c100c'); I(f'-5,{y} 1,{y}', 0.7, D(OR, 1.4))
        [(P(f'~{s*50},14! {s*43},16! {s*44.5},80! {s*50},80!', RB, t=5, b=2), [I(f'~{s*46.8},{y} {s*47.2},{y+1.8}', 1.5, PK) for y in range(18, 72, 4)], I(f'{s*43.4},16 {s*44.6},72', 0.9, D(OR, 0.9))) for s in (1, -1)]
        P('-50,70 50,70 50,80 -50,80', RB, t=6, b=2); edge('-50,70.6 50,70.6', 1.2, OR); [O(x, y, 1.2, PK, ry=0.9) for y, a in ((73.6, 0), (77, 3)) for x in range(-46 + a, 48, 7)]; [P(f'~{x},78.6! {x+5},78.6! {x+2.5},80.6!', PK, t=7, b=1) for x in range(-50, 49, 6)]
    cloak(CL, paint, folds=((-30, 2), (-12, -2), (10, 2), (30, -2)))

# ── High Astromancer Solarian: the Voidheart's set as it is, but its skirt as WoW lays it on her: broad woven bands, a hanging of lavender plates in two tiers ─────
from suits_zone_e import bust, arm, neck, tippets, foot_
with suit('cloth919', 'mage'):
    V, WV, WH, LV, BN, HI = 'cloth:34143c', 'cloth:4e325c', 'cloth:6c5488', 'steel:7c76a8', 'steel:988c74', 'steel:e8dfc4'
    worn_as('cloth246', ('chest',), lambda m: m, skip=lambda p, i: not isinstance(p, dict) and p.where in ('skirt', 'gown'))
    worn_as('cloth246', ('chest',), lambda m: m, skip=lambda p, i: isinstance(p, dict) or p.where != 'gown')
    def wo(q, w, t=I2): t(q, w + 3, D(V, 0.45)); t(q, w, WV); t(q, w * 0.35, WH)
    def bz(q, w=4.4, t=I): t(q, w + 2.4, D(BN, 0.28)); t(q, w, BN); t(q, w * 0.4, HI)
    with robe(wide=0.085):
        X('skirt', -4, 134, V, t=2); Z('~-200,96 200,96 200,134 -200,134', 0.75, 14)
        for c, f in ((0, lambda q: ' '.join(('~' if p[0] == '~' else '') + f'{(200-float(p.strip("~!").split(",")[0]))},{p.strip("~!").split(",")[1]}' + ('!' if p.endswith('!') else '') for p in q.split())), (1, lambda q: q)):   # (behind as before, but the hanging)
            for q, w in (('~8,70 13,92 26,110 42,130', 7), ('~20,62 22,84 38,104 60,130', 6.4), ('~34,56! 48,70! 34,84! 26,70! 38,68', 5.4), ('~52,40 48,56 62,74! 52,90! 64,112 78,130', 6.4), ('~72,30 66,50 80,70! 70,88! 82,108 92,130', 5.6), ('~88,24 84,42 96,60', 5)): wo(f(q), w)
        [wo(q, 5) for q in ('100,64! 116,82! 100,100! 84,82! 98,72!', '~100,108 100,130')]
        [(P(f'{c},100 {c+9},114 {c},129 {c-9},114', D(V, 0.5), t=4, b=2), wo(f'{c},100! {c+9},114! {c},129! {c-9},114! {c},100', 3.6, I)) for c in (0, 200, -200)]
        for x, d in ((56, 0), (90, -4)): q = f'~{x-13},-4! {x+13},-4! {x+17},{40+d}! {x+2},{62+d}! {x-15},{46+d}!'; P2(q, LV, t=5, b=5); [I2(f'~{x+k},4 {x+k-2},24 {x+k},{42+d}', 1.2, D(LV, 0.6)) for k in (-7, 1, 8)]; bz(f'{x-13},-4 {x-15},{46+d} {x+2},{63+d} {x+17},{40+d} {x+13},-4', 4, I2)
        P2('~200,-4! 150,-4! 152,18! 178,30 200,56!', LV, t=6, b=5); bz('~150,-4 152,18 178,30 200,57', 4.4, I2); [I2(q, 1.3, D(LV, 0.6)) for q in ('~166,2 170,16 184,26', '~182,0 186,18 194,34')]
        P('~-26,8! 26,8! 24,44! 34,58! 24,72 0,94! -24,72 -34,58! -24,44!', D(V, 0.8), t=6, b=4); P('~-18,30! 18,30! 16,58! 0,72! -16,58!', LV, t=8, b=5); [I(f'~{x},34 {x*0.8},50 {x*0.5},62', 1.3, D(LV, k)) for x, k in ((-10, 0.6), (-3, 1.35), (5, 0.6), (11, 0.6))]
        bz('~-26,10 -24,44 -34,58 -24,71 0,93 24,71 34,58 24,44 26,10', 5); bz('~-17,40 -16,58 -8,64 0,56 8,64 16,58 17,40', 3.6); P('~-7,76! 0,72 7,76! 0,86!', LV, t=9, b=2)
        P('~-38,-4! 38,-4! 32,10! 16,22! 0,38! -16,22! -32,10!', LV, t=9, b=6); [I(q, 1.4, D(LV, 0.6)) for q in ('~-20,0 -14,12 -6,20', '~16,0 12,12 5,22')]; Z('~-10,2 10,2 6,20 -6,20', 1.3, 5); bz('~38,-4 32,10 16,22 0,38 -16,22 -32,10 -38,-4', 5)
        rim('skirt', 129, 134, D(V, 0.8), 4)

# ── Kael'thas Sunstrider, as he stands in the Magisters' Terrace: grey as the dead, a fel crystal through his breast, black and red cut with silver ──────────────
with suit('cloth912', 'mage'):
    SK, RD, BK, SV, DR, MV, FE = 'flesh:aea6a6', 'cloth:661410', 'cloth:0e0a0c', 'silver:8a827e', 'cloth:3c0c0a', 'steel:4c4042', 'glow:9ce024'
    sv = lambda q, w=2.6, t=I: (t(q, w + 2, 'black:0c080a'), t(q, w, SV), t(q, w * 0.3, 'silver:c8c2be')); s2 = lambda q, w=2.6: sv(q, w, I2)
    def eye(x, y, w, h, set_=SV, t=9, two_=False):   # (a fel stone, long and pointed)
        f = P2 if two_ else P; f(f'~{x},{y-h-2}! {x+w+2},{y} {x},{y+h+2}! {x-w-2},{y}', set_, t=t, b=3); f(f'~{x},{y-h}! {x+w},{y} {x},{y+h}! {x-w},{y}', 'glow:78c418', t=t + 2, b=3); f(f'~{x-w*.1},{y-h*.7}! {x+w*.5},{y} {x-w*.1},{y+h*.55}! {x-w*.5},{y}', 'glow:c8f050', t=t + 2.5, b=2)
    with helm(off=0.034, snug=0.004):   # a cap of black and red bands arched one over another, silver between, drawn to a point on the brow round a green stone
        P2('~0,-2! 304,-2! 304,96! 200,98 120,94 80,90 40,92 0,116!', BK, t=5, b=6); [P2(q, RD, t=6, b=4) for q in ('~22,72! 60,62 120,66 200,70 304,68! 304,80! 200,82 120,78 70,76 40,82!', '~40,30! 100,24 200,26 304,24! 304,42! 200,46 110,44 50,50!')]
        [s2(q, w) for q, w in (('~0,114 40,91 80,89 120,93 200,97 304,95', 5), ('~20,84 60,74 120,80 200,84 304,82', 2.6), ('~14,66 50,58 120,62 200,66 304,64', 2.6), ('~10,46 60,48 120,46 200,48 304,45', 2.4), ('~10,24 60,22 200,24 304,22', 2.4), ('~10,98 24,90 26,78! 14,70 6,60', 2.2), ('~14,104 34,88 46,84', 2))]; [s2(f'~{x},88 {x+8},80 {x+4},74', 1.6) for x in range(60, 290, 24)]
        eye(0, 86, 7, 13, t=10); P('~-4,104! 0,102 4,104! 0,118!', SV, t=9, b=3)
    horn('0,1.74,0.40 0,1.86,0.43 0,1.99,0.40', [0.028, 0.022, 0.002], 'silver:8c8482', both=False, sides=5, rings=4)
    with chest():   # bare, violet in its hollows, sick green round the stone; a red corset cut to a point under the breast, a tree of silver on it
        bust(SK, 70); [Z2(q, 0.62, 12) for q in ('~60,16 96,10 96,60 64,58', '~22,56 60,62 60,70 22,68')]; P2('~70,20 98,14 98,62 78,58', 'flesh:6c6078', t=1.2, b=9) if 0 else [O2(x, y, r, 'flesh:7c7088', t=1) for x, y, r in ()]
        O(0, 28, 15, 'flesh:a8b070', ry=15, t=2); O(0, 28, 9, 'glow:a8d838', ry=9, t=3); [I(f'~0,28 {math.cos(a)*14:.1f},{28+math.sin(a)*12:.1f} {math.cos(a+.15)*26:.1f},{28+math.sin(a+.15)*22:.1f}', 1.3, 'glow:98c040') for a in np.linspace(0.3, 6.1, 9)]
        P2('~0,50! 14,62 34,70! 60,66 104,64! 204,70! 204,124! 0,124!', D(BK, 1.6), t=4, b=4); P2('~8,68! 18,70 34,76! 40,86 36,104! 20,100 8,96!', RD, t=6, b=6); P2('~46,72! 70,70 104,68! 104,110! 70,112 44,106! 50,88!', D(RD, 0.85), t=5, b=6); P2('~112,76! 200,82! 200,118! 116,116!', D(RD, 0.7), t=5, b=6); [S2(q, 7, 0.45, 0.4) for q in ('~14,78 26,86 28,98', '~56,80 70,88 72,104', '~84,76 88,92 82,106', '~130,84 140,98 134,112', '~166,86 170,100 164,114')]
        [s2(q, w) for q, w in (('~0,49 14,61 34,69 60,65 104,63 204,69', 4.6), ('~5,72 6,90 10,108', 3), ('~6,76 16,74 22,84! 16,92', 2.2), ('~42,74 47,88 40,106', 2.6), ('~54,94 66,86 82,92! 72,102 58,104', 3), ('~10,108 24,102 40,107 70,113 104,111 200,117', 3), ('~120,96 140,88 160,98 180,90 200,98', 2.4), ('~96,72 90,84 98,96', 2))]; P2('~56,96 68,89 80,94 70,100', 'silver:c8c0bc', t=7, b=2)
        eye(0, 62, 4.6, 8, t=9); sv('0,74 0,108', 3.4); [I2(q, 2.6, 'glow:88c428') for q in ('~0,116 10,112 22,115 30,110', '~2,120 12,117 20,121')]; P('~-5,110! 5,110! 0,122!', 'glow:a8e030', t=9, b=2)
    neck(SK)
    with gown(off=0.012): arm(SK)
    horn('0,0.965,0.22 0.0,1.03,0.40 0.03,1.13,0.55 0.055,1.24,0.66', [0.04, 0.076, 0.066, 0.003], 'glow:a8dc30', slot='chest', on='chest', both=False, sides=5, rings=5, flat=1.3); halo('0,1.08,0.40', 0.30, '78e020', alpha=0.55, **CHE)
    # the fan behind his head: tall, notched, its ends brought forward; a peaked band of black and dark red at its foot
    fan = [' '.join(f'{x*w:.3f},{y+k*x*x:.3f},{z+f*x*x*x*x + f*0.35*x*x:.3f}' for x in (-1, -.8, -.5, -.25, 0, .25, .5, .8, 1)) for w, y, k, z, f in ((0.98, 1.86, -0.24, -0.62, 0.36), (0.76, 1.66, -0.12, -0.53, 0.32), (0.50, 1.44, 0.0, -0.44, 0.27), (0.34, 1.19, 0.06, -0.38, 0.13), (0.10, 1.00, 0.05, -0.37, 0.02))]
    with form(*fan, thick=0.022, step=(9, 10), **CHE):
        o = [(-50, 10), (-41, 4), (-43.5, 17), (-37, 22), (-33.5, 19), (-32, 4), (-24, 0), (-22, 10), (-14, 12), (-12, 0), (0, -3)]; e_ = '~' + ' '.join(f'{x},{y}!' for x, y in o) + ' ' + ' '.join(f'{-x},{y}!' for x, y in o[-2::-1]); P(e_ + ' 41,28! 38,44 46,60! 30,80! -30,80! -46,60! -38,44 -41,28!', MV, t=5, b=5)
        Z('~-24,14 24,14 18,36 -18,36', 1.45, 10); [S(q, 8, 0.45, 0.4) for q in ('~-34,18 -26,30 -22,44', '~34,18 26,30 22,44', '~-10,12 -8,28 -6,42', '~12,12 9,28 6,42')]; scr(-44, 14, 44, 46, MV, 30, 3); sv(e_, 2.6); [sv(q, 2.2) for q in two('~50,14 41,28 38,44 46,60')]
        P('~-40,52! 0,43 40,52! 46,62! 30,82! -30,82! -46,62!', BK, t=7, b=4); sv('~-42,53 -20,47 0,42 20,47 42,53', 3.4); P('~-20,57! 0,51 20,57! 12,70 0,74! -12,70', DR, t=9, b=4); sv('~-21,57 0,50 21,57 12,71 0,75 -12,71 -21,57', 2); [sv(q, 1.8) for q in two('~26,56 34,62 28,70! 22,66', '~38,58 40,66 34,74')]
    def leafy(rows, m, k, seed):   # (a plate drawn to three points like leaves, silver-edged, branching silver on it)
        with form(*rows, thick=0.024, step=(9, 10), **SHO):
            o = '~-50,0! 50,0! 50,40! 38,62! 24,54! 0,82! -24,54! -38,62! -50,40!'; P(o, m, t=5, b=6); Z('~-16,10 16,10 12,50 -12,50', 1.4, 9); [S(q, 9, 0.5, 0.45) for q in ('~-36,8 -30,30 -36,50', '~36,8 30,30 36,50', '~-14,30 -4,52 0,70')]; scr(-46, 6, 46, 56, m, 20, seed)
            q = '~-50,38 -38,60 -24,52 0,80 24,52 38,60 50,38'; I(q, 6.6, 'black:100a0c'); I(q, 4.4, MV); I(q, 1.7, 'silver:c0b8b4'); I('~-49,33 -38,54 -24,46 0,73 24,46 38,54 49,33', 1.1, 'glow:7c9c30'); [sv(b, 1.7) for b in two('~4,60 10,44 6,32! 16,24 14,12', '~8,40 18,38 24,28! 20,20', '~26,46 30,34 40,30! 36,18')]; sv('0,70 0,44', 1.7)
    leafy([ar(0.34, 1.20, 0.90, 0.25, sq=1.0), ar(0.50, 1.14, 0.88, 0.28, sq=1.0), ar(0.65, 1.03, 0.86, 0.25, sq=1.0), ar(0.79, 0.92, 0.84, 0.16, sq=1.0)], D(DR, 1.1), 1, 3)
    leafy([ar(0.24, 1.33, 0.98, 0.27, sq=1.0), ar(0.44, 1.29, 0.97, 0.31, sq=1.0), ar(0.64, 1.20, 0.97, 0.28, sq=1.0), ar(0.84, 1.10, 0.97, 0.17, sq=1.0)], RD, 1, 5)
    leafy([ar(0.13, 1.42, 1.06, 0.28, sq=1.0), ar(0.36, 1.43, 1.06, 0.33, sq=1.0), ar(0.60, 1.37, 1.07, 0.29, sq=1.0), ar(0.84, 1.29, 1.09, 0.17, sq=1.0)], RD, 1, 7)
    with form('0.09,1.02,0.285 0.15,1.18,0.305 0.21,1.33,0.25 0.24,1.43,0.10', '0.17,1.00,0.28 0.23,1.14,0.31 0.28,1.28,0.27 0.31,1.40,0.12', '0.22,0.99,0.27 0.32,1.10,0.29 0.37,1.24,0.27 0.40,1.38,0.13', slot='shoulders', on='pad', thick=0.022, step=(8, 8)): P('~-50,0! 0,4 50,0! 50,80! 0,72 -50,30!', D(MV, 0.8), t=5, b=5); sv('~-50,6 0,10 50,6', 9); sv('~-48,26 0,64 50,72', 9); sv('~-30,24 0,38 40,42', 4)
    for s, x, y in ((1, 0.86, 1.98), (-1, -0.86, 1.86)):   # the two fel fires that hang by him
        k = dict(slot='head', on='chest', both=False); halo(f'{x},{y},0.10', 0.27, '48e010', alpha=0.9, **k); halo(f'{x},{y},0.10', 0.15, 'd8ff30', alpha=1.0, **k); [flame(f'{x+a},{y-0.10},0.10', h, w, m, alpha=0.95, **k) for a, h, w, m in ((0, 0.34, 0.13, '40e010'), (-0.05, 0.24, 0.09, '80f018'), (0.05, 0.27, 0.09, '80f018'), (0, 0.20, 0.08, 'f0ff40'))]
    with bracers(off=0.05, flare=[(58, 0.060), (66, 0.052), (84, 0.030), (110, 0.034), (112, 0.030)]):   # a silver-black cuff turned out at the elbow round a green stone; red and black below in branching silver
        X('fore', 56, 113, BK, t=4, b=4); P('~-73,76! 73,76! 73,90! -73,90!', RD, t=5, b=4); [sv(f'~-73,{y} 0,{y} 37,{y+d} 73,{y}', w) for y, d, w in ((59, -4, 4.4), (74, 10, 2.6), (91, 6, 2.4), (109, 0, 4))]; [sv(f'~{x},62 {x+5},68 {x+1},74', 1.8) for x in (-60, -46, -32, -18, 4, 66)]; [sv(q, 1.8) for q in ('~20,100 30,94 37,104 44,94 54,100', '~-60,100 -40,94 -20,102', '~26,82 34,88 30,98', '~48,82 40,88 44,98')]; [I(q, 2.2, 'glow:80b828') for q in ('~28,90 34,96 32,104', '~46,90 40,96 42,104')]; eye(37, 71, 8, 14, t=11)
    with gloves(flare=[(98, 0.022), (118, 0.028), (128, 0.012), (170, 0)]):   # stripes of red, black and silver round the wrist, the ends of it torn red
        X('hand', 96, 173, D(SK, 0.62), t=1); _fingers('black:2c1814', 134, 1.6); X('hand', 96, 128, BK, t=4, b=4); [(P(f'~-73,{y}! 0,{y+2} 37,{y-2} 73,{y}! 73,{y+6}! 37,{y+4} 0,{y+8} -73,{y+6}!', m, t=6, b=4)) for y, m in ((99, RD), (108, SV), (118, D(RD, 0.8)))]; [S(q, 6, 0.45, 0.4) for q in ('~4,110 37,106 70,110', '~-66,112 -36,116 -10,112')]; P('~-73,124! 73,124! ' + ' '.join(f'{x},{y}!' for x, y in zip(range(73, -74, -9), [140, 128, 146, 130, 138, 127, 148, 131, 141, 128, 144, 130, 147, 128, 139, 130, 143])), RD, t=5, b=3); I('-73,125 73,125', 2, SV)
    with belt(off=0.036): X('belt', 112, 130, BK, t=4, b=3); [sv(f'-200,{y} 200,{y}', 2.4) for y in (113, 128)]
    with robe(off=0.02, wide=0.085, fold=0.03):   # black; two red bands swept back over the hips and one more below; a red hanging before in branching silver, a black spade at its foot; another behind, scrolled down its sides
        X('skirt', -4, 134, BK, t=2); [S2(q, 11, 0.3, 0.6) for q in ('~60,60 64,90 70,130', '~96,70 100,100 104,130')]
        P2('~22,-4! 150,-4! 166,30 168,62! 130,56 88,44 50,26 34,8!', D(RD, 0.95), t=5, b=6); [S2(q, 11, 0.5, 0.5) for q in ('~60,0 76,18 110,40', '~100,0 112,20 140,44', '~40,0 56,14 80,28')]; [s2(q, w) for q, w in (('~24,-2 36,9 52,27 88,45 130,57 168,63', 5), ('~36,-2 50,12 70,24 104,38 140,48 168,53', 2.6), ('~112,4 122,20 118,30! 128,14 124,4', 2))]
        P2('~30,60! 50,78 80,100 124,112! 124,122! 76,110 42,90!', RD, t=5, b=5); s2('~30,59 50,77 80,99 126,111', 2.8); s2('~40,90 76,110 126,122', 2.8)
        P('~-20,-4! 20,-4! 24,30 34,60 30,86! 32,134! -32,134! -30,86! -34,60 -24,30!', RD, t=7, b=6); Z('~-16,46 16,46 18,80 -18,80', 1.5, 8); P('~-20,-4! -8,-4! -10,14 -18,30! -24,28!', BK, t=8, b=3); P('~20,-4! 8,-4! 10,14 18,30! 24,28!', BK, t=8, b=3)
        [sv(q, w) for q, w in two2(('~21,-3 25,30 35,60 31,86 33,132', 3.6), ('~8,-3 10,14 18,30', 2.4), ('~18,30 16,40! 24,48 18,56! 28,62', 2.4), ('~30,60 24,66 28,74! 22,80 28,90', 2.2), ('~4,4 5,16 12,26 8,34', 1.8))]; P('~-13,26! -9,38 0,34 9,38 13,26! 14,46 0,66! -14,46', 'silver:948c88', t=9, b=3); P('~-8,30! -6,42 0,38 6,42 8,30! 9,46 0,62! -9,46', 'glow:7cc020', t=11, b=3); P('~-3,42 0,40 3,42 0,57!', 'glow:d0f460', t=12, b=1)
        P('~0,82! 10,92 32,96! 34,134! -34,134! -32,96! -10,92', BK, t=9, b=4); sv('~-32,96 -10,92 0,82 10,92 32,96', 4); P('~0,94! 14,108 22,126 0,133! -22,126 -14,108', D(RD, 0.9), t=10, b=4); sv('~0,93 14,108 23,127', 2.6); sv('~0,93 -14,108 -23,127', 2.6); sv('-34,132 34,132', 3); [sv(q, 2) for q in two('~26,100 22,112 30,124',)]; eye(0, 114, 6.4, 9, t=12)
        for c in (200, -200): P(f'~{c-38},-4! {c+38},-4! {c+42},134! {c-42},134!', D(RD, 0.85), t=6, b=5); Z(f'~{c-20},60 {c+20},60 {c+24},120 {c-24},120', 1.4, 9); [sv(f'~{c+k*38},-3 {c+k*42},131', 3) for k in (1, -1)]; sv(f'{c-42},131 {c+42},131', 3.4); [sv(f'~{c+k*38},{y} {c+k*30},{y+4} {c+k*32},{y+12}! {c+k*37},{y+9}', 1.8) for k in (1, -1) for y in range(56, 126, 16)]; [sv(f'~{c+x-6},128 {c+x-4},120 {c+x},124 {c+x+4},120 {c+x+6},128', 1.8) for x in (-24, -9, 9, 24)]
        X('skirt', 130, 134, D(RD, 0.5), t=5, b=2)
    with boots(off=0.02): X('boot', 60, 157, BK, t=2); P('~-40,116! 0,104 40,116! 34,134! -34,134!', D(RD, 0.8), t=4, b=4); sv('~-42,117 0,105 42,117', 3); sv('~-36,134 0,128 36,134', 2.4); toe(RD, 138, 4); X('boot', 151, 157, D(RD, 0.5), t=4, b=2)
    CP = 'cloth:5c1410'
    def paint():
        g = np.random.default_rng(4)
        for x in range(-44, 47, 8): I(f'~{x*.8:.1f},2 {x*.9+1:.1f},40 {x},74', 3.2, D(CP, 0.5)); I(f'~{(x+3.6)*.8:.1f},2 {(x+3.6)*.9+1:.1f},40 {x+3.6},72', 1.1, D(CP, 1.6))
        [(I(f'~{s*47.6},0 {s*47.6},66', 5, BK), I(f'~{s*46},0 {s*46},66', 1.1, SV), I(f'~{s*49.2},0 {s*49.2},66', 1.1, SV)) for s in (1, -1)]; Z('~-50,54 50,54 50,82 -50,82', 0.6, 8)
    torn = ' '.join(f'{x},{y}!' for x, y in ((50, 66), (45, 72), (44, 63), (40, 77), (35, 70), (32, 81), (27, 73), (24, 82), (17, 74), (13, 83), (7, 76), (2, 83), (-4, 74), (-9, 82), (-14, 75), (-20, 81), (-25, 70), (-30, 80), (-36, 72), (-40, 78), (-45, 62), (-50, 68)))
    cloak(CP, paint, top=0.24, foot=0.38, y0=1.18, y1=0.30, z0=-0.31, z1=-0.52, folds=(), edge_=f'~-50,0! 50,0! {torn}')

# ── Pathaleon the Calculator: red plates in grey steel, mauve and red silk, blush-pink stones ─────────────────────────────────────────────────
with suit('cloth917', 'mage'):
    MV, DM, RD, GY, PK, GS, BL2 = 'cloth:644c68', 'cloth:363040', 'cloth:740c14', 'steel:5c5e64', 'silver:b49a9e', 'steel:84868c', 'cloth:3c3c4c'; SK = 'flesh:c8a488'
    gy = lambda q, w=3, t=I: (t(q, w + 2, 'black:1c1a22'), t(q, w, GY), t(q, w * 0.35, D(GY, 1.7))); g2 = lambda q, w=3: gy(q, w, I2)
    def pink(q, t=8, f=P): f(q, PK, t=t, b=5)
    with chest():   # mauve silk, a pale winged crest with a red stone on the breast, grey cords curving to the waist, red at the sides, waves of red and a grey lozenge over the belly
        X('torso', -4, 126, MV, t=2); [S2(q, w, 0.45, 0.4) for q, w in (('~40,6 60,12 90,8', 8), ('~50,46 66,52 90,46', 8), ('~196,20 160,30 130,22', 9), ('~194,50 160,58 124,48', 9), ('~196,86 160,92 130,84', 9), ('~14,64 30,68 50,62', 6))]
        P2('~44,-4! 90,-4! 92,14! 66,16 50,8!', RD, t=5, b=5); g2('~42,-3 50,9 66,17 92,15', 2.4); P2('~46,80! 60,70 98,60! 98,124! 40,124!', RD, t=4, b=5); [S2(q, 8, 0.45, 0.4) for q in ('~60,82 74,94 78,112', '~84,74 90,92 88,112')]; g2('~98,59 62,69 46,82 38,124', 3.4); P2('~200,-4! 172,-4! 178,40 172,80 176,124! 200,124!', D(RD, 0.8), t=4, b=5); g2('~172,-3 178,40 172,80 176,124', 3)
        P('~0,46! 12,44 30,48! 44,42 48,28! 42,18 26,16! 12,22 0,20! -12,22 -26,16! -42,18 -48,28! -44,42 -30,48! -12,44', 'silver:a89098', t=7, b=6, dome=True); [S2(q, 5, 0.5, 0.6) for q in ('~10,26 22,32 28,44', '~20,20 32,28 38,42', '~30,18 42,26 46,34')]; I2('~2,20 12,22 26,16 42,18 48,28 44,42 30,48 12,44 2,46', 1.8, D(DM, 0.7)); P('~-9,18! 9,18! 5,40 0,52! -5,40', 'silver:dccccc', t=10, b=4); P('~-4.5,22! 0,19 4.5,22! 3,34 0,43! -3,34', 'gem:e01c20', t=12, b=3)
        for y, d in ((70, 0), (90, 2)): q = f'~-46,{y-6} -30,{y+2} -16,{y-2} 0,{y+9+d}! 16,{y-2} 30,{y+2} 46,{y-6}'; I(q, 7.4, 'black:2c1420'); I(q, 5, RD); I(q, 1, D(RD, 1.7))
        P('0,66 11,76 0,87 -11,76', GY, t=9, b=3); P('0,70 6,76 0,82 -6,76', D(GY, 1.4), t=11, b=2); P('~-15,102! 0,96 15,102! 19,124! -19,124!', GS, t=7, b=4); Z('~-6,104 6,104 7,122 -7,122', 1.35, 3); I('~-15,102 0,96 15,102', 1.6, D(GS, 1.5))
    with collar(lean=0.06, root=8): P('~-200,-9! -30,-8! 0,14! 30,-8! 200,-9! 200,12! -200,12!', MV, t=4, b=3); gy('~-200,-7 -30,-6 0,14 30,-6 200,-7', 3); [S(f'~{x},-4 {x+6},8', 3) for x in range(-180, 190, 30)]
    with sleeves(): X('arm', -4, 56, RD, t=2); Z('~16,10 58,10 56,40 18,40', 1.4, 8); [S(q, 8, 0.45, 0.5) for q in ('~4,20 37,28 70,20', '~-62,24 -36,32 -8,24', '~8,38 30,42 62,36', '~-50,40 -30,46 -12,42')]
    with bracers(off=0.03, flare=[(46, 0.058), (50, 0.062), (60, 0.050), (66, 0.028), (84, 0.022), (100, 0.030), (111, 0.034), (113, 0.004)], y=46):   # a puff of red in a grey band at the elbow, the forearm wound round in mauve and blush
        X('fore', 44, 113, MV, t=3, b=3); X('fore', 44, 64, RD, t=6, b=6); [S(q, 7, 0.45, 0.5) for q in ('~-66,54 -40,60 -14,54', '~4,56 37,61 70,55')]; P('-73,45 73,45 73,51 -73,51', GY, t=8, b=4); I('-73,46.4 73,46.4', 1, D(GY, 1.7))
        [P(f'~-73,{y}! -20,{y+3} 20,{y-3} 73,{y}! 73,{y+7}! 20,{y+5} -20,{y+10} -73,{y+7}!', m, t=5 + i % 2, b=5) for i, (y, m) in enumerate(((65, BL2), (73, MV), (81, 'cloth:b48c98'), (89, 'cloth:8c7488'), (97, BL2)))]; O(37, 86, 11, PK, ry=7, t=7); [S(f'~-73,{y} -20,{y+3} 20,{y-3} 73,{y}', 3, 0.5, 0.4) for y in (72, 80, 88, 96)]; P('-73,105 73,105 73,113 -73,113', D(GY, 0.8), t=8, b=4)
    tippets(RD, SK, 98, 136)
    with belt(off=0.044): X('belt', 104, 136, BL2, t=4, b=4); [(P(f'-200,{y} 200,{y} 200,{y+7} -200,{y+7}', GY, t=6, b=5), I(f'-200,{y+1.6} 200,{y+1.6}', 1, D(GY, 1.6))) for y in (106, 126)]; I('-200,134.6 200,134.6', 1.2, 'gold:a88c48'); [S2(f'~{x},114 {x+10},120 {x+20},116', 5) for x in range(40, 190, 30)]; P('~-28,104! 28,104! 32,120 26,133! -26,133! -32,120', GY, t=9, b=5); pink('~-17,112! 17,112! 11,124! -11,124!', 11); I('~-13,114 12,114', 1.4, 'silver:fff4f4')
    with robe(off=0.02, wide=0.085, fold=0.03):   # mauve over red: an apron before, corded in grey, a long blush stone in it; blush ovals at the hips, a crescent of blush at the hem before and behind, dark swirls round the foot
        X('skirt', -4, 134, RD, t=2); [S2(q, 11, 0.5, 0.5) for q in ('~50,60 56,84 50,110', '~120,60 128,84 122,108', '~156,20 160,60 152,100')]; P2('~36,-4! 170,-4! 160,40 140,68 100,76 70,60 50,72 44,40!', DM, t=5, b=7); [(I2(q, 6.4, D(DM, 0.5)), I2(q, 4, 'cloth:54546c'), I2(q, 1.2, 'cloth:7c7c94')) for q in ('~48,14 70,8 92,20 84,38 66,44', '~52,56 66,44 86,54 108,70', '~150,4 142,24 150,44 136,62', '~60,0 80,-2 104,12')]
        P2('~102,16! 122,12 138,30 136,54 120,66! 104,46', MV, t=6, b=4); P2('~107,20 122,16 133,32 131,50 119,60 108,44', PK, t=8, b=5); [S2(q, 4, 0.4, 0.4) for q in ('~112,26 122,34 122,50', '~122,22 130,36 126,50')]
        P2('~38,84! 70,80 104,90 140,82 168,88! 168,96! 140,92 104,100 70,90 38,94!', DM, t=5, b=4); P2('~0,134! 0,120! 44,118 52,96! 62,114 78,120 84,100! 96,116 112,120 124,98! 134,114 150,120 158,96! 168,116 204,122! 204,134!', DM, t=6, b=5); [I2(q, 2, 'cloth:62627a') for q in ('~48,122 52,106', '~80,124 84,108', '~120,122 124,106', '~154,122 158,104', '~20,129 90,127 180,129')]
        P('~-34,-4! 34,-4! 40,40 42,74! 32,90 -32,90 -42,74! -40,40', RD, t=8, b=5); [S(q, 8, 0.45, 0.5) for q in ('~-30,40 -26,64 -30,80', '~30,40 26,64 30,80')]; gy('~-34,-3 -40,40 -42,74 -32,89 32,89 42,74 40,40 34,-3', 5.4); P('~-24,-4! 24,-4! 24,44 12,62 0,74! -12,62 -24,44', MV, t=9, b=5); [(I(f'~{s*24},0 {s*24},44 {s*12},62 0,74', 1.6, D(DM, 0.7)), I(f'~{s*30},62 {s*18},70 {s*8},80', 2.4, D(RD, 0.5))) for s in (1, -1)]
        P('~0,-2! 9,14! 12,46! 0,66! -12,46! -9,14!', D(PK, 0.6), t=10, b=2); pink('~0,1! 7.6,15! 10,45! 0,62! -10,45! -7.6,15!', 12); I('~0,4 1,30 -1,46 0,60', 1.4, 'silver:fff6f4'); [I(q, 1.2, D(PK, 0.7)) for q in ('9.6,45 0,48', '-9.6,45 0,48', '~5,18 5,34 6,42', '~-5,18 -4,34 -6,42')]; Z('~2,8 7,16 8,42 2,46', 0.82, 2)
        for c in (0, 200, -200): P(f'~{c-52},100! {c-30},93 {c+30},93 {c+52},100! {c+40},122 {c},131 {c-40},122', D(MV, 0.75), t=8, b=5); q = f'~{c-38},103! {c-20},99! {c+20},99! {c+38},103! {c+26},117 {c},122 {c-26},117'; P(q, D(PK, 0.55), t=9, b=2); pink(f'~{c-35},104! {c-19},100.6! {c+19},100.6! {c+35},104! {c+24},115.6 {c},120 {c-24},115.6', 11); I(f'{c-18},102.4 {c+18},102.4', 1.2, 'silver:fff4f2'); [I(f'{c+s*19},101 {c+s*15},117', 1, D(PK, 0.75)) for s in (1, -1)]
        X('skirt', 130, 134, D(DM, 0.7), t=5, b=2)
    foot = lambda: foot_('leather:741014', 60)
    with boots(off=0.02): foot(); [I(f'~-44,{y} 0,{y-6} 44,{y}', 1.8, D(RD, 0.5)) for y in (106, 118)]
    # his shoulders: a great red plate standing up by the neck, broad steel round it with teeth turned in; a mauve one let in over it with a lit red stone
    def steel(q, w): I(q, w + 3, 'black:16161c'); I(q, w, GY); I(q, w * 0.3, D(GY, 1.55))
    with form(ar(0.15, 1.50, 1.00, 0.27, sq=0.75, n=9), ar(0.36, 1.45, 0.98, 0.35, sq=0.8, n=9), ar(0.60, 1.30, 0.97, 0.35, sq=0.85, n=9), ar(0.86, 1.10, 0.95, 0.24, sq=0.9, n=9), thick=0.035, step=(9, 12), hard=True, **SHO):
        P('~-50,-3! 50,-3! 50,64! 30,70! 0,83! -30,70! -50,64!', RD, t=5, b=7); [S(q, 10, 0.45, 0.5) for q in ('~-34,16 -30,36 -36,54', '~34,16 30,36 36,54', '~-14,10 0,18 14,10')]; Z('~-22,12 22,12 24,34 -24,34', 1.35, 8); scr(-44, 10, 44, 60, RD, 24, 3)
        steel('-50,1.5 50,1.5', 9); steel('-50,60 -30,66 0,78 30,66 50,60', 12); [steel(q, 7) for q in two('47,0 47,62')]; [P(f'~{x-4.5},{y}! {x+4.5},{y}! {x+d},{y-13}!', GY, t=9, b=3) for x, y, d in ((-34, 61, 2), (-13, 68, 1), (13, 68, -1), (34, 61, -2))]; [P(f'~{x-4},6! {x+4},6! {x},16!', GY, t=9, b=3) for x in (-28, 0, 28)]; [O(x, y, 1.3, D(GY, 1.7), t=11) for x, y in ((-42, 62), (-22, 69), (0, 77), (22, 69), (42, 62), (-40, 2), (-14, 2), (14, 2), (40, 2))]
    MS = 'steel:584652'
    with form(ar(0.38, 1.60, 1.16, 0.19, sq=0.85, n=7), ar(0.52, 1.52, 1.13, 0.25, sq=0.85, n=7), ar(0.70, 1.40, 1.13, 0.24, sq=0.9, n=7), ar(0.88, 1.24, 1.12, 0.14, sq=0.95, n=7), thick=0.03, step=(9, 10), hard=True, **SHO):
        P('~-50,-3! 50,-3! 50,60! 26,68! 0,83! -26,68! -50,60!', MS, t=5, b=6); [(I(f'~-46,{y} 0,{y+5} 46,{y}', 1.8, D(MS, 0.5)), [I(f'~{x-5},{y} {x},{y+6} {x+5},{y}', 1.3, D(MS, 1.5)) for x in range(-40, 41, 10)]) for y in (8, 18, 28)]; [(I(q, 9, 'black:1c141c'), I(q, 6.4, MS), I(q, 1.8, D(MS, 1.7))) for q in ('-50,57 -26,65 0,79 26,65 50,57', '-50,1 50,1')]; P('~-18,32! 18,32! 23,50 0,68! -23,50', D(MS, 0.6), t=9, b=4); P('~-14,35! 14,35! 18,50 0,64! -18,50', 'black:1c1014', t=8, b=2)
    GB = 'steel:7c7e84'; K = dict(slot='shoulders', on='pad'); horn('0.17,1.44,0.0 0.175,1.56,0.0 0.17,1.74,0.0', [0.065, 0.045, 0.002], GB, sides=6, rings=4, **K); horn('0.41,1.56,0 0.42,1.67,0 0.41,1.79,0', [0.05, 0.03, 0.002], GB, sides=6, rings=4, **K); horn('0.80,1.09,0 0.95,1.06,0 1.12,1.11,0', [0.055, 0.038, 0.002], GB, sides=6, rings=4, **K); horn('0.85,1.23,0 0.94,1.22,0 1.04,1.27,0', [0.035, 0.025, 0.002], GB, sides=6, rings=3, **K)
    horn('0.60,1.44,0 0.70,1.43,0 0.75,1.425,0 0.82,1.415,0', [0.10, 0.115, 0.10, 0.002], 'glow:ff5040', sides=4, rings=5, flat=1.0, **K); horn('0.75,1.425,0 0.80,1.417,0 0.835,1.413,0', [0.045, 0.036, 0.002], 'glow:ffb8a0', sides=4, rings=3, **K); halo('0.76,1.43,0', 0.24, 'ff5040', alpha=0.5, **K)
    def paint():   # red, creased from the neck; the yoke two wings of silver scales round a dark red knot; lace of grey and violet down the sides, a pointed hem with silver drops
        CR = 'cloth:820e14'; [S(q, 6, 0.4, 0.5) for q in ('~-22,30 0,38 22,30', '~-20,36 0,46 20,36', '~-26,44 -14,60 -16,72', '~26,44 14,60 16,72', '~0,50 2,72')]
        P('~-46,0! 46,0! 40,16 28,28 10,27 0,33! -10,27 -28,28 -40,16', 'cloth:4c2830', t=5, b=4)
        for y in range(3, 26, 4):
            for x in range(6, 42, 5): v = x + (y % 8 > 3) * 2.5; (v < 45 - y * 0.75 and v > 6 + (y > 16) * 2) and [P(f'~{s*v-2.8},{y-1}! {s*v+2.8},{y-1}! {s*v+2.2},{y+2.6} {s*v},{y+4.4} {s*v-2.2},{y+2.6}', D('silver:7c7684', 0.75 + 0.35 * ((x + y) % 3) / 2), t=7, b=2, dome=True) for s in (1, -1)]
        P('~-7,2! 7,2! 5,8 12,12! 6,16 4,28 0,34! -4,28 -6,16 -12,12! -5,8', 'cloth:8c1c24', t=9, b=4, dome=True); I('~-4,5 0,12 4,5', 1.4, 'cloth:d04c4c'); I('0,12 0,28', 1.2, 'cloth:3c0c10'); I('~-46,1 -40,16 -28,28 -10,27 0,33 10,27 28,28 40,16 46,1', 1.4, 'cloth:b83c40')
        for s in (1, -1): P(f'~{s*50},4! {s*41},8! {s*42.5},80! {s*50},80!', 'cloth:40384c', t=5, b=2); I(f'~{s*41.4},8 {s*42.6},72', 1.2, 'silver:807c8c'); I(f'~{s*49.4},4 {s*49.4},80', 1.0, 'silver:807c8c'); [(I(f'~{s*46},{y-4} {s*48.6},{y} {s*46},{y+4} {s*43.4},{y} {s*46},{y-4}', 0.9, 'silver:807c8c'), O(s * 46, y, 1.0, 'silver:d8d4dc', ry=1.9, t=7)) for y in range(14, 72, 9)]
        P('~-50,68! -30,70 -10,69 10,69 30,70 50,68! 50,82! -50,82!', 'cloth:94283a', t=6, b=2); [I(f'~{x-4.5},70 {x},66.6 {x+4.5},70', 1.3, 'cloth:e07078') for x in range(-36, 40, 9)]; [P(f'~{x},70.4! {x+2},74 {x},78.4! {x-2},74', 'silver:b8b4c0', t=9, b=2) for x in range(-40, 44, 8)]
    cloak('cloth:820e14', paint, foot=0.38, y1=0.17, folds=((-28, 2), (-14, -2), (4, 2), (18, -2), (32, 2)), edge_='~-50,0! 50,0! 50,80! ' + ' '.join(f'{x},{y}!' for x, y in zip(range(43, -44, -7), [77, 80] * 7)) + ' -50,80!')

# ── Dar'Khan Drathir: a magister's dull violet under a shoulder cape edged in white, a fall of pleated linen down his breast ────────────────────────
with suit('cloth918', 'mage'):
    VI, DV, WH, OL, GO, UN = 'cloth:463e50', 'cloth:2c2630', 'cloth:ccccd2', 'leather:444234', 'gold:8c7040', 'cloth:42444e'
    wt = lambda q, w=3.4, t=I: (t(q, w + 1.8, 'black:1c1a1e'), t(q, w, WH), t(q, w * 0.35, 'cloth:f4f2f0')); w2 = lambda q, w=3.4: wt(q, w, I2); gl_ = lambda q, w=1.8: (I2(q, w + 1.6, D(OL, 0.4)), I2(q, w, GO), I2(q, w * 0.4, D(GO, 1.7)))
    def pleats(q, L, t=7):   # (a strip of linen, its pleats)
        P(q, WH, t=t, b=3); [I(l, 1.2, D(WH, 0.55)) for l in L]
    with chest():   # violet, a band of olive hide round it under the breast, cut in points and piped in gold
        X('torso', -4, 126, VI, t=2); [S2(q, w, 0.45, 0.4) for q, w in (('~30,100 50,106 80,100', 8), ('~196,98 160,104 126,98', 8), ('~24,114 60,118 96,112', 7), ('~190,114 150,118 120,112', 7))]
        P2('~6,46! 60,48 100,44! 200,44! 200,72! 176,80 140,94! 104,80 70,84 44,96! 24,86 8,92!', OL, t=5, b=5); [S2(q, 9, 0.5, 0.45) for q in ('~20,62 44,70 70,62', '~80,58 92,68 104,60', '~130,62 154,70 186,60')]; scr(-96, 48, 96, 84, OL, 34, 3); gl_('~8,92 24,86 44,96 70,84 104,80 140,94 176,80 200,71', 2.2); [gl_(q) for q in ('~10,52 26,56 44,50', '~10,62 24,66 34,60', '~16,104 22,98 34,106 30,120')]
        P('~-9,16! 9,16! 8,60 9,126! -9,126! -8,60', D(WH, 0.9), t=8, b=4); [I(f'~{x},18 {x*.9},60 {x},124', 1.4, D(WH, 0.5)) for x in (-5, -1.6, 1.8, 5.2)]; [I(f'~{x},18 {x*.9},60 {x},124', 0.8, 'cloth:f8f6f4') for x in (-3.2, 0.2, 3.6)]; [(P(f'~-8,{y}! 8,{y}! 6,{y+7} -6,{y+7}', 'silver:a8a6a4', t=10, b=3), I(f'-6,{y+1.6} 6,{y+1.6}', 1, 'silver:f0eeec')) for y in (52, 72)]
        P2('~200,110! 184,118! 200,120!', WH, t=6, b=2)
    with gown(off=0.014, flare=[(0, 0.004), (60, 0.012), (100, 0.016), (111, 0.018)]):   # violet to the wrist, olive under the cape's edge with a gold line, a white cuff
        X('gown', -4, 115, VI, t=2); [S(q, w, 0.45, 0.45) for q, w in (('~2,56 30,64 70,56', 8), ('~-68,60 -40,68 -10,60', 8), ('~10,72 37,78 66,72', 7), ('~-60,78 -36,84 -8,78', 7), ('~4,88 30,92 60,86', 6), ('~-50,92 -30,96 -10,92', 6))]; Z('~20,50 54,50 52,84 22,84', 1.25, 8); X('gown', 22, 43, OL, t=4, b=4); [S(f'~{x},26 {x+4},38', 5, 0.5, 0.4) for x in range(-60, 70, 16)]; [I(q, w, m) for w, m in ((4, D(OL, 0.4)), (2.2, GO), (0.8, D(GO, 1.7))) for q in ('~-73,42 -36,45 0,42 37,46 73,42',)]
        P('-73,101 73,101 73,115 -73,115', WH, t=6, b=5); I('-73,102 73,102', 1.6, D(WH, 0.5)); I('-73,112 73,112', 1, D(WH, 0.6)); [S(f'~{x},104 {x+1},111', 3, 0.35, 0.3) for x in range(-66, 70, 14)]
    # the shoulder cape: over each shoulder and the back, its white edge doubled, a dark fold between; from the collar before, a fan of pleated linen
    with form(ar(0.02, 1.27, 1.12, 0.19, 0.03, sq=0.9), ar(0.16, 1.275, 1.04, 0.235, sq=0.7), ar(0.29, 1.235, 0.93, 0.235, sq=0.6), ar(0.375, 1.10, 0.86, 0.19, sq=0.6), slot='chest', on='pad', thick=0.012, step=(8, 9)):
        P('~-50,-3! 50,-3! 50,83! -50,83!', VI, t=3, b=3); [S(q, 9, 0.4, 0.5) for q in ('~-30,8 -34,36 -28,62', '~30,8 34,36 28,62', '~-8,10 -4,34 -8,56', '~12,10 14,36 10,58')]; Z('~-24,16 24,16 24,44 -24,44', 1.25, 10); P('~-50,62! -30,66 0,60 30,66 50,62! 50,83! -50,83!', D(VI, 0.45), t=4, b=2); wt('~-50,63 -30,67 0,61 30,67 50,63', 6); wt('~-50,78 -26,74 0,80 26,74 50,78', 6)
    with form('0.27,1.25,-0.15 0.16,1.275,-0.19 0.0,1.255,-0.22 -0.16,1.275,-0.19 -0.27,1.25,-0.15', '0.32,1.09,-0.23 0.18,1.10,-0.27 0.0,1.10,-0.285 -0.18,1.10,-0.27 -0.32,1.09,-0.23', '0.33,0.93,-0.22 0.19,0.90,-0.28 0.0,0.88,-0.295 -0.19,0.90,-0.28 -0.33,0.93,-0.22', thick=0.012, step=(9, 10), **CHE):
        P('~-50,-3! 50,-3! 50,74! 24,80 0,83 -24,80 -50,74!', VI, t=3, b=3); [S(q, 9, 0.45, 0.5) for q in ('~-30,10 -26,40 -32,66', '~30,10 26,40 32,66', '~-8,24 -4,46 -8,68', '~12,24 10,46 12,68')]; P('~-40,-3! 40,-3! 0,44!', D(VI, 0.55), t=4, b=2); wt('~-42,-3 0,45 42,-3', 5); wt('~-50,70 -24,76 0,79 24,76 50,70', 7)
    with form('0.04,1.23,0.25 0.10,1.27,0.23 0.17,1.29,0.17 0.23,1.28,0.10', '0.045,1.12,0.285 0.13,1.13,0.285 0.23,1.13,0.26 0.32,1.14,0.20', '0.05,1.00,0.30 0.14,0.97,0.30 0.26,0.95,0.27 0.36,0.99,0.20', slot='chest', on='chest', thick=0.012, step=(8, 8)):
        P('~-50,-3! 50,-3! 50,70! 34,74 20,82! 6,70 -6,74! -20,60 -30,64! -40,50 -50,50!', VI, t=3, b=3)
        for a, b, y in ((-44, -40, 52), (-30, -26, 64), (-14, -8, 74), (4, 14, 82)): P(f'~{a-5},-3! {a+4},-3! {b+7},{y-10}! {b},{y}! {b-7},{y-8}!', WH, t=6, b=3); I(f'~{a-1},0 {b-3},{y-8}', 1.5, D(WH, 0.5)); I(f'~{a+2},0 {b+3},{y-9}', 1.2, D(WH, 0.55)); I(f'~{a+.4},0 {b},{y-6}', 0.8, 'cloth:f8f6f4')
        wt('~10,78 22,80 34,72 50,68', 6.4); S('~30,10 34,36 36,60', 8, 0.45, 0.45)
    with collar(lean=0.06, root=8): P('~-200,-9! -26,-6! 0,16! 26,-6! 200,-9! 200,12! -200,12!', D(VI, 0.8), t=4, b=3); wt('~-200,-7 -26,-5 0,15 26,-5 200,-7', 3)
    with belt(off=0.042):   # white, a row of long buckles through it before; behind, plain, notched
        X('belt', 104, 135, 'cloth:b4b2b0', t=4, b=4); I('-200,126 200,126', 4, 'black:1c1a1e'); [I(f'-200,{y} 200,{y}', 1.8, D(WH, k)) for y, k in ((105.4, 1.2), (109.4, 0.6), (122.6, 0.6), (130, 1.2), (134, 0.55))]
        for x in (-60, -38, -16, 16, 38, 60): P(f'~{x-8},106! {x+8},106! {x+8},131! {x-8},131!', 'silver:c0bebc', t=8, b=3); F(f'{x-4.6},110 {x+4.6},110 {x+4.6},127 {x-4.6},127', 'black:2c2a30'); P(f'{x-1.6},109 {x+1.6},109 {x+1.6},129 {x-1.6},129', 'silver:e0dedc', t=9, b=2)
        P('~-7,104! 7,104! 8,133! -8,133!', 'silver:d0cecc', t=10, b=3); F('-3.6,110 3.6,110 3.6,127 -3.6,127', 'black:2c2a30'); [P2(f'~{x-3},124! {x+3},124! {x+3},118 {x-3},118', 'black:201e24', t=6, b=1) for x in (110, 140, 170)]
    with robe(off=0.02, wide=0.08, fold=0.03):   # over pleated slate, a violet overskirt open before and behind, doubled white cord down its edges to points; white bands round the hem
        X('skirt', -4, 134, UN, t=2); g = np.random.default_rng(6)
        for x in range(-196, 200, 12): I(f'~{x},10 {x+g.uniform(-2,2):.0f},60 {x+g.uniform(-3,3):.0f},102', 5, D(UN, 0.6)); I(f'~{x+6},10 {x+6+g.uniform(-2,2):.0f},60 {x+6},102', 2, D(UN, g.choice([1.12, 1.22, 1.4])))
        P2('~6,-4! 194,-4! 182,14 164,40 146,64! 100,68 74,78! 42,64! 26,60 16,30', VI, t=7, b=4); [S2(q, 10, 0.45, 0.5) for q in ('~50,0 60,30 64,60', '~90,0 92,30 90,60', '~130,0 126,30 122,56', '~30,6 38,30 44,50')]
        P2('~10,8! 16,8 30,52! 22,58!', D(VI, 0.4), t=8, b=2); [w2(q, w) for q, w in (('~5,-3 10,26 18,58', 5), ('~18,58 30,56 26,46 14,10', 4.4), ('~10,-3 26,28 48,58 72,76', 6), ('~72,76 100,67 146,63', 6), ('~72,70 100,61 142,58', 2.4), ('~196,-3 180,18 162,42 144,65', 6), ('~28,60 46,68 72,77', 4))]; P2('~66,-4! 92,-4! 88,6 80,12! 70,6', WH, t=8, b=3); [I2(q, 1.2, D(WH, 0.5)) for q in ('~70,-2 78,6 88,-2', '~74,-3 79,1 84,-3')]
        P('-200,101 200,101 200,134 -200,134', WH, t=6, b=4); [I(f'-200,{y} 200,{y}', w, m) for y, w, m in ((101.4, 2, 'black:1c1a1e'), (111, 4.4, 'black:141216'), (107.6, 1.4, D(WH, 0.6)), (114.6, 1.4, D(WH, 0.55)))]; [Z(f'~{x},116 {x+14},116 {x+14},133 {x},133', k, 6) for x, k in zip(range(-200, 200, 20), [0.72, 1.1, 0.8, 1.12] * 5)]; I('-200,132.6 200,132.6', 2, D(WH, 0.5))
    with boots(off=0.02): foot_('leather:6c2c18', 60); P('~-30,96! 0,92 30,96! 26,112! 0,106 -26,112!', WH, t=5, b=3)
