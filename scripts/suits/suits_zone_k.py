# The Tauren and Trolls of the zones, group k (scripts/zone-people/k.json), sheets 820 to 831, each after WoW's own model of them turned right round. Hooves, bare feet, bare arms and
# chests are painted as hide or skin: the figures under them wear shoes and a shirt.
from bosshide import *
from setkit import L3, neg, two
from suits_set_warrior import scr, edge, fp, flat, leaf
from suits_set_paladin import tilt, around
HEA, CHE = dict(slot='head', on='head'), dict(slot='chest', on='chest', both=False)
_form = form
def form(*rows, **k): return _form(*rows, **{'step': (13, 12), **k})   # (cut no finer than it needs)
_S = S
def S(q, w=6, dark=0.45, light=0.3, soft=1.2): _S(q, w, dark * 0.75, light * 0.75, soft)
def S2(q, w=8, dark=0.4, light=0.35): S(q, w, dark, light); S(neg(q), w, dark, light)
def sk(h, k=0.82):
    """A skin of WoW's as groom.ts paints it."""
    c = [h >> 16, (h >> 8) & 255, h & 255]; m = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; return 'flesh:%02x%02x%02x' % tuple(round(m + (v - m) * k) for v in c)
def rnd(s): return np.random.default_rng(s)
def furs(x0, x1, y0, y1, n, ms, seed, L=8, r=1.0, a=0.15, k=1.5):
    """Hair by hair: short strokes lying downwards."""
    g = rnd(seed); n = int(n * k)
    for i in range(n): x, y, l, d = g.uniform(x0, x1), g.uniform(y0, y1), L * g.uniform(0.6, 1.2), g.uniform(-a, a); I(f'~{x:.1f},{y:.1f} {x+l*d*.3:.1f},{y+l*.5:.1f} {x+l*d:.1f},{y+l:.1f}', r * g.uniform(0.5, 1.0) * 0.8, ms[i % len(ms)])
def zg(w, y, d, m, n=16, seed=1, x0=None, x1=None, h=8, **k): a, z = (-W[w] - 3 if x0 is None else x0), (W[w] + 3 if x1 is None else x1); zig(y, d, m, n, a, z, h, seed, **k)
def wr(w, y0, y1, n, seed, x0=None, x1=None, d=0.35, l=0.35, s=8):
    """The creases of cloth pulled round a limb."""
    g = rnd(seed); a, b = (-W[w] if x0 is None else x0), (W[w] if x1 is None else x1)
    for i in range(n):
        L = g.uniform(26, 52); x, y, u, v = g.uniform(a, max(a + 1, b - L)), y0 + (y1 - y0) * (i + g.uniform(0.1, 0.9)) / n, g.uniform(-5, 5), g.uniform(-4, 4)
        if w == 'boot': L = min(L, 36); x = 20 if i % 2 else -20 - L
        S(f'~{x:.0f},{y:.0f} {x+L/2:.0f},{y+u:.0f} {x+L:.0f},{y+v:.0f}', s, d, l)
def band(w, y0, y1, m, t=5, x0=None, x1=None):
    """A strap or band: lit along its top, dark along its foot."""
    a, b = (-W[w] - 3 if x0 is None else x0), (W[w] + 3 if x1 is None else x1); P(f'{a},{y0} {b},{y0} {b},{y1} {a},{y1}', m, t=t, b=2); I(f'{a},{y0+1} {b},{y0+1}', 1.2, D(m, 1.5)); I(f'{a},{y1-.8} {b},{y1-.8}', 1.3, D(m, 0.42))
def sq(x, y, r=4.2, m='steel:c4c8d4'):
    """A square stud of silver, cut to a point."""
    P(f'{x-r-1.3},{y-r-1.3}! {x+r+1.3},{y-r-1.3}! {x+r+1.3},{y+r+1.3}! {x-r-1.3},{y+r+1.3}!', 'black:1c140e', t=7, b=1); P(f'{x-r},{y-r}! {x+r},{y-r}! {x+r},{y+r}! {x-r},{y+r}!', m, t=9, b=3)
    F(f'{x-r},{y-r}! {x+r},{y-r}! {x},{y}!', D(m, 1.45)); F(f'{x-r},{y+r}! {x+r},{y+r}! {x},{y}!', D(m, 0.55))
def cross(x, y, w, h, m, r=1.8): [(I(f'{x-w},{y-s*h} {x+w},{y+s*h}', r + 1.4, D(m, 0.3)), I(f'{x-w},{y-s*h} {x+w},{y+s*h}', r, m)) for s in (1, -1)]
def muscles(s, y0=0):
    """What's under a bare arm's hide."""
    for q, w, d in (('~6,22 20,36 37,41 54,36 70,22', 12, 0.42), ('~-28,18 -18,34 -20,50', 10, 0.32), ('~14,40 20,50 34,55', 9, 0.28), ('~-46,58 -24,55 -4,59', 7, 0.3), ('~24,58 44,55 64,60', 6, 0.28), ('~22,66 32,82 28,102', 8, 0.28), ('~48,66 54,82 48,100', 8, 0.25), ('~-20,64 -14,82 -18,102', 8, 0.28), ('~-60,24 -56,40 -60,54', 9, 0.28)): S(q, w, d, 0.25)
    for q in ('~16,8 40,2 60,8 58,24 38,30 18,24', '~-14,26 4,24 8,44 -8,50', '~30,64 46,64 46,88 34,90', '~-6,66 10,66 8,86 -4,88'): Z(q, 1.2, 8)
def hairyarm(s, pale=None, y1=115, seed=1):
    X('gown', -4, y1, s, t=0.6, b=0.5); muscles(s); furs(-70, 70, 2, y1 - 8, 170, [D(s, 0.72), D(s, 1.25), D(s, 0.85)], seed)
    if pale: furs(-52, -22, 4, y1 - 8, 130, [pale, D(pale, 0.85)], seed + 1, 9, 2.2)
def breast(s, y1=128, hair=False, pale=None):
    """A bare chest and back: collar bones, breast, ribs and belly; shoulder blades and spine."""
    X('torso', -4, y1, s, t=1, b=0.5)
    if pale: P('~-36,-4! 36,-4! 40,30 28,58 20,96 16,130! -16,130! -20,96 -28,58 -40,30', D(pale, 0.86), t=0.5, b=9, pat=('fur', 7)); furs(-26, 26, 2, 60, 200, [pale, D(pale, 0.88), D(pale, 1.08)], 4, 10, 3.0); furs(-18, 18, 50, 118, 170, [pale, D(pale, 0.86), D(pale, 1.06)], 5, 10, 2.8); furs(-46, 46, 6, 44, 100, [D(pale, 0.8), D(s, 1.4)], 6, 9, 1.6)
    [S2(q, w, d, l) for q, w, d, l in (('~4,14 26,8 56,10', 7, 0.35, 0.4), ('~4,58 20,64 44,62 66,50', 9, 0.55, 0.35), ('~66,50 74,40 74,28', 8, 0.32, 0.25), ('~20,72 21,92 14,116', 7, 0.35, 0.3), ('~2,77 12,79 20,76', 5, 0.38, 0.35), ('~2,92 12,94 19,91', 5, 0.38, 0.35), ('~48,72 60,78 74,76', 6, 0.32, 0.3), ('~50,84 62,90 76,88', 6, 0.32, 0.3), ('~40,104 34,114 24,124', 7, 0.3, 0.25))]
    S('~0,20 0,60', 7, 0.45, 0.15); S('~0,66 0,112', 5, 0.4, 0.2); Z2('~14,24 50,20 62,38 40,54 14,50', 1.2, 8); [Z2(q, 1.14, 4) for q in ('~4,68 16,68 16,76 4,76', '~4,82 16,82 16,90 4,90', '~4,98 15,98 14,110 4,110')]; Z2('~84,10 116,10 116,120 84,120', 0.8, 10)
    S('~200,4 200,122', 8, 0.55, 0.25); [S2(q, w, d, l) for q, w, d, l in (('~186,20 172,40 152,58 128,58', 9, 0.45, 0.4), ('~188,70 176,92 184,120', 8, 0.35, 0.35), ('~150,72 160,92 168,114', 7, 0.28, 0.3))]; Z2('~140,14 178,14 168,38 140,48', 1.18, 8)
    if hair: furs(-198, 198, 0, y1 - 8, 420, [D(s, 0.75), D(s, 1.28), D(s, 0.88)], 9)
def ankle(x, t):
    """Down the foot from the ankle (0) to its sole (1): the painting's rows tip with the foot, and in front they double back up the shin."""
    y = float(np.interp(abs(x), [0, 8, 16, 24, 33, 50, 66], [138, 135, 124, 106, 95, 89, 88])); return y + (157 - y) * t
XS = [-68, -58, -50, -42, -33, -24, -16, -8, 0, 8, 16, 24, 33, 42, 50, 58, 68]
def down(t0, t1, m, jag=0.0, seed=1, n=2, **k):
    """A band round the foot, its upper edge torn or furry by `jag`."""
    g = rnd(seed); xs = np.linspace(-68, 68, 8 * n + 1); a = [(x, ankle(x, t0 + (jag * g.uniform(0.6, 1.1) if i % 2 else 0))) for i, x in enumerate(xs)]; b = [(x, ankle(x, t1)) for x in XS[::-1]]
    P(' '.join(f'{x:.1f},{y:.1f}!' for x, y in a + b), m, **{'t': 3, 'b': 1.5, **k})
def hooves(fur, hoof, y0=84):
    """Great cloven hooves, the shaggy hair of the fetlock hanging over them."""
    X('boot', y0, 160, D(fur, 0.8), t=1.5, pat=('fur', 6)); down(-0.02, 1.2, hoof, t=3); g = rnd(7)
    [S(f'~{x},{ankle(x, .5):.0f} {x*.9:.0f},{ankle(x*.9, .95):.0f}', 4, 0.35, 0.35) for x in (-20, -12, 12, 20)]; [Z(q, 1.4, 4) for q in ('~5,143 16,136 20,146 6,151', '~-5,143 -16,136 -20,146 -6,151')]; Z2('~46,100 70,96 70,160 46,160', 0.6, 6); [P(f'~{x-4},133! {x+4},133! {x+1.6},152 {x+1},162! {x-1},162! {x-1.6},152', D(hoof, 0.16), t=3.4, b=1) for x in (0,)]; I2('~66,146 63,160', 5, D(hoof, 0.2)); I2('~40,150 30,156 20,157', 1.6, D(hoof, 0.55))
    [down(-0.06, t, D(fur, k), t=6 - i * 0.6, b=1.5) or [P(f'~{x-4.2},{ankle(x-4, t-.06):.1f}! {x+4.2},{ankle(x+4, t-.06):.1f}! {x+(i*2-1)*1.5},{ankle(x, t+g.uniform(.16, .30)):.1f}!', D(fur, k * g.uniform(0.85, 1.15)), t=6 - i * 0.6, b=1.5) for x in range(-64 + i * 3, 66, 6)] for i, (t, k) in enumerate(((0.30, 0.75), (0.14, 1.05)))]
    furs(-64, -20, y0, 100, 60, [D(fur, 1.5), D(fur, 0.55)], 3, 9, 1.1); furs(20, 64, y0, 100, 60, [D(fur, 1.5), D(fur, 0.55)], 5, 9, 1.1); furs(-18, 18, 100, 138, 40, [D(fur, 1.5), D(fur, 0.55)], 6, 7, 1.1)
def trollfeet(s, nail='black:3a2030', y0=84):
    """A Troll's bare feet: two great toes and a heel."""
    X('boot', y0, 157, s, t=1); [S2(q, w, 0.45, 0.35) for q, w in (('~50,94 44,108 48,126', 8), ('~24,112 34,124 50,132', 7), ('~66,128 56,134 50,146', 7))]; Z('~-22,138 22,138 24,146 -24,146', 1.22, 4); S('0,143 0,158', 7, 0.9, 0.3); I('0,144 0,158', 2, D(s, 0.35)); [S2(f'~{x},142 {x+1},158', 5, 0.7, 0.3) for x in (24,)]; I2('25,144 26,158', 1.6, D(s, 0.4))
    [(O2(x, 153.5, 4.6, D(s, 0.6), ry=3.2), O2(x, 153.5, 3.8, nail, ry=2.6), I2(f'{x-2},152 {x+1.5},152', 0.8, D(nail, 2.2))) for x in (12, 35)]; down(0.95, 1.1, D(s, 0.6), t=1.5, b=0.8)
def quills(w, y, h, ms, step=8, seed=1, up=True, r=0.52, t=4):
    """Feathers side by side round a limb, standing up out of a cuff or hanging from it."""
    g = rnd(seed); n = int(2 * W[w] / step)
    for i in range(n + 1):
        x = -W[w] + i * step; l = h * g.uniform(0.7, 1.05) * (-1 if up else 1); e = x + g.uniform(-3, 3); m = ms[i % len(ms)]
        P(f'~{x-step*r:.1f},{y}! {x-step*r*1.05:.1f},{y+l*.55:.1f} {e:.1f},{y+l:.1f}! {x+step*r*1.05:.1f},{y+l*.55:.1f} {x+step*r:.1f},{y}!', m, t=t + i % 2, b=1.5); I(f'{x},{y} {e:.1f},{y+l*.9:.1f}', 0.8, D(m, 1.55)); I(f'{x+1.4},{y} {e:.1f},{y+l*.8:.1f}', 0.7, D(m, 0.5))
GD_, IN_, FE_ = 'gold:c0a048', 'cloth:2a2458', ['cloth:4c9484', 'cloth:c4bc9c', 'cloth:2c5c5c', 'cloth:7cb0a0']
def tribal_(w, y0, y1, top=10, foot=9, low=None, ribs=True):
    """The Trolls' and Tauren's cuff of indigo hide: gold bones bound round either end, a row of gold beads and white ones, feathers out of it above and below."""
    quills(w, y0 + 3, top, FE_, 7, 3); quills(w, y1 - 3, foot, FE_, 7, 4, up=False); r = min(5.4, (y1 - y0) * 0.17); X(w, y0, y1, IN_, t=4, b=2); wr(w, y0 + 2 * r, y1 - r, 5, 3, d=0.35, l=0.5, s=5); m = (y0 + y1) / 2 + (r * 0.5 if ribs else 0)
    for a in ([y0, y0 + r + 0.6] if ribs else [y0]) + [y1 - r]: P(f'{-W[w]-3},{a} {W[w]+3},{a} {W[w]+3},{a+r} {-W[w]-3},{a+r}', GD_, t=8, b=r * 0.45); I(f'{-W[w]},{a+r*.35} {W[w]},{a+r*.35}', 1.2, D(GD_, 1.5)); I(f'{-W[w]},{a+r-.5} {W[w]},{a+r-.5}', 1.2, D(GD_, 0.35)); [I(f'{x},{a+.6} {x+1},{a+r-.6}', 0.8, D(GD_, 0.6)) for x in range(-70, 72, 11)]
    for i, x in enumerate(range(-60, 66, 15)): ((O(x, m, 3.9, 'black:14102c', ry=min(6.6, r * 1.4)), O(x, m, 2.9, GD_, ry=min(5.6, r * 1.2)), O(x - .8, m - 1.5, 1, 'gold:f0e09c')) if i % 2 == 0 else [O(x + d, m + e, 1.4, 'bone:d0d0e0') for d, e in ((-2.5, -2), (2.5, 1.5))])
def pants(m, y1=88, seed=1, **k):
    X('torso', 114, 178, m, t=1.5, **k)
def hip(m, **k):
    X('torso', 114, 178, m, t=1.5, **k); [S2(q, 9, 0.7, 0.9) for q in ('~4,152 24,142 50,138', '~6,160 30,154 62,156', '~4,168 26,168 52,174', '~60,146 84,142 104,148', '~150,150 172,158 196,152', '~120,164 150,170 180,166')]; S('0,126 0,176', 6, 0.8, 0.6); I2('196,130 198,176', 1.6, D(m, 0.5))
def thigh(m, seed, y0=-4, y1=88, n=9, **k): X('leg', y0, y1, m, t=1.5, **k); wr('leg', y0 + 6, y1 - 4, n, seed, d=0.4, l=0.42); Z('~-18,14 16,14 18,46 -14,46', 1.2, 9)
def hidelegs(s, pale=None):
    X('leg', -4, 88, s, t=0.8); furs(-64, 64, 0, 80, 170, [D(s, 0.72), D(s, 1.25), D(s, 0.85)], 12); [S(q, 9, 0.4, 0.3) for q in ('~-30,10 -22,30 -28,48', '~20,8 24,28 18,46', '~-20,50 0,46 20,50', '~-16,64 0,68 16,64')]; Z('~-14,10 14,10 16,44 -12,44', 1.2, 8); Z('~-14,52 14,52 12,62 -12,62', 1.2, 4)
def paws(s, pale, y=118, y0=100, end=None):
    """Bare hands: hide to the knuckle, then the fingers' own colour, dark nails."""
    y = y if end else y + 14; X('hand', y0, 178, s, t=0.8, b=0.5); Z(f'~-76,{y-4} 76,{y-4} 76,180 -76,180', 0.94, 5); zg('hand', y, -10, pale, 24, 3, h=90, t=0.8, b=3); furs(-70, 70, y0, y - 6, 110, [D(s, 0.75), D(s, 1.22)], 8, 7); fing(D(pale, 0.42)); [S(f'~{x-8},150 {x},152 {x+8},150', 3.5, 0.4, 0.35) for x in (2, 25, 48)]
