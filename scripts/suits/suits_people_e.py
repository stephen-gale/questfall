# The named villains of Outland (scripts/villains/people.txt): Blood Elves in embroidered cloth and red plate, fel orcs in iron. Each after WoW's own model of them, seen from all sides.
# Bare skin beside armour: a worn chest or shoulder has a shirt under it, so what goes with bare arms or a bare belly is drawn in another slot (`on`), and their line says `chest bare; shoulders bare`.
import copy, colorsys, re
from bosshide import *
from setkit import *
import suits_set_warrior, suits_set_paladin, suits_set_priest_a, suits_set_warlock_a, suits_set_shaman_a
from suits_set_warrior import scr, bh, fp, edge, BL
from suits_set_paladin import tilt, SHO, HEA
from suits_set_priest_a import hang, neg, bk
from suits_set_warlock_a import nap, dapple, TL, TL2, sf, sh
from suits_set_shaman_a import tuft

# ── What they share ────────────────────────────────────────────────────────────────────────────────────────────────────────────
def on(slot, p): p.slot = slot; return p
def full(m, t=5, b=6, **k): P('~-50,-3! 50,-3! 50,83! -50,83!', m, t=t, b=b, **k)
def shade(*q, k=0.72, soft=6): [Z(x, k, soft) for x in q]
def recol(rules):
    """Colours turned to others: rules of (hue from, to, in degrees; least saturation) -> (hue, saturation times, value times); the first that fits."""
    def one_(h):
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)); u, s, v = colorsys.rgb_to_hsv(r, g, b); d = u * 360
        for (lo, hi, least), (nu, ks, kv) in rules:
            if s >= least and (lo <= d < hi if lo < hi else d >= lo or d < hi): r, g, b = colorsys.hsv_to_rgb((nu if nu is not None else d) % 360 / 360, min(1, s * ks), min(1, v * kv)); break
        return ''.join(f'{int(round(c * 255)):02x}' for c in (r, g, b))
    return one_
def borrow(sheet_, slots, to=None, paint=None, keep=lambda p: True, air=None):
    """Pieces of another sheet in this one, in another slot and other colours."""
    def dye(x, fn=paint):
        if isinstance(x, str): return re.sub(r'^((?:[a-z]+:)?)([0-9a-f]{6})$', lambda m: m[1] + fn(m[2]), x)
        if isinstance(x, (tuple, list)) and not (x and isinstance(x[0], (int, float))): return type(x)(dye(i, fn) for i in x)
        return x
    for p in SUITS[sheet_].pieces:
        d = isinstance(p, dict); s = p['slot'] if d else p.slot
        if s not in slots or not keep(p): continue
        q = copy.deepcopy(p)
        if to: q.__setitem__('slot', to) if d else setattr(q, 'slot', to)
        if paint:
            if d: q['m'] = dye(q['m'], (air or paint) if 'light' in q else paint)
            else:
                for r in q.arm.parts:
                    for k in ('m', 'e', 'to', 'pat', 'set', 'm2', 'inlay'):
                        if k in r: r[k] = dye(r[k])
        if not d and q.where in ('skirt', 'gown'): NOW[0].tall = 2282
        NOW[0].pieces.append(q)
def cloak(slot='waist', top=0.24, foot=0.42, y0=1.34, y1=0.36, back=-0.27, out=-0.52, step=(8, 10)):
    """A cloak hung from the shoulders, still: painted x -50 to 50 across, y 0 to 80 down."""
    R = []
    for t in (0, 0.25, 0.5, 0.75, 1): w = top + (foot - top) * t ** 0.8; R.append(' '.join(f'{x*w:.3f},{y0+(y1-y0)*t-0.03*(1-t)*abs(x):.3f},{back+(out-back)*t**0.7+0.07*x*x*(1-t*.6)+0.022*t*math.cos(x*8.5):.3f}' for x in np.linspace(1, -1, 13)))
    return form(*R, slot=slot, on='chest', both=False, thick=0.02, step=step, rise=0.35)
def size(k, c=(0.24, 1.18, 0.0), slots=('shoulders', 'wrists')):
    """All that stands on the shoulders of the sheet in hand, k times as big about c: WoW's own proportions against a small figure."""
    g = lambda q: tuple(float(c[i] + (q[i] - c[i]) * k) for i in range(3)); n = lambda v: [x * k for x in v] if isinstance(v, (list, tuple)) else v * k
    for p in NOW[0].pieces:
        if isinstance(p, dict):
            if p['on'] != 'pad' or p['slot'] not in slots: continue
            if 'horn' in p: p['horn'] = [g(q) for q in p['horn']]; p['r'] = n(p['r'])
            for i in 'ab':
                if i in p: p[i] = np.array(g(p[i]))
            for i in 'rhw':
                if i in p and 'light' in p: p[i] = p[i] * k
        elif p.where.startswith('form') and p.on == 'pad' and p.slot in slots: p.rows = [[g(q) for q in R] for R in p.rows]
def spines(slot):
    """The row of dark spines down a fel orc's nape and back."""
    [horn(f'0,{y},{z} 0,{y+u*.55:.3f},{z-o*.6:.3f} 0,{y+u:.3f},{z-o:.3f}', [w, w * .6, .002], 'horn:4c1c14', slot=slot, on='chest', both=False, sides=5, rings=4) for y, z, u, o, w in ((1.40, -.17, .24, .10, .05), (1.30, -.22, .24, .16, .055), (1.17, -.24, .14, .15, .045), (1.04, -.24, .08, .12, .035))]
def folds2(y0, y1, xs=(8, 20, 32, 42), w=5): [S2(f'~{x*.8:.1f},{y0} {x*.94:.1f},{(y0+y1)/2} {x},{y1}', w, 0.4, 0.45) for x in xs]

# ── The Blood Elves' embroidered robes ─────────────────────────────────────────────────────────────────────────────────────────
def enchantress(n, V, K, G, S_, belt_=None, gloves_=None, shoe='leather:241c30'):
    """A short coat laced in gold cord over a bare waist, its sleeves banded and cuffed, and a long skirt open on a dark panel: Maryana's in violet, Marathelle's in crimson."""
    HI = D(G, 1.45); g_ = lambda q, w=3.4: TL2(q, w, G)
    gb = lambda q, w=3.4: g_(bk(q), w)
    with suit(n, 'mage'):
        with on('wrists', chest(off=0.022)):   # the short coat: cut low, a point under each breast, its lapels' line from the shoulder down over the breast
            P2('~34,-6! 200,-6! 200,84! 150,86 96,84 58,85! 44,80 30,71! 16,75 0,72! 0,25! 14,24 26,15 32,4!', V, t=4, b=3)
            [Z2(q, k, 6) for q, k in (('~14,36 46,34 52,52 18,54', 1.45), ('~4,62 50,64 60,76 6,70', 0.7), ('~0,28 8,30 7,60 0,62', 0.68), ('~120,10 180,8 190,60 130,56', 1.25))]
            [S2(q, 5, .4, .4) for q in ('~20,64 40,66 56,58', '~64,10 72,34 66,60', '~84,30 92,56 84,78', '~130,20 134,50 126,80', '~160,10 158,46 164,80', '~184,8 182,44 186,82')]; nap(-200, 200, 0, 76, V, 60, 3, 26, 2, 3, 0.75, 1.3)
            P2('~34,-6! 46,-6! 42,10 34,24 18,32 0,33! 0,25! 14,24 26,15 32,4!', K, t=5, b=2); g_('~0,25 14,24 26,15 32,4 34,-6', 3); g_('~0,33.5 18,32.5 34,24 42,10 46,-6', 2.4); [I2(q, 2.8, G) for q in ('~3,29 9,26 13,29 9,31', '~18,28 24,22 28,24 24,27', '~31,18 35,10 38,13', '~36,4 39,-1 41,3')]
            g_('~46,-4 52,16 46,28 56,44 50,60 54,70 58,85', 3.4); g_('~0,72 16,75 30,71 44,80 58,85 96,84 150,86 200,84', 4)
            gb('~38,-6 34,6 20,14 0,16', 3.4)
        with on('wrists', sleeves(off=0.016, flare=[(0, 0.006), (40, 0.004), (52, 0)])):
            X('arm', -4, 56, V, t=2); [S(q, 6, .4, .4) for q in ('~-40,10 -10,18 10,8', '~10,22 37,28 64,20', '~-60,26 -34,30 -14,24')]; Z('~18,2 58,2 56,28 20,28', 1.4, 7); nap(-73, 73, 0, 32, V, 24, 5, 14, 2, 3)
            for y, h, m in ((32, 8, G), (40, 8, K), (48, 9, G)): X('arm', y, y + h, m, t=4 if m == G else 3, b=2); I(f'-73,{y+2} 73,{y+2}', 1.8, D(m, 1.5)); I(f'-73,{y+h-1} 73,{y+h-1}', 1.4, D(m, 0.45))
        with on('wrists', bracers(off=0.016, flare=[(45, 0), (66, 0.006), (86, 0.022), (96, 0.042), (113, 0.062)], thick=0.012)):
            X('fore', 50, 113, V, t=2); [S(f'~{x},60 {x+4},76 {x+2},90', 5, .4, .45) for x in (-50, -26, 4, 30, 56)]; Z('~20,58 56,58 56,86 20,86', 1.35, 7)
            P('~-73,96! -40,93 -10,96! 37,84! 64,95! 73,96! 73,113! -73,113!', K, t=4, b=2); TL('~-73,96 -40,93 -10,96 12,92 37,84 58,92 73,96', 3.6, G); TL('-73,111.5 73,111.5', 3.8, G)
            [(TL(f'~{x-7},109 {x-7},101 {x},97 {x+6},101 {x+3},106 {x-1},104', 2.4, G)) for x in (-58, -34, -10, 14, 60)]; TL('~30,109 29,100 37,92 45,100 44,109', 2.6, G); TL('37,109 37,99', 2.2, G)
        with on('legs', robe(wide=0.075, fold=0.03)):   # the skirt: a dark panel down the front with a crest of steel at its top, gold cords down both sides of it that part near the foot and run round behind
            X('skirt', -4, 134, K, t=2); hang((-14, -5, 5, 14), 24, 108, 5); hang((60, 90, 120, 150, 180, -60, -90, -120, -150, -180), 90, 116, 6)
            P2('~21,-4! 23,60 24,107! 44,106 66,100 84,90 104,85! 130,92 160,106 200,113! 200,-4!', V, t=5, b=3); hang((44, 62, 80, 98, 116, 134, 152, 170, 188), -2, 84, 6, 0.3, 0.45); hang((-44, -62, -80, -98, -116, -134, -152, -170, -188), -2, 84, 6, 0.3, 0.45); nap(-200, -40, 0, 70, V, 60, 7, 34, 2.4, 2, .75, 1.35); nap(40, 200, 0, 70, V, 60, 8, 34, 2.4, 2, .75, 1.35)
            [Z2(q, 0.6, 7) for q in ('~36,80 90,72 130,84 200,96 200,108 150,100 100,82 60,98',)]
            [P2(q, 'cloth:100c12', t=6, b=1) for q in ('~34,99! 56,97 74,89 86,82! 80,92 60,101 34,103!', '~118,86! 146,93 164,101! 150,101 128,92!', '~176,104! 200,107! 200,110! 180,108!')]
            g_('~21.5,-4 24,60 25.5,106', 4); g_('~29,-4 31,40 33,97 52,94 70,82 58,64 40,52 33,44', 3.6); g_('~31,42 44,58 66,70 98,78 122,80 150,90 176,95 200,95', 4.4); g_('~25,106.5 44,105.5 66,99.5 84,89.5 104,84.5 130,91.5 160,105.5 200,112.5', 5.2); g_('~86,88 96,80 106,78', 4)
            g_('~50,90 60,84 62,75 55,71 50,76 55,79', 3); [g_(q, 3) for q in ('~182,105 190,103 193,97 188,93 184,97', '~124,82 132,92 146,99')]; gb('~3,95 3,106', 2.6)
            P('~-15,2! -9,12 0,17 9,12 15,2! 17,12 9,25 0,32! -9,25 -17,12', D(S_, 0.62), t=6, b=3); [I2(q, 2.6, D(S_, 1.35)) for q in ('~0,31 7,23 11,14 14,6', '~0,24 4,17 9,13', '~2,10 5,14 3,19')]; I('0,14 0,30', 2, D(S_, 1.5)); I('-20,0 20,0', 3, S_)
            [rim('skirt', y, y + 2.6, D(S_, 0.72), 4) for y in (113, 118)]; [TL(q, 2.5, S_, 1.35) for x in range(-188, 200, 27) for q in (f'~{x-10},129 {x-8},122 {x-1},122 {x+1},129', f'~{x+4},128 {x+5},122 {x+11},122 {x+11},126 {x+7},126')]; X('skirt', 129.5, 134, D(S_, 0.85), t=4, b=2); I('-200,130.3 200,130.3', 1.4, D(S_, 1.3))
        with on('legs', boots(off=0.010)):   # sandals
            X('boot', 146, 156, shoe, t=5, b=2); P2('~0,112! 8,112! 20,126 44,134 66,136! 66,144! 40,142 12,132 0,126!', shoe, t=5, b=2); I2('~2,113 9,114 21,128 45,136 66,138', 1.4, D(shoe, 1.8)); P('~-34,139! 0,134 34,139! 40,156! -40,156!', shoe, t=5, b=2); I('~-33,140 0,135.5 33,140', 1.4, D(shoe, 1.8)); I('0,114 0,136', 5, shoe); P2('~50,118! 66,116! 66,150! 50,150!', shoe, t=4, b=2)
        if not belt_:
            with on('legs', belt(off=0.05)): X('belt', 104, 134, V, t=3, b=2); P('~-19,104! 19,104! 20,134! -20,134!', K, t=5, b=2); I('-200,105.4 200,105.4', 2.4, G); I('-200,108 200,108', 1.2, D(V, .5)); [TL(f'{x},104 {x},134', 2.4, G) for x in (-20, 20)]; [S2(f'~{x},108 {x+2},134', 5, .4, .4) for x in range(34, 200, 18)]; P('~-13,122! -7,128 0,131 7,128 13,122! 15,134! -15,134!', D(S_, .62), t=7, b=2); [I2(q, 2, D(S_, 1.35)) for q in ('~11,124 9,134', '~5,129 2,134')]
        if belt_:
            with on('waist', belt(off=0.052)):   # a dark sash in gold rims, a gold bird's wings over the middle
                X('belt', 102, 132, K, t=4, b=2); [rim('belt', y, y + 5, G, 7) for y in (101, 130)]; P('~-9,110! 0,113 9,110! 26,109! 20,116 32,121! 16,122 10,129! 0,127 -10,129! -16,122 -32,121! -20,116 -26,109!', G, t=8, b=3); [I2(q, 1.8, HI) for q in ('~3,115 14,113 23,111', '~4,121 14,119 26,120')]; I('~-4,125 0,117 4,125', 1.8, D(G, 0.4)); [P2(f'~{x},110! {x+20},110! {x+12},127! {x+4},127!', D(K, 0.55), t=5, b=1) for x in (40, 84, 128, 170)]; [TL2(f'~{x-6},110 {x+2},118 {x-6},127', 2.2, G) for x in (38, 74, 118, 162)]
        if gloves_:
            with gloves(flare=[(90, 0.004), (104, 0.002), (170, 0)]): X('hand', 88, 143, gloves_, t=2, b=2); [S(q, 5, .4, .4) for q in ('~10,108 37,104 64,108', '~-60,112 -30,118 -8,110', '~20,126 37,122 54,126')]; [Z(f'~{x-7},126 {x+7},126 {x+6},142 {x-6},142', 1.4, 2.5) for x in (2, 25, 48)]; [I(f'{x},130 {x},144', 1.8, D(gloves_, 0.4)) for x in (-10, 13, 37, 60)]; I('-73,142 73,142', 1.8, D(gloves_, 0.55)); Z('~14,108 60,108 56,124 18,124', 1.3, 5)
        return
