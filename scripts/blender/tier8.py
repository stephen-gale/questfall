# Tier 8 (Nether Rift XC's), from the Titans' halls: Siegebreaker, Aegis, Terrorblade, Scourgestalker, Nightsong, Kirin Tor,
# Sanctification, Deathbringer and Worldbreaker (tiers.py builds them; tierkit.py and tierkin.py have the parts).
from tierkin import *
SETS = {}; tier = register(SETS)
def the_eye(p, w, at, s, bones, n=(1, 0, 0)):
    """The Kirin Tor's eye: lids of gold about a round pupil, three lashes over it."""
    at = V(*at); X = V(*n).normalized()
    for q in (-1, 1): spine_tube(p, w.gold, [at + X * (s * math.cos(t)) + V(0, -0.012, q * s * 0.55 * math.sin(t)) for t in np.linspace(0, math.pi, 9)], [s * 0.04, s * 0.09, s * 0.12, s * 0.13, s * 0.13, s * 0.13, s * 0.12, s * 0.09, s * 0.04], bones, sides=6)
    ball(p, w.gold, at + V(0, -0.012, 0), (s * 0.24, 0.022, s * 0.24), bones, rings=5, sides=9)
    for x in (-0.55, 0, 0.55): great_horn(p, w.gold, at + X * (x * s) + V(0, -0.012, s * (0.62 - abs(x) * 0.25)), (X.x * x * 0.7, 0, 1), s * (0.5 if x == 0 else 0.36), s * 0.1, bones, sides=5, n=3)


# ═════════ Siegebreaker: bronze and beaten gold, two horns bowed like a lyre, whole rams' horns coiled on the shoulders among iron cones ═════════
_s, _sg = 0xa8803c, 0xe0b858
@tier('knight8', glow=0xf0f8ff, plate=framed(edged(worn(_s, 1, 0.55, 1.25)), 0xe0c078, 0.06), rim=rolled(0xd8b464), horn=ringed(0xc8a050, 0x7a5a28, 13), rust=framed(worn(0xa84a1c, 2, 0.55, 1.25), 0xe0c078, 0.07), iron=worn(0x6e665a, 3, 0.55, 1.3), gold=worn(_sg, 4, 0.6, 1.2), under=worn(0x54402a, 5), glove=worn(0x5a4a38, 6, 0.6, 1.3), dark=DK, beard=pelt(0xc86a20, 7), blue=worn(0x4a90d0, 8, 0.55, 1.4), breast=framed(scrolls(worn(0xb08a44, 9, 0.55, 1.2), 0xf0d890, reps=1), 0xe0c078, 0.05), eye_g=bright(0xffffff), jade=worn(0x40c890, 10, 0.55, 1.4), boot=framed(worn(0x6a6458, 11, 0.55, 1.3), 0xb8a070, 0.05), cape=cape_cloth(woven(0x5a3018, 12, folds=3), 0xe0c078, mark_sun))
def siegebreaker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, top=2.15, keel=0.04, low=1.8); k.sides(p, w.plate, a=66, rim=w.rim)
        sheet(p, w.gold, HEAD, k.HD(0.45, 0.505, [(1.99, 0.86, 0.02), (1.87, 1.03, 0.05), (1.77, 1.05, 0.08)], -92, 92, keel=0.09, kw=46), ns=14, rim=w.rim, top_rim=True, rim_w=0.026)
        for q in (-1, 1):
            great_horn(p, w.horn, (0.2 * q, hy - 0.26, 2.04), (1 * q, 0, 0.55), 0.86, 0.095, HEAD, curl=(-1.9 * q, 0, 0.9), sides=9, n=11, power=0.5, bands=((0.06, w.gold, 1.25, 0.08),))
            sheet(p, w.plate, HEAD, k.HD(0.45, 0.505, [(1.66, 1.04, 0.02), (1.5, 1.06, 0.03), (1.34, 1.0, 0.0)], *sorted((q * 40, q * 92))), ns=5, rim=w.rim, top_rim=True, rim_w=0.022)
        plaque(p, w.gold, w.rim, [(-0.035, -0.2), (0.035, -0.2), (0.1, 0.04), (0.07, 0.24), (0, 0.32), (-0.07, 0.24), (-0.1, 0.04)], (0, hy - 0.58, 1.86), (1, 0, 0), (0, 0.18, 1), HEAD, thick=0.045, rim_w=0.018); ball(p, w.blue, (0, hy - 0.595, 1.98), (0.05, 0.03, 0.08), HEAD, rings=6, sides=10)
    with k.on('head', 'matte') as p: tuft_ring(p, w.beard, (0, hy, 1.33), UP, FRONT, 0.37, 0.43, 0.24, 15, HEAD, a0=-58, a1=58, flare=0.12)
    eyes(k, w.eye_g, z=1.69, r=0.032, y=0.5)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.34, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        coil(p, w.horn, Q + V(0.13, -0.2, 0.17), 0.27, 0.115, SHO, (0.95, 0.3, 0), (0, 0.1, 1), turns=1.45, out_=0.14, start=2.4, n=17, sides=9)
        for x, y, d, L in ((0.26, -0.02, (1, -0.15, 0.2), 0.3), (0.2, 0.14, (1, 0.4, 0.5), 0.28), (0.24, -0.16, (0.9, -0.8, -0.25), 0.24), (0.02, 0.2, (0.2, 0.7, 1), 0.28)): great_horn(p, w.iron, Q + V(x, y, 0.0), d, L, 0.085, SHO, sides=7, n=3, power=0.9, bands=((0.08, w.gold, 1.25, 0.1),))
        ball(p, w.iron, Q + V(0.08, -0.22, 0.14), (0.07, 0.05, 0.07), SHO, rings=5, sides=8)
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.boot, h=0.1, skirt=[w.plate, w.rust, w.plate], L=0.25)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.rust, w.rim, [(0.02 * q, -0.1), (0.13 * q, -0.02), (0.15 * q, 0.1), (0.03 * q, 0.04)][::q], G.at(2 * q, *G.row_at(1.0), 0.035), (1, 0.12 * q, 0), UP, CHEST, thick=0.03, rim_w=0.014)
        emblem(p, w.gold, G, 1.08, 0, 0.09, 0.09, CHEST, w.rim, out=0.035, pts=SHIELD); ball(p, w.blue, G.at(0, *G.row_at(1.08), 0.06), (0.036, 0.024, 0.046), CHEST, rings=5, sides=9)
    badge(k, w, B, w.jade, pts=CREST, r=(0.1, 0.075)); limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.gold, greave=w.boot, toe=w.boot, kk=1.25, r=0.158, flare=1.5, bflare=1.5); k.cape(w.cape)


