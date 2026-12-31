# The forge: our weapons, each drawn as a stack of shapes that is at once sculpted (a low-poly model with real thickness)
# and painted (worn steel, grain, scales, bone, glow), as WoW's own weapons are: few triangles, a rich hand-painted skin.
# Every shape is written by hand after WoW's own model of the weapon; none of Blizzard's pictures goes into one.
#
#   python scripts/arms/forge.py <out dir> [name ...]    writes gw_<name>.glb and <name>.png (what it looks like flat)
#
# How one is written (axes.py, swords.py ...): `with arm('name', grip=20):` and then its parts, from the back to the front.
# Lengths are in the units it was sketched in: `at=(butt x, middle line's y, tip x)` says where it lay on the sketch, x along it
# and y down the page (an axe's edge down; a tip to the left of its butt is turned round), as a drawing 660 across. A path is 'u,v u,v ...'; starting '~' it is a curve through its points, but for a corner written 'u,v!'.
import io, json, math, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from shapely.geometry import Polygon
import mapbox_earcut as earcut

HERE = os.path.dirname(os.path.abspath(__file__))
SPANS = json.load(open(os.path.join(HERE, 'spans.json')))   # (how long each is, and where the hand is on it, in metres)
ARMS = {}

# ── Paths ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
def pts(s):
    """The points of a path as written: (curve?, [(u, v, corner?)])."""
    if not isinstance(s, str): return False, [(p[0], p[1], True) for p in s]
    x0, y0, K, way = ME[0].at; rc, rs = ME[0].rot
    c = s.lstrip().startswith('~'); out = []
    for w in s.replace('~', ' ').split():
        k = w.endswith('!'); a = [float(q) for q in w.rstrip('!').split(',')]; a = [x0 + (a[0] - x0) * rc + (a[1] - y0) * rs, y0 - (a[0] - x0) * rs + (a[1] - y0) * rc] if rs else a; a = a[::-1] if ME[0].lay == 'fist' else a; out.append(((a[0] - x0) * K * way, (a[1] - y0) * K * (-1 if ME[0].lay == 'fist' else 1), k or not c))
    return c, out
def curve(P, closed, n=5):
    N = len(P); out = []
    for i in range(N if closed else N - 1):
        a, b = P[i], P[(i + 1) % N]; p1, p2 = np.array(a[:2]), np.array(b[:2])
        if a[2] and b[2]: out.append(tuple(p1)); continue
        p0 = p1 * 2 - p2 if a[2] or (not closed and i == 0) else np.array(P[i - 1][:2]); p3 = p2 * 2 - p1 if b[2] or (not closed and i + 2 >= N) else np.array(P[(i + 2) % N][:2])
        for k in range(n):
            t = k / n; q = 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3); out.append(tuple(q))
    if not closed: out.append(tuple(P[-1][:2]))
    return out
def outline(s, sym=False, n=5):
    if not isinstance(s, str) and not isinstance(s[0], str): return list(s)
    _, P = pts(s)
    if sym: # (the upper half, from left to right; its mirror closes it)
        if ME[0].lay == 'shield' and sum(q[1] for q in P) > 0: P = [(u, -v, *k) for u, v, *k in P]
        half = curve(P, False, n); q = Polygon([(u, min(v, 0.0) if P[0][1] <= 0.5 else v) for u, v in half] + [(half[-1][0], 0), (half[0][0], 0)]).buffer(0.005); m = q.union(Polygon([(u, -v) for u, v in q.exterior.coords]) if q.geom_type == 'Polygon' else q).buffer(0)
        m = max(m.geoms, key=lambda g: g.area) if m.geom_type != 'Polygon' else m; r = list(m.simplify(0.01).exterior.coords)[:-1]; return r if area(r) > 0 else r[::-1]
    return curve(P, True, n)
SYM = [0.0] # (the middle line)
def circle(u, v, r, ry=None, n=14, a0=0): return [(u + math.cos(a0 + 2 * math.pi * k / n) * r, v + math.sin(a0 + 2 * math.pi * k / n) * (ry or r)) for k in range(n)]
def turn(P, a, u=0, v=0):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return [(u + x * c - y * s, v + x * s + y * c) for x, y in P]

# ── What things are made of ───────────────────────────────────────────────────────────────────────────────────────────
STUFF = { # name: (colour, how it's painted)
    'steel': (0xa9b1bd, 'metal'), 'bright': (0xd9dfe8, 'metal'), 'dark': (0x4a505c, 'metal'), 'black': (0x2a2a33, 'metal'), 'iron': (0x6d7480, 'metal'), 'gold': (0xd09a34, 'metal'), 'pale': (0xe8cf8c, 'metal'),
    'silver': (0xcfd3da, 'polish'), 'bronze': (0x94653a, 'metal'), 'copper': (0xb8683c, 'metal'), 'brass': (0xa98236, 'metal'), 'rust': (0x7a4b35, 'metal'), 'blued': (0x55708e, 'metal'),
    'wood': (0x7c5030, 'wood'), 'dwood': (0x4a3022, 'wood'), 'lwood': (0xa97a48, 'wood'), 'bark': (0x5c4630, 'wood'), 'leather': (0x6b4229, 'hide'), 'dleather': (0x3a2620, 'hide'), 'cloth': (0x8c2f26, 'hide'),
    'bone': (0xd9caa4, 'bone'), 'obone': (0xa58d66, 'bone'), 'horn': (0x5b4a3c, 'bone'), 'stone': (0x7d7c7a, 'stone'), 'dstone': (0x4e4d52, 'stone'), 'crystal': (0x7fc4ee, 'crystal'), 'flesh': (0x9b4a3c, 'flesh'), 'glow': (0x7fe9ff, 'glow'), 'gem': (0xc7263a, 'gem'),
}
def stuff(m):
    """'steel', 'steel:5a7896' (that stuff in another colour)."""
    a, _, h = m.partition(':'); c, s = STUFF[a]; c = int(h, 16) if h else c; return np.array([(c >> 16) & 255, (c >> 8) & 255, c & 255], float) / 255, s

class Arm:
    def __init__(self, name, grip=None, res=512, shaft=None, side=False, at=(0, 0, 100), lay=None, dome=0, back='dwood', deep=2.0):
        self.rot = (1.0, 0.0); self.dome, self.back, self.deep = dome, back, deep
        if len(at) == 4: d = math.dist(at[:2], at[2:]); self.rot = ((at[2] - at[0]) / d, (at[3] - at[1]) / d or 1e-9); at = (at[0], at[1], at[0] + d) # (a shield: from its foot to its top, however it lay)
        x0, y0, x1 = at; self.at = (x0, y0, 100 / abs(x1 - x0), 1 if x1 > x0 else -1); u = lambda x: (x - x0) * self.at[2] * self.at[3]
        shaft = tuple(sorted(map(u, shaft))) if shaft else None; grip = u(grip) if grip is not None else None
        self.name, self.res, self.shaft, self.side, self.lay = name, res, shaft, side, lay; self.parts = []; self.grip = grip; self.off = 0.0; self.stack = []
        self.verts, self.faces = [], []
ME = [None]
class arm:
    def __init__(self, name, **k): self.a = Arm(name, **k)
    def __enter__(self): ME[0] = self.a; SYM[0] = 0.0; return self.a
    def __exit__(self, *e): ARMS[self.a.name] = self.a; ME[0] = None; return False
def like(name, of, **recolour):
    """The same shape as another in other colours: recolour={'steel': 'gold', ...} by the stuff as written there."""
    s = ARMS[of]; a = Arm(name, res=s.res); a.grip, a.shaft, a.side, a.at, a.lay = s.grip, s.shaft, s.side, s.at, s.lay; a.rot, a.dome, a.back, a.deep = s.rot, s.dome, s.back, s.deep; r = recolour.get('swap', recolour)
    def sw(x): return r.get(x, x) if isinstance(x, str) else tuple(sw(i) for i in x) if isinstance(x, tuple) else x
    a.parts = [{k: sw(v) if k in ('m', 'e', 'to', 'm2', 'pat', 'inlay', 'wrap', 'rings', 'set') else v for k, v in p.items()} for p in s.parts]; ARMS[name] = a

