# The bosses' own plate, sheets 111 to 116.
from bosskit import *
from suits_boss_plate2 import tall_boots, core_boots, talon_pads, notched, blessed, dignity

def wave_boots(m, cuff, hi, e, sole):
    """Tall, plain above, one lit sweep of leather down the shin with a pale edge (Glider's, Battlescar)."""
    with bt(m, None, cuff, [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 52), sole):
        P('~-16,58! 0,54 20,60! 24,84 10,104 -4,98! -18,80', hi, t=5, b=5, dome=True); l1('~-30,74 -14,96 4,104 22,92 34,68', 4, e); Z('~-6,62 10,62 10,84 -4,84', 1.6, 5); [lame(y, D(m, 0.9 + 0.25 * (i % 2)), 5, 8, 6) for i, y in enumerate((110, 118, 126))]; toe(D(m, 0.55), 134, 5)
def coil_boots(m, hi, e, sole):
    """Tall, a bent plate at the knee with a rounded eye in it, a waist and a second plate below (Valiance, the Resilient)."""
    with bt(m, None, None, [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 42), sole):
        pl('~-34,37! 34,37! 30,52 0,72! -30,52', D(m, 1.3), e, 6, 4, 3); pl('~-12,44! 0,40 12,44! 13,54 0,62 -13,54', hi, D(e, 1.2), 8, 4, 2.2); [ln(q, 2.4, e) for q in ('~32,56 24,74 26,98', '~10,74 14,84 8,100')]; pl('~-10,78! 0,74 10,78! 14,100 -14,100', D(m, 1.35), None, 6, 4); X('boot', 99, 105, D(m, 0.6), t=5, b=2); toe(D(m, 0.5), 134, 5); I('~-46,126 0,118 46,126', 2.4, e)

with suit('plate111', 'knight'):
    with pd('crystal:b4a4d8', 'gold:a88434', 1, 4.4, 'gold:7c6024', long=0.34, wide=0.36):   # Pauldrons of the Argent Sentinel: lilac crystal set in gold
        zig(60, 8, 'gold:a88434', 7, -46, 46, 10, t=7); [l1(q, 2, 'crystal:f0e8ff') for q in ('-24,8 -8,26 -18,48', '10,4 2,28 22,46', '30,14 20,30')]
    for q, r in (('0.36,1.32,0.0 0.44,1.54,0.02 0.50,1.68,0.03', 0.06), ('0.42,1.30,0.09 0.56,1.46,0.12 0.64,1.54,0.13', 0.05), ('0.42,1.30,-0.09 0.56,1.46,-0.12 0.62,1.58,-0.13', 0.05), ('0.48,1.24,0.0 0.64,1.32,0.0 0.76,1.34,0.0', 0.05), ('0.46,1.20,0.12 0.60,1.20,0.15 0.68,1.18,0.17', 0.04)): horn(q, [r * 0.7, r, 0.004], 'glow:c4a8ff' if r == 0.06 else 'crystal:c4b0ec', slot='shoulders', on='upperarm.l', sides=4, flat=0.7)
    BD_, BO, TL = 'leather:2c1a12', 'bone:9c7a50', 'glow:1c9c8c'
    with ch(BD_, 'copper:7c4c28', BD_, 'leather:22140e'):   # Chestguard of the Warlord: a rib cage, a skull at its heart
        P2('~2,8! 40,2 78,10! 86,40 74,66 60,96 50,120! 4,124!', 'leather:4a2e1c', t=4, b=4); [ln(f'~4,{y+8} 30,{y+2} 60,{y-6} 82,{y+4}', 5, BO) for y in (20, 32, 46, 82, 94)]; [P(f'~-9,{y} 0,{y-6} 9,{y} 0,{y+7}', 'bone:b8986c', t=9, b=3) for y in (16, 28, 40, 90, 102, 114)]; P2('~14,104! 44,98 58,108! 44,122 18,120', BO, t=6, b=4); P('~-17,52! 0,46 17,52! 20,66 11,74 9,86! -9,86! -11,74 -20,66', 'bone:c4a878', t=11, b=6, dome=True); [O(s * 7, 64, 4, 'black:0a0604', set='bone:8c6c44') for s in (1, -1)]; P('-2.5,71 2.5,71 0,77', 'black', t=5, b=1); [I(f'{x},79 {x},86', 1.4, 'leather:4a2e1c') for x in (-5, 0, 5)]; [P2(q, TL, t=8, b=2) for q in ('~62,24! 74,26 72,40! 64,36!', '~70,46! 80,44 76,58!')]
    sl(BD_, 'copper:5c3820'); co(BD_, 'copper:7c4c28')
    with br('leather:4a3222', 'copper:7c5030', y=(62, 109), w=5):   # Bracers of Justice: a violet stone in crossed bands
        [l1(q, 4.4, 'leather:7c5a3c') for q in ('~-20,66 37,86 73,102', '~73,68 37,86 -10,104')]; [P(f'~{x-12},86 {x},76 {x+12},86 {x},96', 'steel:7c7480', t=5, b=3) for x in (-4, 74, -72)]; gem(37, 86, 8, 'gem:a03cc0', 'copper:8c603c')
    with gl('leather:5c2410', None, 'leather:7c3414', 'black:180804', GCUFF, y=58):   # Gauntlets of Martial Perfection
        rim('hand', 57, 66, 'copper:a04c1c', 8); [P(f'{x},{y-6} {x+5},{y} {x},{y+6} {x-5},{y}', 'glow:0c8c54', t=5, b=2) for x, y in ((20, 78), (54, 78), (37, 72), (28, 90), (46, 90), (-10, 82), (-40, 82))]; rim('hand', 97, 105, 'copper:a04c1c', 7); pl('~12,108! 37,102 62,108! 58,124 37,134! 16,124', 'crystal:30c08c', 'copper:a8541c', 7, 5, 3); [P(f'~{x-6},140! {x},136 {x+6},140! {x},151!', 'crystal:1c9c64', t=5, b=2) for x in (2, 25, 48)]
    with wb('leather:5c4630', 'copper:9c8058', w=5):   # Girdle of Truth
        [l1(q, 4, 'bone:a88c64') for q in ('~10,108 16,121 10,134', '~-10,108 -16,121 -10,134', '~40,112 62,118 90,130', '~-40,112 -62,118 -90,130', '~22,134 40,124 60,132', '~-22,134 -40,124 -60,132')]; pl('~-13,104! 13,104! 11,138 -11,138', 'bone:8c7450', 'bone:c0a478', 8, 3); gem(0, 121, 7, 'gem:7c3cb0', 'bone:c0a478', 11)
    HJ, HL = 'steel:5c4c46', 'cloth:8c549c'
    with hp(HJ, 'copper:a87850', band='copper:906643'):   # Legplates of the Holy Juggernaut
        cod('copper:906643', 'copper:c89868', 128, 172, 24); gem(0, 144, 7, 'gem:ad6bad', 'copper:c89868'); tasset('copper:7c5638', 'copper:c89868'); l1('~50,150 70,146 88,150', 2.4, HL); l1('~52,160 70,156 88,160', 2.4, HL)
    with lg(HJ, 'copper:906643'): pl('~-26,-2! 6,-6 42,0! 44,28 12,44! -22,30', 'copper:7c5638', 'copper:c89868', 5, 5); l1('~-10,8 12,16 32,8', 2.4, HL); l1('~-6,18 12,26 28,18', 2.4, HL); knee('copper:a0744c', 'copper:d8a878', 57, 1.15); gem(0, 56, 4.5, 'gem:ad6bad', 'copper:c89868'); shin('copper:7c5638', 'copper:c89868', 73, 88)
    coil_boots('leather:5c4834', 'steel:7c7484', 'copper:a08058', 'black:141216')   # Boots of Valiance

