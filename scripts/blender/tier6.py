# Tier 6 (Nether Rift LXX's): Onslaught, Lightbringer, Slayer, Gronnstalker, Thunderheart, Tempest, Absolution, Malefic and
# Skyshatter (tiers.py builds them; tierkit.py and tierkin.py have the parts).
from tierkin import *
SETS = {}; tier = register(SETS)


# ═════════ Onslaught: dun iron threaded with gold, a blank face-plate toothed down its edges, slabs standing by the head and spikes out to the sides ═════════
_o, _og, _ot = 0x5c5650, 0xb8923c, 0x6ab0a0
@tier('knight6', glow=0xffd840, plate=framed(flow(worn(_o, 1, 0.55, 1.25), _og, n=2, seed=5, w=0.045, halo=0.0), 0x8a8478, 0.05), slab=framed(edged(worn(0x66605a, 2, 0.55, 1.3)), 0x9a9488, 0.09, 0.012), face=chevrons(worn(0x8a8272, 3, 0.55, 1.25), (0x3a352e,), n=3, w=0.09, slope=-1.2), rim=rolled(0x9a9080), black=worn(0x2c2a2c, 4, 0.55, 1.3), spike=ringed(0x9a948a, 0x5a5650, 7), under=worn(0x2e2a28, 5), glove=worn(0x3e3a38, 6, 0.6, 1.3), dark=DK, teal=worn(_ot, 7, 0.55, 1.2), red=framed(worn(0x7a3422, 8, 0.55, 1.2), _ot, 0.07), breast=framed(edge_line(worn(0x7e745e, 9, 0.55, 1.2), _og, ((0.3, 0.025), (0.62, 0.025))), 0x9a8a5a, 0.055), orb_g=lambda u, v: hexc(0xffd020)[None, None] * (0.8 + 0.5 * v), gold=worn(_og, 10, 0.6, 1.2), belt=framed(worn(0x7a3422, 11), _ot, 0.12), cape=cape_cloth(woven(0x3a3632, 12, folds=3), _og, mark_key))
def onslaught(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.black, top=2.14, keel=0.02, low=1.8); k.sides(p, w.plate, a=80, rim=w.rim)
        F = k.HD(0.45, 0.515, [(1.98, 0.72, 0.1), (1.84, 0.98, 0.1), (1.66, 1.06, 0.11), (1.44, 1.03, 0.12), (1.22, 0.8, 0.08)], -84, 84, keel=0.13, kw=34); sheet(p, w.face, HEAD, F, ns=14, rim=w.rim, top_rim=True, rim_w=0.026)
        for q in (-1, 1):
            for z, L in ((1.88, 0.2), (1.74, 0.24), (1.6, 0.26), (1.46, 0.24), (1.32, 0.2)): great_horn(p, w.spike, F.at(74 * q, *F.row_at(z), 0.01), (0.9 * q, -0.55, 0.3), L, 0.045, HEAD, curl=(0, 0.4, 0.3), sides=6, n=4)
            plaque(p, w.dark, w.dark, [(-0.09, 0.0), (0.1, 0.05), (0.08, 0.015), (-0.05, -0.03)] if q > 0 else [(-0.1, 0.05), (0.09, 0.0), (0.05, -0.03), (-0.08, 0.015)], F.at(21 * q, *F.row_at(1.72), 0.006), (1, 0.42 * q, 0), UP, HEAD, thick=0.008, rim_w=0.002, rim_h=0)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); C = k.cap(w.plate, w.rim, 0.28, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the slab: a wall by the cheek, its corners squared off
        plaque(p, w.slab, w.rim, [(-0.2, -0.08), (0.2, -0.08), (0.23, 0.3), (0.2, 0.6), (0.06, 0.56), (0.0, 0.64), (-0.12, 0.54), (-0.21, 0.56), (-0.22, 0.28)], Q + V(0.06, 0.08, 0.1), (0.95, -0.3, 0), (0.2, 0.02, 1), SHO, thick=0.09, rim_w=0.035)
        for a, z, L in ((-38, -0.04, 0.38), (0, -0.02, 0.5), (38, -0.04, 0.38), (-18, 0.08, 0.32), (20, 0.08, 0.32)): t = math.radians(a); great_horn(p, w.spike, Q + V(0.2 * math.cos(t), 0.26 * math.sin(t), z), (math.cos(t), math.sin(t) * 0.8, 0.22), L, 0.075, SHO, sides=7, n=4, power=0.9, bands=((0.1, w.rim, 1.25, 0.1),))
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.belt, h=0.09, skirt=[w.plate, w.slab, w.plate], L=0.22)
    with k.on('chest', 'metal') as p: emblem(p, w.gold, G, 1.03, 0, 0.12, 0.11, CHEST, w.rim, out=0.03, pts=SHIELD)
    k.gem('chest', w.orb_g, G.at(0, *G.row_at(1.04), 0.05), (0.085, 0.035, 0.075), CHEST); badge(k, w, B, w.teal, pts=((-1.2, 0), (-0.4, 0.8), (0.4, 0.8), (1.2, 0), (0.4, -0.8), (-0.4, -0.8)))
    C, N = limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.teal, greave=w.red, toe=w.red, kk=1.2, r=0.155, flare=1.45, bflare=1.45)
    with k.on('feet', 'metal', True) as p: jags(p, w.teal, N, 0.25, [(-46, 0.1), (0, 0.14), (46, 0.1)], 0.1, 0.09, ll(), d=(1, 0.0), t=0.03)
    k.cape(w.cape)


