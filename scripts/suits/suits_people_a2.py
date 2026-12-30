# The clothes of the named villains who are plain folk (foremen, clerks, miners, the undead of Tirisfal, a mayor, a jailor, dwarven prospectors), sheets 320 up,
# each after WoW's own model of them turned right round.
from bosskit import *
SK = 'cloth:d89a72' # (a Human's skin, where a shirt is open)
SV = 'steel:b4b6be'
def sleeves(**k): return gown(**{'off': 0.014, **k}) # (in the long sleeve's place on the sheet: a short sleeve's own is overlapped by the boots')
def nape(x, y): return 0.075 * np.clip((np.abs(x) - 90) / 45, 0, 1) * np.clip((52 - y) / 28, 0, 1) # (out over a Dwarf's own collar behind)
def bend(q, w, n=16):
    """A horn's line and widths, rounded."""
    from scipy.interpolate import PchipInterpolator as F
    A = np.array([[float(v) for v in p.split(',')] for p in q.split()]); t = np.linspace(0, 1, len(A)); u = np.linspace(0, 1, n); return ' '.join(','.join(f'{v:.3f}' for v in p) for p in F(t, A)(u)), [float(v) for v in F(t, np.array(w))(u)]
def L3(q, w, m, h=1.6): ln(q, w, m); I2(q, w * 0.35, D(m, h))
def hatrow(up, rx, rz, cz=0.0, f=0.0, b=0.0, s=0.0, n=25):
    """A ring of a hat: how far its front, back and sides dip."""
    return ' '.join(f'{rx*math.sin(q):.3f},{up-(f if math.cos(q)>0 else b)*math.cos(q)**2-s*math.sin(q)**2:.3f},{cz+rz*math.cos(q):.3f}' for q in np.radians(np.linspace(-180, 180, n)))
def wr(w, y0, y1, n, seed, x0=None, x1=None, d=0.3, l=0.32, s=8):
    """The creases of cloth pulled round a limb: soft waves across it."""
    g = np.random.default_rng(seed); a, b = (-W[w] if x0 is None else x0), (W[w] if x1 is None else x1)
    for i in range(n):
        L = g.uniform(26, 52); x, y, u, v = g.uniform(a, max(a + 1, b - L)), y0 + (y1 - y0) * (i + g.uniform(0.1, 0.9)) / n, g.uniform(-5, 5), g.uniform(-4, 4); S(f'~{x:.0f},{y:.0f} {x+L/2:.0f},{y+u:.0f} {x+L:.0f},{y+v:.0f}', s, d, l)
def hb(m, seam=True, fly=True):
    """Breeches from the belt to the fork: creases from the crotch, a fly, a seam down each side."""
    X('torso', 116, 178, m, t=1.5); [S2(q, 9, 0.75, 1.0) for q in ('~4,152 24,142 50,138', '~6,160 30,154 62,156', '~4,168 26,168 52,174', '~60,146 84,142 104,148', '~150,150 172,158 196,152', '~120,164 150,170 180,166')]; S('0,126 0,176', 6, 0.8, 0.6)
    if fly: I2('~3,128 5,142 1,150', 1.4, D(m, 0.55))
    I2('196,130 198,176', 1.6, D(m, 0.5)); (I2('96,120 100,178', 1.8, D(m, 0.42)), I2('99,120 103,178', 1.2, D(m, 1.35))) if seam else None
def lb(m, seed, y1=88, seam=True, y0=-4):
    X('leg', y0, y1, m, t=1.5); wr('leg', 8, y1 - 4, 10, seed); Z('~-18,18 16,18 18,50 -14,50', 1.18, 9)
    if seam: [(I(f'{x},-4 {x},{y1}', 1.8, D(m, 0.42)), I(f'{x+2.6},-4 {x+2.6},{y1}', 1.2, D(m, 1.35))) for x in (31, -33)]
def creases(m=None):
    """A boot's or shoe's own, over the instep and behind the ankle."""
    [S(q, 7, 0.4, 0.4) for q in ('~-40,116 0,110 40,116', '~-34,126 0,121 34,126', '~-66,112 -52,118', '~66,112 52,118')]; Z('~-22,124 0,118 22,124 16,144 -16,144', 1.3, 6)
    if m: I('~-46,150 0,146 46,150', 2, D(m, 0.45))
FLARE = [(48, 0.03), (62, 0.036), (74, 0.028), (94, 0.002), (150, 0)]
def x_(x, y, w, h, m, r=2.2):
    for c, k in ((D(m, 0.3), 1.4), (m, 0)): I(f'{x-w},{y-h} {x+w},{y+h}', r + k, c); I(f'{x+w},{y-h} {x-w},{y+h}', r + k, c)
def zag(x, y0, y1, w, m, n, r=2.2):
    q = ' '.join(f'{x+(w if i%2 else -w)},{y0+(y1-y0)*i/n:.1f}' for i in range(n + 1)); I(q, r + 1.6, D(m, 0.3)); I(q, r, m)
def chain_(x0, x1, y, dip, m, n=7, r=3.2):
    """A chain hung from one point to another: links, every other one edge on."""
    for i in range(n): t = i / (n - 1); x, v = x0 + (x1 - x0) * t, y + dip * 4 * t * (1 - t); O(x, v, r, m, ry=r * (0.7 if i % 2 else 1)); O(x, v, r * 0.45, 'black:14100e', ry=r * 0.3)
def drop(x, y, h, m='steel:c8ccd4', w=2.6):
    """A long bright stud, a drop."""
    P(f'~{x},{y-h}! {x+w},{y-h*0.1} {x},{y+h*0.7}! {x-w},{y-h*0.1}', m, t=6.5, b=2, dome=True); I(f'{x-0.6},{y-h*0.5} {x-0.6},{y}', 1, D(m, 1.4))
def ring_toe(m, y=128):
    """The toe of another stuff, with a stitched ring on it."""
    P(f'~-50,{y+9} 0,{y} 50,{y+9}! 50,157! -50,157!', m, t=4, b=2.5); I(f'~-50,{y+9} 0,{y} 50,{y+9}', 2, D(m, 0.4)); ring(0, y + 9, 5, D(m, 0.55), 2, 3.6); [S(f'~{x},{y+8} {x*1.1},{y+24}', 4, 0.35, 0.4) for x in (-30, -18, 18, 30)]
def wraps(w, ys, m, seed=1, dark=0.35, h=11):
    """Bandages wound round: each strip's edge frayed and lapping over the last."""
    g = np.random.default_rng(seed)
    for i, y in enumerate(ys):
        a = W[w]; n = 9; up = [(-a + 2 * a * k / n, y + g.uniform(-1.4, 1.4)) for k in range(n + 1)]; lo = [(x, v + h + g.uniform(-1.2, 1.4)) for x, v in up]; up[-1] = (a, up[0][1]); lo[-1] = (a, lo[0][1]); c = D(m, g.uniform(0.9, 1.08))
        P('~' + ' '.join(f'{x:.1f},{v:.1f}' + ('!' if k in (0, n) else '') for k, (x, v) in enumerate(up)) + ' ' + ' '.join(f'{x:.1f},{v:.1f}' + ('!' if k in (0, n) else '') for k, (x, v) in enumerate(lo[::-1])), c, t=4.5 + i % 2 * 0.8, b=3)
        I('~' + ' '.join(f'{x:.1f},{v-0.8:.1f}' for x, v in lo), 1.5, D(m, dark)); [I('~' + ' '.join(f'{x:.1f},{v+h*k+g.uniform(-0.6,0.6):.1f}' for x, v in up), 0.9, D(m, q)) for k, q in ((0.28, 0.7), (0.52, 0.78), (0.72, 1.2))]
def bigbuckle(m, fill, w=22, h=15, y=120.5):
    P(f'{-w},{y-h} {w},{y-h} {w},{y+h} {-w},{y+h}', m, t=8, b=3); P(f'{-w+5.5},{y-h+5.5} {w-5.5},{y-h+5.5} {w-5.5},{y+h-5.5} {-w+5.5},{y+h-5.5}', 'black:101418', t=8.6, b=1); P(f'{-w+7.5},{y-h+7.5} {w-7.5},{y-h+7.5} {w-7.5},{y+h-7.5} {-w+7.5},{y+h-7.5}', fill, t=9, b=1.5); I(f'{-w+2},{y-h+1.8} {w-2},{y-h+1.8}', 1.4, D(m, 1.5)); I(f'{-w+2},{y+h-1.6} {w-2},{y+h-1.6}', 1.4, D(m, 0.5))
def hookbelt(m, bk, hi):
    """A dyed belt of two rolls, a broad buckle, and a hook each side of it."""
    with belt():
        X('belt', 106, 136, m, t=4, b=3); [S(q, 6, 0.45, 0.5) for q in ('-200,113 200,113', '-200,128 200,128')]; [I(f'-200,{y} 200,{y}', 1.8, D(m, k)) for y, k in ((120, 0.4), (107.5, 1.5), (122.4, 1.4), (135, 0.4))]
        bigbuckle(bk, m); [ln(q, 2, hi) for q in ('~36,113 30,114 30,119 36,120', '~36,121 30,122 30,127 36,128')]
def ironbelt(m, bk):
    """A black belt punched with holes, its square buckle, and iron keepers."""
    with belt():
        X('belt', 106, 136, m, t=4, b=3); [I(f'-200,{y} 200,{y}', 1.8, D(m, k)) for y, k in ((107.5, 2.0), (134.6, 0.4))]; [S2(f'~{x},110 {x+6},120 {x+2},132', 5, 0.4, 0.5) for x in (30, 44)]; [O2(x, 121, 1.8, 'black:050506', ry=2.6) for x in range(84, 200, 13) if abs(x - 134) > 9]
        for x in (62, 134): P2(f'{x-6},103 {x+6},103 {x+7},138 {x-5},138', bk, t=7, b=2.5); I2(f'{x-3},106 {x-2},135', 1.6, D(bk, 1.4))
        P('-19,103 19,103 19,138 -19,138', bk, t=8, b=3); P('-13,109 13,109 13,132 -13,132', 'black:101216', t=8.4, b=1); P('-9.5,112 9.5,112 9.5,129 -9.5,129', D(bk, 0.75), t=9, b=2); O(0, 120.5, 6, D(bk, 1.25), ry=6.6); I('-17,105 17,105', 1.4, D(bk, 1.5))
def bbuckle(x, m, s=1):
    """One gilt scroll of a buckle: a bar with a curl at its head and one at its foot."""
    [(I('~' + ' '.join(f'{x+s*float(p.split(",")[0]):.1f},{p.split(",")[1]}' for p in q.split()), 5.4, D(m, 0.3)), I('~' + ' '.join(f'{x+s*float(p.split(",")[0]):.1f},{p.split(",")[1]}' for p in q.split()), 3.4, m), I('~' + ' '.join(f'{x+s*float(p.split(",")[0])-0.5:.1f},{float(p.split(",")[1])-0.6:.1f}' for p in q.split()), 1.1, D(m, 1.6))) for q in ('-4,104 -4,121 -4,138', '-4,105 3,104 7,109 4,115 -1,113', '-4,137 3,138 7,133 4,127 -1,129', '-4,121 2,121')]
def giltbelt(m, g):
    with belt():
        X('belt', 105, 137, m, t=4, b=3); [I(f'-200,{y} 200,{y}', k, D(m, c)) for y, k, c in ((107, 2, 1.7), (114, 2, 0.45), (116, 1.4, 1.35), (127, 2, 0.45), (129, 1.4, 1.35), (135.5, 2, 0.4))]
        bbuckle(-13, g, -1); bbuckle(13, g, 1); [ln(f'-9,{y} 9,{y}', 3, g) for y in (106, 136)]; [bbuckle(s * 47, g, s) for s in (1, -1)]; [bbuckle(s * 88, g, s) for s in (1, -1)]

