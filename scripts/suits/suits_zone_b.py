# The village folk of the zones, group b (scripts/zone-people/b.json), sheets 712 to 723, each after WoW's own model of them turned right round: the Furlbrows, the
# Saldeans, Janice Felstone and Foreman Oslow in WoW's one pair of dungarees, two gentlemen in its short waistcoat, and the robes, skirts and Remy's laced vest.
from bosshide import *
import tailor as _t
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat
from suits_set_paladin import around, HEA
G.STUFF['linen'] = (0xe0dcd4, 'flesh') # (fine cloth, and skin: smooth, no grain)
c_ = lambda h: 'linen:' + h
WV = dict(pat=('weave', 1.05)) # (homespun: its threads just show)
def lit_(h, k=0.82):
    """A skin of WoW's as groom.ts paints it, so what's bare on the sheet is the hands' own colour."""
    c = [h >> 16, (h >> 8) & 255, h & 255]; m = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]; return 'linen:%02x%02x%02x' % tuple(round(m + (v - m) * k) for v in c)
HIS = [0xd8b084, 0xd6a97a, 0xcb9764, 0xbf8d5c, 0xb18052, 0xa27149, 0x8e633b, 0x845933, 0x784b26]; HERS_ = [0xebc7a4, 0xecbd8f, 0xecb285, 0xe6a874, 0xdb9b62, 0xc58c56]
_S = S
def S(q, w=6, dark=0.45, light=0.3, soft=1.0): _S(q, w, dark * 0.62, light * 0.75, soft)   # (gentler than plate's: it's worn cloth)
def mirror(q, k=0.96, dy=4): return ' '.join(('~' if p[0] == '~' else '') + (lambda x, y: f'{-float(x)*k:.1f},{float(y.rstrip("!"))+dy:.1f}')(*p.lstrip('~').split(',')) for p in q.split())
def S2(q, w=8, dark=0.35, light=0.3):
    """A crease on both sides, softly, and never quite the same on each."""
    S(q, w, dark * 0.75, light * 0.75); S(mirror(q), w, dark * 0.62, light * 0.62)
def shades(*q, k=1.25, soft=6): [Z2(x, k, soft) for x in q]
def seam(q, m, w=1.5): I(q, w, D(m, 0.42)); stitch(q, D(m, 1.5), 4.2, 0.9)

# ── Limbs, breeches, boots ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def muscles(sk, y0=0, hairy=False, her=False):
    """What's under a bare arm's skin: the shoulder's round, the upper arm before and behind, the elbow, the forearm's long cords."""
    k = 0.45 if her else 1.0
    for q, w, d in (('~6,22 20,36 37,41 54,36 70,22', 12, 0.26), ('~-28,18 -18,34 -20,50', 10, 0.18), ('~14,40 20,50 34,55', 9, 0.16), ('~-46,58 -24,55 -4,59', 7, 0.2), ('~24,58 44,55 64,60', 6, 0.18), ('~22,66 32,82 28,102', 8, 0.18), ('~48,66 54,82 48,100', 8, 0.16), ('~-20,64 -14,82 -18,102', 8, 0.18), ('~-60,24 -56,40 -60,54', 9, 0.18)): S(q, w, d * k, 0.14 * k) if float(q.split()[1].split(',')[1]) > y0 else None
    for q in ('~16,8 40,2 60,8 58,24 38,30 18,24', '~-14,26 4,24 8,44 -8,50', '~30,64 46,64 46,88 34,90', '~-6,66 10,66 8,86 -4,88'): Z(q, 1 + 0.13 * k, 8)
    if hairy:
        g = np.random.default_rng(5)
        for _ in range(34): x, y = g.uniform(4, 66), g.uniform(68, 106); I2(f'{x:.0f},{y:.0f} {x-2:.0f},{y+4:.0f}', 0.7, D(sk, 0.78)) if 0 else I(f'{x:.0f},{y:.0f} {x-2.4:.0f},{y+4.4:.0f}', 0.7, D(sk, 0.8))
def bared(sk, y1=112, **k):
    """Bare arms."""
    X('gown', -4, y1, sk, t=0.5, b=0.5); muscles(sk, **k)
def ak(d):
    """A ring round the ankle, over the instep and down to the heel (the painting's rows tip with the foot, and in front they double back up the shin till y 131)."""
    g = [(16, 124 + d * 0.42), (24, 106 + d * 0.8), (33, 95 + d * 1.05), (50, 89 + d * 0.55), (66, 88 + d * 0.45)]; return [(-x, y) for x, y in g[::-1]] + [(-8, 135 + d * 0.33), (0, 138 + d * 0.36), (8, 135 + d * 0.33)] + g
def aband(d0, d1, m, **k): q = ak(d0) + ak(d1)[::-1]; P('~' + ' '.join(f'{x},{y:.1f}' + '!' * (abs(x) > 60) for x, y in q), m, **{'t': 4, 'b': 2, **k})
def aline(d, w, m): I('~' + ' '.join(f'{x},{y:.1f}' for x, y in ak(d)), w, m)
def shoe_(m, sole=True, join=False):
    X('boot', 112, 157, m, t=2.5, b=2) if join else P('~' + ' '.join(f'{x},{y:.1f}' + '!' * (abs(x) > 60) for x, y in ak(0)) + ' 70,157! -70,157!', m, t=3, b=2); [S(q, 6, 0.35, 0.35) for q in ('~-34,137 0,140 34,137', '~-60,104 -46,100 -34,104', '~60,104 46,100 34,104')]
    Z('~-18,137 18,137 20,147 -20,147', 1.35, 5); Z('~-72,128 -40,122 -40,150 -72,150', 0.72, 6); Z('~72,128 40,122 40,150 72,150', 0.72, 6); I('~-30,143 0,145.5 30,143', 1.2, D(m, 0.5)); scr(-30, 136, 30, 150, m, 14, 3, 5)
    if sole: X('boot', 151, 157, D(m, 0.5), t=4, b=1.5)
def wr(w, y0, y1, n, seed, x0=None, x1=None, d=0.3, l=0.32, s=8):
    """The creases of cloth pulled round a limb: soft waves across it."""
    g = np.random.default_rng(seed); a, b = (-W[w] if x0 is None else x0), (W[w] if x1 is None else x1)
    for i in range(n):
        L = g.uniform(26, 52); x, y, u, v = g.uniform(a, max(a + 1, b - L)), y0 + (y1 - y0) * (i + g.uniform(0.1, 0.9)) / n, g.uniform(-5, 5), g.uniform(-4, 4)
        if w == 'boot': L = min(L, 38); x = 20 if i % 2 else -20 - L   # (never in front: the painting doubles back up the shin there)
        S(f'~{x:.0f},{y:.0f} {x+L/2:.0f},{y+u:.0f} {x+L:.0f},{y+v:.0f}', s, d, l)
def hb(m, seam_=True, fly=True):
    """Breeches from the belt to the fork: drawn from the crotch, a fly, a sewn seam down each side."""
    X('torso', 116, 178, m, t=1.5, **WV); [S2(q, 9, 0.9, 1.2) for q in ('~4,152 24,142 50,138', '~6,160 30,154 62,156', '~4,168 26,168 52,174', '~60,146 84,142 104,148', '~150,150 172,158 196,152', '~120,164 150,170 180,166')]; S('0,126 0,176', 6, 0.8, 0.6)
    if fly: I('~3,128 5,142 1,150', 1.4, D(m, 0.55)); stitch('~8,128 10,142 4,152', D(m, 1.45), 4, 0.9)
    I2('196,130 198,176', 1.6, D(m, 0.5)); (I2('96,120 100,178', 1.8, D(m, 0.42)), [stitch(q, D(m, 1.45), 4.5, 1) for q in ('100,122 104,176', '-100,122 -104,176')]) if seam_ else None
def lb(m, seed, y1=88, seam_=True, y0=-4, n=10, **k):
    X('leg', y0, y1, m, t=1.5, **{**WV, **k}); wr('leg', max(y0, 4), y1 - 4, n, seed, d=0.36, l=0.42); Z('~-18,14 16,14 18,46 -14,46', 1.2, 9); [S(q, 7, 0.35, 0.35) for q in ('~-40,66 -20,70 6,66', '~-30,50 -10,46 12,50', '~30,60 48,64 62,60')]
    if seam_: [(I(f'{x},{y0} {x},{y1}', 1.7, D(m, 0.42)), stitch(f'{x+3},{y0} {x+3},{y1}', D(m, 1.45), 4.5, 1)) for x in (31, -35)]
@contextmanager
def bb(m, shoe, top, fl, band=None, line=True, **k):
    """Boots: a shaft flared at its top, the shoe under it, a band where they meet."""
    with boots(flare=fl) as p: X('boot', top, 138, m, t=2.5, **k); shoe_(shoe, join=not band and not line); aband(-3, 4, band) if band else aline(0.5, 2.4, D(shoe, 0.4)) if line else None; yield p
FALL = [(51, 0.044), (60, 0.054), (76, 0.044), (79, 0.024), (92, 0.003), (150, 0)]
def zag(x, y0, y1, w, m, n, r=2.2): q = ' '.join(f'{x+(w if i%2 else -w)},{y0+(y1-y0)*i/n:.1f}' for i in range(n + 1)); I(q, r + 1.6, D(m, 0.3)); I(q, r, m)

# ── WoW's dungarees ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
def dungarees(hi, lo, st, lt, sk, sh='e6e8ee', hair=True, her=False, laced=False):
    """A scooped bib lit above and dark below, over an open shirt: a stitched pocket with a lozenge, broad straps in a pale border buttoned low down in front."""
    SH = c_(sh); X('torso', -4, 126, SH, t=2, **WV); [S2(q, 7, 0.35, 0.25) for q in ('~66,4 70,24 80,44', '~196,12 178,24 184,44', '~150,8 160,24 152,40', '~120,30 112,44 104,56', '~88,10 90,30 96,48')]
    nk = '~-30,-4! 30,-4! 24,14 14,40! -14,40! -24,14' if not her else '~-40,-4! 40,-4! 34,16 24,36! -24,36! -34,16'
    P(nk, sk, t=2.5, b=1); [S(q, 6, 0.3, 0.12) for q in (('0,0 0,38', '~4,14 14,11 24,5', '~-4,14 -14,11 -24,5') if not her else ('~4,8 18,6 34,2', '~-4,8 -18,6 -34,2', '0,20 0,38'))]
    if hair:
        g = np.random.default_rng(2)
        for i in range(30): y = g.uniform(10, 34); x = g.uniform(-1, 1) * (15 - y * 0.2); I(f'{x:.1f},{y:.1f} {x*0.8:.1f},{y+4:.1f}', 0.9, D(sk, 0.72))
    I2(('~27,-4 22,14 13,36' if not her else '~38,-4 33,15 24,34'), 3.2, D(SH, 1.0)); I2(('~24.6,-4 19.6,14 11,36' if not her else '~35.6,-4 30.6,15 22,34'), 1.1, D(SH, 0.5))
    if laced: [(I(q, 2.6, 'leather:4a2c10'), I(q, 1.3, 'leather:b88440')) for q in ('~-20,4 -8,17 0,24 8,17 20,4',)]; [O(0, y, 2.5, 'gold:c89440', ry=2.2) for y in (22, 28)]; pl('0,30 3,35 0,42 -3,35', 'gold:b07c30', 'gold:e0b868', 6, 1.5)
    kw = dict(to=lo, way='v'); BIB = ('~-46,31! -30,36 -16,33! -8,35 0,40! 8,35 16,33! 30,36 46,31! 74,38! 90,52! 100,58! 118,62! 118,126! -118,126! -118,62! -100,58! -90,52! -74,38!' if not her else '~-46,20! -30,18 -14,24! 0,33! 14,24! 30,18 46,20! 74,34! 90,48! 100,54! 118,58! 118,126! -118,126! -118,58! -100,54! -90,48! -74,34!')
    P(BIB, hi, t=4, b=3, span=(0.18, 0.86), **kw, **WV); BK = '~200,49! 184,42 168,44! 146,38! 126,50 108,60! 108,126! 200,126!' ; P2(BK, hi, t=4, b=3, span=(0.12, 0.72), **kw, **WV)
    I(BIB.split(' 118,62!')[0].split(' 118,58!')[0], 2, lt); I2('~199,50 184,43 168,45 146,39 126,51 108,61', 2, lt)
    [S2(q, 9, 0.5, 0.4) for q in ('~30,72 60,80 98,72', '~10,98 46,104 90,96', '~4,112 50,116 96,110', '~196,66 160,76 124,70', '~196,92 160,86 112,94', '~196,110 160,112 112,108', '~70,60 84,74 100,82', '~20,88 24,104 18,120')]; S('200,54 200,124', 5, 0.35, 0.3); S('-200,54 -200,124', 5, 0.35, 0.3); Z('~-24,46 24,46 22,66 -22,66', 1.2, 8)
    [stitch(q, D(hi, 0.55), 4, 1.1) for q in ('~200,58 180,52 166,54 146,48 128,60', '~-200,58 -180,52 -166,54 -146,48 -128,60')]
    y0 = 52 if not her else 58; pk = f'~-17,{y0}! 17,{y0}! 16,{y0+20} 0,{y0+36}! -16,{y0+20}'   # the pocket: a lozenge crossed over its top
    m_ = 'cloth:%02x%02x%02x' % tuple(int((a * 0.5 + b * 0.5) * 255) for a, b in zip(_t.stuff(hi)[0], _t.stuff(lo)[0])); P(pk, m_, t=5, b=2, **WV); I(pk, 1.8, D(m_, 0.55), closed=True)
    for q in (f'0,{y0+5} 13,{y0+18} 0,{y0+31} -13,{y0+18}',): I(q, 2.6, D(m_, 0.52), closed=True); I(q, 0.9, D(m_, 1.45), closed=True)
    [I(q, 1.8, D(m_, 0.55)) for q in (f'-16,{y0+1} 0,{y0+9} 16,{y0+1}',)]; stitch(f'~-14,{y0+21} 0,{y0+33} 14,{y0+21}', D(m_, 1.5), 3.6, 0.9)
    a, b = (30, 66) if not her else (38, 72); y1 = 92   # the straps before: their border, themselves, a brass button in the point
    P2(f'~{a+4},-5! {b-7},-5! {b-1},24 {b+1},52 {b-4},76! {b-5},84! {(a+b)/2+1.5},{y1+2}! {a+7},84! {a+8},74 {a+5},52 {a+2},24', lt, t=6.5, b=2.5); P2(f'~{a+8},-5! {b-11},-5! {b-5},24 {b-3},52 {b-8},74! {b-9},81! {(a+b)/2+1.5},{y1-5}! {a+11},81! {a+12},74 {a+9},52 {a+6},24', st, t=8, b=2.5)
    x = (a + b) / 2 + 1.5; [S2(q, 6, 0.5, 0.4) for q in (f'~{x-6},8 {x},12 {x+6},8', f'~{x-7},36 {x},40 {x+8},35', f'~{x-6},58 {x},62 {x+6},58')]; stitch(f'~{a+11},2 {a+9},28 {a+12},54 {a+14},74', D(st, 1.6), 4, 1); stitch(neg(f'~{a+11},2 {a+9},28 {a+12},54 {a+14},74'), D(st, 1.6), 4, 1); O2(x, 79, 4.8, 'gold:d8cc78', set=D(st, 0.4)); O2(x - 1, 77.6, 1.5, 'gold:fff8c8')
    P2('~186,-3! 158,-5! 152,14 152,40! 172,44! 176,16', lt, t=6.5, b=2.5); P2('~182,-3! 162,-5! 157,14 156,40! 168,43! 171,16', st, t=8, b=2.5); [(I2(f'~{x},36 {x+0.8},46 {x},57', 4.6, 'leather:4c2c10'), I2(f'~{x},36 {x+0.8},46 {x},56', 2.6, 'leather:b07c40')) for x in (156, 166)]; S2('~158,20 164,24 171,20', 5, 0.4, 0.35); P2('~36,-5! 64,-5! 62,3! 38,3!', D(st, 1.3), t=9, b=2)