# ═════════ Lightbringer: grey steel in thick gold, flames of gold turning in a crown over a bare head, shoulders blazing like sunrise ═════════
_li, _lg = 0x9a96a8, 0xf0b820
@tier('paladin6', glow=0xffc040, steel=framed(edged(worn(_li, 1, 0.6, 1.2)), _lg, 0.08), rim=rolled(0xf4bc28), gold=framed(worn(_lg, 2, 0.6, 1.15), 0xffe080, 0.06), dawn=framed(lambda u, v: (hexc(0xf07010) * (1 - v) + hexc(0xffd050) * v) * (0.85 + 0.35 * np.exp(-((u - 0.5) / 0.3) ** 2)), 0xf0b820, 0.09), purple=framed(woven(0x54448e, 3, folds=2), _lg, 0.05), under=woven(0x443a78, 4), glove=worn(0x7a7688, 5, 0.6, 1.25), dark=DK, belt=framed(worn(0x7a3a1e, 6), _lg, 0.12), flame_g=lambda u, v: hexc(0xffb818)[None, None] * (0.75 + 0.5 * v), ray_g=lambda u, v: hexc(0xffc838)[None, None] * (0.9 - 0.45 * v), stone=worn(0xd86828, 7, 0.6, 1.3), breast=framed(edge_line(woven(0x5a4a98, 8, folds=2), _lg, ((0.2, 0.05),)), _lg, 0.07), cape=cape_cloth(woven(0x4a3e8a, 9, folds=3), _lg, mark_sun))
def lightbringer(k, w):
    hx, hy = k.hc
    with k.on('head', 'glow') as p:  # the crown, touching nothing
        for a in range(0, 360, 60): t = math.radians(a); c = V(0.27 * math.sin(t), hy - 0.02 - 0.27 * math.cos(t), 2.28); plaque(p, w.flame_g, w.flame_g, [(-0.055, 0.0), (0, -0.09), (0.055, 0.0), (0.04, 0.09), (0, 0.21 if a % 120 == 0 else 0.15), (-0.04, 0.09)], c, (math.cos(t), math.sin(t), 0), UP, HEAD, thick=0.05, rim_w=0.012, rim_h=0.0)
    k.mantle(w.gold, w.rim, a=30, rows=((1.42, 1.12), (1.3, 1.1), (1.16, 1.12), (1.04, 1.24)))
    k.lames(3, 0.21, w.steel, w.rim, sleeve=w.under, m='metal'); C = k.cap(w.gold, w.rim, 0.31, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # sheets of sunrise, one over another, the last standing tall
        for i, (r, z) in enumerate(((0.29, 0.05), (0.24, 0.12))): sheet(p, w.dawn, SHO, Sheet(Q + AX * z, AX, FRONT, r * 1.05, r, [(0.14, 0.45), (0.09, 0.8), (0.0, 1.05), (-0.05, 1.1)], 0, 360), ns=12, rim=w.rim, rim_w=0.034, rim_h=0.018, cap=0.15)
        for a, L, y in ((86, 0.5, 0.1), (62, 0.56, 0.12), (38, 0.5, 0.14)): d = V(math.cos(math.radians(a)), 0.05, math.sin(math.radians(a))); s = V(0, -1, 0).cross(d) * -1; plaque(p, w.dawn, w.rim, [(0, -0.09), (L * 0.6, -0.14), (L * 0.82, -0.1), (L, 0), (L * 0.82, 0.1), (L * 0.6, 0.14), (0, 0.09)], Q + V(0, y, 0.08), d, s, SHO, thick=0.045, rim_w=0.032)
    with k.on('shoulders', 'glow', True, True) as p:
        for a, L in ((74, 0.74), (50, 0.78), (26, 0.68)): d = V(math.cos(math.radians(a)), 0.05, math.sin(math.radians(a))); s = V(0, -1, 0).cross(d) * -1; plaque(p, w.ray_g, w.ray_g, [(0.3, -0.02), (L, -0.055), (L + 0.03, 0.0), (L, 0.055), (0.3, 0.02)], Q + V(0, 0.2, 0.08), d, s, SHO, thick=0.012, rim_w=0.004, rim_h=0)
    F, G, B = trunk(k, w, back=w.steel, waist=w.steel, wrim=w.rim, collar=w.gold, belt=w.belt, h=0.09, skirt=[w.steel, w.purple, w.steel], L=0.24)
    with k.on('chest', 'metal') as p:
        for z, s in ((0.96, 1.0), (0.87, 0.8)): plaque(p, w.gold, w.rim, [(0, -0.1 * s), (0.2 * s, 0.03), (0.22 * s, 0.1), (0.08 * s, 0.05), (0, 0.0), (-0.08 * s, 0.05), (-0.22 * s, 0.1), (-0.2 * s, 0.03)], G.at(0, *G.row_at(z), 0.03), (1, 0, 0), UP, CHEST, thick=0.035, rim_w=0.014, warp=lambda x, y: 1.1 * x * x)
    badge(k, w, B, w.gold, w.stone, pts=HEX, r=(0.1, 0.075)); C, N = limbs(k, w, brac=w.steel, thigh=w.steel, knee=w.gold, greave=w.steel, toe=w.gold, kk=1.25, r=0.15, flare=1.45, bflare=1.45)
    k.gem('hands', w.stone, (0.6, 0, 1.107 + 0.165), (0.05, 0.055, 0.025), la(), True, m='metal'); k.cape(w.cape)


# ═════════ Slayer: blood-red leather on black, a collar of spiked boards closing on the jaw, shoulders of raw hide stuck through with bone ═════════
_sr, _sh, _sg = 0xa02c1c, 0x8a5a54, 0xb08a38
@tier('rogue6', glow=0xff6040, red=framed(hide(_sr, 1, 0.5, 1.2), 0x3a2422, 0.05), black=framed(hide(0x2a2428, 2, 0.55, 1.3), 0x6a4a44, 0.05), rim=rolled(0x6a4c46), board=framed(edged(worn(0x4a2a28, 3, 0.55, 1.3)), 0x8a6a60, 0.08), raw=pelt(_sh, 4), bone=bone(0xe0cdb0, 5), gold=framed(flames(hide(0x5a2c18, 6), (_sg, 0xe0c060), reps=2, h=0.7), _sg, 0.06), under=hide(0x201c20, 7), glove=hide(0x5a201a, 8), dark=DK, breast=framed(chevrons(hide(0xa83020, 9), (0x2a2024,), n=3, w=0.13, slope=-1.0), 0x4a2a28, 0.05), glow_g=bright(0xffa080), belt=framed(scrolls(hide(0x6a3a1c, 10), _sg, reps=3), _sg, 0.12), strap=framed(hide(0x8a2a1c, 11), _sg, 0.06), cape=cape_cloth(woven(0x4a1614, 12, folds=3), _sg, mark_flame))
def slayer(k, w):
    hx, hy = k.hc
    with k.on('head', 'matte') as p:  # the collar: boards shoulder to shoulder, open at the chin, a spike of bone topping each
        sheet(p, w.board, HEAD, k.HD(0.41, 0.42, [(1.34, 1.1), (1.2, 1.08), (1.04, 1.2)], 26, 334), ns=16, rim=w.rim, top_rim=True, rim_w=0.022)
        for a, h in ((34, 0.42), (62, 0.52), (92, 0.6), (124, 0.56), (156, 0.5)):
            for q in (-1, 1):
                t = math.radians(a); o = V(math.sin(t) * q, -math.cos(t), 0); s = V(math.cos(t) * q, math.sin(t), 0) * q; c = V(0, hy, 1.18) + V(o.x * 0.47, o.y * 0.47, 0)
                plaque(p, w.board, w.rim, [(-0.085, 0), (0.085, 0), (0.075, h * 0.75), (0.0, h), (-0.075, h * 0.8)], c, s, V(o.x * 0.16, o.y * 0.16, 1), HEAD, thick=0.04, rim_w=0.018); great_horn(p, w.bone, c + V(o.x * 0.16, o.y * 0.16, 1) * h * 0.9, (o.x * 0.2, o.y * 0.2, 1), 0.2, 0.035, HEAD, sides=6, n=3)
    k.lames(3, 0.2, w.red, w.rim, sleeve=w.under)
    with k.on('shoulders', 'matte', True, True) as p:  # hide drawn over in lumps, the spikes through it
        sheet(p, w.raw, SHO, Sheet(Q, AX, FRONT, 0.31, 0.32, [(0.2, 0.42), (0.14, 0.78), (0.02, 1.03), (-0.1, 1.08), (-0.15, 1.02)], 0, 360), ns=14, rim=w.rim, rim_w=0.03, rim_h=0.016, cap=0.225)
        for a, u, L in ((-80, 0.0, 0.2), (-45, 0.06, 0.26), (-10, 0.02, 0.32), (25, 0.06, 0.32), (60, 0.0, 0.26), (-60, 0.16, 0.24), (-5, 0.17, 0.32), (50, 0.17, 0.3), (120, 0.1, 0.22)):
            t = math.radians(a); r = 0.31 * math.sqrt(max(0.1, 1 - (u / 0.25) ** 2)); d = V(math.cos(t), math.sin(t), 0.25 + u * 5).normalized(); great_horn(p, w.bone, Q + V(r * 0.88 * math.cos(t), r * 0.92 * math.sin(t), u), d, L, 0.05, SHO, curl=(0, 0, 0.35), sides=6, n=4)
        plaque(p, w.red, w.rim, [(-0.09, -0.13), (0.1, -0.1), (0.11, 0.12), (0, 0.18), (-0.1, 0.1)], Q + V(0.1, -0.305, 0.02), (1, 0.25, 0), (-0.1, 0.3, 1), SHO, thick=0.04, rim_w=0.02)
    F, G, B = trunk(k, w, m='matte', back=w.red, waist=w.black, wrim=w.rim, collar=w.board, belt=w.belt, h=0.12, skirt=[w.black, w.strap, w.black], L=0.24)
    with k.on('chest') as p:
        for q in (-1, 1): great_horn(p, w.bone, G.at(12 * q, *G.row_at(1.0), 0.03), (0.25 * q, -0.4, -1), 0.17, 0.026, CHEST, curl=(-0.4 * q, 0, 0), sides=6, n=4)
        emblem(p, w.board, G, 1.04, 0, 0.12, 0.08, CHEST, w.rim, out=0.03, pts=CREST)
    k.gem('chest', w.glow_g, G.at(0, *G.row_at(1.04), 0.05), (0.05, 0.024, 0.04), CHEST); badge(k, w, B, w.gold, pts=CREST, r=(0.12, 0.08), m='matte')
    C, N = limbs(k, w, m='matte', brac=w.red, thigh=w.strap, knee=w.gold, greave=w.gold, toe=w.red, r=0.142, flare=1.4, bflare=1.45, kk=1.2)
    with k.on('hands', 'matte', True) as p: jags(p, w.bone, C, 0.08, [(-40, 0.1), (0, 0.14), (40, 0.1)], 0.09, 0.05, la(), d=(1, 0.7), t=0.03)
    k.cape(w.cape)


# ═════════ Gronnstalker: russet leather over a hide of bone and rib, a cap with one great eye, tusks sideways out of cap and shoulders ═════════
_gr, _gt = 0xb83c20, 0xc8a070
@tier('archer6', glow=0xffa030, red=framed(hide(_gr, 1, 0.5, 1.15), 0x6a2416, 0.05), cap=framed(chevrons(hide(0xc04424, 2), (0x7a2414,), n=3, w=0.08, slope=0.6), 0x7a3a22, 0.05), rim=rolled(0x8a5a38), tan=framed(hide(_gt, 3, 0.6, 1.1), 0x8a5a38, 0.05), horn=fade(ringed(0x4a3830, 0x2a201c, 9), 0xd8c4a4, 0.75), bone=bone(0xdcc8a4, 4), breast=chevrons(hide(0xd0a878, 5, 0.6, 1.1), (0xf0d8b0, 0x9a5a38), n=4, w=0.07, slope=-0.9), under=hide(0x7a2a1a, 6), glove=hide(0x6a2c1c, 7), dark=DK, fur=pelt(0xc09468, 8), gold=worn(0xc89838, 9, 0.6, 1.2), boot=framed(hide(0x7a3420, 10), 0xc89838, 0.05), eye_g=lambda u, v: hexc(0xffa020)[None, None] * np.where(np.abs(u - 0.5) < 0.09, 0.15, 1.1), ember_g=bright(0xff7828), eye_w=bone(0xf0e0c0, 11), belt=hide(0x3a2a26, 12), cape=cape_cloth(hide(0x7a2818, 13), 0xc8a070, mark_diamonds))
def gronnstalker(k, w):
    hx, hy = k.hc
    with k.on('head', 'matte') as p:
        k.skullcap(p, w.cap, top=2.12, low=1.8); k.sides(p, w.red, a=64, rim=w.rim, rows=((1.86, 0.98), (1.65, 1.03), (1.42, 1.04), (1.24, 1.02)))
        sheet(p, w.cap, HEAD, k.HD(0.45, 0.5, [(2.02, 0.74), (1.9, 0.98), (1.8, 1.05)], -180, 180), ns=20, rim=w.rim, rim_w=0.03)
        plaque(p, w.red, w.rim, [(-0.16, 0), (0.16, 0), (0.13, 0.2), (0, 0.27), (-0.13, 0.2)], (0, hy - 0.52, 1.83), (1, 0, 0), (0, 0.42, 1), HEAD, thick=0.045, rim_w=0.024, warp=lambda x, y: 0.9 * x * x)
        ball(p, w.eye_w, (0, hy - 0.505, 1.955), (0.1, 0.035, 0.07), HEAD, rings=6, sides=10)
        for q in (-1, 1):
            great_horn(p, w.horn, (0.4 * q, hy - 0.12, 1.92), (1 * q, -0.1, 0.15), 0.5, 0.085, HEAD, curl=(-0.3 * q, -0.3, 1.0), sides=8, n=7, bands=((0.1, w.gold, 1.2, 0.08),))
            plaque(p, w.red, w.rim, [(-0.07, 0.1), (0.07, 0.1), (0.06, -0.12), (0.0, -0.24), (-0.05, -0.12)], (0.375 * q, hy - 0.29, 1.6), (0.66 * -q, -0.75, 0), UP, HEAD, thick=0.035, rim_w=0.018)
    with k.on('head', 'matte') as p: p.loose = True; tuft_ring(p, w.fur, (0, hy, 1.24), UP, FRONT, 0.37, 0.43, 0.2, 13, HEAD, a0=-62, a1=62, flare=0.25)
    k.gem('head', w.eye_g, (0, hy - 0.535, 1.955), (0.05, 0.02, 0.055), HEAD)
    k.lames(3, 0.2, w.red, w.rim, sleeve=w.under); C = k.cap(w.red, w.rim, 0.32, h=0.72)
    with k.on('shoulders', 'matte', True, True) as p:
        sheet(p, w.tan, SHO, Sheet(Q + AX * 0.12, AX, FRONT, 0.22, 0.23, [(0.13, 0.42), (0.1, 0.78), (0.0, 1.06)], 0, 360), ns=12, rim=w.rim, rim_w=0.026, cap=0.145)
        for a, u, L in ((-55, 0.0, 0.34), (-10, 0.02, 0.44), (35, 0.02, 0.4), (-35, 0.14, 0.3), (20, 0.16, 0.36), (75, 0.12, 0.3)): t = math.radians(a); great_horn(p, w.horn, Q + V(0.24 * math.cos(t), 0.27 * math.sin(t), u), (math.cos(t), math.sin(t), 0.1 + u * 4), L, 0.065, SHO, curl=(-0.2, 0, 0.8), sides=7, n=6, bands=((0.1, w.rim, 1.25, 0.1),))
    F, G, B = trunk(k, w, m='matte', back=w.red, collar=w.red, belt=w.belt, h=0.09, skirt=[w.red, w.tan, w.red], L=0.23)
    with k.on('chest') as p:
        for q in (-1, 1):
            for i, z in enumerate((1.12, 1.04, 0.96)): great_horn(p, w.bone, G.at((60 - i * 4) * q, *G.row_at(z), 0.02), (-0.8 * q, -0.6, -0.25), 0.2, 0.034, CHEST, curl=(0, 0.5, 0.3), sides=6, n=4)
        for x in (-0.16, -0.08, 0, 0.08, 0.16): great_horn(p, w.bone, V(x, -0.345 + x * x * 1.2, 0.86), (0, -0.15, -1), 0.13 if x else 0.17, 0.03, SPINE, sides=6, n=3)
    badge(k, w, B, w.gold, m='matte'); k.gem('hands', w.ember_g, (0.6, 0, 1.107 + 0.155), (0.04, 0.045, 0.02), la(), True)
    limbs(k, w, m='matte', brac=w.red, thigh=w.red, knee=w.tan, greave=w.boot, toe=w.boot, cuff=w.boot, r=0.145, flare=1.42, bflare=1.45, kk=1.15); k.cape(w.cape)


# ═════════ Thunderheart: an eagle's head with a blue stone for an eye, carved wings for shoulders hung with beads, ribs laced over red ═════════
_tb, _tr, _tt = 0x8a5a3a, 0x8a2a20, 0x3aa8b8
@tier('druid6', glow=0x60d8ff, wood=framed(flow(rock(_tb, None, 1), 0xc8a078, n=2, seed=9, w=0.05, halo=0.0), 0x5a3a26, 0.05), feather=leaves(0x9a6a4c, 0xd8b898, 3, 6), pale=leaves(0xc8a088, 0xf0dcc8, 3, 5), wing=framed(scrolls(hide(0x6e3020, 2, 0.55, 1.2), 0xb07848, reps=1), 0x9a6a44, 0.09), rim=rolled(0x9a6a44), beak=worn(0x3a3034, 3, 0.55, 1.4), fur=pelt(0xd8c8b4, 4), rib=bone(0xe0ccac, 5), robe=flow(woven(0x7a4c34, 6, folds=5), 0x5a3422, n=2, seed=10, w=0.16, halo=0.0), hem=framed(studs(hide(0x4a4a3a, 7), _tt, n=9, y=0.5, r=0.2), 0x8a6a44, 0.12), front=framed(woven(_tr, 8, folds=2), 0x5a3422, 0.08), under=hide(0x5a2a1e, 9), glove=hide(0x5a3a28, 10), dark=DK, gem_g=bright(0x70e0ff), teal=worn(_tt, 11, 0.55, 1.3), breast=framed(woven(0x8e2e22, 12, folds=2), 0x8a5a3a, 0.06), belt=framed(hide(0x7a2a20, 13), 0x3a6a4a, 0.12), cape=cape_cloth(leaves(0x5a3424, 0x9a6a4c, 4, 6), 0x9a6a44, mark_leaf))
def thunderheart(k, w):
    hx, hy = k.hc
    with k.on('head', 'matte') as p:  # the eagle's brow and beak over the eyes, feathers laid back over the crown and rising behind
        S_ = k.HD(0.44, 0.5, [(2.13, 0.4, 0.05), (2.04, 0.76, 0.06), (1.92, 0.97, 0.06), (1.8, 1.06, 0.06)], -180, 180, keel=0.05); sheet(p, w.pale, HEAD, S_, ns=20, rim=w.rim, rim_w=0.026, cap=2.17)
        k.sides(p, w.feather, a=70, rim=w.rim); great_horn(p, w.beak, (0, hy - 0.46, 1.95), (0, -1, -0.15), 0.38, 0.125, HEAD, curl=(0, 0.35, -1.7), sides=9, n=8, squash=(0.75, 1.0), power=0.55, bands=((0.06, w.rim, 1.16, 0.07),))
        for q in (-1, 1):
            plaque(p, w.wood, w.rim, [(-0.12, -0.02), (0.13, -0.09), (0.16, 0.03), (0.04, 0.09), (-0.12, 0.07)], (0.25 * q, hy - 0.445, 1.95), (0.88 * q, 0.5, 0), (0, 0.3, 1), HEAD, thick=0.05, rim_w=0.018)
            for i, (a, z, L) in enumerate(((78, 1.95, 0.42), (96, 1.88, 0.5), (112, 1.78, 0.44), (92, 2.02, 0.4), (118, 1.94, 0.46))): t = math.radians(a); o = V(math.sin(t) * q, -math.cos(t), 0); blade_geo(p, w.feather if i % 2 else w.pale, V(0, hy, z) + V(o.x * 0.43, o.y * 0.46, 0), V(o.x * 0.55, o.y * 0.8 + 0.3, 0.62 + 0.1 * i), V(-o.y * q, o.x * q, 0.2), L, 0.14, t=0.03, bones=HEAD)
        for q in (-1, 1): [ball(p, w.teal, (0.4 * q, hy - 0.24, z), (0.034, 0.034, 0.034), HEAD, rings=4, sides=7) for z in (1.34, 1.26, 1.18)]
        tuft_ring(p, w.fur, (0, 0, 1.2), UP, FRONT, 0.33, 0.33, 0.16, 18, CHEST, flare=0.7)
    k.gem('head', w.gem_g, (-0.25, hy - 0.5, 1.93), (0.055, 0.03, 0.042), HEAD); k.gem('head', w.gem_g, (0.25, hy - 0.5, 1.93), (0.055, 0.03, 0.042), HEAD)
    k.lames(2, 0.19, w.wing, w.rim, sleeve=w.under); k.cap(w.wood, w.rim, 0.26)
    with k.on('shoulders', 'matte', True, True) as p:  # the wing: a carved board, long feathers of wood spread from it
        for a, L in ((74, 0.5), (58, 0.62), (43, 0.68), (28, 0.68), (13, 0.62)): d = V(math.cos(math.radians(a)), 0.06, math.sin(math.radians(a))).normalized(); s = V(0, -1, 0).cross(d) * -1; plaque(p, w.wing, w.rim, [(0.05, -0.06), (0.5 * L, -0.1), (0.86 * L, -0.09), (L, 0.0), (0.9 * L, 0.07), (0.5 * L, 0.08), (0.05, 0.05)], Q + V(-0.03, 0.08 + (a % 2) * 0.02, 0.05), d, s, SHO, thick=0.035, rim_w=0.016)
        plaque(p, w.wood, w.rim, [(-0.14, -0.06), (0.24, -0.1), (0.4, 0.04), (0.3, 0.16), (0.1, 0.26), (-0.1, 0.18)], Q + V(-0.02, -0.02, 0.08), (1, 0.15, 0), (0, 0.2, 1), SHO, thick=0.05, rim_w=0.024)
        for x, z in ((-0.08, -0.05), (0.03, -0.07), (0.14, -0.08), (0.25, -0.09)): spine_tube(p, w.rib, [Q + V(x, -0.27, z + 0.09), Q + V(x, -0.29, z - 0.02)], [0.01, 0.01], SHO, sides=4); ball(p, w.teal, Q + V(x, -0.29, z - 0.05), (0.034, 0.034, 0.04), SHO, rings=4, sides=7); blade_geo(p, w.pale, Q + V(x, -0.285, z - 0.08), V(0.1, -0.1, -1), V(1, 0, 0), 0.16, 0.05, t=0.015, bones=SHO)
    k.gem('shoulders', w.gem_g, Q + V(0.12, -0.085, 0.18), (0.045, 0.03, 0.05), SHO, True, True)
    F, G, B = trunk(k, w, m='matte', belt=w.belt, h=0.09, rows=((1.2, 0.8), (1.12, 0.96), (1.0, 1.04), (0.86, 1.0)))
    with k.on('chest') as p:
        for z in (1.02, 0.95, 0.88, 0.81):
            for q in (-1, 1): great_horn(p, w.rib, G.at(4 * q, *G.row_at(z), 0.03), (1 * q, -0.1, 0.25), 0.2, 0.026, SPINE, curl=(0, 0.9, -0.3), sides=6, n=5)
        for q in (-1, 1): plaque(p, w.wood, w.rim, [(-0.05, 0.12), (0.05, 0.12), (0.045, -0.1), (0, -0.18), (-0.045, -0.1)], G.at(30 * q, *G.row_at(1.06), 0.03), (1, 0.45 * q, 0), UP, CHEST, thick=0.03, rim_w=0.014)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.1), 0.04), (0.035, 0.024, 0.05), CHEST); badge(k, w, B, w.wood, m='matte')
    gown(k, w, w.robe, w.hem, front=w.front, fw=22, side=w.feather, sa=44, sw=13, brac=w.feather, back=w.wood, shoe=w.wood)
    k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.155), (0.04, 0.05, 0.02), la(), True)
    with k.on('chest') as p: [great_horn(p, w.rib, (0.03 * q, -0.4 - (0.62 - z) * 0.12, z), (1 * q, -0.1, 0.15), 0.1, 0.018, HIPS, curl=(0, 0.6, -0.3), sides=5, n=3) for z in (0.56, 0.5, 0.44) for q in (-1, 1)]
    k.cape(w.cape)


