# The famous Dwarves of the zones, sheets 724 to 734, each after WoW's own model of him turned right round (scripts/zone-people/c.json).
from contextlib import contextmanager
from bosshide import *
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat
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
def blackboots():
    """Hemet's, his son's and Ragged John's: black, wide at the top, two straps with great steel buckles at the outside, a stitched seam down the side."""
    m = 'leather:2c211d'
    with dwarfboots(flare=[(60, 0.04), (76, 0.038), (88, 0.016), (100, 0.004), (150, 0)]):
        X('boot', 64, 157, m, t=2.5); X('boot', 64, 82, D(m, 1.15), t=4, b=2.5); I('-66,65.4 66,65.4', 2.4, D(m, 1.4)); I('-66,81 66,81', 2, D(m, 0.35)); P('~-66,70! 0,73 66,70! 66,76! 0,79 -66,76!', D(m, 1.45), t=5, b=2); P('~-66,86! 0,89 66,86! 66,93! 0,96 -66,93!', D(m, 1.3), t=5, b=3); I('~-66,86.6 0,89.6 66,86.6', 1.4, D(m, 1.8))
        [S(f'~-66,{y} -30,{y+4} 0,{y+2} 30,{y+5} 66,{y}', 6, 0.5, 0.8) for y in (99, 107)]
        frames(5, 19, 66, 88, SV, 1.7, tongue=0); stitch('41,84 41,146', D(m, 3.4), 7, 1.5); I('44,66 44,146', 1.2, D(m, 0.4)); creases(m); [S(q, 9, 0.5, 2.0) for q in ('~-34,128 0,121 34,128', '~-30,140 0,135 30,140')]; I('-66,151 66,151', 2.4, D(m, 0.4))
def armband(m, y0=40, y1=50, cross=True):
    P(f'~-73,{y0}! -30,{y0+2} 4,{y0} 37,{y0-1} 73,{y0}! 73,{y1}! 37,{y1+1} 4,{y1} -30,{y1+2} -73,{y1}!', m, t=5, b=3); [S(f'~{a},{y0+4} {a+20},{y0+6} {a+38},{y0+4}', 4, 0.45, 0.5) for a in (-70, -30, 0, 34)]
    if cross: [l1(q, 1.7, D(m, 1.55), 1.4) for q in (f'~22,{y0+2} 37,{(y0+y1)/2} 54,{y1-2}', f'~22,{y1-2} 37,{(y0+y1)/2} 54,{y0+2}')]; O(37, (y0 + y1) / 2, 2.4, D(m, 1.3))
def shirtsleeve(m, band, gold, y1=110, bell=0.012, cross=True):
    """A full shirt sleeve, gathered in a band above the elbow, a thread of gold at the cuff."""
    with gown(off=0.016, thick=0.012, flare=[(-4, 0.004), (12, 0.026), (34, 0.012), (44, 0.004), (58, 0.028), (78, 0.024), (y1 - 12, 0.02), (y1, 0.02 + bell)]):
        X('gown', -4, y1, m, t=2); k = 0.5 if m.endswith('dfe5ec') else 1; [S(f'~{x},{a} {x+3},{(a+b)/2} {x+(i%3-1)*4},{b}', 7, 0.32 * k, 0.3 * k) for i, x in enumerate(range(-66, 73, 13)) for a, b in ((4, 24), (42, 62), (66, y1 - 14))]; wr('gown', 56, 74, 6, 5, 0.34 * k, 0.3 * k); Z('~10,2 60,2 58,22 14,22', 1.12, 8); Z('~14,42 60,42 58,58 16,58', 1.12, 8); Z('~-73,56 -10,56 -10,72 -73,72', 1 - 0.14 * k, 8)
        armband(band, cross=cross); I(f'~-73,{y1-13} 0,{y1-12} 73,{y1-13}', 4.6, D(gold, 0.35)); I(f'~-73,{y1-13} 0,{y1-12} 73,{y1-13}', 2.6, gold); I(f'-73,{y1-1.6} 73,{y1-1.6}', 2.6, D(m, 0.7))
def lens(x, y, z, r, rim_, glass, light, deep=0.05, a=0.55):
    """A round eyeglass: a metal rim, glass that shines."""
    h = dict(slot='head', on='head', both=False); horn(f'{x},{y},{z-deep} {x},{y},{z}', [r, r], rim_, sides=14, rings=2, **h); horn(f'{x},{y},{z-0.004} {x},{y},{z+0.012}', [r * 1.06, r * 1.0], rim_, sides=14, rings=2, **h); horn(f'{x},{y},{z+0.012} {x},{y},{z+0.02} {x},{y},{z+0.024}', [r * 0.8, r * 0.7, 0.001], glass, sides=14, rings=3, **h); halo(f'{x},{y},{z+0.03}', r * 1.1, light, alpha=a, **h)

# ── Hemet Nesingwary, and his son ──────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather730', 'rogue'):   # an olive waistcoat, a white shirt banded at the arm, fingerless gloves, breeches laced in gold thread down the side, a glass in one eye
    V = 'cloth:3e4430'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, V, t=2.5); Z('~-206,88 206,88 206,130 -206,130', 0.8, 14); [S2(q, 9, 0.4, 0.55) for q in ('~18,36 44,44 82,34', '~14,60 48,68 90,58', '~20,84 52,92 90,84', '~18,106 50,110 86,104', '~112,34 150,48 196,40', '~112,60 150,72 196,62', '~116,90 150,98 192,90')]; [Z2(q, 1.35, 9) for q in ('~22,18 62,16 62,44 26,48', '~128,20 178,20 170,60 136,60')]
        P('~-15,-4! 15,-4! 0,34!', 'cloth:ccd2d8', t=3, b=1); [S(q, 5, 0.35, 0.2) for q in ('~-6,0 -2,14 0,28', '~7,0 3,14 1,26')]; L3('~19,-4 12,10 1,38', 3, D(V, 1.5)); I('1,38 2,124', 2.2, D(V, 0.35)); I('4,38 5,124', 1.2, D(V, 1.7)); [stud(-5, y, 3, 'gold:a88838') for y in (48, 64, 80, 96)]; P2('~40,92! 78,88! 78,94! 40,98!', D(V, 1.35), t=5, b=2); I2('41,99 78,95', 1.6, D(V, 0.35))
        I2('~96,-4 88,24 92,56', 2.6, D(V, 0.4)); I2('~93,-4 85,24 89,57', 1.4, D(V, 1.7)); I('200,20 200,120', 1.8, D(V, 0.45)); S2('~200,30 178,52 150,74', 8, 0.35, 0.5)
    co(V, D(V, 1.6))
    shirtsleeve('cloth:dfe5ec', 'cloth:3f4c46', 'gold:b88c34')
    fingerless('leather:65552c')
    B = 'leather:6c3a22'
    with belt():
        X('belt', 104, 138, B, t=4, b=3); [I(f'-200,{y} 200,{y}', w, c) for y, w, c in ((105.4, 2, D(B, 1.9)), (111, 2, D(B, 0.4)), (113, 1.4, 'copper:b86c30'), (130, 1.4, 'copper:b86c30'), (132, 2, D(B, 0.4)), (137, 1.6, D(B, 0.5)))]; [S2(q, 6, 0.4, 0.4) for q in ('~60,118 100,122 150,118', '~120,126 160,124 196,127')]
        [(l1(f'~{s*52},121 {s*66},116 {s*92},116 {s*104},121 {s*92},126 {s*66},126 {s*52},121', 1.8, 'leather:2a140c', 0.6), I(f'{s*84},117 {s*92},121 {s*84},125', 1.8, 'copper:c07c3c')) for s in (1, -1)]
        P('-25,103 25,103 25,140 -25,140', 'steel:c4c2b8', t=8, b=3.5); P('-17,110 17,110 17,133 -17,133', 'black:14100e', t=8.4, b=1); P('-15,112 15,112 15,131 -15,131', 'leather:6a3020', t=8.8, b=2); I('-23,104.6 23,104.6', 1.6, WHT); scr(-24, 104, 24, 139, 'steel:c4c2b8', 10, 3, 5); [(stud(s * 34, y, 2.6), stud(s * 42, y, 2.2)) for s in (1, -1) for y in (115, 127)]; [ln(f'~{39},{114} {45},{118} {45},{124} {39},{128}', 2, SV)]
    TR = 'cloth:785240'
    LACE = 'gold:9c7028'
    def laced(xa, xb, y0, y1):   # (the strip down the outside: a net of gold thread on dark)
        P(f'{xa},{y0} {xb},{y0} {xb},{y1} {xa},{y1}', 'leather:2c1c0c', t=3, b=1); [I(f'{x},{y0} {x},{y1}', 2.2, LACE) for x in (xa + 1, xb - 1)]; n = int((y1 - y0) / 7); [(I(f'{xa+1},{y0+i*7} {xb-1},{y0+i*7+7}', 1.6, LACE), I(f'{xb-1},{y0+i*7} {xa+1},{y0+i*7+7}', 1.6, D(LACE, 1.25))) for i in range(n)]
    with hips(): hb(TR); laced(98, 114, 126, 178); laced(-114, -98, 126, 178)
    with legs(): lb(TR, 7, 60, False); laced(28, 42, -4, 54); I('-66,53 66,53', 5, D(LACE, 0.4)); I('-66,53 66,53', 3, 'copper:c07c34')
    blackboots()
    lens(-0.135, 1.64, 0.45, 0.075, 'gold:b09048', 'glow:eef4ee', 'e8f8f0', a=0.35); horn('-0.06,1.655,0.45 0.0,1.70,0.46', [0.014, 0.012], 'gold:b09048', slot='head', on='head', both=False, sides=5)

with suit('leather728', 'rogue'):   # Jr.: a red-brown bolero with brass studs over a dark shirt fastened in gold, great green sleeves, a gilt oval buckle, pockets on his breeches
    R, K, GD = 'leather:5c2a1e', 'leather:42291c', 'gold:c08c38'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, K, t=2); [S(f'~-90,{y} 0,{y+6} 90,{y}', 8, 0.4, 0.5) for y in (88, 97, 106)]; [S2(f'~110,{y} 150,{y+5} 196,{y}', 8, 0.4, 0.5) for y in (98, 108)]; I('-200,101 200,101', 4.4, D(GD, 0.3)); I('-200,101 200,101', 2.4, 'copper:c07830')
        P2('~11,-4! 30,-4 96,-4! 200,-4! 200,90! 150,93 96,90 60,92! 46,100! 40,88! 26,56 14,34!', R, t=5, b=4); I2('~200,90 150,93 96,90 60,92 46,100 40,88 26,56 14,34', 3, D(R, 0.4)); I2('~200,86 150,89 96,86 62,87 49,93 44,84 30,54 18,34', 1.8, GD); [S2(q, 9, 0.38, 0.5) for q in ('~40,40 66,46 92,40', '~50,66 74,72 100,64', '~120,30 156,42 196,34', '~118,58 156,68 196,60')]; [Z2(q, 1.3, 9) for q in ('~44,18 80,18 78,40 48,42', '~130,16 178,16 170,54 138,54')]; I('200,0 200,88', 1.8, D(R, 0.45))
        P2('~10,-4! 34,-4! 40,16 30,40! 16,30!', D(R, 1.25), t=7, b=3); I2('~34,-4 40,16 30,40 16,30', 1.8, GD); [[stud(s * x, y, 2.8, GD) for x, y in ((31, 14), (29, 26), (34, 50), (42, 66), (48, 80))] for s in (1, -1)]
        P('~-10,-4! 10,-4! 7,12 0,16! -7,12', 'cloth:c8b088', t=3, b=1); [I(f'{x},14 {x},124', w, c) for x, w, c in ((0, 9, D(GD, 0.3)), (-2.6, 2.4, GD), (2.6, 2.4, GD))]; [I(f'-2.4,{y} 2.4,{y}', 1.5, D(GD, 1.4)) for y in range(20, 124, 6)]
        I2('~96,-4 88,24 92,56', 2.4, D(R, 0.4))
    co(R, GD)
    shirtsleeve('cloth:23864a', 'leather:7c4c2e', 'gold:c89c48', 113, 0.085)
    fingerless('leather:7c5028')
    IN = 'cloth:34355a'
    with belt():
        X('belt', 104, 138, IN, t=4, b=3); [S(f'~-200,{y} -100,{y+3} 0,{y-1} 100,{y+3} 200,{y}', 6, 0.45, 0.6) for y in (112, 121, 130)]; [I(f'-200,{y} 200,{y}', 1.8, D(IN, k)) for y, k in ((105.4, 1.9), (136.6, 0.4))]; [ring(s * 48, 121, 9, 'gold:b89858', 3, 10) for s in (1, -1)]; [ring(s * 48, 121, 4, D(IN, 0.5), 2, 5) for s in (1, -1)]
        O(0, 121, 27, D(GD, 0.8), ry=19); O(0, 120.6, 24, GD, ry=16.4); [O(22 * math.cos(a) , 121 + 14.6 * math.sin(a), 2.2, D(GD, 1.4)) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]; O(0, 121, 14.5, 'gem:b4b41c', set='black:241a08', ry=10); I('~-7,117 0,114.6 7,117', 1.8, 'gold:f8f0a0')
    TG = 'cloth:6f8d64'
    def pocket(xa, xb, y0, y1): P(f'{xa},{y0} {xb},{y0} {xb},{y1} {xa},{y1}', D(TG, 0.92), t=4.4, b=2.5); stitch(f'{xa+2},{y0} {xa+2},{y1-2} {xb-2},{y1-2} {xb-2},{y0}', D(TG, 1.6), 4, 1); P(f'{xa-2},{y0-3} {xb+2},{y0-3} {xb+2},{y0+5} {xa-2},{y0+5}', 'copper:a8682c', t=6, b=2); I(f'{xa-2},{y0+5.4} {xb+2},{y0+5.4}', 1.4, 'black:1c1810'); stud((xa + xb) / 2, y0 + 2, 1.8, GD)
    with hips(): hb(TG); pocket(92, 118, 146, 164); pocket(-118, -92, 146, 164)
    with legs(): lb(TG, 11, 60, True); pocket(20, 46, 8, 26); [S(q, 6) for q in ('~18,34 34,38 50,34',)]
    blackboots()
    lens(-0.135, 1.64, 0.45, 0.095, 'gold:b8964c', 'glow:86e8c8', '80f0d0', a=0.4); [horn(q, [0.016, 0.014, 0.012], 'gold:a87c34', slot='head', on='head', both=False, sides=5) for q in ('-0.05,1.665,0.45 0.05,1.70,0.445 0.12,1.695,0.42', '-0.22,1.65,0.42 -0.30,1.66,0.32 -0.36,1.66,0.16')]

