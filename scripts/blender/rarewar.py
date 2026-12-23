# Two rare elites' bodies grown on a finished mob's (rarekit.py: coat, reshape, dress), each with its own atlas:
#
#   warboar    (boar) armoured for war: a riveted mask down the snout, plates lapped along the spine, shields at the
#              shoulders and haunches, a tall black crest, four tusks.
#   felsteed   (zhevra) the warlocks' hell horse: black, no horn, its mane, fetlocks and hooves on fire.
#
#   python scripts/blender/rarewar.py <dir with boar.glb, zhevra.glb> <out dir> <form>
# writes <out>/<form>.glb (every clip), .blend and _kit.png. (Brief: mobs/rarebodies/reference-brief.md, models branch.)
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import rarekit as R
from gnollkit import V
BOTH = (1, -1)

def wrap(sw, at, us, vs, off=.09, t=.07, lift=.0):
    """A plate beaten to the body: at(u, v) gives the skin (a Hit) at each corner of a grid, the plate standing `off` it."""
    H = [[at(u, v) for v in vs] for u in us]
    if any(h is None for r in H for h in r): return
    n, m = len(us), len(vs); mid = H[n // 2][m // 2]; nn = [[(h.n + mid.n).normalized() for h in r] for r in H]; k = lambda i: off + lift * i / (n - 1)
    P = [H[i][j].p + nn[i][j] * (k(i) + t) for i in range(n) for j in range(m)] + [H[i][j].p + nn[i][j] * (k(i) - .05) for i in range(n) for j in range(m)]; o = n * m; F, U = [], []; uv = lambda i, j: R.K.swatch_uv(R.swatches[sw], i / (n - 1), j / (m - 1))
    for i in range(n - 1):
        for j in range(m - 1): c = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1); F += [tuple(x * m + y for x, y in c), tuple(o + x * m + y for x, y in c[::-1])]; U += [[uv(*x) for x in c], [uv(*x) for x in c[::-1]]]
    rim = [(i, 0) for i in range(n)] + [(n - 1, j) for j in range(1, m)] + [(i, m - 1) for i in range(n - 2, -1, -1)] + [(0, j) for j in range(m - 2, 0, -1)]
    for p, q in zip(rim, rim[1:] + rim[:1]): a, b = p[0] * m + p[1], q[0] * m + q[1]; F.append((a, o + a, o + b, b)); U.append([uv(*p), uv(*p), uv(*q), uv(*q)])
    R.part(sw).add(P, F, U, mid.w)
    for i, j in ((0, m // 2), (n - 1, m // 2)): h = H[i][j]; e = (mid.p - h.p) * .22; R.sac('rivet', R.Hit(h.p + e + nn[i][j] * (k(i) + t), nn[i][j], mid.w), .06, .3)

def flank(s, y, z, v):
    """The side of him at (y + v, z); past the edge of a leg, on level with its edge."""
    for q in (1, .6, .3, 0):
        h = R.side(s, y + v * q, z)
        if h and h.p.x * s > .2: return R.Hit(h.p + V(0, v * (1 - q), 0), h.n, h.w)

def warboar():
    R.coat((dict(hue=(0, 60), sat=(.05, .5)), ['2a1408', '8c4a20', 'c8803c', 'eec088'], 1.1), (dict(sat=(0, .06), val=(.4, 1)), ['7c3c18', 'b86c34', 'e0a468'], 1.0))
    R.swatch('steel', '3c4a5c', '8ea0b2', rim='c0d0dc'); R.swatch('edge', '24507c', '4c94c8'); R.swatch('rivet', '7c8a9c', 'dce4ec'); R.swatch('tusk', '8c7048', 'fffbec', bands=3); R.swatch('strap', '3c2010', '80502c'); R.swatch('bristle', '0c0e16', '3c4456')
    for i, y in enumerate(np.linspace(-3.2, 1.0, 13)): R.feather('bristle', R.top(0, y), (0, .5, 1), 1.75 * (1 - abs(i - 4) / 14), .26, (0, 1, -.4), t=.1)
    # Along the back, bands beaten to it and lapped, either side of the crest.
    for i, y in enumerate(np.linspace(-1.95, 2.0, 7)):
        for s in BOTH: wrap('steel', lambda u, v: R.round_((0, v, 2.6), (s * math.sin(math.radians(u)), 0, math.cos(math.radians(u)))), (14, 28, 42, 56, 68), (y - .3, y, y + .34), .07 + .03 * (i % 2), lift=.06)
    # Shields at shoulder and haunch, a strap round the leg under each.
    for s in BOTH:
        for y, z, w, h in ((-1.95, 1.8, .42, .5), (1.95, 2.1, .42, .5)):
            wrap('steel', lambda u, v: flank(s, y, z + u * h, v * (1 - .3 * max(0, -u))), (1, .4, -.3, -1), (-w, 0, w), .14, .09); wrap('edge', lambda u, v: flank(s, y, z + u * h, v), (.45, 0, -.45), (-.16, 0, .16), .25, .03)
    # The mask: brow and cheeks, and a bar down the snout.
    wrap('steel', lambda u, v: R.top(v * (1.15 + u * .22), u), (-3.25, -3.6, -3.95), (-.72, -.36, 0, .36, .72), .05, .06); wrap('steel', lambda u, v: R.top(v, u), (-3.9, -4.3, -4.75, -5.2), (-.34, 0, .34), .08, .06)
    for s in BOTH:
        wrap('steel', lambda u, v: R.side(s, u, 2.0 + .18 * (u + 3.6) + v), (-3.45, -3.8, -4.2), (-.2, 0, .2), .05, .06)
        R.horn('tusk', R.on('Head', (s * .6, -4.95, 1.2)), [(-s * .15, 0, -.1), (s * .4, -.2, .1), (s * .6, -.4, .7), (s * .42, -.55, 1.35)], .2, 8, 8); R.horn('tusk', R.on('Head', (s * .62, -4.4, 1.25)), [(-s * .15, 0, -.1), (s * .4, -.1, .1), (s * .6, -.3, .5), (s * .5, -.4, .95)], .16, 8, 7)

def felsteed():
    R.cut(lambda p: p.z > 4.2 and p.y < -2.75 and abs(p.x) < .1, only=('bits',))   # (the horn)
    R.coat((dict(val=(0, 1)), ['080607', '150f11', '1c1416', '261b1d'], .95))
    R.swatch('mane', '050304', '2c2022'); R.glow('fire', (1, .3, .03), .6); R.glow('core', (1, .62, .14), .7); g = np.random.default_rng(3)
    for i, t in enumerate(np.linspace(0, 1, 11)): y = -1.5 - 1.05 * t; h = R.top(0, y); R.feather('mane', h, (.25 * (-1) ** i, .75, .6), .95 - .25 * abs(t - .4), .17, (0, 1, -.4), t=.09, bend=(0, .2, -.3))
    # Fire about each hoof, and licking up behind it.
    for f, bone, y in (('FrontLowerLeg', 'FrontLowerLeg', -1.33), ('BackLowerLeg', 'BackLowerLeg', 1.8)):
        for s, S in ((1, 'L'), (-1, 'R')):
            w = {f'{bone}.{S}': 1.0}; c = V(.42 * s, y, .12); R.K.tube(R.part('core'), R.swatches['core'], [c + V(0, -.03, -.1), c + V(0, 0, .12), c + V(0, .02, .3)], [.3, .27, .2], w, sides=9)
            for k in range(11):
                a = math.tau * k / 11; d = V(math.sin(a), math.cos(a), 0); L = .5 + .55 * max(0, math.cos(a)) + g.uniform(0, .18); h = R.Hit(c + d * .22 + V(0, 0, .02), d, w)
                R.horn('fire' if k % 3 else 'core', h, [(0, 0, 0), tuple(d * .16 + V(0, .04, L * .4)), tuple(d * .1 + V(0, .22, L * .75)), tuple(d * .16 + V(0, .3, L))], .12, 6, 5)
    # The forelock and jaw lit as if from inside.
    for i, (y, z) in enumerate(((-2.45, 4.62), (-2.6, 4.55), (-2.3, 4.5))): R.horn('fire', R.on('Head', (0, y, z)), [(0, 0, 0), (0, .1, .2), (.03 * (-1) ** i, .32, .32), (0, .55, .42)], .1, 6, 5)
    for s in BOTH:
        h = R.round_((0, -2.66, 4.22), (s, -.35, .18)); R.sac('core', h, .07, .4)
        for k in range(4): R.horn('fire', R.on('Neck3', (s * .14, -2.05 - .1 * k, 3.72 + .14 * k)), [(0, 0, 0), (s * .1, .1, .05), (s * .12, .3, .16), (s * .08, .45, .3)], .07, 6, 5)

if __name__ == '__main__':
    src, out, n = sys.argv[1:4]; R.open_mob(f"{src}/{dict(warboar='boar', felsteed='zhevra')[n]}.glb", n); globals()[n](); R.done(out)