def fing(dk): [(S(f'{x},137 {x},175', 6, 0.55, 0.3), I(f'~{x},139 {x+.6},156 {x},175', 1.3, dk)) for x in (-10, 13, 37, 60)]; [Z(f'~{x-8},131 {x+8},131 {x+7},142 {x-7},142', 1.25, 3) for x in (2, 25, 48)]
def top(m, trim=None):
    """The top of the arm, where it meets the chest: the shirt under it showed there."""
    with _form(ar(0.13, 1.236, 1.00, 0.128, 0.0, sq=0.6), ar(0.17, 1.240, 0.99, 0.136, 0.0, sq=0.6), ar(0.23, 1.228, 0.98, 0.132, 0.0, sq=0.6), slot='chest', thick=0.006, step=(14, 24)): P('50,0! -50,0! -50,80! 50,80!', m, t=1, b=1); S('~-40,30 0,24 40,30', 7, 0.3, 0.3)
def shoulder(m, k=0.0):
    """The same for a Troll, whose arms are thinner."""
    with _form(ar(0.13, 1.205 + k, 1.02 - k * .5, 0.100 + k, 0.0, sq=0.7), ar(0.18, 1.205 + k, 1.02 - k * .5, 0.106 + k, 0.0, sq=0.7), ar(0.24 + k, 1.190 + k, 1.02 - k * .5, 0.100 + k, 0.0, sq=0.7), slot='chest', thick=0.004, step=(16, 24)): P('50,0! -50,0! -50,80! 50,80!', m, t=1, b=1)
def laces(xs, ys, m, w=None): [(I(f'~{-x},{y} 0,{y+2.5} {x},{y+d}', 3.2, D(m, 0.28)), I(f'~{-x},{y} 0,{y+2.5} {x},{y+d}', 1.9, m), O(-x, y, 1.9, D(m, 0.5)), O(x, y + d, 1.9, D(m, 0.5))) for x, y, d in ((xs, y, d) for y in ys for d in (3,))]
def feathered(at, to, w, m, tip=None, **k):
    """One feather on the head or a shoulder."""
    leaf(at, to, w, k.pop('out', '1,0.2,0.2'), m, D(m, 1.4), prof=(0.35, 1.0, 0.9, 0.05), bend=0.02, thick=0.008, nicks=1, paint=(lambda: (P('-50,56! 50,56! 50,80! -50,80!', tip, t=5.5, b=1))) if tip else None, **{**HEA, **k})
def brow(m, low, plate, stone, f1, f2, f3=None):
    """A chief's headband: a bright band, a plate down between the eyes, straps past the eyes to the jaw, feathers swept back over each ear and hanging under it."""
    with helm(off=0.034):
        P2('~40,120! 78,114! 118,116! 122,126 100,130 84,150! 92,170! 82,184! 66,170 70,146 60,134 38,130!', low, t=5, b=3); I2('~40,129 60,133 71,146 67,170 81,182', 1.6, D(low, 1.5)); I2('~118,118 120,126 99,129 84,150 91,169', 1.6, D(low, 0.4)); S2('~52,118 76,126 78,160', 6, 0.5, 0.5); P2('~88,120! 104,116! 100,124! 90,132!', D(low, 0.35), t=6, b=1)
        P('~-48,118! 0,112 48,118! 30,134 12,147 0,160! -12,147 -30,134', low, t=7, b=4); I('~-46,119 -30,133 -12,146 0,158 12,146 30,133 46,119', 2.2, D(low, 1.55)); P('~-36,116! 0,111 36,116! 24,130 10,140 0,149! -10,140 -24,130', plate, t=9, b=3); I('~-35,117 -23,130 -10,139 0,147 10,139 23,130 35,117', 1.8, D(plate, 1.4)); [S2(q, 4, 0.6, 0.6) for q in ('~20,120 14,130 4,139',)]
        X('head', 104, 121, m, t=8, b=4); I('-294,106 294,106', 2, D(m, 1.6)); I('-294,119.6 294,119.6', 2, D(m, 0.42)); [S(f'~{x},107 {x+4},113 {x+1},120', 3, 0.35, 0.3) for x in range(-280, 290, 22)]
        O(0, 120, 12, D(low, 0.35), ry=13); O(0, 120, 10.4, low, ry=11.4); O(0, 121, 7.6, stone, ry=9); O(0, 122, 3.4, D(stone, 0.5), ry=5); O(-2, 117, 1.6, 'steel:ffffff')
    for a, b, w, m_ in (('0.36,1.74,0.10', '0.56,1.86,-0.32', 0.042, f1), ('0.365,1.70,0.08', '0.60,1.74,-0.28', 0.04, f2), ('0.37,1.50,0.22', '0.52,1.20,0.24', 0.04, f1), ('0.39,1.52,0.16', '0.60,1.28,0.12', 0.038, f2)): feathered(a, b, w, m_)

# ── Grull Hawkwind ───────────────────────────────────────────────────────────────────────────────────────────────────────────
TAN6, TAN7, TAN16, TAN4 = sk(0x633c29), sk(0x865d43), sk(0x998875), sk(0x7a745d)
def grullbelt():
    """A tooled belt: crosses sewn along it, pale hide at its edges, a square buckle."""
    B = 'leather:6a4a20'; X('belt', 107, 133, B, t=4, b=3); band('belt', 106, 111, 'leather:a07844'); band('belt', 129, 134, 'leather:7c5a2c'); wr('belt', 110, 130, 8, 4, d=0.3, l=0.3, s=4)
    [(cross(x, 120, 5, 4, 'cloth:b0a03c') if i % 3 else (P(f'{x-3.5},114 {x+3.5},114 {x+3.5},126 {x-3.5},126', D(B, 0.7), t=5, b=1.5), I(f'{x},115 {x},125', 1.6, 'cloth:b0a03c'))) for i, x in enumerate(range(-190, 191, 19)) if abs(x) > 24]; buckle(0, 120, 17, 10, 'gold:c8a050', 3.4); I('-16,111 16,111', 1.2, 'gold:f4dc98')
with suit('leather820', 'rogue'):   # a green vest laced over a bare chest, torn at the hem; crossed stitches on cuffs and belt; short breeches bound in bright green
    GR, TR, OL, BG = 'cloth:327040', 'cloth:a49848', 'cloth:66703c', 'cloth:18943c'
    with chest(off=0.016): breast(TAN6, hair=True)
    with chest(off=0.028):
        P2('~200,-5! 60,-5! 50,8 34,20 16,42! 5,52! 4,86! 9,101! 16,95! 24,107! 32,98! 42,109! 54,101! 66,110! 80,103! 94,113! 110,109! 126,118! 142,108! 158,116! 176,108! 190,117! 200,110!', GR, t=5, b=3); [S2(q, w, 0.5, 0.5) for q, w in (('~60,20 50,40 30,58', 9), ('~20,70 46,78 84,70', 9), ('~16,92 50,98 94,90', 8), ('~64,30 76,52 74,80', 9), ('~186,20 176,50 184,96', 10), ('~150,16 146,46 128,66', 9), ('~190,84 160,92 118,84', 8))]; wr('torso', 10, 106, 16, 5, d=0.3, l=0.35, s=7); Z2('~40,24 66,22 70,46 34,52', 1.25, 8); Z2('~140,16 180,14 176,60 140,54', 1.18, 9)
        P2('~50,-5! 62,-5! 58,8 44,24 24,45! 13,54! 14,42! 32,21 46,6', TR, t=7, b=3); I2('~56,-4 52,8 38,24 18,47', 1.3, D(TR, 1.4)); I2('~61,-4 57,9 43,25 23,46', 1.4, D(TR, 0.4)); P2('~14,48! 24,45! 15,56! 13,98! 4,95! 5,54!', D(GR, 0.72), t=6, b=2)
        P2('~76,-5! 92,-5! 96,22 100,44! 92,48! 84,26 78,10', TR, t=7, b=3); P2('~136,-5! 122,-5! 116,22 104,44! 110,48! 124,28 134,10', TR, t=7, b=3); I2('~84,-4 90,24 97,46', 1.3, D(TR, 1.4)); I2('~129,-4 120,24 107,46', 1.3, D(TR, 1.4)); laces(8, (58, 67, 76, 85), 'gold:c89c3c'); [O2(9, y, 2.2, 'gold:b48428') for y in (58, 67, 76, 85)]
    top(TAN6)
    with gown(off=0.010): hairyarm(TAN6)
    with bracers(off=0.022, flare=[(66, 0.010), (80, 0.004), (108, 0.002), (115, 0)]):
        B = 'leather:6e4c20'; X('fore', 68, 107, B, t=3); X('fore', 80, 94, 'cloth:8c8038', t=4, b=3); wr('fore', 81, 93, 5, 3, d=0.4, l=0.4, s=5); I('-73,87 73,87', 1.6, 'cloth:4c4418'); band('fore', 66, 70, 'leather:a07a48', 6); band('fore', 78, 81, 'leather:4c3414', 6); band('fore', 93, 96, 'leather:4c3414', 6); band('fore', 104, 108, 'leather:94703c', 6); [(cross(x, 74, 4.5, 3.2, 'cloth:b0a03c', 1.5), cross(x + 9, 100, 4.5, 3, 'cloth:b0a03c', 1.5)) for x in range(-64, 70, 18)]; stitch('-73,84 73,84', 'cloth:c0b050', 6, 1)
    with gloves(off=0.018): paws(TAN6, 'flesh:807064')
    with belt(off=0.034): grullbelt()
    with hips(): hip(OL); [cross(s * 100, y, 5, 4, 'cloth:1c7058', 1.8) for y in range(138, 180, 9) for s in (1, -1)]
    with legs(off=0.008): hidelegs(TAN6)
    with legs(off=0.016):
        thigh(OL, 5, y1=45, n=7); [cross(33, y, 5, 4, 'cloth:1c7058', 1.8) for y in (2, 11, 20)]; zg('leg', 45, 9, D(BG, 0.7), 15, 4, t=4); [(P(f'~-69,{y}! -33,{y+2} 0,{y} 33,{y+2} 69,{y}! 69,{y+6}! 33,{y+8} 0,{y+6} -33,{y+8} -69,{y+6}!', BG, t=6, b=3), S(f'~-60,{y+3} -20,{y+4} 20,{y+2} 60,{y+4}', 3, 0.5, 0.5)) for y in (31, 39)]
    with boots(off=0.02, flare=[(48, 0.022), (64, 0.012), (80, 0.004), (96, 0), (155, 0)]):
        hooves('leather:3c2822', 'bone:b0a498'); B = 'leather:7a5426'; P('~-69,53! -50,49 -33,55! -10,58 6,53! 20,58 33,50! 50,54 69,52! 69,88! 33,91 20,98 0,122! -20,98 -33,91 -69,88!', B, t=5, b=3); wr('boot', 58, 86, 9, 4, d=0.5, l=0.5); [I(q, 1.5, D(B, 0.45)) for q in ('~-69,61 -33,64 -20,66', '~20,66 33,60 69,61')]; I('~-68,54 -50,50 -33,56 -10,59 6,54 20,59 33,51 50,55 68,53', 1.6, D(B, 1.5)); band('boot', 80, 84, D(B, 1.15), 6, 18); band('boot', 80, 84, D(B, 1.15), 6, None, -18)

# ── Baine Bloodhoof ──────────────────────────────────────────────────────────────────────────────────────────────────────────
HD_, FU = 'leather:b09c74', 'bone:c8b496'
def furband(w, y, h, m=FU, seed=1, x0=None, x1=None, dk=0.55):
    """A strip of fur: dark in its roots, pale at its tips."""
    a, b = (-W[w] if x0 is None else x0), (W[w] if x1 is None else x1); P(f'{a-2},{y-h} {b+2},{y-h} {b+2},{y+h} {a-2},{y+h}', D(m, 0.72), t=4, b=3, pat=('fur', 7)); n = int((b - a) * 0.9); [S(f'~{x:.0f},{y-h+1:.0f} {x+3:.0f},{y:.0f} {x-1:.0f},{y+h:.0f}', 5, 0.5, 0.35) for x in np.arange(a, b, 9)]; furs(a, b, y - h - 1, y - 1, n, [m, D(m, 0.9), D(m, 1.05), D(m, 0.8)], seed, h * 1.4, 1.0, 0.35)
def cavesleeve(s, y0=20, y1=49):
    """Sleeves of hide with strips of fur round them."""
    X('gown', y0, y1, HD_, t=4, b=3); wr('gown', y0 + 2, y1 - 2, 6, 6, d=0.45, l=0.4); band('gown', y0, y0 + 3, 'leather:7c6c40'); furband('gown', (y0 + y1) / 2 + 2, 3.6, 'bone:c0a084', 5); [I(f'~-73,{y} -30,{y+2} 30,{y} 73,{y+2}', 1.4, 'leather:6c5c3c') for y in (y0 + 8, y1 - 5)]
def studcuffs(s, y1=106, end=133, fingers_=None):
    """Long brown wraps closed with square silver studs, fur over the back of the hand to the knuckles."""
    X('hand', 126, 178, s, t=0.8); fing(D(s, 0.45)); BR = 'leather:6c4826'
    X('hand', 100, 130, 'leather:927250', t=2); furband('hand', 112, 9, 'bone:b89c80', 3); furs(-70, 70, 103, 124, 190, ['bone:b49878', 'bone:a08464', 'bone:c0a888', 'bone:8c7054'], 4, 9, 1.0, 0.3); [S(f'~{x},104 {x+4},114 {x-1},126', 6, 0.5, 0.4) for x in range(-66, 72, 11)]; band('hand', 127, 131, 'leather:a08038', 5); zg('hand', 131, 5, 'leather:8c6c44', 20, 2, h=3)
    X('hand', 64, 103, BR, t=5, b=3); [(P(f'{-76},{y} 76,{y} 76,{y+7} -76,{y+7}', D(BR, k), t=6, b=2.5), I(f'-73,{y+1} 73,{y+1}', 1.2, D(BR, 1.6)), S(f'~-70,{y+4} 0,{y+5} 70,{y+4}', 4, 0.4, 0.4)) for y, k in ((67, 1.0), (76, 0.75), (85, 1.1), (94, 0.8))]; band('hand', 63, 67, 'leather:94743c', 7); [sq(x, y, 3.8) for x in (30, -50) for y in (74, 85, 96)]
with suit('leather821', 'rogue'):   # hide and fur, silver studs, a green band with a turquoise plate; indigo cuffs on his shins
    with chest(off=0.016): breast(TAN6, hair=True)
    with chest(off=0.030):
        P2('~200,-5! 46,-5! 44,16 30,40 20,60! 26,66! 24,82! 32,86! 34,98! 46,108! 60,102! 74,96! 96,90! 120,96! 150,100! 176,106! 200,118!', HD_, t=5, b=4); [S2(q, w, 0.5, 0.5) for q, w in (('~60,8 56,40 40,66', 9), ('~74,20 78,50 60,80', 9), ('~30,56 34,76 54,84', 8), ('~190,20 170,44 140,46', 9), ('~186,64 150,72 112,64', 8))]; wr('torso', 10, 90, 12, 5, d=0.28, l=0.35, s=7); Z2('~46,20 66,20 66,60 40,60', 1.22, 8)
        P2('~46,-5! 60,-5! 56,20 42,44 32,64! 20,60! 30,40 44,16', D(HD_, 1.15), t=6, b=3); I2('~47,-4 45,16 31,40 21,60', 2.2, 'leather:7c6434'); [furs(*(sorted((s * 26, s * 100))), 86, 100, 150, [FU, D(FU, 0.85), D(FU, 1.06)], 3, 10, 1.3, 0.3) for s in (1, -1)]
        [furs(*(sorted((s * 60, s * 86))), -4, 14, 80, [FU, D(FU, 0.88)], 5, 9, 1.3, 0.3) for s in (1, -1)]; [(P(q, D(FU, 0.74), t=6, b=3)) for q in ('~-204,58! -160,62 -112,70! -118,84! -170,84 -204,88!', '~204,58! 160,62 112,70! 118,84! 170,84 204,88!')]; [furs(*(sorted((s * 112, s * 202))), 56, 74, 220, [FU, D(FU, 0.85), D(FU, 1.06)], 7 + s, 10, 1.3, 0.3) for s in (1, -1)]; [furs(*(sorted((s * 150, s * 202))), 90, 104, 120, [FU, D(FU, 0.85)], 17 + s, 11, 1.3, 0.3) for s in (1, -1)]
        for y, w in ((52, 27), (66, 26), (80, 30)): P(f'~{-w},{y-3}! 0,{y-1} {w},{y-3}! {w},{y+3.4}! 0,{y+5} {-w},{y+3.4}!', 'leather:7c6430', t=7, b=2); I(f'~{-w},{y-2.4} 0,{y-.4} {w},{y-2.4}', 1.2, 'leather:c0a05c'); sq(w, y, 4.2); sq(-w, y, 4.2)
    top(HD_)
    with gown(off=0.012): hairyarm(TAN6); X('gown', -5, 5, HD_, t=5, b=3); zg('gown', 5, 6, FU, 26, 3, h=5, t=5); furs(-70, 70, -4, 6, 170, [FU, D(FU, 0.88), D(FU, 1.05)], 6, 8, 1.3, 0.3); cavesleeve(TAN6)
    with gloves(off=0.018, flare=[(62, 0.014), (80, 0.006), (100, 0.004), (108, 0.012), (124, 0.01), (134, 0), (170, 0)]): studcuffs(TAN6)
    with belt(off=0.034):
        B = 'leather:7a5228'; X('belt', 107, 133, B, t=4, b=3); band('belt', 106, 111, D(B, 1.3)); band('belt', 129, 134, D(B, 0.8)); wr('belt', 112, 128, 9, 4, d=0.4, l=0.35, s=5); [sq(x, 120, 4.8) for x in (-184, -152, -118, -84, -52, 52, 84, 118, 152, 184)]
        P('-24,109! 24,109! 26,120 24,131! -24,131! -26,120', D(B, 0.5), t=6, b=2); [sq(x, 120, 6.4) for x in (-15, 0, 15)]
    with hips():
        X('torso', 114, 178, TAN6, t=1); furs(-198, 198, 120, 170, 220, [D(TAN6, 0.72), D(TAN6, 1.25)], 3); V = 'leather:5c5464'; P('~-62,116! 62,116! 60,134! 52,130! 46,146! 38,142! 30,162! 24,158! 14,179! -14,179! -24,158! -30,162! -38,142! -46,146! -52,130! -60,134!', V, t=4, b=2.5); P2('~204,116! 118,116! 122,134! 132,130! 138,146! 148,142! 156,160! 166,156! 180,179! 204,179!', V, t=4, b=2.5); [S2(q, 7, 1.0, 1.0) for q in ('~10,126 14,150 6,176', '~34,122 30,138 22,152', '~190,126 184,150 192,176', '~160,124 164,140 172,152')]; S('0,130 0,178', 6, 0.9, 0.7)
    with legs(off=0.010):
        hidelegs(TAN6); P('~-69,26! -30,30 0,32 33,28 69,26! 69,37! 33,39 0,43 -30,41 -69,37!', 'leather:6a4824', t=6, b=3); I('~-68,27.5 -30,31.5 0,33.5 33,29.5 68,27.5', 1.6, 'gold:b08c40'); I('~-68,36 -30,39.5 0,41.5 33,37.5 68,36', 1.6, 'gold:8c6c2c'); [(P(f'{x-7},{y-4}! {x+7},{y-4}! {x+7},{y+4}! {x-7},{y+4}!', 'gold:c4a040', t=8, b=2), I(f'{x},{y-3} {x},{y+3}', 1.4, 'gold:5c4414')) for x, y in ((0, 37), (33, 33), (-44, 35))]
    with boots(off=0.022, flare=[(50, 0.024), (64, 0.01), (82, 0.004), (96, 0), (155, 0)]): hooves('leather:3a2620', 'bone:98897c', 80); tribal_('boot', 56, 84, 11, 9)
    brow('cloth:18904c', 'gold:a06420', 'gold:d0b080', 'gem:1c9c94', 'cloth:28a05c', 'cloth:d0b428')