enchantress('cloth400', 'flesh:3a2856', 'flesh:2c2c34', 'gold:d89430', 'steel:8a8a96')
enchantress('cloth401', 'flesh:8c1420', 'flesh:342e4c', 'gold:dc9a34', 'steel:8a88a0', True, 'flesh:641438', 'leather:5c1c18')
def more(n):
    """Go on with a sheet already begun."""
    class M:
        def __enter__(s): NOW[0] = SUITS[n]; return NOW[0]
        def __exit__(s, *e): return False
    return M()
with more('cloth401'):   # Marathelle's own: a teal circlet set with rubies, a ruff of steel-edged red blades with two horns up out of it on each shoulder, a gold cloak bordered in red
    with helm(off=0.028, snug=0.008): X('head', 101, 123, 'cloth:2c8c9c', t=5, b=3); [rim('head', y, y + 3.4, 'gold:d09434', 7) for y in (99, 121)]; [TL(f'~{x-9},119 {x-4},107 {x+4},107 {x+9},119', 2, 'cloth:78d0d0') for x in range(-290, 300, 20)]; [(O(x, 111.5, r + 2.2, 'gold:b87c28', ry=r + 2.6), O(x, 111.5, r, 'gem:d02014', ry=r + .6)) for x, r in ((0, 7), (28, 5), (-28, 5), (54, 4), (-54, 4))]
    RD, ST = 'leather:8c2c1c', 'steel:a4a0a4'
    def tier(R, j):
        o = '~-46,-3! 46,-3! 50,30 47,58! 38,50 32,48! 29,62 25,76! 16,62 10,60! 6,74 0,84! -6,74 -10,60! -16,62 -25,76! -29,62 -32,48! -38,50 -47,58! -50,30'
        with form(*tilt(R, 12), slot='wrists', on='pad', thick=0.024, step=(10, 10), rise=0.6):
            P(o, RD, t=4, b=4); dapple(-42, 42, 4, 62, 34, j, 8, (0.55, 1.5)); [(S(f'~{x*.7:.0f},4 {x*.9:.0f},30 {x},{e-6}', 4, .5, .6), I(f'~{x*.7+3:.0f},20 {x+1.5:.0f},{e-14}', 1.4, 'leather:d06038')) for x, e in ((-47, 56), (-25, 74), (0, 82), (25, 74), (47, 56))]; edge(o.replace('!', '').replace('-46,-3 46,-3 ', '46,-3 ') + ' -46,-3', 5.5, ST, 1.5); shade('~-50,-4 50,-4 50,12 -50,12', k=0.6)
    tier((ar(.24, 1.36, 1.06, .19), ar(.40, 1.30, 1.04, .24, sq=.8), ar(.58, 1.24, 1.06, .22, sq=.8), ar(.80, 1.28, 1.14, .15)), 4)
    tier((ar(.23, 1.42, 1.18, .17), ar(.37, 1.39, 1.15, .215, sq=.8), ar(.54, 1.37, 1.17, .19, sq=.8), ar(.75, 1.46, 1.30, .12)), 5)
    tier((ar(.21, 1.46, 1.28, .14), ar(.33, 1.47, 1.26, .175, sq=.8), ar(.46, 1.49, 1.30, .15, sq=.8), ar(.63, 1.64, 1.48, .09)), 6)
    [horn(tilt([q], 12)[0], r, m, slot='wrists', on='pad', sides=6, rings=6) for q, r, m in (('0.25,1.42,-0.06 0.25,1.56,-0.09 0.27,1.68,-0.10', [0.055, 0.045, 0.034], 'leather:7c2c1c'), ('0.27,1.67,-0.10 0.30,1.78,-0.10 0.37,1.92,-0.07', [0.034, 0.025, 0.002], 'bone:b8aca4'), ('0.38,1.44,-0.08 0.43,1.56,-0.11 0.48,1.64,-0.12', [0.05, 0.04, 0.03], 'leather:7c2c1c'), ('0.48,1.635,-0.12 0.525,1.71,-0.11 0.58,1.82,-0.09', [0.03, 0.022, 0.002], 'bone:b8aca4'))]
    size(.88)
    with cloak('waist', 0.22, 0.42, 1.36, 0.24):
        full('cloth:8c1c1c', 3, 2); P('~-42,-3! 42,-3! 43,68! -43,68!', 'cloth:b08414', t=4, b=2); folds2(2, 68); nap(-40, 40, 0, 62, 'cloth:b08414', 60, 9, 26, 1.8, 1.2, .72, 1.3); [I2(q, 1.6, 'cloth:5c5038') for q in ('~42.4,-2 43.4,68',)]; I('-43,68.6 43,68.6', 1.8, 'cloth:4c1410'); [l1(f'{x},{y} {x+3},{y+3}', 1, 'cloth:c05040', 0.6) for y in (72,) for x in range(-46, 46, 7)]; [S2(f'~46.5,{y} 47,{y+8}', 2.5, .4, .4) for y in range(4, 70, 14)]

# ── Summoner Kanthin ────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth402', 'mage'):   # a violet robe over a brown stole worked in gold thread, at the throat, down both skirts, and round hem and cuffs
    V, B, G = 'flesh:5c18b8', 'flesh:4c2424', 'gold:e08a24'
    t_ = lambda q, w=3: TL(q, w, G); t2 = lambda q, w=3: TL2(q, w, G)
    with chest():
        X('torso', -4, 126, V, t=2); nap(-200, 200, 0, 110, V, 120, 11, 30, 2.6, 3, .72, 1.4); [S2(q, 7, .4, .5) for q in ('~34,20 40,50 32,100', '~54,6 58,34 48,60', '~70,20 74,50 60,96', '~98,30 92,60 96,104', '~130,20 126,60 134,104')]; [Z2(q, 1.35, 7) for q in ('~40,16 72,14 70,40 42,42',)]
        P2('~0,-4! 40,-4! 36,20 26,50 22,90 22,126! 0,126!', B, t=5, b=3); hang((-14, -4, 6, 15), 52, 118, 4); I2('~40,-4 36,20 26,50 22,90 22,126', 2, D(B, 0.5)); P2('~200,-4! 146,-4! 152,30 168,70 176,126! 200,126!', B, t=5, b=3); [S2(q, 6, .5, .6) for q in ('~160,30 180,56 200,60', '~156,20 176,40 200,42', '~176,70 184,90 186,120')]; I2('~146,-4 152,30 168,70 176,126', 2, D(B, 0.5))
        P2('~0,-6! 24,-6! 14,8 0,15!', 'flesh:c8906c', t=5.5, b=1); t2('~25,-6 14,9 0,16', 3.4)   # (his throat, and the necklace of thread under it)
        [t2(q, w) for q, w in (('~0,16 6,26 18,28 32,18 34,4 28,-2', 2.8), ('~8,26 14,18 24,14 26,20 19,22', 2.4), ('~0,24 8,34 20,34 30,26', 2.6), ('~0,42 7,34 6,28 0,24', 2.4), ('~0,60 6,48 16,42 26,40', 2.8), ('~0,60 4,46 9,40', 2.2), ('~0,34 4,38 0,46', 2), ('~14,34 18,44 14,50', 2.2))]
        [TL2(q, w, G) for q, w in (('~200,34 194,18 184,10 176,18 184,24 190,16', 2.6), ('~200,40 192,30 180,30 170,18 166,2', 2.8), ('~184,31 180,46', 2.4), ('~172,22 164,34', 2.4), ('~200,40 196,52', 2.4), ('~200,6 190,2 180,-2', 3), ('~192,32 190,44', 2))]
    with gown(off=0.02, flare=[(0, 0.012), (30, 0.006), (70, 0.014), (113, 0.05)], thick=0.014):
        X('gown', -4, 113, V, t=2); nap(-73, 73, 6, 96, V, 60, 12, 24, 2.6, 5, .7, 1.4); [S(q, 7, .45, .45) for q in ('~-20,30 14,40 50,32', '~10,60 40,66 70,58', '~-60,66 -30,72 -8,64', '~12,84 40,88 66,82')]; Z('~20,20 56,20 54,90 22,90', 1.3, 9)
        P('~4,-6! 72,-6! 66,12 37,20! 10,12', B, t=5, b=5, dome=True); S('~14,8 37,13 62,8', 6, .4, .5); X('gown', 97, 113, B, t=4, b=2); [(t_(f'~{x-15},108 {x-6},100 {x+4},108 {x+12},101', 2.6), t_(f'~{x-15},101 {x-6},109 {x+4},101 {x+12},108', 2.6)) for x in (-56, -26, 4, 34, 64)]; I('-73,97.6 73,97.6', 1.6, D(B, 0.5))
    with collar(lean=0.05, root=8): P('~-200,-8! -60,-5 -26,6! -26,12! -200,12!', B, t=4, b=3); P('~200,-8! 60,-5 26,6! 26,12! 200,12!', B, t=4, b=3); [I(f'~{s*200},-6 {s*60},-3 {s*27},7', 3, G) for s in (1, -1)]
    with belt(off=0.03):   # a sash wound twice, violet over brown, a chain of thread in front
        X('belt', 102, 118, V, t=4, b=3); X('belt', 117, 134, B, t=5, b=3); [S(f'~-200,{y} -60,{y+1.5} 60,{y-1} 200,{y}', 3.4, .45, .5) for y in (107, 112, 123, 129)]; [t_(q, 2.8) for q in ('~-34,125 -24,120 -14,130 0,121 14,130 24,120 34,125', '~-34,127 -24,131 -14,121 0,130 14,121 24,131 34,127')]
    with robe(wide=0.095):
        X('skirt', -4, 134, V, t=2); hang((38, 54, 72, 92, 112, 132, 150, 166, -38, -54, -72, -92, -112, -132, -150, -166), 20, 104, 7, .25, .5); nap(-200, 200, 0, 100, V, 130, 13, 40, 2.6, 2, .72, 1.4)
        P2('~18,-4! 60,-4! 92,-4 140,-4! 180,-4! 172,8 150,24 118,34! 96,32 74,20 50,8!', B, t=6, b=4); [S2(q, 6, .5, .6) for q in ('~30,0 60,10 96,24 124,24', '~56,-2 86,10 120,16 150,8', '~150,14 166,4 178,0')]; I2('~26,2 50,9 74,21 96,33 118,35 150,25 172,9', 1.6, D(B, 1.7))
        P2('~0,-4! 20,-4! 22,40 26,104! 60,108 100,106! 100,134! 0,134!', B, t=5, b=3); P2('~200,-4! 178,-4! 176,40 172,104! 140,108 98,106! 98,134! 200,134!', B, t=5, b=3); Z2('~26,98 100,100 172,98 172,106 100,108 26,106', 0.6, 5); hang((-12, 0, 12, 192, 184, -192, -184), -2, 60, 4); hang((40, 70, 100, 130, 160, -40, -70, -100, -130, -160), 110, 132, 6)
        [t2(q, w) for q, w in (('~18,34 16,44 9,52 5,54', 3), ('~3,55 14,55 16,60 12,72 4,82 0,90', 3.6), ('~4,56 7,66 6,76 12,88 14,96 9,106', 3.6), ('~16,60 13,58', 3), ('~3,55 6,64 2,76', 2.6), ('~16,72 12,82 16,90 20,100', 3), ('~3,103 8,99 6,94 2,95', 2.6), ('~0,114 8,104 22,122 36,116', 3.6), ('~20,100 28,108 38,109', 3), ('~8,104 14,110 24,111 34,106', 3))]
        [t2(q, w) for q, w in (('~22,122 48,116 72,107 86,108 90,116 84,121 80,116', 4), ('~96,104 100,114 108,124 116,118 112,108 122,107 146,118 168,126 178,124', 4), ('~104,103 98,116 92,124', 3))]
        [TL2(q, w, G) for q, w in (('~200,62 192,50 190,42 197,48', 3), ('~192,50 186,45 184,52 200,70', 3), ('~200,66 190,76 186,88 194,98 192,106', 3.4), ('~200,80 188,79 180,84', 3), ('~184,78 182,88', 2.6), ('~200,96 192,92 186,100 188,108 195,106 194,101', 3), ('~200,104 190,112 182,120 172,110', 3), ('~200,128 186,130 168,126', 4.6), ('~200,120 190,120 178,114', 3.4), ('~176,118 164,112', 3))]; I('-200,132.6 200,132.6', 2, D(B, 0.5))
    with boots(off=0.014): X('boot', 60, 156, 'leather:7c5428', t=2, b=3); [S(q, 6, .4, .4) for q in ('~-40,116 0,110 40,116', '~-36,126 0,120 36,126', '~-60,140 0,142 60,140')]; X('boot', 150, 156, 'leather:4c3018', t=4, b=2)