# ── Chief Engineer Hinderweir VII ──────────────────────────────────────────────────────────────────────────────────────────────────────
S2K = 'cloth:dda888'
with suit('leather726', 'rogue'):   # brass goggles alight, an apron over an olive shirt whose skirt stands out under a belt full of rivets, rust-red breeches patched in teal
    OL, YK, AP, ST = 'cloth:7c7a46', 'leather:7c4422', 'cloth:97977a', 'cloth:8a7a44'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, OL, t=2.5); [S2(q, 9, 0.38, 0.45) for q in ('~60,60 84,64 110,58', '~56,86 84,92 116,84', '~50,110 90,114 130,108')]; P2('~20,-4! 96,-4! 92,20 70,34 34,30!', YK, t=3.4, b=2); P2('~200,-4! 104,-4! 110,20 124,30! 200,30!', YK, t=3.4, b=2); [S2(q, 7, 0.4, 0.4) for q in ('~40,6 64,14 88,8', '~118,8 150,16 196,10', '~128,20 160,25 196,21')]
        P('~-15,-4! 15,-4! 0,18!', S2K, t=3.6, b=1); I2('~17,-4 1,20', 2.4, D(OL, 0.5)); P2('~4,26! 26,12! 22,30 6,40!', D(OL, 0.8), t=4, b=2)
        P('~-52,30! -30,24 0,34 30,24 52,30! 58,60 62,126! -62,126! -58,60', AP, t=5, b=4); I('~-52,30 -30,24 0,34 30,24 52,30', 2.6, D(AP, 0.5)); I2('~52,30 58,60 62,126', 2, D(AP, 0.5)); [S(q, 10, 0.38, 0.45) for q in ('~-44,70 0,82 44,70', '~-46,88 0,100 46,88', '~-46,106 0,114 46,106', '~-40,46 -26,66 -34,96', '~40,46 26,66 34,96')]; Z('~-34,32 34,32 30,60 -30,60', 1.25, 9)
        P('0,38 22,54 0,72 -22,54', D(AP, 0.82), t=6, b=3); I('0,38 22,54 0,72 -22,54', 2, D(AP, 0.42), closed=True); stitch('0,43 16,54 0,67 -16,54 0,43', D(AP, 1.5), 4, 1); S('~-14,56 0,60 14,56', 5)
        P2('~30,-4! 46,-4! 54,30 52,52! 43,64! 34,52! 36,30', ST, t=7, b=3); I2('~30,-4 36,30 34,52 43,64 52,52 54,30 46,-4', 1.6, D(ST, 0.45)); [stud(s * 43, 52, 4, 'gold:d0b060') for s in (1, -1)]
        P2('~200,44! 176,38 156,46! 152,80 160,104 200,108!', AP, t=4.6, b=5); [S2(q, 8, 0.4, 0.5) for q in ('~200,64 184,54 164,50', '~200,80 184,70 160,66', '~200,96 180,90 160,88')]; P2('~158,-4! 170,-4! 168,40! 154,44!', ST, t=6, b=3); [[l1(f'~{s*161},40 {s*(161+d)},52 {s*(161+d*1.4)},66', 2, 'gold:c0a050') for d in (-7, 0, 6)] for s in (1, -1)]
    with sleeves(off=0.014, flare=[(-4, 0.012), (18, 0.012), (30, 0.01), (56, 0.018)]):
        X('arm', -4, 57, OL, t=2.5); [S(q, 9, 0.38, 0.45) for q in ('~4,8 34,16 68,8', '~-60,14 -30,22 -6,14', '~10,24 40,30 70,24')]; X('arm', 43, 57, D(OL, 1.12), t=5, b=3); I('-73,43.6 73,43.6', 2, D(OL, 0.4)); I('-73,55.6 73,55.6', 1.8, D(OL, 0.5)); P('~31,38! 43,38! 43,53! 37,58! 31,53!', D(OL, 1.25), t=7, b=2.5); stud(37, 51, 2.6, 'gold:c8a850'); P('~37,20! 45,29 43,37! 37,33! 31,37! 29,29', 'gold:d8b050', t=5, b=2); P('~27,24! 33,33! 25,36!', 'gold:b88c38', t=4, b=1.5); P('~47,24! 41,33! 49,36!', 'gold:b88c38', t=4, b=1.5)
    NV = 'leather:24284a'
    with belt(off=0.04):
        X('belt', 103, 139, NV, t=4, b=3); [I(f'-200,{y} 200,{y}', 2, D(NV, k)) for y, k in ((104.4, 2.0), (137.6, 0.4))]; [(P(f'{x-5},102 {x+5},102 {x+5},140 {x-5},140', 'leather:6c5444', t=6.5, b=2.5), I(f'{x-3},104 {x-3},138', 1.2, 'leather:a88c74')) for x in range(-186, 200, 31)]; [(O(x, y, 3.6, 'steel:c8ccd4', ry=4), O(x, y, 1.5, 'black:101018')) for x in range(-170, 200, 31) for y in (111.5, 130.5)]
    with robe(wide=0.02, fold=0.01, off=0.02, flare=[(0, 0), (24, 0.01), (52, 0.085)]) as p:   # (the skirt of his shirt, standing out below the belt, drawn down to a point before and behind)
        q = '~-200,52! -150,46 -100,40! -50,45 0,56! 50,45 100,40! 150,46 200,52!'; P(q + ' 200,2! -200,2!', OL, t=3, b=2); I(q, 3.4, D(OL, 0.45)); I(' '.join(t.replace('~', '') if 0 else t for t in q.split()), 1.4, D(OL, 1.5)); [S2(f'~{x},28 {x+3},46', 7, 0.35, 0.4) for x in (14, 40, 70, 96, 128, 160, 186)]
    RD, TE = 'cloth:8e402c', 'cloth:2c4c50'
    with hips(): hb(RD, False); P2('~74,128! 124,126! 128,178! 78,178!', TE, t=3.6, b=2.5); I2('~74,128 78,178', 2, D(TE, 0.45)); I2('124,126 128,178', 2, D(TE, 0.45)); [x_(s * x, y, 3.4, 3.2, 'cloth:c8ccc8', 1.8) for s in (1, -1) for x, y in ((82, 140), (118, 150))]
    with legs(): lb(RD, 5, 60, False); P('~6,-4! 58,-4! 58,20 46,33! 24,33! 10,20', TE, t=3.6, b=2.5); I('~6,-4 10,20 24,33 46,33 58,20 58,-4', 2, D(TE, 0.45)); [S(q, 7, 0.4, 0.5) for q in ('~12,6 34,12 54,6', '~16,20 34,24 52,18')]; x_(42, 24, 4.4, 4, 'cloth:d0d4d0', 2.2); x_(14, 10, 3, 3, 'cloth:c8ccc8', 1.6)
    BK = 'leather:3a4448'
    with dwarfboots(flare=[(60, 0.04), (76, 0.038), (88, 0.016), (100, 0.004), (150, 0)]):
        X('boot', 64, 157, BK, t=2.5); X('boot', 64, 85, D(BK, 1.12), t=4.4, b=3); [I(f'-66,{y} 66,{y}', w, c) for y, w, c in ((65.4, 2, D(BK, 1.2)), (70, 1.6, D(BK, 0.5)), (84, 2, D(BK, 0.4)))]; [S(f'~-66,{y} -20,{y+4} 20,{y+1} 66,{y}', 8, 0.5, 0.7) for y in (76, 91, 99)]; X('boot', 107, 157, 'leather:34343a', t=3, b=2); I('-66,107.6 66,107.6', 1.8, D(BK, 0.35)); creases('leather:34343a'); [S(q, 9, 0.5, 1.8) for q in ('~-34,126 0,119 34,126', '~-30,140 0,135 30,140')]; I('-66,151 66,151', 2.4, 'black:101012'); HEEL(OL)
    BR_ = 'gold:b07c34'; h = dict(slot='head', on='head', both=False)
    for s in (1, -1): lens(s * 0.135, 1.64, 0.455, 0.105, BR_, 'glow:7cd0e0', '80e0f0', 0.07, 0.4); [horn(f'{s*0.23},{1.64+d},0.40 {s*0.33},{1.65+d},0.27 {s*0.385},{1.66+d},0.05', [0.024, 0.024, 0.022], c, sides=5, **h) for d, c in ((0.03, 'leather:8c5c28'), (-0.02, 'leather:744818'))]; horn(f'{s*0.30},1.645,0.32 {s*0.35},1.65,0.24', [0.05, 0.05], BR_, sides=6, **h)
    horn('-0.05,1.65,0.455 0.0,1.665,0.47 0.05,1.65,0.455', [0.026, 0.024, 0.026], D(BR_, 0.8), sides=6, **h)

# ── Ragnar Thunderbrew and Sten Stoutarm ─────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather725', 'rogue'):   # a brewer: a green shirt in stripes patched at the elbow, no belt in his loops, breeches laced over studs at the side, great turned-down boot tops
    G_ = 'cloth:5a9c78'
    def stripes(w, y0, y1, step, bend=0): [(I(f'~{x},{y0} {x+bend},{(y0+y1)/2} {x},{y1}', 2.6, D(G_, 0.55)), I(f'~{x+2.6},{y0} {x+2.6+bend},{(y0+y1)/2} {x+2.6},{y1}', 1.2, D(G_, 1.35))) for x in np.arange(-W[w] + step / 2, W[w], step)]
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, G_, t=2.5); stripes('torso', -4, 126, 9.5); Z('~-206,94 206,94 206,130 -206,130', 0.75, 14); [S2(q, 9, 0.4, 0.35) for q in ('~18,40 44,50 84,40', '~14,66 48,74 92,64', '~18,90 50,98 92,90', '~112,40 150,52 196,44', '~112,70 150,80 196,72', '~116,98 150,104 192,98')]; [Z2(q, 1.22, 9) for q in ('~22,18 66,16 66,46 26,50', '~128,18 180,18 172,60 136,60')]
        P('~-13,-4! 13,-4! 0,22!', 'cloth:d3955e', t=4, b=1); ln('~16,-4 9,12 1,26', 4, 'leather:7a2c1c'); I('0,26 0,124', 2, D(G_, 0.35)); [stud(-5, y, 2.6, 'copper:a87040') for y in (36, 52, 68, 84)]; X('torso', 118, 126, D(G_, 0.8), t=4, b=2)
    co(D(G_, 0.75), D(G_, 1.3))
    with gown(off=0.016, thick=0.012, flare=[(-4, 0.004), (12, 0.026), (34, 0.012), (43, 0.002), (60, 0.03), (80, 0.026), (102, 0.002), (115, 0.006)]):
        X('gown', -4, 115, G_, t=2); stripes('gown', -4, 98, 8.6, 2); wr('gown', 2, 26, 5, 3, 0.36, 0.3); wr('gown', 56, 92, 8, 5, 0.38, 0.3); Z('~12,2 60,2 58,22 14,22', 1.15, 8); Z('~14,40 60,40 58,56 16,56', 1.15, 8)
        P('~-73,39! -30,41 4,39 37,38 73,39! 73,47! 37,46 4,47 -30,48 -73,47!', 'leather:7a4c26', t=5, b=2.5); I('~-73,46 -30,47 4,46 37,45 73,46', 1.6, 'leather:34200e'); X('gown', 100, 115, D(G_, 0.92), t=5, b=3); I('-73,101 73,101', 1.6, D(G_, 1.45)); X('gown', 110, 115, D(G_, 0.42), t=5.5, b=2)
        P('~44,58! 60,56! 72,58! 71,80! 60,82! 45,79!', 'leather:6c4224', t=6.5, b=3); I('~46,60 60,58 70,60 69,78 60,80 47,77', 1.6, 'leather:b88c50', closed=True); S('~48,66 58,69 69,65', 5, 0.7, 0.8); S('~48,74 58,72 68,75', 5, 0.6, 0.8); P('~-73,58! -66,58! -67,80! -73,80!', 'leather:6c4224', t=6.4, b=2)
    SG = 'cloth:686a80'
    with belt(off=0.024): X('belt', 104, 130, SG, t=3, b=2.5); I('-200,105.6 200,105.6', 2, D(SG, 1.5)); I('-200,119 200,119', 1.8, D(SG, 0.5)); I('-200,121 200,121', 1, D(SG, 1.35)); [(P(f'{s*x-3.6},103 {s*x+3.6},103 {s*x+3.6},123 {s*x-3.6},123', D(SG, 1.12), t=6, b=2), I(f'{s*x-4},122.4 {s*x+4},122.4', 1.8, D(SG, 0.4)), I(f'{s*x-4},105 {s*x-4},122', 1.2, D(SG, 0.45))) for s in (1, -1) for x in (30, 70, 118, 164)]; stud(0, 112, 3.6, 'copper:b08050'); I('4,105 4,130', 1.4, D(SG, 0.45))
    YL = 'gold:d8b458'
    def tack(x, ys, w):   # (cord laced from stud to stud)
        for a, b in zip(ys, ys[1:]): l1(f'{x-w},{a} {x+w},{b}', 1.8, 'gold:a07c38'); l1(f'{x+w},{a} {x-w},{b}', 1.8, 'gold:a07c38')
        [stud(x + s * w, y, 3, YL) for y in ys for s in (1, -1)]
    with hips(): hb(SG); tack(106, (138, 152, 166), 7); tack(-106, (138, 152, 166), 7)
    with legs(): lb(SG, 21, 60, False); tack(36, (2, 15, 28), 8)
    B = 'leather:303236'
    with dwarfboots(flare=[(58, 0.03), (72, 0.06), (87, 0.095), (89, 0.012), (100, 0.004), (150, 0)]):
        X('boot', 60, 89, 'leather:3e4c50', t=4, b=4); P('~-66,68! 0,71 66,68! 66,76! 0,79 -66,76!', D(B, 1.3), t=5, b=2); I('~-66,72 0,75 66,72', 1.8, D(B, 1.5)); I('-66,88 66,88', 2.6, D(B, 0.4)); I('-66,85 66,85', 1.6, 'leather:50605f'); I('-66,61.4 66,61.4', 2.2, D(B, 1.4))
        X('boot', 89, 157, B, t=2.5); [S(f'~-66,{y} -20,{y+4} 20,{y+1} 66,{y}', 7, 0.5, 0.8) for y in (95, 104)]; creases(B); [S(q, 9, 0.5, 2.0) for q in ('~-34,126 0,119 34,126', '~-30,140 0,135 30,140')]; I('-66,151 66,151', 2.4, 'black:101012')