# ── Chief Hawkwind ───────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather822', 'rogue'):   # russet hide edged in gold, laced across a pale chest, long gauntlets in stripes, gold patches sewn down his breeches
    RU, YE, PA = 'leather:7a3a1c', 'leather:c8882c', 'bone:c4bcb0'
    with chest(off=0.016): breast(TAN16, hair=True, pale=PA)
    with chest(off=0.028):
        P2('~200,-5! 52,-5! 50,14 40,36 22,56! 20,80 24,112! 40,122! 200,122!', RU, t=5, b=3); [S2(q, w, 0.55, 0.5) for q, w in (('~64,14 60,40 40,62', 10), ('~28,76 54,84 90,74', 8), ('~28,86 56,93 92,86', 8), ('~30,97 60,102 94,96', 8), ('~188,24 176,44 134,48', 9), ('~192,60 160,68 116,60', 9), ('~192,78 160,84 118,78', 8), ('~192,96 160,100 118,94', 8))]; wr('torso', 10, 104, 14, 8, d=0.35, l=0.35, s=7); Z2('~56,18 74,18 74,50 46,56', 1.3, 8); Z2('~30,72 90,70 90,108 30,108', 0.8, 9)
        P2('~46,-5! 60,-5! 58,18 46,42 33,58! 32,80 34,112! 24,112! 18,80 20,56! 36,34 46,14', YE, t=7, b=3); I2('~58,-4 56,18 44,42 31,59 30,80 32,110', 1.5, D(YE, 0.42)); I2('~48,-4 47,15 37,36 21,58 20,80 25,110', 1.6, D(YE, 1.45)); [S2(f'~{x},{y} {x+8},{y+4}', 3, 0.5, 0.4) for x, y in ((48, 8), (40, 28), (27, 46), (21, 66), (22, 90))]
        P('~-204,-5! -80,-5! -90,3 -204,8!', YE, t=7, b=2); P('~204,-5! 80,-5! 90,3 204,8!', YE, t=7, b=2); P2('~30,107! 60,104 100,106 150,102 200,106! 200,123! 30,123!', YE, t=6, b=3); I2('~30,108 60,105 100,107 150,103 200,107', 1.6, D(YE, 1.4)); [P2(f'{x},110! {x+7},110! {x+7},119! {x},119!', D(YE, 0.6), t=7, b=1.5) for x in range(44, 196, 17)]
        [(I(f'~-22,{y} 0,{y+2} 22,{y}', 3.4, D(YE, 0.25)), I(f'~-22,{y} 0,{y+2} 22,{y}', 2, 'gold:c89030'), O2(24, y, 2.5, 'gold:e0b050')) for y in (50, 59, 68, 77)]
    top(RU)
    with gown(off=0.012):
        hairyarm(TAN16, PA); X('gown', -5, 17, RU, t=4, b=3); [S(q, 7, 0.5, 0.45) for q in ('~10,6 36,12 62,6', '~-60,8 -34,12 -10,6')]; P('~-76,15! -50,12 -30,17! 0,13 20,17! 44,12 76,15! 76,28! 58,31! 40,25 24,32! 0,27 -20,31! -44,26 -76,28!', YE, t=5.5, b=3); wr('gown', 17, 28, 5, 3, d=0.5, l=0.4, s=5); I('~-74,27 -44,25 -20,30 0,26 24,31 40,24 58,30 74,27', 1.6, D(YE, 0.4))
        X('gown', 35, 49, 'leather:6c3a2a', t=6, b=3); band('gown', 34, 37.5, YE, 7); band('gown', 46.5, 50, D(YE, 0.8), 7); S('~-70,42 0,44 70,42', 5, 0.45, 0.4); [(P(f'{x-5},{y-1.6} {x+5},{y-1.6} {x+5},{y+1.6} {x-5},{y+1.6}', 'bone:d8b89c', t=8, b=1.5)) for x in (34,) for y in (40, 44.5)]
    with gloves(off=0.018, flare=[(62, 0.032), (78, 0.016), (100, 0.004), (110, 0.004), (132, 0.002), (134, 0), (170, 0)]):
        paws(TAN16, 'flesh:84766a'); X('hand', 64, 126, RU, t=4, b=3); [(P(f'~-76,{y}! 0,{y+2} 76,{y}! 76,{y+6}! 0,{y+8} -76,{y+6}!', D(RU, k), t=5.5, b=2.5), I(f'~-74,{y+.8} 0,{y+2.8} 74,{y+.8}', 1.5, YE)) for y, k in ((70, 0.75), (79, 1.15), (88, 0.75))]; band('hand', 62, 68, YE, 7)
        P('~8,106! 24,98 40,106! 56,99 68,108! 62,122! 50,116 40,130! 28,118 16,124!', YE, t=6, b=3); [S(q, 5, 0.5, 0.45) for q in ('~18,108 36,114 58,108', '~24,116 40,120 56,114')]; wr('hand', 98, 124, 7, 5, d=0.5, l=0.4, s=6); [P(f'{x-2},{y-2.6} {x+8},{y-2.6} {x+8},{y+2.6} {x-2},{y+2.6}', 'gold:d8a040', t=8, b=1.5) for x, y in ((40, 74), (40, 83))]; band('hand', 123, 127, D(YE, 0.8), 5)
    with belt(off=0.034):
        X('belt', 107, 133, 'leather:5c2e1a', t=4, b=3); band('belt', 106, 111, YE); band('belt', 128, 134, D(YE, 0.85)); wr('belt', 112, 128, 8, 4, d=0.4, l=0.4, s=5); [P2(f'{x},113! {x+5},113! {x+5},126! {x},126!', 'gold:c08c34', t=6, b=2) for x in (70, 80, 90, 150, 160)]
        P('~-34,109! -14,107 0,111 14,107 34,109! 30,120 34,131! 14,132 0,140! -14,132 -34,131! -30,120', 'gold:a87830', t=7, b=4); [(I(q, 3, 'gold:5c3c10'), I(q, 1.7, 'gold:ecc468')) for q in two('~4,113 14,112 22,116 14,121 6,119', '~4,125 16,124 26,128', '~26,112 28,118')]; pl('~0,113! 5,120 0,130! -5,120', 'gold:f0d080', 'gold:fff0b8', 10, 3, 1)
    with hips(): hip('leather:74341e'); furs(-14, 14, 132, 146, 30, ['leather:3c1c10', 'leather:a05c30'], 4, 10, 1.6); P2('~56,130! 100,126! 104,140! 72,156! 52,150!', YE, t=5, b=3); I2('~57,131 53,149 72,155 104,140', 1.5, D(YE, 0.4)); P2('~150,134! 112,128! 106,146! 140,160! 158,154!', YE, t=5, b=3); I2('~150,135 157,153 140,159 107,146', 1.5, D(YE, 0.4)); [P2(f'{x},{y-3}! {x+5},{y-3}! {x+5},{y+4}! {x},{y+4}!', D(YE, 0.55), t=6, b=1.5) for x, y in ((66, 140), (76, 138), (86, 135), (120, 141), (130, 145), (140, 148))]
    with legs():
        thigh('leather:74341e', 6); P('~14,6! 60,6! 56,30 44,50! 30,56! 34,38 20,24!', YE, t=5, b=3); I('~15,7 21,24 35,38 31,55', 1.6, D(YE, 1.4)); I('~59,7 55,30 43,49', 1.6, D(YE, 0.4)); P('~-34,36! -6,20 12,12! 18,24! 0,36 -26,52!', YE, t=5, b=3); I('~-33,37 -6,21 12,13', 1.5, D(YE, 1.4)); [P(f'{x},{y}! {x+4},{y-2}! {x+7},{y+6}! {x+3},{y+8}!', D(YE, 0.5), t=6, b=1.5) for x, y in ((-26, 36), (-16, 30), (-6, 24), (4, 19), (28, 16), (36, 26), (40, 38), (48, 14), (48, 28))]
        [(P(f'~-69,{y}! 0,{y+3} 69,{y}! 69,{y+4}! 0,{y+7} -69,{y+4}!', YE, t=6, b=2), I(f'~-68,{y+3.4} 0,{y+6.4} 68,{y+3.4}', 1.2, D(YE, 0.4))) for y in (54,)]
    with boots(off=0.018, flare=[(56, 0.010), (72, 0.004), (88, 0.002), (155, 0)]):
        hooves('leather:3a2a26', 'bone:a8a094'); B = 'leather:6c3220'; P('~-69,58! 0,62 69,58! 69,90! 33,93 18,104 0,126! -18,104 -33,93 -69,90!', B, t=4, b=3); [(band('boot', y, y + 3.4, YE, 6), wr('boot', y + 4, y + 10, 3, y, d=0.5, l=0.4, s=5)) for y in (58, 69, 80)]; [P(f'{x},{y}! {x+6},{y}! {x+6},{y+5}! {x},{y+5}!', 'gold:c08c34', t=6, b=1.5) for x in (30, 40) for y in (63.4, 74)]; stitch('~-68,86 -33,89 -20,98', YE, 5, 1.2); stitch('~68,86 33,89 20,98', YE, 5, 1.2)
    brow('cloth:e03414', 'gold:c86818', 'gold:f0dcb8', 'gold:e8a430', 'cloth:d8442c', 'cloth:5c84a0')

# ── Fleet Master Seahorn ─────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather823', 'rogue'):   # a white shirt laced at the neck, yellow breeches, a black and white hat turned up at the front with the skull and bones
    WH, YL, NV = 'flesh:ccd8f0', 'cloth:c0a03c', 'cloth:20225c'; SK_ = TAN4
    with chest(off=0.022, flare=[(0, 0), (90, 0.004), (112, 0.012), (124, 0.006)]):
        X('torso', -4, 126, WH, t=3); P('~-30,-5! 30,-5! 22,16 12,34 0,48! -12,34 -22,16', SK_, t=3.5, b=1); furs(-22, 22, 0, 32, 70, [D(SK_, 1.5), D(SK_, 0.7)], 4, 9, 1.4); P2('~28,-5! 46,-5! 42,14 26,40 6,62! 0,60! 0,46! 14,32 22,14', D(WH, 1.12), t=6, b=3); I2('~45,-4 41,14 25,40 6,61', 1.6, D(WH, 0.55)); I2('~29,-4 23,14 14,33 1,47', 1.8, D(WH, 0.5))
        [S2(q, w, 0.55, 0.3) for q, w in (('~52,20 46,40 28,60', 9), ('~20,68 44,74 74,66', 8), ('~66,14 74,40 66,62', 9), ('~188,20 178,56 186,92', 9), ('~156,14 150,50 134,72', 9))]; [S2(f'~{x},{84+(x%3)*4} {x+2},102 {x-1},124', 5, 0.55, 0.3) for x in range(8, 200, 13)]; [Z2(f'~{x},90 {x+6},90 {x+7},124 {x},124', 1.1, 2) for x in range(12, 196, 26)]; X('torso', 120, 127, 'cloth:8094b0', t=2)
        TC = 'leather:b07c3c'; [(I(f'~{-x},{y} 0,{y+5} {x},{y+1}', 3, D(TC, 0.3)), I(f'~{-x},{y} 0,{y+5} {x},{y+1}', 1.8, TC)) for x, y in ((22, 14), (17, 24), (12, 34))]; [(I(q, 3, D(TC, 0.3)), I(q, 1.8, TC)) for q in ('0,46! -9,54!', '0,46! 9,54!', '~-16,10 -19,24 -17,34')]; O(0, 46, 2.6, TC); [O2(x, y, 2, D(TC, 0.6)) for x, y in ((18, 31), (14, 39))]
    top(WH)
    with gown(off=0.018, flare=[(0, 0.0), (40, 0.004), (80, 0.014), (94, 0.008), (100, 0.008), (112, 0.016)]):
        X('gown', -5, 112, WH, t=3, b=2); wr('gown', 6, 92, 14, 4, d=0.5, l=0.28); [S(q, 9, 0.5, 0.3) for q in ('~8,20 34,34 64,26', '~10,58 36,64 62,56', '~-60,62 -36,58 -10,64', '~20,70 26,84 22,96', '~48,70 52,84 46,96')]; Z('~18,4 56,4 54,28 20,28', 1.12, 7); X('gown', 96, 113, D(WH, 1.08), t=5, b=3); band('gown', 97, 101, 'gold:b08c44', 7); I('-73,111 73,111', 1.6, D(WH, 0.5)); [S(f'~{x},102 {x+1},111', 4, 0.4, 0.3) for x in range(-66, 72, 14)]
    with gloves(off=0.018): paws(SK_, 'flesh:7c7068', 116)
    with belt(off=0.034):
        B = 'leather:483a34'; X('belt', 107, 133, B, t=4, b=3); band('belt', 106, 111, 'cloth:7488a8'); band('belt', 125, 129, 'cloth:b4b0a8', 5); band('belt', 129, 134, D(B, 0.7)); wr('belt', 112, 124, 8, 4, d=0.4, l=0.5, s=4); stitch('-200,113.5 200,113.5', 'cloth:a09484', 6, 1); buckle(0, 119, 17, 11, 'steel:9ca49c', 3.6); I('-15,109.5 15,109.5', 1.2, 'steel:e8f0e8'); O(20, 119, 1.8, 'black'); O(27, 119, 1.8, 'black')
    with hips():
        hip(YL); [S2(q, 7, 0.9, 1.0) for q in ('~14,134 30,146 52,160',)]; [P2(f'{x-3},122! {x+3},122! {x+3},136! {x-3},136!', D(YL, 0.8), t=5, b=1.5) for x in (36, 84, 150)]; I('~3,128 6,146 1,158', 1.6, D(YL, 0.45)); I2('96,126 100,178', 2, D(YL, 0.4)); [I2(f'{94},{y} {104},{y+2}', 2, 'leather:8c5c1c') for y in range(132, 178, 6)]
    with legs(off=0.014):
        thigh(YL, 5, y1=66, n=9); [(I(f'{x},-4 {x},66', 2, D(YL, 0.4)), [(O(x + (4 if i % 2 else -4), y, 2.6, 'leather:5c3810'), O(x + (4 if i % 2 else -4), y - .4, 1.7, 'gold:cc8c30')) for i, y in enumerate(range(0, 64, 5))]) for x in (35,)]; I('-30,-4 -30,66', 1.6, D(YL, 0.45)); X('leg', 60, 66, D(YL, 0.8), t=4, b=2)
    with boots(off=0.02, flare=[(50, 0.020), (62, 0.018), (70, 0.006), (90, 0), (155, 0)]):
        hooves('leather:322a24', 'bone:7c6c62'); K = 'leather:3c3c42'; P('~-69,50! 0,54 69,50! 69,90! 33,93 18,104 0,126! -18,104 -33,93 -69,90!', K, t=4, b=3); wr('boot', 54, 88, 10, 4, d=0.4, l=1.1, s=7); P('~-69,60! -40,64 -18,60! 0,66 18,62! 40,58 69,62! 69,72! 44,68 22,74! 0,77 -20,71! -44,74 -69,70!', 'flesh:e4e8f4', t=7, b=2); [S(q, 5, 0.55, 0.3) for q in ('~-66,66 -40,69 -20,65', '~22,68 44,63 66,67')]; I('~-68,51.5 0,55.5 68,51.5', 1.6, D(K, 2.0)); [S(q, 6, 0.5, 1.2) for q in ('~-60,80 -40,84 -22,80', '~22,82 40,78 60,83')]
    # the hat: a crown, and a brim turned straight up before it, trimmed in white fur
    with helm(off=0.040): X('head', -4, 92, NV, t=3, b=2); [S(f'~{x},10 {x+5},50 {x},90', 9, 0.4, 0.4) for x in range(-280, 290, 40)]; X('head', 84, 98, 'leather:2c2418', t=5, b=3); I('-294,86 294,86', 1.6, 'leather:745c34')
    up_ = lambda k: ' '.join(f'{0.44*math.sin(q)*(1+0.10*k):.3f},{1.79+k*(0.30*max(math.cos(q),0)**0.7+0.09)-0.02*(1-math.cos(q)):.3f},{0.03+0.42*math.cos(q)+0.05*k:.3f}' for q in np.radians(np.linspace(-112, 112, 15)))
    with form(up_(1.0), up_(0.66), up_(0.33), up_(0.0), slot='head', on='head', both=False, thick=0.03, step=(8, 12)):
        P('~-50,0! 50,0! 50,80! -50,80!', NV, t=4, b=4); [S(q, 7, 0.5, 0.5) for q in ('~-40,20 -36,50 -40,78', '~40,20 36,50 40,78', '~-24,24 -22,50 -26,78', '~24,24 22,50 26,78')]; P('~-50,0! 50,0! 50,16! 0,13 -50,16!', 'bone:ccc8c4', t=7, b=4); furs(-49, 49, 0, 9, 110, ['bone:e4e0dc', 'bone:9c9894', 'bone:f4f0ec'], 3, 8, 1.6, 0.5); I('~-49,17 0,14 49,17', 1.6, 'black:0c0c24'); band_ = 'leather:4c3c20'; P('-50,72! 50,72! 50,80! -50,80!', band_, t=6, b=2)
        BO = 'bone:ece8e0'; [(I(q, 6.0, 'black:0c0c24'), I(q, 4.0, BO)) for q in ('-10,34 10,64', '10,34 -10,64')]; [(O(x + d, y + e, 2.1, BO, ry=3.4)) for x, y in ((-10.5, 33), (10.5, 33), (-10.5, 65), (10.5, 65)) for d, e in ((-1.2, 2), (1.2, -2))]; O(0, 45, 6.6, 'black:0c0c24', ry=12.4); O(0, 44, 5.6, BO, ry=10.5); P('~-3.4,50! 3.4,50! 3,60! -3,60!', BO, t=8, b=1); [O(x, 45, 1.7, 'black:0c0c18', ry=3.2) for x in (-2.4, 2.4)]; O(0, 50.5, 0.8, 'black:0c0c18', ry=1.8); [I(f'{x},54.5 {x},60', 0.7, 'black:0c0c18') for x in (-1.5, 0, 1.5)]
    with form(' '.join(f'{0.47*math.sin(q):.3f},{1.86+0.02*math.cos(q):.3f},{-0.02-0.50*math.cos(q):.3f}' for q in np.radians(np.linspace(-80, 80, 11))), ' '.join(f'{0.36*math.sin(q):.3f},{1.80:.3f},{-0.0-0.38*math.cos(q):.3f}' for q in np.radians(np.linspace(-80, 80, 11))), slot='head', on='head', both=False, thick=0.03, step=(8, 20)): P('~-50,0! 50,0! 50,80! -50,80!', NV, t=4, b=4); P('-50,0! 50,0! 50,26! -50,26!', 'bone:ccc8c4', t=6, b=4)