# ── The workmen ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
BR, YL, AM = 'leather:69472e', 'leather:c08a1e', 'leather:703c12'
with suit('leather320', 'rogue'):   # Foreman Bonds: a studded brown jerkin crossed in yellow, a chain at the breast, studded arm plates, a blue belt
    with chest(off=0.022):
        X('torso', -4, 126, BR, t=2.5); P('~-20,-4! 20,-4! 14,10 0,20! -14,10', SK, t=3, b=1); S('0,0 0,16', 5, 0.35, 0.1)
        [S2(q, 8, 0.38, 0.35) for q in ('~18,60 40,54 80,62', '~14,78 40,82 86,74', '~20,100 50,104 90,96', '~110,60 140,70 176,62', '~112,92 150,86 178,96')]; [Z2(q, 1.22, 9) for q in ('~22,54 60,50 66,84 26,88', '~120,54 160,54 164,90 124,86')]
        [I2(q, 1.8, D(BR, 0.4)) for q in ('~30,56 33,84 30,112', '~58,56 54,84 60,112', '~166,60 162,86 166,112')]
        for a in (0, 1):   # (the front and the back alike: a stripe down the middle, a band across, two straps from the neck)
            w = (lambda q: q) if not a else (lambda q: ' '.join(('~' if p[0] == '~' else '') + f'{200-float(p.lstrip("~").split(",")[0]):g},{p.split(",")[1]}' for p in q.split()))
            P2(w('~0,22! 6,18! 7,40 7,126! 0,126!'), YL, t=5.5, b=2.5); I2(w('7,24 8,126'), 1.6, D(YL, 0.45)); P2(w('~104,33! 60,31 26,33! 18,40! 27,48! 60,47 104,48!'), YL, t=5.5, b=3); I2(w('~102,47 60,46 28,47'), 1.8, D(YL, 0.5)); I2(w('~102,34.5 60,32.5 26,34.5'), 1.3, D(YL, 1.4))
            P2(w('~24,-4! 15,-4! 13,8 18,20 20,34! 28,34! 25,18 21,8'), YL, t=6.5, b=2.5); I2(w('~22,-3 18,8 22,20 24,33'), 1.2, D(YL, 1.45)); P2(w('~0,20! 14,14! 18,22! 6,27! 0,28!'), YL, t=5, b=2)
            [O2(200 - x if a else x, y, r, SV) for x, y, r in ((23, 41, 5.4), (18, 67, 5), (44, 66, 4.8), (31, 97, 4.4))]; [O2(200 - x if a else x, y, 2, 'steel:e4e6ea') for x, y in ((22, 39.4), (17, 65.6), (43, 64.6))]
        for c in (0, 200, -200): chain_(c - 21, c + 21, 42, 11, 'steel:9c9ca4', 9, 3.4)
        [ln(q, 1.6, D(YL, 0.9)) for q in ('~44,20 52,13 60,20', '~48,24 52,14 56,24', '~64,14 70,10 76,16', '~66,20 71,11 75,22')]
        X('torso', 112, 126, YL, t=5, b=3); I('-200,113 200,113', 1.4, D(YL, 1.4)); I('-200,119 200,119', 1.8, D(YL, 0.5))
    with sleeves(off=0.018, flare=[(-4, 0.004), (10, 0.012), (22, 0.004), (34, 0.012), (52, 0.004)]):
        X('arm', -4, 52, 'cloth:84786c', t=1.5); wr('arm', 20, 32, 4, 3); P('~-73,-4! 73,-4! 73,8! -73,8!', YL, t=3, b=2); P('~-14,-2! 37,-8 88,-2! 84,18! 37,26 -10,18!', AM, t=6, b=4, dome=True); P('~-16,34! 37,29 90,34! 84,50! 37,53 -12,50!', AM, t=6, b=4, dome=True); X('arm', 34, 49, D(AM, 0.8), t=3.5, b=3); P('~-73,36! -20,36! -20,47! -73,47!', D(YL, 0.85), t=4, b=2)
        P('~-16,34! 37,29 90,34! 84,50! 37,53 -12,50!', AM, t=6.5, b=4, dome=True); [I(q, 1.8, D(AM, 1.6)) for q in ('~-12,-2 37,-7 74,-2', '~-14,35 37,30 74,35')]; [I(q, 2, D(AM, 0.4)) for q in ('~-10,18 37,26 74,18', '~-10,50 37,53 74,50')]; [(O(x, y, 5, SV, ry=6), O(x - 1, y - 2, 1.8, 'steel:ececf0')) for x, y in ((14, 9), (37, 7), (60, 9), (12, 42), (37, 41), (62, 42))]
    hookbelt('leather:24465c', SV, 'steel:b8bcc4')
    with bracers(off=0.024, flare=[(62, 0.012), (108, 0.0)]):
        X('fore', 66, 109, 'leather:34344e', t=3); wr('fore', 68, 106, 6, 5, s=5); [(X('fore', y, y + 9, 'leather:24243a', t=5, b=2.5), I(f'-73,{y+1.2} 73,{y+1.2}', 1.3, 'leather:5c5c7c')) for y in (65, 82, 99)]; [O(x, y, 2.3, 'steel:c8ccd8') for y in (70, 87, 104) for x in range(-64, 73, 17)]
    with gloves(): X('hand', 107, 141, 'leather:544c46', t=2.5); [S(q, 6, 0.4, 0.35) for q in ('~4,116 30,120 66,114', '~10,128 40,124 68,130')]; I('-73,139.6 73,139.6', 2, 'leather:28221e'); Z('~16,112 58,112 56,132 18,132', 1.2, 6)
    BB = 'leather:764c32'
    with hips(): hb(BB, False)
    with legs():
        lb(BB, 6, 88, False); X('leg', 30, 40, YL, t=4.5, b=3); I('-66,31.5 66,31.5', 1.4, D(YL, 1.4)); X('leg', 38, 43, 'leather:2c2018', t=3.5, b=2); X('leg', 42, 55, 'leather:7c6c60', t=3.5, b=3); wr('leg', 43, 54, 4, 8); X('leg', 54, 62, D(YL, 0.85), t=4.5, b=3); I('-66,61.5 66,61.5', 1.8, D(YL, 0.4))
    G1, G2 = 'leather:3c4840', 'leather:2a2c38'
    with boots(flare=FLARE):
        X('boot', 60, 157, G1, t=2.5); creases(D(G1, 0.6)); wr('boot', 78, 92, 4, 4, s=6); X('boot', 59, 65, D(G1, 1.15), t=4, b=2); X('boot', 65, 78, G2, t=5, b=3); [drop(x, 72, 6) for x in (-44, -22, 0, 22, 44)]; X('boot', 91, 101, G2, t=4.5, b=2.5); [drop(x, 97, 4.4, w=2) for x in (-40, 40)]; ring_toe('leather:828c80', 136)

DR = 'leather:5e5426'
with suit('leather321', 'rogue'):   # Miner Hackett: a brown vest yoked in olive and piped in gold, arm bands stitched in zigzags, breeches belled below the knee
    BV, GP = 'leather:744e34', 'gold:b4842c'
    with chest(off=0.02):
        X('torso', -4, 126, BV, t=2.5); [S2(q, 9, 0.35, 0.4) for q in ('~10,46 40,38 74,50', '~12,60 46,56 84,64', '~120,36 150,44 190,34', '~116,58 156,64 196,54')]; Z2('~20,34 60,32 60,54 26,58', 1.25, 9)
        P2('~0,14! 12,8 20,-4! 86,-4! 84,14 60,20 30,22! 0,44!', DR, t=4.5, b=3); P('~-18,-4! 18,-4! 10,10 0,20! -10,10', SK, t=5, b=1); L3('~1,20 10,10 19,-4', 2.6, D(DR, 0.8)); L3('~84,15 60,21 30,23 1,46', 2.4, GP); I2('~2,28 16,18 26,4', 1.8, D(GP, 0.8)); [O2(x, y, 3.4, D(GP, 0.85), ry=4.4) for x, y in ((42, 12), (22, 24), (10, 36))]
        P('-200,100 200,100 200,126 -200,126', DR, t=3.5, b=2); P('~-200,82! -100,82 -50,80 -26,76 0,64! 26,76 50,80 100,82 200,82! 200,114! -200,114!', DR, t=3.5, b=2); [(S2(f'~{x},84 {x+1},100 {x},112', 7, 0.5, 0.55)) for x in (14, 30, 48, 68, 90, 114, 138, 160, 180)]
        for d, c in ((0, GP), (8, D(GP, 0.75))): q = f'~-200,{78+d} -100,{78+d} -50,{76+d} -24,{70+d} 0,{58+d}! 24,{70+d} 50,{76+d} 100,{78+d} 200,{78+d}'; I(q, 5, D(c, 0.3)); I(q, 3, c); I(q, 1.1, D(c, 1.5))
        X('torso', 111, 126, D(BV, 0.75), t=4.5, b=3); I('-200,112 200,112', 1.8, D(GP, 0.8)); I('-200,119 200,119', 1.6, D(BV, 0.4))
        P2('~200,10! 190,4! 176,-4! 120,-4! 104,22 100,46! 108,48! 126,26 150,14 182,12 200,24!', DR, t=5, b=3); L3('~199,25 182,13 150,15 126,27 109,48', 2.4, GP); L3('~199,11 186,3 180,-4', 2.4, D(DR, 1.4))
        P2('~96,-4! 88,-4! 90,20 98,46! 104,46! 100,20', D(DR, 0.7), t=5, b=2)
    with sleeves(off=0.02):
        X('arm', 29, 54, 'leather:5c4a18', t=4, b=3); wr('arm', 34, 50, 4, 9); X('arm', 28, 35, DR, t=5, b=2.5); X('arm', 48, 55, DR, t=5, b=2.5); [zag(x, 31, 53, 3, 'leather:a0641c', 7, 1.8) for x in (18, 37, 56)]
    ironbelt('leather:2c2e34', 'steel:a4a8b0')
    HG, HT = 'leather:54381a', 'leather:80581e'
    with gloves(off=0.015): X('hand', 82, 173, HG, t=2.5); fingers('black:1a100a'); X('hand', 80, 108, HT, t=4, b=3); [(X('hand', y, y + 7, c, t=5, b=2.5), I(f'-73,{y+6.6} 73,{y+6.6}', 1.6, D(c, 0.4))) for y, c in ((79, 'leather:7c4c2c'), (87, HT), (94, HT), (101, 'leather:7c4c2c'))]; P('~10,113 37,108 64,113! 60,130 37,136 14,130', 'leather:7c6424', t=4.5, b=3, dome=True); I('~11,114 14,130 37,136 60,130 63,114', 1.4, D(HG, 0.5))
    MU, BL_ = 'leather:b08a3c', 'leather:9a6e2a'
    with hips(): hb(MU, False); [zag(s * 84, 124, 178, 5, 'leather:744412', 9, 2.4) for s in (1, -1)]; P2('~92,120! 118,120! 122,178! 94,178!', D(MU, 0.82), t=2.2, b=1)
    with legs(flare=[(0, 0), (52, 0.0), (58, 0.018), (74, 0.05), (90, 0.07)]):
        X('leg', -4, 56, MU, t=1.5); wr('leg', 4, 44, 8, 11); P('~28,-4! 66,-4! 66,54! 34,54! 30,30', D(MU, 0.8), t=2.4, b=1.5); I('~28,-4 30,30 34,54', 1.8, D(MU, 0.4)); zag(26, -4, 22, 4.5, 'leather:744412', 5, 2.2); X('leg', 48, 58, 'leather:744628', t=3, b=2.5); X('leg', 55, 90, BL_, t=3.5, b=3); [S(f'~{x},58 {x*1.02},70 {x},86', 7, 0.35, 0.4) for x in (-54, -36, -18, 0, 18, 36, 54)]; X('leg', 78, 90, 'leather:7c4c20', t=5, b=3); I('-66,79 66,79', 2, D(BL_, 0.4)); [(O(x, 71, 3.8, 'steel:a4a8ac'), O(x - 0.8, 70, 1.4, 'steel:e0e4e8')) for x in range(-55, 66, 22)]
    with boots(): X('boot', 60, 104, 'leather:6e3c18', t=2.5); X('boot', 100, 157, 'leather:7c5430', t=3); creases('leather:4c3018'); [drop(x, 93, 6) for x in (-42, -21, 21, 42)]; I('-66,101 66,101', 2, 'leather:3c200c'); ring_toe('leather:806a78', 136)

# ── The undead: a shirt over bare bones, breeches cut short, sandals ───────────────────────────────────────────────────────────────
def bareleg(m, sk, hem, torn=None):
    X('leg', -4, 90, sk, t=1); [S(q, 7, 0.22, 0.2) for q in ('~-40,70 -20,74 6,70', '~20,40 40,46 56,42')]; X('leg', -4, hem, m, t=3.5, b=2); wr('leg', 0, hem - 4, 7, 21)
    if torn: X('leg', hem - 10, hem, torn, t=3.8, b=2); zig(hem, 7, torn, 9, -66, 66, 4, 5, t=3.6); I(f'-66,{hem-10} 66,{hem-10}', 1.6, D(m, 0.45))
    else: I(f'-66,{hem-1} 66,{hem-1}', 2, D(m, 0.45)); S(f'-66,{hem+4} 66,{hem+4}', 6, 0.4, 0)
def sandals(sk, lt='leather:7a4a22', dk='leather:33241c'):
    """A thong sandal on a bare foot: the sole's edge, two straps from the toe back over the instep."""
    with boots(off=0.012):
        X('boot', 52, 157, sk, t=1.5); [S(q, 6, 0.25, 0.25) for q in ('~-30,84 0,88 30,84', '~-60,104 -48,110 -40,120', '~60,104 48,110 40,120')]; [S(f'~{x},122 {x*1.15},140', 5, 0.3, 0.3) for x in (-24, -8, 8, 24)]
        X('boot', 149, 158, lt, t=8, b=2.5); I('-66,150 66,150', 1.4, D(lt, 1.5)); P2('~0,138! 5,130! 26,120 52,116! 66,118! 66,125! 46,125 24,130 8,141!', dk, t=6, b=2.5); I2('~4,134 26,123 52,119', 1.2, D(dk, 1.9)); O(0, 136, 4, lt)
def ribbones(x, y, m, n, dy, L, side=1):
    """Bare ribs through torn cloth: long curved bones, dark under them."""
    for i in range(n):
        u, v = x + i * 2 * side, y + i * dy; q = lambda e: f'~{u-side*L*0.55:.0f},{v+7+e} {u-side*L*0.1:.0f},{v+4+e} {u+side*L*0.35:.0f},{v-3+e} {u+side*L*0.6:.0f},{v-10+e}'
        T2(q(3), [3, 6, 5.4, 2], 'black:20140c'); T2(q(0), [1.4, 4.8, 4.6, 1.2], m); I2(q(-1.4), 1.2, D(m, 1.45))
def ragshirt(sk):
    SH = 'cloth:cfa468'; BN = 'bone:8c6a48'
    if True:   # Ricter and Dermot: a tan shirt with its sleeves torn off and holes worn over the ribs, olive breeches cut above the knee
        with chest(off=0.02):
            X('torso', -4, 126, SH, t=2.5); P('~-20,-4! 20,-4! 14,16 0,40! -14,16', sk, t=2.8, b=1); S('0,0 0,32', 5, 0.3, 0.1); [S2(q, 4, 0.3, 0.15) for q in ('~4,8 10,14 14,4',)]; L3('~20,-3 14,16 1,41', 2.4, D(SH, 0.8)); I('0,41 0,64', 2.4, D(SH, 0.4)); [(O(x, y, 2.4, 'leather:6c4418'), I(f'{-3},{y} {3},{y}', 1.8, 'leather:6c4418')) for y in (45, 52, 59) for x in (-3.4, 3.4)]
            [S2(q, 9, 0.35, 0.4) for q in ('~12,30 20,60 16,84', '~34,14 38,44 32,76', '~56,24 60,50 52,78', '~120,30 126,60 120,90', '~146,16 150,50 144,84', '~172,20 170,54 176,88')]; [Z2(q, 1.2, 9) for q in ('~18,20 50,18 50,60 22,62', '~140,20 176,20 172,60 140,60')]
            P2('~8,92! 30,86 62,82 98,86! 98,100! 70,104 36,100 14,99!', 'black:2c1c10', t=1.6, b=1); ribbones(66, 87, BN, 2, 9, 54); P2('~106,66! 128,62 156,72! 150,96! 124,98 106,90!', 'black:2c1c10', t=1.6, b=1); ribbones(130, 70, BN, 3, 10, 40)
            zz_ = '~0,94! 8,90 16,96! 26,86 40,90! 54,80 70,85! 84,78 98,82!'; I2(zz_, 3, D(SH, 0.55)); I2(zz_, 1.2, D(SH, 1.35)); I2('~104,64 122,58 140,64 158,70', 2.6, D(SH, 0.55))
            [(O(x, y, 2.4, D(SH, 0.45), ry=3), O(x, y + 0.4, 1.6, sk, ry=2)) for x, y in ((166, 58), (176, 64), (187, 60), (-168, 62), (-180, 57), (-190, 66), (196, 72), (170, 72), (-174, 74), (24, 104), (40, 108), (-30, 106), (-52, 109), (62, 108))]
            P('~-200,106! -60,108 0,105 60,108 200,106! 200,126! -200,126!', D(SH, 1.12), t=2, b=1); [S(f'~{x},104 {x+2},114 {x},124', 6, 0.3, 0.3) for x in range(-190, 200, 22)]
        with sleeves(off=0.012): X('arm', -8, 9, SH, t=2.5); I('-73,8 73,8', 2, D(SH, 0.5)); [S(f'~{x},-4 {x+2},7', 5, 0.35, 0.35) for x in (-50, -20, 10, 40, 60)]
        OL_ = 'cloth:3e4524'
        with hips(): X('torso', 108, 178, OL_, t=2); hb(OL_, False); rim('torso', 108, 117, OL_, 4)
        with belt(off=0.024): X('belt', 108, 128, OL_, t=2.5); rim('belt', 108, 116, D(OL_, 0.9), 4); [S2(q, 7, 0.4, 0.5) for q in ('~10,120 40,118 70,124', '~90,122 130,118 180,123')]
        with legs(): bareleg(OL_, sk, 36)
        sandals(sk)
