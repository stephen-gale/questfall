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
#    9 Arcanist       (the Mage's Tier 1) blue and violet, a tall winged crown and fins of amber framed in pale gold
#   10 Prophecy       (the Priest's Tier 1) white, red and bronze, two great red keys behind the head, square black epaulettes
#   11 Felheart       (the Warlock's Tier 1) crimson over carved skulls, horned, great banded spines off the shoulders, fel green
#   12 Earthfury      (the Shaman's Tier 1) an eared cowl with burning eyes, broken lava rock, violet, a skirt of cinders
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
from gnollkit import Part, V, tube, ball, swatch_uv, blade_geo, WEDGE
from armourkit import *
from platekit import Sheet, sheet, patch, ribbon, crest_pad, chest_form, vest, face_helm, worn, value
from leatherkit import *
from tier1kit import *

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
SETS = 29
CLASSES = [int(a) for a in args[2:]] or list(range(SETS))

# ── The sets' palettes ────────────────────────────────────────────────────────────────────────────────────────────
# the cloth, a second cloth (panels, linings), the trim, a dark, the accent, the metal, the mail, the bone, the glow
PAL = [
    dict(cloth=0xc8bc9c, cloth2=0xa89a78, trim=0x9a7a54, dark=0x7a6a50, accent=0x8a5a3a, metal=0x9a8a6a, mail=0x8a8a88, bone=0xe8e0c8, glow=None),      # Linen
    dict(cloth=0x5a9ae0, cloth2=0x3a6ab0, trim=0xeef0f4, dark=0x2a4a80, accent=0xeef0f4, metal=0xd8dce8, mail=0x8a8a88, bone=0xe8e0c8, glow=None),      # Skysilk
    dict(cloth=0x2e2226, cloth2=0x3c2c34, trim=0x9486cc, dark=0x181216, accent=0x6a5a9c, metal=0x9486cc, mail=0x5c4e90, tip=0xa89ce0, bone=0xe8e0c8, glow=None),      # Duskweave
    dict(cloth=0x9a2496, cloth2=0x35333f, trim=0xd0a440, dark=0x23403e, accent=0xc8662c, metal=0xd0a440, mail=0x8a8a88, bone=0xe8e0c8, glow=0xc060ff),  # Umbral
    dict(cloth=0x1e2a2a, cloth2=0x344440, trim=0xb4c8c0, dark=0x101614, accent=0x4a6a5e, metal=0x8a9a92, mail=0x8a8a88, bone=0xd8dcc0, glow=0x7affb0),  # Boneshroud
    dict(cloth=0xb02a2a, cloth2=0x5a2a8a, trim=0xe0b850, dark=0x3a1a2a, accent=0x5a2a8a, metal=0xe0b850, mail=0x8a8a88, bone=0xe8e0c8, glow=0x7ad8ff),  # Spellwarden's
    dict(cloth=0x8a8ac8, cloth2=0xc0c4e8, trim=0xd8c070, dark=0x3a3a6a, accent=0xd8dcf0, metal=0xc8ccec, mail=0x8a8a88, bone=0xe8e0c8, glow=0xfff0a0, hem=0x5a5aa0, thread=0x5a5aa0),  # Faithful
    dict(cloth=0x5a2a7a, cloth2=0x2a1a30, trim=0xd0a440, dark=0x1a1020, accent=0x8a2a6a, metal=0xd0a440, mail=0x8a8a88, bone=0xd8ccb0, glow=0xff3a2a),  # Nightwhisper
    dict(cloth=0x2a4a9a, cloth2=0x6a4a2a, trim=0xc89a4a, dark=0x1a2a50, accent=0x4a7ad0, metal=0xc89a4a, mail=0x3a5ab0, bone=0xe8e0c8, glow=0x7ad8ff),  # Stormcaller's
    dict(cloth=0x2a3aa4, cloth2=0x74328a, trim=0xe0bc7c, dark=0x2a1a40, accent=0xc8702a, metal=0xe0b468, mail=0x8a8a88, bone=0xe8e0c8, glow=0xffb050, hem=0x5a2470, art=9),  # Arcanist
    dict(cloth=0xd2d4de, cloth2=0xb01a20, trim=0xd8a444, dark=0x2a2424, accent=0x8a5e30, metal=0xd8a444, mail=0x8a8a88, bone=0xe8e0c8, glow=0xfff0a0, hem=0x9a1a20, art=10),  # Prophecy
    dict(cloth=0x981822, cloth2=0x38404e, trim=0xdc9a3c, dark=0x22242c, accent=0x3a8a2a, metal=0xdca040, mail=0x8a8a88, bone=0x4a4a56, glow=0x6aff3a, hem=0x38404e, art=11),  # Felheart
    dict(cloth=0x36302f, cloth2=0x5e2a96, trim=0xcc9c40, dark=0x2c282c, accent=0x5e2a96, metal=0x9296a0, mail=0x4a2a5a, bone=0x8a8680, glow=0xff7a1a, hide=0x4a2276, art=12),  # Earthfury
    dict(cloth=0x7a6448, cloth2=0x5a4a36, trim=0x8a7a60, dark=0x3a2e22, accent=0x6a4a30, metal=0x8a8478, mail=0x8c8880, bone=0xd8ccb0, glow=None, hide=0x6a4a2e),   # Ringmail
    dict(cloth=0x2e5a96, cloth2=0x23406a, trim=0xc8ccd4, dark=0x2a2622, accent=0x2e5a96, metal=0xb4bac4, mail=0xa4aab4, bone=0xe8e0c8, glow=None, hide=0x5a3e28),   # Chainmail
    dict(cloth=0x2e6a4a, cloth2=0x24503a, trim=0xd8b050, dark=0x2e2218, accent=0x2e6a4a, metal=0xb88a4a, mail=0xa8743a, tip=0xe8c070, bone=0xe8e0c8, glow=None, hide=0x5e3c24),   # Scalemail
    dict(cloth=0x8a1e22, cloth2=0x5a1a1c, trim=0xc89a48, dark=0x241a1a, accent=0x9a2226, metal=0x565c68, mail=0x5c606a, bone=0xe8e0c8, glow=None, hide=0x3e2a20),   # Banded
    dict(cloth=0x3a4a30, cloth2=0x26301e, trim=0xa88a50, dark=0x1a2016, accent=0x2f6a2c, metal=0x8a7a54, mail=0x74845e, tip=0xc4cca0, bone=0xd8ccb0, glow=0xffd040, hide=0x4c3440),   # Wyrmscale
    # The plain (green) robes, each after one of WoW's green suits, and one more famous blue, Doan's:
    dict(cloth=0x2c8a2c, cloth2=0x1c6a34, trim=0xd8742a, dark=0x1a3a20, accent=0xd8742a, metal=0xd8a440, mail=0x8a8a88, bone=0xe8e0c8, glow=None, hem=0x24802e, hide=0x4a3626),   # Shimmering
    dict(cloth=0x7c1c1c, cloth2=0x4a1216, trim=0xa67cc8, dark=0x241018, accent=0xb02430, metal=0xa67cc8, mail=0x8a8a88, bone=0xe8e0c8, glow=0xff4a3a, hem=0x3a1420, hide=0x3a2020, art=19),   # Doan's
    dict(cloth=0x5e4428, cloth2=0x4a3620, trim=0xc09a34, dark=0x2a2014, accent=0x2c62a8, metal=0xc8a03a, mail=0x8a8a88, bone=0xe8e0c8, glow=0x30b080, hem=0x3a2c1a, hide=0x4a3626, art=20),   # Windchaser
    dict(cloth=0xc02c30, cloth2=0xe6e2ea, trim=0xd8a868, dark=0x1c1a20, accent=0x1e1c22, metal=0x9a9aa4, mail=0x8a8a88, bone=0xe8e0c8, glow=None, hem=0x1a181e, hide=0x2a2226, thread=0xc8c4cc, cape=0xc02c30, art=21),   # Imperial Red
    dict(cloth=0x2f6a94, cloth2=0x24507a, trim=0xd8a83a, dark=0x1c2c48, accent=0x2c3eb0, metal=0xd8a83a, mail=0x8a8a88, bone=0xe8e0c8, glow=None, hem=0x24407c, hide=0x33303a, art=22),   # Arcane
    # The plain (green) mail, and the blue dragonscale:
    dict(cloth=0x4a6a3a, cloth2=0x3a5230, trim=0xa88a44, dark=0x2a3020, accent=0x2c6a68, metal=0x9a8a5a, mail=0x7f9c62, tip=0xd2dcae, bone=0xe8e0c8, glow=0x58d0b0, hide=0x5a4228),   # Turtle Scale
    dict(cloth=0x2f58b0, cloth2=0x4a3a5e, trim=0x8a6440, dark=0x1c2038, accent=0x2c50c0, metal=0x66707e, mail=0x3a68b4, tip=0x9cc4ec, bone=0xe8e0c8, glow=None, hide=0x5c3a26),   # Blue Dragonscale
    dict(cloth=0x24262e, cloth2=0x1c1e26, trim=0x8a90a0, dark=0x16181e, accent=0x2a3c4c, metal=0x33424f, mail=0x4c505c, bone=0xe0d0c0, glow=None, hide=0x2a262a, art=25),   # Ebonhold
    dict(cloth=0x8a2418, cloth2=0x6a1a14, trim=0xcc9a4c, dark=0x3a1410, accent=0xc02822, metal=0xb02420, mail=0x8a2a1c, tip=0xd05030, bone=0xc02a22, glow=None, hide=0x5a2418, art=26),   # Bloodlust
    # the blues' two of mail that had shared the Banded's shape (2026-12-25)
    dict(cloth=0x2c5a30, cloth2=0x245a2a, trim=0xc89a3c, dark=0x141c16, accent=0x2f7a3c, metal=0x2a7040, mail=0x3a8040, bone=0xe0cdb4, glow=None, hide=0x4a3220),   # Green Iron
    dict(cloth=0xece6da, cloth2=0x8a1c20, trim=0xd8b050, dark=0x241414, accent=0xb8202a, metal=0xa8262a, mail=0x8e8a8c, bone=0xe8e0c8, glow=None, hide=0x4a2a1c, cape=0x8a1c20),   # Scarlet
]
# Swatches (row, col) on the 8 x 4 atlas (leatherkit.py paints them): cloths, the trim's embroidery, skins of metal and stone
CLOTH, CLOTH_D, TRIM, DARKC, ACCENT, METAL, CLOTH2, DARK = (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)
RUNE, MAIL, LAVA, FLAME, BONE, BROCADE, STONE = (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7)
# (panels, hemmed and stitched: of the cloth, of the second, of the accent; an embroidered border; hide, plain and as a panel; edges' piping)
PANEL, PANEL2, PANEL_A, HEM, LEATHER, PANEL_L, EDGE = (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7)
EDGE_D, STRAP, PLATE, SCALE, CAPE, GEM, BANDED = (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6)

ART1, ART2, ART3, ART4, ART5, ART6 = RUNE, FLAME, BROCADE, SCALE, BANDED, MAIL  # (what the Tier 1 sets paint their own patterns over)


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
    for sw, fn in ART.get(p.get('art'), {}).items(): K.paint(sw, fn)