# ── Torwa Pathfinder ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def dots_(x0, x1, y0, y1, dx, dy, m='steel:d4dce0', rx=1.9, ry=2.8, hot=None):
    """Rows of pearly studs."""
    for j, y in enumerate(np.arange(y0, y1, dy)):
        for i, x in enumerate(np.arange(x0 + (dx / 2 if j % 2 else 0), x1, dx)): O(x, y, rx + 0.9, 'black:0a100e', ry=ry + 0.9); O(x, y, rx, (hot if hot and (i + j) % 2 else m), ry=ry); O(x - .4, y - ry * .35, rx * .45, 'steel:ffffff')
def framed(m, dk, frame, d1, d2=None, knee_=None):
    """Breeches with studded panels framed in grey straps, a buckle at each outer corner."""
    thigh(m, 6); P('~-40,2! 0,8 40,2! 38,40! 0,46 -38,40!', dk, t=3, b=2); dots_(-32, 34, 14, 40, 9, 8, d1, 1.8, 2.6, d2); P('~42,2! 68,-2! 68,40! 42,40!', dk, t=3, b=2); P('~-44,2! -68,-2! -68,40! -44,40!', dk, t=3, b=2); dots_(46, 66, 14, 40, 9, 8, d1, 1.8, 2.6, d2); dots_(-64, -44, 14, 40, 9, 8, d1, 1.8, 2.6, d2)
    for q in ('~-69,3 -40,6 0,10 38,5 69,3', '~-69,44 -38,43 0,48 38,43 69,44'): I(q, 6, 'black:0c1212'); I(q, 4.2, frame); I(q, 1.3, D(frame, 1.7))
    for x in (-40, 40, 2): I(f'{x},4 {x},45', 5.4, 'black:0c1212'); I(f'{x},4 {x},45', 3.8, frame); I(f'{x-.8},4 {x-.8},45', 1.2, D(frame, 1.7))
    [(O(x, y, 5.4, 'black:0a0c0c'), O(x, y, 4.2, 'steel:dce0dc'), O(x, y, 1.9, 'black:1c2420'), O(x - 1.4, y - 1.6, 1, 'steel:ffffff')) for x, y in ((36, 6), (36, 44))]
    if knee_: P('~-69,54! 0,58 69,54! 69,70! 0,74 -69,70!', knee_, t=4, b=3); [S(q, 7, 0.5, 0.6) for q in ('~-40,62 0,66 40,61', '~-50,68 -10,70')]
with suit('leather824', 'rogue'):   # studded green hide in an orange harness, two plates of olive leather on each shoulder, teal shins
    GN, RD, BK = 'leather:1e5846', 'leather:a8482a', 'leather:141a18'; SK_ = TAN4
    with chest(off=0.024):
        X('torso', -4, 126, GN, t=3); P('~-40,-5! 40,-5! 32,12 18,26 0,32! -18,26 -32,12', SK_, t=3.5, b=1); furs(-32, 32, 0, 22, 70, [D(SK_, 1.5), D(SK_, 0.75)], 4, 9, 1.4); I('~-40,-4 -32,13 -18,27 0,33 18,27 32,13 40,-4', 3.4, D(GN, 1.6)); I('~-37,-4 -30,12 -17,25 0,30 17,25 30,12 37,-4', 1.4, D(GN, 0.4))
        for q in two('~22,60! 100,56! 100,126! 14,126!'): P(q, BK, t=2.5, b=1)
        P('~-24,62! 24,62! 14,126! -14,126!', BK, t=2.5, b=1); X('torso', 60, 126, BK, t=2, b=1); dots_(-36, 40, 38, 54, 9, 7); dots_(-90, 96, 74, 108, 10, 8); dots_(104, 200, 74, 108, 10, 8); dots_(-200, -100, 74, 108, 10, 8); dots_(66, 130, 6, 50, 11, 9, ry=2.2); dots_(-128, -62, 6, 50, 11, 9, ry=2.2)
        [(P(q, 'cloth:4c6058', t=5, b=3), ) for q in ('~4,62! 14,60! 36,84 42,122! 28,122! 22,94', '~-4,62! -14,60! -36,84 -42,122! -28,122! -22,94')]; [S2(q, 5, 0.6, 0.7) for q in ('~10,64 28,88 34,120',)]; [(P(q, 'cloth:4c6058', t=5, b=3)) for q in ('~196,62! 186,60! 166,84 160,122! 174,122! 180,94', '~-196,62! -186,60! -166,84 -160,122! -174,122! -180,94')]; [S2(q, 5, 0.6, 0.7) for q in ('~190,64 172,88 167,120',)]
        for x in (50, 152): P2(f'~{x-9},-5! {x+9},-5! {x+8},60 {x+7},126! {x-7},126! {x-8},60', RD, t=7, b=3); I2(f'~{x-7},-4 {x-6},60 {x-5},126', 1.6, D(RD, 1.6)); I2(f'~{x+7.5},-4 {x+6.5},60 {x+5.5},126', 1.6, D(RD, 0.4)); S2(f'~{x},0 {x+1},60 {x-1},124', 5, 0.35, 0.5)
        P('~-203,50! -150,54 -100,50 -50,48 0,56! 50,48 100,50 150,54 203,50! 203,63! 150,66 100,62 50,60 0,68! -50,60 -100,62 -150,66 -203,63!', RD, t=8, b=3); I('~-200,51.5 -150,55.5 -100,51.5 -50,49.5 0,57.5 50,49.5 100,51.5 150,55.5 200,51.5', 1.8, D(RD, 1.7)); I('~-200,62 -150,64.6 -100,60.6 -50,58.6 0,66.6 50,58.6 100,60.6 150,64.6 200,62', 1.6, D(RD, 0.4))
        [(O(x, y, 5.2, 'black:1c0c08'), O(x, y, 4.2, 'steel:ccd0d0'), O(x - 1, y - 1.2, 1.4, 'steel:ffffff')) for x, y in ((50, 54), (-50, 54), (100, 56), (-100, 56), (152, 59), (-152, 59))]; ring(0, 60, 9, 'steel:b8c0c4', 3.6); O(0, 66, 4.6, 'steel:e8ecec'); O(-200, 58, 9, 'steel:c0c8c8'); O(200, 58, 9, 'steel:c0c8c8')
    top(SK_)
    with gown(off=0.012): hairyarm(SK_, D(SK_, 1.5))
    with gloves(off=0.018, flare=[(62, 0.012), (80, 0.008), (100, 0.004), (128, 0.004), (134, 0), (170, 0)]):
        paws(SK_, 'flesh:7c7068'); TE = 'cloth:1c8c68'; R2 = 'leather:5c2418'; quills('hand', 72, 12, ['cloth:1c7c5c', 'cloth:2c9c74', 'cloth:145c44'], 9, 5, r=0.6); X('hand', 70, 100, TE, t=4, b=3); Z('~-73,84 73,84 73,92 -73,92', 1.55, 4); wr('hand', 82, 98, 6, 4, d=0.4, l=0.8, s=6); X('hand', 98, 127, R2, t=4.5, b=3); wr('hand', 100, 124, 7, 4, d=0.5, l=0.5, s=7); I('-73,98 73,98', 2.4, D(R2, 0.45)); zg('hand', 126, 4, D(R2, 1.15), 18, 3, h=3)
        P('~-76,73! 0,76 76,73! 76,81! 0,84 -76,81!', RD, t=7, b=3); I('~-73,74.4 0,77.4 73,74.4', 1.6, 'gold:d8b090'); I('~-73,80.4 0,83.4 73,80.4', 1.4, D(RD, 0.4)); ring(36, 79, 6.6, 'steel:d8dcdc', 3); O(36, 79, 2.6, RD)
    with belt(off=0.034): X('belt', 107, 133, RD, t=4, b=3); band('belt', 106, 111, D(RD, 1.25)); band('belt', 129, 134, D(RD, 0.8)); wr('belt', 112, 128, 8, 4, d=0.35, l=0.4, s=5); [(O(x, 120, 6.6 if x else 9, 'black:1c0c08'), O(x, 120, 5.4 if x else 7.8, 'steel:c4caca'), O(x - 1.5, 118, 1.8, 'steel:ffffff')) for x in (-180, -130, -86, -42, 0, 42, 86, 130, 180)]
    with hips(): hip(GN); P('~-22,128! 22,128! 14,179! -14,179!', D(GN, 0.45), t=2, b=3); [(I2(q, 5.6, 'black:0c1212'), I2(q, 4, 'steel:707c78'), I2(q, 1.2, 'steel:c8d0cc')) for q in ('~30,132 60,146 98,140', '~110,142 150,150 196,144')]; Z2('~130,126 190,126 186,140 134,140', 1.5, 6); dots_(40, 96, 156, 176, 10, 8, 'gold:c8b478'); dots_(-94, -36, 156, 176, 10, 8, 'gold:c8b478'); [dots_(a, b, 156, 176, 10, 8, 'gold:c8b478') for a, b in ((106, 184), (-184, -106))]; Z2('~186,150 204,150 204,179 190,179', 0.7, 4); [(I2(f'{x},146 {x},178', 5.4, 'black:0c1212'), I2(f'{x},146 {x},178', 3.8, 'steel:707c78')) for x in (34, 100, 188)]
    with legs(): framed(GN, 'leather:16382e', 'steel:6c7874', 'gold:c8b880', 'steel:d0dcd4', 'leather:1c5c48')
    with boots(off=0.02, flare=[(48, 0.024), (62, 0.018), (72, 0.004), (90, 0), (155, 0)]):
        hooves('leather:342c26', 'bone:84766c'); P('~-69,58! 0,62 69,58! 69,92! 33,95 18,106 0,128! -18,106 -33,95 -69,92!', 'cloth:1a7858', t=3, b=2); wr('boot', 70, 90, 7, 4, d=0.45, l=0.7, s=7); P('~-69,51! -36,56 0,52! 36,56 69,51! 69,68! 36,72 0,68 -36,72 -69,68!', 'leather:8c3424', t=6, b=4); wr('boot', 56, 68, 5, 4, d=0.5, l=0.6, s=6); I('~-68,52.5 -36,57.5 0,53.5 36,57.5 68,52.5', 1.6, 'leather:c87050')
    OV = 'leather:544e1e'
    for rows, o in (((ar(0.44, 1.27, 1.04, 0.20), ar(0.57, 1.18, 0.98, 0.22), ar(0.69, 1.02, 0.90, 0.19)), ((-30, 46), (0, 50), (30, 46), (-14, 28), (14, 28))), ((ar(0.17, 1.41, 1.23, 0.16), ar(0.31, 1.43, 1.17, 0.22), ar(0.47, 1.33, 1.10, 0.24), ar(0.61, 1.17, 1.02, 0.21)), ((-30, 20), (0, 18), (30, 20), (-34, 48), (-12, 46), (12, 46), (34, 48), (-22, 64), (22, 64)))):
        with form(*rows, thick=0.035):
            P('~-50,0! 0,-2 50,0! 50,66! 24,76 0,80! -24,76 -50,66!', OV, t=6, b=6); I('~-49,65 -24,74 0,78 24,74 49,65', 2.6, D(OV, 1.5)); I('~-48,60 -24,69 0,73 24,69 48,60', 1.6, D(OV, 0.4)); I('-49,2 49,2', 2.4, D(OV, 1.6)); [S(q, 9, 0.45, 0.45) for q in ('~-40,10 -36,34 -42,58', '~40,10 36,34 42,58', '~-20,34 0,30 20,34')]; Z('~-24,8 24,8 26,34 -26,34', 1.25, 9); scr(-46, 4, 46, 70, OV, 26, 4)
            for x, y in o: O(x, y, 5.6, 'black:1c1a08', ry=4.8); O(x, y, 4.4, 'steel:b4c4bc', ry=3.7); O(x - 1.3, y - 1.1, 1.6, 'steel:f4fcf8', ry=1.2)

# ── Shado 'Fitz' Farstrider ──────────────────────────────────────────────────────────────────────────────────────────────────
def teeth_(s, y=30, w='gown'):
    """Two cords round the arm, beads on them, long claws hanging."""
    for a in (y, y + 12): q = f'~-73,{a} -30,{a+2} 0,{a} 36,{a+2} 73,{a}'; I(q, 4.6, 'black:241c2c'); I(q, 3, 'cloth:8480ac'); I(q, 1, 'cloth:c8c4e4')
    for i, x in enumerate(range(-64, 70, 16)):
        P(f'~{x-3},{y-2}! {x+3},{y-2}! {x+3},{y+14}! {x-3},{y+14}!', 'cloth:7c84bc', t=6, b=2); I(f'{x-1},{y-1} {x-1},{y+13}', 1.1, 'cloth:c8ccf0')
        if i % 3 == 1: O(x + 8, y + 1, 4.4, 'black:0c2828', ry=3); O(x + 8, y + 1, 3.4, 'gem:3c9c9c', ry=2.2); O(x + 8, y + 13, 4, 'gem:a85070', ry=2.4)
        P(f'~{x-4},{y+13}! {x+4},{y+13}! {x+4},{y+20} {x-1},{y+29}! {x-3},{y+20}', 'black:1c140c', t=6, b=1); P(f'~{x-3},{y+13}! {x+3},{y+13}! {x+3},{y+20} {x-.6},{y+27}! {x-2.4},{y+20}', 'bone:e4dcc0', t=8, b=2.5)
def crackle(m, line, dk, seed=1, y0=0, y1=60):
    """Hide in great overlapping plates, each with a pale worn edge."""
    for i, y in enumerate(range(y0, y1, 13)):
        for x in (-66 + (i % 2) * 11, -44 + (i % 2) * 11, -22 + (i % 2) * 11, (i % 2) * 11, 22 + (i % 2) * 11, 44 + (i % 2) * 11): q = f'~{x-12},{y+1}! {x-3},{y-2} {x+11},{y+2}! {x+13},{y+13} {x+4},{y+18}! {x-9},{y+15}!'; P(q, D(m, 0.8 + 0.35 * ((x * 7 + y) % 5) / 5), t=4 + (y1 - y) * 0.03, b=4); I(f'~{x+13},{y+12} {x+4},{y+17} {x-9},{y+14}', 1.7, line)
