# Darnassus' own buildings (docs/capitals.md), each from its WoW picture: the Temple of the Moon, the bear-shaped bank tree on its
# island, the Cenarion Enclave's hollow trees, the Warrior's Terrace with its leaning capitals, the terraces' pagoda houses, the
# auction house, the domed rotundas over the lake and the priestess in her column of water.
#
#   python scripts/blender/capital_darnassus.py <out dir> [name ...]
from capitalkit import *
ST = Stone('#8c86a0', '#7e7894', '#9890ac', '#a49cb4', '#686480', '#4a465c'); DOME = P('#4a74ac', '#6a90c4', 0.75, 0.2, var='#3e669c'); SCROLL = P('#8ca4c8', '#a4b8d8', 0.9, 0.1); TEALR = Roof('#1e6478', '#185466', '#7c8890'); VIOL = Roof('#46427e', '#3a366c', '#5e3c2c'); GREENR = Roof('#1f5e4a', '#194c3e', '#5e3c2c')
RW = P('#6a3e2c', '#80503a', 0.72, 0.3, var='#5a3426'); RWD = P('#4c2c20', '#603a2c', 0.7, 0.3); PINKW = Paint('#f0a8f8', dark=1.0, glow=('#c070d8', 0.32)); AMBER = Paint('#ffc060', dark=1.0, glow=('#e89838', 0.32)); MOONB = lit('#a8f0f8', '#60c8e0', 0.35); IVY = Paint('#3c5a38', top='#64844c', dark=0.65, blotch=0.4); TRUNK = Paint('#6a4c38', top='#86644c', dark=0.5, blotch=0.4, var='#583e30'); CUT = P('#c08c54', '#d4a468', 0.9, 0.25)
LEAFR = Paint('#541426', top='#7c2838', dark=0.55, blotch=0.4, var='#641c3c', smooth=True); LEAFV = Paint('#5c2c5e', top='#8c4c88', dark=0.55, blotch=0.4, var='#74385c', smooth=True); WATER = Paint('#7cdcf0', dark=1.0, glow=('#40a8c8', 0.28))

def ivy(k, spots):
    for x, y, z0, z1 in spots:
        n = max(2, int((z1 - z0) / 0.45))
        for i in range(n): k.ball(k.r.uniform(0.14, 0.28), (x + 0.16 * math.sin(i * 1.7), y, z0 + (z1 - z0) * i / n), scale=(1.2, 0.5, 0.9), paint=IVY, sub=1, jitter=0.06)
def moonwin(k, x, y, z, w=0.5, h=1.1, paint=None): k.hole(y - 0.1, w + 0.24, h + 0.18, x, z - 0.06, 0.3, ST.foot, 0.2); k.hole(y - 0.16, w, h, x, z, 0.28, paint or PINKW, 0.2)
def rotunda(k, x, y, r, h, dh, wins=8, z=0, doors=()):
    """A white tower of the temple under its sky-blue dome, pale scrollwork on it, tall violet windows round."""
    k.cyl(r * 1.1, r * 1.06, 0.6, (x, y, z), n=20, paint=ST.foot); k.drum(r, r * 0.96, z + 0.5, z + h, max(3, round(h / 0.9)), n=12, at=(x, y), proud=0.05); k.ring(r * 1.05, z + h - 0.1, 0.36, (x, y), n=22); k.ring(r * 1.12, z + h + 0.2, 0.2, (x, y), n=22)
    k.dome(r * 1.02, (x, y, z + h + 0.36), dh, DOME, 20, 5); k.ball(0.22, (x, y, z + h + 0.4 + dh), paint=SCROLL, sub=1)
    for i in range(8):
        a = i / 8 * math.tau; k.tube([(x + math.cos(a + t) * r * 1.05 * math.cos(q), y + math.sin(a + t) * r * 1.05 * math.cos(q), z + h + 0.4 + dh * 1.03 * math.sin(q)) for t, q in ((0, 0.06), (0.22, 0.42), (0.05, 0.75), (-0.2, 0.92))], [0.11, 0.1, 0.08, 0.05], SCROLL, n=4)
    for i in range(wins):
        a = 360 / wins * i; m = k.mark()
        if a not in doors: moonwin(k, 0, -r * 0.98, z + h * 0.34, 0.46 * min(1.2, r / 2.4), h * 0.42)
        k.at(m, x, y, 0, a)
