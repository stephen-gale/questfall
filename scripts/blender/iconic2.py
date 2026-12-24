# The bosses' own shoulders and chests with a model each (iconic.py has the helms, and says how they're built).
from iconic import *
SETS = {}; piece = register(SETS)


# ═════════ Shoulders ═════════
def base(k, w, r=0.22, n=3, m='matte', plate=None, rim=None):
    """What every shoulder stands on: the sleeve, lames down the arm."""
    k.lames(n, 0.19 if r < 0.24 else 0.2, plate or w.plate, rim or w.rim, sleeve=w.under, m=m)
def pad(k, w, sw, rim, dx=0.0, r=0.24, h=0.0, tilt=0.42, m='matte', rows=None, cap=0.17, ns=16, rim_w=0.03):
    """One of a shoulder's lapping plates, dx along it, standing h over it, leaning out by tilt. Returns its Sheet."""
    ax = V(tilt, 0, 1).normalized(); s = Sheet(Q + V(dx, 0, h), ax, FRONT, r, r * 1.05, rows or [(0.12, 0.5), (0.08, 0.8), (0.0, 1.02), (-0.06, 1.1)], 0, 360)
    with k.on('shoulders', m, True, True) as p: sheet(p, sw, SHO, s, ns=ns, rim=rim, rim_w=rim_w, rim_h=0.016, cap=cap)
    return s


@piece('plate_herrods_shoulder', plate=worn(0x7e2018, 1, 0.55, 1.25), rim=rolled(0xc89a3c), under=worn(0x3a2420, 2), spike=fade(worn(0xb4b0ac, 3), 0xf4f0ea, 0.4), band=framed(worn(0x5a1610, 4, 0.6, 1.3), 0xc89a3c, 0.1), stud=worn(0xd0ccc4, 5))
def herod(k, w):  # a great slab of dark red in gold lines, three thick white spikes driven through it, one over the next
    base(k, w, 0.26, m='metal')
    S = pad(k, w, w.plate, w.rim, r=0.31, h=0.02, m='metal', ns=8, rows=[(0.2, 0.55), (0.17, 0.85), (0.02, 1.03), (-0.12, 1.08)], cap=0.215, rim_w=0.04)
    with k.on('shoulders', 'metal', True, True) as p:
        sheet(p, w.band, SHO, Sheet(S.c, S.za, FRONT, 0.315, 0.33, [(0.125, 0.96), (0.055, 1.03)], 0, 360), ns=8, thick=0.02)
        sheet(p, w.plate, SHO, Sheet(Q + V(0.09, 0, -0.1), V(0.75, 0, 1), FRONT, 0.27, 0.3, [(0.04, 1.0), (-0.1, 1.07)], 10, 170), ns=6, rim=w.rim, rim_w=0.035)
        for y, x, z, L in ((-0.2, 0.17, 0.11, 0.34), (0.03, 0.26, 0.09, 0.42), (0.24, 0.15, 0.12, 0.34)): great_horn(p, w.spike, Q + V(x, y, z), (0.8, y * 1.6, 0.42), L, 0.085, SHO, curl=(0.1, 0, 0.25), sides=7, n=5, power=0.9)
        for a in (0, 45, 90, 135, 180): ball(p, w.stud, S.at(a, *S.row_at(-0.03), 0.012), 0.03, SHO, rings=4, sides=7)


@piece('plate_burdened_shoulderplates', plate=worn(0x3a2c28, 1, 0.55, 1.35), rim=rolled(0x8a6a4c), under=worn(0x2a2022, 2), horn=ringed(0x54484c, 0x241c20, 8), fur=pelt(0x5c4a50, 3), spike=fade(worn(0x6a5a54, 4), 0xc8b8a8, 0.6), buckle=worn(0xb08a48, 5))
def burdened(k, w):  # dark hide-bound plates heaped one on another, spikes along their backs, a thick horn hooked down over the arm, fur beneath
    base(k, w, m='metal')
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q + V(0.06, 0, -0.05), AX, FRONT, 0.25, 0.27, 0.2, 18, SHO, flare=0.45)
    for i, (dx, r, h) in enumerate(((0.09, 0.27, -0.03), (0.02, 0.25, 0.05), (-0.06, 0.21, 0.13))): S = pad(k, w, w.plate, w.rim, dx, r, h, m='metal', ns=12)
    with k.on('shoulders', 'metal', True, True) as p:
        for y in (-0.2, 0.2): great_horn(p, w.horn, Q + V(0.2, y * 0.9, 0.06), (1, y * 1.5, 0.35), 0.52, 0.085, SHO, curl=(-0.5, 0, -2.2), n=8, sides=8, power=0.7, bands=((0.1, w.buckle, 1.12, 0.1),))
        for y, x, z, L in ((-0.12, 0.0, 0.2, 0.24), (0.04, 0.02, 0.23, 0.3), (0.18, 0.0, 0.19, 0.24), (0.0, 0.2, 0.12, 0.22)): great_horn(p, w.spike, Q + V(x, y, z), (0.45, y, 1), L, 0.045, SHO, curl=(0.3, 0, 0), sides=5, n=3)
        plaque(p, w.buckle, w.rim, [(-0.05, -0.05), (0.05, -0.05), (0.05, 0.05), (-0.05, 0.05)], Q + V(0.02, -0.29, 0.03), (1, 0.1, 0), (0, 0.4, 1), SHO, thick=0.025, rim_w=0.018)