with suit('plate112', 'knight'):
    with pd('copper:a05424', 'copper:c4a080', 2, 3, 'copper:7c3c18', long=0.33, wide=0.36):   # Glimmering Steel Mantle: a bronze dragon's head, burning, on each shoulder
        [P(f'~{x-6},{y} {x},{y-5} {x+6},{y} {x},{y+6}', 'crystal:1cb09c', t=9, b=2) for x, y in ((0, 58), (-26, 54), (26, 54))]; [ln(q, 2.4, 'copper:e08c3c') for q in ('~-30,20 -10,12 6,22 24,14', '~-24,36 0,28 24,38')]; P2('~34,0! 50,0! 50,30! 38,26!', 'cloth:7c60a0', t=8, b=3)
    horn('0.22,1.26,0.02 0.26,1.44,0.0 0.28,1.66,-0.02 0.22,1.80,-0.02', [0.07, 0.065, 0.045, 0.006], 'horn:8c6450', slot='shoulders', on='upperarm.l'); horn('0.44,1.34,-0.10 0.48,1.46,0.0 0.52,1.48,0.12 0.54,1.42,0.24', [0.09, 0.12, 0.10, 0.05], 'copper:b4602c', slot='shoulders', on='upperarm.l', flat=0.85); horn('0.52,1.34,0.06 0.55,1.32,0.16 0.56,1.32,0.24', [0.05, 0.045, 0.02], 'copper:8c4420', slot='shoulders', on='upperarm.l')
    for q in ('0.46,1.52,0.0 0.44,1.64,-0.08 0.40,1.70,-0.18', '0.54,1.50,-0.02 0.56,1.62,-0.10 0.58,1.66,-0.20', '0.50,1.54,0.12 0.51,1.60,0.10 0.52,1.64,0.05'): horn(q, [0.04, 0.03, 0.003], 'gold:e8a040', slot='shoulders', on='upperarm.l')
    horn('0.53,1.38,0.14 0.55,1.37,0.20 0.56,1.36,0.23', [0.035, 0.03, 0.004], 'glow:ffb020', slot='shoulders', on='upperarm.l'); [horn(f'{0.475+k*0.09:.3f},1.485,0.135 {0.47+k*0.10:.3f},1.49,0.15', [0.022, 0.016], 'glow:40f0c0', slot='shoulders', on='upperarm.l', sides=5) for k in (0, 1)]
    HB, HG_ = 'leather:4a3018', 'gold:a07c28'
    with ch('leather:6c5a4c', HG_, HB, 'gold:6c4c14'):   # Heroic Judicator's Chestguard
        P2('~0,-4! 60,-4! 40,22 22,40 0,46!', HB, t=5, b=4); [ln(q, 4.4, HG_) for q in ('~62,-2 42,22 22,40 0,46', '~70,2 80,30 72,54 44,64 22,60')]; pl('0,28 12,44 0,64 -12,44', 'gold:8c6418', 'gold:d8b04c', 10, 3); gem(0, 45, 4.4, 'gem:7cc020', 'gold:d8b04c'); P2('~2,66! 30,60 62,70! 74,96 60,120! 4,122!', 'gold:7c5414', t=6, b=6, dome=True); [ln(q, 3.6, 'gold:c09838') for q in ('~2,70 18,84 6,104', '~26,66 40,84 34,104 18,118', '~56,72 60,92 50,114')]; P('~-7,74! 7,74! 5,100 0,112! -5,100', 'gold:c8a040', t=9, b=4); [gem(s * 34, 92, 2.6, 'gem:6cb020', 'gold:c8a040') for s in (1, -1)]
    with sleeves(): X('arm', 6, 54, 'leather:5c4a3c', t=2); pl('~2,8! 37,2 72,8! 66,30 37,42! 8,30', 'gold:9c8030', 'gold:d0b050', 6, 6, 3); [l1(q, 2.6, 'leather:4a3018') for q in ('~20,14 34,22 28,32', '~56,14 42,22 48,32')]; rim('arm', 46, 55, 'gold:6c4c18')
    with collar(lean=0.14, root=8): P('~-200,-20! -40,-18 0,-4 40,-18 200,-20! 200,14! -200,14!', HB, t=4, b=3); I('~-200,-17 -40,-15 0,-1 40,-15 200,-17', 2.8, 'copper:7c4c24')
    with br('crystal:0c7c48', 'leather:6c2c14', w=9):   # Bladespire Warbands: emerald in dark copper
        [l1(q, 5, 'leather:7c3418') for q in ('~-73,102 -20,82 20,72 73,72', '~20,72 50,92 73,102', '~-73,72 -50,90 -20,82')]; [Z(f'~{x-8},{y-4} {x+8},{y-4} {x+4},{y+5} {x-6},{y+5}', 1.7, 3) for x, y in ((44, 80), (10, 90))]; I('-73,97 73,97', 2, 'crystal:20c07c')
    with gl('steel:54546c', None, 'steel:64647c', 'black:141420', GDRUM, y=60):   # Glorious Gauntlets of Crestfall
        rim('hand', 59, 72, 'gold:b8944c', 9); [l1(q, 3, 'gold:c89c4c') for q in ('~14,74 20,84 16,94', '~24,74 30,86 26,96', '~60,74 54,84 58,94')]; rim('hand', 94, 106, 'gold:b08844', 8); P('~10,112 37,107 64,112! 58,126 37,134 16,126', 'gold:a07c3c', t=6, b=4, dome=True); [P(f'~{x-7},138 {x},134 {x+7},138 {x+6},150 {x-6},150', 'steel:70708c', t=5, b=3) for x in (2, 25, 48)]
    with wb('leather:5c2414', 'copper:a05c34', w=5):   # Girdle of the Invulnerable
        [pl(f'~{s*a},113! {s*b},113! {s*(b+5)},129! {s*(a+8)},129!', 'cloth:3c2c44', 'copper:a86034', 6, 3) for a, b in ((28, 64), (76, 108), (120, 152), (164, 190)) for s in (1, -1)]; pl('~-20,109! 20,109! 14,132! -14,132!', 'cloth:4a3858', 'copper:c8784c', 8, 4, 2.6)
    with hp('steel:1e2628', 'steel:5c7c80', band='steel:3c5054'):   # Felfury Legplates: black steel, embers under the edges
        pl('~-9,126! 9,126! 12,140 0,152! -12,140', 'cloth:8c2c18', 'steel:6c9090', 7, 3); [ln(q, 2.6, 'steel:5c8488') for q in ('~12,128 34,142 30,168', '~40,126 60,140 100,134', '~36,170 60,150 104,154')]; plates(['~40,148! 80,142! 84,158 56,170!'], 'steel:2a3436', None, 5, 4); P2('~44,152! 60,148 56,160!', 'cloth:a8381c', t=6, b=2)
    with lg('steel:1e2628', None, 66):
        plates(['~4,4! 30,0! 40,20 22,40 8,24!'], 'cloth:8c2814', 'steel:5c8488', 5, 5, 2.6) if 0 else pl('~-10,2! 14,-2 34,6! 28,24 12,42! -4,24', 'cloth:8c2814', 'steel:5c8488', 5, 5, 2.8); Z('~2,8 20,8 14,28 6,24', 1.6, 4); [ln(q, 2.6, 'steel:5c8488') for q in ('~-40,4 -20,24 -28,46', '~46,6 40,30 50,48', '~-10,46 12,42 34,48')]; [P(f'~{x-3},{66}! {x-2},54 {x},44! {x+2},54 {x+3},66!', 'steel:7cacac', t=6, b=1.5) for x in (-8, 26)]; [ln(q, 2, 'cloth:c4481c') for q in ('~-26,30 -18,42', '~40,36 34,46')]; rim('leg', 60, 68, 'steel:3c5054', 6)
    wave_boots('leather:4a1c18', 'leather:2a1614', 'leather:6c2c20', 'steel:9c7c80', 'leather:1a0e0e')   # Glider's Greaves

