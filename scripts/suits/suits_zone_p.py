# The famous friends in the first dungeons and Blackrock Depths (scripts/zone-people/p.json), sheets 865 to 874, each after WoW's own model turned right round.
from contextlib import contextmanager
from bosshide import *
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat
G.STUFF['linen'] = (0xe0dcd4, 'flesh')   # (fine cloth, and skin: smooth, no grain)
SV, WHT = 'steel:b4b6be', 'steel:e8e8ec'
_S = S
def S(path, w=6, dark=0.45, light=0.3, soft=1.4, **k): _S(path, w, dark * 0.75, light * 0.5, soft, **k)   # (softer than a plate's)
S2 = lambda *a, **k: tw(S, *a, **k)
def nape(x, y): return 0.035 * np.clip((np.abs(x) - 90) / 45, 0, 1) * np.clip((52 - y) / 28, 0, 1)   # (out over a Dwarf's own collar behind)
_YB, _H = [50, 62, 90, 112, 130, 157], [36, 30, 15, 8, 3, 0]   # (how far above his toe each height of a boot comes, from in front)
def _front(x): return np.clip((38 - np.abs(np.asarray(x, float))) / 16, 0, 1)
def _cos(x): return np.cos(np.pi * np.minimum(np.abs(np.asarray(x, float)), 22) / 66)
def _down(x, y): return (1 - _front(x)) * y + _front(x) * (157 - np.interp(y, _YB, _H) / _cos(x))
@contextmanager
def dwarfboots(flare):
    """Boots for legs as short as a Dwarf's: his hem hides far more of them before than behind, so all that's painted is drawn down towards the front of the foot, the flare of the top with it."""
    ys, vs = zip(*flare)
    def out(x, y): w = _front(x); return np.interp(np.interp((157 - np.asarray(y)) * _cos(x), _H[::-1], _YB[::-1]) * w + np.asarray(y) * (1 - w), ys, vs)
    with boots(bulge=out) as p:
        yield p
        for q in p.arm.parts:
            for k in ('o', 'L'):
                if not q.get(k): continue
                v = [w[1] for w in q[k]]
                if min(v) >= 105 and max(v) < 150: continue
                L = list(q[k]) + ([q[k][0]] if k == 'o' else []); N = []
                for a, b in zip(L, L[1:]): n = max(1, int(abs(b[0] - a[0]) / 3)); N += [tuple(a[j] + (b[j] - a[j]) * i / n for j in range(2)) for i in range(n)]
                if k == 'L': N.append(tuple(L[-1][:2]))
                q[k] = [(x, float(_down(x, y))) for x, y in N]
HEEL = lambda m: P('-72,117 -51.5,117 -51.5,150 -72,150', D(m, 0.62), t=3, b=0.5)   # (a sleeve's back shares this corner of the sheet)
def wr(w, y0, y1, n, seed, d=0.32, l=0.34, s=8):
    """The creases of cloth pulled round a limb."""
    g = np.random.default_rng(seed); a, b = -W[w], W[w]
    for i in range(n): L = g.uniform(26, 52); x, y, u, v = g.uniform(a, b - L), y0 + (y1 - y0) * (i + g.uniform(0.1, 0.9)) / n, g.uniform(-5, 5), g.uniform(-4, 4); S(f'~{x:.0f},{y:.0f} {x+L/2:.0f},{y+u:.0f} {x+L:.0f},{y+v:.0f}', s, d, l)
def hb(m, seam=True, fly=True):
    """Breeches from the belt to the fork: creases, a fly, a seam down each side."""
    X('torso', 114, 178, m, t=1.5); [S2(q, 9, 0.8, 1.1) for q in ('~4,152 24,142 50,138', '~6,160 30,154 62,156', '~4,168 26,168 52,174', '~60,146 84,142 104,148', '~150,150 172,158 196,152', '~120,164 150,170 180,166')]; S('0,126 0,176', 6, 0.8, 0.6)
    if fly: I2('~3,128 5,142 1,150', 1.4, D(m, 0.55))
    I2('196,130 198,176', 1.6, D(m, 0.5)); (I2('96,120 100,178', 1.8, D(m, 0.42)), I2('99,120 103,178', 1.2, D(m, 1.35))) if seam else None
def lb(m, seed, y1=88, seam=True, y0=-4):
    X('leg', y0, y1, m, t=1.5); wr('leg', y0 + 10, y1 - 4, max(4, int((y1 - y0) / 8)), seed); Z('~-18,18 16,18 18,50 -14,50', 1.18, 9)
    if seam: [(I(f'{x},{y0} {x},{y1}', 1.8, D(m, 0.42)), I(f'{x+2.6},{y0} {x+2.6},{y1}', 1.2, D(m, 1.35))) for x in (31, -33)]
def creases(m=None):
    [S(q, 7, 0.4, 0.4) for q in ('~-40,116 0,110 40,116', '~-34,126 0,121 34,126', '~-66,112 -52,118', '~66,112 52,118')]; Z('~-22,124 0,118 22,124 16,144 -16,144', 1.35, 6)
    if m: I('~-46,150 0,146 46,150', 2, D(m, 0.45))
def x_(x, y, w, h, m, r=2.2): [(I(f'{x-w},{y-h} {x+w},{y+h}', r + k, c), I(f'{x+w},{y-h} {x-w},{y+h}', r + k, c)) for c, k in ((D(m, 0.3), 1.4), (m, 0))]
def zag(x, y0, y1, w, m, n, r=2.2): q = ' '.join(f'{x+(w if i%2 else -w)},{y0+(y1-y0)*i/n:.1f}' for i in range(n + 1)); I(q, r + 1.6, D(m, 0.3)); I(q, r, m)
def stud(x, y, r=3.2, m=SV): O(x, y, r, m); O(x - r * 0.25, y - r * 0.35, r * 0.38, D(m, 1.5))
def fingerless(m, end=136, seed=1, off=0.014, lines=True):
    """A glove cut off at the knuckles, a dark hem to each finger, tendons down its back."""
    with gloves(off=off):
        X('hand', 101, end, m, t=2.5); I(f'-73,{end-1.4} 73,{end-1.4}', 2, D(m, 0.4)); I(f'-73,{end-4} 73,{end-4}', 1, D(m, 1.45)); Z('~14,108 60,108 58,128 16,128', 1.3, 7); [S(q, 6, 0.42, 0.45) for q in ('~-60,110 -36,116 -10,110', '~4,112 34,117 68,111', '~-50,124 -30,120 -8,126')]
        if lines: [S(f'~{x},116 {x+1},{end}', 5, 0.42, 0.5) for x in (-46, -20, 13, 37, 60)]; [S(f'~{x-7},{end-6} {x},{end-11} {x+7},{end-6}', 4, 0.35, 0.4) for x in (2, 25, 48)]
def frames(x0, x1, y0, y1, m, r=3, tongue=None):
    """An open square buckle."""
    q = f'{x0},{y0} {x1},{y0} {x1},{y1} {x0},{y1}'; I(q, r + 2, 'black:100c0a', closed=True); I(q, r, m, closed=True); I(q, r * 0.3, D(m, 1.5), closed=True); ym = (y0 + y1) / 2; l1(f'{x0-2},{ym} {(x0*0.4+x1*0.6)},{ym}', r * 0.62, m) if tongue is None else None
def furband(w, y0, y1, m, seed, t=7):
    """A cuff of fur, its foot uneven."""
    X(w, y0, y1, m, t=t, b=5, pat=('fur', 7)); zig(y1 - 1, 5, m, int(W[w] / 4), -W[w], W[w], 5, seed, t=t - 1, pat=('fur', 6)); [I(f'~{x},{y0+1} {x+2.5},{(y0+y1)/2} {x+1},{y1+1}', 1.2, D(m, (0.5, 1.5)[i % 2])) for i, x in enumerate(np.arange(-W[w] + 3, W[w], 5.5))]
def lit_(h, k=0.82):
    """A skin of WoW's as groom.ts paints it, so what's bare on the sheet is the hands' own colour."""
    c = [h >> 16, (h >> 8) & 255, h & 255]; m = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]; return 'linen:%02x%02x%02x' % tuple(round(m + (v - m) * k) for v in c)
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
def palms(sk):
    """A robe's wearer's bare wrists: skin over the cuffs of the figure's own."""
    with gloves(off=0.010, flare=[(94, 0.0), (108, 0.006), (118, 0.016), (124, 0.012), (134, 0.0), (170, 0)]): X('hand', 107, 134, sk, t=0.5, b=0.5); [S(q, 7, 0.2, 0.12) for q in ('~10,122 36,125 62,121', '~-60,120 -34,124 -8,121')]
def ak(d):
    """A ring round the ankle, over the instep and down to the heel (the painting's rows tip with the foot)."""
    g = [(16, 124 + d * 0.42), (24, 106 + d * 0.8), (33, 95 + d * 1.05), (50, 89 + d * 0.55), (66, 88 + d * 0.45)]; return [(-x, y) for x, y in g[::-1]] + [(-8, 135 + d * 0.33), (0, 138 + d * 0.36), (8, 135 + d * 0.33)] + g
def aband(d0, d1, m, **k):
    q = ak(d0) + ak(d1)[::-1]; P('~' + ' '.join(f'{x},{y:.1f}' + '!' * (abs(x) > 60) for x, y in q), m, **{'t': 4, 'b': 2, **k})
def aline(d, w, m): I('~' + ' '.join(f'{x},{y:.1f}' for x, y in ak(d)), w, m)
def shoe_(m, sole=None):
    P('~' + ' '.join(f'{x},{y:.1f}' + '!' * (abs(x) > 60) for x, y in ak(0)) + ' 70,157! -70,157!', m, t=3, b=2); [S(q, 6, 0.3, 0.35) for q in ('~-34,137 0,140 34,137', '~-60,104 -46,100 -34,104', '~60,104 46,100 34,104', '~-46,130 -40,118 -30,112', '~46,130 40,118 30,112')]
    Z('~-18,137 18,137 20,147 -20,147', 1.35, 5); Z('~-72,128 -40,122 -40,150 -72,150', 0.7, 6); Z('~72,128 40,122 40,150 72,150', 0.7, 6); X('boot', 151, 157, sole or D(m, 0.6), t=4, b=1.5)
@contextmanager
def bb(m, shoe, top, fl, foot=101, band=None):
    """Boots: a shaft, the shoe under it, a band where they meet."""
    with boots(flare=fl) as p:
        X('boot', top, 138, m, t=2.5); shoe_(shoe); aband(-3, 4, band) if band else aline(0.5, 2.4, D(shoe, 0.4))
        yield p
def toe_(h, v):
    """A point on the front of the foot as it's seen (h -1 the inner side to 1, v 1 its top to -1 the ground), on the boot's paint: the toe's tip is a pole there."""
    a = math.atan2(h, v); q = math.hypot(h, v); return f'{a/math.pi*66:.1f},{152-q*13:.1f}'
def barefoot(sk, y=92):
    """A great bare foot: its bones, toes and nails."""
    X('boot', y, 157, sk, t=1.5, b=1); [S(q, 5, 0.35, 0.3) for q in ('~-22,106 -18,118 -20,130', '~-6,104 -4,116 -6,130', '~9,104 9,116 9,130', '~24,106 21,118 22,130')]; Z('~-30,98 0,94 30,98 34,124 -34,124', 1.15, 7)
    for h0, h1 in ((-0.95, -0.3), (-0.26, 0.08), (0.12, 0.42), (0.46, 0.68), (0.72, 0.92)): c = (h0 + h1) / 2; w = (h1 - h0) / 2 * 0.62; up = 0.12 + 0.16 * abs(c); P('~' + ' '.join(toe_(c + w * math.cos(q), up + (0.10 + w * 0.35) * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 9)[:-1]), 'bone:c0b47c', t=4, b=1.5)
    for h in (-0.28, 0.10, 0.44, 0.70): L = ' '.join(toe_(h, v) for v in (0.75, 0.5, 0.25, 0.02, -0.25, -0.5, -0.8)); I(L, 1.5, D(sk, 0.45))
    for s_ in (1, -1): Z(' '.join((f'{s_*66},{y}', f'{s_*56},{y}', f'{s_*56},150', f'{s_*66},150')), 0.85, 5)
import base64, zlib
# A Dwarf's leg is so short that his hem comes down on his instep: what shows of a boot from in front is the end of the foot, where the painting runs together. So a boot's
# parts are asked for here as they're seen: `seen` finds the place on the painting for a point so far across and so high (cm), from in front, the outside, the inside or behind.
_LEG = np.cumsum(np.frombuffer(zlib.decompress(base64.b85decode('c-m!^i*6h@3`I$bl4kbNxM+%|N&Z0p|35*~v`B!)K^*UnUSuiFI*%4U7ItT-dr48!LV8oun=k2)`}FQZdjEI&=UsYuo3^(}-X{Jtt$(FwAJX%W>BX1yvZU9LUWfGRm|p&ze)~23@_YK}Ra##s_d3a|w7pCZFVe^7>HS@LcT9hT^ahNrtC728(V|*W8$w4A1VsP@oDcvZH~@!({VUD@n2|DPHN*;3fU;5+6CYf<UPZ1doAwM+b_>#B0n-AeAWVHjZy)xD_{{=4VMD4&8E8|w3SPzZ;X?X|azVM0W)iEym{q8vnGB}B@>dtYeWY20MaZoRYJ`O-BW;Km#78uJcx1SExUgQGZcek)O6CHi7Mr^Zs5n$c^$4EOBQX-qC4`xWz*wS2P=*C&hu2-!5B<CtxJAqXGDC4t9a!+K5VKGrXbdf)tPT!DE4fJQttUzrA!^B>#aC+t4TbD=sKs3z+5y`-s1a+x%DaViM7yetzfRJ<^hM+#a8O#+E#g=l%{?KCeN-_Lv$=(}cr8)tqHQ&O(AAP7S*S;BX5pdjRlr2dMxb?9#TN+~V#b)s7w2ZFA~>rUjKrKauPsQADvQc$`T!9PjU<t}$Ids4krm8B?7s?T#SQ2JI6%B2=CL!RL!TCNAHuNUQL_Zms1Qvbta&)PIC?1_gi##W>JJdDk5-3T*PB8CEdUvzjCEJbK=ww=9Yw=JoC>RYg@K6=XpBhHXnKKqfC28KetV)c<7Y5DMJn9her4$62-aQyKX3JiucI{e^wnif!I_mk(VeGR_&={3`VD=`>SnYb1GDI!+FV9^E?$l1=YkJ@$m+>!&+VoxY|I6;)B7EE(!dTIlQ4JY!fs=-1GU*9<(|0}ZjHM>P1FgDS+~!ltz(3KR5^j30E{!<IPH+0oSe9x!glr#&)lawxW8+k?#jcnay_?t5;-Y+2ikZZQhGwuH06E-JR_dQNM}bUgAF`0oSYt6j@%Ev9>V1iKCkY6g^z2$U+d?!To1J#T0b;7G(C1WHavAacRF=<Ryvy<&`<`ypkJI{coKLC6eETJA!zgxd=I{QpP8@DJraB&d8BrAEpu(YwooNh4FzJsSSS`38^`V!@r&|e`mlIhyjz$fhrrSE;&`F?PArr|V_(@-N5$Fw26<eSy|`8lE`5-NH{gwUbDX^|mQ>`vcv-yZ!-}+`vr;0)fYA&cE=UVtR1BR$Bd*4@uq&=One^&vrP?TWXFm>h@-yOQS$HgATzG9kyPQlPSdo=jo#AW)O>k}w9XK(N`e0nA6Z=7tc|UcT_s2Nmx1X}Xe#9px@h`aUsU8')), np.int8).reshape(20, 33, 3), 0).astype(np.int8) / 2.5
_LX, _LY = np.linspace(-66, 66, 33), np.linspace(0, 155, 40)[20:]
def _fine():
    x, y = np.meshgrid(np.linspace(-66, 66, 133), np.concatenate([np.arange(30, 79.4, 1.0), np.linspace(79.5, 155, 152)])); i, j = np.clip((x + 66) / 4.125, 0, 31.999), np.clip((y - _LY[0]) / (155 / 39), 0, 18.999); a, b = i.astype(int), j.astype(int); u, v = (i - a)[..., None], (j - b)[..., None]
    p = (_LEG[b, a] * (1 - u) + _LEG[b, a + 1] * u) * (1 - v) + (_LEG[b + 1, a] * (1 - u) + _LEG[b + 1, a + 1] * u) * v; p[..., 1] += np.maximum(_LY[0] - y, 0) * 0.31; return x, y, p
