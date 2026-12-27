# Northrend's own trees, rocks and plants (Steve 2026-12-23: "make sure to add their own scenery"), strewn by FAR_SCENERY
# in src/engine/scenery.ts, as lm_farland.py's are over Outland. Our own designs after each zone's look in WoW (the census's
# place pictures: mobs/landmarks-northrend/reference-brief.md on the models branch); a few hundred triangles each.
#   lm_ft_*  trees and tall growths   lm_frock_*  rocks   lm_fd_*  small things on the ground
#
#   python scripts/blender/lm_northland.py <out dir> [piece ...]; then node scripts/landmarks.mjs <out dir>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lm_farland import P, G, go, roots, shard, tiers, cos, sin, tau, build, OUT

SNOW = P('#a8b8cc', '#e8f0f8', dark=0.7)


def pine(k, h, r0, bark, tier, needles, bare=0.25, lean=0.0, droop=0.32, n=8):
    """A conifer: a bare trunk, then `tier` skirts of boughs, narrowing to the tip."""
    k.tube([(0, 0, -0.2), (lean * 0.4, 0, h * 0.4), (lean, 0, h)], [r0, r0 * 0.7, 0.04], bark, n=7); roots(k, r0 * 0.9, 5, bark, 2.0)
    for i in range(tier):
        t = i / max(1, tier - 1); z = h * (bare + (0.93 - bare) * t); r = h * 0.2 * (1 - 0.78 * t) * (1.08 if i % 2 else 0.92); d = r * droop * 2.4
        k.cyl(r, r * 0.12, d, (lean * z / h, 0, z - d * 0.55), rot=(0, 0, i * 27), n=n, paint=needles, jitter=r * 0.13)
def bare(k, trunk, boughs, bark, r0, top=None):
    """A leafless tree: its trunk through `trunk`, and forked boughs (height, bearing, length, rise)."""
    k.tube(trunk, [r0 * (1 - 0.88 * i / (len(trunk) - 1)) for i in range(len(trunk))], bark, n=6); roots(k, r0, 5, bark, 2.2)
    for z, a, L, u in boughs:
        c, s = cos(a), sin(a); b = min(trunk, key=lambda q: abs(q[2] - z)); m = (b[0] + c * L * 0.55, b[1] + s * L * 0.55, z + u * 0.35)
        k.tube([(b[0], b[1], z - 0.1), m, (b[0] + c * L, b[1] + s * L, z + u)], [r0 * 0.36, r0 * 0.22, 0.015], bark, n=4); k.tube([m, (m[0] + cos(a + 0.9) * L * 0.45, m[1] + sin(a + 0.9) * L * 0.45, m[2] + u * 0.7)], [r0 * 0.17, 0.012], bark, n=4)
def crags(name, seed, paint, bits, rings=3, jit=0.24, n=7): k = go(name, seed); [k.cyl(r, r * t, h, (x, y, -0.1), rot=(rx, ry, i * 47), n=n, paint=paint, rings=rings, jitter=jit) for i, (x, y, r, t, h, rx, ry) in enumerate(bits)]; return k
def blades(name, seed, paint, n, h, spread=0.55, w=0.055): k = go(name, seed); [k.tube([(cos(a) * 0.1, sin(a) * 0.1, 0), (cos(a) * spread * 0.55, sin(a) * spread * 0.55, h * (0.75 + i % 3 * 0.16)), (cos(a) * spread, sin(a) * spread, h * (0.95 + i % 3 * 0.2))], [w, w * 0.8, 0.01], paint, n=3) for i, a in enumerate([j * tau / n * 1.6 for j in range(n)])]; return k


