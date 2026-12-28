# The Horde's own Tier 9 (WoW's differs by side: tier9.py has the Alliance's), worn by the Trial of the Crusader's Faction Champions
# (src/ui/foePeople.ts; census: docs/raid-encounters.md). `<class>90`. Four shapes, as WoW's: plate (Hellscream's, Liadrin's, Koltira's), mail
# (Thrall's, Windrunner's), leather (Garona's, Runetotem's) and cloth (Sunstrider's, Zabra's, Gul'dan's), each class in its own colours.
from tierkin import *
from dread import flame, lit_skull, tribal
SETS = {}


def lifting(sets):
    """tierkin's register, its paint lifted: WoW's own dark metals read as black under our one sun. What glows keeps its colour deep."""
    def tier(name, glow=None, lift=1.5, **paint):
        up = lambda f, k_: lambda u, v: np.clip(f(u, v) * k_, 0, 1)
        pal = {n: (lambda u, v, f=f: f(u, v) ** 1.7) if n.endswith('_g') else up(f, 1.0 if n in ('dark', 'cape') else 0.95 if n == 'rim' else lift * 0.9) for n, f in paint.items()}
        def reg(fn): sets[name] = (dict(glow=glow, paint=pal), fn); return fn
        return reg
    return tier
tier = lifting(SETS)
def crest(base, c, mark):
    """`base` with a crest painted on it in colour c: mark(x, y), both -1 to 1."""
    t = hexc(c)
    return lambda u, v: np.where(mark(u * 2 - 1, v * 2 - 1), t[None, None] * (0.85 + 0.25 * v), np.broadcast_to(base(u, v), u.shape[:2] + (3,)))


# ═════════ Parts the crews wear too (crews.py) ═════════
def open_helm(k, w, plate, rim, mask, spike=0.34, teeth=True, jaw=1.16, eyes_=1.74, keel=0.1, long_=0.0, top=1.63):
    """A helm that shows the wearer's own eyes between its brow and a plate over nose, mouth and chin: `long_`, how far that hangs."""
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, plate, top=2.14, keel=0.03, low=1.88); k.sides(p, plate, a=70, rim=rim)
        B = k.HD(0.45, 0.5, [(2.0, 0.9, 0.0), (1.92, 1.0, 0.03), (1.845, 1.05, 0.05)], -90, 90, keel=keel * 0.6, kw=46); sheet(p, plate, HEAD, B, ns=14, rim=rim, top_rim=True, rim_w=0.03)
        M = k.HD(0.445, 0.505, [(top, 1.05, 0.06), (1.5, 1.07, 0.1), (1.34, 0.98, 0.09), (jaw, 0.8, 0.05)], -84, 84, keel=keel, kw=42); sheet(p, mask, HEAD, M, ns=14, rim=rim, top_rim=True, rim_w=0.024)
        plaque(p, mask, rim, [(-0.05, 0.2), (0.05, 0.2), (0.075, 0.02), (0.1, -0.16), (0.075, -0.4 - long_), (0, -0.5 - long_), (-0.075, -0.4 - long_), (-0.1, -0.16), (-0.075, 0.02)], (0, hy - 0.625, 1.6), (1, 0, 0), (0, 0.06, 1), HEAD, thick=0.04, rim_w=0.018, warp=lambda x, y: -0.8 * x * x)  # its keel, down past the chin
        if spike: great_horn(p, rim, (0, hy - 0.4, 2.0), (0, -0.22, 1), spike, 0.075, HEAD, sides=6, n=4, power=1.0)
        if teeth:
            for q in (-1, 1):
                for a, z in ((40, 1.5), (52, 1.34), (30, 1.3)): r = M.row_at(z); at = M.at(a * q, *r); great_horn(p, rim, at, M.at(a * q, *r, 0.1) - at, 0.1, 0.032, HEAD, sides=5, n=3, power=1.0)
    return B, M


def strap(k, w, plate, rim, stud, r=0.4, wide=0.075, x=-0.12, a=112):
    """The thick band that stands over each shoulder beside the head, from the breast to the back, set with bosses."""
    s = Sheet(Q + V(x, 0, -0.1), (-1, 0, 0.3), UP, r, r, [(wide, 0.94), (0.0, 1.0), (-wide, 0.97)], -a, a)
    with k.on('shoulders', 'metal', True, True) as p:
        sheet(p, plate, SHO, s, ns=16, thick=0.05, rim=rim, top_rim=True, rim_w=0.022, rim_h=0.018)
        for t in (-88, -62, -36, -10, 16, 42, 68, 92): ball(p, stud, s.at(t, *s.row_at(0.0), 0.012), 0.036, SHO, rings=4, sides=8)
    return s


