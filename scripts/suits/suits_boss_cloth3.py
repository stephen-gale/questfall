# The bosses' own cloth, sheets 112 to 117.
from bosshide import *
# (The helms and shoulders are drawn after WoW's own models turned right round, 2026-12-31: what they share.)
from suits_set_warrior import scr, fp, dish, edge, BL
from suits_set_paladin import tilt, around, SHO, HEA, net
def set_down(rows, a=12, p=6, k=0.92, dy=-0.10, dx=-0.01):
    """A shoulder's shapes, their places as WoW's stand against the chin and the arm, set down on our own bodies: big heads, short necks. Leant in and back too: the arm hangs forward, and takes what's on it with it."""
    return tilt([' '.join('{:.3f},{:.3f},{:.3f}'.format(x + dx, 1.107 + (y - 1.107) * k + dy, z) for x, y, z in (map(float, q.split(',')) for q in w.split())) for w in rows], a, p)
def sf(*rows, **k): return form(*set_down(rows), **k)
def sh(path, r, m, **k): horn(set_down([path])[0], r, m, **{**SHO, 'sides': 6, **k})
def shine(at, r, m, a=0.7, **k): halo(set_down([at])[0], r, m, alpha=a, **k)
def blaze(at, h, w, m, a=0.8, lean='0,0,0', **k): flame(set_down([at])[0], h, w, m, alpha=a, lean=lean, **k)
def full(m, t=5, b=5, **k): P('-50,-1! 50,-1! 50,80! -50,80!', m, t=t, b=b, **k)
def bar(q, w, m, hi=1.35): I(q, w + 1.8, D(m, 0.4)); I(q, w, m); I(q, w * 0.22, D(m, hi))
def bar2(q, w, m, hi=1.35): I2(q, w + 1.8, D(m, 0.4)); I2(q, w, m); I2(q, w * 0.22, D(m, hi))
def rib(q, w, m, hi=1.4): I(q, w + 2.4, D(m, 0.35)); T(q, w * 0.55, m)   # (one that stands off the plate)
def pan(o0, o1, u0, u1, z, n=7, m=4):
    """A plate that looks ahead (or back: z under 0): its rows, and what turns 'out,up' in metres into its paint. z: how far forward it is at (out, up)."""
    return [' '.join(f'{o:.3f},{u:.3f},{z(o, u):.3f}' for o in np.linspace(o0, o1, n)) for u in np.linspace(u0, u1, m)], fp(o0, o1, u0, u1)
def side(z0, z1, u0, u1, o, n=7, m=4):
    """A plate that looks out over the arm: from z0 forward to z1 behind, o how far out it is at (forward, up); its paint in 'back,up' metres."""
    return [' '.join(f'{o(z, u):.3f},{u:.3f},{z:.3f}' for z in np.linspace(z0, z1, n)) for u in np.linspace(u0, u1, m)], fp(-z0, -z1, u0, u1)
def bowl(*rows, n=9, span=105):
    """Rows that go round the outside of the shoulder, from its front (x -50) round over the arm (0) to its back (50): each middle out, reach out, reach forward, height at the ends, height over the arm."""
    return [' '.join(f'{co+ro*math.cos(q):.3f},{uf+(uo-uf)*max(math.cos(q),0)**1.3:.3f},{rz*math.sin(q):.3f}' for q in np.linspace(math.radians(span), -math.radians(span), n)) for co, ro, rz, uf, uo in rows]
def peak(o, *half):
    """A row pointed at the top: 'forward,up' from its foot before to its top, and the same behind; o: how far out (or one for each)."""
    pts = [tuple(map(float, w.split(','))) for w in half]; os = o if isinstance(o, (list, tuple)) else [o] * len(pts); a = [f'{q:.3f},{u:.3f},{z:.3f}' for q, (z, u) in zip(os, pts)]; b = [f'{q:.3f},{u:.3f},{-z:.3f}' for q, (z, u) in zip(os, pts)]; return ' '.join(a + b[-2::-1])
def mir(w, s):
    """An outline of ours, or its mirror (s -1)."""
    return ('~' if w[0] == '~' else '') + ' '.join(f"{s*float(a.split(',')[0]):.1f},{a.split(',')[1]}" for a in w.lstrip('~').split())
def nicks(x0, x1, y0, y1, m, n=12, seed=1): scr(x0, y0, x1, y1, m, n, seed)
def folds(x0, x1, y0, y1, n=6, seed=1, w=8, d=0.4, l=0.4):
    g = np.random.default_rng(seed)
    for i in range(n): x = x0 + (x1 - x0) * (i + 0.5) / n + g.uniform(-2, 2); S(f'~{x:.1f},{y0} {x+g.uniform(-4, 4):.1f},{(y0+y1)/2:.0f} {x+g.uniform(-3, 3):.1f},{y1}', w, d, l)


