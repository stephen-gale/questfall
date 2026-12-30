# The named villains of the jungles, the ice trolls' city and Grizzly Hills (scripts/villains/people.txt), each after WoW's own model of them, seen from all sides: bare-chested trolls
# in straps, beads and teeth, the Drakkari's studded hide and bone, a Tauren in war paint, a wolf cultist in tattoos, an Orc captain in the Horde's tabard.
# Bare skin beside something worn: a worn chest has a shirt under it, so the skin is painted on the sheet, muscles and all, in the wearer's own colour. What goes with bare arms, legs or
# feet is drawn in the waist's or the wrists' slot, which have no clothes under them, and their line says `legs bare; feet bare; shoulders bare; hands bare`.
from contextlib import contextmanager
from setkit import *
from suits_set_warrior import scr, edge, dish, deadface, flat, fp, leaf, BL
from suits_set_paladin import tilt, around

# ── Skin ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
@contextmanager
def torso_skin(SK, y1=178, off=0.006, flare=((0, 0), (126, 0), (152, .022), (178, .030))):
    """A bare chest, belly and back."""
    with chest(off=off, form=0.45, rise=0.25, flare=list(flare) if y1 > 140 else None) as p:
        X('torso', -4, y1, SK, t=1, b=1); Z2('~4,-2 60,-4 100,10 96,30 60,30 20,40', 1.14, 9); Z2('~10,28 44,24 66,36 58,54 24,58', 1.14, 7)
        [S2(q, w, d, l) for q, w, d, l in (('~2,60 24,65 50,60 66,44', 7, .34, .3), ('~4,10 30,6 60,8', 6, .2, .25), ('~4,80 16,82 28,78', 5, .24, .25), ('~4,95 16,97 27,93', 5, .24, .25), ('~4,110 14,112 24,108', 5, .2, .2), ('~32,72 36,92 30,116', 6, .24, .2), ('~96,62 80,66 62,76', 4, .24, .2), ('~96,74 80,78 60,88', 4, .2, .2))]; S('0,30 0,114', 5, .3, .2)
        S('~200,8 199,60 200,118', 8, .4, .3); S('~-200,8 -199,60 -200,118', 8, .4, .3); [S2(q, w, d, l) for q, w, d, l in (('~190,26 164,20 140,34 146,56 174,68', 7, .32, .3), ('~186,78 160,84 132,72', 6, .28, .25), ('~184,96 170,104 160,116', 6, .24, .22), ('~118,18 122,46 116,70', 6, .25, .2))]; Z2('~188,30 160,26 146,40 164,56 188,58', 1.14, 7)
        yield p
def arm_skin(SK, off=0.006):
    """Bare arms, for whoever's shoulders are covered: shoulder to wrist."""
    with sleeves(off=off, rise=0.2): X('arm', -4, 60, SK, t=1, b=1); Z('~20,2 54,2 50,24 24,24', 1.14, 7); [S(q, 6, .28, .28) for q in ('~14,8 18,26 34,32', '~60,8 56,26 40,32', '~2,34 12,48 6,58', '~66,36 60,50 66,58')]
    with piece('chest', 'fore', off=off, rise=0.2): X('fore', 50, 116, SK, t=1, b=1); [S(q, 5, .24, .24) for q in ('~10,60 16,80 8,100', '~58,60 54,84 60,104')]
def mix(a, b, t):
    k, a_ = a.split(':'); b_ = b.split(':')[1]; return k + ':' + ''.join('%02x' % round(int(a_[i:i+2], 16) * (1 - t) + int(b_[i:i+2], 16) * t) for i in (0, 2, 4))
def fade(w, y0, y1, a, b):
    """Skin running from one colour into a darker, softly."""
    lum = lambda m: sum(int(m.split(':')[1][i:i+2], 16) * k for i, k in ((0, .3), (2, .55), (4, .15))); c, A = mix(a, b, .45), W[w] + 20; X(w, y0, y1, c, t=1, b=1); k = min(1, lum(b) / lum(c)) ** .2
    if k < .97: [Z(f'{-A},{y0+(y1-y0)*t:.0f} {A},{y0+(y1-y0)*t:.0f} {A},{y1+30} {-A},{y1+30}', k, 9) for t in (.25, .5, .75)]; Z(f'{-A},{y0-30} {A},{y0-30} {A},{y0+(y1-y0)*.22:.0f} {-A},{y0+(y1-y0)*.22:.0f}', 1 / k, 9)
def limbs(SK, DK=None, arm=True, fore=True, hand=True, leg=True, foot=True, nail='bone:54483c', fur=0, f0=56, fo=.018):
    """Bare arms and legs, muscled, running into darker hands and feet (DK) as a troll's do. In the wrists' and the waist's slots, first of what's there: the rest is laid over."""
    DK = DK or D(SK, .72); MD = mix(SK, DK, .45); g = np.random.default_rng(4)
    hair = lambda w, x0, x1, y0, y1, n: hairy([f'{x:.0f},{y:.0f} {x:.0f},{y+6:.0f}' for x, y in zip(g.uniform(x0, x1, n), g.uniform(y0, y1, n))], SK, 1.28, .8) if fur else None
    if arm:
        with piece('wrists', 'arm', off=.016, rise=.2): X('arm', -5, 60, SK, t=1, b=1); Z('~20,6 54,6 50,26 24,26', 1.15, 7); [S(q, 6, .3, .3) for q in ('~14,10 18,28 34,34', '~60,10 56,28 40,34', '~2,34 12,48 6,58', '~66,36 60,50 66,58')]; hair('arm', -70, 72, 8, 50, 60 * fur)
    if fore:
        with piece('wrists', 'fore', off=.006, rise=.3): fade('fore', 46, 116, SK, MD); [S(q, 5, .28, .26) for q in ('~10,58 18,80 8,106', '~62,56 56,82 62,106', '~-30,56 -40,80 -30,104')]; Z('~24,56 50,56 46,84 28,84', 1.12, 7); hair('fore', -70, 72, 50, 108, 60 * fur)
    if hand:
        with piece('wrists', 'hand', off=.017, rise=.3): fade('hand', 98, 173, MD, DK); [S(f'~{x},128 {x+(x-37)*.06:.1f},150 {x},172', 4, .6, .3) for x in (15, 37, 59)]; [Z(f'~{x-6},118 {x+6},118 {x+5},132 {x-5},132', 1.2, 4) for x in (5, 26, 48, 68)]; [S(f'~{x},104 {x+2},122', 4, .25, .25) for x in (18, 37, 56)]
    if leg:
        with piece('waist', 'leg', off=.008, rise=.3, flare=[(0, .012), (24, 0), (88, 0)]): X('leg', -4, 62, SK, t=1, b=1); Z('~-20,2 14,2 10,40 -14,40', 1.14, 8); [S(q, 6, .3, .3) for q in ('~22,2 26,30 14,48', '~-26,4 -22,30 -14,48', '~-58,6 -52,34 -58,56', '~48,8 44,34 52,54', '~-12,50 0,54 12,50', '~-14,60 0,62 14,60')]; hair('leg', -64, 64, 0, 56, 60 * fur)
    if foot:
        with piece('waist', 'boot', off=fo, rise=.3): fade('boot', f0, 157, MD, DK); [S(q, 5, .3, .3) for q in ('~-14,62 -10,80 -16,96', '~16,62 12,80 18,96', '~-14,106 -12,124', '~14,106 12,124')]; S('~0,126 0,156', 5, .7, .4)
