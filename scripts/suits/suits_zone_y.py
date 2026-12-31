# Icecrown Citadel's and the Frozen Halls' well-known people (scripts/zone-people/y.json), sheets 959 to 971, each after WoW's own model of them turned right round.
# The Light's Hammer captains and crusaders wear the classes' own sets of Tiers 8 and 10 in other colours, so theirs are those sets' sheets, dyed (`dyed`), with the Crusade's
# tabard and cloaks over them; the rest are drawn here.
import copy, colorsys, re
from contextlib import contextmanager
from bosshide import *
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat
import tailor as _t
import suits_set_deathknight, suits_set_paladin, suits_set_priest_c, suits_set_rogue_c
import suits_zone_i as orc
from suits_zone_b import gent, lit_
from suits_set_hunter_a import mane, nap
from suits_zone_f import cape, hang, bk, el, el2, ar, sp, skin, LONG, FULL
c_ = lambda h: 'flesh:' + h   # (smooth cloth)
G.STUFF.setdefault('satin', (0xe0dcd4, 'flesh'))
HAIRED = ((1.37, 0.17, -0.31), (1.22, 0.25, -0.39), (0.92, 0.28, -0.40), (0.57, 0.33, -0.42), (0.22, 0.39, -0.46))   # (a cloak that stands out over long hair or a stoop)

# ── A set's sheet in other colours ─────────────────────────────────────────────────────────────────────────────────────────
HEX = re.compile(r'^(?:([a-z]+):)?([0-9a-f]{6})$')
def dye(m, f, slot):
    """One stuff, in the colour f gives it. f(its hue 0-360, saturation, brightness, its kind ('' if it's light), slot) -> (hue, saturation, brightness), or None to leave it."""
    q = HEX.match(m)
    if not q and m not in G.STUFF: return m
    a, h = q.groups() if q else (m, '%06x' % G.STUFF[m][0]); r = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; H, s, v = colorsys.rgb_to_hsv(*r); n = f(H * 360, s, v, a or '', slot)
    if n is None: return m
    r = colorsys.hsv_to_rgb((n[0] % 360) / 360, min(1, max(0, n[1])), min(1, max(0, n[2]))); return (a + ':' if a else '') + ''.join(f'{round(c * 255):02x}' for c in r)
def dyed(src, name, f, drop=(), k=1.0, at=(0.17, 1.2, 0.0), coarse=None):
    """The set `src` as the suit `name`: its colours by f, without the slots in `drop`, its shoulders k as large about `at`."""
    s = _t.SUITS[src]; n = _t.SUITS[name] = _t.Suit(name, s.body); n.tall, n.forms = s.tall, getattr(s, 'forms', 0); sc = lambda q: tuple(a + (b - a) * k for a, b in zip(at, q))
    def go(o, slot): return dye(o, f, slot) if isinstance(o, str) else {a: (b if a in ('kind', 'way', 'slot', 'on', 'light') else go(b, slot)) for a, b in o.items()} if isinstance(o, dict) else type(o)(go(b, slot) for b in o) if isinstance(o, (list, tuple)) else o
    for p in s.pieces:
        d = isinstance(p, dict); slot = p['slot'] if d else p.slot
        if slot in drop: continue
        p = go(copy.deepcopy(p), slot) if d else copy.copy(p)
        if not d:
            p.k = {**p.k, **({'step': tuple(max(a, b) for a, b in zip(p.k.get('step') or (0, 0), coarse))} if coarse and p.where.startswith('form') else {})}; p.arm = copy.deepcopy(p.arm); p.arm.piece = p; p.arm.parts = go(p.arm.parts, slot)
            if p.where.startswith('form'): w = p.where.split(':')[0] + ':' + name; _t.SHEET[w] = _t.SHEET[p.where]; p.where = w
        if k != 1 and slot == 'shoulders':
            if not d and hasattr(p, 'rows'): p.rows = [[sc(q) for q in r] for r in p.rows]
            if d and 'horn' in p: p['horn'] = [sc(q) for q in p['horn']]; p['r'] = [r * k for r in p['r']] if isinstance(p['r'], (list, tuple)) else p['r'] * k
            if d and p.get('light'): p.update({a: (np.array(sc(p[a])) if a in ('a', 'b') else p[a] * k) for a in ('a', 'b', 'r', 'h', 'w') if a in p})
        n.pieces.append(p)
@contextmanager
def more(name):
    """Go on with a suit."""
    was = _t.NOW[0]; _t.NOW[0] = _t.SUITS[name]; yield; _t.NOW[0] = was
@contextmanager
def over(name, slot, where):
    """Paint on over a piece a suit has."""
    p = [p for p in _t.SUITS[name].pieces if not isinstance(p, dict) and p.slot == slot and p.where == where][-1]; was = _t.NOW[0], G.ME[0]; _t.NOW[0], G.ME[0] = _t.SUITS[name], p.arm; G.SYM[0] = 0; yield; _t.NOW[0], G.ME[0] = was
def NAP(body):
    """What hangs from a helm or hood over the back of the neck."""
    with form(nap(2.06, 0.33, 0.38, 112, n=9), nap(1.84, 0.42, 0.485, 110, n=9), nap(1.58, 0.43, 0.50, 108, n=9), nap(1.34, 0.40, 0.45, 106, n=9), slot='head', on='head', both=False, thick=0.02, step=(12, 12)): body()

# ── The Argent Crusade's tabard, and the captains' cloak ───────────────────────────────────────────────────────────────────────
def crusade(C='satin:8c9cc8', DK='383a4c', gold='gold:d8963c', disc='e8b050', hollow=True):
    """Pale steel blue, a dark eight-pointed sun with a yellow disc (dark, ringed in yellow, behind), a dark band from it to the belt, gold round everything."""
    AD, YD = c_(DK), c_(disc)
    for x, f in ((0, lambda q: q), (200, bk)):
        P2(f('~0,-4! 76,-4! 76,26 68,54 64,90 66,126! 0,126!'), C, t=9, b=3); Z2(f('~14,10 54,6 54,28 18,34'), 1.18, 9); Z2(f('~40,60 62,60 60,120 40,120'), 0.85, 8); [S2(f(q), 8, 0.28, 0.35) for q in ('~40,84 48,100 42,120', '~30,12 44,30 40,44', '~26,100 34,112 30,124', '~14,6 22,20 20,32')]
        P2(f('~56,-4! 68,-4! 66,26 58,52 54,88 56,126! 44,126! 42,88 47,52 54,26!'), AD, t=9.4, b=2); [el2(f(q), 3, gold) for q in ('~69,-4 67,26 59,52 55,88 57,126', '~43,126 41,88 46,52 53,26 55,-4')]
        P2(f('~0,80! 10,80! 12,126! 0,126!'), AD, t=9.6, b=2); el2(f('~11,82 13,126'), 2, gold); o = '~0,14! 7,34 9,38! 26,29! 24,43 22,46! 52,58! 22,66 24,70! 28,88! 13,80 9,78! 5,90 0,94!'; P2(f(o), AD, t=11, b=2.4); el2(f(o[:-7]), 2, gold)
        for s in ((0,) if not x else (200, -200)):
            O(s, 57, 21, D(gold, 0.8), ry=19.4); O(s, 57, 18.4, AD if x and hollow else YD, ry=16.8)
            if not (x and hollow): Z(f'~{s-10},45 {s+8},45 {s+6},55 {s-9},56', 1.16, 4); [S(f'~{s+a},{57+b} {s+a+c},{57+b+3} {s+a+c*2},{57+b}', 3, 0.22, 0.2) for a, b, c in ((-12, 2, 5), (0, 8, 5), (2, -5, 4))]
        P2(f('~0,14! 16,10 30,-4! 42,-4! 32,10 16,19 0,22!'), AD, t=11, b=2); el2(f('~0,22 16,19 32,10 42,-4'), 2.8, gold); el2(f('~0,13 14,9 28,-4'), 2, gold)