with suit('cloth112', 'mage'):
    # Blood-Cursed Shoulderpads: a bat's wings folded over each shoulder: a hide of violet and deep blue stretched on ribs, a claw at every corner, its fingers' tips hanging in points before and behind; two sockets of blue on the breast with fire in them
    WV, WD, WR, WB, WT = 'leather:3c2c94', 'leather:38184c', 'blued:5c3c7c', 'blued:4c7cc4', 'blued:64bcdc'
    with sf(ar(0.19, 1.54, 1.28, 0.25, 0.0, sq=0.8), ar(0.36, 1.44, 1.27, 0.29, 0.0, sq=0.7), ar(0.56, 1.40, 1.28, 0.30, 0.0, sq=0.6), ar(0.73, 1.36, 1.30, 0.28, 0.0, sq=0.6), thick=0.02):
        full(WV); Z('~-50,-3 50,-3 50,34 -50,34', 1.35, 8); Z('~-50,56 50,56 50,84 -50,84', 0.7, 8); folds(-44, 44, 14, 76, 6, 2, 9, 0.3, 0.25)
        bar('~-50,2 0,2 50,2', 7, WT); bar('~-50,13 0,13 50,13', 4, 'cloth:a03890'); bar('~-50,77 0,77 50,77', 8, WR); [bar(f'~{s*47},0 {s*47},80', 7, WB) for s in (1, -1)]; nicks(-44, 44, 16, 72, D(WV, 1.2), 22, 3)
    for s in (1, -1):   # (before, and the same behind)
        r_, f = pan(0.10, 0.95, 1.36, 0.68, lambda o, u: s * (0.315 - 0.75 * max(o - 0.5, 0) ** 2 * 1.4 + 0.03 * (1.36 - u)))
        with sf(*r_, thick=0.02):
            P(f('~0.12,1.26! 0.36,1.27 0.62,1.35! 0.74,1.34! 0.86,1.12 0.93,0.80! 0.85,0.90 0.74,0.99! 0.71,0.86 0.70,0.80! 0.62,0.88 0.55,1.00! 0.40,0.97 0.24,0.92! 0.13,0.98!'), WV, t=5, b=5)
            F(f('~0.12,1.26 0.27,1.27 0.32,1.1 0.26,0.93 0.13,0.97'), 'leather:3468b8'); Z(f('~0.12,1.26 0.46,1.26 0.46,0.96 0.12,0.96'), 1.5, 9); Z(f('~0.62,1.3 0.92,1.2 0.92,0.8 0.62,0.8'), 0.8, 9)
            for a, b_, c in ((0.44, 1.22, 0.99), (0.36, 1.20, 1.0), (0.28, 1.19, 1.0), (0.62, 1.26, 1.06), (0.69, 1.26, 1.02), (0.77, 1.22, 1.02)): S(f(f'~{a},{b_} {a+0.02},{(b_+c)/2} {a+0.05},{c}'), 7, 0.4, 0.35)
            rib(f('~0.13,1.17 0.34,1.17 0.52,1.20 0.66,1.33'), 6, WB); rib(f('~0.14,0.99 0.30,0.97 0.46,1.0 0.58,1.02 0.74,1.03 0.86,1.02'), 5, WT); rib(f('~0.52,1.20 0.58,1.02 0.70,0.81'), 6, WB); rib(f('~0.66,1.33 0.82,1.12 0.925,0.81'), 8, WR)
            for x, y, q in ((0.20, 1.20, 7), (0.20, 1.03, 8)): X_, Y_ = map(float, f(f'{x},{y}').split(',')); O(X_, Y_, q, WT); O(X_, Y_, q * 0.62, 'glow:fff0b0', set=D(WB, 0.5))
        for u, h, w in ((1.03, 0.20, 0.13), (1.20, 0.15, 0.10)): blaze(f'0.20,{u-0.02},{s*0.36}', h * 1.2, w * 2.2, 'ff8018', 1.0); blaze(f'0.20,{u-0.01},{s*0.37}', h * 0.9, w * 1.4, 'ffe890', 1.0); shine(f'0.20,{u+0.04},{s*0.36}', 0.16, 'ff9830', 0.8)
        sh(f'0.68,1.30,{s*0.25} 0.76,1.42,{s*0.27} 0.86,1.54,{s*0.25}', [0.055, 0.04, 0.003], WR); sh(f'0.69,0.86,{s*0.30} 0.72,0.82,{s*0.30} 0.71,0.70,{s*0.27}', [0.012, 0.032, 0.003], WB, sides=5); sh(f'0.88,0.92,{s*0.17} 0.92,0.84,{s*0.16} 0.93,0.70,{s*0.13}', [0.012, 0.034, 0.003], WR, sides=5)
    r_, f = side(0.27, -0.27, 1.36, 0.66, lambda z, u: 0.735 + 0.30 * (1.36 - u) + 0.03 * math.cos(z * 5))
    with sf(*r_, thick=0.02):   # (the hide that hangs over the arm between them, open in the middle)
        P(f('~-0.27,1.35! 0,1.34 0.27,1.35! 0.27,1.0 0.23,0.77! 0.18,0.90 0.12,0.96! 0.06,1.0 0,0.93! -0.06,1.0 -0.12,0.96! -0.18,0.90 -0.23,0.77! -0.27,1.0'), WD, t=5, b=5); folds(-42, 42, 8, 44, 6, 5, 8, 0.3, 0.25); [rib(f(f'~{s*0.24},1.34 {s*0.25},1.02 {s*0.23},0.80'), 8, D(WR, 0.8)) for s in (1, -1)]; [bar(f(f'~{s*0.235},1.28 {s*0.16},1.16 {s*0.12},1.04'), 4, D(WR, 0.8)) for s in (1, -1)]; bar(f('~-0.27,1.33 0,1.32 0.27,1.33'), 6, D(WR, 0.85)); nicks(-44, 44, 6, 40, D(WD, 1.5), 16, 4)
    sh('0.19,1.44,0 0.19,1.53,0 0.17,1.60,0', [0.10, 0.06, 0.003], WT, flat=1.5, sides=4)
    NV, NVB, NVE = 'cloth:1c181e', 'cloth:2c2454', 'steel:5c5058'
    with ch(NV, NVE, NV, NV):   # Robes of Novos
        [P2(q, NVB, t=4, b=4) for q in ('~40,-4! 74,-4! 70,24 44,40! 30,20', '~36,60! 60,54 74,70! 60,90 40,84!')]; [ln(q, 3, NVE) for q in ('~40,-4 28,22 44,41 72,24', '~12,6 24,44 14,90', '~24,44 60,52 84,40', '~14,90 40,86 74,72')]; pl('~0,56! 13,78 0,102! -13,78', NVB, NVE, 6, 4, 3.4); pl('~0,2! 8,16 0,34! -8,16', NVE, None, 6, 3)
    with sleeves(): X('arm', -4, 46, NV, t=2); P('~10,-4! 64,-4! 60,18 37,34! 14,18', NVB, t=4, b=4); [ln(q, 3, NVE) for q in ('~10,-4 14,18 37,35 60,18 64,-4',)]; rim('arm', 42, 48, NVE, 4)
    with gown(flare=[(0, 0.014), (50, 0.012), (100, 0.07), (115, 0.08)], thick=0.012): X('gown', -4, 113, NV, t=2); X('gown', 70, 113, NVB, t=3, b=2); [ln(q, 3, NVE) for q in ('~-73,72 0,66 37,76 73,72', '~14,112 37,84 60,112')]; X('gown', 104, 114, NVE, t=4, b=3)
    co(NV, NVE)
    with robe(wide=0.085): X('skirt', -4, 134, NV, t=2); folds_((60, 80, 102, 126, 150, 176)); pl('~-22,-4! 22,-4! 26,30 0,50! -26,30', NVB, NVE, 4, 3, 3); pl('~0,2! 9,20 0,40! -9,20', NVE, None, 6, 4); P('~0,56! 30,96! 26,134! -26,134! -30,96!', NVB, t=3, b=3); pl('~0,60! 8,86 20,84! 12,100 16,124! 0,112 -16,124! -12,100 -20,84! -8,86', NVB, NVE, 5, 3, 3); [ln(q, 3, NVE) for q in ('~22,-4 27,30 1,51', '~44,-4 40,60 56,130')]; X('skirt', 127, 134, NVE, t=5, b=2)
    with br('cloth:8c88a8', 'silver:b8b4cc', y=(64, 110), w=5): [ln(q, 4, 'silver:d8d4e8') for q in ('~10,104 16,76 50,72 60,84 44,92 34,84', '~20,106 40,98 66,102', '~-60,104 -56,76 -24,72 -14,84 -30,92 -40,84')]; [S(q, 6) for q in ('~-4,70 4,88 0,104',)]   # Bands of Indwelling
    gildcuff('leather:2c2830', 'gold:a08c4c', 'steel:5c5454', 'bone:a49c8c')   # Gloves of Saintly Blessings
    with wb('leather:201418', 'leather:2c1c20', w=4): pl('~-32,107! 32,107! 24,136! -24,136!', 'steel:3c3034', 'steel:5c4c50', 6, 4); P('~-26,109! -14,113 0,109 14,113 26,109! 22,124 12,126 6,119 0,123 -6,119 -12,126 -22,124', 'glow:d02818', t=8, b=2); P('~-14,134! 0,124 14,134!', 'steel:5c5054', t=9, b=2); stitch('-200,114 200,114', 'leather:4c343c'); stitch('-200,130 200,130', 'leather:4c343c')   # Cord of Screaming Terrors
    LC, LCV = 'leather:241c22', 'cloth:2c1c5c'
    with hp(LC, None, band='leather:4c2c30', se=None): P('~-34,128! 34,128! 26,152 0,178! -26,152', LCV, t=4, b=3); [S(q, 7) for q in ('~-20,132 -8,150 0,170', '~20,132 8,150 0,170')]; pl('~52,124! 72,130 80,150 66,168! 50,146', 'steel:5c5464', 'steel:948c9c', 6, 4); O2(92, 146, 5, 'glow:e08c1c', set='gold:7c5820'); P2('~82,160! 98,156! 98,178! 80,178!', LCV, t=5, b=3)   # Leggings of Calamity
    with lg(LC): P('~40,-6! 60,-6! 56,30! 44,36!', LCV, t=4, b=3); [ln(q, 2.2, 'steel:5c4c54') for q in ('~-30,34 0,42 40,30', '~-30,80 0,84 40,80')]; [S(q, 7) for q in ('~-10,0 -4,24 -14,40', '~14,50 8,64 16,78', '~-20,50 -10,62 -20,76')]
    with bt('leather:201214', None, None, TALL, (30, 46), 'black:100a0c'): X('boot', 30, 46, 'leather:2c181c', t=4, b=4); [S(q, 9, 0.5, 0.5) for q in ('~-10,50 -4,70 -10,96', '~18,50 12,72 20,96', '~-34,50 -28,70 -34,90')]; I('-66,104 66,104', 2.4, 'leather:4c3438'); [S(f'~-44,{y} 0,{y+5} 44,{y}', 8) for y in (114, 124)]; toe('leather:180e10', 136, 3)   # Boots of the Shifting Nightmare