def tabard(k, w, cloth, trim, mark=None, W=0.17, L=0.4, neck=1.23, fur=None, m='matte', low=0.66, belt_y=-0.385):
    """A tabard over the armour: breast and back, and a tail before and behind below the belt. mark: the crest on the breast."""
    F = k.BD(0.305, 0.325 if k.who == 'Knight' else 0.33, [(neck, 0.8), (1.14, 0.98), (1.03, 1.06), (0.92, 1.04), (0.8, 0.99), (low, 1.0)], -62, 62)
    with k.on('chest', m) as p:
        sheet(p, cloth, CHEST, F, ns=14, thick=0.016, rim=trim, top_rim=True, rim_w=0.028, rim_h=0.008)
        sheet(p, cloth, CHEST, k.BD(0.3, 0.25, [(neck, 0.76), (1.1, 1.0), (0.9, 1.05), (low, 1.02)], -62, 62, front=BACK), ns=10, thick=0.016, rim=trim, top_rim=True, rim_w=0.028, rim_h=0.008)
        if mark: sheet(p, mark, CHEST, k.BD(0.306, F.ry + 0.007, [(1.16, 0.93), (1.03, 1.06), (0.9, 1.035)], -26, 26), ns=6, thick=0.01)  # (a square of cloth with the crest painted on it)
    k.hang(cloth, trim, [(-W, 0), (W, 0), (W * 1.08, L * 0.8), (0, L), (-W * 1.08, L * 0.8)], at=(0, belt_y, 0.68), tilt=0.1, rim_w=0.032)
    if fur:
        with k.on('chest') as p:
            for q in (-1, 1):
                for i in range(6): blade_geo(p, fur, (W * 1.02 * q, belt_y - 0.02 - 0.012 * i, 0.64 - 0.055 * i), V(0.5 * q, -0.2, -1), V(1, 0, 0), 0.12, 0.05, t=0.03, bones=HIPS)
    return F


# ═════════ Plate: iron bands studded with bosses over each shoulder, spikes, fur beneath; a faceplate under the eyes; a shield of a buckle ═════════
def spiked(k, w, fur=True, L=0.44):
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.shell, w.rim, 0.345, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        sheet(p, w.panel, SHO, Sheet(Q + AX * 0.1, AX, FRONT, 0.29, 0.3, [(0.1, 0.62), (0.04, 0.9), (-0.03, 1.02)], 0, 360), ns=16, rim=w.rim, rim_w=0.03, cap=0.15)
        for c, d, l, r in (((0.13, -0.02, 0.24), (0.55, -0.1, 1), L, 0.085), ((0.3, -0.05, 0.03), (1, -0.12, 0.12), L * 0.82, 0.08), ((0.17, -0.24, 0.1), (0.45, -1, 0.25), L * 0.6, 0.065), ((0.17, 0.24, 0.1), (0.45, 1, 0.3), L * 0.6, 0.065)):
            great_horn(p, w.spike, Q + V(*c), d, l, r, SHO, sides=6, n=4, power=1.0, bands=((0.06, w.rim, 1.22, 0.1),))
    strap(k, w, w.plate, w.rim, w.stud)
    if fur:
        with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q - AX * 0.07, AX, FRONT, 0.33, 0.34, 0.2, 18, SHO, flare=0.32)


def hellscream_limbs(k, w):
    C, N = limbs(k, w, brac=w.panel, thigh=w.plate, knee=w.plate, greave=w.boot, toe=w.plate, kk=1.42, r=0.165, flare=1.45, bflare=1.5, width=0.12)
    with k.on('feet', 'metal', True) as p: plaque(p, w.plate, w.rim, [(-0.1, 0.0), (-0.085, 0.13), (0, 0.19), (0.085, 0.13), (0.1, 0.0), (0, -0.12)], N.at(0, *N.row_at(0.3), 0.03), (1, 0, 0), (0, -0.12, 1), ll(), thick=0.035, rim_w=0.02, warp=lambda x, y: -2.4 * x * x)
    k.gem('feet', w.gem_g, (LX, -0.142, 0.155), (0.036, 0.018, 0.045), ll(), True); return C, N


SHIELDPLATE = ((-1, 0.75), (-0.45, 1), (0.45, 1), (1, 0.75), (0.85, -0.15), (0, -1.15), (-0.85, -0.15))
def buckle_(k, w, F, mark=None, r=(0.17, 0.13), z=0.7):
    with k.on('waist', 'metal') as p:
        emblem(p, w.plate, F, z, 0, r[0], r[1], HIPS, w.rim, out=0.04, pts=SHIELDPLATE); emblem(p, mark or w.stud, F, z, 0, r[0] * 0.5, r[1] * 0.5, HIPS, w.rim, out=0.062, pts=SHIELD)


def hellscream(k, w, top=1.63):
    hy = k.hc[1]; open_helm(k, w, w.shell, w.rim, w.plate, top=top)
    k.gem('head', w.gem_g, (0, hy - 0.54, 1.93), (0.05, 0.03, 0.062), HEAD)
    with k.on('head', 'metal') as p:
        for q in (-1, 1): great_horn(p, w.spike, (0.36 * q, hy - 0.2, 1.98), (0.8 * q, -0.2, 0.7), 0.2, 0.05, HEAD, sides=6, n=3, power=1.0)
    spiked(k, w)
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.plate, h=0.14, skirt=[w.plate, w.panel, w.plate], L=0.25)
    with k.on('chest', 'metal') as p:
        for z in (1.0, 0.92): plaque(p, w.plate, w.rim, [(0, -0.09), (0.2, 0.04), (0.21, 0.1), (0, -0.01), (-0.21, 0.1), (-0.2, 0.04)], G.at(0, *G.row_at(z), 0.03), (1, 0, 0), UP, SPINE, thick=0.03, rim_w=0.014, warp=lambda x, y: 1.1 * x * x)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.09), 0.035), (0.045, 0.028, 0.075), CHEST); buckle_(k, w, B); hellscream_limbs(k, w); k.cape(w.cape)
