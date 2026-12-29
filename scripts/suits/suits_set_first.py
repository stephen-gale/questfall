# The classes' own sets, Tiers 0 and 0.5, each piece drawn after WoW's own model of it (pictures.txt). WoW gave each pair one shape in two paints: so a function a
# class, called twice, with what differs between them said in it. Numbers: plate 200 the Warrior's, 220 the Paladin's; which tier's is which, SET_SHEETS in armourSkins.ts.
from bosskit import *
def openhelm(m, e, brow=104, cheek=52, chin=236, nape=232, x0=74, lip=6, **k):
    """An open helm: the crown, the sides and nape, the face bare between two cheek guards, all in an edge."""
    X('head', -4, brow + 6, m, t=2, b=2, **k); P2(f'~{x0+14},{brow}! 304,{brow}! 304,{nape}! 200,{nape} 130,{nape+4}! {cheek+20},{chin-8} {cheek},{chin}! {cheek+4},196 {x0+6},160 {x0+10},{brow+14}!', m, t=2.5, b=3, **k)
    P2(f'~{x0+10},{brow+8}! {x0+6},160 {cheek+4},196 {cheek},{chin}! {cheek+lip+3},{chin-10}! {cheek+lip+4},200 {x0+lip+8},162 {x0+lip+12},{brow+8}!', e, t=6, b=2.5)
    P2(f'~304,{nape-lip}! 200,{nape-lip} 130,{nape+4-lip}! {cheek+4},{chin-lip-6} {cheek},{chin}! {cheek+20},{chin-6} 130,{nape+4}! 200,{nape} 304,{nape}!', e, t=5, b=2.5)

