# The far continents' own trees, rocks and plants (Steve 2026-12-23: "make sure to add their own scenery"), strewn by
# FAR_SCENERY in src/engine/scenery.ts. Our own designs after each zone's look in WoW (the census's place pictures:
# mobs/landmarks-outland/reference-brief.md on the models branch). Hundreds stand in a zone, so each is a few hundred triangles.
#   lm_ft_*  trees and tall growths (seen through when they stand before you)   lm_frock_*  rocks   lm_fd_*  small things on the ground
#
#   python scripts/blender/lm_farland.py <out dir> [piece ...]; then node scripts/landmarks.mjs <out dir>
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from propkit import Kit, Paint
from mathutils import Vector
from lm_famous import OUT, build

P = lambda c, t=None, **k: Paint(c, top=t, **{'dark': 0.45, 'blotch': 0.35, 'refine': False, **k})
G = lambda c, g, s=1.0: Paint(c, glow=(g, s), refine=False)
cos, sin, tau = math.cos, math.sin, math.tau


def go(name, seed): return Kit(name, seed=seed)
def roots(k, r, n, paint, L=2.0): [k.tube([(cos(a) * r * 0.4, sin(a) * r * 0.4, r * 0.9), (cos(a) * r * L, sin(a) * r * L, -0.05)], [r * 0.4, 0.04], paint, n=4) for a in [i * tau / n + 0.3 for i in range(n)]]
def shard(k, x, y, d, L, w, paint, n=5): v = Vector(d).normalized() * L; k.tube([(x, y, -0.2), (x + v.x * 0.55, y + v.y * 0.55, v.z * 0.55), (x + v.x, y + v.y, v.z)], [w, w * 0.72, 0.02], paint, n=n, spin=(x * 7 + y * 3) % 1)


# ---- Hellfire: cracked red rock heaved up in leaning, layered crags; dead black thorns; fissures; the war's litter ----
HR = P('#8a3420', '#c86040', var='#74301e', freq=0.8); THORN = P('#3a2a26', '#5e4840')
def frock_hell_a(): k = go('lm_frock_hell_a', 2001); [k.cyl(r, r * 0.55, h, (x, y, 0), rot=(rx, ry, i * 40), n=7, paint=HR, rings=3, jitter=0.22) for i, (x, y, r, h, rx, ry) in enumerate(((0, 0, 1.3, 3.6, 4, 12), (1.2, 0.5, 0.9, 2.4, -6, 20), (-1.1, 0.3, 0.8, 1.7, 5, -14)))]; k.export(OUT)
def frock_hell_b(): k = go('lm_frock_hell_b', 2002); [shard(k, x, y, d, L, w, HR, 6) for x, y, d, L, w in ((0, 0, (0.3, 0, 1), 4.6, 0.9), (0.8, 0.3, (0.6, 0.1, 1), 3.1, 0.7), (-0.7, 0.2, (0, 0.2, 1), 2.6, 0.7), (-0.2, -0.7, (0.2, -0.3, 1), 1.6, 0.6))]; k.export(OUT)
def ft_hellthorn():
    k = go('lm_ft_hellthorn', 2003); k.tube([(0, 0, -0.2), (0.3, 0, 1.4), (-0.1, 0.1, 2.8), (0.5, 0, 4.2), (1.3, 0.1, 4.7)], [0.36, 0.26, 0.2, 0.12, 0.02], THORN, n=6)
    for z, a, L in ((1.6, 0.4, 1.6), (2.3, 2.6, 1.8), (2.9, 4.4, 1.5), (3.5, 1.5, 1.2), (3.9, 3.4, 1.0)): c, s = cos(a), sin(a); k.tube([(0.05, 0, z), (c * L * 0.6, s * L * 0.6, z + 0.5), (c * L, s * L, z + 0.3), (c * L * 0.95, s * L * 0.95, z + 0.9)], [0.13, 0.09, 0.05, 0.01], THORN, n=4)
    roots(k, 0.4, 5, THORN); k.export(OUT)