with suit('leather724', 'rogue'):   # a mountaineer: a laced charcoal waistcoat over blue, mauve sleeves bound in two bands, cuffs of staves like little barrels, patched mustard breeches
    CH, BL, MV, RU = 'cloth:3c4a46', 'cloth:2c567c', 'cloth:887684', 'leather:7c3028'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, BL, t=2); [S(f'~-200,{y} -100,{y+4} 0,{y} 100,{y+4} 200,{y}', 8, 0.4, 0.4) for y in (110, 118)]; P('~-200,-4! 200,-4! 200,105! 100,107 22,107! 14,100! 9,60 0,56! -9,60 -14,100! -22,107! -100,107 -200,105!', CH, t=4.5, b=3); I2('~200,105 100,107 22,107 14,100 9,60 0,56', 2.6, D(CH, 0.4)); I2('~200,101 100,103 25,103 18,98 13,62', 1.3, D(CH, 1.6)); [S2(q, 9, 0.4, 0.55) for q in ('~18,36 44,46 84,36', '~18,60 48,70 92,60', '~24,84 52,92 94,84', '~112,30 150,40 196,32', '~112,56 150,66 196,58', '~116,82 150,90 194,84')]; [Z2(q, 1.35, 9) for q in ('~22,18 62,16 62,40 26,44', '~128,18 180,18 172,50 136,50')]
        [(l1(f'-13,{y} 13,{y+8}', 2, 'cloth:6c8c94'), l1(f'13,{y} -13,{y+8}', 2, 'cloth:6c8c94')) for y in (68, 79, 90)]; [O2(14, y, 1.8, 'black:101414') for y in (68, 76, 87, 98)]
        P('~-13,-4! 13,-4! 0,14!', 'cloth:d3955e', t=5, b=1); ln('~16,-4 9,8 1,18', 3.4, D(CH, 1.4)); P2('~80,-4! 92,-4! 88,24 100,54! 90,58! 78,28!', RU, t=6, b=2.5); I2('~80,-4 78,28 90,58', 1.6, D(RU, 0.4)); P2('~122,-4! 110,-4! 110,26 104,54! 114,58! 122,26!', RU, t=6, b=2.5); I2('~122,-4 122,26 114,58', 1.6, D(RU, 0.4))
    co(CH, D(CH, 1.6))
    with sleeves(off=0.018, flare=[(-4, 0.004), (14, 0.022), (24, 0.004), (44, 0.012), (58, 0.004)]):
        X('arm', -4, 60, MV, t=2.5); [S(q, 9, 0.38, 0.4) for q in ('~4,6 34,14 68,6', '~-60,12 -30,20 -6,12', '~8,18 40,22 70,18')]; Z('~14,2 58,2 56,18 16,18', 1.2, 8); X('arm', 30, 41, D(CH, 1.45), t=5, b=3); [S(f'~{a},34 {a+20},36 {a+38},34', 4, 0.45, 0.5) for a in (-70, -30, 4, 34)]; [l1(q, 1.8, 'cloth:9cb4ac') for q in ('~20,32 37,36 56,39', '~20,39 37,35 56,32')]
        X('arm', 41, 52, 'cloth:6c3050', t=4, b=2.5); [S(f'~{a},45 {a+20},48 {a+38},45', 5, 0.4, 0.4) for a in (-70, -30, 4, 34)]; zag(38, 41, 53, 8, 'cloth:b49cb0', 5, 1.8); [I(f'-73,{y} 73,{y}', 1.8, D(MV, 0.4)) for y in (41, 52.4)]; [S(q, 7, 0.4, 0.4) for q in ('~4,52 34,55 68,51', '~-60,51 -30,55 -6,52')]
    GDR, ST, WD = 'gold:ac8a34', 'steel:7c8886', 'wood:9c6030'
    with bracers(off=0.03, flare=[(60, 0.05), (70, 0.045), (86, 0.028), (100, 0.012), (112, 0.006)]):
        X('fore', 60, 114, D(WD, 0.4), t=1.5)
        for i, x in enumerate(range(-73, 73, 18)): m = (WD, ST)[i % 2]; P(f'{x+1},72 {x+17},72 {x+16.4},104 {x+1.6},104', m, t=4.5, b=2.5); [I(f'~{x+k},74 {x+k+0.8},88 {x+k},103', 0.9, D(m, q)) for k, q in ((5, 0.65), (9, 1.3), (13, 0.7))]; I(f'{x+2.4},73 {x+2.4},103', 1.2, D(m, 1.45)); S(f'~{x+2},{80+i%3*5} {x+9},{83+i%3*5} {x+16},{80+i%3*5}', 5, 0.35, 0.3)
        X('fore', 60, 72, GDR, t=7, b=3.5); I('-73,61.4 73,61.4', 1.8, D(GDR, 1.6)); I('-73,71 73,71', 1.6, D(GDR, 0.35)); [S(f'~{x},{63+i%2*3} {x+9},{68-i%3} {x+18},{64+i%2*3}', 4, 0.7, 0.5) for i, x in enumerate(range(-72, 60, 15))]; [I(f'~{x},{65+i%3} {x+5},{67+i%2} {x+10},{65+i%3}', 1.4, 'leather:4c3410') for i, x in enumerate(range(-66, 66, 21))]
        rim('fore', 71, 77, 'leather:a8744c', 6, 1.4); rim('fore', 100, 107, 'leather:a8744c', 6.5, 1.4); X('fore', 107, 114, D(WD, 0.8), t=4, b=2)
    fingerless('leather:5c4c60')
    SB = 'cloth:3c5060'
    with belt():
        X('belt', 103, 139, SB, t=4, b=3); P('-200,103 200,103 200,110 -200,110', D(BL, 0.85), t=5.5, b=3); I('-200,110.6 200,110.6', 1.8, 'black:10181c'); I('-200,114 200,114', 1.6, D(SB, 1.6)); I('-200,132 200,132', 1.6, D(SB, 1.5)); rim('belt', 133, 139, D(SB, 0.85), 5); [(x_(x, 123, 5.4, 4.2, 'cloth:ccd8dc', 1.7), I(f'{x-7},123 {x+7},123', 1.3, 'cloth:98a8b0')) for x in range(-180, 200, 30)]
    MU = 'cloth:a08650'
    DK = 'leather:7c6020'
    def darts(x, y0, y1, n, w=6): P(f'{x-w-1},{y0} {x+w+1},{y0} {x+w+1},{y1} {x-w-1},{y1}', DK, t=2.6, b=1); zag(x, y0, y1, w * 0.8, D(MU, 1.15), n, 2.4); [I(f'{x+s*(w+1)},{y0} {x+s*(w+1)},{y1}', 1.4, D(MU, 0.45)) for s in (1, -1)]
    with hips(): hb(MU, False); darts(104, 128, 178, 7); darts(-104, 128, 178, 7); I('3,126 5,176', 1.4, D(MU, 0.5)); P2('~26,152! 48,149 70,153! 72,178! 28,178!', 'leather:76482c', t=5, b=3); I2('~27,178 26,152 48,149 70,153 72,178', 2, 'leather:3c2010'); [S2(q, 6, 1.4, 2.5) for q in ('~34,160 50,163 64,159', '~34,170 50,168 66,171')]
    with legs():
        lb(MU, 31, 88, False); darts(36, -4, 64, 10, 5); P('~-22,42! 0,40 24,43! 26,62 21,68! 2,66 -20,69! -24,58', 'leather:76482c', t=5, b=3); I('~-22,42 0,40 24,43 26,62 21,68 2,66 -20,69 -24,58', 2, 'leather:3c2010', closed=True); [S(q, 5, 0.4, 0.45) for q in ('~-16,50 2,53 18,50', '~-16,60 0,58 18,61')]
        for y, m in ((70, 'leather:b08c60'), (74, D(MU, 0.9)), (80, 'leather:64442c')): X('leg', y, y + 9, m, t=4 + (y - 70) * 0.05, b=2.5); I(f'-66,{y+0.8} 66,{y+0.8}', 1.4, D(m, 1.4))
    MO = 'leather:8c7238'
    with dwarfboots(flare=[(60, 0.012), (80, 0.014), (96, 0.006), (150, 0)]):
        X('boot', 66, 157, MO, t=2.5); X('boot', 66, 72, 'leather:8a6c46', t=5, b=2.5); I('-66,73 66,73', 2, D(MO, 0.35)); X('boot', 76, 95, 'leather:6c4a30', t=4, b=2.5); [I(f'~-66,{y} 0,{y+3} 66,{y}', 1.8, c) for y, c in ((77, 'leather:86703f'), (84, 'leather:342010'), (92, 'leather:86703f'))]; zag(36, 74, 97, 5, 'leather:a88850', 6, 1.8); creases(); [S(f'~-60,{y+5} 0,{y} 60,{y+5}', 8, 0.35, 0.45) for y in (103, 112)]
        P('~-50,133! 0,124 50,133! 50,140! 0,131 -50,140!', 'leather:4c5428', t=4, b=2); P('~-50,143! 0,134 50,143! 50,147! 0,139 -50,147!', D(MO, 1.05), t=4, b=2); X('boot', 149, 157, 'leather:3c3018', t=4, b=2); HEEL(MV)

# ── Barnil Stonepot and Theldurin the Lost: the same belt, bracers and boots ──────────────────────────────────────────────────────────────────────
HL, OG, PALE = 'leather:6c3c1e', 'leather:8a7438', 'cloth:d8c8a8'
def swirlbelt(m):
    """A soft belt of three rolls behind a great oval clasp of steel, whorled like a shell."""
    with belt(off=0.04):
        X('belt', 103, 139, m, t=4, b=3); [I(f'-200,{y} 200,{y}', w, c) for y, w, c in ((104.4, 2, D(m, 1.6)), (112, 2.4, D(m, 0.35)), (130, 2.4, D(m, 0.35)), (137.8, 1.8, D(m, 0.5)))]; P('-200,113 200,113 200,129 -200,129', 'leather:5a3a22', t=5, b=3.5); I('-200,114.6 200,114.6', 1.4, 'leather:946a40'); [S2(f'~{x},105 {x+14},109 {x+30},106', 5, 0.4, 0.5) for x in (40, 84, 130, 168)]; [stud(s * x, 121, 3.4) for s in (1, -1) for x in range(56, 200, 22)]
        STL = 'steel:9c9ca4'; O(0, 121, 34, STL, ry=20); [I(' '.join(['~' + f'{cx-rx},{121}'] + [f'{cx+rx*math.cos(a):.1f},{121+ry*math.sin(a):.1f}' for a in np.linspace(math.pi, 3 * math.pi, 15)[1:]]), w, c) for cx, rx, ry in ((0, 30, 17), (3, 23, 13), (6, 16, 9), (9, 9, 5)) for w, c in ((3.4, 'steel:44444c'), (1.3, 'steel:e4e4ec'))]; O(10, 121, 4, D(STL, 1.4), ry=2.8)