with suit('cloth113', 'mage'):
    # Jan'alai's Spaulders: slate hide stretched like a tent over each shoulder, a second flap under it, laced along its edges to knots of bronze hung with teal beads; a cracked disc of the sun on the breast, gold spikes out from beneath, a ball of teal on top with blue fire over it
    SL, SLD, KN, TB = 'leather:4c5c78', 'leather:303c54', 'copper:a07450', 'gem:3cb8b4'
    [sh(q, r, 'gold:c89434', sides=5) for q, r in ((f'0.58,1.12,{s*z} 0.72,1.06,{s*z*1.1} 0.90,{0.98+0.04*(z<0.1)},{s*z*1.2}', [0.045, 0.034, 0.003]) for z in (0.20, 0.07) for s in (1, -1))]; [sh(f'0.52,1.00,{s*z} 0.62,0.90,{s*z*1.15} 0.72,0.76,{s*z*1.2}', [0.045, 0.034, 0.003], 'gold:c89434', sides=5) for z in (0.22, 0.05) for s in (1, -1)]
    with sf(ar(0.40, 1.26, 1.06, 0.26, 0.0, sq=0.8), ar(0.56, 1.18, 0.94, 0.31, 0.0, sq=0.9), ar(0.70, 0.98, 0.86, 0.30, 0.0, sq=1.2), thick=0.016): P('~-50,-3! 50,-3! 50,80! 28,70 0,80! -28,70 -50,80!', SLD, t=5, b=5); folds(-40, 40, 10, 66, 6, 4, 9, 0.35, 0.3); stitch('-50,74 -28,65 0,74 28,65 50,74', KN); nicks(-44, 44, 10, 64, SLD, 14, 3)
    with sf(ar(0.17, 1.50, 1.26, 0.24, 0.0, sq=0.9), ar(0.34, 1.44, 1.18, 0.30, 0.0, sq=0.9), ar(0.56, 1.28, 1.08, 0.33, 0.02, sq=1.1), ar(0.80, 1.10, 1.02, 0.31, 0.02, sq=1.3), thick=0.018):
        P('~-50,-3! 50,-3! 48,40 50,80! 26,68 0,80! -26,68 -50,80! -48,40', SL, t=5, b=6); [S(q, 10, 0.4, 0.45) for q in ('~-6,6 -22,36 -44,70', '~6,6 22,36 44,70', '~0,10 -3,40 0,72', '~-20,8 -32,30 -44,44', '~20,8 32,30 44,44')]; Z('~-50,56 50,56 50,84 -50,84', 0.78, 9)
        stitch('-50,73 -26,61 0,73 26,61 50,73', KN); stitch('-45,2 -43,40 -45,72', KN); stitch('45,2 43,40 45,72', KN); I('-50,4 50,4', 3, D(SL, 0.55)); stitch('-50,9 50,9', KN); nicks(-42, 42, 12, 62, SL, 22, 6)
    B_ = BL(KN)
    for p in (*(q for s in (1, -1) for q in (f'0.80,1.02,{s*0.33}', f'0.70,0.86,{s*0.31}', f'0.18,1.27,{s*0.25}', f'0.42,1.06,{s*0.30}')), '0.81,1.11,0.0', '0.71,0.98,0.0', '0.17,1.51,0.0'):
        x, y, z = map(float, p.split(',')); dz = 0.075; sh(f'{x},{y+0.005},{z-dz} {x+0.005},{y},{z} {x},{y+0.005},{z+dz}', [0.030, 0.026, 0.030], B_, sides=5); sh(f'{x-0.02},{y-0.05},{z} {x},{y},{z} {x+0.02},{y+0.06},{z}', [0.024, 0.038, 0.024], B_, sides=5); sh(f'{x+0.035},{y-0.01},{z} {x+0.06},{y-0.01},{z}', [0.028, 0.012], TB, sides=5)
    for s in (1, -1):   # (the disc, before and behind)
        r_, f = pan(0.13, 0.43, 1.36, 1.02, lambda o, u: s * (0.345 - 0.25 * (o - 0.28) ** 2), 5)
        with sf(*r_, thick=0.03): P(G.circle(0, 40, 49, 39), KN, t=6, b=4); P(G.circle(0, 40, 43, 34), TB, t=5, b=1); P(G.circle(0, 40, 37, 29), 'gold:c8a468', t=6, b=3); P('~0,18! 7,30 18,26! 15,38 26,46! 12,48 10,61! 0,52 -10,61! -12,48 -26,46! -15,38 -18,26! -7,30', 'copper:7c5438', t=8, b=2); [I(q, 1.6, 'copper:4c3020') for q in ('-34,34 -20,38 -8,30', '34,50 20,46 10,54', '4,12 2,24 8,34')]
    sh('0.36,1.46,0 0.38,1.52,0 0.40,1.58,0', [0.07, 0.085, 0.03], TB, sides=7); shine('0.40,1.58,0', 0.26, '30b8e0', 0.75); blaze('0.40,1.48,0.03', 0.36, 0.40, '1890c8', 0.6); blaze('0.36,1.48,-0.05', 0.28, 0.34, '1890c8', 0.6); blaze('0.41,1.50,0', 0.24, 0.24, '90ecff', 0.7)
    ST, STG, STW = 'cloth:6e116a', 'gold:b29869', 'cloth:e4decc'
    with ch(ST, STG, ST, ST):   # Ornate Woolen Stola: a cream stole, embroidered, over purple wool
        P2('~14,-4! 50,-4! 40,40 34,126! 8,126! 12,40', STW, t=5, b=4, pat=('fur', 9)); [I2(q, 2.6, STG) for q in ('~15,-4 13,40 9,126', '~49,-4 39,40 33,126')]; [P2(f'~24,{y-9}! 31,{y} 24,{y+9}! 17,{y}', ST, t=7, b=2) for y in (28, 56, 84, 110)]; [I2(f'~14,{y} 24,{y+5} 34,{y}', 2, STG) for y in (42, 70, 97)]; [S2(q, 9) for q in ('~56,20 70,40 90,30', '~50,70 64,82 90,74', '~48,96 60,112 84,110')]; ln('~0,24 0,122', 2, STG); [O(0, y, 2.8, STG) for y in (34, 54, 74, 94, 114)]
    with gown(flare=[(0, 0.014), (50, 0.012), (100, 0.09), (115, 0.10)], thick=0.014): X('gown', -4, 113, ST, t=2); [S(q, 9) for q in ('~10,16 40,26 66,14', '~10,56 26,72 20,90')]; X('gown', 92, 114, STW, t=4, b=5, pat=('fur', 9)); I('-73,92 73,92', 2.4, STG); [P(f'~{x},95! {x+5},102 {x},109! {x-5},102', ST, t=6, b=1.5) for x in range(-60, 73, 24)]
    co(STW, STG)
    with robe(wide=0.085): X('skirt', -4, 134, ST, t=2); folds_((50, 70, 92, 116, 140, 164, 188)); P2('~8,-4! 34,-4! 42,128! 12,128!', STW, t=5, b=4, pat=('fur', 9)); [I2(q, 2.6, STG) for q in ('8,-4 12,128', '34,-4 42,128')]; [P2(f'~{21+y*0.05},{y-9}! {28+y*0.05},{y} {21+y*0.05},{y+9}! {14+y*0.05},{y}', ST, t=7, b=2) for y in (12, 40, 68, 96)]; zig(122, 8, STG, 8, 12, 42, 5, t=6); zig(122, 8, STG, 8, -42, -12, 5, t=6); X('skirt', 122, 134, STG, t=3, b=2); zz('skirt', 128, 3, ST, 14, 1.6)
    with br('cloth:7c1414', None, y=(66, 110)): X('fore', 78, 92, 'leather:3c2824', t=5, b=3); [ln(q, 2.8, 'cloth:c02c24') for q in ('-73,78 73,78', '-73,92 73,92')]; [P(f'~{x-12},81! {x+6},79! {x-2},90! {x-14},90!', 'leather:5c4438', t=6, b=2) for x in (37, 0, -36, 72)]; [P(f'{x-12},95 {x+12},95 {x+12},107 {x-12},107', 'cloth:a81c1c', t=5, b=2) for x in (20, 48, -14, -44)]; [S(f'~-73,71 0,74 73,71', 5)]   # Mindstorm Wristbands
    gildcuff('leather:2c2830', 'gold:a08c4c', 'steel:5c5454', 'bone:a49c8c', 'leather:201c2c', GCUFF)   # Soul-Eater's Handwraps
    maw('cloth:5c1428', 'cloth:8c1c2c', 'steel:7c4c54', 'copper:e07040')   # Anetheron's Noose
    BC, BCE, BCR = 'cloth:28241f', 'steel:6c5c54', 'cloth:5c1c1c'
    def callers(m, e, r):
        with hp(m, None, band=m): [ln(q, 3, e) for q in ('~16,126 30,146 26,178', '~60,126 44,142 60,160 48,178', '~100,130 86,150 96,178')]; [ln(q, 3.4, r) for q in ('~8,128 16,150 10,170', '~74,130 66,150 76,172')]
        with lg(m, None): [ln(q, 2.8, e) for q in ('~-26,-4 -12,20 -26,44', '~20,-4 34,20 16,44 30,60', '~-20,50 -8,66 -18,86')]; [ln(q, 3, r) for q in ('~0,0 8,16 -2,34 6,46', '~44,4 48,30 40,50', '~8,56 0,70 10,86', '~-30,60 -24,76')]
    callers(BC, BCE, BCR)   # Breeches of the Caller
    with bt('cloth:1c2c44', None, None, TALL, (30, 34), 'leather:4c3c24'):   # Soul-Strider Boots: a blade of glass above gilt feathers
        X('boot', 30, 40, 'gold:9c7c44', t=6, b=4); P('~-30,36! 0,56 30,36! 22,70 12,104! -12,104! -22,70', 'gold:a88444', t=5, b=4); [ln(q, 2.4, 'gold:e0c078') for q in ('~0,58 -10,48', '~0,70 -14,54', '~0,84 -14,64', '~0,58 10,48', '~0,70 14,54', '~0,84 14,64', '0,56 0,102')]; X('boot', 102, 114, 'leather:4c3c20', t=6, b=4); [S(q, 8) for q in ('~-46,120 0,126 46,120',)]; toe('leather:4c3c24', 138, 3)
    horn('0.135,0.40,0.12 0.135,0.52,0.15 0.135,0.68,0.13', [0.04, 0.055, 0.003], 'crystal:a8c4d8', slot='feet', on='lowerleg.l', sides=4, flat=0.5)

