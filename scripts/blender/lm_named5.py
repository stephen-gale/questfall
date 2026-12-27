# The parts of WoW's bigger places that ours left out (a fort's inn, a village's mine): each after its own picture (docs/landmark-census.md).
#
#   python scripts/blender/lm_named5.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_named4
from lm_named4 import *
from lm_named3 import annulus

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
ROWEW = P('#5c5a56', '#767470', 0.6, 0.45, var='#4a4846'); ROWET = P('#443c36', '#5a5048', 0.62, 0.35, var='#38322e'); ROWER = Roof('#4c4a48', '#3e3c3c', '#34302e'); ROWEST = Stone('#7a7c80', '#6c6e72', '#888a8e', '#96989c', '#54565a', '#34363a')
ARATH = Stone('#7c8084', '#6e7276', '#8a8e92', '#9a9ea0', '#565a5e', '#363a3e'); ARATHR = Roof('#545e54', '#474f48', '#3a403c'); RUST = P('#8a4a28', '#a8643a', 0.6, 0.45, var='#6e3a20')
BOGW = P('#6a543c', '#88704e', 0.6, 0.4, var='#584632'); BOGR = Roof('#6e6a48', '#5e5a3e', '#4c4230'); YELLW = P('#a8883c', '#c8a654', 0.65, 0.3, var='#94762f')
FORDW = P('#5e4c3a', '#7a644c', 0.62, 0.35, var='#4e3e30'); FORDR = Roof('#56646a', '#48545a', '#3c3a36'); FORDB = P('#24407c', '#34569c', 0.75, 0.25)
INNR = Roof('#4a5668', '#5c6474', '#4e3a2a'); INNW = P('#5a4230', '#76583e', 0.62, 0.35, var='#4a3628'); INNP = P('#c4b490', '#d8caa8', 0.78, 0.2); INNST = Stone('#a89c84', '#988c76', '#b8ac92', '#c4b89e', '#7a705e', '#4c463a')
SHIELD = Paint('#7a4cb4', top='#b888dc', dark=0.85, glow=('#5c34a0', 0.18)); SHIELDL = Paint('#c49cec', dark=1.0, glow=('#8c60d0', 0.25))
RELST = Stone('#5e583c', '#524c34', '#6a6446', '#7a7252', '#403a2a', '#28241a'); RELM = P('#5c6638', '#748048', 0.6, 0.45, var='#4c542e'); RELD = P('#4e4834', '#686044', 0.6, 0.4, var='#403a2a'); RELR = P('#8a6a4a', '#a88460', 0.65, 0.3); RELMD = P('#2e3a22', '#3c4a2c'); RELM2 = P('#6c7c4c', '#88985c', 0.6, 0.4, var='#5a6a40'); RELMD2 = P('#4a5a38', '#5e7046', 0.6, 0.4); RELF = Paint('#1e6a5c', top='#3c9c88', dark=0.8, glow=('#124c40', 0.2)); RELHL = P('#a8966c', '#ccb88c', 0.65, 0.3, var='#8c7a56'); RELH = P('#8a7850', '#b09c70', 0.6, 0.35, var='#6e5e40'); LAVA = Paint('#ff7a1c', dark=1.0, glow=('#e85c10', 0.4))
MAMR = Paint('#5e6874', top='#c4d0d8', dark=0.5, blotch=0.3, var='#505a66'); MAMG = Paint('#28e0f0', dark=1.0, glow=('#10b8d0', 0.4)); MAMD = P('#3a434e', '#4c5662', 0.6, 0.35)
WAYB = P('#6a5638', '#8a7048', 0.7, 0.3); WAYST = Stone('#6c5850', '#604e48', '#786258', '#847062', '#4c3c38', '#2c2220'); WAYL = Paint('#e8f4ff', dark=1.0, glow=('#a8c8e8', 0.4))
SHELLY = P('#7c7c34', '#98944a', 0.6, 0.4, var='#5e6a2c'); SHELLG = Paint('#445424', top='#627430', dark=0.42, blotch=0.5, var='#343e1c'); SHELLD = Paint('#34502c', top='#4c6c3a', dark=0.5, blotch=0.4); HALFW = P('#a08c6c', '#c0ac88', 0.68, 0.3, var='#8a7658'); HALFR = P('#34506c', '#4a6a88', 0.65, 0.3); LANTY = Paint('#ffd080', dark=1.0, glow=('#d89838', 0.4))
BALST = Stone('#50606a', '#46545e', '#5c6e78', '#70828c', '#38444c', '#20282e'); BALG = Paint('#ffb050', dark=1.0, glow=('#d07820', 0.36))
SCARF = Paint('#4a7a70', top='#74a090', dark=0.5, blotch=0.3, var='#4c766c'); SCARRK = Paint('#3a4e68', top='#6c88a4', dark=0.5, blotch=0.35)
VOLST = Paint('#5c4c46', top='#7a6860', dark=0.5, blotch=0.35, var='#4c3e3a'); VOLW = P('#5c4838', '#746050', 0.62, 0.35, var='#4c3a2e'); VOLD = P('#40302a', '#56423a', 0.65, 0.3); VOLR = P('#34241f', '#463430', 0.62, 0.5, var='#2a1c19')
SLAGST = Stone('#4b6049', '#42553f', '#546a52', '#5c745c', '#334232', '#1f281d')
NWOOD = P('#845924', '#9b6e32', 0.7, 0.3, var='#734c1e'); NCAP = P('#906e3e', '#a18151', 0.7, 0.25); NHILL = Paint('#3c4438', top='#566250', dark=0.5, blotch=0.35); NCRY = Paint('#5cc89c', top='#c8f0e0', dark=0.7, glow=('#2c8c68', 0.16)); NINE = P('#caa458', '#e0be74', 0.7, 0.25)
ZEONR = P('#691021', '#841e2f', 0.65, 0.3, var='#570e1d'); ZEONG = P('#8c601f', '#a6782e', 0.7, 0.25); ZEONK = Paint('#4c3c8c', top='#7060b8', dark=0.5, blotch=0.35, var='#40327a'); ZEONF = Paint('#6a5878', top='#84709a', dark=0.7, blotch=0.35)
ANCW = P('#4c5a4c', '#647464', 0.6, 0.4, var='#3e4a3e'); ANCD = P('#343e38', '#48544c', 0.62, 0.35); ANCRK = Paint('#34485c', top='#7c98ac', dark=0.5, blotch=0.35)
FANGW = P('#5c4438', '#785c4c', 0.62, 0.38, var='#4c382e'); FANGD = P('#3e2e28', '#544038', 0.65, 0.3); FANGFL = Paint('#85807a', top='#a09c98', dark=0.8); COLDF = Paint('#50b0ff', dark=1.0, glow=('#2880e0', 0.4))

def gabled(k, half, z, rise, y0, y1, tiles, at=(0, 0), turn=0, rows=5, over=0.35, sag=0.1, ends=None):
    m = k.mark(); k.pitched(half, z, rise, y0, y1, tiles, rows=rows, over=over, sag=sag, ends=ends)
    if turn: k.group(m, rot=(0, 0, turn))
    k.group(m, loc=(*at, 0))

def deadtree(k, x, y, h, paint, lean=0.4):
    k.tube([(x, y, 0), (x + lean * 0.3, y, h * 0.45), (x + lean, y, h)], [h * 0.07, h * 0.05, 0.02], paint, n=6)
    for a, z, l in ((0.4, 0.45, 0.34), (2.6, 0.52, 0.32), (4.2, 0.62, 0.26), (5.5, 0.72, 0.22), (1.6, 0.78, 0.18)): p = (x + lean * z * 0.7, y, h * z); k.tube([p, (p[0] + math.cos(a) * h * l * 0.6, y + math.sin(a) * h * l * 0.6, p[2] + h * l * 0.5), (p[0] + math.cos(a) * h * l, y + math.sin(a) * h * l, p[2] + h * l * 1.05)], [h * 0.034, h * 0.022, 0.015], paint, n=5)

def sheet(k, pts, z, paint):
    """A level sheet with an underside, so its top is always its top."""
    n = len(pts); k.mesh([(x, y, z) for x, y in pts] + [(x, y, 0.02) for x, y in pts], [list(range(n)), list(range(2 * n))[:n - 1:-1]] + [[i, i + n, (i + 1) % n + n, (i + 1) % n] for i in range(n)], paint)

def forlorn():
    """Forlorn Rowe: Morbent Fel's house by the cemetery: long and grey, its boards sprung and patched, a taller gabled end jettied over
    the door, the shingles sagging to a horned ridge, a crooked iron fence and a bare tree."""
    k = Town('lm_pl_forlorn', 980, ROWEST); Y = 1.4
    k.box((7.4, 3.4, 0.4), (0, Y, 0), paint=k.st.foot); k.box((4.8, 3.0, 2.0), (-1.2, Y, 0.35), rot=(0, 1.5, 0), paint=ROWEW); k.box((2.6, 3.4, 2.1), (2.2, Y, 0.35), paint=ROWEW); k.box((3.0, 3.9, 1.7), (2.2, Y - 0.1, 2.45), rot=(0, -2, 0), paint=ROWEW)
    F = Y - 1.52
    for i in range(12): k.box((0.32, 0.08, 1.7 + 0.35 * ((i * 0.618) % 1)), (-3.4 + i * 0.4, F, 0.4), rot=(0, (i * 37 % 9) - 4, 0), paint=ROWEW if i % 3 else ROWET)
    for i in range(8): k.box((0.3, 0.08, 1.5 + 0.2 * (i % 2)), (0.95 + i * 0.36, F - 0.56, 2.5), rot=(0, (i * 53 % 9) - 4, 0), paint=ROWEW if i % 3 else ROWET)
    for x in (-3.55, 1.0, 3.45): k.box((0.26, 0.26, 2.2), (x, F - 0.02 - (0.2 if x > 0 else 0), 0.3), paint=ROWET)
    k.box((3.2, 0.3, 0.26), (2.2, F - 0.55, 2.35), paint=ROWET); [k.tube([(x, F - 0.2, 1.7), (x, F - 0.6, 2.4)], 0.09, ROWET, n=5) for x in (1.1, 2.2, 3.3)]
    for x, z, w, h in ((-2.4, 1.0, 0.7, 0.8), (1.6, 2.85, 0.55, 0.75), (2.8, 2.85, 0.55, 0.75)): y = F - (0.62 if x > 0 else 0.06); k.box((w, 0.1, h), (x, y, z), paint=VOID); [k.box((w + 0.35, 0.07, 0.16), (x, y - 0.06, z + h * t), rot=(0, r, 0), paint=ROWEW) for t, r in ((0.2, 14), (0.62, -10))]
    k.box((0.95, 0.2, 1.55), (2.1, F - 0.22, 0.4), paint=VOID); [k.box((1.4, 0.4, 0.13 * (3 - i)), (2.1, F - 0.5 - 0.35 * i, 0), paint=k.st.tones[1]) for i in range(3)]
    gabled(k, 1.65, 2.3, 1.35, -2.7, 2.7, ROWER, (-1.2, Y), 90, sag=0.28); gabled(k, 1.7, 4.1, 1.6, -2.2, 2.2, ROWER, (2.2, Y), 0, sag=0.2, ends=ROWEW)
    [k.tube([(2.2, Y + s * 2.4, 5.6), (2.2, Y + s * 2.8, 6.1), (2.2, Y + s * 2.9, 6.7)], [0.14, 0.1, 0.02], ROWET, n=5) for s in (-1, 1)]; k.box((0.8, 0.8, 1.6), (-1.6, Y + 0.5, 3.1), rot=(0, 5, 0), paint=k.st.tones[0]); k.box((0.95, 0.95, 0.2), (-1.7, Y + 0.5, 4.65), rot=(0, 5, 0), paint=k.st.trim)
    for i, (x, y, t) in enumerate(((-4.6, -1.6, 8), (-3.4, -1.9, -5), (-2.2, -2.1, 10), (-1.0, -2.2, -12), (3.4, -2.0, 14), (4.5, -1.4, -9))): [k.tube([(x + d, y, 0), (x + d + t * 0.012, y, 1.05 + 0.1 * (d == 0))], 0.045, IRON, n=4) for d in (-0.4, -0.2, 0, 0.2, 0.4)]; [k.box((1.15, 0.06, 0.07), (x, y, z), rot=(0, t * 0.4, 0), paint=IRON) for z in (0.3, 0.85)]
    deadtree(k, 4.6, 0.8, 5.4, ROWET, 0.5); k.bush(-4.4, 0.4, 0.5); return k