def fd_hellcrack(): k = go('lm_fd_hellcrack', 2004); F = G('#e08020', '#ff5010', 0.8); [k.tube([(x0, y0, 0.0), ((x0 + x1) / 2 + 0.15, (y0 + y1) / 2 - 0.1, 0.02), (x1, y1, 0.0)], [0.02, w, 0.02], F, n=4, flat=(1, 0.25)) for x0, y0, x1, y1, w in ((-1.3, 0, 0.2, 0.2, 0.12), (0, 0.15, 1.3, -0.3, 0.13), (0, 0.15, 0.4, 1.0, 0.08))]; [k.rock(0.28, (x, y, 0), paint=HR) for x, y in ((-0.7, 0.4), (0.6, 0.4), (0.8, -0.5), (-0.3, -0.35))]; k.export(OUT)

# ---- Zangarmarsh: mushrooms tall as trees over a blue dusk, orange lights under their caps; curling fronds; spore bulbs ----
STEM = P('#6a6c94', '#a0a4c8'); CB = P('#3a4a90', '#7088d0', var='#4a3e8c'); CT = P('#2e6a80', '#60b0b8', var='#305090'); CP = P('#7a4a78', '#b880a8', var='#5a3c78'); OG = G('#ff8a38', '#e86010', 0.7); TG = G('#60f0e0', '#20c8c0', 1.0)
def cap(k, x, y, z, r, p, gill=OG, sq=0.34, stem=0.16, lean=0.3):
    k.tube([(x, y, -0.2), (x + lean, y, z * 0.4), (x, y, z * 0.75), (x + lean * 0.4, y, z)], [r * stem * 1.7, r * stem, r * stem * 0.85, r * stem * 1.3], STEM, n=7); x += lean * 0.4
    k.cyl(r * 0.9, r * 0.25, r * 0.06, (x, y, z), n=10, paint=gill); k.ball(r, (x, y, z + r * 0.05), scale=(1, 1, sq), paint=p, sub=2)
def ft_shroom_a(): k = go('lm_ft_shroom_a', 2011); cap(k, 0, 0, 6.2, 3.0, CB); cap(k, 1.5, 0.8, 2.6, 1.0, CB, lean=0.4); k.export(OUT)
def ft_shroom_b(): k = go('lm_ft_shroom_b', 2012); cap(k, 0, 0, 7.6, 2.5, CT, TG, 0.45, 0.17, -0.4); cap(k, -1.1, 0.5, 4.0, 1.2, CT, TG, 0.45); k.cyl(0.62, 0.5, 0.12, (0.05, 0, 4.4), n=8, paint=CT); k.export(OUT)
def ft_shroom_c(): k = go('lm_ft_shroom_c', 2013); cap(k, 0, 0, 4.4, 2.2, CP, OG, 0.55, 0.2); cap(k, -1.6, -0.3, 2.2, 1.1, CP, OG, 0.55, 0.2, -0.3); cap(k, 1.3, 0.7, 3.0, 0.9, CP, OG, 0.55, 0.2); k.export(OUT)
def fd_shroom(): k = go('lm_fd_shroom', 2014); [cap(k, x, y, z, r, p, OG, 0.6, 0.22, 0.05) for x, y, z, r, p in ((0, 0, 0.7, 0.4, CP), (0.5, 0.2, 0.45, 0.28, CB), (-0.4, 0.25, 0.5, 0.3, CB), (0.1, -0.45, 0.28, 0.2, CP))]; k.export(OUT)
def fd_frond():
    k = go('lm_fd_frond', 2015); F = P('#2a6070', '#58a8a0')
    for i in range(5): a = i * 1.26; c, s = cos(a), sin(a); h = 1.3 + (i % 3) * 0.4; k.tube([(c * 0.1, s * 0.1, 0), (c * 0.35, s * 0.35, h * 0.7), (c * 0.75, s * 0.75, h), (c * 1.0, s * 1.0, h * 0.82), (c * 0.85, s * 0.85, h * 0.68)], [0.08, 0.07, 0.06, 0.04, 0.02], F, n=4); k.ball(0.09, (c * 0.85, s * 0.85, h * 0.66), paint=TG, sub=1)
    k.export(OUT)