def P(path, m, t=8, b=8, e=None, sym=False, twin=False, **k):
    """A plate: its outline, stuff, half-thickness and how broad its bevel is. e: its edge's own stuff, or (stuff, width). to: the
    stuff it runs into along `way` ('u', '-u', 'v', '-v', 'out'). dome: rounded, not flat. pat: a pattern. sym: the path is its upper half.
    twin: and its mirror image. low: hollowed that much. lift: how far it stands over what's under it."""
    o = outline(path, sym, k.pop('n', 5)); z = ME[0].at[2]; q = dict(kind='plate', o=o, m=m, t=t * z, b=b * z, e=(e[0], e[1] * z) if isinstance(e, tuple) else e, **{a: (c * z if a in ('lift',) else c) for a, c in k.items()}); ME[0].parts.append(q)
    if twin: ME[0].parts.append({**q, 'o': [(u, 2 * SYM[0] - v) for u, v in reversed(o)]})
def T(path, r, m, sides=6, twin=False, **k):
    """A rod, haft, horn or tentacle along a path; r: its radius, or one a point. wrap: (stuff, turns) wound round it. rings: [(where 0-1, stuff, how wide)]."""
    c, Q = pts(path); L = curve(Q, False, k.pop('n', 5) if c else 1); r = [x * ME[0].at[2] for x in (r if isinstance(r, (list, tuple)) else [r, r])]
    d = np.concatenate([[0], np.cumsum([math.dist(L[i], L[i + 1]) for i in range(len(L) - 1)])]); s = d / d[-1]
    if c and len(r) == len(Q): R = np.interp(np.linspace(0, len(Q) - 1, len(L)), range(len(r)), r)
    else: R = np.interp(s, np.linspace(0, 1, len(r)), r)
    q = dict(kind='tube', L=L, R=list(R), s=list(s), m=m, sides=sides, **k); ME[0].parts.append(q)
    if twin: ME[0].parts.append({**q, 'L': [(u, 2 * SYM[0] - v) for u, v in L]})
def O(u, v, r, m, ry=None, set=None, twin=False, n=12, **k):
    """A ball, stud or stone; set: the stuff of the ring it sits in."""
    x0, y0, z, way = ME[0].at
    if ME[0].lay == 'fist': u, v = v, 2 * y0 - u; r, ry = ry or r, r
    rc, rs = ME[0].rot; u, v = ((u - x0) * rc + (v - y0) * rs) * z * way, (-(u - x0) * rs + (v - y0) * rc) * z; c = lambda a, b: circle(u, w, a * z, b * z, n=n)
    for w in ((v, -v) if twin else (v,)):
        if set: P(c(r * 1.45, (ry or r) * 1.45), set, t=2, b=r * 0.4, lift=2)
        P(c(r, ry or r), m, t=k.get('t', r * 0.8), b=min(r, ry or r), dome=True, lift=k.get('lift', r * 0.45), **{a: b for a, b in k.items() if a not in ('t', 'lift')})
def I(path, w, m, sym=False, twin=False, closed=False, **k):
    """Something inlaid or engraved: a painted line of that width (one, or one a point) and stuff, laid on whatever's there. 'glow' shines."""
    c, Q = pts(path); L = curve(Q, closed, k.pop('n', 6)) if c else [q[:2] for q in Q] + ([Q[0][:2]] if closed else [])
    w = [x * ME[0].at[2] for x in (w if isinstance(w, (list, tuple)) else [w, w])]; q = dict(kind='line', L=L, w=list(w), m=m, **k); ME[0].parts.append(q)
    if twin or sym: ME[0].parts.append({**q, 'L': [(u, 2 * SYM[0] - v) for u, v in L]})
def F(path, m, sym=False, twin=False, **k):
    """A painted patch, no thicker than what it's on. soft: how far its edge melts away (1 to 4), a wash of light or dirt; amt: how strong."""
    o = outline(path, sym); q = dict(kind='patch', o=o, m=m, **k); ME[0].parts.append(q)
    if twin: ME[0].parts.append({**q, 'o': [(u, 2 * SYM[0] - v) for u, v in o]})
def dots(path, r, m, twin=False, **k):
    """Rivets, painted."""
    for u, v, _ in pts(path)[1]:
        for w in ((v, -v) if twin else (v,)): ME[0].parts.append(dict(kind='patch', o=circle(u, w, r * ME[0].at[2], n=10), m=m, stud=True, **k))

class both:
    """`with both(x):` what's put down here is on the other side of x as well, turned about (a bow's limbs)."""
    def __init__(self, x): self.x = x
    def __enter__(self): self.n = len(ME[0].parts)
    def __exit__(self, *e):
        x0, _, z, way = ME[0].at; c = 2 * (self.x - x0) * z * way
        for p in ME[0].parts[self.n:]:
            q = dict(p)
            if 'o' in q: q['o'] = [(c - w[0], w[1]) for w in reversed(q['o'])]
            if 'L' in q: q['L'] = [(c - w[0], w[1]) for w in q['L']]
            ME[0].parts.append(q)
class wings:
    """What stands out from both sides of a thing drawn side on (a crossbow's limbs), at height y: `with wings(y):`, last of all, x as on the
    drawing and the other measure how far out it is. It is painted on a strip of its own under the rest."""
    def __init__(self, y): self.y = y
    def __enter__(self):
        m = ME[0]; self.n = len(m.parts); lo = max([q[1] for p in m.parts for q in p.get('o', [])] + [q[1] + p['R'][i] for p in m.parts if p['kind'] == 'tube' for i, q in enumerate(p['L'])]) + 2
        self.was = m.at; self.off = lo; self.v = (self.y - m.at[1]) * m.at[2]; m.at = (m.at[0], -lo / m.at[2], m.at[2], m.at[3])
    def __exit__(self, *e):
        m = ME[0]; m.at = self.was
        for p in m.parts[self.n:]: p['wing'] = (self.v, self.off)
def limbs(y, line, r, m, string=None, tie=None, more=None, flat=0.6):
    """A crossbow's limbs: their line out from the stock ('x,how far out'), and the string from its end (or `tie`) to the stock at x."""
    with wings(y):
        c, Q = pts(line)
        if string: k = 1 / ME[0].at[2]; e = line.replace('~', '').split()[-1].rstrip('!'); T(f'{e} {string[0]},0', string[1] if len(string) > 1 else 1.6, string[2] if len(string) > 2 else 'cloth:c8bca0', sides=4)
        if more: more() # (barbs and plates, low, the limb over them)
        T(line, r, m, flat=flat)
def bow(name, x0, x1, y, **k):
    """A bow lying on its back, its limbs from x0 to x1, the grip's middle at height y, the string above it."""
    return arm(name, at=(x0, y, x1), lay='bow', **{'grip': (x0 + x1) / 2, **k})
def fist(name, y0, y1, x, grip, **k):
    """A fist weapon seen from above, its blades down the page from y0 to y1, its middle at x, the closed hand at `grip`. Its body goes round the hand: t 45 or so.
    How long it is comes from how wide the hand's part must be (0.36 or so)."""
    return arm(name, at=(y0, x, y1), lay='fist', grip=grip, **k)
def mitt(m, k=1.0, **q):
    """What the hand itself is in, under everything else, so no skin shows: round the closed fist and a little of the wrist."""
    a = ME[0]; lo, hi = SPANS[a.name]; f = 100 / (hi - lo); g = a.grip; ring = [(-0.23, 0.15), (-0.12, 0.145), (-0.05, 0.16), (0.06, 0.165), (0.12, 0.14), (0.15, 0.08)]
    a.parts.append(dict(kind='tube', L=[(g + y * f * k, 0.0) for y, _ in ring], R=[w * f * k for _, w in ring], s=[i / 5 for i in range(6)], m=m, sides=10, **q))
def spin(s, x, y, k, a):
    """A path drawn about 0,0 set down at (x, y), k times as large and turned a degrees."""
    c, n = math.cos(math.radians(a)) * k, math.sin(math.radians(a)) * k; out = []
    for w in s.replace('~', ' ').split(): e = '!' if w.endswith('!') else ''; p, q = map(float, w.rstrip('!').split(',')); out.append(f'{x + p * c - q * n:.2f},{y + p * n + q * c:.2f}{e}')
    return ('~' if s.lstrip().startswith('~') else '') + ' '.join(out)
