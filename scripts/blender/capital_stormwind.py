# Stormwind's own (docs/capitals.md; Steve 2026-12-28: "Ensure stormwind looks like stormwind"), each from its WoW picture: the Cathedral of
# Light under its three spires, the Keep between two vast drums, the Stockade on its islet, the Valley of Heroes' gate and its five
# heroes, the Counting House, the Gilded Rose, the auction house, SI:7, Champions' Hall, City Hall, the Dwarven forge and the Deeprun Tram,
# Lion's Rest, the harbour's lion, the canals' docks and boats, and each district's houses under roofs of its own colour: blue in the
# Trade District, red in Old Town, gold about the Cathedral, violet in the Mage Quarter, brown in the Dwarven District.
#
#   python scripts/blender/capital_stormwind.py <out dir> [name ...]
import os
from capitalkit import *
ST = Stone('#9298a2', '#828a96', '#9fa2a8', '#a9abae', '#74808c', '#64646a'); PALE = Stone('#aeb4ba', '#9aa2aa', '#bcc1c4', '#cdd0d0', '#76848f', '#5e666e'); RUBBLE = Stone('#8a8680', '#77746f', '#9b968c', '#b0aba0', '#66696c', '#4a4846'); BRICK = Stone('#8c4a34', '#7a3e2c', '#9c5840', '#b8b0a4', '#6a3626', '#4a2a20')
CATH = Stone('#8b939f', '#7e8794', '#99a0aa', '#a9afb7', '#66717f', '#535b66'); GOLD_R = Roof('#c08a26', '#a87418', '#7a5414'); VIOLET_R = Roof('#543a8c', '#46307a', '#302058'); OLD_R = Roof('#8c3a2a', '#7a3024', '#54201a'); ORANGE_R = Roof('#b06a20', '#985816', '#6e3e10'); TILE_R = Roof('#7a4630', '#683a28', '#4a2a1c')
BEAM = P('#7a5230', '#8e643c', 0.75, 0.3, var='#684526'); BLUE = P('#1c3a86', '#2c52a8', 0.85, 0.12); GO = P('#c09434', '#e2be5c', 0.8, 0.12); WIN = P('#c89030', '#e8b850', 0.95, 0.15); GLASS = Paint('#2c62b8', top='#4c88dc', dark=0.95, blotch=0.3, glow=('#1c4488', 0.18)); SLATE = P('#5c5668', '#746e82', 0.8, 0.15)
WATER = Paint('#2c7ec0', top='#5cb4e4', dark=0.95, glow=('#3a90d0', 0.12), refine=False); IVY = Paint('#2c5420', top='#4e7c30', dark=0.55, blotch=0.4, smooth=True); HEDGE = Paint('#2e5220', top='#4c7630', dark=0.6, blotch=0.4, smooth=True); OAK = Paint('#26481a', top='#4a7028', dark=0.5, blotch=0.45, smooth=True); STATUE = P('#858a92', '#a4a8ac', 0.6, 0.25); STATUE_D = P('#686d76', '#858a92', 0.6, 0.25)

# ---- what they share ----
def ridge(k, w, d, z, rise, tiles, x=0, y=0, **kw):
    """A roof with its ridge across, over a w by d block."""
    m = k.mark(); k.pitched(d / 2, z, rise, -w / 2 - 0.3, w / 2 + 0.3, tiles, **kw); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(x, y, 0))
def hipped(k, w, d, z, rise, tiles, at=(0, 0), rows=5, tip=0.3, over=0.4):
    """A hipped roof, its cut-off top closed by a ridge."""
    k.hip(w, d, z, rise, tiles, at=at, rows=rows, tip=tip, over=over); W, D = (w + 2 * over) * tip, (d + 2 * over) * tip; k.box((W + 0.2, D + 0.16, 0.16), (*at, z + rise - 0.02), paint=tiles.ridge); k.box((W * 0.9, D * 0.5, 0.16), (*at, z + rise + 0.12), paint=tiles.ridge)
def gable(k, w, d, z, rise, tiles, x=0, y=0, **kw):
    m = k.mark(); k.pitched(w / 2, z, rise, -d / 2 - 0.3, d / 2 + 0.3, tiles, **kw); k.group(m, loc=(x, y, 0))
def leaded(k, x, y, z, w=0.7, h=0.8):
    """A window of lit diamond panes in a heavy frame."""
    k.box((w + 0.26, 0.16, h + 0.26), (x, y, z - 0.13), paint=BEAM); k.box((w, 0.24, h), (x, y, z), paint=WIN); k.box((w + 0.44, 0.36, 0.12), (x, y, z - 0.22), paint=BEAM)
    for s in (-1, 1): k.box((0.045, 0.3, math.hypot(w, h) * 0.93), (x - s * w * 0.48, y, z + 0.02), rot=(0, s * math.degrees(math.atan2(w, h)), 0), paint=TIMBER_D)
def lancet(k, x, y, z, w=0.5, h=2.0, stone=None):
    """A tall blue window drawn up to a point."""
    k.hole(y - 0.05, w, h, x, z, w * 0.5, GLASS, 0.2); k.arch(y - 0.14, y + 0.05, w, h, 0.12, (stone or PALE).trim, x, z, w * 0.5); k.box((0.05, 0.12, h * 0.8), (x, y - 0.07, z), paint=TIMBER_D); k.box((w + 0.4, 0.26, 0.12), (x, y - 0.06, z - 0.12), paint=(stone or PALE).trim)
def frame(k, w, d, z, h, x=0, y=0, wins=(), wall=PLASTER, n=3, wide=0.7, tall=0.8):
    """A timbered storey: plaster between great posts, braced, its windows at `wins`."""
    k.box((w - 0.06, d - 0.06, h), (x, y, z), paint=wall); F = y - d / 2
    for i in range(n + 1):
        X = x - w / 2 + w * i / n
        for Y in (F, y + d / 2) if i in (0, n) else (F,): k.box((0.24, 0.24, h), (X, Y, z), paint=BEAM)
    for zz, t in ((z - 0.02, 0.22), (z + h - 0.18, 0.2)): k.box((w + 0.3, 0.27, t), (x, F, zz), paint=BEAM); [k.box((0.27, d + 0.2, t), (x + s * w / 2, y, zz), paint=BEAM) for s in (-1, 1)]
    for i in range(n):
        a, b = x - w / 2 + w * i / n, x - w / 2 + w * (i + 1) / n; c = (a + b) / 2
        if any(a < q < b for q in wins): continue
        k.box((0.16, 0.2, math.hypot(b - a, h) * 0.86), (a + 0.12 if i % 2 else b - 0.12, F, z + 0.1), rot=(0, (1 if i % 2 else -1) * math.degrees(math.atan2((b - a) * 0.8, h)), 0), paint=BEAM)
    for q in wins: leaded(k, q, F, z + h * 0.32, wide, min(tall, h * 0.5))
def corbelled(k, w, y, z, x=0, n=5): [k.box((0.2, 0.5, 0.26), (x - w / 2 + w * (i + 0.5) / n, y - 0.06, z - 0.24), rot=(18, 0, 0), paint=BEAM) for i in range(n)]
def porch(k, x, y, tiles, w=1.25, h=2.1, st=None):
    """A rubble porch with a round door, a little round hood of tiles over it."""
    k.box((w + 1.1, 0.8, h * 0.62), (x, y + 0.05, 0), paint=(st or RUBBLE).tones[0], bevel=0.05); k.round_door(y - 0.36, w, h, 0.12, x, wood=False); k.box((w + 1.2, 1.0, 0.14), (x, y - 0.75, 0), paint=ST.trim)
    for i in range(7):
        a = math.pi * (i + 0.5) / 7; r = w / 2 + 0.55; m = k.mark(); k.box((0.62, 1.15, 0.13), (0, 0, r), paint=tiles.rows[i % 2]); k.group(m, rot=(0, math.degrees(math.pi / 2 - a), 0)); k.group(m, loc=(x, y - 0.35, h - w / 2 + 0.12))
def pent(k, x, y, w, z, tiles, out=0.8, rows=2):
    """A little lean-to roof along a wall."""
    for r in range(rows):
        n = max(3, round(w / 0.55))
        for i in range(n): X = x - w / 2 + w * (i + 0.5) / n; k.box((w / n * 0.95, out / rows * 1.25, 0.1), (X, y - out * (r + 0.5) / rows, z - out * 0.55 * (r + 0.5) / rows + 0.04 * k.r.random()), rot=(29, 0, 0), paint=tiles.rows[(i + r) % 2])
def signboard(k, x, y, z, what='mug', turn=0):
    """Stormwind's hanging signs: a wooden arm, a board between two grey stone ends, its picture in pale metal."""
    m = k.mark(); k.tube([(0, 0, 0.75), (0, -1.5, 0.75)], 0.085, BEAM, n=6); k.box((0.26, 0.26, 0.3), (0, -1.5, 0.62), paint=SLATE); [k.tube([(0, Y, 0.7), (0, Y, 0.42)], 0.03, IRON, n=4) for Y in (-0.45, -1.2)]
    k.box((0.12, 0.8, 0.72), (0, -0.83, -0.32), paint=TIMBER); [k.box((0.24, 0.2, 0.86), (0, Y, -0.38), paint=SLATE) for Y in (-0.36, -1.3)]; PALEM = P('#c8bc98', '#e4dab8', 0.9, 0.1)
    for s in (-1, 1):
        X = s * 0.08
        if what == 'mug': k.box((0.05, 0.28, 0.34), (X, -0.83, -0.14), paint=PALEM); k.box((0.05, 0.12, 0.18), (X, -1.02, -0.08), paint=PALEM)
        elif what == 'swords': [k.box((0.05, 0.08, 0.62), (X, -0.83 - q * 0.02, -0.27), rot=(q * 42, 0, 0), paint=PALEM) for q in (-1, 1)] if False else [k.tube([(X, -0.83 - q * 0.22, -0.2), (X, -0.83 + q * 0.22, 0.28)], 0.04, PALEM, n=4) for q in (-1, 1)]
        elif what == 'coins': [k.box((0.05, 0.15, 0.12 + 0.12 * j), (X, -0.62 - 0.2 * j, -0.2), paint=GO) for j in range(3)]
        else: k.ball(0.2, (X, -0.83, 0.03), scale=(0.3, 1, 1.15), paint=PALEM, sub=1); k.ball(0.12, (X * 1.3, -0.83, -0.05), scale=(0.4, 1, 0.8), paint=TIMBER_D, sub=1)
    k.at(m, x, y, z, turn)