# ── What the wearers of WoW's own class sets have of their own ──────────────────────────────────────────────────────────────────
GLO = lambda q, w=4.4, m='glow:6cf010', u='cloth:245c10': (I2(q, w + 4, u), I2(q, w, m))
def patch(rim_):
    """A patch over the right eye, an amber lens in it, its thongs over the brow and under the ear."""
    with helm(off=0.016, snug=0.006):
        ST = 'leather:1c1210'; TL('~-46,140 -20,116 30,100 110,92 200,100 294,112', 6, ST); TL('~-58,150 -110,166 -200,150 -294,112', 6, ST); I('~-46,139 -20,115 30,99 110,91', 1.4, 'leather:5c4034'); O(-38, 146, 25, ST, ry=19); O(-38, 146, 20, rim_, ry=15); O(-38, 146, 16, 'black:1c0c04', ry=11.5); O(-38, 146, 14, 'gem:e07010', ry=9.6); I('~-46,142 -38,139 -31,141', 2.2, 'glow:ffd070'); [O(x, y, 2, 'silver:a08c68') for x, y in ((-60, 146), (-16, 146), (-38, 128))]
with suit('plate400', 'knight'):   # Ruul the Darkener: the Battlegear of Wrath in scarlet and gold, the axe blades silver; a scarlet cloak with a gold clasp and crest
    WR = recol((((215, 300, .15), (1, 1.75, 1.15)), ((25, 60, .42), (47, 1.35, 1.25))))
    borrow('plate203', ('shoulders', 'wrists', 'hands', 'waist', 'legs'), paint=WR); borrow('plate203', ('chest',), paint=recol((((215, 300, .15), (1, 1.75, 1.15)), ((25, 60, .2), (47, 1.5, 1.2))))); borrow('plate203', ('feet',), paint=recol((((215, 300, .15), (1, 1.75, 1.15)), ((15, 32, .2), (0, 2.4, .85)), ((25, 60, .42), (47, 1.2, 1.15)))))
    patch('gold:705028')
    with cloak('waist', 0.23, 0.42, 1.36, 0.14):
        R, G, OG = 'cloth:9c100c', 'gold:c89030', 'gold:c0641c'
        full(R, 3, 2); folds2(6, 72, (7, 19, 31, 42), 7); [S(f'~-34,{y} 0,{y+9} 34,{y}', 5, .3, .35) for y in (20, 30, 41)]; I2('~48,-3 48.5,74', 2.4, G)
        P('~-50,72! -28,73 -12,69 0,65 12,69 28,73 50,72! 50,83! -50,83!', D(OG, .72), t=4, b=2); TL('~-50,72 -28,73 -12,69 0,65 12,69 28,73 50,72', 2.6, G); I('-50,79 50,79', 1.6, G); P('~0,67! 9,72.5 0,78! -9,72.5', OG, t=6, b=3); [TL2(f'~{x},78 {x+6},73 {x+12},78', 1.8, G) for x in (14, 26, 38)]
        P('~-15,40! -9,46 0,43 9,46 15,40! 13,51 6,54 0,66! -6,54 -13,51', D(OG, .8), t=4, b=2); [TL(q, 2.6, G) for q in ('~-16,39 -9,46 0,43.5 9,46 16,39', '~-14,46 -8,51 0,48.5 8,51 14,46')]; TL2('~14,45 10,56 5,62', 2.2, G); TL2('~4,54 2,60 0,67', 2, G); O(0, 55, 2.2, 'gem:88b0d0', set='gold:705018')
        P('~-50,-4! 50,-4! 36,3 18,8 0,22! -18,8 -36,3', G, t=8, b=4); TL('~-50,1 -36,4 -18,9 0,23 18,9 36,4 50,1', 2.2, D(G, 1.3)); [S2(q, 3, .5, .5) for q in ('~34,-1 18,3 6,12', '~14,-3 8,4 3,14')]; P('0,4! 4,9! 0,16! -4,9!', 'gem:58a8d8', t=11, b=2)
with suit('plate401', 'knight'):   # Force-Commander Gorax: the Dreadnaught's Battlegear as WoW made it (plate205), and over it his own belt and cloak
    BN = 'bone:a89878'; spines('waist'); borrow('plate205', ('shoulders',), to='waist'); borrow('plate205', ('chest',), to='waist', paint=recol((((200, 262, .04), (225, .5, 1.5)),)))
    with belt(off=0.044):
        X('belt', 106, 135, 'leather:2c2018', t=4, b=3); [P(f'~{x-7.6},111! {x},109.5 {x+7.6},111! {x+7.6},130! {x},131.5 {x-7.6},130!', BN, t=6, b=4, dome=True) for x in range(-192, 200, 17) if abs(x) > 15]; [rim('belt', y, y + 4.6, 'leather:6c5438', 7) for y in (105, 131)]
        P('~-22,110! 22,110! 24,121 22,132! -22,132! -24,121', 'leather:30201c', t=6, b=3); O(0, 121, 13, 'silver:b8a8a0', ry=10); O(0, 121, 9, 'gem:9c1430', ry=6.6, set='black:14060a'); I('~-6,121 0,118 6,121', 1.6, 'cloth:e88098')
    with cloak('waist', 0.18, 0.31, 1.34, -0.12):
        full('cloth:30246c', 3, 2); P('~-30,-3! 30,-3! 27,40 24,64! 0,52 -24,64! -27,40', 'cloth:6c1830', t=2, b=9); Z('~-32,44 32,44 32,72 -32,72', .8, 9); folds2(6, 70, (7, 17, 27), 6)
        P2('~33,-3! 52,-3! 52,83! 37,83!', 'cloth:4c4a64', t=5, b=3); [(P2(f'~34,{y}! 43,{y+7} 51,{y}! 51,{y+6}! 43,{y+13} 35,{y+6}!', c, t=6, b=2), I2(f'~34,{y} 43,{y+7} 51,{y}', 1.3, 'cloth:9c98ac')) for i, y in enumerate(range(-8, 80, 9)) for c in ('cloth:6c5c74' if i % 2 else 'cloth:54607c',)]; TL2('~33,-3 37,83', 2.2, 'cloth:8c88a0')
        [(TL(f'~{-30-i},{y-2} -15,{y+7} 0,{y+17} 15,{y+7} {30+i},{y-2}', w, c)) for i, (y, w, c) in enumerate(((-5, 4, 'cloth:8c7c94'), (1, 3, 'cloth:3c1c48'), (6, 4, 'cloth:a490a4'), (12, 3, 'cloth:3c1428')))]
        X_ = [(-37 + i * 9.25) for i in range(9)]; P(' '.join(f'{x-4.6:.1f},76 {x:.1f},{69 if abs(x) > 1 else 63}' for x in X_) + ' 41.6,76 50,76 50,80 -50,80', 'cloth:b8a094', t=4, b=1); I('-50,70 -40,70.5', 1.5, 'cloth:b8a094'); X_; I('-50,82 50,82', 2, 'cloth:8c8498')
with suit('cloth403', 'mage'):   # Shadowlord Deathwail: the Nemesis Raiment in black crimson and flame, its serpents' throats alight; his arms bare but for a strap
    DR = recol((((60, 85, .3), (352, 1.7, .84)), ((85, 170, .2), (351, 1.12, .85)), ((255, 290, .4), (29, 1.05, 1.12)), ((300, 350, .03), (None, .35, .66)), ((35, 62, .08), (None, .3, .8))))
    borrow('cloth243', ('chest',), paint=DR, keep=lambda p: isinstance(p, dict) or p.where != 'gown')
    SR = recol((((62, 104, .3), (46, 1.2, 1.15)), ((104, 170, .2), (16, 1.0, 1.5)), ((255, 290, .4), (356, 1.0, .78)), ((300, 350, .03), (276, 1.5, .92)), ((35, 62, .14), (20, 2.9, .95))))
    borrow('cloth243', ('shoulders',), to='wrists', paint=SR, air=lambda h: recol((((62, 102, .3), (44, 1.0, 1)),))(h))
    spines('wrists')
    with on('wrists', sleeves(off=0.014)): X('arm', 38, 47, 'leather:1c100c', t=5, b=3); I('-73,39 73,39', 1.3, 'leather:54382c'); [I(f'{x},38 {x},47', 2.2, 'silver:8c8c8c') for x in (8, 37, 60, -40)]
    with belt(off=0.118):
        G = 'gold:a87420'; X('belt', 107, 134, 'leather:5c3414', t=4, b=3); [rim('belt', y, y + 5.6, 'gold:7c6c20', 7) for y in (105, 130)]; [TL(f'~{x-13},126 {x-6},115 {x+3},116 {x+9},124 {x+16},126', 2.4, G) for x in range(-188, 200, 27) if abs(x) > 20]; [TL(f'~{x-13},115 {x-4},126 {x+5},125 {x+13},115', 2, D(G, .8)) for x in range(-188, 200, 27) if abs(x) > 20]
        P2('~14,111! 26,113 30,120 26,127 14,130!', G, t=7, b=3); P('~-15,113! 0,109 15,113! 15,128! 0,132 -15,128!', 'gold:4c5c24', t=8, b=3); P('0,112! 10,121! 0,129! -10,121!', 'gem:30c070', t=11, b=2)
with suit('cloth404', 'mage'):   # Grillok "Darkeye": the shoulders and kilt of the Five Thunders (cloth261); over his bare chest an open leather jerkin, bands on his arms, gilt-toed sandals
    borrow('cloth261', ('shoulders',), to='wrists'); patch('leather:2c1c14'); borrow('cloth261', ('legs',)); L, DK, G = 'leather:40220f', 'leather:1e120c', 'gold:a88c40'
    with on('waist', chest(off=0.024)):
        P2('~30,-6! 78,-6! 84,16 80,48! 88,84 84,126! 0,126! 0,92! 14,84 24,74! 34,60 32,30!', L, t=5, b=3); P2('~200,-6! 100,-6! 104,14 122,28! 152,20 178,24 184,44! 184,84! 160,88 130,88 84,84! 84,126! 200,126!', L, t=5, b=3); TL2('~30,-6 32,30 34,60 24,74 14,84 0,92', 3.2, D(L, 1.7)); TL2('~78,-6 84,16 80,48 88,84', 2.6, D(L, .5)); TL2('~100,-6 104,14 122,28 152,20 178,24 184,44 184,84 160,88 130,88 88,84', 2.6, D(L, 1.6))
        [TL2(q, 2.2, 'leather:7c3418', 1.2) for q in ('~40,4 48,18 42,32 52,46 46,60', '~62,2 66,18 58,30 68,44', '~40,74 54,84 46,96 60,106', '~70,92 60,100 72,112', '~196,-2 180,10 160,8', '~196,8 180,16', '~192,40 188,60 194,80', '~120,96 140,104 160,98 180,108')]; [S2(q, 5, .5, .4) for q in ('~56,20 60,60 54,100', '~150,96 154,120', '~118,2 140,12 170,6')]
        I('200,50 200,52', 4, 'silver'); P('~186,58! 214,58! 214,64! 186,64!', DK, t=7, b=1)
    with form(*[' '.join(f'{x*w:.3f},{y},{z-abs(x)**2*.05:.3f}' for x in np.linspace(-1, 1, 7)) for w, y, z in ((.13, .97, .30), (.135, .91, .315), (.13, .85, .325), (.12, .79, .33))], slot='waist', on='chest', both=False, thick=0.025, step=(10, 10), rise=0.4): P('~-50,-2! 50,-2! 48,82! -48,82!', DK, t=5, b=3); I('0,8 26,40 0,72 -26,40', 6, 'gold:8c7440', closed=True); I('0,24 13,40 0,56 -13,40', 3, 'gold:5c4c28', closed=True); I2('48,-1 46,81', 3, D(L, 1.6)); [O2(38, y, 3, 'gold:8c7440') for y in (12, 68)]
    with form(*[' '.join(f'{x*.17:.3f},{y},{.292-abs(x)**2*.05:.3f}' for x in np.linspace(-1, 1, 7)) for y in (1.13, 1.08, 1.03)], slot='waist', on='chest', both=False, thick=0.022, step=(10, 10), rise=0.4): P('~-51,-3! 51,42! 51,83! -51,40!', DK, t=5, b=4); P('~51,-3! -51,42! -51,83! 51,40!', DK, t=6, b=4); I2('~49,3 -49,45', 2, D(L, 1.5)); [(P(f'~{x-9},22! {x+9},22! {x+9},60! {x-9},60!', 'silver:c8b490', t=9, b=2), P(f'~{x-5},30! {x+5},30! {x+5},52! {x-5},52!', DK, t=9, b=1)) for x in (-28, 28)]
    with on('waist', belt(off=0.118)):
        X('belt', 106, 134, 'leather:7c5c30', t=5, b=3); [rim('belt', y, y + 6, G, 8) for y in (104, 130)]; [(O(x, 121, 11, D(G, .8), ry=8.4), O(x, 121, 8, 'leather:a04820', ry=5.8)) for x in (0, 27, -27)]; [P2(f'{x},112! {x+20},112! {x+10},128!', 'horn:c89458' if i % 2 else 'horn:7c4c84', t=6, b=2) for i, x in enumerate(range(42, 196, 16))]; [O2(x, 121, 3, 'gem:78a8b0') for x in (76, 124, 172)]
    with on('waist', sleeves(off=0.012)): X('arm', 34, 46, DK, t=5, b=3); [I(f'-73,{y} 73,{y}', 1.3, 'leather:4c3020') for y in (35, 45)]; [I(f'{x},34 {x},46', 2.4, 'silver:a89c8c') for x in (12, 37, 60, -34)]
    with bracers(off=0.018):
        X('fore', 58, 100, 'leather:7c4c28', t=4, b=3); [(I(f'-73,{y} 73,{y}', 3.4, c), I(f'-73,{y+2} 73,{y+2}', 1.2, D(c, .45))) for y, c in ((60, 'leather:b07838'), (65, 'leather:6c3c5c'), (69, 'leather:a06c34'), (90, 'leather:a06c34'), (94, 'leather:6c3c5c'), (98, 'leather:b07838'))]
        [P(f'~{x},73! {x+11},76! {x+7},87! {x-5},84!', 'bone:b8a070', t=7, b=3, dome=True) for x in range(-72, 74, 13)]; O(37, 79, 17, 'gold:c0a068', ry=15); O(37, 79, 13, 'leather:3c2440', ry=11.5); O(37, 79, 10, 'leather:c0481c', ry=8.4); P('37,73! 45,84! 29,84!', 'glow:f08828', t=9, b=1)
    with boots(off=0.014):
        X('boot', 104, 118, 'leather:5c2814', t=5, b=3); I('-66,106 66,106', 1.6, 'leather:a06030'); P('~-12,110! 12,110! 26,132! -26,132!', 'leather:5c2814', t=5, b=3); P2('~34,116! 48,116! 50,150! 34,150!', 'leather:6c3018', t=5, b=3); [S2(q, 5, .4, .4) for q in ('~40,120 44,146', '~4,114 14,130')]; X('boot', 146, 156, 'leather:3c1c10', t=5, b=2)
        P('~-42,134! 0,127 42,134! 50,156! -50,156!', 'gold:a08430', t=8, b=6, dome=True); TL('~-42,134 0,127 42,134', 2.6, 'gold:c8ac54'); Z('~-14,134 14,134 12,144 -12,144', 1.4, 4)