def skull(x, y, r, m='bone', a=0, eye='black:1c1410', t=1.0, jaw=True, horns=None, side=False):
    """A skull, r its half-height, its crown up the page (turned a degrees): from the front, or side on, looking left."""
    D = lambda s: spin(s, x, y, r / 100, a); k = r / 100
    if horns:
        for f in (1, -1): T(D(f'~{40*f},-50 {90*f},-70 {130*f},-110 {120*f},-160'), [20 * k, 17 * k, 11 * k, 1], horns, ribs=7)
    if side:
        P(D('~-30,-90 30,-98 80,-60 92,0 70,42 30,50 10,60! 6,96 -60,100! -70,70 -78,50! -92,30 -70,-10 -74,-50'), m, t=r * 0.6 * t, b=r * 0.6, dome=True); P(D('~-66,-22! -40,-34 -14,-20 -16,12 -44,18 -62,6!'), eye, t=1, b=4 * k, lift=2); I(D('~10,60 -20,50 -66,58'), 5 * k, 'black:2a1c14')
        for q in (-60, -44, -28, -12): I(D(f'{q},56 {q},78'), 5 * k, 'black:2a1c14')
        I(D('~20,40 40,10 30,-20'), 7 * k, 'black:4a3828'); return
    P(D('~0,-100 50,-92 80,-56 80,-10 62,22 46,34! 40,64 34,92! 0,100 -34,92! -40,64 -46,34! -62,22 -80,-10 -80,-56 -50,-92' if jaw else '~0,-100 50,-92 80,-56 80,-10 62,22 46,34! 34,60! 0,64 -34,60! -46,34! -62,22 -80,-10 -80,-56 -50,-92'), m, t=r * 0.75 * t, b=r * 0.7, dome=True)
    for f in (1, -1): P(D(f'~{12*f},4! {20*f},-22 {52*f},-34 {64*f},-14 {56*f},12 {30*f},16!'), eye, t=1, b=5 * k, lift=2); I(D(f'~{8*f},-16 {30*f},-36 {66*f},-40'), 8 * k, m)
    P(D('0,10 13,34 0,30 -13,34'), 'black:1c1410', t=1, b=2 * k, lift=2); I(D('~-34,52 0,56 34,52'), 5 * k, 'black:2a1c14')
    for q in (-22, -7, 8, 23): I(D(f'{q},46 {q},{84 if jaw else 62}'), 5 * k, 'black:2a1c14')

# ── Painting ──────────────────────────────────────────────────────────────────────────────────────────────────────────
NOISE = {}
def noise(shape, sx, sy, seed):
    if (sx, sy) in NOISE: g = NOISE[sx, sy]; return g[:shape[0], :shape[1]] if shape[0] <= 1100 else g
    g = np.random.default_rng(seed).standard_normal((1100, 1100)); g = nd.gaussian_filter(g, (sy, sx), mode='wrap'); g = NOISE[sx, sy] = g / (g.std() + 1e-9); return g[:shape[0], :shape[1]]
