# Tier 10 (Nether Rift CX's), the last: Ymirjar Lord, Lightsworn, Shadowblade, Ahn'Kahar Blood Hunter, Lasherweave, Bloodmage,
# Crimson Acolyte, Dark Coven and Frost Witch (tiers.py builds them; tierkit.py and tierkin.py have the parts).
from tierkin import *
SETS = {}; tier = register(SETS)
def knotwork(base, line, n=3, w=0.06):
    """Two cords plaited along a swatch, one passing over the other in turn."""
    t = hexc(line)
    def fn(u, v):
        out_ = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        for q in (1, -1):
            y = 0.5 + q * 0.2 * np.sin(u * n * 2 * math.pi); d = np.abs(v - y); over = (np.sin(u * n * 2 * math.pi + math.pi / 4) * q > -0.3)
            out_ = np.where(d < w * 1.7, out_ * 0.35, out_); out_ = np.where((d < w) & (over | (np.abs(v - 0.5) > 0.07)), t[None, None] * (1.15 - 0.5 * d / w), out_)
        return out_
    return fn


# ═════════ Ymirjar Lord's: grey iron worked with gold knots, a visor under a broad crest, axe-heads standing on the shoulders and hammer-hafts through them ═════════
_y, _yg = 0x6a7074, 0xe0b030
@tier('knight10', glow=0xffd040, plate=framed(edged(worn(_y, 1, 0.55, 1.3)), 0x9aa0a4, 0.06), knot=framed(knotwork(worn(0x4a5054, 2, 0.55, 1.25), _yg), 0xa8aeb0, 0.09), rim=rolled(0xa0a6aa), gold=worn(_yg, 3, 0.6, 1.2), haft=banded(worn(0x8a7860, 4, 0.55, 1.2), _yg, 4), black=worn(0x34383c, 5, 0.55, 1.35), axe=framed(edged(worn(0x7e8488, 6, 0.55, 1.3)), 0xc0c4c6, 0.08, 0.014), under=worn(0x2e3236, 7), glove=worn(0x444a4e, 8, 0.6, 1.3), dark=DK, breast=framed(knotwork(worn(0x646a6e, 9, 0.55, 1.25), _yg, n=2, w=0.05), 0xa0a6aa, 0.05), gem_g=bright(0xffd030), eye_g=bright(0xffe890), fur=pelt(0x6a5a48, 10), cape=cape_cloth(woven(0x30363a, 11, folds=3), _yg, mark_key))
def ymirjar(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.plate, w.rim, cheek=w.plate, dark=w.dark, brow=w.knot, open_=10, keel=0.12); eyes(k, w.eye_g, r=0.034)
    with k.on('head', 'metal') as p:  # the crest: a broad plate over the brow, its shoulders squared, down the nose to a point
        plaque(p, w.knot, w.rim, [(0, -0.42), (0.06, -0.12), (0.15, -0.05), (0.26, 0.02), (0.25, 0.26), (0.12, 0.32), (0, 0.27), (-0.12, 0.32), (-0.25, 0.26), (-0.26, 0.02), (-0.15, -0.05), (-0.06, -0.12)], (0, hy - 0.57, 1.95), (1, 0, 0), (0, 0.28, 1), HEAD, thick=0.055, rim_w=0.024, warp=lambda x, y: 1.0 * x * x)
        for q in (-1, 1): spine_tube(p, w.gold, [V(0.02 * q, hy - 0.615, 1.88), V(0.12 * q, hy - 0.57, 1.98), V(0.11 * q, hy - 0.51, 2.12), V(0.0, hy - 0.52, 2.13)], [0.014, 0.018, 0.018, 0.012], HEAD, sides=5); great_horn(p, w.black, (0.36 * q, hy - 0.05, 1.98), (1 * q, 0.1, 0.3), 0.42, 0.11, HEAD, curl=(-0.6 * q, -0.3, 0.9), sides=8, n=7, bands=((0.08, w.gold, 1.2, 0.09),))
    k.gem('head', w.gem_g, (0, hy - 0.62, 2.02), (0.05, 0.03, 0.07), HEAD)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.knot, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.axe, w.rim, [(-0.12, -0.12), (0.12, -0.12), (0.14, 0.1), (0.3, 0.24), (0.26, 0.48), (0.06, 0.66), (-0.06, 0.46), (-0.2, 0.42), (-0.24, 0.18), (-0.14, 0.08)], Q + V(0.0, 0.08, 0.12), (0.95, -0.3, 0), (0.12, 0, 1), SHO, thick=0.09, rim_w=0.034)
        spine_tube(p, w.haft, [Q + V(0.12, 0.02, 0.1), Q + V(0.34, 0.02, 0.13), Q + V(0.5, 0.02, 0.16)], [0.085, 0.085, 0.085], SHO, sides=9); spine_tube(p, w.axe, [Q + V(0.44, 0.02, 0.15), Q + V(0.47, 0.02, 0.155), Q + V(0.58, 0.02, 0.17), Q + V(0.6, 0.02, 0.175)], [0.1, 0.14, 0.14, 0.09], SHO, sides=6)
        spine_tube(p, w.gold, [Q + V(0.1, -0.02, 0.28), Q + V(-0.06, -0.0, 0.4), Q + V(0.12, 0.0, 0.52), Q + V(0.18, -0.02, 0.4), Q + V(0.0, -0.0, 0.3)], [0.012, 0.018, 0.018, 0.018, 0.012], SHO, sides=5)
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q - AX * 0.07, AX, FRONT, 0.32, 0.33, 0.13, 17, SHO, flare=0.4)
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.knot, h=0.14, skirt=[w.plate, w.knot, w.plate], L=0.26)
    badge(k, w, B, w.plate, w.gem_g, pts=((-1.4, 0), (-0.9, 0.9), (0.9, 0.9), (1.4, 0), (0.9, -0.9), (-0.9, -0.9)), r=(0.09, 0.09)); C, N = limbs(k, w, brac=w.knot, thigh=w.plate, knee=w.plate, greave=w.plate, toe=w.plate, kk=1.35, r=0.165, flare=1.45, bflare=1.55)
    with k.on('feet', 'metal', True) as p: spine_tube(p, w.gold, [N.at(a, *N.row_at(0.3 - abs(a) * 0.0008), 0.018) for a in (-40, -20, 0, 20, 40)], [0.008, 0.018, 0.022, 0.018, 0.008], ll(), sides=5)
    k.cape(w.cape)


