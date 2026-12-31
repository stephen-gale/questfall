# The Horde's own Tier 9, worn by its Faction Champions in the Trial of the Crusader: Koltira's (Death Knight), Hellscream's (Warrior), Liadrin's (Paladin) and Thrall's (Shaman),
# each drawn after WoW's own model of it, seen from all sides (scripts/villains/displays.txt). The three plate sets are one shape in three metals.
from bosshide import *
from setkit import *
from suits_set_warrior import scr, BL, SP, half
from suits_set_paladin import tilt, sho, around, SHO, HEA, bootp
from suits_set_shaman_c import two, furs
from suits_people_i2 import cape
HORDE = [(0.18, 1.27, -0.30), (0.21, 1.14, -0.41), (0.23, 0.96, -0.46), (0.27, 0.76, -0.51), (0.31, 0.56, -0.56), (0.37, 0.36, -0.61), (0.42, 0.20, -0.65)]   # (the Horde's red cloak, which all of them wear)
DOWN = [(o * 0.92, 1.27 - (1.27 - u) * 1.28, d - 0.06) for o, u, d in HORDE]   # (longer, and hung straighter from a stooping back)
AN = (12, 5)
def E(q, w=3.4, m='gold:b08c60', dk=0.26, hi=1.3): I(q, w + 2.2, D(m, dk)); I(q, w, m); I(q, w * 0.3, D(m, hi))
def E2(w, m, *q, **k): [E(x, w, m, **k) for x in two(*q)]
def fit(rows, k=0.86, kz=0.84):
    """Rows for a shoulder brought in about its joint: our arms are short, and what hangs past the elbow in the air hides the vambrace and the breast."""
    return [' '.join((lambda x, y, z: f'{0.22+(x-0.21)*k:.3f},{1.205+(y-1.15)*k:.3f},{z*kz:.3f}')(*map(float, q.split(','))) for q in r_.split()) for r_ in rows]
def moved(fn, f, *a):
    """What fn paints, its y put through f."""
    L = G.ME[0].parts; n = len(L); fn(*a)
    for q in L[n:]:
        for k in ('o', 'L'):
            if k in q: q[k] = [(u, f(v)) for u, v in q[k]]