class Canvas:
    def __init__(self, a):
        us, vs = [], []; self.fist = a.lay == 'fist'
        for p in a.parts:
            if p['kind'] == 'plate': us += [q[0] for q in p['o']]; vs += [q[1] for q in p['o']]
            if p['kind'] == 'tube':
                for (u, v), r in zip(p['L'], p['R']): us += [u - r * 0.3, u + r * 0.3]; vs += [v - r, v + r]
        self.u0, self.u1, self.v0, self.v1 = min(us) - 1, max(us) + 1, min(vs) - 1, max(vs) + 1
        self.k = 1000 / max(self.u1 - self.u0, self.v1 - self.v0); self.w, self.h = int((self.u1 - self.u0) * self.k), int((self.v1 - self.v0) * self.k)
        self.rgb = np.zeros((self.h, self.w, 3)); self.a = np.zeros((self.h, self.w)); self.glow = np.zeros((self.h, self.w)); self.H = np.zeros((self.h, self.w)); self.seed = sum(map(ord, a.name))
        self.fine = noise((self.h, self.w), 1.6, 1.6, 1); self.mid = noise((self.h, self.w), 9, 9, 2); self.broad = noise((self.h, self.w), 34, 34, 3); self.along = noise((self.h, self.w), 40, 1.6, 4); self.across = noise((self.h, self.w), 1.6, 30, 5)
        y, x = np.mgrid[0:self.h, 0:self.w]; self.U = x / self.k + self.u0; self.V = y / self.k + self.v0
    @property
    def facets(self):
        if hasattr(self, 'fc'): return self.fc
        g = np.random.default_rng(self.seed); n = 170; C = np.stack([g.uniform(self.u0, self.u1, n), g.uniform(self.v0, self.v1, n)], 1); from scipy.spatial import cKDTree # (a crystal's faces, long and narrow)
        X = np.stack([(self.U + self.V * 0.5).ravel(), (self.V * 0.75).ravel()], 1); C2 = np.stack([C[:, 0] + C[:, 1] * 0.5, C[:, 1] * 0.75], 1); i = cKDTree(C2).query(X)[1]; i = i.reshape(self.h, self.w); q = g.uniform(-1, 1, n)[i]; e = (np.abs(np.diff(i, axis=0, prepend=i[:1])) + np.abs(np.diff(i, axis=1, prepend=i[:, :1])) > 0).astype(float); self.fc = nd.gaussian_filter(q * 0.7, 1.2) + np.clip(nd.gaussian_filter(e, 1.6) * 2.2, 0, 1) * 0.75; return self.fc
    def px(self, L): return [((u - self.u0) * self.k, (v - self.v0) * self.k) for u, v in L]
    def mask(self, o):
        im = Image.new('L', (self.w * 2, self.h * 2)); ImageDraw.Draw(im).polygon([(x * 2, y * 2) for x, y in self.px(o)], fill=255); return np.asarray(im.resize((self.w, self.h), Image.BOX), float) / 255
    def stroke(self, L, W):
        im = Image.new('L', (self.w * 2, self.h * 2)); d = ImageDraw.Draw(im); Q = self.px(L); s = np.linspace(0, 1, len(Q)); W = np.interp(s, np.linspace(0, 1, len(W)), W) * self.k
        for i in range(len(Q) - 1):
            (ax, ay), (bx, by) = Q[i], Q[i + 1]; n = max(2, int(math.hypot(bx - ax, by - ay) / 1.0))
            for j in range(n + 1): t = j / n; x, y, r = (ax + (bx - ax) * t) * 2, (ay + (by - ay) * t) * 2, max(0.7, (W[i] + (W[i + 1] - W[i]) * t)); d.ellipse([x - r, y - r, x + r, y + r], fill=255)
        return np.asarray(im.resize((self.w, self.h), Image.BOX), float) / 255
    def paint(self, m, base, style, nx, ny, edge, extra=0.0):
        """Colour `base` of `style`, lit from the upper left by the slope (nx, ny), its worn edge `edge` 0-1."""
        lit = np.clip(-(nx * 0.5 + ny * 0.86), -1, 1); f, md, br, al, ac = self.fine, self.mid, self.broad, self.along, self.across; sw = np.sin(2 * np.pi * (self.U / max(np.ptp(self.U), 1e-6) * 1.15 + self.V / max(np.ptp(self.V), 1e-6) * 0.35 + 0.1)) # (the slow sweep of light down a blade)
        c = np.broadcast_to(base, (self.h, self.w, 3)).copy() if base.ndim == 1 else base.copy()
        if style == 'metal':
            tone = 1 + 0.07 * br + 0.045 * md + 0.02 * al + 0.015 * f; c *= (tone * (1 + 0.13 * sw))[..., None]
            c += (np.clip(lit, 0, 1) ** 1.5 * 0.42)[..., None] * (0.55 + 0.45 * c); c *= (1 - np.clip(-lit, 0, 1) * 0.5)[..., None]
            cold = np.clip(br, 0, 2)[..., None] * np.array([-0.012, 0.0, 0.022]); c += cold; c += (np.clip(edge * (0.2 + 0.1 * md), 0, 1))[..., None] * (0.3 + c) * (1.15 - 0.6 * c)
        elif style == 'polish': # (a bright blade: a broad sheen down it, barely worn)
            c *= (1.06 + 0.035 * br + 0.02 * md + 0.012 * al + 0.09 * sw)[..., None]; c += (np.clip(lit, 0, 1) ** 1.3 * 0.4)[..., None] * (0.6 + 0.4 * c); c *= (1 - np.clip(-lit, 0, 1) * 0.3)[..., None]
            c += np.clip(br, 0, 2)[..., None] * np.array([-0.01, 0.0, 0.02]); c += (np.clip(edge * 0.25, 0, 1))[..., None] * (0.3 + c) * (1.15 - 0.6 * c)
        elif style == 'wood':
            g = np.clip(al * 0.5 + 0.5 * np.sin(self.V * 9 + br * 3 + al), -1.6, 1.6); c *= (1 + 0.17 * g + 0.06 * md)[..., None]; c *= (1 + 0.45 * np.clip(lit, 0, 1) - 0.5 * np.clip(-lit, 0, 1))[..., None]; c += (edge * 0.1)[..., None]
        elif style == 'hide':
            c *= (1 + 0.12 * md + 0.06 * f + 0.08 * br)[..., None]; c *= (1 + 0.5 * np.clip(lit, 0, 1) - 0.5 * np.clip(-lit, 0, 1))[..., None]; c += (edge * 0.09)[..., None]
        elif style in ('bone', 'flesh'):
            pit = np.clip(md - 0.9, 0, 1); c *= (1 + 0.07 * br + 0.13 * sw + (0.07 if style == 'bone' else 0.02) * al - (0.3 if style == 'bone' else 0.08) * pit)[..., None]; warm = np.clip(-br, 0, 2)[..., None] * np.array([0.0, -0.03, -0.05]); c += warm
            c *= (1 + 0.38 * np.clip(lit, 0, 1) - 0.55 * np.clip(-lit, 0, 1))[..., None]; c += (edge * (0.12 if style == 'bone' else 0.18))[..., None]
        elif style == 'stone':
            crack = np.exp(-(md + 0.4 * br) ** 2 * 60); c *= (1 + 0.13 * br + 0.1 * md + 0.05 * f - 0.09 * crack)[..., None]; c *= (1 + 0.4 * np.clip(lit, 0, 1) - 0.5 * np.clip(-lit, 0, 1))[..., None]; c += (edge * 0.17)[..., None]
        elif style in ('crystal', 'gem'):
            q = self.facets; c *= (1 + 0.42 * q * (1 if style == 'crystal' else 0.3))[..., None]; c *= (1 + 0.75 * np.clip(lit, 0, 1) - 0.55 * np.clip(-lit, 0, 1))[..., None]; c += (edge * 0.3)[..., None] + (np.clip(lit - 0.55, 0, 1) * 1.1)[..., None]
        elif style == 'glow':
            d = np.clip(1 - edge, 0, 1); c = c * (0.86 + 0.1 * br + 0.05 * md)[..., None]; c = c + (d ** 1.5 * 0.4 * (1 + 0.3 * br))[..., None]
        return np.clip(c, 0.015, 1.0)
    def pattern(self, pat, c, m, d, P):
        """Marks over a part: ('scales', size), ('ribs', spacing), ('feathers', size), ('cracks', stuff), ('veins', stuff), ('grid', size), ('flames', stuff), ('wave', stuff)."""
        for one in (pat if isinstance(pat, list) else [pat]):
            kind, arg = one[0], one[1] if len(one) > 1 else 1.5; U, V = self.U, self.V
            if kind in ('scales', 'feathers'):
                s = arg; a = one[2] if len(one) > 2 else 0; x, y = (U * math.cos(a) + V * math.sin(a)) / s, (V * math.cos(a) - U * math.sin(a)) / s * (1 if kind == 'scales' else 1.8)
                row = np.floor(y); fx = (x + 0.5 * (row % 2)) % 1; best = np.zeros_like(x) + 9
                fy = y % 1; lx = (fx - 0.5); arcd = np.abs(np.hypot(lx, fy - 0.0) - 0.55) if kind == 'scales' else np.abs(np.hypot(lx * 1.2, fy - 0.1) - 0.62); line = np.exp(-(arcd / 0.09) ** 2); hi = np.clip(1 - np.hypot(lx, fy - 0.15) * 1.7, 0, 1)
                c *= (1 - 0.5 * line + 0.28 * hi)[..., None]
            elif kind == 'ribs':
                a = one[2] if len(one) > 2 else 0; x = (U * math.cos(a) + V * math.sin(a)) / arg; f = x % 1; c *= (1.08 - 0.36 * np.exp(-((f - 0.0) / 0.2) ** 2) - 0.34 * np.exp(-((f - 1.0) / 0.16) ** 2) + 0.2 * np.exp(-((f - 0.35) / 0.18) ** 2))[..., None]
            elif kind == 'grid':
                fx, fy = (U / arg) % 1, (V / arg) % 1; e = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)); c *= (1 - 0.5 * np.exp(-(e / 0.08) ** 2))[..., None]
            elif kind in ('cracks', 'veins', 'flames', 'wave'):
                col, st = stuff(arg); amt = one[2] if len(one) > 2 else 1.0
                q = np.exp(-((self.mid + self.broad * 0.8) * (3.2 if kind == 'cracks' else 2.0)) ** 2) if kind in ('cracks', 'veins') else np.clip(0.9 * np.sin(U * 0.55 + 2.2 * np.sin(V * 0.35 + U * 0.12) + self.broad) + 0.35 * self.mid, 0, 1) if kind == 'flames' else np.clip(np.sin((U + 2.2 * np.sin(V * 0.7)) * 1.1) - 0.35, 0, 1)
                q = np.clip(q * amt, 0, 1) * np.clip(d * 1.2, 0, 1); c[:] = c * (1 - q[..., None]) + np.clip(col * (1.1 + 0.15 * self.broad[..., None]), 0, 1) * q[..., None]
                if st == 'glow': self.gl = np.maximum(self.gl, q)
        return c
    def lay(self, m, c, glow, H, shadow=0.55, reach=0.6):
        """Put a part down: its shadow and a dark line on what's under it, then itself."""
        s = nd.gaussian_filter(m, self.k * reach * 0.6); ln = np.clip(nd.gaussian_filter(m, 1.6) * 2.1, 0, 1); under = np.clip(1 - m, 0, 1) * self.a
        self.rgb *= (1 - under * np.clip(s * shadow + ln * 0.42, 0, 0.85))[..., None]; self.glow *= 1 - np.clip(m, 0, 1)
        self.rgb = self.rgb * (1 - m[..., None]) + c * m[..., None]; self.glow = np.maximum(self.glow, glow * m); self.a = np.maximum(self.a, m); self.H = np.where(m > 0.5, np.maximum(H, 0), self.H)

    def under(self, m, core=True):
        """How high what's under a shape stands: (by its middle, at its rim)."""
        q = m > 0.5
        if not q.any(): return 0.0, 0.0
        return float(np.percentile(self.H[q], 92)), float(np.percentile(self.H[q], 30))
    def grad(self, p, m, base):
        if 'to' not in p: return base
        c2, _ = stuff(p['to']); way = p.get('way', 'u'); q = m > 0.5; A = self.V if 'v' in way else self.U
        if way == 'out': d = nd.distance_transform_edt(m > 0.5); t = 1 - np.clip(d / (d.max() * p.get('fade', 0.7) + 1e-6), 0, 1)
        else: lo, hi = A[q].min(), A[q].max(); t = (A - lo) / (hi - lo + 1e-6); t = 1 - t if way[0] == '-' else t; a, b = p.get('span', (0.1, 0.9)); t = np.clip((t - a) / (b - a), 0, 1)
        t = np.clip(t + 0.05 * self.broad, 0, 1); t = t * t * (3 - 2 * t); return base * (1 - t[..., None]) + c2 * t[..., None]

    def plate(self, p):
        m = self.mask(p['o']); base, st = stuff(p['m']); d = nd.distance_transform_edt(m > 0.5) / self.k; b = p['b']; hi, lo = self.under(m); self.gl = np.zeros_like(m)
        if (self.fist or p.get('thin')) and hi > p['t'] and (self.H[m > 0.5] > p['t']).mean() < 0.6: hi = lo = 0.0 # (a blade that only comes out of the hand's part isn't as deep as the hand)
        if p.get('dome'): r = max(d.max(), 1e-3); f = np.sqrt(np.clip(1 - (1 - np.clip(d / r, 0, 1)) ** 2, 0, 1))
        else: f = np.clip(d / max(b, 1e-3), 0, 1)
        t = max(p['t'], hi + p.get('lift', 0.35)); p['top'], p['low'] = t, lo; h = f * (t if p.get('dome') else b * 0.9); sm = 1.1 if not p.get('dome') else 2.2
        g = nd.gaussian_filter(h, sm) * self.k; ny, nx = np.gradient(g); n = np.sqrt(nx ** 2 + ny ** 2 + 0.55); nx, ny = nx / n, ny / n; nx, ny = nx * m, ny * m
        edge = np.exp(-(d / (0.16 + 0.05 * self.mid * 0.5)) ** 2) + (0 if p.get('dome') else 0.55 * np.exp(-((d - b) / 0.14) ** 2)); edge = np.clip(edge, 0, 1)
        base = self.grad(p, m, base); c = self.paint(m, base, st, nx, ny, np.clip(d / (d.max() + 1e-6), 0, 1) * -1 + 1 if st == 'glow' else edge)
        if st != 'glow': c = c * (1.14 - p.get('deep', 0.24) * np.clip(d / (0.55 * d.max() + 1e-6), 0, 1) ** 0.8 * (0.35 if p.get('dome') else 1))[..., None]
        gl = np.ones_like(m) if st == 'glow' else np.zeros_like(m)
        if p.get('pat'): c = self.pattern(p['pat'], c, m, np.clip(d / max(b, 0.5), 0, 1) if not p.get('patall') else m, p); gl = np.maximum(gl, self.gl)
        if p.get('e'):
            e, w = p['e'] if isinstance(p['e'], tuple) else (p['e'], b); ec, es = stuff(e); em = np.clip((w - d) * self.k + 0.5, 0, 1)
            if p.get('cut'): em = em * np.clip((eval_cut(p['cut'], self.U, self.V)) * self.k, 0, 1)
            c2 = self.paint(m, ec, es, nx, ny, edge); ln = np.exp(-((d - w) / 0.13) ** 2) * 0.45; c = c * (1 - em[..., None]) + c2 * em[..., None]; c *= (1 - ln)[..., None]; gl = np.where(em > 0.5, 1.0 if es == 'glow' else 0.0, gl)
        c = np.clip(c, 0, 1); self.lay(m, c, gl, f * t if p.get('dome') else np.where(d < b, lo + (t - lo) * f, t))
    def tube(self, p):
        L, R = p['L'], p['R']; m = self.mask(ribbon(L, R)); base, st = stuff(p['m']); hi, lo = self.under(m)
        Q = np.array(self.px(L)); q = m > 0.02; ys, xs = np.nonzero(q); best = np.full(len(xs), 1e9); S = np.zeros(len(xs)); X = np.zeros(len(xs)); RR = np.ones(len(xs)); T0 = np.zeros((len(xs), 2)); s = p['s']
        for i in range(len(Q) - 1):
            a, b = Q[i], Q[i + 1]; ab = b - a; l = ab @ ab
            if l < 1e-9: continue
            w = np.stack([xs - a[0], ys - a[1]], 1); t = np.clip(w @ ab / l, 0, 1); off = w - t[:, None] * ab; dd = np.hypot(off[:, 0], off[:, 1]); k = dd < best; best[k] = dd[k]; un = ab / math.sqrt(l); X[k] = (off[k] @ np.array([-un[1], un[0]])); S[k] = s[i] + (s[i + 1] - s[i]) * t[k]; RR[k] = (R[i] + (R[i + 1] - R[i]) * t[k]) * self.k; T0[k] = un
        x = np.clip(X / np.maximum(RR, 0.6), -0.98, 0.98); nx, ny = np.zeros_like(m), np.zeros_like(m); nx[ys, xs] = T0[:, 1] * -1 * -x * 1.0; nx[ys, xs] = -T0[:, 1] * x; ny[ys, xs] = T0[:, 0] * x
        SS = np.zeros_like(m); SS[ys, xs] = S; long = sum(math.dist(L[i], L[i + 1]) for i in range(len(L) - 1)); XX = np.zeros_like(m); XX[ys, xs] = x; self.gl = np.zeros_like(m)
        # (its slope: away from its middle, so lit on the upper left side)
        if 'to' in p: c2, _ = stuff(p['to']); a, b = p.get('span', (0.1, 0.9)); t = np.clip((SS - a) / (b - a) + 0.05 * self.broad, 0, 1)[..., None]; base = base * (1 - t) + c2 * t
        edge = np.clip((np.abs(XX) - 0.8) * 2, 0, 1) * 0.3; c = self.paint(m, base, st, -nx * -1, -ny * -1, edge if st != 'glow' else np.abs(XX)); gl = np.ones_like(m) if st == 'glow' else np.zeros_like(m)
        if p.get('wrap'):
            w, n = p['wrap'][:2]; wc, ws = stuff(w); a, b = p['wrap'][2] if len(p['wrap']) > 2 else (0, 1); on = (SS >= a) & (SS <= b); f = ((SS - a) / (b - a) * n + XX * 0.16) % 1; cw = self.paint(m, wc, ws, -nx * -1, -ny * -1, edge); cw *= (0.5 + 0.75 * np.sin(math.pi * np.clip(f, 0, 1)) ** 0.7)[..., None]; c = np.where(on[..., None], cw, c)
        if p.get('pat'): c = self.pattern(p['pat'], c, m, np.ones_like(m), p); gl = np.maximum(gl, self.gl)
        if p.get('ribs'): f = (SS * p['ribs']) % 1; c *= (1.12 - 0.5 * np.exp(-(f / 0.16) ** 2) - 0.4 * np.exp(-((f - 1) / 0.12) ** 2) + 0.14 * np.exp(-((f - 0.4) / 0.2) ** 2))[..., None]
        t = max(max(R), hi + 0.2) if p.get('over') else max(R); p['top'] = t; self.lay(m, np.clip(c, 0, 1), gl, t * np.sqrt(np.clip(1 - XX ** 2, 0, 1)))
        for at, rm, wide in p.get('rings', []): # (collars, painted here and modelled as their own short tubes)
            pass
    def line(self, p):
        m = self.stroke(p['L'], p['w']) * self.a; base, st = stuff(p['m']); d = nd.distance_transform_edt(m > 0.5) / self.k; self.gl = np.zeros_like(m)
        if st == 'glow':
            halo = np.clip(nd.gaussian_filter(m, self.k * 0.55) * 1.3, 0, 1) * self.a * 0.6 * p.get('halo', 1); self.rgb = np.clip(self.rgb * (1 - halo[..., None] * 0.5) + base * halo[..., None] * 0.6, 0, 1); self.glow = np.maximum(self.glow, halo * 0.55)
            c = self.paint(m, base, st, m * 0, m * 0, 1 - np.clip(d / (max(p['w']) * 0.5 + 1e-6), 0, 1)); g = m
        else:
            dy, dx = np.gradient(nd.gaussian_filter(m, 1.0)); n = 3.0 * (1 if not p.get('cut') else -1); c = self.paint(m, base, st, np.clip(dx * n, -1, 1), np.clip(dy * n, -1, 1), np.zeros_like(m)); g = m * 0
            ln = np.clip(nd.gaussian_filter(m, 1.8) * 1.8, 0, 1) * (1 - m) * self.a; self.rgb *= (1 - 0.42 * ln)[..., None]
        self.rgb = self.rgb * (1 - m[..., None]) + c * m[..., None]; self.glow = self.glow * (1 - m) + g * m
    def patch(self, p):
        if p.get('soft'): # (a wash: a light or a stain that melts into what it's on, no line round it)
            m = np.clip(nd.gaussian_filter(self.mask(p['o']), p['soft'] * self.k) * p.get('amt', 0.8), 0, 1) * self.a; c, st = stuff(p['m']); c = np.clip(c * (1 + 0.09 * self.broad + 0.06 * self.mid + 0.03 * self.along)[..., None], 0, 1)
            self.rgb = self.rgb * (1 - m[..., None]) + c * m[..., None]; self.glow = np.maximum(self.glow, 0.7 * m) if st == 'glow' else self.glow * (1 - m); return
        m = self.mask(p['o']) * self.a; base, st = stuff(p['m']); d = nd.distance_transform_edt(m > 0.5) / self.k; self.gl = np.zeros_like(m); base = self.grad(p, m, base)
        if p.get('stud'): h = nd.gaussian_filter(np.sqrt(np.clip(d, 0, None)), 0.8) * self.k * 0.8; dy, dx = np.gradient(h); n = np.sqrt(dx ** 2 + dy ** 2 + 0.3); nx, ny = dx / n * m, dy / n * m
        else: dy, dx = np.gradient(nd.gaussian_filter(m, 1.2)); nx, ny = -np.clip(dx * 2, -1, 1), -np.clip(dy * 2, -1, 1)
        c = self.paint(m, base, st, nx, ny, 1 - np.clip(d / (d.max() + 1e-6), 0, 1) if st == 'glow' else np.zeros_like(m))
        if p.get('pat'): c = self.pattern(p['pat'], c, m, m, p)
        ln = np.clip(nd.gaussian_filter(m, 1.8) * 1.9, 0, 1) * (1 - m) * self.a
        self.rgb *= (1 - 0.45 * ln)[..., None]; self.rgb = self.rgb * (1 - m[..., None]) + np.clip(c, 0, 1) * m[..., None]; self.glow = self.glow * (1 - m) + np.maximum(self.gl, 1.0 if st == 'glow' else 0.0) * m