def valor(n, m, e, hi, stone, wear, cuff, blue):
    with suit(n, 'knight'):
        with helm(bulge=CAP(0.03, 10)):   # Helm of Valor: a diamond on the brow, tall hooked wings
            openhelm(m, e, 100, 40, 250, 236, 66, 9); [S2(q, 9, 0.4, 0.4) for q in ('~120,130 150,180 130,220', '~40,10 90,50 130,90')]; P2('~96,150! 130,140 200,144 200,154 130,152 96,162!', wear, t=5, b=3)
            P2('~0,20! 40,66 74,104 96,132! 60,128 34,140 0,160!', e, t=8, b=4); I2('~3,24 42,70 76,106 94,130', 2, hi); I2('~2,157 34,137 60,125 90,129', 2, D(e, 0.5)); P2('~0,52! 40,96! 0,134!', D(e, 0.62), t=9, b=2); P2('~0,62! 32,96! 0,126!', m, t=10, b=3); P2('~0,74! 22,96! 0,114!', stone, t=13, b=5); I2('0,76 20,96 0,112', 1.6, 'steel:e8ecf4')
        horn('0.40,1.62,0.10 0.45,1.80,0.08 0.46,2.02,0.04 0.44,2.24,0.02 0.40,2.30,0.03', [0.10, 0.085, 0.055, 0.045, 0.03], e, flat=0.35, sides=6); horn('0.40,2.29,0.03 0.36,2.27,0.06 0.36,2.20,0.08', [0.03, 0.03, 0.02], e, flat=0.6, sides=6); horn('0.455,1.70,0.115 0.475,1.88,0.09 0.475,2.08,0.06', [0.045, 0.045, 0.012], m, flat=0.4, sides=5)
        gd = lambda q, w=9: (ln(q, w, e, 2.4), I(q, w * 0.28, hi)) # Spaulders of Valor: a smooth round of steel set with studs, a broad gold rim swept up at the neck and down to a point before and behind, a second plate below it; the right one's torn into hooks
        with form(ar(0.40, 1.24, 1.03, 0.20, 0.03), ar(0.52, 1.24, 1.02, 0.22, 0.03), ar(0.62, 1.14, 0.97, 0.21, 0.02)): P('~-50,0! 50,0! 50,70! 24,60 0,84! -24,60 -50,70!', D(m, 0.9), t=5, b=5); [gd(q, 10) for q in ('~-48,68 -24,59 0,80 24,59 48,68',)]; S('~-40,38 0,46 40,38', 9)
        with form(ar(0.17, 1.44, 1.05, 0.20, 0.06, sq=0.8), ar(0.30, 1.49, 1.06, 0.235, 0.05, sq=0.72), ar(0.45, 1.41, 1.10, 0.235, 0.03, sq=0.75), ar(0.60, 1.24, 1.12, 0.20, 0.0), rise=0.7): P('~-50,0! 50,0! 50,80! -50,80!', m, t=5, b=6, dome=True); [S(q, 6, 0.4, 0.4) for q in ('~-30,20 -10,28 8,22', '~16,52 28,44 34,56', '~-34,60 -20,50')]; I('~-12,36 -4,40 6,37 14,42', 1.3, D(m, 0.5)); gd('~-50,5 0,5 50,5', 13); gd('~-45,0 -45,80', 11); gd('~45,0 45,80', 11); gd('~-50,75 0,73 50,75', 12)
        [horn(f'{x},{y},{z} {x+dx},{y+dy},{z*1.12}', [0.034, 0.036, 0.024, 0.003], e, slot='shoulders', on='pad', sides=8, rings=6) for x, y, z, dx, dy in ((0.30, 1.47, 0.0, 0.0, 0.055), (0.44, 1.39, 0.0, 0.02, 0.05), (0.33, 1.40, 0.14, 0.01, 0.045), (0.33, 1.40, -0.14, 0.01, 0.045), (0.46, 1.29, 0.17, 0.02, 0.03), (0.46, 1.29, -0.17, 0.02, 0.03))]
        with ch(m, e, None, D(m, 0.8)):   # Breastplate of Valor: a breast in two plates under a diamond, a stone in a ring at each side of the belly
            P2('~5,28! 24,18 62,16! 76,30 82,48 70,64! 40,72 12,64 5,50!', D(m, 1.25), t=5, b=6); P2('~4,76! 30,82 62,74! 66,96 60,122! 4,122!', D(m, 1.1), t=4, b=5); [S2(q, 7, 0.4, 0.4) for q in ('~22,34 44,28 66,36', '~14,92 20,108 16,120')]
            if blue: [ln(q, 2.6, blue, 0) for q in ('~18,36 34,26 58,34 64,50 48,46 40,56 26,50', '~14,88 26,96 22,112', '~44,84 50,98 40,112')]
            ln('~0,64 14,62 40,74 72,66 86,48 80,28 64,14 24,16 4,30', 3.2, e); ln('~72,66 64,86 74,104 66,122', 2.8, e); ln('~0,70 0,122', 3, e); ln('~4,12 40,4 88,-4', 2.6, e); P2('~0,8! 18,26 14,34 0,60!', e, t=8, b=3); P2('~0,17! 11,28 0,46!', stone, t=10, b=3); [(O2(56, 101, 11, e, ry=13), O2(56, 101, 7, 'gem:8c9488' if not blue else 'gold:ffd890', set='black:14100c', ry=9))]; P2('~84,10! 106,14 112,60 100,120! 84,120! 90,70', D(m, 0.8), t=3, b=3); ln('~88,10 96,60 86,120', 2.2, e)
        with sleeves(): X('arm', -4, 46, m, t=2); S('~18,14 40,10 58,18', 8, 0.35, 0.4); [P(f'~-73,{y}! 0,{y+2} 37,{y+8} 73,{y}! 73,{y+7}! 37,{y+16} 0,{y+9} -73,{y+7}!', e, t=6, b=3) for y in (26, 40)]; I('~-73,34 0,36 37,43 73,34', 2.4, D(m, 0.6))
        co(m, e)
        with br(m, e, w=6):   # Bracers of Valor: a shield's plate over scrolls
            pl('~14,66! 60,66! 64,78 58,92 37,98! 16,92 10,78', D(m, 1.2), e, 6, 6, 2.6); [l1(q, 2.2, e) for q in ('~8,96 20,90 30,102', '~66,96 54,90 44,102', '~-40,68 -52,86 -40,104')]
            if blue: l1('~26,74 40,84 52,74', 1.8, blue)
        with gl(D(m, 0.9), None, wear if blue else D(e, 0.75), 'black:0c0c10', [(60, 0.05), (74, 0.046), (80, 0.014), (94, 0.014), (99, 0.03), (106, 0.024), (112, 0.002), (170, 0)]):   # Gauntlets of Valor: two riveted gold rings, V's between
            X('hand', 77, 96, D(m, 0.7), t=4, b=2); [l1(q, 2.4, e) for q in ('~10,79 37,91 64,79', '~18,95 37,86 56,95', '~-56,80 -36,92 -16,80')]; rim('hand', 60, 77, wear if blue else e, 8, 1.25); rim('hand', 95, 107, wear if blue else e, 7, 1.25); [O(x, 68, 4.4, hi) for x in (-56, -18, 18, 56)]; [O(x, 101, 3.2, hi) for x in (-56, -18, 18, 56)]; P('~22,116 40,112 54,118 50,130 36,134 24,128', e, t=5, b=4, dome=True); [P(f'~{x-6},142 {x},138 {x+6},142 {x+5},151 {x-5},151', e, t=4, b=3) for x in (2, 25, 48)]
        with wb(D(m, 0.6), e, (104, 138), 6):   # Belt of Valor: curling gold leaves round a blue drop
            [(P2(f'~{x},{112}! {x+16},108 {x+30},114 {x+34},124 {x+22},130 {x+14},122! {x+20},120 {x+18},115 {x+6},118!', e, t=7, b=3), I2(f'~{x+3},113 {x+16},110 {x+28},115 {x+31},124', 1.6, hi), P2(f'~{x+6},133! {x+16},124 {x+34},134!', D(e, 0.7), t=5, b=3)) for x in (16, 58, 100, 142)]; P('~-20,106! 0,112 20,106! 14,124 0,140! -14,124', e, t=9, b=4); P('~-9,112! 0,117 9,112! 6,124 0,132! -6,124', 'gem:4a6ab8', t=11, b=4)
        with hp(m, e, band=e):   # Legplates of Valor: a shield at the fork, bands under the knee and over it
            pl('~-40,128! 40,128! 30,150 0,176! -30,150', D(m, 1.2), e, 7, 5, 3); P2('~50,128! 104,128! 108,150 70,176! 40,170!', D(m, 0.95), t=4, b=4); ln('~46,128 60,150 100,166', 2.4, e)
        with lg(m, e):
            pl('~-30,-4! 36,-4! 40,20 24,30 -20,30', D(m, 1.15), None, 4, 5); ln('~8,-4 14,14 10,30', 2.4, e) if 0 else l1('~10,-4 14,14 8,30', 2.4, e); rim('leg', 30, 40, e, 7); P('-6,31 6,31 5,39 -5,39', hi, t=9, b=2); pl('~0,42! 10,54 0,70! -10,54', D(m, 1.4), e, 7, 4, 2.6); P('~-66,68! -30,64 0,72 30,64 66,68! 66,76! 30,73 0,80 -30,73 -66,76!', wear if blue else D(e, 0.8), t=6, b=3); l1('0,80 0,88', 2.4, e)
        with bt(m, e, wear if blue else D(e, 0.8), [(40, 0.05), (52, 0.062), (62, 0.05), (84, 0.022), (92, 0.026), (99, 0.004), (150, 0)], (40, 60)):   # Boots of Valor: a wide studded cuff, a splayed ridge down the shin, a band at the ankle
            I('-66,58 66,58', 2.6, hi); O(0, 50, 5.2, hi); [O2(33, 50, 4, e)]; pl('~-9,60! 9,60! 6,86 -6,86', e, None, 7, 3); [l1(q, 2.6, e) for q in ('~22,62 16,76 14,88', '~-22,62 -16,76 -14,88', '~38,62 32,76 30,88', '~-38,62 -32,76 -30,88')]; rim('boot', 85, 98, wear if blue else D(e, 0.85), 8); P('~-7,84! 0,81 7,84! 7,96! -7,96!', hi, t=10, b=3); lame(106, wear if blue else e, 5, 8); lame(117, D(m, 1.2), 4, 9); toe(D(m, 1.1), 130, 6); I2('~40,100 46,112 40,126', 2.2, e)