_pl = dict(dark=DK, fur=pelt(0x8a6a44, 20))
@tier('knight90', glow=0x50e8a0, **_pl, rim=rolled(0x8a8078), plate=framed(edged(worn(0x5c5048, 1, 0.55, 1.25)), 0x8a7c6c, 0.05), shell=framed(worn(0x6a4030, 2, 0.55, 1.25), 0x8a7c6c, 0.07), panel=framed(worn(0xa04a24, 3, 0.55, 1.25), 0x6c5e50, 0.09), spike=fade(worn(0x4a4440, 4, 0.6, 1.2), 0xb0a698, 0.7), stud=worn(0xd8c890, 5, 0.7, 1.2), boot=framed(edged(worn(0x7a4028, 6, 0.55, 1.2)), 0x8a7c6c, 0.07), under=hide(0x4a3024, 7), glove=hide(0x5a4030, 8), breast=framed(worn(0x7a4430, 9, 0.55, 1.25), 0x8a7c6c, 0.07), gem_g=bright(0x40e090), cape=cape_cloth(woven(0x6a2018, 10, folds=3), 0x8a7c6c, mark_flame))
def hellscreams(k, w): hellscream(k, w)
@tier('paladin90', glow=0xffe0a0, lift=1.35, **_pl, rim=rolled(0xc8a050), plate=framed(scrolls(worn(0xa88440, 1, 0.55, 1.25), 0xf0d890, reps=1), 0xd8b460, 0.05), shell=framed(scrolls(worn(0xa8281c, 2, 0.6, 1.2), 0xe0b850, reps=2), 0xd8b460, 0.07), panel=framed(scrolls(worn(0xa8281c, 3, 0.6, 1.2), 0xe0b850, reps=1), 0xd8b460, 0.09), spike=fade(worn(0x5a5650, 4, 0.6, 1.2), 0xc8c0b0, 0.7), stud=worn(0xf4e4b0, 5, 0.8, 1.2), boot=framed(edged(worn(0xa8281c, 6, 0.55, 1.2)), 0xd8b460, 0.1), under=woven(0x3a3030, 7), glove=hide(0x5a3a28, 8), breast=framed(scrolls(worn(0xa8281c, 9, 0.6, 1.2), 0xf0d070, reps=1), 0xd8b460, 0.08), gem_g=bright(0xfff0c0), cape=cape_cloth(woven(0x9a2018, 10, folds=3), 0xd8b460, mark_flame))
def liadrin(k, w): hellscream(k, w, top=1.555)
@tier('dreadknight90', glow=0xffb020, lift=1.6, **_pl, rim=rolled(0x7c8aa0), plate=framed(edged(worn(0x4a5870, 1, 0.55, 1.3)), 0x8c9cb8, 0.05), shell=framed(worn(0x30405c, 2, 0.55, 1.3), 0x7a8aa4, 0.07), panel=framed(worn(0x2c3a54, 3, 0.55, 1.3), 0x6c7c98, 0.09), spike=fade(worn(0x34425a, 4, 0.6, 1.2), 0x9cb0d0, 0.75), stud=worn(0xb8c8e0, 5, 0.7, 1.2), boot=framed(edged(worn(0x3a4860, 6, 0.55, 1.2)), 0x8c9cb8, 0.07), under=hide(0x2a3040, 7), glove=hide(0x303848, 8), breast=framed(edged(worn(0x5a6c88, 9, 0.55, 1.3)), 0x9cb0d0, 0.06), bone_=bone(0xc4d4e8), gem_g=bright(0xffb828), cape=cape_cloth(woven(0x7a1c18, 10, folds=3), 0x8c9cb8, mark_skull))
def koltira(k, w):
    hy = k.hc[1]; open_helm(k, w, w.shell, w.rim, w.plate)
    with k.on('head', 'matte') as p: skull3(p, w.bone_, w.dark, (0, hy - 0.5, 1.95), 1.15, HEAD)
    spiked(k, w); F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.plate, h=0.14, skirt=[w.plate, w.shell, w.plate], L=0.25)
    lit_skull(k, 'chest', G, 1.06, 1.5, w.plate, w.dark, w.gem_g, out_=0.02)
    with k.on('waist', 'metal') as p: emblem(p, w.plate, B, 0.7, 0, 0.17, 0.14, HIPS, w.rim, out=0.035, pts=HEX)
    lit_skull(k, 'waist', B, 0.7, 1.05, w.bone_, w.dark, None, out_=0.055, bones=HIPS); hellscream_limbs(k, w); k.cape(w.cape)


