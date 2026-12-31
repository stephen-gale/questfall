# Karazhan's servants and its master (scripts/zone-people/s.json), sheets 896 to 907, each after WoW's own model of them turned right round: Medivh in black, red and
# raven's feathers; the steward, the stage manager, the smith and the cook in their working clothes; Calliard's black hide, Bennett's plate, Kamsis's hat and gold skirt;
# Gradav and Wravien in the Warlock's and the Mage's own robes (Dreadmist and Netherwind), as WoW dresses them.
from bosshide import *
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat
from suits_zone_b import *
from suits_zone_b import S, S2
from suits_zone_c import fingerless, frames, x_
from suits_zone_d import cowl, COWL, hatrow
from suits_zone_a import nk
import suits_set_mage_a, suits_set_warlock_a as WL
from tailor import Suit
FULL = '-50,0 50,0 50,80 -50,80'
@contextmanager
def more(n):
    """A suit taken up again: what's drawn goes on top."""
    NOW[0] = SUITS[n]; yield SUITS[n]; NOW[0] = None
def slot_(p): return p['slot'] if isinstance(p, dict) else p.slot
def clone(n, src, less=()):
    a = Suit(n, SUITS[src].body); a.pieces = [p for p in SUITS[src].pieces if slot_(p) not in less]; a.tall = SUITS[src].tall; a.forms = getattr(SUITS[src], 'forms', 0); SUITS[n] = a
def frill(q, m): I2(q, 3.4, D(m, 0.62)); I2(q, 2.2, D(m, 1.05))
def sleeve_(m, lo, seed, y1=113, span=(0.2, 0.9), n=15, k=1.0):
    X('gown', -5, y1, m, t=2.5, to=lo, way='v', span=span, **WV); wr('gown', 6, y1 - 12, n, seed, d=0.36 * k, l=0.34 * k); [S(q, 9, 0.45 * k, 0.4 * k) for q in ('~8,54 34,60 64,53', '~-60,56 -34,61 -10,55')]; Z('~14,2 37,-4 62,2 58,24 18,24', 1.14, 9); Z('~20,64 54,64 52,92 24,92', 1.1, 9)
def waves(y0, y1, n, seed, k=1.0):
    g = np.random.default_rng(seed)
    for i in range(n): x, y, L = g.uniform(-198, 150), y0 + (y1 - y0) * (i + g.uniform(0, 1)) / n, g.uniform(34, 76); S(f'~{x:.0f},{y:.0f} {x+L*.35:.0f},{y+g.uniform(-4,4):.0f} {x+L*.7:.0f},{y+g.uniform(-4,4):.0f} {min(x+L,199):.0f},{y+g.uniform(-3,3):.0f}', [3, 8, 3], 0.36 * k, 0.4 * k)

# ── Berthold, the tower's doorman ─────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather897', 'rogue'):   # a dark olive tail-less coat with notched lapels, four silver frogs, a white collar lined in black, a black tie; black breeches, boots with an ochre fall
    OL, OD, LP, WH, BK = 'cloth:68705a', 'cloth:30361f', 'cloth:7c8672', c_('eceef0'), 'cloth:201e22'
    nk(c_('eceef0'), 'black:18161a', lean=0.05)
    with chest():
        X('torso', -4, 126, OL, t=3, to=OD, way='v', span=(0.05, 0.75), **WV); waves(30, 122, 20, 5); [S2(q, 9, 0.5, 0.45) for q in ('~20,60 44,68 84,58', '~14,92 40,98 88,92', '~196,30 168,44 140,34', '~150,14 170,60 166,96', '~196,70 160,78 124,70')]; Z2('~40,20 84,14 84,44 40,48', 1.2, 10); Z2('~150,14 192,20 188,60 150,56', 1.22, 12)
        P('~-32,-5! 32,-5! 18,24 0,48! -18,24', WH, t=4, b=2); I2('~25,-5 19,6 9,15', 2.8, 'black:141216'); [S2(q, 5, 0.4, 0.2) for q in ('~6,18 10,24 6,34',)]; P2('~5,14! 20,2 26,-5! 31,-5! 24,14 10,24!', WH, t=6, b=2); I2('~6,15 11,23 24,13', 1.3, D(WH, 0.6))
        P('~-5.5,13! 0,11 5.5,13! 4,22! -4,22!', BK, t=8, b=3); P('~-3.6,21! 3.6,21! 9,33! 3,36! 1,30! -2,38! -8,34!', BK, t=7, b=2); S('~-3,16 0,18 3,16', 4, 0.3, 0.8); I('0,23 2,32', 1, D(BK, 2.2))
        P2('~31,-5! 50,-5! 50,8 62,17! 51,20! 52,27 26,42 3,58! 12,34 24,14', LP, t=7, b=3, **WV); I2('~50,-4 50,8 61,17 51,20 51,27 26,41 3,57', 1.8, D(LP, 1.45)); I2('~31,-4 24,14 12,34 2,54', 1.6, D(LP, 0.45)); I2('~36,16 44,18 51,20', 1.5, D(LP, 0.42)); S2('~42,0 38,14 26,30', 6, 0.35, 0.35)
        I('0,56 0,126', 2.6, 'black:0e0f0a'); I('3,58 3,126', 1, D(OL, 0.9))
        for y, r in ((62, 3.0), (75, 3.2), (87, 3.0), (105, 3.8)): I(f'-10,{y} 10,{y}', 3.4, 'black:141410'); I(f'-9,{y-.4} 9,{y-.4}', 1.4, D(OL, 0.8)); [(O(s * 9.5, y, r * .82, 'steel:b4ac9c', ry=r * 1.25, set='black:12120c'), O(s * 9.5 - .7, y - 1.4, r * .3, 'steel:f0e8d8')) for s in (1, -1)]
        P2('~200,-5! 150,-5! 156,6 178,16 200,34!', LP, t=7, b=3, **WV); I2('~151,-4 157,7 179,17 200,35', 1.8, D(LP, 1.4)); I2('~150,-4 155,9 177,19 199,38', 1.4, D(OL, 0.42)); I2('97,28 98,120', 1.4, D(OL, 0.5)); I2('199,38 199,122', 1.4, D(OL, 0.55))
    with gown(flare=[(0, 0.004), (50, 0.008), (88, 0.020), (106, 0.010), (113, 0.004)]):
        sleeve_(OL, OD, 31, span=(0.05, 0.8)); X('gown', 108, 113, 'black:15160e', t=4, b=1.5); I('-73,104.5 73,104.5', 2.6, 'black:15160e'); I('-73,103 73,103', 1.2, D(OL, 1.25)); I('58,86 58,104', 1.6, 'black:15160e')
        [(O(x, y, 2.3, 'steel:b8b0a0', ry=3.0, set='black:14140e'), O(x - .5, y - 1, .8, 'steel:fff8e8')) for x in (62, 69) for y in (92, 99.5)]
    with belt():
        BT = 'leather:5c3c34'; X('belt', 109, 129, BT, t=4, b=3); I('-200,110.5 200,110.5', 1.4, D(BT, 1.5)); I('-200,128 200,128', 1.6, D(BT, 0.4)); scr(-190, 112, 190, 126, BT, 60, 4, 9, .05); [(O2(x, 119, 2.5, 'steel:b8a890', ry=4, set='black:1c100c'),) for x in (62, 72, 122, 132)]
        P('~-18,106! 18,106! 19,134! -19,134!', 'steel:c0b8a8', t=9, b=4); scr(-16, 108, 16, 132, 'steel:c0b8a8', 24, 7, 8); I('-17,107 17,107 18,133 -18,133', 1.4, D('steel:c0b8a8', 0.5), closed=True); Z('-14,110 14,110 12,118 -14,120', 1.2, 4); O(0, 130, 1.4, 'black:2c2620')
    BB_ = 'cloth:34363a'
    with hips(): hb(BB_, seam_=False); waves(130, 172, 9, 8, 1.1)
    with legs(): lb(BB_, 12, seam_=False, n=13)
    with bb('leather:6c3828', 'leather:5a2e20', 52, FALL, line=False): X('boot', 51, 72, 'leather:7c5818', t=6, b=4, to='leather:543818', way='v'); I('-66,53 66,53', 1.6, 'leather:a07c34'); [S(q, 8, 0.4, 0.4) for q in ('~-60,60 -40,66 -20,61', '~6,62 22,66 44,60')]; wr('boot', 78, 106, 10, 6, d=0.5, l=0.5); Z('~-70,72 70,72 70,80 -70,80', 0.7, 4)

