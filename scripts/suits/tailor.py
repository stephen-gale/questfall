# The tailor: the ordinary armour suits, painted flat by hand and cut out of the cloth they're painted on, as WoW's are: what a piece looks like is
# its painting (the forge's brush, scripts/arms/forge.py), and where the painting stops the piece does, with a thickness to its edge. It is then laid
# over each race's own body, close, so one painting fits all ten.
#
#   python scripts/suits/tailor.py <bodies dir> <out dir> [suit ...] [-r race,race]     then  node scripts/suits/hang.mjs <out dir>   (sew.sh does both)
#
# How a suit is written (plate.py, leather.py ...): `with suit('plate20', 'knight'):` and in it `with chest():`, `with legs():` ... each with its parts, from
# the back to the front. A piece is flat cloth wrapped round a part of the body, measured in units of 4.7 mm (so a circle stays round), x round it, y down it:
#   torso  x 0 the middle of the front, +-100 the sides, +-200 the back; y 0 the neck, 28 the top of the breast, 55 the armpits, 121 the belt, 175 the fork
#   arm    x 0 its front, 37 its outside, -37 its inside, +-73 its back; y 0 the shoulder, 55 the elbow, 111 the wrist, 128 the knuckles, 170 the end of the fist
#   leg    x 0 its front, 33 its outside, -33 its inside, +-66 its back; y 0 the hip, 57 the knee, 85 the ankle, 100 the instep, 150 the toe
#   head   x 0 the face, +-147 the ears, +-294 the back; y 0 the crown, 100 the top of the brow, 147 the eyes, 185 the mouth, 215 the chin, 260 the collar bone
# `tw` puts a part down on the other side too. The forge's words: P (a plate), T (a cord or rib), O (a stud or stone), I (a line), F (a patch), dots.
import json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import mapbox_earcut as earcut
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'arms'))
import forge as G
U = 0.0047
RACES = ['h', 'bloodelf', 'deathless', 'draenei', 'dwarf', 'gnome', 'nightelf', 'orc', 'tauren', 'troll']

# ── The sheet each is painted on ─────────────────────────────────────────────────────────────────────────────────────────
# name: the part of the body, x0, x1, y0, y1, dots to a unit, its corner on the sheet
SHEET = dict(torso=('torso', -200, 200, 0, 175, 2.56, 0, 0), belt=('torso', -200, 200, 100, 142, 2.56, 0, 448), collar=('torso', -200, 200, -40, 12, 2.0, 0, 556),
             leg=('leg', -66, 66, 0, 88, 2.56, 0, 660), boot=('leg', -66, 66, 30, 155, 2.56, 338, 660), arm=('arm', -73, 73, 0, 60, 2.56, 0, 1000), fore=('arm', -73, 73, 45, 115, 2.56, 374, 980), hand=('arm', -73, 73, 60, 172, 2.56, 676, 660),
             pad=('pad', -50, 50, -10, 90, 2.56, 750, 947), head=('head', -294, 294, 0, 270, 1.6, 0, 1210), extra=('pad', 0, 60, 0, 60, 1.3, 942, 1210), skirt=('skirt', -200, 200, 0, 130, 2.56, 0, 1650), gown=('arm', -73, 73, 0, 115, 2.56, 0, 1986))
WIDE, TALL, TALL_ROBE = 1024, 1650, 2282

SUITS = {}
class Suit:
    def __init__(s, name, body): s.name, s.body, s.pieces, s.tall = name, body, [], TALL
NOW = [None]
class suit:
    def __init__(s, name, body): s.a = Suit(name, body)
    def __enter__(s): NOW[0] = s.a; return s.a
    def __exit__(s, *e): SUITS[s.a.name] = s.a; return False
class piece:
    """A piece of a suit in one of the sheet's places. off: how far it stands off the body (m). flare: [(y, how much further), ...]. side: a limb's (both sides)."""
    def __init__(s, slot, where, off=0.012, flare=None, **k): s.slot, s.where, s.off, s.flare, s.k = slot, where, off, flare, k
    def __enter__(s):
        s.arm = G.Arm(f'{NOW[0].name}_{s.where}'); s.tubes = []; G.ME[0] = s.arm; G.SYM[0] = 0; s.arm.piece = s; NOW[0].pieces.append(s); return s
    def __exit__(s, *e): G.ME[0] = None; return False
chest = lambda **k: piece('chest', 'torso', **{'off': 0.02, **k})
sleeves = lambda **k: piece('chest', 'arm', **{'off': 0.014, **k})
hips = lambda **k: piece('legs', 'torso', **{'off': 0.014, **k})
gown = lambda **k: robed(piece('chest', 'gown', **{'off': 0.018, **k}))  # (a robe's sleeve, shoulder to wrist)
def robed(p): NOW[0].tall = TALL_ROBE; return p
legs = lambda **k: piece('legs', 'leg', **{'off': 0.012, **k})
boots = lambda **k: piece('feet', 'boot', **{'off': 0.02, **k})
bracers = lambda **k: piece('wrists', 'fore', **{'off': 0.022, **k})
gloves = lambda **k: piece('hands', 'hand', **{'off': 0.014, **k})
belt = lambda **k: piece('waist', 'belt', **{'off': 0.036, **k})
collar = lambda **k: piece('chest', 'collar', **{'off': 0.0, **k})
helm = lambda **k: piece('head', 'head', **{'off': 0.025, **k})
class robe(piece):
    """The skirts of a robe: y 0 the belt, 125 the ankle. open: how far apart its front edges are is painted; wide: how far out its hem stands (m); fold: how deep."""
    def __init__(s, wide=0.10, fold=0.05, **k): super().__init__('chest', 'skirt', **{'off': 0.03, **k}); s.wide, s.fold = wide, fold; NOW[0].tall = TALL_ROBE
class form(piece):
    """A plate of any shape, painted as flat as the rest: a collar, a fin, a flange, a jaw, a skull's brow. rows: its surface as points in the air, 'out,up,forward ...' in
    metres on the human, one string a row; a row runs over the painting's x (-50 to 50), the rows down its y (0 to 80), curved between them (hard=True: straight, creased at
    each row and point). What's painted (P, S, L3 ...) is what there is of it: paint a jagged edge and it's jagged. slot, on ('pad', 'head', 'chest', ...), both: as a horn's.
    turned: relief and light on the other face (it's painted on both)."""
    def __init__(s, *rows, slot='shoulders', on='pad', both=True, thick=0.02, hard=False, turned=False, off=0.0, **k):
        NOW[0].forms = getattr(NOW[0], 'forms', 0) + 1; w = f'form{NOW[0].forms}:{NOW[0].name}'; SHEET[w] = ('pad', -50, 50, -4, 84, 2.56, 0, 0)
        super().__init__(slot, w, off, **{'thick': thick, 'rise': 0.45, **k}); s.rows = [[tuple(map(float, q.split(','))) for q in r.split()] for r in rows]; s.on, s.both, s.hard, s.turned = on, both, hard, turned
class pads(piece):
    """A shoulder plate on the left shoulder, and its mirror: x -50 its front, 50 its back; y 0 where it springs from by the neck, 80 its outer end. at: where that is
    (m: out, up, forward, on the human); start, end: the way it sets out and ends, degrees (0 straight out, 90 up, -90 down); wide: its width; arch: how far its front
    and back hang; long: its length from 0 to 80; spread: how much wider its outer end is."""
    def __init__(s, at=(0.175, 1.28, 0.0), start=10, end=-60, wide=0.34, arch=0.16, long=0.30, spread=1.0, thick=0.02, **k):
        super().__init__('shoulders', 'pad', **k); s.pad = dict(at=at, start=start, end=end, wide=wide, arch=arch, long=long, spread=spread, thick=thick)
def tw(fn, *a, **k):
    n = len(G.ME[0].parts); fn(*a, **k)
    for p in G.ME[0].parts[n:]:
        q = dict(p)
        if 'o' in q: q['o'] = [(-x, y) for x, y in reversed(q['o'])]
        if 'L' in q: q['L'] = [(-x, y) for x, y in q['L']]
        if q.get('pat'): pass
        G.ME[0].parts.append(q)
P, T, O, I, F, dots = G.P, G.T, G.O, G.I, G.F, G.dots
P2, T2, O2, I2, F2, dots2 = [(lambda f: lambda *a, **k: tw(f, *a, **k))(f) for f in (P, T, O, I, F, dots)]
def S(path, w=6, dark=0.45, light=0.3, soft=1.0, **k):
    """A fold or crease: a soft dark line along a path, with a soft light one above it."""
    if G.ME[0].piece.slot == 'legs' and G.ME[0].piece.where == 'torso': dark, light = dark * 0.4, light * 0.3 # (on the hips they'd read as a stomach's muscles)
    c, Q = G.pts(path); L = G.curve(Q, False, 6) if c else [q[:2] for q in Q]; G.ME[0].parts.append(dict(kind='fold', L=L, w=list(w) if isinstance(w, (list, tuple)) else [w * 0.4, w, w * 0.4], dark=dark, light=light, soft=soft))
def Z(path, k=0.7, soft=5):
    """A soft patch of shade (k under 1) or light (over 1)."""
    G.ME[0].parts.append(dict(kind='shade', o=G.outline(path), k=k, soft=soft))
S2, Z2 = lambda *a, **k: tw(S, *a, **k), lambda *a, **k: tw(Z, *a, **k)
def X(where, y0, y1, m, t=2, b=2, **k):
    """A band right round a part of the body."""
    w = SHEET[where][2] + 6; P(f'{-w},{y0} {w},{y0} {w},{y1} {-w},{y1}', m, t=t, b=b, **k)
def lace(x, y0, y1, w, m, n=4, r=1.7):
    h = (y1 - y0) / n
    for i in range(n): I(f'{x-w},{y0+i*h} {x+w},{y0+(i+0.8)*h}', r, m); I(f'{x+w},{y0+i*h} {x-w},{y0+(i+0.8)*h}', r, m)
def stitch(path, m='cloth:c8b48c', gap=5, r=1.1):
    c, Q = G.pts(path); L = G.curve(Q, False, 8) if c else [q[:2] for q in Q]; d = np.concatenate([[0], np.cumsum([math.dist(L[i], L[i + 1]) for i in range(len(L) - 1)])]); L = np.array(L)
    at = lambda s: (np.interp(s, d, L[:, 0]), np.interp(s, d, L[:, 1]))
    for i in range(int(d[-1] / gap)): a, b = at(i * gap), at(i * gap + gap * 0.55); I(f'{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}', r, m)