def spikedbracers():
    """A cuff laced within and, without, a spiked plate of brass full of studs."""
    with bracers(off=0.02, flare=[(64, 0.012), (80, 0.004), (98, 0.002), (113, 0.008)]):
        X('fore', 68, 115, HL, t=3.5, b=3); [S(f'~{a},{y} {a+20},{y+3} {a+40},{y}', 6, 0.4, 0.45) for a in (-70, -34, 4, 30) for y in (82, 98)]; Z('~-60,76 -14,76 -16,98 -58,98', 1.25, 8); rim('fore', 67, 75, 'gold:b08c44', 7, 1.5); rim('fore', 107, 115, 'gold:b08c44', 7, 1.5); I('-6,75 -6,107', 3, D(HL, 0.3)); stitch('-10,76 -10,106', PALE, 6, 1.4); stitch('-2,76 -2,106', PALE, 6, 1.4)
        P('~10,82! 24,81! 30,72! 37,81 46,72! 52,81! 66,82! 60,93 66,105! 50,104! 37,112! 24,104! 10,105! 16,93', 'leather:8c5426', t=6, b=3.5); I('~10,82 24,81 30,72 37,81 46,72 52,81 66,82 60,93 66,105 50,104 37,112 24,104 10,105 16,93', 2, 'gold:d8a858', closed=True); [(O(x, y, 4.2, 'steel:d0d0d4'), O(x - 1, y - 1.4, 1.5, WHT)) for x, y in ((22, 85), (52, 85), (37, 89), (22, 98), (52, 98), (37, 103))]
def stitchedboots(foot, sole, sewn, sleeve):
    """A soft turned-down top, two rows of points, laced in pale cord at the outside."""
    TP = 'leather:744424'
    with dwarfboots(flare=[(66, 0.036), (76, 0.034), (90, 0.012), (102, 0.004), (150, 0)]):
        X('boot', 70, 157, TP, t=2.5); P('~-66,70! 66,70! 66,81! 30,83 0,80 -30,84 -66,81!', OG, t=5, b=3.5); I('~66,81 30,83 0,80 -30,84 -66,81', 2.4, D(OG, 0.35)); I('-66,71.4 66,71.4', 2, D(OG, 1.45)); [S(f'~{x},72 {x+3},76 {x},80', 5, 0.4, 0.45) for x in range(-58, 66, 17)]
        for y in (92, 102): P(f'-66,{y-4} 66,{y-4} 66,{y} ' + ' '.join(f'{66-(k+0.5)*6:.1f},{y+(4 if k % 2 == 0 else 0)}' for k in range(22)) + f' -66,{y}', D(TP, 1.3), t=4.5, b=2); I(' '.join(f'{-66+k*6},{y+(0 if k % 2 == 0 else 4)+1}' for k in range(23)), 1.6, D(TP, 0.35))
        I('64,84 64,150', 1.6, D(TP, 0.45)); CD = 'gold:d8c078'; [l1(q, 0.9, CD, 0.7) for y in (72, 82) for q in (f'4,{y} 9.5,{y+9}', f'9.5,{y} 4,{y+9}')]
        X('boot', 104, 157, foot, t=3.2, b=2.5); I('-66,104.6 66,104.6', 2, D(foot, 0.4)); creases(foot); [S(f'~-46,{y+4} 0,{y} 46,{y+4}', 7, 0.4, 0.5) for y in (130, 138)]
        if sewn: [(I(f'~{-44},{y+8} 0,{y} 44,{y+8}', 2, D(foot, 0.35)), [O(x, y + 8 * (abs(x) / 44) ** 1.6 + 3, 1.9, PALE) for x in range(-40, 44, 11)]) for y in (114, 128)]; [ln(q, 2, 'cloth:c89868') for q in ('~-30,108 0,118 30,128', '~30,108 0,118 -30,128')]
        X('boot', 146, 157, sole, t=5, b=3); I('-66,146.6 66,146.6', 1.8, D(sole, 0.4)); HEEL(sleeve)
FURC = 'cloth:d4bc94'
with suit('leather729', 'rogue'):   # Barnil Stonepot: a leather cap edged in white fur, a jerkin buckled before and behind, sleeves bound over fur, short breeches, bare knees
    JK, SKN = 'leather:6e4222', 'cloth:e6b896'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, JK, t=2.5); Z('~-206,92 206,92 206,130 -206,130', 0.72, 12); [S2(q, 9, 0.4, 0.45) for q in ('~18,36 44,42 80,34', '~20,96 52,104 92,96', '~112,96 150,104 194,98')]; [Z2(q, 1.3, 9) for q in ('~22,22 62,20 62,44 26,48', '~130,26 178,30 172,58 138,54')]; I('0,14 0,124', 2, D(JK, 0.35)); [x_(0, y, 3, 3, 'gold:d8b868', 1.5) for y in (92, 104, 114)]
        P2('~0,14! 20,4 30,-4! 96,-4! 92,16 70,26! 44,20 20,30! 0,34!', OG, t=5.5, b=3); I2('~92,16 70,26 44,20 20,30 0,34', 2.2, D(OG, 0.35)); I2('~92,13 70,22 44,16 20,26 0,30', 1.3, D(OG, 1.5)); [stud(s * x, y, 3) for s in (1, -1) for x, y in ((24, 20), (56, 14), (80, 14))]
        P2('~200,14! 150,4 104,-4! 108,20 118,46! 132,34 152,22 176,18 200,24!', OG, t=5.5, b=3); I2('~108,20 118,46 132,34 152,22 176,18 200,24', 2.2, D(OG, 0.35)); [S2(q, 6, 0.4, 0.5) for q in ('~112,8 124,24 122,38', '~140,8 142,18 134,28')]; S('200,30 200,58', 6, 0.6, 0.5)
        def harness(k, a, z):   # (a band across, sewn at both edges, a strap down to an open steel buckle each side)
            f = lambda x: k + (x if k == 0 else -x); g_ = lambda q: ' '.join(('~' if p[0] == '~' else '') + (lambda u, v: f'{f(float(u)):g},{v}')(*p.lstrip('~').split(',')) for p in q.split())
            for s in (1, -1):
                h_ = lambda q: g_(q) if s == 1 else neg(g_(q)); q0 = h_('~0,66 34,72 64,64 98,68'); I(q0, 14, D(JK, 0.8)); I(h_('~0,59 34,65 64,57 98,61'), 1.8, D(JK, 0.3)); I(h_('~0,74 34,80 64,72 98,76'), 1.8, D(JK, 0.3)); stitch(h_('~0,61.5 34,67.5 64,59.5 98,63.5'), 'leather:c88c50', 5, 1.2); stitch(h_('~0,72 34,78 64,70 98,74'), 'leather:c88c50', 5, 1.2)
                l1(h_('~46,44 50,56 58,72'), 6, 'leather:a0602c'); stud(f(48) * s, 47, 2.6); frames(*sorted((s * f(44), s * f(66))), 64, 76, 'steel:c4c8d0', 3.2)
            [stud(k, y, 3.4) for y in (58, 78)]
        harness(0, 0, 0); harness(200, 0, 0)
    co(OG, D(OG, 1.5))
    with sleeves(off=0.018, flare=[(-4, 0.006), (12, 0.026), (24, 0.004), (36, 0.02), (50, 0.012)]):
        X('arm', -4, 60, D(JK, 0.95), t=2.5); Z('~10,2 62,2 58,22 14,22', 1.25, 8)
        g = np.random.default_rng(8); [P(f'~{x-2.4:.1f},-4! {x+2.4:.1f},-4! {x+1.4+d:.1f},{l*0.6:.1f} {x+d*2:.1f},{l:.1f}!', D(FURC, k), t=4 + i % 2 * 0.7, b=1.5) for i, x in enumerate(np.arange(-70, 73, 5.2)) for d, l, k in ((g.uniform(-1.5, 1.5), g.uniform(18, 30), g.uniform(0.75, 1.1)),)]
        X('arm', 32, 38, 'leather:4c2618', t=6, b=3); I('-73,31 73,31', 1.8, D(OG, 1.3)); X('arm', 37, 48, FURC, t=4, b=2, pat=('fur', 5)); zig(47, 6, FURC, 22, -73, 73, 6, 4, t=4.4, pat=('fur', 5)); [I(f'~{x},39 {x+1.5},46', 1, D(FURC, 0.55)) for x in range(-70, 73, 7)]; [(P(f'{x},36 {x+7},36 {x+7},54 {x},54', OG, t=6.5, b=2.5), I(f'{x+1},37 {x+1},53', 1.1, D(OG, 1.5))) for x in (22, 40)]; rim('arm', 52, 60, OG, 6.5, 1.5); I('-73,51.4 73,51.4', 1.8, D(JK, 0.3))
    spikedbracers(); swirlbelt(D(OG, 0.9))
    BR = 'leather:7e5030'
    with hips(): hb(BR); P('-200,160 200,160 200,180 -200,180', SKN, t=3, b=0.5); X('torso', 154, 163, D(BR, 0.8), t=5, b=2.5); I('-200,154.6 200,154.6', 1.6, D(BR, 0.4)); I('-200,157 200,157', 1, D(BR, 1.4)); P2('~92,124! 116,124! 116,154! 92,154!', D(BR, 0.7), t=2.4, b=1); [S2(f'~90,{y} 104,{y+3} 118,{y}', 5, 0.7, 0.8) for y in range(130, 154, 8)]
    with legs(off=0.012):
        X('leg', 24, 78, SKN, t=0.5, b=0.5); Z('~-22,38 0,34 22,38 20,52 -20,52', 0.82, 6); [S(q, 6, 0.3, 0.25) for q in ('~-20,36 0,32 20,36', '~-16,48 0,51 16,48')]
        X('leg', -4, 27, BR, t=3, b=2.5); wr('leg', 0, 18, 4, 9); P('26,-4 44,-4 44,20 26,20', D(BR, 0.7), t=3.4, b=1); [S(f'~24,{y} 35,{y+3} 46,{y}', 5, 0.7, 0.8) for y in (0, 7, 14)]; X('leg', 20, 28, D(BR, 0.75), t=4.4, b=2.5); I('-66,20.4 66,20.4', 1.6, D(BR, 0.35)); I('-66,22.6 66,22.6', 1, D(BR, 1.4))
    stitchedboots('leather:4c3c2a', D('leather:4c3c2a', 0.8), False, 'leather:6e5a3c')
    CP = 'leather:a86830'; HF = 'cloth:dcd8cc'
    with helm(off=0.026, bulge=lambda x, y: CAP(0.045, 30)(x, y) + 0.016 * np.exp(-((y - 104) / 12) ** 2)):
        P2('~118,100! 176,100! 172,170 160,212! 134,216! 124,170!', HF, t=3, b=2, pat=('fur', 7)); [S2(q, 7, 0.3, 0.3) for q in ('~128,120 140,160 142,206', '~164,120 158,160 152,206')]
        X('head', -4, 104, CP, t=3, b=3); Z('~-300,70 300,70 300,104 -300,104', 0.75, 9); [S2(q, 11, 0.5, 0.5) for q in ('~10,30 60,50 110,40', '~0,58 60,72 130,60', '~130,26 170,52 230,36', '~150,70 210,80 280,66', '~230,40 260,60 294,50')]; [ln(q, 2.6, 'leather:6c3410') for q in ('~96,0 112,40 104,90', '~124,96 150,44 190,44 210,96', '~0,40 60,34 96,20')]; [Z2(q, 1.35, 9) for q in ('~30,26 80,26 80,60 30,60', '~140,56 190,56 190,90 146,90')]
        P('~-300,94! -200,95 -100,92 0,88 100,92 200,95 300,94! 300,114! 200,116 100,113 0,108 -100,113 -200,116 -300,114!', HF, t=8, b=4, pat=('fur', 7)); zig(112, 6, HF, 60, -300, 300, 5, 2, t=6, pat=('fur', 6)); [I(f'~{x},96 {x+3},110', 1.2, D(HF, 0.72)) for x in range(-290, 292, 11)]