# ═════════ Aegis: white cloth under tan-gold plates, a tall mitre and a mask, great discs at the shoulders and runes of fire afloat ═════════
_a, _ab = 0xb08850, 0xf0ece4
@tier('paladin8', glow=0xffc870, plate=framed(blocks(_a, 0x6a4a2a, 2, 3), 0xe0c080, 0.06), gold=framed(edged(worn(0xc09a5c, 2, 0.55, 1.2)), 0xf0d8a0, 0.07), rim=rolled(0xd8b678), white=framed(woven(_ab, 3, folds=3), 0xc8a060, 0.05), disc=framed(worn(0xc8dcec, 4, 0.7, 1.15), 0xffffff, 0.06), robe=woven(0xe4e0d8, 5, folds=5), hem=framed(scrolls(woven(0xc8a468, 6), 0xf8ecc8, reps=5), 0xe0c080, 0.12), front=framed(blocks(0xa87c46, 0x5a3e24, 2, 4), 0xe0c080, 0.08), under=woven(0x8a7a68, 7), glove=worn(0x7a5a38, 8, 0.6, 1.25), dark=DK, rune_g=lambda u, v: hexc(0xffa028)[None, None] * (0.75 + 0.5 * v), gem_g=bright(0xc0fff0), breast=framed(edge_line(woven(0xe8e4dc, 9, folds=2), 0xb08850, ((0.3, 0.06), (0.65, 0.06))), 0xc8a060, 0.06), blue=framed(woven(0x7a9ab8, 10, folds=2), 0xe0c080, 0.07), cape=cape_cloth(woven(0xd8d4cc, 11, folds=3), 0xb08850, mark_key))
def aegis(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # the mitre, straight up and flat-topped, a mask hung below it
        S_ = k.HD(0.44, 0.49, [(2.44, 0.42, 0.06), (2.26, 0.72, 0.06), (2.04, 0.94, 0.05), (1.84, 1.05, 0.04)], 0, 360, keel=0.05, kw=40); sheet(p, w.plate, HEAD, S_, ns=16, rim=w.rim, rim_w=0.04, top_rim=True, cap=2.47); k.sides(p, w.gold, a=74, rim=w.rim)
        M = k.HD(0.45, 0.51, [(1.66, 1.02, 0.06), (1.5, 1.05, 0.08), (1.34, 0.98, 0.07), (1.16, 0.84, 0.05)], -80, 80, keel=0.09, kw=30); sheet(p, w.gold, HEAD, M, ns=12, rim=w.rim, top_rim=True, rim_w=0.024)
        plaque(p, w.gold, w.rim, [(-0.07, -0.3), (0.07, -0.3), (0.1, 0.1), (0.06, 0.3), (-0.06, 0.3), (-0.1, 0.1)], (0, hy - 0.53, 2.06), (1, 0, 0), (0, 0.34, 1), HEAD, thick=0.05, rim_w=0.02)
        for q in (-1, 1): plaque(p, w.gold, w.rim, [(-0.06, 0.22), (0.07, 0.24), (0.08, -0.1), (0, -0.3), (-0.06, -0.12)], (0.43 * q, hy - 0.19, 1.74), (0.45 * -q, -0.89, 0), UP, HEAD, thick=0.045, rim_w=0.02)
        for z in (1.45, 1.36, 1.27): spine_tube(p, w.dark, [M.at(-12, *M.row_at(z + 0.02), 0.005), M.at(0, *M.row_at(z), 0.008), M.at(12, *M.row_at(z + 0.02), 0.005)], [0.005, 0.012, 0.005], HEAD, sides=4)
    k.inside(w.dark, a=78, rows=((1.9, 1.0), (1.7, 1.02), (1.5, 0.98))); eyes(k, w.gem_g, z=1.71, r=0.028, up=0.02)
    def rune(p, c, s, X=(1, 0, 0)):  # a hooked flame over a dot
        X = V(*X); spine_tube(p, w.rune_g, [c + X * (x * s) + V(0, 0, z * s) for x, z in ((0.3, 0.0), (0.42, 0.35), (0.1, 0.6), (-0.3, 0.3), (-0.25, -0.2), (0.1, -0.35))], [0.02 * s, 0.09 * s, 0.13 * s, 0.13 * s, 0.1 * s, 0.03 * s], (HEAD if X.y == 0 else SHO), sides=6); great_horn(p, w.rune_g, c + X * (0.05 * s) + V(0, 0, 0.55 * s), (0.15, 0, 1), 0.9 * s, 0.12 * s, (HEAD if X.y == 0 else SHO), curl=(-0.4, 0, 0), sides=6, n=5)
    with k.on('head', 'glow') as p: rune(p, V(0, hy - 0.05, 2.6), 0.13)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.white, m='metal'); k.cap(w.gold, w.rim, 0.31, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the disc, tipped to the front, in a cradle of gold
        n = V(0.55, -0.55, 0.65).normalized(); X = V(1, 0.4, 0) - n * V(1, 0.4, 0).dot(n); U = n.cross(X.normalized()); c = Q + V(0.12, -0.05, 0.2)
        plaque(p, w.gold, w.rim, [(x * 0.27, y * 0.27) for x, y in DISC], c, X, U, SHO, thick=0.06, rim_w=0.03); plaque(p, w.disc, w.disc, [(x * 0.2, y * 0.2) for x, y in DISC], c + n * 0.035, X, U, SHO, thick=0.05, rim_w=0.05, rim_h=0.02)
        blade(p, w.gold, w.rim, Q + V(-0.05, 0.14, 0.05), 92, 0.5, 0.12, SHO, thick=0.05, rim_w=0.026, hook=0.5); blade(p, w.gold, w.rim, Q + V(0.08, 0.16, 0.05), 32, 0.56, 0.12, SHO, thick=0.05, rim_w=0.026, hook=0.8)
    with k.on('shoulders', 'glow', True, True) as p: rune(p, Q + V(0.34, 0.0, 0.5), 0.15, (1, -0.1, 0))
    F, G, B = trunk(k, w, back=w.plate, collar=w.gold, belt=w.gold, h=0.1, pouch=w.blue)
    with k.on('chest', 'metal') as p:
        plaque(p, w.gold, w.rim, [(-0.05, 0.16), (0.05, 0.16), (0.1, 0.03), (0.07, -0.14), (0, -0.2), (-0.07, -0.14), (-0.1, 0.03)], G.at(0, *G.row_at(1.0), 0.03), (1, 0, 0), UP, SPINE, thick=0.035, rim_w=0.018)
        for q in (-1, 1): plaque(p, w.gold, w.rim, [(x * 0.06, y * 0.06) for x, y in HEX], G.at(28 * q, *G.row_at(1.08), 0.03), (1, 0.45 * q, 0), UP, CHEST, thick=0.03, rim_w=0.014)
    for q in (-1, 1): k.gem('chest', w.gem_g, G.at(28 * q, *G.row_at(1.08), 0.055), (0.03, 0.02, 0.03), CHEST)
    plq = [(-1.4, 0), (-0.8, 0.7), (0.8, 0.7), (1.4, 0), (0.8, -0.7), (-0.8, -0.7)]; badge(k, w, B, w.gold, w.gem_g, pts=plq, r=(0.11, 0.09))
    gown(k, w, w.robe, w.hem, front=w.front, fw=22, side=w.blue, sa=44, sw=11, brac=w.plate, back=w.gold, m='metal', hem_h=0.17, shoe=w.gold); k.gem('chest', w.gem_g, (0, -0.475, 0.22), (0.05, 0.024, 0.045), HIPS); k.cape(w.cape)


# ═════════ Terrorblade: a hairless violet mask with lamps for eyes in a tall collar, ribs drawn on dark hide, violet flame at the shoulders ═════════
_t, _tv = 0x4a3e78, 0x9a50ff
@tier('rogue8', glow=0xa060ff, hide_=framed(hide(_t, 1, 0.55, 1.35), 0x7a6ab0, 0.045), mask=worn(0x6a609c, 2, 0.6, 1.25), rim=rolled(0x7a6cae), slate=framed(edged(worn(0x55608c, 3, 0.55, 1.3)), 0x8a90c0, 0.07), collar=framed(woven(0x5a4690, 4, folds=2), 0x7a6ab0, 0.05), under=hide(0x2c2650, 5), glove=hide(0x3a3264, 6), dark=DK, breast=framed(chevrons(hide(0x42386e, 7), (0x7a70a8,), n=5, w=0.08, slope=-0.7), 0x7a6ab0, 0.05), flame_g=lambda u, v: hexc(0x7a30ff)[None, None] * (1.15 - 0.45 * v), eye_g=bright(0xd0a0ff), stripe=framed(chevrons(hide(0x4a3a90, 8), (0x8a60f0,), n=4, w=0.12, slope=0.5), 0x7a6ab0, 0.05), bone=bone(0xc8c0d8, 9), belt=framed(hide(0x3a3444, 10), 0x8a84a0, 0.12), cape=cape_cloth(woven(0x2a2450, 11, folds=3), 0x8a60e0, mark_flame))
def terrorblade(k, w):
    hx, hy = k.hc
    with k.on('head', 'matte') as p:  # a skin-tight mask over the whole head, goggles, a seam, stitched lips
        S_ = k.HD(0.43, 0.48, [(2.1, 0.32, 0.0), (2.03, 0.66, 0.01), (1.9, 0.92, 0.02), (1.72, 1.02, 0.03), (1.5, 1.03, 0.04), (1.32, 0.92, 0.03), (1.2, 0.8, 0.0)], 0, 360, keel=0.02); sheet(p, w.mask, HEAD, S_, ns=22, cap=2.13)
        spine_tube(p, w.mask, [V(0, hy - 0.5, 1.72), V(0, hy - 0.57, 1.58), V(0, hy - 0.55, 1.5)], [0.03, 0.05, 0.04], HEAD, sides=7)
        spine_tube(p, w.dark, [S_.at(a, *S_.row_at(1.4 + abs(a) * 0.001), 0.003) for a in (-24, 0, 24)], [0.008, 0.016, 0.008], HEAD, sides=5)
        for q in (-1, 1): ball(p, w.dark, S_.at(22 * q, *S_.row_at(1.7), -0.005), (0.115, 0.05, 0.085), HEAD, rings=6, sides=11); spine_tube(p, w.mask, [S_.at(5 * q, *S_.row_at(1.74), 0.02), S_.at(20 * q, *S_.row_at(1.8), 0.035), S_.at(40 * q, *S_.row_at(1.81), 0.01)], [0.03, 0.042, 0.02], HEAD, sides=6)
        C = k.HD(0.42, 0.44, [(1.52, 1.24), (1.36, 1.14), (1.2, 1.08), (1.04, 1.2)], 34, 326); sheet(p, w.collar, HEAD, C, ns=18, rim=w.rim, top_rim=True, rim_w=0.026)
        for q in (-1, 1): plaque(p, w.collar, w.rim, [(-0.08, -0.12), (0.08, -0.12), (0.09, 0.14), (0.0, 0.34), (-0.08, 0.16)], (0.35 * q, hy - 0.42, 1.28), (0.72 * -q, -0.69, 0), (0.2 * q, -0.15, 1), HEAD, thick=0.03, rim_w=0.02)
    for q in (-1, 1): k.gem('head', w.eye_g, S_.at(22 * q, *S_.row_at(1.695), 0.03), (0.07, 0.035, 0.038), HEAD, rings=6, sides=11)
    k.lames(3, 0.2, w.hide_, w.rim, sleeve=w.under); k.cap(w.slate, w.rim, 0.29, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # blocks of slate stepped up the shoulder, split where the fire gets out
        for x, y, z, tilt, sx, sz in ((0.0, -0.2, 0.12, 0.0, 0.15, 0.13), (0.18, -0.14, 0.02, 0.35, 0.13, 0.13), (0.02, 0.16, 0.14, 0.0, 0.17, 0.17), (0.23, 0.1, 0.05, 0.4, 0.14, 0.15)): plaque(p, w.slate, w.rim, [(-sx, -sz), (sx, -sz), (sx * 1.1, sz * 0.4), (sx * 0.6, sz), (-sx * 0.8, sz * 1.15), (-sx * 1.05, sz * 0.3)], Q + V(x, y, z), (1, 0.12, -tilt), (tilt, 0, 1), SHO, thick=0.13, rim_w=0.026)
        for a in (-50, 0, 40): t = math.radians(a); great_horn(p, w.slate, Q + V(0.26 * math.cos(t), 0.26 * math.sin(t), -0.04), (math.cos(t), math.sin(t), 0.35), 0.2, 0.05, SHO, sides=6, n=3)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, L, c in ((-0.02, 0.0, 0.5, 0.4), (0.09, -0.03, 0.44, -0.4), (0.18, 0.02, 0.5, 0.4), (0.27, 0.0, 0.36, -0.3)): great_horn(p, w.flame_g, Q + V(x, y, 0.12), (0.15 + x * 0.6, 0, 1), L, 0.07, SHO, curl=(c, 0, 0.1), sides=6, n=7)
    F, G, B = trunk(k, w, m='matte', back=w.hide_, waist=w.hide_, wrim=w.rim, belt=w.belt, h=0.1, skirt=[w.hide_, w.collar, w.hide_], L=0.22)
    with k.on('waist') as p: skull3(p, w.bone, w.dark, B.at(0, *B.row_at(0.68), 0.05), 0.85, HIPS, n=(0, -1, 0), eyes=w.dark)
    with k.on('chest') as p:
        chain(p, w.slate, (-0.17, -0.3, 1.2), (0.17, -0.3, 1.2), 0.07, 8, CHEST, r=0.022)
        for q in (-1, 1): [spine_tube(p, w.mask, [G.at(5 * q, *G.row_at(z - 0.05), 0.01), G.at(20 * q, *G.row_at(z), 0.02), G.at(38 * q, *G.row_at(z + 0.02), 0.012)], [0.008, 0.02, 0.006], SPINE, sides=5) for z in (1.1, 1.02, 0.94, 0.86)]
    C, N = limbs(k, w, m='matte', brac=w.stripe, thigh=w.hide_, knee=w.slate, greave=w.hide_, toe=w.hide_, r=0.142, flare=1.35, bflare=1.35)
    for q in (-1, 1): k.gem('hands', w.eye_g, (0.6, 0.04 * q, 1.107 + 0.15), (0.055, 0.014, 0.014), la(), True)
    k.cape(w.cape)


# ═════════ Scourgestalker: oxblood mail toothed with bone, a broad yoke of horn across the brow, crescents of tusk at the shoulders ═════════
_c, _cb = 0x7a2020, 0xc8b8a8
@tier('archer8', glow=0xff5038, plate=framed(worn(_c, 1, 0.5, 1.3), 0xa88878, 0.05), hood=framed(hide(0x5a1c1e, 2), 0x9a7a6e, 0.05), rim=rolled(0xa88c80), yoke=framed(worn(0xa8908a, 3, 0.55, 1.2), 0xdcccc0, 0.07), tusk=fade(bone(_cb, 4), 0xf4ece0, 0.6), mail=scales(0x54201f, 0x9a4a40, 9, 7), grey=framed(worn(0x8a90a0, 5, 0.55, 1.25), 0xc0c4d0, 0.06), under=hide(0x34181a, 6), glove=hide(0x4a1c1c, 7), dark=DK, gem_g=bright(0xff3020), eye_g=bright(0xff7050), breast=framed(worn(0x82241f, 8, 0.5, 1.3), 0xa88878, 0.05), boot=framed(worn(0x5a5c68, 9, 0.55, 1.25), 0xa02020, 0.06), cape=cape_cloth(woven(0x4a1618, 10, folds=3), 0xc0a898, mark_diamonds))
def scourgestalker(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.plate, w.rim, cheek=w.hood, dark=w.dark, brow=w.plate, open_=15, keel=0.1); eyes(k, w.eye_g, r=0.038)
    with k.on('head', 'metal') as p:  # the yoke: a flat broad horn either way, notched, turned up at the ends
        for q in (-1, 1): plaque(p, w.yoke, w.rim, [(0.0, -0.1), (0.24, -0.12), (0.46, -0.07), (0.62, 0.1), (0.74, 0.34), (0.56, 0.24), (0.5, 0.3), (0.38, 0.14), (0.2, 0.13), (0.0, 0.16)], (0.04 * q, hy - 0.47, 1.99), (1 * q, 0.35, 0), (0, 0.25, 1), HEAD, thick=0.06, rim_w=0.026)
        plaque(p, w.yoke, w.rim, [(0, -0.26), (0.09, -0.02), (0.11, 0.18), (0, 0.4), (-0.11, 0.18), (-0.09, -0.02)], (0, hy - 0.55, 1.93), (1, 0, 0), (0, 0.25, 1), HEAD, thick=0.06, rim_w=0.022)
        for q in (-1, 1): jags(p, w.tusk, F[0 if q < 0 else 1], 1.24, [(q * 22, 0.14), (q * 38, 0.17), (q * 54, 0.14)], 0.1, 0.07, HEAD, d=(-1, 0.25), t=0.035)
    k.gem('head', w.gem_g, (0, hy - 0.6, 1.97), (0.036, 0.024, 0.05), HEAD)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.mail, m='metal'); C = k.cap(w.plate, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'matte', True, True) as p:
        for x, y, d, L, r, c in ((0.24, -0.06, (1, -0.15, -0.35), 0.66, 0.095, (-0.35, 0, 2.0)), (0.2, 0.12, (1, 0.15, 0.1), 0.6, 0.085, (-0.5, 0, 1.6))): great_horn(p, w.tusk, Q + V(x, y, -0.02), d, L, r, SHO, curl=c, sides=8, n=9, power=0.6, bands=((0.06, w.grey, 1.25, 0.09),))
        for a, u, L in ((-70, 0.12, 0.2), (-30, 0.14, 0.24), (10, 0.16, 0.24), (50, 0.14, 0.22), (-50, 0.2, 0.2), (0, 0.22, 0.24)): t = math.radians(a); great_horn(p, w.tusk, Q + V(0.22 * math.cos(t), 0.24 * math.sin(t), u - 0.02), (math.cos(t) * 0.7, math.sin(t) * 0.7, 1), L, 0.045, SHO, sides=6, n=3)
    k.gem('shoulders', w.gem_g, Q + V(0.1, -0.32, 0.0), (0.075, 0.035, 0.075), SHO, True, True); 
    with k.on('shoulders', 'metal', True, True) as p: ring(p, w.grey, Q + V(0.1, -0.315, 0.0), 0.095, 0.026, SHO, X=(1, 0.2, 0), Y=(0, 0.2, 1))
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.grey, h=0.1, skirt=[w.plate, w.grey, w.plate], L=0.24)
    with k.on('chest', 'matte') as p:  # the maw across his breast
        spine_tube(p, w.dark, [G.at(a, *G.row_at(0.98 + abs(a) * 0.0022), 0.006) for a in (-34, -17, 0, 17, 34)], [0.012, 0.045, 0.055, 0.045, 0.012], CHEST, sides=6)
        for a in (-27, -16, -5, 5, 16, 27): great_horn(p, w.tusk, G.at(a, *G.row_at(1.05), 0.03), (0, -0.2, -1), 0.12 if abs(a) != 16 else 0.16, 0.024, CHEST, sides=6, n=3); great_horn(p, w.tusk, G.at(a * 0.85, *G.row_at(0.9), 0.03), (0, -0.2, 1), 0.1, 0.022, SPINE, sides=6, n=3)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.13), 0.03), (0.04, 0.022, 0.03), CHEST); badge(k, w, B, w.grey, w.gem_g, pts=CREST, r=(0.12, 0.085)); limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.grey, greave=w.boot, toe=w.boot, kk=1.35, r=0.15, flare=1.4, bflare=1.5); k.cape(w.cape)


