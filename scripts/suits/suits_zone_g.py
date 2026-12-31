# The zones' famous people, group g (scripts/zone-people/g.json): the dragons who go about as people (Krasus, Haleh, Alexstrasza, Kalecgos, Sablemane, Nalice, Itharius, Zidormi)
# and the archmages Xylem, Alturus and Tervosh, with Highlord Demitrian: sheets 772 to 783, each after WoW's own model of them turned right round.
from bosshide import *
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat, dish
G.STUFF['linen'] = (0xe0dcd4, 'flesh')   # (fine cloth, and skin: smooth, no grain)
HD = dict(slot='head', on='head', both=False)
# ── What they share ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
_S = S
def S(path, w=6, dark=0.45, light=0.3, soft=1.0, **k): _S(path, w, dark * 0.72, light * 0.5, soft, **k)   # (quieter than the kits': these are worn clothes, not plate)
def S2(q, w=8, dark=0.35, light=0.3):
    """A crease on both sides, softly, and never quite the same on each."""
    S(q, w, dark * 0.6, light * 0.6); S(' '.join(('~' if p[0] == '~' else '') + (lambda x, y: f'{-float(x)*0.96:.1f},{float(y.rstrip("!"))+4}')(*p.lstrip('~').split(',')) for p in q.split()), w, dark * 0.5, light * 0.5)
def l3(q, w, m, h=1.6): ln(q, w, m); I2(q, w * 0.35, D(m, h))
def ak(d):
    """A ring round the ankle, over the instep and down to the heel (the painting's rows tip with the foot)."""
    g = [(16, 124 + d * 0.42), (24, 106 + d * 0.8), (33, 95 + d * 1.05), (50, 89 + d * 0.55), (66, 88 + d * 0.45)]; return [(-x, y) for x, y in g[::-1]] + [(-8, 135 + d * 0.33), (0, 138 + d * 0.36), (8, 135 + d * 0.33)] + g
def aband(d0, d1, m, **k):
    q = ak(d0) + ak(d1)[::-1]; P('~' + ' '.join(f'{x},{y:.1f}' + '!' * (abs(x) > 60) for x, y in q), m, **{'t': 4, 'b': 2, **k})
def aline(d, w, m): I('~' + ' '.join(f'{x},{y:.1f}' for x, y in ak(d)), w, m)
def shoe_(m, sole=None):
    P('~' + ' '.join(f'{x},{y:.1f}' + '!' * (abs(x) > 60) for x, y in ak(0)) + ' 70,157! -70,157!', m, t=3, b=2); [S(q, 6, 0.3, 0.35) for q in ('~-34,137 0,140 34,137', '~-60,104 -46,100 -34,104', '~60,104 46,100 34,104', '~-46,130 -40,118 -30,112', '~46,130 40,118 30,112')]
    Z('~-18,137 18,137 20,147 -20,147', 1.35, 5); Z('~-72,128 -40,122 -40,150 -72,150', 0.7, 6); Z('~72,128 40,122 40,150 72,150', 0.7, 6); X('boot', 151, 157, sole or D(m, 0.6), t=4, b=1.5)
def wr(w, y0, y1, n, seed, x0=None, x1=None, d=0.3, l=0.32, s=8):
    """The creases of cloth pulled round a limb."""
    g = np.random.default_rng(seed); a, b = (-W[w] if x0 is None else x0), (W[w] if x1 is None else x1)
    for i in range(n):
        L = g.uniform(26, 52); x, y, u, v = g.uniform(a, max(a + 1, b - L)), y0 + (y1 - y0) * (i + g.uniform(0.1, 0.9)) / n, g.uniform(-5, 5), g.uniform(-4, 4)
        if w == 'boot': L = min(L, 38); x = 20 if i % 2 else -20 - L
        S(f'~{x:.0f},{y:.0f} {x+L/2:.0f},{y+u:.0f} {x+L:.0f},{y+v:.0f}', s, d, l)
def hb(m, seam=True):
    """Breeches from the belt to the fork: drawn from the crotch, a fly, a seam down each side."""
    X('torso', 116, 178, m, t=1.5); [S2(q, 9, 0.75, 1.0) for q in ('~4,152 24,142 50,138', '~6,160 30,154 62,156', '~4,168 26,168 52,174', '~60,146 84,142 104,148', '~150,150 172,158 196,152', '~120,164 150,170 180,166')]; S('0,126 0,176', 6, 0.8, 0.6)
    I2('~3,128 5,142 1,150', 1.4, D(m, 0.55)); I2('196,130 198,176', 1.6, D(m, 0.5)); (I2('96,120 100,178', 1.8, D(m, 0.42)), I2('99,120 103,178', 1.2, D(m, 1.35))) if seam else None
def lb(m, seed, y1=88, seam=True, y0=-4):
    X('leg', y0, y1, m, t=1.5); wr('leg', 14, y1 - 4, 11, seed); Z('~-18,18 16,18 18,50 -14,50', 1.18, 9); S('~-40,66 -20,70 6,66', 7, 0.3, 0.3)
    if seam: [(I(f'{x},-4 {x},{y1}', 1.8, D(m, 0.42)), I(f'{x+2.6},-4 {x+2.6},{y1}', 1.2, D(m, 1.35))) for x in (31, -33)]
@contextmanager
def bb(m, shoe, top, fl, foot=101, band=None):
    """Boots: a shaft, the shoe under it, a band where they meet."""
    with boots(flare=fl) as p:
        X('boot', top, 138, m, t=2.5); shoe_(shoe); aband(-3, 4, band) if band else aline(0.5, 2.4, D(shoe, 0.4))
        yield p
def cross(x, y, w, h, m, r=2.2): [I(q, r + 1.4, D(m, 0.3)) for q in (f'{x-w},{y-h} {x+w},{y+h}', f'{x+w},{y-h} {x-w},{y+h}')]; [I(q, r, m) for q in (f'{x-w},{y-h} {x+w},{y+h}', f'{x+w},{y-h} {x-w},{y+h}')]
def zag(x, y0, y1, w, m, n, r=2.2): q = ' '.join(f'{x+(w if i%2 else -w)},{y0+(y1-y0)*i/n:.1f}' for i in range(n + 1)); I(q, r + 1.6, D(m, 0.3)); I(q, r, m)
def ripple(w, y0, y1, n, seed, k=1.0, x0=None, x1=None):
    """The long soft waves WoW paints across a tunic."""
    g = np.random.default_rng(seed); a, b = (-W[w] if x0 is None else x0), (W[w] if x1 is None else x1)
    for i in range(n): x, y, L = g.uniform(a, b - 40), g.uniform(y0, y1), g.uniform(40, 80); S(f'~{x:.0f},{y:.0f} {x+L*.3:.0f},{y+g.uniform(-4,4):.0f} {x+L*.7:.0f},{y+g.uniform(-4,4):.0f} {min(x+L,b):.0f},{y:.0f}', [3, 8, 3], 0.3 * k, 0.32 * k)
def sleeve(m, seed, cuff=None, y1=114, k=1.0, puff_=False):
    """A shirt's sleeve to the wrist."""
    X('gown', -4, y1, m, t=2); wr('gown', 4, 48, 8, seed, d=0.26 * k, l=0.26 * k); wr('gown', 54, 102, 10, seed + 1, d=0.34 * k, l=0.34 * k); Z('~16,8 58,8 56,40 18,40', 1.12, 9); Z('~16,62 56,62 54,96 20,96', 1.1, 9); S('~0,54 30,58 72,53', 9, 0.4 * k, 0.4 * k)
    if puff_: Z('~-76,92 76,92 76,106 -76,106', 0.8, 6); [S(f'~{x},84 {x+2},94 {x},104', 5, 0.4, 0.4) for x in range(-64, 72, 13)]
    if cuff: X('gown', y1 - 11, y1, cuff, t=4.5, b=2.5); I(f'-73,{y1-10} 73,{y1-10}', 1.6, D(cuff, 1.5)); I(f'-73,{y1-1} 73,{y1-1}', 1.6, D(cuff, 0.45))
def arms(sk, y0=-4, y1=112):
    """Bare arms: the shoulder's round, the upper arm and the forearm."""
    X('gown', y0, y1, sk, t=0.5, b=0.5); Z('~14,2 37,-4 60,2 58,24 37,30 16,24', 1.1, 9); [S(q, 12, d * 2, 0.16) for q, d in (('~8,24 22,36 37,40 54,34 68,22', 0.13), ('~-26,20 -16,34 -18,50', 0.09), ('~-40,64 -10,60 20,64', 0.09), ('~24,66 30,82 26,100', 0.09), ('~56,60 60,76 50,92', 0.09), ('~-50,30 -44,44 -52,56', 0.09))]
def nudehand(y, m):
    """Fingerless gloves from the wrist to the knuckles."""
    X('hand', y, 141, m, t=2.5, b=2.5); [S(q, 6, 0.4, 0.4) for q in ('~4,116 30,121 66,114', '~10,128 40,124 68,130', '~-60,118 -36,124 -12,118')]; I('-73,139.4 73,139.4', 2.2, D(m, 0.45)); I('-73,137 73,137', 1.2, D(m, 1.5)); Z('~16,112 58,112 56,128 18,128', 1.25, 5)
def hatrow(up, rx, rz, cz=0.0, f=0.0, b=0.0, s=0.0, n=25):
    """A ring of a hat: how far its front, back and sides dip."""
    return ' '.join(f'{rx*math.sin(q):.3f},{up-(f if math.cos(q)>0 else b)*math.cos(q)**2-s*math.sin(q)**2:.3f},{cz+rz*math.cos(q):.3f}' for q in np.radians(np.linspace(-180, 180, n)))
def bells(kn, bell, hem, y0=46, k=1.0):
    """The fall of a boot, or a breech's end: a bell standing off the calf, a band round its hem."""
    X('leg', y0, 77, bell, t=3, b=2.5); [S(f'~{x},{y0+4} {x+1},62 {x+(i%3-1)*3},76', 9, 0.3 * k, 0.32 * k) for i, x in enumerate((-56, -40, -22, -6, 12, 26, 44, 58))]; Z(f'~-70,{y0} 70,{y0} 70,{y0+7} -70,{y0+7}', 0.7, 4); X('leg', 69, 77.5, hem, t=5, b=2.5); I('-66,69 66,69', 2.4, D(bell, 0.4)); I('-66,76.5 66,76.5', 1.6, D(hem, 1.4)); I(f'-66,{y0} 66,{y0}', 2.2, D(bell, 1.5))
BELL = [(0, 0), (42, 0.0), (49, 0.026), (76, 0.078), (90, 0.078)]
def straps(m, n=3): [aline(d, 2.4, m) for d in (-14, -8, -2)[:n]]

def armtop(m, slot='chest', sq=0.6):
    """The top of the arm where it meets the chest: what's under it showed there."""
    with form(ar(0.13, 1.236, 1.00, 0.128, 0.0, sq=sq), ar(0.17, 1.240, 0.99, 0.136, 0.0, sq=sq), ar(0.23, 1.228, 0.98, 0.132, 0.0, sq=sq), slot=slot, thick=0.006, step=(14, 24)): P('50,0! -50,0! -50,80! 50,80!', m, t=1, b=1)
def loins(paint):
    """The front of the hips down to the fork, where a knight's own dark breeches show under anything cut away."""
    with form(*[' '.join(f'{w*math.sin(q):.3f},{u:.3f},{z+d*math.cos(q):.3f}' for q in np.linspace(-1.35, 1.35, 7)) for u, w, z, d in ((0.70, 0.235, 0.0, 0.235), (0.56, 0.235, 0.0, 0.245), (0.46, 0.19, 0.0, 0.235), (0.39, 0.11, 0.0, 0.20))], slot='legs', on='hips', both=False, thick=0.01, step=(16, 16)): paint()
# ── What the rest share: plates and blades in the air, robes ─────────────────────────────────────────────────────────────────────
def leaf_(a, b, w, paint, n=(0, 1, 0), bow=0.0, ridge=0.03, prof=(0.7, 1.0, 0.72, 0.06), on='pad', slot='shoulders', both=True, step=(16, 16), thick=0.018):
    """One long blade from a to b (out, up, forward), w its half width, its face turned to n; bow: how far its middle rises that way. paint(): x -50 to 50 across, y 0 its root, 80 its tip."""
    a, b, n = (np.array(q, float) for q in (a, b, n)); d = b - a; s = np.cross(d, n); s /= np.linalg.norm(s); n = np.cross(s, d); n /= np.linalg.norm(n); rows = []
    for i, k in enumerate(prof): t = i / (len(prof) - 1); c = a + d * t + n * bow * math.sin(math.pi * t); rows.append(' '.join('{:.3f},{:.3f},{:.3f}'.format(*(c + s * w * k * u + n * ridge * k * (1 - abs(u)))) for u in (-1, -0.5, 0, 0.5, 1)))
    with form(*rows, slot=slot, on=on, both=both, thick=thick, step=step, rise=0.3): paint()
FULL = '-50,0! 50,0! 50,80! -50,80!'
def blade_(m, e, vein=None):
    def go():
        P(FULL, m, t=4, b=5); I('0,2 0,78', 5, D(m, 0.45)); I('-2,2 -2,78', 2.4, D(m, 1.55)); [S(f'~{s*4},{y+10} {s*24},{y} {s*46},{y-8}', 6, 0.6, 0.8) for y in range(12, 78, 11) for s in (1, -1)]; [l1(f'~{s*47},0 {s*47},80', 6, e) for s in (1, -1)]
        if vein: [l1(q, 5, vein) for q in ('~-40,6 -10,22 20,16 44,30', '~-44,34 -12,30 14,46 40,42')]
    return go
def swirls(w, y, h, m, step, lo, hi, r=2.0):
    """Embroidery: a curl and a leaf by turns along a band."""
    for i, x in enumerate(np.arange(lo, hi, step)):
        f = 1 if i % 2 else -1; q = f'~{x},{y+f*h*.8:.1f} {x+step*.3:.1f},{y-f*h*.7:.1f} {x+step*.62:.1f},{y-f*h*.5:.1f} {x+step*.6:.1f},{y+f*h*.3:.1f} {x+step*.36:.1f},{y+f*h*.2:.1f}'; I(q, r + 1.4, D(m, 0.35)); I(q, r, m); q = f'~{x+step*.6:.1f},{y+f*h*.8:.1f} {x+step*.8:.1f},{y+f*h*.2:.1f} {x+step:.1f},{y+f*h*.1:.1f}'; I(q, r + 1.4, D(m, 0.35)); I(q, r, m)
def vine(x0, y0, x1, y1, w, m, n=5, r=2.0):
    """The same up a strip that leans."""
    for i in range(n):
        f = 1 if i % 2 else -1; t = (i + .5) / n; x, y, h = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, (y1 - y0) / n
        for q in (f'~{x-f*w*.8:.1f},{y+h*.5:.1f} {x-f*w*.5:.1f},{y-h*.1:.1f} {x+f*w*.3:.1f},{y-h*.4:.1f} {x+f*w*.8:.1f},{y-h*.05:.1f} {x+f*w*.3:.1f},{y+h*.2:.1f} {x-f*w*.05:.1f},{y+h*.02:.1f}', f'~{x-f*w*.2:.1f},{y+h*.3:.1f} {x+f*w*.4:.1f},{y+h*.42:.1f} {x+f*w*.8:.1f},{y+h*.34:.1f}'): I(q, r + 1.4, D(m, 0.35)); I(q, r, m)
def hang_(xs, y0, y1, w=9, d=0.6, l=0.8): [S(f'~{x},{y0} {x+(i%3-1)*3},{(y0+y1)/2} {x+(i%2)*3},{y1}', [w * .4, w, w * .8], d * 0.55, l * 0.6, 1.4) for i, x in enumerate(xs)]
def goldrim(q, w, m): I(q, w + 2, D(m, 0.28)); T(q, w * 0.5, m); I(q, w * 0.28, D(m, 1.5))
def goldrim2(q, w, m): goldrim(q, w, m); goldrim(neg(q), w, m)
def slippers(m, sole, hi=1.4):
    with boots(flare=[(80, 0.004), (150, 0)]):
        X('boot', 78, 157, m, t=2.5, b=2); shoe_(m, sole); Z('~-20,120 20,120 18,142 -18,142', hi, 6); [S(q, 6, 0.5, 0.6) for q in ('~-30,112 0,106 30,112', '~-36,124 0,118 36,124')]
def cloak_(paint, w, up, z, wrap=0.05, fold=0.015, slot='chest'):
    """A cloak down the back: x across it (50 on the left), y 0 its collar, 80 its hem."""
    rows = [' '.join(f'{a*wi:.3f},{u:.3f},{q-wrap*(1-a*a)+math.cos(a*12)*fold*i/3:.3f}' for a in np.linspace(-1, 1, 13)) for i, (wi, u, q) in enumerate(zip(w, up, z))]
    with form(*rows, slot=slot, on='chest', both=False, thick=0.014, rise=0.3, step=(6, 12)): paint()

# ── What several of them wear ───────────────────────────────────────────────────────────────────────────────────────────────────
g_, g2 = goldrim, goldrim2
SQ = lambda k, y0=0, y1=80: f'{-50*k},{y0}! {50*k},{y0}! {50*k},{y1}! {-50*k},{y1}!'
def overskirt(OV, TR, IN, hem, k=0.7):
    """Alturus's and Xylem's: pleats under a coat cut away before and drawn round to a point at each side, two tails hanging in front."""
    with robe(wide=0.045, fold=0.022):
        X('skirt', -4, 134, IN, t=2); hang_(range(-194, 198, 13), 40, 116, 8, k, k * 0.8); Z('~-206,50 206,50 206,80 -206,80', 0.7, 8); hem()
        P2('~204,-4! 104,-4! 104,74! 150,66 180,61 204,59!', OV, t=5, b=3); hang_((-190, -172, 190, 172, 155, -155), 0, 52, 8, 0.5, 0.5); g2('~108,75 150,66 180,61 203,59', 5, TR); g2('~108,69 150,60 180,55 203,53', 1.8, TR)
        P2('~3,-4! 198,-4! 180,18 150,46 112,78! 90,68 66,62 46,64! 36,40 20,14', OV, t=7, b=3); [Z2(q, k, 9) for q, k in (('~50,8 90,4 120,20 90,44 60,34', 1.2), ('~60,52 100,60 120,56 100,70 60,62', 0.75))]; hang_((58, 82, 106, 130, -58, -82, -106, -130), 2, 50, 9, 0.6, 0.6)
        g2('~4,-4 20,14 36,40 45,62', 4.4, TR); g2('~46,64 66,62 90,68 111,78', 5.4, TR); g2('~46,57 66,55 90,61 108,69', 1.8, TR); g2('~198,-4 180,18 150,46 113,77', 5, TR); g2('~192,-4 174,16 144,42 114,66', 1.8, TR)
        P2('~6,2! 16,10 26,30 36,54! 28,58 20,52! 14,30', OV, t=8, b=2); g2('~6,2 16,10 26,30 36,54', 3.6, TR); g2('~6,2 14,30 20,52', 3, TR); g2('~36,54 28,58 20,52', 3.6, TR)
def filibelt(M, DK, y0=106, y1=137):
    with belt(off=0.046):
        X('belt', y0, y1, M, t=4, b=3); X('belt', y0 + 8, y1 - 8, DK, t=2, b=1.5); [I(f'-200,{y} 200,{y}', w, D(M, k)) for y, w, k in ((y0 + 1.5, 2, 1.5), (y0 + 4.5, 1.4, 0.45), (y0 + 7, 1.6, 1.35), (y1 - 7, 1.6, 1.35), (y1 - 4.5, 1.4, 0.45), (y1 - 1.5, 2, 0.6))]; swirls('belt', 121.5, 5.2, D(M, 1.45), 17, -199, 198, 1.7); [O(x, 121.5, 1.8, D(M, 1.4)) for x in range(-190, 200, 17)]
def stoles(m, tr, box, x0=36, x1=64, y0=-4, y1=108):
    """Two long bands down the front of a skirt and two down its back, a lettered box near the foot of each."""
    for a, b in ((x0, x1), (200 - x0, 200 - x1)):
        a, b = min(a, b), max(a, b); c = (a + b) / 2; w = (b - a) / 2; P2(f'{a},{y0} {b},{y0} {b+2},{y1} {a-2},{y1}', m, t=6, b=2); hang_((c - 5, c + 6, -c - 5, -c + 6), y0 + 4, y1 - 24, 6, 0.4, 0.6); g2(f'{a},{y0} {a-2},{y1}', 3, tr); g2(f'{b},{y0} {b+2},{y1}', 3, tr); g2(f'{a-2},{y1} {b+2},{y1}', 3.4, tr)
        emblem_(c, y1 - 13, w - 4, 8, box); g2(f'{a},{y1-25} {b},{y1-25}', 2.2, tr)
def emblem_(c, y, w, h, m, y2=None):
    I2(f'{c-w},{y-h} {c+w},{y-h} {c+w},{y+h} {c-w},{y+h}', 1.8, m, closed=True); [I2(q, 1.7, m) for q in (f'{c-w*.6},{y+h*.6} {c-w*.6},{y-h*.5} {c-w*.2},{y+h*.2}', f'{c+w*.6},{y+h*.6} {c+w*.6},{y-h*.5} {c+w*.2},{y+h*.2}', f'{c},{y-h*.5} {c},{y+h*.6}', f'{c-w*.6},{y-h*.5} {c+w*.6},{y-h*.5}')]
