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
#    8 Shadowveil     (the Rogue's epic) after Nightslayer (Tier 1): black and blood red, a closed helm, a skull
#    9 Stormrunner's  (the Hunter's epic) after Giantstalker (Tier 1): steel scale, tall gold-framed slab pauldrons
#   10 Grovewarden    (the Druid's epic) after Cenarion (Tier 1): a bark robe, leafy mantles, antlers and leaves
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
from gnollkit import Part, V, tube, ball, swatch_uv, blade_geo
from armourkit import *
from platekit import Sheet, sheet, worn, value
from leatherkit import *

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
    dict(leather=0x26242c, accent=0x7c808a, accent2=0x4a4c56, cloth=0x2e2c34, fur=0x5a5660, metal=0xb4b8c0, scale=0x3a3842, leaf=0x6a8a3a, cape=0x2c2a34, glow=0xff3a2a), # Ossuary
    dict(leather=0x55505e, accent=0x2a2830, accent2=0x7a7488, cloth=0x3a3640, fur=0x6a6670, metal=0xa8a8b4, scale=0x55505e, leaf=0x6a8a3a, cape=0x2e2a38, glow=0x5aff7a), # Nightstitch
    dict(leather=0x8a6a26, accent=0x4e5a26, accent2=0xd0a440, cloth=0x6a5422, fur=0xeee8dc, metal=0xd0a440, scale=0x9a7a2c, leaf=0x6a8a3a, cape=0x4e5a26, glow=0x6aff8a), # Wildtracker
    dict(leather=0x5c3c7c, accent=0x221a28, accent2=0xd0a440, cloth=0x5c3c7c, fur=0x3a2a44, metal=0xd0a440, scale=0x5c3c7c, leaf=0x3a9a98, cape=0x2a6a70, glow=0x9af0ff), # Feathermantle
    dict(leather=0x1e1c22, accent=0xa81a22, accent2=0x50525c, cloth=0x26242a, fur=0x3a3640, metal=0x6a6c78, scale=0x1e1c22, leaf=0x6a8a3a, cape=0x7a141a, glow=0xff3030), # Shadowveil
    dict(leather=0x2a2426, accent=0xd0a440, accent2=0x8a1c1c, cloth=0x8a1c1c, fur=0x6a6460, metal=0xa8aeb8, scale=0x8e949e, leaf=0x6a8a3a, cape=0x7a1c1c, glow=None),     # Stormrunner's
    dict(leather=0x6e4c2e, accent=0xd8c8a0, accent2=0x8a6a48, cloth=0x6e4c2e, fur=0x5a4a32, metal=0xb09060, scale=0x6e4c2e, leaf=0x5a9e2a, cape=0x3e5a24, glow=None),     # Grovewarden
]
# Swatches (row, col) on the 8 x 4 atlas (leatherkit.py paints them): plain hide, the same dark, the accents', cloth, fur
LEATHER, LEATHER_D, ACCENT, CLOTH, FUR, STUD, METAL, DARK = (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)
SCALE, BONE, ACCENT2, SWIRL, BARK, LEAF, STRIPE = (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7)
# (a gem's, then the panels', stitched along their edge: of the hide, of the dark, of each accent, studded, of cloth; edges' piping)
GEM, PANEL, PANEL_D, PANEL_A, PANEL_A2, STUDDED, HEM, EDGE = (3, 5), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7)
EDGE_A, EDGE_D, PLATE, STRAP, CAPE = (3, 0), (3, 1), (3, 2), (3, 3), (3, 4)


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
        w = np.sin(u * math.pi * 6 + np.sin(v * math.pi * 4) * 1.6) * 0.5 + 0.5
        m = (np.abs(w - 0.5) < 0.09) * 1.0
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


HX, HY = 0.0, -0.03  # her head's centre (x, y)