def crusends(C='satin:8c9cc8', DK='383a4c', gold='gold:d8963c', y0=74, y1=66, w=34):
    """Its two ends, hanging free: the dark band runs to a point, two dark stripes edged in gold, a dark hem with little marks over it."""
    AD = c_(DK)
    with robe(wide=0.05, fold=0.0, off=0.03, thick=0.012):
        for f, y in ((lambda q: q, y0), (bk, y1)):
            P2(f(f'~0,-4! {w},-4! {w+4},{y-3}! 0,{y+3}!'), C, t=2, b=2); [S2(f(q), 8, 0.3, 0.35) for q in (f'~12,4 15,30 12,{y-14}',)]; P2(f('~0,-4! 9,-4! 7,24 0,56!'), AD, t=3, b=2); el2(f('~9,-4 7,24 0,57'), 1.9, gold)
            P2(f(f'~21,-4! 31,-4! 35,{y-4}! 25,{y-9}!'), AD, t=3, b=2); [el2(f(q), 2.5, gold) for q in (f'~32,-4 36,{y-4}', f'~20,-4 24,{y-12}')]; P2(f(f'~0,{y-9}! 36,{y-12}! 38,{y-3}! 0,{y+3}!'), AD, t=4, b=2); el2(f(f'~0,{y-10} 25,{y-12}'), 1.9, gold); [P2(f(q), AD, t=4, b=1) for q in (f'~12,{y-20}! 15,{y-26} 17,{y-18}!', f'~15,{y-15}! 19,{y-21} 20,{y-15}!')]
def tabarded(name, ends=True, **k):
    with over(name, 'chest', 'torso'): crusade(**k)
    if ends:
        with more(name): crusends(**{a: b for a, b in k.items() if a in ('C', 'DK', 'gold')})
def cloak(mid='b0d0d4', edge_='30484c', hem='6c5030', deep='121e20', yoke='6c8c8c'):
    """Worn silk, light down its middle and dark at its sides, a yoke at the neck, hide down each edge and a broad ragged hem of it with the silk's threads burnt black over it."""
    P(FULL, c_(edge_), t=4, b=2); P('~-24,4! 24,4! 30,44 26,62! -26,62! -30,44', c_(mid), t=4, b=16, to=c_(edge_), way='v', span=(0.25, 1.0)); Z('~-22,10 22,10 26,50 -26,50', 1.3, 12); hang(0.3, 0.4); [S(f'~{x},{y0} {x*1.03:.0f},{(y0+70)/2} {x*1.05:.0f},66', [2, 3.4, 4], 0.45, 0.5) for x, y0 in ((-32, 20), (-22, 8), (-13, 12), (-5, 8), (5, 14), (14, 8), (23, 10), (32, 18))]
    P('~-22,-3! 22,-3! 14,8 0,17! -14,8', c_(yoke), t=5, b=3); [S(q, 4, 0.5, 0.5) for q in ('~-18,-1 0,10 18,-1', '~-10,-2 0,4 10,-2')]; H = 'leather:' + hem
    for s in (1, -1): P(f'~{s*50.6},-3! {s*44},-3! {s*42.6},10 {s*44.6},24 {s*42.8},38 {s*44.4},52 {s*43},70! {s*50.6},70!', H, t=6, b=2); I(f'~{s*44},-3 {s*42.6},10 {s*44.6},24 {s*42.8},38 {s*44.4},52 {s*43},70', 1.1, D(H, 0.4)); [I(f'~{s*46},{y} {s*47.6},{y+3} {s*46.4},{y+6}', 1, D(H, 1.5)) for y in range(2, 68, 10)]
    P('~-51,67! -40,64 -28,67 -16,63 -4,66 8,63 20,67 32,64 42,66 51,67! 51,83! -51,83!', H, t=6, b=3, to=D(H, 0.6), way='v'); [S(f'~{x},71 {x+4},75 {x+9},71', 4, 0.45, 0.55) for x in range(-48, 44, 12)]; [I(f'~{x},{74+i%2*3} {x+3},{78+i%2*2} {x+6},{74+i%2*3}', 1.2, D(H, 0.45)) for i, x in enumerate(range(-46, 42, 9))]; [Z(f'~{x-3},70 {x+3},70 {x+3},80 {x-3},80', 1.4, 3) for x in (-34, -10, 14, 38)]
    g = np.random.default_rng(4); [P(f'{x},{60+g.uniform(-3, 1):.1f} {x+4.2},{60+g.uniform(-3, 1):.1f} {x+2.4+g.uniform(-1.4, 1.4):.1f},{67+g.uniform(0, 5):.1f}', c_(deep), t=6.4, b=1) for x in np.arange(-41, 38, 3.4)]; [O(x, y, 1.1, 'black:0a0c0c', ry=1.8) for x, y in ((-36, 54), (-31, 58), (-38, 48), (34, 55), (30, 59), (38, 50), (22, 58))]
def band(h, lo, hi): return lo <= h <= hi

# ── Alchemist Finklestein ────────────────────────────────────────────────────────────────────────────────────────────────────
def skullface(x, y, s, m='silver:c8ccc8'):
    P(f'~{x},{y-13*s} {x+11*s},{y-10*s} {x+12*s},{y-1*s} {x+7*s},{y+5*s}! {x+6*s},{y+13*s}! {x-6*s},{y+13*s}! {x-7*s},{y+5*s}! {x-12*s},{y-1*s} {x-11*s},{y-10*s}', m, t=11, b=3 * s, dome=True)
    for k in (1, -1): O(x + k * 5 * s, y - 1 * s, 3.2 * s, 'black:0c0c0e', ry=3 * s)
    P(f'{x},{y+2*s} {x+1.8*s},{y+6*s} {x-1.8*s},{y+6*s}', 'black:0c0c0e', t=12, b=0.6); [I(f'{x+a*s},{y+8*s} {x+a*s},{y+13*s}', 0.9 * s, 'black:1c1c1c') for a in (-3.6, -1.2, 1.2, 3.6)]