def arathor():
    """The Tower of Arathor in Stromgarde: a fat round tower of grey stone bound twice in rusted iron, and on corbels a jettied head
    of eight sides with gabled bays under a broken green roof; a stair up to the door, spiked beams, fallen wall about it."""
    k = Town('lm_pl_arathor', 981, ARATH); st = k.st; Y = 1.0
    k.drum(2.5, 2.35, 0, 1.0, 2, n=16, at=(0, Y)); k.drum(2.2, 1.95, 1.0, 4.4, 6, n=16, at=(0, Y)); k.ring(2.5, 0.95, 0.3, (0, Y)); [k.ring(q, z, 0.42, (0, Y), n=16, paint=RUST) for q, z in ((2.58, 0.35), (2.3, 1.55))]
    k.corbels(2.0, 4.2, 16, (0, Y)); k.lathe([(1.95, 0), (2.5, 0.7)], (0, Y, 4.0), 8, TIMBER); k.cyl(2.55, 2.55, 1.6, (0, Y, 4.7), n=8, paint=st.tones[0]); [k.ring(2.68, z, 0.2, (0, Y), n=8, paint=TIMBER) for z in (4.65, 6.2)]
    k.lathe([(3.0, 0), (1.6, 1.1), (0.5, 2.5), (0.0, 2.9)], (0, Y, 6.35), 8, ARATHR.rows[0]); [k.lathe([(3.0 - 0.62 * i, 0.0), (2.6 - 0.62 * i, 0.32)], (0, Y, 6.4 + 0.52 * i), 8, ARATHR.rows[i % 2]) for i in range(4)]
    for a in (-90, -18, 54, 198, 126):
        m = k.mark(); k.box((1.3, 1.0, 1.5), (0, -2.6, 4.75), paint=st.tones[2]); k.box((0.62, 0.1, 0.85), (0, -3.14, 5.1), paint=VOID); [k.box((0.1, 0.12, 0.95), (x, -3.17, 5.05), paint=TIMBER) for x in (-0.36, 0, 0.36)]; k.box((1.5, 0.2, 0.18), (0, -3.1, 4.7), paint=TIMBER); [k.tube([(s * 0.5, -2.2, 3.9), (s * 0.5, -3.05, 4.75)], 0.11, TIMBER, n=5) for s in (-1, 1)]
        gabled(k, 0.72, 6.2, 0.95, -3.35, -1.2, ARATHR, rows=3, over=0.2, ends=TIMBER); k.group(m, rot=(0, 0, a + 90)); k.group(m, loc=(0, Y, 0))
    k.tube([(0, Y, 9.0), (0, Y, 10.0)], 0.06, IRON, n=4); k.round_door(Y - 2.5, 1.0, 1.9); [k.box((1.6, 0.4, 0.14 * (5 - i)), (0, Y - 2.9 - 0.38 * i, 0), paint=st.tones[i % 3]) for i in range(5)]
    for x, y, t in ((-3.4, -2.2, 24), (3.5, -2.0, -20)): m = k.mark(); k.box((2.6, 0.34, 0.34), (0, 0, 0.55), paint=IRON); [k.tube([(d, 0, 0.7), (d + 0.5 * q, r, 1.1 if q else 1.5)], [0.12, 0.01], IRON, n=4) for d in (-1.1, 0, 1.1) for q, r in ((0, 0), (1, 0.4), (-1, -0.4))]; [k.box((0.24, 0.9, 0.24), (d, 0, 0.1), rot=(40, 0, 0), paint=TIMBER) for d in (-1, 1)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    for x, y, w, h, t in ((-4.2, 2.4, 2.4, 2.8, 70), (4.3, 2.2, 2.4, 2.2, -66)): k.wall((x - math.cos(math.radians(t)) * w / 2, y - math.sin(math.radians(t)) * w / 2), (x + math.cos(math.radians(t)) * w / 2, y + math.sin(math.radians(t)) * w / 2), 0, h, max(3, round(h / 0.5)), 4)
    [k.rock(r, (x, y, 0), paint=st.tones[1]) for x, y, r in ((-3.6, 0.2, 0.5), (3.8, 0.0, 0.45), (2.4, -2.9, 0.35))]; return k

def swampmanor():
    """Swamplight Manor: a low house of bog timber, long thatch-shingled roof with a dormer over the porch, two lit torches, moss hanging
    from it, and a plank walk to the door between great yellow pointed posts."""
    k = Town('lm_pl_swampmanor', 982, BEARS); Y = 1.6; F = Y - 1.5
    k.box((6.6, 3.8, 0.35), (0, Y - 0.2, 0), paint=BOGW); k.box((5.8, 2.8, 2.0), (0, Y + 0.1, 0.35), paint=BOGW)
    for i in range(15): x = -2.75 + i * 0.393; abs(x) > 0.8 and k.box((0.34, 0.08, 1.85), (x, F + 0.16, 0.4), rot=(0, (i * 41 % 5) - 2, 0), paint=BOGW if i % 2 else BEARD)
    [k.box((0.28, 0.28, 2.1), (x, F - 0.2, 0.3), paint=BEARD) for x in (-2.95, -1.0, 1.0, 2.95)]; k.box((6.5, 0.32, 0.4), (0, F - 0.2, 2.15), paint=RUST); k.box((1.5, 0.2, 1.7), (0, F + 0.12, 0.35), paint=VOID); [k.torch(s * 1.0, F - 0.45, 1.55) if hasattr(k, 'torch') else k.fire(s * 1.25, F - 0.55, 0.35) for s in (-1, 1)]
    for s in (-1, 1): k.box((1.0, 0.1, 0.12), (s * 2.0, F + 0.06, 1.3), rot=(0, s * 38, 0), paint=BEARD); k.box((1.0, 0.1, 0.12), (s * 2.0, F + 0.05, 1.3), rot=(0, s * -38, 0), paint=BEARD)
    gabled(k, 2.1, 2.45, 1.7, -3.2, 3.2, BOGR, (0, Y), 90, sag=0.22); k.box((1.2, 1.4, 0.9), (0, F + 0.35, 2.9), paint=BOGW); k.box((0.55, 0.1, 0.55), (0, F - 0.4, 3.05), paint=PANE); gabled(k, 0.75, 3.7, 0.75, F - 0.65, F + 1.4, BOGR, rows=3, over=0.2, ends=BEARD)
    k.box((0.7, 0.7, 1.7), (2.1, Y + 0.9, 3.3), paint=k.st.tones[0]); k.box((0.85, 0.85, 0.2), (2.1, Y + 0.9, 4.95), paint=k.st.trim)
    for i in range(9): x = -3.2 + i * 0.8; l = 0.45 + 0.5 * ((i * 0.618) % 1); k.fin([(x, F - 0.72, 2.45), (x + 0.05, F - 0.75, 2.45 - l)], [0.32, 0.05], [0.1, 0.03], VORDM)
    for i in range(6): k.box((1.7, 0.5, 0.1), (0.06 * math.sin(i * 2), F - 0.95 - i * 0.56, 0.32 - 0.035 * i), rot=(0, math.sin(i * 3) * 3, math.sin(i * 1.7) * 4), paint=YELLW)
    for s in (-1, 1):
        for y, h in ((F - 1.5, 0.95), (F - 3.7, 1.35)): k.cyl(0.26, 0.24, h, (s * 1.15, y, 0), n=6, paint=YELLW); k.cyl(0.24, 0.02, 0.42, (s * 1.15, y, h), n=6, paint=NCAP)
    k.barrel(2.6, F - 1.0, 0.38); k.bush(-3.4, F - 0.8, 0.5); k.bush(3.6, 0.6, 0.45); deadtree(k, -4.3, 1.6, 5.0, BEARD, -0.5); return k

def fordragon():
    """Fordragon Hold: the Alliance's siege works before the Wrathgate: a tall square tower of stone framed in timber under a pointed
    slate cap with scaffold poles about it, a second stump of one, broken palisade and planks down the snow, a blue standard."""
    k = Town('lm_pl_fordragon', 983, ARATH); st = k.st
    def tower(x, y, w, h, cap=True):
        k.box((w + 0.5, w + 0.5, 0.8), (x, y, 0), paint=st.foot, taper=0.9); n = round((h - 0.8) / 0.62)
        for i in range(n): k.box((w * (1 - 0.012 * i), w * (1 - 0.012 * i), 0.6), (x, y, 0.8 + i * 0.62), paint=st.tones[i % 3])
        T = 0.8 + n * 0.62
        for a in (-1, 1):
            for b in (-1, 1): k.tube([(x + a * w * 0.54, y + b * w * 0.54, 0.4), (x + a * w * 0.49, y + b * w * 0.49, T)], 0.15, FORDW, n=5); k.tube([(x + a * w * 0.74, y + b * w * 0.74, 0), (x + a * w * 0.72, y + b * w * 0.72, T * (0.95 if a > 0 else 0.72))], 0.07, BEARD, n=5)
        for z in (1.7, 3.3, T - 0.2):
            if z > T: continue
            for i in range(4): m = k.mark(); k.box((w + 0.3, 0.2, 0.22), (0, -w * 0.52, z), paint=FORDW); z < T - 1 and [k.box((0.13, 0.12, 1.5), (s * w * 0.24, -w * 0.51, z + 0.15), rot=(0, s * 28, 0), paint=FORDW) for s in (-1, 1)]; k.group(m, rot=(0, 0, 90 * i)); k.group(m, loc=(x, y, 0))
        if cap:
            k.box((w + 0.7, w + 0.7, 0.2), (x, y, T), paint=FORDW); k.box((w * 0.85, w * 0.85, 1.1), (x, y, T + 0.1), paint=VOID); [k.box((0.24, 0.24, 1.2), (x + a * w * 0.55, y + b * w * 0.55, T + 0.1), paint=FORDW) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]; [k.box((w + 0.5, 0.14, 0.5), (x, y + b * w * 0.58, T + 0.15), paint=FORDW) for b in (-1, 1)]; k.hip(w + 0.8, w + 0.8, T + 1.25, 2.3, FORDR, at=(x, y), rows=5, curve=0.25, over=0.2); k.tube([(x, y, T + 3.4), (x, y, T + 4.5)], 0.06, IRON, n=4)
    tower(-1.6, 1.4, 2.1, 5.2); tower(3.2, 2.2, 1.7, 2.8, False); k.merlons(1.05, 2.75, 6, (3.2, 2.2), h=0.6)
    k.box((0.9, 0.15, 1.6), (-1.6, 0.2, 0.7), paint=VOID); [k.box((0.18, 0.2, 1.75), (-1.6 + s * 0.52, 0.12, 0.7), paint=FORDW) for s in (-1, 1)]; [k.box((1.3, 0.38, 0.2 * (4 - i)), (-1.6, -0.1 - 0.36 * i, 0), paint=FORDW) for i in range(4)]
    for i in range(9): k.box((0.42, 1.8, 0.12), (0.4 + i * 0.44, -2.1 + 0.32 * i, 0.12 + 0.1 * math.sin(i * 2.1)), rot=(math.sin(i * 1.3) * 7, math.sin(i * 2.3) * 9, 34 + math.sin(i) * 8), paint=FORDW if i % 3 else BEARD)
    for i in range(6): k.tube([(1.0 + i * 0.36, 0.6, 0), (1.0 + i * 0.36 + 0.1, 0.5 + 0.12 * (i % 2), 1.9 - 0.25 * (i % 3))], [0.17, 0.13], BEARD, n=6)
    k.tube([(-3.6, -1.4, 0), (-3.6, -1.4, 3.0)], 0.08, BEARD, n=5); k.box((0.95, 0.07, 1.5), (-3.05, -1.4, 1.35), paint=FORDB); k.box((0.34, 0.09, 0.4), (-3.05, -1.42, 1.95), paint=CRIMGOLD); k.crate(-3.4, 0.2, 0.75, 12); k.barrel(4.2, -0.6, 0.4); [k.rock(r, (x, y, 0), paint=MAMR) for x, y, r in ((5.0, 1.0, 0.8), (-4.4, 2.4, 1.0), (0.9, 3.4, 0.8))]; return k

def westguardinn():
    """The inn at Westguard Keep: tall and narrow, its blue slate roof sweeping up to the front with beams bursting through the ridge, a
    boom out of the gable with the crested shield on chains, half timber over cream stone, a round porch with a glazed bay."""
    k = Town('lm_pl_westguardinn', 984, INNST); st = k.st; Y = 0.8; F = Y - 2.1
    k.box((3.7, 4.6, 0.9), (0, Y, 0), paint=st.tones[0]); k.box((3.9, 4.8, 0.2), (0, Y, 0.85), paint=st.trim); k.box((3.3, 4.2, 2.7), (0, Y, 1.0), paint=INNP)
    for s in (-1, 1): [k.tube([(s * 1.68, y, 0.9), (s * 1.72, y, 3.8)], 0.15, INNW, n=5) for y in (F, Y - 0.7, Y + 0.7, Y + 2.1)]; [k.box((0.14, 4.4, 0.2), (s * 1.7, Y, z), paint=INNW) for z in (1.1, 2.3, 3.6)]
    [k.box((3.6, 0.2, 0.2), (0, F, z), paint=INNW) for z in (1.1, 2.45, 3.6)]; [k.box((0.16, 0.16, 2.6), (x, F - 0.02, 1.0), paint=INNW) for x in (-0.65, 0.65)]; k.bigwindow(-1.15, F - 0.05, 1.35, 0.65, 0.9); k.bigwindow(0, F - 0.05, 2.75, 0.8, 0.9)
    for s in (-1, 1): k.mesh([(s * 1.7, F - 0.1, 3.7), (0, F - 0.1, 3.7), (0, F - 0.1, 6.5)][::s], [[0, 1, 2]], INNP)
    n = 6
    for s in (-1, 1):
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n; sw = lambda t: (s * 2.35 * (1 - t) ** 1.25, 3.2 + 3.5 * t)
            a, b = sw(t0), sw(t1); lift = lambda y: 0.55 * ((Y - y) / 2.6) ** 2 + (0.35 if y < Y else 0) * ((Y - y) / 2.6)
            ys = [F - 0.55 + j * (5.3 / 6) for j in range(7)]
            for j in range(6): y0, y1 = ys[j], ys[j + 1]; q = [(a[0] * 1.03, y0, a[1] - 0.08 + lift(y0)), (a[0] * 1.03, y1, a[1] - 0.08 + lift(y1)), (b[0], y1, b[1] + 0.06 + lift(y1)), (b[0], y0, b[1] + 0.06 + lift(y0))]; r = [(x - s * 0.12, y, z - 0.18) for x, y, z in q]; f = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]; k.mesh(q + r, f if s < 0 else [g[::-1] for g in f], INNR.rows[(i + j) % 2])
        k.tube([(s * 2.35 * (1 - t) ** 1.25, F - 0.58, 3.95 + 3.5 * t) for t in (0, 0.2, 0.4, 0.6, 0.8, 1)], 0.17, INNW, n=5)
    k.tube([(0, F - 0.6, 7.4), (0, Y, 6.75), (0, Y + 2.6, 7.2)], 0.2, INNW, n=6); [k.box((0.3, 0.5, 1.6), (0, y, z), rot=(-14, 0, 0), paint=INNW) for y, z in ((Y - 0.9, 6.5), (Y + 0.7, 6.3), (Y + 2.2, 6.4))]
    k.tube([(0, F + 0.3, 6.6), (-0.2, F - 0.9, 7.6), (-0.9, F - 2.3, 7.9)], [0.24, 0.22, 0.16], INNW, n=6); [k.tube([(x, y, 7.75), (x, y, 6.9)], 0.035, IRON, n=4) for x, y in ((-0.5, F - 1.5), (-0.85, F - 2.2))]
    m = k.mark(); k.prism([(-0.5, 0.6), (0.5, 0.6), (0.52, 0), (0, -0.75), (-0.52, 0)], -0.08, 0.08, IRON); k.prism([(-0.38, 0.48), (0.38, 0.48), (0.4, 0), (0, -0.55), (-0.4, 0)], -0.12, 0.12, FORDB); k.ball(0.22, (0, -0.1, 0.05), scale=(1, 0.5, 1.1), paint=CRIMGOLD, sub=2); k.ball(0.22, (0, 0.1, 0.05), scale=(1, 0.5, 1.1), paint=CRIMGOLD, sub=2); k.group(m, rot=(0, 0, 32)); k.group(m, loc=(-0.68, F - 1.85, 6.35))
    k.box((1.3, 1.2, 2.0), (0.5, F - 0.4, 0.5), paint=INNP); k.box((0.75, 0.1, 1.5), (0.5, F - 1.03, 0.75), paint=VOID); gabled(k, 0.85, 2.3, 1.1, F - 1.3, F + 0.4, INNR, (0.5, 0), rows=4, over=0.2, ends=INNW); [k.tube([(0.5 + s * 0.62, F - 1.1, 0.4), (0.5 + s * 0.66, F - 1.1, 2.4)], 0.12, INNW, n=5) for s in (-1, 1)]; [k.box((1.3, 0.36, 0.16 * (4 - i)), (0.5, F - 1.2 - 0.34 * i, 0), paint=st.tones[i % 3]) for i in range(4)]
    X = 2.5; k.cyl(1.75, 1.65, 0.75, (X, Y + 0.5, 0), n=14, paint=st.tones[1]); k.ring(1.8, 0.7, 0.18, (X, Y + 0.5), n=14); k.cyl(1.35, 1.35, 0.8, (X, Y + 0.5, 0.85), n=12, paint=INNW); [k.tube([(X + math.cos(a) * 1.35, Y + 0.5 + math.sin(a) * 1.35, 0.85), (X + math.cos(a) * 1.35, Y + 0.5 + math.sin(a) * 1.35, 2.9)], 0.1, INNW, n=5) for a in (i / 9 * math.tau for i in range(9))]; k.cyl(1.2, 1.2, 1.2, (X, Y + 0.5, 1.65), n=12, paint=PANE); [k.lathe([(1.95 - 0.42 * i, 0), (1.5 - 0.42 * i, 0.34)], (X, Y + 0.5, 2.8 + 0.32 * i), 12, INNR.rows[i % 2]) for i in range(4)]
    k.cart(-3.4, -0.6, 24); k.barrel(-2.3, F - 0.3, 0.36); k.bush(3.9, -1.6, 0.45); return k

