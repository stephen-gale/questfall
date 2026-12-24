# Tier 4 (Nether Rift L's): Warbringer, Justicar, Netherblade, Demon Stalker, Malorne, Aldor, Incarnate, Voidheart and
# Cyclone (tiers.py builds them; tierkit.py and tierkin.py have the parts).
from tierkin import *
SETS = {}; tier = register(SETS)


# ═════════ Warbringer: blood-red plate run with pale steel, a blank grey mask with four burning eyes, great tusks curled round shoulders lit by embers ═════════
_r, _s = 0x8a2418, 0xb8a090
@tier('knight4', glow=0xffb020, plate=framed(flow(worn(_r, 1, 0.5, 1.2), _s, n=2, seed=5, w=0.07, halo=0.0), _s, 0.05), rim=rolled(0xa89488), mask=worn(0x8a8084, 2, 0.5, 1.2), tusk=ringed(0x6a4a44, 0x2a1a18), dark=DK, under=worn(0x3a1c18, 3), glove=worn(0x3a3434, 4, 0.6, 1.3), breast=framed(scrolls(worn(_r, 5, 0.55, 1.2), 0xd0b8a8, reps=1), _s, 0.05), eye_g=bright(0xffd040), ember_g=bright(0xff8a20), cuff=framed(worn(0x5a2a26, 6), _s, 0.08), spike=fade(worn(0x4a4040, 7), 0xd0c0b0, 0.6), cape=cape_cloth(woven(0x5a1812, 8, folds=3), _s, mark_skull))
def warbringer(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, top=2.14, keel=0.03); k.sides(p, w.plate, a=72, rim=w.rim)
        M = k.HD(0.445, 0.51, [(1.98, 0.88), (1.85, 1.02, 0.03), (1.62, 1.07, 0.07), (1.42, 1.02, 0.08), (1.2, 0.8, 0.03)], -76, 76, keel=0.1, kw=40); sheet(p, w.mask, HEAD, M, ns=14, rim=w.rim, top_rim=True, rim_w=0.028)
        spine_tube(p, w.rim, [M.at(0, *M.row_at(z), 0.015) for z in (1.95, 1.8, 1.6, 1.4, 1.22)], [0.012, 0.028, 0.02, 0.026, 0.01], HEAD, sides=6)
        for q in (-1, 1):
            for i in range(3): spine_tube(p, w.dark, [M.at((13 + 9 * i) * q, *M.row_at(1.45), 0.004), M.at((12 + 8 * i) * q, *M.row_at(1.31), 0.004)], [0.013, 0.007], HEAD, sides=5)
            plaque(p, w.plate, w.rim, [(-0.09, 0.22), (0.1, 0.2), (0.09, -0.05), (0.0, -0.3), (-0.07, -0.08)], (0.39 * q, hy - 0.24, 1.6), (0.6 * -q, -0.8, 0), UP, HEAD, thick=0.05, rim_w=0.024)
    with k.on('head', 'glow') as p:
        for x, z, r in ((0.09, 1.74, 0.04), (0.2, 1.8, 0.034), (0.16, 1.64, 0.026)):
            for q in (-1, 1): ball(p, w.eye_g, M.at(math.degrees(math.asin(x / 0.47)) * q, *M.row_at(z), 0.012), (r, r * 0.6, r), HEAD, rings=5, sides=8)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); C = k.cap(w.plate, w.rim, 0.265, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # two tusks from behind the neck, over the top and round to the front
        for y, L, r, z in ((-0.03, 1.0, 0.085, 0.2), (0.12, 0.7, 0.065, 0.16)): great_horn(p, w.tusk, Q + V(-0.17, y + 0.1, z), (0.7, 0.25, 0.75), L, r, SHO, curl=(0.75, -1.5, -1.5), sides=8, n=9, power=0.6)
        jags(p, w.spike, C, -0.02, [(-40, 0.16), (0, 0.24), (40, 0.2), (80, 0.18)], 0.1, 0.1, SHO, d=(1, 0.45), t=0.05)
    k.gem('shoulders', w.ember_g, Q + V(0.17, -0.08, 0.02), (0.11, 0.17, 0.09), SHO, True, True, rings=6, sides=10)
    F, G, B = trunk(k, w, waist=w.plate, collar=w.mask, belt=w.cuff, skirt=[w.plate, w.cuff, w.plate])
    with k.on('chest', 'metal') as p: emblem(p, w.mask, G, 0.94, 0, 0.08, 0.13, SPINE, w.rim, out=0.03, pts=SHIELD)
    badge(k, w, B, w.mask); limbs(k, w, brac=w.cuff, thigh=w.plate, knee=w.cuff, plates=w.glove, kk=1.25, r=0.15); k.cape(w.cape)


# ═════════ Justicar: pale gold and white, violet crystal at the brow and wrists, winged shoulders before panes of violet light ═════════
_g, _vi = 0xb8904c, 0xa040e0
@tier('paladin4', glow=0xa040ff, plate=framed(edged(worn(_g, 1, 0.55, 1.15)), 0xe0c890, 0.05), white=framed(worn(0xe4dcd0, 2, 0.6, 1.1), _g, 0.07), rim=rolled(0xe0c080), breast=framed(chevrons(worn(0xc8a870, 3), (0x7a5a34,), n=3, w=0.05, slope=-0.8), 0xe8d4a0, 0.05), under=worn(0x4a3c30, 4), glove=worn(0x2e2a2c, 5, 0.7, 1.4), violet=worn(_vi, 6, 0.55, 1.4), dark=DK, crys_g=bright(0xc070ff), pane_g=bright(0x7a2ae0), greave=framed(worn(0xa07838, 7), 0xe0c890, 0.06), cape=cape_cloth(woven(0xd8ccb8, 8, folds=3), _vi, mark_sun))
def justicar(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # an open helm: a peaked brow, cheek plates, wings swept back at the temples
        k.skullcap(p, w.plate, top=2.12, keel=0.04, k=1.0); k.sides(p, w.plate, a=88, rim=w.rim)
        sheet(p, w.white, HEAD, k.HD(0.45, 0.5, [(1.97, 0.9), (1.88, 1.02, 0.03), (1.82, 1.05, 0.05)], -94, 94, keel=0.06), ns=14, rim=w.rim, rim_w=0.024)
        for q in (-1, 1):
            plaque(p, w.plate, w.rim, [(-0.07, 0.26), (0.13, 0.2), (0.1, -0.1), (0.13, -0.32), (-0.02, -0.26), (-0.08, 0.0)], (0.4 * q, hy - 0.24, 1.56), (0.62 * -q, -0.78, 0), UP, HEAD, thick=0.04, rim_w=0.022)
            for i, (u, L) in enumerate(((0.9, 0.42), (0.45, 0.36))): plaque(p, w.white, w.rim, [(0, -0.07), (0.6 * L, -0.08), (L, 0.02), (0.55 * L, 0.07), (0, 0.06)], (0.42 * q, hy - 0.12, 1.88 - 0.1 * i), (0.35 * q, 0.75, u), (0, -u, 0.75), HEAD, thick=0.035, rim_w=0.018)
        plaque(p, w.plate, w.rim, [(-0.06, -0.09), (0.06, -0.09), (0.07, 0.08), (0, 0.16), (-0.07, 0.08)], (0, hy - 0.52, 1.93), (1, 0, 0), (0, 0.3, 1), HEAD, thick=0.04, rim_w=0.018)
    with k.on('head', 'glow') as p: great_horn(p, w.crys_g, (0, hy - 0.5, 1.99), (0, -0.05, 1), 0.36, 0.055, HEAD, sides=5, n=3, power=0.5)
    k.lames(3, 0.2, w.white, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.24, m='metal')
    with k.on('shoulders', 'metal', True, True) as p: fan(p, w.white, w.rim, Q + V(-0.05, 0.03, 0.07), ((78, 0.44), (52, 0.48), (27, 0.46), (4, 0.4)), 0.12, SHO, back=0.05, step=(0.01, -0.03, 0)); diamond(p, w.plate, w.rim, Q + V(0.1, -0.245, 0.04), (0.35, -1, 0.1), UP, 0.075, 0.1, SHO)
    with k.on('shoulders', 'glow', True, True) as p: plaque(p, w.pane_g, w.pane_g, [(-0.04, -0.02), (0.3, 0.0), (0.33, 0.13), (0.27, 0.26), (0.15, 0.35), (0.02, 0.36), (-0.04, 0.2)], Q + V(-0.03, 0.09, 0.06), (1, 0, 0), UP, SHO, thick=0.012, rim_w=0.004, rim_h=0.0); ball(p, w.crys_g, Q + V(0.105, -0.27, 0.04), (0.035, 0.022, 0.05), SHO, rings=4, sides=6)
    F, G, B = trunk(k, w, waist=w.plate, collar=w.white, belt=w.plate, skirt=[w.plate, w.white, w.plate])
    with k.on('chest', 'metal') as p: emblem(p, w.violet, G, 1.0, 0, 0.06, 0.16, CHEST, w.rim, out=0.03, pts=((0, -1.2), (0.5, 0), (1, 0.9), (0, 0.6), (-1, 0.9), (-0.5, 0)))
    badge(k, w, B, w.white, w.crys_g, pts=HEX); C, N = limbs(k, w, brac=w.white, thigh=w.plate, knee=w.greave, greave=w.greave, plates=w.glove, r=0.142)
    with k.on('hands', 'glow', True) as p: ball(p, w.crys_g, (0.6, 0, 1.107 + 0.16), (0.07, 0.04, 0.02), la(), rings=4, sides=6)
    k.cape(w.cape)


# ═════════ Netherblade: dark violet hide drawn over pale ribs, a beaked half mask, tall pointed shoulders with teal shell under them ═════════
_nv, _nw, _nt = 0x4a2a5e, 0xd0b8e0, 0x2a7a6c
@tier('rogue4', glow=0x60f0ff, plate=framed(flow(worn(_nv, 1, 0.45, 1.25), _nw, n=2, seed=8, w=0.07, halo=0.0), 0xa890c0, 0.045), rim=rolled(0xb8a0cc), pale=worn(_nw, 2, 0.5, 1.1), teal=framed(scales(_nt, 0x6ad0b0, 6, 5), 0x1c4a44, 0.06), breast=framed(flow(worn(0x5a3472, 3, 0.45, 1.25), 0xe8d8f4, n=3, seed=3, w=0.08, halo=0.0, stretch=1.6), 0xa890c0, 0.045), under=flow(hide(0x1a141e, 4), 0x4a3a58, n=2, seed=6, w=0.05, halo=0.0), glove=hide(0x18141c, 5), dark=DK, eye_g=bright(0x9af4ff), blade=fade(worn(_nv, 6, 0.5, 1.2), _nw, 0.7), cape=cape_cloth(woven(0x2a1838, 7, folds=3), 0xa890c0, mark_star))
def netherblade(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        for q in (-1, 1): sheet(p, w.plate, HEAD, k.HD(0.44, 0.5, [(1.92, 0.94, 0.0), (1.8, 1.02, 0.02), (1.72, 1.04, 0.03)], *sorted((q * 1, q * 98)), keel=0.05), ns=9, rim=w.rim, top_rim=True, rim_w=0.02); sheet(p, w.plate, HEAD, k.HD(0.44, 0.5, [(1.64, 1.03, 0.03), (1.52, 1.05, 0.02), (1.36, 1.02), (1.22, 0.96)], *sorted((q * 34, q * 98)), keel=0.0), ns=6, rim=w.rim, top_rim=True, rim_w=0.02)
        sheet(p, w.teal, HEAD, k.HD(0.42, 0.47, [(1.34, 0.98), (1.24, 0.98), (1.16, 1.1)], -100, 100), ns=12, rim=w.rim, top_rim=True, rim_w=0.018)
    with k.on('head', 'metal') as p:  # a beak of pale steel over the nose, a comb running back over bare hair, blades at the temples
        plaque(p, w.pale, w.rim, [(-0.05, 0.12), (-0.13, 0.26), (-0.05, 0.24), (0, 0.34), (0.05, 0.24), (0.13, 0.26), (0.05, 0.12), (0.04, -0.08), (0, -0.26), (-0.04, -0.08)], (0, hy - 0.555, 1.7), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.05, rim_w=0.016)
        spine_tube(p, w.plate, [V(0, hy - 0.45, 1.93), V(0, hy - 0.2, 2.07), V(0, hy + 0.15, 2.09), V(0, hy + 0.47, 1.88)], [0.03, 0.055, 0.05, 0.02], HEAD, sides=7)
        sheet(p, w.plate, HEAD, k.HD(0.44, 0.46, [(1.8, 1.0), (1.62, 1.03), (1.4, 1.04), (1.22, 1.1)], 92, 268), ns=12, rim=w.rim, top_rim=True, rim_w=0.02)
        for q in (-1, 1): fan_at = V(0.41 * q, hy - 0.18, 1.72); [plaque(p, w.blade, w.rim, [(0, -0.06), (0.5 * L, -0.07), (L, 0.0), (0.4 * L, 0.06), (0, 0.05)], fan_at, (0.25 * q, 0.8, u), (0, -u, 0.8), HEAD, thick=0.03, rim_w=0.014) for u, L in ((0.7, 0.44), (0.1, 0.34))]
    eyes(k, w.eye_g, z=1.69, x=(0.09, 0.17, 0.25), r=0.026, y=0.5)
    k.lames(3, 0.19, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.teal, w.rim, 0.23, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the peaks: one tall by the neck, three lapping down the arm
        plaque(p, w.plate, w.rim, [(-0.17, -0.1), (0.17, -0.1), (0.15, 0.14), (0.02, 0.52), (-0.13, 0.18)], Q + V(-0.06, 0.02, 0.1), (0, 1, 0), (0.12, 0, 1), SHO, thick=0.06, rim_w=0.03)
        for y in (-0.15, 0.0, 0.15): great_horn(p, w.blade, Q + V(0.1, y, 0.06), (0.8, y * 1.2, 0.75), 0.5 - abs(y), 0.095, SHO, curl=(0.5, 0, -0.5), sides=6, n=6, squash=(1.0, 0.45))
        for i in range(3): plaque(p, w.pale, w.rim, [(-0.05, 0.05), (0.05, 0.05), (0.03, -0.05), (0, -0.12), (-0.03, -0.05)], Q + V(0.05 + 0.06 * i, -0.235 + 0.01 * i, 0.06 - 0.05 * i), (1, 0.2, -0.3), (0.3, 0.1, 1), SHO, thick=0.025, rim_w=0.01)
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.teal, belt=w.plate, skirt=[w.plate, w.under, w.plate], L=0.2)
    with k.on('chest', 'metal') as p: emblem(p, w.teal, G, 0.9, 0, 0.06, 0.17, SPINE, w.rim, out=0.025, pts=((0, -1.1), (0.6, 0.2), (1, 1), (0, 0.6), (-1, 1), (-0.6, 0.2)))
    badge(k, w, B, w.pale, pts=CREST); C, N = limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.plate, toe=w.plate, bflare=1.4)
    with k.on('hands', 'metal', True) as p: jags(p, w.blade, C, 0.09, [(-40, 0.12), (0, 0.22), (40, 0.12)], 0.1, 0.09, la(), d=(1, 0.5), t=0.03)
    k.cape(w.cape)


# ═════════ Demon Stalker: bark-brown leather, a horned demon's face with green eyes and a beard of tendrils, shoulders split over fel crystals ═════════
_b, _bd, _f = 0x6a4028, 0x33221a, 0xa8ff20
@tier('archer4', glow=0xb0ff20, plate=framed(flow(worn(_b, 1, 0.45, 1.2), _bd, n=3, seed=5, w=0.13, halo=0.0), 0x9a6a40, 0.05), rim=rolled(0x8a5a38), face=flow(worn(0x4a3022, 2, 0.5, 1.3), 0x1e120e, n=3, seed=9, w=0.1, halo=0.0), horn=fade(worn(0x3a2420, 3, 0.55, 1.2), 0x9a3a28, 0.75), tendril=ringed(0x9a7a5a, 0x4a3020), dark=DK, under=hide(0x2a1c16, 4), glove=hide(0x2c201a, 5), fel=worn(0x7ac01c, 6, 0.5, 1.5), breast=framed(chevrons(worn(0x7a4a2c, 7, 0.5, 1.2), (_bd,), n=3, w=0.12, slope=0.8), 0x9a6a40, 0.05), eye_g=bright(0xa0ff40), crys_g=bright(0xd0ff30), belt=hide(0x4a3428, 8), cape=cape_cloth(woven(0x3a2418, 9, folds=3), 0x8ac020, mark_flame))
def demon_stalker(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.face, w.rim, cheek=w.face, dark=w.dark, brow=w.plate, open_=20, keel=0.12)
    with k.on('head', 'metal') as p:
        for q in (-1, 1):
            great_horn(p, w.horn, (0.3 * q, hy - 0.14, 1.98), (1 * q, -0.15, 0.5), 0.58, 0.085, HEAD, curl=(-0.65 * q, -0.1, 1.2), sides=8, n=7, power=0.6)
            great_horn(p, w.horn, (0.14 * q, hy - 0.42, 1.98), (0.3 * q, -0.4, 1), 0.24, 0.04, HEAD, curl=(0, 0.6, 0), sides=6, n=4)
            for x, L in ((0.09, 0.26), (0.19, 0.38), (0.28, 0.44)): great_horn(p, w.tendril, (x * q, hy - 0.5 + x * 0.5, 1.4), (0.15 * q, -0.25, -1), L, 0.032, HEAD, curl=(-0.2 * q, -0.15, 0.1), sides=6, n=6)
        plaque(p, w.face, w.rim, [(-0.05, 0.14), (0.05, 0.14), (0.07, -0.02), (0, -0.18), (-0.07, -0.02)], (0, hy - 0.585, 1.62), (1, 0, 0), (0, 0.14, 1), HEAD, thick=0.05, rim_w=0.014)
    eyes(k, w.eye_g, r=0.042, z=1.7)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under); C = k.cap(w.fel, w.rim, 0.22, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # a shell split open down its middle, a horn along its top edge
        for q, a in ((-1, (100, 172)), (1, (8, 80))): pass
        for y in (-0.15, 0.13): plaque(p, w.plate, w.rim, [(-0.2, -0.11), (0.2, -0.13), (0.34, -0.03), (0.22, 0.1), (-0.05, 0.12), (-0.2, 0.08)], Q + V(0.02, y, 0.15), (1, 0, -0.35), (0, 1, -0.1 if y > 0 else 0.1), SHO, thick=0.07, rim_w=0.03, warp=lambda x, z: -0.6 * x * x)
        for y, s in ((-0.27, -1), (0.25, 1)): plaque(p, w.plate, w.rim, [(-0.2, 0.1), (0.26, 0.05), (0.32, -0.08), (0.1, -0.2), (-0.12, -0.14)], Q + V(0.02, y, 0.04), (1, 0, -0.3), (0, 0.15 * s, 1), SHO, thick=0.05, rim_w=0.028)
        great_horn(p, w.horn, Q + V(-0.13, 0.05, 0.18), (0.8, 0.1, 0.8), 0.5, 0.06, SHO, curl=(0.6, 0, -0.9), sides=7, n=6); great_horn(p, w.horn, Q + V(0.0, 0.2, 0.14), (0.7, 0.5, 0.6), 0.36, 0.05, SHO, curl=(0.4, 0, -0.4), sides=6, n=5)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, L, t in ((0.0, 0.2, -0.2), (0.1, 0.27, 0.15), (0.2, 0.25, 0.5), (0.28, 0.2, 0.9)): great_horn(p, w.crys_g, Q + V(x, -0.01, 0.1 - x * 0.25), (t, 0.0, 1), L, 0.045, SHO, sides=5, n=3, power=0.5)
    F, G, B = trunk(k, w, waist=w.plate, collar=w.plate, belt=w.belt, skirt=[w.plate, w.belt, w.plate], L=0.21)
    with k.on('chest', 'metal') as p:
        for i in range(3): spine_tube(p, w.fel, [G.at(a, *G.row_at(z - 0.06 * i), 0.035) for a, z in ((6, 0.9), (22, 0.98), (40, 1.0))], [0.006, 0.02, 0.006], SPINE, sides=5)
        emblem(p, w.face, G, 1.06, 0, 0.1, 0.1, CHEST, w.rim, out=0.03, pts=CREST)
    badge(k, w, B, w.face); limbs(k, w, m='matte', brac=w.plate, thigh=w.plate, knee=w.plate, toe=w.belt, r=0.145, flare=1.35, bflare=1.4); k.cape(w.cape)


# ═════════ Malorne: cream hide lined in coral, white antlers over a leaf-green mane, orbs of moonwater under feathered shoulders ═════════
_c, _co, _gn = 0xe4d0b0, 0xc05a40, 0x2e4a20
@tier('druid4', glow=0x80f0f8, plate=framed(flow(worn(_c, 1, 0.6, 1.1), _co, n=2, seed=4, w=0.09, halo=0.0), _co, 0.07), rim=rolled(0xc87058), antler=worn(0xe8dcc4, 2, 0.55, 1.1), feather=framed(pelt(0xf0ece4, 3), 0xd8d0c4, 0.05), breast=framed(scrolls(worn(_c, 4, 0.6, 1.1), _co, reps=1), _co, 0.05), under=leaves(_gn, 0x5a8a34, 6, 8), glove=leaves(0x36521e, 0x6a9a40, 4, 5), leaf=leaves(0x3a8a24, 0x9ad850, 2, 3), dark=DK, orb_g=bright(0x9af8ff), fur=pelt(0xd8bc94, 5), hoof=worn(0x4a6a28, 6), cape=cape_cloth(leaves(0x2c4a1c, 0x6a9a40, 4, 6), _co, mark_leaf))
def malorne(k, w):
    hx, hy = k.hc
    S = circlet(k, w.plate, w.rim, None, z=1.84, h=0.055)
    with k.on('head') as p:
        for q in (-1, 1):  # the stag's antlers, and strands of leaves hanging down by the face
            pts = great_horn(p, w.antler, (0.25 * q, hy - 0.1, 1.95), (0.55 * q, 0.1, 1), 0.72, 0.062, HEAD, curl=(0.35 * q, 0.15, 0.0), sides=7, n=7, power=0.45)
            for i, d, L in ((2, (-0.45 * q, -0.4, 1), 0.3), (3, (1 * q, -0.2, 0.6), 0.32), (4, (-0.5 * q, 0.1, 1), 0.26), (5, (0.9 * q, 0.3, 0.7), 0.22)): great_horn(p, w.antler, pts[i], d, L, 0.042, HEAD, curl=(0, 0, 0.6), sides=6, n=4, power=0.5)
            for a, z0, L in ((44, 1.8, 0.62), (62, 1.82, 0.7), (82, 1.82, 0.62)): t = math.radians(a); blade_geo(p, w.leaf, V(0.45 * math.sin(t) * q, hy - 0.47 * math.cos(t), z0), V(0.08 * q, -0.05, -1), V(math.cos(t) * q, math.sin(t), 0), L, 0.075, t=0.02, bones=HEAD)
            plaque(p, w.plate, w.rim, [(0, -0.05), (0.22, -0.1), (0.4, 0.04), (0.2, 0.07), (0, 0.05)], (0.42 * q, hy - 0.05, 1.8), (0.7 * q, 0.6, 0.25), UP, HEAD, thick=0.03, rim_w=0.016)
        plaque(p, w.plate, w.rim, [(0, -0.14), (0.08, 0.02), (0.05, 0.13), (0, 0.2), (-0.05, 0.13), (-0.08, 0.02)], (0, hy - 0.5, 1.86), (1, 0, 0), (0, 0.2, 1), HEAD, thick=0.035, rim_w=0.018)
    k.lames(2, 0.2, w.plate, w.rim, sleeve=w.under)
    with k.on('shoulders', 'matte', True, True) as p:
        sheet(p, w.plate, SHO, Sheet(Q, AX, FRONT, 0.29, 0.29, [(0.2, 0.32), (0.17, 0.65), (0.09, 0.95), (-0.02, 1.06), (-0.08, 1.05)], 0, 360), ns=16, rim=w.rim, rim_w=0.04, rim_h=0.02, cap=0.215)
        for i, r in enumerate((0.27, 0.23)): tuft_ring(p, w.feather, Q + AX * (-0.07 - 0.05 * i), -AX, FRONT, r, r, 0.17, 16, SHO, flare=0.5, w=0.07, seed=i)
        plaque(p, w.antler, w.rim, [(-0.1, -0.08), (0.12, -0.08), (0.14, 0.1), (0.04, 0.3), (-0.1, 0.12)], Q + V(-0.12, 0.05, 0.17), (0, 1, 0), (0.0, 0, 1), SHO, thick=0.045, rim_w=0.022)
        ring(p, w.rim, Q + V(0.16, -0.17, 0.05), 0.125, 0.022, SHO, X=(0.75, 0.6, 0), Y=(0, 0, 1))
    k.gem('shoulders', w.orb_g, Q + V(0.17, -0.185, 0.05), (0.112, 0.112, 0.112), SHO, True, True, rings=7, sides=12)
    F, G, B = trunk(k, w, m='matte', waist=w.plate, collar=w.plate, belt=w.fur, skirt=[w.plate, w.plate, w.plate], L=0.18)
    with k.on('chest') as p: emblem(p, w.antler, G, 1.05, 0, 0.13, 0.1, CHEST, w.rim, out=0.03, pts=CREST)
    badge(k, w, B, w.plate, pts=SHIELD, m='matte'); C, N = limbs(k, w, m='matte', brac=w.plate, back=w.plate, thigh=w.plate, greave=w.plate, toe=w.hoof, flare=1.35, bflare=1.45)
    with k.on('hands', 'matte', True) as p: tuft_ring(p, w.fur, (0.49, 0, 1.107), (-1, 0, 0), UP, 0.14, 0.14, 0.09, 16, la(), flare=0.6)
    with k.on('feet', 'matte', True) as p: tuft_ring(p, w.fur, (LX, 0, 0.25), UP, FRONT, 0.135, 0.14, 0.1, 18, ll(), flare=0.5)
    k.cape(w.cape)


# ═════════ Aldor: blue and tawny robes with panes of light, a collar of tall blades framing a bare head, stepped shoulders lit from within ═════════
_a, _al, _ab = 0x2a6ad0, 0x9ad8ff, 0x6a4430
@tier('mage4', glow=0x60b8ff, blue=framed(worn(_a, 1, 0.6, 1.2), 0xb88a60, 0.06), light=framed(worn(_al, 2, 0.6, 1.1), _a, 0.12, 0.0), rim=rolled(0xc09468), brown=framed(hide(_ab, 3), 0xc09468, 0.05), robe=woven(0x3a80dc, 4, folds=4), hem=fields(woven(0x7a4a30, 5), 0x4aa0ff, 0xd0a070, reps=5, y=0.5, h=0.3, w=0.4), front=framed(chevrons(woven(0x4a94ea, 6, folds=2), (_al, 0x7a4a30), n=2, w=0.12, slope=-0.9), 0xc09468, 0.08), under=woven(0x5a3826, 7), glove=hide(0x5c3a28, 8), dark=DK, pane_g=bright(0x9ae0ff), side=framed(hide(0x7a4e34, 9), _a, 0.1), cape=cape_cloth(woven(0x1e4a98, 10, folds=3), 0xc09468, mark_diamonds))
def aldor(k, w):
    hx, hy = k.hc
    circlet(k, w.brown, w.rim, w.pane_g, z=1.84, h=0.035)
    with k.on('head', 'metal') as p:  # the collar: blades of blue bound in brown standing up behind each cheek and higher behind the head
        for q in (-1, 1):
            for a, L, W in ((80, 0.66, 0.12), (112, 0.84, 0.13), (146, 0.98, 0.13)): t = math.radians(a * q); o = V(math.sin(t), -math.cos(t), 0); plaque(p, w.blue, w.rim, [(-W * 0.8, 0), (W * 0.8, 0), (W * 1.15, L * 0.55), (W * 0.35, L), (-W * 0.9, L * 0.62)], V(0, hy + 0.04, 1.2) + o * 0.5, V(q, 0.25, 0), V(o.x * 0.3, o.y * 0.12, 1), HEAD, thick=0.045, rim_w=0.026)
        sheet(p, w.brown, HEAD, k.HD(0.43, 0.45, [(1.34, 1.0), (1.22, 1.06), (1.14, 1.16)], 40, 320), ns=16, rim=w.rim, top_rim=True, rim_w=0.02)
    k.lames(2, 0.19, w.blue, w.rim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # stepped slabs, each longer than the one over it, and a blade standing at the neck
        for i, (W, z, d) in enumerate(((0.42, -0.03, 0.25), (0.34, 0.07, 0.21), (0.24, 0.16, 0.16))): plaque(p, w.blue if i != 1 else w.brown, w.rim, [(-0.12, -d), (W * 0.7, -d), (W, -d * 0.35), (W, d * 0.35), (W * 0.7, d), (-0.12, d)], Q + V(0, 0, z), V(1, 0, -0.32), V(0, 1, 0), SHO, thick=0.075, rim_w=0.03)
        plaque(p, w.blue, w.rim, [(-0.13, 0), (0.13, 0), (0.17, 0.26), (0.04, 0.56), (-0.12, 0.3)], Q + V(0.0, 0.1, 0.12), (1, 0.3, 0), (0.28, 0, 1), SHO, thick=0.055, rim_w=0.03)
        for y in (-0.09, 0.09): great_horn(p, w.brown, Q + V(0.34, y, -0.1), (1, y, 0.35), 0.24, 0.05, SHO, curl=(0, 0, 0.8), sides=5, n=4)
    with k.on('shoulders', 'glow', True, True) as p:
        for y in (-0.262,): plaque(p, w.pane_g, w.pane_g, [(-0.06, -0.05), (0.18, -0.05), (0.18, 0.03), (-0.06, 0.03)], Q + V(0.02, y, 0.0), (1, 0, -0.32), UP, SHO, thick=0.02, rim_w=0.004, rim_h=0)
        plaque(p, w.pane_g, w.pane_g, [(-0.06, 0.12), (0.07, 0.12), (0.03, 0.36)], Q + V(0.0, 0.07, 0.12), (1, 0.3, 0), (0.28, 0, 1), SHO, thick=0.03, rim_w=0.004, rim_h=0)
    F, G, B = trunk(k, w, breast=w.blue, back=w.brown, collar=None, belt=w.brown, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.brown)
    with k.on('chest', 'metal') as p:
        for z, r in ((1.09, 0.075), (0.93, 0.06)): emblem(p, w.brown, G, z, 0, r, r, CHEST, w.rim, out=0.03, pts=HEX)
        for q in (-1, 1): emblem(p, w.light, G, 1.0, 32 * q, 0.07, 0.15, CHEST, w.rim, out=0.025, pts=((-0.8, -1), (0.8, -1), (1, 1), (-1, 0.7 if q > 0 else 1)))
    for z, r in ((1.09, 0.042), (0.93, 0.034)): k.gem('chest', w.pane_g, G.at(0, *G.row_at(z), 0.05), (r, 0.02, r), CHEST)
    badge(k, w, B, w.light, pts=HEX); gown(k, w, w.robe, w.hem, front=w.front, fw=19, side=w.side, sa=36, brac=w.brown, back=w.blue, sleeve=None, shoe=w.robe); k.cape(w.cape)


# ═════════ Incarnate: plum and white silk scrolled in gold, white wings of stiff cloth at the cheeks and shoulders ═════════
_ip, _iw, _ig = 0x4a1c44, 0xe8dce8, 0xd8a83c
@tier('priest4', glow=0xffd890, plum=framed(scrolls(woven(_ip, 1, folds=2), 0xc890c0, reps=1), _ig, 0.04), white=framed(worn(_iw, 2, 0.68, 1.1, 0.4), 0x7a3a70, 0.1), silk=scrolls(woven(0xb8acc8, 3, folds=4), 0x8a7aa8, reps=3), rim=rolled(_ig), gold=worn(_ig, 4, 0.6, 1.2), hem=embroidered(woven(0x6a2a60, 5), _ig, 7), front=framed(loops(woven(_ip, 6, folds=2), 0xd8a0d0, n=2), _ig, 0.07), under=woven(0x3a1a38, 7), glove=hide(0x2c2030, 8), dark=DK, throat=worn(0xf0d8a0, 9, 0.7, 1.1), glow_g=bright(0xffe0a0), cape=cape_cloth(woven(0x4a1c44, 10, folds=3), _ig, mark_sun))
def incarnate(k, w):
    hx, hy = k.hc
    circlet(k, w.gold, w.rim, w.glow_g, z=1.85, h=0.03)
    with k.on('head', 'metal') as p:  # wings of white rising past the cheeks from a gold hinge, a second pair behind
        for q in (-1, 1):
            for (dy, z, L, W, lean) in ((-0.16, 1.5, 0.62, 0.13, 0.35), (0.08, 1.56, 0.56, 0.12, 0.6)): plaque(p, w.white, w.rim, [(-W * 0.6, -0.16), (W * 0.5, -0.2), (W, 0.16), (W * 0.5, L * 0.7), (-W * 0.5, L), (-W, L * 0.4)], (0.5 * q, hy + dy + 0.1, z), (q, 0.35, 0), (lean * q * 0.6, 0.1, 1), HEAD, thick=0.04, rim_w=0.026)
            ball(p, w.gold, (0.47 * q, hy - 0.16, 1.46), (0.05, 0.07, 0.07), HEAD, rings=5, sides=8)
        sheet(p, w.plum, HEAD, k.HD(0.42, 0.44, [(1.42, 0.98), (1.28, 1.02), (1.14, 1.16)], 48, 312), ns=16, rim=w.rim, top_rim=True, rim_w=0.022)
    k.lames(2, 0.19, w.plum, w.rim, sleeve=w.silk)
    with k.on('shoulders', 'metal', True, True) as p:
        for i, (r, n) in enumerate(((0.35, w.white), (0.29, w.plum), (0.23, w.white))): sheet(p, n, SHO, Sheet(Q + AX * (0.085 * i - 0.05), AX, FRONT, r * 1.12, r, [(r * 0.5, 0.4), (r * 0.4, 0.72), (r * 0.18, 0.96), (-r * 0.12, 1.12), (-r * 0.2, 1.2)], 0, 360), ns=12, rim=w.rim, rim_w=0.022, rim_h=0.012, cap=r * 0.53)
        plaque(p, w.white, w.rim, [(-0.1, -0.05), (0.14, -0.1), (0.42, 0.12), (0.5, 0.3), (0.2, 0.2), (-0.08, 0.16)], Q + V(0.0, 0.08, 0.1), (1, 0.15, 0), (0, 0, 1), SHO, thick=0.035, rim_w=0.018)
        diamond(p, w.gold, w.rim, Q + V(0.14, -0.28, 0.06), (0.1, -1, 0), UP, 0.07, 0.09, SHO)
    k.gem('shoulders', w.glow_g, Q + V(0.142, -0.305, 0.06), (0.03, 0.02, 0.04), SHO, True, True)
    F, G, B = trunk(k, w, m='matte', breast=w.plum, back=w.plum, belt=w.gold, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.gold)
    with k.on('chest', 'metal') as p: emblem(p, w.throat, G, 1.1, 0, 0.12, 0.1, CHEST, w.rim, out=0.02, pts=((-1, 0.8), (-0.6, -0.4), (0, -1), (0.6, -0.4), (1, 0.8)))
    badge(k, w, B, w.gold, w.glow_g, r=(0.1, 0.075), pts=HEX); gown(k, w, w.silk, w.hem, front=w.front, fw=22, sleeve=w.silk, lining=w.plum, brac=None, wide=0.21, shoe=w.under); k.cuff(w.plum, w.rim); k.cape(w.cape)


# ═════════ Voidheart: a hood with a face of blue fire, bronze talons clutching up from the shoulders, a vortex at the breast, thorned scrollwork on violet ═════════
_vp, _vb, _vf = 0x33204a, 0xb0987a, 0x4040ff
@tier('warlock4', glow=0x5a5aff, plate=framed(flow(worn(_vp, 1, 0.5, 1.3), _vb, n=2, seed=7, w=0.09, halo=0.0), _vb, 0.05), rim=rolled(_vb), talon=fade(worn(0x8a7058, 2, 0.5, 1.2), 0xe8d8b8, 0.6), hood=scrolls(woven(0x2a1a3e, 3, folds=3), 0x5a4478, reps=3), robe=flow(woven(0x2c1c38, 4, folds=4), 0x8a745c, n=3, seed=11, w=0.07, halo=0.0, cu=4, cv=4), hem=framed(woven(0x3a2850, 5), _vb, 0.12), front=framed(chevrons(woven(0x2a1a38, 6, folds=2), (_vb,), n=4, w=0.07, slope=-1.0), _vb, 0.08), under=woven(0x1e142a, 7), glove=hide(0x2a2028, 8), dark=lambda u, v: hexc(0x0a0830)[None, None] * (0.6 + 0.8 * v), fire_g=lambda u, v: hexc(0x2030e0)[None, None] * (0.12 + 1.2 * np.exp(-((u - 0.5) / 0.26) ** 2 - ((v - 0.6) / 0.3) ** 2)), core_g=bright(0xd0d8ff), violet=worn(0x6a4ab8, 9, 0.5, 1.4), cape=cape_cloth(woven(0x24163a, 10, folds=3), _vb, mark_star))
def voidheart(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.16, tip=(0, 0.14), deep=0.05, a=0.95, r=0.03); k.mantle(w.hood, w.rim, a=18); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86)))
    with k.on('head', 'glow') as p:
        sheet(p, w.fire_g, HEAD, k.HD(0.4, 0.475, [(1.86, 0.92), (1.7, 1.0), (1.5, 0.98), (1.3, 0.86)], -34, 34), ns=8, thick=0.004)
        for q in (-1, 1): ball(p, w.core_g, (0.115 * q, hy - 0.485, 1.68), (0.06, 0.03, 0.032), HEAD, rings=5, sides=8)
    with k.on('head', 'metal') as p:
        for a, L in ((-62, 0.3), (-32, 0.36), (0, 0.44), (32, 0.36), (62, 0.3)): t = math.radians(a); great_horn(p, w.talon, (0.41 * math.sin(t), hy - 0.43 * math.cos(t), 1.93), (math.sin(t) * 0.5, -math.cos(t) * 0.4, 1), L, 0.045, HEAD, curl=(-math.sin(t) * 0.5, 0.5 * math.cos(t), 0), sides=6, n=5)
    k.lames(3, 0.19, w.plate, w.rim, sleeve=w.under, m='metal'); C = k.cap(w.plate, w.rim, 0.27, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # a hand of talons round each shoulder's rim, turned up and in
        for a, L in ((-78, 0.46), (-38, 0.6), (4, 0.7), (46, 0.64), (88, 0.5)): t = math.radians(a); great_horn(p, w.talon, Q + V(0.2 * math.cos(t), 0.22 * math.sin(t), 0.02), (math.cos(t) * 1.1, math.sin(t), 0.35), L, 0.062, SHO, curl=(-math.cos(t) * 1.3, -math.sin(t) * 0.8, 1.5), sides=7, n=8, bands=((0.1, w.rim, 1.25, 0.08),))
        jags(p, w.plate, C, -0.03, [(a, 0.2) for a in (-60, -20, 20, 60)], 0.12, 0.14, SHO, d=(1, -0.5), t=0.04)
    F, G, B = trunk(k, w, waist=None, belt=w.plate, breast=w.plate, collar=w.plate, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.hood)
    with k.on('chest', 'metal') as p:
        at = G.at(0, *G.row_at(1.03), 0.03); emblem(p, w.violet, G, 1.03, 0, 0.115, 0.115, CHEST, w.rim, out=0.03, pts=DISC)
        for i in range(8): t = math.pi * i / 4 + 0.2; great_horn(p, w.talon, at + V(0.12 * math.cos(t), 0.015, 0.12 * math.sin(t)), (math.cos(t), -0.35, math.sin(t)), 0.1, 0.022, CHEST, sides=5, n=2)
    with k.on('chest', 'glow') as p: ball(p, w.fire_g, at + V(0, -0.01, 0), (0.07, 0.03, 0.07), CHEST, rings=6, sides=10); ball(p, w.core_g, at + V(0, -0.035, 0), (0.026, 0.018, 0.026), CHEST, rings=4, sides=8)
    badge(k, w, B, w.plate, pts=CREST, r=(0.12, 0.1)); C = gown(k, w, w.robe, w.hem, front=w.front, fw=15, side=w.plate, sa=34, sw=11, brac=w.plate, back=w.plate, m='metal', shoe=w.rim)
    with k.on('hands', 'metal', True) as p: jags(p, w.talon, C, 0.09, [(-45, 0.12), (0, 0.2), (45, 0.12)], 0.1, 0.09, la(), d=(1, 0.6), t=0.03)
    k.cape(w.cape)


# ═════════ Cyclone: storm-blue steel lined in white, a closed mask under a tall wave of a crest, shoulders like shells opened on white light ═════════
_cy, _cw, _cb = 0x6a8aa8, 0xd8e8f0, 0x3a5a70
@tier('shaman4', glow=0xa8f0ff, plate=framed(scrolls(worn(_cy, 1, 0.5, 1.2), _cw, reps=1), _cw, 0.05), rim=rolled(0xc8d8e4), white=worn(_cw, 2, 0.6, 1.1), steel=framed(edged(worn(0x8aa4bc, 3)), _cw, 0.05), mail=scales(0x3e5a6c, 0x8aa8b8, 10, 9), robe=scrolls(scales(0x38586c, 0x5a8098, 9, 10), 0x9ac0d0, reps=4), hem=framed(scrolls(woven(0x54707e, 4), _cw, reps=6), _cw, 0.12), front=framed(scrolls(worn(0x7a6a4c, 5), _cw, reps=1), _cw, 0.08), under=hide(0x2c4050, 6), glove=hide(0x3a4e60, 7), dark=DK, gem_g=bright(0xa0fff4), light_g=bright(0xd8f8ff), breast=framed(scrolls(worn(0x9ab4c8, 8, 0.55, 1.15), 0x2a5a78, reps=1), _cw, 0.05), belt=framed(hide(0x5a4c38, 9), _cw, 0.1), cape=cape_cloth(woven(0x2e4c60, 10, folds=3), _cw, mark_star))
def cyclone(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.steel, w.rim, cheek=w.plate, dark=w.dark, open_=9, keel=0.07)
    with k.on('head', 'metal') as p:
        for q, L, W in ((1, 0.34, 0.1), (-1, 0.26, 0.09)): plaque(p, w.white, w.rim, [(-0.02, -0.04), (W, -0.05), (W * 1.5, L * 0.4), (W * 0.9, L * 0.75), (W * 1.7, L * 1.05), (W * 0.2, L * 0.95), (-0.02, L * 0.5)], (0, hy - 0.36, 1.98), (q, 0, 0), (0, 0.12, 1), HEAD, thick=0.06, rim_w=0.02)
        plaque(p, w.plate, w.rim, [(-0.14, 0), (0.14, 0), (0.1, 0.3), (0.02, 0.58), (-0.08, 0.32)], (0, hy - 0.28, 1.98), (1, 0, 0), (0, 0.2, 1), HEAD, thick=0.06, rim_w=0.022)
        plaque(p, w.white, w.rim, [(0, -0.2), (0.06, 0), (0.13, 0.22), (0, 0.12), (-0.13, 0.22), (-0.06, 0)], (0, hy - 0.575, 1.86), (1, 0, 0), (0, 0.2, 1), HEAD, thick=0.04, rim_w=0.016)
        for q in (-1, 1): plaque(p, w.white, w.rim, [(0, -0.07), (0.3, -0.12), (0.5, 0.06), (0.24, 0.05), (0, 0.09)], (0.44 * q, hy - 0.08, 1.8), (0.4 * q, 0.75, 0.45), (0, -0.45, 0.75), HEAD, thick=0.035, rim_w=0.018)
    eyes(k, w.light_g, r=0.036)
    k.lames(3, 0.2, w.steel, w.rim, sleeve=w.mail, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # a scallop: ribs fanned behind the light, a deep lip curled up under it
        sheet(p, w.plate, SHO, Sheet(Q + V(0.02, 0, -0.02), AX, FRONT, 0.34, 0.33, [(0.13, 0.45), (0.08, 0.75), (0.02, 0.98), (0.07, 1.12)], 0, 360), ns=16, rim=w.rim, rim_w=0.04, rim_h=0.02, cap=0.14)
        fan(p, w.steel, w.rim, Q + V(-0.03, 0.15, 0.06), ((100, 0.44), (72, 0.5), (45, 0.5), (18, 0.44)), 0.12, SHO, back=0.12)
        great_horn(p, w.white, Q + V(0.25, 0.0, 0.0), (1, 0, 0.0), 0.3, 0.075, SHO, curl=(-0.2, 0, 1.1), sides=7, n=5, squash=(1.6, 0.6))
    with k.on('shoulders', 'glow', True, True) as p:
        for a, L in ((112, 0.22), (84, 0.28), (57, 0.3), (30, 0.26)): t = math.radians(a); great_horn(p, w.light_g, Q + V(0.0, 0.04, 0.12), (math.cos(t), 0, math.sin(t)), L, 0.05, SHO, sides=5, n=4, squash=(1, 0.5))
    F, G, B = trunk(k, w, waist=w.steel, wrim=w.rim, collar=w.steel, belt=w.belt, h=0.1, pouch=w.belt)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(0.98), 0.045), (0.05, 0.028, 0.06), CHEST); badge(k, w, B, w.white, w.gem_g, pts=CREST, r=(0.12, 0.1))
    gown(k, w, w.robe, w.hem, front=w.front, fw=17, side=w.steel, sa=38, sw=13, brac=w.steel, back=w.steel, m='metal', hem_h=0.2, shoe=w.steel); k.cape(w.cape)
