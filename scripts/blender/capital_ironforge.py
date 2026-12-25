# Ironforge's own buildings (docs/capitals.md), each from its WoW picture: the Great Forge under its falls of molten metal, the Great
# Anvil, the High Seat, the Hall of Arms, the Hall of Explorers, the Hall of Mysteries' arch and pool, Tinker Town and the Deeprun Tram,
# the statue with hammer and axe, and the Commons' inn, auction house, smithy and homes.
#
#   python scripts/blender/capital_ironforge.py <out dir> [name ...]
from capitalkit import *
ST = Stone('#84684e', '#745a44', '#92745a', '#a8866a', '#54443a', '#362a22'); BL = Stone('#66749a', '#5a688c', '#7280a8', '#8494b8', '#424e6c', '#2a3248'); GR = Stone('#7a7672', '#6c6864', '#888480', '#9a948c', '#4e4a48', '#302c2a')
KNOT, CAPS, RED = P('#b8862c', '#dcaa48', 0.72, 0.2, var='#a07424'), P('#2c3648', '#3e4c64', 0.75, 0.2), P('#8c2018', '#aa3024', 0.8, 0.2); OR = P('#c07a28', '#e09a40', 0.72, 0.25, var='#a86820')
MELT = Paint('#ffb42c', top='#ffd860', dark=1.0, glow=('#f08018', 0.4)); MELT2 = Paint('#ff7a14', dark=1.0, glow=('#d85008', 0.4)); WATER = Paint('#58b8e8', dark=1.0, glow=('#2878b0', 0.25)); BLUEL = lit('#7cc0ff', '#4088e0', 0.35)

def band(k, w, x, y, z, h=0.45):
    """The gold plaited band that runs round everything the dwarves build."""
    k.box((w, 0.3, h), (x, y, z), paint=KNOT); n = max(3, round(w / 0.5)); p = w / n
    for i in range(n):
        for s in (-1, 1): k.box((p * 0.95, 0.1, h * 0.26), (x - w / 2 + p * (i + 0.5), y - 0.17 - 0.03 * (s > 0), z + h * 0.36), rot=(0, s * 26, 0), paint=GOLD if s > 0 else k.st.foot)
def pier(k, x, y, w, d, h, st, gems=3, up=0.55):
    """A battered pier, bands round its foot and head, great bosses up its face, a steel cap."""
    k.box((w * 1.25, d * 1.2, h * 0.24), (x, y, 0), paint=st.tones[1], taper=0.9); band(k, w * 1.16, x, y - d * 0.52, h * 0.22); k.box((w * 1.12, d * 1.1, 0.4), (x, y, h * 0.22), paint=KNOT)
    k.box((w, d, h * 0.68), (x, y, h * 0.26), paint=st.tones[0], taper=0.9); band(k, w * 1.08, x, y - d * 0.46, h * 0.9); k.box((w * 1.08, d * 0.98, 0.42), (x, y, h * 0.9), paint=KNOT); k.box((w * 1.2, d * 1.12, up), (x, y, h * 0.9 + 0.42), paint=CAPS, taper=0.86)
    for i in range(gems): z = h * (0.36 + 0.48 * (i + 0.5) / gems); k.ball(0.26 * min(1, w), (x, y - d * 0.49 + 0.02 * i, z), scale=(1, 0.5, 1), paint=dw.STEEL_L, sub=1); k.cyl(0.36 * min(1, w), 0.36 * min(1, w), 0.12, (x, y - d * 0.46, z), rot=(90, 0, 0), n=8, paint=st.foot)
    for q in (-1, 1): k.rivets([(x + q * w * 0.4, y - d * 0.5 + 0.02 * j, h * (0.34 + 0.13 * j)) for j in range(4)], 0.07)
def squat(k, w, d, h, st, door=1.5, doorh=2.3, cap=True):
    """The dwarves' house: a battered block of great stones, banded, capped in blue steel, its door framed in gold."""
    k.st = st; k.house(w, d, 0, h, max(3, round(h / 0.8)), nw=max(3, round(w / 1.3)), nd=max(3, round(d / 1.3)), corners=False)
    for x in (-w / 2, w / 2):
        for y in (-d / 2, d / 2): k.box((0.95, 0.95, h + 0.1), (x, y, 0), paint=st.trim, taper=0.86); k.box((1.15, 1.15, 0.5), (x, y, 0), paint=st.foot)
    band(k, w + 0.3, 0, -d / 2 - 0.05, h - 0.55, 0.5)
    if cap: k.box((w + 0.8, d + 0.8, 0.35), (0, 0, h), paint=st.trim); k.box((w + 0.5, d + 0.5, 0.7), (0, 0, h + 0.35), paint=CAPS, taper=0.82); k.box((w * 0.62, d * 0.62, 0.45), (0, 0, h + 1.05), paint=CAPS, taper=0.85)
    F = -d / 2; k.box((door + 1.0, 0.5, doorh + 0.65), (0, F, 0), paint=KNOT); k.prism([(-door / 2, 0), (door / 2, 0), (door / 2, doorh * 0.76), (door * 0.28, doorh), (-door * 0.28, doorh), (-door / 2, doorh * 0.76)], F - 0.3, F + 0.3, VOID); k.box((door + 1.4, 0.7, 0.24), (0, F - 0.05, doorh + 0.65), paint=st.trim); k.box((door + 0.9, 0.9, 0.14), (0, F - 0.55, 0), paint=st.trim)