# ═════════ Mail: a tusk standing by the head out of split rock with fire in it; a helm masked like a skull; great flared gauntlets ═════════
def masked(k, w):
    """A helm whose mask leaves the eyes dark-ringed and the mouth bare, a spike at the crown and a stone at the brow."""
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.helm, top=2.16, keel=0.05, low=1.88); k.sides(p, w.helm, a=66, rim=w.rim)
        sheet(p, w.helm, HEAD, k.HD(0.45, 0.5, [(2.02, 0.88), (1.93, 1.0, 0.03), (1.85, 1.05, 0.06)], -88, 88, keel=0.07, kw=46), ns=14, rim=w.rim, top_rim=True, rim_w=0.034)
        for q in (-1, 1): sheet(p, w.helm, HEAD, k.HD(0.45, 0.505, [(1.64, 1.05, 0.05), (1.5, 1.07, 0.08), (1.34, 1.0, 0.07), (1.16, 0.82, 0.04)], *sorted((q * 14, q * 88)), keel=0.08, kw=50), ns=8, rim=w.rim, top_rim=True, rim_w=0.03)
        plaque(p, w.rim, w.rim, [(-0.045, 0.16), (0.045, 0.16), (0.05, -0.02), (0.08, -0.16), (0, -0.22), (-0.08, -0.16), (-0.05, -0.02)], (0, hy - 0.6, 1.74), (1, 0, 0), (0, 0.1, 1), HEAD, thick=0.045, rim_w=0.012)
        great_horn(p, w.tusk, (0, hy - 0.36, 2.04), (0, -0.18, 1), 0.34, 0.075, HEAD, sides=6, n=4, power=1.0)
        for q in (-1, 1): ball(p, w.ear, (0.43 * q, hy + 0.06, 1.8), (0.11, 0.17, 0.2), HEAD, rings=6, sides=9)
    k.gem('head', w.gem_g, (0, hy - 0.545, 1.95), (0.055, 0.03, 0.055), HEAD)


def thrall(k, w, fire=True):
    masked(k, w); k.lames(3, 0.21, w.cloth, w.rim, sleeve=w.under, m='metal'); k.cap(w.shell, w.rim, 0.34, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for c, r in (((0.2, -0.12, 0.14), (0.2, 0.19, 0.17)), ((0.24, 0.12, 0.1), (0.18, 0.18, 0.16)), ((0.34, -0.03, 0.0), (0.14, 0.2, 0.15)), ((0.05, 0.02, 0.24), (0.17, 0.2, 0.12))): ball(p, w.rock_, Q + V(*c), r, SHO, rings=5, sides=8)  # the rock, in lumps
        plaque(p, w.shell, w.rim, [(-0.1, -0.2), (0.12, -0.24), (0.2, 0.0), (0.12, 0.28), (0.0, 0.42), (-0.12, 0.25)], Q + V(-0.12, -0.16, 0.14), (0.75, -0.65, 0), (0.1, 0.15, 1), SHO, thick=0.06, rim_w=0.034)
        great_horn(p, w.tusk, Q + V(-0.1, -0.04, 0.24), (0.12, -0.05, 1), 0.56, 0.095, SHO, curl=(-0.45, 0, 0.3), sides=8, n=7, power=0.7, bands=((0.08, w.rim, 1.25, 0.12),))
        for y in (-0.22, 0.0, 0.22): great_horn(p, w.tusk, Q + V(0.36, y, -0.06), (1, y, 0.1), 0.16, 0.045, SHO, sides=6, n=3, power=1.0)
    with k.on('shoulders', 'metal', True, True) as p:  # a plate on the rock's face with the fire on it
        plaque(p, w.badge, w.rim, [(-0.12, 0.1), (0, 0.17), (0.12, 0.1), (0.1, -0.07), (0, -0.18), (-0.1, -0.07)], Q + V(0.2, -0.33, 0.12), (1, 0, 0), (0, 0.35, 1), SHO, thick=0.035, rim_w=0.022)
    if fire: flame(k, w.fire_g, Q + V(0.22, 0.02, 0.26), 0.34, 0.075, 3, lean=(0.2, 0.05, 1))
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q - AX * 0.09, AX, FRONT, 0.33, 0.34, 0.16, 13, SHO, flare=0.4)


V_ = [(0, -0.2), (0.07, -0.08), (0.21, 0.07), (0.19, 0.14), (0.0, 0.0), (-0.19, 0.14), (-0.21, 0.07), (-0.07, -0.08)]
def mail_body(k, w, robe=False):
    F, G, B = trunk(k, w, waist=w.cloth, wrim=w.rim, collar=w.cloth, belt=w.belt, h=0.12, skirt=[w.scale, w.cloth, w.scale], L=0.27, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)) if k.who == 'Mage' else ((1.2, 0.8), (1.13, 0.98), (1.04, 1.08), (0.95, 1.07), (0.84, 0.98)), pouch=w.cloth if k.who == 'Mage' else None)
    with k.on('chest', 'metal') as p:
        emblem(p, w.shell, G, 1.05, 0, 0.21, 0.15, CHEST, w.rim, out=0.03, pts=[(x / 0.21, (y + 0.03) / 0.17) for x, y in V_])
        plaque(p, w.cloth, w.rim, [(-0.1, 0), (0.1, 0), (0.06, -0.14), (0, -0.21), (-0.06, -0.14)], (0, -0.375, 0.63), (1, 0, 0), (0, 0.12, 1), HIPS, thick=0.03, rim_w=0.02)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.0), 0.06), (0.045, 0.028, 0.055), CHEST); badge(k, w, B, w.rim, w.gem_g, pts=DISC, r=(0.12, 0.12))
    C, N = limbs(k, w, brac=w.cloth, thigh=w.fur, knee=w.shell, greave=w.cloth, toe=w.shell, kk=1.35, r=0.175, flare=1.6, bflare=1.55, width=0.13, pants=w.under)
    with k.on('feet', 'metal', True) as p: plaque(p, w.shell, w.rim, [(-0.1, -0.03), (-0.09, 0.12), (0, 0.18), (0.09, 0.12), (0.1, -0.03), (0, -0.14)], N.at(0, *N.row_at(0.3), 0.03), (1, 0, 0), (0, -0.12, 1), ll(), thick=0.035, rim_w=0.022, warp=lambda x, y: -2.4 * x * x)
    k.gem('feet', w.gem_g, N.at(0, *N.row_at(0.31), 0.065), (0.036, 0.018, 0.046), ll(), True); k.cape(w.cape)