# ═════════ Nightsong: amber silk and gold filigree, a crescent in a wreath of green, suns caught in roots on the shoulders ═════════
_n, _ng = 0x8a5a1c, 0xe8b83c
@tier('druid8', glow=0xffe070, amber=framed(scrolls(woven(_n, 1, folds=2), _ng, reps=1), _ng, 0.06), rim=rolled(0xe8bc48), gold=framed(worn(_ng, 2, 0.6, 1.2), 0xfff0a0, 0.07), root=worn(0xb8862c, 3, 0.55, 1.3), leaf=leaves(0x1c9a54, 0x70f0a0, 2, 4), robe=flow(woven(0x7a4a18, 4, folds=5), 0xc88a28, n=3, seed=33, w=0.1, halo=0.0), hem=framed(scrolls(woven(0x5a3412, 5), 0xf0c850, reps=6), _ng, 0.12), front=framed(loops(woven(0x9a5a1c, 6, folds=1), 0xffd860, n=3), _ng, 0.08), under=woven(0x5a3a18, 7), glove=worn(0xc08a28, 8, 0.6, 1.25), dark=DK, sun_g=lambda u, v: hexc(0xffd040)[None, None] * (0.75 + 0.6 * value(u, v, 6, 4, 11)), gem_g=bright(0xfff0a0), breast=framed(scrolls(woven(0x9a661e, 9), 0xffe080, reps=1), _ng, 0.05), brown=framed(hide(0x5a3a1c, 10), _ng, 0.08), cape=cape_cloth(woven(0x5a3a14, 11, folds=3), _ng, mark_leaf))
def nightsong(k, w):
    hx, hy = k.hc
    circlet(k, w.gold, w.rim, z=1.9, h=0.04)
    with k.on('head', 'metal') as p:  # a crescent, horns up
        spine_tube(p, w.gold, [V(0.15 * math.sin(t), hy - 0.52 + 0.06 * (1 - math.cos(t)), 2.06 - 0.15 * math.cos(t)) for t in np.linspace(-2.35, 2.35, 13)], [0.008, 0.02, 0.03, 0.038, 0.044, 0.048, 0.05, 0.048, 0.044, 0.038, 0.03, 0.02, 0.008], HEAD, sides=7)
    k.gem('head', w.gem_g, (0, hy - 0.52, 2.06), (0.05, 0.035, 0.05), HEAD, rings=6, sides=10)
    with k.on('head') as p:  # leaves: two tufts up and out, locks hanging at the cheeks
        for q in (-1, 1):
            for a, b, L in ((22, 60, 0.32), (45, 35, 0.4), (70, 55, 0.42), (100, 30, 0.4), (130, 60, 0.38), (160, 35, 0.36)): t = math.radians(a); e = math.radians(b); o = V(math.sin(t) * q, -math.cos(t), 0); blade_geo(p, w.leaf, V(0, hy, 1.96) + V(o.x * 0.36, o.y * 0.4, 0), V(o.x * math.cos(e), o.y * math.cos(e), math.sin(e)), V(-o.y, o.x, 0.3), L, 0.17, t=0.03, bones=HEAD)
            for i in range(4): blade_geo(p, w.leaf, V(0.41 * q, hy - 0.2 + i * 0.03, 1.86 - i * 0.14), V(0.15 * q, -0.25 if i % 2 else 0.1, -1), V(0.2, 1, 0), 0.24, 0.12, t=0.025, bones=HEAD)
    k.lames(2, 0.2, w.amber, w.rim, sleeve=w.amber, m='metal'); k.cap(w.gold, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # roots, looping up round the suns
        for cx, cy, cz, r in ((0.0, 0.03, 0.34, 0.17), (0.24, -0.04, 0.14, 0.15)): ring(p, w.root, Q + V(cx, cy, cz), r, 0.026, SHO, X=(1, 0.2, 0), Y=(0.2, 0, 1), n=15); ring(p, w.root, Q + V(cx, cy, cz), r, 0.022, SHO, X=(0.3, 1, 0), Y=(0, 0.3, 1), n=15)
        for x, y, d, L, c in ((-0.1, 0.05, (-0.1, 0, 1), 0.5, (0.5, 0, 0)), (0.2, 0.1, (0.7, 0, 0.8), 0.52, (-0.6, 0, 0.5)), (0.25, 0.0, (1, 0, 0.0), 0.42, (-0.2, 0, 1.2)), (0.1, -0.2, (0.5, -0.6, 0.6), 0.32, (0.2, 0.6, 0.6))): great_horn(p, w.root, Q + V(x, y, 0.05), d, L, 0.05, SHO, curl=c, sides=6, n=7, power=0.5)
        for a in (-70, -30, 10): t = math.radians(a); blade_geo(p, w.gold, Q + V(0.24 * math.cos(t), 0.27 * math.sin(t), 0.0), V(math.cos(t), math.sin(t), -0.5), V(-math.sin(t), math.cos(t), 0), 0.24, 0.16, t=0.03, bones=SHO)
    for cx, cy, cz, r in ((0.0, 0.03, 0.34, 0.125), (0.24, -0.04, 0.14, 0.11)): k.gem('shoulders', w.sun_g, Q + V(cx, cy, cz), (r, r, r), SHO, True, True, rings=7, sides=12)
    F, G, B = trunk(k, w, m='matte', back=w.amber, belt=w.brown, h=0.08, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.amber)
    with k.on('chest', 'metal') as p:
        plaque(p, w.gold, w.rim, [(-0.05, 0.13), (0.05, 0.13), (0.1, 0.02), (0.05, -0.13), (0, -0.2), (-0.05, -0.13), (-0.1, 0.02)], G.at(0, *G.row_at(0.92), 0.03), (1, 0, 0), UP, SPINE, thick=0.03, rim_w=0.016)
        for a, L in ((90, 0.2), (55, 0.17), (125, 0.17), (22, 0.13), (158, 0.13)): t = math.radians(a); blade_geo(p, w.gold, V(0, -0.45, 0.36), V(math.cos(t), 0.08, math.sin(t)), V(-math.sin(t), 0, math.cos(t)), L, 0.075, t=0.03, bones=HIPS)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(0.93), 0.05), (0.04, 0.024, 0.055), SPINE); badge(k, w, B, w.gold, w.gem_g, pts=CREST, r=(0.12, 0.085))
    gown(k, w, w.robe, w.hem, front=w.front, fw=24, side=w.amber, sa=46, sw=10, brac=w.gold, back=w.gold, m='metal', hem_h=0.17, shoe=w.gold); k.cape(w.cape)