with suit('leather825', 'rogue'):   # bare to the waist, claws strung on his arms, a snarling beast's mask with eyes of fire
    PA, RD = 'bone:e0c8a0', 'leather:6c1c14'
    with chest(off=0.016): breast(TAN7, hair=True, pale=PA)
    top(TAN7)
    with gown(off=0.012): hairyarm(TAN7, D(PA, 0.9)); teeth_(TAN7, 24)
    with bracers(off=0.022, flare=[(64, 0.010), (76, 0.004), (115, 0)]): tribal_('fore', 70, 104, 9, 9)
    with gloves(off=0.018): paws(TAN7, 'flesh:8c7868')
    with belt(off=0.034): X('belt', 107, 133, 'cloth:3c4c70', t=4, b=3); band('belt', 105, 111, 'cloth:c07468', 6); band('belt', 129, 134, 'leather:4c3024'); [(P(f'~{x-5},114! {x+5},114! {x+5},126! {x-5},126!', 'leather:8c5428', t=5.5, b=2), cross(x, 120, 3, 3.4, 'leather:d09448', 1.4)) for x in range(-190, 191, 20) if abs(x) > 26]; [(P(f'{x-6},113! {x+6},113! {x+6},127! {x-6},127!', 'black:14141c', t=6, b=1), P(f'{x-5},114! {x+5},114! {x+5},126! {x-5},126!', 'steel:a4a8b4', t=7, b=2), I(f'{x},115 {x},125', 1.5, 'steel:4c505c')) for x in (-14, 0, 14)]
    with hips(): hip('leather:4c2c20'); P('~-20,118! 20,118! 12,179! -12,179!', 'leather:9c7450', t=4, b=3); [S(q, 6, 0.9, 0.9) for q in ('~-6,124 -4,150 -8,176', '~7,124 5,150 8,176')]; P2('~20,124! 40,128! 26,160 14,179! 12,179!', RD, t=3.5, b=2); [(P2(q, 'leather:54362a', t=5, b=4), I2(q, 1.5, 'leather:b08474', closed=True)) for q in ('~44,130! 74,126! 78,146 54,156!', '~78,128! 112,126! 114,148 84,152!', '~46,160! 76,152! 84,172 56,179!', '~88,156! 118,152! 122,176 92,179!', '~126,128! 160,130! 158,150 130,154!', '~132,158! 164,154! 168,176 136,179!')]; P2('~172,128! 200,126! 200,179! 180,179!', RD, t=4, b=3)
    with legs():
        thigh('leather:44281e', 6); crackle('leather:54362a', 'leather:b08474', None, 1, 0, 50); P('~-69,-4! -46,-4! -50,30 -58,52 -69,56!', RD, t=6, b=3); S('~-60,0 -62,40', 6, 0.5, 0.4); P('~-20,46! 0,40 20,46! 24,60 0,74! -24,60', 'leather:3c1410', t=7, b=5, dome=True); P('~-14,50! 0,46 14,50! 16,60 0,69! -16,60', 'glow:b8380c', t=8, b=4); Z('~-6,56 6,56 4,64 -4,64', 1.6, 2.5); I('~-20,47 0,41 20,47', 2, 'leather:c89880')
    with boots(off=0.022, flare=[(50, 0.024), (64, 0.01), (82, 0.004), (96, 0), (155, 0)]): hooves('leather:3a2620', 'bone:98897c', 80); tribal_('boot', 56, 84, 11, 9)
    M1, M2, HOT = 'leather:70441e', 'leather:a0682c', 'glow:ff7c1c'
    with helm(off=0.045):
        P('~-120,62! -60,40 0,34 60,40 120,62! 128,110 122,160! 108,150! 104,176! 88,164! 80,186! 60,176! 46,190 0,194 -46,190 -60,176! -80,186! -88,164! -104,176! -108,150! -122,160! -128,110', M1, t=4, b=4, pat=('fur', 8)); furs(-118, 118, 48, 158, 260, [D(M1, 0.6), D(M1, 1.35), M2], 5, 14, 1.8, 0.5)
        P('~-54,100! -20,90 0,94 20,90 54,100! 40,120 16,128 14,176 0,184 -14,176 -16,128 -40,120', M2, t=6, b=5, pat=('fur', 5)); [S(q, 6, 0.6, 0.4) for q in ('~-20,98 -8,108 -6,124', '~20,98 8,108 6,124', '~0,92 0,112')]; [O(x, y, 2.6, 'leather:5c3414') for x, y in ((-26, 92), (-10, 84), (10, 84), (26, 92), (-18, 72), (18, 72), (0, 76))]
        P2('~6,146! 30,116 88,96! 84,124 60,146 24,154!', 'leather:c86c20', t=6.5, b=6); P2('~12,144! 38,120 80,104! 78,122 58,140 28,148!', 'black:180804', t=7, b=2); P2('~18,142! 40,125 74,110! 70,123 54,136 32,143!', 'glow:e83008', t=8, b=1.5); P2('~28,139! 44,129 62,121! 58,128 48,134 38,138!', 'glow:ffd850', t=9, b=1); P('~-24,160! 0,154 24,160! 16,178 0,184! -16,178', 'leather:3c2214', t=8, b=4); [S2('~4,170 12,166 18,170', 4, 0.7, 0.4)]; [S(q, 5, 0.6, 0.5) for q in ('~-18,140 0,136 18,140', '~-16,148 0,145 16,148')];  P2('~4,132! 30,102 88,82! 86,98! 42,116 12,142!', D(M1, 0.8), t=11, b=5); [I2(q, 1.6, HOT) for q in ('~66,134 78,142 80,156', '~58,142 66,156', '~80,112 96,108')]
        [(P2(q, D(M1, 0.55), t=6, b=2)) for q in ('~4,152! 14,158 18,166! 6,170!', )]; [I2(q, 1.6, D(M1, 0.5)) for q in ('~18,146 34,160 40,178', '~22,140 46,154 56,170')]
    [halo(f'{x},1.70,0.42', 0.11, 'ff6818', slot='head', on='head', both=False, alpha=0.55) for x in (-0.17, 0.17)]
    g = rnd(5)
    for i, x in enumerate((0, 0.09, 0.18, 0.26, 0.05, 0.14, 0.23)):
        h = (2.40, 2.36, 2.27, 2.14, 2.33, 2.28, 2.18)[i]; z = 0.24 if i < 4 else 0.08
        for s_ in ((1,) if x == 0 else (1, -1)): leaf(f'{x*s_:.2f},1.92,{z:.2f}', f'{x*s_*1.35:.2f},{h:.2f},{z-0.10:.2f}', 0.07, f'{0.2*s_},0.1,1', [M1, D(M1, 0.75), M2][i % 3], None, prof=(0.8, 1.0, 0.6, 0.04), bend=0.03, thick=0.014, nicks=1, **{**HEA, 'both': False})
    for i, (a_, b_, w_) in enumerate((('0.36,1.86,0.16', '0.62,1.88,0.02', .06), ('0.38,1.76,0.18', '0.66,1.68,0.04', .06), ('0.38,1.64,0.20', '0.64,1.50,0.10', .06), ('0.36,1.54,0.22', '0.54,1.32,0.18', .055), ('0.32,1.94,0.10', '0.52,2.08,-0.04', .06))): leaf(a_, b_, w_, '0.3,0.2,1', [M1, D(M1, 0.7), M2][i % 3], None, prof=(0.8, 1.0, 0.6, 0.04), bend=0.03, thick=0.014, nicks=1, **HEA)
    horn('0.24,1.90,0.34 0.36,2.02,0.42 0.44,2.10,0.46', [0.085, 0.05, 0.006], D(M1, 0.7), sides=4)

# ── Roanauk Icemist ──────────────────────────────────────────────────────────────────────────────────────────────────────────
TK, INK, PW = sk(0xaaa188), 'cloth:4c5478', 'bone:c8c4b8'
def ink(*qs, w=3.4): [(I(q, w + 1, D(INK, 0.75)), I(q, w, INK)) for q in qs]
with suit('leather831', 'rogue'):   # a Taunka: shaggy and pale, tattooed in slate blue over breast, back and arms; navy hide, bandaged shins
    with chest(off=0.016):
        breast(TK, hair=True, pale=PW)
        ink(*two('~14,40 30,34 52,40 60,56 48,70 28,66 20,54', '~26,46 40,44 48,54 40,61 30,56', '~60,30 76,40 80,60 70,82', '~66,34 84,46 88,66 80,90', '~16,74 28,82 32,100 24,118', '~34,74 46,86 48,104 40,120', '~56,78 66,92 64,112', '~10,44 6,58 12,70', '~188,40 168,34 146,44 140,64 152,80 172,78', '~184,52 168,48 156,58 160,68 174,68', '~192,30 194,60 188,90 192,120', '~180,88 168,100 170,118', '~160,90 148,104 150,122', '~134,40 124,60 128,90'))
        [P2(q, INK, t=1, b=0.5) for q in ('~56,30! 72,34 66,46 54,42', '~44,72! 56,70! 50,84', '~78,66 90,70 84,86 74,82', '~150,40! 164,42! 156,52 146,54', '~176,84! 186,86! 182,100', '~140,72 150,84 144,96 134,90')]; [I2(f'{x},{y} {x+3},{y+5}', 1.3, D(TK, 1.4)) for x, y in ((60, 34), (64, 36), (68, 38), (48, 74), (82, 70), (82, 76), (152, 44), (158, 45), (142, 80))]; furs(-196, 196, 0, 116, 260, [TK, D(TK, 1.3), D(TK, 0.75)], 31, 7, 0.8)
    top(TK)
    with gown(off=0.014):
        hairyarm(TK, PW); [(P(f'~-76,{a}! 0,{a+3} 76,{a}! 76,{b}! 0,{b+3} -76,{b}!', INK, t=1, b=0.5), I(f'~-74,{a+3} 0,{a+6} 74,{a+3}', 1.4, D(TK, 1.2)), I(f'~-74,{b-3} 0,{b} 74,{b-3}', 1.4, D(TK, 1.2)), [I(f'~{x},{b-4} {x+7},{(a+b)/2+1} {x+14},{b-4}', 1.6, D(TK, 1.25)) for x in range(-72, 70, 16)]) for a, b in ((28, 44),)]; ink('~10,62 30,58 54,62 64,74 50,84 26,82 12,74', '~24,70 36,66 48,72 38,76', '~-60,66 -36,60 -14,66', '~-60,74 -36,70 -12,76', '~-50,82 -30,80 -14,86', w=3); [ink(f'{x},{y} {x+4},{y+6}', w=1.6) for x, y in ((14, 78), (22, 84), (32, 86), (42, 87), (52, 84), (60, 78))]; furs(-70, 70, 20, 90, 90, [D(TK, 1.3), D(TK, 0.75)], 41, 7, 0.8)
    with gloves(off=0.022): paws(TK, D(TK, 0.9), 124, 92)
    with belt(off=0.036):
        X('belt', 108, 133, 'leather:2c2a34', t=4, b=3); P('-203,103 203,103 203,110 -203,110', 'bone:a89c84', t=6, b=3); furs(-200, 200, 102, 108, 200, ['bone:d8ccb4', 'bone:7c705c'], 5, 7, 1.6, 0.5); band('belt', 114, 120, 'leather:6c4c2c', 5); band('belt', 128, 134, 'leather:44342c'); P('~-30,107! 30,107! 28,136! 0,140 -28,136!', 'leather:1c1c28', t=7, b=3); [(I(f'{x},109 {x},136', 4, 'black:0c0c14'), I(f'{x},109 {x},136', 2, 'steel:5c6474'), O(x, 114, 3, 'steel:8c98a4'), O(x, 126, 3, 'steel:8c98a4')) for x in (-18, 0, 18)]
        [(I(q, 5.4, 'black:0c1418', closed=True), I(q, 3.4, 'steel:88b4c4', closed=True), I(q, 1, 'steel:e0f4fc', closed=True)) for q in ('~48,112! 68,112! 70,128! 48,128!', '~-48,112! -68,112! -70,128! -48,128!', '~140,112! 156,112! 156,128! 140,128!', '~-140,112! -156,112! -156,128! -140,128!')]
    NV = 'cloth:23233c'
    with hips(): hip(NV); X('torso', 124, 138, 'leather:4c4030', t=3.5, b=3); wr('torso', 126, 137, 7, 4, d=0.5, l=0.6, s=5); [(P(f'~{x-4},{y}! {x+4},{y}! {x},{y+13}!', 'black:0c0a10', t=5, b=1), P(f'~{x-3},{y}! {x+3},{y}! {x},{y+11}!', 'bone:dcd4c0', t=6, b=2.5)) for x, y in ((64, 134), (74, 135), (84, 134), (94, 135), (150, 135), (160, 136), (-64, 134), (-74, 135), (-84, 134), (-94, 135), (-150, 135), (-160, 136))]; [P2(q, 'leather:5c4c44', t=4, b=2, pat=('drake', 9, 9)) for q in ('~70,150! 120,148! 124,178! 78,178!',)]; [S2(q, 7, 0.8, 1.2) for q in ('~20,146 40,158 60,156', '~150,152 172,160 196,154')]
    with legs():
        thigh(NV, 6); P('~-8,-4! 50,-4! 58,20 44,36 14,40 -14,24', 'leather:6c5a50', t=4, b=2, pat=('drake', 9, 9)); I('~-14,24 14,40 44,36 58,20', 1.6, D(NV, 0.5)); [S(q, 7, 0.5, 0.8) for q in ('~-50,10 -40,24 -20,30', '~-54,30 -34,40 -10,44')]
        P('~-30,42! 0,36 32,42! 34,56 0,64! -30,56', 'cloth:7c2c1c', t=6, b=4); P('~-24,45! 0,40 26,45! 26,53 0,60! -24,53', 'cloth:c87c4c', t=7, b=2); P('~-19,47! 0,43 21,47! 20,52 0,57! -19,52', 'cloth:98a874', t=7.5, b=2); Z('~-8,47 10,47 8,53 -8,53', 1.5, 3); zg('leg', 58, 10, 'bone:b4ac98', 20, 3, t=6); furs(-64, 64, 56, 66, 90, ['bone:d8d0c0', 'bone:847c6c'], 4, 8, 1.8, 0.4)
    with boots(off=0.022, flare=[(46, 0.020), (60, 0.014), (80, 0.006), (96, 0), (155, 0)]):
        hooves('leather:6c4c24', 'leather:642c1a', 86); X('boot', 50, 84, 'leather:4c4448', t=3); [(P(f'~-69,{y+d}! -34,{y-d} 0,{y+d} 34,{y-d} 69,{y+d}! 69,{y+d+8}! 34,{y-d+8} 0,{y+d+8} -34,{y-d+8} -69,{y+d+8}!', c, t=5 + i * .2, b=3), S(f'~-66,{y+d+4} -34,{y-d+4} 0,{y+d+4} 34,{y-d+4} 66,{y+d+4}', 4, 0.5, 0.5)) for i, (y, d, c) in enumerate(((52, 2, 'cloth:8c7c74'), (61, -2, 'cloth:5c5458'), (69, 3, 'cloth:94847c'), (77, -1, 'cloth:544c54'), (85, 1, 'cloth:7c6c68')))]

# ── The Trolls ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
from suits_set_warrior import dish, deadface
T3, T1, T2, TF = sk(0x7474b8, 0.95), sk(0x638b8c), sk(0x579b80), sk(0x63ae97)
def bare_(s, y1=128): breast(s, y1); Z2('~8,18 26,14 24,50 10,56', 1.12, 6)
def slimarm(s, y1=115, spots=None):
    X('gown', -4, y1, s, t=0.6, b=0.5); muscles(s)
    if spots: g = rnd(3); [Z(G.circle(g.uniform(10, 66), g.uniform(4, 28), g.uniform(1.5, 3)), 0.62, 1.2) for _ in range(8)]
def fingers_(s, m, y, y0=100, x1=None):
    """A glove cut off at the knuckles."""
    X('hand', y0, 178, s, t=0.8); fing(D(s, 0.42)); X('hand', y0, y, m, t=3.5, b=3); wr('hand', y0 + 2, y - 2, 7, 3, d=0.45, l=0.4, s=6); I(f'-73,{y-1.4} 73,{y-1.4}', 1.8, D(m, 0.5)); I(f'-73,{y-3.6} 73,{y-3.6}', 1.2, D(m, 1.5)); [(O2(x, 146, 3, D(s, 0.4), ry=2.2)) for x in ()]
