# The bosses' own leather, sheets 118 to 124.
from bosshide import *
from suits_set_warrior import scr, flat, fp, dish, BL
from suits_set_paladin import tilt, around
from suits_set_druid_c import bw, fur, HE
from suits_boss_leather3 import sq_, put, sf, sh, ball, hoop, shine, pet, rb, full, lit_, sk, TI, SH_
def pyre():
    """A hide cap stitched in green and drawn to a point before and behind, a grey stump on its front and a great pale horn off its back; white teeth on a violet band under it, an apron of brown scales to a shaggy hem, blue rings alight at its corners."""
    HD, GR, VI, SC, FR, TO = 'leather:5c5034', 'leather:3c5c40', 'leather:4c3c60', 'leather:6c4838', 'cloth:b4a890', BL('bone:d8d0c0')
    with sf(ar(0.32, 1.44, 1.10, 0.24, 0.04, sq=0.9), ar(0.50, 1.36, 0.98, 0.31, 0.04, sq=0.8), ar(0.72, 1.10, 0.70, 0.34, -0.02, sq=0.75), ar(0.82, 0.66, 0.34, 0.29, -0.10, sq=0.75), thick=0.03, step=(7, 7)):
        P('~-50,0 50,0 50,58 40,70 22,76 0,80 -22,76 -40,70 -50,58', SC, t=4, b=4, pat=('drake', 13, 12)); P('~-46,2 46,2 30,30 0,40 -30,30', 'leather:607040', t=5, b=8, pat=('drake', 13, 12)); scr(-46, 8, 46, 66, SC, 40, 4)
        P('-50,56 -40,66 -22,71 0,75 22,71 40,66 50,56 50,66 46,64 43,76 37,71 33,82 27,74 21,83 14,76 8,84 0,78 -8,84 -14,76 -21,83 -27,74 -33,82 -37,71 -43,76 -46,64 -50,66', FR, t=8, b=3); fur(-48, 48, 62, 78, FR, 120, 10, 3, 1.3)
    with sf(ar(0.27, 1.53, 1.06, 0.26, 0.08, sq=0.9), ar(0.45, 1.45, 1.04, 0.32, 0.08, sq=0.8), ar(0.585, 1.30, 0.96, 0.33, 0.02, sq=0.8), thick=0.03): full(VI, 5, 5); I('-50,74 50,74', 3, D(VI, 1.5)); scr(-48, 4, 48, 76, VI, 30, 5)
    with sf(ar(0.20, 1.60, 1.08, 0.25, 0.02, sq=1.0), ar(0.38, 1.55, 1.04, 0.32, 0.06, sq=0.9), ar(0.575, 1.40, 0.98, 0.33, 0.03, sq=0.8), thick=0.04, step=(6, 6)):
        P('-50,0 50,0 50,40 44,76 34,66 20,62 0,66 -20,62 -34,66 -44,76 -50,40', HD, t=6, b=5); [Z2(q, k, 8) for q, k in (('~4,14 24,10 30,40 8,46', 1.25), ('~30,20 46,20 44,50 32,46', 0.8))]; [S2(q, 7, 0.4, 0.45) for q in ('~4,20 16,28 28,26', '~20,44 32,38 42,44')]; scr(-46, 6, 46, 58, HD, 60, 7)
        Q = '-49,3 49,3 48,40 43,72 34,62 20,58 0,62 -20,58 -34,62 -43,72 -48,40'; I(Q, 9, D(GR, 0.5), closed=True); I(Q, 7, GR, closed=True)
        for a, b in (((49, 6), (44, 66)), ((-49, 6), (-44, 66)), ((-44, 3), (44, 3)), ((34, 62), (-34, 60))):
            n = 5 if a[1] != b[1] else 9
            for i in range(n): k = (i + 0.5) / n; x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k; I(f'{x-2.4:.1f},{y-2.6:.1f} {x+2.4:.1f},{y+2.6:.1f}', 1.7, 'cloth:a8c8a0')
    fur_ = lambda: (full(FR), fur(-48, 48, 6, 74, FR, 60, 18, 3, 1.3))
    with sf(ar(0.165, 1.63, 1.12, 0.22, 0.02), ar(0.20, 1.66, 1.10, 0.25, 0.02), ar(0.24, 1.57, 1.08, 0.26, 0.02), thick=0.03, step=(6, 20)): P(' '.join(f'{x},{(0 if i % 2 else 26)}' for i, x in enumerate(range(-50, 51, 5))) + ' 50,80 -50,80', FR, t=6, b=4); fur(-48, 48, 20, 74, FR, 70, 16, 3, 1.3)
    for o, u, z, l, w in ((0.60, 1.30, 0.0, 0.17, 0.046), (0.60, 1.26, 0.11, 0.15, 0.042), (0.60, 1.26, -0.11, 0.15, 0.042), (0.58, 1.14, 0.21, 0.15, 0.044), (0.58, 1.14, -0.21, 0.15, 0.044)): sh(f'{o},{u},{z} {o+0.08},{u-0.05},{z*1.15:.3f} {o+0.10},{u-l},{z*1.25:.3f}', [w, w * 0.95, 0.003], TO, sides=6, rings=5)
    for s in (1, -1):
        sh(f'0.56,1.02,{s*0.29} 0.64,0.99,{s*0.34} 0.70,0.84,{s*0.37}', [0.055, 0.05, 0.003], TO, sides=6, rings=5); [sh(f'{o},{u+0.03},{s*z} {o+0.02},{u-0.09},{s*(z+0.02):.3f}', [0.034, 0.026], TO, sides=6, rings=4) for o, u, z in ((0.38, 1.09, 0.325), (0.45, 1.05, 0.335), (0.51, 1.02, 0.33))]
        for o, u, r in ((0.225, 1.28, 0.034), (0.25, 1.19, 0.03), (0.34, 0.96, 0.046)): hoop(o, u, s * (0.30 if u > 1 else 0.335), r, 0.014, 'crystal:3c98c8', 6, 20, 330); shine(f'{o},{u},{s*0.33}', r * 2.0, '40b0ff', 0.35)
        sh(f'0.33,1.10,{s*0.31} 0.335,1.01,{s*0.33}', [0.03, 0.034], GR, sides=4, rings=3, flat=0.4); sh(f'0.35,0.90,{s*0.335} 0.38,0.78,{s*0.33}', [0.03, 0.026], D(GR, 0.7), sides=4, rings=3, flat=0.4)
    sh('0.40,1.40,0.14 0.41,1.47,0.30', [0.085, 0.078], 'stone:948c88', sides=6, rings=3); sh('0.41,1.468,0.297 0.4115,1.476,0.312', [0.074, 0.003], 'stone:b8b0ac', sides=6, rings=2)
    sh('0.38,1.38,-0.12 0.50,1.44,-0.24 0.66,1.44,-0.29 0.75,1.50,-0.27 0.74,1.62,-0.24 0.70,1.72,-0.23 0.74,1.86,-0.22', [0.08, 0.088, 0.082, 0.064, 0.042, 0.026, 0.003], BL('bone:c8bcac'), sides=8, rings=15)