with suit('leather732', 'rogue'):   # Theldurin the Lost: faded overalls over charcoal sleeves, patched knees, the rest as Barnil's
    OV, SLV = 'cloth:8c8a70', 'cloth:5c5a50'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, D(SLV, 0.95), t=2.2); P2('~14,-4! 30,-4! 34,24! 0,36! 0,22!', 'leather:a88c60', t=4, b=2.5); I2('~30,-4 34,24 0,36', 2, D(OV, 0.4)); P('~-13,-4! 13,-4! 0,20!', 'cloth:b06a44', t=3, b=1)
        P('~-54,42! -28,34 0,42 28,34 54,42! 66,64 100,78! 100,126! -100,126! -100,78! -66,64', OV, t=5, b=4); I('~-100,78 -66,64 -54,42 -28,34 0,42 28,34 54,42 66,64 100,78', 2.6, D(OV, 0.42)); [S(q, 10, 0.4, 0.5) for q in ('~-54,66 0,80 54,66', '~-70,88 0,100 70,88', '~-80,106 0,116 80,106', '~-46,46 -30,66 -36,96', '~46,46 30,66 36,96')]; Z('~-36,44 36,44 32,70 -32,70', 1.25, 9)
        P2('~32,-4! 50,-4! 58,30 55,54! 45,68! 35,54! 39,30', D(OV, 0.95), t=7, b=3); I2('~32,-4 39,30 35,54 45,68 55,54 58,30 50,-4', 1.7, D(OV, 0.4)); [stud(s * 45, 55, 4.4, 'gold:d8c078') for s in (1, -1)]
        P2('~200,34! 176,30 156,38! 148,60 100,78! 100,126! 200,126!', OV, t=5, b=4); I2('~200,34 176,30 156,38 148,60 100,78', 2.4, D(OV, 0.42)); [S2(q, 9, 0.4, 0.5) for q in ('~196,54 170,62 140,72', '~198,76 160,84 120,90', '~198,98 160,106 112,104')]; Z2('~196,38 164,42 160,64 196,66', 1.25, 8); P2('~152,-4! 168,-4! 168,34! 154,38!', D(OV, 0.95), t=6.5, b=3); [[l1(f'~{s*161},30 {s*(161+d)},42 {s*(161+d*1.4)},54', 2, 'gold:c8a860') for d in (-7, 0, 6)] for s in (1, -1)]
    with sleeves(off=0.018, flare=[(-4, 0.012), (16, 0.014), (46, 0.006)]): X('arm', -4, 55, SLV, t=2.5); [S(q, 9, 0.38, 0.45) for q in ('~4,8 34,16 68,8', '~-60,14 -30,22 -6,14', '~8,28 38,34 70,28', '~-62,36 -30,42 -4,36', '~6,44 36,48 68,44')]; Z('~14,2 58,2 56,24 16,24', 1.22, 9); I('-73,53.4 73,53.4', 2.4, D(SLV, 0.45)); I('-73,50 73,50', 1, D(SLV, 1.4))
    spikedbracers(); swirlbelt('leather:7c5c38')
    with hips(): hb('cloth:908a78'); P2('~28,153! 48,150 70,153! 71,175! 50,173 28,176!', 'cloth:586878', t=5, b=3); I2('~28,153 48,150 70,153 71,175 50,173 28,176 28,153', 2, 'cloth:2c343c'); stitch('~31,155.5 48,153 67,156 68,172 50,170 31,173 31,156', 'cloth:a8b4c0', 4.4, 1); stitch('~-31,155.5 -48,153 -67,156 -68,172 -50,170 -31,173 -31,156', 'cloth:a8b4c0', 4.4, 1)
    with legs():
        lb('cloth:908a78', 14, 60, True); P('~-24,30! 0,28 24,31! 26,48 22,58! 0,56 -22,58! -26,44', 'cloth:586878', t=5, b=3); I('~-24,30 0,28 24,31 26,48 22,58 0,56 -22,58 -26,44', 2, 'cloth:2c343c', closed=True); stitch('~-21,33 0,31 21,34 23,48 20,55 0,53 -19,55 -23,44 -21,33', 'cloth:a8b4c0', 4.4, 1); [S(q, 6, 0.45, 0.45) for q in ('~-16,38 0,42 18,38', '~-16,48 4,45 18,50')]; P('18,-4 40,-4 40,3 18,3', D('cloth:908a78', 0.9), t=3, b=1)
    stitchedboots('leather:6e4022', 'gold:a8882c', True, 'cloth:5c5a50')

# ── Ragged John ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def cloak(m, hem, top, mid=None):
    """A cloak down his back, wider to its foot."""
    return form('0.19,1.33,-0.24 0.10,1.36,-0.29 0,1.37,-0.31 -0.10,1.36,-0.29 -0.19,1.33,-0.24', '0.23,1.08,-0.36 0.11,1.08,-0.39 0,1.08,-0.40 -0.11,1.08,-0.39 -0.23,1.08,-0.36', '0.28,0.70,-0.41 0.14,0.70,-0.44 0,0.70,-0.43 -0.14,0.70,-0.44 -0.28,0.70,-0.41', '0.36,0.24,-0.47 0.18,0.24,-0.51 0,0.24,-0.49 -0.18,0.24,-0.51 -0.36,0.24,-0.47', slot='chest', on='chest', both=False, thick=0.018, step=(8, 8))
ALL = '~-50,0! 50,0! 50,80! -50,80!'; FULL = '-47,0 47,0 47,77 -47,77'
def kneeskin(sk): 
    with legs(off=0.004): X('leg', 24, 78, sk, t=0.5, b=0.5); Z('~-22,58 0,52 22,58 20,74 -20,74', 0.82, 6)
with suit('leather733', 'rogue'):   # an eyepatch, ochre shoulders in two folds, a harness over a mustard shirt, tools hung round his belt, ragged shorts, black gauntlets
    MS, HN, OC, DB = 'cloth:8e8048', 'leather:454b54', 'leather:a8904c', 'leather:4c3416'
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, MS, t=2.5); Z('~-206,96 206,96 206,130 -206,130', 0.7, 10); [S2(q, 9, 0.45, 0.55) for q in ('~18,34 44,42 74,34', '~14,56 44,66 74,58', '~18,76 50,84 90,76', '~112,40 150,52 196,42', '~118,66 150,74 196,66')]; [Z2(q, 1.28, 9) for q in ('~22,18 62,16 62,44 26,50', '~132,16 180,16 172,58 140,54')]; S('200,14 200,60', 7, 0.5, 0.5)
        P('~-14,-4! 14,-4! 0,14!', 'cloth:b67d5a', t=3, b=1); ln('~16,-4 9,8 1,17', 3, D(MS, 0.7)); P2('~70,-4! 86,-4! 82,26 96,54! 104,84! 92,84! 78,50 68,26!', HN, t=6, b=3); I2('~70,-4 68,26 78,50 92,84', 1.8, D(HN, 0.4)); I2('~73,-2 71,26 81,50 94,82', 1, D(HN, 1.7)); P2('~130,-4! 116,-4! 118,28 106,54! 104,84! 112,84! 118,56 132,28!', HN, t=6, b=3); I2('~130,-4 132,28 118,56 112,84', 1.8, D(HN, 0.4)); [stud(s * 76, y, 3.6) for s in (1, -1) for y in (14, 26)]
        P('~-200,84! -100,82 0,86 100,82 200,84! 200,95! 100,93 0,97 -100,93 -200,95!', HN, t=6.5, b=3); [I(f'~-200,{y} -100,{y-2} 0,{y+2} 100,{y-2} 200,{y}', w, c) for y, w, c in ((85.4, 1.4, D(HN, 1.8)), (94, 1.8, D(HN, 0.4)))]; frames(28, 46, 83, 98, SV, 2.8); frames(-46, -28, 83, 98, SV, 2.8); [P2(f'~{x},95! {x+11},95! {x+11},126! {x},126!', HN, t=5, b=2.5) for x in (54, 150)]; [O2(x, 89.5, 1.7, 'black:101214') for x in (64, 76, 88, 124, 140)]
    with belt(off=0.034):
        X('belt', 103, 139, HN, t=4, b=3); [I(f'-200,{y} 200,{y}', w, c) for y, w, c in ((104.6, 2, D(HN, 1.8)), (113, 2.2, D(HN, 0.35)), (137.6, 1.8, D(HN, 0.4)))]; P('-200,115 200,115 200,137 -200,137', D(HN, 0.62), t=4.4, b=2)
        for c0 in (0, 104, -104, 200, -200):
            for i, x in enumerate(range(-30, 31, 10)):
                if abs(c0 + x) > 199: continue
                P(f'~{c0+x-2.6},117! {c0+x+2.6},117! {c0+x+2},126 {c0+x},{136-abs(x)*0.08:.1f}! {c0+x-2},126', ('steel:d0d2d4', 'steel:a0a2a8')[i % 2], t=7, b=2, dome=True); ring(c0 + x, 117, 2.8, SV, 1.6)
        frames(-13, 13, 109, 127, 'steel:c4c6cc', 3.4)
    SO = 'leather:46442e'
    SKJ = 'cloth:b67d5a'
    with hips():
        X('torso', 160, 178, SKJ, t=1, b=0.5); X('torso', 116, 160, SO, t=3); zig(159, 9, SO, 26, h=8, seed=5, t=3); I('0,130 2,164', 1.8, D(SO, 0.4)); [S2(q, 9, 1.0, 1.6) for q in ('~6,150 30,142 60,146', '~10,160 34,154 60,158', '~150,146 174,152 196,146')]
        P2('~66,118! 78,118! 74,150! 90,158! 84,164! 62,156!', HN, t=6, b=2.5); [frames(*sorted((s * 60, s * 78)), 136, 149, SV, 3) for s in (1, -1)]; P2('~34,152! 62,154! 62,160! 34,158!', HN, t=5.5, b=2)
        [P2(f'~{x-4},{y}! {x+4},{y}! {x+3+d},{y+9} {x+d*2},{y+15}!', ('steel:c0c0b8', 'steel:84867c', 'steel:a4a698')[(i + j) % 3], t=5 + j % 2, b=2) for j, y in enumerate((126, 135, 144)) for i, (x, d) in enumerate(((92, -2), (99, 0), (106, 1), (113, 2)))]
    kneeskin(SKJ); blackboots()
    BG = 'leather:2c2a2c'
    with gloves(off=0.018, flare=[(60, 0.045), (76, 0.038), (94, 0.012), (106, 0.002), (170, 0)]):
        X('hand', 96, 173, BG, t=2.5); G_m = 'black:0c0c0e'; [(S(f'{x},136 {x},172', 6, 0.7, 1.4), I(f'{x},136 {x},172', 1.8, G_m)) for x in (-10, 13, 37, 60)]; [S(q, 7, 0.6, 1.8) for q in ('~4,118 36,124 68,118', '~-60,116 -30,122 -8,116')]; Z('~14,112 60,112 58,132 16,132', 1.5, 7)
        X('hand', 60, 98, D(BG, 0.9), t=4, b=3); I('-73,61.4 73,61.4', 2.2, 'leather:8a6c4c'); [I(f'-73,{y} 73,{y}', w, c) for y, w, c in ((74, 1.8, 'leather:6c5238'), (90, 1.4, 'leather:5c4838'), (97.4, 2, G_m))]; [S(f'~{a},{y} {a+20},{y+3} {a+40},{y}', 6, 0.6, 1.8) for a in (-70, -34, 4, 30) for y in (68, 82)]; [stitch(f'{x},62 {x},96', 'steel:a8a8a8', 6, 1.4) for x in (-4, -40, 66)]; [P(f'~8,{y}! 66,{y}! 66,{y+8}! 8,{y+8}!', D(BG, 1.5), t=5.5, b=2) for y in (64, 79)]; frames(26, 50, 61, 75, SV, 3.4); frames(28, 48, 77, 89, SV, 3)
    def slab(y0): [I(f'~-50,{y} 0,{y+1} 50,{y}', w, c) for y, w, c in ((y0, 2.4, D(OC, 0.4)), (y0 + 2.4, 1.6, D(OC, 1.45)), (74.6, 2, D(OC, 0.5)))]; S(f'~-46,{y0+7} 0,{y0+8} 46,{y0+7}', 6, 0.4, 0.5)
    with form(ar(0.44, 1.37, 1.11, 0.25, sq=0.75), ar(0.55, 1.33, 1.08, 0.265, sq=0.75), ar(0.625, 1.23, 1.05, 0.255, sq=0.8), ar(0.645, 1.15, 1.02, 0.25, sq=0.8), thick=0.024): P(FULL, OC, t=5, b=5); Z('~-22,14 22,14 22,48 -22,48', 1.3, 9); [S(q, 9, 0.5, 0.5) for q in ('~-40,20 -26,34 -30,54', '~40,20 26,34 30,54')]; slab(58)
    with form(ar(0.17, 1.50, 1.12, 0.23, 0.03, sq=0.8), ar(0.30, 1.53, 1.10, 0.285, 0.03, sq=0.75), ar(0.45, 1.49, 1.15, 0.29, 0.02, sq=0.72), ar(0.59, 1.40, 1.15, 0.275, sq=0.75), ar(0.63, 1.31, 1.13, 0.27, sq=0.78), thick=0.028):
        P(FULL, OC, t=5, b=5); Z('~-22,36 22,36 24,56 -24,56', 1.3, 8); [S(q, 9, 0.5, 0.5) for q in ('~-40,38 -24,46 -28,58', '~40,38 24,46 28,58')]; slab(63); P('~-46,7! 46,7! 46,31! 0,29 -46,31!', DB, t=5.6, b=3); I('~-46,7 46,7 46,31 0,29 -46,31 -46,7', 2, D(DB, 0.5)); I('~-48,33 0,31 48,33', 1.8, D(OC, 1.4)); [(O(s * x, y, 3, 'steel:50504c', ry=4.4), O(s * x, y - 0.6, 1.7, 'steel:e0dcd0', ry=2.6)) for s in (1, -1) for x, y in ((38, 14), (30, 22), (18, 15))]; Z('~-46,8 46,8 46,16 -46,16', 1.4, 4); scr(-44, 36, 40, 74, OC, 7, 3)
    with helm(off=0.009, bulge=lambda x, y: 0.03 * np.exp(-((x + 36) / 26) ** 2 - ((y - 146) / 20) ** 2) + 0.004 * np.clip((np.abs(x) - 110) / 60, 0, 1) - 0.03 * np.exp(-((np.abs(x) - 95) / 32) ** 2)):
        PT = 'leather:4c3826'; [I(q, w, c) for q in ('~-54,136 -90,122 -147,112 -220,112 -294,116', '~-20,132 20,112 70,100 147,104 220,112 294,116') for w, c in ((10, D(PT, 0.45)),)]; [P(q, PT, t=4, b=2) for q in ('~-52,131! -90,117 -147,107 -220,107 -295,111! -295,120! -220,117 -147,117 -90,127 -54,141!', '~-22,128! 20,107 70,95 147,99 220,107 295,111! 295,120! 220,117 147,109 70,105 20,117 -18,138!')]; P('~-62,134! -40,126 -14,132! -10,146 -20,160 -38,167 -56,160 -66,146', D(PT, 0.8), t=8, b=5, dome=True); I('~-60,136 -40,128 -16,134 -12,146 -21,158 -38,164 -54,158 -63,146', 2, D(PT, 1.5), closed=True); S('~-54,142 -38,150 -20,142', 7, 0.4, 0.8)