def flip(q): return ' '.join(('~' if p[0] == '~' else '') + (lambda a, b: f'{200-float(a):g},{b}')(*p.lstrip('~').split(',')) for p in q.split())
def marble(x0, y0, x1, y1, m, n=26, seed=1, l=9):
    """Cloudy light in a polished plate, and its scratches."""
    g = np.random.default_rng(seed)
    for i in range(n): x, y, a = g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(-0.6, 1.2); I(f'~{x:.1f},{y:.1f} {x+l*.5*math.cos(a)+g.uniform(-2,2):.1f},{y+l*.5*math.sin(a):.1f} {x+l*math.cos(a):.1f},{y+l*math.sin(a)+g.uniform(-2,2):.1f}', [0.3, g.uniform(0.8, 2.2), 0.3], D(m, g.uniform(0.75, 1.5)))
    scr(x0, y0, x1, y1, m, n // 2, seed + 1)
def crags(x0, x1, y0, y1, nx, ny, m, seed=1, gap=0.9, hot=None, lit=None):
    """Broken stone: many-sided blocks fitted together, dark between them, or fire where lit(x, y) is over chance."""
    from shapely.geometry import MultiPoint, Polygon as Pg, box
    from shapely.ops import voronoi_diagram
    g = np.random.default_rng(seed); w, h = (x1 - x0) / nx, (y1 - y0) / ny; pts = [(x0 + (i + g.uniform(0.1, 0.9)) * w, y0 + (j + g.uniform(0.1, 0.9)) * h) for i in range(-1, nx + 1) for j in range(-1, ny + 1)]; b = box(x0, y0, x1, y1)
    for c in voronoi_diagram(MultiPoint(pts)).geoms:
        c = c.intersection(b)
        if c.is_empty or c.area < 6: continue
        u, v = c.centroid.coords[0]; k = lit(u, v) if lit else 0
        if hot and k > 0: [P(list(c.buffer(-s, join_style=2).exterior.coords)[:-1][::1], z, t=2 + s, b=0.6) for s, z in ((0, D(hot, 0.45)), (0.5, hot)) if not c.buffer(-s, join_style=2).is_empty]
        q = c.buffer(-(gap * (1 + 1.6 * max(k, 0)) if hot else gap), join_style=2)
        if q.is_empty or q.geom_type != 'Polygon': continue
        o = list(q.exterior.coords)[:-1]; n_ = D(m, g.uniform(0.72, 1.35)); P(o, n_, t=6 + g.uniform(0, 2), b=3.5); x_, y_, X_, Y_ = q.bounds
        a = g.uniform(-0.5, 0.5)   # (each block cut in facets: light above, dark below)
        for m_, k_ in ((-0.12, 1.55), (0.62, 0.62)):
            cy = y_ + (Y_ - y_) * (0.42 if k_ > 1 else m_); t = [(x_ - 9, cy - 9 * a), (X_ + 9, cy + 9 * a)]; half_ = Pg([*t, (X_ + 9, y_ - 20), (x_ - 9, y_ - 20)]) if k_ > 1 else Pg([*t, (X_ + 9, Y_ + 20), (x_ - 9, Y_ + 20)]); f_ = q.buffer(-0.5).intersection(half_)
            if not f_.is_empty and f_.geom_type == 'Polygon' and f_.area > 1.5: F(list(f_.exterior.coords)[:-1], D(n_, k_))
        if (X_ - x_) > 5: I(f'{x_+(X_-x_)*.15:.1f},{y_+(Y_-y_)*.42-a*5:.1f} {u:.1f},{y_+(Y_-y_)*.42:.1f} {X_-(X_-x_)*.15:.1f},{y_+(Y_-y_)*.42+a*5:.1f}', 0.7, D(n_, 2.0))

# ── The three plate sets ──────────────────────────────────────────────────────────────────────────────────────────────────
def spiked(K, RI, DK, SK, ST, FU, smoke, gilt=None):
    """Their shoulders: a studded collar standing by the neck, a dome with a great spike up and out of it, others before, behind and outward, a studded flange round its foot over a fringe of fur, a dark plate hung outside."""
    t_ = lambda *r: tilt(fit(r), *AN); hi = D(RI, 1.3)
    with form(*t_(half(0.90, 1.14, 0.27, 0.55), half(0.97, 1.04, 0.32, 0.55), half(0.97, 0.91, 0.32, 0.55)), thick=0.035, step=(8, 10)):   # (the plate outside)
        P('-50,0! 50,0! 50,66! 34,74! 20,68! 0,80! -20,68! -34,74! -50,66!', DK, t=5, b=7); scr(-46, 6, 46, 70, DK, 34, 3); E('-49,65 -34,72 -20,66 0,78 20,66 34,72 49,65', 3, D(DK, 1.4)); E('~-48,30 -24,26 0,32 24,26 48,30', 3, D(DK, 1.25)); [S(q, 7, 0.45, 0.5) for q in ('~-40,10 -20,20 0,14', '~8,16 24,22 44,10')]
        if gilt: [(P(f'~{x-12},40! {x+12},40! {x+9},52 {x},58! {x-9},52', D(RI, 0.62), t=8, b=5), E(f'~{x-12},40 {x-9},52 {x},58 {x+9},52 {x+12},40', 2, D(RI, 0.9))) for x in (-32, 0, 32)]
        else: [O(x, y, 4.4, D(ST, 0.75), ry=6.5, set=D(DK, 0.6)) for x, y in ((-38, 50), (-14, 48), (14, 48), (38, 50))]
    if FU:
        with form(*t_(half(0.84, 1.10, 0.385, 0.22), half(0.86, 0.98, 0.40, 0.22), half(0.84, 0.90, 0.385, 0.22)), thick=0.02, step=(7, 10)): [furs((a, 6), (b, 6), 15, 58, FU, rows=3, seed=s) for a, b, s in ((-49, -12, 3), (12, 49, 5))]
    else:
        with form(*t_(half(0.84, 1.10, 0.385, 0.22), half(0.86, 0.98, 0.40, 0.22), half(0.84, 0.90, 0.385, 0.22)), thick=0.02, step=(7, 10)):   # (dark cloth licked with gold)
            [P(f'~{s*50},0! {s*12},0! {s*14},56! {s*32},66 {s*50},58!', 'cloth:40343e', t=4, b=5) for s in (1, -1)]; [E(f'~{s*50},56 {s*42},60 {s*39},40 {s*36},20', 3, RI) for s in (1, -1)]; [E(q, 3, RI) for q in two('~50,57 32,65 14,55', '~33,64 30,46 24,34 26,20', '~30,46 34,38 32,26', '~20,58 19,44 15,34')]; [S(q, 6, 0.5, 0.5) for q in two('~46,10 44,44', '~22,6 21,30')]
    with form(*t_(ar(0.28, 1.46, 1.10, 0.27, 0.02, sq=0.7), ar(0.42, 1.55, 1.05, 0.35, 0.02, sq=0.66), ar(0.60, 1.46, 1.03, 0.36, 0.0, sq=0.66), ar(0.78, 1.22, 1.00, 0.28, 0.0, sq=0.75)), thick=0.03, rise=0.8, step=(7, 8)):   # (the dome)
        P('-50,0! 50,0! 50,80! -50,80!', K, t=4, b=5); marble(-48, 14, 48, 74, K, 60, 7, 7); Z('~-22,16 22,16 24,44 -24,44', 1.35, 8); E('-50,16 50,16', 4, RI); E('-50,21 50,21', 1.6, D(K, 1.5))
        P('~-11,34! 11,34! 14,52 11,76! -11,76! -14,52', D(RI, 0.6), t=8, b=5); E('~-11,34 11,34 14,52 11,76 -11,76 -14,52 -11,34', 2.2, D(RI, 0.8)); [(S(f'~{s*20},28 {s*24},50 {s*20},76', 8, 0.5, 0.5), I(f'~{s*47},30 {s*30},34 {s*26},50 {s*32},74', 2, D(K, 0.45)), I(f'~{s*47},31.5 {s*31},35.5 {s*27},50 {s*33},74', 0.9, D(K, 1.6))) for s in (1, -1)] if not gilt else [E(q, 3.4, RI) for q in two('~18,30 24,44 34,34 44,42 40,60 28,56 24,70', '~46,20 34,22 28,28')]
    with form(*t_(half(0.80, 1.22, 0.375, 0.24, drop=-0.03), half(0.90, 1.14, 0.425, 0.24, drop=-0.02), half(0.89, 1.03, 0.415, 0.24, drop=-0.02)), thick=0.045, rise=0.8, step=(6, 10)):   # (the flange round its foot)
        P('-50,4! -30,0! 0,-3! 30,0! 50,4! 50,62! 38,80! 26,62! 0,56! -26,62! -38,80! -50,62!', RI if gilt else D(RI, 0.72), t=6, b=8); marble(-48, 6, 48, 58, RI if gilt else D(RI, 0.72), 30, 9, 8); E('-49,60 -38,77 -26,60 0,54 26,60 38,77 49,60', 3.4, D(RI, 1.1)); E('-50,6 -30,2 0,-1 30,2 50,6', 2.4, hi)
        if gilt: [(S(q, 7, 0.45, 0.55)) for q in two('~12,8 20,24 10,40', '~28,10 32,30 26,50', '~44,12 42,34 46,50')]; [(E(q, 3.4, D(RI, 0.35)), I(q, 0.8, 'black:140e08')) for q in two('~46,48 36,50 34,34 40,32 40,40')]
        else: [O(x, 34, 5, ST, ry=11, set=D(RI, 0.4)) for x in (-37, -14, 14, 37)]; [E(f'{x},4 {x-3},56', 2, D(RI, 0.42)) for x in (-25, 25)]
    with form(*t_(ar(0.17, 1.52, 1.06, 0.26, 0.03, sq=0.6), ar(0.20, 1.655, 1.00, 0.345, 0.06, sq=0.62), ar(0.31, 1.675, 1.00, 0.375, 0.05, sq=0.62), ar(0.36, 1.60, 1.02, 0.36, 0.05, sq=0.62)), thick=0.05, rise=0.9, hard=False, step=(5, 9)):   # (the collar)
        P('-50,0! 50,0! 50,80! -50,80!', D(RI, 0.62) if not gilt else D(RI, 0.75), t=4, b=5); marble(-49, 4, 49, 76, D(RI, 0.8), 40, 4, 6); P('-50,30! 50,30! 50,60! -50,60!', RI, t=7, b=5); [E(f'-50,{y} 50,{y}', 2.2, D(RI, 0.95)) for y in (30, 60)]; E('-50,74 50,74', 3, D(RI, 0.8)); S('-50,67 50,67', 5, 0.55, 0.4)
        if gilt: [(E(f'~{s*30},34 {s*22},50 {s*14},56 {s*9},48 {s*13},40 {s*16},46', 2.2, D(RI, 0.35)), E(f'~{s*4},56 {s*10},36 {s*20},34', 1.8, D(RI, 1.35))) for s in (1, -1)]; [O(s * x, 45, 1.3, D(RI, 0.35), ry=4) for s in (1, -1) for x in (24, 5)]
        else: [O(x, 45, 2.5, ST, ry=9, set=D(RI, 0.45)) for x in (-33, -25, -17, -8.5, 0, 8.5, 17, 25, 33)]
    for z in (1, -1):   # (its ends: a squared block, a lesser one under it, set with a pale stone in gold)
        with form(*t_(*[' '.join(f'{o+u*0.03:.3f},{h},{z*(d-0.05*abs(u)):.3f}' for u, o in ((-1, 0.235), (-0.7, 0.245), (0, 0.32), (0.7, 0.395), (1, 0.405))) for h, d in ((1.16, 0.425), (1.10, 0.445), (0.98, 0.44), (0.92, 0.415))]), thick=0.05, rise=1.0, step=(12, 12)):
            P('-48,0! 48,0! 48,54! -48,54!', D(RI, 0.95), t=7, b=8); E('-34,8 34,8 34,46 -34,46 -34,8', 5, D(RI, 0.5)); P('-44,54! 44,54! 38,78! -38,78!', D(RI, 0.72), t=6, b=6); [E(q, 4, D(RI, 1.35)) for q in ('-46,2 46,2', '-42,57 42,57')]
            if gilt: P('-30,12! 30,12! 30,44! -30,44!', 'gold:8c7c50', t=9, b=2); P('0,14! 22,28! 0,42! -22,28!', 'glow:e8dcb0', t=10, b=3); [I(q, 2, 'glow:c0d4b8') for q in ('-29,13 0,28 29,43', '29,13 0,28 -29,43')]
    up = lambda *k: tilt(fit([' '.join(k)]), *AN)[0]
    SP(up('0.55,1.38,0', '0.61,1.54,0'), [0.18, 0.155], BL('x:' + D(RI, 0.75).partition(':')[2]), sides=8, rings=2); SP(up('0.59,1.50,0', '0.63,1.60,-0.005', '0.79,1.76,-0.02', '0.97,1.93,-0.05'), [0.14, 0.128, 0.075, 0.002], SK, sides=6, rings=5)   # (the great spike)
    for z in (1, -1): SP(up(f'0.50,1.26,{z*0.34}', f'0.515,1.275,{z*0.42}'), [0.125, 0.105], BL('x:' + D(RI, 0.75).partition(':')[2]), sides=8, rings=2); SP(up(f'0.51,1.27,{z*0.38}', f'0.525,1.285,{z*0.46}', f'0.56,1.33,{z*0.66}'), [0.10, 0.085, 0.002], SK, sides=6, rings=4)
    SP(up('0.80,1.06,0', '0.94,1.10,0'), [0.155, 0.115], BL('x:' + D(DK, 1.05).partition(':')[2]), sides=8, rings=2); SP(up('0.90,1.09,0', '0.98,1.12,0', '1.20,1.21,0'), [0.108, 0.095, 0.002], SK, sides=6, rings=4)
    for a, r, al in (('0.62,1.52,-0.04', 0.36, 0.6), ('0.70,1.70,-0.05', 0.30, 0.55), ('0.79,1.87,-0.05', 0.24, 0.42), ('0.86,1.12,-0.06', 0.30, 0.35), ('0.56,1.98,-0.14', 0.26, 0.2)): halo(up(a).strip(), r, smoke, alpha=al)
def warhelm(K, RI, DK, SK, pale, brow, cheek=None, mask=None, edge_=None):
    """Their helm: a cap with a keeled crest drawn out before it like a ship's prow, a spike at each temple and another behind the cheek, a great guard over nose, mouth and chin, forked at its foot, four spikes on it; the eyes between."""
    g_ = lambda w, *q, m=RI: E2(w, m, *q); mk = mask or DK; ed = edge_ or RI
    with helm(off=0.035, bulge=lambda x, y: CAP(0.025, 10)(x, y) + (0.055 * np.exp(-(x / 50) ** 2) + 0.025) * np.clip((y - 154) / 34, 0, 1) * (np.abs(x) < 100) + 0.03 * np.exp(-((y - 224) / 14) ** 2) * (np.abs(x) > 170) + 0.02 * np.exp(-((y - 122) / 12) ** 2 - (x / 90) ** 2)):
        X('head', -4, 122, K, t=3, b=4); P2('~304,100! 100,100! 96,140! 122,176! 160,196! 304,206!', D(K, 0.8), t=4, b=5); marble(-290, 6, 290, 116, K, 90, 3, 14); marble(110, 130, 290, 200, K, 20, 5, 12); marble(-290, 130, -110, 200, K, 20, 6, 12)
        P2('~304,176! 210,172 150,166! 146,186! 200,208 304,222!', D(RI, 0.8), t=7, b=7); g_(4, '~304,178 210,174 150,168'); g_(3, '~304,150 220,146 140,136', '~304,96 230,90 150,96'); [S2(q, 10, 0.5, 0.45) for q in ('~304,60 240,50 180,70', '~304,124 240,118 190,124')]
        P2('~0,-4! 46,-4! 60,40! 44,60! 56,84! 40,100! 50,116! 0,122!', RI, t=8, b=6); [S2(q, 7, 0.4, 0.5) for q in ('~34,10 42,40 30,60', '~20,20 24,60')]; g_(3, '46,0 60,40 45,60 57,84 41,100 50,115')
        P2('~0,112! 60,108 104,96! 112,110! 100,126 60,134 0,140!', D(RI, 0.95), t=11, b=6); g_(2.4, '~0,138 60,132 102,124'); I2('~0,115 60,111 106,99', 2, D(RI, 1.55)); scr(-90, 108, 90, 134, RI, 16, 8)
        P2('~70,104! 112,98! 190,82! 200,100! 128,128! 104,140!', D(RI, 0.72), t=9, b=6); g_(2.6, '~72,106 112,100 192,84')   # (the bar back over the ear)
        P2('~92,140! 132,128! 176,172! 160,196! 118,214! 88,196! 84,166!', D(RI, 0.72), t=8, b=6); P2('~104,148! 130,140! 158,172! 146,184! 118,192! 100,180!', K, t=10, b=4); marble(104, 146, 150, 186, K, 12, 11, 8); marble(-150, 146, -104, 186, K, 12, 12, 8); g_(2.6, '~104,148 130,140 158,172 146,184 118,192 100,180 104,148')
        P2('~0,178! 30,175 66,170 92,160! 104,170 106,206 90,236 72,262! 50,248! 30,270! 14,250! 0,240!', mk, t=11, b=7); scr(-90, 166, 90, 250, mk, 40, 9); [S2(q, 9, 0.5, 0.5) for q in ('~60,170 84,196 76,240', '~22,190 26,214 22,240')]; g_(3, '~0,179 30,176 66,171 92,161 104,172 106,206 90,236 72,260 50,247 30,268 14,250 0,241', m=ed)
        P2('~0,174! 26,172! 16,188 14,214! 24,240! 0,232!', ed, t=13, b=5); g_(2, '~26,173 16,189 14,214 23,238', m=D(ed, 1.2)); I('0,181 0,228', 1.6, D(ed, 1.5)); [(P2(f'~{x-15},{y}! {x},{y-13}! {x+15},{y}! {x},{y+13}!', D(mk, 0.7), t=13, b=4)) for x, y in ((66, 184), (58, 224))]; brow(g_)
    KE = '0,2.02,-0.42 0,2.20,-0.24 0,2.30,0.02 0,2.35,0.30 0,2.43,0.70'
    with form(KE, '0.12,2.03,-0.41 0.12,2.17,-0.22 0.12,2.24,0.02 0.10,2.24,0.28 0.03,2.24,0.58', '0.20,1.96,-0.38 0.23,2.07,-0.20 0.24,2.10,0.02 0.18,2.08,0.25 0.045,2.05,0.45', slot='head', on='head', thick=0.03, rise=0.6, step=(8, 9)):   # (the crest's sides)
        P('-50,0! 50,0! 50,80! -50,80!', D(RI, 0.72), t=4, b=4); marble(-48, 4, 48, 76, D(RI, 0.75), 40, 6, 12); [S(q, 8, 0.5, 0.5) for q in ('~-40,40 0,26 40,20', '~-30,66 10,60 40,54', '~10,10 30,40 34,76')]; E('-50,3 50,3', 3.4, D(RI, 1.05)); E('-50,77 50,77', 3.4, RI)
    horn('0,2.00,0.41 0,2.14,0.49 0,2.30,0.60 0,2.48,0.76', [0.075, 0.066, 0.042, 0.002], BL(pale), sides=4, rings=6, both=False, flat=0.8, **HEA)
    rg = BL('x:' + D(RI, 0.8).partition(':')[2]); H4 = dict(sides=6, rings=4, **HEA)
    horn('0.38,1.95,0.10 0.44,1.98,0.10', [0.115, 0.095], rg, sides=6, rings=2, **HEA); horn('0.42,1.97,0.10 0.48,2.0,0.10 0.64,2.10,0.08', [0.085, 0.072, 0.002], SK, **H4)
    horn('0.42,1.62,-0.12 0.48,1.62,-0.13', [0.10, 0.08], rg, sides=6, rings=2, **HEA); horn('0.46,1.62,-0.13 0.52,1.63,-0.14 0.67,1.67,-0.18', [0.072, 0.06, 0.002], SK, **H4)
    [horn(q, [0.075, 0.06, 0.002], SK, **H4) for q in ('0.24,1.56,0.50 0.29,1.565,0.55 0.42,1.58,0.66', '0.20,1.37,0.50 0.25,1.365,0.55 0.37,1.34,0.67')]
def bossed(K, RI, DK, HI_, ST, hot, mark, FU):
    """The Death Knight's and the Warrior's chest: a mark on the breast held by two arms down from the shoulders, plates of the set's colour over a row of studs, wrapped bands below."""
    with chest():
        X('torso', -4, 126, DK, t=2); scr(-196, 0, 196, 124, DK, 60, 4)
        for g in (lambda q: q, flip):
            P2(g('~30,10! 60,2! 88,0! 98,40! 92,74! 40,80! 20,70!'), K, t=5, b=6); marble(24, 8, 90, 70, K, 26, 5, 9); marble(-90, 8, -24, 70, K, 26, 6, 9); [marble(a, 8, b, 70, K, 26, 7, 9) for a, b in ((110, 180), (-180, -110))]
            P2(g('~44,-6! 70,-6! 56,24 34,40! 30,58! 22,76! 8,80! 14,52! 24,32!'), RI, t=8, b=7); [E(q, 3, D(RI, 1.35)) for q in two(g('~44,-4 26,30 14,52'), g('~69,-4 56,24 35,41 30,60'))]; S2(g('~56,-2 42,22 26,40'), 8, 0.45, 0.5)
            [O2(float(flip('1,1').split(',')[0]) - x if g is flip else x, y, 3.6, ST, set=D(DK, 0.6)) for x, y in ((40, 72), (54, 70), (68, 68), (82, 66))]
            P2(g('~0,78! 30,82 60,78 98,72! 98,84! 60,90 26,94 0,90!'), RI, t=8, b=6); [E(q, 2.4, D(RI, 1.4)) for q in two(g('~0,80 30,84 60,80 98,74'))]; [(P2(g(f'~0,{y+4}! 40,{y+2} 98,{y-6}! 98,{y+7}! 40,{y+14} 0,{y+16}!'), m, t=6 - i, b=6), S2(g(f'~10,{y+10} 50,{y+8} 90,{y+1}'), 5, 0.5, 0.5)) for i, (y, m) in enumerate(((90, HI_), (104, D(HI_, 0.75))))]
        P('~-46,-6! 46,-6! 40,8 22,20 0,24! -22,20 -40,8', D(HI_, 0.8), t=9, b=5); P('~-34,-6! 34,-6! 28,4 14,12 0,14! -14,12 -28,4', 'black:0c0a10', t=5, b=1); E('~-46,-4 -40,8 -22,20 0,24 22,20 40,8 46,-4', 2.6, D(HI_, 1.3)); [O(x, y, 3, ST) for x, y in ((-34, 5), (-18, 15), (0, 18.5), (18, 15), (34, 5))]
        P('~-30,30! -14,36 0,34! 14,36 30,30! 28,52 20,72 16,84! 0,82! -16,84! -20,72 -28,52', RI, t=10, b=6); mark()
def studs_bracer(K, RI, DK, ST, FU):
    with bracers(off=0.02, flare=[(52, 0.05), (62, 0.034), (70, 0.012), (92, 0.012), (100, 0.034), (110, 0.044)]):   # a cuff with a heavy flared rim top and bottom, a plate of the set's colour outside with studs along its foot, fur within
        X('fore', 52, 111, DK, t=3); P('~4,66! 70,66! 70,100! 4,100!', K, t=5, b=4); marble(6, 68, 68, 98, K, 22, 5, 8); P('~-73,66! -8,66! -8,100! -73,100!', D(DK, 0.8), t=4, b=4); furs((-70, 66), (-16, 66), 12, 28, FU, rows=1, seed=3); [E(q, 4, RI) for q in ('8,66 8,100', '68,66 68,100', '-12,66 -12,100')]; [P(f'~{x-5},66! {x+5},66! {x+5},100! {x-5},100!', D(RI, 0.75), t=8, b=4) for x in (2, -73, 73)]
        for y0, y1 in ((52, 67), (99, 111)): P(f'-80,{y0}! 80,{y0}! 80,{y1}! -80,{y1}!', D(RI, 0.72), t=9, b=8); [E(f'-73,{y} 73,{y}', 2, D(RI, 1.05)) for y in (y0 + 2, y1 - 1.5)]; scr(-70, y0 + 2, 70, y1 - 2, RI, 14, y0)
        [O(x, 94, 3.2, ST, set=D(DK, 0.6)) for x in (20, 32, 44, 56)]; [O(x, 88, 3.4, ST, set=D(DK, 0.6)) for x in (-26, -56)]
def handguard(K, DK, e):
    with gloves(off=0.022, flare=[(98, 0.014), (112, 0.008), (132, 0.006)]):   # a guard on the back of the hand to the knuckles, the fingers and palm bare
        X('hand', 100, 113, DK, t=4, b=3); P('~-16,108! 84,108! 82,128! 62,137 36,139 10,137 -10,128!', DK, t=4, b=3); P('~6,108! 66,108! 64,124 36,130 8,124', K, t=6, b=4); marble(8, 109, 64, 126, K, 12, 3, 6); E('~-14,126 10,135 36,137 62,135 80,126', 1.8, e); S('~10,116 36,120 62,116', 5, 0.4, 0.4)
def knee_(KN, RI, holes):
    P('~0,28! 15,37 29,42! 31,56 20,70 0,78! -20,70 -31,56 -29,42! -15,37', KN, t=13, b=8, dome=True); marble(-26, 40, 26, 72, KN, 30, 6, 7); P('~0,28! 15,37 29,42! 28,50! 14,45 0,39! -14,45 -28,50! -29,42! -15,37', D(RI, 1.05), t=15, b=4); E('~-28,50 -14,45 0,39 14,45 28,50', 1.8, D(KN, 0.5)); I('~-28,43 -15,38 0,30 15,38 28,43', 1.4, D(RI, 1.8))
    if holes: [(O(x, y, 3.6, 'black:08080a', ry=2.2, set=D(KN, 0.6), t=13), I(f'~{x-4},{y+3} {x},{y+4} {x+4},{y+3}', 1.2, D(KN, 1.9))) for x, y in ((-16, 54), (16, 54), (-7, 63), (7, 63))]
    else: [E(q, 1.8, D(KN, 1.45)) for q in two('~24,48 20,56 22,62', '~12,46 11,53', '~8,74 14,66 18,68')]
KNEE = lambda y: 33 + (y - 28) * 0.54
SHIN = lambda y: 59 + (y - 76) * 0.66
def greaves(KN, LE, EG, RI, TO, FU, low, holes=True):
    """Their boots: a great knee plate standing up to a point before the knee, a boot wrapped behind, the shin's own mark, a cap on the toe."""
    with boots(off=0.018, flare=[(30, 0.052), (44, 0.046), (58, 0.024), (76, 0.018), (98, 0.018), (104, 0.004), (150, 0.0)]):
        X('boot', 44, 156, LE, t=2); scr(-64, 46, 64, 150, LE, 40, 4); [S(q, 8, 0.5, 0.45) for q in ('~-66,72 -50,76 -36,70', '~66,72 50,76 36,70', '~-46,112 0,106 46,112', '~-46,122 0,116 46,122')]; [P(f'~{s*34},44! {s*70},44! {s*70},52! {s*34},56!', D(EG, 0.9), t=7, b=5) for s in (1, -1)]; [E(f'{s*36},55 {s*68},51', 2.2, D(EG, 1.2)) for s in (1, -1)]
        [(P(f'~{s*30},84! {s*70},80! {s*70},92! {s*30},98!', D(EG, 0.7), t=5, b=4), E(f'~{s*30},84 {s*70},80', 2, EG)) for s in (1, -1)]
        if FU: [furs((s * 24, 46), (s * 40, 50), 6, 26, FU, rows=2, seed=3) for s in (1, -1)]
        moved(lambda: (P('~-20,68! 20,68! 24,90! 18,104! 0,110 -18,104! -24,90!', D(EG, 0.72), t=6, b=6), low()), SHIN); moved(lambda: knee_(KN, RI, holes), KNEE)
        P('~-48,124! -20,116! 0,112! 20,116! 48,124! 50,156! -50,156!', TO, t=6, b=6); Z('~-10,120 10,120 12,140 -12,140', 1.4, 6); [S(q, 7, 0.45, 0.5) for q in ('~-40,138 0,130 40,138', '~0,116 0,128 0,140')]; E('~-48,124 -20,116 0,112 20,116 48,124', 2.4, D(EG, 0.9)); X('boot', 150, 156, D(TO, 0.5), t=5, b=2)

with suit('plate500', 'knight'):   # Koltira's Battlegear of Triumph (the Horde's Death Knight): midnight blue and cold steel, a silver skull on the brow, a fanged one on the breast
    K, RI, DK, FU, ST = 'steel:28608c', 'steel:5c7490', 'steel:2c3c50', 'leather:8c8270', 'steel:88a8cc'; SK, HD_, PA = 'blued:3c5268', 'leather:222a38', 'steel:b4c4d8'; AMB = 'glow:ffb81c'
    def brow(g_): moved(skull_, lambda y: y + 7)
    def skull_():
        P('~-20,60! -8,46 0,44 8,46 20,60! 24,78! 18,90! 14,108! 0,116! -14,108! -18,90! -24,78!', PA, t=14, b=6, dome=True); [(P(f'~{s*4},84! {s*12},74 {s*20},76! {s*18},86 {s*9},90!', 'black:06080c', t=15, b=1), I(f'~{s*4},82 {s*12},72 {s*21},75', 2, 'steel:e8f0fc')) for s in (1, -1)]; P('0,87! 4,96! -4,96!', 'black:06080c', t=15, b=1); [I(f'{x},99 {x*.9:.1f},111', 1.2, 'black:0c1018') for x in (-9, -5, -1.7, 1.7, 5, 9)]; I('~-12,98 0,101 12,98', 1.4, D(PA, 0.5))
    warhelm(K, RI, DK, SK, 'x:8c9cb0', brow, edge_=D(RI, 0.95))
    cape(DOWN, lean=22)
    spiked(K, RI, DK, SK, ST, FU, 'x:b8c4d4')
    def mark(): moved(fanged, lambda y: 44 + (y - 40) * 0.8)
    def fanged():
        PA = 'steel:94acc8'; P2('~2,40! 14,42 24,34! 24,54 18,66! 8,68 2,64!', PA, t=12, b=5); [(P(f'~{s*4},54! {s*10},47 {s*21},44! {s*19},52 {s*11},56!', 'black:1c1208', t=13, b=1), P(f'~{s*6},53! {s*11},48.5 {s*19},46! {s*17},51 {s*11},54!', AMB, t=14, b=1)) for s in (1, -1)]; P('0,56! 5,65! 0,63! -5,65!', 'black:0c0c10', t=13, b=1); I('0,42 0,54', 2, 'steel:e4ecf8'); I2('~3,43 12,44 22,38', 1.8, 'steel:e4ecf8')
        P('~-17,68! 0,66 17,68! 14,80 0,82 -14,80', 'black:101420', t=12, b=2); [P(f'{x-2.4},{y}! {x+2.4},{y}! {x},{y+h}!', 'steel:b8ccdf', t=14, b=1.4) for x, y, h in ((-14, 66, 15), (-8, 67, 9), (-3, 67, 7), (3, 67, 7), (8, 67, 9), (14, 66, 15))]
    bossed(K, RI, DK, HD_, ST, AMB, mark, FU)
    with sleeves(): X('arm', 30, 48, 'cloth:26262e', t=4, b=4); [S(f'~-73,{y} 0,{y+2} 73,{y}', 5, 0.5, 0.5) for y in (36, 42)]; E('-73,47 73,47', 1.6, 'steel:5c5c6c')
    studs_bracer(K, RI, DK, ST, FU); handguard('steel:1c4c5c', 'leather:2c2c32', 'leather:6c5c48')
    with belt(off=0.04):   # a dark girdle, fur by the buckle: a shield of steel in blue lines with a slit-eyed silver skull laid in an oval
        X('belt', 106, 135, HD_, t=4); [E(f'-200,{y} 200,{y}', 3.4, DK) for y in (107, 134)]; [O2(x, 121, 5, ST, set=D(RI, 0.5)) for x in (66, 92, 118, 144, 170, 194)]; [furs((s * 30, 106), (s * 56, 108), 8, 26, FU, rows=2, seed=4) for s in (1, -1)]
        P('-40,102! 0,99! 40,102! 42,122! 0,142! -42,122!', DK, t=9, b=5); P('-35,105! 0,103! 35,105! 36,120! 0,137! -36,120!', D(K, 1.25), t=11, b=4); I('-35,106 0,104 35,106 36,120 0,136.5 -36,120 -35,106', 2, PA); P('-29,109! 0,107! 29,109! 30,118.5! 0,132! -30,118.5!', 'steel:1c222e', t=11, b=2); [O2(24, 111, 1.8, 'glow:88d8e0')]
        O(0, 117, 21, D(RI, 0.6), ry=9.5, t=13); O(0, 116.5, 19, PA, ry=8, t=15); [(P(f'~{s*2},118.5! {s*8},116.5 {s*15},116.5! {s*12},120 {s*6},120.6!', 'black:0c1420', t=17, b=0.6)) for s in (1, -1)]; P('0,119.5! 1.6,122! -1.6,122!', 'black:0c1420', t=17, b=0.5); I('~-14,112 0,110 14,112', 2, 'steel:f0f8ff')
    BKC = 'cloth:20304a'
    with hp(BKC, None, 'cloth:1c2a42', band=HD_):
        [S2(f'~{8+i*5},{126+i*4} {40+i*4},{136+i*5} {88},{144+i*8}', 6, 0.5, 0.6) for i in range(5)]; [I2(f'~{10+i*5},{126+i*4} {42+i*4},{135+i*5} {90},{143+i*8}', 0.9, 'leather:6c5434') for i in range(5)]; P('~-14,124! 14,124! 8,150 0,170! -8,150', 'steel:2c3e54', t=4, b=5); S('0,128 0,164', 6, 0.4, 0.5)
        P2('~58,124! 112,120! 126,138! 116,160! 92,156! 84,170! 70,150!', K, t=8, b=7); marble(62, 126, 116, 152, K, 16, 5, 8); marble(-116, 126, -62, 152, K, 16, 5, 8); [E(q, 3, RI) for q in two('~58,125 70,150 84,168 92,155 116,159 125,138', '~64,132 90,140 120,134')]; P2('~84,130! 100,126 112,132! 100,138 86,137!', PA, t=11, b=3); I2('~88,133 100,131 108,133', 2, 'black:101824')
        P2('~130,126! 180,122! 190,150! 150,162! 128,150!', D(K, 0.75), t=6, b=6); [E(q, 2.6, D(RI, 0.8)) for q in two('~130,126 128,150 150,161 190,150')]
    with legs():
        X('leg', -4, 90, BKC, t=2); [(S(f'~{-60},{y+d} {-10},{y+8} {30},{y+d*2} {62},{y-2}', 7, 0.5, 0.7), I(f'~{-60},{y+d+2} {-10},{y+10} {30},{y+d*2+2} {62},{y}', 0.9, 'leather:4c6078')) for y, d in ((2, 0), (12, 2), (22, 1), (31, 3), (40, 0))]; P('~4,-4! 66,-4! 62,14! 34,24! 10,12!', D(K, 0.85), t=6, b=6); marble(10, 0, 60, 14, K, 10, 3, 8); E('~4,-2 10,12 34,23 62,13', 2.6, RI); E('~-66,48 -20,52 20,46 66,48', 2, 'leather:74582f'); X('leg', 54, 90, 'leather:2a2c30', t=3)
    def low(): [S(q, 6, 0.5, 0.5) for q in ('~-18,74 -8,90 -14,104', '~18,74 8,90 14,104')]; P2('~2,92! 6,86 14,84! 13,91 7,94!', 'black:0c0a0c', t=9, b=1); P2('~4,91! 7,87.5 12,86! 11,90 7,92!', AMB, t=10, b=0.8); I2('~2,89 7,83 16,81', 2, D(RI, 0.9)); P('0,93! 3,100! -3,100!', 'black:0c0a0c', t=9, b=1); [I(f'{x},102 {x},107', 1.2, D(RI, 0.9)) for x in (-8, -4, 0, 4, 8)]
    greaves('steel:344250', 'steel:1c4050', 'steel:4c545e', 'steel:88a4c0', 'steel:4c5c6e', FU, low)

with suit('plate501', 'knight'):   # Hellscream's Battlegear of Triumph (the Horde's Warrior): rusty hide and worn iron, a green stone on the brow, the Horde's mark on the belt
    K, RI, DK, FU, ST = 'copper:98421c', 'steel:80766a', 'steel:423e3e', 'leather:7c6240', 'steel:b0a48c'; SK, HD_, PA = 'blued:584e48', 'leather:5c4c40', 'steel:c4b898'; GR = 'glow:28b080'
    def stone(x, y, w, h, t=14): P(f'{x-w},{y}! {x-w*.5:.1f},{y-h}! {x+w*.5:.1f},{y-h}! {x+w},{y}! {x},{y+h*1.5:.1f}!', D(PA, 0.75), t=t, b=2); k = 0.76; P(f'{x-w*k:.1f},{y}! {x-w*.4:.1f},{y-h*k:.1f}! {x+w*.4:.1f},{y-h*k:.1f}! {x+w*k:.1f},{y}! {x},{y+h*1.18:.1f}!', GR, t=t + 2, b=3); I(f'{x-w*.42:.1f},{y} {x},{y-h*.4:.1f} {x+w*.42:.1f},{y} {x},{y+h*.7:.1f} {x-w*.42:.1f},{y}', 1.6, 'glow:0c6848'); P(f'{x},{y-h*.2:.1f}! {x+w*.26:.1f},{y}! {x},{y+h*.45:.1f}! {x-w*.26:.1f},{y}!', 'glow:90f8d0', t=t + 3, b=1)
    def brow(g_): stone(0, 95, 20, 16); [(O2(36, 102, 6.5, PA, set=D(RI, 0.5)), )]; g_(2.4, '~24,78 36,88 46,82'); [I2(q, 1.6, D(PA, 1.2)) for q in ('~20,64 22,80 6,112',)]
    warhelm(K, RI, DK, SK, 'x:a89c80', brow, edge_=D(RI, 0.9))
    cape(DOWN, lean=22)
    spiked(K, RI, DK, SK, ST, FU, 'x:d8ccbc')
    def mark(): stone(0, 52, 20, 11, 13); E2(2.4, PA, '~2,72 14,64 24,46', '~4,80 16,76'); O(0, 76, 3.6, ST)
    bossed(K, RI, DK, HD_, ST, GR, mark, FU)
    with sleeves(): X('arm', 24, 50, 'leather:54483e', t=4, b=4); [(S(f'~-73,{y} 0,{y+3} 73,{y-1}', 6, 0.5, 0.6), I(f'~-73,{y+2} 0,{y+5} 73,{y+1}', 1, 'leather:8c7c68')) for y in (29, 36, 43)]
    studs_bracer(K, RI, DK, ST, FU); handguard('copper:8c3414', 'leather:3c342e', 'steel:8c7c60')
    with belt(off=0.04):   # an iron plate in a dark one, the Horde's ring and spike on it in steel, fur beside it
        X('belt', 105, 136, HD_, t=4); [E(f'-200,{y} 200,{y}', 4, D(RI, 0.75)) for y in (106, 134)]; [O2(x, 121, 5.5, ST, set=D(RI, 0.45)) for x in (68, 96, 124, 152, 182)]; [furs((s * 30, 106), (s * 58, 108), 8, 26, FU, rows=2, seed=4) for s in (1, -1)]
        P('-40,102! 0,99! 40,102! 42,122! 0,142! -42,122!', DK, t=9, b=5); I('-39,103 0,100 39,103 41,121 0,140.5 -41,121 -39,103', 2.2, D(RI, 0.9)); P('-30,104! 0,102! 30,104! 31,119! 0,136! -31,119!', RI, t=11, b=4); P('-25,107! 0,105! 25,107! 26,118! 0,131! -26,118!', 'steel:3a3632', t=11.5, b=2)
        SV = 'steel:c8ccd4'; [E(f'~{s*4},109 {s*13},108.5 {s*17},114 {s*13},120.5 {s*4},122.5', 4, SV) for s in (1, -1)]; [P(f'~{s*13},110! {s*24},106! {s*17},115!', SV, t=14, b=2) for s in (1, -1)]; P('-4.5,113! 4.5,113! 3,121! 0,130! -3,121!', SV, t=15, b=2); O(0, 113.5, 5.6, SV, ry=3.8, set='steel:4c4c54', t=17)
    BR_ = 'cloth:4c2a18'
    with hp(BR_, None, 'cloth:44281a', band=HD_):
        P('~-24,124! 24,124! 18,150 8,170 0,176! -8,170 -18,150', 'cloth:8c5a20', t=5, b=5); [S(q, 7, 0.45, 0.5) for q in ('~-10,128 -6,150 0,170', '~10,128 7,150 2,168')]; [E(q, 4, D(RI, 0.9)) for q in two('~26,126 48,146 84,168', '~22,128 38,154 66,178')]
        P2('~50,122! 108,120! 124,140! 114,160! 84,160! 64,146!', D(RI, 0.72), t=8, b=7); P2('~66,128! 100,126! 112,140! 102,150! 80,148!', K, t=10, b=4); marble(68, 128, 108, 148, K, 12, 5, 8); marble(-108, 128, -68, 148, K, 12, 5, 8); [E(q, 3, RI) for q in two('~50,123 64,146 84,159 114,159 124,140', '~66,128 80,148 102,150 112,140 100,126 66,128')]; [O2(x, y, 3.2, ST) for x, y in ((74, 154), (96, 155), (118, 146))]
        P2('~128,124! 186,122! 192,146! 160,160! 130,152!', D(RI, 0.6), t=7, b=6); P2('~140,130! 178,128! 182,142! 158,150! 140,146!', K, t=9, b=4); [E(q, 2.6, RI) for q in two('~128,124 130,152 160,159 192,146')]
    with legs():
        X('leg', -4, 90, BR_, t=2); [S(q, 9, 0.45, 0.5) for q in ('~-30,10 -10,26 -14,50', '~20,16 10,34 16,54', '~-56,8 -50,40', '~50,26 46,50')]; P('~2,-4! 66,-4! 64,16! 36,26! 10,12!', D(RI, 0.62), t=7, b=6); scr(8, -2, 60, 20, RI, 10, 3); E('~2,-2 10,12 36,25 64,15', 3, RI); [O(x, y, 3, ST) for x, y in ((24, 10), (40, 14), (55, 8))]; E('~-66,2 -30,10 2,24', 4, D(RI, 0.8)); X('leg', 56, 90, 'leather:3a3028', t=3)
    def low(): [E(f'~{s*20},{y-8} {s*10},{y} 0,{y+4}', 2.6, D(RI, 0.72)) for s in (1, -1) for y in (92, 100)]; P('-10,78! 10,78! 8,88! 0,100! -8,88!', D(RI, 0.6), t=9, b=2); P('-7.5,80! 7.5,80! 6,88! 0,97! -6,88!', GR, t=11, b=3); I('-6,81 0,85 6,81', 1.2, 'glow:90f8d0'); I('0,85 0,95', 1, 'glow:0c6848')
    greaves('steel:544a44', 'leather:4c2618', 'steel:5c5248', 'steel:7c6c60', 'steel:443e3a', FU, low)

with suit('plate502', 'knight'):   # Liadrin's Battlegear of Triumph (the Horde's Paladin): old gold and Blood Elves' red, white stones, black spikes
    K, RI, DK, SK, ST = 'copper:8c2a10', 'gold:927844', 'steel:585444', 'blued:3c3e3c', 'gold:c4a860'; SL, W_, DR = 'cloth:3c4446', 'glow:dce4ec', 'copper:8c2408'; g2 = lambda w, *q, m=ST: E2(w, m, *q)
    def gemw(x, y, w, h, t=13, b=3): P(f'{x-w*.55:.1f},{y-h}! {x+w*.55:.1f},{y-h}! {x+w},{y-h*.4:.1f}! {x},{y+h}! {x-w},{y-h*.4:.1f}!', 'glow:a8b4c0', t=t, b=b); P(f'{x-w*.3:.1f},{y-h*.72:.1f}! {x+w*.3:.1f},{y-h*.72:.1f}! {x+w*.5:.1f},{y-h*.3:.1f}! {x},{y+h*.6:.1f}! {x-w*.5:.1f},{y-h*.3:.1f}!', 'glow:f8fcff', t=t + 1, b=2)
    def brow(g_): [g2(w, q) for w, q in ((3.4, '~0,112 14,96 20,78 14,58 24,44'), (3, '~0,122 26,106 34,82 26,62 38,48'), (2.6, '~52,112 50,96 42,86'))]; gemw(0, 96, 13, 20); g2(3, '~100,70 122,84 118,104 104,100 106,90', '~120,40 160,50 190,76'); P('~-30,118! 0,132 30,118! 20,136 0,142 -20,136', ST, t=15, b=4)
    warhelm(K, RI, 'steel:4c4c40', SK, 'x:d0b878', brow, mask='steel:56543f', edge_='gold:e0c470')
    halo('0,2.30,-0.16', 0.17, 'x:e8e0d4', slot='head', on='head', both=False, alpha=0.28); halo('0.10,2.46,-0.26', 0.11, 'x:e8e0d4', slot='head', on='head', both=False, alpha=0.16)
    cape(HORDE, lean=10)
    spiked(K, RI, DK, SK, ST, None, 'x:ece4d8', gilt=True)
    with chest():   # a long white stone in lines of pale gold drawn down to a bar, red breasts with a hook of gold under each, bands of red and gold below
        X('torso', -4, 126, D(RI, 0.72), t=2); scr(-196, 0, 196, 124, RI, 60, 4)
        for g in (lambda q: q, flip):
            P2(g('~34,28! 60,18! 84,24! 92,44! 86,66! 60,70! 44,60! 34,46!'), K, t=8, b=8); g2(3.4, g('~34,28 60,18 84,24 92,44'), m=RI); S2(g('~46,34 66,36 84,32'), 8, 0.4, 0.6); S2(g('~66,22 70,40 64,58'), 5, 0.5, 0.5); P2(g('~52,72! 46,58 56,46 72,48! 62,54 62,62 76,62 88,52! 86,70 70,78!'), RI, t=11, b=5); I2(g('~49,62 57,49 69,49'), 1.6, D(ST, 1.2))
            P2(g('~0,64! 24,62! 40,72 60,80 96,76! 96,84! 40,86 0,82!'), RI, t=8, b=6); [P2(g(q), m, t=t, b=5) for q, m, t in (('~0,84! 40,88 96,84! 96,98! 40,98 0,92!', K, 6), ('~0,92! 20,93 50,100 96,99! 96,108! 40,108 0,101!', RI, 8), ('~0,103! 40,109 96,108! 96,116! 40,118 0,112!', K, 6), ('~0,113! 40,118 96,116! 96,126! 0,126!', D(RI, 0.8), 7))]; g2(1.8, g('~0,93 20,94 50,101 96,100'), g('~0,114 40,119 96,117')); S2(g('~10,88 50,92 90,90'), 5, 0.45, 0.6)
            [g2(w, g(q)) for w, q in ((4, '~14,-4 20,14 20,34 9,58'), (3.6, '~28,-4 30,22 30,40 15,62'), (3.4, '~48,-4 38,24 38,44 24,66'))]; [S2(g(q), 5, 0.5, 0.3) for q in ('~22,0 25,30 13,60', '~38,0 34,30 21,64')]; P2(g('~0,60! 18,58! 28,64! 0,74!'), ST, t=11, b=5); g2(2, g('~86,-4 78,8 60,14'), g('~96,6 88,14'))
            q = 0 if g('0,0')[0] == '0' else 200; [(gemw(c, 26, 11, 32, 12)) for c in ({0} if q == 0 else {200, -200})]
        P('~-26,-6! 26,-6! 16,2 0,6! -16,2', 'black:1c1410', t=5, b=1); g2(3, '~26,-4 16,3 0,7')
    with sleeves(): X('arm', 24, 46, K, t=5, b=5); S('~-73,34 0,37 73,34', 7, 0.4, 0.5); [E(f'-73,{y} 73,{y}', 4, RI) for y in (25, 45)]
    with bracers(off=0.02, flare=[(50, 0.062), (60, 0.05), (74, 0.018), (92, 0.026), (106, 0.03), (111, 0.012)]):   # a gold vambrace belled at the elbow, cut away over red with three pale stones outside
        X('fore', 50, 111, SL, t=2); [S(f'~-73,{y} -40,{y+3} -8,{y}', 5, 0.5, 0.5) for y in (72, 80, 88)]; P('~-14,60! 87,60! 87,102! 60,106 36,108 6,106! -6,98 -14,84', K, t=5, b=5); P('~-20,58! 90,58! 90,68! 72,68 58,80! 50,70 38,66 24,70 14,82! 4,70 -20,72!', RI, t=8, b=5); g2 and [E(q, 2, ST) for q in ('~72,68 58,80 50,70 38,66 24,70 14,82 4,70',)]
        P('~-14,84! 4,78 12,92 20,104! 10,109! -10,104!', RI, t=9, b=6); P('~78,82! 68,80 62,94 54,104! 66,109! 87,104! 87,82!', RI, t=9, b=6); E('~-14,84 4,78 12,92 20,104', 2, ST); [S(q, 5, 0.45, 0.6) for q in ('~-8,88 0,96 2,104', '~76,88 68,96 68,104')]; P('~-60,92! -30,88! -28,102! -58,104!', K, t=6, b=4); E('~-60,92 -30,88 -28,102 -58,104 -60,92', 1.8, RI)
        [(O(x, y, 7, RI, ry=9, t=10), O(x, y, 5.6, D(RI, 1.35), ry=7.4, t=11), O(x, y, 3.8, 'glow:a8c4a8', ry=5.4, t=12), O(x - .4, y - .8, 2.4, 'glow:f0fce8', ry=3.6, t=12.5)) for x, y in ((37, 80), (24, 96), (50, 96))]
        P('-80,49! 80,49! 80,62! -80,62!', D(RI, 0.9), t=9, b=8); [E(f'-73,{y} 73,{y}', 2, m) for y, m in ((51, ST), (61, D(RI, 0.6)))]; [S(q, 4, 0.5, 0.6) for q in ('~10,52 16,58 24,61', '~-30,52 -24,60')]; scr(-70, 50, 70, 61, RI, 14, 5); X('fore', 105, 112, SL, t=5, b=3)
    handguard(DR, 'cloth:34302a', 'gold:907848')
    with belt(off=0.045):   # a slate sash in gold, a great belly plate: a tall pale stone on red between two wings of gold drawn down to a point
        X('belt', 106, 136, SL, t=4); [S(f'~-200,{y} 0,{y+2} 200,{y}', 5, 0.5, 0.5) for y in (115, 123, 129)]; X('belt', 104, 110, D(RI, 0.9), t=7, b=4); X('belt', 132, 137, D(RI, 0.7), t=7, b=4); g2(1.6, '~200,105 60,105')
        P('-50,102! 0,98.5! 50,102! 46,122! 26,138! 0,142! -26,138! -46,122!', RI, t=11, b=6); P('~-36,106! 0,103 36,106! 32,121 16,134 0,137! -16,134 -32,121', K, t=12, b=3); S('~-26,112 -20,122 -8,132', 5, 0.4, 0.4); [P(q, RI, t=14, b=4) for q in two('~30,107! 40,107! 38,122 22,136! 8,139! 20,130 30,119', '~11,120! 24,111! 20,124 8,133! 2,134! 8,126')]; g2(1.6, '~31,108 31,119 20,130 9,138', '~23,112 18,123 6,133', '~49,103 45,121 26,136')
        P('0,101.5! 8.5,117! 0,128! -8.5,117!', ST, t=16, b=3); P('0,104! 6,117! 0,125! -6,117!', 'glow:c4d0dc', t=17, b=2); P('0,105! 6,117! 0,125!', 'glow:ffffff', t=17.5, b=1); [I2(q, 1.2, D(RI, 0.4)) for q in ('~40,108 44,114 38,120',)]
    with hp(SL, None, D(SL, 0.9), band=D(RI, 0.75)):
        P('~-26,124! 26,124! 12,160 0,176! -12,160', D(SL, 0.7), t=3, b=4); [(P2(f'~{24-i*4},{124+i*11}! 60,{134+i*9} 104,{134+i*9}! 104,{140+i*9}! 58,{141+i*9} {20-i*4},{131+i*11}!', m, t=6, b=4)) for i, m in enumerate((RI, K, RI, K))]; g2(1.6, '~24,125 60,135 104,135', '~16,147 60,153 104,153')
        P2('~62,122! 124,118! 134,146! 104,166! 72,150!', D(RI, 0.85), t=8, b=6); [g2(1.8, q, m=D(RI, 0.45)) for q in ('72,130 84,126 94,134 90,146 78,146 72,130', '94,134 108,128 120,134 118,146 104,152 90,146')]; [(O2(x, y, 6.4, D(ST, 0.9), t=11), O2(x, y, 4.6, 'glow:98c0a8', t=12), O2(x - .6, y - .8, 2.6, 'glow:e8fff0', t=12.4)) for x, y in ((106, 140), (88, 156))]
        P2('~134,124! 188,122! 186,150! 150,164! 130,150!', K, t=6, b=6); g2(3, '~134,124 130,150 150,163 186,150', m=RI); S2('~144,132 160,142 180,136', 7, 0.4, 0.5)
    with legs():
        X('leg', -4, 90, SL, t=2); [S(q, 9, 0.4, 0.5) for q in ('~-24,34 -14,46', '~-30,50 -10,58', '~-50,30 -46,52')]; [(P(f'~-66,{y}! -20,{y+3}! -8,{y+8}! -8,{y+15}! -20,{y+10}! -66,{y+7}!', m, t=6, b=4)) for y, m in ((-4, RI), (3, K), (10, RI))]; P('~-72,17! -12,20! -10,34! -72,26!', K, t=5, b=5); E('~-72,27 -12,35', 3.4, RI); E('~-72,17 -12,21', 2, ST); P('~2,-4! 66,-4! 66,46! 50,60! 34,50! 14,20! 4,14!', K, t=6, b=6); S('~20,8 40,16 60,10', 9, 0.45, 0.5); S('~34,28 50,40 60,34', 8, 0.4, 0.5)
        P('~22,-4! 60,-4! 56,8 40,14 26,8!', D(RI, 0.85), t=8, b=6); E('~26,8 40,14 56,8', 1.6, ST); P('~-12,14! 4,10 20,12! 26,20 20,28! 18,21 10,19 10,30 8,46 0,58! 0,36 -4,24!', RI, t=9, b=5); I('~-10,16 4,13 18,15', 1.6, D(ST, 1.2)); I('~6,24 6,42 1,54', 1.6, D(ST, 1.1)); E('~14,30 34,52 50,62 66,48', 5, RI); X('leg', 70, 90, D(SL, 0.7), t=3); E('-66,70 66,70', 1.6, 'leather:6c5434')
    def low(): P('~-19,66! 19,66! 22,92! 16,110! -16,110! -22,92!', DR, t=6, b=5); P('~-15,70! 15,70! 10,90! 9,102! 0,108! -9,102! -10,90!', RI, t=9, b=4); g2(1.8, '~15,71 10,90 9,102 0,107'); P('-6.5,80! 6.5,80! 6,98! 0,104! -6,98!', 'glow:a8b4b8', t=12, b=2); P('-3.5,82! 3.5,82! 3,95! 0,100! -3,95!', 'glow:fcffff', t=13, b=1); g2(3, '~38,60 26,82 24,104 0,114')
    greaves('gold:887448', 'leather:3c2c24', 'steel:504a40', 'gold:c0b080', 'leather:44362a', None, low, holes=False)

# ── The Shaman's ────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('cloth500', 'mage'):   # Thrall's Regalia of Triumph (the Horde's Shaman): violet and mauve steel, black stone with fire in its cracks, blue mist over the shoulders
    V, LI, RI, RK, FI = 'cloth:3c3488', 'steel:9484a8', 'steel:94887a', 'stone:3a3942', 'glow:ff4c10'; AMB, OR, DM, WD, BL_ = 'glow:d85c10', 'glow:f89020', 'cloth:4c2c34', 'wood:644226', 'cloth:4450b8'; PA = 'steel:b0a8b0'; TH = BL('x:e07830')
    t_ = lambda *r: tilt(fit(r), 12, 5); up = lambda *k: tilt(fit([' '.join(k)]), 12, 5)[0]; g2 = lambda w, *q, m=RI: E2(w, m, *q)
    with helm(off=0.035, bulge=lambda x, y: CAP(0.03, 10)(x, y) + 0.02 * np.exp(-((y - 112) / 14) ** 2 - (x / 90) ** 2) + 0.02 * np.clip((y - 180) / 50, 0, 1) * (np.abs(x) < 130)):   # a violet cap, a steel brow drawn to an amber stone, cheeks of violet whose steel edges are cut like lightning, the nose and mouth bare
        X('head', -4, 118, V, t=3, b=4); marble(-290, 0, 290, 112, V, 80, 4, 16); [S2(q, 12, 0.45, 0.5) for q in ('~40,20 90,50 140,60', '~160,20 210,60 280,70')]
        P2('~304,96! 100,100! 78,150! 68,186! 62,226! 40,256! 34,276! 74,268! 130,226! 190,206! 304,200!', V, t=4, b=5); marble(80, 130, 280, 200, V, 26, 5, 14); marble(-280, 130, -80, 200, V, 26, 6, 14); S2('~110,140 100,180 84,230', 9, 0.45, 0.5)
        P2('~36,274! 74,264! 130,222! 190,202! 304,196! 304,212! 192,218! 136,240! 80,280! 36,286!', RI, t=9, b=6); g2(2.4, '~36,276 74,266 130,224 190,204 304,198', m=PA)   # (the rim, up to the nape)
        P2('~50,142! 74,138! 86,150! 72,164! 80,178! 66,196! 74,214! 60,236! 40,284! 28,280! 26,244! 40,232! 44,208! 34,196! 46,182! 44,164! 58,156!', PA, t=11, b=5); I2('78,150 64,164 72,178 58,196 66,214 52,236 38,276', 2.4, 'steel:f0ecec'); scr(26, 150, 80, 270, PA, 12, 5)
        P2('~0,40! 12,46! 14,70! 30,84! 70,106! 118,100! 150,84! 158,98! 124,122! 72,134! 40,126! 18,146! 0,160!', RI, t=11, b=6); g2(2.4, '~12,48 15,70 31,85 70,107 118,101 150,86', m=PA); I2('~4,154 18,142 40,122 72,129 122,118', 2, D(RI, 0.4))
        P('0,82! 22,112! 0,146! -22,112!', PA, t=14, b=4); P('0,90! 16,112! 0,136! -16,112!', AMB, t=16, b=4); P('0,90! 16,112! 0,112! -16,112!', OR, t=16.5, b=2); P2('~304,120! 210,116! 170,124! 200,150! 304,160!', D(V, 0.75), t=5, b=5); g2(3, '~304,120 210,116 170,124 200,150 304,160')
    SL_ = BL('x:a49c94'); H4 = dict(sides=5, rings=4, **HEA)
    for q, r in (('0,2.00,0.44 0,2.08,0.50 0,2.24,0.55', 0.085), ('0,2.20,0.10 0,2.32,0.08 0,2.52,0.02', 0.10), ('0,2.16,-0.18 0,2.26,-0.23 0,2.38,-0.32', 0.075)): horn(q, [r, r * .8, 0.002], SL_, both=False, **H4)
    for q, r, m in (('0.19,1.86,0.45 0.21,1.90,0.50 0.23,2.05,0.54', 0.055, SL_), ('0.30,2.10,0.02 0.35,2.16,0.01 0.44,2.30,-0.04', 0.06, SL_), ('0.40,1.90,-0.10 0.47,1.95,-0.13 0.60,2.08,-0.22', 0.075, BL('x:e07830'))): horn(q, [r, r * .8, 0.002], m, **H4)
    HR = [(0.36, 1.86, -0.12), (0.52, 1.82, 0.02), (0.60, 1.68, 0.24), (0.56, 1.58, 0.46), (0.52, 1.60, 0.62), (0.60, 1.74, 0.76)]   # (a horn of burning stone round each side of the face, its tip turned up and out)
    HQ = np.array(HR); tt = np.linspace(0, 1, 9); ax = np.stack([np.interp(tt, np.linspace(0, 1, 6), HQ[:, i]) for i in range(3)], 1); rad = np.interp(tt, [0, 0.2, 0.45, 0.7, 0.86, 1], [0.10, 0.155, 0.155, 0.115, 0.07, 0.006]); dr = np.gradient(ax, axis=0); dr /= np.linalg.norm(dr, axis=1)[:, None]; e1 = np.cross(dr, [0, 1.0, 0]); e1 /= np.linalg.norm(e1, axis=1)[:, None]; e2 = np.cross(dr, e1)
    with form(*[' '.join(','.join(f'{v:.3f}' for v in ax[i] + rad[i] * (math.cos(u) * e1[i] + math.sin(u) * e2[i])) for u in np.linspace(0, 2 * math.pi, 9)) for i in range(9)], slot='head', on='head', thick=0.02, rise=0.7, step=(10, 8)):
        P('-50,-3! 50,-3! 50,84! -50,84!', 'glow:c02808', t=1, b=1); crags(-50, 50, -3, 84, 4, 5, RK, 5, 0.9, FI, lambda x, y: 0.7 if (int(abs(x) * 3 + y * 7) % 5 < 2) else 0.0)
    # The shoulders, from the neck out: a wedge of worn steel with a great pale tusk and three amber thorns along it, a trough of fire, a boulder with fire in its cracks; notched steel over violet cloth before and behind, a skirt of wood under it
    with form(*t_(half(0.90, 1.03, 0.36, 0.26), half(0.96, 0.96, 0.40, 0.26), half(0.95, 0.87, 0.39, 0.26)), thick=0.05, step=(6, 11)):
        P('-50,4! -20,-2! 20,-2! 50,4! 50,66! 42,60! 34,74! 24,64! 14,80! 0,70! -12,80! -24,64! -34,74! -42,60! -50,66!', WD, t=5, b=6); [S(f'~{x},4 {x+g_},34 {x},66', 4, 0.5, 0.5) for x, g_ in ((-44, 1), (-37, -1), (-28, 1), (-18, 0), (-8, 1), (3, -1), (12, 1), (22, 0), (31, 1), (40, -1))]; E('-50,6 -20,0 20,0 50,6', 3, D(WD, 0.6)); [(O(x, 18, 2.4, 'black:140e0a', ry=5), E(f'~{x-2.6},20 {x},8 {x+2.6},20', 1.2, RI)) for x in (-41, -30, -16, 0, 16, 30, 41)]; scr(-48, 4, 48, 66, WD, 24, 5)
    with form(*t_(half(0.82, 1.24, 0.38, 0.22), half(0.86, 1.12, 0.425, 0.22), half(0.86, 0.99, 0.425, 0.22)), thick=0.04, rise=0.9, step=(6, 9)):   # (the brackets)
        P('-50,0! 50,0! 50,80! -50,80!', 'cloth:3a2c8c', t=2, b=3); [S(f'{x},2 {x+1},78', 3, 0.55, 0.6) for x in range(-49, 50, 4)]
        [(P(f'{s*50},{y}! {s*50},{y+27}! {s*18},{y+27}! {s*18},{y-1}! {s*24},{y-1}! {s*25},{y+15}! {s*44},{y+15}! {s*45},{y}!', RI, t=10, b=6), I(f'{s*49.4},{y+1} {s*49.4},{y+26} {s*18.6},{y+26}', 2, PA), scr(min(s*20, s*48), y + 16, max(s*20, s*48), y + 26, RI, 8, y + 3)) for s in (1, -1) for y in (12, 50)]
        [P(f'{s*36},{y}! {s*41},{y}! {s*39},{y+9}! {s*35},{y+7}!', RI, t=10, b=3) for s in (1, -1) for y in (16, 53)]
    g = np.random.default_rng(11); lump = lambda r_, k=0.022: ' '.join(','.join(f'{float(v)+g.uniform(-k,k):.3f}' for v in q.split(',')) for q in r_.split())
    with form(*[lump(r_) for r_ in t_(ar(0.54, 1.44, 1.24, 0.30, 0.02, n=11, sq=0.6), ar(0.61, 1.62, 1.22, 0.385, 0.03, n=11, sq=0.6), ar(0.74, 1.66, 1.18, 0.42, 0.03, n=11, sq=0.55), ar(0.90, 1.54, 1.08, 0.40, 0.02, n=11, sq=0.55), ar(1.00, 1.34, 1.06, 0.32, 0.0, n=11, sq=0.6), ar(0.99, 1.12, 1.00, 0.24, 0.0, n=11, sq=0.7))], thick=0.04, rise=1.0, step=(5, 6)):   # (the boulder)
        P('-50,-3! 50,-3! 50,84! -50,84!', 'black:141216', t=1, b=1); crags(-50, 50, -3, 84, 6, 4, RK, 14, 0.42, FI, lambda x, y: max(0, 1.9 - y / 24 + 0.9 * math.sin(x * 0.4 + y * 0.2)) if y < 56 else 0)
    with form(*t_(ar(0.25, 1.50, 1.14, 0.29, 0.02, sq=0.7), ar(0.36, 1.50, 1.10, 0.36, 0.02, sq=0.7), ar(0.60, 1.50, 1.18, 0.37, 0.02, sq=0.7)), thick=0.03, step=(8, 9)):   # (the fire between)
        P('-50,0! 50,0! 50,80! -50,80!', 'glow:c83004', t=2, b=1); [I(f'~{x},{0} {x+2},{30} {x-1},{56} {x+1},80', [3, 6, 2, 0.6], 'glow:e86c0c') for x in range(-46, 50, 11)]; [I(f'~{x},{y} {x+2},{y+16} {x},{y+30}', [0.6, 2.4, 0.4], 'glow:ffc040') for i, x in enumerate(range(-46, 50, 8)) for y in ((8 + i * 13 % 30),)]; crags(-50, 50, 58, 84, 7, 1, RK, 3, 2.2, 'glow:c83004', lambda x, y: 0.6)
    with form(*t_(ar(0.15, 1.30, 1.04, 0.24, 0.04, n=7, sq=0.9), ar(0.20, 1.62, 1.08, 0.32, 0.05, n=7, sq=0.9), ar(0.33, 1.66, 1.06, 0.385, 0.05, n=7, sq=0.9), ar(0.38, 1.44, 1.08, 0.385, 0.04, n=7, sq=0.85)), thick=0.05, rise=0.9, hard=True, step=(6, 8)):   # (the steel wedge by the neck)
        P('-50,0! 50,0! 50,80! -50,80!', D(RI, 0.72), t=5, b=6); marble(-49, 2, 49, 78, D(RI, 0.75), 46, 8, 7); [E(f'{x},0 {x*0.96:.1f},80', 2.6, D(RI, 0.45)) for x in (-34, -17, 17, 34)]; [E(f'-50,{y} 50,{y}', 3, m) for y, m in ((30, PA), (55, PA), (78, D(RI, 1.2)))]; [(P(f'{x},58! {x+3.4},66! {x},77! {x-3.4},66!', AMB, t=11, b=2), I(f'{x-3.4},66 {x},58 {x+3.4},66 {x},77 {x-3.4},66', 1, D(RI, 0.4))) for x in (-25, -8, 8, 25)]
    for z in (1, -1):
        with form(*t_(*[' '.join(f'{o},{h},{z*(d-0.05*abs(u)):.3f}' for u, o in ((-1, 0.15), (-0.6, 0.20), (0, 0.33), (0.6, 0.50), (1, 0.56))) for h, d in ((1.29, 0.40), (1.25, 0.425), (1.18, 0.43), (1.13, 0.40))]), thick=0.05, rise=0.8, step=(12, 14)): P('-50,4! -20,0! 30,12! 50,0! 50,64! 26,80! -30,76! -50,60!', RI, t=7, b=8); E('-48,6 -20,2 30,14 48,3', 4, PA); scr(-46, 8, 46, 70, RI, 16, 6); S('~-30,40 0,46 34,42', 8, 0.45, 0.5); [E(f'{x},4 {x-2},72', 2.4, D(RI, 0.45)) for x in (-16, 16)]
    SP(up('0.28,1.58,0.07', '0.31,1.70,0.07'), [0.125, 0.105], BL('x:7c7468'), sides=6, rings=2); SP(up('0.30,1.66,0.07', '0.33,1.80,0.075', '0.33,1.95,0.05', '0.26,2.14,-0.01'), [0.085, 0.09, 0.064, 0.002], BL('x:aca498'), sides=6, rings=7)   # (the great tusk)
    for a, b, c, r, m in (('0.36,1.44,0.30', '0.40,1.52,0.34', '0.47,1.66,0.40', 0.075, TH), ('0.32,1.56,-0.12', '0.35,1.66,-0.15', '0.38,1.86,-0.22', 0.08, TH), ('0.32,1.42,-0.27', '0.35,1.51,-0.32', '0.40,1.68,-0.42', 0.075, TH), ('0.72,1.60,0.18', '0.74,1.68,0.20', '0.78,1.80,0.23', 0.05, BL('x:b0bcc4'))): SP(up(a, b, c), [r, r * 0.8, 0.002], m, sides=5, rings=4)
    for a, r, m, al in (('0.72,1.58,0.0', 0.50, '1070d0', 0.75), ('0.88,1.52,-0.08', 0.40, '0c64c0', 0.6), ('0.60,1.92,0.02', 0.36, '1880e0', 0.4), ('0.84,1.86,0.06', 0.36, '0c60c0', 0.4), ('0.33,1.90,0.05', 0.26, '2890e8', 0.4), ('0.70,1.52,0.26', 0.28, '1478d8', 0.5), ('0.40,1.50,0.22', 0.14, 'ff7010', 0.4), ('0.40,1.50,-0.22', 0.14, 'ff7010', 0.4)): halo(up(a).strip(), r, 'x:' + m, alpha=al)
    for a, h, w, l in (('0.66,1.62,0.02', 0.30, 0.34, '0.04,0,-0.05'), ('0.84,1.56,-0.08', 0.30, 0.20, '0.08,0,-0.02'), ('0.76,1.58,0.14', 0.26, 0.18, '0.02,0,0.06')): flame(up(a).strip(), h, w, 'x:28a4f8', alpha=0.10, lean=l)
    cape(DOWN, lean=22)
    with chest():   # mauve plates over dark rings, two pale straps crossed with panes of blue and amber clasps, a stone of fire where they meet
        X('torso', -4, 126, 'steel:74586c', t=2); scr(-196, 0, 196, 124, LI, 50, 4); X('torso', 96, 126, 'black:2c2630', t=2, pat=('mail', 5))
        for h in (lambda q: q, flip):
            P2(h('~40,10! 70,-4! 96,-4! 100,30! 94,64! 66,70! 46,56!'), 'steel:80607c', t=5, b=8); [S2(h(q), 9, 0.45, 0.55) for q in ('~56,16 76,30 72,56', '~82,6 90,34 84,60')]; g2(2.4, h('~96,20 80,40 88,62'), m=LI)
            P2(h('~0,74! 30,70 64,74! 96,68! 96,84! 60,92 24,90 0,96!'), LI, t=7, b=6); P2(h('~20,78! 60,80! 92,75! 90,81! 58,86! 24,85!'), BL_, t=8, b=3); g2(2, h('~0,76 30,72 64,76 96,70'), m=PA); P2(h('~0,96! 24,92! 40,98! 70,96 96,92! 96,106! 60,110 24,108 0,114!'), D(LI, 0.72), t=6, b=6); g2(1.8, h('~0,98 24,94 40,100 96,94'), m=LI)
            P2(h('~46,-6! 78,-6! 60,20 34,44 12,66! 0,70! 0,50! 20,34! 36,14'), PA, t=9, b=6); P2(h('~58,-4! 70,-4! 56,18 42,31! 34,24! 50,8'), BL_, t=11, b=3); P2(h('~28,30! 37,36! 24,48! 15,41!'), BL_, t=11, b=3); [P2(h(q), AMB, t=12, b=2) for q in ('~38,20! 47,27! 43,32! 34,25!', '~24,36! 32,42! 28,46! 20,40!')]; [E(x, 2, LI) for x in two(h('~46,-4 36,14 20,34 0,49'), h('~77,-4 60,20 34,44 12,65'))]; O2(*[float(v) for v in h('54,30').split(',')], 3.2, PA, set=D(LI, 0.5))
        for c in (0, 200, -200): P(f'{c},38! {c+20},56! {c},76! {c-20},56!', RI, t=13, b=4); P(f'{c},44! {c+14},57! {c+10},64! {c},60! {c-10},64! {c-14},57!', AMB, t=15, b=3); P(f'{c},46! {c+8},54! {c},55! {c-8},54!', OR, t=16, b=1); I(f'{c-19},56 {c},39 {c+19},56', 1.8, PA)
        P('~-44,-6! 44,-6! 26,14 0,32! -26,14', 'black:241c28', t=5, b=2, pat=('mail', 5)); g2(3, '~44,-4 26,15 0,33', m='steel:7c6478')
    with sleeves(): X('arm', -4, 54, 'steel:80607c', t=2); [S(f'~-73,{y} 0,{y+4} 73,{y}', 7, 0.45, 0.5) for y in (10, 20)]; P('~-73,26! -4,26! -8,46! -73,48!', 'cloth:4c3c94', t=4, b=4, pat=('scales', 8)); P('~0,24! 40,20 76,24! 76,44! 40,50 0,44!', D(LI, 0.8), t=5, b=6); [E(q, 2.6, LI) for q in ('~-73,26 -4,26 40,21 73,26', '~-73,48 -8,46 40,50 73,46')]; S('~10,30 40,34 66,30', 7, 0.45, 0.5)
    def rocky(x0, x1, y0, y1, nx, ny, s, lit=None): crags(x0, x1, y0, y1, nx, ny, RK, s, 0.5, FI if lit else None, lit)
    with bracers(off=0.022, flare=[(48, 0.034), (58, 0.03), (74, 0.01), (92, 0.018), (104, 0.044), (112, 0.05)]):   # mauve steel within, black stone without, reddened at the elbow, a keen rim over the wrist
        X('fore', 48, 113, 'steel:6c485c', t=3); [S(q, 8, 0.5, 0.6) for q in ('~-66,60 -40,76 -56,98', '~-34,58 -18,78 -28,100')]; P('~-66,66! -30,62! -8,70! -14,90! -44,96!', BL_, t=4, b=4); [E(q, 2.6, LI) for q in ('~-66,66 -30,62 -8,70 -14,90 -44,96', '~-73,80 -50,84 -30,78')]
        P('~-4,46! 80,46! 80,104! 8,104!', 'black:141216', t=2, b=1); rocky(-2, 80, 47, 104, 6, 5, 8, lambda x, y: max(0, 0.45 - (y - 50) / 40)); P('-80,100! 6,100! 37,96! 70,100! 80,100! 80,113! -80,113!', D(LI, 0.8), t=9, b=7); E('-73,101 6,101 37,97 70,101', 2, PA); E('-73,112 73,112', 1.8, D(LI, 0.55)); P('-80,48! 0,48! -4,56! -80,58!', LI, t=8, b=5)
    with gl(DM, None, None, 'black:180c10', [(98, 0.012), (112, 0.006), (170, 0)], y=100): [S(q, 7, 0.45, 0.5) for q in ('~-60,110 -40,122', '~-20,112 -10,130')]; P('~6,100! 72,100! 74,122 66,138! 54,132! 42,146! 30,134! 18,144! 4,124', 'black:141216', t=3, b=1); crags(8, 72, 101, 134, 5, 3, RK, 6, 0.5); [P(f'~{x-6},130! {x+6},130! {x+4},{h}! {x-3},{h-3}!', RK, t=6, b=4) for x, h in ((14, 142), (37, 148), (60, 141))]
    with belt(off=0.04):   # two bands of blue and mauve over a row of studs, a horned ring with a dark stone
        X('belt', 106, 135, D(LI, 0.62), t=4); X('belt', 105, 112, BL_, t=7, b=4); X('belt', 128, 134, BL_, t=7, b=4); [E(f'-200,{y} 200,{y}', 2, LI) for y in (105.5, 112.5, 127.5, 134.5)]; [O2(x, 120, 4.2, PA, set=D(LI, 0.4)) for x in range(40, 200, 20)]
        P2('~6,137! 22,133 30,119 24,107! 40,100! 38,116 34,132 18,142 0,142!', PA, t=13, b=5); I2('~10,139 26,133 33,118 32,106', 1.6, 'steel:f4f0f4'); O(0, 120, 20, D(RI, 0.6), ry=15, t=10); O(0, 120, 16, RI, ry=12, t=11); O(0, 120, 12, 'black:1c1820', ry=9, t=12); P('0,113! 7,120! 0,127! -7,120!', AMB, t=14, b=2); [I(f'~{-13},{114} 0,{109} 13,{114}', 1.4, PA)]
    TR = 'cloth:544a50'
    with hp(TR, None, 'cloth:4c4048', band=D(LI, 0.7)):
        P2('~40,122! 104,120! 112,148! 92,166! 74,150! 46,140!', 'cloth:4c50b0', t=5, b=4, pat=('scales', 9)); P2('~128,122! 190,122! 188,142! 150,156! 126,148!', 'cloth:4c50a0', t=5, b=4, pat=('scales', 9)); [E(q, 6, LI) for q in two('~34,122 44,141 74,151 92,167 112,150', '~124,122 126,148 150,156 188,142')]; [I(q, 1.4, PA) for q in two('~34,121 44,139 74,149 92,165')]
        P('~-28,122! 28,122! 20,146 8,166 0,178! -8,166 -20,146', 'cloth:6c4c5c', t=6, b=5); [E(q, 3.6, 'steel:b4a4a8') for q in two('~28,123 20,146 8,166 1,177')]; S('~-6,130 0,150 0,170', 7, 0.4, 0.5); [S2(q, 8, 0.5, 0.5) for q in ('~34,146 50,160 80,178', '~22,152 40,168 60,178')]; g2(2.4, '~32,146 50,158 70,176', m='steel:7c6c78')
    with legs(): X('leg', -4, 90, 'leather:4c403e', t=2, pat=('scales', 7)); marble(-60, 20, 60, 80, 'leather:6c5c54', 40, 3, 5); P('~-72,-4! 72,-4! 72,16! 40,24! 10,14! -20,30! -72,20!', TR, t=5, b=6); [E(q, 2.6, 'steel:7c6c78') for q in ('~-72,20 -20,29 10,14 40,23 72,15', '~-60,2 -20,12 10,2')]; [S(q, 8, 0.45, 0.5) for q in ('~-50,8 -20,18 4,10', '~20,2 40,12 60,4')]; P('~14,16! 34,24! 38,60 30,80! 20,78! 22,50', 'leather:7c6a5c', t=5, b=5); S('~22,26 28,50 24,74', 6, 0.5, 0.6)
    with boots(off=0.018, flare=[(30, 0.05), (44, 0.042), (58, 0.022), (76, 0.014), (98, 0.014), (104, 0.004), (150, 0)]):   # a mauve peak at the knee with a stone of fire in it, violet bound in steel, stone down the outside and over the foot
        X('boot', 44, 156, 'cloth:3c2c74', t=2); marble(-64, 60, 64, 96, 'cloth:3c2c74', 24, 4, 8); X('boot', 44, 60, 'steel:5c5460', t=6, b=5); [E(f'-66,{y} 66,{y}', 2, LI) for y in (45, 60)]; [E(q, 3, LI) for q in ('~-66,80 -30,80 -14,72', '~66,80 30,80 14,72', '~-66,97 0,92 66,97')]; E('~-66,102 0,97 66,102', 2, 'cloth:7c1c24')
        P('~24,46! 56,44! 60,66! 52,90! 40,96! 30,76! 22,64!', 'black:141216', t=3, b=1); crags(26, 57, 47, 90, 3, 4, RK, 4, 0.5); P('~-56,108! 0,100 56,108! 72,120! 72,156! -72,156! -72,120!', 'leather:5c3038', t=4, b=4); P('~-40,104! 0,98! 40,104! 48,118! 34,136! 20,126! 0,134! -18,126! -30,140! -46,120!', 'black:141216', t=4, b=1); crags(-36, 38, 101, 128, 5, 3, RK, 9, 0.5); [S(q, 7, 0.45, 0.5) for q in ('~-40,146 0,140 40,146',)]; X('boot', 150, 156, 'leather:34181c', t=5, b=2)
        moved(lambda: (P('~0,28! 14,38 30,43! 30,56 20,68 0,80! -20,68 -30,56 -30,43! -14,38', 'steel:786c84', t=12, b=6), P('~0,28! 14,38 30,43! 29,50! 14,46 0,38! -14,46 -29,50! -30,43! -14,38', LI, t=14, b=4), I('~-29,44 -14,39 0,30 14,39 29,44', 1.4, PA), P('0,41! 13,54! 0,72! -13,54!', 'black:1c1620', t=13, b=2), P('0,44! 10,54! 0,68! -10,54!', AMB, t=16, b=4), P('0,44! 10,54! 0,56! -10,54!', OR, t=16.5, b=1), [E(q, 2.4, LI) for q in two('~24,56 14,70 4,80')]), KNEE)