def tilted(k, x, y, h, r, lean, turn=0):
    """A great column whose square capital has slipped and leans."""
    k.box((r * 3.2, r * 3.2, 0.4), (x, y, 0), paint=ST.foot); k.cyl(r * 1.35, r * 1.2, 0.4, (x, y, 0.4), n=12, paint=ST.trim); k.drum(r, r * 0.86, 0.7, h, 5, n=8, at=(x, y), proud=0.03); k.ring(r * 1.05, h - 0.12, 0.3, (x, y), n=14)
    m = k.mark(); k.box((r * 2.4, r * 2.4, 0.55), paint=ST.trim, taper=1.12); k.box((r * 2.72, r * 2.72, 0.3), (0, 0, 0.5), paint=P('#4a78a8', '#6a94c0')); k.box((r * 3.1, r * 3.1, 0.6), (0, 0, 0.78), paint=ST.tones[2]); k.group(m, rot=(0, lean, turn)); k.group(m, loc=(x, y, h + 0.1)); ivy(k, [(x - r * 0.5, y - r, 0.6, h * 0.8)])
def pagoda(k, tiers, tiles, x=0, y=0, turn=0, door=True):
    """The night elves' timber house: storeys stepping in, each under a flared skirt of tiles with its beam ends swept up."""
    m = k.mark(); k.box((tiers[0][0] + 0.7, tiers[0][1] + 0.7, 0.35), paint=RWD); z = 0.3
    for i, (w, d, h) in enumerate(tiers):
        k.box((w, d, h), (0, 0, z), paint=RW, taper=0.95)
        for sx in (-1, 1):
            for sy in (-1, 1): k.box((0.3, 0.3, h), (sx * w * 0.485, sy * d * 0.485, z), paint=RWD)
        for q in (0.0, 0.62): k.box((w + 0.1, d + 0.1, 0.14), (0, 0, z + h * q), paint=RWD)
        n = max(2, int(w / 1.5))
        for j in range(n):
            X = (j + 0.5) / n * w - w / 2
            if i or abs(X) > 0.9 or not door: k.box((0.62, 0.12, h * 0.36), (X, -d / 2 - 0.02, z + h * 0.24), paint=AMBER); k.box((0.07, 0.18, h * 0.36), (X, -d / 2 - 0.02, z + h * 0.24), paint=RWD)
        for s in (-1, 1): k.box((0.12, 0.6, h * 0.34), (s * w * 0.49, 0, z + h * 0.24), paint=AMBER)
        last = i == len(tiers) - 1; rise = 1.7 if last else 0.75; q = k.mark(); k.hip(w, d, 0, rise, tiles, rows=5 if last else 3, over=0.8, curve=0.28, tip=0.06 if last else 0.68); k.group(q, loc=(0, 0, z + h))
        for sx in (-1, 1):
            for sy in (-1, 1): X, Y = sx * (w / 2 + 0.8), sy * (d / 2 + 0.8); k.tube([(X * 0.7, Y * 0.7, z + h + rise * 0.22), (X, Y, z + h + 0.12), (X + sx * 0.3, Y + sy * 0.3, z + h + 0.5)], [0.13, 0.13, 0.05], RWD, n=5)
        z += h + (rise * 0.45 if not last else rise)
    k.tube([(0, 0, z - 0.3), (0, 0, z + 0.6)], [0.14, 0.03], RWD, n=5)
    if door: d = tiers[0][1]; k.hole(-d / 2 - 0.12, 1.15, 1.95, 0, 0.3, 0.3, VOID); k.arch(-d / 2 - 0.24, -d / 2, 1.15, 1.95, 0.2, RWD, 0, 0.3, 0.3); [k.box((1.7, 0.4, 0.16 * (2 - j)), (0, -d / 2 - 0.55 - j * 0.36, 0), paint=RW) for j in range(2)]
    k.at(m, x, y, 0, turn)