def knave():
    """Quilted amber hide in iron frames: a stepped plate standing by the neck with four spikes on it, a red roll across the top with four more laid out over the arm, a bar before and behind, a spike at each corner and one at the hem."""
    QH, IR, RD, ST = 'leather:684a20', 'steel:44403c', 'leather:5c2418', BL('steel:7c7470')
    def quilt(x0, y0, x1, y1):
        P(f'{x0},{y0} {x1},{y0} {x1},{y1} {x0},{y1}', QH, t=5, b=6); [(S(f'~{x},{y} {x+7},{y+9} {x},{y+18}', 5, 0.3, 0.35), S(f'~{x+14},{y} {x+7},{y+9} {x+14},{y+18}', 5, 0.3, 0.35)) for x in range(int(x0), int(x1), 14) for y in range(int(y0), int(y1), 18)]; [Z(f'~{x+7},{y+2} {x+12},{y+9} {x+7},{y+16} {x+2},{y+9}', 1.3, 5) for x in range(int(x0), int(x1), 14) for y in range(int(y0), int(y1) - 8, 18)]; [O(x, y, 1.2, D(QH, 0.5)) for x in range(int(x0) + 7, int(x1), 14) for y in range(int(y0) + 18, int(y1), 18)]; scr(x0 + 1, y0 + 1, x1 - 1, y1 - 1, QH, 50, 5)
    R = [' '.join(f'{o},{u},{z}' for u, z in q) for o, q in ((0.27, ((1.73, 0.12), (1.73, 0.06), (1.74, 0), (1.73, -0.06), (1.73, -0.12))), (0.25, ((1.61, 0.17), (1.62, 0.08), (1.63, 0), (1.62, -0.08), (1.61, -0.17))), (0.24, ((1.40, 0.24), (1.50, 0.12), (1.52, 0), (1.50, -0.12), (1.40, -0.24))), (0.235, ((1.08, 0.31), (1.40, 0.24), (1.46, 0), (1.40, -0.24), (1.08, -0.31))))]
    with sf(*R, thick=0.045, step=(8, 8)):
        quilt(-50, 0, 50, 80); P('-50,0 50,0 50,30 40,30 36,24 -36,24 -40,30 -50,30', IR, t=8, b=5); [O(x, 13, 5, D(IR, 1.7), set=D(IR, 0.4)) for x in (-34, 0, 34)]; [P(f'{s*50},20 {s*42},20 {s*42},80 {s*50},80', IR, t=8, b=5) for s in (1, -1)]; scr(-48, 2, 48, 24, IR, 24, 4); I('-49,3 49,3', 2, D(IR, 1.7))
    with sf(ar(0.24, 1.50, 1.04, 0.31, 0.0, sq=0.9), ar(0.36, 1.45, 0.98, 0.325, 0.0, sq=0.85), ar(0.56, 1.24, 0.90, 0.31, 0.0, sq=0.85), ar(0.72, 0.98, 0.84, 0.27, -0.02, sq=0.9), thick=0.035, step=(6, 6)):
        quilt(-50, 0, 50, 80); M = '-50,68 -20,70 -8,64 0,54 8,64 20,70 50,68 50,81 -50,81'; P(M, IR, t=9, b=5); I('-50,72 -20,74 -8,68 0,58 8,68 20,74 50,72', 1.8, D(IR, 1.7)); [P(f'{s*50},0 {s*43},0 {s*43},80 {s*50},80', IR, t=8, b=5) for s in (1, -1)]; [P(f'{s*44},30 {s*24},28 {s*24},36 {s*44},39', IR, t=8, b=4) for s in (1, -1)]; scr(-48, 66, 48, 80, IR, 24, 4)
    with sf(ar(0.35, 1.50, 1.36, 0.23, 0.0, sq=0.7), ar(0.42, 1.525, 1.36, 0.25, 0.0, sq=0.7), ar(0.50, 1.43, 1.28, 0.25, 0.0, sq=0.7), ar(0.51, 1.33, 1.22, 0.24, 0.0, sq=0.7), thick=0.04, step=(9, 14)): full(RD, 7, 7); [S(f'~{x},4 {x+3},76', 6, 0.5, 0.5) for x in range(-40, 48, 11)]; I('-50,14 50,14', 2, D(RD, 0.45)); I('-50,68 50,68', 2, D(RD, 0.45)); scr(-48, 4, 48, 76, RD, 30, 4)
    for z, u in ((0.095, 1.87), (0.033, 1.97), (-0.033, 1.97), (-0.095, 1.87)): sh(f'0.265,1.68,{z} 0.28,{u-0.08:.2f},{z*1.05} 0.285,{u},{z*1.06}', [0.026, 0.023, 0.002], ST, sides=5, rings=4)
    for z in (0.17, 0.06, -0.06, -0.17): sh(f'0.42,{1.52-abs(z)*0.5:.3f},{z} 0.62,{1.41-abs(z)*0.5:.3f},{z*1.05} 0.72,{1.33-abs(z)*0.5:.3f},{z*1.06}', [0.036, 0.032, 0.002], ST, sides=5, rings=5)
    for z in (1, -1):
        sh(f'0.33,1.44,{z*0.30} 0.40,1.20,{z*0.335} 0.45,0.96,{z*0.32}', [0.032, 0.036, 0.032], IR, sides=4, rings=5); sh(f'0.44,0.99,{z*0.315} 0.54,0.90,{z*0.33} 0.64,0.80,{z*0.32}', [0.045, 0.038, 0.002], ST, sides=5, rings=5); sh(f'0.70,0.93,{z*0.21} 0.79,0.88,{z*0.23} 0.86,0.82,{z*0.235}', [0.042, 0.034, 0.002], ST, sides=5, rings=5)
    sh('0.68,1.03,0 0.76,0.96,0 0.79,0.84,0', [0.036, 0.032, 0.002], ST, sides=5, rings=5)