with suit('leather322', 'rogue'): ragshirt('cloth:a4b6c8')   # Ricter
with suit('leather323', 'rogue'): ragshirt('cloth:b0b2d0')   # Dermot
SKK = 'cloth:a2beb0'
with suit('leather324', 'rogue'):   # Kegan Darkmar: a blue sleeveless shirt laced up its front, his ribs through the sides of it
    BU, BN = 'cloth:3c6286', 'bone:c4a064'
    with chest(off=0.02):
        X('torso', -4, 126, BU, t=2.5); Z('~-206,78 206,78 206,130 -206,130', 0.75, 14); P('~-30,-4! 30,-4! 26,18 14,34 10,50 0,62! -10,50 -14,34 -26,18', SKK, t=2.8, b=1); S('0,4 0,56', 5, 0.35, 0.15); [S2(q, 6, 0.3, 0.2) for q in ('~4,20 14,18 22,8', '~4,34 10,32 14,28')]; L3('~30,-3 26,18 14,34 10,50 1,63', 2.6, D(BU, 1.25)); I('0,62 0,126', 2.6, D(BU, 0.3)); [x_(0, y, 6, 4, 'cloth:1c2028', 1.6) for y in range(64, 122, 9)]
        [S2(q, 9, 0.4, 0.4) for q in ('~12,70 34,50 70,40', '~10,84 40,70 84,64', '~8,98 34,92 60,84', '~40,10 44,30 40,44', '~66,10 70,30 84,46', '~196,30 160,40 126,34', '~196,60 170,64 140,56', '~196,104 160,100 124,108')]; Z2('~34,14 64,14 64,40 40,46', 1.25, 9)
        for q in ('~38,102! 54,90 84,80 104,80! 104,108! 70,114 44,112!', '~110,72! 130,60 160,66! 166,86 150,104! 118,104 108,94!'): P2(q, 'black:140e10', t=1.6, b=1); I2(q, 2.4, D(BU, 0.55), closed=True)
        ribbones(72, 88, BN, 3, 9, 50); ribbones(134, 74, BN, 3, 12, 44)
    with sleeves(off=0.012): X('arm', -8, 8, BU, t=2.5); I('-73,7 73,7', 2, D(BU, 0.5))
    with belt(off=0.03):
        LB = 'leather:5c3020'; X('belt', 107, 134, LB, t=4, b=3); [I(f'-200,{y} 200,{y}', 2, D(LB, k)) for y, k in ((108.5, 1.6), (113, 0.45), (128, 0.45), (133, 0.5))]; [(P(f'{x-5.5},115.5 {x+5.5},115.5 {x+5.5},126 {x-5.5},126', 'black:140c0c', t=4.6, b=1), P(f'{x-4},117 {x+4},117 {x+4},124.5 {x-4},124.5', 'leather:4a3c80', t=5.6, b=2)) for x in range(-190, 200, 20) if abs(x) > 22]; bigbuckle('steel:b8b4ac', 'leather:54407c', 17, 13)
    with hips(): hb('cloth:4c4e2a', False)
    with legs(): bareleg('cloth:4c4e2a', SKK, 36)
    sandals(SKK)
SKA = 'cloth:98a860'
with suit('leather325', 'rogue'):   # Alina: a cropped top, breeches torn off at the knee
    TP, TR = 'cloth:5e5c38', 'cloth:7a7650'
    with chest(off=0.018, bulge=lambda x, y: 0.045 * np.exp(-((np.abs(x) - 27) / 17) ** 2 - ((y - 58) / 17) ** 2)):
        X('torso', -4, 126, SKA, t=1.5); [S(q, 7, 0.25, 0.2) for q in ('~-30,96 -26,110 -34,122', '~30,96 26,110 34,122', '~-14,88 0,92 14,88')]; S('0,90 0,104', 5, 0.25, 0.15); O(0, 109, 2.2, D(SKA, 0.45), ry=3); S('0,100 0,106', 4, 0.2, 0.1)
        P('~-26,-4! 0,6 26,-4! 40,14 60,40! 30,44 0,52 -30,44 -60,40! -40,14', 'cloth:8c9458', t=2, b=1); I('~-25,-3 0,7 25,-3', 1.6, D(SKA, 0.6)); I2('~27,-2 40,14 60,40', 1.6, D(SKA, 0.6)); S('0,10 0,44', 5, 0.25, 0.1); [S2(q, 6, 0.2, 0.25) for q in ('~4,16 18,22 34,14',)]   # (thin stuff to the neck, over a low bodice)
        P('~0,49! 14,37 30,33 48,36 84,50! 200,40! 200,84! 100,86 60,82 0,90 -60,82 -100,86 -200,84! -200,40! -84,50! -48,36 -30,33 -14,37', TP, t=4.5, b=3); I('~-200,41 -84,51 -48,37 -30,34 -14,38 0,50! 14,38 30,34 48,37 84,51 200,41', 3.6, D(TP, 0.5)); I('~-84,53 -48,39.4 -30,36.4 -14,40.4 0,52.4! 14,40.4 30,36.4 48,39.4 84,53', 1.3, D(TP, 1.5))
        [Z2(q, 1.35, 8) for q in ('~14,44 34,40 46,50 38,62 18,62',)]; [S2(q, 8, 0.4, 0.3) for q in ('~8,74 28,78 54,68', '~100,60 140,54 190,62', '~104,74 150,70 196,76')]; S('~0,54 0,82', 7, 0.5, 0.2); [S2(q, 5, 0.35, 0.35) for q in ('~56,48 62,60 60,74', '~70,52 74,64 70,78')]
        I('~-200,82 -100,84 -60,80 0,88 60,80 100,84 200,82', 3.4, D(TP, 0.55)); I('~-200,79.6 -100,81.6 -60,77.6 0,85.6 60,77.6 100,81.6 200,79.6', 1.3, D(TP, 1.4)); S2('200,4 200,38', 6, 0.35, 0.2); [S2(q, 7, 0.25, 0.25) for q in ('~196,96 180,108 184,122', '~150,14 170,22 176,36')]
    with belt(off=0.024):
        X('belt', 110, 128, TR, t=2.5); P2('~60,106! 104,106! 100,114 80,117 64,112!', SKA, t=3, b=1); rim('belt', 112, 119, D(TR, 0.92), 4); O(0, 116, 3.4, 'copper:9c8450'); [P2(f'{x-2},109 {x+2},109 {x+2},122 {x-2},122', D(TR, 1.15), t=5, b=1.5) for x in (36, 130, 170)]; [O2(x, 115, 2, 'leather:4c3418') for x in (150, 190)]
    with hips(): hb(TR, True); L3('~22,124 30,138 56,142 88,134', 1.8, D(TR, 0.7)); L3('~116,132 126,150 160,150 172,132', 1.8, D(TR, 0.75)); stitch('~20,126 28,141 56,145 88,137', D(TR, 1.4))
    with legs(): bareleg(TR, SKA, 44, 'cloth:744630'); [I(f'{x},-4 {x},34', 1.8, D(TR, 0.45)) for x in (31, -33)]
    sandals(SKA, 'leather:5c3018')

# ── The gentlemen ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────
CRM, BK = 'gold:ecd49c', 'cloth:201d22'
def scrollband(w, y, m, bg=None, step=24, h=5):
    """Leafy scrollwork right round between two rims."""
    n = round(2 * W[w] / step); s = 2 * W[w] / n
    for i in range(n):
        x = -W[w] + (i + 0.5) * s; k = 1 if i % 2 else -1
        for c, r in ((D(m, 0.3), 3.4), (m, 1.9)): [I('~' + ' '.join(f'{x+a*s/24:.1f},{y+k*b*h/5:.1f}' for a, b in q), r, c) for q in (((-13, 1), (-6, 5), (2, 3), (4, -2), (0, -4), (-3, -1)), ((2, 3), (8, 4), (12, 0)), ((5, 1), (8, -3), (12, -5)), ((-8, 3), (-9, -2), (-6, -5)))]
with suit('cloth320', 'mage'):   # Magistrate Burnside: a blue doublet laced over a white front, black sleeves in gilt cuffs, a figured grey sash
    BD = 'cloth:4f74c0'
    with chest(off=0.022):
        X('torso', -4, 126, BD, t=2.5); Z('~-206,-6 206,-6 206,18 -206,18', 1.18, 10); [S2(q, 8, 0.34, 0.35) for q in ('~36,40 48,64 40,96', '~52,30 66,58 60,92', '~76,56 80,80 72,98', '~124,40 130,66 122,94', '~146,26 152,60 144,96', '~176,30 172,60 178,94')]; I('-200,0 -200,98', 2.4, D(BD, 0.4)); I('200,0 200,98', 2.4, D(BD, 0.4)); Z2('~34,24 62,22 60,54 38,58', 1.2, 9)
        P('-14,8 14,8 15,112 -15,112', 'cloth:e2e0e4', t=3.5, b=1.5); [S(q, 6, 0.3, 0.2) for q in ('~-11,34 0,42 11,34', '~-11,50 0,57 11,50', '~-11,66 0,71 11,66', '~-11,82 0,86 11,82')]; I('0,14 0,100', 1.4, 'cloth:a8a4ac'); P2('14,4 21,4 22,112 15,112', BK, t=4.5, b=2); L3('24,2 25,112', 2.8, CRM)
        for y in (34, 49, 64, 79):
            I(f'~-34,{y} -16,{y+2} 0,{y+5} 16,{y+2} 34,{y}', 5.4, 'black:08080a'); I(f'~-34,{y} -16,{y+2} 0,{y+5} 16,{y+2} 34,{y}', 3.4, 'cloth:34303a'); I(f'~-30,{y-0.8} -16,{y+1} 0,{y+4} 16,{y+1} 30,{y-0.8}', 1.1, 'cloth:78747e')
            for c in (34, 183, -183, -34): O(c, y, 5, CRM); O(c, y, 2.6, 'black:141014')
            [(I(f'{s*184},{y} {s*200},{y}', 5, 'black:08080a'), I(f'{s*184},{y-0.4} {s*200},{y-0.4}', 3, 'cloth:3a3640')) for s in (1, -1)]
        X('torso', 98, 108, 'gold:c8842c', t=5.5, b=3); I('-200,99.4 200,99.4', 1.4, 'gold:f0c878'); I('-200,107 200,107', 2.2, 'black:1c100a'); [P2(f'{x-3},97 {x+3},97 {x+3},109 {x-3},109', 'cloth:2c2420', t=6.2, b=1.5) for x in (32, 60, 120, 170)]; P('~-7,90! 0,87 7,90! 9,106 6,116! -6,116! -9,106', 'cloth:26242c', t=9, b=4, dome=True); [I(f'~{x*0.6},90 {x},102 {x*0.8},115', 1.4, 'cloth:6c6874') for x in (-5, -1.6, 1.6, 5)]
        P2('~0,8! 12,6 24,-4! 40,-4! 34,8 16,17 0,20!', D(BD, 0.7), t=6, b=3); L3('~1,8 12,6 25,-4', 2.4, CRM); L3('~1,20 16,17 35,8 41,-4', 2.6, CRM); P('~-9,-4! 9,-4! 0,6!', SK, t=3, b=1)
    with collar(lean=0.10, root=8): P('~-200,-8! -60,-8 -18,2! -18,12! -200,12!', BK, t=4, b=2.5); P('~200,-8! 60,-8 18,2! 18,12! 200,12!', BK, t=4, b=2.5); I('~-200,-7 -60,-7 -19,3', 2.8, CRM); I('~200,-7 60,-7 19,3', 2.8, CRM)
    with gown(flare=[(-4, 0.006), (18, 0.01), (26, 0.006), (60, 0.016), (88, 0.034), (112, 0.03)], thick=0.012):
        X('gown', 8, 114, BK, t=2); [S(q, 10, 0.4, 0.75) for q in ('~4,30 20,54 12,84', '~40,28 50,56 40,90', '~-30,30 -38,60 -30,88', '~62,34 68,60 62,88', '~-60,36 -56,60 -62,88')]; P('~-73,-6! 73,-6! 73,18! 60,21 48,17 37,22 24,18 10,22 -4,18 -20,22 -40,18 -56,21 -73,18!', BD, t=4.5, b=4); Z('~4,-4 70,-4 66,8 8,8', 1.2, 7); I('~-73,18 -56,21 -40,18 -20,22 -4,18 10,22 24,18 37,22 48,17 60,21 73,18', 2.2, D(BD, 0.35)); [S(f'~{x},2 {x+2},14', 6, 0.3, 0.3) for x in (-50, -20, 14, 40, 60)]
    with gloves(off=0.045, flare=[(92, 0.0), (124, 0.012)]): X('hand', 94, 124, BK, t=3, b=2); scrollband('hand', 109, CRM, step=24, h=5.4); rim('hand', 93, 101, 'gold:d89a44', 7, 1.5); rim('hand', 117, 125, 'gold:d89a44', 7, 1.5)
    with belt(off=0.03):
        GS = 'cloth:6c687c'; X('belt', 108, 138, GS, t=3.5, b=3); P('-200,115 200,115 200,130 -200,130', 'cloth:2a2834', t=4, b=1); scrollband('belt', 122.5, 'steel:9a96ac', step=22, h=5); [rim('belt', y, y + 5, D(GS, 1.15), 5) for y in (109, 131)]
    TL = 'cloth:3f7084'
    with hips(): hb(TL); ln('~-1,132 -5,138 -3,146', 1.8, 'leather:5c5048'); ln('~1,132 6,138 5,145', 1.8, 'leather:5c5048'); O(0, 131, 2.6, 'leather:5c5048')
    with legs():
        lb(TL, 14, 88); P('~-18,40! 2,37 18,40! 20,52 16,58! -14,59! -20,50', 'leather:565c64', t=4.5, b=2.5); [S(q, 5, 0.35, 0.4) for q in ('~-12,46 0,43 12,47', '~-10,54 2,51 12,54')]; I('~-18,40 2,37 18,40 20,52 16,58 -14,59 -20,50', 1.6, 'cloth:20303a', closed=True); X('leg', 61, 88, 'leather:3c3e48', t=3.5, b=2.5); I('-66,61.5 66,61.5', 1.8, 'leather:18181c'); wr('leg', 62, 80, 5, 2)
        P('~22,56! 48,56! 50,76! 20,76!', 'steel:b8b4ac', t=6.5, b=2.5); P('~26,60! 44,60! 46,74! 24,74!', 'leather:1c1a1c', t=7, b=1); [ln(q, 2, 'steel:c8c0a8') for q in ('29,60 29,73', '41,60 41,73')]
    SL = 'leather:3a4e58'
    with boots(flare=[(54, 0.034), (66, 0.038), (80, 0.024), (94, 0.002), (150, 0)]):
        X('boot', 64, 157, SL, t=2.5); X('boot', 64, 71, 'leather:2c343c', t=4.5, b=2.5); I('-66,64.8 66,64.8', 1.6, 'leather:687880'); wr('boot', 72, 88, 4, 7, s=6); X('boot', 89, 112, 'leather:32323a', t=3.5, b=2.5); I('-66,90 66,90', 2, 'leather:74747e'); [S(f'~-66,{y} 0,{y+2} 66,{y}', 6, 0.4, 0.4) for y in (97, 105)]; X('boot', 110, 157, 'leather:28282c', t=3); creases('leather:28282c')