def workbelt(m='leather:7a4c2c', bk='gold:b87c3c', y=(106, 137)):
    """A broad strap folded over at both edges, two rows of holes, a square buckle bound in brass."""
    with belt():
        X('belt', *y, D(m, 0.8), t=4, b=3); X('belt', y[0] + 5, y[1] - 6, m, t=6, b=3); I(f'-200,{y[0]+1.5} 200,{y[0]+1.5}', 1.6, D(m, 1.45)); I(f'-200,{y[0]+7} 200,{y[0]+7}', 1.2, D(m, 1.4)); I(f'-200,{y[1]-7} 200,{y[1]-7}', 1.8, D(m, 0.4)); [S(q, 7, 0.35, 0.35) for q in ('~40,118 90,122 140,117', '~-40,124 -90,120 -140,125', '~150,125 200,121', '~-150,118 -200,122')]
        scr(-190, y[0] + 6, 190, y[1] - 8, m, 60, 4, 10, 0.05); [O2(x, 121, 2.5, 'black:1c0e08', set=D(m, 1.3)) for x in (30, 42, 56, 72)]
        P('-21,105 21,105 21,138 -21,138', bk, t=8, b=3); P('-15.5,110.5 15.5,110.5 15.5,132.5 -15.5,132.5', D(m, 1.12), t=8.6, b=1.5); I('-15.5,110.5 15.5,110.5 15.5,132.5 -15.5,132.5', 1.6, D(bk, 0.35), closed=True); I('-20,106.5 20,106.5', 1.4, D(bk, 1.6)); [T2('14,121 24,121', 2.2, bk)]; scr(-14, 111, 14, 131, m, 12, 9, 7)
def shirtsleeve(sh, sk, y1=54, hairy=True):
    """A white sleeve pushed up above the elbow."""
    with gown(flare=[(0, 0.004), (30, 0.012), (y1 - 1, 0.017), (y1 + 0.5, 0.0), (112, -0.002)]):
        SH = c_(sh); bared(sk, y0=56, hairy=hairy); P(f'~-76,-5! 76,-5! 76,{y1}! 54,{y1+3} 37,{y1+1} 14,{y1+3} -8,{y1} -30,{y1+3} -54,{y1}! -76,{y1}!', SH, t=5, b=3, **WV); [S(q, 9, 0.42, 0.25) for q in ('~8,24 24,34 40,36 60,28', '~-20,14 -8,28 -14,44', '~10,40 34,44 60,40', '~-66,20 -50,30 -34,26', '~40,6 48,18 44,30', '~-60,42 -40,46 -24,42')]
        I(f'~-73,{y1-5} -54,{y1-5} -30,{y1-2} -8,{y1-5} 14,{y1-2} 37,{y1-4} 54,{y1-2} 73,{y1-5}', 1.5, D(SH, 0.55)); stitch(f'~-73,{y1-7} -54,{y1-7} -30,{y1-4} -8,{y1-7} 14,{y1-4} 37,{y1-6} 54,{y1-4} 73,{y1-7}', D(SH, 0.6), 4, 0.9); Z('~16,2 40,-2 60,4 58,18 20,18', 1.12, 8)
def blueman(n, sk):
    """Furlbrow and Saldean: blue dungarees, a leather band round each thigh, wide-topped boots."""
    HI, LO, ST, LT = 'cloth:5a8cdc', 'cloth:343684', 'leather:8a7038', 'cloth:7c9ad8'; LG = 'cloth:4c50a4'
    with suit(n, 'rogue'):
        with chest(): dungarees(HI, LO, ST, LT, sk)
        shirtsleeve('eceef4', sk); workbelt()
        with hips(): hb(LG)
        with legs():
            lb(LG, 11, to='cloth:20264c', way='v', span=(0.62, 0.95)); P('-68,28 68,28 68,40 -68,40', 'leather:7c5c40', t=5, b=3); I('-66,29.4 66,29.4', 1.3, 'leather:b08a60'); I('-66,40.5 66,40.5', 2, 'cloth:20224c'); [stitch(f'-66,{y} 66,{y}', 'leather:c8a070', 4, 0.9) for y in (32, 37)]; [S(q, 6, 0.35, 0.3) for q in ('~-40,31 -30,35 -38,39', '~10,31 16,35 8,39', '~46,30 50,35 46,39')]
        with bb('leather:8a5422', 'leather:845020', 54, FALL, line=False):
            CF = 'leather:6a5c64'; X('boot', 52, 79, CF, t=6, b=4); I('-66,53.6 66,53.6', 1.6, D(CF, 1.45)); [S(q, 7, 0.4, 0.4) for q in ('~-50,62 -44,70 -50,76', '~-22,62 -18,70 -24,76', '~6,62 10,70 4,76', '~32,62 36,70 30,76', '~54,62 58,70 52,76')]; X('boot', 78, 82, D('leather:8a5422', 0.45), t=3, b=2); stitch('-66,57 66,57', D(CF, 1.6), 4.4, 1); wr('boot', 82, 110, 7, 5, d=0.4, l=0.45); [seam(f'{x},79 {x},112', 'leather:8a5422') for x in (33, -33)]
blueman('leather712', lit_(HIS[1])); blueman('leather714', lit_(HIS[3]))

with suit('leather717', 'rogue'):   # Foreman Oslow: the same in olive over a torn singlet, its tails out under the belt; brown breeches patched in blue, buttoned gaiters
    SK = lit_(HIS[3]); HI, LO, ST, LT = 'cloth:8c9078', 'cloth:5c5a38', 'leather:8c7848', 'cloth:a4a68c'
    with chest(): dungarees(HI, LO, ST, LT, SK, 'e4d8c4', laced=True, hair=False)
    with gown(off=0.013):
        bared(SK, hairy=True); q = '~-76,-5! 76,-5! 76,12! 68,9 60,16! 50,13 44,20! 36,16 28,21! 20,15 12,18! 4,10 -4,14! -14,7 -24,11! -36,5 -46,10! -58,6 -76,11!'; P(q, c_('e4d8c4'), t=5, b=2.5, **WV); I('~76,12 68,9 60,16! 50,13 44,20! 36,16 28,21! 20,15 12,18! 4,10 -4,14! -14,7 -24,11! -36,5 -46,10! -58,6 -76,11!', 1.8, 'leather:5c4430'); [S(q, 6, 0.4, 0.3) for q in ('~10,2 20,8 36,8', '~46,2 54,8 66,6', '~-30,0 -18,5')]
    workbelt('leather:84502f', 'gold:c08438')
    with form(around(0.640, 0.300, 0.255, 0.01), around(0.595, 0.345, 0.300, 0.01), around(0.545, 0.402, 0.358, 0.012), around(0.490, 0.435, 0.395, 0.012), slot='waist', on='hips', both=False, thick=0.018, step=(6, 12)):
        P('~-51,-3! 51,-3! 51,72! 40,76 28,74 14,79 0,74 -14,79 -28,74 -40,76 -51,72!', 'cloth:747450', t=4, b=3, to='cloth:565430', way='v', **WV); [S(f'~{x},18 {x+1.5},44 {x+(i%3-1)*2.5},76', 6, 0.42, 0.45) for i, x in enumerate(range(-46, 50, 8))]; stitch('~-50,68 -40,72 -28,70 -14,75 0,70 14,75 28,70 40,72 50,68', 'cloth:b0ac80', 3, 1); I('~-50,71 -40,75 -28,73 -14,78 0,73 14,78 28,73 40,75 50,71', 1.2, 'cloth:3c3a20')
        [P(f'{s*10-2.6},8! {s*10+2.6},8! {s*10},24!', c_('e4d8c4'), t=6, b=1) for s in (1, -1)]
    BR_ = 'cloth:a88c78'
    with hips(): hb(BR_)
    with legs():
        lb(BR_, 23, to='cloth:603c24', way='v', span=(0.42, 0.8), n=12); BLU = 'cloth:30507c'
        P('~22,2! 50,1! 51,12! 21,13!', BLU, t=5.5, b=2); zz_ = lambda x0, x1, y0, y1: [(O(x, y, 1.4, 'cloth:0c1c34'), I(f'{x-2},{y-2} {x+2},{y+2}', 1.0, 'cloth:6c90bc')) for y in (y0, y1) for x in np.arange(x0, x1 + 0.1, 5.5)]; zz_(25, 48, 4.5, 10); I('~24,14 25,30 22,44', 2.2, 'cloth:5c3c2c'); I('~50,13 51,28 49,42', 2.2, 'cloth:5c3c2c')   # the pocket slung from its patch, its lining hanging
        P('~25,12! 48,11! 50,40! 42,36 37,43! 31,36 24,42!', 'linen:d8b8a4', t=4, b=3); [S(q, 6, 0.55, 0.4) for q in ('~31,14 32,26 30,38', '~38,14 40,26 37,40', '~45,13 46,26 45,36')]; I('~25,12 48,11', 1.6, 'cloth:3c2418')
        P('~-20,34! 0,32 21,34! 24,41 21,52! 0,50 -20,52! -23,42', BLU, t=5.5, b=2.5); zz_(-17, 18, 36, 49); S('~-18,42 0,45 20,42', 6, 0.5, 0.4); S('~-14,46 4,49 16,46', 5, 0.4, 0.3)
    KH = 'leather:a8a068'
    with bb(KH, 'leather:5c3418', 54, FALL):
        X('boot', 52, 64, 'leather:6c5c30', t=6, b=3); I('-66,53.6 66,53.6', 1.4, 'leather:b8b080'); X('boot', 64, 69, D(KH, 1.2), t=6.5, b=1.5); X('boot', 69, 73, 'leather:5c4c24', t=5, b=1.5); wr('boot', 76, 106, 9, 8, d=0.5, l=0.5); [S(f'-66,{y} 66,{y}', 5, 0.3, 0.35) for y in (80, 90)]
        P('~30,72! 46,72! 45,84 52,96 58,112 60,130! 40,140! 32,120 28,100 27,84', KH, t=5, b=2); I('~27,74 28,88 24,100 29,116 24,128', 1.8, 'leather:4c401c'); [(O(34, y, 2.8, 'bone:e0d8b0', set='leather:4c401c')) for y in (77, 86, 95, 105)]; [S(q, 5, 0.6, 0.5) for q in ('~36,112 40,124 38,138', '~46,110 50,124 48,138')]; aband(-6, -1, D(KH, 0.9)); X('boot', 88, 91, D(KH, 0.6), t=4, b=1) if 0 else None