def buckle(x, y, w, h, m='silver', r=2.6):
    P(f'{x-w},{y-h} {x+w},{y-h} {x+w},{y+h} {x-w},{y+h}', m, t=6, b=2); F(f'{x-w+r},{y-h+r} {x+w-r},{y-h+r} {x+w-r},{y+h-r} {x-w+r},{y+h-r}', 'black:1c1614'); I(f'{x-w+1},{y} {x+w*0.4},{y}', 1.6, m)
def fingers(m='black:1a1614', y0=134, r=1.8):
    for x in (-10, 13, 37, 60): S(f'{x},{y0} {x},172', 6, 0.55, 0.3); I(f'{x},{y0} {x},172', r, m)
    for x in (2, 25, 48): Z(f'{x-8},{y0-5} {x+8},{y0-5} {x+7},{y0+8} {x-7},{y0+8}', 1.45, 2.5); Z(f'{x-6},{y0+14} {x+6},{y0+14} {x+6},{y0+24} {x-6},{y0+24}', 1.35, 2.5)
def zig(y, d, m, n=13, a=-203, z=203, h=8, seed=1, **k):
    """A torn or furry edge: down to `y` + 0 to `d` (up, if d is under 0), from h before it."""
    g = np.random.default_rng(seed); s = (z - a) / n; L = [(a, y - h * np.sign(d))]
    for i in range(n): L += [(a + i * s, y), (a + (i + 0.5) * s + g.uniform(-0.2, 0.2) * s, y + d * g.uniform(0.55, 1))]
    L += [(z, y), (z, y - h * np.sign(d))]; P(' '.join(f'{x:.1f},{v:.1f}' for x, v in L), m, **{'t': 3, 'b': 1.5, **k})
def coif(m, brow, face=True, mail=None, chin=True, **k):
    """A mail hood: open round the face, over the collar bone. brow: its band's stuff."""
    kw = dict(pat=mail) if mail else {}
    X('head', -4, 96, m, t=2, b=2, **kw); P2('~0,82! 40,84 84,104! 100,150 90,204! 56,232 0,238! 0,276! 304,276! 304,60! 100,60!', m, t=2, b=2, **kw)
    P2('~0,80! 44,84 88,104! 106,150 95,208! 58,240 0,247! 0,236! 50,229 82,200! 92,150 76,114! 40,96 0,93!', brow, t=5, b=2.5); X('head', 262, 276, brow, t=4.5, b=2.5)
def back(m, trim, low=None, w=2.4):
    """The back of a chest: the shoulder blades' plate, the spine, the small of the back."""
    P2('~200,8! 156,12 116,24! 118,50 136,74 170,90 200,94!', m, t=5, b=4); I2('~200,10 156,14 118,26 120,50 138,73 170,88 200,92', w, trim); Z2('~184,26 150,24 136,40 150,58 184,60', 1.35, 6); S2('~186,20 178,44 184,78', 8, 0.35, 0.3); P2('~200,-4! 194,-4! 192,40 195,122! 200,122!', trim, t=7, b=2)
    P2('~200,98! 160,94 118,80! 122,112! 160,118 200,120!', low or m, t=4.5, b=3); I2('~196,97 160,93 120,80', w * 0.8, trim); S2('~188,104 160,106 134,100', 6, 0.35, 0.35)
def seat(m, trim, w=2.4):
    P2('~200,134! 150,132 112,138! 108,178! 200,178!', m, t=4, b=3); I2('~200,136 150,134 114,140 110,178', w, trim); S2('~196,140 192,160 196,178', 8, 0.4, 0.3); Z2('~180,146 140,144 130,164 176,168', 1.25, 7)
def heel(m, trim, y0=60, w=2.0):
    P2(f'~66,{y0}! 50,{y0+2}! 44,{y0+24} 50,{y0+44} 44,{y0+66}! 66,{y0+72}!', m, t=4, b=2.5); I2(f'~51,{y0+2} 45,{y0+24} 51,{y0+44} 45,{y0+66}', w, trim); S2(f'~66,{y0+34} 56,{y0+36} 48,{y0+34}', 6, 0.4, 0.35)
def plume(m, n, z0, z1, fan, lo, hi, w=0.05, wide=0.5, slot='head', on='head', x=0.0, pinch=0.5):
    """A crest of feathers side by side from z0 to z1 (forward), leaning out by `fan`, from height lo to hi (a number, or a function of where 0-1)."""
    for i in range(n):
        t = i / (n - 1); z = z0 + (z1 - z0) * t; h = hi(t) if callable(hi) else hi; lean = (t - 0.5) * 2 * fan; b = z * pinch + (z0 + z1) / 2 * (1 - pinch)
        horn(f'{x},{lo},{b:.3f} {x},{(lo+h)/2:.3f},{(b+z+lean*0.4)/2+lean*0.2:.3f} {x},{h:.3f},{z+lean:.3f}', [w * 0.8, w, w * 1.05, w * 0.25], m if isinstance(m, str) else m[i % len(m)], slot=slot, on=on, both=False, sides=6, rings=6)
def ring(x, y, r, m, w=3, ry=None): I(G.circle(x, y, r, ry), w + 1.4, 'black:14100e', closed=True); I(G.circle(x, y, r, ry), w, m, closed=True)
def toe(m, y=130, t=5): P(f'~-48,{y+7} 0,{y} 48,{y+7}! 50,156! -50,156!', m, t=t, b=3)
def lame(y, m, t=5, h=9, d=6, w=46): P(f'~{-w},{y+d}! 0,{y} {w},{y+d}! {w},{y+d+h}! 0,{y+h} {-w},{y+d+h}!', m, t=t, b=2.5)
def cap(m, brim, y=104, nape=196, h=9, **k):
    """A leather cap: over the crown, down over the ears and the back of the neck."""
    X('head', -4, y + 4, m, t=2, b=2, **k); P2(f'~104,{y-4}! 300,{y-4}! 300,{nape} 230,{nape+4} 160,{nape} 128,{nape+16} 110,{nape+4}!', m, t=2.5, b=3, **k); X('head', y - h / 2, y + h / 2 + 4, brim, t=6, b=3) if brim else None
NOSE = lambda x, y: 0.05 * np.exp(-(x / 26) ** 2 - ((y - 176) / 20) ** 2) # (a mask's room for the nose)
CAP = lambda deep=0.03, top=30: (lambda x, y: deep * np.exp(-((y - top) / 45) ** 2))
def helmet(m, trim, slit=5, point=266, nape=238, e=9, band=True, **k):
    """A closed helm: the eyes and one slit down the middle to the chin, all in a border (Steve 2026-12-25)."""
    X('head', -4, 128, m, t=2, b=2, **k); P2(f'~{slit},168! 40,172 84,164! 100,146 96,124! 100,100! 304,100! 304,{nape}! 200,{nape} 128,{nape+4} 60,{point-14} {slit},{point}!', m, t=2, b=2, **k)
    P2(f'~{slit},168! 40,172 84,164! 98,146 94,126! 112,122! 114,148 98,176! 50,184 {slit+e},184! {slit+e},{point-e-4}! 60,{point-14-e} 128,{nape+4-e} 200,{nape-e}! 304,{nape-e}! 304,{nape}! 200,{nape} 128,{nape+4} 60,{point-14} {slit},{point}!', trim, t=5, b=2.5)
    if band: P2('~0,136! 44,124 92,116! 112,122! 110,134! 92,130 46,137 0,150!', trim, t=6, b=2.5)
def horn(path, r, m, slot='head', on='head', both=True, sides=7, **k):
    """A horn, spike or feather's quill, modelled: its path in metres on the human ('out,up,forward ...'), its thickness at each of its points, its stuff."""
    NOW[0].pieces.append(dict(horn=[tuple(map(float, w.split(','))) for w in path.split()], r=r, m=m, slot=slot, on=on, both=both, sides=sides, **k))
def ar(out, up, low, deep, lean=0.0, n=7, sq=1.0, back=1.0):
    """A row for `form` that arches over the shoulder from front to back: its top at out,up; its ends down at low, `deep` before and behind; lean: how much further out
    the ends are; sq: under 1 squarer, over 1 more pointed; back: how deep it is behind, against before."""
    g = lambda q: f'{out + lean * abs(math.sin(q)) ** 2:.3f},{low + (up - low) * max(math.cos(q), 0) ** sq:.3f},{deep * math.sin(q) * (back if q < 0 else 1):.3f}'; return ' '.join(g(q) for q in np.linspace(math.pi / 2, -math.pi / 2, n))
def ray(a, b, w, m, slot='shoulders', on='pad', both=True, alpha=0.75, tip=1.6, **k):
    """A ray of light: see-through, brightest at `a`, gone at `b` ('out,up,forward'). w: its half width at `a`; tip: how much wider it ends; m: its colour, 'ffd070'."""
    a, b = [np.array(tuple(map(float, q.split(',')))) for q in (a, b)]; NOW[0].pieces.append(dict(light='ray', a=a, b=b, w=w, tip=tip, m=m, alpha=alpha, slot=slot, on=on, both=both, **k))
def halo(at, r, m, slot='shoulders', on='pad', both=True, alpha=0.8, **k):
    """A soft glow in the air round a point, brightest in the middle."""
    NOW[0].pieces.append(dict(light='halo', a=np.array(tuple(map(float, at.split(',')))), r=r, m=m, alpha=alpha, slot=slot, on=on, both=both, **k))
def flame(at, h, w, m, slot='shoulders', on='pad', both=True, alpha=0.9, lean='0,0,0', **k):
    """A tongue of fire, see-through and pointed: from `at` up by h, half as wide as w. Several, of two colours, make a fire."""
    NOW[0].pieces.append(dict(light='flame', a=np.array(tuple(map(float, at.split(',')))), h=h, w=w, m=m, alpha=alpha, lean=np.array(tuple(map(float, lean.split(',')))), slot=slot, on=on, both=both, **k))