def chimney(k, x, y, z0, z1, w=0.75, st=None):
    s = st or RUBBLE; n = max(2, round((z1 - z0) / 0.4)); [k.box((w - 0.03 * (i % 2), w - 0.03 * (i % 2), (z1 - z0) / n * 0.97), (x, y, z0 + (z1 - z0) * i / n), paint=s.tones[i % 3]) for i in range(n)]; k.box((w + 0.26, w + 0.26, 0.2), (x, y, z1), paint=ST.trim); [k.cyl(0.13, 0.11, 0.26, (x + q * w * 0.24, y, z1 + 0.2), n=7, paint=BRICK.tones[0]) for q in (-1, 1)]
def cone(k, x, y, z, r, h, tiles, rows=4, n=9):
    """A round tower's pointed cap of tiles, its brim flared."""
    k.hip(r * 2, r * 2, z, h, tiles, at=(x, y), rows=rows, curve=0.12, over=0.22, n=n); k.ball(0.13, (x, y, z + h + 0.05), paint=GO, sub=1)
def round_tower(k, x, y, r, h, rows=6, n=10, z=0, teeth=8, flare=1.2, st=None):
    k.st = st or ST; k.drum(r * 1.08, r, z, z + h * 0.78, rows, n=n, at=(x, y)); k.lathe([(r, z + h * 0.76), (r * flare, z + h * 0.92), (r * flare, z + h), (r * 0.9, z + h)], (x, y, 0), 16, k.st.trim); k.disc(r * 1.05, (x, y, z + h - 0.02), n=14, paint=k.st.foot)
    if teeth: k.merlons(r * flare, z + h - 0.03, teeth, (x, y), h=0.85 if r > 1.6 else 0.5, thick=0.5 if r > 1.6 else 0.3)
def flag(k, x, y, z0, z1, w=0.9):
    """The lion's blue banner."""
    k.box((w + 0.25, 0.16, 0.12), (x, y, z1), paint=TIMBER_D); k.prism([(x - w / 2, z1), (x + w / 2, z1), (x + w / 2, z0 + 0.35), (x, z0), (x - w / 2, z0 + 0.35)], y - 0.1, y - 0.03, BLUE); c = (z0 + z1) / 2 + 0.12; k.star(x, y - 0.1, c, w * 0.32, GO, 8, 0.05); k.ball(w * 0.17, (x, y - 0.14, c), scale=(1, 0.4, 1.1), paint=GO, sub=1)
def crenels(k, w, d, z, x=0, y=0, h=0.55, step=0.95, st=None):
    s = st or ST
    for a, b, L in ((0, -d / 2, w), (0, d / 2, w), (-w / 2, 0, d), (w / 2, 0, d)):
        n = max(2, round(L / step)); [k.box((L / n * 0.6, 0.36, h) if a == 0 else (0.36, L / n * 0.6, h), (x + a + (0 if a else (i + 0.5) * L / n - L / 2), y + b + (0 if a == 0 else (i + 0.5) * L / n - L / 2), z), paint=s.tones[i % 3], taper=1.06) for i in range(n)]
def ivy(k, x, y, z, w, h, n=9): [k.ball(k.r.uniform(0.22, 0.4), (x + k.r.uniform(-w, w) / 2, y - 0.03, z + k.r.uniform(0, h)), scale=(1, 0.32, 1), paint=IVY, sub=1, jitter=0.08) for _ in range(n)]
def tree(k, x, y, h=3.0, r=1.0, z=0): k.tube([(x, y, z), (x + 0.05, y, z + h * 0.6)], [0.2, 0.13], BEAM, n=6); [k.ball(r * s, (x + a * r, y + b * r, z + h * 0.72 + c * r), scale=(1, 1, 0.85), paint=OAK, sub=2, jitter=0.07) for a, b, c, s in ((0, 0, 0.45, 0.85), (0.6, 0.1, 0, 0.65), (-0.6, 0.15, 0.02, 0.65), (0.05, -0.55, -0.05, 0.62))]

# ---- the great buildings ----
def cathedral(n):
    """The Cathedral of Light: pale stone under three tall spires, blue lancets three by three, a wide stair with its blue carpet."""
    k = Cap(n, 11, CATH); T = CATH; k.house(13.6, 6.4, 0, 5.0, 6, at=(0, 1.4), nw=11, nd=5); ridge(k, 13.4, 6.2, 5.0, 2.0, GOLD_R, y=1.4, rows=4, over=0.25); k.box((14.2, 7.0, 0.7), (0, 1.4, 0), paint=T.foot, taper=0.98)
    def spire(x, y, w, h0, h, base=2.6):
        k.house(w * 0.96, w * 0.96, 0, h0, 8, at=(x, y), nw=4, nd=4, corners=False)
        for q in (-1, 1): # (its sloped flanks, a gilded cap where each dies into the wall, a pinnacle at its foot)
            k.prism([(x + q * w * 0.46, 0), (x + q * (w * 0.46 + 0.85), 0), (x + q * (w * 0.46 + 0.8), h0 * 0.42), (x + q * w * 0.46, h0 * 0.95)], y - w * 0.62, y - w * 0.62 + 0.62, T.tones[1]); k.prism([(x + q * (w * 0.46 + 0.95), h0 * 0.40), (x + q * (w * 0.46 + 0.95), h0 * 0.47), (x + q * w * 0.44, h0 * 1.0), (x + q * w * 0.44, h0 * 0.93)], y - w * 0.65, y - w * 0.65 + 0.7, T.trim)
            k.cyl(0.17, 0.0, 1.9, (x + q * (w * 0.46 + 0.72), y - w * 0.57, h0 * 0.44), n=6, paint=T.trim); k.box((0.42, 0.42, 0.3), (x + q * (w * 0.46 + 0.72), y - w * 0.57, h0 * 0.4), paint=GOLD_R.rows[0])
        [k.box((0.34, 0.34, h0 + 0.3), (x + sx * w / 2 * 0.98, y + sy * w / 2 * 0.98, 0), paint=T.trim, taper=0.8) for sx in (-1, 1) for sy in (-1, 1)]
        k.box((w + 0.35, w + 0.35, 0.25), (x, y, h0 - 0.05), paint=T.trim); k.box((w * 0.86, w * 0.86, base), (x, y, h0 + 0.2), paint=T.tones[2], taper=0.74); lancet(k, x, y - w * 0.4, h0 + 0.35, 0.5, 1.7); z = h0 + base + 0.1; k.box((w * 0.8, w * 0.8, 0.2), (x, y, z), paint=T.trim)
        for sx in (-1, 1):
            for sy in (-1, 1): k.cyl(0.17, 0.0, 1.9, (x + sx * w * 0.42, y + sy * w * 0.42, h0 + 0.3), n=5, paint=T.trim); k.cyl(0.13, 0.0, 1.2, (x + sx * w * 0.33, y + sy * w * 0.33, z), n=5, paint=T.trim)
        k.cyl(w * 0.42, w * 0.3, 0.7, (x, y, z + 0.1), n=8, paint=GOLD_R.rows[0]); k.cyl(w * 0.3, 0.03, h, (x, y, z + 0.15), n=8, paint=T.tones[1]); [k.cyl(w * 0.3 * (1 - q) + 0.05, w * 0.3 * (1 - q - 0.05) + 0.05, 0.14, (x, y, z + 0.15 + h * q), n=8, paint=T.trim) for q in (0.2, 0.45, 0.68)]; k.ball(0.1, (x, y, z + h + 0.15), paint=GO, sub=1)
    spire(0, -1.4, 3.6, 6.0, 5.8, 3.0); spire(-5.2, -1.5, 3.1, 5.0, 4.6); spire(5.2, -1.5, 3.1, 5.0, 4.6)
    for s in (-1, 1):
        for j in (-0.8, 0, 0.8): lancet(k, s * 5.2 + j, -3.1, 1.15, 0.52, 3.0 + 0.5 * (j == 0))
        lancet(k, s * 2.65, -1.85, 1.2, 0.5, 2.6); k.box((0.75, 1.3, 4.4), (s * 7.2, -1.6, 0), paint=T.tones[1], taper=0.55); k.box((0.6, 1.4, 3.6), (s * 3.4, -2.6, 0), paint=T.trim, taper=0.5); k.cyl(0.22, 0, 1.7, (s * 7.15, -1.55, 4.3), n=6, paint=GOLD_R.rows[0]); k.cyl(0.2, 0, 1.5, (s * 3.4, -2.6, 3.5), n=6, paint=T.trim)
    k.hole(-3.62, 1.5, 3.1, 0, 0.75, 0.6, VOID, 0.6); k.arch(-3.95, -3.2, 1.5, 3.1, 0.42, T.trim, 0, 0.75, 0.6); k.arch(-4.08, -3.9, 1.5, 3.1, 0.16, T.foot, 0, 0.75, 0.6)
    k.prism([(-1.5, 3.95), (1.5, 3.95), (0, 5.7)], -3.9, -3.1, T.tones[2]); k.star(0, -3.9, 4.55, 0.42, GO, 8); k.cyl(0.12, 0, 0.9, (0, -3.5, 5.6), n=5, paint=T.trim)
    for i in range(5): k.box((8.6 - i * 0.5, 0.52, 0.76 - i * 0.15), (0, -3.95 - i * 0.44, 0), paint=T.tones[i % 2])
    k.mesh([(-0.85, -3.6, 0.8), (0.85, -3.6, 0.8), (0.85, -6.2, 0.1), (-0.85, -6.2, 0.1)], [[0, 1, 2, 3]], BLUE); [k.mesh([(s * 0.85 - 0.1, -3.6, 0.83), (s * 0.85 + 0.1, -3.6, 0.83), (s * 0.85 + 0.1, -6.2, 0.13), (s * 0.85 - 0.1, -6.2, 0.13)], [[0, 1, 2, 3]], GO) for s in (-1, 1)]
    for s in (-1, 1): k.box((0.7, 2.6, 0.95), (s * 4.7, -4.8, 0), paint=T.trim); k.box((0.85, 0.85, 1.2), (s * 4.7, -6.0, 0), paint=T.foot)
    return k