with suit('cloth321', 'mage'):   # Clerk Horrace Whitesteed: a russet waistcoat with gilt buttons over a dark shirt, cuffs worked with flames
    RV, DK, GD = 'cloth:582014', 'cloth:33221c', 'gold:b88428'
    with chest(off=0.02):
        X('torso', -4, 126, DK, t=2.5); [S2(q, 8, 0.4, 0.5) for q in ('~16,92 50,96 90,90', '~20,104 60,108 98,102', '~196,96 150,92 110,98')]; P2('~4,-4! 10,-4! 4,18!', SK, t=3, b=1); P2('0,14 8,8 7,30 7,126 0,126', GD, t=4.5, b=2); I('0,14 0,126', 2.2, 'black:241408'); [I2('6,16 5.6,126', 1.4, D(GD, 0.5)), I2('3.6,18 3.4,126', 1.1, D(GD, 1.45))]
        P2('~24,-4! 200,-4! 200,88! 110,90 70,90! 44,88 34,82! 30,60 22,36 26,14 34,6!', RV, t=5, b=3); q = '~198,88 110,90 70,90 44,88 34,82 30,60 22,36 26,14 34,6'; I2(q, 3.4, D(RV, 0.45)); I2(q, 1.6, 'cloth:b08c80'); [S2(q, 9, 0.34, 0.36) for q in ('~40,30 60,34 84,28', '~38,48 64,50 92,46', '~40,66 66,70 96,64', '~110,30 150,36 196,30', '~108,52 150,58 196,50', '~110,74 150,78 196,72')]; [Z2(q, 1.22, 9) for q in ('~40,20 70,20 70,54 38,56', '~130,20 176,20 170,60 134,60')]
        [(O2(x, y, 3.2, GD), O2(x - 0.6, y - 1, 1.2, D(GD, 1.6))) for x, y in ((29, 16), (28, 34), (32, 52), (36, 70))]; ln('~11,-3 8,10 1,16', 1.8, D(GD, 0.8)); X('torso', 109, 115, GD, t=4, b=2); I('-200,114 200,114', 1.6, D(GD, 0.4))
    with collar(lean=0.08, root=8): P('~-200,-14! -70,-14 -16,-4! -12,12! -200,12!', D(DK, 0.95), t=4, b=3); P('~200,-14! 70,-14 16,-4! 12,12! 200,12!', D(DK, 0.95), t=4, b=3); I('~-200,-13 -70,-13 -17,-3 -13,11', 2, 'cloth:7c6458'); I('~200,-13 70,-13 17,-3 13,11', 2, 'cloth:7c6458')
    with gown(flare=[(0, 0.004), (60, 0.012), (88, 0.022), (104, 0.004)], thick=0.012):
        X('gown', -4, 114, 'cloth:70564a', t=2); [S(q, 10, 0.45, 0.4) for q in ('~4,16 30,26 66,18', '~-30,34 4,42 40,34', '~20,50 46,58 72,52', '~-60,60 -20,68 10,62', '~0,74 34,82 66,76', '~-60,84 -30,90 0,86')]; Z('~-80,56 80,56 80,112 -80,112', 0.5, 16); Z('~10,2 60,2 60,34 12,36', 1.2, 9)
    with gloves(off=0.036, flare=[(94, 0.004), (124, 0.0)]):
        X('hand', 95, 123, 'cloth:c43a1c', t=3, b=2)
        for i, x in enumerate(range(-61, 74, 24)): [(P(q, 'gold:ecb034', t=5, b=1.5)) for q in (f'~{x-11},118! {x-9},109 {x-3},111! {x-5},101! {x+3},106 {x+4},112! {x+9},103! {x+11},112 {x+8},118! {x+1},114',)]; I(f'~{x-7},116 {x-2},113 {x+2},117', 1.4, 'cloth:e06c1c')
        rim('hand', 94, 99, GD, 6); rim('hand', 118, 124, GD, 6)
    with belt():
        LT = 'leather:8a5a2c'; X('belt', 107, 136, LT, t=4, b=3); P2('110,107 200,107 200,136 110,136', 'leather:a09c6c', t=4.2, b=2); [I(f'-200,{y} 200,{y}', 1.8, D(LT, k)) for y, k in ((108.6, 1.5), (113, 0.5), (130, 0.5), (135, 0.4))]; [O2(x, 121, 3.4, 'steel:c8ccc4') for x in (62, 88, 126, 144, 162, 182, 200)]
        CP = 'copper:c07c4c'; pl('~-19,104! -8,109 8,109 19,104! 15,121 19,138! 8,133 -8,133 -19,138! -15,121', CP, D(CP, 1.5), 8, 3); pl('~-9,113! 9,113! 7,121 9,129! -9,129! -7,121', 'leather:5c2c1c', D(CP, 0.6), 8.6, 2); [pl(f'~{s*24},109! {s*40},112! {s*36},121 {s*40},130! {s*24},133! {s*27},121', CP, D(CP, 1.4), 7, 2.6) for s in (1, -1)]
    TB = 'cloth:6c4a38'
    def lacing(x, y0, y1): P(f'{x-6},{y0} {x+6},{y0} {x+6},{y1} {x-6},{y1}', 'leather:241610', t=2.5, b=1); [(I(f'~{x-4},{y} {x+4},{y+5} {x-4},{y+10}', 3, 'black:140c06'), I(f'~{x-4},{y} {x+4},{y+5} {x-4},{y+10}', 1.8, GD), I(f'~{x+4},{y} {x-4},{y+5} {x+4},{y+10}', 1.8, D(GD, 0.8))) for y in range(int(y0), int(y1) - 6, 10)]; [I(f'{x+s*6.4},{y0} {x+s*6.4},{y1}', 1.8, D(GD, 0.7)) for s in (1, -1)]
    with hips(): hb(TB, False); [lacing(s * 100, 124, 178) for s in (1, -1)]
    with legs(): lb(TB, 17, 88, False); lacing(33, -4, 54); X('leg', 53, 60, 'gold:b07828', t=4.5, b=2.5); X('leg', 59, 88, 'leather:7c5638', t=3, b=2); I('-66,60 66,60', 1.8, 'leather:2c1a10')
    with boots(flare=FLARE):
        X('boot', 80, 157, 'leather:652a18', t=2.5); X('boot', 62, 84, 'leather:665214', t=4, b=4); I('-66,63 66,63', 1.6, 'leather:a08a34'); Z('~-70,76 70,76 70,88 -70,88', 0.6, 5); [S(f'~{x},84 {x*0.9},104', 7, 0.35, 0.4) for x in (-52, -30, -8, 14, 36, 58)]; wr('boot', 64, 80, 3, 2, s=6); X('boot', 106, 157, 'leather:2c3018', t=3.5, b=2.5); I('-66,107 66,107', 2, 'leather:101208'); creases('leather:2c3018')

def waistcoat(shirt, vest, g, belly=None, low=None):
    """A waistcoat cut away from a frilled, buttoned shirt, bound in two gilt cords that curl at its corners; a watch chain."""
    k = dict(bulge=belly) if belly else {}
    with chest(off=0.02, **k):
        X('torso', -4, 126, low or shirt, t=2.5); P('-17,-4 17,-4 19,126 -19,126', shirt, t=3.4, b=2); [S2(q, 7, 0.32, 0.35) for q in ('~24,96 50,100 90,94', '~22,108 60,112 98,106', '~26,120 60,122 96,118', '~196,98 150,102 110,96', '~196,112 156,108 112,114')]
        [I2(f'~{x},{12} {x+1},50 {x},84 {x+1},124', 1.6, D(shirt, 0.6)) for x in (10, 16)]; [S2(f'~11,{y} 14,{y+3} 17,{y}', 4, 0.4, 0.4) for y in range(18, 122, 9)]; [(O2(4.4, y, 2.5, 'copper:8a5a30', ry=3), O2(4, y - 0.8, 0.9, 'copper:d8a878')) for y in range(28, 122, 13)]
        P2('~34,-4! 200,-4! 200,94! 110,95 70,94! 48,96 32,92! 27,74 24,44 19,24 24,10!', vest, t=5.5, b=3.5); Z('~-206,58 206,58 206,100 -206,100', 0.72, 12); [S2(q, 9, 0.34, 0.36) for q in ('~40,30 60,36 86,30', '~36,50 64,54 92,48', '~110,28 150,34 194,28', '~108,50 150,56 196,48')]; [Z2(q, 1.28, 9) for q in ('~40,14 70,14 70,42 38,44', '~130,14 176,14 170,48 134,48')]
        for d, c in ((0, g), (7.5, D(g, 0.85))): q = f'~198,{92-d} 110,{93-d} 84,{90-d} 66,{84-d} 54,{86-d}'; I2(q, 4.8, D(g, 0.28)); I2(q, 3, c); I2(q, 1.1, D(g, 1.6))
        for q in ('~54,86 40,92 31,88 33,79 41,79 41,85', '~30,82 28,66 24,44 19,25 24,10'): I2(q, 5.4, D(g, 0.28)); I2(q, 3.4, g); I2(q, 1.2, D(g, 1.6))
        O2(37, 84, 3, D(g, 1.2)); chain_(-16, 16, 26, 11, g, 11, 2.4); chain_(-15, 15, 20, 7, D(g, 0.85), 9, 2)
        P2('~0,16! 10,8 20,-4! 46,-4! 42,12! 26,22! 12,16 0,22!', shirt, t=7, b=3); I2('~1,21 12,16 26,22 42,12 46,-2', 1.6, D(shirt, 0.55)); P('~-12,-4! 12,-4! 6,6 0,12! -6,6', SK, t=4, b=1); S2('~14,10 24,14 34,6', 5, 0.25, 0.25); P2('~200,-4! 150,-4! 156,8 176,10 200,12!', shirt, t=7, b=2.5); I2('~200,11 176,9 156,7', 1.5, D(shirt, 0.55))
def shirtsleeve(m, y1=112, band=None, low=None):
    """A full sleeve gathered at the wrist."""
    with gown(flare=[(-4, 0.004), (30, 0.012), (50, 0.008), (84, 0.024), (98, 0.004), (112, 0.008)], thick=0.012):
        X('gown', -4, y1, m, t=2); [S(q, 10, 0.24, 0.3) for q in ('~4,10 30,22 66,12', '~-40,24 -10,34 30,28', '~20,42 46,50 72,44', '~-70,48 -40,56 -8,50', '~-6,58 34,62 66,56')]; [S(f'~{x},64 {x+3},78 {x},94', 7, 0.28, 0.3) for x in range(-64, 73, 15)]; Z('~14,8 56,8 56,40 16,42', 1.12, 9); Z('~14,66 56,66 56,88 16,88', 1.1, 9)
        if low: Z('~-80,60 80,60 80,116 -80,116', low, 16)
    if band:   # (its cuff, down over the wrist)
        with gloves(off=0.036, flare=[(98, 0.006), (124, 0.004)]): X('hand', 99, 124, m, t=3, b=3); [S(f'~{x},102 {x+2},109', 5, 0.3, 0.3) for x in range(-66, 73, 13)]; I('-73,111 73,111', 6, D(band, 0.35)); I('-73,111 73,111', 3.6, band); I('-73,110 73,110', 1.2, D(band, 1.5)); I('-73,123 73,123', 1.6, D(m, 0.6))
with suit('leather326', 'rogue'):   # Baron Vardus: a deep blue waistcoat, white sleeves, a teal belt, black breeches patched down the side
    waistcoat('cloth:d6cec0', 'cloth:2a3468', 'gold:c08238', None, 'cloth:a69a86'); shirtsleeve('cloth:e4e6f0', 112, 'gold:b8923c'); hookbelt('leather:286468', 'copper:b87c60', 'steel:98a8a4')
    BL2, PT = 'cloth:36333c', 'cloth:56787c'
    with hips(): hb(BL2, False); P2('~80,130! 92,124 112,124 124,132! 126,178! 78,178!', PT, t=4, b=2); I2('~79,178 80,131 92,125 112,125 124,133 125,178', 1.8, D(PT, 1.5)); [x_(s * 100, 144, 4.5, 6, 'cloth:4c5c28', 2) for s in (1, -1)]
    with legs(): lb(BL2, 22, 88, False); P('~8,-4! 58,-4! 60,26 52,46 34,54! 16,44 8,24', PT, t=4, b=2); I('~8,-4 8,24 16,44 34,54 52,46 60,26 58,-4', 1.8, D(PT, 1.5)); I('~6,-4 6,25 14,46 34,56.4 54,48 62,26 60,-4', 1.6, D(BL2, 0.4)); [S(q, 7, 0.35, 0.35) for q in ('~14,12 32,18 54,10', '~14,30 34,34 52,28')]; x_(32, 42, 4, 5, 'cloth:4c5c28', 2)
    with boots(flare=FLARE):
        MR = 'leather:62281c'; X('boot', 76, 157, MR, t=2.5); X('boot', 62, 80, 'leather:3a2c36', t=5, b=4); I('-66,63.4 66,63.4', 1.6, 'leather:7c6474'); I('-66,79 66,79', 2, 'leather:140c10'); wr('boot', 64, 78, 3, 9, s=6); wr('boot', 82, 104, 6, 5, s=7); creases(MR); I('~-50,136 0,130 50,136', 1.8, D(MR, 0.5))

