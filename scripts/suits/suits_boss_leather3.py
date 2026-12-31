# The bosses' own leather, sheets 112 to 117.
from bosshide import *
from suits_set_warrior import scr, flat, fp, dish, BL
from suits_set_paladin import tilt
from suits_set_druid_c import bw, fur, moss, grain, spiral, rope, feather, vn2, HE
TI = 14
def sq_(u):
    """How high a thing stands on our squat figure for where it stands on WoW's tall one (both as heights on ours): a short arm, a big head."""
    return 1.28 + (u - 1.28) * (0.86 if u > 1.28 else 0.66)
def put(rows, a=TI):
    """Rows or a path on a shoulder as seen on the hanging arm, brought to our figure's proportions and leant in."""
    return tilt([' '.join((lambda x, y, z: f'{x},{sq_(float(y)):.3f},{z}')(*w.split(',')) for w in r.split()) for r in rows], a)
SH_ = dict(slot='shoulders', on='pad')
def sf(*rows, a=TI, **k): return form(*put(rows, a), **k)            # a form, a horn, a ball, a hoop and a glow on a shoulder
def sh(path, r, m, a=TI, **k): horn(put([path], a)[0], r, m, **{**SH_, 'sides': 7, **k})
def ball(at, r, m, up=1.0, sides=10, a=TI, **k):
    x, y, z = map(float, at.split(',')); y = sq_(y); horn(tilt([f'{x},{y-r*up},{z} {x},{y},{z} {x},{y+r*up},{z}'], a)[0], [r * v for v in (0.02, 0.66, 0.866, 0.968, 1, 0.968, 0.866, 0.66, 0.02)], m, sides=sides, rings=9, **{**SH_, **k})
def hoop(o, u, z, r, w, m, n=12, a0=0, a1=360, y=0.0, **k):
    """A ring (or a part of one) hanging flat to the front; y: how much further in front its outer side is."""
    q = ' '.join(f'{o+r*math.sin(b):.3f},{sq_(u)+r*math.cos(b):.3f},{z+y*math.sin(b):.3f}' for b in np.radians(np.linspace(a0, a1, n + 1))); horn(tilt([q], TI)[0], w if isinstance(w, list) else [w, w], m, **{**SH_, 'sides': 5, 'rings': n + 1, **k})
def shine(at, r, m, al=0.8, **k): halo(put([at])[0], r, m, alpha=al, **k)
def pet(a, b, w, out, m, e=None, prof=(0.5, 1.0, 0.8, 0.04), bend=0.03, thick=0.03, paint=None, veins=True, slot='shoulders', on='pad', step=(25, 11), **k):
    """A leaf, feather or fin from a to b, w its half width, `out` the way its face looks."""
    if on == 'pad': a, b = put([a, b])
    a, b, n = [np.array([float(v) for v in q.split(',')]) for q in (a, b, out)]; d = b - a; n = n - d * (n @ d) / (d @ d); n = n / np.linalg.norm(n); s = np.cross(n, d / np.linalg.norm(d)); R = []
    for i, p in enumerate(prof): t = i / (len(prof) - 1); c = a + d * t + n * bend * math.sin(math.pi * t); R.append(' '.join(','.join(f'{v:.3f}' for v in c + s * w * p * u + n * w * 0.35 * p * (1 - abs(u))) for u in (-1, 0, 1)))
    with form(*R, thick=thick, step=step, slot=slot, on=on, **k):
        full(m, 5, 6); Z('~-46,2 -4,2 -4,78 -46,78', 1.25, 5)
        if veins: S('0,2 0,78', 7, 0.45, 0.5); [I2(f'~2,{y+9} 20,{y+2} 46,{y-7}', 1.1, D(m, 0.55)) for y in range(10, 76, 11)]; [I2(f'~2,{y+11} 20,{y+4} 46,{y-5}', 0.8, D(m, 1.5)) for y in range(10, 76, 11)]
        if e: I2('~46,0 46,80', 7, D(e, 0.4)); I2('~47,0 47,80', 5, e)
        if paint: paint()
def rb(q, w, m, hi=1.4):
    """A raised rim along a path on a shoulder's plate: its dark foot, its body, a light along it."""
    I(q, w + 2.6, D(m, 0.34)); I(q, w, m); I(q, w * 0.28, D(m, hi))
def full(m, t=5, b=5, **k): P('-50,0 50,0 50,80 -50,80', m, t=t, b=b, **k)
def lit_(q, h, w, m, lean='0,0,0', **k):
    """A tongue of fire on a shoulder, leant in with it."""
    flame(put([q])[0], h, w, m, lean=lean, **k)
def sk(rows, m, paint=None, **k):
    with sf(*rows, **{'thick': 0.03, **k}): full(m); paint and paint()
def grotto():
    """Malfurion's own hood: hide seamed down the back, a gold peak on the brow, copper round the face, a hawk's mask with its eyes alight; the mouth bare."""
    OG, DO, CU, PA = 'leather:56542a', 'leather:2c2c12', 'copper:985834', 'gold:c0a068'
    with helm(off=0.035, bulge=lambda x, y: 0.05 * np.exp(-(x / 17) ** 2 - ((y - 166) / 22) ** 2) + CAP(0.03, 14)(x, y) + 0.02 * np.clip((y - 200) / 60, 0, 1), thick=0.02):
        X('head', -4, 104, OG, t=3, b=2); P2('~70,96! 304,90! 304,268! 0,268! 0,238! 46,222 72,186 78,140!', OG, t=3, b=3); [S2(q, 11, 0.4, 0.35) for q in ('~96,130 100,180 80,230', '~150,210 210,220 300,214', '~150,236 220,244 300,238', '~130,40 180,60 250,50')]; scr(-290, 10, 290, 230, OG, 90, 4, 12); Z2('~180,60 270,60 270,150 190,150', 1.25, 14)
        ln('304,-4 304,262', 3.4, DO); I2('300,-4 300,262', 1, D(OG, 1.5)); [(I2(q, 2.2, DO), I2(q, 0.8, D(OG, 1.5))) for q in ('~8,0 40,30 62,60 100,76', '~44,34 90,30 130,50 116,90', '~92,120 106,150 98,196 70,236')]; vn2('~126,150 146,164 156,140 142,104 124,80 142,46 190,34 226,50 214,70 196,64', w=7, m='copper:987040')
        P2('~0,120! 40,100 80,88! 90,120! 90,152 82,192 54,226 0,250! 0,236! 44,216 68,186 74,140 66,114! 34,112 0,134!', CU, t=8, b=4); I2('~0,122 40,102 80,92 87,122 86,152 78,191 52,222 0,246', 1.6, D(CU, 1.7))
        P2('~0,44! 14,66 34,88! 58,92 74,86! 60,108 34,108! 0,128!', PA, t=11, b=6); I2('~0,48 13,70 33,92 56,96', 1.6, D(PA, 1.6)); ln('0,52 0,124', 2, D(PA, 0.45)); scr(-40, 60, 40, 110, PA, 10, 2)
        P2('~0,118! 34,110 66,114! 72,136 66,160! 40,170 20,176! 14,196 0,212!', D(CU, 0.8), t=7, b=5); P2('~4,130! 20,132 44,124 62,118! 60,128 40,136 14,142!', D(CU, 1.15), t=11, b=4); P2('~16,143! 34,137 56,132! 54,146 38,154 22,152!', 'black:180a18', t=9, b=1); P2('~23,146.5! 36,142.5 49,139.5! 45,145.5 37,148!', 'glow:e0b0ff', t=11, b=1); I2('26,146 45,142', 1.6, 'glow:ffffff'); I2('~18,153 38,157 58,146', 3, 'glow:8c30e0'); [I2(q, 1.6, D(CU, 0.45)) for q in ('~62,150 44,164 30,158', '~58,160 40,170', '~26,166 34,160 42,164 36,170')]
        P2('~0,132! 9,140 15,156 13,174 0,196!', PA, t=14, b=6); I2('~10,146 13,160 10,176 2,190', 1.4, DO); P2('~7,166! 10,164 11,170! 8,171!', 'black:180a08', t=15, b=1); I('0,136 0,200', 1.4, D(PA, 1.7))
        P2('~0,246! 26,238 40,240! 34,268! 0,268!', D(OG, 1.3), t=9, b=5); ln('0,246 0,268', 2, DO); P2('~304,250! 160,252 60,256! 40,268! 304,268!', CU, t=8, b=4); [O2(x, 256, 5, D(CU, 1.4), set=D(CU, 0.4)) for x in (62, 120, 180, 240)]
    halo('0.105,1.635,0.44', 0.075, 'b060ff', alpha=0.75, **HE); horn('0,1.635,0.42 0,1.575,0.50 0,1.49,0.50', [0.058, 0.05, 0.004], 'gold:b89058', both=False, sides=8, rings=7, flat=0.8, **HE)