def curl(k, x, y, h=2.2, s=1):
    """The moon lamp: a white horn curled over a bulb of blue light."""
    k.tube(spline([(x, y, 0), (x - 0.18 * s, y, h * 0.5), (x + 0.05 * s, y, h * 0.92), (x + 0.45 * s, y, h * 0.96), (x + 0.6 * s, y, h * 0.72)], 3), [0.24, 0.22, 0.2, 0.18, 0.17, 0.16, 0.15, 0.13, 0.12, 0.1, 0.08, 0.06, 0.04], ST.trim, n=6); k.ball(0.26, (x + 0.36 * s, y - 0.05, h * 0.62), scale=(1, 1, 1.25), paint=MOONB, sub=2); k.cyl(0.38, 0.28, 0.2, (x, y, 0), n=8, paint=ST.foot)

def church(n):
    """The Temple of the Moon: a great dome between two lesser, a teal-roofed porch split down its middle over the way in."""
    k = Cap(n, 21, ST); rotunda(k, 0, 3.4, 4.0, 5.4, 2.2, 10); rotunda(k, -6.6, 0.4, 2.6, 4.0, 1.5, 8); rotunda(k, 6.6, 0.4, 2.6, 4.0, 1.5, 8)
    k.box((13, 5, 0.5), (0, 0.6, 0), paint=ST.foot); k.box((5.4, 4.6, 0.5), (0, -1.6, 0.0), paint=ST.trim); k.box((9.0, 3.2, 3.0), (0, 1.6, 0.4), paint=ST.tones[0]); k.box((9.3, 3.5, 0.3), (0, 1.6, 3.4), paint=ST.trim)
    for s in (-1, 1):
        for x in (1.35, 2.35): k.fluted(s * x, -3.2, 3.1, 0.36); 
        k.fluted(s * 2.35, -1.4, 3.1, 0.36); k.box((1.75, 4.2, 0.4), (s * 1.85, -1.9, 3.35), paint=P('#4a78a8', '#6a94c0'))
        k.prism([(s * 0.75, 3.7), (s * 3.0, 3.7), (s * 3.0, 4.0), (s * 0.75, 5.5)], -4.0, 0.2, ST.trim)
        L = math.hypot(2.4, 1.6); q = k.mark(); [k.box((L / 4 * 1.08, 4.5, 0.12), ((i + 0.5) * L / 4 - L / 2, 0, 0), rot=(0, 5, 0), paint=TEALR.rows[i % 2]) for i in range(4)]; k.group(q, rot=(0, 33.5, 0)); (k.group(q, rot=(0, 0, 180)) if s < 0 else None); k.group(q, loc=(s * 1.93, -1.9, 4.85))
        k.prism([(s * 1.2, 3.95), (s * 2.7, 3.95), (s * 1.2, 4.95)], -4.12, -3.95, P('#4a78a8', '#6a94c0'))
    k.hole(-0.2, 1.6, 2.9, 0, 0.4, 0.4, lit('#b0a0f0', '#7864d0', 0.25)); k.arch(-0.35, 0.05, 1.6, 2.9, 0.34, ST.trim, 0, 0.4, 0.4)
    for i in range(3): k.box((3.6, 0.42, 0.5 - i * 0.16), (0, -4.1 - i * 0.4, 0), paint=ST.tones[i % 3])
    k.box((1.5, 5.6, 0.05), (0, -1.9, 0.5), paint=P('#5a5ac0', '#7272d4', 0.95, 0.15)); ivy(k, [(-4.3, -0.05, 0.5, 2.6), (4.2, -0.05, 0.5, 2.2), (-6.4, -2.35, 0.4, 2.0), (7.4, -2.2, 0.4, 2.6), (-7.6, -2.0, 0.4, 1.4)]); [k.bush(x, y, 0.6) for x, y in ((-4.0, -2.0), (4.1, -2.1), (-9.1, -0.8), (9.1, -0.6))]
    return k
