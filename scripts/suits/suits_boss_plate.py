# The bosses' own plate (src/engine/bossArmour.ts), each piece drawn after WoW's own model of it (pictures.txt); eight of them a file, no suits.
from bosskit import *
from contextlib import contextmanager
from suits_set_warrior import edge, scr, BL, SP, flat, fp
from suits_set_paladin import tilt, around, air, sho, tusk, HEA
ONE = {0: {}, 1: dict(on='pad', both=False), -1: dict(on='pad.r', both=False)}   # (both shoulders, his left alone, his right alone)
@contextmanager
def sh(rows, m, e=None, a=16, side=0, top=((-50, 0), (50, 0)), foot=((50, 80), (-50, 80)), w=(9, 8, 12), seed=1, wear=22, z=1.3, dome=True, fold=0.28, st=None, **k):
    """A shoulder's plate, its rows as it's to stand on the man (tilt does the rest): painted all over with folds and wear, then its edge of e along the top, both ends and the foot, each as wide as w says (0: none), and studs last of all (st: where, how big, of what).
    top, foot: those edges' outlines, the first from the front to the back, the second from the back to the front."""
    with form(*tilt(rows, a), **{**dict(rise=0.6, thick=0.03), **ONE[side], **k}) as f:
        q = lambda pts_: ' '.join(f'{x},{y}!' for x, y in pts_)
        P('~' + q(top) + ' ' + q(foot), m, t=5, b=6, dome=dome); Z('~-22,10 22,10 24,48 -24,48', z, 10); [Z(v, 0.75, 7) for v in ('~-46,8 -36,8 -34,70 -46,70', '~46,8 36,8 34,70 46,70')]; [S(v, 6, fold, 0.25) for v in ('~-34,24 -12,18 8,26', '~12,54 26,46 36,56', '~-30,60 -18,52 -4,58')]; scr(-44, 6, 40, 72, m, wear, seed)
        yield f
        if e:
            r = lambda pts_, d, ax: ' '.join(f'{x+d*(ax == 0):.1f},{y+d*(ax == 1):.1f}' for x, y in pts_)
            w1 = w[1] * 0.55   # (the paint is drawn out long down a plate's front and back)
            if w[1]: [edge(f'{s*(50-w1*0.4):.1f},{y0} {s*(50-w1*0.4):.1f},{y1}', w1, e) for s, y0, y1 in ((-1, top[0][1], foot[-1][1]), (1, top[-1][1], foot[0][1]))]
            if w[0]: edge(r(top, w[0] * 0.4, 1), w[0], e)
            if w[2]: edge(r(foot, -w[2] * 0.4, 1), w[2], e)
        if st: rv(*st)
def rv(qs, r, m): [O(x, y, r, m, set='black:14100e') for x, y in qs]
def talon_pads(m, lip, trim, claw):
    """WoW's Dragonstalker's-kin of a pauldron: a double collar standing up by the neck, a dark plate sloping down past the arm, three great talons lying down it (before, outside, behind), a pointed lame under them."""
    with sh([ar(0.44, 1.24, 1.02, 0.26), ar(0.60, 1.12, 0.96, 0.30), ar(0.74, 1.00, 0.90, 0.25)], m, trim, top=((-50, 0), (50, 0)), foot=((50, 60), (24, 70), (0, 80), (-24, 70), (-50, 60)), w=(0, 0, 9), seed=4): pass
    with sh([ar(0.24, 1.54, 1.12, 0.27, sq=0.8), ar(0.42, 1.42, 1.10, 0.31, sq=0.8), ar(0.68, 1.15, 1.04, 0.29)], m, trim, step=(6, 7), foot=((50, 72), (30, 80), (10, 72), (0, 78), (-10, 72), (-30, 80), (-50, 72)), w=(0, 0, 6), seed=2, wear=30):
        for x in (-32, 0, 32): P(f'~{x-15},80! {x-15},44 {x},24! {x+15},44 {x+15},80!', D(m, 0.8), t=7, b=4); I(f'~{x-15},78 {x-15},44 {x},24 {x+15},44 {x+15},78', 2, D(m, 1.7)); rv([(x - 12, 62), (x + 12, 62)], 2.2, D(m, 2.0))
        I('~-49,16 0,12 49,16', 3, trim)
    for i, (t, b, y0, o0, o1) in enumerate(((1.58, 1.36, 0.29, 0.32, 0.44), (1.71, 1.46, 0.27, 0.27, 0.37))):
        with sh([ar(o0, t, 1.10, y0 + 0.01, -0.08, sq=0.75), ar((o0 + o1) / 2, (t + b) / 2 + 0.03, 1.09, y0 + 0.03, -0.07, sq=0.75), ar(o1, b, 1.08, y0 + 0.04, -0.06, sq=0.75)], lip, None, seed=5 + i, thick=0.035, wear=8, z=1.1, dome=False, fold=0, step=(6, 9)): [l1(f'-50,{y} 50,{y}', 4, trim) for y in ((12, 60) if i else (60,))]; I('-50,3 50,3', 4, D(lip, 1.5)); I('-49,34 49,34', 2, D(lip, 0.5))
    for q, r in (('0.40,1.36,0 0.55,1.31,0 0.70,1.20,0 0.90,1.00,0', (0.07, 0.115, 0.095, 0.004)), ('0.34,1.28,0.24 0.48,1.21,0.31 0.62,1.12,0.35 0.82,0.94,0.37', (0.05, 0.095, 0.08, 0.004)), ('0.34,1.28,-0.24 0.48,1.21,-0.31 0.62,1.12,-0.35 0.82,0.94,-0.37', (0.05, 0.095, 0.08, 0.004))): SP(sho(q), list(r), claw, sides=6, rings=6, flat=0.85)