# ── The Wildhammers ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
SKW = 'cloth:c88a62'
def knotband(y0, y1):
    """A bronze arm ring worked in knots, on a bare arm."""
    BZ = 'gold:7c6034'; X('arm', y0, y1, 'leather:2c2214', t=5, b=3); [I(f'-73,{y} 73,{y}', 2.6, BZ) for y in (y0 + 1.4, y1 - 1.4)]; ym = (y0 + y1) / 2; [l1(f'~{x-7},{ym+2.6} {x-3},{ym-2.6} {x+3},{ym+2.6} {x+7},{ym-2.6}', 1.8, BZ) for x in range(-66, 73, 14)]
def furband(w, y0, y1, m, seed, t=7):
    """A cuff of fur, its foot uneven."""
    X(w, y0, y1, m, t=t, b=5, pat=('fur', 7)); zig(y1 - 1, 5, m, int(W[w] / 4), -W[w], W[w], 5, seed, t=t - 1, pat=('fur', 6)); [I(f'~{x},{y0+1} {x+2.5},{(y0+y1)/2} {x+1},{y1+1}', 1.2, D(m, (0.5, 1.5)[i % 2])) for i, x in enumerate(np.arange(-W[w] + 3, W[w], 5.5))]
def feathers(y0, x0, x1, step, long, ms, seed, t=5, w=0.62):
    """A row of ragged feathers, each dark at its edge, a quill down it."""
    g = np.random.default_rng(seed)
    for i, x in enumerate(np.arange(x0, x1 + 0.1, step)): l = long * g.uniform(0.85, 1.15); d = g.uniform(-2, 2); h = step * w; m = ms[int(g.integers(len(ms)))]; q = f'~{x-h:.1f},{y0}! {x+h:.1f},{y0}! {x+h*0.9+d:.1f},{y0+l*0.6:.1f} {x+d*1.6:.1f},{y0+l:.1f}! {x-h*0.9+d:.1f},{y0+l*0.6:.1f}'; P(q, m, t=t + i % 2, b=3); I(f'~{x+h:.1f},{y0+2} {x+h*0.9+d:.1f},{y0+l*0.6:.1f} {x+d*1.6:.1f},{y0+l:.1f} {x-h*0.9+d:.1f},{y0+l*0.6:.1f}', 1.5, D(m, 0.3)); I(f'~{x:.1f},{y0+2} {x+d:.1f},{y0+l*0.55:.1f} {x+d*1.5:.1f},{y0+l*0.85:.1f}', 1.2, D(m, 1.7)); Z(f'~{x-h:.1f},{y0} {x+h:.1f},{y0} {x+h:.1f},{y0+l*0.25:.1f} {x-h:.1f},{y0+l*0.25:.1f}', 0.6, 2.5)
with suit('plate727', 'knight'):   # Falstad: a winged circlet of silver and gold, shoulders of gryphon feathers, tooled leather over bare arms, studded breeches, violet boots furred at both ends
    LT, VI, GDF, SVF = 'leather:6c4c2c', 'cloth:5a58a0', 'gold:d4c078', 'steel:b4bcd4'
    FE = ['leather:8c6424', 'leather:7a5420', 'leather:a07830', 'leather:6a4a1e']
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, SKW, t=1); P('~-200,30! -170,20 -140,26! -110,14 -92,20! -70,18 -40,30 0,36! 40,30 70,18 92,20! 110,14 140,26! 170,20 200,30! 200,126! -200,126!', LT, t=4.5, b=3); q = '~-200,30 -170,20 -140,26 -110,14 -92,20 -70,18 -40,30 0,36 40,30 70,18 92,20 110,14 140,26 170,20 200,30'; I(q, 3.4, D(LT, 0.4)); I(q, 1.8, 'gold:a08448')
        [(I(f'~{x},34 {x+2},80 {x},124', 2.6, D(LT, 0.4)), I(f'~{x+2.4},34 {x+4.4},80 {x+2.4},124', 1.2, D(LT, 1.6))) for x in list(range(-192, -100, 13)) + list(range(108, 200, 13)) + [-82, -66, -14, 0, 14, 66, 82]]; [S2(q, 8, 0.45, 0.5) for q in ('~20,60 44,66 90,58', '~20,100 50,106 92,98', '~112,64 150,70 196,62', '~112,100 150,106 196,98')]
        P2('~34,52! 46,46 56,56! 60,84 48,112! 34,120! 40,96 28,76!', 'cloth:a8a090', t=5, b=4); [I2(q, 1.6, 'cloth:5c564c') for q in ('~52,56 46,80 38,114', '~44,54 38,72 42,94', '~56,70 50,92 42,110')]; [I2(q, 1.2, 'cloth:e4dcc8') for q in ('~48,54 43,76 38,104',)]
        P2('~120,-4! 144,-4! 146,54! 138,62! 118,60!', D(LT, 1.15), t=7, b=3); I2('~120,-4 118,60 138,62 146,54 144,-4', 2.4, 'gold:a4906c'); [(P2(f'{x-7},{y-7} {x+7},{y-7} {x+7},{y+7} {x-7},{y+7}', 'steel:9c9488', t=9, b=5, dome=True), I2(f'{x-7},{y-7} {x+7},{y+7}', 1, 'steel:d8d4cc'), I2(f'{x+7},{y-7} {x-7},{y+7}', 1, 'steel:5c5850')) for x, y in ((132, 48),)]
    with sleeves(off=0.006): knotband(37, 49)
    with bracers(off=0.022, flare=[(62, 0.016), (82, 0.012), (100, 0.004), (113, 0.01)]):
        X('fore', 62, 115, LT, t=3.5, b=3); [(X('fore', y, y + 5, D(LT, 1.3), t=6, b=2.5), I(f'-73,{y+5.4} 73,{y+5.4}', 1.6, D(LT, 0.35))) for y in (62, 69)]; X('fore', 77, 101, D(LT, 0.85), t=4.5, b=2.5); [(P(f'{x-10},79 {x+10},79 {x+10},99 {x-10},99', 'steel:4c4844', t=6, b=2), P(f'{x},80.5 {x+8.5},89 {x},97.5 {x-8.5},89', 'steel:a8a4a0', t=11, b=7, dome=True), I(f'{x},81 {x-8},89', 1.2, 'steel:e8e4e0'), I(f'{x},97 {x+8},89', 1.2, 'steel:5c5854')) for x in (-50, -8, 37)]; X('fore', 103, 115, 'leather:3c2c18', t=6, b=2.5); [I(f'-73,{y} 73,{y}', 2, 'gold:94784c') for y in (103.8, 114)]; [l1(f'~{x-6},111 {x-2},106.4 {x+2},111 {x+6},106.4', 1.6, 'gold:94784c') for x in range(-66, 73, 12)]
    with belt(off=0.034):
        X('belt', 103, 139, 'cloth:3c4ca8', t=4, b=3); [X('belt', y, y + 5, 'cloth:c4ccec', t=6, b=2.5) for y in (105, 120)]; X('belt', 111, 118, 'leather:1c1a28', t=4.4, b=1.5); [P2(f'~{x},112! {x+13},112! {x+10},117! {x+3},117!', 'leather:7c4c48', t=5, b=1.5) for x in range(30, 196, 28)]; [I(f'-200,{y} 200,{y}', 1.6, c) for y, c in ((104, 'cloth:7c8cd0'), (130, 'cloth:24308c'), (137.6, 'cloth:141c50'))]; S('-200,130 200,130', 7, 0.5, 0.6)
        O(0, 121, 19, 'gold:b8a058', ry=17); O(0, 121, 15, 'gem:1c8c34', set='black:10180c', ry=13); I('~-8,115 0,112 8,115', 2, 'gem:a0f0a0')
    YB, TP, TN = 'leather:a08a3c', 'gold:c4a42c', 'leather:9a6a3c'
    with hips():
        X('torso', 114, 178, YB, t=2); [S2(q, 9, 1.0, 1.6) for q in ('~6,150 26,144 44,148', '~6,164 24,160 40,166', '~150,150 172,158 196,152')]; P2('~52,136! 84,130! 86,178! 44,178! 46,152!', TN, t=2.6, b=1.5); [S2(q, 8, 1.4, 2) for q in ('~52,146 68,150 82,144', '~50,158 68,162 84,156', '~50,170 68,173 84,168')]; [(I2(q, 9, D(TP, 0.45)), I2(q, 6.4, TP), I2(q, 1.4, D(TP, 1.5))) for q in ('~22,122 40,132 48,152 42,178', '~118,122 94,132 88,152 90,178')]; [O2(x, y, 2.4, 'steel:e4e0c8') for x, y in ((27, 125), (40, 133), (47, 148), (44, 164), (110, 126), (94, 134), (88, 152), (89, 168))]
    with legs(off=0.008): X('leg', 24, 74, TN, t=1.5); wr('leg', 56, 72, 4, 3)
    FB = 'leather:7c5c28'
    with dwarfboots(flare=[(60, 0.022), (74, 0.03), (94, 0.022), (108, 0.02), (113, 0.0), (150, 0)]):
        X('boot', 64, 104, VI, t=3, b=3); [I(f'~-66,{y} 0,{y+3} 66,{y}', w, c) for y, w, c in ((84, 4, 'cloth:8c88c8'), (90, 3, D(VI, 0.6)), (95, 3, 'cloth:34308c'))]; feathers(62, -62, 64, 11, 17, FE, 4, 5); feathers(98, -62, 64, 11, 13, FE, 9, 5); I('-66,63 66,63', 2.4, D(FB, 0.5)); BF = 'leather:5c4c34'; P('~-66,108! 0,102 66,108! 66,157! -66,157!', BF, t=2, b=2, only=None) if 0 else X('boot', 112, 157, BF, t=2.5); creases(BF); [S(f'~-46,{y+5} 0,{y} 46,{y+5}', 8, 0.4, 0.8) for y in (122, 134)]; I('-66,151 66,151', 2.4, D(BF, 0.4))
    # (his shoulders: feathers in two tiers off a violet band, a green stone lying on top)
    with form(ar(0.48, 1.38, 1.22, 0.25, sq=0.75), ar(0.60, 1.34, 1.20, 0.255, sq=0.75), ar(0.70, 1.26, 1.15, 0.245, sq=0.8), ar(0.74, 1.18, 1.11, 0.24, sq=0.8), thick=0.024): P('~-50,0! 50,0! 50,54! -50,54!', D(FE[3], 0.7), t=3, b=3); feathers(4, -44, 45, 11, 40, FE, 2, 4); feathers(34, -46, 47, 10.5, 40, FE, 3, 6); I('~-14,2 0,8 14,2', 3, VI)
    with form(ar(0.16, 1.49, 1.10, 0.225, 0.03, sq=0.8), ar(0.32, 1.53, 1.18, 0.275, 0.03, sq=0.75), ar(0.50, 1.48, 1.24, 0.28, 0.02, sq=0.72), ar(0.65, 1.38, 1.23, 0.27, sq=0.78), ar(0.70, 1.29, 1.20, 0.26, sq=0.8), thick=0.028):
        P('~-50,0! 50,0! 50,60! -50,60!', D(FE[3], 0.7), t=3, b=3); feathers(12, -45, 46, 11, 32, FE, 5, 4); feathers(28, -46, 47, 10.5, 32, FE, 6, 5.4); feathers(46, -45, 46, 10, 32, FE, 7, 7); P('~-50,-3! 50,-3! 50,13! 0,11 -50,13!', VI, t=8, b=4); [I(f'~-50,{y} 0,{y-1} 50,{y}', w, c) for y, w, c in ((-1.6, 2, D(VI, 1.7)), (6, 2, 'cloth:8c88c8'), (12, 2.2, D(VI, 0.4)))]
        P('~-15,14! 0,10 15,14! 17,24 0,36 -17,24', VI, t=9, b=3); P('~-11,17! 0,13 11,17! 12,24 0,32 -12,24', 'gem:1c7c30', t=11, b=4, dome=True); [ln(q, 1.4, 'gem:58c060') for q in ('~0,15 0,30', '~0,20 7,18', '~0,25 7,23')]; [I(q, 1.4, 'gem:58c060') for q in ('~0,20 -7,18', '~0,25 -7,23')]
    # (his circlet)
    with helm(off=0.018, bulge=lambda x, y: 0.02 * np.exp(-((np.abs(x) - 100) / 60) ** 2) + 0.012 * np.exp(-(x / 14) ** 2 - ((y - 165) / 22) ** 2)):
        P2('~0,112! 40,110 84,116! 88,134! 74,130 44,124 16,128! 11,172! 0,182!', GDF, t=6, b=4); I2('~88,133 74,129 44,123 16,127 11,171 0,181', 2, D(GDF, 0.45)); [ln(q, 1.8, D(GDF, 1.3)) for q in ('~4,122 40,115 82,121',)]; I('0,120 0,176', 1.6, D(GDF, 1.6))
        P2('~82,112! 126,112! 128,150 122,186 104,210 84,216! 78,190 90,160!', GDF, t=5.5, b=4); I2('~82,114 90,160 78,190 84,216 104,210 122,186 128,150 126,112', 2.2, D(GDF, 0.45)); [ln(q, 1.8, D(GDF, 1.35)) for q in ('~96,120 104,156 92,200', '~114,120 116,154 106,196')]; P2('~82,110! 128,110! 124,142 104,152! 90,140!', SVF, t=7, b=3); I2('~128,112 124,142 104,152 90,140', 1.8, D(SVF, 0.45)); [scr(s * 100 - 14, 160, s * 100 + 14, 205, GDF, 6, 3 + s, 6) for s in (1, -1)]
        P2('~0,74! 30,84 70,92! 150,96 222,98! 206,108! 226,118! 150,118 88,120! 40,110 0,106!', SVF, t=8, b=4); I2('~0,76 30,86 70,94 150,98 220,100', 2, D(SVF, 1.4)); I2('~226,118 150,117 88,119 40,109 0,105', 2.2, D(SVF, 0.4)); ln('~0,98 40,102 88,111 150,109 204,109', 2, GDF); I2('~222,98 206,108 226,118', 2, D(SVF, 0.4)); O2(120, 107, 4, GDF)
    for s in (1, -1): blade('0.20,1.74 0.13,1.87 0.06,1.99 -0.04,2.16 -0.12,2.00 -0.18,1.88 -0.25,1.74 -0.08,1.70', SVF, x=0.415 * s, thick=0.055); blade('0.11,1.78 0.07,1.89 -0.03,2.05 -0.09,1.92 -0.12,1.80', GDF, x=0.425 * s, thick=0.065)