# ═════════ Lightsworn: bronze scrollwork over forest green, a crested open helm, braziers burning on the shoulders before dark wards ═════════
_l, _lg = 0xa8783c, 0x2e4a3a
@tier('paladin10', glow=0xffa838, bronze=framed(edged(worn(_l, 1, 0.55, 1.25)), 0xe0b070, 0.06), plate=framed(worn(0x3a5244, 2, 0.55, 1.3), 0xb8844a, 0.08), rim=rolled(0xc89454), ward=framed(edge_line(worn(0x3a3430, 3, 0.55, 1.35), 0x4a8a6a, ((0.16, 0.04),)), 0xb8844a, 0.07), scroll=worn(0xc89048, 4, 0.55, 1.2), scarf=woven(0x2a6a58, 5), robe=woven(0x2e4438, 6, folds=5), hem=framed(knotwork(woven(0x4a3a24, 7), 0xd09a50, n=6, w=0.07), 0xc89454, 0.12), front=framed(woven(0x5a3018, 8, folds=2), 0xc89454, 0.1), under=woven(0x24342c, 9), glove=worn(0x34443c, 10, 0.6, 1.25), dark=DK, fire_g=lambda u, v: hexc(0xff9018)[None, None] * (1.25 - 0.55 * v), crest=framed(flames(worn(0xb85a1c, 11, 0.55, 1.2), (0xf08828, 0xffc860), reps=2, h=0.6), 0xe0a860, 0.07), breast=framed(scrolls(worn(0x8a6638, 12, 0.55, 1.2), 0xe8bc78, reps=1), 0xc89454, 0.06), gem_g=bright(0xffb040), cape=cape_cloth(woven(0x24402f, 13, folds=3), 0xc89454, mark_flame))
def lightsworn(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.crest, top=2.16, keel=0.04, low=1.8); k.sides(p, w.bronze, a=62, rim=w.rim); sheet(p, w.bronze, HEAD, k.HD(0.45, 0.505, [(1.98, 0.88, 0.02), (1.88, 1.02, 0.04), (1.78, 1.05, 0.06)], -92, 92, keel=0.07), ns=14, rim=w.rim, top_rim=True, rim_w=0.026)
        for q in (-1, 1): sheet(p, w.plate, HEAD, k.HD(0.45, 0.505, [(1.7, 1.04, 0.0), (1.5, 1.05, 0.01), (1.32, 1.0, 0.0)], *sorted((q * 44, q * 92))), ns=5, rim=w.rim, top_rim=True, rim_w=0.024); great_horn(p, w.crest, (0.24 * q, hy - 0.34, 2.02), (0.35 * q, 0, 1), 0.34, 0.07, HEAD, curl=(-0.6 * q, 0, 0), sides=7, n=5)
        plaque(p, w.crest, w.rim, [(0, -0.16), (0.09, -0.04), (0.12, 0.12), (0.05, 0.16), (0, 0.36), (-0.05, 0.16), (-0.12, 0.12), (-0.09, -0.04)], (0, hy - 0.55, 1.93), (1, 0, 0), (0, 0.28, 1), HEAD, thick=0.05, rim_w=0.02)
    k.gem('head', w.gem_g, (0, hy - 0.575, 1.96), (0.034, 0.022, 0.05), HEAD)
    with k.on('head') as p: sheet(p, w.scarf, HEAD, k.HD(0.41, 0.44, [(1.3, 0.98), (1.19, 1.02), (1.07, 1.18)], -76, 76), ns=10)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.bronze, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.ward, w.rim, [(-0.18, -0.1), (0.14, -0.1), (0.24, 0.16), (0.22, 0.52), (0.0, 0.66), (-0.14, 0.52), (-0.2, 0.2)], Q + V(-0.02, 0.14, 0.08), (0.96, -0.2, 0), (0.14, 0, 1), SHO, thick=0.08, rim_w=0.034)
        coil(p, w.scroll, Q + V(0.05, -0.28, 0.05), 0.15, 0.05, SHO, (1, 0.2, 0), (0, 0.3, 1), turns=1.3, start=math.pi * 0.5, n=13, sides=7)
        spine_tube(p, w.bronze, [Q + V(0.27, -0.02, 0.0), Q + V(0.3, -0.02, 0.08), Q + V(0.34, -0.02, 0.2), Q + V(0.355, -0.02, 0.26)], [0.06, 0.08, 0.155, 0.17], SHO, sides=9); [great_horn(p, w.scroll, Q + V(0.35 + 0.15 * math.cos(t), -0.02 + 0.15 * math.sin(t), 0.22), (math.cos(t) * 0.5, math.sin(t) * 0.5, 1), 0.16, 0.034, SHO, sides=5, n=3) for t in np.linspace(0, 2 * math.pi, 7)[:-1]]
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.fire_g, Q + V(0.35 + x, -0.02 + y, 0.2), (x * 2, 0, 1), L, 0.07, SHO, curl=(c, 0, 0.1), sides=6, n=6) for x, y, L, c in ((0.0, 0.0, 0.5, 0.3), (-0.06, 0.03, 0.38, 0.4), (0.06, -0.02, 0.4, -0.4), (0.02, 0.06, 0.32, 0.2))]
    F, G, B = trunk(k, w, collar=w.bronze, belt=w.bronze, h=0.12, back=w.plate, pouch=w.plate)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): coil(p, w.scroll, G.at(25 * q, *G.row_at(1.08), 0.03), 0.085, 0.028, CHEST, (q, 0.45, 0), UP, turns=1.2, start=math.pi * 0.6, n=11, sides=6)
        emblem(p, w.bronze, G, 1.04, 0, 0.08, 0.11, CHEST, w.rim, out=0.035, pts=CREST)
    badge(k, w, B, w.bronze, w.gem_g, pts=HEX, r=(0.12, 0.09)); gown(k, w, w.robe, w.hem, front=w.front, fw=20, side=w.plate, sa=43, sw=12, brac=w.plate, back=w.bronze, m='metal', hem_h=0.17, shoe=w.bronze)
    for x, z, s in ((0, 0.46, 0.05), (0, 0.33, 0.04), (0, 0.23, 0.03)): k.gem('chest', w.gem_g, (x, -0.44 - (0.5 - z) * 0.14, z), (s * 0.6, 0.018, s), HIPS)
    k.cape(w.cape)