def blade(path, m, slot='head', on='head', both=False, thick=0.012, **k):
    """A flat thing standing up in the front-to-back plane (a crest), its outline 'forward,up ...' in metres at `x` out.
    turn: degrees round from there (90: it faces front, and 'forward' runs outwards), z: how far forward it then stands, lean: how far it tips forward as it rises."""
    NOW[0].pieces.append(dict(blade=[tuple(map(float, w.split(','))) for w in path.split()], m=m, slot=slot, on=on, both=both, thick=thick, **k))

# ── Painting it ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
stuff = G.stuff; G.STUFF['silver'] = (0x9aa0aa, 'polish')
class Cloth(G.Canvas):
    def __init__(self, a, b, over=1.6):
        _, self.u0, self.u1, self.v0, self.v1, q, *_ = b; self.fist = False; self.k = q * over; self.w, self.h = int(round((self.u1 - self.u0) * self.k)), int(round((self.v1 - self.v0) * self.k))
        self.rgb = np.zeros((self.h, self.w, 3)); self.a = np.zeros((self.h, self.w)); self.glow = np.zeros((self.h, self.w)); self.H = np.zeros((self.h, self.w)); self.seed = sum(map(ord, a.name))
        n = lambda sx, sy, s: np.tile(G.noise((1100, 1100), sx, sy, s), (1, 2))[:self.h, :self.w]
        self.fine, self.mid, self.broad, self.along, self.across = n(1.6, 1.6, 1), n(9, 9, 2) * 0.45, n(34, 34, 3) * 0.6, n(1.6, 40, 5) * 0.4, n(40, 1.6, 4) * 0.4
        y, x = np.mgrid[0:self.h, 0:self.w]; self.U = x / self.k + self.u0; self.V = y / self.k + self.v0
    def fold(c, p):
        m = np.clip(nd.gaussian_filter(c.stroke(p['L'], p['w']), c.k * p['soft'] * 1.3) * 1.5, 0, 1); hi = np.roll(m, -int(c.k * (max(p['w']) * 0.45 + p['soft'])), 0); hi[-int(c.k * 3):] = 0; c.rgb = np.clip(c.rgb * (1 - m * p['dark'])[..., None], 0, 1); hi = np.clip(hi - m, 0, 1); c.rgb = np.clip(c.rgb * (1 + hi * p['light'])[..., None] + (hi * p['light'] * 0.05)[..., None], 0, 1)
    def shade(c, p): m = nd.gaussian_filter(c.mask(p['o']), c.k * p['soft']); c.rgb = np.clip(c.rgb * (1 + m * (p['k'] - 1))[..., None], 0, 1)
    def pattern(self, pat, c, m, d, P):
        """And ('mail', size, what shows between the rings), ('drake', width, height): pointed scales, each over the one below; ('weave', size); ('fur', length)."""
        for one in (pat if isinstance(pat, list) else [pat]):
            k, a = one[0], one[1] if len(one) > 1 else 4; U_, V_ = self.U, self.V
            if k == 'mail':
                x, y = (U_ + V_) / a, (U_ - V_) / a; fx, fy = x % 1, y % 1; wx, wy = np.exp(-((fx - 0.5) / 0.19) ** 2), np.exp(-((fy - 0.5) / 0.19) ** 2); over = ((np.floor(x) + np.floor(y)) % 2) < 1; w = np.maximum(wx * np.where(over, 1, 0.75), wy * np.where(over, 0.75, 1)); g, _ = stuff(one[2] if len(one) > 2 else 'black'); t = np.clip(w * 1.5 - 0.35, 0, 1)[..., None]; hi = np.clip(w - 0.86, 0, 1) * 3.2
                c[:] = g * (0.55 + 0.5 * (1 - w))[..., None] * (1 - t) + c * (0.62 + 0.42 * w + hi)[..., None] * t
            elif k == 'drake':
                h = one[2] if len(one) > 2 else a * 1.3; x, y = V_ / h + U_ / a, V_ / h - U_ / a; fx, fy = x % 1, y % 1; e = np.minimum(1 - fx, 1 - fy); s0 = np.minimum(fx, fy); near = (fx + fy) / 2; mid = np.exp(-((fx - fy) / 0.16) ** 2)
                c *= (0.55 + 0.75 * near + 0.16 * mid * near + 0.38 * np.exp(-((e - 0.10) / 0.06) ** 2) - 0.75 * np.exp(-(e / 0.05) ** 2) - 0.30 * np.exp(-(s0 / 0.12) ** 2) + 0.05 * self.mid)[..., None]
            elif k == 'fur':
                q = nd.gaussian_filter(np.random.default_rng(3).normal(size=U_.shape), (self.k * a * 0.35, self.k * 0.35)); q /= q.std() + 1e-6; c *= (1 + 0.24 * np.clip(q, -2, 2))[..., None]
            elif k == 'weave':
                fx, fy = np.sin(U_ / a * 6.28), np.sin(V_ / a * 6.28); c *= (1 + 0.10 * fx + 0.10 * fy)[..., None]
            else: c = super().pattern(one, c, m, d, P)
        return c
    def form(c, part, much):
        """The body under it, in soft light and shade, as WoW paints it: the breast and ribs, thigh, knee and calf, the round of an arm."""
        U_, V_ = c.U, c.V; b = lambda x, y, rx, ry: np.exp(-((np.abs(U_) - x) / rx) ** 2 - ((V_ - y) / ry) ** 2); sm = lambda a, z, q: np.clip((q - a) / (z - a), 0, 1) ** 1.5
        if part == 'torso': k = 0.26 * b(30, 36, 26, 14) - 0.30 * b(28, 61, 30, 5) - 0.10 * b(0, 45, 5, 22) + 0.10 * b(12, 78, 9, 8) + 0.10 * b(12, 98, 9, 8) - 0.14 * b(0, 88, 4, 26) - 0.30 * sm(55, 105, np.abs(U_)) * (np.abs(U_) < 140) - 0.12 * (np.abs(U_) >= 140) - 0.25 * sm(112, 128, V_) * (V_ < 130) + 0.12 * b(40, 135, 24, 14) - 0.22 * b(0, 160, 16, 16)
        elif part == 'leg': a = U_ / 66 * np.pi; k = 0.20 * np.cos(a - 0.5) - 0.10 + 0.20 * np.exp(-((U_ - 2) / 20) ** 2 - ((V_ - 57) / 10) ** 2) - 0.16 * np.exp(-((V_ - 70) / 5) ** 2) - 0.14 * np.exp(-((V_ - 45) / 5) ** 2) - 0.2 * sm(120, 160, V_) * (np.abs(U_) > 30)
        elif part == 'arm': a = (U_ - 30) / 73 * np.pi; k = 0.22 * np.cos(a) - 0.10 - 0.12 * np.exp(-((V_ - 55) / 6) ** 2)
        else: return
        k = k * much; c.rgb = np.clip(c.rgb * (1 + k)[..., None] + (np.clip(k, 0, 1) * 0.06)[..., None], 0, 1)
    def near(c, p):
        """Paint a part, looking only at the sheet round about it."""
        Q = p.get('o') or p['L']; r = max(p.get('R', p.get('w', [0]))) + 14 / c.k * 2.2 + 1; us, vs = [q[0] for q in Q], [q[1] for q in Q]
        x0, x1 = max(0, int((min(us) - r - c.u0) * c.k)), min(c.w, int((max(us) + r - c.u0) * c.k) + 1); y0, y1 = max(0, int((min(vs) - r - c.v0) * c.k)), min(c.h, int((max(vs) + r - c.v0) * c.k) + 1)
        if x1 - x0 < 3 or y1 - y0 < 3: return
        d = object.__new__(Cloth); d.fist, d.k, d.seed = False, c.k, c.seed; d.u0, d.v0 = c.u0 + x0 / c.k, c.v0 + y0 / c.k; d.w, d.h = x1 - x0, y1 - y0; d.u1, d.v1 = d.u0 + d.w / c.k, d.v0 + d.h / c.k; f = np.s_[y0:y1, x0:x1]
        for n in ('rgb', 'a', 'glow', 'H', 'fine', 'mid', 'broad', 'along', 'across', 'U', 'V'): setattr(d, n, getattr(c, n)[f])
        d.rgb, d.a, d.glow, d.H = d.rgb.copy(), d.a.copy(), d.glow.copy(), d.H.copy(); getattr(d, p['kind'])(p); c.rgb[f], c.a[f], c.glow[f], c.H[f] = d.rgb, d.a, d.glow, d.H
def painted(s, where):
    """One place on a suit's sheet: its picture, how high it stands, and its outline."""
    ps = [p for p in s.pieces if not isinstance(p, dict) and p.where == where]; b = SHEET[where]; a = G.Arm(f'{s.name}_{where}'); a.parts = [q for p in ps for q in p.arm.parts]
    c = Cloth(a, b)
    for p in a.parts: c.near(p)
    c.form(b[0], max(p.k.get('form', 0.8) for p in ps))
    out = [Polygon(p['o']).buffer(0) if p['kind'] == 'plate' else Polygon(G.ribbon(p['L'], p['R'])).buffer(0) for p in a.parts if p['kind'] in ('plate', 'tube')]
    shape = unary_union(out).buffer(0.25).buffer(-0.25).intersection(sbox(b[1], b[3], b[2], b[4])).simplify(0.22)
    ok = c.a > 0.6; ix = nd.distance_transform_edt(~ok, return_distances=False, return_indices=True); rgb = c.rgb[ix[0], ix[1]]; gl = c.glow[ix[0], ix[1]]
    w, h = int(round((b[2] - b[1]) * b[5])), int(round((b[4] - b[3]) * b[5])); im = Image.fromarray((np.clip(np.dstack([rgb, 1 - 0.75 * gl]), 0, 1) * 255).astype('u1'), 'RGBA').resize((w, h), Image.LANCZOS)
    im = Image.merge('RGBA', [*im.convert('RGB').filter(ImageFilter.UnsharpMask(1.0, 60, 1)).split(), im.getchannel('A')])
    H = nd.gaussian_filter(np.where(c.a > 0.5, c.H, 0), c.k * 1.6) / np.maximum(nd.gaussian_filter((c.a > 0.5) * 1.0, c.k * 1.6), 0.05)
    return im, H, c.k, shape