@piece('plate_pauldrons_of_the_justice_seeker', plate=framed(worn(0xd4d4e0, 1, 0.55, 1.12), 0xa88850, 0.04), rim=rolled(0xd8b468), under=worn(0x6a6a78, 2), inner=worn(0x8e90a4, 3, 0.55, 1.15))
def justice(k, w):  # bright silver edged in gold: broad plates sloping down to points past the arm, one over the next, a ridge down each
    base(k, w, m='metal'); pad(k, w, w.inner, w.rim, 0.0, 0.25, 0.04, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for i, (z, L, y, u) in enumerate(((-0.05, 0.27, 0.0, -0.85), (0.03, 0.32, 0.01, -0.6), (0.11, 0.3, 0.02, -0.35))):
            for q in (-1, 1): plaque(p, w.plate, w.rim, [(-0.2, 0.0), (-0.2, 0.24), (0.04, 0.31), (L * 0.75, 0.2), (L + 0.05, 0.0)], Q + V(-0.03 + 0.02 * i, y, z + 0.07), V(1, 0, u), V(0, q, -0.55), SHO, thick=0.03, rim_w=0.026)
            spine_tube(p, w.rim, [Q + V(-0.24 + 0.02 * i, y, z + 0.08 - 0.2 * u), Q + V(0.1, y, z + 0.09 + 0.1 * u), Q + V(L + 0.02 * i, y, z + 0.07 + L * u)], [0.02, 0.026, 0.0], SHO, sides=6)


@piece('mail_black_brood_pauldrons', plate=worn(0x7c7e8c, 1, 0.45, 1.25), rim=rolled(0xb4b6c2), under=rings(0x4a4a54), dark=worn(0x3a3a46, 2, 0.5, 1.3))
def black_brood(k, w):  # blocks of bare steel: a tall square slab up by the neck, flared plates like an anvil's horn out over the arm
    base(k, w, m='metal'); pad(k, w, w.dark, w.rim, 0.02, 0.25, 0.0, m='metal', ns=8)
    with k.on('shoulders', 'metal', True, True) as p:
        for y, t in ((-0.17, 1.0), (0.17, 0.95)): plaque(p, w.plate, w.rim, [(-0.17, -0.08), (0.12, -0.08), (0.2, 0.1), (0.24, 0.42 * t), (0.05, 0.38 * t), (-0.17, 0.42 * t)], Q + V(-0.05, y, 0.07), (1, 0, 0), (0, y * 0.5, 1), SHO, thick=0.06, rim_w=0.022)
        plaque(p, w.plate, w.plate, [(-0.17, -0.08), (0.17, -0.08), (0.2, 0.4), (-0.2, 0.4)], Q + V(0.16, 0, 0.07), (0, 1, 0), (0.2, 0, 1), SHO, thick=0.05, rim_w=0.02)
        plaque(p, w.plate, w.plate, [(-0.17, -0.08), (0.17, -0.08), (0.2, 0.4), (-0.2, 0.4)], Q + V(-0.2, 0, 0.07), (0, 1, 0), (0.0, 0, 1), SHO, thick=0.05, rim_w=0.02)
        for i, (z, L, u) in enumerate(((0.03, 0.42, 0.75), (-0.07, 0.36, 0.45))):
            plaque(p, w.plate, w.rim, [(-0.05, -0.27), (L * 0.6, -0.26), (L, -0.17), (L * 1.06, 0), (L, 0.17), (L * 0.6, 0.26), (-0.05, 0.27)], Q + V(0.1, 0, z), V(1, 0, u), V(0, 1, 0), SHO, thick=0.055, rim_w=0.024, warp=lambda x, y: -0.5 * y * y)


@piece('mail_dragon_quake_shoulderguards', glow=0xe030d0, plate=scales(0xb02414, 0xf07030, 7, 6), rim=rolled(0xe89a30), under=rings(0x6a4a34), bone=worn(0xe08a34, 2, 0.65, 1.25), horn=ringed(0xf0a848, 0xa0501c, 9), eye_g=bright(0xf050e0), tooth=worn(0xf4e0a8, 3, 0.8, 1.2))
def dragon_quake(k, w):  # red scale under a dragon's bones: its head bites outward, a claw grips the plate, a long ridged horn curves up beside the wearer's head
    base(k, w); pad(k, w, w.plate, w.rim, 0.0, 0.29, 0.02, rows=[(0.17, 0.5), (0.13, 0.82), (0.0, 1.03), (-0.14, 1.12)], cap=0.2, ns=8, rim_w=0.04)
    beast(k, 'shoulders', Q + V(0.13, -0.1, 0.13), (0.85, -0.5, -0.12), UP, 0.95, w.bone, w.bone, w.eye_g, w.tooth, None, SHO, snout=0.75, open_=0.6, teeth=4, horns=(((0.6, 0.5, 0.9), 0.35, 0.05, (0, 0.8, 0), w.horn),))
    with k.on('shoulders', 'matte', True, True) as p:
        great_horn(p, w.horn, Q + V(0.02, 0.04, 0.16), (0.35, 0.05, 1), 0.85, 0.085, SHO, curl=(-0.75, -0.1, 0.5), n=9, sides=8, power=0.8)
        for i, y in enumerate((-0.3, -0.24, -0.16)): spine_tube(p, w.bone, [Q + V(0.1 - 0.13 * i, y * 0.6, 0.17), Q + V(0.1 - 0.14 * i, y - 0.06, 0.08), Q + V(0.09 - 0.15 * i, y - 0.09, -0.06), Q + V(0.07 - 0.15 * i, y - 0.05, -0.15)], [0.04, 0.034, 0.028, 0.0], SHO, sides=6)


@piece('mail_upstanding_spaulders', plate=lattice(worn(0x7a5c40, 1, 0.55, 1.2), 0x3a281c, nx=6, ny=4, w=0.05), rim=rolled(0xa08058), under=hide(0x3a2c22, 2), fur=pelt(0xb0a088, 3), spike=worn(0x5e564e, 4, 0.6, 1.4), stud=worn(0xb8a078, 5))
def upstanding(k, w):  # a dome of laced leather blocks, a riveted crest of blunt spikes along the top, a pale fleece showing under it
    base(k, w)
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q + V(0.04, 0, -0.06), AX, FRONT, 0.27, 0.29, 0.17, 22, SHO, flare=0.55)
    S = pad(k, w, w.plate, w.rim, 0.0, 0.3, 0.02, rows=[(0.25, 0.42), (0.2, 0.7), (0.08, 0.96), (-0.1, 1.05)], cap=0.28, ns=18, rim_w=0.04)
    with k.on('shoulders', 'metal', True, True) as p:
        for i in range(5): a = math.radians(-62 + 31 * i); great_horn(p, w.spike, Q + V(0.03, 0.3 * math.sin(a), 0.0 + 0.29 * math.cos(a)), (0.25, math.sin(a), math.cos(a)), 0.17 + 0.05 * (i == 2), 0.065, SHO, sides=6, n=3, power=0.8)
        for a in range(0, 360, 30): ball(p, w.stud, S.at(a, *S.row_at(-0.045), 0.012), 0.022, SHO, rings=4, sides=6)