class greave(piece):
    """A greave over a bare foot: painted 50 to 100 as if the shin were a tube, its foot then drawn up behind and beside the heel to lie level at the ankle."""
    def __init__(s, slot='waist', to=96, back=.52, y0=52, **k): super().__init__(slot, 'boot', **k); s.y0, s.back = y0, back
    def __exit__(s, *e):
        for q in s.arm.parts:
            for k in ('o', 'L', 'R') if q['kind'] != 'line' else ('L',):
                if k not in q or not len(q[k]) or not hasattr(q[k][0], '__len__'): continue
                A, sub = [tuple(p[:2]) for p in q[k]], []; ring_ = q['kind'] == 'plate'
                if ring_:
                    for a, b in zip(A, A[1:] + A[:1]): n = max(1, int(abs(b[0] - a[0]) // 7)); sub += [(a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n) for j in range(n)]
                elif q['kind'] == 'line' and len(A) == 2 and len(set(q.get('w', [0]))) == 1: n = max(1, int(abs(A[1][0] - A[0][0]) // 7)); sub = [tuple(np.array(A[0]) + (np.array(A[1]) - np.array(A[0])) * j / n) for j in range(n + 1)]
                else: sub = A
                q[k] = [(x, y if y < s.y0 else s.y0 + (y - s.y0) * (1 - (1 - s.back) * min(1, abs(x) / 60) ** .8)) for x, y in sub]
        return super().__exit__(*e)
# ── Fur, teeth, beads ────────────────────────────────────────────────────────────────────────────────────────────────────────────
def furband(w, y0, y1, m, d=6, n=26, seed=1, up=True, down=True, t=6):
    a = W[w] + 2; X(w, y0, y1, m, t=t, b=3, pat=('fur', 7))
    if down: zig(y1, d, D(m, .92), n, -a, a, 5, seed, t=t - .5, pat=('fur', 6))
    if up: zig(y0, -d, D(m, 1.05), n, -a, a, 5, seed + 1, t=t - .5, pat=('fur', 6))
def hairy(pts_, m, k=1.6, w=1.0):
    """Strands of hair: short lines, dark and light by turns."""
    for i, q in enumerate(pts_): I(q, w, D(m, k if i % 2 else 1 / k))
def tooth(x, y, h, m='bone:e8d8b0', w=4.2, dx=0, t=8): P(f'~{x-w},{y}! {x},{y-2.4} {x+w},{y}! {x+dx+w*.55:.1f},{y+h*.6:.1f} {x+dx*1.5:.1f},{y+h}! {x+dx-w*.75:.1f},{y+h*.55:.1f}', m, t=t, b=3, dome=True); I(f'{x-w*.9:.1f},{y+1} {x+w*.9:.1f},{y+1}', 1.4, 'black:3a2412')
def cord(q, m='leather:4a3020', w=2.4): I(q, w + 1.8, D(m, .35)); I(q, w, m); I(q, w * .3, D(m, 1.6))
def bead(x, y, c, r=3.4, ry=None): O(x, y, r, 'gem:' + c, set='black:241810', ry=ry or r * .85, t=6); F(G.circle(x - r * .3, y - r * .3, r * .28, n=6), 'glow:ffffff')
def armbeads(skinned=False):
    """Two cords round the upper arm: long teeth hung from them before, red, blue and green beads behind."""
    ctx = sleeves(off=.016) if skinned else piece('wrists', 'arm', off=.012)
    with ctx:
        if not skinned: X('arm', 18.5, 21.5, 'leather:5c4638', t=2.4, b=1); X('arm', 34.5, 37.5, 'leather:5c4638', t=2.4, b=1)
        cord('~-73,20 0,20 37,17 73,20', 'leather:6c5848', 3); cord('~-73,36 0,36 37,38 73,36', 'leather:6c5848', 3)
        for x, dx in ((14, -2), (30, 1), (46, 2)): tooth(x, 20, 21, 'bone:c8c0d8', 3.6, dx)
        for x, dx in ((6, -2), (24, 0), (52, 3)): tooth(x, 37, 21, 'bone:ecd89c', 3.8, dx)
        [bead(x, 20, c) for x, c in ((-66, 'c04038'), (-54, '3858b8'), (-42, 'd05850'), (-28, '3c8c8c'), (-14, 'c84840'), (62, 'c84038'), (70, '3868b0'))]; [bead(x, 36, c) for x, c in ((-68, '3c9c8c'), (-56, '8c5028'), (-43, '389484'), (-30, 'a86030'), (-16, '3c9c8c'), (66, '389484'))]
def leaves_(w, y, h, up, seed=1, step=7, t=4, cs=('leather:4c6c3c', 'leather:6c9458', 'leather:c0b888', 'leather:7c2c38', 'leather:386048')):
    g = np.random.default_rng(seed); s = -1 if up else 1
    for i, x in enumerate(np.arange(-W[w], W[w] + 1, step)): l, q = h * g.uniform(.65, 1.1), g.uniform(-4, 4); P(f'~{x-4.5:.1f},{y}! {x+4.5:.1f},{y}! {x+4+q:.1f},{y+s*l*.5:.1f} {x+q:.1f},{y+s*l:.1f}! {x-3.6+q:.1f},{y+s*l*.45:.1f}', cs[int(g.integers(0, len(cs)))], t=t + i % 2 * .6, b=2); I(f'{x:.1f},{y} {x+q*.9:.1f},{y+s*l*.8:.1f}', .8, 'leather:e0dcb0')
def rolled(w, y, h, m, n=3):
    """A thick gilt roll, wound."""
    X(w, y, y + h, m, t=9, b=h * .5); s = h / n; [(I(f'{-W[w]},{y+s*i} {W[w]},{y+s*i}', 1.3, D(m, .4)), I(f'{-W[w]},{y+s*i-s*.55} {W[w]},{y+s*i-s*.55}', 1.2, D(m, 1.6))) for i in range(1, n + 1)]
def giltcuffs(VI='leather:2c2038', GD='gold:b8923c'):
    with piece('wrists', 'fore', off=.022, flare=[(50, .012), (70, .010), (100, .006), (112, .004)]):
        leaves_('fore', 64, 9, True, 3); X('fore', 62, 104, VI, t=3, b=2); rolled('fore', 62, 13, GD); rolled('fore', 93, 9, GD, 2); leaves_('fore', 101, 9, False, 5)
        for x in range(-66, 70, 22): (O(x, 84, 5, D(GD, 1.05), ry=4.2, set='black:120c18', t=9), [O(x + a, 84 + b, 1.9, D(GD, 1.45), t=11) for a, b in ((-2.4, -1.5), (2.4, -1.5), (0, 2))]); O(x + 11, 84, 2.4, 'bone:e8e0c8', t=8)

# ── The jungle trolls ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather480', 'rogue'):   # Spearcrafter Otembe: a cord with green stones and teeth, purple bands on the arms, crimson on the shins, a loincloth of red fur
    SK, FU, PU, CR = 'flesh:8cb888', 'leather:9c3c68', 'leather:7c1470', 'leather:98142c'
    with torso_skin(SK):
        Z('~-28,-2 28,-2 24,40 0,60 -24,40', .62, 9); Z('~-40,80 40,80 34,120 -34,120', .82, 10); [O2(x, y, 3.4, D(SK, 1.12), t=1.2) for x, y in ((58, 28), (76, 50), (150, 30), (170, 62), (128, 58), (160, 92))]
        for s in (1, -1): cord(f'~{s*44},-6 {s*42},14 {s*38},30 {s*24},44 0,50', 'leather:7c3440', 4.4); O(s * 42, 14, 5.4, 'gem:58c848', set='leather:4c1c28', t=7); O(s * 38, 29, 4.4, 'gem:58c848', set='leather:4c1c28', t=6)
        [tooth(x, y, h, 'bone:f0c8d0', 5, x * .06) for x, y, h in ((-32, 36, 16), (-20, 44, 18), (-7, 48, 20), (7, 48, 20), (20, 44, 18), (32, 36, 16))]
    with piece('waist', 'torso', off=.022, form=.4, flare=[(126, 0), (152, .022), (178, .030)]):
        X('torso', 119, 128, FU, t=4, b=3, pat=('fur', 8)); zig(126, 9, D(FU, .95), 40, seed=4, h=6, t=4, pat=('fur', 8)); zig(120, -4, D(FU, 1.15), 44, seed=6, h=4, t=4, pat=('fur', 6))
        P('~-34,120! 34,120! 26,140 14,158! 9,154! 5,176! 0,166! -5,176! -9,154! -14,158! -26,140', FU, t=5, b=5, pat=('fur', 12)); P2('~202,120! 118,120! 122,136 134,150! 140,148! 148,166! 156,160! 166,177! 176,168! 188,178! 202,172!', FU, t=5, b=5, pat=('fur', 12))
        hairy([f'{x:.0f},{y:.0f} {x*.93:.0f},{y+16:.0f}' for x in range(-28, 29, 4) for y in (124 + abs(x) * .1, 142 - abs(x) * .3)], FU, 1.5); hairy([f'{s*x},{y} {s*(x+(200-x)*.08):.0f},{y+16}' for s in (1, -1) for x in range(124, 200, 5) for y in (124, 140) if x > 124 + (y - 124)], FU, 1.5)
    with form(' '.join(f'{x},.56,{-.29+abs(x)*.25:.3f}' for x in (-.16, -.08, 0, .08, .16)), ' '.join(f'{x},.44,{-.315+abs(x)*.25:.3f}' for x in (-.14, -.07, 0, .07, .14)), ' '.join(f'{x},.32,{-.32+abs(x)*.25:.3f}' for x in (-.10, -.05, 0, .05, .10)), slot='waist', on='hips', both=False, thick=.014):
        P('-50,0! 50,0! 46,34! 40,30! 36,54! 28,48! 20,70! 10,62! 0,80! -10,62! -20,70! -28,48! -36,54! -40,30! -46,34!', FU, t=4, b=4, pat=('fur', 12)); hairy([f'{x},{y} {x*.9:.0f},{y+20}' for x in range(-44, 45, 5) for y in (2, 24, 44) if abs(x) < 52 - y * .7], FU, 1.5)
    limbs(SK, 'flesh:5c9058')
    with piece('wrists', 'fore', off=.018, flare=[(50, .010), (80, .008), (110, .004)]):
        X('fore', 62, 98, PU, t=3, b=3); zig(97, 5, PU, 20, -75, 75, 5, 3, t=3); [(S(f'~-73,{y} -30,{y+2} 0,{y-1} 37,{y+2} 73,{y}', 6, .55, .45), I(f'~-73,{y-3} -30,{y-1} 0,{y-4} 37,{y-1} 73,{y-3}', 1.2, D(PU, 1.5))) for y in (70, 79, 88)]
    with greave(off=.030, flare=[(50, .014), (80, .008), (104, .002)]):
        X('boot', 59, 101, CR, t=3, b=3); zig(100, 5, D(CR, .8), 18, -67, 67, 5, 5, t=3); [P(f'-68,{y}! 0,{y+3}! 68,{y}! 68,{y+6}! 0,{y+9}! -68,{y+6}!', 'leather:641040', t=3.6, b=2) for y in (59, 73, 88)]; [(S(f'~-66,{y} 0,{y+3} 66,{y}', 5, .5, .5)) for y in (68, 83, 96)]

with suit('leather481', 'rogue'):   # Tazan: a ragged waistcoat of dark suede edged in white wool, teal breeches with purple laced panels, wrapped forearms
    SK, SU, WO, TE, PU, DK = 'flesh:3c9c78', 'leather:4c2458', 'cloth:c4c4cc', 'cloth:2c6058', 'leather:7c2c98', 'leather:2c1c34'
    with torso_skin(SK, 130): pass
    with chest(off=.020):
        q = '~40,-6! 78,-6! 74,20 72,44 84,62! 108,70! 120,64 118,30 114,-6! 202,-6! 202,88! 196,96! 190,86! 182,95! 175,86! 168,98! 160,88! 152,98! 145,90! 136,102! 128,92! 118,106! 110,96! 98,108! 88,99! 76,110! 64,101! 52,112! 42,102! 32,110! 24,102! 16,108! 12,96! 15,84 28,56 40,24'
        P2(q, SU, t=4, b=3); [S2(x, 7, .4, .4) for x in ('~40,96 48,76 44,50', '~60,98 66,82 60,64', '~92,100 96,86 90,72', '~176,20 172,50 178,80', '~150,16 146,50 152,84', '~196,30 194,60 196,84')]
        P2('~34,-6! 66,-6! 62,16 52,38 44,60! 40,56! 34,74! 30,70! 22,90! 14,96! 11,92 16,78 26,54 34,26', WO, t=6, b=4, pat=('fur', 9)); hairy([f'{s*(56-t*42):.0f},{t*88:.0f} {s*(49-t*40):.0f},{t*88+9:.0f}' for s in (1, -1) for t in np.linspace(0, 1, 15)], WO, 1.35)
        P2('~118,-5! 202,-5! 202,3! 180,7 160,2 138,7 118,3!', WO, t=5, b=3, pat=('fur', 6)); [cord(q, 'leather:141018', 2) for q in ('~-20,88 0,91 20,88', '~-18,95 0,97 18,95', '~-20,88 0,93 18,95')]
    limbs(SK, leg=False)
    with piece('waist', 'torso', off=.012):
        X('torso', 121, 178, TE, t=2, b=1); [S2(q, 7, .6, .6) for q in ('~10,134 20,150 12,172', '~30,132 50,146 70,150', '~196,140 190,160 196,176', '~150,140 166,156 184,166', '~110,134 116,150 110,170')]; P('~-26,126! 26,126! 16,142 0,152! -16,142', D(DK, .7), t=2.4, b=5, pat=('fur', 8))
    with wb(D(DK, 1.05), None, (110, 128)): [S(f'~-200,{y} -100,{y+1} 0,{y-1} 100,{y+1} 200,{y}', 6, .6, .7) for y in (115, 122)]; I('-200,111.5 200,111.5', 1.6, D(PU, .7)); I('-200,126.8 200,126.8', 1.4, D(PU, .6)); pl('~-20,113! 20,113! 24,119 20,125! -20,125! -24,119', 'silver:a8a0b8', 'silver:d8d4e0', 7, 3, 1.6); P('~-13,116! 13,116! 13,122! -13,122!', 'black:18101c', t=7.4, b=1); I('-20,119 20,119', 2.4, 'silver:c8c4d4')
    with piece('waist', 'leg', off=.012):
        X('leg', -4, 88, TE, t=2, b=1); q = '~-30,-4! 14,-4! 22,14! 4,38 -8,62! -26,62! -34,38 -36,12!'; pl('~26,-4! 52,-4! 48,20 46,50 42,84! 32,84! 32,50 30,20', PU, D(PU, .5), 4, 4, 1.8); pl(q, PU, D(PU, .5), 4.4, 4, 1.8)
        pl('~-66,-4! -52,2! -48,30 -56,56! -66,50!', PU, D(PU, .5), 4, 4, 1.8); pl('~66,-4! 58,6! 58,40 66,50!', PU, D(PU, .5), 4, 4, 1.8)
        for x, y, a in ((-14, 8, 7), (-12, 17, 7), (-14, 26, 7), (-18, 36, 7), (-20, 46, 6), (-20, 55, 6), (39, 8, 4), (40, 20, 4), (39, 32, 4), (38, 44, 4), (38, 56, 4), (37, 68, 4), (-58, 16, 4), (-57, 28, 4), (-58, 40, 4)): cord(f'{x-a},{y+3} {x+a},{y-3}', 'leather:a86038', 3)
        [S(q, 6, .5, .5) for q in ('~-20,66 0,70 24,64', '~10,24 18,44 14,58', '~-52,60 -40,70 -44,82', '~56,64 60,76')]
    with greave(off=.034, flare=[(48, .034), (62, .026), (90, .006), (104, .002)]):
        X('boot', 60, 97, SU, t=3, b=2); [S(f'{x},64 {x+2},96', 4, .5, .4) for x in range(-60, 64, 12)]; furband('boot', 54, 60, WO, 7, 13, 7, t=5); [P(f'~{x-6},61! {x+6},61! {x},76!', WO, t=5.6, b=2, pat=('fur', 6)) for x in (0, 33, -33, 66, -66)]
    with piece('wrists', 'hand', off=.016):
        X('hand', 60, 126, D(TE, .85), t=2.4, b=2); zig(125, 4, D(TE, .8), 12, -75, 75, 5, 2, t=2.4); [X('hand', y, y + 5, D(DK, 1.1), t=3.4, b=2) for y in (65, 78, 91)]; [I(f'-73,{y} 73,{y}', 2.4, D(PU, 1.15)) for y in (61.5, 76, 89)]; [S(f'~-73,{y} 0,{y+2} 73,{y}', 5, .5, .5) for y in (73, 86, 101, 108)]
        pl('~28,60! 46,60! 47,96 56,112 58,133! 18,133! 20,112 29,96', PU, D(PU, .5), 4.4, 3, 1.6); [cord(f'32,{y} 42,{y}', 'bronze:b08038', 2.4) for y in (65, 69, 75, 79, 86, 90, 99, 108, 117)]

def harness(ST, LC, V, chainy):
    """A broad girdle, and two straps up from it over the shoulders, drawn together behind."""
    P2('~202,84! 160,86 118,94! 118,122! 202,122!', ST, t=6, b=5); [S2(f'~200,{y} 160,{y+2} 120,{y+5}', 6, .45, .45) for y in (95, 104)]; [cord(f'~{s*x},85 {s*(x-1)},100 {s*x},112', LC, 2.2) for s in (1, -1) for x in (194, 168)]
    P2('~120,-8! 152,-8! 160,20 178,50 192,86! 164,88! 152,56 134,24', ST, t=5, b=4); [S2(q, 4, .4, .5) for q in ('~136,0 150,30 170,70',)]; [cord(f'~{s*a},{y} {s*b},{y+9}', LC, 3) for s in (1, -1) for a, b, y in ((126, 158, 14),)]; [cord(f'{s*a},{y} {s*b},{y+4}', LC, 1.8) for s in (1, -1) for a, b, y in ((144, 170, 40), (158, 184, 66))]
with suit('leather482', 'rogue'):   # Grik'nir the Cold: brown straps, a collar of great teeth, a gilt chain at the waist over dark fur, shell greaves
    SK, ST, LC, GD, FU, VI = 'flesh:3c90d0', 'leather:5c3814', 'cloth:b8a888', 'gold:b8923c', 'leather:544c5c', 'leather:2c2038'
    with torso_skin(SK): pass
    with chest(off=.018):
        harness(ST, LC, 0, True); P2('~34,-8! 62,-8! 62,20 60,40 66,58! 44,66! 38,44 36,20', ST, t=5, b=4); [cord(f'{s*33},{y} {s*62},{y}', LC, 2.6) for s in (1, -1) for y in (6, 12, 30)]; S2('~48,-4 48,24 54,54', 4, .4, .5)
        P('~-60,48! -30,42 0,44 30,42 60,48! 56,68! 0,74 -56,68!', ST, t=5, b=5); S('~-50,58 0,62 50,58', 6, .5, .5); P2('~46,68! 62,64! 40,90 24,98! 10,98!', ST, t=5, b=4)
        P2('~-2,92! 60,90 120,92! 120,122! -2,122!', ST, t=5.5, b=4); [S(f'~-118,{y} 0,{y+2} 118,{y}', 6, .5, .5) for y in (99, 107)]
        cord('~-42,20 -28,32 0,37 28,32 42,20', 'iron:6c6058', 4); [O(x, y, 3.2, 'steel:98908c', set='black:1c1410') for x, y in ((-36, 26), (36, 26), (-21, 34), (21, 34), (-7, 37), (7, 37))]
        for x, y, h, dx in ((-29, 31, 28, -5), (-15, 36, 33, -3), (0, 39, 24, 0), (15, 36, 33, 3), (29, 31, 28, 5)): tooth(x, y, h, 'bone:f0dca8', 6.4, dx, 11)
        [bead(s * x, y, c, 3.6) for s in (1, -1) for x, y, c in ((46, 24, '3858a8'), (43, 36, 'c84038'), (41, 48, 'd85048'), (46, 60, '3c58a0'))]
    with piece('waist', 'belt', off=.034):
        X('belt', 113, 124, D(GD, .85), t=5, b=4); [(I(f'~-200,{y} -120,{y+1} 0,{y} 120,{y+1} 200,{y}', 1.6, D(GD, .35)), I(f'~-200,{y-1.8} -120,{y-.8} 0,{y-1.8} 120,{y-.8} 200,{y-1.8}', 1, D(GD, 1.6))) for y in (116.6, 120.4)]
        X('belt', 124, 131, 'steel:3c3838', t=5, b=3); [O(x, 127.5, 5, 'steel:8c8880', ry=2.8, set='black:14100e', t=8) for x in range(-196, 200, 14)]; [I(f'{x+5},127.5 {x+9},127.5', 2.6, 'steel:c8c4b8') for x in range(-196, 196, 14)]; [O(x, 127.5, 2.6, D(GD, 1.2), t=9) for x in (-154, 154, -98, 98, -42, 42)]
        [(O(x, y, 3.6, D(GD, 1.2), t=9), ) for x, y in ((-60, 114), (60, 114), (0, 112))]; pl('~-9,107! 9,107! 13,115 0,125! -13,115', GD, D(GD, 1.6), 9, 5, 1.8, dome=True); [cord(f'~{s*16},110 {s*34},114 {s*54},110', 'gold:c89c44', 2.6) for s in (1, -1)]
    def fur_(q, t=4): P2(q, FU, t=t, b=4)
    with piece('waist', 'torso', off=.016, form=.3, flare=[(126, 0), (152, .022), (178, .030)]):
        X('torso', 118, 136, FU, t=3, b=2); P('~-34,130! 34,130! 26,152 16,178! -16,178! -26,152', FU, t=4, b=4); [P2(f'~{x-7},130! {x+7},130! {x+3+a*.5:.0f},{130+h*.6:.0f} {x+a},{130+h}! {x-4+a*.5:.0f},{130+h*.5:.0f}', D(FU, .85), t=3.6, b=2) for x, a, h in ((46, 6, 14), (60, 6, 10), (76, 8, 16), (90, 10, 26), (104, 12, 34), (118, 12, 26))]
        fur_('~124,130! 202,130! 202,178! 190,170! 182,178! 172,168! 164,176! 152,160! 146,166! 138,150!'); [S2(q, 4, .5, .5) for q in ('~192,136 188,168', '~176,136 172,164', '~158,136 160,158', '~8,136 7,172', '~20,136 14,166')]; hairy([f'{s*x},{y} {s*x+s*1},{y+12}' for s in (1, -1) for x, y in ((4, 140), (12, 150), (16, 136), (184, 140), (196, 150), (168, 144), (150, 138))], FU, 1.5)
    with form(' '.join(f'{x},.56,{-.29+abs(x)*.25:.3f}' for x in (-.17, -.08, 0, .08, .17)), ' '.join(f'{x},.44,{-.315+abs(x)*.25:.3f}' for x in (-.15, -.07, 0, .07, .15)), ' '.join(f'{x},.32,{-.32+abs(x)*.25:.3f}' for x in (-.12, -.06, 0, .06, .12)), slot='waist', on='hips', both=False, thick=.014):
        P('-50,0! 50,0! 47,60! 41,36! 34,72! 26,54! 17,78! 8,60! 0,70! -9,58! -18,79! -26,52! -35,70! -41,38! -47,58!', FU, t=4, b=4); [S2(f'~{x},4 {x*.95:.0f},30 {x*.9:.0f},56', 5, .5, .5) for x in (8, 22, 36)]
    limbs(SK, 'flesh:1c4070'); armbeads(); giltcuffs(VI, GD)
    with piece('waist', 'leg', off=.016): P('~-68,30! -34,22 0,8 34,8 68,30! 68,43! 34,24 2,24 -34,38 -68,43!', 'leather:3c240e', t=5, b=4); S('~-66,37 -34,30 0,16 34,16 66,37', 5, .5, .5); [(star(x, y, 4, D(GD, 1.3), 9), O(x, y, 2, D(GD, 1.6), t=11)) for x, y in ((20, 13), (44, 21), (-46, 34))]; I('~22,10 24,22', 1.6, LC)
    with greave(off=.034, flare=[(48, .034), (62, .026), (90, .006), (104, .002)]):
        leaves_('boot', 58, 13, True, 9, 8, cs=('leather:b8b48c', 'leather:7c9c74', 'leather:c8b888', 'leather:4c7050', 'leather:8c7448')); X('boot', 56, 100, VI, t=3, b=2); P('~-68,54! -34,52 0,60! 34,52 68,54! 68,63! 34,61 0,70! -34,61 -68,63!', GD, t=8, b=4); I('~-66,56 -34,54 0,62 34,54 66,56', 1.3, D(GD, 1.6)); I('~-66,60 -34,58 0,67 34,58 66,60', 1.2, D(GD, .4)); rolled('boot', 94, 7, GD, 2); leaves_('boot', 100, 7, False, 4, 7)
        [(P(f'~{x},{y-l}! {x+w},{y-2} {x+w*.5},{y+l*.5} {x-w*.2},{y+l}! {x-w},{y}', 'bone:c09c58', t=7, b=3, dome=True), I(f'~{x},{y-l*.7} {x+w*.2},{y} {x},{y+l*.7}', 1.2, 'bone:f4dc9c')) for x, y, l, w in ((-17, 76, 12, 5), (0, 80, 7, 3.4), (17, 76, 12, 5), (-44, 76, 11, 5), (44, 76, 11, 5), (-60, 80, 7, 3), (60, 80, 7, 3), (30, 82, 6, 3), (-30, 82, 6, 3))]

with suit('leather483', 'rogue'):   # Vejrek: dark straps with two great horn clasps, shells for a belt and cuffs, brown breeches strapped in teal
    SK, ST, LC, SH, BR, TE, GD = 'flesh:2c88c4', 'leather:402c38', 'cloth:b8a060', 'bone:746c86', 'leather:745a50', 'leather:1c4c54', 'gold:b08830'
    with torso_skin(SK, 130): pass
    with chest(off=.018):
        harness(ST, LC, 0, False); P2('~36,-8! 60,-8! 60,24 62,44! 44,52! 38,30', ST, t=5, b=4); [cord(f'{s*35},{y} {s*60},{y+1}', LC, 2.8) for s in (1, -1) for y in (10, 24)]; [O2(48, y, 1.6, 'black:120c10') for y in (0, 17, 34)]
        P('~-46,48! 0,51 46,48! 46,71! 0,74 -46,71!', ST, t=5, b=4); [cord(f'~{x-1},49 {x+2},60 {x-1},74', LC, 2.6) for x in (-12, 10)]; [O(x, 60, 1.8, 'black:120c10') for x in (-30, -21, 21, 30)]; S('~-44,66 0,69 44,66', 5, .4, .4)
        for s in (1, -1): P(f'~{s*42},36! {s*57},38! {s*66},50! {s*62},70! {s*48},78! {s*38},66! {s*36},46!', 'bone:dccca0', t=13, b=11); I(f'{s*50},38 {s*52},56 {s*49},76', 1.4, 'bone:fff4d0'); I(f'{s*52},56 {s*65},51', 1.2, 'bone:a08c60'); I(f'{s*52},56 {s*37},50', 1.2, 'bone:fff0c8')
        P2('~40,80! 58,74! 30,96 12,106! 2,106! 2,98!', ST, t=5, b=4); P2('~-2,100! 60,97 120,95! 120,122! -2,122!', ST, t=5.5, b=4); S('~-118,108 0,111 118,108', 6, .5, .5); [cord(f'{x},99 {x},122', LC, 2.4) for x in (-4, 4)]; [cord(f'~{s*24},98 {s*18},108 {s*21},122', LC, 2) for s in (1, -1)]
    limbs(SK, 'flesh:1c3c70', leg=False)
    with piece('waist', 'belt', off=.034):
        zig(131, 6, GD, 26, -203, 203, 6, 2, t=3); X('belt', 114, 133, SH, t=5, b=5); [P(f'~{x-7},130! {x+7},130! {x},138!', SH, t=5, b=2) for x in range(-196, 200, 16)]; zig(114, -3, D(GD, 1.1), 26, -203, 203, 4, 3, t=4); [(O(x, 123, 4, 'bone:c8c0d0', set=D(SH, .5), t=9), I(f'~{x+8},116 {x+10},123 {x+8},131', 1.8, D(SH, .45))) for x in range(-184, 200, 18) if abs(x) > 18]; scr(-196, 116, 190, 130, SH, 60, 4, 7)
        O(0, 123, 14, D(SH, 1.1), ry=8, set=D(SH, .5), t=11); I(G.circle(0, 123, 9, 5), 1.8, D(SH, .45), closed=True); I('~-10,119 0,117 10,119', 1.4, 'bone:f4ecfc')
    with piece('waist', 'torso', off=.012):
        X('torso', 121, 178, BR, t=2, b=1); [S2(q, 7, .9, .8) for q in ('~8,134 20,152 10,174', '~196,140 184,160 196,176', '~150,150 170,164 190,168', '~110,150 116,164')]; P2('~34,122! 50,122! 52,150! 60,178! 46,178! 40,150!', TE, t=4, b=3); P2('~140,122! 154,122! 130,156! 112,166! 110,152!', TE, t=4, b=3); [cord(q, 'steel:908c84', 1.8) for q in ('36,136 50,136 52,148 38,148 36,136', '-36,136 -50,136 -52,148 -38,148 -36,136')]
    with piece('waist', 'leg', off=.013):
        X('leg', -4, 66, BR, t=2, b=1); [S(q, 7, .8, .7) for q in ('~-40,4 -30,24 -38,44', '~20,6 28,20 20,36', '~52,10 58,30 50,50', '~-62,10 -56,30', '~-10,44 6,48 20,42')]
        [(P(q, TE, t=4, b=3), ) for q in ('~-68,20! -30,10 0,8 34,20 68,20! 68,30! 34,30 0,17 -30,20 -68,30!', '~-68,44! -30,40 0,40 34,48 68,44! 68,54! 34,58 0,50 -30,50 -68,54!')]; P('~-10,-4! 8,-4! 8,48! -10,48!', TE, t=5, b=3); P('~56,-4! 68,-4! 68,20 54,56! 44,56! 54,24', TE, t=4.6, b=3); P('~-66,-4! -58,-4! -52,30 -40,58! -52,58! -66,30', TE, t=4.6, b=3)
        [cord(q, 'steel:b0a89c', 2) for q in ('-11,8 9,8 9,24 -11,24 -11,8', '44,44 56,40 52,56 42,56 44,44')]; I('-1,8 -1,24', 1.6, 'steel:d0c8b8'); [I(f'{x},-4 {x},46', 1, D(TE, 1.7)) for x in (-8.6, 6.6)]
        X('leg', 62, 69, 'leather:8c2c1c', t=4, b=3); [O(x, 58, 4.4, 'gem:d86030', set='leather:5c1c14') for x in (34, -36)]
        pl('~-19,44! 0,38 19,44! 22,62 16,78! 0,82 -16,78! -22,62', SH, 'bone:b8acc0', 9, 6, 3.4, dome=True); P('~0,50! 7,64 0,78! -7,64', D(SH, 1.35), t=13, b=5); I('0,48 0,78', 1.2, 'bone:fff4ff'); I(G.circle(0, 62, 15, 17), 1.4, D(SH, .45), closed=True); scr(-16, 46, 16, 78, SH, 14, 9, 7)
    with piece('wrists', 'fore', off=.024, flare=[(48, .018), (64, .012), (92, .008), (108, .006)]):
        cord('~-73,64 -40,72 0,62', 'steel:9890a0', 4); cord('~-73,100 -40,94 0,104', 'steel:9890a0', 4); [O(x, y, 2.6, 'steel:b8b0c0', set='black:1c1420', t=3) for x, y in ((-66, 66), (-54, 70), (-42, 71), (-28, 69), (-16, 65), (-66, 98), (-54, 96), (-42, 95), (-28, 97), (-16, 101))]
        P('~-14,54! 37,46 73,54! 73,111! 37,113 -4,111! -10,84', SH, t=5, b=6, dome=True); P('~-73,54! -56,58! -60,84 -58,108! -73,111!', SH, t=5, b=4); Z('~24,54 52,54 50,80 28,80', 1.3, 8); [S(q, 6, .5, .5) for q in ('~0,92 37,98 73,92', '~2,103 37,107 73,103')]; [S(q, 4, .4, .5) for q in ('~10,64 20,74 14,84', '~58,62 62,76', '~30,82 40,88 52,84')]; I('~-12,56 37,48 73,56', 3.4, 'bone:c8bccc'); [O(x, y, 3.2, 'bone:f0e4f4', set=D(SH, .5), t=9) for x, y in ((6, 72), (60, 88), (28, 90), (70, 70))]; scr(-6, 56, 70, 108, SH, 50, 6, 8, 1.1); [I(q, 1.6, D(SH, .5)) for q in ('~12,60 18,68 28,70', '~44,72 54,74 60,80')]

# ── The Tauren ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def eyed(w, x, y, r=4.6, ry=3.6): O(x, y, r, 'steel:e8e8f0', ry=ry, set='leather:202850', t=7); O(x, y, r * .55, 'gem:5878b8', ry=ry * .5, t=8)
def eyeband(w, y0, y1, red=(188, 72, 32), fringe_=False):
    """A band of orange cloth sewn with little mirrors between strips of cream wool, gilt cord and navy."""
    R, NV, CW, GC, a = 'cloth:%02x%02x%02x' % red, 'cloth:2c345c', 'cloth:c8b8a0', 'gold:a88040', W[w]; X(w, y0, y1, R, t=3, b=2)
    [S(f'~{-a},{y} {-a*.4:.0f},{y+3} 0,{y-2} {a*.5:.0f},{y+3} {a},{y}', 6, .5, .5) for y in np.linspace(y0 + 14, y1 - 10, 3)]
    for y, s in ((y0, 1), (y1 - 11, 1)): X(w, y, y + 11, NV, t=5, b=2); furband(w, y + .5, y + 3, CW, 3.4, int(a / 3), 3, t=6); I(f'{-a},{y+8.4} {a},{y+8.4}', 2, GC); [O(x, y + 8.4, 1.6, 'steel:b8c8e8', t=7) for x in np.arange(-a + 8, a, 20)]
    ym = (y0 + y1) / 2; [eyed(w, x, ym + (3 if i % 2 else -2)) for i, x in enumerate(np.arange(-a + 9, a, 18))]
with suit('plate482', 'knight'):   # Grundig Darkcloud: red war paint on black hide, a strap and buckle on each arm, mirrored bands, short ochre breeches
    SK, RD, OC, OR = 'flesh:2c2c30', 'flesh:a81814', 'cloth:8c7418', 'cloth:c45424'
    with torso_skin(SK):
        hairy([f'{x:.0f},{y:.0f} {x+dx:.0f},{y+7:.0f}' for x, y, dx in ((a, b, c) for g in [np.random.default_rng(3)] for a, b, c in zip(g.uniform(-198, 198, 260), g.uniform(0, 116, 260), g.uniform(-2, 2, 260)))], SK, 1.28, .8)
        for q in ('~64,14! 54,30 42,40! 56,38 68,26!', '~70,22! 66,42 40,52 16,44! 30,60 56,60 72,46!', '~30,36! 38,28 34,44! 26,48 18,40!', '~20,70! 25,66 24,84 19,92!', '~34,76! 38,72 38,92 33,100!'): F2(q, RD)
        [F2(f'~{x-2.5},{y} {x+2.5},{y} {x},{y+h}!', D(RD, .8)) for x, y, h in ((58, 56, 10), (46, 60, 9), (28, 56, 8))]
    limbs(SK, D(SK, .85), fur=1, arm=False, foot=False)
    with piece('wrists', 'arm', off=.008, rise=.25):
        X('arm', 12, 60, SK, t=1, b=1); hairy([f'{x:.0f},{y:.0f} {x:.0f},{y+7:.0f}' for g in [np.random.default_rng(5)] for x, y in zip(g.uniform(-70, 72, 70), g.uniform(14, 50, 70))], SK, 1.28, .8)
        [F(q, RD) for q in ('~14,42! 30,38 44,42 50,36! 48,49 34,47 28,52 40,54! 26,58 14,53!', '~54,34! 60,46 56,58! 72,60! 70,42!')]; X('arm', 20, 29, 'leather:3c3430', t=5, b=4); I('-73,20.6 73,20.6', 1.4, 'leather:6c6058'); I('-73,28.4 73,28.4', 1.4, 'black:0c0a08')
        I('24,31 28,16 38,12 48,17 50,31 38,25 24,31', 5.4, 'black:141008'); I('24,31 28,16 38,12 48,17 50,31 38,25 24,31', 3.6, 'bone:c0b080'); I('26,28 30,17 38,14', 1.2, 'bone:f0e4b0')
    with piece('wrists', 'fore', off=.016, flare=[(60, .010), (80, .008), (114, .004)]): eyeband('fore', 68, 114)
    with piece('waist', 'belt', off=.034):
        X('belt', 118, 134, 'cloth:2c345c', t=5, b=3); furband('belt', 111, 118, 'cloth:c8b8a0', 4, 60, 3, t=6); I('-200,127 200,127', 3.4, 'cloth:b89040'); I('-200,132 200,132', 2, 'cloth:b85030'); [O(x, 129, 2.6, 'steel:c0d0f0', set='leather:182040') for x in range(-190, 200, 22)]
        P('~-22,107! 22,107! 22,136! -22,136!', 'silver:98a4b8', t=10, b=4); P('~-14,113! 14,113! 14,130! -14,130!', 'black:10141c', t=10.4, b=1); I('-20,109 20,109 20,134 -20,134 -20,109', 1.4, 'silver:e8f0fc'); P('~-14,118! 5,118! 5,125! -14,125!', 'silver:b8c4d8', t=11, b=2)
    with piece('waist', 'torso', off=.014, form=.5):
        X('torso', 124, 178, OC, t=3, b=1); [S2(q, 7, .5, .7) for q in ('~4,134 6,156 2,176', '~14,132 22,150 12,170', '~192,134 188,160 196,176', '~176,134 170,156 180,172')]; Z2('~40,130 104,128 104,178 34,178', .5, 8); [zig(y, 9, 'leather:2c2010', 40, -203, 203, 3, y, t=3.4) for y in (133,)]; Z('~-22,132 22,132 14,176 -14,176', 1.25, 8)
    with piece('waist', 'leg', off=.018, flare=[(0, .004), (30, .014)]):
        X('leg', -4, 26, OR, t=4, b=3); zig(25, 7, D(OR, .9), 9, -68, 68, 6, 4, t=4); X('leg', -4, 8, 'leather:2c2414', t=5, b=3); I('-66,8 66,8', 2, 'gold:a88040'); [eyed('leg', x, 4 + i % 2 * 2, 4.4) for i, x in enumerate(range(-56, 60, 19))]; [S(f'~-66,{y} -20,{y+5} 14,{y-1} 40,{y+4} 66,{y}', 7, .6, .5) for y in (13, 21)]
    with greave(off=.020, flare=[(50, .012), (80, .006)]):
        RB = 'cloth:a82c30'; X('boot', 56, 88, RB, t=4, b=3); furband('boot', 52, 58, 'cloth:a89c8c', 4, 34, 5, t=6); X('boot', 62, 67, 'cloth:2c345c', t=6, b=2); I('-66,67.6 66,67.6', 1.8, 'gold:a88040'); [S(f'~-66,{y} 0,{y+3} 66,{y}', 6, .5, .5) for y in (73, 80)]; [eyed('boot', x, 74 + i % 2 * 4) for i, x in enumerate(range(-56, 60, 22))]; furband('boot', 85, 89, 'cloth:a89c8c', 5, 34, 8, up=False, t=6); X('boot', 95, 100, 'cloth:2c345c', t=5, b=2)

# ── The witch doctors of the jungle ───────────────────────────────────────────────────────────────────────────────────────────────
HEA, PADS = dict(slot='head', on='head'), dict(slot='shoulders', on='pad')
def maskhat():
    """A board as tall again as the head, stood before the brow: old planks round two panels of pale hide, split down the middle from its top, a grille of bone slats over the nose."""
    BR, CR, BN = 'leather:4c3c34', 'cloth:d8d0bc', 'bone:d8c898'
    row = lambda u, z, w, c: ' '.join(f'{x*w:.3f},{u:.3f},{z-c*x*x:.3f}' for x in (-1, -.6, 0, .6, 1))
    with form(row(2.52, .34, .41, .06), row(2.24, .38, .38, .07), row(1.96, .43, .34, .08), row(1.66, .47, .29, .10), both=False, thick=.045, step=(9, 11), rise=.7, **HEA):
        P('-50,3! -30,0! -29,2! -4,-1! -4,4! 2,4! 2,-3! 26,-4! 27,-1! 50,-2! 50,80! -50,80!', BR, t=5, b=4); [(I(f'~{x},0 {x*.98+1:.0f},40 {x*.97:.0f},80', 1.6, D(BR, .4)), I(f'~{x+1.6},2 {x*.98+2.6:.0f},40 {x*.97+1.6:.0f},79', 1, D(BR, 1.7))) for x in (-46, -40, -35, 34, 39, 45)]
        P('~-33,5! -5,2! -4,54! -7,66 -14,74! -26,70 -31,50!', CR, t=7, b=5); P('~5,0! 32,2! 31,50! 26,70 14,74! 7,66 4,54!', CR, t=7, b=5); g = np.random.default_rng(6)
        for i in range(46): x = g.uniform(-31, 31); y = g.uniform(2, 52); abs(x) > 6 and I(f'~{x:.1f},{y:.1f} {x*.98:.1f},{y+9:.1f} {x*.95:.1f},{y+g.uniform(12,20):.1f}', g.uniform(.6, 1.3), 'cloth:%s' % ('8c7c68' if i % 3 else 'f8f4e8'))
        P('~-3.4,-2! 3.4,-2! 3,54! 6,62 0,72 -6,62 -3,54!', 'black:1c120e', t=8, b=1.5); [I(q, 1.6, 'leather:5c3c30') for q in ('~-24,52 -18,40 -16,22', '~24,52 18,40 16,22')]
    with form(row(1.76, .52, .26, .13), row(1.68, .62, .22, .14), row(1.56, .67, .15, .11), row(1.42, .66, .05, .02), both=False, thick=.035, step=(9, 10), rise=.8, **HEA):
        P('~-50,14! -24,8 0,-2 24,8 50,14! 48,30! 42,46! 30,60! 0,82! -30,60! -42,46! -48,30!', D(BN, .34), t=5, b=3); P('~-50,12! -24,6 0,-4 24,6 50,12! 48,22! 24,16 0,8 -24,16 -48,22!', BN, t=9, b=4)
        [P(f'~{x-4.6},{16+abs(x)*.16:.0f}! {x+4.6},{16+abs(x)*.16:.0f}! {x*.8+3.4:.1f},{y}! {x*.8:.1f},{y+7}! {x*.8-3.4:.1f},{y}!', BN, t=9, b=3, dome=True) for x, y in ((-42, 40), (-30, 54), (-18, 62), (-6, 70), (6, 70), (18, 62), (30, 54), (42, 40))]; P('~-46,32! 0,40 46,32! 44,38! 0,48 -44,38!', BN, t=11, b=3); P('~0,2! 9,12 0,22! -9,12', D(BN, 1.15), t=12, b=4); I('~0,6 5,12 0,18 -5,12 0,6', 1.4, 'black:241810')
    horn('0.27,1.70,0.46 0.35,1.70,0.24 0.37,1.68,0.02', [.013, .013, .013], 'leather:4c3a30', slot='head', on='head', sides=5)
def beadvest(CL, IN, SK):
    """The witch doctors' waistcoat: a deep neck edged in beads, a necklace of teeth, a girdle with a gilt scroll, straps down the back. CL its cloth, IN the neck's edge."""
    ST, LC, GD = 'leather:6c4418', 'cloth:c0b8b0', 'gold:c08c34'
    with torso_skin(SK, 130): pass
    with chest(off=.020):
        P2('~26,-6! 118,-6! 112,20 104,50 110,84! 120,90! 120,122! -2,122! -2,96! 14,90 26,72 28,40', ST, t=4, b=3); P2('~62,-6! 118,-6! 112,20 104,50 108,80 84,60 70,30', CL, t=4.6, b=3); [S2(q, 6, .4, .4) for q in ('~44,20 46,60 36,90', '~90,10 88,40 96,70')]; [cord(f'~{s*46},{y} {s*68},{y+4}', LC, 2) for s in (1, -1) for y in (30, 38)]
        P2('~22,-6! 34,-6! 36,40 32,74 18,92! 0,98! 0,90! 12,84 24,68 27,40', IN, t=6, b=4); cc = ('4c8cc8', 'c03834', '3c9c8c', 'd87048', '4858b8')
        [bead(s * (34 + 3 * math.sin(i)), 6 + i * 8.4, cc[(i + (s > 0)) % 5], 4.2) for s in (1, -1) for i in range(8)]; [bead(s * 44, 12 + i * 12, cc[(i + 2) % 5], 3.2) for s in (1, -1) for i in range(5)]
        cord('~-32,62 -16,74 0,78 16,74 32,62', 'leather:5c3c28', 3.4); [tooth(x, y, h, 'bone:f0d890', 5, x * .07, 11) for x, y, h in ((-25, 66, 17), (-13, 73, 20), (13, 73, 20), (25, 66, 17))]; [bead(x, y, c, 3.8) for x, y, c in ((-19, 71, 'c84038'), (19, 71, '4c8cc8'), (-6, 77, '3c9c8c'), (6, 77, 'd87048'))]; [P(f'~{x},{y}! {x+5},{y+8} {x},{y+16}! {x-5},{y+8}', 'gem:6090e0', t=12, b=4) for x, y in ((-6, 82), (6, 82), (0, 86))]
        P2('~-2,99! 60,96 120,92! 120,122! -2,122!', ST, t=6.4, b=4); pl('~-14,101! 0,97 14,101! 17,109 12,118! 0,121 -12,118! -17,109', GD, D(GD, 1.6), 9, 5, 1.6); star(0, 109, 5, D(GD, 1.6), 12); [TL_(q, 2.4, GD) for s in (1, -1) for q in (f'~{s*18},109 {s*26},102 {s*34},106 {s*31},112 {s*26},110', f'~{s*34},112 {s*46},104 {s*56},108 {s*52},114')]
        P2('~118,-6! 202,-6! 202,30! 190,38 170,36 140,42 122,34!', CL, t=4, b=3); I2('~202,16 184,24 166,14', 3, D(CL, 1.8)); P2('~118,88! 160,84 202,86! 202,122! 118,122!', ST, t=6, b=4); P2('~130,-6! 156,-6! 172,40 186,86! 164,88! 150,50', ST, t=5.6, b=3); P2('~124,4! 160,14 202,10! 202,18! 160,23 124,13!', ST, t=5, b=3); I2('~144,-4 158,40 174,86', 1.6, D(ST, .4)); [cord(f'~{s*x},87 {s*(x-1)},100 {s*x},121', LC, 2) for s in (1, -1) for x in (196, 184, 152)]; [cord(f'~{s*a},{y} {s*b},{y+4}', LC, 2) for s in (1, -1) for a, b, y in ((136, 160, 12), (148, 174, 44), (158, 184, 66))]
def TL_(q, w, m): I(q, w + 2, D(m, .3)); I(q, w, m); I(q, w * .35, D(m, 1.6))
with suit('cloth480', 'mage'):   # Mogh the Undying: the board mask, two carved boards and feathers on the shoulders, the bead vest over violet, a long dark violet skirt
    SK, PU, VI, DK, LC, WD = 'flesh:6c9ca0', 'cloth:44264c', 'cloth:3c2488', 'cloth:140e1c', 'cloth:b8b0b8', 'wood:b0783c'
    beadvest('cloth:38205c', 'cloth:4c3080', SK); limbs(SK, 'flesh:5c7c8c', leg=False, foot=False); armbeads(); giltcuffs(); maskhat()
    bd = lambda o, u, l=0: ' '.join(f'{o-.50*z-abs(z)*l:.3f},{u:.3f},{z*.86+.05:.3f}' for z in (.27, .1, -.04, -.22))
    with form(bd(.26, 1.50), bd(.38, 1.43, .1), bd(.49, 1.26, .16), bd(.53, 1.02, .2), thick=.035, step=(9, 9), rise=.6, **PADS):
        WM = 'leather:8c6438'; P('-50,2! -30,-2! 10,0! 50,3! 49,66! 38,62! 34,72! 22,68! 16,80! 2,74! -8,82! -18,72! -30,76! -36,64! -50,68!', WM, t=6, b=5); [(I(f'~{x},0 {x+2},40 {x-1},{70-abs(x)*.1:.0f}', 1.3, D(WM, .5)), I(f'~{x+1.8},1 {x+3.8},40 {x+.8},{68-abs(x)*.1:.0f}', 1, D(WM, 1.4))) for x in range(-44, 48, 9)]; scr(-46, 4, 46, 66, WM, 34, 8, 9, 1.5)
        for x, q in ((-25, 1), (21, -1)): P(f'~{x-12*q},{28}! {x-2*q},{37} {x+12*q},{37}! {x+8*q},{47} {x-2*q},{49}! {x-9*q},{40}', D(WM, .25), t=7, b=2); I(f'~{x-12*q},27.4 {x-2*q},36 {x+12*q},36', 1.8, D(WM, 1.5))
    for a, b, c in (('0.46,1.30,-0.14', '0.68,1.18,-0.24', '0.86,0.96,-0.32'), ('0.46,1.16,-0.14', '0.60,0.94,-0.24', '0.68,0.70,-0.30')):
        A, B_, C = (np.array([float(v) for v in q.split(',')]) for q in (a, b, c)); up = np.array([.04, .24, .06]); rw = lambda p, k: ' '.join('%.3f,%.3f,%.3f' % tuple(p + up * k * t) for t in (1, 0, -1))
        with form(rw(A, .35), rw(B_, .9), rw(C, 1.2), thick=.012, step=(9, 9), **PADS):
            for x0, x1, x2, y in ((-6, -22, -34, 66), (6, 22, 34, 68), (0, 0, 0, 82)): fe = 'cloth:3c5068'; P(f'~{x0-5},0! {x0+5},0! {x1+15},36 {x2+7},{y-10} {x2},{y}! {x2-9},{y-12} {x1-15},34', fe, t=5 + (x0 == 0) * 2, b=4); P(f'~{x2-7.5:.0f},{y-20}! {x2},{y-15} {x2+7.5:.0f},{y-20}! {x2+5},{y-9} {x2},{y}! {x2-6},{y-10}', 'cloth:d8d4c8', t=6 + (x0 == 0) * 2, b=3); I(f'~{x0},2 {x1},36 {x2},{y-4}', 1.6, 'bone:a8b0b8'); [I(f'{x1+k*2:.0f},{34+j} {x1+k*9:.0f},{27+j}', .8, D(fe, 1.7)) for k in (1, -1) for j in (0, 8, 15)]
    with belt(off=.042, flare=[(114, 0), (128, .004), (142, .04)]):
        X('belt', 128, 143, 'cloth:1c1030', t=3, b=2); X('belt', 114, 130, 'cloth:241440', t=5, b=4); I('-200,115.6 200,115.6', 2.4, D(VI, 1.3)); I('-200,128.6 200,128.6', 2.4, D(VI, 1.2)); [cord(f'{x},115 {x},129', LC, 1.8) for x in (-190, -178, -140, -60, 60, 140, 178, 190)]; pl('~-20,115! 20,115! 24,122 20,129! -20,129! -24,122', 'steel:4c4478', 'steel:a098d0', 8, 3, 1.8); P('~-11,119! 11,119! 11,125! -11,125!', 'black:100c18', t=9, b=1); I('-18,122 18,122', 2, 'steel:b0a8d8')
    with robe(wide=.10):
        X('skirt', -4, 134, PU, t=2); [(S(f'~{x*.92:.0f},8 {x*.97:.0f},50 {x},96', 12, .4, .4), S(f'~{-x*.92:.0f},8 {-x*.97:.0f},50 {-x},96', 12, .4, .4)) for x in (60, 84, 110, 136, 160, 184)]; X('skirt', 104, 134, DK, t=3, b=2); [(I(f'~-200,{y} -150,{y+3} -100,{y-1} -50,{y+3} 0,{y} 50,{y+3} 100,{y-1} 150,{y+3} 200,{y}', w, c)) for y, w, c in ((103, 7, D(VI, .7)), (104, 4, VI), (105, 1.4, D(VI, 1.6)))]
        P2('~200,92! 180,95 160,86 140,90 122,94 100,84 70,92! 70,98! 100,92 122,101 140,97 160,93 180,102 200,99!', D(VI, .8), t=3, b=2); I2('~200,95 180,98 160,89 140,93 122,97 100,87 70,95', 1.6, D(VI, 1.7)); [cord(f'{s*x},107 {s*x},134', LC, 2.2) for s in (1, -1) for x in (196, 188, 164, 140, 122, 98, 90)]
        P2('~202,-4! 150,-4! 146,14 156,26 176,20 202,24!', D(DK, 1.4), t=3.4, b=3); I2('~148,-2 146,14 156,25 176,19 202,23', 2.2, VI); [cord(f'{s*x},-2 {s*(x-2)},18', LC, 1.8) for s in (1, -1) for x in (188, 166)]
        P2('~4,10! 28,6! 34,40 38,80 40,100! 14,104! 12,60', DK, t=4, b=3); P2('~34,8! 54,6! 60,40 66,68! 48,74! 42,40', D(DK, 1.3), t=4, b=3); P('~-10,-4! 10,-4! 14,60 20,134! -20,134! -14,60', D(PU, .45), t=3.4, b=3)
        [(I2(q, 5, D(VI, .7)), I2(q, 2.4, D(VI, 1.35))) for q in ('~28,6 34,40 38,80 40,100', '~4,10 12,60 14,104', '~54,6 60,40 66,68', '~40,100 60,106 84,102')]; [cord(f'~{s*a},{y} {s*b},{y-3}', LC, 3.2) for s in (1, -1) for a, b, y in ((14, 40, 103), (48, 66, 72), (6, 22, 12), (6, 20, 22))]; [cord(f'~{s*24},{y} {s*22},{y+9}', LC, 2) for s in (1, -1) for y in (12,)]

with suit('cloth481', 'mage'):   # Nezzliok the Dire: the same mask and vest over scarlet, a rose red overskirt parted on a horned frame and a skirt of fur, red gloves
    SK, RD, RO, FU, KH, LC, CR = 'flesh:6c9ca0', 'cloth:9c1014', 'cloth:8c2440', 'leather:5c4838', 'bone:a89c5c', 'bone:d8d0c8', 'cloth:d0bc90'
    beadvest(RD, 'cloth:7c1014', SK); limbs(SK, 'flesh:5c7c8c', leg=False, foot=False); armbeads(); maskhat()
    with belt(off=.042, flare=[(114, 0), (128, .004), (142, .04)]): X('belt', 128, 143, 'cloth:7c1c34', t=3, b=2); X('belt', 114, 131, 'leather:241c20', t=5, b=4); I('-200,115.8 200,115.8', 2.6, 'cloth:a01c24'); I('-200,129.4 200,129.4', 2.6, 'cloth:a01c24'); [I(f'-200,{y} 200,{y}', 1.2, 'leather:54484c') for y in (119, 126)]; [TL_(q, 2.2, 'gold:9c4428') for q in ('~-16,122 -8,117 0,122 8,127 16,122', '~-16,122 -8,127 0,122 8,117 16,122')]
    with robe(wide=.10):
        X('skirt', -4, 134, FU, t=2, pat=('fur', 12)); g = np.random.default_rng(12); [I(f'~{x:.0f},{y:.0f} {x+g.uniform(-2,2):.0f},{y+14:.0f} {x+g.uniform(-3,3):.0f},{y+26:.0f}', g.uniform(1, 2.6), 'leather:' + ('0c0806', '8c7050', 'b89c70', '140e0a', '402c1c')[i % 5]) for i, (x, y) in enumerate(zip(g.uniform(-120, 120, 150), g.uniform(54, 108, 150)))]
        P('~-34,-4! 34,-4! 40,40 24,60 0,64 -24,60 -40,40', 'leather:2c2810', t=3, b=3); [I(q, 2.6, 'leather:5c5420') for q in ('~-18,16 0,6 18,16', '~-20,26 0,14 20,26', '~-14,44 0,30 14,44')]; [S2(q, 7, .5, .5) for q in ('~10,8 14,30 10,54', '~22,10 26,34 20,50')]
        P('~-60,64! -30,68 0,74 30,68 60,64! 70,86 62,112 34,122 0,126 -34,122 -62,112 -70,86', 'black:120c0a', t=2.6, b=3); [I(f'~{x},{84+abs(x)*.05:.0f} {x*1.04:.0f},100 {x*1.02:.0f},{120-abs(x)*.12:.0f}', 2, 'leather:' + ('6c5840', 'a08860')[x % 2]) for x in range(-48, 49, 5)]
        P('~-26,16! -36,18! -46,44 -42,76! -30,90! 0,93 30,90! 42,76! 46,44 36,18! 26,16! 22,50 18,62! 0,65 -18,62! -22,50', KH, t=8, b=8); [I2(q, 1.6, D(KH, .5)) for q in ('18,62 30,90',)]; [I2(q, 1.8, D(KH, 1.5)) for q in ('~26,17 22,50 18,62 0,65', '~36,20 44,44 40,75 29,88 0,91')]; Z('~-18,68 18,68 24,86 -24,86', 1.2, 6)
        for s in (1, -1): O(s * 62, 74, 6, KH, t=8); P(f'~{s*44},70! {s*62},68! {s*62},76! {s*44},80!', D(KH, .7), t=6, b=3); TL_(f'~{s*61},78 {s*52},100 {s*36},124', 3.6, 'bone:a89068')
        P2('~0,-6! 122,-6! 122,134! 118,112 108,96 92,80 74,62 54,40 30,16 8,2', RO, t=6, b=4); P2('~120,-6! 202,-6! 202,126! 184,125 164,121 142,114 118,108!', RO, t=6, b=4); X('skirt', 125, 134, CR, t=5, b=3, pat=('fur', 6))
        [S2(q, 10, .4, .45) for q in ('~24,0 60,34 96,72', '~50,0 80,30 108,80', '~80,0 100,40 116,96', '~124,10 128,60 132,104')]; [I2(q, 2.2, D(RO, k)) for q, k in (('~8,1 30,15 54,39 74,61 92,79 108,95 118,111', 1.6), ('~118,109 142,115 164,122 184,126 202,127', .5))]
        PL_ = 'cloth:8c1450'; P2('~202,-4! 160,-4! 156,30 148,70 138,104 164,119 184,123 202,124!', D(RO, .8), t=6.6, b=2)
        for y, a, w in ((20, 162, 3.4), (40, 158, 1.7), (50, 156, 1.7), (60, 154, 1.7), (71, 151, 2.2), (92, 146, 3.4)): cord(f'~202,{y} {200-(200-a)*.34:.0f},{y-1} {200-(200-a)*.7:.0f},{y-4} {a},{y-9}', LC, w); cord(f'~-202,{y} {-200+(200-a)*.34:.0f},{y-1} {-200+(200-a)*.7:.0f},{y-4} {-a},{y-9}', LC, w)
        [I(f'~{q*(x0+(x1-x0)*y/112):.1f},{y} {q*(x0+(x1-x0)*(y+4)/112):.1f},{y+4}', 1.4, LC) for q in (1, -1) for x0, x1 in ((199, 199), (187, 180), (174, 161), (163, 143)) for y in range(2, 112, 7)]
    with piece('hands', 'hand', off=.018, flare=[(60, .014), (90, .006), (112, 0)]):
        HR = 'leather:8c2414'; X('hand', 62, 146, HR, t=3, b=2); zig(145, 5, HR, 8, -73, 73, 7, 3, t=3); X('hand', 134, 173, SK, t=1.4, b=1); [P(f'~{x-8},130! {x+8},130! {x+7},146! {x},143 {x-7},146!', HR, t=4, b=3) for x in (6, 27, 48, 68)]; [P(f'{x-10},130! {x+10},130! {x+10},142! {x-10},142!', HR, t=3, b=2) for x in range(-70, 0, 16)]
        furband('hand', 60, 72, CR, 7, 24, 3); X('hand', 80, 92, 'leather:4c5c24', t=4, b=2); zig(82, -5, 'leather:4c5c24', 12, -73, 73, 5, 1, t=4); zig(91, 5, 'leather:4c5c24', 12, -73, 73, 5, 2, t=4); I('-73,86 73,86', 1.8, 'cloth:b89448'); I('-73,79 73,79', 1.6, 'cloth:b89448'); furband('hand', 98, 104, CR, 5, 24, 5); [S(f'~{x},108 {x+2},130', 5, .4, .4) for x in (17, 37, 57)]

# ── The Drakkari ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def pyr(x, y, r, h=None, m='bone:c8c4b8', g=None):
    """A pyramid of a stud: four faces about its point, lit from above."""
    h = h or r; F(f'{x-r-1.2:.1f},{y-h-1.2:.1f} {x+r+1.2:.1f},{y-h-1.2:.1f} {x+r+1.2:.1f},{y+h+1.2:.1f} {x-r-1.2:.1f},{y+h+1.2:.1f}', 'black:120c08'); c = f'{x:.1f},{y-h*.1:.1f}'; a, b, d, e = f'{x-r:.1f},{y-h:.1f}', f'{x+r:.1f},{y-h:.1f}', f'{x+r:.1f},{y+h:.1f}', f'{x-r:.1f},{y+h:.1f}'
    for q, k in ((f'{a} {b} {c}', 1.35), (f'{e} {a} {c}', 1.0), (f'{b} {d} {c}', .62), (f'{d} {e} {c}', .38)): F(q, D(m, k))
def studded(w, y0, y1, rows, step=15, r=5, a=None, OR='leather:7c4018', edge=True, x0=None, seed=0):
    """Rows of white pyramids on dark hide, a line of orange between, bound in dark leather with white stitches."""
    a = a or W[w]; x0 = -a if x0 is None else x0; X(w, y0, y1, 'leather:241c18', t=4, b=3) if x0 == -W[w] and a == W[w] else P(f'{x0},{y0}! {a},{y0}! {a},{y1}! {x0},{y1}!', 'leather:241c18', t=4, b=3); e = 5 if edge else 0; hh = (y1 - y0 - 2 * e) / rows
    for j in range(rows):
        y = y0 + e + hh * (j + .5); I(f'{x0},{y+hh*.5:.1f} {a},{y+hh*.5:.1f}', 1.8, OR) if j < rows - 1 else None
        for i, x in enumerate(np.arange(x0 + step * .5, a, step)): pyr(x, y, r * (1 - .1 * ((i + j) % 3 == 1)), hh * .36); I(f'{x+step*.5:.1f},{y-hh*.42:.1f} {x+step*.5:.1f},{y+hh*.42:.1f}', 1.5, OR)
    if edge:
        for y in (y0, y1 - e): P(f'{x0},{y}! {a},{y}! {a},{y+e}! {x0},{y+e}!', 'leather:343836', t=6, b=2); [O(x, y + e * .5, 1.1, 'cloth:d8d4c8', t=7, n=6) for x in np.arange(x0 + 3, a, 6)]
def drakkari_pads(FR, SL, MK, BN):
    """A stepped roof of wood framed panels set with slats of bone, one hung before and one behind, a skull with fire in it at the arm, two more on stakes by the neck."""
    def up_(o, u, z, k=.9, a=math.radians(30)): o, u, z = (o - .212) * k, (u - 1.107) * k, z * k; return f'{o+.212:.3f},{u*math.cos(a)+z*math.sin(a)+1.107:.3f},{z*math.cos(a)-u*math.sin(a):.3f}'
    set_ = lambda rows: [' '.join(up_(*map(float, p.split(','))) for p in q.split()) for q in rows]
    def panel(q, inner, slats, marks):
        P(q, FR, t=5, b=5); scr(-46, 0, 46, 78, FR, 26, 5, 10, .1); P(inner, D(SL, .22), t=5.4, b=1)
        [P(f'~{x-3.4},{a}! {x+3.4},{a}! {x+3},{b}! {x-3},{b}!', D(SL, .66 + .2 * (i % 2)), t=7.5, b=3.4, dome=True) for i, (x, a, b) in enumerate(slats)]; [P(f'~{x-3},{y}! {x+4},{y+1}! {x+2},{y+h*.6}! {x},{y+h}! {x-2},{y+h*.5}!', MK, t=8.4, b=1) for x, y, h in marks]
    with form(*set_(' '.join(f'{o-abs(z)*.10:.3f},{u-abs(z)*.18:.3f},{z}' for z in (.30, .15, 0, -.15, -.30)) for o, u in ((.17, 1.50), (.30, 1.50), (.44, 1.44), (.56, 1.33))), thick=.05, step=(13, 13), rise=.6, **PADS):
        panel('-50,0! 50,0! 50,58! 34,58! 30,80! -30,80! -34,58! -50,58!', '-42,9! 42,9! 42,50! 27,50! 23,71! -23,71! -27,50! -42,50!', [(x, 10, 49 if abs(x) > 25 else 70) for x in range(-38, 40, 8)], ((-30, 14, 18), (-6, 36, 24), (18, 12, 16), (26, 34, 14), (2, 12, 12)))
    for s in (1, -1):
        X_ = (.18, .30, .42, .52)[::s]
        with form(*set_(' '.join(f'{o:.3f},{u+o*k:.3f},{s*(z-abs(o-.36)*.15):.3f}' for o in X_) for u, z, k in ((1.42, .27, -.2), (1.33, .33, -.15), (1.22, .36, -.1), (1.10, .36, -.05))), thick=.05, step=(14, 14), rise=.6, **PADS): panel('-50,0! 50,0! 50,80! 16,80! 16,66! -50,66!' if s < 0 else '-50,0! 50,0! 50,66! -16,66! -16,80! -50,80!', '-40,9! 40,9! 40,58! -40,58!', [(x, 10, 57) for x in range(-35, 40, 10)], ((-16, 14, 22), (14, 30, 20), (28, 12, 12)))
    def head(at, r, yaw, pitch, eye):
        a, b = math.radians(yaw), math.radians(pitch); f = np.array([math.sin(a) * math.cos(b), -math.sin(b), math.cos(a) * math.cos(b)]); c = np.array(at)
        with form(*set_(dish(at, r, r * 2.5, r * 1.12, yaw=yaw, pitch=-pitch)), thick=.012, step=(16, 13), rise=.5, **PADS): deadface(BN, eye)
        g_ = [c + f * r * .55 + np.array([0, r * .25, 0]) - f * r * k for k in (0, .5, 1.1, 1.6, 1.9)]; horn(' '.join(up_(*q) for q in g_), [r * .62, r * .88, r * .84, r * .5, .002], BN, sides=7, rings=6, **PADS)
    head((.58, 1.22, .02), .115, 90, 16, 'glow:ffd838'); halo(up_(.68, 1.20, .02), .17, 'glow:ffb820', alpha=.7)
    for x, z, lx, lz, yw in ((.25, .12, .02, .10, 60), (.27, -.10, .05, -.02, 90)):
        at = lambda u: up_(x + lx * u, 1.44 + .62 * u, z + lz * u); horn(f'{at(-.05)} {at(.45)} {at(.8)} {at(1.12)}', [.018, .018, .014, .002], 'leather:5c2c14', sides=6, **PADS); head((x + lx * .5, 1.44 + .62 * .52, z + lz * .5), .082, yw, 8, 'black:2c1c10')
        for k, o in ((.06, .02),): c = np.array([x + lx * k + o, 1.44 + .62 * k, z + lz * k]); horn(' '.join(up_(*(c + np.array([0, d, 0]))) for d in (-.05, -.03, 0, .03, .05)), [.002, .034, .042, .034, .002], BN, sides=6, rings=5, **PADS)
def dyed(w, y0, y1, h, OR, n, a, seed):
    """Orange dye on the skin, brighter down the back of the hand, its edge run into drips."""
    X(w, y0, y1, OR, t=1.6, b=0); zig(y1 - .5, h, OR, n, -a, a, 9, seed, t=1.6)
with suit('plate480', 'knight'):   # Drak'aguul and the Prophet of Rhunok: studded hide straps, bracers and shin guards, a fringed loincloth between yellow flaps, hands and heels dyed orange
    SK, DK, EG, WH, OR, BR, FR = 'flesh:2c60b8', 'flesh:241c5c', 'leather:2c302e', 'cloth:d8d4c8', 'flesh:b86414', 'leather:6c4020', 'cloth:a08c8c'
    with torso_skin(SK): pass
    with chest(off=.018):
        P2('~32,-8! 66,-8! 62,16 54,40 60,62! 44,66! 38,44 36,18', EG, t=5, b=4); [I2(q, 2, WH) for q in ('~33,-6 37,18 39,44 45,64', '~60,-6 57,16 50,40 56,60')]; P2('~42,-6! 54,-6! 50,20 44,42! 42,20', 'leather:7c4a1c', t=5.4, b=2)
        P('~-120,72! -60,68 0,74 60,68 120,72! 120,104! -120,104!', 'leather:241c18', t=5, b=3); [(pyr(x, 88 + abs(abs(x) - 60) * -.03, 6.4, 7), I(f'{x+9},80 {x+9},97', 1.8, 'leather:a05818')) for x in range(-117, 120, 18)]
        for q in ('~-120,72 -60,69 0,75 60,69 120,72', '~-120,102 0,104 120,102'): I(q, 7, EG); I(q, 1.2, WH, dash=True) if False else [O(x, (72 if 'q' and q[6] == '7' else 102) + (-2 if abs(x) in range(40, 84) and q[6] == '7' else 1), 1.2, WH, t=7, n=6) for x in range(-116, 120, 7)]
        P2('~100,18! 124,8 160,-4! 202,-4! 202,104! 118,104! 104,70', 'leather:1c1614', t=5, b=4)
        for y, h, a in ((14, 9, 144), (36, 11, 118), (60, 11, 112), (82, 9, 118)): [(pyr(s * x, y, 6.6, h), I2(f'{x-9},{y-h} {x-9},{y+h}', 1.8, 'leather:a05818')) for s in (1, -1) for x in range(192, a, -18)]
        [I2(f'~202,{y} 160,{y-1} 116,{y+2}', 3, 'leather:b08030') for y in (47, 71)]; I2('~202,1 164,2 126,14 106,26', 6, EG); [O2(x, y, 1.3, WH, t=7, n=6) for x, y in ((198, 1), (188, 1), (178, 1), (168, 2), (158, 4), (148, 7), (138, 10), (128, 14), (118, 19))]; X_ = P2('~118,92! 160,98 202,94! 202,122! 118,122!', EG, t=6, b=3); [O2(x, 98, 1.4, WH, t=8, n=6) for x in range(122, 202, 7)]; [O2(x, 106, 4, 'gold:c89c50', t=8) for x in (182, 150)]
    limbs(SK, DK, fore=False, f0=84)
    with piece('wrists', 'arm', off=.016): studded('arm', 30, 56, 1, 16, 6)
    with piece('wrists', 'fore', off=.022, flare=[(48, .040), (76, .018), (106, .008)]): studded('fore', 54, 106, 3, 16, 5.6); [O(x, 101, 3.4, 'gold:c8a058', t=9) for x in (37, -30)]
    with piece('wrists', 'hand', off=.010): dyed('hand', 102, 124, 15, OR, 9, 73, 5); P('~22,104! 52,104! 50,124 46,140! 42,128 37,142! 32,128 28,138! 24,124', 'flesh:d8a018', t=2, b=0); [S(f'~{x},108 {x+1},132', 5, .4, .4) for x in (16, 37, 58)]
    with piece('waist', 'belt', off=.036): P('-200,108! -100,110! 0,112! 100,110! 200,108! 200,134! 100,131! 0,128! -100,131! -200,134!', BR, t=6, b=5); [P(f'~{x-4},118! {x},115! {x+4},118! {x},124!', D(BR, .3), t=6.4, b=1) for x in list(range(-190, -20, 22)) + list(range(24, 200, 22))]; scr(-196, 112, 196, 130, BR, 60, 3, 8); I('-200,110 -100,112 0,114 100,112 200,110', 1.4, D(BR, 1.6)); P('~-8,110! 8,110! 10,130! -10,130!', D(BR, .7), t=8, b=3)
    fl = [(126, 0), (152, .024), (178, .034)]
    def fringed(x0, x1, y0, y1, n, both=False):
        for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; w = (x1 - x0) / n * .56; l = y1 - abs((x - (x0 + x1) / 2) / (x1 - x0)) * 26; P(f'~{x-w:.1f},{y0}! {x+w:.1f},{y0}! {x+w*.8:.1f},{l-6:.0f} {x:.1f},{l:.0f}! {x-w*.8:.1f},{l-5:.0f}', D(FR, .8 + .4 * (i % 2)), t=5 + i % 2, b=2.4)
    with piece('waist', 'torso', off=.018, form=.3, flare=fl):
        fringed(-34, 34, 122, 176, 13); P2('~34,122! 100,122! 98,146 84,170! 74,176! 48,146', 'cloth:b87810', t=5, b=4); Z2('~50,126 84,126 82,150 66,148', 1.45, 9); P2('~100,120! 146,120! 150,148 128,176! 112,170! 98,146', 'cloth:c88c14', t=5, b=4); Z2('~106,124 138,124 138,148 118,158', 1.4, 9)
        [(I2(q, 9, EG), I2(q, 5, 'leather:140e0c'), I2(q, 1.1, WH)) for q in ('~34,122 48,146 74,176', '~146,120 150,148 128,176')]; [O2(x, y, 1.6, WH, t=8, n=6) for x, y in ((37, 128), (43, 138), (50, 148), (59, 158), (67, 168), (148, 128), (150, 138), (147, 150), (140, 161), (133, 170))]; [O2(x, y, 4, 'gold:d8a850', set='leather:5c2410', t=9) for x, y in ((64, 150), (72, 172), (128, 172))]
        for s in (1, -1): fringed(*sorted((s * 201, s * 152)), 122, 184, 9)
        [I(q, 1.6, 'cloth:e0d4cc') for q in ('-14,128 -14,142 -6,142 -6,134 -10,134', '14,128 14,142 6,142 6,134 10,134', '0,128 0,156')]
    with form(' '.join(f'{x},.52,{-.29+abs(x)*.25:.3f}' for x in (.23, .11, 0, -.11, -.23)), ' '.join(f'{x},.42,{-.32+abs(x)*.25:.3f}' for x in (.23, .11, 0, -.11, -.23)), ' '.join(f'{x},.33,{-.33+abs(x)*.25:.3f}' for x in (.22, .1, 0, -.1, -.22)), slot='waist', on='hips', both=False, thick=.014): fringed(-50, 50, 0, 84, 15); [I(q, 1.8, 'cloth:e0d4cc') for q in ('-24,8 -24,40 -8,40 -8,20 -16,20 -16,30', '24,8 24,40 8,40 8,20 16,20 16,30')]
    with greave(off=.034, to=96, flare=[(48, .044), (66, .022), (96, .006)]): studded('boot', 52, 97, 3, 17, 6); [O(x, 92, 4, 'gold:c8a058', t=9) for x in (0,)]
    with piece('waist', 'boot', off=.012): P('~-68,84! -34,96! 0,103! 34,96! 68,84! 68,118! 50,130! 40,120! 24,132! 14,116! 0,126! -14,116! -24,132! -40,120! -50,130! -68,118!', OR, t=1.6, b=0); P('~-20,102! 20,102! 12,118! 0,122! -12,118!', 'flesh:d8a018', t=2, b=0)
    drakkari_pads('leather:845828', 'bone:c8bc9c', 'cloth:a03424', 'bone:c8b88c')

with suit('plate481', 'knight'):   # Warlord Zol'Maz: the same shoulders framed in red, a harness of bone over dark hide: ribs, jaws of teeth, skulls on the thighs, great flared cuffs
    BN, RD, VI, LE, BD, SK, DK = 'bone:988a6c', 'leather:6c1c10', 'leather:3c2070', 'leather:3c342e', 'bone:6c5c48', 'flesh:2c60b8', 'flesh:1c2c70'
    B1 = D(BN, 1.3)
    def rib(q, w=8, m=BN): I(q, w + 3, D(m, .25)); I(q, w, D(m, .75)); I(q, w * .55, m); I(q, w * .18, B1)
    def slats(q, xs, m=BN): P(q, RD, t=5, b=4); [(I(a, 6.4, 'black:1c1210'), I(a, 4.6, m), I(a, 1.4, B1)) for a in xs]
    with chest(off=.022, form=.4):
        X('torso', -6, 124, LE, t=3, b=2); [S(f'~-200,{y} -160,{y+4} -110,{y}', 6, .4, .4) for y in (30, 60, 90)]
        P2('~18,8! 34,-6! 80,-6! 96,20 88,54! 56,64 26,56! 12,36', RD, t=5, b=5); [(I2(q, 6.6, 'black:1c1210'), I2(q, 5, BN), I2(q, 1.6, B1)) for q in ('~40,-2 30,18 24,44', '~52,-4 42,20 34,52', '~63,-4 54,22 45,55', '~74,-4 66,24 56,57', '~84,0 77,26 67,55', '~92,12 87,30 77,51')]; [P2(f'~{x-2.4},{y}! {x+2.4},{y}! {x},{y+15}!', VI, t=7, b=1) for x, y in ((47, 10), (60, 28), (36, 30), (72, 12))]
        P('~-26,-6! 26,-6! 16,16 13,40 20,58! 0,72 -20,58! -13,40 -16,16', BN, t=9, b=9); P('~-24,-6! 24,-6! 14,6 0,10 -14,6', D(BN, .6), t=10, b=3); [S(q, 6, .6, .5) for q in ('~-9,10 -5,34 -13,58', '~9,10 5,34 13,58')]; [O2(5, y, 2.4, D(BN, .3), t=9.6, ry=5) for y in (24, 48)]; [P2(q, RD, t=10, b=2) for q in ('~14,40! 24,34 26,52! 18,56',)]
        [rib(f'~{-a},{y-6} -30,{y+4} 0,{y-3} 30,{y+4} {a},{y-6}', 10) for y, a in ((74, 74), (88, 80), (102, 84), (115, 88))]; P('~-7,68! 7,68! 9,122! -9,122!', BN, t=11, b=5); [I(f'~-8,{y} 0,{y+3} 8,{y}', 1.8, D(BN, .35)) for y in (76, 87, 98, 109)]
        P2('~146,-6! 188,2 184,30 170,50! 150,58 128,46! 124,20', BN, t=10, b=10); P2('~150,14! 170,12 168,34 146,42! 138,28', D(BN, .5), t=9, b=5); P2('~156,18! 166,20 160,32! 148,34', D(BN, .85), t=10, b=4); [rib(f'~{s*200},{y} {s*180},{y-5} {s*150},{y+6} {s*116},{y+3}', 9) for s in (1, -1) for y in (66, 80, 94, 108)]; [P(f'~{s*203},{y}! {s*190},{y+2}! {s*193},{y+10}! {s*203},{y+13}!', B1 if y % 28 else BN, t=12, b=4) for s in (1, -1) for y in range(0, 120, 15)]; P2('~100,-6! 124,-6! 118,14 104,16!', RD, t=6, b=4)
    with sleeves(): X('arm', -4, 60, LE, t=2, b=1); [S(q, 7, .6, .6) for q in ('~8,8 20,26 12,48', '~60,6 50,28 60,50', '~30,30 40,44 34,58')]; [I(f'{35-y*.02:.0f},{y} {40-y*.02:.0f},{y+2}', 2, 'bone:a89878') for y in range(6, 58, 6)]; [I(q, 1.6, D(LE, 1.7)) for q in ('~-70,20 -20,26 34,20 72,26', '~-70,44 -20,40 34,46 72,40')]
    with piece('chest', 'fore', off=.012): X('fore', 46, 74, LE, t=2, b=1)
    with bracers(flare=[(46, .070), (60, .052), (84, .026), (108, .010), (114, .012)]):
        X('fore', 48, 114, D(BN, .8), t=4, b=3); [(I(f'~{x},64 {x+1},82 {x},106', 5.6, 'black:1c1210'), I(f'~{x},64 {x+1},82 {x},106', 3.8, BN), I(f'~{x-.6},66 {x+.4},82 {x-.6},104', 1.2, B1)) for x in range(-70, 76, 8)]; [P(f'~{x-2},{y}! {x+2},{y}! {x},{y+18}!', VI, t=6, b=1) for x, y in ((-58, 68), (-26, 80), (6, 66), (30, 84), (62, 70))]
        zig(58, 12, BN, 9, -76, 76, 7, 4, t=8); P('-76,48! 0,45! 37,50! 76,48! 76,59! 37,62! 0,57! -76,59!', RD, t=9, b=5); scr(-72, 48, 72, 58, RD, 24, 3); [rib(f'~-74,{y} -30,{y+3} 20,{y-1} 74,{y+2}', 7, D(BN, .6)) for y in (78, 94)]; X('fore', 106, 114, RD, t=8, b=4)
    with gloves(off=.016): X('hand', 98, 142, RD, t=3, b=2); X('hand', 136, 173, DK, t=1.4, b=1); [P(f'~{x-7},106! {x+7},106! {x+6},146! {x},150! {x-6},146!', BN if i % 2 else D(BN, .8), t=6, b=4) for i, x in enumerate((8, 27, 46, 65))]; [I(f'{x-6},{y} {x+6},{y}', 1.8, RD) for x in (8, 27, 46, 65) for y in (122, 134)]; [P(f'{x-8},138! {x+8},138! {x},150!', RD, t=3, b=1) for x in range(-66, 0, 16)]; None
    with belt(off=.040):
        X('belt', 106, 132, RD, t=5, b=4); [(P(f'~{x-4},{110}! {x+4},{110}! {x+2.6},{118}! {x},{121}! {x-2.6},{118}!', BN if i % 2 else B1, t=8, b=3, dome=True), P(f'~{x+1},{129}! {x+8},{129}! {x+7},{122}! {x+4.5},{119}! {x+2},{122}!', D(BN, .85), t=7, b=3, dome=True)) for i, x in enumerate(range(-198, 200, 9))]; I('-200,107.6 200,107.6', 2, D(RD, 1.5)); [P(f'{x-2},112! {x+2},112! {x},128!', VI, t=9, b=1) for x in (-150, -96, -54, 54, 96, 150)]
    with hips(off=.018, form=.4):
        X('torso', 118, 178, D(LE, .9), t=2, b=1)
        for x0, n in ((0, 1), (200, 1), (-200, 1)): P(f'~{x0-44},120! {x0+44},120! {x0+36},146 {x0+10},176! {x0-10},176! {x0-36},146', RD, t=5, b=5); [(I(f'~{x0+k*8},122 {x0+k*6.4:.0f},142 {x0+k*4:.0f},{170-abs(k)*5}', 6.6, 'black:1c1210'), I(f'~{x0+k*8},122 {x0+k*6.4:.0f},142 {x0+k*4:.0f},{168-abs(k)*5}', 4.8, BN), I(f'~{x0+k*8-.8},123 {x0+k*6.4-.8:.0f},142 {x0+k*4-.8:.0f},{160-abs(k)*5}', 1.4, B1)) for k in range(-4, 5)]
        P2('~70,122! 130,122! 134,178! 66,178!', RD, t=5, b=5); [(I2(f'~{x},126 {x+4},150 {x},178', 6.6, 'black:1c1210'), I2(f'~{x},126 {x+4},150 {x},178', 4.8, BN)) for x in range(78, 128, 9)]; [P2(f'~{x-3},{y}! {x+3},{y}! {x},{y+20}!', VI, t=8, b=1) for x, y in ((86, 132), (105, 148), (118, 130))]
    with legs(off=.018):
        X('leg', -4, 90, LE, t=2, b=1); P('~28,-4! 68,-4! 68,62! 48,68! 34,40', RD, t=5, b=5); P('~-68,-4! -44,-4! -46,40 -58,62! -68,60!', RD, t=5, b=5); [(I(f'~{x},{y} {x+12},{y+4}', 6, 'black:1c1210'), I(f'~{x},{y} {x+12},{y+4}', 4.4, BN)) for x in (40, 54, -66, -56) for y in range(4, 56, 8)]; [P(f'~{x-3},{y}! {x+3},{y}! {x},{y+16}!', VI, t=7, b=1) for x, y in ((48, 14), (60, 34))]
        skull(-2, 30, 1.55, BN, t=9); [S(q, 5, .5, .5) for q in ('~-16,8 -10,22', '~12,8 8,22')]
    limbs(SK, DK, arm=False, fore=False, hand=False, leg=False)
    with greave(off=.034, y0=50, to=98, back=.55, flare=[(46, .040), (62, .030), (84, .008), (100, .018)]):
        X('boot', 48, 99, D(BN, .85), t=5, b=4); P('-68,46! -34,50! 0,42! 34,50! 68,46! 68,57! 34,61! 0,54! -34,61! -68,57!', BN, t=10, b=6); [P(f'~{x-4},{y}! {x+4},{y}! {x+1},{y+h*.6:.0f} {x},{y+h}! {x-2},{y+h*.5:.0f}', c, t=8, b=1) for x, y, h, c in ((-8, 58, 16, RD), (10, 57, 20, RD), (0, 70, 16, VI), (-30, 62, 18, RD), (30, 62, 18, VI), (48, 60, 18, RD), (-50, 60, 16, VI))]; [S(q, 7, .6, .6) for q in ('~-24,60 -18,78 -24,96', '~24,60 18,78 24,96', '~-50,62 -44,80 -50,96', '~50,62 44,80 50,96')]; scr(-64, 58, 64, 94, BN, 40, 6, 9, 1.4); P('-68,92! 0,90! 68,92! 68,100! 0,99! -68,100!', D(BN, .9), t=9, b=4)
    drakkari_pads('leather:7c2410', 'bone:a8a098', 'cloth:3c2080', 'bone:c8bc9c')

# ── The wolf cultist and the Orc captain ────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather484', 'rogue'):   # Vladek: tattoos over breast, back and arms, the head of a black wolf, a tusked hide on one shoulder and spiked steel on fleece on the other, dark breeches sewn with diamonds
    SK, TA, QU, FU, DI, BK, ST, WF = 'flesh:c49c74', 'flesh:4c3420', 'leather:222c36', 'leather:7c6c48', 'leather:7c6870', 'leather:241e1e', 'steel:a8a8ac', 'leather:34262f'
    t2 = lambda q, w=3: [I(neg(q) if s else q, w, TA) for s in (0, 1)]
    with torso_skin(SK, 130):
        [t2(q, w) for q, w in (('~4,30 12,20 10,10 3,14', 2.6), ('~6,34 22,30 40,22 56,26 62,38 50,46', 4), ('~8,40 26,38 42,32 52,36', 3), ('~10,46 28,46 44,42', 3), ('~5,28 7,56 4,80 9,108', 3), ('~14,56 30,50 50,54 62,66', 4), ('~12,64 26,58 44,62 58,74', 3), ('~12,72 24,67 40,71 54,84', 3), ('~24,80 36,78 46,88 36,96 28,90', 3.4), ('~10,86 22,100 40,104 58,96', 4), ('~8,96 20,109 42,114 62,106', 3.4), ('~6,106 16,118 40,122', 3))]; [t2(f'{x},{22+abs(x-40)*.16:.0f} {x+3},{33+abs(x-40)*.1:.0f}', 4.4) for x in (22, 30, 38, 46, 54)]; [t2(f'{x},{52+abs(x-34)*.2:.0f} {x+2},{66+abs(x-34)*.1:.0f}', 2.8) for x in (20, 28, 36, 44, 52)]
        [I(' '.join(f'{(200-r*1.35*math.sin(a) if s else -200+r*1.35*math.sin(a)):.1f},{58-r*math.cos(a):.1f}' for a in np.linspace(0, 1.75, 9)), 1.6, TA) for r in (24, 33, 42, 52) for s in (0, 1)]; [I(' '.join(f'{(200-r*1.35*math.sin(a) if s else -200+r*1.35*math.sin(a)):.1f},{58-r*math.cos(a):.1f}' for r in (r0, r0 + 6.4)), 5, TA) for r0 in (25.6, 34.8, 44) for a in np.arange(.08, 1.75, 6.6 / r0) for s in (0, 1)]
        [t2(q, w) for q, w in (('~198,22 192,40 198,58', 4), ('~196,60 184,54 172,60 172,72 182,76 188,68', 4), ('~198,72 190,84 176,86 164,78', 4), ('~198,84 188,96 172,98 158,88', 3.4), ('~198,96 186,108 172,108', 3.4), ('~150,64 142,78 148,94 160,100', 4), ('~140,58 130,76 138,98', 3), ('~198,108 190,118 176,120 168,112 176,106', 3.4))]
    limbs(SK, SK, leg=False, foot=False, hand=False, fur=0)
    with piece('wrists', 'arm', off=.008, rise=.3):
        X('arm', 14, 60, SK, t=1, b=1); [I(q, w, TA) for q, w in (('~-73,54 -30,57 20,54 73,57', 5), ('~10,24 22,20 34,26 30,36 18,36 14,46 26,52', 5), ('~64,24 52,20 42,28 48,38 60,38 64,48 50,52', 5), ('~36,18 37,50', 4), ('~26,42 37,38 48,43', 4), ('~-12,22 -26,28 -18,40 -32,50', 5), ('~-64,24 -50,30 -58,42 -44,50', 5), ('~-73,20 -40,17 0,20 37,16 73,20', 4), ('~4,30 -4,42 6,50', 4))]; [P(f'~{x-4},{y}! {x},{y-6}! {x+4},{y}! {x},{y+6}!', TA, t=1.4, b=0) for x, y in ((37, 30), (0, 38), (-38, 38), (70, 34), (20, 44), (55, 45))]
    with belt(off=.040):
        X('belt', 111, 134, BK, t=6, b=4); [I(f'-200,{y} 200,{y}', 1.8, D(BK, 2)) for y in (112.6, 132)]; [O(x, y, 2.7, 'steel:a0a4b0', set='black:0c0a0a', t=9) for x in list(range(-194, -26, 14)) + list(range(28, 200, 14)) for y in (117, 128)]; P('~-23,108! 23,108! 24,137! -24,137!', 'silver:b8b4b8', t=11, b=5); P('~-12,115! 12,115! 9,121 13,130! -13,130! -9,121', 'black:14100e', t=11.4, b=1); P('~-6,119! 14,119! 14,125! -6,125!', 'silver:d0ccd0', t=12.4, b=2); I('-20,110 20,110', 1.6, 'silver:f0f0f4')
    def dia(x, y, r=6, m=DI): P(f'{x},{y-r*1.5:.1f} {x+r},{y} {x},{y+r*1.5:.1f} {x-r},{y}', D(QU, .4), t=6, b=1); P(f'{x},{y-r*1.2:.1f} {x+r*.78:.1f},{y} {x},{y+r*1.2:.1f} {x-r*.78:.1f},{y}', m, t=8, b=3); I(f'{x-r*.6:.1f},{y-1} {x},{y-r:.1f}', 1, D(m, 1.6))
    def quilt(w, x0, x1, y0, y1, sx=15, sy=10): [S(q, 4, .6, .55) for j, y in enumerate(np.arange(y0, y1, sy)) for x in np.arange(x0 + (j % 2) * sx / 2, x1, sx) for q in (f'~{x:.0f},{y:.0f} {x+sx*.5:.0f},{y+sy*.55:.0f} {x+sx:.0f},{y:.0f}',)]
    def tufts(qs, m=FU): [(P(f'~{x-3.4},{y}! {x+3.4},{y}! {x+dx+1},{y+h*.6:.0f} {x+dx*1.4:.0f},{y+h}! {x+dx-2},{y+h*.5:.0f}', D(m, .75 + .5 * (i % 2)), t=4 + i % 2, b=2)) for i, (x, y, h, dx) in enumerate(qs)]
    def cross_(x, y0, y1): [(I(f'{x-6},{y} {x+6},{y+3.6}', 2, 'leather:0c0c10'), I(f'{x-5},{y+.4} {x+5},{y+3.4}', 1.4, 'leather:8c6c64')) for y in np.arange(y0, y1, 6)]; I(f'{x},{y0} {x},{y1}', 1.4, 'black:0a0a0c')
    with hips(off=.014):
        X('torso', 118, 178, QU, t=3, b=1); quilt('torso', -200, 200, 126, 178, 20, 11); P('~-30,126! 30,126! 14,160 0,176! -14,160', D(QU, 1.35), t=6, b=5); [I(f'{x},130 {x*.4:.0f},164', 1.4, D(QU, .5)) for x in (-18, -9, 0, 9, 18)]; tufts([(s * (34 - i * 3.2), 128 + i * 7, 13, s * 3) for s in (1, -1) for i in range(6)]); tufts([(s * (168 + i * 4.6), 128 + i * 7, 13, -s * 3) for s in (1, -1) for i in range(6)]); tufts([(s * x, 160 + abs(x - 100) * .1, 14, 1) for s in (1, -1) for x in range(62, 144, 9)]); [P(f'~{s*x-4},130! {s*x+4},130! {s*x+4},142! {s*x-4},142!', 'leather:7c5450', t=8, b=3) for s, x in ((1, 200), (-1, 200), (1, 0))]
    with legs(off=.016):
        X('leg', -4, 90, QU, t=3, b=1); quilt('leg', -66, 66, 0, 84, 16, 10); tufts([(x, -3 + abs(x + 4) * .1, 13, 1) for x in range(-62, 66, 8)]); [dia(x, y, 6) for x, y in ((10, 14), (20, 28), (10, 42), (-26, 14), (-32, 32), (54, 16), (46, 34), (56, 48), (-52, 20), (-56, 42))]; cross_(-8, 8, 48); cross_(38, 6, 40); tufts([(x, 54, 11, 0) for x in range(-62, 66, 9) if abs(x) > 22])
        P('~-20,50! 0,44 20,50! 24,66 16,82! 0,86 -16,82! -24,66', D(QU, 1.4), t=9, b=7, dome=True); [S(q, 4, .6, .5) for q in ('~-20,56 0,50 20,56', '~-18,76 0,80 18,76')]; dia(0, 66, 7)
    with boots(off=.024, flare=[(44, .036), (60, .026), (90, .004), (156, 0)]):
        X('boot', 48, 106, D(QU, 1.1), t=5, b=3); P('-68,45! 0,42! 68,45! 68,54! 0,51! -68,54!', D(QU, 1.5), t=9, b=4); I('-68,46 0,43.4 68,46', 1.4, D(QU, 2.6)); [S(f'~{x},56 {x*.9:.0f},76 {x*.95:.0f},100', 6, .7, .6) for x in (-54, -30, 30, 54)]; [dia(x, y, 6.6) for x, y in ((-10, 66), (10, 66), (0, 82), (-46, 66), (46, 66), (-40, 82), (40, 82), (66, 74), (-66, 74))]
        X('boot', 104, 156, D(QU, .9), t=3, b=2); quilt('boot', -66, 66, 114, 154, 16, 9); tufts([(x, 101, 13, 0) for x in range(-64, 68, 7)])
    # the hide with its tusks, on his right shoulder
    lean = lambda rows: tilt([q.replace(',', ',') for q in rows], 24, 4)
    HI, FE = 'leather:5c4024', 'cloth:8c887c'; PR = dict(slot='shoulders', on='pad.r', both=False)
    with form(*lean(' '.join(f'{o-abs(z)*k:.3f},{u-abs(z)*.30:.3f},{z*(1+.1*i)}' for z in (.29, .15, 0, -.15, -.29)) for i, (o, u, k) in enumerate(((.15, 1.44, 0), (.28, 1.47, .02), (.44, 1.38, .06), (.55, 1.20, .10), (.57, 1.00, .12)))), thick=.03, step=(12, 11), rise=.6, **PR):
        P('~-50,0! 0,-3 50,0! 52,40 46,66 30,78 0,82 -30,78 -46,66 -52,40', FE, t=5, b=6, pat=('fur', 5)); P('~-40,8! 0,6 40,8! 41,40 34,60 20,69 0,71 -20,69 -34,60 -41,40', HI, t=8, b=6); scr(-36, 10, 36, 66, HI, 50, 9, 9, 1.2); [S(q, 7, .5, .45) for q in ('~-26,12 -20,36 -26,58', '~26,12 20,36 26,58', '~0,10 4,30')]; [cord(f'~{x*1.02:.0f},{y} {x*.86:.0f},{y-1}', 'cloth:b0a48c', 2) for x, y in ((-41, 20), (-41, 36), (-37, 52), (41, 20), (41, 36), (37, 52))]
    for z in (.10, -.09):
        horn(lean([f'0.30,1.62,{z*.8:.3f} 0.40,1.52,{z*.9:.3f} 0.47,1.44,{z:.3f}'])[0], [.052, .060, .062], 'leather:7c5834', sides=7, **PR); horn(lean([f'0.40,1.52,{z*.9:.3f} 0.50,1.40,{z*1.05:.3f} 0.57,1.29,{z*1.15:.3f}'])[0], [.070, .080, .066], 'leather:241a18', sides=7, **PR); horn(lean([f'0.55,1.32,{z*1.1:.3f} 0.64,1.16,{z*1.3:.3f} 0.70,1.00,{z*1.6:.3f} 0.73,0.82,{z*1.9:.3f}'])[0], [.058, .050, .030, .002], 'horn:3c2418', sides=7, **PR)
        [horn(lean([f'{0.42+k*.09:.3f},{1.53-k*.11:.3f},{z*.95+.06:.3f} {0.45+k*.09:.3f},{1.56-k*.11:.3f},{z*.95+.10:.3f}'])[0], [.016, .001], ST, sides=5, **PR) for k in (0, 1)]
    # spiked steel and dark claws over fleece, on his left
    PL = dict(slot='shoulders', on='pad', both=False); MA, FL = 'leather:4c2830', 'cloth:a89c70'
    with form(*lean(' '.join(f'{o-abs(z)*.06:.3f},{u-abs(z)*.22:.3f},{z}' for z in (.27, .14, 0, -.14, -.27)) for o, u in ((.16, 1.42), (.30, 1.42), (.45, 1.30), (.55, 1.10))), thick=.03, step=(12, 11), rise=.7, **PL): P('~-50,0! 50,0! 52,60! 44,70! 40,62! 32,78! 26,68! 16,84! 8,72! -2,84! -10,72! -20,82! -28,68! -36,78! -42,62! -52,66!', FL, t=6, b=5, pat=('fur', 9)); g = np.random.default_rng(8); hairy([f'{x:.0f},{y:.0f} {x+g.uniform(-3,3):.0f},{y+9:.0f}' for x, y in zip(g.uniform(-46, 46, 70), g.uniform(2, 64, 70))], FL, 1.5)
    with form(*lean(' '.join(f'{o-abs(z)*.10:.3f},{u-abs(z)*.16:.3f},{z}' for z in (.21, .1, 0, -.1, -.21)) for o, u in ((.30, 1.49), (.42, 1.45), (.54, 1.34), (.64, 1.16))), thick=.035, step=(12, 11), rise=.8, **PL):
        for i, (y, h) in enumerate(((0, 40), (24, 34), (46, 38))): P(f'~-50,{y}! 50,{y}! 52,{y+h*.6:.0f}! 38,{y+h*.7:.0f} 30,{y+h}! 20,{y+h*.66:.0f} 6,{y+h*.72:.0f} 0,{y+h+2}! -6,{y+h*.72:.0f} -20,{y+h*.66:.0f} -30,{y+h}! -38,{y+h*.7:.0f} -52,{y+h*.6:.0f}!', D(MA, 1.15 - .12 * i), t=11 - i * 2.5, b=6) if False else None
        for y, h, t_, k in ((46, 38, 5, .85), (22, 36, 8, 1), (0, 32, 11, 1.2)): P(f'~-50,{y}! 50,{y}! 52,{y+h*.6:.0f}! 38,{y+h*.7:.0f} 30,{y+h}! 20,{y+h*.66:.0f} 6,{y+h*.72:.0f} 0,{y+h+2}! -6,{y+h*.72:.0f} -20,{y+h*.66:.0f} -30,{y+h}! -38,{y+h*.7:.0f} -52,{y+h*.6:.0f}!', D(MA, k), t=t_, b=6); I(f'~-50,{y+h*.56:.0f} -30,{y+h*.9:.0f} -14,{y+h*.62:.0f} 0,{y+h*.9:.0f} 14,{y+h*.62:.0f} 30,{y+h*.9:.0f} 50,{y+h*.56:.0f}', 1.4, D(MA, 2)); scr(-46, y + 2, 46, y + 18, MA, 14, 3)
    with form(*lean(' '.join(f'{o},{u-abs(z)*.10:.3f},{z}' for z in (.17, 0, -.15)) for o, u in ((.17, 1.52), (.26, 1.53), (.36, 1.51))), thick=.04, step=(14, 14), rise=.7, **PL): SV = 'silver:a894b0'; P('-50,0! 50,0! 50,80! -50,80!', SV, t=6, b=6); I('-44,6 44,6 44,74 -44,74 -44,6', 2, 'silver:e0d0e8'); pyr(0, 40, 15, 20, 'steel:7c747c'); [O(x, y, 5, 'silver:d8c8e0', t=9, set='steel:443c4c') for x in (-36, 36) for y in (14, 66)]
    [horn(lean([f'{o},{u},{z} {o+.05},{u+.13},{z*1.15:.3f}'])[0], [.034, .001], ST, sides=6, **PL) for o, u, z in ((.44, 1.45, .12), (.46, 1.46, -.10), (.58, 1.31, 0), (.54, 1.33, .15), (.54, 1.33, -.15))]
    # the wolf's head
    with helm(off=.030, flare=[(0, .02), (100, .012), (200, .02), (250, .05)]):
        X('head', -4, 96, WF, t=3, b=3, pat=('fur', 9)); P2('~62,90! 296,90! 296,184! 200,190! 124,188! 112,170 96,150! 74,120', WF, t=3, b=3, pat=('fur', 9)); g = np.random.default_rng(21); [P2(f'~{x-7},{y}! {x+7},{y}! {x+2},{y+h*.6:.0f} {x-1},{y+h}! {x-4},{y+h*.5:.0f}', D(WF, g.uniform(.7, 1.6)), t=4 + i % 2, b=2) for i, (x, y, h) in enumerate([(x, 176 + (i % 2) * 6, 26 + (i * 7) % 14) for i, x in enumerate(range(112, 296, 11))] + [(78, 116, 26), (88, 134, 28), (100, 156, 32), (110, 180, 34)])]
        hairy([f'{x:.0f},{y:.0f} {x*1.02:.0f},{y+14:.0f}' for x, y in zip(g.uniform(-280, 280, 170), g.uniform(4, 200, 170)) if abs(x) > 116 or y < 76], WF, 1.7, 1.3)
    rw = lambda u, z, w, dr: ' '.join(f'{x*w:.3f},{u-dr*abs(x)**1.8:.3f},{z-abs(x)*.05:.3f}' for x in (-1, -.66, -.33, 0, .33, .66, 1))
    with form(rw(2.05, .26, .30, .16), rw(1.97, .44, .30, .22), rw(1.86, .58, .22, .20), rw(1.82, .72, .15, .15), rw(1.75, .78, .11, .09), both=False, thick=.05, step=(8, 8), rise=.9, **HEA):
        P('~-50,-4! 50,-4! 51,40 50,70! 40,82! 0,84 -40,82! -50,70! -51,40', WF, t=5, b=6, pat=('fur', 8)); P('~-14,20! 0,14 14,20! 18,60! 12,68 -12,68 -18,60!', D(WF, 1.35), t=8, b=7); P('~-20,66! 0,62 20,66! 22,76 10,83! -10,83! -22,76', 'black:141014', t=12, b=6); [O2(9, 75, 3, 'black:040304', t=13) for _ in (0,)]
        [I2(f'~{16},{y} {30},{y-4} {46},{y+2}', 2.2, D(WF, .4)) for y in (46, 53, 60)]; [I2(f'~{17},{y+2} {30},{y-2} {45},{y+4}', 1.2, D(WF, 1.9)) for y in (46, 53, 60)]; P2('~8,22! 22,20 38,28! 34,38 18,38!', 'black:0c080a', t=8, b=2); P2('~13,26! 22,24 33,30! 28,35 18,34!', 'glow:f03010', t=9, b=1); O2(23, 30, 2.6, 'glow:ffc040', t=10); P2('~4,14! 22,12 42,24! 40,28 22,18 8,23!', D(WF, 1.5), t=12, b=4); I('~-46,72 -34,80', 2, 'leather:8c2c34'); I('~46,72 34,80', 2, 'leather:8c2c34')
    for x, u, z, l, r in ((.105, 1.68, .75, .19, .024), (.175, 1.66, .60, .09, .016), (.20, 1.66, .53, .08, .015), (.225, 1.68, .46, .08, .015), (.25, 1.72, .40, .11, .017)): horn(f'{x},{u+.03},{z} {x*1.03:.3f},{u-l*.5:.3f},{z+.02} {x},{u-l:.3f},{z+.005}', [r, r * .8, .001], 'bone:d8ccb0', slot='head', on='head', sides=6)
    [horn(f'{x},{1.70},{.79} {x},{1.62},{.79}', [.013, .001], 'bone:d8ccb0', slot='head', on='head', both=False, sides=5) for x in (-.06, -.03, 0, .03, .06)]
    with form('0.10,2.00,0.16 0.20,1.98,0.22 0.33,1.90,0.12', '0.16,2.14,0.13 0.25,2.13,0.17 0.36,2.08,0.09', '0.25,2.23,0.10 0.30,2.23,0.12 0.35,2.21,0.08', '0.325,2.33,0.06 0.33,2.33,0.06 0.335,2.33,0.06', thick=.035, step=(10, 10), rise=.6, **HEA): P('-50,-4! 50,-4! 50,80! 0,86! -50,80!', WF, t=5, b=5, pat=('fur', 7)); P('~-28,10! 26,10! 22,48 0,78! -24,48', 'leather:4c3038', t=3, b=5); hairy([f'~{x},{10} {x*.8:.0f},{34} {x*.5:.0f},{54}' for x in (-20, -10, 0, 10, 20)], 'leather:4c3038', 1.6)

with suit('plate483', 'knight'):   # Captain Zorna: the Horde's tabard in blood red on cream, fur and white piping over maroon hide, a blue-grey cloak, a red cocked hat with skull and bones
    RD, MR, CR, FU, WH, GN, SC, SH, CK, IR = 'cloth:8c1010', 'leather:541c20', 'cloth:d8d0b8', 'cloth:a89c94', 'cloth:d8d0c8', 'flesh:58902c', 'leather:3c4038', 'leather:4c4c44', 'cloth:48606e', 'leather:2c2628'
    def pipe(q, w=2.6): I(q, w + 2, 'black:1c0c0c'); I(q, w, WH); I(q, w * .4, 'cloth:ffffff')
    def pipe2(q, w=2.6): pipe(q, w); pipe(neg(q), w)
    def scales(w, x0, x1, y0, y1, m, sx=12, sy=8): [(P(f'~{x-sx*.56:.1f},{y-2}! {x+sx*.56:.1f},{y-2}! {x+sx*.4:.1f},{y+sy*.7:.1f} {x:.1f},{y+sy*1.15:.1f}! {x-sx*.4:.1f},{y+sy*.7:.1f}', D(m, .85 + .3 * ((i + j) % 2)), t=6 - j * .02, b=2.6)) for j, y in reversed(list(enumerate(np.arange(y0, y1, sy)))) for i, x in enumerate(np.arange(x0 + (j % 2) * sx / 2, x1, sx))]
    with chest(off=.024, form=.5):
        X('torso', -6, 124, RD, t=3, b=2); P2('~66,8! 82,-4! 124,-4! 118,40 112,80 116,124! 66,124! 62,80 72,50', MR, t=4, b=3); P2('~56,-6! 72,-6! 68,24! 76,30! 66,48! 72,60! 62,76! 68,90! 60,104! 64,124! 52,124! 48,100 54,70 58,40! 50,30', CR, t=5, b=3); hairy([f'{s*(58+3*math.sin(y)):.0f},{y} {s*(60+3*math.sin(y)):.0f},{y+7}' for s in (1, -1) for y in range(0, 120, 9)], CR, 1.5)
        P('~-50,-8! 50,-8! 40,6 20,15 0,18 -20,15 -40,6', FU, t=9, b=6, pat=('fur', 6)); P('~-36,-8! 36,-8! 22,5 0,9 -22,5', 'black:241414', t=8, b=2)
        at = lambda q, k=0: ' '.join(('~' if p[0] == '~' else '') + (lambda a, b: f'{float(a)*3.5:.1f},{60+float(b.rstrip("!"))*3.7:.1f}' + '!' * b.endswith('!'))(*p.lstrip('~').split(',')) for p in q.split())
        for k, c, t in ((.55, 'black:3c0808', 6), (0, CR, 8)):   # the Horde's sign: a ring open at its foot, hooks at its top, a drop hung in it, ragged flames of cloth down either side
            for g in (lambda q: q, neg):
                P(g(at(f'~{1.6-k},{8.6+k}! {4.6+k},{7+k} {7+k},{2.4} {6.4+k},{-3.6-k} {3},{-6.6-k} {1-k},{-6.6-k}! {1.6-k},{-4.6+k} {3.6-k},{-3.2} {4.6-k},{0} {3.8-k},{3.6} {1.6-k},{5.4}!')), c, t=t, b=3)
                P(g(at(f'~{5},{-6-k}! {8.4+k},{-9.4-k}! {8+k},{-6} {11+k},{-7.6-k}! {9.6+k},{-3.4} {12+k},{-2.4}! {9.4+k},{.6} {10.4+k},{4+k}! {8+k},{4.4+k} {7.4+k},{8+k}! {6.6},{4} {8-k},{0} {7-k},{-4}!')), c, t=t, b=2.6); P(g(at(f'~{2-k},{9.6-k}! {4.6+k},{8.8-k}! {4+k},{11} {2.4},{13.6+k}! {1.8-k},{11.6}!')), c, t=t, b=2)
            P(at(f'~0,{-3.8-k} {2.2+k},{-.4} {1+k},2! {1.3+k},{12.6+k}! {-1.3-k},{12.6+k}! {-1-k},2! {-2.2-k},{-.4}'), c, t=t, b=2.4)
        P2('~120,-6! 202,-6! 202,124! 116,124! 112,80 118,40', RD, t=3.6, b=2); P2('~118,-6! 132,-6! 126,40! 132,60! 124,90! 130,124! 116,124! 112,80 118,40', CR, t=5, b=3); [S2(q, 7, .5, .45) for q in ('~30,100 34,112 28,124', '~180,10 176,60 182,120', '~150,10 154,60 148,118')]; [S(q, 7, .4, .4) for q in ('~-40,64 -30,72 -10,70', '~40,64 30,72 10,70')]
    with sleeves(off=.016): X('arm', -4, 60, D(MR, 1.35), t=2, b=1); [(P(f'~-74,{y}! 0,{y+2}! 37,{y-1}! 74,{y}! 74,{y+7}! 37,{y+6}! 0,{y+9}! -74,{y+7}!', 'cloth:7c1c1c', t=5, b=3.4), I(f'~-73,{y+1} 0,{y+3} 37,{y} 73,{y+1}', 1.2, 'cloth:b84440')) for y in (26, 35, 44, 53)]; [S(q, 7, .4, .4) for q in ('~12,4 24,14 16,24', '~60,4 50,14 58,24')]
    with bracers(off=.022, flare=[(46, .048), (62, .034), (84, .010), (112, .012)]):
        X('fore', 50, 114, MR, t=4, b=3); scales('fore', 0, 76, 74, 84, SC, 13, 7); scales('fore', -70, -4, 70, 92, SC, 13, 7); P('~-2,60! 76,60! 74,72! 37,82! 0,72!', D(MR, 1.15), t=7, b=4); P('~2,90! 37,96! 72,90! 74,106! 0,106!', D(MR, 1.15), t=7, b=4); [pipe(q) for q in ('~4,64 20,64 30,72 22,78 16,72', '~70,64 56,64 46,72 54,78 60,72', '~2,88 20,90 37,98 54,90 72,88', '~-70,66 -40,72 -8,66', '~-70,96 -40,90 -8,96', '~8,102 24,100 30,104')]; furband('fore', 48, 57, FU, 5, 30, 4, t=8); furband('fore', 107, 113, FU, 5, 28, 6, t=8)
    with gloves(off=.014): X('hand', 98, 173, GN, t=1.4, b=1); X('hand', 98, 126, MR, t=4, b=3); P('~4,122! 72,122! 70,134! 60,130! 54,138! 45,131! 37,139! 28,131! 20,138! 13,130! 5,134!', MR, t=4, b=3); furband('hand', 100, 106, FU, 4, 28, 9, t=6); scales('hand', 8, 70, 112, 124, SC, 13, 7); pipe('~6,110 20,114 37,108 54,114 68,110'); [S(f'~{x},138 {x},172', 4, .55, .3) for x in (15, 37, 59)]; [Z(f'~{x-6},140 {x+6},140 {x+5},150 {x-5},150', 1.25, 4) for x in (5, 26, 48, 68)]
    with belt(off=.040): X('belt', 116, 133, D(MR, 1.15), t=5, b=4); furband('belt', 108, 117, FU, 4, 66, 7, t=8); [(P(f'~{x-7},119! {x+7},119! {x+7},130! {x-7},130!', D(MR, .7), t=7, b=3), O(x, 124.5, 3.4, 'steel:98948c', set='black:140c0c', t=9)) for x in (-180, -120, -62, 62, 120, 180)]; [I(f'~-200,{y} -100,{y+1} 0,{y} 100,{y+1} 200,{y}', 1.4, 'black:240c0c') for y in (121, 129)]; [P(f'~{x-3},122! {x+3},122! {x},128!', D(MR, .4), t=6, b=1) for x in range(-40, 50, 16)]
    with hips(off=.016, form=.4): X('torso', 118, 178, MR, t=3, b=2); [dot(x, y) for s in (1, -1) for x, y in ()] if False else None; P2('~30,122! 40,122! 76,140 116,132 160,146! 160,154! 116,142 76,150 34,134!', FU, t=6, b=3, pat=('fur', 6)); [P2(f'{x},{y-4} {x+3},{y} {x},{y+4} {x-3},{y}', WH, t=7, b=1) for x, y in ((70, 162), (84, 166), (98, 164), (112, 166), (126, 162), (90, 130), (110, 126), (140, 134))]; [S2(q, 7, .6, .5) for q in ('~50,150 60,166 54,178', '~170,150 166,166 174,178')]
    with legs(off=.014):
        X('leg', -4, 90, SC, t=2, b=1); scales('leg', -64, 68, 34, 58, SC, 13, 8); P('~-68,-4! 68,-4! 68,22! 30,34! 0,24 -30,34! -68,22!', MR, t=6, b=4); P('~-68,20! -30,31! 0,22 30,31! 68,20! 68,29! 30,42! 0,32 -30,42! -68,29!', FU, t=8, b=3, pat=('fur', 6)); [P(f'{x},{y-4} {x+3},{y} {x},{y+4} {x-3},{y}', WH, t=8, b=1) for x, y in ((38, 4), (48, 10), (58, 14), (-40, 6), (-52, 12))]
    with boots(off=.022, flare=[(44, .026), (62, .022), (84, .006), (156, 0)]):
        X('boot', 48, 100, MR, t=4, b=3); P('-68,48! 0,42! 68,48! 68,56! 0,50! -68,56!', FU, t=8, b=3, pat=('fur', 5)); [pipe(q, 3) for q in ('~30,54 36,70 28,84 34,98', '~-56,54 -44,62 -50,72', '~60,56 52,68 58,78')]; [P(f'~{x-2},58! {x+2},58! {x+1},68! {x-1},68!', 'black:1c0a0a', t=6, b=1) for x in (-34, -18, 0, 16, 48, -60)]; [S(q, 8, .5, .5) for q in ('~-16,62 -10,80 -14,98', '~14,62 10,80 14,98', '~-46,70 -40,86 -46,98')]; furband('boot', 96, 101, FU, 4, 26, 7, t=7)
        X('boot', 103, 157, SH, t=4, b=3); P('~-48,136! 0,128 48,136! 50,157! -50,157!', D(SH, 1.2), t=6, b=4); [S(q, 6, .5, .5) for q in ('~-30,110 0,116 30,110', '~-34,122 0,126 34,122')]; I('~-48,136 0,128 48,136', 1.8, D(SH, .5)); I('-66,154 66,154', 3, D(SH, .5)); I('~-44,142 0,134 44,142', 1.2, 'cloth:b0a890')
    for s in (1, -1):   # the tabard's flaps, before and behind
        X_ = [x * s for x in (-.19, -.10, 0, .10, .19)]
        with form(*(' '.join(f'{x*k:.3f},{u},{s*(z-abs(x)*.22):.3f}' for x in X_) for u, z, k in ((.62, .30, .92), (.46, .345, .98), (.30, .375, 1.04), (.13, .40, 1.1))), slot='chest', on='hips', both=False, thick=.018, step=(14, 13)):
            P('-50,-4! 50,-4! 50,81! 0,84! -50,81!', RD, t=4, b=2); [S(q, 8, .5, .5) for q in ('~-20,2 -16,40 -22,80', '~18,2 22,40 16,80', '~0,20 3,50 -2,82')]; P2('~51,-4! 38,-4! 34,8! 39,16! 33,28! 38,38! 32,50! 37,60! 33,72! 36,82! 51,81!', CR, t=6, b=3); hairy([f'{q*(43+(y%3)*2)},{y} {q*(42+(y%4))},{y+7}' for q in (1, -1) for y in range(0, 76, 6)], CR, 1.4); [I(f'~-32,{y} 0,{y+3} 32,{y}', 1.6, D(RD, .6)) for y in (6, 11)]
    R = []
    for t in (0, .25, .5, .75, 1): w = .25 + .20 * t ** .8; R.append(' '.join(f'{x*w:.3f},{1.36-.98*t-.03*(1-t)*abs(x):.3f},{-.29-.25*t**.7+.07*x*x*(1-t*.6)+.022*t*math.cos(x*8.5):.3f}' for x in np.linspace(1, -1, 13)))
    with form(*R, slot='chest', on='chest', both=False, thick=.02, step=(11, 12), rise=.4):
        P('-50,-4! 50,-4! 50,82! -50,82!', CK, t=3, b=2); [S2(q, 7, .28, .28) for q in ('~6,10 8,40 9,76', '~18,10 22,44 24,78', '~30,8 36,44 38,78')]; P2('~44,-4! 51,-4! 51,84! 0,84! 0,75! 44,75!', 'cloth:1c1a20', t=5, b=2); I2('45,0 45,74 0,74', 1.2, 'cloth:5c6c78'); I('-50,79 50,79', 1.2, 'cloth:5c5458')
        P('~-51,-4! 51,-4! 50,18! 44,14! 38,30! 30,24! 25,38! 17,32! 12,48! 5,40! 0,54! -5,40! -12,48! -17,32! -25,38! -30,24! -38,30! -44,14! -50,18!', 'leather:4c4448', t=8, b=6, pat=('fur', 10)); hairy([f'~{x},{y} {x*.9:.0f},{y+8} {x*.84:.0f},{y+14}' for x in range(-44, 45, 5) for y in (-2, 10, 22) if abs(x) < 46 - y * 1.3], 'leather:4c4448', 1.7, 1.2)
    # shoulders: a low cap of dark hide and iron, a red panel and stud, a plate stood up by the neck
    with form(*(' '.join(f'{o-abs(z)*.10:.3f},{u-abs(z)*.24:.3f},{z}' for z in (.29, .15, 0, -.15, -.29)) for o, u in ((.17, 1.40), (.32, 1.42), (.48, 1.32), (.60, 1.14))), thick=.04, step=(9, 9), rise=.8, **PADS):
        P('~-50,-2! 50,-2! 53,54 40,74! 20,70 0,82! -20,70 -40,74! -53,54', IR, t=6, b=6); P('~-40,8! 40,8! 40,44 22,58! 0,62 -22,58! -40,44', D(MR, 1.1), t=8, b=5); [ln(q, 5, 'steel:4c4648') for q in ('~-48,4 -48,50 -38,68', '~48,4 48,50 38,68', '~-38,68 -20,64 0,75 20,64 38,68')]; [I(q, 1.4, 'steel:8c8488') for q in ('~-49,4 -49,50 -39,67', '~49,4 49,50 39,67')]; [scroll_(q) for q in ()] if False else None; [TL_(q, 3, 'steel:6c6468') for q in ('~-30,14 -18,30 -28,44', '~30,14 18,30 28,44')]; O(0, 48, 6, 'gem:a02020', set='steel:5c5458', t=11); [O(x, 14, 3, 'steel:9c9498', set='black:140e10', t=10) for x in (-14, 14)]; scr(-38, 8, 38, 56, MR, 26, 5)
    with form('0.22,1.50,0.17 0.20,1.54,0.06 0.20,1.53,-0.08 0.22,1.48,-0.17', '0.20,1.44,0.20 0.18,1.46,0.07 0.18,1.46,-0.09 0.19,1.43,-0.20', '0.18,1.38,0.24 0.15,1.38,0.08 0.15,1.38,-0.09 0.17,1.38,-0.24', thick=.03, step=(12, 12), **PADS): P('~-50,8! -20,-2 20,-2 50,8! 50,82! -50,82!', IR, t=6, b=5); I('~-48,10 -20,1 20,1 48,10', 4, 'steel:544c50'); I('~-48,9 -20,0 20,0 48,9', 1.2, 'steel:98908c'); P('~-34,20! 34,20! 34,70! -34,70!', D(MR, .9), t=8, b=4)
    # the hat: two high sides turned up, narrow from before and broad from the side
    HR = 'cloth:c01814'
    with helm(off=.030): X('head', -4, 92, D(HR, .7), t=3, b=3); P2('~150,80! 296,80! 296,128! 200,134 156,120!', D(HR, .7), t=3, b=3); X('head', 84, 95, CR, t=5, b=3)
    ZZ = (.80, .52, .26, 0, -.26, -.52, -.80); rr = lambda u, o, c, dz=1: ' '.join(f'{max(.045, o-c*z*z):.3f},{u+(.0 if True else 0)-abs(z)**2*.10:.3f},{z*dz:.3f}' for z in ZZ)
    with form(rr(2.52, .11, .10), rr(2.30, .24, .26), rr(2.08, .36, .46), rr(1.90, .42, .54), both=True, thick=.05, step=(8, 11), rise=.6, **HEA):
        P('~-50,58! -42,52 -32,36 -20,12 -8,-2 0,-4 8,-2 20,12 32,36 42,52 50,58! 50,82! -50,82!', HR, t=5, b=4); P('~-51,56! -42,50 -32,34 -20,10 -8,-4 0,-5 8,-4 20,10 32,34 42,50 51,56! 50,67! 40,62 28,46 17,24 7,10 0,8 -7,10 -17,24 -28,46 -40,62 -50,67!', CR, t=8, b=4)
        E_ = np.array([(-48, 58), (-41, 53), (-34, 42), (-28, 30), (-21, 17), (-14, 7), (-7, 0), (0, -2)]); [(I(f'{s*x},{y} {s*x*.88:.1f},{y+9}', 1.6, 'cloth:8c8468')) for s in (1, -1) for a, b in zip(E_[:-1], E_[1:]) for x, y in ((a * (1 - t) + b * t) for t in (0, .33, .66))]
        P('~-50,74! 0,72 50,74! 50,82! -50,82!', D(HR, .55), t=7, b=3); S('~-40,68 0,64 40,68', 7, .5, .4); [S(q, 6, .4, .5) for q in ('~-24,40 -20,58', '~24,40 20,58')]
        WB = 'bone:f0ece4'; [(TL_(q, 4, WB)) for q in ('~-13,24 13,50', '~13,24 -13,50')]; [O(x, y, 2.6, WB, t=9) for x, y in ((-15, 23), (-12, 20.4), (15, 23), (12, 20.4), (-15, 51), (-12, 53.6), (15, 51), (12, 53.6))]; skull(0, 35, .78, WB, t=11)
    for z in (.42, -.42):
        o = 1 if z > 0 else -1
        with form(*(' '.join(f'{x*w*o:.3f},{u:.3f},{z*k:.3f}' for x in (-1, -.5, 0, .5, 1)) for u, w, k in ((2.36, .19, .9), (2.20, .25, 1.0), (2.04, .32, 1.1), (1.90, .33, 1.12))), both=False, thick=.03, step=(14, 14), **HEA): P('-50,0! -38,0! 0,38! 38,0! 50,0! 50,80! -50,80!', HR, t=4, b=3); S('~0,44 0,78', 8, .5, .4); P('-50,72! 50,72! 50,80! -50,80!', CR, t=6, b=2)