# ── Barnes and Koren: a torn singlet under broad braces, a high girdle hung with steel ──────────────────────────────────────────────
def workman(SH, SLO, ST, SD, GI, BE, sk):
    """ST the braces, SD the patches on the shoulder, GI the girdle under the breast, BE the belt over it."""
    with chest():
        X('torso', -4, 126, sk, t=1.2, b=1); g = np.random.default_rng(3); zz_ = lambda a, b: ' '.join(f'{x+g.uniform(-2.4,2.4):.1f},{y:.1f}!' for x, y in zip(np.linspace(a[0], b[0], 7), np.linspace(a[1], b[1], 7)))
        P2('~0,42! 6,36! 8,30! 14,24! 17,14 24,-5! ' + '74,-5! ' + zz_((78, 0), (92, 52)) + ' 100,60! 104,60! 104,126! 0,126!', SH, t=4, b=2, to=SLO, way='v', span=(0.35, 0.85), **WV); P2('~200,14! 176,-5! 128,-5! ' + zz_((124, 0), (110, 52)) + ' 100,60! 100,126! 200,126!', SH, t=4, b=2, to=SLO, way='v', span=(0.45, 0.9), **WV)
        I2('~1,41 6,35 8,29 14,23 17,14 24,-4', 2, D(SH, 0.62)); I2('~176,-4 199,13', 1.8, D(SH, 0.62)); [S(q, 6, 0.3, 0.12) for q in ('0,4 0,40', '~4,12 14,10 22,4', '~-4,12 -14,10 -22,4')]
        for i in range(40): y = g.uniform(8, 38); x = g.uniform(-1, 1) * (17 - y * .36); I(f'{x:.1f},{y:.1f} {x*.8:.1f},{y+4:.1f}', 0.9, D(sk, 0.68))
        [S2(q, 9, 0.5, 0.35) for q in ('~4,54 24,62 48,56', '~8,70 26,74 46,68', '~196,40 176,50 156,40', '~196,64 170,70 154,62', '~186,16 180,40 184,70')]; waves(48, 86, 12, 6, 0.8)
        P2('~47,-5! 69,-5! 76,22 78,48 70,70 68,92! 50,92! 53,70 60,48 56,22', ST, t=6, b=3); I2('~69,-4 76,22 78,48 70,70 68,91', 1.8, D(ST, 0.4)); I2('~47,-4 56,22 60,48 53,70 50,91', 1.5, D(ST, 0.42)); I2('~51,-2 60,22 64,48 57,70 54,90', 1.0, D(ST, 1.4)); [S2(q, 7, 0.5, 0.45) for q in ('~60,34 68,38 76,34', '~60,56 66,60 74,56', '~54,74 62,78 69,74')]
        P2('~122,-5! 146,-5! 150,30 146,60 144,92! 126,92! 128,60 132,30', ST, t=6, b=3); I2('~146,-4 150,30 146,60 144,91', 1.5, D(ST, 0.42)); I2('~122,-4 132,30 128,60 126,91', 1.8, D(ST, 0.4)); I2('~142,-2 146,30 142,60 140,90', 1.0, D(ST, 1.4)); [S2(q, 7, 0.5, 0.45) for q in ('~132,40 140,44 148,40', '~128,66 136,70 146,66')]
        for x, f in ((59, 1), (134, -1)):
            P2(f'~{x-13},-5! {x+13},-5! {x+12},9 {x},13! {x-12},9', SD, t=9, b=3); I2(f'~{x-12},8 {x},12 {x+12},8', 1.4, D(SD, 1.6)); [(O2(x + a, 4, 2.3, 'steel:d0ccc8', set='black:100c0a')) for a in (-6, 6)]
            for y0, y1 in ((14, 21), (23, 30)): q = f'{x-9+f*2},{y0} {x+10+f*2},{y0} {x+11+f*2},{y1} {x-8+f*2},{y1}'; I2(q, 4.4, 'black:14100e', closed=True); I2(q, 2.8, 'steel:a8a4a4', closed=True); I2(q, 0.9, 'steel:f0ecec', closed=True)
        P('~-40,106! -38,86 -26,77 0,75 26,77 38,86 40,106!', GI, t=6, b=4); I('~-39,104 -37,86 -26,78 0,76 26,78 37,86 39,104', 2, D(GI, 0.4)); I('~-35,102 -33,87 -24,81 0,79 24,81 33,87 35,102', 1.1, D(GI, 1.5)); S('~-30,92 0,88 30,92', 8, 0.4, 0.4); [O2(x, y, 2.4, 'steel:d8d0c8', set='black:140e0a') for x, y in ((25, 85), (56, 88), (69, 88), (131, 88), (142, 88))]
        P2('~200,78! 160,79 126,84! 122,106! 200,106!', GI, t=6, b=4); I2('~200,79 160,80 126,85', 2, D(GI, 0.42)); I2('~200,83 160,84 128,89', 1.1, D(GI, 1.5)); S2('~196,92 160,95 130,92', 8, 0.4, 0.4); P2('~44,82! 76,80! 80,106! 42,106!', D(GI, 0.8), t=6.5, b=3); I2('~44,83 76,81', 1.4, D(GI, 1.4)); [O2(x, 88, 2.4, 'steel:d8d0c8', set='black:140e0a') for x in (52, 69)]
    with gown(off=0.012): bared(sk, hairy=True); g = np.random.default_rng(4); P('~-76,-5! 76,-5! 76,2! ' + ' '.join(f'{x},{g.uniform(1,6):.1f}!' for x in range(68, -72, -8)) + ' -76,2!', SH, t=4, b=2, **WV)
    with belt():
        X('belt', 101, 131, BE, t=5, b=4); I('-200,102.4 200,102.4', 1.6, D(BE, 1.7)); I('-200,130 200,130', 2, D(BE, 0.35)); I('-200,107 200,107', 1.2, D(BE, 0.45)); scr(-190, 104, 190, 128, BE, 70, 5, 9, .05); S('~-200,118 -100,121 0,118 100,121 200,118', 7, 0.35, 0.45)
        for i, x in enumerate(range(32, 200, 15)):
            if i % 3 != 1: P2(f'~{x-3.4},100! {x+3.4},100! {x+1.6},113 {x+2.4},128! {x-2.4},128! {x-1.6},113', 'steel:a8a4a0', t=8, b=2); I2(f'{x-.8},102 {x-.6},126', 0.9, 'steel:f4f0ec')
            else: O2(x, 115, 6.2, 'steel:5c5868', ry=8); O2(x, 115, 4.4, 'steel:c4c4d4', ry=6, set='black:14121a'); [I2(q, 1, 'black:2c2c3c') for q in (f'{x},110 {x},120', f'{x-3.4},115 {x+3.4},115')]; O2(x, 113.6, 1.4, 'steel:ffffff')
        P('-17,100 17,100 17,133 -17,133', 'steel:c8c0b4', t=10, b=4); P('-10,107 10,107 10,126 -10,126', D(BE, 1.1), t=10.5, b=1.5); I('-10,107 10,107 10,126 -10,126', 2, 'black:14100e', closed=True); I('-16,101.6 16,101.6', 1.5, 'steel:fff8f0'); scr(-15, 101, 15, 132, 'steel:c8c0b4', 18, 9, 6); I('0,118 14,118', 3, 'steel:e0d8cc')
def slits(x, y0, y1, m, step=8.5):
    for y in np.arange(y0, y1, step): O(x, y, 1.7, D(m, 0.24), ry=3.3); I(f'{x+2},{y-3} {x+2},{y+3}', 0.8, D(m, 1.35))
with suit('leather898', 'rogue'):   # Barnes: tan braces, mustard breeches slit down the side, patched at the knee, tall black boots with two buckles
    SK, MU = lit_(HIS[2]), 'cloth:c4a01c'; workman(c_('f0ece2'), c_('b8ac98'), 'leather:b87c30', 'leather:8c5820', 'leather:a06c2c', 'leather:6c4424', SK)
    with hips():
        hb(MU, seam_=False); Z2('~40,124 100,124 100,140 40,140', 0.85, 8); [slits(s * x, 130, 178, MU) for s in (1, -1) for x in (92, 104)]; [(P2(f'{x-2.4},122 {x+2.4},122 {x+2},134 {x-2},134', D(MU, 1.25), t=4, b=1.5), I2(f'{x-2.6},134.6 {x+2.6},134.6', 1.2, D(MU, 0.4))) for x in (26, 70, 130, 178)]
    with legs():
        lb(MU, 21, seam_=False, n=13, to='cloth:9c8420', way='v'); [slits(x, 2, 42, MU) for x in (26, 40)]
        P('~-70,46! 0,44 70,46! 70,64! 0,62 -70,64!', 'leather:8c5c34', t=4, b=2.5); [I(f'~-70,{y} 0,{y-2} 70,{y}', 1.8, 'leather:4c2c14') for y in (46.4, 63)]; S('~-66,56 0,52 66,56', 8, 0.4, 0.4); X('leg', 64, 88, D(MU, 0.86), t=2, b=1, **WV); wr('leg', 66, 86, 5, 4); [P(f'~{x-2},70! {x+2},70! {x+2.6},82! {x},86! {x-2.4},81!', 'leather:5c3c14', t=3, b=1) for x in (20, 28, 42)]
        KN = 'leather:c08038'; P('~-22,29! -8,31 6,28 21,30! 19,42 22,54 18,69! 0,67 -18,70! -17,56 -21,42', D(KN, 0.45), t=6, b=2.5); P('~-19,32! -8,34 6,31 18,33! 16,43 19,54 15,66! 0,64 -15,67! -14,56 -18,43', KN, t=7.5, b=3); Z('~-12,38 10,36 10,50 -12,50', 1.2, 5); S('~-14,52 0,55 16,51', 6, 0.4, 0.4); [O(x, y, 1.9, 'leather:3c200c') for x, y in ((-13, 37), (13, 36), (-10, 62), (11, 61), (0, 49))]; scr(-14, 34, 14, 64, KN, 22, 3, 7)
    BL = 'leather:302c34'
    with bb(BL, 'leather:232126', 52, FALL, line=False):
        X('boot', 51, 62, D(BL, 1.2), t=5, b=3); I('-66,52.6 66,52.6', 1.6, D(BL, 2.4)); [(I(f'-66,{y} 66,{y}', 3.2, D(BL, 0.35)), I(f'-66,{y+2.4} 66,{y+2.4}', 2.4, D(BL, 2.1))) for y in (71, 84)]; wr('boot', 60, 104, 12, 5, d=0.5, l=0.7); X('boot', 92, 95, D(BL, 0.5), t=3, b=1)
        frames(6, 30, 55, 69, 'steel:c8c4c4', 3.4); frames(9, 27, 74, 84, 'steel:a8a4a8', 2.8); I('-22,55 -21,100', 1.6, D(BL, 0.4)); stitch('-19,56 -18,98', D(BL, 2.2), 4.5, 1)
with suit('leather899', 'rogue'):   # Koren: the same in black, the singlet scorched; grey breeches with a woven band, laced in blue, plum at knee and boot; bracers, fingerless gloves
    SK, GM, PL, BU = lit_(HIS[4]), 'cloth:7c7884', 'cloth:4c3e4c', 'cloth:4c7098'; workman(c_('f4f2f0'), c_('6c5450'), 'leather:5c484c', 'leather:3c3a40', 'leather:3a3032', 'leather:28262a', SK)
    with hips():
        hb(GM, seam_=False); P2('~84,132! 118,132! 118,178! 80,178!', D(PL, 1.1), t=3, b=2, **WV); [zag(s * x, 134, 178, 5, BU, 7, 2.6) for s in (1, -1) for x in (92, 108)]
        X('torso', 122, 147, 'cloth:646860', t=5, b=3); [I(f'-200,{y} 200,{y}', 2, 'cloth:34382f') for y in (133.5, 146)]; I('-200,132 200,132', 1.2, 'cloth:9ca090')
        for i, x in enumerate(np.arange(-194, 200, 12.5)): P(f'{x-5:.1f},144! {x:.1f},135! {x+5:.1f},144!', ('cloth:a04c44', 'cloth:5c8c90', 'cloth:c4c4bc')[i % 3], t=6, b=1.2); I(f'{x+6.2:.1f},135 {x+2.6:.1f},142', 1.3, 'cloth:c0c0b8')
    with legs():
        lb(GM, 33, seam_=False, n=13); P('~18,-4! 50,-4! 48,30 50,50! 20,50!', D(PL, 1.15), t=3, b=2, **WV); [zag(x, -2, 30, 4.6, BU, 5, 2.6) for x in (26, 42)]; Z('~18,-4 22,-4 22,48 18,48', 0.7, 2)
        P('~-70,47! -20,46 0,40 20,46 70,47! 70,60! 20,62 0,65 -20,62 -70,60!', PL, t=4, b=3, **WV); [S(q, 7, 0.45, 0.5) for q in ('~-20,50 0,46 20,50', '~-18,58 0,61 18,58')]; X('leg', 61, 88, 'cloth:646668', t=2.5, b=2, **WV); wr('leg', 63, 86, 6, 5); [(I(q, 3.8, D(BU, 0.4)), I(q, 2.1, 'cloth:54808c')) for q in ('~22,64 30,68 24,74 32,80 26,86', '~46,64 38,69 46,75 38,81 44,86', '~-6,66 0,72 -4,80')]
    with bb('leather:6c4c3c', 'leather:5c545c', 52, FALL, line=False):
        X('boot', 51, 66, 'leather:564854', t=6, b=4); I('-66,52.6 66,52.6', 1.6, 'leather:84747e'); X('boot', 66, 69, 'leather:2c2028', t=4, b=1); wr('boot', 70, 88, 7, 7, d=0.5, l=0.5); X('boot', 88, 93, 'leather:4c4448', t=4, b=2); [zag(x, 56, 92, 4, BU, 7, 2.2) for x in (24, 38)]
        aband(9, 15, 'cloth:7c7638'); aline(9, 1.4, 'cloth:3c3814')
    with bracers(off=0.016):
        LV = 'leather:8c8494'; X('fore', 66, 94, LV, t=4, b=3); [X('fore', a, b, D(PL, 0.9), t=5.5, b=2) for a, b in ((65, 71), (88, 94))]; [I(f'-73,{y} 73,{y}', 1.2, D(PL, 1.7)) for y in (66.4, 89.4)]; S('~-60,78 -30,81 0,78', 7, 0.35, 0.4); [(I(f'{x-6},73 {x+6},79 {x-6},86', 3.4, 'black:1c1826'), I(f'{x+6},73 {x-6},79 {x+6},86', 3.4, 'black:1c1826'), I(f'{x-6},73 {x+6},79 {x-6},86', 1.4, 'cloth:5c5874')) for x in (28, 46)]; scr(-70, 72, 70, 87, LV, 24, 4, 8)
    fingerless('leather:483c4c', end=147)

# ── Hastings, the cook ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
def spray(x, y, m, s=1.0, f=1):
    """The little scroll worked on a cuff."""
    for q in (((-9, -3), (-5, 1), (0, -1), (5, 1), (9, -3)), ((-6, 1), (-3, 5), (0, 3), (3, 5), (6, 1)), ((0, 3), (0, 8))): p = '~' + ' '.join(f'{x+a*s:.1f},{y+b*s*f:.1f}' for a, b in q); I(p, 3.0, D(m, 0.35)); I(p, 1.7, m)