with suit('plate100', 'knight'):
    with helm(bulge=CAP(0.03, 10)):   # Glitchbot Helm: a robot's, its lamps for eyes
        helmet('steel:5a3a32', 'steel:b8a48c', slit=4, e=9); P2('~0,146! 44,132 92,126! 88,112! 40,118 0,128!', 'steel:70386a', t=8, b=3); [ring(s_ * 44, 150, 15, 'steel:b8a48c', 4) for s_ in (1, -1)]; [O2(x, 104, 3, 'steel:d6c3b0') for x in (20, 50, 80, 116)]; [I2(f'{x},196 {x-3},240', 2.6, 'black') for x in (22, 38, 54)]; P2('~150,120! 210,118 210,190 150,192!', 'steel:70386a', t=6, b=4); ring(180, 154, 18, 'steel:b8a48c', 3.6); ring(-180, 154, 18, 'steel:b8a48c', 3.6); P('-10,20 10,20 9,122 -9,122', 'steel:70386a', t=6, b=3); [O(0, y, 3, 'steel:d6c3b0') for y in (40, 66, 92)]
    horn('0.44,1.74,0.04 0.52,1.76,0.04 0.55,1.96,0.04 0.55,2.06,0.04', [0.04, 0.03, 0.014, 0.03], 'steel:b8a48c')
    # Bulky Iron Spaulders: great plain slabs, one over another, a riveted rim round each, rosy at the foot
    IR, RM, FT = 'steel:706468', 'steel:584c54', 'steel:80605f'
    with sh([ar(0.40, 1.24, 1.02, 0.23), ar(0.55, 1.12, 0.96, 0.27), ar(0.69, 0.98, 0.90, 0.25)], D(IR, 1.1), FT, foot=((50, 56), (0, 80), (-50, 56)), w=(0, 8, 14), seed=3, st=([(-34, 57), (-18, 66), (18, 66), (34, 57)], 2.8, D(FT, 1.7))): pass
    with sh([ar(0.20, 1.52, 1.16, 0.24, sq=0.85), ar(0.38, 1.44, 1.14, 0.30, sq=0.85), ar(0.56, 1.30, 1.12, 0.32, sq=0.85), ar(0.70, 1.14, 1.09, 0.28)], IR, FT, foot=((50, 80), (14, 80), (0, 75), (-14, 80), (-50, 80)), w=(0, 0, 13), seed=2, wear=34, st=([(x, 8) for x in (-38, -14, 14, 38)] + [(s * 45, y) for s in (1, -1) for y in (30, 54)] + [(x, 74) for x in (-34, -18, 18, 34)], 2.8, 'steel:a0888a')):
        P('~-50,0! 50,0! 50,16! 0,12 -50,16!', RM, t=6.5, b=3); I('~-50,17 0,13 50,17', 2, D(RM, 0.4)); [I(f'{s*41},16 {s*41},68', 2, D(RM, 0.4)) for s in (1, -1)]; I('~-40,60 -14,64 0,58 14,64 40,60', 2, D(RM, 0.45)); Z('~-30,22 -4,20 -8,46 -30,48', 1.25, 8)
    with chest():   # Mutant Scale Breastplate: scales, bone white above, blood red below
        X('torso', -4, 126, 'leather:c4aea0', t=2, pat=('drake', 20, 34), to='leather:8a3420', way='v'); zig(116, 9, 'leather:8a3420', 20, h=8, t=3); X('torso', 120, 127, 'leather:2c4450', t=5, b=2); P('~-80,-4! 80,-4! 46,10 0,18 -46,10', 'leather:33505c', t=5, b=3); I('~-78,-2 -44,11 0,19 44,11 78,-2', 2, 'leather:5c7c88'); [O2(x, y, 3, 'silver') for x, y in ((14, 8), (38, 5), (60, 0))]; P2('200,-4 150,-4 120,10 200,18', 'leather:33505c', t=5, b=3)
    with sleeves(): X('arm', -4, 44, 'leather:c0a698', t=2, pat=('drake', 18, 30), to='leather:8a3420', way='v'); rim('arm', 40, 47, 'leather:33505c')
    co('leather:33505c', 'leather:5c7c88')
    with br('leather:0e4a1c', 'leather:5a7c14'):   # Noxxion's Shackles
        scroll('fore', 79, 6, 'gold:8a9a20', 24, 2); rim('fore', 87, 93, 'leather:5a7c14'); [O(x, 97, 2.6, 'silver') for x in range(-60, 73, 24)]
    with gl('leather:4c5a1c', None, 'leather:3c8420', 'black:0e1606', GDRUM):   # Algae Fists
        X('hand', 78, 92, 'steel:56505a', t=4, b=2, pat=('mail', 7, 'black')); rim('hand', 60, 74, 'leather:55a034', 8); scroll('hand', 67, 4, 'leather:28601a', 20, 1.6); rim('hand', 90, 100, 'leather:4c942c', 7); X('hand', 106, 120, 'steel:56505a', t=4, b=2, pat=('mail', 7, 'black')); [O(x, 67, 3.4, 'leather:26401a') for x in (4, 68)]; rim('hand', 120, 127, 'leather:4a7420', 5)
    with wb('leather:7c1c08', 'gold:a08a20', w=6):   # Atal'alarion's Tusk Ring
        I('-200,126 200,126', 4, 'gold:c0a428'); [P(f'~{x-7},113! {x+7},113! {x},124!', 'bone:c8ac3c', t=6, b=3) for x in range(-192, 200, 16)]; [P(f'~{x-9},117 {x},114 {x+9},117 {x},122', 'cloth:c44c10', t=4, b=2) for x in range(-184, 200, 32)]; l1('-200,121 200,121', 1.6, 'cloth:d86a14')
    with hp('steel:4c4840', 'steel:7a746a'):   # Flamewaker Legplates: dark smoked iron
        X('torso', 118, 128, 'steel:5a564c', t=5, b=3); cod('steel:625c52', 'steel:8a8478', 130, 172, 26); [O(x, 133, 2.4, 'steel:98928a') for x in (-14, 0, 14)]; pl('~-10,140! 10,140! 7,152 0,162! -7,152', 'steel:4a463e', None, 6, 3); tasset('steel:544f46', 'steel:7a746a')
    with lg('steel:4c4840', 'steel:7a746a'):
        l1('~30,-4 32,20 28,42', 1.6, 'steel:8a8478'); pl('~-30,0! 40,-2! 44,26 26,44 -10,44 -32,24', 'steel:57524a', None, 4, 4); knee('steel:625d54', 'steel:8a8478', 57, 1.1); pl('~-26,70! 26,70! 24,84 0,88 -24,84', 'steel:57524a', None, 4, 4); l1('0,72 0,86', 1.6, 'steel:98928a')
    with bt('steel:6c6e6e', 'steel:c4ccc8', 'steel:a4a8a4'):   # Goblin Treekickers: riveted steel toecaps
        studs('boot', 52, 14, 2.4, 'steel:e0e4e0'); pl('~-22,60! 0,56 22,60! 20,84 0,92! -20,84', 'steel:9a9e9a', 'steel:c8ccc8', 6, 5); [O2(13, y, 2, 'steel:e0e4e0') for y in (66, 80)]; lame(98, 'steel:4c5050', 5, 9); lame(110, 'steel:8c908c', 5, 9); toe('steel:b4b8b4', 124, 8); [I2(f'{x},130 {x+3},148', 2, 'steel:4c5050') for x in (10, 26)]; [O(x, 128, 2.6, 'steel:e8ece8') for x in (-30, -10, 10, 30)]