def stranger():
    """Three ridged plates fanned out over the arm from two rings at the breast and two behind, each with a pale lifted edge and a violet key cut in it; a horn from a wine-red socket on each, before, hooked in to the head."""
    V, ST, HN, INK = 'leather:544c6c', 'steel:5c6478', BL('horn:504c44'), 'leather:241e34'
    def cutwork(k=1.0, near=True):
        full(V, t=5, b=5); [Z2(q, 1.25, 7) for q in ('~4,20 20,20 22,56 6,56',)]; Z2('~34,10 50,10 50,70 34,70', 0.8, 6)
        for s in (1, -1): P(f'~{s*44},22! {s*30},24! {s*33},38! {s*24},50! {s*36},60! {s*42},66!'.replace('~', ''), 'leather:3c3266', t=5.5, b=1); I(f'{s*44},22 {s*30},24 {s*33},38 {s*24},50 {s*36},60 {s*42},66', 1.6, INK, closed=True)
        [I2(q, 1.4, INK) for q in ('22,8 14,30 18,52', '~0,34 8,40 6,60')]; [I2(q, 0.8, D(V, 1.5)) for q in ('23.5,8 15.5,30 19.5,52',)]
        P('-50,64 0,60 50,64 50,80 -50,80', ST, t=9, b=7); I('-50,65 0,61 50,65', 1.4, INK); I('-50,72 0,69 50,72', 1.6, D(ST, 1.4)); scr(-48, 64, 48, 78, ST, 26, 5, 6); scr(-46, 4, 46, 60, V, 40, 7); [I(f'{x},64 {x+2},70', 1.1, D(ST, 0.4)) for x in (-38, -20, 13, 31)]
        if near: P('-50,0 50,0 50,11 0,14 -50,11', ST, t=8, b=5); I('-50,11 0,14 50,11', 1.4, INK); I('-50,5 0,6 50,5', 1.4, D(ST, 1.4)); scr(-48, 1, 48, 10, ST, 20, 4, 6)
        P(f'-46,{36} -30,{54} -14,{36} -14,{24} -46,{24}', INK, t=5.5, b=1); P('-41,37 -30,50 -19,37 -19,24 -41,24', 'leather:4c2850', t=6, b=1)
    with sf(ar(0.17, 1.52, 1.12, 0.23, 0.0, sq=1.3), ar(0.21, 1.50, 1.06, 0.26, 0.0, sq=1.2), ar(0.26, 1.44, 1.04, 0.26, 0.0, sq=1.2), thick=0.03): full(D(V, 0.8)); P('-50,0 50,0 50,30 0,34 -50,30', ST, t=8, b=6); scr(-48, 2, 48, 28, ST, 24, 3); I('-50,30 0,34 50,30', 1.6, INK)
    with sf(ar(0.27, 1.62, 1.04, 0.28, -0.10, sq=1.0), ar(0.37, 1.52, 0.98, 0.32, -0.08, sq=0.95), ar(0.52, 1.47, 0.96, 0.30, -0.12, sq=1.1), thick=0.035): cutwork()
    with sf(ar(0.46, 1.38, 1.0, 0.26, -0.10, sq=1.1), ar(0.54, 1.33, 0.94, 0.28, -0.10, sq=1.1), ar(0.65, 1.31, 0.88, 0.28, -0.13, sq=1.1), thick=0.035): cutwork(near=False)
    with sf(ar(0.58, 1.22, 0.95, 0.23, -0.08, sq=1.1), ar(0.65, 1.17, 0.88, 0.25, -0.08, sq=1.1), ar(0.74, 1.13, 0.84, 0.25, -0.11, sq=1.1), thick=0.035): cutwork(near=False)
    for q, r in (('0.42,1.30,0.27 0.45,1.46,0.24 0.475,1.64,0.17 0.46,1.76,0.10 0.40,1.82,0.05 0.27,1.87,0.0', 0.085), ('0.56,1.15,0.26 0.595,1.30,0.22 0.625,1.46,0.14 0.61,1.54,0.08 0.50,1.61,0.01', 0.07), ('0.66,1.02,0.235 0.70,1.13,0.19 0.735,1.26,0.12 0.72,1.32,0.07 0.63,1.38,0.02', 0.058)):
        n = len(q.split()); sh(q, [r * 0.35, r * 0.75, r, r * 0.95, 0.003], HN, sides=4, rings=9, flat=0.55); o, u, z = map(float, q.split()[0].split(',')); sh(f'{o},{u-0.05},{z} {o+0.008},{u+0.01},{z-0.002} {o+0.02},{u+0.055},{z-0.015}', [r * 0.05, r * 0.52, r * 0.62], 'leather:5c2450', sides=4, rings=4, flat=0.6)
    for z in (0.275, -0.275):
        for o, u, r in ((0.27, 0.99, 0.062), (0.41, 0.94, 0.048)):
            u = 1.28 - (1.28 - u) * 0.98; hoop(o, u, z, r, 0.017, 'steel:a8a8a4'); u = 1.28 + (sq_(u) - 1.28) / 0.66
            with sf(f'{o-r*0.8:.3f},{u-r*1.1:.3f},{z} {o},{u-r*1.1:.3f},{z*1.05} {o+r*0.8:.3f},{u-r*1.1:.3f},{z}', f'{o-r*0.75:.3f},{u-r*3.6:.3f},{z} {o},{u-r*3.6:.3f},{z*1.05} {o+r*0.75:.3f},{u-r*3.6:.3f},{z}', thick=0.02, step=(25, 20)): full('leather:3c3440'); O2(20, 44, 11, 'steel:d8d4d0', ry=9); I('-46,4 46,4 46,76 -46,76', 5, 'leather:201a24', closed=True)
def runetotem():
    """A hollow stump on each shoulder: a gilt flange by the neck drawn up to a point, a spiral of bark before and behind, violet fire in its top; boughs out past the arm, purple leaves with a spark in each, a mauve shell edged in green under them, a crook hung on beads before and behind."""
    WD, GL, BK, LV, GR = 'wood:8c6420', 'gold:b08c28', 'bark:6c6824', 'leather:8c7488', 'leather:6c7820'
    with sf(ar(0.46, 1.14, 1.0, 0.20, 0, sq=0.9), ar(0.62, 1.04, 0.92, 0.27, 0, sq=0.9), ar(0.72, 0.92, 0.80, 0.27, -0.02, sq=0.9), thick=0.03):
        P('-50,0 50,0 50,72 34,80 16,70 0,82 -16,70 -34,80 -50,72', LV, t=5, b=5); [(I(q, 2.2, D(LV, 0.55)), I(q, 0.8, D(LV, 1.35))) for q in ('~0,0 0,64', '~-20,0 -17,64', '~20,0 17,64', '~-36,0 -34,66', '~36,0 34,66', '~-50,32 0,26 50,32')]; P('-50,58 -34,64 -16,55 0,66 16,55 34,64 50,58 50,72 34,80 16,70 0,82 -16,70 -34,80 -50,72', GR, t=8, b=5); I('-50,62 -34,68 -16,59 0,70 16,59 34,68 50,62', 1.6, D(GR, 1.6)); scr(-48, 2, 48, 56, LV, 30, 2)
    for i, (z, u, zz, o) in enumerate(((0.10, 1.46, 0.02, 0.80), (0.02, 1.42, -0.20, 0.82), (-0.06, 1.20, -0.32, 0.82), (-0.10, 0.98, -0.30, 0.78))):
        pet(f'0.50,1.10,{z}', f'{o},{u},{zz}', 0.075, '0.8,-0.5,0.1' if i < 2 else '0.6,0.6,-0.5', 'leather:5c3c1c', 'leather:7c7428', prof=(0.6, 0.8, 1.0, 0.7), bend=-0.04, veins=False, paint=lambda: (P('~-28,2 28,2 34,60 0,76 -34,60', 'leather:5c4470', t=6, b=4), O(0, 50, 17, 'glow:8c30e0', ry=14), O(0, 50, 9, 'glow:c480ff', ry=8), [I(f'~{x},4 {x*0.8},30 {x},68', 1.8, 'leather:2c1c3c') for x in (-18, 0, 18)]))
    with sf(ar(0.22, 1.50, 1.00, 0.255, -0.04, sq=0.85), ar(0.36, 1.36, 0.95, 0.285, 0.02, sq=0.7), ar(0.50, 1.30, 0.98, 0.25, 0.04, sq=0.7), thick=0.05, step=(7, 9)):
        for s in (1, -1): P(f'{s*50},0 {s*7},0 {s*12},18 {s*9},40 {s*14},58 {s*8},72 {s*10},80 {s*50},80'.replace('+', ''), WD, t=5, b=5); grain(*sorted((s * 14, s * 49)), 3, 78, WD, 15, 3, False); rb(f'~{s*13},4 {s*18},22 {s*15},42 {s*20},58 {s*14},76', 5, BK); rb(f'~{s*22},76 {s*42},70 {s*47},44 {s*42},22 {s*28},18 {s*21},34 {s*27},50 {s*36},46 {s*34},34 {s*29},36', 5.5, BK, 1.8); I(f'~{s*41},24 {s*29},21 {s*24},34 {s*28},47', 1.6, 'gold:d0b040')
        P('-9,64 9,64 10,80 -10,80', WD, t=5, b=5)
    with sf(ar(0.23, 1.62, 0.90, 0.29, -0.09, sq=1.5), ar(0.26, 1.46, 0.88, 0.31, -0.04, sq=1.15), ar(0.30, 1.40, 0.90, 0.28, 0.0, sq=1.0), thick=0.03): full(GL, 6, 9); grain(-49, 49, 4, 76, GL, 13, 5, False); [P2(f'~{x},6! {x+7},20 {x+2},36!', D(GL, 0.5), t=4, b=1) for x in (14, 34)]; I('-50,20 0,14 50,20', 2, D(GL, 1.5)); I('-50,72 50,72', 3, D(GL, 0.5)); moss(-48, 48, 50, 78, GR, 60, 4)
    ball('0.38,1.22,0', 0.115, 'glow:8c20e0', up=1.2); shine('0.38,1.40,0', 0.24, '7c20ff', 0.75); [lit_(f'{o},{1.30},{z}', h, 0.17, c, alpha=0.5) for o, z, h, c in ((0.36, 0.05, 0.27, '6018e8'), (0.44, -0.04, 0.26, '7028ff'), (0.33, -0.06, 0.22, '8038ff'))]; shine('0.38,1.60,0', 0.22, '6010f0', 0.5); shine('0.42,1.72,-0.03', 0.16, '5010d0', 0.4)
    for z in (1, -1):
        sh(f'0.44,1.10,{z*0.26} 0.56,1.06,{z*0.27} 0.70,1.13,{z*0.25} 0.80,1.26,{z*0.20} 0.86,1.42,{z*0.15}', [0.07, 0.062, 0.048, 0.03, 0.003], BK, sides=6, rings=9); sh(f'0.52,1.06,{z*0.27} 0.46,0.98,{z*0.27} 0.38,0.96,{z*0.26}', [0.055, 0.045, 0.01], D(BK, 1.2), rings=6)
        hoop(0.33, 0.76, z * 0.28, 0.088, [0.004, 0.028, 0.036, 0.028, 0.004], 'gold:9c8c20', 10, -150, 150); [sh(f'{0.33+s*0.045},0.97,{z*0.28} {0.33-s*0.03},0.87,{z*0.295}', [0.016, 0.016], 'leather:a87468', sides=5, rings=3) for s in (1, -1)]
        for o, u, y in ((0.34, 1.20, 0.285), (0.58, 1.08, 0.26)): [sh(f'{o},{u},{z*y} {o+0.045*math.cos(a):.3f},{u+0.02+0.02*math.sin(a):.3f},{z*y+0.045*math.sin(a):.3f}', [0.006, 0.024], 'cloth:4854c8', sides=4, rings=3, flat=0.4) for a in (0, 1.57, 3.14, 4.71)]; sh(f'{o},{u},{z*y} {o+0.01},{u+0.06},{z*y}', [0.008, 0.022], 'gold:f0b050', sides=5, rings=3)