# ── The women's skirts ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def hang(xs, y0, y1, w=8, d=0.3, l=0.35, k=1.2):
    """How a skirt hangs: long soft folds, each with a broad light beside it."""
    for i, x in enumerate(xs): e = x * 1.02; S(f'~{x},{y0} {(x+e)/2+2*(-1)**i:.1f},{(y0+y1)/2} {e:.1f},{y1}', [w * 0.4, w * 1.1, w * 1.3], d, l, 2.2); Z(f'~{x+w*.7:.1f},{y0+4} {x+w*1.7:.1f},{y0+4} {e+w*1.9:.1f},{y1-3} {e+w*.7:.1f},{y1-3}', k, 3.5)
def palms(sk):
    """A robe's wearer's bare wrists: skin over the cuffs of the figure's own."""
    with gloves(off=0.010, flare=[(94, 0.0), (108, 0.006), (118, 0.016), (124, 0.012), (134, 0.0), (170, 0)]): X('hand', 107, 134, sk, t=0.5, b=0.5); [S(q, 7, 0.2, 0.12) for q in ('~10,122 36,125 62,121', '~-60,120 -34,124 -8,121')]
def slipper(m):
    with bb(m, m, 80, [(78, 0.004), (100, 0), (150, 0)]): pass
def bust(k=0.035): return lambda x, y: k * (np.exp(-((np.abs(x) - 30) / 17) ** 2 - ((y - 40) / 15) ** 2))
with suit('cloth713', 'mage'):   # Verna Furlbrow: a green dress, its sleeves banded in lime, three silver clasps on brown tabs, an embroidered girdle, a panelled skirt
    SK = lit_(HERS_[1]); GR, LM, OL, TE = 'cloth:4f8038', 'cloth:8ca034', 'cloth:5c5c24', 'cloth:4c7c58'
    with chest(bulge=bust()):
        X('torso', -4, 126, GR, t=3, **WV); Z('~-200,60 200,60 200,126 -200,126', 0.88, 14); P('~-22,-4! 22,-4! 12,14 0,30! -12,14', SK, t=3.5, b=1); I2('~20,-4 11,13 1,28', 3, 'cloth:a8a498'); I2('~16.5,-4 8.5,12 1,23', 1, 'cloth:6c7068')
        P2('~22,-5! 44,-5! 42,10 26,28 9,45! 4,40 0,33! 12,16', D(GR, 1.35), t=6, b=3); I2('~44,-4 42,10 26,29 9,46', 1.8, D(GR, 0.45)); stitch('~39,-3 37,9 22,26 8,40', LM, 4, 1); stitch('~-39,-3 -37,9 -22,26 -8,40', LM, 4, 1); [S2(q, 6, 0.4, 0.4) for q in ('~28,0 28,10 18,22',)]
        [S2(q, 9, 0.6, 0.45) for q in ('~16,54 34,60 56,54', '~20,66 46,72 84,64', '~22,82 50,86 90,80', '~20,96 54,98 92,94', '~60,4 66,22 78,38', '~196,40 170,48 140,40', '~196,66 164,72 126,64', '~196,86 160,90 120,86', '~150,10 140,30 146,52')]; shades('~20,30 42,28 46,46 24,50', '~140,20 184,22 180,60 146,58', k=1.18)
        P2('~200,-5! 150,-5! 152,8 172,14 186,20 192,34! 196,28 200,44!', D(GR, 1.4), t=6, b=3); I2('~150,-3 152,9 172,15 186,21 192,35! 196,29 200,45', 1.8, D(GR, 0.45)); stitch('~156,-2 158,6 176,11 192,18', LM, 4, 1); stitch('~-156,-2 -158,6 -176,11 -192,18', LM, 4, 1)
        P('~-14,40! 0,37 14,40! 13,98! -13,98!', D(GR, 0.8), t=4, b=2)
        for y in (52, 70, 88): P(f'~-22,{y-6}! -13,{y-7} 0,{y-6} 13,{y-7} 22,{y-6}! 23,{y} 22,{y+6}! 13,{y+7} 0,{y+6} -13,{y+7} -22,{y+6}! -23,{y}', 'leather:6c3c28', t=6.5, b=3); I(f'-21,{y} 21,{y}', 2.2, 'leather:3c1c14'); [I2(f'{x},{y-5} {x},{y+5}', 1.5, 'leather:a0684c') for x in (16, 19)]
        pl('~0,41! 4,48 7,54 0,60! -7,54 -4,48', 'steel:d4d8e4', 'steel:ffffff', 10, 2, 1.4); O(0, 54, 2.8, 'black:1c2028', ry=3.4); [(pl(f'0,{y-8}! 6.5,{y}! 0,{y+8}! -6.5,{y}!', 'steel:c4c8d4', 'steel:ffffff', 10, 2, 1.4), pl(f'0,{y-3.6}! 3,{y}! 0,{y+3.6}! -3,{y}!', 'black:242832', None, 10.5, 1)) for y in (70, 88)]
        [(O2(97, y, 1.7, 'black:142008'), I2(f'94,{y} 101,{y+3}', 1.1, LM)) for y in (72, 80, 88, 96)]
        X('torso', 98, 126, LM, t=6, b=3, to=OL, way='v'); [S(q, 6, 0.55, 0.45) for q in ('~-200,104 -90,107 0,103 90,107 200,104', '~-160,110 -60,113 40,109 150,112')]; I('-200,99 200,99', 1.6, D(LM, 1.4))
    with gown(flare=[(0, 0.004), (34, 0.01), (39.5, 0.013), (41, 0.0), (112, -0.002)]):
        bared(SK, y0=40, her=True); X('gown', -5, 28, GR, t=5, b=3, **WV); [S(q, 8, 0.5, 0.45) for q in ('~10,8 34,16 62,8', '~8,20 34,25 60,19', '~-50,10 -30,18 -12,12', '~-60,22 -34,25 -10,20')]; P('-76,26 76,26 76,40 -76,40', LM, t=6, b=2.5, to=OL, way='v'); I('-73,33 73,33', 1.6, D(OL, 0.6)); I('-73,27.5 73,27.5', 1.3, D(LM, 1.45)); stitch('-73,30.5 73,30.5', D(OL, 0.8), 4, 0.9); stitch('-73,37.5 73,37.5', D(LM, 1.3), 4, 0.9)
    with belt(off=0.060):
        P('~-203,108! 203,108! 203,134! 150,136 90,134 40,137 0,141! -40,137 -90,134 -150,136 -203,134!', TE, t=4, b=3); I('-200,109.5 200,109.5', 1.8, 'cloth:2c5038'); S('~-200,113 0,111 200,113', 5, 0.4, 0.4); P('-203,116 203,116 203,128 -203,128', 'leather:4c3820', t=5.5, b=1.5)
        q = ' '.join(f'{-200+i*6.25:.1f},{119 if i%2 else 125.5}' for i in range(65)); I(q, 2.8, 'leather:2c1408'); I(q, 1.5, 'gold:d08c48'); [O(-200 + i * 12.5, 120, 1.1, 'cloth:a0c060') for i in range(33)]; [I(f'-200,{y} 200,{y}', 1.8, 'cloth:78a050') for y in (115.6, 128.4)]; I('~-200,133 -150,135 -90,133 -40,136 0,140 40,136 90,133 150,135 200,133', 2.4, 'cloth:78708c')
    with robe(wide=0.075, fold=0.03):
        X('skirt', -4, 134, TE, t=2, **WV)
        for i, (x, w, m) in enumerate(((40, 13, 'cloth:648c40'), (74, 14, 'cloth:747c34'), (108, 12, 'cloth:648c40'), (138, 13, 'cloth:747c34'), (172, 14, 'cloth:648c40'))):
            P2(f'~{x-w*.55:.0f},-4! {x+w*.5:.0f},-4! {x+w*.8:.0f},60 {x+w*.95:.0f},134! {x-w*.9:.0f},134! {x-w*.75:.0f},60', m, t=3, b=2.5, to='cloth:6c7440', way='v', **WV); [I2(f'~{x+s*w*.55:.1f},-2 {x+s*w*.78:.1f},60 {x+s*w*.92:.1f},122', 1.6, 'cloth:24442c') for s in (1, -1)]
        hang((-190, -156, -124, -90, -56, -24, -6, 14, 28, 58, 92, 122, 156, 188), 6, 116, 7, 0.36, 0.42); [S(q, 6, 0.4, 0.4) for q in ('~-12,2 0,22 12,2', '~-18,4 -4,40', '~18,4 4,40')]; Z('~-206,104 206,104 206,134 -206,134', 0.72, 10)
        X('skirt', 118, 122.5, 'cloth:5c4488', t=4, b=1.5); X('skirt', 122.5, 130, 'cloth:586030', t=3.5, b=1.5); X('skirt', 129, 133.5, 'cloth:6c4c80', t=5, b=1.5); stitch('-200,126 200,126', 'cloth:98a058', 5, 1.1); I('-200,118.6 200,118.6', 1.2, 'cloth:9478c4')
    slipper('leather:223420'); palms(SK)