with suit('cloth959', 'mage'):   # the plague's brewer: a black and white Crusade tabard on slate rags, a black robe worked in grey-green, belt of iron links
    SL, BK, GN, PUR = c_('34383e'), c_('0a0e18'), c_('7c8c84'), c_('4c3068')
    with chest(): X('torso', -4, 126, SL, t=2); [S2(q, 8) for q in ('~84,30 100,56 92,90', '~96,20 108,50 100,80')]; crusade(C='satin:c4c0dc', DK='34303e', gold='satin:98949c', disc='f0c868')
    with collar(lean=0.02, root=6): P('~-200,-9! 0,-4 200,-9! 200,8! 0,12 -200,8!', c_('403c48'), t=4, b=3); I('~-200,-8 0,-3 200,-8', 1.8, 'satin:8c8890'); [S(q, 5) for q in ('~-60,-2 0,4 60,-2',)]
    with gown():   # (torn off above the bare elbow, violet lining showing)
        X('gown', -4, 42, SL, t=3, b=2); zig(43, 9, PUR, 9, -75, 75, 6, seed=2, t=2.6); zig(40, 9, SL, 9, -75, 75, 8, seed=7, t=3.4); [S(f'~{x},{y} {x+20},{y+4} {x+38},{y}', 8, 0.4, 0.4) for x, y in ((-60, 12), (-20, 22), (20, 8), (10, 30), (-50, 32), (30, 20))]; Z('~14,0 60,0 56,22 18,22', 1.3, 8); I('~-73,3 0,6 37,9 73,3', 1.6, 'satin:9c9ca0')
    with bracers(flare=[(74, 0.020), (90, 0.020), (106, 0.046), (113, 0.05)]):   # (sleeve ends, wide at the wrist)
        X('fore', 82, 114, BK, t=3, b=2, to=c_('0c0c10'), way='v'); zig(83, -11, c_('1c1a26'), 9, -75, 75, 6, seed=3, t=3); [S(f'~{x},84 {x+3},92 {x+1},98', 5, 0.5, 0.6) for x in range(-62, 70, 17)]; [el(f'-73,{y} 73,{y}', 1.8, GN) for y in (97, 111.5)]; X('fore', 99, 110, c_('08080c'), t=3.4, b=1)
        [I(f'~{x},109 {x+3},101 {x+7},108 {x+10},101 {x+12},105', 2, c_('a4b0a8')) for x in range(-70, 66, 13)]
    with gloves(flare=[(100, 0.012), (173, 0)]):
        SK = c_('707a80'); X('hand', 104, 173, SK, t=1, b=1); [S(f'{x},136 {x},172', 5, 0.55, 0.25) for x in (-10, 13, 37, 60)]; [S(q, 6, 0.4, 0.3) for q in ('~8,114 14,124 12,134', '~34,112 36,124 34,134', '~60,114 58,124 60,134', '~14,130 37,134 60,130')]; [Z(f'{x-6},128 {x+6},128 {x+5},138 {x-5},138', 1.2, 3) for x in (2, 25, 48)]; [P(f'~{x-4},160! {x+4},160! {x+3},170 {x},173! {x-3},170', 'bone:c09868', t=4, b=2) for x in (2, 25, 48)]
    with belt(off=0.05):   # (iron links with black in them, a skull for its clasp)
        X('belt', 106, 137, 'black:141414', t=3, b=3); IR = 'steel:a4aaa6'; [el(f'-200,{y} 200,{y}', 3, D(IR, 0.8)) for y in (107.5, 135.5)]
        for x in range(28, 190, 27): [(I(q, 6.4, 'black:080808', closed=True), I(q, 4.4, IR, closed=True), I(q, 1.3, D(IR, 1.5), closed=True)) for s in (1, -1) for q in (f'{s*(x-12)},121 {s*(x-7)},111 {s*(x+7)},111 {s*(x+12)},121 {s*(x+7)},131 {s*(x-7)},131',)]; O2(x, 121, 4, 'black:262628')
        skullface(0, 119, 1.25)
    with robe(wide=0.10, fold=0.035):
        X('skirt', -4, 134, BK, t=2, to=c_('08080a'), way='v'); [S(f'~{x},4 {x*1.01:.0f},50 {x*1.02:.0f},92', [3, 8, 9], 0.5, 1.1, 1.6) for x in (-186, -160, -134, -110, -88, -66, 66, 88, 110, 134, 160, 186)]
        for y in (93, 98, 122): el(f'-200,{y} 200,{y}', 2, GN)
        X('skirt', 100, 120, c_('0a0a0e'), t=2.6, b=1); g = [(I(q, 3.6, c_('242c2a')), I(q, 2.6, GN), I(q, 0.9, c_('b4c4bc'))) for x in range(-200, 200, 30) for q in (f'~{x},117 {x+3},104 {x+9},102 {x+12},110 {x+7},114', f'~{x+12},110 {x+16},118 {x+22},114 {x+21},104 {x+27},103', f'~{x+15},103 {x+17},107 {x+14},110')]
        P('~-12,-4! 12,-4! 34,30 46,70 50,132! -50,132! -46,70 -34,30', c_('2c2a36'), t=4, b=2, to=c_('1c1a24'), way='v'); [S(q, [3, 8, 10], 0.45, 0.6, 1.6) for q in ('~-8,20 -20,70 -26,124', '~4,24 2,70 6,126', '~12,16 24,66 30,122', '~-4,40 -8,80 -10,120')]; Z('~-10,40 14,40 18,90 -16,90', 1.25, 12)
        el2('~12,-4 34,30 46,70 50,132', 4.2, GN); [I(q, 3, c_('5c6c64')) for q in ('~-20,8 0,24 20,8', '~-16,2 0,15 16,2')]; P('~-12,-2 0,10 12,-2 8,14 0,22 -8,14', c_('24302c'), t=5, b=2)
        X('skirt', 128, 134, c_('8c988c'), t=4, b=2); [S(f'~{x},130 {x+10},133 {x+20},130', 3, 0.4, 0.3) for x in range(-198, 190, 26)]

# ── Ormus the Penitent ─────────────────────────────────────────────────────────────────────────────────────────────────────
dyed('plate252', 'plate960', lambda h, s, v, k, w: None if k in ('', 'glow') or band(h, 110, 175) else (268, s * 1.15 + 0.03, v * 0.86) if band(h, 230, 300) else None, drop=('head',), k=0.80)
def penance():   # old brown-black hide in a dark red border
    P(FULL, c_('241c16'), t=4, b=2); P('~-26,-3! 26,-3! 30,30 24,62! -24,62! -30,30', c_('5c4c3a'), t=4, b=16, to=c_('1c1410'), way='v', span=(0.1, 0.9)); hang(0.5, 0.5); [S(f'~{x},4 {x*1.03:.0f},36 {x*1.05:.0f},68', [2, 4, 4], 0.4, 0.4) for x in (-31, -22, -13, -4, 5, 14, 23, 32)]; RD = c_('6c100c')
    for s in (1, -1): P(f'~{s*50.6},-3! {s*43},-3! {s*43},72! {s*50.6},72!', RD, t=5, b=2); I(f'{s*43},-3 {s*43},72', 1.3, c_('2c0404')); I(f'{s*45.4},-3 {s*45.4},72', 1, c_('a42c1c')); [S(f'~{s*44},{y} {s*47},{y+2} {s*50},{y}', 3, 0.4, 0.4) for y in range(4, 70, 9)]
    P('~-50.6,71! 50.6,71! 50.6,83! -50.6,83!', RD, t=6, b=2); I('-43,71 43,71', 1.3, c_('2c0404')); I('-43,73 43,73', 1, c_('a42c1c')); [S(f'~{x},75 {x+3},78 {x+2},82', 3, 0.4, 0.5) for x in range(-46, 48, 8)]; [I(f'~{x},80 {x+5},77 {x+10},80', 1.2, c_('9c2418')) for x in range(-46, 40, 12)]