def swatch(m, z=128):
    """A horn's or a crest's own stuff, worn: u across it, v from its root down to its tip."""
    c, st = G.stuff(m); g = np.linspace(0, 1, z)[:, None] * np.ones((1, z)); x = np.linspace(0, 1, z)[None] * np.ones((z, 1)); q = lambda a, b, k: G.noise((z, z), a, b, k)[:z, :z]; rg = np.random.default_rng(sum(map(ord, m)))
    if st == 'glow': r = np.dstack([np.clip(c[None, None] * (0.86 + 0.3 * g + 0.06 * q(9, 9, 1))[..., None], 0, 1), np.full((z, z), 0.25)]); return Image.fromarray((r * 255).astype('u1'), 'RGBA')
    t = 0.70 + 0.38 * g + 0.10 * q(1.4, 1.4, 1) + 0.13 * np.clip(q(11, 11, 2), -2, 2) * 0.7 + 0.16 * np.clip((x - 0.72) / 0.28, 0, 1) - 0.16 * np.clip((0.22 - x) / 0.22, 0, 1)
    if st in ('bone', 'horn'): k = (g * 13 + 0.35 * np.sin(x * 5) + 0.12 * q(14, 14, 3)) % 1; t += 0.16 * k - 0.24 * np.exp(-((k - 0.02) / 0.09) ** 2) + 0.10 * q(1.2, 26, 4)
    else:
        t += 0.05 * q(1.2, 22, 5)
        for i in range(16): # (scratches: a dark line, a light one by it)
            a, b_, l, w = rg.uniform(0, z), rg.uniform(0, z), rg.uniform(8, 34), rg.uniform(-0.7, 0.7); u = np.arange(z); Y, X = np.mgrid[0:z, 0:z]; d = (X - b_) - w * (Y - a); on = (Y > a) & (Y < a + l); t += np.where(on, 0.16 * np.exp(-((d - 1.4) / 0.9) ** 2) - 0.20 * np.exp(-(d / 0.8) ** 2), 0) * rg.uniform(0.4, 1)
    r = c[None, None] * np.clip(t, 0.25, 1.9)[..., None] + (np.clip(t - 1.12, 0, 1) * 0.35)[..., None]; return Image.fromarray((np.clip(np.dstack([r, np.ones((z, z))]), 0, 1) * 255).astype('u1'), 'RGBA')