def wavehem(m, dk, tr, y=118):
    """A hem of three lines rising to a point before and behind."""
    q = lambda d: f'~-204,{y-6+d} -186,{y+d} -150,{y+3+d} -60,{y+3+d} -24,{y+d} 0,{y-6+d}! 24,{y+d} 60,{y+3+d} 150,{y+3+d} 186,{y+d} 204,{y-6+d}'
    P(q(0) + ' 204,136! -204,136!', dk, t=4, b=2); g_(q(0), 4, tr); g_(q(8), 2.6, tr); g_('-204,132 204,132', 3, tr)
def crest(col, gold, blk, panel, line):
    """Demitrian's and Tervosh's shoulders: a collar plate by the neck, a framed panel over the shoulder with its end turned up to a point, another under it."""
    def pan(k=1.0):
        q = '~-50,0! 50,0! 50,48! 22,66! 0,82! -22,66! -50,48!'; P(q, gold, t=5, b=5); P('~-41,7! 41,7! 41,44! 19,59! 0,72! -19,59! -41,44!', blk, t=3, b=2); P('~-33,13! 33,13! 33,40! 15,52! 0,62! -15,52! -33,40!', panel, t=4, b=3); I('-33,13 33,13 33,40 15,52 0,62 -15,52 -33,40', 1.8, D(gold, 1.2), closed=True)
        [l1(q, 1.6, line) for s in (1, -1) for q in (f'~{s*4},18 {s*12},30 {s*22},22 {s*28},32 {s*20},38', f'~{s*2},52 {s*8},40 {s*16},46', f'~{s*24},16 {s*28},22')]; I('0,16 0,54', 1.6, line); I('-49,2 49,2', 2.4, D(gold, 1.5)); I('49,2 49,47 22,65 0,80 -22,65 -49,47 -49,2', 1.8, D(gold, 1.45)); scr(-48, 2, 48, 60, gold, 14, 4, 6)
    with form(ar(0.36, 1.25, 1.02, 0.17), ar(0.50, 1.24, 1.0, 0.18, 0.01), ar(0.61, 1.27, 1.06, 0.15, 0.0), ar(0.69, 1.40, 1.18, 0.07), step=(12, 11), rise=0.5): pan()
    with form(ar(0.18, 1.38, 1.03, 0.20), ar(0.31, 1.35, 1.04, 0.215), ar(0.44, 1.35, 1.08, 0.20), ar(0.54, 1.50, 1.22, 0.09), step=(11, 11), rise=0.5): pan()
    with form(ar(0.185, 1.55, 1.10, 0.15), ar(0.175, 1.47, 1.08, 0.18), ar(0.21, 1.37, 1.03, 0.215), step=(12, 14), thick=0.03):
        P(FULL, col, t=5, b=5); Z('~-44,6 44,6 44,30 -44,30', 1.25, 8); [S(q, 6, 0.5, 0.6) for q in ('~-36,30 -10,44 30,34', '~-40,52 0,60 40,50')]; I('-49,2 49,2', 3, D(col, 1.5)); g_('-50,76 50,76', 5, D(gold, 0.9)); scr(-46, 4, 46, 70, col, 18, 9, 7)
def crystals(main, rim_, cry, base=None, top=1.76):
    """Alturus's and Zidormi's: a robe's shoulder edged in gilt thorns with three cut crystals standing out of it, one over another."""
    def leaf():
        P(FULL, rim_, t=5, b=5); P('~-40,0! 40,0! 32,34 0,72! -32,34!', cry, t=5, b=5); [P(q, D(cry, k), t=5.4, b=2) for q, k in (('0,0 38,0 30,34 0,70', 1.18), ('-14,0 -36,0 -26,36', 0.7))]; P('~-46,0! -20,26! -8,14! 0,40! 8,14! 20,26! 46,0!', main, t=6, b=3); I('-46,0 -20,26 -8,14 0,40 8,14 20,26 46,0', 3, rim_); I('0,42 0,70', 1.8, D(cry, 1.5)); [S(q, 5, 0.5, 0.7) for q in ('~10,40 16,26 14,20', '~-12,48 -20,34 -22,24')]; scr(-30, 20, 30, 60, cry, 12, 3, 6)
    for a, b, w, n in (((0.30, 1.12, -0.01), (0.68, 1.12, -0.02), 0.17, (0.1, 1, 0)), ((0.32, 1.22, -0.01), (0.74, 1.30, -0.02), 0.185, (-0.2, 1, 0)), ((0.26, 1.33, -0.02), (0.55, top, -0.05), 0.20, (-0.6, 0.8, 0))): leaf_(a, b, w, leaf, n=n, ridge=0.05, prof=(1.0, 0.85, 0.5, 0.03), step=(13, 13))
    with form(ar(0.15, 1.42, 1.08, 0.17), ar(0.24, 1.41, 1.05, 0.215), ar(0.37, 1.36, 1.03, 0.21), ar(0.48, 1.27, 1.04, 0.16), step=(12, 12)):
        m = base or main; P('~-50,0! 50,0! 50,56! 32,50! 22,72! 10,58! 0,80! -10,58! -22,72! -32,50! -50,56!', m, t=5, b=5); [S(q, 7, 0.5, 0.7) for q in ('~-30,12 0,20 30,12', '~-34,34 0,44 34,34')]; P('~-50,16! -34,8 -18,20! 0,10 18,20! 34,8 50,16! 50,24 34,16 18,30! 0,18 -18,30! -34,16 -50,24!', D(cry, 0.95), t=6, b=2); I('-50,55 -32,49 -22,70 -10,57 0,78 10,57 22,70 32,49 50,55', 4, rim_); I('-50,55 -32,49 -22,70 -10,57 0,78 10,57 22,70 32,49 50,55', 1.2, D(rim_, 1.5)); g_('-50,3 50,3', 5, rim_)
def grip(m, y=100):
    """Fingerless gloves on a mage."""
    with gloves(off=0.012, flare=[(94, 0.0), (108, 0.006), (118, 0.014), (124, 0.012), (134, 0.0), (170, 0)]): nudehand(y, m)