@piece('leather_mantle_of_wicked_revenge', plate=flow(worn(0x3e5a74, 1, 0.55, 1.2), 0x9ac0d8, n=2, seed=6, w=0.07, halo=0.0), rim=rolled(0xa8c4d4), under=hide(0x26323e, 2), blade=fade(worn(0x3c7098, 3), 0xb8dcf0, 0.55))
def wicked(k, w):  # ice-pale blades swept up and out in a ragged fan from a blue-grey cap
    base(k, w); pad(k, w, w.plate, w.rim, 0.0, 0.26, 0.02)
    with k.on('shoulders', 'matte', True, True) as p:
        fan(p, w.blade, w.rim, Q + V(-0.04, 0.02, 0.08), ((88, 0.52), (66, 0.64), (45, 0.56), (24, 0.48), (3, 0.36)), 0.055, SHO, back=0.12, step=(0.012, -0.03, 0), rim_w=0.01)
        for y in (-0.2, 0.17): blade(p, w.blade, w.rim, Q + V(0.05, y, 0.06), 42, 0.34, 0.07, SHO, y=y * 1.6, rim_w=0.012)


@piece('leather_bladed_shoulderpads_of_the_merciless', plate=flow(worn(0x2e2a2e, 1, 0.6, 1.3), 0xa8a4ac, n=2, seed=9, w=0.06, halo=0.0, stretch=1.8), rim=rolled(0x5a2a2a), under=hide(0x241c20, 2), blade=fade(worn(0x4a1c1c, 3, 0.55, 1.4), 0x8a4a44, 0.6))
def merciless(k, w):  # a broad dark wedge traced in silver, sharp as a roof out over the arm, two tall blades standing up beside the head
    base(k, w); pad(k, w, w.plate, w.rim, -0.02, 0.24, 0.0)
    with k.on('shoulders', 'matte', True, True) as p:
        for q in (-1, 1): plaque(p, w.plate, w.rim, [(-0.22, 0.0), (-0.24, 0.26), (0.12, 0.34), (0.6, 0.2), (0.7, 0.0)], Q + V(-0.02, 0, 0.2), V(1, 0, -0.42), V(0, q, -0.6), SHO, thick=0.035, rim_w=0.028)
        for x, y, d, L, c in ((-0.12, -0.02, (0.02, 0, 1), 0.95, (0.35, 0, 0)), (0.12, 0.0, (0.35, 0, 1), 0.6, (0.4, 0, 0))): great_horn(p, w.blade, Q + V(x, y, 0.06), d, L, 0.15, SHO, curl=c, sides=6, n=6, power=0.8, squash=(1.0, 0.4))