# ═════════ Tempest: a crown of violet spires as tall again as the head, crystals breaking from steel shoulders, a violet stole down a brown robe ═════════
_te, _ts, _tw = 0x9a6ac0, 0x9a98b8, 0x8a6a50
@tier('mage6', glow=0xe0b0ff, spire=framed(edge_line(worn(_te, 1, 0.7, 1.25), 0xd8b8f0, ((0.5, 0.02),)), 0xe0d0f0, 0.08), rim=rolled(0xa8a4c4), steel=framed(edged(worn(_ts, 2, 0.6, 1.2)), 0x6a6888, 0.05), robe=flow(woven(_tw, 3, folds=5), _ts, n=2, seed=14, w=0.05, halo=0.0), hem=framed(studs(woven(0x5a4a5a, 4), 0x70b0f0, n=7, y=0.5, r=0.18), _ts, 0.12), stole=framed(chevrons(woven(0x5a2a9a, 5, folds=1), (0x9a70d8,), n=3, w=0.08, slope=-1.2), _ts, 0.1), under=woven(0x5a4638, 6), glove=hide(0x4a3448, 7), dark=DK, crystal_g=fade(lambda u, v: hexc(0xb878f0)[None, None] * (0.6 + 0.5 * v), 0xffe8ff, 0.7), gem_g=bright(0x80c8ff), brown=framed(hide(0x7a5a42, 8), _ts, 0.07), breast=framed(woven(0x8a6c54, 9, folds=2), _ts, 0.05), copper=framed(worn(0xb0683a, 10, 0.6, 1.2), 0xe0a070, 0.1), cape=cape_cloth(woven(0x4a2a80, 11, folds=3), _ts, mark_diamonds))
def tempest(k, w):
    hx, hy = k.hc
    k.band(w.steel, w.rim, z=1.88, h=0.05)
    with k.on('head', 'metal') as p:
        for a, L, W in ((0, 0.34, 0.09), (38, 0.5, 0.085), (76, 0.8, 0.1), (112, 0.72, 0.1), (150, 0.92, 0.105)):  # the spires, tallest behind
            for q in ((1,) if a == 0 else (-1, 1)):
                t = math.radians(a); o = V(math.sin(t) * q, -math.cos(t), 0); s = V(1, 0.3 * q * math.sin(t), 0); plaque(p, w.spire, w.rim, [(-W, -0.03), (0, -0.1), (W, -0.03), (W * 0.85, L * 0.3), (W * 0.3, L * 0.6), (0, L), (-W * 0.3, L * 0.6), (-W * 0.85, L * 0.3)], V(0, hy, 1.9) + V(o.x * 0.46, o.y * 0.49, 0), s, V(o.x * 0.1, o.y * 0.1, 1), HEAD, thick=0.05, rim_w=0.018)
        for q in (-1, 1): plaque(p, w.steel, w.rim, [(-0.05, 0.1), (0.05, 0.1), (0.04, -0.16), (0, -0.28), (-0.04, -0.12)], (0.43 * q, hy - 0.2, 1.72), (0.45 * -q, -0.89, 0), UP, HEAD, thick=0.035, rim_w=0.016)
    k.gem('head', w.gem_g, (0, hy - 0.525, 1.93), (0.035, 0.022, 0.06), HEAD)
    k.mantle(w.steel, w.rim, a=32, rows=((1.3, 0.98), (1.18, 1.08), (1.06, 1.24)))
    k.lames(2, 0.2, w.brown, w.rim, sleeve=w.robe, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for r, z in ((0.34, 0.0), (0.27, 0.08)): sheet(p, w.steel, SHO, Sheet(Q + AX * z, AX, FRONT, r * 1.05, r, [(0.12, 0.42), (0.08, 0.76), (0.0, 1.04), (-0.05, 1.14)], 0, 360), ns=12, rim=w.rim, rim_w=0.028, cap=0.13)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, L, t, r in ((0.02, 0.05, 0.6, 0.12, 0.095), (0.14, 0.04, 0.46, 0.4, 0.08), (-0.04, -0.08, 0.34, 0.0, 0.065), (0.1, -0.1, 0.32, 0.35, 0.06), (0.2, 0.0, 0.32, 0.8, 0.06)): d = V(t, 0.02, 1).normalized(); b = Q + V(x, y, 0.1); spine_tube(p, w.crystal_g, [b, b + d * L * 0.45, b + d * L], [r * 0.75, r, 0.0], SHO, sides=5)
    k.gem('shoulders', w.gem_g, Q + V(0.12, -0.33, 0.0), (0.045, 0.02, 0.04), SHO, True, True)
    F, G, B = trunk(k, w, m='matte', back=w.brown, collar=w.steel, belt=w.copper, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.brown)
    k.hang(w.stole, w.rim, [(-0.075, 0), (0.075, 0), (0.07, 0.3), (0.0, 0.42), (-0.07, 0.3)], at=(0, -0.345, 1.15), tilt=0.05, bones=CHEST)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.06), 0.055), (0.05, 0.026, 0.075), CHEST); badge(k, w, B, w.copper, pts=CREST, r=(0.13, 0.07))
    gown(k, w, w.robe, w.hem, front=w.stole, fw=15, side=w.brown, sa=38, sw=11, brac=w.brown, back=w.steel, shoe=w.copper); k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.153), (0.03, 0.036, 0.018), la(), True); k.cape(w.cape)