_FX, _FY, _FP = _fine()
WAYS = dict(front=(0, 1, 2, 1), out=(2, 1, 0, 1), inn=(2, 1, 0, -1), back=(0, 1, 2, -1))
def seen(way, a, h):
    c, _, d, s = WAYS[way]; q = np.hypot(_FP[..., c] - a, _FP[..., 1] - h); near = q < max(0.7, q.min() + 0.25); k = np.where(near, _FP[..., d] * s - q * 1.5, -99).argmax(); return _FX.flat[k], _FY.flat[k]
def look(way, path, n=4):
    """A path as it's seen ('across,height ...', cm, corners straight), on the painting."""
    q = [tuple(map(float, w.split(','))) for w in path.split()]; q = [(q[i][0] + (q[i + 1][0] - q[i][0]) * t / n, q[i][1] + (q[i + 1][1] - q[i][1]) * t / n) for i in range(len(q) - 1) for t in range(n)] + [q[-1]]; return ' '.join('%.1f,%.1f' % seen(way, *w) for w in q)
def lk(way, path, m, **k): P(look(way, path + ' ' + path.split()[0]), m, **{'t': 5, 'b': 1.5, **k})
def lkl(way, path, w, m): I(look(way, path), w + 1.6, D(m, 0.35)); I(look(way, path), w, m)
def lko(way, a, h, r, m, ry=None): ry = ry or r; q = lambda k: ' '.join(f'{a+r*k*math.cos(t):.2f},{h+ry*k*math.sin(t):.2f}' for t in np.linspace(0, 6.283, 11)[:-1]); lk(way, q(1.35), 'black:1c1412', t=5); lk(way, q(1), m, t=7); lk(way, ' '.join(f'{a-r*0.3+r*0.35*math.cos(t):.2f},{h+ry*0.35+ry*0.3*math.sin(t):.2f}' for t in np.linspace(0, 6.283, 7)[:-1]), D(m, 1.5), t=8, b=0.5)
def ringh(h):
    """The line right round a boot at one height (cm): in pieces, for over the instep it goes before the shin."""
    if h >= 17.2: L = [[(x, 79.5 - (h - 17.2) / 0.31) for x in np.linspace(-66, 66, 23)]]
    else: L = [[(s * x, _down_to(s * x, h)) for x in np.linspace(66, 24, 13)] for s in (-1, 1)]
    if h < 34: L.append([(x, _down_to(x, h)) for x in np.linspace(-22, 22, 12)])
    return L
def _down_to(x, h):
    i = min(132, max(0, int(round(x + 66)))); c, y = _FP[:, i, 1], _FY[:, i]; o = y > 79.4; c, y = c[o], y[o]; k = int(np.argmax(np.where(y > 108, c, -9))) if abs(x) < 23 else 0; c, y = np.minimum.accumulate(c[k:]), y[k:]; return float(np.interp(-h, -c, y))
def hband(h1, h0, m, **k):
    """A band round a boot, from one height down to another."""
    if h1 > 17.2:
        lo = max(h0, 17.2); a, b = (79.5 - (h - 17.2) / 0.31 for h in (h1, lo)); X('boot', a, b, m, **k); h1_ = 17.2
    else: h1_ = h1
    if h0 < 17.2: [P(' '.join(f'{x:.1f},{y:.1f}' for x, y in [(s * x, _down_to(s * x, h1_)) for x in np.linspace(67, 23, 14)] + [(s * x, _down_to(s * x, h0)) for x in np.linspace(23, 67, 14)]), m, **k) for s in (-1, 1)]
    P(' '.join(f'{x:.1f},{y:.1f}' for x, y in [(x, _down_to(x, min(h1, 33))) for x in np.linspace(-23, 23, 13)] + [(x, _down_to(x, h0)) for x in np.linspace(23, -23, 13)]), m, **k)
def hline(h, w, m): [I(' '.join(f'{x:.1f},{y:.1f}' for x, y in q), w, m) for q in ringh(h)]
def boot_(top, fl):
    """A Dwarf's boot: a tube flaring out at its top. fl: (height, how much further out), from the top down."""
    hs, vs = zip(*sorted(fl))
    def out(x, y): return np.interp(_high(x, y), hs, vs)
    return boots(bulge=out, flare=[(30, 0), (155, 0)])
def _high(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); i, j = np.clip((x + 66) / 4.125, 0, 31.999), np.clip((y - _LY[0]) / (155 / 39), 0, 18.999); a, b = i.astype(int), j.astype(int); u, v = i - a, j - b; H = _LEG[..., 1]
    return (H[b, a] * (1 - u) + H[b, a + 1] * u) * (1 - v) + (H[b + 1, a] * (1 - u) + H[b + 1, a + 1] * u) * v + np.maximum(_LY[0] - y, 0) * 0.31

# ── What the ten share ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
DW = [0xb67d5a, 0xd3955e, 0xddaa88, 0xab5c34, 0x975b3c, 0x7a4f3a, 0xc1a27e, 0x9c8d7a, 0x927969]
S_ = S
def S(path, w=6, dark=0.45, light=0.3, soft=1.8, **k): S_(path, w, dark * 0.62, light * 0.42, soft, **k)   # (worn cloth and skin, not plate)
S2 = lambda *a, **k: tw(S, *a, **k)
HDO = dict(slot='head', on='head', both=False)
def chestbare(sk, y1=126, hair=None):
    """A Dwarf's bare trunk: great breast, a round belly, shoulder blades and spine."""
    X('torso', -4, y1, sk, t=1, b=0.5)
    [S2(q, w, d, l) for q, w, d, l in (('~4,12 28,7 60,10', 8, 0.4, 0.4), ('~3,58 24,66 52,64 78,50', 11, 0.62, 0.35), ('~78,50 86,36 84,18', 9, 0.4, 0.25), ('~30,78 36,96 26,116', 9, 0.32, 0.25), ('~54,74 66,80 84,78', 7, 0.35, 0.3), ('~58,88 70,94 88,92', 7, 0.35, 0.3), ('~3,80 14,83 26,79', 6, 0.32, 0.3), ('~3,96 14,99 26,95', 6, 0.32, 0.3), ('~186,18 168,38 146,56 118,56', 11, 0.5, 0.4), ('~190,68 176,90 184,120', 9, 0.4, 0.35), ('~150,70 158,92 168,116', 8, 0.32, 0.3), ('~120,72 134,84 150,84', 7, 0.3, 0.25))]
    S('~0,16 0,62', 8, 0.5, 0.2); S('~0,68 0,112', 6, 0.42, 0.2); S('~200,2 200,122', 9, 0.6, 0.25); [Z2(q, k, s) for q, k, s in (('~12,22 52,16 72,34 44,56 12,50', 1.2, 9), ('~10,72 40,70 42,108 10,112', 1.12, 9), ('~136,12 180,12 170,40 136,50', 1.18, 9), ('~96,10 112,10 112,120 92,120', 0.72, 9), ('~172,70 192,74 192,112 178,112', 1.14, 8))]
    [(O2(52, 50, 3.4, D(sk, 0.72)), O2(51.6, 49.4, 1.3, D(sk, 0.55)))]; O(0, 110, 1.8, D(sk, 0.4))
    if hair:
        g = np.random.default_rng(4)
        for _ in range(60): x, y = g.uniform(168, 232), g.uniform(92, 124); x = x if x < 200 else x - 400; I(f'{x:.0f},{y:.0f} {x+(1.5 if x>0 else -1.5):.0f},{y-6:.0f}', 0.8, D(sk, 0.62))
def viking():
    """The three Vikings' helm: ivory hide wound about iron, a rolled brow with two brass-lined folds, cheek plates to the moustache, a pale lip at the nape, and tall grey horns out of cream sockets."""
    W_, CR, DK = 'linen:c6cbce', 'linen:e8dcb8', 'linen:6c6a64'
    with helm(off=0.04, bulge=lambda x, y: 0.012 * np.exp(-((y - 24) / 34) ** 2) + 0.10 * np.exp(-((y - 168) / 62) ** 2 - ((np.abs(x) - 294) / 105) ** 2) + 0.03 * np.clip((y - 188) / 50, 0, 1) * np.clip((np.abs(x) - 100) / 60, 0, 1), thick=0.022):
        X('head', -4, 118, W_, t=2, b=2); P2('~304,60! 50,60! 50,120! 74,124 84,136! 82,154 62,166 46,180! 52,206 80,218! 110,212 134,222! 190,230 304,232!', W_, t=2.4, b=2.5)
        # the wound hide: long creases, each with a lit lip
        for q, w in (('~20,60 90,66 150,54 230,62 300,56', 8), ('~40,86 110,92 170,80 240,90 300,84', 9), ('~100,120 150,112 210,124 300,116', 8), ('~96,150 150,146 220,156 300,150', 9), ('~104,176 160,170 230,182 300,176', 8), ('~88,196 150,196 220,204 300,200', 7)): S2(q, w * 0.75, 0.32, 0.45); I2(q, 0.9, D(W_, 0.6))
        [I2(q, 1.0, D(W_, 0.55)) for q in ('~110,132 150,128 190,134', '~120,164 170,160 214,168', '~170,98 220,104 270,98', '~130,186 180,188 240,192', '~70,178 84,184 98,180', '~76,196 90,200 104,196', '~200,140 250,136 290,142', '~180,72 240,78 296,70', '~150,102 230,106 296,100', '~210,166 250,168 296,164', '~160,212 220,216 290,212', '~96,74 140,70 176,74')]; [S2(q, 6, 0.5, 0.3) for q in ('~96,128 106,150 100,180', '~128,196 134,210 132,220')]
        Z2('~20,30 110,34 110,56 20,54', 1.14, 10); Z2('~120,170 300,170 300,222 120,214', 0.8, 9)
        # the crown's cap, tan, to a point before and behind
        P2('~0,-4! 304,-4! 304,58! 236,34 150,46! 80,32 50,40 0,76!', 'linen:a09880', t=4.5, b=2.5); I2('~0,76 50,40 80,32 150,46 236,34 300,58', 2.6, 'linen:5c5040'); I2('~0,80 50,44 80,36 150,50 236,38 300,62', 1.4, 'linen:f4f2ea')
        # the rolled brow
        P2('~0,90! 44,88 92,96! 102,108 98,126! 60,119 0,121!', W_, t=8, b=5); [(I2(q, 3, D(CR, 0.3)), I2(q, 1.3, D(CR, 1.0))) for q in ('~0,97 44,95 88,103', '~0,112 44,110 90,118')]; S2('~0,105 44,103 92,111', 5, 0.4, 0.5); O2(95, 102, 3.4, 'gold:b09c68')
        # the face's edge
        q = '~50,119 74,124 84,136 82,154 62,166 46,180 52,206 80,218'; I2(q, 3.4, D(W_, 0.4)); I2('~52,117 76,121 88,135 86,156 65,169 50,181', 1.8, 'linen:fbfaf4')
        # the pale lip along the foot
        P2('~62,204! 86,214! 110,208 134,218! 190,226 304,228! 304,238! 190,236 134,230! 110,220 84,226! 58,214!', CR, t=7, b=3); I2('~62,206 86,215 110,209 134,219 190,227 300,229', 1.8, D(CR, 0.4)); [S2(q, 5, 0.4, 0.3) for q in ('~150,224 152,234 151,238', '~220,228 222,236 221,238')]
        P2('~104,102! 128,96! 134,116 126,128! 110,128 102,116', CR, t=6, b=3); I2('~106,126 116,134 126,126', 2, 'copper:c86c40')
    for s in (1, -1):
        h = HDO
        horn(f'{s*0.36},1.75,-0.01 {s*0.45},1.775,-0.015 {s*0.515},1.81,-0.02', [0.125, 0.12, 0.095], 'bone:f4e8c4', sides=10, rings=4, **h)
        horn(f'{s*0.48},1.79,-0.02 {s*0.56},1.86,-0.03 {s*0.585},2.00,-0.04 {s*0.54},2.18,-0.05 {s*0.47},2.36,-0.06', [0.082, 0.082, 0.070, 0.047, 0.020], 'steel:8c929c', sides=10, rings=12, **h)
        horn(f'{s*0.477},2.34,-0.0594 {s*0.44},2.43,-0.064', [0.0225, 0.003], 'bone:4c4844', sides=8, rings=4, **h)
        horn(f'{s*0.40},1.71,0.02 {s*0.415},1.66,0.025', [0.016, 0.004], 'copper:c86c40', sides=5, **h)
def barearms(sk, over=None, hairy=True):
    """Great bare arms to the wrist, and what's worn on them."""
    with gown(off=0.012, thick=0.004, flare=[(-4, 0.004), (20, 0.006), (100, 0.006), (114, 0.010), (118, 0.002)]):
        X('gown', -4, 118, sk, t=0.5, b=0.5); [S(q, w, d, l) for q, w, d, l in (('~6,24 20,38 37,43 54,38 70,24', 11, 1.0, 0.5), ('~-28,16 -18,34 -22,52', 9, 0.7, 0.4), ('~16,42 22,54 36,60', 8, 0.6, 0.4), ('~-48,60 -24,56 -4,61', 7, 0.7, 0.4), ('~22,62 44,58 66,63', 6, 0.6, 0.4), ('~22,68 32,86 28,108', 8, 0.65, 0.4), ('~50,68 56,84 48,106', 8, 0.6, 0.4), ('~-20,66 -14,84 -18,106', 8, 0.65, 0.4), ('~-62,22 -56,40 -62,54', 8, 0.7, 0.4))]; [Z(q, 1.2, 7) for q in ('~14,6 40,0 62,6 58,28 38,34 18,28', '~-14,24 4,22 8,46 -8,52', '~32,66 46,66 46,92 34,94', '~-6,68 10,68 8,92 -4,94')]
        if hairy:
            g = np.random.default_rng(5)
            for _ in range(70): x, y = g.uniform(2, 70), g.uniform(68, 110); I(f'{x:.0f},{y:.0f} {x-2.6:.0f},{y+4.6:.0f}', 0.6, D(sk, 0.74))
        if over: over()