@piece('cloth_bloodmage_mantle', glow=0xff3040, plate=worn(0x4a3850, 1, 0.55, 1.25), rim=rolled(0xa08098), under=woven(0x34222e, 2), blood=framed(worn(0x8e1c2c, 3, 0.55, 1.3), 0xc08090, 0.08), spike=fade(worn(0x6a5470, 4), 0xc8a8b8, 0.5), gem_g=bright(0xff3a48))
def bloodmage(k, w):  # dusky violet plates lapped down the arm, crimson set in each, hooked points raking out of the lowest
    base(k, w); D = [pad(k, w, w.plate if i != 1 else w.blood, w.rim, dx, r, h) for i, (dx, r, h) in enumerate(((0.12, 0.26, -0.05), (0.04, 0.25, 0.03), (-0.05, 0.21, 0.1)))]
    with k.on('shoulders', 'matte', True, True) as p:
        for y, z, L in ((-0.22, -0.04, 0.24), (-0.08, 0.0, 0.32), (0.08, 0.0, 0.32), (0.22, -0.04, 0.24)): great_horn(p, w.spike, Q + V(0.28, y, z), (1, y * 1.6, -0.15), L, 0.05, SHO, curl=(0, 0, 0.9), sides=6, n=5)
        plaque(p, w.blood, w.rim, [(0, -0.1), (0.07, 0), (0, 0.13), (-0.07, 0)], Q + V(0.0, -0.265, 0.05), (1, 0, 0), (0, 0.3, 1), SHO, thick=0.03, rim_w=0.018)
    k.gem('shoulders', w.gem_g, Q + V(0.0, -0.295, 0.055), (0.03, 0.018, 0.045), SHO, True, True)


@piece('cloth_soulstealer_mantle', plate=worn(0x26262c, 1, 0.6, 1.4), rim=rolled(0xc8c8d0), under=woven(0x1e1e26, 2), blade=framed(worn(0x2c2c34, 3, 0.6, 1.4), 0x8a8a96, 0.08), skull=worn(0xd4d0c4, 4, 0.8, 1.2), dark=DK)
def soulstealer(k, w):  # black petals edged in silver, opening up and out one behind another
    base(k, w); pad(k, w, w.plate, w.rim, 0.0, 0.25, 0.02)
    with k.on('shoulders', 'matte', True, True) as p:
        fan(p, w.blade, w.rim, Q + V(-0.02, -0.08, 0.05), ((78, 0.32), (52, 0.4), (27, 0.42), (2, 0.38), (-22, 0.28)), 0.1, SHO, back=-0.12, step=(0.0, 0.012, 0), rim_w=0.022)
        fan(p, w.blade, w.rim, Q + V(-0.02, 0.12, 0.05), ((70, 0.36), (42, 0.44), (14, 0.42)), 0.11, SHO, back=0.25, step=(0.0, 0.012, 0), rim_w=0.022)