with suit('cloth715', 'mage'):   # Salma Saldean: a laced brown bodice, its shoulders buttoned over a frilled white shift, a deep blue skirt with a pale hem, sandals
    SK = lit_(HERS_[1]); BR, NV, WH = 'leather:8f6c3e', 'cloth:3a4c68', c_('f0f0ec')
    with chest(bulge=bust()):
        X('torso', -4, 126, BR, t=3, to='leather:6e4c24', way='v'); P('~-26,-4! 26,-4! 14,20 3,46! 0,92! -3,46! -14,20', SK, t=2, b=1) if 0 else None
        P('~-24,-5! 24,-5! 15,20 4,44! 6,60 3,78 0,86! -3,78 -6,60 -4,44! -15,20', SK, t=4, b=1); S('0,14 0,34', 5, 0.35, 0.1); P('~-11,31! -6,26! -3,30! 0,26! 3,30! 6,26! 11,31! 4,46! 6,60 3,78 0,86! -3,78 -6,60 -4,46!', WH, t=4.5, b=1.5); [S(q, 4, 0.4, 0.2) for q in ('0,32 0,80', '~-6,34 -2,42', '~6,34 2,42')]
        ln('~25,-4 16,20 5,45 7,60 4,78 0,88', 2.2, D(BR, 0.6)); stitch('~29,-4 20,20 9,44', 'leather:c8a468', 4, 1); stitch('~-29,-4 -20,20 -9,44', 'leather:c8a468', 4, 1)
        [S2(q, 9, 0.62, 0.45) for q in ('~10,54 32,61 58,54', '~8,66 40,74 80,68', '~8,80 40,86 92,80', '~4,98 46,102 92,98', '~4,112 46,114 92,112', '~196,30 170,38 140,30', '~196,54 164,60 126,54', '~196,78 160,82 120,78', '~196,102 160,104 116,102', '~50,8 58,22 72,34')]; shades('~18,30 42,28 46,46 22,50', '~140,30 184,32 180,66 146,64', k=1.2); scr(-190, 4, 190, 116, BR, 70, 6, 7)
        [(P2(f'~2,{y-5}! 10,{y-5} 13,{y} 10,{y+5} 2,{y+5}!', 'leather:4c2c10', t=6, b=2), O2(7.5, y, r, 'wood:c08a44', ry=r * 1.25, set='leather:3c200c'), O2(6.6, y - 1.6, r * 0.35, 'wood:ecc080')) for y, r in ((45, 5.0),)]; [(I(f'~-13,{y-1} 0,{y+2} 13,{y-1}', 4.2, 'leather:3c200c'), I(f'~-12,{y-1.4} 0,{y+1.6} 12,{y-1.4}', 2.4, 'leather:b88448'), O2(12, y - 1, 3, 'wood:c89450', set='leather:3c200c')) for y in (64, 78)]
        [(P2(f'~{q}', NV, t=6.5, b=2.5), I2(f'~{q}', 1.4, D(NV, 1.6), closed=True)) for q in ('46,-6! 68,-6! 68,8 57,15! 46,8', '142,-6! 172,-6! 174,16 170,32 160,36! 150,30 146,12')]; O2(57, 6, 3.4, 'gold:c08040', set='black:14181c'); [(O2(160, y, 3.8, 'gold:d8b468', set='black:14181c'), O2(159, y - 1, 1.2, 'gold:fff0b8')) for y in (12, 25)]
        X('torso', 113, 126, D(BR, 0.7), t=4, b=2); stitch('-200,111 200,111', 'leather:c8a468', 5, 1); I2('98,40 97,112', 1.7, D(BR, 0.45)); 
    with gown(flare=[(0, 0.014), (10, 0.026), (24, 0.022), (26, 0.010), (36, 0.018), (37, 0), (112, -0.002)]):
        bared(SK, y0=36, her=True); zig(31, 6, WH, 19, -76, 76, 10, 3, t=4, b=1.5); X('gown', -5, 25, WH, t=5, b=5, **WV); [S(f'~{x},2 {x+2},12 {x},24', 6, 0.38, 0.2) for x in (-62, -46, -30, -14, 4, 20, 36, 52, 66)]; I('-73,25.5 73,25.5', 3.6, 'cloth:8c9090'); I('-73,25 73,25', 1.4, 'cloth:d8dcd8'); [I(f'{x},28 {x},34', 1, 'cloth:a8aca8') for x in range(-68, 74, 8)]
    with belt(off=0.058):
        zig(127, 9, c_('e8ecf0'), 24, -203, 203, 12, 1, t=4, b=1.5) if 0 else P('~-203,112! 203,112! 203,124! ' + ' '.join(f'{x},{133 if i%2==0 else 124}' + ('!' if i % 2 else '') for i, x in enumerate(range(191, -204, -12))), c_('dfe4ea'), t=4, b=2); [S(f'{x},122 {x},130', 5, 0.35, 0.15) for x in range(-191, 200, 24)]
        X('belt', 107, 121, 'cloth:3c6474', t=6, b=3); I('-200,108.6 200,108.6', 1.5, 'cloth:7ca0a8'); I('-200,121 200,121', 2, 'cloth:1c3440'); stitch('-200,117 200,117', 'cloth:88acb0', 5, 1); S('~-200,113 0,115 200,113', 5, 0.35, 0.35)
    with robe(wide=0.075, fold=0.03):
        SB = 'cloth:3e4086'; X('skirt', -4, 134, SB, t=2, **WV); Z('~-206,-4 206,-4 206,16 -206,16', 0.7, 6); hang((-192, -174, -150, -130, -108, -84, -62, -38, -18, 2, 24, 44, 68, 90, 112, 136, 156, 180), 6, 112, 6.5, 0.4, 0.55, 1.25); [S(f'~{x},3 {x+2},14 {x+1},30', 4, 0.5, 0.5) for x in range(-190, 200, 17)]
        X('skirt', 113, 133.5, 'cloth:5c8cc8', t=4, b=2.5, to='cloth:4a74a8', way='v', **WV); I('-200,113 200,113', 2.4, 'cloth:20205c'); I('-200,115.6 200,115.6', 1.4, 'cloth:a0c0e4'); stitch('-200,118.5 200,118.5', 'cloth:2c4c7c', 5, 1.1); [S(f'{x},118 {x+1},132', 6, 0.3, 0.3) for x in range(-190, 200, 26)]
    palms(SK); SO, ST_ = 'leather:7c4c24', 'leather:4c2c14'
    with boots(flare=[(78, 0.0), (150, 0)]):
        X('boot', 80, 157, SK, t=1, b=1); [S(q, 5, 0.4, 0.2) for q in ('-7,143 -8,156', '7,143 8,156', '-20,143 -22,156', '20,143 22,156')]; X('boot', 151, 157, SO, t=5, b=1.5); aband(-6, 3, ST_); [P2(q, ST_, t=4.5, b=2) for q in ('~4,136! 26,128! 44,140! 40,148! 22,138! 4,144!',)]; [stitch(q, 'leather:c89458', 4, 1) for q in ('~4,140 24,133 42,144', '~-4,140 -24,133 -42,144')]; O(0, 139, 4, 'gold:b88848')

with suit('cloth722', 'mage'):   # Janice Felstone: the dungarees' bib over long white sleeves, a panelled belt with a steel buckle, a flared tail over a pinstriped skirt
    SK = lit_(HERS_[2]); HI, LO = 'cloth:5c98dc', 'cloth:463a98'
    with chest(bulge=bust()): dungarees(HI, LO, 'leather:9a6c28', 'cloth:7c96d8', SK, 'eaecf2', hair=False, her=True)
    with gown(off=0.016, flare=[(0, 0.004), (56, 0.006), (112, 0.004)]):
        SH = c_('eceef4'); X('gown', -5, 113, SH, t=2.5, to=c_('9c9ca8'), way='v', span=(0.45, 1.0), **WV); wr('gown', 8, 100, 15, 31, d=0.42, l=0.25); [S(q, 8, 0.4, 0.2) for q in ('~6,54 30,60 60,53', '~-60,56 -34,60 -8,55')]; X('gown', 103, 113, c_('5c6478'), t=4.5, b=2); [I(f'-73,{y} 73,{y}', 1.8, c_('2c3448')) for y in (103.5, 107.5, 112)]; I('-73,105.4 73,105.4', 1.1, c_('a4acc0'))
    with belt(off=0.050):
        DB = 'leather:4a2c1a'; X('belt', 106, 136, DB, t=5, b=3); [I(f'-200,{y} 200,{y}', 1.6, 'leather:8c5c30') for y in (108, 134)]
        for x in range(36, 200, 32): P2(f'{x},112! {x+24},112! {x+24},130! {x},130!', 'leather:3a2438', t=6.5, b=2); I2(f'{x},112 {x+24},112 {x+24},130 {x},130', 1.3, 'leather:7c4c28', closed=True); [O2(x + a, 121, 1.8, 'black:0c080c', set='leather:7c5c80') for a in (8, 16)]
        P('-21,105 21,105 21,137 -21,137', 'steel:d0ccc4', t=9, b=3.5); P('-14.5,111 14.5,111 14.5,131 -14.5,131', 'leather:584460', t=9.5, b=1.5); I('-14.5,111 14.5,111 14.5,131 -14.5,131', 2, 'black:1c181c', closed=True); I('-20,106.6 20,106.6', 1.6, 'steel:ffffff'); [O2(8 * a, 121, 1.4, 'steel:8c7c94') for a in (1,)]; S('~-12,118 0,122 12,118', 5, 0.4, 0.4)
    with form(around(0.635, 0.285, 0.290, 0.01), around(0.590, 0.330, 0.332, 0.01), around(0.540, 0.385, 0.385, 0.01), around(0.485, 0.425, 0.425, 0.01), slot='waist', on='hips', both=False, thick=0.018, step=(6, 12)):
        P('~-51,-3! 51,-3! 51,70! 38,76 25,72 12,79 0,82! -12,79 -25,72 -38,76 -51,70!', 'cloth:544cac', t=4, b=3, to='cloth:3c2c7c', way='v', **WV); [S(f'~{x},14 {x+1.5},44 {x+(i%3-1)*2.5},76', 6, 0.42, 0.5) for i, x in enumerate(range(-46, 50, 8))]; I('~-50,68 -38,74 -25,70 -12,77 0,80 12,77 25,70 38,74 50,68', 1.4, 'cloth:241c54'); stitch('~-50,65 -38,71 -25,67 -12,74 0,77 12,74 25,67 38,71 50,65', 'cloth:948cd8', 3, 1); [P(f'{s*7-2.4},8! {s*7+2.4},8! {s*7},24!', c_('d8dcf0'), t=6, b=1) for s in (1, -1)]
    with robe(wide=0.075, fold=0.03):
        SB = 'cloth:3c3a96'; X('skirt', -4, 134, SB, t=2, to='cloth:28246c', way='v', **WV); hang((-184, -140, -96, -52, -8, 36, 80, 124, 168), 10, 124, 9, 0.35, 0.4); [(I(f'~{x},-2 {x+1.4*(-1)**(x//11)},60 {x*1.01:.0f},128', 1.7, 'cloth:6c70d4'), stitch(f'~{x+1.6},0 {x+3},60 {x*1.01+1.6:.0f},128', 'cloth:241c5c', 6, 0.8)) for x in range(-187, 200, 17)]; wr('skirt', 30, 116, 8, 6, d=0.25, l=0.25); X('skirt', 129, 133.5, 'cloth:241c60', t=4, b=1.5); stitch('-200,126 200,126', 'cloth:8484dc', 5, 1); P('~92,18! 98,16! 98,44! 94,40', 'cloth:1c1848', t=1, b=1); I('~96,17 97,44', 1.6, 'cloth:8c90b8')
    slipper('leather:6c4420'); palms(SK)

# ── The two gentlemen: a short waistcoat scrolled in silver over a buttoned shirt, a sash of silver hooks, piped breeches ───────────────────────
def monocle():
    """A glass at his right eye in a gold ring, and its wire back to the ear."""
    q = np.linspace(0, 2 * math.pi, 13); cx, cy, z = -0.145, 1.615, 0.455
    NOW[0].pieces.append(dict(horn=[(cx + 0.075 * math.cos(a), cy + 0.075 * math.sin(a), z - 0.05 * abs(cx + 0.075 * math.cos(a) + 0.09) * 2) for a in q], r=[0.012] * 13, m='gold:c89848', slot='head', on='head', both=False, sides=5))
    horn(f'{cx-0.07},{cy},{z-0.02} {cx-0.17},{cy+0.01},{z-0.13} -0.36,1.62,0.12', [0.007, 0.007, 0.006], 'gold:a87c38', both=False, sides=4)
    with form(*flat(cx - 0.072, cx + 0.072, cy + 0.072, cy - 0.072, z + 0.002, n=5, bow=0.012), slot='head', on='head', both=False, thick=0.006, step=(12, 12)):
        P(G.circle(0, 40, 48, 38), 'silver:c4d4dc', t=2, b=1); P('~-34,34! -20,12 10,6 26,14! 0,24 -20,48!', 'silver:ffffff', t=2.6, b=1); I('~-20,62 8,70 34,50', 5, 'silver:f4fcff')
    halo(f'{cx},{cy},{z+0.02}', 0.07, 'e0f0ff', slot='head', on='head', both=False, alpha=0.35)
def hook(x, y, s, m, f=1, turned=False, w=2.6):
    """One of the waistcoat's silver scrolls: a stem that ends in two curls."""
    g = lambda a, b: f'{x+f*(b if turned else a)*s:.1f},{y+(a if turned else b)*s:.1f}'
    for q in (((-.2, -1), (.5, -1.05), (.75, -.65), (.35, -.4), (0, -.55), (.1, -.2), (0, 0)), ((0, 0), (.1, .2), (0, .55), (.35, .4), (.75, .65), (.5, 1.05), (-.2, 1))): p = '~' + ' '.join(g(*z) for z in q); I(p, w + 1.8, D(m, 0.28)); I(p, w, m); I(p, w * 0.35, D(m, 1.5))