def barehands(s, y0=100): X('hand', y0, 178, s, t=0.8); fing(D(s, 0.42)); [S(q, 7, 0.3, 0.2) for q in ('~10,122 36,125 62,121', '~-60,120 -34,124 -8,121')]; [S(f'~{x-8},150 {x},152 {x+8},150', 3.5, 0.4, 0.35) for x in (2, 25, 48)]
def plankmask(blood=False):
    """A witch doctor's mask: two split planks painted white, standing a head's height over the brow, a grinning skull at their foot."""
    W_, WD = 'bone:dcd8cc', 'leather:4a3a32'; row = lambda w, y, z, b: ' '.join(f'{w*t:.3f},{y+(0.02 if t>0 else -0.02)*(y>2.3):.3f},{z-b*t*t:.3f}' for t in (-1, -.72, -.4, -.06, .06, .4, .72, 1))
    with form(row(.345, 2.46, .47, .15), row(.335, 2.22, .50, .16), row(.320, 1.98, .52, .18), row(.300, 1.74, .53, .20), row(.26, 1.56, .54, .20), row(.17, 1.41, .53, .10), slot='head', on='head', both=False, thick=0.03, hard=False, step=(10, 9)):
        P('~-50,5! -36,1! -18,4! -3,2! -1.6,30! 1.6,30! 3,-1! 20,2! 38,-2! 50,2! 50,62! 36,72! 0,80! -36,72! -50,62!', WD, t=4, b=3); g = rnd(4)
        for q in two('~-41,6! -28,4 -14,7 -5.5,5! -4.5,30 -5,50! -24,54 -40,50! -43,28'): P(q, W_, t=5.5, b=1.5)
        for x in np.linspace(-46, 46, 34): d = g.uniform(-1, 1); I(f'~{x:.1f},2 {x+d:.1f},26 {x*.96:.1f},52', g.uniform(0.4, 1.1), D(W_, g.uniform(0.62, 0.85)) if 5 < abs(x) < 42 else D(WD, g.uniform(0.5, 1.6)))
        [S(q, 5, 0.6, 0.5) for q in ('~-43,4 -44,30 -42,52', '~43,2 44,30 42,52')]; [I(q, w, 'black:241a18') for q, w in (('0,28 0,50', 2.4), ('~-30,4 -29,14 -31,20', 1.6), ('~26,2 25,12 27,16', 1.4), ('~-14,6 -15,12', 1.4))]; O(0, 40, 3, 'black:241a18', ry=4.6)
        if blood: [(I(q, 3.4, 'cloth:8c1814'), I(q, 1.4, 'cloth:c83028')) for q in ('~10,8 18,20 12,30', '~22,6 16,16 24,28', '~30,12 26,22')]; [P(q, 'cloth:8c1814', t=6, b=1) for q in ('~8,14! 20,10 16,20!', '~20,22! 28,18 24,30!')]
        P('~-46,54! -24,50 0,55 24,50 46,54! 44,62 30,66! 22,76 0,80 -22,76 -30,66! -44,62', W_, t=8, b=4); P2('~7,58! 20,52 38,53! 40,58 28,63 12,63!', 'black:14100e', t=9, b=1.5); P2('~4,54! 22,49 46,51! 42,54 24,53 8,57!', D(W_, 1.1), t=11, b=4); P('~0,59! 5,66! 0,64.5! -5,66!', 'black:14100e', t=9, b=1)
        P('~-24,66! 0,68 24,66! 18,77 0,79 -18,77!', 'black:14100e', t=9, b=1); [P(f'{x-2},{67+abs(x)*-.03:.1f}! {x+2},{67+abs(x)*-.03:.1f}! {x*.94:.1f},73!', D(W_, 1.12), t=11, b=1.5) for x in (-19, -14, -9, -4.5, 0, 4.5, 9, 14, 19)]; [P(f'{x-1.8},78.6! {x+1.8},78.6! {x},73.6!', D(W_, 1.05), t=11, b=1.5) for x in (-12, -7, -2.4, 2.4, 7, 12)]; [S2(q, 3.5, 0.6, 0.5) for q in ('~26,64 34,62 42,62', '~10,57 12,62 20,66')]
    with helm(off=0.022): X('head', 116, 122, 'leather:2c2220', t=4, b=2)

# ── Master Gadrin ────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather826', 'rogue'):   # a red vest torn at the arms, straps set with turquoise, a string of claws; feathered indigo cuffs on wrist and shin
    RD, ST_, BR = 'cloth:a01410', 'leather:5c4424', 'cloth:48302e'
    with chest(off=0.016): bare_(T3)
    with chest(off=0.026):
        P2('~200,-5! 40,-5! 38,30 26,58 0,82! 0,128! 200,128!', RD, t=4, b=3); [S2(q, w, 0.5, 0.4) for q, w in (('~10,98 40,92 90,96', 9), ('~8,110 50,106 100,112', 9), ('~60,40 70,64 60,90', 9), ('~190,30 176,60 188,104', 10), ('~150,24 144,56 130,80', 9))]; wr('torso', 14, 116, 14, 5, d=0.3, l=0.3, s=7); Z2('~140,20 184,20 180,70 144,64', 1.2, 9); [furs(*(sorted((s * 90, s * 112))), 6, 52, 60, [D(RD, 1.35), D(RD, 0.6)], 3, 8, 1.4, 0.6) for s in (1, -1)]
        P2('~26,-5! 58,-5! 56,24 46,50 26,72 0,84! 0,70! 18,58 28,38 28,16', ST_, t=6, b=3); [(I2(q, 4.4, 'black:1c1208'), I2(q, 2.8, 'bone:c4b494'), I2(q, 1, 'bone:f0e4c8')) for q in ('~29,-4 31,16 30,38 19,57 0,69', '~56,-4 54,24 44,49 25,70 0,82')]; I2('~43,-4 42,20 37,42 23,63 4,75', 1.6, D(ST_, 0.45))
        [(O2(x, y, 4.4, 'black:14100c', ry=5.4), O2(x, y, 3.3, 'gem:2c9c94', ry=4.2), O2(x - .8, y - 1.4, 1, 'steel:d8fcf8')) for x, y in ((43, 10), (41, 30), (31, 52))]; [O2(x, y, 2, 'gem:7c3c50') for x, y in ((43, 20), (37, 42), (22, 63))]; [stitch(f'~{s*49},-2 {s*47},24 {s*40},46 {s*24},66', 'bone:d8c8a4', 6, 1.4) for s in (1, -1)]
        I('~-34,58 -18,74 0,80 18,74 34,58', 2.6, 'black:1c1410'); I('~-34,58 -18,74 0,80 18,74 34,58', 1.4, 'leather:a08058'); [(P(f'~{x-4},{y-2}! {x+4},{y-2}! {x+3},{y+7} {x-1},{y+16}! {x-4},{y+7}', 'black:18100c', t=9, b=1), P(f'~{x-3},{y-1}! {x+3},{y-1}! {x+2.2},{y+7} {x-.6},{y+14}! {x-3},{y+7}', 'bone:ece0c4', t=11, b=2.5)) for x, y in ((-30, 62), (-21, 70), (-11, 76), (0, 79), (11, 76), (21, 70), (30, 62))]; [O(x, y, 2.4, 'gem:3c8c9c') for x, y in ((-26, 66), (-16, 73), (-5.5, 78), (5.5, 78), (16, 73), (26, 66))]
        P2('~150,-5! 196,-5! 190,8 168,26! 156,22! 170,8', ST_, t=6, b=3); I2('~152,-3 171,8 158,21', 1.8, 'bone:c4b494'); I2('~194,-3 189,8 169,24', 1.8, 'bone:c4b494')
    shoulder(T3)
    with gown(off=0.024):
        slimarm(T3, spots=True); P('~-76,36! 76,36! 76,54! -76,54!', 'leather:3c2a22', t=5, b=3, pat=('fur', 6)); zg('gown', 53, 8, 'leather:3c2a22', 12, 4, t=5); furs(-70, 70, 34, 52, 90, ['leather:1c1210', 'leather:644a3c'], 5, 9, 1.4); I('-73,38 73,38', 2, 'leather:1c1210'); [(P(f'~{x-3},38! {x+3},38! {x+1},24! ', 'black:18100c', t=6, b=1), P(f'~{x-2.4},50! {x+2.4},50! {x+2},34 {x+.4},25! {x-2},34', 'bone:e4d8bc', t=8, b=2.5)) for x in range(-66, 72, 22)]
    with bracers(off=0.018, flare=[(64, 0.004), (76, 0.002), (115, 0)]): tribal_('fore', 72, 93, 12, 4); quills('fore', 98, 9, FE_, 7, 3); P('-76,97 76,97 76,109 -76,109', IN_, t=4, b=2); quills('fore', 109, 10, FE_, 7, 6, t=5); [band('fore', y, y + 4, GD_, 8) for y in (95, 107)]
    with gloves(off=0.012): fingers_(T3, 'leather:34323a', 132)
    with belt(off=0.018): X('belt', 107, 136, BR, t=2, b=2); P('~-203,111! 0,113 203,111! 203,120! 0,122 -203,120!', 'cloth:ac9478', t=6, b=4); I('~-200,112.4 0,114.4 200,112.4', 1.6, 'cloth:d8c4a4'); I('~-200,119 0,121 200,119', 1.4, 'cloth:54402c'); [I(f'{x},113 {x+5},120', 1.2, 'cloth:6c5840') for x in range(-196, 198, 8)]; [S2(f'~{x},122 {x+3},128 {x},136', 5, 0.5, 0.5) for x in range(12, 196, 22)]
    with hips(): hip(BR); P('~-60,116! 60,116! 30,150 16,179! -16,179! -30,150', D(BR, 0.55), t=2.5, b=3); P2('~200,116! 160,116! 172,150 182,179! 200,179!', D(BR, 0.55), t=2.5, b=3); I2('~60,118 31,150 17,178', 1.4, D(BR, 1.4)); [S2(q, 7, 0.8, 0.8) for q in ('~10,130 20,146 14,170',)]; stitch('~104,122 100,150 104,178', D(BR, 0.35), 8, 2.2); stitch('~-104,122 -100,150 -104,178', D(BR, 0.35), 8, 2.2)
    with legs(): thigh(BR, 6, n=7); P('~-69,-4! -44,-4! -50,30 -46,50 -69,50!', D(BR, 0.55), t=2.5, b=2); stitch('~20,-2 26,20 22,44', D(BR, 0.35), 7, 2); X('leg', 46, 88, 'leather:78401c', t=3, b=3); wr('leg', 48, 74, 7, 4, d=0.55, l=0.5, s=7); I('~-68,47 0,49 68,47', 2, 'leather:4c2410'); S('~-60,60 0,64 60,60', 7, 0.6, 0.5)
    with boots(off=0.016, flare=[(56, 0.018), (68, 0.004), (96, 0.002), (155, 0)]): trollfeet(T3); tribal_('boot', 70, 92, 16, 6); quills('boot', 74, 18, ['bone:c4bca0', 'cloth:3c8c80', 'bone:a4a088', 'cloth:2c5c5c'], 6, 8, t=5); P('-69,70 69,70 69,75 -69,75', GD_, t=9, b=2.4); I('-66,71.6 66,71.6', 1.2, D(GD_, 1.5))
    plankmask(blood=True)

# ── Nimboya ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────
with suit('leather827', 'rogue'):   # an ochre yoke edged in yellow keys and sky blue over black studded hide, sleeves of hide and fur
    OC, YL, SB, BK = 'leather:7c5020', 'cloth:c8a838', 'cloth:4c94c8', 'leather:101614'
    ed = lambda q, w=4.6: (I(q, w + 2, 'leather:3c2408'), I(q, w, YL), I(q, w * .3, D(YL, 1.4)))
    with chest(off=0.024):
        X('torso', -4, 128, BK, t=2.5, b=2); dots_(8, 200, 84, 112, 11, 8, 'gold:d8a878', 2, 3, 'steel:f0f0e8'); dots_(-196, -6, 84, 112, 11, 8, 'gold:d8a878', 2, 3, 'steel:f0f0e8'); dots_(100, 200, 52, 84, 11, 9, 'steel:e8e8dc', 2, 3); dots_(-196, -96, 52, 84, 11, 9, 'steel:e8e8dc', 2, 3); [S2(q, 8, 0.4, 1.2) for q in ('~120,60 124,90 116,122', '~176,60 172,90 178,124', '~30,96 60,100 90,94')]
        P('~-24,-5! 24,-5! 18,26 8,50 0,60! -8,50 -18,26', T1, t=3, b=1); S('~0,4 0,52', 6, 0.4, 0.2); S2('~4,16 12,10 22,6', 5, 0.35, 0.3)
        P2('~24,-5! 104,-5! 102,30 96,58! 70,76! 44,88! 12,104! 0,96! 4,70! 12,50 20,28', OC, t=5, b=3); P2('~30,64! 60,58! 76,66! 48,82! 26,86! 20,76!', SB, t=6, b=2); [S2(q, 7, 0.45, 0.4) for q in ('~44,8 58,24 52,40', '~80,8 78,30 86,48')]; wr('torso', 4, 44, 5, 3, d=0.3, l=0.3, s=6)
        [(ed(q), ed(neg(q))) for q in ('26,-4 21,28 13,50 5,70 2,94', '34,-4 30,30 24,46! 44,46! 44,56! 20,56! 14,68! 40,68!', '99,56! 70,75! 44,87! 12,102!', '66,58! 66,68! 40,80! 20,84!', '52,-4 48,20 60,34!')]; O(0, 82, 6.6, 'black:14100c'); ring(0, 82, 5.6, 'steel:ccd0d4', 2.4); [cross(0, y, 6, 3, 'leather:a07840', 1.4) for y in (66, 74, 96)]
        P2('~204,-5! 104,-5! 106,34! 126,40! 150,34 170,40! 186,56! 204,66!', OC, t=5, b=3); P2('~204,24! 180,22! 160,30! 172,40 188,52! 204,58!', SB, t=6, b=2); P2('~204,8! 186,24! 178,36! 188,48! 204,62!', D(OC, 0.9), t=7, b=2); [(ed(q), ed(neg(q))) for q in ('~106,32 126,38 150,32 170,38 186,54 202,64', '~202,12 182,14 158,24 140,20 120,24')]; [(ed(q, 5), ed(neg(q), 5)) for q in ('202,6! 178,35! 202,64!',)]
    shoulder(OC)
    with gown(off=0.014):
        cavesleeve(T1, 26, 112); furband('gown', 66, 4, 'bone:b89878', 7); X('gown', -5, 12, OC, t=5, b=3); P('-76,10 76,10 76,34 -76,34', SB, t=5, b=2); Z('~-60,14 60,14 60,22 -60,22', 1.25, 4); zg('gown', 34, -13, YL, 9, 5, h=6, t=6.5); zg('gown', 40, -9, D(YL, 0.8), 9, 5, h=1, t=6.6) if 0 else None; ed('~-73,11 0,13 73,11', 5); ed('-73,38 73,38', 4)
    with gloves(off=0.018, flare=[(56, 0.030), (76, 0.010), (100, 0.004), (108, 0.010), (124, 0.008), (134, 0), (170, 0)]): studcuffs(T1)
    with belt(off=0.030):
        X('belt', 107, 135, OC, t=4, b=3); [(band('belt', a, a + 5, YL, 7), I(f'-200,{a+2.6} 200,{a+2.6}', 1, D(YL, 1.4))) for a in (106, 130)]; wr('belt', 113, 128, 7, 4, d=0.4, l=0.4, s=5)
        for x, w in ((0, 16), (100, 13), (-100, 13), (200, 11), (-200, 11), (50, 3), (-50, 3), (150, 3), (-150, 3)): P(f'{x-w-3},112! {x+w+3},112! {x+w+3},130! {x-w-3},130!', YL, t=7, b=2); P(f'{x-w},115! {x+w},115! {x+w},127! {x-w},127!', SB if w > 4 else D(YL, 0.5), t=7.5, b=1.5); I(f'{x-w+2},117 {x+w-2},117', 1.6, 'cloth:a8dcf8') if w > 4 else None
    with hips(): hip('leather:14201c'); P2('~200,122! 128,122! 134,156! 160,170 200,166!', 'steel:5c6464', t=3, b=4); [S2(q, 7, 0.9, 1.6) for q in ('~136,130 160,136 196,132', '~140,150 164,158 196,152', '~14,128 30,150 24,172')]; [(I2(q, 5.6, 'black:0c1212'), I2(q, 4, 'steel:707c78'), I2(q, 1.2, 'steel:e0e4e0')) for q in ('~34,130 60,150 98,146', '~98,146 116,160 134,160')]; dots_(40, 96, 158, 176, 10, 8, 'gold:e0a068'); dots_(-94, -36, 158, 176, 10, 8, 'gold:e0a068')
    with legs(): framed('leather:14201c', 'leather:0c1412', 'steel:707c78', 'gold:e0a068', 'steel:f0ece0', 'leather:1a2c28'); P('~20,18! 30,16 34,28 28,38! 20,36', 'steel:d8dcd8', t=6, b=3); dots_(-24, 26, 49, 54, 8, 7, 'steel:e8e0d0', 1.4, 2)
    with boots(off=0.018, flare=[(58, 0.010), (72, 0.004), (90, 0.002), (155, 0)]):
        trollfeet(T1, 'black:5c3434'); X('boot', 60, 100, 'leather:7c5430', t=4, b=3); [furband('boot', y, 5, m, i + 2) for i, (y, m) in enumerate(((66, 'bone:b49070'), (82, 'bone:8c6440'), (96, 'bone:b49070')))]; P('~-14,58! 14,58! 14,122! -14,122!', 'leather:8c6438', t=6, b=3); [I2(f'13,60 13,120', 1.4, 'leather:3c2410')]; [sq(0, y, 3.6) for y in (68, 82, 96, 110)]; zg('boot', 60, -5, 'bone:c0a080', 14, 3, h=3, t=5)

# ── Rokhan ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def horde(x0, y0, k, m, dk, flip=1):
    """The Horde's mark: a ring open at its foot, horns out of its head, a barbed post under it."""
    f = lambda q, s=1: ('~' if q[0] == '~' else '') + ' '.join(f'{x0+s*float(a)*k:.1f},{y0+float(b.rstrip("!"))*k:.1f}' + '!' * b.endswith('!') for a, b in (p.lstrip('~').split(',') for p in q.split()))
    qs = ['~0,-16! 6,-15 13,-9 15,0 12,9 5,14! 8,6 9,0 7,-6 0,-9!', '~5,-15! 14,-22 26,-20 36,-28! 33,-16 24,-10 14,-9!', '~14,0! 22,-3 30,-1! 26,5 16,8 12,9!', '~0,-9! 3,-8! 3,20! 0,34! ', '~3,14! 10,17 14,26! 7,24 3,26!', '~5,14! 10,12 16,15! 11,18!']
    for s in (1, -1): [P(f(q, s), dk, t=5 + .1 * i, b=0.5) for i, q in enumerate(qs)]
    for s in (1, -1): [P(f(q, s), m, t=6 + .1 * i, b=1.5) for i, q in enumerate(qs)]