# ---- Borean Tundra: russet tundra, blunt black basalt teeth, wind-bitten scrub, yellow-rimmed geysers ----
BT = P('#3a3a42', '#6c6660', var='#4e3a30'); SCRUB = P('#5a3c28', '#8a6040'); RUS = P('#8a4c20', '#cc8840', var='#6e3a1c', dark=0.6)
def frock_borean_a(): crags('lm_frock_borean_a', 3001, BT, ((0, 0, 1.2, 0.42, 4.6, 0, 9), (1.1, 0.4, 0.85, 0.4, 2.8, -5, 18), (-1.0, 0.3, 0.8, 0.5, 2.1, 6, -10))).export(OUT)
def frock_borean_b(): crags('lm_frock_borean_b', 3002, BT, ((0, 0, 1.5, 0.75, 1.3, 0, 4), (1.4, 0.5, 0.8, 0.7, 0.9, 6, 0), (-1.2, -0.3, 0.9, 0.8, 1.0, 0, -6)), rings=2).export(OUT)
def ft_boreanscrub(): k = go('lm_ft_boreanscrub', 3003); bare(k, [(0, 0, -0.2), (0.25, 0, 0.7), (0.7, 0, 1.4), (1.3, 0.1, 1.8)], ((0.8, 1.2, 1.2, 0.8), (1.2, 4.6, 1.1, 0.7), (1.5, 0.2, 1.0, 0.8)), SCRUB, 0.24); [k.ball(r, (x, y, z), scale=(1.4, 1.2, 0.4), paint=RUS, sub=1, jitter=0.14) for x, y, z, r in ((0.9, 1.0, 1.7, 0.55), (0.5, -1.0, 2.0, 0.5), (1.9, 0.2, 2.3, 0.6))]; k.export(OUT)
def fd_tundra(): blades('lm_fd_tundra', 3004, RUS, 11, 0.5, 0.6).export(OUT)
def fd_geyser():
    k = go('lm_fd_geyser', 3005); Y = P('#a08430', '#dcc870', var='#8a5a28'); k.cyl(1.5, 0.75, 0.42, (0, 0, -0.05), n=11, paint=Y, jitter=0.12); k.cyl(0.62, 0.55, 0.05, (0, 0, 0.36), n=9, paint=P('#50a8b0', '#90e0e0', glow=('#207078', 0.35)))
    [k.rock(0.2, (cos(a) * 1.35, sin(a) * 1.35, 0), paint=Y) for a in (0.3, 1.9, 2.8, 4.4, 5.5)]; k.export(OUT)

# ---- Howling Fjord: thin black pines over sheer, fluted grey cliffs; the Ember Clutch's burnt poles; bracken ----
FB = P('#3e342c', '#66564a'); FN = P('#1c3228', '#3c5c48', var='#22392a', dark=0.5); FR = P('#4c544c', '#7c8874', var='#3c463e')
def ft_fjord_a(): k = go('lm_ft_fjord_a', 3011); pine(k, 10.5, 0.42, FB, 7, FN, 0.3); k.export(OUT)
def ft_fjord_b(): k = go('lm_ft_fjord_b', 3012); pine(k, 7.6, 0.34, FB, 6, FN, 0.22, 0.3); k.export(OUT)
def frock_fjord(): crags('lm_frock_fjord', 3013, FR, ((0, 0, 1.1, 0.8, 5.4, 0, 2), (1.2, 0.4, 0.9, 0.75, 4.0, 0, 4), (-1.1, 0.3, 0.95, 0.8, 4.5, 2, -3), (0.3, -1.0, 0.75, 0.7, 2.6, 4, 0)), rings=4, jit=0.16, n=6).export(OUT)
def fd_bracken():
    k = go('lm_fd_bracken', 3014); F = P('#4a5a28', '#8a9448', var='#7a5a28', dark=0.55)
    for i in range(6): a = i * 1.05; c, s = cos(a), sin(a); k.tube([(0, 0, 0), (c * 0.4, s * 0.4, 0.55), (c * 0.85, s * 0.85, 0.42)], [0.05, 0.19, 0.015], F, n=4, flat=(1, 0.18))
    k.export(OUT)