def banktree(n):
    """The Bough of the Eternals: a great tree grown in the shape of a sitting bear, the bank's little violet porch between its paws."""
    k = Cap(n, 22, ST); T = TRUNK
    k.lathe([(2.9, -0.1), (2.5, 0.7), (2.2, 1.9), (2.0, 3.2), (1.6, 4.4), (1.15, 5.6), (0.95, 7.0)], (0, 0.8, 0), 18, T, wob=lambda i, r, z: (r * (1 + 0.08 * math.sin(i * 2.4 + z)), z))
    # The bear: brow, muzzle and ears out of the trunk, shoulders, the two great forepaws.
    k.ball(1.55, (0, -0.5, 3.45), scale=(1.12, 0.95, 0.95), paint=T, sub=2, jitter=0.12); k.ball(0.8, (0, -1.75, 3.05), scale=(1.0, 0.95, 0.72), paint=T, sub=2); k.ball(0.27, (0, -2.45, 3.3), scale=(1.2, 0.7, 0.8), paint=RWD, sub=1); k.box((0.95, 0.22, 0.1), (0, -2.4, 2.78), paint=VOID); k.box((0.95, 0.5, 0.26), (0, -1.95, 2.48), paint=T)
    for s in (-1, 1):
        k.ball(0.17, (s * 0.6, -1.78, 3.72), paint=AMBER, sub=1); k.box((0.75, 0.4, 0.26), (s * 0.6, -1.72, 3.86), rot=(0, s * 20, 0), paint=T); k.tube([(s * 0.95, -0.4, 4.5), (s * 1.35, -0.45, 5.1)], [0.5, 0.2], T, n=7); k.ball(0.95, (s * 0.75, -1.35, 3.1), scale=(0.7, 0.6, 0.8), paint=T, sub=1)
        k.tube(spline([(s * 1.7, 0.2, 3.4), (s * 2.35, -0.9, 2.2), (s * 2.3, -2.1, 0.9), (s * 2.25, -3.0, 0.45)], 3), [1.15, 1.1, 1.0, 0.9, 0.85, 0.8, 0.8, 0.82, 0.85, 0.9], T, n=9); [k.tube([(s * 2.25 + (j - 1) * 0.5, -3.3, 0.5), (s * 2.25 + (j - 1) * 0.55, -3.95, 0.35), (s * 2.25 + (j - 1) * 0.55, -4.15, 0.02)], [0.3, 0.22, 0.05], RWD, n=5) for j in range(3)]
        k.tube(spline([(s * 2.0, 1.8, 1.2), (s * 3.2, 2.4, 0.5), (s * 4.4, 2.2, -0.1)], 3), [0.8, 0.7, 0.6, 0.5, 0.4, 0.25, 0.1], T, n=7)
    for a, z, L in ((-0.5, 5.6, 2.9), (3.6, 5.8, 2.9), (1.3, 6.2, 2.4), (2.4, 6.6, 2.2)): k.tube(spline([(math.cos(a) * 0.8, 0.8 + math.sin(a) * 0.6, z), (math.cos(a) * L * 0.6, 0.8 + math.sin(a) * L * 0.6, z + 0.7), (math.cos(a) * L, 0.8 + math.sin(a) * L, z + 1.9)], 3), [0.55, 0.5, 0.42, 0.36, 0.3, 0.22, 0.12], T, n=6)
    k.crown([(-2.6, 2.4, 7.8, 1.3), (2.6, 1.7, 7.8, 1.3), (-1.4, 1.2, 8.6, 1.2), (1.3, 0.9, 8.6, 1.15), (0.2, 3.0, 8.5, 1.4), (-0.2, 1.8, 9.5, 1.3), (-3.4, 1.0, 7.4, 0.9), (3.5, 2.6, 7.6, 0.9)], LEAFR)
    m = k.mark(); k.hip(2.5, 1.5, 0, 0.85, VIOL, rows=3, over=0.4, curve=0.25, tip=0.3); k.group(m, rot=(12, 0, 0)); k.group(m, loc=(0, -2.75, 1.55)); [k.cyl(0.13, 0.11, 1.6, (s * 1.05, -3.35, 0), n=6, paint=RW) for s in (-1, 1)]; k.hole(-2.2, 1.3, 1.6, paint=lit('#e8a040', '#c07820', 0.25), deep=0.8); k.box((1.5, 0.6, 0.85), (0, -2.75, 0), paint=RWD)
    for x, y, z in ((-2.3, -0.4, 5.9), (2.5, -0.2, 6.1)): k.tube([(x, y, z + 0.6), (x, y, z - 0.4)], 0.025, IRON, n=3); k.ball(0.22, (x, y, z - 0.6), scale=(1, 1, 1.3), paint=MOONB, sub=1)
    return k