with suit('leather828', 'rogue'):   # the Horde's tabard in red and cream, voodoo shoulders of drum, fire, bone and horn, bark-brown boots
    RD, CR, SV, PU = 'cloth:961414', 'cloth:e0d4bc', 'steel:9ca0ac', 'leather:3c3040'
    cr = lambda q, w=6: (I(q, w + 2.4, D(RD, 0.35)), I(q, w, CR), I(q, w * .3, 'cloth:fffcf0'))
    with chest(off=0.024):
        X('torso', -4, 128, RD, t=3, b=2); P2('~92,-5! 108,-5! 110,40 104,80 108,128! 90,128! 94,80 88,40', 'leather:3c2c30', t=2, b=2); [S2(q, 9, 0.4, 0.4) for q in ('~40,20 60,40 58,70', '~14,96 40,92 70,98', '~18,112 50,106 76,114', '~190,30 180,70 188,112', '~150,30 146,66 154,110')]; Z('~-50,44 50,44 40,76 -40,76', 1.2, 9)
        P('~-46,-5! 46,-5! 30,18 0,32! -30,18', T2, t=4, b=1); P('~-46,-5! -34,-5! -22,12 0,22 22,12 34,-5! 46,-5! 30,18 0,33! -30,18', 'leather:3c1c10', t=5, b=2)
        P2('~46,-5! 62,-5! 54,16! 64,18! 44,34! 46,44! 22,46! 0,58! 0,46! 16,38 34,22', CR, t=6, b=1.5); P2('~52,-2! 57,-2! 46,20 24,38 6,46! 20,36 40,18', 'cloth:c83824', t=7, b=1); horde(0, 78, 0.95, CR, D(RD, 0.3)); [(cr(q), cr(neg(q))) for q in ('~88,-4 86,40 76,80 66,126', '~112,-4 114,40 126,82 134,126')]
        for s in (1,): X('torso', 140, 141, RD, t=0) if 0 else None
        P2('~204,-5! 150,-5! 166,6 204,12!', D(RD, 0.6), t=4, b=2); cr('~-200,13 -164,8 -148,-4', 5); cr('~200,13 164,8 148,-4', 5)
        n = len(G.ME[0].parts); horde(200, 52, 1.25, CR, D(RD, 0.3)); G.ME[0].parts += [{**p, **({'o': [(x - 400, y) for x, y in p['o']]} if 'o' in p else {})} for p in G.ME[0].parts[n:]]
    shoulder(T2)
    with gown(off=0.010): slimarm(T2); quills('gown', 26, 24, ['leather:4c3c50', 'leather:34283c', 'leather:645068'], 14, 5, up=False, r=0.62); quills('gown', 18, 16, ['leather:5c4c60', 'leather:3c3044'], 13, 6, up=False, r=0.6, t=5)
    with bracers(off=0.020, flare=[(58, 0.012), (72, 0.004), (115, 0)]):
        P('~-76,74! -52,66! -30,72! -10,64! 10,70! 33,54! 56,68! 76,74! 76,110! -76,110!', 'leather:6c2c18', t=4, b=3); P('~-76,82! -40,78 -4,82! 0,110! -76,110!', PU, t=5, b=3); P2('~0,0! 0,1! 1,1!', PU, t=0) if 0 else None; [(I(q, 5, 'black:1c1418'), I(q, 3.4, SV), I(q, 1.1, 'steel:f4f4fc')) for q in ('~8,76 33,60 60,76', '~2,84 10,98 33,109 56,98 66,84', '~-70,88 -40,84 -8,88', '~-70,104 -40,98 -8,104', '33,60 33,72')]; [(I(q, 3.6, 'black:1c1418'), I(q, 2.2, SV)) for q in ('~22,80 36,78 44,88 36,96 28,92', )]; wr('fore', 76, 106, 6, 4, d=0.4, l=0.5, s=5); furs(-72, 72, 62, 74, 60, ['leather:3c1c10', 'leather:8c4428'], 3, 7, 1.4)
    with gloves(off=0.008): barehands(T2, 106)
    with belt(off=0.034):
        X('belt', 107, 134, 'leather:5c3a1c', t=4, b=3); band('belt', 106, 111, 'leather:8c5c28'); [(ring(x, 122, 6, SV, 2.8), I(f'{x-3},122 {x+3},122', 2.4, SV)) for x in range(-190, 191, 20) if 36 < abs(x) < 170]
        for x in (0, 200, -200): P(f'~{x-38},112! {x-16},108! {x},113! {x+16},108! {x+38},112! {x+28},124 {x+12},132! {x},138! {x-12},132! {x-28},124', SV, t=7, b=4); P(f'~{x-26},114! {x},118! {x+26},114! {x+18},123 {x},132! {x-18},123', 'black:2c2430', t=8, b=1); P(f'~{x-18},116! {x},120! {x+18},116! {x+12},122 {x},128! {x-12},122', D(SV, 0.8), t=9, b=2.5)
    BZ = 'leather:7c5428'
    with hips():
        hip(PU); [(P2(f'~{x-7},116! {x+7},116! {x+9},140 {x+3},172! {x-7},150', D(BZ, k), t=4.5, b=5), I2(f'~{x-2},118 {x},140 {x},164', 2.2, 'gold:c08c48')) for x, k in ((44, 1), (60, .8), (76, 1), (92, .8), (108, 1), (124, .8), (140, 1), (156, .8))]
    with robe(wide=0.05, fold=0.012, off=0.030, thick=0.012):
        for x in (0, 200, -200):
            P(f'~{x-34},-4! {x+34},-4! {x+42},74! {x},78! {x-42},74!', RD, t=3, b=2); [S(f'~{x+a},2 {x+a*1.1:.0f},40 {x+a*1.2:.0f},74', 8, 0.4, 0.5) for a in (-18, -4, 12)]; Z(f'~{x-26},-4 {x+26},-4 {x+26},14 {x-26},14', 0.65, 6); I(f'~{x-40},72 {x},76 {x+40},72', 1.6, D(RD, 0.5))
            [cr(f'~{x+s*31},-4 {x+s*34},36 {x+s*39},75', 7) for s in (1, -1)]; [I(f'{x+s*(27+y*.09):.1f},{y} {x+s*(22+y*.09):.1f},{y+2}', 1.6, CR) for s in (1, -1) for y in range(4, 72, 7)]
    with legs(): thigh(PU, 6, n=7); [(P(f'~{x-7},-4! {x+7},-4! {x+9},20 {x+2},42! {x-7},26', D(BZ, k), t=4.5, b=5), I(f'~{x-2},-2 {x},18 {x},36', 2.2, 'gold:c08c48')) for x, k in ((-56, .8), (-34, 1), (-12, .8), (10, 1), (32, .8), (54, 1))]; P('~-69,38! -30,34 0,40! 34,34 69,38! 69,56! 30,58 0,62! -30,58 -69,56!', 'leather:8c5418', t=5, b=4); [S(q, 8, 0.6, 0.6) for q in ('~-50,46 -20,50 10,46', '~10,54 36,50 60,54')]; P('~-69,58! 0,64! 69,58! 69,90! -69,90!', T2, t=5.4, b=1); zg('leg', 60, 6, 'leather:3c2010', 16, 4, t=6)
    with boots(off=0.022, flare=[(50, 0.050), (62, 0.034), (84, 0.008), (96, 0.002), (155, 0)]):
        trollfeet(T2); B = 'leather:5c3220'; P('~-69,54! 0,58 69,54! 69,92! 33,95 20,106 0,128! -20,106 -33,95 -69,92!', B, t=4, b=3); [I(f'~{x},58 {x*.97:.0f},{ankle(x, -.04):.0f}', 1.8, D(B, k)) for x, k in zip(range(-28, 30, 5), (0.5, 1.5) * 9)]; [I(f'~{x},60 {x},90', 3, D(B, 0.7)) for x in (-60, -52, -44, -36, 36, 44, 52, 60)]; [I(f'{a},{y} {b},{y+1}', 1.5, c) for y in range(60, 92, 5) for a, b in ((-68, -34), (34, 68)) for c in ('leather:74645c',)]
        P('~-12,96! 0,80! 12,96! 8,124 -8,124', D(B, 1.5), t=5, b=3); furband('boot', 55, 5, 'leather:8c4c30', 3)
    BN, HN = 'bone:d4c4a4', 'bone:a88c6c'
    with form(ar(0.13, 1.47, 1.16, 0.19), ar(0.20, 1.50, 1.12, 0.24), ar(0.28, 1.47, 1.08, 0.26), thick=0.04):
        P('~-50,0! 50,0! 50,80! -50,80!', 'leather:7c2414', t=5, b=6); [(I(f'{x},4 {x},76', 2.4, 'leather:2c0c08'), I(f'{x+2.4},6 {x+2.4},74', 1.6, 'leather:c05030')) for x in range(-46, 48, 7)]; [(P(f'-50,{y}! 50,{y}! 50,{y+9}! -50,{y+9}!', 'leather:6c4420', t=8, b=3), stitch(f'-50,{y+4.5} 50,{y+4.5}', 'gold:c09048', 5, 2)) for y in (0, 71)]
    FI = 'glow:ffdc84'
    with form(ar(0.29, 1.43, 1.10, 0.24), ar(0.38, 1.42, 1.06, 0.25), ar(0.50, 1.30, 1.02, 0.23), ar(0.57, 1.14, 0.98, 0.18), thick=0.03):
        P('~-50,0! 50,0! 50,80! -50,80!', FI, t=4, b=4); Z('~-40,10 40,10 40,60 -40,60', 1.25, 10); [P(q, 'leather:4c2814', t=8, b=4) for q in ('~-50,0! 50,0! 50,8! 34,6! 26,22! 16,8! 2,10! -8,26! -18,8! -32,10! -40,20! -50,8!', '~-50,30! -34,36! -26,26! -10,44! 4,34! 16,46! 30,32! 50,38! 50,48! 32,44! 18,58! 4,46! -10,56! -26,40! -36,48! -50,42!', '~-50,66! -20,62! 0,70! 22,62! 50,66! 50,80! -50,80!')]; [I(q, 1.6, 'gold:c07830') for q in ('-49,29 -34,35 -26,25 -10,43 4,33 16,45 30,31 49,37', '-49,7 -40,18 -32,9 -18,7 -8,24 2,9 16,7 26,20 34,5 49,7')]
    halo('0.42,1.33,0.10', 0.20, 'ffd070', alpha=0.7); halo('0.42,1.33,-0.10', 0.20, 'ffd070', alpha=0.6); [flame(a, h, w, m, alpha=0.7) for a, h, w, m in (('0.38,1.38,0.08', .26, .07, 'ffc850'), ('0.45,1.34,-0.04', .24, .07, 'ffe090'), ('0.36,1.38,-0.12', .20, .06, 'ffb040'))]
    for s in (1, -1): horn(f'0.24,1.14,{s*0.27} 0.40,1.09,{s*0.33} 0.58,1.09,{s*0.34} 0.70,1.13,{s*0.32}', [0.045, 0.05, 0.042, 0.032], HN, slot='shoulders', on='pad', sides=7); horn(f'0.69,1.127,{s*0.322} 0.78,1.17,{s*0.30} 0.88,1.23,{s*0.27}', [0.033, 0.022, 0.003], 'black:2c2018', slot='shoulders', on='pad', sides=6); [horn(f'{x},{y},{s*z} {x+.035},{y},{s*z}', [0.056, 0.056], 'leather:8c6434', slot='shoulders', on='pad', sides=7, rings=2) for x, y, z in ((.34, 1.105, .312), (.60, 1.095, .338))]
    for s in (1, -1):
        with form(*dish((0.21, 1.20, s * 0.25), 0.085, 0.17, 0.03, yaw=0 if s > 0 else 180), thick=0.02): P('~-50,8! -22,0! 22,0! 50,8! 50,70! 22,80! -22,80! -50,70!', 'leather:7c3018', t=6, b=5); ring(0, 40, 34, 'leather:b07038', 5, 30); P('0,18! 7,34! 26,30! 13,44! 20,62! 0,52! -20,62! -13,44! -26,30! -7,34!', 'cloth:c84020', t=9, b=2)
    def bone(a, b, r=0.030):
        """A bone bound in red cord: its shaft in turns of red and ivory, two knuckles at its head."""
        a, b = np.array(a), np.array(b); n = 5; p = lambda t: ','.join(f'{v:.3f}' for v in a + (b - a) * t)
        for i in range(n): horn(f'{p(i/n)} {p((i+1)/n)}', [r * (1.15 if i % 2 == 0 else 1)] * 2, 'leather:8c2018' if i % 2 == 0 else BN, slot='shoulders', on='pad', sides=5, rings=2)
        d = (b - a) / np.linalg.norm(b - a); q = np.array([-d[1], d[0], 0]) * 0.026; [horn(f"{','.join(f'{v:.3f}' for v in b + s * q - d * .02)} {','.join(f'{v:.3f}' for v in b + s * q * 1.2 + d * .02)} {','.join(f'{v:.3f}' for v in b + s * q * 1.2 + d * .05)}", [r * 1.1, r * 1.45, r * 0.8], BN, slot='shoulders', on='pad', sides=5, rings=3) for s in (1, -1)]
    bone((0.32, 1.36, -0.04), (0.58, 1.84, -0.10)); bone((0.42, 1.36, -0.02), (0.86, 1.66, -0.08)); bone((0.52, 1.68, -0.09), (0.70, 1.56, -0.06), 0.022); bone((0.44, 1.56, -0.06), (0.60, 1.49, -0.05), 0.022)
    with form(*dish((0.60, 1.12, 0.0), 0.085, 0.22, 0.10, yaw=90, pitch=10), thick=0.02): deadface('bone:b4a498', 'black:1c1410')
    for i, z in enumerate((-0.20, -0.07, 0.06, 0.19)): leaf(f'0.44,1.06,{z}', f'{0.60-abs(z)*.2:.2f},{0.80+abs(z)*.2:.2f},{z*1.35:.2f}', 0.085, '1,0.4,0', ['leather:a04420', 'leather:74301c'][i % 2], 'leather:d07040', thick=0.010); leaf(f'0.44,1.10,{z+.03}', f'{0.57-abs(z)*.2:.2f},{0.92+abs(z)*.2:.2f},{z*1.2:.2f}', 0.088, '1,0.4,0', ['cloth:6c7088', 'cloth:50546c'][i % 2], 'cloth:a4a8bc', thick=0.012, nicks=0)

# ── Drakuru ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────
ICE, DEEP = sk(0x1c7494, 0.95), 'flesh:1c3c88'
def cracked(w, x0, x1, y0, y1, seed=1, m='gold:a8843c', dx=10, dy=8):
    """Yellow hide in pieces like dried mud, dark between them."""
    P(f'{x0},{y0} {x1},{y0} {x1},{y1} {x0},{y1}', 'black:241408', t=4, b=2); g = rnd(seed); nx, ny = max(1, round((x1 - x0) / dx)), max(1, round((y1 - y0) / dy)); C = {(i, j): (x0 + (x1 - x0) * i / nx + (g.uniform(-.28, .28) * dx if 0 < i < nx else 0), y0 + (y1 - y0) * j / ny + (g.uniform(-.28, .28) * dy if 0 < j < ny else 0)) for i in range(nx + 1) for j in range(ny + 1)}
    for i in range(nx):
        for j in range(ny): q = [C[i, j], C[i + 1, j], C[i + 1, j + 1], C[i, j + 1]]; c = np.mean(q, 0); P(' '.join(f'{c[0]+(x-c[0])*.84:.1f},{c[1]+(y-c[1])*.82:.1f}!' for x, y in q), D(m, g.uniform(0.7, 1.2)), t=5.5, b=3)
def furroll(w, y, h, m='cloth:4c4044', seed=1):
    """A thick roll of dark fur, streaked."""
    P(f'{-W[w]-3},{y-h} {W[w]+3},{y-h} {W[w]+3},{y+h} {-W[w]-3},{y+h}', m, t=7, b=h * .8, pat=('fur', 5)); g = rnd(seed)
    for x in np.arange(-W[w], W[w], 5): I(f'~{x:.0f},{y-h+1} {x+3:.0f},{y} {x-1:.0f},{y+h-1}', g.uniform(1, 2.2), D(m, (0.45, 1.7)[int(x) % 2]))