def eval_cut(f, U, V): return f(U, V)
def ribbon(L, R):
    P = np.array(L, float); n = len(P); D = np.array([P[min(i + 1, n - 1)] - P[max(i - 1, 0)] for i in range(n)]); D /= np.maximum(np.hypot(D[:, 0], D[:, 1]), 1e-9)[:, None]; N = np.stack([-D[:, 1], D[:, 0]], 1); R = np.array(R)[:, None]
    return [tuple(q) for q in P + N * R] + [tuple(q) for q in (P - N * R)[::-1]]

# ── Modelling ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def shrink(o, by):
    """An outline drawn in by `by`, corner for corner."""
    P = np.array(o); n = len(P); poly = Polygon(P)
    if not poly.is_valid: poly = poly.buffer(0)
    for k in (1, 0.7, 0.45, 0.25, 0.12):
        Q = []
        for i in range(n):
            a, b, q = P[i - 1], P[(i + 1) % n], P[i]; e1, e2 = q - a, b - q; n1 = np.array([-e1[1], e1[0]]) / (np.hypot(*e1) + 1e-9); n2 = np.array([-e2[1], e2[0]]) / (np.hypot(*e2) + 1e-9); h = n1 + n2; l = np.hypot(*h); h = h / l if l > 0.05 else n1; Q.append(q + h * min(by * k / max(0.4, h @ n1), by * k * 2))
        R = Polygon(Q)
        if R.is_valid and R.area > 0 and poly.buffer(1e-3).contains(R): return Q, k
    c = np.array(poly.representative_point().coords[0]); return [c + (q - c) * 0.6 for q in P], 0.1
