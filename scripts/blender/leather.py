# The leather, on the Rogue's body (the Hunter, the Rogue and the Druid): eleven sets, each after one of World of
# Warcraft's best-remembered armour sets (our own names and models; docs/mechanics.md, Gear looks), as plate.py does:
#
#    0 Scout's        (1-5)   plain linen and leather
#    1 Redmask        (6-10)  after Defias Leather: dark grey-green leathers, a red bandana over the face
#    2 Serpentcoil    (11-15) after Embrace of the Viper: violet leather coiled with gold, serpent-headed pads
#    3 Tyranthide     (16-20) after Devilsaur Leather: ochre scaled hide banded in brown, fur, teeth
#    4 Ossuary        (21-25) after Cadaverous Garb: black leather striped grey, great round steel pauldrons, a red gem
#    5 Nightstitch    (26-30, the Rogue's own) after Shadowcraft (Tier 0): violet-grey, a dark hood and mask, green gems
#    6 Wildtracker    (26-30, the Hunter's own) after Beaststalker (Tier 0): gold-brown scale, a horned beast skull, fur
#    7 Feathermantle  (26-30, the Druid's own) after Wildheart (Tier 0): a violet robe, teal feather mantles and crest
#    8 Nightslayer    (the Rogue's Tier 1) blue-black, a slit helm over a red scarf, great steel ball pads, a fanged skull
#    9 Giantstalker   (the Hunter's Tier 1) steel and gold over red, tall framed slabs on the shoulders, pale fur, a skull
#   10 Cenarion       (the Druid's Tier 1) antlers, shaggy leaf mantles with twigs, a scaled robe hemmed in pale diamonds
#
#   python scripts/blender/leather.py <rogue.glb> <out dir> [set ...]
#
# <rogue.glb> is the Rogue the game draws (mobs/rogue/rogue.glb on the `models` branch, or a race's mobs/rogue_<race>).
# Writes leather_N.glb (objects Leather_<slot>), leather_N_preview.glb and leather_N.png, as plate.py does.
import bpy, math, os, sys
import numpy as np
from mathutils import Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import Part, V, tube, ball, swatch_uv, blade_geo, WEDGE
from armourkit import *
from platekit import Sheet, sheet, worn, value
from leatherkit import *
from tier1kit import *

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
SETS = 11
CLASSES = [int(a) for a in args[2:]] or list(range(SETS))

# ── The sets' palettes ────────────────────────────────────────────────────────────────────────────────────────────
# leather, its accent (dyed cloth or trim), a second accent (gold or steel), linen, fur, buckles' metal, the scales,
# the feathers or leaves, and the glow (None: none)
PAL = [
    dict(leather=0x8a6a48, accent=0x6a5a40, accent2=0x9e8e6a, cloth=0x9e8e6a, fur=0x9a8466, metal=0x8a8070, scale=0x6a5a48, leaf=0x6a8a3a, cape=0x7a6a4c, glow=None),   # Scout's
    dict(leather=0x3e4438, accent=0xb02a22, accent2=0x2c302a, cloth=0x3a3c36, fur=0x6a6050, metal=0x9a9a98, scale=0x3e4438, leaf=0x6a8a3a, cape=0x6a2420, glow=None),   # Redmask
    dict(leather=0x6a3a8c, accent=0xd0a440, accent2=0x4a2468, cloth=0x6a3a8c, fur=0x7a5e44, metal=0xd0a440, scale=0x6a3a8c, leaf=0x6a8a3a, cape=0x4a2468, glow=None),   # Serpentcoil
    dict(leather=0x9a7230, accent=0x4a3418, accent2=0xe8dcc0, cloth=0x7a5a2a, fur=0x7a5a3a, metal=0xa08868, scale=0xa8782e, leaf=0x6a8a3a, cape=0x5a3c1c, glow=None),   # Tyranthide
    dict(leather=0x26242c, accent=0xa2a8b4, accent2=0x4a4c56, cloth=0x2e2c34, fur=0x5a5660, metal=0x8b97a8, scale=0x3a3842, leaf=0x6a8a3a, cape=0x2c2a34, glow=0xff3a2a), # Ossuary
    dict(leather=0x55505e, accent=0x2a2830, accent2=0x7a7488, cloth=0x3a3640, fur=0x6a6670, metal=0xa8a8b4, scale=0x55505e, leaf=0x6a8a3a, cape=0x2e2a38, glow=0x5aff7a), # Nightstitch
    dict(leather=0x8a6a26, accent=0x4e5a26, accent2=0xd0a440, cloth=0x6a5422, fur=0xeee8dc, metal=0xd0a440, scale=0x9a7a2c, leaf=0x6a8a3a, cape=0x4e5a26, glow=0x6aff8a), # Wildtracker
    dict(leather=0x5c3c7c, accent=0x221a28, accent2=0xd0a440, cloth=0x5c3c7c, fur=0x3a2a44, metal=0xd0a440, scale=0x5c3c7c, leaf=0x3a9a98, cape=0x2a6a70, glow=0x9af0ff), # Feathermantle
    dict(leather=0x24232e, accent=0xa8161e, accent2=0x434a62, cloth=0x26242c, fur=0x3a3640, metal=0x9a9dac, scale=0x2c3040, leaf=0x6a8a3a, cape=0x26242c, thread=0x6a6c78, glow=0xff3030), # Nightslayer
    dict(leather=0x2c2830, accent=0xd8a63a, accent2=0x9c1a20, cloth=0x9c1a20, fur=0xcfc6bc, metal=0xb6bcc8, scale=0x8e949e, leaf=0x6a8a3a, cape=0x7a1c1c, glow=None, art=9),     # Giantstalker
    dict(leather=0x74502f, accent=0xd9c69c, accent2=0x5a3c22, cloth=0x6e4c2e, fur=0x5a4a32, metal=0xc4ccd2, scale=0x7a5432, leaf=0x68a02c, cape=0x3e5a24, tip=0xa88454, glow=None, art=10),     # Cenarion
]
# Swatches (row, col) on the 8 x 4 atlas (leatherkit.py paints them): plain hide, the same dark, the accents', cloth, fur
LEATHER, LEATHER_D, ACCENT, CLOTH, FUR, STUD, METAL, DARK = (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)
SCALE, BONE, ACCENT2, SWIRL, BARK, LEAF, STRIPE = (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7)
# (a gem's, then the panels', stitched along their edge: of the hide, of the dark, of each accent, studded, of cloth; edges' piping)
GEM, PANEL, PANEL_D, PANEL_A, PANEL_A2, STUDDED, HEM, EDGE = (3, 5), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7)
EDGE_A, EDGE_D, PLATE, STRAP, CAPE = (3, 0), (3, 1), (3, 2), (3, 3), (3, 4)

ART1, ART2, ART3, ART4, ART5, ART6 = SWIRL, BARK, STRIPE, STUD, (3, 6), STUDDED  # (what the Tier 1 sets paint their own patterns over)


def shade(c, k): return sum(min(255, int(((c >> s) & 255) * k)) << s for s in (16, 8, 0))