with suit('leather903', 'rogue'):   # a rust jacket over a cream collar, a pale placket under a gold tassel, a woven belt, tan breeches laced at the side and bound in red
    SK, RU, RD, CR, MS, TN, RE, SL = lit_(HIS[2]), 'cloth:b06c30', 'cloth:5c4010', c_('ecd8ac'), 'cloth:cc9c4c', 'cloth:b8904c', 'cloth:a84430', 'cloth:646054'
    nk(CR, None, lean=0.06)
    with chest():
        X('torso', -4, 126, RU, t=3, to=RD, way='v', span=(0.15, 0.9), **WV); waves(24, 122, 20, 15); [S2(q, 9, 0.5, 0.45) for q in ('~20,56 44,64 84,54', '~16,90 40,96 88,90', '~196,34 168,46 140,36', '~150,16 168,60 164,96')]; Z2('~40,14 84,10 84,40 40,46', 1.18, 10); Z2('~146,10 190,24 188,60 146,56', 1.2, 12)
        P('~-26,-5! 26,-5! 12,20 5,30! -5,30! -12,20', SK, t=3.5, b=1); S('0,2 0,26', 5, 0.3, 0.1); P2('~24,-6! 48,-6! 48,6 40,20! 34,14! 26,24! 20,14 13,28! 7,20 16,8', CR, t=7, b=3); I2('~47,-4 47,6 40,19 34,13 26,23 20,13 13,27', 1.6, D(CR, 0.5)); S2('~34,-3 30,6 22,14', 6, 0.35, 0.2)
        P('~-10,28! 10,28! 11,118! -11,118!', c_('ccb478'), t=4, b=2, to=c_('a08c50'), way='v'); I2('10,29 11,117', 1.8, D(RD, 0.7)); I('0,60 0,118', 2, D(CR, 0.35)); [I2(f'~{x},66 {x+.8},90 {x},114', 1.8, c_('f0e4c0')) for x in (4.6,)]; [O2(5, y, 2, c_('f0e4c0')) for y in (112,)]
        GO = 'gold:c0a434'; P('~-9,26! 9,26! 8,34 0,62! -8,34', 'cloth:7c6c20', t=5.5, b=2); [(I(f'~-7,{y} 0,{y+5} 7,{y}', 4, D(GO, 0.35)), I(f'~-7,{y} 0,{y+5} 7,{y}', 2.4, GO)) for y in (28, 35, 42, 49)]; [O2(5.5, y, 1.5, GO) for y in (32, 39)]; pl('0,56 3,61 0,68 -3,61', GO, D(GO, 1.5), 7, 1.5, 1); O(0, 73, 1.7, GO)
        P2('~200,-6! 152,-6! 162,4 184,14 200,30!', CR, t=7, b=3); I2('~153,-4 163,5 184,15 200,31', 1.7, D(CR, 0.5)); I2('97,28 98,122', 1.4, D(RU, 0.5))
    with gown(flare=[(0, 0.004), (50, 0.010), (88, 0.026), (96, 0.010), (113, 0.010)]):
        sleeve_(RU, 'cloth:70440c', 37, span=(0.15, 0.85)); X('gown', 97, 113, MS, t=5, b=3, **WV); I('-73,98.4 73,98.4', 1.5, D(MS, 1.4)); I('-73,97 73,97', 2, 'cloth:3c2408'); I('-73,110 73,110', 1.4, D(MS, 0.55)); spray(58, 102, 'cloth:6c4410', 0.9); spray(58, 102, 'cloth:6c4410', 0.55)
    with belt():
        X('belt', 104, 137, 'cloth:70302a', t=4, b=3); [(X('belt', a, a + 7.5, 'cloth:b8564c', t=7, b=3.5), I(f'-200,{a+1.6} 200,{a+1.6}', 1.6, 'cloth:e08c7c'), I(f'-200,{a+7} 200,{a+7}', 1.4, 'cloth:541c18')) for a in (104, 129.5)]
        for i, x in enumerate(range(-192, 208, 24)):
            if i % 2: P(f'{x-8},112.5 {x+8},112.5 {x+8},128.5 {x-8},128.5', 'cloth:c89c54', t=5.5, b=2); I(f'{x-3},113 {x-3},128', 1.2, 'cloth:8c6428'); I(f'{x+3},113 {x+3},128', 1.2, 'cloth:8c6428')
            else: P(f'{x-11},112.5 {x+11},112.5 {x+11},128.5 {x-11},128.5', 'cloth:4c5034', t=5, b=1); [(P(f'{x+a-4.4},{y0}! {x+a+4.4},{y0}! {x+a},{y1}!', m, t=6, b=1.5), I(f'{x+a-4.4},{y0} {x+a+4.4},{y0} {x+a},{y1}', 1.1, 'cloth:3c2c14', closed=True)) for a, y0, y1, m in ((-5.5, 113.5, 127, 'cloth:98a088'), (5.5, 113.5, 127, 'cloth:98a088'), (0, 127.6, 114, 'cloth:b8a050'))]
    with hips(): hb(TN, seam_=False); waves(132, 172, 9, 4, 1.0); [zag(s * 98, 134, 178, 5.5, 'leather:6c4420', 6, 3.0) for s in (1, -1)]; I2('90,134 91,178', 1.6, 'cloth:b06c5c')
    with legs():
        lb(TN, 41, seam_=False, n=8, to='cloth:98743c', way='v'); zag(36, -2, 27, 5, 'leather:6c4420', 5, 3.0)
        X('leg', 27, 36, RE, t=4, b=2.5); X('leg', 36, 53, SL, t=3, b=2, **WV); [P(f'{a},36 {a+5},36 {a+5},53 {a},53', RE, t=4, b=2) for a in (18, 48)]; wr('leg', 38, 52, 6, 8, d=0.5, l=0.5); X('leg', 52, 59, RE, t=4.5, b=2.5); X('leg', 59, 88, 'cloth:98803a', t=2.5, b=2, **WV); wr('leg', 62, 86, 7, 9, d=0.5, l=0.5); zag(38, 60, 86, 5, 'leather:8c4c24', 5, 3.0)
        [(I(f'-66,{y+1.4} 66,{y+1.4}', 1.4, D(RE, 1.5)), I(f'-66,{y+4.6} 66,{y+4.6}', 2, D(RE, 0.6)), I(f'-66,{h} 66,{h}', 1.4, 'cloth:3c1410')) for y, h in ((27, 36), (52, 59))]
    with boots(flare=[(66, 0.005), (90, 0.0), (150, 0)]):
        X('boot', 66, 138, SL, t=2.5, b=2, **WV); X('boot', 66, 74, RE, t=5, b=2.5); I('-66,67.4 66,67.4', 1.4, D(RE, 1.5)); I('-66,74 66,74', 1.6, 'cloth:3c1410'); shoe_('leather:6c5c34'); aband(-16, -4, RE); aline(-10, 1.4, D(RE, 0.5)); aline(0, 2, 'leather:2c2410'); [x_(16, y, 7, 4, 'leather:8c5c28') for y in (78, 86)]

# ── Sebastian, the organist ────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather905', 'rogue'):   # a blue waistcoat laced over a white shirt, blue garters on the sleeves, a brown belt with a three-cornered buckle, black breeches, ringed grey boots
    SK, BU, BD, WH, CO = lit_(HIS[3]), 'cloth:4a48a4', 'cloth:262064', c_('f0eee8'), 'leather:b08c4c'
    nk(WH, None, lean=0.07)
    with chest():
        X('torso', -4, 126, WH, t=2, **WV); P('~-26,-5! 26,-5! 12,16 0,40! -12,16', SK, t=3, b=1); S('0,4 0,34', 5, 0.35, 0.1)
        P2('~24,-6! 44,-6! 38,8 26,24 6,46! 8,34! 12,28! 14,18! 20,10', WH, t=6, b=3); I2('~24,-4 19,10 13,18 11,28 7,34 5,44', 1.8, D(WH, 0.55)); [S2(q, 4, 0.4, 0.2) for q in ('~34,-2 28,8 20,18',)]; (I('~-10,26 0,30 10,26', 2.6, D(CO, 0.4)), I('~-10,26 0,30 10,26', 1.5, 'gold:c89c4c'))
        VQ = '~40,-5! 72,-5! 80,20 88,42 100,56! 104,126! 26,126! 14,108 3,88! 3,40! 12,28! 14,36! 22,20! 26,22! 34,8'; P2(VQ, BU, t=6, b=3, to=BD, way='v', span=(0.15, 0.9), **WV); P2('~200,-5! 134,-5! 126,20 116,42 100,56! 100,126! 200,126!', BU, t=6, b=3, to=BD, way='v', span=(0.15, 0.9), **WV)
        waves(14, 120, 24, 9, 1.1); [S2(q, 9, 0.5, 0.5) for q in ('~10,60 40,68 86,58', '~10,84 44,90 94,82', '~24,112 60,116 98,110', '~196,24 164,34 134,24', '~196,54 160,62 120,54')]; I2('~40,-4 34,8 26,22 22,20 14,36 12,28 3,41 3,88 14,108 26,125', 1.9, D(BD, 0.6)); I2('~72,-4 80,20 88,42 100,56', 3.6, D(BD, 0.9)); I2('~134,-4 126,20 116,42 101,56', 3.6, D(BD, 0.9)); I2('~69,-4 77,20 85,42 98,58', 1.2, D(BU, 1.4)); X('torso', 121, 126, D(BD, 0.7), t=6.5, b=2) if 0 else None
        [S(q, 6, 0.35, 0.2) for q in ('0,96 0,126', '~-10,110 -14,126', '~10,110 14,126')]
        for y in (40, 52, 64, 76): I(f'~-8,{y} 0,{y+5} 8,{y+10}', 2.8, D(CO, 0.35)); I(f'~8,{y} 0,{y+5} -8,{y+10}', 2.8, D(CO, 0.35)); I(f'~-8,{y} 0,{y+5} 8,{y+10}', 1.6, CO); I(f'~8,{y} 0,{y+5} -8,{y+10}', 1.6, CO); [O2(8.6, z, 2.2, 'steel:c8c0b4', set='black:100c28') for z in (y, y + 10)]
    with gown(flare=[(0, 0.006), (50, 0.012), (86, 0.028), (97, 0.008), (113, 0.008)]):
        sleeve_(c_('f0ede6'), c_('bab6ac'), 43, span=(0.2, 0.75), k=0.9); P('-76,34 76,34 76,51 -76,51', BU, t=6, b=3, to=BD, way='v', **WV); [I(f'-73,{y} 73,{y}', 1.8, D(BD, 0.7)) for y in (34.6, 50.4)]; I('-73,37 73,37', 1.2, D(BU, 1.35)); S('~-70,44 -30,41 0,45', 7, 0.4, 0.4); [(I(q, 2.8, D(CO, 0.35)), I(q, 1.5, CO)) for q in ('30,38 46,47', '46,38 30,47', '30,42.5 46,42.5')]; [O(x, y, 1.9, 'steel:d0c8b8', set='black:100c28') for x in (29, 47) for y in (38, 47)]
        X('gown', 98, 113, c_('f6f4f0'), t=5, b=3); I('-73,98 73,98', 1.8, D(WH, 0.5)); I('-73,110.5 73,110.5', 1.2, D(WH, 0.65)); spray(58, 101.5, 'leather:9c6c38', 0.85)
    with belt():
        BT = 'leather:a86838'; X('belt', 105, 135, BT, t=5, b=4); I('-200,106.4 200,106.4', 1.7, D(BT, 1.5)); I('-200,112 200,112', 1.5, D(BT, 0.42)); I('-200,129 200,129', 1.5, D(BT, 0.42)); I('-200,134 200,134', 1.8, D(BT, 0.35)); scr(-190, 108, 190, 132, BT, 80, 5, 10, .05); [O2(x, 121, 2.5, 'black:201008', set=D(BT, 1.35)) for x in (48, 64, 80)]
        P2('~18,107! 34,107! 40,114 41,127 34,133! 18,133!', D(BT, 1.1), t=7, b=3); I2('~20,108 34,108 40,114 41,127 34,132 20,132', 1.5, D(BT, 0.4)); P('~-21,103! 21,103! 24,108 4,139! -4,139! -24,108', D(BT, 0.85), t=8, b=3); T('-16,109 16,109 0,133 -16,109', 2.8, 'steel:dcd0c8'); I('-15,108 15,108', 1.2, 'steel:ffffff'); I('-8,114 8,114 0,126', 1.4, D(BT, 0.4), closed=True)
    TR = 'cloth:322e2c'
    with hips(): hb(TR, seam_=False); waves(130, 172, 9, 7, 1.2)
    with legs(): lb(TR, 51, seam_=False, n=13)
    GB = 'leather:5c5c64'
    with boots(flare=[(60, 0.010), (74, 0.008), (92, 0.0), (150, 0)]):
        X('boot', 60, 138, GB, t=3, b=2.5); X('boot', 66, 80, 'leather:566a72', t=3.5, b=2); wr('boot', 64, 106, 10, 8, d=0.45, l=0.5); [(X('boot', a, b, D(GB, 0.8), t=5, b=2), I(f'-66,{a+1} 66,{a+1}', 1.4, D(GB, 1.6)), I(f'-66,{b} 66,{b}', 1.4, D(GB, 0.35))) for a, b in ((60, 63.5), (64, 67), (80, 84), (86, 89))]; shoe_('leather:4c4c54'); aline(0, 2, 'black:1c1c20')