# ═════════ Shadowblade's: slate-blue leather, a smooth helm with a single green eye that smokes, thorned shoulders, a spine laid down the breast ═════════
_sb, _sg = 0x4e6480, 0x90f020
@tier('rogue10', glow=0xb0ff40, slate=framed(edged(hide(_sb, 1, 0.55, 1.3)), 0x7a92ae, 0.05), helm_=worn(0x5e768e, 2, 0.6, 1.3), rim=rolled(0x86a0b8), thorn=fade(bone(0xc8b888, 3), 0x90e030, 0.65, 0.3), spine=bone(0xd8c890, 4), brown=framed(hide(0x5a4838, 5), 0x8a7456, 0.06), under=hide(0x2e3a4c, 6), glove=hide(0x4a4038, 7), dark=DK, eye_g=lambda u, v: hexc(0x90ff20)[None, None] * (0.8 + 0.5 * v), smoke_g=lambda u, v: hexc(0x50b010)[None, None] * (1.0 - 0.65 * v), breast=framed(chevrons(hide(0x58708c, 8), (0x3a4a60, 0x7a6448), n=3, w=0.09, slope=-1.0), 0x7a92ae, 0.05), shard=framed(worn(0x90d840, 9, 0.55, 1.3), 0x86a0b8, 0.1), boot=framed(hide(0x48586e, 10), 0x8a7456, 0.06), cape=cape_cloth(woven(0x2a3648, 11, folds=3), 0x80c030, mark_skull))
def shadowblade(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # one smooth shell, seams riveted down it, a ring round the eye
        S_ = k.HD(0.445, 0.495, [(2.12, 0.34, 0.02), (2.04, 0.68, 0.03), (1.9, 0.94, 0.04), (1.7, 1.04, 0.05), (1.48, 1.03, 0.07), (1.32, 0.9, 0.09), (1.18, 0.72, 0.09)], 0, 360, keel=0.07, kw=40); sheet(p, w.helm_, HEAD, S_, ns=22, rim=w.rim, rim_w=0.03, cap=2.15)
        c = S_.at(0, *S_.row_at(1.76), 0.0); ring(p, w.rim, c + V(0, 0.0, 0), 0.155, 0.042, HEAD, n=17); ring(p, w.brown, c + V(0, -0.02, 0), 0.115, 0.02, HEAD, n=15)
        for q in (-1, 1):
            spine_tube(p, w.rim, [S_.at((12 + 7 * i) * q, *S_.row_at(1.62 - 0.1 * i), 0.01) for i in range(5)], [0.018] * 5, HEAD, sides=5); plaque(p, w.slate, w.rim, [(0, -0.09), (0.2, -0.03), (0.34, 0.22), (0.14, 0.14), (0, 0.12)], (0.42 * q, hy - 0.06, 1.8), (0.72 * q, 0.6, 0), UP, HEAD, thick=0.03, rim_w=0.018)
            for i in range(4): ball(p, w.rim, S_.at((26 + 9 * i) * q, *S_.row_at(1.66 - 0.1 * i), 0.004), (0.018, 0.018, 0.018), HEAD, rings=4, sides=6)
        for y, L in ((-0.24, 0.16), (-0.06, 0.2), (0.14, 0.18)): great_horn(p, w.spine, (0, hy + y, 2.08 - abs(y + 0.05) * 0.25), (0, 0.5, 1), L, 0.045, HEAD, sides=6, n=3)
    k.gem('head', w.eye_g, c + V(0, 0.01, 0), (0.115, 0.06, 0.115), HEAD, rings=7, sides=14)
    with k.on('head', 'glow') as p: [great_horn(p, w.smoke_g, (x, hy + y, 2.05), (x * 0.8, 0.1, 1), L, 0.06, HEAD, curl=(cc, 0.1, 0), sides=6, n=7) for x, y, L, cc in ((0.0, -0.3, 0.42, 0.5), (0.1, -0.16, 0.36, -0.5), (-0.1, -0.12, 0.34, 0.5))]
    k.lames(3, 0.2, w.slate, w.rim, sleeve=w.under); k.cap(w.slate, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.slate, w.rim, [(-0.16, -0.08), (0.14, -0.1), (0.18, 0.12), (0.04, 0.34), (-0.14, 0.24)], Q + V(-0.05, 0.06, 0.12), (0.95, -0.3, 0), (0.0, 0, 1), SHO, thick=0.06, rim_w=0.026)
        for x, y, z, a, L in ((0.1, 0.02, 0.1, 42, 0.36), (0.14, 0.0, 0.02, 10, 0.4), (0.13, -0.04, -0.06, -20, 0.34)): blade(p, w.slate, w.rim, Q + V(x, y, z), a, L, 0.12, SHO, thick=0.05, rim_w=0.022, hook=0.4)
    with k.on('shoulders', 'matte', True, True) as p:
        for x, y, z, d, L in ((0.0, -0.04, 0.2, (0.05, -0.2, 1), 0.4), (0.18, -0.03, 0.18, (0.6, -0.15, 0.9), 0.4), (0.3, -0.04, 0.05, (1, -0.15, 0.3), 0.38), (0.28, -0.08, -0.08, (1, -0.2, -0.2), 0.32), (0.1, -0.24, 0.05, (0.4, -1, 0.5), 0.26)): great_horn(p, w.thorn, Q + V(x, y, z), d, L, 0.072, SHO, curl=(-0.1, 0, 0.3), sides=7, n=5, bands=((0.1, w.spine, 1.15, 0.1),))
    F, G, B = trunk(k, w, m='matte', back=w.slate, collar=w.slate, belt=w.brown, h=0.1, skirt=[w.slate, w.brown, w.slate], L=0.24)
    with k.on('chest') as p:  # the spine, knuckle by knuckle, with a rib out from each
        for i in range(8):
            z = 1.18 - i * 0.055; c = G.at(0, *G.row_at(z), 0.02); ball(p, w.spine, c, (0.042, 0.032, 0.026), SPINE, rings=5, sides=8)
            if i % 2 == 0 and i < 7: [great_horn(p, w.spine, G.at(5 * q, *G.row_at(z), 0.02), (1 * q, -0.1, 0.35), 0.15, 0.02, SPINE, curl=(0, 0.6, -0.4), sides=5, n=4) for q in (-1, 1)]
    badge(k, w, B, w.slate, w.eye_g, m='matte'); C, N = limbs(k, w, m='matte', brac=w.slate, thigh=w.slate, knee=w.slate, greave=w.boot, toe=w.boot, r=0.148, flare=1.4, bflare=1.45, kk=1.15)
    k.gem('feet', w.eye_g, N.at(0, *N.row_at(0.29), 0.02), (0.022, 0.016, 0.055), ll(), True); k.gem('hands', w.eye_g, (0.6, 0, 1.107 + 0.155), (0.05, 0.04, 0.02), la(), True)
    with k.on('hands', 'matte', True) as p: [great_horn(p, w.thorn, V(0.56, y, 1.107 + 0.15), (0.6, 0, 1), 0.13, 0.03, la(), sides=5, n=3) for y in (-0.08, 0.08)]
    k.cape(w.cape)


# ═════════ Ahn'Kahar Blood Hunter's: the shell of some great beetle, chalk and rust, a yellow mask leering under horn and spike ═════════
_ah, _ac = 0xa04a24, 0xd8c8b8
@tier('archer10', glow=0xffd040, shell=framed(edged(worn(_ah, 1, 0.5, 1.25)), 0xc8a888, 0.06), chalk=framed(edged(worn(_ac, 2, 0.6, 1.12)), 0x8a6a58, 0.05), rim=rolled(0xc0a088), horn=fade(ringed(0x4a3a3a, 0x261c1e, 9), 0x8a7470, 0.8), mask=worn(0xc8b83c, 3, 0.5, 1.3), grey=worn(0xa8a8b0, 4, 0.55, 1.3), fur=pelt(0x7a6a2c, 5), under=hide(0x4a4a1e, 6), glove=hide(0x5a3a28, 7), dark=DK, breast=framed(carapace(0xb8562c, 0x5a2414, rows=4), 0xd0b098, 0.06), belly=framed(carapace(0xcab8a4, 0x7a4a34, rows=3), 0x8a6a58, 0.05), eye_g=bright(0xffc820), gold=framed(worn(0xc88a34, 8, 0.6, 1.2), 0xf0c878, 0.1), tooth=bone(0xe8e0c8, 9), purple=framed(worn(0x5a3c48, 10, 0.55, 1.3), 0xc0a088, 0.07), amber_g=bright(0xffb030), cape=cape_cloth(woven(0x6a2e1a, 11, folds=3), 0xd0b098, mark_diamonds))
def ahnkahar(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.shell, top=2.12, keel=0.03, low=1.8); k.sides(p, w.shell, a=74, rim=w.rim); sheet(p, w.chalk, HEAD, k.HD(0.45, 0.505, [(2.0, 0.82, 0.02), (1.9, 1.0, 0.04), (1.8, 1.05, 0.07)], -94, 94, keel=0.08), ns=14, rim=w.rim, top_rim=True, rim_w=0.022)
        great_horn(p, w.grey, (0, hy - 0.44, 1.94), (0, 0.05, 1), 0.62, 0.115, HEAD, sides=6, n=6, squash=(0.6, 1), power=0.75, bands=((0.08, w.rim, 1.15, 0.06),))
        for q in (-1, 1): great_horn(p, w.horn, (0.34 * q, hy - 0.14, 1.96), (0.9 * q, 0, 0.7), 0.7, 0.11, HEAD, curl=(-1.2 * q, 0, 0.8), sides=8, n=9, power=0.6); great_horn(p, w.horn, (0.42 * q, hy - 0.2, 1.62), (1 * q, -0.2, 0), 0.26, 0.055, HEAD, curl=(-0.3 * q, -0.5, -0.4), sides=6, n=5)
    with k.on('head') as p:  # the mask: cheeks, a nose, a grin full of teeth
        M = k.HD(0.43, 0.49, [(1.74, 0.98, 0.03), (1.6, 1.03, 0.05), (1.44, 1.0, 0.06), (1.28, 0.82, 0.06), (1.2, 0.68, 0.05)], -72, 72, keel=0.04); sheet(p, w.mask, HEAD, M, ns=14, thick=0.03)
        great_horn(p, w.mask, (0, hy - 0.5, 1.66), (0, -0.8, -0.6), 0.22, 0.07, HEAD, sides=7, n=5, power=0.6); spine_tube(p, w.dark, [M.at(a, *M.row_at(1.37 + abs(a) * 0.003), 0.006) for a in (-34, -17, 0, 17, 34)], [0.01, 0.038, 0.046, 0.038, 0.01], HEAD, sides=6)
        for i, a in enumerate((-26, -17, -8, 1, 10, 19, 27)): great_horn(p, w.tooth, M.at(a, *M.row_at(1.415 + abs(a) * 0.002), 0.03), (0, -0.1, -1), 0.075, 0.018, HEAD, sides=5, n=3)
        for q in (-1, 1): ball(p, w.dark, M.at(23 * q, *M.row_at(1.68), 0.002), (0.105, 0.04, 0.05), HEAD, rings=5, sides=9)
        for q in (-1, 1): spine_tube(p, w.mask, [M.at(6 * q, *M.row_at(1.69), 0.03), M.at(22 * q, *M.row_at(1.735), 0.045), M.at(46 * q, *M.row_at(1.74), 0.01)], [0.035, 0.05, 0.02], HEAD, sides=6)
    eyes(k, w.eye_g, z=1.655, x=(0.09, 0.18, 0.28), r=0.042, up=0.05, y=0.545)
    k.lames(3, 0.2, w.shell, w.rim, sleeve=w.under, m='metal'); k.cap(w.shell, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for r, z, n_ in ((0.27, 0.09, w.chalk), (0.2, 0.17, w.shell)): sheet(p, n_, SHO, Sheet(Q + AX * z, AX, FRONT, r * 1.05, r, [(0.12, 0.42), (0.08, 0.76), (0.0, 1.05)], 0, 360), ns=10, rim=w.rim, rim_w=0.026, cap=0.13)
        for x, y, d, L, r in ((0.02, 0.08, (0.15, 0, 1), 0.72, 0.1), (0.2, 0.06, (0.8, 0, 0.8), 0.56, 0.085), (0.26, -0.06, (1, -0.2, 0.15), 0.44, 0.07)): great_horn(p, w.horn, Q + V(x, y, 0.08), d, L, r, SHO, curl=(-0.6, 0, 0.7), sides=8, n=8, squash=(1, 0.75), bands=((0.07, w.chalk, 1.2, 0.09),))
    F, G, B = trunk(k, w, waist=None, collar=w.chalk, belt=w.purple, h=0.11, skirt=[w.chalk, w.shell, w.purple], L=0.25)
    with k.on('chest', 'metal') as p:
        sheet(p, w.belly, SPINE, k.BD(0.32, 0.345, [(0.95, 1.0), (0.85, 0.99), (0.74, 1.0)], -40, 40), ns=8, rim=w.rim, top_rim=True, rim_w=0.016)
        for q in (-1, 1): plaque(p, w.chalk, w.rim, [(0.0, -0.05), (0.14 * q, -0.02), (0.19 * q, 0.07), (0.05 * q, 0.05)][::q], G.at(5 * q, *G.row_at(1.06), 0.03), (1, 0.2 * q, 0), UP, CHEST, thick=0.03, rim_w=0.013)
    badge(k, w, B, w.gold, w.amber_g, pts=CREST, r=(0.12, 0.09)); limbs(k, w, brac=w.shell, thigh=w.chalk, knee=w.gold, greave=w.shell, toe=w.shell, kk=1.45, r=0.15, flare=1.45, bflare=1.5)
    with k.on('hands', 'matte', True) as p: tuft_ring(p, w.fur, (0.53, 0, 1.107), (-1, 0, 0), UP, 0.14, 0.14, 0.12, 12, la(), flare=0.4)
    k.cape(w.cape)


# ═════════ Lasherweave: bark, root and bruise-dark leaf, a pitcher-plant's hood with a crystal beak and two curled stalks, green teeth at the shoulders ═════════
_la, _lv = 0x7a6238, 0x4a3a58
@tier('druid10', glow=0x80ffb0, bark=framed(rock(_la, None, 1), 0xa89058, 0.05), rim=rolled(0xa08850), stalk=banded(worn(0x9a8250, 2, 0.55, 1.2), 0x5a4828, 7), leaf=leaves(0x5a4a28, 0xa09050, 2, 4), violet=framed(leaves(_lv, 0x7a6a90, 3, 5), 0xa08850, 0.06), tooth_g=fade(bright(0x20d070), 0xc0ffa0, 0.6), beak_g=lambda u, v: hexc(0xffa0c0)[None, None] * (1 - v) + hexc(0x80ffe8)[None, None] * v, robe=leaves(0x3e3448, 0x64587a, 6, 7), hem=framed(scrolls(hide(0x6a5430, 3), 0xb8a060, reps=5), 0xa08850, 0.12), front=framed(leaves(0x6a4a2c, 0xa88850, 2, 6), 0xa08850, 0.08), under=woven(0x34283c, 4), glove=hide(0x5a4a2c, 5), dark=DK, gem_g=bright(0x60ffe8), breast=framed(flow(hide(0x5a4838, 6), 0x9a8450, n=3, seed=43, w=0.12, halo=0.0), 0xa08850, 0.05), red=framed(hide(0x7a3428, 7), 0xa08850, 0.12), frill=framed(worn(0x54b0a0, 8, 0.55, 1.35), 0xa08850, 0.1), cape=cape_cloth(leaves(0x3a3044, 0x6a5a7c, 4, 6), 0xa08850, mark_leaf))
def lasherweave(k, w):
    hx, hy = k.hc
    with k.on('head', 'matte') as p:
        S_ = k.HD(0.445, 0.495, [(2.18, 0.26, 0.06), (2.08, 0.6, 0.08), (1.94, 0.92, 0.08), (1.8, 1.05, 0.07)], 0, 360, keel=0.08, kw=44); sheet(p, w.bark, HEAD, S_, ns=18, rim=w.rim, rim_w=0.03, cap=2.24); k.sides(p, w.bark, a=62, rim=w.rim)
        for q in (-1, 1):  # the stalks, up and over, each ending in a bud
            pts = [V(x * q, hy + y, z) for x, y, z in ((0.2, 0.0, 2.05), (0.28, 0.0, 2.22), (0.34, -0.02, 2.42), (0.3, -0.05, 2.58), (0.18, -0.08, 2.6))]; spine_tube(p, w.stalk, pts, [0.07, 0.06, 0.05, 0.055, 0.06], HEAD, sides=8); ball(p, w.stalk, pts[-1] + V(-0.02 * q, -0.01, -0.03), (0.095, 0.09, 0.08), HEAD, rings=6, sides=10)
            for z, d in ((2.28, 1), (2.44, 1)): great_horn(p, w.stalk, (0.34 * q, hy, z), (1 * q, 0, 0.5), 0.14, 0.03, HEAD, sides=5, n=3)
            for a, z, L in ((62, 1.72, 0.34), (74, 1.5, 0.34), (70, 1.34, 0.28)): t = math.radians(a); blade_geo(p, w.leaf, V(0.43 * math.sin(t) * q, hy - 0.47 * math.cos(t), z), V(0.75 * q, -0.2, 0.35), V(0, 0.2, 1), L, 0.15, t=0.03, bones=HEAD)
        for a in (-50, -30, -10, 10, 30, 50): t = math.radians(a); plaque(p, w.frill, w.rim, [(-0.05, 0.05), (0.05, 0.05), (0.035, -0.1), (0, -0.16), (-0.035, -0.1)], V(0.47 * math.sin(t), hy - 0.55 * math.cos(t), 1.79), (math.cos(t), math.sin(t), 0), UP, HEAD, thick=0.025, rim_w=0.012)
    with k.on('head', 'glow') as p: great_horn(p, w.beak_g, (0, hy - 0.5, 1.98), (0, -0.4, 1), 0.44, 0.12, HEAD, curl=(0, 0.6, 0), sides=5, n=6, squash=(0.6, 1)); great_horn(p, w.beak_g, (0, hy - 0.54, 1.96), (0, -0.5, -0.8), 0.22, 0.08, HEAD, sides=5, n=4, squash=(0.6, 1))
    k.lames(2, 0.2, w.violet, w.rim, sleeve=w.under)
    k.cap(w.bark, w.rim, 0.32)
    with k.on('shoulders', 'matte', True, True) as p:
        for r, u, n in ((0.1, 0.2, 7), (0.2, 0.12, 9)):
            for i in range(n): t = math.radians(-125 + 250 * i / (n - 1)); blade_geo(p, w.leaf, Q + V(r * math.cos(t) - 0.02, r * 1.1 * math.sin(t), u), V(math.cos(t), math.sin(t), -0.1 if u > 0.15 else -0.45), V(-math.sin(t), math.cos(t), 0), 0.3, 0.17, t=0.03, bones=SHO)
        for x, d, L, c in ((0.0, (0.1, 0, 1), 0.42, 0.5), (0.18, (0.8, 0, 0.9), 0.44, -0.8), (0.24, (1, 0, 0.3), 0.36, -0.3)): great_horn(p, w.stalk, Q + V(x, 0.1, 0.1), d, L, 0.06, SHO, curl=(c, 0, 0.4), sides=7, n=7)
    with k.on('shoulders', 'glow', True, True) as p:
        for a in (-90, -62, -36, -10, 16, 42): t = math.radians(a); great_horn(p, w.tooth_g, Q + V(0.3 * math.cos(t), 0.32 * math.sin(t), -0.02), (math.cos(t) * 0.45, math.sin(t) * 0.45, -1), 0.17, 0.04, SHO, sides=6, n=4)
    F, G, B = trunk(k, w, m='matte', back=w.violet, collar=w.bark, belt=w.red, h=0.11, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.bark)
    with k.on('chest') as p:
        for q in (-1, 1): [blade_geo(p, w.leaf, G.at(6 * q, *G.row_at(z), 0.02), V(1 * q, -0.1, 0.7), V(-0.7 * q, 0, 1), 0.2, 0.075, t=0.025, bones=CHEST) for z in (1.06, 0.97, 0.88)]
        for x, a in ((-0.05, -0.3), (0.05, 0.3), (0, 0)): blade_geo(p, w.leaf, V(x, -0.41, 0.62), V(a, -0.14, -1), V(1, 0, 0), 0.36 if x == 0 else 0.3, 0.1, t=0.03, bones=HIPS)
    badge(k, w, B, w.frill, w.gem_g, pts=((0, -1.2), (1, 0), (0, 1.2), (-1, 0)), r=(0.1, 0.09)); gown(k, w, w.robe, w.hem, front=w.front, fw=22, side=w.violet, sa=44, sw=12, brac=w.bark, back=w.bark, hem_h=0.16, shoe=w.bark); k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.155), (0.034, 0.045, 0.02), la(), True); k.cape(w.cape)