def grove(n):
    """The Cenarion Enclave: two cut trunks of giant trees made into halls, skirts of blue tiles round them, lit slits for windows."""
    k = Cap(n, 23, ST)
    def bole(x, y, r, h, skirts, cut=True, wins=9):
        k.lathe([(r * 1.5, -0.1), (r * 1.15, 0.7), (r, 1.8), (r * 0.9, h), ], (x, y, 0), 18, TRUNK, wob=lambda i, a, z: (a * (1 + 0.07 * math.sin(i * 2.5)), z)); k.cyl(r * 0.82, r * 0.82, 0.08, (x, y, h - 0.03), n=16, paint=CUT); k.cyl(r * 0.3, r * 0.3, 0.1, (x, y, h - 0.02), n=10, paint=P('#94683c'))
        for z, o in skirts:
            k.lathe([(r * 0.9, z - 0.6), (r * 1.02, z - 0.6), (r * 1.02, z), (r * 0.9, z)], (x, y, 0), 18, RWD)
            for i in range(wins): a = (i + 0.5) / wins * 360; m = k.mark(); k.box((r * 0.42, 0.14, 0.34), (0, -r * 1.02, z - 0.46), paint=PINKW); k.at(m, x, y, 0, a)
            m = k.mark(); k.hip(r * 2, r * 2, z, o * 0.95, VIOL, rows=4, n=10, tip=0.42, over=o, curve=0.2); k.group(m, loc=(x, y, 0))
    bole(-1.5, 0.6, 2.3, 7.4, ((3.3, 1.5), (6.2, 0.9))); bole(3.3, 0.2, 2.0, 3.6, ((2.9, 1.3),))
    for x, y, a, r in ((-1.5, 0.6, 0, 2.3),): k.hole(y - r * 1.36, 1.3, 2.1, x, 0, 0.3, VOID, 0.9); k.arch(y - r * 1.42, y - r * 1.1, 1.3, 2.1, 0.25, RW, x, 0, 0.3)
    k.tube(spline([(0.4, -1.2, 3.8), (1.4, -2.0, 3.2), (3.0, -2.4, 2.2), (4.9, -2.3, 0.9), (5.8, -1.9, 0.05)], 3), 0.34, CUT, n=6, flat=(1.4, 0.35)); [k.tube([(-1.5 + math.cos(a) * 3.0, 0.6 + math.sin(a) * 3.0, 0.7), (-1.5 + math.cos(a) * 4.4, 0.6 + math.sin(a) * 4.4, 0.1), (-1.5 + math.cos(a) * 5.4, 0.6 + math.sin(a) * 5.4, -0.2)], [0.6, 0.35, 0.05], TRUNK, n=6) for a in (-2.4, -0.7, 2.7)]
    k.crown([(-2.0, 1.6, 8.0, 0.9)], IVY); curl(k, -3.7, -3.4, 2.0); [k.bush(x, y, 0.55) for x, y in ((0.9, -2.9), (-5.2, -1.0), (5.6, 1.0))]; return k
