# Tier 7 (Nether Rift LXXX's), Northrend's first: Dreadnaught, Redemption, Bonescythe, Cryptstalker, Dreamwalker, Frostfire,
# Faith, Plagueheart and Earthshatter come again in new shapes (tiers.py builds them; tierkit.py and tierkin.py have the parts).
from tierkin import *
SETS = {}; tier = register(SETS)


# ═════════ Dreadnaught: blue-black steel, a spike up from the brow, blades for shoulders hooked down at the points, a screaming face on the breast ═════════
_d, _dg = 0x3a3e4e, 0xb89850
@tier('knight7', glow=0xffd860, plate=framed(flow(worn(_d, 1, 0.55, 1.35), 0x6a7088, n=2, seed=21, w=0.05, halo=0.0), 0x6e748a, 0.05), blade=framed(edged(worn(0x444a60, 2, 0.5, 1.4)), 0x8a90a8, 0.07, 0.012), rim=rolled(0x767c92), gold=worn(_dg, 3, 0.6, 1.2), black=worn(0x24252e, 4, 0.55, 1.35), face=worn(0x8a7a8e, 5, 0.5, 1.3), red=worn(0xa81818, 6, 0.55, 1.3), maroon=framed(worn(0x5a2228, 7, 0.55, 1.3), _dg, 0.06), under=worn(0x26232c, 8), glove=worn(0x34343e, 9, 0.6, 1.3), dark=DK, breast=framed(edge_line(worn(0x383a4a, 10, 0.55, 1.3), _dg, ((0.25, 0.03),)), _dg, 0.05), eye_g=bright(0xd8ecff), glow_g=bright(0xffd040), cape=cape_cloth(woven(0x24242e, 11, folds=3), 0x8a2020, mark_skull))
def dreadnaught(k, w):
    hx, hy = k.hc
    helm(k, w.plate, w.rim, cheek=w.plate, dark=w.dark, brow=w.blade, open_=12, keel=0.13); eyes(k, w.eye_g, r=0.036)
    with k.on('head', 'metal') as p:
        great_horn(p, w.blade, (0, hy - 0.46, 1.96), (0, -0.05, 1), 0.62, 0.075, HEAD, sides=6, n=5, squash=(0.6, 1.0), power=0.8, bands=((0.06, w.gold, 1.3, 0.1),)); plaque(p, w.gold, w.rim, [(-0.04, -0.22), (0.04, -0.22), (0.08, 0.1), (0, 0.18), (-0.08, 0.1)], (0, hy - 0.6, 1.82), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.04, rim_w=0.014)
        for q in (-1, 1): great_horn(p, w.black, (0.38 * q, hy - 0.1, 1.95), (1 * q, 0, 0.4), 0.3, 0.09, HEAD, curl=(-0.9 * q, 0, 1.2), sides=6, n=5, power=0.5); plaque(p, w.blade, w.rim, [(0, -0.12), (0.2, -0.05), (0.26, 0.2), (0.08, 0.12), (0, 0.14)], (0.42 * q, hy + 0.05, 1.82), (0.7 * q, 0.7, 0), UP, HEAD, thick=0.03, rim_w=0.016)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the wing: a tall board in, two more lapping it, each point hooked out and down
        for x, y, z, s in ((0.0, 0.14, 0.04, 1.0), (0.1, 0.05, -0.03, 0.78), (0.17, -0.05, -0.09, 0.58)): plaque(p, w.blade, w.rim, [(px * s, pz * s) for px, pz in ((-0.14, -0.05), (0.2, -0.1), (0.42, 0.06), (0.74, -0.2), (0.66, 0.16), (0.5, 0.44), (0.34, 0.8), (0.2, 0.5), (-0.02, 0.34))], Q + V(x, y, z), (1, 0.12, 0), (0, 0, 1), SHO, thick=0.045, rim_w=0.028)
        for x, z in ((0.14, 0.2), (0.3, 0.16)): diamond(p, w.gold, w.rim, Q + V(x, 0.09, z), (0, -1, 0), (0.4, 0, 1), 0.035, 0.08, SHO)
        great_horn(p, w.black, Q + V(0.18, -0.12, -0.04), (1, -0.3, 0), 0.34, 0.06, SHO, curl=(-0.2, 0, -0.9), sides=6, n=5)
    F, G, B = trunk(k, w, waist=w.black, wrim=w.rim, collar=w.plate, belt=w.black, h=0.1, skirt=[w.plate, w.maroon, w.plate], L=0.24)
    with k.on('chest', 'metal') as p:  # the face: a brow, cheeks drawn long, its mouth wide open and red
        c = G.at(0, *G.row_at(1.02), 0.02); plaque(p, w.face, w.face, [(-0.1, 0.12), (0, 0.15), (0.1, 0.12), (0.13, 0.03), (0.09, -0.12), (0.05, -0.23), (-0.05, -0.23), (-0.09, -0.12), (-0.13, 0.03)], c, (1, 0, 0), UP, SPINE, thick=0.045, rim_w=0.03, rim_h=0.0); plaque(p, w.dark, w.dark, [(0, 0.02), (0.05, -0.05), (0.05, -0.16), (0, -0.2), (-0.05, -0.16), (-0.05, -0.05)], c + V(0, -0.03, 0), (1, 0, 0), UP, SPINE, thick=0.025, rim_w=0.003, rim_h=0); plaque(p, w.red, w.red, [(0.03, -0.06), (0.03, -0.14), (0, -0.18), (-0.03, -0.14), (-0.03, -0.06)], c + V(0, -0.045, 0), (1, 0, 0), UP, SPINE, thick=0.02, rim_w=0.003, rim_h=0)
        for q in (-1, 1): plaque(p, w.gold, w.rim, [(-0.02, 0.18), (0.02, 0.18), (0.022, -0.12), (0, -0.18), (-0.022, -0.12)], G.at(33 * q, *G.row_at(1.0), 0.03), (1, 0.45 * q, 0), (-0.25 * q, 0, 1), CHEST, thick=0.02, rim_w=0.006)
    for q in (-1, 1): k.gem('chest', w.glow_g, c + V(0.052 * q, -0.045, 0.055), (0.03, 0.018, 0.026), SPINE)
    badge(k, w, B, w.red, pts=((-1.2, 0.5), (1.2, 0.5), (0.6, -0.7), (0, -1.1), (-0.6, -0.7)), r=(0.09, 0.075)); C, N = limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.plate, plates=w.glove, kk=1.3, r=0.155, flare=1.45, bflare=1.45)
    for q in (-1, 1): k.gem('feet', w.glow_g, N.at(16 * q, *N.row_at(0.31), 0.02), (0.022, 0.014, 0.022), ll(), True)
    k.cape(w.cape)


