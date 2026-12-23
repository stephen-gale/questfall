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

def plate(sw, h, d, across, L, w, t=.09, off=.06, shape=(.7, 1, 1, .95, .55)):
    if h: R.board(sw, R.Hit(h.p + h.n * off - V(*d).normalized() * L * .5, h.n, h.w), d, across, L, w * 2, t, shape)
def rivets(h, d, L, n=3):
    if h:
        for i in range(n): R.sac('rivet', R.Hit(h.p + h.n * .13 + V(*d).normalized() * L * ((i + .5) / n - .5), h.n, h.w), .055, .3)

def warboar():
    R.coat((dict(hue=(0, 60), sat=(.05, .5)), ['2a1408', '8c4a20', 'c8803c', 'eec088'], 1.1), (dict(sat=(0, .06), val=(.4, 1)), ['7c3c18', 'b86c34', 'e0a468'], 1.0))
    R.swatch('steel', '48586c', 'c4d4e0', rim='7e90a4'); R.swatch('edge', '28303c', '8494a8'); R.swatch('rivet', '8896a8', 'f0f4f8'); R.swatch('tusk', '8c7048', 'fffbec', bands=3); R.swatch('strap', '3c2010', '80502c'); R.swatch('bristle', '0c0e16', '3c4456')
    for i, y in enumerate(np.linspace(-3.2, 1.0, 13)): R.feather('bristle', R.top(0, y), (0, .5, 1), 1.75 * (1 - abs(i - 4) / 14), .26, (0, 1, -.4), t=.1)
    # Along the spine, lapped plates either side of the crest, a scalloped edge hanging from them.
    for i, y in enumerate(np.linspace(-2.2, 2.0, 7)):
        for s in BOTH:
            h = R.round_((0, y, 2.7), (s * .85, 0, 1)); plate('steel', h, (s * .8, 0, -.72), (0, 1, 0), 1.3, .36, .1, .1); rivets(h, (0, 1, 0), .5, 2)
    # Shields at shoulder and haunch, and greaves.
    for s in BOTH:
        for y, z, L, w in ((-1.95, 1.75, 1.35, .52), (1.95, 2.0, 1.45, .56)):
            h = R.side(s, y, z); plate('steel', h, (0, 0, -1), (0, 1, 0), L, w, .12, .12, (.8, 1, 1, .85, .45)); h and plate('edge', R.Hit(h.p + h.n * .1, h.n, h.w), (0, 0, -1), (0, 1, 0), L * .55, w * .42, .1, .12, (.2, 1, .7, .9, .1)); rivets(h, (0, 0, 1), L * .8, 2)
            for dz in (.45, -.4): h2 = R.side(s, y, z + dz); h2 and R.board('strap', R.Hit(h2.p + h2.n * .04 + V(0, -.62, 0), h2.n, h2.w), (0, 1, 0), (0, 0, 1), 1.25, .08, .06)
    # The mask: brow, cheeks and a bar down the snout.
    for y, L, w in ((-3.55, .9, .5), (-4.25, .95, .42), (-4.95, .85, .34)): h = R.top(0, y); plate('steel', h, (0, -1, -.35), (1, 0, 0), L, w, .1, .05); rivets(h, (1, 0, 0), .5, 2)
    for s in BOTH:
        h = R.side(s, -3.75, 2.1); plate('steel', h, (0, -1, -.35), (0, .3, 1), 1.15, .3, .1, .05, (.4, 1, .75, .9, .5)); h = R.side(s, -4.9, 1.6); plate('edge', h, (0, -1, -.2), (0, .3, 1), .8, .13, .1, .05)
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