# ═════════ Bloodmage's: plum brocade and dull gold, a horned and fanged half-helm with a flame of amber on it, amber lozenges down to the knee ═════════
_bp, _bg = 0x4e3458, 0xa89450
@tier('mage10', glow=0xffb020, plum=framed(scrolls(worn(_bp, 1, 0.55, 1.3), 0x8a6a98, reps=1), _bg, 0.07), rim=rolled(0xb09a58), gold=framed(edged(worn(_bg, 2, 0.55, 1.2)), 0xd8c888, 0.06), horn=fade(ringed(0x9a8648, 0x4a3a34, 10), 0x5a3a68, 0.8), fang=bone(0xe0d4a8, 3), robe=woven(0x3a2444, 4, folds=5), hem=framed(scrolls(woven(0x4a3854, 5), _bg, reps=6), _bg, 0.12), front=framed(scales(0x54385e, 0x8a6a98, 4, 9), _bg, 0.1), belt=framed(worn(0x5a3f64, 6, 0.55, 1.3), _bg, 0.13), under=woven(0x2c1c34, 7), glove=hide(0x3c2c40, 8), dark=DK, amber_g=lambda u, v: hexc(0xffa818)[None, None] * (0.7 + 0.6 * v), flame_g=lambda u, v: hexc(0xff9410)[None, None] * (1.15 - 0.55 * v), breast=framed(scrolls(worn(0x583a62, 9, 0.55, 1.25), 0x9a7aa8, reps=1), _bg, 0.06), side=framed(woven(0x4a2e54, 10, folds=2), _bg, 0.08), cape=cape_cloth(woven(0x35203e, 11, folds=3), _bg, mark_flame))
def bloodmage(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plum, top=2.12, keel=0.02, low=1.8); k.sides(p, w.plum, a=66, rim=w.rim); sheet(p, w.gold, HEAD, k.HD(0.45, 0.51, [(2.0, 0.84, 0.03), (1.88, 1.02, 0.06), (1.76, 1.05, 0.1)], -92, 92, keel=0.1, kw=44), ns=14, rim=w.rim, top_rim=True, rim_w=0.024)
        for q in (-1, 1):
            great_horn(p, w.horn, (0.3 * q, hy - 0.2, 2.0), (1 * q, 0, 0.25), 0.72, 0.1, HEAD, curl=(-1.0 * q, 0, 1.5), sides=8, n=10, power=0.6, bands=((0.06, w.gold, 1.25, 0.08),)); sheet(p, w.plum, HEAD, k.HD(0.45, 0.505, [(1.68, 1.04, 0.02), (1.5, 1.06, 0.03), (1.3, 0.96, 0.02)], *sorted((q * 42, q * 90))), ns=5, rim=w.rim, top_rim=True, rim_w=0.022)
        J = k.HD(0.43, 0.49, [(1.38, 1.0, 0.07), (1.28, 0.94, 0.08), (1.18, 0.8, 0.05)], -58, 58, keel=0.05); sheet(p, w.gold, HEAD, J, ns=10, rim=w.rim, top_rim=True, rim_w=0.02)
        for a, L in ((-34, 0.2), (-20, 0.13), (-7, 0.1), (7, 0.1), (20, 0.13), (34, 0.2)): great_horn(p, w.fang, J.at(a, *J.row_at(1.35), 0.02), (0, -0.05, 1), L, 0.028, HEAD, sides=6, n=4)
    with k.on('head', 'glow') as p: plaque(p, w.amber_g, w.amber_g, [(0, -0.12), (0.075, 0.0), (0.06, 0.12), (0, 0.34), (-0.06, 0.12), (-0.075, 0.0)], (0, hy - 0.52, 2.0), (1, 0, 0), (0, 0.22, 1), HEAD, thick=0.09, rim_w=0.03, rim_h=0.0)
    k.mantle(w.plum, w.rim, a=32); k.lames(3, 0.2, w.plum, w.rim, sleeve=w.robe, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for r, z, n_ in ((0.34, 0.0, w.plum), (0.27, 0.1, w.gold), (0.19, 0.18, w.plum)): sheet(p, n_, SHO, Sheet(Q + AX * z, AX, FRONT, r * 1.05, r, [(0.12, 0.42), (0.08, 0.76), (0.0, 1.05), (-0.04, 1.1)], 0, 360), ns=12, rim=w.rim, rim_w=0.028, cap=0.13)
        for y, a in ((-0.12, -0.5), (0.02, -0.1), (0.14, 0.2)): great_horn(p, w.horn, Q + V(0.28, y, -0.02), (1, y, 0.25), 0.44, 0.065, SHO, curl=(-0.4, 0, -1.4), sides=7, n=7)
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.flame_g, Q + V(x, y, 0.2), (0.25, 0, 1), L, 0.07, SHO, curl=(c, 0, 0.1), sides=6, n=6) for x, y, L, c in ((0.08, 0.04, 0.42, 0.4), (0.18, 0.02, 0.4, -0.4), (0.27, 0.05, 0.3, 0.3), (0.12, -0.06, 0.28, 0.2))]
    F, G, B = trunk(k, w, collar=w.gold, belt=w.belt, h=0.12, back=w.plum, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)), pouch=w.plum)
    gown(k, w, w.robe, w.hem, front=w.front, fw=24, side=w.side, sa=46, sw=11, brac=w.plum, back=w.gold, m='metal', shoe=w.gold)
    for at, s, b in ((G.at(0, *G.row_at(1.04), 0.03), 0.105, CHEST), (B.at(0, *B.row_at(0.68), 0.03), 0.13, HIPS), (V(0, -0.445, 0.45), 0.085, HIPS), (V(0, -0.47, 0.25), 0.075, HIPS)):
        with k.on('chest', 'metal') as p: diamond(p, w.gold, w.rim, at, (0, -1, 0), UP, s * 0.82, s * 1.15, b, thick=0.03)
        with k.on('chest', 'glow') as p: diamond(p, w.amber_g, w.amber_g, at + V(0, -0.022, 0), (0, -1, 0), UP, s * 0.5, s * 0.78, b, thick=0.03, rim_w=0.012)
    k.cape(w.cape)