# ── Calliard, the night watchman ───────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather904', 'rogue'):   # blue-black hide laced, stitched and buckled before and behind; short sleeves, studded bracers, a tailed hood, scuffed boots laced up the front
    SK, LB, LH, NV, TR, ST = lit_(HIS[4]), 'leather:303e52', 'leather:404e62', 'cloth:2c3c54', 'leather:5c6878', 'leather:627082'
    cowl(NV, [('0,1.97,-0.22 0,2.04,-0.40 0,2.02,-0.54', [0.20, 0.12, 0.004])])
    with chest():
        X('torso', -4, 126, LB, t=3); waves(20, 120, 16, 19, 0.9); scr(-190, 6, 190, 120, LB, 120, 4, 8); P('~-20,-5! 20,-5! 0,20!', SK, t=3.4, b=1); Z2('~20,34 60,30 76,44 40,54', 1.35, 9); Z2('~140,30 180,30 180,56 144,54', 1.3, 9)
        P2('~19,-5! 32,-5! 22,12 4,30! 0,20!', LH, t=7, b=3); I2('~31,-4 22,12 4,29', 1.6, D(LH, 1.6)); I2('~20,-4 11,8 0,19', 1.4, D(LH, 1.5))
        P2('~40,-5! 96,-5! 96,20! 78,24 60,15 42,16! 34,8', LH, t=6, b=4); I2('~40,-4 34,8 42,15 60,14 78,23 95,19', 1.8, D(LH, 0.4)); I2('~44,-2 40,7 46,11 62,10 80,19 94,15', 1.2, D(LH, 1.6)); [O2(x, y, 2.6, 'steel:d0d4dc', set='black:0c0c10') for x, y in ((50, 8), (61, 9))]
        for q, d in (('~0,62 20,60 44,66 70,62 100,56', 0), ('~0,86 20,88 44,94 70,92 100,86', 24)): I2(q, 3.4, 'black:101218'); I2(' '.join(('~' if p[0] == '~' else '') + (lambda a, b: f'{a},{float(b)+2.6}')(*p.lstrip('~').split(',')) for p in q.split()), 1.5, TR); stitch(q, ST, 4.6, 1.2); stitch(neg(q), ST, 4.6, 1.2)
        I('0,30 0,126', 2.4, 'black:0c0c12'); [(x_(0, y, 6, 5, TR, 1.9), O2(7.5, y - 5, 1.3, 'steel:c0c4cc'), O2(7.5, y + 5, 1.3, 'steel:c0c4cc')) for y in (44, 55, 74, 100, 112)]
        def buck(x):
            P2(f'~{x-7},44! {x+7},44! {x+7},70! {x-7},70!', LH, t=7, b=3); I2(f'~{x-6},45 {x+6},45', 1.4, D(LH, 1.6)); O2(x, 51, 2.7, 'steel:d8dce4', set='black:0c0c10'); q = f'{x-9},63 {x+9},63 {x+13},83 {x-13},83'; I2(q, 5.6, 'black:0c0c10', closed=True); I2(q, 3.6, 'steel:a8acb4', closed=True); I2(q, 1.1, 'steel:f4f8ff', closed=True)
            P2(f'~{x-6},70! {x+6},70! {x+5},90! {x},96! {x-5},90!', LH, t=8, b=2.5); O2(x, 87, 2, 'steel:d8dce4', set='black:0c0c10'); I2(f'{x},64 {x},78', 1.8, 'steel:d0d4dc')
        buck(48); buck(158)
        P2('~200,-5! 176,-5! 184,10 200,26!', SK, t=3.4, b=1) if 0 else None; P2('~162,-5! 178,-5! 188,10 200,20! 200,30! 178,16', LH, t=7, b=3); I2('~178,-4 188,10 200,20', 1.5, D(LH, 1.6)); P2('~96,-5! 158,-5! 164,14 156,30 140,42 122,60! 112,40 100,24!', LH, t=6, b=4); I2('~158,-4 164,14 156,30 140,42 122,59', 2, D(LH, 0.4)); I2('~154,-2 160,14 152,28 137,39 122,54', 1.2, D(LH, 1.6)); S2('~120,10 134,24 128,44', 9, 0.4, 0.5)
        I('200,30 200,126', 2, 'black:0c0c12'); [O2(196.5, y, 3.4, 'steel:d0d4dc', set='black:0c0c10') for y in (63, 87)]
    with gown(flare=[(0, 0.010), (20, 0.016), (25, 0.004), (40, 0.012), (51, 0.014), (52, 0.0), (112, 0)]):
        bared(SK, y0=48, hairy=True); X('gown', -5, 51, LB, t=4, b=3); [S(q, 8, 0.45, 0.5) for q in ('~8,34 20,40 30,36', '~50,34 60,40 70,34', '~-50,34 -30,40 -10,34')]; P('~-76,-5! 76,-5! 76,23! 37,27 -10,22 -76,23!', LH, t=6, b=5); Z('~14,0 37,-5 60,0 58,14 18,14', 1.35, 6); scr(-60, 0, 66, 20, LH, 30, 4, 8); I('~-73,22 -10,21 37,26 73,22', 2.4, D(LH, 1.7)); I('~-73,24.6 -10,23.6 37,28.6 73,24.6', 2.4, 'black:0c0c10')
        P('~27,28! 47,28! 46,43! 28,43!', LH, t=5.5, b=2); I2('0,0 0,0', .1, LH) if 0 else None; x_(37, 35, 6, 5, ST, 2); [O(x, y, 1.5, 'steel:d0d4dc') for x in (30, 44) for y in (30, 40)]; X('gown', 42, 51, LH, t=6, b=3); I('-73,43 73,43', 1.6, D(LH, 1.6)); I('-73,50.4 73,50.4', 1.8, D(LH, 0.4)); [O(x, 46.5, 1.7, 'steel:c8ccd4') for x in (-60, -30, 20, 26, 48, 54)]
    with bracers(off=0.018, flare=[(62, 0.024), (80, 0.012), (100, 0.002), (112, 0.004)]):
        X('fore', 62, 111, LB, t=4, b=3); X('fore', 62, 71, LH, t=6, b=3); I('-73,63.4 73,63.4', 1.7, D(LH, 1.8)); I('-73,71 73,71', 1.8, 'black:0c0c10'); scr(-70, 72, 70, 108, LB, 40, 4, 8); [(I(f'{x},72 {x},106', 1.8, 'black:0c0c10'), stitch(f'{x+3},73 {x+3},105', ST, 4.4, 1.1)) for x in (4, -40)]
        P('~24,69! 37,65 50,69! 48,80 53,88! 48,96 46,108! 37,112 28,108! 26,96 21,88! 26,80', LH, t=8, b=4); I('~24,69 37,65 50,69 48,80 53,88 48,96 46,108 37,112 28,108 26,96 21,88 26,80', 1.5, D(LH, 1.6), closed=True); [(O(x, y, 3.2, 'steel:b8bcc4', set='black:0c0c10', t=10), O(x - .8, y - 1, 1.1, 'steel:ffffff', t=11)) for x, y in ((31, 74), (43, 74), (30, 88), (44, 88), (33, 102), (41, 102))]
    fingerless('leather:283242', end=137); 
    with gloves(off=0.018): X('hand', 100, 111, LB, t=3, b=2); [stitch(q, ST, 4.4, 1.1) for q in ('-73,104 73,104',)]; I('~14,110 37,106 60,110', 1.4, D(LB, 1.8))
    with belt():
        BT = 'leather:343c3e'; X('belt', 105, 139, BT, t=5, b=4); I('-200,106.6 200,106.6', 1.7, D(BT, 1.6)); I('-200,111 200,111', 1.4, D(BT, 0.45)); I('-200,133 200,133', 1.6, D(BT, 0.4)); X('belt', 134, 139, 'leather:363c36', t=4, b=1.5); scr(-190, 108, 190, 131, BT, 90, 5, 9, .05); S('~-200,126 -90,129 0,125 90,129 200,126', 7, 0.4, 0.4)
        [(x_(x, 121, 5.4, 4.2, ST, 2.0), O(x, 121, 2.2, 'steel:d0d4dc', set='black:0c0c10')) for x in range(-184, 200, 46)]
    TK = 'leather:263246'
    with hips(): hb(TK, seam_=False); waves(130, 172, 9, 6, 1.3); [(I2(f'~{x},128 {x+4},150 {x},178', 2, 'black:0c0c10'), stitch(f'~{x+3},128 {x+7},150 {x+3},178', ST, 5, 1.1), stitch(f'~{-x-3},128 {-x-7},150 {-x-3},178', ST, 5, 1.1)) for x in (50, 138)]
    with legs():
        lb(TK, 61, seam_=False, n=12); [(I(q, 2, 'black:0c0c10'), stitch(q2, ST, 5, 1.1)) for q, q2 in (('~10,-4 16,20 12,44', '~13,-4 19,20 15,44'), ('~48,-4 46,40', '~51,-4 49,40'))]
        P('~-70,46! -20,48 0,42 20,48 70,46! 70,90! -70,90!', 'cloth:46466a', t=3, b=2.5, **WV); I('~-70,46 -20,48 0,42 20,48 70,46', 2, D(TK, 0.4)); [S(q, 8, 0.45, 0.8) for q in ('~-24,52 0,46 24,52', '~-22,64 0,68 22,64')]; wr('leg', 62, 86, 7, 5); stitch('10,62 10,88', ST, 4.6, 1)
    with bb('leather:2c3e4a', 'leather:283848', 52, FALL, line=False):
        BO = 'leather:2c3e4a'; g = np.random.default_rng(2); X('boot', 51, 66, 'leather:384c58', t=6, b=3); I('-66,52.6 66,52.6', 1.8, 'leather:8c949c')
        for y in (65, 77): [I(f'{x:.1f},{y+g.uniform(-1,1):.1f} {x+g.uniform(-1,1):.1f},{y+g.uniform(3,7):.1f}', 1.3, 'leather:60747e' if i % 2 else 'leather:14181c') for i, x in enumerate(np.arange(-65, 66, 2.6))]
        wr('boot', 84, 106, 6, 6, d=0.5, l=0.6); P('~5,54! 27,54! 24,92! 8,92!', 'leather:24282e', t=6.5, b=2); [(x_(16, y, 6, 4.4, 'leather:a0a8b0', 2.1), O(9, y - 4, 1.4, 'steel:c8ccd4'), O(23, y - 4, 1.4, 'steel:c8ccd4')) for y in (61, 71, 81)]; aline(-10, 2, 'black:101216'); aline(2, 2.2, 'black:101216'); stitch('~-46,143 0,139 46,143', 'leather:98a0a8', 4.4, 1.1); [stitch(q, 'leather:98a0a8', 4.4, 1.1) for q in ('~-62,112 -46,118 -36,130', '~62,112 46,118 36,130')]