def area(o): return sum(o[i - 1][0] * o[i][1] - o[i][0] * o[i - 1][1] for i in range(len(o))) / 2
def tidy(o, tol):
    """Points a curve doesn't need, dropped."""
    p = Polygon(o); p = p if p.is_valid else p.buffer(0); p = max(p.geoms, key=lambda g: g.area) if p.geom_type != 'Polygon' else p
    q = list(p.simplify(tol).exterior.coords)[:-1]; return [tuple(c) for c in (q if area(q) > 0 else q[::-1])]
def solid(a):
    """Its parts as triangles: (u, v, height) corners and faces, front and back."""
    V, F = [], [] # (each corner: where it is, u, v and height, then its place on the drawing)
    def put(vs, fs): b = len(V); V.extend(vs); F.extend([tuple(b + i for i in f) for f in fs])
    def add(vs, fs):
        if not wing: return put([(*q[:3], q[0], q[1]) for q in vs], fs)
        h, off = wing; put([(q[0], h + q[2], q[1] - off, q[0], q[1]) for q in vs], [f[::-1] for f in fs]); put([(q[0], h + q[2], off - q[1], q[0], q[1]) for q in vs], fs)
    for p in a.parts:
        wing = p.get('wing')
        if p['kind'] == 'plate':
            o = tidy(p['o'], 0.09); n = len(o); t = p['top']; lo = p['low'] * 0.8 if p['low'] > 0.3 else 0
            if n < 3: continue
            thick = a.lay == 'fist' and t * (SPANS[a.name][1] - SPANS[a.name][0]) / 100 > 0.09 # (what the hand is in: closed at the sides, and rounded off)
            if thick: lo = 0
            b = min(max(p['b'], t * 0.75) if thick and p.get('dome') else p['b'], 40); rim = p.get('rim', 0.12 if not p.get('dome') else 0.0) * t
            if p.get('dome'):
                A, k1 = shrink(o, b * 0.35); B, k2 = shrink(o, b * 0.72) if n > 6 else (None, 0); rings = [(o, max(lo, rim, t * 0.3 if thick else 0)), (A, lo + (t - lo) * 0.74)] + ([(B, lo + (t - lo) * 0.97)] if B is not None else [])
            else: A, _ = shrink(o, b); rings = [(o, max(rim, lo)), (A, t)]
            for s in (1, -1):
                vs = [(q[0], q[1], s * z) for r, z in rings for q in r]; fs = []
                for r in range(len(rings) - 1):
                    for i in range(n): j = (i + 1) % n; f = (r * n + i, r * n + j, (r + 1) * n + j, (r + 1) * n + i); fs += [(f[0], f[1], f[2]), (f[0], f[2], f[3])]
                R = np.array(rings[-1][0], float); tri = earcut.triangulate_float64(R, np.array([n], np.uint32)).reshape(-1, 3); base = (len(rings) - 1) * n
                for x in tri:
                    ar = (R[x[1]][0] - R[x[0]][0]) * (R[x[2]][1] - R[x[0]][1]) - (R[x[2]][0] - R[x[0]][0]) * (R[x[1]][1] - R[x[0]][1]); x = x if ar > 0 else x[::-1]; fs.append(tuple(base + int(i) for i in x))
                add(vs, fs if s > 0 else [f[::-1] for f in fs])
            z = rings[0][1]
            if lo == 0 and z > 0: add([(*q, z) for q in o] + [(*q, -z) for q in o], [f for i in range(n) for j in [(i + 1) % n] for f in ((i, i + n, j + n), (i, j + n, j))])
        elif p['kind'] == 'tube':
            L, R, sd = [np.array(q, float) for q in p['L']], list(p['R']), p['sides']; keep = [0]
            for s0 in a.shaft or (): # (a ring where the shaft's squeezed painting starts and ends, or what's painted there slides along)
                for i in range(len(L) - 1):
                    x0, x1 = L[i][0], L[i + 1][0]
                    if min(x0, x1) + 0.6 < s0 < max(x0, x1) - 0.6: f = (s0 - x0) / (x1 - x0); L.insert(i + 1, L[i] + (L[i + 1] - L[i]) * f); R.insert(i + 1, R[i] + (R[i + 1] - R[i]) * f); break
            for i in range(1, len(L) - 1): # (bends and swellings kept, straight runs not)
                j = keep[-1]; d1, d2 = L[i] - L[j], L[i + 1] - L[i]; an = abs(math.atan2(d1[0] * d2[1] - d1[1] * d2[0], d1 @ d2)); 
                if an > 0.12 or abs(R[i] - R[j]) > 0.12 * max(R): keep.append(i)
            if a.shaft: keep = sorted(set(keep) | {i for i in range(len(L)) if any(abs(L[i][0] - s) < 0.6 for s in a.shaft)})
            keep.append(len(L) - 1); vs, fs = [], []; m = len(keep)
            for q, i in enumerate(keep):
                d = L[keep[min(q + 1, m - 1)]] - L[keep[max(q - 1, 0)]]; d /= np.hypot(*d) + 1e-9; nn = np.array([-d[1], d[0]]); r = max(R[i], 0.02); z = r * p.get('flat', 1.0)
                for k in range(sd): x = 2 * math.pi * (k + 0.5) / sd; w = L[i] + nn * math.cos(x) * r / math.cos(math.pi / sd); vs.append((w[0], w[1], math.sin(x) * z / math.cos(math.pi / sd) * (p['top'] / max(R) if p.get('over') else 1)))
            for q in range(m - 1):
                for k in range(sd): j = (k + 1) % sd; x, y, z, w = q * sd + k, q * sd + j, (q + 1) * sd + j, (q + 1) * sd + k; fs += [(x, y, z), (x, z, w)]
            for e, rev in ((0, False), ((m - 1) * sd, True)):
                c = [(e, e + k + 1, e + k) if not rev else (e, e + k, e + k + 1) for k in range(1, sd - 1)]; fs += c
            add(vs, fs)
    return np.array(V), np.array(F, int)