STUFFS = {}
def sheet(s):
    """The whole of a suit's painting, and each place's (height, scale, outline)."""
    solids = list(dict.fromkeys(p['m'] for p in s.pieces if isinstance(p, dict) and 'light' not in p)); fs = [p for p in s.pieces if isinstance(p, form)]; y0 = s.tall
    for i, p in enumerate(fs): SHEET[p.where] = SHEET[p.where][:6] + (i % 4 * 256, y0 + i // 4 * 226)
    y0 += (len(fs) + 3) // 4 * 226; s.tall = y0 + (len(solids) + 7) // 8 * 128
    im = Image.new('RGBA', (WIDE, s.tall), (60, 50, 44, 255)); at = {}
    for w in dict.fromkeys(p.where for p in s.pieces if not isinstance(p, dict)): q, H, k, shape = painted(s, w); im.paste(q, SHEET[w][6:8]); at[w] = (H, k, shape)
    s.solid = {} # (what horns and crests are made of, a square each)
    for n, m in enumerate(solids): X, Y = n % 8 * 128, y0 + n // 8 * 128; im.paste(swatch(m), (X, Y)); s.solid[m] = (X + 5, Y + 5, 118)
    n = 0; x0, y0 = SHEET['extra'][6:8]
    if 'head' in at: X, Y = x0 + n % 3 * 27, y0 + n // 3 * 27; im.paste((34, 27, 23, 255), (X, Y, X + 26, Y + 26)); s.lining = (X + 13, Y + 13) # (a helm's inside)
    return im, at

# ── The bodies ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
REF = {'head': (0, 1.241, 0), 'chest': (0, 0.973, 0), 'spine': (0, 0.598, 0), 'hips': (0, 0.406, 0), 'upperarm.l': (0.212, 1.107, 0), 'lowerarm.l': (0.454, 1.107, -0.014), 'wrist.l': (0.713, 1.107, 0), 'hand.l': (0.787, 1.107, 0),
       'upperleg.l': (0.171, 0.519, 0), 'lowerleg.l': (0.171, 0.292, 0.008), 'foot.l': (0.171, 0.145, -0.019), 'toes.l': (0.171, 0.026, 0.096)}
REF = {k: np.array(v, float) for k, v in REF.items()}
def Rx(a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
class Body:
    """A race's body as it's modelled, arms out: where its bones are, and what a ray from inside meets."""
    def __init__(b, dir, hero, race):
        d = json.load(open(f'{dir}/{hero}_{race}.json')); b.race, b.hero = race, hero; b.B = {k: np.linalg.inv(np.array(m).reshape(4, 4).T)[:3, 3] for k, m in d['bones'].items()}
        f = d['fit']; f = json.loads(f) if isinstance(f, str) else f or {}; b.bend = f.get('bend', {}); b.helm = f.get('helm', [1.0, 0.0, 0.0]); b.mesh = {}
        for n, m in d['mesh'].items():
            k = 'body' if n.endswith('_Body') else 'arm' if n.endswith('ArmLeft') else 'leg' if n.endswith('LegLeft') else 'head' if n.endswith('_Head') else None
            if not k: continue
            V, F = np.array(m['V']), np.array(m['T']).reshape(-1, 3); W = [{} for _ in V]
            for i, (J, w) in enumerate(zip(m['J'], m['W'])):
                for j, x in zip(J, w):
                    if x > 0.01: W[i][j] = W[i].get(j, 0) + x
            b.mesh[k] = (V, F, W)
        b.maps = {}
    def frame(b, chain, along):
        """Where points on a chain of bones are (`along`: how far each is along `axis`, against the bones' own): for each, the two bones it's between and how far."""
    def carry(b, p, chain, at):
        """Points p of the human's moved to this body with the bones of `chain` [(bone, its place on the line)], each at `at` on that line. Also turns directions."""
        xs = np.array([c[1] for c in chain]); order = np.argsort(xs); xs = xs[order]; names = [chain[i][0] for i in order]; t = np.interp(at, xs, range(len(xs))); i = np.clip(np.floor(t).astype(int), 0, len(xs) - 2); f = (t - i)[..., None]
        out, R = np.zeros(p.shape), np.zeros((*p.shape[:-1], 3, 3))
        for k, n in enumerate(names):
            w = np.where(i == k, 1 - f[..., 0], np.where(i + 1 == k, f[..., 0], 0.0)); Q = Rx(b.bend.get(n, 0.0)); out += w[..., None] * (b.B[n] + (p - REF[n]) @ Q.T); R += w[..., None, None] * Q
        return out, R
def cast(V, F, o, d, far=1.0):
    """How far the furthest of the mesh is along each ray (0: none)."""
    A, E1, E2 = V[F[:, 0]], V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]; out = np.zeros(len(o))
    for s in range(0, len(o), 400):
        O_, D = o[s:s + 400, None], d[s:s + 400, None]; h = np.cross(D, E2[None]); a = (E1[None] * h).sum(-1); a = np.where(np.abs(a) < 1e-12, 1e-12, a); q = O_ - A[None]; u = (q * h).sum(-1) / a; c = np.cross(q, E1[None]); v = (D * c).sum(-1) / a; t = (E2[None] * c).sum(-1) / a
        fr = far[s:s + 400, None] if isinstance(far, np.ndarray) else far; t = np.where((u >= -1e-4) & (v >= -1e-4) & (u + v <= 1.0001) & (t > 0) & (t < fr), t, 0); out[s:s + 400] = t.max(1)
    return out

def lattice(b, part, tight=False):
    """A part of the body as a grid: (xs, ys, points, ways out, weights by bone)."""
    if part + '!' * tight in b.maps: return b.maps[part + '!' * tight] # (tight: a band or a mask, close to the head itself)
    if part == 'torso':
        xs, ys = np.linspace(-200, 200, 81), np.linspace(0, 175, 36); X, Y = np.meshgrid(xs, ys); a = X / 200 * math.pi; el = np.radians(np.clip(1 - Y / 55, 0, 1) * 62); h = 0.99 - np.maximum(Y - 55, 0) * U
        o = np.stack([X * 0, h, X * 0 - 0.0], -1); d = np.stack([np.sin(a) * np.cos(el), np.sin(el), np.cos(a) * np.cos(el)], -1); chain = [('hips', 0.406), ('spine', 0.598), ('chest', 0.973)]; at, mesh, far, near = h, ['body'], 0.42, None
    elif part == 'arm':
        xs, ys = np.linspace(-73, 73, 33), np.linspace(0, 172, 44); X, Y = np.meshgrid(xs, ys); a = X / 73 * math.pi; el = np.radians(np.clip((Y - 140) / 30, 0, 1) * 90); h = 0.19 + np.minimum(Y, 140) * U
        o = np.stack([h, X * 0 + 1.107, X * 0], -1); d = np.stack([np.sin(el), np.sin(a) * np.cos(el), np.cos(a) * np.cos(el)], -1); chain = [(n, REF[n][0]) for n in ('upperarm.l', 'lowerarm.l', 'wrist.l', 'hand.l')]; at, mesh, far = h, ['arm'], 0.24
    elif part == 'leg':
        xs, ys = np.linspace(-66, 66, 33), np.linspace(0, 155, 40); X, Y = np.meshgrid(xs, ys); a = X / 66 * math.pi; t = np.clip((Y - 80) / 34, 0, 1); tilt = np.radians(90) * t; h = np.interp(Y, [0, 80, 114, 155], [0.56, 0.184, 0.075, 0.07]); z = np.interp(Y, [0, 80, 114, 138, 155], [-0.005, -0.005, 0.035, 0.15, 0.16])
        cap = np.radians(np.clip((Y - 132) / 21, 0, 1) * 90); f = np.stack([X * 0, np.sin(tilt), np.cos(tilt)], -1); g = np.stack([X * 0, -np.cos(tilt), np.sin(tilt)], -1)
        d = np.stack([np.sin(a), a * 0, a * 0], -1) + np.cos(a)[..., None] * f; d = d * np.cos(cap)[..., None] + g * np.sin(cap)[..., None]; o = np.stack([X * 0 + 0.171, h, z], -1); chain = [(n, REF[n][1]) for n in ('upperleg.l', 'lowerleg.l', 'foot.l', 'toes.l')]; at, mesh, far = h, ['leg'], 0.3
    elif part == 'head':
        xs, ys = np.linspace(-294, 294, 73), np.linspace(0, 270, 46); X, Y = np.meshgrid(xs, ys); a = X / 294 * math.pi; el = np.radians(np.clip(1 - Y / 147, 0, 1) * 90); h = 1.66 - np.maximum(Y - 147, 0) * U
        o = np.stack([X * 0, h, X * 0 + 0.04], -1); d = np.stack([np.sin(a) * np.cos(el), np.sin(el), np.cos(a) * np.cos(el)], -1)
    if part == 'head':
        s, fwd, up = b.helm; Q = Rx(b.bend.get('head', 0.0)); go = lambda p: b.B['head'] + ((p - REF['head']) * s + np.array([0, up, fwd])) @ Q.T; O_, D = go(o), d @ Q.T; V, F_, W = b.mesh['head']
        # (no further than a plain skull's oval: what stands out of it, an ear or a tusk, isn't fitted round)
        oval = 1 / np.sqrt((d[..., 0] / 0.45) ** 2 + (d[..., 1] / 0.46) ** 2 + (d[..., 2] / np.where(d[..., 2] > 0, 0.5, 0.44)) ** 2); r = cast(V, F_, O_.reshape(-1, 3), D.reshape(-1, 3), (oval * s).ravel()).reshape(X.shape); low = np.interp(Y, [147, 200, 270], [0, 0.0, 0.10])
        least = np.where(Y > 175, (oval - low) * s * (0.86 if tight else 0.93), oval * s * (0.84 if tight else 0.9)); r = np.clip(r, least, oval * s)
        w = {'head': np.ones(X.shape)}
    else:
        O_, R = b.carry(o, chain, at); D = np.einsum('...ij,...j->...i', R, d); V, F_, W = b.mesh[mesh[0]]; r = cast(V, F_, O_.reshape(-1, 3), D.reshape(-1, 3), far).reshape(X.shape)
        gap = r <= 0
        if gap.any() and not gap.all(): ix = nd.distance_transform_edt(gap, return_distances=False, return_indices=True); r = r[ix[0], ix[1]]
    # smooth, but never inside the body
    pad = lambda A: np.concatenate([A[:, -5:-1], A, A[:, 1:5]], 1); sm = lambda A, q: nd.gaussian_filter(np.pad(pad(A), ((4, 4), (0, 0)), 'edge'), q)[4:-4, 4:-4]; big = nd.maximum_filter(pad(r), 3)[:, 4:-4]; q = sm(big, 1.0); r = np.maximum(q, r * 0.6 + big * 0.4); r = sm(r, 0.7)
    r[:, 0] = r[:, -1] = (r[:, 0] + r[:, -1]) / 2; Pt = O_ + D * r[..., None]
    if part != 'head':
        T_ = cKDTree(V); dd, ii = T_.query(Pt.reshape(-1, 3), k=6); names = sorted({k for w in W for k in w}); M = np.array([[w.get(n, 0) for n in names] for w in W]); q = 1 / (dd + 0.01) ** 2; A = (M[ii] * q[..., None]).sum(1) / q.sum(1)[:, None]; A = A.reshape(*X.shape, -1)
        A = np.stack([sm(A[..., i], 1.0) for i in range(A.shape[-1])], -1); w = {n: A[..., i] for i, n in enumerate(names) if A[..., i].max() > 0.02}
    N = normals(Pt); b.maps[part + '!' * tight] = (xs, ys, Pt, N, w); return b.maps[part + '!' * tight]
def normals(Pt, wrap=True):
    Q = np.concatenate([Pt[:, -2:-1], Pt, Pt[:, 1:2]], 1) if wrap else np.pad(Pt, ((0, 0), (1, 1), (0, 0)), 'edge'); du = Q[:, 2:] - Q[:, :-2]; dv = np.gradient(Pt, axis=0); N = np.cross(dv, du); n = np.linalg.norm(N, axis=-1, keepdims=True); N = N / np.maximum(n, 1e-9); bad = n[..., 0] < 1e-7
    if bad.any() and not bad.all(): ix = nd.distance_transform_edt(bad, return_distances=False, return_indices=True); N = N[ix[0], ix[1]]
    return N
def robe_lattice(b, p):
    """A robe's skirts on this body: round the hips at the top, standing off the legs below, in folds."""
    xs, ys = np.linspace(-200, 200, 81), np.linspace(0, 130, 12); X, Y = np.meshgrid(xs, ys); t = Y / 130; a = X / 200 * math.pi; tx, ty, Tp, _, _ = lattice(b, 'torso'); i = int(np.argmin(np.abs(ty - 118))); ring = Tp[i]; c = ring.mean(0); r = np.hypot(ring[:, 0] - 0, ring[:, 2] - c[2]); r = nd.gaussian_filter1d(r, 3, mode='wrap')
    top, foot = ring[:, 1].mean(), b.B['foot.l'][1] * 0.45; h = top + (foot - top) * t; f = 1 + p.fold * t * np.cos(a * 11); rad = (r[None] + p.wide * t ** 0.8) * f; back = np.where(np.cos(a) < 0, 1 - 0.12 * t * -np.cos(a), 1)
    # (under the belt it keeps to the body, or a broad one's hips push it out over the belt)
    hs = Tp[:, :, 1].mean(1); R_ = nd.gaussian_filter1d(np.hypot(Tp[..., 0], Tp[..., 2] - c[2]), 3, axis=1, mode='wrap'); lo = hs[int(np.argmin(np.abs(ty - 142)))]; o = np.argsort(hs)
    under = np.stack([np.interp(h[:, 0], hs[o], R_[o, j]) for j in range(R_.shape[1])], 1); free = np.clip((lo + 0.01 - h) / 0.12, 0, 1); rad = np.where(rad > under, under + (rad - under) * free, rad)
    Pt = np.stack([rad * np.sin(a), h, c[2] + rad * np.cos(a) * back], -1); side = np.clip(Pt[..., 0] / 0.15, -1, 1); hip = 1 - 0.75 * t
    return xs, ys, Pt, normals(Pt), {'hips': hip, 'upperleg.l': (1 - hip) * (1 + side) / 2, 'upperleg.r': (1 - hip) * (1 - side) / 2}
def collar_lattice(b, p):
    """A standing collar: y 0 where it leaves the chest, up to -40."""
    xs, ys = np.linspace(-200, 200, 65), np.linspace(-40, 12, 8); X, Y = np.meshgrid(xs, ys); a = X / 200 * math.pi; tx, ty, Tp, _, _ = lattice(b, 'torso'); base = Tp[int(np.argmin(np.abs(ty - p.k.get('root', 14))))]; base = np.stack([np.interp(xs, tx, base[:, i]) for i in range(3)], -1); c = np.array([0, base[:, 1].mean(), base[:, 2].mean()])
    up = np.maximum(-Y, 0) * U; dn = np.maximum(Y, 0) * U; lean = p.k.get('lean', 0.35); way = np.stack([np.sin(a), a * 0, np.cos(a)], -1); Pt = base[None] + np.array([0, 1, 0]) * (up - dn * 0.6)[..., None] + way * (up * lean + dn * 0.6 + 0.012)[..., None]; return xs, ys, Pt, normals(Pt), {'chest': np.ones(X.shape)}
def pad_lattice(b, p):
    """A shoulder plate's sheet, and the way out of it."""
    q = p.pad; xs, ys = np.linspace(-50, 50, 17), np.linspace(-10, 90, 21); X, Y = np.meshgrid(xs, ys); L = q['long'] * 1.2; s = Y / 80 * L; a0, a1 = math.radians(q['start']), math.radians(q['end']); k = (a1 - a0) / L or 1e-5; an = a0 + k * s
    x, y = (np.sin(an) - math.sin(a0)) / k, (math.cos(a0) - np.cos(an)) / k; u = X / 50; n = np.stack([-np.sin(an), np.cos(an), an * 0], -1); w = q['wide'] * 0.59 * (1 + (q['spread'] - 1) * np.clip(Y / 80, 0, 1.2))
    Pt = np.array(q['at']) + np.stack([x, y, -u * w], -1) - n * (q['arch'] * np.abs(u) ** 2.0)[..., None]
    # on to this body: with the shoulder, let out for a broader arm
    big = b.big = getattr(b, 'big', None) or shoulder(b); d = (Pt - np.array([0.212, 1.107, 0])) * big; Q = laid(b); Pt = b.B['upperarm.l'] + d @ Q.T
    N = np.cross(np.gradient(Pt, axis=0), np.gradient(Pt, axis=1)); N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9); m = X * 0 + p.k.get('chest', 0.5); return xs, ys, Pt, N, {'upperarm.l': 1 - m, 'chest': m}
def form_lattice(b, p):
    from scipy.interpolate import make_interp_spline
    n = max(len(r) for r in p.rows); fit = lambda A, t, k: make_interp_spline(np.linspace(0, 1, len(A)), A, k=k)(t); G_ = np.stack([np.array(r) if len(r) == n else fit(np.array(r), np.linspace(0, 1, n), 1) for r in p.rows]); m = len(G_)
    xs, ys = np.linspace(-50, 50, 21), np.linspace(-4, 84, 23); kx, ky = (1, 1) if p.hard else (min(3, n - 1), min(3, m - 1)); H_ = fit(G_, np.clip(ys / 80, 0, 1), ky); Pt = np.moveaxis(fit(np.moveaxis(H_, 1, 0), (xs + 50) / 100, kx), 0, 1)
    for i, y in enumerate(ys): # (on past its first and last rows, straight)
        if not 0 <= y <= 80: j = 1 if y < 0 else -2; e = int(np.argmin(np.abs(ys - (0 if y < 0 else 80)))) ; Pt[i] = Pt[i] + (Pt[i] - Pt[i + (2 if y < 0 else -2)]) * 0.35
    N = np.cross(np.gradient(Pt, axis=0), np.gradient(Pt, axis=1)); N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9); c = {'pad': (0.30, 1.107, 0), 'head': (0, 1.65, 0.02)}.get(p.on, (0, REF.get(p.on, (0, 0.9))[1], 0)); s = 1 if ((Pt - np.array(c)) * N).sum() > 0 else -1; s = -s if p.turned else s
    sh = Pt.shape; V, N, w = place(b, Pt.reshape(-1, 3), N.reshape(-1, 3) * s, p.on); return xs, ys, V.reshape(sh), N.reshape(sh), {k: np.full(sh[:2], q[0]) for k, q in w.items()}