with suit('plate101', 'knight'):
    M1, M2, M3 = 'steel:645258', 'steel:7e6a6c', 'steel:383036'
    with helm(bulge=CAP(0.03, 10)):   # Grand Crusader's Helm: brown iron, square eyes under a flat band, a dark panel in a frame down each cheek, a ribbed strap over the mouth
        X('head', -4, 122, M1, t=2, b=2); P2('~8,162! 68,162! 78,122! 100,110! 304,110! 304,238! 200,238 128,244 62,262! 0,274! 0,214! 8,214!', M1, t=2, b=2); P('~-9,212! 9,212! 11,274! -11,274!', 'steel:9a8a8a', t=3, b=3); [I(f'-8,{y} 8,{y}', 1.8, D(M3, 0.7)) for y in range(222, 270, 9)]
        X('head', 92, 118, M2, t=5, b=3); I('-304,93 304,93', 2, D(M1, 0.4)); I('-304,96 304,96', 1.4, D(M2, 1.4)); [ln(q, 3, M2) for q in ('~304,110 200,112 100,114 80,122 70,161 9,161 9,214', '~9,214 11,268 62,257 128,239 200,233 304,233')]
        P2('~20,180! 64,180! 80,192! 74,240! 26,250!', M3, t=3, b=4); ln('20,180 64,180 80,192 74,240 26,250 20,180', 2.2, M2); ln('~28,190 28,232! 40,228! 40,214 58,210! 60,196!', 2, D(M1, 0.75)); P2('~112,140! 190,140! 184,216! 122,222!', D(M1, 0.8), t=3, b=4); ln('112,140 190,140 184,216 122,222 112,140', 1.8, D(M1, 0.55)); ln('0,0 0,90', 2.4, M2)
        [S2(q, 10, 0.35, 0.45) for q in ('~40,20 90,46 150,60', '~200,10 210,50 260,70', '~220,140 250,170 230,220')]; [Z2(q, 1.25, 9) for q in ('~30,30 110,36 110,76 30,72', '~210,126 290,126 290,160 210,160')]; [scr(x, y, x + 100, y + 80, M1, 16, x + 7) for x, y in ((10, 6), (120, 10), (200, 130), (-110, 6), (-220, 10), (-300, 130))]
    with pd('steel:4a3e54', 'steel:cdb4ac', 2, 2.4):   # Shoulderguards of Painful Lessons
        P('~-20,2! 0,-2 20,2! 24,40 0,58! -24,40', 'copper:8c664c', t=8, b=4); I('~-20,2 0,-2 20,2! 24,40 0,58! -24,40', 1.8, 'steel:cdb4ac', closed=True); [O2(34, y, 3.6, 'steel:cdb4ac') for y in (10, 28, 46)]; I('0,6 0,48', 2, 'copper:5c3c28'); [I2(f'0,{y} 13,{y-5}', 1.8, 'copper:5c3c28') for y in (18, 30, 42)]
    horn('0.30,1.30,0.02 0.34,1.44,0.02 0.42,1.52,0.0', [0.035, 0.026, 0.003], 'bone:cdb4ac', slot='shoulders', on='upperarm.l')
    with chest():   # Carapace of Tuten'kash: a spider's shell, ridge over ridge
        SH, RD = 'steel:4e4a30', 'cloth:a81c0c'; X('torso', -4, 126, 'steel:38361f', t=2); [P(f'~-60,{y}! -30,{y+4} 0,{y-6} 30,{y+4} 60,{y}! 56,{y+14} 24,{y+24} 0,{y+16} -24,{y+24} -56,{y+14}', D(SH, 1.0 + 0.10 * i), t=5 + i * 0.4, b=6) for i, y in enumerate((100, 82, 64, 46, 28))]; P2('~66,10! 92,10 104,40 96,70 104,120! 72,120! 64,80 74,40', SH, t=5, b=5); [ln(q, 2.6, RD) for q in ('~70,4 90,20 74,36 66,54', '~84,14 102,30 100,60 88,84', '~62,88 70,104 66,122', '~100,90 90,106 96,122')]; P('~-60,-4! -26,10 0,8 26,10 60,-4! 60,4! 26,18 0,16 -26,18 -60,4!', RD, t=7, b=3); O(0, 14, 5, RD, set='steel:2a2814'); back(SH, RD, 'steel:3e3c24')
    with br('leather:1c4a50', 'steel:8a8a94', w=11):   # Magically Sealed Bracers
        scroll('fore', 86, 7, 'steel:a8b4b4', 24, 1.8); [I(f'-73,{y} 73,{y}', 2.2, 'cloth:8c2430') for y in (75, 98)]
    with gl('cloth:98142c', None, 'leather:c49a50', 'cloth:3c0a20', [(60, 0.05), (74, 0.045), (100, 0.012), (106, 0.002), (170, 0)]):   # Flameguard Gauntlets
        rim('hand', 60, 70, 'gold:d8a010', 8); rim('hand', 70, 77, 'cloth:c04c08', 7); P('~12,80! 37,76 62,80! 66,92 37,102 8,92', 'cloth:d85c08', t=6, b=5, dome=True); Z('~26,82 48,82 48,92 26,92', 1.5, 4); rim('hand', 97, 108, 'gold:cc8c14', 8); X('hand', 108, 114, 'cloth:4a1024', t=4, b=2); P('~8,118 37,114 66,118! 60,134 37,140 14,134', 'cloth:b41c38', t=5, b=4, dome=True)
    with wb('leather:6a4a1e', 'gold:cdb878'):   # Demondash
        [pl(f'~{x-10},114! {x},111 {x+10},114! {x+8},127 {x},131! {x-8},127', 'cloth:962824', 'gold:cdb878', 6, 4, 1.6) for x in range(-168, 190, 28) if x]; pl('~-20,106! 0,101 20,106! 24,121 0,142! -24,121', 'gold:a88a4c', 'gold:dcc88c', 9, 5); gem(0, 119, 8, 'gem:b0201c', 'gold:dcc88c')
    with hp('steel:7c8088', 'gold:9c7c54'):   # Legguards of the Fallen Crusader
        MSH = dict(pat=('mail', 7, 'black')); P('~-34,146! 34,146! 24,178! -24,178!', 'steel:54585e', t=4, b=2, **MSH); [P2(q, m, t=5 + i * 0.6, b=4) for i, (q, m) in enumerate((('~10,168! 40,142 110,136! 116,156 60,158 24,178!', 'steel:6c7078'), ('~8,156! 36,132 110,126! 114,140 50,146 16,170!', 'steel:868a94'), ('~4,146! 30,122 110,117! 112,130 46,134 10,158!', 'steel:9a9ea8')))]; [I2(q, 1.8, 'gold:b09468') for q in ('~10,168 40,142 110,136', '~8,156 36,132 110,126', '~4,146 30,122 110,118')]; pl('~-10,118! 10,118! 12,140 0,164! -12,140', 'steel:a8acb6', 'gold:b09468', 8, 4)
    with lg('steel:7c8088', 'gold:9c7c54'):
        P('~-66,-4! -30,-4! -22,24 -36,40! -66,40!', 'steel:54585e', t=3, b=2, pat=('mail', 7, 'black')); pl('~-24,0! 40,-4! 46,24 26,42 -8,42 -26,22', 'steel:868a94', None, 4, 5); rim('leg', 44, 50, 'gold:9c7c54', 5); knee('steel:a4a8b2', 'gold:b09468', 58, 1.1); rim('leg', 68, 73, 'gold:9c7c54', 5); pl('~-24,74! 24,74! 22,88! -22,88!', 'steel:8c909a', None, 4, 4)
    with bt('leather:5c4230', 'gold:cba464', 'steel:4e4b4b'):   # Baron Silverlaine's Greaves
        pl('~-22,60! 0,54 22,60! 24,80 0,104! -24,80', 'steel:5c5858', 'gold:cba464', 7, 5); gem(0, 72, 6, 'gem:7c1c1c', 'gold:cba464'); [I2(q, 1.8, 'gold:cba464') for q in ('~4,86 12,82 16,72',)]; lame(108, 'steel:4e4b4b', 5, 10); lame(120, 'leather:7c5a3c', 5, 9); toe('steel:5c5858', 132, 6); I('~-44,143 0,136 44,143', 2, 'gold:cba464')