with more('plate960'):
    with collar(lean=0.10, root=8): P('~-200,-14! 0,-8 200,-14! 200,4! 0,8 -200,4!', c_('8c1410'), t=5, b=4); [S(q, 6) for q in ('~-120,-8 -40,-4 20,-2', '~10,2 60,-4 130,-6', '~-190,-6 -150,-2 -110,-6')]
    with helm(off=0.016, thick=0.012):   # his smoked glasses, on a strap
        BR = 'copper:7c5430'; P2('~48,142! 304,134! 304,146! 48,153!', 'leather:2c1c12', t=3, b=2); P('~-68,131! 0,133 68,131! 70,150 58,163! 26,164 10,156! 6,146! -6,146! -10,156! -26,164 -58,163! -70,150', BR, t=6, b=3)
        for s in (1, -1): P(f'~{s*13},138! {s*62},136! {s*62},150 {s*52},158! {s*26},158 {s*14},151!', 'black:140e0c', t=5, b=1); P(f'~{s*17},140! {s*58},139! {s*57},149 {s*50},155! {s*28},155 {s*18},149!', 'gem:3c2410', t=7, b=2); I(f'~{s*24},143 {s*38},141 {s*52},142', 2, 'silver:c89c68'); I(f'~{s*30},152 {s*40},153 {s*48},151', 1.2, 'copper:8c5c34')
    cape(HAIRED, penance)

# ── Captain Arnath ────────────────────────────────────────────────────────────────────────────────────────────────────────
def holy(h, s, v, k, w):   # (the ice and its light turned to gold and fire, the hide to a darker violet)
    if k == '': return (46, 0.62, 1.0) if s > 0.2 else (48, 0.35, 1.0)
    if k in ('crystal', 'glow', 'gem'): return (42, 0.62, min(1, v * 1.02))
    if band(h, 170, 285) and s > 0.42 and v > 0.3: return (41, 0.66, min(1, v * 1.1))
    if band(h, 170, 285) and v < 0.4: return (258, 0.22, v * 0.8)
    if band(h, 170, 285): return (226, s * 0.62, min(1, v * 1.0))
    if k == 'leather': return (262, 0.17, v * 0.78)
dyed('cloth230', 'cloth961', holy, drop=('waist',), k=0.82)
tabarded('cloth961', ends=False)
with more('cloth961'):
    with form(*flat(-0.075, 0.075, 1.21, 1.02, 0.30, n=5, bow=0.02), slot='chest', on='chest', both=False, thick=0.03):   # (his pendant, alight, hung from the scarf)
        P('~-50,16! -22,10! 0,0! 22,10! 50,16! 44,54 0,80! -44,54', 'silver:c0c4d4', t=6, b=5); P('~-34,24! 0,14! 34,24! 30,50 0,68! -30,50', 'glow:f0b838', t=7, b=2); P('~-18,52 -20,36 -8,42 0,22 8,42 20,36 18,52 0,62', 'glow:fff4b8', t=8, b=2)
    halo('0.0,1.11,0.34', 0.13, 'ffd050', slot='chest', on='chest', both=False, alpha=0.5)
    with belt(off=0.045):   # a black strap, buckled; a steel point over it with a gold stone
        B = 'leather:2c2830'; X('belt', 107, 132, B, t=4, b=3); [S(f'-200,{y} 200,{y}', 4, 0.5, 0.7) for y in (112, 126)]; stitch('-200,110 200,110', 'steel:6c6878'); stitch('-200,129 200,129', 'steel:6c6878'); [buckle(s * 62, 119, 11, 9, 'steel:8c90a4', 3) for s in (1, -1)]; [O2(x, 119, 2, 'steel:9ca0b4') for x in (84, 98, 112, 140, 168, 190)]
        P('~-40,103! 0,110 40,103! 34,122 0,143! -34,122', 'steel:9ca2b8', t=9, b=5); el('~-39,104 0,111 39,104 33,122 0,142 -33,122 -39,104', 2.4, 'steel:5c6078'); [S2(q, 5, 0.4, 0.5) for q in ('~12,114 18,120 8,130', '~28,110 28,120 18,130')]; pl('~-12,116! 0,121 12,116! 9,126 0,136! -9,126', 'gold:e0a840', 'gold:7c5418', 11, 3, 2)
    cape(HAIRED, lambda: cloak('e8ecdc', '9ca49c', '9c5c24', '444c44', 'b4b8ac'))

# ── Captain Brandon ───────────────────────────────────────────────────────────────────────────────────────────────────────
dyed('plate230', 'plate962', lambda h, s, v, k, w: None if k in ('', 'glow') else (28, s * 0.95, v * 0.94) if k in ('gold', 'copper') and s > 0.25 else None, drop=('head',), k=0.82)
tabarded('plate962', ends=False)
with more('plate962'): cape(HAIRED, cloak)

# ── Captain Grondel ───────────────────────────────────────────────────────────────────────────────────────────────────────
def ram(h, s, v, k, w):   # (the copper to old bone, the hide to dark blue-green, steel left dull)
    if k in ('', 'glow'): return None if k == '' else (190, s, v)
    if w == 'shoulders' and k == 'blued': return (38, 0.52, min(0.72, v * 1.15))
    if w == 'shoulders' and k == 'wood': return (214, 0.50, v * 0.62)
    if k in ('leather', 'black', 'blued'): return (198, 0.34, v * 0.72)
    if k == 'gold': return (196, 0.35, v * 0.7) if w == 'chest' and v < 0.6 else (38, s * 0.55, v * 0.82)
    if s > 0.4 and v > 0.25: return (38, 0.30, min(0.9, v * 1.25))
    if w in ('feet',): return (268, 0.12, v * 0.62)
    return (42, s * 0.62, v * 0.86)
dyed('plate210', 'plate963', ram, drop=('head',), k=0.82)
tabarded('plate963')
with more('plate963'): cape(HAIRED, cloak)

# ── Captain Rupert ────────────────────────────────────────────────────────────────────────────────────────────────────────
def ember(h, s, v, k, w):   # (black and violet, every plate's edge alight like a coal)
    if k == '': return None
    if k == 'glow': return (24, 0.75, 1.0) if h > 285 else None
    if k == 'stone' and w == 'shoulders': return (24, 0.60, 0.46) if v > 0.6 else (262, 0.32, v * 0.42)
    if v > 0.72 and w in ('hands', 'wrists', 'feet', 'shoulders'): return (28, 0.50, v * (0.55 if w == 'shoulders' else 0.95))
    if k == 'cloth': return (262, 0.30, v * 0.42)
    if v > 0.55: return (262, 0.22, v * 0.55)
    return (262, min(0.4, s + 0.05), v * 0.52)
dyed('leather210', 'leather964', ember, drop=('head',), k=0.76)
tabarded('leather964')
EM = lambda q, w=4: (I(q, w + 3, 'black:140c14'), I(q, w, 'glow:c84c14'), I(q, w * 0.62, 'glow:f8a040'), I(q, w * 0.25, 'glow:fff0c8'))
with over('leather964', 'feet', 'boot'):   # (a dead man's face down each shin, and the fire in its seams)
    skullface(0, 78, 0.8, 'bone:98a0a8'); O(-4, 77, 1.4, 'glow:80c0ff'); O(4, 77, 1.4, 'glow:80c0ff'); [EM(q, 2.6) for q in two('~14,62 18,78 10,98', '~34,60 38,80 32,100')]
with over('leather964', 'hands', 'hand'): [EM(q, 4.6) for q in ('~4,70 37,80 70,70', '~8,80 37,90 66,80')]; [EM(q, 3) for q in ('~-66,72 -40,80 -14,72',)]
with more('leather964'): cape(HAIRED, cloak)