# ═════════ Crimson Acolyte's: dove-grey silk edged in pale green, a wimple winged at the temples with a flame over it, emeralds in every seam ═════════
_ca, _cg = 0x74688a, 0xb8d0a0
@tier('priest10', glow=0xa07848, silk=framed(woven(_ca, 1, folds=2), _cg, 0.06), hood=woven(0x5e7078, 2, folds=3), rim=rolled(0xbcd4a4), pale=framed(edged(worn(0xb0c0a8, 3, 0.65, 1.15)), 0xe4f4d0, 0.07), robe=woven(0x6a5e80, 4, folds=5), hem=framed(spots(woven(0x54506a, 5), 0x40d840, n=5, r=0.18), _cg, 0.13), front=framed(woven(0x7a8290, 6, folds=2), _cg, 0.09), under=woven(0x4a4258, 7), glove=hide(0x4e4658, 8), dark=DK, green_g=lambda u, v: hexc(0x38e030)[None, None] * (0.75 + 0.5 * v), flame_g=lambda u, v: hexc(0xffa028)[None, None] * (1.15 - 0.6 * v), breast=framed(edge_line(woven(0x7c7092, 9, folds=1), _cg, ((0.5, 0.03),)), _cg, 0.05), grey=framed(worn(0x7a8890, 10, 0.55, 1.25), _cg, 0.07), cape=cape_cloth(woven(0x5c5272, 11, folds=3), _cg, mark_leaf))
def crimson(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.09, tip=(0, 0.1), deep=0.03, a=1.05, r=0.026); k.mantle(w.silk, w.rim, a=20)
    with k.on('head', 'metal') as p:  # wings of stiff cloth, out and down from the brow
        for q in (-1, 1): plaque(p, w.grey, w.rim, [(0.0, 0.1), (0.2, 0.16), (0.36, 0.06), (0.46, -0.16), (0.42, -0.4), (0.32, -0.2), (0.16, -0.08), (0.0, -0.06)], (0.2 * q, hy - 0.42, 2.0), (0.93 * q, 0.35, 0), (0, 0.15, 1), HEAD, thick=0.045, rim_w=0.022)
        plaque(p, w.grey, w.rim, [(0, -0.16), (0.1, -0.02), (0.22, 0.04), (0.12, 0.13), (0, 0.24), (-0.12, 0.13), (-0.22, 0.04), (-0.1, -0.02)], (0, hy - 0.54, 1.97), (1, 0, 0), (0, 0.4, 1), HEAD, thick=0.04, rim_w=0.018, warp=lambda x, y: 1.4 * x * x)
    with k.on('head', 'glow') as p: [great_horn(p, w.flame_g, (x, hy - 0.05 + y, 2.2), (x, 0, 1), L, 0.075, HEAD, curl=(c, 0, 0.1), sides=6, n=7) for x, y, L, c in ((0.0, 0.0, 0.42, 0.5), (0.1, 0.03, 0.34, -0.6), (-0.1, 0.03, 0.34, 0.6), (0.02, 0.1, 0.3, -0.3))]
    k.gem('head', w.green_g, (0, hy - 0.565, 1.99), (0.036, 0.022, 0.055), HEAD)
    k.lames(3, 0.19, w.silk, w.rim, sleeve=w.robe); k.cap(w.pale, w.rim, 0.29, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for a, L in ((86, 0.4), (54, 0.46), (22, 0.46)): blade(p, w.pale, w.rim, Q + V(-0.02, 0.08, 0.08), a, L, 0.13, SHO, thick=0.045, rim_w=0.024, hook=0.6)
        diamond(p, w.pale, w.rim, Q + V(0.06, -0.31, 0.0), (0.2, -1, 0.15), (0, 0.15, 1), 0.09, 0.15, SHO)
    with k.on('shoulders', 'glow', True, True) as p: diamond(p, w.green_g, w.green_g, Q + V(0.064, -0.335, 0.004), (0.2, -1, 0.15), (0, 0.15, 1), 0.05, 0.095, SHO, thick=0.03, rim_w=0.01); [great_horn(p, w.flame_g, Q + V(x, -0.02, 0.18), (0.3, 0, 1), L, 0.055, SHO, curl=(c, 0, 0.1), sides=6, n=6) for x, L, c in ((0.08, 0.3, 0.4), (0.18, 0.34, -0.4), (0.27, 0.24, 0.3))]
    F, G, B = trunk(k, w, m='matte', back=w.silk, collar=w.pale, belt=w.grey, h=0.09, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.silk)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.pale, w.rim, [(0.0, -0.06), (0.1 * q, 0.02), (0.14 * q, 0.15), (0.07 * q, 0.08), (0.0, 0.02)][::q], G.at(3 * q, *G.row_at(1.0), 0.025), (1, 0.15 * q, 0), UP, CHEST, thick=0.02, rim_w=0.01); plaque(p, w.pale, w.rim, [(0.0, 0.0), (0.05 * q, 0.03), (0.09 * q, -0.1), (0.0, -0.28), (0.02 * q, -0.1)][::q], (0.03 * q, -0.4, 0.62), (1, 0.1 * q, 0), (0, 0.12, 1), HIPS, thick=0.02, rim_w=0.01)
    gown(k, w, w.robe, w.hem, front=w.front, fw=17, side=w.silk, sa=38, sw=12, sleeve=w.silk, lining=w.dark, back=w.grey, m='matte', shoe=w.grey, wide=0.21); k.cuff(w.pale, w.rim, m='metal'); badge(k, w, B, w.pale, pts=((0, -1.3), (1, 0), (0, 1.3), (-1, 0)), r=(0.1, 0.09))
    for at, s, b in ((G.at(0, *G.row_at(0.98), 0.04), 0.05, SPINE), (B.at(0, *B.row_at(0.68), 0.06), 0.055, HIPS), (V(0, -0.49, 0.22), 0.075, HIPS), (V(-0.12, -0.42, 0.55), 0.034, HIPS), (V(0.12, -0.42, 0.55), 0.034, HIPS)):
        with k.on('chest', 'glow') as p: diamond(p, w.green_g, w.green_g, at, (0, -1, 0), UP, s * 0.75, s * 1.25, b, thick=0.03, rim_w=0.01)
    k.cape(w.cape)