def ft_sporebulb(): k = go('lm_ft_sporebulb', 2016); B = P('#c07030', '#f0b060', var='#8a3a30', glow=('#c05010', 0.35)); [(k.tube([(x, y, -0.1), (x + 0.15, y, h * 0.5), (x, y, h)], [0.16, 0.1, 0.13], STEM, n=5), k.ball(r, (x, y, h + r * 0.8), scale=(1, 1, 1.1), paint=B, sub=2)) for x, y, h, r in ((0, 0, 2.2, 0.8), (0.9, 0.4, 1.2, 0.55), (-0.7, 0.3, 1.5, 0.5))]; k.export(OUT)
def frock_zang(): k = go('lm_frock_zang', 2017); R = P('#3a4468', '#606e98', var='#443c60'); [k.cyl(r, r * 0.5, h, (x, y, 0), rot=(0, ry, 0), n=7, paint=R, rings=3, jitter=0.2) for x, y, r, h, ry in ((0, 0, 1.4, 3.0, 5), (1.3, 0.3, 0.9, 1.8, 10), (-1.1, 0.5, 0.9, 2.2, -8))]; k.export(OUT)

# ---- Terokkar: dark trees, trunks flaring and bent, boughs in flat separate tiers, teal gloom; ash and bone in the Wastes ----
TB = P('#4a4c40', '#74786a'); TL = P('#1e4034', '#3c6c54', var='#28483c', dark=0.5); TL2 = P('#28483a', '#4c7c5c', var='#1e3c38', dark=0.5)
def tiers(k, trunk, bark, tier, r0):
    k.tube(trunk, [r0, r0 * 0.62, r0 * 0.5, r0 * 0.36, r0 * 0.2], bark, n=7); roots(k, r0 * 1.1, 6, bark, 2.4)
    for (x, y, z, r, p) in tier:
        b = min(trunk[1:], key=lambda q: abs(q[2] - z + 0.9)); k.tube([b, ((b[0] + x) / 2, (b[1] + y) / 2, (b[2] + z) / 2 - 0.1), (x, y, z)], [r0 * 0.3, r0 * 0.2, r0 * 0.12], bark, n=5); k.ball(r, (x, y, z), scale=(1.2, 1.1, 0.3), paint=p, sub=2, jitter=0.16)
def ft_terok_a(): tiers(k := go('lm_ft_terok_a', 2021), [(0, 0, -0.2), (0.3, 0, 2.2), (-0.1, 0.2, 4.6), (0.3, 0.1, 6.6), (0.1, 0, 8.2)], TB, ((1.9, 0.3, 5.4, 1.5, TL), (-1.8, 0.6, 6.4, 1.6, TL2), (0.4, -1.5, 7.2, 1.4, TL), (0.2, 0.2, 8.6, 2.0, TL2)), 0.7); k.export(OUT)
def ft_terok_b(): tiers(k := go('lm_ft_terok_b', 2022), [(0, 0, -0.2), (-0.4, 0, 1.8), (0.3, 0.1, 3.4), (1.0, 0, 5.0), (1.2, 0, 6.2)], TB, ((-1.0, 0.4, 4.4, 1.4, TL2), (2.5, 0.2, 5.2, 1.4, TL), (1.2, 0, 6.6, 1.9, TL)), 0.6); k.export(OUT)
def fd_terokfern():
    k = go('lm_fd_terokfern', 2023)
    for i in range(7): a = i * 0.9; c, s = cos(a), sin(a); k.tube([(0, 0, 0), (c * 0.45, s * 0.45, 0.62), (c * 0.95, s * 0.95, 0.3)], [0.05, 0.2, 0.02], TL2 if i % 2 else TL, n=4, flat=(1, 0.2))
    k.export(OUT)