BELLY = lambda x, y: 0.075 * np.exp(-((y - 98) / 34) ** 2) * (0.62 + 0.38 * np.cos(x / 200 * np.pi))
with suit('leather327', 'rogue'):   # Mayor Quimby: the same waistcoat in purple over a broad belly, gilt cuffs, belt and boots
    GQ = 'gold:c8922c'; waistcoat('cloth:d2ccbe', 'cloth:4e2264', GQ, BELLY, 'cloth:b8b0a0'); shirtsleeve('cloth:d8d4c8', 114, None, 0.85)
    HQ, PH_ = dict(slot='head', on='head', both=False), 'cloth:702c5c'
    with helm(off=0.03): O(-44, 147, 19, 'gold:d0a050'); O(-44, 147, 14.5, 'steel:c4ccd4'); [I(q, 2.6, 'steel:f4f8fc') for q in ('~-52,142 -47,138 -41,138',)]   # (his eyeglass)
    with form(hatrow(1.79, 0.415, 0.455), hatrow(1.90, 0.425, 0.465), hatrow(2.01, 0.415, 0.455), **HQ, thick=0.022, step=(7, 10)):   # (his hat's band)
        P('-50,0 50,0 50,80 -50,80', PH_, t=3, b=2); [S(q, 6, 0.4, 0.4) for q in ('~-48,60 -30,40 -10,52', '~48,60 30,40 10,52', '~-20,20 0,30 20,20', '~-46,24 -34,34 -22,22', '~46,24 34,34 22,22')]; P('-50,-2 50,-2 50,10 -50,10', D(PH_, 0.75), t=5, b=2); [I(f'-50,{y} 50,{y}', w, GQ) for y, w in ((11, 1.7), (76, 2.4))]
    arc = lambda up, rx, rz, a, b, n=9: ' '.join(f'{rx*math.sin(q):.3f},{up:.3f},{rz*math.cos(q):.3f}' for q in np.radians(np.linspace(a, b, n)))
    with form(arc(2.00, 0.41, 0.45, -202.5, 157.5), arc(2.17, 0.60, 0.64, -202.5, 157.5), **HQ, thick=0.02, step=(6, 10), hard=True): P('-50,0 50,0 50,80 -50,80', PH_, t=3, b=2); [I(f'-50,{y} 50,{y}', w, GQ) for y, w in ((4, 3.4), (76, 3.4))]; [S(f'{x},8 {x},70', 5, 0.35, 0.3) for x in range(-48, 50, 8)]   # (its crown)
    with form(arc(2.168, 0.60, 0.64, -202.5, 157.5), arc(2.16, 0.30, 0.32, -202.5, 157.5), arc(2.155, 0.004, 0.004, -202.5, 157.5), **HQ, thick=0.012, step=(8, 12), hard=True): P('-50,0 50,0 50,80 -50,80', D(PH_, 0.9), t=3, b=2); I('-50,4 50,4', 3, GQ); [S(f'{x},6 {x},70', 6, 0.3, 0.3) for x in (-37, -12, 12, 37)]
    with form(arc(1.985, 0.435, 0.475, -34, 34), arc(1.90, 0.442, 0.482, -34, 34), arc(1.80, 0.43, 0.47, -34, 34), **HQ, thick=0.012, step=(8, 12)):   # (folded over before, piped in gilt)
        for s in (1, -1): P(f'~{s*2},0! {s*49},0! {s*46},30 {s*36},62! {s*24},50 {s*12},58! {s*4},34', D(PH_, 1.12), t=4, b=2.5); I(f'~{s*2},1 {s*4},34 {s*12},57 {s*24},49 {s*36},61 {s*45},30 {s*48},1', 4.4, D(GQ, 0.35)); I(f'~{s*2},1 {s*4},34 {s*12},57 {s*24},49 {s*36},61 {s*45},30 {s*48},1', 2.8, GQ); S(f'~{s*14},8 {s*22},24 {s*20},44', 8, 0.4, 0.4); S(f'~{s*34},8 {s*36},24 {s*32},46', 8, 0.4, 0.4)
        P('~0,20! 4,40 0,74! -4,40', GQ, t=5, b=2)
    CB = 'leather:6c4818'
    for a, two in ((0, False), (45, True), (90, True)):   # (its gilt boards, one to a side)
        with form(arc(2.005, 0.425, 0.465, a + 22.5, a - 22.5, 2), arc(2.172, 0.625, 0.665, a + 22.5, a - 22.5, 2), slot='head', on='head', both=two, thick=0.014, step=(12, 14), hard=True):
            P('-49,0 49,0 49,80 -49,80', CB, t=4, b=2); S('-48,40 48,40', 12, 0.3, 0.3); [(I(q, 7, D(GQ, 0.3)), I(q, 5, GQ), I(q, 1.6, D(GQ, 1.6))) for q in ('-49,5 49,5', '-49,75 49,75', '-47,5 -47,75', '47,5 47,75')]
            for s in (1, -1): [(I(q, 7.5, D(GQ, 0.25)), I(q, 5, GQ), I(q, 1.7, D(GQ, 1.6))) for q in (f'{s*7},12 {s*7},68', f'~{s*7},16 {s*20},13 {s*28},24 {s*21},35 {s*13},29', f'~{s*7},64 {s*20},67 {s*28},56 {s*21},45 {s*13},51')]
            [(I(f'-7,{y} 7,{y}', 7, D(GQ, 0.25)), I(f'-7,{y} 7,{y}', 4.6, GQ)) for y in (24, 56)]
    with gloves(off=0.04, flare=[(86, 0.004), (124, 0.012)]):
        CB = 'leather:6c4818'; X('hand', 88, 125, CB, t=3, b=2.5); rim('hand', 87, 93, GQ, 6); rim('hand', 111, 116, GQ, 6); X('hand', 118, 125, 'cloth:a8a496', t=4, b=2); [I(f'-73,{y} 73,{y}', 1.4, D(CB, k)) for y, k in ((96, 0.5), (109, 0.5))]
        for x in (37, -36, 0.5, -72): [(I('~' + ' '.join(f'{x+s*a},{b+12}' for a, b in q), 4, D(GQ, 0.3)), I('~' + ' '.join(f'{x+s*a},{b+12}' for a, b in q), 2.4, GQ)) for s in (1, -1) for q in (((2, 97), (2, 90), (4, 84), (10, 84), (11, 89), (7, 90)), ((3, 97), (9, 98), (13, 94)))]
    giltbelt('leather:70501a', GQ); NOW[0].pieces[-1].k['bulge'] = BELLY
    PU, PO = 'cloth:6a2a5c', 'cloth:804254'
    with hips(bulge=BELLY): hb(PU, False); P2('~44,118! 104,118! 200,118! 200,178! 56,178! 52,140', PO, t=1.8, b=1); [S2(q, 9, 0.5, 0.6) for q in ('~66,140 90,134 130,142', '~70,160 110,152 150,164', '~150,136 176,144 196,138')]; L3('~46,120 53,140 56,178', 1.8, GQ); L3('~150,126 144,150 140,178', 1.6, GQ)
    with legs():
        lb(PU, 25, 88, False); P('~14,-4! 66,-4! 66,60! 14,60! 12,30', PO, t=2, b=1); P('-66,-4 -34,-4 -34,60 -66,60', PO, t=2, b=1); wr('leg', 0, 48, 7, 4, 14, 66); L3('~13,-4 11,30 14,50', 1.8, GQ); I('~-50,-4 -48,24 -50,52', 3.2, D(GQ, 0.3)); I('~-50,-4 -48,24 -50,52', 1.8, GQ)
        P('~-66,58! -34,60 -10,56 14,48! 36,56 66,58! 66,90! -66,90!', 'cloth:4c4c88', t=3, b=2); [S(f'~{x},60 {x+1},76', 6, 0.5, 0.6) for x in range(-60, 67, 11)]; q = '~-66,57 -34,59 -10,55 14,47! 36,55 66,57'; I(q, 4.6, D(GQ, 0.3)); I(q, 2.8, GQ)
    with boots(flare=[(56, 0.03), (90, 0.026), (102, 0.014), (108, 0.004), (150, 0.006)]):
        DB, SH_ = 'leather:4c3030', 'leather:54343a'; X('boot', 60, 106, DB, t=2.5); [S(f'~-66,{y} -20,{y+3} 20,{y-1} 66,{y}', 6, 0.5, 0.5) for y in (76, 84, 92)]; P('~-66,66! -20,68 0,74! 20,68 66,66! 66,74! 20,76 0,82! -20,76 -66,74!', GQ, t=6.5, b=3); I('~-66,67.4 -20,69.4 0,75.4 20,69.4 66,67.4', 1.4, D(GQ, 1.6)); rim('boot', 98, 106, GQ, 7)
        for x in (33, -33, 66, -66): [(I('~' + ' '.join(f'{x+s*a},{b}' for a, b in q), 4.6, D(GQ, 0.3)), I('~' + ' '.join(f'{x+s*a},{b}' for a, b in q), 2.8, GQ), I('~' + ' '.join(f'{x+s*a-0.4},{b-0.6}' for a, b in q), 1, D(GQ, 1.6))) for s in (1, -1) for q in (((2, 97), (2, 86), (3, 79), (9, 78), (11, 83), (7, 85)), ((3, 90), (9, 90), (10, 95), (6, 96)))]
        X('boot', 105, 157, SH_, t=3.5, b=3); creases(SH_); Z('~-20,128 0,124 20,128 14,146 -14,146', 1.45, 6)

# ── The jailor and the hunter ─────────────────────────────────────────────────────────────────────────────────────────────────────
SKJ, BDG, TEAL = 'cloth:744a2e', 'cloth:d0c4a0', 'cloth:447a94'
def torso(sk, hair=None):
    """A bare chest: breast, ribs, stomach, shoulder blades, spine."""
    X('torso', -4, 126, sk, t=1.5); dk = D(sk, 0.35); [S2(q, 9, 0.42, 0.28) for q in ('~3,50 20,56 44,54 66,42', '~18,-2 34,6 60,8')]; S('~0,8 0,48', 6, 0.42, 0.22); S('0,56 0,112', 5, 0.35, 0.2); [S2(q, 6, 0.32, 0.22) for q in ('~3,70 14,73 24,69', '~3,86 14,89 24,85', '~3,101 14,104 23,100', '~28,60 27,84 34,112', '~46,68 56,70 66,64', '~48,80 60,82 72,76', '~52,92 64,94 76,88')]; [Z2(q, 1.24, 8) for q in ('~14,20 48,18 54,38 20,44', '~5,60 22,60 22,68 5,68', '~5,76 22,76 22,84 5,84', '~5,92 21,92 21,98 5,98')]
    [(O2(47, 43, 3.6, D(sk, 0.62)), O2(47, 43, 1.6, D(sk, 0.42)))]; O(0, 110, 1.8, dk, ry=2.6); S2('~198,4 199,60 198,122', 7, 0.45, 0.28); [S2(q, 9, 0.38, 0.28) for q in ('~182,24 160,30 146,50 160,66 184,60', '~140,16 124,34 122,60', '~186,84 160,78 130,88', '~184,100 176,114 180,124')]; [Z2(q, 1.2, 8) for q in ('~180,34 156,38 158,56 182,54', '~186,88 176,90 176,112 188,112')]
    if hair: g = np.random.default_rng(5); [I(f'~{x:.1f},{y:.1f} {x+u:.1f},{y+3:.1f} {x+u*1.4:.1f},{y+6:.1f}', 0.9, hair) for x, y, u in zip(np.concatenate([g.normal(0, 15, 60), g.normal(0, 3, 24)]), np.concatenate([g.normal(34, 9, 60), g.uniform(50, 116, 24)]), g.uniform(-2.5, 2.5, 84))]
with suit('leather328', 'rogue'):   # Jailor Borhuin: stripped to the waist, arms, hands and legs bound in linen, gilt buckles on a wine belt
    with chest(off=0.012): torso(SKJ, 'cloth:3c2216')
    with sleeves(off=0.016): wraps('arm', (24, 32, 40), BDG, 3, h=10); zig(23, -4, BDG, 12, -73, 73, 4, 6, t=5)
    with bracers(off=0.02, flare=[(58, 0.004), (76, 0.01), (100, 0.0)]): wraps('fore', (60, 69, 78, 87), BDG, 4, h=11)
    giltbelt('leather:642e38', 'gold:e09c24')
    with gloves(off=0.015): X('hand', 107, 141, 'cloth:6c6840', t=2.5); wraps('hand', (106, 114), 'cloth:747048', 6, 0.3, 9); P('~2,128! 30,122 68,126! 68,133! 32,129 2,136!', 'cloth:7c7850', t=5, b=2); I('-73,139.6 73,139.6', 1.8, 'cloth:302c18')
    with hips(): hb(TEAL); ln('~-1,132 -5,138 -3,147', 1.8, 'leather:4c3c34'); ln('~1,132 6,138 5,146', 1.8, 'leather:4c3c34')
    with legs(off=0.014): lb(TEAL, 31, 88); wraps('leg', (26, 38, 48, 58), BDG, 8, 0.3, 12); zig(69, 6, D(BDG, 0.85), 11, -66, 66, 4, 3, t=4.4)
    with boots(): X('boot', 72, 157, D(TEAL, 0.95), t=1.8); wr('boot', 78, 92, 4, 3, s=6); [drop(x, 84, 6) for x in (-42, -21, 21, 42)]; X('boot', 94, 104, 'leather:2c2a2e', t=3.5, b=2.5); zig(95, -4, 'leather:2c2a2e', 14, -66, 66, 4, 4, t=3); X('boot', 103, 157, 'leather:3a4654', t=3); I('-66,104 66,104', 1.8, 'leather:14181e'); creases('leather:3a4654')