@piece('cloth_mantle_of_tattered_feathers', glow=0xff60c0, plate=worn(0x6e6a4c, 1, 0.55, 1.25), rim=rolled(0xa8a27c), under=woven(0x4a3a40, 2), silk=flow(worn(0xa86a80, 3, 0.6, 1.2), 0xd8a0b4, n=3, seed=2, w=0.06), spike=fade(worn(0x7a7654, 4), 0xc8c49c, 0.5), feather=fade(pelt(0x54402e, 5), 0xa89070, 0.4), gem_g=bright(0xff70c8))
def tattered(k, w):  # an olive frame of talons over rose silk, a pink stone by the neck, worn feathers hanging from under it
    base(k, w, plate=w.silk)
    with k.on('shoulders', 'matte', True, True) as p:
        for a in range(-20, 201, 20): t = math.radians(a); d = V(math.sin(t), -math.cos(t), 0); blade_geo(p, w.feather, Q + V(0.02, 0, -0.03) + d * 0.24, V(d.x * 0.6, d.y * 0.6, -1), V(-d.y, d.x, 0), 0.26 + 0.05 * (a % 40 == 0), 0.11, t=0.025, bones=SHO)
    S = pad(k, w, w.silk, w.rim, 0.0, 0.28, 0.02, cap=0.18)
    with k.on('shoulders', 'metal', True, True) as p:
        for a in (0, 45, 90, 135, 180): great_horn(p, w.spike, S.at(a, *S.row_at(0.075), 0.02), S.at(a, *S.row_at(-0.05)) - S.at(a, *S.row_at(0.07)) + V(0, 0, 0.03), 0.34, 0.042, SHO, curl=(0.5 * math.sin(math.radians(a)), -0.5 * math.cos(math.radians(a)), 0.9), sides=6, n=6, squash=(1, 0.6))
        sheet(p, w.plate, SHO, Sheet(S.c, S.za, FRONT, 0.28, 0.294, [(0.13, 0.55), (0.075, 0.9)], 0, 360), ns=16, thick=0.03, rim=w.rim, rim_w=0.02)
    k.gem('shoulders', w.gem_g, Q + V(-0.1, -0.2, 0.15), (0.032, 0.02, 0.032), SHO, True, True, rings=5, sides=8)


# ═════════ Chests ═════════
def ribs(k, bone, spine, rim, m='metal', n=5, z=1.12, step=0.068, sternum=True):
    """Ribs closed round the breast from a spine of bone down the front."""
    G = k.BD(0.3, 0.31, [(1.2, 0.84), (1.1, 1.0), (0.95, 1.05), (0.78, 0.98)], -90, 90)
    with k.on('chest', m) as p:
        for i in range(n):
            zz = z - step * i; w_ = CHEST if zz > 0.95 else SPINE
            for q in (-1, 1): spine_tube(p, bone, [G.at(a * q, *G.row_at(zz + 0.025 * math.sin(math.radians(a * 1.7)) - 0.0004 * a), 0.02) for a in (4, 20, 40, 60, 82)], [0.022, 0.03, 0.029, 0.024, 0.014], w_, sides=6)
        if sternum:
            for i in range(n + 1): zz = z + 0.03 - step * i; ball(p, spine, G.at(0, *G.row_at(zz), 0.03), (0.036, 0.024, 0.032), CHEST if zz > 0.95 else SPINE, rings=4, sides=7)
    return G


@piece('plate_plated_abomination_ribcage', plate=worn(0x4a4a54, 1, 0.55, 1.2), rim=rolled(0x8a8c98), breast=rings(0x3c3c48), under=rings(0x2e2e38), rib=worn(0xb4b6c0, 2, 0.55, 1.2), spike=fade(worn(0x9a9ca6, 3), 0xf0f0f4, 0.5), strap=worn(0x8a6a3c, 4), cape=cape_cloth(woven(0x26262e, 5, folds=3), 0x5a5a66))
def ribcage(k, w):  # a rib cage of steel bolted over black mail, spiked straps across its shoulders
    k.body(w.under); k.breast(w.breast, w.plate, w.rim, m='metal'); G = ribs(k, w.rib, w.rib, w.rim, n=5); k.waist(w.plate, w.rim, 3, m='metal'); k.tassets([w.plate, w.under, w.plate], w.rim, m='metal'); k.cape(w.cape)
    with k.on('chest', 'metal', True) as p:
        spine_tube(p, w.strap, [(0.13, -0.26, 1.13), (0.15, -0.17, 1.24), (0.16, 0.0, 1.27), (0.15, 0.15, 1.2)], [0.04, 0.045, 0.045, 0.03], CHEST, sides=6, squash=(1.3, 0.6))
        for y, z in ((-0.2, 1.21), (-0.08, 1.275), (0.05, 1.28)): great_horn(p, w.spike, (0.155, y, z), (0.1, y * 1.5, 1), 0.13, 0.03, CHEST, sides=5, n=2)