def paint_atlas(p):
    l, a, a2 = p['leather'], p['accent'], p['accent2']
    thread = p.get('thread', 0xd8c49a)
    K.paint(LEATHER, hide(l, 11)); K.paint(LEATHER_D, hide(l, 12, 0.42, 0.74))
    K.paint(ACCENT, hide(a, 13)); K.paint(ACCENT2, hide(a2, 14))
    K.paint(CLOTH, woven(p['cloth'], 15)); K.paint(FUR, pelt(p['fur'], 16))
    K.paint(METAL, worn(p['metal'], 17, 0.6, 1.25, 0.5)); K.paint(PLATE, panel(worn(p['metal'], 18), stitch=0))
    K.paint(DARK, lambda u, v: hexc(0x141216)[None, None] * (0.8 + 0.2 * v))
    bone = lambda c, seed: lambda u, v: warm(hexc(c), (0.6 + 0.5 * v) * (1 + (value(u, v, 14, 3, seed) - 0.5) * 0.45))
    K.paint(SPIKE, bone(0xe6dcc0, 21)); K.paint(BONE, bone(0xece4d0, 22))
    K.paint(GEM, lambda u, v: hexc(p['glow'] or 0x58d0ff)[None, None] ** 1.6 * (0.45 + 0.6 * v))
    K.paint(PANEL, panel(hide(l, 31), thread)); K.paint(PANEL_D, panel(hide(l, 32, 0.45, 0.8), thread))
    K.paint(PANEL_A, panel(hide(a, 33), thread)); K.paint(PANEL_A2, panel(hide(a2, 34), thread))
    K.paint(STUDDED, panel(hide(l, 35), thread, studs=8, metal=p['metal'])); K.paint(HEM, panel(woven(p['cloth'], 36), thread, stitch=20))
    K.paint(STUD, panel(hide(l, 37, 0.5, 0.85), stitch=0, studs=10, metal=p['metal'], under=0.02))
    for sw in (EDGE, (2, 0)): K.paint(sw, piping(shade(l, 0.72), 41))  # (and its neighbour round the atlas's edge, so nothing bleeds in)
    for sw in ((3, 6), (3, 7)): K.paint(sw, piping(a, 42))
    K.paint(EDGE_A, piping(a, 42)); K.paint(EDGE_D, piping(shade(l, 0.45), 43))
    K.paint(STRAP, panel(hide(shade(l, 0.6), 44), thread, stitch=26, under=0.01, lip=0.1, top=True))
    K.paint(SCALE, scales(p['scale'], p.get('tip')))
    K.paint(CAPE, panel(woven(p.get('cape', shade(l, 0.8)), 45, folds=3), thread, stitch=24, under=0.05))
    base, gold = hide(l, 51), hexc(a)
    def swirl(u, v):  # the hide coiled with gold: wavy serpentine bands, sunk in it
        w = np.sin(u * math.pi * 4 + np.sin(v * math.pi * 3) * 2.2) * 0.5 + 0.5
        m = (np.abs(w - 0.5) < 0.15) * 1.0
        sh = np.roll(np.roll(m, -2, 0), 2, 1)
        return base(u, v) * (1 - 0.6 * np.clip(sh - m, 0, 1)) * (1 - m) + gold[None, None] * m * (0.7 + 0.5 * v + 0.3 * (value(u, v, 20, 9, 52) - 0.5))
    K.paint(SWIRL, swirl)
    b = hexc(l)
    def bark(u, v):  # bark: long ragged plates, cracked dark between, mossed
        w = value(u, v, 7, 5, 61) * 1.4
        x = (u * 9 + w) % 1; y = (v * 3 + np.floor(u * 9 + w) * 0.37) % 1
        e = np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y) * 2.2)
        k = (0.4 + 0.75 * np.clip(e * 4, 0, 1)) * (0.8 + 0.3 * v) * (1 + (value(u, v, 44, 7, 62) - 0.5) * 0.5)
        moss = ss(0.6, 0.8, value(u, v, 6, 6, 63)) * 0.55
        return warm(b, k) * (1 - moss) + hexc(p['leaf'])[None, None] * k * 0.8 * moss
    K.paint(BARK, bark)
    lf = hexc(p['leaf'])
    def leaf(u, v):  # a leaf or a feather: a pale midrib down the middle, veins out from it, a darker edge
        mid = np.clip(1 - np.abs(u - 0.5) * 18, 0, 1)
        vein = np.clip(1 - np.abs(((v * 7 - np.abs(u - 0.5) * 6) % 1) - 0.5) * 8, 0, 1) * 0.25
        edge = np.clip((np.abs(u - 0.5) - 0.38) * 8, 0, 1)
        return lf[None, None] * (0.6 + 0.45 * v + 0.45 * mid + vein + 0.3 * (value(u, v, 24, 10, 64) - 0.5)) * (1 - 0.4 * edge)
    K.paint(LEAF, leaf)
    sb = hide(a, 72)
    def stripe(u, v):  # ribs of the accent sewn across the hide, each lit on top and shadowed under
        k = (v * 8) % 1; on = (k > 0.45) & (k < 0.85)
        lit = 0.65 + 0.6 * np.clip((k - 0.45) / 0.4, 0, 1)
        return np.where(on, sb(u, v) * lit, base(u, v) * (1 - 0.55 * np.exp(-((k - 0.4) / 0.08) ** 2)))
    K.paint(STRIPE, stripe)
    for sw, fn in (ART.get(p['art'] if 'art' in p else 8 if p['glow'] == 0xff3030 else None) or {}).items(): K.paint(sw, fn)


# The Tier 1 sets' patterns (tier1kit.py).
_ink, _steel, _grey, _red = 0x2b2f42, 0x4a526e, 0x9a9dac, 0xa8161e
_gold, _pale, _iron = 0xdca83a, 0xd6cec4, 0xaab0bc
_brown, _cream = 0x74502f, 0xdccaa2
ART = {
    8: {ART1: quilted(_ink, 4, 3), ART2: edge_line(worn(_steel, 91, 0.45, 1.25), _grey, ((0.07, 0.05),)), ART3: chevrons(hide(0x24232e, 92), (_red, _grey), n=4, w=0.1, slope=0.7),
        ART4: worn(_grey, 93, 0.55, 1.25), ART5: panel(worn(0x33374a, 94, 0.55, 1.2), stitch=0), CAPE: cape_cloth(woven(0x22212b, 95, folds=3), _red, mark_skull)},
    9: {ART1: edge_line(panel(worn(_iron, 91), stitch=0), _gold, ((0.12, 0.03),)), ART2: chevrons(pelt(_pale, 92), (_gold, 0x3a2c30, _gold), n=3, w=0.13, slope=0.8), ART3: scrolls(worn(0x3a3a46, 93), _gold, reps=2),
        ART4: chevrons(hide(0x2c2830, 94), (_gold, _pale), n=4, w=0.1, slope=0.9, reps=2), ART5: studs(panel(worn(_iron, 95), stitch=0), _gold, n=4, y=0.5, r=0.2), CAPE: cape_cloth(woven(0x8a1a20, 96, folds=3), _gold, mark_star)},
    10: {ART1: scales(_brown, 0xb08c5c, across=7, down=5), ART2: scrolls(hide(_brown, 91), _cream, reps=2), ART3: edge_line(lattice(woven(_cream, 92, folds=2), 0x8a6438, 0xb8905a, nx=4, ny=0.75, w=0.05, every=2), 0x6a4826, ((0.05, 0.05), (0.93, 0.04))),
         ART4: edge_line(woven(_cream, 93, folds=2), 0x7a5632, ((0.5, 0.06), (0.24, 0.03), (0.76, 0.03))), ART5: hide(0x8a6440, 94, 0.55, 1.2), CAPE: cape_cloth(woven(0x3f5e26, 95, folds=3), _cream, mark_leaf),
         BONE: hide(0x9a7448, 96, 0.55, 1.25)},
}


HX, HY = 0.0, -0.03  # her head's centre (x, y)