with suit('plate102', 'knight'):
    HN, HR = 'steel:262c42', 'cloth:b84c4c'
    with helm(bulge=CAP(0.03, 10)):   # Helm of the Executioner: a midnight cap peaked over the brow, a mask of the same drawn down to a point, all bound in red, a ragged red cross down the middle of it
        X('head', -4, 118, HN, t=2, b=2); P2('~98,108! 304,108! 304,230! 200,228 140,218! 92,244 40,268! 0,276! 0,158! 22,166 54,158 82,140!', HN, t=2, b=3); [S2(q, 10, 0.35, 0.5) for q in ('~30,16 80,50 130,60', '~130,130 150,170 130,210', '~240,20 220,60 250,100', '~50,190 74,206 60,236', '~200,130 230,170 210,216')]; Z2('~20,40 110,40 110,76 20,84', 1.35, 9)
        P2('~0,134! 40,118 100,104! 100,88! 40,100 0,116!', HR, t=9, b=4); I2('~1,120 40,104 100,92', 2, D(HR, 1.4)); P2('~0,154! 22,166 54,156 84,132! 98,104! 108,112! 94,154 58,178 22,186 0,176!', HR, t=6, b=4); I2('~8,164 24,170 56,160 90,132', 1.8, D(HR, 1.4)); I2('~2,178 24,188 60,180 96,156', 1.8, D(HR, 0.4))
        P('~0,170! 14,184! 34,186! 22,200! 30,216! 12,222! 14,240! 26,252! 0,276! -26,252! -14,240! -12,222! -30,216! -22,200! -34,186! -14,184!', HR, t=6, b=4); I('0,176 0,270', 2.6, D(HR, 1.45)); [S2(q, 4, 0.45, 0.3) for q in ('~8,190 10,212 8,240', '~18,194 14,204')]; ln('~304,226 200,224 140,214 92,240 40,264 2,273', 6, HR)
        [scr(x, y, x + 90, y + 70, HN, 14, x + 9) for x, y in ((14, 10), (110, 120), (210, 130), (-104, 10), (-200, 120), (-300, 130))]
    with form(*tusk(((1.00, 1.50, 1.01, 1.51, 0.008), (0.86, 1.60, 0.93, 1.72, 0.04), (0.70, 1.69, 0.78, 1.90, 0.07), (0.52, 1.72, 0.57, 2.01, 0.10), (0.30, 1.70, 0.30, 1.98, 0.11))), thick=0.02, step=(8, 8), **HEA):   # (two broad horns drooping like a bull's ears)
        P('~-50,-2! 50,-2! 50,80! -50,80!', 'horn:c0a090', t=3, b=2); [S(f'~-50,{y} 0,{y+5} 50,{y}', 6, 0.22, 0.2) for y in (14, 30, 44, 58, 70)]; [Z(q, 0.6, 5) for q in ('~-50,68 50,68 50,80 -50,80', '~-50,0 50,0 50,8 -50,8')]; Z('~-34,14 -14,14 -14,60 -34,60', 1.25, 5); scr(-46, 4, 46, 76, 'horn:c0a090', 24, 3, 12, 1.5)
    def etched(side, m, e, st):   # Acid-etched Pauldrons: three bitten plates one under another, each swept up and out to ragged corners; his left in olive and rust, his right green and violet
        K = dict(side=side, wear=26); bite = lambda *o: [(P(f'~{x},{y}! {x+7},{y-5} {x+12},{y+2}! {x+5},{y+7}', D(m, 0.45), t=1, b=1), I(f'~{x},{y-1} {x+7},{y-6} {x+12},{y+1}', 1.2, D(m, 1.6))) for x, y in o]
        with sh([ar(0.38, 1.24, 1.02, 0.22), ar(0.54, 1.12, 0.97, 0.27), ar(0.68, 0.98, 0.93, 0.29)], m, e, foot=((50, 72), (30, 80), (0, 76), (-30, 80), (-50, 66)), w=(0, 7, 10), seed=3, **K): bite((-30, 40))
        with sh([ar(0.34, 1.40, 1.12, 0.23), ar(0.54, 1.27, 1.08, 0.29), ar(0.74, 1.18, 1.10, 0.32)], D(m, 1.05), e, foot=((50, 66), (34, 80), (10, 70), (0, 74), (-24, 80), (-50, 72)), w=(0, 7, 9), seed=5, **K): rv([(x, 34) for x in (-22, -8, 8, 22)], 2.6, st); bite((20, 46))
        with sh([ar(0.19, 1.48, 1.20, 0.23, sq=0.85), ar(0.38, 1.41, 1.14, 0.29, sq=0.9), ar(0.56, 1.36, 1.12, 0.33), ar(0.72, 1.44, 1.20, 0.33, 0.02)], m, e, foot=((50, 72), (40, 80), (22, 70), (0, 76), (-24, 68), (-40, 80), (-50, 76)), w=(9, 8, 9), seed=7, **K):
            rv([(x, 16) for x in (-34, -20, 20, 34)], 3, st); bite((-30, 34), (26, 52)); [S(q, 7, 0.32, 0.35) for q in ('~-40,26 -20,40 0,34 20,44 40,30', '~-30,62 -10,52 10,62')]; Z('~-18,22 14,22 10,46 -16,46', 1.35, 6)
    etched(1, 'leather:70842a', 'copper:8c5a2c', 'gold:a8a048'); etched(-1, 'leather:287a38', 'steel:706a92', 'gold:88b058')
    with ch('steel:2a3442', 'steel:c0c0d0', 'steel:34405a'):   # Zealot Plate: midnight steel, violet inlay, silver edges
        plates(['~6,30! 34,22 70,28! 80,46 66,66 34,70 6,62!', '~8,74! 40,78 66,74! 62,92 34,98 8,92!'], 'steel:3a4660', 'steel:c0c0d0', 6, 5); plates(['~16,36! 36,30 62,34! 68,46 58,58 34,62 16,56!'], 'cloth:4a4690', None, 7, 4); pl('~-7,26! 7,26! 9,70 0,112! -9,70', 'steel:b4b4c8', 'steel:e4e4f0', 9, 3); pl('~-20,40! 20,40! 20,50! -20,50!', 'steel:b4b4c8', None, 10, 3); plates(['~12,102! 60,98! 64,120! 14,122!'], 'steel:34405a', 'steel:9c9cb4', 5, 3); P2('~20,-4! 80,-4! 60,10 20,18!', 'cloth:4a4690', t=6, b=3); I2('~20,17 58,9 78,-3', 2, 'steel:c0c0d0')
    sl('steel:2a3442', 'steel:9c9cb4', 48); co('cloth:4a4690', 'steel:cecfda')
    with br('bone:b09458', 'leather:7c3c14', y=(62, 109), w=6):   # Bracers of Brutality
        rim('fore', 74, 97, 'leather:4a4c10', 5); scroll('fore', 85.5, 7, 'gold:8c9434', 22, 2); I('-73,71 73,71', 2, 'bone:dcc890'); I('-73,100 73,100', 2, 'bone:dcc890')
    with gl('cloth:1c1c52', 'cloth:8c1428', 'cloth:201c5c', 'black:080818', GDRUM, w=11):   # Bloodsoaked Gauntlets
        [P(f'~{x-7},100! {x-3},88 {x},76! {x+4},90 {x+7},100!', 'cloth:7c1430', t=4, b=3) for x in range(-60, 73, 19)]; P('~8,112 37,108 66,112! 62,126 37,134 12,126', 'cloth:84182c', t=6, b=4, dome=True); [P(f'~{x-7},138 {x},135 {x+7},138 {x+6},148 {x-6},148', 'cloth:641430', t=4, b=3) for x in (2, 25, 48)]
    with wb('leather:4e5c1e', 'leather:87a03c', w=6):   # Brigam Girdle: stone links
        for x in range(-180, 200, 40): pl(f'~{x-15},113! {x+15},113! {x+17},121 {x+15},129! {x-15},129! {x-17},121', 'steel:7c6c7c', 'steel:b0a0ac', 7, 3); P(f'{x-8},118 {x+8},118 {x+8},124 {x-8},124', 'black:1c1a14', t=2, b=1); [P(f'{x+d-2},113 {x+d+2},113 {x+d+2},129 {x+d-2},129', 'steel:a090a0', t=8, b=1.5) for d in (-11, 11)]
    with hp('gold:8c7444', 'steel:b0b0c4'):   # Peacekeeper Leggings: brass over black mesh
        P('~-34,146! 34,146! 24,178! -24,178!', 'steel:4c4434', t=4, b=2, pat=('mail', 7, 'black')); [P2(q, m, t=5 + i * 0.6, b=4) for i, (q, m) in enumerate((('~10,168! 40,142 110,136! 116,156 60,158 24,178!', 'gold:7c6438'), ('~8,156! 36,132 110,126! 114,140 50,146 16,170!', 'gold:97804c'), ('~4,146! 30,122 110,117! 112,130 46,134 10,158!', 'gold:ac9558')))]; [I2(q, 2, 'steel:c4c4d8') for q in ('~10,168 40,142 110,136', '~8,156 36,132 110,126', '~4,146 30,122 110,118')]; pl('~-10,118! 10,118! 12,140 0,164! -12,140', 'gold:bca868', 'steel:d0d0e0', 8, 4)
    with lg('gold:8c7444', 'steel:b0b0c4'):
        P('~-66,-4! -30,-4! -22,24 -36,40! -66,40!', 'steel:4c4434', t=3, b=2, pat=('mail', 7, 'black')); pl('~-24,0! 40,-4! 46,24 26,42 -8,42 -26,22', 'gold:a48c50', None, 4, 5); rim('leg', 44, 50, 'steel:a8a8bc', 5); knee('gold:bca868', 'steel:c4c4d8', 58, 1.1); rim('leg', 68, 73, 'steel:a8a8bc', 5); pl('~-24,74! 24,74! 22,88! -22,88!', 'gold:ac9558', None, 4, 4)
    with bt('cloth:8c2408', None, 'cloth:cc7c10', [(40, 0.02), (54, 0.05), (72, 0.055), (80, 0.004), (150, 0)], (40, 56), 'leather:4a2418'):   # Magma Tempered Boots
        I('-66,41 66,41', 2.4, 'gold:e8b428'); P('~-14,42! 14,42! 10,54 -10,54', 'gold:f0c840', t=7, b=3); X('boot', 55, 60, 'cloth:9c2c0c', t=6, b=2); X('boot', 60, 78, 'leather:a87048', t=5, b=4); [P(f'~{x-9},79! {x-5},66 {x},58! {x+5},66 {x+9},79!', 'gold:d8860c', t=7, b=3) for x in (0, 34, -34, 62, -62)]; [P(f'~{x-6},118! {x-3},98 {x},80! {x+4},100 {x+7},118!', 'gold:e08c10', t=4, b=3) for x in (0, 16, -16, 34, -34)]; toe('cloth:b04c10', 122, 6); I('~-46,130 0,123 46,130', 2.4, 'gold:c87c18'); [O2(x, 136, 2, 'steel:c0a078') for x in (14, 32)]