def transitus():
    """The Transitus Shield: the bubble over the red dragonflight's camp in Coldarra. The bubble is only light, so the game draws it (LIGHT,
    src/ui/living.ts: 4.6 m round); here is what's under it, on the zone's own ground (firs, a boulder, the flight's red standard by a fire) and the
    snowy rock about its foot, open at the front to walk in."""
    k = Town('lm_pl_transitus', 985, BALST); Y = 0.8; R = 4.6
    for i in range(20): a = i / 20 * math.tau; s = 0.5 + 0.45 * ((i * 0.618) % 1); (math.sin(a) > -0.72) and k.rock(s, (math.cos(a) * (R + 0.4), Y + math.sin(a) * (R + 0.4), 0), paint=MAMR)
    GREEN, WHITE = P('#34443c', '#4a5c50', 0.55, 0.4), P('#dce6ee', '#ffffff', 0.85, 0.15)
    for x, y, h in ((-5.9, -1.6, 2.6), (6.0, -1.2, 2.9), (-6.0, 2.4, 3.2), (6.1, 2.6, 2.4), (-2.6, 2.4, 2.4), (-1.2, 3.7, 2.8), (1.4, 3.6, 2.2), (3.0, 1.8, 1.9)):
        k.tube([(x, y, 0), (x, y, h * 0.5)], 0.13, BEARD, n=5)
        for j in range(3): k.cyl(h * (0.32 - 0.075 * j), 0.05, h * 0.42, (x, y, h * (0.2 + 0.22 * j)), n=8, paint=GREEN); k.cyl(h * (0.2 - 0.05 * j), 0.03, h * 0.28, (x, y, h * (0.35 + 0.22 * j)), n=8, paint=WHITE)
    k.crag(-2.9, 0.2, 0.8, 1.0, MAMR); k.tube([(1.9, 0.6, 0), (1.9, 0.6, 2.9)], 0.08, BEARD, n=5); k.tube([(1.45, 0.55, 2.7), (2.35, 0.55, 2.7)], 0.06, BEARD, n=5); k.prism([(1.52, 2.68), (2.28, 2.68), (2.28, 1.4), (1.9, 1.1), (1.52, 1.4)], 0.5, 0.56, P('#8c1c20', '#b02c2c', 0.7, 0.25)); k.ball(0.17, (1.9, 0.47, 2.05), scale=(1, 0.4, 1.2), paint=CRIMGOLD, sub=2)
    k.fire(0.2, 1.2, 0.55); k.crate(2.8, -0.2, 0.6, 20); k.crate(2.5, 0.5, 0.45, 50); k.barrel(-1.6, 1.0, 0.32); k.logs(-1.0, 0.1, 3, 1.1, 0.16, 30); return k