def slits(k, xs, y, z, w=0.42, h=0.9, paint=None):
    for x in xs: k.box((w + 0.26, 0.2, h + 0.26), (x, y, z - 0.13), paint=CAPS); k.box((w, 0.28, h), (x, y, z), paint=paint or dw.LIT); k.box((0.07, 0.34, h), (x, y, z), paint=CAPS)
def bowl(k, x, y, z=0, s=1.0): k.lathe([(0.5 * s, 0), (0.42 * s, 0.35 * s), (0.62 * s, 0.6 * s), (0.72 * s, 0.95 * s), (0.6 * s, 0.95 * s), (0.5 * s, 0.75 * s)], (x, y, z), 10, IRON); k.ring(0.72 * s, z + 0.82 * s, 0.12 * s, (x, y), n=12, paint=KNOT); k.flame(x, y, z + 0.8 * s, s)

def forge(n):
    k = Cap(n, 1, ST); s = GR.tones
    # The round pit wall with its lake of metal, in two pans either side of the great furnace.
    k.drum(6.3, 6.0, 0, 0.9, 1, n=22, proud=0.12); k.ring(6.25, 0.9, 0.22, n=30, paint=IRON); k.lathe([(6.0, 0.86), (0.1, 0.92)], (0, 0, 0), 26, COAL)
    for x, y, r in ((-3.9, -1.6, 1.75), (3.9, -1.6, 1.75), (0, -4.0, 1.5)): k.lathe([(r + 0.28, 0.85), (r + 0.34, 1.25), (r + 0.05, 1.25), (r, 1.0)], (x, y, 0), 14, IRON); k.disc(r + 0.05, (x, y, 1.14), n=14, paint=MELT)
    k.cyl(3.0, 2.35, 3.6, (0, 0.8, 0.9), n=16, paint=V('#5c4a42', '#6e5a4e', var='#4c3c36')); [k.ring(3.0 - 0.18 * i + 0.1, 1.3 + i * 0.95, 0.24, (0, 0.8), n=18, paint=IRON) for i in range(4)]; k.ring(2.55, 4.4, 0.4, (0, 0.8), n=18, paint=KNOT, r2=2.4)
    k.cyl(1.0, 0.8, 1.6, (0, 0.8, 4.7), n=12, paint=IRON); k.cyl(0.75, 1.2, 0.8, (0, 0.8, 6.2), n=12, paint=V('#6e4a3a', '#8a5c46')); k.disc(1.0, (0, 0.8, 6.95), n=12, paint=MELT2)
    k.hole(-2.0, 1.7, 1.9, 0, 1.0, paint=MELT2, deep=0.5); k.arch(-2.3, -1.6, 1.7, 1.9, 0.34, IRON, 0, 1.0); [k.tube([(x, -2.2, 1.0), (x, -2.2, 2.7)], 0.05, IRON, n=4) for x in (-0.45, 0, 0.45)]
    # The three falls out of the dark overhead, and the ladles that tip them.
    for x, y, r in ((-3.9, -1.6, 0.42), (3.9, -1.6, 0.46), (0, -4.0, 0.0)):
        if not r: continue
        k.tube([(x, y, 1.1), (x + 0.04, y, 3.4), (x - 0.03, y, 5.6), (x, y + 0.1, 7.6)], [r * 1.5, r * 0.86, r * 0.72, r * 0.95], MELT, n=8); k.tube([(x, y - r * 0.55, 1.1), (x + 0.06, y - r * 0.5, 7.4)], [r * 0.5, r * 0.34], FIREC, n=5)
        m = k.mark(); k.lathe([(0.3, -0.9), (0.85, -0.55), (1.0, 0.1), (1.0, 0.5), (0.82, 0.5), (0.75, 0.0)], (0, 0, 0), 12, V('#6a3a28', '#8a4e36')); k.ring(1.04, 0.2, 0.22, n=14, paint=IRON); k.disc(0.86, (0, 0, 0.36), n=12, paint=MELT); k.group(m, rot=(0, -30 if x < 0 else 30, 0)); k.group(m, loc=(x + (0.75 if x < 0 else -0.75), y + 0.3, 7.9))
        for q in (-0.5, 0.5): k.tube([(x + (0.75 if x < 0 else -0.75) + q, y + 0.3, 8.3), (x + (0.75 if x < 0 else -0.75) + q * 0.4, y + 0.4, 9.6)], 0.09, IRON, n=5)
    for a in range(0, 360, 45):
        c, q = math.cos(math.radians(a + 22)), math.sin(math.radians(a + 22)); m = k.mark(); k.box((0.9, 0.9, 1.5), paint=ST.trim, taper=0.88); k.box((1.05, 1.05, 0.3), (0, 0, 1.4), paint=KNOT); k.at(m, c * 6.35, q * 6.35, 0, a + 22)
    k.tube([(-2.2, 1.8, 2.0), (-4.2, 2.8, 3.2), (-4.6, 3.6, 0.9)], 0.42, V('#7a4a34', '#94604a'), n=9); k.tube([(2.2, 1.8, 2.4), (4.0, 3.0, 3.4), (4.4, 3.8, 0.9)], 0.42, V('#7a4a34', '#94604a'), n=9)
    return k