def wailing(ST, SM, BD, FA, RG, hot, hot2, glow, haze):
    """Four steps of cobbled stone going out over the arm, light in the cracks between them and violet fire rising out of it, a banded edge by the neck, a long wailing face on the front with its eyes and mouth alight, tattered rags under it before and behind."""
    def cob(m, n=3):
        full(D(SM, 0.8), 6, 6); r = np.random.RandomState(7)
        for k in range(n):
            y0, y1 = 8 + k * 64 / n, 8 + (k + 1) * 64 / n; w = 14; x = -50 - (k % 2) * 7
            while x < 50: x1 = min(50, x + w + r.randint(-3, 4)); P(f'~{max(-50,x)+1.4},{y0+2} {(x+x1)/2},{y0+0.6} {x1-1.4},{y0+2} {x1-1},{(y0+y1)/2} {x1-1.8},{y1-2} {(x+x1)/2},{y1-0.8} {max(-50,x)+1.8},{y1-2} {max(-50,x)+1},{(y0+y1)/2}', D(m, 0.8 + 0.35 * r.rand()), t=8, b=5); x = x1
        I('-50,3 50,3', 3, SM); I('-50,77 50,77', 4, D(m, 1.7)); scr(-48, 8, 48, 74, m, 24, 4); [I(q, 1.0, D(SM, 1.2)) for q in ('~-30,20 -24,34 -28,50', '~12,30 20,42 16,60', '~32,14 38,30')]
    B = ((0.29, 0.44, 1.52, 1.51, 1.02, 0.30), (0.42, 0.565, 1.42, 1.39, 0.98, 0.315), (0.545, 0.685, 1.28, 1.24, 0.92, 0.31), (0.665, 0.80, 1.12, 1.06, 0.86, 0.285))
    for i, (a, b, u, v, l, d) in enumerate(B):
        with sf(ar(a, u, l + 0.02, d, 0.0, sq=0.75), ar((a + b) / 2, u + 0.01, l, d + 0.01, 0.0, sq=0.72), ar(b, v, l - 0.04, d, 0.0, sq=0.75), thick=0.045, step=(10, 20)): cob(ST if i % 2 else D(ST, 1.15), 2)
        if i < 3:
            with sf(ar(b - 0.018, v + 0.045, l + 0.10, d - 0.03, 0.0, sq=0.75), ar(b - 0.006, v + 0.025, l + 0.06, d - 0.012, 0.0, sq=0.75), ar(b + 0.004, v - 0.02, l - 0.0, d - 0.006, 0.0, sq=0.75), thick=0.012, step=(10, 40)): P(' '.join(f'{x},{(4 if k % 2 else 46)}' for k, x in enumerate(range(-50, 51, 10))) + ' 50,80 -50,80', hot, t=3, b=2); I('-50,74 50,74', 14, D(hot, 0.45))
            for z, h in ((0.10, 0.34), (-0.05, 0.42), (-0.17, 0.30)): lit_(f'{b-0.01},{v-abs(z)*0.5:.3f},{z}', h - i * 0.05, 0.12, haze, lean='0.03,0,-0.02', alpha=0.6); lit_(f'{b-0.01},{v-0.02-abs(z)*0.5:.3f},{z+0.03}', h * 0.45, 0.11, hot2, alpha=0.7)
            shine(f'{b},{v},0', 0.20, glow, 0.5); shine(f'{b},{v+0.16},-0.03', 0.17, haze, 0.35)
    with sf(ar(0.19, 1.56, 1.10, 0.265, 0.0, sq=1.0), ar(0.24, 1.60, 1.06, 0.30, 0.0, sq=0.95), ar(0.31, 1.52, 1.02, 0.31, 0.0, sq=0.9), thick=0.045, step=(8, 9)): full(BD, 6, 6); I('-50,26 50,26', 3, D(BD, 0.45)); I('-50,31 50,31', 1.6, D(BD, 1.5)); I('-50,54 50,54', 3, D(BD, 0.45)); I('-50,59 50,59', 1.6, D(BD, 1.5)); [I(f'{x},30 {x+1},54', 1.8, D(BD, 0.5)) for x in range(-42, 50, 12)]; scr(-48, 4, 48, 76, BD, 60, 5)
    with sf(*dish((0.39, 1.19, 0.325), 0.105, 0.50, 0.13, yaw=8, pitch=0, prof=(0.80, 1.0, 0.80, 0.66, 0.40), dp=(0.45, 0.95, 1.0, 0.95, 0.7)), thick=0.02, step=(11, 9)):
        full(FA, 6, 7); [Z2(q, k, 5) for q, k in (('~4,4 30,8 34,18 6,20', 1.3), ('~30,38 46,34 44,60 28,58', 0.6), ('~20,34 32,36 28,46 16,42', 1.35))]; [S2(q, 5, 0.5, 0.5) for q in ('~2,10 16,12 32,7', '~3,15 16,17 34,14', '~12,36 20,48 22,62', '~40,24 46,40 36,58')]
        P2('~7,22! 20,17 42,23! 44,30 26,37 10,33!', 'black:14100c', t=7, b=2); O2(25, 27.5, 9, hot, ry=4.4); O2(25, 27.5, 4.5, 'glow:fff4c0', ry=2.4); P2('~4,20! 22,13 46,20! 42,23 22,18 8,24!', D(FA, 1.35), t=11, b=4); P('~0,22! 6,32 10,41! 0,44! -10,41! -6,32', D(FA, 1.25), t=11, b=4)
        P('~0,46! 17,51 20,62 13,75 0,78! -13,75 -20,62 -17,51', 'black:14100c', t=8, b=3); P('~0,49! 13,53 15,62 10,72 0,75! -10,72 -15,62 -13,53', hot, t=8, b=1); P('~0,53! 7,57 8,63 0,69! -8,63 -7,57', 'glow:fff0b0', t=8, b=1); scr(-40, 4, 40, 76, FA, 30, 4)
    shine('0.40,1.07,0.43', 0.13, glow, 0.75); [shine(f'{o},1.265,0.43', 0.055, glow, 0.7) for o in (0.36, 0.45)]
    for s, w in ((1, 1.0), (-1, 0.95)):
        with sf(f'{0.27},1.10,{s*0.30} 0.40,1.09,{s*0.335} 0.53,1.06,{s*0.31}', f'0.28,0.86,{s*0.32} 0.40,0.84,{s*0.36} 0.53,0.82,{s*0.32}', f'0.30,0.60,{s*0.30} 0.42,0.56,{s*0.335} 0.54,0.58,{s*0.30}', thick=0.015, step=(12, 13)):
            P('-50,0 50,0 48,34 42,56 36,46 30,72 22,54 14,80 4,60 -4,84 -14,58 -24,74 -30,50 -40,64 -46,36', RG, t=4, b=3); [S(f'~{x},2 {x*0.9+3},36 {x*0.85},70', 6, 0.6, 0.55) for x in (-38, -24, -10, 6, 20, 34)]; scr(-44, 4, 44, 60, RG, 24, 6)
def wicked():
    """A pale blue lacquered shell inlaid in yellow and brown with a scrolled eye before and behind: a tall blade by the neck hooked out at its tip, three wedges out of the middle, the foot drawn to a long point past the arm."""
    BLU, YL, BR_, LT = BL('steel:64acec'), 'gold:dcc878', 'leather:84401c', 'steel:c8e0f4'
    def inlay(top=False):
        full(BLU, 6, 7); [Z2(q, 1.3, 7) for q in ('~4,0 20,0 22,50 6,60',)]
        for s in (1, -1):
            for q in ((f'~{s*48},8! {s*34},4 {s*28},22 {s*36},36! {s*44},28', f'~{s*24},6! {s*8},4! {s*6},26 {s*14},34! {s*20},22') if top else (f'~{s*46},10! {s*32},12 {s*20},28 {s*26},44! {s*36},34 {s*46},32!', f'~{s*22},52! {s*8},44 {s*4},64! {s*14},74 {s*24},66', f'~{s*48},46! {s*38},52 {s*40},70! {s*48},72!')): P(q, D(BR_, 0.8), t=7, b=2); P(q, BR_, t=7, b=2); I(q, 3.4, YL, closed=True); I(q, 0.9, D(YL, 1.5), closed=True)
        scr(-48, 2, 48, 78, BLU, 40, 6)
    with sf(ar(0.18, 1.62, 1.26, 0.21, 0.02, sq=1.2), ar(0.27, 1.62, 1.10, 0.27, 0.04, sq=1.1), ar(0.40, 1.44, 1.02, 0.275, 0.04, sq=0.95), thick=0.04, step=(7, 7)):
        inlay(True); I('-49,40 -48,78 48,78 49,40', 4, LT)
    with sf(ar(0.38, 1.38, 1.04, 0.27, 0.05, sq=0.95), ar(0.56, 1.18, 0.86, 0.29, 0.03, sq=0.9), ar(0.72, 0.92, 0.72, 0.24, 0.0, sq=0.9), ar(0.80, 0.74, 0.62, 0.12, 0.0, sq=0.9), thick=0.04, step=(7, 7)): inlay(); I('-49,2 -48,78 48,78 49,2', 5, LT)
    sh('0.26,1.44,0 0.25,1.62,0 0.29,1.79,0 0.38,1.95,0 0.49,2.05,0 0.55,2.055,0 0.58,1.97,0', [0.105, 0.105, 0.088, 0.062, 0.04, 0.028, 0.002], BL('steel:74b4f0'), sides=6, rings=13, flat=1.9); sh('0.33,1.48,0 0.33,1.64,0 0.37,1.79,0 0.44,1.92,0', [0.07, 0.085, 0.06, 0.004], BL('gold:e0cc7c'), sides=6, rings=9, flat=1.35); sh('0.36,1.46,0 0.375,1.60,0 0.40,1.69,0', [0.07, 0.07, 0.004], BL('copper:94481c'), sides=6, rings=5, flat=1.2)
    for z in (1, -1):
        sh(f'0.255,1.44,{z*0.20} 0.265,1.62,{z*0.182} 0.32,1.82,{z*0.13}', [0.03, 0.05, 0.003], BL('gold:e0cc7c'), sides=5, rings=6, flat=0.6); sh(f'0.25,1.43,{z*0.196} 0.262,1.63,{z*0.176} 0.33,1.87,{z*0.12}', [0.048, 0.066, 0.003], BL('copper:7c3c18'), sides=5, rings=6, flat=0.5)
        ball(f'0.34,1.22,{z*0.30}', 0.046, BL('steel:98b0ec')); hoop(0.34, 1.22, z * 0.315, 0.066, [0.006, 0.02, 0.02, 0.006], 'gold:b08444', 10, -60, 220); sh(f'0.27,1.30,{z*0.30} 0.33,1.36,{z*0.31} 0.42,1.32,{z*0.315}', [0.004, 0.026, 0.004], BL('steel:c8e0f4'), sides=4, rings=5, flat=0.5)
    for q, r in (('0.40,1.38,0 0.54,1.54,0 0.66,1.78,0', 0.12), ('0.48,1.28,0 0.66,1.40,0 0.86,1.60,0', 0.135), ('0.56,1.12,0 0.70,1.16,0 0.80,1.20,0', 0.13)):
        p = [tuple(map(float, w.split(','))) for w in q.split()]; g = lambda d: ' '.join(f'{o+0.006:.3f},{u+d*k:.3f},{z}' for (o, u, z), k in zip(p, (1, 0.7, 0.05)))
        sh(g(0.022), [r, r * 0.74, 0.003], BL('gold:e4d088'), sides=5, rings=5, flat=1.1); sh(g(-0.022), [r, r * 0.76, 0.003], BL('copper:9c4418'), sides=5, rings=5, flat=1.05); sh(g(0.0), [r * 1.04, r * 0.55, 0.003], BL('steel:88c0e0'), sides=4, rings=4, flat=1.15)
    sh('0.70,0.92,0 0.80,0.74,0 0.90,0.50,0', [0.10, 0.075, 0.002], BL('steel:88bce4'), sides=4, rings=5, flat=1.5); sh('0.74,0.90,0 0.83,0.73,0 0.90,0.56,0', [0.06, 0.05, 0.002], BL('gold:e0cc7c'), sides=4, rings=5, flat=1.2)