with suit('cloth114', 'mage'):
    # Shawl of Wonderment: an eagle on each shoulder: its bronze head bent out over the arm, a cap of dark hide on its brow; two great wings of engraved bronze swept up and out, dark feathers round its breast over a buff cloth; a blue stone in a diamond on the breast and a bronze tongue under it; green light behind
    BZ, BZD, IK, IKE, BF, BG_ = 'copper:9c6c58', 'copper:6c4438', 'leather:342c38', 'steel:6c6474', 'cloth:b09c70', 'gem:2c9cd8'
    r_, f = side(0.30, -0.30, 1.22, 0.62, lambda z, u: 0.55 + 0.42 * (1.22 - u) + 0.12 * math.cos(z * 4.6))
    with sf(*r_, thick=0.018): P(f('~-0.27,1.2! 0.27,1.2! 0.30,0.96 0.24,0.78! 0.13,0.68 0.02,0.66! -0.12,0.72 -0.24,0.84! -0.30,0.98'), BF, t=3, b=3); folds(-40, 40, 16, 72, 5, 3, 12, 0.22, 0.2); bar(f('~0.30,0.96 0.24,0.79 0.13,0.69 0.02,0.67 -0.12,0.73 -0.24,0.85 -0.30,0.98'), 3, D(BF, 0.8))
    with sf(ar(0.20, 1.46, 1.16, 0.25, 0.0, sq=0.8), ar(0.38, 1.44, 1.12, 0.29, 0.0, sq=0.75), ar(0.58, 1.30, 1.06, 0.29, 0.0, sq=0.75), ar(0.76, 0.92, 0.98, 0.27, 0.0, sq=0.8), thick=0.022):   # (its breast, all dark feathers)
        P('~-50,-3! 50,-3! 50,58! 44,74! 38,62! 30,80! 22,68! 12,83! 0,72! -12,83! -22,68! -30,80! -38,62! -44,74! -50,58!', IK, t=5, b=5)
        for y, n in ((66, 11), (52, 10), (38, 11), (24, 10)): [P(f'~{x-4.6},{y-12}! {x+4.6},{y-12}! {x+4},{y} {x},{y+10}! {x-4},{y}', D(IK, 1.0 + 0.25 * ((i + y) % 3 == 0)), t=6, b=2) or I(f'{x},{y-8} {x},{y+7}', 1, IKE) for i, x in enumerate(np.linspace(-44, 44, n))]
        P('~-50,14! -40,26 -20,30! 0,24 20,30! 40,26 50,14! 50,-3! -50,-3!', BZ, t=8, b=4); bar('~-50,15 -40,26 -20,30 0,24 20,30 40,26 50,15', 3, BZD); [P(f'{x-3},46! {x+3},46! {x},66!', BZ, t=9, b=2) for x in (-34, -24, 24, 34)]; nicks(-44, 44, 0, 24, BZ, 14, 2)
    with sf(ar(0.17, 1.56, 1.20, 0.23, 0.0, sq=0.9), ar(0.25, 1.60, 1.14, 0.28, 0.0, sq=0.85), ar(0.34, 1.50, 1.12, 0.29, 0.0, sq=0.8), thick=0.03):   # (the dark bow by the neck, its edge in teeth)
        P('~-50,8! -46,-3! -38,10! -30,0! -20,9! -10,-3! 0,8! 10,-3! 20,9! 30,0! 38,10! 46,-3! 50,8! 50,83! -50,83!', IK, t=7, b=5); bar('~-48,60 -24,54 0,60 24,54 48,60', 5, BZ); [ring(x, 32, 4, IKE, 1.6) for x in (-32, -10, 10, 32)]; [ln(f'~{s*4},20 {s*14},44 {s*28},40 {s*36},20', 2, IKE) for s in (1, -1)]; nicks(-44, 44, 10, 76, IK, 18, 6)
    for s in (1, -1):   # (a wing before, a wing behind)
        r_, f = pan(0.30, 1.02, 1.92, 1.10, lambda o, u: s * (0.335 - 0.24 * max(u - 1.25, 0) + 0.02 * (o - 0.3)))
        with sf(*r_, thick=0.014):
            P(f('~0.31,1.22! 0.40,1.13 0.56,1.12 0.72,1.20! 0.86,1.34 0.95,1.42! 0.93,1.48! 1.00,1.62! 0.95,1.64! 1.00,1.88! 0.86,1.72 0.76,1.56! 0.80,1.44 0.70,1.34! 0.58,1.27 0.46,1.29 0.36,1.40!'), BZ, t=6, b=6)
            [S(f(q), 6, 0.5, 0.5) for q in ('~0.84,1.44 0.90,1.58 0.98,1.80', '~0.78,1.50 0.84,1.62 0.94,1.76')]; [ln(f(q), 2, BZD) for q in ('~0.42,1.22 0.54,1.18 0.70,1.25 0.86,1.44 0.93,1.60', '~0.82,1.50 0.88,1.50 0.89,1.58 0.84,1.60', '~0.74,1.28 0.78,1.36 0.85,1.36', '~0.50,1.24 0.56,1.18 0.62,1.23 0.56,1.26')]
            bar(f('~0.36,1.39 0.46,1.285 0.58,1.265 0.70,1.335 0.795,1.44 0.765,1.56 0.86,1.715 0.99,1.87'), 3, D(BZ, 1.25)); bar(f('~0.32,1.215 0.40,1.14 0.56,1.13 0.72,1.21 0.86,1.35 0.945,1.42'), 3, IK); scr(-40, 0, 46, 74, BZ, 30, 5)
        [sh(q, [0.05, 0.045, 0.003], c, flat=0.4, sides=5) for q, c in ((f'0.40,1.30,{s*0.17} 0.43,1.46,{s*0.18} 0.42,1.62,{s*0.13}', BZ), (f'0.50,1.28,{s*0.18} 0.55,1.38,{s*0.18} 0.56,1.50,{s*0.12}', BF))]
        r_, f = pan(0.13, 0.41, 1.24, 0.54, lambda o, u: s * (0.33 + 0.05 * (1.24 - u) - 0.8 * (o - 0.27) ** 2), 5)
        with sf(*r_, thick=0.018):   # (its stone and its tongue)
            P(f('0.185,1.0! 0.355,1.0! 0.355,0.64! 0.27,0.55! 0.185,0.64!'), BZ, t=5, b=4); P(f('0.205,0.96! 0.335,0.96! 0.335,0.66! 0.27,0.595! 0.205,0.66!'), 'copper:b89870', t=4, b=2, lift=0.4); bar(f('~0.30,0.90 0.235,0.86 0.24,0.80 0.30,0.77 0.30,0.71 0.24,0.69'), 3, BZ); P(f('0.27,0.68! 0.30,0.645! 0.27,0.61! 0.24,0.645!'), BZD, t=6, b=2); scr(-26, 30, 26, 74, BZ, 14, 7)
            P(f('0.27,1.23! 0.39,1.08! 0.27,0.91! 0.15,1.08!'), IKE, t=9, b=5); P(f('0.27,1.17! 0.345,1.08! 0.27,0.98! 0.195,1.08!'), BG_, t=11, b=7); [F(f(q), c) for q, c in (('0.27,1.16 0.22,1.08 0.27,1.08', 'gem:7cd8f8'), ('0.27,1.08 0.32,1.08 0.27,1.00', 'gem:145c98'))]; [I(f(q), 1.2, 'gem:c8f4ff') for q in ('0.27,1.15 0.27,1.0', '0.21,1.08 0.33,1.08')]
        shine(f'0.27,1.08,{s*0.36}', 0.10, '58c0f0', 0.35)
    with sf(*[' '.join(f'{o+r*1.0*math.cos(q)*0.3:.3f},{u+r*0.62*math.cos(q):.3f},{r*math.sin(q):.3f}' for q in np.linspace(2.2, -2.2, 9)) for o, u, r in ((0.50, 1.34, 0.19), (0.66, 1.37, 0.20), (0.80, 1.31, 0.17), (0.90, 1.17, 0.095), (0.90, 1.00, 0.02))], thick=0.02):   # (its head)
        full(BZ, t=5, b=3); P('~-36,-3! 36,-3! 32,30 20,42! 8,36 0,52! -8,36 -20,42! -32,30', IK, t=9, b=4); P('~-20,68! 20,68! 12,84! -12,84!', IK, t=7, b=2); [O2(q, 12, 1.8, IKE) for q in (8, 18)]; [S2(q, 4, 0.5, 0.5) for q in ('~8,40 12,54 8,74', '~20,34 26,50 20,70')]; [I2(q, 1.6, 'cloth:3c7ca8') for q in ('~5,44 8,56 5,68', '~12,40 14,50 12,58')]; P2('~13,58! 21,50 31,56! 23,63!', 'black:100c10', t=6, b=1); O2(22, 57, 3, 'glow:58c8f8'); I2('~38,58 28,68 26,80', 2.2, D(BZ, 0.45)); scr(-30, 30, 30, 76, BZ, 14, 9)
    for q in ('0.60,1.46,0.0', '0.50,1.60,0.02', '0.72,1.62,0.0'): shine(q, 0.34, '40a818', 0.42)
    [sh(f'{0.24+0.02*abs(a)},{b},{c*0.9} {0.20},{b+0.07},{c*1.05} {0.16},{b+0.13},{c*1.1}', [0.05, 0.03, 0.002], IK, sides=4) for a, b, c in ((0, 1.56, 0.02), (1, 1.50, 0.15), (1, 1.50, -0.15), (2, 1.36, 0.26), (2, 1.36, -0.26))]
    [blaze(q, h, 0.5, '389818', 0.28) for q, h in (('0.56,1.40,0.05', 0.40), ('0.68,1.36,-0.06', 0.34))]
    VG, VGE, VGK = 'cloth:1c3c1c', 'copper:6c5448', 'cloth:201c1c'
    with ch(VG, VGE, VG, VGK):   # Vestments of the Scholar
        P2('~0,0! 44,-4! 50,20 36,44 0,50!', 'cloth:2c5428', t=4, b=4); [ln(q, 3.6, VGE) for q in ('~44,-4 52,20 38,46 0,54', '~0,72 24,60 38,46', '~52,20 84,30', '~0,96 30,82 60,96 90,84')]; P2('~0,56! 30,54! 20,64 0,74!', VGK, t=5, b=3); [S2(q, 9) for q in ('~20,80 40,72 80,60', '~14,104 40,100 80,104')]; [ln(q, 3, VGE) for q in ('~0,20 12,14 24,0',)]
    with sleeves(): X('arm', -4, 48, VG, t=2); [ln(q, 3.4, VGE) for q in ('~4,-4 20,20 37,30 54,20 70,-4', '~37,30 37,48')]; [S(q, 8) for q in ('~-40,10 -30,30 -40,44',)]
    with gown(flare=[(0, 0.014), (50, 0.012), (100, 0.09), (115, 0.10)], thick=0.012): X('gown', -4, 113, VG, t=2); [ln(q, 3, VGE) for q in ('~14,-4 30,40 10,80', '~60,-4 44,40 64,80')]; X('gown', 92, 114, VGK, t=4, b=3); I('-73,92 73,92', 2.6, VGE); I('-73,111 73,111', 2.6, VGE)
    co(VG, VGE, y=-13)
    with robe(wide=0.085): X('skirt', -4, 134, VG, t=2); folds_((66, 88, 110, 134, 158, 184)); P2('~0,8! 14,30 10,70 0,90!', VGK, t=4, b=3); [ln(q, 3.6, VGE) for q in ('~0,-2 16,28 12,70 0,92', '~24,-4 40,40 24,80 44,130', '~0,92 14,110 10,130', '~60,-4 56,60 70,130')]; P2('~26,84! 40,96 46,130! 20,130!', VGK, t=3, b=2); X('skirt', 124, 134, VGK, t=5, b=2); I('-200,124 200,124', 2.6, VGE)
    with br('leather:28241c', None, y=(60, 112), w=4): X('fore', 72, 100, 'cloth:a01c1c', t=4, b=3); [ln(q, 3, 'cloth:d83c30') for q in ('~10,78 24,90 37,78 50,90 64,78', '~-60,78 -46,90 -32,78 -18,90 -4,78')]; [P(q, 'leather:28241c', t=6, b=3) for q in ('~4,70! 26,70! 14,82! 22,90! 6,102! 0,86', '~70,70! 48,70! 60,82! 52,90! 68,102! 73,86')]; zig(64, 8, 'leather:28241c', 14, -73, 73, 6, t=5); zig(100, 8, 'leather:28241c', 14, -73, 73, 5, t=5)   # Bracers of Martyrdom
    UF, UFB, UFG = 'cloth:a8a4a4', 'crystal:3c8cb8', 'gold:b08848'
    with gl(UF, None, UF, 'leather:4c3814', [(58, 0.02), (86, 0.11), (90, 0.11), (93, 0.006), (170, 0)], y=56): X('hand', 62, 66, UFB, t=5, b=1.5); [I(f'-73,{y} 73,{y}', 2, UFG) for y in (61, 67)]; X('hand', 77, 91, UFG, t=4, b=3); [P(q, UFB, t=6, b=1.5) for x in (37, -10, -56, 72) for q in (f'~{x-9},84! {x},78 {x+9},84! {x},90', f'~{x+12},80! {x+20},84 {x+12},88!')]; [S(f'~-73,{y} 0,{y+3} 73,{y}', 6) for y in (72, 100)]; X('hand', 112, 118, UFG, t=5, b=2); I('-73,115 73,115', 1.8, UFB); X('hand', 120, 146, 'leather:5c4818', t=3, b=3)   # Gloves of Unfailing Faith
    maw('cloth:1c145c', 'cloth:2c2890', 'steel:4c4c8c', 'steel:7088e0')   # Waistwrap of Infinity
    with kilt(): X('skirt', -4, 134, 'cloth:1f452c', t=2); folds_((40, 62, 84, 108, 132, 156, 182)); P('~-24,-4! 24,-4! 30,134! -30,134!', 'cloth:aa5c32', t=4, b=3); [ln(q, 3, 'gold:baa45f') for q in ('24,-4 30,134', '-24,-4 -30,134')]; [pl(f'~0,{y-13}! 12,{y} 0,{y+13}! -12,{y}', 'cloth:1f452c', 'gold:baa45f', 6, 3, 2.4) for y in (18, 50, 82)]; X('skirt', 106, 134, 'cloth:aa5c32', t=5, b=2); [I(f'-200,{y} 200,{y}', 2.4, 'gold:baa45f') for y in (107, 132)]; zz('skirt', 116, 8, 'gold:baa45f', 18, 2.6)   # Skirt of the Old Kingdom
    with bt('cloth:0c4458', None, None, TALL, (30, 40), 'cloth:0c1418'): zig(30, 12, 'cloth:1c7c80', 16, -66, 66, 6, t=5, b=4); [ln(q, 2.6, 'cloth:1c8c94') for q in ('~0,56 -16,76 -10,102', '~0,56 16,76 10,102', '~0,50 -26,60', '~0,50 26,60')]; P('~0,66! 10,84 0,104! -10,84', 'glow:50f0c8', t=8, b=1.5); X('boot', 104, 156, 'leather:14242c', t=3, b=3); [P(f'~{s*4},112! {s*14},108 {s*26},124 {s*20},140! {s*8},128', 'cloth:3c7c80', t=5, b=3) for s in (1, -1)]; [ln(q, 2.4, 'steel:4c7484') for q in ('~-46,112 -30,120 -30,144', '~46,112 30,120 30,144')]; toe('cloth:0c3c50', 140, 3)   # Blue Suede Shoes