@piece('plate_breastplate_of_undeath', glow=0xff7a20, plate=worn(0x34343c, 1, 0.55, 1.3), rim=rolled(0x6a6a74), breast=framed(worn(0x86182c, 2, 0.5, 1.3), 0x3a0c14, 0.05), pale=worn(0xd4c8bc, 3, 0.6, 1.1), under=worn(0x202028, 4), strap=framed(hide(0x5e4430, 5), 0x3a281a, 0.1), ring_g=bright(0xff8a2a), stud=worn(0xc8a060, 6), cape=cape_cloth(woven(0x221c26, 7, folds=3), 0x86182c))
def undeath(k, w):  # blood-red cups over a pale plated belly, two straps crossed on a ring that burns like a coal
    k.body(w.under); F = k.breast(w.pale, w.plate, w.rim, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1):
            sheet(p, w.breast, CHEST, k.BD(0.3, 0.31, [(1.18, 0.86), (1.1, 1.05), (1.0, 1.1), (0.94, 1.03)], *sorted((q * 12, q * 88)), keel=0.0), ns=8, rim=w.rim, top_rim=True, rim_w=0.022)
        for i in range(4): spine_tube(p, w.under, [G.at(a, *G.row_at(0.9 - 0.055 * i), 0.012) for a in (-34, 0, 34)], [0.008, 0.012, 0.008], SPINE, sides=4)
    with k.on('chest') as p:
        for q in (-1, 1): spine_tube(p, w.strap, [G.at(a * q, *G.row_at(z), 0.045) for a, z in ((40, 1.18), (20, 1.1), (0, 1.02), (-26, 0.92), (-50, 0.82))], [0.03] * 5, CHEST, sides=6, squash=(0.5, 1.3))
    with k.on('chest', 'metal') as p:
        for a, z in ((24, 1.115), (-24, 1.115), (28, 0.915), (-28, 0.915)): ball(p, w.stud, G.at(a, *G.row_at(z), 0.068), 0.016, CHEST, rings=4, sides=6)
    with k.on('chest', 'glow') as p: ring(p, w.ring_g, G.at(0, *G.row_at(1.02), 0.075), 0.062, 0.017, CHEST, Y=(0, 0.1, 1), n=17)
    k.waist(w.plate, w.rim, 3, m='metal'); k.tassets([w.plate, w.breast, w.plate], w.rim, m='metal'); k.cape(w.cape)


@piece('plate_sun_emblazoned_chestplate', plate=worn(0xc06a24, 1, 0.55, 1.25), rim=rolled(0xe8b040), breast=framed(flow(worn(0xc87428, 2, 0.55, 1.25), 0xf4c860, n=2, seed=3, w=0.06, halo=0.0), 0xe8b040, 0.05), belly=banded(worn(0x7a4a2c, 3, 0.6, 1.2), 0x3a2016, 4), under=worn(0x4a2c1c, 4), gold=worn(0xf0c050, 5, 0.7, 1.3), cape=cape_cloth(woven(0x7a2a14, 6, folds=3), 0xe8b040, mark_sun))
def sun(k, w):  # orange-gold plate, a sunburst at the breastbone where its curved straps meet, a banded brown belly in a gold frame
    k.body(w.under); k.breast(w.breast, w.plate, w.rim, m='metal', collar=w.plate); G = k.front()
    with k.on('chest', 'metal') as p:
        sheet(p, w.belly, SPINE, k.BD(0.3, 0.325, [(1.0, 1.05), (0.85, 1.06), (0.7, 1.02)], -46, 46, keel=0.03), ns=10, rim=w.rim, top_rim=True, rim_w=0.028)
        c = G.at(0, *G.row_at(1.08), 0.05); emblem(p, w.gold, G, 1.08, 0, 0.1, 0.1, CHEST, w.rim, out=0.055, pts=star(8, 0.55))
        ring(p, w.rim, c + V(0, -0.025, 0), 0.05, 0.014, CHEST, n=15); ball(p, w.gold, c + V(0, -0.02, 0), (0.035, 0.022, 0.035), CHEST, rings=4, sides=8)
        for q in (-1, 1):
            for z1, a1 in ((1.17, 50), (1.1, 74), (0.98, 62)): spine_tube(p, w.rim, [G.at(10 * q, *G.row_at(1.08), 0.045), G.at(a1 * 0.55 * q, *G.row_at((1.08 + z1) / 2 + 0.02), 0.052), G.at(a1 * q, *G.row_at(z1), 0.035)], [0.018, 0.024, 0.01], CHEST, sides=6)
    k.waist(w.plate, w.rim, 1, m='metal'); k.tassets([w.plate, w.belly, w.plate], w.rim, m='metal'); k.cape(w.cape)


@piece('mail_deathdealer_breastplate', plate=worn(0x9a2a1c, 1, 0.55, 1.25), rim=rolled(0xd89a3c), breast=quilted(0x9c2240, 6, 5), scale=scales(0xb8b4b0, 0xf0ece4, 9, 6), under=rings(0x4a3a3c), pad_=framed(worn(0xa8341e, 3, 0.55, 1.25), 0xe0a84a, 0.1), cape=cape_cloth(woven(0x3a1418, 4, folds=3), 0xd89a3c))
def deathdealer(k, w):  # quilted crimson between copper-bound plates, white scale over the belly and skirts
    k.body(w.under); k.breast(w.breast, w.plate, w.rim, m='metal', collar=w.pad_); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): sheet(p, w.pad_, CHEST, k.BD(0.305, 0.315, [(1.22, 0.78), (1.12, 1.05), (0.98, 1.1)], *sorted((q * 36, q * 84))), ns=6, rim=w.rim, top_rim=True, rim_w=0.026)
        emblem(p, w.pad_, G, 1.02, 0, 0.055, 0.075, CHEST, w.rim, out=0.045)
    k.waist(w.scale, w.rim, 3); k.tassets(w.scale, w.rim, L=0.3); k.cape(w.cape)