def merciless():
    """Two angular plates of charcoal scrolled in grey, one within the other, in broad oxblood frames; each frame's top drawn into a long blade swept back, its foot into points far past the arm; dark smoke."""
    CH, OX, GY = 'leather:2c2c2e', 'leather:3c1616', 'steel:64646a'
    def tribal():
        full(CH, 5, 6); scr(-48, 2, 48, 78, CH, 40, 6)
        for q, w in (('~4,20 14,10 26,12 32,24 24,32 18,24', 3), ('~2,34 12,42 14,56 4,66', 3), ('~20,38 32,42 38,56 28,70', 3.2), ('~36,20 40,34 34,44', 2.4), ('~10,72 18,62 26,58', 2.4), ('~2,8 8,14 4,26', 2.2)): I2(q, w + 1.6, 'black:141416'); I2(q, w * 0.75, GY)
        for q in ('-50,2 50,2', '-50,2 -50,80', '50,2 50,80', '-50,80 50,80'): I(q, 23, D(OX, 0.4)); I(q, 20, OX); I(q, 3, D(OX, 1.6))
        scr(-49, 1, 49, 9, OX, 16, 5); scr(-49, 71, 49, 79, OX, 16, 5)
    with sf(ar(0.20, 1.56, 1.16, 0.25, 0.04, sq=1.0), ar(0.33, 1.44, 1.04, 0.31, 0.06, sq=0.85), ar(0.54, 1.16, 0.88, 0.32, 0.0, sq=0.85), ar(0.70, 0.90, 0.74, 0.24, 0.0, sq=0.9), thick=0.045, step=(7, 7)): tribal()
    with sf(ar(0.40, 1.46, 1.10, 0.24, 0.02, sq=0.9), ar(0.54, 1.32, 1.02, 0.30, 0.02, sq=0.85), ar(0.76, 1.08, 0.90, 0.27, 0.0, sq=0.85), ar(0.96, 0.82, 0.76, 0.13, 0.0, sq=0.9), thick=0.045, step=(7, 7)): tribal()
    K = 'leather:441a1a'
    for q, r in (('0.25,1.30,0.24 0.245,1.52,0.10 0.28,1.68,-0.12 0.36,1.86,-0.38 0.47,2.02,-0.68', 0.07), ('0.43,1.22,0.25 0.45,1.40,0.08 0.52,1.50,-0.14 0.64,1.61,-0.36 0.78,1.70,-0.58', 0.062), ('0.30,1.48,-0.12 0.33,1.60,-0.30 0.39,1.66,-0.50', 0.045), ('0.55,1.28,-0.18 0.62,1.36,-0.34 0.72,1.39,-0.50', 0.04)): sh(q, [r * 0.5, r, r, r * 0.75, 0.002], K, sides=4, rings=9, flat=0.8)
    for z in (1, -1):
        sh(f'0.40,1.06,{z*0.27} 0.58,0.88,{z*0.27} 0.72,0.72,{z*0.21} 0.84,0.54,{z*0.14}', [0.055, 0.07, 0.055, 0.002], K, sides=4, rings=7); sh(f'0.66,1.0,{z*0.25} 0.86,0.85,{z*0.17} 1.02,0.71,{z*0.08}', [0.05, 0.055, 0.002], K, sides=4, rings=6)
    for o, u, z, h in ((0.40, 1.50, -0.08, 0.55), (0.62, 1.30, 0.04, 0.5), (0.58, 1.40, -0.22, 0.5)): lit_(f'{o},{u},{z}', h, 0.16, '181014', lean='0.02,0,-0.05', alpha=0.35)