def keep(n):
    """Stormwind Keep: the arched gate and its portcullis between two vast drums, blue-capped turrets over it, the king's tower behind."""
    k = Cap(n, 12, ST); [round_tower(k, s * 6.9, -0.4, 2.9, 7.4, 9, 14, teeth=9) for s in (-1, 1)]
    k.st = ST; k.house(9.4, 3.4, 0, 5.8, 7, at=(0, 0.6), nw=8, nd=3, corners=False); crenels(k, 9.0, 3.2, 5.8, 0, 0.6, 0.75)
    k.box((4.6, 1.2, 5.0), (0, -1.3, 0), paint=ST.tones[1]); k.hole(-1.98, 2.5, 3.7, 0, 0, 0, VOID, 0.5); k.arch(-2.25, -1.6, 2.5, 3.7, 0.5, ST.trim); k.arch(-2.35, -2.1, 2.5, 3.7, 0.2, ST.foot); k.box((5.0, 1.5, 0.3), (0, -1.3, 4.9), paint=ST.trim)
    [k.box((0.1, 0.1, 3.5), (-1.0 + i * 0.4, -2.05, 1.25), paint=IRON) for i in range(6)]; [k.box((2.5, 0.12, 0.1), (0, -2.05, z), paint=IRON) for z in (1.6, 2.3, 3.0)]
    for s in (-1, 1): k.cyl(0.62, 0.62, 1.9, (s * 1.85, -1.5, 5.1), n=10, paint=ST.tones[0]); k.box((0.16, 0.1, 0.6), (s * 1.85, -2.12, 5.8), paint=VOID); cone(k, s * 1.85, -1.5, 7.0, 0.66, 1.7, BLUE_R, 3, 8); flag(k, s * 6.9, -3.42, 2.0, 5.2, 1.35); flag(k, s * 3.4, -1.16, 2.2, 4.6, 0.9)
    k.house(8.0, 3.4, 0, 7.4, 8, at=(0, 4.0), nw=7, nd=3, corners=False); gable(k, 5.0, 3.6, 7.4, 1.9, BLUE_R, 0, 4.0, rows=4, ends=ST.tones[0]); round_tower(k, 0, 5.2, 1.9, 12.4, 10, 10, teeth=0, flare=1.3); k.st = ST; k.cyl(2.3, 2.3, 1.3, (0, 5.2, 12.3), n=12, paint=ST.tones[2]); [k.box((0.3, 0.2, 0.7), (math.sin(a) * 2.28, 5.2 - math.cos(a) * 2.28, 12.6), rot=(0, 0, math.degrees(a)), paint=VOID) for a in (-0.8, 0, 0.8)]; cone(k, 0, 5.2, 13.6, 2.35, 3.0, BLUE_R, 5, 12); k.tube([(0, 5.2, 16.5), (0, 5.2, 17.9)], 0.05, IRON, n=4); k.prism([(0, 17.8), (1.1, 17.6), (0, 17.2)], 5.18, 5.24, BLUE)
    [(round_tower(k, s * 4.3, 4.4, 1.15, 9.0, 7, 8, teeth=0), cone(k, s * 4.3, 4.4, 9.0, 1.35, 2.0, BLUE_R, 4, 9)) for s in (-1, 1)]
    [(k.box((1.7, 1.5, 0.4), (s * 3.5, -3.3, 0), paint=ST.trim), tree(k, s * 3.5, -3.3, 3.0, 0.95, 0.3)) for s in (-1, 1)]; [k.box((3.6 - i * 0.3, 0.45, 0.32 - i * 0.1), (0, -2.55 - i * 0.42, 0), paint=ST.tones[i % 2]) for i in range(3)]
    return k
def stockade(n):
    """The Stockade: a squat many-sided block with corner turrets, out in the canal, a flared square tower standing on it."""
    k = Cap(n, 13, ST); k.lathe([(6.6, -1.7), (6.5, -0.1), (6.3, 0.03), (0.1, 0.03)], (0, 0.9, 0), 8, ST.foot); k.drum(6.65, 6.6, -1.5, -0.15, 2, n=24, at=(0, 0.9), core=False)
    k.drum(5.0, 4.8, 0, 3.7, 5, n=24, at=(0, 1.2)); k.lathe([(4.8, 3.6), (5.15, 3.95), (5.15, 4.15), (4.0, 4.15)], (0, 1.2, 0), 24, ST.trim); k.disc(4.9, (0, 1.2, 4.12), n=24, paint=P('#8a7a66')); k.merlons(5.15, 4.1, 18, (0, 1.2), h=0.7, thick=0.45)
    for a in (30, 150, 210, 330): round_tower(k, math.cos(math.radians(a)) * 4.7, 1.2 + math.sin(math.radians(a)) * 4.7, 1.15, 4.9, 5, 8, teeth=6)
    k.st = ST; k.house(4.6, 4.2, 4.1, 5.6, 2, at=(0, 1.6), nw=4, nd=4, corners=False); crenels(k, 4.5, 4.1, 5.6, 0, 1.6, 0.4)
    k.box((3.0, 3.0, 3.6), (0, 1.6, 5.4), paint=ST.tones[0], taper=1.22); [k.box((0.55, 0.55, 4.0), (sx * 1.62, 1.6 + sy * 1.62, 5.4), rot=(-sy * 5, sx * 5, 0), paint=ST.trim) for sx in (-1, 1) for sy in (-1, 1)]; crenels(k, 3.7, 3.7, 9.0, 0, 1.6, 0.6); [k.box((0.22, 0.1, 0.9), (x, -0.12, 6.8), paint=VOID) for x in (-0.6, 0.6)]
    k.box((3.2, 1.2, 3.2), (0, -3.5, 0), paint=ST.tones[2], taper=0.92); k.round_door(-4.08, 1.35, 2.3, 0.05, 0, wood=False); [k.box((0.07, 0.08, 1.9), (-0.45 + i * 0.3, -4.2, 0.1), paint=IRON) for i in range(4)]; k.box((3.4, 1.3, 0.25), (0, -3.5, 3.1), paint=ST.trim); [leaded(k, s * 2.9, -3.0, 1.9, 0.5, 0.7) for s in (-1, 1)]; [flag(k, s * 1.15, -4.12, 1.0, 2.7, 0.5) for s in (-1, 1)]
    [tree(k, s * 4.6, -3.0, 3.2, 0.95) for s in (-1, 1)]; k.crates([(2.7, -4.2, 0.6, 15)]); return k
def gate_(n):
    """The way in from the Valley of Heroes: an arch between two great drums, a pair of blue-capped turrets over it."""
    k = Cap(n, 14, ST); [round_tower(k, s * 7.3, 0, 2.2, 6.6, 8, 12, teeth=8) for s in (-1, 1)]; k.st = ST
    k.arch(-1.1, 1.1, 6.6, 4.6, 1.0, ST.tones[1], point=0.0, n=12); k.arch(-1.28, -1.0, 6.6, 4.6, 0.5, ST.trim, n=12); k.arch(1.0, 1.28, 6.6, 4.6, 0.5, ST.trim, n=12); k.box((9.6, 2.2, 1.0), (0, 0, 5.0), paint=ST.tones[0]); k.box((9.8, 2.5, 0.25), (0, 0, 6.0), paint=ST.trim); crenels(k, 9.4, 2.2, 6.2, 0, 0, 0.7); [k.box((1.4, 2.0, 5.1), (s * 4.7, 0, 0), paint=ST.tones[2]) for s in (-1, 1)]
    for s in (-1, 1): k.cyl(0.6, 0.6, 1.9, (s * 2.4, -0.7, 5.8), n=10, paint=ST.tones[0]); cone(k, s * 2.4, -0.7, 7.7, 0.66, 1.6, BLUE_R, 3, 8); flag(k, s * 7.3, -2.32, 1.6, 4.6, 1.15)
    k.ball(0.45, (0, -1.35, 5.45), scale=(1, 0.5, 1.1), paint=GO, sub=2); k.star(0, -1.2, 5.45, 0.75, GO, 9); return k

# ---- the Valley of Heroes ----
# (Each hero's own body, face and armour from the game, stood as WoW's statue is by scripts/statues.mjs, and carved here: WoW's blue-grey stone, light and dark as their gear is, its gilding kept.)
CARVED = [P('#5e646f', '#757b87', 0.55, 0.2, var='#565c69'), P('#737985', '#8e949f', 0.55, 0.2, var='#6a707d'), P('#888e9a', '#a4aab4', 0.55, 0.2, var='#7e8490')]; GILT = P('#a88430', '#d4ae50', 0.65, 0.2)
def carve(k, who, tall, tris=5200, stretch=1.12, plain=0.0):
    """The figure of `who`, `tall` m high; gives back where their hands and head are."""
    import json, colorsys, bpy; from mathutils.bvhtree import BVHTree
    d = json.load(open(os.path.join(os.environ.get('STATUES', '/tmp/statues'), who + '.json'))); s = tall / d['tall']; to = lambda p: Vector((p[0] * s, -p[2] * s, p[1] * s * stretch))
    at, paint = d['at'], d['paint']; n = len(paint) // 3; co = [to(at[i * 3:i * 3 + 3]) for i in range(n * 3)]; low = min(v.z for v in co); co = [v - Vector((0, 0, low)) for v in co]
    neck = to(d['head']).z - low - plain; tree = BVHTree.FromPolygons(co, [(i * 3, i * 3 + 1, i * 3 + 2) for i in range(n)]); rays = [Vector(r).normalized() for r in ((0, -1, 0.3), (0, 1, 0.3), (1, 0, 0.3), (-1, 0, 0.3), (0, 0, 1), (0.7, -0.7, 0.8), (-0.7, -0.7, 0.8), (0.7, 0.7, 0.6), (-0.7, 0.7, 0.6), (0, -0.7, -0.5))]
    bm = bmesh.new(); vs = {}
    def vert(v): q = (round(v.x, 3), round(v.y, 3), round(v.z, 3)); vs[q] = vs.get(q) or bm.verts.new(q); return vs[q]
    for i in range(n):
        a, b, c = co[i * 3:i * 3 + 3]; nor = (b - a).cross(c - a)
        if nor.length < 1e-7: continue
        nor.normalize(); m = (a + b + c) / 3; seen = [r.dot(nor) for r in rays if abs(r.dot(nor)) > 0.05 and tree.ray_cast(m + nor * math.copysign(0.012 * s, r.dot(nor)), r)[0] is None]
        if not seen: continue # (what's under the armour)
        if max(seen) < 0: b, c = c, b # (cloth drawn from its back)
        h, sat, val = colorsys.rgb_to_hsv(*[x / 255 for x in paint[i * 3:i * 3 + 3]]); lum = 0.3 * paint[i * 3] + 0.59 * paint[i * 3 + 1] + 0.11 * paint[i * 3 + 2]
        try: f = bm.faces.new([vert(a), vert(b), vert(c)])
        except ValueError: continue
        f.material_index = 3 if m.z < neck and 0.09 < h < 0.17 and sat > 0.42 and val > 0.5 else 0 if lum < 55 else 1 if lum < 125 else 2
    me = bpy.data.meshes.new('carved'); [me.materials.append(bpy.data.materials.new(f'c{i}')) for i in range(4)]; bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('carved', me); bpy.context.scene.collection.objects.link(o)
    q = o.modifiers.new('d', 'DECIMATE'); q.ratio = min(1, tris / max(1, len(me.polygons))); got = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    for c in range(4):
        part = bmesh.new(); part.from_mesh(got); bmesh.ops.delete(part, geom=[f for f in part.faces if f.material_index != c], context='FACES'); [setattr(f, 'material_index', 0) for f in part.faces]
        if part.faces: k._add(part, GILT if c == 3 else CARVED[c])
    bpy.data.objects.remove(o); return [to(h) - Vector((0, 0, low)) for h in d['hands']], to(d['head']) - Vector((0, 0, low))