def den(n):
    """The rogues' hide-out under the roots: a hut of dark wood and violet tiles sunk against a fallen trunk."""
    k = Cap(n, 24, ST); pagoda(k, [(5.0, 3.4, 2.2)], VIOL, 0.3, 0.2); k.tube(spline([(-5.0, 1.8, 0.6), (-2.0, 2.4, 1.6), (2.0, 2.3, 1.7), (5.2, 1.6, 0.5)], 4), [0.7, 0.9, 1.1, 1.2, 1.3, 1.3, 1.3, 1.25, 1.2, 1.1, 1.0, 0.85, 0.7], TRUNK, n=9); k.ball(0.2, (1.4, -2.2, 1.9), scale=(1, 1, 1.3), paint=lit('#c070f0', '#8a3cd0', 0.35), sub=1); k.crates([(-2.6, -2.3, 0.75, 10)]); [k.bush(x, y, 0.6) for x, y in ((3.6, -1.2), (-3.7, -0.8))]; return k
def barracks(n):
    """The Warrior's Terrace: a white arcade under blue tiles between two domed turrets, two vast columns before it with their capitals askew."""
    k = Cap(n, 25, ST); k.box((8.6, 3.2, 0.45), (0, 1.2, 0), paint=ST.foot); k.box((7.6, 2.2, 3.3), (0, 1.7, 0.4), paint=ST.tones[0]); k.box((8.0, 2.9, 0.35), (0, 1.3, 3.6), paint=ST.trim)
    for x in (-2.3, 0, 2.3): k.arch(-0.35, 0.65, 1.55, 2.7, 0.38, ST.trim, x, 0.4); k.hole(0.55, 1.6, 2.7, x, 0.4, paint=V('#3a3458', '#4a4470'))
    m = k.mark(); k.swoop(1.5, 0, 1.3, -4.3, 4.3, Roof('#2c5a90', '#244c7c', '#8a92a8'), sag=0.45, rows=4, over=0.4, ends=ST.trim, r=0.14); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 1.3, 3.9)); rotunda(k, -4.6, 1.4, 1.35, 4.2, 0.95, 4); rotunda(k, 4.6, 1.4, 1.35, 4.2, 0.95, 4)
    tilted(k, -3.7, -3.0, 5.2, 0.72, -16, 14); tilted(k, 3.7, -3.0, 5.6, 0.72, 13, -10); k.box((1.8, 3.4, 0.06), (0, -1.7, 0.02), paint=ST.tones[2]); k.rack(-1.6, -1.1, 6); k.prism([(-0.45, 3.4), (0.45, 3.4), (0.45, 2.0), (0, 1.6), (-0.45, 2.0)], -0.5, -0.42, P('#8c1c28', '#ac3038')); ivy(k, [(-3.6, 0.6, 0.5, 2.9), (3.4, 0.6, 0.5, 2.4)]); return k
def tavern(n):
    k = Cap(n, 26, ST); pagoda(k, [(7.0, 4.4, 2.2), (5.2, 3.2, 1.7), (3.2, 2.1, 1.3)], VIOL); k.sign(1.4, -2.3, 2.0); k.table(-2.8, -3.6); curl(k, 3.6, -3.2, 1.9); k.keg(2.4, -2.9, 0.42); return k
def home_a(n):
    k = Cap(n, 27, ST); pagoda(k, [(5.0, 3.8, 2.1), (3.4, 2.6, 1.5)], VIOL); [k.bush(x, y, 0.55) for x, y in ((-3.3, -1.6), (3.3, -1.4))]; return k
def home_b(n):
    k = Cap(n, 28, ST); pagoda(k, [(5.6, 3.8, 2.2)], GREENR); m = k.mark(); k.swoop(0.9, 0, 0.8, -1.4, 1.0, GREENR, sag=0.1, rows=3, over=0.4, ends=RW, r=0.1); k.group(m, loc=(0, -2.2, 2.2)); [k.cyl(0.12, 0.1, 2.3, (s * 1.0, -3.4, 0), n=6, paint=RWD) for s in (-1, 1)]; k.bush(-3.4, -1.7, 0.6); return k