def anvil(n):
    """Three broad steps up to a slab of hot iron, the city's mark burning on it."""
    k = Cap(n, 2, ST); R1 = V('#8a3c22', '#a85030', 0.75, 0.25)
    for i in range(3): k.box((3.9 - i * 0.7, 2.9 - i * 0.55, 0.3), (0, 0, i * 0.3), paint=R1, bevel=0.05)
    k.box((1.7, 1.1, 0.5), (0, 0, 0.9), paint=V('#4a2418', '#5e3020')); k.box((3.4, 1.7, 0.62), (0, 0, 1.4), paint=R1, taper=1.1, bevel=0.06); k.box((3.0, 1.35, 0.1), (0, 0, 1.98), paint=BLACK)
    k.box((1.9, 0.18, 0.06), (0, 0.06, 2.07), paint=MELT); k.ring(0.42, 2.06, 0.07, n=12, paint=MELT); k.box((0.3, 0.8, 0.06), (0.62, 0, 2.07), rot=(0, 0, 24), paint=MELT); k.box((0.3, 0.8, 0.06), (-0.62, 0, 2.07), rot=(0, 0, -24), paint=MELT)
    k.box((0.42, 0.5, 0.9), (2.25, -0.3, 0), paint=R1); k.box((0.5, 1.1, 0.42), (2.2, -0.3, 0.95), paint=dw.STEEL); k.tube([(2.2, -0.2, 1.2), (2.3, 0.9, 1.4)], 0.07, TIMBER, n=5)
    return k
def throne(n):
    """The High Seat: three stone thrones on a banded dais up a broad ramp, red shields and gold knotwork behind."""
    k = Cap(n, 3, ST); k.house(9.0, 2.2, 0, 1.3, 2, at=(0, 1.0), nw=8, nd=2, corners=False); band(k, 9.2, 0, -0.15, 0.95, 0.42); k.box((9.3, 2.5, 0.16), (0, 1.0, 1.3), paint=ST.trim)
    k.mesh([(-1.5, -0.1, 1.4), (1.5, -0.1, 1.4), (1.7, -3.2, 0.02), (-1.7, -3.2, 0.02), (-1.5, -0.1, 0), (1.5, -0.1, 0)], [[0, 1, 2, 3], [0, 3, 4], [1, 5, 2], [0, 4, 5, 1]], RED)
    for s in (-1, 1): k.mesh([(s * 1.5, 0, 1.75), (s * 2.0, 0, 1.75), (s * 2.3, -3.4, 0.4), (s * 1.75, -3.4, 0.4), (s * 1.5, 0, 0), (s * 2.0, 0, 0), (s * 2.3, -3.4, 0), (s * 1.75, -3.4, 0)], [[0, 1, 2, 3], [0, 3, 7, 4], [1, 5, 6, 2], [3, 2, 6, 7]], CAPS); bowl(k, s * 3.4, -1.3, 0, 0.8)
    k.box((9.6, 0.9, 5.4), (0, 2.5, 0), paint=ST.tones[1]); k.box((9.9, 1.2, 0.5), (0, 2.5, 5.3), paint=KNOT)
    for x, h in ((-2.7, 2.2), (0, 2.8), (2.7, 2.2)):
        k.box((1.3, 1.1, 0.75), (x, 1.2, 1.4), paint=ST.trim); k.prism([(x - 0.7, 1.4), (x + 0.7, 1.4), (x + 0.6, 1.4 + h), (x, 1.9 + h), (x - 0.6, 1.4 + h)], 1.5, 1.95, ST.tones[2]); k.prism([(x - 0.42, 2.1), (x + 0.42, 2.1), (x + 0.36, 1.3 + h), (x - 0.36, 1.3 + h)], 1.44, 1.6, RED); [k.box((0.28, 1.0, 0.5), (x + s * 0.62, 1.15, 2.1), paint=ST.foot) for s in (-1, 1)]; k.box((0.9, 0.85, 0.12), (x, 1.12, 2.13), paint=RED)
    for s in (-1, 1): k.cyl(0.6, 0.6, 0.2, (s * 1.35, 2.05, 4.2), rot=(90, 0, 0), n=14, paint=RED); k.cyl(0.32, 0.32, 0.3, (s * 1.35, 2.05, 4.2), rot=(90, 0, 0), n=10, paint=GOLD); [k.box((1.1, 0.14, 0.2), (s * (3.0 + 0.55 * j), 2.0, 4.0 + 0.5 * (j % 2)), rot=(0, s * (38 if j % 2 else -38), 0), paint=GOLD) for j in range(3)]
    return k