with suit('leather829', 'rogue'):   # an ice Troll, bare but for a buckled harness; great cuffs, knees and boots of cracked yellow hide between rolls of fur
    HR, OG, MR = 'leather:702c20', 'leather:b8541c', 'leather:7c2c18'
    with chest(off=0.02):
        bare_(ICE); Z('~-204,86 204,86 204,130 -204,130', 0.62, 12); P('~-203,100! 203,100! 203,130! -203,130!', DEEP, t=0.3, b=8) if 0 else None; [Z2(q, k, 8) for q, k in (('~10,26 56,18 66,42 40,56 14,50', 1.22), ('~100,-4 140,-4 140,130 100,130', 0.85))]
        P2('~40,-5! 56,-5! 58,20 62,44 74,58! 60,60! 46,46 42,20', HR, t=6, b=3); I2('~42,-4 44,20 48,45 60,58', 1.6, D(HR, 1.6)); I2('~55,-4 57,20 61,43', 1.4, D(HR, 0.4)); P('~-203,60! -150,64 -100,58 -60,54 0,70! 60,54 100,58 150,64 203,60! 203,66! 150,72 100,66 60,62 0,78! -60,62 -100,66 -150,72 -203,66!', HR, t=6, b=3); I('~-100,59.4 -60,55.4 0,71.4 60,55.4 100,59.4', 1.4, D(HR, 1.6))
        [(P(f'~{x-10},22! {x+10},22! {x+12},42! {x-8},42!', 'black:241814', t=7, b=1), P(f'~{x-9},23! {x+9},23! {x+11},41! {x-7},41!', 'steel:b4bcc4', t=9, b=3), P(f'~{x-4},28! {x+4},28! {x+6},37! {x-2},37!', D(HR, 0.6), t=9.5, b=1), I(f'{x+1},22 {x+2},38', 2, 'steel:dce4ec')) for x in (51, -53)]; P('~-10,70! 0,73 10,70! 10,75! 0,78 -10,75!', 'steel:b4bcc4', t=9, b=2)
        P('~-204,14! -160,12 -118,20! -112,44 -118,66! -160,72 -204,68!', D(HR, 0.8), t=5, b=4); P('~204,14! 160,12 118,20! 112,44 118,66! 160,72 204,68!', D(HR, 0.8), t=5, b=4); [S2(q, 9, 0.5, 0.45) for q in ('~196,30 160,34 124,30', '~196,50 160,54 122,48')]; zg('torso', 112, -10, 'leather:5c4c50', 40, 5, h=8, t=3); furs(-200, 200, 100, 112, 200, ['leather:6c5c60', 'leather:3c3438'], 5, 9, 1.4)
    shoulder(ICE)
    with gown(off=0.024):
        slimarm(ICE); Z('~-76,52 76,52 76,118 -76,118', 0.6, 9); P('~-76,34! 0,28 36,36 76,34! 76,46! 36,48 0,40 -76,46!', HR, t=5, b=3); I('~-74,35.4 0,29.4 36,37.4 74,35.4', 1.5, D(HR, 1.6)); I('~-74,45 0,39 36,47 74,45', 1.4, D(HR, 0.4)); P('24,30! 48,33! 48,51! 24,48!', 'steel:b4bcc4', t=8, b=3); P('30,35! 42,37! 42,46! 30,44!', D(HR, 0.55), t=8.5, b=1); I('36,34 36,46', 2, 'steel:dce4ec')
    with gloves(off=0.022, flare=[(52, 0.060), (64, 0.046), (92, 0.018), (100, 0.022), (110, 0.016), (118, 0.0), (170, 0)]):
        X('hand', 104, 178, 'leather:4c3c48', t=2); fing('black:1c1420'); Z('~-70,122 70,122 70,132 -70,132', 1.25, 4); X('hand', 156, 178, DEEP, t=2.4, b=2); [I(f'{x},150 {x},178', 1.6, 'black:0c1430') for x in (-10, 13, 37, 60)]; P('~14,110! 37,104 60,110! 56,126 37,138! 18,126', 'gold:a8843c', t=5, b=3); I('~20,112 37,107 54,112 50,125 37,134 24,125', 2, 'gold:5c3c14', closed=True); P('~28,115! 46,115! 37,126!', OG, t=6, b=2)
        cracked('hand', -76, 76, 58, 100, 3); [(P(f'~{x-20},62! {x+20},62! {x+17},84 {x},96! {x-17},84', 'black:241408', t=7, b=1), P(f'~{x-18},64! {x+18},64! {x+15},83 {x},93! {x-15},83', 'gold:c09848', t=8, b=3), P(f'~{x-14},67! {x+14},67! {x+11.5},81 {x},89! {x-11.5},81', OG, t=9, b=2), P(f'{x-7},80! {x+7},80! {x},71!', 'gold:e8a850', t=10, b=2), Z(f'~{x-10},69 {x+10},69 {x+8},76 {x-8},76', 1.3, 3)) for x in (34, -40)]; [S(f'~-70,{y} 0,{y+2} 70,{y}', 5, 0.5, 0.3) for y in (88, 96)]
        furroll('hand', 57, 6); I('-73,51 73,51', 3, 'gold:b08c40'); furroll('hand', 103, 6.5, seed=4)
    with belt(off=0.034): cracked('belt', -203, 203, 110, 133, 5, 'gold:a07430', 13, 12); band('belt', 106, 112, 'gold:b0883c', 7); band('belt', 130, 135, 'gold:8c6828', 7); [(P2(f'~{x-7},114! {x+7},114! {x},129!', 'gold:c08c40', t=8, b=3), O2(x, 118, 1.8, 'steel:c8e0e0')) for x in (20, 46, 140, 166, 190)]; P('~-14,107! 14,107! 16,122 0,137! -16,122', 'gold:b88c40', t=9, b=4); P('~-7,113! 7,113! 0,128!', OG, t=10, b=2)
    with hips(): hip(MR); P('~-24,118! 24,118! 18,179! -18,179!', 'leather:44303c', t=3, b=3); P2('~204,130! 176,136 168,179! 204,179!', 'leather:44303c', t=3, b=3); [S2(q, 7, 0.9, 1.0) for q in ('~6,126 12,150 6,176',)]; P2('~34,128! 68,122! 78,144 66,170 40,176! 28,156', 'gold:a07c38', t=5, b=4); I2('~38,132 66,126 74,144 62,166 42,172 32,156', 2, 'gold:5c3c14', closed=True); P2('~48,138! 62,136! 62,158! 50,160!', 'leather:4c3428', t=7, b=3); P2('~52,142! 58,141! 58,154! 53,155!', 'black:1c1410', t=8, b=1); P2('~110,168! 160,164! 164,179! 106,179!', 'gold:a07c38', t=5, b=3)
    with legs(off=0.014):
        thigh(MR, 6, n=6); P('~-26,-4! 26,-4! 34,22 20,42 0,48! -20,42 -30,22', 'gold:a88438', t=5, b=4); I('~-22,-2 -25,22 -17,38 0,43 17,38 28,22 21,-2', 2, 'gold:5c3c14'); P('~-14,6! 14,6! 16,26 0,36! -14,26', 'gold:c4a050', t=6, b=4); [S(q, 6, 0.5, 0.5) for q in ('~-20,12 -16,30 -4,40', '~22,10 18,28 6,40')]; P('~38,6! 66,2! 66,36! 44,40!', 'gold:94702c', t=5, b=3); cracked('leg', 40, 66, 8, 34, 7); P('~-66,2! -38,6! -40,38! -66,36!', OG, t=5, b=3); [S(q, 6, 0.5, 0.5) for q in ('~-62,12 -52,20 -42,16', '~-62,26 -52,32 -42,28')]
    with boots(off=0.022, flare=[(40, 0.036), (56, 0.046), (64, 0.026), (84, 0.010), (93, 0.018), (98, 0.004), (155, 0)]):
        trollfeet(DEEP, 'black:0c1838'); cracked('boot', -69, 69, 62, 94, 9); [(P(f'~{x-15},66! {x+15},66! {x+12},82 {x},94! {x-12},82', 'black:241408', t=6, b=1), P(f'~{x-13},68! {x+13},68! {x+10},81 {x},91! {x-10},81', 'gold:c09848', t=7, b=2.5), P(f'~{x-9},71! {x+9},71! {x+7},80 {x},87! {x-7},80', OG, t=8, b=2)) for x in (38, -40)]
        furroll('boot', 44, 5, seed=2); X('boot', 48, 58, 'gold:a88438', t=6, b=3); P('~-24,43! 0,46 24,43! 20,56 0,67! -20,56', 'black:241408', t=9, b=1); P('~-22,45! 0,48 22,45! 18,55 0,64! -18,55', 'gold:b89444', t=10, b=4); P('~-12,49! 0,51 12,49! 9,55 0,60! -9,55', 'gold:5c4420', t=11, b=2); furroll('boot', 61, 4.5, seed=3); down(-0.12, 0.05, 'cloth:4c4044', 0.0, t=8, b=3); furs(-64, -14, 86, 100, 80, ['cloth:74646c', 'cloth:241c20'], 3, 8, 1.4); furs(14, 64, 86, 100, 80, ['cloth:74646c', 'cloth:241c20'], 4, 8, 1.4); furs(-12, 12, 124, 136, 24, ['cloth:74646c', 'cloth:241c20'], 4, 7, 1.4)

# ── Witch Doctor Mau'ari ─────────────────────────────────────────────────────────────────────────────────────────────────────
def vine(q, m='cloth:8c9c3c', w=3.4): I(q, w + 2.2, 'black:140c10'); I(q, w, m); I(q, w * .3, D(m, 1.45))
def vines(q, **k): vine(q, **k); vine(neg(q), **k)
with suit('cloth830', 'mage'):   # a long narrow robe open at the sides, lime scrolls on black down the middle of it, gold at every edge; wooden faces on her shoulders
    OR, DK, MA, LM = 'cloth:b8741c', 'cloth:1c1214', 'cloth:34181c', 'cloth:8c9c3c'; go = lambda q, w=5.5: (I(q, w + 2, 'cloth:4c2408'), I(q, w, 'gold:c08428'), I(q, w * .3, 'gold:f4c868'))
    with chest(off=0.020, bulge=lambda x, y: 0.030 * np.exp(-((np.abs(x) - 30) / 17) ** 2 - ((y - 40) / 15) ** 2)):
        X('torso', -4, 128, TF, t=1); [S2(q, 7, 0.3, 0.25) for q in ('~90,70 100,90 92,112', '~110,60 104,86 112,116')]
        P2('~18,-5! 66,-5! 74,26 72,52 58,78 54,100 62,128! 0,128! 0,36! 10,20', DK, t=4, b=2); P('~-16,24! 0,38! 16,24! 20,60 17,128! -17,128! -20,60', OR, t=5, b=3); [S(q, 8, 0.4, 0.5) for q in ('~-8,44 -6,80 -10,120', '~8,50 6,86 9,122')]; P('~-18,-5! 18,-5! 11,20 0,36! -11,20', TF, t=5, b=1); S('~0,2 0,26', 5, 0.35, 0.15)
        [(go(q), go(neg(q))) for q in ('~18,-4 11,20 0,37', '~66,-4 73,26 71,52 57,78 53,100 61,127', '~17,28 21,60 18,127')]; [vines(q) for q in ('~34,4 48,2 58,10 50,18 40,14', '~28,22 44,26 60,22', '~30,34 40,44 34,52 26,46', '~46,34 62,36 60,48 48,52 44,44', '~28,62 40,60 50,66', '~28,74 38,70 46,78 38,84 30,80', '~26,94 36,90 44,98', '~28,106 40,104 48,112')]; [O2(x, y, 2.4, LM) for x, y in ((26, 40), (54, 42), (34, 78), (30, 100), (38, 118))]
        P2('~204,-5! 150,-5! 142,30 144,60 158,90 154,128! 204,128!', DK, t=4, b=2); P2('~204,30! 184,24! 180,60 186,128! 204,128!', OR, t=5, b=3); [(go(q), go(neg(q))) for q in ('~150,-4 141,30 143,60 157,90 153,127', '~200,31 183,24 179,60 185,127')]; [vines(q) for q in ('~152,8 166,6 176,16 164,22', '~150,34 162,30 172,38 162,46 154,42', '~152,58 164,54 172,62', '~162,74 172,72 178,82 168,88', '~164,100 174,98 180,108')]
        P('~-80,90! 80,90! 80,96! -80,96!', OR, t=3, b=1) if 0 else None
    shoulder(TF)
    with gown(off=0.008): slimarm(TF); teeth_(TF, 28)
    with bracers(off=0.016, flare=[(64, 0.008), (76, 0.002), (115, 0)]): tribal_('fore', 70, 100, 9, 8)
    with gloves(off=0.010, flare=[(94, 0.0), (170, 0)]): barehands(TF, 98)
    with belt(off=0.040):
        band('belt', 108, 124, OR, 4); [go(f'-200,{y} 200,{y}', 3.4) for y in (109, 123)]; wr('belt', 111, 121, 8, 4, d=0.45, l=0.5, s=5); [P(f'{x-3},108! {x+3},108! {x+3},124! {x-3},124!', 'gold:c08428', t=6, b=2) for x in (-120, -90, 90, 120)]
        P('~-34,106! -20,110 0,105! 20,110 34,106! 30,124 20,138! 0,143! -20,138! -30,124', 'black:2c1408', t=7, b=2); P('~-32,107! -20,111 0,106.5! 20,111 32,107! 28,123 19,136! 0,141! -19,136! -28,123', 'gold:b87824', t=8, b=4); [(P(f'~{x-5},118! {x+5},118! {x},{e}!', 'black:3c1c08', t=9, b=1), P(f'~{x-4},118! {x+4},118! {x},{e-2}!', 'gold:f0bc58', t=10, b=2.5)) for x, e in ((-19, 131), (-6.5, 137), (6.5, 137), (19, 131))]; P2('~6,112! 18,110! 24,115 12,117!', 'black:2c1408', t=9, b=1); I('~-26,113 0,109 26,113', 1.4, 'gold:fce0a0')
        P('~182,107! 218,107! 214,132! 200,138! 186,132!', 'gold:b87824', t=8, b=3); P('~-218,107! -182,107! -186,132! -200,138! -214,132!', 'gold:b87824', t=8, b=3); O(200, 120, 5, 'gold:f0bc58'); O(-200, 120, 5, 'gold:f0bc58')
    with robe(wide=0.085, fold=0.022):
        X('skirt', -4, 134, MA, t=2); [S(f'~{x},6 {x+3},60 {x-2},126', [3, 9, 9], 0.45, 0.7, 2) for x in (-150, -132, -112, -92, -70, 70, 90, 110, 132, 152)]; P2('~62,-4! 134,-4! 124,8 98,20! 74,8', TF, t=3, b=2); go('~62,-4 74,9 98,21 124,9 134,-4', 4); go('~-62,-4 -74,9 -98,21 -124,9 -134,-4', 4)
        for c in (0, 200, -200):
            m_ = lambda q: ('~' if q[0] == '~' else '') + ' '.join(f'{c+float(a):.1f},{b}' for a, b in (p.lstrip('~').split(',') for p in q.split())); v = lambda q, **k: (vine(m_(q), **k), vine(m_(neg(q)), **k))
            P(m_('~-60,-4! 60,-4! 56,50 40,96 0,126! -40,96 -56,50'), OR, t=4, b=3); [S(m_(q), 6, 0.35, 0.5) for q in ('~52,4 50,50 34,96', '~-52,4 -50,50 -34,96')]; P(m_('~-46,-4! 46,-4! 43,48 28,88 0,110! -28,88 -43,48'), DK, t=5, b=2); go(m_('~-46,-4 -43,48 -28,88 0,110 28,88 43,48 46,-4'), 3.4); go(m_('~-60,-4 -56,50 -40,96 0,126 40,96 56,50 60,-4'), 3)
            v('~2,4 14,2 20,10 12,16 6,12'); v('~36,2 26,12 34,22 28,32'); v('~4,22 10,34 6,46 10,56'); v('~20,26 16,40 26,48 34,40'); v('~36,46 34,62 24,76 12,86'); v('~24,56 22,66 14,72'); v('~3,98 12,92 20,84'); v('~3,90 9,85 13,79'); P(m_('~-10,60! 0,56 10,60! 8,74 0,84! -8,74'), 'black:140c10', t=6, b=1); P(m_('~-8,62! 0,58 8,62! 6,73 0,81! -6,73'), 'cloth:a0b448', t=7, b=3); O(c, 50, 3, LM); O(c, 14, 3, LM)
        X('skirt', 121, 134, OR, t=5, b=3); [go(f'-200,{y} 200,{y}', 3.6) for y in (122.5,)]; I('-200,128 200,128', 3, 'gold:e8bc68'); [S(f'~{x},122 {x+2},133', 4, 0.4, 0.3) for x in range(-194, 198, 17)]
    with boots(off=0.014): trollfeet(TF, 'black:1c3c34', 60)
    WD = 'leather:8c6844'
    at_ = lambda y, w, o: ' '.join(f'{o-0.05*t*t:.3f},{y:.3f},{w*t:.3f}' for t in (1, .5, 0, -.5, -1))
    with form(at_(1.40, .25, .30), at_(1.27, .235, .41), at_(1.13, .21, .50), at_(1.03, .18, .55), thick=0.035, step=(12, 12)):
        P('~-50,4! -34,0! -20,5! 0,2! 18,6! 36,1! 50,5! 48,64! 34,70! 30,78! 10,74! -4,80! -22,74! -34,78! -48,62!', WD, t=5, b=4); g = rnd(6); [I(f'~{x:.0f},4 {x+g.uniform(-2, 2):.0f},40 {x*.96:.0f},74', g.uniform(0.7, 1.8), D(WD, g.choice([0.5, 0.65, 1.3, 1.45]))) for x in np.linspace(-46, 46, 26)]; [I(q, 2.2, D(WD, 0.35)) for q in ('~-16,6 -18,20', '~20,8 18,24', '~10,72 9,58', '~-34,76 -32,62')]
        P2('~6,38! 20,30 38,26! 36,40 24,46 12,46!', 'black:180c08', t=8, b=1.5); P2('~10,41! 22,35 34,32! 32,39 22,43!', 'leather:5c2c1c', t=9, b=1); P2('~4,34! 20,24 42,20! 38,27 20,31 6,39!', D(WD, 1.3), t=11, b=4); P('~-14,60! 0,55 14,60! 8,66 0,63 -8,66', 'black:180c08', t=8, b=1.5)
    for i, (z, e, y) in enumerate(((-.04, (0.62, 0.70, -.16), 1.08), (-.10, (0.60, 0.74, -.28), 1.10), (-.16, (0.56, 0.80, -.38), 1.12), (0.02, (0.62, 0.72, -.04), 1.06))): leaf(f'0.45,{y},{z}', ','.join(map(str, e)), 0.055, '1,0.3,-0.2', ['cloth:44587c', 'cloth:30405c'][i % 2], 'cloth:7c94b8', prof=(0.4, 1.0, 0.9, 0.05), thick=0.010, bend=0.03, paint=lambda: P('-50,58! -20,54! 0,60! 20,54! 50,58! 50,80! -50,80!', 'bone:e0dcd4', t=5.5, b=1))
    plankmask()