@piece('leather_malfurians_blessed_bulwark', plate=hide(0x4a5a26, 1), rim=rolled(0xc89a3c), breast=framed(chevrons(hide(0x7a6a34, 2), (0xd8ac4c, 0x4a5a26), n=3, w=0.09, slope=-0.9), 0xc89a3c, 0.05), under=hide(0x2e3a1e, 3), leaf=leaves(0x4a6a28, 0x9ab84a), gem=worn(0x7ad05a, 4, 0.8, 1.4), cape=cape_cloth(woven(0x2c3c1c, 5, folds=3), 0xc89a3c, mark_leaf))
def bulwark(k, w):  # forest green hide, gold bands meeting in a point down the breast, skirts of leaves
    k.body(w.under); k.breast(w.breast, w.plate, w.rim, collar=w.leaf); G = k.front()
    with k.on('chest', 'metal') as p:
        for z0, z1, a in ((1.15, 0.99, 46), (1.05, 0.87, 60)):
            spine_tube(p, w.rim, [G.at(-a, *G.row_at(z0), 0.035), G.at(-a * 0.5, *G.row_at((z0 + z1) / 2 + 0.01), 0.045), G.at(0, *G.row_at(z1), 0.06), G.at(a * 0.5, *G.row_at((z0 + z1) / 2 + 0.01), 0.045), G.at(a, *G.row_at(z0), 0.035)], [0.012, 0.022, 0.028, 0.022, 0.012], CHEST, sides=6)
        ball(p, w.gem, G.at(0, *G.row_at(0.99), 0.085), (0.034, 0.02, 0.045), CHEST, rings=5, sides=8)
    k.waist(w.plate, w.rim, 3); k.tassets(w.leaf, w.rim, L=0.27); k.cape(w.cape)


@piece('cloth_black_ash_robe', coat=woven(0x26242e, 1, folds=3), rim=rolled(0xd0a030), white=woven(0xd4d4e4, 2, folds=6), gold=worn(0xc8982c, 3, 0.55, 1.25), hem=embroidered(woven(0x2c2832, 4), 0xd0a030, 7), under=woven(0x22202a, 5), cape=cape_cloth(woven(0x1e1c26, 6, folds=3), 0xd0a030))
def black_ash(k, w):  # a black coat bound in gold, open over a long white skirt; gold cups at the breast, gold down its front
    k.body(w.coat); k.robe(w.coat, w.white, w.hem, bottom=0.34, flare=(0.385, 0.375), gap=34, rim=w.rim, hem_h=0.16)
    with k.on('chest') as p: skirt(p, w.white, top=0.7, bottom=0.12, r_top=(0.285, 0.285), r_bot=(0.365, 0.345), rings=4, ns=30, hem=w.hem, hem_h=0.09, fold=0.05)
    G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1):
            sheet(p, w.gold, CHEST, k.BD(0.29, 0.31, [(1.1, 0.98), (1.03, 1.07), (0.96, 1.02)], *sorted((q * 5, q * 52))), ns=6, rim=w.rim, top_rim=True, rim_w=0.018)
            spine_tube(p, w.rim, [G.at(8 * q, *G.row_at(1.1), 0.03), G.at(30 * q, *G.row_at(1.17), 0.02), (0.18 * q, -0.1, 1.255)], [0.018, 0.02, 0.014], CHEST, sides=6)
        spine_tube(p, w.gold, [G.at(0, *G.row_at(z), 0.03) for z in (1.08, 0.96, 0.84, 0.72)], [0.03, 0.034, 0.03, 0.036], SPINE, sides=6, squash=(1.3, 0.6))
        for i in range(3): spine_tube(p, w.rim, [G.at(-13, *G.row_at(0.9 - 0.06 * i), 0.03), G.at(0, *G.row_at(0.89 - 0.06 * i), 0.05), G.at(13, *G.row_at(0.9 - 0.06 * i), 0.03)], [0.01, 0.016, 0.01], SPINE, sides=5)
    k.cape(w.cape)