# ── Crusader Grimtong ─────────────────────────────────────────────────────────────────────────────────────────────────────
def forge_(h, s, v, k, w):   # (the green to rust, its lines to fire, the steel to warm iron)
    if k == '': return (28, 0.85, 1.0)
    if k == 'glow': return (34, 0.88, min(1, v * 1.2))
    if band(h, 90, 200) and s > 0.28: return (16, 0.68, v * 1.9)
    if k == 'bone' or v > 0.6 and s > 0.2: return (290, 0.08, v * 0.72)
    if s < 0.28: return (24, 0.13, v * 0.96)
    return (18, s * 0.9, v * 0.85)
dyed('plate212', 'plate965', forge_, drop=('feet',), k=0.86)
import suits_zone_k as tau
with more('plate965'):
    MANE = 'leather:0e0e18'
    mane((nap(2.10, 0.16, 0.18, 60), nap(1.90, 0.36, 0.42, 82), nap(1.60, 0.44, 0.56, 90), nap(1.16, 0.44, 0.68, 110), nap(0.86, 0.34, 0.74, 128)), MANE, 9, 3, 2)
    mane((nap(2.16, 0.12, 0.14, 40), nap(2.02, 0.32, 0.38, 70), nap(1.76, 0.44, 0.56, 84), nap(1.36, 0.48, 0.68, 98)), MANE, 9, 3, 5)
    [horn(f'{x*0.4:.2f},2.06,{z} {x*0.8:.2f},2.24,{z-0.06:.2f} {x*1.7:.2f},2.36,{z-0.16:.2f}', [0.07, 0.05, 0.002], MANE, slot='head', on='head', both=False, sides=5, rings=2) for x, z in ((-0.20, 0.0), (-0.07, 0.06), (0.09, 0.05), (0.21, -0.02), (0.02, -0.16))]
    with boots(off=0.022, flare=[(50, 0.03), (64, 0.022), (82, 0.012), (96, 0), (155, 0)]):   # an iron guard on the shin with fire in it, rust cloth behind, over his own hooves
        tau.hooves('leather:1c1818', 'bone:a89c84'); R_ = 'cloth:642414'; P('~-69,50! 69,50! 69,92! 60,86! 50,94! 42,88! 33,95 18,104 0,122! -18,104 -33,95! -42,88! -50,94! -60,86! -69,92!', R_, t=4, b=3); [S(f'~{x},62 {x+2},76 {x},90', 6, 0.45, 0.45) for x in (-62, -52, -42, 42, 52, 62)]
        IR = 'steel:5c5450'; P('~-69,48! 69,48! 69,58! 30,62! 34,74 16,96! 0,112! -16,96! -34,74 -30,62! -69,58!', IR, t=7, b=4); edge('~-69,49.5 0,46 69,49.5', 4, 'steel:948a80'); scr(-60, 50, 60, 58, IR, 16, 3, 5); FI = lambda q: (I(q, 5, 'black:281008'), I(q, 3, 'glow:e07010'), I(q, 1.2, 'glow:ffc850')); P('~-24,62! 24,62! 22,74 0,98! -22,74', 'steel:702c14', t=8, b=3); [FI(q) for q in ('~-24,62 24,62 22,74 0,98 -22,74 -24,62', '~-14,68 0,76 14,68', '~-9,78 0,86 9,78')]; [pl(f'{x},52 {x+4},56 {x},60 {x-4},56', 'silver:98949c', None, 10, 2) for x in (-54, -42, 42, 54)]

# ── Crusader Halford ──────────────────────────────────────────────────────────────────────────────────────────────────────
def hearth(h, s, v, k, w):   # (the green cloth to crimson and violet, the gold to old copper, its stones to sea green)
    if k == '': return None
    if k in ('gem', 'glow'): return None if w in ('head', 'shoulders', 'hands') or h < 32 and k == 'glow' else (172, 0.80, 0.55 if k == 'gem' else 0.72)
    if band(h, 90, 200) and k == 'cloth': return (292, 0.55, v * 0.95) if w in ('wrists', 'hands') else (348, 0.62, v * 0.92)
    if band(h, 90, 200): return (18, 0.45, v * 0.62) if v < 0.5 else (350, 0.42, v * 0.72)
    if w == 'head' and k in ('gold', 'copper'): return (8, 0.62, v * 0.52)
    if k == 'gold': return (28, min(0.7, s * 1.15 + 0.08), v * 0.70)
    if k in ('copper', 'leather'): return (6, s * 0.9, v * 0.8)
dyed('plate232', 'plate966', hearth, k=0.80)
with more('plate966'):
    def cap_(): P(FULL, c_('584c5c'), t=4, b=3); [S(q, 6, 0.3, 0.4) for q in ('~-40,10 0,18 40,10', '~-30,30 0,34 30,30')]; P('~-50,34! 0,38 50,34! 50,83! -50,83!', c_('74182a'), t=6, b=3); [el(q, 2.4, 'copper:b0683c') for q in ('~-50,36 0,40 50,36', '-50,80 50,80')]; [I(f'{x-4},66 {x-4},52 {x+3},52 {x+3},66', 2, c_('e08c7c')) for x in range(-40, 48, 16)]
    NAP(cap_)

# ── Scott the Merciful ────────────────────────────────────────────────────────────────────────────────────────────────────
def frost(h, s, v, k, w):   # (the violet silk to pale lavender, the green to blue fire)
    if k == '': return None if h < 60 else (208, 0.65, 1.0)
    if k in ('glow', 'gem'): return (213 - (14 if v > 0.9 and s < 0.7 else 0), 0.80 if s > 0.7 else 0.45, min(1, v * 1.05))
    if k == 'cloth' and band(h, 225, 290): return (240, 0.24, min(0.85, v * (1.72 if w != 'head' else 1.9)))
    if band(h, 100, 170): return (250, 0.07, min(1, v * 1.05)) if w == 'head' else (255, 0.10, v * 0.92)
    if k in ('leather', 'black'): return (285, 0.16, v * 0.80)
dyed('cloth232', 'cloth967', frost, k=0.84)
tabarded('cloth967', ends=False, C='satin:b8b8c8', DK='24242c')
with over('cloth967', 'hands', 'hand'):   # (cut off at the knuckles)
    SK = lit_(0xd8b084); P('~-76,140! -40,142 -10,140 2,136 25,139 48,136 62,140 76,140! 76,174! -76,174!', SK, t=1, b=1); [S(f'{x},142 {x},172', 4, 0.35, 0.15) for x in (-10, 13, 37, 60)]; I('~-76,140 -40,142 -10,140 2,136 25,139 48,136 62,140 76,140', 3, 'steel:4c4854'); [Z(f'{x-5},144 {x+5},144 {x+5},152 {x-5},152', 1.1, 3) for x in (2, 25, 48)]
with more('cloth967'):
    def back_(): P(FULL, c_('9c9cb8'), t=4, b=3, to=c_('747490'), way='v'); [S(q, 7, 0.35, 0.4) for q in ('~-40,4 0,10 40,4', '~-44,56 0,64 44,56', '~-40,72 0,78 40,72')]; [P(f'~{s*4},22! {s*10},16 {s*17},19! {s*18},30 {s*11},42! {s*5},34', 'black:1c1a20', t=3, b=1) for s in (1, -1)]; el('-50,81 50,81', 2.6, 'steel:c4c0cc')
    NAP(back_)