# The Tier 1 sets' patterns (tier1kit.py).
_pg, _am, _vi, _bl = 0xe4c48a, 0xcc742a, 0x74328a, 0x2a3aa4
_au, _br, _rd, _wh = 0xd8a444, 0x8a5e30, 0xb01a20, 0xd2d4de
_cr, _sl = 0x981822, 0x7484a4
_pu, _rk, _go = 0x5e2a96, 0x36302f, 0xd0a656
def _lit(c, tip): return lambda u, v: warm(hexc(c), 0.6 + 0.4 * v) * (1 - ss(0.45, 0.95, v)) + hexc(tip)[None, None] * ss(0.45, 0.95, v) * (0.9 + 0.3 * v)  # (a spine glowing towards its tip)
ART = {
    19: {ART1: scrolls(woven(0xb02430, 91, 2), 0x2a1018, reps=3), ART2: worn(0xa67cc8, 92, 0.55, 1.25, 0.3)},
    20: {ART1: scrolls(woven(0x2c62a8, 91, 2), 0xd0a83c, reps=3), ART2: worn(0xb89a34, 92, 0.55, 1.25, 0.3), ART4: chevrons(woven(0x5e4428, 93, 2), (0x2c62a8, 0xc09a34, 0x2c62a8), n=3, w=0.16, slope=-0.6, lo=0.1, hi=0.9)},
    21: {ART1: edge_line(scrolls(woven(0x1c1a20, 91, 2), 0xc0bcc6, reps=4), 0xd8a868, ((0.05, 0.05), (0.95, 0.05)))},
    22: {ART1: scrolls(woven(0x2a66a0, 91, 2), 0xe0b848, reps=2)},
    25: {ART1: worn(0x24323e, 91, 0.5, 1.3), ART2: worn(0x2a3038, 92, 0.6, 1.3)},
    26: {ART1: chevrons(worn(0x9a2c1a, 91, 0.6, 1.15), (0xc04424, 0x5a1810), n=4, w=0.1, slope=0.5), ART2: worn(0xbc2620, 92, 0.6, 1.2)},
    9: {ART1: scrolls(woven(_am, 91, 2), _pg), ART2: scrolls(woven(_vi, 92, 2), _pg), ART3: edge_line(chevrons(woven(_bl, 93, 2), (_pg, _vi, _pg), n=3, w=0.16, slope=-0.5, reps=3, lo=0.05, hi=0.95), _pg, ((0.07, 0.04),)),
        ART4: edge_line(woven(_am, 94, 2), 0x9a4a1a, ((0.33, 0.012), (0.66, 0.012))), ART5: edge_line(worn(_vi, 95, 0.55, 1.2, 0.4), _pg, ((0.12, 0.05), (0.88, 0.05))), CAPE: cape_cloth(woven(_bl, 96, 3), _pg, mark_star)},
    10: {ART1: chevrons(woven(0xa8aab6, 91, 2), (_br, _au, _br, _au), n=4, w=0.17, slope=0.55), ART2: edge_line(worn(0x2e2a2c, 92, 0.55, 1.2, 0.6), 0x55484a, ((0.5, 0.02),)), ART3: studs(edge_line(mix_up(woven(_rd, 93, 2), woven(_br, 94, 2), at=0.42), _au, ((0.05, 0.05), (0.42, 0.04), (0.95, 0.05))), _au, n=5, y=0.23, r=0.17),
         ART4: edge_line(woven(_rd, 95, 2), 0x7a1016, ((0.1, 0.02),)), ART5: chevrons(woven(_rd, 96, 2), (_au,), n=2, w=0.14, slope=0.8), CAPE: cape_cloth(woven(0xb01a20, 97, 3), _au, mark_key)},
    11: {ART1: skulls(_sl, 0x15171e, across=4, down=5), ART2: skulls(_sl, 0x15171e, 0x62f03a, across=2, down=5), ART3: edge_line(chevrons(woven(0x38404e, 93, 2), (_au, 0x3aa02a, _au), n=3, w=0.13, slope=-0.6, reps=3, lo=0.1, hi=0.9), 0xdc9a3c, ((0.06, 0.05), (0.95, 0.04))),
         ART4: worn(0x46d02a, 94, 0.6, 1.3, 0.2), ACCENT: worn(0x7c8cac, 98, 0.6, 1.2, 0.3), ART5: edge_line(woven(_cr, 95, 3), 0xdc9a3c, ((0.1, 0.05), (0.9, 0.05))), CAPE: cape_cloth(woven(_cr, 96, 3), 0xdc9a3c, mark_skull)},
    12: {ART1: mix_up(edge_line(rock(_rk, 0xff6a1a, 91), _go, ((0.0, 0.001),)), woven(_pu, 92, 3), at=0.6, teeth=3, depth=0.16, soft=0.02), ART2: _lit(_rk, 0xffa030), ART3: chevrons(worn(0x63605f, 93), (0xa8a4a2, 0x3a3634), n=5, w=0.09, slope=0.0),
         ART4: edge_line(studs(woven(_pu, 94, 2), _go, n=5, y=0.5, r=0.12), 0x3a1860, ((0.1, 0.03), (0.9, 0.03))), ART5: worn(_go, 95, 0.55, 1.25, 0.5), DARKC: worn(0x3a383e, 96, 0.5, 1.2, 0.5), CAPE: cape_cloth(woven(0x4a2276, 97, 3), 0xe07a24, mark_flame)},
}


HX, HY = 0.0, -0.03  # her head's centre (x, y)