# ═════════ Redemption: gold leaf over jade, a half helm winged at the temples, white pinions edged in gold rising from the shoulders ═════════
_rg, _rj = 0xc89a30, 0x3ad0a0
@tier('paladin7', glow=0x90ffe0, gold=framed(chevrons(worn(_rg, 1, 0.55, 1.25), (0xf4d880, 0x7a5a1c), n=3, w=0.07, slope=-0.9), 0xf0cc60, 0.06), plate=framed(edged(worn(0xb88a2c, 2, 0.55, 1.25)), 0xf0cc60, 0.05), rim=rolled(0xe8c058), jade=framed(worn(_rj, 3, 0.55, 1.45), 0xb8ffe0, 0.08), wing=framed(edge_line(worn(0xe0dcd0, 4, 0.7, 1.12), _rj, ((0.12, 0.07),)), 0xd8a838, 0.09), under=worn(0x6a4c1c, 5), glove=worn(0x9a7430, 6, 0.6, 1.25), dark=DK, breast=framed(leaves(0xd8b04a, 0xf8e4a0, 3, 5), 0xf0cc60, 0.05), eye_g=bright(0xe8ffff), gem_g=bright(0x70ffd0), cape=cape_cloth(woven(0x2a7a62, 7, folds=3), 0xe8c058, mark_sun))
def redemption(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, top=2.14, keel=0.04, low=1.8); k.sides(p, w.gold, a=70, rim=w.rim)
        for q in (-1, 1):
            sheet(p, w.gold, HEAD, k.HD(0.45, 0.505, [(1.98, 0.86, 0.02), (1.86, 1.02, 0.05), (1.74, 1.05, 0.07)], *sorted((q * 1, q * 92)), keel=0.09, kw=46), ns=8, rim=w.rim, top_rim=True, rim_w=0.022)
            sheet(p, w.gold, HEAD, k.HD(0.45, 0.505, [(1.64, 1.04, 0.04), (1.5, 1.04, 0.03), (1.38, 0.99, 0.0)], *sorted((q * 30, q * 92)), keel=0.0), ns=6, rim=w.rim, top_rim=True, rim_w=0.022)
            for i, (a, L) in enumerate(((78, 0.44), (56, 0.4), (32, 0.34))): t = math.radians(a); plaque(p, w.wing if i == 0 else w.gold, w.rim, [(0, -0.05), (L * 0.6, -0.085), (L, 0.02), (L * 0.6, 0.06), (0, 0.05)], (0.34 * q, hy - 0.36, 1.84), (math.cos(t) * q, 0.3, math.sin(t)), (-math.sin(t) * q, 0, math.cos(t)), HEAD, thick=0.03, rim_w=0.016)
        plaque(p, w.gold, w.rim, [(-0.035, -0.26), (0.035, -0.26), (0.05, 0.0), (0.09, 0.16), (0, 0.26), (-0.09, 0.16), (-0.05, 0.0)], (0, hy - 0.59, 1.84), (1, 0, 0), (0, 0.13, 1), HEAD, thick=0.045, rim_w=0.016)
    k.gem('head', w.gem_g, (0, hy - 0.61, 1.96), (0.034, 0.022, 0.05), HEAD); eyes(k, w.eye_g, z=1.68, r=0.032, y=0.5)
    k.lames(3, 0.2, w.gold, w.rim, sleeve=w.under, m='metal'); k.cap(w.gold, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for a, L, W in ((64, 0.72, 0.13), (46, 0.84, 0.14), (28, 0.76, 0.12), (12, 0.56, 0.1)): blade(p, w.wing, w.rim, Q + V(-0.02, 0.1 + a * 0.0008, 0.04), a, L, W, SHO, hook=0.7, thick=0.04, rim_w=0.028)
        for a, L in ((100, 0.26), (58, 0.3), (18, 0.26)): blade(p, w.jade, w.rim, Q + V(0.04, -0.06, 0.08), a, L, 0.08, SHO, thick=0.05, rim_w=0.016)
        for a in (-60, -20, 20): t = math.radians(a); blade_geo(p, w.gold, Q + V(0.25 * math.cos(t), 0.27 * math.sin(t), 0.02), V(math.cos(t), math.sin(t), 0.1), V(-math.sin(t), math.cos(t), 0), 0.24, 0.15, t=0.04, bones=SHO)
    k.gem('shoulders', w.gem_g, Q + V(0.1, -0.29, 0.02), (0.06, 0.03, 0.06), SHO, True, True)
    F, G, B = trunk(k, w, waist=w.gold, wrim=w.rim, collar=w.plate, belt=w.plate, h=0.09, skirt=[w.gold, w.jade, w.gold], L=0.24)
    with k.on('chest', 'metal') as p: emblem(p, w.gold, G, 1.02, 0, 0.17, 0.14, CHEST, w.rim, out=0.03, pts=CREST); diamond(p, w.jade, w.rim, G.at(0, *G.row_at(1.04), 0.05), (0, -1, 0), UP, 0.045, 0.08, CHEST)
    badge(k, w, B, w.gold, w.gem_g, pts=HEX, r=(0.11, 0.08)); C, N = limbs(k, w, brac=w.gold, thigh=w.gold, knee=w.gold, greave=w.gold, toe=w.gold, kk=1.3, r=0.158, flare=1.5, bflare=1.5)
    with k.on('feet', 'metal', True) as p: diamond(p, w.jade, w.rim, N.at(0, *N.row_at(0.29), 0.025), (0, -1, 0), UP, 0.045, 0.075, ll())
    with k.on('hands', 'metal', True) as p: [blade_geo(p, w.jade, V(0.54, y, 1.107 + 0.155), V(1, 0, 0.2), V(0, 1, 0), 0.14, 0.06, t=0.03, bones=la()) for y in (-0.05, 0.05)]
    k.cape(w.cape)


# ═════════ Bonescythe: midnight leather laced in gold, a pale mask to the eyes with two long pins above it, round shoulders bossed with gold ═════════
_bn, _bg = 0x24304e, 0xd8a830
@tier('rogue7', glow=0x80e0ff, navy=framed(flow(hide(_bn, 1, 0.55, 1.35), _bg, n=2, seed=22, w=0.05, halo=0.0), _bg, 0.05), rim=rolled(0xe0b038), mask=framed(worn(0xc8ccd0, 2, 0.6, 1.15), 0x8a94a4, 0.05), pin=worn(0xc87a58, 3, 0.55, 1.2), gold=worn(_bg, 4, 0.6, 1.2), boss=framed(worn(0x2c3a5e, 5, 0.55, 1.5), _bg, 0.14), blue=framed(hide(0x2e5a88, 6), _bg, 0.06), under=hide(0x1c243c, 7), glove=hide(0x24304a, 8), dark=DK, breast=framed(flow(hide(0x26345a, 9), _bg, n=3, seed=23, w=0.05, halo=0.0), _bg, 0.05), white=bone(0xf0ece0, 10), eye_g=bright(0x90e8ff), boot=framed(flames(hide(0x2c4470, 11), (_bg, 0xf0d070), reps=2, h=0.6), _bg, 0.05), cape=cape_cloth(woven(0x1c2642, 12, folds=3), _bg, mark_star))
def bonescythe(k, w):
    hx, hy = k.hc
    M = visor(k, w.mask, w.rim, z=(1.66, 1.52, 1.36, 1.2), a=88, keel=0.1)
    with k.on('head', 'metal') as p:
        S_ = k.HD(0.44, 0.49, [(1.93, 0.94, 0.0), (1.84, 1.02, 0.03), (1.76, 1.03, 0.06)], -100, 100, keel=0.06); sheet(p, w.mask, HEAD, S_, ns=14, rim=w.rim, top_rim=True, rim_w=0.02)
        for q in (-1, 1):
            great_horn(p, w.pin, (0.17 * q, hy - 0.46, 1.9), (0.42 * q, -0.1, 1), 0.52, 0.03, HEAD, curl=(-0.15 * q, 0, 0), sides=6, n=5); plaque(p, w.gold, w.rim, [(-0.02, -0.03), (0.16, 0.05), (0.2, 0.16), (0.05, 0.1), (-0.03, 0.05)] if q > 0 else [(0.02, -0.03), (0.03, 0.05), (-0.05, 0.1), (-0.2, 0.16), (-0.16, 0.05)], (0.03 * q, hy - 0.535, 1.84), (1, 0.4 * q, 0), UP, HEAD, thick=0.03, rim_w=0.012)
            for z in (1.46, 1.38): spine_tube(p, w.dark, [M.at(9 * q, *M.row_at(z), 0.006), M.at(24 * q, *M.row_at(z + 0.035), 0.006)], [0.01, 0.005], HEAD, sides=4)
    eyes(k, w.eye_g, z=1.68, r=0.034, y=0.5)
    k.lames(3, 0.2, w.navy, w.rim, sleeve=w.under, m='metal'); C_ = k.cap(w.navy, w.rim, 0.34, m='metal', h=0.7)
    with k.on('shoulders', 'metal', True, True) as p:  # bosses all over it, bands of gold between, three white spikes
        for a in (-80, -40, 0, 40, 80, 120): P = C_.at(a + 0, *C_.row_at(0.02), 0.0); n = (P - Q).normalized(); X = n.cross(AX).normalized(); plaque(p, w.boss, w.rim, [(x * 0.085, y * 0.085) for x, y in HEX], P + n * 0.02, X, AX, SHO, thick=0.05, rim_w=0.018)
        for a in (-60, 0, 60): P = C_.at(a, *C_.row_at(0.14), 0.0); n = ((P - Q) + AX * 0.1).normalized(); X = n.cross(AX).normalized(); plaque(p, w.boss, w.rim, [(x * 0.075, y * 0.075) for x, y in HEX], P + n * 0.02, X, n.cross(X) * -1, SHO, thick=0.05, rim_w=0.018)
    with k.on('shoulders', 'matte', True, True) as p: [great_horn(p, w.white, Q + V(0.14 * math.cos(t), 0.16 * math.sin(t), 0.17), (math.cos(t) * 0.8, math.sin(t) * 0.8, 1), 0.2, 0.04, SHO, sides=6, n=3) for t in (-1.2, 0.0, 1.2)]
    F, G, B = trunk(k, w, waist=w.navy, wrim=w.rim, collar=w.navy, belt=w.navy, h=0.1, skirt=[w.boot, w.navy, w.boot], L=0.24)
    with k.on('chest', 'metal') as p:
        plaque(p, w.white, w.gold, [(-0.13, 0.17), (-0.04, 0.12), (0, 0.17), (0.04, 0.12), (0.13, 0.17), (0.05, 0.05), (0.03, -0.12), (0, -0.24), (-0.03, -0.12), (-0.05, 0.05)], G.at(0, *G.row_at(1.0), 0.03), (1, 0, 0), UP, SPINE, thick=0.035, rim_w=0.016)
    with k.on('waist', 'metal') as p:
        for q in (-1, 1): jags(p, w.gold, B, 0.66, [(q * 18, 0.17), (q * 34, 0.22), (q * 52, 0.17)], 0.1, 0.08, HIPS, d=(-1, 0.15), t=0.03)
    badge(k, w, B, w.gold, w.eye_g, pts=HEX, r=(0.1, 0.075)); C, N = limbs(k, w, brac=w.boot, thigh=w.navy, knee=w.blue, greave=w.boot, toe=w.navy, r=0.148, flare=1.4, bflare=1.4, kk=1.15)
    with k.on('hands', 'metal', True) as p: jags(p, w.gold, C, 0.08, [(-35, 0.1), (0, 0.16), (35, 0.1)], 0.1, 0.05, la(), d=(1, 0.5), t=0.025)
    k.cape(w.cape)


# ═════════ Cryptstalker: soot-dark mail over embers, a fanged beast's face with red eyes, horned shoulders trailing violet smoke ═════════
_cs, _cr = 0x4a3034, 0xd8481c
@tier('archer7', glow=0x806898, plate=framed(rock(_cs, _cr, 1, 0.6), 0x8a6a64, 0.05), hidep=hide(0x5a3832, 2, 0.5, 1.25), rim=rolled(0x8a6a62), horn=fade(ringed(0x4a363a, 0x2a1e22, 9), 0x9a8078, 0.8), bone=bone(0xc0a898, 3), mail=scales(0x3a2a2e, 0x7a4a40, 9, 7), under=hide(0x2a2024, 4), glove=hide(0x3a2a2c, 5), dark=DK, eye_g=bright(0xff3018), coal_g=lambda u, v: hexc(0xff6420)[None, None] * (0.7 + 0.5 * v), smoke_g=lambda u, v: hexc(0x7028f0)[None, None] * (1.1 - 0.6 * v), breast=framed(rock(0x4e3436, 0xf0641c, 6, 1.0), 0x8a6a64, 0.05), cape=cape_cloth(woven(0x2e2024, 7, folds=3), 0xb04428, mark_skull))
def cryptstalker(k, w):
    hx, hy = k.hc
    with k.on('head', 'matte') as p:  # a hide mask: heavy brow, a blunt muzzle, fangs, small horns
        k.skullcap(p, w.hidep, top=2.13, low=1.8); k.sides(p, w.plate, a=80, rim=w.rim)
        B = k.HD(0.45, 0.51, [(1.96, 0.9, 0.0), (1.86, 1.03, 0.04), (1.76, 1.04, 0.07)], -92, 92, keel=0.06); sheet(p, w.plate, HEAD, B, ns=14, rim=w.rim, top_rim=True, rim_w=0.022); M = k.HD(0.45, 0.51, [(1.64, 1.0, 0.04), (1.52, 1.04, 0.1), (1.4, 0.98, 0.1), (1.26, 0.8, 0.03)], -86, 86, keel=0.08, kw=30); sheet(p, w.hidep, HEAD, M, ns=14, rim=w.rim, rim_w=0.02)
        spine_tube(p, w.hidep, [V(0, hy - 0.53, 1.84), V(0, hy - 0.62, 1.68), V(0, hy - 0.66, 1.58)], [0.05, 0.07, 0.085], HEAD, sides=8)
        spine_tube(p, w.dark, [M.at(a, *M.row_at(1.42 + abs(a) * 0.0012), 0.004) for a in (-30, -15, 0, 15, 30)], [0.012, 0.04, 0.045, 0.04, 0.012], HEAD, sides=6)
        for a, L in ((-20, 0.13), (-9, 0.09), (9, 0.09), (20, 0.13)): great_horn(p, w.bone, M.at(a, *M.row_at(1.47), 0.03), (0, -0.15, -1), L, 0.022, HEAD, sides=6, n=3); great_horn(p, w.bone, M.at(a * 0.7, *M.row_at(1.37), 0.035), (0, -0.15, 1), L * 0.7, 0.02, HEAD, sides=6, n=3)
        for q in (-1, 1): great_horn(p, w.horn, (0.3 * q, hy - 0.16, 2.0), (0.6 * q, 0, 1), 0.34, 0.075, HEAD, curl=(-0.5 * q, -0.3, 0), sides=7, n=5); great_horn(p, w.horn, (0.42 * q, hy - 0.1, 1.72), (1 * q, 0.1, 0.0), 0.24, 0.055, HEAD, curl=(0, 0, 0.7), sides=7, n=4)
    k.inside(w.dark, a=80); eyes(k, w.eye_g, r=0.04)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.mail); k.cap(w.plate, w.rim, 0.31)
    with k.on('shoulders', 'matte', True, True) as p:
        for x, y, d, L, r in ((0.02, 0.06, (0.25, 0, 1), 0.62, 0.1), (0.16, 0.08, (0.7, 0, 0.8), 0.5, 0.08), (0.16, -0.12, (1, -0.35, 0.1), 0.38, 0.07), (0.05, -0.2, (0.6, -0.9, 0.4), 0.26, 0.055), (0.2, 0.1, (1, 0.3, -0.05), 0.36, 0.065)): great_horn(p, w.horn, Q + V(x, y, 0.06), d, L, r, SHO, curl=(-0.45, 0, 0.55), sides=7, n=7, bands=((0.08, w.rim, 1.25, 0.1),))
        for x in (-0.06, 0.04, 0.14): great_horn(p, w.bone, Q + V(x, -0.29, 0.04), (0.1, -0.3, -1), 0.15, 0.026, SHO, sides=6, n=3)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, L, c in ((0.12, 0.2, 0.7, -0.5), (0.24, 0.18, 0.62, 0.5), (0.34, 0.14, 0.46, -0.4), (0.02, 0.22, 0.5, 0.4)): great_horn(p, w.smoke_g, Q + V(x, y, 0.0), (0.35, 0.1, 1), L, 0.07, SHO, curl=(c, 0, 0.2), sides=6, n=7)
    F, G, B = trunk(k, w, m='matte', back=w.plate, collar=w.hidep, belt=w.glove, h=0.1, skirt=[w.plate, w.mail, w.plate], L=0.24)
    with k.on('chest') as p:
        spine_tube(p, w.dark, [G.at(a, *G.row_at(0.98 + abs(a) * 0.002), 0.005) for a in (-30, -15, 0, 15, 30)], [0.01, 0.035, 0.045, 0.035, 0.01], CHEST, sides=6)
        for a, L in ((-22, 0.13), (-8, 0.1), (8, 0.1), (22, 0.13)): great_horn(p, w.bone, G.at(a, *G.row_at(1.04), 0.03), (0, -0.2, -1), L, 0.024, CHEST, sides=6, n=3)
        for q in (-1, 1): plaque(p, w.plate, w.rim, [(-0.16, 0.0), (0.0, -0.05), (0.03, 0.02), (-0.13, 0.09)] if q < 0 else [(0.16, 0.0), (0.13, 0.09), (-0.03, 0.02), (0.0, -0.05)], G.at(9 * q, *G.row_at(1.12), 0.04), (1, 0.3 * q, 0), UP, CHEST, thick=0.03, rim_w=0.012)
    for a in (-28, -13, 13, 28): k.gem('chest', w.coal_g, G.at(a, *G.row_at(0.87), 0.012), (0.022, 0.014, 0.035), SPINE)
    badge(k, w, B, w.plate, w.coal_g, m='matte'); C, N = limbs(k, w, m='matte', brac=w.plate, thigh=w.plate, knee=w.plate, greave=w.hidep, toe=w.plate, r=0.15, flare=1.45, bflare=1.4, kk=1.3)
    with k.on('hands', 'matte', True) as p: great_horn(p, w.horn, (0.56, 0, 1.107 + 0.14), (0.4, 0, 1), 0.2, 0.05, la(), curl=(0.5, 0, 0), sides=6, n=4)
    k.cape(w.cape)