def fel(m, e, teal, back=True):
    """The tabard with a fel rune alight on breast and back: Val'zareq's, Gorlunk's and Bloodleaf's."""
    X('torso', -4, 126, m, t=2, b=2); [S2(q, 6, .35, .4) for q in ('~20,70 24,96 16,122', '~48,66 44,92 50,120', '~150,60 146,90 152,120', '~184,72 180,100 186,122')]; nap(-200, 200, 60, 122, m, 50, 21, 22, 2.4, 3, .75, 1.3)
    P2('~12,14! 34,2 56,14! 58,34 46,50! 20,54! 8,36', teal, t=2.4, b=8); P2('~188,14! 166,2 144,14! 142,34 154,50! 180,54! 192,36', teal, t=2.4, b=8)
    [P2(q, e, t=4, b=2) for q in ('~62,-6! 70,-6! 72,24 60,60 56,92 60,126! 52,126! 48,92 52,58 63,24!', '~132,-6! 124,-6! 126,24 140,60 144,92 140,126! 148,126! 152,92 148,58 135,24!')]
    [P2(q, e, t=4, b=2) for q in ('~0,20! 18,16 30,-6! 25,-6! 14,11 0,14!', '~200,8! 176,4 166,-6! 172,-6! 184,1 200,3!')]
    [GLO(q, w) for q, w in (('~18,14 9,26 11,40 24,50 40,48 51,36 52,20 46,8', 5), ('~29,50 31,58 26,68', 4.6), ('~10,68 20,66 27,69', 4.4), ('~182,14 191,26 189,40 176,50 160,48 149,36 148,20 154,8', 5), ('~171,50 169,58 174,68', 4.6), ('~190,68 180,66 173,69', 4.4), ('~42,20 40,32 32,38', 2.4), ('~158,20 160,32 168,38', 2.4))]
def panels(m, e, to=62, w=30, **k):
    """That tabard's tails, before and behind."""
    with on('legs', robe(wide=0.05, fold=0.012, **k)):
        for s in (0, 1):
            F_ = lambda q: (' '.join(('~' if a[0] == '~' else '') + (lambda x, y: f'{200 - float(x):g},{y}')(*a.lstrip('~').split(',')) for a in q.split())) if s else q
            P2(F_(f'~0,-4! {w},-4! {w+7},{to}! 0,{to+3}!'), m, t=5, b=2); P2(F_(f'~{w-8},-4! {w},-4! {w+7},{to}! {w-2},{to+1}!'), e, t=6, b=2); [S2(F_(q), 5, .4, .45) for q in (f'~6,2 9,{to/2} 7,{to-2}', f'~16,-2 17,{to/2} 22,{to-2}')]; I2(F_(f'0,{to+1.6} {w+7},{to-1}'), 1.8, D(m, .5))
with suit('cloth405', 'mage'):   # Chancellor Bloodleaf: the Vestments of Transcendence in crimson, mauve and olive gold, a violet tabard with the fel rune over them
    CR = lambda x: recol((((170, 250, .5), (47, .85, .42)), ((165, 250, .12), (350, 1.0, .75)), ((100, 170, .3), (355, 1.1, .75)), ((8, 24, .12), (351, 1.7, .74)), ((25, 60, .3), (52, .95, .82))))(x)
    BL_ = recol((((180, 199, .55), (None, 1, 1)), ((170, 250, .5), (355, .95, .62)), ((165, 250, .12), (330, .7, .62)), ((100, 170, .3), (355, 1.1, .7)), ((24, 60, .3), (356, 1.5, .62))))
    borrow('cloth223', ('head',), paint=recol((((100, 250, .3), (56, .85, .7)), ((25, 60, .3), (356, 1.5, .66)))), air=lambda h: h)
    borrow('cloth223', ('shoulders',), paint=BL_, air=lambda h: h, keep=lambda p: (p.get('on') if isinstance(p, dict) else p.on) != 'chest')
    size(.7, (.25, 1.24, 0)); SK = recol((((205, 225, .85), (30, .8, .5)), ((170, 250, .6), (58, .85, .78)), ((165, 204, .2), (62, 1.6, .8)), ((20, 41, .6), (356, .82, .84)), ((8, 24, .12), (353, 1.3, .62)), ((25, 60, .3), (56, 1.05, .74)), ((100, 170, .3), (355, 1.0, .8))))
    borrow('cloth223', ('chest',), paint=SK, keep=lambda p: isinstance(p, dict) or p.where == 'skirt'); borrow('cloth223', ('chest',), paint=recol((((185, 200, .7), (12, .55, .45)), ((165, 200, .2), (50, 1.7, .85)), ((100, 170, .3), (354, 1.0, 1.3)), ((25, 60, .3), (352, 1.0, .6)), ((8, 24, .12), (340, 1.2, .7)))), keep=lambda p: not isinstance(p, dict) and p.where == 'gown')
    borrow('cloth223', ('wrists',), paint=recol((((170, 200, .6), (55, .95, .85)), ((140, 180, .3), (354, 1.0, 1.7)), ((25, 60, .15), (342, 1.1, .62))))); borrow('cloth223', ('waist',), paint=recol((((200, 215, .3), (36, .8, 1.0)), ((140, 200, .3), (58, .9, .8)), ((25, 60, .3), (354, 1.25, .72)))))
    with robe(wide=0.063, fold=0.025, rise=0.28): X('skirt', 116, 134, 'cloth:6c4048', t=4, b=3); hang(range(-190, 200, 20), 117, 133, 4); I('-200,117.4 200,117.4', 2, 'cloth:a07c80'); X('skirt', 127, 134, 'cloth:a88470', t=5, b=2); I('-200,127.6 200,127.6', 1.4, 'cloth:4c2c30')
    with chest(off=0.024): fel('flesh:3a2648', 'flesh:1c5054', 'flesh:46463c')
    with boots(off=0.014): X('boot', 60, 156, 'leather:4c0c18', t=2, b=3); [S(q, 6, .4, .4) for q in ('~-40,116 0,110 40,116', '~-36,126 0,120 36,126')]; X('boot', 150, 156, 'leather:240810', t=4, b=2)

# ── The fel orcs' iron ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def spiked(slot='wrists'):
    """Drillmaster Zurok's and Smith Gorlunk's shoulders: a high ridge by the neck, a broad iron slope lined twice in red, great blunt spikes of bone."""
    ST, RD, BN = 'steel:525c6c', 'leather:7c2c24', 'bone:ccb098'
    with form(ar(.27, 1.66, 1.06, .20, sq=.7), ar(.30, 1.60, 1.00, .27, sq=.7), ar(.42, 1.46, .98, .31, sq=.7), ar(.57, 1.30, .98, .29, sq=.75), ar(.70, 1.12, .96, .20, sq=.8), slot=slot, thick=0.03, step=(9, 9), rise=0.7):
        o = '~-46,-3! 46,-3! 50,22 50,56! 40,72! 14,82! -14,82! -40,72! -50,56! -50,22'; P(o, ST, t=5, b=4); P('~-46,-3! 46,-3! 50,18! 46,16 -46,16 -50,18!', 'steel:8490a0', t=8, b=5); [scr(-44, 24, 44, 68, 'steel:747a84', 26, 5, 9, .5)]
        [(TL(q, 3.6, RD), I(q, 1, 'leather:a8504c')) for q in ('~-49,14 -30,12 30,12 49,14', '~-46,25 -28,23 28,23 46,25')]; edge('~-50,24 -49.5,56 -39,71 -14,81 14,81 39,71 49.5,56 50,24', 4.4, RD, 1.5); I('~-44,54 -35,65 -12,74 12,74 35,65 44,54', 2.4, 'steel:24262c')
        [ring(x, y, 12, 'steel:2c2e34', 1.8, 10) for x, y in ((-30, 46), (0, 52), (31, 46))]; [O(x, y, 2, 'steel:8c929c') for x, y in ((-40, 34), (-14, 32), (14, 32), (40, 34), (-20, 68), (20, 68), (-44, 48), (44, 48))]; Z('~-24,28 24,28 26,48 -26,48', 1.35, 9); [Z(f'~{x-10},48 {x+10},48 {x+12},62 {x-12},62', .65, 5) for x in (-30, 0, 30)]
    [horn(q, [0.10, 0.098, 0.066, 0.006], BN, slot=slot, on='pad', sides=5, rings=6) for q in ('0.46,1.36,0.21 0.55,1.37,0.29 0.63,1.36,0.36 0.71,1.35,0.42', '0.58,1.29,0.0 0.70,1.33,0.0 0.80,1.36,0.0 0.89,1.40,0.0', '0.46,1.36,-0.21 0.55,1.38,-0.29 0.63,1.38,-0.36 0.71,1.38,-0.42')]
with suit('plate402', 'knight'):   # Drillmaster Zurok: a glowing breast band over bare skin, navy plate lit red-orange, a leopard's hide for a cloak
    NV, OR, RD, HOT = 'steel:20284c', 'steel:c43c14', 'leather:6c1c20', 'steel:f06820'
    spiked(); spines('waist')
    with on('wrists', chest(off=0.022)):
        P2('~68,-6! 200,-6! 200,122! 78,122! 74,84 80,56 66,28', NV, t=4, b=3); [I2(q, 1.8, 'steel:5c688c') for q in ('~120,10 134,40 130,80', '~176,8 172,40 182,74')]; [S2(q, 7, .45, .4) for q in ('~150,10 154,50 146,90', '~190,20 188,70')]; P2('~200,88! 140,92 78,88! 78,122! 200,122!', 'cloth:541418', t=5, b=3); TL2('~78,88 140,92 200,88', 2.4, 'steel:44507c')
        P2('~22,-6! 32,-6! 36,34! 26,34!', 'leather:241814', t=5, b=2); I2('~27,-6 31,34', 1.2, 'leather:5c4438')
        P2('~0,34! 14,30 40,28 70,34! 74,58! 40,64 12,64 0,60!', OR, t=6, b=5); P2('~8,38! 34,34 62,38! 62,52! 34,56 12,54!', HOT, t=7, b=8); [S2(q, 4, .5, .6) for q in ('~18,34 20,48 16,60', '~38,30 42,46 38,62', '~56,32 60,46 56,60')]; S('~0,34 0,60', 4, .6, .3); TL2('~0,34 14,30 40,28 72,34', 2.6, 'steel:e8a070'); TL2('~0,61 12,65 40,65 74,59', 2.8, 'steel:5c1410')
        P2('~0,68! 40,70 70,66! 64,92! 48,104! 0,106!', D(OR, .62), t=5, b=4); Z2('~0,72 34,74 30,96 0,98', 1.7, 7); TL2('~0,107 48,105 64,93 70,66', 3.2, 'steel:3c4468'); [O2(x, y, 1.7, 'steel:9098b0') for x, y in ((14, 106), (34, 105), (56, 98), (66, 82))]; P2('~0,108! 50,106 76,96! 78,126! 0,126!', 'cloth:5c161c', t=3, b=2)
    with on('wrists', sleeves(off=0.012)): P('~50,-4! 73,-4! 73,34! 60,30!', NV, t=4, b=3); P('~-73,-4! -50,-4! -58,30! -73,34!', NV, t=4, b=3)
    with belt(off=0.044):
        GR = 'leather:2c3a34'; X('belt', 106, 135, GR, t=4, b=4); [I(f'-200,{y} 200,{y}', 2, c) for y, c in ((107.5, 'leather:6c7c70'), (110, 'leather:141c18'), (131, 'leather:141c18'), (133.6, 'leather:5c6c60'))]; [P2(f'~{x},104! {x+7},104! {x+7},137! {x},137!', 'silver:b4b89c', t=7, b=3) for x in (44, 150)]; [TL(q, 3.4, 'silver:c8ccb0') for q in ('~-26,112 -12,110 -6,120 -12,130 -26,129', '~26,112 12,110 6,120 12,130 26,129', '~-10,113 0,118 10,113', '~-10,128 0,123 10,128', '~-26,112 -30,120 -26,129', '~26,112 30,120 26,129')]
    with gloves(flare=GDRUM, thick=0.02):
        X('hand', 98, 173, 'leather:2a1a28', t=2); fingers('black:100a10'); P('~4,112! 37,106 70,112! 66,128 37,134 8,128', 'leather:5c1c1c', t=5, b=4, dome=True); X('hand', 60, 106, NV, t=3.5, b=3); P('~8,62! 66,62! 70,84 64,106! 10,106! 4,84', OR, t=4, b=9); P('~20,66! 54,66! 56,88 50,100! 24,100! 18,88', HOT, t=5, b=11)
        [(TL(f'~-73,{y+1} 0,{y+1} 37,{y-2} 73,{y+1}', 2.6, 'steel:7c84a8'), TL(f'~8,{y} 37,{y-2} 66,{y}', 2.6, 'steel:f0a070')) for y in (60.5, 67, 74)]; rim('hand', 100, 107, 'steel:3c446c', 6); [O(x, 88, 2, 'steel:8c94b0') for x in (-50, -24)]
    with hips(): X('torso', 118, 178, NV, t=2); P('~-15,124! 15,124! 9,160 0,177! -9,160', 'cloth:34203c', t=5, b=4); P2('~22,132! 60,126 104,130! 104,177! 40,177! 26,160', D(OR, .5), t=5, b=5); Z2('~40,140 90,138 86,166 50,170', 1.4, 8); TL2('~22,131 26,160 40,177', 2.6, 'steel:4c5c8c'); seat(NV, 'steel:4c5880'); [O2(x, 150, 2.6, 'steel:58607c') for x in (74, 98)]; [I2('~34,140 48,166', 5, 'black:0c0c14')]
    with legs():
        X('leg', -4, 88, NV, t=2); P('~26,-4! 58,-4! 56,30 42,46! 24,40 20,18', D(OR, .5), t=4, b=7); P('~-9,2! 0,-2 11,2! 13,30 8,46! -6,46! -10,30', OR, t=5, b=8); I('~1,0 2,24 1,44', 4, HOT); I('~1,6 2,24 1,40', 1.6, 'steel:ffb060'); [S(q, 5, .5, .5) for q in ('~-20,38 0,46 20,38', '~-24,10 -16,30 -24,44')]; [TL(q, 2.4, 'steel:4c5c8c') for q in ('~-16,-2 -18,26 -10,46', '~20,-2 20,20 25,42 42,48')]
    with boots(flare=[(46, 0.03), (62, 0.034), (76, 0.012), (92, 0.004), (150, 0)]):
        X('boot', 62, 156, RD, t=2, b=3); [S(q, 6, .4, .35) for q in ('~-30,78 -26,100', '~34,76 30,104', '~-30,112 0,108 30,112')]; Z('~20,74 50,74 46,100 24,100', 1.3, 7); P('~-66,56! -44,60! -44,68! -66,66!', 'black:14100e', t=5, b=2); P('~66,56! 44,60! 44,68! 66,66!', 'black:14100e', t=5, b=2); X('boot', 141, 156, 'leather:2c2040', t=4, b=3); zig(139, 6, 'leather:4c3050', n=11, a=-66, z=66, h=-4, seed=4); [S(q, 6, .4, .4) for q in ('~-34,122 0,117 34,122', '~-30,132 0,127 30,132')]; Z('~-16,84 16,84 18,112 -18,112', 1.3, 7)
        P('~-38,44! 0,40 38,44! 42,62! 28,76! 0,82 -28,76! -42,62!', NV, t=8, b=5); P('~-22,50! 0,48 22,50! 16,70 0,76! -16,70', OR, t=9, b=10); I('~0,46 1,62 0,76', 4, HOT); I('~0,52 1,62 0,70', 1.6, 'steel:ffb060'); edge('~-38,44 0,40 38,44 42,62 28,76 0,82 -28,76 -42,62 -38,44', 3, 'steel:44588c', 1.5)
    with cloak('waist', 0.19, 0.30, 1.36, -0.12):
        H_ = 'leather:b8741c'; full(H_, 3, 2, pat=('fur', 7)); Z('~-22,10 22,10 24,60 -24,60', 1.25, 9); folds2(8, 66, (9, 26), 6)
        [(O2(x, y, r, 'leather:7c3814', ry=r * 1.7, t=2), O2(x, y, r * .5, 'leather:a86420', ry=r, t=2)) for x, y, r in ((16, 26, 3.6), (22, 42, 4.4), (15, 56, 4), (28, 60, 4.6))]; [TL2(q, 3, 'leather:8c4014', 1.1) for q in ('~14,34 24,33 28,38', '~12,46 13,50 20,51')]; [I(f'~{s*x},{y} {s*(x+1.6)},{y+2.6}', 1.8, 'leather:5c3414') for x, y in ((3, 28), (5, 36), (3, 44), (6, 52), (3, 60), (8, 22)) for s in (1, -1)]
        P2('~42,-3! 52,-3! 52,83! 41,83!', 'leather:a87c4c', t=5, b=4, pat=('fur', 4)); zig(72, 7, 'leather:4c2c10', n=30, a=-52, z=52, h=4, seed=2); fringe('p', -51, 50, 73, 9, 'leather:c8a464', 4, 6); P('~-52,-4! 52,-4! 46,8! 34,10 24,20! 12,12 0,24! -12,12 -24,20! -34,10 -46,8!', 'leather:7c4c10', t=7, b=3); TL('~-50,8 -34,11 -24,21 -12,13 0,25 12,13 24,21 34,11 50,8', 2, 'leather:c48c30'); [O2(x, 5, 1.8, 'leather:3c2008') for x in (14, 34)]