# ═════════ Dark Coven's: a tall indigo hood over a pale blue skull, long blades of violet steel fanned at the shoulders, runes alight down the skirt ═════════
_dc, _dl = 0x3a2c78, 0x60a0c8
def runes(base, c, reps=5, rows=2):
    """Letters of light in rows: a stem and two arms, never two the same way about."""
    t = hexc(c)
    def fn(u, v):
        x, y = (u * reps) % 1, (v * rows * 1.12) % 1; k = (np.floor(u * reps) * 3 + np.floor(v * rows * 1.12) * 5) % 4; s = np.where(k % 2 == 0, 1.0, -1.0); X = (x - 0.5) * s
        m = ((np.abs(X + 0.12) < 0.05) & (np.abs(y - 0.5) < 0.36)) | ((np.abs(y - (0.72 - np.abs(X) * 0.6)) < 0.06) & (np.abs(X) < 0.26)) | ((np.abs(y - (0.34 + X * 0.7)) < 0.055) & (X > -0.15) & (X < 0.24) & (k > 0.5))
        return np.where(m, t[None, None] * 1.15, np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32))
    return fn
@tier('warlock10', glow=0x50b0ff, hood=woven(_dc, 1, folds=3), rim=rolled(0x7a5a60), indigo=framed(edged(worn(0x44348c, 2, 0.55, 1.35)), _dl, 0.06), blade_=framed(edged(worn(0x5a50b8, 3, 0.55, 1.35)), 0x88c8e0, 0.09), skull=bone(0x90d0d8, 4), brown=framed(hide(0x5e3e42, 5), 0x9a7478, 0.07), robe=runes(woven(0x3a2430, 6, folds=5), 0x30a8ff, reps=9, rows=2), hem=framed(woven(0x54343a, 7), 0x8a6268, 0.14), front=framed(runes(woven(0x34222e, 8), 0x40b8ff, reps=2, rows=3), 0x8a6268, 0.08), under=woven(0x241a40, 9), glove=hide(0x3c2e7c, 10), dark=DK, eye_g=bright(0x60e0ff), rune_g=bright(0x50c0ff), breast=framed(edge_line(woven(0x40328a, 11, folds=1), _dl, ((0.3, 0.04), (0.62, 0.04))), _dl, 0.05), bone=bone(0xb8dce0, 12), side=framed(woven(0x3c2e80, 13, folds=2), _dl, 0.08), cape=cape_cloth(woven(0x2c2260, 14, folds=3), 0x70b8d8, mark_skull))
def dark_coven(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.14, tip=(0, 0.1), deep=0.05, a=0.95, r=0.034); k.mantle(w.hood, w.rim, a=17); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86)))
    with k.on('head') as p: spine_tube(p, w.hood, [V(0, hy + 0.0, 2.0), V(0, hy + 0.03, 2.16), V(0, hy + 0.08, 2.36), V(0, hy + 0.18, 2.6), V(0, hy + 0.3, 2.78)], [0.33, 0.23, 0.14, 0.065, 0.0], HEAD, sides=10)
    with k.on('head') as p:  # the skull, cheekbones and long teeth, its sockets left black
        skull3(p, w.skull, w.dark, (0, hy - 0.4, 1.64), 2.75, HEAD, n=(0, -1, 0), eyes=w.dark)
    eyes(k, w.eye_g, z=1.665, x=(0.07, 0.115, 0.165), r=0.03, up=0.03, y=0.55)
    k.lames(3, 0.19, w.brown, w.rim, sleeve=w.under, m='metal'); k.cap(w.indigo, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for a, L, y in ((82, 0.5, 0.0), (62, 0.62, 0.05), (43, 0.68, 0.09), (24, 0.64, 0.12), (6, 0.54, 0.14)): blade(p, w.blade_, w.rim, Q + V(0.0, y, 0.06), a, L, 0.09, SHO, thick=0.035, rim_w=0.018, hook=0.5)
        ring(p, w.brown, Q + V(0.06, -0.3, 0.03), 0.09, 0.03, SHO, X=(1, 0.2, 0), Y=(0, 0.3, 1))
    k.gem('shoulders', w.rune_g, Q + V(0.06, -0.295, 0.03), (0.07, 0.04, 0.07), SHO, True, True, rings=5, sides=10)
    F, G, B = trunk(k, w, m='matte', back=w.indigo, collar=w.brown, belt=w.brown, h=0.13, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)), pouch=w.hood)
    with k.on('chest') as p:
        for z in (1.02, 0.94, 0.86):
            for q in (-1, 1): great_horn(p, w.bone, G.at(4 * q, *G.row_at(z), 0.02), (1 * q, -0.1, 0.25), 0.18, 0.024, SPINE, curl=(0, 0.8, -0.4), sides=5, n=4)
        for i in range(7): z = 0.58 - i * 0.062; ball(p, w.bone, (0, -0.425 - (0.6 - z) * 0.13, z), (0.034, 0.02, 0.02), HIPS, rings=4, sides=7)
    badge(k, w, B, w.indigo, pts=((0, -1), (1.1, 0), (0, 1), (-1.1, 0)), r=(0.1, 0.075)); gown(k, w, w.robe, w.hem, front=w.front, fw=24, side=w.side, sa=48, sw=9, brac=w.brown, back=w.indigo, m='metal', hem_h=0.13, shoe=w.brown); k.cape(w.cape)