def gent(n, sk, V1, V2, bead, sash, hookc, TR, TR2, knee, KB, sv='steel:b8aeb8', cuffed=False, lowsl='8c7a5c', shoe='leather:3c3e44', glove='leather:5c2018'):
    SH, SV = c_('ece6da'), sv
    with suit(n, 'rogue'):
        monocle()
        with chest():
            X('torso', -4, 126, SH, t=2, to=c_('a89c84'), way='v', span=(0.3, 0.85), **WV); [S2(q, 8, 0.5, 0.35) for q in ('~20,92 50,90 84,97', '~18,104 54,100 100,108', '~22,116 60,112 100,118', '~196,92 150,96 112,92', '~196,108 150,104 112,112', '~30,84 40,100 34,118', '~64,84 72,100 66,118')]
            P('~-34,-4! 34,-4! 20,8 0,14! -20,8', sk, t=3, b=1); S('~-20,2 0,8 20,2', 5, 0.3, 0.1)
            P('~-16,18! 16,18! 15,126! -15,126!', c_('e4dcd0'), t=4, b=2, to=c_('b4a890'), way='v', span=(0.35, 0.95)); I2('15,22 14,126', 1.8, D(SH, 0.5)); S('0,20 0,126', 4, 0.5, 0.3); stitch('12.4,22 11.6,124', D(SH, 0.55), 4, 0.9); stitch('-12.4,22 -11.6,124', D(SH, 0.55), 4, 0.9); [(O2(6.6, y, 2.9, bead, ry=3.8, set=D(SH, 0.35)), O2(6, y - 1.3, 0.9, D(bead, 1.7))) for y in range(28, 122, 13)]
            TB = 'cloth:%02x%02x%02x' % tuple(int(v * 255) for v in _t.stuff(V2)[0])
            P2('~34,-5! 74,-5! 78,20 84,42 96,54 114,48 128,26 146,-5! 200,-5! 200,87! 150,87 100,87 84,85! 74,79 58,78 41,74! 36,60 31,42 27,20! 26,8', V1, t=6, b=3, to=TB, way='v', span=(0.2, 0.75), **WV)
            [S2(q, 9, 0.5, 0.5) for q in ('~38,30 56,38 74,34', '~40,50 62,58 86,54', '~196,14 176,26 150,22', '~196,34 170,42 146,36', '~196,54 160,60 126,56', '~50,6 60,20 64,36')]; S('200,0 200,70', 5, 0.4, 0.35); S('-200,0 -200,70', 5, 0.4, 0.35); Z2('~46,-4 72,-4 74,22 50,24', 1.22, 7); Z2('~140,-4 190,-4 190,24 148,24', 1.2, 9)
            ln('~26,14 29,38 34,58 40,72', 3.4, SV); L3('~31,16 35,38 40,56 46,66', 1.6, SV); [L3(q, 3.4, SV) for q in ('~40,72 56,76 72,77 84,84 100,86 150,86 200,86',)]; [L3(q, 2.6, SV) for q in ('~44,66 58,64 70,70 86,75 104,77 150,77 200,77',)]; [ln(q, 5.0, D(V2, 0.8)) for q in ('~90,80.6 104,81.5 150,81.5 200,81.5',)]; [L3(q, 2.8, SV) for q in ('~50,75 44,70 46,62 54,62 55,69 50,69', '~84,84 77,83 74,75 81,72 84,77', '~64,76 61,70 66,66 71,70', '~30,18 36,12 40,18 36,23')]
            P2('~30,-6! 48,-5! 46,6 38,16! 28,12 12,20! 6,13 18,6', c_('f0ece6'), t=8, b=3); I2('~47,-4 45,6 37,16 28,11 12,19', 1.8, D(SH, 0.55)); S2('~36,-2 34,6 24,9', 5, 0.4, 0.2); P2('~200,-6! 160,-6! 164,4 180,8 200,12!', c_('e8e2d8'), t=8, b=3); I2('~161,-4 165,4 181,8 200,12', 1.6, D(SH, 0.55))
            for q in ('~-21,16 -12,30 0,35 12,30 21,16', '~-18,16 -15,36 0,48 15,36 18,16'): I(q, 3.8, 'leather:3c1c08'); stitch(q, 'gold:d89444', 3.2, 2.6)
            [pl(f'~{x},{y-4}! {x+3},{y+2} {x},{y+6}! {x-3},{y+2}', 'gold:c8843c', 'gold:f0c070', 7, 1.5, 1) for x, y in ((0, 38), (0, 51), (-9, 34), (9, 34))]
        with gown(flare=[(0, 0.006), (40, 0.012), (70, 0.024), (86, 0.026), (92, 0.012), (112, 0.004)]):
            X('gown', -5, 113, c_('f0ebe2'), t=2.5, to=c_(lowsl), way='v', span=(0.28, 0.72), **WV); wr('gown', 6, 50, 7, 41, d=0.35, l=0.22); [S(f'~-73,{y} -30,{y+3} 10,{y-2} 40,{y+3} 73,{y}', 7, 0.42, 0.35) for y in (58, 67, 75, 83)]; S('~8,52 36,58 64,51', 8, 0.45, 0.25); [S(f'~{x},84 {x+2},92 {x},98', 4, 0.4, 0.3) for x in range(-66, 72, 12)]
            if not cuffed: [(I(f'-73,{y} 73,{y}', 3, D(c_(lowsl), 0.5)), I(f'-73,{y-0.4} 73,{y-0.4}', 1.5, 'cloth:d8ccc0')) for y in (90, 97)]; X('gown', 105, 113, c_(lowsl), t=5, b=2.5); I('-73,105 73,105', 1.8, D(c_(lowsl), 0.5))
        if cuffed:
            with bracers(off=0.03, flare=[(76, 0.012), (92, 0.002), (112, 0)]):
                X('fore', 77, 112, V1, t=4, b=2); X('fore', 80, 100, 'cloth:8c2c1c', t=4.5, b=2, **WV); I('-73,90 73,90', 3.2, 'cloth:3c0c08'); I('-73,88.4 73,88.4', 1.1, 'cloth:c85c3c'); rim('fore', 76, 82, SV, 7); rim('fore', 98, 103, SV, 7); X('fore', 103, 110, c_('a89c80'), t=5, b=2); I('-73,106.4 73,106.4', 1.6, c_('5c5040'))
                for x in (37, -36): [hook(x + a, 90, 7.4, SV, f) for a, f in ((3.4, 1), (-3.4, -1))]
        with gloves(off=0.018):
            GL = glove; P('-76,102 76,102 76,136 62,138 50,133 37,138 24,133 12,137 -10,132 -40,136 -76,136', GL, t=3, b=2); [S(q, 6, 0.5, 0.55) for q in ('~6,112 34,108 66,113', '~10,124 38,119 68,125', '~-60,116 -34,112 -10,118')]; I('-73,109 73,109', 2, D(GL, 0.45)); stitch('-73,112 73,112', D(GL, 1.8), 4, 1); I('~-76,136 -40,136 -10,132 12,137 24,133 37,138 50,133 62,138 76,136', 1.8, D(GL, 1.7)); [I(f'~{x},114 {x+1},124 {x+2},133', 1.4, D(GL, 0.5)) for x in (14, 37, 60)]; X('hand', 101, 106, D(GL, 1.3), t=5, b=2)
        with belt():
            X('belt', 104, 137, sash, t=4, b=3, **WV); [S(q, 6, 0.55, 0.55) for q in ('~-200,112 -100,115 0,111 100,115 200,112', '~-200,121 -100,119 0,122 100,119 200,121', '~-200,130 -90,127 0,131 90,127 200,130')]; I('-200,105.5 200,105.5', 1.6, D(sash, 1.6)); I('-200,136 200,136', 1.8, D(sash, 0.45))
            P('~-19,105! 19,105! 18,142! -18,142!', D(sash, 0.7), t=5.5, b=2); P('-7,106 7,106 7,141 -7,141', D(hookc, 0.9), t=6, b=2); I('0,107 0,140', 1.6, D(hookc, 0.5))
            for s in (1, -1): [(P(f'{s*(x-2.4):.1f},{y0} {s*(x+2.4):.1f},{y0} {s*(x+2.4):.1f},{y1} {s*(x-2.4):.1f},{y1}'if s>0 else f'{s*(x+2.4):.1f},{y0} {s*(x-2.4):.1f},{y0} {s*(x-2.4):.1f},{y1} {s*(x+2.4):.1f},{y1}', hookc, t=8, b=2), [(O(s * (x + 7 * o), y, 6.4, 'steel:5c5864', ry=6.6), O(s * (x + 7 * o), y, 5.2, hookc, ry=5.4), O(s * (x + 7.4 * o), y, 2.4, D(sash, 0.45), ry=2.6)) for y in (y0 + 7, y1 - 7)]) for x, o, y0, y1 in ((10, 1, 105, 141), (50, 1, 105, 138), (62, -1, 105, 138) if False else (52, 1, 105, 138))]
        with hips():
            hb(TR, seam_=False); [(I(q, 3.4, D(SV, 0.35)), I(q, 1.9, SV)) for s in (1, -1) for q in (f'~{s*66},118 {s*70},146 {s*66},178', f'~{s*142},118 {s*138},146 {s*140},178')]; Z2('~20,130 60,126 60,160 30,160', 1.15, 8)
        with legs(flare=[(0, 0), (58, 0.008), (66, 0.012), (67, 0.0), (90, 0)]):
            X('leg', 34, 88, knee, t=1.5); [S(f'~{x},58 {x+(i%3-1)*2},68 {x},80', 5, 0.55, 0.6) for i, x in enumerate(range(-62, 66, 10))]
            EG = '~-70,58! -44,60 -30,50 -14,42 0,40 12,46 24,54 40,60 70,58!'; P('-70,-4! 70,-4! ' + ' '.join(EG.replace('~', '').split()[::-1]), TR, t=4, b=2, to=TR2, way='v', **WV) if 0 else P('~-70,-4! 70,-4! 70,58! 40,60 24,54 12,46 0,40 -14,42 -30,50 -44,60 -70,58!', TR, t=4, b=2, to=TR2, way='v', span=(0.35, 1.0), **WV)
            wr('leg', 6, 44, 9, 17, d=0.4, l=0.5); Z('~-22,8 -4,8 -4,36 -20,36', 1.25, 7); L3(EG.replace('!', ''), 3, SV); [(I(q, 3.4, D(SV, 0.35)), I(q, 1.9, SV)) for q in ('~10,-4 11,20 9,44', '~-56,-4 -54,24 -56,58')]
        with boots(flare=[(57, 0.046), (62, 0.046), (80, 0.030), (94, 0.003), (150, 0)]):
            X('boot', 57, 138, KB, t=2.5); wr('boot', 72, 94, 9, 19, d=0.55, l=0.6); shoe_(shoe); X('boot', 57, 67, D(SV, 0.72), t=6, b=3); I('-66,58.6 66,58.6', 1.6, D(SV, 1.35)); X('boot', 67, 71, D(KB, 0.4), t=4, b=1); X('boot', 98, 103, SV, t=4.5, b=1.5) if 0 else aband(-7, 0, D(SV, 0.62))
            for x in (0, 26, -46, 60): [(I(q, 4.4, D(KB, 0.25)), I(q, 2.8, SV), I(q, 0.9, D(SV, 1.5))) for f in (1, -1) for q in (f'~{x+f*1.5},85 {x+f*2},79 {x+f*3},73 {x+f*7},68 {x+f*11},70 {x+f*8},75', f'~{x+f*2},85 {x+f*7},84.5 {x+f*8},80 {x+f*4},79')]
gent('leather716', lit_(HIS[0]), 'cloth:94441a', 'cloth:701a10', 'gold:b8842c', 'cloth:4c4068', 'steel:b8b4c4', 'cloth:a83a1a', 'cloth:842414', 'cloth:3c4048', 'cloth:983a18', cuffed=True, lowsl='a09278')
gent('leather719', lit_(HIS[3]), 'cloth:3c3c4e', 'cloth:30303e', 'steel:8c8890', 'cloth:4c7c30', 'steel:b8b4bc', 'cloth:343a4c', 'cloth:282c3a', 'cloth:5c8424', 'cloth:3c4650', lowsl='a08454', glove='leather:30384c', shoe='leather:343840')