def shell(a):
    """A shield: its face as any plate, its back one flat board, the whole bowed out by `dome`. As solid(), and which corners are the back's: 1 board, 2 strap."""
    from shapely.ops import unary_union
    V, F, K = [], [], []; B = a.deep
    def put(vs, fs, k=0): b = len(V); V.extend(vs); K.extend([k] * len(vs)); F.extend([tuple(b + i for i in f) for f in fs])
    whole = []; tubes = []
    for p in a.parts:
        if p['kind'] == 'tube': tubes.append({**p, 'up': p.get('up', 0)}); continue
        if p['kind'] != 'plate': continue
        o = tidy(p['o'], 0.12); n = len(o); t = p['top']; lo = p['low'] * 0.8 if p['low'] > 0.3 else 0
        if n < 3: continue
        b = min(p['b'], 40); rim = p.get('rim', 0.12 if not p.get('dome') else 0.0) * t
        if p.get('dome'):
            A, _ = shrink(o, b * 0.35); C, _ = shrink(o, b * 0.72) if n > 6 else (None, 0); rings = [(o, max(lo, rim)), (A, lo + (t - lo) * 0.74)] + ([(C, lo + (t - lo) * 0.97)] if C is not None else [])
        else: A, _ = shrink(o, b); rings = [(o, max(rim, lo)), (A, t)]
        vs = [(q[0], q[1], z, q[0], q[1]) for r, z in rings for q in r]; fs = []
        for r in range(len(rings) - 1):
            for i in range(n): j = (i + 1) % n; f = (r * n + i, r * n + j, (r + 1) * n + j, (r + 1) * n + i); fs += [(f[0], f[1], f[2]), (f[0], f[2], f[3])]
        R = np.array(rings[-1][0], float); tri = earcut.triangulate_float64(R, np.array([n], np.uint32)).reshape(-1, 3); base = (len(rings) - 1) * n
        for x in tri: ar = (R[x[1]][0] - R[x[0]][0]) * (R[x[2]][1] - R[x[0]][1]) - (R[x[2]][0] - R[x[0]][0]) * (R[x[1]][1] - R[x[0]][1]); x = x if ar > 0 else x[::-1]; fs.append(tuple(base + int(i) for i in x))
        put(vs, fs); q = Polygon(o); q = q if q.is_valid else q.buffer(0)
        if not whole or not unary_union(whole).buffer(0.2).contains(q):
            z = rings[0][1]; whole.append(q); put([(*q2, z, *q2) for q2 in o] + [(*q2, -B, *q2) for q2 in o], [f for i in range(n) for j in [(i + 1) % n] for f in ((i, i + n, j + n), (i, j + n, j))])
    g = unary_union(whole).simplify(0.15)
    for h in (g.geoms if g.geom_type != 'Polygon' else [g]):
        rs = [list(r.coords)[:-1] for r in (h.exterior, *h.interiors)]; R = np.array([q for r in rs for q in r], float); tri = earcut.triangulate_float64(R, np.cumsum([len(r) for r in rs]).astype(np.uint32)).reshape(-1, 3); fs = []
        for x in tri: ar = (R[x[1]][0] - R[x[0]][0]) * (R[x[2]][1] - R[x[0]][1]) - (R[x[2]][0] - R[x[0]][0]) * (R[x[1]][1] - R[x[0]][1]); fs.append(tuple(int(i) for i in (x[::-1] if ar > 0 else x)))
        put([(*q, -B, *q) for q in R], fs, 1)
    lo, hi = SPANS[a.name]; m = -lo / (hi - lo) * 100; x = [(u, v, z) for z in (-B - 3.4, -B + 0.5) for u, v in ((m - 3, -11), (m + 3, -11), (m + 3, 11), (m - 3, 11))]
    if g.buffer(1).contains(Polygon([q[:2] for q in x[:4]])): put([(*q, q[0], q[1]) for q in x], [(2, 1, 0), (3, 2, 0), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)], 2)
    for p in tubes: s = Arm(a.name); s.lay = None; s.parts = [p]; v, f = solid(s); v[:, 2] += p['up'] * a.at[2]; put([tuple(q) for q in v], [tuple(q) for q in f])
    V, F, K = np.array(V, float), np.array(F, int), np.array(K, int)
    if not a.dome: return V, F, K
    while True: # (long sides halved, so the face can bow)
        L = lambda i, j: np.hypot(*(V[i, :2] - V[j, :2])) > 13; new, V2, K2, mid = [], list(map(tuple, V)), list(K), {}
        def half(i, j):
            k = (min(i, j), max(i, j))
            if k not in mid: mid[k] = len(V2); V2.append(tuple((V[i] + V[j]) / 2)); K2.append(K[i])
            return mid[k]
        for f in F:
            i, j, k = map(int, f); e = [L(i, j), L(j, k), L(k, i)]; c = sum(e)
            if c == 0: new.append((i, j, k))
            elif c == 3: x, y, z = half(i, j), half(j, k), half(k, i); new += [(i, x, z), (x, j, y), (z, y, k), (x, y, z)]
            else:
                while not (e[0] and not (c == 2 and not e[1])): i, j, k = j, k, i; e = e[1:] + e[:1]
                x = half(i, j)
                if c == 1: new += [(i, x, k), (x, j, k)]
                else: y = half(j, k); new += [(x, j, y), (i, x, y), (i, y, k)]
        if len(new) == len(F): break
        V, F, K = np.array(V2, float), np.array(new, int), np.array(K2, int)
    D = a.dome * a.at[2]; w = max(30, min(50, np.abs(V[:, 1]).max())); V[:, 2] += D * (0.5 - ((V[:, 0] - 50) / 50) ** 2 * 0.6 - (V[:, 1] / w) ** 2 * 0.6); return V, F, K

def board(a, W, H):
    """What a shield's back is painted as: boards along it (or plain metal), and at the foot of the strip its strap's leather."""
    c, st = stuff(a.back); y, x = np.mgrid[0:H, 0:W].astype(float); h = H - 20; g = 0.62 + 0.10 * noise((H, W), 2, 24 if st == 'wood' else 8, 5)
    if st == 'wood': q = (y / h * 6) % 1; g *= 1 - 0.45 * np.exp(-(np.minimum(q, 1 - q) * h / 6 / 1.1) ** 2) + 0.05 * np.sin(np.floor(y / h * 6) * 2.3)
    im = c[None, None] * g[..., None]; l, _ = stuff('leather'); im[h:] = l * (0.8 + 0.12 * noise((H, W), 3, 3, 8)[h:, :, None]); return np.clip(im, 0, 1)