with suit('plate113', 'knight'):
    with pd('leather:241c10', 'gold:8c6c24', 1, 5, 'leather:1c160c', long=0.33, wide=0.38, start=34, end=-40):   # Pauldrons of Abyssal Fury: black wings framed in old gold
        [ln(q, 3, 'gold:a88430') for q in ('~-26,14 -10,10 -4,24 -14,30 -18,22', '~26,14 10,10 4,24 14,30 18,22', '~-20,44 0,36 20,44')]
    blade('-0.16,1.26 0.14,1.26 0.10,1.42 0.0,1.56 -0.08,1.42', 'gold:7c6020', slot='shoulders', on='upperarm.l', both=True, x=0.20)
    for k, (a, h) in enumerate(((0.44, 1.56), (0.58, 1.52), (0.70, 1.42), (0.74, 1.26))): horn(f'0.40,{1.28 if k<3 else 1.22},0.0 {(0.40+a)/2+0.03:.2f},{(1.28+h)/2-0.01:.2f},0.0 {a},{h},0.0', [0.12, 0.10, 0.006], 'gold:8c6c24' if k % 2 else 'leather:3a2e14', slot='shoulders', on='upperarm.l', flat=0.3, sides=5)
    ED, EC, ES_ = 'leather:221c22', 'copper:7c5434', 'steel:6c6c7c'
    with ch(ED, EC, 'leather:2a2229', 'steel:3c3a46'):   # Eregos' Ornamented Chestguard: steel plates strapped in crossed bronze
        plates(['~8,14! 40,8 72,16! 78,40 50,52 20,44!', '~4,74! 40,70 60,74! 58,92! 4,92!', '~4,98! 56,96! 52,118! 4,118!'], ES_, 'steel:9898a8', 5, 5); [P(q, EC, t=8, b=3) for q in ('-70,14 -58,6 68,66 60,78', '70,14 58,6 -68,66 -60,78')]; [I(q, 1.6, 'copper:b48458') for q in ('-64,12 62,70', '64,12 -62,70')]; O(0, 42, 11, 'steel:8c8c9c', set='copper:a07040'); O(0, 42, 5, 'copper:a87c4c'); [P(f'~-52,{y}! 52,{y}! 50,{y+9}! -50,{y+9}!', EC, t=7, b=3) for y in (80, 100)]; [O(x, y, 2.4, 'copper:c49c6c') for x in (-40, -14, 14, 40) for y in (84.5, 104.5)]; [O2(x, y, 2.6, 'copper:c49c6c') for x, y in ((50, 18), (30, 28), (50, 62))]
    sl(ED, 'leather:3a2a28', 48); co('steel:3c3a46', 'steel:7c7c8c', y=-14)
    with br('cloth:2c1c30', 'leather:4a2418', w=6):   # Bracers of Eradication: flame curls
        [l1(q, 3, 'copper:9c5424') for x in (37, -20, -68) for q in (f'~{x-16},98 {x-14},84 {x-4},76 {x-6},86 {x},92', f'~{x+2},100 {x+4},88 {x+16},80 {x+13},90 {x+20},96', f'~{x-6},100 {x},94 {x+8},102')]
    with gl('leather:26401c', None, 'leather:2c5428', 'leather:0c1808', GCUFF, y=58):   # Royal Gauntlets of Silvermoon
        X('hand', 108, 173, 'leather:2c5c20', t=2, pat=('drake', 9, 12)); fingers('leather:0c1c08'); rim('hand', 57, 65, 'leather:3c2c28', 8); P('~8,68! 66,68! 58,86 37,94 16,86', 'leather:3c7434', t=5, b=6, dome=True); [ln(q, 4, 'steel:6c5c58') for q in ('~4,72 14,92 34,102', '~70,72 60,92 40,102', '~-60,72 -40,92 -10,98')]; pl('~14,100! 37,92 60,100! 54,112 37,120! 20,112', 'leather:4a3830', 'steel:7c6c64', 7, 4, 2.6)
    with wb('leather:1c1c22', 'steel:44444c', w=4):   # Belt of Seething Fury
        [P(f'{s*x-13},113 {s*x+13},113 {s*x+11},129 {s*x-11},129', 'leather:2a2a32', t=5, b=3) for x in (46, 78, 110, 142, 174) for s in (1, -1)]; pl('~-26,105! 26,105! 20,121 24,137! -24,137! -20,121', 'gold:8c6c1c', 'gold:d0a83c', 8, 4, 2.6); P('~-15,111! 15,111! 12,130! -12,130!', 'leather:2a2210', t=5, b=3); [I(f'-10,{y} 10,{y}', 2.4, 'gold:b8902c') for y in (117, 124)]
    ST, SO = 'leather:4e2a1a', 'steel:a5b4b0'
    with hp(ST, SO, band='steel:7c8886'):   # Staggering Legplates
        pl('~-20,130! 0,136 20,130! 14,158 0,174! -14,158', 'cloth:c04c14', SO, 6, 3); P2('~28,132! 104,126! 104,142! 30,150!', 'steel:88948f', t=5, b=4); P2('~34,150! 104,144! 104,160! 40,168!', 'steel:a5b4b0', t=6, b=4); [O2(x, 139, 2.6, 'cloth:db5718') for x in (44, 66, 88)]
    with lg(ST, SO): P('~-30,0! 6,-6 44,0! 44,14! 6,10 -30,16!', 'steel:a5b4b0', t=6, b=4); P('~-28,20! 6,14 42,18! 40,32! 6,30 -26,36!', 'steel:88948f', t=5, b=4); I('~-28,17 6,11 43,15', 2, 'cloth:db5718'); knee('steel:98a6a2', 'cloth:db5718', 58, 1.1); [rim('leg', y, y + 6, 'steel:88948f', 5) for y in (74, 82)]
    wave_boots('leather:4c1c16', 'leather:301814', 'leather:742c1c', 'steel:9c7074', 'leather:200e0c')   # Battlescar Boots