with suit('cloth718', 'mage'):   # Abercrombie: a hermit's coat of bottle green faced in mustard, a ragged mauve mantle over it, a knotted sash, a hem of old suede
    SK = lit_(HIS[3]); BG, MU, MA, LI, SU = 'cloth:4c6058', 'cloth:9a8834', 'cloth:6c647c', c_('a8a4b4'), 'leather:7c5834'
    with chest():
        X('torso', -4, 126, BG, t=2, to='cloth:3c4c44', way='v', **WV); [S2(q, 8, 0.55, 0.5) for q in ('~26,60 34,78 30,98', '~44,60 50,78 44,98', '~64,60 70,80 62,98', '~84,62 88,80 82,98', '~110,56 112,76 108,98', '~140,54 136,76 140,98', '~160,54 158,76 164,98', '~184,56 180,76 186,98')]
        P('~-15,54! 15,54! 14,102! -14,102!', MU, t=5, b=2.5, **WV); I('0,56 0,102', 2.4, 'cloth:241c0c'); [I2('13,56 12.4,100', 1.4, D(MU, 0.5))]; [(O2(6.6, y, 3.2, 'bone:c8bc74', set='cloth:3c3410'), O2(6, y - 1, 1, 'bone:fff8d0')) for y in (67, 82)]
        P('~-32,-5! 32,-5! 20,12 0,24! -20,12', SK, t=3, b=1); S('0,2 0,20', 5, 0.3, 0.1); P('~-26,2! -14,14 0,24! 14,14 26,2! 26,22 18,34 21,46 14,50 13,57! 0,60 -13,57! -14,50 -21,46 -18,34 -26,22', LI, t=5, b=2); I('0,26 0,58', 1.6, D(LI, 0.45)); [L3(q, 2, D(LI, 0.62)) for q in two('~24,8 16,18 4,27', '~14,50 12,42 18,36')]; [(O2(6.5, y, 2.8, 'silver:dcdce4', set='cloth:44404c'),) for y in (40, 51)]; [S2(q, 5, 0.4, 0.3) for q in ('~4,34 10,38 16,30',)]
        g = np.random.default_rng(8); L = [(24, 20), (30, 52)] + [(30 + i * 7.4, 52 + (7 if i % 2 else 0) + g.uniform(-2, 2)) for i in range(1, 24)] + [(200, 50)]
        P2('~26,-5! 200,-5! 200,50! ' + ' '.join(f'{x:.0f},{y:.0f}!' for x, y in L[::-1][1:-1]) + ' 24,20!', MA, t=8, b=4, to='cloth:3c3648', way='v', span=(0.5, 1.0), **WV); [S2(f'~{x},{30+(x*7%9)} {x+2},46 {x+1},60', 5, 0.6, 0.45) for x in range(34, 200, 13)]; [S2(q, 9, 0.45, 0.45) for q in ('~34,8 60,18 90,10', '~40,28 70,34 100,24', '~196,16 160,26 130,14', '~196,34 164,40 128,30')]; stitch('~28,20 33,40 34,48', D(MA, 1.6), 4, 1)
        P2('~200,-6! 150,-6! 160,4 184,12 200,24!', D(MA, 0.85), t=10, b=3); I2('~152,-4 161,5 185,13 200,25', 1.7, D(MA, 0.45)); P2('~24,-6! 44,-6! 40,8 27,22! 22,12', D(MA, 1.1), t=10, b=3); I2('~44,-5 40,9 27,23', 1.7, D(MA, 0.45))
        X('torso', 98, 126, MU, t=6, b=3, **WV); [S(q, 7, 0.45, 0.4) for q in ('~-200,104 -100,107 0,104 100,107 200,104',)]; I('-200,99.4 200,99.4', 1.5, D(MU, 1.45)); scr(-190, 100, 190, 109, MU, 50, 5, 8, 0.1); [Z(f'~{x},100 {x+14},99 {x+12},109 {x+2},109', 0.72, 3) for x in (-150, -84, 40, 96, 170)]
    with gown(off=0.018, flare=[(0, 0.004), (60, 0.012), (88, 0.028), (98, 0.008), (113, 0.010)]):
        GS = 'cloth:6c7c74'; X('gown', -5, 113, GS, t=2, to='cloth:3e5046', way='v', span=(0.35, 0.95), **WV); wr('gown', 26, 94, 14, 47, d=0.5, l=0.5); [S(q, 9, 0.5, 0.45) for q in ('~8,54 34,60 64,53', '~-60,58 -34,62 -10,56')]
        g = np.random.default_rng(3); P('~-76,-5! 76,-5! ' + ' '.join(f'{76-i*7.6:.0f},{(24 if i%2 else 17)+g.uniform(-2,2):.0f}!' for i in range(21)), MA, t=7, b=4, to='cloth:3c3648', way='v', span=(0.45, 1.0), **WV); [S(f'~{x},4 {x+2},14 {x},22', 6, 0.5, 0.4) for x in range(-66, 72, 12)]; S('~4,6 37,0 70,6', 8, 0.3, 0.4)
        X('gown', 98, 113, MU, t=5, b=3, **WV); I('-73,98.6 73,98.6', 1.6, D(MU, 0.45)); I('-73,100.4 73,100.4', 1.2, D(MU, 1.4)); scr(-70, 100, 70, 111, MU, 24, 6, 6); stitch('-73,110 73,110', D(MU, 0.5), 4, 1)
    with belt(off=0.058):
        SA = 'cloth:8c8898'; X('belt', 107, 138, SA, t=5, b=4, **WV); [S(q, 7, 0.6, 0.5) for q in ('~-200,114 -100,118 -16,122', '~200,114 100,118 16,122', '~-200,124 -90,126 -14,124', '~200,124 90,126 14,124', '~-200,132 -90,131 -14,127', '~200,132 90,131 14,127')]; X('belt', 134, 138, 'cloth:44404e', t=4, b=1)
        P('~-12,108! 0,105 12,108! 15,121 11,136! 0,140 -11,136! -15,121', D(SA, 1.15), t=9, b=4, dome=True); [S(q, 4, 0.55, 0.4) for q in ('~-6,109 -3,122 -7,136', '~0,108 1,122 0,138', '~6,109 5,122 7,136')]
    with robe(wide=0.085, fold=0.04):
        SG = 'cloth:44544c'; X('skirt', -4, 134, SG, t=2, **WV); hang((-186, -166, -146, -124, -102, -80, -58, -40, 38, 56, 78, 100, 122, 144, 164, 184), 0, 122, 7, 0.45, 0.5, 1.28); S('200,0 200,120', 6, 0.5, 0.4)
        P('~-203,117! ' + ' '.join(f'{x},{114+((i*37)%7)-(5 if abs(x)<60 else 0)}' for i, x in enumerate(range(-190, 191, 9))) + ' 203,117! 203,134! -203,134!', SU, t=4, b=2.5); scr(-195, 118, 195, 131, SU, 110, 9, 9, 0.6); [Z(f'~{x},116 {x+16},118 {x+12},133 {x-2},132', k, 4) for x, k in ((-170, .7), (-120, 1.25), (-76, .72), (60, .72), (108, 1.25), (150, .7), (182, 1.2))]; I('-200,132 200,132', 1.8, D(SU, 0.45))
        P2('~2,-4! 24,-4! 27,60 29,134! 2,134!', MU, t=5, b=2.5, to='cloth:8c6c34', way='v', **WV); I2('~22,-2 25,60 27,132', 1.5, D(MU, 0.5)); stitch('~20,0 23,60 25,130', D(MU, 1.4), 5, 1); stitch('~-20,0 -23,60 -25,130', D(MU, 1.4), 5, 1); I('0,-4 0,134', 3.6, 'cloth:1c140a'); [S2(q, 6, 0.4, 0.4) for q in ('~8,4 9,50 10,110', '~15,20 17,70 17,120')]; scr(-24, 0, 24, 130, MU, 30, 12, 9, 1.4)
    palms(SK)
    with bb('leather:8c4824', 'leather:8c4824', 80, [(78, 0.004), (100, 0), (150, 0)]): aband(-8, 0, 'leather:a89868')

# ── Madame Eva ────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def lace_(w, y0, y1, m, step=9, x0=None, x1=None, deep=True):
    """Open lace: leaves in pairs hung from a cord, what's under showing between."""
    wide = W.get(w, 200); a, b = (-wide if x0 is None else x0), (wide if x1 is None else x1); n = round((b - a) / step); s = (b - a) / n; h = y1 - y0
    for i in range(n):
        x = a + (i + 0.5) * s
        for q in (f'~{x-s*.5:.1f},{y0} {x-s*.46:.1f},{y0+h*.4:.1f} {x},{y0+h*.62:.1f} {x+s*.46:.1f},{y0+h*.4:.1f} {x+s*.5:.1f},{y0}', f'~{x},{y0+h*.62:.1f} {x-s*.34:.1f},{y0+h*.8:.1f} {x},{y1} {x+s*.34:.1f},{y0+h*.8:.1f} {x},{y0+h*.62:.1f}', f'{x},{y0} {x},{y0+h*.5:.1f}'): I(q, 1.9, D(m, 0.45)); I(q, 1.1, m)