def statue(n):
    """The dwarf king who holds up a great hammer and a great axe (Modimus Anvilmar)."""
    k = Cap(n, 4, GR); B = V('#5e6c86', '#8494ac', 0.62, 0.25, var='#505e78'); BD = V('#4a566e', '#64728a', 0.65); G = KNOT
    k.box((2.5, 2.2, 0.45), paint=GR.foot); k.box((2.1, 1.8, 0.6), (0, 0, 0.45), paint=GR.tones[0]); band(k, 2.1, 0, -0.92, 0.6, 0.34); Z = 1.05
    for s in (-1, 1):
        k.box((0.72, 1.0, 0.5), (s * 0.52, -0.15, Z), paint=BD); k.cyl(0.42, 0.36, 0.8, (s * 0.5, 0, Z + 0.35), n=8, paint=B); k.ball(0.4, (s * 0.52, -0.1, Z + 0.85), paint=G, sub=1)
        k.ball(0.62, (s * 1.0, 0, Z + 2.5), scale=(1, 0.9, 0.85), paint=B, sub=2); k.tube([(s * 1.05, 0, Z + 2.55), (s * 1.55, -0.1, Z + 2.9), (s * 1.45, -0.15, Z + 3.7)], [0.4, 0.36, 0.3], B, n=8); k.cyl(0.36, 0.42, 0.5, (s * 1.45, -0.15, Z + 3.25), n=9, paint=G); k.ball(0.3, (s * 1.42, -0.16, Z + 3.95), paint=B, sub=1)
    k.lathe([(0.95, Z + 0.95), (1.05, Z + 1.3), (0.88, Z + 1.55), (1.12, Z + 2.2), (1.0, Z + 2.75), (0.45, Z + 2.95)], (0, 0.05, 0), 12, B); k.ring(1.02, Z + 1.35, 0.3, (0, 0.05), n=14, paint=G); k.box((0.62, 0.3, 1.1), (0, -0.88, Z + 0.45), paint=BD, taper=1.3)
    k.ball(0.52, (0, -0.1, Z + 3.2), scale=(0.9, 0.95, 1), paint=B, sub=2); k.lathe([(0.55, 0), (0.5, 0.35), (0.12, 0.62)], (0, -0.08, Z + 3.28), 10, G); k.prism([(-0.55, Z + 3.1), (0.55, Z + 3.1), (0.42, Z + 2.2), (0, Z + 1.55), (-0.42, Z + 2.2)], -0.95, -0.4, V('#8a94a6', '#a8b2c0')); k.ball(0.13, (0, -0.62, Z + 3.22), paint=B, sub=1)
    k.tube([(-1.42, -0.16, Z + 3.4), (-1.35, -0.16, Z + 5.0)], 0.1, BD, n=6); k.box((1.35, 0.85, 0.85), (-1.33, -0.16, Z + 4.55), rot=(0, -10, 0), paint=B, bevel=0.08); [k.box((0.18, 0.95, 0.95), (-1.33 + q * 0.5, -0.16, Z + 4.5), rot=(0, -10, 0), paint=G) for q in (-1, 1)]
    k.tube([(1.42, -0.16, Z + 3.4), (1.35, -0.16, Z + 5.2)], 0.1, BD, n=6)
    for s in (-1, 1): k.prism([(1.38 + s * 0.12, Z + 4.55), (1.38 + s * 0.7, Z + 4.1), (1.38 + s * 0.98, Z + 4.75), (1.38 + s * 0.7, Z + 5.4), (1.38 + s * 0.12, Z + 5.0)], -0.24, -0.08, G)
    return k
def barracks(n):
    """The Hall of Arms: tall battered piers ringed in gold plait, great bosses up their faces, a door deep between them up red steps."""
    k = Cap(n, 5, ST); k.house(8.6, 4.4, 0, 5.2, 6, at=(0, 0.6), nw=6, nd=3, corners=False); k.box((8.9, 4.7, 0.4), (0, 0.6, 5.1), paint=KNOT); k.box((9.1, 4.9, 0.9), (0, 0.6, 5.5), paint=CAPS, taper=0.84); k.box((5.6, 2.8, 0.6), (0, 0.6, 6.3), paint=CAPS, taper=0.85)
    for x in (-3.5, 3.5): pier(k, x, -1.6, 1.9, 1.7, 6.0, ST, 4)
    for x in (-1.75, 1.75): pier(k, x, -1.0, 0.95, 1.2, 5.0, ST, 0, 0.3)
    k.box((2.8, 0.7, 0.5), (0, -1.5, 3.5), paint=KNOT); k.box((2.0, 0.6, 3.4), (0, -1.45, 0), paint=KNOT); k.prism([(-0.7, 0.5), (0.7, 0.5), (0.7, 2.4), (0.4, 2.9), (-0.4, 2.9), (-0.7, 2.4)], -1.95, -1.3, VOID)
    for i in range(4): k.box((2.3, 0.4, 0.5 - i * 0.12), (0, -2.0 - i * 0.36, 0), paint=RED)
    slits(k, (-0.5, 0.5), -1.72, 4.0, 0.36, 0.5); bowl(k, -1.9, -3.2, 0, 0.75); bowl(k, 1.9, -3.2, 0, 0.75); k.rack(-5.0, -1.9, -14)
    return k