def place(b, V, N, on):
    """Points in the air on the human, put on this body: with its shoulder, its head or the bone they're named for."""
    if on == 'head': sc, fwd, up = b.helm; Q = Rx(b.bend.get('head', 0.0)); V = b.B['head'] + ((V - REF['head']) * sc + np.array([0, up, fwd])) @ Q.T; w = {'head': np.ones(len(V))}
    elif on == 'pad': b.big = getattr(b, 'big', None) or shoulder(b); Q = laid(b); V = b.B['upperarm.l'] + ((V - REF['upperarm.l']) * b.big) @ Q.T; w = {'upperarm.l': np.full(len(V), 0.5), 'chest': np.full(len(V), 0.5)}
    else: Q = Rx(b.bend.get(on, 0.0)); V = b.B[on] + (V - REF[on]) @ Q.T; w = {on: np.ones(len(V))}
    return V, N @ Q.T, w
def lit(b, p):
    """A light's sheets on one body: corners, colours (their strength in the alpha), weights, faces."""
    c = np.array([int(p['m'].split(':')[-1][i:i + 2], 16) / 255 for i in (0, 2, 4)]) ** 2.2; a = p['a']; V, A, F_ = [], [], []
    def sheet_(P, al):
        o = sum(map(len, V)); n, m = P.shape[:2]; V.append(P.reshape(-1, 3)); A.append(al.reshape(-1)); F_.extend((o + i * m + j, o + i * m + j + 1, o + (i + 1) * m + j + 1) for i in range(n - 1) for j in range(m - 1)); F_.extend((o + i * m + j, o + (i + 1) * m + j + 1, o + (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1))
    if p['light'] == 'halo':
        an = np.linspace(0, 2 * math.pi, 17); rr = np.array([0, 0.2, 0.45, 0.72, 1.0]); fall = np.array([1, 0.62, 0.26, 0.08, 0]) * p['alpha'] * 0.6
        for u, v in (((1, 0, 0), (0, 1, 0)), ((0, 0, 1), (0, 1, 0)), ((0.7, 0, 0.7), (0, 1, 0))): sheet_(a + p['r'] * rr[:, None, None] * (np.cos(an)[None, :, None] * np.array(u) + np.sin(an)[None, :, None] * np.array(v)), fall[:, None] * np.ones((1, 17)))
    else:
        t = np.linspace(0, 1, 8)
        if p['light'] == 'ray': d = p['b'] - a; line = a + d * t[:, None]; w = p['w'] * (1 + (p['tip'] - 1) * t); al = p['alpha'] * (1 - t) ** 1.2 * np.clip(t * 9 + 0.5, 0, 1)
        else: d = np.array([0, p['h'], 0]) + p['lean']; line = a + d * t[:, None] + np.sin(t * 5)[:, None] * np.array([p['w'] * 0.25, 0, 0]); w = p['w'] * 0.5 * np.interp(t, [0, 0.28, 0.6, 1], [0.55, 1, 0.55, 0.03]); al = p['alpha'] * np.interp(t, [0, 0.15, 0.7, 1], [0.35, 1, 0.75, 0.15])
        u = np.cross(d, [0, 0, 1.0]); u = u / max(np.linalg.norm(u), 1e-9); v = np.cross(d, u); v /= np.linalg.norm(v); k = np.array([-1, -0.5, 0, 0.5, 1]); fall = np.array([0, 0.45, 1, 0.45, 0])
        for q in (u, v): sheet_(line[:, None] + (w[:, None] * k)[..., None] * q, al[:, None] * fall)
    V = np.concatenate(V); V, _, w = place(b, V, V * 0, p['on']); return V, np.concatenate([np.tile(c, (len(V), 1)), np.concatenate(A)[:, None]], 1), w, np.array(F_, int)
HUMAN = {}
def laid(b):
    """How a shoulder plate is turned on this body: as the arm hangs, and laid down outwards on a broad one's."""
    a = math.radians(TILT.get(b.race, 0.0)); c, s = math.cos(a), math.sin(a); return Rx(b.bend.get('upperarm.l', 0.0) + PITCH.get(b.race, 0.0)) @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
def shoulder(b):
    r = np.linalg.norm(lattice(b, 'arm')[2][8] - lattice(b, 'arm')[2][8].mean(0), axis=-1).mean(); k = HUMAN.setdefault(b.hero, None) or r
    if b.race == 'h': HUMAN[b.hero] = r
    return float(np.clip(r / k, 0.9, 1.35))

# ── Cutting out ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
TILT = json.loads(os.environ.get('TILT', 'null')) or dict(orc=-12, tauren=-6, dwarf=-10)   # (degrees: a broad chest leans whatever hangs from it outwards, and an Orc's plates stood up either side of his head like an open clam)
PITCH = json.loads(os.environ.get('PITCH', 'null')) or dict(orc=-28, tauren=-26)   # (degrees back: his stoop had tipped them forward, hollow side to the camera)
LET_OUT = dict(orc=0.0, tauren=0.3, dwarf=0.3)   # (how much of a broader arm the class sets' and people's great shoulders are let out for; else 0.6)
STEP = dict(torso=(14.3, 11), belt=(10, 9), collar=(14, 10), leg=(12, 10), boot=(12, 8), arm=(13, 11), gown=(13, 12), fore=(12, 9), hand=(12, 8), pad=(10, 10), head=(17, 13), skirt=(8.5, 26))
def polys(g): return [] if g.is_empty else [g] if g.geom_type == 'Polygon' else [q for h in getattr(g, 'geoms', []) for q in polys(h)]
def cutout(shape, where):
    """The outline as triangles on a grid: flat points, faces, and its edges in order."""
    dx, dy = STEP.get(where, (8, 7)); x0, y0, x1, y1 = shape.bounds; pts, tri, ids = [], [], {}
    def pid(q):
        k = (round(q[0], 3), round(q[1], 3))
        if k not in ids: ids[k] = len(pts); pts.append(k)
        return ids[k]
    from shapely.prepared import prep
    pre = prep(shape); b = SHEET[where]
    for i in range(int(math.floor(x0 / dx)), int(math.ceil(x1 / dx))):
        for j in range(int(math.floor(y0 / dy)), int(math.ceil(y1 / dy))):
            c = sbox(i * dx, j * dy, (i + 1) * dx, (j + 1) * dy)
            if not pre.intersects(c): continue
            if pre.contains(c): a, b_, c_, d = pid((i * dx, j * dy)), pid(((i + 1) * dx, j * dy)), pid(((i + 1) * dx, (j + 1) * dy)), pid((i * dx, (j + 1) * dy)); tri += [(a, b_, c_), (a, c_, d)] if (i + j) % 2 else [(a, b_, d), (b_, c_, d)]; continue
            for g in polys(shape.intersection(c)):
                if g.area < 0.02: continue
                rs = [list(r.coords)[:-1] for r in (g.exterior, *g.interiors)]; R = np.array([q for r in rs for q in r], float); T_ = earcut.triangulate_float64(R, np.cumsum([len(r) for r in rs]).astype(np.uint32)).reshape(-1, 3); m = [pid(q) for q in R]
                for t in T_:
                    f = [m[int(k)] for k in t]; A = [pts[k] for k in f]; ar = (A[1][0] - A[0][0]) * (A[2][1] - A[0][1]) - (A[2][0] - A[0][0]) * (A[1][1] - A[0][1])
                    if abs(ar) > 1e-4 and len(set(f)) == 3: tri.append(tuple(f if ar > 0 else f[::-1]))
    F_ = np.array(tri, int); e = {}
    for f in tri:
        for i in range(3): e[(f[i], f[(i + 1) % 3])] = 1
    rim = [k for k in e if (k[1], k[0]) not in e]; return np.array(pts, float), F_, rim
def bil(xs, ys, A, x, y):
    i = np.clip((x - xs[0]) / (xs[1] - xs[0]), 0, len(xs) - 1.0001); j = np.clip((y - ys[0]) / (ys[1] - ys[0]), 0, len(ys) - 1.0001); a, b = i.astype(int), j.astype(int); u, v = (i - a), (j - b)
    if A.ndim == 3: u, v = u[:, None], v[:, None]
    return (A[b, a] * (1 - u) + A[b, a + 1] * u) * (1 - v) + (A[b + 1, a] * (1 - u) + A[b + 1, a + 1] * u) * v
FLAT = {}
def cut_piece(s, b, p, at):
    """One piece on one body: corners, ways out, places on the sheet, weights, faces."""
    H, k, whole = at[p.where]; key = (s.name, id(p)); B = SHEET[p.where]
    if key not in FLAT:
        own = unary_union([Polygon(q['o']).buffer(0) if q['kind'] == 'plate' else Polygon(G.ribbon(q['L'], q['R'])).buffer(0) for q in p.arm.parts if q['kind'] in ('plate', 'tube')]); FLAT[key] = cutout(own.buffer(0.25).buffer(-0.25).intersection(sbox(B[1], B[3], B[2], B[4])).simplify(0.22), p.where)
    Q, F_, rim = FLAT[key]; xs, ys, Pt, N, W = robe_lattice(b, p) if isinstance(p, robe) else collar_lattice(b, p) if p.where == 'collar' else pad_lattice(b, p) if isinstance(p, pads) else form_lattice(b, p) if isinstance(p, form) else lattice(b, B[0], bool(p.k.get('snug') or p.k.get('tight'))); x, y = Q[:, 0], Q[:, 1]
    pos, nor = bil(xs, ys, Pt, x, y), bil(xs, ys, N, x, y); nor /= np.maximum(np.linalg.norm(nor, axis=1, keepdims=True), 1e-9)
    hx, hy = np.clip((x - B[1]) * k, 0, H.shape[1] - 1).astype(int), np.clip((y - B[3]) * k, 0, H.shape[0] - 1).astype(int); up = H[hy, hx] * U * p.k.get('rise', 0.55) + p.off
    if p.flare: up = up + np.interp(y, [q[0] for q in p.flare], [q[1] for q in p.flare])
    if p.k.get('snug'): up = up - p.k['snug'] * np.clip((y - 84) / 34, 0, 1) + (0.018 if b.race == 'dwarf' else 0) + 0.046 * np.exp(-((np.abs(x) - 66) / 40) ** 2 - ((y - 92) / 24) ** 2) + (0.03 * np.exp(-(x / 40) ** 2) if b.race == 'draenei' else 0) # (a band leans in to the brow; a dwarf's hair is thick, a man's stands out at the temples)
    if b.race == 'dwarf' and B[0] == 'torso' and p.slot == 'chest': up = up + 0.012 # (deep-chested)
    if p.k.get('bulge'): up = up + p.k['bulge'](x, y)
    if B[0] == 'torso' and p.slot == 'chest' and p.where == 'torso': up = up + 0.014 * np.clip(1 - y / 12, 0, 1); pos = pos + np.array([0, 1, 0]) * (np.clip(1 - y / 12, 0, 1) * 0.03 * (np.abs(x) > 60))[:, None] # (up over the tunic's neck)
    top = pos + nor * up[:, None]; w = {n: bil(xs, ys, A, x, y) for n, A in W.items()}
    if p.where == 'torso' and p.slot == 'legs': top = top - np.array([0, 1, 0]) * (np.clip(y - 164, 0, 11) * 0.0032)[:, None] # (down over the hem of the tunic under it)
    thick = p.pad['thick'] if isinstance(p, pads) else p.k.get('thick', 0.016); solid = isinstance(p, (pads, robe, form)) or p.where == 'collar' or p.flare; low = top - nor * thick
    uv = np.stack([B[6] + (x - B[1]) * B[5], B[7] + (y - B[3]) * B[5]], 1) / [WIDE, s.tall]; n = len(Q)
    # the way out of the top, from its own faces
    Fw = F_[:, ::-1] if not isinstance(p, pads) else F_[:, ::-1]; fn = np.cross(top[Fw[:, 1]] - top[Fw[:, 0]], top[Fw[:, 2]] - top[Fw[:, 0]]); flip = (fn * nor[Fw[:, 0]]).sum() < 0
    if flip: Fw = Fw[:, ::-1]; fn = -fn
    vn = np.zeros_like(top); [np.add.at(vn, Fw[:, i], fn) for i in range(3)]; vn = vn / np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-9) * 0.75 + nor * 0.25; vn /= np.linalg.norm(vn, axis=1, keepdims=True)
    V, Nn, T_, F2, I_ = [top], [vn], [uv], [Fw], [np.arange(n)]; o = n
    seam = lambda q: abs(abs(q) - B[2]) < 0.01 and B[0] in ('torso', 'arm', 'leg', 'head', 'skirt') and p.where != 'pad' # (the seam at the back isn't an edge)
    E = [(a, c) for a, c in rim if not (seam(x[a]) and seam(x[c]))]
    if E:
        E = np.array(E); a, c = E[:, 0], E[:, 1]; out = np.cross(top[c] - top[a], nor[a]); out /= np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9); m = len(E)
        V.append(np.concatenate([top[a], top[c], low[a], low[c]])); f = np.array([(i, i + m, i + 3 * m) for i in range(m)] + [(i, i + 3 * m, i + 2 * m) for i in range(m)]); g = np.cross(V[-1][f[:, 1]] - V[-1][f[:, 0]], V[-1][f[:, 2]] - V[-1][f[:, 0]])
        mid = ((x[a] + x[c]) / 2, (y[a] + y[c]) / 2); t = np.stack([x[c] - x[a], y[c] - y[a]], 1); sg = 1 if True else -1; ow = bil(xs, ys, Pt, mid[0] + t[:, 1] * 0.2, mid[1] - t[:, 0] * 0.2) - bil(xs, ys, Pt, *mid); wrong = (g * np.concatenate([ow, ow])).sum() < 0
        if wrong: f = f[:, ::-1]; g = -g
        g = g[:m] / np.maximum(np.linalg.norm(g[:m], axis=1, keepdims=True), 1e-9); Nn.append(np.concatenate([g] * 4)); T_.append(np.concatenate([uv[a], uv[c], uv[a], uv[c]])); F2.append(f + o); I_.append(np.concatenate([a, c, a, c])); o += 4 * m
    lined = B[0] == 'head' and not solid
    if solid or lined: V.append(low); Nn.append(-vn); T_.append(np.tile(np.array(s.lining) / [WIDE, s.tall], (n, 1)) if lined else uv); F2.append(Fw[:, ::-1] + o); I_.append(np.arange(n)); o += n
    ix = np.concatenate(I_); return np.concatenate(V), np.concatenate(Nn), np.concatenate(T_), {k_: v[ix] for k_, v in w.items()}, np.concatenate(F2)