# ── Archmage Xylem ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth780', 'mage'):   # a black coat piped in silver over slate silk and a white stock, bone-grey blades split with green fire on his shoulders
    BK, SL, SV, GR, WH = 'cloth:1a1c28', 'cloth:4a5e6c', 'linen:a8b0b8', 'cloth:5c7478', 'linen:d8d4dc'; pipe = lambda q, w=3.2, m=SV: g_(q, w, m); pipe2 = lambda q, w=3.2, m=SV: g2(q, w, m)
    with chest():
        X('torso', -4, 126, BK, t=3); hang_((50, 70, 92, 130, 160, 185, -50, -70, -92, -130, -160, -185), 14, 114, 9, 0.6, 1.4); [Z2(q, 1.6, 9) for q in ('~40,20 74,18 76,46 44,50', '~130,14 184,14 180,50 134,50')]
        P('~-20,-4! 20,-4! 17,40 18,126! -18,126! -17,40', SL, t=4, b=2); hang_((-9, 0, 9), 50, 122, 6, 0.6, 0.5); P('~-17,-4! 17,-4! 15,20 0,36! -15,20', WH, t=5, b=2); [S(q, 5, 0.4, 0.3) for q in ('~-12,6 -3,18 0,30', '~12,6 3,18 0,30')]; pipe('~-15,26 0,42 15,26', 3, 'linen:9cb4ac'); pipe('~-15,34 0,50 15,34', 2.6, 'linen:8ca49c')
        pipe2('~21,-4 18,40 19,126', 4.4, GR); O(0, 6, 6.4, 'silver:c8ccd4', ry=8); O(0, 6, 4, 'gem:4c74a4', ry=5.6)
        X('torso', 105, 112, D(BK, 1.4), t=4, b=2); pipe2('19,104.6 200,104.6', 2.4, GR); pipe2('~200,-4 184,2 188,10 200,14', 3, GR)
    with collar(lean=0.03, root=7): X('collar', -10, 12, BK, t=3, b=2); P('~-34,-10! 34,-10! 26,12! -26,12!', WH, t=4, b=2); pipe('~-200,-8 -40,-8 -20,12', 3.4, GR); pipe('~200,-8 40,-8 20,12', 3.4, GR)
    with gown(flare=[(0, 0.0), (60, 0.006), (90, 0.012), (114, 0.0)]):
        X('gown', -4, 114, SL, t=2); wr('gown', 22, 78, 14, 71, d=0.55, l=0.7); [Z(q, 1.25, 8) for q in ('~16,30 58,30 56,50 18,50', '~10,62 60,62 56,76 14,76')]
        P('~-76,-4! 76,-4! 76,24! 56,20 37,14! 14,20 -4,27 -40,27 -76,24!', BK, t=5, b=3); [S(q, 8, 0.5, 1.2) for q in ('~-20,4 10,10 40,4',)]; pipe('~-76,25 -40,28 -4,28 14,21 37,14 56,21 76,25', 4)
        P('~-76,86! -30,88 8,88 37,72! 66,88 76,86! 76,116! -76,116!', BK, t=4, b=2); [pipe(f'~-76,{86+d} -30,{88+d} 8,{88+d} 37,{72+d}! 66,{88+d} 76,{86+d}', 3) for d in (0, 9, 18)]
    def xhem(): X('skirt', 104, 134, SV, t=4, b=2); [I(f'-204,{y} 204,{y}', w, BK) for y, w in ((106, 3), (112, 2.4))]; I('-204,102 204,102', 4, SV); Z('~-204,124 204,124 204,136 -204,136', 0.75, 5); hang_(range(-190, 196, 26), 114, 132, 5, 0.4, 0.3)
    overskirt('cloth:342e44', SV, 'cloth:343c4e', xhem); filibelt('silver:b8b0b4', 'black:1c181c')
    with gloves(off=0.013, flare=[(94, 0.0), (108, 0.006), (118, 0.014), (124, 0.012), (134, 0.0), (170, 0)]):
        X('hand', 98, 138, 'leather:4c4238', t=2.5, b=2); [I(f'{x},98 {x+1},137', 1.7, c) for x in range(-72, 74, 7) for c in (('cloth:b09c70', 'cloth:7c3c38', 'cloth:8c98a8')[(x // 7) % 3],)]; I('-73,137 73,137', 3, 'black:18120e'); I('-73,100 73,100', 2, D('leather:4c4238', 1.5))
    slippers('leather:3c424a', 'leather:1a1a1e', 1.5)
    BO, GN = 'bone:7c746a', 'glow:6cec14'
    def split(*q):
        def go():
            P(FULL, BO, t=5, b=5); [S(p, 6, 0.6, 0.6) for p in ('~-30,4 -20,40 -6,76', '~30,4 20,40 6,76')]; scr(-44, 2, 44, 70, BO, 26, 5, 9, 1.4)
            for p in q: P(p, D(BO, 0.4), t=6, b=2); I(p.replace('!', ''), 3, D(BO, 0.4), closed=True); P(p, GN, t=3, b=1)
        return go
    bar = split('~-34,22! -12,16 0,28! 12,16 34,22! 18,46 0,64! -18,46'); BL_ = dict(prof=(1.0, 0.82, 0.42, 0.02), step=(13, 13))
    leaf_((0.28, 1.09, 0), (0.74, 1.00, 0), 0.20, bar, n=(0.2, 1, 0), ridge=0.05, **BL_); leaf_((0.28, 1.18, 0), (0.80, 1.11, 0), 0.215, bar, n=(0.1, 1, 0), ridge=0.06, **BL_); leaf_((0.24, 1.32, 0), (0.86, 1.22, 0), 0.21, bar, n=(0.15, 1, 0), ridge=0.07, **BL_)
    with form(ar(0.17, 1.50, 1.12, 0.15), ar(0.20, 1.42, 1.06, 0.20), ar(0.27, 1.36, 1.03, 0.22), ar(0.37, 1.31, 1.02, 0.20), step=(12, 12), thick=0.03):
        P(FULL, BO, t=5, b=5); [(P(q, D(BO, 0.4), t=6, b=2), I(q.replace('!', ''), 3, D(BO, 0.4), closed=True), P(q, GN, t=3, b=1)) for q in ('~-42,26! -36,20 -14,30! -16,38 -40,36', '~42,26! 36,20 14,30! 16,38 40,36')]; [S(q, 7, 0.6, 0.7) for q in ('~-40,50 0,60 40,50', '~-40,12 0,16 40,12')]; scr(-46, 2, 46, 76, BO, 24, 8, 8)
    leaf_((0.36, 1.26, 0), (0.74, 1.98, 0), 0.105, split('~-14,6! 0,2 16,14! 10,26 -4,30! -18,18', '~-10,42! 4,40 8,56! 2,64 -6,56'), n=(0, 0, 1), ridge=0.05, bow=0.0, prof=(1.25, 0.85, 0.45, 0.03), step=(16, 12))
    for q, r in (('0.24,1.42,0 0.21,1.56,0 0.23,1.72,0', [0.04, 0.03, 0.003]), ('0.30,1.42,0.02 0.30,1.55,0.03 0.35,1.68,0.03', [0.035, 0.025, 0.003]), ('0.36,1.46,-0.03 0.39,1.58,-0.04 0.45,1.70,-0.04', [0.03, 0.02, 0.003]), ('0.50,1.36,0 0.64,1.48,0 0.74,1.66,0', [0.05, 0.035, 0.003]), ('0.54,1.29,0.02 0.68,1.36,0.03 0.80,1.46,0.03', [0.045, 0.03, 0.003])): horn(q, r, BO, slot='shoulders', on='pad', sides=6)
    halo('0.46,1.46,0.05', 0.10, '70f020', alpha=0.45); halo('0.42,1.27,0.0', 0.17, '70f020', alpha=0.35)

# ── Archmage Alturus ────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth782', 'mage'):   # the Kirin Tor's violet edged in gold, a cape to the breast over grey silk, a gold band down the middle, a pale pleated skirt under a cut-away coat, crystals on his shoulders
    VI, GO, GY, PA = 'cloth:7030b8', 'gold:d09c34', 'linen:8c908c', 'linen:ece8e0'
    with chest():
        X('torso', -4, 126, VI, t=2); hang_((60, 90, 130, 165, -60, -90, -130, -165), 90, 122, 8, 0.6, 0.6)
        P('~-204,58! -150,70 -110,84! -80,98! -40,94 0,122! 40,94 80,98! 110,84! 150,70 204,58!'.replace('0,122!', '-12,116! 12,116!') + ' 204,30! -204,30!', GY, t=3, b=3); [S2(q, 9, 0.5, 0.35) for q in ('~22,70 46,82 84,74', '~24,88 50,92 86,84', '~120,60 150,56 190,48')]; Z2('~26,54 70,54 70,70 30,72', 1.25, 8); g2('~14,116 40,95 80,99 110,85 150,71 203,58', 3.2, D(GO, 0.62))
        P('~-204,-4! 204,-4! 204,52! 170,44 130,42 104,54! 84,66! 66,50 40,46! 24,28 12,18! -12,18! -24,28 -40,46! -66,50 -84,66! -104,54! -130,42 -170,44 -204,52!', VI, t=5, b=4); [S2(q, 10, 0.55, 0.7) for q in ('~40,10 56,28 60,44', '~74,6 84,30 86,54', '~120,8 130,24 128,38', '~196,20 176,28 150,20', '~196,38 170,36 140,30')]; Z2('~46,8 76,8 78,30 50,34', 1.25, 8); g2('~12,18 24,28 40,46 66,50 84,66 104,54 130,42 170,44 203,52', 5.6, GO); g2('~16,14 28,23 43,39 66,43', 1.6, D(GO, 1.4))
        P('~-11,18! 11,18! 9,60 13,126! -13,126! -9,60', GO, t=7, b=3); [I(f'{x},22 {x},125', 1.6, D(GO, k)) for x, k in ((-4, 0.45), (0, 1.5), (4, 0.45), (-8, 1.3), (8, 1.3))]; P('~-34,40! -22,32 -10,40! 0,36 10,40! 22,32 34,40! 24,52 12,54! 8,64! -8,64! -12,54! -24,52', D(GO, 0.95), t=9, b=3); [I2(q, 1.8, D(GO, k)) for q, k in (('~8,44 20,38 30,41', 1.5), ('~9,50 18,48 26,46', 0.45))]; P('-6,56 6,56 6,66 -6,66', D(GO, 1.2), t=11, b=2)
        P('~-14,-4! 14,-4! 10,10 0,20! -10,10', 'linen:d49c74', t=6, b=1); g2('~15,-4 11,10 0,21', 3, D(GO, 0.8)); [(P2('~18,-4! 40,-4! 50,14! 44,30! 36,16! 24,14! 28,28! 18,14', GO, t=8, b=3), I2('~24,0 38,4 45,20', 1.8, D(GO, 1.5)))]
        P('~-200,-4! -178,-4! -186,8 -200,20!', VI, t=7, b=2); P('~200,-4! 178,-4! 186,8 200,20!', VI, t=7, b=2); g2('~178,-4 186,8 200,20', 3, D(GO, 0.8)); P('~188,126! 200,112! 212,126!', GO, t=5, b=2); P('~-188,126! -200,112! -212,126!', GO, t=5, b=2)
    with collar(lean=0.055, root=8): P('~-200,-12! -60,-12 -14,-2! -22,14! -200,14!', VI, t=5, b=3); P('~200,-12! 60,-12 14,-2! 22,14! 200,14!', VI, t=5, b=3); g2('~200,-11 60,-11 15,-1 22,12', 3, D(GO, 0.85))
    with gown(flare=[(0, 0.0), (60, 0.006), (90, 0.014), (114, 0.002)]):
        X('gown', -4, 114, VI, t=2); wr('gown', 34, 98, 17, 81, d=0.55, l=0.8); [Z(q, 1.22, 8) for q in ('~16,60 58,60 56,78 18,78',)]
        P('~-76,-4! 76,-4! 76,38! 56,42 37,36 14,42 -20,40 -76,38!', GY, t=4, b=3); [S(q, 8, 0.5, 0.4) for q in ('~4,30 30,34 60,28', '~-60,30 -30,34 -4,30')]; g_('~-76,39 -20,41 14,43 37,37 56,43 76,39', 3, D(GO, 0.6)); P('~-76,-4! 76,-4! 76,22! 56,26 37,16! 18,26 -20,22 -76,22!', VI, t=5, b=3); [g_(f'~-76,{22-d} -20,{22-d} 18,{26-d} 37,{16-d} 56,{26-d} 76,{22-d}', 5, GO) for d in (0, 13)]
        X('gown', 97, 114, GO, t=5, b=3); I('-73,98 73,98', 2, D(GO, 1.5)); I('-73,113 73,113', 2, D(GO, 0.5)); [P(f'~{x-7},110! {x-2},101! {x+1},106 {x+6},102! {x+8},110!', D(GO, 0.4), t=6, b=1) for x in range(-62, 74, 22)]; [O(x, 105, 2.2, D(GO, 0.45)) for x in range(-51, 74, 22)]
    def ahem(): X('skirt', 108, 134, GO, t=4, b=2); Z('~-204,98 204,98 204,108 -204,108', 0.85, 5); g_('-204,109 204,109', 3, GO); [P(q, D(GO, 0.42), t=5, b=1) for x in range(-196, 200, 28) for q in (f'~{x-8},126! {x-4},116! {x},120 {x+6},114! {x+9},126!', f'~{x+12},125! {x+15},116! {x+20},118! {x+17},126!')]; I('-204,131 204,131', 2.4, D(GO, 0.6))
    overskirt(VI, GO, PA, ahem, 0.18); filibelt('silver:a4a0a8', 'black:1c1a22'); slippers('leather:7c5430', 'leather:2c1c10', 1.4)
    crystals(VI, 'gold:e0b444', 'steel:a8aca4')

# ── Highlord Demitrian ──────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth781', 'mage'):   # a robe of flame reds with violet-edged bands, a dark corset scrolled in violet with fire painted at the throat, a belt all gold buckles, framed shoulders, a gold circlet
    RE, RD, VL, NV, GO, DK, PU = 'cloth:d8381c', 'cloth:a83c1c', 'linen:8c70c8', 'cloth:26203c', 'gold:d8a838', 'leather:3a3024', 'cloth:5c2050'
    scrl = lambda q, w=3: g2(q, w, 'cloth:8c2c78')
    with chest():
        X('torso', -4, 126, DK, t=2); [I2(f'~{x},58 {x-1},84 {x},104', 2, D(DK, 0.4)) for x in range(18, 200, 11)]; [I2(f'~{x+3},58 {x+2},84 {x+3},104', 1.4, D(DK, 1.7)) for x in range(18, 200, 11)]; [O2(x + 6, y, 1.3, 'bronze:a08c60') for x in range(18, 190, 22) for y in (66, 96)]
        P2('~78,40! 122,40! 112,70 114,104! 86,104! 88,70', 'cloth:7c4418', t=3, b=2); [I2(q, 2.4, 'cloth:e0982c') for q in ('~84,48 96,64 92,84 100,102', '~116,48 104,66 108,86 100,102', '~100,44 98,70 102,90')]
        P2('~18,-4! 98,-4! 98,42! 82,50 60,58! 44,52! 30,58! 26,36', PU, t=5, b=4); P2('~204,-4! 102,-4! 102,46! 130,58 160,64 190,76! 204,78!', PU, t=5, b=4); [scrl(q) for q in ('~34,10 52,6 64,16 58,30 46,28 46,20 54,18', '~66,34 80,20 92,24 90,34 82,34', '~26,38 44,42 60,52 82,44', '~196,54 178,58 162,46 166,30 180,28 184,38 176,42', '~196,20 178,12 158,16 146,30 130,34', '~108,42 140,50 170,64 200,72', '~120,8 134,14 130,26', '~68,4 82,8 94,4')]; Z2('~40,8 80,8 80,26 44,30', 1.35, 8)
        P('~-22,-4! 22,-4! 20,40 12,62! 0,68 -12,62! -20,40', 'cloth:c86418', t=4, b=2); [(I(q, 3.4, 'cloth:7c2c0c'), I(q, 2.2, 'cloth:f0bc38')) for q in two('~16,-4 10,14 14,32 4,60', '~8,-4 4,18 8,36 1,58', '~18,14 13,24 17,38')]; g2('~23,-4 22,40 13,63', 2.6, D(PU, 0.7))
        for s in (1, -1): P(f'~{s*24},46! {s*34},52! {s*28},72! {s*18},66!', 'bronze:8c7c58', t=9, b=2); P(f'~{s*24},51! {s*30},55! {s*27},67! {s*21},63!', 'black:14100c', t=9, b=1)
        [scrl(q, 3.4) for q in ('~14,70 26,80 14,94', '~20,76 38,74')]; X('torso', 100, 126, PU, t=4, b=3); [scrl(q, 2.6) for q in ('~24,122 40,106 60,112 52,120 46,114', '~200,104 170,108 140,104 104,108', '~90,120 74,106 64,114', '~120,122 136,110 156,120', '~20,100 60,100 96,102')]
        P('0,74! 13,94! 0,116! -13,94!', 'bronze:a08c60', t=10, b=3); P('0,82! 8,94! 0,108! -8,94!', 'black:100c0a', t=10, b=1); I('0,76 11,94 0,113 -11,94', 1.2, 'bronze:e0d0a0', closed=True)
    with collar(lean=0.02, root=7): X('collar', -8, 12, PU, t=3, b=2); P('~-26,-8! 26,-8! 22,12! -22,12!', 'cloth:d07c20', t=4, b=2); [I(f'~{x},-7 {x*.8},12', 2.2, 'cloth:f0bc38') for x in (-16, -6, 6, 16)]
    with gown(flare=[(0, 0.0), (60, 0.008), (90, 0.014), (114, 0.0)]):
        X('gown', -4, 114, RE, t=2, to='cloth:9c3c18', way='v', span=(0.35, 0.75)); wr('gown', 26, 86, 16, 91, d=0.5, l=0.5); Z('~16,34 58,34 56,52 18,52', 1.2, 8)
        P('~-76,-4! 76,-4! 76,26! 56,22 37,24 14,28 -4,30 -40,28 -76,26!', NV, t=5, b=3); [g_(q, 3.8, VL) for q in ('~-76,27 -40,29 -4,31 14,29 37,25 56,23 76,27', '~8,2 24,-1 50,-1 68,3')]; S('~10,12 36,18 64,10', 9, 0.4, 1.2)
        P('~-76,86! -30,88 8,88 37,72! 66,88 76,86! 76,116! -76,116!', NV, t=4, b=2); [g_(f'~-76,{86+d} -30,{88+d} 8,{88+d} 37,{72+d}! 66,{88+d} 76,{86+d}', 3, VL) for d in (0, 9, 18)]
    with robe(wide=0.045, fold=0.02):
        X('skirt', -4, 134, RE, t=2, to='cloth:b0441c', way='v', span=(0.1, 0.8)); P2('~66,-4! 134,-4! 136,134! 64,134!', 'cloth:a04420', t=2.4, b=6); hang_(range(-194, 198, 13), 2, 112, 8, 0.6, 0.6); Z('~-206,94 206,94 206,118 -206,118', 0.72, 8); stoles('cloth:984c34', VL, VL); wavehem(RD, NV, VL)
    with belt(off=0.048):
        X('belt', 107, 136, 'cloth:a02c18', t=4, b=3); g_('-200,109.5 200,109.5', 5.6, GO); g_('-200,133.5 200,133.5', 5.6, GO); P(' '.join(f'{x},{112}! {x+4},{119 if i%2 else 114}!' for i, x in enumerate(range(60, 340, 8)) if 0) or '0,0 0,0 0,1', GO) if 0 else None
        [P2(f'~{x},111! {x+16},111! {x+13},119! {x+3},119!', GO, t=6, b=2) for x in range(76, 200, 19)]
        for x in (-58, -36, 0, 36, 58): w = 14 if x == 0 else 9; q = f'~{x-w},109! {x+w},109! {x+w+2},122 {x+w},135! {x-w},135! {x-w-2},122'; P(q, GO, t=9, b=4); P(f'~{x-w+5},115! {x+w-5},115! {x+w-5},129! {x-w+5},129!', 'cloth:8c2010' if x == 0 else D(GO, 0.4), t=8, b=1.5); I(f'~{x-w+2},111 {x+w-2},111', 1.8, D(GO, 1.6))
    grip('gold:c89c30'); slippers('leather:7c5438', 'leather:2c1c14', 1.5)
    with helm(off=0.024, tight=True) as _:
        P('~-160,109! -60,113 -40,111! 0,95! 40,111! 60,113 160,109! 160,125! 60,130 36,129! 0,137! -36,129! -60,130 -160,125!', GO, t=5, b=2); P2('~40,116! 158,113! 158,121! 40,124!', 'cloth:b42018', t=5, b=1); P('~-26,116! 0,100! 26,116! 0,132!', D(GO, 1.35), t=8, b=5); I('-24,116 0,132 24,116', 1.6, D(GO, 0.5)); I('0,102 0,130', 1.4, D(GO, 1.8)); [I2(q, 1.6, D(GO, k)) for q, k in (('~40,112 60,114 158,110', 1.6), ('~36,128 60,129 158,124', 0.5))]; X('head', 97, 109, GO, t=3, b=2) if 0 else None
    crest('gold:d8b080', 'gold:e0c088', 'black:1c140c', 'cloth:9c241c', 'gold:d8b468')

# ── Archmage Tervosh ────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth783', 'mage'):   # a gold coat corded in black over a white robe, black skirts worked in cream, framed shoulders of grey and gold
    CO, BK_, GE, SV, WS = 'linen:d08c1c', 'cloth:24242a', 'linen:e4bc88', 'linen:d8cdb0', 'linen:dcdadc'; DY = 'linen:a04410'
    e, e2 = (lambda q, w=3.2: g_(q, w, GE)), (lambda q, w=3.2: g2(q, w, GE))
    def eye(x, y): O(x, y, 5.6, GE, set='black:140c0a', ry=5.2); O(x, y, 2.8, 'black:140c0a', ry=2.6)
    with chest():
        X('torso', -4, 126, CO, t=2.5); hang_((52, 66, 82, 120, 142, 164, -52, -66, -82, -120, -142, -164), 20, 116, 9); [Z2(q, k, 9) for q, k in (('~42,6 90,6 90,30 42,34', 1.22), ('~130,8 188,8 188,44 130,40', 1.2), ('~40,96 200,96 200,126 40,126', 0.72))]
        P('~-34,-4! 34,-4! 31,60 31,126! -31,126! -31,60', BK_, t=4, b=2); P('~-18,-4! 18,-4! 17,60 18,126! -18,126! -17,60', WS, t=4.6, b=1.5); hang_((-10, -3, 5, 12), 4, 122, 5, 0.5, 0.2); [I(f'~-16,{y} 0,{y+2} 16,{y}', 1.2, 'linen:a8a4b0') for y in (32, 46, 64, 82, 96)]; e2('~34,-4 31,60 31,126'); e2('~19,-4 18,60 19,126', 2.4)
        for y in (26, 46, 64, 82): [eye(s * 42, y) for s in (1, -1)]; I(f'~-42,{y} -20,{y+1} 0,{y+5} 20,{y+1} 42,{y}', 4.4, 'black:0c0a0c'); I(f'~-39,{y-1} -20,{y} 0,{y+4} 20,{y} 39,{y-1}', 1.4, 'steel:70707c')
        [I(f'{s*200},-2 {s*200},126', 2.4, D(CO, 0.4)) for s in (1, -1)]
        for y in (24, 42, 58, 74): [(eye(s * 184, y), I(f'{s*184},{y} {s*203},{y}', 5, 'black:0c0a0c'), I(f'{s*186},{y-1.2} {s*203},{y-1.2}', 1.4, 'steel:70707c')) for s in (1, -1)]
    with collar(lean=0.02, root=8): X('collar', -6, 12, BK_, t=4, b=3); e('-200,-4 200,-4', 3); e('-200,9 200,9', 3)
    with gown(flare=[(0, 0.0), (70, 0.004), (92, 0.03), (114, 0.05)]):
        X('gown', -4, 114, BK_, t=2.5); wr('gown', 26, 86, 15, 17, d=0.6, l=1.3); P('~-76,-4! 76,-4! 76,18! 56,22 37,24 14,22 -20,18 -76,18!', CO, t=4, b=4, to=DY, way='v', span=(0.4, 0.95)); I('~-76,18 -20,18 14,22 37,24 56,22 76,18', 2.4, 'cloth:3c1408'); S('~10,8 36,12 64,6', 9, 0.4, 0.4)
        X('gown', 90, 114, 'cloth:141214', t=4, b=2); swirls('gown', 102, 5.6, SV, 18.2, -73, 72, 2); e('-73,91 73,91', 5); e('-73,112.5 73,112.5', 5)
    with robe(wide=0.055, fold=0.022):
        X('skirt', -4, 134, BK_, t=2.5); hang_(range(-190, 195, 24), 44, 108, 10, 0.6, 1.3)
        P('~-24,-4! 24,-4! 34,60 42,134! -42,134! -34,60', WS, t=3, b=2); hang_((-26, -17, -7, 3, 13, 23), 16, 132, 8, 0.6, 0.3); Z('~-34,100 34,100 40,136 -40,136', 0.85, 8)
        P2('~24,-4! 44,-4! 66,46 72,134! 42,134! 34,60', 'cloth:141214', t=5, b=2); vine(50, 40, 58, 116, 10, SV, 6, 2.4); vine(-50, 40, -58, 116, 10, SV, 6, 2.4)
        P2('~74,110! 204,110! 204,134! 74,134!', 'cloth:141214', t=4.4, b=2); swirls('skirt', 122, 7.4, SV, 21, 76, 198, 2.6); swirls('skirt', 122, 7.4, SV, 21, -198, -76, 2.6)
        P2('~42,-4! 204,-4! 204,14! 190,72! 150,72 110,60 74,38! 52,36! 46,16', CO, t=7, b=4, to=DY, way='v', span=(0.45, 0.95)); hang_([s * x for x in (62, 80, 100, 122, 146, 172) for s in (1, -1)], 0, 50, 9); e2('~74,38 110,60 150,72 189,72 204,14', 4); e2('~25,-4 35,60 43,134', 2.8); e2('~43,-4 48,18 53,36 74,39', 3.4); e2('~72,42 75,80 76,108', 3.2); e2('~77,110 130,110 203,110', 3.4); e2('~44,132 130,132 203,132', 3.6); [I2('200,-4 200,14', 2.4, D(CO, 0.4))]
        for y in (3, 13): [(eye(s * 184, y), I(f'{s*184},{y} {s*203},{y}', 5, 'black:0c0a0c')) for s in (1, -1)]
        for x0, x1 in ((-4, -13), (5, 12)): P(f'~{x0-4},-4! {x0+4},-4! {x1+5},36! {x1-5},37!', 'black:18161a', t=9, b=2); I(f'{x0-1},0 {x1-1},34', 1.4, 'steel:5c5c68')
    with belt(off=0.05):
        P('-203,117 203,117 203,126 -203,126', 'black:241c18', t=5, b=3); [(P(f'{x-8},115.5 {x+8},115.5 {x+8},127.5 {x-8},127.5', 'gold:b47c30', t=7, b=2), I(f'{x-7},117 {x+7},117', 1.4, GE)) for x in list(range(-180, -30, 30)) + list(range(40, 195, 30))]; P('-24,116 24,116 24,127 -24,127', 'black:18161a', t=6, b=3); P('~-10,108! 10,108! 12,121 9,135! -9,135! -12,121', 'black:201e24', t=10, b=4); [I(f'{x},110 {x},133', 1.6, 'steel:4c4c58') for x in (-6, 0, 6)]
    grip('leather:6c4824'); slippers('leather:6c4220', 'leather:2a180c', 1.5)
    crest('gold:b88830', 'gold:c89038', 'black:1c1610', 'steel:8c867c', 'gold:d0b060')

# ── Krasus ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cloakpath(w=(0.17, 0.25, 0.29, 0.36), up=(1.34, 1.04, 0.62, 0.17), z=(-0.235, -0.335, -0.365, -0.42)): return w, up, z
def horned(where, off=0): pass
with suit('cloth772', 'mage'):   # a near-black robe with leather let in along jagged gilt seams, piped in pewter; the Blood Elves' long cloak with a green stone; red shell shoulders with coals under them, smoking
    BK, PW, LE, GO, IN_ = 'cloth:332c2a', 'steel:706a70', 'leather:6c3c22', 'gold:9c7428', 'cloth:4c4644'; p_, p2 = (lambda q, w=3.4: g_(q, w, PW)), (lambda q, w=3.4: g2(q, w, PW))
    jag = lambda q, m=GO, w=3.2: (I2(q, w + 2, D(m, 0.35)), I2(q, w, m))
    with chest():
        X('torso', -4, 126, BK, t=2.5); hang_((56, 76, 96, 126, 150, 176, -56, -76, -96, -126, -150, -176), 50, 122, 8, 0.6, 1.0); [S2(q, 9, 0.5, 0.9) for q in ('~30,70 54,76 86,66', '~34,86 60,92 88,84', '~120,40 150,48 190,40')]; Z2('~40,16 78,16 76,44 42,46', 1.4, 9)
        P2('~4,16! 26,12 40,0! 52,10! 46,22! 52,30! 40,38! 40,50! 26,52! 18,64! 4,70!', LE, t=4, b=3); jag('40,0 52,10 46,22 52,30 40,38 40,50 26,52 18,64 4,70'); P2('~60,-4! 98,-4! 98,18! 88,14! 82,26! 74,18! 66,24! 60,10!', LE, t=4, b=3); jag('98,18 88,14 82,26 74,18 66,24 60,10 60,-4')
        P2('~204,-4! 150,-4! 140,14! 156,20! 154,36! 170,38! 176,54! 204,60!', LE, t=4, b=3); jag('150,-4 140,14 156,20 154,36 170,38 176,54 204,60')
        p2('~30,-4 22,10 6,16 4,40 4,66'); p2('~98,34 78,58 50,66 30,60 2,78', 4); p2('~98,66 70,76 44,82 26,96 14,126', 4); p2('~30,60 24,40 22,14', 2.6); [O2(x, y, 2, D(GO, 1.4)) for x, y in ((36, 10), (34, 28), (28, 42), (180, 14), (184, 34))]
        P('~-24,-4! 24,-4! 12,12 0,16! -12,12', D(PW, 0.8), t=5, b=3); p2('~26,-4 13,12 0,17', 3)
        P2('~46,96! 98,92! 98,126! 40,126!', LE, t=4, b=3); jag('46,126 48,97 72,92 98,92', GO, 3.4); P2('~204,96! 106,92! 106,126! 204,126!', LE, t=4, b=3); jag('106,126 106,92 150,95 203,97', GO, 3.4); [O2(x, 108, 3, 'silver:c8b8a0') for x in (62, 88, 124, 150, 178)]
        P('~-17,84! 0,72! 17,84! 13,104 17,126! -17,126! -13,104', D(LE, 0.85), t=7, b=4); [(I(q, 5, D(GO, 0.4)), I(q, 3, GO)) for q in ('~-17,84 0,72 17,84 13,104 17,126', '~-17,84 -13,104 -17,126')]; P('~0,82! 7,92 3,104! 9,114 0,125! -9,114 -3,104! -7,92', GO, t=9, b=3)
    with collar(lean=0.03, root=7): X('collar', -9, 12, D(PW, 0.7), t=4, b=3); p_('-200,-7 200,-7', 3); p_('~-200,8 0,10 200,8', 3)
    SKK = 'linen:ecd0b4'
    with gown(flare=[(0, 0.0), (114, 0.0)]):
        X('gown', 44, 114, SKK, t=0.5, b=0.5); [S(q, 9, 0.2, 0.12) for q in ('~20,60 30,80 26,100', '~56,58 60,78 50,96', '~-40,64 -10,60 20,64')]
        X('gown', -4, 52, BK, t=3, b=3); wr('gown', 8, 46, 9, 41, d=0.55, l=1.0); P('~14,26! 26,18! 37,26! 48,18! 60,26! 58,50! 16,50!', LE, t=4, b=3); [(I(q, 5, D(GO, 0.4)), I(q, 3, GO)) for q in ('14,26 26,18 37,26 48,18 60,26 58,50', '14,26 16,50')]; p_('-73,50.5 73,50.5', 3.4)
    with bracers(off=0.02):
        NV, CR = 'cloth:343a60', 'cloth:8c1430'; X('fore', 72, 110, NV, t=4, b=3); X('fore', 82, 97, CR, t=4.6, b=3); [S(f'~-73,{y} -20,{y+2} 30,{y-2} 73,{y}', 6, 0.5, 0.7) for y in (76, 81, 88, 93, 99, 105)]; [I(f'~-73,{y} 0,{y+1.5} 73,{y}', 1.8, D(NV, 1.6)) for y in (73.5, 101, 108.5)]; P('~20,86! 37,80! 54,86! 50,96 37,102! 24,96', 'cloth:b41838', t=6, b=2)
    with robe(wide=0.05, fold=0.02):
        X('skirt', -4, 134, BK, t=2.5); hang_((-60, -76, -92, -110, -130, -150, -170, -188, 60, 76, 92, 110, 130, 150, 170, 188), 6, 112, 9, 0.6, 1.1)
        P('~-34,0! 34,0! 42,60 24,72! 0,78! -24,72! -42,60', IN_, t=3, b=4); P('~-26,8! 0,14! 26,8! 32,56 20,64! 0,70! -20,64! -32,56', D(IN_, 0.7), t=4, b=2); P('~-3,16! 3,16! 5,28 12,36! 6,44 5,54 12,62! 0,68! -12,62! -5,54 -6,44 -12,36! -5,28', PW, t=8, b=4); I('0,18 0,64', 1.6, D(PW, 1.6))
        p2('~4,-2 34,2 42,58 24,72 0,78', 3.6); p2('~44,-4 78,10 104,40 108,84 84,112 54,118', 3); p2('~150,-4 134,30 126,80 118,112', 2.4)
        P('~-54,72! -30,82 0,88! 30,82 54,72! 58,100 30,116! 0,124! -30,116! -58,100', LE, t=5, b=4); P2('~8,92! 30,86! 46,80! 48,92! 38,92! 40,102! 28,100! 26,110! 14,104! 12,112! 4,102!', 'leather:7c3018', t=6, b=2); jag('8,92 30,86 46,80 48,92 38,92 40,102 28,100 26,110 14,104 12,112 4,102', GO, 2.4)
        P('0,84! 6,98! 20,98! 9,106! 12,120! 0,112! -12,120! -9,106! -20,98! -6,98!', GO, t=9, b=3); (I2('~54,72 58,100 30,116 0,124', 5, D(GO, 0.4)), I2('~54,72 58,100 30,116 0,124', 3, GO), I2('~54,72 30,82 0,88', 3, GO)); p2('~62,70 66,104 34,121 0,130', 2.4)
        P2('~70,24! 100,34! 104,60! 92,72! 88,60! 78,64! 76,48! 66,46!', LE, t=4, b=3); jag('70,24 100,34 104,60 92,72 88,60 78,64 76,48 66,46 70,24', GO, 2.6); X('skirt', 122, 134, 'cloth:201c1c', t=4, b=2) if 0 else None; p2('~70,121 120,119 204,121', 2.8); p2('~70,126 120,124 204,126', 1.8)
    with belt(off=0.03): X('belt', 117, 124, D(LE, 0.9), t=3, b=2); p_('-200,117.5 200,117.5', 2.4); P('~-14,112! 14,112! 12,124 0,134! -12,124', D(LE, 0.85), t=6, b=3); (I('~-14,112 -12,124 0,134 12,124 14,112', 5, D(GO, 0.4)), I('~-14,112 -12,124 0,134 12,124 14,112', 3, GO)); P('~0,113! 6,119 0,131! -6,119', GO, t=8, b=3)
    slippers('leather:34302e', 'leather:141210', 1.5)
    MR, OR, RE = 'cloth:562832', 'gold:c07c1c', 'cloth:b81814'
    def ck():
        P(FULL, MR, t=3, b=2); [S(f'~{x*.7:.0f},24 {x*.9:.0f},50 {x},74', [3, 8, 5], 0.45, 0.6) for x in (-24, -14, -5, 5, 14, 24)]
        for s in (1, -1): P(f'{s*50},0 {s*50},80 {s*34},80 {s*32},0', 'cloth:3a2a24', t=4, b=2); [g_(f'{s*a},0 {s*b},80', w, OR) for a, b, w in ((48.5, 48.5, 3.4), (32, 34, 3))]; [(I(f'~{s*41},{y} {s*37.5},{y+4} {s*41},{y+9} {s*44.5},{y+4}', 1.5, 'gold:9c7440', closed=True)) for y in range(20, 74, 13)]
        P('~-50,0! 50,0! 50,4! 34,14! 0,31! -34,14! -50,4!', RE, t=5, b=3); g_('-50,4 -34,14 0,31 34,14 50,4', 3.6, OR); g_('-40,2 -26,10 0,22 26,10 40,2', 2, OR); [P(f'{x},{y-3} {x+2},{y} {x},{y+3} {x-2},{y}', 'gold:e0b040', t=7, b=1) for x, y in ((0, 26), (-14, 18.5), (14, 18.5), (-28, 12), (28, 12), (0, 14))]
        P('-50,70 50,70 50,80 -50,80', RE, t=5, b=2); g_('-50,70 50,70', 2.4, OR); g_('-50,79 50,79', 2.4, OR); [O(x, 74.6, 1.3, 'gold:e8b848') for x in range(-46, 50, 7)]
        P('0,50! 13,64! 0,78! -13,64!', OR, t=8, b=3); P('0,54! 9.5,64! 0,74! -9.5,64!', 'gem:3c9c1c', t=9, b=3); I('0,54 0,74', 1.2, 'gem:a0f060'); I('-9,64 0,60 9,64', 1.2, 'gem:80d840')
    cloak_(ck, *cloakpath())
    SR, VG, DB = 'steel:c01c1c', 'steel:5a4a64', 'steel:4c2c2c'
    def lowr():
        P(FULL, DB, t=4, b=4); [P(f'~{x-8},42! {x},33! {x+8},42! {x+5},53 {x},61! {x-5},53', 'glow:ff2818', t=7, b=3) for x in (-32, -11, 11, 32)]; [I(f'{x},36 {x},58', 1.6, 'glow:ffa080') for x in (-32, -11, 11, 32)]; g_('-50,68 -20,66 0,72 20,66 50,68', 4, VG); g_('-50,78 50,78', 5, VG); I('-50,14 50,14', 3, D(VG, 0.7)); scr(-46, 4, 46, 76, DB, 18, 5, 7)
    with form(ar(0.40, 1.34, 0.98, 0.22), ar(0.62, 1.26, 0.94, 0.25, 0.04), ar(0.80, 1.12, 0.90, 0.235, 0.06), step=(12, 12)): lowr()
    with form(ar(0.16, 1.50, 1.12, 0.15), ar(0.24, 1.53, 1.08, 0.21), ar(0.38, 1.49, 1.05, 0.255), ar(0.54, 1.38, 1.03, 0.26, 0.02), ar(0.68, 1.23, 1.02, 0.215, 0.04), step=(10, 10), rise=0.6):
        P(FULL, SR, t=6, b=6); Z('~-30,14 30,14 34,46 -34,46', 1.25, 10); g_('-50,4 50,4', 8, VG); g_('~-50,77 -24,74 0,80 24,74 50,77', 8, VG); [g_(f'~{s*49},2 {s*47},40 {s*49},78', 6, VG) for s in (1, -1)]
        for s in (1, -1): [g_(q, w, VG) for q, w in ((f'~{s*44},24 {s*30},16 {s*16},22 {s*18},34 {s*28},34 {s*28},27', 5), (f'~{s*8},76 {s*6},56 {s*20},46 {s*34},50 {s*36},62 {s*28},64', 5), (f'~{s*0},10 {s*8},20 {s*4},34', 4), (f'~{s*20},46 {s*30},40 {s*46},44', 4))]; P(f'~{s*14},60! {s*28},56 {s*24},70! {s*14},72!', DB, t=5, b=2)
        scr(-46, 4, 46, 76, SR, 30, 7, 7)
    [halo(q, r, 'ff2010', alpha=a) for q, r, a in (('0.40,1.60,0', 0.20, 0.45), ('0.60,1.20,0.0', 0.20, 0.4), ('0.30,1.72,-0.02', 0.12, 0.3))]; [flame(q, h, 0.09, 'e01810', alpha=0.5, lean=l) for q, h, l in (('0.34,1.50,0.04', 0.30, '0.05,0,0'), ('0.46,1.44,-0.06', 0.28, '-0.05,0,0'), ('0.26,1.52,-0.02', 0.22, '-0.04,0,0'))]

# ── Haleh ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth773', 'mage'):   # a teal gown bound in slate silver, a violet front with three dark clasps, a cowl behind, a skirt open over midnight pleats
    TE, VI, NV, SL, DT = 'cloth:1c6480', 'cloth:74487c', 'cloth:1c2c54', 'linen:7c94a4', 'cloth:1a3c50'; s_, s2 = (lambda q, w=3.4: g_(q, w, SL)), (lambda q, w=3.4: g2(q, w, SL))
    with chest():
        X('torso', -4, 126, TE, t=2); [S2(q, 9, 0.45, 0.7) for q in ('~30,56 50,62 82,56', '~28,90 50,98 84,92', '~60,12 76,30 82,52', '~34,112 60,110 90,114')]; Z2('~36,26 72,24 72,48 38,50', 1.3, 9)
        P2('~54,-4! 98,-4! 98,30! 78,24 62,10', DT, t=4, b=3); P('~-16,-4! 16,-4! 14,60 10,126! -10,126! -14,60', VI, t=5, b=2); hang_((-8, 0, 8), 6, 122, 5, 0.6, 0.6); s2('~18,-4 24,14 22,40 16,70 12,126', 5); s2('~30,-4 34,18 30,44 22,74 18,126', 2.2)
        for y in (36, 58, 82): P(f'~-11,{y-5}! 11,{y-5}! 9,{y} 11,{y+5}! -11,{y+5}! -9,{y}', NV, t=9, b=3); P(f'-5,{y-3} 5,{y-3} 5,{y+3} -5,{y+3}', D(SL, 0.7), t=10, b=2); P(f'-2.5,{y-1.6} 2.5,{y-1.6} 2.5,{y+1.6} -2.5,{y+1.6}', 'black:0c1020', t=10, b=1); I(f'0,{y+5} 0,{y+15}', 2.4, NV)
        P2('~204,20! 170,8 126,-4! 118,14 132,40 160,64 184,82! 204,90!', DT, t=6, b=4); [S2(q, 9, 0.7, 1.1) for q in ('~138,20 164,38 200,46', '~142,38 168,56 200,64', '~160,58 180,72 200,78')]; P2('~204,-4! 140,-4! 160,8 184,16 204,18!', VI, t=7, b=3); s2('~132,-4 158,12 184,20 203,22', 5.4); s2('~146,-4 166,5 186,10 203,12', 2)
        P2('~204,88! 190,86! 186,104 180,126! 204,126!', VI, t=5, b=2); s2('~186,84 184,104 176,126', 4)
    with collar(lean=0.025, root=7): X('collar', -8, 12, VI, t=4, b=3); s_('-200,-6 200,-6', 2.6); I('-200,2 200,2', 2, D(VI, 0.5))
    with gown(flare=[(0, 0.0), (90, 0.004), (114, 0.022)]):
        X('gown', -4, 114, TE, t=2); wr('gown', 24, 84, 15, 51, d=0.5, l=0.7); P('~-76,-4! 76,-4! 76,16! 50,26 37,30 24,26 -20,16 -76,16!', DT, t=4, b=3); S('~10,8 36,14 64,6', 9, 0.4, 0.8); I('~-76,17 -20,17 24,27 37,31 50,27 76,17', 2, D(DT, 1.7))
        P('~32,28! 42,28! 44,62 37,72! 30,62', VI, t=4, b=2); [P(f'~{29},{y}! 45,{y}! 44,{y+4}! 30,{y+4}!', NV, t=7, b=2) for y in (50, 58, 66)]
        P('~-76,88! 0,88 20,86 37,74! 54,86 76,88! 76,116! -76,116!', D(SL, 0.8), t=5, b=2); P('~-76,95! 0,95 20,94 37,83! 54,94 76,95! 76,107! -76,107!', NV, t=4, b=2); s_('~-76,88 0,88 20,86 37,74 54,86 76,88', 4); s_('-73,113 73,113', 4)
    with robe(wide=0.05, fold=0.025):
        X('skirt', -4, 134, NV, t=2); hang_((-22, -13, -4, 5, 14, 23), 0, 130, 8, 0.7, 1.2); hang_((188, 196, -188, -196, 178, -178), 30, 130, 7, 0.7, 1.2); I('-204,132 204,132', 2.4, D(SL, 0.7))
        P2('~14,-4! 178,-4! 172,60 172,134! 36,134! 30,60', TE, t=5, b=2); hang_([s * x for x in (64, 80, 96, 112, 128, 144) for s in (1, -1)], 10, 92, 9, 0.6, 0.8); P2('~50,92! 80,100 124,100 162,92! 172,134! 36,134!', VI, t=5.4, b=2); hang_([s * x for x in (70, 100, 130) for s in (1, -1)], 100, 116, 6, 0.5, 0.6)
        P2('~38,116! 172,116! 172,134! 38,134!', 'cloth:3c506c', t=6, b=2); [P2(f'{a},121 {b},121 {b},129 {a},129', 'cloth:101a34', t=5, b=1.5) for a, b in ((70, 104), (114, 146))]; [I2(f'{a},120 {b},120', 1.6, SL) for a, b in ((70, 104), (114, 146))]; s2('40,116 172,116', 3); s2('40,133 172,133', 2.4)
        P2('~14,-4! 34,-4! 50,60 56,134! 36,134! 30,60', VI, t=7, b=2); s2('~14,-4 30,60 36,134', 3.6); s2('~34,-4 50,60 54,92 80,100', 4.4); [O2(28 + y * 0.17, y, 1.4, 'silver:c0ccd8') for y in range(14, 130, 20)]
        P2('~176,-4! 162,-4! 158,60 156,134! 172,134! 172,60', VI, t=7, b=2); s2('~178,30 173,70 173,134', 3); s2('~160,30 156,70 152,92 124,100 80,100', 4.4)
        P2('~204,-4! 84,-4! 92,20 120,40! 150,50 176,52 204,60!', DT, t=9, b=5); [S2(q, 10, 0.7, 1.1) for q in ('~100,4 140,26 200,30', '~110,20 150,38 200,44', '~92,0 120,20 150,24', '~150,46 176,40 200,14')]; I2('~92,20 120,40 150,50 176,52 204,60', 2.2, D(DT, 1.8))
    with belt(off=0.062):
        P('~-204,106! -60,106 0,112 60,106 204,106! 204,130! 60,132 24,140! 0,130! -24,140! -60,132 -204,130!', VI, t=4, b=3); P('~-204,106! -60,106 0,112 60,106 204,106! 204,120! 60,122 0,128 -60,122 -204,120!', 'cloth:40607c', t=5, b=4); [s_(q, 2.8) for q in ('~-203,107 -60,107 0,113 60,107 203,107', '~-203,120 -60,122 0,128 60,122 203,120')]; [S(q, 6, 0.5, 0.7) for q in ('~-200,113 -60,114 0,120 60,114 200,113',)]; s2('~2,130 24,139 60,131 200,130', 3.6)
    armtop(DT)
    HA = 'cloth:c89038'; horn('0,1.93,-0.33 0,2.03,-0.46 0,1.98,-0.60 0,1.76,-0.68 0,1.52,-0.66 0,1.36,-0.60', [0.06, 0.085, 0.11, 0.115, 0.08, 0.006], HA, sides=10, rings=12, slot='head', on='head', both=False); horn('0,1.95,-0.35 0,2.0,-0.42', [0.082, 0.09], 'cloth:2c7c84', slot='head', on='head', both=False, sides=10, rings=2)
    [horn(f'{x},1.94,-0.36 {x*1.7},2.02,-0.52 {x*2},1.80,-0.69 {x*1.6},1.50,-0.68', [0.02, 0.028, 0.03, 0.003], D(HA, k), slot='head', on='head', both=False, sides=5) for x, k in ((0.03, 0.75), (-0.035, 1.2), (0.0, 1.15))]

# ── Zidormi ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth779', 'mage'):   # white silk with two slate bands from shoulder to foot, gold at every edge, bare at the back and midriff, a silver bodice; a ring of light over her head
    WH, ST, GO, BK, SK = 'linen:d4dce0', 'cloth:3a4650', 'gold:c88c34', 'cloth:17151a', 'linen:b87c54'; o_, o2 = (lambda q, w=3: g_(q, w, GO)), (lambda q, w=3: g2(q, w, GO))
    with chest():
        X('torso', -4, 126, BK, t=2); hang_((70, 84, 116, 128, -70, -84, -116, -128), 20, 96, 7, 0.5, 1.2)
        P('~-32,-4! 32,-4! 24,30 22,60 26,96 26,112! 0,122! -26,112! -26,96 -22,60 -24,30', SK, t=2.5, b=1); [S(q, w, 0.35, 0.15) for q, w in (('0,56 0,108', 6), ('~-20,96 -8,104 0,106', 6), ('~20,96 8,104 0,106', 6))]; O(0, 98, 1.6, D(SK, 0.45))
        P('~-26,18! -14,20 0,26! 14,20 26,18! 26,58! 10,60 0,66! -10,60 -26,58!', 'silver:b8b0b8', t=5, b=4); S('0,26 0,64', 8, 0.6, 0.4); [Z(q, 1.35, 6) for q in ('~-22,28 -8,30 -8,46 -22,46', '~22,28 8,30 8,46 22,46')]; I('~-26,18 -14,20 0,26 14,20 26,18', 2, 'silver:e0dce0'); I('~-26,58 -10,60 0,66 10,60 26,58', 2, 'silver:78707c')
        P2('~24,-4! 58,-4! 62,40 54,80 60,126! 32,126! 30,90 26,50 30,16', ST, t=6, b=4); [S2(q, 8, 0.4, 0.8) for q in ('~40,20 50,40 46,66', '~50,56 42,64 32,62', '~40,84 44,100 42,120')]; Z2('~34,30 54,30 52,52 34,52', 1.35, 7); o2('~23,-4 29,16 25,50 29,90 31,126'); o2('~59,-4 63,40 55,80 61,126')
        P2('~204,-4! 176,-4! 180,30 184,64 178,100! 204,110!', SK, t=2.5, b=1); S('200,6 200,104', 7, 0.45, 0.2); S('-200,6 -200,104', 7, 0.45, 0.2); [S2(q, 9, 0.2, 0.12) for q in ('~190,20 182,36 186,54',)]; P2('~138,-4! 176,-4! 180,30 184,64 178,100 172,126! 140,126! 146,80 138,40', ST, t=6, b=4); [S2(q, 8, 0.4, 0.8) for q in ('~150,20 158,44 162,72',)]; o2('~177,-4 181,30 185,64 179,100 173,126'); o2('~137,-4 137,40 145,80 139,126')
        for d in (0, 9, 18): (o_(f'~-30,{100+d} 0,{112+d}! 30,{100+d}', 3.2), o2(f'62,{100+d} 138,{100+d}', 3.2), o2(f'~176,{100+d} 204,{112+d}', 3.2))
        for c in (45, 156): P2(f'{c-13},106 {c+13},106 {c+13},126 {c-13},126', 'cloth:2c1a14', t=7, b=2); emblem_(c, 116, 11, 8, 'gold:c08048')
    with collar(lean=0.015, root=6): X('collar', -12, 6, BK, t=4, b=3); o_('-200,-11 200,-11', 2); P('0,-6! 8,2! 0,13! -8,2!', 'silver:c8c8d0', t=9, b=3); P('0,-3! 5,2! 0,9! -5,2!', 'gem:5c7ca4', t=10, b=3)
    with gown(flare=[(0, 0.0), (60, 0.004), (88, 0.022), (114, 0.075)]):
        X('gown', -4, 26, SK, t=0.5, b=0.5); S('~10,14 36,20 62,14', 8, 0.2, 0.12); P('~-76,18! -20,20 14,26! 37,20 60,26! 76,18! 76,116! -76,116!', WH, t=3, b=2); o_('~-76,19 -20,21 14,27 37,21 60,27 76,19', 4); wr('gown', 32, 84, 13, 61, d=0.38, l=0.25); hang_((-60, -30, 0, 20, 54, 70), 40, 90, 7, 0.4, 0.2)
        P('~-76,86! 0,88 20,86 37,74! 54,86 76,88! 76,116! -76,116!', BK, t=4, b=2); [o_(f'~-76,{86+d} 0,{88+d} 20,{86+d} 37,{74+d}! 54,{86+d} 76,{88+d}', 3.2) for d in (0, 9, 18)]; P('~-76,107! 0,109 20,108 37,98! 54,108 76,109! 76,116! -76,116!', 'cloth:5c6070', t=5, b=2)
    with robe(wide=0.04, fold=0.02):
        X('skirt', -4, 134, WH, t=2); hang_(range(-190, 195, 16), 6, 112, 9, 0.09, 0.2); Z('~-206,96 206,96 206,120 -206,120', 0.86, 8); stoles(ST, GO, GO, 34, 62, -4, 106)
        q = lambda d: f'~-204,{112+d} -186,{118+d} -150,{121+d} -60,{121+d} -24,{118+d} 0,{112+d}! 24,{118+d} 60,{121+d} 150,{121+d} 186,{118+d} 204,{112+d}'; P(q(0) + ' 204,136! -204,136!', BK, t=4, b=2); [o_(q(d), w) for d, w in ((0, 3), (8, 3.6))]
        P('0,112! 16,122! 8,122! 0,130! -8,122! -16,122!', GO, t=6, b=2); [P(f'{s*200},112! {s*184},122! {s*192},122! {s*200},130!', GO, t=6, b=2) for s in (1, -1)]
    slippers('leather:b0702c', 'leather:5c3414', 1.4)
    crystals('gold:c08c38', 'gold:ecc050', 'steel:a89c88', 'gold:c89440', 1.62)
    with helm(off=-0.06): P('-4,40 4,40 4,48 -4,48', BK, t=0.5, b=0.5)
    R_, H_, n = 0.24, 2.27, 30
    for i in range(n): a, b = 2 * math.pi * i / n, 2 * math.pi * (i + 2.4) / n; ray(f'{R_*math.sin(a):.3f},{H_},{R_*math.cos(a):.3f}', f'{R_*math.sin(b):.3f},{H_},{R_*math.cos(b):.3f}', 0.030, 'fff0c8', alpha=0.95, tip=1.0, **HD)
    halo(f'0,{H_},0.24', 0.10, 'ffb868', alpha=0.9, **HD); halo(f'0,{H_},0', 0.32, 'ff9c40', alpha=0.3, **HD); ray(f'0,{H_-.02},0.24', f'0,{H_+.15},0.24', 0.035, 'fff4e0', tip=0.1, alpha=0.95, **HD); ray(f'0,{H_+.02},0.24', f'0,{H_-.10},0.24', 0.03, 'fff4e0', tip=0.1, alpha=0.95, **HD)

# ── Nalice ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth777', 'mage'):   # black hide and blue steel in scallops over a wine-red skirt laced in slate, amber drops at her hips, thorned leaves of violet and black on her shoulders
    BK, ST, RE, SL, AM, SK, BR = 'leather:2e2830', 'steel:5a6284', 'cloth:8c1c1c', 'steel:7c80a4', 'gem:d8901c', 'linen:ecc8a4', 'leather:3c3028'; s_, s2 = (lambda q, w=3: g_(q, w, SL)), (lambda q, w=3: g2(q, w, SL))
    def lamel(y, w, h, m=ST, where=0):   # a scalloped plate of steel, its point down
        for x in ((0,) if where == 0 else (200, -200)): P(f'~{x-w},{y}! {x-w*.5:.0f},{y+3} {x},{y+7} {x+w*.5:.0f},{y+3} {x+w},{y}! {x+w*.94:.0f},{y+h*.7:.0f}! {x+w*.45:.0f},{y+h*.8:.0f} {x},{y+h+5}! {x-w*.45:.0f},{y+h*.8:.0f} {x-w*.94:.0f},{y+h*.7:.0f}!', m, t=6, b=4); I(f'~{x-w*.94:.0f},{y+h*.7:.0f} {x-w*.45:.0f},{y+h*.8:.0f} {x},{y+h+4} {x+w*.45:.0f},{y+h*.8:.0f} {x+w*.94:.0f},{y+h*.7:.0f}', 2.4, D(m, 1.6)); [O(x + s * w * .8, y + h * .45, 1.5, D(m, 1.6)) for s in (1, -1)]
    with chest(bulge=lambda x, y: 0.02 * np.exp(-((np.abs(x) - 32) / 18) ** 2 - ((y - 44) / 15) ** 2)):
        X('torso', -4, 126, BK, t=2); P2('~4,30! 22,24 54,24 70,34! 72,54 50,66 24,66 4,60!', D(BK, 1.15), t=5, b=6, dome=True); Z2('~20,34 50,32 54,50 24,52', 1.4, 7); [S2(q, 7, 0.6, 1.0) for q in ('~4,64 30,70 70,60',)]; [O2(x, y, 1.7, SL) for x, y in ((12, 32), (28, 27), (46, 27), (62, 34), (12, 60))]; I('0,28 0,64', 2.4, 'black:0c0a10'); [I(f'{-4},{y} 4,{y+2}', 1.6, SL) for y in (52, 58)]
        P2('~8,-4! 60,-4! 72,20! 50,22 24,20! 12,28!', ST, t=6, b=5); s2('~9,-4 13,26 24,20 50,22 72,20'); [S2(q, 6, 0.6, 0.9) for q in ('~22,2 30,12 50,14', '~40,-2 48,8 60,10')]; P('~-8,-4! 8,-4! 7,16 0,24! -7,16', SK, t=3, b=1); [O(0, y, 3, D(SL, 0.8), ry=4) for y in (16, 25, 34)]; P2('~78,-4! 104,-4! 104,40! 88,44 80,24', D(ST, 0.8), t=5, b=4)
        [P2(q, D(ST, k), t=4, b=3) for q, k in (('~56,72! 100,68! 100,82! 58,86!', 0.55), ('~50,90! 100,86! 100,100! 54,104!', 0.5))]; [buckle(s * 78, y, 6, 5, SL) for s in (1, -1) for y in (78, 95)]; [I2(f'~92,{y} 86,{y+8} 92,{y+14}', 2.4, 'bone:c0b098') for y in (52, 60)]
        lamel(66, 40, 14); lamel(78, 38, 15); lamel(98, 40, 14, D(ST, 0.8))
        P2('~204,18! 170,18 150,34 146,70 160,92 204,100!', RE, t=5, b=5); hang_((190, 176, 164, -190, -176, -164), 34, 92, 8, 0.6, 0.6); P2('~204,2! 176,4! 168,16! 180,40! 204,48!', ST, t=8, b=4); s2('~204,2 176,4 168,16 180,40 204,48', 2.8); s2('~180,16 204,20', 2.4); P2('~204,-4! 180,-4! 174,2! 204,6!', RE, t=6, b=2); P2('~112,-4! 164,-4! 156,24 138,40 116,44!', D(ST, 0.75), t=5, b=4); [S2(q, 7, 0.6, 1) for q in ('~120,10 140,14 156,8', '~118,26 134,28 148,22')]; lamel(100, 40, 14, D(ST, 0.85), 1)
    with collar(lean=0.05, root=8): P('~-200,-9! -60,-9 -16,-4! -14,14! -200,14!', ST, t=5, b=3); P('~200,-9! 60,-9 16,-4! 14,14! 200,14!', ST, t=5, b=3); s2('~200,-8 60,-8 17,-3 15,12', 2.6)
    def frill(w, y, d, m, n=13, seed=2): g = np.random.default_rng(seed); a = W[w] + 3; P(f'{-a},{y-9}! ' + ' '.join(f'{-a+2*a*i/(2*n):.1f},{y+(d if i%2 else 0)+g.uniform(-1,1.5):.1f}!' for i in range(2 * n + 1)) + f' {a},{y-9}!', m, t=4, b=1.5, pat=('fur', 6))
    with gown(flare=[(0, 0.0), (20, 0.006), (52, 0.008), (58, 0.0)]):
        X('gown', -4, 114, SK, t=0.5, b=0.5); [S(q, 9, 0.18, 0.1) for q in ('~20,62 30,72 26,84',)]; X('gown', 34, 50, RE, t=3, b=2); P('~-76,40! 76,40! ' + ' '.join(f'{76-i*8:.0f},{58 if i%2 else 50}!' for i in range(20)), RE, t=3.4, b=2); [S(f'~{x},40 {x+2},54', 5, 0.5, 0.6) for x in range(-66, 74, 14)]
        X('gown', 16, 38, D(ST, 0.7), t=5, b=3); s_('-73,20 73,20', 2.4); s_('-73,37 73,37', 3.4); X('gown', 8, 17, 'cloth:9ca0b8', t=4, b=2, pat=('fur', 5)); [I(f'{x},10 {x+2},4', 1.4, 'cloth:b8bccc') for x in range(-72, 74, 5)]; I('8,28 66,28', 1.8, SL)
    with gloves(off=0.016, flare=[(60, 0.012), (72, 0.05), (84, 0.036), (98, 0.018), (108, 0.004), (120, 0.0), (170, 0)]):
        X('hand', 98, 140, 'leather:24242e', t=2.5, b=2); X('hand', 61, 70, D(ST, 0.8), t=3, b=2); X('hand', 68, 86, RE, t=5, b=3); [S(f'~-73,{y} -20,{y+2} 30,{y-1} 73,{y}', 6, 0.5, 0.6) for y in (74, 80)]
        P('~-76,86! -20,86 12,84! 37,74! 62,84! 76,86! 76,112! 56,114 37,122! 18,114 -30,112 -76,112!', ST, t=6, b=4); s_('~-76,86 -20,86 12,84! 37,74! 62,84! 76,86', 3.4); s_('~-76,111 -30,111 18,113 37,121 56,113 76,111', 2.6); [S(q, 6, 0.6, 1) for q in ('~-70,96 -30,98 0,94', '~-70,104 -30,106 6,102')]
        O(37, 97, 11, SL, ry=13); O(37, 97, 7.5, 'black:1a1008', ry=9.6); O(37, 97, 6.4, AM, ry=8.4); O(35, 93, 2, 'gem:ffe08c', ry=2.6); P('~-76,112! 14,113 37,121! 60,113 76,112! ' + ' '.join(f'{76-i*6:.0f},{(134 if i%2 else 124)}!' for i in range(26)), 'cloth:a0a4b8', t=4, b=2, pat=('fur', 7)); I('-73,139 73,139', 2, 'black:0c0c10')
    with robe(wide=0.045, fold=0.018):
        X('skirt', -4, 134, 'cloth:2a262c', t=2); hang_([s * x for x in (60, 78, 96, 114, 134) for s in (1, -1)], 40, 112, 9, 0.6, 1.4)
        P2('~44,-4! 150,-4! 140,30 116,54 84,62! 50,48', RE, t=4, b=5); [S2(q, 8, 0.5, 0.6) for q in ('~60,36 86,48 120,42', '~70,46 90,54 110,50')]; [g2(q, 2.4, D(SL, 0.55)) for q in ('~140,40 120,72 80,96 54,104', '~66,70 84,82 90,96')]
        for x, l in ((62, 24), (78, 30), (94, 32), (110, 30)): P2(f'{x-6},-4 {x+6},-4 {x+5},{l} {x-5},{l}', BR, t=7, b=3); [I2(f'{x-6},{y} {x+6},{y}', 1.6, D(BR, 0.4)) for y in range(4, l, 7)]; P2(f'~{x-6},{l}! {x},{l-4} {x+6},{l}! {x+5},{l+12} {x},{l+22}! {x-5},{l+12}', SL, t=8, b=2); P2(f'~{x-3.4},{l+3}! {x+3.4},{l+3}! {x+3},{l+11} {x},{l+17}! {x-3},{l+11}', AM, t=9, b=2)
        P2('~52,-4! 72,-4! 68,8 62,24! 58,14! 54,22!', 'cloth:5c7cac', t=9, b=2, pat=('fur', 7)); P2('~72,-4! 100,-4! 96,18! 90,8! 84,26! 78,12! 74,20!', 'cloth:4c6c9c', t=9, b=2, pat=('fur', 7)); P2('~100,-4! 134,-4! 128,12! 122,26! 114,10! 108,22!', 'cloth:5c7cac', t=9, b=2, pat=('fur', 7))
        P('~-44,-4! 44,-4! 50,60 52,134! -52,134! -50,60', RE, t=6, b=2); hang_((-26, -14, -4, 6, 16, 27), 24, 110, 9, 0.5, 0.6); Z('~-40,60 40,60 42,108 -42,108', 0.85, 9)
        P2('~34,-4! 48,-4! 54,60 56,134! 40,134! 40,60', 'cloth:3c1c28', t=7, b=2); s2('~34,-4 40,60 40,112', 2.8); s2('~48,-4 54,60 55,133', 3.4); [P2(f'~{42+y*.05:.0f},{y}! {51+y*.04:.0f},{y+6}! {42+y*.05:.0f},{y+10}!', SL, t=8, b=1.5) for y in range(4, 104, 14)]
        P('~-42,112! 0,116 42,112! 44,132! -44,132!', 'cloth:4c1820', t=7, b=2); s_('~-42,111 0,115 42,111', 2.8); s_('-46,132 46,132', 3); [g_(f'{x},130 {x+5},118 {x+10},130', 2, SL) for x in (-36, -22, -8, 6, 20)]; [P2(q, D(SL, 0.8), t=8, b=2) for q in ('~40,96! 44,110! 56,112! 44,120!',)]
        [(P(f'~{x-4},22! {x+4},22! {x+4},36 {x},50! {x-4},36', 'gem:e8981c', t=9, b=3), I(f'{x-1.4},26 {x-1.4},40', 1.3, 'gem:ffe090'), O(x, 21, 2.6, D(SL, 0.8))) for x in (-20, -7, 7, 20)]
        lamel(-6, 34, 15); lamel(4, 28, 14)
        P2('~204,-4! 158,-4! 160,40 166,76 184,94 204,98!', RE, t=6, b=2); hang_((192, 180, -192, -180), 30, 90, 8, 0.5, 0.6); P2('~160,-4! 146,-4! 148,44 156,84 178,104 204,108! 204,97! 184,92 168,76 161,44', 'cloth:3c2434', t=8, b=2); s2('~161,-4 162,44 168,75 184,92 203,97', 2.8); s2('~146,-4 148,44 156,84 178,104 203,108', 3.4); [P2(f'~{q[0]},{q[1]-5}! {q[0]+7},{q[1]}! {q[0]},{q[1]+5}!', SL, t=9, b=1.5) for q in ((152, 20), (152, 40), (156, 60), (163, 78))]
        [(P(f'~{s*x-3},22! {s*x+3},22! {s*x+3},36 {s*x},50! {s*x-3},36', 'gem:e8981c', t=9, b=3)) for x in (195, 185, 175) for s in (1, -1)]; lamel(-6, 34, 15, ST, 1); lamel(4, 28, 14, ST, 1)
        P2('~60,114! 204,114! 204,134! 60,134!', 'cloth:201e24', t=5, b=2); s2('60,113 204,113', 2.6); s2('60,133 204,133', 2.4); [I2(f'~{x},117 {x+3},124 {x},131', 2, D(SL, 0.6)) for x in range(68, 200, 7)]; s2('~140,96 148,88 156,110', 2)
    with belt(off=0.066):
        X('belt', 105, 137, D(ST, 0.7), t=4, b=3); [s_(f'-200,{y} 200,{y}', 2) for y in (106, 136)]; [P2(f'~{x},108! {x+24},108! {x+20},121! {x+24},134! {x},134! {x+5},121!', D(ST, 0.95), t=6, b=3) for x in (56, 84, 112)]; [O2(x, 121, 2, D(SL, 1.3)) for x in (62, 90, 118)]; [(lamel(y, w, 11, ST, k)) for k in (0, 1) for y, w in ((101, 42), (113, 38), (125, 32))]
    slippers('leather:201e24', 'leather:0c0c10', 1.6)
    TV, VV = 'leather:3a2834', 'steel:7c58b4'
    def thorn():
        P(FULL, TV, t=5, b=5); I('0,0 0,78', 5, D(TV, 0.5)); [l1(q, 2.6, VV) for s in (1, -1) for q in (f'~{s*2},70 {s*10},50 {s*30},38 {s*46},36', f'~{s*2},50 {s*12},34 {s*26},20 {s*46},14', f'~{s*2},28 {s*10},14 {s*20},2', f'~{s*18},44 {s*26},56 {s*40},60', f'~{s*20},27 {s*34},28 {s*30},38')]; [l1(f'{s*46},0 {s*46},80', 6, D(VV, 0.8)) for s in (1, -1)]; scr(-40, 4, 40, 74, TV, 16, 6, 6)
    for a, b, w, n in (((0.26, 1.18, 0.10), (0.62, 1.02, 0.14), 0.13, (0.2, 1, 0.2)), ((0.26, 1.18, -0.10), (0.60, 1.00, -0.16), 0.13, (0.2, 1, -0.2)), ((0.22, 1.30, 0.04), (0.84, 1.20, 0.05), 0.17, (0, 1, 0)), ((0.24, 1.32, -0.07), (0.78, 1.32, -0.12), 0.16, (-0.1, 1, 0)), ((0.20, 1.35, -0.02), (0.60, 1.62, -0.05), 0.17, (-0.6, 0.8, 0))): leaf_(a, b, w, thorn, n=n, ridge=0.05, bow=-0.05, prof=(0.7, 1.0, 0.62, 0.03), step=(16, 13))
    with helm(off=0.004, tight=True): P('0,121! 2,126.5! 7,128! 2,129.5! 0,137! -2,129.5! -7,128! -2,126.5!', 'silver:ece8f0', t=6, b=2)

# ── Baron Sablemane ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
def runes_(w, pts, m, s=1.0):
    """Letters of light burnt into cloth."""
    L = ('~-5,-6 4,-7 5,0 -3,1 4,7', '~-5,6 -2,-6 1,5 5,-6', '~5,-6 -4,-3 4,2 -5,7', '~0,-7 0,7 -5,3', '~-5,0 0,-6 5,0 0,6 -5,-6')
    for i, (x, y) in enumerate(pts): q = '~' + ' '.join(f'{x+float(a)*s:.1f},{y+float(b)*s:.1f}' for a, b in (p.split(',') for p in L[i % 5].lstrip('~').split())); I(q, 4 * s, D(m, 0.3)); I(q, 2.1 * s, m)
with suit('cloth776', 'mage'):   # flame-orange silk wound with oxblood, a runed front bound in pewter; vipers' heads of fire enamel on his shoulders, fel burning in their throats; a brown cloak
    OR, MA, PK, GR, WH, RD = 'cloth:e08020', 'cloth:641020', 'gem:d83068', 'steel:747474', 'linen:e4e0e0', 'cloth:b81c28'; p_, p2 = (lambda q, w=3.2: g_(q, w, GR)), (lambda q, w=3.2: g2(q, w, GR))
    with chest():
        X('torso', -4, 126, OR, t=2); [S2(q, 10, 0.8, 0.8) for q in ('~40,60 64,54 98,40', '~40,72 70,66 100,54', '~36,112 60,108 98,98')]; Z2('~46,46 90,30 96,44 50,62', 1.2, 8); P2('~40,72! 70,74 204,76! 204,102! 70,100 34,96!', MA, t=4, b=3); [S2(q, 7, 0.6, 0.9) for q in ('~50,82 90,86 196,86', '~50,92 90,94 196,94')]
        P2('~204,-4! 110,-4! 120,30 160,60 204,70!', RD, t=3, b=3)
        P('~-60,-4! 60,-4! 52,30 38,56 30,84 32,126! -32,126! -30,84 -38,56 -52,30', MA, t=5, b=3); hang_((-20, -8, 8, 20), 10, 120, 7, 0.6, 1.0); p2('~58,14 50,34 38,56 30,84 33,126', 4)
        P('~-16,-4! 16,-4! 12,6 0,18! -12,6', WH, t=6, b=2); [S(q, 4, 0.4, 0.2) for q in ('-8,0 0,12', '8,0 0,12')]; [P(f'~{s*26},-2! {s*44},4! {s*36},16! {s*24},10!', 'copper:b8542c', t=7, b=3) for s in (1, -1)]
        pk = lambda q, w=2.2: (I2(q, w + 2, D(PK, 0.3)), I2(q, w, PK))
        [pk(q) for q in ('~14,24 6,28 0,36', '~28,36 22,32 16,38 24,44 32,42', '~12,46 18,54 12,64', '~0,56 5,60 0,66', '~34,64 20,70 8,68 0,76', '~30,92 14,90 6,84 0,92', '~28,112 16,108 8,114 0,108')]
    with collar(lean=0.03, root=7): X('collar', -9, 12, WH, t=3, b=2); P2('~204,-9! 50,-9! 34,12! 204,12!', MA, t=5, b=3); p2('~204,-8 50,-8 35,11', 2.4)
    with gown(flare=[(0, 0.0), (114, 0.0)]):
        X('gown', -4, 114, OR, t=2); wr('gown', 6, 50, 11, 23, d=0.7, l=0.7); [P(f'~{x},{y}! {x+12},{y-2.5} {x+26},{y+1}! {x+12},{y+3}', 'cloth:7c1828', t=1, b=1) for x, y in ((-60, 14), (-24, 24), (14, 12), (30, 26), (4, 36), (44, 38), (-50, 34))]; X('gown', 45, 52, 'silver:989898', t=6, b=3); [S(f'{x},46 {x},51', 4, 0.5, 0.6) for x in range(-66, 74, 12)]
    with gloves(off=0.016, flare=[(56, 0.03), (62, 0.075), (72, 0.07), (90, 0.028), (102, 0.03), (106, 0.004), (114, 0.0), (170, 0)]):
        X('hand', 104, 143, 'cloth:e0601c', t=2.5, b=2); [S(q, 6, 0.6, 0.7) for q in ('~4,114 30,118 66,112', '~-60,118 -36,122 -12,118', '~10,130 40,126 68,132')]; I('-73,141 73,141', 2.4, 'cloth:882c0c')
        X('hand', 57, 96, MA, t=4, b=3); hang_(range(-64, 74, 16), 60, 92, 7, 0.5, 1.2); I('-73,58.5 73,58.5', 2.4, D(MA, 1.8)); runes_('hand', ((8, 66), (6, 78), (8, 89), (68, 66), (66, 78), (68, 89)), PK, 0.85); X('hand', 94, 105, 'silver:8c8c8c', t=6, b=3); swirls('hand', 99.5, 2.8, 'silver:c4c4c4', 14, -73, 72, 1.3); [I(f'-73,{y} 73,{y}', 1.4, c) for y, c in ((95, 'silver:c8c8c8'), (104, 'steel:444444'))]
    with robe(wide=0.05, fold=0.022):
        X('skirt', -4, 134, MA, t=2); [P2(q, OR, t=3, b=4) for q in ('~44,-4! 70,-4! 90,30 120,76 144,104! 120,96 84,60 60,24', '~84,-4! 108,-4! 130,40 160,84 176,106! 150,84 116,44', '~124,-4! 150,-4! 164,30 186,66 204,88! 204,104! 176,72 146,34', '~40,16! 62,48 84,82 104,104! 74,84 50,50')]; [S2(q, 7, 0.7, 0.8) for q in ('~58,4 84,42 122,86', '~98,4 124,46 160,92', '~138,2 162,42 196,84', '~50,36 72,70 92,94')]; [I2(q, 2, 'cloth:8c1c24') for q in ('~74,2 96,34 128,80', '~112,2 136,42 168,88')]
        P('~-26,-4! 26,-4! 30,40 40,134! -40,134! -30,40', MA, t=6, b=2); hang_((-16, 0, 16), 10, 90, 8, 0.6, 1.0); p2('~26,-4 30,40 40,134', 4.4); p2('~50,-4 54,30 50,60 62,112', 2.6); p2('~160,60 168,90 170,112', 2)
        [pk(q) for q in ('~18,16 8,20 0,30', '~0,34 6,38 0,44', '~22,50 12,60 4,54', '~14,70 20,80 8,84', '~0,58 0,72')]
        P('~-26,84! -20,90 -20,104 -10,100! -6,108! 6,108! 10,100! 20,104 20,90 26,84! 30,106 18,124 8,132! -8,132! -18,124 -30,106', 'silver:a09c9c', t=8, b=3); [P(f'~{s*5},114! {s*13},110! {s*12},119! {s*5},122!', 'gem:e02c60', t=9, b=1.5) for s in (1, -1)]; P('~-3,122! 3,122! 0,130!', 'black:281418', t=9, b=1)
        P2('~42,100! 204,100! 204,108! 44,108!', 'cloth:301018', t=5, b=2) ; X('skirt', 116, 134, GR, t=4, b=2) if 0 else P2('~42,112! 204,112! 204,134! 42,134!', 'steel:5c5c5c', t=6, b=3); [g2(f'43,{y} 204,{y}', w, GR) for y, w in ((100, 3), (112, 3.4), (133, 3))]; [I2(f'~{x-4},116 {x},126 {x+4},116', 1.6, 'steel:94908c') for x in range(52, 200, 10)]
    with belt(off=0.058):
        X('belt', 105, 137, GR, t=5, b=4); [I(f'-200,{y} 200,{y}', w, c) for y, w, c in ((107, 2, 'steel:a8a8a8'), (110, 1.4, 'steel:3c3c3c'), (132, 1.4, 'steel:3c3c3c'), (135.5, 2, 'steel:9c9c9c'))]; scr(-200, 108, 200, 134, GR, 50, 3, 7)
        for x in (46, 92, 138, 184): P2(f'~{x-14},112! {x+12},112! {x+14},130! {x-12},130!', MA, t=6, b=2); runes_('belt', ((x, 121), (-x, 121)), PK, 0.9)
        P('~-24,107! 24,107! 27,121 15,134 0,141! -15,134 -27,121', D(GR, 1.15), t=8, b=4); [(O(s * 8, 119, 7, 'steel:383838'), P(f'~{s*2},118! {s*8},112 {s*14},117! {s*10},126 {s*4},126!', PK, t=9, b=2)) for s in (1, -1)]
    slippers('cloth:c4481c', 'steel:505050', 1.4)
    def ck():
        BR = 'wood:5c4430'; HM = 'cloth:8c2c1c'; P(FULL, BR, t=3, b=2); [S(f'~{x*.7:.0f},24 {x*.9:.0f},50 {x},74', [3, 7, 5], 0.55, 0.6) for x in (-34, -24, -14, -5, 5, 14, 24, 34)]
        P('~-50,0! 50,0! 50,14! 20,26 0,40! -20,26 -50,14!', 'cloth:4c1410', t=5, b=3); [I(f'~-48,{y-16} -20,{y-7} 0,{y+7} 20,{y-7} 48,{y-16}', 3, HM) for y in (20, 26, 32)]; P('~-36,0! 36,0! 28,10 0,22! -28,10', 'cloth:7c241c', t=6, b=3); [(P(f'~{s*6},4! {s*14},1 {s*20},6! {s*12},11!', 'copper:c86844', t=8, b=3), P(f'~{s*2},13! {s*8},11 {s*6},18! {s*1},20!', 'copper:c86844', t=8, b=2)) for s in (1, -1)]
        for y, d in ((46, 0), (64, 3)): q = f'~-50,{y-4}! -32,{y-6} -18,{y+3} 0,{y+7}! 18,{y+3} 32,{y-6} 50,{y-4}!'; I(q, 4.4, 'cloth:2c100c'); I(q, 2.6, HM); S(q.replace('!', ''), 9, 0.4, 0.3)
        P('-50,73 50,73 50,80 -50,80', 'cloth:201412', t=5, b=2); [I(f'-50,{y} 50,{y}', 2, HM) for y in (73, 79.4)]; [I(f'{x},74.5 {x},78', 1.2, 'linen:c8b8a4') for x in range(-42, 50, 12)]; [I(f'{s*49},0 {s*49},80', 2.6, HM) for s in (1, -1)]
    cloak_(ck, *cloakpath((0.17, 0.25, 0.29, 0.35), (1.34, 1.04, 0.62, 0.21)))
    LV, FE, FC, BN = 'steel:a08ca8', 'steel:d85c10', 'gold:ecaa34', 'bone:f0e0c4'
    def redp(rn=True):
        P(FULL, LV, t=5, b=5); P('~-42,8! 42,8! 42,62! 20,60 0,70 -20,60 -42,62!', RD, t=3, b=3); I('-49,2 49,2', 2, D(LV, 1.4)); I('~-49,78 0,79 49,78', 2, D(LV, 1.4)); [S(q, 7, 0.5, 0.6) for q in ('~-36,40 0,48 36,40',)]; scr(-48, 60, 48, 78, LV, 16, 4, 6); rn and runes_('pad', ((-32, 44), (32, 44)), 'gem:e83048', 0.9)
    with form(ar(0.24, 1.32, 0.99, 0.23), ar(0.42, 1.28, 0.95, 0.255, 0.03), ar(0.56, 1.18, 0.90, 0.25, 0.06), step=(12, 12)): redp(False)
    with form(ar(0.165, 1.64, 1.12, 0.14), ar(0.175, 1.48, 1.06, 0.19), ar(0.26, 1.38, 1.00, 0.235), ar(0.42, 1.36, 0.98, 0.25, 0.03), step=(12, 12), thick=0.03): redp()
    def scute():   # the serpent's brow: fire enamel between ridges of bone gold
        P(FULL, FE, t=5, b=5); [P(q, 'steel:a81c10', t=6, b=3) for q in ('~-36,14! -16,10 -14,40! -32,48!', '~36,14! 16,10 14,40! 32,48!')]; [(I(q, w + 2, D(FC, 0.4)), I(q, w, FC), I(q, w * 0.4, BN)) for q, w in (('~0,0 -4,30 0,78', 6), ('~-48,0 -44,30 -30,56 -8,74', 6), ('~48,0 44,30 30,56 8,74', 6), ('~-48,30 -24,28 -4,44', 4), ('~48,30 24,28 4,44', 4), ('-50,78 50,78', 6))]; scr(-44, 4, 44, 76, FE, 24, 5, 7)
    def viper(o, u, z, k, yaw, big):
        """A serpent's head with its jaws wide, from its nape at (o, u, z), k its size, looking out and yaw round."""
        c_, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); at = lambda a, b, c: f'{o+(a*c_-c*s_)*k:.3f},{u+b*k:.3f},{z+(a*s_+c*c_)*k:.3f}'; arc = lambda a, top, low, w: ' '.join(at(a, low + (top - low) * max(math.cos(q), 0) ** 0.8, w * math.sin(q)) for q in np.linspace(math.pi / 2, -math.pi / 2, 7)); KW = dict(slot='shoulders', on='pad'); st = (15, 15) if big else (26, 26)
        with form(arc(-0.10, 0.26, -0.06, 0.13), arc(0.08, 0.34, 0.04, 0.17), arc(0.26, 0.31, 0.12, 0.155), arc(0.40, 0.20, 0.09, 0.085), step=st, rise=0.6): scute()
        with form(arc(-0.10, -0.30, 0.0, 0.12), arc(0.10, -0.34, -0.12, 0.13), arc(0.28, -0.32, -0.16, 0.10), arc(0.42, -0.24, -0.17, 0.05), step=st, rise=0.6): scute()
        for y, b, r in ((0.105, 0.14, 0.034), (-0.105, 0.14, 0.034)): horn(f'{at(0.32,b+0.02,y)} {at(0.375,b-0.05,y)} {at(0.37,b-0.15,y*0.9)}', [r * k, r * k * 0.7, 0.002], BN, sides=5 if big else 4, **KW)
        for y in (0.075, -0.075): horn(f'{at(0.34,-0.22,y)} {at(0.385,-0.14,y)} {at(0.375,-0.07,y*0.9)}', [0.026 * k, 0.018 * k, 0.002], BN, sides=5 if big else 4, **KW)
        [horn(f'{at(x,0.27,y)} {at(x-0.03,0.38,y*1.1)}', [0.035 * k, 0.002], FC, sides=4, **KW) for x, y in ((0.32, 0.0), (0.14, 0.10), (0.14, -0.10)) if big or not y]; horn(f'{at(-0.06,-0.02,0)} {at(0.06,-0.02,0)} {at(0.20,-0.01,0)} {at(0.27,0,0)}', [0.02, 0.15 * k, 0.13 * k, 0.004], 'glow:d8f030' if big else 'glow:ffa818', sides=8, rings=5, **KW)
        halo(at(0.20, 0.0, 0), 0.20 * k, 'b0ff20' if big else 'ff9018', alpha=0.8 if big else 0.6, **KW)
    viper(0.32, 1.40, 0.0, 0.98, 0, True); viper(0.30, 1.27, 0.20, 0.50, 38, False); viper(0.30, 1.27, -0.20, 0.50, -38, False)
    [flame(q, h, w, c, alpha=a, lean=l) for q, h, w, c, a, l in (('0.42,1.68,0.0', 0.30, 0.12, '18c030', 0.8, '0.03,0,0'), ('0.36,1.68,0.05', 0.22, 0.08, '30e040', 0.7, '-0.04,0,0.02'), ('0.48,1.66,-0.05', 0.20, 0.08, '18a828', 0.7, '0.05,0,-0.02'))]; halo('0.42,1.72,0', 0.11, 'c8e020', alpha=0.7)

# ── Lord Itharius ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth778', 'mage'):   # glossy green hide in antler tracery, bones laced down a green apron, rope and beaked skulls, a cloak of peacock's eyes, carved masks with wooden wings on his shoulders
    GN, GD, BO, WD, RP, DK, LM = 'leather:2c7430', 'leather:1c4c28', 'bone:b09488', 'leather:6c4638', 'cloth:a08c34', 'leather:363232', 'gem:98d010'; b_, b2 = (lambda q, w=4: g_(q, w, BO)), (lambda q, w=4: g2(q, w, BO))
    def rope(w, y0, y1, step=13):
        X(w, y0, y1, RP, t=8, b=5); a = W[w]
        for i in range(-int(a // step) - 1, int(a // step) + 2): x = i * step; I(f'~{x-3},{y0} {x+4},{(y0+y1)/2} {x+2},{y1}', 3, 'leather:28220c'); I(f'~{x+2},{y0+1.5} {x+9},{(y0+y1)/2} {x+7},{y1-1.5}', 1.8, 'cloth:d8c464')
    with chest():
        X('torso', -4, 126, GD, t=2); P2('~4,-4! 98,-4! 98,40! 70,52 40,50 18,56! 6,40', GN, t=4, b=5); P2('~6,64! 40,60 98,62! 98,122! 8,122!', GN, t=4, b=5); P2('~204,-4! 102,-4! 102,50! 150,62 204,58!', GN, t=4, b=5); P2('~204,68! 102,64! 102,122! 204,122!', GN, t=4, b=5); [Z2(q, 1.5, 7) for q in ('~40,14 70,12 74,30 44,34', '~24,74 60,70 62,88 28,92', '~130,16 180,16 180,36 130,36')]; [S2(q, 8, 0.6, 1.0) for q in ('~30,36 60,40 92,30', '~20,104 54,98 92,104', '~24,-2 30,14 26,30', '~120,84 160,88 200,82')]
        [O2(x, y, 2, 'gold:c89c48') for x, y in ((36, 22), (44, 30), (54, 34))]
        b2('~12,54 30,46 48,54 66,50 76,38 90,44', 5); b2('~30,47 36,38 46,40', 3.6); b2('~66,50 78,56 92,54', 3.6); b2('~0,68 18,62 34,70 60,66 78,72 98,66', 5); b2('~34,70 40,80 54,80', 3.6); b2('~60,66 72,60 84,62', 3.4); b2('~0,86 14,76 26,84 20,96', 3.6); b2('~98,98 74,96 56,108 30,102 14,114', 4.4); b2('~200,60 160,64 130,56 104,58', 4.4); b2('~200,20 170,14 140,24 110,10', 3.6); b2('~200,100 160,96 130,106 104,98', 4)
        P('~-15,18! 0,10 15,18! 19,38 10,56 0,62! -10,56 -19,38', D(BO, 0.6), t=7, b=4); I('~-15,18 0,10 15,18 19,38 10,56 0,62 -10,56 -19,38', 3.4, BO, closed=True); P('~-9,24! 0,20 9,24! 10,36 6,42! 4,52! -4,52! -6,42! -10,36', 'leather:a8584c', t=9, b=4); [P(f'~{s*2},32! {s*7},29! {s*6.5},36! {s*3},37!', 'black:200c0a', t=9, b=1) for s in (1, -1)]
        P('~-20,-4! 20,-4! 12,8 0,14! -12,8', D(GD, 0.8), t=5, b=2); b2('~21,-4 13,8 0,15', 3)
    with collar(lean=0.04, root=7): X('collar', -9, 12, GN, t=4, b=3); b_('-200,-7 200,-7', 2.6)
    with gown(flare=[(0, 0.0), (114, 0.0)]):
        X('gown', -4, 114, 'leather:2c6c34', t=2, pat=('drake', 11, 13)); X('gown', -4, 22, GN, t=5, b=4); Z('~14,2 60,2 58,14 16,14', 1.5, 6); b_('~-73,23 0,20 37,27 73,21', 4); b_('~4,4 24,14 37,4 54,14 70,4', 3); X('gown', 100, 114, DK, t=3, b=2)
    with gloves(off=0.018, flare=[(56, 0.02), (62, 0.045), (70, 0.03), (90, 0.022), (98, 0.034), (104, 0.004), (120, 0.0), (170, 0)]):
        X('hand', 104, 142, DK, t=2.5, b=2); X('hand', 60, 104, DK, t=3, b=2); [S(q, 6, 0.5, 1.0) for q in ('~-60,76 -40,80 -20,76', '~-60,88 -36,90 -14,86')]; rope('hand', 57, 70, 13); rope('hand', 95, 105, 13)
        for x in (37, -52): (I(f'~{x-12},92 {x-13},80 {x},71 {x+13},80 {x+12},92', 7.4, 'black:141010'), I(f'~{x-12},92 {x-13},80 {x},71 {x+13},80 {x+12},92', 4.4, 'bone:d8c4b8')); O(x, 82, 6.6, 'black:141808', ry=8); O(x, 82, 5.2, LM, ry=6.6); O(x - 1.6, 79, 1.5, 'gem:e8ff90')
        l1('~18,124 30,114 50,116 54,126 40,128 36,122', 3, 'bone:9c8880'); I('-73,140 73,140', 2, D(DK, 0.5)); l1('-73,109 73,109', 2.4, 'bone:9c8880')
    with robe(wide=0.052, fold=0.02):
        X('skirt', -4, 134, 'leather:4c443e', t=2, pat=('fur', 12)); P2('~204,20! 90,60! 96,134! 204,134!', 'cloth:1c5030', t=2.5, b=3); feath = lambda x, y, l, m: (P2(f'~{x-7},{y}! {x+7},{y}! {x+6},{y+l*.6:.0f} {x},{y+l}! {x-6},{y+l*.6:.0f}', m, t=5, b=3), I2(f'{x},{y+2} {x},{y+l-2}', 1.3, D(m, 1.6)))
        for r_, y in enumerate((86, 74, 62)): [feath(x + r_ * 5, y, 34, D('cloth:2c7048', 0.75 + 0.18 * ((x // 11 + r_) % 3))) for x in range(82, 200, 11)]
        P2('~50,-4! 204,-4! 204,52! 160,60 110,66! 80,60 56,40', 'leather:4c443e', t=6, b=3, pat=('fur', 14)); hang_([s * x for x in (70, 90, 110, 130, 150, 172, 192) for s in (1, -1)], 2, 56, 8, 0.7, 0.9); [O2(108, 66, r, m) for r, m in ((21, 'steel:3c3a3c'), (17, 'steel:5c5a5c'), (10, 'steel:747274'))]; P2('~62,46! 84,54! 90,70! 70,64!', 'steel:444244', t=7, b=3)
        P('~-46,-4! 46,-4! 52,50 60,104! 34,112! 0,116! -34,112! -60,104! -52,50', WD, t=5, b=4); P('~-24,-4! 24,-4! 28,30 42,56 44,92 26,102! 0,106! -26,102! -44,92 -42,56 -28,30', 'cloth:2c6c40', t=5, b=3); Z('~-20,0 20,0 24,34 -24,34', 1.35, 9); [I2(q, w, D(WD, k)) for q, w, k in (('~25,-4 29,30 43,56 45,92 26,103 0,107', 3, 1.7), ('~45,-4 51,50 58,102 34,110 0,114', 2.6, 1.6), ('~35,-4 40,30 50,60 52,94', 1.6, 0.45))]
        for y in (42, 53, 64): [b_(f'~{s*2},{y+8} {s*14},{y+2} {s*28},{y+2} {s*42},{y-5}', 7) for s in (1, -1)]; [(O2(43, y - 6, 3.2, BO), O2(40, y - 2.5, 2.6, BO))]
        O(0, 84, 21, 'leather:1c3020', ry=15); I(G.circle(0, 84, 19, 13), 4.6, 'black:141a14', closed=True); I(G.circle(0, 84, 19, 13), 3, 'steel:7c847c', closed=True); [b_(q, 3.4) for q in ('~-24,74 -8,82 8,92 14,86 6,80 -8,92 -14,86 -4,78 24,74',)]
        P('~-66,108! -34,115 0,119! 34,115 66,108! 72,134! -72,134!', 'leather:5c3024', t=4, b=3); hang_((-54, -42, -28, -14, 0, 14, 28, 42, 54), 110, 124, 7, 0.7, 0.9); P2('~60,60! 78,96 100,124! 100,134! 64,134!', WD, t=6, b=3); I2('~61,62 79,96 101,124', 2, D(WD, 1.7)); X('skirt', 122, 134, 'leather:5c3024', t=6, b=3); [I(f'-204,{y} 204,{y}', w, D('leather:5c3024', k)) for y, w, k in ((123, 2, 1.7), (133, 2, 0.5))]; [O(x, 128, 3.2, LM, set='leather:2c160c') for x in range(-190, 200, 22)]
    with belt(off=0.06):
        rope('belt', 108, 122, 14); X('belt', 122, 132, DK, t=5, b=3); [P2(f'~{x-4},{118}! {x+4},118! {x+2},130 {x},138!', 'cloth:3c7c30' if i % 2 else 'cloth:8c8430', t=9, b=2) for i, x in enumerate(range(34, 200, 14))]; [O2(x + 7, 122, 3.2, LM) for x in range(34, 194, 28)]
        P('~-18,106! 0,100 18,106! 21,118 12,128! 0,132 -12,128! -21,118', 'bone:c8ac94', t=10, b=5, dome=True); [P(f'~{s*4},116! {s*12},112! {s*13},120! {s*6},122!', 'black:201410', t=11, b=1) for s in (1, -1)]
    horn('0,0.665,0.35 0,0.59,0.385 0,0.47,0.365', [0.045, 0.035, 0.003], 'leather:5c3022', slot='waist', on='hips', both=False, sides=8, rings=6)
    slippers('leather:3c2c30', 'leather:181214', 1.5)
    def ck():
        TG, GG = 'cloth:28483c', 'cloth:2c7c50'; P(FULL, 'cloth:2c6c28', t=3, b=2); P('~-40,0! 40,0! 40,75! -40,75!', TG, t=4, b=2, pat=('drake', 9, 7)); [I(f'{s*46},2 {s*46},78', 2, 'cloth:a09838') for s in (1, -1)]; zig(76, 4, 'cloth:3c9c30', 14, -52, 52, 3, t=5, pat=('fur', 5)); [I(f'{s*40},0 {s*40},75', 2, 'cloth:48a03c') for s in (1, -1)]
        for y, k in ((9, 1.1), (32, 0.75), (47, 0.75), (69, 1.0)):
            [(I(f'~-40,{y-12+d} -22,{y-3+d} 0,{y+4+d}! 22,{y-3+d} 40,{y-12+d}', 2.6, 'cloth:183024'), I(f'~-40,{y-12+d} -22,{y-3+d} 0,{y+4+d}! 22,{y-3+d} 40,{y-12+d}', 1.5, GG)) for d in (0, 3.5)]
            for r, m in ((25, 'cloth:247060'), (19, 'cloth:1c4c70'), (13, 'gem:2458e0'), (7, 'gem:7038e0')): r *= k; P(f'~{-r},{y-1}! {-r*.45:.1f},{y-r*.24:.1f} 0,{y-r*.42:.1f}! {r*.45:.1f},{y-r*.24:.1f} {r},{y-1}! {r*.4:.1f},{y+r*.26:.1f} 0,{y+r*.36:.1f}! {-r*.4:.1f},{y+r*.26:.1f}', m, t=6 + 8 / r, b=1.5)
            I(f'~{-24*k:.1f},{y-1} 0,{y+9*k:.1f} {24*k:.1f},{y-1}', 1.4, 'gem:50c0a0')
    cloak_(ck, *cloakpath((0.16, 0.24, 0.28, 0.36), (1.34, 1.04, 0.62, 0.17)))
    CW = 'wood:4c2c20'
    def wing():
        P('-40,0! 40,0! 50,66! 30,80! -50,62!', CW, t=5, b=6); [I(q, 5, D(CW, 0.35)) for q in ('~-30,0 -26,40 -30,70', '~-8,0 -4,40 -4,74', '~14,0 18,40 20,76', '~34,0 38,40 36,76')]; [I(q, 1.8, D(CW, 1.7)) for q in ('~-27,0 -23,40 -27,70', '~-5,0 -1,40 -1,74', '~17,0 21,40 23,76')]; [P(f'~{x-5},{y}! {x+5},{y}! {x+4},{y+13} {x-4},{y+13}', 'wood:2c5840', t=6, b=2) for x, y in ((-38, 24), (-16, 34), (6, 28), (28, 40), (-16, 56), (8, 54))]; I('-39,1 39,1 49,66 30,79 -49,61', 2.6, D(CW, 1.5), closed=True); [S(q, 5, 0.6, 0.7) for q in ('-44,18 44,20', '-44,48 44,52')]; scr(-46, 2, 46, 74, CW, 24, 4, 8, 1.4)
    with form(ar(0.16, 1.40, 1.06, 0.18), ar(0.28, 1.40, 1.03, 0.225), ar(0.44, 1.36, 1.00, 0.24), ar(0.58, 1.24, 0.96, 0.24, 0.03), step=(12, 12)):
        P(FULL, CW, t=5, b=5); [P(f'~{x-6},{34}! {x+6},34! {x+7},76! {x-7},76!', 'wood:2c5840' if i % 2 else D(CW, 0.85), t=6, b=3) for i, x in enumerate(range(-42, 50, 14))]; rope('pad', 0, 12, 10) if 'pad' in W else None; P('~-50,0! 50,0! 50,13! -50,13!', RP, t=8, b=4); [I(f'~{x},0 {x+4},6 {x+2},13', 2.4, 'leather:28220c') for x in range(-46, 50, 9)]; g_('-50,30 50,30', 5, D(CW, 1.2)); g_('-50,77 50,77', 5, D(CW, 1.2)); scr(-46, 14, 46, 76, CW, 20, 7, 8, 1.5)
    for s in (1, -1):
        for a, b, w in (((0.22, 1.32, s * 0.13), (0.25, 1.74, s * 0.27), 0.085), ((0.30, 1.32, s * 0.14), (0.60, 1.66, s * 0.29), 0.105), ((0.38, 1.26, s * 0.15), (0.74, 1.46, s * 0.26), 0.10)): leaf_(a, b, w, wing, n=(0.0, 0.25, s), ridge=0.012, prof=(0.62, 0.85, 1.05, 1.15), step=(17, 14), thick=0.03)
        [horn(f'{x},1.24,{s*0.245} {x+0.005},1.17,{s*0.27} {x+0.01},1.08,{s*0.275}', [0.016, 0.024, 0.002], c, slot='shoulders', on='pad', sides=5) for x, c in ((0.22, 'bone:d8c890'), (0.26, 'cloth:b8a040'), (0.36, 'bone:d8c890'), (0.46, 'cloth:b8a040'))]; [horn(f'{x},1.265,{s*0.24} {x},1.225,{s*0.265}', [0.03, 0.03], 'gem:7c9820', slot='shoulders', on='pad', sides=8, rings=4) for x in (0.24, 0.34, 0.44)]
        horn(f'0.54,1.20,{s*0.10} 0.72,1.17,{s*0.13} 0.92,1.10,{s*0.16}', [0.014, 0.030, 0.002], 'cloth:1c4030', slot='shoulders', on='pad', sides=4, flat=0.3); horn(f'0.54,1.17,{s*0.05} 0.70,1.11,{s*0.06} 0.88,1.00,{s*0.07}', [0.012, 0.026, 0.002], 'cloth:2c5c40', slot='shoulders', on='pad', sides=4, flat=0.3)
    with form(*dish((0.52, 1.40, 0.0), 0.19, 0.34, 0.20, yaw=90, pitch=8, prof=(0.6, 1.0, 0.95, 0.7, 0.35)), step=(8, 8), rise=0.7):
        MK = 'wood:7c5c48'; P(FULL, MK, t=5, b=6); P('~-50,0! 50,0! 50,22! 20,18 0,30 -20,18 -50,22!', D(MK, 1.2), t=8, b=6); [(P(f'~{s*6},40! {s*20},24 {s*42},22! {s*38},38 {s*22},46!', 'black:1c100c', t=5, b=2), P(f'~{s*12},38! {s*22},29 {s*37},27! {s*33},36 {s*22},41!', 'glow:c4f818', t=7, b=1.5)) for s in (1, -1)]; P('~-12,36! 12,36! 14,58 0,78! -14,58', D(MK, 0.55), t=9, b=5); I('0,40 0,74', 2, D(MK, 1.4)); [I(f'~{s*46},50 {s*26},56 {s*16},70', 4, D(MK, 0.45)) for s in (1, -1)]; scr(-46, 2, 46, 76, MK, 24, 9, 8)
    [halo(f'0.70,1.42,{z}', 0.06, 'a8f010', alpha=0.5) for z in (0.09, -0.09)]

# ── Alexstrasza ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('plate774', 'knight'):   # the Queen of Dragons: red and gold over black leather and bare skin, a plate of white scales down her front, a dragon's tail of gold behind, great horns bound in gold and hung with rose stones
    GO, G2, RD, BK, SK, SV, PK = 'gold:d89428', 'gold:f0bc48', 'cloth:a81414', 'leather:30323a', 'linen:b87c58', 'steel:c4c4cc', 'gem:d81890'; q_, q2 = (lambda q, w=4.5: g_(q, w, GO)), (lambda q, w=4.5: g2(q, w, GO))
    def stone(x, y, r=5, h=1.35): O(x, y, r + 2.6, D(GO, 0.8), ry=(r + 2.6) * h); O(x, y, r, D(PK, 0.5), ry=r * h); O(x, y - r * .1, r * .8, PK, ry=r * h * .8); O(x - r * .3, y - r * .5, r * .28, 'gem:ffb0e8')
    def skin(w, y0, y1): X(w, y0, y1, SK, t=0.5, b=0.5)
    def chev(y, w, d, m=SV): P(f'{-w},{y}! 0,{y+d}! {w},{y}! {w*.86:.1f},{y+12}! 0,{y+d+15}! {-w*.86:.1f},{y+12}!', m, t=8, b=3); I(f'{-w*.86:.1f},{y+12} 0,{y+d+14} {w*.86:.1f},{y+12}', 1.8, D(m, 0.45))
    with chest(bulge=lambda x, y: 0.03 * np.exp(-((np.abs(x) - 32) / 18) ** 2 - ((y - 46) / 15) ** 2)):
        X('torso', -4, 126, BK, t=2); [S2(q, 6, 0.8, 0.9) for q in ('~72,92 88,96 104,92', '~70,102 90,106 108,102', '~72,112 90,116 108,112')]; P('~-62,-4! 62,-4! 66,20 50,34 0,54! -50,34 -66,20', SK, t=1, b=1); S('~0,22 1,36 0,50', 6, 1.0, 0.2); [S2(q, 9, 0.22, 0.3) for q in ('~8,40 24,30 44,28', '~10,2 30,6 54,2')]; P2('~204,-4! 118,-4! 126,30 160,48 204,52!', SK, t=1, b=1); S('200,0 200,50', 6, 0.5, 0.2); S('-200,0 -200,50', 6, 0.5, 0.2)
        P2('~3,52! 14,34 34,40! 46,30 72,28! 84,44 76,64 50,72 16,70!', RD, t=6, b=6, dome=True); [q2(q, w) for q, w in (('~4,52 12,38 24,36 32,46 26,56 16,54 18,46', 5), ('~32,46 44,30 74,27 90,40', 6), ('~84,44 82,60 62,72 40,68 16,72 2,64', 5.5), ('~54,42 64,40 68,50 58,58 46,56', 3.6))]
        P2('~2,72! 20,76 60,76 104,66! 104,88! 50,92 24,90 3,98!', RD, t=5, b=3); [(I2(q, 6.4, D(GO, 0.4)), I2(q, 4.2, GO)) for q in ('2,82 12,92 22,80 32,92 44,80 56,90 70,78 84,86 104,76',)]; q2('~3,99 24,91 50,93 104,89', 4.6); q2('~88,42 104,38', 5); q2('~92,64 104,62', 4); stone(0, 58, 6.5)
        P('~-24,94! 0,104! 24,94! 30,126! -30,126!', SV, t=6, b=4); [chev(y, w, 8) for y, w in ((92, 24), (105, 27), (118, 29))]; q2('~4,103 25,94 31,126', 5); [P2(q, GO, t=8, b=4) for q in ('~32,100! 46,94 56,98! 48,108 38,126! 31,126!',)]; q2('~62,92 58,108 64,126', 3.6)
        P2('~204,54! 170,52 140,38! 134,56 150,70 142,90 130,96! 150,104 170,126! 204,126!', GO, t=8, b=6); [S2(q, 9, 0.8, 1.0) for q in ('~196,60 172,66 150,60', '~196,80 176,86 158,84', '~194,102 178,108 162,104')]; g2('~203,56 170,54 142,40', 3.4, G2); g2('~142,42 136,56 152,70 144,90 134,96 152,105 170,126', 3.4, G2); P2('~128,54! 108,52 104,60! 104,88! 128,90!', RD, t=4, b=3); q2('~106,54 130,56', 4); q2('~106,90 130,92', 4)
    with collar(lean=0.0, root=7): X('collar', -14, 4, RD, t=5, b=3); [g_(f'-200,{y} 200,{y}', 4, GO) for y in (-13, 3)]; P('~-14,-15! 14,-15! 12,2 0,14! -12,2', GO, t=9, b=4); stone(0, -3, 5)
    with gown(flare=[(0, 0.0), (112, 0.0)]):
        skin('gown', -4, 20); P('~-76,14! -20,18 37,10! 60,16 76,14! 76,114! -76,114!', BK, t=2, b=2); wr('gown', 26, 70, 10, 31, d=0.7, l=0.8); [q_(q, 3.8) for q in ('~-76,34 -20,34 20,34 37,26! 54,34 76,34', '~-76,44 -20,44 20,44 37,54! 54,44 76,44')]; [P(q, GO, t=8, b=3) for q in ('~30,30! 37,16! 44,30! 40,40 37,52! 34,40',)]
    PTS = '-50,0! 50,0! 50,57! 0,80! -50,57!'
    for sg in (1, -1):
        with form(*[' '.join(f'{sg*(x+o)*1.0:.3f},{u:.3f},{z:.3f}' for x in (-0.075, 0, 0.075)) for u, z, o in ((1.24, -0.27, 0.185), (0.95, -0.33, 0.215), (0.62, -0.37, 0.25), (0.44, -0.41, 0.27))], slot='chest', on='chest', both=False, thick=0.012, step=(24, 28)): P(PTS, RD, t=3, b=2); hang_((-20, 6, 26), 4, 60, 9, 0.6, 0.6); [g_(q, 6, G2) for q in ('~-20,12 14,18 22,28 0,34 -14,28', '~20,36 -14,42 -20,52 6,58')]; g_('0,79 48,56 48,1', 7, GO); g_('0,79 -48,56 -48,1', 7, GO)
    with form(ar(0.13, 1.36, 1.12, 0.15), ar(0.22, 1.39, 1.09, 0.20), ar(0.36, 1.37, 1.08, 0.215), ar(0.48, 1.30, 1.10, 0.20, 0.02), step=(24, 24)):
        P('~-50,0! 50,0! 50,46! 38,40! 34,66! 20,52! 12,80! 0,60! -12,80! -20,52! -34,66! -38,40! -50,46!', GO, t=7, b=6); [S(q, 8, 0.9, 1.0) for q in ('~0,6 -2,30 0,56', '~22,6 24,30 32,56', '~-22,6 -24,30 -32,56', '~36,8 42,26 44,40', '~-36,8 -42,26 -44,40')]; [I(q, 2.4, G2) for q in ('-50,45 -38,39 -34,65 -20,51 -12,79 0,59 12,79 20,51 34,65 38,39 50,45', '-50,2 50,2', '~10,4 12,30 12,70', '~-10,4 -12,30 -12,70')]; Z('~-50,0 50,0 50,16 -50,16', 1.25, 8)
    SHD = dict(slot='shoulders', on='pad')
    for q, w in (('0.34,1.34,-0.06 0.50,1.38,-0.10 0.60,1.48,-0.12 0.62,1.68,-0.13', 0.10), ('0.32,1.34,0.08 0.50,1.34,0.12 0.59,1.40,0.14 0.60,1.54,0.15', 0.08)): horn(q, [w, w * 0.95, w * 0.7, 0.004][-len(q.split()):], GO, sides=5, rings=6, flat=0.4, **SHD)
    for (o, u, lo, dp), y1, m in (((0.36, 1.27, 0.99, 0.175), 0.56, 'cloth:c8c8cc'), ((0.28, 1.29, 1.00, 0.18), 0.46, 'cloth:e4e4e8')):
        with form(ar(o, u, lo, dp), ar(o + 0.12, u - 0.03, lo + 0.01, dp + 0.005), ar(y1 + 0.12, u - 0.08, lo + 0.03, dp - 0.015), step=(28, 24), rise=0.6): zz = ' '.join(f'{50-i*5},{80 if i%2 else 58-(i%4)*4}!' for i in range(21)); P(f'-50,0! 50,0! {zz}', m, t=4, b=3, pat=('fur', 16)); [S(f'~{x},4 {x+2},40 {x},{72}', 6, 0.7, 0.8) for x in range(-45, 50, 10)]
    with gloves(off=0.018, flare=[(56, 0.03), (64, 0.05), (80, 0.03), (98, 0.022), (108, 0.012), (124, 0.004), (170, 0)]):
        X('hand', 98, 172, BK, t=2.5, b=2); X('hand', 60, 112, RD, t=4, b=3); P('~-76,58! 76,58! 76,68! 62,74 58,92! 76,100! 76,114! 50,112 37,122! 24,112 -20,112 -76,114! -76,100! -20,98 14,92! 12,74 -10,68 -76,70!', GO, t=8, b=5); P('~20,60! 37,54! 54,60! 56,80 37,98! 18,80', GO, t=10, b=6); stone(37, 76, 9); [S(q, 7, 0.8, 1.0) for q in ('~-70,64 -30,64 6,66', '~-70,107 -30,106 10,106', '~20,104 37,112 56,104')]; g_('~-76,113 -20,111 24,111 37,121 50,111 76,113', 2.6, G2); [P(q, GO, t=8, b=3) for q in ('~8,128! 24,122! 37,126! 52,122! 66,128! 62,140 37,146! 12,140',)]; [S(f'{x},128 {x},142', 4, 0.9, 0.6) for x in (22, 37, 52)]; [P(f'~{x-5},148! {x+5},148! {x},162!', GO, t=7, b=2) for x in (16, 30, 44, 58)]; P('~-60,70! -28,70! -28,96! -60,96!', SV, t=5, b=3); [I(f'~-60,{y} -44,{y+6} -28,{y}', 1.8, D(SV, 0.5)) for y in (74, 82, 90)]
    HN = dict(slot='hands', on='lowerarm.l')
    horn('0.66,1.21,0.0 0.55,1.25,0.0 0.45,1.32,0.0 0.38,1.46,0.0', [0.045, 0.07, 0.055, 0.003], GO, sides=6, rings=9, flat=0.55, **HN); [horn(f'0.62,1.18,{z*.09} 0.52,1.20,{z*.14} 0.45,1.25,{z*.18}', [0.03, 0.045, 0.003], G2, sides=5, rings=5, **HN) for z in (1, -1)]; [horn(f'0.68,1.13,{z*.10} 0.73,1.13,{z*.15} 0.80,1.10,{z*.17}', [0.03, 0.03, 0.002], GO, sides=5, rings=4, **HN) for z in (1, -1)]
    with belt(off=0.03):
        P2('~20,112! 60,104 100,108! 140,104 204,100! 204,132! 140,130 100,134! 60,130 26,136!', GO, t=8, b=6); P2('~40,116! 90,115! 90,124! 44,125!', RD, t=5, b=3); [S2(q, 6, 0.8, 1.0) for q in ('~100,110 104,120 100,132', '~120,108 126,120 122,130')]; g2('~22,113 60,106 100,110 140,106 200,102', 2.4, G2); g2('~28,135 60,129 100,133 140,129 200,131', 2.4, G2); P('~-26,108! 0,116! 26,108! 18,132 0,146! -18,132', SV, t=7, b=4); [chev(y, w, 7) for y, w in ((106, 24), (118, 19))]; q_('~-27,107 -19,133 0,147 19,133 27,107', 5)
    with legs(off=0.034):
        X('torso', 116, 178, SK, t=0.5, b=0.5); P('~-26,116! 26,116! 26,140 14,160 6,178! -6,178! -14,160 -26,140', RD, t=4, b=3); [chev(y, w, 9, m) for y, w, m in ((124, 20, GO), (135, 17, SV), (146, 13, GO), (156, 9, SV))]; q2('~27,116 27,140 15,160 7,178', 4.4); P2('~204,116! 120,116! 128,140 160,158 204,178!', RD, t=4, b=3); q2('~118,118 128,141 160,159 203,176', 4.4); q2('~40,118 60,130 100,126 118,118', 4)
        skin('leg', -4, 40); S('~-6,4 -2,18 -8,32', 9, 0.3, 0.3); X('leg', 34, 88, BK, t=3, b=2); wr('leg', 50, 86, 8, 41, d=0.6, l=0.8); Z('~-14,46 14,46 12,80 -12,80', 1.3, 9); [(I(f'-66,{y} 66,{y}', 5, D(GO, 0.4)), I(f'-66,{y} 66,{y}', 3.4, GO)) for y in (35, 42, 49)]; [P(f'~{x-6},30! {x},22! {x+6},30! {x},44!', GO, t=7, b=3) for x in (33, -33)]
    LG = dict(slot='legs', on='hips')
    def lo(): P('~-50,0! 50,0! 50,30! 30,56 14,80! -14,80! -30,56 -50,30!', SK, t=1, b=1); P('-20,0! 20,0! 12,80! -12,80!', RD, t=4, b=3); [chev(y, w, 9, m) for y, w, m in ((-2, 18, SV), (14, 16, GO), (30, 14, SV), (46, 11, GO))]; [g_(f'{x*21},0 {x*13},80', 5, GO) for x in (1, -1)]
    loins(lo)
    def strip(rows, m, both=False, tip=True, plain=False):
        with form(*[' '.join(f'{o+x*w:.3f},{u:.3f},{z-abs(x)*0.02*(1 if z > 0 else -1):.3f}' for x in (-1, 0, 1)) for u, z, o, w in rows], both=both, thick=0.014, step=(26, 22), **LG):
            P('-50,0! 50,0! 50,62! 0,80! -50,62!', m, t=3, b=2); hang_((-24, 4, 26), 2, 60, 10, 0.5, 0.6)
            if plain: I('-47,0 -47,61 0,78 47,61 47,0', 4, D(GO, 0.6)); return
            [g_(q, 4, G2) for q in ('~0,34 -18,42 -8,50 -26,58', '~0,34 18,42 8,50 26,58', '~0,24 -6,36 0,48 6,36 0,24', '~-28,40 -20,50 -30,56', '~28,40 20,50 30,56')]; P('~-50,52! -28,62 0,56! 28,62 50,52! 50,62! 0,80! -50,62!', GO, t=7, b=4); g_('-47,0 -47,54', 7, GO); g_('47,0 47,54', 7, GO); P('0,58! 10,66! 0,76! -10,66!', D(PK, 0.6), t=9, b=2); P('0,60! 7,66! 0,73! -7,66!', PK, t=10, b=2)
    strip(((0.58, 0.29, 0, 0.055), (0.40, 0.345, 0, 0.085), (0.22, 0.40, 0, 0.105), (0.08, 0.45, 0, 0.115)), RD)
    [strip(((0.52, -0.22, s_ * 0.13, 0.07), (0.34, -0.29, s_ * 0.17, 0.09), (0.18, -0.34, s_ * 0.20, 0.10), (0.06, -0.38, s_ * 0.22, 0.10)), 'cloth:840c0c', plain=True) for s_ in (1, -1)]
    with form(*[' '.join(f'{0.05+w*math.cos(q):.3f},{u-0.03*math.cos(q):.3f},{0.02+w*0.92*math.sin(q):.3f}' for q in np.linspace(1.15, -1.25, 9)) for u, w in ((0.62, 0.235), (0.50, 0.29), (0.38, 0.33), (0.24, 0.35))], thick=0.022, step=(26, 22), rise=0.5, **LG):   # ribbed gold wings over red on the outside of her thighs, a spear's point below
        P('~-50,4! -20,0! 20,0! 50,4! 46,24 38,34! 34,50 14,60! 0,80! -14,60! -34,50 -38,34! -46,24', RD, t=5, b=4); [g_(q, 8, GO) for q in ('~-48,5 -20,2 20,2 48,5', '~-47,16 -24,14 0,24! 24,14 47,16', '~-42,28 -22,26 0,38! 22,26 42,28', '~-49,6 -46,24 -36,34 -33,50 -14,59 0,78', '~49,6 46,24 36,34 33,50 14,59 0,78')]; P('~0,38! 8,50 0,66! -8,50', GO, t=9, b=4); [S(q, 6, 0.6, 0.8) for q in ('~-34,8 0,14 34,8', '~-32,22 0,32 32,22')]
    # the tail: scale on scale of gold from the small of her back to her calf, a barb at each side of every joint
    SP_ = [(0.86, -0.235, 0.175), (0.72, -0.28, 0.18), (0.58, -0.33, 0.16), (0.44, -0.375, 0.13), (0.31, -0.415, 0.095), (0.19, -0.45, 0.062), (0.08, -0.48, 0.033)]
    for i, (a, b) in enumerate(zip(SP_, SP_[1:])):
        (u, z, w), (u2, z2, w2) = a, b
        with form(*[' '.join(f'{x*w_:.3f},{uu-0.02*abs(x):.3f},{zz-0.055*(1-abs(x)**1.5):.3f}' for x in (-1, -0.5, 0, 0.5, 1)) for uu, zz, w_ in ((u, z + 0.02, w * 0.85), ((u + u2) / 2, (z + z2) / 2, w * 1.02), (u2 - 0.04, z2 - 0.045, w * 0.86))], both=False, thick=0.016, step=(26, 40), slot='waist', on='hips'):
            P('~-50,0! 50,0! 50,48! 26,58 0,80! -26,58 -50,48!', GO, t=7, b=6); [S(q, 10, 1.0, 1.0) for q in ('~-20,6 -24,30 -18,56', '~20,6 24,30 18,56')]; Z('~-50,0 50,0 50,16 -50,16', 0.55, 8); P('~-7,4! 7,4! 5,50 0,74! -5,50', G2, t=10, b=4); I('~-49,48 -26,57 0,78 26,57 49,48', 3.4, G2)
        [horn(f'{s_*w*.8:.3f},{(u+u2)/2:.3f},{(z+z2)/2:.3f} {s_*w*1.25:.3f},{(u+u2)/2-.03:.3f},{(z+z2)/2-.01:.3f} {s_*w*1.42:.3f},{(u+u2)/2-.10:.3f},{(z+z2)/2-.02:.3f}', [0.24 * w, 0.17 * w, 0.002], GO, slot='waist', on='hips', both=False, sides=3, rings=3) for s_ in (1, -1)]
    with boots(flare=[(28, 0.05), (44, 0.045), (60, 0.02), (90, 0.006), (150, 0)]):
        X('boot', 34, 138, SV, t=3, b=2); [I(f'~{s_*66},{y} {s_*50},{y+7} {s_*36},{y}', 2, D(SV, 0.45)) for y in range(58, 100, 9) for s_ in (1, -1)]; P('~-38,36! 38,36! 34,70 28,104! -28,104! -34,70', RD, t=5, b=3); q2('~38,38 33,70 28,104', 6); P('~-66,34! 66,34! 66,46! 36,50 20,62! 0,56! -20,62! -36,50 -66,46!', GO, t=9, b=6); P('~0,56! 9,72 0,100! -9,72', GO, t=9, b=5); [S(q, 7, 0.8, 1) for q in ('~-60,40 0,48 60,40',)]; shoe_(D(BK, 0.9), 'leather:20140c'); aband(-6, 4, GO, t=8); aband(10, 17, GO, t=8); aline(-1, 2.4, G2); P('~-30,136! 0,130! 30,136! 34,157! -34,157!', GO, t=9, b=5)
        [P(f'~{x-7},138! {x+7},138! {x+4},150 {x},157! {x-4},150', G2, t=11, b=3) for x in (-20, 0, 20)]
    KN = dict(slot='feet', on='lowerleg.l')
    with form(*[' '.join(f'{0.15+w*math.sin(q):.3f},{u-d*abs(math.sin(q)):.3f},{z-0.11*(1-math.cos(q)):.3f}' for q in np.linspace(-1.35, 1.35, 7)) for u, z, w, d in ((0.45, 0.175, 0.13, -0.05), (0.37, 0.215, 0.155, -0.02), (0.28, 0.21, 0.15, 0.0), (0.17, 0.18, 0.09, 0.0))], thick=0.022, step=(24, 24), rise=0.6, **KN):
        P('~-50,0! -36,14! -18,10! 0,0! 18,10! 36,14! 50,0! 48,36 24,54 0,80! -24,54 -48,36', GO, t=8, b=6); [S(q, 9, 0.9, 1.0) for q in ('~-40,14 -30,34 -12,58', '~40,14 30,34 12,58')]; O(0, 36, 15, D(GO, 0.6), ry=17); O(0, 36, 11, D(PK, 0.5), ry=13); O(0, 35, 9, PK, ry=10.6); O(-3, 30, 2.8, 'gem:ffb0e8'); I('-49,2 -36,15 -18,11 0,2 18,11 36,15 49,2', 2.6, G2); I('~-48,36 -24,54 0,78 24,54 48,36', 2.6, G2)
    horn('0.28,0.34,0.07 0.33,0.42,0.07 0.34,0.55,0.06', [0.05, 0.04, 0.002], GO, sides=5, rings=6, flat=0.6, **KN); horn('0.04,0.34,0.08 0.02,0.42,0.08 0.03,0.50,0.08', [0.035, 0.03, 0.002], GO, sides=5, rings=5, flat=0.6, **KN); horn('0.15,0.42,0.19 0.15,0.49,0.21 0.15,0.57,0.19', [0.04, 0.035, 0.002], G2, sides=5, rings=5, **KN)
    [horn(f'{0.17+x},0.11,0.27 {0.17+x*1.1},0.11,0.34 {0.17+x*1.15},0.03,0.39', [0.034, 0.034, 0.002], GO, slot='feet', on='foot.l', sides=5, rings=5) for x in (-0.065, 0, 0.065)]
    # her crown and horns
    H2 = dict(slot='head', on='head'); HB = 'leather:26262c'
    with helm(off=0.022, tight=True): P('~-112,108! -80,92 -44,98 -14,94! 0,80! 14,94! 44,98 80,92 112,108! 104,134 90,150! 84,126 60,112 30,112 0,126! -30,112 -60,112 -84,126 -90,150! -104,134', GO, t=8, b=5); [S2(q, 7, 0.8, 1.0) for q in ('~20,104 48,104 78,102', '~90,112 94,126 92,140')]; g_('~-110,109 -80,94 -44,100 -14,96 0,82 14,96 44,100 80,94 110,109', 2.6, G2); g_('~-90,148 -84,126 -60,113 -30,113 0,125 30,113 60,113 84,126 90,148', 2.6, G2); stone(0, 104, 6.5)
    horn('0,1.86,0.335 0,2.00,0.355 0,2.13,0.33', [0.05, 0.045, 0.002], GO, both=False, sides=5, rings=5, **HD if 0 else dict(slot='head', on='head')); horn('0.11,1.88,0.32 0.14,1.98,0.345 0.15,2.07,0.33', [0.04, 0.036, 0.002], GO, sides=5, rings=5, **H2); horn('0.28,1.80,0.20 0.36,1.86,0.21 0.41,1.97,0.17', [0.05, 0.045, 0.002], GO, sides=5, rings=6, flat=0.5, **H2)
    horn('0.20,1.94,0.04 0.34,2.06,-0.01 0.50,2.10,-0.05 0.64,2.12,-0.08 0.72,2.22,-0.09', [0.075, 0.085, 0.082, 0.072, 0.058], HB, sides=7, rings=8, **H2); horn('0.33,2.055,-0.005 0.42,2.09,-0.03 0.50,2.10,-0.05', [0.098, 0.100, 0.096], GO, sides=10, rings=3, **H2); [horn(f'{a},{b},-0.02 {a+.03},{b+.006},-0.026', [0.108, 0.108], G2, sides=10, rings=2, **H2) for a, b in ((0.325, 2.05), (0.475, 2.095))]
    horn('0.715,2.20,-0.09 0.755,2.30,-0.09 0.755,2.42,-0.09 0.72,2.52,-0.09', [0.066, 0.054, 0.034, 0.003], GO, sides=8, rings=7, **H2); [horn(f'{o},{u},-0.09 {o+.006},{u+.025},-0.09', [r_, r_ * 0.97], G2, sides=7, rings=2, **H2) for o, u, r_ in ((0.722, 2.215, 0.074), (0.752, 2.30, 0.063), (0.757, 2.38, 0.05))]
    horn('0.77,2.27,-0.05 0.80,2.17,-0.04', [0.012, 0.012], GO, sides=4, rings=2, **H2); horn('0.80,2.18,-0.04 0.80,2.10,-0.04 0.80,2.02,-0.04', [0.012, 0.052, 0.006], GO, sides=6, rings=3, **H2); horn('0.80,2.15,-0.025 0.80,2.10,-0.015 0.80,2.045,-0.025', [0.006, 0.047, 0.006], PK, sides=6, rings=3, **H2); horn('0.79,2.17,-0.02 0.68,2.00,0.03 0.52,1.95,0.06 0.40,1.99,0.05', [0.010, 0.010, 0.010, 0.010], GO, sides=3, rings=5, **H2)
    horn('0.30,1.74,-0.16 0.42,1.74,-0.24 0.51,1.81,-0.27 0.54,1.95,-0.25', [0.055, 0.062, 0.045, 0.003], HB, sides=7, rings=6, **H2); horn('0.33,1.735,-0.17 0.39,1.735,-0.215', [0.075, 0.075], GO, sides=8, rings=2, **H2); horn('0.385,1.66,-0.12 0.40,1.62,-0.10', [0.052, 0.052], GO, sides=8, rings=2, **H2); horn('0.39,1.64,-0.095 0.405,1.62,-0.075', [0.036, 0.004], PK, sides=8, rings=2, **H2)
    # her plait, bound in gold, down her back
    HR = 'cloth:701216'; horn('0,1.90,-0.36 0,1.66,-0.44 0,1.36,-0.45 0,1.12,-0.43 0,0.94,-0.42', [0.10, 0.15, 0.13, 0.10, 0.006], HR, both=False, sides=8, rings=8, **H2); [horn(f'0.13,1.80,-0.38 0.17,1.50,-0.43 0.15,1.20,-0.43 0.12,1.04,-0.42', [0.05, 0.052, 0.045, 0.004], D(HR, 1.25), sides=5, rings=6, **H2)]
    [g_ and horn(q, [0.014] * 3, G2, sides=4, rings=4, **H2) for q in ('0.13,1.72,-0.48 0.0,1.62,-0.60 -0.12,1.50,-0.52', '0.12,1.50,-0.52 0.0,1.40,-0.59 -0.10,1.30,-0.52')]; horn('0,1.24,-0.44 0,1.17,-0.435', [0.135, 0.12], GO, both=False, sides=8, rings=2, **H2); horn('0,1.26,-0.56 0,1.20,-0.58 0,1.14,-0.55', [0.004, 0.04, 0.004], PK, both=False, sides=6, rings=4, **H2)

# ── Kalecgos ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('plate775', 'knight'):   # a violet waistcoat and coat-tails traced in arcane circles and edged in silver, a high winged collar, brown harness, full white sleeves, a blue crystal at his breast and a great blue stone at his belt
    VI, IN_, SV, BR, WH, LV, BL, TN = 'linen:4c3890', 'linen:50287c', 'silver:909ca4', 'leather:4c2c28', 'linen:d8d4e8', 'linen:b4b0cc', 'gem:2848e0', 'leather:6c4c2c'; q_, q2 = (lambda q, w=4: g_(q, w, SV)), (lambda q, w=4: g2(q, w, SV)); AR = 'linen:7c58c8'
    def arc_(q, w=1.8, m=AR): I(q, w, m)
    def ring_(x, y, r, m=AR, w=1.7, h=1.0): I(G.circle(x, y, r, 15) if h == 1 else '~' + ' '.join(f'{x+r*math.cos(a):.1f},{y+r*h*math.sin(a):.1f}' for a in np.linspace(0, 2 * math.pi, 16)), w, m)
    def strap(q, w=10):
        I(q, w + 3.4, D(SV, 0.8)); I(q, w, BR); S(q, w * 0.6, 0.6, 0.3); pts = [tuple(map(float, p.strip('~!').split(','))) for p in q.split()]
        for (x, y), (u, v) in zip(pts, pts[1:]):
            for t in (0.25, 0.75): O(x + (u - x) * t, y + (v - y) * t, 1.9, 'silver:c8d0d4')
    def jewel(x, y, r, h=1.2): O(x, y, r * 1.35, D(SV, 0.9), ry=r * 1.35 * h); O(x, y, r, 'gem:101c60', ry=r * h); O(x, y, r * .84, BL, ry=r * h * .84); O(x - r * .25, y - r * .4, r * .3, 'gem:a0c8ff')
    with chest():
        X('torso', -4, 126, VI, t=2, to=IN_, way='v', span=(0.35, 1.0)); [S2(q, 9, 0.45, 0.5) for q in ('~30,56 54,60 88,54', '~34,100 60,96 92,102', '~120,60 150,66 180,60', '~118,30 140,44 160,42')]; [(arc_(q), arc_(neg(q))) for q in ('~60,8 72,30 96,40', '~40,78 60,70 98,66', '20,60 60,20', '~110,20 126,44 120,70', '184,96 200,80', '176,104 200,88', '~130,90 150,80 176,84', '104,56 140,40')]
        P('~-20,-4! 20,-4! 12,16 0,26! -12,16', 'linen:d8a884', t=1, b=1); [cross(0, y, 9 - i * 2.5, 3.6, 'leather:3c2414', 1.8) for i, y in enumerate((4, 12))]; I('0,60 0,126', 3, D(VI, 0.35)); q2('3,62 3,126', 2.4)
        for q in ('~26,-4 28,14 20,32 10,42', '~18,72 40,88 64,92 104,86'): strap(q, 11); strap(neg(q), 11)
        for q in ('~204,40 180,20 150,-4', '~204,56 180,74 150,86 104,88'): strap(q, 11); strap(neg(q), 11)
        for s_ in (200, -200): P(f'~{s_-22},34! {s_+22},34! {s_+16},48 {s_+22},62! {s_-22},62! {s_-16},48', D(BR, 1.15), t=9, b=3); I(f'{s_-20},35 {s_+20},35', 2.4, SV); I(f'{s_-20},61 {s_+20},61', 2.4, SV)
    def gem_():   # the great cut stone at his breast in a frame of silver blades
        P('~0,0! 14,10! 50,20! 32,40 24,58 0,80! -24,58 -32,40 -50,20! -14,10!', SV, t=6, b=5); P('0,6! 22,24! 20,48! 0,70! -20,48! -22,24!', BL, t=9, b=5); [P(q, m, t=9.5, b=1) for q, m in (('0,6 22,24 0,34', 'gem:4c70f8'), ('0,6 -22,24 0,34', 'gem:84a4ff'), ('-22,24 -20,48 -7,44', 'gem:3850e8'), ('0,70 20,48 6,44', 'gem:1c2cb0'), ('-5,38 5,38 0,62', 'gem:98a8ff'))]
    with form('-0.13,1.17,0.205 0,1.17,0.245 0.13,1.17,0.205', '-0.13,1.03,0.225 0,1.03,0.275 0.13,1.03,0.225', '-0.12,0.86,0.225 0,0.86,0.265 0.12,0.86,0.225', slot='chest', on='chest', both=False, thick=0.03, step=(12, 12)): gem_()
    halo('0,1.02,0.30', 0.12, '5070ff', alpha=0.45, slot='chest', on='chest', both=False)
    with gown(flare=[(0, 0.012), (24, 0.036), (44, 0.022), (54, 0.012), (72, 0.036), (92, 0.02), (112, 0.0)]):
        X('gown', -4, 114, WH, t=2); wr('gown', 6, 44, 11, 51, d=0.5, l=0.3); wr('gown', 64, 104, 11, 52, d=0.5, l=0.3); X('gown', 46, 61, BR, t=7, b=3); [I(f'-73,{y} 73,{y}', 2, D(BR, k)) for y, k in ((47, 1.7), (60, 1.7), (50, 0.5), (57, 0.5))]; [O(x, 53.5, 2.4, 'silver:98a0a8', set='leather:28140f') for x in range(-66, 74, 16)]; Z('~-73,62 73,62 73,68 -73,68', 0.75, 4)
    # the collar: high behind, open at the throat, winged in silver
    def col():
        P('~-50,2! -40,14 -30,0! -15,16 0,4! 15,16 30,0! 40,14 50,2! 50,80! -50,80!', VI, t=4, b=3); [S(f'~{x},10 {x*.9:.0f},44 {x*.8:.0f},78', 9, 0.6, 0.6) for x in (-34, -16, 0, 16, 34)]; g_('~-49,4 -40,16 -30,2 -15,18 0,6 15,18 30,2 40,16 49,4', 6, SV); g_('49,8 49,79', 6, SV); g_('-49,8 -49,79', 6, SV)
    with form(*[' '.join(f'{w*math.sin(q):.3f},{u+up*(0.5-0.5*math.cos(q))-0.0:.3f},{c+dz*-math.cos(q):.3f}' for q in np.radians(np.linspace(-128, 128, 15))) for u, w, c, dz, up in ((1.54, 0.43, -0.04, 0.42, -0.06), (1.43, 0.345, -0.03, 0.35, 0.0), (1.29, 0.235, 0.0, 0.25, 0.0))], slot='chest', on='chest', both=False, thick=0.016, step=(9, 14)): col()
    CH = dict(slot='chest', on='chest'); horn('0.36,1.49,0.15 0.47,1.56,0.17 0.60,1.60,0.16', [0.03, 0.028, 0.002], SV, sides=5, rings=5, flat=0.5, **CH); horn('0.32,1.47,-0.30 0.38,1.54,-0.36 0.47,1.59,-0.38', [0.03, 0.026, 0.002], SV, sides=5, rings=5, flat=0.5, **CH)
    def wingp(): P('~-50,0! 50,0! 40,34 10,56 0,80! -10,56 -40,34', VI, t=5, b=5); g_('~-49,1 -40,34 -10,56 0,78 10,56 40,34 49,1', 8, SV); I('0,4 0,60', 3, D(VI, 0.5)); [S(q, 6, 0.6, 0.6) for q in ('~-20,6 -16,30 -4,50', '~20,6 16,30 4,50')]
    leaf_((0.17, 1.27, -0.01), (0.50, 1.40, -0.03), 0.185, wingp, n=(-0.2, 1, 0), ridge=0.04, bow=-0.03, prof=(1.0, 0.92, 0.5, 0.04), slot='chest', step=(12, 13))
    with robe(wide=0.085, fold=0.02, off=0.02, flare=[(0, 0), (30, 0.01), (90, 0.05)]):
        HM = '~24,-4! 204,-4! 204,92! 184,86 160,76 150,84! 130,78 104,80 96,88! 76,80 66,90! 50,104!'; P2(HM, IN_, t=3, b=3); hang_([s_ * x for x in (52, 78, 104, 130, 156, 182) for s_ in (1, -1)], 4, 74, 9, 0.5, 0.5); q2('~24,-4 38,50 50,103 66,89 76,79 96,87 104,79 130,77 150,83 160,75 184,85 203,91', 5); Z('~-206,-4 206,-4 206,12 -206,12', 0.72, 8)
        for c, y, r_ in ((82, 54, 20), (200, 62, 26), (-200, 62, 26), (-82, 54, 20)): ring_(c, y, r_); ring_(c, y, r_ * 0.76, w=1.3); [arc_(f'{c+r_*math.cos(a):.1f},{y+r_*math.sin(a):.1f} {c+r_*1.7*math.cos(a):.1f},{y+r_*1.5*math.sin(a):.1f}', 1.5) for a in (-2.4, -1.57, -0.7)]; [O(c + r_ * .88 * math.cos(a), y + r_ * .88 * math.sin(a), 0.9, D(AR, 1.4)) for a in np.linspace(0, 6.1, 12)]
        [(ring_(s_ * 58, 88, 6), arc_(f'{s_*58},82 {s_*48},20', 1.4)) for s_ in (1, -1)]; [arc_(q) for q in ('190,86 200,78', '-190,86 -200,78')]
    with bracers(off=0.028, flare=[(45, 0.05), (62, 0.05), (90, 0.028), (115, 0.02)]):
        P('~-76,74! -46,82! -20,76 8,70! 37,56! 66,70! 76,74! 76,114! 50,110 37,115! 20,110 -76,114!', IN_, t=5, b=4); q_('~-76,75 -46,83 -20,77 8,71 37,57 66,71 76,75', 6); q_('~-76,112 20,109 37,114 50,109 76,112', 6); ring_(37, 86, 15); ring_(37, 86, 11, w=1.3); [arc_(q, 1.5) for q in ('37,72 37,94', '24,80 50,92', '50,80 24,92', '~-60,90 -30,92 0,88', '~-60,100 -30,102 6,98')]; jewel(37, 103, 6, 1.3)
    def bpt(): P('~-50,0! 50,0! 44,30 16,54 0,80! -16,54 -44,30', IN_, t=5, b=4); g_('~-49,1 -44,30 -16,54 0,78 16,54 44,30 49,1', 10, SV); P('0,40! 10,52! 0,64! -10,52!', D(SV, 0.4), t=6, b=1); g_('~-46,14 -20,28 0,22 20,28 46,14', 6, SV); arc_('~-30,6 0,14 30,6', 3)
    leaf_((0.65, 1.225, 0.0), (0.44, 1.30, 0.0), 0.12, bpt, n=(0.3, 1, 0), ridge=0.04, prof=(1.0, 0.86, 0.45, 0.03), slot='wrists', on='lowerarm.l', step=(12, 12))
    with gloves(off=0.012, flare=[(94, 0.01), (110, 0.012), (124, 0.01), (170, 0)]): nudehand(100, 'leather:3c201c'); I('-73,122 73,122', 2, 'leather:241210'); [I(f'~{x},126 {x+2},134 {x},140', 1.8, 'leather:241210') for x in (18, 32, 46, 60)]
    with belt(off=0.05):
        X('belt', 106, 130, BR, t=6, b=4); [I(f'-200,{y} 200,{y}', 4, m) for y, m in ((106.5, SV), (129.5, SV))]; [I(f'-200,{y} 200,{y}', 1.6, D(BR, 0.4)) for y in (111, 125)]; [I2(f'{x},115 {x},121 {x+5},121 {x+5},115 {x+10},115', 1.6, D(BR, 0.5)) for x in range(74, 196, 16)]
        P('~0,98! 16,104! 30,108 52,112! 60,118! 52,124! 30,128 14,138 0,146! -14,138 -30,128 -52,124! -60,118! -52,112! -30,108 -16,104!', SV, t=9, b=5); [jewel(s_ * x, 118, r_, 1.1) for x, r_ in ((36, 4.6), (52, 3.8)) for s_ in (1, -1)]; O(0, 119, 18, D(SV, 0.6), ry=17); O(0, 119, 15.4, 'gem:101c60', ry=14.6); O(0, 119, 13.6, BL, ry=12.8); O(-4, 113, 4.6, 'gem:88b0ff', ry=3.6); I('~-9,126 0,130 9,126', 2, 'gem:5078ff')
    horn('0,0.70,0.27 0,0.70,0.325 0,0.70,0.355', [0.085, 0.068, 0.008], BL, slot='waist', on='hips', both=False, sides=12, rings=5)
    with legs(off=0.034, flare=BELL):
        hb(TN); lb(TN, 61, y1=60); bells(TN, LV, LV); P('~-70,62! 70,62! 70,72! ' + ' '.join(f'{70-i*17.5:.1f},{(88 if i%2 else 74)}!' for i in range(9)), LV, t=5, b=2); g_(' '.join(f'{70-i*17.5:.1f},{(87 if i%2 else 73)}' for i in range(9)), 4, SV); [(O(x, 73, 5, D(SV, 0.9)), O(x, 73, 3.6, 'linen:4c4088'), I(f'{x-1.5},71 {x+1},73 {x-1},75', 1, 'linen:a0a0e8')) for x in (-52.5, -17.5, 17.5, 52.5)]
    loins(lambda: (P('~-50,0! 50,0! 50,34! 30,58 14,80! -14,80! -30,58 -50,34!', TN, t=2, b=2), I('0,0 0,78', 2.4, D(TN, 0.45)), I('~6,0 8,40 0,66', 2, D(TN, 0.55)), [S(q, 8, 0.6, 0.7) for q in ('~-8,30 -26,24 -46,28', '~8,30 26,24 46,28', '~-6,60 -18,46 -36,42', '~6,60 18,46 36,42')]))
    with bb('leather:442824', 'leather:4c2e28', 44, [(44, 0.012), (70, 0.018), (92, 0.012), (150, 0)], band='leather:5c3c34'):
        wr('boot', 60, 100, 9, 71, d=0.6, l=0.6); [(I(f'{s_*66},{y} {s_*52},{y+9}', 2.4, 'leather:1c0e0c'), I(f'{s_*52},{y} {s_*66},{y+9}', 2.4, 'leather:1c0e0c'), O(s_ * 50, y, 1.8, 'silver:a0a8b0')) for y in range(56, 100, 11) for s_ in (1, -1)]; P('~-28,138! 0,132! 28,138! 32,157! -32,157!', 'steel:5c5c68', t=6, b=4); S('~-18,146 0,140 18,146', 6, 0.6, 1); I('~-29,138 0,133 29,138', 2, 'steel:98989c')
    horn('0.17,0.075,0.25 0.175,0.07,0.33 0.175,0.11,0.385 0.175,0.185,0.38', [0.085, 0.065, 0.034, 0.002], 'steel:5c5c68', slot='feet', on='foot.l', sides=6, rings=7)