valor('plate200', 'steel:4a4854', 'gold:b88a28', 'gold:ecc860', 'steel:c4c8dc', 'gold:b88a28', None, None)
valor('plate201', 'steel:26467e', 'gold:c07828', 'gold:f4c070', 'steel:c4d0ec', 'copper:8c4418', None, 'steel:9cbce8')

def lion(x, y, s, m, hi):
    """A lion's face in metal, its mane round it."""
    P(f'~{x},{y-20*s} {x+13*s},{y-17*s} {x+21*s},{y-4*s} {x+15*s},{y+12*s} {x},{y+24*s}! {x-15*s},{y+12*s} {x-21*s},{y-4*s} {x-13*s},{y-17*s}', m, t=8, b=5); k = 'black:3a1c08' if 'gold' in m else 'black:2a2830'
    for q in (1, -1):
        f = lambda *p: '~' + ' '.join(f'{x+q*a*s:.1f},{y+b*s:.1f}' for a, b in p)
        [I(f(*p), w * s, c) for p, w, c in ((((3, -15), (12, -11), (17, -2), (13, 8)), 2.2, hi), (((2, -8), (7, -9), (13, -5)), 2.4, k), (((4, -2), (8, -4), (12, -2)), 2.6, k), (((1.5, -4), (3, 2), (4, 6)), 1.6, k), (((0, 9), (4, 8), (9, 11)), 1.8, k), (((17, -10), (22, -1), (17, 9)), 1.4, D(m, 0.5)), (((3, 15), (7, 15), (10, 10)), 1.6, hi), (((4, -12), (9, -13)), 2.0, hi))]
    P(f'~{x-4*s},{y+3*s} {x},{y+1*s} {x+4*s},{y+3*s} {x},{y+8*s}', k, t=9, b=1); I(f'{x},{y-10*s} {x},{y+1*s}', 2.2 * s, hi)