@piece('cloth_masquerade_gown', glow=0xff50d0, robe=woven(0x3a1444, 1, folds=3), rim=rolled(0xd8b850), panel=framed(scrolls(worn(0x8a7c88, 2, 0.65, 1.15), 0xd8b850, reps=2), 0xd8b850, 0.09), breast=framed(woven(0x2e1a34, 3), 0xd8b850, 0.05), hem=embroidered(woven(0x32123c, 4), 0xd8b850, 6), under=woven(0x2e1a34, 5), gem_g=bright(0xd020a0), pale=framed(scrolls(worn(0xa89ca4, 6, 0.65, 1.15), 0xe8d080, reps=1), 0xd8b850, 0.08), cape=cape_cloth(woven(0x32123c, 7, folds=3), 0xd8b850, mark_diamonds))
def masquerade(k, w):  # deep violet to the floor, a grey panel worked in gold all the way down the front, a pink stone hung at the throat
    k.body(w.robe); k.robe(w.robe, None, w.hem, bottom=0.12, flare=(0.41, 0.39), fold=0.035)
    k.panel(w.panel, w.rim, w=19, bottom=0.13, k=1.03)
    for a in (-52, 52): k.panel(w.hem, w.rim, w=5, bottom=0.14, at=a, k=1.02, ns=2)
    G = k.front()
    with k.on('chest') as p:
        sheet(p, w.pale, CHEST, k.BD(0.3, 0.315, [(1.2, 0.84), (1.08, 1.0), (0.94, 1.05), (0.64, 1.1)], -17, 17, keel=0.015), ns=6, rim=w.rim, top_rim=True, rim_w=0.02)
        for q in (-1, 1): sheet(p, w.breast, CHEST, k.BD(0.295, 0.305, [(1.22, 0.8), (1.08, 1.0), (0.92, 1.04)], *sorted((q * 18, q * 80))), ns=7, rim=w.rim, top_rim=True, rim_w=0.024)
        sheet(p, w.breast, CHEST, k.BD(0.25, 0.24, [(1.31, 0.86), (1.24, 0.98), (1.15, 1.22)]), ns=18, rim=w.rim, rim_w=0.024)
    with k.on('chest', 'metal') as p: emblem(p, w.rim, G, 1.1, 0, 0.055, 0.085, CHEST, w.rim, out=0.055)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.1), 0.085), (0.026, 0.016, 0.05), CHEST); k.cape(w.cape)


@piece('cloth_robes_of_rhonnin', glow=0x9a60ff, robe=scrolls(woven(0x2a1f24, 1, folds=2), 0x5e4a42, reps=3), rim=rolled(0xb89a80), panel=framed(flow(worn(0x32242a, 2, 0.7, 1.2), 0xc8a488, n=3, seed=5, w=0.07, halo=0.2), 0xb89a80, 0.07), hem=embroidered(woven(0x33262a, 3), 0xb89a80, 5), breast=framed(scrolls(worn(0x3a2a2e, 4, 0.7, 1.2), 0xc8a488, reps=1), 0xb89a80, 0.05), under=woven(0x241a1e, 5), gem_g=bright(0x6a28e0), silver=worn(0xc0a898, 6, 0.6, 1.2), cape=cape_cloth(woven(0x241a20, 7, folds=3), 0xb89a80, mark_star))
def rhonin(k, w):  # near black and covered in pale rose scrollwork, a winged breastpiece, violet fire in the stones at its breast, waist and skirt
    k.body(w.under); k.robe(w.robe, None, w.hem, bottom=0.12, flare=(0.44, 0.41), fold=0.03, hem_h=0.2)
    k.panel(w.panel, w.rim, w=24, bottom=0.15, k=1.03); F = k.breast(w.breast, w.breast, w.rim, collar=w.under); G = k.front(); S = k.BD(0.346, 0.36, [(0.68, 0.985), (0.5, 1.06), (0.15, 1.16)], -24, 24)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1):
            for z, L, u in ((1.06, 0.24, 0.55), (1.0, 0.21, 0.15), (0.94, 0.17, -0.25)): plaque(p, w.silver, w.rim, [(0, -0.03), (L * 0.6, -0.04), (L, 0.02), (L * 0.5, 0.045), (0, 0.03)], G.at(5 * q, *G.row_at(z), 0.05), (q, 0.42, u), (0, 0, 1), CHEST, thick=0.022, rim_w=0.012)
        emblem(p, w.silver, G, 1.0, 0, 0.055, 0.12, CHEST, w.rim, out=0.055, pts=CREST)
        ring(p, w.rim, S.at(0, *S.row_at(0.5), 0.03), 0.075, 0.012, HIPS, Y=(0, -0.3, 1), n=17); ring(p, w.rim, S.at(0, *S.row_at(0.3), 0.03), 0.1, 0.013, HIPS, Y=(0, -0.25, 1), n=17)
    for z, r, s in ((1.02, 0.03, G), (0.8, 0.036, G)): k.gem('chest', w.gem_g, s.at(0, *s.row_at(z), 0.075), (r, 0.018, r * 1.3), CHEST if z > 0.9 else SPINE)
    for z in (0.5, 0.3): k.gem('chest', w.gem_g, S.at(0, *S.row_at(z), 0.035), (0.045, 0.02, 0.035), HIPS)
    k.waist(w.panel, w.rim, 2); k.cape(w.cape)