# ── Ebonlocke, the noble at the feast: the gentlemen's waistcoat (suits_zone_b.py) with neither sash nor eyeglass ─────────────────────────
gent('leather907', lit_(HIS[3]), 'cloth:3c3a48', 'cloth:2e2c38', 'steel:6c6878', 'cloth:30343e', 'steel:b8b4c4', 'cloth:343c4c', 'cloth:2a303e', 'cloth:48682c', 'cloth:383e44', sv='steel:b8acb8', lowsl='9c8058', shoe='leather:3c4044', glove='leather:644630')
SUITS['leather907'].pieces = [p for p in SUITS['leather907'].pieces if slot_(p) not in ('head', 'waist')]
with more('leather907'):
    with belt(off=0.020):
        NB = 'cloth:3a4252'; X('belt', 106, 127, NB, t=3, b=2, **WV); waves(108, 124, 6, 3); X('belt', 125, 130, 'steel:b8b0b8', t=5, b=2); I('-200,126 200,126', 1, 'steel:f0e8f0'); I('-200,130 200,130', 1.6, 'black:14161c'); [I2(f'{x},108 {x},124', 1.4, D(NB, 0.45)) for x in (16, 60, 120, 170)]

# ── Gradav, the Warlock: Dreadmist ─────────────────────────────────────────────────────────────────────────────────────────────────────
WL.dreadmist('cloth900', hd='cloth:50207c', fan='cloth:5c2c8c', tr='gold:b08850', mg='cloth:681c54', vi='cloth:4a3078', dk='cloth:301030', bn='bone:d4bcb0', tk='bone:ccb0a4', tan='bone:d0a468', inn='cloth:681248', sk='bone:b0a478', gk='gold:d8a04c', cuff='cloth:741c64', ft='cloth:640c44', mist=False)

# ── Wravien, the Mage: Netherwind ────────────────────────────────────────────────────────────────────────────────────────────────────
clone('cloth902', 'cloth203', less=('head',))

# ── Medivh ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
from shapely.geometry import Polygon as _Pg
from suits_set_paladin import HEA
def pts_(q): return [tuple(map(float, p.strip('~!').split(','))) for p in q.replace('!', '').split()]
def facets(q, m, s=13, seed=1, both=True):
    """Cut stones or folded silk: a panel broken into three-cornered faces, each with its own light and a fine bright edge."""
    A = _Pg(pts_(q)).buffer(0); x0, y0, x1, y1 = A.bounds; g = np.random.default_rng(seed); nx, ny = max(1, round((x1 - x0) / s)), max(1, round((y1 - y0) / s)); (P2 if both else P)(q, m, t=4, b=2)
    N = [[(x0 + (x1 - x0) * i / nx + (g.uniform(-.28, .28) * s if 0 < i < nx else 0), y0 + (y1 - y0) * j / ny + (g.uniform(-.28, .28) * s if 0 < j < ny else 0)) for i in range(nx + 1)] for j in range(ny + 1)]
    for j in range(ny):
        for i in range(nx):
            a, b, c, d = N[j][i], N[j][i + 1], N[j + 1][i + 1], N[j + 1][i]
            for t in (((a, b, c), (a, c, d)) if (i + j) % 2 else ((a, b, d), (b, c, d))):
                B = _Pg(t).buffer(0).intersection(A)
                if B.is_empty or B.geom_type != 'Polygon' or B.area < 5: continue
                o = list(B.exterior.coords)[:-1]; p = ' '.join(f'{x:.1f},{y:.1f}!' for x, y in o); k = g.choice([0.62, 0.82, 1.0, 1.15, 1.32]); (F2 if both else F)(p, D(m, k)); (I2 if both else I)(' '.join(f'{x:.1f},{y:.1f}' for x, y in o[:2]), 0.9, D(m, 1.8)) if k > 1 else None
def trim(q, w=4.2, m='steel:74727c', both=True, seed=1):
    """His borders: old grey metal, dark at the foot, bright along the top, nicked."""
    for x in ((q, neg(q)) if both else (q,)):
        I(x, w + 2.6, 'black:100e12'); T(x, w * .5, m); I(x, w * .3, D(m, 1.5)); L = np.array(pts_(x)); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(L, axis=0).T))]); g = np.random.default_rng(seed)
        for s in np.arange(9, d[-1], 13): s += g.uniform(-3, 3); u, v = np.interp(s, d, L[:, 0]), np.interp(s, d, L[:, 1]); I(f'{u-w*.4:.1f},{v-w*.3:.1f} {u+w*.3:.1f},{v+w*.5:.1f}', 0.9, D(m, 0.35))
def quill(x, y0, y1, w, m, lean=0.0, t=5):
    """A raven's feather, its tip down."""
    xm, x1, h = x + lean * .4, x + lean, y1 - y0; P(f'~{x-w*.5:.1f},{y0}! {x+w*.5:.1f},{y0}! {xm+w:.1f},{y0+h*.5:.1f} {x1+w*.6:.1f},{y0+h*.82:.1f} {x1:.1f},{y1}! {x1-w*.7:.1f},{y0+h*.8:.1f} {xm-w:.1f},{y0+h*.5:.1f}', m, t=t, b=2.2)
    I(f'~{x:.1f},{y0} {xm:.1f},{y0+h*.5:.1f} {x1:.1f},{y1-1}', [1.5, 1.3, .5], D(m, 1.75)); I(f'~{x-w*.5:.1f},{y0+2} {xm-w*.95:.1f},{y0+h*.5:.1f} {x1-w*.6:.1f},{y0+h*.82:.1f} {x1:.1f},{y1}', 1.3, D(m, 0.35)); [I(f'{xm+s*w*.12:.1f},{y0+h*k:.1f} {xm+s*w*.75:.1f},{y0+h*(k+.09):.1f}', .8, D(m, c)) for k in (.25, .4, .55, .7) for s, c in ((1, 1.45), (-1, .6))]
RAV = ('cloth:3a3446', 'cloth:26232c', 'cloth:443c56', 'cloth:2e2a38')
def boxed(c, w, h, d, yaw, paint, **k):
    """A box in the air: on its painting x -50 to -25 one side, -25 to 0 the face, 0 to 25 the other side, then its back; y 27 to 53 its walls."""
    a = math.radians(yaw); R = []
    for y, f in ((h, 0.02), (h, 1), (-h, 1), (-h, 0.02)): R.append(' '.join(f'{c[0]+(x*f*math.cos(a)+z*f*math.sin(a)):.3f},{c[1]+y:.3f},{c[2]+(z*f*math.cos(a)-x*f*math.sin(a)):.3f}' for x, z in ((-w, -d), (-w, d), (w, d), (w, -d), (-w, -d))))
    with form(*R, hard=True, both=False, thick=0.008, rise=0.2, step=(25, 9), **k): paint()