# ── Goodman the "Closer" ──────────────────────────────────────────────────────────────────────────────────────────────────
gent('leather968', lit_(0xd6a97a), 'cloth:363068', 'cloth:142c44', 'copper:8c4c20', 'cloth:5c1c24', 'gold:c88420', 'cloth:2c5480', 'cloth:204868', 'cloth:642430', 'cloth:2c6078', sv='gold:b87430', lowsl='746652', shoe='leather:283c4c')
_t.SUITS['leather968'].pieces = [p for p in _t.SUITS['leather968'].pieces if (p['slot'] if isinstance(p, dict) else p.slot) not in ('head', 'hands')]   # (no eyeglass, and bare hands)

# ── The Dark Rangers ──────────────────────────────────────────────────────────────────────────────────────────────────────
PLU, CR, CH, SV, PALE = c_('30262f'), c_('561614'), c_('22282a'), 'steel:8c9094', 'b4bcac'
def dusk():   # Sylvanas's rangers' cloak: plum in folds from the neck, a dark red edge stitched with a row of little tongues
    P(FULL, c_('2c1c2c'), t=4, b=2); P('~-28,4! 28,4! 34,44 26,64! -26,64! -34,44', c_('7c507c'), t=4, b=16, to=c_('3c263c'), way='v', span=(0.2, 1.0)); Z('~-20,10 20,10 20,40 -20,40', 1.25, 12); hang(0.45, 0.5); [S(q, w, 0.55, 0.6) for q, w in (('~-26,4 0,26 26,4', 5), ('~-20,2 0,17 20,2', 4), ('~-14,1 0,9 14,1', 4))]; I('~-32,-2 0,8 32,-2', 2.4, c_('8c5428')); I('~-24,2 0,14 24,2', 1.6, c_('6c3c20')); RD, TG = c_('3c0f0c'), c_('a4583c')
    for s in (1, -1): P(f'~{s*50.6},-3! {s*42.6},-3! {s*42.6},83! {s*50.6},83!', RD, t=5, b=2); I(f'{s*42.8},-3 {s*42.8},68', 1.2, c_('7c4424')); I(f'{s*49.8},-3 {s*49.8},83', 1.2, c_('7c4424')); [P(f'~{s*45},{y}! {s*47.6},{y+1.6} {s*46.4},{y+5}! {s*44.8},{y+3}', TG, t=6, b=1) for y in range(1, 66, 8)]
    P('~-50.6,68! 50.6,68! 50.6,83! -50.6,83!', RD, t=6, b=2); I('-43,68.4 43,68.4', 1.2, c_('7c4424')); I('-50,82 50,82', 1.6, c_('8c5028')); [P(f'~{x},{y}! {x+2},{y+2.4} {x},{y+5}! {x-2},{y+2.4}', TG if y < 74 else D(TG, 0.8), t=7, b=1) for y, a in ((70, 0), (76, 4)) for x in range(-40 + a, 44, 8)]