def hold(n):
    """The Hall of Explorers: a great drum in tiers, tall arches round its foot, two rings of lit windows under dark steel."""
    k = Cap(n, 6, ST); y = 1.2; k.cyl(4.1, 4.1, 0.4, (0, y, 0), n=20, paint=ST.trim); k.cyl(3.5, 3.4, 2.9, (0, y, 0.3), n=20, paint=VOID)
    for i in range(12): m = k.mark(); k.box((0.85, 0.7, 2.9), (0, -3.6, 0.35), paint=CAPS, taper=0.9); k.box((0.4, 0.2, 2.4), (0, -3.98, 0.6), paint=KNOT); k.at(m, 0, y, 0, i * 30 + 15)
    k.lathe([(3.7, 3.1), (4.2, 3.25), (4.2, 3.65), (3.9, 3.8)], (0, y, 0), 20, KNOT); k.lathe([(3.9, 3.75), (4.05, 5.0), (3.7, 5.2)], (0, y, 0), 20, ST.tones[1]); k.lathe([(3.7, 5.1), (4.0, 5.2), (3.95, 5.5), (3.2, 5.65)], (0, y, 0), 20, KNOT); k.lathe([(3.15, 5.6), (3.2, 6.5), (2.9, 6.7)], (0, y, 0), 20, CAPS); k.lathe([(3.1, 6.6), (3.3, 6.75), (2.4, 7.3), (0.5, 7.7)], (0, y, 0), 20, V('#2e3646', '#48566e'))
    for i in range(10):
        m = k.mark(); k.box((1.35, 0.3, 0.85), (0, -4.0, 4.0), paint=CAPS); k.box((1.05, 0.36, 0.58), (0, -4.0, 4.14), paint=dw.LIT); k.box((1.0, 0.24, 0.62), (0, -3.18, 5.75), paint=KNOT); k.box((0.75, 0.3, 0.42), (0, -3.18, 5.85), paint=dw.LIT); k.at(m, 0, y, 0, i * 36)
    k.box((2.6, 1.6, 0.32), (0, -3.3, 0), paint=ST.trim); k.box((2.0, 0.9, 3.0), (0, -2.55, 0.3), paint=KNOT); k.hole(-3.05, 1.35, 2.4, 0, 0.3); k.box((2.3, 1.1, 0.35), (0, -2.55, 3.2), paint=CAPS)
    # (A globe of the world and crates of finds.)
    k.cyl(0.4, 0.25, 0.5, (3.3, -3.6, 0), n=8, paint=TIMBER_D); k.ball(0.62, (3.3, -3.6, 1.0), paint=V('#3a6a8c', '#5a90ac', var='#6a8a4c', blotch=0.5), sub=2); k.crates([(-3.4, -3.6, 0.8, 10), (-4.2, -2.9, 0.65, 30)])
    return k
def sanctum(n):
    """The Hall of Mysteries: a tall arch of blue stone edged in gold between fluted piers, its smaller door beneath, lit violet."""
    k = Cap(n, 7, BL); k.house(8.4, 3.8, 0, 4.6, 5, at=(0, 1.2), nw=6, nd=3, corners=False); k.box((8.8, 4.2, 0.5), (0, 1.2, 4.6), paint=V('#34406a', '#4e5c8c'), taper=0.9)
    k.arch(-1.5, 0.2, 3.6, 5.6, 0.95, BL.trim); k.arch(-1.72, -1.3, 3.5, 5.55, 0.32, KNOT); k.arch(-1.7, -1.3, 5.0, 6.35, 0.22, KNOT); k.hole(-0.6, 3.6, 5.6, paint=V('#3a3a6c', '#4c4a88', 0.9))
    k.box((3.7, 0.7, 0.55), (0, -1.0, 2.9), paint=BL.trim); band(k, 3.7, 0, -1.3, 2.96, 0.36); k.hole(-1.05, 1.5, 2.3, paint=lit('#8a50e0', '#6830c8', 0.3)); k.arch(-1.35, -0.9, 1.5, 2.3, 0.3, KNOT); [k.cyl(0.26, 0.22, 2.7, (s * 1.35, -1.3, 0), n=8, paint=BL.trim) for s in (-1, 1)]; [k.cyl(0.3, 0.4, 0.75, (s * 1.3, -0.9, 3.45), n=8, paint=BL.trim) for s in (-1, 1)]; k.star(0, -0.6, 4.4, 0.5, GOLD)
    for s in (-1, 1):
        k.box((1.3, 1.5, 6.0), (s * 3.4, -0.9, 0), paint=BL.tones[0], taper=0.88); k.box((1.5, 1.7, 0.7), (s * 3.4, -0.9, 0), paint=BL.foot); k.box((1.4, 1.55, 0.5), (s * 3.4, -0.9, 5.7), paint=KNOT); k.box((1.5, 1.65, 0.4), (s * 3.4, -0.9, 6.2), paint=BL.trim); k.box((0.5, 0.2, 3.8), (s * 3.4, -1.68, 1.2), rot=(-2, 0, 0), paint=KNOT); k.box((0.3, 0.3, 3.4), (s * 3.4, -1.68, 1.4), rot=(-2, 0, 0), paint=BLUEL)
    k.box((4.6, 1.5, 0.22), (0, -2.0, 0), paint=BL.trim)
    return k
def pool(n):
    """The Mystic Ward's pool: water in an eight-sided basin of blue stone edged with gold, slabs of runes leaned at its rim."""
    k = Cap(n, 8, BL); k.basin([(3.6, 0), (3.6, 0.3), (3.2, 0.32), (3.2, 0.62), (2.55, 0.66), (2.5, 0)], (0, 0, 0), 8, BL.trim, turn=0.5); k.basin([(3.28, 0.56), (3.3, 0.68), (3.0, 0.7), (2.95, 0.5)], (0, 0, 0), 8, KNOT, turn=0.5); k.lathe([(2.6, 0.5), (0.05, 0.52)], (0, 0, 0), 8, WATER, turn=0.5)
    for x, t in ((-2.0, -16), (2.0, 14)): m = k.mark(); k.box((1.3, 0.32, 1.7), paint=BL.tones[2], taper=0.92); k.box((0.85, 0.4, 1.0), (0, 0, 0.35), paint=BL.foot); k.box((0.4, 0.46, 0.4), (0, 0, 0.65), rot=(0, 45, 0), paint=BLUEL); k.group(m, rot=(-14, 0, t)); k.group(m, loc=(x, -2.5, 0.1))
    return k