def steady(A):   # (where a horn runs dead straight along the way it's measured from, its neighbour's side does)
    n = np.linalg.norm(A, axis=1); ok = np.nonzero(n > 0.05)[0]
    if not len(ok): return np.tile([1.0, 0, 0], (len(A), 1))
    A = A[ok[np.abs(np.arange(len(A))[:, None] - ok[None]).argmin(1)]]; return A / np.linalg.norm(A, axis=1, keepdims=True)
def rod(s, b, p):
    """A horn (or a crest's flat blade) on one body."""
    X, Y, z = s.solid[p['m']]; uvof = lambda u, v: np.stack([X + u * z, Y + v * z], -1) / [WIDE, s.tall]
    if 'blade' in p:
        o = np.array(p['blade']); n = len(o); R = o; tri = earcut.triangulate_float64(R, np.array([n], np.uint32)).reshape(-1, 3); x = p.get('x', 0.0); L = np.stack([np.full(n, x + p['thick'] / 2), o[:, 1], o[:, 0]], 1); M = L - [p['thick'], 0, 0]; vv = (o[:, 1] - o[:, 1].min()) / np.ptp(o[:, 1]); q = uvof(np.full(n, 0.5), 1 - vv)
        V = np.concatenate([L, M, L, M]); T_ = np.concatenate([q] * 4); area = G.area(list(map(tuple, o))); F_ = [t if sgn(o, t) < 0 else t[::-1] for t in tri]; F_ = [tuple(t) for t in F_] + [tuple(t[::-1] + n) for t in F_]; F_ += [f for i in range(n) for j in [(i + 1) % n] for f in ([(2 * n + i, 2 * n + j, 3 * n + j), (2 * n + i, 3 * n + j, 3 * n + i)] if area > 0 else [(2 * n + i, 3 * n + j, 2 * n + j), (2 * n + i, 3 * n + i, 3 * n + j)])]; F_ = np.array(F_, int)
        e = np.roll(o, -1, 0) - np.roll(o, 1, 0); out = np.stack([e[:, 0] * 0, -e[:, 0], e[:, 1]], 1) * (1 if area > 0 else -1); out /= np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9); N = np.concatenate([np.tile([1., 0, 0], (n, 1)), np.tile([-1., 0, 0], (n, 1)), out, out])
        if 'turn' in p or 'z' in p: a = math.radians(p.get('turn', 0)); R_ = np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]]); at_ = np.array([x, 0, 0]); V = (V - at_) @ R_ + at_ + np.array([0, 0, p.get('z', 0.0)]); N = N @ R_; V[:, 2] += p.get('lean', 0.0) * (V[:, 1] - V[:, 1].min())
    else:
        L = np.array(p['horn'], float); n = len(L); t = np.linspace(0, 1, n); from scipy.interpolate import make_interp_spline; m = max(n, p.get('rings', 7)); L = make_interp_spline(t, L, k=min(3, n - 1))(np.linspace(0, 1, m)) if n > 2 else np.stack([np.interp(np.linspace(0, 1, m), t, L[:, i]) for i in range(3)], 1); r = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(p['r'])), p['r']); sd = p['sides']
        D = np.gradient(L, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True); A = np.cross(D, [0, 0, 1.0]) if abs(D[0][2]) < 0.8 else np.cross(D, [0, 1.0, 0]); A = steady(A); C = np.cross(D, A); an = np.linspace(0, 2 * math.pi, sd + 1); fl = p.get('flat', 1.0)
        N = (np.cos(an)[None, :, None] * A[:, None] + np.sin(an)[None, :, None] * C[:, None]); V = L[:, None] + (np.cos(an)[None, :, None] * A[:, None] + fl * np.sin(an)[None, :, None] * C[:, None]) * np.maximum(r, 0.001)[:, None, None]; T_ = uvof(np.tile(np.abs(np.linspace(-1, 1, sd + 1))[None], (m, 1)) * 0.9, np.tile(np.linspace(0, 1, m)[:, None], (1, sd + 1)))
        V, N, T_ = V.reshape(-1, 3), N.reshape(-1, 3), T_.reshape(-1, 2); F_ = np.array([f for i in range(m - 1) for j in range(sd) for q in [i * (sd + 1) + j] for f in ((q, q + 1, q + sd + 2), (q, q + sd + 2, q + sd + 1))], int)
        g = np.cross(V[F_[:, 1]] - V[F_[:, 0]], V[F_[:, 2]] - V[F_[:, 0]]); F_ = F_[:, ::-1] if (g * N[F_[:, 0]]).sum() < 0 else F_
    if p['on'] == 'head': sc, fwd, up = b.helm; Q = Rx(b.bend.get('head', 0.0)); V = b.B['head'] + ((V - REF['head']) * sc + np.array([0, up, fwd])) @ Q.T; N = N @ Q.T; w = {'head': np.ones(len(V))}
    elif p['on'] == 'pad': b.big = getattr(b, 'big', None) or shoulder(b); Q = laid(b); V = b.B['upperarm.l'] + ((V - REF['upperarm.l']) * b.big) @ Q.T; N = N @ Q.T; w = {'upperarm.l': np.full(len(V), 0.5), 'chest': np.full(len(V), 0.5)}
    else: Q = Rx(b.bend.get(p['on'], 0.0)); V = b.B[p['on']] + (V - REF[p['on']]) @ Q.T; N = N @ Q.T; w = {p['on']: np.ones(len(V))}
    return V, N, T_, w, F_