def frock_terok(): k = go('lm_frock_terok', 2024); R = P('#56625c', '#8a988c', var='#48584e'); [k.cyl(r, r * 0.35, h, (x, y, 0), rot=(0, ry, 0), n=7, paint=R, rings=3, jitter=0.24) for x, y, r, h, ry in ((0, 0, 1.3, 4.4, 3), (1.1, 0.4, 0.9, 2.8, 8), (-1.0, 0.2, 0.9, 3.2, -6))]; k.export(OUT)

# ---- Nagrand: broad golden-green savanna trees, bosses of mossed ochre rock, and pieces of the land hanging in the sky ----
NB = P('#6a543c', '#947a58'); NL = P('#5a7024', '#a0b048', var='#7c7428', dark=0.5); NL2 = P('#6e7a28', '#b8b850', var='#587024', dark=0.5); NR = P('#8a6c40', '#c4a068', var='#7a6440'); TURF = P('#5c7a28', '#8cac44', dark=0.6)
def ft_nagra_a(): tiers(k := go('lm_ft_nagra_a', 2031), [(0, 0, -0.2), (0.2, 0, 1.4), (0.7, 0, 2.6), (1.0, 0.1, 3.6), (1.0, 0.1, 4.2)], NB, ((-0.9, 0.2, 4.0, 1.5, NL), (2.5, 0.2, 4.3, 1.5, NL2), (0.9, -1.3, 4.7, 1.3, NL), (0.9, 0.4, 5.2, 2.0, NL2)), 0.5); k.export(OUT)
def ft_nagra_b(): tiers(k := go('lm_ft_nagra_b', 2032), [(0, 0, -0.2), (-0.2, 0, 1.0), (-0.6, 0, 2.0), (-1.2, 0, 2.8), (-1.6, 0, 3.2)], NB, ((0.5, 0.2, 2.9, 1.2, NL2), (-1.7, 0.1, 3.7, 1.8, NL)), 0.42); k.export(OUT)
def frock_nagra(): k = go('lm_frock_nagra', 2033); [k.cyl(r, r * 0.8, h, (x, y, -0.1), n=8, paint=NR, rings=3, jitter=0.2) for x, y, r, h in ((0, 0, 1.4, 3.0), (1.4, 0.4, 1.0, 1.8), (-1.3, 0.2, 0.9, 2.2))]; [k.ball(r, (x, y, h), scale=(1, 1, 0.3), paint=TURF, sub=1, jitter=0.1) for x, y, r, h in ((0, 0, 1.25, 2.9), (1.4, 0.4, 0.9, 1.7), (-1.3, 0.2, 0.8, 2.1))]; k.export(OUT)
def ft_nagra_isle(): k = go('lm_ft_nagra_isle', 2034); k.cyl(0.15, 1.9, 2.6, (0, 0, 4.6), n=9, paint=NR, rings=3, jitter=0.2); k.ball(1.95, (0, 0, 7.2), scale=(1, 1, 0.22), paint=TURF, sub=2, jitter=0.1); k.tube([(0.5, 0.2, 7.2), (0.7, 0.2, 8.6)], [0.2, 0.12], NB, n=5); k.ball(1.1, (0.7, 0.2, 8.9), scale=(1.2, 1.1, 0.4), paint=NL, sub=2, jitter=0.12); [k.rock(0.4, (x, y, z), paint=NR) for x, y, z in ((1.9, 0.6, 5.0), (-1.7, -0.3, 5.6))]; k.export(OUT)
def fd_nagragrass(): k = go('lm_fd_nagragrass', 2035); g = P('#8a8a30', '#ccc060', dark=0.6); [k.tube([(cos(a) * 0.1, sin(a) * 0.1, 0), (cos(a) * 0.3, sin(a) * 0.3, 0.55 + i % 3 * 0.12), (cos(a) * 0.55, sin(a) * 0.55, 0.7 + i % 3 * 0.14)], [0.06, 0.05, 0.01], g, n=3) for i, a in enumerate([j * 0.7 for j in range(9)])]; k.export(OUT)