# ── The sets ──────────────────────────────────────────────────────────────────────────────────────────────────────
FORM = {1: hood_form, 4: hood_form, 7: hood_form, 8: helm_form, 12: helm_form, 14: hood_form, 15: helm_form, 16: helm_form, 17: helm_form, **{i: helm_form for i in range(23, 29)}}  # (which sets' helms are bent to a head's shape, armourkit.py)
def build(c, rig, mats):
    metal, matte = mats['metal'], mats['matte']
    glow = mats.get('glow')
    objs = {s: [] for s in SLOTS}
    def P(slot, m=None): return Part(f'Cloth_{slot}_{len(objs[slot])}', m or matte)
    def done(slot, part, mirror=False): lay(objs, slot, part, mirror, FORM.get(c) if slot == 'head' else None)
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

    def robe(over=CLOTH, under=CLOTH2, hem=HEM, bottom=0.14, flare=(0.385, 0.365), gap=20, rim=EDGE, hem_h=0.12):
        """The skirts: an over-robe open in front, bordered, over an under-robe."""
        p = P('chest')
        if under: skirt(p, under, top=0.7, bottom=bottom + 0.02, r_top=(0.288, 0.29), r_bot=(flare[0] - 0.035, flare[1] - 0.03), front_cut=0.0, rings=3, ns=20, back=0.22)
        skirt(p, over, top=0.72, bottom=bottom, r_top=(0.3, 0.315), r_bot=flare, hem=hem, open_=gap if under else 0, edge=rim, hem_h=hem_h)
        done('chest', p)
    def stole(sw, w=9, a=19, bottom=0.24, rim=EDGE):
        """Two bands from the shoulders down the front to the shins, fringed."""
        p = P('chest')
        for q in (-1, 1):
            r = sorted((q * (a - w), q * (a + w)))
            sheet(p, sw, CHEST, BD(0.3, 0.335, [(1.2, 0.74), (1.08, 0.89), (0.95, 0.99), (0.7, 1.01)], *r), ns=3, thick=0.012)
            sheet(p, sw, {'hips': 1.0}, BD(0.33, 0.345, [(0.7, 0.98), (0.5, 1.06), (bottom, 1.15)], *r), ns=3, thick=0.012, rim=rim, rim_w=0.025, rim_h=0.008)
        done('chest', p)
    def tabard(sw, w=22, bottom=0.26, rim=EDGE, top=0.68, k=1.0):
        p = P('chest'); sheet(p, sw, {'hips': 1.0}, BD(0.34 * k, 0.345 * k, [(top, 0.98), (0.5, 1.06), (bottom, 1.16)], -w, w), ns=5, thick=0.014, rim=rim, rim_w=0.022, rim_h=0.01); done('chest', p)
    def sash(sw=PANEL2, rim=EDGE, clasp=None, h=0.05, tails=True, z=0.68):
        """A sash wound twice round the waist, its ends hanging at her side, held by a clasp."""
        p = P('waist')
        for dz, k in ((0.022, 1.0), (-0.02, 1.02)): sheet(p, sw, HIPS, BD(0.315 * k, 0.33 * k, [(z + dz + h * 0.62, 0.975), (z + dz, 1.01), (z + dz - h * 0.62, 0.98)], 0, 360, back=0.25), ns=18, thick=0.02)
        if tails:
            for x, L in ((0.13, 0.3), (0.18, 0.23)): sheet(p, sw, HIPS, Sheet((x, -0.31, 0), UP, FRONT, 0.04, 0.03, [(z, 0.9), (z - L * 0.5, 1.0), (z - L, 1.25)], -80, 80), ns=3, thick=0.01, rim=rim, rim_w=0.02, rim_h=0.006)
        done('waist', p)
        if clasp: p = P('waist', metal); sheet(p, clasp, HIPS, BD(0.33, 0.345, [(z + 0.055, 0.98), (z, 1.03), (z - 0.055, 0.98)], -14, 14, keel=0.014, kw=14), ns=4); done('waist', p)
    def belt(sw=STRAP, frame=METAL, z=0.68, h=0.07, plate=None):
        p = P('waist'); sheet(p, sw, HIPS, BD(0.322, 0.325, [(z + h / 2, 0.995), (z, 1.01), (z - h / 2, 1.005)], 0, 360, back=0.254), ns=20, thick=0.045); done('waist', p)
        p = P('waist', metal)
        if plate: sheet(p, plate, HIPS, BD(0.33, 0.338, [(z + 0.055, 0.98), (z, 1.03), (z - 0.055, 0.98)], -17, 17, keel=0.012, kw=17), ns=4)
        else: buckle(p, frame, (0, -0.347, z), FRONT, UP, 0.05, h * 0.62, HIPS)
        done('waist', p)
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
        p.whole = True; done('hands', p, mirror=True)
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
        p = P(slot, glow); ball(p, GEM, at, r, bones, rings=3, sides=6)
        if bones is SHO: p.anchor = 'upperarm.l'
        done(slot, p, mirror=mirror)
    def skull(slot, at, k, bones, mirror=False):
        """A small skull facing the front: brow, sockets, jaw."""
        p = P(slot); X = lambda x, y, z: V(*at) + V(x, y, z) * k
        ball(p, BONE, X(0, 0, 0.1), (0.9 * k * 0.1, 0.6 * k * 0.1, 0.8 * k * 0.1), bones, rings=5, sides=9)
        box(p, BONE, X(0, -0.018, 0.018), (0.048 * k, 0.024 * k, 0.034 * k), bones, taper=1.25)
        for q in (-1, 1): tube(p, BONE, [X(0.01 * q, -0.056, 0.112), X(0.045 * q, -0.052, 0.126), X(0.08 * q, -0.025, 0.104)], [0.014 * k, 0.016 * k, 0.01 * k], bones, sides=5); ball(p, DARK, X(0.036 * q, -0.046, 0.09), (0.023 * k, 0.014 * k, 0.02 * k), bones, rings=3, sides=6)
        for j in range(4): box(p, DARK, X(-0.027 + 0.018 * j, -0.042, 0.008), (0.0028 * k, 0.003 * k, 0.018 * k), bones)
        if bones is SHO: p.anchor = 'upperarm.l'
        done(slot, p, mirror=mirror)
    def coif(sw=MAIL, m=metal, rim=EDGE_D, top=2.02):
        """A hood of mail close round her head, down over the collar."""
        p = P('head', m)
        cowl(p, sw, rim, (HX, HY), [(1.08, 0.46, 0.44, 0.52, 30), (1.22, 0.41, 0.42, 0.61, 38), (1.4, 0.42, 0.45, 0.58, 48), (1.6, 0.435, 0.485, 0.42, 50), (1.76, 0.435, 0.495, 0.425, 34), (1.84, 0.41, 0.48, 0.405, 0), (1.95, 0.3, 0.36, 0.3, 0)], HEAD, cap=top, r=0.018)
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

    # ── What the Tier 1 sets share ──
    def stand(m=None): p = P('shoulders', m); p.anchor = 'upperarm.l'; return p  # (a shoulder piece that stands beside the head: tier1kit.SHO)
    def crests(sw, rim, layers, back=None, m=None, sleeve=CLOTH, **k):
        """Shoulder plates of their own outline: crest_pad's (at, W, outline, start, end, arch), the outermost first, over a close sleeve."""
        for n_ in arms: sh('shoulders', n_, in_arm(0.0, 0.56), 0.012, sleeve, axis='x', m=metal if sleeve == MAIL else None)
        p = stand(m)
        for at, W, line, a, b, arch in layers: crest_pad(p, sw, rim, S + V(*at), SHO, W, line, a, b, arch, back=back, **k)
        done('shoulders', p, mirror=True)
    def breast(sw, rim=EDGE, m=None, k=1.03, **o):
        """A close-fitting front, muscled, over the underlayer."""
        F = chest_form(k, ry=0.3); p = P('chest', m); vest(p, sw, rim, F, **o); done('chest', p); return F
    def lames(n, r, sw, rim, m=None, sleeve=CLOTH):
        for n_ in arms: sh('shoulders', n_, in_arm(0.0, 0.56), 0.012, sleeve, axis='x')
        p = P('shoulders', m)
        for i in range(n, 0, -1): sheet(p, sw, ua(), Sheet((S.x + 0.05 + 0.05 * i, 0, 1.1), (-1, 0, 0.12), (0, 0, 1), r - 0.012 * i, r * 0.92 - 0.012 * i, [(0.085, 0.92), (0.03, 1.0), (-0.035, 1.07)], -116, 116), ns=9, rim=rim, rim_w=0.02, rim_h=0.01)
        done('shoulders', p, mirror=True)
    def bracer(sw, rim, r=0.158, wide=False, diamond_=None):
        '''A stiff bracer over the sleeve at the elbow, flared, framed at both ends, a diamond on the back of it.'''
        p = P('hands', metal if rim in (METAL, TRIM) else None); w = 0.085 if wide else 0.06
        sheet(p, sw, la(), Sheet((0.575, 0, 1.107), (-1, 0, 0), UP, r, r, [(-w, 0.96), (0.0, 1.0), (w, 1.18)], 0, 360), ns=14, thick=0.02, rim=rim, top_rim=True, rim_w=0.03 if wide else 0.02, rim_h=0.018 if wide else 0.012)
        if diamond_: diamond(p, diamond_, rim, (0.575, -0.02, 1.107 + r * 1.06), (-0.15, -0.1, 1), (1, 0, 0), 0.042, 0.06, la())
        done('hands', p, mirror=True)

    def cuffs(sw, rim=EDGE, diamond_=None):
        '''A robe's bracers: a stiff band clasped round the wide sleeve above where it falls open, proud of it.'''
        p = P('wrists', metal if rim == METAL else None)
        A = Sheet((0.515, 0, 1.107), (-1, 0, 0), UP, 0.142, 0.142, [(-0.05, 1.06), (0.0, 1.0), (0.05, 0.97)], 0, 360); sheet(p, sw, la(), A, ns=14, thick=0.022, rim=rim, top_rim=True, rim_w=0.022, rim_h=0.013)
        if diamond_: diamond(p, diamond_, rim, (0.515, -0.02, 1.107 + 0.155), (-0.05, -0.1, 1), (1, 0, 0), 0.036, 0.055, la())
        done('wrists', p, mirror=True)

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
        p = P('waist')  # the rope, wound twice, knotted
        for dz in (0.015, -0.02): tube(p, EDGE, [V(0.318 * math.sin(a), -(0.33 if math.cos(a) > 0 else 0.258) * math.cos(a), 0.69 + dz + 0.01 * math.sin(2 * a)) for a in np.linspace(0, 2 * math.pi, 19)], [0.017] * 19, HIPS, sides=5)
        for x, L in ((0.05, 0.2), (0.09, 0.15)): tube(p, EDGE, [(0.06, -0.335, 0.68), (x, -0.355, 0.68 - L * 0.6), (x + 0.01, -0.365, 0.68 - L), (x + 0.012, -0.365, 0.65 - L)], [0.017, 0.015, 0.022, 0.012], HIPS, sides=5)
        done('waist', p)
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
        sleeves(); cuffs(PANEL_A); leggings(CLOTH_D); shoes(curl=0.05)

    # ═════════ 2 Duskweave (Black Mageweave): black cloth split to the hip, silver trim, blades on the shoulders ═════════
    elif c == 2:
        brow(METAL, METAL, m=metal, h=0.026, point=0.1)
        p = P('head'); curtain(p, PANEL2, 74, [(1.78, 1.0), (1.55, 1.03), (1.35, 1.05), (1.16, 1.2)]); done('head', p)  # a veil behind
        pads(3, 0.185, sw=PANEL2)
        p = P('shoulders')  # a horn of stiff cloth running out to a point over each
        blade_geo(p, PANEL2, S + V(0.06, 0, 0.05), V(0.9, 0, 0.42), V(0, 1, 0), 0.24, 0.24, t=0.05, bend=V(0, 0, 0.05), bones=ua(), profile=WEDGE)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, collar=PANEL2, high=0.05, wrap=False); robe(CLOTH, CLOTH2, hem=SCALE, hem_h=0.24, gap=0)
        F = BD(0.302, 0.33, [(1.18, 0.76), (1.08, 0.88), (0.97, 0.97), (0.7, 1.0)], 0, 90); p = P('chest')  # lavender scrollwork at the throat, a pointed girdle of scale
        for sx in (-1, 1):
            for z, r in ((1.12, 0.03), (1.055, 0.036), (0.985, 0.028)): tube(p, TRIM, [F.at(sx * (7 + math.degrees(3.1 * r * (1 - math.cos(t)))), *F.row_at(z + r * math.sin(t)), 0.014) for t in np.linspace(0, 1.7 * math.pi, 9)], [0.009] * 9, SPINE, sides=4)
        done('chest', p); belt(PANEL2, plate=METAL, h=0.06); p = P('waist')
        plaque(p, SCALE, TRIM, [(-0.16, 0.09), (0, 0.15), (0.16, 0.09), (0.12, -0.03), (0, -0.15), (-0.12, -0.03)], (0, -0.352, 0.72), (1, 0, 0), (0, 0, 1), HIPS, thick=0.025, rim_w=0.014, rim_h=0.008)
        done('waist', p)
        sleeves(PANEL, wide=0.17, glove=CLOTH2); cuffs(PANEL2, METAL); leggings(CLOTH2, knee=PANEL); shoes(sw=CLOTH, toe=PANEL, cuff=PANEL)

    # ═════════ 3 Umbral (Shadoweave): a violet robe over black, a black hood and violet mask, a gold belt ═════════
    elif c == 3:
        mask(PANEL)  # his own hair over a violet mask
        crests(DARKC, EDGE_D, [((0.12, 0, -0.07), 0.2, [(-1, 0.2), (-0.7, 0.34), (-0.3, 0.22), (0, 0.36), (0.3, 0.22), (0.7, 0.34), (1, 0.2)], (1, -0.35), (1, 0.45), 0.1),  # two dark teal mantles, their edges drawn up into claws
                              ((0.0, 0, 0.03), 0.22, [(-1, 0.26), (-0.75, 0.46), (-0.35, 0.28), (0, 0.5), (0.35, 0.28), (0.75, 0.46), (1, 0.26)], (1, 0.05), (0.7, 1), 0.1)], rim_w=0.022, rim_h=0.01, sleeve=PANEL)
        body(CLOTH2, 0.018); F = breast(CLOTH2, rim=None, neck=0.2, hem=0.7, k=1.09)
        p = P('chest')  # his pale ribbed shirt between the fronts of a long black vest edged in gold
        patch(p, BONE, F, [(-22, 1.2, 0.66), (0, 1.16, 0.66), (22, 1.2, 0.66)], SPINE, nz=10, out=0.016)
        for z in (1.0, 0.93, 0.86, 0.79): ribbon(p, METAL, F, [(-14, z), (0, z - 0.012), (14, z)], 0.008, 0.006, SPINE, side=0, base=0.016)
        for q in (-1, 1):
            E = [(9, 0.95, 0.66), (13, 1.1, 0.66), (24, 1.22, 0.66), (50, 1.2, 0.66)]; E = [(q * a, t, b) for a, t, b in E][::q]; patch(p, PANEL2, F, E, SPINE, nz=10, out=0.03); ribbon(p, EDGE, F, [(q * a, z) for a, z in ((9, 0.68), (9, 0.95), (13, 1.1), (24, 1.21))], 0.018, 0.012, SPINE, side=0, base=0.03)
            sheet(p, PANEL2, {'hips': 1.0}, BD(0.372, 0.378, [(0.7, 0.96), (0.5, 1.05), (0.2, 1.15)], *sorted((q * 7, q * 33))), ns=4, thick=0.014, rim=EDGE, rim_w=0.024, rim_h=0.01)
        sheet(p, PANEL2, CHEST, BD(0.235, 0.225, [(1.33, 1.16), (1.27, 1.02), (1.18, 1.06)], 40, 320), ns=14, thick=0.02, rim=EDGE, top_rim=True, rim_w=0.014)
        done('chest', p); robe(CLOTH, CLOTH2, gap=0); belt(STRAP, plate=METAL)
        gem('waist', (0, -0.372, 0.68), (0.032, 0.02, 0.032), HIPS)
        sleeves(PANEL, lining=CLOTH2, glove=CLOTH2, wide=0.175); cuffs(PANEL2); leggings(CLOTH2); shoes(curl=0.06)

    # ═════════ 4 Boneshroud (Necropile): a black-teal shroud, bone ribs and spines, a pale crown on the hood ═════════
    elif c == 4:
        hood(top=2.12, tip=(0, 0.28), hem=EDGE_D)
        p = P('head')  # a crown of finger bones round the hood
        for k in range(7): a = math.radians(-66 + 22 * k); tube(p, BONE, [(0.39 * math.sin(a), HY - 0.5 * math.cos(a), 1.86), (0.45 * math.sin(a), HY - 0.53 * math.cos(a), 1.96), (0.45 * math.sin(a), HY - 0.5 * math.cos(a), 2.06 + 0.05 * math.cos(a))], [0.026, 0.022, 0.0], HEAD, sides=5)
        sheet(p, BONE, HEAD, HD(0.415, 0.53, [(1.89, 0.97), (1.84, 1.02)], -78, 78), ns=12, thick=0.03)
        done('head', p); gem('head', (0, -0.59, 1.88), (0.035, 0.022, 0.04), HEAD)
        pads(3, 0.185, sw=PANEL2, rim=EDGE_D)
        p = P('shoulders')
        for y, L in ((-0.1, 0.13), (0.0, 0.18), (0.1, 0.13)): blade_geo(p, PANEL2, S + V(0.06, y, 0.05), V(0.8, y * 2, 0.7), V(0, 1, 0), L, 0.11, t=0.035, bend=V(0, 0, 0.03), bones=ua(), profile=WEDGE); tube(p, TRIM, [S + V(0.06, y, 0.075), S + V(0.06 + L * 0.62, y * 1.4, 0.07 + L * 0.72)], [0.012, 0.0], ua(), sides=4)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, front=None, collar=PANEL_L); F = breast(PANEL, rim=TRIM, neck=0.15, hem=0.72, w=0.016); p = P('chest')
        for i in range(3):  # silver boning down the breast, curving in to points at the waist
            for s in (-1, 1): tube(p, TRIM, [F.at(s * a, *F.row_at(z), 0.012) for a, z in ((12 + 15 * i, 1.13 - 0.02 * i), (22 + 15 * i, 1.02 - 0.03 * i), (12 + 9 * i, 0.9 - 0.02 * i), (3 + 3 * i, 0.8 - 0.01 * i))], [0.012, 0.018, 0.014, 0.004], SPINE, sides=5)
        done('chest', p)
        robe(CLOTH, CLOTH2, gap=0, rim=EDGE_D); p = P('chest'); F = BD(0.335, 0.34, [(0.72, 0.98), (0.55, 1.05), (0.3, 1.13)], -180, 180, back=0.27)
        for q in (-1, 1):  # an overskirt in two pale-edged points, cut away in front
            E = [(q * a, 0.72, b) for a, b in ((6, 0.62), (24, 0.5), (48, 0.36), (70, 0.46), (100, 0.56), (150, 0.6))][::q]; patch(p, PANEL2, F, E, HIPS, nz=5, step=9, thick=0.016); ribbon(p, TRIM, F, [(a, b) for a, _, b in E], 0.018, 0.01, HIPS)
        done('chest', p); belt(STRAP, plate=BONE); skull('chest', (0, -0.375, 0.63), 0.62, HIPS)
        sleeves(PANEL, wide=0.18, rim=EDGE_D, glove=CLOTH2, back_=BONE); cuffs(PANEL_L, BONE); leggings(CLOTH_D); shoes(sw=CLOTH, rim=EDGE_D)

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
        sleeves(wide=0.2, back_=PANEL2); cuffs(HEM, diamond_=GEM); leggings(CLOTH2); shoes(curl=0.08)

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
        sleeves(wide=0.2, back_=PANEL2); cuffs(HEM); leggings(CLOTH); shoes(sw=DARKC)

    # ═════════ 7 Nightwhisper (Dreadmist, the Warlock's Tier 0): a violet hood crowned with spikes, skull pads ═════════
    elif c == 7:
        hood(); mask(PANEL2)
        p = P('head')  # a crown of gold-edged spikes fanning up off the hood
        sheet(p, HEM, HEAD, HD(0.42, 0.54, [(1.93, 0.93), (1.87, 1.02), (1.81, 1.03)], -90, 90), ns=12, thick=0.02, rim=EDGE, top_rim=True, rim_w=0.014)
        for k in range(7):
            a = math.radians(-81 + 27 * k); L = 0.42 - 0.07 * abs(k - 3)
            blade_geo(p, PANEL if k % 2 else TRIM, (0.38 * math.sin(a), HY - 0.46 * math.cos(a), 1.9), V(0.55 * math.sin(a), -0.35 * math.cos(a), 1), V(math.cos(a), math.sin(a), 0), L, 0.13, t=0.04, bones=HEAD)
        done('head', p)
        pads(3, 0.19, sw=PANEL2); skull('shoulders', S + V(0.075, -0.13, 0.0), 1.35, ua(), mirror=True)
        p = P('shoulders')
        for y, k in ((-0.02, 1.0), (0.1, 0.75)): tube(p, BONE, [S + V(0.06, y, 0.07), S + V(0.16, y + 0.03, 0.07 + 0.12 * k), S + V(0.2, y - 0.03, 0.07 + 0.25 * k), S + V(0.14, y - 0.12, 0.07 + 0.32 * k)], [0.045 * k, 0.038 * k, 0.025 * k, 0.0], ua(), sides=6)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, yoke=HEM, collar=PANEL2, high=0.02); robe(BROCADE, CLOTH2, flare=(0.4, 0.38), gap=26); tabard(PANEL2, w=17); belt(STRAP, plate=METAL); skull('chest', (0, -0.385, 0.625), 0.7, HIPS)
        sleeves(wide=0.2, glove=CLOTH2, back_=PANEL_A); cuffs(PANEL2, METAL); leggings(CLOTH2); shoes(curl=0.07)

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

    # ═════════ 9 Arcanist (the Mage's Tier 1): a tall winged crown, amber fins in pale gold, blue and violet ═════════
    elif c == 9:
        p = P('head')  # the crown: a violet cap rising to a peak behind the brow, a hooked amber wing standing up each side
        brow_ = HD(0.41, 0.45, [(1.82, 0.97), (1.75, 1.02), (1.68, 1.0)], -180, 180, keel=0.015); sheet(p, HEM, HEAD, brow_, ns=18, rim=EDGE, top_rim=True, rim_w=0.018)
        peak = HD(0.41, 0.42, [(2.36, 0.12, 0.2), (2.22, 0.5, 0.09), (2.04, 0.82, 0.03), (1.88, 0.98), (1.78, 1.0)], -54, 54, kw=70); sheet(p, PANEL2, HEAD, peak, ns=9, thick=0.05, rim=EDGE, rim_w=0.03)
        for a in (-54, -18, 18, 54): tube(p, EDGE, [peak.at(a, *r, 0.012) for r in peak.rows[::-1]], [0.02, 0.018, 0.018, 0.018, 0.014], HEAD, sides=5)
        done('head', p)
        fin = [(-0.07, -0.14), (0.06, -0.2), (0.14, -0.04), (0.16, 0.1), (0.31, 0.06), (0.36, 0.19), (0.22, 0.28), (0.22, 0.4), (0.36, 0.5), (0.29, 0.64), (0.1, 0.56), (0.01, 0.42), (-0.03, 0.2)]
        p = P('head'); plaque(p, ART4, TRIM, fin, (0.33, HY - 0.16, 1.88), (1, 0.25, 0), (0, 0.06, 1), HEAD, thick=0.045, rim_w=0.034, rim_h=0.014); done('head', p, mirror=True)
        gem('head', brow_.at(0, *brow_.row_at(1.78), 0.03), (0.045, 0.026, 0.06), HEAD)
        lames(2, 0.18, ART5, EDGE, sleeve=CLOTH)
        q = V(0.44, 0, 1.13); p = stand()
        sheet(p, PANEL2, SHO, Sheet(q, V(0.42, 0, 1), FRONT, 0.2, 0.225, [(0.13, 0.32), (0.11, 0.62), (0.06, 0.9), (0.0, 1.05), (-0.06, 1.14)], 0, 360), ns=16, rim=TRIM, rim_w=0.035, rim_h=0.016, cap=0.14)
        for a, L, y in ((72, 0.42, 0.06), (38, 0.4, 0.0), (6, 0.33, -0.06)):  # (hooked fins, fanned)
            d = V(math.cos(math.radians(a)), 0, math.sin(math.radians(a)))
            f = [(0, -0.055), (0.45, -0.075), (0.5, -0.19), (0.68, -0.2), (0.7, -0.07), (1.0, -0.03), (0.94, 0.1), (0.66, 0.07), (0.45, 0.08), (0, 0.06)]
            plaque(p, ART4, TRIM, [(x * L, z) for x, z in f], q + d * 0.08 + V(0, y, 0.02), d, V(0, 1, 0).cross(d) * -1, SHO, thick=0.035, rim_w=0.024, rim_h=0.01)
        done('shoulders', p, mirror=True); gem('shoulders', q + V(0.05, -0.235, 0.0), (0.04, 0.026, 0.05), SHO, mirror=True)
        bodice(CLOTH, wrap=False, front=PANEL, collar=PANEL2, high=0.05)
        F = BD(0.3, 0.325, [(1.17, 0.8), (1.05, 0.93), (0.95, 0.99), (0.72, 1.01)], -90, 90)
        robe(CLOTH, CLOTH2, hem=ART3, flare=(0.4, 0.38), gap=26, hem_h=0.24); tabard(ART2, w=22, bottom=0.17)
        p = P('chest')  # an amber corset to the breast, framed and boned in gold, points of gold at its top
        sheet(p, ART1, SPINE, BD(0.302, 0.328, [(1.1, 0.88), (1.0, 0.965), (0.88, 1.0), (0.7, 1.01)], -44, 44, keel=0.012), ns=9, thick=0.022, rim=EDGE, top_rim=True, rim_w=0.02)
        for a in (-44, -16, 16, 44): tube(p, TRIM, [F.at(a, *F.row_at(z), 0.022) for z in (0.72, 0.86, 1.0, 1.13)], [0.015, 0.014, 0.016, 0.0], SPINE, sides=5)
        done('chest', p)
        p = P('chest', metal)  # a looped gold clasp
        B = BD(0.33, 0.345, [(0.74, 0.985), (0.68, 1.01), (0.62, 1.0)], 0, 360, back=0.25); sheet(p, PANEL2, HIPS, B, ns=20, thick=0.03, rim=TRIM, top_rim=True, rim_w=0.018)
        for a in (-26, 26): emblem(p, CLOTH2, B, 0.68, a, 0.075, 0.05, HIPS, TRIM, out=0.025)
        emblem(p, ACCENT, B, 0.68, 0, 0.075, 0.1, HIPS, TRIM, out=0.04); done('chest', p); gem('chest', B.at(0, *B.row_at(0.68), 0.06), (0.032, 0.02, 0.045), HIPS)
        sleeves(PANEL, lining=ACCENT, wide=0.185, glove=CLOTH2, back_=PANEL2); bracer(ART5, TRIM, diamond_=ART4)
        leggings(CLOTH2); shoes(sw=CLOTH2, toe=PANEL2, cuff=PANEL2, curl=0.07)

    # ═════════ 10 Prophecy (the Priest's Tier 1): two great red keys behind the head, square epaulettes, bronze chevrons ═════════
    elif c == 10:
        brow(METAL, METAL, m=metal, h=0.024, point=0.07)
        key = [(0.0, -0.35), (0.21, -0.35), (0.21, 0.2), (0.33, 0.2), (0.33, 0.0), (0.54, 0.0), (0.54, 0.44), (0.0, 0.44)]
        p = P('head'); plaque(p, ART4, TRIM, key, (0.055, HY + 0.36, 1.98), (1, -0.18, 0), (0, 0.05, 1), HEAD, thick=0.06, rim_w=0.042, rim_h=0.016); done('head', p, mirror=True)
        p = P('head', metal); tube(p, TRIM, [(-0.28, HY + 0.38, 1.76), (0, HY + 0.47, 1.76), (0.28, HY + 0.38, 1.76)], [0.03, 0.035, 0.03], HEAD, sides=6); done('head', p)
        gem('head', (0, -0.52, 1.8), (0.034, 0.022, 0.045), HEAD)
        lames(2, 0.18, ART4, EDGE, sleeve=CLOTH)
        q = V(0.44, 0, 1.08); d = V(0.62, 0, 1).normalized(); p = stand()  # arched square epaulettes, black in heavy gold, one over the other
        for k, (w_, r, o, sw) in enumerate(((0.24, 0.25, -0.03, ART4), (0.21, 0.225, 0.045, ART2))):
            E_ = Sheet(q + d * o, (0, -1, 0), d, r, r * 0.8, [(w_, 0.94), (w_ * 0.5, 1.0), (-w_ * 0.5, 1.0), (-w_, 0.94)], -74, 74); sheet(p, sw, SHO, E_, ns=9, thick=0.05, rim=TRIM, top_rim=True, rim_w=0.034, rim_h=0.018)
            for a in (-74, 74): tube(p, TRIM, [E_.at(a, *r_, 0.0) for r_ in E_.rows], [0.03] * 4, SHO, sides=6)
        for a in (-24, 24): tube(p, TRIM, [E_.at(a, *r_, 0.006) for r_ in E_.rows], [0.016] * 4, SHO, sides=5)
        for y in (-0.225,): ball(p, TRIM, q + d * 0.17 + V(0, y, 0), (0.055, 0.03, 0.055), SHO, rings=4, sides=10); ball(p, DARK, q + d * 0.17 + V(0, y - 0.016, 0), (0.036, 0.03, 0.036), SHO, rings=4, sides=10)
        done('shoulders', p, mirror=True)
        bodice(CLOTH, wrap=False, front=PANEL, collar=PANEL2, high=0.03)
        F = BD(0.302, 0.328, [(1.17, 0.8), (1.05, 0.93), (0.95, 0.99), (0.72, 1.01)], -90, 90)
        robe(CLOTH, ART1, hem=ART3, flare=(0.4, 0.38), gap=30, hem_h=0.34); tabard(ART1, w=30, bottom=0.2)
        p = P('chest')  # a red stole down the breast, a gold V at its throat, black stones in gold either side
        sheet(p, ART5, SPINE, BD(0.304, 0.33, [(1.16, 0.81), (1.05, 0.935), (0.95, 0.99), (0.7, 1.01)], -13, 13), ns=4, thick=0.02, rim=EDGE, rim_w=0.02)
        for q_ in (-1, 1):
            tube(p, TRIM, [F.at(q_ * a, *F.row_at(z), 0.02) for a, z in ((44, 1.17), (30, 1.12), (16, 1.0), (13, 0.72))], [0.022] * 4, SPINE, sides=6)
            for z in (1.03, 0.9): c_ = F.at(q_ * 34, *F.row_at(z), 0.012); ball(p, TRIM, c_, (0.05, 0.028, 0.062), SPINE, rings=4, sides=10); ball(p, DARK, c_ + V(0.006 * q_, -0.014, 0), (0.034, 0.026, 0.045), SPINE, rings=4, sides=10)
        done('chest', p)
        p = P('chest', metal); B = BD(0.33, 0.345, [(0.74, 0.985), (0.68, 1.01), (0.62, 1.0)], 0, 360, back=0.25); sheet(p, PANEL_A, HIPS, B, ns=20, thick=0.03, rim=TRIM, top_rim=True, rim_w=0.022)
        for a in (-52, -28, 28, 52): emblem(p, TRIM, B, 0.68, a, 0.03, 0.04, HIPS, METAL)
        emblem(p, CLOTH2, B, 0.67, 0, 0.09, 0.075, HIPS, TRIM, out=0.035, pts=((0, -1.2), (0.8, -0.3), (1, 0.8), (-1, 0.8), (-0.8, -0.3))); done('chest', p); gem('chest', B.at(0, *B.row_at(0.68), 0.055), (0.03, 0.02, 0.035), HIPS)
        sleeves(PANEL, lining=CLOTH2, wide=0.185, glove=DARKC, back_=PANEL2); bracer(ART4, TRIM, diamond_=TRIM)
        leggings(CLOTH); shoes(sw=ACCENT, toe=PANEL_A, cuff=PANEL_A)

    # ═════════ 11 Felheart (the Warlock's Tier 1): horned, great banded spines off the shoulders, skulls and fel green ═════════
    elif c == 11:
        brow(HEM, METAL, h=0.045)
        p = P('head')  # two dark ridged horns curling up from the brow, gold at the root
        for sx in (1, -1): great_horn(p, BONE, (0.27 * sx, HY - 0.25, 1.84), (0.95 * sx, -0.35, 0.75), 0.66, 0.085, HEAD, curl=(-1.7 * sx, 0.5, 1.7), sides=9, n=8, bands=((0.06, TRIM, 1.25, 0.09), (0.24, BONE, 1.14, 0.05), (0.38, BONE, 1.14, 0.05), (0.52, BONE, 1.14, 0.05)))
        done('head', p); gem('head', (0, -0.51, 1.75), (0.05, 0.028, 0.055), HEAD)
        lames(3, 0.19, PANEL, EDGE, sleeve=CLOTH)
        q = V(0.44, 0, 1.12); ax = V(0.45, 0, 1); p = stand()  # pads carved all over with skulls, a gold yoke crossing them
        PD = Sheet(q, ax, FRONT, 0.23, 0.25, [(0.14, 0.3), (0.12, 0.62), (0.065, 0.9), (0.0, 1.05), (-0.07, 1.14)], 0, 360); sheet(p, ART1, SHO, PD, ns=16, rim=TRIM, rim_w=0.04, rim_h=0.018, cap=0.155)
        t = V(1, 0, -0.45).normalized(); sheet(p, ART5, SHO, Sheet(q + t * 0.03, t, UP, 0.262, 0.175, [(0.055, 0.96), (0, 1.0), (-0.055, 0.96)], -88, 88), ns=10, thick=0.03, rim=TRIM, top_rim=True, rim_w=0.02, rim_h=0.012)
        jags(p, TRIM, PD, -0.06, [(a, 0.1) for a in (20, 55, 90, 125, 160)], 0.1, 0.13, SHO, d=(-0.5, 1), t=0.035)
        for (x, y, d, L, r) in ((0.05, 0.09, (0.5, 0.3, 1), 0.66, 0.082), (0.11, 0.0, (1, 0.05, 0.75), 0.56, 0.074), (0.1, -0.13, (0.75, -0.5, 0.75), 0.36, 0.055)):  # (three great spines, ringed in gold and fel green)
            great_horn(p, BONE, q + V(x, y, 0.07), d, L, r, SHO, curl=(-0.35, 0, 0.55), sides=9, n=7, bands=((0.07, TRIM, 1.3, 0.08), (0.3, TRIM, 1.2, 0.2), (0.3, ART4, 1.3, 0.1), (0.52, TRIM, 1.2, 0.035)))
        skull3(p, ACCENT, DARK, q + V(0.05, -0.25, 0.01), 1.05, SHO, n=(0.25, -1, 0.25), eyes=ART4, jaw=False); done('shoulders', p, mirror=True)
        bodice(CLOTH, wrap=False, front=PANEL, collar=PANEL2, high=0.07)
        F = BD(0.302, 0.328, [(1.17, 0.8), (1.05, 0.93), (0.95, 0.99), (0.72, 1.01)], -90, 90)
        robe(CLOTH, CLOTH2, hem=ART3, flare=(0.405, 0.385), gap=30, hem_h=0.2); tabard(ART2, w=24, bottom=0.15)
        p = P('chest')  # a carved panel down the breast in curling gold, green stones set down it
        sheet(p, ART1, SPINE, BD(0.304, 0.33, [(1.12, 0.86), (1.02, 0.955), (0.9, 1.0), (0.7, 1.01)], -24, 24), ns=6, thick=0.022, rim=EDGE, top_rim=True, rim_w=0.02)
        for q_ in (-1, 1):
            tube(p, TRIM, [F.at(q_ * a, *F.row_at(z), 0.025) for a, z in ((56, 1.17), (40, 1.08), (27, 0.98), (24, 0.86), (30, 0.74))], [0.012, 0.024, 0.024, 0.022, 0.012], SPINE, sides=6)
            tube(p, TRIM, [F.at(q_ * a, *F.row_at(z), 0.02) for a, z in ((27, 0.96), (44, 0.95), (58, 1.0))], [0.022, 0.018, 0.0], SPINE, sides=6)
        skull3(p, ACCENT, DARK, F.at(0, *F.row_at(0.94), 0.015), 0.95, SPINE, eyes=ART4); done('chest', p)
        for z, h in ((1.1, 0.045),): p = P('chest', glow); emblem(p, GEM, F, z, 0, 0.034, h, CHEST, TRIM, out=0.03); done('chest', p)
        p = P('chest', metal); B = BD(0.33, 0.345, [(0.74, 0.985), (0.68, 1.01), (0.62, 1.0)], 0, 360, back=0.25); sheet(p, PANEL2, HIPS, B, ns=20, thick=0.03, rim=TRIM, top_rim=True, rim_w=0.022)
        for a in (-60, -34, 34, 60): emblem(p, ART4, B, 0.68, a, 0.036, 0.045, HIPS, TRIM)
        emblem(p, PANEL2, B, 0.66, 0, 0.095, 0.11, HIPS, TRIM, out=0.035); done('chest', p); gem('chest', B.at(0, *B.row_at(0.66), 0.055), (0.036, 0.022, 0.05), HIPS)
        sleeves(PANEL, lining=CLOTH2, wide=0.185, glove=CLOTH, back_=PANEL2); bracer(ART1, TRIM, diamond_=ART4)
        leggings(CLOTH2); shoes(sw=CLOTH2, toe=PANEL2, cuff=PANEL2, curl=0.05)

    # ═════════ 12 Earthfury (the Shaman's Tier 1): an eared cowl with burning eyes, broken lava rock, violet, cinders ═════════
    elif c == 12:
        p = P('head', metal)  # a cowl of dark plate down over the eyes, two pointed ears, a gold crest on the brow
        sheet(p, DARKC, HEAD, HD(0.42, 0.465, [(2.08, 0.38), (2.0, 0.7), (1.9, 0.9), (1.78, 0.99)], 0, 360, keel=0.02), ns=18, cap=2.12)
        sheet(p, DARKC, HEAD, HD(0.425, 0.44, [(1.84, 0.98), (1.62, 1.03), (1.42, 1.02), (1.3, 1.06)], 62, 298), ns=14, rim=METAL, rim_w=0.024)
        MK = HD(0.425, 0.475, [(1.86, 0.96), (1.76, 1.04, 0.02), (1.64, 1.06, 0.045), (1.57, 1.03, 0.05)], -84, 84, keel=0.03, kw=34); sheet(p, DARKC, HEAD, MK, ns=14, thick=0.03, rim=METAL, top_rim=True, rim_w=0.02)
        for sx in (1, -1): plaque(p, DARKC, METAL, [(-0.13 * sx, -0.1), (0.13 * sx, -0.16), (0.2 * sx, 0.02), (0.31 * sx, 0.24), (0.06 * sx, 0.1)], (0.31 * sx, HY - 0.13, 1.96), (1, 0.45 * sx, 0), (0, 0.15, 1), HEAD, thick=0.06, rim_w=0.028, rim_h=0.01)
        for z, r in ((2.03, 0.02), (1.96, 0.022)): tube(p, METAL, [HD(0.42, 0.465, [(2.08, 0.38), (2.0, 0.7), (1.9, 0.9), (1.78, 0.99)], 0, 360).at(a, z, 0.62 if z > 2 else 0.79, 0, 0.01) for a in range(110, 251, 20)], [r] * 8, HEAD, sides=5)
        BR = MK; emblem(p, ART5, BR, 1.86, 0, 0.1, 0.1, HEAD, TRIM, out=0.02, pts=((0, -1), (0.35, -0.3), (1, 0.5), (0.55, 1.3), (0.4, 0.5), (0, 0.9), (-0.4, 0.5), (-0.55, 1.3), (-1, 0.5), (-0.35, -0.3)))
        done('head', p)
        p = P('head', glow)  # its burning eyes
        for sx in (1, -1): emblem(p, GEM, MK, 1.685, 17.5 * sx, 0.078, 0.04, HEAD, DARK, out=0.012, pts=((-1, -0.3 * sx), (0, -1), (1, 0.3 * sx), (0.8, 1), (-0.8, 1)))
        done('head', p)
        lames(2, 0.18, LAVA, METAL, sleeve=CLOTH2)
        q = V(0.44, 0, 1.12); p = stand()  # a banded grey collar arched over the shoulder, broken rock breaking out beyond it, cracked with fire
        d = V(0.2, 0, 1).normalized()
        A_ = Sheet(V(0.33, 0, 1.03), (1, 0, -0.2), d, 0.23, 0.2, [(0.09, 1.04), (0.03, 1.0), (-0.05, 0.94), (-0.1, 0.84)], -96, 96); sheet(p, ART3, SHO, A_, ns=12, thick=0.03, rim=METAL, top_rim=True, rim_w=0.022, rim_h=0.012)
        rg = np.random.default_rng(12)
        for (x, y, z, r) in ((0.04, 0.0, 0.0, 0.185), (0.12, -0.12, -0.02, 0.125), (0.13, 0.12, 0.0, 0.13), (0.17, 0.0, 0.03, 0.125), (0.05, -0.06, 0.1, 0.11), (0.06, 0.08, 0.11, 0.115)):
            t_ = Part('_'); ball(t_, LAVA, (0, 0, 0), (r, r, r * 0.88), SHO, rings=4, sides=7); P0 = {}
            for i, v in enumerate(t_.verts): k_ = tuple(round(u_, 4) for u_ in v); P0.setdefault(k_, 0.84 + 0.32 * rg.random()); t_.verts[i] = q + V(x, y, z) + v * P0[k_]
            p.add(t_.verts, t_.faces, t_.uvs, SHO)
        for (x, y, z, d, L, r) in ((0.05, -0.15, 0.09, (0.35, -0.45, 1), 0.3, 0.08), (0.06, 0.03, 0.17, (0.35, 0.05, 1), 0.36, 0.09), (0.2, -0.05, 0.06, (1, -0.2, 0.75), 0.32, 0.085), (0.16, 0.16, 0.06, (0.8, 0.6, 0.8), 0.3, 0.08), (0.2, 0.06, -0.06, (1, 0.15, 0.05), 0.24, 0.07)):
            great_horn(p, ART2, q + V(x, y, z), d, L, r, SHO, curl=(-0.2, 0, 0.35), sides=5, n=4, power=0.75)
        done('shoulders', p, mirror=True)
        bodice(CLOTH2, wrap=False, front=ART4, collar=None)
        F = BD(0.3, 0.33, [(1.17, 0.8), (1.05, 0.93), (0.95, 0.99), (0.72, 1.01)], -90, 90)
        p = P('chest', metal)  # a dark gorget cut to a point, a violet corset boned in gold
        sheet(p, ART3, CHEST, BD(0.262, 0.255, [(1.25, 0.86), (1.17, 1.02), (1.09, 1.12, 0.02)], 0, 360, keel=0.05, kw=40, back=0.185), ns=18, thick=0.022, rim=METAL, rim_w=0.022, rim_h=0.012)
        for q_ in (-1, 1):
            for a, a1 in ((12, 20), (34, 46)): tube(p, TRIM, [F.at(q_ * a, *F.row_at(0.74), 0.014), F.at(q_ * a, *F.row_at(0.88), 0.016), F.at(q_ * a1, *F.row_at(1.0), 0.016), F.at(q_ * a1 * 1.25, *F.row_at(1.1), 0.012)], [0.012, 0.016, 0.015, 0.0], SPINE, sides=6)
        done('chest', p)
        p = P('chest'); skirt(p, ART1, top=0.72, bottom=0.13, r_top=(0.3, 0.315), r_bot=(0.4, 0.38), ns=30, rings=5, fold=0.04); done('chest', p)
        for q_ in range(15):  # (gold fangs standing up round the foot of it, each swinging with its own thigh)
            a = math.radians(-126 + 18 * q_); x_ = 0.41 * math.sin(a); y_ = -(0.392 if math.cos(a) > 0 else 0.25) * math.cos(a); side = max(-1.0, min(1.0, x_ / 0.15)); W2 = {'hips': 0.3, 'upperleg.l': 0.35 * (1 + side) + 1e-4, 'upperleg.r': 0.35 * (1 - side) + 1e-4}
            p = P('chest'); jag(p, ART5, (x_, y_, 0.125), (-0.12 * math.sin(a), 0.12 * math.cos(a), 1), (math.cos(a), math.sin(a), 0), 0.26 if q_ % 2 else 0.18, 0.115, W2, t=0.03); done('chest', p)
        p = P('waist', metal); B = BD(0.33, 0.345, [(0.75, 0.985), (0.68, 1.015), (0.61, 1.0)], 0, 360, back=0.25); sheet(p, PANEL2, HIPS, B, ns=20, thick=0.03, rim=TRIM, top_rim=True, rim_w=0.024)
        sheet(p, PANEL2, HIPS, BD(0.34, 0.355, [(0.63, 0.99), (0.54, 1.05), (0.43, 1.1)], -17, 17), ns=4, thick=0.016, rim=TRIM, rim_w=0.02); disc = [(math.sin(t_), math.cos(t_)) for t_ in np.linspace(0, 2 * math.pi, 13)[:-1]]
        emblem(p, DARKC, B, 0.68, 0, 0.1, 0.1, HIPS, TRIM, out=0.035, pts=disc); emblem(p, ART5, B, 0.68, 0, 0.055, 0.062, HIPS, TRIM, out=0.055, pts=((0, -1), (0.4, -0.2), (1, 0.3), (0.5, 1), (0, 0.3), (-0.5, 1), (-1, 0.3), (-0.4, -0.2)))
        for a in (-40, 40): emblem(p, ART5, B, 0.67, a, 0.055, 0.07, HIPS, TRIM, out=0.02, pts=((0, -1.3), (1, 0.6), (0, 0.3), (-1, 0.6)))
        done('waist', p)
        gauntlets(sw=CLOTH2, cuff=LAVA, hand_=PANEL2, rim=METAL, straps=0); bracer(LAVA, METAL, r=0.15, wide=True)
        leggings(CLOTH2); shoes(sw=DARKC, toe=ART5, cuff=ART5, curl=0.07, rim=METAL)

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
        sheet(p, SCALE, HEAD, HD(0.44, 0.495, [(2.08, 0.44), (2.0, 0.75), (1.9, 0.94), (1.78, 1.0)], 0, 360), ns=16, cap=2.12)
        curtain(p, SCALE, 64, [(1.8, 1.0), (1.55, 1.03), (1.34, 1.04), (1.16, 1.16)])
        tube(p, SCALE, [(0, -0.28, 1.98), (0, -0.46, 1.95), (0, -0.6, 1.87), (0, -0.68, 1.8)], [0.2, 0.19, 0.13, 0.05], HEAD, sides=8, squash=(1, 0.55))
        for sx in (1, -1):
            tube(p, BONE, [(0.24 * sx, -0.2, 2.0), (0.36 * sx, 0.0, 2.1), (0.42 * sx, 0.24, 2.2), (0.4 * sx, 0.46, 2.36)], [0.07, 0.055, 0.036, 0.0], HEAD, sides=7)
            for k in range(3): spike(p, ((0.05 + 0.035 * k) * sx, -0.65 + 0.07 * k, 1.8 + 0.02 * k), (0.1 * sx, -0.1, -1), 0.08, 0.017, HEAD, sw=BONE, sides=4)
        for k in range(4): blade_geo(p, PANEL_A, (0, -0.2 + 0.16 * k, 2.06 - 0.03 * abs(k - 1)), V(0, 0.6, 1), V(0, 1, -0.3), 0.24 - 0.02 * k, 0.17, t=0.03, bones=HEAD)
        done('head', p); gem('head', (0.13, -0.5, 1.99), (0.03, 0.022, 0.022), HEAD, mirror=True)
        crests(DARKC, BONE, [((0.1, 0, -0.08), 0.21, [(-1, 0.26), (-0.5, 0.33), (0, 0.38), (0.5, 0.33), (1, 0.26)], (1, -0.45), (1, -0.1), 0.15),  # black plates edged in white, a black horn standing on each
                             ((0.0, 0, 0.03), 0.23, [(-1, 0.3), (-0.5, 0.38), (0, 0.46), (0.5, 0.38), (1, 0.3)], (1, 0.0), (1, 0.4), 0.17)], rim_w=0.028, sleeve=SCALE, m=metal)
        p = stand()
        tube(p, DARKC, [S + V(0.16, 0.02, 0.06), S + V(0.22, 0.04, 0.2), S + V(0.22, 0.05, 0.38), S + V(0.27, 0.05, 0.56)], [0.075, 0.058, 0.034, 0.0], SHO, sides=7); tube(p, DARKC, [S + V(0.3, -0.06, 0.1), S + V(0.36, -0.07, 0.2), S + V(0.38, -0.07, 0.34)], [0.05, 0.034, 0.0], SHO, sides=6)
        done('shoulders', p, mirror=True)
        hauberk(sw=SCALE, front=None, yoke=PANEL_L, bottom=0.34, m=matte); gem('chest', (0, -0.325, 1.08), (0.045, 0.024, 0.045), CHEST)
        flaps(SCALE, n=3, L=0.25, gap=16); tabard(PANEL_A, w=14, bottom=0.26, k=1.12); belt(plate=METAL)
        gauntlets(sw=LEATHER, cuff=SCALE, hand_=SCALE); leggings(SCALE, knee=PLATE); shoes(sw=LEATHER, toe=SCALE, cuff=SCALE, top=0.2)

    # ── What the later sets share ──
    def finpads(panel_, fin, sleeve=CLOTH):
        """WoW's framed mantle: one curved slab of brocade off each shoulder in a horn-coloured frame, its two outer corners drawn up to
        points, a lower one under it and a tall fin standing at the neck."""
        crests(panel_, fin, [((0.11, 0, -0.08), 0.2, [(-1, 0.25), (-0.7, 0.29), (0.7, 0.29), (1, 0.25)], (1, -0.5), (1, -0.3), 0.15),
                             ((0.0, 0, 0.02), 0.23, [(-1, 0.52), (-0.8, 0.44), (-0.4, 0.36), (0.4, 0.36), (0.8, 0.44), (1, 0.52)], (1, -0.05), (0.95, 0.7), 0.17),
                             ((-0.03, 0, 0.05), 0.17, [(-1, 0.16), (-0.5, 0.2), (0, 0.33), (0.5, 0.2), (1, 0.16)], (0.25, 1), (0.5, 1), 0.05)], sleeve=sleeve, rim_w=0.04, rim_h=0.016)
    def coat(sw, bottom, r_bot, open_=26, hem=None, hem_h=0.1):
        """A shorter coat over the robe, cut away in front."""
        p = P('chest'); skirt(p, sw, top=0.72, bottom=bottom, r_top=(0.312, 0.325), r_bot=r_bot, hem=hem, open_=open_, edge=EDGE, hem_h=hem_h); done('chest', p)

    # ═════════ 18 Shimmering (Shimmering Robe): green over darker green, broad orange hems and front ═════════
    if c == 18:
        brow(PANEL_A, EDGE_D, h=0.035)
        pads(2, 0.155, sw=PANEL, rim=EDGE_D)
        bodice(CLOTH, front=PANEL, wrap=False, rim=EDGE_D)
        F = [(1.2, 0.76), (1.08, 0.89), (0.95, 0.99), (0.7, 1.01)]
        p = P('chest'); sheet(p, PANEL_A, SPINE, BD(0.292, 0.33, F, -9, 9), ns=3, thick=0.014, rim=EDGE_D, rim_w=0.012); sheet(p, PANEL_A, CHEST, BD(0.228, 0.218, [(1.27, 0.92), (1.22, 1.0), (1.17, 1.08)], 0, 360), ns=16, rim=EDGE_D, rim_w=0.014); done('chest', p)
        robe(CLOTH2, CLOTH2, hem=PANEL_A, gap=0, bottom=0.12, hem_h=0.09)
        p = P('chest'); skirt(p, CLOTH2, top=0.4, bottom=0.255, r_top=(0.345, 0.34), r_bot=(0.378, 0.362), hem=PANEL_A, hem_h=0.035, open_=0, edge=EDGE); done('chest', p)  # (the second orange line above the hem)
        coat(CLOTH, 0.42, (0.36, 0.352), open_=34, hem=PANEL_A, hem_h=0.045)
        p = P('chest'); F = BD(0.352, 0.358, [(0.72, 0.97), (0.5, 1.06), (0.2, 1.17)], -40, 40)  # the front panel, widening to a point low on the skirt, a jewel at its foot
        E = [(-24, 0.4, 0.34), (-11, 0.72, 0.28), (0, 0.72, 0.21), (11, 0.72, 0.28), (24, 0.4, 0.34)]; patch(p, PANEL, F, E, HIPS, nz=6, step=6, thick=0.016)
        ribbon(p, PANEL_A, F, [(-11, 0.72), (-24, 0.4), (-24, 0.34), (0, 0.21), (24, 0.34), (24, 0.4), (11, 0.72)], 0.024, 0.012, HIPS, side=0); emblem(p, PANEL_A, F, 0.34, 0, 0.06, 0.07, HIPS, PANEL_A, out=0.02); done('chest', p)
        sash(PANEL, rim=EDGE_D, tails=False, h=0.035)
        sleeves(PANEL, lining=CLOTH2, wide=0.165); p = P('hands'); sheet(p, PANEL_A, la(), Sheet((0.655, 0, 1.107), (-1, 0, 0), (0, 0, -1), 0.152, 0.152, [(0.03, 0.88), (-0.05, 1.03, 0.03)], 0, 360, kw=110), ns=14, thick=0.016, rim=EDGE, top_rim=True, rim_w=0.014); done('hands', p, mirror=True)
        cuffs(PANEL, EDGE_D); leggings(CLOTH2); shoes(sw=CLOTH2, toe=PANEL, cuff=None)

    # ═════════ 19 Doan's (Robe and Mantle of Doan): dark red, a crimson mantle framed in lilac horns ═════════
    elif c == 19:
        brow(METAL, METAL, m=metal, h=0.026, point=0.09)
        finpads(ART1, ART2)
        bodice(CLOTH, front=PANEL, collar=PANEL2, high=0.05, wrap=False)
        p = P('chest'); sheet(p, DARKC, SPINE, BD(0.292, 0.33, [(1.18, 0.76), (1.08, 0.89), (0.95, 0.99), (0.7, 1.01)], -14, 14), ns=4, thick=0.014, rim=EDGE, rim_w=0.016); done('chest', p)
        robe(PANEL, CLOTH2, gap=16); tabard(PANEL2, w=14, bottom=0.2); belt(STRAP, plate=METAL)
        gem('chest', (0, -0.368, 0.68), (0.03, 0.02, 0.03), HIPS)
        sleeves(PANEL, lining=CLOTH2, wide=0.185); cuffs(PANEL2); leggings(CLOTH2); shoes(toe=PANEL)

    # ═════════ 20 Windchaser: a brown robe worked in gold, a blue brocade mantle between gold horns, a jewelled circlet ═════════
    elif c == 20:
        brow(METAL, METAL, m=metal, h=0.024, point=0.07)
        p = P('head', metal); emblem(p, TRIM, HD(0.41, 0.46, [(1.9, 0.94), (1.7, 1.02)], -90, 90), 1.8, 0, 0.06, 0.07, HEAD, TRIM, out=0.02); done('head', p); gem('head', (0, HY - 0.5, 1.8), (0.045, 0.03, 0.05), HEAD)
        finpads(ART1, ART2)
        bodice(CLOTH, front=PANEL2, wrap=False)
        p = P('chest')  # a gold-bound bodice of two cups, a girdle of blue and gold chevrons
        sheet(p, BROCADE, CHEST, BD(0.294, 0.33, [(1.14, 0.84), (1.05, 0.95), (0.95, 1.0)], -74, 74, keel=-0.02, kw=14), ns=10, thick=0.02, rim=EDGE, top_rim=True, rim_w=0.022)
        done('chest', p)
        robe(PANEL, CLOTH2, gap=0, bottom=0.13)
        p = P('chest'); sheet(p, ART4, HIPS, BD(0.34, 0.346, [(0.7, 0.98), (0.55, 1.05), (0.42, 1.1)], -30, 30), ns=7, thick=0.016, rim=EDGE, rim_w=0.02, rim_h=0.01); done('chest', p)
        belt(PANEL_A, plate=METAL); sleeves(PANEL, wide=0.17); cuffs(PANEL_A); leggings(CLOTH_D); shoes()

    # ═════════ 21 Imperial Red (Imperial Red Robe): a red coat over white, black sleeves and hems scrolled in silver ═════════
    elif c == 21:
        brow(DARKC, EDGE, h=0.035)
        pads(2, 0.15, sw=PANEL, rim=EDGE, sleeve=ACCENT, puff=False)
        p = P('shoulders')  # the coat's stiff upturned shoulder
        blade_geo(p, PANEL, S + V(0.02, 0, 0.05), V(0.75, 0, 0.7), V(0, 1, 0), 0.16, 0.24, t=0.04, bones=ua(), profile=WEDGE); done('shoulders', p, mirror=True)
        bodice(CLOTH2, front=PANEL, wrap=False)
        rows = [(1.2, 0.76), (1.08, 0.89), (0.95, 0.99), (0.7, 1.01)]
        p = P('chest'); sheet(p, PANEL2, SPINE, BD(0.292, 0.33, rows, -20, 20), ns=5, thick=0.012)
        for q in (-1, 1): sheet(p, DARKC, SPINE, BD(0.296, 0.334, rows, *sorted((q * 14, q * 27))), ns=2, thick=0.018, rim=EDGE, rim_w=0.012)
        for z in (1.04, 0.95, 0.86): sheet(p, DARKC, SPINE, BD(0.3, 0.338, [(z + 0.014, 0.965 if z > 1 else 1.0), (z - 0.014, 0.975 if z > 1 else 1.0)], -16, 16), ns=4, thick=0.016)
        sheet(p, PANEL, CHEST, BD(0.235, 0.225, [(1.34, 1.2), (1.27, 1.02), (1.18, 1.06)], 40, 320), ns=14, thick=0.02, rim=EDGE, top_rim=True, rim_w=0.016)
        done('chest', p)
        robe(ACCENT, CLOTH2, hem=ART1, gap=24, bottom=0.12, hem_h=0.13)
        coat(CLOTH, 0.4, (0.37, 0.362), open_=40)
        belt(DARKC, h=0.045); sleeves(PANEL_A, lining=ACCENT, wide=0.165, glove=ACCENT)
        p = P('hands'); sheet(p, ART1, la(), Sheet((0.655, 0, 1.107), (-1, 0, 0), (0, 0, -1), 0.152, 0.152, [(0.04, 0.87), (-0.05, 1.03, 0.03)], 0, 360, kw=110), ns=14, thick=0.016, rim=EDGE, top_rim=True, rim_w=0.014); done('hands', p, mirror=True)
        cuffs(DARKC); leggings(CLOTH2); shoes(sw=CLOTH, toe=PANEL, cuff=ART1)

    # ═════════ 22 Arcane: a broad blue wizard's hat, a blue tunic laced, blue pads worked in gold sweeping out to points ═════════
    elif c == 22:
        p = P('head')
        sheet(p, PANEL_A, HEAD, HD(0.44, 0.47, [(1.88, 0.97), (1.83, 1.12), (1.79, 1.42), (1.77, 1.72)], 0, 360), ns=20, thick=0.022, rim=EDGE_D, rim_w=0.024)
        for a, e in ((-90, 0.09), (90, 0.09)): blade_geo(p, ACCENT, (0.62 * math.sin(math.radians(a)), HY, 1.79), V(math.sin(math.radians(a)), 0.1, -0.12), V(0, 1, 0), 0.34, 0.62, t=0.03, bones=HEAD, profile=WEDGE)
        sheet(p, PANEL2, HEAD, HD(0.435, 0.475, [(1.95, 0.95), (1.89, 0.99), (1.84, 1.02)], 0, 360), ns=18, thick=0.02)
        rows = ((1.86, 0.45, 0, 0), (1.98, 0.42, 0, 0), (2.1, 0.33, 0.01, 0.01), (2.21, 0.23, 0.03, 0.04), (2.31, 0.145, 0.07, 0.08), (2.39, 0.075, 0.13, 0.12), (2.43, 0.012, 0.21, 0.15))
        ns = 14; ring = [[V(x + r * math.sin(2 * math.pi * k / ns), HY + y - r * 1.05 * math.cos(2 * math.pi * k / ns), z - (0.25 * (r * math.sin(2 * math.pi * k / ns)) if i > 3 else 0)) for k in range(ns)] for i, (z, r, x, y) in enumerate(rows)]
        p.add([v for r in ring for v in r], [(i * ns + k, i * ns + (k + 1) % ns, (i + 1) * ns + (k + 1) % ns, (i + 1) * ns + k) for i in range(len(rows) - 1) for k in range(ns)],
              [[swatch_uv(ACCENT, k / ns, i / 6), swatch_uv(ACCENT, (k + 1) / ns, i / 6), swatch_uv(ACCENT, (k + 1) / ns, (i + 1) / 6), swatch_uv(ACCENT, k / ns, (i + 1) / 6)] for i in range(len(rows) - 1) for k in range(ns)], HEAD)  # (the crown, slouched to a bent tip)
        done('head', p)
        crests(ART1, EDGE, [((0.12, 0, -0.08), 0.18, [(-1, 0.2), (-0.4, 0.27), (0, 0.32), (0.4, 0.27), (1, 0.2)], (1, -0.55), (1, -0.35), 0.14),  # one long blue wing worked in gold over a shorter
                            ((0.0, 0, 0.02), 0.21, [(-1, 0.28), (-0.5, 0.38), (0, 0.52), (0.5, 0.38), (1, 0.28)], (1, -0.05), (1, 0.15), 0.17)], rim_w=0.024)
        bodice(CLOTH, front=PANEL, wrap=False, yoke=BROCADE, collar=PANEL_A)
        F = BD(0.292, 0.33, [(1.18, 0.76), (1.08, 0.89), (0.95, 0.99), (0.7, 1.01)], 0, 90); p = P('chest')
        lace(p, STRAP, lambda x, z: F.at(math.degrees(x / 0.3), *F.row_at(z), 0.012), 0.82, 1.03, 0.045, 3, SPINE); done('chest', p)
        robe(PANEL, CLOTH2, bottom=0.16, gap=18); belt(STRAP, plate=None)
        gauntlets(sw=CLOTH, cuff=ART1, hand_=PANEL2, rim=EDGE, flare=1.35); leggings(CLOTH2); shoes(sw=CLOTH2, toe=PANEL, cuff=PANEL_A, curl=0.05)

    # ═════════ 23 Turtle Scale: a cuirass, leggings and long gloves of big green scales, bound in teal, a scaled coif ═════════
    elif c == 23:
        coif(sw=SCALE, rim=EDGE)
        p = P('head', metal); sheet(p, METAL, HEAD, HD(0.445, 0.505, [(1.83, 0.97), (1.78, 1.01), (1.73, 1.0)], 0, 360), ns=16, rim=EDGE, top_rim=True, rim_w=0.014); done('head', p); gem('head', (0, HY - 0.52, 1.79), (0.04, 0.026, 0.045), HEAD)
        pads(3, 0.17, sw=SCALE, rim=EDGE_D, sleeve=SCALE, puff=False)
        hauberk(sw=SCALE, front=None, collar=None, bottom=0.44, cut=0.0, flare=(0.345, 0.335), m=matte)
        p = P('chest')  # its hem and throat bound in teal
        sheet(p, PANEL_A, CHEST, BD(0.235, 0.225, [(1.25, 0.92), (1.2, 1.02), (1.15, 1.1)], 0, 360), ns=16, thick=0.018); sheet(p, PANEL_A, HIPS, BD(0.35, 0.342, [(0.5, 0.985), (0.44, 1.03)], 0, 360, back=0.26), ns=20, thick=0.018); done('chest', p)
        belt(PANEL_A, h=0.085, plate=PANEL_A)
        gauntlets(sw=SCALE, cuff=SCALE, hand_=SCALE, rim=EDGE_D, flare=1.4, straps=0)
        p = P('hands'); sheet(p, PANEL_A, la(), ARM(0.71, 0.125, [(-0.025, 1.0), (0.025, 1.02)], 180), ns=12, thick=0.02); done('hands', p, mirror=True)
        leggings(SCALE, knee=SCALE)
        p = P('legs'); sheet(p, PANEL_A, ll(), LEG(0.11, 0.115, [(0.245, 1.0), (0.2, 1.06)], 180), ns=12, thick=0.02); done('legs', p, mirror=True)
        shoes(sw=LEATHER, toe=SCALE, cuff=SCALE, top=0.19)

    # ═════════ 24 Blue Dragonscale: bright blue scales, flat blue wings of pads, brown straps, pale fur at the boots ═════════
    elif c == 24:
        p = P('head')
        sheet(p, SCALE, HEAD, HD(0.44, 0.495, [(2.08, 0.44), (2.0, 0.75), (1.9, 0.94), (1.78, 1.0)], 0, 360), ns=16, cap=2.12, rim=EDGE, rim_w=0.024)
        curtain(p, SCALE, 66, [(1.8, 1.0), (1.55, 1.03), (1.34, 1.04), (1.16, 1.16)])
        for k in range(4): blade_geo(p, PANEL, (0, -0.24 + 0.17 * k, 2.05 - 0.03 * abs(k - 1)), V(0, 0.6, 1), V(0, 1, -0.3), 0.22 - 0.02 * k, 0.18, t=0.03, bones=HEAD)
        done('head', p)
        for n_ in arms: sh('shoulders', n_, in_arm(0.0, 0.56), 0.012, SCALE, axis='x')
        p = P('shoulders'); r = 0.19
        sheet(p, SCALE, ua(), Sheet((S.x + 0.1, 0, 1.1), (-1, 0, 0.12), UP, 0.155, 0.14, [(0.08, 0.9), (0.02, 1.0), (-0.06, 1.12)], -115, 115), ns=8, rim=EDGE, rim_w=0.018)
        done('shoulders', p, mirror=True)
        p = stand(); q = V(0.42, 0, 1.16)  # broad plates edged in steel, each rising outward to a long point, a second standing behind
        crest_pad(p, PANEL, METAL, S + V(0.03, 0, 0.0), SHO, 0.24, [(-1, 0.3), (-0.5, 0.42), (0, 0.62), (0.5, 0.42), (1, 0.3)], (1, 0.05), (1, 0.45), 0.19, thick=0.045, rim_w=0.034, rim_h=0.014)
        crest_pad(p, PANEL, METAL, S + V(0.0, 0.02, 0.06), SHO, 0.18, [(-1, 0.16), (0, 0.26), (0.55, 0.4), (1, 0.2)], (0.5, 1), (0.75, 1), 0.05, thick=0.04, rim_w=0.03, rim_h=0.012)
        done('shoulders', p, mirror=True)
        hauberk(sw=SCALE, front=None, yoke=None, bottom=0.36, m=matte)
        p = P('chest')  # brown straps crossed on the breast, a violet cloth between the thighs
        F = BD(0.3, 0.325, [(1.18, 0.76), (1.08, 0.89), (0.95, 0.99), (0.7, 1.01)], -90, 90)
        for q_ in (-1, 1): sheet(p, PANEL_L, SPINE, BD(0.3, 0.325, [(1.17, 0.78), (1.08, 0.9), (0.95, 1.0), (0.72, 1.02)], *sorted((q_ * 30, q_ * 44))), ns=2, thick=0.02)
        for z in (1.02, 0.86): sheet(p, PANEL_L, SPINE, BD(0.304, 0.33, [(z + 0.03, 0.97 if z > 1 else 1.0), (z - 0.03, 1.0)], -80, 80), ns=12, thick=0.02)
        done('chest', p); tabard(PANEL2, w=18, bottom=0.3, k=1.12); belt(PANEL2, h=0.08)
        gauntlets(sw=LEATHER, cuff=SCALE, hand_=PANEL_L); leggings(SCALE, knee=PANEL_L)
        shoes(sw=LEATHER, toe=SCALE, cuff=PANEL_L, top=0.2); p = P('feet'); tuft_ring(p, BONE, (LX, 0, 0.17), (0, 0, -1), FRONT, 0.125, 0.125, 0.12, 18, ll(), flare=0.4); done('feet', p, mirror=True)

    # ═════════ 25 Ebonhold: black mail, great blue-black fluted pads, a black helm with a pale-edged visor and bone horns ═════════
    elif c == 25:
        face_helm(lambda: P('head', metal), lambda: P('head'), lambda p: done('head', p), HD, HEAD, DARK, ART2, EDGE, g=0.02)
        p = P('head'); tube(p, BONE, [(0.38, HY, 1.8), (0.54, HY - 0.02, 1.83), (0.68, HY - 0.05, 1.79), (0.78, HY - 0.08, 1.68), (0.82, HY - 0.1, 1.54)], [0.1, 0.09, 0.07, 0.04, 0.0], HEAD, sides=8); done('head', p, mirror=True)
        for n_ in arms: sh('shoulders', n_, in_arm(0.0, 0.56), 0.012, MAIL, axis='x', m=metal)
        p = P('shoulders', metal)  # bulky pads: a deep roll of fluted steel round a dark hollow at the neck
        for i, (x, r) in enumerate(((0.2, 0.215), (0.11, 0.245), (0.02, 0.255))): sheet(p, ART1, ua(), Sheet((S.x + x - 0.02, 0, 1.1), (-1, 0, 0.16), UP, r, r * 0.95, [(0.075, 0.93), (0.03, 1.0), (-0.03, 1.0), (-0.07, 0.95)], -112, 112), ns=10, thick=0.035, rim=EDGE if i == 0 else None, rim_w=0.02)
        done('shoulders', p, mirror=True)
        hauberk(front=None, collar=PANEL_L, bottom=0.36)
        p = P('chest', metal)
        vest(p, ART2, EDGE, chest_form(1.05, ry=0.31), neck=0.1, hem=0.84, dip=0.05, w=0.016); done('chest', p)
        flaps(MAIL, n=3, L=0.24, gap=14, m=metal); belt(plate=METAL)
        gauntlets(cuff=PLATE, hand_=PLATE, m=metal, flare=1.35); leggings(MAIL, knee=PLATE, m=metal); shoes(sw=LEATHER, toe=PLATE, cuff=PANEL_L, top=0.2, flare=1.25)

    # ═════════ 26 Bloodlust: a suit of ridged russet and red, red pads edged in gold, a red helm of three horns ═════════
    elif c == 26:
        p = P('head', metal)
        sheet(p, ART2, HEAD, HD(0.42, 0.46, [(2.1, 0.34), (2.02, 0.68), (1.92, 0.92), (1.8, 1.0)], 0, 360), ns=16, cap=2.14)
        sheet(p, METAL, HEAD, HD(0.43, 0.475, [(1.9, 0.96), (1.83, 1.02), (1.76, 1.02)], -180, 180), ns=18, rim=EDGE, top_rim=True, rim_w=0.024)
        for q in (-1, 1): sheet(p, ART2, HEAD, HD(0.43, 0.49, [(1.78, 1.02), (1.56, 1.05), (1.34, 0.98), (1.14, 0.86)], *sorted((q * (34), q * 104))), ns=6, rim=EDGE, rim_w=0.026)
        curtain(p, ART2, 78, [(1.8, 1.0), (1.5, 1.03), (1.2, 1.14)])
        sheet(p, TRIM, HEAD, HD(0.435, 0.505, [(1.92, 0.92), (1.82, 1.0), (1.72, 1.04)], -11, 11, keel=0.03, kw=11), ns=4, thick=0.022)
        for x0, x1, L in ((0, 0, 0.4),): tube(p, BONE, [(0, HY - 0.44, 1.92), (0, HY - 0.47, 2.08), (0, HY - 0.44, 2.24), (0, HY - 0.36, 2.4)], [0.07, 0.058, 0.036, 0.0], HEAD, sides=7)
        done('head', p)
        p = P('head'); tube(p, BONE, [(0.35, HY - 0.05, 1.9), (0.47, HY - 0.06, 1.95), (0.54, HY - 0.06, 2.06), (0.555, HY - 0.05, 2.2), (0.52, HY - 0.04, 2.36), (0.46, HY - 0.02, 2.5)], [0.095, 0.085, 0.07, 0.052, 0.03, 0.0], HEAD, sides=7); tube(p, EDGE, [(0.42, HY - 0.055, 1.925), (0.48, HY - 0.06, 1.965)], [0.105, 0.095], HEAD, sides=8); done('head', p, mirror=True)
        pads(2, 0.17, sw=ART2, rim=EDGE, sleeve=ART1, puff=False)
        p = stand(metal)  # two broad angled slabs, one over the other, bound in gold
        for x, z, k in ((0.1, -0.08, 0.92), (0.0, 0.03, 1.0)): crest_pad(p, ART2, TRIM, S + V(x, 0, z), SHO, 0.23 * k, [(-1, 0.3 * k), (-0.6, 0.38 * k), (0, 0.42 * k), (0.6, 0.38 * k), (1, 0.3 * k)], (1, 0.0), (1, -0.7), 0.09, thick=0.04, rim_w=0.03, rim_h=0.014)
        done('shoulders', p, mirror=True)
        body(ART1, 0.024)
        p = P('chest'); skirt(p, ART1, top=0.72, bottom=0.42, r_top=(0.3, 0.31), r_bot=(0.345, 0.335), rings=3, fold=0.01, hem=PANEL_A, hem_h=0.04)
        vest(p, ART1, TRIM, chest_form(1.03, ry=0.3), neck=0.08, hem=0.7, w=0.016, line=ART2, lines=[[(5, 1.1 - 0.09 * i), (28, 1.13 - 0.09 * i), (60, 1.08 - 0.08 * i)] for i in range(5)])  # ridges over the breast and belly
        sheet(p, PANEL_A, CHEST, BD(0.232, 0.222, [(1.26, 0.92), (1.2, 1.02), (1.15, 1.1)], 0, 360), ns=16, thick=0.018); done('chest', p)
        belt(PANEL_L, plate=TRIM); gauntlets(sw=ART1, cuff=ART2, hand_=ART2, rim=EDGE_D, flare=1.4, straps=0)
        leggings(ART1, knee=ART2); shoes(sw=LEATHER, toe=ART2, cuff=ART2, top=0.2)

    # ═════════ 27 Green Iron, mail: green mail and plates edged in gold under the horned face plate of its helm ═════════
    elif c == 27:
        face_helm(lambda: P('head', metal), lambda: P('head'), lambda p: done('head', p), HD, HEAD, DARK, PLATE, TRIM, g=0.02)
        p = P('head'); tube(p, BONE, [(0.38, HY, 1.8), (0.55, HY - 0.02, 1.86), (0.71, HY - 0.05, 1.83), (0.82, HY - 0.08, 1.71), (0.88, HY - 0.1, 1.55)], [0.1, 0.095, 0.075, 0.045, 0.0], HEAD, sides=8); done('head', p, mirror=True)
        pads(3, 0.205, sw=PLATE, rim=TRIM, m=metal, sleeve=MAIL, puff=False); hauberk(sw=MAIL, front=None, collar=PLATE, rim=TRIM, bottom=0.34); breast(PLATE, TRIM, m=metal, neck=0.1, hem=0.83, dip=0.05, lines=[[(1, 0.97), (24, 1.0), (54, 1.09)]])
        flaps(PLATE, rim=TRIM, n=3, L=0.22, gap=14, m=metal); belt(LEATHER, plate=TRIM)
        gauntlets(cuff=PLATE, hand_=PLATE, rim=TRIM, m=metal); leggings(MAIL, knee=PLATE, rim=TRIM, m=metal); shoes(sw=LEATHER, toe=PLATE, cuff=PLATE, rim=TRIM, top=0.2)

    # ═════════ 28 Scarlet, mail: a red war-cap and mail curtain, red pads, a white tabard with the Crusade's flame, great red gauntlets and boots ═════════
    elif c == 28:
        p = P('head', metal)
        sheet(p, PLATE, HEAD, HD(0.42, 0.47, [(2.1, 0.38), (2.02, 0.7), (1.91, 0.92), (1.8, 0.99)], 0, 360), ns=16, cap=2.15)
        sheet(p, PLATE, HEAD, HD(0.43, 0.48, [(1.86, 0.98), (1.79, 1.04), (1.72, 1.05)], -180, 180), ns=18, rim=TRIM, top_rim=True, rim_w=0.024)
        for q in (-1, 1): sheet(p, PLATE, HEAD, HD(0.44, 0.48, [(1.74, 1.03), (1.56, 1.05), (1.38, 1.02), (1.26, 0.94)], *sorted((q * 44, q * 98))), ns=4, rim=TRIM, rim_w=0.03)
        for z, k in ((1.72, 1.03), (1.46, 1.14)): curtain(p, MAIL, 66, [(z, k), (z - 0.28, k + 0.11)])
        tube(p, TRIM, [(0, HY - 0.44, 1.9), (0, HY - 0.3, 2.08), (0, HY, 2.18), (0, HY + 0.3, 2.08), (0, HY + 0.43, 1.88)], [0.02, 0.036, 0.042, 0.036, 0.02], HEAD, sides=6)
        done('head', p)
        pads(3, 0.21, sw=PLATE, rim=TRIM, m=metal, sleeve=MAIL, puff=False); hauberk(front=None, rim=TRIM, bottom=0.4, collar=PLATE)
        F = breast(CLOTH, PLATE, k=1.1, neck=0.07, hem=0.66, w=0.03, wide=26, lines=[[(40, 1.2), (38, 0.95), (36, 0.67)]], line=PLATE)  # white between red braces, its throat bound in red
        p = P('chest', metal); H = BD(0.352, 0.352, [(0.72, 0.98), (0.5, 1.07), (0.3, 1.13)], -180, 180, back=0.27)  # a red kilt cut away over the mail
        patch(p, PLATE, H, [(-176, 0.7, 0.44), (-90, 0.7, 0.42), (-40, 0.7, 0.5), (0, 0.7, 0.58), (40, 0.7, 0.5), (90, 0.7, 0.42), (176, 0.7, 0.44)], HIPS, nz=4, step=10, thick=0.02); ribbon(p, TRIM, H, [(-176, 0.44), (-90, 0.42), (-40, 0.5), (0, 0.58), (40, 0.5), (90, 0.42), (176, 0.44)], 0.018, 0.012, HIPS); done('chest', p)
        p = P('chest'); emblem(p, ACCENT, F, 0.95, 0, 0.1, 0.13, CHEST, ACCENT, out=0.03,
            pts=((-0.35, -1), (0.35, -1), (0.85, -0.45), (0.95, 0.45), (0.55, 0.05), (0.42, 0.75), (0.2, 0.25), (0.0, 1.15), (-0.2, 0.25), (-0.42, 0.75), (-0.55, 0.05), (-0.95, 0.45), (-0.85, -0.45))); done('chest', p)
        belt(PLATE, h=0.09, plate=TRIM)
        gauntlets(cuff=PLATE, hand_=PLATE, rim=TRIM, m=metal, flare=1.4); leggings(MAIL, knee=PLATE, rim=TRIM, m=metal); shoes(sw=LEATHER, toe=PLATE, cuff=PLATE, rim=TRIM, top=0.27, flare=1.3)

    own_cape(objs, 'chest', 'Mage_Cape', CAPE, rig, matte, f'Cloth_chest_{len(objs["chest"])}', off=0.12)  # (the game hides hers under it, gearLook.ts)
    return join_slots(objs, 'Cloth')


def drop(c):  # the preview: her book and her own hat gone
    return ['Spellbook', 'Spellbook_open', 'Mage_Hat']


# How far the human Mage's body reaches round each bone (armourkit.py, reach): what a broader race's is measured against.
GIRTH_MAGE = {'chest': (0.231, 0.202, 0.269), 'spine': (0.238, 0.279, 0.238), 'hips': (0.28, 0.251, 0.261), 'upperarm.l': (0.081,), 'lowerarm.l': (0.113,),
              'hand.l': (0.107,), 'upperleg.l': (0.088,), 'lowerleg.l': (0.1,)}
make_sets('cloth', SRC, OUT, CLASSES, PAL, paint_atlas, build, drop, atlas=(1024, 512), shine=(0.35, 0.45),
          girth=('Mage_Body', 'Mage_ArmLeft', 'Mage_LegLeft'), girth_ref=GIRTH_MAGE)