def blacksmith(n):
    """The Craftsmen's Terrace smithy: posts and a swept green roof over the hearth, its sign hung in a frame of living wood."""
    k = Cap(n, 29, ST); k.box((6.0, 4.4, 0.25), paint=RW)
    for x in (-2.6, 2.6):
        for y in (-1.8, 1.8): k.cyl(0.24, 0.19, 2.7, (x, y, 0.2), n=7, paint=RWD)
    m = k.mark(); k.swoop(2.2, 0, 1.6, -3.0, 3.0, GREENR, sag=0.7, rows=5, over=0.55, ends=RW, r=0.17); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 0, 2.8)); k.box((1.9, 1.2, 1.0), (-1.2, 1.0, 0.25), paint=ST.foot); k.flame(-1.2, 0.9, 1.2, 0.8); k.box((1.0, 0.9, 3.8), (-1.2, 1.4, 1.2), paint=ST.tones[1], taper=0.7); k.anvil(0.8, -0.9, 1.1, 10); k.box((1.6, 0.6, 0.9), (1.6, 1.4, 0.2), paint=RWD); k.rack(-2.0, -2.5, 12)
    k.tube(spline([(4.0, -1.6, 0), (3.8, -1.5, 1.6), (4.1, -1.6, 2.9), (5.2, -1.7, 3.2)], 3), [0.26, 0.24, 0.22, 0.2, 0.19, 0.17, 0.15, 0.12, 0.08, 0.04], TRUNK, n=6); k.box((1.2, 0.14, 1.0), (4.85, -1.75, 1.95), paint=RWD); k.box((0.85, 0.2, 0.66), (4.85, -1.75, 2.12), paint=CUT); k.star(4.85, -1.84, 2.45, 0.27, RWD, 6, 0.06); return k
def market(n):
    """The auction house: a hollow tree with a moon lamp in its peaked window, an open timber hall beside it, white crescents at its foot."""
    k = Cap(n, 30, ST); X = 2.4; k.lathe([(1.9, -0.1), (1.35, 0.9), (1.2, 2.4), (1.0, 3.6)], (X, 0.8, 0), 12, TRUNK, wob=lambda i, r, z: (r * (1 + 0.08 * math.sin(i * 2.7)), z)); m = k.mark(); k.hip(2.4, 2.4, 0, 0.8, VIOL, rows=3, n=8, tip=0.5, over=0.8, curve=0.2); k.group(m, loc=(X, 0.8, 3.0)); k.box((1.5, 1.5, 1.6), (X, 0.8, 3.7), paint=RW); m = k.mark(); k.hip(1.5, 1.5, 0, 1.7, VIOL, rows=4, over=0.6, curve=0.3, tip=0.05); k.group(m, loc=(X, 0.8, 5.2)); k.cyl(0.5, 0.5, 0.12, (X, 0.05, 4.55), rot=(90, 0, 0), n=12, paint=RWD); k.ball(0.36, (X, 0.0, 4.5), scale=(1, 0.5, 1.1), paint=lit('#e8d8ff', '#b098e8', 0.35), sub=2); k.hole(-0.75, 1.3, 2.0, X, 0.1, 0.3, VOID, 0.8)
    for s in (-1, 1): k.tube(spline([(X + s * 0.75, -1.5, 0.12), (X + s * 1.35, -2.1, 0.14), (X + s * 1.2, -3.0, 0.14), (X + s * 0.5, -3.4, 0.12)], 3), [0.05, 0.2, 0.32, 0.4, 0.42, 0.4, 0.32, 0.2, 0.12, 0.05], ST.trim, n=6, flat=(1.3, 0.4))
    k.box((4.4, 3.6, 0.3), (-2.0, 0.2, 0), paint=RW); [k.cyl(0.2, 0.16, 2.5, (x, y, 0.2), n=7, paint=RWD) for x in (-4.0, 0.0) for y in (-1.4, 1.7)]; m = k.mark(); k.swoop(1.8, 0, 1.4, -2.3, 2.3, VIOL, sag=0.6, rows=4, over=0.5, ends=RW, r=0.15); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(-2.0, 0.2, 2.6)); k.box((3.0, 0.7, 0.95), (-2.0, -0.7, 0.3), paint=RWD); k.goods(-2.0, -0.7, 1.25, 2.6, 0.4, 8); k.box((3.4, 0.3, 1.9), (-2.0, 1.7, 0.3), paint=RW); [k.ball(0.17, (x, -1.6, 2.2), scale=(1, 1, 1.3), paint=MOONB, sub=1) for x in (-4.0, 0.0)]; return k