# ═════════ Kirin Tor: umber plates and red leather under the sign of the eye, a peaked beaked helm, claws of ivory at shoulder and skirt ═════════
_k, _kr = 0x6a5244, 0x8a2a1c
@tier('mage8', glow=0xffd8f0, umber=framed(worn(_k, 1, 0.55, 1.25), 0xa08870, 0.06), red=framed(edged(hide(_kr, 2, 0.55, 1.25)), 0xb07858, 0.07), rim=rolled(0xa88a70), helm_=framed(edged(worn(0x7a6054, 3, 0.55, 1.3)), 0xc0a488, 0.06), claw=fade(worn(0xe0a048, 4, 0.6, 1.2), 0xfff4d8, 0.5, 0.3), robe=woven(0x54342a, 5, folds=5), hem=framed(edge_line(hide(0x6a4a3a, 6), 0xe0a838, ((0.5, 0.06),)), 0xa88a70, 0.12), front=framed(hide(0x8a2e1e, 7), 0xb08a68, 0.08), under=woven(0x3a2824, 8), glove=hide(0x4a342c, 9), dark=DK, gold=worn(0xf0b83c, 10, 0.6, 1.2), orb_g=lambda u, v: hexc(0xf0d8ff)[None, None] * (0.7 + 0.45 * v), eye_g=bright(0xffe0f0), breast=framed(edge_line(worn(0x75594a, 11, 0.55, 1.2), 0xc89850, ((0.18, 0.03),)), 0xa08870, 0.05), cape=cape_cloth(woven(0x6a2018, 12, folds=3), 0xf0b83c, mark_star))
def kirin_tor(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # the helm: a peak with a finial, a long nose-guard like a beak, plates curving down the cheeks
        S_ = k.HD(0.44, 0.49, [(2.34, 0.14, 0.08), (2.22, 0.42, 0.09), (2.06, 0.74, 0.08), (1.92, 0.95, 0.05), (1.8, 1.05, 0.05)], 0, 360, keel=0.08, kw=40); sheet(p, w.helm_, HEAD, S_, ns=18, rim=w.rim, rim_w=0.03, cap=2.4); k.sides(p, w.umber, a=70, rim=w.rim)
        great_horn(p, w.gold, (0, hy - 0.04, 2.36), (0, 0, 1), 0.3, 0.05, HEAD, sides=6, n=5, power=1.2); ball(p, w.gold, (0, hy - 0.04, 2.4), (0.065, 0.065, 0.04), HEAD, rings=4, sides=8)
        for q in (-1, 1): sheet(p, w.helm_, HEAD, k.HD(0.45, 0.51, [(1.62, 1.04, 0.07), (1.48, 1.07, 0.12), (1.32, 1.0, 0.12), (1.12, 0.78, 0.1)], *sorted((q * 7, q * 88)), keel=0.14, kw=34), ns=8, rim=w.rim, top_rim=True, rim_w=0.024)
        plaque(p, w.gold, w.rim, [(-0.04, 0.2), (0.04, 0.2), (0.055, 0.0), (0.02, -0.3), (0, -0.42), (-0.02, -0.3), (-0.055, 0.0)], (0, hy - 0.63, 1.8), (1, 0, 0), (0, 0.05, 1), HEAD, thick=0.05, rim_w=0.016)
    k.inside(w.dark); eyes(k, w.eye_g, z=1.67, r=0.042, up=0.06)
    k.lames(3, 0.2, w.umber, w.rim, sleeve=w.under, m='metal'); k.cap(w.umber, w.rim, 0.31, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        blade(p, w.red, w.rim, Q + V(-0.08, -0.02, 0.1), 84, 0.52, 0.15, SHO, hook=-0.5, thick=0.05, rim_w=0.03); plaque(p, w.red, w.rim, [(-0.16, -0.06), (0.2, -0.14), (0.42, -0.24), (0.36, 0.02), (0.12, 0.16), (-0.14, 0.14)], Q + V(0.02, -0.16, 0.14), (1, 0.25, 0), (0, 0.55, 1), SHO, thick=0.05, rim_w=0.028)
        for y, a in ((-0.16, -0.35), (-0.04, -0.2), (0.08, -0.1)): great_horn(p, w.claw, Q + V(0.24, y, 0.02), (1, y, a - 0.35), 0.4, 0.05, SHO, curl=(0.0, 0, -0.35), sides=6, n=5)
        ring(p, w.umber, Q + V(0.12, 0.06, 0.24), 0.17, 0.035, SHO, X=(1, 0, -0.35), Y=(0, 1, 0))
    k.gem('shoulders', w.orb_g, Q + V(0.12, 0.06, 0.24), (0.15, 0.15, 0.14), SHO, True, True, rings=7, sides=13)
    F, G, B = trunk(k, w, back=w.umber, waist=None, collar=w.umber, belt=w.umber, h=0.1, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.umber)
    with k.on('chest', 'metal') as p:
        the_eye(p, w, G.at(0, *G.row_at(1.06), 0.03), 0.075, CHEST)
        for x, z in ((-0.11, 0.42), (-0.04, 0.38), (0.04, 0.38), (0.11, 0.42)): great_horn(p, w.claw, (x, -0.45, z), (x * 2.2, -0.05, -1), 0.13, 0.024, HIPS, sides=6, n=4)
    with k.on('waist', 'metal') as p: the_eye(p, w, (0, -0.44, 0.67), 0.125, HIPS)
    gown(k, w, w.robe, w.hem, front=w.front, fw=26, side=w.red, sa=48, sw=10, brac=w.red, back=w.umber, m='metal', hem_h=0.16, shoe=w.umber)
    with k.on('hands', 'metal', True) as p: [great_horn(p, w.claw, V(0.55, y, 1.107 + 0.155), (1, 0, 0.12), 0.15, 0.022, la(), sides=5, n=3) for y in (-0.05, 0.05)]
    k.cape(w.cape)


# ═════════ Sanctification: white wool and silver, a scarf across the mouth, wings of pale steel at the shoulders with shards about them ═════════
_z, _zs, _zb = 0xe4e2dc, 0xa8b8d4, 0x5a9ae0
@tier('priest8', glow=0xc0e0ff, hood=woven(_z, 1, folds=3), rim=rolled(0xc4ccdc), veil=woven(0x4e4c54, 2, folds=2), wing=framed(edge_line(worn(0xc8d4ea, 3, 0.7, 1.15), _zb, ((0.12, 0.05),)), 0xf0f4ff, 0.08), silver=framed(worn(_zs, 4, 0.6, 1.2), 0xe8f0ff, 0.07), white=framed(woven(_z, 5, folds=2), 0xa0b0cc, 0.05), robe=woven(0xb8b6b4, 6, folds=5), hem=framed(scrolls(woven(0x8a8e98, 7), 0xf0f0f4, reps=5), 0xb8c4d8, 0.12), front=framed(edge_line(woven(0xe8e6de, 8, folds=1), 0x9ab0d0, ((0.1, 0.03),)), 0xa0b0cc, 0.09), under=woven(0x54525c, 9), glove=hide(0x4a4854, 10), dark=DK, shard_g=lambda u, v: hexc(0xd8ecff)[None, None] * (0.7 + 0.4 * v), gem_g=bright(0x80c0ff), breast=framed(flow(woven(0xdcdad4, 11), 0x9ab0d0, n=2, seed=34, w=0.07, halo=0.0), 0xa0b0cc, 0.05), grey=framed(woven(0x5a5a68, 12, folds=2), 0xb0bcd0, 0.07), cape=cape_cloth(woven(0xd0ced0, 13, folds=3), 0x8aa4cc, mark_diamonds))
def sanctification(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.09, tip=(0, 0.1), deep=0.03, a=1.06, r=0.026); k.mantle(w.hood, w.rim, a=17)
    with k.on('head') as p:
        s = k.HD(0.42, 0.5, [(1.58, 0.98, 0.05), (1.46, 1.01, 0.06), (1.32, 0.95, 0.04), (1.18, 0.86, 0.02)], -46, 46, keel=0.04); sheet(p, w.veil, HEAD, s, ns=10); plaque(p, w.veil, w.veil, [(-0.13, 0.04), (0.13, 0.04), (0.08, -0.14), (0, -0.2), (-0.08, -0.14)], (0, hy - 0.45, 1.2), (1, 0, 0), (0, -0.1, 1), HEAD, thick=0.025, rim_w=0.01, rim_h=0)
    with k.on('head', 'metal') as p: plaque(p, w.silver, w.rim, [(0, -0.12), (0.08, -0.02), (0.17, -0.08), (0.12, 0.06), (0, 0.15), (-0.12, 0.06), (-0.17, -0.08), (-0.08, -0.02)], (0, hy - 0.54, 1.96), (1, 0, 0), (0, 0.4, 1), HEAD, thick=0.03, rim_w=0.014, warp=lambda x, y: 1.6 * x * x)
    k.gem('head', w.gem_g, (0, hy - 0.56, 1.975), (0.03, 0.02, 0.045), HEAD)
    k.lames(3, 0.19, w.grey, w.rim, sleeve=w.under, m='metal'); k.cap(w.silver, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for a, L, W, y in ((98, 0.52, 0.1, 0.06), (72, 0.64, 0.11, 0.09), (46, 0.6, 0.11, 0.12), (20, 0.5, 0.1, 0.14)): blade(p, w.wing, w.rim, Q + V(-0.02, y, 0.06), a, L, W, SHO, hook=0.9, thick=0.04, rim_w=0.022)
        plaque(p, w.wing, w.rim, [(-0.12, 0.08), (0.12, 0.06), (0.16, -0.08), (0.03, -0.26), (-0.09, -0.12)], Q + V(0.08, -0.3, 0.04), (1, 0.25, 0), (0.05, 0.25, 1), SHO, thick=0.04, rim_w=0.022)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, z, L in ((0.42, -0.05, 0.18, 0.18), (0.3, -0.14, 0.34, 0.16), (0.47, 0.03, 0.02, 0.14), (0.12, -0.16, 0.42, 0.14)): spine_tube(p, w.shard_g, [Q + V(x, y, z - L * 0.5), Q + V(x + 0.01, y, z), Q + V(x + 0.03, y, z + L * 0.7)], [0.01, L * 0.24, 0.0], SHO, sides=5)
    k.gem('shoulders', w.gem_g, Q + V(0.08, -0.335, 0.0), (0.035, 0.024, 0.055), SHO, True, True)
    F, G, B = trunk(k, w, m='matte', back=w.white, collar=w.silver, belt=w.grey, h=0.08, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.grey)
    with k.on('chest', 'metal') as p: diamond(p, w.silver, w.rim, G.at(0, *G.row_at(0.92), 0.03), (0, -1, 0), UP, 0.08, 0.13, SPINE); plaque(p, w.silver, w.rim, [(-0.13, 0.1), (0.13, 0.1), (0.1, -0.08), (0, -0.2), (-0.1, -0.08)], (0, -0.42, 0.6), (1, 0, 0), (0, 0.08, 1), HIPS, thick=0.03, rim_w=0.018)
    k.gem('chest', w.shard_g, G.at(0, *G.row_at(1.08), 0.03), (0.05, 0.024, 0.04), CHEST); k.gem('chest', w.gem_g, G.at(0, *G.row_at(0.92), 0.05), (0.036, 0.022, 0.065), SPINE); k.gem('chest', w.gem_g, (0, -0.45, 0.6), (0.035, 0.02, 0.055), HIPS); k.gem('chest', w.gem_g, (0, -0.48, 0.22), (0.05, 0.02, 0.035), HIPS)
    gown(k, w, w.robe, w.hem, front=w.front, fw=20, side=w.grey, sa=42, sw=12, brac=w.silver, back=w.grey, m='metal', shoe=w.grey); k.cape(w.cape)


# ═════════ Deathbringer: a raven's cowl and mantle of blue-black feathers, a beak of bone, a high spiked board behind, a hem of embers ═════════
_b, _bb = 0x24405e, 0x8a6248
@tier('warlock8', glow=0x90706a, hood=leaves(0x1c3450, 0x4a7aa4, 5, 8), rim=rolled(0x9a7054), board=framed(edged(worn(0x6a4a38, 1, 0.55, 1.3)), 0xb08a68, 0.07), beak=fade(worn(_bb, 2, 0.6, 1.2), 0xd8b890, 0.6, 0.35), feather=leaves(0x1c3450, 0x5a8ab8, 2, 4), spike=fade(worn(0x7a5440, 3, 0.55, 1.25), 0xd8b090, 0.75), robe=mix_up(woven(0xc04a14, 4, folds=5), flow(woven(0x1e2024, 5, folds=5), 0x6a4030, n=2, seed=35, w=0.05, halo=0.0), at=0.3, soft=0.12), hem=framed(flow(woven(0xd85a18, 6), 0xffb050, n=2, seed=36, w=0.08, halo=0.0), 0xe08040, 0.1), front=mix_up(framed(woven(0xb04a18, 7), 0xb08050, 0.09), framed(chevrons(woven(0x242830, 8), (0xa06a48,), n=3, w=0.06, slope=-1.2), 0xb08050, 0.09), at=0.25, soft=0.12), under=woven(0x1c2028, 9), glove=hide(0x2c2a34, 10), dark=DK, violet_g=lambda u, v: hexc(0x5a14d8)[None, None] * (1.1 - 0.5 * v), eye_g=bright(0xffc060), breast=framed(leaves(0x24466a, 0x5a90c0, 5, 7), 0x9a7054, 0.05), bone=bone(0xe0c0a0, 11), iron=worn(0x9a6a4a, 12, 0.55, 1.3), cape=cape_cloth(leaves(0x182c44, 0x34587c, 4, 7), 0x9a7054, mark_skull))
def deathbringer(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.11, tip=(0, 0.1), deep=0.05, a=0.9, r=0.026); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86))); eyes(k, w.eye_g, z=1.66, x=(0.09, 0.15, 0.21), r=0.03, up=0.03, y=0.49)
    with k.on('head', 'metal') as p:  # the beak: hung from the brow, down over the mouth
        great_horn(p, w.beak, (0, hy - 0.47, 1.76), (0, -0.75, -0.45), 0.62, 0.115, HEAD, curl=(0, 0.5, -1.0), sides=9, n=9, squash=(0.7, 1.0), power=0.65); plaque(p, w.beak, w.rim, [(0, -0.2), (0.07, -0.02), (0.06, 0.14), (0, 0.24), (-0.06, 0.14), (-0.07, -0.02)], (0, hy - 0.57, 1.9), (1, 0, 0), (0, 0.32, 1), HEAD, thick=0.045, rim_w=0.016)
        # the board behind: broad at the top, three spikes on it
        plaque(p, w.board, w.rim, [(-0.24, -0.66), (0.24, -0.66), (0.44, -0.2), (0.4, 0.2), (0.52, 0.34), (0.2, 0.3), (0, 0.36), (-0.2, 0.3), (-0.52, 0.34), (-0.4, 0.2), (-0.44, -0.2)], (0, hy + 0.5, 1.98), (1, 0, 0), (0, 0.1, 1), HEAD, thick=0.05, rim_w=0.034)
        for x, z, L in ((-0.48, 2.3, 0.26), (0, 2.32, 0.3), (0.48, 2.3, 0.26)): great_horn(p, w.spike, (x, hy + 0.52, z), (x * 0.9, 0, 1), L, 0.05, HEAD, sides=6, n=3)
        for q in (-1, 1): [great_horn(p, w.spike, (0.41 * q, hy + 0.5, z), (1 * q, 0, 0.25), 0.18, 0.04, HEAD, sides=6, n=3) for z in (2.08, 1.86)]
    k.lames(2, 0.2, w.board, w.rim, sleeve=w.under, m='metal'); k.cap(w.board, w.rim, 0.27, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for a, L, y in ((62, 0.42, 0.08), (36, 0.54, 0.05), (12, 0.56, 0.0), (-12, 0.46, -0.06), (24, 0.4, -0.16)): t = math.radians(a); great_horn(p, w.spike, Q + V(0.1, y, 0.06), (math.cos(t), y, math.sin(t)), L, 0.08, SHO, sides=7, n=4, squash=(0.7, 1), power=0.9)
    with k.on('shoulders', 'matte', True, True) as p:  # the mantle's feathers over the shoulder's top and front
        for r, u, n, L in ((0.12, 0.2, 7, 0.3), (0.2, 0.12, 9, 0.32)):
            for i in range(n): t = math.radians(-130 + 260 * i / (n - 1)); blade_geo(p, w.feather, Q + V(r * math.cos(t) - 0.03, r * 1.1 * math.sin(t), u), V(math.cos(t), math.sin(t), -0.75), V(-math.sin(t), math.cos(t), 0), L, 0.14, t=0.025, bones=SHO)
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.violet_g, Q + V(x, 0.12, 0.14), (0.3, 0, 1), L, 0.05, SHO, curl=(c, 0, 0), sides=6, n=6) for x, L, c in ((0.02, 0.36, 0.4), (0.13, 0.42, -0.4), (0.24, 0.3, 0.3))]
    F, G, B = trunk(k, w, m='matte', back=w.hood, belt=w.glove, h=0.08, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.hood)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.board, w.rim, [(0, -0.05), (0.12 * q, 0.02), (0.17 * q, 0.1), (0.04 * q, 0.05), (0, 0.08)][::q], G.at(2 * q, *G.row_at(0.98), 0.03), (1, 0.15 * q, 0), UP, CHEST, thick=0.025, rim_w=0.012)
        for x in (-0.15, 0, 0.15): great_horn(p, w.bone, (x, -0.4 + abs(x) * 0.15, 0.66), (0, -0.1, -1), 0.2 if x else 0.26, 0.04, HIPS, sides=6, n=4)
        chain(p, w.iron, (-0.15, -0.42, 0.56), (0.0, -0.46, 0.4), 0.02, 5, HIPS, r=0.026); chain(p, w.iron, (0.15, -0.42, 0.56), (0.0, -0.46, 0.4), 0.02, 5, HIPS, r=0.026); chain(p, w.iron, (0, -0.46, 0.4), (0, -0.48, 0.2), 0.0, 5, HIPS, r=0.028)
    with k.on('chest') as p: tuft_ring(p, w.feather, (0, 0, 1.22), UP, FRONT, 0.3, 0.3, 0.17, 16, CHEST, flare=0.7)
    badge(k, w, B, w.board, None, pts=CREST, r=(0.11, 0.07)); gown(k, w, w.robe, w.hem, front=w.front, fw=20, brac=w.glove, back=w.glove, hem_h=0.12, shoe=w.board); k.cape(w.cape)