def reliquary():
    """A reliquary of Zul'Drak, from both its pictures drawn large: a wide low disc of carved stone in a pool of fire, its lip overhanging
    a band of knotwork; four ramps of mossy cobbles between stone kerbs, coursed masonry under their sides; on the disc a raised inner
    ring where eight skulls face a small green font, each with its spine running out along a carved plinth to a horn rearing at the end."""
    k = Town('lm_pl_reliquary', 986, RELST); st = k.st; Y = 0.4; R = 3.3; H = 1.0; n = 16; pol = lambda a, r, z: (math.cos(a) * r, Y + math.sin(a) * r, z)
    sheet(k, [(math.cos(i / 30 * math.tau) * (6.0 + 0.6 * math.sin(i * 1.9)), Y + math.sin(i / 30 * math.tau) * (5.3 + 0.5 * math.sin(i * 2.7))) for i in range(30)], 0.22, LAVA)
    k.cyl(R - 0.25, R - 0.2, H - 0.25, (0, Y, 0), n=n, paint=RELD); [k.tube([pol(a + t * 0.05, R - 0.17 + 0.03 * (t % 2), 0.42 + 0.13 * math.sin(t * 1.6 + f)) for t in range(0, 9, 2)], 0.045, st.trim, n=4) for a in [q / 16 * math.tau for q in range(16)] for f in (0, math.pi)]
    k.cyl(R + 0.08, R + 0.02, 0.3, (0, Y, H - 0.3), n=n, paint=st.trim); k.cyl(R - 0.22, R - 0.22, 0.05, (0, Y, H), n=n, paint=st.tones[1])
    annulus(k, R - 0.42, R - 0.26, H + 0.02, H + 0.1, (0, Y), RELR); annulus(k, 2.3, 2.42, H + 0.02, H + 0.1, (0, Y), RELR)
    for q in range(24):   # the ring of paving between them, each slab its own shade, with a bone laid on every third
        a0, a1 = (q + 0.05) / 24 * math.tau, (q + 0.95) / 24 * math.tau; k.mesh([pol(a0, 2.45, H + 0.09), pol(a1, 2.45, H + 0.09), pol(a1, R - 0.45, H + 0.09), pol(a0, R - 0.45, H + 0.09), pol(a0, 2.45, H), pol(a1, 2.45, H), pol(a1, R - 0.45, H), pol(a0, R - 0.45, H)], [[3, 2, 1, 0], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], (RELD, st.foot, RELD, st.tones[1])[q % 4])
        if q % 3 == 1: am = (a0 + a1) / 2; k.tube([pol(am - 0.1, 2.66, H + 0.13), pol(am, 2.72, H + 0.15), pol(am + 0.1, 2.66, H + 0.13)], [0.03, 0.06, 0.03], RELH, n=4)
    k.cyl(2.28, 2.2, 0.16, (0, Y, H), n=n, paint=RELM)
    for r0, r1, m in ((1.55, 2.12, 18), (0.95, 1.5, 12)):
        for q in range(m): a0, a1 = (q + 0.06) / m * math.tau, (q + 0.94) / m * math.tau; k.mesh([pol(a0, r0, H + 0.23), pol(a1, r0, H + 0.23), pol(a1, r1, H + 0.23), pol(a0, r1, H + 0.23), pol(a0, r0, H + 0.1), pol(a1, r0, H + 0.1), pol(a1, r1, H + 0.1), pol(a0, r1, H + 0.1)], [[3, 2, 1, 0], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], (st.tones[0], RELD, st.tones[1])[(q * 5 + m) % 3])
    k.cyl(0.78, 0.7, 0.42, (0, Y, H + 0.1), n=12, paint=st.trim); k.cyl(0.52, 0.52, 0.05, (0, Y, H + 0.5), n=12, paint=RELF)
    for e, a in enumerate((-90, 0, 90, 180)):
        L = 2.7; z = lambda y: H * (1 - (y / L) ** 1.0) + 0.04; m = k.mark(); y0 = -R + 0.12
        k.mesh([(-0.95, y0, H - 0.04), (0.95, y0, H - 0.04), (1.12, y0 - L, 0.04), (-1.12, y0 - L, 0.04), (-0.95, y0, 0), (0.95, y0, 0), (1.12, y0 - L, 0), (-1.12, y0 - L, 0)], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], RELMD)
        for r in range(6):   # cobbles, no two alike
            for c in range(4 if r % 2 else 5):
                t = (r + 0.5) / 6 * L; w = 0.95 + 0.17 * t / L; x = ((c + 0.5) / (4 if r % 2 else 5) * 2 - 1) * (w - 0.06); q = (r * 7 + c * 3 + e * 5) * 0.618 % 1; rx = 0.25 + 0.06 * q if r % 2 else 0.2 + 0.05 * q; ry = 0.25 + 0.05 * (1 - q); x = max(-w + rx + 0.02, min(w - rx - 0.02, x + 0.07 * math.sin(q * 20)))
                P6 = [(x + math.cos(j / 7 * math.tau + q * 3) * rx * (1 + 0.16 * math.sin(j * 2.3 + q * 9)), t + math.sin(j / 7 * math.tau + q * 3) * ry * (1 + 0.14 * math.cos(j * 1.9 + q * 7))) for j in range(7)]
                k.mesh([(X, y0 - T, z(T) - 0.05) for X, T in P6] + [(x + (X - x) * 0.82, y0 - t - (T - t) * 0.82, z(t + (T - t) * 0.82) + 0.045) for X, T in P6], [list(range(7, 14))[::-1]] + [[j, j + 7, (j + 1) % 7 + 7, (j + 1) % 7] for j in range(7)], (RELM, RELM2, RELM, RELMD2)[int(q * 4)])
        for s in (-1, 1):
            k.tube([(s * 1.05, y0 + 0.1, H + 0.06), (s * 1.25, y0 - L - 0.12, 0.1)], 0.17, st.trim, n=4)
            for i, (t, zz, w) in enumerate(((0.35, 0.08, 0.6), (1.0, 0.08, 0.62), (1.65, 0.08, 0.5), (0.3, 0.38, 0.5), (0.9, 0.38, 0.5))): k.box((0.14, w, 0.25), (s * (1.0 + 0.07 * t), y0 - t, zz), rot=(0, 0, s * 4), paint=st.tones[(i + e) % 3])
        k.group(m, rot=(0, 0, a + 90)); k.group(m, loc=(0, Y, 0))
    for i in range(8):
        a = i / 8 * math.tau + math.pi / 8; tall = i % 2 == 0; m = k.mark(); T = H + 0.2   # built along +x, its skull towards the font
        k.box((0.56, 0.5, 0.5), (1.92, 0, T), paint=st.foot, taper=1.12); [k.box((0.62, 0.56, 0.07), (1.92, 0, T + zz), paint=st.trim) for zz in (0, 0.46)]; k.ball(0.13, (2.2, 0, T + 0.27), scale=(0.5, 1, 1), paint=RELH, sub=1); k.box((0.9, 0.2, 0.16), (1.35, 0, T), rot=(0, -8, 0), paint=st.trim)
        k.tube(spline([(1.0, 0, T + 0.42), (1.4, 0, T + 0.4), (1.85, 0, T + 0.62), (2.25, 0, T + 0.74), (2.52, 0, T + 1.0), (2.56, 0, T + 1.35), (2.68, 0, T + 1.65)] + ([(2.95, 0, T + 1.9), (3.25, 0, T + 1.74)] if tall else [(2.8, 0, T + 1.86)]), 2), [0.12, 0.12, 0.13, 0.15, 0.18, 0.19, 0.19, 0.18, 0.17, 0.15, 0.13, 0.11, 0.09, 0.07, 0.05, 0.03, 0.02][:17 if tall else 15], RELH, n=7)
        [k.ring(r_, z_, 0.09, (x_, 0), n=7, paint=RELH) for r_, x_, z_ in ((0.21, 2.53, T + 1.05), (0.17, 2.57, T + 1.34))]; [k.ball(0.15, (x_, 0, z_), scale=(0.6, 1.1, 1.1), paint=RELH, sub=1) for x_, z_ in ((1.2, T + 0.44), (1.45, T + 0.46), (1.7, T + 0.58))]
        k.ball(0.33, (0.98, 0, T + 0.62), scale=(1.05, 0.92, 0.95), paint=RELHL, sub=2); k.box((0.26, 0.36, 0.26), (0.8, 0, T + 0.24), paint=RELHL, taper=1.15); [k.ball(0.095, (0.69, s * 0.13, T + 0.62), scale=(0.7, 1, 1), paint=VOID, sub=1) for s in (-1, 1)]; k.box((0.05, 0.09, 0.1), (0.66, 0, T + 0.43), paint=VOID); k.box((0.04, 0.28, 0.035), (0.665, 0, T + 0.33), paint=VOID)
        k.group(m, rot=(0, 0, math.degrees(a))); k.group(m, loc=(0, Y, 0))
    return k

def mamcrater():
    """Mam'toth Crater: where the mammoth loa burst his altar: a bowl of blown-up snowy rock, its floor cracked into plates over bright
    blue light, veins of it running out between the boulders."""
    k = Town('lm_pl_mamcrater', 987, BALST); Y = 0.8
    sheet(k, [(math.cos(i / 28 * math.tau) * (4.3 + 0.4 * math.sin(i * 2.3)), Y + math.sin(i / 28 * math.tau) * (3.5 + 0.3 * math.sin(i * 1.7))) for i in range(28)], 0.2, MAMG)
    for ring, (q, c, s) in enumerate(((0, 1, 0.75), (1.45, 7, 0.72), (2.75, 13, 0.66))):
        for i in range(c): a = (i + 0.5 * (ring % 2)) / c * math.tau + 0.2 * math.sin(i * 3.1); x, y = math.cos(a) * q * 1.14, Y + math.sin(a) * q * 0.95; r = s * (0.85 + 0.2 * math.sin(i * 2.7 + ring)); e = 6; k.mesh([(x + math.cos(j / e * math.tau + i) * r * f * (1 + 0.14 * math.sin(j * 2.1 + i)), y + math.sin(j / e * math.tau + i) * r * f * (1 + 0.14 * math.cos(j * 1.7 + i)), z) for f, z in ((1.0, 0.15), (0.92, 0.34 + 0.08 * math.sin(i * 1.9))) for j in range(e)], [list(range(e, 2 * e))] + [[j, (j + 1) % e, (j + 1) % e + e, j + e] for j in range(e)], MAMR if (i + ring) % 3 else MAMD)
    for i in range(17):
        a = math.radians(-58 + 296 * i / 16); q = (i * 0.618) % 1; c, s = math.cos(a), math.sin(a); k.crag(c * 4.9, Y + s * 4.1, 1.15 + 0.35 * q, (1.1 + 0.6 * q) * (1.9 if s > 0.2 else 1), MAMR)
        if i % 2: k.tube([(c * 3.9, Y + s * 3.3, 0.3), (c * 4.25, Y + s * 3.65, 0.9), (c * 4.45, Y + s * 3.8, 1.7 if s > 0.2 else 1.1)], [0.16, 0.12, 0.03], MAMG, n=5)
    for pts in (((-1.0, -2.7), (-1.6, -3.6), (-1.3, -4.4), (-2.0, -5.2)), ((0.9, -2.7), (1.1, -3.7), (2.0, -4.3), (1.9, -5.1)), ((0, -2.7), (0.1, -3.5), (-0.3, -4.3))): k.tube([(x, y, 0.1) for x, y in pts], [0.24, 0.2, 0.15, 0.05][:len(pts)], MAMG, n=5)
    [k.rock(r, (x, y, 0), paint=MAMR) for x, y, r in ((-2.9, -3.7, 0.8), (3.0, -3.8, 0.7), (-0.6, -3.9, 0.32), (0.9, -4.7, 0.3))]; return k