with suit('plate731', 'knight'):   # Kurdran: ivory shoulders in tiers round scrolled red, peaked by his ears; dark plate with fur at every end, a steel belt with a beast's skull, war-painted gauntlets, a red cloak under a fur
    IV, RE, CR, DP, LV, FU = 'bone:e6e0c4', 'steel:a81c1c', 'steel:6c1030', 'leather:4a3530', 'steel:8c7c84', 'leather:7c6440'
    sc_ = lambda q, w=3.4: (I(q, w + 1.8, D(CR, 0.6)), I(q, w, IV))
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, SKW, t=1); P('~-200,-4! -100,-4! -60,-4 -40,14 0,30! 40,14 60,-4 100,-4! 200,-4! 200,126! -200,126!', DP, t=4, b=3); [(I(q, 4.6, D(DP, 0.4)), I(q, 2.2, LV)) for y in (44, 62, 80, 98) for q in (f'~-200,{y-6} -150,{y+2} -100,{y-8} -50,{y+2} 0,{y+8} 50,{y+2} 100,{y-8} 150,{y+2} 200,{y-6}',)]; [S2(q, 9, 0.4, 0.5) for q in ('~20,54 50,58 90,48', '~20,72 50,76 90,66', '~20,90 50,94 90,84')]; I('~-60,-4 -40,14 0,30 40,14 60,-4', 3, LV); [stud(s * x, y, 2.8) for s in (1, -1) for x, y in ((40, 36), (74, 32), (74, 86))]; P2('~62,50! 78,44! 74,56 60,60!', RE, t=5, b=2)
        X('torso', 106, 126, FU, t=9, b=6, pat=('fur', 7)); zig(107, -6, FU, 50, h=5, t=8, seed=3, pat=('fur', 6)); [I(f'~{x},104 {x+3},114 {x+1},124', 1.3, D(FU, (0.5, 1.45)[i % 2])) for i, x in enumerate(range(-196, 198, 7))]
    with cloak(None, None, None):
        CL = 'cloth:8c2414'; P(ALL, CL, t=3, b=2); [S2(f'~{x},24 {x+3},50 {x+2},70', 7, 0.35, 0.45) for x in (6, 18, 30)]; Z('~-34,34 34,34 34,56 -34,56', 1.2, 9); P2('43,4 50,4 50,80 43,80', D(CL, 0.7), t=5, b=2); I2('43.4,6 43.4,72', 1.6, 'gold:9c7440'); P('-50,70 50,70 50,80 -50,80', D(CL, 0.7), t=5, b=2); [I(f'-50,{y} 50,{y}', 1.8, 'gold:a87c40') for y in (70.6, 78.6)]
        GF = 'leather:9a5a34'; g = np.random.default_rng(6)
        for k, (y0, n, l0, c) in enumerate(((16, 13, 22, 0.75), (6, 12, 26, 0.95), (-2, 11, 24, 1.15))): [P(f'~{x-5:.1f},{y0}! {x+5:.1f},{y0}! {x+3.4+d:.1f},{y0+l*0.6:.1f} {x+d*1.6:.1f},{y0+l:.1f}! {x-3.4+d:.1f},{y0+l*0.6:.1f}', D(GF, c * g.uniform(0.88, 1.12)), t=6 + k, b=2.5, pat=('fur', 9)) for x in np.linspace(-41, 41, n) for d, l in ((g.uniform(-2, 2), l0 * g.uniform(0.8, 1.15) + (1 - abs(x) / 42) * 9),)]
        [I(f'~{x},{y} {x+d},{y+8} {x+d*1.4},{y+16}', 1, D(GF, h)) for x, y, d, h in ((g.uniform(-42, 42), g.uniform(-2, 26), g.uniform(-3, 3), (0.5, 1.5)[i % 2]) for i in range(60))]; P('~-36,-3! 36,-3! 26,6 10,9 0,15! -10,9 -26,6', 'leather:a0543c', t=9.5, b=3)
    with sleeves(off=0.006): knotband(37, 49)
    with bracers(off=0.02, flare=[(60, 0.03), (74, 0.02), (90, 0.01), (113, 0.018)]):
        X('fore', 62, 115, DP, t=3.5, b=3); [S(f'~{a},{y} {a+20},{y+4} {a+40},{y}', 6, 0.5, 0.8) for a in (-70, -34, 4, 30) for y in (84, 96)]; [P(q, RE, t=4.4, b=2) for q in ('~10,82! 24,78 40,84! 30,88 16,88!', '~-50,84! -34,80 -20,86! -34,90!')]; [I(f'{x},76 {x},104', 2, 'leather:8c6c50') for x in (4, 70, -30)]; [P(f'~{x-7},103! {x+7},103! {x+2},92 {x},84! {x-2},92', 'bone:ece4cc', t=9, b=4, dome=True) for x in (20, 37, 54, -14, -48)]; furband('fore', 61, 74, FU, 3); furband('fore', 103, 113, FU, 4)
    WH = 'steel:e0dcdc'
    with gloves(off=0.018):
        X('hand', 104, 173, WH, t=3); P('~-73,108! -44,110 -20,112 4,110! 12,120 6,136 -20,140 -50,136 -73,138!', RE, t=4, b=3); [P(f'~{x-3.4},112! {x+3.4},112! {x+4.6},122 {x+2},138! {x-3},126', RE, t=4.5, b=2) for x in (14, 30, 46, 61)]; I('-73,113 73,113', 3.4, D(RE, 0.8)); [(I(f'{x},136 {x},172', 3, D(RE, 0.55))) for x in (-10, 13, 37, 60)]; [(P(f'~{x-9},{y}! {x+9},{y}! {x+8},{y+11}! {x-8},{y+11}!', WH, t=7, b=3), I(f'{x-9},{y+12} {x+9},{y+12}', 2, D(RE, 0.6))) for x in (2, 25, 48, 68) for y in (139, 153)]; Z('~14,114 60,114 58,130 16,130', 1.15, 7)
    SB = 'steel:9a98a0'
    with belt(off=0.036):
        X('belt', 103, 139, SB, t=4, b=4); rim('belt', 103, 110, 'steel:e8ece0', 6.5, 1.1); rim('belt', 133, 139, D(SB, 0.8), 6); [S2(f'~{x},114 {x+10},120 {x+5},130', 6, 0.4, 0.6) for x in range(34, 196, 24)]; [(O(s * x, 121.5, 8, 'steel:ecece8'), O(s * x, 121.5, 4.6, 'gem:b84458', set='steel:78505c')) for s in (1, -1) for x in (54, 98, 142, 186)]; scr(-190, 112, 190, 130, SB, 30, 2)
        P('~-30,103! -20,110 0,104 20,110 30,103! 33,122 20,138! 0,143 -20,138! -33,122', 'steel:c4c4c0', t=8, b=4); skull(0, 121, 1.45, 'steel:f0f0e8', horns=(19, -7), t=13); I2('~14,132 20,126 26,130', 2, 'steel:f0f0e8')
    with hips():
        X('torso', 114, 178, DP, t=2.5); P('~-30,136! 0,142 30,136! 16,162 0,178! -16,162', CR, t=3.4, b=2); I2('~30,136 16,162 0,178', 5, D(DP, 0.4)); I2('~30,136 16,162 0,178', 3, LV); [(P2(f'~{36-i*2},{y}! 70,{y+5} 106,{y}! 106,{y+12}! 70,{y+16} {34-i*2},{y+12}!', D(DP, 1.0 + 0.16 * (i % 2)), t=5 + i * 0.5, b=4), I2(f'~{35-i*2},{y+12} 70,{y+16} 106,{y+12}', 1.8, LV)) for i, y in enumerate((126, 138, 150))]; [P2(f'~112,{y}! 150,{y+5} 200,{y}! 200,{y+13}! 150,{y+17} 112,{y+13}!', D(DP, 1.1), t=5, b=4) for y in (128, 144, 160)]
        [P2(q, RE, t=7, b=2) for q in ('~70,146! 84,143 94,150! 82,152',)]; P2('~40,166! 56,156 74,166! 78,180! 36,180!', D(DP, 1.3), t=8, b=4); I2('~40,166 56,156 74,166', 3, LV); P2('~46,178! 50,168 56,163 62,168 68,178!', 'glow:c04c10', t=9, b=3)
    with legs(off=0.01): X('leg', 24, 74, DP, t=2)
    with dwarfboots(flare=[(60, 0.034), (76, 0.026), (94, 0.022), (108, 0.024), (113, 0.0), (150, 0)]):
        X('boot', 64, 106, DP, t=3, b=3); [P(q, RE, t=4, b=2) for q in ('~-24,84! 0,80 26,85! 14,92 -12,91!', '~34,84! 46,82 58,86! 46,91!', '~-60,86! -46,83 -36,88! -48,92!')]; [(I(f'{x},76 {x},100', 3, D(DP, 0.4)), I(f'{x+2.6},76 {x+2.6},100', 1.3, 'leather:8c6c5c')) for x in (-32, 30, 62)]; furband('boot', 63, 77, FU, 7, 8); furband('boot', 97, 108, FU, 8, 7)
        SF = 'steel:7c7a7c'; X('boot', 113, 157, SF, t=2.5); creases(SF); [S(f'~-46,{y+5} 0,{y} 46,{y+5}', 8, 0.4, 0.9) for y in (122, 134)]; scr(-40, 118, 40, 150, SF, 14, 3); I('-66,151 66,151', 2.4, D(SF, 0.4))
    # (his shoulders, from under to over: three fanned lames, the red cap, the peaked plate by the neck)
    for i in (2, 1, 0):
        k = i * 0.09
        with form(ar(0.34, 1.46 - k, 1.24 - k * 0.7, 0.25, sq=0.8), ar(0.50, 1.44 - k, 1.21 - k * 0.8, 0.27, sq=0.72), ar(0.66, 1.38 - k, 1.19 - k * 0.9, 0.255, sq=0.75), ar(0.80 - i * 0.012, 1.33 - k, 1.18 - k * 0.9, 0.20, sq=0.85), thick=0.024, step=(9, 11)):
            P('~-50,0! 50,0! 50,64! 32,80 16,70! 0,82 -16,70! -32,80 -50,64!', IV, t=5, b=6); P('~-50,14! 50,14! 46,32 24,28 0,36 -24,28 -46,32', CR, t=5.6, b=2); I('~-46,33 -24,29 0,37 24,29 46,33', 2, D(CR, 0.5)); I('~-48,62 -32,74 -16,65 0,76 16,65 32,74 48,62', 1.8, 'bone:fff8d8'); Z('~-40,46 40,46 40,62 -40,62', 1.12, 6); [S(f'~{x},42 {x*1.05:.0f},56 {x*1.1:.0f},68', 6, 0.35, 0.3) for x in (-36, -16, 16, 36)]
    with form(ar(0.24, 1.62, 1.20, 0.25, 0.02, sq=0.85), ar(0.38, 1.59, 1.24, 0.28, 0.02, sq=0.75), ar(0.55, 1.51, 1.26, 0.28, sq=0.75), ar(0.71, 1.38, 1.25, 0.24, sq=0.85), thick=0.026, step=(9, 11)):
        P('~-50,0! 50,0! 50,70! 24,80 0,74! -24,80 -50,70!', IV, t=5, b=5); P('~-46,2! 46,2! 47,62! 30,71 16,65! 0,74 -16,65! -30,71 -47,62!', CR, t=6, b=3); P('~-44,2! 44,2! 44,59 28,67 14,61! 0,70 -14,61! -28,67 -44,59', RE, t=6.6, b=3); Z('~-16,8 16,8 18,44 -18,44', 1.3, 8); [sc_(q, 3) for q in two('~8,58 22,50 33,36 32,20 22,14 14,22 18,31 25,27')]; sc_('~-5,34 0,26 5,34 0,46 -5,34', 2.4); sc_('~-10,10 0,16 10,10', 2.6)
    with form('0.20,1.80,0.02 0.20,1.81,0.01 0.20,1.82,0.0 0.20,1.81,-0.01 0.20,1.80,-0.02', '0.235,1.64,0.16 0.24,1.68,0.09 0.245,1.70,0.0 0.24,1.68,-0.09 0.235,1.64,-0.16', '0.25,1.45,0.27 0.26,1.52,0.18 0.27,1.56,0.0 0.26,1.52,-0.18 0.25,1.45,-0.27', '0.27,1.18,0.24 0.265,1.26,0.17 0.26,1.31,0.0 0.265,1.26,-0.17 0.27,1.18,-0.24', thick=0.034, hard=True):
        P(ALL, 'steel:cfccc8', t=5, b=7); Z('~-30,0 30,0 24,30 -24,30', 1.25, 8); I('~0,2 0,78', 2, 'bone:fff8d8'); [S(q, 7, 0.35, 0.4) for q in two('~10,20 20,44 34,72', '~26,30 36,50 44,74')]; I('~-47,4 -47,78', 2, 'bone:f8f2d8'); I('~47,4 47,78', 2, 'bone:f8f2d8')