HD, PF = 'leather:5c4630', 'cloth:d8b0ac'
with suit('leather329', 'rogue'):   # Harold Lane: a big game hunter: scaled hide on his shoulders with tusks through it, furred gauntlets, a copper cloak
    OG = 'cloth:7a4a18'
    with chest(off=0.02):
        X('torso', -4, 126, OG, t=2.5); Z('~-206,70 206,70 206,130 -206,130', 0.72, 16); [S2(q, 9, 0.35, 0.4) for q in ('~16,60 34,80 28,112', '~38,30 50,60 44,104', '~62,30 70,60 64,100', '~20,34 44,40 78,34', '~120,30 126,66 120,108', '~150,30 154,66 148,108')]; Z2('~20,24 60,22 60,54 24,58', 1.22, 9)
        P('~-20,-4! 20,-4! 13,10 0,24! -13,10', SK, t=3, b=1); S('0,2 0,18', 5, 0.35, 0.1); ST = 'cloth:8c8c44'; P('~-5,22! 5,22! 7,70 6,112! 0,118! -6,112! -7,70', ST, t=4.5, b=2); I('0,40 0,112', 1.8, D(ST, 0.45)); I2('~6,24 8,70 7,112', 1.8, D(OG, 0.45)); YG = 'gold:c0a024'; L3('~20,-3 13,10 1,26', 3.4, YG); [I(f'-5,{y} 0,{y+4} 5,{y}', 2.6, D(YG, 0.35)) for y in range(26, 58, 7)]; [I(f'-5,{y-1} 0,{y+3} 5,{y-1}', 1.8, YG) for y in range(26, 58, 7)]; O(0, 62, 3, YG); P2('~24,-4! 50,-4! 50,8 38,14 26,10!', YG, t=6, b=3); [I2(f'~{x},-2 {x+1},10', 1.2, D(YG, 0.5)) for x in (30, 36, 42)]
    with gown(thick=0.012): X('gown', -4, 74, OG, t=2); [S(q, 10, 0.4, 0.4) for q in ('~4,16 30,26 66,18', '~-30,34 4,42 40,34', '~20,44 46,52 72,46', '~-60,20 -30,30 0,24')]; Z('~-80,40 80,40 80,80 -80,80', 0.7, 12)
    with form('0.20,1.33,-0.20 0.10,1.36,-0.25 0,1.37,-0.27 -0.10,1.36,-0.25 -0.20,1.33,-0.20', '0.22,1.12,-0.29 0.11,1.12,-0.32 0,1.12,-0.33 -0.11,1.12,-0.32 -0.22,1.12,-0.29', '0.26,0.72,-0.36 0.13,0.72,-0.385 0,0.72,-0.37 -0.13,0.72,-0.385 -0.26,0.72,-0.36', '0.32,0.20,-0.43 0.16,0.20,-0.47 0,0.20,-0.45 -0.16,0.20,-0.47 -0.32,0.20,-0.43', slot='chest', on='chest', both=False, thick=0.018, step=(8, 8)):   # (his cloak)
        CK, CG = 'cloth:7e4e34', 'gold:b8942c'; P('-50,0 50,0 50,80 -50,80', CK, t=3, b=2); [S2(f'~{x},18 {x+2},44 {x},66', 7, 0.16, 0.18) for x in (8, 20, 32)]; Z('~-34,24 34,24 34,48 -34,48', 1.2, 9); P2('41,10 50,10 50,80 41,80', D(CK, 0.8), t=4.5, b=2); I2('41,12 41,80', 1.5, 'gold:d08c4c'); [(O2(45.5, y, 2.7, CG), O2(45.5, y, 1.1, D(CG, 0.35))) for y in range(18, 80, 9)]
        P('~-50,0! 50,0! 50,14! 34,18 0,29! -34,18 -50,14!', D(CK, 0.85), t=5.5, b=3); I('~-50,14 -34,18 0,29 34,18 50,14', 2, 'gold:e0a860'); [O2(x, y, 2.1, CG) for x, y in ((42, 11.5), (30, 14.5), (18, 19), (0, 25))]; P('~-40,0! 40,0! 34,9! 22,13 0,20! -22,13 -34,9!', 'bone:b8ac84', t=6.5, b=2); [P(f'~{x-4},{y}! {x+4},{y}! {x*1.04:.1f},{y+6}!', 'bone:d0c8a4', t=7.4, b=1.5) for x, y in ((-30, 8), (-22, 10.6), (-13, 13), (-4.4, 15), (4.4, 15), (13, 13), (22, 10.6), (30, 8))]
        P('~-34,0! 34,0! 32,6 20,11 0,15! -20,11 -32,6', CG, t=8, b=3, dome=True); [l1(q, 1.7, D(CG, 1.4)) for q in ('~-24,3 -14,3 -11,8 -4,9 -4,4 4,4 4,9 11,8 14,3 24,3',)]
        P('-42,67 42,67 42,78 -42,78', 'cloth:8c8c74', t=4.5, b=1.5); P('-42,65 42,65 42,72 -42,72', D(CG, 0.75), t=5.5, b=2); [I2(f'~{x},70.6 {x+4},66.6 {x+8},70.6', 1.3, D(CG, 1.5)) for x in (2, 12, 22, 32)]; [I(f'-42,{y} 42,{y}', 1.6, CG) for y in (64.6, 72.4, 78)]; Z('~-10,66 10,66 10,78 -10,78', 1.35, 5)
    with belt():
        LH = 'leather:543426'; X('belt', 107, 136, LH, t=4, b=3); [I(f'-200,{y} 200,{y}', 1.8, D(LH, k)) for y, k in ((108.6, 1.7), (120, 0.6), (135, 0.4))]; [O2(x, 121, 3.4, 'steel:b0ac9c') for x in (52, 96, 146)]; BC = 'steel:b4aa98'
        pl('~-20,110! -13,104 0,108 13,104 20,110! 18,122 20,133! 12,138 0,134 -12,138 -20,133! -18,122', BC, D(BC, 1.35), 8, 4); [ln(q, 2.4, 'black:3a302a') for q in ('~4,113 11,111 13,118 7,122', '~4,130 11,132 13,126 7,122')]; P('~-4,114! 4,114! 3,129! -3,129!', 'black:241c18', t=8.6, b=1)
    TN, KB = 'leather:ac8648', 'leather:5c3818'
    with hips(): hb(TN, False); I2('~82,124 80,150 84,178', 1.8, D(TN, 0.4)); [O2(86, y, 3.2, 'steel:a4a8ac') for y in (134, 152, 170)]
    with legs():
        lb(TN, 41, 88, False); I('~24,-4 22,14 26,30', 1.8, D(TN, 0.4)); [O(28, y, 3, 'steel:a4a8ac') for y in (4, 18)]; P('~-66,30! -30,34 0,28 34,26 66,30! 66,64! -66,64!', KB, t=3.6, b=3); I('~-66,30 -30,34 0,28 34,26 66,30', 2, D(KB, 0.45)); [(O(x, y, 4.2, 'steel:9c9ca4', ry=4.8), O(x - 1, y - 1.4, 1.5, 'steel:e8e8ec')) for y in (42, 54) for x in (-50, -26, -9, 9, 26, 50)]; wr('leg', 34, 62, 4, 12); wr('leg', 66, 84, 3, 5)
    with bracers(off=0.03, flare=[(56, 0.03), (74, 0.036), (84, 0.022), (100, 0.004), (112, 0.012)]):
        X('fore', 60, 113, HD, t=3.5, b=3); wr('fore', 62, 96, 9, 44, d=0.42, l=0.3, s=6); X('fore', 60, 74, PF, t=8, b=4, pat=('fur', 6)); zig(73, 8, PF, 18, -73, 73, 6, 7, t=7.5, pat=('fur', 6)); [I(f'~{x},{y} {x+7},{y+4} {x+15},{y}', 2, 'black:20160e') for x, y in ((-60, 86), (-30, 90), (2, 86), (-50, 95), (-6, 95))]; [I(f'{x},{y-3} {x+2},{y+4}', 1.4, 'leather:a08058') for x, y in ((-52, 87), (-22, 91), (10, 87), (-42, 96))]; ln('~37,80 34,88 38,96', 2.6, 'leather:8c5c34'); ln('~50,80 44,88 50,96', 2.2, 'leather:8c5c34'); [drop(x, y, 6.5, 'bone:e4d4cc', 3) for x, y in ((37, 86), (46, 93))]; X('fore', 99, 104, D(HD, 0.6), t=5, b=2); X('fore', 103, 113, D(HD, 1.1), t=5, b=3); [S(f'~{x},104 {x+3},112', 4, 0.45, 0.4) for x in range(-66, 73, 15)]
    with gloves(off=0.016): HB = 'leather:4e3a26'; X('hand', 106, 173, HB, t=2.5); fingers('black:140e08'); P('~6,113! 37,108 68,113! 66,134! 52,128 37,136 22,128 8,134!', D(HB, 1.25), t=5, b=2.5); I('~7,113 9,133 22,127 37,135 52,127 65,133 67,113', 2, 'copper:c0804c'); [I(f'{x},140 {x},166', 1.8, 'copper:a87840') for x in (2, 25, 48)]
    with boots(flare=[(52, 0.034), (70, 0.038), (86, 0.016), (98, 0.002), (150, 0)]):
        BT, ED = 'leather:4a4028', 'copper:d49a70'; X('boot', 64, 157, BT, t=2.5); [X('boot', y, y + 6, D(BT, 0.62), t=3.6, b=2) for y in (86, 96)]; X('boot', 62, 78, 'leather:4c382a', t=5, b=3, pat=('fur', 5)); q = '~-66,80 -44,82 -26,82! -17,72 0,66 17,72 26,82! 44,82 66,80'; P('~-66,72! 66,72! 66,80! 26,82! 17,72 0,66 -17,72 -26,82! -66,80!', 'leather:4c382a', t=5, b=2, pat=('fur', 5)); I(q, 5, D(ED, 0.25)); I(q, 3, ED)
        P('~-15,76! 0,69 15,76! 12,92 0,98! -12,92', D(BT, 0.7), t=5, b=2); drop(0, 80, 9, w=4); [ln(q, 3, D(BT, 1.5)) for q in ('~-16,88 0,98 18,108', '~16,88 0,98 -18,108')]; drop(0, 99, 5, w=2.6); FB = 'leather:60422e'; X('boot', 108, 157, FB, t=3.5, b=2); creases(FB); [I(f'~-60,{y+6} 0,{y} 60,{y+6}', 2, D(FB, k)) for y, k in ((116, 0.4), (124, 0.5), (118, 1.7))]; ring_toe('leather:747478', 136)
    SC, FC = 'leather:8c7c24', 'leather:5a4a28'
    with form(ar(0.24, 1.34, 1.14, 0.20, n=11), ar(0.40, 1.36, 1.07, 0.26, n=11), ar(0.52, 1.28, 1.02, 0.265, n=11), ar(0.585, 1.15, 1.00, 0.235, n=11), thick=0.02, step=(7, 9)):   # (a round shell of scales, furred at its foot)
        P('-50,0 50,0 50,74 -50,74', SC, t=4, b=3, pat=('drake', 17, 15)); I('-50,70 50,70', 2, 'black:20180c'); P(' '.join(f'{x},{72 + (8 if i % 2 else 1)}' for i, x in enumerate(range(-50, 51, 5))) + ' 50,66 -50,66', PF, t=6, b=2, pat=('fur', 5))
    with form(ar(0.16, 1.32, 1.20, 0.13, n=11), ar(0.26, 1.405, 1.19, 0.19, n=11), ar(0.36, 1.42, 1.18, 0.235, n=11), ar(0.45, 1.37, 1.16, 0.26, n=11), thick=0.028, step=(7, 9)):   # (the hide laid over the top of it)
        P('-50,0 50,0 50,80 -50,80', FC, t=5, b=4); [S(q, 7, 0.4, 0.4) for q in ('~-36,20 -10,28 20,18', '~-20,50 10,44 36,52', '~-46,60 -30,50 -20,60')]; P('-50,70 50,70 50,80 -50,80', PF, t=5.6, b=2, pat=('fur', 5)); I('-50,69 50,69', 2.6, 'black:241a10'); [(O(x, 62, 2.6, 'steel:3c4c44'), O(x, 61.4, 1.1, 'steel:98a89c')) for x in range(-44, 50, 11)]; P('-50,0 50,0 50,9 -50,9', D(FC, 0.65), t=6.5, b=3); [O(x, 14, 2, 'steel:2c3c34') for x in range(-44, 50, 11)]; [(O(s * 37, y, 3.6, 'steel:3c4c44'), O(s * 37, y, 1.6, 'black:0c1010')) for s in (1, -1) for y in (26, 36, 46)]
    TK = 'bone:dcc8bc'
    for q in np.radians((-72, -48, -24, 0, 24, 48, 72)): o, u, z = 0.46 , 1.155 + 0.21 * math.cos(q), 0.265 * math.sin(q); c = math.cos(q); horn(f'{o:.3f},{u:.3f},{z:.3f} {o+0.045:.3f},{u+0.008*c:.3f},{z*1.1:.3f} {o+0.085:.3f},{u-0.03:.3f},{z*1.17:.3f}', [0.024, 0.017, 0.003], TK, slot='shoulders', on='pad', sides=5)
    [horn(f'{o},{u},{z} {o+0.045},{u-0.01},{z} {o+0.09},{u-0.045},{z}', [0.024, 0.017, 0.003], TK, slot='shoulders', on='pad', sides=5) for o, u, z in ((0.545, 1.235, 0.10), (0.545, 1.235, -0.10))]
    horn(*bend('0.30,1.38,-0.13 0.39,1.43,-0.16 0.47,1.445,-0.17 0.525,1.485,-0.165 0.53,1.545,-0.15 0.51,1.60,-0.135 0.525,1.655,-0.13', [0.045, 0.047, 0.043, 0.037, 0.028, 0.018, 0.003], 14), TK, slot='shoulders', on='pad', sides=7); horn('0.30,1.39,0.08 0.29,1.44,0.095 0.285,1.468,0.10', [0.04, 0.034, 0.03], 'bone:b49c8c', slot='shoulders', on='pad', sides=7)