@tier('shaman90', glow=0x303030, dark=DK, rim=rolled(0xb09a90), helm=framed(edged(worn(0x4a40a0, 1, 0.6, 1.25)), 0xb8a090, 0.06), shell=framed(edged(worn(0x8a7a78, 2, 0.6, 1.25)), 0xc8b4a4, 0.07), tusk=fade(worn(0x9a928c, 3, 0.7, 1.2), 0xf0e8dc, 0.55), rock_=rock(0x46444c, 0x7a3020), ear=rock(0x2a2834, 0xb02820), cloth=framed(edged(worn(0x5a3c78, 4, 0.6, 1.25)), 0xa88c98, 0.06), scale=framed(scales(0x4a3c98, 0x8a78d0, 6, 6), 0xa87898, 0.09), fur=pelt(0x6a4a30, 5), under=hide(0x342830, 6), glove=hide(0x4a2c38, 7), belt=framed(studs(hide(0x6a5058, 8), 0xc8b8b0, n=8, y=0.5), 0xa89890, 0.1), breast=framed(scrolls(worn(0x5c4490, 9, 0.6, 1.25), 0xb8a0b8, reps=1), 0xb8a0a8, 0.07), gem_g=bright(0xff8020), badge=crest(worn(0x8a7a78, 14, 0.6, 1.25), 0xff7a20, mark_flame), fire_g=fade(bright(0x2090ff), 0x90e0ff, 0.6), cape=cape_cloth(woven(0x7a3018, 10, folds=3), 0xc89048, mark_flame))
def thralls(k, w): thrall(k, w); mail_body(k, w)
@tier('archer90', glow=0x303030, dark=DK, rim=rolled(0xa8a4a0), helm=framed(edged(worn(0x8a2c20, 1, 0.6, 1.25)), 0xb8a898, 0.06), shell=framed(edged(worn(0x7c8488, 2, 0.6, 1.25)), 0xb8bcb8, 0.07), tusk=fade(worn(0x9a9a98, 3, 0.7, 1.2), 0xf0ece4, 0.55), rock_=scales(0x5c7074, 0xa8bcb8, 5, 5), ear=worn(0x4a5058, 11), cloth=framed(edged(worn(0x8a3a20, 4, 0.6, 1.25)), 0xb08048, 0.06), scale=framed(scales(0x8a3420, 0xc06838, 6, 6), 0xb08848, 0.09), fur=pelt(0x6a4c34, 5), under=hide(0x3a2c24, 6), glove=hide(0x6a3a24, 7), belt=framed(studs(hide(0x6a4028, 8), 0xc8b8a0, n=8, y=0.5), 0xb08848, 0.1), breast=framed(edged(worn(0x9aa0a4, 9, 0.6, 1.25)), 0x9a4a28, 0.1), gem_g=bright(0x30a0f0), badge=crest(worn(0x7c8488, 14, 0.6, 1.25), 0x3090c0, mark_leaf), fire_g=fade(bright(0xff6a10), 0xffd060, 0.6), cape=cape_cloth(woven(0x7a2c18, 10, folds=3), 0xb08848, mark_leaf))
def sylvanas(k, w): thrall(k, w); mail_body(k, w)


# ═════════ Leather: an open-faced helm with a spike on the brow; a tall steel leaf by the neck, claws of steel fanned over fur, fire behind ═════════
def hooded_helm(k, w):
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.helm, top=2.16, keel=0.05, low=1.86); k.sides(p, w.helm, a=70, rim=w.rim)
        sheet(p, w.panel, HEAD, k.HD(0.45, 0.5, [(2.02, 0.88), (1.93, 1.0, 0.03), (1.855, 1.05, 0.07)], -90, 90, keel=0.08, kw=40), ns=14, rim=w.rim, top_rim=True, rim_w=0.026)
        for q in (-1, 1): sheet(p, w.panel, HEAD, k.HD(0.45, 0.505, [(1.66, 1.05, 0.05), (1.5, 1.07, 0.08), (1.34, 1.0, 0.07), (1.1, 0.82, 0.05)], *sorted((q * 17, q * 90)), keel=0.06, kw=50), ns=8, rim=w.rim, top_rim=True, rim_w=0.024)
        great_horn(p, w.steel, (0, hy - 0.4, 2.0), (0, -0.3, 1), 0.3, 0.06, HEAD, sides=6, n=4, power=1.0); diamond(p, w.steel, w.rim, (0, hy - 0.56, 1.93), (0, -1, 0.25), UP, 0.06, 0.1, HEAD)
        for q in (-1, 1):
            for a in (30, 50, 70): B = k.HD(0.45, 0.5, [(1.95, 1.0), (1.9, 1.04)], -90, 90); ball(p, w.steel, B.at(a * q, 1.93, 1.03, 0.0, 0.01), 0.024, HEAD, rings=4, sides=6)