def skirt(p, sw, top=0.7, bottom=0.14, r_top=(0.3, 0.29), r_bot=(0.38, 0.36), ns=30, rings=4, front_cut=0.0, hem=None):
    """A robe's skirt from the waist to the ankles: hung from the hips at the top, each side swinging more with its own
    thigh further down (so it follows her stride), in folds that deepen to a turned hem (swatch `hem`). front_cut opens a slit up the front (0: closed)."""
    verts, w, rs = [], [], []
    def ring_at(t, out=0.0, k_=1.0):
        z = top + (bottom - top) * t; ring = []
        rx, ry = r_top[0] + (r_bot[0] - r_top[0]) * t + out, r_top[1] + (r_bot[1] - r_top[1]) * t + out
        for k in range(ns):
            a = 2 * math.pi * k / ns; f = 1 + 0.055 * t * math.cos(a * ns / 5)
            x, y = rx * f * math.sin(a), min(-ry * f * math.cos(a), 0.235 + out * 0.5)  # (flat behind, under the cape)
            verts.append(V(x, y, z)); ring.append(len(verts) - 1)
            side = max(-1.0, min(1.0, x / 0.15)); hip = 1 - 0.75 * t
            w.append({'hips': hip, 'upperleg.l': (1 - hip) * (1 + side) / 2 + 1e-4, 'upperleg.r': (1 - hip) * (1 - side) / 2 + 1e-4})
        return ring
    rs = [ring_at(i / rings) for i in range(rings + 1)]
    faces, fuv = [], []
    def strip(A, B, s, v0, v1, open_):
        for k in range(ns):
            if open_ and k in (0, ns - 1): continue
            k2 = (k + 1) % ns
            faces.append((A[k], B[k], B[k2], A[k2]))
            u = (k * 3 / ns) % 1; u1 = u + 3 / ns  # (three times round, so its grain stays fine)
            fuv.append([swatch_uv(s, u, v0), swatch_uv(s, u, v1), swatch_uv(s, u1, v1), swatch_uv(s, u1, v0)])
    slit = lambda i: front_cut and i >= rings * (1 - front_cut)
    for i in range(rings): strip(rs[i], rs[i + 1], sw, 1 - i / rings, 1 - (i + 1) / rings, slit(i))
    if hem:  # (the hem: a raised band round the foot of it)
        A, B, C = ring_at(0.9, 0.006), ring_at(0.9, 0.018), ring_at(1.01, 0.018); D = ring_at(1.01, -0.008)
        for a, b, v0, v1 in ((A, B, 1, 0.9), (B, C, 0.9, 0.1), (C, D, 0.1, 0)): strip(a, b, hem, v0, v1, slit(rings - 1))
    p.add(verts, faces, fuv, w)