# ---- Dragonblight: windblown snow, black twisted trees, dragons' ribs and claws standing out of the drifts ----
DB = P('#2c2a30', '#8a94a4', dark=0.6); BONE = P('#8c8470', '#d8d2bc', var='#a09478'); DI = P('#56707e', '#d4e8f0', var='#4c8490')
def ft_blight(): k = go('lm_ft_blight', 3021); bare(k, [(0, 0, -0.2), (-0.4, 0.1, 1.3), (0.2, 0, 2.6), (0.6, 0.1, 3.8), (0.3, 0, 5.0)], ((1.9, 0.5, 2.0, 0.9), (2.5, 3.3, 2.2, 0.7), (3.3, 5.0, 1.6, 1.0), (4.0, 1.9, 1.5, 0.9)), DB, 0.5); k.export(OUT)
def ft_blightpine(): k = go('lm_ft_blightpine', 3022); pine(k, 7.0, 0.36, FB, 6, P('#2c4a4c', '#c4d8dc', dark=0.5), 0.2); k.export(OUT)
def frock_blight(): crags('lm_frock_blight', 3023, DI, ((0, 0, 1.7, 0.4, 2.6, 0, 14), (1.5, 0.5, 1.1, 0.4, 1.7, -8, 22), (-1.4, 0.2, 1.1, 0.5, 1.4, 5, 4))).export(OUT)
def fd_dragonrib(): k = go('lm_fd_dragonrib', 3024); [k.tube([(x, 1.5 * s, -0.3), (x + 0.1, 1.75 * s, 1.1 * h), (x + 0.25, 1.2 * s, 2.3 * h), (x + 0.4, 0.35 * s, 2.9 * h)], [0.2, 0.17, 0.12, 0.02], BONE, n=5) for x, s, h in ((-1.5, 1, 0.8), (-1.5, -1, 0.75), (0, 1, 1.0), (0, -1, 0.6), (1.5, 1, 0.85), (1.5, -1, 0.95))]; [k.ball(0.32, (x, 0, 0.05), scale=(1, 0.9, 0.8), paint=BONE, sub=1) for x in (-2, -1, 0, 1, 2)]; k.export(OUT)
def fd_dragonclaw(): k = go('lm_fd_dragonclaw', 3025); [k.tube([(x, y, -0.2), (x * 1.5, y * 1.5, 0.7), (x * 1.3 + 0.3, y * 1.3, 1.4)], [0.17, 0.13, 0.015], BONE, n=5) for x, y in ((0.5, 0), (-0.1, 0.5), (-0.4, -0.3))]; k.export(OUT)

# ---- Grizzly Hills: redwoods as wide as a house, amber saplings between, fallen logs, blue boulders, fern ----
RB = P('#5a3a26', '#8c6040', var='#4a3020'); GN = P('#1e3828', '#446040', var='#284230', dark=0.5); AM = P('#8a6420', '#d4a83c', var='#a07c2a', dark=0.55); GR = P('#46525e', '#7e8c94', var='#4a5a4a')
def ft_grizzly_a(): k = go('lm_ft_grizzly_a', 3031); pine(k, 13.0, 0.85, RB, 7, GN, 0.36); k.export(OUT)
def ft_grizzly_b(): k = go('lm_ft_grizzly_b', 3032); pine(k, 8.6, 0.46, RB, 6, GN, 0.2, 0.2); k.export(OUT)
def ft_grizamber(): tiers(k := go('lm_ft_grizamber', 3033), [(0, 0, -0.2), (0.1, 0, 1.4), (-0.1, 0, 2.8), (0.1, 0, 4.0), (0, 0, 4.6)], P('#8c8470', '#c4bca0'), ((0.8, 0.2, 3.0, 0.8, AM), (-0.8, 0.3, 3.5, 0.8, AM), (0.1, -0.5, 4.2, 0.9, AM), (0, 0.1, 4.9, 0.85, AM)), 0.17); k.export(OUT)
def frock_grizzly(): crags('lm_frock_grizzly', 3034, GR, ((0, 0, 1.4, 0.6, 2.5, 0, 5), (1.3, 0.4, 0.95, 0.6, 1.5, 0, 14), (-1.2, 0.3, 1.0, 0.55, 1.7, 6, -8))).export(OUT)
def fd_grizlog(): k = go('lm_fd_grizlog', 3035); k.tube([(-1.9, 0, 0.4), (0, 0.1, 0.44), (1.8, -0.1, 0.38)], [0.46, 0.42, 0.36], RB, n=9); [k.cyl(r, r, 0.04, (x, y, 0.42 if x < 0 else 0.38), rot=(0, 90, 0), n=9, paint=P('#b08a58', '#d8b880')) for x, y, r in ((-1.93, 0, 0.4), (1.79, -0.1, 0.31))]; [k.ball(0.34, (x, 0.05, 0.8), scale=(1.5, 1, 0.3), paint=P('#4a6428', '#88a048'), sub=1, jitter=0.06) for x in (-0.9, 0.5)]; k.tube([(0.6, 0, 0.6), (0.8, 0.3, 1.2)], [0.12, 0.03], RB, n=4); k.export(OUT)
def fd_grizfern():
    k = go('lm_fd_grizfern', 3036); F = P('#34542a', '#6c8c44', dark=0.55)
    for i in range(7): a = i * 0.9; c, s = cos(a), sin(a); k.tube([(0, 0, 0), (c * 0.45, s * 0.45, 0.6), (c * 0.95, s * 0.95, 0.28)], [0.05, 0.19, 0.015], F, n=4, flat=(1, 0.18))
    k.export(OUT)