def ranger(n, hooded):
    st = lambda q, w=4: (I(q, w + 2.4, 'black:0c0c10'), I(q, w, SV), I(q, w * 0.34, D(SV, 1.6))); st2 = lambda q, w=4: [st(z, w) for z in two(q)]
    with suit(n, 'rogue'):
        if hooded:
            with helm(off=0.03, bulge=lambda x, y: HOODB(x, y) + 0.035 * np.exp(-((y - 6) / 26) ** 2) + 0.07 * np.exp(-((abs(x) - 300) / 95) ** 2) * np.exp(-((y - 150) / 95) ** 2), thick=0.02):
                H = c_('1c2a3c'); X('head', -4, 70, H, t=2, b=2); P2('~0,62! 14,78 44,100 72,130! 94,170 100,214 90,262! 88,276! 304,276! 304,60! 60,60!', H, t=3, b=2); el2('~0,63 14,80 44,102 72,132 95,172 101,214 91,268', 5, c_('0c141e'), 1.9); [S2(q, 12, 0.45, 0.6) for q in ('~10,40 70,60 120,130 134,220', '~30,16 120,40 170,120 180,240', '~200,30 220,120 210,230', '~260,30 264,140 250,250', '~110,200 150,220 200,214')]; Z2('~230,40 300,40 300,140 230,140', 1.6, 18); Z2('~110,80 160,80 160,140 110,140', 1.35, 12); I('0,10 0,62', 1.4, c_('304258')); I('300,10 300,270', 1.4, c_('304258'))
        with chest():
            X('torso', -4, 126, CH, t=2); P2('~0,28! 100,24! 112,60 104,104! 40,100 24,88 0,86!', CR, t=4, b=4); [S2(q, 7, 0.45, 0.45) for q in ('~10,60 40,66 70,54', '~50,72 74,80 96,72', '~26,48 50,52 78,42')]; Z2('~14,36 50,34 60,50 20,56', 1.3, 8)
            P2('~0,-4! 104,-4! 100,14 84,22! 72,30 44,36 24,46 0,52!', PLU, t=7, b=6); Z2('~18,12 60,6 66,20 26,34', 1.45, 9); I2('~0,51 24,45 44,35 72,29 84,21', 1.6, c_('6c565c')); [S2(q, 7) for q in ('~8,20 30,18 60,4', '~10,38 34,30 60,20')]
            [L3(q, 2.4, 'silver:c4c8c4') for q in ('~-22,2 0,12 22,2', '~-18,6 0,19 18,6')]; P('~-5,16! 5,16! 3,27 0,30! -3,27', 'silver:b0b4b4', t=9, b=2)
            for s in (1, -1): [st(q, 3) for q in (f'~{s*52},58 {s*66},70 {s*82},86', f'~{s*84},58 {s*68},70 {s*54},86', f'~{s*56},50 {s*70},58 {s*88},72')]; [O(s * x, y, 3, SV, set='black:0c0c10') for x, y in ((52, 58), (84, 58), (54, 86), (84, 88))]   # (laced across the ribs)
            P2('~0,82! 18,84 26,92 30,106! 102,102! 200,104! 200,126! 0,126!', CH, t=6, b=4); st('~-34,106 -26,90 -16,81 0,78 16,81 26,90 34,106', 5); P('~-15,90! 0,86 15,90! 16,106! -16,106!', D(CR, 1.1), t=8, b=3); [S(f'{x},90 {x},104', 4, 0.5, 0.4) for x in (-6, 6)]; [st2(q, 3.4) for q in ('~34,106 70,103 104,102 150,104 200,104',)]; [P2(f'~{x},105! {x+7},105! {x+7},125! {x},125!', 'steel:3c4244', t=8, b=2) for x in (24, 50, 78)]; [O2(x + 3.5, 110, 1.6, D(SV, 1.3)) for x in (24, 50, 78)]; st('-200,119 200,119', 2.4)
            P2('~200,-4! 104,-4! 98,30 110,50 150,58 200,60!', PLU, t=6, b=5); P2('~200,62! 150,60 104,54! 104,102! 200,102!', D(CR, 0.85), t=5, b=3); [S2(q, 9) for q in ('~196,16 160,26 124,20', '~194,40 160,46 124,38', '~190,76 160,82 120,74')]; st2('~200,61 150,59 110,51 98,30', 2.6)
        with collar(lean=0.02, root=6): P('~-200,-14! 0,-9 200,-14! 200,8! 0,14 -200,8!', PLU, t=5, b=4); I('~-200,-13 0,-8 200,-13', 1.8, c_('705c64')); S('~-60,-2 0,4 60,-2', 5)
        with sleeves(off=0.014):
            skin(-4, 62, 'arm', PALE); X('arm', -4, 44, PLU, t=4, b=3); Z('~14,0 60,0 56,16 20,16', 1.5, 8); [S(q, 8, 0.4, 0.5) for q in ('~-60,14 -20,20 10,14', '~8,24 37,32 66,24')]; P('~-10,-4! 73,-4! 70,12! 37,24! 6,12!', D(PLU, 1.15), t=6, b=4); I('~6,12 37,24 70,12', 1.7, c_('6c5860'))
            X('arm', 33, 43, 'steel:4c4c50', t=6, b=2); [I(f'-73,{y} 73,{y}', 2, SV) for y in (34, 38.4, 42.4)]; I('~37,14 41,24 37,32', 1.6, c_('8c7c80'))
        if not hooded:   # (one shoulder guard, on her right: three folds of hide, a brass ring on it)
            for i, rows in enumerate(((ar(0.30, 1.28, 1.06, 0.22, 0.02, sq=0.8), ar(0.48, 1.22, 1.03, 0.25, 0.02, sq=0.8), ar(0.66, 1.08, 1.0, 0.21, 0.0, sq=1.1)), (ar(0.150, 1.46, 1.12, 0.20, 0.02, sq=0.8), ar(0.30, 1.46, 1.09, 0.25, 0.03, sq=0.8), ar(0.46, 1.38, 1.06, 0.26, 0.02, sq=0.85), ar(0.62, 1.24, 1.06, 0.22, 0.0, sq=1.1)))):
                with form(*rows, on='pad.r', both=False, rise=0.5, thick=0.028):
                    M = D(PLU, 1.35); P('~-50,0! 50,0! 50,68! 24,74 0,82! -24,74 -50,68!', M, t=5, b=5, dome=True); Z('~-24,12 24,12 20,44 -20,44', 1.4, 9); [S(q, 7, 0.45, 0.5) for q in ('~-40,30 0,24 40,30', '~-44,54 -10,50 10,58', '~14,56 30,50 44,54')]; [L3(q, w, c_('7c6870')) for q, w in (('~-50,67 -24,73 0,80 24,73 50,67', 3.4),)]
                    if i: I(G.circle(0, 42, 13, 14), 6.4, 'black:140c08', closed=True); I(G.circle(0, 42, 13, 14), 4.4, 'gold:a8743c', closed=True); I(G.circle(0, 42, 13, 14), 1.3, 'gold:e8bc78', closed=True); P('~-50,-1! 50,-1! 50,10! 0,6 -50,10!', D(PLU, 0.8), t=7, b=4)
        with gl(CR, None, CR, 'black:140606', [(60, 0.02), (68, 0.044), (76, 0.026), (90, 0.012), (106, 0.006), (112, 0), (170, 0)], y=60):
            X('hand', 74, 110, CR, t=2); [S(q, 7, 0.45, 0.5) for q in ('~8,84 34,88 64,84', '~10,98 34,102 60,98', '~-60,86 -34,92 -10,86')]; X('hand', 60, 73, 'steel:34383c', t=6, b=4); [st(f'-73,{y} 73,{y}', 3) for y in (61.6, 71.6)]; [I(f'~{x},74 {x+2},90 {x},106', 1.3, c_('2c0808')) for x in (-34, 6, 66)]; I('~20,76 37,84 54,76', 2, c_('b05448'))
            P('~-76,112! 0,114 37,120 74,112! 76,174! -76,174!', c_(PALE), t=1, b=1); [S(f'{x},140 {x},172', 4, 0.45, 0.15) for x in (-10, 13, 37, 60)]; [(P(f'~{x-3},108! {x+3},108! {x+2.4},138! {x-2.4},138!', CR, t=3, b=1), I(f'{x},110 {x},137', 1.2, c_('d4c4c0'))) for x in (2, 25, 48)]
        with belt(off=0.034):
            X('belt', 106, 137, CH, t=4, b=3); S('-200,113 200,113', 6, 0.4, 0.9); st('-200,107.5 200,107.5', 2.4); X('belt', 118, 133, D(CR, 0.8), t=5, b=2); [st(f'-200,{y} 200,{y}', 3) for y in (118.5, 133)]
            [P(f'~{x},117! {x+14},117! {x+14},134! {x},134!', 'steel:4c5052', t=7, b=3) for x in range(-196, 190, 44)]; [O(x + 7, 125.5, 2, D(SV, 1.4)) for x in range(-196, 190, 44)]; I(G.circle(8, 126, 10, 9), 6, 'black:0c0c10', closed=True); I(G.circle(8, 126, 10, 9), 4, D(SV, 1.25), closed=True); I('-14,126 8,126', 2.4, D(SV, 1.4))
        with hips():
            X('torso', 118, 178, CH, t=2); [S2(q, 8, 0.8, 0.9) for q in ('~8,140 22,150 50,140', '~8,160 26,160 40,172', '~150,144 170,156 194,150')]; [P2(q, 'steel:5c6060', t=6, b=2) for q in ('~18,130! 40,130! 30,146!', '~62,130! 84,130! 74,146!')]; [st2(q, 3.4) for q in ('~52,132 60,150 54,176', '~88,132 80,152 88,176', '~200,140 168,144 150,176')]; P2('~94,140! 108,140! 108,178! 96,178!', CR, t=5, b=3)
        with legs(off=0.013):
            X('leg', -4, 88, CH, t=2); Z('~-8,6 16,6 14,40 -6,40', 1.5, 9); [S(q, 8, 0.4, 0.7) for q in ('~-22,10 -6,18 12,12', '~-20,30 0,38 16,30', '~-20,48 0,54 20,48', '~-60,20 -44,30 -38,48')]; [st(q, 3.6) for q in ('~18,-4 20,16 16,34 20,48', '~50,-4 46,16 52,34 48,48', '~-24,-4 -28,26 -24,52')]
            P('~26,-2! 42,-2! 40,20 44,40! 24,40! 28,20', CR, t=5, b=3); [S(q, 5, 0.4, 0.5) for q in ('~30,4 34,18 32,36',)]; [(O(x, y, 4.6, SV, set='black:0c0c10'), O(x, y, 2, 'black:141418')) for x, y in ((34, 0), (22, 46), (46, 46))]
            P('~-16,50! 0,46 16,50! 14,66 0,72! -14,66', 'steel:3c4244', t=7, b=4); st('~-16,50 0,46 16,50 14,66 0,72 -14,66 -16,50', 2.4); P('~-5,54! 5,54! 4,64 0,67! -4,64', CR, t=8, b=2); X('leg', 78, 81, c_('4c5456'), t=5, b=1)
        with boots(flare=[(56, 0.034), (64, 0.028), (80, 0.016), (100, 0.004), (150, 0)]):
            BO = c_('262a30'); X('boot', 56, 156, BO, t=2); P('~-30,57! 30,57! 26,84 16,108 0,126! -16,108 -26,84', CR, t=4, b=3); Z('~-14,64 14,64 10,96 -10,96', 1.5, 7); [S(q, 6, 0.45, 0.5) for q in ('~-20,72 0,78 20,72', '~-18,90 0,96 18,90')]; st2('~30,57 26,84 16,108 0,126', 2.6); [S2(q, 8, 0.4, 0.8) for q in ('~36,64 48,84 64,92', '~38,86 50,100 64,106')]; [I2(q, 1.8, c_('505860')) for q in ('~36,58 46,78 66,90', '~34,76 46,92 66,104')]
            X('boot', 55, 59, 'steel:5c6064', t=6, b=2); P('~-10,120! 0,116 10,120! 8,134 0,138! -8,134', D(CR, 0.9), t=6, b=2); [S(q, 6) for q in ('~-44,128 -20,122 -8,130', '~44,128 20,122 8,130')]; I('~-46,140 0,134 46,140', 1.8, c_('4c5058')); X('boot', 150, 156, 'black:0c0c10', t=4, b=2)
        cape(LONG if hooded else HAIRED, dusk)