# ---- Blade's Edge: curved fangs of brown rock, bone-bare thorns, dim olive woods ----
BR = P('#6e4a36', '#a87c5c', var='#5c4238'); BB = P('#4c4638', '#787058'); BL = P('#4a4e30', '#7a7c4c', var='#5a4a30', dark=0.5)
def frock_blade_a(): k = go('lm_frock_blade_a', 2041); [k.tube([(x, y, -0.3), (x + l * 0.15, y, h * 0.4), (x + l * 0.5, y, h * 0.75), (x + l, y, h)], [r, r * 0.75, r * 0.42, 0.02], BR, n=6, flat=(1, 0.75)) for x, y, l, h, r in ((0, 0, 1.6, 5.8, 0.9), (0.9, 0.7, 1.4, 3.8, 0.65), (-0.8, 0.5, 0.9, 3.0, 0.6))]; k.export(OUT)
def frock_blade_b(): k = go('lm_frock_blade_b', 2042); [k.tube([(x, y, -0.3), (x + l * 0.2, y + m * 0.2, h * 0.5), (x + l, y + m, h)], [r, r * 0.65, 0.02], BR, n=5) for x, y, l, m, h, r in ((0, 0, 0.3, 0.2, 3.0, 0.6), (0.6, 0.2, 1.1, 0.1, 2.0, 0.42), (-0.6, 0.1, -1.0, 0, 2.2, 0.45), (0, -0.5, 0.1, -0.9, 1.5, 0.36), (0.1, 0.6, 0.2, 0.8, 2.3, 0.4))]; k.export(OUT)
def ft_blade(): tiers(k := go('lm_ft_blade', 2043), [(0, 0, -0.2), (0.2, 0, 2.4), (0, 0.1, 4.6), (0.3, 0, 6.4), (0.2, 0, 7.6)], BB, ((1.7, 0.2, 5.6, 1.3, BL), (-1.6, 0.4, 6.4, 1.3, BL), (0.2, 0, 7.8, 1.7, BL)), 0.55); k.export(OUT)

# ---- Netherstorm: violet stone broken and coming away from the ground, crystals, dead conduits ----
NS = P('#54386c', '#8c68a8', var='#443060'); NC = P('#c890f0', '#ffe8ff', glow=('#9040d8', 0.4)); PI = P('#a05a30', '#d89058')
def frock_nether_a(): k = go('lm_frock_nether_a', 2051); [k.cyl(r, r * 0.5, h, (x, y, 0), rot=(rx, ry, i * 50), n=6, paint=NS, rings=3, jitter=0.26) for i, (x, y, r, h, rx, ry) in enumerate(((0, 0, 1.4, 3.8, 5, 8), (1.3, 0.3, 0.9, 2.2, 0, 22), (-1.2, 0.5, 0.9, 2.8, 4, -12)))]; k.export(OUT)
def frock_nether_float(): k = go('lm_frock_nether_float', 2052); k.cyl(1.2, 0.7, 0.8, (0, 0, 0), n=7, paint=NS, jitter=0.2); [(k.cyl(r * 0.15, r, r * 1.3, (x, y, z), n=7, paint=NS, jitter=r * 0.16), k.cyl(r, r * 0.75, r * 0.4, (x, y, z + r * 1.3), n=7, paint=NS, jitter=r * 0.1)) for x, y, z, r in ((0, 0, 2.2, 1.2), (1.4, 0.6, 3.8, 0.6), (-1.2, 0.2, 4.6, 0.7), (0.4, -0.7, 5.6, 0.4))]; k.export(OUT)
def fd_nethercrystal(): k = go('lm_fd_nethercrystal', 2053); [shard(k, x, y, d, L, w, NC) for x, y, d, L, w in ((0, 0, (0.1, 0, 1), 1.7, 0.26), (0.25, 0, (0.7, 0, 1), 1.1, 0.2), (-0.2, 0.1, (-0.7, 0.2, 1), 1.2, 0.2), (0, -0.2, (0.1, -0.8, 1), 0.8, 0.16))]; k.export(OUT)
def fd_netherpipe(): k = go('lm_fd_netherpipe', 2054); k.tube([(-1.6, 0.2, 0.2), (0, 0, 0.35), (1.0, -0.1, 0.5), (1.4, -0.1, 1.2)], 0.32, PI, n=8, cap=False); [k.cyl(0.42, 0.42, 0.2, (x, 0.1, 0.15), rot=(0, 90, 0), n=8, paint=P('#5a5060', '#8a8090')) for x in (-1.4, -0.2)]; k.ball(0.2, (1.42, -0.1, 1.2), paint=G('#f0a0ff', '#d050ff', 1.2), sub=1); k.export(OUT)

