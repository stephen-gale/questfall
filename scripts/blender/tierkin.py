# What Outland's and Northrend's tiers (tier4.py to tier10.py) share over tierkit: a register for each file's sets, and the
# plain parts of a suit (its limbs, trunk and robe) by the same palette names (plate, rim, under, dark, glove, breast), so that
# each set's own lines are what sets it apart: its helm, its shoulders, its breast and its colours.
from tierkit import *

DK = lambda u, v: hexc(0x100f13)[None, None] * (0.8 + 0.2 * v)
DISC = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)[:-1]]
CREST = ((0, -1.2), (0.45, -0.35), (1, 0.7), (0.35, 0.45), (0, 0.95), (-0.35, 0.45), (-1, 0.7), (-0.45, -0.35))   # a winged crest for a breast or a buckle
SHIELD = ((0, -1.1), (0.75, -0.3), (0.9, 0.8), (0, 1), (-0.9, 0.8), (-0.75, -0.3))
HEX = ((-1, 0), (-0.5, -0.9), (0.5, -0.9), (1, 0), (0.5, 0.9), (-0.5, 0.9))


def register(sets):
    def tier(name, glow=None, **paint):
        def reg(fn): sets[name] = (dict(glow=glow, paint=paint), fn); return fn
        return reg
    return tier


def star(n, inner=0.45): return [(math.sin(t) * (1 if i % 2 == 0 else inner), math.cos(t) * (1 if i % 2 == 0 else inner)) for i, t in enumerate(np.linspace(0, 2 * math.pi, 2 * n + 1)[:-1])]
def ring(p, sw, c, r, rad, bones, X=(1, 0, 0), Y=(0, 0, 1), n=13, sides=6, sq=1.0):
    """A hoop of radius r about c in the plane of X and Y."""
    c, X, Y = V(*c), V(*X).normalized(), V(*Y).normalized(); tube(p, sw, [c + X * (r * math.cos(t)) + Y * (r * sq * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n)], [rad] * n, bones, sides=sides)
def out(n=(1, -0.55, 0.05), c=(0.05, 0, 0.09)):
    """A shoulder's own frame (x across, y out towards n, z up) for what's set on its outside, standing on the shoulder."""
    n = V(*n).normalized(); u = V(-0.15, 0, 1); u = (u - n * u.dot(n)).normalized(); r = u.cross(n); C = Q + V(*c)
    return lambda x, y, z: C + r * x + n * y + u * z
def fan(p, sw, rim, at, blades, W, bones, back=0.1, thick=0.03, tip=0.0, rim_w=0.018, step=(0, 0, 0), k=1.0):
    """Blades fanned from `at`, seen from the front: each (degrees up from the side, length); W their width, `back` how far they lean behind."""
    for i, (a, L) in enumerate(blades):
        d = V(math.cos(math.radians(a)) * k, back, math.sin(math.radians(a))).normalized(); s = V(0, -1, 0).cross(d) * -1
        plaque(p, sw, rim, [(0, -W * 0.45), (0.45 * L, -W), (0.8 * L, -W * 0.85), (L, tip * W), (0.82 * L, W * 0.7), (0.45 * L, W * 0.85), (0, W * 0.45)], V(*at) + V(*step) * i, d, s, bones, thick=thick, rim_w=rim_w)
def blade(p, sw, rim, at, a, L, W, bones, y=0.05, thick=0.035, rim_w=0.018, hook=0.0, start=0.0):
    """One long blade seen from the front, a degrees up from the side; hook bends its point."""
    d = V(math.cos(math.radians(a)), y, math.sin(math.radians(a))).normalized(); s = V(0, -1, 0).cross(d) * -1
    plaque(p, sw, rim, [(start, -W * 0.5), (L * 0.45, -W), (L * 0.78, -W * 0.85), (L, hook * W), (L * 0.8, W * 0.75), (L * 0.45, W * 0.9), (start, W * 0.5)], at, d, s, bones, thick=thick, rim_w=rim_w)
def coil(p, sw, c, r, rad, bones, X, Y, turns=1.35, n=15, out_=0.0, sides=8, start=0.0, bands=None):
    """A ram's horn: a spiral about c in the plane of X and Y, thinning as it winds in, its middle drawn out by out_."""
    c, X, Y = V(*c), V(*X).normalized(), V(*Y).normalized(); N = X.cross(Y); pts = []; rr = []
    for i in range(n): f = i / (n - 1); t = start + f * turns * 2 * math.pi; q = r * (1 - 0.72 * f); pts.append(c + X * (q * math.cos(t)) + Y * (q * math.sin(t)) + N * (out_ * f)); rr.append(rad * (1 - 0.8 * f))
    spine_tube(p, sw, pts, rr, bones, sides=sides)
def eyes(k, sw, z=1.69, x=(0.07, 0.16, 0.26), r=0.034, up=0.05, y=0.515):
    """Slanted eyes burning in a helm's slot."""
    hy = k.hc[1]
    with k.on('head', 'glow') as p:
        for q in (-1, 1): spine_tube(p, sw, [V(x[0] * q, hy - y, z), V(x[1] * q, hy - y + 0.012, z + up * 0.4), V(x[2] * q, hy - y + 0.065, z + up)], [r * 0.35, r, r * 0.25], HEAD, sides=6)