ranger('leather969', False)
ranger('leather970', True)
with more('leather970'):   # (her hood stands out behind and hangs in folds to the shoulders)
    with form(nap(2.10, 0.30, 0.34, 116, n=9), nap(1.98, 0.42, 0.52, 112, n=9), nap(1.78, 0.48, 0.66, 108, n=9), nap(1.54, 0.50, 0.71, 104, n=9), nap(1.28, 0.46, 0.60, 100, n=9), slot='head', on='head', both=False, thick=0.02, step=(12, 12)):
        P(FULL, c_('22344c'), t=4, b=3, to=c_('121e2e'), way='v'); [S(q, 9, 0.5, 0.6) for q in ('~-44,20 -20,44 -26,80', '~44,20 20,44 26,80', '~-10,8 -4,40 -10,82', '~12,10 8,44 14,82', '~-40,58 0,68 40,58')]; Z('~-16,14 16,14 14,44 -14,44', 1.35, 12); I('~-50,81 0,82 50,81', 2.4, c_('0c141e'))

# ── Gorkun Ironskull ──────────────────────────────────────────────────────────────────────────────────────────────────────
def linen(y0, y1, n, m, seed=1, x0=0, x1=204):
    """Strips wound round his ribs, each askew, its threads and shade."""
    g = np.random.default_rng(seed); h = (y1 - y0) / n; X_ = 204
    for i in range(n): u, v, c = g.uniform(-1.2, 1.2), g.uniform(-1.6, 1.6), D(m, g.uniform(0.88, 1.12)); y = y0 + i * h; P(f'~{-X_},{y+u:.1f} -90,{y-v:.1f} 0,{y+v:.1f} 90,{y-u:.1f} {X_},{y+u:.1f}! {X_},{y+h+1:.1f}! {-X_},{y+h+1:.1f}!', c, t=4, b=3); S(f'~{-X_},{y+h:.1f} -90,{y+h-v:.1f} 0,{y+h+v:.1f} 90,{y+h-u:.1f} {X_},{y+h:.1f}', 3.4, 0.55, 0.25); [I(f'~{x},{y+h*.35:.1f} {x+22},{y+h*.35+g.uniform(-1.5, 1.5):.1f} {x+44},{y+h*.4:.1f}', 0.9, D(c, 0.72)) for x in range(-196, 170, 58)]
with suit('leather971', 'rogue'):   # out of the saronite pits: his ribs wound in old linen, patched breeches, his feet bare
    SKN, LN, TN, PL_ = orc.SKO(6), 'cloth:c8bc94', 'cloth:8c6c34', c_('463a46')
    with chest(bulge=orc.HUMP):
        orc.bust(SKN); linen(60, 90, 5, LN, 3); linen(97, 104, 1, D(LN, 0.62), 5); linen(110, 126, 2, TN, 6); P2('~204,4! 170,-2 140,-4! 120,20! 104,46 92,62! 204,64!', LN, t=4, b=3); [S2(q, 5, 0.5, 0.35) for q in ('~204,14 170,12 134,8', '~204,24 160,24 122,20', '~204,48 160,50 104,48')]; P2('~204,30! 160,30 114,28! 106,42! 160,44 204,44!', D(TN, 0.8), t=5, b=3); I2('~204,30 160,30 114,28', 1.4, D(SKN, 0.45)); I2('~204,45 160,45 106,43', 2.4, D(SKN, 0.7)); P2('~92,62! 80,56 60,58 40,62! 60,68 92,68!', LN, t=5, b=2)
    orc.cape(SKN)
    with gown(off=0.012): orc.arm(SKN)
    orc.hands(SKN)
    with bracers(off=0.024, flare=[(70, 0.012), (88, 0.006), (106, 0.004)]):   # two bands of pale steel, set with teeth, a green braid between
        ST = 'steel:9490a8'; X('fore', 74, 106, c_('1c3c38'), t=3, b=2); [(rim('fore', a, a + 11, ST, 7), S(f'-73,{a+8} 73,{a+8}', 3, 0.4, 0.4), [O(x, a + 5.5, 2.8, 'bone:e0d8b0', set='steel:4c4858') for x in range(-64, 72, 17)]) for a in (72, 96)]; [I(f'~{x},94 {x+5},85 {x+10},94', 1.8, c_('6cac8c')) for x in range(-72, 70, 10)]; [I(f'~{x},85 {x+5},94 {x+10},85', 1.8, c_('3c7464')) for x in range(-72, 70, 10)]; [I(f'~{x+3},{y+2} {x+8},{y+7} {x+7},{y+10}', 1, D(ST, 0.45)) for y in (72, 96) for x in range(-60, 60, 34)]
    with hips(): orc.breech(PL_); X('torso', 118, 124, D(TN, 0.9), t=5, b=3)
    with legs(off=0.014, flare=[(36, 0.006), (52, 0.012), (60, 0.0)]):
        X('leg', -4, 88, PL_, t=2); orc.wr('leg', 0, 30, 8, 5, d=0.32, l=0.5); Z('~-14,4 18,4 14,28 -10,28', 1.3, 8); X('leg', 40, 62, D(PL_, 0.6), t=2.4, b=3); orc.wr('leg', 44, 60, 4, 9, d=0.35, l=0.6)
        HD = 'leather:a07c3c'; P('~-12,30! 4,27 18,31! 22,42 17,56! 2,58 -13,54! -16,42', HD, t=6, b=3); [Z(q, 0.7, 4) for q in ('~-10,46 4,50 14,54 -8,54',)]; S('~-8,38 4,42 14,36', 5, 0.35, 0.4); scr(-10, 32, 16, 54, HD, 12, 4, 5); [(I(f'{x-3},{y-4} {x+3},{y+4}', 1.8, 'cloth:e8d0c0'), I(f'{x+3},{y-4} {x-3},{y+4}', 1.8, 'cloth:d0b0a0')) for x, y in ((4, 27), (20, 42), (3, 58), (-15, 42), (17, 56))]
        TB = 'leather:6c4418'; X('leg', 62, 89, TB, t=4, b=3); [S(f'~-66,{y} 0,{y+2} 66,{y}', 5, 0.55, 0.5) for y in (68, 76, 83)]; X('leg', 61, 65, D(TB, 0.45), t=5, b=1)
    with boots(off=0.02, flare=[(66, 0.012), (90, 0.004), (150, 0)]):
        orc.barefoot(SKN, 94); TB = 'leather:6c4418'; X('boot', 62, 94, TB, t=3, b=3); [S(f'~-66,{y} 0,{y+2} 66,{y}', 5, 0.55, 0.5) for y in (70, 79, 87)]; [I(f'~-66,{y} 0,{y+2} 66,{y}', 1.1, D(TB, 1.6)) for y in (72, 81)]; I('-66,94 66,94', 2, D(TB, 0.4))