def sword(k, a, b, w=0.2, guard=0.9, face=(1, 0, 0)):
    """A great sword from its pommel at a to its point at b, its flat turned to `face`'s side."""
    a, b = Vector(a), Vector(b); L = (b - a).length; d = (b - a).normalized(); s = Vector(face); s = (s - d * s.dot(d)).normalized(); f = d.cross(s); g = a + d * L * 0.24
    k.tube([tuple(a), tuple(g)], w * 0.42, CARVED[0], n=8); [k.tube([tuple(a + d * L * q), tuple(a + d * L * (q + 0.018))], w * 0.5, GILT, n=8) for q in (0.05, 0.11, 0.17)]; k.ball(w * 0.62, tuple(a), paint=GILT, sub=2)
    k.fin([tuple(g - s * guard / 2 - d * 0.12), tuple(g), tuple(g + s * guard / 2 - d * 0.12)], [w * 0.5, w * 0.95, w * 0.5], [w * 0.5, w * 0.6, w * 0.5], GILT)
    def slab(p, w0, w1, t, paint): v = [tuple(p[i // 4] + s * (w0 if i < 4 else w1) * (1 if i % 4 in (0, 3) else -1) + f * t * (1 if i % 4 < 2 else -1)) for i in range(8)]; k.mesh(v, [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], paint)
    e = a + d * L * 0.93; slab((g, e), w, w * 0.8, w * 0.2, CARVED[2]); slab((e, b), w * 0.8, w * 0.04, w * 0.2, CARVED[2]); slab((g, a + d * L * 0.8), w * 0.24, w * 0.16, w * 0.28, CARVED[0])
def plinth(k, r=1.88, h=1.5):
    """WoW's: eight-sided, of great rough blocks, wider at its foot."""
    k.st = ST; k.drum(r * 1.12, r * 1.0, -1.6, h - 0.15, 3, n=8); k.lathe([(r * 1.0, h - 0.2), (r * 1.07, h - 0.08), (r * 1.05, h + 0.06), (r * 0.96, h + 0.12), (0.05, h + 0.12)], (0, 0, 0), 8, ST.trim); k.disc(r * 0.6, (0, 0, h + 0.13), n=8, paint=ST.tones[1]); k.box((0.95, 0.14, 0.42), (0, -r * 1.12, h * 0.38), paint=GILT); return h + 0.12
def turalyon(n):
    """High General Turalyon at the head of the valley: his head bowed, his sword's hilt held up at his breast, his book in the crook of his arm."""
    k = Cap(n, 15, ST); Z = plinth(k, 2.1, 1.3); m = k.mark(); (l, r), h = carve(k, 'turalyon', 5.6)
    sword(k, r + Vector((0.0, -0.3, 0.5)), r + Vector((0.12, -0.35, -3.0)), 0.18, 0.95); b = k.mark(); k.box((0.95, 0.34, 1.2), (0, 0, -0.6), paint=CARVED[0], bevel=0.04); k.box((0.85, 0.26, 1.1), (0.09, 0, -0.55), paint=CARVED[2]); k.star(0, -0.18, 0, 0.26, GILT, 8, 0.06); k.group(b, rot=(0, 18, 10)); k.group(b, loc=tuple(l + Vector((0.1, -0.16, 0.05))))
    [k.tube([(h.x + q * 0.42, h.y + 0.12, h.z + 0.75), (h.x + q * 0.56, h.y + 0.08, h.z + 0.3), (h.x + q * 0.5, h.y - 0.02, h.z - 0.18)], [0.18, 0.2, 0.06], CARVED[0], n=8, flat=(0.7, 1)) for q in (-1, 1)]; k.group(m, loc=(0, 0, Z)); return k
def khadgar(n):
    """Khadgar: hooded, his beard to his belt, a tall staff planted at arm's length."""
    k = Cap(n, 16, ST); Z = plinth(k); m = k.mark(); (l, r), h = carve(k, 'khadgar', 5.4)
    a, b = Vector((l.x + 0.15, l.y - 0.45, 0.02)), Vector((l.x - 0.05, l.y + 0.12, l.z + 2.0)); d = b - a; k.tube([tuple(a), tuple(a + d * 0.5), tuple(b)], [0.1, 0.12, 0.13], CARVED[0], n=8); [k.tube([tuple(a + d * q), tuple(a + d * (q + 0.02))], 0.18, GILT, n=8) for q in (0.2, 0.36, 0.5, 0.74, 0.86)]
    k.tube([tuple(b), tuple(b + Vector((0.05, 0, 0.35))), tuple(b + Vector((-0.25, 0, 0.75))), tuple(b + Vector((-0.6, 0, 0.6)))], [0.17, 0.28, 0.22, 0.06], CARVED[1], n=8); k.ball(0.24, tuple(b + Vector((-0.1, -0.1, 0.35))), paint=GILT, sub=2)
    y = h.y - 0.5; k.tube([(h.x, y + 0.1, h.z + 0.18), (h.x, y - 0.16, h.z - 0.35), (h.x, y - 0.12, h.z - 1.0), (h.x, y - 0.05, h.z - 1.7)], [0.34, 0.4, 0.27, 0.04], CARVED[2], n=9, flat=(1, 0.55)); [k.tube([(h.x + q * 0.12, y - 0.18, h.z + 0.1), (h.x + q * 0.2, y - 0.38, h.z - 0.4), (h.x + q * 0.1, y - 0.28, h.z - 1.35)], [0.07, 0.09, 0.02], CARVED[1], n=6) for q in (-1, 0, 1)]
    k.group(m, loc=(0, 0, Z)); return k
def danath(n):
    """Danath Trollbane: bald and square, a fist at his hip, his great sword across his back."""
    k = Cap(n, 17, ST); Z = plinth(k); m = k.mark(); (l, r), h = carve(k, 'danath', 5.5); k.ball(0.5, (h.x, h.y + 0.02, h.z + 0.55), scale=(0.86, 0.98, 0.82), paint=CARVED[2], sub=3); k.tube([(h.x, h.y - 0.36, h.z + 0.12), (h.x, h.y - 0.46, h.z - 0.12), (h.x, h.y - 0.4, h.z - 0.42)], [0.2, 0.2, 0.04], CARVED[0], n=8)
    sword(k, (h.x - 1.25, h.y + 0.75, h.z + 1.15), (h.x + 1.0, h.y + 0.95, h.z - 3.0), 0.24, 1.15); k.tube([(h.x - 0.9, h.y + 0.5, h.z - 0.35), (h.x, h.y - 0.62, h.z - 1.1), (h.x + 0.8, h.y + 0.3, h.z - 1.75)], 0.11, CARVED[0], n=6); k.group(m, loc=(0, 0, Z)); return k
def alleria(n):
    """Alleria Windrunner: astride, her bow held low, a hawk alighting on her other hand."""
    k = Cap(n, 18, ST); Z = plinth(k); m = k.mark(); (l, r), h = carve(k, 'alleria', 5.3, tris=6200, stretch=1.2, plain=0.9)
    bow = k.mark(); k.tube([(-0.55, 0, -1.9), (0.05, 0, -1.5), (0.3, 0, -0.85), (0, 0, -0.3), (0, 0, 0.3), (0.3, 0, 0.85), (0.05, 0, 1.5), (-0.55, 0, 1.9)], [0.04, 0.11, 0.15, 0.13, 0.13, 0.15, 0.11, 0.04], CARVED[0], n=8); [k.tube([(0, 0, q), (0.02, 0, q + 0.12)], 0.18, GILT, n=8) for q in (-0.42, 0.3)]; k.group(bow, rot=(18, 62, 0)); k.group(bow, loc=tuple(l + Vector((0.05, -0.1, 0))))
    x, y, z = r + Vector((0, -0.05, 0.62)); k.ball(0.36, (x, y, z), scale=(0.8, 1.0, 1.35), rot=(18, 0, 0), paint=CARVED[2], sub=2); k.ball(0.22, (x, y - 0.18, z + 0.55), scale=(0.95, 1.1, 1), paint=CARVED[2], sub=2); k.cyl(0.08, 0, 0.24, (x, y - 0.38, z + 0.53), rot=(110, 0, 0), n=6, paint=GILT); k.fin([(x, y + 0.25, z - 0.35), (x, y + 0.6, z - 1.0)], [0.2, 0.32], [0.08, 0.04], CARVED[1])
    for q in (-1, 1):
        for j in range(7): u = j / 6; k.fin([(x + q * (0.25 + 0.55 * u), y + 0.1, z + 0.35 + 0.22 * u), (x + q * (0.5 + 1.0 * u), y + 0.16, z - 0.35 + 0.65 * u), (x + q * (0.6 + 1.45 * u), y + 0.22, z - 1.0 + 1.45 * u)], [0.16, 0.17, 0.04], [0.05, 0.04, 0.02], CARVED[2] if j % 2 else CARVED[1])
        k.tube([(x + q * 0.18, y + 0.05, z + 0.2), (x + q * 0.65, y + 0.08, z + 0.62), (x + q * 1.35, y + 0.14, z + 0.62)], [0.17, 0.15, 0.05], CARVED[2], n=7)
    k.group(m, loc=(0, 0, Z)); return k
def kurdran(n):
    """Kurdran Wildhammer: feet planted wide, his beard to his belt, his stormhammer swung up over his head."""
    k = Cap(n, 19, ST); Z = plinth(k); m = k.mark(); (l, r), h = carve(k, 'kurdran', 5.0)
    d = Vector((-0.42, -0.12, 0.9)).normalized(); a, b = l - d * 0.75, l + d * 1.7; k.tube([tuple(a), tuple(b)], 0.13, CARVED[0], n=8); k.ball(0.2, tuple(a), paint=GILT, sub=2); [k.tube([tuple(l + d * q), tuple(l + d * (q + 0.07))], 0.18, GILT, n=8) for q in (-0.45, 0.45, 1.0)]
    g = k.mark(); k.box((1.75, 0.95, 0.95), (0, 0, -0.475), paint=CARVED[1], bevel=0.1); [k.box((0.2, 1.08, 1.08), (q * 0.76, 0, -0.54), paint=CARVED[0], bevel=0.04) for q in (-1, 1)]; k.star(0, -0.5, 0, 0.36, GILT, 6, 0.08); k.star(0, 0.5, 0, 0.36, GILT, 6, 0.08); k.group(g, rot=(0, -25, 0)); k.group(g, loc=tuple(b)); k.group(m, loc=(0, 0, Z)); return k

# ---- the Trade District ----
def bank(n):
    """The Stormwind Counting House: white stone, a great stair up between square columns to a porch under a bowed blue roof."""
    k = Cap(n, 21, ST); k.house(7.8, 3.6, 0, 4.6, 5, at=(0, 1.6), nw=7, nd=3); crenels(k, 7.7, 3.5, 4.6, 0, 1.6, 0.6); k.box((8.2, 4.0, 0.6), (0, 1.6, 0), paint=ST.foot, taper=0.97); k.box((8.1, 3.9, 0.22), (0, 1.6, 4.4), paint=ST.trim); k.house(3.8, 2.4, 4.6, 6.4, 2, at=(-1.2, 2.0), nw=3, nd=2, corners=False); crenels(k, 3.7, 2.3, 6.4, -1.2, 2.0, 0.5)
    [k.box((0.55, 0.55, 2.3), (x, -1.35, 0.9), paint=ST.trim, taper=0.85) for x in (-1.9, -0.75, 0.75, 1.9)]; k.box((4.8, 1.5, 0.9), (0, -0.9, 0), paint=ST.tones[1]); k.box((4.9, 1.6, 0.35), (0, -0.9, 3.15), paint=ST.trim); k.box((3.4, 0.2, 2.2), (0, -0.2, 0.9), paint=VOID)
    for i in range(11): a = math.pi * (0.14 + 0.72 * (i + 0.5) / 11); X, Z = -math.cos(a) * 3.0, 1.75 + math.sin(a) * 2.6; m = k.mark(); k.box((0.62, 2.1, 0.15), (0, 0, 0), paint=BLUE_R.rows[i % 2]); k.group(m, rot=(0, math.degrees(a) - 90, 0)); k.group(m, loc=(X, -1.05, Z))
    k.prism([(-math.cos(math.pi * (0.14 + 0.72 * i / 10)) * 2.85, 1.7 + math.sin(math.pi * (0.14 + 0.72 * i / 10)) * 2.45) for i in range(11)], -1.7, -1.5, ST.tones[2]); leaded(k, 0, -1.75, 3.62, 0.9, 0.42)
    for i in range(5): k.box((3.9, 0.42, 0.9 - i * 0.18), (0, -1.75 - i * 0.36, 0), paint=ST.trim if i % 2 else ST.tones[2])
    for s in (-1, 1): k.mesh([(s * 2.15 - 0.24, -1.6, 0), (s * 2.15 + 0.24, -1.6, 0), (s * 2.15 + 0.24, -3.7, 0), (s * 2.15 - 0.24, -3.7, 0), (s * 2.15 - 0.24, -1.6, 1.35), (s * 2.15 + 0.24, -1.6, 1.35), (s * 2.15 + 0.24, -3.7, 0.5), (s * 2.15 - 0.24, -3.7, 0.5)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], ST.trim); leaded(k, s * 3.1, -0.24, 1.7, 0.7, 0.8); leaded(k, s * 3.1, -0.24, 3.2, 0.55, 0.6)
    signboard(k, 3.4, -0.2, 2.6, 'coins'); return k
def inn(k, tiles, wall=PLASTER, sign='mug', w=7.2, st=None):
    """A tall timbered house, its great round gable to the street, blue-hooded porch and lean-to beside it."""
    k.st = st or RUBBLE; k.house(w, 3.6, 0, 0.75, 1, at=(0, 0.8), nw=7, nd=3, corners=False); frame(k, w - 0.1, 3.5, 0.7, 1.95, 0, 0.8, wins=(-w * 0.33,), wall=wall, n=4, wide=1.3, tall=0.95); corbelled(k, w, -1.05, 2.9, n=6); frame(k, w * 0.62, 3.9, 2.7, 1.8, -w * 0.14, 0.75, wins=(-w * 0.3, -w * 0.02), wall=wall, n=3, wide=0.85, tall=1.0); frame(k, w * 0.4, 3.2, 2.7, 1.3, w * 0.3, 0.95, wins=(w * 0.32,), wall=wall, n=2)
    gable(k, w * 0.62, 4.0, 4.45, 2.4, tiles, -w * 0.14, 0.75, rows=6, bow=0.5, ends=wall, over=0.4); leaded(k, -w * 0.14, -1.5, 4.95, 0.95, 0.85); ridge(k, w * 0.42, 3.2, 3.95, 1.5, tiles, w * 0.31, 0.95, rows=4, over=0.3, ends=wall); porch(k, w * 0.12, -1.35, tiles); pent(k, -w * 0.31, -0.98, w * 0.36, 2.62, tiles, 0.7); pent(k, w * 0.4, -0.98, w * 0.24, 2.62, tiles, 0.7); leaded(k, w * 0.4, -0.98, 1.15, 0.8, 0.8); chimney(k, w * 0.42, 2.0, 3.6, 6.2); signboard(k, w * 0.32, -1.0, 2.75, sign); return k
def home_rose(n):
    """The Gilded Rose."""
    k = inn(Cap(n, 22, ST), BLUE_R); k.pot(-3.3, -1.5, 0.35, 0.5, BRICK.tones[0], HEDGE); k.pot(2.9, -1.6, 0.35, 0.5, BRICK.tones[0], HEDGE); return k
def blacksmith(n):
    """Weller's Arsenal: rubble below and timber above, blue tiles, racks of arms and the anvil before it."""
    k = Cap(n, 23, RUBBLE); k.house(5.8, 3.2, 0, 2.3, 3, at=(0, 1.0), nw=5, nd=3); corbelled(k, 5.8, -0.75, 2.45, n=5); frame(k, 6.0, 3.5, 2.3, 1.6, 0, 1.0, wins=(-1.0, 1.0), n=3); ridge(k, 6.0, 3.5, 3.9, 1.9, BLUE_R, 0, 1.0, rows=5, ends=PLASTER, sag=0.12, over=0.4); k.round_door(-0.62, 1.25, 2.0, 0.05, -1.5, wood=False); chimney(k, 2.0, 1.9, 3.6, 6.4, 0.95); pent(k, 1.3, -0.62, 3.0, 2.25, BLUE_R, 1.3, 3); [k.box((0.16, 0.16, 1.7), (x, -1.8, 0), paint=BEAM) for x in (0.0, 2.7)]
    k.box((1.2, 0.8, 0.8), (2.0, -0.95, 0), paint=BRICK.tones[0]); k.box((0.9, 0.5, 0.06), (2.0, -0.95, 0.8), paint=COAL); k.flame(2.0, -0.95, 0.82, 0.6); k.anvil(0.7, -1.5, 1.05, 10); k.rack(-3.1, -1.3, 30); signboard(k, -2.7, -0.7, 2.5, 'swords'); return k
def market(n):
    """The auction house: a stone hall under blue tiles, three arches of it opened as counters under striped awnings."""
    k = Cap(n, 24, ST); k.house(8.6, 3.2, 0, 3.0, 4, at=(0, 1.4), nw=8, nd=3); frame(k, 6.0, 3.0, 3.0, 1.5, 0, 1.4, wins=(-1.9, 0, 1.9), n=5); ridge(k, 6.0, 3.0, 4.5, 1.8, BLUE_R, 0, 1.4, rows=5, ends=PLASTER, over=0.4); k.box((8.9, 3.5, 0.2), (0, 1.4, 2.9), paint=ST.trim); [crenels(k, 1.2, 3.0, 3.1, s * 3.65, 1.4, 0.5) for s in (-1, 1)]
    CR = P('#d4c8a8', '#e8dfc4', 0.85, 0.12)
    for x in (-2.75, 0, 2.75): k.hole(-0.28, 1.9, 2.2, x, 0.1, 0, VOID, 0.3); k.arch(-0.42, -0.15, 1.9, 2.2, 0.26, ST.trim, x, 0.1); k.awning(x, -0.35, 2.3, 2.1, 2.65, 1.45, [BLUE, CR], 6, 0.22); k.box((2.0, 0.65, 0.9), (x, -1.15, 0), paint=TIMBER); k.box((2.2, 0.85, 0.1), (x, -1.15, 0.9), paint=PLANK); k.goods(x, -1.15, 0.98, 1.8, 0.4, 6); [k.tube([(x + q * 1.1, -1.78, 0), (x + q * 1.1, -1.78, 2.12)], 0.06, BEAM, n=5) for q in (-1, 1)]
    signboard(k, 4.35, -0.3, 2.3, 'coins'); flag(k, 0, -0.2, 3.05, 4.4, 0.6) if False else None; k.crates([(-4.4, -0.7, 0.7, 12), (-4.3, -1.5, 0.5, 40)]); return k

# ---- Old Town ----
def si7(n):
    """SI:7: a round rubble tower with a timbered head under a cone of straw-gold tiles, a wing either side."""
    k = Cap(n, 25, RUBBLE); 
    for s in (-1, 1): m = k.mark(); k.st = RUBBLE; k.house(4.0, 3.0, 0, 0.8, 1, nw=4, nd=3, corners=False); frame(k, 3.9, 2.9, 0.7, 2.5, wins=(-0.65, 0.65), n=3, wide=0.45, tall=1.0); ridge(k, 3.9, 2.9, 3.2, 1.7, ORANGE_R, rows=5, ends=PLASTER, over=0.4, lift=0.2); k.at(m, s * 3.1, 1.0, 0, -s * 14)
    k.st = RUBBLE; k.drum(1.85, 1.35, 0, 4.7, 8, n=11, at=(0, -0.3)); k.box((3.0, 1.0, 0.16), (0, -2.3, 0), paint=ST.trim); k.round_door(-2.0, 1.2, 2.2, 0.1, 0, wood=False); k.box((0.4, 0.3, 1.3), (0, -1.78, 3.0), paint=ST.trim); k.box((0.2, 0.36, 1.1), (0, -1.78, 3.1), paint=WIN)
    k.corbels(1.5, 4.4, 10, (0, -0.3), paint=BEAM); k.cyl(1.7, 1.75, 1.75, (0, -0.3, 4.7), n=10, paint=PLASTER); [k.tube([(math.cos(a) * 1.75, -0.3 + math.sin(a) * 1.75, 4.65), (math.cos(a) * 1.8, -0.3 + math.sin(a) * 1.8, 6.5)], 0.12, BEAM, n=4) for a in (i * math.tau / 10 for i in range(10))]; [k.ring(1.86, z, 0.18, (0, -0.3), n=10, paint=BEAM) for z in (4.68, 6.3)]; leaded(k, 0, -2.02, 5.15, 0.55, 0.85); cone(k, 0, -0.3, 6.45, 1.85, 1.9, ORANGE_R, 5, 10); k.keg(2.6, -1.4, 0.4); k.crates([(-2.7, -1.3, 0.7, 20)]); return k
def champions(n):
    """Champions' Hall: a round keep over a timbered gallery under red tiles, two knights in stone on their swords by its stair."""
    k = Cap(n, 26, ST); round_tower(k, 0.2, 2.0, 2.9, 7.0, 8, 14, teeth=9); k.st = ST; k.house(3.0, 3.2, 0, 4.4, 5, at=(-3.3, 1.2), nw=3, nd=3); crenels(k, 2.9, 3.1, 4.4, -3.3, 1.2, 0.6); k.house(2.8, 3.0, 0, 3.6, 4, at=(3.5, 1.2), nw=3, nd=3); crenels(k, 2.7, 2.9, 3.6, 3.5, 1.2, 0.6)
    k.house(4.2, 2.0, 0, 2.7, 3, at=(0.1, -0.3), nw=4, nd=2, corners=False); k.round_door(-1.32, 1.2, 2.1, 0.45, 0.1, wood=False); k.box((5.0, 2.5, 0.25), (0.1, -0.5, 2.7), paint=BEAM); k.box((4.7, 2.2, 1.25), (0.1, -0.5, 2.9), paint=TIMBER_D); [k.box((0.34, 0.2, 0.9), (0.1 - 1.9 + i * 0.63, -1.62, 3.08), paint=WIN) for i in range(7)]; [k.box((0.16, 0.26, 1.3), (0.1 - 2.2 + i * 0.63, -1.62, 2.88), paint=BEAM) for i in range(8)]; pent(k, 0.1, -0.7, 5.2, 4.75, OLD_R, 1.4, 3); corbelled(k, 4.8, -1.6, 2.85, 0.1, 6)
    for i in range(3): k.box((2.6, 0.42, 0.45 - i * 0.15), (0.1, -1.6 - i * 0.38, 0), paint=ST.trim)
    for s in (-1, 1):
        X = 0.1 + s * 1.95; k.box((1.3, 1.2, 0.5), (X, -2.15, 0), paint=ST.foot); m = k.mark(); (l, r), h = carve(k, 'knight', 2.7, tris=2200); q = (l + r) / 2; sword(k, q + Vector((0, -0.05, 0.3)), (q.x, q.y - 0.1, 0.02), 0.1, 0.55); k.group(m, loc=(X, -2.1, 0.5)); flag(k, 0.1 + s * 3.4, -0.52, 1.5, 3.3, 0.85)
    signboard(k, -4.6, -0.3, 2.9, 'swords'); return k
def home_old(n):
    """An Old Town house: plaster and oak over rubble, a steep red roof."""
    return town_house(Cap(n, 27, RUBBLE), OLD_R)
def town_house(k, tiles, w=5.2, wall=PLASTER, sign=None):
    k.st = RUBBLE; k.house(w, 3.2, 0, 1.0, 1, at=(0, 0.6), nw=5, nd=3, corners=False); frame(k, w - 0.1, 3.1, 0.95, 1.6, 0, 0.6, wins=(w * 0.27,), n=3, wall=wall, wide=0.9); porch(k, -w * 0.22, -1.1, tiles, 1.1, 2.0); corbelled(k, w, -1.1, 2.75, n=5); frame(k, w + 0.1, 3.6, 2.55, 1.6, 0, 0.5, wins=(-w * 0.33, w * 0.33), n=3, wall=wall); hipped(k, w + 0.1, 3.6, 4.15, 2.6, tiles, at=(0, 0.5), rows=6, tip=0.22, over=0.5); pent(k, w * 0.27, -1.05, w * 0.42, 2.5, tiles, 0.6); chimney(k, w * 0.33, 1.4, 4.2, 6.9, 0.7)
    if sign: signboard(k, w / 2, -0.9, 2.7, sign)
    return k

# ---- Cathedral Square ----
def cityhall(n):
    """City Hall: pale dressed stone in two tall storeys, gold tiles, a turret at its corner and a stair up to its door."""
    k = Cap(n, 28, PALE); T = PALE; k.house(6.4, 3.8, 0, 2.7, 4, at=(0, 0.8), nw=6, nd=4); k.box((6.8, 4.2, 0.3), (0, 0.8, 2.65), paint=T.trim); k.house(6.1, 3.5, 2.9, 5.2, 3, at=(0, 0.8), nw=6, nd=4, corners=False); k.box((6.7, 4.1, 0.25), (0, 0.8, 5.1), paint=T.trim); hipped(k, 6.3, 3.7, 5.3, 2.0, GOLD_R, at=(0, 0.8), rows=5, tip=0.4, over=0.4); k.box((6.9, 4.3, 0.5), (0, 0.8, 0), paint=T.foot)
    k.box((2.0, 0.8, 5.6), (0, -1.1, 0), paint=T.tones[2]); k.prism([(-1.2, 5.6), (1.2, 5.6), (0, 6.7)], -1.55, -0.6, T.trim); k.round_door(-1.5, 1.1, 2.1, 0.7, 0, wood=False); lancet(k, 0, -1.52, 3.3, 0.75, 1.9)
    for s in (-1, 1): [(k.box((0.85, 0.2, h), (s * 2.1, -1.1, z), paint=GLASS), k.box((1.1, 0.16, h + 0.24), (s * 2.1, -1.08, z - 0.12), paint=T.trim), k.box((0.06, 0.26, h), (s * 2.1, -1.1, z), paint=TIMBER_D), k.box((0.85, 0.26, 0.06), (s * 2.1, -1.1, z + h / 2), paint=TIMBER_D)) for z, h in ((0.95, 1.4), (3.4, 1.3))]
    k.cyl(0.8, 0.85, 4.6, (3.1, -0.9, 1.6), n=9, paint=T.tones[0]); k.cyl(0.2, 0.8, 0.7, (3.1, -0.9, 0.95), n=9, paint=T.trim); [k.ring(0.92, z, 0.16, (3.1, -0.9), n=9, paint=T.trim) for z in (3.3, 6.1)]; [k.box((0.32, 0.12, 1.0), (3.1 + math.sin(a) * 0.82, -0.9 - math.cos(a) * 0.82, z), rot=(0, 0, math.degrees(a)), paint=GLASS) for a in (-0.7, 0.1, 0.9) for z in (2.0, 4.4)]; cone(k, 3.1, -0.9, 6.25, 0.9, 1.7, GOLD_R, 4, 9)
    for i in range(4): k.box((1.9, 0.4, 0.7 - i * 0.17), (0, -1.75 - i * 0.36, 0), paint=T.tones[i % 2])
    [k.box((0.3, 1.7, 0.95), (s * 1.12, -2.2, 0), paint=T.trim) for s in (-1, 1)]; signboard(k, -3.2, -1.0, 2.7, 'lion'); return k
def home_cath(n):
    """A house of Cathedral Square: dressed stone, tall blue windows, gold tiles."""
    k = Cap(n, 29, PALE); T = PALE; k.house(5.0, 3.0, 0, 2.6, 4, at=(0, 0.6), nw=5, nd=3); k.box((5.4, 3.4, 0.26), (0, 0.6, 2.55), paint=T.trim); k.house(4.8, 2.8, 2.8, 4.6, 3, at=(0, 0.6), nw=5, nd=3, corners=False); k.box((5.3, 3.3, 0.2), (0, 0.6, 4.55), paint=T.trim); hipped(k, 4.9, 2.9, 4.7, 2.1, GOLD_R, at=(0, 0.6), rows=5, tip=0.35, over=0.4); k.round_door(-0.98, 1.1, 2.0, 0.1, -1.2, wood=False); k.box((1.9, 0.9, 0.16), (-1.2, -1.4, 0), paint=T.trim)
    for x, z, h in ((0.5, 0.9, 1.2), (1.6, 0.9, 1.2), (-1.4, 3.15, 1.1), (0, 3.15, 1.1), (1.4, 3.15, 1.1)): lancet(k, x, -0.92 if z < 2 else -0.82, z, 0.55, h)
    chimney(k, 1.6, 1.4, 4.8, 7.0, 0.65, PALE); return k

# ---- the Dwarven District ----
def forge(n):
    """The great forge of the Dwarven District: a round brick furnace drawn up into its chimney, a tiled roof on posts, anvils and coal."""
    k = Cap(n, 30, BRICK); k.lathe([(2.4, 0), (2.4, 0.5), (2.2, 0.6), (2.1, 2.0), (1.6, 3.2), (1.0, 4.4), (0.85, 7.2)], (0, 1.2, 0), 14, BRICK.tones[0]); [k.lathe([(r, z), (r + 0.12, z + 0.06), (r + 0.12, z + 0.26), (r - 0.05, z + 0.32)], (0, 1.2, 0), 14, IRON) for r, z in ((2.12, 1.7), (1.45, 3.4), (0.92, 5.4))]; k.lathe([(0.85, 7.1), (1.15, 7.35), (1.15, 7.7), (0.7, 7.7)], (0, 1.2, 0), 14, ST.trim); k.disc(0.7, (0, 1.2, 7.55), n=12, paint=COAL)
    k.box((2.4, 0.9, 1.9), (0, -1.05, 0), paint=RUBBLE.tones[0]); k.hole(-1.55, 1.3, 1.4, 0, 0.35, 0, lit('#ff9a2c', '#f06a10', 0.6), 0.3); k.arch(-1.72, -1.3, 1.3, 1.4, 0.3, ST.trim, 0, 0.35); k.flame(0, -1.5, 0.4, 0.75); k.box((2.6, 1.1, 0.2), (0, -1.05, 1.9), paint=ST.trim)
    for s in (-1, 1):
        m = k.mark(); [k.box((0.26, 0.26, 2.7), (x, y, 0), paint=BEAM) for x in (-1.4, 1.4) for y in (-1.5, 1.3)]; k.box((3.3, 0.24, 0.24), (0, -1.5, 2.6), paint=BEAM); ridge(k, 3.2, 3.2, 2.75, 1.4, TILE_R, rows=4, over=0.3, ends=PLANK); k.at(m, s * 4.0, 0.6, 0, 0); k.anvil(s * 3.6, -0.7, 1.2, s * 12)
    k.box((1.6, 0.8, 0.5), (4.2, 1.2, 0), paint=TIMBER_D); [k.ball(0.26, (3.6 + 0.3 * i, 1.2, 0.55), paint=BLACK, sub=1, jitter=0.05) for i in range(5)]; k.rack(-4.2, 1.2, 0); k.keg(-2.7, -1.0, 0.4); k.keg(5.0, -0.9, 0.42); return k
def tram(n):
    """The Deeprun Tram: a dwarven mouth of squared stone and brass about a tunnel going down, a great gear over it."""
    k = Cap(n, 31, RUBBLE); D = RUBBLE; BRASS = P('#a8742c', '#d0a04c', 0.8, 0.15); k.house(7.0, 3.6, 0, 4.0, 5, at=(0, 1.0), nw=6, nd=3); k.box((7.5, 4.0, 0.4), (0, 1.0, 3.9), paint=D.trim); hipped(k, 6.8, 3.6, 4.3, 1.5, TILE_R, at=(0, 1.0), rows=4, tip=0.45, over=0.4); k.hole(-0.9, 2.9, 3.0, 0, 0, 0, VOID, 0.4); k.arch(-1.35, -0.7, 2.9, 3.0, 0.5, D.trim); k.arch(-1.5, -1.3, 2.9, 3.0, 0.22, BRASS)
    for i in range(3): k.box((2.7, 0.3, 0.1), (0, -1.0 + i * 0.26, 0.02 + i * 0.0), paint=D.tones[i % 2])
    [k.box((0.14, 2.2, 0.1), (s * 0.6, -1.7, 0.03), paint=IRON) for s in (-1, 1)]; [k.box((1.9, 0.22, 0.05), (0, -0.9 - i * 0.45, 0.01), paint=TIMBER_D) for i in range(5)]
    m = k.mark(); k.cyl(0.85, 0.85, 0.28, (0, 0, 0), n=16, paint=BRASS); k.cyl(0.4, 0.4, 0.4, (0, 0, -0.05), n=10, paint=IRON); [k.box((0.3, 0.3, 0.28), (math.cos(a) * 0.95, math.sin(a) * 0.95, 0), rot=(0, 0, math.degrees(a)), paint=BRASS) for a in (i * math.tau / 10 for i in range(10))]; k.group(m, rot=(90, 0, 0)); k.group(m, loc=(0, -1.0, 4.3))
    for s in (-1, 1): k.box((0.9, 0.9, 4.6), (s * 3.2, -0.9, 0), paint=D.tones[2], taper=0.9); k.box((1.1, 1.1, 0.3), (s * 3.2, -0.9, 4.5), paint=BRASS); k.lathe([(0.16, 0), (0.3, 0.3), (0.26, 0.3)], (s * 3.2, -0.9, 4.8), 8, IRON); k.flame(s * 3.2, -0.9, 4.95, 0.5); k.tube([(s * 2.4, -0.85, 0.2), (s * 2.4, -0.95, 3.6)], 0.12, BRASS, n=7)
    k.crates([(-4.2, -1.0, 0.7, 10), (4.3, -1.2, 0.6, 30)]); return k
def home_dwarf(n):
    """A house of the Dwarven District: rubble and dark oak, brown tiles, a chimney like a tower."""
    k = town_house(Cap(n, 32, RUBBLE), TILE_R, 5.4, P('#c4b498', '#d2c4a8', 0.8, 0.12), 'mug'); chimney(k, -1.8, 1.8, 0, 7.8, 1.25, RUBBLE); return k

# ---- the Mage Quarter, Lion's Rest and the harbour ----
def mage_front(k, w):
    k.st = ST; k.house(w, 3.4, 0, 2.7, 4, at=(0, 0.8), nw=6, nd=3); k.box((w + 0.2, 0.3, 0.3), (0, -0.95, 0.7), paint=P('#35588c', '#4c74aa', 0.8, 0.15)); k.box((w + 0.4, 3.8, 0.26), (0, 0.8, 2.65), paint=BEAM); corbelled(k, w, -1.0, 2.7, n=6)
    for i in range(3):
        x = (i - 1) * w * 0.3; k.box((w * 0.29, 3.3, 1.9), (x, 0.8, 2.85), paint=ST.tones[i % 3]); [k.box((0.24, 0.4, 2.0), (x + s * w * 0.15, -0.88, 2.8), paint=BEAM) for s in (-1, 1)]; k.hole(-0.92, 0.8, 1.45, x, 3.0, 0, WIN, 0.2); k.arch(-1.05, -0.8, 0.8, 1.45, 0.17, ST.trim, x, 3.0); [k.box((0.045, 0.14, 1.2), (x - s * 0.2, -0.96, 3.05), rot=(0, s * 30, 0), paint=TIMBER_D) for s in (-1, 1)]
    k.box((w + 0.3, 3.8, 0.24), (0, 0.8, 4.65), paint=BEAM); ridge(k, w, 3.5, 4.8, 2.2, VIOLET_R, 0, 0.8, rows=6, ends=ST.tones[1], over=0.4); m = k.mark(); frame(k, 1.5, 1.2, 0, 1.0, wins=(0,), n=1, wide=0.6, tall=0.6); k.hip(1.5, 1.3, 1.0, 1.5, VIOLET_R, rows=4, over=0.25); k.at(m, w * 0.2, -0.4, 5.1)
def home_recluse(n):
    """The Blue Recluse: white stone grown over with ivy, arched leaded windows, violet tiles, its tables out before it."""
    k = Cap(n, 33, ST); mage_front(k, 6.8); k.round_door(-1.0, 1.25, 2.2, 0.15, 1.0, wood=False); k.steps(-1.15, 1, 1.7, x=1.0, sides=False); k.hole(-0.95, 1.0, 1.5, -1.5, 0.95, 0, WIN, 0.2); k.arch(-1.1, -0.85, 1.0, 1.5, 0.2, ST.trim, -1.5, 0.95); ivy(k, -2.9, -1.0, 0.8, 0.9, 3.4, 12); ivy(k, 2.8, -1.0, 0.6, 1.0, 3.6, 12); ivy(k, -0.2, -1.0, 2.0, 0.8, 1.0, 5); signboard(k, 2.3, -1.0, 2.5, 'mug'); k.table(-2.2, -2.5, 0.95); k.table(-0.2, -2.8, 0.9); return k
def home_mage(n):
    """A house of the Mage Quarter, a little round tower at its corner."""
    k = Cap(n, 34, ST); mage_front(k, 5.4); k.round_door(-1.0, 1.15, 2.1, 0.1, -0.9, wood=False); round_tower(k, 2.9, 0.1, 1.05, 6.0, 6, 8, teeth=0); cone(k, 2.9, 0.1, 6.0, 1.3, 2.3, VIOLET_R, 5, 9); k.box((0.4, 0.2, 0.8), (2.9, -1.02, 3.8), paint=WIN); ivy(k, 1.0, -1.0, 0.5, 1.0, 2.4, 10); ivy(k, -2.4, -1.0, 0.6, 0.6, 3.0, 8); return k
def lionsrest(n):
    """Lion's Rest: a round garden about the king's tomb, five pale blades of stone standing over it."""
    k = Cap(n, 35, ST); [k.lathe([(r, 0), (r, h), (r - 0.4, h), (0.1, h)], (0, 0, 0), 20, p) for r, h, p in ((3.3, 0.18, ST.foot), (2.8, 0.36, ST.trim))]; k.box((1.3, 2.3, 0.55), (0, 0.1, 0.36), paint=ST.tones[1], taper=0.95); k.box((1.5, 2.5, 0.2), (0, 0.1, 0.9), paint=ST.trim); k.box((0.8, 1.9, 0.12), (0, 0.1, 1.1), paint=BLUE); k.box((0.22, 1.5, 0.12), (0, 0.0, 1.2), paint=GO); k.box((0.7, 0.16, 0.12), (0, 0.5, 1.2), paint=GO)
    for i, h in enumerate((2.6, 3.6, 4.6, 3.6, 2.6)): a = math.radians(30 + 30 * i); x, y = math.cos(a) * 2.1, 0.1 + math.sin(a) * 2.1; k.fin([(x, y, 0.3), (x * 1.08, y * 1.08, h * 0.6), (x * 0.98, y * 0.98, h)], [0.62, 0.55, 0.03], [0.32, 0.24, 0.03], ST.tones[2]); k.box((0.2, 0.2, h * 0.4), (x * 0.93, y * 0.93 - 0.05, 0.6), paint=lit('#58a8f8', '#2c70d8', 0.3))
    for a0, a1 in ((-80, -100), (-20, 20), (160, 200)):
        if a0 == -80: continue
        [k.ball(0.42, (math.cos(math.radians(a)) * 3.0, math.sin(math.radians(a)) * 3.0, 0.42), scale=(1, 1, 0.85), paint=HEDGE, sub=1, jitter=0.05) for a in range(a0, a1 + 1, 10)]
    return k
def lion(n):
    """The harbour's great stone lion, seated on a round of red brick."""
    k = Cap(n, 36, ST); k.lathe([(2.6, 0), (2.6, 0.3), (2.3, 0.3), (0.1, 0.3)], (0, 0, 0), 20, BRICK.tones[0]); k.lathe([(1.8, 0.3), (1.75, 0.75), (1.5, 0.8), (0.1, 0.8)], (0, 0, 0), 16, ST.trim); m = k.mark(); M, D = P('#74787c', '#969a9c', 0.6, 0.2), P('#5a5e62', '#7c8084', 0.6, 0.2)
    k.ball(0.75, (0, 0.55, 0.7), scale=(1, 1.15, 0.95), paint=M, sub=2); k.tube([(0, 0.5, 0.9), (0, -0.05, 1.7), (0, -0.25, 2.3)], [0.72, 0.62, 0.45], M, n=9); [k.tube([(s * 0.38, -0.3, 1.7), (s * 0.4, -0.55, 0.9), (s * 0.4, -0.6, 0.12)], [0.28, 0.2, 0.2], M, n=7) for s in (-1, 1)]; [k.box((0.42, 0.62, 0.22), (s * 0.4, -0.75, 0), paint=D, bevel=0.06) for s in (-1, 1)]; [k.ball(0.42, (s * 0.62, 0.35, 0.45), scale=(0.7, 1.3, 1), paint=M, sub=2) for s in (-1, 1)]; [k.box((0.38, 0.8, 0.22), (s * 0.72, -0.1, 0), paint=D, bevel=0.06) for s in (-1, 1)]
    k.ball(0.78, (0, -0.15, 2.5), scale=(1.05, 0.85, 1.12), paint=D, sub=2, jitter=0.1); [k.ball(0.26, (math.cos(a) * 0.72, -0.25, 2.5 + math.sin(a) * 0.78), paint=D, sub=1, jitter=0.05) for a in (i * math.tau / 11 for i in range(11))]; k.ball(0.46, (0, -0.6, 2.62), scale=(0.95, 0.9, 1), paint=M, sub=2); k.box((0.42, 0.45, 0.34), (0, -1.0, 2.36), paint=M, bevel=0.08); k.box((0.2, 0.1, 0.12), (0, -1.24, 2.6), paint=D); [k.ball(0.13, (s * 0.4, -0.5, 3.05), paint=M, sub=1) for s in (-1, 1)]; [k.box((0.14, 0.08, 0.08), (s * 0.2, -1.0, 2.8), paint=D) for s in (-1, 1)]; k.at(m, 0, 0, 0.8, 0, 1.25); return k
def fountain(n):
    """The fountains of Stormwind's squares: a stepped eight-sided basin, two bowls over it, blue water."""
    k = Cap(n, 40, ST); k.lathe([(2.7, 0), (2.7, 0.18), (2.4, 0.18), (2.4, 0.36), (2.15, 0.36), (2.15, 0.95), (2.3, 1.0), (2.3, 1.15), (1.9, 1.15), (1.9, 0.5), (0.1, 0.5)], (0, 0, 0), 8, ST.trim); k.disc(1.9, (0, 0, 0.92), n=16, paint=WATER)
    k.lathe([(0.55, 0.5), (0.42, 0.9), (0.3, 1.5), (0.35, 1.75), (1.15, 2.0), (1.2, 2.15), (1.0, 2.15), (0.9, 2.02), (0.1, 2.02)], (0, 0, 0), 14, ST.tones[2]); k.disc(1.0, (0, 0, 2.1), n=14, paint=WATER); k.lathe([(0.2, 2.0), (0.16, 2.6), (0.55, 2.8), (0.58, 2.92), (0.1, 2.92)], (0, 0, 0), 12, ST.trim); k.disc(0.5, (0, 0, 2.9), n=10, paint=WATER); k.ball(0.17, (0, 0, 3.05), paint=GO, sub=1)
    for i in range(8): a = (i + 0.5) * math.tau / 8; k.box((0.3, 0.3, 1.3), (math.cos(a) * 2.25, math.sin(a) * 2.25, 0), rot=(0, 0, math.degrees(a)), paint=ST.foot)
    for i in range(8): a = i * math.tau / 8; k.tube([(math.cos(a) * 1.15, math.sin(a) * 1.15, 2.08), (math.cos(a) * 1.4, math.sin(a) * 1.4, 1.75), (math.cos(a) * 1.5, math.sin(a) * 1.5, 0.92)], 0.05, WATER, n=5)
    return k
def dock(n):
    """A little wooden landing on the canal, great mooring posts at its corners."""
    k = Cap(n, 37, ST); [k.box((0.42, 2.6, 0.12), (-1.55 + i * 0.44, 0, -0.14 + k.r.uniform(-0.02, 0.02)), rot=(0, 0, k.r.uniform(-1.5, 1.5)), paint=PLANK if i % 2 else OLDWOOD) for i in range(8)]; [k.box((3.6, 0.2, 0.2), (0, y, -0.34), paint=TIMBER_D) for y in (-1, 1)]; [(k.cyl(0.27, 0.24, 2.4, (x, y, -1.7), n=9, paint=BEAM), k.cyl(0.29, 0.29, 0.1, (x, y, 0.45), n=9, paint=TIMBER_D), k.cyl(0.2, 0.2, 0.06, (x, y, 0.7), n=9, paint=LOGEND)) for x in (-1.7, 1.7) for y in (-1.25, 1.25)]; k.keg(0.9, 0.7, 0.35); return k
def boat(n):
    """A rowing boat, riding low on the canal."""
    k = Cap(n, 38, ST); L, RED = 1.7, P('#6e2e22', '#8c4030', 0.75, 0.25); secs = []
    for i in range(7): t = i / 6 * 2 - 1; w = 0.66 * (1 - abs(t) ** 2.4 * 0.86); y = t * L; lift = 0.22 * t * t; secs.append([(-w, y, -0.55 + lift), (-w * 0.72, y, -1.05 + lift * 0.4), (0, y, -1.2 + lift * 0.4), (w * 0.72, y, -1.05 + lift * 0.4), (w, y, -0.55 + lift)])
    v = [p for s in secs for p in s]; f = [[i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5] for i in range(6) for j in range(4)]; k.mesh(v, f, RED); inn_ = [(x * 0.86, y * 0.94, z + 0.07) for x, y, z in v]; k.mesh(inn_, [q[::-1] for q in f], PLANK)
    for s in (0, 4): k.tube([secs[i][s] for i in range(7)], 0.06, BEAM, n=5)
    [k.box((1.05, 0.24, 0.07), (0, y, -0.72), paint=OLDWOOD) for y in (-0.7, 0.1, 0.85)]; [k.tube([(s * 0.3, -0.9, -0.6), (s * 0.35, 1.2, -0.55)], 0.035, PLANK, n=4) for s in (-1, 1)]; return k
def ship(n):
    """One of the fleet at anchor in Stormwind Harbor: a tall blue and gold hull, three masts of furled and set sail."""
    k = Cap(n, 39, ST); HULL = P('#6a4428', '#80583a', 0.7, 0.3); SAIL = P('#cfc4a4', '#e6dcc0', 0.85, 0.12); L = 8.5; secs = []; N = 12
    for i in range(N + 1): t = i / N * 2 - 1; w = 2.3 * (1 - max(0, -t) ** 2.6 * 0.96) * (1 - max(0, t) ** 3 * 0.3); y = t * L; top = 1.6 + 1.0 * max(0, t) ** 1.6 * 1.4 + 0.7 * max(0, -t) ** 2; secs.append([(-w, y, top), (-w * 1.06, y, 0.4), (-w * 0.7, y, -1.3), (w * 0.7, y, -1.3), (w * 1.06, y, 0.4), (w, y, top)])
    v = [p for s in secs for p in s]; k.mesh(v, [[i * 6 + j, i * 6 + j + 1, i * 6 + j + 7, i * 6 + j + 6] for i in range(N) for j in range(5)] + [[N * 6 + j for j in range(6)]], HULL)
    k.mesh([(x * 0.94, y, z - 0.45) for s in secs for x, y, z in (s[0], s[5])], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(N)], PLANK)
    for s, p, r, dz in ((0, GO, 0.12, 0), (5, GO, 0.12, 0), (1, BLUE, 0.2, 0.35), (4, BLUE, 0.2, 0.35)): k.tube([(a[s][0], a[s][1], a[s][2] + dz) for a in secs], r, p, n=5)
    k.box((4.0, 2.4, 1.4), (0, L - 1.6, 2.2), paint=HULL); k.box((4.4, 2.8, 0.2), (0, L - 1.6, 3.6), paint=GO); [k.box((0.5, 0.2, 0.7), (x, L - 2.82, 2.6), paint=WIN) for x in (-1.2, 0, 1.2)]; k.tube([(0, -L + 0.4, 2.2), (0, -L - 2.4, 3.4)], [0.18, 0.08], BEAM, n=6); k.ball(0.45, (0, -L - 0.1, 2.0), paint=GO, sub=2)
    for y, h, sw in ((-4.4, 10.5, 4.6), (0.4, 12.5, 5.6), (5.0, 9.5, 4.0)):
        k.tube([(0, y, 1.0), (0, y, h)], [0.24, 0.1], BEAM, n=7)
        for z0, z1, f in ((h * 0.3, h * 0.62, 1.0), (h * 0.66, h * 0.92, 0.72)):
            W = sw * f / 1.25; k.tube([(-W - 0.3, y, z1), (W + 0.3, y, z1)], 0.09, BEAM, n=5); g = [[(-W + 2 * W * i / 6, y - 0.75 * math.sin(math.pi * j / 4) * (0.6 + 0.4 * math.sin(math.pi * i / 6)) - 0.12, z1 + (z0 - z1) * j / 4) for i in range(7)] for j in range(5)]; vs = [p for r in g for p in r]; q = [[j * 7 + i, j * 7 + i + 1, j * 7 + i + 8, j * 7 + i + 7] for j in range(4) for i in range(6)]; k.mesh(vs + [(x, yy + 0.06, z) for x, yy, z in vs], q + [[a + 35 for a in f_[::-1]] for f_ in q], SAIL)
            if z0 < h * 0.4: k.star(0, y - 0.95, (z0 + z1) / 2, 0.75, BLUE, 8, 0.06)
        k.prism([(0, h + 0.1), (1.3, h - 0.2), (0, h - 0.55)], y - 0.03, y + 0.03, BLUE)
    return k

# ---- what's seen of the houses behind the walls ----
def roof(tiles, seed, wall=PLASTER, stone=None):
    def f(n):
        k = Cap(n, seed, stone or RUBBLE); w = 5.0
        if stone: k.house(w, 4.0, 3.9, 6.5, 3, nw=5, nd=4); [lancet(k, x, -2.02, 4.7, 0.55, 1.3) for x in (-1.3, 0, 1.3)]; hipped(k, w, 4.0, 6.5, 2.3, tiles, rows=5, tip=0.3, over=0.45)
        else: frame(k, w, 4.0, 3.9, 2.6, wins=(-1.4, 1.4), n=3, wall=wall, wide=0.8, tall=0.9); ridge(k, w, 4.0, 6.5, 2.5, tiles, rows=5, ends=wall, over=0.45, sag=0.1); m = k.mark(); frame(k, 1.4, 1.2, 0, 0.9, wins=(0,), n=1, wide=0.55, tall=0.5); gable(k, 1.4, 1.4, 0.9, 0.8, tiles, rows=2, ends=wall, over=0.22); k.at(m, 0, -1.2, 6.7)
        chimney(k, 1.5, 1.0, 6.8, 9.5, 0.7, stone); return k
    return f
if __name__ == '__main__': main({**{f.__name__: f for f in (cathedral, keep, stockade, turalyon, khadgar, danath, alleria, kurdran, bank, home_rose, blacksmith, market, si7, champions, home_old, cityhall, home_cath, forge, tram, home_dwarf, home_recluse, home_mage, lionsrest, lion, fountain, dock, boat, ship)}, 'gate': gate_,
    'roof_blue': roof(BLUE_R, 41), 'roof_red': roof(OLD_R, 42), 'roof_gold': roof(GOLD_R, 43, stone=PALE), 'roof_purple': roof(VIOLET_R, 44), 'roof_brown': roof(TILE_R, 45, P('#c4b498', '#d2c4a8', 0.8, 0.12))}, 'sw')