def garona(k, w):
    hooded_helm(k, w); k.lames(3, 0.19, w.navy, w.rim, sleeve=w.under, m='metal'); k.cap(w.navy, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.steel, w.gold, [(-0.13, -0.16), (0.1, -0.2), (0.17, 0.08), (0.12, 0.34), (-0.02, 0.56), (-0.12, 0.3), (-0.17, 0.06)], Q + V(-0.11, -0.1, 0.12), (0.7, -0.7, 0), (-0.12, 0.1, 1), SHO, thick=0.055, rim_w=0.03, warp=lambda x, y: -1.0 * x * x)
        for a, L, z in ((42, 0.42, 0.12), (18, 0.5, 0.05), (-8, 0.52, -0.02), (-32, 0.48, -0.08)): blade(p, w.steel, w.rim, Q + V(0.08, -0.12, z), a, L, 0.085, SHO, thick=0.04, rim_w=0.02, hook=-1.6)
        for x, z, t in ((0.06, 0.22, 60), (0.17, 0.12, 25)): d = math.radians(t); plaque(p, w.panel, w.rim, [(-0.06, -0.08), (0.06, -0.08), (0.07, 0.1), (-0.07, 0.1)], Q + V(x, -0.27, z), (math.sin(d), -0.2, -math.cos(d)), (math.cos(d), 0, math.sin(d)), SHO, thick=0.06, rim_w=0.02)
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q - AX * 0.06, AX, FRONT, 0.31, 0.32, 0.22, 17, SHO, flare=0.35)
    flame(k, w.fire_g, Q + V(0.16, 0.08, 0.2), 0.36, 0.08, 4, lean=(0.25, 0.05, 1))
@tier('rogue90', glow=0xffa020, dark=DK, rim=rolled(0x9a948c), helm=framed(edged(hide(0x3a3c4c, 1)), 0x8a8480, 0.05), panel=framed(hide(0xa02c20, 2, 0.6, 1.2), 0x8a8480, 0.07), steel=framed(edged(worn(0xa8a49c, 3, 0.65, 1.2)), 0xd8d0c0, 0.05), gold=rolled(0xe0c070), navy=framed(hide(0x34384c, 4, 0.6, 1.25), 0x8a8480, 0.05), fur=pelt(0x7a5a38, 5), under=hide(0x8a2820, 6), glove=hide(0x30303c, 7), belt=framed(studs(hide(0x6a2820, 8), 0xc8c0b0, n=7), 0xa8a098, 0.12), breast=framed(studs(hide(0x34344a, 9), 0xd8b060, n=5, y=0.85), 0xa8a098, 0.06), fire_g=fade(bright(0xff7a10), 0xffe060, 0.55), gem_g=bright(0xffc020), cape=cape_cloth(woven(0x2c2c3c, 10, folds=3), 0x8a8480, mark_skull))
def garonas(k, w):
    garona(k, w); F, G, B = trunk(k, w, waist=w.under, wrim=w.rim, collar=w.navy, belt=w.belt, h=0.12, skirt=[w.navy], seg=((34, 92),), L=0.32)
    with k.on('chest', 'metal') as p:
        emblem(p, w.gold, G, 1.06, 0, 0.17, 0.13, CHEST, w.rim, out=0.035, pts=((0, -0.6), (0.5, -0.2), (1, 0.75), (0.45, 0.5), (0, 1), (-0.45, 0.5), (-1, 0.75), (-0.5, -0.2)))
        for q in (-1, 1): plaque(p, w.steel, w.gold, [(0, 0), (0.1 * q, 0.02), (0.2 * q, -0.12), (0.17 * q, -0.27), (0.1 * q, -0.17), (0.02 * q, -0.12)][::q], (0.09 * q, -0.375, 0.64), (1, 0.45 * q, 0), (0, 0.12, 1), HIPS, thick=0.03, rim_w=0.014)
    badge(k, w, B, w.steel, pts=DISC, r=(0.1, 0.09)); C, N = limbs(k, w, brac=w.navy, thigh=w.under, knee=w.steel, greave=w.navy, toe=w.steel, kk=1.3, r=0.15, flare=1.55, bflare=1.45, width=0.12); k.gem('feet', w.gem_g, N.at(0, *N.row_at(0.3), 0.03), (0.036, 0.02, 0.05), ll(), True); k.cape(w.cape)
@tier('druid90', glow=0x50f0a0, dark=DK, rim=rolled(0x98907c), helm=framed(edged(hide(0x8a5a1c, 1)), 0x8a7c5c, 0.05), panel=framed(hide(0xa87024, 2, 0.6, 1.2), 0x8a7c5c, 0.07), steel=framed(edged(worn(0x9c9884, 3, 0.65, 1.2)), 0x60c890, 0.05), gold=rolled(0x80d8a0), navy=framed(hide(0x6a3c20, 4, 0.6, 1.25), 0x8a7c5c, 0.05), fur=pelt(0x6a6048, 5), under=hide(0x5a3a20, 6), glove=hide(0x5a3420, 7), belt=framed(studs(hide(0x5a4430, 8), 0xc8c0a0, n=7), 0x98907c, 0.12), breast=framed(scrolls(hide(0x7a4a20, 9), 0x60d890, reps=1), 0x98907c, 0.06), robe=flow(woven(0x5a4420, 11, folds=5), 0x8a6a28, n=2, seed=37, w=0.1, halo=0.0), front=framed(loops(woven(0x4a2c18, 12), 0x50e890, n=2), 0x98907c, 0.08), hem=pelt(0x7a7058, 13), fire_g=fade(bright(0xff8a18), 0xffe070, 0.55), gem_g=bright(0x50f0a0), cape=cape_cloth(woven(0x5a3a1c, 10, folds=3), 0x98907c, mark_leaf))
def runetotem(k, w):
    garona(k, w); F, G, B = trunk(k, w, m='matte', back=w.navy, waist=w.under, wrim=w.rim, collar=w.navy, belt=w.belt, h=0.12); badge(k, w, B, w.steel, w.gem_g, pts=DISC, r=(0.1, 0.09))
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.07), 0.03), (0.055, 0.03, 0.055), CHEST); gown(k, w, w.robe, w.hem, side=w.navy, sa=42, sw=14, brac=w.navy, m='metal'); k.hang(w.front, w.rim, [(-0.1, 0), (0.1, 0), (0.13, 0.26), (0.0, 0.44), (-0.13, 0.26)], at=(0, -0.385, 0.66), tilt=0.13); k.cape(w.cape)