def crossed(y0, y1, m):
    """A cloth band about a bare upper arm, its ends crossed at the outside."""
    P(f'~-73,{y0}! -30,{y0+2} 4,{y0} 37,{y0-1} 73,{y0}! 73,{y1}! 37,{y1+1} 4,{y1} -30,{y1+2} -73,{y1}!', m, t=6, b=3); [S(f'~{a},{(y0+y1)/2+d} {a+22},{(y0+y1)/2+3+d} {a+42},{(y0+y1)/2+d}', 5, 0.9, 1.0) for a in (-72, -34, 2, 32) for d in (-3, 2)]; [I(f'~-73,{y} -30,{y+2} 4,{y} 37,{y+1} 73,{y}', 1.8, D(m, 0.4)) for y in (y0 + 0.4, y1 - 0.6)]
    [l1(q, 2.2, D(m, 1.6), 1.6) for q in (f'~18,{y0+2} 37,{(y0+y1)/2} 58,{y1-2}', f'~18,{y1-2} 37,{(y0+y1)/2} 58,{y0+2}')]
def seamside(m): [(I(f'{x},-4 {x},90', 2.4, D(m, 0.36)), [I(f'{x-3},{y} {x+3},{y+2}', 1.2, D(m, 0.42)) for y in range(0, 90, 6)], I(f'{x+3},-4 {x+3},90', 1.1, D(m, 1.35))) for x in (40,)]
TR = [(60, 0.04), (76, 0.038), (90, 0.014), (100, 0.004), (150, 0)]

# ── The Lost Vikings: Baelog the Fierce, Erik the Swift, Olaf the Stout ──────────────────────────────────────────────────────────────
with suit('leather865', 'rogue'):   # Baelog: a brown leather jerkin strapped and laced in gold, tan on its shoulders, a green shirt with gold at the cuff, green breeches, studded brown boots
    viking(); LE, TA, GR = 'leather:80451e', 'leather:b8904c', 'cloth:35a855'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, LE, t=2.5); scr(-196, 6, 196, 120, LE, 60, 4, 6); [Z2(q, 1.3, 9) for q in ('~16,24 60,22 70,48 20,52', '~150,26 190,26 186,60 150,56', '~14,100 60,100 60,116 14,116')]; [S2(q, 10, 0.5, 0.5) for q in ('~10,58 44,66 88,56', '~196,30 182,48 176,66', '~188,20 178,34 160,46', '~120,60 150,66 190,60')]; Z2('~92,30 110,30 110,120 92,120', 0.7, 9)
        # two seams right round, sewn pale, the strip between them raised; a skirt below
        for y in (72, 94):
            q = f'~-200,{y} -150,{y+3} -100,{y-1} -50,{y+3} 0,{y+5} 50,{y+3} 100,{y-1} 150,{y+3} 200,{y}'; I(q, 4, D(LE, 0.34)); I(q.replace(f'{y}', f'{y}'), 1.2, D(LE, 1.6)); stitch(' '.join((p.split(',')[0] + ',' + str(float(p.split(',')[1]) - 4)) for p in q.split()), 'leather:e0a878', 6, 1.6)
        [S(f'~{x},104 {x+30},108 {x+60},104', 7, 0.45, 0.5) for x in range(-190, 180, 64)]
        # laces before: crosses of gold cord
        P('~-5,48! 5,48! 5,126! -5,126!', D(LE, 0.5), t=2, b=1); [(l1(f'-9,{y-5} 9,{y+5}', 2.4, 'gold:c89c3c'), l1(f'9,{y-5} -9,{y+5}', 2.4, 'gold:c89c3c'), O2(10, y - 5, 2, D(LE, 0.3)), O2(10, y + 5, 2, D(LE, 0.3))) for y in (58, 82, 105, 118)]
        # straps and steel buckles, a pair before and a pair behind
        for x, s in ((62, 1), (-62, -1), (144, 1), (-144, -1)):
            P(f'~{x-s*3-7},56! {x-s*3+7},56! {x+s*4+7},80! {x+s*4-7},80!', D(LE, 1.45), t=6, b=2.5); stud(x - s * 1, 61, 3); q = f'{x-9+s*6},80 {x+10+s*6},78 {x+12+s*4},92 {x-8+s*3},94'; I(q, 5, 'black:140c08', closed=True); I(q, 3.2, SV, closed=True); I(q, 1.1, WHT, closed=True); l1(f'{x+s*4},76 {x+s*6},90', 2, SV)
        [stud(x, y, 3.6) for x in (199,) for y in (72, 95)]; [stud(-199, y, 3.6) for y in (72, 95)]; S('200,24 200,70', 8, 0.65, 0.5)
        # the tan yoke: a collar, a tab over each shoulder, square behind
        P('~-16,-4! 16,-4! 5,12 0,20! -5,12', 'cloth:8cc070', t=3, b=1); P2('~13,-4! 60,-4! 100,-4! 100,34! 84,38 66,28 34,26! 10,24! 2,22! 8,10', TA, t=6, b=3.5); I2('~100,34 84,38 66,28 34,26 10,24', 2.2, D(TA, 0.4)); P2('~200,-4! 100,-4! 100,36! 116,48! 140,40! 156,22 200,18!', TA, t=6, b=3.5); I2('~100,36 116,48 140,40 156,22 200,18', 2.4, D(TA, 0.38)); P2('200,-4 170,-4 200,8', 'cloth:8cc070', t=7, b=1); [S2(q, 7, 0.45, 0.45) for q in ('~22,2 50,10 92,8', '~110,6 140,12 194,6', '~112,20 124,32 122,42')]; [stud(s * x, y, 2.8) for s in (1, -1) for x, y in ((26, 16), (42, 17))]; Z2('~116,10 150,10 146,24 118,30', 1.25, 6)
    co(TA, D(TA, 1.4))
    with gown(off=0.018, thick=0.012, flare=[(-4, 0.006), (12, 0.03), (32, 0.022), (45, 0.010), (60, 0.034), (80, 0.038), (96, 0.022), (101, 0.010), (112, 0.022)]):
        X('gown', -4, 112, GR, t=2); [S(f'~{x},{a} {x+3},{(a+b)/2} {x+(i%3-1)*4},{b}', 8, 0.42, 0.42) for i, x in enumerate(range(-66, 73, 13)) for a, b in ((4, 24), (54, 72), (76, 97))]; wr('gown', 22, 50, 7, 3, 0.45, 0.4); wr('gown', 56, 84, 6, 5, 0.38, 0.4); [Z(q, 1.12, 9) for q in ('~10,2 60,2 58,20 14,20', '~10,60 60,60 58,86 14,86', '~-60,62 -20,62 -20,86 -60,86')]; Z('~-73,40 73,40 73,50 -73,50', 0.75, 6)
        for y in (99, 104): I(f'~-73,{y} 0,{y+1} 73,{y}', 3.6, D(GR, 0.35)); I(f'~-73,{y} 0,{y+1} 73,{y}', 1.8, 'gold:c89c44')
        X('gown', 107, 112, D(GR, 0.9), t=4, b=2)
    BK = 'leather:343230'
    def blackbelt(plates_=True):
        with belt(off=0.034):
            X('belt', 104, 138, BK, t=4, b=3); [I(f'-200,{y} 200,{y}', w, c) for y, w, c in ((105.4, 2, D(BK, 2.2)), (110, 1.4, D(BK, 0.5)), (131, 1.4, D(BK, 0.5)), (136.8, 1.8, D(BK, 0.4)))]; [S2(q, 6, 0.4, 0.9) for q in ('~30,118 60,122 90,117', '~100,124 140,127 190,121', '~120,113 150,116 180,112')]
            if plates_:
                [(O2(x, 121, 2.4, 'black:0c0a0a'), I2(f'~{x-2},124 {x},125 {x+2},124', 1.1, D(BK, 2.4))) for x in (36, 74, 86, 98, 128, 142, 156, 170)]; [(P2(f'{x-8},102 {x+8},102 {x+8},140 {x-8},140', 'steel:b0b4be', t=7, b=3), I2(f'{x-5},104 {x-5},138', 1.4, WHT), I2(f'{x+6.6},104 {x+6.6},138', 1.6, 'steel:585c68')) for x in (56, 184)]
                P('-25,103 25,103 25,140 -25,140', 'steel:b8bcc4', t=8, b=3.5); P('-17,110 17,110 17,133 -17,133', 'black:14110f', t=8.4, b=1); O(0, 121, 10.5, 'steel:c4c8d0', ry=12); O(-2, 118, 4, WHT, ry=5); S('~-6,126 0,129 6,126', 4, 0.6, 0.2); I('-23,104.6 23,104.6', 1.6, WHT); scr(-24, 104, 24, 139, 'steel:c4c2b8', 10, 3, 5)
            else: P('-26,108 22,108 22,136 -26,136', 'steel:c4c8d0', t=8, b=3.5); P('-18,114 26,114 26,130 -18,130', BK, t=8.6, b=2); l1('-20,122 10,122', 3, 'steel:e0e4ea')
    blackbelt()
    TG = 'cloth:2f9c56'
    with hips(): hb(TG)
    with legs(): lb(TG, 21, 60, False); seamside(TG); Z('~-22,6 18,6 20,40 -16,40', 1.2, 9)
    B, TN = 'leather:6c361a', 'leather:9c6a30'
    with boot_(31, [(31, 0.036), (22, 0.034), (17, 0.01), (0, 0)]):
        X('boot', 44, 157, B, t=2.5); hband(31, 23, TN, t=5, b=3); hline(30, 2, D(TN, 1.4)); hline(23, 2.6, D(B, 0.35)); [hline(h, 1.2, D(B, k)) for h, k in ((19, 0.6), (9, 0.6), (18.3, 1.4))]; hband(16.5, 13, TN, t=5, b=3); [hline(h, 1.8, D(B, 0.4)) for h in (16.5, 13)]
        [lko('front', a, h, r, 'steel:c8ccd4', r * 0.72) for a, h, r in ((-4.6, 20, 1.5), (4.6, 20, 1.5), (-5, 14.8, 1.3), (5, 14.8, 1.3), (-6, 9.4, 1.2), (6, 9.4, 1.2))]
        [lko(w, a, h, r, 'steel:c8ccd4', r * 0.7) for w in ('out', 'inn') for a, h, r in ((3, 15, 1.3), (-9, 14.8, 1.3), (14, 8.4, 1.1))]; hline(2.4, 2.4, D(B, 0.4)); [S(look('front', q), 6, 0.6, 1.0) for q in ('-9,12 0,13 9,12', '-9,5 0,5.6 9,5')]

with suit('leather867', 'rogue'):   # Olaf: bare arms, a green waistcoat open on his great belly, green breeches, pale boots of hide and iron
    viking(); SK = lit_(DW[0]); VG = 'cloth:587624'
    with chest(off=0.004, bulge=nape):
        chestbare(SK); P2('~200,-4! 40,-4! 24,-4! 13,20 15,60 24,92 34,109! 70,112 120,109 200,111!', VG, t=5, b=4); q = '~24,-4 13,20 15,60 24,92 34,109'; I2(q, 3.4, D(VG, 0.35)); I2('~27,-3 17,20 19,60 28,90 37,106', 1.3, D(VG, 1.5)); q = '~34,109 70,112 120,109 200,111'; I2(q, 4, D('leather:5a4420', 0.8)); I2('~36,105 70,108 120,105 200,107', 1.4, D(VG, 0.45))
        [S2(q, 9, 0.34, 0.4) for q in ('~22,24 50,34 88,26', '~20,48 50,60 88,50', '~26,74 58,84 92,74', '~32,94 60,100 96,94', '~116,24 150,34 196,26', '~112,46 150,56 196,48', '~112,70 150,80 196,72', '~114,92 150,100 194,93')]; [Z2(q, 1.28, 9) for q in ('~24,6 66,6 68,42 26,46', '~126,14 188,14 184,60 130,56')]; P2('~46,64! 78,60! 80,80! 50,84!', D(VG, 1.12), t=6, b=3); stitch('48,66 51,82 78,78', D(VG, 0.4), 4, 1.1); stitch('-48,66 -51,82 -78,78', D(VG, 0.4), 4, 1.1); I2('~96,-4 88,24 92,56', 2.6, D(VG, 0.4)); I2('97,60 98,108', 1.8, D(VG, 0.45))
    barearms(SK)
    blackbelt(False); TG = 'cloth:259a50'
    with hips(): hb(TG)
    with legs(): lb(TG, 25, 60, False); seamside(TG); Z('~-22,6 18,6 20,40 -16,40', 1.2, 9)
    F_, GY = 'leather:a89a80', 'steel:b4b2a8'
    with boot_(31, [(31, 0.036), (22, 0.034), (17, 0.01), (0, 0)]):
        X('boot', 44, 157, F_, t=2.5); hband(31, 21.5, GY, t=5, b=3.5); hline(30, 2.4, D(GY, 1.4)); hline(21.5, 2.8, D(F_, 0.35)); S('~-66,62 0,65 66,62', 8, 0.7, 0.8)
        for w in ('out', 'inn'): [lkl(w, f'{a},{h1} {a},{h1-3} {a},{h1-6}', 1.5, D(F_, 0.5)) for a, h1 in ((3, 16),)]
        hband(14, 3, GY, t=4, b=3); [hline(h, 1.3, D(GY, 0.62)) for h in (14, 8)]   # (iron over the foot)
        hline(2.2, 2.2, D(F_, 0.45))