with suit('plate114', 'knight'):
    with pd('gold:8a6317', 'steel:b9c3cc', 2, 3, 'steel:7c848c', long=0.33, wide=0.36):   # Pauldrons of Sacrifice
        pl('~-18,4! 0,0 18,4! 22,30 0,50! -22,30', 'steel:98a2ac', 'steel:d8e0e8', 8, 5); P('~-7,12! 0,6 7,12! 9,26 0,40! -9,26', 'glow:58b0ea', t=10, b=2); [l1(q, 2, 'gold:c49a3c') for q in ('~-44,10 -30,24 -40,40', '~44,10 30,24 40,40')]
    horn('0.24,1.30,0.0 0.30,1.44,0.0 0.40,1.54,0.0', [0.06, 0.045, 0.004], 'gold:a87c24', slot='shoulders', on='upperarm.l', flat=0.6)
    SF, SB, GB = 'steel:241c30', 'steel:4c6078', 'glow:2ca0ff'
    with ch(SF, 'steel:5c7088', SF, 'steel:1c1826'):   # Scourgelord's Frigid Chestplate: a skull on crossed runed straps
        plates(['~6,68! 44,62 58,74! 54,96 44,120! 4,122!'], SB, 'steel:7c94ac', 5, 5); [I(f'{x},74 {x},118', 2, 'steel:2a3444') for x in (-34, -22, -10, 10, 22, 34)]; [(P(q, 'copper:5c4038', t=8, b=3)) for q in ('-72,16 -62,8 66,66 58,76', '72,16 62,8 -66,66 -58,76')]; [I(q, 2.2, GB) for q in ('-60,16 -48,24 -50,18 -38,30', '60,16 48,24 50,18 38,30', '36,52 48,60 46,52 56,64', '-36,52 -48,60 -46,52 -56,64')]; P('~-22,26! 0,18 22,26! 25,44 14,54 11,70! 0,74 -11,70! -14,54 -25,44', 'steel:a0acb8', t=12, b=7, dome=True); [gem(s * 9, 42, 5, 'glow:2c60ff', 'steel:3c4858') for s in (1, -1)]; P('-3,52 3,52 0,59', 'black', t=5, b=1); [I(f'{x},63 {x},71', 1.5, 'steel:3c4858') for x in (-6, -2, 2, 6)]; P('~-40,98! 40,98! 38,107! -38,107!', 'copper:5c4038', t=7, b=3); [P(f'{x-5},100 {x+5},100 {x+3},105 {x-3},105', GB, t=8, b=1) for x in (-24, 0, 24)]; P2('~14,4! 34,2 40,14 22,20!', SB, t=6, b=3)
    sl(SF, 'steel:3a3048', 48); co('steel:3a3a50', 'steel:6c84a0', y=-16)
    with br('steel:28183c', 'cloth:4a2468', w=9):   # Blessed Adamantite Bracers
        [l1(q, 3.4, 'steel:4a3c5c') for q in ('~-73,78 -30,92 8,80', '~-73,92 -30,82 8,96')]; pl('~22,72! 52,72! 56,86 37,102! 18,86', 'cloth:a02c1c', 'cloth:6c3c98', 7, 3, 2.6); P('~30,76! 44,76! 46,84 37,94! 28,84', 'gold:e08c3c', t=8, b=3)
    with gl('leather:221a14', None, 'leather:2c241a', 'black:080604', GCUFF, y=58):   # Gauntlets of Enforcement
        rim('hand', 57, 66, 'copper:4c3828', 8); pl('~14,70! 60,70! 56,92 37,98 18,92', 'copper:6c2c18', 'copper:5c4430', 5, 4); [O(x, y, 2.8, 'glow:d89c18') for x, y in ((-10, 74), (-16, 82), (-10, 90), (72, 78), (72, 88))]; rim('hand', 98, 106, 'leather:3c2c20', 6); pl('~14,110! 37,104 60,110! 54,124 37,132 20,124', 'leather:3a2c20', 'copper:5c4430', 6, 4); O(37, 116, 2.6, 'glow:c07c18')
    with wb('cloth:34246c', 'gold:b88c20', w=5):   # Girdle of Hope
        X('belt', 125, 131, 'steel:c0b8c8', t=4, b=2) if 0 else None; pl('0,140 -19,108 19,108', 'gold:a87c18', 'gold:f0c840', 9, 4, 3); pl('0,131 -9,113 9,113', 'gem:e08c28', None, 11, 2); [(ring(s * 28, 119, 7, 'gold:d8ac2c', 3), ln(f'~{s*38},124 {s*52},112 {s*66},118 {s*80},112', 3.4, 'gold:d8ac2c'), ln(f'~{s*22},130 {s*44},130 {s*62},126', 2.6, 'steel:c4bcd0')) for s in (1, -1)]; [scroll('belt', 121, 5, 'gold:c89c28', 18, 1.6, lo, hi) for lo, hi in ((90, 198), (-198, -90))]
    BV_, BE = 'steel:28203a', 'steel:4a4668'
    with hp(BV_, BE, band='steel:342c48'):   # Bolstered Legplates
        plates(['~14,130! 50,124 104,128! 100,150 50,152 20,144!', '~20,150! 60,156 104,152! 90,178! 30,178!'], 'steel:342c4a', BE, 5, 5); cod('steel:3c3452', BE, 132, 172, 16); O(0, 140, 2.6, 'glow:3c8cf0'); [O2(x, y, 1.8, 'glow:3c8cf0') for x, y in ((92, 136), (94, 144), (30, 164))]
    with lg(BV_, BE): [pl(f'~-34,{y}! 6,{y-6} 46,{y}! 44,{y+16} 6,{y+22} -30,{y+16}!', 'steel:342c4a', BE, 5 + i * 0.4, 5) for i, y in enumerate((2, 18, 34))]; pl('~-22,52! 4,48 28,52! 24,66 4,74! -18,66', 'steel:40385c', BE, 8, 5); ln('~-34,70 4,78 40,70', 3.4, 'copper:c09c6c'); [O(x, 26, 1.8, 'glow:3c8cf0') for x in (48, 52)]; shin('steel:342c4a', BE, 80, 88)
    coil_boots('leather:34202c', 'cloth:9c3c14', 'copper:94542c', 'black:100a10')   # Boots of the Resilient