def den(n):
    """The Forlorn Cavern's: a stone front sunk in the rock, half its lamps out, one red lantern by its door."""
    k = Cap(n, 9, dw.ASH); dk = Stone('#5a4e48', '#4e433e', '#665a52', '#746660', '#3a322e', '#221c1a'); squat(k, 6.0, 3.6, 3.6, dk, 1.4, 2.2)
    for x, y, r, h in ((-3.6, 1.2, 1.5, 4.6), (3.7, 1.0, 1.6, 5.2), (0.4, 2.2, 2.0, 6.0), (-2.2, 2.0, 1.4, 5.4)): k.crag(x, y, r, h, Paint('#443a36', top='#5c5048', dark=0.55, blotch=0.4))
    k.awning(0, -1.85, 2.6, 2.75, 3.1, 1.1, [V('#3e2a4a', '#523a60'), V('#2c2030', '#3c2e42')], 4); k.tube([(1.5, -1.9, 2.7), (1.5, -2.5, 2.8), (1.5, -2.5, 2.4)], 0.05, IRON, n=4); k.ball(0.24, (1.5, -2.5, 2.15), scale=(1, 1, 1.3), paint=lit('#f04028', '#c02810', 0.35), sub=1); k.crates([(-2.4, -2.6, 0.8, 12), (-3.1, -2.2, 0.6, 40)]); k.keg(2.6, -2.5, 0.42)
    return k
def tavern(n):
    """The Stonefire: a banded block of an inn, a great chimney with its fire showing, warm windows, a tankard over the door."""
    k = Cap(n, 10, ST); squat(k, 8.2, 4.6, 3.8, ST, 1.6, 2.4); slits(k, (-3.1, -2.2, 2.2, 3.1), -2.38, 1.5, 0.55, 1.0); slits(k, (-0.5, 0.5), -2.45, 3.02, 0.3, 0.26)
    k.box((1.7, 1.6, 6.2), (-2.6, 0.8, 0), paint=ST.tones[1], taper=0.8); k.box((1.7, 1.6, 0.4), (-2.6, 0.8, 6.1), paint=KNOT); k.flame(-2.6, 0.8, 6.4, 0.9); k.sign(1.7, -2.4, 2.9); [k.keg(x, y, 0.5) for x, y in ((3.6, -3.1), (4.3, -2.6))]; k.table(-2.9, -3.7); bowl(k, 1.9, -3.3, 0, 0.6)
    return k
def market(n):
    """The auction house: a colonnade of square piers under a banded beam, red hangings with the city's anvil, counters lit within."""
    k = Cap(n, 11, ST); k.box((8.6, 4.6, 0.3), (0, 0, 0), paint=ST.trim); k.house(8.2, 1.2, 0.2, 4.2, 5, at=(0, 1.7), nw=6, nd=1, corners=False)
    for x in (-3.8, -1.35, 1.35, 3.8): k.box((0.95, 0.95, 0.6), (x, -1.7, 0.2), paint=ST.foot); k.box((0.75, 0.75, 3.0), (x, -1.7, 0.7), paint=ST.trim); k.box((0.3, 0.86, 2.4), (x, -1.7, 1.0), paint=KNOT)
    k.box((8.8, 4.8, 0.5), (0, 0, 3.7), paint=ST.trim); band(k, 8.8, 0, -2.4, 3.72, 0.5); k.box((8.9, 4.9, 0.6), (0, 0, 4.2), paint=CAPS, taper=0.86); k.box((4.4, 2.4, 0.5), (0, 0, 4.8), paint=CAPS, taper=0.8)
    for x in (-2.55, 2.55): k.box((1.9, 0.7, 1.05), (x, -1.35, 0.3), paint=TIMBER); k.box((2.1, 0.9, 0.12), (x, -1.35, 1.35), paint=ST.trim); k.goods(x, -1.35, 1.45, 1.6, 0.4, 6)
    k.prism([(-0.75, 3.7), (0.75, 3.7), (0.75, 1.6), (0, 1.1), (-0.75, 1.6)], 0.95, 1.05, RED); k.box((0.7, 0.14, 0.2), (0, 0.9, 2.7), paint=GOLD); k.box((0.3, 0.14, 0.5), (0, 0.9, 2.3), paint=GOLD); k.lathe([(0.1, 0.2), (0.3, 0), (0.3, -0.4), (0.12, -0.55)], (0, -1.2, 3.4), 8, dw.LIT); k.crates([(4.7, -1.5, 0.8, 10)]); k.box((1.4, 0.5, 0.9), (0, 0.3, 0.3), paint=TIMBER_D); k.box((0.6, 0.4, 0.3), (0, 0.3, 1.2), paint=GOLD)
    return k