# ═════════ Absolution: a midnight hood before a wheel of blue light, slabs carved with an old man's beard chained on the shoulders ═════════
_ab, _as, _ac = 0x34466e, 0xa8a4b0, 0x30a0f0
@tier('priest6', glow=0x4080ff, hood=woven(_ab, 1, folds=3), rim=rolled(0x8a90a4), navy=framed(woven(0x2e3e68, 2, folds=2), 0x7a8094, 0.05), slab=framed(worn(0x4a4e58, 3, 0.55, 1.3), 0x7e8494, 0.1), face=flow(worn(_as, 4, 0.55, 1.2), 0x6a6674, n=4, seed=15, w=0.12, halo=0.0, stretch=0.2), robe=woven(0x2a3a64, 5, folds=5), hem=framed(scrolls(woven(0x4a5268, 6), 0x8a94a8, reps=5), 0x8a90a4, 0.12), front=framed(edge_line(woven(0x32466e, 7, folds=1), _ac, ((0.12, 0.03),)), 0x8a90a4, 0.1), under=woven(0x222e50, 8), glove=hide(0x2a3654, 9), dark=DK, blue=framed(worn(0x2878c8, 10, 0.6, 1.3), 0x7a90b0, 0.08), gem_g=bright(0x60c0ff), ray_g=lambda u, v: hexc(0x3060ff)[None, None] * (1.1 - 0.5 * v), breast=framed(woven(0x364a78, 11, folds=2), 0x7a8094, 0.05), copper=framed(worn(0xa86a44, 12, 0.6, 1.2), 0xd89a70, 0.1), iron=worn(0x5a5660, 13, 0.5, 1.4), cape=cape_cloth(woven(0x28365e, 14, folds=3), 0x8a90a4, mark_sun))
def absolution(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.13, tip=(0, 0.12), deep=0.05, a=1.02, r=0.028); k.mantle(w.hood, w.rim, a=17)
    with k.on('head', 'metal') as p:  # a pale diadem on the hood's edge
        plaque(p, w.face, w.rim, [(0, -0.13), (0.09, -0.02), (0.22, -0.1), (0.2, 0.0), (0.09, 0.08), (0, 0.18), (-0.09, 0.08), (-0.2, 0.0), (-0.22, -0.1), (-0.09, -0.02)], (0, hy - 0.56, 1.96), (1, 0, 0), (0, 0.4, 1), HEAD, thick=0.035, rim_w=0.016, warp=lambda x, y: 1.6 * x * x)
    k.gem('head', w.gem_g, (0, hy - 0.58, 1.985), (0.035, 0.02, 0.055), HEAD)
    with k.on('head', 'glow') as p:  # the wheel behind
        c = V(0, hy + 0.42, 1.88); ring(p, w.ray_g, c, 0.6, 0.03, HEAD, n=25); ring(p, w.ray_g, c, 0.52, 0.012, HEAD, n=21, sides=4)
        for a in range(0, 360, 20): t = math.radians(a + 10); d = V(math.cos(t), 0, math.sin(t)); plaque(p, w.ray_g, w.ray_g, [(0, -0.022), (0.2 if a % 40 else 0.13, -0.008), (0.2 if a % 40 else 0.13, 0.008), (0, 0.022)], c + d * 0.61, d, V(-d.z, 0, d.x), HEAD, thick=0.01, rim_w=0.003, rim_h=0)
    k.lames(3, 0.19, w.navy, w.rim, sleeve=w.robe); k.cap(w.navy, w.rim, 0.25)
    F_ = out((1, -0.75, 0.12), (0.03, -0.02, 0.05))
    with k.on('shoulders', 'metal', True, True) as p:  # the slab, and the graven face on it: brow, nose, a beard in locks
        n = V(1, -0.75, 0.12).normalized(); X = (F_(1, 0, 0) - F_(0, 0, 0)); U = (F_(0, 0, 1) - F_(0, 0, 0))
        plaque(p, w.slab, w.rim, [(-0.2, -0.24), (0.2, -0.24), (0.24, 0.02), (0.21, 0.3), (0.1, 0.38), (-0.1, 0.38), (-0.21, 0.3), (-0.24, 0.02)], F_(0, 0.13, 0.05), X, U, SHO, thick=0.12, rim_w=0.034)
        plaque(p, w.face, w.face, [(-0.13, 0.24), (0.13, 0.24), (0.15, 0.08), (0.12, -0.02), (-0.12, -0.02), (-0.15, 0.08)], F_(0, 0.2, 0.05), X, U, SHO, thick=0.06, rim_w=0.03, rim_h=0.0)
        spine_tube(p, w.face, [F_(0, 0.27, 0.23), F_(0, 0.31, 0.13)], [0.026, 0.045], SHO, sides=6)
        for q in (-1, 1): spine_tube(p, w.face, [F_(0.02 * q, 0.27, 0.215), F_(0.08 * q, 0.275, 0.24), F_(0.14 * q, 0.24, 0.2)], [0.024, 0.034, 0.012], SHO, sides=5); ball(p, w.dark, F_(0.068 * q, 0.262, 0.185), (0.03, 0.03, 0.018), SHO, rings=4, sides=6)
        for x, L in ((-0.13, 0.26), (-0.065, 0.34), (0.0, 0.4), (0.065, 0.34), (0.13, 0.26)): great_horn(p, w.face, F_(x, 0.25, 0.09), -U + n * 0.25, L, 0.058, SHO, curl=(0.0, 0, -0.3), sides=7, n=6, power=0.6)
        chain(p, w.iron, F_(-0.24, 0.2, 0.27), F_(0.24, 0.2, 0.0), 0.05, 9, SHO, r=0.03)
    F, G, B = trunk(k, w, m='matte', back=w.navy, collar=w.navy, belt=w.copper, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.navy)
    with k.on('chest', 'metal') as p:
        plaque(p, w.blue, w.rim, [(-0.2, 0.05), (-0.2, -0.02), (-0.06, -0.05), (0, -0.09), (0.06, -0.05), (0.2, -0.02), (0.2, 0.05), (0, 0.065)], G.at(0, *G.row_at(1.06), 0.03), (1, 0, 0), UP, CHEST, thick=0.03, rim_w=0.016, warp=lambda x, y: 1.4 * x * x)
        for z in (0.93, 0.86, 0.79): ball(p, w.blue, G.at(0, *G.row_at(z), 0.02), (0.026, 0.016, 0.026), SPINE, rings=4, sides=8)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.06), 0.05), (0.03, 0.02, 0.04), CHEST); badge(k, w, B, w.copper, pts=CREST, r=(0.13, 0.07))
    gown(k, w, w.robe, w.hem, front=w.front, fw=20, side=w.navy, sa=42, sw=12, sleeve=w.navy, lining=w.dark, brac=w.navy, back=w.navy, shoe=w.copper)
    k.gem('chest', w.gem_g, (0, -0.47, 0.33), (0.045, 0.024, 0.07), HIPS); k.cape(w.cape)


