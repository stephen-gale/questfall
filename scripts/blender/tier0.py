# The Druid's and Priest's Tier 0 and 0.5 helms and shoulders (Wildheart, Feralheart, Devout, Virtuous), whose shapes in
# leather.py and cloth.py strayed from WoW's (the census: mobs/tiers/reference-brief.md on the `models` branch): the rest
# of each set is theirs. A Tier 0.5 is its Tier 0's shape in its own colours, as WoW's (tiers.py builds them).
from tierkit import *
SETS = {}
DK = lambda u, v: hexc(0x121014)[None, None] * (0.8 + 0.2 * v)


def feathered(c, line, edge, seed=3):
    """A wing's feathers: dark vanes with streaks of light up them, pale at their tips."""
    return framed(flow(chevrons(worn(c, seed, 0.6, 1.2), (line,), n=5, w=0.03, slope=0.8), line, n=3, seed=seed, w=0.08, cu=3, cv=2, mirror=False), edge, 0.03)


def heart(k, w):
    hx, hy = k.hc
    # The helm: a bird of prey's head drawn down over the brow, its beak between the eyes, plumes swept back
    with k.on('head') as p:
        k.skullcap(p, w.plume, rx=0.425, ry=0.47, top=2.13, low=1.84, k=1.0)
        sheet(p, w.plume, HEAD, k.HD(0.425, 0.47, [(1.86, 1.0), (1.62, 1.03), (1.4, 1.03)], 78, 282), ns=12)
        for i in range(5):
            y = hy - 0.12 + 0.13 * i; blade_geo(p, w.plume, V(0, y, 2.1 - 0.05 * i), V(0, 0.75, 1), V(1, 0, 0), 0.24 - 0.015 * i, 0.15, t=0.05, bend=V(0, 0.1, -0.04), bones=HEAD)
        for q in (-1, 1):
            for z, L in ((1.86, 0.3), (1.72, 0.27), (1.58, 0.24)): blade_geo(p, w.plume, V(0.4 * q, hy + 0.12, z), V(0.45 * q, 1, 0.1), V(0, 0.1, 1), L, 0.15, t=0.045, bend=V(-0.05 * q, 0, -0.05), bones=HEAD)
            spine_tube(p, w.plume, [V(0.04 * q, hy - 0.5, 1.88), V(0.2 * q, hy - 0.45, 1.95), V(0.36 * q, hy - 0.25, 1.95)], [0.03, 0.05, 0.02], HEAD, sides=7)  # the heavy brow
    with k.on('head', 'metal') as p:
        spine_tube(p, w.beak, [V(0, hy - 0.42, 1.93), V(0, hy - 0.53, 1.89), V(0, hy - 0.6, 1.79), V(0, hy - 0.585, 1.68), V(0, hy - 0.545, 1.62)], [0.1, 0.1, 0.075, 0.04, 0.006], HEAD, sides=9)
    for q in (-1, 1): k.gem('head', w.eye_g, (0.15 * q, hy - 0.462, 1.865), (0.05, 0.025, 0.024), HEAD)
    # The shoulders: a stiff mantle sloping off the neck in lapping tiers, and a tall wing standing on each
    k.arm('shoulders', w.sleeve)
    with k.on('shoulders', 'matte', True, True) as p:
        for i, (r, h) in enumerate(((0.285, -0.04), (0.245, 0.04), (0.2, 0.11))):
            sheet(p, w.mantle, SHO, Sheet(Q + AX * h - V(0.03, 0, 0), AX, FRONT, r, r * 1.04, [(0.07, 0.72), (0.02, 0.95), (-0.05, 1.07)], 0, 360), ns=14, rim=w.trim, rim_w=0.03, rim_h=0.016, cap=0.1 if i == 2 else None)
    L = [(-0.05, 0.0), (0.1, 0.02), (0.19, 0.12), (0.2, 0.21), (0.27, 0.27), (0.26, 0.36), (0.32, 0.43), (0.29, 0.52), (0.335, 0.61), (0.28, 0.68), (0.3, 0.8), (0.23, 0.82), (0.2, 1.0), (0.13, 0.82), (0.07, 0.6), (0.0, 0.34), (-0.05, 0.16)]
    with k.on('shoulders', 'matte', True, True) as p:
        plaque(p, w.wing, w.edge, [(x * 0.95, y * 0.98) for x, y in L], Q + V(-0.01, -0.06, 0.1), V(1, 0.35, 0), V(0.05, 0.04, 1), SHO, thick=0.028, rim_w=0.016, back=w.wing)
        plaque(p, w.wing, w.edge, [(x * 0.7, y * 0.86) for x, y in L], Q + V(0.02, 0.14, 0.08), V(0.75, 0.75, 0), V(0.02, 0.12, 1), SHO, thick=0.026, rim_w=0.014, back=w.wing)