with suit('leather866', 'rogue'):   # Eric: a brick-red jerkin, a winged steel clasp on a crimson sash with its skirt standing out below, rose bands on bare arms, blue breeches, tall crimson boots
    viking(); SK = lit_(DW[3]); RD, RO, OL = 'cloth:8c3a1e', 'cloth:a8464e', 'leather:4c4c38'
    with chest(off=0.004, bulge=nape):
        chestbare(SK); P('~-200,-4! -40,-4! -22,10 0,16! 22,10 40,-4! 200,-4! 200,112! 100,109 0,113 -100,109 -200,112!', RD, t=5, b=3.5); L3('~40,-4 22,10 0,16', 3, D(RD, 0.6)); X('torso', 103, 112, OL, t=6.5, b=3); I('-200,103.6 200,103.6', 2, D(OL, 1.6)); I('-200,111 200,111', 2, D(OL, 0.4))
        [S2(q, 10, 0.36, 0.36) for q in ('~12,34 44,46 86,36', '~10,58 46,70 90,58', '~16,82 50,90 92,80', '~110,22 150,32 196,24', '~112,44 150,54 196,46', '~112,68 150,78 196,70', '~116,90 150,97 194,91')]; [S2(q, 6, 0.4, 0.4) for q in ('~130,34 160,40 190,36', '~130,60 160,66 190,60', '~30,46 44,54 66,50')]; [Z2(q, 1.28, 9) for q in ('~20,22 66,18 68,46 24,52', '~126,14 188,14 184,60 130,56', '~14,74 60,76 60,96 14,96')]; I2('~96,-4 88,24 92,56', 2.8, D(RD, 0.4)); zig(56, 5, D(RD, 0.8), 1) if 0 else None
    barearms(SK, lambda: crossed(26, 40, RO))
    with bracers(off=0.02, flare=[(60, 0.026), (76, 0.018), (92, 0.012), (112, 0.006)]):
        X('fore', 62, 113, RO, t=3.5, b=3); rim('fore', 62, 68, D(RO, 0.7), 5); [S(f'~{a},{y} {a+20},{y+4} {a+42},{y}', 7, 0.55, 0.6) for a in (-72, -32, 4, 32) for y in (74, 82, 90)]; Z('~10,68 60,68 58,90 14,90', 1.2, 7); X('fore', 95, 107, OL, t=6, b=3); [stud(x, 101, 2.8, 'steel:d0d4d8') for x in range(-62, 73, 16)]; [I(f'-73,{y} 73,{y}', 1.8, D(OL, 0.4)) for y in (95, 107)]
    SI = 'steel:d8dade'
    with belt(off=0.036):
        X('belt', 104, 139, RO, t=4, b=3); [S2(q, 6, 0.5, 0.5) for q in ('~40,109 100,111 190,108', '~30,133 110,135 194,132')]; X('belt', 113, 129, OL, t=6, b=3); [I(f'-200,{y} 200,{y}', 1.8, D(OL, 0.4)) for y in (113, 129)]; [stud(s * x, 121, 3.2, 'steel:d0d4d8') for s in (1, -1) for x in (78, 100, 122, 144, 166, 188)]
        [(P2(q, D(SI, k), t=t, b=3), I2(q, 1.6, D(SI, 0.45), closed=True)) for q, k, t in (('~8,104! 40,106 66,116! 48,116 30,113 10,114!', 1.0, 9), ('~8,114! 38,115 70,124! 48,125 30,123 10,124!', 0.9, 8.5), ('~8,124! 36,126 62,134! 42,135 26,133 10,135!', 0.82, 8))]; [I2(q, 1.2, WHT) for q in ('~14,107 38,109 58,114', '~14,117 38,118 60,122', '~14,127 34,129 52,133')]; O(0, 121, 17, D(SI, 0.75), ry=17); ring(0, 121, 13, WHT, 2.6); ring(0, 121, 7.6, D(SI, 0.6), 2.4); O(0, 121, 4.4, SI)
    with robe(wide=0.02, fold=0.01, off=0.022, flare=[(0, 0), (12, 0.01), (36, 0.085)]) as p:   # (the skirt of his jerkin, standing out all round)
        q = '~-200,31! -150,29 -100,33! -50,30 0,32! 50,30 100,33! 150,29 200,36!'.replace(',31', ',36').replace(',29', ',34').replace(',33', ',38').replace(',30', ',35').replace(',32', ',37'); P(q + ' 200,12! -200,12!', D(RD, 0.8), t=3, b=2); I(q, 4.6, D('copper:b8642c', 0.6)); I(q, 2.4, 'copper:c87834'); [S2(f'~{x},8 {x+3},26', 7, 0.45, 0.5) for x in (14, 40, 66, 92, 118, 144, 170, 190)]
    BL = 'cloth:2a86c0'
    with hips(): hb(BL)
    with legs(): lb(BL, 27, 60, False); seamside(BL); Z('~-22,6 18,6 20,34 -16,34', 1.2, 9)
    CB = 'leather:9a3644'
    FT = 'leather:642834'
    with boot_(31, [(31, 0.036), (21, 0.024), (15, 0.024), (10.5, 0.036), (9.6, 0.004), (0, 0)]):
        X('boot', 44, 157, FT, t=2); hband(31, 14, CB, t=3, b=3); hband(31, 27, D(CB, 1.2), t=5, b=3); hline(30.2, 2, D(CB, 1.5)); hline(27, 1.8, D(CB, 0.4)); [hline(h, w, D(CB, k)) for h, w, k in ((18.4, 1.6, 0.5), (17.6, 1.1, 1.4), (24.8, 1.2, 0.6))]
        hband(15, 10, OL, t=6.5, b=3.5); hline(15, 1.8, D(OL, 1.6)); hline(10, 1.8, D(OL, 0.4)); [(lko(w, a, 22, 1.15, 'steel:a4a8b0', 1.7), lko(w, a, 12.5, 0.9, 'steel:d0d4d8')) for w, L in (('front', (-5, 5)), ('out', (3, -5)), ('inn', (3, -5)), ('back', (-5, 1, 6))) for a in L]
        [S(look('front', q), 6, 0.7, 1.1) for q in ('-9,7.5 0,8.4 9,7.5', '-9,4.6 0,5.4 9,4.6')]; hline(2.2, 2.2, D(FT, 0.45))

# ── Kharan Mighthammer ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather871', 'rogue'):   # a prisoner: bare but for red breeches studded at the waist, patched at the knee, strapped and buckled at the calf
    SK = lit_(DW[0]); RB = 'cloth:c45c2c'; BL = 'leather:3a4048'
    with chest(off=0.002, bulge=nape): chestbare(SK, 126, True)
    barearms(SK)
    with hips():
        X('torso', 106, 178, RB, t=3); X('torso', 104, 125, 'cloth:a4462a', t=5, b=3); I('-200,105 200,105', 2.4, D(RB, 0.4)); I('-200,125 200,125', 2, D(RB, 0.45)); [(O(x, 114, 5.4, 'black:2a1410', ry=6), O(x, 114, 4.2, 'steel:a8a494', ry=5), O(x - 1, 112, 1.5, WHT)) for x in range(-186, 200, 31)]
        [S2(q, 9, 1.1, 1.4) for q in ('~4,152 24,142 50,138', '~6,160 30,154 62,156', '~60,142 84,138 104,144', '~150,146 172,154 196,148', '~120,160 150,166 180,162')]; S('0,126 0,176', 6, 0.8, 0.6); I2('96,126 100,178', 2.2, D(RB, 0.38)); PT = 'cloth:5a6266'; I2('99,126 103,178', 1.2, D(RB, 1.35)); I2('~4,128 40,136 92,132', 2, D(RB, 0.5))
    with legs():
        lb(RB, 33, 88, True); PT = 'cloth:5a6266'; P('~-22,28! 2,26 26,29! 27,46 25,58! 2,60 -20,57! -23,44', PT, t=5, b=3); I('~-22,28 2,26 26,29 27,46 25,58 2,60 -20,57 -23,44', 2, D(PT, 0.35), closed=True); [S(q, 6, 0.5, 0.6) for q in ('~-16,38 2,41 20,37', '~-16,50 4,48 20,52')]; stitch('~-24,28 2,24 28,29 30,46 27,60', 'cloth:2c1410', 5, 1.3)
    with boot_(31, [(31, 0.014), (12, 0.012), (10.6, 0.0), (0, 0)]):
        X('boot', 44, 157, SK, t=1, b=1); hband(31, 11, RB, t=2.5); hband(28, 22, BL, t=6, b=3.5); hline(27.4, 1.8, D(BL, 1.7)); hline(22, 2, D(BL, 0.3)); hband(14, 10.6, BL, t=6, b=3); hline(13.7, 1.5, D(BL, 1.7)); hline(10.6, 2, D(BL, 0.35)); [lko(w, a, 18, 1.2, 'steel:a8a494') for w, L in (('front', (-5.5, 5.5)), ('out', (3, -6)), ('inn', (3, -6)), ('back', (-6, 1, 7))) for a in L]
        lk('out', '-5,29 7,29 7,21 -5,21', 'black:1c1210', t=7); lkl('out', '-4.4,28.4 6.4,28.4 6.4,21.6 -4.4,21.6 -4.4,28.4', 2.4, 'steel:c8a8ac'); [lko('out', a, 25, 0.6, 'steel:a8a8b0') for a in (-1.5, 1)]; lkl('out', '6,25 2.6,25', 1.6, 'steel:d8bcc0')
        for a in (-6.5, -3.2, 3.2, 6.5): lkl('front', f'{a},5.4 {a},3.6 {a},2', 0.9, D(SK, 0.55))   # (his toes, parted)
        [S(look('front', f'{a},9.5 {a*1.2},6.8'), 3.4, 0.6, 0.3) for a in (-5, -1.5, 2, 5)]; hline(1.6, 1.8, D(SK, 0.5))

# ── Gnomeregan: Blastmaster Emi Shortfuse and Tink Sprocketwhistle ───────────────────────────────────────────────────────────────────
with suit('leather868', 'rogue'):   # Emi: a slate shirt laced at the throat, studded pads on her sleeves, buckled cuffs, dark gloves, quilted shoulders, blue breeches sewn before, black boots buckled at the knee
    SH, DK, BU = 'cloth:485c60', 'leather:2c3436', 'steel:c0c4cc'
    with chest():
        X('torso', -4, 126, SH, t=2); [S2(q, 9, 0.4, 0.45) for q in ('~14,38 40,56 78,48', '~20,58 46,68 88,58', '~20,78 50,84 90,76', '~112,30 150,42 196,34', '~112,60 150,68 196,62')]; Z2('~20,26 60,26 62,50 26,52', 1.3, 8); Z2('~10,56 80,58 80,66 10,64', 0.7, 5); P2('~200,-4! 110,-4! 128,14 170,26 200,38!', D(SH, 0.72), t=4, b=3); I2('~110,-4 128,14 170,26 200,38', 1.6, D(SH, 1.4)); I2('~112,2 130,20 170,33 200,46', 1.2, D(SH, 0.5))
        P('~-14,-6! 14,-6! 9,14 0,44! -9,14', 'linen:c0906c', t=3, b=1); q = '~18,-6 12,14 2,46'; L3(q, 4, D(SH, 0.7)); [(I(f'~-14,{y-4} 0,{y} 14,{y+4}', 3.6, 'leather:1c1410'), I(f'~14,{y-4} 0,{y} -14,{y+4}', 3.6, 'leather:1c1410'), I(f'~-14,{y-4} 0,{y} 14,{y+4}', 1.8, 'leather:8a6444'), I(f'~14,{y-4} 0,{y} -14,{y+4}', 1.8, 'leather:8a6444'), O2(15, y - 4, 2.2, 'gold:9c7c50')) for y in (16, 28, 40)]; l1('~-2,46 -8,54 -6,62', 1.8, 'leather:8a6444'); l1('~2,46 7,53 8,60', 1.8, 'leather:8a6444')
        X('torso', 78, 126, DK, t=5, b=3); I('-200,79 200,79', 2, D(DK, 1.8)); [S(f'~-200,{y} -100,{y+3} 0,{y} 100,{y+3} 200,{y}', 6, 0.5, 0.8) for y in (86, 98, 108)]; [(X('torso', y, y + 8, D(DK, 1.25), t=7, b=2.5), I(f'-200,{y+8.4} 200,{y+8.4}', 1.8, 'black:0c1010')) for y in (90, 104)]
        [(P2(f'{x-4},82 {x+4},82 {x+4},116 {x-4},116', D(DK, 1.45), t=8, b=2), I2(f'{x+4.6},84 {x+4.6},116', 1.4, 'black:0c1010')) for x in (40, 88, 132, 176)]; frames(-16, 16, 87, 101, BU, 2.6)
    with gown():
        X('gown', -4, 113, SH, t=2); wr('gown', 4, 48, 6, 7, d=0.34, l=0.4); wr('gown', 84, 98, 4, 8, d=0.36, l=0.4); P('~14,40! 37,34 60,40! 64,64 37,84! 10,64', D(SH, 1.2), t=5, b=4); I('~14,40 37,34 60,40 64,64 37,84 10,64', 1.6, D(SH, 0.45), closed=True); [stud(x, y, 3, 'steel:7c9490') for x, y in ((26, 46), (37, 43), (48, 46), (22, 58), (37, 56), (52, 58), (30, 69), (44, 69))]
        X('gown', 86, 113, 'leather:221c1c', t=5, b=3); [I(f'-73,{y} 73,{y}', w, c) for y, w, c in ((87, 1.8, 'leather:5c5050'), (99, 2.4, 'black:080606'), (112, 1.8, 'leather:5c5050'))]; [(q := f'{x-9},{y} {x+9},{y} {x+9},{y+8} {x-9},{y+8}', I(q, 3.8, 'black:080606', closed=True), I(q, 2, 'copper:d8a890', closed=True), I(f'{x-9},{y+4} {x+2},{y+4}', 1.4, 'copper:d8a890')) for x, y in ((34, 89), (34, 102))]
    GL = 'leather:3a2c2a'
    with gloves(off=0.014): X('hand', 104, 173, GL, t=2.5); [S(q, 7, 0.45, 0.5) for q in ('~-60,112 -34,118 -8,112', '~6,114 34,119 66,112', '~10,126 38,122 66,128')]; fingers('black:181010') if 0 else [(S(f'{x},136 {x},172', 5, 0.5, 0.4), I(f'{x},138 {x},172', 1.5, 'black:140e0c')) for x in (-10, 13, 37, 60)]; Z('~14,112 58,112 56,130 18,130', 1.35, 6)
    with belt(off=0.03):
        X('belt', 105, 137, 'leather:3c4444', t=4, b=3); [I(f'-200,{y} 200,{y}', 1.8, c) for y, c in ((106.4, 'leather:7c8886'), (135.6, 'black:101414'))]; [O2(x, 121, 2.2, 'black:0a0c0c') for x in (36, 68, 80, 92, 122, 136, 150, 180)]; [(P2(f'{x-7},103 {x+7},103 {x+8},139 {x-6},139', BU, t=7, b=3), I2(f'{x-4},105 {x-3},137', 1.3, WHT)) for x in (54, 108, 166)]
        P('-24,103 24,103 24,140 -24,140', BU, t=8, b=3.5); P('-16,110 16,110 16,133 -16,133', 'black:14181c', t=8.4, b=1); O(0, 121, 9.5, 'steel:a4acb8', ry=11); O(-2, 118, 3.6, WHT, ry=4.4); scr(-23, 104, 23, 139, BU, 10, 3, 5)
    NV = 'cloth:304258'
    def sewn(x, y0, y1): I(f'~{x},{y0} {x+1.5},{(y0+y1)/2} {x},{y1}', 2.4, D(NV, 0.32)); I(f'~{x+3},{y0} {x+4.5},{(y0+y1)/2} {x+3},{y1}', 1.2, D(NV, 1.5)); [I(f'{x-3},{y} {x+4},{y+2.4}', 1.2, D(NV, 1.6)) for y in np.arange(y0 + 2, y1, 6)]
    with hips(): hb(NV); Z2('~30,134 84,130 86,160 34,160', 1.25, 9); sewn(52, 126, 178); sewn(-52, 126, 178)
    with legs(): lb(NV, 17); sewn(2, -4, 60)
    BT = 'leather:201a16'
    with bb(BT, 'leather:342a1e', 58, [(56, 0.024), (66, 0.03), (84, 0.02), (92, 0.008), (150, 0)]):
        X('boot', 58, 66, 'leather:6c5424', t=6, b=3); I('-66,59 66,59', 2, 'gold:c89c40'); [S(f'~-66,{y} -30,{y+3} 4,{y} 34,{y+4} 66,{y}', 7, 0.5, 1.0) for y in (72, 80, 88, 95)]; [I(f'~{x},{y} {x+8},{y+3} {x+16},{y}', 1.4, 'gold:7c6030') for x, y in ((-24, 71), (-8, 76), (-54, 74))]
        [(P(f'10,{y} 56,{y+2} 56,{y+11} 10,{y+9}', 'leather:4c3c2c', t=7, b=2.5), q := f'22,{y-0.5} 46,{y+1} 46,{y+11.5} 22,{y+10}', I(q, 4.4, 'black:0c0806', closed=True), I(q, 2.6, 'steel:c0b8a8', closed=True), I(f'24,{y+5} 38,{y+6}', 1.6, 'steel:c0b8a8')) for y in (61, 77)]; Z('~-18,140 18,140 20,150 -20,150', 1.6, 5)
    PD, PE = 'leather:32323e', 'cloth:686a80'
    with form(ar(0.18, 1.41, 1.06, 0.20, 0.0, sq=0.8), ar(0.32, 1.43, 1.05, 0.25, 0.01, sq=0.75), ar(0.48, 1.37, 1.02, 0.27, 0.01, sq=0.75), ar(0.62, 1.23, 0.97, 0.26, 0.01, sq=0.8), ar(0.68, 1.08, 0.92, 0.24, 0.0, sq=0.85), thick=0.03, step=(9, 11)):   # (one great quilted pad a side, rounded over the arm)
        P('~-50,0! 50,0! 50,80! -50,80!', PE, t=4, b=5); P('~-45,3! 45,3! 45,66! 0,70 -45,66!', PD, t=7, b=5); [(I(q, 4, D(PD, 0.32)), I(q, 1.2, D(PD, 1.5))) for q in ('~-45,20 0,23 45,20', '~-45,44 0,47 45,44', '~-15,3 -17,36 -16,70', '~15,3 17,36 16,70')]; [Z(f'~{x-12},{y-8} {x+12},{y-8} {x+12},{y+6} {x-12},{y+6}', 1.35, 6) for x in (-30, 0, 30) for y in (13, 33, 57)]; [stud(x, y, 2.2, 'steel:a8a8b8') for x in (-20, -11, 11, 20) for y in (16, 27, 40, 51)]
        [S(f'~{x},70 {x+3},75 {x+1},80', 5, 0.55, 0.5) for x in range(-46, 48, 9)]; I('~-46,68 0,72 46,68', 2, D(PE, 0.4)); I('~-49,79 0,79 49,79', 2, D(PE, 1.4)); scr(-44, 6, 44, 64, PD, 26, 4, 5)

