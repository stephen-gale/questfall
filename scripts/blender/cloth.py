# The cloth, on the Mage's body (the Mage, the Priest, the Warlock, and the Shaman's mail till mail has a body of its
# own): eighteen sets, each after one of World of Warcraft's best-remembered cloth sets (our own names and models;
# docs/mechanics.md, Gear looks), as plate.py and leather.py do:
#
#    0 Linen          (1-5)   undyed linen, a headwrap
#    1 Skysilk        (6-10)  after Azure Silk: a sky-blue robe trimmed white, a silk hood, tasselled pads
#    2 Duskweave      (11-15) after Black Mageweave: black cloth, silver trim, angular dark spiked pads
#    3 Umbral         (16-20) after Shadoweave: a violet robe with black side panels, a mask, a gold belt
#    4 Boneshroud     (21-25) after Necropile: a black-teal shroud, bone ribs and spikes, a pale hood
#    5 Spellwarden's  (26-30, the Mage's own) after Magister's (Tier 0): crimson and violet, gold, a flared high collar
#    6 Faithful       (26-30, the Priest's own) after Devout (Tier 0): a lavender robe, a tall mitre, stepped mantles
#    7 Nightwhisper   (26-30, the Warlock's own) after Dreadmist (Tier 0): a violet hood crowned with spikes, bone pads
#    8 Stormcaller's  (26-30, the Shaman's own, mail) after The Elements (Tier 0): blue mail, bronze, forked totem pads
#    9 Starweaver     (the Mage's epic) after Arcanist (Tier 1): violet and gold, a flame-red panel, a finned circlet
#   10 Dawnchoir      (the Priest's epic) after Prophecy (Tier 1): grey-blue, red and gold, two panels by the head
#   11 Hollow Pact    (the Warlock's epic) after Felheart (Tier 1): crimson and gold, fel-green gems, horns and spikes
#   12 Earthcaller    (the Shaman's epic) after Earthfury (Tier 1): violet-black mail veined with lava, stone pauldrons
#   and the Shaman's shared mail, by its class (MAIL_SETS in src/ui/gearLook.ts):
#   13 Ringmail, 14 Chainmail, 15 Scalemail, 16 Banded, 17 Wyrmscale
#
#   python scripts/blender/cloth.py <mage.glb> <out dir> [set ...]
#
# <mage.glb> is the Mage the game draws (mobs/mage/mage.glb on the `models` branch, or a race's mobs/mage_<race>).
# Writes cloth_N.glb (objects Cloth_<slot>), cloth_N_preview.glb and cloth_N.png, as plate.py does.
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
SETS = 18
CLASSES = [int(a) for a in args[2:]] or list(range(SETS))

# ── The sets' palettes ────────────────────────────────────────────────────────────────────────────────────────────
# the cloth, a second cloth (panels, linings), the trim, a dark, the accent, the metal, the mail, the bone, the glow
PAL = [
    dict(cloth=0xc8bc9c, cloth2=0xa89a78, trim=0x9a7a54, dark=0x7a6a50, accent=0x8a5a3a, metal=0x9a8a6a, mail=0x8a8a88, bone=0xe8e0c8, glow=None),      # Linen
    dict(cloth=0x5a9ae0, cloth2=0x3a6ab0, trim=0xeef0f4, dark=0x2a4a80, accent=0xeef0f4, metal=0xd8dce8, mail=0x8a8a88, bone=0xe8e0c8, glow=None),      # Skysilk
    dict(cloth=0x24222a, cloth2=0x3a3842, trim=0xb4b8c4, dark=0x141218, accent=0x5a5866, metal=0xb4b8c4, mail=0x8a8a88, bone=0xe8e0c8, glow=None),      # Duskweave
    dict(cloth=0x8a2aa0, cloth2=0x1e1a24, trim=0xd0a440, dark=0x2a1a34, accent=0x5a1a6a, metal=0xd0a440, mail=0x8a8a88, bone=0xe8e0c8, glow=0xc060ff),  # Umbral
    dict(cloth=0x22302e, cloth2=0x3a4a46, trim=0x9ab0a0, dark=0x101614, accent=0x4a6a5e, metal=0x8a9a92, mail=0x8a8a88, bone=0xd8dcc0, glow=0x7affb0),  # Boneshroud
    dict(cloth=0xb02a2a, cloth2=0x5a2a8a, trim=0xe0b850, dark=0x3a1a2a, accent=0x5a2a8a, metal=0xe0b850, mail=0x8a8a88, bone=0xe8e0c8, glow=0x7ad8ff),  # Spellwarden's
    dict(cloth=0x8a8ac8, cloth2=0xc0c4e8, trim=0xd8c070, dark=0x3a3a6a, accent=0xd8dcf0, metal=0xc8ccec, mail=0x8a8a88, bone=0xe8e0c8, glow=0xfff0a0, hem=0x5a5aa0, thread=0x5a5aa0),  # Faithful
    dict(cloth=0x5a2a7a, cloth2=0x2a1a30, trim=0xd0a440, dark=0x1a1020, accent=0x8a2a6a, metal=0xd0a440, mail=0x8a8a88, bone=0xd8ccb0, glow=0xff3a2a),  # Nightwhisper
    dict(cloth=0x2a4a9a, cloth2=0x6a4a2a, trim=0xc89a4a, dark=0x1a2a50, accent=0x4a7ad0, metal=0xc89a4a, mail=0x3a5ab0, bone=0xe8e0c8, glow=0x7ad8ff),  # Stormcaller's
    dict(cloth=0x6a2a9a, cloth2=0xe0602a, trim=0xe8c050, dark=0x2a1a40, accent=0xa03a2a, metal=0xe8c050, mail=0x8a8a88, bone=0xe8e0c8, glow=0xffa040, hem=0x4a1a70),  # Starweaver
    dict(cloth=0x8a92a8, cloth2=0xb02a2a, trim=0xe0b850, dark=0x4a4a5a, accent=0xb02a2a, metal=0xe0b850, mail=0x8a8a88, bone=0xe8e0c8, glow=0xfff0a0),  # Dawnchoir
    dict(cloth=0xa8321e, cloth2=0x5a1a14, trim=0xe0b040, dark=0x2a1010, accent=0x3a8a2a, metal=0xe0b040, mail=0x8a8a88, bone=0xd8ccb0, glow=0x6aff3a),  # Hollow Pact
    dict(cloth=0x3a1a4a, cloth2=0x5a4a3a, trim=0x8a7a6a, dark=0x1a1018, accent=0x6a2a8a, metal=0x7a7a80, mail=0x4a2a5a, bone=0x8a8680, glow=0xff7a1a),  # Earthcaller
    dict(cloth=0x7a6448, cloth2=0x5a4a36, trim=0x8a7a60, dark=0x3a2e22, accent=0x6a4a30, metal=0x8a8478, mail=0x8c8880, bone=0xd8ccb0, glow=None, hide=0x6a4a2e),   # Ringmail
    dict(cloth=0x2e5a96, cloth2=0x23406a, trim=0xc8ccd4, dark=0x2a2622, accent=0x2e5a96, metal=0xb4bac4, mail=0xa4aab4, bone=0xe8e0c8, glow=None, hide=0x5a3e28),   # Chainmail
    dict(cloth=0x2e6a4a, cloth2=0x24503a, trim=0xd8b050, dark=0x2e2218, accent=0x2e6a4a, metal=0xb88a4a, mail=0xa8743a, tip=0xe8c070, bone=0xe8e0c8, glow=None, hide=0x5e3c24),   # Scalemail
    dict(cloth=0x8a1e22, cloth2=0x5a1a1c, trim=0xc89a48, dark=0x241a1a, accent=0x9a2226, metal=0x565c68, mail=0x5c606a, bone=0xe8e0c8, glow=None, hide=0x3e2a20),   # Banded
    dict(cloth=0x1e4a50, cloth2=0x1a2e34, trim=0xc07a34, dark=0x16201e, accent=0xb0481e, metal=0x8a6a44, mail=0x1f5a5c, tip=0x5ab0a4, bone=0xd8ccb0, glow=0xffa030, hide=0x3a2c26),   # Wyrmscale
]
# Swatches (row, col) on the 8 x 4 atlas (leatherkit.py paints them): cloths, the trim's embroidery, skins of metal and stone
CLOTH, CLOTH_D, TRIM, DARKC, ACCENT, METAL, CLOTH2, DARK = (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)
RUNE, MAIL, LAVA, FLAME, BONE, BROCADE, STONE = (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7)
# (panels, hemmed and stitched: of the cloth, of the second, of the accent; an embroidered border; hide, plain and as a panel; edges' piping)
PANEL, PANEL2, PANEL_A, HEM, LEATHER, PANEL_L, EDGE = (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7)
EDGE_D, STRAP, PLATE, SCALE, CAPE, GEM, BANDED = (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6)


def shade(c, k): return sum(min(255, int(((c >> s) & 255) * k)) << s for s in (16, 8, 0))