def gazebo(n):
    k = Cap(n, 31, ST); k.cyl(1.9, 1.75, 0.35, n=16, paint=ST.foot); k.cyl(1.6, 1.6, 0.12, (0, 0, 0.35), n=16, paint=ST.trim); [k.cyl(0.24, 0.2, 2.6, (math.cos(a) * 1.3, math.sin(a) * 1.3, 0.4), n=8, paint=ST.trim) for a in (i * math.tau / 6 + math.pi / 6 for i in range(6))]
    k.ring(1.62, 3.0, 0.35, n=18); k.dome(1.6, (0, 0, 3.35), 1.1, DOME, 18, 5); k.ball(0.18, (0, 0, 4.5), paint=SCROLL, sub=1); [k.tube([(math.cos(a + t) * 1.64 * math.cos(q), math.sin(a + t) * 1.64 * math.cos(q), 3.4 + 1.13 * math.sin(q)) for t, q in ((0, 0.08), (0.3, 0.5), (0.05, 0.85))], [0.08, 0.07, 0.04], SCROLL, n=4) for a in (i * math.tau / 6 for i in range(6))]; k.cyl(0.5, 0.4, 0.5, (0, 0, 0.45), n=10, paint=ST.trim); k.ball(0.34, (0, 0, 1.15), paint=MOONB, sub=2); return k
def statue(n):
    """The priestess with her bowl held high, water falling in a sheet all round her into a shell of a basin."""
    k = Cap(n, 32, ST); G = V('#8a90a4', '#b0b6c6', 0.7); k.basin([(1.9, 0), (1.95, 0.45), (1.65, 0.5), (1.6, 0)], (0, 0, 0), 14, ST.trim); k.disc(1.65, (0, 0, 0.3), n=14, paint=WATER); k.cyl(0.75, 0.65, 0.7, n=10, paint=ST.foot)
    k.lathe([(0.52, 0), (0.42, 0.4), (0.26, 0.95), (0.34, 1.35), (0.26, 1.6), (0.1, 1.7)], (0, 0, 0.7), 10, G); k.ball(0.2, (0, 0, 2.56), scale=(0.9, 0.95, 1.1), paint=G, sub=1); [k.tube([(s * 0.28, 0, 2.2), (s * 0.52, -0.05, 2.6), (s * 0.36, 0, 3.15)], [0.1, 0.09, 0.07], G, n=5) for s in (-1, 1)]; k.lathe([(0.2, 3.1), (0.75, 3.35), (0.85, 3.5), (0.6, 3.5)], (0, 0, 0), 12, G); k.cyl(0.62, 0.62, 0.06, (0, 0, 3.46), n=12, paint=WATER)
    for i in range(9): a = i / 9 * math.tau + 0.17; k.tube([(math.cos(a) * 0.84, math.sin(a) * 0.84, 3.45), (math.cos(a) * 0.95, math.sin(a) * 0.95, 2.4), (math.cos(a) * 1.02, math.sin(a) * 1.02, 0.35)], [0.05, 0.06, 0.09], WATER, n=4)
    return k
def lamp(n): k = Cap(n, 33, ST); curl(k, 0, 0, 2.3); k.bush(-0.4, 0.3, 0.32); return k
main({f.__name__: f for f in (church, banktree, grove, den, barracks, tavern, home_a, home_b, blacksmith, market, gazebo, statue, lamp)}, 'da')