def mooncrown():
    """A deep blue hood drawn to a peak, a lilac edge to it, nothing in it but two amber eyes, and a moose's golden antlers out of the temples."""
    CL, ED, AN = 'cloth:283498', 'cloth:8c84dc', 'leather:a87410'
    with helm(off=0.055, bulge=lambda x, y: HOODB(x, y) + CAP(0.045, 0)(x, y) + 0.05 * np.clip((y - 130) / 110, 0, 1) * np.exp(-((np.abs(x) - 130) / 80) ** 2) + 0.03 * np.exp(-((y - 240) / 24) ** 2 - (x / 30) ** 2), thick=0.03):
        P('~-304,-4! 304,-4! 304,268! 270,262 200,238 147,226 80,238 30,262 0,270! -30,262 -80,238 -147,226 -200,238 -270,262 -304,268!', CL, t=3, b=2); [S2(q, 16, 0.32, 0.35) for q in ('~20,40 80,60 130,120 170,215', '~10,70 90,100 130,170 150,222', '~120,30 190,80 230,160 262,240', '~96,200 130,214 180,214', '~230,60 270,130 286,250')]; [Z2(q, 1.35, 12) for q in ('~10,20 40,20 60,60 20,70', '~116,120 140,110 160,180 130,190', '~200,60 230,90 236,150 206,120')]; [I2(q, 1.2, D(CL, 1.45)) for q in ('~24,44 84,64 134,124 174,216', '~14,74 90,106 126,170 146,220')]; scr(-290, 4, 290, 220, CL, 60, 14)
        P('~0,102! 26,116 48,136! 58,170 50,202! 26,226 0,240! -26,226 -50,202! -58,170 -48,136! -26,116', 'black:06060a', t=1, b=1); [I2(q, 1.2, 'cloth:14143c') for q in ('~14,190 24,206 20,224', '~40,160 42,180 36,204')]
        P2('~0,80! 34,98 62,126! 76,170 66,208! 36,240 0,262! 0,238! 26,224 49,201! 57,170 47,137! 26,118 0,105!', ED, t=9, b=6); I2('~0,104 26,117 48,137 57,170 50,201 26,225 0,239', 2.2, D(ED, 1.5)); I2('~0,81 35,99 62,127 76,170 66,208 36,239 0,260', 2.2, D(CL, 0.45))
        P2('~18,147! 27,144 35,147.5! 27,150!', 'glow:f0a020', t=3, b=1); I2('24,147 30,147', 1.4, 'glow:fff0b0')
    halo('0.095,1.64,0.40', 0.05, 'ffa020', alpha=0.6, **HE)
    o0, o1, u0, u1 = 0.20, 0.98, 2.52, 1.66; w = fp(o0, o1, u0, u1); rs = np.random.RandomState(4)
    Q = '~0.22,1.80! 0.36,1.82 0.45,1.90 0.46,1.98! 0.43,2.03! 0.52,2.05! 0.53,1.99 0.60,2.12 0.67,2.27 0.76,2.42! 0.86,2.44! 0.88,2.38! 0.94,2.46! 0.95,2.36! 0.975,2.34! 0.93,2.20 0.88,2.08! 0.96,2.10! 0.92,1.98! 0.90,1.90 0.84,1.88! 0.87,1.80! 0.79,1.82! 0.76,1.72! 0.70,1.77! 0.65,1.665! 0.57,1.73 0.44,1.73 0.24,1.70!'
    R = flat(o0, o1, u0, u1, 0.10, n=6)
    def shaped(r, dz):
        q = []
        for a in r.split(): x, y, z = map(float, a.split(',')); q.append(f'{0.2+(x-0.2)*1.22:.3f},{1.72+(y-1.76)*1.08:.3f},{0.06 + dz + 0.30 * ((y - 1.66) / 0.86) ** 1.6 - 0.10 * np.clip((x - 0.2) / 0.78, 0, 1):.3f}')
        return ' '.join(q)
    with form(*[shaped(r, 0) for r in R], thick=0.035, step=(5, 5), slot='head', on='head'):
        P(w(Q), AN, t=5, b=5)
        for k in range(12):
            e = k / 11; x1, y1 = 0.70 + 0.24 * abs(math.sin(e * 2.2)), 1.78 + 0.66 * e; g = rs.rand() * 0.05; q = f'~{0.26+g:.3f},{1.73+0.06*e:.3f} {0.44+0.12*(1-e)+g:.3f},{1.76+0.16*e:.3f} {(0.5+x1)/2+0.06:.3f},{(1.80+0.2*e+y1)/2:.3f} {x1:.3f},{y1:.3f}'; I(w(q), 1.0 + rs.rand(), D(AN, 0.72 if k % 2 else 1.22))
        [S(w(q), 7, 0.4, 0.4) for q in ('~0.40,1.77 0.62,1.88 0.78,2.10 0.88,2.36', '~0.56,1.79 0.72,1.86 0.86,2.02')]; [Z(w(q), k, 7) for q, k in (('~0.70,1.80 0.86,1.86 0.92,2.10 0.80,2.0', 1.3), ('~0.44,1.76 0.60,1.80 0.66,1.96 0.52,1.88', 0.75))]
    horn('0.20,1.76,0.06 0.32,1.77,0.055', [0.055, 0.05], AN, sides=8, rings=3, **HE)
def dreadcowl():
    """A charcoal hood, wide at the shoulders, its tip bent back over a lesser one; a silver edge engraved beside with scrolls and beaked at the brow, a mask crossed with dark red, red light in the slit of it."""
    CL, SV, RD, MK = 'cloth:2c3240', 'steel:a4a8b0', 'leather:541c22', 'cloth:26282e'
    with helm(off=0.05, bulge=lambda x, y: HOODB(x, y) + CAP(0.05, 0)(x, y) + 0.09 * np.clip((y - 150) / 100, 0, 1) * np.clip((np.abs(x) - 40) / 80, 0, 1) + 0.03 * np.exp(-(x / 26) ** 2 - ((y - 190) / 36) ** 2), thick=0.03):
        X('head', -4, 266, CL, t=3, b=2); [S2(q, 18, 0.32, 0.35) for q in ('~20,30 90,60 140,140 190,240', '~116,150 170,190 210,256', '~130,40 200,100 240,190 262,256', '~226,30 262,120 284,250')]; [Z2(q, 1.35, 9) for q in ('~0,20 40,20 50,60 0,70', '~120,130 150,130 170,200 140,210')]; ln('302,0 302,262', 3, D(CL, 0.5)); scr(-290, 4, 290, 256, CL, 60, 14)
        P('~0,112! 36,116! 62,140 74,186! 88,230! 60,264! -60,264! -88,230! -74,186! -62,140 -36,116!', 'black:0a0808', t=1, b=1)
        P2('~8,126! 34,124 58,140! 60,156! 30,154 10,146!', 'glow:7c0c08', t=2, b=1); P2('~18,140! 32,136 46,141! 34,148!', 'glow:ff4020', t=2, b=1)
        P('~0,154! 40,184 74,214! 82,240 60,266! -60,266! -82,240 -74,214! -40,184', MK, t=6, b=5); [S2(q, 7, 0.5, 0.5) for q in ('~2,180 6,220 4,262', '~20,190 30,224 24,262', '~48,206 54,232 46,262')]; Z2('~2,166 14,178 12,240 2,250', 1.5, 6)
        P2('~0,146! 40,176 82,206! 84,222! 40,194 0,166!', RD, t=11, b=5); I2('~0,150 40,180 82,210', 1.6, D(RD, 1.7)); I2('~0,163 40,191 83,219', 1.4, D(RD, 0.5))
        P2('~0,100! 14,104 38,102! 52,116 66,142 78,186! 96,228! 74,268! 60,268! 80,230! 65,190! 54,150 42,122! 14,118 0,134!', SV, t=9, b=4); I2('~4,106 38,106 50,120 63,146 74,188 92,229 70,264', 1.8, D(SV, 1.5)); I2('~8,117 40,120 53,148 64,190 80,229', 1.6, D(SV, 0.45))
        for q in ('~0,72 8,82 0,92 -8,82 0,72', '~12,90 20,82 30,85 28,93 21,91', '~44,98 58,94 72,104 76,120 70,126 66,117', '~62,98 72,96 80,104', '~80,136 90,150 90,168 82,172 84,163', '~92,146 100,154', '~92,188 106,200 108,220 98,224 99,213', '~108,198 116,208', '~108,238 120,246 118,258'): I2(q, 3.8, D(CL, 0.45)); I2(q, 2.2, D(SV, 0.85))
    horn('0,1.765,0.42 0,1.73,0.485 0,1.68,0.50', [0.045, 0.034, 0.002], BL('steel:c0c4cc'), both=False, sides=6, rings=5, flat=0.8, **HE)
    halo('0.10,1.655,0.41', 0.10, 'ff2010', alpha=0.7, **HE)
    horn('0,1.70,0.02 0,1.85,-0.12 0,1.99,-0.27 0,2.10,-0.42 0,2.17,-0.58 0,2.20,-0.76', [0.37, 0.335, 0.215, 0.10, 0.045, 0.002], CL, both=False, sides=14, rings=13, **HE); horn('0,1.76,-0.10 0,1.85,-0.30 0,1.90,-0.44 0,1.90,-0.56', [0.30, 0.18, 0.07, 0.003], CL, both=False, sides=9, rings=8, **HE)