def blacksmith(n):
    """The smithy by the Great Forge: a hearth under a riveted steel hood, a trough, anvils, racks of finished blades."""
    k = Cap(n, 12, ST); k.house(5.6, 1.4, 0, 3.6, 4, at=(0, 1.5), nw=5, nd=1, corners=False); band(k, 5.8, 0, 0.75, 3.1); k.box((6.0, 1.8, 0.5), (0, 1.5, 3.6), paint=CAPS, taper=0.86)
    k.box((2.4, 1.4, 1.0), (-1.2, 0.3, 0), paint=ST.tones[0]); k.box((1.9, 1.0, 0.14), (-1.2, 0.2, 0.95), paint=MELT2); k.flame(-1.2, 0.25, 1.05, 0.9); k.box((2.7, 1.7, 1.1), (-1.2, 0.3, 2.5), paint=dw.STEEL, taper=0.5); k.box((0.95, 0.75, 2.8), (-1.2, 0.5, 3.4), paint=IRON); [k.box((0.2, 0.2, 2.6), (-1.2 + s * 1.2, -0.4, 0), paint=IRON) for s in (-1, 1)]
    k.rivets([(-1.2 + x, -0.52 + 0.02, 2.62) for x in (-1, -0.5, 0, 0.5, 1)], 0.08, GOLD); k.anvil(0.9, -1.2, 1.25, 10); k.box((1.5, 0.75, 0.6), (2.0, 0.1, 0), paint=TIMBER_D); k.box((1.3, 0.55, 0.06), (2.0, 0.1, 0.56), paint=WATER); k.rack(-2.9, -1.3, 24); k.sign(2.6, 0.75, 2.6, dw.STEEL_L)
    return k
def home_a(n):
    k = Cap(n, 13, ST); squat(k, 5.6, 4.0, 3.1, ST, 1.3, 2.1); slits(k, (-1.9, 1.9), -2.08, 1.3, 0.55, 0.9); k.box((0.95, 0.95, 5.0), (1.6, 1.0, 0), paint=ST.tones[1], taper=0.85); k.box((1.1, 1.1, 0.3), (1.6, 1.0, 4.9), paint=KNOT); k.keg(2.4, -2.7, 0.42); return k
def home_b(n):
    k = Cap(n, 14, GR); squat(k, 6.4, 4.2, 3.4, GR, 1.4, 2.2, cap=False); k.box((7.0, 4.8, 0.4), (0, 0, 3.4), paint=GR.trim); m = k.mark(); k.pitched(2.3, 3.7, 1.5, -3.3, 3.3, Roof('#3e4c62', '#344056', '#8a6a34'), rows=4, ends=GR.tones[1]); k.group(m, rot=(0, 0, 90)); slits(k, (-2.2, 2.2), -2.18, 1.4, 0.6, 0.95); k.crates([(2.8, -2.8, 0.7, 20)]); return k
def tram(n):
    """The Deeprun Tram's mouth: a riveted yellow arch in eight straights, a ribbed steel tunnel running back into the dark, its rail."""
    k = Cap(n, 15, GR); w, h = 3.4, 4.4; prof = lambda s, H: [(-s, 0), (-s, H * 0.62), (-s * 0.62, H * 0.92), (-s * 0.24, H), (s * 0.24, H), (s * 0.62, H * 0.92), (s, H * 0.62), (s, 0)]
    k.box((8.4, 3.0, 5.2), (0, 1.9, 0), paint=V('#8a6a50', '#a07c5e')); k.box((8.8, 3.4, 0.5), (0, 1.9, 5.2), paint=CAPS, taper=0.88)
    for y0, y1, a, b, p in ((-0.6, 0.6, 1.0, 1.52, OR), (-0.85, -0.5, 1.16, 1.36, P('#e0a040', '#f0bc60', 0.8, 0.15))):
        q0, q1 = prof(w / 2 * a, h * (1 + (a - 1) * 0.5)), prof(w / 2 * b, h * (1 + (b - 1) * 0.5))
        for i in range(7): k.prism([q0[i], q1[i], q1[i + 1], q0[i + 1]], y0, y1, p)
    q = prof(w / 2 * 1.26, h * 1.13); k.rivets([(q[i][0] + (q[i + 1][0] - q[i][0]) * t, -0.88, q[i][1] + (q[i + 1][1] - q[i][1]) * t) for i in range(7) for t in (0.15, 0.5, 0.85)], 0.11, dw.STEEL_L)
    k.prism(prof(w / 2, h), 0.4, 0.9, VOID)
    for i in range(3): a, b = prof(w / 2 * (0.98 - 0.1 * i), h * (0.98 - 0.07 * i)), prof(w / 2 * (0.84 - 0.1 * i), h * (0.88 - 0.07 * i)); [k.prism([a[j], a[j + 1], b[j + 1], b[j]], -0.3 + i * 0.22, 0.1 + i * 0.22, dw.STEEL if i % 2 else CAPS) for j in range(7)]
    for s in (-1, 1): k.box((0.14, 3.4, 0.14), (s * 0.7, -1.6, 0.06), paint=dw.STEEL_L); bowl(k, s * 2.9, -1.4, 0, 0.75); k.cyl(0.55, 0.55, 3.4, (s * 3.6, -0.1, 0), n=10, paint=OR); [k.ring(0.62, z, 0.2, (s * 3.6, -0.1), n=12, paint=CAPS) for z in (0.4, 1.8, 3.2)]
    for i in range(5): k.box((2.0, 0.3, 0.08), (0, -3.0 + i * 0.6, 0.02), paint=TIMBER_D)
    k.box((0.4, 0.4, 1.3), (2.0, -2.4, 0), paint=OR); k.cyl(0.3, 0.3, 0.12, (2.0, -2.56, 1.3), rot=(90, 0, 0), n=12, paint=PARCH)
    return k