# ---- Zul'Drak: blood-red cypresses, frosted ones on the upper tiers, the trolls' cut blocks half buried, dead vine ----
ZB = P('#3c2c2c', '#64504a'); ZR = P('#5c1c24', '#a84440', var='#74302c', dark=0.5); ZF = P('#2c4c60', '#9cc4d8', var='#36586c', dark=0.5); ZS = P('#4c5a62', '#a8b8c0', var='#3e5a5a')
def ft_zulred(): k = go('lm_ft_zulred', 3041); pine(k, 8.4, 0.44, ZB, 7, ZR, 0.16, 0.1, 0.42, 7); k.export(OUT)
def ft_zulfrost(): k = go('lm_ft_zulfrost', 3042); pine(k, 7.2, 0.4, ZB, 6, ZF, 0.16, 0, 0.42, 7); k.export(OUT)
def frock_zul(): crags('lm_frock_zul', 3043, ZS, ((0, 0, 1.4, 0.5, 3.8, 0, 5), (1.3, 0.3, 0.95, 0.5, 2.3, 0, 16), (-1.2, 0.4, 1.0, 0.5, 2.8, 4, -10))).export(OUT)
def fd_zulblock():
    """A piece fallen from a Drakkari wall, after the stepped walls of Zul'Drak's pictures: a lump of weathered courses broken off at one
    end, a carved band of stepped frets between two mouldings along its face, a snowed-over top, moss at the foot and rubble round it."""
    k = go('lm_fd_zulblock', 3044); ST, SL_, CUT, MOSS = P('#5e6c6c', '#8a9a96', var='#4c5a5c', dark=0.5), P('#6e7c78', '#a0aea6', dark=0.55), P('#36444a', '#46565a'), P('#3e4e36', '#60704a')
    m = k.mark()
    for z, y, cs in ((0, 0.5, ((-0.62, 0.62), (0.05, 0.66), (0.72, 0.62))), (0.36, 0.42, ((-0.45, 0.7), (0.3, 0.72))), (0.72, 0.34, ((-0.5, 0.52), (0.02, 0.44)))):   # the courses, each set back and shorter than the one below
        for x, w in cs: k.box((w, y * 2, 0.35), (x, 0, z - 0.1), rot=(0, x * 5, x * 4), paint=ST if (x * 10) % 2 < 1 else SL_, bevel=0.05, taper=0.96)
    k.box((1.5, 0.1, 0.07), (-0.1, -0.5, 0.2), paint=SL_, bevel=0.02); k.box((1.36, 0.08, 0.26), (-0.1, -0.44, 0.27), paint=CUT); k.box((1.4, 0.1, 0.07), (-0.12, -0.48, 0.52), paint=SL_, bevel=0.02)
    for i, x in enumerate((-0.66, -0.38, -0.1, 0.18, 0.46)): [k.box((w, 0.07, 0.075), (x, -0.49, 0.28 + 0.08 * (2 - j if i % 2 else j)), paint=SL_) for j, w in enumerate((0.27, 0.17, 0.07))]   # stepped triangles, one up, one down
    [k.ball(r, (x, y, z), scale=(1.4, 1.1, 0.26), paint=SNOW, sub=2) for r, x, y, z in ((0.3, -0.5, 0.06, 0.98), (0.24, -0.02, 0.0, 0.95), (0.2, 0.46, 0.1, 0.6), (0.18, 0.92, 0.12, 0.24))]
    k.group(m, rot=(3, 5, 14))
    [k.box((s, s * 0.8, s * 0.7), (x, y, -0.05), rot=(r, 12, r * 3), paint=ST if r % 2 else SL_, bevel=0.05, taper=0.85) for x, y, s, r in ((1.35, -0.15, 0.42, 9), (1.15, 0.5, 0.3, 24), (0.75, -0.72, 0.24, 15), (-1.1, -0.5, 0.2, 32), (1.65, 0.25, 0.18, 41))]
    [k.ball(r, (x, y, 0), scale=(1.3, 1, 0.4), paint=MOSS, sub=1) for r, x, y in ((0.26, -0.8, -0.45), (0.2, 0.35, -0.62), (0.18, 1.1, -0.35))]; k.export(OUT)