# ---- Shadowmoon: near-black jagged rock with fel fire in its seams, charred trees, green-lit cracks ----
SR = P('#343a34', '#5c6658', var='#2c3034'); FE = G('#90f030', '#50d010', 1.0); CH = P('#2a2624', '#4a443e')
def frock_shadow_a(): k = go('lm_frock_shadow_a', 2061); [k.cyl(r, r * 0.25, h, (x, y, 0), rot=(0, ry, i * 40), n=6, paint=SR, rings=4, jitter=0.28) for i, (x, y, r, h, ry) in enumerate(((0, 0, 1.4, 4.8, 4), (1.2, 0.4, 0.9, 3.0, 12), (-1.2, 0.3, 1.0, 3.4, -10)))]; k.export(OUT)
def frock_shadow_b(): k = go('lm_frock_shadow_b', 2062); [k.cyl(r, r * 0.6, h, (x, y, 0), rot=(0, ry, 0), n=6, paint=SR, rings=2, jitter=0.2) for x, y, r, h, ry in ((0.7, 0.2, 1.0, 1.9, 10), (-0.8, 0.1, 1.0, 1.6, -12))]; k.tube([(-0.05, -0.9, 0.05), (0, -0.4, 0.5), (0, 0.1, 1.1)], [0.26, 0.24, 0.05], FE, n=5); k.export(OUT)
def ft_charred():
    k = go('lm_ft_charred', 2063); k.tube([(0, 0, -0.2), (0.2, 0, 1.6), (-0.1, 0, 3.0), (0.2, 0.1, 4.4), (0.1, 0, 5.4)], [0.5, 0.32, 0.24, 0.14, 0.02], CH, n=6); roots(k, 0.5, 5, CH)
    for z, a, L in ((2.2, 0.6, 1.5), (2.9, 3.0, 1.7), (3.6, 4.6, 1.2), (4.2, 1.6, 1.0)): c, s = cos(a), sin(a); k.tube([(0, 0, z), (c * L * 0.6, s * L * 0.6, z + 0.3), (c * L, s * L, z + 1.0)], [0.14, 0.09, 0.01], CH, n=4)
    k.tube([(0.25, -0.33, 0.4), (0.3, -0.24, 1.3), (0.1, -0.2, 2.2)], [0.02, 0.07, 0.01], FE, n=4); k.export(OUT)
def fd_felcrack(): k = go('lm_fd_felcrack', 2064); [k.tube([(x0, y0, 0.0), ((x0 + x1) / 2 + 0.15, (y0 + y1) / 2 - 0.1, 0.02), (x1, y1, 0.0)], [0.02, w, 0.02], FE, n=4, flat=(1, 0.25)) for x0, y0, x1, y1, w in ((-1.3, 0, 0.2, 0.2, 0.12), (0, 0.15, 1.3, -0.3, 0.13), (0, 0.15, 0.4, 1.0, 0.08))]; [k.rock(0.28, (x, y, 0), paint=SR) for x, y in ((-0.7, 0.4), (0.6, 0.4), (0.8, -0.5), (-0.3, -0.35))]; k.export(OUT)


PIECES = {n: f for n, f in list(globals().items()) if callable(f) and n.split('_')[0] in ('frock', 'ft', 'fd')}
if __name__ == '__main__': build(PIECES)