with suit('plate403', 'knight'):   # Smith Gorlunk: the same shoulders over a violet tabard, dark crimson plate with red filigree
    CR, FI, SH_ = 'steel:44182a', 'glow:b81810', 'steel:a88c94'; fi = lambda q, w=2.6: (I2(q, w + 3, 'steel:4c0c10'), I2(q, w, 'cloth:d02418'))
    spines('waist'); borrow('plate402', ('wrists',), keep=lambda p: (p['on'] if isinstance(p, dict) else p.where[:4]) in ('pad', 'form'))
    with on('wrists', chest(off=0.022)):   # his tabard is cut to a deep V, the rune down either side of it
        M, TL_, Y = 'cloth:40304c', 'cloth:1c5460', 'cloth:6c6068'; q_ = '~26,-6! 70,-6! 76,16 72,50! 84,72 82,126! 0,126! 0,50! 12,40 24,18'
        P2(q_, M, t=3, b=2); P2('~200,-6! 118,-6! 122,20 130,50! 82,72! 82,126! 200,126!', M, t=3, b=2); P2('~26,-6! 62,-6! 60,30 50,58! 24,60! 0,62! 0,50! 12,40 24,18', Y, t=4, b=6); nap(-200, 200, 66, 122, M, 46, 31, 22, 2.4, 3, .75, 1.3)
        [TL2(q, w, TL_) for q, w in (('~28,-6 26,20 14,42 0,52', 4), ('~58,-6 64,20 58,52 66,80 62,126', 4), ('~146,-6 138,30 146,70 142,126', 4))]; TL2('~33,-6 31,22 18,47 0,58', 2.4, 'cloth:8c8088'); P2('~200,-6! 150,-6! 146,20 160,46! 200,44!', Y, t=4, b=7)
        [GLO(q, w) for q, w in (('~42,-4 44,10 52,22 44,36 38,44', 5), ('~34,46 20,52 12,62 22,68', 4.4), ('~38,44 48,56 34,62 24,58', 3.8), ('~0,66 14,66', 3.4), ('~182,-4 166,2 164,14 172,24 172,40', 5), ('~160,44 172,41 186,45', 4.6), ('~188,4 178,8', 3))]; [S2(q, 6, .4, .4) for q in ('~22,72 26,98 18,122', '~48,70 46,98 52,122', '~170,56 174,90 166,120')]; TL2('~70,-6 76,16 72,50 82,72', 2, D(M, 1.6))
    with on('wrists', sleeves(off=0.014)): X('arm', 27, 50, D(CR, 1.3), t=5, b=4); zig(29, -5, D(CR, 1.6), n=7, a=-73, z=73, h=-4, seed=3); Z('~20,30 56,30 56,46 20,46', 1.7, 6); [TL(f'-73,{y} 73,{y}', 2.4, 'steel:7c3440') for y in (30, 49)]; [I(q, 2.2, 'cloth:d02418') for q in ('~-20,34 -10,42 0,36 4,46', '~-60,36 -46,44 -36,38')]
    with on('hands', bracers(off=0.024, flare=[(46, 0.045), (58, 0.03), (76, 0.004), (100, 0.0), (113, 0.004)], thick=0.02)):
        X('fore', 52, 113, CR, t=3, b=3); P('~8,70! 37,64 66,70! 70,92 62,110! 12,110! 4,92', SH_, t=4, b=11); [TL(f'~-73,{y} 0,{y} 37,{y+6} 73,{y}', 3, m) for y, m in ((53, 'steel:844450'), (59, 'steel:5c2430'), (66, 'steel:9c6870'))]; [I(q, w, 'cloth:d02418') for q, w in (('~10,62 24,66 37,71 50,66 64,62', 3), ('~-62,74 -52,70 -44,80 -54,88 -62,82', 2.4), ('~-34,72 -24,80 -34,88 -22,96 -32,104', 2.4), ('~-14,74 -6,84 -14,94', 2.4))]; [O(x, y, 3, 'steel:a86450') for x, y in ((-48, 96), (-20, 88))]; TL('-73,109 73,109', 3.4, 'steel:6c3440')
    with gloves(off=0.012): P('~2,100! 72,100! 72,122! 58,130! 37,134 16,130! 2,122!', CR, t=5, b=4); TL('~2,122 16,130 37,134 58,130 72,122', 2.2, 'steel:6c3440'); Z('~20,104 54,104 50,122 24,122', 1.5, 5); X('hand', 98, 106, CR, t=4, b=3)
    with belt(off=0.044):
        X('belt', 106, 135, 'steel:180c10', t=4, b=4); rim('belt', 104, 110, 'steel:8c8084', 7); rim('belt', 131, 136, 'steel:4c2c34', 7); [(fi(f'~{x},121 {x+8},115 {x+20},119 {x+32},115 {x+40},121 {x+32},126 {x+20},123 {x+8},127 {x},121', 2.4)) for x in (16, 62, 108, 154)]; P2('~10,106! 14,106! 14,134! 10,134!', 'silver:a8a0a0', t=8, b=2); O(0, 121, 7, 'gem:c01810', set='steel:3c1c20', ry=10)
    with hips(): X('torso', 118, 178, CR, t=2); seat(CR, 'steel:5c3040'); P2('~40,130! 106,126! 106,170! 70,178! 44,160', D(CR, .7), t=5, b=4); [fi(q, 2.8) for q in ('~50,136 62,150 54,162 70,170', '~66,132 80,142 72,154 88,164', '~100,132 90,146 100,160', '~126,140 138,152 128,166')]; TL2('~40,130 44,160 70,178', 2.6, 'steel:744050')
    with legs(): X('leg', -4, 88, CR, t=2); P('~-14,0! 12,0! 14,28 8,50! -8,50! -16,28', SH_, t=3, b=12); [S(q, 6, .5, .4) for q in ('~22,0 26,24 18,46', '~-26,4 -22,30', '~-24,46 0,54 24,46')]; I('~-12,48 -4,54 0,50 4,54 10,48', 3, 'cloth:d02418'); X('leg', 40, 47, 'cloth:6c1018', t=2, b=3); P('~-12,38! 12,38! 10,60! -10,60!', SH_, t=4, b=9); P('~-6,46! 0,48 6,46! 0,56!', 'cloth:d02418', t=6, b=2)
    with boots(flare=[(46, 0.05), (58, 0.04), (72, 0.012), (90, 0.002), (150, 0)], thick=0.022):
        BR_ = 'leather:4c1c22'; X('boot', 48, 156, BR_, t=2, b=3); P('~-10,82! 10,82! 14,112 8,128! -8,128! -12,112', SH_, t=3, b=10); [TL(f'~-66,{y+a} -30,{y} 0,{y+b} 30,{y} 66,{y+a}', 3, m) for y, a, b, m in ((49, -2, 5, 'leather:7c4c48'), (57, -2, 6, 'leather:54302e'), (66, -2, 8, 'leather:643c3c'))]; [S(q, 7, .5, .4) for q in ('~-34,76 -30,110', '~38,76 32,112', '~-34,130 0,122 34,130', '~54,60 52,110')]; I('~-9,92 -3,98 0,94 3,98 9,92', 2.6, 'cloth:c02018'); [I(q, 2, 'cloth:8c1814') for q in ('~22,80 30,90 22,102', '~-24,80 -30,92 -22,102')]; X('boot', 150, 156, D(BR_, .4), t=4, b=2); TL('~-46,142 0,132 46,142', 2.4, D(BR_, 1.7))
    panels('cloth:40304c', 'cloth:1c5460', 60, 32)