def wingcrown(m, e, g, tusk_, band, beard, lame_):
    """The Corrupted Mind's helm: a peaked casque with a stone burning in its brow, a black V of a mouth between lit edges, three flat spikes along its crest, lames flared out behind like a lobster's tail, a horn from each jaw swept
    far forward and up, a ruff of beard all round under it."""
    lc = 'x:' + g.partition(':')[2]
    with helm(bulge=lambda x, y: CAP(0.05, 20)(x, y) + 0.035 * np.exp(-(x / 40) ** 2 - ((y - 120) / 40) ** 2) + 0.03 * np.exp(-(x / 30) ** 2 - ((y - 215) / 30) ** 2)):
        X('head', -4, 130, m, t=2, b=2); P2('~0,126! 304,110! 304,178! 220,180 130,200! 70,236 0,262!', m, t=2, b=3); ln('~304,175 220,177 130,196 70,231 2,257', 3, D(m, 1.6)); [S2(q, 10, 0.4, 0.5) for q in ('~34,10 66,50 60,100', '~110,20 100,70 120,110', '~120,130 140,170 110,206', '~60,196 50,220 24,250')]; Z2('~20,20 60,30 54,90 26,96', 1.4, 9); [scr(x, y, x + 90, y + 90, m, 16, x + 5) for x, y in ((10, 6), (110, 110), (-100, 6), (-200, 110))]
        P('~-62,142! -40,150 0,162 40,150 62,142! 48,180 24,220 0,246! -24,220 -48,180', 'black:050508', t=4, b=2); [P2(q, m_, t=t_, b=b_) for q, m_, t_, b_ in (('~78,134! 60,142! 46,180 22,222 0,248! 0,262! 32,232 60,188!', D(e, 1.0), 8, 4), ('~0,146! 24,142 60,134 96,118! 98,130! 60,148 26,158 0,168!', D(m, 1.5), 9, 4))]; I2('~62,144 47,181 23,221 1,246', 2.4, D(e, 1.7)); I2('~1,166 26,156 60,146 96,130', 2, e)
        P2('~22,154! 46,146 68,136! 60,154 40,164!', g, t=9, b=1); P2('~30,155! 47,149 60,144! 53,154 41,158!', 'glow:f0faff', t=10, b=1)
        P('~0,18! 26,32! 34,74! 20,108! 0,120! -20,108! -34,74! -26,32!', D(e, 0.6), t=11, b=5); P('~0,28! 19,40! 25,74! 14,100! 0,109! -14,100! -25,74! -19,40!', 'gold:6c7258', t=12, b=3); P('~0,36! 14,48 17,74 0,100! -17,74 -14,48', g, t=14, b=4); O(0, 58, 9, 'glow:f4fcff')
        [ln(q, 2.6, D(m, 0.45)) for q in ('~36,24 44,70 34,120', '~70,8 82,60 100,112')]; [O2(x, y, 3.2, D(m, 1.9)) for x, y in ((56, 100), (92, 96), (100, 206), (70, 224))]
    halo('0,1.88,0.46', 0.17, lc, slot='head', on='head', both=False, alpha=0.75); halo('0.12,1.60,0.42', 0.08, lc, slot='head', on='head', alpha=0.7)
    for z, u, h, k in ((0.26, 1.98, 0.19, 0.02), (0.02, 2.05, 0.25, -0.04), (-0.24, 1.98, 0.21, -0.10)): horn(f'0,{u},{z} 0,{u+h*0.5},{z+k*0.5} 0,{u+h},{z+k}', [0.13, 0.075, 0.003], BL(D(m, 1.25)), both=False, sides=4, rings=3, flat=1)
    back_ = lambda up, r, rz: around(up, r, -rz, -0.02, a=128, n=13)
    for i, (rows, h) in enumerate((((back_(1.82, 0.42, 0.42), back_(1.72, 0.54, 0.50), back_(1.62, 0.62, 0.56)), 0.9), ((back_(2.02, 0.35, 0.36), back_(1.90, 0.49, 0.47), back_(1.79, 0.60, 0.54)), 1.0))):
        with form(*rows, thick=0.035, both=False, **HEA): P('~-50,8! -30,0! 30,0! 50,8! 44,80! 24,70! 0,78 -24,70! -44,80!', D(lame_, h), t=5, b=6); I('~-44,76 -24,66 0,74 24,66 44,76', 4, D(lame_, 1.5)); [S(q, 6, 0.45, 0.45) for q in ('~-40,30 0,24 40,30', '~-36,50 0,44 36,50')]; rv([(x, 60) for x in (-40, -24, -8, 8, 24, 40)], 2.6, D(lame_, 1.9)); scr(-44, 6, 44, 66, lame_, 26, 3 + i)
    horn('0.32,1.54,0.12 0.46,1.48,0.24 0.58,1.46,0.40 0.65,1.49,0.58 0.65,1.62,0.76 0.59,1.86,0.92', [0.13, 0.135, 0.12, 0.10, 0.07, 0.003], tusk_, sides=8, rings=10)
    horn('0.47,1.478,0.25 0.58,1.46,0.40', [0.146, 0.132], band, sides=8, rings=3); [horn(q, [r, r], D(band, 1.4), sides=8, rings=2) for q, r in (('0.465,1.48,0.243 0.48,1.476,0.264', 0.154), ('0.575,1.46,0.39 0.59,1.462,0.412', 0.14))]
    ruff = lambda up, r, rz, cz, dip: ' '.join(f'{r*math.sin(q):.3f},{up+dip*max(math.cos(q), 0)**1.6:.3f},{cz+rz*math.cos(q):.3f}' for q in np.radians(np.linspace(-180, 180, 17)))   # (it hangs lowest before the throat)
    for i, (u0, u1, r0, r1) in enumerate(((1.44, 1.06, 0.41, 0.46), (1.52, 1.22, 0.42, 0.49))):
        with form(ruff(u0, r0, r0, 0.0, -0.14), ruff((u0 + u1) / 2, (r0 + r1) / 2 + 0.03, r1 + 0.05, -0.03, -0.20), ruff(u1, r1 + 0.02, r1 + 0.09, -0.06, -0.33), thick=0.03, both=False, step=(5, 13), **HEA):
            g_ = np.random.default_rng(3 + i); pts_ = [(-50, 0), (50, 0)] + [(x, (80 if j % 2 == 0 else 54) - (0 if abs(x) < 14 else 8) + g_.uniform(-6, 4)) for j, x in enumerate(np.linspace(50, -50, 35))]; P(' '.join(f'{x:.1f},{y:.1f}' for x, y in pts_), D(beard, 0.8 + 0.3 * i), t=4, b=3, pat=('fur', 12)); [S(f'~{x},{8+i*4} {x+1.5},40 {x-0.5},{70}', 2.6, 0.55, 0.5) for x in range(-47, 50, 6)]