with suit('plate115', 'knight'):
    with pd('cloth:5a1c14', 'steel:5c7470', 2, 3.4, 'steel:3c5450', long=0.34, wide=0.38):   # Pauldrons of Perseverance: black fangs over red steel, a green fume
        P('~-51,-6 0,-11 51,-6! 51,6! 0,1 -51,6!', 'steel:44544f', t=9, b=3); [O(x, 24, 4, 'glow:78e020', set='steel:2a3a34') for x in (-18, 0, 18)]; P('~-44,72! -20,80 0,74 20,80 44,72! 44,84! -44,84!', 'steel:a8d0c8', t=7, b=3)
    horn('0.22,1.28,0.0 0.26,1.46,0.02 0.34,1.60,0.04', [0.10, 0.08, 0.004], 'steel:3c4a46', slot='shoulders', on='upperarm.l', flat=0.35, sides=5); [horn(f'0.44,1.34,{z} 0.58,1.40,{z*1.2} 0.68,1.34,{z*1.4}', [0.05, 0.045, 0.003], 'steel:4c6460', slot='shoulders', on='upperarm.l', flat=0.6) for z in (0.11, -0.11)]; horn('0.36,1.42,-0.02 0.38,1.54,-0.02 0.44,1.62,-0.02', [0.045, 0.035, 0.003], 'glow:8cf02c', slot='shoulders', on='upperarm.l')
    BL, BZ = 'steel:4c6ca4', 'gold:6c5830'
    with ch(BL, BZ, BL, 'steel:3c5484'):   # Chestpiece of High Treason: blue steel, bronze edged, layer over layer
        [pl(q, 'steel:5a7cb4', BZ, 5 + i * 0.5, 5, 3.4) for i, q in enumerate(('~-56,104! 0,112 56,104! 54,122! 0,128 -54,122!', '~-58,84! 0,94 58,84! 58,102! 0,110 -58,102!', '~-60,66! 0,78 60,66! 60,82! 0,92 -60,82!'))]; plates(['~2,40! 30,30 78,28! 84,52 50,66 4,74!'], 'steel:5a7cb4', BZ, 7, 7, 3.4); P2('~0,14! 36,6 74,-4! 88,10 80,24! 40,26 14,34 0,46!', 'steel:4a6494', t=9, b=5); I2('~0,46 14,34 40,26 80,24 88,10', 3.4, BZ); [S2(q, 5, 0.35, 0.5) for q in ('~10,50 40,44 70,42', '~6,20 36,14 66,6')]
    with sleeves(): X('arm', -4, 52, BL, t=2); pl('~2,-2! 37,-8 72,-2! 68,14 37,24 6,14', 'steel:5a7cb4', BZ, 6, 6, 3.4); pl('~-73,30! 73,30! 73,48! -73,48!', 'steel:5474ac', BZ, 5, 4, 3); [O(x, 39, 2.4, 'steel:a0b8d8') for x in (12, 37, 62)]
    with collar(lean=0.14, root=8): P('~-200,-18! -50,-16 0,-4 50,-16 200,-18! 200,14! -200,14!', 'steel:5a7cb4', t=4, b=3); I('~-200,-15 -50,-13 0,-1 50,-13 200,-15', 3, BZ)
    with br('leather:513924', 'leather:9b896a', w=9):   # Bracers of Hidden Purpose
        lace(37, 74, 100, 9, 'leather:dfdccf', 4); [P(f'~{x-10},76! {x+10},76! {x+6},98! {x-6},98!', 'leather:7c6446', t=5, b=3) for x in (4, -24, -52)]; stitch('-73,72 73,72', 'leather:dfdccf')
    with gl('leather:362414', 'leather:92884e', 'leather:4a3420', 'black:100a06', GDRUM, back='leather:7c7040'):   # Borderland Fortress Grips: a wall and its towers
        [P(f'{x-8},93 {x-8},79 {x-4},79 {x-4},83 {x+4},83 {x+4},79 {x+8},79 {x+8},93', 'leather:92884e', t=6, b=2.5) for x in range(-60, 73, 24)]; [P(f'{x-2},87 {x+2},87 {x+2},93 {x-2},93', 'glow:ba4c12', t=7, b=1) for x in range(-60, 73, 24)]
    with wb('copper:7c5830', 'steel:c6c49c', w=6):   # Flame-Bathed Steel Girdle
        flames('belt', 129, 14, 'gold:d5ba12', 15, seed=3); pl('~-20,107! 20,107! 23,121 0,141! -23,121', 'steel:a8a684', 'steel:e4e2bc', 9, 4); P('~-9,131! -13,120 -4,110! 0,116 6,108! 13,120 9,131!', 'glow:f0a014', t=10, b=2)
    EV, EG = 'steel:4a423c', 'leather:1c2c28'
    with hp(EV, 'steel:7c7064', band=EG):   # Legplates of the Endless Void
        [I(f'{x},117 {x},126', 1.6, 'leather:34504a') for x in range(-196, 200, 9)]; cod('steel:5c5248', 'steel:847868', 130, 174, 24); [l1(q, 1.8, 'black:14100e') for q in ('0,134 0,166', '~0,146 14,138 22,140', '~0,146 -14,138 -22,140')]; tasset('steel:544a42', 'steel:847868')
    with lg(EV, None, 68): pl('~-28,0! 10,-4 42,2! 44,22 10,28! -26,22', 'steel:5c5248', 'steel:847868', 5, 5); pl('~-24,26! 10,32 42,26! 38,44 8,48! -22,42', 'steel:544a42', 'steel:847868', 6, 5); [ring(s, 24, 7, 'steel:948876', 2.6) for s in (46,)]; pl('~-16,48! 8,44 28,48! 24,62! -14,62!', EG, 'steel:847868', 6, 3); rim('leg', 62, 70, 'steel:3a342e', 6)
    with bt('steel:48464e', None, 'steel:5c5a64', [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 46), 'steel:1e1c22'):   # Pearl Inlaid Boots: a pearl in a silver star
        pl('~-30,40! -8,46 0,38 8,46 30,40! 28,64 22,92 0,102! -22,92 -28,64', 'cloth:343468', 'gold:8c7024', 6, 3, 3.4); [P(q, 'steel:a8a8b8', t=8, b=3) for q in ('0,44 7,62 0,72 -7,62', '-22,52 -8,66 -10,72', '22,52 8,66 10,72', '-16,92 -4,76 0,80', '16,92 4,76 0,80')]; O(0, 72, 7.5, 'gold:a08430', ry=9.5); O(0, 72, 4.6, 'crystal:e8e4f4', ry=6.4); rim('boot', 100, 106, 'gold:8c7024', 6); pl('~-20,116! 0,112 20,116! 16,128 -16,128', 'steel:5c5a64', 'gold:8c7024', 6, 3, 2.4); toe('steel:3c3a42', 138, 4)