# ═════════ Dreamwalker: green and old gold, a mitre drawn to a point round a green stone, horns of gold at the shoulders with green fire over them ═════════
_dg, _dd = 0x2a6a2c, 0xc8a83c
@tier('druid7', glow=0x40ffa0, gold=framed(flow(worn(_dd, 1, 0.55, 1.2), 0xf0e088, n=2, seed=24, w=0.05, halo=0.0), 0xf0dc80, 0.05), rim=rolled(0xe0c454), green=framed(leaves(_dg, 0x5aa84a, 3, 5), _dd, 0.06), mitre=framed(flow(woven(0x2e7a34, 2, folds=2), 0xe0d070, n=3, seed=25, w=0.07, halo=0.0), 0xe0c454, 0.06), horn=fade(worn(0xd8b850, 3, 0.55, 1.2), 0x2a6a34, 0.75), robe=flow(woven(0x54642c, 4, folds=5), 0xd8bc4c, n=3, seed=26, w=0.06, halo=0.0), hem=framed(scrolls(woven(0x2e4a20, 5), 0xd8bc4c, reps=6), 0xe0c454, 0.12), front=framed(scales(0x1c7a44, 0x50d890, 5, 9), 0xe0c454, 0.12), under=woven(0x223a1c, 6), glove=hide(0x2a4424, 7), dark=DK, gem_g=bright(0x50ffb0), fire_g=lambda u, v: hexc(0x20f090)[None, None] * (1.1 - 0.5 * v), breast=framed(flow(woven(0x2c5a28, 8), 0xe0c860, n=3, seed=27, w=0.08, halo=0.0), 0xe0c454, 0.06), jade=framed(worn(0x2a9a78, 9, 0.55, 1.4), 0xe0c454, 0.1), cape=cape_cloth(woven(0x1e4a24, 10, folds=3), 0xe0c454, mark_leaf))
def dreamwalker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        S_ = k.HD(0.44, 0.49, [(2.42, 0.1, 0.1), (2.28, 0.38, 0.14), (2.12, 0.68, 0.12), (1.96, 0.92, 0.07), (1.82, 1.04, 0.03)], 0, 360, keel=0.07, kw=50); sheet(p, w.mitre, HEAD, S_, ns=18, rim=w.rim, rim_w=0.03, cap=2.5); k.sides(p, w.mitre, a=66, rim=w.rim)
        plaque(p, w.gold, w.rim, [(0, -0.2), (0.07, -0.06), (0.2, -0.02), (0.13, 0.1), (0.05, 0.12), (0, 0.32), (-0.05, 0.12), (-0.13, 0.1), (-0.2, -0.02), (-0.07, -0.06)], (0, hy - 0.54, 1.95), (1, 0, 0), (0, 0.4, 1), HEAD, thick=0.04, rim_w=0.018, warp=lambda x, y: 1.4 * x * x)
        for q in (-1, 1):  # the fans at its sides, long as an elf's ears
            for a, L in ((8, 0.44), (30, 0.36)): t = math.radians(a); plaque(p, w.gold, w.rim, [(0, -0.055), (L * 0.55, -0.07), (L, 0.02), (L * 0.55, 0.05), (0, 0.05)], (0.38 * q, hy - 0.24, 1.84), (math.cos(t) * q, 0.35, math.sin(t)), (-math.sin(t) * q, 0, math.cos(t)), HEAD, thick=0.028, rim_w=0.016)
            plaque(p, w.gold, w.rim, [(-0.06, 0.12), (0.06, 0.12), (0.05, -0.16), (0.0, -0.3), (-0.05, -0.16)], (0.38 * q, hy - 0.28, 1.6), (0.66 * -q, -0.75, 0), UP, HEAD, thick=0.03, rim_w=0.016)
    k.gem('head', w.gem_g, (0, hy - 0.565, 1.98), (0.05, 0.026, 0.07), HEAD); k.mantle(w.green, w.rim, a=30)
    k.lames(3, 0.2, w.green, w.rim, sleeve=w.under, m='metal'); k.cap(w.gold, w.rim, 0.32, m='metal', h=0.7)
    with k.on('shoulders', 'metal', True, True) as p:
        for x, y, d, L, r, c in ((0.0, 0.06, (0.15, 0, 1), 0.52, 0.1, (0.5, 0, 0)), (0.2, 0.06, (1, 0, 0.55), 0.44, 0.08, (0, 0, 0.8)), (0.22, -0.06, (1, -0.2, -0.15), 0.42, 0.08, (-0.3, 0, -0.9))): great_horn(p, w.horn, Q + V(x, y, 0.06), d, L, r, SHO, curl=c, sides=8, n=7, squash=(1, 0.7), bands=((0.08, w.rim, 1.2, 0.09),))
        plaque(p, w.jade, w.rim, [(-0.08, 0.06), (0.08, 0.06), (0.07, -0.16), (0, -0.28), (-0.07, -0.16)], Q + V(0.07, -0.32, -0.02), (1, 0.2, 0), (0.12, 0.2, 1), SHO, thick=0.035, rim_w=0.018)
    k.gem('shoulders', w.gem_g, Q + V(0.05, -0.29, 0.1), (0.055, 0.03, 0.05), SHO, True, True)
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.fire_g, Q + V(x, 0.02, 0.24), (t, 0, 1), L, 0.035, SHO, curl=(-0.3, 0, 0.3), sides=5, n=5) for x, L, t in ((0.12, 0.4, 0.15), (0.22, 0.46, 0.25), (0.32, 0.34, 0.4))]
    F, G, B = trunk(k, w, m='matte', back=w.green, collar=w.gold, belt=w.jade, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.green)
    with k.on('chest', 'metal') as p: emblem(p, w.gold, G, 1.04, 0, 0.13, 0.13, CHEST, w.rim, out=0.03, pts=CREST)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.05), 0.05), (0.035, 0.022, 0.06), CHEST); badge(k, w, B, w.gold, w.gem_g, pts=CREST, r=(0.12, 0.09))
    gown(k, w, w.robe, w.hem, front=w.front, fw=17, side=w.green, sa=40, sw=11, brac=w.gold, back=w.green, m='metal', shoe=w.gold); k.gem('chest', w.gem_g, (0, -0.47, 0.25), (0.04, 0.024, 0.055), HIPS); k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.155), (0.04, 0.045, 0.02), la(), True); k.cape(w.cape)