with suit('cloth115', 'mage'):
    DP, DPE = 'cloth:2c1c38', 'steel:4c3c40'
    # Mantle of Deceit: two plates of violet hide in a worn steel frame, the lower hung to a point over the arm; a strap of steel up its front and back edges ending in a spike, a third spike by the neck
    DS = 'steel:62585c'; DP, DL = 'leather:2c2056', 'leather:44345c'
    with sf(ar(0.20, 1.40, 1.06, 0.26, 0.0, sq=0.8), ar(0.42, 1.38, 1.04, 0.31, 0.0, sq=0.75), ar(0.68, 1.20, 0.99, 0.32, -0.04, sq=0.8), ar(0.94, 0.82, 0.96, 0.29, -0.28, sq=1.2), thick=0.024):
        full(DP); P('~-34,64! -26,52 -8,44! -16,40 -20,32! -14,26 -9,31! -8,18 -20,14 -29,24 -28,42! -36,50 -40,60!', DL, t=5.5, b=2); P('~34,64! 26,52 8,44! 16,40 20,32! 14,26 9,31! 8,18 20,14 29,24 28,42! 36,50 40,60!', DL, t=5.5, b=2); P('~0,38! 9,52 14,68! -14,68! -9,52', DL, t=5.5, b=2); [S(q, 9, 0.45, 0.4) for q in ('~-40,30 -30,46 -36,64', '~40,30 30,46 36,64', '~-14,50 0,56 14,50')]; nicks(-38, 38, 26, 60, DP, 24, 3)
        [bar(f'~{s*46},0 {s*46},80', 11, DS) for s in (1, -1)]; bar('~-50,76 0,76 50,76', 11, DS)
        for x in (-30, 0, 30): P(f'~{x-5},83! {x-5},66! {x},60! {x+5},66! {x+5},83!', D(DS, 0.85), t=9, b=3); O(x, 68, 1.8, D(DS, 1.7)); O(x, 77, 1.8, D(DS, 1.7))
        nicks(-46, 46, 70, 80, DS, 16, 5)
    with sf(ar(0.17, 1.50, 1.20, 0.25, 0.0, sq=0.9), ar(0.32, 1.45, 1.18, 0.30, 0.0, sq=0.9), ar(0.52, 1.39, 1.16, 0.33, 0.0, sq=0.9), ar(0.76, 1.29, 1.14, 0.32, 0.0, sq=1.0), thick=0.026):
        full(DP, t=6); P('~-34,20! 34,20! 30,44 14,54 0,46! -14,54 -30,44', DL, t=6.5, b=2); [S(q, 8, 0.45, 0.45) for q in ('~-30,24 -16,34 -24,48', '~30,24 16,34 24,48', '~-6,24 0,36 6,24')]; nicks(-34, 34, 18, 56, DP, 18, 7)
        P('-50,-3! 50,-3! 50,14! -50,14!', DS, t=8, b=4); nicks(-46, 46, 0, 12, DS, 18, 9); I('-50,14 50,14', 1.6, D(DS, 0.3)); I('-50,2 50,2', 1.3, D(DS, 1.5)); bar('~-50,75 0,75 50,75', 12, DS); [P(f'~{s*50},-3! {s*38},-3! {s*37},80! {s*50},80!', DS, t=8, b=3) for s in (1, -1)]; [I(f'{s*38.5},0 {s*37.5},78', 1.3, D(DS, 1.4)) for s in (1, -1)]
        for x in (-24, 0, 24): P(f'~{x-4},83! {x-4},68! {x+4},68! {x+4},83!', D(DS, 0.8), t=9.5, b=2); O(x, 75, 1.8, D(DS, 1.7))
        nicks(-48, 48, 70, 80, DS, 12, 11)
    B_ = BL(DS); sh('0.17,1.42,0.0 0.17,1.50,0.0 0.12,1.62,0.0', [0.11, 0.07, 0.003], B_, flat=1.4, sides=4)
    [sh(f'0.27,1.20,{s*0.27} 0.27,1.36,{s*0.31} 0.23,1.50,{s*0.36}', [0.10, 0.085, 0.003], B_, flat=0.45, sides=4) for s in (1, -1)]
    MK, MG, MW, MT = 'cloth:14100f', 'gold:b87824', 'cloth:c4c4c4', 'cloth:1c2c30'
    with ch(MK, MG, MK, MK):   # Mord'rethar Robes: a long slate stole edged in gold over white
        P('~-16,-4! 16,-4! 22,60 20,126! -20,126! -22,60', MW, t=4, b=4); [S(q, 8, 0.4, 0.4) for q in ('~-14,30 0,36 14,30', '~-16,52 0,58 16,52', '~-8,10 0,20 8,10')]; X2 = [ln(f'~-22,{y} 0,{y+12} 22,{y}', 4, m) for y, m in ((82, MG), (92, MK), (102, MG))]
        P2('~10,-4! 38,-4! 40,60 46,126! 18,126! 24,60 20,20', MT, t=6, b=4); [ln(q, 3.6, MG) for q in ('~10,-4 20,20 24,60 18,126', '~38,-4 40,60 46,126')]; [I2(q, 2, MG) for q in ('24,94 40,94 40,104 28,104 28,99 36,99',)]; ln('~-18,0 0,10 18,0', 4, MG); O(0, 10, 6, 'gem:c0c8d0', set='silver:8c8c90', ry=8)
    with sleeves(): X('arm', -4, 30, MK, t=5, b=5); P('~0,28! 0,30 37,46! 73,30 73,28!', MK, t=4, b=3); ln('~-73,28 0,28 37,44 73,28', 4, MG); X('arm', 28, 60, MW, t=2, b=2); [S(q, 9, 0.4, 0.4) for q in ('~-30,34 0,42 30,36',)]
    with gown(flare=[(0, 0.012), (50, 0.03), (80, 0.012), (88, 0.02), (112, 0.012)], thick=0.012): X('gown', -4, 113, MW, t=2); [S(q, 9, 0.4, 0.4) for q in ('~10,16 40,26 66,14', '~10,50 26,64 60,54', '~-50,20 -30,40 -10,30')]; X('gown', 84, 113, MK, t=5, b=3); [ln(f'~-73,{y} 0,{y+4} 37,{y-3} 73,{y}', 3.4, MG) for y in (86, 97, 108)]
    co(MK, MG)
    with robe(wide=0.085): X('skirt', -4, 134, MK, t=2); P('~-24,-4! 24,-4! 30,134! -30,134!', MW, t=3, b=3); [S(q, 9, 0.4, 0.4) for q in ('~-12,4 -8,60 -14,124', '~4,4 8,60 4,124', '~16,4 18,60 22,124')]; P2('~18,-4! 48,-4! 60,134! 26,134!', MT, t=5, b=4); [ln(q, 3.6, MG) for q in ('18,-4 26,134', '48,-4 60,134')]; folds_((78, 100, 124, 150, 178)); X('skirt', 125, 134, MG, t=4, b=2)
    vband('cloth:2d290a', 'cloth:6c7f54', 'cloth:6c7f54', 'silver:d1d5c2')   # Wristwraps of Departed Spirits
    with gl('leather:241c24', None, 'leather:241c24', 'black:0c080c', GCUFF, y=52): zig(60, 12, 'bone:9c7c60', 24, -73, 73, 8, t=5, b=3); [ln(q, 4, 'bone:8c6858') for q in ('~-73,82 -10,74 37,90 73,82', '~-73,98 -10,92 37,106 73,98')]; [P(f'~{x},58! {x+7},68 {x},84! {x-7},68', 'crystal:50c0c0', t=7, b=2) for x in (-30,)]; [S(f'~-73,{y} 0,{y+4} 73,{y}', 6) for y in (90, 108)]; ln('~8,112 37,124 66,112', 3, 'bone:8c6858')   # Handguards of the Dawn
    def servant():
        with wb('cloth:5a6e5a', 'bone:b8b080', w=5): [ln(q, 3, 'cloth:a9af8a') for q in ('~22,114 60,120 100,114 140,120 180,114', '~22,126 60,132 100,126 140,132 180,126', '~-22,114 -60,120 -100,114 -140,120 -180,114', '~-22,126 -60,132 -100,126 -140,132 -180,126')]; pl('~-19,108! 0,104 19,108! 22,121 16,135! 0,139 -16,135! -22,121', 'bone:b8b080', 'bone:e0d8ac', 7, 4); O(0, 121, 8, 'gem:4c9c70', set='bone:948c5c', ry=9)
    servant()   # Sash of the Servant
    CY, CYK, CYE = 'cloth:1c3420', 'cloth:221819', 'copper:6c4c44'
    with hp(CY, None, band=CY): P2('~40,124! 72,130! 60,150 76,178! 46,178! 30,150', CYK, t=4, b=3); [ln(q, 3, CYE) for q in ('~40,124 28,150 46,178', '~72,130 60,150 76,178', '~100,132 90,150 100,178')]   # Cyanigosa's Leggings
    with lg(CY): P('~14,-6! 44,-6! 48,30 30,50! 24,20', CYK, t=4, b=3); [ln(q, 2.8, CYE) for q in ('~14,-4 24,20 30,50 50,30', '~-30,50 -20,64 -30,80')]; X('leg', 66, 90, CYK, t=3, b=6); [S(q, 8) for q in ('~-20,0 -14,24 -22,48', '~4,54 8,64 2,76')]
    with bt('leather:3c2418', 'steel:44444c', None, WIDE, (32, 42), 'steel:34343c'): X('boot', 68, 78, 'steel:44444c', t=6, b=4); [S(q, 7, 0.5, 0.6) for x in (-44, -22, 22, 44) for q in (f'~{x},46 {x-3},56 {x},66',)]; pl('~0,42! 9,55 0,70! -9,55', 'crystal:3058e0', 'steel:5c5c68', 8, 2, 3.4); X('boot', 100, 108, 'steel:3c3840', t=5, b=3); ln('~-20,128 -10,118 0,126 10,118 20,128', 3.4, 'leather:241410'); toe('steel:38383f', 136, 4)   # Slippers of the Seacaller