def blindfold():
    """A narrow band of slate-blue cloth bound over the eyes, dipping at the nose, a dark hem to it, rising to the back of the head."""
    CL, HM = 'cloth:4a5c7c', 'cloth:1c2430'
    with helm(off=0.022, thick=0.016, snug=0.002, bulge=lambda x, y: NOSE(x, y) * 0.3):
        P2('~0,130! 40,126 80,124 147,112 220,104 304,102! 304,132! 220,134 160,140 130,148! 126,142! 80,162 40,170 16,166 0,158!', CL, t=4, b=3); [S2(q, 5, 0.5, 0.5) for q in ('~0,138 50,134 100,130 160,120', '~0,148 46,148 100,140 200,118 304,112', '~20,158 60,158 110,144', '~180,130 240,122 304,122')]; [I2(q, 1.0, D(CL, 1.5)) for q in ('~0,135 50,131 110,125 200,110 304,107', '~4,152 46,153 110,140')]
        I2('~0,156 16,164 40,168 80,160 126,141', 3.6, HM); I2('~132,146 160,138 220,132 304,130', 3.6, HM); I2('~0,132 40,128 80,126 147,114 220,106 304,104', 2.2, D(CL, 1.35)); I2('128,122 131,146', 2.2, HM); [P2(f'{x},116 {x+3},120 {x},124 {x-3},120', HM, t=5, b=1) for x in (262,)]; scr(-290, 108, 290, 128, CL, 40, 8)
def patchover(m, st):
    """A close leather patch over his right eye, its thin strap up over the other brow and round the head."""
    with helm(off=0.020, thick=0.014, snug=0.002):
        for a, b in (('~-14,137 20,119 60,105 110,95 200,91 304,93!', '304,99! 200,97 110,101 60,111 20,125 -14,143!'), ('~-304,93! -200,97 -120,115 -62,137!', '-62,143! -120,121 -200,103 -304,99!')): P(a + ' ' + b, st, t=5, b=3); I(a, 1.0, D(st, 1.7))
        Q = '~-10,136! -30,130 -56,133 -66,142! -64,156 -50,168 -34,171 -20,163 -11,150'; P(Q, m, t=6, b=5); Z('~-24,138 -44,136 -50,146 -30,150', 1.5, 5); I('~-13,138 -30,133 -55,136 -63,143 -61,155 -49,165 -34,168 -22,160 -14,149', 1.3, D(m, 0.45), closed=True); I('~-15,139 -31,135 -54,138 -61,144', 0.9, D(m, 1.7)); scr(-60, 134, -16, 166, m, 14, 3)
def punishsack():
    """A dark green leather sack laced across with cord and pulled to a point up behind, one great yellow eye alight in it over a torn flap, a ridged rope at the neck and a ragged frill under it; green fire and smoke off the brow."""
    LE, SE, CO, RP, CL = 'leather:2c4a3c', 'leather:1c2418', 'leather:a0683c', 'leather:a87840', 'cloth:243c34'
    with helm(off=0.045, bulge=lambda x, y: CAP(0.03, 10)(x, y) + 0.03 * np.exp(-((y - 140) / 40) ** 2 - ((np.abs(x) - 130) / 60) ** 2) + NOSE(x, y) * 0.6 - 0.035 * np.clip((y - 205) / 50, 0, 1), thick=0.02):
        X('head', -4, 266, LE, t=3, b=2); [Z2(q, k, 16) for q, k in (('~20,20 90,20 90,80 20,80', 1.3), ('~140,150 230,150 230,230 140,230', 0.7), ('~180,50 260,50 260,110 180,110', 1.2))]; [P2(q, 'leather:3c4630', t=3, b=12) for q in ('~150,170 200,164 230,200 190,230 156,210',)]; [S2(q, 9, 0.5, 0.45) for q in ('~10,190 40,196 70,184', '~12,206 44,214 84,204', '~14,226 60,230 110,216', '~110,190 130,220 124,250', '~40,40 90,50 140,30', '~240,170 262,210 256,256')]
        for q in ('~30,142 90,138 180,136 304,130', '0,-4 0,104', '304,130 304,262'): ln(q, 3.4, SE)
        I2('~30,138 90,134 180,132 304,126', 1.2, D(LE, 1.5)); scr(-290, 4, 290, 256, LE, 80, 10)
        for x, y in ((74, 139), (112, 138), (152, 137), (194, 136), (238, 134), (282, 131)): [(O2(x, y + d, 7, SE, ry=6), ) for d in (-14, 14)]; P2(f'~{x-4},{y-15} {x+4},{y-15} {x+5},{y+15} {x-3},{y+15}', D(CO, 0.4), t=6, b=2); P2(f'~{x-2.8},{y-14} {x+3.2},{y-14} {x+4},{y+14} {x-2},{y+14}', CO, t=9, b=4)
        for y in (24, 50, 76): P(f'~-14,{y-3} 14,{y-4} 14,{y+4} -14,{y+3}', CO, t=8, b=4); [O(s * 15, y, 4.5, SE) for s in (1, -1)]
        P('~0,102! 26,110 40,132 38,160 24,178 0,184! -24,178 -38,160 -40,132 -26,110', SE, t=4, b=3)
    horn('0,1.665,0.40 0,1.665,0.565', [0.185, 0.16], D(LE, 0.75), both=False, sides=11, rings=3, **HE); horn('0,1.665,0.50 0,1.665,0.585 0,1.665,0.605', [0.14, 0.13, 0.003], 'glow:f0a820', both=False, sides=11, rings=4, **HE); horn('0,1.665,0.52 0,1.665,0.603 0,1.665,0.612', [0.09, 0.084, 0.003], 'glow:ffe470', both=False, sides=9, rings=4, **HE); halo('0,1.665,0.62', 0.22, 'ffb020', both=False, alpha=0.7, **HE)
    for x, l, w in ((0, 0.24, 0.06), (0.065, 0.17, 0.045), (0.115, 0.11, 0.036)): horn(f'{x},{1.57+x*0.5},0.60 {x*1.15},{1.52+x*0.4-l*0.3},0.69 {x*1.3},{1.57+x*0.3-l},0.69', [w, w * 0.8, 0.002], D(LE, 1.25), both=x > 0, sides=5, rings=5, flat=0.4, **HE)
    horn('0,1.70,0.0 0,1.84,-0.14 0,1.96,-0.27 0,2.07,-0.37 0,2.18,-0.46', [0.37, 0.34, 0.235, 0.12, 0.003], LE, both=False, sides=12, rings=10, **HE)
    ng = np.radians(np.linspace(0, 360, 25)); rp = ' '.join(f'{0.455*math.sin(a):.3f},{1.33-0.03*math.cos(a):.3f},{0.05+0.485*math.cos(a):.3f}' for a in ng); horn(rp, [0.055 if i % 2 else 0.043 for i in range(49)], RP, both=False, sides=6, rings=49, **HE)
    with form(around(1.34, 0.42, 0.45, 0.05, dip=-0.03), around(1.28, 0.53, 0.53, 0.05, dip=-0.03), around(1.18, 0.62, 0.58, 0.05, dip=-0.03), thick=0.015, step=(4, 14), slot='head', on='head'):
        P('-50,0 50,0 ' + ' '.join(f'{50-i*4},{(80 if i % 2 else 52) - (i % 3) * 5}' for i in range(26)), CL, t=4, b=3); [S(f'{x},2 {x+1},60', 5, 0.6, 0.5) for x in range(-48, 50, 8)]; scr(-48, 4, 48, 50, CL, 40, 6)
    for x, y, z, h in ((0.14, 1.72, 0.46, 0.34), (0.05, 1.80, 0.44, 0.36), (0.20, 1.66, 0.40, 0.26)): flame(f'{x},{y},{z}', h, 0.16, '60c018', lean='0.02,0,0.03', alpha=0.45, **HE); flame(f'{x},{y+0.1},{z-0.02}', h * 1.3, 0.22, '182018', lean='0.03,0,-0.03', alpha=0.3, **HE)
    halo('0.08,1.84,0.46', 0.18, '60d010', alpha=0.5, **HE)