def darkness():
    """A worm of ribbed hide bent over the shoulder with red light in the holes under it, a blue band by the neck set with spikes, a black dragon's skull at the outside looking down with its tongue hung out, a clawed web round the foot."""
    BR_, BL_, PU, SP_, IN = 'leather:4c4036', 'leather:284050', 'leather:34283e', BL('steel:a89cac'), 'black:1c0c0c'
    with sf(ar(0.27, 1.50, 1.0, 0.24, 0.12), ar(0.44, 1.42, 0.92, 0.27, 0.08), ar(0.60, 1.16, 0.86, 0.23, 0.02), thick=0.02): full('glow:3c0808'); [I(f'~{x},0 {x*1.1},40 {x},80', 6, 'glow:781410') for x in (-30, -14, 14, 30)]; [Z(q, 0.5, 8) for q in ('~-50,40 50,40 50,80 -50,80',)]
    with sf(ar(0.27, 1.56, 0.98, 0.31, 0.08), ar(0.45, 1.50, 0.94, 0.35, 0.06), ar(0.62, 1.28, 0.90, 0.32, 0.02), ar(0.70, 1.08, 0.88, 0.27, -0.02), thick=0.03, step=(6, 7)):
        P('-50,58 50,58 50,81 -50,81', PU, t=4, b=3); P('-50,74 50,74 50,81 -50,81', BL_, t=5, b=3)
        P('-50,0 50,0 50,20 -50,20', BR_, t=6, b=5); [P(f'~{s*10},16! {s*-10},16! {s*-9},62! {s*9},62!', BR_, t=7, b=5) for s in (1,)]; [P(f'~{s*32},14! {s*50},14! {s*50},62! {s*33},62! {s*37},38', BR_, t=6, b=5) for s in (1, -1)]; P('~-36,56! 0,52 36,56! 40,68 0,66 -40,68', BR_, t=7, b=4)
        [S2(f'~{x},{y} {x+7},{y+3} {x+15},{y}', 8, 0.28, 0.3) for x, y in ((34, 20), (35, 29), (35, 38), (35, 47), (12, 5), (13, 13), (30, 5), (30, 13))]; [S(f'~-9,{y} 0,{y+4} 9,{y}', 8, 0.28, 0.3) for y in (10, 20, 30, 40, 50)]; scr(-48, 2, 48, 62, BR_, 60, 8)
        [(P2(f'~{x-4},54! {x+4},54! {x+3},68 {x},76! {x-3},68', BR_, t=8, b=4), P2(f'~{x-3},71! {x+3},71! {x},81!', 'bone:b4a8b0', t=9, b=2)) for x in (6, 19, 32, 45)]
    with sf(ar(0.17, 1.56, 0.98, 0.30, 0.08), ar(0.265, 1.58, 0.96, 0.325, 0.09), thick=0.05): full(BL_, 5, 8); I('-50,40 50,40', 2, D(BL_, 0.5)); I('-50,66 50,66', 7, PU); scr(-48, 2, 48, 60, BL_, 50, 3); I('-50,10 50,10', 2, D(BL_, 1.5))
    for q, r in (('0.24,1.53,0.0 0.24,1.74,0.0', 0.045), ('0.24,1.45,0.19 0.21,1.60,0.27', 0.036), ('0.24,1.45,-0.19 0.21,1.60,-0.27', 0.036), ('0.27,1.24,0.29 0.23,1.31,0.39', 0.036), ('0.27,1.24,-0.29 0.23,1.31,-0.39', 0.036), ('0.42,1.46,0.0 0.45,1.65,0.0', 0.048), ('0.56,1.32,0.0 0.62,1.50,0.0', 0.042)):
        sh(q, [r, 0.002], SP_, sides=4, rings=3)
    for z in (1, -1):
        for q, r in ((f'0.38,1.06,{z*0.30} 0.30,1.0,{z*0.36}', 0.04), (f'0.46,0.96,{z*0.33} 0.40,0.80,{z*0.39}', 0.05), (f'0.58,0.93,{z*0.31} 0.56,0.79,{z*0.35}', 0.042), (f'0.68,0.90,{z*0.21} 0.72,0.77,{z*0.25}', 0.038)): sh(q, [r, 0.002], SP_, sides=4, rings=3)
    B2 = 'leather:3c3430'
    with sf(*dish((0.65, 1.20, 0), 0.155, 0.40, 0.16, yaw=90, pitch=28, prof=(0.75, 1.0, 0.95, 0.62, 0.42), dp=(0.45, 0.9, 1.0, 1.15, 1.1)), thick=0.02, step=(8, 8)):
        full(B2, 6, 6); [Z2(q, 1.5, 6) for q in ('~8,20 30,14 42,24 30,30',)]; [Z2(q, 1.35, 5) for q in ('~4,4 24,6 20,24 6,26',)]; P2('~3,34! 20,30 46,20! 44,34 24,42 8,44!', D(B2, 1.35), t=11, b=5); P2('~10,44! 28,40 38,36! 34,47 18,50!', 'black', t=7, b=1); P2('~14,45.5! 26,41 36,38! 31,46 20,49!', 'glow:f07018', t=8, b=1); P2('~5,58! 13,54 16,62! 9,66!', 'black', t=8, b=1); P('-34,70 34,70 30,80 -30,80', 'black', t=7, b=1); [P2(f'{x},69 {x+7},69 {x+3},79', 'bone:c8bcb8', t=9, b=2) for x in (2, 11, 20)]; S('0,4 0,40', 7, 0.5, 0.5); [S2(q, 5, 0.5, 0.5) for q in ('~20,56 30,54 40,46', '~22,64 34,60')]; scr(-44, 4, 44, 60, B2, 26, 4)
    [sh(f'0.62,1.28,{z*0.10} 0.64,1.37,{z*0.14} 0.63,1.47,{z*0.16}', [0.06, 0.045, 0.003], B2, sides=5, rings=5, flat=0.5) for z in (1, -1)]
    sh('0.68,1.05,0 0.76,0.92,0 0.78,0.80,0', [0.035, 0.055, 0.045], BL('leather:4c3c38'), sides=6, rings=5, flat=1.4); [sh(f'0.70,{u},{z} 0.79,{u-0.02},{z*1.5}', [0.028, 0.003], SP_, sides=5, rings=3) for u, z in ((1.02, 0.07), (1.02, -0.07), (0.92, 0.09), (0.92, -0.09))]
    sk((ar(0.70, 0.94, 0.86, 0.045), ar(0.775, 0.86, 0.80, 0.05), ar(0.79, 0.74, 0.72, 0.05), ar(0.75, 0.62, 0.60, 0.045)), 'leather:685448', lambda: (S('0,2 0,76', 12, 0.5, 0.4), [S(f'~-40,{y} 0,{y+4} 40,{y}', 5) for y in (20, 40, 60)]), thick=0.02, step=(25, 14))
    shine('0.44,1.2,0', 0.42, 'c01008', 0.45); [shine(f'0.48,1.16,{z}', 0.16, 'ff3020', 0.6) for z in (0.27, -0.27)]; shine('0.80,1.23,0.07', 0.05, 'ff8020', 0.7); shine('0.80,1.23,-0.07', 0.05, 'ff8020', 0.7)