def paint_atlas(p):
    c, c2, a, t, hd = p['cloth'], p['cloth2'], p['accent'], p['trim'], p.get('hide', 0x5a4028)
    thread = p.get('thread', t)
    K.paint(CLOTH, woven(c, 11)); K.paint(CLOTH_D, woven(shade(c, 0.62), 12)); K.paint(CLOTH2, woven(c2, 13)); K.paint(ACCENT, woven(a, 14))
    K.paint(DARKC, hide(p['dark'], 15)); K.paint(TRIM, worn(t, 16, 0.6, 1.22, 0.4)); K.paint(METAL, worn(p['metal'], 17, 0.6, 1.25, 0.6))
    K.paint(DARK, lambda u, v: hexc(0x141216)[None, None] * (0.8 + 0.2 * v))
    bone = lambda c, seed: lambda u, v: warm(hexc(c), (0.6 + 0.5 * v) * (1 + (value(u, v, 14, 3, seed) - 0.5) * 0.45))
    K.paint(SPIKE, bone(p['bone'], 21)); K.paint(BONE, bone(p['bone'], 22))
    K.paint(GEM, lambda u, v: hexc(p['glow'] or 0x58d0ff)[None, None] ** 1.6 * (0.45 + 0.6 * v))
    K.paint(PANEL, panel(woven(c, 31, 3), thread, stitch=20)); K.paint(PANEL2, panel(woven(c2, 32, 3), thread, stitch=20)); K.paint(PANEL_A, panel(woven(a, 33, 3), thread, stitch=20))
    K.paint(HEM, embroidered(woven(p.get('hem', c2), 34, 2), t)); K.paint(BROCADE, brocade(woven(c, 35, 3), t))
    K.paint(LEATHER, hide(hd, 36)); K.paint(PANEL_L, panel(hide(hd, 37), p.get('stitch', 0xd8c49a))); K.paint(STRAP, panel(hide(shade(hd, 0.7), 38), p.get('stitch', 0xd8c49a), stitch=26, under=0.01, lip=0.1, top=True))
    for sw in (EDGE, (2, 0)): K.paint(sw, piping(t, 41))
    for sw in (EDGE_D, (3, 7)): K.paint(sw, piping(shade(c, 0.5), 42))
    K.paint(CAPE, panel(woven(p.get('cape', c2), 43, 3), thread, stitch=24, under=0.05))
    K.paint(PLATE, panel(worn(p['metal'], 44), stitch=0)); K.paint(MAIL, rings(p['mail'])); K.paint(SCALE, scales(p['mail'], p.get('tip')))
    K.paint(BANDED, banded(worn(p['metal'], 45, wear=0.4), a))
    d = hide(p['dark'], 51)
    def rune(u, v):  # a band of runes: the dark lining with the trim's marks on it, glowing a little round them
        x = (u * 8) % 1; n = np.floor(u * 8) % 3
        m = ((np.abs(x - 0.5) < 0.07) & (np.abs(v - 0.5) < 0.32)) | ((np.abs(v - 0.3 - 0.18 * n) < 0.05) & (np.abs(x - 0.5) < 0.26)) | ((np.abs(v - (0.25 + 0.5 * np.abs(x - 0.5) * 2)) < 0.06) & (n == 1) & (np.abs(x - 0.5) < 0.3))
        return np.where(m, hexc(t)[None, None] * (0.8 + 0.4 * v), d(u, v) * (1 - 0.5 * (np.abs(np.abs(v - 0.5) - 0.42) < 0.02)))
    K.paint(RUNE, rune)
    K.paint(LAVA, rock(c, p['glow'] or 0xff7a1a, 52)); K.paint(STONE, rock(p['bone'], p['glow'], 53, 0.8))
    f1, f2, base = hexc(c2), hexc(a), woven(a, 54, 3)
    def flame(u, v):  # a panel of flame: bright at the hem, tongues licking up into the darker red, each edged pale
        x = u * 5 + 0.35 * np.sin(v * 9); tongue = 0.32 + 0.4 * (1 - 2 * np.abs((x % 1) - 0.5)) ** 0.8 + 0.12 * np.sin(np.floor(x) * 2.4)
        d = tongue - v; on = d > 0
        hot = f1[None, None] * (0.75 + 0.5 * np.clip(d * 2, 0, 1)) + np.array([0.25, 0.2, 0.03]) * np.clip(d * 1.6, 0, 1)
        out = np.where(on, hot, base(u, v)); return out + 0.35 * np.exp(-(d / 0.02) ** 2)
    K.paint(FLAME, flame)


HX, HY = 0.0, -0.03  # her head's centre (x, y)