with suit('plate116', 'knight'):
    with pd('steel:5c545c', 'copper:7c5834', 2, 5, 'leather:4a2c1c', long=0.34, wide=0.40, start=30, end=-62):   # Discarded Silver Hand Spaulders: battered steel in riveted bronze, spiked
        P('~-51,-6 0,-11 51,-6! 51,8! 0,3 -51,8!', 'leather:5c3420', t=9, b=3); [O(x, y, 3, 'copper:b08c5c') for x, y in ((-44, 18), (44, 18), (-42, 38), (42, 38), (-16, 58), (16, 58), (0, 60))]; [I(f'~{x-6},84 {x},92 {x+6},84', 3, 'copper:8c6034') for x in (-24, 0, 24)]
    for q in ('0.30,1.36,0.06 0.34,1.50,0.08 0.38,1.62,0.10', '0.38,1.36,-0.04 0.46,1.48,-0.06 0.54,1.58,-0.08', '0.44,1.30,0.08 0.56,1.38,0.11 0.66,1.44,0.13', '0.28,1.36,-0.10 0.30,1.48,-0.13 0.32,1.58,-0.16'): horn(q, [0.05, 0.03, 0.003], 'steel:a4acb8', slot='shoulders', on='upperarm.l', sides=5)
    TF, TP, TC = 'copper:4c2c20', 'copper:8c6a5c', 'copper:b07c5c'
    with ch(TF, TC, 'copper:5c382a', 'copper:3c221a'):   # Chestplate of Titanic Fury: a titan's face in old copper
        plates(['~14,10! 50,2 84,14! 92,44 72,64 40,56 22,34!'], TP, TC, 6, 7, 2.6, dome=True); pl('~-20,14! 0,8 20,14! 24,40 18,70 0,84! -18,70 -24,40', 'copper:9c7868', TC, 9, 6, 2.6); [P2(q, 'copper:3c2018', t=5, b=2) for q in ('~4,34! 18,28 18,36 8,40!',)]; [P2('~6,35 15,31 14,35 8,38', 'glow:f0b060', t=7, b=1)]; P('-3,38 3,38 4,54 -4,54', TP, t=11, b=2); I('~-10,64 0,60 10,64', 2.4, 'copper:3c2018'); [P(f'~{x-4},68! {x+4},68! {x},{92-abs(x)*0.7:.0f}!', TP, t=8, b=2.5) for x in (-12, -4, 4, 12)]; [pl(f'~-58,{y}! 0,{y+8} 58,{y}! 56,{y+12}! 0,{y+20} -56,{y+12}!', D(TP, 0.8), TC, 5, 4) for y in (108, 92)] if 0 else plates([f'~22,{y}! 60,{y-6}! 58,{y+10}! 18,{y+16}!' for y in (88, 104)], D(TP, 0.8), TC, 5, 4)
    sl(TF, TC, 48); co('copper:5c382a', TC)
    with br('steel:262a38', 'steel:9a9ca4', w=8):   # Flamebeard's Bracers: a runed face of dark iron
        pl('~20,74! 54,74! 56,84 46,92 37,103! 28,92 18,84', 'steel:4c505e', 'steel:d0d2d8', 6, 4); [O(37 + s * 8, 81, 2, 'glow:f09030') for s in (1, -1)]; [I(f'~{37+k*4},90 {37+k*5},96 {37+k*3},100', 1.6, 'steel:c0c2ca') for k in (-1.6, 0, 1.6)]; [I(q, 2, 'steel:9a9ca4') for q in ('-60,76 -60,98', '-60,82 -52,76', '-60,90 -52,84', '-38,76 -38,98', '-38,76 -30,86 -38,92', '-16,98 -16,76 -8,98 -8,76')]
    with gl('steel:2e2e2e', 'steel:8a8a88', 'steel:5c5c5b', 'black:0a0a0a', GCUFF, back='steel:737372'):   # Horn-Tipped Gauntlets
        [P(f'~{x-6},98! {x+6},98! {x+2},84 {x},74! {x-3},86', 'bone:d9dacf', t=7, b=3) for x in range(-60, 73, 20)]; [P(f'~{x-5},142! {x+5},142! {x},158!', 'bone:d9dacf', t=6, b=3) for x in (2, 25, 48)]
    with wb('gold:6c4c12', 'gold:cfb850', w=5):   # Girdle of the Pallid Knight
        [pl(f'~{s*x-12},112! {s*x+12},112! {s*x+8},130! {s*x-8},130!', 'bone:bfbc98', 'gold:cfb850', 6, 3) for x in (42, 72, 102, 132, 162, 192) for s in (1, -1)]; pl('~-20,106! 0,101 20,106! 22,122 0,142! -22,122', 'bone:cac7a4', 'gold:e4cc64', 10, 5, 2.6); [O(s * 7, 117, 3.4, 'black:14100a', set='bone:9c9878') for s in (1, -1)]; [I(f'{x},126 {x},133', 1.6, 'gold:4a3410') for x in (-5, 0, 5)]
    DF, DG = 'steel:26262a', 'steel:4c4c54'
    with hp(DF, DG, band='steel:3c3a3a'):   # Deathforged Legplates: hanging black tassets, a gold rune on each
        zig(126, 6, 'leather:4a3828', 24, h=4, t=5, pat=('fur', 6)); P2('~30,130! 104,124! 112,174! 90,166! 74,178! 52,166! 34,176!', 'steel:303034', t=8, b=5, pat=('drake', 12, 16)); I2('~30,130 34,176 52,166 74,178 90,166 112,174 104,124', 2.6, 'steel:5c5c64'); [ln(q, 2.4, 'gold:c09020') for q in ('62,138 74,138 74,156', '62,138 62,150 74,156')]
    with lg(DF, None): X('leg', 6, 48, 'steel:2c2c32', t=3, b=2, pat=('drake', 11, 15)); zig(46, 6, 'steel:34343a', 12, -70, 70, 8, t=4); knee('steel:3c3c44', 'steel:64646c', 58, 1.15); pl('~-24,74! 0,70 24,74! 20,88! -20,88!', 'steel:3a3a42', 'steel:5c5c64', 5, 4); [I(f'{x},74 {x},86', 1.8, 'steel:5c5c64') for x in (-8, 8)]
    with bt('leather:1e1a16', None, None, [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 42), 'black:0a0908'):   # Myrmidon's Treads: black plates, light breaking between
        pl('~-34,37! 34,37! 26,66 4,86! -10,66 -30,56', 'steel:2c2824', 'leather:44403a', 6, 4); [l1(q, 1.8, 'glow:e0a01c') for q in ('~30,40 24,56 10,74', '~-12,72 -16,84 -10,98', '~18,76 22,88 16,100', '~28,66 32,80')]; [S(f'{x},38 {x*0.8},64', 4, 0.4, 0.5) for x in (-16, 0, 16)]; X('boot', 100, 105, 'black:0c0a08', t=5, b=2); [lame(y, 'steel:2a2622', 5, 9, 6) for y in (112, 122)]; toe('steel:1c1a18', 132, 5); I('~-30,126 -10,120 8,124', 1.6, 'glow:c08818')