def waygate():
    """The Waygate of Sholazar Basin: two thick tapering pillars of red-brown titan stone on stepped feet, a broken block atop each, and
    between two bronze rings a column of white light, a slab ramp up to it."""
    k = Town('lm_pl_waygate', 988, WAYST); st = k.st; Y = 0.8
    k.cyl(2.3, 2.1, 0.5, (0, Y, 0), n=14, paint=st.tones[1]); k.ring(2.12, 0.45, 0.14, (0, Y), n=14); 
    for s in (-1, 1):
        x = s * 2.15; [k.box((w, w, h), (x, Y, z), paint=q) for w, h, z, q in ((2.0, 0.45, 0, st.foot), (1.74, 0.42, 0.45, st.tones[0]), (1.5, 0.4, 0.87, st.tones[1]), (1.3, 0.22, 1.27, st.trim))]
        n = 20; L = [(1.45, 0.62), (1.8, 0.57), (3.2, 0.54), (4.35, 0.47)]   # a fluted shaft, swelling to its foot
        k.mesh([(x + math.cos(i / n * math.tau) * r * (1 if i % 2 else 0.86), Y + math.sin(i / n * math.tau) * r * (1 if i % 2 else 0.86), z) for z, r in L for i in range(n)], [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(len(L) - 1) for i in range(n)] + [list(range((len(L) - 1) * n, len(L) * n)), list(range(n))[::-1]], st.tones[0])
        [k.ring(r, z, 0.13, (x, Y), n=14, paint=st.trim) for r, z in ((0.68, 1.45), (0.53, 4.0), (0.58, 4.3))]; k.cyl(0.52, 0.86, 0.42, (x, Y, 4.42), n=12, paint=st.tones[1]); k.box((1.7, 1.7, 0.24), (x, Y, 4.84), paint=st.trim); k.box((1.45, 1.45, 0.2), (x, Y, 5.08), paint=st.foot)
        t = (0, 24, 12) if s < 0 else (0, -7, -5); m = k.mark(); k.box((1.15, 1.2, 1.0), (0, 0, 0), paint=st.tones[2], taper=0.92); [k.box((0.5, 0.06, 0.1), (dx, -0.62, zz), paint=st.foot) for dx, zz in ((-0.1, 0.25), (0.1, 0.47), (-0.1, 0.69))]; k.group(m, rot=t); k.group(m, loc=(x, Y, 5.25 if s > 0 else 5.4))
    [k.tube([(q * 2.15 + dx, Y - 0.56, z), (q * 2.15 + dx * 1.3, Y - 0.72, z - 0.35), (q * 2.15 + dx * 0.8, Y - 0.62, z - 0.8)], [0.05, 0.08, 0.02], MOSSF, n=4) for q in (-1, 1) for dx, z in ((-0.4, 5.0), (0.2, 4.95), (0.5, 1.9))]
    annulus(k, 1.08, 1.5, 0.55, 0.79, (0, Y), WAYB); annulus(k, 1.12, 1.62, 5.28, 5.58, (0, Y), st.tones[1]); annulus(k, 1.06, 1.16, 5.24, 5.62, (0, Y), WAYB)
    # (The light between them is only light: LIGHT, src/ui/living.ts.)
    k.mesh([(-0.95, Y - 1.9, 0.6), (0.95, Y - 1.9, 0.6), (1.1, Y - 4.0, 0.02), (-1.1, Y - 4.0, 0.02), (-0.95, Y - 1.9, 0), (0.95, Y - 1.9, 0)], [[3, 2, 1, 0], [0, 1, 5, 4], [1, 2, 5], [0, 4, 3]], st.tones[2]); [k.box((2.05, 0.1, 0.08), (0, Y - 2.1 - 0.36 * i, 0.55 - 0.1 * i), rot=(15, 0, 0), paint=st.foot) for i in range(5)]
    [k.rock(r, (x, y, 0), paint=st.tones[1]) for x, y, r in ((-3.6, -0.6, 0.5), (3.5, -0.9, 0.4), (3.2, 2.2, 0.6))]; k.bush(-2.4, -1.3, 0.45); k.bush(3.7, 0.6, 0.5); return k

def halfshell():
    """The Half Shell at Moa'ki Harbor: a giant sea turtle with the tuskarr's inn on its back: a broad ribbed shell gone green, its head and
    flippers out, a round hall of driftwood under a swept blue roof, strings of lanterns, nets between bent ribs, a ramp down."""
    k = Town('lm_pl_halfshell', 989, BEARS); Y = 0.8; n = 22
    L = [(3.6, 0.0), (4.3, 0.55), (4.75, 1.0), (4.35, 1.3), (3.8, 1.55), (3.2, 1.72)]; v = [(math.cos(i / n * math.tau) * r * 1.12 * (1 + (0.035 if i % 2 else -0.02) * (j < 4)), Y + math.sin(i / n * math.tau) * r * 0.86 * (1 + (0.035 if i % 2 else -0.02) * (j < 4)), z) for j, (r, z) in enumerate(L) for i in range(n)]
    k.mesh(v, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(len(L) - 1) for i in range(n)] + [list(range((len(L) - 1) * n, len(L) * n)), list(range(n))[::-1]], SHELLG)
    [k.tube([(math.cos(a) * r * 1.12, Y + math.sin(a) * r * 0.86, z + 0.03) for r, z in ((4.72, 0.95), (4.4, 1.3), (3.85, 1.55), (3.3, 1.72))], [0.1, 0.17, 0.13, 0.05], SHELLY, n=4) for a in [(i + 0.5 * (i % 3)) / 26 * math.tau for i in range(26)]]
    k.ball(1.0, (-5.6, Y - 0.9, 0.65), scale=(1.35, 0.95, 0.75), paint=SHELLD, sub=2); k.ball(0.62, (-6.6, Y - 1.1, 0.5), scale=(1.1, 0.95, 0.7), paint=SHELLD, sub=2); [k.ball(0.13, (-6.2, Y - 1.05 + s * 0.72, 0.95), paint=VOID, sub=1) for s in (-1, 1)]; [k.fin([(x, y, 0.55), (x + dx * 0.6, y + dy * 0.6, 0.3), (x + dx, y + dy, 0.08)], [1.5, 1.3, 0.3], [0.4, 0.28, 0.08], SHELLD, side=(1, 0.2, 0)) for x, y, dx, dy in ((-2.9, Y - 3.2, -0.9, -2.0), (3.2, Y - 3.0, 1.0, -1.8), (-2.8, Y + 3.2, -0.8, 1.8), (3.2, Y + 3.0, 1.2, 1.7))]
    k.cyl(3.05, 3.05, 0.16, (0, Y, 1.7), n=16, paint=HALFW)
    for i in range(13): a = math.radians(-28 + 236 * i / 12); c, s = math.cos(a), math.sin(a); k.box((0.95, 0.16, 1.75), (c * 2.75, Y + s * 2.3, 1.8), rot=(0, 0, math.degrees(a) + 90), paint=HALFW if i % 2 else BEARW)
    P0 = [(math.cos(math.radians(a)) * 2.95, Y + math.sin(math.radians(a)) * 2.45) for a in (-32, 20, 72, 124, 176, 212)]; [k.tube([(x, y, 1.6), (x * 1.06, y, 3.4)], 0.13, HALFW, n=6) for x, y in P0]
    for (a, b) in zip(P0, P0[1:]): k.tube([(a[0] * 1.06, a[1], 3.4), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 3.1), (b[0] * 1.06, b[1], 3.4)], 0.09, HALFW, n=5); [(k.tube([(a[0] * (1 - t) + b[0] * t, a[1] * (1 - t) + b[1] * t, 3.2), (a[0] * (1 - t) + b[0] * t, a[1] * (1 - t) + b[1] * t, 2.9)], 0.03, ROPE, n=4), k.ball(0.17, (a[0] * (1 - t) + b[0] * t, a[1] * (1 - t) + b[1] * t, 2.75), scale=(0.85, 0.85, 1.1), paint=LANTY, sub=2)) for t in (0.33, 0.67)]
    m = k.mark(); 
    for i in range(7): x0, x1 = -1.5 + i * 0.44, -1.5 + (i + 1) * 0.44; z0, z1 = [0.32 * (q / 1.55) ** 2 * (1.7 if q < 0 else 1.1) for q in (x0, x1)]; k.mesh([(x0, -1.35, z0), (x1, -1.35, z1), (x1, 1.35, z1), (x0, 1.35, z0), (x0, -1.35, z0 + 0.2), (x1, -1.35, z1 + 0.2), (x1, 1.35, z1 + 0.2), (x0, 1.35, z0 + 0.2)], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], HALFR)
    k.group(m, scale=1.35); k.group(m, loc=(-1.0, Y + 0.6, 4.7)); [k.tube([(-1.0 + a * 1.4, Y + 0.6 + b * 1.3, 1.8), (-1.0 + a * 1.3, Y + 0.6 + b * 1.2, 4.9)], 0.14, HALFW, n=6) for a in (-1, 1) for b in (-1, 1)]
    for i in range(9): k.box((1.35, 0.36, 0.1), (0.9 + 0.05 * i, Y - 2.7 - 0.4 * i, 1.8 - 0.21 * i), rot=(27, 0, 6), paint=HALFW); 
    [k.tube([(0.9 + s * 0.72, Y - 2.5, 1.95), (1.35 + s * 0.72, Y - 6.1, 0.08)], 0.1, HALFW, n=5) for s in (-1, 1)]
    for x, h in ((3.3, 2.6), (4.2, 2.0)): k.tube(spline([(x, Y - 1.0, 1.2), (x + 0.5, Y - 1.1, 1.2 + h * 0.6), (x + 1.5, Y - 1.3, 1.2 + h)], 3), [0.26, 0.24, 0.22, 0.18, 0.13, 0.09, 0.04], TUSK, n=6)
    [k.tube([(3.4 + 0.9 * t, Y - 1.05, 2.2 + 1.0 * t), (4.3 + 0.8 * t, Y - 1.1, 1.7 + 0.9 * t)], 0.03, ROPE, n=4) for t in (0, 0.25, 0.5, 0.75, 1)]; return k