def fd_zulvine(): k = go('lm_fd_zulvine', 3045); V_ = P('#4a3430', '#7c5c50'); [k.tube([(0, 0, 0), (cos(a) * 0.5, sin(a) * 0.5, 0.6 + i % 2 * 0.3), (cos(a) * 1.0, sin(a) * 1.0, 0.45), (cos(a + 0.4) * 1.2, sin(a + 0.4) * 1.2, 0.0)], [0.08, 0.06, 0.05, 0.01], V_, n=4) for i, a in enumerate((0.2, 1.4, 2.7, 3.9, 5.1))]; k.export(OUT)

# ---- Sholazar Basin: buttressed jungle giants, stooping palms, ochre pillars of rock, red torch flowers ----
SB = P('#4e3c28', '#7c6444', var='#40502c'); SL = P('#1e4a20', '#4c7c38', var='#2c5624', dark=0.5); SL2 = P('#184028', '#3c7440', var='#2c5a28', dark=0.5); SO = P('#7a5030', '#c08c58', var='#8c6a40')
def ft_shol_a(): k = go('lm_ft_shol_a', 3051); tiers(k, [(0, 0, -0.2), (0.3, 0, 2.6), (-0.2, 0.1, 5.2), (0.2, 0, 7.6), (0.2, 0, 8.6)], SB, ((2.4, 0.3, 7.0, 2.0, SL), (-2.3, 0.8, 7.6, 2.1, SL2), (0.2, -2.2, 8.0, 1.9, SL), (0.2, 0.4, 9.2, 2.5, SL)), 0.85); [k.tube([(cos(a) * 0.5, sin(a) * 0.5, 2.0), (cos(a) * 1.1, sin(a) * 1.1, 0.7), (cos(a) * 2.0, sin(a) * 2.0, -0.1)], [0.1, 0.24, 0.1], SB, n=4) for a in (0.7, 2.2, 3.8, 5.3)]; k.export(OUT)
def ft_sholpalm():
    k = go('lm_ft_sholpalm', 3052); k.tube([(0, 0, -0.2), (0.25, 0, 1.6), (0.7, 0, 3.4), (1.4, 0, 5.0)], [0.34, 0.25, 0.22, 0.2], SB, n=7)
    for i in range(9): a = i * tau / 9; c, s = cos(a), sin(a); k.tube([(1.4, 0, 5.0), (1.4 + c * 1.1, s * 1.1, 5.7), (1.4 + c * 2.2, s * 2.2, 5.3), (1.4 + c * 2.9, s * 2.9, 4.4)], [0.08, 0.36, 0.3, 0.02], SL2 if i % 2 else SL, n=4, flat=(1, 0.16))
    k.export(OUT)