with suit('plate404', 'knight'):   # Warlord Morkh: crimson and wine plate, bulging red shoulders stuck with horns, two barbed arcs over his head
    M, DK, HI, RD, CM = 'steel:7c1c3c', 'steel:2c0a1c', 'steel:c06078', 'steel:b01c14', 'bone:d8bc94'; hi = lambda *q, w=3: [TL2(x, w, HI, 1.25) for x in q]; dk = lambda *q: [P2(x, DK, t=3, b=3) for x in q]
    with on('wrists', chest()):
        X('torso', -4, 126, M, t=2); dk('~20,68! 70,56! 66,66! 24,80!', '~14,88! 64,76! 62,86! 18,100!', '~10,108! 60,96! 60,106! 12,120!', '~200,20! 170,30 150,50! 156,60! 178,42 200,34!', '~200,46! 176,54 154,78! 160,88! 180,68 200,60!', '~200,74! 180,82 164,104! 172,112! 200,90!', '~120,20! 134,40 132,70! 124,70! 122,44!')
        hi('~18,66 40,62 72,52', '~14,86 40,80 66,72', '~10,106 36,100 62,92', '~200,17 170,27 146,50', '~200,43 176,51 150,76', '~200,71 180,79 160,102', '~96,20 104,60 98,110', '~116,16 132,38 134,72')
        P2('~0,50! 14,56 30,44! 72,38! 70,6! 78,-6! 34,-6! 32,14 16,30 0,32!', D(RD, 1.05), t=6, b=6); P2('~0,38! 18,36 40,14! 46,-6! 76,-6! 66,18! 74,34! 44,40 22,50 0,44!', CM, t=7, b=6); Z2('~40,14 66,12 62,32 40,34', 1.25, 6); [S2(q, 4, .4, .5) for q in ('~50,2 46,22 26,40', '~64,6 58,24')]; P('~-13,38! 0,34 13,38! 10,48 0,60! -10,48', RD, t=9, b=4); I2('~0,40 6,42 4,50 0,54', 2, D(RD, .4)); TL2('~0,62 10,70 22,82', 3, CM); TL2('~4,58 20,54 30,46', 2.6, HI)
        P2('~200,-6! 150,-6! 160,6 200,10!', CM, t=6, b=4); I2('~150,-4 160,7 200,11', 2, D(CM, .5))
    with on('wrists', sleeves()): X('arm', -4, 60, M, t=2); [(P(f'~-73,{y}! 0,{y} 37,{y+5} 73,{y}! 73,{y+6}! 37,{y+11} 0,{y+6} -73,{y+6}!', DK, t=3, b=3), TL(f'~-73,{y-2} 0,{y-2} 37,{y+3} 73,{y-2}', 2.8, HI, 1.25)) for y in (20, 34, 48)]
    with on('wrists', collar(lean=0.02, root=8)): P('~-200,-2! -60,0 -30,6! -30,12! -200,12!', CM, t=5, b=3); P('~200,-2! 60,0 30,6! 30,12! 200,12!', CM, t=5, b=3)
    with form(ar(.20, 1.55, 1.06, .20, sq=.75), ar(.30, 1.56, 1.02, .27, sq=.75), ar(.44, 1.50, .98, .30, sq=.75), ar(.58, 1.36, .94, .29, sq=.8), ar(.68, 1.08, .88, .22, sq=.85), slot='wrists', thick=0.03, step=(9, 9), rise=0.7):
        o = '~-46,-3! 0,-1 46,-3! 50,30 48,64! 24,80! 0,83 -24,80! -48,64! -50,30'; P(o, RD, t=5, b=8); BR_ = 'leather:3c1c18'; [S(q, 6, .45, .4) for q in ('~-40,10 0,4 40,10', '~-44,52 -20,44 0,60 20,44 44,52')]; Z('~-26,6 26,6 28,20 -26,20', 1.3, 7); Z('~-30,40 20,40 20,56 -30,56', 1.25, 8)
        P('~-51,24! -30,25 30,25 51,24! 51,37! 30,38 -30,38 -51,37!', BR_, t=10, b=4); [I(f'~-50,{y} 0,{y+1} 50,{y}', 1.3, 'leather:7c4c3c') for y in (25.5, 36)]; [O(x, 31, 2.6, 'leather:a88474') for x in (-40, -22, 0, 22, 40)]; edge('~-50,40 -48,64 -24,79 0,82 24,79 48,64 50,40', 8, BR_, 1.7); [O(x, y, 2.2, 'leather:a88474') for x, y in ((-46, 56), (-34, 73), (-12, 80), (12, 80), (34, 73), (46, 56))]
        [(P(f'~{x-6*k},{y-1}! {x-1},{y-6*k} {x+7*k},{y-2}! {x+2},{y+5*k}', 'gold:d8a850', t=8, b=2), P(f'~{x-3*k},{y}! {x},{y-3*k} {x+3.6*k},{y-1}! {x+1},{y+2.6*k}', 'bone:f4e8c8', t=8, b=1)) for x, y, k in ((-34, 12, 1.1), (30, 12, 1.1), (-6, 8, .9), (-30, 52, 1.1), (4, 48, 1.2), (28, 56, 1), (-12, 68, 1), (20, 70, .8), (40, 46, .8))]
    RH = 'horn:9c2c24'; [horn(q, r, RH, slot='wrists', on='pad', sides=6, rings=6) for q, r in (('0.34,1.44,0.20 0.36,1.46,0.34 0.37,1.54,0.42 0.38,1.65,0.45', [.05, .045, .03, .003]), ('0.38,1.54,0.02 0.42,1.66,0.03 0.43,1.76,0.05 0.42,1.88,0.08', [.055, .046, .03, .003]), ('0.32,1.20,0.27 0.35,1.18,0.38 0.38,1.21,0.46', [.036, .028, .003]), ('0.56,1.40,-0.05 0.66,1.45,-0.05 0.72,1.54,-0.04', [.042, .032, .003]), ('0.58,1.26,0.20 0.68,1.26,0.28 0.75,1.31,0.33', [.04, .03, .003]), ('0.64,1.16,-0.02 0.74,1.14,-0.01 0.81,1.18,0.01', [.036, .028, .003]), ('0.50,1.36,-0.24 0.56,1.42,-0.33 0.59,1.50,-0.38', [.04, .03, .003]))]
    AR = 'horn:2c1a1c'; arc = [(.17, 1.32, -.20), (.30, 1.46, -.25), (.42, 1.68, -.30), (.42, 1.90, -.33), (.31, 2.06, -.34), (.18, 2.11, -.33)]; J = lambda a: ' '.join(','.join(f'{v:.3f}' for v in p) for p in a)
    horn(J(arc[:5]), [.05, .062, .066, .06, .05], AR, slot='wrists', on='pad', sides=6, rings=16); horn(J([(.34, 2.03, -.34), arc[4], (.25, 2.095, -.335), (.15, 2.11, -.33)]), [.05, .05, .045, .02], 'gold:a87830', slot='wrists', on='pad', sides=6, rings=6)
    [horn(J([(a, b, z), (a + dx * .5, b + dy * .5, z), (a + dx, b + dy, z)]), [.05, .03, .002], m, slot='wrists', on='pad', sides=5, rings=3) for a, b, z, dx, dy, m in ((.36, 1.54, -.27, .14, -.02, AR), (.43, 1.70, -.30, .15, .02, AR), (.435, 1.87, -.32, .15, .06, AR), (.38, 2.00, -.335, .11, .12, AR), (.28, 2.08, -.34, .04, .17, 'gold:a87830'))]
    with form(ar(.07, 1.33, 1.04, .13), ar(.16, 1.30, 1.02, .15), ar(.25, 1.25, 1.0, .155), slot='waist', on='chest', thick=0.02, step=(10, 10), rise=0.4): full(M, 3, 2); [TL(f'~{x},-3 {x+2},83', 3, HI, 1.2) for x in (-24, 0, 24)]; [S(f'~{x},-3 {x+2},83', 5, .5, .5) for x in (-36, -12, 12, 36)]
    with bracers(off=0.024, flare=[(46, 0.03), (62, 0.022), (76, 0.008), (96, 0.008), (113, 0.024)], thick=0.02):
        X('fore', 50, 113, D(RD, .8), t=3, b=3); P('~4,72! 70,72! 70,96! 4,96!', RD, t=4, b=8); [P(f'~{x-12},100! {x+12},100! {x+7},90 {x+1},{y}! {x-5},90', CM if abs(x - 37) < 30 else HI, t=6, b=3) for x, y in ((-60, 78), (-34, 82), (-8, 78), (18, 82), (40, 72), (62, 80))]; [rim('fore', y, y + 10, D(CM, .92), 9) for y in (51, 102)]; [O(x, y, 2.6, 'silver:c8b0a0') for x in (-60, -36, -12, 12, 36, 60) for y in (56, 107)]
    with gloves(): X('hand', 98, 173, D(M, .9), t=2); fingers('steel:1c0814'); [P(f'~{x-7},104! {x+7},104! {x+6},122! {x},130! {x-6},122!', HI, t=6, b=4) for x in (4, 26, 48, 68)]; [P(f'~{x-6},134! {x+6},134! {x+5},146! {x-5},146!', M, t=5, b=4) for x in (2, 25, 48)]; X('hand', 98, 105, M, t=6, b=3); [TL(q, 2.4, HI) for q in ('~-60,108 -40,122 -20,110', '~-60,120 -40,134 -20,122')]
    with belt(off=0.042):
        X('belt', 106, 135, D(M, .6), t=4, b=4); [rim('belt', y, y + 5, D(CM, .8), 7) for y in (105, 131)]; [(O(x, 121, 11.6, 'steel:3c0c14', ry=9.4), O(x, 121, 9, 'gem:b01414', ry=7)) for x in range(-190, 200, 23) if abs(x) > 30]; P('~-34,121! -26,109 0,104 26,109 34,121! 26,133 0,138 -26,133', HI, t=8, b=5); O(0, 121, 20, D(CM, .8), ry=13); O(0, 121, 14, 'bone:f0dcc4', ry=9); [I(f'~{s*24},113 {s*28},121 {s*24},129', 2, D(M, .7)) for s in (1, -1)]
    with hips(): X('torso', 118, 178, M, t=2); seat(M, HI); P('~-22,130! 0,136 22,130! 12,154 0,177! -12,154', RD, t=5, b=5); [P(q, HI, t=7, b=3) for q in ('~-26,126! -18,130! -16,148! -24,140!', '~26,126! 18,130! 16,148! 24,140!')]; dk('~36,140! 100,132! 104,142! 44,152!', '~48,160! 102,152! 102,162! 60,172!'); hi('~34,138 66,132 104,129', '~46,158 74,152 104,148'); P2('~200,140! 184,146 192,168 200,176!', RD, t=5, b=4)
    with legs(): X('leg', -4, 88, M, t=2); [(P(f'~-66,{y+4}! -16,{y+2} 4,{y+8}! 0,{y+14}! -18,{y+9} -66,{y+11}!', DK, t=3, b=3), P(f'~66,{y+4}! 28,{y-2} 8,{y+8}! 12,{y+14}! 30,{y+5} 66,{y+11}!', DK, t=3, b=3), TL(f'~-66,{y+2} -16,{y} 5,{y+6} 28,{y-4} 66,{y+2}', 2.8, HI, 1.2)) for y in (2, 17, 32)]; P('~-20,46! 0,38 20,46! 18,60! -18,60!', D(CM, .85), t=7, b=6)
    with boots(flare=[(46, 0.04), (58, 0.03), (66, 0.014), (92, 0.0), (98, 0.018), (108, 0.018), (114, 0), (150, 0)], thick=0.02):
        X('boot', 46, 156, M, t=2, b=3); P('~-14,66! 14,66! 12,92! -12,92!', HI, t=3, b=11); X('boot', 48, 60, D(M, 1.25), t=8, b=5); P('~-24,48! 24,48! 22,60! 0,66 -22,60!', D(CM, .85), t=10, b=6); [O(x, 54, 2, 'steel:4c1420') for x in (-16, 16, 40, -40)]; X('boot', 96, 110, D(M, .55), t=6, b=4); [P(f'~{x-5},98! {x+5},98! {x},{87 if i % 2 else 91}!', D(CM, .9), t=7, b=2) for i, x in enumerate(range(-60, 66, 12))]; TL('-66,109 66,109', 2.6, M)
        [P(f'~{x-7},100! {x+7},100! {x},107!', RD, t=8, b=2) for x in range(-54, 60, 18)]; [TL(q, 3, HI, 1.2) for q in ('~-34,122 0,116 34,122', '~40,118 50,132 40,144', '~-46,142 0,132 46,142')]; P('~-34,126! 0,120 34,126! 30,132! 0,127 -30,132!', DK, t=4, b=2); X('boot', 150, 156, DK, t=4, b=2)
RED, ORG, IRN, BLK = 'steel:9c1c10', 'steel:cc4c1c', 'steel:5c5e62', 'leather:1c1a1a'
def bossed(*q, m=IRN, t=5, b=5): [(P(x, 'black:120c0c', t=t - 1, b=2), P(x, m, t=t, b=b)) for x in q]
def irons(k=.84):
    """The red-framed iron Captain Arathyn and Warboss Nekrogg both wear: shoulders, gauntlets, legs and greaves."""
    with form(ar(.20, 1.46, 1.06, .20, sq=.75), ar(.27, 1.53, 1.02, .25, sq=.72), ar(.36, 1.47, 1.0, .28, sq=.72), ar(.50, 1.38, .98, .28, sq=.72), ar(.60, 1.36, .97, .27, sq=.72), slot='wrists', thick=0.03, step=(9, 9), rise=0.8):
        P('~-48,-3! 48,-3! 50,40 50,83! -50,83! -50,40', RED, t=6, b=6); P('~-48,2! 48,2! 49,20! -49,20!', ORG, t=8, b=8); Z('~-20,2 20,2 22,16 -22,16', 1.3, 7); I('~-49,22 0,22 49,22', 2, 'steel:3c0c08')
        for q in ('~-44,28! -12,28! -12,66! -42,66!', '~44,28! 12,28! 12,66! 42,66!', '~-9,28! 9,28! 9,66! -9,66!'): I(q, 7, D(ORG, .95), closed=True); bossed(q, t=7)
        [O(x, y, 2.4, 'steel:a0a2a4') for x in (-38, -18, 18, 38) for y in (34, 60)]; scr(-42, 30, 42, 64, 'steel:a8aaac', 18, 7, 8, .5)
    with form(ar(.585, 1.37, .96, .275, sq=.72), ar(.65, 1.375, .93, .28, lean=.02, sq=.72), ar(.70, 1.42, .92, .28, lean=.05, sq=.72), slot='wrists', thick=0.035, step=(9, 9), rise=0.8): P('~-50,-3! 50,-3! 52,83! -52,83!', ORG, t=6, b=5); P('~-46,24! 46,24! 47,70! -47,70!', RED, t=5, b=8); S('~-50,20 0,20 50,20', 5, .5, .5); I('~-50,80 0,80 50,80', 2.4, D(ORG, 1.35)); [S(f'~{x},4 {x+3},20', 4, .3, .4) for x in (-34, -12, 14, 36)]
    [horn(q, r, 'steel:8c8e90', slot='wrists', on='pad', sides=4, rings=5) for q, r in (('0.42,1.42,0.10 0.45,1.54,0.12 0.47,1.70,0.14', [.075, .045, .002]), ('0.44,1.30,0.24 0.50,1.33,0.36 0.55,1.40,0.48', [.07, .042, .002]), ('0.42,1.42,-0.12 0.45,1.53,-0.15 0.47,1.66,-0.19', [.066, .04, .002]))]
    size(k)
    with gloves(flare=[(58, 0.055), (70, 0.03), (92, 0.012), (104, 0.004), (170, 0)], thick=0.02):
        X('hand', 60, 173, 'leather:2e2420', t=2, b=2); [(TL(f'-73,{y} -4,{y}', 3.4, 'leather:5c4a30')) for y in (66, 73)]; [S(q, 5, .4, .4) for q in ('~-60,84 -30,90 -8,84', '~-56,100 -30,106 -10,100')]
        P('~-2,56! 14,60! 37,50! 60,60! 76,56! 73,84 76,106! 70,130! 37,136 6,130! -2,106! 2,84', RED, t=6, b=6); TL('~-2,57 14,61 37,51 60,61 76,57', 4, D(ORG, 1.15)); [bossed(q, t=8, b=4) for q in ('~4,68! 17,70! 17,100! 4,100!', '~57,70! 70,68! 70,100! 57,100!', '~16,112! 58,112! 54,125! 20,125!')]; [I(q, 1.6, ORG, closed=True) for q in ('~3,67 18,69 18,101 3,101', '~56,69 71,67 71,101 56,101', '~14,110 60,110 55,127 19,127')]
        [O(37, y, 6, 'gem:e85c18', ry=5, set='steel:5c140c') for y in (70, 84, 98)]; [O(x, y, 1.6, 'steel:a0a2a4') for x in (10.5, 63.5) for y in (76, 92)]; X('hand', 132, 173, D(RED, .75), t=3, b=3); fingers('black:180808', 136); [P(f'~{x-7},130! {x+7},130! {x},141!', RED, t=7, b=3) for x in (4, 26, 48, 70)]
    with hips():
        X('torso', 118, 178, BLK, t=2); seat('leather:2c2624', 'leather:4c4440'); P('~-13,120! 13,120! 9,158 0,177! -9,158', 'leather:28282a', t=4, b=3); [TL2(q, 5.4, RED, 1.35) for q in ('~16,118 16,140 28,160 40,177',)]; P2('~28,134! 52,124 60,150! 52,177! 44,170', RED, t=5, b=5); I2('~52,126 59,150 52,175', 2, ORG)
        P2('~64,118! 118,118! 120,166! 92,174 66,166!', RED, t=6, b=4); bossed('~71,120! 111,120! 113,158! 92,164 72,158!', '~-71,120! -111,120! -113,158! -92,164 -72,158!', t=8); I2('~65,166 92,173 119,166', 2.6, D(ORG, 1.1)); [O2(x, y, 2.4, 'steel:a0a2a4') for x in (78, 105) for y in (126, 152)]
    with legs():
        X('leg', -4, 88, BLK, t=2); P('~-24,2! 0,-4 24,2! 26,30 18,46! -18,46! -26,30', IRN, t=5, b=6); Z('~-10,4 10,4 10,38 -8,38', 1.5, 6); [O(x, y, 2.2, 'steel:a0a2a4') for x in (-17, 17) for y in (8, 34)]; TL('~32,-4 34,24 30,48', 5, RED); TL('~-28,-4 -31,24 -26,48', 3.6, D(RED, .8)); [S(q, 5, .4, .4) for q in ('~44,6 54,20 46,36', '~-40,10 -54,22 -42,38')]; P('~-22,42! 22,42! 20,56! -20,56!', D(RED, .8), t=5, b=4)
    with boots(flare=[(44, 0.045), (58, 0.036), (74, 0.012), (92, 0.006), (104, 0.018), (110, 0.012), (114, 0), (150, 0)], thick=0.022):
        X('boot', 46, 124, RED, t=4, b=4); X('boot', 46, 57, D(ORG, .95), t=7, b=5); TL('-66,47 66,47', 2.4, D(ORG, 1.4)); bossed('~-22,60! 22,60! 21,112! -21,112!', t=6, b=6); [bossed(q, t=6, b=4) for q in ('~32,62! 52,62! 48,98! 30,98!', '~-32,62! -52,62! -48,98! -30,98!')]; Z('~-8,64 8,64 7,110 -7,110', 1.6, 5); [O(x, y, 2.2, 'steel:a0a2a4') for x in (-15, 15) for y in (68, 92)]
        P('~-18,50! 0,46 18,50! 14,59! 7,62 0,72! -7,62 -14,59!', ORG, t=10, b=6); O(0, 56, 4.6, D(ORG, 1.25), ry=4.4); P('~66,50! 48,52! 50,66! 66,74!', ORG, t=8, b=4); P('~-66,50! -48,52! -50,66! -66,74!', ORG, t=8, b=4); X('boot', 113, 124, ORG, t=8, b=5); I('-66,114.5 66,114.5', 1.6, D(ORG, 1.4))
        X('boot', 124, 156, 'leather:221f1e', t=3, b=3); [P(q, RED, t=5, b=3) for q in ('~-11,124! 11,124! 8,144! -8,144!', '~-40,130! 40,130! 38,136! -38,136!')]; [S(q, 5, .4, .5) for q in ('~-40,146 0,141 40,146', '~46,126 40,144')]; X('boot', 150, 156, 'black:0c0a0a', t=4, b=2)