# ── The sets ──────────────────────────────────────────────────────────────────────────────────────────────────────
def build(c, rig, mats):
    metal, matte = mats['metal'], mats['matte']
    glow = mats.get('glow')
    objs = {s: [] for s in ('head', 'shoulders', 'chest', 'hands', 'legs', 'feet')}
    def P(slot, m=None): return Part(f'Leather_{slot}_{len(objs[slot])}', m or matte)
    def done(slot, part, mirror=False):
        fit(part)
        objs[slot].append(part.build())
        if mirror: objs[slot].append(part.build(mirror=True))
    def sh(slot, src, keep, off, sw, axis='z', m=None):
        objs[slot].append(shell(src, keep, off, sw, m or matte, f'Leather_{slot}_{len(objs[slot])}', axis=axis))
    torso = lambda lo, hi: (lambda q: lo <= q.z <= hi)
    in_arm = lambda lo, hi: (lambda q: lo <= abs(q.x) <= hi)
    in_leg = lambda lo, hi: (lambda q: lo <= q.z <= hi)
    arms = ('Rogue_ArmLeft', 'Rogue_ArmRight'); legs = ('Rogue_LegLeft', 'Rogue_LegRight')
    S, UP, FRONT, BACK, LX = SHOULDER, (0, 0, 1), (0, -1, 0), (0, 1, 0), 0.171
    SPINE = {'spine': 0.6, 'chest': 0.4}
    HD = lambda *a, **k: Sheet((HX, HY, 0), UP, FRONT, *a, **k)          # (a sheet round her head)
    BD = lambda *a, front=FRONT, **k: Sheet((0, 0, 0), UP, front, *a, **k)  # (round her body)
    ARM = lambda x, r, rows, a: Sheet((x, 0, 1.107), (-1, 0, 0), (0, 0, 1), r, r, rows, -a, a)  # (round her arm, x along it)
    LEG = lambda rx, ry, rows, a, front=FRONT, **k: Sheet((LX, 0, 0), UP, front, rx, ry, rows, -a, a, **k)

    # ── What the sets share ──
    def hood(sw=LEATHER, hem=EDGE_D, top=2.06, tip=(0, 0.2), mantle=None):
        """A deep hood open round her face, its edge rolled, with (mantle: a swatch) its cape over the collar."""
        p = P('head')
        cowl(p, sw, hem, (HX, HY), [(1.24, 0.36, 0.36, 0.42, 34), (1.36, 0.42, 0.44, 0.46, 40), (1.54, 0.445, 0.5, 0.46, 42), (1.72, 0.445, 0.52, 0.44, 36),
                                    (1.86, 0.41, 0.53, 0.41, 20), (1.94, 0.35, 0.48, 0.35, 0), (top - 0.02, 0.2, 0.26, 0.22, 0)], HEAD, cap=top + 0.03, tip=tip)
        done('head', p)
        if mantle:
            p = P('head'); sheet(p, mantle, HEAD, HD(0.4, 0.39, [(1.32, 0.94), (1.2, 1.04), (1.06, 1.2)], 24, 336), ns=14, rim=hem, rim_w=0.02); done('head', p)
    def mask(sw, hem, lo=1.27, hi=1.56):
        """A cloth over her nose and mouth, folded across, its top edge rolled."""
        p = P('head')
        sheet(p, sw, HEAD, HD(0.405, 0.475, [(hi, 0.98), (1.48, 1.03, 0.03), (1.38, 0.99, 0.025), (lo, 0.86)], -100, 100, keel=0.035, kw=45), ns=12, rim=hem, top_rim=True, rim_w=0.02, rim_h=0.01)
        done('head', p)
    def brow(sw, rim, m=None, z=1.74, h=0.05, a=180):
        p = P('head', m); sheet(p, sw, HEAD, HD(0.4, 0.44, [(z + h, 0.97), (z, 1.02), (z - h, 1.0)], -a, a), ns=16, rim=rim, top_rim=True, rim_w=0.018, rim_h=0.01); done('head', p)

    def pads(n, r, sw=PANEL, rim=EDGE, top=None, lean=0.42, a=112, m=None, crest=None, drop=0.052, sleeve=LEATHER_D):
        """Shoulders: a stiff cap over n - 1 panels lapping down the upper arm, longer behind, held by a buckled strap."""
        for n_ in arms: sh('shoulders', n_, in_arm(0.0, 0.53), 0.009, sleeve, axis='x')
        p = P('shoulders', m); ax = V(lean, 0, 1).normalized()
        for i in range(n - 1, 0, -1):
            x = S.x + 0.04 + drop * i; k = r * (0.84 - 0.09 * i)
            sheet(p, sw, ua(), Sheet((x, 0, 1.1), (-1, 0, 0.12), (0, 0, 1), k, k * 0.86, [(0.08, 0.9), (0.02, 1.0), (-0.045, 1.09)], -a, a), ns=8, rim=rim, rim_w=0.018, rim_h=0.01)
        q = S + V(0.02, 0, -0.04)
        sheet(p, top or sw, ua(), Sheet(q, ax, FRONT, r, r * 1.06, [(r * 0.5, 0.3), (r * 0.45, 0.6), (r * 0.27, 0.88), (r * 0.02, 1.04), (-r * 0.2, 1.1)], 0, 360, keel=-0.012, kw=30), ns=12, rim=rim, rim_w=0.022, rim_h=0.012, cap=r * 0.53)
        if crest:  # (a narrower panel laid over the crown of it, front to back)
            t = V(1, 0, -lean).normalized()
            sheet(p, crest, ua(), Sheet(q + t * r * 0.02, t, UP, r * 1.09, r * 0.6, [(r * 0.32, 0.95), (0, 1.0), (-r * 0.32, 0.95)], -76, 76), ns=9, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.01)
        done('shoulders', p, mirror=True)

    def jerkin(under, front=PANEL, back=None, rim=EDGE, laced=True, open_=9, yoke=None, waist=None, lo=0.36, z1=0.74, ties=STRAP):
        """The body: a soft underlayer, a jerkin of two front panels laced over it and a back panel, a yoke over the
        breast (yoke) and a laced waist cincher (waist)."""
        sh('chest', 'Rogue_Body', torso(lo, 1.25), 0.02, under)
        p = P('chest')
        sheet(p, front, CHEST, BD(0.21, 0.2, [(1.28, 0.9), (1.21, 0.97), (1.14, 1.02)], 14, 346), ns=14, thick=0.022)  # a collar, open at the throat
        F = BD(0.288, 0.292, [(1.17, 0.76), (1.08, 0.88), (0.97, 0.98), (0.86, 1.0), (z1, 1.0)], open_, 88)
        for q in (1, -1):
            a = (open_, 88) if q > 0 else (-88, -open_)
            sheet(p, front, SPINE, BD(0.288, 0.292, F.rows, *a), ns=7, thick=0.02, rim=rim, rim_w=0.02, rim_h=0.01)
        sheet(p, back or front, SPINE, BD(0.285, 0.232, [(1.16, 0.74), (1.05, 0.88), (0.9, 0.98), (z1, 1.02)], -88, 88, front=BACK), ns=8, rim=rim, rim_w=0.02, rim_h=0.006)
        done('chest', p)
        if laced:
            p = P('chest')
            lace(p, DARK if ties == STRAP else ties, lambda x, z: F.at(math.degrees(x / 0.288), *F.row_at(z), 0.016), 0.82, 1.1, 0.052, 4, SPINE)
            done('chest', p)
        if yoke:
            p = P('chest'); sheet(p, yoke, CHEST, BD(0.24, 0.238, [(1.215, 0.9), (1.13, 1.06), (1.03, 1.18)], 0, 360, keel=0.03, kw=50, back=0.205), ns=16, rim=rim, rim_w=0.02, rim_h=0.012); done('chest', p)
        if waist:
            p = P('chest'); sheet(p, waist, {'spine': 0.8, 'hips': 0.2}, BD(0.302, 0.305, [(0.9, 0.99), (0.8, 1.0), (0.665, 1.0)], 0, 360, back=0.243), ns=16, rim=rim, top_rim=True, rim_w=0.018, rim_h=0.01); done('chest', p)

    def flaps(sw, rim=EDGE, n=3, L=0.2, gap=10, z=0.67, seg=((0, 48), (52, 102), (106, 158))):
        """Panels hanging from the belt over her hips, each lapping its neighbour."""
        p = P('chest')
        for q in (-1, 1):
            for i, (a0, a1) in enumerate(seg[:n]):
                a0 = max(a0, gap); l = L * (1 - 0.12 * i)
                sheet(p, sw, HIPS, BD(0.33, 0.31, [(z, 0.98), (z - l * 0.4, 1.06), (z - l, 1.16)], *sorted((q * a0, q * a1)), back=0.252), ns=4, thick=0.016, rim=rim, rim_w=0.018, rim_h=0.009)
        done('chest', p)
    def belt(sw=STRAP, frame=METAL, z=0.67, h=0.065, tail=True, plate=None):
        """A belt with a real buckle, its loose end tucked through and hanging."""
        p = P('chest'); sheet(p, sw, HIPS, BD(0.322, 0.31, [(z + h / 2, 0.995), (z, 1.01), (z - h / 2, 1.005)], 0, 360, back=0.254), ns=20, thick=0.045)
        if tail: sheet(p, sw, HIPS, Sheet((0.085, -0.31, 0), UP, FRONT, 0.03, 0.02, [(z, 1.0), (z - 0.1, 1.0), (z - 0.16, 0.7)], -80, 80), ns=3)
        done('chest', p)
        p = P('chest', metal)
        if plate: sheet(p, plate, HIPS, BD(0.33, 0.322, [(z + 0.055, 0.98), (z, 1.03), (z - 0.055, 0.98)], -17, 17, keel=0.012, kw=17), ns=4)
        else: buckle(p, frame, (0, -0.33, z), FRONT, UP, 0.05, h * 0.62, HIPS)
        done('chest', p)
    def baldric(sw=STRAP, frame=METAL, q=1):
        """A strap from one shoulder to the other hip, buckled on the breast."""
        F = lambda x, z, out=0.0: V(x, -(0.226 + 0.082 * ss(1.18, 0.92, z)) * math.sqrt(max(0.05, 1 - (x / 0.31) ** 2)) - 0.028 - out, z)
        p = P('chest'); n = 8; verts, faces, uvs = [], [], []
        for i in range(n + 1):
            t = i / n; x, z = q * (0.17 - 0.38 * t), 1.19 - 0.49 * t; d = V(0.49, 0, -0.38 * q).normalized() * 0.032
            for (s, o) in ((-1, 0), (-1, 0.014), (1, 0.014), (1, 0)): verts.append(F(x + d.x * s, z + d.z * s, o))
            if i:
                b = (i - 1) * 4
                for e, (va, vb) in enumerate(((0, 0.1), (0.1, 0.9), (0.9, 1))):
                    faces.append((b + e, b + e + 1, b + e + 5, b + e + 4)); u0, u1 = (i - 1) / n, i / n
                    uvs.append([swatch_uv(sw, u0, va), swatch_uv(sw, u0, vb), swatch_uv(sw, u1, vb), swatch_uv(sw, u1, va)])
        p.add(verts, faces, uvs, SPINE); done('chest', p)
        p = P('chest', metal); buckle(p, frame, F(q * 0.05, 1.035, 0.02), FRONT, (0.49, 0, -0.38 * q), 0.04, 0.042, SPINE); done('chest', p)

    def gloves(sw=LEATHER, cuff=PANEL, rim=EDGE, hand_=PANEL_D, straps=2, flare=1.24, fur=False, knuckles=None):
        """Gloves: a bracer flared at the elbow and strapped round the forearm, a panel on the back of the hand, a knuckle guard."""
        for n in arms: sh('hands', n, in_arm(0.52, 0.98), 0.011, sw, axis='x')
        p = P('hands')
        sheet(p, cuff, la(), ARM(0.6, 0.106, [(0.1, flare), (0.02, 1.02), (-0.085, 1.0)][::-1], 180), ns=12, rim=rim, rim_w=0.02, rim_h=0.012)
        sheet(p, hand_, hand(), ARM(0.79, 0.118, [(0.06, 0.9), (0.0, 1.0), (-0.05, 0.98)], 84), ns=8, rim=rim, rim_w=0.016, rim_h=0.009)
        sheet(p, knuckles or hand_, hand(), ARM(0.88, 0.121, [(0.035, 0.98), (-0.035, 0.97)], 76), ns=8, thick=0.022)
        for k in range(straps): sheet(p, STRAP, la(), ARM(0.585 + 0.066 * k, 0.118 - 0.005 * k, [(0.015, 1.0), (-0.015, 0.99)], 180), ns=10, thick=0.02)
        if fur: tuft_ring(p, FUR, (0.51, 0, 1.107), (-1, 0, 0), UP, 0.125, 0.125, 0.1, 18, la(), flare=0.5)
        done('hands', p, mirror=True)
        p = P('hands', metal)
        for k in range(straps): buckle(p, METAL, (0.585 + 0.066 * k, -0.03, 1.107 + 0.124 - 0.005 * k), (0, -0.2, 1), (1, 0, 0), 0.022, 0.021, la(), t=0.007)
        if straps: done('hands', p, mirror=True)
    def leggings(sw=LEATHER, thigh=PANEL, knee=PANEL_D, rim=EDGE, strap=True, m=None):
        """Leggings: a panel round the thigh, strapped, and a knee guard of two pieces."""
        for n in legs: sh('legs', n, in_leg(0.22, 0.53), 0.011, sw)
        p = P('legs')
        if thigh: sheet(p, thigh, ul(), LEG(0.092, 0.092, [(0.5, 0.94), (0.42, 1.08), (0.345, 1.02)], 118, front=(0.45, -1, 0)), ns=8, rim=rim, rim_w=0.016, rim_h=0.009)
        if strap: sheet(p, STRAP, ul(), LEG(0.104, 0.104, [(0.435, 1.0), (0.405, 1.0)], 180), ns=10, thick=0.016)
        if knee:
            sheet(p, knee, ll(), LEG(0.098, 0.1, [(0.31, 0.98), (0.265, 1.03), (0.225, 0.94)], 80, keel=0.012), ns=7, rim=rim, rim_w=0.014, rim_h=0.008)
            sheet(p, knee, ll(), LEG(0.1, 0.106, [(0.365, 0.78), (0.33, 1.06, 0.012), (0.285, 1.04, 0.01)], 74, keel=0.018, kw=50), ns=7, rim=rim, rim_w=0.014, rim_h=0.01)
        done('legs', p, mirror=True)
    def boots(sw=LEATHER, cuff=PANEL_D, rim=EDGE, top=0.235, flare=1.2, fur=False, laces=True, sole=DARK, toe=PANEL_D, strap=True):
        """Boots: a folded cuff, laces up the shin, a strap over the instep, a stitched toe cap and a sole."""
        for n in legs: sh('feet', n, in_leg(-1, 0.25), 0.013, sw)
        p = P('feet')
        if cuff: sheet(p, cuff, ll(), LEG(0.108, 0.106, [(top + 0.012, 1.02), (top - 0.025, flare), (top - 0.085, flare * 1.03)], 180), ns=12, thick=0.02, rim=rim, rim_w=0.016, rim_h=0.009)
        if fur: tuft_ring(p, FUR, (LX, 0, top + 0.01), UP, FRONT, 0.118, 0.116, 0.11, 18, ll(), flare=0.45)
        if laces:
            z = lambda t: 0.09 + 0.085 * t; y = lambda t: -0.128 + 0.022 * t - (0.05 * (1 - t) ** 2)
            for i in range(3):
                for q in (-1, 1): tube(p, STRAP, [(LX - q * 0.045, y(i / 3) + 0.012, z(i / 3)), (LX, y((i + 0.5) / 3) - 0.004, z((i + 0.5) / 3)), (LX + q * 0.045, y((i + 1) / 3) + 0.012, z((i + 1) / 3))], [0.008] * 3, ll(), sides=4)
        welt(p, sole, LX)
        if toe: sheet(p, toe, {'toes.l': 1.0}, Sheet((LX, -0.19, 0.025), BACK, UP, 0.112, 0.105, [(-0.082, 0.62), (-0.055, 0.88), (0.0, 1.02), (0.035, 1.05)], -92, 92), ns=8, thick=0.01, rim=rim, rim_w=0.014, rim_h=0.007)
        if strap: sheet(p, STRAP, ft(), Sheet((LX, -0.045, 0.035), (0, 0.85, -0.5), UP, 0.112, 0.128, [(-0.018, 1.0), (0.018, 1.0)], -100, 100), ns=8, thick=0.014)
        done('feet', p, mirror=True)
        if strap: p = P('feet', metal); buckle(p, METAL, (LX + 0.07, -0.1, 0.12), (0.7, -0.4, 0.8), (0, 0.85, -0.5), 0.02, 0.024, ft(), t=0.007); done('feet', p, mirror=True)
    def gem(slot, at, r, bones, mirror=False):
        if not glow: return
        p = P(slot, glow); ball(p, GEM, at, r, bones, rings=3, sides=6); done(slot, p, mirror=mirror)

    # ═════════ 0 Scout's: a headband and feather, a patched linen tunic laced at the throat, wraps, simple boots ═════════
    if c == 0:
        brow(PANEL, EDGE, h=0.035)
        p = P('head'); leaf_fan(p, FUR, (0.38, 0.12, 1.74), [(0.25, 0.4, 1), (0.1, 0.7, 0.8)], 0.34, 0.045, HEAD); done('head', p)
        pads(2, 0.155, sw=PANEL, rim=EDGE)
        sh('chest', 'Rogue_Body', torso(0.36, 1.25), 0.02, CLOTH)
        F = BD(0.288, 0.292, [(1.17, 0.76), (1.08, 0.88), (0.97, 0.98), (0.86, 1.0), (0.74, 1.0)], 0, 90)
        p = P('chest')
        sheet(p, HEM, CHEST, BD(0.225, 0.215, [(1.26, 0.9), (1.2, 1.0), (1.13, 1.14)], 20, 340), ns=14, rim=EDGE, rim_w=0.018, rim_h=0.008)  # the tunic's laced collar
        lace(p, STRAP, lambda x, z: F.at(math.degrees(x / 0.288), *F.row_at(z), 0.0), 0.96, 1.14, 0.045, 3, CHEST)
        sheet(p, HEM, HIPS, BD(0.32, 0.3, [(0.68, 0.97), (0.58, 1.06), (0.47, 1.16)], 0, 360, back=0.25), ns=20, thick=0.012)               # its skirt
        done('chest', p)
        baldric(); belt()
        gloves(sw=CLOTH, cuff=PANEL, hand_=PANEL, straps=1, flare=1.08)
        leggings(sw=CLOTH, thigh=None, knee=PANEL, strap=False)
        boots(cuff=PANEL, toe=None, flare=1.1)

    # ═════════ 1 Redmask (Defias Leather): dark grey-green leathers, a red bandana over the face ═════════
    elif c == 1:
        mask(ACCENT, EDGE_A)
        p = P('head')  # the bandana knotted behind, its tails hanging, a corner of it down over her throat
        sheet(p, ACCENT, HEAD, HD(0.41, 0.4, [(1.56, 0.99), (1.49, 1.02), (1.42, 0.98)], 96, 264), ns=8, thick=0.02)
        sheet(p, ACCENT, HEAD, HD(0.36, 0.45, [(1.3, 0.98, 0.02), (1.2, 0.98, 0.03), (1.08, 0.8, 0.04)], -24, 24), ns=4, thick=0.012)
        ball(p, ACCENT, (0, 0.4, 1.49), (0.055, 0.045, 0.045), HEAD, rings=4, sides=7)
        for sx in (1, -1): blade_geo(p, ACCENT, (0.03 * sx, 0.41, 1.48), V(0.35 * sx, 0.35, -1), V(1, 0, 0), 0.3, 0.12, t=0.02, bones=HEAD)
        done('head', p)
        brow(PANEL_D, EDGE_D, h=0.035)
        pads(3, 0.18, rim=EDGE_D)
        jerkin(CLOTH, front=PANEL, rim=EDGE_D, waist=PANEL_D)
        baldric(); flaps(PANEL, EDGE_D, n=2, L=0.17, gap=16); belt()
        gloves(hand_=PANEL_D, rim=EDGE_D); leggings(rim=EDGE_D); boots(rim=EDGE_D, cuff=PANEL)

    # ═════════ 2 Serpentcoil (Embrace of the Viper): violet leather coiled with gold, serpent-headed pads ═════════
    elif c == 2:
        brow(ACCENT, EDGE_A, m=metal, h=0.035)  # a gold circlet,
        p = P('head')  # a serpent rearing from the brow, hood spread
        tube(p, LEATHER, [(0, -0.42, 1.8), (0, -0.51, 1.88), (0, -0.52, 1.99), (0, -0.56, 2.07), (0, -0.63, 2.08), (0, -0.71, 2.04)], [0.045, 0.06, 0.085, 0.06, 0.055, 0.0], HEAD, sides=8, squash=(1, 0.6))
        done('head', p)
        gem('head', (0, -0.49, 1.76), 0.04, HEAD)
        pads(3, 0.185, sw=SWIRL, rim=EDGE_A)
        p = P('shoulders')  # a snake coiled over each pad, its head raised to the front
        for i in range(2): tube(p, SCALE, [S + V(0.02 + (0.115 - 0.045 * i) * math.sin(t) * 0.9, -(0.12 - 0.045 * i) * math.cos(t), 0.045 + 0.028 * i - 0.05 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 11)], [0.03] * 11, ua(), sides=6)
        tube(p, SCALE, [S + V(0.05, 0.02, 0.1), S + V(0.07, -0.07, 0.15), S + V(0.09, -0.16, 0.17), S + V(0.1, -0.22, 0.155), S + V(0.105, -0.29, 0.13)], [0.035, 0.04, 0.055, 0.05, 0.0], ua(), sides=8, squash=(1, 0.65))
        for q in (-1, 1): spike(p, S + V(0.1 + 0.02 * q, -0.235, 0.13), (0, -0.2, -1), 0.05, 0.01, ua(), sw=BONE, sides=4)
        done('shoulders', p, mirror=True)
        jerkin(CLOTH, front=SWIRL, back=PANEL, rim=EDGE_A, yoke=PANEL_D)
        flaps(SWIRL, EDGE_A, n=3, L=0.19, gap=12); belt(ACCENT, frame=METAL)
        gloves(cuff=SWIRL, rim=EDGE_A); leggings(thigh=SWIRL, knee=ACCENT, rim=EDGE_A); boots(cuff=SWIRL, rim=EDGE_A)

    # ═════════ 3 Tyranthide (Devilsaur Leather): ochre scaled hide banded in brown, fur, teeth ═════════
    elif c == 3:
        p = P('head')  # a cap of the beast's hide: its scaled crown, a plated brow, flaps over her ears
        sheet(p, SCALE, HEAD, HD(0.42, 0.45, [(2.05, 0.42), (1.98, 0.72), (1.88, 0.93), (1.76, 1.0)], 0, 360), ns=16, cap=2.1)
        sheet(p, SCALE, HEAD, HD(0.43, 0.44, [(1.78, 1.0), (1.6, 1.03), (1.42, 1.06)], 76, 284), ns=12, rim=EDGE_A, rim_w=0.03)
        sheet(p, PANEL_A, HEAD, HD(0.435, 0.475, [(1.84, 0.95), (1.79, 1.02, 0.02), (1.72, 1.03, 0.03)], -100, 100, keel=0.04), ns=12, rim=EDGE, rim_w=0.02)
        for k in range(9):  # a row of its teeth round the brow, a ridge of spines over the crown
            a = math.radians(-64 + 16 * k); L = 0.085 if k % 2 else 0.12
            spike(p, (0.435 * math.sin(a), HY - 0.5 * math.cos(a), 1.735), (math.sin(a) * 0.2, -math.cos(a) * 0.25, -1), L, 0.024, HEAD, sw=BONE, sides=5)
        for k in range(5): spike(p, (0, -0.3 + 0.13 * k, 2.02 + 0.06 * math.sin(math.pi * k / 4)), (0, 0.5, 1), 0.15 - 0.012 * abs(k - 2), 0.045, HEAD, sw=ACCENT, sides=4)
        done('head', p)
        pads(3, 0.2, sw=SCALE, rim=EDGE_A, crest=PANEL_A)
        p = P('shoulders'); tuft_ring(p, FUR, S + V(0.09, 0, -0.07), (0.5, 0, 1), FRONT, 0.2, 0.21, 0.15, 24, ua(), flare=0.55)
        for (y, L) in ((-0.1, 0.13), (0.0, 0.18), (0.1, 0.13)): tube(p, BONE, [S + V(0.06, y, 0.06), S + V(0.12, y * 1.1, 0.06 + L * 0.6), S + V(0.2, y * 1.2, 0.06 + L)], [0.038, 0.026, 0.0], ua(), sides=6)
        done('shoulders', p, mirror=True)
        jerkin(SCALE, front=SCALE, rim=EDGE_A, yoke=PANEL_A, waist=PANEL_A)
        p = P('chest')  # a string of teeth across the breast
        for k in range(7): a = math.radians(-42 + 14 * k); spike(p, (0.27 * math.sin(a), -0.31 * math.cos(a), 1.04 - 0.03 * math.cos(a * 2)), (0, -0.15, -1), 0.09, 0.02, CHEST, sw=BONE, sides=5)
        done('chest', p)
        flaps(SCALE, EDGE_A, n=3, L=0.2, gap=14); belt(PANEL_A)
        gloves(sw=ACCENT, cuff=SCALE, hand_=PANEL_A, rim=EDGE_A, fur=True); leggings(thigh=SCALE, knee=PANEL_A, rim=EDGE_A)
        boots(cuff=PANEL_A, rim=EDGE_A, fur=True, toe=PANEL_A)

    # ═════════ 4 Ossuary (Cadaverous Garb): black leather ribbed in grey, steel pauldrons, a red gem ═════════
    elif c == 4:
        hood(mantle=PANEL_D)
        brow(METAL, METAL, m=metal, h=0.022, z=1.8, a=55)
        gem('head', (0, -0.52, 1.83), (0.045, 0.028, 0.045), HEAD)
        pads(3, 0.19, sw=PANEL_D, rim=EDGE_A)
        p = P('shoulders', metal)  # a steel boss of lapping rings on each, a ridge of ribs standing off it
        ax = V(0.5, 0, 1); q = S + V(0.03, 0, 0.0)
        for i, r in enumerate((0.235, 0.18, 0.12)):
            sheet(p, PLATE, ua(), Sheet(q + ax.normalized() * 0.036 * i, ax, FRONT, r, r * 0.97, [(r * 0.4, 0.5), (r * 0.28, 0.82), (r * 0.02, 1.04)], 0, 360), ns=14, rim=METAL, rim_w=0.022, rim_h=0.012, cap=(r * 0.46 if i == 2 else None))
        done('shoulders', p, mirror=True)
        p = P('shoulders', metal)  # its edge drawn out in blunt steel points, front, side and back
        for y, dx, L in ((-0.15, 0.45, 0.2), (0.0, 1.0, 0.26), (0.15, 0.45, 0.2)): blade_geo(p, PLATE, S + V(0.12 * dx + 0.03, y, 0.05), V(dx, y * 5, 0.42), V(-y * 5, dx, 0), L, 0.22, t=0.07, bend=V(0, 0, 0.05), bones=ua(), profile=WEDGE)
        done('shoulders', p, mirror=True)
        jerkin(LEATHER_D, front=STRIPE, back=STRIPE, rim=EDGE_D, laced=False, open_=5, yoke=PANEL_D)
        p = P('chest', metal)  # a steel ring at the breast, straps running from it to the shoulders and the belt
        F = BD(0.3, 0.306, [(1.17, 0.76), (1.08, 0.88), (0.97, 0.98), (0.74, 1.0)], 0, 90)
        ring = [F.at(math.degrees(0.27 * math.cos(t)), *F.row_at(0.97 + 0.078 * math.sin(t)), 0.016) for t in np.linspace(0, 2 * math.pi, 17)]
        tube(p, METAL, ring, [0.013] * 17, CHEST, sides=6)
        for sx in (-1, 1): tube(p, PLATE, [F.at(sx * a, *F.row_at(z), 0.012) for a, z in ((11, 1.03), (24, 1.1), (36, 1.16))], [0.016] * 3, CHEST, sides=5, squash=(1, 0.6))
        tube(p, PLATE, [F.at(0, *F.row_at(z), 0.012) for z in (0.89, 0.81, 0.74)], [0.016] * 3, SPINE, sides=5, squash=(1, 0.6))
        done('chest', p)
        flaps(STRIPE, EDGE_D, n=3, L=0.2, gap=14); belt(STRAP, plate=PLATE)
        gem('chest', (0, -0.348, 0.67), (0.034, 0.02, 0.034), HIPS)
        gloves(cuff=STRIPE, rim=EDGE_A, hand_=PANEL_A); leggings(thigh=STRIPE, knee=PANEL_A, rim=EDGE_D); boots(cuff=PANEL_A, rim=EDGE_D)

    # ═════════ 5 Nightstitch (Shadowcraft, the Rogue's Tier 0): violet-grey, a dark hood and mask, green gems ═════════
    elif c == 5:
        hood(sw=ACCENT, hem=EDGE, top=2.1, tip=(0, 0.26), mantle=PANEL_A); mask(ACCENT, EDGE_D)
        pads(4, 0.205, sw=PANEL, rim=EDGE_D, crest=PANEL_A2)
        p = P('shoulders')  # a blade of hardened leather standing up behind each crest
        for (y, L) in ((0.03, 0.2), (0.11, 0.15)): blade_geo(p, PANEL_A2, S + V(0.05, y, 0.07), V(0.55, 0.35, 1), V(0, 1, 0), L, 0.11, t=0.03, bend=V(0.12, 0.02, 0) * 0.4, bones=ua())
        done('shoulders', p, mirror=True)
        gem('shoulders', S + V(0.06, -0.12, 0.075), 0.034, ua(), mirror=True)
        jerkin(LEATHER_D, front=PANEL, rim=EDGE_D, laced=False, open_=3, yoke=PANEL_A, waist=PANEL_A)
        p = P('chest', metal)  # three buckled straps down the breast
        for z in (0.94, 0.995): buckle(p, METAL, (0, -0.332, z), FRONT, UP, 0.032, 0.026, SPINE, t=0.008)
        done('chest', p)
        p = P('chest')
        for z in (0.94, 0.995): sheet(p, STRAP, SPINE, BD(0.316, 0.322, [(z + 0.02, 1.0), (z - 0.02, 1.0)], -54, 54), ns=12, thick=0.02)
        done('chest', p)
        gem('chest', (0, -0.3, 1.075), (0.04, 0.022, 0.04), CHEST)
        flaps(PANEL, EDGE_D, n=3, L=0.23, gap=12); belt()
        gloves(cuff=PANEL_A2, rim=EDGE_D, hand_=PANEL_A); leggings(knee=PANEL_A2, rim=EDGE_D); boots(sw=ACCENT, cuff=PANEL, rim=EDGE_D, toe=PANEL_A2)

    # ═════════ 6 Wildtracker (Beaststalker, the Hunter's Tier 0): gold-brown scale, a horned beast skull, white fur ═════════
    elif c == 6:
        hood(hem=EDGE, top=2.04, mantle=None)
        p = P('head')  # the beast's skull over her brow: a ridged snout, a toothed upper jaw, two great curved horns
        tube(p, BONE, [(0, -0.24, 2.0), (0, -0.4, 1.985), (0, -0.54, 1.93), (0, -0.66, 1.86), (0, -0.76, 1.8), (0, -0.79, 1.77)], [0.17, 0.2, 0.15, 0.105, 0.085, 0.03], HEAD, sides=9, squash=(1, 0.62))
        for sx in (1, -1):
            tube(p, BONE, [(0.05 * sx, -0.36, 2.08), (0.15 * sx, -0.47, 2.03), (0.2 * sx, -0.42, 1.95)], [0.03, 0.04, 0.02], HEAD, sides=5)  # (its brow)
            for k in range(3): spike(p, ((0.07 + 0.025 * k) * sx, -0.73 + 0.08 * k, 1.79 + 0.02 * k), (0.1 * sx, -0.1, -1), 0.11 - 0.025 * k, 0.018, HEAD, sw=BONE, sides=4)
            tube(p, ACCENT2, [(0.2 * sx, -0.2, 2.02), (0.36 * sx, -0.18, 2.12), (0.5 * sx, -0.1, 2.24), (0.58 * sx, 0.0, 2.38), (0.56 * sx, 0.1, 2.54)], [0.085, 0.07, 0.055, 0.035, 0.0], HEAD, sides=7)
        done('head', p)
        gem_eyes = P('head', glow) if glow else P('head')
        for sx in (1, -1): ball(gem_eyes, GEM, (0.115 * sx, -0.52, 1.985), (0.03, 0.02, 0.022), HEAD, rings=3, sides=5)
        done('head', gem_eyes)
        p = P('head'); tuft_ring(p, FUR, (HX, HY, 1.24), UP, FRONT, 0.36, 0.4, 0.17, 28, HEAD, a0=30, a1=330, flare=0.6); done('head', p)
        pads(3, 0.21, sw=SCALE, rim=EDGE_A, crest=PANEL_A2)
        p = P('shoulders')  # white fur under each, a horn curving up from it
        tuft_ring(p, FUR, S + V(0.08, 0, -0.07), (0.5, 0, 1), FRONT, 0.2, 0.21, 0.15, 24, ua(), flare=0.6)
        for (y, k) in ((-0.07, 1.0), (0.09, 0.72)): tube(p, BONE, [S + V(0.05, y, 0.06), S + V(0.16, y * 1.2, 0.06 + 0.16 * k), S + V(0.18, y * 1.3, 0.06 + 0.29 * k), S + V(0.13, y * 1.3, 0.06 + 0.4 * k)], [0.05 * k, 0.042 * k, 0.026 * k, 0.0], ua(), sides=7)
        done('shoulders', p, mirror=True)
        jerkin(SCALE, front=SCALE, back=SCALE, rim=EDGE_A, laced=False, open_=4, yoke=PANEL_A, waist=PANEL)
        gem('chest', (0, -0.31, 1.07), (0.045, 0.024, 0.045), CHEST)
        baldric(); flaps(SCALE, EDGE_A, n=3, L=0.21, gap=14); belt(STRAP, plate=PLATE)
        gloves(cuff=SCALE, rim=EDGE_A, hand_=PANEL_A2, fur=True); leggings(thigh=SCALE, knee=PANEL_A2, rim=EDGE_A); boots(cuff=PANEL, rim=EDGE, fur=True)

    # ═════════ 7 Feathermantle (Wildheart, the Druid's Tier 0): a violet robe, teal feather mantles and crest ═════════
    elif c == 7:
        brow(PANEL_A, EDGE_A, h=0.045)
        p = P('head')  # a crest of feathers rising from the band and sweeping back
        leaf_fan(p, LEAF, (0, -0.32, 1.84), [(x, 0.45 + abs(x) * 0.6, 1) for x in (-0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75)], 0.5, 0.075, HEAD, curl=0.12)
        done('head', p)
        p = P('head', metal); sheet(p, ACCENT2, HEAD, HD(0.42, 0.46, [(1.86, 0.98), (1.76, 1.03), (1.68, 0.98)], -13, 13, keel=0.02, kw=13), ns=4); done('head', p)
        gem('head', (0, -0.52, 1.77), (0.032, 0.02, 0.04), HEAD)
        pads(2, 0.18, sw=PANEL_A, rim=EDGE_A)
        p = P('shoulders')  # two tiers of feathers over each shoulder, a few standing behind
        for (q, L, r) in ((0.0, 0.27, 0.075), (0.07, 0.2, 0.06)):
            leaf_fan(p, LEAF, S + V(0.05 - q * 0.3, 0, 0.03 + q * 0.6), [(math.cos(a) * 1.0, math.sin(a) * 1.0, 0.35 + q * 3) for a in np.radians((-80, -48, -16, 16, 48, 80))], L, r, ua(), curl=0.45)
        leaf_fan(p, LEAF, S + V(0.0, 0.05, 0.05), [(0.15, 0.5, 1), (0.5, 0.35, 1), (0.8, 0.45, 0.9)], 0.34, 0.06, ua())
        done('shoulders', p, mirror=True)
        jerkin(CLOTH, front=PANEL, rim=EDGE_A, yoke=PANEL_A, waist=PANEL_A, ties=ACCENT2)
        p = P('chest'); skirt(p, CLOTH, front_cut=0.5, hem=PANEL_A); done('chest', p)
        p = P('chest'); w = {'hips': 1.0}
        sheet(p, PANEL_A, w, BD(0.34, 0.33, [(0.67, 0.98), (0.5, 1.06), (0.3, 1.16)], -24, 24), ns=5, thick=0.014, rim=EDGE, rim_w=0.02)  # a panel down the front, feathers hung either side
        for q in (-1, 1): leaf_fan(p, LEAF, (0.2 * q, -0.3, 0.64), [(0.1 * q, -0.12, -1), (0.35 * q, -0.1, -1)], 0.24, 0.045, HIPS)
        done('chest', p)
        belt(STRAP, plate=ACCENT2)
        gloves(sw=CLOTH, cuff=PANEL_A, rim=EDGE, hand_=PANEL); leggings(sw=CLOTH, thigh=None, knee=PANEL_A, strap=False); boots(sw=ACCENT, cuff=PANEL_A, rim=EDGE, toe=PANEL)

    # ── What the Tier 1 sets share ──
    def stand(m=None): p = P('shoulders', m); p.anchor = 'upperarm.l'; return p  # (a shoulder piece that stands beside the head: tier1kit.SHO)
    def lames(n, r, sw, rim, m=None, sleeve=LEATHER_D):
        for n_ in arms: sh('shoulders', n_, in_arm(0.0, 0.53), 0.009, sleeve, axis='x')
        p = P('shoulders', m)
        for i in range(n, 0, -1): sheet(p, sw, ua(), Sheet((S.x + 0.05 + 0.05 * i, 0, 1.1), (-1, 0, 0.12), (0, 0, 1), r - 0.012 * i, r * 0.92 - 0.012 * i, [(0.085, 0.92), (0.03, 1.0), (-0.035, 1.07)], -116, 116), ns=9, rim=rim, rim_w=0.02, rim_h=0.01)
        done('shoulders', p, mirror=True)

    # ═════════ 8 Nightslayer (the Rogue's Tier 1): a slit helm over a red scarf, steel ball pads, a fanged skull ═════════
    if c == 8:
        p = P('head', metal)  # a close steel skullcap, ridged to a spike, its brow come down to the eyes
        sheet(p, ART2, HEAD, HD(0.42, 0.465, [(2.05, 0.36), (1.99, 0.66), (1.89, 0.9), (1.76, 0.99)], 0, 360, keel=0.03), ns=18, cap=2.1)
        sheet(p, ART5, HEAD, HD(0.425, 0.44, [(1.8, 0.99), (1.6, 1.03), (1.42, 1.02), (1.3, 1.05), (1.2, 1.13)], 70, 290), ns=14, rim=METAL, rim_w=0.026)
        sheet(p, ART2, HEAD, HD(0.43, 0.475, [(1.88, 0.95), (1.8, 1.03, 0.02), (1.72, 1.06, 0.04)], -96, 96, keel=0.05, kw=50), ns=14, rim=METAL, top_rim=True, rim_w=0.018)
        great_horn(p, METAL, (0, HY - 0.41, 1.9), (0, -0.25, 1), 0.34, 0.052, HEAD, curl=(0, 0.6, 0.2), sides=6, n=5, squash=(0.65, 1))
        tube(p, METAL, [(0, HY - 0.3, 2.0), (0, HY, 2.1), (0, HY + 0.3, 2.0), (0, HY + 0.44, 1.78)], [0.014, 0.026, 0.026, 0.014], HEAD, sides=6)
        for q in (-1, 1):  # (cheek plates standing off the scarf, flared to a point beside the mouth)
            plaque(p, ART5, METAL, [(0.0, 0.0), (0.17, 0.05), (0.3, 0.2), (0.27, -0.13), (0.14, -0.24), (0.02, -0.2)] if q > 0 else [(0.0, 0.0), (-0.17, 0.05), (-0.3, 0.2), (-0.27, -0.13), (-0.14, -0.24), (-0.02, -0.2)],
                   (0.13 * q, HY - 0.53, 1.4), (1, 0.62 * q, 0), (0, 0.12, 1), HEAD, thick=0.035, rim_w=0.022, rim_h=0.01)
        done('head', p)
        mask(ACCENT, EDGE_A, lo=1.22, hi=1.58)
        lames(3, 0.19, ART1, METAL, sleeve=ART1)
        q = V(0.455, 0, 1.15); ax = V(0.5, 0, 1).normalized()
        p = stand(metal)  # a great steel ball on each shoulder, a jagged silver collar biting up round it
        R = 0.235; B_ = Sheet(q, ax, FRONT, R, R * 1.02, [(R * 0.95, 0.24), (R * 0.84, 0.52), (R * 0.62, 0.79), (R * 0.3, 0.96), (-R * 0.02, 1.0), (-R * 0.34, 0.93)], 0, 360)
        sheet(p, ART2, SHO, B_, ns=18, cap=R)
        C_ = Sheet(q, ax, FRONT, R * 1.07, R * 1.09, [(-R * 0.02, 1.0), (-R * 0.24, 1.02), (-R * 0.5, 0.98)], 0, 360); sheet(p, ART4, SHO, C_, ns=18, thick=0.03, rim=METAL, rim_w=0.03)
        jags(p, ART4, C_, -R * 0.06, [(a, 0.17 if i % 2 == 0 else 0.11) for i, a in enumerate(range(0, 360, 30))], 0.15, 0.13, SHO, d=(1, 0.1), t=0.035)
        jags(p, ART4, C_, -R * 0.46, [(a, 0.1) for a in range(20, 161, 28)], 0.1, 0.11, SHO, d=(-0.6, 1), t=0.035)
        done('shoulders', p, mirror=True)
        jerkin(LEATHER_D, front=PANEL, rim=METAL, laced=False, open_=3, waist=ART3)
        p = P('chest')  # the scarf's folds at the throat
        for z, r, t in ((1.235, 0.215, 0.05), (1.185, 0.245, 0.045)): tube(p, ACCENT, [V(r * math.sin(a), -r * 0.98 * math.cos(a) * (1 if math.cos(a) > 0 else 0.8), z - 0.03 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 17)], [t] * 17, CHEST, sides=7)
        done('chest', p)
        p = P('chest', metal)  # a fanged skull spread over the breast: wings of bone sweeping up from it, talons down
        F = BD(0.315, 0.325, [(1.17, 0.86), (1.05, 0.98), (0.9, 1.02), (0.7, 1.0)], -90, 90)
        for q_ in (-1, 1):
            for a0, z0, a1, z1, a2, z2, r in ((8, 1.03, 30, 1.09, 52, 1.17, 0.032), (10, 0.99, 34, 1.02, 60, 1.07, 0.027), (10, 0.95, 32, 0.94, 52, 0.96, 0.022)):
                tube(p, ART4, [F.at(q_ * a, *F.row_at(z), 0.012) for a, z in ((a0, z0), (a1, z1), (a2, z2))], [r, r * 0.85, 0.0], CHEST, sides=6)
            tube(p, ART4, [F.at(q_ * 7, *F.row_at(0.93), 0.015), F.at(q_ * 11, *F.row_at(0.86), 0.02), F.at(q_ * 7, *F.row_at(0.77), 0.015)], [0.026, 0.02, 0.0], SPINE, sides=6)
        tube(p, ART4, [F.at(0, *F.row_at(0.92), 0.02), F.at(0, *F.row_at(0.74), 0.02)], [0.026, 0.0], SPINE, sides=6)
        skull3(p, ART4, DARK, F.at(0, *F.row_at(1.0), 0.005), 1.4, CHEST, n=(0, -1, 0.06), jaw=False); done('chest', p)
        flaps(ART1, METAL, n=3, L=0.23, gap=12)
        p = P('chest', metal)  # a red belt gripped by silver teeth
        BL = BD(0.325, 0.315, [(0.725, 0.99), (0.67, 1.015), (0.615, 1.0)], 0, 360, back=0.254); sheet(p, ACCENT, HIPS, BL, ns=20, thick=0.03, rim=METAL, top_rim=True, rim_w=0.018)
        jags(p, ART4, BL, 0.72, [(a, 0.07) for a in range(-80, 81, 20)], 0.07, 0.075, HIPS, d=(-1, 0.18), t=0.025); jags(p, ART4, BL, 0.62, [(a, 0.055) for a in range(-70, 71, 20)], 0.055, 0.07, HIPS, d=(1, 0.18), t=0.025)
        emblem(p, ART5, BL, 0.67, 0, 0.075, 0.07, HIPS, METAL, out=0.03, pts=((0, -1), (0.8, -0.5), (1, 0.6), (0, 1), (-1, 0.6), (-0.8, -0.5))); done('chest', p)
        gloves(cuff=ART5, rim=METAL, hand_=PANEL_A2, knuckles=ART4, straps=1, flare=1.34)
        p = P('hands', metal); A = ARM(0.6, 0.13, [(0.0, 1.0), (0.1, 1.24)], 180); jags(p, ART4, Sheet((0.505, 0, 1.107), (-1, 0, 0), UP, 0.138, 0.138, [(0.0, 1.0), (0.02, 1.0)], 0, 360), 0.0, [(-40, 0.09), (0, 0.13), (40, 0.09)], 0.1, 0.1, la(), d=(1, 0.5), t=0.03); done('hands', p, mirror=True)
        leggings(thigh=ART1, knee=ART5, rim=METAL, strap=False); boots(cuff=ART5, rim=METAL, toe=ART5, laces=False, flare=1.3)

    # ═════════ 9 Giantstalker (the Hunter's Tier 1): a spiked steel helm, tall framed slabs, pale fur, a skull ═════════
    elif c == 9:
        p = P('head', metal)  # a steel helm swept to a spike, winged at the temples, cheeks and a nasal framing the face
        sheet(p, PLATE, HEAD, HD(0.42, 0.47, [(2.1, 0.26), (2.03, 0.56), (1.93, 0.84), (1.8, 1.0)], 0, 360, keel=0.04), ns=18, cap=2.2)
        great_horn(p, ACCENT, (0, HY, 2.12), (0, 0.0, 1), 0.34, 0.075, HEAD, sides=7, n=4, bands=((0.12, METAL, 1.3, 0.1),))
        BR = HD(0.43, 0.485, [(1.9, 0.95), (1.82, 1.03, 0.02), (1.74, 1.04, 0.04)], 0, 360, keel=0.04, kw=50); sheet(p, ART1, HEAD, BR, ns=20, rim=ACCENT, top_rim=True, rim_w=0.022)
        sheet(p, PLATE, HEAD, HD(0.43, 0.45, [(1.78, 1.0), (1.6, 1.04), (1.42, 1.04), (1.28, 1.1)], 92, 268), ns=12, rim=ACCENT, rim_w=0.026)
        for q in (-1, 1):
            sheet(p, PLATE, HEAD, HD(0.435, 0.475, [(1.76, 1.02), (1.56, 1.05), (1.38, 1.0), (1.26, 0.9)], *sorted((q * 46, q * 96))), ns=5, rim=ACCENT, rim_w=0.024)
            wing = [(0, -0.1), (0.1, -0.05), (0.2, 0.12), (0.22, 0.4), (0.1, 0.24), (0.09, 0.32), (0.0, 0.16)]
            plaque(p, PLATE, ACCENT, [(x * q, y) for x, y in wing], (0.42 * q, HY - 0.06, 1.8), (1, 0.35 * q, 0), (0, 0.1, 1), HEAD, thick=0.035, rim_w=0.024, rim_h=0.01)
        plaque(p, ART1, ACCENT, [(0, -0.3), (0.045, -0.2), (0.05, 0.05), (0.09, 0.14), (0, 0.24), (-0.09, 0.14), (-0.05, 0.05), (-0.045, -0.2)], (0, HY - 0.545, 1.78), (1, 0, 0), (0, 0.06, 1), HEAD, thick=0.035, rim_w=0.018, rim_h=0.009)
        done('head', p)
        lames(3, 0.19, ART1, ACCENT, m=metal, sleeve=CLOTH)
        q = V(0.44, 0, 1.12)
        p = stand(metal)  # stepped steel plates flaring out under a tall curved slab, framed in gold and riveted, leaning off the head
        for z, k in ((-0.03, 1.12), (0.05, 1.02)): sheet(p, ART1, SHO, Sheet(q + V(0.0, 0, z), (0.3, 0, 1), (1, 0, 0), 0.25 * k, 0.2 * k, [(0.07, 0.86), (0.02, 1.0), (-0.05, 1.14)], -118, 118), ns=12, rim=ACCENT, rim_w=0.028, rim_h=0.014)
        SL = Sheet(q + V(0.01, -0.02, 0.09), (0.36, -0.05, 1), (1, -0.5, 0), 0.29, 0.13, [(0.46, 1.06), (0.28, 0.94), (0.1, 0.92), (0.0, 1.0)], -78, 78); sheet(p, ART5, SHO, SL, ns=10, thick=0.045, rim=ACCENT, top_rim=True, rim_w=0.034, rim_h=0.018)
        for a in (-78, 0, 78): tube(p, ACCENT, [SL.at(a, *SL.row_at(z), 0.012) for z in (0.0, 0.14, 0.3, 0.46)] + [SL.at(a, 0.46, 1.06) + V(0.4, 0, 1).normalized() * 0.12], [0.02, 0.018, 0.022, 0.03, 0.0], SHO, sides=6)
        for a in (-62, -21, 21, 62): ball(p, ACCENT, SL.at(a, *SL.row_at(0.24), 0.02), (0.034, 0.034, 0.034), SHO, rings=4, sides=8)
        done('shoulders', p, mirror=True)
        jerkin(CLOTH, front=ACCENT2, back=PANEL_A2, rim=EDGE_A, laced=False, open_=3, waist=ART3)
        p = P('chest', metal)  # a corset of dark scrolled steel, a gold-edged breast band, a skull upon it
        F = BD(0.31, 0.318, [(1.14, 0.9), (1.05, 0.98), (0.9, 1.02), (0.7, 1.0)], -90, 90)
        sheet(p, ART1, CHEST, BD(0.305, 0.31, [(1.0, 0.99), (0.94, 1.02), (0.87, 1.0)], 0, 360, back=0.235), ns=18, rim=ACCENT, top_rim=True, rim_w=0.018)
        skull3(p, BONE, DARK, F.at(0, *F.row_at(1.0), 0.02), 1.3, CHEST, n=(0, -1, 0.05))
        for q_ in (-1, 1): great_horn(p, ACCENT, F.at(q_ * 14, *F.row_at(1.04), 0.02), (0.9 * q_, -0.1, 0.5), 0.16, 0.026, CHEST, curl=(-0.2 * q_, 0.4, 0.9), sides=6, n=4)
        done('chest', p)
        p = P('chest'); tuft_ring(p, FUR, (0, 0.0, 1.2), UP, FRONT, 0.25, 0.235, 0.13, 26, CHEST, flare=0.85); done('chest', p)
        p = P('chest')  # a kilt of pale hides, cut to points and crossed with gold, over the red
        T = lambda a, w_, L, k: plaque(p, ART2, EDGE_A, [(-w_, 0.05), (w_, 0.05), (w_ * 1.12, -L * 0.62), (0, -L), (-w_ * 1.12, -L * 0.62)], (0.325 * k * math.sin(math.radians(a)), -(0.33 if abs(a) < 90 else 0.2) * k * math.cos(math.radians(a)), 0.64),
                (math.cos(math.radians(a)), math.sin(math.radians(a)), 0), (-0.22 * math.sin(math.radians(a)), 0.22 * math.cos(math.radians(a)), 1), HIPS, thick=0.016, rim_w=0.018, rim_h=0.007)
        sheet(p, HEM, HIPS, BD(0.31, 0.3, [(0.68, 0.97), (0.55, 1.04), (0.45, 1.1)], 0, 360, back=0.25), ns=20, thick=0.012)
        for a in (-128, 128): T(a, 0.12, 0.24, 1.0)
        for a in (-84, 84): T(a, 0.13, 0.25, 1.02)
        for a in (-42, 42): T(a, 0.115, 0.29, 1.1)
        T(0, 0.1, 0.38, 1.08); done('chest', p)
        p = P('chest', metal); BL = BD(0.33, 0.325, [(0.72, 0.99), (0.67, 1.015), (0.62, 1.0)], 0, 360, back=0.256); sheet(p, ART1, HIPS, BL, ns=20, thick=0.03, rim=ACCENT, top_rim=True, rim_w=0.018)
        emblem(p, ART5, BL, 0.67, 0, 0.09, 0.08, HIPS, ACCENT, out=0.03, pts=((-1, -0.6), (0, -1), (1, -0.6), (1, 0.6), (0, 1), (-1, 0.6))); done('chest', p)
        gloves(cuff=ART1, rim=ACCENT, hand_=PANEL_A, knuckles=PLATE, straps=1, fur=True, flare=1.3)
        leggings(sw=CLOTH, thigh=ART2, knee=ART1, rim=EDGE_A, strap=False); boots(cuff=ART4, rim=EDGE_A, fur=True, toe=PANEL, laces=False, flare=1.18)

    # ═════════ 10 Cenarion (the Druid's Tier 1): branching antlers, shaggy leaf mantles, a scaled robe hemmed in diamonds ═════════
    elif c == 10:
        brow(ART4, EDGE, h=0.045)
        p = P('head')  # antlers of living wood, forked and forked again, out of a crown of leaves
        for sx in (1, -1):
            beam = [V(0.24 * sx, -0.14, 1.88), V(0.36 * sx, -0.13, 2.04), V(0.53 * sx, -0.08, 2.17), V(0.64 * sx, 0.0, 2.36), V(0.6 * sx, 0.05, 2.62)]
            tube(p, BONE, beam, [0.062, 0.05, 0.042, 0.032, 0.0], HEAD, sides=7)
            for (k, d, L, r) in ((1, (0.05 * sx, -0.45, 1), 0.27, 0.034), (2, (1.0 * sx, -0.25, 0.35), 0.26, 0.032), (2, (-0.1 * sx, 0.15, 1), 0.27, 0.03), (3, (0.8 * sx, 0.1, 0.75), 0.2, 0.024)):
                great_horn(p, BONE, beam[k], d, L, r, HEAD, curl=(-0.3 * sx, 0, 0.7), sides=6, n=4)
            leaf_fan(p, LEAF, beam[2], [(0.6 * sx, -0.6, 0.1), (-0.2 * sx, -0.5, -0.5)], 0.13, 0.036, HEAD, curl=0.3); leaf_fan(p, LEAF, beam[3], [(0.7 * sx, -0.4, -0.3)], 0.12, 0.034, HEAD, curl=0.3)
        for k in range(16):  # (the crown: leaves laid back over the band all round)
            a = math.radians(-168 + 22.5 * k); leaf_fan(p, LEAF, (0.41 * math.sin(a), HY - 0.44 * math.cos(a), 1.8), [(0.55 * math.sin(a) + 0.25 * math.cos(a), -0.55 * math.cos(a) + 0.25 * math.sin(a), 0.9)], 0.24 if k % 2 else 0.19, 0.055, HEAD, curl=0.25)
        done('head', p)
        lames(3, 0.17, ART4, EDGE, sleeve=ART2)
        q = V(0.44, 0, 1.15)
        p = stand()  # a mantle of leaves in shaggy tiers, longest at the edge
        dome(p, LEAF, q + V(-0.02, 0, -0.03), (0.19, 0.21, 0.15), SHO, axis=V(0.4, 0, 1), cover=0.5, rings=3, ns=10)
        for t_, (n_, r, z, L, w_, lift, dr) in enumerate(((13, 0.19, -0.03, 0.23, 0.062, -0.35, 0.35), (11, 0.145, 0.04, 0.22, 0.058, 0.1, 0.45), (8, 0.09, 0.1, 0.19, 0.052, 0.55, 0.5), (4, 0.03, 0.13, 0.17, 0.045, 1.3, 0.4))):
            for k in range(n_):
                a = 2 * math.pi * (k + 0.5 * (t_ % 2)) / n_; o = V(math.cos(a), 1.08 * math.sin(a), 0)
                if t_ == 0 and math.cos(a) < -0.75: continue
                leaf_fan(p, LEAF, q + V(o.x * r, o.y * r, z - 0.35 * o.x * r), [(o.x, o.y, lift)], L * (0.88 + 0.24 * ((k * 7 + t_ * 3) % 5) / 4), w_, SHO, curl=dr)
        done('shoulders', p, mirror=True)
        p = stand()  # twigs growing out through them
        for (d, L, r) in (((0.9, -0.35, 0.8), 0.42, 0.034), ((0.55, 0.45, 1.0), 0.46, 0.036), ((1.0, 0.2, 0.25), 0.36, 0.028)):
            pts = great_horn(p, BONE, q + V(0.02, d[1] * 0.12, 0.05), d, L, r, SHO, curl=(-0.1, 0, 0.7), sides=6, n=5)
            great_horn(p, BONE, pts[2], (d[0] * 0.3, d[1] - 0.5, 1), L * 0.4, r * 0.6, SHO, sides=5, n=3); great_horn(p, BONE, pts[3], (1, d[1] + 0.5, 0.3), L * 0.32, r * 0.5, SHO, sides=5, n=3)
        done('shoulders', p, mirror=True)
        jerkin(ART2, front=ART2, back=ART1, rim=EDGE_A, laced=True, open_=7, waist=ART4, ties=EDGE_A)
        p = P('chest')  # leaves at the collar
        for k in range(13): a = math.radians(-150 + 25 * k); leaf_fan(p, LEAF, (0.2 * math.sin(a), -0.2 * math.cos(a), 1.2), [(math.sin(a), -math.cos(a), -0.75)], 0.15 if k % 2 else 0.12, 0.042, CHEST, curl=0.3)
        done('chest', p)
        p = P('chest'); skirt(p, ART1, top=0.7, bottom=0.12, r_bot=(0.4, 0.38), ns=30, rings=5, fold=0.035, hem=ART3, hem_h=0.36); done('chest', p)  # (its hem a deep pale band of diamonds)
        p = P('chest')  # silver feathers and leaves hung from the belt
        for k in range(15):
            a = math.radians(-126 + 18 * k); e = (0.335 * math.sin(a), -(0.33 if math.cos(a) > 0 else 0.245) * math.cos(a), 0.65)
            leaf_fan(p, METAL if k % 2 else LEAF, e, [(0.3 * math.sin(a), -0.3 * math.cos(a), -1)], 0.25 if k % 2 else 0.21, 0.05 if k % 2 else 0.062, HIPS, curl=0.05)
        done('chest', p)
        belt(ART4, plate=ART5, tail=False, h=0.085)
        gloves(sw=ART1, cuff=ART4, rim=EDGE, hand_=ART5, straps=0, flare=1.3); leggings(sw=ART1, thigh=None, knee=None, strap=False); boots(sw=ART5, cuff=ART4, rim=EDGE, toe=ART5, laces=False)
        p = P('hands'); leaf_fan(p, LEAF, (0.53, 0, 1.24), [(-1, 0.5, 0.5), (-1, 0, 0.6), (-1, -0.5, 0.5)], 0.19, 0.05, la()); done('hands', p, mirror=True)

    # Her cape, in the set's own colours.
    own_cape(objs, 'chest', 'Rogue_Cape', CAPE, rig, matte, f'Leather_chest_{len(objs["chest"])}')  # (the game hides hers under it, gearLook.ts)
    return join_slots(objs, 'Leather')


def drop(c):  # the preview: her spare weapons gone
    return ['Knife', 'Knife_Offhand', '1H_Crossbow', 'Throwable']


# How far the human Rogue's body reaches round each bone (armourkit.py, reach): what a broader race's is measured against.
GIRTH_ROGUE = {'chest': (0.186, 0.226, 0.179), 'spine': (0.257, 0.254, 0.228), 'hips': (0.331, 0.274, 0.216), 'upperarm.l': (0.105,), 'lowerarm.l': (0.111,),
               'hand.l': (0.104,), 'upperleg.l': (0.085,), 'lowerleg.l': (0.096,)}
make_sets('leather', SRC, OUT, CLASSES, PAL, paint_atlas, build, drop, atlas=(1024, 512), shine=(0.35, 0.45),
          girth=('Rogue_Body', 'Rogue_ArmLeft', 'Rogue_LegLeft'), girth_ref=GIRTH_ROGUE)