def balargarde():
    """Balargarde Fortress: King Ymiron's keep at the edge of the world: one huge blunt tower of ribbed dark stone narrowing in steps, a slit
    of firelight up the whole of its face, spines curling off its shoulders, a broken wall with a great arch on one side and chained posts."""
    k = Town('lm_pl_balargarde', 990, BALST); st = k.st; Y = 2.2
    for i in range(16): a = math.radians(-30 + 240 * i / 15); q = (i * 0.618) % 1; k.crag(math.cos(a) * 5.6, Y + math.sin(a) * 3.6, 1.5, 1.2 + q, ANCRK)
    for w, d, z, h, p in ((7.0, 4.4, 0, 2.2, 0), (5.4, 3.6, 2.2, 2.0, 1), (4.2, 3.0, 4.2, 3.6, 0)): k.box((w, d, h), (0, Y, z), paint=st.tones[p], taper=0.9); k.box((w * 0.95, d * 0.95, 0.24), (0, Y, z + h - 0.14), paint=st.foot)
    for z0, z1, w, d, n in ((0, 3.0, 7.0, 4.4, 6), (2.0, 5.2, 5.4, 3.6, 5), (4.0, 8.6, 4.2, 3.0, 4)):
        for i in range(n):
            x = (i - (n - 1) / 2) * w / n
            if abs(x) < 0.45: continue
            t = 1 - 0.5 * abs(x) / w; k.lathe([(w / n * 0.56, 0), (w / n * 0.52, (z1 - z0) * 0.6), (w / n * 0.36, (z1 - z0) * 0.88), (0.04, z1 - z0)], (x, Y - d * 0.47, z0), 7, st.tones[(i + 1) % 3])
    F = Y - 1.62
    [k.tube([(s * 0.5, F - 0.6, 1.0), (s * 0.42, F - 0.15, 4.2), (s * 0.36, F + 0.1, 7.6), (0, F + 0.15, 8.5)], [0.3, 0.26, 0.22, 0.14], st.trim, n=6) for s in (-1, 1)]; k.prism([(-0.42, 2.6), (0.42, 2.6), (0.34, 7.6), (0, 8.2), (-0.34, 7.6)], F - 0.02, F + 0.4, VOID); [k.box((0.22, 0.1, 0.42), (0, F - 0.06, z), paint=BALG) for z in (3.4, 7.0)]; k.box((0.12, 0.08, 3.4), (0, F - 0.05, 3.7), paint=BALG)
    G = Y - 2.3; k.prism([(-0.75, 0.3), (0.75, 0.3), (0.65, 1.7), (0, 2.5), (-0.65, 1.7)], G - 0.12, G + 0.4, VOID); [k.tube([(s * 0.95, G - 0.2, 0.2), (s * 0.85, G - 0.2, 1.7), (0, G - 0.2, 2.8)], 0.2, st.trim, n=6) for s in (-1, 1)]; [k.box((2.6 - 0.1 * i, 0.4, 0.12 * (4 - i)), (0, G - 0.4 - 0.38 * i, 0), paint=st.tones[i % 3]) for i in range(4)]; [k.lantern(s * 1.5, G - 1.0) for s in (-1, 1)]
    for s in (-1, 1): [k.fin([(s * (w - 0.1), Y - 0.8, z), (s * (w + 0.55), Y - 0.9, z + 0.5), (s * (w + 0.6), Y - 0.95, z + 1.3)], [0.6, 0.45, 0.04], [0.3, 0.2, 0.04], st.tones[2], side=(0, 0.3, 1)) for w, z in ((2.5, 3.6), (2.2, 4.6), (2.0, 5.6), (1.9, 6.5))]; [k.box((0.5, 0.1, 0.7), (s * x, Y - d, z), paint=BALG) for x, d, z in ((1.45, 1.95, 3.0), (2.3, 2.5, 1.0))]
    k.box((1.0, 1.0, 2.6), (-5.9, Y - 1.6, 0), paint=st.tones[0], taper=0.86); k.prism([(-5.5, 1.7), (-3.4, 1.7), (-3.4, 3.4), (-5.5, 2.8)], Y - 2.0, Y - 1.3, st.tones[1]); k.prism([(-5.3, 0.0), (-4.9, 0.0), (-4.9, 1.7), (-5.3, 1.7)], Y - 2.0, Y - 1.3, st.tones[2]); k.merlons(0.55, 2.5, 4, (-5.9, Y - 1.6), h=0.55)
    ps = [(4.2, -0.7), (5.4, -0.4), (6.3, 0.4)]; [(k.tube([(x, y, 0), (x + 0.06, y, 1.7)], [0.2, 0.15], st.tones[1], n=6), k.ball(0.2, (x + 0.06, y, 1.8), paint=st.trim, sub=1)) for x, y in ps]; [k.tube([(a[0], a[1], 1.4), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.95), (b[0], b[1], 1.4)], 0.05, IRON, n=4) for a, b in zip(ps, ps[1:])]; return k

def battlescar():
    """Battlescar Spire: a titan's face of green stone, twice a house high, long and bearded, in a notch of the snowy peaks: heavy brow and
    lidded eyes, a tall crest like a needle, two horned shoulders with fires on them, a stair cut below."""
    k = Town('lm_pl_battlescar', 991, BALST); Y = 1.6; m0 = k.mark()
    k.lathe([(0.9, 0), (1.25, 0.8), (1.6, 2.0), (1.85, 3.4), (1.8, 4.6), (1.3, 5.5), (0.5, 5.9)], (0, Y, 0.4), 12, SCARF); F = Y - 1.6
    k.fin([(0, F - 0.1, 4.4), (0, F - 0.55, 3.3), (0, F - 0.65, 2.75)], [0.5, 0.75, 0.6], [0.4, 0.7, 0.3], SCARF); [k.fin([(s * 0.15, F - 0.35, 4.3), (s * 0.95, F - 0.2, 4.5), (s * 1.6, F + 0.35, 4.2)], [0.42, 0.42, 0.2], [0.5, 0.45, 0.2], SCARF, side=(0, 0, 1)) for s in (-1, 1)]; [k.ball(0.32, (s * 0.72, F - 0.06, 3.85), scale=(1.2, 0.5, 0.55), paint=P("#30504c", "#446a62", 0.6, 0.3), sub=2) for s in (-1, 1)]
    k.box((1.0, 0.24, 0.14), (0, F - 0.1, 2.25), paint=P('#30504c', '#446a62', 0.6, 0.3)); k.ball(0.55, (0, F - 0.02, 2.5), scale=(1.2, 0.5, 0.3), paint=SCARF, sub=2)
    for i in range(7): x = (i - 3) * 0.36; k.tube([(x * 1.35, F + 0.12 + 0.1 * abs(i - 3), 2.3), (x * 1.1, F - 0.12, 1.4), (x * 0.5, F - 0.1, 0.35 + 0.1 * abs(i - 3))], [0.26, 0.24, 0.06], SCARF, n=6)
    k.lathe([(0.75, 0), (0.62, 0.4), (0.3, 0.7), (0.26, 1.7), (0.02, 2.5)], (0, Y, 5.9), 8, SCARF); [k.fin([(s * 1.5, Y - 0.5, 4.2), (s * 2.5, Y - 0.6, 4.7), (s * 2.9, Y - 0.6, 5.9)], [1.0, 0.8, 0.05], [0.7, 0.5, 0.05], SCARF, side=(0, 0.3, 1)) for s in (-1, 1)]
    for s in (-1, 1): k.box((1.2, 1.2, 0.2), (s * 2.0, Y - 0.6, 4.95), paint=k.st.trim); m = k.mark(); k.fire(0, 0, 0.5, False); k.group(m, loc=(s * 2.0, Y - 0.7, 5.2)); k.tube([(s * 1.35, F + 0.2, 4.0), (s * 1.75, F + 0.5, 3.0), (s * 1.5, F + 0.3, 1.7)], [0.3, 0.32, 0.12], SCARF, n=6)
    for bm, _, _ in k.parts[m0:]:  # (Drawn out long and narrow.)
        for v in bm.verts: v.co.x *= 0.9; v.co.z *= 1.26
    for x, y, r, h in ((-3.4, Y, 1.9, 3.6), (3.5, Y + 0.2, 1.9, 4.0), (-2.6, Y + 1.7, 1.9, 5.4), (2.6, Y + 1.8, 1.9, 5.0), (-4.8, Y - 0.8, 1.3, 1.8), (4.9, Y - 0.7, 1.3, 2.2), (0, Y + 2.2, 1.8, 5.2)): k.crag(x, y, r, h, SCARRK); 
    for x, y, z, r in ((-3.3, Y - 0.2, 3.3, 0.8), (3.5, Y, 3.7, 0.8), (-2.6, Y + 1.4, 5.0, 0.8), (2.6, Y + 1.5, 4.6, 0.8)): k.ball(r, (x, y, z), scale=(1.1, 1.1, 0.55), paint=P('#dce8f0', '#ffffff', 0.85, 0.2), sub=2, jitter=0.12)
    [k.box((2.2 + 0.2 * i, 0.42, 0.13 * (4 - i)), (0, F - 0.9 - 0.4 * i, 0), paint=k.st.tones[i % 3]) for i in range(4)]; return k

def voldrune():
    """The Voldrune Dwelling: a half-giant's house: a fat cone of dark studded stone under a hide roof on a horned ridge, a crooked branch
    out of it with a lamp on a chain, and a tall narrow plank room with a lit window leaning from its side, a plank stair up."""
    k = Town('lm_pl_voldrune', 992, ARATH); Y = 1.0
    for i in range(6): r = 2.35 - 0.15 * i; k.cyl(r, r - 0.1, 0.72, (-1.3, Y, 0.7 * i), n=12, paint=VOLST, jitter=0.05); [k.ball(0.14, (-1.3 + math.cos(a) * (r - 0.02), Y + math.sin(a) * (r - 0.02), 0.7 * i + 0.4), paint=IRON, sub=1) for a in ((j + 0.5 * (i % 2)) / 7 * math.tau for j in range(7))] if i % 2 else k.ring(r + 0.06, 0.7 * i + 0.62, 0.14, (-1.3, Y), n=12, paint=VOLD)
    m = k.mark(); 
    for s in (-1, 1): [k.box((3.7, 0.9, 0.16), (0.07 * (j % 2), s * (1.75 - 0.6 * j), 0.0 + 0.62 * j), rot=(s * -46, 0, 0), paint=VOLR) for j in range(3)]; [k.tube([(x, s * 2.2, -0.35), (x, 0, 1.7), (x, -s * 0.35, 2.1)], 0.14, VOLD, n=5) for x in (-1.9, 1.9)]; [k.fin([(x, s * 2.05, -0.2), (x + 0.1, s * 2.25, -0.85)], [0.55, 0.1], [0.1, 0.04], VOLR) for x in (-1.3, -0.4, 0.5, 1.3)]
    k.tube([(2.0, 0, 1.55), (0, 0, 1.4), (-2.2, 0, 1.75)], 0.2, VOLD, n=6); k.group(m, rot=(0, 0, 8)); k.group(m, loc=(-1.3, Y, 4.3))
    k.tube([(-3.2, Y - 0.2, 5.9), (-4.4, Y - 0.6, 6.9), (-5.1, Y - 0.8, 6.8)], [0.3, 0.2, 0.05], VOLD, n=6); [k.tube([p, q], [0.13, 0.02], VOLD, n=5) for p, q in (((-4.0, Y - 0.5, 6.6), (-4.2, Y - 0.5, 7.7)), ((-4.5, Y - 0.6, 6.9), (-5.2, Y - 0.7, 7.5)), ((-3.8, Y - 0.4, 6.4), (-4.8, Y - 0.5, 6.1)))]; k.tube([(-4.7, Y - 0.6, 6.8), (-4.7, Y - 0.6, 5.3)], 0.045, IRON, n=4); k.box((0.42, 0.42, 0.55), (-4.7, Y - 0.6, 4.75), paint=LANTY); [k.box((0.5, 0.5, 0.1), (-4.7, Y - 0.6, z), paint=IRON) for z in (4.68, 5.28)]
    X = 1.9; k.box((2.2, 2.4, 1.1), (X, Y - 0.3, 0), paint=VOLST, taper=0.95); k.box((2.0, 2.3, 3.0), (X, Y - 0.4, 1.1), rot=(0, 3, 0), paint=VOLW); F = Y - 1.62; [k.box((0.24, 0.08, 2.8 - 0.15 * (i % 2)), (X - 0.85 + i * 0.29, F, 1.15), rot=(0, 3 + (i * 31 % 5) - 2, 0), paint=VOLW if i % 2 else BEARW) for i in range(7)]; [k.tube([(X + s * 1.05, F, 0.6), (X + s * 1.1 + 0.15, F, 4.2)], 0.15, VOLD, n=5) for s in (-1, 1)]
    k.box((0.75, 0.1, 1.45), (X - 0.1, F - 0.08, 1.1), paint=VOID); k.box((0.42, 0.1, 0.85), (X + 0.2, F - 0.08, 2.95), paint=LANTY); [k.box((w, 0.13, h), (X + 0.2, F - 0.1, z), paint=VOLD) for w, h, z in ((0.07, 0.85, 2.95), (0.5, 0.07, 3.35), (0.62, 0.12, 2.85))]
    gabled(k, 1.35, 4.0, 1.7, F - 0.5, Y + 1.0, Roof('#4a2420', '#3e1e1a', '#40302a'), (X + 0.15, 0), rows=4, over=0.3, sag=0.2, ends=VOLW); [k.tube([(X + 0.15 + s * 0.5, F - 0.6, 5.1), (X + 0.15 - s * 0.25, F - 0.65, 6.3)], 0.11, VOLD, n=5) for s in (-1, 1)]
    for i in range(6): k.box((1.2, 0.36, 0.1), (X - 0.1, F - 0.35 - 0.38 * i, 0.98 - 0.17 * i), rot=(4, 0, 0), paint=VOLW)
    [k.tube([(X - 0.1 + s * 0.65, F - 0.2, 1.0), (X - 0.1 + s * 0.65, F - 2.4, 0.05)], 0.1, VOLD, n=5) for s in (-1, 1)]; [(k.tube([(x, y, 0), (x, y, 1.9)], 0.13, VOLD, n=5), k.skull(x, y - 0.1, 1.9, 0.34), k.fin([(x, y - 0.05, 1.8), (x, y - 0.12, 0.8)], [0.7, 0.4], [0.12, 0.05], VOLR)) for x, y in ((0.7, -1.9), (3.3, -1.7))]; k.logs(-3.6, -1.6, 3, 1.9, 0.24, 14); return k