with suit('plate103', 'knight'):
    wingcrown('steel:293b60', 'steel:6c94c8', 'glow:48a8ff', 'horn:6a6050', 'leather:8a6436', 'leather:6e5434', 'steel:3a3c5a')   # Helm of the Corrupted Mind
    talon_pads('steel:5c1610', 'blued:6c1e14', 'gold:c08034', 'blued:c8a090')   # Drake Talon Pauldrons
    with chest():   # Plate of the Shaman King: a mane at the neck, red straps, a grey hide with an ox's face
        X('torso', -4, 126, 'steel:5c686c', t=2); plates(['~4,40! 40,34 76,40! 74,58 40,66 4,62!', '~8,96! 44,94! 48,122! 10,122!'], 'steel:7c8a8c', None, 4, 5); [ln(q, 1.6, 'steel:3a4448') for q in ('~10,100 22,112 40,100', '~14,118 24,108 38,118', '~56,100 66,112 80,104')]; X('torso', 70, 88, 'cloth:8c2418', t=6, b=3); I('-200,71 200,71', 1.8, 'leather:caa060'); I('-200,87 200,87', 1.8, 'leather:caa060'); P2('~26,10! 40,10! 38,126! 24,126!', 'cloth:94281c', t=8, b=3); [I2(f'{x},12 {x-2},126', 1.6, 'leather:caa060') for x in (27, 39)]; [O2(32, y, 3.4, 'gold:c89c50') for y in (30, 62, 96, 116)]; P2('200,10 174,10 174,126 200,126', 'cloth:7c2016', t=6, b=3)
        P('~-84,-6! 84,-6! 200,-6! 200,22! 120,24 84,18 56,30 30,44! 14,40 0,60! -14,40 -30,44! -56,30 -84,18 -120,24 -200,22! -200,-6!', 'leather:8c5a1c', t=7, b=4, pat=('fur', 10)); zig(24, 16, 'leather:a06a24', 26, h=22, t=6, seed=4, pat=('fur', 9))
    with sleeves(): X('arm', 14, 30, 'steel:7c8a8c', t=2) if 0 else None; X('arm', 26, 38, 'cloth:94281c', t=5, b=3); I('-73,28 73,28', 1.8, 'leather:caa060'); zig(40, 12, 'leather:a06a24', 13, -76, 76, 5, t=5, pat=('fur', 7))
    with br('leather:4e3c3c', None, y=(62, 109)):   # Hive Defiler Wristguards: hide wrapped over
        P('~-73,60! 73,60! 73,72 20,96 -30,110! -73,110!', 'leather:5c4848', t=5, b=3); I('~73,72 20,96 -30,110', 2, 'leather:8c7470'); P('~0,60! 60,60! 20,84 -73,100! -73,84!', 'leather:665252', t=6, b=3); I('~60,61 20,84 -73,100', 2, 'leather:94807a'); I('-73,62 73,62', 2, 'leather:94807a')
    with gl('steel:20201f', 'steel:9a9e9c', 'steel:2c2c2c', 'black:000000', GDRUM, w=11):   # Sacrificial Gauntlets
        [P(f'~{x-7},100! {x-3},88 {x},76! {x+4},90 {x+7},100!', 'steel:686c6c', t=4, b=3) for x in range(-60, 73, 19)]; P('~8,112 37,108 66,112! 62,126 37,134 12,126', 'steel:5c605e', t=6, b=4, dome=True); [P(f'~{x-7},138 {x},135 {x+7},138 {x+6},148 {x-6},148', 'steel:3a3c3c', t=4, b=3) for x in (2, 25, 48)]
    with wb('cloth:4a1410', 'cloth:7c2c20', w=5):   # Onslaught Girdle: dark red bands, bronze rings
        rim('belt', 119, 125, 'cloth:8c4030', 7); [P(f'{x-2.5},105 {x+2.5},105 {x+2.5},137 {x-2.5},137', 'copper:9c6844', t=8, b=2) for x in range(-187, 200, 34)]; S('-200,115 200,115', 4, 0.4, 0.3); S('-200,129 200,129', 4, 0.4, 0.3)
    with hp('cloth:123c7c', 'gold:a07830'):   # Legplates of the Destroyer: lapis and teal, each plate edged in gold
        pl('~-30,122! 30,122! 16,148 0,166! -16,148', 'crystal:1c9c90', 'gold:b88c3c', 8, 5); P2('~34,120! 110,118! 112,130! 40,134!', 'cloth:0e2c64', t=5, b=3); I2('~34,121 30,140 60,136 110,130', 2.6, 'gold:b88c3c'); plates(['~30,140! 60,138 100,134! 104,160 70,178! 40,178! 26,160'], 'crystal:127c94', 'gold:b88c3c', 6, 5)
    with lg('cloth:0e2c64'):
        pl('~-22,-2! 20,-6 48,2! 44,18 14,34! -12,20', 'crystal:138a98', 'gold:b88c3c', 5, 5); pl('~-44,2! -26,0! -16,22 6,38! -30,40! -46,22', 'cloth:12449c', 'gold:b88c3c', 5, 4); pl('~6,38! 34,22 60,14! 56,40 20,58! -14,46!', 'cloth:1650a8', 'gold:b88c3c', 6, 5); [pl(q, 'cloth:12408c', 'gold:b88c3c', 6 + i * 0.6, 4) for i, q in enumerate(('~-30,58! 0,70 36,56! 30,74 2,88! -26,76', '~-24,72! 0,84! 28,72! 20,88! -18,88!'))]; I('~0,40 2,52 0,64', 2.4, 'steel:80c8e8')
    with bt('leather:8a441a', None, 'steel:9cb0bc', y=(46, 55), sole='steel:3c444c'):   # Core Forged Greaves
        I('-66,48 66,48', 2, 'steel:dce8ec'); P('~-24,54! 24,54! 12,64 0,70! -12,64', 'steel:9cb0bc', t=5, b=3); ring(4, 80, 6, 'steel:c4d0d4', 3); [P(f'~{x-6},{y} {x},{y-6} {x+6},{y} {x},{y+6}', 'steel:c4d0d4', t=5, b=2) for x, y in ((-20, 78), (30, 84))]; [ln(q, 3, 'steel:a4b8c4') for q in ('~0,94 14,104 34,112 60,110', '~0,122 14,112 34,122 50,140')]; l1('~-8,96 0,92 8,96', 3, 'steel:c4d0d4'); toe('steel:8c9ca8', 138, 6)