# ═════════ Cloth: horns standing up out of a collar either side of the face, a beaked mask, wings like flames at the shoulders hung with teeth ═════════
def horned_collar(k, w):
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        p.loose = True
        plaque(p, w.dark_, w.rim, [(-0.24, 0.0), (0.24, 0.0), (0.3, 0.42), (0.15, 0.7), (0.0, 0.98), (-0.15, 0.7), (-0.3, 0.42)], (0, hy + 0.5, 1.25), (1, 0, 0), (0, 0.06, 1), HEAD, thick=0.045, rim_w=0.03, warp=lambda x, y: -1.0 * x * x)  # its back, a leaf behind the head
        for q in (-1, 1): great_horn(p, w.horn, (0.37 * q, hy - 0.2, 1.2), (0.62 * q, -0.24, 1), 1.02, 0.095, HEAD, curl=(-1.25 * q, 0.16, 0.45), sides=8, n=10, power=0.62, squash=(1, 0.8), bands=((0.05, w.rim, 1.25, 0.08), (0.28, w.rim, 1.12, 0.03), (0.4, w.rim, 1.1, 0.03)))
    with k.on('head', 'metal') as p:
        k.helmed = False
        M = k.HD(0.42, 0.485, [(1.56, 1.0, 0.06), (1.46, 1.02, 0.12), (1.33, 0.9, 0.12), (1.17, 0.72, 0.06)], -70, 70, keel=0.12, kw=34); sheet(p, w.mask, HEAD, M, ns=12, rim=w.rim, top_rim=True, rim_w=0.02)
        plaque(p, w.rim, w.rim, [(0, 0.1), (0.05, 0.02), (0.04, -0.2), (0, -0.33), (-0.04, -0.2), (-0.05, 0.02)], (0, hy - 0.66, 1.5), (1, 0, 0), (0, 0.18, 1), HEAD, thick=0.03, rim_w=0.01)
        for q in (-1, 1):
            for a, z in ((26, 1.27), (44, 1.27)): r = M.row_at(z); at = M.at(a * q, *r); great_horn(p, w.horn, at, (0.4 * q, -0.4, -1), 0.13, 0.028, HEAD, sides=5, n=3, power=1.0)