with suit('cloth896', 'mage'):   # Medivh: a black hood in a great winged collar, carved steel over raven's feathers, a red robe under a black stole, red silk in facets behind, a torn red cape; the book and the pouch at his belt
    BK, RD, SI, TG = 'cloth:23252e', 'cloth:901818', 'cloth:841616', 'steel:74727c'
    cowl('cloth:25262e', [], bulge=lambda x, y: COWL(x, y) + 0.075 * np.exp(-(x / 34) ** 2 - ((y - 70) / 26) ** 2) + 0.045 * np.exp(-((y - 6) / 34) ** 2))
    with helm(off=0.045, bulge=lambda x, y: 0.075 * np.exp(-(x / 34) ** 2 - ((y - 70) / 26) ** 2)): P2('~0,72! 46,79 78,104 94,150 88,200 62,238! 56,234! 80,198 86,150 71,109 42,87 0,80!', 'leather:6c5c54', t=4, b=2.5); [I2(q, w, m) for q, w, m in (('~0,76 44,83 74,107 89,150 83,198 57,234', 3, 'leather:6c5c54'), ('~0,75 45,82 76,106 91,150 85,199 59,236', 1.1, 'leather:a08c80'))]; [S2(q, 9, 0.5, 0.9) for q in ('0,20 0,70',)]
    with helm(off=0.047, bulge=lambda x, y: 0.075 * np.exp(-(x / 34) ** 2 - ((y - 70) / 26) ** 2)): P('~-60,86! 0,66! 60,86! 74,112! 58,112 30,112 0,124! -30,112 -58,112 -74,112!', 'cloth:25262e', t=3, b=3); I('~-74,113 -58,112 -30,112 0,124 30,112 58,112 74,113', 4, 'leather:6c5c54'); I('~-58,111 -30,111 0,122.6 30,111 58,111', 1.2, 'leather:a08c80'); [S2(q, 6, .4, .5) for q in ('~8,76 22,92 28,108',)]
    # the collar: low before the throat, sharp points out beside the eyes, level behind the head
    def ringd(top):
        o = []
        for t in np.linspace(-1, 1, 25):
            a = math.radians(180 - 152 * t); u = abs(t)
            if top: r, z, up = np.interp(u, [0, .45, .68, .82, 1], [.41, .43, .50, .41, .30]), np.interp(u, [0, .45, .68, .82, 1], [.45, .45, .36, .43, .44]), np.interp(u, [0, .45, .66, .72, .82, 1], [1.55, 1.56, 1.68, 1.65, 1.36, 1.14])
            else: r, z, up = np.interp(u, [0, .7, 1], [.34, .35, .17]), np.interp(u, [0, .7, 1], [.33, .33, .42]), np.interp(u, [0, .6, 1], [1.22, 1.20, 1.10])
            o.append((r * math.sin(a), up, z * math.cos(a)))
        return o
    A, B = ringd(True), ringd(False); rows = [' '.join(f'{a[0]+(b[0]-a[0])*k:.3f},{a[1]+(b[1]-a[1])*k:.3f},{a[2]+(b[2]-a[2])*k:.3f}' for a, b in zip(A, B)) for k in (0, .33, .67, 1)]
    with form(*rows, slot='chest', on='chest', both=False, thick=0.025, step=(5, 20)):
        P(FULL, 'leather:292a32', t=4, b=4); [S(f'~{x},14 {x*.98:.0f},40 {x*.95:.0f},76', 6, 0.4, 0.5) for x in (-40, -26, -12, 0, 12, 26, 40)]; scr(-48, 10, 48, 76, 'leather:292a32', 50, 3, 5); trim('-50,4 0,4 50,4', 6.5, both=False); I('-48,13 48,13', 1.6, 'leather:5c4c44'); trim('48.6,4 48.6,78', 2.6); I('-48,72 48,72', 2, 'black:141214')
    # the shoulders: black steel worked in scrolls, in two lapping plates with a broad worn rim; the feathers stream out under them
    def curls(y, s, m='steel:7c7884'):
        for f in (1, -1):
            for q in (((3, 0), (10, -7), (19, -5), (21, 3), (15, 7), (10, 3), (13, 0)), ((3, 5), (6, 11), (15, 13), (27, 9), (34, 1), (32, -7), (26, -8), (24, -2)), ((30, 12), (38, 6), (41, -4), (38, -10)), ((2, -9), (7, -13), (16, -13), (26, -14))): p = '~' + ' '.join(f'{f*a*s:.1f},{y+b*s:.1f}' for a, b in q); I(p, 4.6, 'black:0c0a0c'); I(p, 2.8, m); I(p, .9, D(m, 1.6))
        pl(f'~0,{y-6*s:.1f}! {4*s:.1f},{y} 0,{y+8*s:.1f}! {-4*s:.1f},{y}', m, D(m, 1.5), 7, 2, 1)
    def plate(y):
        P('~-50,-3! 50,-3! 50,78! 26,79 0,83! -26,79 -50,78!', 'steel:343036', t=5, b=5); scr(-44, 8, 44, 62, 'steel:343036', 40, 7, 5); curls(y, 1.0); P('~-51,62! -26,64 0,69! 26,64 51,62! 51,79! 26,80 0,84! -26,80 -51,79!', TG, t=9, b=4); I('~-50,63 -26,65 0,70 26,65 50,63', 1.6, D(TG, 1.6)); I('~-50,77 -26,78.5 0,82 26,78.5 50,77', 1.4, D(TG, .45)); [I(f'{x},{66+a} {x+1.5},{74+a}', 1.1, D(TG, .4)) for x, a in ((-41, 0), (-29, 1), (-13, 3), (12, 3), (24, 1), (38, 0))]; scr(-48, 66, 48, 77, TG, 30, 4, 4); trim('47.6,0 47.6,64', 4.5); trim('-46,1.5 46,1.5', 5, both=False)
    def fan(n, lo, hi, w, seed):
        g = np.random.default_rng(seed)
        for i in range(n): x = -46 + 92 * i / (n - 1); quill(x * .97, -2, g.uniform(lo, hi), w, RAV[(i * 3 + seed) % 4], x * .10, 4 + i % 2)
    sf = lambda *a, **k: form(*WL.tilt(a, 11, 5), **k)
    with sf(ar(.40, 1.22, 1.02, .24), ar(.54, 1.13, .90, .29, .03), ar(.66, 1.00, .79, .30, .04), ar(.77, .84, .69, .28, .05), thick=.018, step=(14, 20)): fan(11, 62, 82, 6.2, 1)
    with sf(ar(.40, 1.26, 1.06, .25), ar(.56, 1.18, .97, .30, .03), ar(.69, 1.07, .88, .30, .04), ar(.80, .95, .80, .27, .05), thick=.018, step=(14, 20)): fan(10, 60, 80, 6.6, 2)
    with sf(ar(.27, 1.37, 1.14, .23), ar(.42, 1.32, 1.08, .275), ar(.56, 1.23, 1.02, .285), ar(.665, 1.115, .98, .265), thick=.035, step=(13, 14), rise=.7): plate(36)
    with sf(ar(.17, 1.44, 1.20, .19), ar(.29, 1.43, 1.16, .225), ar(.40, 1.375, 1.13, .24), ar(.485, 1.30, 1.10, .235), thick=.04, step=(13, 14), rise=.7): plate(34)
    with chest():
        X('torso', -4, 126, BK, t=3); waves(10, 120, 16, 5, .9)
        P2('~42,-5! 86,-5! 84,14 64,48! 52,26', RD, t=5, b=3); S2('~56,2 62,20 64,40', 8, .45, .4); trim('~84,-4 84,14 64,48 52,26 43,-4', 3.6)
        facets('36,66 50,60 56,64 92,56 88,100 30,100', SI, 14, 4); trim('36,66 50,60 56,64 92,56 88,102', 3.6)
        P('~-30,-5! 30,-5! 26,30 14,76 0,122! -14,76 -26,30', RD, t=5, b=3, to='cloth:841414', way='v'); [S(q, 8, .5, .4) for q in ('~-14,34 -6,70 -1,100', '~14,34 6,70 1,100', '0,34 0,96')]; Z('~-16,30 16,30 10,60 -10,60', 1.25, 7)
        P2('~28,-5! 50,-5! 46,34 30,84 17,126! 0,126! 0,112! 14,76 26,30', 'leather:2a2930', t=8, b=4); trim('~49,-4 45,34 29,84 16,126', 4); trim('~27,-4 25,30 13,76 0,113', 4); S2('~38,0 35,36 20,84 9,116', 7, .45, .6); scr(20, 0, 44, 60, 'leather:2a2930', 16, 5, 7); scr(-44, 0, -20, 60, 'leather:2a2930', 16, 6, 7)
        P('0,6! 18,24! 0,54! -18,24!', TG, t=12, b=3); I('0,9 15,24 0,50 -15,24', 1.2, D(TG, 1.6), closed=True); P('0,12! 12,24! 0,44! -12,24!', 'gem:d81c1c', t=14, b=2); [F(q, m) for q, m in (('0,13 11,24 0,24', 'glow:f84038'), ('0,13 -11,24 0,24', 'gem:ff5c50'), ('0,24 11,24 0,43', 'gem:a01010'), ('0,24 -11,24 0,43', 'gem:e02420'))]; I('0,13 0,43', .9, 'gem:ff9080'); I('-11,24 11,24', .9, 'gem:ff9080')
        P2('~200,-5! 120,-5! 130,40 126,126! 200,126!', RD, t=4, b=3)
    with form(*[' '.join(f'{x*w:.3f},{y-.03*abs(x):.3f},{z+.06*x*x+.014*math.cos(x*10)*(t>0):.3f}' for x in np.linspace(-1, 1, 9)) for t, w, y, z in ((0, .20, 1.24, -.34), (.33, .25, .93, -.42), (.66, .285, .62, -.50), (1, .31, .28, -.58))], slot='chest', on='chest', both=False, thick=.018, rise=.3, step=(12, 16)):
        CR = 'cloth:981818'; P('~-50,-1! 50,-1! 50,70! 45,66! 41,78! 35,69! 29,79! 24,72! 15,82! 9,75! 0,80! -8,73! -14,81! -22,70! -27,80! -34,71! -40,77! -45,67! -50,72!', CR, t=4, b=2, to='cloth:701014', way='v', **WV); [S(f'~{x*.7:.0f},3 {x+d},36 {x*1.04:.0f},72', [3, 9, 6], .5, .55, 1.6) for x, d in ((-43, 1), (-33, -1), (-22, 2), (-11, -1), (0, 1), (11, -1), (22, 2), (33, 0), (43, -1))]; [I(f'~{x*.8:.0f},8 {x},40 {x*1.02:.0f},66', 1.6, 'cloth:5c1c4c') for x in (-28, -6, 17, 38)]; I('-50,1 50,1', 3, 'cloth:4c0c0c')
    with gown(flare=[(0, .004), (54, .010), (113, .0)]):
        X('gown', -5, 113, BK, t=2.5); wr('gown', 34, 60, 9, 5, d=.5, l=.8)
        for x in range(-66, 74, 11): P(f'~{x-5.4},18! {x+5.4},18! {x+5},36 {x},{46+(x%3)*2}! {x-5},36', 'cloth:26242a', t=6, b=2); I(f'~{x-4.8},20 {x-4.4},35 {x},{44+(x%3)*2} {x+4.4},35 {x+4.8},20', 3, 'black:0c0a0e'); I(f'~{x-4.6},20 {x-4.2},35 {x},{44+(x%3)*2} {x+4.2},35 {x+4.6},20', 1.6, 'steel:8c8a96')
    SVR = 'steel:6e6c86'
    with bracers(off=.030, flare=[(58, .040), (76, .022), (98, .010), (108, .012), (113, .006)]):
        LE = 'leather:35333a'; X('fore', 58, 112, LE, t=4, b=3); g = np.random.default_rng(8)
        for i in range(26): x, y = g.uniform(0, 72), g.uniform(68, 98); a, b = g.uniform(-9, 9), g.uniform(3, 9); I(f'{x:.0f},{y:.0f} {x+a*.5:.0f},{y+b*.4:.0f} {x+a:.0f},{y+b:.0f}', 1.6, 'black:0c0b0e'); I(f'{x+1:.0f},{y+.6:.0f} {x+a*.5+1:.0f},{y+b*.4+.6:.0f}', .8, D(LE, 1.9))
        facets('-56,72 -44,68 -22,68 -6,74 -2,84 -8,94 -24,99 -44,98 -56,93', SI, 12, 7, both=False); I('~-6,73 1,84 -7,95 -24,100', 7, 'black:100e12'); T('~-5,72 2,84 -6,95 -24,100', 2.6, SVR); I('~-5,72 2,84 -6,95 -24,100', 1.2, D(SVR, 1.6))
        for y0, y1 in ((57, 68), (99, 112)): X('fore', y0, y1, SVR, t=7, b=3.5); I(f'-73,{y0+1.4} 73,{y0+1.4}', 1.5, D(SVR, 1.6)); I(f'-73,{y1-1} 73,{y1-1}', 1.8, D(SVR, .4)); [(O(x, (y0 + y1) / 2, 2.4, D(SVR, 1.35), set='black:1c1a28'), I(f'{x+5.6},{y0+2} {x+5.6},{y1-2}', 1.4, D(SVR, .4))) for x in np.arange(-68, 72, 11.2)]
    fingerless('leather:2a282e', end=140)
    with belt(off=.060):
        X('belt', 101, 141, 'black:1c1a1e', t=4, b=2)
        for i, x in enumerate(np.arange(-195, 200, 13)): P(f'~{x-4.6:.0f},110! {x+4.6:.0f},110! {x+3.6:.0f},121 {x+4.6:.0f},132! {x-4.6:.0f},132! {x-3.6:.0f},121', SI if i % 2 else 'leather:342e30', t=6, b=2.4); I(f'{x-2.6:.0f},112 {x-2:.0f},129', 1, D(SI, 1.9) if i % 2 else 'leather:6c6468')
        for a, b, f in ((101, 109, 1), (132, 140, -1)): X('belt', a, b, TG, t=7.5, b=3); I(f'-200,{a+1.4} 200,{a+1.4}', 1.5, D(TG, 1.6)); I(f'-200,{b-.8} 200,{b-.8}', 1.5, D(TG, .4)); y = b if f > 0 else a; [P(f'{x-3.4:.0f},{y}! {x+3.4:.0f},{y}! {x:.0f},{y+f*5}!' if f > 0 else f'{x:.0f},{y-5}! {x+3.4:.0f},{y}! {x-3.4:.0f},{y}!', TG, t=8, b=1.5) for x in np.arange(-188, 200, 13)]
        P('~-20,100! 20,100! 12,142! -12,142!', 'leather:2a2930', t=10, b=3); trim('19,100 11,142', 4); P('~-5,100! 5,100! 0,112!', RD, t=10.5, b=1.5); trim('6,100 0,113', 3)
    with robe(wide=.095, fold=.035):
        X('skirt', -4, 134, 'cloth:221f28', t=2); g = np.random.default_rng(4)
        for r, (y0, y1) in enumerate(((78, 125), (50, 104), (22, 80), (-4, 52))): [quill(x, y0 + g.uniform(-3, 3), y1 + g.uniform(-4, 6), 7, RAV[(i * 3 + r) % 4], x * .05, 3.4 + r * .5) for i, x in enumerate(np.arange(-90 + (r % 2) * 6.5, 92, 13))]
        for s in (1, -1): [quill(s * x, 88 + g.uniform(-3, 3), 124 + g.uniform(-4, 5), 7, RAV[i % 4], 3, 4) for i, x in enumerate(np.arange(98, 200, 13))]
        X('skirt', 123, 134, 'black:17151a', t=6, b=2); trim('-200,128 -60,128 0,130 60,128 200,128', 6.5, both=False)
        P('~-46,-4! 46,-4! 37,40 0,104! -37,40', 'leather:2c2729', t=7, b=3); trim('~46,-2 37,40 0,103', 3.6); P('~-36,-4! 36,-4! 28,34 0,84! -28,34', RD, t=8.5, b=3, to='cloth:801414', way='v'); trim('~36,-4 28,34 0,84', 3.2); [S(q, 6, .45, .4) for q in ('~-10,4 -5,34 -1,58', '~10,4 5,34 1,58')]
        ED = '30,-4 35,22 47,54 62,82 76,106'; IN = '47,-4 53,22 65,50 77,76 90,104'
        P2(f'{ED}! 200,106! 200,-4!', 'black:1e191c', t=9, b=3); [(P2(q, 'cloth:b42c1c', t=10.5, b=2), I2(q, .9, 'cloth:e86048')) for q in ('~34,2! 45,4 50,13! 42,10', '~41,18! 51,22 56,32! 47,27', '~45,36! 57,38 63,48! 54,45', '~56,52! 67,56 71,66! 62,62', '~64,68! 76,70 82,82! 71,79', '~74,86! 84,88 89,99! 80,97')]
        q = ' '.join(IN.split()) + ' 199,104 199,-4'; facets(q, SI, 15, 9); [Z2(f'~{x},0 {x+14},0 {x+20},100 {x+4},100', .8, 6) for x in (70, 112, 154)]; trim(IN, 4.2); trim(ED, 5.4); trim('74,105 200,105', 6)
        P2('15,-3 17,-3 17,16 14,16', BK, t=1, b=1) if 0 else None; P('~-11,-4! 11,-4! 0,20!', 'leather:2a2930', t=13, b=3); trim('11,-4 0,20', 4)
    def pouch():
        LP = 'leather:3a3634'; P('-50,-3 50,-3 50,83 -50,83', LP, t=4, b=2); [S(f'-50,{y} 50,{y}', 5, .5, .6) for y in (31, 49)]; [P(f'~{a},24! {a+24},24! {a+22},37 {a+12},42! {a+2},37', D(LP, 1.25), t=7, b=2) for a in (-24.5, 25.5)]; I('~-24,26 -22,37 -12.5,42 -3,37 -1,26', 1.2, 'leather:8c8480'); O(-12.5, 37, 1.8, 'steel:b8b4b4', set='black:0c0a0a'); [I(f'{x},41 {x},52', .8, 'black:12100f') for x in (-21, -16, -9, -4)]; [(I(f'{x},{y} {x+3},{y+2}', 1.1, 'leather:a09890')) for x in (5, 12, 19) for y in (33, 38, 43, 48)]
    def book():
        NV, GO = 'leather:2c3448', 'gold:c49a3c'; P('-50,-3 50,-3 50,83 -50,83', 'cloth:c0b48c', t=3, b=1); [I(f'-50,{y} 50,{y}', .8, 'cloth:7c7050') for y in np.arange(28, 53, 2.4)]; P('-25,24 0,24 0,56 -25,56', NV, t=5, b=1.5); P('25,24 50,24 50,56 25,56', NV, t=5, b=1.5); [P(f'{x},24 {x+3.4},24 {x+3.4},56 {x},56', NV, t=5, b=1) for x in (-50, 0, 21.6)]
        I('-23,28 -2,28 -2,52 -23,52', 1.0, GO, closed=True); I('~-12.5,42 -7,47 -12.5,51 -18,47', .9, GO, closed=True); I('-19,43 -6,43 -12.5,51.5', .8, GO, closed=True); [O(-12.5 + a, 35 + b, r, m) for a, b, r, m in ((0, 0, 4.6, 'cloth:6c0c0c'), (-2, -1.5, 2, SI), (2, -1.2, 2, SI), (0, 2, 2.2, SI), (0, 0, 1.3, 'gem:e04030'))]; P('-5,24 -2.4,24 -2.4,40 -3.7,37 -5,40', GO, t=7, b=1)
    boxed((.40, .555, .20), .085, .100, .05, 62, pouch, slot='waist', on='hips'); boxed((-.43, .50, .20), .115, .145, .038, -66, book, slot='waist', on='hips')
    with bb('leather:2a282c', 'leather:242226', 78, [(78, .004), (100, 0), (150, 0)]): pass