# ═════════ Frostfire: plum and sage bound in rose, a helm of curved horns, ice breaking in violet clusters from the shoulders ═════════
_fv, _fr = 0x7a3a8a, 0xb0607a
@tier('mage7', glow=0xc0a0ff, plum=framed(flow(worn(_fv, 1, 0.55, 1.25), 0xd890b8, n=2, seed=28, w=0.06, halo=0.0), _fr, 0.06), sage=framed(woven(0x8a9a84, 2, folds=2), _fr, 0.07), rim=rolled(0xb06a84), helm_=framed(edged(worn(0x4a3a5e, 3, 0.55, 1.35)), 0xa8a0c0, 0.05), horn=fade(ringed(0x3a2e4a, 0x221a30, 9), 0xc0508a, 0.7, 0.35), robe=flow(woven(0x5a4a5e, 4, folds=5), 0x9ab09a, n=2, seed=29, w=0.14, halo=0.0), hem=framed(scrolls(woven(0x3a2a42, 5), _fr, reps=6), _fr, 0.12), front=framed(flow(woven(0x8a9c88, 6, folds=1), 0xa04a9a, n=3, seed=30, w=0.12, halo=0.0), _fr, 0.1), under=woven(0x3a2c44, 7), glove=worn(0x7a48b0, 8, 0.6, 1.3), dark=DK, ice_g=fade(lambda u, v: hexc(0x8a60f0)[None, None] * (0.65 + 0.4 * v), 0xf0f0ff, 0.6, 0.3), gem_g=bright(0xe070ff), breast=framed(flow(woven(0x6a3a78, 9), 0xc8a8c0, n=2, seed=31, w=0.1, halo=0.0), _fr, 0.05), silver=worn(0xb0a8c4, 10, 0.6, 1.2), cape=cape_cloth(woven(0x4a2458, 11, folds=3), _fr, mark_flame))
def frostfire(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        S_ = k.HD(0.44, 0.5, [(2.24, 0.2, 0.06), (2.12, 0.56, 0.07), (1.98, 0.86, 0.05), (1.82, 1.03, 0.03)], 0, 360, keel=0.06, kw=50); sheet(p, w.helm_, HEAD, S_, ns=18, rim=w.rim, rim_w=0.026, cap=2.3); k.sides(p, w.plum, a=58, rim=w.rim)
        for q in (-1, 1):
            great_horn(p, w.horn, (0.28 * q, hy - 0.26, 2.02), (0.95 * q, -0.05, 0.6), 0.66, 0.085, HEAD, curl=(-1.7 * q, 0, 1.0), sides=8, n=9, power=0.6, bands=((0.08, w.silver, 1.2, 0.08),)); great_horn(p, w.horn, (0.38 * q, hy - 0.14, 1.94), (1 * q, 0, 0.5), 0.4, 0.06, HEAD, curl=(-0.4 * q, 0, 1.0), sides=7, n=6)
            plaque(p, w.silver, w.rim, [(-0.05, 0.16), (0.05, 0.12), (0.045, -0.14), (-0.01, -0.3), (-0.05, -0.12)], (0.335 * q, hy - 0.36, 1.64), (0.72 * -q, -0.69, 0), UP, HEAD, thick=0.03, rim_w=0.014)
        plaque(p, w.silver, w.rim, [(0, -0.24), (0.05, -0.06), (0.2, -0.04), (0.1, 0.06), (0.05, 0.2), (0, 0.3), (-0.05, 0.2), (-0.1, 0.06), (-0.2, -0.04), (-0.05, -0.06)], (0, hy - 0.54, 1.9), (1, 0, 0), (0, 0.32, 1), HEAD, thick=0.035, rim_w=0.016, warp=lambda x, y: 1.5 * x * x)
    k.gem('head', w.gem_g, (0, hy - 0.56, 1.95), (0.03, 0.02, 0.05), HEAD); k.mantle(w.plum, w.rim, a=30)
    k.lames(3, 0.2, w.plum, w.rim, sleeve=w.robe, m='metal'); k.cap(w.plum, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, tx, ty, L, r in ((0.02, 0.06, 0.05, 0.05, 0.56, 0.1), (0.14, 0.05, 0.4, 0.0, 0.58, 0.1), (0.22, 0.02, 0.9, 0.0, 0.48, 0.085), (0.24, 0.0, 1.8, 0.0, 0.36, 0.07), (0.0, -0.1, 0.0, -0.4, 0.36, 0.075), (0.13, -0.12, 0.5, -0.5, 0.38, 0.075), (0.2, -0.1, 1.3, -0.5, 0.32, 0.06)): d = V(tx, ty, 1).normalized(); b = Q + V(x, y, 0.08); spine_tube(p, w.ice_g, [b, b + d * L * 0.55, b + d * L], [r * 0.6, r, 0.0], SHO, sides=5)
    F, G, B = trunk(k, w, m='matte', back=w.plum, collar=w.plum, belt=w.sage, h=0.09, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.plum)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.sage, w.rim, [(0.0, -0.1), (0.05 * q, -0.02), (0.09 * q, 0.1), (0.03 * q, 0.13), (0.0, 0.06)][::q], G.at(5 * q, *G.row_at(1.04), 0.03), (1, 0.15 * q, 0), UP, CHEST, thick=0.03, rim_w=0.012)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(0.93), 0.03), (0.035, 0.02, 0.055), SPINE); badge(k, w, B, w.silver, w.gem_g, pts=CREST, r=(0.12, 0.09))
    gown(k, w, w.robe, w.hem, front=w.front, fw=19, side=w.sage, sa=42, sw=10, brac=w.sage, back=w.plum, m='metal', shoe=w.plum); k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.155), (0.034, 0.04, 0.018), la(), True); k.cape(w.cape)