def frock_shol(): k = crags('lm_frock_shol', 3053, SO, ((0, 0, 1.3, 0.85, 4.6, 0, 2), (1.3, 0.4, 0.95, 0.8, 3.0, 0, 5), (-1.2, 0.3, 1.0, 0.85, 3.6, 3, -3)), rings=4, jit=0.18); [k.ball(r, (x, y, h), scale=(1, 1, 0.3), paint=SL, sub=1, jitter=0.12) for x, y, r, h in ((0, 0, 1.25, 4.5), (1.4, 0.4, 0.85, 2.9), (-1.35, 0.3, 0.95, 3.5))]; k.export(OUT)
def fd_sholfern():
    k = go('lm_fd_sholfern', 3054)
    for i in range(8): a = i * 0.785; c, s = cos(a), sin(a); k.tube([(0, 0, 0), (c * 0.5, s * 0.5, 0.95), (c * 1.15, s * 1.15, 0.6)], [0.06, 0.24, 0.015], SL2 if i % 2 else SL, n=4, flat=(1, 0.16))
    k.export(OUT)
def fd_sholtorch(): k = blades('lm_fd_sholtorch', 3055, SL, 7, 0.6, 0.55, 0.09); [(k.tube([(x, y, 0), (x * 1.4, y * 1.4, h * 0.6), (x * 1.5, y * 1.5, h)], [0.03, 0.03, 0.02], SL, n=3), k.tube([(x * 1.5, y * 1.5, h - 0.35), (x * 1.5, y * 1.5, h), (x * 1.5, y * 1.5, h + 0.3)], [0.05, 0.12, 0.01], P('#a02c18', '#f06838'), n=5)) for x, y, h in ((0.1, 0, 1.4), (-0.22, 0.12, 1.1), (0.1, -0.25, 1.2))]; k.export(OUT)

# ---- The Storm Peaks: black cliffs streaked with snow, snow-bowed pines, fins of teal ice ----
PK = P('#30303c', '#d4dcec', var='#40424e', dark=0.6); ICE = P('#3c8c9c', '#b4f0f0', var='#4c9cc0', glow=('#206878', 0.22)); SP = P('#24383c', '#d8e4ec', dark=0.5)
def frock_storm(): crags('lm_frock_storm', 3061, PK, ((0, 0, 1.5, 0.35, 5.6, 0, 5), (1.4, 0.4, 1.0, 0.35, 3.4, -4, 14), (-1.3, 0.3, 1.1, 0.4, 3.9, 4, -9), (0.2, -1.1, 0.8, 0.5, 2.0, 12, 0)), rings=4, jit=0.26).export(OUT)
def frock_stormice(): k = go('lm_frock_stormice', 3062); [shard(k, x, y, d, L, w, ICE, 5) for x, y, d, L, w in ((0, 0, (0.25, 0, 1), 4.2, 0.62), (0.6, 0.3, (0.7, 0.2, 1), 2.7, 0.46), (-0.6, 0.1, (-0.5, 0.2, 1), 2.9, 0.48), (0, -0.5, (0.1, -0.7, 1), 1.9, 0.38))]; k.export(OUT)
def ft_storm(): k = go('lm_ft_storm', 3063); pine(k, 5.8, 0.32, FB, 5, SP, 0.18, 0.15, 0.4); k.export(OUT)
def fd_stormice(): k = go('lm_fd_stormice', 3064); [shard(k, x, y, d, L, w, ICE, 4) for x, y, d, L, w in ((0, 0, (0.2, 0, 1), 1.0, 0.18), (0.2, 0.1, (0.8, 0.2, 1), 0.7, 0.14), (-0.2, 0, (-0.7, 0.1, 1), 0.75, 0.14))]; k.export(OUT)