def tinker(n):
    """Tinker Town's workshop: an orange riveted frame over a round vent, pipes, gears turning, a gauge, a little flying machine on a stand."""
    k = Cap(n, 16, GR); PU = V('#5a5678', '#726e94'); k.box((8.0, 3.0, 4.6), (0, 1.4, 0), paint=PU); k.box((8.4, 3.4, 0.45), (0, 1.4, 4.6), paint=OR); k.box((7.8, 2.8, 0.12), (0, 1.4, 5.05), paint=PU); 
    for x in (-4.0, -1.9, 1.9, 4.0): k.box((0.42, 0.5, 4.8), (x, -0.15, 0), paint=OR); k.rivets([(x, -0.42, z) for z in (0.5, 1.5, 2.5, 3.5, 4.4)], 0.08)
    k.arch(-0.6, 0.1, 3.2, 3.6, 0.45, OR); k.hole(-0.25, 3.2, 3.6, paint=V('#1c1a28', '#28263a')); 
    for i in range(7): a = math.pi * (i + 0.5) / 7; k.box((0.2, 0.3, 0.75), (math.cos(a) * 2.3, -0.4, 2.0 + math.sin(a) * 2.3), rot=(0, 90 - math.degrees(a), 0), paint=OR)
    k.cyl(1.0, 1.0, 0.3, (0, -0.3, 1.9), rot=(90, 0, 0), n=16, paint=dw.STEEL); [k.prism([(math.cos(a) * 0.15, 1.9 + math.sin(a) * 0.15), (math.cos(a - .28) * 0.95, 1.9 + math.sin(a - .28) * 0.95), (math.cos(a + .28) * 0.95, 1.9 + math.sin(a + .28) * 0.95)], -0.75, -0.6, dw.STEEL_L) for a in (i * math.tau / 5 for i in range(5))]
    def gear(x, y, z, r, p):
        k.cyl(r, r, 0.22, (x, y, z), rot=(90, 0, 0), n=16, paint=p); k.cyl(r * 0.35, r * 0.35, 0.34, (x, y, z), rot=(90, 0, 0), n=8, paint=dw.STEEL)
        for i in range(8): a = i * math.tau / 8; m = k.mark(); k.box((r * 0.36, 0.22, r * 0.36), (0, 0, 0), paint=p); k.group(m, rot=(0, -math.degrees(a), 0)); k.group(m, loc=(x + math.cos(a) * r * 1.02, y - 0.11, z + math.sin(a) * r * 1.02 - r * 0.15))
    gear(-3.0, -0.3, 3.3, 0.72, dw.BRASS); gear(-2.95, -0.32, 1.75, 0.55, OR); gear(3.0, -0.3, 3.5, 0.55, dw.STEEL_L)
    k.tube([(2.2, -0.3, 1.2), (3.0, -0.8, 1.2), (3.6, -0.8, 1.8), (3.6, -0.5, 4.4), (3.0, 0.3, 5.2)], 0.3, V('#6a7a5c', '#849474'), n=9); k.cyl(0.42, 0.42, 0.2, (3.0, -0.35, 2.3), rot=(90, 0, 0), n=14, paint=PARCH); k.box((0.06, 0.1, 0.3), (3.0, -0.58, 2.3), rot=(0, 30, 0), paint=RED)
    k.cyl(0.5, 0.5, 1.6, (-1.6, 1.6, 5.0), n=10, paint=IRON); k.ring(0.6, 6.4, 0.25, (-1.6, 1.6), n=12, paint=OR); k.lathe([(1.1, 5.0), (0.9, 5.7), (0.1, 6.1)], (1.4, 1.4, 0), 12, V('#4a6a70', '#6a8c92'))
    m = k.mark(); k.cyl(0.08, 0.08, 0.8, n=5, paint=IRON); k.ball(0.55, (0, 0, 1.15), scale=(0.8, 1.5, 0.75), paint=dw.BRASS, sub=2); k.box((3.0, 0.5, 0.07), (0, -0.1, 1.45), paint=RED); k.box((0.08, 0.1, 1.2), (0, -0.88, 0.6), rot=(0, 30, 0), paint=TIMBER); k.box((0.9, 0.35, 0.06), (0, 0.8, 1.25), paint=RED); k.at(m, -5.2, -2.0, 0, 24)
    k.crates([(4.6, -1.6, 0.75, 14)])
    return k
def brazier(n): k = Cap(n, 17, ST); k.box((1.05, 1.05, 0.3), paint=ST.foot); bowl(k, 0, 0, 0.25, 1.0); return k
def banner(n):
    k = Cap(n, 18, ST); k.box((0.8, 0.8, 0.35), paint=ST.foot); k.cyl(0.12, 0.1, 4.0, (0, 0, 0.3), n=7, paint=KNOT); k.box((1.5, 0.12, 0.12), (0, 0, 3.9), paint=KNOT); k.prism([(-0.62, 3.9), (0.62, 3.9), (0.62, 1.9), (0, 1.4), (-0.62, 1.9)], -0.14, -0.08, RED); k.box((0.62, 0.08, 0.2), (0, -0.16, 3.0), paint=GOLD); k.box((0.26, 0.08, 0.42), (0, -0.16, 2.6), paint=GOLD); k.ball(0.18, (0, 0, 4.35), paint=GOLD, sub=1); return k

main({f.__name__: f for f in (forge, anvil, throne, statue, barracks, hold, sanctum, pool, den, tavern, market, blacksmith, home_a, home_b, tram, tinker, brazier, banner)}, 'if')