with suit('leather869', 'rogue'):   # Tink: a mind-control cap with its airscrew, vents, gears and red stone; a pink vest under crimson braces, a studded belt, crimson breeches patched at the knee, maroon boots
    PK, CR, BK = 'cloth:e8c0bc', 'cloth:b41c38', 'leather:3c3430'; SK = lit_(0xdba886, 0.95); BR_, BL_ = 'gold:b4aa7c', 'steel:606c84'
    with chest():
        X('torso', -4, 126, SK, t=1, b=0.5); g = np.random.default_rng(6); up = [(x, y + g.uniform(-1.6, 1.6)) for x, y in ((92, -4), (90, 10), (88, 24), (94, 38), (100, 46), (108, 38), (112, 24), (110, 10), (112, -4))]
        P('~-200,2! -112,-4! ' + ' '.join(f'{-x:.0f},{y:.0f}' for x, y in up[::-1]) + ' -34,-4! -20,16 -9,26! 0,22 9,26! 20,16 34,-4! ' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in up) + ' 112,-4! 200,2! 200,126! -200,126!', PK, t=3, b=2.5, to='cloth:c8b494', way='v')
        ln('~34,-4 20,16 9,26 0,22', 2.2, D(PK, 0.6)); ln(' '.join(('~' if i == 0 else '') + f'{x:.0f},{y:.0f}' for i, (x, y) in enumerate(up)), 2, D(PK, 0.6)); [S2(q, 8, 0.35, 0.4) for q in ('~12,44 40,54 80,46', '~14,62 44,70 84,62', '~120,30 150,40 196,32', '~120,56 150,64 196,58')]; S('0,30 0,60', 6, 0.3, 0.2)
        RD = 'leather:9c3420'; P('~-84,78! -30,75 0,77 30,75 84,78! 88,126! -88,126!', RD, t=5, b=3); I('~-84,78 -30,75 0,77 30,75 84,78', 2, D(RD, 1.5)); [I2(q, 1.8, D(RD, 0.4)) for q in ('30,76 32,110', '84,78 88,126', '~4,92 30,94 84,92')]; P2('~200,72! 120,74! 116,126! 200,126!', RD, t=5, b=3); I2('~200,73 120,75', 2, D(RD, 1.5)); I2('~200,90 118,92', 1.8, D(RD, 0.4)); [stud(s * x, 84, 2.8) for s in (1, -1) for x in (22, 38, 76)]; [Z2(q, 1.3, 6) for q in ('~40,80 78,80 78,90 40,90', '~130,78 190,78 190,88 130,88')]
        # his braces: crimson, a steel clasp high on each
        P2('~40,-4! 60,-4! 64,30 66,80! 48,80! 46,30', CR, t=6, b=3); I2('~40,-4 46,30 48,80', 1.8, D(CR, 0.4)); I2('~60,-4 64,30 66,80', 1.8, D(CR, 0.4)); I2('~50,0 55,30 57,78', 1.2, D(CR, 1.5)); P2('~166,-4! 146,-4! 150,30 160,76! 178,76! 170,30', CR, t=6, b=3); I2('~166,-4 170,30 178,76', 1.8, D(CR, 0.4)); I2('~146,-4 150,30 160,76', 1.8, D(CR, 0.4))
        for x0, y in ((54, 14), (158, 14)): [(P(f'{s*x0-10},{y} {s*x0+10},{y} {s*x0+11},{y+22} {s*x0-9},{y+22}', 'steel:8ca098', t=9, b=3.5), P(f'{s*x0-4},{y+5} {s*x0+4},{y+5} {s*x0+5},{y+17} {s*x0-3},{y+17}', 'black:1c2420', t=9.4, b=1), I(f'{s*x0},{y+1} {s*x0+1},{y+20}', 2.4, 'steel:d8e4dc'), stud(s * x0 - 7, y - 4, 2.4), stud(s * x0 + 7, y - 4, 2.4)) for s in (1, -1)]
    with bracers(off=0.016, flare=[(58, 0.004), (66, 0.008), (92, 0.004)]):
        X('fore', 60, 92, 'leather:a83c28', t=4, b=3); I('-73,76 73,76', 2.4, D('leather:a83c28', 0.4)); [S(f'~{a},{y} {a+20},{y+3} {a+40},{y}', 6, 0.45, 0.5) for a in (-70, -34, 4, 30) for y in (72, 81)]; [(X('fore', y, y + 9, 'steel:8c928c', t=8, b=4), I(f'-73,{y+2} 73,{y+2}', 1.6, 'steel:d8e0d8'), I(f'-73,{y+9.4} 73,{y+9.4}', 1.8, 'black:201c1c')) for y in (58, 85)]
    with belt(off=0.026):
        X('belt', 107, 135, BK, t=4, b=3); [I(f'-200,{y} 200,{y}', 1.8, c) for y, c in ((108.4, 'leather:8c887c'), (133.8, 'black:140e0c'))]; [(P(f'{s*x-6},120 {s*x},113 {s*x+6},120 {s*x},128', 'steel:c0c8c0', t=9, b=5, dome=True), I(f'{s*x-4},119 {s*x},115', 1.2, WHT)) for s in (1, -1) for x in (46, 92, 124, 176)]; [P2(f'{x-5},105 {x+5},105 {x+5},137 {x-5},137', 'cloth:a8a894', t=7, b=2.5) for x in (68, 150)]; P('-24,106 24,106 24,136 -24,136', 'steel:dcdcd0', t=8, b=3); P('-16,112 16,112 16,130 -16,130', BK, t=8.4, b=1); l1('-21,121 8,121', 2.4, 'steel:dcdcd0')
    TR_ = 'cloth:c01c34'; VI = 'cloth:7c2068'
    with hips():
        hb(TR_); P('~-200,114! 200,114! 200,140! 100,136 0,140 -100,136 -200,140!', 'cloth:a8184c', t=3, b=2); [stud(x, 137, 2, 'cloth:e868a8') for x in range(-180, 200, 40)]; [S2(q, 6, 0.5, 1.8) for q in ('~10,146 40,140 90,146', '~14,158 44,150 96,156', '~116,150 150,158 190,150')]
        for s in (1, -1): [P(f'~{s*x-3},{y}! {s*x+3},{y+1}! {s*x+2.5},{y+6}! {s*x-3},{y+5}!', 'black:4c0818', t=3, b=1) for x in (94, 104) for y in range(140, 176, 9)]
    with legs():
        X('leg', -4, 88, TR_, t=1.5, to=VI, way='v'); wr('leg', 4, 50, 8, 13, 0.4, 0.9); [P(f'~{x},{y}! {x+6},{y+1}! {x+6},{y+6}! {x},{y+5}!', 'black:4c0818', t=3, b=1) for x in (28, 38) for y in range(2, 50, 9)]
        P('~-14,38! 6,32 26,40! 25,58 10,66! -14,58!', 'cloth:b83078', t=5, b=3); stitch('~-11,41 6,36 23,43 22,57 10,62 -11,56 -11,41', 'black:3c0828', 5, 1.4); S('~-8,48 8,52 20,47', 5, 0.4, 0.4)
    MB = 'leather:34141a'
    with bb(MB, 'leather:301418', 56, [(54, 0.03), (64, 0.036), (84, 0.018), (94, 0.006), (150, 0)]):
        X('boot', 56, 65, D(MB, 1.3), t=5, b=3); I('-66,57 66,57', 1.8, D(MB, 1.8)); I('-66,65 66,65', 1.8, D(MB, 0.35)); [I(f'~-66,{y} -30,{y+2} 4,{y} 34,{y+3} 66,{y}', 2.6, 'leather:8c2c38') for y in (72, 86, 95)]; [S(f'~-66,{y} -30,{y+3} 4,{y} 34,{y+4} 66,{y}', 7, 0.55, 0.9) for y in (76, 90)]
        P('~-14,72! 60,68! 60,80! -14,84!', 'leather:6c3834', t=7, b=3); q = '16,67 42,66 42,82 16,83'; I(q, 4.6, 'black:0c0606', closed=True); I(q, 2.8, 'steel:b8b0a8', closed=True); l1('18,75 32,74', 2, 'steel:b8b0a8'); Z('~-18,140 18,140 20,150 -20,150', 1.6, 5)
    # the cap: a blue steel dome in a brass band, over cropped red hair
    HR = 'cloth:782018'
    with helm(off=0.03, bulge=lambda x, y: 0.03 * np.exp(-((y - 50) / 45) ** 2) + 0.10 * np.exp(-((np.abs(x) - 294) / 95) ** 2) * np.clip((y - 60) / 45, 0, 1) * np.clip((262 - y) / 60, 0, 1)):
        P2('~304,100! 176,100! 172,150 180,192 204,206 240,214 304,216!', HR, t=1.5, b=2); P2('~122,100! 100,100! 104,140 113,166! 122,140', HR, t=1.5, b=2); [I2(f'~{x},110 {x+3},150 {x+7},{190+min(20, (x-176)*0.5)}', 1.6, D(HR, (0.45, 1.7, 0.6)[i % 3])) for i, x in enumerate(range(180, 300, 7))]; [S2(f'~{x},120 {x+4},160 {x+8},200', 6, 0.6, 0.5) for x in range(190, 300, 24)]
        X('head', -4, 96, BL_, t=3, b=3); [Z(q, 1.35, 12) for q in ('~-60,20 60,20 60,56 -60,56', '~150,24 230,24 230,60 150,60')]; [S2(q, 12, 0.3, 0.4) for q in ('~30,26 90,52 160,38', '~180,70 240,54 294,64')]; scr(-290, 6, 290, 82, BL_, 50, 6, 4); [I2(f'~{x},4 {x*1.02:.0f},50 {x},84', 1.4, D(BL_, 0.6)) for x in (50, 210, 260)]
        X('head', 84, 125, BR_, t=8, b=5); [I(f'-294,{y} 294,{y}', w, c) for y, w, c in ((86, 4, 'bone:f8f8ec'), (91, 2.4, D(BR_, 0.45)), (119, 2, D(BR_, 0.5)), (124, 1.6, D(BR_, 1.3)))]; S('-294,106 294,106', 12, 0.25, 0.5); [stud(x, 105, 3, 'gold:8c8458') for x in range(-280, 290, 40) if abs(abs(x) - 147) > 40]
        for s in (1, -1): P(f'~{s*108},124! {s*110},82 {s*147},50 {s*184},82 {s*186},124!', BR_, t=10, b=5); O(s * 147, 88, 25, D(BR_, 0.5), ry=25); O(s * 147, 88, 21, 'steel:dce4e8', ry=21); ring(s * 147, 88, 20, 'steel:7c8890', 2); [I(f'{s*147+d},{76+abs(d)*0.3} {s*147+d},{100-abs(d)*0.3}', 3.4, 'black:20242c') for d in (-9, 0, 9)]
    h = HDO; MT, BO = 'steel:d4d6e4', 'bone:e0d8b0'
    horn('-0.27,1.82,0.33 -0.31,1.82,0.43', [0.062, 0.045], 'gem:e81810', sides=6, rings=2, **h); halo('-0.32,1.82,0.45', 0.07, 'ff3020', alpha=0.35, **h)
    # on his left the airscrew in its housing; on his right a little aerial with blue tips; behind, two gears
    horn('0.14,1.99,-0.02 0.17,2.10,-0.02', [0.075, 0.062], BO, sides=8, rings=2, **h); horn('0.17,2.07,-0.02 0.175,2.12,-0.02', [0.05, 0.02], BO, sides=8, rings=2, **h); horn('0.17,2.075,-0.21 0.17,2.075,0.42', [0.024, 0.024], MT, sides=6, rings=2, **h)
    horn('-0.17,1.97,0.0 -0.19,2.07,0.0 -0.205,2.13,0.0', [0.045, 0.024, 0.012], BO, sides=7, rings=3, **h); horn('-0.205,2.135,-0.12 -0.205,2.135,0.12', [0.015, 0.015], MT, sides=6, rings=2, **h); [horn(f'-0.205,2.135,{s*0.115:.3f} -0.205,2.135,{s*0.155:.3f}', [0.024, 0.02], 'gem:2830d8', sides=6, rings=2, **h) for s in (1, -1)]
    def gear(cx, cy, z, r, n, lean): tq = [(r * (1.0 if j % 4 < 2 else 0.76), 2 * math.pi * j / (4 * n)) for j in range(4 * n)]; blade(' '.join(f'{cx+a*math.cos(q):.3f},{cy+a*math.sin(q):.3f}' for a, q in tq), 'gold:a89c70', x=0.0, z=z, lean=lean, turn=90, thick=0.02)
    gear(-0.03, 1.96, -0.31, 0.125, 9, 0.0); gear(0.12, 2.05, -0.25, 0.085, 8, 0.0); [horn(f'{x},{y},{z} {x},{y},{z-0.02}', [r, r * 0.8], 'bone:e8e0bc', sides=9, rings=2, **h) for x, y, z, r in ((-0.03, 1.96, -0.31, 0.05), (0.12, 2.05, -0.25, 0.035))]