# ── Kamsis ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
HD = dict(slot='head', on='head', both=False)
with suit('cloth901', 'mage'):   # a white witch's hat banded in copper and wine; a halter of worked gold edged in ivory, a gold skirt slit to the hip
    SK, GO, IV, HT = lit_(HERS_[1]), 'cloth:dc9c10', 'cloth:fff0b8', 'cloth:c4c4cc'; GD2 = 'cloth:9c5010'
    with form(hatrow(1.835, .37, .40, -.01), hatrow(1.830, .52, .55, -.01, .01, .01), hatrow(1.790, .72, .74, -.01, .02, .03, .01), hatrow(1.735, .90, .92, -.02, .04, .05, .02), **HD, thick=.022, step=(7, 10)):
        P(FULL, 'cloth:dcdce0', t=4, b=3); [S(f'~{x},4 {x+1},36 {x},76', 6, .35, .5) for x in range(-46, 50, 9)]; Z('~-50,20 50,20 50,56 -50,56', .82, 8); I('-50,76 50,76', 7, 'cloth:f0f0f2'); I('-50,71 50,71', 1.3, 'cloth:8c8c96')
    with form(hatrow(1.800, .405, .44, -.01), hatrow(1.960, .385, .42, -.02), hatrow(2.150, .265, .285, -.03), hatrow(2.340, .165, .175, -.04), hatrow(2.500, .085, .095, -.07), ' '.join(f'{.05+.004*math.sin(q):.3f},2.700,{-.15+.004*math.cos(q):.3f}' for q in np.radians(np.linspace(-180, 180, 25))), **HD, thick=.02, step=(7, 9)):
        P(FULL, HT, t=4, b=2); [S(f'~{x},{20+i%3*8} {x+5},{42+i%2*8} {x+(i%3-1)*4},74', 8, .4, .6) for i, x in enumerate(range(-46, 50, 11))]; [S(q, 9, .4, .5) for q in ('~-30,44 0,52 28,44', '~-46,58 -20,62 10,58')]; Z('~14,20 34,20 30,70 14,70', 1.25, 9)
        P('-51,2 51,2 51,17 -51,17', 'cloth:a0481c', t=7, b=3); [I(f'-50,{y} 50,{y}', 2.4, 'gold:d8a45c') for y in (3, 16)]; I('-50,9.5 50,9.5', 1.6, 'cloth:5c1828'); I('-50,19.4 50,19.4', 1.6, 'cloth:6c6c78')
    def leaf3(x, y, h, w, a, m=IV, f=1):
        """An ivory leaf from x,y, h long, leaning a degrees."""
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); g = lambda u, v: f'{x+u*c+v*s:.1f},{y-v*c+u*s:.1f}'; P('~' + ' '.join((g(0, 0) + '!', g(w, h * .4), g(0, h) + '!', g(-w, h * .4))), m, t=7, b=2); I(' '.join((g(0, 1), g(0, h * .85))), .9, D(m, .82)); I('~' + ' '.join((g(w * .2, 1), g(w * .95, h * .42), g(0, h))), .9, D(m, .55))
    def spread(x, y, k=1.0, n=7): [leaf3(x, y, (20 - abs(a) * .10) * k, 3.4 * k, a) for a in sorted(np.linspace(-78, 78, n), key=lambda v: -abs(v))]
    with chest(bulge=bust(.055)):
        X('torso', -4, 126, SK, t=1, b=1); [S(q, 7, .3, .14) for q in ('0,66 0,118', '~34,72 40,96 34,118', '~-34,72 -40,96 -34,118', '200,34 200,122', '~160,66 166,90 158,116', '~-160,66 -166,90 -158,116')]; O(0, 107, 1.8, D(SK, .6)); Z2('~150,8 188,14 184,48 150,44', 1.08, 10)
        CP = '~2,46! 9,34 18,18 22,-5! 42,-5! 48,12 62,24 72,40! 76,58! 58,66 34,68 12,62 2,54!'; P2(CP, GO, t=7, b=6, to='cloth:a85c10', way='v', span=(.35, 1)); Z2('~26,24 48,28 44,46 24,44', 1.25, 6); Z2('~12,54 66,56 64,68 16,66', .7, 4)
        (I2('~2,46 9,34 18,18 22,-4', 4, D(IV, .4)), I2('~2,46 9,34 18,18 22,-4', 2.4, IV)); [(I2(q, 4.6, D(IV, .4)), I2(q, 2.8, IV)) for q in ('~42,-4 48,12 62,24 72,40 76,58', '~2,54 12,62 34,68 58,66 76,58')]
        [(I2(q, 4, 'cloth:6c3408'), I2(q, 2.2, 'gold:f0d08c')) for q in ('~14,58 8,48 14,38 22,42 20,50 15,48', '~30,60 26,48 34,36 42,28', '~42,62 38,50 46,40', '~56,60 50,52 56,44')]; [P2(q, 'gold:f0d894', t=9, b=2) for q in ('~40,30! 48,30 52,40! 45,42', '~46,40! 56,40 60,50! 52,52', '~54,50! 64,50 68,60! 60,60', '~30,38! 38,40 38,50! 31,48')]
        P2('~76,50! 200,56! 200,64! 76,59!', IV, t=6, b=2.5); I2('~76,58 140,63 200,63', 1.3, D(IV, .5)); P2('~200,-5! 148,-5! 156,10 174,24 200,31!', GO, t=7, b=4, to='cloth:c07c10', way='v'); (I2('~148,-4 156,10 174,24 200,31', 5, D(IV, .4)), I2('~148,-4 156,10 174,24 200,31', 3, IV)); S2('~166,2 180,14 200,18', 6, .4, .4)
        P('-2.4,68 2.4,68 2,104 -2,104', IV, t=7, b=2); I('1.8,70 1.6,102', 1, D(IV, .5)); [leaf3(0, 66, h, 3.4, a) for a, h in ((-140, 13), (140, 13), (-95, 11), (95, 11), (0, 9))]; pl('0,60 5,66 0,73 -5,66', IV, D(IV, .5), 9, 2, 1); spread(0, 125, 1.5, 9)
    with gown(flare=[(0, .002), (112, -.002)], off=.012): bared(SK, her=True)
    with belt(off=.062):
        P2('~0,130! 40,124 76,112! 118,112! 160,120 200,121! 200,127! 160,126 116,119! 78,119! 42,131 0,137!', IV, t=6, b=2.5); I2('~2,136 42,130 78,118 116,118 160,125 200,126', 1.2, D(IV, .5)); [leaf3(s * 84 + d, 113 + abs(d) * .4, h, 3.6, 180 + s * a) for s in (1, -1) for d, h, a in ((-10, 20, 20), (0, 24, 0), (10, 20, -20))]; [leaf3(x, 128, h, 3.8, x * 1.5) for x, h in ((-30, 16), (30, 16), (-20, 21), (20, 21), (-10, 25), (10, 25), (0, 28))]
    with robe(wide=.070, fold=.035):
        X('skirt', -4, 134, GO, t=2, to='cloth:c88410', way='v'); hang((-184, -160, -136, -60, -40, -20, 0, 20, 40, 60, 136, 160, 184), 4, 120, 9, .3, .35, 1.2); [S(q, 16, .28, .22) for q in ('~-60,24 -10,62 30,110', '~56,10 34,60 -20,112', '~140,24 172,50 200,54', '~-140,24 -172,50 -200,54', '~130,66 168,96 200,102', '~-130,66 -168,96 -200,102')]
        P2('~72,-5! 124,-5! 128,18 120,44 104,72! 88,52 72,24', SK, t=3, b=2); S2('~88,4 90,30 100,56', 9, .3, .12); Z2('~96,2 116,2 112,34 98,34', 1.08, 6); (I2('~72,-4 72,24 88,52 104,72 120,44 128,18 124,-4', 4, 'cloth:8c5008'), I2('~71,-4 71,25 87,53 104,74 121,45 129,18 125,-4', 1.5, 'cloth:f0c050')); S2('~104,76 106,110', 6, .5, .4)
        X('skirt', 122, 134, IV, t=6, b=4); I('-200,122 200,122', 1.8, 'cloth:8c5008'); I('-200,124.5 200,124.5', 1.3, 'bone:ffffff'); [S(f'~{x},128 {x+14},130 {x+28},127', 5, .3, .3) for x in range(-196, 190, 30)]
    palms(SK); SO = 'leather:4c3424'
    with boots(flare=[(78, 0), (150, 0)]): X('boot', 80, 157, SK, t=1, b=1); P('~-66,118! -20,136 0,140 20,136 66,118! 66,157! -66,157!', SO, t=3, b=2); X('boot', 150, 157, 'leather:2c1c14', t=5, b=1.5); aband(-8, 8, SO); [aline(d, 1.6, 'cloth:c07820') for d in (-7, 7)]; P('~-40,146! 0,142 40,146! 40,153! 0,150 -40,153!', SO, t=4.5, b=2); I('~-40,146 0,142 40,146', 1.4, 'cloth:c07820')