with suit('leather118', 'rogue'):
    pyre()   # Ceremonial Pyre Mantle
    petalrobe('leather:2c1428', 'leather:4c241c', 'copper:8c5040', 'cloth:240e30', 'cloth:2c1238', 'cloth:3c5418')   # Deathwhisper Raiment
    with br('leather:8b785c', 'leather:382b24'): X('fore', 72, 101, 'leather:8b785c', t=4, b=1, pat=('scales', 12)); [P(f'~{x-6},{74}! {x+6},{74}! {x},{94}!', 'crystal:88a2ac', t=7, b=3) for x in (37, 5, 68, -27, -58)]   # Bracers of the Broodmother
    with gl('leather:412620', 'leather:a07668', back='leather:5c342c'): [ln(q, 2.4, 'copper:a86d56') for q in ('~-73,88 -40,76 -10,90 20,76 50,90 73,78',)]; ring(37, 119, 7, 'copper:a86d56', 2.4); O(37, 119, 3.6, 'black:140808')   # Gloves of the Endless Dark
    with wb('leather:593812', 'copper:a2732a'): flames('belt', 131, 14, 'gold:bc993c', 14, seed=6); pl('~-18,107! 0,102 18,107! 20,122 0,141! -20,122', 'copper:a2732a', 'gold:e0bc58', 9, 5); P('~0,110! 8,122 4,133! -4,133! -8,122', 'glow:f0902c', t=11, b=2)   # Flamewrought Cinch
    with bt('leather:4c2c1c', None, None, TALL, (30, 34), 'leather:24140c'):   # Enchanted Leather Sandals
        X('boot', 68, 98, 'leather:54301c', t=3, b=2); [P(f'{x-5},66 {x+5},66 {x+4},98 {x-4},98', 'leather:641c18', t=4, b=2) for x in (0, 40, -40)]; [zig(y, 20, m, 11, -66, 66, 16, seed=y, t=6 + (60 - y) / 10, b=2, pat=('fur', 10)) for y, m in ((60, 'cloth:6c6050'), (46, 'cloth:8c8070'))]; X('boot', 94, 102, 'gold:9c6c1c', t=6, b=3); [ln(f'~-44,{y} 0,{y+7} 44,{y}', 3, 'leather:6c4420') for y in (110, 120)]; toe('leather:3c2420', 132, 3)

with suit('leather119', 'rogue'):
    knave()   # Shoulderpads of the Infamous Knave
    petalrobe('leather:28201c', 'leather:4c3c1c', 'gold:8c743c', 'cloth:201830', 'cloth:2a2040', 'cloth:541c1c')   # Chestguard of the Failed Experiment
    with bracers(off=0.024, flare=[(56, 0.03), (90, 0.01), (112, 0)]): X('fore', 62, 109, 'cloth:541c30', t=3, b=3); X('fore', 60, 76, 'cloth:a84c38', t=6, b=4); I('-73,63 73,63', 2, 'cloth:d89080'); X('fore', 76, 81, 'cloth:7c1c14', t=5, b=2); [ln(f'~{x-8},88 {x},83 {x+8},88 {x},93', 1.8, 'copper:a85c30') for x in range(-58, 73, 22)]; flower(37, 100, 'glow:d84c1c', 'gold:f0b050', 11)   # Bindings of the Depths
    bloom('leather:2c2410', 'bone:84785c', 'leather:2c3414', 'gold:a87824', 'gold:c89c34')   # Gloves of the Frozen Glade
    with wb('leather:511e1a', 'copper:8a4d11'): ln('~' + ' '.join(f'{-200+i*11},{121+(5 if i%2 else -5)}' for i in range(37)), 3.4, 'gold:b78b36'); ln('~' + ' '.join(f'{-200+i*11},{121-(5 if i%2 else -5)}' for i in range(37)), 3.4, 'gold:8a6420'); ring(0, 121, 13, 'steel:a09890', 4.4); P('-3,108 3,108 3,134 -3,134', 'steel:c0b8b0', t=8, b=2)   # Nimble Climber's Belt: rope and a snap ring
    with bt('leather:141424', None, None, TALL, (30, 34), 'black:0a0a12'):   # Shadowmaster's Boots
        P('~-48,32! 48,32! 40,70 0,96! -40,70', 'leather:1c1c30', t=5, b=4); [ln(q, 2.6, 'leather:4c4854') for q in ('~-46,52 0,74 46,52', '~-50,76 0,104 50,76')]; [P2('~20,72! 50,62! 48,90! 22,96!', 'cloth:1c2c5c', t=4, b=3)]; P('~0,38! 13,56 9,76 0,86! -9,76 -13,56', 'leather:2c2830', t=8, b=3); P('~0,46! 8,58 6,72 0,79! -6,72 -8,58', 'gem:c83010', t=10, b=4); P('~0,48! 4,54 0,59 -4,54', 'bone:c0a8a0', t=11, b=1); [ln(f'~-44,{y} 0,{y+8} 44,{y}', 3, 'cloth:1c3464') for y in (108, 120)]; toe('leather:1c1824', 134, 3)

with suit('leather120', 'rogue'):
    wailing('leather:40404e', 'leather:807c94', 'steel:747684', 'stone:6c7c8c', 'cloth:7c7870', 'glow:f09838', 'ff9860', 'ffa030', '6c30f0')   # Treacherous Shoulderpads
    with br('leather:45422b', 'steel:738079'): [O(x, 86, 4.6, 'glow:8bc62c', set='steel:738079') for x in (37, 5, 69, -27, -59)]; [I(f'{x+10},86 {x+22},86', 2.4, 'steel:98a49c') for x in (5, 37, -27, -59)]; [O(x + 16, y, 2, 'steel:98a49c') for x in (5, 37, -27, -59) for y in (77, 95)]   # Toskk's Maximized Wristguards
    with gl('leather:20233d', 'steel:8c99a4', back='leather:2c3050'): X('hand', 74, 94, 'cloth:76222e', t=4, b=2); [P(f'~{x-4},92! {x+4},92! {x},{72}!', 'steel:c0ccd4', t=7, b=2.5) for x in range(-60, 73, 19)]; pl('0,0 1,0 1,1', 'steel:8c99a4') if 0 else None; [P(f'~{x-5},140! {x+5},140! {x},154!', 'steel:b0bcc4', t=6, b=2.5) for x in (2, 25, 48)]   # Gloves of the Silver Assassin
    with wb('leather:241c2c', 'leather:3c3044', w=4): [ln(q, 2.6, 'leather:584a64') for s in (1, -1) for a in (0, 60, 120) for q in (f'~{s*(a+22)},124 {s*(a+34)},114 {s*(a+44)},122 {s*(a+36)},130 {s*(a+22)},124', f'~{s*(a+48)},112 {s*(a+58)},122 {s*(a+72)},130')]; P('~-12,108! 0,102 12,108! 13,122 5,140! -5,140! -13,122', 'crystal:2c8c5c', t=10, b=5, dome=True); [O(s * 5, 117, 2.6, 'black:08140c') for s in (1, -1)]; O(0, 131, 2.8, 'black:08140c', ry=4.6)   # Waistguard of the Creator
    with bt('leather:4c2b17', 'leather:c0b393', 'leather:c0b393', LOW, (62, 72)): [ln(q, 3, 'cloth:1d7d49') for q in ('~-30,100 -10,84 10,94 4,104 -4,98', '~10,86 24,78 34,88 28,96', '~-34,84 -24,76 -12,80')]; toe('leather:643c20', 134, 4); I('~-46,138 0,131 46,138', 2, 'leather:c0b393')   # Boots of the Whirling Mist