# ── Zul'Farrak: Murta Grimgut ────────────────────────────────────────────────────────────────────────────────────────────────────────
HERF = [0xd59878, 0xddb188, 0xecbca3, 0xd18762, 0xb07353, 0x88553c, 0xdab994, 0xc0a189, 0xa1887e]
ACR = lambda p, w, m, d=0.35: (I2(p, w + 2, D(m, d)), I2(p, w, m), I2(p, w * 0.3, D(m, 1.3)))   # (a band of cloth or silver, dark at its edges)
with suit('leather870', 'rogue'):   # Priestess red and silver: a red bodice over dark hide, white at every edge, clasps down the front, a ringed girdle, a red overskirt parted on charcoal, bladed shoulders in two tiers
    RD, WH, HI, SL = 'cloth:9c1814', 'linen:c0c0c4', 'leather:4c4a44', 'steel:c4c8cc'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, HI, t=2); P2('~0,-4! 104,-4! 104,48! 80,56 52,62 34,44! 24,30 12,20 0,18!', RD, t=5, b=3); P2('~104,-4! 200,-4! 200,74! 160,62 104,44!', RD, t=5, b=3); P('~-104,100! -40,108 0,112 40,108 104,100! 200,98! 200,126! -200,126! -200,98!', RD, t=4, b=2)
        [S2(q, 9, 0.7, 0.8) for q in ('~40,10 60,30 88,34', '~196,12 170,36 130,36', '~196,40 170,50 140,46')]; Z2('~44,14 84,12 84,36 50,38', 1.3, 8); Z2('~130,10 186,10 186,44 140,36', 1.25, 9)
        ACR('~200,72 160,60 104,46 82,54 58,66 36,50 26,34', 5, WH); I2('~200,80 160,68 104,54 84,62 58,74', 5, D(WH, 0.62)); ACR('~14,24 26,36 38,50 50,64 58,82', 4, WH); I2('~34,54 42,70 44,86', 3, D(SL, 0.7)); P2('~20,62! 36,58 50,72 48,90! 30,96 16,90!', D(HI, 1.35), t=5, b=4); S2('~20,74 34,78 46,74', 7, 0.8, 0.9); S2('~18,88 32,90 46,88', 6, 0.7, 0.8)
        [ACR(q, 2, D(HI, 1.8)) for q in ('~54,92 70,100 104,92', '~104,92 150,104 200,86', '~150,104 176,112 200,116', '~150,104 176,96 200,92')]; [S2(q, 7, 0.7, 0.8) for q in ('~58,82 80,88 102,82', '~110,72 140,80 180,84')]
        # the collar's points, scrolled white on the red; a dark open throat
        P('~-13,-6! 13,-6! 6,12 0,24! -6,12', 'black:1c1816', t=6, b=1); P('~-11,-6! 11,-6! 4,8 0,14! -4,8', lit_(HERF[7]), t=6.4, b=1); ACR('~16,-6 12,10 2,26', 3, WH); [ACR(q, 1.8, WH, 0.5) for q in ('~22,2 34,-1 48,3', '~34,3 48,10 62,8', '~56,2 66,8 78,7')]
        # clasps of silver down her front
        P('~-9,34! 9,34! 7,60 10,86 8,126! -8,126! -10,86 -7,60', D(SL, 0.85), t=7, b=3); [I2(f'{x},36 {x},124', 1.4, k) for x, k in ((6.4, 'black:20201e'), (2.4, D(SL, 0.5)), (4.4, WHT))]; [(P(f'~-13,{y}! 13,{y}! 13,{y+8}! -13,{y+8}!', SL, t=9, b=3.5), I(f'-12,{y+8.4} 12,{y+8.4}', 1.8, 'black:20201e')) for y in (62, 76, 100)]
        I2('~96,-4 90,24 94,50', 2, D(RD, 0.5))
    co(RD, WH)
    SLV = 'cloth:4c5a60'
    with gown(flare=[(-4, 0.0), (20, 0.006), (50, 0.006), (90, 0.004), (112, 0.0)]):
        X('gown', -4, 113, SLV, t=2); [S(f'~{x},{a} {x+2},{(a+b)/2} {x},{b}', 7, 0.6, 0.8) for x in range(-62, 73, 14) for a, b in ((6, 46), (52, 80))]; wr('gown', 6, 78, 9, 4, 0.5, 0.6); X('gown', 14, 21, 'cloth:b8b8c4', t=5, b=3); [S(f'~{x},14 {x+3},18 {x},21', 4, 0.6, 0.4) for x in range(-66, 73, 11)]
        P('~-73,84! 0,86 37,78! 74,86 73,84! 73,113! -73,113!', 'black:1c1c20', t=4, b=2); [l1(f'-73,{y+4} 6,{y+6} 37,{y-4} 68,{y+6} 73,{y+4}', 2.6, 'linen:dcdce0', 1.4) for y in (84, 92, 100)]
    GV = 'leather:7c2c28'
    with gloves(off=0.024, flare=[(96, 0.014), (108, 0.002), (170, 0)]):
        X('hand', 100, 141, GV, t=2.5, b=2.5); I('-73,101 73,101', 2, 'linen:d0c8c4'); [S(q, 7, 0.8, 0.9) for q in ('~4,114 30,120 66,113', '~10,128 40,124 68,130', '~-60,116 -36,124 -12,117')]; I('-73,139.4 73,139.4', 2.2, D(GV, 0.4)); I('~10,106 20,120 14,136', 1.6, D(GV, 1.7)); I('~62,106 54,120 60,136', 1.6, D(GV, 1.7)); Z('~16,110 58,110 56,130 18,130', 1.3, 6)
    with belt(off=0.068):
        X('belt', 103, 139, 'black:2c3034', t=3, b=2); rim('belt', 103, 111, SL, 7); rim('belt', 131, 139, SL, 7); [(I2(f'{x-8},113 {x+8},113 {x+8},130 {x-8},130', 5.2, 'black:101214', closed=True), I2(f'{x-8},113 {x+8},113 {x+8},130 {x-8},130', 3.4, SL, closed=True), I2(f'{x-8},113 {x+8},113', 1.2, WHT)) for x in (38, 62, 86)]; [P2(f'{x-6},108 {x+6},108 {x+6},134 {x-6},134', D(SL, 0.9), t=8, b=3) for x in (112, 160)]
        O(0, 121, 21, D(SL, 0.7), ry=18); ring(0, 121, 16, SL, 4.6, 14); O(0, 121, 9.6, D(SL, 0.85), ry=9); O(-2.4, 118, 4, WHT, ry=3.6); [ring(s * 19, 121, 7, SL, 3, 12) for s in (1, -1)]
    CC = 'cloth:3c3e46'
    with robe(wide=0.05, fold=0.02, off=0.018):
        X('skirt', -4, 132, CC, t=2); [S(f'~{x},{a} {x+2},80 {x-2},118', 8, 0.8, 1.6) for x, a in zip(range(-190, 200, 19), [60, 52] * 11)]; [Z(f'~{x-5},60 {x+5},60 {x+5},114 {x-5},114', 1.5, 5) for x in range(-180, 200, 38)]
        # the overskirt: two fronts parted at the middle, each to a point at her side; a tail behind between white bands
        P2('~4,-4! 100,-4! 106,40 104,72! 92,84 72,70! 46,60 32,58! 24,30 14,8', RD, t=6, b=4); P2('~200,-4! 100,-4! 100,72! 150,64 200,54!', RD, t=6, b=4); [S2(q, 9, 0.7, 0.8) for q in ('~30,14 60,30 100,24', '~40,34 66,48 100,44', '~120,10 140,34 126,60', '~160,14 170,36 160,56')]; Z2('~40,8 90,8 96,36 50,34', 1.25, 9); Z2('~60,40 100,46 100,64 70,60', 0.75, 7); Z2('~150,16 190,16 190,44 156,44', 1.25, 9)
        for q, w in (('~5,0 15,10 26,32 34,58', 4.6), ('~34,57 48,60 74,71 93,84 104,73 150,65 200,55', 5.6), ('~200,2 172,16 140,44 118,66', 5)): ACR(q, w, WH)
        ACR('~34,63 48,67 74,79 93,92 104,81 150,73 200,63', 3, D(WH, 0.62)); P2('~22,20! 40,34! 46,52! 34,54!', 'cloth:a4502c', t=6.6, b=2); ACR('~22,18 40,33 47,54', 2.6, WH)
        X('skirt', 116, 132, WH, t=4, b=2.5); [I(f'-200,{y} 200,{y}', w, c) for y, w, c in ((116, 2.2, D(WH, 0.45)), (121, 2.8, 'black:202024'), (131, 2, D(WH, 0.55)))]; [S(f'{x},122 {x+1},131', 6, 0.5, 0.2) for x in range(-190, 200, 26)]
    with boots(flare=[(78, 0.0), (150, 0)]): BT = 'leather:3a3c40'; X('boot', 80, 157, BT, t=2.5); creases(BT); X('boot', 151, 157, D(BT, 0.5), t=4)
    def jag(y0, tips, w, m):   # (a blade's foot: long points outwards, the middle one longest)
        q = [(-w, y0)]; n = len(tips); st = 2 * w / n
        for i, t in enumerate(tips): x = -w + i * st; q += [(x + st * 0.5, t), (x + st, y0 + 6 if i < n - 1 else y0)]
        return ' '.join(f'{x:.0f},{y:.0f}!' for x, y in q)
    for k, (rows, tips) in enumerate((((ar(0.24, 1.24, 1.08, 0.17, 0.0, sq=0.8), ar(0.38, 1.24, 1.06, 0.20, 0.0, sq=0.75), ar(0.53, 1.19, 1.06, 0.18, 0.0, sq=0.8), ar(0.67, 1.13, 1.05, 0.13, 0.0, sq=0.85)), (64, 78, 80, 78, 64)), ((ar(0.19, 1.42, 1.13, 0.19, 0.0, sq=0.8), ar(0.34, 1.41, 1.14, 0.23, 0.0, sq=0.72), ar(0.53, 1.35, 1.15, 0.21, 0.0, sq=0.78), ar(0.69, 1.25, 1.13, 0.14, 0.0, sq=0.85)), (62, 76, 80, 76, 62)))):
        with form(*rows, thick=0.026, step=(8, 10)):
            P('-50,0! 50,0! 50,54! ' + ' '.join(jag(50, tips, 50, None).split()[::-1]), 'steel:d8dade', t=5, b=4); P('-46,3! 46,3! 45,46! ' + ' '.join(jag(44, [t - 11 for t in tips], 44, None).split()[::-1]), 'steel:5c625e', t=6.4, b=2.5)
            P('~-42,4! 42,4! 40,26! 24,34! 14,24 0,36! -14,24 -24,34! -40,26!', RD, t=7.4, b=3); I('~-40,26 -24,34! -14,24 0,36! 14,24 24,34! 40,26', 2, 'steel:e8e8ec'); P('~-34,42! -18,38 0,46 18,38 34,42! 28,52! 0,60 -28,52!', D(RD, 0.9), t=7.4, b=2.5); I('~-34,42 -18,38 0,46 18,38 34,42', 1.6, 'steel:e8e8ec'); [S(f'{x},8 {x*1.05:.0f},58', 6, 0.7, 0.9) for x in (-30, -10, 10, 30)]
            P('-50,0! 50,0! 50,9! -50,9!', 'steel:c4c8ce', t=8, b=3); I('-49,9.6 49,9.6', 1.8, 'black:24282a'); scr(-46, 2, 46, 60, 'steel:c4c8ce', 24, 3, k + 2)