def sleeve_red(to=44):
    X('arm', -4, to, 'leather:1e1c1e', t=2, b=2); [(P(f'~-73,{y}! 37,{y+3} 73,{y}! 73,{y+8}! 37,{y+11} -73,{y+8}!', ORG, t=6, b=4), I(f'~-73,{y+.8} 37,{y+3.8} 73,{y+.8}', 1.3, D(ORG, 1.5)), I(f'~-73,{y+9} 37,{y+12} 73,{y+9}', 2, 'steel:4c100a')) for y in (14, 30)]; [S(f'~-60,{y} 30,{y+5} 66,{y}', 4, .3, .5) for y in (6, 24)]
with suit('plate405', 'knight'):   # Warboss Nekrogg: that iron over bare skin, a harness for a breastplate, two cream cords for a belt
    irons(1); spines('waist')
    with on('wrists', chest(off=0.022)):
        P2('~0,26! 14,14 32,-6! 70,-6! 74,20 78,44! 66,58 30,62 0,58!', RED, t=5, b=4); P2('~0,34! 18,20 36,-6! 48,-6! 34,24 20,42! 0,54!', ORG, t=8, b=5); [bossed(q, t=8, b=6) for q in ('~40,20! 66,14! 70,38 58,50! 34,50! 28,42!', '~-40,20! -66,14! -70,38 -58,50! -34,50! -28,42!')]; [O2(x, y, 2, 'steel:b0b2b4') for x, y in ((62, 20), (62, 42), (38, 44))]; I2('~0,60 30,64 66,60 78,46', 2.4, D(ORG, 1.2))
        P2('~0,66! 40,70 74,64! 66,82! 50,86! 44,108! 0,112!', ORG, t=6, b=3); [bossed(q, t=8, b=5) for q in ('~4,75! 44,75! 38,100! 4,103!', '~-4,75! -44,75! -38,100! -4,103!')]; [O2(x, y, 1.8, 'steel:b0b2b4') for x, y in ((10, 80), (36, 80), (10, 97))]; P2('~50,84! 80,78 110,82! 110,92! 80,90 46,98!', 'leather:4c3c20', t=4, b=3); P2('~74,44! 100,40 128,30! 128,40! 100,50 74,56!', 'leather:4c3c20', t=4, b=3)
        P2('~200,-6! 150,-6! 136,16! 154,26 170,34! 176,84! 200,96!', RED, t=5, b=4); P2('~200,14! 180,10 160,14! 176,26 182,38! 184,78! 200,84!', 'leather:1a181a', t=7, b=4); P2('~150,-6! 176,-6! 172,6 158,10!', 'leather:2a282a', t=8, b=3); [TL2(q, 3, 'leather:5c4a30', 1.2) for q in ('~128,34 146,30 160,40', '~110,86 146,82 176,72')]; [O2(x, y, 3, 'silver:8c8470') for x, y in ((160, 38), (174, 72))]
    with on('wrists', sleeves(off=0.014)): sleeve_red(44)
    with on('waist', belt(off=0.04)): X('belt', 105, 136, 'leather:5c1210', t=4, b=3); [(X('belt', y, y + 8, 'bone:c89c5c', t=8, b=4), I(f'-200,{y+1.6} 200,{y+1.6}', 1.5, 'bone:f0d8a0'), [I(f'{x},{y+1} {x+3},{y+7}', 1.4, 'bone:7c5828') for x in range(-190, 200, 38)]) for y in (105, 126)]; S('-200,120 200,120', 5, .4, .5)
with suit('plate406', 'knight'):   # Captain Arathyn: that iron over a black breastplate, laced leather at its sides, a brown belt with a grey clasp
    irons()
    BR_ = 'leather:4c3420'
    with chest():
        X('torso', -4, 126, BR_, t=2, b=2); [S2(q, 5, .4, .4) for q in ('~84,40 96,70 88,100', '~110,40 104,70 112,100')]; [(I2(f'{x-6},{y} {x+8},{y+3}', 2, 'leather:1c1410'), O2(x + 9, y + 3, 1.6, 'gold:8c6c30')) for x in (78, 114) for y in range(44, 104, 9)]
        P2('~0,-6! 72,-6! 78,20 76,46! 66,62! 76,72! 70,90! 62,126! 0,126!', D(RED, .85), t=5, b=4); P2('~0,14! 14,8 26,-6! 46,-6! 34,14 18,28! 0,36!', ORG, t=8, b=5); [bossed(q, t=8, b=6) for q in ('~40,12! 68,6! 72,30 60,46! 30,44! 24,34!', '~-40,12! -68,6! -72,30 -60,46! -30,44! -24,34!')]; bossed('~-10,40! 10,40! 14,54! 0,60 -14,54!', t=8); [O2(x, y, 2, 'steel:b0b2b4') for x, y in ((63, 12), (62, 36), (34, 38))]
        TL('~-74,56 -36,62 0,52 36,62 74,56', 6, ORG); TL2('~74,56 62,70 72,78', 4, ORG); [bossed(q, t=8, b=6) for q in ('~4,68! 22,72 48,72! 46,100! 32,112! 4,116!', '~-4,68! -22,72 -48,72! -46,100! -32,112! -4,116!')]; Z2('~8,74 24,76 22,106 8,108', 1.5, 6); TL2('~49,70 47,100 33,113 0,119', 2.6, D(RED, 1.2)); I('0,64 0,118', 3.4, RED)
        P2('~200,-6! 124,-6! 120,30! 146,48 170,66! 200,72!', D(RED, .8), t=5, b=4); bossed('~196,2! 152,-2! 132,24! 158,40 178,56! 196,58!', '~204,2! 248,-2! 268,24! 242,40 222,56! 204,58!', m='steel:2c2e34', t=7); TL2('~122,30 146,48 172,67 200,74', 3.4, ORG); [TL2(q, 2.4, 'steel:7c8088') for q in ('~188,14 170,22 150,16', '~188,30 176,34')]; P2('~200,80! 160,76! 156,108! 200,112!', D(RED, .8), t=5, b=3); P2('~200,84! 166,82! 164,102! 200,105!', 'leather:1a181a', t=7, b=3); TL2('~156,112 180,118 200,112', 2.6, 'leather:a07038')
    with sleeves(off=0.016): sleeve_red(38); X('arm', 38, 50, BR_, t=6, b=4); [I(f'-73,{y} 73,{y}', 1.4, 'leather:7c5c38') for y in (40, 48)]; [I(f'{x},38 {x},50', 2.4, 'leather:20140c') for x in (0, 37, 62, -40)]
    with belt(off=0.04):
        X('belt', 105, 136, BR_, t=4, b=3); [rim('belt', y, y + 6, 'leather:6c4c24', 7) for y in (104, 131)]; I('-200,121 200,121', 6, 'leather:3c2818'); I('-200,118 200,118', 1.4, 'leather:a87840'); [O2(x, 121, 2.6, 'gold:a87c34') for x in range(44, 200, 26)]; P('~-32,130! -26,112 0,104 26,112 32,130! 18,136 0,138 -18,136', 'silver:6c685c', t=8, b=4); P('~-16,128! -14,114 0,109 14,114 16,128! 0,132', 'silver:46443e', t=9, b=3); [TL(q, 2.2, 'silver:a09c88') for q in ('~-20,130 -24,122 -18,116', '~20,130 24,122 18,116', '~-9,128 -10,117 0,112 10,117 9,128', '~-4,128 0,118 4,128')]