def build(a, out, final=None):
    c = Canvas(a)
    for p in a.parts: getattr(c, {'plate': 'plate', 'tube': 'tube', 'line': 'line', 'patch': 'patch'}[p['kind']])(p)
    K = None
    if a.lay == 'shield': V, F, K = shell(a)
    else: V, F = solid(a)
    lo, hi = SPANS[a.name]; span = hi - lo; u0, u1 = V[:, 0].min(), V[:, 0].max(); s = span / (u1 - u0); g = a.grip if a.grip is not None else u0 - lo / s
    # colours spread a little past the outline, so no dark seam shows at the rim
    solidm = c.a > 0.6; idx = nd.distance_transform_edt(~solidm, return_distances=False, return_indices=True); rgb = c.rgb[idx[0], idx[1]]; gl = c.glow[idx[0], idx[1]]
    grey = rgb.mean(2, keepdims=True); rgb = np.clip(grey + (rgb - grey) * 0.97, 0, 1); q = np.clip(gl, 0, 1)[..., None]; rgb = rgb * q + (rgb * (0.55 + 0.56 * np.clip(rgb.max(2, keepdims=True), 0, 1))) * (1 - q); c.rgb = c.rgb * 0 + rgb
    # the texture, a long plain shaft squeezed so the head has the room
    W = a.res; ks = 0.3; sh = a.shaft; k = lambda u: u
    if sh: tot = (c.u1 - c.u0) - (1 - ks) * (sh[1] - sh[0]); k = lambda u: np.interp(u, [c.u0, sh[0], sh[1], c.u1], [0, sh[0] - c.u0, sh[0] - c.u0 + ks * (sh[1] - sh[0]), tot])
    else: tot = c.u1 - c.u0; k = lambda u: np.asarray(u) - c.u0
    H = min(512, max(32, int(round(W * (c.v1 - c.v0) / tot / 8)) * 8)); grid = np.linspace(c.u0, c.u1, 4000); xs = np.interp((np.arange(W * 2) + 0.5) / (W * 2) * tot, k(grid), grid); ix = np.clip(((xs - c.u0) * c.k), 0, c.w - 1).astype(int)
    im = np.dstack([rgb, 1 - 0.75 * gl])[:, ix]; im = Image.fromarray((np.clip(im, 0, 1) * 255).astype('u1'), 'RGBA').resize((W, H), Image.LANCZOS)
    im = Image.merge('RGBA', [*im.convert('RGB').filter(ImageFilter.UnsharpMask(1.0, 70, 1)).split(), im.getchannel('A')])
    if K is not None: # (its back's strip, under the face)
        S = 96; b = Image.fromarray((np.dstack([board(a, W, S), np.ones((S, W))]) * 255).astype('u1'), 'RGBA'); both_ = Image.new('RGBA', (W, H + S)); both_.paste(im, (0, 0)); both_.paste(b, (0, H)); im = both_
    # glTF's frame: up +Y along it, +X its edge, its face toward +Z
    pos = np.stack([V[:, 1] * s, (V[:, 0] - g) * s, V[:, 2] * s], 1).astype('f4'); uv = np.stack([k(V[:, 3]) / tot, (V[:, 4] - c.v0) / (c.v1 - c.v0)], 1).astype('f4')
    if K is not None: y = uv[:, 1].copy(); uv[:, 1] = np.where(K == 1, (H + 2 + y * (S - 26)) / (H + S), np.where(K == 2, (H + S - 16 + y * 12) / (H + S), y * H / (H + S)))
    if a.side: pos = np.stack([V[:, 2] * s, -V[:, 1] * s, (V[:, 0] - g) * s], 1).astype('f4')
    if a.lay == 'fist': pos[:, 2] *= 1.14
    if a.lay == 'bow': pos = np.stack([(V[:, 0] - g) * s, V[:, 2] * s, V[:, 1] * s], 1).astype('f4') # (its limbs across, bent up the page to the string)
    if a.lay == 'crossbow': pos = np.stack([-V[:, 1] * s, V[:, 2] * s, (V[:, 0] - g) * s], 1).astype('f4') # (seen from above)
    if not a.side and a.lay not in ('crossbow',): F = F[:, ::-1] # (those frames are mirrored: turned outside out again)
    n = np.zeros_like(pos); T3 = pos[F]; fn = np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0]); ln = np.linalg.norm(fn, axis=1); F2 = F[ln > 1e-10]; fn = fn[ln > 1e-10]; un = fn / np.linalg.norm(fn, axis=1)[:, None]
    # corners shared where faces meet gently, split at a crease
    from collections import defaultdict
    at = defaultdict(list); key = [tuple(np.round(q, 5)) for q in pos]
    for i, f in enumerate(F2):
        for j in f: at[key[j]].append(i)
    vp, vn, vt, fi, seen = [], [], [], [], {}
    for i, f in enumerate(F2):
        ix3 = []
        for j in f:
            near = [q for q in at[key[j]] if un[q] @ un[i] > 0.76]; nn = fn[near].sum(0); nn = nn / (np.linalg.norm(nn) + 1e-12); kk = (int(j), *np.round(nn, 2))
            if kk not in seen: seen[kk] = len(vp); vp.append(pos[j]); vn.append(nn); vt.append(uv[j])
            ix3.append(seen[kk])
        fi.append(ix3)
    glb(f'{out}/gw_{a.name}.glb', a.name, np.array(vp, 'f4'), np.array(vn, 'f4'), np.array(vt, 'f4'), np.array(fi, 'u4'), im)
    prev = np.dstack([c.rgb, c.a]); Image.fromarray((np.clip(prev, 0, 1) * 255).astype('u1'), 'RGBA').save(f'{out}/{a.name}.png'); return len(fi), im.size

def glb(path, name, P, N, T, F, im):
    b = io.BytesIO(); im.save(b, 'PNG'); png = b.getvalue(); parts = [P.tobytes(), N.tobytes(), T.tobytes(), F.astype('u4').tobytes(), png]; views, off, blob = [], 0, b''
    for i, q in enumerate(parts): views.append({'buffer': 0, 'byteOffset': off, 'byteLength': len(q), **({'target': 34963 if i == 3 else 34962} if i < 4 else {})}); q += b'\0' * (-len(q) % 4); blob += q; off += len(q)
    j = {'asset': {'version': '2.0', 'generator': 'questfall forge'}, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'name': 'gw_' + name}],
         'meshes': [{'name': 'gw_' + name, 'primitives': [{'attributes': {'POSITION': 0, 'NORMAL': 1, 'TEXCOORD_0': 2}, 'indices': 3, 'material': 0}]}],
         'materials': [{'name': 'gw_painted', 'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicFactor': 0, 'roughnessFactor': 0.75}}], 'textures': [{'source': 0, 'sampler': 0}], 'samplers': [{'magFilter': 9729, 'minFilter': 9987, 'wrapS': 33071, 'wrapT': 33071}], 'images': [{'bufferView': 4, 'mimeType': 'image/png'}],
         'accessors': [{'bufferView': 0, 'componentType': 5126, 'count': len(P), 'type': 'VEC3', 'min': P.min(0).tolist(), 'max': P.max(0).tolist()}, {'bufferView': 1, 'componentType': 5126, 'count': len(N), 'type': 'VEC3'}, {'bufferView': 2, 'componentType': 5126, 'count': len(T), 'type': 'VEC2'}, {'bufferView': 3, 'componentType': 5125, 'count': F.size, 'type': 'SCALAR'}], 'bufferViews': views, 'buffers': [{'byteLength': len(blob)}]}
    js = json.dumps(j).encode(); js += b' ' * (-len(js) % 4); open(path, 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(js) + len(blob), len(js), 0x4e4f534a) + js + struct.pack('<II', len(blob), 0x004e4942) + blob)

def _one(q):
    import hashlib; key = hashlib.md5((repr(ARMS[q[0]].parts) + repr([ARMS[q[0]].grip, ARMS[q[0]].shaft, SPANS[q[0]]]) + open(os.path.join(HERE, 'forge.py')).read().split('# ── Painting')[1]).encode()).hexdigest(); mark = f'{q[1]}/{q[0]}.md5' # (made again only if it has changed)
    if os.path.exists(mark) and open(mark).read() == key: return f'{q[0]} as it was'
    try: t, s = build(ARMS[q[0]], q[1]); open(mark, 'w').write(key); return f'{q[0]} {t} tris {s[0]}x{s[1]}'
    except Exception as e: import traceback; return f'!! {q[0]}: {traceback.format_exc()[-700:]}'
if __name__ == '__main__':
    sys.modules['forge'] = sys.modules['__main__']; sys.path.insert(0, HERE); import importlib, glob
    from multiprocessing import Pool
    for f in sorted(glob.glob(HERE + '/*.py')):
        if os.path.basename(f) != 'forge.py': importlib.import_module(os.path.basename(f)[:-3])
    quiet = '-q' in sys.argv; ask = [x for x in sys.argv[2:] if x != '-q']; out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = [n for n in ARMS if not ask or n in ask]
    with Pool() as pool:
        for r in pool.imap_unordered(_one, [(n, out) for n in names]): print(r) if not quiet or r[0] == '!' else None