def slagwatch():
    """Slag Watch: the fel orcs' tower at the Deathforge: a square block of green-grey masonry with a stair up its side, a wider
    battlemented storey jettied on it on sloped brackets, great slabs leaning before the door, two iron braziers."""
    k = Town('lm_pl_slagwatch', 993, SLAGST); st = k.st; Y = 1.2
    k.house(3.0, 3.0, 0, 3.0, 4, at=(0, Y), nw=4, nd=4); k.box((3.4, 3.4, 0.35), (0, Y, 0), paint=st.foot, taper=0.94); k.box((3.3, 3.3, 0.24), (0, Y, 2.95), paint=st.trim)
    for i in range(4): m = k.mark(); [k.mesh([(x - 0.22, -1.5, 2.3), (x + 0.22, -1.5, 2.3), (x + 0.22, -2.15, 3.25), (x - 0.22, -2.15, 3.25), (x - 0.22, -1.5, 3.25), (x + 0.22, -1.5, 3.25)], [[0, 1, 2, 3], [3, 2, 5, 4], [0, 3, 4], [1, 5, 2]], st.trim) for x in (-1.6, 0, 1.6)]; k.group(m, rot=(0, 0, 90 * i)); k.group(m, loc=(0, Y, 0))
    k.house(4.2, 4.2, 3.2, 4.8, 2, at=(0, Y), nw=5, nd=5); k.box((4.6, 4.6, 0.26), (0, Y, 4.75), paint=st.trim); k.box((4.3, 4.3, 0.06), (0, Y, 5.0), paint=st.foot); [k.box((0.62, 0.62, 0.95), (a * 2.05, Y + b * 2.05, 4.95), paint=st.tones[1], taper=0.8) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]; [k.box((4.4, 0.3, 0.4), (0, Y + b * 2.1, 4.95), paint=st.tones[0]) for b in (-1, 1)]; [k.box((0.3, 4.4, 0.4), (a * 2.1, Y, 4.95), paint=st.tones[0]) for a in (-1, 1)]
    for i in range(9): k.box((1.0, 0.42, 0.3 * (i + 1)), (2.1, Y - 1.9 + 0.4 * i, 0), paint=st.tones[i % 3])
    k.box((1.4, 0.8, 2.9), (2.15, Y + 1.9, 0), paint=st.tones[1]); k.tube([(2.72, Y - 2.1, 0.25), (2.72, Y + 1.7, 3.1)], 0.2, st.trim, n=5)
    F = Y - 1.55; k.box((1.1, 0.16, 1.8), (-0.3, F - 0.08, 0.2), paint=VOID); [k.box((0.3, 0.35, 1.9), (-0.3 + s * 0.7, F - 0.1, 0.1), paint=st.trim) for s in (-1, 1)]; k.box((1.8, 0.4, 0.32), (-0.3, F - 0.1, 2.0), paint=st.trim)
    for x, y, l, t, r in ((-3.4, -0.4, 3.0, 26, 34), (-2.5, -2.0, 3.4, -30, 38)): m = k.mark(); k.box((0.95, 0.42, l), (0, 0, 0), paint=st.foot); [k.box((0.62, 0.5, 0.55), (0.05 * (j % 2), 0, 0.25 + 0.72 * j), paint=st.tones[2]) for j in range(int(l / 0.75))]; k.group(m, rot=(r, 0, t)); k.group(m, loc=(x, y, 0))
    for x, y in ((-1.5, -1.7), (0.9, -2.2)): k.lathe([(0.36, 0), (0.2, 0.2), (0.18, 0.55), (0.42, 0.8), (0.4, 0.9)], (x, y, 0), 8, IRON); m = k.mark(); k.fire(0, 0, 0.55, False); k.group(m, loc=(x, y, 0.8))
    m = k.mark(); k.fire(0, 0, 0.8, False); k.group(m, loc=(0.4, Y, 5.05)); return k

def netherwingmine():
    """The Netherwing Mines: a bell-shaped front of yellow boards between pale ribs, set into a dark hill, a square lit doorway and a
    ladder down in it, and tall green nether crystals bursting from the ground each side."""
    k = Town('lm_pl_netherwingmine', 994, SLAGST); Y = 1.4; F = -0.3
    for x, y, r, h in ((0, Y + 1.6, 3.4, 3.7), (-3.0, Y + 1.0, 2.2, 2.4), (3.1, Y + 1.1, 2.3, 2.6), (-4.5, Y + 0.2, 1.4, 1.2), (4.6, Y + 0.3, 1.4, 1.3)): k.crag(x, y, r, h, NHILL)
    w = lambda z: 2.35 - 0.95 * min(1, z / 1.7) ** 0.7 if z < 1.7 else 1.4 - 0.12 * (z - 1.7); yy = lambda z: F + 0.17 * z
    for i in range(12):
        z = 0.05 + i * 0.32; q = w(z + 0.15)
        if z < 1.75: [k.box((q - 0.72, 0.3, 0.29), (s * (0.72 + (q - 0.72) / 2), yy(z), z), rot=(8, s * 3 * (-1) ** i, 0), paint=NWOOD) for s in (-1, 1)]
        else: [k.box((q - 0.08, 0.3, 0.29), (s * q / 2, yy(z), z), rot=(8, s * 3 * (-1) ** i, 0), paint=NWOOD) for s in (-1, 1)]
    k.mesh([(-2.2, F + 0.5, 0), (2.2, F + 0.5, 0), (1.35, F + 1.1, 3.8), (-1.35, F + 1.1, 3.8), (-2.2, F + 2.5, 0), (2.2, F + 2.5, 0), (1.35, F + 2.5, 3.6), (-1.35, F + 2.5, 3.6)], [[0, 1, 2, 3], [3, 2, 6, 7], [1, 5, 6, 2], [4, 0, 3, 7]], BEARD)
    zs = [0, 0.5, 1.0, 1.4, 1.8, 2.8, 3.95]; [k.tube([(s * (w(z) + 0.06), yy(z) - 0.12, z) for z in zs], 0.19, NCAP, n=6) for s in (-1, 1)]; k.tube([(-1.2, yy(3.95) - 0.12, 3.95), (0, yy(4.05) - 0.12, 4.08), (1.2, yy(3.95) - 0.12, 3.95)], 0.2, NCAP, n=6); k.box((0.26, 0.24, 2.1), (0, yy(2.0) - 0.16, 1.85), rot=(8, 0, 0), paint=NCAP)
    k.box((1.35, 0.4, 1.7), (0, F + 0.1, 0.02), paint=VOID); [k.box((0.24, 0.34, 1.85), (s * 0.74, F - 0.12, 0), paint=NCAP) for s in (-1, 1)]; k.box((1.8, 0.36, 0.26), (0, F - 0.1, 1.72), paint=NCAP); [k.tube([(0.12 + s * 0.2, F - 0.9, 0.02), (0.3 + s * 0.2, F - 0.1, 1.3)], 0.045, BEARD, n=4) for s in (-1, 1)]; [k.tube([(0.12 - 0.2 + 0.18 * t, F - 0.9 + 0.8 * t, 1.28 * t), (0.12 + 0.2 + 0.18 * t, F - 0.9 + 0.8 * t, 1.28 * t)], 0.035, BEARD, n=4) for t in (0.2, 0.45, 0.7)]; k.lantern(-1.9, -1.3)
    for x, y, h, dx in ((-3.6, 0.2, 3.6, -0.9), (-3.1, -0.3, 2.4, -0.2), (-4.3, -0.3, 2.2, -1.2), (-3.7, -0.9, 1.4, 0.2), (3.8, 0.2, 3.0, 0.9), (3.3, -0.3, 1.9, 0.1), (4.4, -0.4, 1.7, 1.0), (-1.9, 2.6, 4.9, -0.7), (1.9, 2.7, 4.6, 0.8)): k.tube([(x, y, 0), (x + dx * 0.8, y, h * 0.8), (x + dx, y, h)], [h * 0.11, h * 0.13, 0.02], NCRY, n=6)
    return k