with suit('leather121', 'rogue'):
    wailing('leather:26263c', 'leather:58587c', 'steel:4c4c64', 'stone:50747c', 'cloth:2c2c48', 'glow:20c868', '40f0a0', '30e880', '6038e8')   # Shoulderpads of the Monolith
    with br('leather:2c1814', 'leather:3c1c18', y=(68, 109), w=4): [P(f'~{x-7},{y} {x},{y-5} {x+7},{y} {x},{y+5}', m, t=5 + i % 2, b=2) for i, (x, y, m) in enumerate((x, 82 + 9 * (k % 2), ('cloth:4c5c20', 'cloth:7c3420', 'cloth:3c4c1c', 'cloth:5c2440')[k % 4]) for k, x in enumerate(range(-66, 73, 9)))]; [I2(f'~{0},90 {30},78 {60},92', 1.6, 'leather:6c4830')]   # Bracers of Eternal Dreaming
    with gl('leather:4c3522', None, 'cloth:496e24', back='leather:5c4430'): rim('hand', 61, 68, 'leather:6c4c30'); [P(f'~{x-6},70! {x+6},70! {x},{90 + 5*(i%2)}!', 'crystal:86468c', t=6, b=3) for i, x in enumerate(range(-64, 73, 17))]; rim('hand', 99, 106, 'leather:6c4c30'); P('37,110 44,120 37,130 30,120', 'crystal:a05ca8', t=8, b=3)   # Icicle Shapers
    with bt('cloth:1c1c40', None, None, WIDE, (34, 38), 'cloth:141430'):   # Footsteps of Malygos: fur and strapped boards over navy cloth
        X('boot', 34, 42, 'cloth:24285c', t=3, b=2); X('boot', 40, 52, 'cloth:544a40', t=5, b=3, pat=('fur', 7)); [P(f'~{x-19},50! {x+19},48! {x+18},68! {x-18},70!', 'dwood:44342a', t=7, b=3) for x in (-44, 0, 44)]; X('boot', 48, 53, 'leather:4c3018', t=8, b=2); [O(x, 60, 2.4, 'copper:8c5c34') for x in (-54, -34, -10, 10, 34, 54)]; zig(82, 10, 'cloth:5c5248', 14, -66, 66, 13, t=5, pat=('fur', 7)); pl('~-16,88! 16,88! 20,116 0,126! -20,116', 'leather:2c241c', 'leather:4c4034', 6, 3); [ln(f'~-46,{y} 0,{y-4} 46,{y}', 3.4, 'cloth:5c5248') for y in (130,)]; toe('cloth:1c1c48', 136, 3)

with suit('leather122', 'rogue'):
    with bt('leather:292228', 'leather:544859', 'leather:3c3040', [(44, 0.03), (62, 0.02), (84, 0.004), (150, 0)], (44, 56)):   # Runed Ironhide Boots
        pl('~-20,62! 0,57 20,62! 18,96 0,104! -18,96', 'steel:3c343e', 'steel:6c6070', 6, 4, 2.6); [I(q, 2.6, 'glow:8030f0') for q in ('-6,68 -6,92', '-6,70 6,78 -6,86', '~34,66 42,76 34,86', '~-34,66 -42,76 -34,86', '28,96 40,96')]; [O(x, 50, 2.4, 'steel:7c7080') for x in (-28, 0, 28)]; lame(112, 'steel:3c343e', 5, 8, 5); toe('steel:3c343e', 132, 5); I('~-44,137 0,130 44,137', 2, 'steel:6c6070')
with suit('leather123', 'rogue'):
    with bt('leather:66432f', 'leather:d4c6b2', 'leather:3e261c', LOW, (62, 72)):   # Acidmaw Boots: a jaw closed round the ankle
        [P(f'~{x-5},72! {x+5},72! {x},86!', 'bone:d4c6b2', t=7, b=2.5) for x in range(-55, 60, 12)]; [P(f'~{x-5},104! {x+5},104! {x},90!', 'bone:d4c6b2', t=7, b=2.5) for x in range(-61, 67, 12)]; X('boot', 103, 110, 'leather:3e261c', t=5, b=3); [O(x, y, r, 'leather:7c5840') for x, y, r in ((-20, 118, 3), (12, 122, 4), (28, 116, 3), (-6, 128, 3))]; toe('leather:3e261c', 136, 4)
with suit('leather124', 'rogue'):
    with bt('leather:141a16', None, None, [(34, 0.035), (46, 0.055), (66, 0.03), (92, 0.004), (150, 0)], (34, 38), 'black:0a0c0a'):   # Frostbitten Fur Boots: black-green hide with eyes like a peacock's
        X('boot', 34, 46, 'leather:1c2824', t=5, b=4); [ln(q, 2.4, 'leather:2c3c34') for q in ('~-60,64 0,70 60,64', '~-46,84 0,92 46,84')]; [(O(x, y, r, 'crystal:1c7c8c', set='leather:0c120e', ry=r * 1.4), O(x - r * 0.15, y - r * 0.2, r * 0.55, 'glow:c8a424', ry=r * 0.75), O(x + r * 0.2, y + r * 0.5, r * 0.3, 'glow:c04c1c')) for x, y, r in ((8, 58, 7), (40, 60, 6), (-34, 58, 6), (24, 80, 5), (-14, 82, 5), (4, 96, 4))]; [lame(y, 'leather:1c2420', 4, 8, 6) for y in (108, 120)]; toe('leather:18201c', 134, 4)

# Pieces that were models of their own (scripts/blender/iconic.py), drawn here after WoW's.
with suit('leather125', 'rogue'):
    patchover('leather:6c4428', 'leather:4c2c18'); wicked()   # Eye of Rend; Mantle of Wicked Revenge
with suit('leather126', 'rogue'):
    patchover('leather:24242a', 'leather:18181c'); merciless()   # Lizardscale Eyepatch; Bladed Shoulderpads of the Merciless
with suit('leather127', 'rogue'): mooncrown()   # Moon-Crown Antlers
with suit('leather128', 'rogue'): dreadcowl()   # Cowl of Defiance
with suit('leather129', 'rogue'): dreadcowl()   # Malefic Mask of the Shadows
with suit('leather130', 'rogue'): blindfold()   # Cursed Vision of Sargeras
with suit('leather131', 'rogue'): punishsack()   # Geistlord's Punishment Sack