# ── Blackrock Depths: Lokhtos, Rocknot, Moira ────────────────────────────────────────────────────────────────────────────────────────
STL, STD, PUR, PLM, MAG = 'steel:7c8a8c', 'steel:485654', 'cloth:33285a', 'cloth:3c1232', 'cloth:741c60'
with suit('leather872', 'rogue'):   # Lokhtos: plum plate piped in magenta over ribbed hide; steel cut like claws about violet on wrists, belt and boots; violet shoulders in heavy steel frames, two black spikes on the left and one on the right
    def framed(q, m=STL, w=4): I(q, w + 2.4, D(m, 0.3), closed=True); I(q, w, m, closed=True); I(q, w * 0.35, D(m, 1.45), closed=True)
    def heart(x, y0, y1, w, m, k=6): q = f'~{x-w},{y0+4}! {x-w*0.5},{y0} {x},{y0+6}! {x+w*0.5},{y0} {x+w},{y0+4}! {x+w*0.86},{(y0*0.45+y1*0.55):.1f} {x},{y1}! {x-w*0.86},{(y0*0.45+y1*0.55):.1f}'; P(q, m, t=k, b=2); Z(f'~{x-w*0.4},{y0+7} {x+w*0.4},{y0+7} {x+w*0.3},{(y0+y1)/2} {x-w*0.3},{(y0+y1)/2}', 1.55, 3)
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, 'leather:4a3828', t=2); [(I(f'{x},96 {x},126', 2.6, 'leather:1c140e'), I(f'{x+2.6},96 {x+2.6},126', 1.2, 'leather:80644a')) for x in range(-196, 200, 9)]
        P2('~92,60! 112,60! 112,112! 88,112!', 'linen:9ca0a0', t=3, b=2, pat=('fur', 7)); [I2(f'~{x},66 {x+3},84 {x-1},108', 2, 'black:24262a') for x in (94, 100, 107)]; [ln(f'98,{y} 112,{y+3}', 1.8, MAG) for y in (76, 90)]
        P2('~0,-4! 200,-4! 200,94! 150,92 118,80! 108,60 96,52! 90,72 70,88! 0,84!', PLM, t=5, b=3.5); Z2('~20,16 80,14 80,46 26,50', 1.4, 9); Z2('~130,20 190,20 190,64 140,60', 1.35, 10); [S2(q, 9, 0.7, 1.0) for q in ('~10,48 44,58 84,48', '~198,30 164,44 130,30', '~198,60 170,72 136,62')]
        [ln(q, 2.4, MAG) for q in ('~200,93 150,91 118,79 108,59 98,52', '~4,78 40,80 68,87 89,72 95,52', '~30,-4 40,18 26,40 4,46', '~196,2 160,0 128,14 116,44', '~66,-4 72,22 92,42')]
        P('~-72,86! -30,82 0,86 30,82 72,86! 70,106! 30,102 0,106 -30,102 -70,106!', MAG, t=7, b=4); I('~-72,87 -30,83 0,87 30,83 72,87', 1.8, D(MAG, 1.7)); I('~-70,105 -30,101 0,105 30,101 70,105', 2, D(MAG, 0.4)); [stud(x, 95 + (abs(x) % 40 < 10) * 0, 3.4, 'steel:b06ca0') for x in (-56, -34, -12, 12, 34, 56)]
        P2('~200,100! 150,98! 150,114! 200,116!', D(PLM, 0.9), t=5, b=3); ln('~200,99 170,99 148,96', 2, MAG); [stud(s * x, 62, 2.2, 'steel:b06ca0') for s in (1, -1) for x in (28, 52)]
    co(PLM, MAG)
    with sleeves(off=0.014, flare=[(-4, 0.004), (16, 0.02), (32, 0.012), (44, 0.016), (60, 0.004)]):
        X('arm', -4, 60, PLM, t=2.5); Z('~10,0 64,0 60,24 14,24', 1.4, 8); [S(q, 8, 0.7, 0.9) for q in ('~6,12 36,20 68,12', '~-60,14 -34,22 -8,14')]; X('arm', 27, 42, MAG, t=6, b=3.5); [I(f'~-73,{y} 0,{y+1} 73,{y}', 2, D(MAG, k)) for y, k in ((27.6, 1.7), (31, 0.45), (41.6, 0.4))]; [stud(x, 36, 2.6, 'steel:b06ca0') for x in range(-60, 73, 19)]
        X('arm', 43, 60, 'leather:40342c', t=4, b=2.5); [S(f'~{a},{y} {a+20},{y+3} {a+40},{y}', 6, 0.8, 1.0) for a in (-70, -30, 4, 30) for y in (48, 54)]
    with bracers(off=0.024, flare=[(56, 0.045), (70, 0.045), (88, 0.026), (104, 0.012), (113, 0.016)]):
        X('fore', 66, 114, STD, t=4, b=3); rim('fore', 68, 76, STL, 8, 1.5); rim('fore', 106, 114, STL, 8, 1.5); [heart(x, 78, 105, w, PUR, 6) for x, w in ((37, 14), (4, 12), (-29, 12), (-62, 10), (68, 7))]; [P(f'~{x-4},76! {x+4},76! {x+1.6},88 {x},104! {x-1.6},88', STL, t=9, b=3) for x in (20, 54, -12, -46)]; scr(-70, 70, 70, 112, STL, 26, 3, 3)
        X('fore', 54, 68, 'linen:b4b0a4', t=9, b=5, pat=('fur', 7)); [I(f'~{x},54 {x+2.5},61 {x+1},{67+i%3}', 2.2 if i % 3 == 0 else 1.2, ('black:2c2a28', 'linen:e8e4d8', 'linen:6c6860')[i % 3]) for i, x in enumerate(np.arange(-71, 72, 4.2))]
    GA = 'black:23282a'
    with gloves(off=0.018, flare=[(100, 0.01), (112, 0.0), (170, 0)]):
        X('hand', 104, 173, GA, t=2.5); P('~-73,104! 73,104! 73,112! 62,120! 54,114 44,128! 36,116 26,130! 18,114 8,122! -4,112 -20,120! -34,112 -52,120! -73,112!', STL, t=7, b=3.5); I('~-73,112 -52,120! -34,112 -20,120! -4,112 8,122! 18,114 26,130! 36,116 44,128! 54,114 62,120! 73,112', 1.6, 'black:101414')
        [(P(f'~{x-8},{y}! {x+8},{y}! {x+5},{y+5} {x},{y+11}! {x-5},{y+5}', STL, t=7, b=3), S(f'{x},{y+13} {x},{y+18}', 5, 0.6, 0.8)) for x in (2, 25, 48, 66) for y in (136, 151)]; [I(f'{x},134 {x},172', 2, 'black:0a0c0c') for x in (-10, 13, 37, 59)]
    with belt(off=0.036):
        X('belt', 104, 139, STD, t=4, b=3); [P2(q, PUR, t=5.6, b=2) for q in ('~34,113! 62,111! 60,126 50,130 40,126!', '~70,111! 96,111! 92,128 78,130!', '~106,111! 134,111! 128,130 112,128!', '~144,111! 168,111! 164,128 150,130!', '~176,111! 194,111! 192,130 180,128!')]; [Z2(f'~{x},112 {x+16},112 {x+14},120 {x+2},120', 1.5, 3) for x in (40, 76, 112, 148)]; rim('belt', 103, 110, STL, 7.4, 1.5); [P2(f'~{x-4},108! {x+4},108! {x+1.6},122 {x},{134-i%2*5}! {x-1.6},122', STL, t=8, b=3) for i, x in enumerate((30, 66, 101, 139, 172, 197))]; scr(-190, 104, 190, 136, STL, 30, 3)
        P('~-30,104! 0,108 30,104! 28,128 14,142! -14,142! -28,128', STL, t=8, b=4); P('~-16,112! 0,114 16,112! 14,128 0,137! -14,128', 'cloth:5c3c5c', t=9, b=2.5); I('~-16,112 0,114 16,112! 14,128 0,137! -14,128 -16,112', 2, 'black:1c2424')
    with hips():
        X('torso', 114, 178, PLM, t=2.5); Z2('~20,136 84,130 88,158 26,160', 1.35, 9); [S2(q, 8, 1.2, 1.8) for q in ('~4,152 24,142 50,138', '~6,160 30,154 62,156', '~150,150 172,158 196,152')]; P2('~28,158! 66,152! 112,158! 112,178! 24,178!', MAG, t=5, b=3); [ln(q, 2.2, D(MAG, 1.35)) for q in ('~26,160 66,153 112,159', '~3,130 14,146 24,160')]; P2('~112,162! 160,156! 200,166! 200,178! 112,178!', MAG, t=5, b=3); ln('~112,161 160,155 200,165', 2.2, D(MAG, 1.35)); [P2(f'~{x-2},162! {x+3},161! {x+1},174!', D(PLM, 0.6), t=6, b=1) for x in (44, 64, 84, 130, 156, 180)]
        P('~-200,146! -150,142 -110,148! -60,140 -20,150 0,162! 20,150 60,140 110,148! 150,142 200,146! 200,152! 150,148 110,154! 60,147 20,157 0,170! -20,157 -60,147 -110,154! -150,148 -200,152!', 'black:201418', t=6, b=2.5)
    with legs(): X('leg', -4, 74, MAG, t=2); wr('leg', 4, 60, 6, 3, 0.7, 0.9)
    FT = 'leather:33262e'
    with boot_(31, [(31, 0.042), (24, 0.034), (16, 0.018), (11, 0.034), (10, 0.004), (0, 0)]):
        X('boot', 44, 157, FT, t=2.5); hband(31, 10, STD, t=4, b=3); hband(31, 27.5, STL, t=7, b=3.5); hband(13.5, 10, STL, t=7, b=3.5); [hline(h, 1.8, 'black:182020') for h in (27.5, 13.5, 10)]
        for w, a0, r in (('front', 0, 5.4), ('out', 1, 8), ('inn', 1, 8), ('back', 0, 8.5)):
            f = -1 if w == 'front' else 1; lk(w, ' '.join(f'{a0+r*x},{h}' for x, h in ((-0.9, 25), (-0.45, 26.6), (0, 25.6), (0.45, 26.6), (0.9, 25), (1, 20), (0.7, 15.5), (0, 14.4), (-0.7, 15.5), (-1, 20))), PUR, t=6); lk(w, ' '.join(f'{a0+r*x},{h}' for x, h in ((-0.4, 24), (0.4, 24), (0.4, 19), (-0.4, 19))), D(PUR, 1.35), t=6, b=2)
        [lk('front', f'{s*5.4},27 {s*9},27 {s*6.8},20 {s*6},14 {s*4.6},14 {s*6},20', STL, t=8, b=2.5) for s in (1, -1)]; lk('front', '-3.6,30 3.6,30 1.2,25 0,21 -1.2,25', STL, t=9, b=3); lkl('front', '0,29 0,22', 0.8, WHT); lk('front', '-7,10.2 0,7.2 7,10.2 7,11 -7,11', STL, t=6, b=2)
        [S(look('front', q), 6, 0.8, 1.6) for q in ('-9,7.6 0,6.6 9,7.6', '-9,4.6 0,4 9,4.6')]; hline(2.2, 2.2, 'black:140e12')
    VI = 'cloth:2c264e'; FR = 'steel:9ca4b0'
    # the great inner plate: a peaked roof of violet, framed in steel, leaning up by his cheek; the lower one pointing out and up from under it
    with form(ar(0.40, 1.24, 1.04, 0.20, 0.0, sq=0.8), ar(0.56, 1.27, 1.08, 0.22, 0.0, sq=0.75), ar(0.74, 1.29, 1.12, 0.21, 0.0, sq=0.75), ar(0.88, 1.33, 1.17, 0.19, 0.0, sq=0.75), thick=0.03, step=(9, 11)):
        P('-50,0! 50,0! 50,78! 26,72! 0,80! -26,72! -50,78!', FR, t=5, b=5); P('-41,2! 41,2! 41,40! 34,46! 41,52! 41,66! 24,61! 0,68! -24,61! -41,66! -41,52! -34,46! -41,40!', VI, t=3.4, b=2); I('-41,2 -41,40 -34,46 -41,52 -41,66 -24,61 0,68 24,61 41,66 41,52 34,46 41,40 41,2', 2.2, 'black:20242c'); Z('~-20,14 20,14 20,50 -20,50', 1.4, 8); [S(f'{x},8 {x*1.1:.0f},60', 7, 0.7, 1.0) for x in (-26, -8, 12, 28)]; scr(-49, 50, 49, 78, FR, 20, 3, 3)
    with form(ar(0.255, 1.60, 1.06, 0.27, 0.05, sq=0.95), ar(0.37, 1.57, 1.10, 0.28, 0.04, sq=0.9), ar(0.50, 1.50, 1.16, 0.27, 0.02, sq=0.9), ar(0.63, 1.42, 1.21, 0.24, 0.0, sq=0.95), thick=0.034, step=(9, 10)):
        P('-50,0! 50,0! 50,80! 24,72! 0,80! -24,72! -50,80!', FR, t=6, b=6); P('-40,11! 40,11! 40,44! 32,52! 40,58! 30,64! 22,58! 0,66! -22,58! -30,64! -40,58! -32,52! -40,44!', VI, t=3.6, b=2.5); I('-40,11 -40,44 -32,52 -40,58 -30,64 -22,58 0,66 22,58 30,64 40,58 32,52 40,44 40,11', 2.4, 'black:20242c', closed=True); Z('~-20,18 20,18 20,50 -20,50', 1.4, 8); [S(f'{x},14 {x*1.1:.0f},58', 7, 0.7, 1.0) for x in (-26, -8, 12, 28)]; I('-48,2 48,2', 1.8, WHT); I('-48,76 -24,69 0,77 24,69 48,76', 1.6, WHT); scr(-49, 2, 49, 78, FR, 40, 3, 4)
    SK_ = 'steel:3c4048'; q = dict(on='pad', both=False, sides=9, rings=9)
    horn('0.44,1.46,-0.12 0.47,1.60,-0.13 0.46,1.77,-0.14 0.42,1.95,-0.15', [0.062, 0.05, 0.028, 0.003], SK_, **{**q, 'on': 'pad'}); horn('0.52,1.42,0.12 0.555,1.52,0.13 0.565,1.62,0.135 0.545,1.73,0.14', [0.055, 0.044, 0.026, 0.003], SK_, **q); horn('0.46,1.46,0.0 0.485,1.58,0.0 0.48,1.69,0.0 0.455,1.80,0.0', [0.055, 0.044, 0.026, 0.003], 'steel:a4a8b0', **{**q, 'on': 'pad.r'})
    with helm(off=0.026):   # (his headband, worked in pale thread, a peak of it before)
        HV = 'cloth:463a74'; X('head', 92, 122, HV, t=5, b=3.5); P('~-46,96! 0,84 46,96! 46,104 -46,104', HV, t=5, b=3); [I(f'-294,{y} 294,{y}', 2, D(HV, k)) for y, k in ((93, 0.5), (121, 0.45), (96, 1.6), (118, 1.5))]; [(I(f'~{x-14},114 {x-6},102 {x+2},110 {x+10},100 {x+18},112', 4, 'cloth:1c1636'), I(f'~{x-14},114 {x-6},102 {x+2},110 {x+10},100 {x+18},112', 2, 'linen:a8a4c4'), O(x + 2, 106, 2.4, 'linen:c0bcd4')) for x in range(-280, 290, 40)]; [S(f'~{x},96 {x+20},106 {x+40},100', 6, 0.7, 0.7) for x in range(-280, 270, 52)]