with suit('cloth116', 'mage'):
    # Soot-Covered Mantle: a tall collar of dark violet cloth edged in old gold, run down to a point on the breast; a dome of lilac glass in gold ribs on top, a gold band and a skirt of cloth under it, two long claws of pale crystal out over the arm
    SV, SVD, AG, LG = 'cloth:4c3464', 'cloth:3c2c4c', 'gold:a88c5c', 'crystal:b48ce8'
    with sf(*bowl((0.36, 0.26, 0.25, 1.14, 1.20), (0.38, 0.32, 0.29, 1.00, 1.00), (0.38, 0.36, 0.30, 0.90, 0.80)), thick=0.016): P('~-50,-3! 50,-3! 50,58! 40,80! 32,66! 20,82! 10,68! 0,83! -10,68! -20,82! -32,66! -40,80! -50,58!', D(SVD, 1.25), t=4, b=4); folds(-44, 44, 4, 66, 9, 4, 8, 0.4, 0.3); [ln(q, 2.6, AG) for q in ('~-48,54 -40,72 -32,60 -20,74 -10,62 0,76 10,62 20,74 32,60 40,72 48,54', '~-46,40 -36,48 -36,34 -26,34 -26,52 -12,40 0,54 12,40 26,52 26,34 36,34 36,48 46,40')]
    with sf(ar(0.40, 1.40, 1.16, 0.27, 0.0, sq=0.8), ar(0.56, 1.34, 1.10, 0.31, 0.0, sq=0.8), ar(0.72, 1.20, 1.06, 0.31, 0.02, sq=0.9), ar(0.80, 1.08, 1.03, 0.29, 0.04, sq=1.0), thick=0.02):   # (the shoulder piece)
        P('~-50,-3! 50,-3! 50,66! 34,76 20,70! 0,82! -20,70! -34,76 -50,66!', SV, t=5, b=5); bar('~-50,62 -34,71 -20,66 0,77 20,66 34,71 50,62', 5, AG); bar('~-50,8 0,8 50,8', 6, AG); [bar2(q, 2.6, AG) for q in ('~8,14 8,60 22,54 22,28 34,28 34,58 46,52', '~14,14 14,44')]; [S(q, 8, 0.45, 0.3) for q in ('~-28,20 -28,56', '~28,34 28,56', '~0,16 0,60')]; nicks(-44, 44, 12, 60, SV, 14, 5)
    with sf(peak([0.23, 0.22, 0.19, 0.17], '0.27,1.10', '0.25,1.27', '0.17,1.47', '0,1.62'), peak([0.30, 0.30, 0.30, 0.29], '0.33,1.04', '0.31,1.25', '0.18,1.43', '0,1.52'), peak([0.36, 0.38, 0.40, 0.41], '0.33,1.00', '0.31,1.22', '0.18,1.38', '0,1.45'), thick=0.02):   # (the collar)
        full(SV); P('~-50,40! -30,36 0,40 30,36 50,40! 50,83! -50,83!', SVD, t=5, b=3); bar('-50,2 50,2', 6, AG); bar('-50,42 50,42', 4, AG); bar('-50,77 50,77', 5, AG); [bar(f'{s*48},0 {s*48},80', 5, AG) for s in (1, -1)]; [ln(f'~{s*44},12 {s*36},12 {s*36},30 {s*28},30 {s*28},14 {s*20},14 {s*20},32 {s*10},32 {s*10},12 {s*2},12', 2.4, AG) for s in (1, -1)]; [ln(f'~{s*42},50 {s*30},52 {s*30},68 {s*18},68 {s*18},52 {s*4},56', 2.4, AG) for s in (1, -1)]; nicks(-44, 44, 6, 72, SV, 22, 8)
    for s in (1, -1):   # (the point it comes to on the breast, and behind)
        r_, f = pan(0.13, 0.55, 1.34, 0.86, lambda o, u: s * (0.335 + 0.02 * (1.34 - u)), 5)
        with sf(*r_, thick=0.018): Q_ = '0.15,1.30! 0.42,1.32! 0.46,1.16! 0.52,1.08! 0.36,0.89! 0.15,1.10!'; P(f(Q_), SV, t=6, b=5); bar(f('0.16,1.28 0.16,1.105 0.36,0.905 0.505,1.075 0.45,1.15 0.41,1.30'), 4, AG); bar(f('0.24,1.30 0.24,1.12 0.355,1.0 0.42,1.07 0.37,1.13 0.34,1.30'), 2.6, AG); [S(f(q), 8, 0.4, 0.35) for q in ('~0.20,1.26 0.20,1.12 0.30,1.0', '~0.30,1.28 0.30,1.12')]
    with sf(*[' '.join(f'{0.50+r*1.02*math.sin(q):.3f},{u:.3f},{r*math.cos(q):.3f}' for q in np.linspace(math.pi, -math.pi, 13)) for u, r in ((1.32, 0.20), (1.42, 0.195), (1.50, 0.155), (1.555, 0.09), (1.575, 0.012))], thick=0.012):   # (the glass)
        full(LG, t=5, b=2); [P(f'~{x-6},16! {x+1},14! {x+1},44! {x-3},50!', 'crystal:e8d4ff', t=5.2, b=2) for x in (-38, -13, 12, 37)]; [F(f'~{x+6},16 {x+11},16 {x+8},52', 'crystal:8c50d0') for x in (-38, -13, 12, 37)]; [bar(f'{x},-2 {x},78', 5, AG) for x in (-50, -25, 0, 25, 50)]; bar('-50,3 50,3', 8, AG); bar('-50,64 50,64', 5, AG)
    shine('0.52,1.52,0', 0.34, 'a050f0', 0.55); [shine(f'0.52,1.52,{z}', 0.13, 'f0d8ff', 0.5) for z in (0.17, -0.17)]
    for z, u, q in ((0.15, 1.17, 1.0), (0.0, 1.12, 1.15), (-0.15, 1.17, 1.0)): sh(f'0.68,{u+0.06},{z} 0.84,{u-0.03},{z*1.15} {0.84+0.24*q},{u-0.19*q},{z*1.3}', [0.03, 0.06, 0.003], 'crystal:b89cec', sides=4, flat=0.6); shine(f'0.90,{u-0.07},{z*1.2}', 0.12, 'a878f0', 0.4)
    PG, PO, PS, PR = 'cloth:28401c', 'cloth:8c6028', 'steel:645c5c', 'glow:e83018'
    with ch(PG, PS, PG, PG):   # Palebone Robes: silver ribs over green and amber, two red stones
        [P2(q, PO, t=4, b=3) for q in ('~22,14! 40,20 52,44! 34,50', '~64,-4! 84,-4! 80,30! 66,20', '~14,82! 34,76 44,100! 24,110', '~60,60! 80,54 84,84! 66,86')]; [ln(q, 4.2, PS) for q in ('~10,34 30,44 56,40 84,50', '~8,56 28,66 56,62 84,72', '~6,80 26,92 54,88 84,98', '~14,-2 26,16 20,34', '~56,-4 54,24 60,40')]; [P(f'~-22,{y}! 0,{y+14} 22,{y}! 14,{y+16} 0,{y+24}! -14,{y+16}', PS, t=6, b=4) for y in (40, 62, 84)]; O(0, 22, 9, PR, set='gold:a88c48', ry=14)
    with sleeves(): X('arm', -4, 50, PG, t=2); P('~4,-4! 24,-4! 37,20 30,40! 10,20', PO, t=4, b=3); [ln(q, 3.6, PS) for q in ('~-73,16 0,20 37,34 73,16', '~-73,36 0,40 37,52 73,36')]
    with gown(flare=[(0, 0.012), (60, 0.012), (100, 0.04), (115, 0.045)], thick=0.012): X('gown', -4, 113, PG, t=2); [ln(q, 3.6, PS) for q in ('~-73,10 0,16 37,26 73,10', '~-73,40 0,46 37,56 73,40')]; [P(f'~{x},20! {x+12},34 {x},50! {x-12},34', PO, t=4, b=3) for x in (0, 37, -40)]; X('gown', 74, 114, 'cloth:241e20', t=4, b=3); [I(f'-73,{y} 73,{y}', 3.4, PS) for y in (75, 92, 111)]
    co(PS, 'silver:948c90', y=-13)
    with robe(wide=0.085): X('skirt', -4, 134, PG, t=2); [P2(q, PO, t=4, b=3) for q in ('~24,-4! 40,14 40,44! 26,30', '~20,60! 40,76 36,110! 24,96', '~66,10! 82,40 70,76! 58,44', '~110,20! 124,60 110,96! 98,60')]; [P(f'~-26,{y}! 0,{y+14} 26,{y}! 16,{y+17} 0,{y+25}! -16,{y+17}', PS, t=6, b=4) for y in (-8, 34)]; O(0, 22, 9, PR, set='gold:a88c48', ry=14); [ln(q, 4, PS) for q in ('~20,56 6,80 24,104 40,130', '~26,-2 48,30 42,76 60,128', '~84,-4 92,50 80,128', '~140,-4 140,60 150,128')]; P('~0,64! 10,84 0,106! -10,84', PO, t=5, b=3); X('skirt', 112, 134, 'cloth:241e20', t=5, b=3); ln('~-200,113 -60,113 -30,106 0,118 30,106 60,113 200,113', 3.6, PS); I('-200,131 200,131', 3, PS)
    with br('gold:ae9a36', 'cloth:574d45', y=(66, 110), w=6): flames('fore', 98, 14, 'cloth:b03a3e', 16, seed=2); [O(x, 82, 4, 'glow:e84828', set='cloth:574d45') for x in (37, -36)]   # Combustion Bracers
    with gl('silver:a4a4a1', 'cloth:3c3b38', 'cloth:3c3b38', 'cloth:4c4b46', GCUFF): [(ln(f'{x-5},{y-6} {x+5},{y-6} {x},{y} {x},{y+7}', 2.2, 'glow:d1c597')) for x, y in ((14, 80), (37, 82), (60, 80), (-12, 82), (-36, 80), (-60, 82))]; X('hand', 94, 98, 'gold:d1c597', t=5, b=1.5); O(37, 118, 4, 'glow:d1c597', set='cloth:3c3b38')   # Gloves of Glistening Runes
    servant()   # Girdle of Bane
    RD, RDG = 'leather:5b401d', 'gold:bab059'
    with hp(RD, RDG, band='leather:3c2810'): [S2(q, 8) for q in ('~40,134 50,150 44,172', '~80,132 74,150 84,174')]; [O2(x, 140 + (x - 30) * 0.2, 2.6, 'gold:cfa154') for x in (34, 50, 66, 82)]; P2('~60,150! 96,146! 92,178! 66,178!', 'leather:7c5a2c', t=5, b=4); stitch2 = I2('~64,152 92,149 89,176', 1.6, RDG)   # Leggings of the Ruins Dweller
    with lg(RD, RDG): knee('leather:7c5a2c', RDG, 56); [ln(f'~-30,{y} 4,{y+5} 38,{y}', 2.6, 'gold:cfa154') for y in (14, 30)]; [S(q, 7) for q in ('~-20,0 -14,20 -22,40', '~20,0 24,20 18,40')]; [ln(f'~-26,{y} 0,{y+5} 26,{y}', 3, 'leather:3c2810') for y in (76, 84)]
    with bt('leather:352b2b', None, None, CUFF, (42, 56), 'black:140e0e'): zig(44, 18, 'leather:6e5433', 9, -66, 66, 9, t=6, b=4, pat=('fur', 9)); [P(f'~{x-5},102! {x+5},102! {x},122!', 'bone:c8bca0', t=6, b=3) for x in (-20, 0, 20)]; [ln(q, 2.6, 'crystal:58cece') for q in ('~-20,72 0,80 20,72', '~-18,84 0,92 18,84')]; O(0, 100, 5, 'gem:58cece', set='leather:6e5433'); toe('leather:241c1c', 136, 3)   # Boots of the Ursine