# ── The dwarves ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
SD = 'cloth:daa587' # (a Dwarf's skin)
with suit('cloth322', 'mage'):   # Squeeg Idolhunter: a yellow cap with a candle on it, straps crossed over his back, everything bound in studded yellow
    YE, BW = 'leather:c4a01c', 'leather:85581e'
    with helm(off=0.032, bulge=lambda x, y: CAP(0.05, 30)(x, y) + 0.075 * np.clip((np.abs(x) - 120) / 70, 0, 1) * np.clip((y - 40) / 50, 0, 1)):
        X('head', -4, 122, YE, t=3, b=2.5); Z('~-300,84 300,84 300,126 -300,126', 0.75, 10); [S2(q, 10, 0.35, 0.4) for q in ('~30,24 70,48 120,36', '~150,36 200,60 260,40', '~60,72 120,84 180,70')]; CO = 'leather:66301c'; [ln(q, 5, CO) for q in ('~0,56 80,48 160,72 294,115', '~0,108 90,106 170,72 294,40')]; rim('head', 111, 123, CO, 6, 1.5); I('-294,117 294,117', 1.6, YE)
    with form(' '.join(f'{0.385*math.sin(q):.3f},1.795,{0.03+0.43*math.cos(q):.3f}' for q in np.radians(np.linspace(-62, 62, 9))), ' '.join(f'{0.43*math.sin(q):.3f},{1.79-0.015*math.cos(q):.3f},{0.03+0.52*math.cos(q):.3f}' for q in np.radians(np.linspace(-56, 56, 9))), ' '.join(f'{0.42*math.sin(q):.3f},{1.775-0.05*math.cos(q):.3f},{0.03+0.60*math.cos(q):.3f}' for q in np.radians(np.linspace(-46, 46, 9))), slot='head', on='head', both=False, thick=0.02, step=(8, 12)): P('~-50,0! 50,0! 44,60 20,80 -20,80 -44,60', YE, t=4, b=3); I('~50,0 44,58 20,77 -20,77 -44,58 -50,0', 4, CO); S('~-36,40 0,48 36,40', 6, 0.35, 0.4)
    horn('0,1.80,0.455 0,1.90,0.45 0,1.99,0.44', [0.055, 0.05, 0.045], 'cloth:a89cc8', on='head', both=False, sides=8); horn('0,1.985,0.44 0,2.03,0.44', [0.012, 0.006], 'glow:fff4d0', on='head', both=False, sides=5); halo('0,2.06,0.45', 0.17, 'fff0e0', slot='head', on='head', both=False, alpha=0.85); halo('0,2.05,0.45', 0.07, 'ffffff', slot='head', on='head', both=False, alpha=0.9)
    with form(ar(0.16, 1.24, 1.12, 0.17), ar(0.28, 1.315, 1.09, 0.23), ar(0.43, 1.30, 1.04, 0.27), ar(0.58, 1.20, 0.99, 0.275), ar(0.67, 1.12, 0.97, 0.26), thick=0.03, step=(9, 11)):
        EB, OI = 'leather:70492a', 'leather:5e5a36'; P('-50,0 50,0 50,80 -50,80', EB, t=5, b=5); P('~-41,7! 0,3 41,7! 41,34 38,46! 0,54 -38,46! -41,34', OI, t=6.5, b=4, dome=True); [S(q, 8, 0.4, 0.45) for q in ('~-30,14 -8,26 -10,46', '~30,14 8,24 14,46', '~-36,34 -14,38 10,34')]; I('~-41,7 -41,34 -38,46 0,54 38,46 41,34 41,7', 4.6, D(EB, 0.35)); I('~-41,7 -41,34 -38,46 0,54 38,46 41,34 41,7', 2.4, 'copper:a06c38'); I('~-49,56 0,64 49,56', 2.4, 'copper:9c6430'); I('~-49,60 0,68 49,60', 2.6, D(EB, 0.35)); I('-50,78 50,78', 2.4, D(EB, 0.4)); [I(f'{x},72 {x+4},76', 2, 'copper:a06c38') for x in range(-44, 45, 11)]; [S(q, 6, 0.4, 0.4) for q in ('~-40,72 -14,76 10,72',)]
    with chest(off=0.02, bulge=nape):
        BC = 'leather:8c5420'; X('torso', -4, 126, BC, t=2.5); Z('~-206,96 206,96 206,130 -206,130', 0.7, 12); [S2(q, 9, 0.36, 0.4) for q in ('~18,40 44,46 80,38', '~20,58 50,62 90,54', '~110,60 140,70 176,60', '~108,40 130,44 150,34', '~20,84 50,88 90,82')]; P2('~24,-4! 40,-4! 40,20 30,42 18,60! 18,126! 8,126! 8,58! 22,34', YE, t=5.5, b=3); I2('~25,-3 22,34 8,58 8,126', 1.6, D(YE, 0.4)); I2('~40,-3 40,20 30,42 18,60 18,126', 1.6, D(YE, 0.4)); P('-8,46 8,46 8,54 -8,54', YE, t=5.4, b=2); [O2(x, y, 3, SV) for x, y in ((32, 8), (31, 28), (13, 62), (13, 84), (13, 106))]; P('-7,54 7,54 7,126 -7,126', 'leather:6c5c1c', t=3.5, b=1.5); [S(q, 5, 0.4, 0.4) for q in ('~-5,70 0,73 5,70', '~-5,90 0,93 5,90')]; P2('~18,98! 60,104 104,100! 104,108! 60,112 18,106!', YE, t=5, b=2.5); P('~-14,-4! 14,-4! 0,14!', SD, t=3, b=1)
        P2('~200,60! 188,44! 172,24 158,-4! 142,-4! 152,20 168,42 186,60! 168,74 140,88 104,96! 104,106! 146,98 176,82 196,68! 200,70!', YE, t=5.5, b=3); I2('~158,-3 172,24 188,44 199,58', 1.6, D(YE, 0.4)); I2('~143,-3 152,20 168,42 186,60 168,74 140,88 104,96', 1.6, D(YE, 0.4)); I2('~105,105 146,97 176,81 198,69', 1.6, D(YE, 0.4)); P2('~200,28! 188,36! 200,54!', YE, t=5, b=2); [O2(x, y, 3, SV) for x, y in ((156, 14), (170, 36), (166, 80), (140, 93), (114, 100), (186, 66))]; Z2('~196,78 170,92 140,104 196,112', 1.25, 9)
    with sleeves(off=0.018): X('arm', -4, 58, SD, t=1); X('arm', -4, 20, YE, t=4, b=3); I('-73,18.6 73,18.6', 2, D(YE, 0.4)); [S(q, 7, 0.4, 0.4) for q in ('~4,6 30,12 66,6', '~-60,8 -30,12 -6,6')]; S('-73,24 73,24', 6, 0.35, 0); X('arm', 28, 45, YE, t=5, b=3); I('-73,29.6 73,29.6', 1.8, 'leather:7c4418'); I('-73,43.6 73,43.6', 2.2, 'leather:7c4418'); [(O(x, 36.5, 3.6, SV, ry=4.4), O(x - 0.8, 35, 1.4, 'steel:f0f0f4')) for x in range(-60, 74, 24)]
    with bracers(off=0.028, flare=[(48, 0.028), (76, 0.02), (90, 0.012), (112, 0.016)]):
        X('fore', 52, 113, BW, t=3.5, b=3); wr('fore', 56, 74, 4, 3, s=6); P('-73,88 73,88 73,113 -73,113', 'leather:50501c', t=3.7, b=1.5); P('~-73,100! -30,92 10,92 37,104! 64,92 73,96! 73,108! 37,112! -73,110!', 'leather:4a3414', t=4.2, b=2); rim('fore', 105, 113, YE, 6.5); X('fore', 81, 90, YE, t=6.5, b=3); I('-73,89 73,89', 2, D(YE, 0.4)); q = '~-73,70 -20,72 16,70 28,62! 37,58 46,62! 58,70 73,70'; I(q, 9, D(YE, 0.35)); I(q, 6.4, YE); I(q, 1.6, D(YE, 1.4)); [(O(x, y, 3.2, SV), O(x - 0.7, y - 1, 1.2, 'steel:f0f0f4')) for x, y in ((25, 65.5), (49, 65.5), (-10, 71.5), (-48, 71))]; rim('fore', 50, 56, D(BW, 0.8), 5)
    ironbelt('leather:26282e', 'steel:b4b0a4')
    with gloves(): GL = 'leather:8a5a1e'; X('hand', 106, 173, GL, t=2.5); fingers('black:28180a'); [S(q, 6, 0.35, 0.4) for q in ('~4,116 30,122 66,114', '~10,130 40,126 68,132')]; Z('~14,112 60,112 58,132 16,132', 1.22, 6)
    TN2 = 'leather:ac8242'
    with hips(): hb(TN2, False); [(O2(s, y, 3.2, 'steel:a8acb0')) for s in (84, 128) for y in (132, 148, 164)]; I2('~78,124 76,150 80,178', 1.6, D(TN2, 0.45)); I2('~134,124 136,150 132,178', 1.6, D(TN2, 0.45))
    with legs(flare=[(0, 0), (42, 0.0), (47, 0.03), (56, 0.05), (74, 0.056), (90, 0.05)]):
        X('leg', -4, 46, TN2, t=1.5); wr('leg', 0, 24, 5, 12); [O(28, y, 3, 'steel:a8acb0') for y in (2, 14)]; P('~-66,26! -20,30 10,24 40,28 66,26! 66,46! -66,46!', 'leather:66401e', t=3.4, b=2.5); I('~-66,26 -20,30 10,24 40,28 66,26', 1.8, 'leather:301c0c'); [(O(x, 38, 3.8, 'steel:a09ca0'), O(x - 0.8, 36.8, 1.3, 'steel:ececf0')) for x in range(-55, 66, 22)]; X('leg', 45, 80, BW, t=3.5, b=4); [S(f'~{x},48 {x+4},56 {x},64', 6, 0.35, 0.4) for x in range(-58, 66, 16)]; rim('leg', 64, 80, YE, 6, 1.4); I('-66,63 66,63', 2.4, 'leather:4c2c10'); [(O(x, 72, 3.8, SV), O(x - 0.8, 70.8, 1.4, 'steel:f0f0f4')) for x in range(-55, 66, 22)]
    with boots(): GF = 'leather:5c6420'; X('boot', 60, 102, 'leather:6e3626', t=2.5); wr('boot', 78, 98, 4, 6, s=6); X('boot', 98, 157, GF, t=3); rim('boot', 97, 103, YE, 5.5); I('-66,104 66,104', 2, 'leather:28280c'); [S(q, 7, 0.4, 0.4) for q in ('~-40,112 0,106 40,112', '~-66,112 -52,118', '~66,112 52,118')]; P('~-50,134 0,126 50,134! 50,157! -50,157!', 'leather:5c4018', t=4, b=2.5); [(I(f'~-60,{y+9} 0,{y} 60,{y+9}', 5, 'leather:28200a'), I(f'~-60,{y+9} 0,{y} 60,{y+9}', 3, D(YE, 0.85))) for y in (124, 136)]

SM = 'cloth:cc8250'
with suit('cloth323', 'mage'):   # Mercutio Filthgorger: a green shirt torn off over a blue one, a belt sewn with crosses, breeches patched in hide
    GN, NB = 'cloth:566a54', 'cloth:36466c'
    with chest(off=0.02, bulge=nape):
        X('torso', -4, 126, SM, t=1.2); S('0,108 0,122', 5, 0.3, 0.1); P('-200,76 200,76 200,100 -200,100', NB, t=3, b=1); zig(99, 11, NB, 17, h=6, t=3, seed=8); [S2(q, 8, 0.4, 0.45) for q in ('~10,90 40,96 80,88', '~110,92 150,86 196,94', '~30,100 60,104 96,98')]; q = '~-200,84! -100,82 -60,86 -30,82 0,72! 30,82 60,86 100,82 200,84!'; P('~-200,-4! 200,-4! 200,80! 100,78 60,82 30,78 0,68! -30,78 -60,82 -100,78 -200,80!', GN, t=4.5, b=3); I('~-200,81 -100,79 -60,83 -30,79 0,69 30,79 60,83 100,79 200,81', 3.4, 'cloth:161c22'); I(q, 3, 'cloth:4c6484'); I('~-200,88 -100,86 -60,90 -30,86 0,76 30,86 60,90 100,86 200,88', 2, 'cloth:18203a')
        [S2(q, 9, 0.36, 0.42) for q in ('~16,30 44,36 80,28', '~14,46 48,52 90,44', '~16,62 50,68 94,60', '~110,24 150,30 194,24', '~108,42 150,48 196,40', '~110,60 150,66 196,58')]; [Z2(q, 1.22, 9) for q in ('~22,16 60,14 60,42 26,46', '~130,14 176,14 170,50 134,50')]; P('~-13,-4! 13,-4! 0,14!', SM, t=5, b=1); I('0,14 0,40', 1.8, D(GN, 0.4)); [O(0, y, 2.2, D(GN, 1.5)) for y in (22, 32)]; ln('~14,-3 1,15', 1.8, D(GN, 0.7))
    with sleeves(off=0.018, flare=[(-4, 0.004), (20, 0.012), (34, 0.002), (46, 0.012)]): X('arm', -4, 48, GN, t=2.5); zig(48, 4, GN, 10, -73, 73, 4, 3, t=2.5); [S(q, 9, 0.35, 0.45) for q in ('~4,8 30,16 66,8', '~-60,14 -30,22 -4,14')]; X('arm', 34, 52, D(GN, 1.18), t=2.8, b=2); [S(f'~{x},36 {x+2},48', 6, 0.35, 0.4) for x in range(-64, 73, 15)]; I('-73,34 73,34', 1.8, D(GN, 0.4)); P('~4,24! 20,18 54,17 72,23! 70,35 56,40 20,40 6,35!', 'cloth:332f20', t=5, b=2.5); [S(q, 5, 0.4, 0.5) for q in ('~10,26 36,23 66,27', '~10,33 36,31 66,34')]; [x_(x, y, 3.4, 2.6, 'cloth:c8b88c', 1.4) for x, y in ((11, 24), (64, 23), (60, 37), (17, 38))]
    with belt():
        BT2 = 'leather:34484e'; X('belt', 106, 136, BT2, t=4, b=3); rim('belt', 106, 112, 'leather:2c4038', 5.5); rim('belt', 130, 136, 'leather:2c4038', 5.5); [(x_(x, 121, 5, 4, 'cloth:b4c4cc', 1.8)) for x in range(-180, 181, 36)]
    with gloves(off=0.015): X('hand', 104, 141, GN, t=2.5); I('-73,139.6 73,139.6', 1.8, D(GN, 0.4)); [S(f'~{x},118 {x+1},136', 6, 0.35, 0.45) for x in (-50, -20, 13, 37, 60)]; X('hand', 101, 111, 'cloth:221e18', t=4.5, b=2.5); P('~28,109! 46,109! 37,118!', 'cloth:221e18', t=4.6, b=1.5); x_(37, 108, 3, 2.4, 'cloth:a89468', 1.2)
    PV = 'cloth:4c3c4c'
    with hips():
        hb(PV, False); PH = 'leather:86803c'
        for s in (1, -1):
            m_ = lambda q: ('~' if q[0] == '~' else '') + ' '.join(f"{s*(54+float(p.strip('~!').split(',')[0])*1.05):.1f},{142+(float(p.strip('~!').split(',')[1])-16)*0.95:.1f}{'!' if p[-1]=='!' else ''}" for p in q.split())
            P(m_('~-15,15! 4,17 23,14! 22,32 24,50! 5,48 -14,51! -13,33'), 'black:140e12', t=2.6, b=1); P(m_('~-12,18! 4,20 20,17! 19,32 21,47! 5,45 -11,48! -10,33'), PH, t=5, b=2.5); S(m_('~-6,28 4,31 14,27'), 5, 0.3, 0.35)
            [(I(m_(q), 4.4, 'black:1c1210'), I(m_(q), 2.6, 'cloth:d8c8c0')) for q in ('-1,13 4,21', '5,14 -2,20', '-17,30 -7,35', '-16,36 -8,29', '15,30 25,34', '16,36 24,29')]
    with legs():
        lb(PV, 52, 88, False); PH = 'leather:86803c'; P('~-13,18! -2,15 10,18 21,15! 20,28 24,38 17,48! 4,45 -10,49! -9,36 -15,28', 'black:140e12', t=2.6, b=1); P('~-11,20! -2,17 10,20 19,17! 18,28 21,38 15,46! 4,43 -8,47! -7,36 -12,28', PH, t=5, b=2.5); Z('~-4,24 12,24 12,38 -4,38', 1.35, 5); [S(q, 5, 0.3, 0.35) for q in ('~-6,28 4,31 14,27',)]; [(I(q, 4.4, 'black:1c1210'), I(q, 2.6, 'cloth:d8c8c0')) for q in ('-1,13 4,21', '5,14 -2,20', '-14,32 -5,36', '-13,37 -6,31', '15,30 25,34', '16,36 24,29', '12,44 18,50', '-9,44 -4,51')]
    with boots(flare=[(48, 0.03), (62, 0.034), (78, 0.022), (92, 0.004), (150, 0)]):
        FG, NV = 'leather:3e4a38', 'cloth:32345a'; X('boot', 56, 157, NV, t=2.5); X('boot', 54, 60, 'leather:5c3c28', t=4.5, b=2); X('boot', 59, 66, NV, t=4.5, b=2.5); X('boot', 66, 80, 'cloth:5c6850', t=5, b=4); I('-66,79 66,79', 2, 'black:10141c'); [S(f'~-66,{y} -20,{y+3} 20,{y-1} 66,{y}', 6, 0.5, 0.55) for y in (86, 94, 102)]; P('~-66,108! -30,108 -14,114 0,104! 14,114 30,108 66,108! 66,157! -66,157!', FG, t=4, b=3); [S(q, 7, 0.4, 0.4) for q in ('~-40,122 0,116 40,122', '~-34,132 0,127 34,132')]; Z('~-22,126 0,122 22,126 16,144 -16,144', 1.3, 6); I('~-46,150 0,146 46,150', 2, D(FG, 0.5))