def leaf_fan(p, sw, at, dirs, length, width, bones, curl=0.0):
    """Leaves or feathers, fanned out from `at` along each direction in dirs, their tips drooping by `curl`."""
    for i, d in enumerate(dirs):
        d = V(*d).normalized(); L = length * (1 - 0.12 * (i % 2)); dn = V(0, 0, -curl * L)
        tube(p, sw, [V(*at), V(*at) + d * L * 0.35, V(*at) + d * L * 0.7 + dn * 0.4, V(*at) + d * L + dn], [width * 0.35, width, width * 0.8, 0.0], bones, sides=4, squash=(0.22, 1))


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
        foot_y = -0.075  # (the sole: a welt round the whole foot)
        verts, faces, uvs, w = [], [], [], []; n = 16
        for j, (z, k) in enumerate(((0.034, 1.0), (0.034, 1.09), (-0.004, 1.09), (-0.004, 0.6))):
            for i in range(n):
                a = 2 * math.pi * i / n; y_ = foot_y - 0.198 * k * math.cos(a)
                verts.append(V(LX + 0.108 * k * math.sin(a), y_, z)); w.append({'toes.l': 1.0} if y_ < -0.13 else ft())
                if j: b = (j - 1) * n; i2 = (i + 1) % n; faces.append((b + i, b + i2, b + n + i2, b + n + i)); uvs.append([swatch_uv(sole, i / n, 0.9), swatch_uv(sole, (i + 1) / n, 0.9), swatch_uv(sole, (i + 1) / n, 0.5), swatch_uv(sole, i / n, 0.5)])
        p.add(verts, faces, uvs, w)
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
        p = P('shoulders')
        for y in (-0.13, -0.045, 0.045, 0.13): tube(p, BONE, [S + V(0.0, y, 0.11), S + V(0.1, y * 1.15, 0.2), S + V(0.22, y * 1.25, 0.2), S + V(0.29, y * 1.3, 0.12)], [0.028, 0.026, 0.02, 0.0], ua(), sides=5)
        done('shoulders', p, mirror=True)
        jerkin(LEATHER_D, front=STRIPE, back=STRIPE, rim=EDGE_D, laced=False, open_=5, yoke=PANEL_D)
        p = P('chest')  # ribs of bone sewn down the breast, a spine between them
        for i in range(4):
            z = 1.0 - 0.062 * i; F = BD(0.3, 0.306, [(1.17, 0.76), (1.08, 0.88), (0.97, 0.98), (0.74, 1.0)], 0, 90)
            for s in (-1, 1): tube(p, BONE, [F.at(s * a, *F.row_at(z - 0.03 * math.sin(math.radians(a * 2))), 0.012) for a in (6, 24, 44, 62)], [0.017, 0.02, 0.016, 0.004], SPINE, sides=5)
            ball(p, BONE, F.at(0, *F.row_at(z), 0.012), (0.024, 0.02, 0.026), SPINE, rings=3, sides=6)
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

    # ═════════ 8 Shadowveil (Nightslayer, the Rogue's Tier 1): black and blood red, a closed helm, a skull ═════════
    elif c == 8:
        p = P('head')  # a closed helm of black leather plates: a skull cap, a red crest, a visor to a ridge, a neck guard
        sheet(p, LEATHER, HEAD, HD(0.43, 0.48, [(2.05, 0.42), (1.98, 0.72), (1.88, 0.92), (1.78, 0.98)], 0, 360), ns=16, cap=2.1)
        sheet(p, PANEL, HEAD, HD(0.43, 0.44, [(1.84, 0.98), (1.6, 1.03), (1.42, 1.04), (1.24, 1.1)], 84, 276), ns=12, rim=EDGE_A, rim_w=0.03)
        sheet(p, PANEL_A2, HEAD, HD(0.44, 0.5, [(1.9, 0.94), (1.83, 1.01), (1.75, 1.05)], -98, 98, keel=0.05), ns=12, rim=EDGE_A, rim_w=0.022)
        sheet(p, PANEL_A, HEAD, HD(0.44, 0.5, [(1.68, 1.03), (1.55, 1.05, 0.03), (1.4, 0.98, 0.02), (1.25, 0.86)], -96, 96, keel=0.09, kw=50), ns=12, rim=EDGE_D, top_rim=True, rim_w=0.024)
        sheet(p, DARK, HEAD, HD(0.41, 0.47, [(1.84, 1.0), (1.6, 1.02), (1.3, 0.9)], -98, 98), ns=8)
        for q in (-1, 0, 1): tube(p, PANEL_A if q == 0 else EDGE_A, [(0.16 * q, HY - 0.42 + 0.06 * abs(q), 1.93), (0.17 * q, HY - 0.2, 2.07 - 0.03 * abs(q)), (0.17 * q, HY + 0.1, 2.12 - 0.05 * abs(q)), (0.15 * q, HY + 0.36, 1.98)], [0.02, 0.04 if q == 0 else 0.022, 0.05 if q == 0 else 0.022, 0.012], HEAD, sides=6, squash=(0.6, 1))
        done('head', p)
        gem('head', (0.14, -0.505, 1.715), (0.05, 0.02, 0.018), HEAD, mirror=True)  # red eyes in the slit
        pads(4, 0.215, sw=PANEL, rim=EDGE_A, top=PANEL_A2, crest=PANEL)
        p = P('shoulders')  # hooked blades of bone off the crest
        for (y, k) in ((-0.11, 0.8), (0.0, 1.0), (0.11, 0.8)): tube(p, SPIKE, [S + V(0.05, y, 0.06), S + V(0.13, y * 1.15, 0.06 + 0.12 * k), S + V(0.24, y * 1.3, 0.06 + 0.17 * k), S + V(0.32, y * 1.4, 0.06 + 0.13 * k)], [0.036 * k, 0.032 * k, 0.02 * k, 0.0], ua(), sides=5)
        done('shoulders', p, mirror=True)
        jerkin(LEATHER_D, front=PANEL, rim=EDGE_A, laced=False, open_=3, yoke=PANEL_A2, waist=PANEL_A)
        p = P('chest')  # the skull on the breast: a brow, cheeks, a row of teeth
        ball(p, BONE, (0, -0.315, 1.0), (0.082, 0.045, 0.072), CHEST, rings=5, sides=10)
        box(p, BONE, (0, -0.33, 0.925), (0.045, 0.022, 0.03), CHEST, taper=1.25)
        for q in (-1, 1): tube(p, BONE, [(0.01 * q, -0.362, 1.012), (0.045 * q, -0.358, 1.025), (0.078 * q, -0.335, 1.005)], [0.013, 0.015, 0.01], CHEST, sides=5)
        for q in (-1, 1): ball(p, DARK, (0.034 * q, -0.352, 0.992), (0.021, 0.014, 0.019), CHEST, rings=3, sides=6)
        ball(p, DARK, (0, -0.36, 0.962), (0.009, 0.01, 0.014), CHEST, rings=3, sides=4)
        for k in range(4): box(p, DARK, (-0.027 + 0.018 * k, -0.353, 0.915), (0.0025, 0.003, 0.018), CHEST)
        done('chest', p)
        flaps(PANEL, EDGE_A, n=3, L=0.22, gap=12); belt()
        gloves(cuff=PANEL, rim=EDGE_A, hand_=PANEL_A2, knuckles=PANEL_A); leggings(knee=PANEL_A2, rim=EDGE_A); boots(cuff=PANEL, rim=EDGE_A, toe=PANEL_A2)

    # ═════════ 9 Stormrunner's (Giantstalker, the Hunter's Tier 1): steel scale, tall gold-framed slab pauldrons ═════════
    elif c == 9:
        p = P('head', metal)  # a steel cap of lapping plates, a gold rim and nasal, a gold ridge
        sheet(p, PLATE, HEAD, HD(0.43, 0.48, [(2.1, 0.4), (2.02, 0.7), (1.92, 0.91), (1.82, 0.99)], 0, 360), ns=16, cap=2.15)
        sheet(p, PLATE, HEAD, HD(0.44, 0.49, [(1.86, 0.98), (1.78, 1.02), (1.7, 1.03)], 0, 360, keel=0.03), ns=18, rim=ACCENT, top_rim=True, rim_w=0.022)
        sheet(p, ACCENT, HEAD, HD(0.44, 0.49, [(1.8, 1.0, 0.03), (1.6, 1.0, 0.03), (1.5, 0.97, 0.025)], -7, 7, keel=0.03, kw=14), ns=2, thick=0.02)
        for q in (-1, 1): sheet(p, PLATE, HEAD, HD(0.44, 0.48, [(1.72, 1.02), (1.5, 1.03), (1.34, 0.96)], *sorted((q * 58, q * 104))), ns=5, rim=ACCENT, rim_w=0.022)
        tube(p, ACCENT, [(0, HY - 0.46, 1.9), (0, HY - 0.3, 2.07), (0, HY, 2.17), (0, HY + 0.3, 2.07), (0, HY + 0.44, 1.9)], [0.02, 0.032, 0.036, 0.032, 0.02], HEAD, sides=6, squash=(0.7, 1))
        done('head', p)
        p = P('head'); sheet(p, SCALE, HEAD, HD(0.42, 0.43, [(1.72, 1.01), (1.5, 1.02), (1.34, 1.02), (1.2, 1.1)], 66, 294), ns=14, rim=EDGE_A, rim_w=0.022); done('head', p)
        pads(3, 0.2, sw=SCALE, rim=EDGE_A)
        p = P('shoulders', metal)  # a tall slab of steel stood on each shoulder: two lapping plates in a gold frame, riveted
        for (z0, h, w, x) in ((-0.01, 0.17, 0.19, 0.12), (0.13, 0.17, 0.165, 0.105)):
            sheet(p, PLATE, ua(), Sheet(S + V(x - 0.2, 0, z0), (0.12, 0, 1), (1, 0, 0), w * 1.12, 0.21, [(h, 0.92), (h * 0.5, 1.0), (0, 1.04)], -58, 58, keel=0.02, kw=40), ns=8, thick=0.03, rim=ACCENT, top_rim=True, rim_w=0.024, rim_h=0.014)
        for q in (-1, 1): ball(p, ACCENT, S + V(0.045, 0.15 * q, 0.3), (0.03, 0.03, 0.03), ua(), rings=4, sides=7)
        spike(p, S + V(0.12, 0, 0.29), (0.1, 0, 1), 0.13, 0.04, ua(), sw=ACCENT, sides=6)
        done('shoulders', p, mirror=True)
        jerkin(SCALE, front=SCALE, back=SCALE, rim=EDGE_A, laced=False, open_=4, yoke=PANEL, waist=PANEL)
        p = P('chest', metal)  # a gold-edged steel plate on the breast
        sheet(p, PLATE, CHEST, BD(0.325, 0.33, [(1.05, 0.94), (0.98, 1.0), (0.875, 1.0)], -50, 50, keel=0.025, kw=30), ns=6, rim=ACCENT, top_rim=True, rim_w=0.018); done('chest', p)
        p = P('chest'); sheet(p, HEM, HIPS, BD(0.325, 0.31, [(0.67, 0.98), (0.52, 1.08), (0.36, 1.17)], -20, 20), ns=5, thick=0.012); done('chest', p)  # a red cloth between the scales
        flaps(SCALE, EDGE_A, n=3, L=0.22, gap=22); belt(STRAP, plate=ACCENT)
        gloves(cuff=SCALE, rim=EDGE_A, hand_=PANEL_A); leggings(thigh=SCALE, knee=ACCENT, rim=EDGE_A); boots(cuff=PANEL_A2, rim=EDGE_A)

    # ═════════ 10 Grovewarden (Cenarion, the Druid's Tier 1): a bark robe, leafy mantles, antlers and leaves ═════════
    elif c == 10:
        brow(BARK, EDGE_A, h=0.04)
        p = P('head')  # antlers: a beam each side, three tines off it
        for sx in (1, -1):
            beam = [(0.28 * sx, -0.1, 1.86), (0.42 * sx, -0.05, 2.08), (0.52 * sx, 0.05, 2.34), (0.56 * sx, 0.12, 2.56)]
            tube(p, BONE, beam, [0.055, 0.045, 0.034, 0.0], HEAD, sides=7)
            tube(p, ACCENT2, [(0.25 * sx, -0.11, 1.8), (0.29 * sx, -0.1, 1.88)], [0.075, 0.066], HEAD, sides=7)
            for (a, d) in ((1, (0.1 * sx, -0.5, 1)), (2, (0.5 * sx, -0.2, 1)), (2, (-0.2 * sx, 0.3, 1))):
                o = V(*beam[a]); dd = V(*d).normalized()
                tube(p, BONE, [o, o + dd * 0.12, o + dd * 0.22], [0.03, 0.021, 0.0], HEAD, sides=5)
        leaf_fan(p, LEAF, (0, -0.42, 1.8), [(x, -0.35, 1 - abs(x) * 0.5) for x in (-1.1, -0.7, -0.35, 0, 0.35, 0.7, 1.1)], 0.22, 0.06, HEAD, curl=0.1)
        done('head', p)
        pads(2, 0.185, sw=BARK, rim=EDGE_D)
        p = P('shoulders')  # a mantle of leaves spilling over each shoulder in tiers, roots curling up behind
        for (q, L, r) in ((0.0, 0.26, 0.08), (0.06, 0.21, 0.07), (0.11, 0.15, 0.055)):
            leaf_fan(p, LEAF, S + V(0.05 - q * 0.3, 0, 0.03 + q * 0.6), [(math.cos(a), math.sin(a), 0.4 + q * 5) for a in np.radians(np.array((-84, -50, -16, 18, 52, 86)) + q * 250)], L, r, ua(), curl=0.5)
        for (y, k) in ((0.1, 1.0), (-0.04, 0.75)): tube(p, ACCENT2, [S + V(0.0, y, 0.05), S + V(0.08, y * 1.4, 0.05 + 0.16 * k), S + V(0.02, y * 1.8, 0.05 + 0.28 * k), S + V(-0.05, y * 1.9, 0.05 + 0.27 * k)], [0.034, 0.028, 0.018, 0.0], ua(), sides=6)
        done('shoulders', p, mirror=True)
        jerkin(BARK, front=BARK, rim=EDGE_A, yoke=PANEL_A2, waist=PANEL_D, ties=EDGE_A)
        p = P('chest'); leaf_fan(p, LEAF, (0, -0.255, 1.13), [(x, -0.45, -0.5 - 0.5 * (1 - abs(x))) for x in (-1, -0.5, 0, 0.5, 1)], 0.14, 0.04, CHEST); done('chest', p)
        p = P('chest'); skirt(p, BARK, hem=PANEL_A); done('chest', p)
        p = P('chest')  # leaves hanging from the belt all round
        for k in range(11): a = math.radians(-125 + 25 * k); leaf_fan(p, LEAF, (0.33 * math.sin(a), -(0.31 if math.cos(a) > 0 else 0.24) * math.cos(a), 0.66), [(0.25 * math.sin(a), -0.25 * math.cos(a), -1)], 0.23 if k % 2 else 0.18, 0.055, HIPS)
        done('chest', p)
        belt(STRAP, plate=ACCENT2)
        gloves(cuff=BARK, rim=EDGE_A, hand_=PANEL); leggings(sw=BARK, thigh=None, knee=PANEL_A2, strap=False); boots(cuff=PANEL, rim=EDGE_A, toe=PANEL_D)
        p = P('hands'); leaf_fan(p, LEAF, (0.6, 0, 1.225), [(-1, 0.45, 0.4), (-1, 0, 0.5), (-1, -0.45, 0.4)], 0.17, 0.045, la()); done('hands', p, mirror=True)

    # Her cape, in the set's own colours.
    # (hers hangs whole on the chest's bone; the game hides it under this one, gearLook.ts)
    sh('chest', 'Rogue_Cape', lambda q: True, 0.0, CAPE)
    cape, M = objs['chest'][-1], rig.matrix_world.inverted() @ bpy.data.objects['Rogue_Cape'].matrix_world
    cape.data.transform(M); cape.parent = rig; cape.parent_type = 'OBJECT'; cape.matrix_parent_inverse.identity(); cape.matrix_basis.identity()
    zs = [v.co.z for v in cape.data.vertices]; xs = [v.co.x for v in cape.data.vertices]; uv = cape.data.uv_layers.active.data
    for l in cape.data.loops:
        p = cape.data.vertices[l.vertex_index].co
        uv[l.index].uv = swatch_uv(CAPE, (p.x - min(xs)) / (max(xs) - min(xs)), (p.z - min(zs)) / (max(zs) - min(zs)))
    cape.vertex_groups.clear(); cape.vertex_groups.new(name='chest').add(range(len(cape.data.vertices)), 1.0, 'REPLACE')
    return join_slots(objs, 'Leather')


def drop(c):  # the preview: her spare weapons gone
    return ['Knife', 'Knife_Offhand', '1H_Crossbow', 'Throwable']


# How far the human Rogue's body reaches round each bone (armourkit.py, reach): what a broader race's is measured against.
GIRTH_ROGUE = {'chest': (0.186, 0.226, 0.179), 'spine': (0.257, 0.254, 0.228), 'hips': (0.331, 0.274, 0.216), 'upperarm.l': (0.105,), 'lowerarm.l': (0.111,),
               'hand.l': (0.104,), 'upperleg.l': (0.085,), 'lowerleg.l': (0.096,)}
make_sets('leather', SRC, OUT, CLASSES, PAL, paint_atlas, build, drop, atlas=(1024, 512), shine=(0.35, 0.45),
          girth=('Rogue_Body', 'Rogue_ArmLeft', 'Rogue_LegLeft'), girth_ref=GIRTH_ROGUE)
