# The Knight's plate: nine sets, each after one of World of Warcraft's best-remembered armour sets (our own names and
# models, capturing each one's silhouette, colours and motifs; docs/mechanics.md, Gear looks):
#
#   0 Recruit's        (1-5)   the starting padded gambeson
#   1 Greenforged      (6-10)  after Green Iron: green scale and plate edged in gold, a closed green helm
#   2 Crimson Vigil    (11-15) after the Scarlet Crusade's chain: red armour, a white tabard with a red flame
#   3 Highguard        (16-20) after Imperial Plate: white-silver plate, swept blue pauldrons and boots, a blue crest
#   4 Gravebone        (21-25) after Deathbone Guardian: blackened violet plate, ribbed, a hood-helm's ember slit
#   5 Iron Vow         (26-30, the Warrior's own) after Valor (Tier 0): gunmetal and heavy gold, green gems, gold wings
#   6 Sunforged        (26-30, the Paladin's own) after Lightforge (Tier 0): gold plate over crimson, a gold crown
#   7 Might            (the Warrior's Tier 1) violet gunmetal laced with gold and blue diamonds, jagged discs and horns
#   8 Lawbringer       (the Paladin's Tier 1) gold over quilted white, a faced helm between two great crescents, winged pads
#
# Each set: a helm, pauldrons, a chest piece, gauntlets, leggings and sabatons, skinned to the Knight's rig (worn over
# his own body, which the game still recolours underneath).
#
#   python scripts/blender/plate.py <knight.glb> <out dir> [set ...]
#
# <knight.glb> is the Knight the game draws (mobs/knight/knight.glb on the `models` branch, or a race's
# mobs/knight_<race>). Writes, per set N:
#   <out>/plate_N.glb   only the armour (objects Plate_<slot>, skinned to the rig's bone names): what the game loads
#   <out>/plate_N_preview.glb   the Knight wearing it, every clip kept (for scripts/blender/render.py)
#   <out>/plate_N.png   its atlas
# Pieces fitted to the body are shells of his own mesh (so they bend as he does); the rest are low-poly parts on one bone.
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import Part, V, tube, ball, blade_geo, WEDGE
from armourkit import *
from platekit import Sheet, sheet, worn, edged, engraved, rolled, value
from tier1kit import *
from leatherkit import own_cape, woven

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
SETS = 14
CLASSES = [int(a) for a in args[2:]] or list(range(SETS))