# ═════════ Worldbreaker: brown stone over plum, a spiked crown on a coif, shoulders hollowed out for fire with rubble afloat above them ═════════
_w, _wp = 0x6a5040, 0x6a2a5a
@tier('shaman8', glow=0xffb838, stone=framed(rock(_w, 0xffb020, 1, 0.45), 0x9a7c60, 0.06), slab=rock(0x7a5e4a, None, 2, 1.1), rim=rolled(0xa88460), coif=framed(hide(0x5a4030, 3), 0x9a7450, 0.05), bronze=framed(edged(worn(0x9a7044, 4, 0.55, 1.25)), 0xd8a868, 0.07), robe=woven(_wp, 5, folds=5), hem=framed(scrolls(hide(0x4a3428, 6), 0xb08a58, reps=5), 0xa88460, 0.12), front=framed(edge_line(woven(0x7a3068, 7, folds=2), 0xb08a58, ((0.5, 0.04), (0.56, 0.04))), 0xa88460, 0.08), under=woven(0x4a2442, 8), glove=hide(0x54382a, 9), dark=DK, fire_g=lambda u, v: hexc(0xffa020)[None, None] * (1.25 - 0.55 * v), gem_g=bright(0xffe060), ember=lambda u, v: hexc(0x3a1408)[None, None] * (0.8 + 0.4 * v), breast=framed(blocks(0x6e523e, 0xb08a58, 2, 4), 0xa88460, 0.05), feather=leaves(0x3a2c34, 0x7a5a64, 2, 5), cape=cape_cloth(woven(0x4a1e40, 10, folds=3), 0xc09860, mark_key))
def worldbreaker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # a coif open at the face, a crown of spikes on it
        k.skullcap(p, w.coif, top=2.1, low=1.8); k.sides(p, w.coif, a=52, rim=w.rim, rows=((1.86, 0.98), (1.65, 1.03), (1.42, 1.04), (1.18, 1.02))); sheet(p, w.bronze, HEAD, k.HD(0.45, 0.5, [(2.0, 0.84, 0.02), (1.9, 0.99, 0.03), (1.8, 1.05, 0.04)], -180, 180, keel=0.05), ns=20, rim=w.rim, top_rim=True, rim_w=0.028)
        plaque(p, w.bronze, w.rim, [(-0.17, -0.08), (0, -0.16), (0.17, -0.08), (0.15, 0.08), (0.07, 0.2), (0, 0.52), (-0.07, 0.2), (-0.15, 0.08)], (0, hy - 0.54, 1.93), (1, 0, 0), (0, 0.2, 1), HEAD, thick=0.05, rim_w=0.022, warp=lambda x, y: 1.2 * x * x)
        for a, L in ((42, 0.26), (82, 0.24), (122, 0.22), (160, 0.22)):
            for q in (-1, 1): t = math.radians(a); o = V(math.sin(t) * q, -math.cos(t), 0); great_horn(p, w.slab, V(0, hy, 1.98) + V(o.x * 0.4, o.y * 0.44, 0), (o.x * 0.35, o.y * 0.35, 1), L, 0.055, HEAD, sides=5, n=3)
        sheet(p, w.coif, HEAD, k.HD(0.4, 0.47, [(1.3, 0.96), (1.2, 0.98), (1.08, 1.12)], -60, 60), ns=8, rim=w.rim, top_rim=True, rim_w=0.02)
    k.gem('head', w.gem_g, (0, hy - 0.57, 1.97), (0.065, 0.03, 0.065), HEAD, rings=6, sides=11)
    k.lames(3, 0.21, w.bronze, w.rim, sleeve=w.under, m='metal'); k.cap(w.stone, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # two walls of stone with the fire between them
        plaque(p, w.stone, w.rim, [(-0.2, -0.1), (0.14, -0.12), (0.2, 0.1), (0.16, 0.42), (0.02, 0.54), (-0.14, 0.48), (-0.22, 0.2)], Q + V(-0.12, 0.08, 0.12), (0.5, -0.86, 0), (-0.05, 0, 1), SHO, thick=0.14, rim_w=0.03); plaque(p, w.stone, w.rim, [(-0.17, -0.1), (0.17, -0.12), (0.2, 0.08), (0.1, 0.32), (-0.1, 0.34), (-0.2, 0.12)], Q + V(0.28, 0.02, 0.08), (0.45, -0.89, 0), (0.55, 0, 1), SHO, thick=0.13, rim_w=0.03)
        ring(p, w.bronze, Q + V(0.1, -0.33, 0.0), 0.095, 0.034, SHO, X=(1, 0.2, 0), Y=(0, 0.2, 1)); ball(p, w.bronze, Q + V(0.1, -0.325, 0.0), (0.05, 0.03, 0.05), SHO, rings=5, sides=8)
        for x, y, z, r in ((0.1, 0.1, 0.78, 0.05), (0.32, 0.04, 0.62, 0.06), (0.5, 0.0, 0.44, 0.05), (0.42, 0.12, 0.72, 0.036), (-0.02, -0.04, 0.72, 0.034), (0.56, 0.08, 0.6, 0.032)): spine_tube(p, w.slab, [Q + V(x - r, y, z - r * 0.4), Q + V(x - r * 0.3, y + r * 0.3, z), Q + V(x + r * 0.5, y - r * 0.2, z + r * 0.2), Q + V(x + r, y, z + r * 0.5)], [r * 0.3, r * 0.9, r * 0.8, r * 0.2], SHO, sides=5)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, L, c, r in ((0.05, 0.02, 0.56, 0.3, 0.085), (0.13, -0.06, 0.46, -0.4, 0.08), (0.18, 0.04, 0.5, 0.35, 0.08), (0.08, 0.1, 0.42, -0.2, 0.07)): great_horn(p, w.fire_g, Q + V(x, y, 0.12), (0.18, 0, 1), L, r, SHO, curl=(c, 0, 0.1), sides=6, n=7)
    F, G, B = trunk(k, w, waist=None, collar=w.bronze, belt=w.bronze, h=0.08, back=w.stone, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.stone)
    with k.on('chest', 'metal') as p:
        for z in (1.1, 1.02, 0.94): plaque(p, w.bronze, w.rim, [(-0.1, 0.03), (0, -0.02), (0.1, 0.03), (0.06, -0.035), (0, -0.07), (-0.06, -0.035)], G.at(0, *G.row_at(z), 0.03), (1, 0, 0), UP, SPINE, thick=0.03, rim_w=0.01)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(0.84), 0.04), (0.055, 0.026, 0.05), SPINE); badge(k, w, B, w.bronze, pts=CREST, r=(0.13, 0.085)); gown(k, w, w.robe, w.hem, front=w.front, fw=20, side=w.feather, sa=42, sw=13, brac=w.stone, back=w.bronze, m='metal', hem_h=0.17, shoe=w.bronze); k.cape(w.cape)