# ---- Icecrown: near-black rock, saronite claws with cold light at the root, broken ice sheets, frozen pikes ----
IR = P('#22262e', '#8ca4b4', var='#2c343c', dark=0.6); SA = P('#20262a', '#4c5c60', var='#1c3030'); SG = G('#50e0e8', '#20a8c0', 0.9); SHEET = P('#5c94a8', '#d0ecf4', var='#4c8498')
def frock_crown(): crags('lm_frock_crown', 3071, IR, ((0, 0, 1.4, 0.2, 5.2, 0, 7), (1.2, 0.4, 0.95, 0.2, 3.5, -5, 15), (-1.2, 0.3, 1.0, 0.25, 3.8, 5, -11)), rings=4, jit=0.28, n=6).export(OUT)
def frock_saronite(): k = go('lm_frock_saronite', 3072); [k.tube([(x, y, -0.3), (x * 1.5, y * 1.5, h * 0.45), (x * 1.35, y * 1.35, h * 0.8), (x * 0.6, y * 0.6, h)], [r, r * 0.8, r * 0.4, 0.02], SA, n=5) for x, y, h, r in ((1.0, 0, 5.0, 0.5), (-0.6, 0.8, 4.0, 0.44), (-0.5, -0.9, 3.4, 0.42))]; k.ball(0.55, (0, 0, 0.1), scale=(1.2, 1.2, 0.5), paint=SG, sub=1); k.export(OUT)
def frock_icesheet(): k = go('lm_frock_icesheet', 3073); [k.cyl(r, r * 0.92, 0.4, (x, y, z), rot=(rx, ry, i * 33), n=6, paint=SHEET, jitter=0.14) for i, (x, y, z, r, rx, ry) in enumerate(((0, 0, 0.1, 1.5, 4, -16), (1.7, 0.5, 0.0, 1.1, -14, 6), (-1.4, 0.9, 0.0, 1.0, 10, 12)))]; k.export(OUT)
def fd_crownpike(): k = go('lm_fd_crownpike', 3074); [(k.tube([(x, y, -0.1), (x + dx, y + dy, h)], [0.05, 0.04], P('#4a3a30', '#786450'), n=4), k.tube([(x + dx * 0.95, y + dy * 0.95, h - 0.1), (x + dx * 1.25, y + dy * 1.25, h + 0.5)], [0.1, 0.01], SA, n=4)) for x, y, dx, dy, h in ((0, 0, 0.3, 0.1, 1.7), (0.4, 0.2, -0.4, 0.2, 1.4))]; k.ball(0.17, (0.31, 0.1, 1.55), paint=BONE, sub=1); k.export(OUT)