def akilzon():
    """A troll's drum of brown hide hung over the arm: a fan of pale, rusted feathers up by the neck, a blue stone in an amber ring before and behind on a crossed strap, a red hem sewn with beads over fangs and a mauve pelt, a skull at the outside breathing blue-green smoke."""
    HD, RD, AM, PLT, YL = 'leather:5c3424', 'leather:6c2020', 'gold:b87828', 'cloth:6c5464', 'cloth:d8a840'
    for i in range(9):
        t = (i - 4) / 4; z = 0.25 * t; h = (0.27, 0.35, 0.33, 0.45, 0.40, 0.47, 0.36, 0.40, 0.30)[i]; o = (0.62, 0.56, 0.44, 0.60, 0.46, 0.58, 0.44, 0.60, 0.56)[i]
        pet(f'{0.25+0.03*(i%2)},{1.46-0.10*t*t:.3f},{z:.3f}', f'{o},{1.50+h*1.1-0.10*t*t:.3f},{z*1.7:.3f}', 0.082, '0.7,-0.5,0.1', 'cloth:c89c80', None, prof=(0.7, 0.95, 1.0, 0.75, 0.10), bend=-0.05, thick=0.014, veins=False, paint=lambda: (P('-52,-2 52,-2 52,26 34,40 20,26 6,46 -10,28 -24,44 -38,30 -52,38', 'cloth:a05030', t=6, b=2), [I(f'~{x},2 {x*1.05},40 {x*1.1},78', 1.6, D('cloth:c89c80', k)) for x, k in ((-36, 0.6), (-24, 1.3), (-12, 0.65), (0, 1.35), (13, 0.6), (25, 1.3), (37, 0.65))], P('-52,82 -52,60 -40,74 -26,58 -10,78 4,56 18,74 34,58 52,76 52,82', 'cloth:e8d4b8', t=6, b=1)))
    with sf(bw(0.20, 0.42, 0.28, 0.90, 0.80), bw(0.20, 0.44, 0.30, 0.72, 0.64), thick=0.02):
        P('-50,0 50,0 50,58 44,76 38,60 31,80 24,62 16,78 9,62 2,80 -6,60 -13,78 -20,62 -28,80 -35,62 -42,76 -50,58', PLT, t=4, b=3); fur(-49, 49, 2, 60, PLT, 200, 16, 3, 1.4)
    with sf(bw(0.20, 0.12, 0.08, 1.50, 1.50), bw(0.20, 0.28, 0.22, 1.43, 1.42), bw(0.20, 0.39, 0.29, 1.20, 1.17), bw(0.20, 0.45, 0.315, 0.86, 0.78), thick=0.035, step=(8, 9)):
        full(HD, 5, 5); fur(-48, 48, 28, 58, D(HD, 1.15), 80, 5, 4, 0.9); P('-50,0 50,0 50,20 0,24 -50,20', RD, t=6, b=4); [I(f'{x},17 {x+2.5},25', 1.8, 'cloth:e0c8a0') for x in range(-48, 50, 6)]; [(I(f'~{x},4 {x*1.02},24 {x*1.05},64', 7, D(YL, 0.4)), I(f'~{x},4 {x*1.02},24 {x*1.05},64', 5, YL)) for x in (-24, 24)]
        for a, b in ((-1, 1), (1, -1)): I(f'~{a*50},52 {a*30},44 0,32 {b*18},25', 9, 'leather:2c1010'); I(f'~{a*50},52 {a*30},44 0,32 {b*18},25', 6.5, 'leather:702c28')
        zig(60, -7, 'cloth:a8a0a0', 22, -50, 50, -4, t=6, b=1); P('-50,61 50,61 50,75 -50,75', RD, t=8, b=4); [O(x, 67.5, 2, 'bone:f0dcc0') for x in range(-46, 50, 9)]; rb('-50,77 50,77', 6, AM); I('-50,61 50,61', 1.6, D(RD, 0.4)); scr(-48, 24, 48, 58, HD, 40, 6)
    for z in (1, -1):
        sh(f'0.30,1.06,{z*0.28} 0.30,1.06,{z*0.345}', [0.10, 0.092], AM, sides=9, rings=3); sh(f'0.30,1.06,{z*0.33} 0.30,1.06,{z*0.36}', [0.062, 0.05], 'gold:6c3c14', sides=9, rings=3); ball(f'0.30,1.06,{z*0.35}', 0.05, 'crystal:4c84a8', sides=8)
        [sh(f'{o},{u},{z*y} {o+0.02},{u-0.09},{z*y*1.05} {o},{u-0.16},{z*y*1.0}', [0.026, 0.02, 0.002], 'bone:b09880', sides=5, rings=4) for o, u, y in ((0.34, 0.86, 0.30), (0.46, 0.83, 0.26), (0.57, 0.80, 0.17))]
    BN = 'bone:a87c6c'
    with sf(*dish((0.52, 1.20, 0), 0.135, 0.32, 0.20, yaw=90, pitch=10, prof=(0.7, 1.0, 1.0, 0.7, 0.5), dp=(0.6, 0.95, 1.0, 1.0, 0.95)), thick=0.02, step=(8, 8)):
        full(BN, 6, 6); P2('~8,32! 26,27 38,36! 32,49 14,48!', 'black:1c0c0c', t=7, b=1); O2(23, 39, 6, 'glow:60e8f8'); P('~0,46! 7,58! -7,58!', 'black:1c0c0c', t=7, b=1); P2('~4,28! 24,20 44,28! 40,32 22,27 6,34!', D(BN, 1.3), t=10, b=4); P('-30,63 30,63 28,80 -28,80', 'black:1c0c0c', t=7, b=1); [P(f'{x-3},62 {x+3},62 {x+2},76 {x-2},76', 'bone:dcc0a8', t=9, b=2) for x in (-22, -13, -4, 5, 14, 23)]; [S2(q, 5, 0.5, 0.5) for q in ('~4,4 12,12 10,22', '~26,52 40,46', '~30,6 34,18')]; scr(-44, 2, 44, 60, BN, 26, 3)
    [sh(f'0.62,1.04,{z} 0.68,0.95,{z*1.2} 0.67,0.86,{z}', [0.022, 0.026, 0.004], BN, sides=5, rings=4) for z in (0.07, 0, -0.07)]
    for q, h, w, c in (('0.70,1.16,0.10', 0.36, 0.12, '40d8f0'), ('0.70,1.12,-0.11', 0.40, 0.12, '30b8e0'), ('0.70,1.00,0.0', 0.30, 0.11, '60f0ff')): lit_(q, h, w, c, alpha=0.45)
    shine('0.70,1.14,0', 0.24, '30c0e8', 0.6)

def vehemence():
    """Two gold flanges by the neck, a brown and violet body belted in gold over a turned-out lip, three green orbs alight in gold before and behind, three notched gold blades sweeping out one above another."""
    BR_, VI, GO, GD = 'leather:6c3824', 'leather:3c2844', 'gold:c08c38', 'gold:8c5c20'
    def lip():
        full(GO, 6, 6); I('-50,8 50,8', 2, D(GO, 0.45)); I('-50,14 50,14', 1.6, D(GO, 1.6)); I('-50,70 50,70', 5, D(GO, 0.6)); I('-50,75 50,75', 3, D(GO, 1.55)); scr(-48, 18, 48, 66, GD, 34, 3); [S(f'{x},16 {x},66', 4, 0.4, 0.4) for x in range(-42, 50, 12)]
    with sf(ar(0.23, 1.70, 1.10, 0.22, -0.07, sq=1.0), ar(0.245, 1.58, 1.04, 0.27, -0.05, sq=1.0), ar(0.28, 1.46, 1.02, 0.27, -0.02, sq=1.0), thick=0.035, step=(9, 12)): lip()
    with sf(ar(0.335, 1.72, 1.06, 0.23, -0.05, sq=1.9), ar(0.335, 1.56, 1.0, 0.28, -0.03, sq=1.2), ar(0.37, 1.46, 0.98, 0.285, -0.01, sq=1.0), thick=0.035, step=(9, 12)): lip(); P('~-7,4! 7,4! 4,40 0,60! -4,40', GD, t=8, b=4); I('0,8 0,54', 1.4, D(GO, 1.7))
    with sf(ar(0.26, 1.50, 1.0, 0.26, 0.0, sq=0.9), ar(0.46, 1.42, 0.94, 0.30, 0.0, sq=0.85), ar(0.60, 1.20, 0.84, 0.29, -0.03, sq=0.85), ar(0.66, 0.96, 0.74, 0.26, -0.05, sq=0.9), thick=0.03, step=(7, 7)):
        P('-50,0 50,0 50,42 -50,42', BR_, t=5, b=5); P('-50,40 50,40 50,80 -50,80', VI, t=5, b=5); scr(-48, 2, 48, 40, BR_, 60, 7); scr(-48, 48, 48, 78, VI, 40, 6)
        [S2(q, 7, 0.5, 0.6) for q in ('~4,8 16,20 30,34', '~20,4 30,16 46,26', '~4,58 18,64 34,60')]; [I2(q, 1.2, D(BR_, 1.5)) for q in ('~6,8 18,19 31,32', '~22,4 32,15 47,24')]
        rb('-50,43 50,43', 7, GO); [O(x, 43, 2.2, D(GO, 1.5), set=D(GO, 0.4)) for x in range(-44, 50, 11)]
        [P(f'{x-6},80! {x},54! {x+6},80!', GO, t=8, b=4) for x in range(-42, 50, 14)]; [I(f'{x},58 {x},78', 1.2, D(GO, 0.5)) for x in range(-42, 50, 14)]
    with sf(ar(0.64, 1.02, 0.78, 0.275, -0.05, sq=0.9), ar(0.675, 0.94, 0.72, 0.29, -0.05, sq=0.9), ar(0.715, 0.90, 0.69, 0.32, -0.05, sq=0.9), thick=0.03, step=(8, 20)): full(GO, 7, 7); I('-50,30 50,30', 3, D(GO, 0.5)); I('-50,62 50,62', 3, D(GO, 1.6)); scr(-48, 4, 48, 76, GD, 26, 3)
    for z in (1, -1):
        for o, u, r in ((0.40, 1.16, 0.078), (0.56, 1.06, 0.066), (0.43, 0.90, 0.064)):
            zz = z * (0.315 if o < 0.5 else 0.28); sh(f'{o},{u},{zz*0.85} {o},{u},{zz*1.06}', [r * 1.25, r * 1.18], GO, sides=8, rings=2); hoop(o, u, zz * 1.08, r * 1.06, 0.014, D(GO, 1.35), 7)
            ball(f'{o},{u},{zz*1.07}', r * 0.88, 'glow:7ce040', sides=8); shine(f'{o},{u},{zz*1.35}', r * 1.0, 'd8ff90', 0.6)
        shine(f'0.46,1.05,{z*0.38}', 0.32, '80e020', 0.75)
    for q, r in (('0.50,1.32,-0.04 0.62,1.37,-0.07 0.77,1.48,-0.12 0.87,1.63,-0.17 0.90,1.80,-0.20', 0.10), ('0.58,1.17,-0.05 0.70,1.18,-0.08 0.84,1.25,-0.13 0.93,1.36,-0.17 0.97,1.50,-0.19', 0.085), ('0.61,1.02,-0.06 0.72,1.01,-0.08 0.84,1.04,-0.12 0.92,1.11,-0.15 0.97,1.21,-0.17', 0.07)):
        sh(q, [r * 0.55, r * 0.6, r, r * 0.66, 0.003], BL('gold:b07c34'), sides=4, rings=9, flat=0.36); a, b = q.split()[1:3]
        ax, ay, az = map(float, a.split(',')); sh(f'{ax},{ay+0.02},{az} {ax+0.02},{ay+0.12},{az-0.01}', [r * 0.42, 0.003], BL('gold:8c5c20'), sides=4, rings=3, flat=0.5)