def grace(k, w):
    hx, hy = k.hc
    # The crown: a slim circlet, a lozenge at the brow (every picture of it shows the head all but bare)
    B = k.band(w.cloth, w.trim, z=1.75, h=0.034)
    with k.on('head', 'metal') as p: emblem(p, w.stone, B, 1.755, 0, 0.055, 0.08, HEAD, w.trim, out=0.02)
    # The shoulders: a square-cut plate over each, a tall framed panel standing behind it, flared at the top; a stole hangs from it
    k.arm('shoulders', w.sleeve)
    S = Sheet(Q + V(-0.01, 0, 0), AX, FRONT, 0.235, 0.25, [(0.15, 0.62), (0.12, 0.86), (0.05, 1.0), (-0.09, 1.12)], 0, 360)
    with k.on('shoulders', 'matte', True, True) as p: sheet(p, w.pad, SHO, S, ns=16, rim=w.trim, top_rim=True, rim_w=0.038, rim_h=0.018, cap=0.17)
    with k.on('shoulders', 'matte', True, True) as p:
        plaque(p, w.key, w.trim, [(-0.05, 0), (0.17, 0), (0.24, 0.26), (0.37, 0.5), (0.33, 0.62), (0.02, 0.55), (-0.01, 0.27)], Q + V(-0.02, 0.13, 0.08), V(1, 0.28, 0), V(0.08, 0.1, 1), SHO, thick=0.055, rim_w=0.04, back=w.key)
        plaque(p, w.key, w.trim, [(-0.085, 0.05), (0.085, 0.05), (0.085, -0.42), (0.0, -0.56), (-0.085, -0.42)], Q + V(-0.09, -0.27, 0.0), V(1, -0.1, 0), V(0.02, 0.1, 1), CHEST, thick=0.03, rim_w=0.022)
    with k.on('shoulders', 'metal', True, True) as p:
        for z in (-0.02, -0.38): diamond(p, w.stone, w.trim, Q + V(-0.09, -0.30 - z * 0.1 * -1, z), (0, -1, 0.1), UP, 0.045, 0.06, CHEST)


def look(name, fn, glow=None, **paint): SETS[name] = (dict(glow=glow, paint=paint), fn)


look('druid0', heart, glow=0xb8ff50, plume=chevrons(worn(0x8a4a9a, 1, 0.6, 1.2), (0x5a2a6e,), n=4, w=0.07, slope=0.7), beak=worn(0xc8923c, 2), eye_g=bright(0xc8ff70), mantle=worn(0xd0a468, 3), trim=rolled(0xe8c890), wing=feathered(0x26264e, 0x8ad040, 0xd8a868), edge=worn(0xd8a868, 5), sleeve=leaves(0x6a3a80, 0xa070b8), dark=DK)
look('druid05', heart, glow=0x9ad8ff, plume=chevrons(worn(0x3a4066, 1, 0.6, 1.25), (0x20243e,), n=4, w=0.07, slope=0.7), beak=worn(0xe0b83c, 2), eye_g=bright(0xb0e0ff), mantle=edge_line(worn(0x4a4c92, 3), 0xc8d0f0, ((0.3, 0.05), (0.62, 0.04))), trim=rolled(0xe0c84a), wing=feathered(0x242c64, 0x5ab8f4, 0xe0d070), edge=worn(0xe0d070, 5), sleeve=leaves(0x1e6a3a, 0x9ac04a), dark=DK)
_key = lambda c, line, s: framed(blocks(c, line, 2, 3, s, 0.05), line, 0.05)
look('priest0', grace, cloth=worn(0x7a62b0, 1), trim=rolled(0x8a70c0), pad=framed(edge_line(woven(0x9aaed6, 2), 0x6a52a4, ((0.45, 0.03),)), 0x7a62b8, 0.05), key=_key(0xa8bce0, 0x7a64b6, 3), stone=worn(0xd8ecff, 4, 0.8, 1.3), sleeve=woven(0xa8b0d0, 5), dark=DK)
look('priest05', grace, cloth=worn(0xc8b890, 1), trim=rolled(0xc8bc94), pad=framed(edge_line(woven(0xe8c43c, 2), 0xb89a50, ((0.45, 0.03),)), 0xc8bc94, 0.05), key=_key(0xf0d048, 0xc0a860, 3), stone=worn(0x3a3230, 4, 0.7, 1.5), sleeve=woven(0xe6c040, 5), dark=DK)