# ═════════ Faith: teal silk worked in gold, a cross of light over a bare head, feathers of light fanned behind golden shoulders ═════════
_ft, _fg = 0x1e6a68, 0xd8b458
@tier('priest7', glow=0x90f0ff, teal=framed(scrolls(woven(_ft, 1, folds=2), _fg, reps=1), _fg, 0.06), rim=rolled(0xe8c868), gold=framed(worn(_fg, 2, 0.6, 1.2), 0xf8e8a8, 0.07), robe=woven(0x1c5a5a, 3, folds=5), hem=framed(scrolls(woven(0x143e42, 4), _fg, reps=5), _fg, 0.12), front=framed(scrolls(woven(0x1a4c50, 5), 0xf0d888, reps=1), _fg, 0.09), under=woven(0x143c40, 6), glove=worn(0x2a7a78, 7, 0.6, 1.3), dark=DK, light_g=bright(0xa0f0ff), plume_g=lambda u, v: hexc(0x70e0e8)[None, None] * (1.05 - 0.55 * v), breast=framed(scrolls(woven(0x2a6a66, 8), 0xf0d888, reps=1), _fg, 0.05), brown=framed(woven(0x6a5a34, 9, folds=2), _fg, 0.06), side=framed(loops(woven(0x7a6a3c, 10, folds=1), 0xf0d888, n=2), _fg, 0.1), cape=cape_cloth(woven(0x164a4c, 11, folds=3), _fg, mark_sun))
def faith(k, w):
    hx, hy = k.hc
    circlet(k, w.gold, w.rim, w.light_g, z=1.84, h=0.03)
    with k.on('head', 'glow') as p:  # the cross, over a thin ring
        c = V(0, hy - 0.02, 2.24); plaque(p, w.light_g, w.light_g, [(-0.03, 0), (0.03, 0), (0.045, 0.32), (0.0, 0.4), (-0.045, 0.32)], c, (1, 0, 0), UP, HEAD, thick=0.03, rim_w=0.006, rim_h=0); plaque(p, w.light_g, w.light_g, [(-0.17, 0.0), (-0.12, -0.03), (0.12, -0.03), (0.17, 0.0), (0.12, 0.03), (-0.12, 0.03)], c + V(0, 0, 0.22), (1, 0, 0), UP, HEAD, thick=0.03, rim_w=0.006, rim_h=0); ring(p, w.light_g, c, 0.24, 0.022, HEAD, X=(1, 0, 0), Y=(0, 1, 0), n=19)
    k.lames(3, 0.19, w.teal, w.rim, sleeve=w.robe, m='metal'); k.cap(w.gold, w.rim, 0.3, m='metal'); k.cap(w.teal, w.rim, 0.2, m='metal', q=Q + AX * 0.1)
    with k.on('shoulders', 'metal', True, True) as p:
        great_horn(p, w.gold, Q + V(-0.06, 0.02, 0.12), (0.0, 0, 1), 0.36, 0.08, SHO, curl=(0.6, 0, 0), sides=7, n=6, squash=(1, 0.6)); ring(p, w.gold, Q + V(0.08, -0.26, 0.07), 0.115, 0.028, SHO, X=(1, 0.15, 0), Y=(0, 0.25, 1))
    k.gem('shoulders', w.light_g, Q + V(0.08, -0.25, 0.07), (0.09, 0.055, 0.09), SHO, True, True, rings=6, sides=12)
    with k.on('shoulders', 'glow', True, True) as p:  # the feathers of light
        for a, L in ((76, 0.62), (56, 0.8), (37, 0.86), (18, 0.8), (0, 0.6)): blade(p, w.plume_g, w.plume_g, Q + V(0.02, 0.2, 0.08), a, L, 0.05, SHO, y=0.12, thick=0.012, rim_w=0.004, start=0.12)
    F, G, B = trunk(k, w, m='matte', back=w.teal, collar=w.gold, belt=w.brown, h=0.08, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.brown)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): spine_tube(p, w.gold, [G.at(3 * q, *G.row_at(1.1), 0.02), G.at(16 * q, *G.row_at(1.13), 0.03), G.at(27 * q, *G.row_at(1.05), 0.03), G.at(18 * q, *G.row_at(0.95), 0.03), G.at(4 * q, *G.row_at(0.9), 0.02)], [0.012, 0.02, 0.022, 0.018, 0.008], CHEST, sides=6)
        plaque(p, w.gold, w.rim, [(x * 0.15, y * 0.13) for x, y in ((-1, 0.5), (0, 0.8), (1, 0.5), (0.8, -0.4), (0, -1.1), (-0.8, -0.4))], (0, -0.4, 0.6), (1, 0, 0), (0, 0.08, 1), HIPS, thick=0.035, rim_w=0.022); ring(p, w.gold, (0, -0.435, 0.6), 0.05, 0.012, HIPS)
    k.gem('chest', w.light_g, G.at(0, *G.row_at(1.03), 0.04), (0.03, 0.02, 0.05), CHEST)
    gown(k, w, w.robe, w.hem, front=w.front, fw=20, side=w.side, sa=40, sw=9, sleeve=w.teal, lining=w.dark, back=w.teal, wide=0.21, shoe=w.gold); k.cuff(w.gold, w.rim, m='metal'); k.cape(w.cape)