with suit('plate407', 'knight'):   # Val'zareq the Conqueror: the fel tabard in sea green over navy steel and maroon, scarred shoulders in tiers
    NV, ST, MR, PL = 'steel:20202e', 'steel:60646e', 'leather:4c1418', 'steel:9ca0a8'; st = lambda *q, w=3.4, m=ST: [TL(x, w, m, 1.45) for x in q]
    with chest(off=0.024): fel('cloth:28605e', 'cloth:5c2c8c', 'cloth:347040')
    for i, R in enumerate(((ar(.30, 1.30, .98, .24, sq=.75), ar(.46, 1.26, .96, .29, sq=.75), ar(.60, 1.14, .93, .28, sq=.75), ar(.68, 1.02, .90, .22, sq=.75)), (ar(.19, 1.50, 1.04, .22, sq=.75), ar(.30, 1.49, 1.02, .265, sq=.72), ar(.45, 1.42, 1.02, .285, sq=.72), ar(.58, 1.27, 1.0, .27, sq=.75), ar(.655, 1.12, .97, .22, sq=.8)))):
        with form(*R, slot='wrists', thick=0.032, step=(9, 9), rise=0.8):
            if i == 0: q = '~-50,-3! 50,-3! 52,60! 40,76! 20,70 0,84! -20,70 -40,76! -52,60!'; P(q, ST, t=5, b=4); P('~-44,30! 44,30! 46,58 30,64 0,72 -30,64 -46,58', MR, t=5, b=4); [st(f'~{x},30 {x*1.1:.0f},68', w=4) for x in (-30, -10, 10, 30)]; edge('~-52,58 -40,75 -20,69 0,83 20,69 40,75 52,58', 6, ST, 1.7); scr(-48, 60, 48, 80, PL, 14, 4, 6, .6)
            else:
                q = '~-52,-3! -30,3 0,-3 30,3 52,-3! 50,30 54,70! 38,66 22,74! 0,80! -22,74! -38,66 -54,70! -50,30'; P(q, MR, t=5, b=4); nap(-44, 44, 34, 66, MR, 40, 3, 14, 2, 3, .6, 1.5); P('~-52,-3! -30,3 0,-3 30,3 52,-3! 50,26! 24,30 0,36 -24,30 -50,26!', ST, t=8, b=5)
                [(P(f'~{x-9},{y}! {x-3},{y-8} {x+9},{y-6}! {x+6},{y+5} {x-4},{y+7}', 'black:100c10', t=8, b=1), P(f'~{x-5.5},{y}! {x-1},{y-5} {x+5.5},{y-3}! {x+3},{y+3} {x-2},{y+4}', 'steel:747c88', t=9, b=2, pat=('mail', 4)), I(f'~{x-10},{y} {x-3},{y-9} {x+10},{y-7}', 2, PL)) for x, y in ((-34, 15), (-12, 16), (12, 16), (34, 15))]; st('~-50,3 -30,7 0,2 30,7 50,3', '~-50,27 -24,31 0,37 24,31 50,27', w=3, m=PL)
                [P(f'~{x},32! {x+7},32! {x*1.12+4:.0f},{e}! {x*1.12+1:.0f},{e}!', ST, t=8, b=3) for x, e in ((-46, 60), (-30, 66), (-14, 72), (6, 72), (22, 66), (38, 60))]; edge('~-51,44 -54,69 -38,65 -22,73 0,79 22,73 38,65 54,69 51,44', 6.4, ST, 1.7); scr(-48, 4, 48, 30, PL, 18, 6, 7, .6); scr(-44, 64, 44, 78, PL, 12, 9, 6, .6)
    [horn(q, r, 'steel:6c707a', slot='wrists', on='pad', sides=4, rings=4) for q, r in (('0.26,1.40,0.17 0.26,1.54,0.21 0.26,1.68,0.23', [.05, .036, .002]), ('0.26,1.40,-0.17 0.26,1.54,-0.21 0.26,1.68,-0.23', [.05, .036, .002]), ('0.42,1.40,0.0 0.45,1.50,0.0 0.49,1.61,0.0', [.05, .034, .002]))]
    size(.9)
    with sleeves(off=0.016):
        X('arm', -4, 44, NV, t=2); [(P(f'~-73,{y}! 0,{y+2} 37,{y+8} 73,{y}! 73,{y+7}! 37,{y+15} 0,{y+9} -73,{y+7}!', m, t=5, b=4), st(f'~-73,{y} 0,{y+2} 37,{y+8} 73,{y}', w=2.8)) for y, m in ((8, MR), (32, NV))]; [(P(f'~{x-15},27! {x},17 {x+15},27! {x},36', 'black:0e0c12', t=6, b=2), P(f'~{x-9},27! {x},21 {x+9},27! {x},32', 'steel:7c848e', t=7, b=2, pat=('mail', 4)), I(f'~{x-16},27 {x},16 {x+16},27 {x},37', 2.4, ST, closed=True)) for x in (37, -10, -54)]; rim('arm', 39, 45, ST, 7)
    with on('wrists', bracers(off=0.022, flare=[(46, 0.036), (62, 0.026), (80, 0.006), (104, 0), (113, 0)], thick=0.018)):
        X('fore', 48, 113, NV, t=3, b=3); [rim('fore', y, y + 5, m, 7) for y, m in ((49, PL), (70, ST))]; P('~-2,56! 76,56! 74,69! 0,69!', 'black:180c10', t=6, b=2); P('~8,58! 37,60 66,58! 62,67! 37,69 12,67!', 'glow:e87460', t=8, b=3); I('~18,62 37,64 56,62', 2, 'glow:ffd0c0'); [P(f'~{x},52! {x+5},52! {x+4},73! {x+1},73!', PL, t=9, b=2) for x in (14, 55)]
        [(P(f'~-6,{y}! 37,{y+7} 78,{y}! 78,{y+6}! 37,{y+13} -6,{y+6}!', m, t=5, b=4), st(f'~-6,{y} 37,{y+7} 78,{y}', w=2.4)) for y, m in ((76, MR), (86, 'leather:3c2424'), (96, MR))]; [st(q, w=2.4) for q in ('~-60,76 -40,86 -14,78', '~-58,90 -40,100 -16,92')]
    with gloves(flare=[(96, 0.006), (110, 0), (170, 0)]): X('hand', 96, 142, 'leather:1c1a24', t=2, b=2); rim('hand', 97, 104, ST, 6); [S(q, 5, .4, .5) for q in ('~10,112 37,108 64,112', '~-60,112 -30,120 -8,112')]; [P(f'~{x-7},122! {x+7},122! {x+5},134! {x-5},134!', 'steel:34364a', t=6, b=3) for x in (2, 25, 48)]; I('-73,141 73,141', 1.8, 'leather:3c3a48')
    with belt(off=0.042):
        X('belt', 106, 135, NV, t=4, b=3); [rim('belt', y, y + 5.4, ST, 8) for y in (104, 131)]; [(I(f'{x-9},112 {x+9},129', 3, ST), I(f'{x+9},112 {x-9},129', 3, D(ST, .75))) for x in range(74, 330, 18) if x < 328]; [P2(q, 'leather:3c1c20', t=5, b=2) for q in ('~18,111! 62,111! 58,130! 22,130!',)]; [P2(q, 'glow:e87460', t=8, b=2) for q in ('32,113! 44,121! 32,128!',)]; [TL2(q, 3, PL, 1.3) for q in ('20,110 26,121 20,131', '52,110 46,121 52,131', '62,110 66,121 62,131')]
        P('~-18,109! 18,109! 20,121 18,133! -18,133! -20,121', PL, t=8, b=3); P('~-13,114! 13,114! 14,121 13,128! -13,128! -14,121', 'black:200c0c', t=8, b=1); P('~-10,116! 10,116! 10,126! -10,126!', 'glow:e87460', t=9, b=3); I('-6,121 6,121', 2.4, 'glow:ffd0c0')
    with hips(): X('torso', 118, 178, NV, t=2); seat(NV, ST); P2('~64,128! 100,124! 104,160 84,178! 66,170 58,146', 'leather:5c2010', t=5, b=5); TL2('~64,128 58,146 66,170 84,178', 3.4, ST, 1.4); TL2('~100,124 105,160 84,178', 3.4, ST, 1.4); TL2('~30,130 46,150 50,176', 3, ST, 1.3); TL2('~120,136 132,156 124,174', 3, ST, 1.3)
    with legs(): X('leg', -4, 88, NV, t=2); st('~-30,0 -14,18 -24,40', '~24,-2 10,16 22,38', '~-20,44 0,36 20,44', '~40,8 50,24 42,42', w=3.2); P('~30,-4! 58,-4! 54,18 44,30! 30,16', 'leather:5c2010', t=5, b=5); st('~30,-4 30,16 44,30 54,18 58,-4', w=2.8); [S(q, 6, .5, .5) for q in ('~-4,4 0,24 -4,34',)]
    with boots(flare=[(44, 0.036), (56, 0.03), (72, 0.01), (92, 0.004), (108, 0.02), (112, 0.012), (116, 0), (150, 0)], thick=0.02):
        X('boot', 46, 114, NV, t=4, b=4); X('boot', 46, 55, 'steel:34363f', t=8, b=6); P('~-20,46! 0,42 20,46! 22,58 12,74 0,88! -12,74 -22,58', 'steel:262b3a', t=9, b=9); Z('~-8,48 8,48 6,62 -6,62', 1.3, 5); X('boot', 90, 122, NV, t=3, b=3); st('~-26,96 0,112 26,96', w=2.8); st('~-30,58 -20,80 0,98 20,80 30,58', '~-34,66 -26,90 -30,110', '~34,66 26,90 30,110', w=2.8); P('~66,54! 48,56! 46,100! 66,102!', MR, t=6, b=4); P('~-66,54! -48,56! -46,100! -66,102!', MR, t=6, b=4); st('~48,54 45,102', '~-48,54 -45,102', w=3.4); X('boot', 116, 125, 'steel:2c2e38', t=7, b=4); I('-66,117.4 66,117.4', 1.6, ST); [TL(q, 2.6, '#'.replace('#', MR)) for q in ('~40,108 60,104',)]
        X('boot', 125, 156, 'leather:3a2014', t=3, b=3); [S(q, 5, .45, .4) for q in ('~-36,124 0,118 36,124', '~-40,140 0,134 40,140')]; P('~-10,125! 10,125! 7,142! -7,142!', MR, t=5, b=3); X('boot', 150, 156, 'leather:180c08', t=4, b=2)
    panels('cloth:28605e', 'cloth:5c2c8c', 66, 33)
def STL(h):
    """Blue-grey steel, whatever it was; its purple cloth black iron."""
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4)); v = max(r, g, b); cloth_ = b > g * 1.25 or r > g * 1.25; k = v * (.36 if cloth_ else .84); return f'{int(k*.90):02x}{int(k*.95):02x}{min(255, int(k*1.05)):02x}'
with suit('plate408', 'knight'):   # Worg Master Kruush: ringmail cut off above a bare midriff, lilac steel at its edges, fanned steel shoulders, soft boots
    LI, ML, VI, BB = 'steel:7c7690', 'steel:585860', 'cloth:332c50', 'leather:14221e'; MP = ('mail', 14); ri = lambda *q: [O(x, y, 2.6, 'steel:b0acc4') for x, y in q]
    borrow('plate221', ('shoulders',), to='wrists', paint=lambda h: STL(h)); spines('waist')
    with on('wrists', chest(off=0.022)):
        P2('~0,44! 20,22 34,-6! 74,-6! 80,20 76,46! 88,76 90,92! 40,98 0,98!', ML, t=3, b=2, pat=MP); P2('~200,-6! 116,-6! 118,30 126,50! 90,72! 88,92! 130,86 166,84 200,70!', ML, t=3, b=2, pat=MP); P2('~72,-6! 82,-6! 86,24 80,48! 100,60 126,50! 130,56! 100,72 74,58! 72,24!', D(VI, .8), t=4, b=3)
        P2('0,42! 20,20! 34,-6! 52,-6! 34,30! 0,64!', LI, t=7, b=4); I2('0,43 20,21 34,-5', 1.6, D(LI, 1.6)); I2('0,65 34,31 52,-6', 2, D(LI, .4)); P2('~56,-6! 72,-6! 74,24 64,56! 52,60! 62,30!', LI, t=5, b=4); I2('~56,-6 62,30 52,60', 1.6, 'black:18141c'); ri((0, 53), (22, 32), (-22, 32), (38, 8), (-38, 8)); TL2('~0,66 24,62 48,64', 3, D(LI, .7))
        P2('~0,96! 40,95 70,88 90,82! 90,92! 70,99 40,105 0,106!', D(LI, .75), t=6, b=3); P2('~200,66! 188,74 160,82 126,84 90,82! 90,92! 128,94 164,92 190,86 200,78!', D(LI, .75), t=6, b=3); I2('~0,97 40,96 70,89 90,83 126,85 160,83 188,75 200,67', 1.6, D(LI, 1.4)); P2('~130,-6! 118,-6! 120,30 128,50! 136,44! 130,20!', D(LI, .8), t=5, b=4)
    with on('wrists', sleeves(off=0.018)): X('arm', 24, 52, LI, t=5, b=4); P('~-73,24! 0,24! 0,52! -73,52!', D(VI, .9), t=6, b=3); [TL(f'-73,{y} 0,{y}', 2, LI) for y in (30, 46)]; [TL(f'~0,{y} 37,{y+4} 73,{y}', 3, D(LI, k)) for y, k in ((25, 1.4), (42, .7), (51, 1.4))]; P('~6,14! 37,8! 68,14! 66,28! 37,32 8,28!', LI, t=7, b=6); ri((14, 36), (37, 38), (60, 36)); S('~8,30 37,34 66,30', 4, .5, .5)
    with on('waist', bracers(off=0.022, flare=[(48, 0.03), (62, 0.018), (80, 0.004), (113, 0.006)], thick=0.018)):
        X('fore', 56, 110, ML, t=3, b=3, pat=('mail', 13)); [rim('fore', y, y + 6, VI, 5) for y in (56, 78, 99)]; rim('fore', 105, 111, 'steel:6c7074', 6); P('~0,50! 18,58 37,52! 56,58 74,50! 72,78! 74,104! 2,104! 4,78!', LI, t=8, b=5); [I(f'~2,{y} 37,{y+2} 72,{y}', 2.6, D(LI, k)) for y, k in ((60, .5), (79, .45), (81.4, 1.5), (102, .5))]; [(O(x, y, 5, D(LI, .6), ry=4), O(x, y, 3.2, 'steel:c4c0d4', ry=2.6)) for x in (18, 56) for y in (70, 92)]
    with belt(off=0.042):
        X('belt', 106, 135, BB, t=4, b=5); [rim('belt', y, y + 4, D(BB, 1.8), 6) for y in (105, 132)]; [(O(x, 121, 6, 'black:0a100e', ry=8), O(x, 121, 4.6, 'gold:c89838', ry=6.6)) for x in range(-187, 200, 34) if abs(x) > 26]; P('~-24,109! -12,111 0,107 12,111 24,109! 21,121 24,133! 12,131 0,135 -12,131 -24,133! -21,121', 'gold:c8a050', t=8, b=3); P('~-15,115! 15,115! 14,121 15,127! -15,127! -14,121', 'leather:4c1410', t=8, b=1); I('-13,121 13,121', 2.8, 'gold:e8d090'); I('~-23,110 -12,112 0,108 12,112 23,110', 1.3, 'gold:f4e4b0')
    with hips(): OL = 'cloth:3a3a22'; X('torso', 118, 178, OL, t=2); Z2('~50,130 96,126 92,150 56,154', 1.35, 8); P('~-26,118! 26,118! 14,148 0,177! -14,148', VI, t=4, b=4); P2('~200,118! 150,118! 160,140 184,166 200,177!', VI, t=4, b=4); [TL2(q, 3, m, 1.3) for q, m in (('~26,118 16,146 0,176', D(VI, .5)), ('~18,152 60,162 108,158', LI), ('~20,158 60,169 108,165', VI), ('~150,120 162,142 186,168', D(VI, .5)), ('~112,158 150,162 184,172', D(LI, .7)))]; P2('~20,160! 60,170 108,166! 108,178! 20,178!', ML, t=3, b=2, pat=MP)
    with legs(): X('leg', -4, 88, 'steel:4c5058', t=2, pat=('mail', 14)); X('leg', -4, 3, D(VI, .8), t=5, b=3); TL('~-66,3 -20,4 0,-1 20,4 66,3', 2.4, D(LI, .7)); Z('~-10,8 14,8 12,44 -8,44', 1.35, 8)
    with boots(flare=[(46, 0.05), (56, 0.042), (72, 0.014), (92, 0.0), (150, 0)], thick=0.022):
        BO, CF = 'leather:3a2830', 'leather:5a4028'; X('boot', 48, 156, BO, t=2, b=3); X('boot', 48, 60, CF, t=7, b=6); [I(f'-66,{y} 66,{y}', 1.5, 'leather:8c6c44') for y in (49.4, 59)]; [S(q, 7, .45, .4) for q in ('~-60,68 -20,74 10,68', '~-10,80 30,76 60,82', '~-50,92 -10,96 40,90', '~10,64 24,70')]; Z('~-10,62 30,62 26,76 -10,76', 1.35, 6); TL('~-66,99 0,102 66,99', 2.6, CF); P('~-34,112! 0,106 34,112! 38,128! 0,136 -38,128!', D(BO, .7), t=5, b=3); [I(q, 2.4, 'leather:9c8458') for q in ('~-20,112 0,120 18,128', '~20,112 0,120 -18,128', '~-26,122 0,128 26,120', '~36,116 48,122', '~-36,116 -48,122')]; [S(q, 5, .4, .4) for q in ('~-36,144 0,138 36,144',)]; X('boot', 150, 156, D(BO, .45), t=4, b=2)
# (which sheets are here, for whoever looks for them by name: suit('cloth400' suit('cloth401')