def spinneret():
    """A stitched hide pad edged in cream fur, two hollow wooden tusks side by side running down past the arm, a ragged strap over both with a steel stud at each end, three steel spikes between them."""
    HD, CR_, WD, DK, ST = 'leather:7c5c30', 'leather:a8a090', 'wood:8c6440', 'leather:2c2420', 'steel:b0b4bc'
    with sf(ar(0.20, 1.54, 0.94, 0.27, -0.04, sq=0.95), ar(0.28, 1.47, 0.84, 0.32, -0.04, sq=0.85), ar(0.46, 1.33, 0.78, 0.335, -0.02, sq=0.8), ar(0.63, 1.04, 0.74, 0.30, -0.04, sq=0.85), thick=0.035, step=(6, 6)):
        full(HD, 5, 5); scr(-48, 2, 48, 78, HD, 90, 8); [S(q, 7, 0.5, 0.5) for q in ('~-40,20 0,30 40,20', '~-40,44 0,52 40,44')]
        P('~-50,0 50,0 50,16 38,20 26,16 12,21 0,17 -14,21 -28,16 -40,20 -50,16', CR_, t=9, b=6); P('~-50,82 50,82 50,62 40,58 26,63 12,57 0,62 -14,57 -28,63 -40,58 -50,62', CR_, t=9, b=6); fur(-49, 49, 1, 15, CR_, 70, 7, 3, 1.1); fur(-49, 49, 63, 78, CR_, 70, 7, 3, 1.1)
        for y, s in ((24, 1), (54, -1)): I(f'~-50,{y} 0,{y+2} 50,{y}', 1.8, D(HD, 0.35)); [I(f'~{x},{y-3*s} {x+3},{y+1.5*s} {x+1},{y+6*s}', 1.6, D(HD, 0.4)) for x in range(-46, 50, 13)]
    for z in (1, -1):
        L = [(0.33, 1.56, 0.14), (0.43, 1.46, 0.155), (0.55, 1.29, 0.175), (0.69, 1.05, 0.18), (0.79, 0.80, 0.165), (0.83, 0.58, 0.13)]; q = ' '.join(f'{o},{u},{z*y}' for o, u, y in L); K = BL('bone:7c5030')
        sh(' '.join(q.split()[:3]), [0.10, 0.104, 0.10], BL('bone:946840'), sides=9, rings=8); sh(' '.join(q.split()[2:]), [0.10, 0.08, 0.045, 0.003], K, sides=9, rings=7); sh(f'0.335,1.555,{z*0.14} 0.302,1.588,{z*0.135} 0.299,1.591,{z*0.1345}', [0.106, 0.104, 0.08], BL('bone:c09468'), sides=9, rings=3); sh(f'0.301,1.589,{z*0.135} 0.294,1.596,{z*0.134}', [0.084, 0.003], 'black:140c08', sides=9, rings=2)
        sh(f'0.40,1.49,{z*0.151} 0.475,1.41,{z*0.163} 0.55,1.29,{z*0.176}', [0.122, 0.13, 0.122], DK, sides=9, rings=4); [sh(f'{o},{u},{z*y} {o+0.02},{u-0.028},{z*y}', [0.128, 0.128], D(DK, 1.9), sides=9, rings=2) for o, u, y in ((0.40, 1.49, 0.151), (0.54, 1.305, 0.175))]
        with sf(f'0.36,1.44,{z*0.285} 0.46,1.38,{z*0.30} 0.55,1.24,{z*0.295}', f'0.36,1.24,{z*0.335} 0.44,1.21,{z*0.35} 0.52,1.13,{z*0.335}', f'0.39,1.04,{z*0.345} 0.43,1.02,{z*0.355} 0.47,1.03,{z*0.345}', thick=0.022, step=(12, 10)): full(DK, 5, 5); I('~-46,0 -44,50 -30,78 30,78 44,50 46,0', 5, D(DK, 1.8)); scr(-40, 4, 40, 70, DK, 24, 5); [S(q, 6, 0.4, 0.4) for q in ('~-40,20 0,28 40,18', '~-36,44 0,52 36,42')]
        sh(f'0.43,1.11,{z*0.345} 0.43,1.11,{z*0.372} 0.43,1.11,{z*0.41}', [0.044, 0.04, 0.002], ST, sides=4, rings=3)
    for q, r in (('0.35,1.44,0 0.40,1.66,0', 0.05), ('0.50,1.32,0 0.64,1.50,0', 0.05), ('0.60,1.06,0 0.80,1.16,0', 0.046)):
        o, u, _ = q.split()[0].split(','); sh(q, [r, 0.002], ST, sides=4, rings=3); ball(q.split()[0], r * 1.35, D(DK, 1.6), up=0.6, sides=8)
def stitch_(q, m):
    """Cream thread crossing a seam."""
    p = [tuple(float(v) for v in w.strip('~!').split(',')) for w in q.split()]
    for a, b in zip(p, p[1:]):
        for k in np.arange(0.08, 1, 0.17): x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k; d = np.hypot(b[0] - a[0], b[1] - a[1]); u, v = (b[1] - a[1]) / d * 3, -(b[0] - a[0]) / d * 3; I(f'{x-u:.1f},{y-v:.1f} {x+u+1:.1f},{y+v+1:.1f}', 1.2, m)

def crestskirt(m, e, gilt):
    """Wings at the hips, meeting in a crest (Natural Aggression, the Immortal Night)."""
    [ln(q, 3, e) for q in ('~4,4 20,12 44,8 66,0', '~4,14 20,24 48,24 70,16', '~8,26 24,36 50,38 72,32')]
with suit('leather112', 'rogue'):
    grotto(); stranger()   # Helm of the Snowy Grotto; Shoulderpads of the Stranger
    CI, CC = 'cloth:14542c', 'copper:7c3828'
    with ch(CI, CC, CI, 'leather:381c18'):   # Harness of Carnal Instinct
        P2('~52,-4! 104,-4! 104,60! 76,60 70,30', 'leather:5c541c', t=3, b=3); [ln(q, 5, CC) for q in ('~4,8 24,16 34,4', '~6,22 26,36 48,30 60,10', '~4,76 30,66 58,70 74,54', '~4,64 14,52 30,54 40,46', '~10,122 24,104 44,104 70,84', '~4,92 24,88 40,96', '~72,76 64,100 74,122')]; pl('~-13,18! 0,30 13,18! 20,40 0,64! -20,40', 'leather:3c1c18', CC, 7, 3, 3.4); gem(0, 42, 4.5, 'gem:5cc02c', CC, 9); [O2(30, 76, 7, CC)]; P('~-20,82! 0,76 20,82! 14,92 0,96 -14,92', CC, t=9, b=3); P('~-16,106! 0,102 16,106! 0,116!', 'copper:a8543c', t=9, b=3); I('~-15,107 0,108 15,107', 1.6, 'black:1c0c08')
    with sleeves(): X('arm', -4, 34, 'leather:64601c', t=3, b=5); [S(q, 9) for q in ('~10,4 30,20 60,6',)]; X('arm', 32, 48, CI, t=2); [ln(f'~-73,{y} 0,{y+3} 37,{y-3} 73,{y}', 4, CC) for y in (33, 46)]; X('arm', 48, 56, 'leather:4c4818', t=2, b=2, pat=('drake', 9, 9))
    co(CI, CC, y=-14)
    with br('bone:94785c', 'copper:7c3c30', y=(66, 109), w=5): [pl(f'~{x-13},72! {x},80 {x+13},72! {x+13},98! {x},90 {x-13},98!', 'bone:b0a080', 'copper:8c5040', 6, 4, 3.4) for x in (37, -24)]; [P(f'~{x-6},76! {x+6},76! {x+5},96! {x-5},96!', 'cloth:2c6424', t=5, b=2) for x in (6, 68, -56)]   # Bracers of the White Stag
    with gl('leather:241c18', None, 'leather:241c14', 'leather:100c08', GDRUM, y=58):   # Botanist's Gloves of Growth
        for y0, y1 in ((57, 70), (92, 105)): X('hand', y0, y1, 'leather:6c5c18', t=7, b=5); [I(f'~{x},{y0} {x+2},{(y0+y1)/2} {x},{y1}', 3.4, 'leather:241c10') for x in range(-70, 73, 13)]
        O(37, 81, 9, 'gem:78b818', set='steel:9c9478', ry=11); O(-36, 81, 9, 'gem:78b818', set='steel:9c9478', ry=11); [I(f'~-73,{y} 0,{y+2} 73,{y}', 2, 'leather:4c3c30') for y in (114, 124, 134)]
    with wb('leather:1c2814', 'copper:7c5048', w=4): [l1(q, 3.4, 'copper:a06c64') for s in (1, -1) for q in (f'~{s*18},112 {s*34},124 {s*56},114', f'~{s*22},128 {s*44},118 {s*66},130', f'~{s*84},114 {s*104},128 {s*130},116', f'~{s*146},114 {s*164},128 {s*190},116')]; pl('~-19,106! 0,111 19,106! 16,126 0,141! -16,126', 'copper:905c58', 'copper:c08c84', 9, 4); gem(0, 122, 7, 'gem:9c30d8', 'copper:905c58', 10)   # Girdle of Zaetar
    NA, NC, NG = 'cloth:1c5c34', 'copper:6c3024', 'leather:6c5c20'
    with kilt(wide=0.05):   # Breeches of Natural Aggression
        X('skirt', -4, 134, NA, t=2); folds_((54, 74, 96, 118, 140, 162, 184), 50, 118); crestskirt(NA, NC, NG); P2('~0,-4! 60,-4! 40,6 0,12!', NC, t=5, b=3); P('~-10,14! 0,4 10,14! 0,28!', 'copper:9c4c34', t=8, b=3); P('~0,34! 26,52 30,76 0,90! -30,76 -26,52', NG, t=4, b=2, pat=('drake', 16, 16)); [ln(q, 5, 'leather:6c4c24') for q in ('~0,32 28,50 34,76 60,84', '~0,32 -28,50 -34,76 -60,84')]; [ln(q, 3, NC) for q in ('~0,90 0,124', '~-4,98 0,102 4,98', '~-34,80 0,96 34,80')]; ln('~-200,124 -40,124 0,130 40,124 200,124', 4, NC)
    with bt('leather:14141f', None, None, WIDE, (34, 38), 'black:08080c'): X('boot', 34, 66, 'leather:1c1a30', t=4, b=4); [S(f'~-60,{y} 0,{y+4} 60,{y}', 8, 0.5, 0.6) for y in (44, 54, 62)]; I('-66,66 66,66', 2, 'leather:3c3858'); [S(q, 7, 0.5, 0.6) for q in ('~-20,76 0,82 20,76', '~-24,88 0,94 24,88')]; I('~-46,102 0,108 46,102', 2, 'leather:6c5c48'); toe('leather:0f0f14', 132, 3)   # Shadowstep Striders