with suit('cloth117', 'mage'):
    # Mantle of Wavering Calm: a bowl of pale steel, riveted, its panes of violet crystal, run to a point over the arm; a crown of violet crystal standing out of it, crescents of steel curled before and behind it, violet light streaming up its outer side; grey cloth beneath, and a ring with a carved tag before and behind
    PS, PSD, VC, VD = 'silver:a8a8b4', 'silver:787c90', 'crystal:a88cd4', 'crystal:6c3c94'
    with sf(*bowl((0.36, 0.34, 0.27, 1.02, 0.94), (0.36, 0.40, 0.29, 0.94, 0.87), (0.36, 0.42, 0.30, 0.86, 0.75)), thick=0.014): P('~-50,-3! 50,-3! 50,60! 38,82! 28,64! 14,70 0,83! -14,70 -28,64! -38,82! -50,60!', 'cloth:4c4c4c', t=4, b=4); folds(-44, 44, 2, 70, 9, 7, 8, 0.45, 0.3)
    with sf(peak([0.17, 0.16, 0.15, 0.15], '0.28,0.96', '0.26,1.20', '0.17,1.38', '0,1.46'), peak([0.25, 0.25, 0.25, 0.25], '0.33,0.92', '0.31,1.20', '0.19,1.38', '0,1.45'), thick=0.03): full(PS); I('-50,2 50,2', 2, D(PS, 1.4)); I('-50,40 50,40', 2, D(PS, 0.4)); nicks(-46, 46, 4, 74, PS, 20, 2)
    with sf(*bowl((0.40, 0.25, 0.27, 1.20, 1.40), (0.39, 0.33, 0.305, 1.12, 1.24), (0.38, 0.39, 0.325, 1.00, 1.02), (0.37, 0.42, 0.33, 0.97, 0.87), n=13), thick=0.02):
        full(PS); Z('~-50,50 50,50 50,84 -50,84', 0.85, 10)
        for s in (1, -1):
            q = lambda w: mir(w, s)
            P(q('~48,34! 34,30! 28,44! 34,68! 48,62!'), VC, t=5.5, b=2, lift=-0.6); [F(q(w), c) for w, c in (('46,36 38,34 40,48', 'gem:dcd0ff'), ('34,44 40,50 36,62', VD), ('46,50 42,60 46,60', VD))]; bar(q('48,33 34,29 27,44 34,69 48,63'), 3, PSD)
            P(q('~23,30! 17,26! 15,42 10,56! 11,72! 16,72! 15,58 22,46!'), VC, t=5.5, b=2, lift=-0.6); I(q('~20,30 19,42 13,56 13,70'), 2, 'gem:e0d4ff'); bar(q('~23,29 17,25 14.5,42 9,56 10,73 17,73 16,58 23,46 23,29'), 1.8, VD)
            P(q('~8,20! 3,18! 3,50 2,72! 5,72! 7,50'), VC, t=5.5, b=2, lift=-0.6); I(q('~5.5,22 5,50 4,70'), 1.6, 'gem:e0d4ff')
            for x, y in ((28, 22), (12, 20), (40, 22)): O(s * x, y, 2.6, PSD); O(s * x, y, 1.5, 'silver:d8d8e8')
        bar('-50,75 50,75', 9, PS); bar('-50,5 50,5', 11, PS); nicks(-48, 48, 6, 76, PS, 34, 5)
    for q, r in (('0.46,1.14,0.20 0.50,1.46,0.22 0.52,1.80,0.17', 0.10), ('0.60,1.16,0.10 0.68,1.50,0.12 0.72,1.80,0.10', 0.10), ('0.62,1.16,-0.02 0.71,1.50,0.0 0.75,1.88,0.0', 0.13), ('0.60,1.16,-0.12 0.68,1.50,-0.13 0.72,1.82,-0.12', 0.10), ('0.46,1.14,-0.20 0.50,1.46,-0.22 0.52,1.78,-0.18', 0.10), ('0.36,1.18,0.04 0.32,1.50,0.06 0.27,1.70,0.06', 0.09), ('0.36,1.18,-0.08 0.34,1.44,-0.10 0.31,1.58,-0.11', 0.08)): sh(q, [r * 0.55, r, 0.003], 'crystal:9470c0', sides=4, flat=0.6); a, b_, c = q.split(); x, y, z = map(float, b_.split(',')); sh(f'{x-0.01},{y-0.12},{z*1.12} {x},{y+0.04},{z*1.12} {x+0.005},{y+0.17},{z*1.05}', [0.012, r * 0.55, 0.003], 'gem:cfc0f4', sides=4, flat=0.6)
    for s in (1, -1):
        sh(f'0.17,1.40,{s*0.27} 0.24,1.25,{s*0.32} 0.35,1.18,{s*0.33} 0.44,1.26,{s*0.31} 0.45,1.40,{s*0.27} 0.40,1.50,{s*0.24}', [0.003, 0.045, 0.06, 0.05, 0.036, 0.003], BL(PS), sides=5, flat=0.6); sh(f'0.44,1.18,{s*0.30} 0.54,1.34,{s*0.28} 0.50,1.56,{s*0.24} 0.42,1.66,{s*0.20}', [0.03, 0.05, 0.04, 0.003], BL(PS), sides=5, flat=0.6)
        r_, f = pan(0.42, 0.60, 1.02, 0.46, lambda o, u: s * 0.345, 3)
        with sf(*r_, thick=0.02): P(f('0.475,0.920! 0.545,0.920! 0.55,0.700! 0.47,0.700!'), 'leather:3c3c40', t=4, b=3); S(f('0.51,0.920 0.51,0.700'), 8, 0.4, 0.3); P(f('0.51,1.020! 0.565,0.985! 0.565,0.920! 0.51,0.885! 0.455,0.920! 0.455,0.985!'), PS, t=6, b=3); P(f('0.51,0.985! 0.535,0.967! 0.535,0.938! 0.51,0.920! 0.485,0.938! 0.485,0.967!'), 'black:18141c', t=4, b=1); P(f('0.51,0.730! 0.59,0.630! 0.53,0.500! 0.43,0.600!'), PS, t=7, b=4); [ln(f(q), 5, PSD) for q in ('~0.47,0.600 0.51,0.660 0.55,0.630 0.52,0.590 0.50,0.620',)]
        sh(f'0.585,0.64,{s*0.35} 0.58,0.56,{s*0.35} 0.555,0.48,{s*0.35}', [0.003, 0.03, 0.003], VC, sides=4, flat=0.5)
    for z, h, w, c, a in ((0.11, 0.85, 0.34, 'a060e8', 0.5), (-0.11, 0.85, 0.34, 'a060e8', 0.5), (0, 1.0, 0.40, 'b078f0', 0.5), (0.05, 0.72, 0.20, 'f4d8ff', 0.55), (-0.06, 0.66, 0.20, 'f4d8ff', 0.5)): blaze(f'{0.86-abs(z)*0.6},0.90,{z}', h, w, c, a, lean='-0.16,0,0')
    shine('0.82,1.46,0', 0.30, 'e0a0ff', 0.6); shine('0.82,1.46,0', 0.16, 'fff4ff', 0.6)
    FV, FVP, FVO = 'cloth:604345', 'cloth:c0a4a6', 'cloth:be5842'
    with ch(FV, FVP, FV, FV):   # The Sanctum's Flowing Vestments
        [P2(q, FVP, t=5, b=4) for q in ('~40,-4! 66,-4! 30,60 0,96! 0,74! 22,46',)]; [ln(q, 2.4, FVO) for q in ('~41,-4 23,46 0,74', '~66,-4 31,60 0,97')]; [S2(q, 9) for q in ('~40,60 60,70 84,60', '~30,84 54,96 84,88', '~70,10 80,24 94,16')]; pl('~0,28! 9,44 0,62! -9,44', 'gem:e0603c', FVO, 7, 3, 2.6); [O2(x, 108, 3, FVO) for x in (12, 34, 56, 78)]
    with gown(flare=[(0, 0.014), (50, 0.012), (100, 0.10), (115, 0.12)], thick=0.012): X('gown', -4, 113, FV, t=2); [S(q, 10, 0.5, 0.5) for q in ('~10,16 40,26 66,14', '~10,60 26,76 20,94', '~50,40 54,70 48,94')]; X('gown', 90, 98, FVO, t=4, b=2); X('gown', 100, 114, FVP, t=4, b=3)
    co(FVP, FVO)
    with robe(wide=0.09): X('skirt', -4, 134, FV, t=2); folds_((64, 84, 106, 130, 154, 180)); [P2(q, FVP, t=5, b=3) for q in ('~4,-4! 24,-4! 34,60 46,120! 20,120! 14,60',)]; [ln(q, 2.4, FVO) for q in ('~4,-4 14,60 20,120', '~24,-4 34,60 46,120')]; [P2(f'~{14+y*0.17},{y-9}! {20+y*0.17},{y} {14+y*0.17},{y+9}! {8+y*0.17},{y}', FVO, t=7, b=2) for y in (14, 44, 74, 102)]; X('skirt', 118, 124, FVO, t=5, b=2); X('skirt', 125, 134, FVP, t=5, b=2)
    with br('leather:201c30', None, y=(64, 110), w=4): [rim('fore', a, b, 'steel:44405c', 5) for a, b in ((64, 76), (98, 110))]; [ln(q, 2, 'silver:8c88a8') for x in range(-66, 73, 24) for q in (f'{x},66 {x+10},74', f'{x+10},66 {x},74', f'{x},100 {x+10},108', f'{x+10},100 {x},108')]; [S(f'~-73,{y} 0,{y+3} 73,{y}', 6) for y in (82, 91)]   # Shackles of the Odalisque
    with gl('cloth:2d4257', 'cloth:5bc3cb', 'cloth:2d4257', 'cloth:1c2c3c'): [ln(q, 5, 'cloth:3c566e') for q in ('~-73,76 0,90 73,76', '~-73,90 0,76 73,90')]; [O(x, 83, 3.4, 'glow:37b0cf', set='cloth:5bc3cb') for x in (37, -36)]; [ln(q, 2, 'cloth:37b0cf') for q in ('~14,110 37,120 60,110', '~18,122 37,132 56,122')]   # Handwraps of Surrendered Hope
    def cinch(m, e, m2, hot):
        with wb(m, None, w=4): X('belt', 107, 111, e, t=5, b=2); P('~-60,122! -30,134 0,130 30,134 60,122! 54,138! 26,146 0,152! -26,146 -54,138!', m2, t=5, b=4); pl('~-16,106! 0,111 16,106! 20,122 0,134! -20,122', m, e, 8, 4, 3); P('~0,113! 5,119 0,127! -5,119', hot, t=9, b=1.5); [ln(q, 3.6, e) for s in (1, -1) for q in (f'~{s*22},112 {s*30},126 {s*46},124 {s*48},114 {s*38},114', f'~{s*56},112 {s*70},126 {s*100},128')]; [P2(f'~{x-9},113! {x+9},113! {x+6},129! {x-6},129!', D(m, 1.5), t=5, b=3) for x in (92, 124, 156, 186)]
    cinch('leather:2c2030', 'steel:5c4c60', 'cloth:5c2c38', 'glow:a070e0')   # Icehowl Cinch
    BG, BGP = 'cloth:731c11', 'cloth:40264c'
    with hp(BG, BGP, band=BGP): cod(BGP, 'gold:dcbf49', 126, 168, 17); O(0, 142, 6, 'glow:dcbf49', set='gold:a8842c', ry=8); [ln(q, 3, 'gold:dcbf49') for q in ('~24,132 50,144 60,178', '~96,132 78,150 90,178')]   # Leggings of Burning Gleam
    with lg(BG, BGP): flames('leg', 60, 22, 'gold:dcbf49', 17, seed=4); X('leg', 58, 90, BGP, t=3, b=2); [S(q, 7) for q in ('~-20,0 -14,20 -22,36', '~20,0 24,20 18,36')]; [I(f'-66,{y} 66,{y}', 2, 'gold:dcbf49') for y in (80,)]
    with boots(): X('boot', 108, 156, 'leather:1c1412', t=2.5, b=3); P2('~-4,112! 30,108! 40,128 30,142! -4,138!', 'cloth:0f3c18', t=5, b=3); [ln(q, 3, 'leather:3c2c20') for q in ('~-46,112 0,106 46,112', '~-44,146 0,138 44,146')]; [S(q, 6) for q in ('~-20,118 0,122 20,118', '~-24,130 0,134 24,130')]   # Two-Toed Sandals