# ── The sets' palettes ────────────────────────────────────────────────────────────────────────────────────────────
# metal, its trim, an accent (a second metal), leather, cloth, a second cloth, the chainmail's metal, the gems' and
# glow's colour (None: no glow), and what the tabard swatch shows.
PAL = [
    dict(metal=0x8a7866, trim=0x8c6c3c, accent=0x6b4428, leather=0x6b4428, cloth=0x8c7a58, cloth2=0x8c7a58, mail=0x7a6e62, glow=None, emblem=None),  # Recruit's
    dict(metal=0x2f6e34, trim=0xc89a3c, accent=0x245a2a, leather=0x4a3220, cloth=0x2c5a30, cloth2=0x2c5a30, mail=0x3a8040, glow=None, emblem=None),  # Greenforged
    dict(metal=0xa8262a, trim=0xd8b050, accent=0x7a1a1e, leather=0x4a2a1c, cloth=0xece6da, cloth2=0xb0242a, mail=0x9a8a88, glow=None, emblem='flame'),  # Crimson Vigil
    dict(metal=0xdadde4, trim=0xc89a40, accent=0x2a5ac0, leather=0x3a2a20, cloth=0x2a5ac0, cloth2=0xdadde4, mail=0xb8bcc4, glow=None, emblem=None),  # Highguard
    dict(metal=0x33343e, trim=0x6e7f90, accent=0x24252e, leather=0x2a2226, cloth=0x2e2428, cloth2=0xa0401c, mail=0x3e4450, glow=0xfff2dc, emblem=None),  # Gravebone
    dict(metal=0x5c6068, trim=0xd4a43c, accent=0x40444c, leather=0x3a2a20, cloth=0x3a4a3a, cloth2=0x3a4a3a, mail=0x6a6e76, glow=0x4cff6a, emblem=None),  # Iron Vow
    dict(metal=0xdcae3c, trim=0xf4dc8a, accent=0xb88a28, leather=0x4a2a1c, cloth=0x9a1a26, cloth2=0x7a1420, mail=0xc8a050, glow=0xffd860, emblem='sun'),  # Sunforged
    dict(metal=0x454860, trim=0xa88a44, accent=0x34373f, leather=0x2a2224, cloth=0x2f6f9c, cloth2=0x23252f, mail=0x4a4e60, glow=0x4aa8e8, emblem=None),  # Might
    dict(metal=0xe0a62c, trim=0xf0c860, accent=0xd4d8e2, leather=0x8a5a24, cloth=0xc9ccd8, cloth2=0xe2b442, mail=0xc4c8d4, glow=0xfff0b0, emblem=None),  # Lawbringer
    # The plain (green) plate, each after one of WoW's green suits, and one more famous blue:
    dict(metal=0x7464b4, trim=0x1f8290, accent=0x5a48a0, leather=0x1c4a56, cloth=0x3a3070, cloth2=0x3a3070, mail=0x6a5cb0, glow=None, emblem=None, art='outrunner'),  # Outrunner's
    dict(metal=0x85829a, trim=0x5c5a74, accent=0x4e3e8e, leather=0x5c3a20, cloth=0x2c2a36, cloth2=0x4a4860, mail=0x6a6880, glow=None, emblem=None, art='mithril'),  # Heavy Mithril
    dict(metal=0x3c3a5c, trim=0x6a98b4, accent=0x5e90ae, leather=0x2a2430, cloth=0x26243a, cloth2=0x26243a, mail=0x4a5070, glow=None, emblem=None, art='ornate'),  # Ornate Mithril
    dict(metal=0x1f5664, trim=0x9cb4c4, accent=0x173c4c, leather=0x2a2c34, cloth=0x1c2a34, cloth2=0x1c2a34, mail=0x4a5660, glow=None, emblem=None, art='warleader'),  # Warleader's
    dict(metal=0xc2c8d6, trim=0x7c86a0, accent=0x2f6fd0, leather=0x23262e, cloth=0x2a2c34, cloth2=0x2f6fd0, mail=0xb4b8c4, glow=None, emblem=None, art='gladiator'),  # Savage Gladiator
]
# Swatches (row, col) on the 8 x 4 atlas
METAL, METAL_D, TRIM, LEATHER, CLOTH, MAIL, QUILT, DARK = (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)
SPIKE, BONE, CLOTH2, SCALE, TABARD, RIBS, GEM, ACCENT = (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7)
ART1, ART2, ART3, ART4, ART5, ART6, SILVER = (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (2, 6)  # (the Tier 1 sets' own patterns)
# (the sheets', platekit.py: a riveted one, one of the second metal, an engraved one, a helm's, a visor's, a rolled rim's)
SHEET, SHEET2, ENGRAVED, HELM, VISOR, RIM = (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5)

def paint_atlas(p):
    """Hand-painted swatches: light from above (each swatch's v runs up the piece), a bright rim along its top edge."""
    def shaded(c, lo=0.62, hi=1.18, rim=0.9):
        c = hexc(c)
        def fn(u, v):
            k = lo + (hi - lo) * v
            k = k + 0.25 * np.clip((v - rim) / (1 - rim), 0, 1)  # (the rim catches the light)
            return c[None, None] * k
        return fn
    metal, trim, accent = p['metal'], p['trim'], p['accent']
    K.paint(METAL, worn(metal, 11))
    K.paint(METAL_D, worn(metal, 12, 0.32, 0.6, 0.5))
    K.paint(TRIM, worn(trim, 13, 0.62, 1.22, 0.5))
    K.paint(ACCENT, worn(accent, 14))
    K.paint(LEATHER, worn(p['leather'], 15, 0.6, 1.05, 0.8))
    K.paint(SHEET, edged(worn(metal, 21), rivets=9))
    K.paint(SHEET2, edged(worn(accent, 22), rivets=9))
    K.paint(ENGRAVED, edged(engraved(worn(metal, 23, wear=0.5), trim, p.get('work', 'flutes')), rivets=0))
    K.paint(HELM, edged(worn(metal, 24), seams=(0.25, 0.75), under=0.02))
    def breaths(u, v):  # a visor: rows of breath holes either side of the ridge
        out = np.array(edged(worn(metal, 25))(u, v))
        x = np.abs(u - 0.5)
        for i in range(4):
            on = (np.abs(x - 0.09 - 0.05 * i) < 0.012) & (np.abs(v - 0.42) < 0.17 - 0.025 * i)
            lit = (np.abs(x - 0.108 - 0.05 * i) < 0.007) & (np.abs(v - 0.42) < 0.17 - 0.025 * i)
            out = np.where(on, 0.03, np.where(lit, out * 1.5, out))
        return out
    K.paint(VISOR, breaths)
    K.paint(RIM, rolled(trim, beads=p.get('beads', 0)))
    K.paint(CLOTH, shaded(p['cloth'], 0.7, 1.1))
    K.paint(CLOTH2, shaded(p['cloth2'], 0.7, 1.1))
    K.paint(DARK, lambda u, v: hexc(0x141216)[None, None] * (0.8 + 0.2 * v))
    K.paint(SPIKE, shaded(0xd8d8dc if p['glow'] is None else 0xece8e2, 0.6, 1.3, 0.7))
    K.paint(BONE, shaded(0xe6dcc0, 0.65, 1.15))
    K.paint(GEM, shaded(p['glow'] or 0x58d0ff, 0.7, 1.3, 0.6))
    # Chainmail: rows of little rings (dark gaps, light tops), drawn at the swatch's scale.
    m = hexc(p['mail'])
    def mail(u, v):
        x, y = u * 18, v * 16
        x = x + 0.5 * (np.floor(y) % 2)
        d = np.hypot((x % 1) - 0.5, ((y % 1) - 0.5) * 1.1)
        ring = np.exp(-((d - 0.34) / 0.13) ** 2)
        return m[None, None] * (0.3 + 1.0 * ring * (0.75 + 0.5 * (y % 1))) * (0.8 + 0.3 * v)
    K.paint(MAIL, mail)
    # Scales: overlapping rounded plates of the metal, each lit at its lower edge, gold-tipped where the trim is gold.
    sm, st = hexc(p['metal']), hexc(p['trim'])
    def scale(u, v):
        x, y = u * 14, v * 9
        # (each scale hangs over the row below: its round lower lip lit, a dark line under it)
        def row(n):
            fx = ((x + 0.5 * (n % 2)) % 1.0) - 0.5; fy = y - n  # (0 at its lip's lowest, 1 where the row above laps it)
            return fx, fy - 0.45 * (1 - np.sqrt(np.clip(1 - (2 * fx) ** 2, 0, 1)))
        n = np.floor(y); fx, d = row(n); below = d < 0
        fx2, d2 = row(n - 1)
        d = np.where(below, d2, d)
        k = 1.12 - 0.62 * np.clip(d, 0, 1.2) - 0.35 * np.exp(-(np.where(below, d2 - 1, 1) / 0.1) ** 2)
        lip = np.exp(-((d - 0.1) / 0.07) ** 2); ink = np.exp(-(d / 0.045) ** 2)
        return (sm[None, None] * k * (1 - lip * 0.6) + st[None, None] * lip * 0.75) * (1 - 0.6 * ink)
    K.paint(SCALE, scale)
    # Quilting: a padded gambeson's diamond stitching.
    q = hexc(p['cloth'])
    def quilt(u, v):
        a, b = (u * 6 + v * 8) % 1.0, (u * 6 - v * 8) % 1.0
        seam = np.minimum(np.minimum(a, 1 - a), np.minimum(b, 1 - b))
        return q[None, None] * (0.6 + 0.5 * np.clip(seam * 6, 0, 1)) * (0.8 + 0.3 * v)
    K.paint(QUILT, quilt)
    # Ribs: a dark breastplate sculpted as a ribcage, the ribs a lighter bone-grey.
    rb, rt = hexc(p['metal']), hexc(p['trim'])
    def ribs(u, v):
        y = v * 7; f = y % 1.0
        rib = np.clip(1 - np.abs(f - 0.5) * 4, 0, 1) * (np.abs(u - 0.5) > 0.06)
        return rb[None, None] * (0.55 + 0.35 * v) * (1 - rib) + rt[None, None] * rib * (0.8 + 0.3 * f)
    K.paint(RIBS, ribs)
    # The tabard: its field in the cloth, a border in the trim, the emblem in the second cloth.
    tf, tb, te = hexc(p['cloth']), hexc(p['trim']), hexc(p['cloth2'])
    def tabard(u, v):
        x, y = (u - 0.5) * 2, (v - 0.55) * 2
        out = tf[None, None] * (0.85 + 0.2 * v)
        border = (np.abs(x) > 0.82) | (v < 0.08)
        if p['emblem'] == 'flame':  # a flame of five tongues (tier1kit.py)
            mark = mark_crusade(x / 0.62, (y - 0.12) / 0.62)
        elif p['emblem'] == 'sun':  # a sunburst: a disc and its rays
            r = np.sqrt(x * x + y * y); a = np.arctan2(y, x)
            mark = (r < 0.32) | ((r < 0.72) & (np.cos(a * 8) > 0.55))
        else:
            mark = np.zeros_like(x, dtype=bool)
        out = np.where(mark, te[None, None] * (0.9 + 0.2 * v), out)
        return np.where(border, tb[None, None] * (0.9 + 0.2 * v), out)
    K.paint(TABARD, tabard)
    for sw, fn in ART.get(p.get('art', p['glow']), {}).items(): K.paint(sw, fn)


# The Tier 1 sets' patterns, by their glow's colour (tier1kit.py).
_m, _s, _g, _b = 0x3c3f55, 0xb4b9c8, 0xb8974a, 0x3a86b8
_w, _y, _d = 0xd0d4de, 0xe6ac30, 0xa8741a
ART = {
    0x4aa8e8: {SPIKE: worn(_s, 71, 0.62, 1.25), SILVER: edged(worn(_s, 72)),
               ART1: edge_line(lattice(worn(_m, 73), _g, _b, nx=3, ny=1.5, w=0.075, every=2), _s, ((0.93, 0.05), (0.05, 0.04))),   # the breast: gold lattice, blue diamonds
               ART2: edge_line(lattice(worn(_m, 74), _s, _b, nx=4, ny=0.55, w=0.06, every=2, phase=0.25), _g, ((0.08, 0.06), (0.92, 0.06))),   # bands of diamonds
               ART3: edge_line(edged(worn(_b, 75, 0.5, 1.05)), _s, ((0.08, 0.035),)),      # blue enamel
               ART4: studs(edged(worn(_m, 76)), _s, n=7, y=0.3),
               ART6: cape_cloth(woven(0x26283a, 77, folds=3), _g, mark_diamonds)},
    0xfff0b0: {SPIKE: worn(_y, 81, 0.62, 1.25), SILVER: edged(worn(_w, 82)),
               ART1: chevrons(worn(_w, 83, wear=0.5), (_y, _y, _d), n=3, w=0.12, slope=0.42, reps=1, lo=0.05, hi=0.95),   # white crossed with gold chevrons
               ART2: quilted(_w, 4, 3),
               ART3: edge_line(chevrons(worn(_y, 85), (0xf6e0a0, _d), n=4, w=0.09, slope=0.5, reps=1), _d, ((0.5, 0.012),)),   # a feathered gold blade
               ART4: edged(engraved(worn(_w, 86, wear=0.5), _y, 'flutes')), METAL: worn(_y, 87, wear=0.3), SHEET: edged(worn(_y, 88, wear=0.3), rivets=9), HELM: edged(worn(_y, 89, wear=0.3), under=0.02),
               ART6: cape_cloth(woven(0xc6cad8, 90, folds=3), _d, mark_sun)},
    'outrunner': {ART1: studs(worn(0x7a7c88, 91, 0.6, 1.2), 0xc8ccd6, n=6, y=0.5, r=0.12), SILVER: rolled(0x8a8c98), ART3: edge_line(woven(0x1f8290, 93), 0x0c3a44, ((0.06, 0.05), (0.94, 0.05)))},
    'mithril': {ART1: worn(0x34333f, 91, 0.55, 1.2), ART3: worn(0x5c3a20, 93, 0.55, 1.1, 0.9)},
    'ornate': {ART1: worn(0x201e2a, 91, 0.6, 1.3), SILVER: rolled(0xd8a43a), ART2: edged(worn(0x6e9ebc, 92))},
    'warleader': {ART1: edged(worn(0xa8bccb, 91)), ART2: worn(0x123240, 92, 0.6, 1.2)},
    'gladiator': {ART1: edged(worn(0x2c2f3a, 91), rivets=9), ART2: woven(0x3a8ae0, 92), SILVER: rolled(0x4a5064)},
}


# ── The sets ──────────────────────────────────────────────────────────────────────────────────────────────────────
def build(c, rig, mats):
    metal, matte = mats['metal'], mats['matte']
    glow = mats.get('glow')
    objs = {s: [] for s in SLOTS}
    def P(slot, m=None): return Part(f'Plate_{slot}_{len(objs[slot])}', m or metal)
    def done(slot, part, mirror=False): lay(objs, slot, part, mirror)
    def sh(slot, src, keep, off, sw, m, axis='z'):
        objs[slot].append(shell(src, keep, off, sw, m, f'Plate_{slot}_{len(objs[slot])}', axis=axis))
    def both(slot, keep, off, sw, m, arms=False):
        for n in (('Knight_ArmLeft', 'Knight_ArmRight') if arms else ('Knight_LegLeft', 'Knight_LegRight')):
            sh(slot, n, keep, off, sw, m, axis='x' if arms else 'z')

    torso = lambda lo, hi: (lambda p: lo <= p.z <= hi)
    in_arm = lambda lo, hi: (lambda p: lo <= abs(p.x) <= hi)
    in_leg = lambda lo, hi: (lambda p: lo <= p.z <= hi)
    hx, hy = HELM_C
    S = SHOULDER

    def horn(p, sw, at, d, length, r, bones, curl=(0, 0, 0.6), sides=6):
        """A curved horn or spike: out along d, bending towards curl, tapering to a point."""
        at, d, cu = V(*at), V(*d).normalized(), V(*curl)
        pts = [at - d * 0.01]; dd = d.copy()
        for k in range(1, 5):
            dd = (dd + cu * 0.35).normalized(); pts.append(pts[-1] + dd * length / 4)
        tube(p, sw, pts, [r, r * 0.85, r * 0.62, r * 0.36, 0], bones, sides=sides)

    UP, FRONT = (0, 0, 1), (0, -1, 0)
    SH = lambda *a, **k: Sheet((hx, hy, 0), UP, FRONT, *a, **k)  # (a sheet round the head)

    def helm(visor='slit', keel=0.08, comb=None, brow=None):
        """A helm of sheets: the skull, a brow plate, cheeks or a visor (a level eye 'slit', or a 'T' down to the
        breath) that comes to a ridge, a jaw plate and a flared neck guard, with the dark inside showing in the gaps.
        visor None: an open face between cheek plates."""
        p = P('head')
        sheet(p, HELM, HEAD, SH(0.44, 0.49, [(2.14, 0.34), (2.06, 0.68), (1.95, 0.9), (1.86, 0.98)], 0, 360), ns=16, cap=2.18)
        sheet(p, SHEET, HEAD, SH(0.44, 0.47, [(1.92, 0.97), (1.8, 1.02), (1.58, 1.04)], 80, 280), ns=10)
        sheet(p, brow or SHEET, HEAD, SH(0.455, 0.51, [(1.97, 0.94), (1.9, 1.02), (1.79, 1.06)], -100, 100, keel=0.04), ns=12, rim=RIM, rim_w=0.035)
        sheet(p, SHEET, HEAD, SH(0.44, 0.44, [(1.64, 1.04), (1.44, 1.03), (1.32, 1.09), (1.22, 1.18)], 78, 282), ns=10, rim=RIM, rim_w=0.035)
        if visor is None:
            for q in (-1, 1): sheet(p, SHEET, HEAD, SH(0.455, 0.5, [(1.82, 1.02), (1.62, 1.04), (1.42, 1.02), (1.3, 0.94)], *sorted((q * 42, q * 98))), ns=4, rim=RIM, rim_w=0.035)
        else:
            lower = [(1.7, 1.03), (1.58, 1.07, 0.03), (1.46, 1.04, 0.02), (1.38, 0.99)]
            if visor == 'T':
                for q in (-1, 1): sheet(p, VISOR, HEAD, SH(0.455, 0.52, [(1.7, 1.03), (1.56, 1.07), (1.42, 1.02), (1.34, 0.97)], *sorted((q * 7, q * 96)), keel=keel * 1.3, kw=50), ns=7, rim=RIM)
            else: sheet(p, VISOR, HEAD, SH(0.455, 0.52, lower, -96, 96, keel=keel * 1.3, kw=50), ns=12, rim=RIM, top_rim=True, rim_w=0.028)
            sheet(p, SHEET, HEAD, SH(0.44, 0.5, [(1.42, 0.98), (1.32, 0.94), (1.24, 0.9)], -96, 96, keel=keel * 0.5, kw=60), ns=10, rim=RIM)
        if comb: tube(p, comb, [(0, hy - 0.5, 1.94), (0, hy - 0.36, 2.09), (0, hy - 0.1, 2.19), (0, hy + 0.12, 2.18), (0, hy + 0.34, 2.06), (0, hy + 0.46, 1.86)], [0.03, 0.045, 0.05, 0.05, 0.045, 0.02], HEAD, sides=6, squash=(0.6, 1), v0=0.2, v1=0.6)
        done('head', p)
        if visor is not None:
            p = P('head', matte); sheet(p, DARK, HEAD, SH(0.42, 0.48, [(1.86, 1.0), (1.6, 1.02), (1.3, 0.92)], -98, 98), ns=8); done('head', p)
        p = P('head')  # the visor's pivots
        tube(p, TRIM, [(0.45, hy, 1.72), (0.5, hy, 1.72), (0.515, hy, 1.72)], [0.065, 0.06, 0.03], HEAD, sides=8)
        done('head', p, mirror=True)

    def pauldrons(n, r, top=None, sw=None, ns=9):
        """A shoulder cap and n - 1 sheets lapping down the upper arm, each with its rim, and a guard at the neck."""
        sw = sw or SHEET
        p = P('shoulders')
        ax = V(0.42, 0, 1)
        for i in range(n - 1, 0, -1):  # (the sheets down the arm: hoops over its top, flaring out)
            x = S.x + 0.035 + r * 0.12 + 0.05 * i; k = 0.12 + (r - 0.12) * (0.62 - 0.14 * i)
            sheet(p, sw, ua(), Sheet((x, 0, 1.1), (-1, 0, 0.12), (0, 0, 1), k, k * 0.9, [(0.085, 0.92), (0.03, 1.0), (-0.035, 1.05)], -112, 112), ns=ns, rim=RIM, rim_w=0.024)
        sheet(p, top or sw, ua(), Sheet(S + V(0.04, 0, -0.03), ax, (0, -1, 0), r, r * 0.95, [(r * 0.62, 0.34), (r * 0.55, 0.62), (r * 0.36, 0.88), (r * 0.08, 1.03), (-r * 0.16, 1.08)], 0, 360), ns=ns + 5, rim=RIM, rim_w=0.034, rim_h=0.018, cap=r * 0.66)
        if n > 2:  # (a second sheet riveted over the crown of it)
            q = r * 0.74
            sheet(p, HELM, ua(), Sheet(S + V(0.04, 0, -0.03) + ax.normalized() * r * 0.42, ax, (0, -1, 0), q, q * 0.95, [(q * 0.42, 0.3), (q * 0.37, 0.6), (q * 0.26, 0.86), (q * 0.1, 1.02)], 0, 360), ns=ns + 3, rim=RIM, rim_w=0.022, cap=q * 0.44)
        done('shoulders', p, mirror=True)

    def torso_plates(under=None, breast=None, hoops=3, tassets=2, tasset_sw=None, gap=8):
        """The body: an underlayer (the shell), a gorget, a breastplate and backplate, waist hoops lapping up under
        them, and tassets hanging from the belt over the thighs (`gap`: how far from the middle they start, degrees)."""
        sh('chest', 'Knight_Body', torso(0.42, 1.27), 0.02, under, matte if under in (MAIL, CLOTH, QUILT) else metal)
        p = P('chest')
        sheet(p, SHEET, CHEST, Sheet((0, 0.01, 0), UP, FRONT, 0.235, 0.225, [(1.3, 0.92), (1.22, 1.0), (1.17, 1.16)], 0, 360), ns=14, rim=RIM, rim_w=0.022)
        if breast: sheet(p, breast, CHEST, Sheet((0, 0, 0), UP, FRONT, 0.29, 0.285, [(1.2, 0.8), (1.13, 0.98), (1.04, 1.09), (0.95, 1.08), (0.86, 0.98)], -82, 82, keel=0.035, kw=50), ns=14, rim=RIM, top_rim=True)
        sheet(p, SHEET, CHEST, Sheet((0, 0, 0), UP, (0, 1, 0), 0.29, 0.215, [(1.12, 0.86), (1.03, 0.98), (0.86, 1.06)], -84, 84), ns=8, rim=RIM, rim_h=0.008)
        done('chest', p)
        p = P('chest')
        for i in range(hoops):
            z = 0.9 - 0.065 * i
            sheet(p, SHEET, {'spine': 0.7, 'hips': 0.3} if i else {'chest': 0.4, 'spine': 0.6}, Sheet((0, 0, 0), UP, FRONT, 0.29, 0.295, [(z, 0.95 + 0.02 * i), (z - 0.095, 1.03 + 0.025 * i)], 0, 360, keel=0.02, kw=40, back=0.232 + 0.004 * i), ns=16, thick=0.02)
        for q in ((-1, 1) if tassets else ()):
            for a0, a1, L in ((gap, 62, 0.27), (66, 122, 0.23), (126, 172, 0.2))[:tassets]:
                sheet(p, tasset_sw or SHEET, HIPS, Sheet((0, 0, 0), UP, FRONT, 0.305, 0.315, [(0.69, 1.0), (0.6, 1.08), (0.69 - L, 1.22)], *sorted((q * a0, q * a1)), back=0.245), ns=4, rim=RIM)
        done('chest', p)

    def arms(cuff=0.15, under=METAL_D, vambrace=None, spikes=0):
        """Elbow cops, forearm guards of two lapping sheets, a hand plate and knuckles over the gauntlet's shell."""
        both('hands', in_arm(0.5, 0.98), 0.012, under, matte if under == MAIL else metal, arms=True)
        p = P('hands')
        X = lambda x, front=(0, 0, 1): dict(c=(x, 0.0, 1.107), za=(-1, 0, 0), front=front)
        def hoop(sw, x, r, rows, a=130, ns=9, w=None, **k): sheet(p, sw, w or la(), Sheet(X(x)['c'], (-1, 0, 0), (0, 0, 1), r, r, rows, -a, a), ns=ns, **k)
        hoop(SHEET, 0.47, 0.125, [(0.055, 0.84), (0.02, 1.02), (-0.02, 1.05), (-0.05, 0.96)], a=125, rim=RIM, rim_w=0.02)          # the elbow
        spike(p, (0.475, 0, 1.225), (0, 0, 1), 0.07, 0.05, la(), sw=TRIM, sides=6)
        hoop(vambrace or SHEET, 0.62, cuff * 0.86, [(-0.085, 0.92), (0.0, 1.0), (0.1, 1.2)], a=180, ns=12, rim=RIM, rim_w=0.028)     # the forearm, flared to the elbow
        hoop(SHEET, 0.77, 0.118, [(0.06, 0.92), (0.0, 1.02), (-0.045, 1.0)], a=95, ns=7, w=hand(), rim=RIM, rim_w=0.018)             # the back of the hand
        hoop(SHEET, 0.85, 0.118, [(0.045, 0.94), (-0.04, 1.02)], a=85, ns=7, w=hand())                                              # the knuckles
        for k in range(spikes): spike(p, WRIST + V(-0.16 + 0.05 * k, -0.02, cuff * 0.95), (0, -0.2, 1), 0.13, 0.03, la())
        done('hands', p, mirror=True)

    def legs(under=METAL_D, knee=None, greave=None, spike_len=0.0, flare=None):
        """Thigh plates, a winged knee cop, a ridged greave and a sabaton of lapping sheets over the toes."""
        both('legs', in_leg(0.22, 0.53), 0.012, under, matte if under in (MAIL, CLOTH) else metal)
        lx, F = 0.171, dict(front=FRONT)
        L = lambda c, rx, ry, rows, a, **k: Sheet(c, UP, FRONT, rx, ry, rows, -a, a, **k)
        p = P('legs')
        sheet(p, SHEET, ul(), L((lx, 0, 0), 0.098, 0.1, [(0.5, 0.92), (0.42, 1.04), (0.33, 1.0)], 100, keel=0.015), ns=8, rim=RIM, rim_w=0.02)
        sheet(p, knee or SHEET, ll(), L((lx, 0, 0), 0.1, 0.108, [(0.36, 0.8), (0.32, 1.06, 0.02), (0.27, 1.08, 0.03), (0.225, 0.9)], 88, keel=0.03, kw=60), ns=8, rim=RIM, top_rim=True, rim_w=0.016)
        dome(p, knee or TRIM, (lx + 0.108, -0.01, 0.295), (0.055, 0.055, 0.03), ll(), axis=V(1, -0.2, 0), cover=0.5, rings=2, ns=8, side=V(0, 0, 1))
        if spike_len: spike(p, (lx, -0.13, 0.295), (0, -1, 0.35), spike_len, 0.04, ll())
        done('legs', p, mirror=True)
        both('feet', in_leg(-1, 0.24), 0.012, METAL_D, metal)
        p = P('feet')
        g = greave or SHEET; w = (flare or 0.13) / 0.115
        sheet(p, g, ll(), L((lx, 0, 0), 0.104, 0.113, [(0.215, w), (0.17, 1.0), (0.1, 1.0), (0.08, 1.04)], 115, keel=0.03, kw=50), ns=10, rim=RIM, top_rim=True, rim_w=0.018)
        fx = lambda y: (lx, y, 0.02)
        for y, k, h in ((-0.29, 0.86, 0.085), (-0.235, 1.0, 0.105), (-0.17, 1.06, 0.13), (-0.1, 1.08, 0.16)):  # (toe to instep: each laps the one before it)
            b = {'toes.l': 1.0} if y < -0.2 else ft()
            sheet(p, g, b, Sheet(fx(y), (0, 1, 0), UP, 0.105 * k, h, [(0.05, 1.0), (-0.035, 1.05)], -92, 92), ns=7, thick=0.016)
        tube(p, g, [(lx, -0.3, 0.035), (lx, -0.36, 0.035), (lx, -0.41, 0.025)], [0.07, 0.05, 0.0], {'toes.l': 1.0}, sides=6, squash=(1.1, 0.7))
        done('feet', p, mirror=True)

    def bells(sw, r):
        """A great cuff belling out below each knee, over the boot."""
        p = P('feet')
        sheet(p, sw, ll(), Sheet((0.171, -0.005, 0), UP, FRONT, r * 0.88, r, [(0.3, 0.7), (0.285, 0.94), (0.24, 1.03), (0.17, 0.98), (0.09, 0.78)], 0, 360), ns=12, thick=0.02, rim=RIM, top_rim=True, rim_w=0.022)
        done('feet', p, mirror=True)

    def belt(sw, h=0.06, buckle=None, gem=False):
        p = P('waist'); sheet(p, RIM if sw == TRIM else sw, HIPS, Sheet((0, 0, 0), UP, FRONT, 0.325, 0.335, [(0.68 + h / 2, 1.0), (0.68, 1.03), (0.68 - h / 2, 1.0)], 0, 360, back=0.25), ns=16)
        if buckle: box(p, buckle, (0, -0.35, 0.68), (0.06, 0.02, h * 0.75), HIPS); box(p, METAL_D, (0, -0.366, 0.68), (0.038, 0.012, h * 0.42), HIPS)
        done('waist', p)
        if gem and glow:
            p = P('waist', glow); ball(p, GEM, (0, -0.38, 0.68), (0.036, 0.025, 0.036), HIPS, rings=3, sides=6); done('waist', p)

    def gem(slot, at, r, bones, mirror=False):
        if not glow: return
        p = P(slot, glow); ball(p, GEM, at, r, bones, rings=3, sides=6); done(slot, p, mirror=mirror)

    # ═════════ 0 Recruit's: a padded arming cap, leather caps, a quilted gambeson, wraps, trousers, boots ═════════
    if c == 0:
        p = P('head', matte)
        ring_stack(p, LEATHER, hx, hy, [(1.66, 0.42, 0.47, 0.41), (1.86, 0.415, 0.47, 0.41), (2.0, 0.375, 0.43, 0.37), (2.09, 0.28, 0.32, 0.27)], HEAD, cap=2.15)
        done('head', p)
        p = P('head', matte); box(p, LEATHER, (0.4, -0.02, 1.52), (0.03, 0.15, 0.17), HEAD, taper=1.1); done('head', p, mirror=True)
        p = P('head', matte); band(p, TRIM, (hx, hy, 1.67), 0.425, 0.465, 0.05, HEAD); done('head', p)
        p = P('shoulders', matte); dome(p, LEATHER, S + V(0.02, 0, -0.05), (0.16, 0.15, 0.09), ua(), cover=0.5, side=V(1, 0, 0), axis=V(0.35, 0, 1)); done('shoulders', p, mirror=True)
        sh('chest', 'Knight_Body', torso(0.5, 1.27), 0.022, QUILT, matte)
        p = P('waist', matte); band(p, LEATHER, (0, -0.005, 0.68), 0.318, 0.328, 0.055, HIPS, ns=16); done('waist', p)
        p = P('waist'); box(p, TRIM, (0, -0.335, 0.68), (0.045, 0.018, 0.04), HIPS); box(p, DARK, (0, -0.35, 0.68), (0.026, 0.01, 0.021), HIPS); done('waist', p)
        p = P('wrists', matte)  # strips of hide wound round the forearm
        for i in range(3): sheet(p, LEATHER, la(), Sheet((0.545 + 0.052 * i, 0, 1.107), (-1, 0, 0), (0.25 * (-1) ** i, 0, 1), 0.12, 0.12, [(-0.03, 0.97), (0.03, 1.05)], 0, 360), ns=12, thick=0.014)
        done('wrists', p, mirror=True)
        both('hands', in_arm(0.6, 0.98), 0.012, LEATHER, matte, arms=True)
        both('legs', in_leg(0.22, 0.53), 0.01, CLOTH, matte)
        p = P('legs', matte); dome(p, LEATHER, KNEE + V(0, -0.08, 0), (0.08, 0.06, 0.07), ll(), axis=V(0, -1, 0), cover=0.5); done('legs', p, mirror=True)
        both('feet', in_leg(-1, 0.22), 0.012, LEATHER, matte)
        p = P('feet', matte); band(p, LEATHER, ANKLE + V(0, -0.03, 0.06), 0.11, 0.13, 0.05, ll()); done('feet', p, mirror=True)

    # ═════════ 1 Greenforged (Green Iron): green scale edged in gold, a closed green helm, small gold spikes ═════════
    elif c == 1:
        helm(visor='T', keel=0.08)
        p = P('head')  # (WoW's Green Iron Helm: a pale horn drooping from each temple)
        tube(p, BONE, [(0.42, hy, 1.8), (0.58, hy - 0.02, 1.86), (0.74, hy - 0.05, 1.83), (0.86, hy - 0.08, 1.71), (0.92, hy - 0.1, 1.54)], [0.1, 0.095, 0.075, 0.045, 0.0], HEAD, sides=8)
        done('head', p, mirror=True)
        pauldrons(2, 0.2)
        p = P('shoulders')
        spike(p, S + V(0.03, 0, 0.13), (0.3, 0, 1), 0.16, 0.035, ua(), sw=TRIM)
        spike(p, S + V(0.14, 0, 0.09), (0.9, 0, 0.6), 0.12, 0.03, ua(), sw=TRIM)
        done('shoulders', p, mirror=True)
        torso_plates(under=SCALE, breast=None, hoops=0, tassets=2)
        p = P('chest'); sheet(p, SHEET, CHEST, Sheet((0, 0, 0), UP, FRONT, 0.29, 0.29, [(1.19, 0.8), (1.1, 0.98), (1.0, 1.02), (0.93, 1.0)], -62, 62, keel=0.03), ns=10, rim=RIM, top_rim=True); done('chest', p)
        belt(TRIM, buckle=METAL)
        arms(cuff=0.13, under=SCALE)
        legs(under=SCALE)

    # ═════════ 2 Crimson Vigil (the Scarlet Crusade): red armour, a white tabard with a red flame, gold rings ═════════
    elif c == 2:
        helm(visor=None, comb=TRIM)
        p = P('head', matte)
        ring_stack(p, MAIL, hx, hy, [(1.22, 0.37, 0.4, 0.37), (1.34, 0.42, 0.45, 0.42), (1.44, 0.43, 0.47, 0.42)], HEAD, skip=lambda k, i: k in (0, 1, 11))
        done('head', p)
        pauldrons(3, 0.21)
        torso_plates(under=MAIL, breast=SHEET, hoops=1, tassets=2, gap=30)
        p = P('chest', matte)  # the tabard, front and back, to below the belt
        for y, w in ((-1, 1), (1, 1)):
            sheet(p, TABARD, {'chest': 0.5, 'spine': 0.5}, Sheet((0, 0, 0), UP, (0, y, 0), 0.34, 0.35, [(1.17, 0.86), (1.1, 0.97), (1.0, 1.05), (0.8, 1.02), (0.66, 1.06), (0.46, 1.12)], -56, 56, keel=0.02), ns=10, thick=0.012)
        done('chest', p)
        p = P('chest')  # the belt with its gold rings
        sheet(p, LEATHER, HIPS, Sheet((0, 0, 0), UP, FRONT, 0.372, 0.392, [(0.72, 0.99), (0.68, 1.02), (0.64, 1.0)], 0, 360, back=0.262), ns=18, rim=RIM, top_rim=True, rim_w=0.014)
        for x in (-0.13, 0.0, 0.13): tube(p, TRIM, [(x + 0.04 * math.cos(t), -0.408 + abs(x) * 0.25, 0.68 + 0.036 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 9)], [0.013] * 9, HIPS, sides=5)
        done('chest', p)
        arms(cuff=0.16, under=MAIL)
        legs(under=MAIL, flare=0.155)
        bells(SHEET, 0.17)  # the big flared boots

    # ═════════ 3 Highguard (Imperial Plate): white-silver, swept blue pauldrons and boots, a blue crest ═════════
    elif c == 3:
        helm(visor='T', keel=0.14, comb=None)
        p = P('head', matte)  # the crest: a blue fan brow to nape
        tube(p, ACCENT, [(0, -0.42, 2.0), (0, -0.25, 2.28), (0, 0.05, 2.42), (0, 0.35, 2.36), (0, 0.55, 2.12)], [0.05, 0.08, 0.09, 0.07, 0.0], HEAD, sides=6, squash=(0.45, 1))
        done('head', p)
        p = P('head')  # little swept fins at the temples
        for j in range(2): tube(p, ACCENT, [(0.44, -0.05 + 0.1 * j, 1.9 - 0.08 * j), (0.52, 0.1 + 0.1 * j, 2.08 - 0.06 * j), (0.56, 0.3 + 0.08 * j, 2.24 - 0.08 * j)], [0.05, 0.04, 0.0], HEAD, sides=4, squash=(0.4, 1))
        done('head', p, mirror=True)
        pauldrons(2, 0.2, sw=SHEET2)
        p = P('shoulders')  # great six-sided slabs of blue, one over the other, standing wide and rising to their outer edge
        ax = V(0.24, 0, 1).normalized()
        for r, lift, sw in ((0.33, 0.05, SHEET2), (0.22, 0.13, SHEET2)):
            sheet(p, sw, ua(), Sheet(S + V(0.11, 0, lift), ax, (0, -1, 0), r, r * 0.86, [(r * 0.36, 0.42), (r * 0.2, 0.82), (-r * 0.1, 1.04)], 0, 360), ns=6, rim=RIM, rim_w=0.034, rim_h=0.018, cap=r * 0.42)
        blade_geo(p, ACCENT, S + V(0.12, 0, 0.12), V(0.62, 0, 0.8), V(0, 1, 0), 0.3, 0.3, t=0.09, bend=V(0.05, 0, 0), bones=ua(), profile=WEDGE)
        done('shoulders', p, mirror=True)
        torso_plates(under=METAL_D, breast=ENGRAVED, hoops=3, tassets=2)
        belt(TRIM, h=0.075, buckle=LEATHER)
        arms(cuff=0.15, vambrace=SHEET2)
        legs(knee=SHEET, greave=SHEET, flare=0.13)
        bells(SHEET2, 0.17)  # bells of blue over silver shins

    # ═════════ 4 Gravebone (Deathbone Guardian): blackened violet plate, a ribcage, a hood-helm's ember slit ═════════
    elif c == 4:
        p = P('head')  # a hood of plate in three sheets, peaked forward over a dark face
        sheet(p, HELM, HEAD, SH(0.44, 0.47, [(2.14, 0.34), (2.06, 0.68), (1.95, 0.9), (1.86, 0.98)], 40, 320), ns=14, cap=2.18)
        sheet(p, SHEET, HEAD, Sheet((hx, hy, 0), UP, FRONT, 0.45, 0.47, [(2.0, 0.8), (1.96, 0.88), (1.78, 1.0), (1.6, 1.02)], 32, 328), ns=12, rim=RIM)
        sheet(p, SHEET, HEAD, Sheet((hx, hy, 0), UP, FRONT, 0.45, 0.5, [(2.16, 0.36, 0.05), (2.06, 0.72, 0.1), (1.94, 0.98, 0.14), (1.84, 1.05, 0.17)], -100, 100, keel=0.02, kw=60), ns=10, rim=RIM, cap=2.2)
        for s in (-1, 1): sheet(p, SHEET, HEAD, Sheet((hx, hy, 0), UP, FRONT, 0.46, 0.55, [(1.86, 1.02), (1.6, 1.06), (1.4, 1.0), (1.24, 0.88)], *sorted((s * 24, s * 92))), ns=5, rim=RIM)
        sheet(p, SHEET, HEAD, Sheet((hx, hy, 0), UP, FRONT, 0.45, 0.46, [(1.62, 0.98), (1.42, 1.02), (1.24, 1.1)], 80, 280), ns=8, rim=RIM)
        done('head', p)
        p = P('head', matte); sheet(p, DARK, HEAD, Sheet((hx, hy, 0), UP, FRONT, 0.42, 0.49, [(1.98, 0.9), (1.6, 1.0), (1.24, 0.85)], -60, 60), ns=6); done('head', p)
        p = P('head')  # a copper mask in the hood's shadow, split by a dark T
        for s in (-1, 1): sheet(p, CLOTH2, HEAD, Sheet((hx, hy, 0), UP, FRONT, 0.44, 0.53, [(1.62, 0.98), (1.45, 1.0), (1.3, 0.92)], *sorted((s * 5, s * 40))), ns=4, thick=0.02)
        sheet(p, CLOTH2, HEAD, Sheet((hx, hy, 0), UP, FRONT, 0.44, 0.53, [(1.92, 0.94), (1.75, 0.985)], -34, 34, keel=0.03), ns=6, thick=0.02)
        done('head', p)
        p = P('head', glow)
        for x in (-0.13, 0.13): box(p, GEM, (x, -0.53, 1.685), (0.048, 0.012, 0.017), HEAD)
        done('head', p)
        pauldrons(3, 0.23, ns=7)  # angular, dark steel flaring up off the outer edge in points
        p = P('shoulders')
        for y, dx, L, w in ((-0.02, 0.62, 0.36, 0.3), (-0.09, 0.95, 0.27, 0.19), (0.08, 0.95, 0.27, 0.19)): blade_geo(p, SHEET, S + V(0.09, y, 0.05), V(dx, y * 2.2, 0.8), V(0, 1, 0), L, w, t=0.08, bend=V(-0.05, 0, 0.06), bones=ua(), profile=WEDGE)
        done('shoulders', p, mirror=True)
        torso_plates(under=METAL_D, breast=ENGRAVED, hoops=3, tassets=2)
        p = P('chest', matte); ball(p, BONE, (0, -0.365, 0.68), (0.075, 0.045, 0.065), HIPS, rings=4, sides=6); done('chest', p)  # a skull buckle
        belt(LEATHER, h=0.06)
        arms(cuff=0.14)
        legs(spike_len=0.1, knee=TRIM)
        bells(SHEET, 0.15)

    # ═════════ 5 Iron Vow (Valor, the Warrior's Tier 0): gunmetal and heavy gold, green gems, a gold-winged helm ═════════
    elif c == 5:
        helm(visor='T', keel=0.06, comb=TRIM, brow=ENGRAVED)
        p = P('head')
        for j, (l, up) in enumerate(((0.62, 0.6), (0.5, 0.35))):  # gold wings at the temples
            tube(p, TRIM, [(0.44, -0.02 + j * 0.06, 1.8 - j * 0.08), (0.52, 0.15 + j * 0.06, 1.92 + up * 0.25), (0.56, 0.3 + j * 0.04, 2.02 + up * 0.5)], [0.07, 0.055, 0.0], HEAD, sides=4, squash=(0.35, 1))
        done('head', p, mirror=True)
        gem('head', (0, -0.6, 1.86), (0.05, 0.03, 0.05), HEAD)
        pauldrons(3, 0.25, top=ENGRAVED)
        gem('shoulders', S + V(0.13, 0.0, 0.13), (0.045, 0.045, 0.045), ua(), mirror=True)
        torso_plates(under=METAL_D, breast=ENGRAVED, hoops=3, tassets=3)
        gem('chest', (0, -0.36, 1.06), (0.055, 0.035, 0.055), CHEST)
        belt(TRIM, h=0.07, buckle=METAL_D, gem=True)
        arms(cuff=0.165, vambrace=ENGRAVED)
        legs(knee=TRIM, flare=0.155)

    # ═════════ 6 Sunforged (Lightforge, the Paladin's Tier 0): gold plate over crimson, a gold crown-helm ═════════
    elif c == 6:
        helm(visor=None, comb=None)
        p = P('head')
        for k in range(5):  # the crown's points
            a = math.radians(-50 + 25 * k)
            spike(p, (0.47 * math.sin(a), hy - 0.52 * math.cos(a), 1.93), (math.sin(a) * 0.1, -math.cos(a) * 0.1, 1), 0.26 if k == 2 else 0.17, 0.055, HEAD, sw=TRIM, sides=4)
        done('head', p)
        gem('head', (0, -0.57, 1.88), (0.05, 0.03, 0.06), HEAD)
        pauldrons(3, 0.25, top=ENGRAVED)
        torso_plates(under=CLOTH, breast=ENGRAVED, hoops=1, tassets=0)
        p = P('chest', matte)  # a crimson tabard with a gold sun, front and back
        sheet(p, TABARD, {'spine': 0.5, 'hips': 0.5}, Sheet((0, 0, 0), UP, FRONT, 0.34, 0.34, [(0.88, 0.98), (0.66, 1.05), (0.38, 1.14)], -32, 32), ns=6, thick=0.012)
        sheet(p, CLOTH, {'spine': 0.5, 'hips': 0.5}, Sheet((0, 0, 0), UP, (0, 1, 0), 0.34, 0.33, [(0.88, 0.98), (0.66, 1.02), (0.38, 1.08)], -32, 32), ns=6, thick=0.012)
        done('chest', p)
        belt(TRIM, h=0.06, buckle=METAL, gem=True)
        arms(cuff=0.15)
        legs(under=CLOTH, flare=0.15)

    # ── What the two Tier 1 sets share ──
    def stand(m=None):  # (a shoulder piece that stands beside the head: tier1kit.SHO)
        p = P('shoulders', m); p.anchor = 'upperarm.l'; return p
    def lames(n, r, sw, rim=RIM):
        p = P('shoulders')
        for i in range(n, 0, -1): sheet(p, sw, ua(), Sheet((S.x + 0.07 + 0.05 * i, 0, 1.1), (-1, 0, 0.12), (0, 0, 1), r - 0.012 * i, r * 0.92 - 0.012 * i, [(0.085, 0.92), (0.03, 1.0), (-0.035, 1.06)], -118, 118), ns=9, rim=rim, rim_w=0.022)
        done('shoulders', p, mirror=True)
    def cape(sw):
        own_cape(objs, 'chest', 'Knight_Cape', sw, rig, matte, f'Plate_chest_{len(objs["chest"])}')

    # ═════════ 7 Might (the Warrior's Tier 1): a jagged jaw guard, spiked discs with great horns, blue diamonds in gold ═════════
    if c == 7:
        p = P('head')  # a half helm: his crown bare between tall jagged side plates, a guard of silver teeth over the jaw
        back = SH(0.45, 0.47, [(1.84, 0.98), (1.7, 1.03), (1.5, 1.04), (1.36, 1.06), (1.22, 1.17)], 66, 294)
        sheet(p, ART4, HEAD, back, ns=14, thick=0.03, rim=SILVER, top_rim=True, rim_w=0.035)
        jags(p, SPIKE, back, 1.82, [(74, 0.42), (98, 0.3), (126, 0.2), (153, 0.26), (180, 0.36), (207, 0.26), (234, 0.2), (262, 0.3), (286, 0.42)], 0.3, 0.17, HEAD, d=(1, 0.14), t=0.045)
        jaw = SH(0.455, 0.5, [(1.44, 1.03), (1.37, 1.05, 0.03), (1.27, 1.0, 0.04), (1.18, 0.9, 0.02)], -78, 78, keel=0.07, kw=45)
        sheet(p, SILVER, HEAD, jaw, ns=12, thick=0.03, rim=SPIKE, rim_w=0.03)
        jags(p, SPIKE, jaw, 1.43, [(-66, 0.24), (-46, 0.15), (-27, 0.1), (27, 0.1), (46, 0.15), (66, 0.24)], 0.1, 0.17, HEAD, d=(1, 0.1), t=0.035)
        jags(p, SPIKE, jaw, 1.22, [(0, 0.16), (-24, 0.1), (24, 0.1)], 0.1, 0.14, HEAD, d=(-1, 0.35), t=0.035)
        ring = SH(0.425, 0.475, [(1.96, 0.94), (1.9, 1.0), (1.84, 1.02)], -70, 70, keel=0.03)
        sheet(p, METAL, HEAD, ring, ns=12, rim=RIM, top_rim=True, rim_w=0.016)
        jags(p, SPIKE, ring, 1.95, [(0, 0.26)], 0.26, 0.13, HEAD, d=(1, 0.05), t=0.05)
        emblem(p, ART3, back, 1.54, 180, 0.1, 0.14, HEAD, TRIM, out=0.02); done('head', p)
        p = P('head'); emblem(p, GEM, ring, 1.9, 0, 0.045, 0.06, HEAD, RIM); emblem(p, ART3, jaw, 1.31, 0, 0.05, 0.07, HEAD, RIM, out=0.03); done('head', p)

        lames(3, 0.2, ART2)
        p = stand()  # a great dished disc on each shoulder, its edge all broken teeth, a second plate riveted over the crown
        q, ax = V(0.455, 0, 1.15), V(0.46, 0, 1).normalized()
        dome_ = lambda r, q: Sheet(q, ax, (0, -1, 0), r, r * 1.02, [(r * 0.62, 0.3), (r * 0.55, 0.6), (r * 0.38, 0.86), (r * 0.12, 1.04), (-r * 0.12, 1.12)], 0, 360)
        D = dome_(0.27, q); sheet(p, ART4, SHO, D, ns=16, rim=SPIKE, rim_w=0.045, rim_h=0.018, cap=0.17)
        jags(p, SPIKE, D, -0.02, [(a, 0.13 if i % 2 else 0.2) for i, a in enumerate(range(0, 181, 26))], 0.2, 0.16, SHO, d=(0.4, 1), t=0.05)
        D2 = dome_(0.19, q + ax * 0.085); sheet(p, METAL_D, SHO, D2, ns=14, rim=RIM, rim_w=0.03, rim_h=0.014, cap=0.125)
        done('shoulders', p, mirror=True)
        p = stand()  # and two great curved horns, collared in gold
        for x, y, L, r in ((0.08, -0.12, 0.66, 0.085), (0.05, 0.13, 0.52, 0.07)):
            great_horn(p, SPIKE, q + V(x, y, 0.09), (0.85, y * 1.4, 1), L, r, SHO, curl=(-1.0, -y * 1.5, 0.5), sides=9, n=7, bands=((0.1, TRIM, 1.35, 0.09), (0.21, TRIM, 1.22, 0.05)))
        done('shoulders', p, mirror=True)

        torso_plates(under=METAL_D, breast=ART1, hoops=3, tassets=0)
        G = Sheet((0, 0.0, 0), UP, FRONT, 0.262, 0.262, [(1.27, 0.86), (1.2, 1.02), (1.14, 1.12)], 0, 360, back=0.21)
        p = P('chest'); sheet(p, SILVER, CHEST, G, ns=18, rim=SPIKE, rim_w=0.02)  # a collar of broken silver
        jags(p, SPIKE, G, 1.15, [(-58, 0.09), (-35, 0.12), (-13, 0.1), (13, 0.1), (35, 0.12), (58, 0.09)], 0.1, 0.12, CHEST, d=(-1, 0.25), t=0.03)
        done('chest', p)
        F = Sheet((0, 0, 0), UP, FRONT, 0.31, 0.32, [(1.08, 0.98), (0.94, 1.03), (0.72, 1.02)], -90, 90)
        p = P('chest'); emblem(p, ART3, F, 1.0, 0, 0.085, 0.095, CHEST, TRIM)
        for a in (-33, 33): emblem(p, ART3, F, 1.0, a, 0.055, 0.075, CHEST, SPIKE, out=0.015)
        done('chest', p)
        p = P('chest')  # a broad belt of linked gold diamonds
        B = Sheet((0, 0, 0), UP, FRONT, 0.325, 0.33, [(0.73, 1.0), (0.68, 1.03), (0.63, 1.02)], 0, 360, back=0.25); sheet(p, METAL_D, HIPS, B, ns=18, rim=RIM, top_rim=True, rim_w=0.018)
        for a in (-76, -46, 46, 76): emblem(p, METAL, B, 0.68, a, 0.062, 0.062, HIPS, TRIM, out=0.03)
        emblem(p, METAL_D, B, 0.67, 0, 0.12, 0.105, HIPS, TRIM, out=0.035); emblem(p, GEM, B, 0.67, 0, 0.042, 0.042, HIPS, SPIKE, out=0.055)
        done('chest', p)
        T = lambda a0, a1, L, k=1.0: Sheet((0, 0, 0), UP, FRONT, 0.31 * k, 0.32 * k, [(0.68, 1.0), (0.56, 1.08), (0.68 - L, 1.2)], a0, a1, back=0.245)
        p = P('chest')  # blue enamel between dark fluted plates over the thighs
        for q_ in (-1, 1):
            sheet(p, ART3, HIPS, T(*sorted((q_ * 9, q_ * 44)), 0.26), ns=4, rim=SPIKE, rim_w=0.02)
            sheet(p, SHEET, HIPS, T(*sorted((q_ * 40, q_ * 96)), 0.22, 1.04), ns=5, rim=RIM)
            sheet(p, SHEET, HIPS, T(*sorted((q_ * 100, q_ * 172)), 0.2), ns=5, rim=RIM)
        sheet(p, SHEET, HIPS, T(-11, 11, 0.2, 1.03), ns=2, rim=RIM)
        done('chest', p)
        arms(cuff=0.17, vambrace=ART2)
        p = P('hands')  # a second gold-bound cuff at the elbow, a diamond on the back of it
        A = Sheet((0.545, 0, 1.107), (-1, 0, 0), UP, 0.155, 0.155, [(-0.05, 0.96), (0.0, 1.0), (0.05, 1.08)], 0, 360); sheet(p, SHEET, la(), A, ns=14, rim=TRIM, top_rim=True, rim_w=0.03, rim_h=0.016)
        diamond(p, ART3, TRIM, (0.63, -0.03, 1.27), (0, -0.2, 1), (1, 0, 0), 0.05, 0.07, la())
        done('hands', p, mirror=True)
        legs(knee=TRIM, greave=SHEET, flare=0.15)
        lx = 0.171; p = P('feet')  # boots flaring into heavy gold cuffs at the knee, a blue stud down the shin
        for z, r in ((0.262, 0.152), (0.205, 0.138)): sheet(p, TRIM, ll(), Sheet((lx, -0.005, 0), UP, FRONT, r, r * 1.02, [(z + 0.03, 1.05), (z, 1.0), (z - 0.035, 0.94)], 0, 360, keel=0.015), ns=14, thick=0.025, rim=RIM, top_rim=True, rim_w=0.014, rim_h=0.009)
        diamond(p, ART3, SPIKE, (lx, -0.158, 0.125), (0, -1, 0.1), UP, 0.036, 0.05, ll())
        done('feet', p, mirror=True)
        cape(ART6)

    # ═════════ 8 Lawbringer (the Paladin's Tier 1): gold over quilted white, a faced helm between crescents, winged pads ═════════
    elif c == 8:
        p = P('head')  # a closed helm with a face worked in it: a brow, a long nose, cheeks either side of a slot at the mouth
        sheet(p, HELM, HEAD, SH(0.44, 0.49, [(2.12, 0.3), (2.05, 0.62), (1.95, 0.86), (1.84, 0.98)], 0, 360, keel=0.03), ns=18, cap=2.18)
        sheet(p, SHEET, HEAD, SH(0.44, 0.46, [(1.88, 0.98), (1.7, 1.03), (1.45, 1.04), (1.3, 1.08), (1.2, 1.16)], 76, 284), ns=12, rim=RIM, rim_w=0.035)
        sheet(p, SILVER, HEAD, SH(0.45, 0.505, [(1.9, 0.96), (1.83, 1.05, 0.04), (1.76, 1.05, 0.05)], -98, 98, keel=0.05, kw=60), ns=14, rim=RIM, top_rim=True, rim_w=0.022)
        for q in (-1, 1): sheet(p, SHEET, HEAD, SH(0.452, 0.51, [(1.68, 1.03, 0.02), (1.56, 1.08, 0.05), (1.42, 1.04, 0.05), (1.3, 0.96, 0.03), (1.2, 0.86, 0.0)], *sorted((q * 7, q * 94)), keel=0.06, kw=60), ns=8, rim=RIM, top_rim=True, rim_w=0.022)
        plaque(p, METAL, RIM, [(-0.05, 0.2), (0.05, 0.2), (0.035, 0.0), (0.075, -0.1), (0.0, -0.15), (-0.075, -0.1), (-0.035, 0.0)], (0, hy - 0.585, 1.62), (1, 0, 0), (0, -0.12, 1), HEAD, thick=0.07, rim_w=0.016)
        emblem(p, SILVER, SH(0.44, 0.46, [(1.88, 0.98), (1.7, 1.03), (1.45, 1.04), (1.2, 1.16)], 76, 284), 1.56, 180, 0.16, 0.22, HEAD, TRIM, out=0.02, pts=((0, -1), (0.6, -0.3), (1, 0.7), (0, 0.4), (-1, 0.7), (-0.6, -0.3)))
        done('head', p)
        p = P('head', matte); sheet(p, DARK, HEAD, SH(0.42, 0.485, [(1.86, 1.0), (1.6, 1.03), (1.2, 0.86)], -98, 98), ns=8); done('head', p)
        p = P('head')  # the two great crescents, rising either side and turning in at the tips, and a spike at the brow between them
        cres = [(0.0, -0.2), (0.13, -0.12), (0.225, 0.06), (0.26, 0.26), (0.21, 0.48), (0.05, 0.68), (0.065, 0.53), (0.0, 0.46), (0.06, 0.33), (0.05, 0.16), (-0.02, 0.04), (-0.1, -0.03)]
        plaque(p, ART3, TRIM, cres, (0.4, hy - 0.05, 1.92), (1, 0.12, 0.08), (0.1, 0.1, 1), HEAD, thick=0.05, rim_w=0.035, rim_h=0.014, back=METAL)
        plaque(p, SILVER, TRIM, [(0, -0.12), (0.07, -0.02), (0.05, 0.12), (-0.05, 0.12), (-0.07, -0.02)], (0.462, hy - 0.05, 1.78), (0, 1, 0), (0.1, 0, 1), HEAD, thick=0.05, rim_w=0.02)
        done('head', p, mirror=True)
        p = P('head'); plaque(p, ART3, TRIM, [(-0.085, 0.0), (0.0, -0.1), (0.085, 0.0), (0.05, 0.16), (0.0, 0.42), (-0.05, 0.16)], (0, hy - 0.5, 1.94), (1, 0, 0), (0, 0.2, 1), HEAD, thick=0.05, rim_w=0.02); done('head', p)

        lames(3, 0.19, ART2, rim=TRIM)
        q = V(0.42, 0, 1.13); ax = V(0.42, 0, 1).normalized()
        p = stand()
        sheet(p, ART4, SHO, Sheet(q, ax, (0, -1, 0), 0.225, 0.235, [(0.14, 0.3), (0.12, 0.62), (0.075, 0.9), (0.01, 1.05), (-0.045, 1.08)], 0, 360), ns=16, rim=TRIM, rim_w=0.04, rim_h=0.018, cap=0.155)
        done('shoulders', p, mirror=True)
        p = stand()  # wings: blades of gold fanned up and out behind the cap, the longest highest
        for i, (a, L, w) in enumerate(((66, 0.6, 0.16), (44, 0.52, 0.15), (22, 0.43, 0.14), (0, 0.33, 0.125))):
            d = V(math.cos(math.radians(a)), 0.0, math.sin(math.radians(a))); y = 0.055 - 0.035 * i
            f = [(0, -0.4 * w), (0.55 * L, -0.55 * w), (L, 0.1 * w), (0.8 * L, 0.35 * w), (0.84 * L, 0.62 * w), (0.55 * L, 0.55 * w), (0, 0.5 * w)]
            plaque(p, ART3, TRIM, f, q + d * 0.06 + V(0, y, 0.03), d, V(0, -1, 0).cross(d) * -1, SHO, thick=0.03, rim_w=0.024, rim_h=0.01, back=METAL)
        done('shoulders', p, mirror=True)
        p = stand(); plaque(p, SILVER, TRIM, [(-0.1, 0.06), (0.0, 0.12), (0.1, 0.06), (0.075, -0.07), (0.0, -0.13), (-0.075, -0.07)], q + V(0.09, -0.21, 0.02), (1, 0.4, -0.25), (0.25, 0.1, 1), SHO, thick=0.035, rim_w=0.028); done('shoulders', p, mirror=True)

        torso_plates(under=ART2, breast=ART4, hoops=0, tassets=0)
        p = P('chest')  # white below the breast, crossed by gold chevrons; a gold shield on it
        sheet(p, ART1, {'spine': 0.7, 'chest': 0.3}, Sheet((0, 0, 0), UP, FRONT, 0.288, 0.292, [(0.92, 0.98), (0.8, 1.0), (0.68, 1.0)], 0, 360, back=0.23), ns=18, thick=0.02)
        F = Sheet((0, 0, 0), UP, FRONT, 0.31, 0.325, [(1.16, 0.9), (1.0, 1.03), (0.72, 1.01)], -90, 90)
        emblem(p, SILVER, F, 0.99, 0, 0.115, 0.13, CHEST, TRIM, pts=((0, -1.15), (0.75, -0.35), (1, 0.6), (0.4, 0.75), (0, 1.0), (-0.4, 0.75), (-1, 0.6), (-0.75, -0.35)))
        for a in (-40, 40): emblem(p, METAL, F, 1.02, a, 0.05, 0.1, CHEST, TRIM, out=0.012)
        done('chest', p); gem('chest', F.at(0, *F.row_at(1.0), 0.045), (0.032, 0.02, 0.042), CHEST)
        belt(TRIM, h=0.075, buckle=None, gem=True)
        p = P('chest')  # tassets: gold leaves over white
        T = lambda a0, a1, L, k=1.0: Sheet((0, 0, 0), UP, FRONT, 0.31 * k, 0.32 * k, [(0.68, 1.0), (0.56, 1.08), (0.68 - L, 1.2)], a0, a1, back=0.245)
        for q_ in (-1, 1):
            sheet(p, ART2, HIPS, T(*sorted((q_ * 8, q_ * 60)), 0.25), ns=5, rim=TRIM, rim_w=0.026)
            sheet(p, SHEET, HIPS, T(*sorted((q_ * 54, q_ * 112)), 0.23, 1.04), ns=5, rim=TRIM, rim_w=0.022)
            sheet(p, ART2, HIPS, T(*sorted((q_ * 116, q_ * 174)), 0.2), ns=5, rim=TRIM, rim_w=0.022)
            emblem(p, METAL, T(-90, 90, 0.25, 1.02), 0.56, q_ * 32, 0.05, 0.1, HIPS, TRIM, pts=((0, -1.2), (0.6, -0.2), (1, 0.8), (0, 0.5), (-1, 0.8), (-0.6, -0.2)))
        done('chest', p)
        arms(cuff=0.17, under=ART2, vambrace=ART1)
        p = P('hands')  # a gold cuff flared into two points at the elbow
        A = Sheet((0.56, 0, 1.107), (-1, 0, 0), UP, 0.15, 0.15, [(-0.045, 0.95), (0.0, 1.0), (0.05, 1.12)], 0, 360); sheet(p, METAL, la(), A, ns=14, rim=TRIM, top_rim=True, rim_w=0.022, rim_h=0.012)
        jags(p, SPIKE, A, 0.045, [(-48, 0.12), (0, 0.17), (48, 0.12)], 0.14, 0.12, la(), d=(1, 0.35), t=0.035)
        done('hands', p, mirror=True)
        legs(under=ART2, knee=TRIM, greave=SILVER, flare=0.15)
        lx = 0.171; p = P('feet')  # winged gold knees, a gold leaf up each white greave
        K_ = Sheet((lx, -0.005, 0), UP, FRONT, 0.145, 0.15, [(0.285, 1.08), (0.245, 1.0), (0.2, 0.93)], 0, 360, keel=0.02); sheet(p, METAL, ll(), K_, ns=14, thick=0.025, rim=TRIM, top_rim=True, rim_w=0.016)
        jags(p, SPIKE, K_, 0.28, [(-62, 0.09), (0, 0.13), (62, 0.09)], 0.1, 0.1, ll(), d=(1, 0.3), t=0.03)
        plaque(p, METAL, TRIM, [(0, -0.07), (0.04, 0.0), (0.05, 0.07), (0, 0.045), (-0.05, 0.07), (-0.04, 0.0)], (lx, -0.155, 0.135), (1, 0, 0), UP, ll(), thick=0.02, rim_w=0.013, rim_h=0.007)
        done('feet', p, mirror=True)
        cape(ART6)

    # ═════════ 9 Outrunner's (Outrunner's): violet scales banded in teal, square studded pads ═════════
    elif c == 9:
        p = P('head')  # (WoW's has no helm: a plain cap of the same scales, banded in teal)
        sheet(p, SCALE, HEAD, SH(0.455, 0.51, [(2.12, 0.4), (2.04, 0.75), (1.93, 0.95), (1.8, 1.0)], 0, 360), ns=16, cap=2.16)
        sheet(p, ART3, HEAD, SH(0.465, 0.52, [(1.86, 0.97), (1.78, 1.02), (1.71, 1.01)], 0, 360), ns=16, rim=RIM, top_rim=True, rim_w=0.016)
        sheet(p, SCALE, HEAD, SH(0.44, 0.47, [(1.74, 1.02), (1.56, 1.04), (1.34, 1.08), (1.2, 1.18)], 72, 288), ns=12, rim=RIM, rim_w=0.03)
        for a in (-38, 0, 38): emblem(p, SPIKE, SH(0.465, 0.52, [(1.86, 0.97), (1.78, 1.02), (1.71, 1.01)], -90, 90), 1.785, a, 0.02, 0.034, HEAD, RIM, out=0.012)
        done('head', p)
        p = P('shoulders')  # square pads: a violet panel framed in studded grey, a silver diamond on each face
        for i, (x, r, k) in enumerate(((0.17, 0.205, 1), (0.08, 0.235, 0), (-0.01, 0.255, 0))):
            A = Sheet((S.x + 0.0 + x, 0, 1.1), (-1, 0, 0.18), (0, 0, 1), r, r * 0.95, [(0.075, 0.96), (0.0, 1.0), (-0.06, 1.05)], -104, 104)
            sheet(p, ART1 if i != 1 else METAL, ua(), A, ns=5, thick=0.035, rim=SILVER, top_rim=True, rim_w=0.03, rim_h=0.014)
            if i == 1:
                for a in (-60, 0, 60): emblem(p, SPIKE, A, 0.0, a, 0.028, 0.034, ua(), SILVER, out=0.02)
        done('shoulders', p, mirror=True)
        sh('chest', 'Knight_Body', torso(0.42, 1.27), 0.026, SCALE, metal)
        p = P('chest', matte)
        for z, k in ((1.16, 0.9), (0.93, 1.02), (0.76, 1.0)): sheet(p, ART3, {'spine': 0.5, 'chest': 0.5}, Sheet((0, 0, 0), UP, FRONT, 0.3, 0.3, [(z + 0.04, k * 0.98), (z, k * 1.01), (z - 0.04, k)], 0, 360, back=0.235), ns=18, thick=0.022)
        for q in (-1, 1): sheet(p, ART3, CHEST, Sheet((0, 0, 0), UP, FRONT, 0.29, 0.285, [(1.25, 0.72), (1.12, 0.97), (0.92, 1.03)], *sorted((q * 30, q * 46))), ns=2, thick=0.03)
        done('chest', p)
        p = P('chest')
        for z, a in ((0.93, 38), (0.93, -38), (0.76, 38), (0.76, -38)): emblem(p, SPIKE, Sheet((0, 0, 0), UP, FRONT, 0.3, 0.3, [(1.2, 1.0), (0.7, 1.02)], -90, 90), z, a, 0.016, 0.026, CHEST, SPIKE, out=0.02)
        for q in (-1, 1):  # scale tassets bound in teal over the hips, the front left open
            for a0, a1, L in ((22, 82, 0.3), (86, 150, 0.27)): sheet(p, SCALE, HIPS, Sheet((0, 0, 0), UP, FRONT, 0.305, 0.315, [(0.69, 1.0), (0.6, 1.08), (0.69 - L, 1.2)], *sorted((q * a0, q * a1)), back=0.245), ns=5, rim=RIM, rim_w=0.04, rim_h=0.014)
        done('chest', p)
        belt(ART3, h=0.1)
        arms(cuff=0.13, under=SCALE, vambrace=SCALE)
        legs(under=SCALE, knee=METAL, greave=SCALE)

    # ═════════ 10 Heavy Mithril (Heavy Mithril): plain violet-grey plate, a dark helm with horns out to the sides, fur cuffs ═════════
    elif c == 10:
        p = P('head')
        sheet(p, ART1, HEAD, SH(0.44, 0.49, [(2.16, 0.3), (2.07, 0.68), (1.95, 0.92), (1.8, 1.0), (1.72, 1.02)], 0, 360), ns=16, cap=2.2)
        sheet(p, ART1, HEAD, SH(0.44, 0.46, [(1.74, 1.02), (1.5, 1.04), (1.34, 1.07), (1.22, 1.14)], 74, 286), ns=12, rim=RIM, rim_w=0.03)
        for q in (-1, 1): sheet(p, ART1, HEAD, SH(0.455, 0.52, [(1.64, 1.03), (1.5, 1.06), (1.36, 1.0), (1.24, 0.9)], *sorted((q * 6, q * 96)), keel=0.09, kw=50), ns=7, rim=RIM, top_rim=True, rim_w=0.024)
        sheet(p, ART1, HEAD, SH(0.45, 0.51, [(1.84, 1.0), (1.77, 1.05), (1.72, 1.05)], -98, 98, keel=0.05, kw=50), ns=12, rim=RIM, rim_w=0.024)
        sheet(p, ART1, HEAD, SH(0.455, 0.53, [(1.8, 1.02), (1.55, 1.06)], -5, 5, keel=0.05), ns=2, thick=0.03)
        done('head', p)
        p = P('head', matte); sheet(p, DARK, HEAD, SH(0.42, 0.48, [(1.86, 1.0), (1.6, 1.02), (1.3, 0.92)], -98, 98), ns=8); done('head', p)
        p = P('head'); horn(p, BONE, (0.42, hy, 1.86), (1, -0.1, 0.05), 0.42, 0.085, HEAD, curl=(-0.15, -0.35, 0.75)); tube(p, RIM, [(0.4, hy, 1.86), (0.46, hy, 1.865)], [0.11, 0.1], HEAD, sides=9); done('head', p, mirror=True)
        p = P('shoulders'); ax = V(0.42, 0, 1); r = 0.175  # small smooth round pads, no more
        sheet(p, SHEET2, ua(), Sheet((S.x + 0.1, 0, 1.1), (-1, 0, 0.12), UP, 0.145, 0.13, [(0.085, 0.92), (0.03, 1.0), (-0.035, 1.05)], -112, 112), ns=9, rim=RIM, rim_w=0.02)
        sheet(p, ACCENT, ua(), Sheet(S + V(0.04, 0, -0.03), ax, FRONT, r, r, [(r * 0.62, 0.34), (r * 0.55, 0.62), (r * 0.36, 0.88), (r * 0.08, 1.03), (-r * 0.16, 1.06)], 0, 360), ns=14, rim=RIM, rim_w=0.022, cap=r * 0.66)
        done('shoulders', p, mirror=True)
        torso_plates(under=METAL_D, breast=METAL, hoops=2, tassets=1)
        belt(ART3, h=0.07, buckle=METAL)
        arms(cuff=0.12, under=METAL_D)
        for slot, z, ax_ in (('hands', 0, 0), ('legs', 0, 0)):  # thick rolls of hide at the elbows and round the knees
            p = P(slot, matte)
            if slot == 'hands':
                for x, r in ((0.51, 0.15), (0.565, 0.155)): sheet(p, LEATHER, la(), Sheet((x, 0, 1.107), (-1, 0, 0), UP, r, r, [(-0.035, 0.9), (0, 1.03), (0.035, 0.9)], 0, 360), ns=12, thick=0.03)
            else:
                for zz, r in ((0.3, 0.135), (0.245, 0.142)): sheet(p, LEATHER, ll(), Sheet((0.171, -0.005, 0), UP, FRONT, r, r, [(zz + 0.035, 0.9), (zz, 1.03), (zz - 0.035, 0.9)], 0, 360), ns=12, thick=0.03)
            done(slot, p, mirror=True)
        legs(knee=METAL, greave=METAL)

    # ═════════ 11 Ornate Mithril (Ornate Mithril): blue steel over black-violet, a gold-eyed black helm, batwing pads ═════════
    elif c == 11:
        p = P('head')
        sheet(p, ART1, HEAD, SH(0.44, 0.49, [(2.13, 0.32), (2.05, 0.68), (1.94, 0.92), (1.84, 1.0)], 0, 360), ns=16, cap=2.17)
        sheet(p, ART1, HEAD, SH(0.44, 0.46, [(1.86, 1.0), (1.6, 1.03), (1.36, 1.06), (1.22, 1.14)], 72, 288), ns=12, rim=RIM, rim_w=0.03)
        sheet(p, ART1, HEAD, SH(0.455, 0.51, [(1.9, 0.98), (1.82, 1.04), (1.77, 1.05)], -98, 98, keel=0.05, kw=50), ns=12, rim=SILVER, rim_w=0.034, rim_h=0.018)  # the eyes' opening framed in gold
        sheet(p, ART1, HEAD, SH(0.455, 0.52, [(1.63, 1.04), (1.5, 1.07, 0.03), (1.36, 1.0, 0.03), (1.23, 0.88)], -98, 98, keel=0.1, kw=50), ns=12, rim=SILVER, top_rim=True, rim_w=0.03, rim_h=0.016)
        done('head', p)
        p = P('head', matte); sheet(p, DARK, HEAD, SH(0.42, 0.48, [(1.86, 1.0), (1.6, 1.02), (1.3, 0.92)], -98, 98), ns=8); done('head', p)
        p = P('head')
        for q in (0,): horn(p, METAL, (0.43, hy + 0.05, 1.92), (0.5, 0.5, 0.6), 0.24, 0.05, HEAD, curl=(0, 0.3, 0.5), sides=5)
        done('head', p, mirror=True)
        pauldrons(3, 0.215, sw=SHEET2, top=SHEET)
        p = P('shoulders')  # a batwing off the outer edge of each: three points on a web of plate
        for y, L, dx, dz in ((-0.13, 0.25, 0.8, 0.45), (0.0, 0.33, 0.85, 0.75), (0.13, 0.25, 0.8, 0.45)): blade_geo(p, SHEET, S + V(0.12, y * 0.8, 0.02), V(dx, y * 2.4, dz), V(0, 1, 0), L, 0.2, t=0.05, bend=V(0, 0, 0.05), bones=ua(), profile=WEDGE)
        done('shoulders', p, mirror=True)
        torso_plates(under=METAL_D, breast=ART2, hoops=3, tassets=2, tasset_sw=SHEET2)
        belt(LEATHER, h=0.06, buckle=TRIM)
        arms(cuff=0.17, vambrace=SHEET)
        legs(knee=SHEET, greave=SHEET, flare=0.12)
        bells(ART2, 0.175)  # wide pale cuffs to the boots

    # ═════════ 12 Warleader's: dark teal plate edged in pale steel, wedges standing tall on the shoulders ═════════
    elif c == 12:
        helm(visor='T', keel=0.1)
        p = P('head')  # (WoW's greens of this suit show no helm: a pale crest plate and two swept cheek fins, as its greaves')
        blade_geo(p, ART1, (0, hy - 0.47, 1.9), V(0, 0.35, 1), V(1, 0, 0), 0.34, 0.2, t=0.05, bend=V(0, 0.12, 0), bones=HEAD, profile=WEDGE); done('head', p)
        p = P('head'); blade_geo(p, ART1, (0.44, hy + 0.02, 1.72), V(0.35, 0.35, 1), V(0, 1, 0), 0.34, 0.2, t=0.04, bend=V(0, 0.08, 0), bones=HEAD, profile=WEDGE); done('head', p, mirror=True)
        p = P('shoulders')  # two sheets on the arm, and over them the wedge: a tall shield of plate flaring upward, pale at its edges
        for i in (2, 1): sheet(p, SHEET, ua(), Sheet((S.x + 0.05 + 0.05 * i, 0, 1.1), (-1, 0, 0.12), UP, 0.19 - 0.015 * i, 0.17 - 0.012 * i, [(0.085, 0.92), (0.03, 1.0), (-0.035, 1.05)], -112, 112), ns=9, rim=RIM, rim_w=0.024)
        done('shoulders', p, mirror=True)
        p = stand(); q, up = V(0.455, 0, 1.02), V(0.4, 0, 1)
        plaque(p, METAL, TRIM, [(-0.15, 0.0), (0.15, 0.0), (0.2, 0.2), (0.26, 0.5), (0.12, 0.42), (0.0, 0.46), (-0.12, 0.42), (-0.26, 0.5), (-0.2, 0.2)], q + V(0.09, 0, 0), (0, 1, 0), up, SHO, thick=0.06, rim_w=0.05, rim_h=0.02)
        plaque(p, ART2, TRIM, [(-0.09, 0.04), (0.09, 0.04), (0.14, 0.32), (0.0, 0.24), (-0.14, 0.32)], q + V(0.13, 0, 0.02), (0, 1, 0), up, SHO, thick=0.04, rim_w=0.018)
        for s in (-1, 1):  # its sides, closing it to a box open at the top
            pts = [(-0.02, 0.05), (0.13, 0.0), (0.15, 0.2), (0.27, 0.48), (0.12, 0.36), (0.0, 0.2)]
            plaque(p, METAL, TRIM, pts if s < 0 else pts[::-1], q + V(-0.05, 0.16 * s, 0.0), (1, 0, 0), (0.05, 0.16 * s, 1), SHO, thick=0.05, rim_w=0.035, rim_h=0.016)
        done('shoulders', p, mirror=True)
        torso_plates(under=METAL_D, breast=SHEET, hoops=3, tassets=2)
        p = P('chest'); sheet(p, ART1, CHEST, Sheet((0, 0, 0), UP, FRONT, 0.305, 0.305, [(1.13, 0.96), (1.06, 1.08), (0.99, 1.1)], -58, 58, keel=0.04), ns=10, thick=0.02, rim=RIM, rim_w=0.016); done('chest', p)
        belt(ART1, h=0.07, buckle=METAL)
        arms(cuff=0.16, vambrace=SHEET)
        p = P('hands'); blade_geo(p, ART1, (0.6, 0, 1.23), V(-1, 0, 0.45), V(0, 1, 0), 0.26, 0.17, t=0.04, bones=la(), profile=WEDGE); done('hands', p, mirror=True)
        legs(knee=ART1, greave=SHEET, flare=0.15)
        p = P('feet')  # the greaves' tops winged up past the knee
        for x, y in ((0.12, 0.0), (-0.1, 0.0), (0.0, -0.13)): blade_geo(p, ART1 if y else SHEET, (0.171 + x, y, 0.16), V(x * 3, y * 2, 1), V(y * 8, 1 if x else 0, 0) if x else V(1, 0, 0), 0.23, 0.16, t=0.03, bones=ll(), profile=WEDGE)
        done('feet', p, mirror=True)

    # ═════════ 13 Savage Gladiator: a closed pale helm under a blue brush, a silver breastplate over mail, bare shoulders ═════════
    elif c == 13:
        p = P('head')
        sheet(p, SHEET, HEAD, SH(0.44, 0.49, [(2.15, 0.3), (2.07, 0.66), (1.95, 0.92), (1.8, 1.0)], 0, 360), ns=18, cap=2.19)
        sheet(p, SHEET, HEAD, SH(0.44, 0.46, [(1.84, 1.0), (1.55, 1.03), (1.34, 1.06), (1.2, 1.16)], 76, 284), ns=12, rim=RIM, rim_w=0.03)
        sheet(p, SHEET, HEAD, SH(0.455, 0.51, [(1.88, 0.98), (1.8, 1.04), (1.75, 1.04)], -98, 98, keel=0.05, kw=50), ns=12, rim=RIM, rim_w=0.026)
        for q in (-1, 1): sheet(p, SHEET, HEAD, SH(0.455, 0.52, [(1.64, 1.03), (1.48, 1.07, 0.03), (1.32, 1.0, 0.04), (1.18, 0.86, 0.03)], *sorted((q * 5, q * 98)), keel=0.12, kw=50), ns=8, rim=RIM, top_rim=True, rim_w=0.026)
        tube(p, RIM, [V(0, hy, 1.72) + V(0, math.sin(t), math.cos(t)) * 0.47 for t in np.linspace(-1.3, 1.35, 11)], [0.03] + [0.055] * 9 + [0.03], HEAD, sides=6)
        done('head', p)
        p = P('head', matte); sheet(p, DARK, HEAD, SH(0.42, 0.48, [(1.86, 1.0), (1.6, 1.02), (1.3, 0.92)], -98, 98), ns=8); done('head', p)
        p = P('head', matte)  # the brush: stiff blue bristle from the brow to the nape, cut square
        for k in range(15):
            t = math.radians(-70 + 142 * k / 14); d = V(0, math.sin(t), math.cos(t)); at = V(0, hy, 1.72) + d * 0.46
            tube(p, ART2 if k % 2 else ACCENT, [at, at + d * 0.1, at + d * 0.27, at + d * 0.3], [0.042, 0.05, 0.062, 0.05], HEAD, sides=4)
        done('head', p)
        p = P('shoulders', matte)  # (his shoulders are bare but for a strap of dark leather)
        sheet(p, LEATHER, ua(), Sheet((S.x + 0.06, 0, 1.1), (-1, 0, 0.12), UP, 0.14, 0.13, [(0.07, 0.95), (0.0, 1.0), (-0.05, 1.05)], -115, 115), ns=9, rim=SILVER, top_rim=True, rim_w=0.02); done('shoulders', p, mirror=True)
        torso_plates(under=MAIL, breast=SHEET, hoops=0, tassets=0)
        p = P('chest'); skirt_ = Sheet((0, 0, 0), UP, FRONT, 0.315, 0.32, [(0.7, 1.0), (0.58, 1.07), (0.44, 1.17)], 0, 360, back=0.25); sheet(p, MAIL, HIPS, skirt_, ns=20, thick=0.02, rim=RIM, rim_w=0.02); done('chest', p)
        belt(LEATHER, h=0.07, buckle=TRIM)
        arms(cuff=0.15, under=METAL_D, vambrace=ART1)
        p = P('hands')  # dark bracers of three great lapping hoops to over the elbow
        for x, r in ((0.6, 0.15), (0.54, 0.162), (0.48, 0.174)): sheet(p, ART1, la(), Sheet((x, 0, 1.107), (-1, 0, 0), UP, r, r, [(-0.05, 0.92), (0.0, 1.0), (0.045, 1.1)], 0, 360), ns=12, thick=0.03, rim=SILVER, rim_w=0.022)
        done('hands', p, mirror=True)
        legs(under=MAIL, knee=ART1, greave=ART1, flare=0.15)
        bells(ART1, 0.165)

    return join_slots(objs, 'Plate')


def drop(c):  # the preview: his own helmet off under a helm, his spare weapons gone, no cape over the gambeson
    return ['Badge_Shield', 'Rectangle_Shield', 'Spike_Shield', '1H_Sword_Offhand', '2H_Sword', 'Knight_Helmet'] + (['Knight_Cape'] if c in (0, 7, 8) else [])


make_sets('plate', SRC, OUT, CLASSES, PAL, paint_atlas, build, drop, atlas=(1024, 512), shine=(0.2, 0.5), girth=('Knight_Body', 'Knight_ArmLeft', 'Knight_LegLeft'))