def lightforge(n, m, e, hi, cl, un, tr, rib):
    """m the metal, e its edges, cl the cloth, un what's under, tr the straps; rib: Soulforge's filigree."""
    fil = (lambda *qs: [ln(q, 2.2, e) for q in qs]) if rib else (lambda *qs: None)
    with suit(n, 'knight'):
        with helm(bulge=lambda x, y: 0.05 * np.exp(-((y - 62) / 34) ** 2)):   # Lightforge Helm: a crown of a band with a long ruby, over a hood
            X('head', -4, 100, cl, t=2, b=2); P2('~66,96! 304,96! 304,262! 0,276! 0,250! 40,234 66,196! 78,150 74,110!', cl, t=2.5, b=3); I2('~1,252 40,236 67,197 79,150 75,110', 3, D(cl, 1.5)); [S2(q, 9, 0.45, 0.35) for q in ('~110,140 124,190 100,230', '~160,140 180,200 170,250', '~230,130 240,200 230,250')]
            X('head', 66, 94, D(cl, 0.85), t=5, b=2); rim('head', 92, 108, m if not rib else e, 9, 1.4); zig(62, -22, m if not rib else e, 8, -294, 294, 16, 2, t=8, b=3); P2('~0,34! 34,58 70,50 100,40! 100,62 70,72 34,76 0,60!', m if not rib else e, t=9, b=3); I2('~3,38 35,61 70,54 98,45', 2, hi); I2('~2,58 34,73 70,69 98,60', 1.8, D(e, 0.5)); P('-16,58! 16,58! 16,138! -16,138!', m if not rib else e, t=11, b=4); P('~-9,64! 0,60 9,64! 9,132! -9,132!', 'gem:d81408', t=13, b=5); P2('~84,96! 100,96! 104,150 92,162!', m if not rib else e, t=7, b=3)
        with pads(start=42, end=-56, long=0.37, wide=0.40, arch=0.18):   # Lightforge Spaulders: a wing of gold, feather under feather, a tall fin by the neck
            for i, y in enumerate((92, 78, 64)): P(f'~-48,{y-26}! 48,{y-26}! 54,{y-2}! 30,{y+3} 0,{y+5} -30,{y+3} -54,{y-2}!', D(m, 0.72 + i * 0.1), t=5 + i, b=4); I(f'~-53,{y-3} 0,{y+3} 53,{y-3}', 2.6, e if rib else hi)
            P('~-50,-2 0,-6 50,-2! 53,30 52,50! 0,58 -52,50! -53,30', m, t=9, b=7); Z('~-28,8 28,8 28,32 -28,32', 1.35, 10); I('~-51,49 0,56 51,49', 3, e if rib else hi)
            if rib: [ln(q, 2.6, e) for q in ('~0,8 18,14 30,30 20,40 12,30 20,24', '~36,6 42,20 38,34', '~-2,48 14,46 30,50')]; [l1(q, 2.6, e) for q in ('~0,8 -18,14 -30,30 -20,40 -12,30',)]
        blade('-0.17,1.22 0.17,1.22 0.16,1.36 0.08,1.52 -0.04,1.66 -0.06,1.50 -0.15,1.38', e if rib else D(m, 1.2), slot='shoulders', on='upperarm.l', both=True, x=0.20, thick=0.022)
        with chest():   # Lightforge Breastplate: a lion on a cloth breast in a V of gold, gems at the shoulders
            X('torso', -4, 126, D(m, 0.72) if not rib else cl, t=2); P2('~14,122! 14,90 60,56 96,50! 104,80 96,122!', D(m, 0.8) if not rib else D(un, 1.2), t=3, b=4); [ln(q, 3, D(m, 1.1) if not rib else e) for q in ('~74,68 58,84 62,102 48,100 44,90', '~86,82 78,102 84,120', '~30,96 26,110 36,120 50,116')]; P('~-26,126! -22,84 0,100 22,84 26,126!', cl, t=4, b=3); S('~-8,100 -10,124', 7); S('~10,98 12,124', 7)
            P('~-112,2! 112,2! 100,36 60,52 0,98! -60,52 -100,36', cl, t=5, b=4); ln('~0,97 60,51 100,35 112,4', 3.6, e if rib else hi); P2('~70,8! 90,24 74,40! 56,24!', m if not rib else e, t=8, b=3); P2('~71,15! 82,25 73,33! 63,24!', 'gem:c02848' if not rib else 'gem:a03878', t=10, b=3); lion(0, 42, 1.3, m if not rib else 'steel:a8a8b0', hi); [S2(q, 7, 0.4, 0.35) for q in ('~20,10 48,16', '~40,62 60,48 86,40')]
            back(D(m, 0.9) if not rib else un, e, cl)
        with sleeves(): X('arm', -4, 46, un, t=2); [(P(f'~-20,{y-16}! 80,{y-16}! 73,{y} 37,{y+8} 0,{y}!', D(m, 0.8 + 0.12 * i), t=5 + i, b=4), I(f'~0,{y-1} 37,{y+7} 73,{y-1}', 2.2, e if rib else hi)) for i, y in enumerate((36, 24, 12))]
        co(cl, D(cl, 1.5), y=-14)
        if not rib:
            with br(cl, None):   # Lightforge Bracers: padded red cloth with a gold wing on the outside
                [S(f'-73,{y} 73,{y}', 6, 0.5, 0.35) for y in (74, 84, 94)]; pl('~8,72! 40,68 60,76! 66,90 50,108! 14,106! 26,90', m, hi, 7, 6, 2.4); [I(q, 2.2, D(m, 0.55)) for q in ('~26,78 46,80 54,92 44,102', '~34,86 44,90 40,98')]
        else:
            with br('steel:3c3a40', e, w=7): [pl(f'~{x-9},76! {x+9},76! {x+6},88 {x+9},99! {x-9},99! {x-6},88', un, e, 5, 4, 2) for x in (-54, -18, 18, 54)]; [P(f'~{x-6},64! {x+6},64! {x},76!', hi, t=8, b=3) for x in (-36, 0, 36)]
        with gl(cl if not rib else un, None, cl if not rib else un, 'black:180404', [(60, 0.055), (72, 0.05), (78, 0.02), (104, 0.008), (110, 0.002), (170, 0)]):   # Lightforge Gauntlets: a rolled cuff, two gold wings, gilt knuckles
            rim('hand', 59, 74, cl, 9, 1.3); [rim('hand', y, y + 6, tr, 5) for y in (80, 98)] if rib else [S(f'-73,{y} 73,{y}', 6, 0.5, 0.35) for y in (82, 92)]; pl('~6,76! 44,72 64,80! 68,94 54,106! 26,100 34,90', m if not rib else 'steel:9a9aa4', hi, 9, 6, 2.2); l1('~38,80 54,86 50,96', 2, D(m, 0.55) if not rib else un); pl('~10,104! 40,100 66,108! 60,124 38,132! 14,124 26,114', m if not rib else 'steel:9a9aa4', hi, 7, 5, 2); [P(f'~{x-7},138 {x},134 {x+7},138 {x+6},152 {x},156 {x-6},152', m if not rib else 'steel:9a9aa4', t=5, b=4) for x in (2, 25, 48)]
        with wb(D(m, 0.7) if not rib else 'steel:34343a', e if rib else D(m, 1.05), (105, 137), 6):   # Lightforge Belt: a lion for a buckle, lozenges
            [P(f'~{x-12},121 {x},115 {x+12},121 {x},127', D(m, 1.05) if not rib else 'steel:6c6c74', t=6, b=4) for x in (-184, -148, -112, -76, -42, 42, 76, 112, 148, 184)]; lion(0, 120, 1.0, m if not rib else 'steel:b4b4bc', hi)
        with hp(D(m, 0.75) if not rib else 'steel:5c5a62', hi if not rib else e, un):   # Lightforge Legplates: gilt cloth swept aside from a dark leg
            P('~-22,124! 22,124! 14,160 0,178! -14,160', tr if rib else D(m, 0.6), t=3, b=3); [P2(q, c, t=5 + i, b=4) for i, (q, c) in enumerate((('~6,122! 60,130 108,150! 108,178! 40,178! 20,150', cl), ('~8,118! 70,120 110,130! 110,152! 60,140 22,140', D(m, 0.9) if not rib else 'steel:7c7a82')))]; [I2(q, 2.4, hi) for q in ('~7,122 26,146 42,178', '~10,121 40,136 80,150 108,166', '~20,120 60,128 108,140')]
        with lg(un, None):
            P('~-6,-4! 66,-4! 66,46! 40,40 16,18', cl, t=5, b=4); l1('~-6,-4 16,18 40,40 66,46', 2.6, D(cl, 1.6)); P('~14,-4! 66,-4! 66,20! 40,14', D(m, 0.9) if not rib else 'steel:7c7a82', t=6, b=4); [S(q, 7, 0.4, 0.4) for q in ('~20,8 40,26 62,34',)]; P('~-66,30! -20,14! -16,22! -66,42!', tr if rib else D(m, 0.6), t=4, b=2); P('~-66,56! 0,62 66,56! 66,64! 0,70 -66,64!', tr if rib else D(m, 0.8), t=5, b=3); rim('leg', 82, 88, tr if rib else D(m, 0.8), 5)
        with bt(D(m, 0.62) if not rib else 'steel:605e60', None, D(m, 0.75) if not rib else 'steel:86868c', [(40, 0.045), (52, 0.058), (64, 0.045), (92, 0.012), (99, 0.003), (150, 0)], (40, 60), tr if rib else None):   # Lightforge Boots: a drop of gold on a wide cuff, plain polished plate
            I('-66,42 66,42', 2.4, hi); P('~-12,46! 0,42 12,46! 14,58 0,86! -14,58', D(m, 0.95) if not rib else 'steel:b0b0b8', t=9, b=4); P('~0,48 7,55 0,64 -7,55', hi, t=12, b=5); I('~-13,58 0,84 13,58', 2, hi); I('-66,60 66,60', 2, D(m, 0.4) if not rib else 'steel:3a383c'); l1('0,86 0,100', 2.4, hi) if rib else S('0,86 0,100', 8, 0.2, 0.5); [ln(q, 2.4, cl) for q in ('~18,66 26,80 20,92', '~32,64 38,80 30,94', '~48,66 50,80 42,92')] if rib else [S2(q, 7, 0.35, 0.4) for q in ('~24,66 28,80 22,94',)]
            P('~-40,104! 0,98 40,104! 46,130 0,124 -46,130', D(m, 0.75) if not rib else 'steel:86868c', t=5, b=4); I('~-44,129 0,123 44,129', 2, hi); toe(D(m, 0.66) if not rib else tr, 130, 5)
lightforge('plate220', 'gold:c8841c', 'gold:e8a828', 'gold:ffd050', 'cloth:8c0c10', 'cloth:3c1c3c', 'copper:8c4a1c', False)
lightforge('plate221', 'steel:54306c', 'steel:a4a4ac', 'steel:dcdce4', 'cloth:6c3068', 'cloth:38205a', 'copper:7c3814', True)