with suit('plate104', 'knight'):
    wingcrown('steel:33324e', 'steel:5c84b8', 'glow:48a8ff', 'horn:6e5648', 'steel:46506a', 'leather:4a4c40', 'steel:3e3648')   # Helm of the Unsubmissive
    def soaked(side, k):   # Bloodsoaked Pauldrons: a red box of a plate in broad studded bands, two horns out of its top and a gilt square stud before and behind; his left the bigger
        RD, MB = 'cloth:94141c', 'leather:6c2c2a'; u = lambda y: 1.10 + (y - 1.14) * k; o = lambda x: 0.2 + (x - 0.2) * k
        with sh([ar(o(0.50), u(1.26), u(1.04), 0.25 * k, sq=0.7), ar(o(0.66), u(1.16), u(1.0), 0.27 * k, sq=0.7), ar(o(0.76), u(1.02), u(0.95), 0.23 * k, sq=0.8)], RD, MB, side=side, foot=((50, 66), (0, 80), (-50, 66)), w=(0, 8, 16), seed=3, st=([(-34, 65), (-12, 71), (12, 71), (34, 65)], 3.2, 'copper:c89884')): pass
        with sh([ar(0.19, u(1.47), u(1.02), 0.27 * k, sq=0.62), ar(o(0.38), u(1.53), u(0.99), 0.31 * k, sq=0.55), ar(o(0.56), u(1.46), u(0.99), 0.31 * k, sq=0.55), ar(o(0.70), u(1.24), u(1.02), 0.27 * k, sq=0.62)], RD, MB, side=side, w=(18, 12, 14), seed=5, wear=30, st=([(x, 7) for x in (-40, -20, 0, 20, 40)] + [(x, 74) for x in (-36, -12, 12, 36)] + [(s * 45, y) for s in (1, -1) for y in (26, 44, 60)], 3.2, 'copper:c89884')):
            Z('~-34,26 -20,26 -20,50 -34,50', 1.25, 5)
        K = ONE[side]
        for z in (1, -1): SP(sho(f'{o(0.43):.3f},{u(1.24):.3f},{z*0.29*k:.3f} {o(0.44):.3f},{u(1.24):.3f},{z*0.37*k:.3f}'), [0.062 * k, 0.014], 'gold:e0c088', sides=4, rings=2, **K)
        for x, z, h in ((0.44, 0.12, 1.0), (0.48, -0.12, 1.1)): q = sho(f'{o(x):.3f},{u(1.46):.3f},{z*k:.3f} {o(x+0.05):.3f},{u(1.46+0.14*h):.3f},{z*k*1.1:.3f} {o(x+0.04):.3f},{u(1.46+0.26*h):.3f},{z*k*1.1:.3f} {o(x-0.03):.3f},{u(1.46+0.38*h):.3f},{z*k:.3f}'); SP(q, [0.066 * k, 0.058 * k, 0.038 * k, 0.003], 'bone:e0b888', sides=7, rings=8, **K); SP(' '.join(q.split()[:1]) + ' ' + sho(f'{o(x+0.03):.3f},{u(1.46+0.07*h):.3f},{z*k*1.05:.3f}'), [0.088 * k, 0.076 * k], 'leather:642826', sides=7, rings=2, **K)
    soaked(1, 1.0); soaked(-1, 0.84)
    with ch('leather:3e2e2c', 'leather:6a5450', 'leather:4a3836'):   # Breastplate of Annihilation: violet plates on dark hide
        V_ = 'cloth:5c34b0'; plates(['~8,38! 40,30 78,36! 84,54 60,64 22,60!'], V_, 'cloth:8c68dc', 5, 5); plates(['~6,80! 30,76 60,66! 66,84 34,98 6,96!', '~6,102! 34,102 64,90! 64,108 34,116 6,114!'], 'cloth:5a3aa8', 'cloth:8468cc', 5, 4); X('torso', 117, 127, 'steel:4c5c84', t=5, b=3); I('-200,118 200,118', 1.8, 'steel:8898bc'); [P2(q, 'cloth:2c8470', t=8, b=3) for q in ('~4,30! 20,30 36,22 40,10! 30,16 14,18 4,12!', '~4,38! 14,40 22,50 18,58! 10,50 4,48!', '~30,32! 44,34 52,26! 48,40 34,42')]; P('~-6,14 0,8 6,14 6,46 0,54 -6,46', 'cloth:349880', t=9, b=3); [O2(x, y, 2.4, 'glow:6cf0c8') for x, y in ((14, 24), (32, 22))]; Z2('~20,42 60,40 60,52 24,54', 1.35, 5)
    with sleeves():
        X('arm', -4, 48, 'leather:3e2e2c', t=2); P('~10,10! 37,2 64,10! 60,36 37,52! 14,36', 'cloth:5030a0', t=5, b=4); I('~12,12 37,4 62,12! 58,36 37,50! 16,36', 2, 'cloth:7c5cd0', closed=True); zig(48, 6, 'leather:4a3836', 12, -76, 76, 6, t=3)
    co('leather:4a3836', 'leather:7c6460')
    with br('leather:2c4048', 'leather:4c646c', w=5):   # Wristguards of Vengeance
        scroll('fore', 86, 10, 'gold:b8842c', 34, 2.4)
    with gl('leather:4e3820', 'leather:7c7038', 'leather:6a4c2c', 'black:120c06', GCUFF, back='leather:94805a'):   # Plunderer's Gauntlets
        stitch('-73,73 73,73', 'leather:c8b080'); [P(f'~{x-9},78! {x+9},78! {x+6},94 {x-6},94', 'leather:94805a', t=5, b=3) for x in range(-54, 73, 23)]; [O(x, 86, 2.4, 'brass') for x in range(-54, 73, 23)]; [O(x, 130, 2.2, 'brass') for x in (14, 37, 60)]
    with wb('leather:3a2a1c', 'gold:a59c66', w=4):   # Coils of Hate: a serpent wound twice round
        [rim('belt', a, b, 'leather:24406a', 6) for a, b in ((110, 120), (121, 131))]; [I(f'~{x},111 {x+5},115 {x},119', 1.6, 'leather:6088b4') for x in range(-196, 200, 8) if abs(x) > 20]; [I(f'~{x},122 {x-5},126 {x},130', 1.6, 'leather:6088b4') for x in range(-192, 200, 8) if abs(x) > 20]; pl('~-20,112! -8,102 8,102 20,112! 18,128 6,140 -6,140 -18,128', 'leather:2c4e80', 'gold:a59c66', 10, 5, dome=True); O2(9, 116, 3, 'glow:e8d040'); [P2('~4,132! 9,130! 7,141!', 'bone', t=11, b=1)]; [I2('~3,106 8,112', 1.6, 'leather:142840')]
    with hp('cloth:a82c0c', 'gold:d8900c', band='gold:d88c10'):   # Legplates of Blazing Light
        P('~-60,126! 0,132 60,126! 110,126! 112,142! 60,146 0,152 -60,146 -112,142! -110,126!', 'cloth:c44c0c', t=6, b=3); [P(f'~{x-9},{138+abs(x)*-0.04}! {x+9},{138+abs(x)*-0.04}! {x},{156}!', 'gold:dc8c10', t=8, b=3) for x in (-84, -63, -42, -21, 0, 21, 42, 63, 84)]; l1('~-14,120 0,130 14,120', 2.4, 'gold:f8d040'); P2('~10,156! 110,150! 112,166! 12,172!', 'leather:8c6c48', t=3, b=3)
    with lg('cloth:a82c0c'):
        X('leg', -4, 8, 'leather:8c6c48', t=4, b=3); pl('~-24,8! 6,2 36,8! 40,30 18,54 4,66! -14,50 -28,30', 'cloth:dc6c08', 'gold:f0b020', 7, 6, 2.4); Z('~-8,14 16,12 18,34 4,48 -10,34', 1.45, 7); [P(q, 'gold:f4c83c', t=9, b=3) for q in ('~4,18! 12,32 4,54! -4,32',)]; pl('~-20,52! 4,66! 26,50! 24,66 4,80! -16,66', 'gold:d07c0c', 'gold:f8d860', 9, 4); X('leg', 76, 88, 'cloth:841034', t=4, b=3); zig(84, 5, 'cloth:98143c', 14, -70, 70, 4, t=5)
    with bt('leather:6c2030', None, 'leather:943848', [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 48), 'leather:34101a'):   # Chromatic Boots
        I('-66,37 66,37', 2.4, 'leather:d07c74'); Z('~-14,38 14,38 10,72 -10,72', 1.6, 6); X('boot', 47, 52, 'leather:58182a', t=5, b=2); pl('~-6,68! 6,68! 10,90 0,104! -10,90', 'leather:c48070', 'leather:7c2c34', 7, 3); [P2(q, 'leather:7c2838', t=5, b=3) for q in ('~8,76! 14,66 20,76! 24,98 12,108!',)]; X('boot', 100, 105, 'leather:58182a', t=5, b=2); P('~-44,124! -20,112 20,112 44,124! 48,140 0,132 -48,140', 'leather:7c2434', t=5, b=4); I('~-46,138 0,131 46,138', 2, 'leather:b05c5c'); toe('leather:64202c', 140, 4)