def helm(k, plate, rim, cheek=None, dark=None, brow=None, open_=13, z=1.76, keel=0.08, top=2.15, jaw=1.2, m='metal', a=74):
    """A closed helm: a skullcap, its sides, a brow bearing down and two cheeks either side of a slot open_ degrees wide. Returns the brow's and cheeks' sheets."""
    with k.on('head', m) as p:
        k.skullcap(p, plate, top=top, keel=0.03, low=1.8); k.sides(p, plate, a=a, rim=rim)
        B = k.HD(0.45, 0.505, [(1.97, 0.9), (1.87, 1.03, 0.04), (z, 1.06, 0.08)], -94, 94, keel=keel, kw=48); sheet(p, brow or plate, HEAD, B, ns=14, rim=rim, top_rim=True, rim_w=0.024); F = []
        for q in (-1, 1):
            s = k.HD(0.455, 0.512, [(z - 0.1, 1.05, 0.05), (1.52, 1.08, 0.08), (1.38, 1.02, 0.06), (jaw, 0.86, 0.02)], *sorted((q * open_, q * 95)), keel=keel, kw=60); sheet(p, cheek or plate, HEAD, s, ns=8, rim=rim, top_rim=True, rim_w=0.022); F.append(s)
    if dark: k.inside(dark)
    return B, F
def visor(k, sw, rim, z=(1.62, 1.5, 1.36, 1.2), a=95, keel=0.09, m='metal'):
    """A mask over the lower face, cheek to cheek."""
    s = k.HD(0.44, 0.505, [(z[0], 1.02, 0.05), (z[1], 1.06, 0.09), (z[2], 1.0, 0.07), (z[3], 0.84, 0.02)], -a, a, keel=keel, kw=45)
    with k.on('head', m) as p: sheet(p, sw, HEAD, s, ns=14, rim=rim, top_rim=True, rim_w=0.02)
    return s
def circlet(k, sw, rim, gem=None, z=1.82, h=0.04, m='metal'):
    """A band round the brow over bare hair, with a stone at the front."""
    s = k.band(sw, rim, z=z, h=h, m=m)
    if gem: k.gem('head', gem, (0, k.hc[1] - 0.475, z + 0.01), (0.045, 0.026, 0.055), HEAD)
    return s

def limbs(k, w, m='metal', glove=None, back=None, brac=None, greave=None, thigh=None, knee=None, plates=None, pants=None, rim=None, kk=1.15, r=0.138, flare=1.28, bflare=1.3, toe=None, tip=0.0, cuff=None, width=0.1):
    """Gloves, bracers, thighs, knees and boots: `plates` for sabatons, else a boot with a sole. Returns the bracer's and the knee's sheets."""
    rim = rim or w.rim; plate = getattr(w, 'plate', None) or glove; glove = glove or w.glove
    k.glove(glove, back or glove, rim, m=m); C = k.bracer(brac or plate, rim, r=r, w=width, flare=flare, m=m)
    k.leg('legs', pants or w.under); N = None
    if thigh: k.thigh(thigh, rim, m=m)
    if knee: N = k.knee(knee, rim, kk, m=m, slot='feet')
    if plates: k.boot(glove, greave or plate, rim, bflare, plates=plates, m=m)
    else: k.boot(glove, greave or plate, rim, bflare, sole=w.dark, toe=toe or greave or plate, tip=tip, cuff=cuff, m=m)
    return C, N
def trunk(k, w, m='metal', breast=None, back=None, collar=None, waist=None, wrim=None, belt=None, h=0.08, skirt=None, L=0.23, rim=None, seg=((8, 50), (54, 108), (112, 168)), rows=((1.2, 0.8), (1.13, 0.98), (1.04, 1.08), (0.95, 1.07), (0.84, 0.98)), pouch=None):
    """His body, a breastplate, lames at the waist, a belt and tassets. Returns the breast's, the front's and the belt's sheets."""
    rim = rim or w.rim; k.body(w.under, pouch=pouch); F = k.breast(breast or w.breast, back or getattr(w, 'plate', None) or breast or w.breast, rim, rows=rows, m=m, collar=collar)
    if waist: k.waist(waist, wrim, 3, m=m)
    B = k.belt(belt or w.glove, rim, h=h, m=m)
    if skirt: k.tassets(skirt, rim, seg=seg, L=L, m=m)
    return F, k.front(), B
def gown(k, w, robe, hem, rim=None, front=None, fw=16, side=None, sa=30, sw=12, under=None, gap=24, flare=(0.42, 0.4), hem_h=0.15, bottom=0.12, fold=0.035, pants=None, glove=None, sleeve=None, lining=None, brac=None, shoe=None, tip=0.03, wide=0.2, m='matte', back=None):
    """A robe to the ground with its front and side panels, sleeves or bracers, gloves and shoes."""
    rim = rim or w.rim; k.robe(robe, under, hem, bottom=bottom, flare=flare, gap=gap, rim=rim if under else None, hem_h=hem_h, fold=fold)
    if side:
        for a in (-sa, sa): k.panel(side, rim, w=sw, bottom=bottom + 0.01, at=a, k=1.015, ns=4)
    if front: k.panel(front, rim, w=fw, bottom=bottom + 0.01, k=1.03)
    g = glove or w.glove; k.glove(g, back or g, rim, m=m); C = None
    if sleeve: k.sleeve(sleeve, lining or w.dark, hem, wide=wide, drop=0.07)
    if brac: C = k.bracer(brac, rim, r=0.14, w=0.1, flare=1.28, m=m)
    k.leg('legs', pants or w.under); k.boot(g, None, rim, sole=w.dark, toe=shoe or g, tip=tip); return C
def badge(k, w, B, sw, gem=None, r=(0.08, 0.075), pts=DISC, z=0.68, m='metal'):
    """The belt's buckle, and a stone in it."""
    with k.on('chest', m) as p: emblem(p, sw, B, z, 0, r[0], r[1], HIPS, w.rim, out=0.03, pts=pts)
    if gem: k.gem('chest', gem, (0, -0.405, z), (r[0] * 0.45, 0.026, r[1] * 0.48), HIPS)