# ═════════ Malefic: a horned demon's skull for a helm, wings of ember-veined hide behind burning shoulders, a robe catching fire at its hem ═════════
_mr, _mp, _mo = 0xa01c18, 0x4a1c3a, 0xff8a18
@tier('warlock6', glow=0xff8020, skull=lambda u, v: warm(hexc(0xd8a860), (0.5 + 0.6 * v) * (1 + (value(u, v, 9, 5, 5) - 0.5) * 0.4)), purple=framed(flow(worn(_mp, 1, 0.55, 1.3), 0xa03030, n=2, seed=16, w=0.07, halo=0.0), 0xc8641c, 0.06), rim=rolled(0xd8701c), horn=fade(ringed(0x6a2a44, 0x34142a, 10), 0xd8703a, 0.8, 0.3), wing=framed(flow(worn(0x6a1c30, 2, 0.55, 1.4), 0xff8a20, n=2, seed=17, w=0.07, halo=0.0, mirror=False), 0xd8701c, 0.06), robe=flames(woven(_mr, 3, folds=5), (0xf05018, 0xffa030), reps=5, h=0.4), hem=framed(spots(woven(0x7a1410, 4), 0xffb030, n=3, r=0.17, seed=9), 0xe87020, 0.12), front=framed(flow(woven(0x5a1428, 5, folds=2), _mo, n=2, seed=18, w=0.06, halo=0.0), 0xe87020, 0.09), under=woven(0x3a1020, 6), glove=hide(0x3a1826, 7), dark=DK, eye_g=lambda u, v: hexc(0xffb020)[None, None] * (0.8 + 0.5 * v), coal_g=bright(0xff5028), breast=framed(chevrons(worn(0xa02424, 8, 0.5, 1.25), (0xf07828, 0x4a1a2c), n=4, w=0.07, slope=-0.9), 0xc8641c, 0.05), gold=worn(0xe89a28, 9, 0.6, 1.2), belt=framed(worn(0x3e3a40, 10, 0.5, 1.3), 0x7a7078, 0.1), cape=cape_cloth(woven(0x5a1220, 11, folds=3), 0xe87020, mark_flame))
def malefic(k, w):
    hx, hy = k.hc
    with k.on('head', 'matte') as p:
        k.skullcap(p, w.purple, top=2.13, low=1.8); k.sides(p, w.purple, a=74, rim=w.rim)
        for q in (-1, 1): great_horn(p, w.horn, (0.3 * q, hy - 0.2, 1.98), (1 * q, -0.25, 0.05), 0.92, 0.15, HEAD, curl=(-0.45 * q, 0.2, 1.7), sides=10, n=10, power=0.6)
        B = k.HD(0.44, 0.51, [(2.04, 0.72, 0.04), (1.94, 0.97, 0.04), (1.83, 1.05, 0.03), (1.76, 1.03, 0.0)], -80, 80, keel=0.05); sheet(p, w.skull, HEAD, B, ns=12, thick=0.03)
        C_ = k.HD(0.44, 0.51, [(1.62, 1.03, 0.05), (1.52, 1.05, 0.06), (1.4, 0.94, 0.05), (1.3, 0.76, 0.02)], -74, 74, keel=0.05); sheet(p, w.skull, HEAD, C_, ns=12, thick=0.03)
        for q in (-1, 1):
            spine_tube(p, w.skull, [V(0.03 * q, hy - 0.57, 1.74), V(0.17 * q, hy - 0.52, 1.8), V(0.36 * q, hy - 0.34, 1.88)], [0.04, 0.05, 0.03], HEAD, sides=7)
            for i in range(5): x = 0.045 + i * 0.07; great_horn(p, w.skull, C_.at(8 * q + i * 13 * q, *C_.row_at(1.34), 0.012), (0, -0.2, -1), 0.17 if i != 2 else 0.24, 0.03, HEAD, sides=6, n=3)
        plaque(p, w.dark, w.dark, [(0, 0.07), (0.045, -0.04), (0.012, -0.02), (-0.012, -0.02), (-0.045, -0.04)], (0, hy - 0.595, 1.56), (1, 0, 0), UP, HEAD, thick=0.02, rim_w=0.002, rim_h=0)
        spine_tube(p, w.skull, [V(0, hy - 0.56, 1.78), V(0, hy - 0.58, 1.62)], [0.045, 0.03], HEAD, sides=6)
        for y, L in ((-0.3, 0.16), (-0.12, 0.2), (0.08, 0.2), (0.26, 0.16)): great_horn(p, w.horn, (0, hy + y, 2.09), (0, 0.3, 1), L, 0.045, HEAD, sides=6, n=3)
    k.inside(w.dark, a=78, rows=((1.88, 0.98), (1.6, 1.0), (1.2, 0.84))); eyes(k, w.coal_g, z=1.67, x=(0.09, 0.17, 0.26), r=0.045, up=0.05, y=0.5)
    k.lames(3, 0.2, w.purple, w.rim, sleeve=w.under, m='metal'); k.cap(w.purple, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the wing: three long fingers with hide slung between, scalloped below
        plaque(p, w.wing, w.rim, [(-0.05, -0.06), (0.16, -0.12), (0.3, 0.0), (0.46, -0.1), (0.52, 0.12), (0.74, 0.08), (0.7, 0.34), (0.62, 0.6), (0.42, 0.5), (0.2, 0.42), (0.02, 0.3)], Q + V(0.0, 0.18, 0.06), (1, 0.2, 0), UP, SHO, thick=0.045, rim_w=0.03)
        for a, L in ((48, 0.86), (26, 0.76), (4, 0.56)): t = math.radians(a); great_horn(p, w.horn, Q + V(0.0, 0.15, 0.08), (math.cos(t), 0.2, math.sin(t)), L, 0.045, SHO, curl=(0, 0, 0.25), sides=6, n=6, power=0.4)
        for x, z, r in ((-0.03, 0.1, 0.075), (0.1, -0.02, 0.095)): ball(p, w.gold, Q + V(x, -0.29, z), (r, 0.05, r * 0.9), SHO, rings=5, sides=9)
    for x, z, r in ((-0.03, 0.1, 0.045), (0.1, -0.02, 0.06)): k.gem('shoulders', w.eye_g, Q + V(x, -0.325, z), (r, 0.034, r * 0.9), SHO, True, True)
    F, G, B = trunk(k, w, m='metal', back=w.purple, collar=w.purple, belt=w.belt, h=0.1, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.purple)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): [great_horn(p, w.gold, G.at(6 * q, *G.row_at(z), 0.02), (1 * q, -0.15, 0.5), 0.2, 0.024, SPINE, curl=(0, 0.6, -0.2), sides=5, n=4) for z in (1.03, 0.94, 0.85)]
    for z, r in ((1.09, 0.035), (0.99, 0.026), (0.9, 0.022)): k.gem('chest', w.eye_g, G.at(0, *G.row_at(z), 0.045), (r, 0.02, r), CHEST)
    badge(k, w, B, w.belt, pts=CREST, r=(0.12, 0.08)); gown(k, w, w.robe, w.hem, front=w.front, fw=18, brac=w.purple, back=w.purple, hem_h=0.13, shoe=w.dark, m='metal')
    k.gem('hands', w.eye_g, (0.6, 0, 1.107 + 0.155), (0.04, 0.045, 0.02), la(), True); k.gem('chest', w.eye_g, (-0.05, -0.445, 0.53), (0.026, 0.02, 0.05), HIPS); k.gem('chest', w.eye_g, (0.05, -0.445, 0.53), (0.026, 0.02, 0.05), HIPS); k.cape(w.cape)