def sgn(o, t): a, b, c = o[t[0]], o[t[1]], o[t[2]]; return (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
def mirror(q): V, N, T_, w, F_ = q; k = np.array([-1., 1, 1]); return V * k, N * k, T_, {n.replace('.l', '.#').replace('.r', '.l').replace('.#', '.r'): x for n, x in w.items()}, F_[:, ::-1]
def make(s, b, at):
    slots, lights = {}, {}
    for p in s.pieces:
        d = isinstance(p, dict)
        if d and 'light' in p:
            q = lit(b, p); lights.setdefault(p['slot'], []).append(q)
            if p['both']: V, C, w, F_ = q; lights[p['slot']].append((V * [-1, 1, 1], C, {n.replace('.l', '.#').replace('.r', '.l').replace('.#', '.r'): x for n, x in w.items()}, F_))
            continue
        q = rod(s, b, p) if d else cut_piece(s, b, p, at); slot = p['slot'] if d else p.slot; slots.setdefault(slot, []).append(q)
        if (p['both'] if d else p.both if isinstance(p, form) else p.k.get('both', True) and p.where in ('arm', 'gown', 'fore', 'hand', 'leg', 'boot', 'pad')): slots[slot].append(mirror(q))
    out = {}
    for slot, qs in slots.items():
        names = sorted({n for q in qs for n in q[3]}); o = 0; V, N, T_, F_, W = [], [], [], [], []
        for q in qs: V.append(q[0]); N.append(q[1]); T_.append(q[2]); F_.append(q[4] + o); o += len(q[0]); W.append(np.stack([q[3].get(n, np.zeros(len(q[0]))) for n in names], 1))
        W = np.concatenate(W); top = np.argsort(-W, 1)[:, :4]; ww = np.take_along_axis(W, top, 1); ww = np.clip(ww, 0, None); ww[ww < 0.02] = 0; ww /= ww.sum(1, keepdims=True)
        if top.shape[1] < 4: k = 4 - top.shape[1]; top = np.pad(top, ((0, 0), (0, k))); ww = np.pad(ww, ((0, 0), (0, k)))
        out[slot] = dict(names=names, V=np.concatenate(V).round(5).ravel().tolist(), N=np.concatenate(N).round(3).ravel().tolist(), T=np.concatenate(T_).round(5).ravel().tolist(), F=np.concatenate(F_).ravel().tolist(), J=top.ravel().tolist(), W=ww.round(4).ravel().tolist())
    for slot, qs in lights.items():
        names = sorted({n for q in qs for n in q[2]}); W = np.concatenate([np.stack([q[2].get(n, np.zeros(len(q[0]))) for n in names] + [np.zeros(len(q[0]))] * (4 - len(names)), 1) for q in qs]); o = 0; F_ = []
        for q in qs: F_.append(q[3] + o); o += len(q[0])
        out[slot]['light'] = dict(names=names, V=np.concatenate([q[0] for q in qs]).round(5).ravel().tolist(), C=np.concatenate([q[1] for q in qs]).round(4).ravel().tolist(), J=(np.tile([0, 1, 2, 3], (len(W), 1)) * (W > 0)).ravel().tolist(), W=W.round(4).ravel().tolist(), F=np.concatenate(F_).ravel().tolist())
    return out

# ── The class sets' (sheets numbered from 200) ────────────────────────────────────────────────────────────────────────────────
def classset(n): return n[-3:].isdigit() and int(n[-3:]) >= 100   # (and the bosses' own, from 100, since 2026-12-31: their great shoulders had crowded an Orc's face as the sets' had)
MORE = {f'{k}{i}' for k, a, b in (('leather', 30, 40), ('plate', 30, 40), ('cloth', 50, 70)) for i in range(a, b)}   # (the second suit of each level, 2026-12-30: the first two places also cured of the boots' paint on the back of the arms)
_place, _sheet, _lit = {k: SHEET[k] for k in ('leg', 'boot', 'hand', 'fore', 'arm')}, sheet, lit
def sheet(s):   # (their boots, gloves and bracers painted a hair smaller, each clear of the next: the older place runs the glove off the sheet's edge)
    q = dict(leg=(2.5, 3, 660), boot=(2.5, 342, 660), hand=(2.36, 678, 660), fore=(2.5, 379, 980))
    if s.name in MORE: q['arm'] = (2.56, 0, 980)
    for k, v in _place.items(): SHEET[k] = v[:5] + q[k] if k in q and (classset(s.name) or s.name in MORE) else v
    s.skirted = s.tall >= TALL_ROBE; return _sheet(s)
def lit(b, p):   # (a light on the right shoulder alone, its place written as if for the left)
    if p['on'] != 'pad.r': return _lit(b, p)
    V, C, w, F_ = _lit(b, {**p, 'on': 'pad'}); return V * [-1, 1, 1], C, {n.replace('.l', '.r'): x for n, x in w.items()}, F_
def _right(fn):   # on='pad.r': a form or horn on the right shoulder alone, its numbers written as if for the left
    def one_(s, b, p, *a):
        d = isinstance(p, dict); on = p['on'] if d else getattr(p, 'on', None)
        if on != 'pad.r': return fn(s, b, p, *a)
        if d: return mirror(fn(s, b, {**p, 'on': 'pad'}, *a))
        p.on = 'pad'
        try: return mirror(fn(s, b, p, *a))
        finally: p.on = on
    return one_
def _edged(fn):   # a thick form's edge wears the paint just inside it, bent over, not one line of it drawn out into stripes like wood (these sheets only)
    def one_(s, b, p, *a):
        w = STEP.get(p.where); st = p.k.get('step') if isinstance(p, form) else None   # (step: how fine a flat form is cut; a flat one needs few corners)
        if st: STEP[p.where] = st
        try: r = fn(s, b, p, *a)
        finally:
            if st: STEP.pop(p.where) if w is None else STEP.__setitem__(p.where, w)
        if not (isinstance(p, form) and classset(s.name) and p.k.get('thick', 0) >= 0.025): return r
        Q, _, rim_ = FLAT[(s.name, id(p))]; n, m = len(Q), len(rim_)
        if len(r[0]) != 2 * n + 4 * m: return r
        T = r[2].copy(); z = np.array([WIDE, s.tall]); u, v = T[n:n + m] * z, T[n + m:n + 2 * m] * z; t = v - u; q = np.stack([-t[:, 1], t[:, 0]], 1) / np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-6) * min(p.k['thick'] * 170, 12)
        T[n + 2 * m:n + 3 * m] = (u + q) / z; T[n + 3 * m:n + 4 * m] = (v + q) / z; return (r[0], r[1], T, *r[3:])
    return one_
rod, cut_piece = _right(rod), _right(_edged(cut_piece))
_sw = swatch
def _ground(m, z=128):   # 'blued:rrggbb' on a horn: ground, polished steel, a facet's light down it and a few fine scratches, none of the older swatch's mottling
    if not m.startswith('blued:'): return _sw(m, z)
    c, _ = G.stuff(m); g = np.linspace(0, 1, z)[:, None] * np.ones((1, z)); x = np.linspace(0, 1, z)[None] * np.ones((z, 1)); rg = np.random.default_rng(sum(map(ord, m))); n = lambda a, b, k: G.noise((z, z), a, b, k)[:z, :z]
    t = 0.72 + 0.42 * g + 0.035 * n(1.2, 1.2, 1) + 0.05 * n(1.2, 30, 5) + 0.07 * np.clip(n(26, 26, 2), -2, 2) + 0.30 * np.exp(-((x - 0.62) / 0.10) ** 2) - 0.14 * np.exp(-((x - 0.44) / 0.07) ** 2) - 0.12 * np.clip((0.2 - x) / 0.2, 0, 1); Y, X_ = np.mgrid[0:z, 0:z]
    for i in range(9): a, b, l, w = rg.uniform(0, z), rg.uniform(0, z), rg.uniform(6, 18), rg.uniform(-0.6, 0.6); d = (X_ - b) - w * (Y - a); t += np.where((Y > a) & (Y < a + l), 0.12 * np.exp(-((d - 1.3) / 0.8) ** 2) - 0.14 * np.exp(-(d / 0.7) ** 2), 0)
    r = c[None, None] * np.clip(t, 0.3, 1.9)[..., None] + (np.clip(t - 1.1, 0, 1) * 0.4)[..., None]; return Image.fromarray((np.clip(np.dstack([r, np.ones((z, z))]), 0, 1) * 255).astype('u1'), 'RGBA')
swatch = _ground
def one(a):
    name, dir, out, races = a
    try:
        s = SUITS[name]; im, at = sheet(s); im.save(f'{out}/{name}.png'); n = {}
        for r in ['h'] + [r for r in races if r != 'h']:
            b = Body(dir, s.body, r)
            if classset(name): b.big = shoulder(b) ** LET_OUT.get(b.race, 0.6)   # (their great shoulders let out less for a broad arm than an ordinary suit's: an Orc's stood over his head)
            q = make(s, b, at)
            if r in races: json.dump(dict(set=name, hero=s.body, race=r, slots=q, **(dict(skirt=[1645 / s.tall, 1985 / s.tall]) if s.skirted else {})), open(f'{out}/{name}_{r}.json', 'w')); n[r] = sum(len(x['F']) // 3 for x in q.values())
        return f'{name} {max(n.values())} triangles'
    except Exception: import traceback; return f'!! {name} {traceback.format_exc()[-1500:]}'
if __name__ == '__main__':
    sys.modules['tailor'] = sys.modules['__main__']; import glob, importlib; sys.path.insert(0, HERE)
    a = sys.argv[1:]; races = RACES
    if '-r' in a: i = a.index('-r'); races = a[i + 1].split(','); a = a[:i] + a[i + 2:]
    dir, out, *ask = a; os.makedirs(out, exist_ok=True)
    texts = {f: open(f).read() for f in glob.glob(HERE + '/suits_*.py')}
    for f in sorted(texts):
        if ask and all(any(f"suit('{n}'" in t for t in texts.values()) for n in ask) and not any(f"suit('{n}'" in texts[f] for n in ask): continue   # (only the files that have what's asked for: the rest take most of a minute to read)
        try: importlib.import_module(os.path.basename(f)[:-3])
        except Exception as e: # (someone else's file may be half written: only what's asked for has to be right)
            if not ask: raise
            print('!!', os.path.basename(f), type(e).__name__, e, 'line', getattr(e, 'lineno', None) or (e.__traceback__.tb_next or e.__traceback__).tb_lineno)
    from multiprocessing import Pool
    with Pool(4) as pool:
        for r in pool.imap_unordered(one, [(n, dir, out, races) for n in SUITS if not ask or n in ask]): print(r, flush=True)