# ---- Crystalsong Forest: golden birches on one side, trees turned to violet-white crystal on the other ----
CB_ = P('#7c7884', '#c4c0c8', var='#5c5868'); CG = P('#9a6420', '#eeb044', var='#b87c2c', dark=0.6); CX = P('#8c68c8', '#d4bcf4', var='#a888dc', glow=('#6038b0', 0.16)); CR = P('#4c4464', '#8c80a8', var='#5c4c70')
def ft_song_gold(): tiers(k := go('lm_ft_song_gold', 3081), [(0, 0, -0.2), (0.1, 0, 2.2), (-0.1, 0.1, 4.4), (0.1, 0, 6.2), (0.1, 0, 7.0)], CB_, ((1.2, 0.2, 5.0, 1.1, CG), (-1.2, 0.4, 5.8, 1.2, CG), (0.1, -1.0, 6.5, 1.1, CG), (0.1, 0.2, 7.5, 1.4, CG)), 0.27); k.export(OUT)
def ft_song_crystal(): tiers(k := go('lm_ft_song_crystal', 3082), [(0, 0, -0.2), (-0.2, 0, 1.8), (0.1, 0, 3.6), (0, 0, 5.2), (0, 0, 6.0)], CX, ((1.2, 0.1, 4.6, 1.1, CX), (-1.3, 0.3, 5.2, 1.1, CX), (0.1, -0.9, 5.8, 1.0, CX), (0, 0.1, 6.7, 1.4, CX)), 0.32); k.export(OUT)
def ft_song_bare(): k = go('lm_ft_song_bare', 3083); bare(k, [(0, 0, -0.2), (0.1, 0, 2.0), (-0.1, 0.1, 4.0), (0.2, 0, 6.2)], ((3.0, 0.6, 1.5, 1.4), (3.8, 2.8, 1.4, 1.5), (4.5, 4.6, 1.3, 1.4), (5.2, 1.4, 0.9, 1.1)), CX, 0.34); k.export(OUT)
def frock_song(): crags('lm_frock_song', 3084, CR, ((0, 0, 1.3, 0.5, 3.2, 0, 6), (1.2, 0.4, 0.9, 0.5, 2.0, -5, 16), (-1.1, 0.2, 0.9, 0.5, 2.4, 4, -8))).export(OUT)
def fd_songcrystal(): k = go('lm_fd_songcrystal', 3085); [shard(k, x, y, d, L, w, CX, 5) for x, y, d, L, w in ((0, 0, (0.1, 0, 1), 1.6, 0.24), (0.25, 0, (0.7, 0, 1), 1.0, 0.18), (-0.2, 0.1, (-0.7, 0.2, 1), 1.1, 0.18), (0, -0.2, (0.1, -0.8, 1), 0.8, 0.15))]; k.export(OUT)
def fd_songgrass(): blades('lm_fd_songgrass', 3086, P('#a06c28', '#ecb850', dark=0.6), 10, 0.55, 0.55).export(OUT)

# ---- Wintergrasp: great dark oaks, bare and crooked, over mauve rock and trampled snow; the siege's wreckage ----
WB = P('#3a2e34', '#7c6c78', dark=0.6); WR = P('#54464e', '#a89aa4', var='#64504e')
def ft_grasp(): k = go('lm_ft_grasp', 3091); bare(k, [(0, 0, -0.2), (0.4, 0, 1.6), (-0.1, 0.2, 3.2), (0.3, 0.1, 4.6), (0.9, 0, 5.8)], ((2.2, 2.9, 2.6, 1.0), (2.9, 0.3, 2.6, 0.9), (3.6, 4.6, 2.0, 1.1), (4.3, 1.7, 2.0, 1.0), (4.8, 3.7, 1.5, 0.9)), WB, 0.7); k.export(OUT)
def frock_grasp(): crags('lm_frock_grasp', 3092, WR, ((0, 0, 1.5, 0.45, 3.9, 0, 6), (1.4, 0.4, 1.0, 0.45, 2.4, -5, 15), (-1.3, 0.3, 1.0, 0.5, 2.9, 4, -9))).export(OUT)
def fd_siege(): k = go('lm_fd_siege', 3093); W = P('#5a4230', '#8c6c4c'); I = P('#3c3c44', '#74747e'); [k.box(s, l, rot, paint=W) for s, l, rot in (((2.2, 0.2, 0.16), (0, 0, 0.1), (0, 8, 20)), ((1.6, 0.18, 0.16), (0.3, 0.5, 0.05), (0, -4, -30)), ((1.1, 0.5, 0.1), (-0.6, -0.4, 0.05), (10, 6, 50)))]; k.tube([(0.9 + cos(a) * 0.55, -0.5 + sin(a) * 0.12, 0.5 + sin(a) * 0.52) for a in [i * tau / 10 for i in range(11)]], 0.07, W, n=4); [k.tube([(0.9, -0.5, 0.5), (0.9 + cos(a) * 0.52, -0.5 + sin(a) * 0.12, 0.5 + sin(a) * 0.5)], 0.045, I, n=4) for a in (0.3, 1.87, 3.44, 5.0)]; k.export(OUT)


PIECES = {n: f for n, f in list(globals().items()) if callable(f) and n.split('_')[0] in ('frock', 'ft', 'fd')}
if __name__ == '__main__': build(PIECES)