# ═════════ Skyshatter: slate horns and fur, a blue scarf over the mouth, dark tusks standing round blue orbs, a snarling face on the breast ═════════
_sk, _sb, _so = 0x4c5a78, 0x2c3aa0, 0x40c8ff
@tier('shaman6', glow=0x50d0ff, slate=framed(edged(worn(_sk, 1, 0.55, 1.25)), 0x7e8ca8, 0.05), black=framed(worn(0x343a48, 2, 0.55, 1.35), 0x5e6a80, 0.06), rim=rolled(0x74829c), tusk=fade(worn(0x3a4250, 3, 0.55, 1.4), 0x8a96ac, 0.8, 0.3), blue=woven(_sb, 4, folds=3), fur=pelt(0x8e8a80, 5), robe=flow(woven(0x26327e, 6, folds=4), 0x3a90e0, n=2, seed=19, w=0.06, halo=0.0), hem=framed(hide(0x4a4a52, 7), 0x7e8ca8, 0.12), front=framed(scales(0x3a4660, 0x6a7a9a, 6, 8), 0x7e8ca8, 0.08), under=hide(0x262e52, 8), glove=hide(0x3a3e60, 9), dark=DK, orb_g=lambda u, v: hexc(0x30b8f8)[None, None] * (0.75 + 0.55 * v), eye_g=bright(0x90e8ff), breast=framed(worn(0x3e4658, 10, 0.55, 1.3), 0x6a7890, 0.05), copper=framed(worn(0xa0582c, 11, 0.6, 1.2), 0xd08850, 0.1), tooth=bone(0xd8dce4, 12), cape=cape_cloth(woven(0x222c70, 13, folds=3), 0x7e8ca8, mark_key))
def skyshatter(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.slate, w.rim, cheek=w.slate, dark=w.dark, brow=w.black, open_=40, keel=0.08); eyes(k, w.eye_g, r=0.036)
    with k.on('head', 'matte') as p:  # the scarf, wound over nose and mouth and falling to the breast
        s = k.HD(0.43, 0.49, [(1.62, 1.0, 0.07), (1.48, 1.04, 0.08), (1.34, 0.98, 0.05), (1.2, 0.9, 0.03)], -50, 50, keel=0.05); sheet(p, w.blue, HEAD, s, ns=10); plaque(p, w.blue, w.blue, [(-0.14, 0.05), (0.14, 0.05), (0.1, -0.2), (0, -0.34), (-0.1, -0.2)], (0, hy - 0.46, 1.24), (1, 0, 0), (0, -0.1, 1), HEAD, thick=0.03, rim_w=0.01, rim_h=0)
    with k.on('head', 'metal') as p:
        for q in (-1, 1): great_horn(p, w.tusk, (0.26 * q, hy - 0.2, 2.0), (0.9 * q, -0.1, 0.5), 0.42, 0.065, HEAD, curl=(-1.1 * q, 0, 1.0), sides=7, n=7); great_horn(p, w.tusk, (0.09 * q, hy - 0.36, 2.02), (0.5 * q, -0.1, 1), 0.24, 0.04, HEAD, curl=(-0.5 * q, 0, 0.3), sides=6, n=4)
        diamond(p, w.black, w.rim, (0, hy - 0.57, 1.9), (0, -1, 0.15), UP, 0.075, 0.12, HEAD)
    k.lames(3, 0.2, w.slate, w.rim, sleeve=w.under, m='metal'); k.cap(w.black, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the tusk by the neck, a lesser one behind, a cradle for the orb
        great_horn(p, w.tusk, Q + V(0.04, 0.1, 0.06), (0.35, 0.05, 1), 0.95, 0.12, SHO, curl=(-0.5, 0, 0.5), sides=7, n=9, squash=(1.0, 0.6), power=0.6)
        great_horn(p, w.tusk, Q + V(0.2, 0.12, 0.04), (0.9, 0.1, 0.5), 0.5, 0.08, SHO, curl=(-0.7, 0, 0.9), sides=7, n=7); ring(p, w.rim, Q + V(0.08, -0.2, 0.13), 0.155, 0.032, SHO, X=(1, 0.15, 0), Y=(0, 0.25, 1))
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q - AX * 0.06, AX, FRONT, 0.31, 0.32, 0.2, 20, SHO, flare=0.6)
    k.gem('shoulders', w.orb_g, Q + V(0.08, -0.17, 0.13), (0.14, 0.13, 0.14), SHO, True, True, rings=8, sides=14)
    F, G, B = trunk(k, w, waist=w.slate, wrim=w.rim, collar=w.slate, belt=w.copper, h=0.1)
    with k.on('chest', 'matte') as p: tuft_ring(p, w.fur, (0, 0, 1.21), UP, FRONT, 0.3, 0.3, 0.14, 18, CHEST, flare=0.8); tuft_ring(p, w.fur, (0, 0, 0.63), UP, FRONT, 0.33, 0.33, 0.13, 22, HIPS, flare=0.35)
    with k.on('chest', 'metal') as p:  # the face: heavy brows, a snout, tusks up from a snarl
        for q in (-1, 1): spine_tube(p, w.slate, [G.at(3 * q, *G.row_at(1.0), 0.05), G.at(16 * q, *G.row_at(1.04), 0.05), G.at(34 * q, *G.row_at(1.08), 0.02)], [0.03, 0.038, 0.012], CHEST, sides=6); great_horn(p, w.tooth, G.at(10 * q, *G.row_at(0.83), 0.04), (0.2 * q, -0.3, 1), 0.12, 0.022, SPINE, sides=6, n=4)
        plaque(p, w.slate, w.rim, [(-0.05, 0.08), (0.05, 0.08), (0.09, -0.06), (0, -0.1), (-0.09, -0.06)], G.at(0, *G.row_at(0.95), 0.05), (1, 0, 0), UP, CHEST, thick=0.05, rim_w=0.014); spine_tube(p, w.dark, [G.at(-20, *G.row_at(0.86), 0.01), G.at(0, *G.row_at(0.83), 0.02), G.at(20, *G.row_at(0.86), 0.01)], [0.012, 0.035, 0.012], SPINE, sides=6)
    for q in (-1, 1): k.gem('chest', w.orb_g, G.at(15 * q, *G.row_at(1.0), 0.035), (0.042, 0.022, 0.026), CHEST)
    k.gem('chest', w.orb_g, G.at(0, *G.row_at(1.12), 0.04), (0.07, 0.03, 0.05), CHEST); badge(k, w, B, w.copper, pts=CREST, r=(0.13, 0.08))
    gown(k, w, w.robe, w.hem, front=w.front, fw=22, side=w.black, sa=42, sw=11, brac=w.slate, back=w.slate, m='metal', shoe=w.slate); k.gem('chest', w.orb_g, (0, -0.465, 0.38), (0.065, 0.024, 0.045), HIPS); k.gem('hands', w.orb_g, (0.6, 0, 1.107 + 0.158), (0.05, 0.05, 0.024), la(), True); k.cape(w.cape)