with suit('cloth720', 'mage'):   # Madame Eva: a plum waistcoat with blue-green clasps over figured mauve silk, black lace at throat, wrist and hem, a great red stone at her belt
    SK = lit_(HERS_[4]); PL, MV, DK, VI = 'cloth:46383e', c_('8c8498'), c_('4c4a60'), 'cloth:743c50'
    with chest(bulge=bust()):
        X('torso', -4, 126, c_('6c6880'), t=2, **WV); P('~-28,-5! 28,-5! 18,14 7,32 0,40! -7,32 -18,14', SK, t=3, b=1); S('0,16 0,36', 6, 0.4, 0.1); P2('~28,-5! 32,-5! 22,16 12,34! 3,44! 0,40! 7,32 18,14', DK, t=5, b=2)
        P('~-12,42! 0,46 12,42! 15,102! -15,102!', c_('8a8298'), t=4, b=2, **WV); I2('11.5,46 14,100', 1.6, c_('34304a')); [(pl(f'0,{y-4}! 4,{y}! 0,{y+4}! -4,{y}!', c_('5c5870'), c_('b4acc4'), 5.5, 1, 1.1),) for y in (54, 64, 74, 84, 94)]; [I2(f'~10,{y} 5,{y+4} 9,{y+8}', 1.3, c_('4c4860')) for y in range(48, 94, 10)]
        P2('~30,-5! 78,-5! 80,20 86,40 96,50 114,44 126,24 140,-5! 200,-5! 200,96! 140,98 80,98 40,99! 24,98 16,90! 15,70 14,50! 20,30 32,10', PL, t=6, b=4, to='cloth:32262c', way='v', **WV); I2('~31,-4 21,28 15,50 16,72 17,90 25,98 40,99 80,97.6 140,97.6 200,96', 3.4, D(VI, 0.5)); I2('~31,-4 21,28 15,50 16,72 17,90 25,98 40,99 80,97.6 140,97.6 200,96', 1.8, VI); [S2(q, 9, 0.6, 0.5) for q in ('~24,58 40,63 62,56', '~24,78 50,84 92,76', '~196,28 170,38 140,28', '~196,54 160,62 124,54', '~196,78 160,84 120,78', '~50,8 60,22 74,32')]; shades('~22,30 44,26 48,44 24,50', '~142,16 186,18 184,60 148,58', k=1.28); [stitch(q, D(PL, 1.7), 4, 0.9) for q in ('~35,-2 25,28 19,50', '~-35,-2 -25,28 -19,50')]
        for y in (66, 82): [(I2(q, 3.0, 'black:14100e'), I2(q, 1.6, 'steel:5c9ca4')) for q in (f'~20,{y-3} 27,{y} 34,{y-4}', f'~20,{y+4} 27,{y} 33,{y+4}')]; O2(27, y, 2.4, 'steel:78c0c0')
        P2('~20,90! 60,88! 62,74 30,75!', D(PL, 0.8), t=6.4, b=2) if 0 else [S2(q, 5, 0.6, 0.4) for q in ('~22,90 28,94 40,93',)]
        X('torso', 101, 126, c_('6c6880'), t=5, b=2, **WV); [S(f'~{x},101 {x+(6 if x<0 else -6)},108 {x+(3 if x<0 else -3)},112', 5, 0.55, 0.5) for x in range(-190, 200, 12)]; lace_('torso', 99, 109, c_('343044'), 12)
    with collar(lean=0.0, root=4): lace_('collar', -20, 2, c_('6c6070'), 12); [(I(f'-200,{y} 200,{y}', 2.6, c_('4c4454')), I(f'-200,{y-0.4} 200,{y-0.4}', 1, c_('a89cac'))) for y in (-20, -8, 2)]; P('~-200,-21! 200,-21! 200,3! 60,3 0,8! -60,3 -200,3!', c_('54485a'), t=2, b=1); lace_('collar', -19, 3, c_('bcaebc'), 12); [I(f'-200,{y} 200,{y}', 2, c_('2c2430')) for y in (-20.4, 2)]
    with gown(off=0.015, flare=[(0, 0.012), (18, 0.012), (26, 0.004), (74, 0.010), (84, 0.006), (112, 0.002)]):
        X('gown', -5, 113, SK, t=1, b=1); X('gown', -5, 96, c_('4e4c62'), t=3, b=1.5, **WV); P('-76,-5 76,-5 76,20 -76,20', c_('9c94a8'), t=4, b=3, **WV); [S(q, 8, 0.4, 0.3) for q in ('~8,8 36,14 64,8', '~-50,6 -30,12 -12,8')]
        for y, m in ((19, '34304a'), (26, 'a098b0'), (33, '34304a'), (47, '2c2a40')): I(f'~-73,{y} -36,{y+2} 0,{y} 37,{y+2} 73,{y}', 3.4 if m[0] in '23' else 2.4, c_(m))
        P('-76,35 76,35 76,46 -76,46', c_('a49cb4'), t=4.5, b=1.5); [(I(f'~{x-3},36 {x},40 {x-1},45', 1.7, c_('4c4860')), O(x + 3.6, 39, 1.3, c_('4c4860'))) for x in range(-68, 74, 9)]
        [S(q, 7, 0.55, 0.55) for q in ('~-60,58 -30,52 0,60', '~6,54 36,62 66,52', '~-50,66 -20,70 6,64', '~14,72 40,66 66,72', '~-30,76 0,72 30,78')]; [S(f'~{x},74 {x+1},84 {x},92', 4, 0.6, 0.6) for x in range(-68, 72, 9)]; [P(f'~{x-3},84! {x},76 {x+3},84! {x},93!', c_('6c6880'), t=4, b=1.5) for x in range(-66, 74, 12)]; [I(f'-73,{y} 73,{y}', 2.4, c_('28263a')) for y in (74, 95.5)]
        lace_('gown', 97, 113, c_('34303c'), 9)
    with belt(off=0.058):
        TL = 'leather:20403e'; P('~-203,107! -60,108 0,104! 60,108 203,107! 203,132! 60,134 0,139! -60,134 -203,132!', TL, t=5, b=3); [S(q, 6, 0.55, 0.6) for q in ('~-200,114 -100,117 -40,115', '~200,114 100,117 40,115', '~-200,124 -100,122 -40,125', '~200,124 100,122 40,125')]; [I(f'~-200,{a} -60,{a+1} -26,{b}', 1.4, D(TL, 1.9)) for a, b in ((109, 108),)]; I('~200,109 60,110 26,108', 1.4, D(TL, 1.9)); stitch('-200,129.5 -30,131', 'leather:5c8c84', 5, 1); stitch('200,129.5 30,131', 'leather:5c8c84', 5, 1)
        O(0, 121, 30, 'gold:c89030', ry=17.5); I(G.circle(0, 121, 27.5, 15.4), 1.6, 'gold:ffdc80', closed=True); I(G.circle(0, 121, 23.5, 12.4), 1.8, 'gold:5c3408', closed=True); O(0, 121, 21, 'gem:c84020', ry=10.4, set='gold:7c4c10'); Z(G.circle(-4, 117, 11, 4), 1.7, 3); Z(G.circle(0, 128, 15, 3), 0.7, 3); [O(28 * math.cos(a), 121 + 16 * math.sin(a), 1.3, 'gold:ffe49c') for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
        O2(58, 121, 14, 'gold:b88434', ry=10); O2(58, 121, 9.5, 'black:12282a', ry=6.4)
    with robe(wide=0.07, fold=0.024):
        SL = 'cloth:4c5266'; X('skirt', -4, 134, SL, t=2, to='cloth:202438', way='v', span=(0.1, 0.85), **WV); [S2(q, 13, 0.4, 0.45) for q in ('~196,30 150,44 110,24', '~196,52 146,62 98,36', '~196,76 150,84 100,56', '~190,100 150,106 104,84')]
        P('~-30,-4! 30,-4! 46,40 54,134! -54,134! -46,40', 'cloth:424658', t=3, b=2, to='cloth:242838', way='v', **WV); hang((-44, -33, -22, -11, 0, 11, 22, 33, 44), 10, 112, 5, 0.5, 0.65, 1.3); P('~-16,-4! 16,-4! 9,14 0,28! -9,14', 'cloth:706c84', t=5, b=2.5); I('~15,0 9,14 0,27 -9,14 -15,0', 1.6, 'cloth:2c2838'); I('~7,2 0,16 -7,2', 1.4, 'cloth:a49cb4')
        P2('~24,-4! 40,-4! 62,16 84,50 92,134! 54,134! 50,60 40,24', 'cloth:404458', t=5, b=4, to='cloth:202438', way='v', **WV); [S2(q, 8, 0.6, 0.6) for q in ('~32,0 52,28 60,80', '~38,-2 66,28 76,84', '~28,4 46,40 52,100', '~44,-2 84,20 110,34', '~50,-3 100,8 140,14')]; I2('~26,0 41,26 51,62 55,130', 1.7, 'cloth:201e2c')
        X('skirt', 107, 109.5, 'cloth:201e2c', t=3, b=1); lace_('skirt', 108, 121, 'cloth:484a5c', 14, -92, 92); scroll('skirt', 127, 4.5, 'cloth:484a5c', 18, 1.6, -92, 92); [I(f'-200,{y} 200,{y}', 1.8, 'cloth:1c1a28') for y in (121.5, 132.5)]
    slipper('leather:24222c'); palms(SK)

with suit('leather721', 'rogue'):   # Remy "Two Times": a blue vest laced down its front over a pale shirt, a worked collar, laced bracers in gilt leather, breeches in great cuffs
    SK = lit_(HIS[2]); BV, PA, OR, NA, TB = 'cloth:4c74a0', 'cloth:8cb0c0', 'leather:a8642c', 'cloth:343c68', 'cloth:4260a4'
    with chest():
        X('torso', -4, 126, PA, t=2, **WV); [S2(q, 7, 0.45, 0.4) for q in ('~84,70 96,76 108,70', '~84,90 96,94 108,88')]; P('~-20,-4! 20,-4! 12,10 0,20! -12,10', SK, t=3, b=1); S('0,2 0,16', 5, 0.3, 0.1)
        P('~-46,-5! -18,-5! -10,10 0,20! 10,10 18,-5! 46,-5! 66,-5! 64,20 68,40 78,56! 80,74 76,92 84,110! 84,126! -84,126! -84,110! -76,92 -80,74 -78,56! -68,40 -64,20 -66,-5!', BV, t=5, b=3, to='cloth:28406c', way='v', span=(0.2, 0.95), **WV); I2('~65,-4 63,20 67,40 77,56 79,74 75,92 83,110 84,120', 3.6, 'leather:3c1c10'); I2('~65,-4 63,20 67,40 77,56 79,74 75,92 83,110 84,120', 1.8, OR)
        P2('~200,-5! 138,-5! 142,18 134,34 124,54! 122,76 126,94 112,112! 112,126! 200,126!', BV, t=5, b=3, to='cloth:28406c', way='v', span=(0.2, 0.95), **WV); I2('~139,-4 143,18 135,34 125,54 123,76 127,94 113,112', 3.6, 'leather:3c1c10'); I2('~139,-4 143,18 135,34 125,54 123,76 127,94 113,112', 1.8, OR)
        [S2(q, 11, 0.38, 0.32) for q in ('~12,34 34,42 60,34', '~10,50 36,58 70,50', '~12,66 40,72 74,66', '~10,82 40,88 72,82', '~10,98 40,104 78,98', '~12,112 44,114 78,110', '~196,20 170,34 148,24', '~196,42 164,52 138,44', '~196,64 160,72 130,66', '~196,86 160,92 130,88', '~196,106 160,110 120,108')]; S('200,20 200,118', 7, 0.35, 0.3); S('-200,20 -200,118', 7, 0.35, 0.3); shades('~18,28 48,26 50,44 22,46', '~150,14 186,16 184,42 152,44', k=1.2)
        [(O2(97, y, 2.2, 'black:2c1410', set='cloth:4c6c80'), O2(97.5, y + 0.4, 0.8, 'black:080404')) for y in (68, 80, 92, 102)]; [I2(q, 1.3, 'leather:6c3420') for q in ('90,68 104,80', '104,68 90,80', '90,80 104,92', '104,80 90,92', '90,92 104,102')]
        ln('~18,-4 10,11 0,21', 2.6, 'cloth:2c4064'); I2('~15,-3 8,10 0,18.6', 1.2, OR); I('0,21 0,124', 4.6, 'cloth:1c2c4c'); I('0,22 0,124', 1.6, SK) if 0 else None
        for i, y in enumerate((28, 42, 56, 70, 84, 98, 111)): [I(q, 3, 'leather:301408') for q in (f'-8,{y} 8,{y+7}', f'8,{y} -8,{y+7}')]; [I(q, 1.6, OR) for q in (f'-8,{y} 8,{y+7}', f'8,{y} -8,{y+7}')]; [(O2(8.5, y + a, 2.5, 'gold:c89040', set='leather:301408'), O2(8, y + a - 0.8, 0.8, 'gold:fff0a8')) for a in (0, 7)]
        P2('~20,-6! 58,-6! 54,8 44,20! 30,14 14,17! 9,11', 'cloth:7c78a4', t=8, b=3); I2('~57,-4 53,8 44,19 30,13 14,16', 2, D(OR, 0.8)); [L3(q, 1.7, 'leather:c07838') for q in two('~24,-2 30,4 38,2 40,8 34,10', '~44,-3 48,4 44,10 40,14', '~18,6 24,9 28,7', '~30,-4 34,-2')]; P2('~200,-6! 142,-6! 150,1 176,5 200,9!', 'cloth:5c6c94', t=8, b=3); I2('~144,-4 151,2 177,6 200,9.4', 1.9, OR)
    with gown(flare=[(0, 0.008), (20, 0.012), (24, 0.006), (48, 0.013), (50, 0.0), (112, -0.002)]):
        bared(SK, y0=52, hairy=True); X('gown', -5, 50, PA, t=4, b=2, **WV); [S(q, 9, 0.5, 0.4) for q in ('~8,32 34,38 62,31', '~-58,30 -34,36 -10,31', '~16,42 40,44 62,40')]; [I(f'-73,{y} 73,{y}', w, m) for y, w, m in ((45.4, 1.6, 'cloth:3c5c70'), (49, 1.8, 'cloth:3c5c70'))]; stitch('-73,47.2 73,47.2', 'cloth:c4dce4', 4, 1)
        P('~-76,-5! 76,-5! 76,20! 60,24 37,28 14,24 -6,20 -30,25 -54,23 -76,20!', BV, t=6, b=4, **WV); I('~-76,19.6 -54,22 -30,24 -6,19 14,23 37,27 60,23 76,19', 2, 'cloth:20304c'); [S(q, 8, 0.45, 0.45) for q in ('~10,8 36,14 64,8', '~-56,8 -34,14 -12,8', '~14,17 38,21 60,16')]
    with bracers(off=0.028, flare=[(60, 0.022), (74, 0.012), (92, 0.0), (112, 0.004)]):
        VI = 'cloth:5c58a4'; X('fore', 62, 112, VI, t=3, b=2, to='cloth:34305c', way='v', **WV); [S(f'~-73,{y} -20,{y+3} 24,{y-1} 73,{y}', 5, 0.42, 0.42) for y in (76, 83, 90, 97)]; GO = 'leather:b8782c'; X('fore', 61, 73, GO, t=7, b=4); I('-73,62.6 73,62.6', 1.7, D(GO, 1.5)); I('-73,72.6 73,72.6', 2, 'leather:3c1c08'); X('fore', 101, 112, GO, t=7, b=4); I('-73,102.4 73,102.4', 1.5, D(GO, 1.5)); scr(-70, 62, 70, 72, GO, 22, 5, 7, 0.2)
        P('~28,74! 46,74! 45,100! 29,100!', 'cloth:201c3c', t=4, b=1.5); [(I(f'30,{y} 44,{y+6}', 2.6, 'leather:3c1c08'), I(f'44,{y} 30,{y+6}', 2.6, 'leather:3c1c08'), I(f'30,{y} 44,{y+6}', 1.4, OR), I(f'44,{y} 30,{y+6}', 1.4, OR), [O(x, y, 2.4, 'gold:c88c3c', set='leather:301408') for x in (29, 45)]) for y in (76, 84, 92)]
    with belt():
        X('belt', 104, 137, NA, t=4, b=3, **WV); [S(q, 7, 0.55, 0.55) for q in ('~-200,112 -90,116 0,112 90,116 200,112', '~-200,122 -90,120 0,123 90,120 200,122', '~-200,131 -90,128 0,131 90,128 200,131')]; I('-200,105.4 200,105.4', 1.6, 'cloth:6c80a8'); I('-200,136 200,136', 1.7, 'cloth:14182c')
        O(0, 121, 24, 'gold:c08024', ry=17); I(G.circle(0, 121, 21, 14.2), 2, 'gold:6c3c08', closed=True); I(G.circle(0, 121, 22.8, 16), 1.2, 'gold:f8d078', closed=True); [I(G.circle(0, 121, 24 * k, 17 * k), 1.5, 'gold:7c4c10' if i % 2 else 'gold:f0bc54', closed=True) for i, k in enumerate((0.68, 0.60))]; [I(f'~-12,{y} 0,{y+1.6} 12,{y}', 1.5, 'gold:7c4c10') for y in (116, 121, 126)]
    with hips(): hb(TB)
    with legs(flare=[(0, 0), (48, 0.0), (52, 0.022), (75, 0.076), (77, 0.076), (90, 0.076)]):
        lb(TB, 61, y1=52, to='cloth:304884', way='v', n=11); C1, C2 = 'leather:9c5c30', 'leather:8c6018'
        X('leg', 50, 77.5, C1, t=4, b=3); I('-66,51 66,51', 2, 'leather:2c1408'); [S(f'~{x},52 {x+1.5},57 {x},61', 5, 0.4, 0.4) for x in range(-60, 66, 14)]; P('~27,51! 39,51! 33,62!', 'black:14080a', t=5, b=1); I('~26,51 33,63 40,51', 1.6, 'leather:c88850')
        X('leg', 60, 64, 'cloth:4c6468', t=5.5, b=1.5); I('-66,60.4 66,60.4', 1.1, 'cloth:98b4b4'); X('leg', 64, 77.5, C2, t=5, b=2.5); [S(f'~{x},64 {x+(i%3-1)*2},70 {x},77', 6, 0.4, 0.45) for i, x in enumerate(range(-62, 66, 12))]; I('-66,76.6 66,76.6', 1.7, D(C2, 1.35)); stitch('-66,67 66,67', 'leather:d8a850', 4.4, 1); scr(-64, 65, 64, 76, C2, 30, 7, 6, 1.2)
    BB = 'leather:30445a'
    with bb(BB, 'leather:283444', 58, [(58, 0.002), (150, 0)]): [S(f'~-66,{y} -30,{y+3} 0,{y-1} 30,{y+3} 66,{y}', 6, 0.45, 0.6) for y in (80, 88)]; wr('boot', 76, 106, 8, 71, d=0.5, l=0.65); [seam(f'{x},60 {x},112', BB) for x in (36, -36)]

# ── Magistrate Henry Maleb: the old coat with a band of skulls (as the named villain Morbent Fel's) ─────────────────────────────────────────
def fr(q, w, m, hi=1.45, k=0.28): I(q, w + 2.2, D(m, k)); T(q, w * 0.5, m); I(q, w * 0.26, D(m, hi))   # a raised cord: its dark foot, its body, the light on it
def fr2(q, w, m, hi=1.45): fr(q, w, m, hi); fr(neg(q), w, m, hi)
def l2(q, w, m): l1(q, w, m); l1(neg(q), w, m)
def veined(where, x0, x1, y0, y1, g, v, step=26):
    """Grey silk worked all over with curling veins."""
    h = y1 - y0; n = max(1, round((x1 - x0) / step)); s = (x1 - x0) / n
    for i in range(n):
        x = x0 + s * (i + .5); f = 1 if i % 2 else -1; q = lambda *p: '~' + ' '.join(f'{x+f*a*s:.1f},{y0+b*h:.1f}' for a, b in p)
        for p in (q((-.5, .75), (-.25, .35), (.05, .25), (.22, .5), (.05, .72), (-.08, .55)), q((.05, .25), (.32, .12), (.5, .3)), q((.05, .74), (.3, .92), (.5, .7)), q((-.45, .2), (-.3, .05))): I(p, 4.0, D(v, .35)); I(p, 2.3, v); I(p, .7, D(v, 1.5))
def scaly(o, m, y0, y1, xs, s=12):
    """Cut velvet in overlapping rounds."""
    P(o, m, t=5, b=3); y = y0; k = 0
    while y < y1:
        for x in np.arange(-xs + (s / 2 if k % 2 else 0), xs + .1, s): I(f'~{x-s*.5:.1f},{y:.1f} {x-s*.3:.1f},{y+s*.5:.1f} {x:.1f},{y+s*.62:.1f} {x+s*.3:.1f},{y+s*.5:.1f} {x+s*.5:.1f},{y:.1f}', 2.0, D(m, .6)); Z(f'~{x-s*.3:.1f},{y:.1f} {x+s*.3:.1f},{y:.1f} {x+s*.2:.1f},{y+s*.32:.1f} {x-s*.2:.1f},{y+s*.32:.1f}', 1.3, 1.8)
        y += s * .56; k += 1
def imp(x, y, s, m, g):
    """The band's skull under a peaked cowl, in thread."""
    f = lambda q: '~' + ' '.join((lambda a, b: f'{x+float(a)*s:.1f},{y+float(b.rstrip("!"))*s:.1f}' + '!' * b.endswith('!'))(*p.split(',')) for p in q.split())
    P(f('0,-11! 7,-9 12,-2 14,6! 9,3! 7,8! 3,4! 0,9! -3,4! -7,8! -9,3! -14,6! -12,-2 -7,-9'), D(m, .35), t=5, b=1); P(f('0,-10! 6,-8 10,-2 12,4! 8,1! 6,6! 3,2! 0,7! -3,2! -6,6! -8,1! -12,4! -10,-2 -6,-8'), m, t=6, b=2); [P(f(q), D(g, .3), t=7, b=.6) for q in ('1.5,-3! 6,-5 7,-1 3,.5!', '-1.5,-3! -6,-5 -7,-1 -3,.5!')]; I(f('-7,-6 0,-9 7,-6'), 1.2, D(m, 1.5)); [I(f(q), 1.8, m) for q in ('13,-10 16,-2 12,9 5,12', '-13,-10 -16,-2 -12,9 -5,12')]
with suit('cloth723', 'mage'):
    k, b, v, g, sk, sc = 'cloth:604a4e', 'cloth:644c4a', c_('7468c8'), c_('545464'), c_('948ce0'), c_('7468c8')
    with chest():
        X('torso', -4, 126, k, t=2, **WV); P('-30,56 30,56 44,126 -44,126', c_('8c8ca8'), t=3, b=1); [S(q, 5, .4, .4) for q in ('~-8,84 -10,96', '~6,84 8,96')]; P('~-10,-4! 10,-4! 0,20!', c_('d8d4e0'), t=3, b=1); scaly('~-18,98! 0,95 18,98! 38,128! -38,128!', sc, 98, 126, 26, 13); fr('~-18,98 0,95 18,98', 2, D(sc, 1.2))
        P2('~200,-4! 12,-4! 8,12 0,28! 0,72! 8,92 24,112 36,127! 200,127!', k, t=5, b=3, to='cloth:4a3438', way='v', span=(.35, 1), **WV); [S2(q, 9, .55, .5) for q in ('~4,66 30,56 60,34', '~10,80 40,72 74,58', '~20,98 50,90 88,86', '~34,116 60,108 92,108', '~120,40 124,80 118,118', '~200,70 176,56 160,30', '~196,100 160,96 124,104', '~196,116 160,114 130,120')]; shades('~30,24 62,22 64,42 34,46', '~150,16 186,16 182,62 160,60', '~44,96 70,92 74,104 50,106', k=1.28, soft=8); I2('98,46 98,120', 1.6, D(k, .5))
        fr2('~0,70 8,92 24,112 36,126', 3.6, v)
        for y, z in ((44, 1.0), (62, .85)): l2(f'~0,{y} {6*z:.1f},{y-7*z:.1f} {9*z:.1f},{y+1} {14*z:.1f},{y-6*z:.1f} {18*z:.1f},{y-1}', 3.2 * z, v); l2(f'~0,{y+5} {5*z:.1f},{y+1} {10*z:.1f},{y+8*z:.1f} {15*z:.1f},{y+5}', 2.4 * z, v)
        P2('~10,-4! 62,-4! 60,14 46,30 30,34! 16,50! 14,34 6,24!', g, t=8, b=3); [l2(q, 2.4, v) for q in ('~56,2 46,12 50,22 40,26 34,14 44,4', '~36,28 26,18 30,6 20,2', '~24,34 18,22 22,14', '~16,44 16,32 10,22')]; fr2('~61,-3 59,14 46,30 30,34 17,49', 2.8, v); l2('~0,40 5,28 14,20', 3, v)
        P2('~200,-4! 138,-4! 146,5 168,9 188,11 200,20!', g, t=8, b=3); [l2(q, 2.0, v) for q in ('~146,-1 156,5 168,0 180,7', '~198,14 190,6 178,8')]; fr2('~138,-2 146,5 168,9 188,11 200,19', 2.6, v)
    with collar(lean=.16, root=8): P2('~200,-10! 100,-14 50,-28! 24,-24! 6,0! 0,12! 200,12!', v, t=5, b=3); fr2('~198,-9 100,-13 50,-26 25,-22 7,1 1,10', 2.6, D(v, 1.35)); S2('~40,-8 100,-4 170,-2', 7, .4, .4)
    with gown(off=.02, flare=[(0, .004), (52, .012), (68, .016), (76, .026), (100, .022), (113, .014)]):
        X('gown', -4, 113, k, t=2, to='cloth:4a3438', way='v', **WV); [S(q, 9, .5, .5) for q in ('~10,10 34,18 62,8', '~8,60 36,54 64,62', '~-60,12 -36,20 -10,12', '~-60,62 -36,56 -10,64', '~4,68 30,64 60,70')]; Z('~24,4 50,4 50,20 26,20', 1.3, 6)
        X('gown', 29, 47, g, t=4); veined('gown', -73, 73, 31, 45, c_('a4a088'), v, 24); [fr(f'-73,{y} 73,{y}', 2.8, v) for y in (29, 47)]
        P('~-14,80! 0,78 20,72! 28,76! 37,70! 46,76! 54,72! 74,78! 74,113! -20,113! -34,100 -44,84! -30,92 -14,96!', sc, t=5, b=3)
        for i in range(5):
            for x in np.arange(-2 + (i % 2) * 6.5, 72, 13): I(f'~{x-6:.1f},{80+i*6.8:.1f} {x-3.5:.1f},{84+i*6.8:.1f} {x:.1f},{85.5+i*6.8:.1f} {x+3.5:.1f},{84+i*6.8:.1f} {x+6:.1f},{80+i*6.8:.1f}', 1.8, D(sc, .6)); Z(f'~{x-4:.1f},{79+i*6.8:.1f} {x+4:.1f},{79+i*6.8:.1f} {x+3:.1f},{83+i*6.8:.1f} {x-3:.1f},{83+i*6.8:.1f}', 1.35, 1.5)
        fr('~-14,80 0,78 20,72 28,76 37,70 46,76 54,72 74,78', 2.4, v); [fr(q, 2.6, v) for q in ('~-73,78 -58,88 -46,80 -36,98 -20,110', '~-73,98 -58,104 -40,102')]; fr('-73,111 73,111', 3.6, v)
    with belt(off=0.058):
        LB = 'cloth:7c7494'; P('~-203,107! 203,107! 203,134! 60,134 0,143! -60,134 -203,134!', LB, t=5, b=4, **WV); [S(q, 7, .6, .55) for q in ('~-200,115 -100,119 -40,114', '~200,115 100,119 40,114', '~-200,127 -90,129 -40,125', '~200,127 90,129 40,125')]; [fr(q, 2.2, c_('5c50a4')) for q in ('-200,108.5 200,108.5', '~-200,133 -60,133 0,141 60,133 200,133')]
        for s in (1, -1): P(f'~{s*200-10*s},118! {s*200},130! {s*200},118!' if s > 0 else '~-200,118! -200,130! -190,118!', c_('9c94c0'), t=6, b=1)
        P('~-50,107! 50,107! 40,128 20,140 0,144! -20,140 -40,128', c_('34304c'), t=6, b=3)
        for x, rx, ry in ((36, 11, 12), (-36, 11, 12), (0, 21, 17)): O(x, 121, rx, c_('8c80c4'), ry=ry); O(x, 121, rx - 4.4, 'black:100c1c', ry=ry - 4.4); I(G.circle(x, 121, rx - 1.6, ry - 1.6), 1.3, c_('ccc4f4'), closed=True)
        P('~-10,114! -4,111 4,111 10,114! 11,121 9,128! 3,131 -3,131 -9,128! -11,121', 'glow:98b858', t=16, b=2); P('~-5,114! 5,114! 4,120! -4,120!', 'glow:f0ffc0', t=17, b=1); P('~-5,123! 5,123! 4,128! -4,128!', 'glow:dcf490', t=17, b=1); I('-10,121.5 10,121.5', 2.2, 'black:24301c')
    with robe(wide=.080, fold=.028, rise=.3):
        X('skirt', -4, 134, 'cloth:4a3434', t=2, **WV); hang([s * x for x in (92, 104, 118, 132, 148, 164, 180, 194) for s in (1, -1)], 74, 126, 7, .4, .5, 1.35); [l2(q, 2.6, v) for q in ('~70,104 84,120 100,131', '~66,110 78,124 92,132')]; fr('-200,130.4 200,130.4', 5, v)
        P('~-34,-4! 34,-4! 60,26 72,62 70,98! 52,122 22,133 0,135 -22,133 -52,122 -70,98! -72,62 -60,26', b, t=5, b=3, **WV); hang((-58, -44, -30, -16, -4, 10, 24, 38, 52), 8, 100, 8, .35, .5, 1.3)
        scaly('~-70,98! -44,106 0,109 44,106 70,98! 52,121 22,132 0,134 -22,132 -52,121', sc, 103, 128, 60, 15); fr('~-70,98 -44,105.6 0,108 44,105.6 70,98', 2, D(sc, .8)); fr('~-70,99 -52,121 -22,132 0,134 22,132 52,121 70,99', 3.6, v)
        P2('~34,-4! 58,26 74,60 200,64! 200,-4!', 'cloth:4a3438', t=7, b=3, **WV); [S2(q, 9, .5, .5) for q in ('~62,8 90,26 120,28', '~100,4 130,20 170,18', '~120,42 160,36 200,42')]
        P2('~36,-4! 44,4 64,24 82,46! 112,42 200,46! 200,73! 118,74! 92,66 66,36 46,12 34,-4!', g, t=8, b=2); [veined('skirt', a if s > 0 else -b_, b_ if s > 0 else -a, 48, 70, g, v, 24) for s in (1, -1) for a, b_ in ((82, 116),)]; [imp(s * x, 59, 1.0, sk, g) for x in (134, 167) for s in (1, -1)]; [imp(s * 200, 59, 1.0, sk, g) for s in (1, -1)]
        [l2(q, 1.7, v) for q in ('~48,8 58,20 60,26', '~60,22 72,34 74,42', '~76,40 84,54 92,60')]; fr2('~36,-4 45,4 65,24 83,46 112,42.6 200,46', 3, v); fr2('~34,-2 46,13 66,37 92,67 118,74 200,73.4', 3.4, v); fr2('~86,64 88,82 78,102 62,118', 3.6, v)
    palms(lit_(HIS[6]))
    with bb('leather:4a3848', 'leather:4a3848', 80, [(78, 0.004), (100, 0), (150, 0)]): aband(-7, 1, 'leather:a85c3c')