# ═════════ Plagueheart: a black cowl with yellow eyes, rose-iron plates set with blood-red stones, horned shoulders ═════════
_pb, _pr = 0x2e2628, 0xc8806a
@tier('warlock7', glow=0xff3818, hood=hide(0x3a2e30, 1, 0.55, 1.2), black=framed(worn(_pb, 2, 0.55, 1.4), _pr, 0.05), rose=framed(edged(worn(0x9a5a4e, 3, 0.55, 1.25)), 0xe8b098, 0.07), rim=rolled(_pr), horn=fade(ringed(0x4a3a3c, 0x282022, 9), 0xc09a88, 0.8), robe=chevrons(woven(0x34282c, 4, folds=6), (0x8a3428,), n=2, w=0.03, slope=0.4, reps=5), hem=framed(scrolls(woven(0x4a2426, 5), _pr, reps=6), _pr, 0.1), front=framed(woven(0x1e2430, 6, folds=2), _pr, 0.14), under=woven(0x241c20, 7), glove=hide(0x342a2c, 8), dark=DK, gem_g=bright(0xff3020), eye_g=bright(0xffd030), breast=framed(edge_line(worn(0x3a2a2c, 9), 0xa04434, ((0.3, 0.05), (0.6, 0.05))), _pr, 0.05), red=framed(worn(0xa82418, 10, 0.5, 1.3), _pr, 0.1), side=framed(woven(0x6a2a26, 11, folds=2), _pr, 0.09), cape=cape_cloth(woven(0x30201f, 12, folds=3), 0xb84a34, mark_skull))
def plagueheart(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.12, tip=(0, 0.1), deep=0.04, a=0.95, r=0.026); k.mantle(w.hood, w.rim, a=17); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86))); eyes(k, w.eye_g, z=1.64, x=(0.07, 0.13, 0.2), r=0.036, up=0.04, y=0.49)
    with k.on('head', 'metal') as p:
        plaque(p, w.rose, w.rim, [(0, -0.12), (0.12, -0.05), (0.24, -0.14), (0.2, 0.03), (0.1, 0.16), (0, 0.22), (-0.1, 0.16), (-0.2, 0.03), (-0.24, -0.14), (-0.12, -0.05)], (0, hy - 0.55, 1.97), (1, 0, 0), (0, 0.4, 1), HEAD, thick=0.04, rim_w=0.018, warp=lambda x, y: 1.7 * x * x)
        for q in (-1, 1): plaque(p, w.rose, w.rim, [(-0.045, 0.12), (0.045, 0.1), (0.04, -0.12), (0.0, -0.22), (-0.04, -0.1)], (0.31 * q, hy - 0.46, 1.52), (0.75 * -q, -0.66, 0), UP, HEAD, thick=0.03, rim_w=0.014)
    k.gem('head', w.gem_g, (0, hy - 0.58, 2.0), (0.05, 0.026, 0.065), HEAD)
    k.lames(3, 0.19, w.black, w.rim, sleeve=w.under, m='metal'); k.cap(w.rose, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for x, y, d, L, r, c in ((-0.02, 0.05, (0.05, 0, 1), 0.44, 0.085, (0.5, 0, 0)), (0.12, 0.08, (0.6, 0, 0.8), 0.5, 0.085, (-0.7, 0, 0.6)), (0.2, 0.0, (1, 0, 0.25), 0.46, 0.08, (-0.5, 0, 0.9)), (0.2, 0.05, (1, 0, -0.25), 0.36, 0.065, (-0.2, 0, 0.8))): great_horn(p, w.horn, Q + V(x, y, 0.06), d, L, r, SHO, curl=c, sides=7, n=7, bands=((0.08, w.rim, 1.25, 0.1),))
        plaque(p, w.red, w.rim, [(-0.1, 0.1), (0.1, 0.1), (0.13, -0.03), (0.0, -0.17), (-0.13, -0.03)], Q + V(0.04, -0.27, 0.14), (1, 0.2, 0), (0, 0.45, 1), SHO, thick=0.045, rim_w=0.022); ring(p, w.rim, Q + V(0.1, -0.32, -0.05), 0.075, 0.02, SHO, X=(1, 0.2, 0), Y=(0, 0.2, 1))
    k.gem('shoulders', w.gem_g, Q + V(0.1, -0.315, -0.05), (0.06, 0.035, 0.06), SHO, True, True)
    F, G, B = trunk(k, w, waist=None, collar=w.black, belt=w.black, h=0.09, back=w.black, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.black)
    with k.on('chest', 'metal') as p: emblem(p, w.rose, G, 1.05, 0, 0.17, 0.12, CHEST, w.rim, out=0.03, pts=CREST); plaque(p, w.rose, w.rim, [(-0.12, 0.1), (0, 0.06), (0.12, 0.1), (0.07, -0.05), (0, -0.2), (-0.07, -0.05)], (0, -0.41, 0.6), (1, 0, 0), (0, 0.08, 1), HIPS, thick=0.035, rim_w=0.018)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.06), 0.05), (0.06, 0.026, 0.05), CHEST); badge(k, w, B, w.rose, w.gem_g, r=(0.095, 0.085)); k.gem('chest', w.gem_g, (0, -0.44, 0.52), (0.026, 0.02, 0.055), HIPS)
    gown(k, w, w.robe, w.hem, front=w.front, fw=13, side=w.side, sa=27, sw=12, brac=w.rose, back=w.black, m='metal', shoe=w.black); k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.157), (0.05, 0.05, 0.022), la(), True); k.cape(w.cape)