with suit('leather873', 'rogue'):   # Private Rocknot: a breastplate glowing like a forge over midnight blue, black and grey hide piped in red on back and arms, a crimson girdle of blue lozenges, hot-lit breeches, black boots with red toes
    NV, HOT, RE, BLK, GRY = 'steel:2c3460', 'cloth:e0481c', 'cloth:b02418', 'black:26262a', 'steel:70727a'; SK = lit_(0x5c5450)
    def piped(q, w=4, both=True): f = (I2 if both else I); f(q, w + 2.6, 'black:18100e'); f(q, w, RE); f(q, w * 0.35, 'copper:d07858')
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, BLK, t=2.5); P2('~0,14! 24,12 40,20! 66,18! 96,30! 104,60 104,126! 0,126!', NV, t=4, b=3); [Z2(q, k, s) for q, k, s in (('~60,30 98,40 100,110 66,110', 1.3, 9),)]
        P('~-70,24! -44,14 -20,20 0,14 20,20 44,14 70,24! 88,48 82,84 72,104! 0,110 -72,104! -82,84 -88,48', 'cloth:84200e', t=5, b=6); [Z2(q, k, s) for q, k, s in (('~14,22 54,20 60,42 20,48', 1.6, 6), ('~0,58 30,58 34,84 0,88', 1.45, 9), ('~58,56 86,50 82,100 60,102', 0.5, 9), ('~0,92 70,92 70,112 0,112', 0.5, 8))]; [I2(q, 1.6, 'cloth:f8a040') for q in ('~20,24 36,18 52,24 58,36', '~18,30 34,24 48,30 52,40', '~8,20 14,34 12,46')]; S2('~2,50 40,46 84,54', 9, 1.2, 1.6); ln('~0,52 40,48 86,58', 2, 'copper:e06840'); S2('~4,70 40,66 80,74', 8, 0.9, 1.0); [stud(s * x, y, 2.6, 'black:3a1c1c') for s in (1, -1) for x, y in ((18, 100), (44, 98), (68, 94), (64, 30), (74, 40))]
        piped('~0,114 40,116 70,110 104,112 150,116 200,113', 3.6); piped('~0,122 40,124 80,120 104,121 150,124 200,122', 3.2); I2('~0,108 40,110 74,104 104,104', 2.2, 'steel:98a0b8')
        # his back: black hide laced over grey, navy straps and red pipes above, a navy band below
        P2('~200,4! 176,6 164,30 160,62 164,80! 200,80!', GRY, t=3, b=2); S('200,6 200,78', 9, 1.0, 0.6); [(ln(f'~200,{y+2} 176,{y} 150,{y+3} 116,{y-2}', 5, 'black:1c1c20'), stud(s * 172, y, 2.6), stud(s * 130, y, 2.4)) for y in (34, 50, 64, 76) for s in (1, -1)]; P2('~104,-4! 134,-4! 138,18 120,34! 104,30!', NV, t=6, b=4); piped('~104,34 120,38 142,20 146,-4'); piped('~104,46 124,50 150,34 160,20'); P2('~200,84! 150,82 104,86! 104,108! 150,106 200,108!', NV, t=6, b=4); Z2('~180,86 200,86 200,104 180,104', 1.4, 6); I2('~200,85 150,83 104,87', 1.8, 'steel:5c70a8')
        P2('~0,-6! 100,-6! 100,20! 66,16 44,14! 20,16 0,10!', D(NV, 1.1), t=5, b=3); P('~-24,-6! 24,-6! 12,8 0,14! -12,8', GRY, t=6, b=2)
    co(D(NV, 1.1), 'steel:5c70a8')
    with gown(off=0.016, thick=0.012, flare=[(-4, 0.008), (12, 0.03), (32, 0.02), (46, 0.026), (56, 0.008), (58, 0.004), (118, 0.0)]):
        X('gown', 50, 118, SK, t=0.5, b=0.5); X('gown', -4, 58, 'steel:565860', t=4, b=3); [Z(q, k, 7) for q, k in (('~14,-2 62,-2 58,16 18,16', 1.3), ('~14,44 60,44 58,54 16,54', 1.3), ('~-73,-4 -46,-4 -46,56 -73,56', 0.6), ('~-20,20 -2,20 -2,50 -20,50', 0.7))]
        P('~-73,22! -30,24 0,20 20,26 37,20 56,26 73,22! 73,46! 56,46 37,40 18,46 0,42 -30,46 -73,46!', 'black:26262a', t=5, b=3); [piped(q, 3.6, False) for q in ('~-73,22 -30,24 0,20 20,26 37,20 56,26 73,22', '~-73,33 -30,37 0,32 20,38 37,30 56,38 73,33', '~-73,46 -30,46 0,42 18,46 37,39 56,46 73,46')]; piped('~-73,2 -20,6 2,10 6,22', 3.4, False); piped('~73,2 66,8 64,22', 3.4, False); I('~-73,57 0,58 73,57', 2, RE); [S(q, 7, 0.8, 0.8) for q in ('~10,30 37,26 64,30', '~-60,28 -34,31 -6,28')]
        muscles(SK, 58, hairy=False); g = np.random.default_rng(5); [I(f'{x:.0f},{y:.0f} {x-2.6:.0f},{y+4.6:.0f}', 0.6, D(SK, 0.66)) for x, y in ((g.uniform(2, 70), g.uniform(66, 110)) for _ in range(60))]
    CRM = 'cloth:a81c30'
    with belt(off=0.034):
        X('belt', 104, 139, CRM, t=4, b=3); [I(f'-200,{y} 200,{y}', w, c) for y, w, c in ((105.4, 2.6, 'cloth:e05058'), (110, 1.6, D(CRM, 0.4)), (132, 1.6, D(CRM, 0.4)), (137.6, 2.4, D(CRM, 0.5)))]; [(P2(f'~{x-13},121! {x},112 {x+13},121! {x},130', 'steel:2c3c98', t=6, b=2.5), I2(f'~{x-13},121 {x},112 {x+13},121 {x},130', 2.6, 'cloth:e0484c', closed=True), P2(f'~{x-6},121! {x},116 {x+6},121! {x},126', 'black:141838', t=6.6, b=1)) for x in (48, 82, 116, 150, 184)]
        P('~-26,104! 0,108 26,104! 24,126 12,141! -12,141! -24,126', 'cloth:d02c24', t=8, b=4); [I2(q, 2.4, 'cloth:f88040') for q in ('~4,112 14,110 18,120 10,130 3,136', '~3,118 9,118 9,126 3,130')]; O(0, 122, 4.4, 'gem:f8a040'); I('~-26,105 0,109 26,105! 24,126 12,140! -12,140! -24,126 -26,105', 2, 'black:300c10')
    with hips():
        X('torso', 114, 178, NV, t=2.5); P2('~30,140! 60,130 104,128! 104,178! 24,178!', 'cloth:5c2016', t=4, b=3); Z2('~40,146 80,140 84,178 36,178', 1.55, 9); ln('~26,176 30,146 60,133 104,130', 2.2, 'steel:7c88a8'); [S2(q, 7, 1.0, 1.4) for q in ('~4,152 16,146 26,150', '~150,146 172,154 196,148')]; [stud(s * x, y, 2.4, 'black:20202c') for s in (1, -1) for x, y in ((44, 142), (70, 137), (94, 136))]; P2('~104,130! 130,128! 126,178! 104,178!', 'cloth:4c1c28', t=4, b=2); ln('~130,130 140,150 170,172 200,176', 2, 'steel:7c88a8'); S('0,126 0,176', 6, 0.9, 0.6)
    with legs(): X('leg', -4, 88, NV, t=2); P('~-30,-4! 30,-4! 28,40 20,60! -20,60! -30,40', 'cloth:a03418', t=4, b=4); Z('~-16,2 14,2 12,46 -12,46', 1.7, 9); I('~0,4 1,24 0,44', 2, 'cloth:f8b060'); [S(f'~-24,{y} 0,{y+3} 24,{y}', 6, 0.9, 1.2) for y in (50, 57)]
    BK = 'leather:2e2c30'
    with boot_(31, [(31, 0.04), (22, 0.036), (17, 0.01), (0, 0)]):
        RT = 'cloth:c02c20'; X('boot', 44, 157, BK, t=2.5); hline(30.4, 2.8, RT); [S(f'~{a},{y} {a+18},{y+4} {a+36},{y}', 7, 0.9, 2.0) for a in (-66, -30, 4, 30) for y in (56, 66)]
        hline(22.5, 2.6, RT); hline(23.3, 0.8, 'copper:c06048'); hline(12.5, 2.2, RT); hline(13.2, 0.8, 'copper:c06048')   # (red pipes round shin and ankle)
        lko('out', 2, 17.6, 1.1, RT); hband(5, -4, RT, t=5, b=3); hline(5, 2.4, 'black:180c0c'); hline(1.6, 1.8, D(RT, 0.45))

with suit('leather874', 'rogue'):   # Moira: a bodice of gold leaf and feathers, a leafed golden girdle, a long amber skirt cut away at each hip and hemmed in white, bracers laced over dark hide, golden sandals
    SK = lit_(HERF[2]); AM, GO, PG = 'cloth:c07c0c', 'gold:d8b04c', 'gold:f4e4ac'
    gl = lambda q, w=3.4: (I2(q, w + 2, D(GO, 0.35)), I2(q, w, PG), I2(q, w * 0.3, 'gold:fffbe4'))
    def lf(q, m=GO, t=8): P(q, m, t=t, b=3); I(q, 1.2, D(GO, 0.4), closed=True)
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, SK, t=1, b=0.5); [S2(q, w, d, l) for q, w, d, l in (('~4,74 14,96 10,116', 8, 0.35, 0.3), ('~52,72 62,88 58,112', 8, 0.35, 0.3), ('~186,40 172,60 164,74', 9, 0.45, 0.4), ('~188,84 178,100 184,118', 8, 0.4, 0.3))]; S('~200,30 200,122', 8, 0.7, 0.3); S('0,20 0,44', 6, 0.5, 0.1); O(0, 112, 1.6, D(SK, 0.45)); Z2('~130,36 176,40 170,70 130,66', 1.12, 8); Z2('~88,8 108,8 108,120 90,120', 0.82, 9)
        # straps from the neck into two cups, gilt at every edge; feathers over each, scrolls between
        P2('~30,-6! 58,-6! 66,16 84,34! 90,50 72,62! 44,66 14,58! 6,46! 20,34 32,16', AM, t=5, b=5); Z2('~40,40 76,40 74,58 34,60', 0.62, 6); Z2('~38,2 54,2 58,24 40,26', 1.25, 5); gl('~30,-6 32,16 20,34 6,46 14,58 44,66 72,62 90,50 84,34 66,16 58,-6')
        g = np.random.default_rng(2)
        for i, (x, y, dx, dy) in enumerate(((46, 26, 24, 6), (52, 31, 26, 8), (50, 37, 28, 10), (46, 43, 28, 11), (42, 49, 26, 9))): P2(f'~{x},{y-3}! {x+dx*0.6},{y+dy*0.3-4} {x+dx},{y+dy}! {x+dx*0.5},{y+dy*0.7+3} {x},{y+4}!', D(GO, 0.85 + 0.09 * i), t=8, b=3); I2(f'~{x+1},{y} {x+dx*0.5},{y+dy*0.4} {x+dx-1},{y+dy-1}', 1.2, PG)
        [(I2(q, 5, D(GO, 0.4)), I2(q, 3, PG)) for q in ('~14,54 10,46 18,40 26,46 20,52', '~26,56 38,58 44,52')]
        ln('~84,58 104,60 150,58 200,62', 4.6, GO); I2('~84,57 104,59 150,57 200,61', 1.6, PG)
        P2('~200,-6! 116,-6! 126,10 152,26 200,34!', AM, t=5, b=3.5); Z2('~160,4 200,4 200,20 170,18', 1.3, 7); gl('~116,-6 126,10 152,26 200,34'); 
        # the leaves down her middle to the girdle
        lf('~0,58! 6,66 4,78 0,84! -4,78 -6,66', PG); [lf(neg(q) if s < 0 else q, GO) for s in (1, -1) for q in ('~2,70! 14,62 24,66! 14,74 3,78!', '~2,80! 12,74 18,78! 12,84 3,88!', '~2,60! 10,54 18,56! 11,64 3,68!')]; lf('~0,82! 5,92 4,106 0,116! -4,106 -5,92', PG); O(0, 78, 2.6, 'gold:fffbe4')
    with gown(off=0.012, thick=0.004, flare=[(-4, 0.0), (20, 0.004), (110, 0.004), (118, 0.0)]): bared(SK, 118, her=True)
    with bracers(off=0.026, flare=[(62, 0.012), (80, 0.006), (112, 0.0)]):
        X('fore', 64, 112, 'gold:c08c34', t=4, b=3, to='leather:3a2628', way='v'); rim('fore', 64, 69, PG, 7); rim('fore', 107, 112, PG, 7); [(I(q, 4, D(GO, 0.35)), I(q, 2.4, PG)) for q in ('~4,68 12,80 6,94 10,108', '~70,68 62,80 68,94 64,108', '~-40,68 -32,80 -38,94 -34,108')]; [(I(f'26,{y} 48,{y+8}', 3.6, 'black:1c1010'), I(f'48,{y} 26,{y+8}', 3.6, 'black:1c1010'), I(f'26,{y} 48,{y+8}', 1.8, 'leather:a0522c'), I(f'48,{y} 26,{y+8}', 1.8, 'leather:a0522c'), O(26, y, 1.8, PG), O(48, y, 1.8, PG)) for y in (72, 82, 92)]; scr(-70, 70, 70, 106, 'gold:c08c34', 24, 4, 4)
    palms(SK)
    with belt(off=0.074):
        for i, x in enumerate((0, 10, 20, 30, 41, 52)):   # (a crown of leaves before; a white hem behind)
            h = 30 - i * 3.2; [lf(f'~{s*(x*0.7)-3},{134-i*1.5}! {s*x*1.02-4},{120} {s*x*1.25},{104+i*3}! {s*x*1.05+5},{122} {s*(x*0.8)+4},{134-i*1.5}!', D(GO, 1.0 + 0.12 * (i % 2)), 9 - i * 0.5) for s in ((1,) if not x else (1, -1))]
        [(lf(f'~{s*50},122! {s*66},114 {s*84},118! {s*78},126 {s*60},132!', GO, 6)) for s in (1, -1)]; [I2(f'~{x*0.8},{130} {x*1.15},{112+i*2}', 1.2, 'gold:fffbe4') for i, x in enumerate((0, 10, 20, 30, 41, 52))]
        P2('~200,110! 118,112! 116,118! 200,117!', PG, t=6, b=3); I2('200,117.4 116,118.4', 1.6, D(GO, 0.4)); [lf(f'~{s*104},118! {s*114},110 {s*124},112! {s*120},124 {s*110},132!', GO, 7) for s in (1, -1)]
    with robe(wide=0.03, fold=0.012, off=0.016):
        X('skirt', -4, 132, SK, t=1, b=0.5); hipq = '~74,-4! 72,20 78,44 100,66! 122,46 128,20 124,-4!'
        P('~-74,-4! 74,-4! 72,20 78,44 100,66! 122,46 128,20 124,-4! 200,-4! 200,132! -200,132! -200,-4! -124,-4! -128,20 -122,46 -100,66! -78,44 -72,20', AM, t=4, b=3); I2('~74,-4 72,20 78,44 100,66! 122,46 128,20 124,-4', 3, D(AM, 0.45)); I2('~71,-4 69,20 75,46 100,70! 125,48 131,20 127,-4', 1.4, D(AM, 1.4))
        [S2(q, w * 1.2, 0.5, 0.7) for q, w in (('~12,4 14,50 4,110', 9), ('~34,4 40,44 20,100', 10), ('~54,8 60,50 40,104', 10), ('~96,76 70,96 44,118', 11), ('~112,72 90,100 72,122', 11), ('~130,60 150,74 198,78', 11), ('~120,84 150,96 198,94', 11), ('~110,104 150,114 198,110', 10), ('~140,20 150,40 140,56', 8), ('~176,10 184,40 180,60', 8))]; [Z2(q, k, 10) for q, k in (('~20,10 30,10 26,80 12,80', 1.35), ('~60,70 90,80 60,110 40,100', 1.35), ('~150,10 180,10 180,56 150,50', 1.25), ('~140,82 196,84 196,92 140,94', 1.35), ('~140,102 196,102 196,110 140,112', 1.3), ('~0,90 20,90 20,124 0,124', 0.72), ('~130,64 200,68 200,76 130,74', 0.7))]
        X('skirt', 126, 132, 'linen:f0e8d4', t=5, b=2); I('-200,125.6 200,125.6', 2, D(AM, 0.4))
    with boots(flare=[(78, 0.0), (150, 0)]):
        X('boot', 80, 157, SK, t=1, b=1); GS = 'gold:a88028'; [lkl('front', f'{x},6 {x},1.6', 1.0, D(SK, 0.5)) for x in (-5, -1.5, 2, 5)]; hband(3, -4, GS, t=5, b=2); [lk('front', q, GS, t=6, b=2.5) for q in ('-10,10 -4,11.6 4,11.6 10,10 10,7.8 4,9.2 -4,9.2 -10,7.8', '-1.4,18 1.4,18 1.4,10 -1.4,10')]; hband(17, 14, GS, t=5, b=2)