# ── Mountaineer Stormpike ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather734', 'rogue'):   # a green hood with a tail to its peak, a cloak of green and gold, scales and mail on his arms, cuffs and boot tops cut like battlements
    GN, OR, BN, CU, SCL, ML = 'cloth:2c7c34', 'gold:b07828', 'leather:5a3c26', 'leather:7a5430', 'cloth:ccc8a8', 'steel:5c7060'
    def battle(w, y0, y1, m, step=16):
        """A band cut like battlements along its top."""
        a = W[w]; n = int(2 * a / step); s_ = 2 * a / n; ym = y0 + (y1 - y0) * 0.42; q = [(-a, ym)]
        for i in range(n): x = -a + i * s_; q += [(x, y0), (x + s_ * 0.55, y0), (x + s_ * 0.55, ym), (x + s_, ym)]
        L = ' '.join(f'{x:.1f},{y:.1f}' for x, y in q); P(L + f' {a},{y1} {-a},{y1}', m, t=6, b=2); I(L, 2, D(m, 0.3)); I(f'{-a},{y1-1} {a},{y1-1}', 1.8, D(m, 0.45)); I(f'{-a},{(ym+y1)/2} {a},{(ym+y1)/2}', 1.3, D(m, 1.4))
    def claw(x, y, m='bone:e4dcc8', h=9): P(f'~{x-7},{y-2}! {x+1},{y-3.4} {x+h},{y+1.6}! {x},{y+3}', m, t=8, b=3, dome=True)
    with chest(off=0.004, bulge=nape):
        X('torso', -4, 126, BN, t=2.5); [S2(q, 9, 0.45, 0.6) for q in ('~16,62 44,70 90,62', '~16,86 50,94 92,86', '~112,50 150,60 196,52', '~112,80 150,88 196,80')]; P2('~10,66! 30,60 60,66! 90,60! 90,68! 60,74 30,68 12,74!', OR, t=5.5, b=3); I2('~12,74 30,68 60,74 90,68', 2, D(OR, 0.4)); [ln(q, 2.4, 'bone:d8b070') for q in ('~40,60 50,68 62,72', '~40,72 50,66 64,62')]; [stud(s * x, y, 3, OR) for s in (1, -1) for x, y in ((24, 66), (80, 66))]; [claw(x, y) for x, y in ((22, 84), (44, 82), (66, 86), (30, 100), (56, 100), (80, 98), (-36, 84), (-58, 82), (-80, 86), (-44, 100), (-70, 100), (-22, 98))]
        X('torso', 116, 126, D(BN, 0.7), t=4, b=2); g = np.random.default_rng(3); q = ' '.join(f'{x:.0f},{y:.0f}' for x, y in [(xx, 44 + (12 if i % 2 else -2) * g.uniform(0.6, 1.2)) for i, xx in enumerate(np.linspace(-200, 200, 35))]); P('-200,-4 200,-4 200,44 ' + ' '.join(q.split()[::-1]) + ' -200,44', GN, t=5, b=3); I(q, 2, D(GN, 0.4)); [S2(f'~{x},4 {x+2},22 {x},42', 7, 0.4, 0.45) for x in range(14, 196, 20)]; stud(0, 10, 6, 'wood:9c4c30')
    with cloak(None, None, None):
        GL = 'cloth:a89838'; P(ALL, D(GN, 0.9), t=3, b=2); P('~-38,0! 38,0! 40,40 38,62! 30,56! 24,66! 16,58! 8,68! 0,60! -8,68! -16,58! -24,66! -30,56! -38,62! -40,40', GL, t=3.6, b=2); Z('~-22,10 22,10 24,44 -24,44', 1.3, 9); Z('~-40,46 40,46 40,70 -40,70', 0.72, 7); [S2(f'~{x},14 {x+2},36 {x+2},62', 6, 0.35, 0.4) for x in (5, 14, 23, 32)]; [I2(f'~{x},16 {x+2},40 {x+1},60', 1, D(GL, 1.5)) for x in (9, 27)]
        [I2(q, w, c) for q in ('~40,2 43,40 42,76',) for w, c in ((5, D(GN, 0.5)), (2.2, 'cloth:7cb050'))]; I('~-36,3 -14,8 0,20 14,8 36,3', 5, D(GN, 0.6)); I('~-36,3 -14,8 0,20 14,8 36,3', 2.6, 'cloth:c4b44c'); I('~-30,1 -10,4 0,12 10,4 30,1', 2, 'cloth:8c8c34'); [P(f'~{x-3},80! {x+3},80! {x+1.5},{72-i%3*2} {x-0.5},{66-i%3*3}! {x-1.6},{73}', 'cloth:4c9c3c' if i % 2 else 'cloth:347c34', t=5, b=1.5) for i, x in enumerate(range(-47, 50, 5))]
    with sleeves(off=0.014, flare=[(-4, 0.002), (18, 0.012), (40, 0.01), (60, 0.006)]):
        X('arm', -4, 60, ML, t=2.5, pat=('drake', 8, 7)); X('arm', 32, 52, SCL, t=3.4, b=2.5, pat=('drake', 9, 8)); P('~-73,-4! 73,-4! 73,36! 58,32 37,39 16,33 -10,38 -40,32 -73,36!', OR, t=4.2, b=3); I('~-73,35 -40,31 -10,37 16,32 37,38 58,31 73,35', 2, D(OR, 0.35)); g = np.random.default_rng(2); up = [(x, 23 + (9 if i % 2 else -3) * g.uniform(0.6, 1.2)) for i, x in enumerate(np.linspace(-73, 73, 17))]; q = ' '.join(f'{x:.0f},{y:.0f}' for x, y in up); P('-73,-4 73,-4 ' + ' '.join(q.split()[::-1]), GN, t=6, b=3); I(q, 2, D(GN, 0.4)); [S(f'~{x},-2 {x+2},8 {x+1},16', 6, 0.4, 0.5) for x in range(-62, 73, 14)]
        P('~-73,50! 0,52 73,50! 73,58! 0,60 -73,58!', 'leather:7a5426', t=6, b=3); I('~-73,57 0,59 73,57', 1.8, 'leather:342010'); [stud(x, 54.4, 2.2, 'bone:e4d8b8') for x in (14, 40, 62, -20, -50)]
    with gloves(off=0.018, flare=[(66, 0.045), (80, 0.04), (94, 0.02), (106, 0.002), (170, 0)]):
        X('hand', 100, 137, D(BN, 1.05), t=2.5); [S(f'~{x},114 {x+1},134', 5, 0.5, 0.8) for x in (-46, -20, 13, 37, 60)]; zig(131, 9, 'cloth:d8b890', 16, -73, 73, 4, 3, t=4); Z('~14,110 60,110 58,128 16,128', 1.3, 7)
        X('hand', 69, 104, CU, t=4, b=3); I('-73,70.4 73,70.4', 2.2, D(CU, 1.6)); [S(f'~{a},{y} {a+20},{y+4} {a+40},{y}', 7, 0.5, 0.6) for a in (-70, -34, 4, 30) for y in (76,)]; battle('hand', 82, 98, 'copper:b4783c'); X('hand', 98, 104, D(CU, 0.6), t=5, b=2)
    WB = 'cloth:c4c0b4'
    with belt(off=0.034):
        X('belt', 104, 138, WB, t=4, b=3); rim('belt', 103, 109, 'leather:5c3a24', 6); rim('belt', 133, 139, 'leather:5c3a24', 6); [(O(s * x, 121, 4.4, 'gold:a89c58'), O(s * x, 121, 2.6, 'gem:5c9c2c')) for s in (1, -1) for x in (66, 116, 166)]; [(P2(f'~{x-6},113! {x-1},118! {x+2},112! {x+4},118! {x+8},114! {x+6},128 {x},131! {x-6},126', 'black:1c1a18', t=5.4, b=1.5), I2(f'~{x-3},122 {x},126 {x+4},122', 1.8, WB)) for x in (40, 92, 142, 188)]; [S2(f'~{x},112 {x+8},122 {x+3},131', 6, 0.35, 0.3) for x in (22, 54, 78, 104, 130, 154, 176)]; stud(0, 121, 8, 'gold:a87838')
    GP, OLV = 'cloth:a8a498', 'leather:4e4a2c'
    with hips():
        X('torso', 114, 178, GP, t=2.5); P2('~4,126! 20,140 50,150! 106,132! 106,122! 4,120!', OLV, t=4.4, b=3); P2('~200,122! 112,122! 112,140! 150,146 200,152!', OLV, t=4.4, b=3); I2('~4,128 20,141 50,151 106,133', 2, 'copper:a87848'); P('~-16,126! 16,126! 8,158 0,166! -8,158', D(GP, 0.8), t=5, b=3); [(P2(f'~28,{y+4}! 66,{y+8} 106,{y-2}! 106,{y+8}! 66,{y+19} 26,{y+14}!', D(GP, k), t=5, b=4), I2(f'~26,{y+14} 66,{y+19} 106,{y+8}', 2, D(GP, 0.4)), I2(f'~28,{y+5.6} 66,{y+9.6} 106,{y-0.4}', 1.2, D(GP, 1.35))) for y, k in ((141, 1.0), (152, 1.1))]; [(I2(f'~112,{y} 150,{y+8} 200,{y+4}', 4, D(GP, 0.45)), I2(f'~112,{y+3} 150,{y+11} 200,{y+7}', 1.4, D(GP, 1.35))) for y in (150, 160)]
        P('-200,168 200,168 200,180 -200,180', ML, t=5, b=2, pat=('drake', 9, 8)); [(O2(x, 169, 5, 'cloth:e8e4d8'), O2(x + 8, 166, 4, 'black:201c18')) for x in (40, 62, 130, 170)]
    with legs(off=0.01): X('leg', 24, 74, ML, t=2, pat=('drake', 9, 8))
    with dwarfboots(flare=[(56, 0.03), (70, 0.055), (88, 0.085), (90, 0.012), (100, 0.004), (150, 0)]):
        X('boot', 60, 90, CU, t=4, b=4); I('-66,61.4 66,61.4', 2.2, D(CU, 1.5)); S('~-66,66 0,69 66,66', 7, 0.5, 0.6); battle('boot', 73, 89, 'copper:b4783c'); BF = 'leather:624622'; X('boot', 90, 157, BF, t=2.5); X('boot', 96, 101, 'leather:3c2414', t=4.5, b=2); [S(f'~-60,{y+5} 0,{y} 60,{y+5}', 8, 0.5, 0.9) for y in (104, 113, 124, 136)]; creases(BF); I('-66,151 66,151', 2.4, D(BF, 0.4)); Z('~-50,142 50,142 50,157 -50,157', 0.6, 5); HEEL(GN)
    hood(GN, D(GN, 1.15)); q = [p for p in NOW[0].pieces if getattr(p, 'where', '') == 'head'][-1]; q.k['bulge'] = (lambda f: lambda x, y: f(x, y) + 0.06 * np.clip((np.abs(x) - 150) / 90, 0, 1))(q.k['bulge'])
    horn('0,2.02,-0.22 0,2.06,-0.40 0,2.02,-0.54 0,2.05,-0.66', [0.20, 0.15, 0.07, 0.004], GN, both=False, sides=8, flat=0.8)