# ═════════ Frost Witch's: hides and bone, a white beast's face in a furred hood between great ram's horns, orbs of sour light lashed to the shoulders ═════════
_fh, _fb = 0x6a4e34, 0xd8d4c4
@tier('shaman10', glow=0xd0ff40, hide_=framed(hide(_fh, 1, 0.55, 1.25), 0xa08458, 0.05), rim=rolled(0xa08050), white=worn(0xe0dace, 2, 0.6, 1.1), fur=pelt(0xb8b0a4, 3), horn=ringed(0x7a7074, 0x3a3438, 13), bone=bone(_fb, 4), wrap=banded(hide(0xb0a090, 5), 0x6a4a2c, 7), robe=chevrons(hide(0x6a5a2c, 6), (0x4a3e1c,), n=5, w=0.05, slope=0.8, reps=4), hem=framed(studs(hide(0x5a4028, 7), 0xd0f040, n=8, y=0.5, r=0.2), 0xa08458, 0.12), front=framed(hide(0x4a3022, 8), 0x8a6a44, 0.1), under=hide(0x3a2a1c, 9), glove=hide(0x54402c, 10), dark=DK, orb_g=lambda u, v: hexc(0xc8f020)[None, None] * (0.75 + 0.55 * v), smoke_g=lambda u, v: hexc(0x30b040)[None, None] * (1.0 - 0.6 * v), eye_g=bright(0xffe030), breast=framed(chevrons(hide(0x74583c, 11), (0x4a3424,), n=4, w=0.08, slope=-0.6), 0xa08458, 0.05), side=framed(pelt(0x8a7a64, 12), 0xa08458, 0.07), cape=cape_cloth(hide(0x4e3a28, 13), 0xc0b090, mark_key))
def frost_witch(k, w):
    hx, hy = k.hc
    k.hood(w.hide_, w.rim, top=2.08, tip=(0, 0.1), deep=0.03, a=1.15, r=0.03); k.mantle(w.hide_, w.rim, a=20)
    with k.on('head', 'matte') as p:
        for a in range(-52, 53, 8): t = math.radians(a); blade_geo(p, w.fur, V(0.46 * math.sin(t * 1.0), hy - 0.42 - 0.08 * math.cos(t), 1.93 + 0.13 * math.cos(t * 1.6) - 0.05), V(math.sin(t), -0.5, 0.5), V(math.cos(t), 0, 0), 0.2, 0.12, t=0.035, bones=HEAD)
        # the beast: a broad pale face, brows, a muzzle, tusks out of the lower lip
        M = k.HD(0.41, 0.5, [(1.86, 0.88, 0.0), (1.72, 1.0, 0.02), (1.52, 1.03, 0.05), (1.36, 0.94, 0.06), (1.22, 0.74, 0.03)], -64, 64, keel=0.03); sheet(p, w.white, HEAD, M, ns=14, thick=0.03)
        spine_tube(p, w.white, [V(0, hy - 0.5, 1.8), V(0, hy - 0.6, 1.62), V(0, hy - 0.65, 1.52)], [0.06, 0.09, 0.115], HEAD, sides=9); ball(p, w.dark, (0, hy - 0.755, 1.545), (0.06, 0.028, 0.035), HEAD, rings=5, sides=9)
        spine_tube(p, w.dark, [M.at(a, *M.row_at(1.38 + abs(a) * 0.001), 0.008) for a in (-28, -14, 0, 14, 28)], [0.01, 0.036, 0.042, 0.036, 0.01], HEAD, sides=6)
        for q in (-1, 1):
            spine_tube(p, w.white, [V(0.05 * q, hy - 0.57, 1.77), V(0.17 * q, hy - 0.53, 1.81), V(0.31 * q, hy - 0.39, 1.8)], [0.03, 0.05, 0.025], HEAD, sides=6); ball(p, w.dark, M.at(20 * q, *M.row_at(1.69), 0.004), (0.085, 0.04, 0.05), HEAD, rings=5, sides=9)
            great_horn(p, w.bone, M.at(17 * q, *M.row_at(1.36), 0.03), (0.15 * q, -0.3, 1), 0.2, 0.034, HEAD, sides=6, n=4)
            for a in (5, 11): great_horn(p, w.bone, M.at(a * q, *M.row_at(1.43), 0.04), (0, -0.1, -1), 0.07, 0.017, HEAD, sides=5, n=3)
            coil(p, w.horn, (0.52 * q, hy - 0.05, 1.68), 0.27, 0.115, HEAD, (0.25 * q, 1, 0), (0.1 * q, 0, 1), turns=1.35, out_=(0.22 if q < 0 else -0.22) * -1, start=math.pi * 0.62, n=17, sides=9)
    eyes(k, w.eye_g, z=1.675, x=(0.1, 0.165, 0.23), r=0.034, up=0.03, y=0.53)
    k.lames(3, 0.21, w.hide_, w.rim, sleeve=w.under); k.cap(w.hide_, w.rim, 0.33)
    with k.on('shoulders', 'matte', True, True) as p:
        tuft_ring(p, w.fur, Q - AX * 0.05, AX, FRONT, 0.33, 0.34, 0.17, 19, SHO, flare=0.4); tuft_ring(p, w.fur, Q + AX * 0.12, AX, FRONT, 0.2, 0.21, 0.14, 13, SHO, flare=0.9)
        for a, b, L, r in (((-0.08, 0.05, 0.05), (0.05, 0, 1), 0.66, 0.06), ((0.1, 0.1, 0.1), (0.35, 0, 1), 0.56, 0.055), ((0.16, 0.05, 0.1), (1, 0, 0.35), 0.52, 0.055), ((0.16, -0.02, 0.0), (1, -0.05, -0.05), 0.46, 0.05)):  # long bones, lashed crosswise
            d = V(*b).normalized(); s = Q + V(*a); spine_tube(p, w.bone, [s, s + d * L * 0.15, s + d * L * 0.8, s + d * L * 0.94, s + d * L], [r, r * 0.75, r * 0.75, r * 1.35, r * 0.7], SHO, sides=7); spine_tube(p, w.wrap, [s + d * L * 0.42, s + d * L * 0.6], [r * 1.05, r * 1.05], SHO, sides=7)
        ring(p, w.wrap, Q + V(0.1, -0.24, 0.14), 0.145, 0.04, SHO, X=(1, 0.15, 0), Y=(0, 0.35, 1), n=15)
    k.gem('shoulders', w.orb_g, Q + V(0.1, -0.22, 0.14), (0.125, 0.1, 0.125), SHO, True, True, rings=7, sides=13)
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.smoke_g, Q + V(x, 0.16, 0.2), (0.3, 0.1, 1), L, 0.06, SHO, curl=(c, 0, 0.1), sides=6, n=6) for x, L, c in ((0.1, 0.42, 0.4), (0.24, 0.46, -0.4))]
    F, G, B = trunk(k, w, m='matte', back=w.hide_, collar=w.hide_, belt=w.wrap, h=0.11, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.hide_)
    with k.on('chest') as p:
        tuft_ring(p, w.fur, (0, 0, 1.2), UP, FRONT, 0.31, 0.31, 0.15, 18, CHEST, flare=0.7)
        for z in (0.54, 0.44, 0.34):
            for q in (-1, 1): great_horn(p, w.bone, (0.0, -0.435 - (0.55 - z) * 0.13, z), (1 * q, -0.05, 0.2), 0.12, 0.022, HIPS, curl=(0, 0.3, -0.3), sides=5, n=4)
    for x in (-0.15, 0, 0.15): k.gem('chest', w.orb_g, (x, -0.385 + abs(x) * 0.25 - 0.02, 0.69), (0.045 if x == 0 else 0.034, 0.024, 0.04 if x == 0 else 0.032), HIPS)
    C = gown(k, w, w.robe, w.hem, front=w.front, fw=22, side=w.side, sa=42, sw=12, brac=w.hide_, back=w.hide_, hem_h=0.16, shoe=w.hide_); k.gem('hands', w.orb_g, (0.6, 0, 1.107 + 0.155), (0.04, 0.045, 0.022), la(), True)
    with k.on('hands', 'matte', True) as p: tuft_ring(p, w.fur, (0.53, 0, 1.107), (-1, 0, 0), UP, 0.14, 0.14, 0.1, 13, la(), flare=0.4)
    k.cape(w.cape)