# ── The sets ──────────────────────────────────────────────────────────────────────────────────────────────────────
def build(c, rig, mats):
    metal, matte = mats['metal'], mats['matte']
    glow = mats.get('glow')
    objs = {s: [] for s in ('head', 'shoulders', 'chest', 'hands', 'legs', 'feet')}
    def P(slot, m=None): return Part(f'Cloth_{slot}_{len(objs[slot])}', m or matte)
    def done(slot, part, mirror=False):
        fit(part)
        objs[slot].append(part.build())
        if mirror: objs[slot].append(part.build(mirror=True))
    def sh(slot, src, keep, off, sw, axis='z', m=None):
        objs[slot].append(shell(src, keep, off, sw, m or matte, f'Cloth_{slot}_{len(objs[slot])}', axis=axis))
    torso = lambda lo, hi: (lambda q: lo <= q.z <= hi)
    in_arm = lambda lo, hi: (lambda q: lo <= abs(q.x) <= hi)
    in_leg = lambda lo, hi: (lambda q: lo <= q.z <= hi)
    arms = ('Mage_ArmLeft', 'Mage_ArmRight'); legs = ('Mage_LegLeft', 'Mage_LegRight')
    S, UP, FRONT, BACK, LX = SHOULDER, (0, 0, 1), (0, -1, 0), (0, 1, 0), 0.171
    SPINE = {'spine': 0.6, 'chest': 0.4}
    HD = lambda *a, **k: Sheet((HX, HY, 0), UP, FRONT, *a, **k)          # (a sheet round her head)
    BD = lambda *a, front=FRONT, **k: Sheet((0, 0, 0), UP, front, *a, **k)  # (round her body)
    ARM = lambda x, r, rows, a: Sheet((x, 0, 1.107), (-1, 0, 0), (0, 0, 1), r, r, rows, -a, a)  # (round her arm, x along it)
    LEG = lambda rx, ry, rows, a, front=FRONT, **k: Sheet((LX, 0, 0), UP, front, rx, ry, rows, -a, a, **k)

    # ── What the sets share ──
    def curtain(p, sw, a, rows, rim=EDGE, **k):
        """A curtain round the back of her head from a degrees each side of her face, standing off her tied-back hair."""
        sheet(p, sw, HEAD, Sheet((HX, HY, 0), UP, BACK, 0.42, 0.43, [(z, s, max(0.0, min(0.14, (1.62 - z) * 0.5))) for z, s in rows], a - 180, 180 - a, kw=75), ns=13, rim=rim, rim_w=0.022, **k)
    def hood(sw=CLOTH, hem=EDGE, top=2.06, tip=(0, 0.2), mantle=PANEL):
        """A deep hood open round her face, its edge rolled, its cape (mantle: a swatch) over the collar."""
        p = P('head')
        cowl(p, sw, hem, (HX, HY), [(1.24, 0.37, 0.36, 0.61, 34), (1.36, 0.42, 0.44, 0.6, 40), (1.54, 0.445, 0.5, 0.5, 42), (1.72, 0.445, 0.52, 0.45, 36),
                                    (1.86, 0.41, 0.53, 0.42, 20), (1.94, 0.35, 0.48, 0.36, 0), (top - 0.02, 0.2, 0.26, 0.24, 0)], HEAD, cap=top + 0.03, tip=tip)
        if mantle:
            curtain(p, mantle, 24, [(1.32, 0.94), (1.2, 1.04), (1.05, 1.2)], rim=hem)
            for a in (24, 336): m = HD(0.42, 0.42, [], 0, 0); tube(p, hem, [m.at(a, *r) for r in ((1.32, 0.94), (1.2, 1.04), (1.05, 1.2))], [0.018] * 3, HEAD, sides=5)
        done('head', p)
    def mask(sw, hem=EDGE):
        """A cloth over her nose and mouth, folded across, its top edge rolled."""
        p = P('head'); sheet(p, sw, HEAD, HD(0.405, 0.475, [(1.56, 0.98), (1.48, 1.03, 0.03), (1.38, 0.99, 0.025), (1.27, 0.86)], -100, 100, keel=0.035, kw=45), ns=12, rim=hem, top_rim=True, rim_w=0.02, rim_h=0.01); done('head', p)
    def brow(sw, rim=EDGE, m=None, z=1.74, h=0.04, a=180, point=0.0):
        """A band round her brow (point: rising to a peak in front)."""
        p = P('head', m); sheet(p, sw, HEAD, HD(0.4, 0.44, [(z + h, 0.97), (z, 1.02), (z - h, 1.0)], -a, a), ns=16, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.01)
        if point: sheet(p, sw, HEAD, HD(0.41, 0.46, [(z + h + point, 0.93), (z + h, 1.0), (z - h * 1.4, 1.02)], -15, 15, keel=0.02, kw=15), ns=4, thick=0.02)
        done('head', p)

    def pads(n=2, r=0.18, sw=PANEL, rim=EDGE, top=None, lean=0.42, a=112, m=None, crest=None, sleeve=CLOTH, puff=True):
        """Shoulders: a sleeve gathered at the elbow, a padded cap over it and n - 1 cloth panels lapping down the arm."""
        for n_ in arms: sh('shoulders', n_, in_arm(0.0, 0.56), 0.012, sleeve, axis='x', m=metal if sleeve == MAIL else None)
        if puff:
            p = P('shoulders'); sheet(p, sleeve, ua(), ARM(0.42, 0.1, [(-0.07, 0.86), (-0.04, 1.12), (0.03, 1.22), (0.1, 1.05)], 180), ns=12, thick=0.01); done('shoulders', p, mirror=True)
        p = P('shoulders', m); ax = V(lean, 0, 1).normalized()
        for i in range(n - 1, 0, -1):
            x = S.x + 0.04 + 0.05 * i; k = r * (0.86 - 0.08 * i)
            sheet(p, sw, ua(), Sheet((x, 0, 1.1), (-1, 0, 0.12), (0, 0, 1), k, k * 0.88, [(0.08, 0.9), (0.02, 1.0), (-0.05, 1.12)], -a, a), ns=8, rim=rim, rim_w=0.018, rim_h=0.01)
        q = S + V(0.02, 0, -0.04)
        sheet(p, top or sw, ua(), Sheet(q, ax, FRONT, r, r * 1.06, [(r * 0.5, 0.3), (r * 0.45, 0.6), (r * 0.27, 0.88), (r * 0.02, 1.04), (-r * 0.22, 1.12)], 0, 360), ns=12, rim=rim, rim_w=0.022, rim_h=0.012, cap=r * 0.53)
        if crest:
            t = V(1, 0, -lean).normalized()
            sheet(p, crest, ua(), Sheet(q + t * r * 0.02, t, UP, r * 1.09, r * 0.6, [(r * 0.32, 0.95), (0, 1.0), (-r * 0.32, 0.95)], -76, 76), ns=9, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.01)
        done('shoulders', p, mirror=True)

    def body(sw, off, m=None):
        """The underlayer: her body's own shape (none low behind, where her cape hangs close), its pouches in leather."""
        pouch = lambda q: 0.5 < q.z < 0.88 and q.y < -0.215 and abs(q.x) > 0.09
        sh('chest', 'Mage_Body', lambda q: 0.3 <= q.z <= 1.31 and not pouch(q) and not (q.z < 0.62 and q.y > 0.15), off, sw, m=m)
        sh('chest', 'Mage_Body', pouch, off, LEATHER)
    def bodice(under, front=PANEL, rim=EDGE, wrap=True, yoke=None, collar=None, high=0.0, m=None):
        """The body: an underlayer, a robe folded across the breast (wrap: its lapels crossed), a yoke, a standing collar."""
        body(under, 0.018, m)
        rows = [(1.18, 0.76), (1.08, 0.88), (0.97, 0.97), (0.86, 1.0), (0.7, 1.0)]
        p = P('chest')
        if front:
            sheet(p, front, SPINE, BD(0.28, 0.24, rows, -92, 92, front=BACK), ns=8, thick=0.016)
            if wrap:  # (each front cut away towards the throat, the left lapped over the right)
                for q in (-1, 1):
                    L = 3 * (1 + 0.5 * (q > 0)); verts, faces, uvs = [], [], []; nk = 7
                    F = BD(0.284 + 0.006 * (q > 0), 0.312 + 0.008 * (q > 0), rows, 0, 90)
                    inner = [34, 24, 12, 0, -16]
                    grid = [[F.at(q * (i0 + (96 - i0) * k / nk), *r) for k in range(nk + 1)] for i0, r in zip(inner, rows)]
                    for g in grid: verts.extend(g)
                    for i in range(len(rows) - 1):
                        for k in range(nk):
                            b = i * (nk + 1) + k; vv = lambda z: (z - 0.7) / 0.48
                            faces.append((b, b + 1, b + nk + 2, b + nk + 1)); uvs.append([swatch_uv(front, k / nk, vv(rows[i][0])), swatch_uv(front, (k + 1) / nk, vv(rows[i][0])), swatch_uv(front, (k + 1) / nk, vv(rows[i + 1][0])), swatch_uv(front, k / nk, vv(rows[i + 1][0]))])
                    p.add(verts, faces, uvs, SPINE)
                    tube(p, rim, [g[0] for g in grid], [0.02] * len(grid), SPINE, sides=6)
            else: sheet(p, front, SPINE, BD(0.284, 0.312, rows, -92, 92), ns=14, thick=0.018)
        if yoke: sheet(p, yoke, CHEST, BD(0.265, 0.258, [(1.23, 0.9), (1.14, 1.05), (1.04, 1.17)], 0, 360, keel=0.03, kw=50, back=0.185), ns=18, rim=rim, rim_w=0.02, rim_h=0.012)
        if collar: sheet(p, collar, CHEST, BD(0.225, 0.215, [(1.28 + high, 1.1 + high), (1.24, 0.99), (1.18, 1.05)], 46, 314), ns=14, thick=0.02, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.009)
        done('chest', p)

    def robe(over=CLOTH, under=CLOTH2, hem=HEM, bottom=0.14, flare=(0.385, 0.365), gap=20, rim=EDGE):
        """The skirts: an over-robe open in front, bordered, over an under-robe."""
        p = P('chest')
        if under: skirt(p, under, top=0.7, bottom=bottom + 0.02, r_top=(0.288, 0.29), r_bot=(flare[0] - 0.035, flare[1] - 0.03), front_cut=0.0, rings=3, ns=20, back=0.22)
        skirt(p, over, top=0.72, bottom=bottom, r_top=(0.3, 0.315), r_bot=flare, hem=hem, open_=gap if under else 0, edge=rim)
        done('chest', p)
    def stole(sw, w=9, a=19, bottom=0.24, rim=EDGE):
        """Two bands from the shoulders down the front to the shins, fringed."""
        p = P('chest')
        for q in (-1, 1):
            r = sorted((q * (a - w), q * (a + w)))
            sheet(p, sw, CHEST, BD(0.3, 0.335, [(1.2, 0.74), (1.08, 0.89), (0.95, 0.99), (0.7, 1.01)], *r), ns=3, thick=0.012)
            sheet(p, sw, {'hips': 1.0}, BD(0.33, 0.345, [(0.7, 0.98), (0.5, 1.06), (bottom, 1.15)], *r), ns=3, thick=0.012, rim=rim, rim_w=0.025, rim_h=0.008)
        done('chest', p)
    def tabard(sw, w=22, bottom=0.26, rim=EDGE, top=0.68):
        p = P('chest'); sheet(p, sw, {'hips': 1.0}, BD(0.34, 0.345, [(top, 0.98), (0.5, 1.06), (bottom, 1.16)], -w, w), ns=5, thick=0.014, rim=rim, rim_w=0.022, rim_h=0.01); done('chest', p)
    def sash(sw=PANEL2, rim=EDGE, clasp=None, h=0.05, tails=True, z=0.68):
        """A sash wound twice round the waist, its ends hanging at her side, held by a clasp."""
        p = P('chest')
        for dz, k in ((0.022, 1.0), (-0.02, 1.02)): sheet(p, sw, HIPS, BD(0.315 * k, 0.33 * k, [(z + dz + h * 0.62, 0.975), (z + dz, 1.01), (z + dz - h * 0.62, 0.98)], 0, 360, back=0.25), ns=18, thick=0.02)
        if tails:
            for x, L in ((0.13, 0.3), (0.18, 0.23)): sheet(p, sw, HIPS, Sheet((x, -0.31, 0), UP, FRONT, 0.04, 0.03, [(z, 0.9), (z - L * 0.5, 1.0), (z - L, 1.25)], -80, 80), ns=3, thick=0.01, rim=rim, rim_w=0.02, rim_h=0.006)
        done('chest', p)
        if clasp: p = P('chest', metal); sheet(p, clasp, HIPS, BD(0.33, 0.345, [(z + 0.055, 0.98), (z, 1.03), (z - 0.055, 0.98)], -14, 14, keel=0.014, kw=14), ns=4); done('chest', p)
    def belt(sw=STRAP, frame=METAL, z=0.68, h=0.07, plate=None):
        p = P('chest'); sheet(p, sw, HIPS, BD(0.322, 0.325, [(z + h / 2, 0.995), (z, 1.01), (z - h / 2, 1.005)], 0, 360, back=0.254), ns=20, thick=0.045); done('chest', p)
        p = P('chest', metal)
        if plate: sheet(p, plate, HIPS, BD(0.33, 0.338, [(z + 0.055, 0.98), (z, 1.03), (z - 0.055, 0.98)], -17, 17, keel=0.012, kw=17), ns=4)
        else: buckle(p, frame, (0, -0.347, z), FRONT, UP, 0.05, h * 0.62, HIPS)
        done('chest', p)
    def flaps(sw, rim=EDGE, n=3, L=0.2, gap=10, z=0.68, seg=((0, 48), (52, 102), (106, 158)), m=None):
        """Panels hanging from the belt over her hips."""
        p = P('chest', m)
        for q in (-1, 1):
            for i, (a0, a1) in enumerate(seg[:n]):
                l = L * (1 - 0.12 * i)
                sheet(p, sw, HIPS, BD(0.325, 0.325, [(z, 0.98), (z - l * 0.4, 1.06), (z - l, 1.16)], *sorted((q * max(a0, gap), q * a1)), back=0.236), ns=4, thick=0.016, rim=rim, rim_w=0.018, rim_h=0.009)
        done('chest', p)

    def sleeves(sw=PANEL, lining=CLOTH2, rim=EDGE, wide=0.185, glove=CLOTH_D, back_=None):
        """Wide sleeves, longer underneath, falling open at the wrist over close gloves with a panel on the hand."""
        for n in arms: sh('hands', n, in_arm(0.5, 0.98), 0.02, glove, axis='x')
        p = P('hands')
        A = Sheet((0.6, 0, 1.107), (-1, 0, 0), (0, 0, -1), wide, wide, [(0.13, 0.56), (0.04, 0.72), (-0.05, 0.86, 0.02), (-0.13, 1.0, 0.055)], 0, 360, kw=110)
        sheet(p, sw, la(), A, ns=14, thick=0.014, rim=rim, rim_w=0.026, rim_h=0.01)
        B = Sheet((0.6, 0, 1.107), (-1, 0, 0), (0, 0, -1), wide - 0.02, wide - 0.02, [(0.1, 0.6), (-0.115, 0.97, 0.05)], 0, 360, kw=110); sheet(p, lining, la(), B, ns=14, thick=0.004)
        sheet(p, back_ or glove, hand(), ARM(0.82, 0.118, [(0.05, 0.92), (0.0, 1.0), (-0.05, 0.97)], 80), ns=8, rim=rim, rim_w=0.014, rim_h=0.008)
        done('hands', p, mirror=True)
    def gauntlets(sw=MAIL, cuff=PANEL_L, rim=EDGE, hand_=PANEL_L, flare=1.24, m=None, straps=1):
        """Close gloves under a bracer flared at the elbow and strapped, a panel on the back of the hand, a knuckle guard."""
        for n in arms: sh('hands', n, in_arm(0.52, 0.98), 0.02, sw, axis='x', m=m)
        p = P('hands', metal if cuff in (PLATE, METAL) else None)
        sheet(p, cuff, la(), ARM(0.6, 0.118, [(-0.085, 1.0), (0.02, 1.02), (0.1, flare)], 180), ns=12, rim=rim, rim_w=0.02, rim_h=0.012)
        sheet(p, hand_, hand(), ARM(0.79, 0.12, [(0.06, 0.9), (0.0, 1.0), (-0.05, 0.98)], 84), ns=8, rim=rim, rim_w=0.016, rim_h=0.009)
        sheet(p, hand_, hand(), ARM(0.88, 0.121, [(0.035, 0.98), (-0.035, 0.97)], 76), ns=8, thick=0.022)
        for k in range(straps): sheet(p, STRAP, la(), ARM(0.6 + 0.06 * k, 0.128, [(0.016, 1.0), (-0.016, 0.99)], 180), ns=10, thick=0.02)
        done('hands', p, mirror=True)
    def leggings(sw=CLOTH_D, knee=None, rim=EDGE, m=None, wraps=0):
        for n in legs: sh('legs', n, in_leg(0.2, 0.53), 0.018, sw, m=m)
        if not (knee or wraps): return
        p = P('legs', metal if knee in (PLATE, METAL) else None)
        for i in range(wraps): sheet(p, PANEL2, ll() if i < 2 else ul(), LEG(0.1, 0.1, [(0.29 + 0.055 * i, 0.98), (0.245 + 0.055 * i, 1.04)], 180, front=(0.3 * (-1) ** i, -1, 0)), ns=9, thick=0.01)
        if knee:
            sheet(p, knee, ll(), LEG(0.098, 0.1, [(0.31, 0.98), (0.265, 1.03), (0.225, 0.94)], 80, keel=0.012), ns=7, rim=rim, rim_w=0.014, rim_h=0.008)
            sheet(p, knee, ll(), LEG(0.1, 0.106, [(0.365, 0.78), (0.33, 1.06, 0.012), (0.285, 1.04, 0.01)], 74, keel=0.018, kw=50), ns=7, rim=rim, rim_w=0.014, rim_h=0.01)
        done('legs', p, mirror=True)
    def shoes(sw=CLOTH2, rim=EDGE, curl=0.0, toe=PANEL2, cuff=PANEL2, top=0.17, sole=DARK, flare=1.12):
        """Shoes with a sole, a stitched toe (curl: its point turned up) and a folded cuff at the ankle."""
        for n in legs: sh('feet', n, in_leg(-1, max(0.22, top + 0.02)), 0.018, sw)
        p = P('feet')
        if cuff: sheet(p, cuff, ll(), LEG(0.108, 0.106, [(top + 0.02, 1.02), (top - 0.015, flare), (top - 0.07, flare * 1.04)], 180), ns=12, thick=0.018, rim=rim, rim_w=0.016, rim_h=0.009)
        welt(p, sole, LX)
        if toe: sheet(p, toe, {'toes.l': 1.0}, Sheet((LX, -0.19, 0.025), BACK, UP, 0.12, 0.114, [(-0.082, 0.62), (-0.055, 0.88), (0.0, 1.02), (0.035, 1.05)], -92, 92), ns=8, thick=0.01, rim=rim, rim_w=0.014, rim_h=0.007)
        if curl: tube(p, toe or sw, [(LX, -0.22, 0.05), (LX, -0.3, 0.05), (LX, -0.36, 0.075), (LX, -0.375, 0.08 + curl), (LX, -0.35, 0.09 + curl * 1.7)], [0.08, 0.055, 0.035, 0.022, 0.0], {'toes.l': 1.0}, sides=7, squash=(1, 0.7))
        done('feet', p, mirror=True)
    def gem(slot, at, r, bones, mirror=False):
        if not glow: return
        p = P(slot, glow); ball(p, GEM, at, r, bones, rings=3, sides=6); done(slot, p, mirror=mirror)
    def skull(slot, at, k, bones, mirror=False):
        """A small skull facing the front: brow, sockets, jaw."""
        p = P(slot); X = lambda x, y, z: V(*at) + V(x, y, z) * k
        ball(p, BONE, X(0, 0, 0.1), (0.9 * k * 0.1, 0.6 * k * 0.1, 0.8 * k * 0.1), bones, rings=5, sides=9)
        box(p, BONE, X(0, -0.018, 0.018), (0.048 * k, 0.024 * k, 0.034 * k), bones, taper=1.25)
        for q in (-1, 1): tube(p, BONE, [X(0.01 * q, -0.056, 0.112), X(0.045 * q, -0.052, 0.126), X(0.08 * q, -0.025, 0.104)], [0.014 * k, 0.016 * k, 0.01 * k], bones, sides=5); ball(p, DARK, X(0.036 * q, -0.046, 0.09), (0.023 * k, 0.014 * k, 0.02 * k), bones, rings=3, sides=6)
        for j in range(4): box(p, DARK, X(-0.027 + 0.018 * j, -0.042, 0.008), (0.0028 * k, 0.003 * k, 0.018 * k), bones)
        done(slot, p, mirror=mirror)
    def coif(sw=MAIL, m=metal, rim=EDGE_D, top=2.02):
        """A hood of mail close round her head, down over the collar."""
        p = P('head', m)
        cowl(p, sw, rim, (HX, HY), [(1.08, 0.46, 0.44, 0.52, 30), (1.22, 0.41, 0.42, 0.61, 38), (1.4, 0.42, 0.45, 0.58, 48), (1.6, 0.42, 0.46, 0.42, 50), (1.76, 0.41, 0.47, 0.41, 34), (1.84, 0.38, 0.45, 0.38, 0), (1.95, 0.27, 0.32, 0.27, 0)], HEAD, cap=top, r=0.018)
        done('head', p)
    def hauberk(sw=MAIL, bottom=0.36, front=None, yoke=None, rim=EDGE, m=metal, collar=PANEL_L, flare=(0.36, 0.345), cut=0.5):
        """A shirt of mail to the thigh, split in front, belted, with (front) a breast panel over it and (yoke) a collar piece."""
        body(sw, 0.022, m)
        p = P('chest', m); skirt(p, sw, top=0.72, bottom=bottom, r_top=(0.3, 0.31), r_bot=flare, front_cut=cut, rings=3, fold=0.03); done('chest', p)
        p = P('chest', metal if front in (PLATE, METAL, BANDED) else None)
        if front: sheet(p, front, SPINE, BD(0.292, 0.318, [(1.14, 0.82), (1.05, 0.93), (0.94, 1.0), (0.78, 1.01)], -62, 62, keel=0.02), ns=10, thick=0.022, rim=rim, top_rim=True, rim_w=0.02, rim_h=0.012)
        if yoke: sheet(p, yoke, CHEST, BD(0.265, 0.255, [(1.23, 0.88), (1.14, 1.04), (1.03, 1.17)], 0, 360, keel=0.03, kw=50, back=0.185), ns=18, rim=rim, rim_w=0.02, rim_h=0.012)
        if collar: sheet(p, collar, CHEST, BD(0.225, 0.215, [(1.28, 1.06), (1.24, 0.99), (1.17, 1.05)], 46, 314), ns=14, thick=0.02, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.009)
        done('chest', p)

    # ═════════ 0 Linen: a headwrap knotted behind, a wrapped tunic to mid-thigh, a rope belt, bound shins ═════════
    if c == 0:
        p = P('head')
        for z, k, t in ((1.72, 1.0, 0.0), (1.79, 0.98, 0.02)): sheet(p, PANEL, HEAD, HD(0.405, 0.445, [(z + 0.045, 0.96 * k), (z, 1.03 * k, t), (z - 0.045, 0.99 * k)], 0, 360), ns=16, thick=0.02)
        ball(p, PANEL, (0.05, 0.4, 1.74), (0.06, 0.05, 0.05), HEAD, rings=4, sides=7)
        for sx in (1, -1): blade_geo(p, PANEL, (0.05 + 0.03 * sx, 0.42, 1.72), V(0.3 * sx, 0.3, -1), V(1, 0, 0), 0.32, 0.12, t=0.02, bones=HEAD)
        done('head', p)
        pads(2, 0.14, sw=PANEL2, rim=EDGE_D)
        bodice(CLOTH2, front=PANEL, rim=EDGE_D)
        p = P('chest'); skirt(p, CLOTH, top=0.72, bottom=0.4, r_top=(0.3, 0.312), r_bot=(0.345, 0.335), hem=PANEL2, rings=3); done('chest', p)
        p = P('chest')  # the rope, wound twice, knotted
        for dz in (0.015, -0.02): tube(p, EDGE, [V(0.318 * math.sin(a), -(0.33 if math.cos(a) > 0 else 0.258) * math.cos(a), 0.69 + dz + 0.01 * math.sin(2 * a)) for a in np.linspace(0, 2 * math.pi, 19)], [0.017] * 19, HIPS, sides=5)
        for x, L in ((0.05, 0.2), (0.09, 0.15)): tube(p, EDGE, [(0.06, -0.335, 0.68), (x, -0.355, 0.68 - L * 0.6), (x + 0.01, -0.365, 0.68 - L), (x + 0.012, -0.365, 0.65 - L)], [0.017, 0.015, 0.022, 0.012], HIPS, sides=5)
        done('chest', p)
        gauntlets(sw=CLOTH, cuff=PANEL2, rim=EDGE_D, hand_=PANEL2, flare=1.05, straps=0)
        leggings(CLOTH2, wraps=3); shoes(sw=LEATHER, toe=None, cuff=PANEL_L, rim=EDGE_D, top=0.15)

    # ═════════ 1 Skysilk (Azure Silk): a sky-blue robe bordered white, a silk hood, tasselled pads ═════════
    elif c == 1:
        hood(tip=(0, 0.22)); pads(3, 0.175)
        p = P('shoulders')
        for k in range(4):
            y = -0.15 + 0.1 * k; tube(p, EDGE, [S + V(0.13, y, -0.05), S + V(0.165, y, -0.12), S + V(0.17, y, -0.13), S + V(0.175, y, -0.22)], [0.01, 0.022, 0.012, 0.024], ua(), sides=5)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, collar=PANEL2, yoke=BROCADE); robe(BROCADE, CLOTH2); sash(PANEL_A, clasp=METAL)
        sleeves(); leggings(CLOTH_D); shoes(curl=0.05)

    # ═════════ 2 Duskweave (Black Mageweave): black cloth split to the hip, silver trim, blades on the shoulders ═════════
    elif c == 2:
        brow(METAL, METAL, m=metal, h=0.026, point=0.1)
        p = P('head'); curtain(p, PANEL2, 74, [(1.78, 1.0), (1.55, 1.03), (1.35, 1.05), (1.16, 1.2)]); done('head', p)  # a veil behind
        pads(3, 0.185, sw=PANEL2)
        p = P('shoulders', metal)
        for k in range(3): blade_geo(p, METAL, S + V(0.03 + 0.055 * k, -0.02 + 0.06 * k, 0.06 - 0.03 * k), V(0.55 + 0.2 * k, 0.45, 0.8 - 0.15 * k), V(0, 1, 0), 0.27 - 0.035 * k, 0.1, t=0.03, bend=V(0.02, 0.05, 0.05), bones=ua())
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, collar=PANEL2, high=0.03); robe(CLOTH, None, bottom=0.26, flare=(0.37, 0.35)); flaps(PANEL2, n=2, L=0.3, gap=14)
        belt(PANEL2, plate=METAL)
        sleeves(PANEL, wide=0.16, glove=CLOTH2); leggings(CLOTH2, knee=PANEL); shoes(sw=CLOTH, toe=PANEL, cuff=PANEL)

    # ═════════ 3 Umbral (Shadoweave): a violet robe over black, a black hood and violet mask, a gold belt ═════════
    elif c == 3:
        hood(sw=CLOTH2, mantle=PANEL2); mask(PANEL)
        pads(3, 0.195, sw=PANEL2, top=PANEL, crest=HEM)
        p = P('shoulders')
        for (y, L) in ((-0.06, 0.2), (0.08, 0.15)): tube(p, CLOTH2, [S + V(0.05, y, 0.05), S + V(0.09, y * 1.2, 0.05 + L * 0.6), S + V(0.06, y * 1.4, 0.05 + L * 1.25)], [0.045, 0.028, 0.0], ua(), sides=6)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, collar=PANEL2, yoke=PANEL2); robe(BROCADE, CLOTH2, gap=34); stole(PANEL_A, a=26, w=6, bottom=0.3); belt(STRAP, plate=METAL)
        gem('chest', (0, -0.365, 0.68), (0.032, 0.02, 0.032), HIPS)
        sleeves(PANEL, lining=CLOTH2, glove=CLOTH2, wide=0.195); leggings(CLOTH2); shoes(curl=0.06)

    # ═════════ 4 Boneshroud (Necropile): a black-teal shroud, bone ribs and spines, a pale crown on the hood ═════════
    elif c == 4:
        hood(top=2.12, tip=(0, 0.28), hem=EDGE_D)
        p = P('head')  # a crown of finger bones round the hood
        for k in range(7): a = math.radians(-66 + 22 * k); tube(p, BONE, [(0.39 * math.sin(a), HY - 0.5 * math.cos(a), 1.86), (0.45 * math.sin(a), HY - 0.53 * math.cos(a), 1.96), (0.45 * math.sin(a), HY - 0.5 * math.cos(a), 2.06 + 0.05 * math.cos(a))], [0.026, 0.022, 0.0], HEAD, sides=5)
        sheet(p, BONE, HEAD, HD(0.415, 0.53, [(1.89, 0.97), (1.84, 1.02)], -78, 78), ns=12, thick=0.03)
        done('head', p); gem('head', (0, -0.59, 1.88), (0.035, 0.022, 0.04), HEAD)
        pads(3, 0.185, sw=PANEL2, rim=EDGE_D)
        p = P('shoulders')
        for k in range(5):
            y = -0.14 + 0.07 * k; L = 0.16 + 0.08 * math.cos((k - 2) * 0.7)
            tube(p, BONE, [S + V(0.0, y, 0.06), S + V(0.06, y * 1.2, 0.06 + L * 0.7), S + V(0.16, y * 1.35, 0.06 + L * 1.1), S + V(0.25, y * 1.4, 0.06 + L)], [0.026, 0.024, 0.018, 0.0], ua(), sides=5)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, front=PANEL, wrap=False, collar=PANEL_L)
        F = BD(0.302, 0.33, [(1.18, 0.76), (1.08, 0.88), (0.97, 0.97), (0.7, 1.0)], 0, 90); p = P('chest')
        for i in range(4):
            z = 1.05 - 0.07 * i
            for s in (-1, 1): tube(p, BONE, [F.at(s * a, *F.row_at(z - 0.03 * math.sin(math.radians(a * 2))), 0.0) for a in (6, 24, 44, 62)], [0.017, 0.021, 0.016, 0.004], SPINE, sides=5)
            ball(p, BONE, F.at(0, *F.row_at(z), 0.0), (0.025, 0.02, 0.028), SPINE, rings=3, sides=6)
        done('chest', p)
        robe(CLOTH, CLOTH2, gap=26, rim=EDGE_D); belt(STRAP, plate=BONE); skull('chest', (0, -0.375, 0.63), 0.62, HIPS)
        sleeves(PANEL, wide=0.18, rim=EDGE_D, glove=CLOTH2, back_=BONE); leggings(CLOTH_D); shoes(sw=CLOTH, rim=EDGE_D)

    # ═════════ 5 Spellwarden's (Magister's, the Mage's Tier 0): crimson and violet, gold, a flared high collar ═════════
    elif c == 5:
        brow(METAL, METAL, m=metal, h=0.026, point=0.12); gem('head', (0, -0.52, 1.83), (0.034, 0.022, 0.048), HEAD)
        p = P('head')  # the great collar: a crimson fan standing up round the back of her head, gold-edged, violet within
        rows = [(2.06, 1.42), (1.86, 1.36), (1.58, 1.16), (1.3, 0.92), (1.18, 0.95)]
        sheet(p, PANEL, HEAD, HD(0.44, 0.44, rows, 62, 298), ns=14, thick=0.02, rim=None)
        sheet(p, CLOTH2, HEAD, HD(0.425, 0.425, rows, 62, 298), ns=14, thick=0.002)
        R = HD(0.44, 0.44, rows, 62, 298); edge = [R.at(62, *r) for r in rows[::-1]] + [R.at(a, 2.07 + 0.012 * abs(math.sin(math.radians((a - 62) * 3.05))), 1.42, 0) for a in range(72, 298, 11)] + [R.at(298, *r) for r in rows]
        tube(p, EDGE, edge, [0.026] * len(edge), HEAD, sides=6)
        done('head', p)
        pads(3, 0.2, crest=HEM)
        p = P('shoulders', metal); tube(p, TRIM, [S + V(0.05, 0, 0.07), S + V(0.12, 0, 0.17), S + V(0.12, 0, 0.27), S + V(0.07, 0, 0.35)], [0.05, 0.04, 0.026, 0.0], ua(), sides=6); done('shoulders', p, mirror=True)
        bodice(CLOTH2, yoke=HEM, collar=PANEL2); robe(BROCADE, CLOTH2, gap=26); tabard(PANEL2, w=17, bottom=0.24); sash(PANEL2, clasp=METAL)
        gem('chest', (0, -0.31, 1.09), (0.04, 0.022, 0.045), CHEST)
        sleeves(wide=0.2, back_=PANEL2); leggings(CLOTH2); shoes(curl=0.08)

    # ═════════ 6 Faithful (Devout, the Priest's Tier 0): a lavender robe and stole, a tall mitre, stepped mantles ═════════
    elif c == 6:
        p = P('head')  # the mitre: two stiff faces rising to a point, bordered, lappets behind
        for f_, r in ((FRONT, 0.45), (BACK, 0.42)): sheet(p, PANEL, HEAD, Sheet((HX, HY, 0), UP, f_, 0.415, r, [(2.5, 0.05), (2.34, 0.48, -0.03), (2.14, 0.84, -0.03), (1.9, 0.97), (1.72, 1.01)], -90, 90, kw=150), ns=10, thick=0.03, rim=HEM, rim_w=0.07)
        for q in (-1, 1): sheet(p, PANEL2, HEAD, Sheet((0.13 * q, 0.42, 0), UP, BACK, 0.06, 0.03, [(1.76, 0.9), (1.5, 1.0), (1.24, 1.15)], -80, 80), ns=3, rim=EDGE, rim_w=0.03)
        done('head', p)
        p = P('head'); sheet(p, PANEL2, HEAD, HD(0.42, 0.5, [(2.34, 0.5, -0.01), (2.14, 0.84, -0.01), (1.8, 1.0)], -11, 11), ns=3, thick=0.016, rim=EDGE, rim_w=0.02); done('head', p)
        gem('head', (0, -0.5, 1.98), (0.045, 0.025, 0.055), HEAD)
        pads(2, 0.17, sw=PANEL2)
        p = P('shoulders')  # stepped mantles, each stiff and square, a fin at the back
        for j, (w, x) in enumerate(((0.2, 0.02), (0.18, 0.08), (0.155, 0.14))):
            sheet(p, (HEM, PANEL2, PANEL)[j], ua(), Sheet(S + V(x, 0, -0.18 - 0.055 * j), (1, 0, -0.45), UP, w, 0.27 - 0.03 * j, [(-0.05, 0.94), (0.06, 1.02)], -64, 64), ns=6, thick=0.03, rim=EDGE, rim_w=0.02, rim_h=0.01)
        blade_geo(p, PANEL, S + V(0.04, 0.12, 0.05), V(0.35, 0.3, 1), V(1, 0, 0), 0.3, 0.17, t=0.035, bones=ua())
        done('shoulders', p, mirror=True)
        bodice(CLOTH, collar=PANEL2, yoke=PANEL2); robe(CLOTH, CLOTH2, flare=(0.4, 0.38), gap=30); stole(HEM); sash(PANEL2, tails=False, clasp=METAL)
        sleeves(wide=0.2, back_=PANEL2); leggings(CLOTH); shoes(sw=DARKC)

    # ═════════ 7 Nightwhisper (Dreadmist, the Warlock's Tier 0): a violet hood crowned with spikes, skull pads ═════════
    elif c == 7:
        hood(); mask(PANEL2)
        p = P('head')  # a crown of gold-edged spikes fanning up off the hood
        sheet(p, HEM, HEAD, HD(0.42, 0.54, [(1.93, 0.93), (1.87, 1.02), (1.81, 1.03)], -90, 90), ns=12, thick=0.02, rim=EDGE, top_rim=True, rim_w=0.014)
        for k in range(7):
            a = math.radians(-81 + 27 * k); L = 0.42 - 0.07 * abs(k - 3)
            blade_geo(p, PANEL if k % 2 else TRIM, (0.38 * math.sin(a), HY - 0.46 * math.cos(a), 1.9), V(0.55 * math.sin(a), -0.35 * math.cos(a), 1), V(math.cos(a), math.sin(a), 0), L, 0.13, t=0.04, bones=HEAD)
        done('head', p)
        gem('head', (0.13, -0.462, 1.655), (0.04, 0.016, 0.02), HEAD, mirror=True)
        pads(3, 0.19, sw=PANEL2); skull('shoulders', S + V(0.075, -0.13, 0.0), 1.35, ua(), mirror=True)
        p = P('shoulders')
        for y, k in ((-0.02, 1.0), (0.1, 0.75)): tube(p, BONE, [S + V(0.06, y, 0.07), S + V(0.16, y + 0.03, 0.07 + 0.12 * k), S + V(0.2, y - 0.03, 0.07 + 0.25 * k), S + V(0.14, y - 0.12, 0.07 + 0.32 * k)], [0.045 * k, 0.038 * k, 0.025 * k, 0.0], ua(), sides=6)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, yoke=HEM, collar=PANEL2, high=0.02); robe(BROCADE, CLOTH2, flare=(0.4, 0.38), gap=26); tabard(PANEL2, w=17); belt(STRAP, plate=METAL); skull('chest', (0, -0.385, 0.625), 0.7, HIPS)
        sleeves(wide=0.2, glove=CLOTH2, back_=PANEL_A); leggings(CLOTH2); shoes(curl=0.07)

    # ═════════ 8 Stormcaller's (The Elements, the Shaman's Tier 0, mail): blue mail, bronze, forked totem pads ═════════
    elif c == 8:
        p = P('head', metal)  # a bronze-bound cap with a mail curtain and two horns
        sheet(p, PLATE, HEAD, HD(0.42, 0.47, [(2.08, 0.4), (2.0, 0.72), (1.9, 0.92), (1.8, 0.99)], 0, 360), ns=16, cap=2.12)
        sheet(p, TRIM, HEAD, HD(0.425, 0.475, [(1.83, 0.97), (1.76, 1.02), (1.68, 1.02)], 0, 360, keel=0.02), ns=16, rim=TRIM, top_rim=True, rim_w=0.016)
        curtain(p, MAIL, 68, [(1.72, 1.0), (1.5, 1.03), (1.32, 1.04), (1.16, 1.15)])
        for sx in (1, -1): tube(p, BONE, [(0.36 * sx, -0.08, 1.88), (0.5 * sx, -0.08, 1.97), (0.57 * sx, -0.05, 2.1), (0.55 * sx, 0.0, 2.26)], [0.06, 0.048, 0.032, 0.0], HEAD, sides=7); tube(p, TRIM, [(0.35 * sx, -0.08, 1.87), (0.42 * sx, -0.08, 1.91)], [0.075, 0.066], HEAD, sides=7)
        done('head', p)
        pads(3, 0.205, sw=PLATE, m=metal, sleeve=MAIL, puff=False)
        p = P('shoulders')  # a carved totem standing on each, forked, bound with cord
        b = S + V(0.05, 0.05, 0.05)
        for z, r in ((0.0, 0.05), (0.11, 0.043), (0.22, 0.036)): tube(p, LEATHER, [b + V(0, 0, z), b + V(0, 0, z + 0.085), b + V(0, 0, z + 0.1)], [r, r * 0.92, r * 0.8], ua(), sides=7); tube(p, EDGE, [b + V(0, 0, z + 0.092), b + V(0, 0, z + 0.112)], [r * 1.05, r * 1.05], ua(), sides=7)
        for sy in (1, -1): tube(p, BONE, [b + V(0, 0.01 * sy, 0.32), b + V(0, 0.09 * sy, 0.36), b + V(0, 0.13 * sy, 0.44), b + V(0, 0.1 * sy, 0.54)], [0.034, 0.03, 0.02, 0.0], ua(), sides=6)
        done('shoulders', p, mirror=True); gem('shoulders', S + V(0.05, 0.05, 0.42), 0.042, ua(), mirror=True)
        hauberk(front=PLATE, yoke=HEM, bottom=0.34); gem('chest', (0, -0.345, 0.99), (0.05, 0.024, 0.05), CHEST)
        flaps(PANEL_L, n=3, L=0.22, gap=22); tabard(PANEL, w=17, bottom=0.3); belt(STRAP, plate=PLATE)
        gauntlets(cuff=PLATE, hand_=PANEL_L, m=metal); leggings(MAIL, knee=PLATE, m=metal); shoes(sw=LEATHER, toe=PANEL_L, cuff=PANEL_L, top=0.2)

    # ═════════ 9 Starweaver (Arcanist, the Mage's Tier 1): violet and gold, a flame panel, a finned circlet ═════════
    elif c == 9:
        brow(METAL, METAL, m=metal, h=0.03)
        p = P('head', metal)  # gold fins fanned over the brow
        for k in range(5):
            a = math.radians(-44 + 22 * k); L = 0.36 - 0.06 * abs(k - 2)
            blade_geo(p, TRIM, (0.36 * math.sin(a), HY - 0.44 * math.cos(a), 1.77), V(0.5 * math.sin(a), 0.12, 1), V(math.cos(a), math.sin(a), 0), L, 0.13, t=0.035, bones=HEAD)
        done('head', p); gem('head', (0, -0.51, 1.79), (0.042, 0.026, 0.055), HEAD)
        pads(3, 0.21, crest=HEM)
        p = P('shoulders', metal)
        for y, L in ((-0.1, 0.22), (0.0, 0.3), (0.1, 0.22)): blade_geo(p, TRIM, S + V(0.08, y, 0.05), V(0.45, y * 1.5, 1), V(0, 1, 0), L, 0.1, t=0.03, bend=V(0.06, 0, 0), bones=ua())
        done('shoulders', p, mirror=True); gem('shoulders', S + V(0.12, -0.17, 0.0), 0.036, ua(), mirror=True)
        bodice(CLOTH_D, yoke=HEM, collar=PANEL_A, high=0.06); robe(BROCADE, ACCENT, gap=28); tabard(FLAME, w=20, bottom=0.2); sash(PANEL_A, clasp=METAL)
        gem('chest', (0, -0.31, 1.09), (0.045, 0.024, 0.05), CHEST)
        sleeves(PANEL, lining=ACCENT, wide=0.205, back_=PANEL_A); leggings(CLOTH); shoes(sw=CLOTH, toe=PANEL, cuff=PANEL_A, curl=0.09)

    # ═════════ 10 Dawnchoir (Prophecy, the Priest's Tier 1): grey-blue, red and gold, two panels by the head ═════════
    elif c == 10:
        brow(METAL, METAL, m=metal, h=0.028, point=0.1); gem('head', (0, -0.52, 1.82), (0.034, 0.022, 0.045), HEAD)
        p = P('head')  # two red panels framed in gold, standing on rods above each temple, a tassel off each corner
        for sx in (1, -1):
            box(p, PANEL2, (0.36 * sx, -0.02, 2.17), (0.13, 0.022, 0.12), HEAD, taper=1.12)
            f = [V(0.36 * sx + 0.14 * x * (1.12 if z > 0 else 1), -0.02, 2.17 + 0.13 * z) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
            for a_, b_ in zip(f, f[1:]): tube(p, EDGE, [a_, b_], [0.022, 0.022], HEAD, sides=5)
            tube(p, TRIM, [(0.36 * sx, -0.02, 1.74), (0.37 * sx, -0.02, 2.05)], [0.028, 0.022], HEAD, sides=6); ball(p, TRIM, (0.36 * sx, -0.055, 2.17), (0.05, 0.02, 0.05), HEAD, rings=4, sides=8)
            tube(p, EDGE, [(0.5 * sx, -0.02, 2.04), (0.51 * sx, -0.02, 1.95), (0.51 * sx, -0.02, 1.84)], [0.01, 0.024, 0.02], HEAD, sides=5)
        done('head', p)
        pads(2, 0.17, sw=PANEL)
        p = P('shoulders')  # broad gold-edged red plates, swept up at the outer edge
        for j, (w, sw) in enumerate(((0.21, HEM), (0.17, PANEL2))):
            sheet(p, sw, ua(), Sheet(S + V(0.05 + 0.02 * j, 0, 0.0 + 0.03 * j), (1, 0, 0.12), UP, w, 0.09, [(-0.12, 0.92), (0.05, 1.0), (0.15 - 0.03 * j, 1.02, 0.06), (0.21 - 0.05 * j, 1.02, 0.15 - 0.03 * j)], -76, 76, kw=200), ns=8, thick=0.025, rim=EDGE, rim_w=0.022, rim_h=0.012)
        done('shoulders', p, mirror=True)
        bodice(CLOTH, rim=EDGE, collar=PANEL2, yoke=HEM); robe(CLOTH, CLOTH2, flare=(0.4, 0.38), gap=26); stole(PANEL2, w=7); belt(PANEL2, plate=METAL); gem('chest', (0, -0.365, 0.68), (0.034, 0.02, 0.034), HIPS)
        sleeves(PANEL, wide=0.205, back_=PANEL2); leggings(CLOTH); shoes(sw=DARKC)

    # ═════════ 11 Hollow Pact (Felheart, the Warlock's Tier 1): crimson and gold, fel gems, horns and spikes ═════════
    elif c == 11:
        p = P('head')  # a cap of crimson plates, a gold brow, two great ridged horns
        sheet(p, PANEL, HEAD, HD(0.42, 0.47, [(2.08, 0.4), (2.0, 0.72), (1.9, 0.92), (1.78, 1.0)], 0, 360), ns=16, cap=2.12)
        curtain(p, PANEL2, 66, [(1.74, 1.0), (1.52, 1.03), (1.34, 1.04), (1.16, 1.15)])
        sheet(p, HEM, HEAD, HD(0.425, 0.48, [(1.85, 0.96), (1.77, 1.02), (1.69, 1.02)], 0, 360, keel=0.03), ns=16, rim=EDGE, top_rim=True, rim_w=0.016)
        for sx in (1, -1):
            pts = [(0.32 * sx, -0.12, 1.9), (0.48 * sx, -0.12, 2.0), (0.58 * sx, -0.06, 2.16), (0.58 * sx, 0.03, 2.33), (0.5 * sx, 0.08, 2.46), (0.4 * sx, 0.06, 2.53)]
            tube(p, BONE, pts, [0.088, 0.078, 0.062, 0.045, 0.025, 0.0], HEAD, sides=8)
            for i in (0, 1, 2): a_, b_ = V(*pts[i]), V(*pts[i + 1]); r = (0.088, 0.078, 0.062)[i]; tube(p, TRIM if i == 0 else BONE, [a_ + (b_ - a_) * 0.45, a_ + (b_ - a_) * 0.62], [r * 1.12] * 2, HEAD, sides=8)
        done('head', p); gem('head', (0, -0.55, 1.77), (0.045, 0.026, 0.05), HEAD)
        pads(3, 0.21, sw=PANEL, top=PANEL2)
        p = P('shoulders')
        for (y, k) in ((-0.13, 0.75), (-0.03, 1.0), (0.08, 0.85)): tube(p, BONE, [S + V(0.05, y, 0.06), S + V(0.16, y * 1.2, 0.06 + 0.13 * k), S + V(0.2, y * 1.3, 0.06 + 0.27 * k), S + V(0.14, y * 1.4, 0.06 + 0.39 * k)], [0.05 * k, 0.042 * k, 0.026 * k, 0.0], ua(), sides=7)
        done('shoulders', p, mirror=True); gem('shoulders', S + V(0.13, -0.18, -0.02), 0.036, ua(), mirror=True)
        bodice(CLOTH2, yoke=HEM, collar=PANEL2, high=0.05); robe(BROCADE, CLOTH2, flare=(0.4, 0.38), gap=28); tabard(PANEL2, w=18, bottom=0.2); belt(STRAP, plate=METAL)
        skull('chest', (0, -0.31, 0.985), 1.05, CHEST); gem('chest', (0, -0.39, 0.45), (0.036, 0.02, 0.05), HIPS)
        sleeves(wide=0.2, glove=CLOTH2, back_=PANEL_A); leggings(CLOTH2); shoes(curl=0.07)

    # ═════════ 12 Earthcaller (Earthfury, the Shaman's Tier 1, mail): violet-black mail veined with lava, stone pauldrons ═════════
    elif c == 12:
        p = P('head')  # a helm of dark rock cracked with fire, a stone ridge and brow
        sheet(p, LAVA, HEAD, HD(0.43, 0.48, [(2.08, 0.42), (2.0, 0.72), (1.9, 0.92), (1.78, 1.0)], 0, 360), ns=16, cap=2.12)
        curtain(p, LAVA, 60, [(1.82, 0.99), (1.6, 1.03), (1.4, 1.02), (1.22, 1.1)], rim=STONE)
        sheet(p, STONE, HEAD, HD(0.44, 0.5, [(1.86, 0.95), (1.78, 1.05, 0.03), (1.7, 1.02, 0.02)], -92, 92, keel=0.03), ns=9, thick=0.05)
        for k in range(5): box(p, STONE, (0.0, -0.33 + 0.16 * k, 2.02 + 0.1 * math.sin(math.pi * (k + 0.6) / 5)), (0.05, 0.065, 0.06), HEAD, rot=Matrix.Rotation(0.3 * (k - 2), 3, 'X'), taper=0.65)
        done('head', p)
        pads(3, 0.19, sw=PANEL_L, sleeve=MAIL, puff=False)
        p = P('shoulders')  # great broken slabs of stone, cracked and glowing
        for (x, y, z, w, d, h, r, t) in ((0.07, 0.0, 0.1, 0.16, 0.2, 0.1, -16, 0.86), (0.15, -0.09, 0.2, 0.09, 0.09, 0.12, -26, 0.6), (0.11, 0.08, 0.25, 0.1, 0.1, 0.17, -20, 0.5), (0.22, 0.03, 0.09, 0.07, 0.13, 0.09, -38, 0.7)):
            box(p, STONE, S + V(x, y, z), (w, d, h), ua(), rot=Matrix.Rotation(math.radians(r), 3, 'Y') @ Matrix.Rotation(y * 3, 3, 'Z'), taper=t)
        done('shoulders', p, mirror=True)
        hauberk(front=None, yoke=PANEL_L, bottom=0.3)
        p = P('chest')  # slabs of stone strapped over the breast
        for q in (-1, 1): box(p, STONE, (0.095 * q, -0.3, 0.98), (0.085, 0.045, 0.085), CHEST, rot=Matrix.Rotation(0.3 * q, 3, 'Z'), taper=0.85); box(p, STONE, (0.075 * q, -0.315, 0.82), (0.065, 0.04, 0.05), SPINE, rot=Matrix.Rotation(0.25 * q, 3, 'Z'), taper=1.15)
        done('chest', p); gem('chest', (0, -0.35, 0.92), (0.042, 0.026, 0.055), CHEST)
        flaps(LAVA, rim=EDGE_D, n=3, L=0.24, gap=20); tabard(PANEL_A, w=16, bottom=0.24); belt(STRAP, plate=STONE)
        gauntlets(cuff=STONE, hand_=STONE, m=metal, rim=EDGE_D); leggings(MAIL, knee=STONE, m=metal, rim=EDGE_D); shoes(sw=DARKC, toe=STONE, cuff=PANEL_L, top=0.2, rim=EDGE_D)

    # ═════════ 13 Ringmail (the Shaman, 1–10): dull rings over a padded coat, a leather cap ═════════
    elif c == 13:
        p = P('head')
        sheet(p, PANEL_L, HEAD, HD(0.42, 0.46, [(2.06, 0.4), (1.98, 0.72), (1.88, 0.92), (1.76, 1.0)], 0, 360), ns=16, rim=EDGE_D, rim_w=0.03, cap=2.1)
        for a in (0, 90): pts = [V(0.43 * math.sin(math.radians(t)) if a else 0, HY - (0 if a else 0.48 * math.sin(math.radians(t))), 1.78 + 0.33 * math.cos(math.radians(t))) for t in range(-88, 89, 22)]; tube(p, STRAP, pts, [0.022] * len(pts), HEAD, sides=5)
        done('head', p)
        pads(2, 0.16, sw=PANEL_L, rim=EDGE_D, sleeve=MAIL, puff=False)
        hauberk(front=None, collar=PANEL, bottom=0.42, cut=0.0, flare=(0.34, 0.33))
        p = P('chest'); skirt(p, CLOTH, top=0.68, bottom=0.36, r_top=(0.28, 0.29), r_bot=(0.325, 0.315), rings=2, ns=20, hem=PANEL); done('chest', p)
        belt(); gauntlets(cuff=PANEL_L, m=metal, rim=EDGE_D, flare=1.1); leggings(CLOTH, wraps=3); shoes(sw=LEATHER, toe=None, cuff=PANEL_L, rim=EDGE_D)

    # ═════════ 14 Chainmail (11–20): a bright steel hauberk and coif, a blue surcoat ═════════
    elif c == 14:
        coif()
        pads(3, 0.175, sw=PANEL, top=PLATE, m=metal, rim=EDGE, sleeve=MAIL, puff=False)
        hauberk(front=PANEL, bottom=0.34, collar=None); tabard(PANEL, w=24, bottom=0.26)
        p = P('chest', metal); sheet(p, METAL, SPINE, BD(0.3, 0.335, [(1.03, 0.95), (0.95, 1.0), (0.87, 1.0)], -14, 14, keel=0.02, kw=14), ns=4, rim=EDGE, top_rim=True, rim_w=0.014); done('chest', p)
        belt(); gauntlets(cuff=PLATE, hand_=PLATE, m=metal); leggings(MAIL, knee=PLATE, m=metal); shoes(sw=LEATHER, toe=PANEL_L, cuff=PANEL_L, top=0.19)

    # ═════════ 15 Scalemail (21–30): bronze scales edged in gold, a pointed helm with cheek guards ═════════
    elif c == 15:
        p = P('head', metal)
        sheet(p, PLATE, HEAD, HD(0.42, 0.47, [(2.2, 0.24), (2.05, 0.6), (1.92, 0.86), (1.78, 1.0)], 0, 360), ns=16, cap=2.32, rim=EDGE, rim_w=0.03)
        tube(p, TRIM, [(HX, HY, 2.27), (HX, HY, 2.36), (HX, HY, 2.48)], [0.045, 0.03, 0.0], HEAD, sides=7)
        for q in (-1, 1): sheet(p, SCALE, HEAD, HD(0.43, 0.47, [(1.76, 1.01), (1.56, 1.03), (1.36, 0.97)], *sorted((q * 58, q * 106))), ns=5, rim=EDGE, rim_w=0.022)
        curtain(p, SCALE, 102, [(1.76, 1.0), (1.5, 1.03), (1.18, 1.16)])
        done('head', p)
        pads(4, 0.2, sw=SCALE, sleeve=MAIL, puff=False, m=metal); hauberk(sw=SCALE, front=None, yoke=PANEL_L, bottom=0.36)
        flaps(SCALE, n=3, L=0.24, gap=18, m=metal); tabard(PANEL, w=15, bottom=0.28); belt(plate=METAL)
        gauntlets(sw=LEATHER, cuff=SCALE, hand_=PANEL_L); leggings(SCALE, knee=PLATE, m=metal); shoes(sw=LEATHER, toe=SCALE, cuff=PANEL_L, top=0.2)

    # ═════════ 16 Banded (31–40): laced bands of dark steel over crimson, a crested helm ═════════
    elif c == 16:
        p = P('head', metal)
        sheet(p, PLATE, HEAD, HD(0.42, 0.47, [(2.08, 0.42), (2.0, 0.72), (1.9, 0.92), (1.8, 0.99)], 0, 360), ns=16, cap=2.13)
        sheet(p, METAL, HEAD, HD(0.43, 0.48, [(1.84, 0.98), (1.77, 1.06, 0.02), (1.71, 1.14, 0.04)], -80, 80), ns=9, thick=0.03, rim=EDGE, rim_w=0.016)
        for z, k in ((1.78, 1.02), (1.6, 1.1), (1.42, 1.18)): curtain(p, BANDED, 66, [(z, k), (z - 0.22, k + 0.1)])
        tube(p, TRIM, [(0, HY - 0.44, 1.9), (0, HY - 0.3, 2.06), (0, HY, 2.15), (0, HY + 0.3, 2.06), (0, HY + 0.43, 1.88)], [0.02, 0.034, 0.038, 0.034, 0.02], HEAD, sides=6)
        done('head', p)
        p = P('head'); tuft_ring(p, ACCENT, (0, HY + 0.05, 2.17), (0, -0.7, -1), (1, 0, 0), 0.045, 0.27, 0.22, 24, HEAD, flare=0.15, w=0.085); done('head', p)
        pads(4, 0.205, sw=BANDED, m=metal, sleeve=MAIL, puff=False); hauberk(front=BANDED, yoke=PANEL_L, bottom=0.36)
        flaps(BANDED, n=3, L=0.25, gap=14, m=metal); tabard(PANEL_A, w=13, bottom=0.28); belt(PANEL_A, plate=METAL)
        gauntlets(cuff=BANDED, hand_=PLATE, m=metal); leggings(MAIL, knee=PLATE, m=metal); shoes(sw=LEATHER, toe=PLATE, cuff=BANDED, top=0.2)

    # ═════════ 17 Wyrmscale (41–50): a dragon's dark scales, its crest and horns, fins on the shoulders ═════════
    elif c == 17:
        p = P('head')  # the dragon's brow for a helm: a scaled crown, a snout over her brow, horns swept back, a finned crest
        sheet(p, SCALE, HEAD, HD(0.43, 0.48, [(2.07, 0.42), (1.99, 0.72), (1.89, 0.92), (1.78, 1.0)], 0, 360), ns=16, cap=2.11)
        curtain(p, SCALE, 64, [(1.8, 1.0), (1.55, 1.03), (1.34, 1.04), (1.16, 1.16)])
        tube(p, SCALE, [(0, -0.28, 1.98), (0, -0.46, 1.95), (0, -0.6, 1.87), (0, -0.68, 1.8)], [0.2, 0.19, 0.13, 0.05], HEAD, sides=8, squash=(1, 0.55))
        for sx in (1, -1):
            tube(p, BONE, [(0.24 * sx, -0.2, 2.0), (0.36 * sx, 0.0, 2.1), (0.42 * sx, 0.24, 2.2), (0.4 * sx, 0.46, 2.36)], [0.07, 0.055, 0.036, 0.0], HEAD, sides=7)
            for k in range(3): spike(p, ((0.05 + 0.035 * k) * sx, -0.65 + 0.07 * k, 1.8 + 0.02 * k), (0.1 * sx, -0.1, -1), 0.08, 0.017, HEAD, sw=BONE, sides=4)
        for k in range(4): blade_geo(p, PANEL_A, (0, -0.2 + 0.16 * k, 2.06 - 0.03 * abs(k - 1)), V(0, 0.6, 1), V(0, 1, -0.3), 0.24 - 0.02 * k, 0.17, t=0.03, bones=HEAD)
        done('head', p); gem('head', (0.13, -0.5, 1.99), (0.03, 0.022, 0.022), HEAD, mirror=True)
        pads(4, 0.205, sw=SCALE, sleeve=MAIL, puff=False)
        p = P('shoulders')
        for (y, k) in ((-0.1, 0.8), (0.0, 1.0), (0.1, 0.8)): tube(p, BONE, [S + V(0.05, y, 0.06), S + V(0.13, y * 1.2, 0.06 + 0.13 * k), S + V(0.25, y * 1.3, 0.06 + 0.21 * k)], [0.042 * k, 0.03 * k, 0.0], ua(), sides=6)
        done('shoulders', p, mirror=True)
        hauberk(sw=SCALE, front=None, yoke=PANEL_L, bottom=0.34, m=matte); gem('chest', (0, -0.325, 1.08), (0.045, 0.024, 0.045), CHEST)
        flaps(SCALE, n=3, L=0.25, gap=16); tabard(PANEL_A, w=14, bottom=0.26); belt(plate=METAL)
        gauntlets(sw=LEATHER, cuff=SCALE, hand_=SCALE); leggings(SCALE, knee=PLATE); shoes(sw=LEATHER, toe=SCALE, cuff=SCALE, top=0.2)

    own_cape(objs, 'chest', 'Mage_Cape', CAPE, rig, matte, f'Cloth_chest_{len(objs["chest"])}')  # (the game hides hers under it, gearLook.ts)
    return join_slots(objs, 'Cloth')


def drop(c):  # the preview: her book and her own hat gone
    return ['Spellbook', 'Spellbook_open', 'Mage_Hat']


# How far the human Mage's body reaches round each bone (armourkit.py, reach): what a broader race's is measured against.
GIRTH_MAGE = {'chest': (0.231, 0.202, 0.269), 'spine': (0.238, 0.279, 0.238), 'hips': (0.28, 0.251, 0.261), 'upperarm.l': (0.081,), 'lowerarm.l': (0.113,),
              'hand.l': (0.107,), 'upperleg.l': (0.088,), 'lowerleg.l': (0.1,)}
make_sets('cloth', SRC, OUT, CLASSES, PAL, paint_atlas, build, drop, atlas=(1024, 512), shine=(0.35, 0.45),
          girth=('Mage_Body', 'Mage_ArmLeft', 'Mage_LegLeft'), girth_ref=GIRTH_MAGE)