with suit('leather113', 'rogue'):
    runetotem()   # Runetotem's Mantle
    CR, CRB = 'leather:28211e', 'leather:44301c'
    with ch(CR, 'leather:54402c', CR, CR):   # Crystal-Infused Tunic
        [S2(q, 9) for q in ('~16,66 24,90 18,120', '~50,70 54,96 48,120')]; P2('~30,64! 44,62! 42,122! 30,122!', CRB, t=5, b=3); P2('~60,66! 74,60! 72,122! 60,122!', CRB, t=5, b=3); [(P(f'-28,{y} 28,{y} 28,{y+7} -28,{y+7}', 'leather:1c1614', t=6, b=2.5), P(f'-8,{y-4} 8,{y-4} 8,{y+11} -8,{y+11}', 'steel:a8948c', t=8, b=2), P(f'-4,{y} 4,{y} 4,{y+7} -4,{y+7}', 'leather:5c1c14', t=9, b=1)) for y in (64, 86, 107)]
        P2('~0,28! 10,46 34,58 60,50 104,34! 104,-4! 0,-4!', 'leather:302826', t=8, b=5); I2('~2,32 12,48 34,59 60,51 104,35', 7, 'cloth:6c4824'); [P2(f'{x-3},{y} {x},{y-4} {x+3},{y} {x},{y+4}', 'silver', t=10, b=1.5) for x, y in ((24, 34), (44, 40), (30, 16), (56, 14), (72, 30))]; lace(0, 2, 24, 8, 'leather:6c5444', 2)
    with sleeves(): X('arm', -4, 60, CR, t=2); X('arm', 6, 52, 'leather:2c2420', t=3, b=3); [P(f'~{a},{y}! {b},{y}! {b-2},{y+13}! {a+2},{y+13}!', CRB, t=5, b=3) for y in (10, 26, 42) for a, b in ((8, 34), (38, 66))]; [O(x, y, 2, 'silver') for x in (12, 62) for y in (16, 32, 48)]
    with collar(lean=0.16, root=8): P('~-200,-20! 0,-10 200,-20! 200,14! -200,14!', 'leather:302826', t=5, b=4)
    with br('leather:1a1a1c', None, y=(66, 109)): [P(q, 'leather:4c1418', t=5, b=4) for q in ('~-73,74 -20,86 37,72 73,80 73,92 37,86 -20,98 -73,88',)]; [ln(q, 2.4, 'leather:4c4c50') for q in ('~-73,68 0,74 37,66 73,70', '~-73,102 0,106 37,96 73,102', '~-73,94 -10,102 37,90 73,98')]   # Grove-Bands of Remulos
    with gl('leather:3b120b', 'cloth:a9301c', back='leather:5c1c10'): [P(f'~{x-7},86! {x+7},86! {x+2},76 {x},66!', 'cloth:a9301c', t=6, b=2.5) for x in range(-60, 73, 20)]; P('~30,118! 37,110 44,118! 37,130!', 'glow:d8401c', t=8, b=1.5); [P(f'~{x-6},140! {x+6},140! {x},154!', 'bone:c0927e', t=6, b=2.5) for x in (2, 25, 48)]   # Grips of Damnation
    with wb('leather:2c1c14', 'leather:44302a', w=4): [P(f'~{x-6},109! {x+6},109! {x+4},130! {x-4},133!', 'cloth:3c5460' if i % 3 == 0 else 'leather:5c4438', t=5 + i % 2, b=3) for i, x in enumerate(range(-190, 200, 13))]; X('belt', 118, 122, 'leather:1c100c', t=8, b=1.5); P('~-17,110! 0,104 17,110! 19,120 10,128 7,139! -7,139! -10,128 -19,120', 'bone:c8b8a0', t=11, b=5, dome=True); [O(s * 9, 121, 3.4, 'black:140c08', set='bone:8c7c64') for s in (1, -1)]; [I2(f'~{16},112 {24},108 {26},114', 3.4, 'bone:b0a088')]   # Belt of the Crescent Moon
    IR, IG = 'cloth:6c1410', 'gold:a87420'
    with hp(IR, IG, band=IR, se=IR):   # Leggings of the Immortal Night
        [ln(q, 3, 'leather:8c3420') for q in ('~20,132 50,128 90,134', '~22,142 52,138 92,146', '~28,152 56,148 94,158')]; pl('~-22,124! 0,132 22,124! 16,146 0,166! -16,146', IR, IG, 7, 4, 3.4); P('~-7,138 0,130 7,138 0,150', IG, t=9, b=2.5); P2('~40,164! 100,156! 104,178! 40,178!', 'leather:3c1c28', t=4, b=3); I2('~40,164 70,162 104,156', 5, 'cloth:8c6428')
    with lg(IR): pl('~-24,-6! 44,-6! 46,24! 20,38 -20,30!', 'leather:30182a', None, 4, 4); I('~-24,32 20,40 48,25', 5, 'cloth:8c6428'); P('~0,4 14,0 20,14 8,24 -4,16', 'copper:8c3820', t=6, b=2); [ln(q, 2.6, IG) for q in ('~-14,88 -6,70 -16,54', '~22,88 14,70 26,54')]; [S(q, 7) for q in ('~4,48 6,66 2,86',)]
    with bt('leather:3c1414', None, None, [(66, 0.012), (90, 0.004), (150, 0)], (66, 74), 'leather:1c0a0a'): X('boot', 66, 76, 'leather:3c3c40', t=5, b=3); X('boot', 94, 101, 'leather:3c3c40', t=5, b=2); lace(0, 77, 98, 7, 'copper:c05c1c', 3, 2); toe('leather:4c1818', 130, 3)   # Sunrage Treads