# ═════════ Earthshatter: red clay fired bright, a mask under a rack of horns, balls of fire borne on great clawed shoulders ═════════
_er, _eo = 0x9a3418, 0xff9a28
@tier('shaman7', glow=0xffa030, clay=framed(rock(_er, _eo, 1, 0.5), 0xd89068, 0.06), pale=framed(edged(worn(0xc88a68, 2, 0.55, 1.2)), 0xf0c8a0, 0.06), rim=rolled(0xd8946a), horn=fade(ringed(0x6a2a1c, 0x40180f, 9), 0xe08848, 0.75, 0.3), tusk=fade(worn(0x8a3418, 3, 0.55, 1.2), 0xffb040, 0.55, 0.35), robe=flow(woven(0x7a2614, 4, folds=4), 0xc06038, n=2, seed=32, w=0.09, halo=0.0), hem=framed(studs(hide(0x5a2014, 5), _eo, n=8, y=0.5, r=0.22), 0xd89068, 0.12), front=framed(rock(0x8a3018, 0xffa030, 6, 0.5), 0xd89068, 0.1), under=hide(0x4a1a12, 7), glove=hide(0x5a2416, 8), dark=DK, fire_g=lambda u, v: hexc(0xff6a10)[None, None] * (0.7 + 0.7 * value(u, v, 5, 4, 9)) + 0.12, stud_g=bright(0xffb040), eye_g=bright(0xffd870), breast=framed(rock(0xa03a1a, 0xffa030, 9, 0.7), 0xd89068, 0.05), cape=cape_cloth(woven(0x5a1c10, 10, folds=3), 0xe08848, mark_flame))
def earthshatter(k, w):
    hx, hy = k.hc
    helm(k, w.clay, w.rim, cheek=w.pale, dark=w.dark, brow=w.clay, open_=12, keel=0.12); eyes(k, w.eye_g, r=0.042)
    with k.on('head', 'metal') as p:
        for x, y, d, L, r, c in ((0.0, -0.36, (0, -0.1, 1), 0.44, 0.07, 0), (0.17, -0.3, (0.35, 0, 1), 0.5, 0.075, -0.6), (0.33, -0.2, (0.8, 0, 0.8), 0.46, 0.075, -1.0), (0.42, -0.1, (1, 0, 0.3), 0.36, 0.065, -0.5)):
            for q in ((1,) if x == 0 else (-1, 1)): great_horn(p, w.horn, (x * q, hy + y, 1.98 - x * 0.25), (d[0] * q, d[1], d[2]), L, r, HEAD, curl=(c * q, 0, 0.8), sides=7, n=7)
        ring(p, w.pale, (0, hy - 0.545, 1.93), 0.085, 0.024, HEAD, Y=(0, 0.2, 1))
    k.gem('head', w.stud_g, (0, hy - 0.54, 1.93), (0.07, 0.04, 0.07), HEAD)
    k.lames(3, 0.21, w.clay, w.rim, sleeve=w.under, m='metal'); k.cap(w.clay, w.rim, 0.34, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # blades over the ball, claws under it, one long tusk out to the side
        for x, z, a, L in ((-0.1, 0.12, 96, 0.5), (0.02, 0.16, 60, 0.58), (0.12, 0.14, 34, 0.6)): blade(p, w.clay, w.rim, Q + V(x, 0.12, z), a, L, 0.12, SHO, hook=1.0 if a > 50 else -0.8, thick=0.05, rim_w=0.028)
        great_horn(p, w.tusk, Q + V(0.2, -0.04, 0.0), (1, -0.1, 0.05), 0.62, 0.085, SHO, curl=(-0.1, 0, 0.7), sides=8, n=8, bands=((0.06, w.pale, 1.25, 0.08),))
        for x, L in ((-0.08, 0.26), (0.1, 0.28), (0.26, 0.24)): great_horn(p, w.pale, Q + V(x, -0.27, 0.0), (0.1, -0.5, 0.8), L, 0.045, SHO, curl=(0, 1.0, 0.4), sides=6, n=5)
    k.gem('shoulders', w.fire_g, Q + V(0.09, -0.12, 0.2), (0.155, 0.15, 0.155), SHO, True, True, rings=8, sides=14)
    F, G, B = trunk(k, w, waist=None, collar=w.clay, belt=w.pale, h=0.09, back=w.clay, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.clay)
    with k.on('chest', 'metal') as p: emblem(p, w.pale, G, 1.03, 0, 0.15, 0.13, CHEST, w.rim, out=0.03, pts=SHIELD); ring(p, w.pale, (0, -0.425, 0.5), 0.09, 0.024, HIPS, Y=(0, 0.12, 1))
    for a, z, r in ((0, 1.05, 0.06), (-26, 1.1, 0.035), (26, 1.1, 0.035), (-14, 0.9, 0.028), (14, 0.9, 0.028)): k.gem('chest', w.stud_g, G.at(a, *G.row_at(z), 0.045), (r, 0.024, r), CHEST)
    for x, z in ((-0.17, 0.44), (0.17, 0.44), (-0.15, 0.58), (0.15, 0.58)): k.gem('chest', w.stud_g, (x, -0.4 - (0.6 - z) * 0.2, z), (0.032, 0.022, 0.032), HIPS)
    badge(k, w, B, w.pale, pts=CREST, r=(0.13, 0.09)); gown(k, w, w.robe, w.hem, front=w.front, fw=24, side=w.clay, sa=46, sw=10, brac=w.clay, back=w.pale, m='metal', hem_h=0.18, shoe=w.clay); k.gem('hands', w.stud_g, (0.6, 0, 1.107 + 0.158), (0.045, 0.05, 0.024), la(), True); k.cape(w.cape)