# ── Bennett, sergeant of the guard ─────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('plate906', 'knight'):   # bright plate piped in old gold over a coat of fur, a guard stood up by each side of the neck and four lames under it, a carved rust belt
    ST, SL, SD, GO, CM = 'steel:848e96', 'steel:929ca4', 'steel:5c646e', 'gold:8c6828', 'bone:bcae8c'; e2 = lambda q, w=3.4, m=GO: (edge(q, w, m), edge(neg(q), w, m)); FU = 'leather:84704e'
    def lamed(m=ST): P('~-50,-2! 50,-2! 50,80! 25,77 0,83! -25,77 -50,80!', m, t=5, b=5); P('~-51,64! -25,61 0,67! 25,61 51,64! 51,80! 25,77 0,83! -25,77 -51,80!', D(m, .92), t=8, b=3); I('~-50,63 -25,60 0,66 25,60 50,63', 2.6, 'leather:4c3428'); I('~-50,66 -25,63 0,69 25,63 50,66', 2.2, CM); I('~-50,78 -25,75 0,81 25,75 50,78', 2, CM); [O(x, 71 + (0 if abs(x) > 12 else 3) - abs(x) * .03, 2, 'bone:f0e8d0', set='leather:3c2c24') for x in (-38, -14, 14, 38)]; S('~-46,34 0,28 46,34', 9, .35, .5); scr(-46, 6, 46, 58, m, 34, 3, 7); Z('~-14,4 14,4 12,56 -12,56', 1.2, 8)
    for i, (o, u, o2, u2, d) in enumerate(((.47, 1.15, .60, 1.00, .25), (.45, 1.215, .625, 1.055, .265), (.42, 1.28, .63, 1.115, .275))):
        with form(*WL.tilt((ar(o, u, u - .20, d - .02), ar((o + o2) / 2, (u + u2) / 2 + .03, u - .24, d), ar(o2, u2, u2 - .12, d - .01)), 8, 4), thick=.03, step=(12, 13), rise=.7): lamed(D(ST, .9 if i % 2 else .98))
    with form(*WL.tilt((ar(.17, 1.41, 1.19, .21), ar(.32, 1.41, 1.16, .26), ar(.46, 1.33, 1.13, .28), ar(.575, 1.20, 1.09, .265)), 8, 4), thick=.04, step=(12, 12), rise=.8):
        lamed(ST); e2('~46,0 45,34 47,62', 3, CM); [(I2(q, 3, 'steel:4c5058'), I2(q, 1.2, 'steel:f0f4f8')) for q in ('~0,22 12,30 24,30', '~2,30 10,36 18,37')]
    with form(*[' '.join(f'{.175+o:.3f},{1.22+(u-1.22)*k:.3f},{z:.3f}' for z, u, o in ((.20, 1.44, .02), (.12, 1.52, .0), (.0, 1.60, -.01), (-.14, 1.70, .0), (-.29, 1.70, .02))) for k in (1, .67, .33, 0)], thick=.045, step=(12, 14), hard=False, rise=.7): P(FULL, SL, t=5, b=5); P('-51,-2 51,-2 51,17 -51,17', D(ST, .95), t=8, b=3); I('-50,17 50,17', 2.4, 'leather:4c3428'); I('-50,1 50,1', 3.4, CM); I('-50,14 50,14', 2, CM); P2('40,0 51,0 51,80 40,80', D(ST, .95), t=8, b=3); I2('40,17 40,80', 2, CM); scr(-38, 20, 38, 76, SL, 30, 5, 7)
    nk(FU, None, lean=.04, pat=('fur', 7))
    with chest():
        X('torso', -4, 126, FU, t=3, to='leather:5c4a34', way='v', span=(.62, .95), pat=('fur', 7)); zig(6, 6, D(FU, 1.15), 30, -200, 200, 10, 3, t=4, b=2, pat=('fur', 5))
        g = np.random.default_rng(6); [I(f'{x:.0f},{y:.0f} {x+g.uniform(-1.4,1.4):.1f},{y+g.uniform(5,9):.0f}', [.4, 1.2, .3], D(FU, g.choice([.55, 1.5]))) for x, y in zip(g.uniform(-198, 198, 260), g.uniform(74, 118, 260))]
        FR = '~0,24! 12,16 26,-5! 92,-5! 94,66! 74,72 58,80! 40,80 22,86 0,97!'; P2(FR, ST, t=7, b=7, dome=False); Z2('~30,22 66,20 72,44 40,54', 1.18, 9); Z2('~20,66 60,62 80,60 60,76', .82, 7); scr(-90, 6, 90, 76, ST, 90, 4, 9)
        e2('~0,97 22,86 40,80 58,80 74,72 94,66', 4); e2('~0,24 12,16 26,-4', 3.4, CM); [I2(q, 2.4, 'steel:5c6068') for q in ('~0,32 16,22 32,-4',)]; e2('~34,2 24,18 12,36 14,48 22,62 20,72', 3.2); e2('~54,6 46,22 48,38 60,48 74,46', 3.2); [S2(q, 7, .35, .5) for q in ('~56,12 52,26 56,38', '~26,32 36,46 34,64')]
        pl('~0,40! 10,54 12,68 0,88! -12,68 -10,54', 'steel:50506a', GO, 10, 4, 3); Z('~-4,50 4,50 4,66 -4,66', 1.4, 3); I('0,26 0,40', 2.6, 'steel:5c6068')
        BK_ = '~200,16! 184,10 176,-5! 100,-5! 98,82! 124,96 156,88 180,72 200,64!'; P2(BK_, SL, t=7, b=7); e2('~98,82 124,96 156,88 180,72 200,64', 4); e2('~160,-4 150,30 152,60 162,82', 3); e2('~200,20 184,14 172,12', 3); [S2(q, 9, .35, .45) for q in ('~196,30 190,44 197,58', '~168,24 176,40 170,58', '~110,20 126,44 118,72')]; I('199.4,20 199.4,62', 1.6, D(ST, .5)); scr(104, 4, 196, 80, ST, 50, 7, 9); scr(-196, 4, -104, 80, ST, 50, 8, 9)
    with sleeves(off=.016): X('arm', -4, 60, ST, t=3); Z('~16,4 58,4 54,36 20,36', 1.22, 8); X('arm', 40, 46, GO, t=5, b=2.5); I('-73,41.2 73,41.2', 1.2, D(GO, 1.7)); X('arm', 47, 60, SD, t=4, b=3); [I(f'-73,{y} 73,{y}', w, m) for y, w, m in ((46.6, 1.8, 'leather:3c2c20'), (53, 2, 'black:24262c'), (54.6, 1.3, 'steel:e8ecf0'))]; scr(-70, 0, 70, 38, ST, 40, 3, 8)
    with bracers(off=.016): X('fore', 46, 70, SD, t=4, b=3); [(I(f'-73,{y} 73,{y}', 2, 'black:24262c'), I(f'-73,{y+1.7} 73,{y+1.7}', 1.3, 'steel:f0f4f8')) for y in (52, 59, 66)]
    with gl(SD, None, ST, 'black:24242c', [(58, .052), (66, .046), (92, .014), (100, .008), (108, .003), (170, 0)], y=58):
        X('hand', 58, 65, 'bone:c4b898', t=8, b=3); I('-73,59.2 73,59.2', 1.6, 'bone:f8f0d8'); I('-73,65.4 73,65.4', 2.2, 'leather:4c3428'); scr(-70, 68, 70, 96, ST, 40, 3, 8); I('~-73,72 -20,74 2,70 14,84 10,96', 3.4, 'leather:4c3428'); I('~-73,72 -20,74 2,70 14,84 10,96', 1.8, CM); I('~72,72 62,84 60,97', 3.4, 'leather:4c3428'); I('~72,72 62,84 60,97', 1.8, CM)
        q = '~37,70 46,76 47,85 37,93 27,85 28,76'; I(q, 6.4, 'leather:4c3428', closed=True); I(q, 3.8, CM, closed=True); I(q, 1.2, 'bone:fffcec', closed=True); [O(x, 82, 2.4, 'bone:fff8e0', set='leather:4c3428') for x in (-18, -50)]; X('hand', 97, 106, 'bone:c8c0a4', t=6, b=3); I('-73,106 73,106', 1.8, 'leather:4c3428')
        [P(f'~{x-9},{y}! {x+9},{y}! {x+8},{y+9} {x-8},{y+9}!', 'steel:747c86', t=5, b=2.5) for x in (2, 25, 48) for y in (116, 127, 138)]; [I(f'{x-7},{y+1} {x+6},{y+1}', 1.1, 'steel:f0f4f8') for x in (2, 25, 48) for y in (116, 127, 138)]
    with belt():
        RU = 'leather:8c3c14'; X('belt', 103, 138, RU, t=4, b=3); [(X('belt', a, a + 4, D(RU, .75), t=6, b=2), I(f'-200,{a+1} 200,{a+1}', 1.2, 'gold:d88c3c')) for a in (103, 134)]
        for i, x in enumerate(range(-182, 200, 26)):
            if abs(x) < 24: continue
            for f in (1, -1): q = '~' + ' '.join(f'{x+f*a},{120+b}' for a, b in ((0, 11), (6, 8), (10, 0), (7, -8), (2, -6), (4, 0), (7, -1))); I(q, 4.8, 'leather:3c1406'); I(q, 3, 'gold:c87428'); I(q, 1, 'gold:ffc878')
        P('-24,101 24,101 24,140 -24,140', 'steel:8c9290', t=9, b=4); I('-22,103 22,103 22,138 -22,138', 1.5, 'steel:5c5c58', closed=True); scr(-20, 104, 20, 136, 'steel:8c9290', 24, 4, 8); [(I2(q, 4, 'leather:4c3c1c'), I2(q, 2.2, 'gold:b09040')) for q in ('~2,116 10,116 16,110 13,106', '~3,117 6,124 3,132 0,133')]; O2(5, 120, 1.4, 'gold:e0c070')
    with hips():
        X('torso', 116, 178, ST, t=3); Z2('~30,130 70,128 66,164 40,168', 1.15, 9); scr(-190, 128, 190, 174, ST, 90, 6, 10); e2('~36,122 24,146 10,164 0,172', 3.4); e2('~150,122 166,146 184,164 200,170', 3.4); P('~-34,122! 34,122! 23,145 9,162 0,169! -9,162 -23,145', D(ST, .9), t=6, b=4); S('~-20,132 0,136 20,132', 7, .4, .5); [S2(q, 9, .4, .5) for q in ('~44,134 60,140 84,132', '~46,160 66,156 90,162')]; I2('98,126 100,176', 1.8, 'steel:5c6068'); [O2(x, y, 1.8, GO) for x, y in ((94, 140), (94, 160))]
    with legs():
        X('leg', -4, 88, ST, t=2.5); Z('~-18,2 16,2 16,36 -14,36', 1.2, 8); scr(-62, 0, 62, 86, ST, 60, 7, 9); [S(q, 8, .4, .5) for q in ('~-24,20 0,26 24,18', '~-20,70 0,74 22,70')]; [(X('leg', y, y + 6, GO, t=6, b=2.5), I(f'-66,{y+1.4} 66,{y+1.4}', 1.4, D(GO, 1.8)), I(f'-66,{y+6} 66,{y+6}', 1.8, 'leather:3c2c18')) for y in (36, 50)]; X('leg', 42.5, 49.5, SD, t=4, b=2); [I(f'{x},-4 {x},35', 1.6, 'steel:5c6068') for x in (34, -34)]; [O(x, y, 1.8, GO) for x in (40, 52) for y in (8, 28)]
    with bt('steel:5c6470', None, None, FALL, (52, 56), 'leather:4c4440', 'steel:565e68'):
        SB = 'steel:5c6470'; scr(-62, 54, 62, 108, SB, 60, 8, 9); wr('boot', 58, 104, 8, 8, d=.4, l=.6)
        for q in ('~-66,54 -20,54 0,58 20,54 66,54', '~-60,62 -34,72 -14,84 -8,94', '~60,62 40,70 28,82 24,94', '~-66,92 -40,98 -30,108', '~66,92 44,98 32,108', '~-40,132 0,137 40,132'): I(q, 6.2, 'leather:4c3428'); I(q, 3.8, CM); I(q, 1.2, 'bone:fffcec')
        q = '~8,64 15,68 15,75 8,80 1,75 1,68'; I(q, 5.4, 'leather:4c3428', closed=True); I(q, 3.2, CM, closed=True); [O(x, y, 2, 'bone:fff8e0', set='leather:4c3428') for x, y in ((40, 88), (-46, 84))]; toe(D(SB, .9), 140, 3)