with suit('leather114', 'rogue'):
    darkness()   # Mantle of Darkness
    HO, HOG, HK = 'leather:4c4418', 'cloth:1c4420', 'leather:2c1c14'
    LF = dict(pat=('drake', 16, 14))
    with ch(HO, 'leather:7c6c2c', HO, HK):   # Robes of the Cheating Heart: olive leaves, a line of white fangs at the breast
        P2('~0,-4! 104,-4! 104,30! 60,36 0,28!', 'leather:544a1a', t=5, b=4); I2('~0,28 60,36 104,30', 3, HK); [P2(f'~{x-4},{32+x*0.05}! {x+4},{32+x*0.05}! {x},{48+x*0.06}!', 'bone:c0bca0', t=7, b=2) for x in range(4, 86, 9)]; P('~-26,44! 0,38 26,44! 24,60 0,66 -24,60', HOG, t=6, b=4); X('torso', 72, 126, HO, t=3, b=2, **LF); pl('~-22,70! 0,64 22,70! 20,98 0,106! -20,98', 'gold:6c6420', 'gold:a89c3c', 8, 5, 2.6); [ln(q, 4, HK) for q in ('~22,74 50,80 84,70', '~20,98 50,104 84,96')]
    with sleeves(): X('arm', -4, 42, HO, t=3, b=3); pl('~2,0! 37,-4 72,0! 68,18 37,28! 6,18', 'leather:5c5420', HK, 6, 5, 2.6); X('arm', 36, 46, 'leather:3c3818', t=4, b=2); I('-73,37 73,37', 2, 'bone:8c8460')
    co(HO, 'leather:7c6c2c')
    with robe(wide=0.085):
        X('skirt', -4, 134, HO, t=2, pat=('drake', 22, 20)); [ln(f'~-200,{y} -110,{y+8} -60,{y}', 4, HK) for y in (24, 48, 72, 96)]; [ln(f'~200,{y} 110,{y+8} 60,{y}', 4, HK) for y in (24, 48, 72, 96)]; P('~-44,-4! 44,-4! 58,60 62,134! -62,134! -58,60', 'leather:3c3818', t=3, b=3); [pl(f'~-36,{y}! 0,{y+12} 36,{y}! 34,{y+20}! 0,{y+36}! -34,{y+20}!', HOG if i % 2 == 0 else 'leather:6c6424', HK, 5, 4, 3) for i, y in enumerate((2, 28, 54))]; P('~-24,88! 0,98 24,88! 28,126! -28,126!', HOG, t=5, b=3); [I2(q, 3, 'leather:6c6424') for q in ('~40,60 46,96 44,126',)]; X('skirt', 124, 134, HK, t=6, b=3); X('skirt', -4, 6, HK, t=6, b=3)
    with br('leather:332e33', 'steel:c8c5c5'): [P(f'~{x-6},{102}! {x+6},{102}! {x+1},{76}!', 'bone:c3ab8a', t=6, b=2.5) for x in range(-64, 73, 17)]; I('-73,88 73,88', 2.4, 'leather:141014')   # Vambraces of Ending
    with gl('leather:312b22', 'leather:61594b', back='leather:443c30'): [ln(f'~{x},100 {x+7},84 {x+1},72', 2.4, 'steel:b8b4a5') for x in range(-66, 66, 16)]; [ln(q, 2.2, 'steel:b8b4a5') for q in ('~14,124 37,112 60,124',)]; lace(-36, 70, 100, 7, 'bone:b8b4a5', 3)   # Handguards of Rapid Pursuit
    barbs('leather:3d301a', 'bone:bec380', 'leather:aca282')   # Belt of Primal Majesty
    WS, WG = 'leather:824e30', 'gold:c59e24'
    with hp(WS, WG, band='leather:c6822b'): X('torso', 126, 178, WS, t=3, b=1, pat=('drake', 13, 14)); cod('leather:c6822b', WG, 128, 170, 18); [ln(q, 3, WG) for q in ('~24,132 50,140 96,130', '~24,150 54,158 96,148')]   # Leggings of the Winged Serpent
    with lg(WS, WG): X('leg', -4, 82, WS, t=2, b=1, pat=('drake', 13, 14)); [P2(f'~{s},{y}! {s+22},{y-10}! {s+16},{y+6}!', WG, t=6, b=2) for s in (14,) for y in (10, 24, 38)]; knee('leather:c6822b', WG, 58)
    wavecuffs('leather:341014', 'leather:501c24', 'leather:7c7474')   # Edgewalker Longboots

with suit('leather115', 'rogue'):
    akilzon()   # Feathers of Akil'zon
    LS, LV, LM = 'leather:20202a', 'leather:2a2444', 'steel:7c8494'
    with ch(LS, 'leather:44405c', LS, LV):   # Tunic of the Limber Stalker: a chain, a pearl in steel, two pale claws
        P2('~0,-4! 104,-4! 104,20! 70,26 30,34 0,28!', 'leather:2c2c36', t=6, b=4); [S2(q, 8, 0.45, 0.45) for q in ('~10,10 40,14 80,2', '~6,20 40,24 84,12')]; [O(x, 20 + 14 * (1 - (x / 56) ** 2), 3.4, 'steel:8c8c9c') for x in range(-56, 60, 7)]; pl('~-13,30! 0,36 13,30! 16,50 0,82! -16,50', 'steel:646c80', LM, 9, 4, 2.6); O(0, 50, 6, 'bone:d8c0a0', set='steel:3c404c', ry=9); [ln(f'~{s*24},38 {s*34},54 {s*18},76', 5, 'bone:a8a4b4') for s in (1, -1)]; [ln(q, 2.6, 'leather:44405c') for q in ('~16,40 40,30 76,40', '~8,84 36,74 50,54 80,56', '~6,96 40,88 78,78')]; pl('~-26,98! 0,108 26,98! 18,118 0,126! -18,118', 'leather:3a3658', LM, 7, 3)
    with sleeves(): X('arm', -4, 34, 'leather:24242e', t=3, b=4); [S(q, 9) for q in ('~10,8 34,20 64,6', '~8,26 40,32 66,24')]; X('arm', 32, 52, LV, t=4, b=3); [I(f'~-73,{y} 37,{y+5} 73,{y}', 2, 'leather:5c5484') for y in (36, 42, 48)]
    with collar(lean=0.10, root=8): P('~-200,-24! 0,-12 200,-24! 200,14! -200,14!', 'leather:2c2c36', t=5, b=4); [S(f'~-190,{y} 0,{y+6} 190,{y}', 7, 0.5, 0.5) for y in (-14, -4)]
    with bracers(off=0.022, flare=[(56, 0.045), (80, 0.02), (112, 0.004)]): X('fore', 62, 109, 'cloth:a01c14', t=3, b=3); X('fore', 60, 80, 'leather:3c1410', t=4, b=2); [ln(q, 2.6, 'steel:2c4438') for x in (37, -10, -57) for q in (f'~{x-14},64 {x},76 {x+14},64', f'~{x},68 {x-10},80 {x},88 {x+10},80 {x},68')]; rim('fore', 58, 63, 'steel:24382c'); P('24,92 50,92 50,103 24,103', 'cloth:c42c1c', t=6, b=2.5)   # Deadly Cuffs
    with gl('leather:2c1c14', None, 'leather:2a1e18', 'leather:0c0806', GCUFF, y=58): rim('hand', 57, 64, 'steel:343c38', 7); [pl(f'~{x-12},68! {x+12},68! {x+9},84! {x-9},84!', 'leather:4c2814', 'steel:3c4440', 6, 3) for x in (37, 6, -26, -58)]; [I(f'~-73,{y} 37,{y+6} 73,{y}', 2.6, 'steel:3c4440') for y in (90, 98)]; pl('~14,110! 37,104 60,110! 54,126 37,134! 20,126', 'leather:54281a', 'steel:3c4440', 6, 4); [O(x, 116, 2.6, 'steel:8c8c84') for x in (28, 46)]   # Gloves of Northern Lordaeron
    barbs('leather:3d301a', 'bone:bec380', 'leather:aca282')   # Sharp-Barbed Leather Belt
    SW, SWR = 'leather:2a1c18', 'leather:4c1c14'
    with hp(SW, 'leather:4c3830', band='leather:241814'): X('torso', 128, 178, SW, t=3, b=1, pat=('drake', 16, 16)); [P2(f'~{x},130! {x+7},130! {x-4+i*4},{158-i*4}!', 'bone:8c8078' if i % 2 else 'leather:3c2c28', t=6, b=2) for i, x in enumerate((34, 44, 54, 64))]; P2('~30,158! 58,162! 50,178! 30,178!', SWR, t=4, b=3)   # Shaggy Wyrmleather Leggings
    with lg(SW, 'leather:3c2c28'): P('~-32,0! -10,6! -14,34! -32,40!', SWR, t=4, b=3); [pl(f'~{4+i%2*3},{y}! 24,{y-6} 46,{y}! 40,{y+14} 24,{y+20}! 8,{y+14}', 'leather:38241c', 'leather:54443c', 5, 4) for i, y in enumerate((2, 18, 34, 50, 66))]; [I(q, 2, 'leather:54443c') for q in ('~-30,50 -14,60 -24,84',)]
    with bt('leather:31292f', 'steel:8a9483', 'leather:4c4048', CUFF): [ln(q, 3, 'steel:8a9483') for q in ('~-20,60 0,72 20,60', '~-20,76 0,88 20,76')]; P('~-7,84 0,76 7,84 0,98', 'crystal:ab9e98', t=6, b=2); toe('leather:4c4048', 132, 4); I('~-44,136 0,130 44,136', 2, 'steel:ab9e98')   # Glider's Boots