with suit('plate320', 'knight'):   # Prospector Khazgorm: a battered hat, a patched brown shirt, great cuffs over fingerless gloves, mustard breeches patched and darned
    HM = 'leather:6e4a30'; BND = 'leather:422a1c'; HR = dict(slot='head', on='head', both=False)
    with form(hatrow(1.88, 0.40, 0.44, -0.01), hatrow(1.87, 0.49, 0.53, -0.02, 0.01, 0.05, 0.02), hatrow(1.84, 0.57, 0.60, -0.03, 0.01, 0.15, 0.07), hatrow(1.80, 0.61, 0.64, -0.05, -0.01, 0.24, 0.12), **HR, thick=0.022, step=(7, 10)):   # (its brim: level before, falling at the sides and low behind)
        P('-50,0 50,0 50,80 -50,80', HM, t=4, b=3); [S(f'~{x},4 {x+1.5},36 {x+(i%3-1)*2},74', 4, 0.4, 0.4) for i, x in enumerate(range(-47, 50, 6))]; S('~-50,40 -20,46 20,38 50,40', 8, 0.4, 0.4); P('-50,72 50,72 50,80 -50,80', D(HM, 0.8), t=6, b=2.5); I('-50,71 50,71', 1.6, D(HM, 0.4)); I('-50,75 50,75', 1.3, 'copper:a0703c'); S('-50,6 50,6', 7, 0.5, 0)
    with form(hatrow(1.86, 0.415, 0.455, -0.01), hatrow(2.00, 0.395, 0.43, -0.01), hatrow(2.16, 0.37, 0.40, -0.01, 0.0, 0.02), hatrow(2.30, 0.335, 0.36, 0.0, -0.02, 0.04, 0.02), hatrow(2.355, 0.20, 0.22, 0.01, -0.03, 0.05, 0.0), hatrow(2.375, 0.004, 0.004, 0.03, -0.0, 0.0, 0.0), **HR, thick=0.02, step=(7, 9)):   # (its crown)
        P('-50,0 50,0 50,80 -50,80', HM, t=4, b=3); [S(f'~{x},{30+i%2*8} {x+3},44 {x+(i%3-1)*4},56', 6, 0.4, 0.45) for i, x in enumerate(range(-46, 50, 9))]; [S(f'~{a},{y} {a+12},{y+5} {a+25},{y-1}', 5, 0.4, 0.35) for a, y in ((-44, 36), (-14, 33), (16, 38), (-30, 46), (4, 47))]; I('-50,54 50,54', 2, D(HM, 0.5)); I('-50,56 50,56', 1.2, D(HM, 1.5)); P('-50,8 50,8 50,24 -50,24', BND, t=7, b=3); [I(f'-50,{y} 50,{y}', 1.5, D(BND, k)) for y, k in ((9.4, 1.8), (16, 0.5), (22.6, 0.4))]; buckle(0, 16, 6, 9, 'steel:c0c4cc', 2.4)
    BS, GU = 'cloth:7c6450', 'cloth:4c5c4a'
    with chest(off=0.02, bulge=nape):
        X('torso', -4, 126, SD, t=1.2); Z('~-206,100 206,100 206,130 -206,130', 0.8, 8); P('-200,70 200,70 200,106 -200,106', GU, t=3, b=1); P('~-200,100! -170,108 -140,104! -110,110 -84,103! -60,112 -36,105! -14,110 10,104! 36,112 60,106! 88,111 112,104! 146,110 170,103! 200,100! 200,94! -200,94!', GU, t=3.4, b=3); P('~-200,-4! 200,-4! 200,88! 120,86 60,90 0,82 -60,90 -120,86 -200,88!', BS, t=4.5, b=3); [(I('~' + ' '.join(f'{x},{v+y}' for x, v in ((-200, 88), (-120, 86), (-60, 90), (0, 82), (60, 90), (120, 86), (200, 88))), w, c)) for y, w, c in ((0, 3.4, 'cloth:241c18'), (-7, 2.6, D(BS, 0.4)), (-4, 1.4, D(BS, 1.3)), (-14, 2.4, D(BS, 0.5)))]
        [S2(q, 9, 0.36, 0.42) for q in ('~16,30 44,36 80,28', '~14,46 48,52 90,44', '~16,62 50,66 94,58', '~110,22 150,28 194,22', '~108,38 150,44 196,36', '~110,54 150,60 196,52', '~110,68 150,72 196,66')]; [Z2(q, 1.22, 9) for q in ('~22,16 60,14 60,42 26,46', '~130,14 176,14 170,50 134,50')]; P('~-13,-4! 13,-4! 0,14!', SD, t=5, b=1); ln('~14,-3 1,15', 1.8, D(BS, 0.7))
    with sleeves(off=0.018, flare=[(-4, 0.006), (20, 0.012), (34, 0.002), (46, 0.008)]):
        X('arm', -4, 60, 'cloth:b8644a', t=1); X('arm', -4, 46, BS, t=2.5); zig(46, 5, BS, 9, -73, 73, 4, 3, t=2.6); [S(q, 9, 0.35, 0.45) for q in ('~4,8 30,16 66,8', '~-60,14 -30,22 -4,14')]; X('arm', 34, 48, D(BS, 1.3), t=2.8, b=2); [S(f'~{x},36 {x+2},46', 6, 0.35, 0.4) for x in range(-64, 73, 15)]; I('-73,34 73,34', 1.8, D(BS, 0.4)); P('~4,24! 14,20 28,18 40,13 54,16! 66,18 72,24! 70,33 56,37 20,37 6,33!', 'cloth:4a6c50', t=5, b=2.5); [S(q, 5, 0.4, 0.5) for q in ('~10,26 36,22 66,27', '~10,32 36,29 66,33')]; [x_(x, y, 3.4, 2.4, 'cloth:c8b464', 1.4) for x, y in ((14, 24), (58, 20))]
    with belt(off=0.026):   # (his breeches' own band, its loops and button)
        MS = 'cloth:a6802c'; X('belt', 107, 138, MS, t=3); I('-200,108.4 200,108.4', 2, D(MS, 1.35)); [S2(q, 7, 0.4, 0.5) for q in ('~10,128 40,122 74,130', '~90,126 130,130 180,124')]; [(P2(f'{x-2.6},108 {x+2.6},108 {x+2.6},126 {x-2.6},126', D(MS, 1.12), t=6, b=2), I2(f'{x+3.4},109 {x+3.4},126', 1.2, D(MS, 0.45))) for x in (30, 78, 130, 172)]; O(0, 116, 4, 'bone:d8c484'); O(-0.8, 114.8, 1.4, 'bone:f8ecc0'); I('~2,122 3,130 2,138', 1.6, D(MS, 0.5))
    def darn(x, y, w, h, m, th='cloth:3a2014', t=4.5): P(f'~{x-w},{y-h*0.5}! {x-w*0.4},{y-h} {x+w*0.3},{y-h*0.7}! {x+w},{y-h*0.8}! {x+w*0.8},{y+h*0.2} {x+w},{y+h*0.7}! {x+w*0.2},{y+h} {x-w*0.5},{y+h*0.7}! {x-w*0.9},{y+h*0.9}! {x-w*0.7},{y}', m, t=t, b=2); [S(f'~{x-w*0.7},{y+k*h*0.4} {x},{y+k*h*0.4+1.5} {x+w*0.7},{y+k*h*0.4}', 4, 0.4, 0.4) for k in (-1, 0.4)]; [(I(f'{x+a*w*0.75},{y+b*h*0.75} {x+a*w*1.35},{y+b*h*1.35}', 2.2, th)) for a, b in ((-1, -0.7), (-0.4, -1), (0.4, -0.9), (1, -0.8), (1, 0.2), (0.9, 0.9), (0.1, 1), (-0.7, 0.9), (-1, 0.1))]
    with hips(): hb(MS, False); [darn(s * 104, 148, 17, 10, 'cloth:9c5448') for s in (1, -1)]; [O2(x, y, 2.2, 'gold:c8a044') for x, y in ((120, 168), (128, 172), (112, 174))]
    with legs(): X('leg', -4, 90, MS, t=1.5); wr('leg', 6, 60, 11, 33); Z('~-70,50 70,50 70,80 -70,80', 0.75, 10); darn(34, 34, 14, 9, 'cloth:46705c', 'cloth:c0a468'); [O(x, y, 2.2, 'gold:c8a044') for x, y in ((40, 12), (47, 7), (47, 17), (54, 12), (40, 20))]; I('-66,66 66,66', 3, D(MS, 1.35)); I('-66,68 66,68', 1.8, D(MS, 0.4)); X('leg', 74, 90, 'leather:343a20', t=3, b=2); I('-66,76 66,76', 2.4, 'cloth:8c8c34'); I('-66,82 66,82', 2, 'cloth:6c7430')
    with boots(): X('boot', 82, 104, 'leather:6a3a1e', t=2.6, b=2); [I(f'-66,{y} 66,{y}', 2, 'leather:2c160a') for y in (89, 96)]; SO = 'leather:6e5e1e'; X('boot', 100, 157, SO, t=3); P('~-30,104! 0,100 30,104! 40,124! 20,120 12,128! 0,120 -12,128! -20,120 -40,124!', 'cloth:465428', t=4, b=2); I('~-40,124 -20,120 -12,128 0,120 12,128 20,120 40,124', 1.8, 'leather:2c260c'); creases(None); I('~-46,150 0,146 46,150', 2, D(SO, 0.45)); [S(q, 6, 0.4, 0.4) for q in ('~-36,136 0,131 36,136',)]
    with bracers(off=0.032, flare=[(48, 0.05), (78, 0.034), (98, 0.004), (112, 0.006)]):
        OV, FR = 'leather:6e6a44', 'leather:6c4628'; X('fore', 50, 113, OV, t=3.5, b=3); [S(f'~{x},62 {x+2},76 {x},90', 8, 0.45, 0.45) for x in (-56, -28, 4, 26, 48, 68)]; X('fore', 48, 60, FR, t=6, b=4); [I(f'-73,{y} 73,{y}', w, c) for y, w, c in ((50, 1.8, D(FR, 1.5)), (59.4, 2, D(FR, 0.35)), (63, 2, 'gold:b08c48'), (88, 2, 'gold:b08c48'))]; X('fore', 90, 98, D(FR, 0.85), t=5, b=3); I('-73,98 73,98', 2.2, 'leather:20120a'); X('fore', 99, 113, FR, t=6, b=3); I('-73,100.4 73,100.4', 1.5, D(FR, 1.5)); [(O(x, 106, 2.8, 'gold:d8a83c'), O(x - 0.6, 105, 1, 'gold:fce8a0')) for x in range(-60, 74, 24)]
    with gloves(): GV = 'leather:6a564c'; X('hand', 106, 143, GV, t=2.5); X('hand', 141, 173, 'cloth:b85a3c', t=1.2); I('-73,141.6 73,141.6', 2, D(GV, 0.4)); [S(f'~{x},116 {x+1},138', 6, 0.4, 0.45) for x in (-50, -20, 13, 37, 60)]; fingers('cloth:6c2818')