def wings(k, w, spread=True):
    k.lames(3, 0.19, w.cloth, w.rim, sleeve=w.under, m='metal'); k.cap(w.cloth, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        W_ = [(-0.14, -0.14), (0.1, -0.2), (0.26, 0.02), (0.33, 0.28), (0.33, 0.54), (0.24, 0.74), (0.2, 0.48), (0.1, 0.32), (-0.04, 0.24), (-0.15, 0.06)]
        plaque(p, w.wing, w.rim, W_, Q + V(0.0, -0.1, 0.12), (1, -0.12, 0), (0.12, 0.1, 1), SHO, thick=0.07, rim_w=0.036, warp=lambda x, y: -0.5 * x * x)
        plaque(p, w.wing, w.rim, [(x * 0.8, y * 0.85) for x, y in W_], Q + V(-0.02, 0.14, 0.12), (1, 0.25, 0), (0.1, 0.25, 1), SHO, thick=0.06, rim_w=0.032)
        for x, z, L in ((0.28, 0.06, 0.26), (0.33, -0.06, 0.28), (0.3, -0.18, 0.24)): great_horn(p, w.tooth, Q + V(x, -0.12, z), (0.8, -0.25, -0.55), L, 0.045, SHO, curl=(0, 0, -0.5), sides=6, n=4, power=0.9)
        for y in (0.08, 0.22): great_horn(p, w.tooth, Q + V(0.33, y, -0.06), (0.9, y, -0.5), 0.24, 0.042, SHO, curl=(0, 0, -0.5), sides=6, n=4, power=0.9)
        great_horn(p, w.tooth, Q + V(0.12, -0.2, 0.3), (0.3, -0.3, 1), 0.2, 0.04, SHO, sides=6, n=3, power=1.0)
        ring(p, w.rim, Q + V(0.0, -0.335, 0.02), 0.1, 0.032, SHO, X=(1, 0.08, 0), Y=(0, 0.25, 1)); ball(p, w.wing, Q + V(0.0, -0.325, 0.02), (0.09, 0.03, 0.09), SHO, rings=5, sides=10)
    k.gem('shoulders', w.gem_g, Q + V(0.0, -0.352, 0.02), (0.05, 0.028, 0.05), SHO, True, True, rings=5, sides=9)


def guldan(k, w):
    horned_collar(k, w); k.mantle(w.cloth, w.rim, a=20, rows=((1.3, 0.86), (1.2, 1.0), (1.05, 1.18))); wings(k, w)
    F, G, B = trunk(k, w, waist=w.dark_, wrim=w.rim, collar=w.cloth, belt=w.belt, h=0.18, back=w.dark_, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)), pouch=w.dark_)
    with k.on('chest', 'metal') as p: emblem(p, w.rim, G, 1.03, 0, 0.12, 0.1, CHEST, w.rim, out=0.03, pts=CREST)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.03), 0.045), (0.045, 0.026, 0.045), CHEST)
    with k.on('waist', 'metal') as p: emblem(p, w.dark_, B, 0.69, 0, 0.13, 0.13, HIPS, w.rim, out=0.035, pts=DISC); ring(p, w.gemrim, (0, -0.43, 0.69), 0.065, 0.017, HIPS, Y=(0, 0.05, 1))
    k.gem('waist', w.gem_g, (0, -0.43, 0.69), (0.035, 0.02, 0.035), HIPS)
    gown(k, w, w.robe, w.hem, front=w.front, fw=19, side=w.side, sa=42, sw=13, brac=w.belt, back=w.cloth, m='metal', shoe=w.cloth, flare=(0.44, 0.42))
    with k.on('chest', 'metal') as p:
        plaque(p, w.dark_, w.rim, [(-0.11, 0), (0.11, 0), (0.13, -0.17), (0, -0.25), (-0.13, -0.17)], (0, -0.42, 0.62), (1, 0, 0), (0, 0.16, 1), HIPS, thick=0.03, rim_w=0.02)
        plaque(p, w.front, w.rim, [(-0.17, 0.16), (0.17, 0.16), (0.2, -0.06), (0.09, -0.03), (0, -0.13), (-0.09, -0.03), (-0.2, -0.06)], (0, -0.462, 0.27), (1, 0, 0), (0, 0.17, 1), HIPS, thick=0.03, rim_w=0.013, warp=lambda x, y: -0.35 * x * x)  # the bright panel low on the skirt
    with k.on('chest') as p:
        for i in range(7): x = -0.12 + 0.04 * i; blade_geo(p, w.feather, (x, -0.462 + abs(x) * 0.15, 0.41), V(x * 1.2, -0.12, -1), V(1, 0, 0), 0.17 - abs(x) * 0.4, 0.05, t=0.025, bones=HIPS)
    with k.on('hands', 'metal', True) as p: s = k.ARM(0.6, 0.165, [(0.1, 1.18), (0.05, 1.05), (0.0, 1.0)]); sheet(p, w.cloth, la(), s, ns=14, thick=0.02, rim=w.rim, top_rim=True, rim_w=0.022)
    k.cape(w.cape)
def _cloth(main, dk, trim, robe, front, belt, seed=1, mask=0x9a98a4, feather=0x3a3a5a):
    return dict(dark=DK, rim=rolled(trim), cloth=framed(woven(main, seed, folds=2), trim, 0.05), wing=fade(framed(edged(worn(main, seed + 1, 0.6, 1.25)), trim, 0.05), dk, 0.75), dark_=framed(edged(worn(dk, seed + 2, 0.6, 1.3)), trim, 0.06), horn=fade(ringed(0x5a5660, 0x2c2a34, 9), 0xc8c4cc, 0.55), tooth=fade(worn(0x6a6670, seed + 3, 0.6, 1.2), 0xe0dce0, 0.5), mask=framed(edged(worn(mask, seed + 4, 0.65, 1.2)), trim, 0.05), under=woven(dk, seed + 5), glove=hide(dk, seed + 6), belt=framed(studs(hide(belt, seed + 7), 0xc8c4c8, n=9), trim, 0.1), robe=woven(robe, seed + 8, folds=6), side=framed(woven(main, seed + 9, folds=3), trim, 0.06), hem=framed(studs(hide(dk, seed + 10), 0xc8c4d0, n=6), trim, 0.16), front=framed(woven(front, seed + 11, folds=1), trim, 0.07), breast=framed(edged(woven(main, seed + 12, folds=1)), trim, 0.08), feather=pelt(feather, seed + 13))
@tier('mage90', glow=0xb060ff, lift=1.35, **_cloth(0xb85c1c, 0x2c2c44, 0x8a88a0, 0x34344c, 0x4a3038, 0x2c2c40), gemrim=rolled(0xc080f0), gem_g=bright(0xb050ff), cape=cape_cloth(woven(0xa04c18, 40, folds=3), 0x8a88a0, mark_flame))
def sunstrider(k, w): guldan(k, w)
@tier('priest90', glow=0xffc040, lift=1.5, **_cloth(0x264844, 0x34302c, 0x8a7a54, 0x2a2c30, 0xb8782c, 0x40342a, 3, mask=0x8c887c, feather=0x3a5058), gemrim=rolled(0xe8b040), gem_g=bright(0xffc030), cape=cape_cloth(woven(0x24403c, 41, folds=3), 0xb08838, mark_diamonds))
def zabra(k, w): guldan(k, w)
@tier('warlock90', glow=0xff4030, lift=1.45, **_cloth(0x5c2c68, 0x3c2830, 0x8c7480, 0x44264e, 0xa02428, 0x4a2c30, 5, mask=0x7c7484, feather=0x4a3840), gemrim=rolled(0xe04838), gem_g=bright(0xff3a28), cape=cape_cloth(woven(0x4c2458, 42, folds=3), 0x9c6c70, mark_skull))
def guldans(k, w): guldan(k, w)