with suit('leather116', 'rogue'):
    vehemence()   # Shoulderpads of Vehemence
    CF, CFG = 'leather:403c1c', 'bone:a6ac53'
    with ch(CF, CFG, CF, 'leather:2c2a14'):   # Cuirass of Calamitous Fate: a serpent coiled on ringed hide
        P2('~4,10! 40,4 78,12! 84,46 60,62 4,68!', 'leather:565028', t=5, b=5, dome=True, pat=('drake', 13, 13)); ln('~0,24 22,32 30,48 10,60 -20,64 -34,80 -16,94 14,96 34,106 20,120', 8, CFG); P('~-14,14! 0,8 14,14! 10,28 0,34! -10,28', CFG, t=11, b=4, dome=True); [O(s * 5, 20, 2, 'glow:f0a010', set='black') for s in (1, -1)]; [I(f'{s*2},33 {s*3},41', 1.6, 'cloth:8c2414') for s in (1, -1)]; [ln(q, 3, 'leather:7e7533') for q in ('~48,72 76,66', '~50,88 76,82', '~48,104 74,98')]
    sl(CF, 'leather:7e7533'); co('leather:7e7533', CFG)
    with br('leather:765d31', 'leather:946c77'): zig(74, 12, 'cloth:4c3818', 22, -73, 73, 4, t=4, pat=('fur', 6)); [(O(x, 94, 5, 'bone:e0dbc0', ry=4), [O(x + d, 87 - abs(d) * -0.1, 1.8, 'bone:e0dbc0') for d in (-5, 0, 5)]) for x in (37, -10, -56)]   # Armbands of the Bear Spirit: a paw
    with gl('leather:241e1c', None, 'leather:2c2624', 'leather:0c0a08', GDRUM, y=59): X('hand', 58, 68, 'leather:3c3430', t=6, b=3); zig(68, 9, 'cloth:5c5450', 11, -73, 73, 5, t=5); [P(f'{x-7},{y-2} {x+7},{y-2} {x+7},{y+3} {x-7},{y+3}', 'leather:4c1c20', t=6, b=1.5) for y in (74, 84) for x in (20, -34)]; X('hand', 96, 106, 'leather:1a1614', t=6, b=3); pl('~14,112! 37,106 60,112! 50,130 24,130', 'leather:342c28', 'leather:6c6058', 6, 4); zig(130, 8, 'cloth:6c645c', 9, -10, 70, 4, t=4)   # Carpal Tunnelers
    with wb('leather:31362e', 'steel:a9b0a3', w=4): [(P(f'{s*x-10},{130} {s*x},{112} {s*x+10},{130}', 'cloth:86a568', t=6, b=4), I(f'{s*x},113 {s*x},129', 1.6, 'cloth:b8d898')) for x in (32, 58, 84, 110, 136, 162, 188) for s in (1, -1)]; pl('0,106 18,121 0,136 -18,121', 'steel:a9b0a3', 'steel:dce0d8', 9, 7); O(0, 121, 4, 'gem:5cb03c', set='leather:31362e')   # Pyramid Embossed Belt
    HL, HB = 'leather:233343', 'cloth:4ca1be'
    with hp(HL, 'steel:667370', band='steel:667370'): P('~-20,126! 20,126! 16,172 0,178 -16,172', HB, t=5, b=2.5); I('~-19,128 -15,171 0,176 15,171 19,128', 2, 'steel:98a4a0'); P('0,138 6,148 0,160 -6,148', 'steel:98a4a0', t=8, b=2); [ln(q, 3, HB) for q in ('~32,132 60,144 98,132', '~32,146 60,158 98,146')]   # Leggings of the Honored
    with lg(HL, 'steel:667370'): [ln(q, 3, HB) for q in ('~-30,2 6,14 44,2', '~-30,16 6,28 44,16')]; knee('steel:667370', HB, 56); X('leg', 74, 80, HB, t=3, b=2)
    with bt('leather:908571', 'leather:c4a86b', 'leather:545452', [(46, 0.05), (62, 0.04), (72, 0.006), (150, 0)], (46, 66)): [X('boot', y, y + 6, 'leather:545452', t=4, b=2.5) for y in (80, 100)]; [buckle(14, y + 3, 6, 5, 'gold:c4a86b') for y in (80, 100)]; toe('leather:6c6454', 134, 3)   # Rapscallion Boots

with suit('leather117', 'rogue'):
    spinneret()   # Spinneret Epaulets
    IV, IB = 'leather:44281a', 'steel:2c3434'
    with ch(IV, 'leather:6c4428', IV, IV):   # Insect Vestments: a long coat buckled up the front, studded
        P2('~8,40! 24,40! 26,124! 8,124!', 'leather:382014', t=4, b=3); [(P(f'-34,{y} 34,{y} 34,{y+6} -34,{y+6}', IB, t=6, b=2), P(f'-7,{y-3} 7,{y-3} 7,{y+9} -7,{y+9}', 'steel:b0a89c', t=8, b=2), P(f'-3.5,{y} 3.5,{y} 3.5,{y+6} -3.5,{y+6}', 'leather:2c1810', t=9, b=1)) for y in (44, 64, 84, 104)]; [ln(q, 3, IB) for q in ('~36,40 44,80 40,122', '~60,46 62,80 60,120')]; [O2(x, y, 2, 'copper:a87850') for x in (52, 72) for y in (60, 76, 92, 108)]; P2('~0,14! 20,34 54,40 104,30! 104,-4! 0,-4!', 'leather:5c3820', t=7, b=5); I2('~2,16 20,35 54,41 104,31', 3, IB); [S2(q, 9) for q in ('~10,8 40,22 90,14',)]
    with collar(lean=0.16, root=8): P('~-200,-18! 0,-8 200,-18! 200,14! -200,14!', 'leather:5c3820', t=5, b=4); I('~-200,-15 0,-5 200,-15', 2.4, IB)
    with gown(flare=[(0, 0.014), (55, 0.012), (100, 0.016), (115, 0.016)]): X('gown', -4, 112, IV, t=2); [ln(f'~-73,{y} 37,{y+8} 73,{y}', 3, IB) for y in (34, 56, 78, 100)]; [O(x, y, 2, 'copper:a87850') for y in (46, 68, 90) for x in (10, 37, 64, -20, -50)]
    with robe(wide=0.07):
        X('skirt', -4, 134, IV, t=2); [(ln(f'~{s*200},{y} {s*110},{y+10} {s*30},{y}', 3.4, IB), [O(s * x, y + 14, 2.2, 'copper:a87850') for x in range(40, 200, 20)]) for y in (8, 30, 52, 74, 96) for s in (1, -1)]; P('~-6,-4! 6,-4! 14,134! -14,134!', 'leather:1c100c', t=3, b=2); [P2(f'~{6},-4! 18,-4! 28,134! 14,134!', 'leather:54301c', t=5, b=3)]; X('skirt', 124, 134, IB, t=6, b=3); X('skirt', -4, 8, IB, t=6, b=3); [O(x, 2, 2.6, 'steel:b0a89c') for x in range(-190, 200, 20)]
    with br('leather:4d3023', 'leather:a4815b'): [P(f'~{x-5},{76}! {x+5},{76}! {x},{100}!', m, t=5 + i % 2, b=2) for i, (x, m) in enumerate((x, 'bone:d8cdb9' if k % 2 else 'cloth:a4442c') for k, x in enumerate(range(-66, 73, 11)))]   # Amani'shi Bracers
    with gl('cloth:7c1c14', None, 'cloth:5c1c30', 'leather:2c0a08', GDRUM, y=59): X('hand', 58, 72, 'leather:b06450', t=7, b=4); I('-73,60 73,60', 2, 'leather:d8a088'); [ln(f'~{x-8},82 {x},76 {x+8},82 {x},88', 2, 'copper:a85c30') for x in range(-58, 73, 22)]; X('hand', 90, 97, 'gold:a8682c', t=5, b=2); [P(f'~{37+math.cos(a)*13-5*abs(math.sin(a)):.0f},{114+math.sin(a)*13-5*abs(math.cos(a)):.0f} {37+math.cos(a)*18:.0f},{114+math.sin(a)*18:.0f} {37+math.cos(a)*13+5*abs(math.sin(a)):.0f},{114+math.sin(a)*13+5*abs(math.cos(a)):.0f} {37+math.cos(a)*6:.0f},{114+math.sin(a)*6:.0f}', 'glow:e0581c', t=7, b=2) for a in [k * math.pi / 3 for k in range(6)]]; O(37, 114, 5, 'gold:f0c060')   # Handguards of Potent Cures
    with wb('cloth:7e3b09', None): [S(q, 7, 0.4, 0.45) for q in ('~-200,114 -60,118 0,112 60,118 200,114', '~-200,122 -80,126 0,120 80,126 200,122', '~-200,130 0,130 200,130')]; [I(f'-200,{y} 200,{y}', 2.4, 'gold:c0942a') for y in (109, 133)]; P('~-18,107! 4,110 14,118! 8,134 -10,138! -20,124', 'cloth:ce7d15', t=9, b=5, dome=True); P('~-8,132! 8,132! 14,142! 2,141 -10,142!', 'cloth:ce7d15', t=8, b=2); [S(q, 5) for q in ('~-12,114 0,122 -4,134',)]   # Sash of Blood Removal
    PL, PB = 'leather:5c5c74', 'gold:7c602c'
    with hp(PL, PB, band=PB): pl('~-26,126! 26,126! 22,150 0,172! -22,150', 'gold:6c5424', 'gold:b08c48', 6, 4); [I(q, 2, 'gold:3c2c10') for q in ('-12,130 0,142 12,130', '-14,142 0,154 14,142', '0,128 0,166')]; [ln(q, 2, 'leather:8c8ca8') for q in ('~34,130 50,150 44,174', '~90,130 76,150 82,176')]; P2('~46,164! 90,158! 100,178! 46,178!', PB, t=5, b=3)   # Plague-Soaked Leather Leggings
    with lg(PL): P('~-30,-2! 46,-6! 46,8! -26,14!', PB, t=5, b=3); [S(q, 8) for q in ('~-10,18 -4,32 -14,44',)]; pl('~-22,46! 6,34 34,46! 32,68 6,82! -20,68', PB, 'gold:b08c48', 7, 4, 2.6); P('~0,48! 6,42 12,48! 16,62 6,72! -4,62', 'glow:70e020', t=8, b=2); I('-26,42 38,42', 2.4, 'gold:b08c48')
    with bt('leather:241814', None, None, [(36, 0.05), (56, 0.085), (64, 0.08), (70, 0.012), (100, 0.002), (150, 0)], (36, 40), 'leather:16200c'):   # Orca-Hide Boots: skirts of green leaves
        for y in (36, 44, 52): zig(y + 8, 12, 'cloth:2c4c0c' if y != 44 else 'cloth:3c6410', 12, -66, 66, 10, seed=y, t=4 + (52 - y) / 8, b=2)
        X('boot', 34, 44, 'cloth:3c6410', t=8, b=3); X('boot', 66, 72, 'leather:4c2c1c', t=5, b=3); [ln(q, 4, 'leather:4c3424') for q in ('~-44,78 0,88 44,78', '~-44,92 0,100 44,92', '~-44,106 0,112 44,106')]; toe('leather:2c1c14', 134, 3)