def shaftzeon():
    """Access Shaft Zeon: the ethereals' way down by Manaforge B'naar: a dark hatch in a bank of violet rock, a stone floor, and a great
    crimson awning billowing over it on gilded poles, a broken cart outside."""
    k = Town('lm_pl_shaftzeon', 995, BALST); Y = 1.6
    for x, y, r, h in ((0, Y + 3.0, 2.8, 3.8), (2.6, Y + 1.5, 2.0, 3.0), (-2.6, Y + 1.6, 2.0, 2.8), (3.9, Y + 0.1, 1.3, 1.6), (-3.9, Y + 0.3, 1.2, 1.3)): k.crag(x, y, r, h, ZEONK)
    k.cyl(2.9, 2.8, 0.16, (0, Y - 1.5, 0), n=16, paint=ZEONF); F = Y - 0.4; k.box((3.0, 1.2, 2.7), (0, F + 0.5, 0.1), paint=IRON); [k.box((0.36, 0.14, 2.4), (-1.25 + i * 0.5, F - 0.14, 0.15), paint=P('#4a4858', '#605e70', 0.6, 0.3)) for i in range(6)]; k.box((1.3, 0.2, 2.0), (0, F - 0.16, 0.15), paint=VOID); [k.box((0.2, 0.3, 2.2), (s * 0.74, F - 0.2, 0.1), paint=ZEONG) for s in (-1, 1)]; k.box((1.7, 0.3, 0.2), (0, F - 0.2, 2.2), paint=ZEONG); k.ball(0.16, (0, F - 0.4, 2.55), paint=MAMG, sub=2)
    # (The awning: a sail of cloth, high at the back, bellying up in the middle.)
    nx, ny = 8, 6; top = lambda u, v: (-2.5 + 5.0 * u, F + 0.2 - 3.7 * v, 3.7 + 0.55 * u + 1.0 * math.sin(u * math.pi) ** 0.7 * math.sin(0.35 + v * 2.3) - 0.25 * v); pts = [top(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; M = len(pts); q = [[j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i] for j in range(ny) for i in range(nx)]
    k.mesh(pts, [f[::-1] for f in q], ZEONR); k.mesh([(x, y, z - 0.07) for x, y, z in pts], q, P('#5c1020', '#74182c', 0.7, 0.25))
    e = [top(i / nx, 1) for i in range(nx + 1)]; k.tube(e, 0.09, ZEONG, n=5); [k.fin([(e[i][0] + 0.31, e[i][1], e[i][2] - 0.02), (e[i][0] + 0.31, e[i][1] - 0.02, e[i][2] - 0.4 - 0.12 * (i % 2))], [0.6, 0.2], [0.07, 0.04], ZEONR) for i in range(nx)]; [k.tube([top(s, j / ny) for j in range(ny + 1)], 0.09, ZEONG, n=5) for s in (0, 1)]
    for u, v in ((0.02, 0.97), (0.98, 0.97), (0.02, 0.15), (0.98, 0.15), (0.36, 0.99)): x, y, z = top(u, v); k.tube([(x, y, 0), (x, y, z + (0.05 if u == 0.36 else 0.45))], 0.12, ZEONG, n=6); k.box((0.36, 0.36, 0.22), (x, y, z - 0.35), paint=ZEONG); k.box((0.4, 0.4, 0.2), (x, y, 0), paint=ZEONG)
    k.cart(3.9, -2.6, 28); k.crate(-1.6, F - 0.9, 0.55, 20); [k.tube([(x, y, 0), (x, y, 0.8)], 0.05, IRON, n=4) and k.ball(0.14, (x, y, 0.9), paint=LANTY, sub=1) for x, y in ((-3.3, -1.2), (2.2, -3.0))]; return k

def ancestors():
    """The Halls of the Ancestors: the vrykul's great doorway in the mountain: thick carved posts with lamps, dragon-headed beams curling up
    at each side, a broad low lintel of boards, flags before it, snowy rock closing over all."""
    k = Town('lm_pl_ancestors', 996, BALST); st = k.st; Y = 1.2
    for x, y, r, h in ((0, Y + 2.2, 3.4, 5.4), (-3.7, Y + 1.0, 2.2, 4.4), (3.7, Y + 1.0, 2.2, 4.8), (-5.2, Y - 0.6, 1.5, 2.4), (5.3, Y - 0.6, 1.5, 2.2)): k.crag(x, y, r, h, ANCRK); k.ball(r * 0.42, (x, y - 0.1, h * 0.93), scale=(1.1, 1.0, 0.5), paint=P('#dce8f0', '#ffffff', 0.85, 0.2), sub=2, jitter=0.12)
    F = Y - 0.7; k.box((6.0, 2.4, 0.6), (0, F + 0.4, 0), paint=ANCD); k.box((5.4, 1.8, 3.2), (0, F + 0.9, 0.6), paint=ANCD); [k.box((5.6 - 0.3 * i, 1.7, 0.34), (0, F + 0.35, 3.7 + 0.32 * i), rot=(-5, 0, 0), paint=ANCW if i % 2 else ANCD) for i in range(4)]
    k.box((1.6, 0.2, 2.5), (0, F - 0.05, 0.6), paint=VOID); [k.box((0.24, 0.3, 2.6), (s * 0.92, F - 0.1, 0.6), paint=ANCW) for s in (-1, 1)]; k.box((2.2, 0.34, 0.3), (0, F - 0.1, 3.1), paint=ANCW); [k.box((0.3, 0.1, 2.2), (s * (2.15 + 0.32 * j), F - 0.04, 0.7), paint=ANCW) for s in (-1, 1) for j in (0, 1)]
    for s in (-1, 1):
        x = s * 1.55; k.lathe([(0.55, 0), (0.46, 0.35), (0.4, 0.6), (0.38, 2.4), (0.5, 2.7), (0.42, 3.0), (0.56, 3.3)], (x, F - 0.5, 0.4), 9, ANCW); [k.ring(0.47, z, 0.16, (x, F - 0.5), n=9, paint=BRGOLD) for z in (1.1, 2.6)]; k.box((0.26, 0.26, 0.36), (x, F - 1.02, 2.0), paint=LANTY); k.box((0.34, 0.34, 0.08), (x, F - 1.02, 2.36), paint=IRON)
        k.tube(spline([(s * 3.0, F - 0.3, 0.3), (s * 2.9, F - 0.4, 2.2), (s * 3.3, F - 0.5, 3.8), (s * 3.2, F - 0.6, 4.8), (s * 2.7, F - 0.7, 4.7)], 3), [0.42, 0.4, 0.38, 0.36, 0.35, 0.34, 0.33, 0.32, 0.3, 0.28, 0.24, 0.2, 0.1], ANCW, n=7); k.fin([(s * 2.75, F - 0.7, 4.75), (s * 2.2, F - 0.75, 4.35)], [0.5, 0.15], [0.35, 0.1], ANCW); k.fin([(s * 3.2, F - 0.55, 4.9), (s * 3.75, F - 0.5, 5.5)], [0.45, 0.04], [0.16, 0.03], ANCD); k.box((1.2, 1.3, 0.9), (s * 3.0, F - 0.6, 0), paint=ANCD, taper=0.88); k.box((1.2, 1.2, 0.16), (s * 3.0, F - 0.6, 0.88), paint=ANCW)
    [k.box((3.0 + 0.3 * i, 0.4, 0.15 * (4 - i)), (0, F - 1.0 - 0.4 * i, 0), paint=ANCW if i % 2 else ANCD) for i in range(4)]; k.slabs(2.6, 12, (0, -3.0)); return k

def fangpit():
    """The Pit of the Fang at Brunnhildar: a ring of eight timber stands sloping in on a trodden floor, chained stub posts round the outside,
    two braziers of cold blue fire, weapons and bones about the edge."""
    k = Town('lm_pl_fangpit', 997, ARATH); Y = 0.6; R = 4.3
    sheet(k, [(math.cos(i / 24 * math.tau) * 3.9, Y + math.sin(i / 24 * math.tau) * 3.4) for i in range(24)], 0.16, FANGFL)
    for i in range(8):
        a = i / 8 * 360 + 22.5; t = math.radians(a)
        if i == 5: continue
        m = k.mark(); k.box((3.3, 1.5, 0.45), (0, 0.1, 0), paint=FANGD); [k.box((0.36, 1.75, 0.13), (-1.48 + 0.37 * j, 0.05 + 0.05 * (j % 2), 0.45), rot=(-5, 0, 0), paint=FANGW if j % 3 else FANGD) for j in range(9)]; [k.box((0.5, 1.4, 0.12), (s * 1.62, -0.75, 0.2), rot=(-22, 0, 0), paint=FANGD) for s in (-1, 1)]
        k.group(m, rot=(0, 0, a - 90)); k.group(m, loc=(math.cos(t) * R, Y + math.sin(t) * R * 0.87, 0)); m = k.mark(); H = 1.5 if math.sin(t) > -0.2 else 0.9; [k.tube([(s * 1.4, 0.85, 0), (s * 1.4, 0.95, H)], 0.15, FANGD, n=6) for s in (-1, 1)]; [k.box((3.0, 0.12, 0.2), (0, 0.92, H - d), rot=(0, 2, 0), paint=FANGW) for d in ((0.35, 0.75) if H > 1 else (0.3,))]; k.group(m, rot=(0, 0, a - 90)); k.group(m, loc=(math.cos(t) * R, Y + math.sin(t) * R * 0.87, 0))
    ps = [(math.cos(t) * 5.9, Y + math.sin(t) * 5.1) for t in (math.radians(-60 + 300 * i / 13) for i in range(14))]; [(k.cyl(0.2, 0.17, 0.75, (x, y, 0), n=7, paint=FANGD), k.ball(0.2, (x, y, 0.8), paint=IRON, sub=1)) for x, y in ps]; [k.tube([(p[0], p[1], 0.6), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0.3), (q[0], q[1], 0.6)], 0.045, IRON, n=4) for p, q in zip(ps, ps[1:])]
    for x, y in ((-3.4, Y - 2.5), (3.5, Y - 1.3)): k.lathe([(0.42, 0), (0.24, 0.25), (0.22, 0.8), (0.5, 1.1), (0.46, 1.25)], (x, y, 0), 8, IRON); [k.lathe([(0.0, 0), (0.55 * r, 0.02), (r, 0.24 * h), (0.55 * r, 0.6 * h), (0.0, h)], (x + d, y + e, 1.2), 7, COLDF) for d, e, r, h in ((0, 0, 0.24, 0.85), (0.24, 0.06, 0.13, 0.5), (-0.22, -0.08, 0.13, 0.45))]
    k.skull(1.4, Y - 1.8, 0.25, 0.32, 40); [k.tube([(x, y, 0.25), (x + dx, y + dy, 0.28)], 0.06, TUSK, n=5) for x, y, dx, dy in ((-1.2, Y - 1.4, 0.7, 0.3), (1.8, Y + 1.4, 0.4, -0.5))]; k.tube([(-2.4, Y + 1.8, 0.1), (-2.6, Y + 2.4, 2.1)], 0.06, BEARW, n=5); k.fin([(-2.6, Y + 2.4, 2.0), (-2.65, Y + 2.5, 2.6)], [0.3, 0.02], [0.08, 0.02], STEELB); return k

ALL = {'forlorn': forlorn, 'arathor': arathor, 'swampmanor': swampmanor, 'fordragon': fordragon, 'westguardinn': westguardinn, 'transitus': transitus, 'reliquary': reliquary, 'mamcrater': mamcrater, 'waygate': waygate, 'halfshell': halfshell, 'balargarde': balargarde, 'battlescar': battlescar, 'voldrune': voldrune, 'slagwatch': slagwatch, 'netherwingmine': netherwingmine, 'shaftzeon': shaftzeon, 'ancestors': ancestors, 'fangpit': fangpit}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
